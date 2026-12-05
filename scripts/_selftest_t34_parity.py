# -*- coding: utf-8 -*-
from pathlib import Path
import re

OUT = Path(__file__).resolve().parents[1] / "languages" / "interactive" / "t4"
NEED = ["duo", "layer-tabbar", "view-l1", "view-practice", "ix-svg", "全 Tab 金標", "object-fit:contain"]
ALL = [f"T4-T3-L{i}" for i in range(1, 9)] + [f"T4-T4-L{i}" for i in range(1, 9)]
ok = True
for uid in ALL:
    path = OUT / f"{uid}.html"
    t = path.read_text(encoding="utf-8")
    miss = [n for n in NEED if n not in t]
    brand = "T3 使徒信經" if "T3" in uid else "T4 全副軍裝"
    active = ("t3 active" in t) if "T3" in uid else ("t4 active" in t)
    m = re.search(r'aria-label="([^"]+)"', t)
    if miss or brand not in t or not active:
        ok = False
        print("FAIL", uid, "miss", miss, "brand", brand in t, "active", active)
    else:
        print("OK", uid, path.stat().st_size, "scene=", m.group(1) if m else "?")
raise SystemExit(0 if ok else 1)
