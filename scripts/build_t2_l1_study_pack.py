# -*- coding: utf-8 -*-
"""Build bespoke 4-language lesson pack for T4-T2-L1 (Overview & Our Father).

Pulls official Scriptures from js/b100_canon_verses.js
(CUV / KJV / VI 1934 / ID AYT), computes SHA-256 content_hash, and writes:
  - languages/interactive/t4/packs/T4-T2-L1_study_pack.json
  - languages/interactive/t4/packs/T4-T2-L1_study_pack.js

Run: python scripts/build_t2_l1_study_pack.py
"""
from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CANON_JS = ROOT / "js" / "b100_canon_verses.js"
OUT_DIR = ROOT / "languages" / "interactive" / "t4" / "packs"
OUT_JSON = OUT_DIR / "T4-T2-L1_study_pack.json"
OUT_JS = OUT_DIR / "T4-T2-L1_study_pack.js"

HERO = "assets/t2/T4-T2-L1_hero_notext.webp"
CHILD = "assets/t2/kids/T4-T2-L1_child_story.webp"
UNIT_ID = "T4-T2-L1"


def load_canon_verses() -> dict:
    raw = CANON_JS.read_text(encoding="utf-8")
    m = re.search(r"var\s+VERSES\s*=\s*(\{.*?\});", raw, re.S)
    if not m:
        raise RuntimeError("Could not parse var VERSES from js/b100_canon_verses.js")
    return json.loads(m.group(1))


def q(zh: str, en: str, vi: str, ind: str) -> dict[str, str]:
    return {"zh-Hant": zh, "en": en, "vi": vi, "id": ind}


