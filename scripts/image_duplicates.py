#!/usr/bin/env python3
"""Find duplicate and near-duplicate content images on a page.

Reads the ``images`` list that ``parse_html.py --json`` prints (from a file or
stdin), downloads each content image through the SSRF-guarded fetcher in
``url_safety.py`` and groups:

exact_duplicates   identical bytes (SHA-256), such as the same photo served
                   under two URLs
near_duplicates    a 64-bit difference hash (dHash) within a Hamming distance
                   of 6, such as the same photo resized, recompressed or
                   lightly cropped

Only images that ``image_roles`` classifies as content are checked. Icons,
badges, tracking pixels, decorative images, SVGs and flat single-color images
are skipped, since they repeat by design and say nothing about duplicate
content.

Whether Google has indexed the images, or holds look-alikes elsewhere on the
web, needs a search API and is reported as not performed.

Usage:
    python parse_html.py --url https://example.com/p --json > page.json
    python image_duplicates.py page.json
    python parse_html.py --url https://example.com/p --json | python image_duplicates.py -
"""

from __future__ import annotations

import argparse
import hashlib
import io
import json
import os
import sys
from typing import Iterable, Optional

_SCRIPTS_DIR = os.path.dirname(os.path.abspath(__file__))
if _SCRIPTS_DIR not in sys.path:
    sys.path.insert(0, _SCRIPTS_DIR)

NEAR_DISTANCE = 6
MAX_IMAGE_BYTES = 10 * 1024 * 1024
DEFAULT_LIMIT = 60
FLAT_RANGE = 8  # grayscale max-min below this is a flat color, not a photo


def dhash(image) -> int:
    """64-bit difference hash of a Pillow image: 9x8 grayscale, compare neighbours."""
    from PIL import Image

    small = image.convert("L").resize((9, 8), Image.Resampling.LANCZOS)
    pixels = small.tobytes()  # one byte per pixel in mode "L"
    value = 0
    for row in range(8):
        for col in range(8):
            left = pixels[row * 9 + col]
            right = pixels[row * 9 + col + 1]
            value = (value << 1) | (1 if left > right else 0)
    return value


def hamming(a: int, b: int) -> int:
    return bin(a ^ b).count("1")


def _is_flat(image) -> bool:
    low, high = image.convert("L").getextrema()
    return (high - low) < FLAT_RANGE


def fingerprint(data: bytes) -> dict:
    """SHA-256 of the bytes plus a dHash, or the reason the image was not hashed."""
    from PIL import Image, UnidentifiedImageError

    result: dict = {"sha256": hashlib.sha256(data).hexdigest(), "dhash": None, "skip": None}
    head = data[:512].lstrip().lower()
    if head.startswith(b"<?xml") or b"<svg" in head:
        result["skip"] = "svg"
        return result
    try:
        with Image.open(io.BytesIO(data)) as image:
            image.load()
            if _is_flat(image):
                result["skip"] = "flat color"
                return result
            result["dhash"] = dhash(image)
    except (UnidentifiedImageError, OSError, ValueError) as exc:
        result["skip"] = f"not a readable image: {exc.__class__.__name__}"
    return result


def group_duplicates(prints: dict[str, dict], distance: int = NEAR_DISTANCE) -> dict:
    """Group URLs by identical bytes, then by dHash distance among the rest."""
    by_sha: dict[str, list[str]] = {}
    for url, fp in prints.items():
        by_sha.setdefault(fp["sha256"], []).append(url)
    exact = [{"sha256": sha, "urls": sorted(urls)} for sha, urls in by_sha.items() if len(urls) > 1]

    # One representative per distinct byte content takes part in near matching.
    reps = [(urls[0], prints[urls[0]]["dhash"]) for urls in by_sha.values()
            if prints[urls[0]]["dhash"] is not None]
    parent = list(range(len(reps)))

    def find(i: int) -> int:
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    pair_distance: dict[tuple[int, int], int] = {}
    for i in range(len(reps)):
        for j in range(i + 1, len(reps)):
            d = hamming(reps[i][1], reps[j][1])
            if d <= distance:
                pair_distance[(i, j)] = d
                parent[find(i)] = find(j)

    clusters: dict[int, list[int]] = {}
    for i in range(len(reps)):
        clusters.setdefault(find(i), []).append(i)
    near = []
    for members in clusters.values():
        if len(members) < 2:
            continue
        member_set = set(members)
        worst = max(d for (i, j), d in pair_distance.items() if i in member_set and j in member_set)
        urls: list[str] = []
        for i in members:
            urls.extend(by_sha[prints[reps[i][0]]["sha256"]])
        near.append({"max_distance": worst, "urls": sorted(urls)})
    exact.sort(key=lambda g: g["urls"])
    near.sort(key=lambda g: g["urls"])
    return {"exact_duplicates": exact, "near_duplicates": near}


