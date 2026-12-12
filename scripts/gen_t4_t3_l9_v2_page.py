# -*- coding: utf-8 -*-
"""Generate T4-T3-L9 V2.2.1 page. Run: python scripts/gen_t4_t3_l9_v2_page.py"""
from _gen_t3_creed_page import generate_lesson, register_lesson

register_lesson(
    9,
    {
        "title_zh": "身體復活＋永生。阿們",
        "gest": (
            "✋ 本課手勢（第 20–22 步｜位置 5）",
            "✋ Gesture (Steps 20–22 · Position 5)",
            "✋ Động tác (Bước 20–22 · Vị trí 5)",
            "✋ Gestur (Langkah 20–22 · Posisi 5)",
        ),
        "hdr_a": (
            "🌱 復活＋永生台",
            "🌱 Resurrection + life desk",
            "🌱 Bàn sống lại + sự sống",
            "🌱 Meja kebangkitan + hidup",
        ),
        "hdr_b": (
            "🙏 阿們 × 安慰",
            "🙏 Amen × Comfort",
            "🙏 A-men × An ủi",
            "🙏 Amin × Penghiburan",
        ),
        "widget_a": ("stage", "hope_desk"),
        "widget_b": ("flip", "hope_cards"),
        "prev": "T4-T3-L8.html",
        "next": "T4-T3-L10.html",
        "progress": ("第 9／10 課", "Lesson 9 / 10", "Bài 9／10", "Pelajaran 9／10"),
    },
)

if __name__ == "__main__":
    generate_lesson(9)
