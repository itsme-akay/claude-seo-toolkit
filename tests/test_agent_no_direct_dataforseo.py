"""Subagents have no MCP tools, so their prompts must not tell them to call
DataForSEO MCP tools directly. They use DataForSEO data only when the
orchestrator passes it in, the same rule seo-maps already follows."""

from __future__ import annotations

import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
AGENTS = sorted((ROOT / "agents").glob("*.md"))


def _tools(text: str) -> str:
    match = re.search(r"^tools:\s*(.+)$", text, re.M)
    return match.group(1) if match else ""


@pytest.mark.parametrize("agent", AGENTS, ids=lambda p: p.name)
def test_agents_without_mcp_tools_do_not_call_dataforseo(agent: Path) -> None:
    text = agent.read_text(encoding="utf-8")
    if "mcp__" in _tools(text):
        pytest.skip("agent is granted MCP tools")
    assert not re.search(r"if dataforseo mcp tools are available", text, re.I), (
        f"{agent.name} tells a subagent without MCP tools to call DataForSEO directly"
    )
