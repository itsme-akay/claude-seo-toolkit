"""image_duplicates groups exact copies by SHA-256 and look-alikes by dHash,
and leaves icons, pixels and flat images out. No network: fetch is faked."""

from __future__ import annotations

import io
import sys
from pathlib import Path

import pytest

PIL = pytest.importorskip("PIL")
from PIL import Image, ImageDraw  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import image_duplicates as dup  # noqa: E402


def _photo(seed: int, size=(320, 240)) -> Image.Image:
    img = Image.new("RGB", size, (seed * 40 % 255, 90, 160))
    draw = ImageDraw.Draw(img)
    for i in range(12):
        x = (i * 37 * (seed + 1)) % size[0]
        y = (i * 53 + seed * 29) % size[1]
        draw.ellipse([x, y, x + 60, y + 45], fill=((i * 70 + seed * 13) % 255, (i * 30) % 255, (seed * 90) % 255))
    return img


def _bytes(img: Image.Image, fmt="PNG", **kw) -> bytes:
    buf = io.BytesIO()
    img.save(buf, fmt, **kw)
    return buf.getvalue()


def _images(*urls, role="content"):
    return [{"src": u, "image_role": role, "decorative": False} for u in urls]


def test_exact_and_near_duplicates_are_grouped():
    a = _photo(1)
    files = {
        "https://shop.example/p/a.png": _bytes(a),
        "https://cdn.example/a-copy.png": _bytes(a),
        "https://shop.example/p/a-small.jpg": _bytes(a.resize((160, 120)), "JPEG", quality=80),
        "https://shop.example/p/b.png": _bytes(_photo(5)),
    }
    result = dup.analyze(_images(*files), fetch=lambda u: (files[u], None))
    assert result["checked"] == 4
    assert result["exact_duplicates"] == [{
        "sha256": dup.fingerprint(files["https://shop.example/p/a.png"])["sha256"],
        "urls": ["https://cdn.example/a-copy.png", "https://shop.example/p/a.png"],
    }]
    assert len(result["near_duplicates"]) == 1
    near = result["near_duplicates"][0]
    assert "https://shop.example/p/a-small.jpg" in near["urls"]
    assert "https://shop.example/p/b.png" not in near["urls"]
    assert near["max_distance"] <= dup.NEAR_DISTANCE
    assert result["indexed_image_search"].startswith("not performed")


def test_ui_images_pixels_and_flat_images_are_skipped():
    flat = _bytes(Image.new("RGB", (200, 200), (250, 250, 250)))
    images = _images("https://x.example/flat.png") + _images("https://x.example/icon.png", role="ui") \
        + _images("https://x.example/tr.gif", role="pixel")
    result = dup.analyze(images, fetch=lambda u: (flat, None))
    reasons = {s["url"]: s["reason"] for s in result["skipped"]}
    assert reasons == {
        "https://x.example/icon.png": "ui image",
        "https://x.example/tr.gif": "pixel image",
        "https://x.example/flat.png": "flat color",
    }
    assert result["exact_duplicates"] == [] and result["near_duplicates"] == []


def test_fetch_errors_and_limit_are_reported():
    files = {f"https://x.example/{i}.png": _bytes(_photo(i)) for i in range(3)}

    def fetch(url):
        return (None, "HTTP 404") if url.endswith("0.png") else (files[url], None)

    result = dup.analyze(_images(*files), limit=2, fetch=fetch)
    reasons = {s["url"]: s["reason"] for s in result["skipped"]}
    assert reasons["https://x.example/0.png"] == "HTTP 404"
    assert reasons["https://x.example/2.png"].startswith("over the limit")
    assert result["checked"] == 1


def test_hamming_and_dhash_are_stable():
    a = _photo(2)
    assert dup.hamming(0b1011, 0b0001) == 2
    assert dup.dhash(a) == dup.dhash(a.copy())
