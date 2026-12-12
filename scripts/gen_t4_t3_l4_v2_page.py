# -*- coding: utf-8 -*-
"""Generate T4-T3-L4 V2.2.1 page. Run: python scripts/gen_t4_t3_l4_v2_page.py"""
from _gen_t3_creed_page import generate_lesson, register_lesson

register_lesson(
    4,
    {
        "title_zh": "復活、升天、再來與審判",
        "gest": (
            "✋ 本課手勢（第 10–15 步｜位置 2）",
            "✋ Gestures (Steps 10–15 · Position 2)",
            "✋ Động tác (Bước 10–15 · Vị trí 2)",
            "✋ Gestur (Langkah 10–15 · Posisi 2)",
        ),
        "hdr_a": (
            "📈 最低到至高四站曲線台",
            "📈 Lowest-to-highest four stations",
            "📈 Bốn trạm đường cong từ thấp đến cao",
            "📈 Empat stasiun kurva dari terendah ke tertinggi",
        ),
        "hdr_b": (
            "🌅 已經得勝 × 尚未完全",
            "🌅 Already won × not yet complete",
            "🌅 Đã thắng × chưa trọn",
            "🌅 Sudah menang × belum sempurna",
        ),
        "widget_a": ("stage", "curve_desk"),
        "widget_b": ("flip", "hope_cards"),
        "prev": "T4-T3-L3.html",
        "next": "T4-T3-L5.html",
        "progress": ("第 4／10 課", "Lesson 4 / 10", "Bài 4／10", "Pelajaran 4／10"),
    },
)

if __name__ == "__main__":
    generate_lesson(4)
