# -*- coding: utf-8 -*-
"""Build T4-T4-L2..L10 study packs + thin reading i18n from _DRAFT.

Run:
  python scripts/build_t4_armor_batch_packs.py
  python scripts/build_t4_armor_batch_packs.py --only 2 5 10
"""
from __future__ import annotations

import argparse
import html as _html
import re

from _t4_armor_common import (
    base_pack_shell,
    load_canon_verses,
    q,
    safety_appendix_common,
    scripture_from_key,
    write_pack,
    write_reading_i18n,
)
from _t4_parity_packs import ARMOR as _ARMOR, GALLERY, LESSONS, _DRAFT

HERO_KEY: dict[int, str] = {
    2: "45:8:1",
    3: "47:5:21",
    4: "43:14:6",
    5: "49:2:14",
    6: "58:12:2",
    7: "58:4:12",
    8: "49:6:13",
    9: "49:6:18",
    10: "50:1:6",
}

MEMORY_EXTRA: dict[int, tuple[str, ...]] = {
    2: ("49:6:17", "52:5:8"),
    3: ("49:6:14", "20:4:23"),
    4: ("49:6:14", "49:4:15"),
    5: ("49:6:15", "45:5:8"),
    6: ("49:6:16", "19:112:7"),
    7: ("49:6:17", "19:119:11"),
    8: ("49:6:14", "46:12:26"),
    9: ("49:6:16", "46:12:26"),
    10: ("49:6:10", "49:6:13"),
}

TITLE_EN: dict[int, str] = {
    2: "The Helmet of Salvation",
    3: "Breastplate of Righteousness",
    4: "Belt of Truth",
    5: "Shoes of the Gospel of Peace",
    6: "Shield of Faith",
    7: "Sword of the Spirit",
    8: "Gaps & Mutual Cover",
    9: "Prayer in the Spirit Together",
    10: "Lifelong Putting On the Armor",
}

TITLE_VI: dict[int, str] = {
    2: "Mão Cứu Rỗi",
    3: "Giáp Công Bình Che Ngực",
    4: "Đai Lẽ Thật",
    5: "Giày Tin Lành Bình An",
    6: "Khiên Đức Tin",
    7: "Gươm Thánh Linh",
    8: "Hở & Bổ Khuyết Lẫn Nhau",
    9: "Cầu Nguyện Trong Thánh Linh Cùng Nhau",
    10: "Mặc Giáp Suốt Đời",
}

TITLE_ID: dict[int, str] = {
    2: "Ketopong Keselamatan",
    3: "Pelindung Kebenaran",
    4: "Sabuk Kebenaran",
    5: "Sepatu Injil Damai",
    6: "Perisai Iman",
    7: "Pedang Roh",
    8: "Celah & Saling Menutup",
    9: "Berdoa dalam Roh Bersama",
    10: "Mengenakan Perlengkapan Seumur Hidup",
}

READING_SECTIONS = 6


def _draft(zh: str, en: str | None = None) -> dict[str, str]:
    """zh-Hant SSOT + non-CJK stubs for EN/VI/ID (Gate 2.5)."""
    e = en or "AI draft | needs review — see Chinese text."
    return q(zh, e, e, e)


def _armor_positions(n: int) -> list[dict]:
    lesson = LESSONS[f"T4-T4-L{n}"]
    positions: list[dict] = []
    for step in lesson["steps"]:
        if "_armor" in step:
            ar = step["_armor"]
            zh, gesture, en_g, vi_g, _pos = _ARMOR[ar]
            positions.append(
                {
                    "id": f"s{ar}",
                    "icon": "🦶" if ar == 0 else "🛡️",
                    "badge": q(f"第 {ar} 步", f"Step {ar}", f"Bước {ar}", f"Langkah {ar}"),
                    "label": q(zh, en_g, vi_g, en_g),
                    "creed": _draft(step["script"], step.get("qaA", "")[:80] or "Teaching line (draft)."),
                    "steps": q(gesture, en_g, vi_g, en_g),
                    "worship": _draft(step.get("chip", "敬拜"), "Sunday worship link (draft)."),
                    "join": _draft(step.get("qaA", ""), "Apply this step in daily life (draft)."),
                }
            )
        else:
            zh, en, vi = step.get("_tri", ("", "", ""))
            label = zh or step.get("title", step.get("chip", ""))
            positions.append(
                {
                    "id": f"x{len(positions)}",
                    "icon": "⛪" if step.get("stage") == "worship" else "🎯",
                    "badge": q(step.get("chip", ""), en or step.get("chip", ""), vi or step.get("chip", ""), en or ""),
                    "label": q(label, en or label, vi or label, en or label),
                    "creed": _draft(step["script"]),
                    "steps": _draft(step.get("action", ""), en or "Gesture (draft)."),
                    "worship": _draft(step.get("verses", ""), "Scripture reference."),
                    "join": _draft(step.get("qaA", "")),
                }
            )
    return positions