def candidate_urls(images: Iterable[dict]) -> tuple[list[str], list[dict]]:
    """Content image URLs to check, and the images left out with the reason."""
    urls: list[str] = []
    skipped: list[dict] = []
    seen: set[str] = set()
    for image in images:
        url = image.get("resolved_src") or image.get("src") or ""
        role = image.get("image_role", "content")
        if image.get("decorative"):
            skipped.append({"url": url, "reason": "decorative"})
        elif role != "content":
            skipped.append({"url": url, "reason": f"{role} image"})
        elif not url.startswith(("http://", "https://")):
            skipped.append({"url": url, "reason": "not an absolute http(s) URL"})
        elif url not in seen:
            seen.add(url)
            urls.append(url)
    return urls, skipped


def download(url: str, timeout: int = 15) -> tuple[Optional[bytes], Optional[str]]:
    import requests
    from url_safety import URLSafetyError, read_bounded, safe_requests_get

    try:
        resp = safe_requests_get(url, timeout=timeout, stream=True, allow_redirects=True)
    except URLSafetyError as exc:
        return None, f"url_safety: {exc}"
    except requests.exceptions.RequestException as exc:
        return None, f"request failed: {exc.__class__.__name__}"
    try:
        if resp.status_code >= 400:
            return None, f"HTTP {resp.status_code}"
        data, too_large = read_bounded(resp, MAX_IMAGE_BYTES)
        if too_large:
            return None, f"larger than {MAX_IMAGE_BYTES} bytes"
        return data, None
    finally:
        resp.close()


def analyze(images: list[dict], limit: int = DEFAULT_LIMIT, fetch=download) -> dict:
    urls, skipped = candidate_urls(images)
    if len(urls) > limit:
        skipped.extend({"url": u, "reason": f"over the limit of {limit} images"} for u in urls[limit:])
        urls = urls[:limit]
    prints: dict[str, dict] = {}
    for url in urls:
        data, error = fetch(url)
        if error:
            skipped.append({"url": url, "reason": error})
            continue
        fp = fingerprint(data)
        if fp["skip"] and fp["skip"] != "svg":
            skipped.append({"url": url, "reason": fp["skip"]})
            continue
        if fp["skip"] == "svg":
            fp["dhash"] = None  # still compared byte for byte
        prints[url] = fp
    groups = group_duplicates(prints)
    return {
        "checked": len(prints),
        **groups,
        "skipped": skipped,
        "near_duplicate_distance": NEAR_DISTANCE,
        "indexed_image_search": "not performed: needs a search API (for example DataForSEO Google Images)",
    }


def _load_images(path: str) -> list[dict]:
    text = sys.stdin.read() if path == "-" else open(path, encoding="utf-8").read()
    data = json.loads(text)
    images = data.get("images") if isinstance(data, dict) else data
    if not isinstance(images, list):
        raise ValueError("expected parse_html.py --json output or a list of images")
    return [i for i in images if isinstance(i, dict)]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("input", help="parse_html.py --json output file, or - for stdin")
    parser.add_argument("--limit", type=int, default=DEFAULT_LIMIT, help="max images to download")
    args = parser.parse_args()
    try:
        images = _load_images(args.input)
    except (OSError, ValueError) as exc:
        print(json.dumps({"error": str(exc)}))
        return 1
    try:
        import PIL  # noqa: F401
    except ImportError:
        print(json.dumps({"error": "Pillow is required. Run: claude-seo setup"}))
        return 1
    print(json.dumps(analyze(images, limit=max(1, args.limit)), indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
