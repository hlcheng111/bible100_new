# -*- coding: utf-8 -*-
"""Emit / rebuild T3 L2–L4 packs by calling each lesson builder main().

Also patches inject ANCHORS + SKIP_V2. Run:
  python scripts/_emit_t3_batch_l2_l4.py
"""
from __future__ import annotations

import importlib.util
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = Path(__file__).resolve().parent


def _load(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(mod)
    return mod


def _patch_inject() -> None:
    path = SCRIPTS / "inject_curriculum_reading.py"
    text = path.read_text(encoding="utf-8")
    anchor = '''    "T4-T3-L1.html": [
        r'^[ \\t]*<!-- B100-READING-ANCHOR',
        r'^[ \\t]*<div class="section-card">\\s*\\n[ \\t]*<h2 id="hdr-highlights"',
        r'^[ \\t]*<p class="mother-foreign-hint" id="stdMotherHint"',
    ],
'''
    block = '''    "T4-T3-L1.html": [
        r'^[ \\t]*<!-- B100-READING-ANCHOR',
        r'^[ \\t]*<div class="section-card">\\s*\\n[ \\t]*<h2 id="hdr-highlights"',
        r'^[ \\t]*<p class="mother-foreign-hint" id="stdMotherHint"',
    ],
    "T4-T3-L2.html": [
        r'^[ \\t]*<!-- B100-READING-ANCHOR',
        r'^[ \\t]*<div class="section-card">\\s*\\n[ \\t]*<h2 id="hdr-highlights"',
        r'^[ \\t]*<p class="mother-foreign-hint" id="stdMotherHint"',
    ],
    "T4-T3-L3.html": [
        r'^[ \\t]*<!-- B100-READING-ANCHOR',
        r'^[ \\t]*<div class="section-card">\\s*\\n[ \\t]*<h2 id="hdr-highlights"',
        r'^[ \\t]*<p class="mother-foreign-hint" id="stdMotherHint"',
    ],
    "T4-T3-L4.html": [
        r'^[ \\t]*<!-- B100-READING-ANCHOR',
        r'^[ \\t]*<div class="section-card">\\s*\\n[ \\t]*<h2 id="hdr-highlights"',
        r'^[ \\t]*<p class="mother-foreign-hint" id="stdMotherHint"',
    ],
'''
    if '"T4-T3-L4.html"' in text:
        print("inject ANCHORS already has L2–L4")
        return
    if anchor not in text:
        raise SystemExit("inject L1 anchor block not found for patch")
    path.write_text(text.replace(anchor, block, 1), encoding="utf-8")
    print("patched inject ANCHORS for T3 L1–L4")


def _patch_parity_skip() -> None:
    path = SCRIPTS / "gen_t4_t3_full_parity.py"
    text = path.read_text(encoding="utf-8")
    m = re.search(r"SKIP_V2\s*=\s*\{([^}]*)\}", text, re.S)
    if not m:
        raise SystemExit("SKIP_V2 not found")
    needed = {"T4-T3-L1", "T4-T3-L2", "T4-T3-L3", "T4-T3-L4"}
    body = m.group(1)
    existing = set(re.findall(r'"([^"]+)"', body))
    if needed <= existing:
        print("SKIP_V2 already has L1–L4")
        return
    new_body = "\n    " + ",\n    ".join(f'"{x}"' for x in sorted(existing | needed)) + ",\n"
    text = text[: m.start(1)] + new_body + text[m.end(1) :]
    path.write_text(text, encoding="utf-8")
    print("patched SKIP_V2 →", sorted(existing | needed))


def main() -> None:
    sys.path.insert(0, str(SCRIPTS))
    for n in (2, 3, 4):
        p = SCRIPTS / f"build_t3_l{n}_study_pack.py"
        if not p.exists():
            raise SystemExit(f"missing {p}")
        mod = _load(f"build_t3_l{n}", p)
        print(f"== building L{n} ==")
        mod.main()
    for n in (2, 3, 4):
        p = SCRIPTS / f"gen_t4_t3_l{n}_v2_page.py"
        mod = _load(f"gen_t3_l{n}", p)
        print(f"== generating page L{n} ==")
        mod.generate_lesson(n)
    _patch_inject()
    _patch_parity_skip()
    print("DONE emit batch L2–L4")


if __name__ == "__main__":
    main()