def _flip_items(n: int) -> list[dict]:
    d = _DRAFT[n]
    items = []
    for i, truth in enumerate(d.get("truths", [])[:4]):
        items.append(
            {
                "id": f"t{i + 1}",
                "front": q(f"重點 {i + 1}？", f"Key point {i + 1}?", f"Key point {i + 1}?", f"Key point {i + 1}?"),
                "back": _draft(truth, f"Truth {i + 1} for this armor piece (AI draft)."),
            }
        )
    while len(items) < 4 and d.get("excuses"):
        ex = d["excuses"][len(items) % len(d["excuses"])]
        items.append(
            {
                "id": f"e{len(items)}",
                "front": _draft(ex["q"], "Common pushback (draft)."),
                "back": _draft(ex["a"], "Pastoral response (draft)."),
            }
        )
    return items[:4]


def _quiz_pack(n: int, primary_key: str) -> list[dict]:
    raw = _DRAFT[n]["quiz"]
    items = []
    for i, row in enumerate(raw):
        question, opts, ans, tip = row
        options_en = [f"Choice {j + 1}" for j in range(len(opts))]
        items.append(
            {
                "id": f"t4l{n}-q{i + 1}",
                "verse_key": primary_key,
                "question": _draft(question, f"Quiz {i + 1} for lesson {n} (AI draft)."),
                "options": {
                    "zh-Hant": list(opts),
                    "en": options_en,
                    "vi": options_en[:],
                    "id": options_en[:],
                },
                "answer_index": ans,
                "explanation": _draft(tip, "See Chinese explanation; matches source slides."),
            }
        )
    return items


def _gestures(n: int) -> list[dict]:
    lesson = LESSONS[f"T4-T4-L{n}"]
    rows = []
    for step in lesson["steps"]:
        if "_armor" in step:
            ar = step["_armor"]
            zh, gesture, en_g, vi_g, _ = _ARMOR[ar]
            rows.append(
                {
                    "step": ar,
                    "title": q(f"第 {ar} 步｜{zh}", f"Step {ar} · {en_g}", f"Bước {ar} · {zh}", f"Langkah {ar} · {en_g}"),
                    "cue": q(gesture, en_g, "(draft) " + vi_g, en_g),
                    "verse_ref": step.get("verses", "Eph 6:10–18"),
                    "desc": q(
                        "本課本建議・待校對；跟著亮起的人形部位做手勢。",
                        "Lesson gesture draft · follow the lit body map.",
                        "Động tác gợi ý · theo sơ đồ cơ thể.",
                        "Gerakan saran · ikuti peta tubuh.",
                    ),
                }
            )
    if not rows and n == 8:
        for ar in range(8):
            zh, gesture, en_g, vi_g, _ = _ARMOR[ar]
            rows.append(
                {
                    "step": ar,
                    "title": q(f"第 {ar} 步｜{zh}", f"Step {ar} · {en_g}", f"Bước {ar}", f"Langkah {ar}"),
                    "cue": q(gesture, en_g, vi_g, en_g),
                    "verse_ref": "Eph 6:10–18",
                    "desc": q("經文次序走位。", "Scripture order walk-through.", "Thứ tự Kinh Thánh.", "Urutan Alkitab."),
                }
            )
    return rows


def _climb_match(n: int) -> tuple[list, list]:
    d = _DRAFT[n]
    climb_qs = []
    for row in d.get("climb", []):
        climb_qs.append(
            {
                "q": _draft(row["q"], "True/false check (draft)."),
                "ans": row["ans"],
            }
        )
    match_pairs = []
    for row in d.get("match", []):
        match_pairs.append(
            {
                "left": _draft(row["left"], row["left"] if re.fullmatch(r"[A-Za-z0-9 .,'-]+", row["left"]) else "Left (draft)"),
                "right": _draft(row["right"], "Right (draft)"),
            }
        )
    return climb_qs, match_pairs


