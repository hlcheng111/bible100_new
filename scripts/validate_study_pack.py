#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Gate 1 — study_pack JSON + optional .md mother scans (Wave 0+).

Usage:
  python scripts/validate_study_pack.py --file languages/interactive/t4/packs/T4-T1-L1_study_pack.json --strict \\
    --md docs/curriculum/t1/L1.md docs/curriculum/t1/L1.child.md ...
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

# SSOT verse / glossary locks (wave-by-wave fix; --strict fails on hits)
SSOT_FORBIDDEN = [
    ("不致滅亡", "不至滅亡"),
    ("阿門", "阿們"),
    ("籐牌", "盾牌"),
]

# Child / seeker tone bans (soft unless --strict on child md)
CHILD_BANS = ["地獄火湖", "火湖", "今晚離開世界", "墮胎"]


def scan_text(label: str, text: str, strict: bool) -> list[str]:
    errs: list[str] = []
    for bad, good in SSOT_FORBIDDEN:
        if bad in text:
            errs.append(f"{label}: SSOT hit `{bad}` → use `{good}`")
    if "L1.child" in label or label.endswith(".child.md"):
        for ban in CHILD_BANS:
            if ban in text:
                errs.append(f"{label}: child-ban `{ban}`")
    return errs


def validate_pack(path: Path, strict: bool) -> list[str]:
    errs: list[str] = []
    if not path.exists():
        return [f"pack missing: {path}"]
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except Exception as e:
        return [f"pack JSON error: {e}"]

    if not isinstance(data, dict):
        return ["pack root must be object"]

    for key in ("unit_id", "title", "charter"):
        if key not in data:
            errs.append(f"pack missing key: {key}")

    charter = data.get("charter") or {}
    for col in (
        "visual_metaphor",
        "life_pain_point",
        "signature_widget",
        "worship_hook",
        "theology_scope",
        "pastoral_red_lines",
        "teacher_only_items",
    ):
        if not str(charter.get(col) or "").strip():
            errs.append(f"charter.{col} empty")

    blob = json.dumps(data, ensure_ascii=False)
    errs.extend(scan_text(str(path.name), blob, strict))
    return errs


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--file", required=True, help="study_pack.json path")
    ap.add_argument("--md", nargs="*", default=[], help="mother .md paths to scan")
    ap.add_argument("--strict", action="store_true")
    args = ap.parse_args()

    pack = Path(args.file)
    if not pack.is_absolute():
        pack = ROOT / pack

    errs = validate_pack(pack, args.strict)
    for md in args.md:
        p = Path(md)
        if not p.is_absolute():
            p = ROOT / p
        if not p.exists():
            errs.append(f"md missing: {p}")
            continue
        errs.extend(scan_text(str(p.relative_to(ROOT) if p.is_relative_to(ROOT) else p), p.read_text(encoding="utf-8", errors="replace"), args.strict))

    print(f"== validate_study_pack: {pack}")
    if errs:
        for e in errs:
            print(f"  FAIL {e}")
        print(f"SUMMARY FAIL ({len(errs)} issues)")
        return 1 if args.strict or errs else 0
    print("  PASS pack + md scans")
    print("SUMMARY PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
