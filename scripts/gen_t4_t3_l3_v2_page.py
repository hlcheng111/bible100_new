# -*- coding: utf-8 -*-
"""Generate T4-T3-L3 V2.2.1 page. Run: python scripts/gen_t4_t3_l3_v2_page.py"""
from _gen_t3_creed_page import generate_lesson, register_lesson

register_lesson(
    3,
    {
        "title_zh": "我信我主耶穌基督：從降生到十架",
        "gest": (
            "✋ 本課手勢（第 4–9 步｜位置 2）",
            "✋ Gestures (Steps 4–9 · Position 2)",
            "✋ Động tác (Bước 4–9 · Vị trí 2)",
            "✋ Gestur (Langkah 4–9 · Posisi 2)",
        ),
        "hdr_a": (
            "🎬 馬槽→十架三幕台",
            "🎬 Manger-to-cross three scenes",
            "🎬 Ba màn máng cỏ → thập tự",
            "🎬 Tiga babak palungan → salib",
        ),
        "hdr_b": (
            "🕊️ 主・基督・獨生子",
            "🕊️ Lord · Christ · Only Son",
            "🕊️ Chúa · Đấng Christ · Con Một",
            "🕊️ Tuhan · Kristus · Anak Tunggal",
        ),
        "widget_a": ("stage", "nativity_cross"),
        "widget_b": ("flip", "name_cards"),
        "prev": "T4-T3-L2.html",
        "next": "T4-T3-L4.html",
        "progress": ("第 3／10 課", "Lesson 3 / 10", "Bài 3／10", "Pelajaran 3／10"),
    },
)

if __name__ == "__main__":
    generate_lesson(3)