def _thin_reading_i18n(n: int, verses: dict, primary_key: str) -> dict[str, dict[str, str]]:
    d = _DRAFT[n]
    te = TITLE_EN[n]
    tit_zh = d["title"]
    tit_line = f"{tit_zh} / L{n} &middot; Lesson {n} of 10"

    def vt(field: str) -> str:
        return _html.escape(verses[primary_key][field], quote=False)

    def sec(title_en: str, body_en: str) -> str:
        return (
            f'<section class="b100r-sec tone-plain"><h3>{_html.escape(title_en)}</h3>'
            f"<p>{_html.escape(body_en)}</p></section>"
        )

    en_html = (
        f"<h2>{_html.escape(te)} &middot; Lesson {n} of 10</h2>"
        + sec(
            "1. Opening",
            f"This lesson focuses on {te}. Full Chinese mother text appears in the reading panel after curriculum inject.",
        )
        + sec(
            "2. Sunday worship bridge",
            "Map this armor piece to your church's worship (follow your church's order of service).",
        )
        + sec(
            "3. Scripture & faith context",
            "Use the hero memory verse and gesture steps on the Standard tab; canon text is locked.",
        )
        + sec("4. First steps", "One picture and one action this week — see the Standard tab action line.")
        + sec("5. Source highlights", "Source slides and gestures are summarized on the lesson page.")
        + sec("6. Pastoral care", "Receive heavy stories gently; refer through church care; crisis does not wait.")
        + f'<blockquote class="b100r-verse">"{vt("kjv")}"</blockquote>'
    )

    vi_html = (
        f"<h2>{TITLE_VI[n]} &middot; Bài {n} / 10</h2>"
        + sec("1. Mở đầu", "AI draft; full reading from inject. " + te)
        + sec("2. Chúa Nhật", "Worship bridge (follow your church).")
        + sec("3. Kinh Thánh", "Faith context — see standard tab pack.")
        + sec("4. Bước đầu", "One picture and one action this week.")
        + sec("5. Nguồn", "Source slide highlights.")
        + sec("6. Chăm sóc", "Pastoral boundaries; refer crisis per church policy.")
        + f'<blockquote class="b100r-verse">"{vt("vi1934")}"</blockquote>'
    )

    id_html = (
        f"<h2>{TITLE_ID[n]} &middot; Pelajaran {n} dari 10</h2>"
        + sec("1. Pembuka", "AI draft; full reading from inject. " + te)
        + sec("2. Ibadah Minggu", "Worship bridge (follow your church).")
        + sec("3. Kitab suci", "Faith context — see standard tab pack.")
        + sec("4. Langkah pertama", "One picture and one action this week.")
        + sec("5. Sorotan sumber", "Source slide highlights.")
        + sec("6. Pendampingan", "Pastoral boundaries; refer crisis per church policy.")
        + f'<blockquote class="b100r-verse">"{vt("id_ayt")}"</blockquote>'
    )

    return {
        "en": {"summary": "Full reading (quiet time)", "meta": "~6 sections · thin draft", "html": en_html},
        "vi": {"summary": "Bài đọc đầy đủ", "meta": "~6 mục · bản nháp", "html": vi_html},
        "id": {"summary": "Bacaan lengkap", "meta": "~6 bagian · draf tipis", "html": id_html},
    }


