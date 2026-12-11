# -*- coding: utf-8 -*-
"""Export self-contained media prompts from a T4 study pack (kinetic_steps).

Usage:
  python scripts/export_media_prompts.py --file languages/interactive/t4/packs/T4-T1-L1_study_pack.json
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = ROOT / "docs/ACTION_NOTATION_AND_PROMPT_SPEC.md"
OUT_DIR = ROOT / "docs/media_prompts"

UNIVERSAL_HEADER = """You are generating Bible teaching gesture media for Bible100 (B100-KINETIC).
Camera: first-person SAME-DIRECTION view (NOT a mirror). Viewer's LEFT hand = God (deep blue #1d4ed8 + gold rim); RIGHT hand = Humanity (teal #0d9488). Eternal life marker sits UPPER-RIGHT when relevant.
Composition: waist-up HALF body silhouette in soft gray as reference; clear left/right forearm + open palm vectors (not abstract circles).
Hands may: open, join, hold a small red "sin book", stretch into a cross pose with warm central cross glow, rise together, or pray.
Show motion with dashed arrows: rightward flow, drop down, failed bounce-up x3, arc-down rescue, toss-away, rise to upper-right.
NO text, letters, captions, or watermarks inside the image/video frame. Text is added later in the LMS.
Style: clean educational illustration, soft light, high clarity for classroom projection, culturally respectful Christian teaching (not cartoon slapstick).
Keep background simple (soft sky / room wash); focus on torso + arms.
Do not reverse left/right. Do not put God on the right.
Output must work for ZH/EN/VI/ID classrooms with the same image.
If a short clip: 6–8 seconds, locked camera, one gesture phrase, smooth ease-in/out."""


def q(obj, lang="en"):
    if not obj:
        return ""
    if isinstance(obj, str):
        return obj
    return obj.get(lang) or obj.get("en") or obj.get("zh-Hant") or ""


def describe_step(step: dict, i: int) -> str:
    left = step.get("left") or {}
    right = step.get("right") or {}
    flows = step.get("flows") or []
    flow_s = ", ".join(f if isinstance(f, str) else f.get("type", "") for f in flows) or "hold"
    props = step.get("props") or {}
    prop_bits = [k for k, v in props.items() if v]
    return (
        f"Step {i + 1} ({step.get('id', '')}): "
        f"LEFT hand shape={left.get('shape', 'open')} at ({left.get('x')},{left.get('y')}); "
        f"RIGHT hand shape={right.get('shape', 'open')} at ({right.get('x')},{right.get('y')}); "
        f"flows=[{flow_s}]; props={prop_bits or 'none'}. "
        f"Cue EN: {q(step.get('cue'), 'en')}"
    )


def build_md(pack: dict) -> str:
    uid = pack.get("unit_id", "UNKNOWN")
    title = q(pack.get("title"), "zh-Hant")
    pc = pack.get("proto_content") or {}
    kin = pc.get("kinetic_steps") or {}
    steps = kin.get("steps_10") or []
    lines = [
        f"# Media Prompts · {uid}",
        "",
        f"**Title**: {title}  ",
        f"**Source pack**: `languages/interactive/t4/packs/{uid}_study_pack.json`  ",
        f"**Notation**: `docs/ACTION_NOTATION_AND_PROMPT_SPEC.md`  ",
        f"**View**: A (first-person same-direction) · mode `{kin.get('mode_default', 'half')}`",
        "",
        "---",
        "",
        "## 0. Universal header (paste first on every external platform)",
        "",
        "```",
        UNIVERSAL_HEADER,
        "```",
        "",
        "---",
        "",
        "## 1. Classroom cue sheet (4-lang)",
        "",
    ]
    for i, s in enumerate(steps):
        cue = s.get("cue") or {}
        lines.append(f"### {i + 1}. {s.get('id', '')}")
        lines.append(f"- ZH: {q(cue, 'zh-Hant')}")
        lines.append(f"- EN: {q(cue, 'en')}")
        lines.append(f"- VI: {q(cue, 'vi')}")
        lines.append(f"- ID: {q(cue, 'id')}")
        lines.append("")

    lines += [
        "---",
        "",
        "## 2. Static illustration prompts (one image per step · no text in frame)",
        "",
    ]
    for i, s in enumerate(steps):
        lines.append(f"### Still · Step {i + 1}")
        lines.append("")
        lines.append("```")
        lines.append(UNIVERSAL_HEADER)
        lines.append("")
        lines.append("TASK: Single still educational illustration.")
        lines.append(describe_step(s, i))
        lines.append("Freeze the clearest mid-pose of this step. No UI chrome.")
        lines.append("```")
        lines.append("")

    lines += [
        "---",
        "",
        "## 3. 6–8s motion prompts (locked camera)",
        "",
    ]
    for i, s in enumerate(steps):
        lines.append(f"### Clip · Step {i + 1}")
        lines.append("")
        lines.append("```")
        lines.append(UNIVERSAL_HEADER)
        lines.append("")
        lines.append("TASK: 6–8 second motion clip, locked camera, waist-up.")
        lines.append(describe_step(s, i))
        lines.append("Animate only the arms/hands for this single step; ease-in/out; no cuts.")
        lines.append("```")
        lines.append("")

    lines += [
        "---",
        "",
        "## 4. SVG JSON note",
        "",
        "Web runtime reads `proto_content.kinetic_steps.steps_10` via "
        "`B100KineticStage.render` — do not paste JSON into image tools.",
        "",
    ]
    return "\n".join(lines) + "\n"


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--file", required=True, help="Path to *_study_pack.json")
    ap.add_argument("--out", default="", help="Optional output md path")
    args = ap.parse_args()
    pack_path = Path(args.file)
    if not pack_path.is_absolute():
        pack_path = ROOT / pack_path
    pack = json.loads(pack_path.read_text(encoding="utf-8"))
    uid = pack.get("unit_id", pack_path.stem.replace("_study_pack", ""))
    out = Path(args.out) if args.out else OUT_DIR / f"{uid}_prompts.md"
    if not out.is_absolute():
        out = ROOT / out
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(build_md(pack), encoding="utf-8")
    print(f"Wrote {out}")


if __name__ == "__main__":
    main()
