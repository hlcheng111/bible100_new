# -*- coding: utf-8 -*-
"""Generate T4-T3-L2 V2.2.1 page. Run: python scripts/gen_t4_t3_l2_v2_page.py"""
from _gen_t3_creed_page import generate_lesson, register_lesson

register_lesson(
    2,
    {
        "title_zh": "我信上帝，全能的父，創造天地的主",
        "gest": (
            "✋ 本課手勢（第 1–3 步｜位置 1）",
            "✋ Gestures (Steps 1–3 · Position 1)",
            "✋ Động tác (Bước 1–3 · Vị trí 1)",
            "✋ Gestur (Langkah 1–3 · Posisi 1)",
        ),
        "hdr_a": (
            "🏔️ 三步尋根台",
            "🏔️ Three-step roots desk",
            "🏔️ Bàn tìm cội nguồn ba bước",
            "🏔️ Meja tiga langkah mencari akar",
        ),
        "hdr_b": (
            "📜 父的三層意義 × 神的名字",
            "📜 Three layers of Father × Names of God",
            "📜 Ba tầng ý nghĩa Cha × Danh Chúa",
            "📜 Tiga lapis Bapa × Nama Allah",
        ),
        "widget_a": ("stage", "root_desk"),
        "widget_b": ("flip", "names_cards"),
        "prev": "T4-T3-L1.html",
        "next": "T4-T3-L3.html",
        "progress": ("第 2／10 課", "Lesson 2 / 10", "Bài 2／10", "Pelajaran 2／10"),
    },
)

if __name__ == "__main__":
    generate_lesson(2)
