#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""I18N 鎖 V1：兩河文件存在；頂欄 pack 四語；範本頁存在。"""
from __future__ import annotations

import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
LOCALES = ("zh-Hant", "en", "vi", "id")

EXEMPLARS = [
    "docs/governance/I18N_LOCK_V1.md",
    "index.html",
    "js/hub_chrome_i18n_pack.js",
    "js/b100_chrome_i18n.js",
    "church_ministry/sidebar_church_layout_v1.html",
    "church_ministry/js/cm_chrome_i18n_pack.js",
    "languages/_landing/home.html",
    "bible_study/_landing/home.html",
    "docs/curriculum/mothers/T4-T1-L1.md",
    "languages/interactive/t4/T4-T1-L1.html",
    "languages/vi/T4/chapters/chapter1.html",
    "languages/id/T4/chapters/chapter1.html",
]


def main() -> int:
    fails = 0
    for rel in EXEMPLARS:
        p = REPO / rel
        if not p.is_file():
            print(f"FAIL: missing exemplar {rel}", file=sys.stderr)
            fails += 1

    pack = (REPO / "js/hub_chrome_i18n_pack.js").read_text(encoding="utf-8", errors="replace")
    if "function row(zh, en, vi, id)" not in pack and "function row(zh,en,vi,id)" not in pack:
        # allow spaced variants
        if not re.search(r"function\s+row\s*\(\s*zh\s*,\s*en\s*,\s*vi\s*,\s*id\s*\)", pack):
            print("FAIL: hub_chrome_i18n_pack missing row(zh,en,vi,id)", file=sys.stderr)
            fails += 1

    # spot-check a few keys have all four locale keys in returned object shape
    if "'zh-Hant': zh" not in pack or "en: en" not in pack:
        print("FAIL: hub pack row() must map zh-Hant/en/vi/id", file=sys.stderr)
        fails += 1
    for loc in LOCALES:
        if loc == "zh-Hant":
            if "'zh-Hant'" not in pack and '"zh-Hant"' not in pack:
                print("FAIL: pack missing zh-Hant", file=sys.stderr)
                fails += 1
        elif f"{loc}:" not in pack and f"'{loc}'" not in pack:
            print(f"FAIL: pack missing locale marker {loc}", file=sys.stderr)
            fails += 1

    doc = (REPO / "docs/governance/I18N_LOCK_V1.md").read_text(encoding="utf-8", errors="replace")
    for needle in ("兩條河", "鎖 A", "鎖 B", "鎖 C", "languages/_landing/home.html", "hub_chrome_i18n_pack"):
        if needle not in doc:
            print(f"FAIL: I18N_LOCK_V1.md missing {needle!r}", file=sys.stderr)
            fails += 1

    sidebar = (REPO / "church_ministry/sidebar_church_layout_v1.html").read_text(
        encoding="utf-8", errors="replace"
    )
    if "data-i18n" not in sidebar or "data-i18n-bridge" not in sidebar:
        print("FAIL: church sidebar exemplar missing data-i18n / bridge", file=sys.stderr)
        fails += 1

    if fails:
        return 1
    print("OK: I18N lock V1 exemplars + hub pack four-locale shape.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
