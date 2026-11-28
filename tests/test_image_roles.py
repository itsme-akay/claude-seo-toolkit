"""image_roles.image_role separates content images from UI images and
tracking pixels, so missing alt text on icons does not skew the ratio."""

from __future__ import annotations

import sys
from pathlib import Path

import pytest
from bs4 import BeautifulSoup

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from image_roles import image_role  # noqa: E402


def role(html: str) -> str:
    img = BeautifulSoup(html, "html.parser").find("img")
    return image_role(img, img.get("src", ""))


@pytest.mark.parametrize("html", [
    '<img src="/products/grinder.jpg" width="800" height="800">',
    '<img src="https://cdn.example.com/p/12345/main.webp">',
    '<img src="/blog/hero.jpg" style="width: 1200px">',
    '<img src="/team/iconic-founder.jpg" width="400" height="400">',
])
def test_content_images(html):
    assert role(html) == "content"


@pytest.mark.parametrize("html", [
    '<img src="/badge.png" width="16" height="16">',
    '<img src="/x.png" width="48">',
    '<img src="/assets/icons/cart.svg">',
    '<img src="/img/sprite-ui.png">',
    '<img src="/a.png" class="emoji">',
    '<button type="button"><img src="/close.png"></button>',
    '<div role="button"><img src="/menu.png"></div>',
    '<span class="price-tooltip"><img src="/help.png"></span>',
])
def test_ui_images(html):
    assert role(html) == "ui"


@pytest.mark.parametrize("html", [
    '<img src="https://www.facebook.com/tr?id=1&ev=PageView">',
    '<img src="https://bat.bing.com/action/0?ti=1">',
    '<img src="/track/pixel.gif">',
    '<img src="/spacer.gif">',
    '<img src="/x.png" width="1" height="1">',
])
def test_tracking_pixels(html):
    assert role(html) == "pixel"
