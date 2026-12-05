# -*- coding: utf-8 -*-
from pathlib import Path
import runpy
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))
from _t1_parity_packs import LESSONS

need = [
    "truths", "checkboxes", "thicken", "child_do", "advance_html_bits",
    "greek_or_key", "pastor_box", "drill_30s", "b_follow", "c_tools",
    "ai_tools", "excuses", "practice_tips", "prayer_std", "prayer_short",
    "tri", "match", "climb", "quiz", "steps", "teacher", "standard_focus",
    "child_story",
]
for uid, L in LESSONS.items():
    miss = [k for k in need if k not in L or L[k] in (None, "", [], {})]
    print(uid, "miss", miss or "OK", "tri", len(L.get("tri", [])), "steps", len(L.get("steps", [])))

runpy.run_path(str(Path(__file__).resolve().parent / "gen_t4_t1_full_parity.py"), run_name="__main__")

for uid in LESSONS:
    t = (ROOT / "languages/interactive/t4" / f"{uid}.html").read_text(encoding="utf-8")
    checks = {
        "child": "兒童版" in t,
        "adv": "進深版" in t,
        "app": "教師附錄" in t,
        "duo": "duo" in t,
        "self": "self-check-bar" in t,
        "tri": "tri-tbody" in t,
        "img": "image_t1_" in t,
        "nav5": all(x in t for x in ("nav-l1", "nav-b", "nav-c", "nav-practice", "nav-trilingual")),
    }
    bad = [k for k, v in checks.items() if not v]
    print(uid, "FAIL" if bad else "PASS", bad or "")
