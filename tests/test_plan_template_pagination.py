"""The /seo plan templates must not bring back pagination advice Google has
retired: rel="next"/"prev" as a requirement, or canonicalizing page 2+ to
page 1. seo-technical already gives the current guidance; the templates must
not contradict it."""

from __future__ import annotations

import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
TEMPLATES = sorted((ROOT / "skills" / "seo-plan" / "assets").glob("*.md"))

STALE = [
    re.compile(r"^\s*-\s*use rel=\"?next\"?\s*/\s*rel=\"?prev\"?", re.I | re.M),
    re.compile(r"canonical(?:ize|ise)?\s+(?:to|on)\s+(?:page\s*1|the first page|main category)", re.I),
]


@pytest.mark.parametrize("template", TEMPLATES, ids=lambda p: p.name)
def test_template_has_no_retired_pagination_advice(template: Path) -> None:
    text = template.read_text(encoding="utf-8")
    hits = [rx.pattern for rx in STALE if rx.search(text)]
    assert not hits, f"{template.name} recommends retired pagination practice: {hits}"


def test_templates_exist() -> None:
    assert TEMPLATES
