# -*- coding: utf-8 -*-
"""Generate T4-T3-L10 V2.2.1 page. Run: python scripts/gen_t4_t3_l10_v2_page.py"""
from _gen_t3_creed_page import generate_lesson, register_lesson

register_lesson(
    10,
    {
        "title_zh": "守住核心：從我信到阿們",
        "gest": (
            "✋ 全篇 22 步回顧｜位置 5 守望",
            "✋ Full 22-step review · Position 5 watch",
            "✋ Ôn đủ 22 bước · Vị trí 5 canh cửa",
            "✋ Ulasan 22 langkah · Posisi 5 berjaga",
        ),
        "hdr_a": (
            "🛡️ 三問辨別台",
            "🛡️ Three-question discernment desk",
            "🛡️ Bàn ba câu hỏi phân biệt",
            "🛡️ Meja tiga pertanyaan pembeda",
        ),
        "hdr_b": (
            "🎓 T3→T4 畢業接力",
            "🎓 T3→T4 graduation relay",
            "🎓 Chuyển giao tốt nghiệp T3→T4",
            "🎓 Estafet kelulusan T3→T4",
        ),
        "widget_a": ("stage", "discern_desk"),
        "widget_b": ("grad", "grad_card"),
        "prev": "T4-T3-L9.html",
        "next": "../../t4_t4_landing.html",
        "progress": ("第 10／10 課", "Lesson 10 / 10", "Bài 10／10", "Pelajaran 10／10"),
    },
)

if __name__ == "__main__":
    generate_lesson(10)
