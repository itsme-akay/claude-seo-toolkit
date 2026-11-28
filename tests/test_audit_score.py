"""audit_score.py computes the SEO Health Score from category scores with the
published weights, rescales over measured categories and reports coverage."""

from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import audit_score  # noqa: E402

ALL = {name: 80 for name in audit_score.WEIGHTS}


def cats(scores: dict) -> list[dict]:
    return [{"name": n, "score": s} for n, s in scores.items()]


def test_weights_match_the_skill_table_and_sum_to_100():
    text = (ROOT / "skills" / "seo-audit" / "SKILL.md").read_text(encoding="utf-8")
    section = text.split("## Scoring Weights", 1)[1].split("\n## ", 1)[0]
    table = {m.group(1).strip(): int(m.group(2)) for m in re.finditer(r"^\|\s*([^|]+?)\s*\|\s*(\d+)%\s*\|", section, re.M)}
    assert table == audit_score.WEIGHTS
    assert sum(audit_score.WEIGHTS.values()) == 100


def test_full_data_gives_the_weighted_score():
    scores = dict(ALL, **{"Technical SEO": 50, "Images": 100})
    result = audit_score.compute(cats(scores))
    expected = round((50 * 22 + 100 * 5 + 80 * 73) / 100)
    assert result["health_score"] == expected
    assert result["status"] == "ok" and result["coverage"] == 100.0


def test_missing_category_is_rescaled_not_zeroed():
    scores = dict(ALL, **{"Performance (CWV)": None})
    result = audit_score.compute(cats(scores))
    assert result["health_score"] == 80
    assert result["status"] == "partial"
    assert result["coverage"] == 90.0
    assert result["not_measured"] == ["Performance (CWV)"]


def test_low_coverage_gives_no_score():
    result = audit_score.compute([{"name": "Images", "score": 90}, {"name": "Schema", "score": 70}])
    assert result["health_score"] is None
    assert result["status"] == "insufficient_coverage"
    assert audit_score.compute([])["status"] == "no_data"


def test_invalid_and_unknown_entries_are_reported():
    data = cats(ALL) + [{"name": "Vibes", "score": 10}]
    data[0]["score"] = 140
    result = audit_score.compute(data)
    assert result["unknown_categories"] == ["Vibes"]
    assert result["invalid"][0]["category"] == "Technical SEO"
    assert "Technical SEO" not in [row["category"] for row in result["breakdown"]]


def test_aliases_map_to_canonical_names():
    assert audit_score.canonical_name("schema & structured data") == "Schema / Structured Data"
    assert audit_score.canonical_name("  Performance ") == "Performance (CWV)"
    assert audit_score.canonical_name("On-Page SEO") == "On-Page SEO"


def test_cli_write_updates_summary(tmp_path):
    path = tmp_path / "audit-data.json"
    path.write_text(json.dumps({"summary": {"business_type": "saas"}, "categories": cats(ALL)}), encoding="utf-8")
    out = subprocess.run([sys.executable, str(ROOT / "scripts" / "audit_score.py"), str(path), "--write"],
                         capture_output=True, text=True, check=True)
    assert json.loads(out.stdout)["health_score"] == 80
    saved = json.loads(path.read_text(encoding="utf-8"))
    assert saved["summary"]["health_score"] == 80
    assert saved["summary"]["business_type"] == "saas"
    assert saved["summary"]["score_coverage"]["status"] == "ok"