def build_lesson_pack(n: int, verses: dict) -> None:
    unit_id = f"T4-T4-L{n}"
    d = _DRAFT[n]
    primary = HERO_KEY[n]
    mem_keys = [primary, *MEMORY_EXTRA.get(n, ())]
    for k in mem_keys:
        if k not in verses:
            raise KeyError(f"{unit_id}: missing canon key {k}")

    hero = d.get("hero_img") or GALLERY[0]
    gallery = d.get("gallery") or GALLERY[:3]
    quick = d["quick"]
    climb_qs, match_pairs = _climb_match(n)

    pack = base_pack_shell(
        unit_id=unit_id,
        title=q(d["title"], TITLE_EN[n], TITLE_VI[n], TITLE_ID[n]),
        hero=hero,
        child=hero,
        gallery=gallery[:4],
        scripture_primary=scripture_from_key(verses, primary),
        memory_keys=mem_keys,
        can_do=_draft(d["goal"], f"By end of lesson {n}: practice gestures and one line ({TITLE_EN[n]})."),
        hymn_refs=[
            q("《主是我倚靠》", "A Mighty Fortress Is Our God", "Là Chúa Nương Nhờ", "Benteng Allah"),
        ],
        rag_boundary=_draft(d["pastor_risk"], "Pastoral boundary for this lesson (AI draft)."),
    )

    pack["slides"] = [
        {
            "slide_no": 1,
            "layout": "hero",
            "title": _draft(quick[0], f"L{n} · {TITLE_EN[n]}"),
            "bullets": {
                "zh-Hant": [quick[2], d["role"]],
                "en": ["Take-home line (draft)", "Role (draft)"],
                "vi": ["Take-home line (draft)", "Role (draft)"],
                "id": ["Take-home line (draft)", "Role (draft)"],
            },
            "speaker_note": _draft(d["recruit"], "Teacher notes (draft)."),
        },
    ]

    proto: dict = {
        "hero_lead": _draft(d["one"], f"Lesson {n} core idea ({TITLE_EN[n]})."),
        "worship_bridge": q(
            f"⛪ 主日：{d['worship']}（依所屬教會程序）",
            "⛪ Sunday: map this piece to worship (follow your church).",
            "⛪ Sunday: map this piece to worship (follow your church).",
            "⛪ Sunday: map this piece to worship (follow your church).",
        ),
        "take_home": _draft(quick[2], "One line to carry this week (draft)."),
        "micro_theater": _draft(d["cue"], "Gesture cue line (draft)."),
        "one_action": _draft(d["path4"][-1], "This week's action (draft)."),
        "prayer_std": _draft(d["prayer_std"], "Closing prayer (AI draft; pastor review)."),
        "prayer_short": q(
            "主啊，幫我穿好本課的裝備。阿們。",
            "Lord, help me put on this piece of armor. Amen.",
            "Chúa ơi, giúp con mặc đúng món giáp hôm nay. A-men.",
            "Tuhan, tolong aku mengenakan bagian perlengkapan ini. Amin.",
        ),
        "armor_steps": {
            "intro": q(
                "點選步驟，看經文重點、手勢與主日怎麼接：",
                "Tap each step for Scripture, gestures, and Sunday worship links:",
                "Chạm từng bước để xem Kinh Thánh và Chúa Nhật:",
                "Ketuk setiap langkah untuk ayat dan ibadah Minggu:",
            ),
            "care_note": q(
                "人形像照鏡子：你的左手在畫面左邊。手勢為本課建議・待校對。",
                "Mirror body map: your left is on the left. Gestures are lesson drafts.",
                "Như soi gương; động tác là bản nháp.",
                "Seperti cermin; gerakan masih draf.",
            ),
            "positions": _armor_positions(n),
        },
        "armor_truths": {
            "intro": q(
                "點卡片翻面：重點真理與常見藉口。",
                "Tap to flip: key truths and common pushbacks.",
                "Chạm lật: lẽ thật và lời biện minh thường gặp.",
                "Ketuk balik: kebenaran dan alasan umum.",
            ),
            "items": _flip_items(n),
        },
        "highlight_cards": [
            {
                "title": _draft(quick[0], TITLE_EN[n]),
                "body": _draft(quick[1], "Quick card body (draft)."),
            },
            {
                "title": _draft(d["role"], "Role picture (draft)."),
                "body": _draft(d["one"], "One-sentence summary (draft)."),
            },
            {
                "title": q("本週一句", "One line this week", "One line this week", "One line this week"),
                "body": _draft(quick[2], "Take-home line (draft)."),
            },
        ],
        "gestures": _gestures(n),
        "confess_card": {
            "title": q("🙏 本周禱告卡", "🙏 This week's card", "🙏 Thẻ tuần này", "🙏 Kartu minggu ini"),
            "prompt": q("寫下本課要交託主的一件事：", "One thing to entrust to the Lord this week:", "Ghi một việc phó thác:", "Satu hal untuk diserahkan:"),
            "placeholder": q("例：被比較、心發苦、不敢開口…", "e.g. comparison, bitter heart, fear to speak…", "VD: so sánh, lòng cay…", "Mis. perbandingan, hati pahit…"),
            "save_hint": q("只存本機，不上傳。", "Saved locally only.", "Chỉ lưu cục bộ.", "Hanya tersimpan lokal."),
            "storage_key": f"b100_t4_l{n}_note",
        },
        "action48": {
            "storage_key": f"b100_t4_l{n}_action48",
            "label": q("48 小時打卡", "48-hour check-in", "Đánh dấu 48 giờ", "Centang 48 jam"),
            "done": q("已完成本課行動！", "Done: lesson action checked!", "Đã xong hành động bài!", "Selesai: aksi pelajaran!"),
            "todo": q("尚未打卡——跟做本課手勢一次", "Not yet — walk the gestures once", "Chưa — làm động tác một lần", "Belum — gerakan sekali"),
        },
        "child": {
            "story": _draft(d["child_story"], "Children's story (AI draft)."),
            "parent_tip": q(
                "跟小朋友做手勢，做錯也歡笑鼓勵。",
                "Walk gestures with kids; cheer every try.",
                "Làm động tác cùng bé; vỗ tay mỗi lần thử.",
                "Gerakan bersama anak; tepuk tangan setiap usaha.",
            ),
            "replay_hint": q("再玩一次：星星會重設。", "Play again: stars reset.", "Chơi lại: sao reset.", "Main lagi: bintang direset."),
            "climb_qs": climb_qs,
            "match_pairs": match_pairs,
        },
        "advance": {
            "context": _draft(
                " ".join(d.get("advance_html_bits", [])[:1]) or d["one"],
                "Advance notes — see injected mother text on Advance tab.",
            ),
            "reflection_qs": [
                q("本課哪一句最貼近你？", "Which line lands closest for you?", "Câu nào chạm bạn nhất?", "Baris mana paling dekat?"),
            ],
        },
        "appendix": {
            "schedule": [
                q("① 站穩＋本課手勢（10 分）", "1) Stand firm + lesson gestures (10 min)", "1) Đứng vững + động tác (10 phút)", "1) Berdiri + gerakan (10 mnt)"),
                q("② 快問快答（5 分）", "2) Rapid quiz (5 min)", "2) Đố nhanh (5 phút)", "2) Kuis cepat (5 mnt)"),
            ],
            "worship_guide": _draft(d["worship"], "Sunday worship guide (draft)."),
            "do_not_use_redbox": q(
                f"🛡️ 刻意不採用：{d['pastor_risk']}",
                "🛡️ Do not: skip pastoral boundaries listed in teacher appendix.",
                "🛡️ Do not: skip pastoral boundaries listed in teacher appendix.",
                "🛡️ Do not: skip pastoral boundaries listed in teacher appendix.",
            ),
            **safety_appendix_common(),
        },
    }

    if n == 10:
        proto["grad_card"] = {
            "intro": q(
                "十課走完。回看 T4 穿戴架，或帶著每日操練繼續走。",
                "Ten lessons complete. Review the Armor Rack or keep daily practice.",
                "Mười bài xong. Xem lại Giá Trang Bị hoặc tiếp tục tập hàng ngày.",
                "Sepuluh pelajaran selesai. Tinjau Rak Perlengkapan atau lanjutkan latihan harian.",
            ),
            "back_t3": q("回看 T3 認信路", "Review T3 Confession Road", "Xem lại T3 Đường Xưng Tín", "Tinjau T3 Jalan Pengakuan"),
            "go_t4": q("前往 T4 穿戴架", "Go to T4 Armor Rack", "Đến T4 Giá Trang Bị", "Menuju T4 Rak Perlengkapan"),
            "href_t3": "../../t4_t3_landing.html",
            "href_t4": "../../t4_t4_landing.html",
        }

    pack["proto_content"] = proto
    pack["quiz"] = _quiz_pack(n, primary)

    write_pack(unit_id, pack)
    write_reading_i18n(unit_id, _thin_reading_i18n(n, verses, primary), expected_sections=READING_SECTIONS)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--only", nargs="+", type=int, metavar="N", help="Lesson numbers 2-10")
    args = parser.parse_args()
    lessons = args.only if args.only else list(range(2, 11))
    verses = load_canon_verses()
    for n in lessons:
        if n < 2 or n > 10:
            raise SystemExit(f"Invalid lesson number: {n}")
        build_lesson_pack(n, verses)
        print(f"Built {n}")


if __name__ == "__main__":
    main()