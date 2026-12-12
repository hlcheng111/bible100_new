# -*- coding: utf-8 -*-
"""Generate T4-T3-L8 V2.2.1 page. Run: python scripts/gen_t4_t3_l8_v2_page.py"""
from _gen_t3_creed_page import generate_lesson, register_lesson

register_lesson(
    8,
    {
        "title_zh": "聖徒相通＋罪得赦免",
        "gest": (
            "✋ 本課手勢（第 18–19 步｜位置 4）",
            "✋ Gesture (Steps 18–19 · Position 4)",
            "✋ Động tác (Bước 18–19 · Vị trí 4)",
            "✋ Gestur (Langkah 18–19 · Posisi 4)",
        ),
        "hdr_a": (
            "🤝 相通＋赦免台",
            "🤝 Communion + forgiveness desk",
            "🤝 Bàn thông công + tha thứ",
            "🤝 Meja persekutuan + pengampunan",
        ),
        "hdr_b": (
            "🕊️ 平安 × 界線",
            "🕊️ Peace × Boundary",
            "🕊️ Bình an × Ranh giới",
            "🕊️ Damai × Batas",
        ),
        "widget_a": ("stage", "communion_desk"),
        "widget_b": ("flip", "forgive_cards"),
        "prev": "T4-T3-L7.html",
        "next": "T4-T3-L9.html",
        "progress": ("第 8／10 課", "Lesson 8 / 10", "Bài 8／10", "Pelajaran 8／10"),
    },
)

if __name__ == "__main__":
    generate_lesson(8)
