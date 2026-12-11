# -*- coding: utf-8 -*-
"""Add proto_content.kinetic_steps to T4-T1-L1 pack (additive) and rebuild offline JS."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
JP = ROOT / "languages/interactive/t4/packs/T4-T1-L1_study_pack.json"
JS = ROOT / "languages/interactive/t4/packs/T4-T1-L1_study_pack.js"

Q = lambda zh, en, vi, ind: {"zh-Hant": zh, "en": en, "vi": vi, "id": ind}

LABELS = {
    "left": Q("神", "God", "Chúa", "Allah"),
    "right": Q("人", "Human", "Người", "Manusia"),
    "sin": Q("罪", "Sin", "Tội", "Dosa"),
    "eternal": Q("永生", "Life", "Sống", "Hidup"),
}

# 10-step View A kinetic specs (coords for viewBox 600×310; 6-step remaps via engine/legacy)
K10 = [
    {"id": "k10-01", "mode": "half",
     "left": {"x": 120, "y": 64, "shape": "open"}, "right": {"x": 210, "y": 64, "shape": "open", "dim": True},
     "flows": [], "props": {"cross": False, "sinBook": False, "eternal": False},
     "cue": Q("左手舉起＝神", "Raise left hand = God", "Giơ tay trái = Chúa", "Angkat tangan kiri = Allah")},
    {"id": "k10-02", "mode": "half",
     "left": {"x": 120, "y": 64, "shape": "open"}, "right": {"x": 210, "y": 64, "shape": "open"},
     "flows": [], "props": {},
     "cue": Q("右手舉起＝人", "Raise right hand = Humanity", "Giơ tay phải = Người", "Angkat tangan kanan = Manusia")},
    {"id": "k10-03", "mode": "half",
     "left": {"x": 180, "y": 64, "shape": "join"}, "right": {"x": 236, "y": 64, "shape": "join"},
     "flows": ["rise"], "props": {},
     "cue": Q("雙手升起相接", "Hands rise and join", "Hai tay nâng nối", "Tangan naik dan menyatu")},
    {"id": "k10-04", "mode": "half",
     "left": {"x": 275, "y": 64, "shape": "join"}, "right": {"x": 331, "y": 64, "shape": "join"},
     "flows": ["flow_r"], "props": {"eternal": True},
     "cue": Q("雙手相接右移（神是愛）", "Joined hands move right (God is love)", "Hai tay nối sang phải", "Tangan menyatu ke kanan")},
    {"id": "k10-05", "mode": "half",
     "left": {"x": 120, "y": 64, "shape": "open"}, "right": {"x": 165, "y": 232, "shape": "hold_sin"},
     "flows": ["drop"], "props": {"sinBook": True},
     "cue": Q("右手捧罪書急墜", "Right hand sinks with sin book", "Tay phải mang sách tội chìm", "Tangan kanan turun dengan kitab dosa")},
    {"id": "k10-06", "mode": "half",
     "left": {"x": 120, "y": 64, "shape": "open"}, "right": {"x": 235, "y": 232, "shape": "hold_sin"},
     "flows": ["bounce_fail"], "props": {"sinBook": True},
     "cue": Q("下方三次撞壁無力", "Three failed self-rescue bounces", "Ba lần tự cứu thất bại", "Tiga kali usaha sendiri gagal")},
    {"id": "k10-07", "mode": "half",
     "left": {"x": 208, "y": 232, "shape": "open"}, "right": {"x": 392, "y": 232, "shape": "hold_sin"},
     "flows": ["arc_down"], "props": {"cross": True, "sinBook": True},
     "cue": Q("左手弧線俯就取罪書", "Left hand arcs down to take the sin book", "Tay trái cúi xuống lấy sách tội", "Tangan kiri menukik mengambil dosa")},
    {"id": "k10-08", "mode": "half",
     "left": {"x": 265, "y": 150, "shape": "cross"}, "right": {"x": 335, "y": 150, "shape": "cross"},
     "flows": ["toss"], "props": {"cross": True},
     "cue": Q("拋去罪書＋雙臂成十架", "Toss sin book + arms form the Cross", "Ném sách tội + hai tay thành thập tự", "Buang dosa + lengan jadi Salib")},
    {"id": "k10-09", "mode": "half",
     "left": {"x": 365, "y": 64, "shape": "rise"}, "right": {"x": 420, "y": 64, "shape": "rise"},
     "flows": ["rise"], "props": {"eternal": True},
     "cue": Q("雙手再接向上抬升", "Hands rejoin and rise", "Hai tay nối lại nâng lên", "Tangan menyatu dan naik")},
    {"id": "k10-10", "mode": "half",
     "left": {"x": 418, "y": 64, "shape": "join"}, "right": {"x": 472, "y": 64, "shape": "join"},
     "flows": ["flow_r"], "props": {"eternal": True},
     "cue": Q("並合移向右上永生", "Move together to upper-right eternal life", "Cùng tiến lên phải trên", "Bergerak ke kanan-atas hidup kekal")},
]

# Scale helper for 320×200 (6-step stage) from 600×310 coords
def scale6(step: dict) -> dict:
    sx, sy = 320 / 600, 200 / 310
    out = json.loads(json.dumps(step))
    for side in ("left", "right"):
        h = out.get(side) or {}
        if "x" in h:
            h["x"] = round(h["x"] * sx)
        if "y" in h:
            h["y"] = round(h["y"] * sy)
        out[side] = h
    return out


def main() -> None:
    pack = json.loads(JP.read_text(encoding="utf-8"))
    pc = pack.setdefault("proto_content", {})
    steps = []
    for i, s in enumerate(K10):
        row = dict(s)
        row["labels"] = LABELS
        row["index"] = i
        row["view_10"] = {"w": 600, "h": 310}
        row["view_6"] = scale6(s)
        row["view_6"]["labels"] = LABELS
        row["view_6"]["cue"] = s["cue"]
        steps.append(row)
    # 6-core indices into 10-step: 神／人／同在／罪／十架／永生
    pc["kinetic_steps"] = {
        "view": "A",
        "mode_default": "half",
        "map_6_from_10": [0, 1, 2, 4, 6, 9],
        "steps_10": steps,
    }
    pack["updated"] = "2026-12-11"
    digest = hashlib.sha256(
        json.dumps(pack, ensure_ascii=False, sort_keys=True).encode("utf-8")
    ).hexdigest()[:12]
    pack["content_hash"] = digest
    JP.write_text(json.dumps(pack, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    uid = pack["unit_id"]
    js = (
        "/* Auto-built offline study pack — do not network-fetch */\n"
        "(function (g) {\n"
        "  g.B100_T4_STUDY_PACKS = g.B100_T4_STUDY_PACKS || {};\n"
        f"  g.B100_T4_STUDY_PACKS[{json.dumps(uid)}] = {json.dumps(pack, ensure_ascii=False)};\n"
        f"  g.B100_STUDY_PACK = g.B100_T4_STUDY_PACKS[{json.dumps(uid)}];\n"
        "})(typeof window !== 'undefined' ? window : globalThis);\n"
    )
    JS.write_text(js, encoding="utf-8")
    print("kinetic_steps OK hash=", digest, "n=", len(steps))


if __name__ == "__main__":
    main()
