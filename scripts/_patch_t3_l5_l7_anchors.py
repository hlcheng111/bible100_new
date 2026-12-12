# -*- coding: utf-8 -*-
"""Patch inject ANCHORS + SKIP_V2 for T3 L5–L7."""
from __future__ import annotations

import re
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent


def patch_inject() -> None:
    path = SCRIPTS / "inject_curriculum_reading.py"
    text = path.read_text(encoding="utf-8")
    if '"T4-T3-L7.html"' in text and '"T4-T3-L5.html"' in text:
        print("inject already has L5–L7")
        return
    block = """    "T4-T3-L4.html": [
        r'^[ \\t]*<!-- B100-READING-ANCHOR',
        r'^[ \\t]*<div class="section-card">\\s*\\n[ \\t]*<h2 id="hdr-highlights"',
        r'^[ \\t]*<p class="mother-foreign-hint" id="stdMotherHint"',
    ],
"""
    extra = """    "T4-T3-L4.html": [
        r'^[ \\t]*<!-- B100-READING-ANCHOR',
        r'^[ \\t]*<div class="section-card">\\s*\\n[ \\t]*<h2 id="hdr-highlights"',
        r'^[ \\t]*<p class="mother-foreign-hint" id="stdMotherHint"',
    ],
    "T4-T3-L5.html": [
        r'^[ \\t]*<!-- B100-READING-ANCHOR',
        r'^[ \\t]*<div class="section-card">\\s*\\n[ \\t]*<h2 id="hdr-highlights"',
        r'^[ \\t]*<p class="mother-foreign-hint" id="stdMotherHint"',
    ],
    "T4-T3-L6.html": [
        r'^[ \\t]*<!-- B100-READING-ANCHOR',
        r'^[ \\t]*<div class="section-card">\\s*\\n[ \\t]*<h2 id="hdr-highlights"',
        r'^[ \\t]*<p class="mother-foreign-hint" id="stdMotherHint"',
    ],
    "T4-T3-L7.html": [
        r'^[ \\t]*<!-- B100-READING-ANCHOR',
        r'^[ \\t]*<div class="section-card">\\s*\\n[ \\t]*<h2 id="hdr-highlights"',
        r'^[ \\t]*<p class="mother-foreign-hint" id="stdMotherHint"',
    ],
"""
    if block not in text:
        raise SystemExit("L4 anchor block not found")
    path.write_text(text.replace(block, extra, 1), encoding="utf-8")
    print("patched inject ANCHORS L5–L7")


def patch_skip() -> None:
    path = SCRIPTS / "gen_t4_t3_full_parity.py"
    text = path.read_text(encoding="utf-8")
    m = re.search(r"SKIP_V2\s*=\s*\{([^}]*)\}", text, re.S)
    if not m:
        raise SystemExit("SKIP_V2 not found")
    needed = {f"T4-T3-L{i}" for i in range(1, 8)}
    existing = set(re.findall(r'"([^"]+)"', m.group(1)))
    if needed <= existing:
        print("SKIP_V2 already has L1–L7")
        return
    new_body = "\n    " + ",\n    ".join(f'"{x}"' for x in sorted(existing | needed)) + ",\n"
    path.write_text(text[: m.start(1)] + new_body + text[m.end(1) :], encoding="utf-8")
    print("patched SKIP_V2 →", sorted(existing | needed))


if __name__ == "__main__":
    patch_inject()
    patch_skip()