def main() -> None:
    verses = load_canon_verses()
    need_keys = ("40:6:9", "62:3:1", "45:8:15", "19:103:13")
    for k in need_keys:
        if k not in verses:
            raise KeyError(f"Missing required canonical verse key {k}")

    v_primary = verses["40:6:9"]
    scripture_primary = {
        "key": "40:6:9",
        "ref": {
            "zh-Hant": v_primary["ref"]["zh"],
            "en": v_primary["ref"]["en"],
            "vi": v_primary["ref"]["vi"],
            "id": v_primary["ref"]["id"],
        },
        "text": {
            "zh-Hant": v_primary["cuv"],
            "en": v_primary["kjv"],
            "vi": v_primary["vi1934"],
            "id": v_primary["id_ayt"],
        },
        "source": {"zh-Hant": "CUV", "en": "KJV", "vi": "VI 1934", "id": "ID AYT"},
    }

    pack = {
        "unit_id": UNIT_ID,
        "pillar": "P2",
        "module": "T4_四寶",
        "title": q(
            "總覽＋天上的父",
            "Overview & Our Father in Heaven",
            "Tổng quan & Cha trên trời",
            "Ringkasan & Bapa di Surga",
        ),
        "updated": "2026-12-12",
        "assets": {
            "hero_webp": HERO,
            "hero_images": {"default": HERO, "child": CHILD, "advance": HERO},
            "gallery": [
                "../../images/t4/t2/v3/v3_s023_four_positions.jpg",
                "../../images/t4/t2/v3/v3_s013_prayer_types.jpg",
                "../../images/t4/t2/v3/v3_s005_1234_mnemonic.jpg",
            ],
        },
        "translation_policy": {
            "canonical_verse_locked": True,
            "status": {
                "zh-Hant": "mother_ssot",
                "en": "ai_draft_needs_review",
                "vi": "ai_draft_needs_review",
                "id": "ai_draft_needs_review",
            },
            "note": "經文一律取自正式譯本（和合本／KJV／VI 1934／ID AYT）；非經文之 EN／VI／ID 教學文字為 AI 暫譯｜待人審。",
        },
        "scripture_primary": scripture_primary,
        "memory_verse_keys": list(need_keys),
        "can_do": q(
            "能用「1234」與四個位置說明主禱文全貌，並開口用「天上的父」說一句真心話；知道祈禱就是敬拜。",
            "Explain the Lord's Prayer with the 1-2-3-4 mnemonic and four positions, speak one honest line beginning with 'Our Father in heaven,' and know that prayer is worship.",
            "Giải thích Bài cầu nguyện chung bằng khẩu quyết 1234 và bốn vị trí, mở miệng nói một câu thật bắt đầu bằng 'Cha trên trời,' và biết cầu nguyện chính là thờ phượng.",
            "Menjelaskan Doa Bapa Kami dengan rumus 1234 dan empat posisi, mengucapkan satu kalimat jujur yang dimulai 'Bapa kami di surga,' dan tahu bahwa doa adalah ibadah.",
        ),
        "hymn_refs": [
            q("《天父 Abba Father》", "Abba Father", "Abba Cha", "Abba Bapa"),
            q("《普天之下萬民萬族》", "All Peoples That on Earth Do Dwell", "Muôn dân muôn tộc", "Segala Bangsa di Bumi"),
            q("《奇異恩典》", "Amazing Grace", "Ân Điển Lạ Lùng", "Anugerah yang Mengagumkan"),
        ],
        "rag_safety": {
            "canon_verse_locked": True,
            "pastor_review_required": False,
            "audience_level": "all",
            "do_not_teach_boundary": q(
                "不強迫受傷者立刻親暱叫「父」；不把禱告變成考試或表演；危機先接住、會後轉介。",
                "Do not force wounded learners to call God 'Father' intimately at once; do not turn prayer into an exam or performance; receive crisis first and refer afterward.",
                "Không ép người tổn thương gọi 'Cha' thân mật ngay; không biến cầu nguyện thành kỳ thi hay trình diễn; khủng hoảng thì đón nhận trước rồi chuyển tuyến.",
                "Jangan memaksa yang terluka segera memanggil 'Bapa' dengan akrab; jangan menjadikan doa ujian atau pertunjukan; terima krisis dulu lalu rujuk.",
            ),
        },
        "slides": [
            {
                "slide_no": 1,
                "layout": "hero",
                "title": q("禱告屋總覽", "Prayer House Overview", "Tổng quan Nhà cầu nguyện", "Ringkasan Rumah Doa"),
                "bullets": {
                    "zh-Hant": ["先看整座禱告屋", "再走進天上的父"],
                    "en": ["See the whole Prayer House", "Then enter 'Our Father'"],
                    "vi": ["Nhìn cả Nhà cầu nguyện", "Rồi bước vào 'Cha trên trời'"],
                    "id": ["Lihat seluruh Rumah Doa", "Lalu masuk 'Bapa di Surga'"],
                },
                "speaker_note": q(
                    "溫柔銜接 T1；強調祈禱就是敬拜。",
                    "Gently bridge from T1; stress that prayer is worship.",
                    "Nối nhẹ từ T1; nhấn mạnh cầu nguyện là thờ phượng.",
                    "Sambung lembut dari T1; tekankan doa adalah ibadah.",
                ),
            },
            {
                "slide_no": 2,
                "layout": "content",
                "title": q("1234 好易記", "1-2-3-4 Easy to Remember", "1234 dễ nhớ", "1234 mudah diingat"),
                "bullets": {
                    "zh-Hant": ["1 對象・2 境界", "3 願・4 求"],
                    "en": ["1 Object · 2 Realms", "3 Petitions · 4 Asks"],
                    "vi": ["1 đối tượng · 2 cõi", "3 nguyện · 4 cầu"],
                    "id": ["1 objek · 2 alam", "3 permohonan · 4 permintaan"],
                },
                "speaker_note": q(
                    "口訣先骨架，再配四位置走位。",
                    "Mnemonic first, then the four floor positions.",
                    "Khẩu quyết trước, rồi bốn vị trí sàn.",
                    "Rumus dulu, lalu empat posisi lantai.",
                ),
            },
            {
                "slide_no": 3,
                "layout": "content",
                "title": q("四位置 × 主日", "Four Positions × Sunday", "Bốn vị trí × Chúa Nhật", "Empat posisi × Minggu"),
                "bullets": {
                    "zh-Hant": ["稱父↔宣召默禱", "三願／四求／頌讚"],
                    "en": ["Father ↔ Call & silence", "Wills / Needs / Doxology"],
                    "vi": ["Xưng Cha ↔ kêu gọi & lặng", "Ba nguyện / Bốn cầu / Tôn vinh"],
                    "id": ["Bapa ↔ panggilan & hening", "Tiga kehendak / Empat minta / Doksologi"],
                },
                "speaker_note": q(
                    "依所屬教會程序對照，不比較別會。",
                    "Map to your church's order; do not rank other churches.",
                    "Đối chiếu theo hội thánh bạn; không so sánh hội khác.",
                    "Sesuaikan tata gereja Anda; jangan bandingkan gereja lain.",
                ),
            },
            {
                "slide_no": 4,
                "layout": "content",
                "title": q("父／天上／我們", "Father / Heaven / Our", "Cha / Trời / Chúng ta", "Bapa / Surga / Kami"),
                "bullets": {
                    "zh-Hant": ["慈愛接納", "創造主・一家人"],
                    "en": ["Loving welcome", "Creator · One family"],
                    "vi": ["Yêu thương đón nhận", "Đấng Tạo Hóa · Một nhà"],
                    "id": ["Kasih menyambut", "Pencipta · Satu keluarga"],
                },
                "speaker_note": q(
                    "父親受傷者先接住；可先叫神／主。",
                    "Receive father-wounds first; 'God/Lord' is OK at first.",
                    "Đón người tổn thương về cha trước; có thể gọi Chúa trước.",
                    "Terima luka tentang ayah dulu; boleh panggil Tuhan dulu.",
                ),
            },
            {
                "slide_no": 5,
                "layout": "content",
                "title": q("一分鐘稱父", "One-Minute Address", "Một phút xưng Cha", "Satu menit menyapa Bapa"),
                "bullets": {
                    "zh-Hant": ["天上的父，謝謝你", "今天我想跟你說＿＿"],
                    "en": ["Father in heaven, thank You", "Today I want to say ___"],
                    "vi": ["Cha trên trời, cảm ơn Ngài", "Hôm nay con muốn thưa ___"],
                    "id": ["Bapa di surga, terima kasih", "Hari ini aku ingin berkata ___"],
                },
                "speaker_note": q(
                    "短、真、不表演；本機可存小卡。",
                    "Short, honest, no performance; save a local card.",
                    "Ngắn, thật, không trình diễn; lưu thẻ cục bộ.",
                    "Singkat, jujur, tanpa tampil; simpan kartu lokal.",
                ),
            },
        ],
        "flashcards": [
            {
                "id": "t2l1-fc-1",
                "verse_key": "40:6:9",
                "front": q("主禱文第一步怎麼開始？", "How does the Lord's Prayer begin?", "Bài cầu nguyện chung bắt đầu thế nào?", "Bagaimana Doa Bapa Kami dimulai?"),
                "back": q("「我們在天上的父」——先稱父，再談願與求。", "'Our Father which art in heaven'—address the Father first, then the petitions.", "'Lạy Cha chúng tôi ở trên trời'—xưng Cha trước, rồi các lời cầu.", "'Bapa kami yang di surga'—sapa Bapa dulu, lalu permohonan."),
            },
            {
                "id": "t2l1-fc-2",
                "verse_key": "45:8:15",
                "front": q("我們為什麼能呼叫「阿爸！父！」？", "Why may we cry 'Abba, Father'?", "Vì sao ta kêu 'A-ba! Cha!'?", "Mengapa kita berseru 'Abba, Bapa!'?"),
                "back": q("因所受的乃是兒子的心，不是奴僕的心。（羅 8:15）", "We received the Spirit of adoption, not bondage again to fear. (Rom 8:15)", "Vì đã nhận thần trí làm con nuôi, không phải thần trí tôi mọi. (Rô-ma 8:15)", "Karena kita menerima Roh yang mengangkat jadi anak, bukan roh perbudakan. (Rm 8:15)"),
            },
            {
                "id": "t2l1-fc-3",
                "verse_key": "62:3:1",
                "front": q("父賜給我們何等的慈愛？", "What manner of love has the Father bestowed?", "Cha đã tỏ sự yêu thương dường nào?", "Betapa besar kasih yang Bapa karuniakan?"),
                "back": q("使我們得稱為神的兒女；我們也真是他的兒女。（約壹 3:1）", "That we should be called the sons of God: and we are. (1 Jn 3:1)", "Cho chúng ta được xưng là con cái Đức Chúa Trời; và chúng ta thật là. (1 Giăng 3:1)", "Sehingga kita disebut anak-anak Allah, dan memang kita adalah. (1 Yoh 3:1)"),
            },
            {
                "id": "t2l1-fc-4",
                "verse_key": "19:103:13",
                "front": q("天父怎樣憐恤敬畏祂的人？", "How does the LORD pity those who fear Him?", "Đức Giê-hô-va thương xót kẻ kính sợ Ngài thế nào?", "Bagaimana TUHAN menyayangi orang yang takut akan Dia?"),
                "back": q("父親怎樣憐恤他的兒女，耶和華也怎樣憐恤敬畏他的人。（詩 103:13）", "Like as a father pitieth his children, so the LORD pitieth them that fear him. (Ps 103:13)", "Khác nào cha thương xót con cái mình vậy. (Thi 103:13)", "Seperti seorang ayah menyayangi anak-anaknya. (Mzm 103:13)"),
            },
        ],
        "quiz": [
            {
                "id": "t2l1-q1",
                "verse_key": "40:6:9",
                "question": q("「1234」口訣裡的「1」指什麼？", "In the 1-2-3-4 mnemonic, what is '1'?", "Trong khẩu quyết 1234, '1' chỉ gì?", "Dalam rumus 1234, '1' menunjuk apa?"),
                "options": {
                    "zh-Hant": ["1 個對象：天父", "1 個願", "1 次考試", "1 種念咒"],
                    "en": ["1 Object: the Father", "1 wish only", "1 exam", "1 magic chant"],
                    "vi": ["1 đối tượng: Cha", "1 nguyện thôi", "1 kỳ thi", "1 câu thần chú"],
                    "id": ["1 objek: Bapa", "1 keinginan saja", "1 ujian", "1 mantra"],
                },
                "answer_index": 0,
                "explanation": q("先確認向誰禱告：天父。", "First know to whom we pray: the Father.", "Trước hết biết mình cầu với ai: Cha.", "Pertama tahu kepada siapa kita berdoa: Bapa."),
            },
            {
                "id": "t2l1-q2",
                "verse_key": "40:6:9",
                "question": q("主日敬拜裡，「稱父」最常對應哪一段？", "In Sunday worship, 'Addressing the Father' most often maps to?", "Trong thờ phượng Chúa Nhật, 'xưng Cha' thường ứng với?", "Dalam ibadah Minggu, 'menyapa Bapa' paling sering sejajar dengan?"),
                "options": {
                    "zh-Hant": ["宣召、默禱", "比較誰禱告最長", "強迫上台分享", "評論別的教會"],
                    "en": ["Call to worship & silent prayer", "Comparing longest prayers", "Forcing stage sharing", "Critiquing other churches"],
                    "vi": ["Lời kêu gọi thờ phượng & cầu nguyện lặng", "So ai cầu lâu hơn", "Ép lên sân khấu", "Phê bình hội thánh khác"],
                    "id": ["Panggilan ibadah & doa hening", "Membandingkan doa terpanjang", "Memaksa naik panggung", "Mengkritik gereja lain"],
                },
                "answer_index": 0,
                "explanation": q("依所屬教會程序對照即可。", "Simply map to your own church's order.", "Chỉ đối chiếu theo chương trình hội thánh bạn.", "Cukup sesuaikan dengan tata ibadah gereja Anda."),
            },
            {
                "id": "t2l1-q3",
                "verse_key": "45:8:15",
                "question": q("若聽到「父」感到受傷，健康的回應是？", "If 'Father' feels wounding, a healthy response is?", "Nếu nghe 'Cha' thấy tổn thương, đáp ứng lành mạnh là?", "Jika 'Bapa' terasa menyakitkan, respons yang sehat adalah?"),
                "options": {
                    "zh-Hant": ["慢慢認識天父；可先用「神／主」", "立刻被催逼親暱稱呼", "假裝完全沒感覺", "禁止再來教會"],
                    "en": ["Get to know the Father slowly; 'God/Lord' is OK first", "Be pushed into intimate titles at once", "Pretend you feel nothing", "Be banned from church"],
                    "vi": ["Từ từ nhận biết Cha; có thể gọi 'Chúa' trước", "Bị ép gọi thân mật ngay", "Giả vờ không cảm xúc", "Bị cấm đến hội thánh"],
                    "id": ["Mengenal Bapa pelan-pelan; 'Tuhan' boleh dulu", "Dipaksa sebutan akrab segera", "Pura-pura tidak merasa", "Dilarang ke gereja"],
                },
                "answer_index": 0,
                "explanation": q("天父不是地上父親的放大版。", "The heavenly Father is not an enlarged earthly father.", "Cha trên trời không phải bản phóng đại của cha dưới đất.", "Bapa di surga bukan versi dibesarkan dari ayah di bumi."),
            },
            {
                "id": "t2l1-q4",
                "verse_key": "62:3:1",
                "question": q("本課說「祈禱就是＿＿」？", "This lesson says 'Prayer is ___'?", "Bài này nói 'Cầu nguyện chính là ___'?", "Pelajaran ini berkata 'Doa adalah ___'?"),
                "options": {
                    "zh-Hant": ["敬拜", "考試", "表演", "業績"],
                    "en": ["Worship", "An exam", "A show", "A KPI"],
                    "vi": ["Thờ phượng", "Kỳ thi", "Trình diễn", "Thành tích"],
                    "id": ["Ibadah", "Ujian", "Pertunjukan", "KPI"],
                },
                "answer_index": 0,
                "explanation": q("禱告生活＝敬拜生活。", "A life of prayer is a life of worship.", "Đời sống cầu nguyện = đời sống thờ phượng.", "Hidup doa = hidup ibadah."),
            },
        ],
        "proto_content": {
            "hero_lead": q(
                "走進「禱告屋」：先看主禱文全貌，再穩穩站上第 1 步——開口叫「我們在天上的父」。祈禱就是敬拜。",
                "Enter the Prayer House: see the whole Lord's Prayer, then stand firmly on Step 1—say 'Our Father in heaven.' Prayer is worship.",
                "Bước vào Nhà cầu nguyện: nhìn toàn cảnh Bài cầu nguyện chung, rồi đứng vững ở bước 1—mở miệng gọi 'Cha chúng tôi ở trên trời.' Cầu nguyện chính là thờ phượng.",
                "Masuk Rumah Doa: lihat keseluruhan Doa Bapa Kami, lalu berdiri teguh di langkah 1—ucapkan 'Bapa kami yang di surga.' Doa adalah ibadah.",
            ),
            "worship_bridge": q(
                "⛪ 主日敬拜對應：宣召、默禱——以兒女身分來到父面前。（依所屬教會程序）",
                "⛪ Sunday Worship Bridge: Call to Worship & silent prayer—come as children before the Father. (Follow your church's order.)",
                "⛪ Nhịp thờ phượng: Lời kêu gọi & cầu nguyện lặng—đến như con cái trước Cha. (Theo chương trình hội thánh.)",
                "⛪ Jembatan ibadah: Panggilan ibadah & doa hening—datang sebagai anak di hadapan Bapa. (Ikuti tata gereja.)",
            ),
            "take_home": q(
                "1234＋四位置＝主禱文地圖。今天用「天上的父」說一句真心話即可。",
                "1-2-3-4 plus four positions = the Lord's Prayer map. Today, one honest line beginning with 'Father in heaven' is enough.",
                "1234 cộng bốn vị trí = bản đồ Bài cầu nguyện chung. Hôm nay một câu thật bắt đầu bằng 'Cha trên trời' là đủ.",
                "1234 plus empat posisi = peta Doa Bapa Kami. Hari ini satu kalimat jujur yang dimulai 'Bapa di surga' sudah cukup.",
            ),
            "micro_theater": q(
                "🏠 今天只求：看過全貌、做會第 1 步（手按胸→指天→兩手伸向天）。",
                "🏠 Today's ask only: see the whole map, and do Step 1 (hand on chest → point to heaven → both hands upward).",
                "🏠 Hôm nay chỉ cần: nhìn toàn cảnh, làm được bước 1 (tay trên ngực → chỉ trời → hai tay hướng lên).",
                "🏠 Hari ini cukup: lihat peta utuh, dan mampu langkah 1 (tangan di dada → tunjuk surga → kedua tangan ke atas).",
            ),
            "one_action": q(
                "這一週每天找一分鐘，用「天上的父」開頭說一句真心話；主日提早坐好默禱一句。",
                "Each day this week, take one quiet minute and speak one honest line beginning with 'Father in heaven'; on Sunday, sit early and pray one silent line.",
                "Mỗi ngày trong tuần này, dành một phút yên lặng nói một câu thật bắt đầu bằng 'Cha trên trời'; Chúa Nhật đến sớm và thầm cầu một câu.",
                "Setiap hari minggu ini, luangkan satu menit hening dan ucapkan satu kalimat jujur yang dimulai 'Bapa di surga'; pada Minggu, duduk lebih awal dan doakan satu kalimat hening.",
            ),
            "prayer_std": q(
                "天上的父，謝謝你聽我們說話。求你幫助我們認識你是慈愛又聖潔的父，也幫助我們在主日與每天的生活裡，真誠向你禱告。阿們。",
                "Our Father in heaven, thank You for hearing us. Help us know You as a loving and holy Father, and help us pray to You honestly on Sundays and in daily life. Amen.",
                "Lạy Cha chúng tôi ở trên trời, cảm ơn Ngài lắng nghe chúng tôi. Xin giúp chúng tôi biết Ngài là Cha yêu thương và thánh khiết, và giúp chúng tôi thành thật cầu nguyện trong Chúa Nhật và đời sống hằng ngày. A-men.",
                "Bapa kami yang di surga, terima kasih Engkau mendengar kami. Tolong kami mengenal Engkau sebagai Bapa yang penuh kasih dan kudus, dan menolong kami berdoa dengan jujur pada hari Minggu dan dalam hidup sehari-hari. Amin.",
            ),
            "prayer_short": q(
                "天上的父，我來了。阿們。",
                "Father in heaven, here I am. Amen.",
                "Cha trên trời, con đến đây. A-men.",
                "Bapa di surga, aku datang. Amin.",
            ),
            "prayer_house": {
                "intro": q(
                    "點選四個位置，看 1234 口訣、主日敬拜環節，以及「我可以怎樣參與」。",
                    "Tap a position to see the 1-2-3-4 cue, the Sunday worship moment, and how you can join in.",
                    "Chạm một vị trí để xem khẩu quyết 1234, nhịp thờ phượng Chúa Nhật, và cách bạn có thể tham gia.",
                    "Ketuk satu posisi untuk melihat isyarat 1234, momen ibadah Minggu, dan bagaimana kamu bisa ikut.",
                ),
                "positions": [
                    {
                        "id": "p1",
                        "icon": "①",
                        "label": q("稱父", "Address the Father", "Xưng Cha", "Sapa Bapa"),
                        "mnemonic": q("1 個對象：天父", "1 Object: the Father", "1 đối tượng: Cha", "1 objek: Bapa"),
                        "worship": q("宣召、默禱", "Call to Worship & Silent Prayer", "Lời kêu gọi & cầu nguyện lặng", "Panggilan ibadah & doa hening"),
                        "join": q("提早坐好，安靜說：「天上的父，我來了。」", "Sit early and quietly say, 'Father in heaven, here I am.'", "Đến sớm ngồi yên và thầm nói: 'Cha trên trời, con đến đây.'", "Duduk lebih awal dan berkata pelan: 'Bapa di surga, aku datang.'"),
                    },
                    {
                        "id": "p2",
                        "icon": "②",
                        "label": q("三願", "Three Petitions", "Ba nguyện", "Tiga permohonan"),
                        "mnemonic": q("3 個願：名・國・旨意", "3 Petitions: Name · Kingdom · Will", "3 nguyện: Danh · Nước · Ý muốn", "3 permohonan: Nama · Kerajaan · Kehendak"),
                        "worship": q("詩歌讚美、讀經、證道、奉獻回應", "Praise, Scripture, Sermon & Offering", "Ca ngợi, đọc Kinh, giảng đạo, dâng hiến", "Pujian, Firman, khotbah, persembahan"),
                        "join": q("唱詩時留意歌詞是在對誰說話；聽道時記下一句可順服的話。", "While singing, notice to whom the lyrics speak; while listening, note one obedient next step.", "Khi hát, để ý lời hát nói với ai; khi nghe đạo, ghi một câu cần vâng theo.", "Saat menyanyi, perhatikan kepada siapa lirik berbicara; saat mendengar, catat satu langkah taat."),
                    },
                    {
                        "id": "p3",
                        "icon": "③",
                        "label": q("四求", "Four Asks", "Bốn cầu", "Empat permintaan"),
                        "mnemonic": q("4 個求：供應・赦免・保守・拯救", "4 Asks: Bread · Forgive · Guard · Deliver", "4 cầu: Nuôi · Tha · Giữ · Cứu", "4 minta: Roti · Ampun · Jaga · Lepaskan"),
                        "worship": q("代禱、認罪省察", "Intercession & Confession", "Cầu thay & xưng tội suy xét", "Doa syafaat & pengakuan"),
                        "join": q("別人帶代表禱告時，在心裡跟著禱告。", "When someone leads representative prayer, pray along in your heart.", "Khi người khác dẫn lời cầu thay, hãy thầm cầu theo.", "Ketika seseorang memimpin doa perwakilan, doakan dalam hati."),
                    },
                    {
                        "id": "p4",
                        "icon": "④",
                        "label": q("頌讚＋阿們", "Doxology & Amen", "Tôn vinh & A-men", "Doksologi & Amin"),
                        "mnemonic": q("國度、權柄、榮耀＋阿們", "Kingdom, power, glory + Amen", "Nước, quyền, vinh + A-men", "Kerajaan, kuasa, kemuliaan + Amin"),
                        "worship": q("三一頌、祝福禱告、差遣", "Doxology, Benediction & Sending", "Ca Ba Ngôi, chúc phước, sai phái", "Doksologi, berkat, pengutusan"),
                        "join": q("真心說出「阿們」——意思是「是的，我也這樣求」。", "Say 'Amen' sincerely—it means 'Yes, I ask this too.'", "Thành thật nói 'A-men'—nghĩa là 'Vâng, tôi cũng cầu như vậy.'", "Ucapkan 'Amin' dengan sungguh—artinya 'Ya, aku juga memohon demikian.'"),
                    },
                ],
            },
            "father_cards": {
                "intro": q(
                    "翻閱三張小卡：父／在天上／我們。若對地上父親有傷痛，可以慢慢認識天父。",
                    "Flip three cards: Father / in heaven / our. If earthly father wounds hurt, you may get to know the heavenly Father slowly.",
                    "Lật ba thẻ: Cha / trên trời / chúng ta. Nếu tổn thương về cha dưới đất, có thể từ từ nhận biết Cha trên trời.",
                    "Balik tiga kartu: Bapa / di surga / kami. Jika luka tentang ayah di bumi terasa, kamu boleh mengenal Bapa di surga secara pelan.",
                ),
                "care_note": q(
                    "💛 牧養註記：天父不是地上父親的放大版——祂完全、信實、不虧待人。你可以先叫「神」或「主」。",
                    "💛 Care note: The heavenly Father is not an enlarged earthly father—He is complete, faithful, and never mistreats. You may begin with 'God' or 'Lord.'",
                    "💛 Ghi chú chăn dắt: Cha trên trời không phải bản phóng đại của cha dưới đất—Ngài trọn vẹn, thành tín, không đối xử bất công. Bạn có thể bắt đầu bằng 'Chúa'.",
                    "💛 Catatan pastoral: Bapa di surga bukan versi dibesarkan dari ayah di bumi—Ia sempurna, setia, dan tidak menganiaya. Kamu boleh mulai dengan 'Tuhan'.",
                ),
                "items": [
                    {
                        "id": "father",
                        "front": q("父", "Father", "Cha", "Bapa"),
                        "back": q("慈愛、寬容，願意為兒女付上代價。我們能叫神「父」，是因信祂名得作兒女。（約 1:12）", "Loving and patient, willing to pay the cost for His children. We call God 'Father' because those who receive Him become children of God. (Jn 1:12)", "Yêu thương, khoan dung, sẵn sàng trả giá cho con cái. Ta gọi Đức Chúa Trời là 'Cha' vì ai tiếp nhận Ngài được làm con cái. (Giăng 1:12)", "Penuh kasih dan sabar, rela membayar harga bagi anak-anak-Nya. Kita memanggil Allah 'Bapa' karena yang menerima Dia menjadi anak-anak Allah. (Yoh 1:12)"),
                    },
                    {
                        "id": "heaven",
                        "front": q("在天上", "In Heaven", "Ở trên trời", "Di Surga"),
                        "back": q("祂是創造主、永活的神，不像我們一樣有限；有能力、有智慧，掌管萬有。", "He is the Creator, the living God—not limited like us; able, wise, and ruling over all.", "Ngài là Đấng Tạo Hóa, Đức Chúa Trời hằng sống—không giới hạn như chúng ta; có quyền năng, khôn ngoan, cai trị muôn vật.", "Ia adalah Pencipta, Allah yang hidup—tidak terbatas seperti kita; berkuasa, bijaksana, dan memerintah segala sesuatu."),
                    },
                    {
                        "id": "our",
                        "front": q("我們", "Our", "Chúng ta", "Kami"),
                        "back": q("不是「我的父」，是「我們的父」。禱告把我和別人連在一起；主日我們是一家人。", "Not 'my Father' alone, but 'our Father.' Prayer links me with others; on Sunday we are one family.", "Không chỉ 'Cha của tôi', mà 'Cha của chúng ta.' Cầu nguyện nối tôi với người khác; Chúa Nhật chúng ta là một nhà.", "Bukan hanya 'Bapaku,' melainkan 'Bapa kami.' Doa menghubungkan aku dengan orang lain; pada Minggu kita satu keluarga."),
                    },
                ],
            },
            "prayer_card": {
                "storage_key": "b100_t2_l1_prayer",
                "title": q("🕊️ 一分鐘稱父禱告小卡（本機）", "🕊️ One-minute Father prayer card (local)", "🕊️ Thẻ cầu nguyện xưng Cha một phút (cục bộ)", "🕊️ Kartu doa sapa Bapa satu menit (lokal)"),
                "prompt": q("用「天上的父」開頭，寫一句今天的真心話：", "Begin with 'Father in heaven' and write one honest line for today:", "Bắt đầu bằng 'Cha trên trời' và viết một câu thật hôm nay:", "Mulai dengan 'Bapa di surga' dan tulis satu kalimat jujur hari ini:"),
                "placeholder": q("天上的父，謝謝你聽我說話；今天我在＿＿的事上需要你。", "Father in heaven, thank You for hearing me; today I need You in ___.", "Cha trên trời, cảm ơn Ngài lắng nghe; hôm nay con cần Ngài trong ___.", "Bapa di surga, terima kasih Engkau mendengar; hari ini aku membutuhkan Engkau dalam ___."),
                "save_hint": q("只存在你的裝置本機，不會上傳。可隨時改寫。", "Saved only on this device; nothing is uploaded. You may rewrite anytime.", "Chỉ lưu trên thiết bị này; không tải lên. Có thể sửa bất cứ lúc nào.", "Hanya tersimpan di perangkat ini; tidak diunggah. Boleh ditulis ulang kapan saja."),
                "care_note": q(
                    "若對地上父親有傷痛：天父完全信實，可以慢慢認識祂；先叫「神／主」也可以。",
                    "If earthly father wounds hurt: the heavenly Father is wholly faithful—you may know Him slowly; beginning with 'God/Lord' is OK.",
                    "Nếu tổn thương về cha dưới đất: Cha trên trời hoàn toàn thành tín—bạn có thể từ từ nhận biết Ngài; bắt đầu bằng 'Chúa' cũng được.",
                    "Jika luka tentang ayah di bumi terasa: Bapa di surga sepenuhnya setia—kamu boleh mengenal-Nya pelan; mulai dengan 'Tuhan' juga boleh.",
                ),
            },
            "action48": {
                "storage_key": "b100_t2_l1_action48",
                "label": q("48 小時行動打卡", "48-hour action check-in", "Đánh dấu hành động 48 giờ", "Centang aksi 48 jam"),
                "done": q("已完成：用「天上的父」說過一句真心話", "Done: spoke one honest line beginning with 'Father in heaven'", "Đã xong: đã nói một câu thật bắt đầu bằng 'Cha trên trời'", "Selesai: sudah mengucapkan satu kalimat jujur dimulai 'Bapa di surga'"),
                "todo": q("尚未打卡——找一分鐘開口即可", "Not yet—take one quiet minute and speak", "Chưa đánh dấu—chỉ cần một phút mở miệng", "Belum—luangkan satu menit dan ucapkan"),
            },
            "highlight_cards": [
                {
                    "title": q("禱告屋地圖", "Prayer House Map", "Bản đồ Nhà cầu nguyện", "Peta Rumah Doa"),
                    "body": q("四位置 × 10 步：稱父 → 三願 → 四求 → 頌讚＋阿們。", "Four positions × 10 steps: Father → three petitions → four asks → doxology & Amen.", "Bốn vị trí × 10 bước: Xưng Cha → ba nguyện → bốn cầu → tôn vinh & A-men.", "Empat posisi × 10 langkah: Sapa Bapa → tiga permohonan → empat minta → doksologi & Amin."),
                },
                {
                    "title": q("1234 口訣", "1-2-3-4 Mnemonic", "Khẩu quyết 1234", "Rumus 1234"),
                    "body": q("1 對象、2 境界、3 願、4 求——先神後人。", "1 Object, 2 realms, 3 petitions, 4 asks—God first, then our needs.", "1 đối tượng, 2 cõi, 3 nguyện, 4 cầu—Chúa trước, nhu cầu sau.", "1 objek, 2 alam, 3 permohonan, 4 permintaan—Allah dulu, kebutuhan kemudian."),
                },
                {
                    "title": q("祈禱就是敬拜", "Prayer Is Worship", "Cầu nguyện là thờ phượng", "Doa adalah ibadah"),
                    "body": q("主禱文流程也是主日敬拜流程；阿們＝我也這樣求。", "The Lord's Prayer flow mirrors Sunday worship; Amen = I ask this too.", "Dòng chảy Bài cầu nguyện chung cũng là dòng thờ phượng Chúa Nhật; A-men = tôi cũng cầu như vậy.", "Alur Doa Bapa Kami juga alur ibadah Minggu; Amin = aku juga memohon demikian."),
                },
            ],
            "gestures": [
                {
                    "step": 1,
                    "title": q("1. 我們（按胸）", "1. Our (hand on chest)", "1. Chúng ta (tay trên ngực)", "1. Kami (tangan di dada)"),
                    "cue": q("一手輕輕按在胸口", "One hand gently on the chest", "Một tay nhẹ trên ngực", "Satu tangan lembut di dada"),
                    "desc": q("提醒：不是單數「我」，是「我們」。", "Reminder: not singular 'I,' but 'our.'", "Nhắc: không phải số ít 'tôi,' mà 'chúng ta.'", "Pengingat: bukan tunggal 'aku,' melainkan 'kami.'"),
                },
                {
                    "step": 2,
                    "title": q("2. 在天上（指天）", "2. In heaven (point up)", "2. Trên trời (chỉ lên)", "2. Di surga (tunjuk atas)"),
                    "cue": q("另一手指向天空", "The other hand points toward the sky", "Tay kia chỉ lên trời", "Tangan lain menunjuk ke langit"),
                    "desc": q("祂是創造主，不受限於我們的處境。", "He is Creator, not limited by our situation.", "Ngài là Đấng Tạo Hóa, không bị giới hạn bởi hoàn cảnh ta.", "Ia adalah Pencipta, tidak dibatasi situasi kita."),
                },
                {
                    "step": 3,
                    "title": q("3. 父（兩手伸向天）", "3. Father (both hands upward)", "3. Cha (hai tay hướng lên)", "3. Bapa (kedua tangan ke atas)"),
                    "cue": q("兩手一起伸向天", "Both hands reach upward together", "Hai tay cùng hướng lên", "Kedua tangan terulur ke atas bersama"),
                    "desc": q("開口叫父：親近與敬畏放在一起。", "Call Him Father: intimacy and reverence together.", "Mở miệng gọi Cha: gần gũi và kính sợ cùng lúc.", "Ucapkan Bapa: keakraban dan hormat bersama."),
                },
            ],
            "child": {
                "parent_tip": q(
                    "👨‍👩‍👧 先講浪子回家、爸爸跑出來抱他；再做第 1 步手勢與四椅子小走位。不比較誰做得最好。",
                    "👨‍👩‍👧 Tell the homecoming story first—the father runs to hug; then do Step 1 and the four-chair walk. Do not compare who does it best.",
                    "👨‍👩‍👧 Kể chuyện con trở về trước—cha chạy ra ôm; rồi làm bước 1 và đi bốn ghế. Không so ai làm giỏi hơn.",
                    "👨‍👩‍👧 Ceritakan kisah pulang dulu—ayah berlari memeluk; lalu lakukan langkah 1 dan jalan empat kursi. Jangan bandingkan siapa terbaik.",
                ),
                "goals": {
                    "story": q("🎯 知道天上的父高興我們回到祂身邊。", "🎯 Know Father in heaven is glad when we come home to Him.", "🎯 Biết Cha trên trời vui khi chúng ta trở về với Ngài.", "🎯 Tahu Bapa di surga senang saat kita pulang kepada-Nya."),
                    "climb": q("🎯 分辨：禱告不是考試，阿們是「我也這樣求」。", "🎯 Tell that prayer is not a test; Amen means 'I ask this too.'", "🎯 Phân biệt: cầu nguyện không phải kỳ thi; A-men nghĩa là 'tôi cũng cầu như vậy.'", "🎯 Membedakan: doa bukan ujian; Amin berarti 'aku juga memohon demikian.'"),
                    "match": q("🎯 配對：稱父／三願／四求／頌讚。", "🎯 Match: Father / three petitions / four asks / doxology.", "🎯 Ghép: Xưng Cha / ba nguyện / bốn cầu / tôn vinh.", "🎯 Cocokkan: Sapa Bapa / tiga permohonan / empat minta / doksologi."),
                },
                "story_frames": [
                    q("1. 有一個孩子拿了錢離家走得很遠，錢花光了又餓又冷。", "1. A child took money, left home far away, spent it all, and became hungry and cold.", "1. Một bạn nhỏ cầm tiền bỏ nhà đi rất xa, tiêu hết rồi vừa đói vừa lạnh.", "1. Seorang anak membawa uang, pergi jauh dari rumah, menghabiskannya, lalu lapar dan kedinginan."),
                    q("2. 他想回家，卻覺得自己只能當工人，不敢再當兒子。", "2. He wanted to go home, but felt he could only be a worker, not a son anymore.", "2. Bạn ấy muốn về nhà, nhưng nghĩ chỉ còn làm người làm thuê, không dám làm con nữa.", "2. Ia ingin pulang, tetapi merasa hanya boleh jadi pekerja, tidak berani jadi anak lagi."),
                    q("3. 他還在很遠的路上，爸爸就看見了，跑過去緊緊抱住他！", "3. While he was still far away, Dad saw him and ran to hug him tightly!", "3. Bạn còn ở rất xa, bố đã thấy và chạy tới ôm chặt!", "3. Sementara masih jauh, ayah melihatnya dan berlari memeluk erat!"),
                    q("4. 天上的父也像這樣：我們說「天上的父」，祂很高興我們回到祂身邊。", "4. Father in heaven is like that: when we say 'Father in heaven,' He is glad we come home to Him.", "4. Cha trên trời cũng vậy: khi chúng ta nói 'Cha trên trời,' Ngài vui vì chúng ta trở về với Ngài.", "4. Bapa di surga juga demikian: ketika kita berkata 'Bapa di surga,' Ia senang kita pulang kepada-Nya."),
                ],
                "activities": [
                    q("🙌 第 1 步：一手按胸說「我們」→ 一手指天說「在天上」→ 兩手舉高說「父」！", "🙌 Step 1: hand on chest 'Our' → point up 'in heaven' → both hands high 'Father'!", "🙌 Bước 1: tay trên ngực 'Chúng ta' → chỉ trời 'trên trời' → hai tay cao 'Cha'!", "🙌 Langkah 1: tangan di dada 'Kami' → tunjuk atas 'di surga' → kedua tangan tinggi 'Bapa'!"),
                    q("🪑 四椅子小走位：天父 → 三個願 → 四個求 → 讚美神 → 中間說「阿們」。", "🪑 Four-chair walk: Father → three petitions → four asks → praise → middle 'Amen.'", "🪑 Đi bốn ghế: Cha → ba nguyện → bốn cầu → tôn vinh → giữa nói 'A-men.'", "🪑 Jalan empat kursi: Bapa → tiga permohonan → empat minta → puji → tengah 'Amin.'"),
                    q("🤗 「跑出來抱你」遊戲：一個孩子從遠處走回來，大家張開手說「歡迎回家！」", "🤗 'Run-and-hug' game: one child walks back from afar; everyone opens arms and says 'Welcome home!'", "🤗 Trò 'chạy ra ôm': một bạn đi về từ xa; cả lớp dang tay nói 'Chào mừng về nhà!'", "🤗 Permainan 'lari peluk': satu anak berjalan pulang dari jauh; semua membuka tangan dan bilang 'Selamat datang pulang!'"),
                    q("🗣️ 小口訣：「一手按胸、一手指天，兩手舉高叫天父！」", "🗣️ Chant: 'One hand on chest, one hand to the sky, both hands high—call Father!'", "🗣️ Khẩu quyết vui: 'Một tay ngực, một tay trời, hai tay cao—gọi Cha!'", "🗣️ Yel: 'Satu tangan dada, satu tangan langit, kedua tangan tinggi—panggil Bapa!'"),
                ],
                "climb_qs": [
                    {"q": q("1. 禱告一定要用很文雅的長句子才算虔誠嗎？", "1. Must prayer use long fancy sentences to count as devout?", "1. Cầu nguyện phải dùng câu dài tao nhã mới gọi là thành kính sao?", "1. Haruskah doa memakai kalimat panjang yang indah baru dihitung saleh?"), "ans": False},
                    {"q": q("2. 「阿們」的意思，比較像「是的，我也這樣求」嗎？", "2. Does 'Amen' mean something like 'Yes, I ask this too'?", "2. 'A-men' có nghĩa gần với 'Vâng, tôi cũng cầu như vậy' không?", "2. Apakah 'Amin' mirip artinya 'Ya, aku juga memohon demikian'?"), "ans": True},
                    {"q": q("3. 想到「爸爸」覺得難過時，一定要假裝很高興嗎？", "3. If thinking of 'Dad' feels sad, must I pretend to be happy?", "3. Khi nghĩ đến 'bố' thấy buồn, có phải giả vui không?", "3. Jika memikirkan 'ayah' terasa sedih, haruskah pura-pura senang?"), "ans": False},
                    {"q": q("4. 星期天大家一起唱歌禱告，也是跟天父說話嗎？", "4. On Sunday, when we sing and pray together, are we also talking to Father?", "4. Chúa Nhật cùng hát và cầu nguyện, có phải cũng đang nói với Cha không?", "4. Pada Minggu, saat kita menyanyi dan berdoa bersama, apakah kita juga berbicara dengan Bapa?"), "ans": True},
                    {"q": q("5. 一句短短的「天上的父，謝謝你」，天父聽得懂嗎？", "5. Can Father understand a short 'Father in heaven, thank You'?", "5. Cha có hiểu câu ngắn 'Cha trên trời, cảm ơn Ngài' không?", "5. Apakah Bapa mengerti kalimat singkat 'Bapa di surga, terima kasih'?"), "ans": True},
                ],
                "match_pairs": [
                    {"id": "a", "left": q("① 稱父", "① Address Father", "① Xưng Cha", "① Sapa Bapa"), "right": q("宣召、默禱", "Call & silent prayer", "Kêu gọi & lặng cầu", "Panggilan & doa hening")},
                    {"id": "b", "left": q("② 三願", "② Three petitions", "② Ba nguyện", "② Tiga permohonan"), "right": q("讚美、聽道、回應", "Praise, Word, response", "Ca ngợi, nghe đạo, đáp ứng", "Pujian, Firman, tanggapan")},
                    {"id": "c", "left": q("③ 四求", "③ Four asks", "③ Bốn cầu", "③ Empat minta"), "right": q("代禱、認罪", "Intercession & confession", "Cầu thay & xưng tội", "Syafaat & pengakuan")},
                    {"id": "d", "left": q("④ 頌讚＋阿們", "④ Doxology & Amen", "④ Tôn vinh & A-men", "④ Doksologi & Amin"), "right": q("祝福、差遣", "Blessing & sending", "Chúc phước & sai phái", "Berkat & pengutusan")},
                ],
                "action": q(
                    "今天吃飯前或睡覺前，做一次第 1 步手勢，跟天父說一句話。",
                    "Before a meal or bedtime today, do Step 1 once and say one line to Father.",
                    "Hôm nay trước ăn hoặc trước ngủ, làm bước 1 một lần và nói với Cha một câu.",
                    "Hari ini sebelum makan atau tidur, lakukan langkah 1 sekali dan bilang satu kalimat kepada Bapa.",
                ),
                "reassurance": q(
                    "💛 跟天父說話不怕講錯。想到「爸爸」覺得怪怪的或難過，可以告訴老師或爸媽。",
                    "💛 Talking to Father is not about perfect words. If 'Dad' feels strange or sad, you may tell a teacher or parent.",
                    "💛 Nói với Cha không sợ nói sai. Nếu nghĩ đến 'bố' thấy lạ hoặc buồn, có thể kể thầy/cô hoặc ba mẹ.",
                    "💛 Bicara dengan Bapa tidak takut salah. Jika 'ayah' terasa aneh atau sedih, boleh bilang guru atau orang tua.",
                ),
            },
            "advance": {
                "context": q(
                    "主禱文在登山寶訓論敬虔生活的核心（太 6:1–18），糾正「做給人看」與「話多必蒙垂聽」的偏差。馬太稱「我們在天上的父」，路加作「父」。新約保留亞蘭文 Abba（可 14:36；羅 8:15）。",
                    "The Lord's Prayer sits at the heart of the Sermon on the Mount's teaching on piety (Matt 6:1-18), correcting showy prayer and many empty words. Matthew says 'Our Father in heaven'; Luke says 'Father.' The New Testament keeps Aramaic Abba (Mark 14:36; Rom 8:15).",
                    "Bài cầu nguyện chung nằm ở trọng tâm phần dạy đời sống tin kính trong Bài giảng trên núi (Mat 6:1–18), sửa lệch 'làm cho người ta thấy' và 'nói nhiều ắt được nhậm.' Ma-thi-ơ gọi 'Cha chúng tôi ở trên trời'; Lu-ca chỉ 'Cha.' Tân Ước giữ tiếng A-ra-m Abba (Mác 14:36; Rô-ma 8:15).",
                    "Doa Bapa Kami berada di pusat pengajaran kesalehan dalam Kotbah di Bukit (Mat 6:1–18), memperbaiki doa yang dipamerkan dan banyak kata kosong. Matius berkata 'Bapa kami yang di surga'; Lukas 'Bapa.' Perjanjian Baru mempertahankan Abba bahasa Aram (Mrk 14:36; Rm 8:15).",
                ),
                "ext_guard": q(
                    "外部詞條只供背景查考，需連線；禮儀差異依所屬教會立場，不能取代經文與牧者審核。外連膠囊只印一次。",
                    "External links are background only and need internet; liturgy differences follow your church and do not replace Scripture or pastoral review. Print the external capsule once only.",
                    "Liên kết ngoài chỉ tham khảo nền và cần mạng; khác biệt nghi lễ theo hội thánh, không thay Kinh Thánh hay mục sư thẩm định. Viên nang ngoại chỉ in một lần.",
                    "Tautan luar hanya latar belakang dan butuh internet; perbedaan liturgi mengikuti gereja dan tidak menggantikan Alkitab atau tinjauan gembala. Kapsul eksternal dicetak sekali saja.",
                ),
                "word_study": [
                    {
                        "term": q("πατήρ（patēr）／父", "πατήρ (patēr) / Father", "πατήρ (patēr) / Cha", "πατήρ (patēr) / Bapa"),
                        "gloss": q("父親；在主禱文中指天父", "Father; in the Lord's Prayer, the heavenly Father", "Cha; trong Bài cầu nguyện chung chỉ Cha trên trời", "Bapa; dalam Doa Bapa Kami menunjuk Bapa di surga"),
                        "note": q("親近（阿爸）與敬畏（在天上）要並存。", "Intimacy (Abba) and reverence (in heaven) belong together.", "Gần gũi (A-ba) và kính sợ (trên trời) phải đi cùng nhau.", "Keakraban (Abba) dan hormat (di surga) harus bersama."),
                        "links": [
                            {"href": "https://en.wikipedia.org/wiki/Lord%27s_Prayer", "title": q("Wikipedia｜Lord's Prayer", "Wikipedia | Lord's Prayer", "Wikipedia | Lord's Prayer", "Wikipedia | Lord's Prayer")},
                            {"href": "https://www.blueletterbible.org/lexicon/g3962/kjv/tr/0-1/", "title": q("BLB｜G3962 patēr", "BLB | G3962 patēr", "BLB | G3962 patēr", "BLB | G3962 patēr")},
                        ],
                    },
                    {
                        "term": q("ἀββᾶ（abba）／阿爸", "ἀββᾶ (abba) / Abba", "ἀββᾶ (abba) / A-ba", "ἀββᾶ (abba) / Abba"),
                        "gloss": q("亞蘭文親密稱呼「父」", "Aramaic intimate address for 'Father'", "Xưng hô thân mật tiếng A-ra-m: 'Cha'", "Sapaan akrab bahasa Aram untuk 'Bapa'"),
                        "note": q("兒女名分的記號，不是表演親暱。", "A mark of adoption, not a performance of intimacy.", "Dấu hiệu địa vị làm con, không phải trình diễn thân mật.", "Tanda status anak, bukan pertunjukan keakraban."),
                        "links": [
                            {"href": "https://en.wikipedia.org/wiki/Abba_(title)", "title": q("Wikipedia｜Abba", "Wikipedia | Abba", "Wikipedia | Abba", "Wikipedia | Abba")},
                            {"href": "https://www.blueletterbible.org/lexicon/g5/kjv/tr/0-1/", "title": q("BLB｜G5 abba", "BLB | G5 abba", "BLB | G5 abba", "BLB | G5 abba")},
                        ],
                    },
                ],
                "tensions": [
                    {
                        "title": q("親近與敬畏", "Intimacy & Reverence", "Gần gũi & kính sợ", "Keakraban & hormat"),
                        "body": q("只講親近，神易成工具；只講超越，禱告變遙遠。兩者並存。", "Intimacy alone can make God a tool; transcendence alone makes prayer distant. Hold both.", "Chỉ gần gũi, Chúa dễ thành công cụ; chỉ siêu việt, cầu nguyện trở nên xa. Giữ cả hai.", "Hanya keakraban membuat Allah jadi alat; hanya transendensi membuat doa jauh. Pegang keduanya."),
                    },
                    {
                        "title": q("「父」的溫暖與傷痛", "Comfort & Wounds of 'Father'", "Ấm áp & tổn thương của 'Cha'", "Hangat & luka dari 'Bapa'"),
                        "body": q("從啟示認識天父，不是把地上父親往上推。", "Know the Father from revelation—not by projecting earthly fathers upward.", "Nhận biết Cha từ mặc khải—không phóng đại cha dưới đất lên.", "Mengenal Bapa dari wahyu—bukan memproyeksikan ayah dunia ke atas."),
                    },
                ],
                "reflect": [
                    q("主日哪一段最幫助你向天父敞開心？", "Which Sunday moment most helps you open your heart to the Father?", "Nhịp nào trong Chúa Nhật giúp bạn mở lòng với Cha nhất?", "Momen Minggu mana yang paling menolongmu membuka hati kepada Bapa?"),
                    q("「我們」邀請你為誰多說一句禱告？", "Whom does 'our' invite you to pray for with one more sentence?", "'Chúng ta' mời bạn cầu thêm một câu cho ai?", "'Kami' mengundangmu mendoakan siapa dengan satu kalimat tambahan?"),
                ],
            },
            "appendix": {
                "schedule": [
                    q("① 全劇走位 8 分", "1) Full walk-through 8 min", "1) Đi toàn bộ 8 phút", "1) Jalan penuh 8 mnt"),
                    q("② 第 1 步深練 5 分", "2) Step 1 practice 5 min", "2) Luyện bước 1: 5 phút", "2) Latihan langkah 1: 5 mnt"),
                    q("③ 共讀課文 8–10 分", "3) Shared reading 8–10 min", "3) Đọc chung 8–10 phút", "3) Baca bersama 8–10 mnt"),
                    q("④ 主日對照 5 分", "4) Sunday map 5 min", "4) Đối chiếu Chúa Nhật 5 phút", "4) Peta Minggu 5 mnt"),
                    q("⑤ 低壓分享＋行動 10 分", "5) Soft share + action 10 min", "5) Chia sẻ nhẹ + hành động 10 phút", "5) Berbagi lembut + aksi 10 mnt"),
                ],
                "worship_notes": q(
                    "本課對應宣召／默禱。用教會週報把環節放到四位置上；不評論別的教會。是否齊誦主禱文依所屬教會立場。",
                    "This lesson maps to Call to Worship / silent prayer. Use your church bulletin to place moments on the four positions; do not critique other churches. Reciting the Lord's Prayer follows your church's position.",
                    "Bài này ứng với lời kêu gọi / cầu nguyện lặng. Dùng chương trình hội thánh đặt các phần vào bốn vị trí; không phê bình hội khác. Có đồng thanh Bài cầu nguyện chung hay không theo lập trường hội thánh.",
                    "Pelajaran ini sejajar panggilan ibadah / doa hening. Pakai warta gereja untuk menempatkan bagian pada empat posisi; jangan mengkritik gereja lain. Membaca Doa Bapa Kami mengikuti pandangan gereja Anda.",
                ),
                "props": [
                    q("四張椅子或地貼", "Four chairs or floor markers", "Bốn ghế hoặc miếng dán sàn", "Empat kursi atau penanda lantai"),
                    q("1234 口訣卡", "1-2-3-4 mnemonic card", "Thẻ khẩu quyết 1234", "Kartu rumus 1234"),
                    q("教會週報／程序表", "Church bulletin / order of service", "Chương trình hội thánh", "Warta / tata ibadah gereja"),
                ],
                "sticking_points": [
                    {
                        "q": q("卡點 A：「我跟爸爸關係不好，聽到『父』就卡住。」", "Point A: 'My relationship with Dad is hard; Father sticks.'", "Điểm A: 'Quan hệ với bố không tốt; nghe Cha là kẹt.'", "Kendala A: 'Hubungan dengan ayah sulit; mendengar Bapa langsung macet.'"),
                        "a": q("感覺真實，不必立刻溫暖。天父不是爸爸的放大版；可先叫神／主。", "The feeling is real; warmth need not come at once. The Father is not an enlarged dad; God/Lord is OK first.", "Cảm xúc thật; không cần ấm áp ngay. Cha không phải bản phóng đại của bố; có thể gọi Chúa trước.", "Perasaan itu nyata; kehangatan tidak harus segera. Bapa bukan ayah yang dibesarkan; Tuhan boleh dulu."),
                    },
                    {
                        "q": q("卡點 B：「我不會禱告。」", "Point B: 'I do not know how to pray.'", "Điểm B: 'Tôi không biết cầu nguyện.'", "Kendala B: 'Aku tidak tahu berdoa.'"),
                        "a": q("禱告不是演講。開口叫「天上的父」再說一句心裡話就夠。", "Prayer is not a speech. Calling 'Father in heaven' plus one honest line is enough.", "Cầu nguyện không phải diễn thuyết. Gọi 'Cha trên trời' rồi nói một câu trong lòng là đủ.", "Doa bukan pidato. Memanggil 'Bapa di surga' plus satu kalimat dari hati sudah cukup."),
                    },
                    {
                        "q": q("卡點 C：「主日我只是坐著。」", "Point C: 'On Sunday I just sit.'", "Điểm C: 'Chúa Nhật tôi chỉ ngồi.'", "Kendala C: 'Pada Minggu aku hanya duduk.'"),
                        "a": q("把聚會想成四位置；跟著說一聲阿們，你就在參與。", "See the service as four positions; saying Amen with others is already joining in.", "Hãy nghĩ buổi nhóm như bốn vị trí; nói A-men theo mọi người là đã tham gia.", "Bayangkan ibadah sebagai empat posisi; mengucapkan Amin bersama sudah berarti ikut."),
                    },
                    {
                        "q": q("卡點 D：學員主動講出很重的過往怎麼接？", "Point D: How to receive a heavy voluntary disclosure?", "Điểm D: Đón nhận chia sẻ quá khứ nặng thế nào?", "Kendala D: Bagaimana menerima pengungkapan masa lalu yang berat?"),
                        "a": q("先感謝信任、不追問細節；一起安靜被接住。會後轉介。", "Thank them for trust, do not probe details; be quiet together and held. Refer afterward.", "Cảm ơn sự tin tưởng, không gặng hỏi; cùng yên lặng được đỡ lấy. Chuyển tuyến sau.", "Ucapkan terima kasih atas kepercayaan, jangan mengorek; tenang bersama dan didekap. Rujuk setelah kelas."),
                    },
                ],
                "excuses": [
                    {"q": q("1. 禱告要用很文雅的詞才算。", "1. Prayer only counts with elegant words.", "1. Cầu nguyện phải dùng lời tao nhã mới tính.", "1. Doa hanya dihitung jika kata-katanya indah."), "a": q("一句真心話比華麗空話更真實。", "One honest line is more real than polished emptiness.", "Một câu thật đáng hơn lời hoa mỹ trống rỗng.", "Satu kalimat jujur lebih nyata daripada kata indah yang kosong.")},
                    {"q": q("2. 我不會長篇禱告，所以我不屬靈。", "2. I cannot pray long, so I am not spiritual.", "2. Tôi không cầu dài nên không thuộc linh.", "2. Aku tidak bisa doa panjang, jadi aku tidak rohani."), "a": q("短禱告也是敬拜；安靜跟隨也是參與。", "Short prayer is still worship; quiet following is still joining.", "Cầu ngắn vẫn là thờ phượng; thầm theo cũng là tham gia.", "Doa singkat tetap ibadah; mengikuti dengan tenang tetap ikut.")},
                    {"q": q("3. 主日聽不懂，去了也沒用。", "3. I do not understand Sunday service, so going is useless.", "3. Chúa Nhật chẳng hiểu, đi cũng vô ích.", "3. Minggu tidak mengerti, jadi datang sia-sia."), "a": q("用四位置認路；一句阿們就是參與。", "Use the four positions as a map; one Amen is participation.", "Dùng bốn vị trí để định hướng; một tiếng A-men là tham gia.", "Pakai empat posisi sebagai peta; satu Amin adalah partisipasi.")},
                    {"q": q("4. 叫「父」就必須立刻覺得溫暖。", "4. Calling 'Father' must feel warm immediately.", "4. Gọi 'Cha' phải thấy ấm ngay.", "4. Memanggil 'Bapa' harus segera terasa hangat."), "a": q("可以慢慢認識；先叫神／主也可以。", "You may learn slowly; God/Lord first is OK.", "Có thể nhận biết từ từ; gọi Chúa trước cũng được.", "Boleh mengenal pelan; Tuhan dulu juga boleh.")},
                ],
                "do_not_use_redbox": q(
                    "🛡️ 刻意不採用：① 伊斯蘭九十九尊名宗教比較；② 批評他派「念咒」；③ 催逼父親受傷者立刻親暱稱呼；④ 把禱告變成考試／表演；⑤ 禮儀差異比較高下（依所屬教會立場）。",
                    "🛡️ Do Not Use: (1) Islamic 99-names religious comparison; (2) criticizing other traditions as 'chanting spells'; (3) forcing father-wounded learners into intimate titles; (4) turning prayer into exam/performance; (5) ranking liturgy differences (follow your church).",
                    "🛡️ Không dùng: (1) so sánh tôn giáo 99 danh; (2) chỉ trích truyền thống khác là 'niệm chú'; (3) ép người tổn thương gọi thân mật ngay; (4) biến cầu nguyện thành kỳ thi/trình diễn; (5) xếp hạng nghi lễ (theo hội thánh).",
                    "🛡️ Jangan gunakan: (1) perbandingan agama 99 nama; (2) mengkritik tradisi lain sebagai 'mantra'; (3) memaksa yang terluka memakai sebutan akrab segera; (4) menjadikan doa ujian/pertunjukan; (5) meranking perbedaan liturgi (ikuti gereja).",
                ),
                "safety_lines": [
                    q(
                        "① 先接住、不追問、會後轉介：若學員分享受虐、成癮或其他沉重創傷，不在現場逼問細節；先溫柔接住，會後依教會流程轉介。",
                        "1. Receive, do not probe, refer afterward: if a learner shares abuse, addiction, or other heavy trauma, do not press for details; receive gently first, then refer afterward through church process.",
                        "1. Đón nhận, không gặng hỏi, chuyển tuyến sau: nếu học viên chia sẻ xâm hại, nghiện hoặc tổn thương nặng, không ép hỏi chi tiết; đón dịu dàng trước, rồi chuyển theo quy trình hội thánh.",
                        "1. Terima, jangan mengorek, rujuk setelah kelas: jika peserta berbagi kekerasan, kecanduan, atau trauma berat, jangan menekan rincian; terima lembut dulu, lalu rujuk lewat proses gereja.",
                    ),
                    q(
                        "② 危機情況不等會後：若透露未成年人受虐，或出現自傷／自殺危險訊號，立即啟動教牧緊急關懷並聯繫合適保護管道。",
                        "2. Crisis does not wait: if a minor's abuse is disclosed, or self-harm/suicide danger signs appear, activate pastoral emergency care at once and contact appropriate protection channels.",
                        "2. Khủng hoảng không chờ: nếu tiết lộ trẻ bị xâm hại, hoặc có dấu hiệu tự hại/tự tử, lập tức kích hoạt chăm sóc mục vụ khẩn cấp và liên hệ kênh bảo vệ phù hợp.",
                        "2. Krisis tidak menunggu: jika kekerasan terhadap anak diungkapkan, atau muncul tanda bahaya menyakiti diri/bunuh diri, segera aktifkan pendampingan darurat dan hubungi jalur perlindungan yang sesuai.",
                    ),
                ],
                "child_lead": q(
                    "兒童帶領：先故事再手勢；四椅子慢慢走；不比較誰最標準。若孩子對「爸爸」難過，允許說出來，並告訴家長／老師。",
                    "Kids facilitation: story first, then gestures; walk the four chairs slowly; do not compare form. If a child feels sad about 'Dad,' allow them to say so and inform a parent/teacher.",
                    "Dẫn dắt thiếu nhi: kể chuyện trước rồi động tác; đi bốn ghế chậm; không so ai chuẩn hơn. Nếu trẻ buồn về 'bố,' cho phép nói ra và báo phụ huynh/giáo viên.",
                    "Fasilitasi anak: cerita dulu lalu gestur; jalan empat kursi pelan; jangan bandingkan siapa paling benar. Jika anak sedih tentang 'ayah,' izinkan berbicara dan beri tahu orang tua/guru.",
                ),
            },
        },
    }

    digest = hashlib.sha256(json.dumps(pack, ensure_ascii=False, sort_keys=True).encode("utf-8")).hexdigest()[:12]
    pack["content_hash"] = digest
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    json_text = json.dumps(pack, ensure_ascii=False, indent=2)
    OUT_JSON.write_text(json_text + "\n", encoding="utf-8")
    js_text = (
        f"/* Auto-generated offline lesson pack for {UNIT_ID} (file:// compatible, sha256:{digest}) */\n"
        "(function (g) {\n"
        "  g.B100_T4_STUDY_PACKS = g.B100_T4_STUDY_PACKS || {};\n"
        f'  g.B100_STUDY_PACK = g.B100_T4_STUDY_PACKS["{UNIT_ID}"] = {json_text};\n'
        '})(typeof window !== "undefined" ? window : globalThis);\n'
    )
    OUT_JS.write_text(js_text, encoding="utf-8")
    print(f"OK {OUT_JSON.relative_to(ROOT)} ({OUT_JSON.stat().st_size} B) | {OUT_JS.relative_to(ROOT)} ({OUT_JS.stat().st_size} B) | hash={digest}")


if __name__ == "__main__":
    main()
