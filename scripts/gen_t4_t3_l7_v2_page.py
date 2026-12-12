# -*- coding: utf-8 -*-
"""Generate T4-T3-L7 V2.2.1 page. Run: python scripts/gen_t4_t3_l7_v2_page.py"""
from _gen_t3_creed_page import generate_lesson, register_lesson

register_lesson(
    7,
    {
        "title_zh": "我信聖而公之教會",
        "gest": (
            "✋ 本課手勢（第 17 步｜位置 4）",
            "✋ Gesture (Step 17 · Position 4)",
            "✋ Động tác (Bước 17 · Vị trí 4)",
            "✋ Gestur (Langkah 17 · Posisi 4)",
        ),
        "hdr_a": (
            "🏠 聖·公·一 家屋台",
            "🏠 Holy·Catholic·One home desk",
            "🏠 Bàn nhà Thánh·Công·Một",
            "🏠 Meja rumah Kudus·Am·Satu",
        ),
        "hdr_b": (
            "👨‍👩‍👧‍👦 教會是家",
            "👨‍👩‍👧‍👦 Church is family",
            "👨‍👩‍👧‍👦 Hội Thánh là gia đình",
            "👨‍👩‍👧‍👦 Gereja adalah keluarga",
        ),
        "widget_a": ("stage", "church_desk"),
        "widget_b": ("flip", "family_cards"),
        "prev": "T4-T3-L6.html",
        "next": "T4-T3-L8.html",
        "progress": ("第 7／10 課", "Lesson 7 / 10", "Bài 7／10", "Pelajaran 7／10"),
    },
)

if __name__ == "__main__":
    generate_lesson(7)
