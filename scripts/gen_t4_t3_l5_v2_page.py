# -*- coding: utf-8 -*-
"""Generate T4-T3-L5 V2.2.1 page. Run: python scripts/gen_t4_t3_l5_v2_page.py"""
from _gen_t3_creed_page import generate_lesson, register_lesson

register_lesson(
    5,
    {
        "title_zh": "我信聖靈",
        "gest": (
            "✋ 本課手勢（第 16 步｜位置 3）",
            "✋ Gesture (Step 16 · Position 3)",
            "✋ Động tác (Bước 16 · Vị trí 3)",
            "✋ Gestur (Langkah 16 · Posisi 3)",
        ),
        "hdr_a": (
            "🕊️ 聖靈三件事台",
            "🕊️ Spirit's three works desk",
            "🕊️ Bàn ba việc của Thánh Linh",
            "🕊️ Meja tiga karya Roh Kudus",
        ),
        "hdr_b": (
            "🍇 果子 × 位格",
            "🍇 Fruit × Person",
            "🍇 Trái × Thân vị",
            "🍇 Buah × Pribadi",
        ),
        "widget_a": ("stage", "spirit_desk"),
        "widget_b": ("flip", "fruit_cards"),
        "prev": "T4-T3-L4.html",
        "next": "T4-T3-L6.html",
        "progress": ("第 5／10 課", "Lesson 5 / 10", "Bài 5／10", "Pelajaran 5／10"),
    },
)

if __name__ == "__main__":
    generate_lesson(5)
