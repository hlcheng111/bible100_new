# -*- coding: utf-8 -*-
"""Generate T4 屬靈軍裝 L1–L10 pages at T3-gold parity (body order: 頭・胸・腰・腳・左手・右手).

Uses: gen_t4_t3_full_parity.render（同一頁面模板）+ scripts/_t4_parity_packs.py + scripts/_t4_parity_scenes.py
Run: python scripts/gen_t4_t4_full_parity.py   （結尾自動注入 docs/curriculum/t4 母稿）
舊 8 課生成器 gen_t4_t34_full_parity.py 已停用於 T4（不刪）；不要重跑 _emit_t3_t4_landings.py。
"""
from __future__ import annotations

import sys
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPTS))
from _t4_parity_packs import ALL_IDS, LESSONS  # noqa: E402
from _t4_parity_scenes import get_scene  # noqa: E402
from gen_t4_t3_full_parity import OUT, render  # noqa: E402
from inject_curriculum_reading import inject_all  # noqa: E402

SHELL_T4 = {
    "logo": "T4",
    "brand_sub": "T4 屬靈軍裝",
    "pills": """        <a class="mini-tab" href="../../t4_t1_landing.html">T1 316</a>
        <a class="mini-tab" href="../../t4_t2_landing.html">T2 主禱文</a>
        <a class="mini-tab" href="../../t4_t3_landing.html">T3 信經</a>
        <a class="mini-tab active" href="../../t4_t4_landing.html">T4 軍裝</a>""",
    "landing": "../../t4_t4_landing.html",
    "landing_label": "T4 導覽",
    "map_label": "T4 穿戴架",
    "first": "T4-T4-L1.html",
    "first_label": "T4-L1 全套",
    "worship_en": "In Sunday Worship · Putting On the Armor",
    "pastor_note": "動作只幫助記住；軍裝是神所賜的，本體是基督。爭戰的對象不是人；寶劍只指向謊言，不指向人。宗派議題依所屬教會立場。",
    "old_ch": "../../cn/T4/chapters/chapter13.html",
    "old_ch_label": "舊 ch13 全文",
}


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    for uid in ALL_IDS:
        path = OUT / f"{uid}.html"
        html = render(LESSONS[uid], shell=SHELL_T4, scene=get_scene)
        path.write_text(html, encoding="utf-8")
        need = ["layer-tabbar", "view-l1", "view-b", "view-c", "view-practice", "view-trilingual", "self-check-bar", "duo", "STEPS"]
        miss = [n for n in need if n not in html]
        print(f"OK {path.name} bytes={path.stat().st_size} miss={miss or '-'}")
    inject_all(track="t4")


if __name__ == "__main__":
    main()
