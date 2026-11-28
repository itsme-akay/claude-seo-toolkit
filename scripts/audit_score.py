#!/usr/bin/env python3
"""Compute the SEO Health Score from the category scores in audit-data.json.

The weights are the ones published in skills/seo-audit/SKILL.md (Scoring
Weights). This script is the only place the weighted sum is calculated, so
the model supplies category scores and never does the arithmetic.

Rules:
- A category whose score is null or absent was not measured (for example
  Performance when PageSpeed was rate-limited). It is left out and the score
  is rescaled over the measured weight, never counted as 0.
- ``coverage`` is the share of the total weight that was measured. Below
  ``--min-coverage`` (default 50) no score is given, because a number built
  from a small slice of the audit would read as a full-audit score.
- A score outside 0 to 100, or not a number, is reported under ``invalid``
  and left out. Unknown category names are reported and ignored.

Usage:
    python audit_score.py example.com-audit/audit-data.json
    python audit_score.py example.com-audit/audit-data.json --write
"""

from __future__ import annotations

import argparse
import json
import math
import os
import sys
from typing import Any

# Keep in step with the "Scoring Weights" table in skills/seo-audit/SKILL.md;
# tests/test_audit_score.py fails when the two disagree.
WEIGHTS: dict[str, int] = {
    "Technical SEO": 22,
    "Content Quality": 23,
    "On-Page SEO": 20,
    "Schema / Structured Data": 10,
    "Performance (CWV)": 10,
    "AI Search Readiness": 10,
    "Images": 5,
}

_ALIASES: dict[str, str] = {
    "technical": "Technical SEO",
    "technical seo": "Technical SEO",
    "content": "Content Quality",
    "content quality": "Content Quality",
    "on-page": "On-Page SEO",
    "on-page seo": "On-Page SEO",
    "onpage": "On-Page SEO",
    "on page seo": "On-Page SEO",
    "schema": "Schema / Structured Data",
    "structured data": "Schema / Structured Data",
    "schema / structured data": "Schema / Structured Data",
    "schema & structured data": "Schema / Structured Data",
    "performance": "Performance (CWV)",
    "performance (cwv)": "Performance (CWV)",
    "core web vitals": "Performance (CWV)",
    "ai search": "AI Search Readiness",
    "ai search readiness": "AI Search Readiness",
    "geo": "AI Search Readiness",
    "images": "Images",
}

DEFAULT_MIN_COVERAGE = 50.0


def canonical_name(name: Any) -> str | None:
    if not isinstance(name, str):
        return None
    key = " ".join(name.strip().lower().split())
    if key in _ALIASES:
        return _ALIASES[key]
    for canonical in WEIGHTS:
        if canonical.lower() == key:
            return canonical
    return None


def _valid_score(value: Any) -> float | None:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return None
    if math.isnan(value) or not 0 <= value <= 100:
        return None
    return float(value)


def compute(categories: list[dict], min_coverage: float = DEFAULT_MIN_COVERAGE) -> dict:
    breakdown: list[dict] = []
    not_measured: list[str] = []
    invalid: list[dict] = []
    unknown: list[str] = []
    seen: set[str] = set()

    for category in categories:
        if not isinstance(category, dict):
            continue
        raw_name = category.get("name")
        name = canonical_name(raw_name)
        if name is None:
            unknown.append(str(raw_name))
            continue
        if name in seen:
            invalid.append({"category": name, "reason": "listed more than once; first entry used"})
            continue
        seen.add(name)
        raw = category.get("score")
        if raw is None:
            not_measured.append(name)
            continue
        score = _valid_score(raw)
        if score is None:
            invalid.append({"category": name, "reason": f"score must be a number from 0 to 100, got {raw!r}"})
            continue
        breakdown.append({"category": name, "score": score, "weight": WEIGHTS[name]})

    not_measured.extend(n for n in WEIGHTS if n not in seen)
    measured_weight = sum(row["weight"] for row in breakdown)
    total_weight = sum(WEIGHTS.values())
    coverage = round(100.0 * measured_weight / total_weight, 1)

    health: int | None = None
    status = "ok"
    if measured_weight == 0:
        status = "no_data"
    elif coverage < min_coverage:
        status = "insufficient_coverage"
    else:
        weighted = sum(row["score"] * row["weight"] for row in breakdown) / measured_weight
        health = int(math.floor(weighted + 0.5))
        if coverage < 100:
            status = "partial"

    for row in breakdown:
        row["effective_weight"] = round(100.0 * row["weight"] / measured_weight, 1) if measured_weight else 0.0

    return {
        "health_score": health,
        "status": status,
        "coverage": coverage,
        "min_coverage": min_coverage,
        "breakdown": breakdown,
        "not_measured": sorted(set(not_measured), key=list(WEIGHTS).index),
        "invalid": invalid,
        "unknown_categories": unknown,
        "weights": WEIGHTS,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("data", help="path to {domain}-audit/audit-data.json")
    parser.add_argument("--write", action="store_true",
                        help="store health_score and score_coverage in the file's summary")
    parser.add_argument("--min-coverage", type=float, default=DEFAULT_MIN_COVERAGE,
                        help="minimum measured weight, in percent, needed for a score (default 50)")
    args = parser.parse_args()

    try:
        with open(args.data, encoding="utf-8") as fh:
            data = json.load(fh)
    except (OSError, json.JSONDecodeError) as exc:
        print(json.dumps({"error": f"cannot read {args.data}: {exc}"}))
        return 1
    if not isinstance(data, dict) or not isinstance(data.get("categories"), list):
        print(json.dumps({"error": "audit-data.json needs a 'categories' list"}))
        return 1

    result = compute(data["categories"], min_coverage=args.min_coverage)
    if args.write:
        summary = data.setdefault("summary", {})
        if not isinstance(summary, dict):
            print(json.dumps({"error": "'summary' must be an object"}))
            return 1
        summary["health_score"] = result["health_score"]
        summary["score_coverage"] = {
            "coverage": result["coverage"],
            "status": result["status"],
            "not_measured": result["not_measured"],
        }
        tmp = f"{args.data}.tmp"
        with open(tmp, "w", encoding="utf-8") as fh:
            json.dump(data, fh, indent=2, ensure_ascii=False)
            fh.write("\n")
        os.replace(tmp, args.data)
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
