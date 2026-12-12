# -*- coding: utf-8 -*-
"""Generate T4-T3-L6 V2.2.1 page. Run: python scripts/gen_t4_t3_l6_v2_page.py"""
from _gen_t3_creed_page import generate_lesson, register_lesson

register_lesson(
    6,
    {
        "title_zh": "三位一體：同一位神",
        "gest": (
            "✋ 本課手勢（回望第 1／4／16 步｜三角三角）",
            "✋ Gestures (Steps 1 / 4 / 16 · three corners)",
            "✋ Động tác (Bước 1／4／16 · ba góc)",
            "✋ Gestur (Langkah 1／4／16 · tiga sudut)",
        ),
        "hdr_a": (
            "🔺 三角三一台",
            "🔺 Trinity triangle desk",
            "🔺 Bàn tam giác Ba Ngôi",
            "🔺 Meja segitiga Tritunggal",
        ),
        "hdr_b": (
            "🙏 一位神 · 三個位格",
            "🙏 One God · three persons",
            "🙏 Một Đức Chúa Trời · ba thân vị",
            "🙏 Satu Allah · tiga pribadi",
        ),
        "widget_a": ("stage", "trinity_desk"),
        "widget_b": ("flip", "triad_cards"),
        "prev": "T4-T3-L5.html",
        "next": "T4-T3-L7.html",
        "progress": ("第 6／10 課", "Lesson 6 / 10", "Bài 6／10", "Pelajaran 6／10"),
    },
)

if __name__ == "__main__":
    generate_lesson(6)
