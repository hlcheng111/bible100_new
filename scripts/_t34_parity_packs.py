# -*- coding: utf-8 -*-
"""T3/T4 gold packs: expand wave3/wave4/thick seeds into T1-parity lesson dicts."""
from __future__ import annotations

import importlib.util
from pathlib import Path

from _t34_expand import expand

SCRIPTS = Path(__file__).resolve().parent

ALL_IDS = [
    "T4-T3-L1", "T4-T3-L2", "T4-T3-L3", "T4-T3-L4",
    "T4-T3-L5", "T4-T3-L6", "T4-T3-L7", "T4-T3-L8",
    "T4-T4-L1", "T4-T4-L2", "T4-T4-L3", "T4-T4-L4",
    "T4-T4-L5", "T4-T4-L6", "T4-T4-L7", "T4-T4-L8",
]

# next/prev fixes (wave3 L4 still pointed at landing)
_NAV_FIX = {
    "T4-T3-L4": {"next": "T4-T3-L5.html", "next_label": "下一課 L5 →"},
    "T4-T3-L8": {"next": "../../t4_t3_landing.html", "next_label": "回 T3 導覽 →"},
    "T4-T4-L4": {"next": "T4-T4-L5.html", "next_label": "下一課 L5 →"},
    "T4-T4-L8": {"next": "../../t4_t4_landing.html", "next_label": "回 T4 導覽 →"},
}

_PATH4 = {
    "T4-T3-L1": ("跟做信經地圖", "聽溫暖教導", "過關檢核", "指向我信父 L2"),
    "T4-T3-L2": ("跟做托天地", "聽溫暖教導", "過關檢核", "背出首句"),
    "T4-T3-L3": ("跟做降生→十架", "聽溫暖教導", "過關檢核", "指向復活 L4"),
    "T4-T3-L4": ("跟做復活升天再來", "聽溫暖教導", "過關檢核", "指向聖靈 L5"),
    "T4-T3-L5": ("跟做聖靈同在", "聽溫暖教導", "過關檢核", "指向教會 L6"),
    "T4-T3-L6": ("跟做屋頂之家", "聽溫暖教導", "過關檢核", "指向相通 L7"),
    "T4-T3-L7": ("跟做握手＋甩脫", "聽溫暖教導", "過關檢核", "指向永生 L8"),
    "T4-T3-L8": ("跟做復活＋望天", "聽溫暖教導", "過關檢核", "信經全劇回顧"),
    "T4-T4-L1": ("跟做站穩＋六件", "聽溫暖教導", "過關檢核", "指向帶子 L2"),
    "T4-T4-L2": ("跟做束帶子", "聽溫暖教導", "過關檢核", "本週說實話檢核"),
    "T4-T4-L3": ("跟做護心鏡", "聽溫暖教導", "過關檢核", "指向福音鞋 L4"),
    "T4-T4-L4": ("跟做穿鞋踏出", "聽溫暖教導", "過關檢核", "本週一步"),
    "T4-T4-L5": ("跟做舉盾", "聽溫暖教導", "過關檢核", "指向頭盔 L6"),
    "T4-T4-L6": ("跟做戴盔", "聽溫暖教導", "過關檢核", "指向寶劍 L7"),
    "T4-T4-L7": ("跟做持經／劍", "聽溫暖教導", "過關檢核", "指向全劇 L8"),
    "T4-T4-L8": ("跟做六件串穿", "聽溫暖教導", "過關檢核", "日常穿戴 SOP"),
}


def _load(mod_name: str, filename: str):
    path = SCRIPTS / filename
    spec = importlib.util.spec_from_file_location(mod_name, path)
    mod = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(mod)
    return mod


def _collect_seeds() -> dict[str, dict]:
    w3 = _load("gen_t4_wave3_b", "gen_t4_wave3_b.py")
    w4 = _load("gen_t4_wave4_l5_l8", "gen_t4_wave4_l5_l8.py")
    th = _load("gen_t4_thick_shell", "gen_t4_thick_shell.py")
    by_id: dict[str, dict] = {}
    for src in (
        getattr(w3, "T3", []),
        getattr(w3, "T4", []),
        getattr(w4, "T3", []),
        getattr(w4, "T4", []),
        [x for x in getattr(th, "A_PILLAR", []) if x["id"].startswith(("T4-T3-", "T4-T4-"))],
    ):
        for cfg in src:
            by_id[cfg["id"]] = cfg  # later sources overwrite duplicates
    return by_id


def build_lessons() -> dict[str, dict]:
    seeds = _collect_seeds()
    out: dict[str, dict] = {}
    missing = []
    for uid in ALL_IDS:
        if uid not in seeds:
            missing.append(uid)
            continue
        seed = dict(seeds[uid])
        if uid in _NAV_FIX:
            seed.update(_NAV_FIX[uid])
        # strip thick-shell SVG inject; gold pages use duo SVG coaches
        seed.pop("extra_html", None)
        pack = expand(seed)
        pack["path4"] = list(_PATH4.get(uid, pack.get("path4") or ["跟做", "教導", "檢核", "行動"]))
        out[uid] = pack
    if missing:
        raise SystemExit(f"missing seeds: {missing}")
    return out


LESSONS = build_lessons()
