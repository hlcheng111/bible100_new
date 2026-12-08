# -*- coding: utf-8 -*-
"""S0/S1 sidebar chrome: church + hymn have brand, search/collapse, kit."""
from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def read(rel: str) -> str:
    return (ROOT / rel).read_text(encoding="utf-8")


def main() -> None:
    fails = []
    kit = read("css/b100_sidebar_kit.css")
    chrome = read("js/b100_sidebar_chrome.js")
    if "sb-kit-brand" not in kit:
        fails.append("kit missing sb-kit-brand")
    for needle in (
        "--z-head",
        "sb-kit-l1",
        "sb-mod-study",
        'data-zone="research"',
        "background: #fff !important",
    ):
        if needle not in kit:
            fails.append(f"kit missing rhythm {needle}")
    focus_js = read("js/b100_module_sidebar_focus.js")
    if "FOCUS_KEEP_OPEN = {}" not in focus_js and "var FOCUS_KEEP_OPEN = {}" not in focus_js:
        fails.append("focus js still multi-zone KEEP_OPEN")
    if "層1 全收" not in focus_js and "if (!focus)" not in focus_js:
        fails.append("focus js missing top1 collapse")
    if "B100SidebarChrome" not in chrome:
        fails.append("chrome js missing API")

    cm = read("church_ministry/sidebar_church_layout_v1.html")
    for needle in (
        "sb-kit-brand--cm",
        "sbKitSearch",
        "sbKitCollapseAll",
        "b100_sidebar_chrome.js",
        'href="../index.html"',
    ):
        if needle not in cm:
            fails.append(f"church missing {needle}")
    if "index_v5.html" in cm:
        fails.append("church still links index_v5")

    hy = read("hymn_management/sidebar_lexidao.html")
    for needle in (
        'class="b100-sb-kit"',
        "sb-kit-brand--hymn",
        "sbKitCollapseAll",
        "b100_sidebar_kit.css",
        "b100_sidebar_chrome.js",
        "sb-kit-l1",
    ):
        if needle not in hy:
            fails.append(f"hymn missing {needle}")

    ia = read("docs/governance/SIDEBAR_IA_CONTRACT_V1.md")
    if "S0 行為鎖" not in ia:
        fails.append("SIDEBAR_IA missing S0")
    if "層節奏" not in ia and "S1e" not in ia and "診斷修復" not in ia:
        fails.append("SIDEBAR_IA missing S1e rhythm note")

    a_ssot = read("js/cm_a_menu_ssot.js")
    if "open: true" in a_ssot:
        fails.append("cm_a still open:true (L3 should default closed)")

    for rel, needle in (
        ("bible_study/sidebar.html", "sb-kit-brand--study"),
        ("school_management/sidebar.html", "sb-kit-brand--school"),
        ("ai_tools/sidebar_lab.html", "sb-kit-brand--ai"),
        ("qna/sidebar_landing.html", "sb-kit-brand--qna"),
        ("languages/index_cn.html", "sb-kit-brand--material"),
        ("config/modes.json", "qna/sidebar_landing.html"),
        ("bible_study/_landing/commentary.html", "釋經參讀"),
        ("bible_study/_landing/interlinear.html", "逐字對照"),
        ("bible_study/_landing/deepen.html", "深研問答"),
        ("docs/governance/MODULE_L1_LANDING_AUDIT_V1.md", "獨立成站"),
        ("languages/index_cn.html", "聖經百步"),
    ):
        if needle not in read(rel):
            fails.append(f"{rel} missing {needle}")
    modes = read("config/modes.json")
    if "comprehensive_exegesis_reader.html?book=" in modes.split('"id": "study"')[1].split('"id": "qna"')[0]:
        fails.append("study top2 still jumps straight into commentary desk")

    if fails:
        print("FAIL:")
        for f in fails:
            print(" ", f)
        raise SystemExit(1)
    print("OK: sidebar S1d seven-module rhythm chrome")


if __name__ == "__main__":
    main()
