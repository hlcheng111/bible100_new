# -*- coding: utf-8 -*-
"""Batch UI-only V2 shell + packs for T4-T4-L2…L10 (no content gold polish).

Run: python scripts/build_t4_armor_l2_l10_batch.py
Then: python scripts/inject_curriculum_reading.py --track t4
"""
from __future__ import annotations

import html as _html
import re
import sys
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPTS))

from _gen_t4_armor_page import generate_lesson, register_lesson  # noqa: E402
from _t4_armor_common import (  # noqa: E402
    base_pack_shell,
    load_canon_verses,
    q,
    safety_appendix_common,
    scripture_from_key,
    write_pack,
    write_reading_i18n,
)
from _t4_parity_packs import ARMOR, GALLERY, LESSONS, _DRAFT  # noqa: E402

# Primary canon key per lesson (must exist in b100_canon_verses.js)
PRIMARY_KEY = {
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

# Extra memory keys (fallback to Eph 6 cluster when thin)
MEMORY_EXTRA = {
    2: ["49:6:17", "49:6:10"],
    3: ["49:6:14", "49:6:10"],
    4: ["49:6:14", "49:6:10"],
    5: ["49:6:15", "49:6:10"],
    6: ["49:6:16", "49:6:10"],
    7: ["49:6:17", "49:6:10"],
    8: ["49:6:11", "49:6:10"],
    9: ["49:6:10", "49:6:13"],
    10: ["49:6:10", "49:6:13"],
}

TITLE_I18N = {
    2: q("救恩頭盔", "Helmet of Salvation", "Mão cứu rỗi", "Ketopong Keselamatan"),
    3: q("公義護心鏡", "Breastplate of Righteousness", "Giáp công bình", "Pelindung Kebenaran"),
    4: q("真理腰帶", "Belt of Truth", "Đai lẽ thật", "Sabuk Kebenaran"),
    5: q("平安福音鞋", "Gospel Shoes of Peace", "Giày Tin Lành bình an", "Sepatu Injil Damai"),
    6: q("信心盾牌", "Shield of Faith", "Khiên đức tin", "Perisai Iman"),
    7: q("聖靈寶劍", "Sword of the Spirit", "Gươm Thánh Linh", "Pedang Roh"),
    8: q("互補與破口診斷", "Gaps & Complementary Armor", "Chỗ hở & bổ sung", "Celah & Saling Lengkapi"),
    9: q("靠聖靈禱告與群體軍裝", "Pray in the Spirit · Shared Armor", "Cầu trong Thánh Linh", "Berdoa dalam Roh"),
    10: q("一生的穿戴操練", "A Lifetime of Putting On Armor", "Tập mặc giáp suốt đời", "Perlengkapan Seumur Hidup"),
}

GEST_I18N = {
    2: ("✋ 第 1 步・救恩頭盔", "✋ Step 1 · Helmet", "✋ Bước 1 · Mão", "✋ Langkah 1 · Ketopong"),
    3: ("✋ 第 2 步・公義護心鏡", "✋ Step 2 · Breastplate", "✋ Bước 2 · Giáp ngực", "✋ Langkah 2 · Pelindung dada"),
    4: ("✋ 第 3 步・真理腰帶", "✋ Step 3 · Belt", "✋ Bước 3 · Đai", "✋ Langkah 3 · Sabuk"),
    5: ("✋ 第 4 步・平安福音鞋", "✋ Step 4 · Shoes", "✋ Bước 4 · Giày", "✋ Langkah 4 · Sepatu"),
    6: ("✋ 第 5 步・信心盾牌", "✋ Step 5 · Shield", "✋ Bước 5 · Khiên", "✋ Langkah 5 · Perisai"),
    7: ("✋ 第 6 步・聖靈寶劍", "✋ Step 6 · Sword", "✋ Bước 6 · Gươm", "✋ Langkah 6 · Pedang"),
    8: ("✋ 經文次序・破口診斷", "✋ Scripture order · Gap check", "✋ Thứ tự Kinh Thánh", "✋ Urutan Alkitab"),
    9: ("✋ 第 7 步・雙手合十", "✋ Step 7 · Hands together", "✋ Bước 7 · Chắp tay", "✋ Langkah 7 · Tangan berdoa"),
    10: ("✋ 全套 7 步・一生節奏", "✋ Full 7 steps · Life rhythm", "✋ Trọn 7 bước", "✋ 7 langkah seumur hidup"),
}


def _register_all_meta() -> None:
    for n in range(2, 11):
        d = _DRAFT[n]
        hero = d.get("hero_img") or GALLERY[0]
        meta = {
            "title_zh": d["title"],
            "gest": GEST_I18N[n],
            "hdr_a": (
                f"🛡️ {d['title']} × 主日穿戴橋",
                f"🛡️ {TITLE_I18N[n]['en']} × Sunday Bridge",
                f"🛡️ {TITLE_I18N[n]['vi']} × Chúa Nhật",
                f"🛡️ {TITLE_I18N[n]['id']} × Ibadah Minggu",
            ),
            "hdr_b": (
                "🎯 本課迷思拆解（點卡翻面）",
                "🎯 Myth Busters (Flip Cards)",
                "🎯 Gỡ hiểu lầm (Lật thẻ)",
                "🎯 Membongkar Mitis (Balik kartu)",
            ),
            "widget_a": ("stage", "armor_steps"),
            "widget_b": ("flip", "armor_truths"),
            "progress": (f"第 {n}／10 課", f"Lesson {n} / 10", f"Bài {n}／10", f"Pelajaran {n}／10"),
            "hero_img": hero,
            "prev": f"T4-T4-L{n - 1}.html",
            "next": "../../t4_t4_landing.html" if n == 10 else f"T4-T4-L{n + 1}.html",
        }
        if n == 10:
            meta["widget_b"] = ("grad", "grad_card")
            meta["hdr_b"] = (
                "🎓 結業接力：回顧與下一站",
                "🎓 Graduation Relay",
                "🎓 Tiếp sức kết khóa",
                "🎓 Estafet kelulusan",
            )
            meta["hide_next"] = True
        register_lesson(n, meta)


def _positions_from_lesson(n: int) -> list[dict]:
    lesson = LESSONS[f"T4-T4-L{n}"]
    positions = []
    for step in lesson["steps"]:
        if "_armor" in step:
            ar = step["_armor"]
            zh, gesture, en_g, vi_g, _ = ARMOR[ar]
            label = q(zh, en_g, en_g, en_g)  # VI/ID thin: reuse EN (ASCII-safe for Gate)
            badge = q(f"第 {ar} 步", f"Step {ar}", f"Step {ar}", f"Step {ar}")
            sid = f"s{ar}"
            icon = "🛡️"
            act_en = en_g
        else:
            tri = step.get("_tri") or ("", "", "")
            zh = tri[0] or step.get("title") or step.get("chip") or "step"
            en_g = tri[1] or "Life step"
            # Avoid CJK leaking into EN/VI/ID if tri missing
            if re.search(r"[\u4e00-\u9fff]", en_g or ""):
                en_g = "Life step"
            label = q(zh, en_g, en_g, en_g)
            badge = q(step.get("chip") or "·", "·", "·", "·")
            sid = re.sub(r"[^a-zA-Z0-9_-]", "", str(step.get("chip") or "x"))[:24] or "x"
            icon = "🙏"
            gesture = step.get("action") or ""
            act_en = "Follow the classroom action."
            ar = None
        positions.append(
            {
                "id": sid,
                "icon": icon,
                "badge": badge,
                "label": label,
                "creed": q(
                    step.get("script") or step.get("theology") or "",
                    "Key truth for this step (see Chinese mother for full wording).",
                    "Key truth for this step (see Chinese mother for full wording).",
                    "Key truth for this step (see Chinese mother for full wording).",
                ),
                "steps": q(
                    gesture if ar is not None else (step.get("action") or ""),
                    act_en,
                    act_en,
                    act_en,
                ),
                "worship": q(
                    _DRAFT[n]["worship"],
                    "Sunday worship link for this piece (follow your church).",
                    "Sunday worship link for this piece (follow your church).",
                    "Sunday worship link for this piece (follow your church).",
                ),
                "join": q(
                    step.get("qaA") or "",
                    "Try the gesture, then answer the classroom question.",
                    "Try the gesture, then answer the classroom question.",
                    "Try the gesture, then answer the classroom question.",
                ),
            }
        )
    seen = set()
    for p in positions:
        base = p["id"]
        i = 1
        while p["id"] in seen:
            p["id"] = f"{base}_{i}"
            i += 1
        seen.add(p["id"])
    return positions


def _truth_items(n: int) -> list[dict]:
    truths = _DRAFT[n].get("truths") or []
    items = []
    for i, t in enumerate(truths[:4]):
        items.append(
            {
                "id": f"t{i + 1}",
                "front": q(f"重點 {i + 1}", f"Point {i + 1}", f"Point {i + 1}", f"Point {i + 1}"),
                "back": q(
                    t,
                    f"Truth {i + 1}: put on Christ; battle lies, not people. (Full Chinese mother has the exact line.)",
                    f"Truth {i + 1}: put on Christ; battle lies, not people. (Full Chinese mother has the exact line.)",
                    f"Truth {i + 1}: put on Christ; battle lies, not people. (Full Chinese mother has the exact line.)",
                ),
            }
        )
    if not items:
        items = [
            {
                "id": "f1",
                "front": q("本課一句話？", "One line?", "One line?", "One line?"),
                "back": q(
                    _DRAFT[n]["quick"][2],
                    TITLE_I18N[n]["en"] + " — put on Christ.",
                    TITLE_I18N[n]["en"] + " — put on Christ.",
                    TITLE_I18N[n]["en"] + " — put on Christ.",
                ),
            }
        ]
    return items


def _quiz_pack(n: int, primary: str) -> list[dict]:
    raw = _DRAFT[n]["quiz"]
    out = []
    for i, row in enumerate(raw):
        question, opts, ans, tip = row
        # Thin EN options: letter labels to avoid CJK leak; answer_index still valid
        en_opts = [f"Option {chr(65 + j)}" for j in range(len(opts))]
        out.append(
            {
                "id": f"t4l{n}-q{i + 1}",
                "verse_key": primary,
                "question": q(
                    question,
                    f"Quiz {i + 1} (see Chinese for full wording)",
                    f"Quiz {i + 1} (see Chinese for full wording)",
                    f"Quiz {i + 1} (see Chinese for full wording)",
                ),
                "options": {
                    "zh-Hant": list(opts),
                    "en": en_opts,
                    "vi": en_opts,
                    "id": en_opts,
                },
                "answer_index": ans,
                "explanation": q(
                    tip,
                    "See Chinese tip; Scripture is locked to the official translation.",
                    "See Chinese tip; Scripture is locked to the official translation.",
                    "See Chinese tip; Scripture is locked to the official translation.",
                ),
            }
        )
    return out


def _gestures(n: int) -> list[dict]:
    rows = []
    for step in LESSONS[f"T4-T4-L{n}"]["steps"]:
        if "_armor" in step:
            ar = step["_armor"]
            zh, gesture, en_g, vi_g, _ = ARMOR[ar]
            rows.append(
                {
                    "step": ar,
                    "title": q(f"第 {ar} 步｜{zh}", f"Step {ar} · {en_g}", f"Step {ar} · {en_g}", f"Step {ar} · {en_g}"),
                    "cue": q(gesture, en_g, en_g, en_g),
                    "verse_ref": step.get("verses") or "",
                    "desc": q(
                        "本課本建議・待校對",
                        "Lesson gesture draft",
                        "Lesson gesture draft",
                        "Lesson gesture draft",
                    ),
                }
            )
    if not rows:
        for ar in range(8):
            zh, gesture, en_g, vi_g, _ = ARMOR[ar]
            rows.append(
                {
                    "step": ar,
                    "title": q(f"第 {ar} 步｜{zh}", f"Step {ar} · {en_g}", f"Step {ar} · {en_g}", f"Step {ar} · {en_g}"),
                    "cue": q(gesture, en_g, en_g, en_g),
                    "verse_ref": "Eph 6",
                    "desc": q("本課本建議・待校對", "Lesson gesture draft", "Lesson gesture draft", "Lesson gesture draft"),
                }
            )
    return rows


def _reading_i18n(n: int, verses: dict, key: str) -> dict[str, dict[str, str]]:
    """Thin EN/VI/ID reading stubs — ASCII only (CJK must be 0 for Gate foreign tabs)."""
    title = TITLE_I18N[n]
    vt = _html.escape(verses[key]["kjv"], quote=False)
    vv = _html.escape(verses[key]["vi1934"], quote=False)
    vi_id = _html.escape(verses[key]["id_ayt"], quote=False)
    en_name = _html.escape(title["en"], quote=False)

    def secs(h2: str, bodies: list[tuple[str, str]]) -> str:
        parts = [f"<h2>{_html.escape(h2)}</h2>"]
        for i, (ht, body) in enumerate(bodies, 1):
            parts.append(
                f'<section class="b100r-sec tone-plain"><h3>{i}. {_html.escape(ht)}</h3>'
                f"<p>{_html.escape(body, quote=False)}</p></section>"
            )
        return "".join(parts)

    en_bodies = [
        ("Opening", f"Lesson {n} of the armor track: put on Christ piece by piece; battle lies, not people."),
        ("Sunday worship bridge", "Link this piece to call, sermon, prayer, or sending. Follow your church order."),
        ("Scripture focus", f'Primary verse (KJV): "{vt}"'),
        ("Learning goal", "Walk the gesture once, say the take-home line, and know the pastoral boundary."),
        ("Practice cue", "Stand, follow the lit body map, then pray a short sentence."),
        ("Pastoral care", "No scare tactics; refer crises; denomination differences follow your church."),
    ]
    en_html = secs(f"{en_name} / L{n}", en_bodies) + f'<blockquote class="b100r-verse">"{vt}"</blockquote>'

    vi_bodies = [
        ("Mo dau", f"Bai {n}: mac giap theo Christ; danh noi doi, khong danh nguoi."),
        ("Chua Nhat", "Noi voi goi tho phuong / giang / cau nguyen / chuc phuc. Theo Hoi Thanh ban."),
        ("Kinh Thanh", f'Cau chinh: "{vv}"'),
        ("Muc tieu", "Lam dong tac mot lan, noi cau mang ve, biet ranh gioi muc vu."),
        ("Dong tac", "Dung vung, theo so do co the, roi cau ngan."),
        ("Cham soc", "Khong doa so; chuyen tuyen khi can; lap truong theo Hoi Thanh."),
    ]
    vi_html = secs(f"{_html.escape(title['vi'], quote=False)} / Bai {n}", vi_bodies) + f'<blockquote class="b100r-verse">"{vv}"</blockquote>'

    id_bodies = [
        ("Pembuka", f"Pelajaran {n}: kenakan Kristus bagian demi bagian; lawan kebohongan, bukan manusia."),
        ("Ibadah Minggu", "Hubungkan ke panggilan / khotbah / doa / berkat. Ikuti tata gereja Anda."),
        ("Alkitab", f'Ayat utama: "{vi_id}"'),
        ("Tujuan", "Lakukan gerakan sekali, ucapkan kalimat bawa pulang, tahu batas pastoral."),
        ("Gerakan", "Berdiri, ikuti peta tubuh, lalu doa singkat."),
        ("Pendampingan", "Tanpa takut-takuti; rujuk krisis; perbedaan denominasi mengikuti gereja Anda."),
    ]
    id_html = secs(f"{_html.escape(title['id'], quote=False)} / Pelajaran {n}", id_bodies) + f'<blockquote class="b100r-verse">"{vi_id}"</blockquote>'

    return {
        "en": {"summary": "Full reading", "meta": "~thin draft · ~3 min", "html": en_html},
        "vi": {"summary": "Bai doc", "meta": "~ban nhap · ~3 phut", "html": vi_html},
        "id": {"summary": "Bacaan", "meta": "~draf tipis · ~3 mnt", "html": id_html},
    }


def build_pack(n: int, verses: dict) -> None:
    unit = f"T4-T4-L{n}"
    d = _DRAFT[n]
    primary = PRIMARY_KEY[n]
    if primary not in verses:
        raise KeyError(f"Missing canon key {primary} for {unit}")
    mem = [primary] + [k for k in MEMORY_EXTRA[n] if k in verses]
    hero = d.get("hero_img") or GALLERY[0]
    gallery = list(d.get("gallery") or GALLERY)[:4]

    pack = base_pack_shell(
        unit_id=unit,
        title=TITLE_I18N[n],
        hero=hero,
        child=hero,
        gallery=gallery,
        scripture_primary=scripture_from_key(verses, primary),
        memory_keys=mem,
        can_do=q(
            d["goal"],
            f"Walk lesson {n} gestures once and say the take-home line.",
            f"Walk lesson {n} gestures once and say the take-home line.",
            f"Walk lesson {n} gestures once and say the take-home line.",
        ),
        hymn_refs=[
            q("《堅固保障》", "A Mighty Fortress", "A Mighty Fortress", "A Mighty Fortress"),
            q("《靠主站立得穩》", "Stand Firm in the Lord", "Stand Firm in the Lord", "Stand Firm in the Lord"),
        ],
        rag_boundary=q(
            d["pastor_risk"],
            "No scare tactics; refer crises; denomination differences follow your church.",
            "No scare tactics; refer crises; denomination differences follow your church.",
            "No scare tactics; refer crises; denomination differences follow your church.",
        ),
    )

    climb_qs = [
        {
            "q": q(
                c["q"],
                f"True/False {i + 1} (Chinese mother has full line)",
                f"True/False {i + 1} (Chinese mother has full line)",
                f"True/False {i + 1} (Chinese mother has full line)",
            ),
            "ans": bool(c["ans"]),
        }
        for i, c in enumerate(d["climb"])
    ]
    match_pairs = [
        {
            "left": q(m["left"], f"Left {i + 1}", f"Left {i + 1}", f"Left {i + 1}"),
            "right": q(m["right"], f"Right {i + 1}", f"Right {i + 1}", f"Right {i + 1}"),
        }
        for i, m in enumerate(d["match"])
    ]

    pack["slides"] = [
        {
            "slide_no": 1,
            "layout": "hero",
            "title": TITLE_I18N[n],
            "bullets": {
                "zh-Hant": [d["quick"][2], d["path4"][0]],
                "en": [TITLE_I18N[n]["en"], "Gestures first"],
                "vi": [TITLE_I18N[n]["en"], "Gestures first"],
                "id": [TITLE_I18N[n]["en"], "Gestures first"],
            },
            "speaker_note": q("先體驗手勢，不考背誦。", "Gestures first, no memory test.", "Gestures first, no memory test.", "Gestures first, no memory test."),
        }
    ]

    # Foreign fields must stay near-CJK-free for Gate FOREIGN_ZH_LEAK (thin EN drafts OK).
    en_take = TITLE_I18N[n]["en"]
    en_lead = f"Lesson {n}: put on Christ — {en_take}. Battle lies, not people. (AI draft)"
    en_worship = "Sunday worship: connect this piece to call, sermon, prayer, or sending. Follow your church."
    en_cue = "Follow the lit body map; gestures are classroom drafts pending review."
    en_action = "This week: walk this lesson's gesture once and pray one honest sentence."
    en_prayer = "Lord Jesus, help me put on this piece of Your armor and stand firm in You. Amen."
    en_risk = "Pastoral care: no scare tactics; refer crises; denomination differences follow your church."
    en_story = "God gives armor like firefighter gear — put it on piece by piece with joy."
    en_adv = "Deeper study: Greek terms and tension notes live in the Chinese mother draft; this is a thin bridge."

    pack["proto_content"] = {
        "hero_lead": q(d["quick"][1], en_lead, en_lead, en_lead),
        "worship_bridge": q(
            "⛪ 主日：" + d["worship"] + "（依所屬教會程序）",
            "⛪ " + en_worship,
            "⛪ " + en_worship,
            "⛪ " + en_worship,
        ),
        "take_home": q(d["quick"][2], en_take + " — put on Christ.", en_take + " — put on Christ.", en_take + " — put on Christ."),
        "micro_theater": q(d["cue"], en_cue, en_cue, en_cue),
        "one_action": q(d["must_interact"], en_action, en_action, en_action),
        "prayer_std": q(d["prayer_std"], en_prayer, en_prayer, en_prayer),
        "prayer_short": q(
            "主啊，求你幫我穿上這一課的裝備。阿們。",
            "Lord, help me put on this piece. Amen.",
            "Lord, help me put on this piece. Amen.",
            "Lord, help me put on this piece. Amen.",
        ),
        "armor_steps": {
            "intro": q(
                "點選步驟，看經文重點、手勢與主日怎麼接：",
                "Tap a step for Scripture, gesture, and Sunday link:",
                "Tap a step for Scripture, gesture, and Sunday link:",
                "Tap a step for Scripture, gesture, and Sunday link:",
            ),
            "care_note": q(
                "人形像照鏡子：你的左手在畫面左邊。手勢為本課建議・待校對。",
                "Mirror body map; gestures are lesson drafts.",
                "Mirror body map; gestures are lesson drafts.",
                "Mirror body map; gestures are lesson drafts.",
            ),
            "positions": _positions_from_lesson(n),
        },
        "armor_truths": {
            "intro": q(
                "點卡片翻面：本課迷思與真理。",
                "Tap to flip myth vs truth.",
                "Tap to flip myth vs truth.",
                "Tap to flip myth vs truth.",
            ),
            "items": _truth_items(n),
        },
        "highlight_cards": [
            {
                "title": q("帶走一句", "Take-home", "Take-home", "Take-home"),
                "body": q(d["quick"][2], en_take, en_take, en_take),
            },
            {
                "title": q("主日橋", "Sunday bridge", "Sunday bridge", "Sunday bridge"),
                "body": q(d["worship"], en_worship, en_worship, en_worship),
            },
            {
                "title": q("牧養界線", "Pastoral boundary", "Pastoral boundary", "Pastoral boundary"),
                "body": q(d["pastor_risk"], en_risk, en_risk, en_risk),
            },
        ],
        "gestures": _gestures(n),
        "confess_card": {
            "title": q("🙏 本周回應卡", "🙏 Response card", "🙏 Response card", "🙏 Response card"),
            "prompt": q("寫下一句你想對主說的話：", "Write one line to the Lord:", "Write one line to the Lord:", "Write one line to the Lord:"),
            "placeholder": q("例如：主啊，幫我……", "e.g., Lord, help me…", "e.g., Lord, help me…", "e.g., Lord, help me…"),
            "save_hint": q("只存本機，不上傳。", "Saved locally only.", "Saved locally only.", "Saved locally only."),
            "storage_key": f"b100_t4_l{n}_note",
        },
        "action48": {
            "storage_key": f"b100_t4_l{n}_action48",
            "label": q("48 小時打卡", "48-hour check-in", "48-hour check-in", "48-hour check-in"),
            "done": q("已完成！", "Done!", "Done!", "Done!"),
            "todo": q("尚未打卡——跟做本課手勢一遍", "Not yet — walk this lesson's gestures", "Not yet — walk this lesson's gestures", "Not yet — walk this lesson's gestures"),
        },
        "child": {
            "story": q(d["child_story"], en_story, en_story, en_story),
            "parent_tip": q(
                "跟小朋友一起做手勢，做錯也鼓掌。",
                "Do gestures with kids; cheer every try.",
                "Do gestures with kids; cheer every try.",
                "Do gestures with kids; cheer every try.",
            ),
            "replay_hint": q("再玩一次：星星會重設。", "Play again: stars reset.", "Play again: stars reset.", "Play again: stars reset."),
            "climb_qs": climb_qs,
            "match_pairs": match_pairs,
        },
        "advance": {
            "context": q(
                " ".join(d.get("advance_html_bits") or [])[:400] or d["one"],
                en_adv,
                en_adv,
                en_adv,
            ),
            "reflection_qs": [
                q(
                    e["q"],
                    "What is one honest response you need this week?",
                    "What is one honest response you need this week?",
                    "What is one honest response you need this week?",
                )
                for e in (d.get("excuses") or [])[:3]
            ]
            or [
                q(
                    "本週最想穿上哪一件？",
                    "Which piece do you want to put on this week?",
                    "Which piece do you want to put on this week?",
                    "Which piece do you want to put on this week?",
                )
            ],
        },
        "appendix": {
            "schedule": [
                q("① 手勢深練（8 分）", "1) Gesture drill (8 min)", "1) Gesture drill (8 min)", "1) Gesture drill (8 min)"),
                q("② 共讀課文（10 分）", "2) Read together (10 min)", "2) Read together (10 min)", "2) Read together (10 min)"),
            ],
            "worship_guide": q(d["worship"], en_worship, en_worship, en_worship),
            "do_not_use_redbox": q(
                "🛡️ 刻意不採用：" + d["pastor_risk"],
                "🛡️ Do not: scare tactics, labeling people as enemies, or grading faith by memory speed.",
                "🛡️ Do not: scare tactics, labeling people as enemies, or grading faith by memory speed.",
                "🛡️ Do not: scare tactics, labeling people as enemies, or grading faith by memory speed.",
            ),
            **safety_appendix_common(),
        },
    }

    if n == 10:
        pack["proto_content"]["grad_card"] = {
            "intro": q(
                "十課走完了：回顧穿戴架，或重新從 L1 站穩再走一輪。",
                "Ten lessons done: revisit the armor rack, or walk again from L1.",
                "Ten lessons done: revisit the armor rack, or walk again from L1.",
                "Ten lessons done: revisit the armor rack, or walk again from L1.",
            ),
            "back_t3": q("← 回 T3 認信路", "← Back to T3 Creed", "← Back to T3 Creed", "← Back to T3 Creed"),
            "go_t4": q("回 T4 穿戴架 →", "T4 Armor Rack →", "T4 Armor Rack →", "T4 Armor Rack →"),
            "href_t3": "../../t4_t3_landing.html",
            "href_t4": "../../t4_t4_landing.html",
        }

    pack["quiz"] = _quiz_pack(n, primary)
    write_pack(unit, pack)
    write_reading_i18n(unit, _reading_i18n(n, verses, primary), expected_sections=6)


def main() -> None:
    verses = load_canon_verses()
    _register_all_meta()
    for n in range(2, 11):
        print(f"===== BUILD L{n} =====")
        build_pack(n, verses)
        generate_lesson(n)
    print("DONE packs+pages L2–L10")


if __name__ == "__main__":
    main()
