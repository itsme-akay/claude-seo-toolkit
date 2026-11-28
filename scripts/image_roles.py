#!/usr/bin/env python3
"""Classify an <img> as a content image, a UI image or a tracking pixel.

Missing alt text on a product or article photo is a real finding. Missing alt
on a 16px badge, a tooltip illustration or a 1x1 analytics pixel is not, even
when nothing marks it as decorative. Counting them together makes catalog
pages look like "half the images lack alt" when every product photo has it.

The rules use only what the HTML says (declared size, the URL, class and id
tokens, and the element's ancestors), so they need no image download:

``pixel``
    declared 3x3 or smaller, or a URL that matches a known tracking endpoint
``ui``
    declared 48px or smaller on its longest side, an icon, sprite, badge or
    emoji by its URL or class, or an image inside a button or a tooltip
``content``
    everything else

Only content images drive the missing-alt finding and the images score.
"""

from __future__ import annotations

import re

CONTENT = "content"
UI = "ui"
PIXEL = "pixel"

UI_MAX_PX = 48
PIXEL_MAX_PX = 3

_TRACKING_URL = re.compile(
    r"(facebook\.com/tr\b|google-analytics\.com/|googletagmanager\.com/|doubleclick\.net/"
    r"|bat\.bing\.com/|analytics\.twitter\.com/|t\.co/i/adsct|px\.ads\.linkedin\.com/"
    r"|ct\.pinterest\.com/|/pixel(?:\.gif|\.png|[/?]|$)|[/_.-]1x1[/_.-]"
    r"|(?:spacer|blank|transparent|clear)\.gif\b)",
    re.I,
)
_UI_TOKEN = re.compile(r"(?:^|[/_.\-\s])(icons?|sprites?|badges?|emojis?|glyphs?)(?:[/_.\-\s]|$)", re.I)
_TOOLTIP_TOKEN = re.compile(r"(?:^|[_\-\s])(tooltip|popover)(?:[_\-\s]|$)", re.I)


def _text(tag, name: str) -> str:
    value = tag.get(name) if hasattr(tag, "get") else None
    if value is None:
        return ""
    if isinstance(value, (list, tuple)):
        value = " ".join(str(v) for v in value)
    return str(value).strip()


def _px(value: str) -> int | None:
    """A declared width or height in CSS pixels, or None when unknown."""
    match = re.fullmatch(r"\s*(\d+(?:\.\d+)?)\s*(?:px)?\s*", value or "")
    return int(float(match.group(1))) if match else None


def _style_px(style: str, prop: str) -> int | None:
    match = re.search(rf"(?:^|;)\s*{prop}\s*:\s*(\d+(?:\.\d+)?)px", style or "", re.I)
    return int(float(match.group(1))) if match else None


def declared_size(img) -> tuple[int | None, int | None]:
    style = _text(img, "style")
    width = _px(_text(img, "width"))
    height = _px(_text(img, "height"))
    if width is None:
        width = _style_px(style, "width")
    if height is None:
        height = _style_px(style, "height")
    return width, height


def _in_button_or_tooltip(img) -> bool:
    node = getattr(img, "parent", None)
    while node is not None and getattr(node, "attrs", None) is not None:
        if (getattr(node, "name", "") or "").lower() == "button":
            return True
        if _text(node, "role").lower() in ("button", "tooltip"):
            return True
        if _TOOLTIP_TOKEN.search(f"{_text(node, 'class')} {_text(node, 'id')}"):
            return True
        node = node.parent
    return False


def image_role(img, src: str = "") -> str:
    """Return ``content``, ``ui`` or ``pixel`` for a BeautifulSoup <img> tag."""
    width, height = declared_size(img)
    sizes = [v for v in (width, height) if v is not None]
    if src and _TRACKING_URL.search(src):
        return PIXEL
    if width is not None and height is not None and max(width, height) <= PIXEL_MAX_PX:
        return PIXEL
    if sizes and max(sizes) <= UI_MAX_PX:
        return UI
    if _UI_TOKEN.search(f"{src} {_text(img, 'class')} {_text(img, 'id')}"):
        return UI
    if _in_button_or_tooltip(img):
        return UI
    return CONTENT
