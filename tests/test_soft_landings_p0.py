#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P0–P2：缺 soft landing 補齊＋共用皮＋modes 指向"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def read(rel: str) -> str:
    return (ROOT / rel).read_text(encoding="utf-8", errors="replace")


SOFT = [
    "languages/_landing/steps.html",
    "school_management/_landing/workbench.html",
    "school_management/_landing/graduation.html",
    "ai_tools/_landing/smart.html",
    "ai_tools/_landing/workbench.html",
    "ai_tools/_landing/ministry.html",
    "ai_tools/_landing/plan.html",
    "qna/_landing/ask.html",
    "qna/_landing/bank.html",
    "bible_study/_landing/commentary.html",
    "bible_study/_landing/interlinear.html",
    "bible_study/_landing/deepen.html",
]


def test_shared_skin_exists():
    css = read("css/b100_zone_landing.css")
    assert "b100-zl__kicker" in css
    assert "b100-zl__actions" in css
    assert "b100-zl__note" in css


def test_soft_landing_files():
    for rel in SOFT:
        p = ROOT / rel
        assert p.is_file(), "missing " + rel
        html = p.read_text(encoding="utf-8", errors="replace")
        assert "b100_zone_landing.css" in html or "_zone_landing_shell.css" in html
        assert "b100-zl" in html or "bs-zl" in html


def test_modes_point_to_soft():
    modes = json.loads(read("config/modes.json"))
    by_id = {m["id"]: m for m in modes["modes"]}

    material = by_id["material"]
    assert any(
        "languages/_landing/steps.html" == i.get("path")
        for i in material["secondaryNav"]
        if isinstance(i, dict)
    )

    school = by_id["school"]
    assert any(i.get("path") == "school_management/_landing/workbench.html" for i in school["secondaryNav"] if isinstance(i, dict))
    assert any(i.get("path") == "school_management/_landing/graduation.html" for i in school["secondaryNav"] if isinstance(i, dict))

    ai = by_id["ai"]
    for focus, path in (
        ("smart", "ai_tools/_landing/smart.html"),
        ("workbench", "ai_tools/_landing/workbench.html"),
        ("ministry", "ai_tools/_landing/ministry.html"),
        ("plan", "ai_tools/_landing/plan.html"),
    ):
        item = next(i for i in ai["secondaryNav"] if i.get("focusZone") == focus)
        assert item["path"] == path, focus

    qna = by_id["qna"]
    assert qna["defaultEntry"]["path"] == "qna/_landing/home.html"
    assert any(i.get("path") == "qna/_landing/ask.html" for i in qna["secondaryNav"] if isinstance(i, dict))
    assert any(i.get("path") == "qna/_landing/bank.html" for i in qna["secondaryNav"] if isinstance(i, dict))


def test_languages_shell_contract_hook():
    html = read("languages/index.html")
    assert "shell_contract.js" in html
    assert "B100ShellContract" in html
    assert 'name="sidebarFrame"' in html or 'id="sidebarFrame"' in html
    assert 'name="contentFrame"' in html or 'id="contentFrame"' in html


def test_audit_docs():
    assert (ROOT / "docs/governance/MODULE_L1_LANDING_AUDIT_V1.md").is_file()
    assert (ROOT / "docs/governance/STANDALONE_CLOUD_READY_V1.md").is_file()
    doc = read("docs/governance/STANDALONE_CLOUD_READY_V1.md")
    assert "languages/index.html" in doc
    assert "B100ShellContract" in doc


if __name__ == "__main__":
    test_shared_skin_exists()
    test_soft_landing_files()
    test_modes_point_to_soft()
    test_languages_shell_contract_hook()
    test_audit_docs()
    print("OK test_soft_landings_p0")
