# -*- coding: utf-8 -*-
"""Build bespoke V2 4-language study pack for T4-T1-L2 (Sin & Repentance: Separation & Turning Back).

Pulls 100% verbatim official Scriptures directly from js/b100_canon_verses.js
(CUV Traditional / KJV / VI 1934 / ID AYT), computes SHA-256 content_hash, and writes:
  - languages/interactive/t4/packs/T4-T1-L2_study_pack.json
  - languages/interactive/t4/packs/T4-T1-L2_study_pack.js  (offline file://, zero fetch)

Run: python scripts/build_t1_l2_study_pack.py
"""
from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CANON_JS = ROOT / "js" / "b100_canon_verses.js"
OUT_DIR = ROOT / "languages" / "interactive" / "t4" / "packs"
OUT_JSON = OUT_DIR / "T4-T1-L2_study_pack.json"
OUT_JS = OUT_DIR / "T4-T1-L2_study_pack.js"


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
    need_keys = ("45:3:23", "23:59:2", "44:3:19-20", "20:28:13")
    for k in need_keys:
        if k not in verses:
            raise KeyError(f"Missing required canonical verse key {k} in js/b100_canon_verses.js")

    v_primary = verses["45:3:23"]
    scripture_primary = {
        "key": "45:3:23",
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
        "source": {
            "zh-Hant": "CUV",
            "en": "KJV",
            "vi": "VI 1934",
            "id": "ID AYT",
        },
    }

    pack = {
        "unit_id": "T4-T1-L2",
        "pillar": "P1",
        "module": "T4_四寶",
        "title": q(
            "罪與悔改：隔離與歸回",
            "Sin & Repentance: Separation and Turning Back",
            "Tội Lỗi & Ăn Năn: Phân Cách Và Quay Trở Về",
            "Dosa & Pertobatan: Terpisah dan Berbalik",
        ),
        "updated": "2026-12-11",
        "assets": {
            "hero_webp": "assets/t1/T4-T1-L2_hero_notext.webp",
            "hero_images": {
                "default": "assets/t1/T4-T1-L2_hero_notext.webp",
                "child": "assets/t1/kids/T4-T1-L2_child_story.webp",
                "advance": "assets/t1/T4-T1-L2_hero_notext.webp",
            },
            "gallery": [
                "../../images/t4/t1/legacy/image011.jpg",
                "../../images/t4/t1/legacy/image012.jpg",
                "../../images/t4/t1/legacy/image013.jpg",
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
            "note": "所有經文逐字取自 js/b100_canon_verses.js（CUV / KJV / VI 1934 / ID AYT），非經文之英／越／印尼教學文字為 AI 暫譯｜待人審。",
        },
        "scripture_primary": scripture_primary,
        "memory_verse_keys": list(need_keys),
        "can_do": q(
            "能用「180° 轉向光」說明罪是與神隔絕、悔改是轉身歸向神，並用一句真誠禱告回應。",
            "Explain sin as separation and repentance as a 180-degree turn toward God, and respond with one honest prayer.",
            "Giải thích tội lỗi là sự phân cách và ăn năn là quay 180 độ về với Đức Chúa Trời bằng một lời cầu nguyện chân thành.",
            "Menjelaskan dosa sebagai keterpisahan dan pertobatan sebagai berbalik 180 derajat kepada Allah, lalu merespons dengan satu doa tulus.",
        ),
        "hymn_refs": [
            {
                "hymn_id": "HYMN-S2-01",
                "title_zh": "《奇異恩典》",
                "title_en": "Amazing Grace",
                "life_stage": 2,
                "usage_note": "回應認罪與蒙恩歸回（僅列歌名，依所屬教會版權與敬拜安排）。",
            },
            {
                "hymn_id": "HYMN-S2-02",
                "title_zh": "《照我本相》／《主，我罪惡滿盈》",
                "title_en": "Just As I Am",
                "life_stage": 2,
                "usage_note": "安靜轉身禱告時選用（僅列歌名，不貼歌詞）。",
            },
        ],
        "rag_safety": {
            "canon_verse_locked": True,
            "pastor_review_required": False,
            "audience_level": "all",
            "do_not_teach_boundary": "嚴禁使用敏感生育或創傷隱喻談論罪念；不用政治或新聞人物舉例；不逼問隱私；賠罪須先評估安全，涉家暴傷害絕不要求受害者面對加害者；不渲染地獄恐嚇。",
        },
        "slides": [
            {
                "slide_no": 1,
                "layout": "hero",
                "title": q(
                    "T4-T1-L2｜罪與悔改：隔離與歸回",
                    "T4-T1-L2 | Sin & Repentance",
                    "T4-T1-L2 | Tội Lỗi & Ăn Năn",
                    "T4-T1-L2 | Dosa & Pertobatan",
                ),
                "bullets": {
                    "zh-Hant": [
                        "不是先算舊帳，而是看清走偏與回頭",
                        "悔改＝180° 轉身面向光（徒 3:19–20）",
                    ],
                    "en": [
                        "Not scorekeeping, but seeing separation and turning home",
                        "Repentance = a 180-degree turn toward God's light",
                    ],
                    "vi": [
                        "Không phải tính sổ lỗi cũ mà là thấy lối rẽ và quay về",
                        "Ăn năn = quay 180 độ hướng về ánh sáng Đức Chúa Trời",
                    ],
                    "id": [
                        "Bukan menghitung kesalahan lama, melainkan sadar dan berbalik",
                        "Bertobat = berbalik 180 derajat menghadap terang Allah",
                    ],
                },
                "speaker_note": q(
                    "銜接 L1 第 5–6 步（罪書下沉、自救撞壁），用溫暖而非恐嚇的語氣談「轉向」。",
                    "Connect to L1 Steps 5-6 warmly without fear tactics.",
                    "Kết nối bước 5-6 của L1 với giọng điệu ấm áp, không dọa nạt.",
                    "Hubungkan dengan langkah 5-6 L1 secara hangat tanpa menakut-nakuti.",
                ),
            },
            {
                "slide_no": 2,
                "layout": "content",
                "title": q(
                    "罪的兩面與射偏靶心",
                    "Missing the Mark: Two Sides of Sin",
                    "Trật Mục Tiêu: Hai Mặt Của Tội Lỗi",
                    "Meleset dari Sasaran: Dua Sisi Dosa",
                ),
                "bullets": {
                    "zh-Hant": [
                        "原意像射箭未中靶心（羅 3:23）",
                        "不該作卻作；該作卻不作（賽 59:2）",
                    ],
                    "en": [
                        "Sin means missing God's mark of relationship (Rom 3:23)",
                        "Doing wrong and leaving good undone (Isa 59:2)",
                    ],
                    "vi": [
                        "Tội lỗi nghĩa là trật mục tiêu mối tương giao (Rô-ma 3:23)",
                        "Làm điều sai và bỏ qua điều thiện phải làm (Ê-sai 59:2)",
                    ],
                    "id": [
                        "Dosa berarti meleset dari sasaran relasi dengan Allah (Rm 3:23)",
                        "Melakukan yang salah dan melalaikan yang baik (Yes 59:2)",
                    ],
                },
                "speaker_note": q(
                    "強調罪是關係斷裂，而非單純道德扣分表。",
                    "Emphasize broken relationship, not merely a rule checklist.",
                    "Nhấn mạnh sự đứt gãy mối quan hệ, không chỉ là danh sách lỗi.",
                    "Tekankan relasi yang retak, bukan sekadar daftar pelanggaran.",
                ),
            },
            {
                "slide_no": 3,
                "layout": "content",
                "title": q(
                    "靠自己行善為何回不去？",
                    "Why Self-Effort Cannot Bridge the Gap",
                    "Vì Sao Tự Cứu Không Thể Nối Lại Nhịp Cầu?",
                    "Mengapa Usaha Sendiri Tak Cukup?",
                ),
                "bullets": {
                    "zh-Hant": [
                        "自救小梯子撞壁：功德無法抹平隔絕",
                        "看清無力，正是迎接十架恩典的起點",
                    ],
                    "en": [
                        "Good deeds cannot erase separation from a holy God",
                        "Seeing our limit opens the heart to Christ's grace",
                    ],
                    "vi": [
                        "Việc lành không thể xóa bỏ bức tường ngăn cách",
                        "Nhận biết giới hạn mở lòng đón nhận ân điển Đấng Christ",
                    ],
                    "id": [
                        "Perbuatan baik tak dapat menghapus keterpisahan dari Allah",
                        "Menyadari keterbatasan membuka hati bagi anugerah Kristus",
                    ],
                },
                "speaker_note": q(
                    "為 L3 十字架代贖鋪路，本課不把人留在絕望裡。",
                    "Pave the way for L3 Cross atonement; never leave learners in despair.",
                    "Mở đường cho bài L3 về Thập tự giá; không để học viên tuyệt vọng.",
                    "Buka jalan menuju L3 Salib; jangan tinggalkan peserta dalam putus asa.",
                ),
            },
            {
                "slide_no": 4,
                "layout": "content",
                "title": q(
                    "悔改＝觀念轉變＋方向轉身",
                    "Repentance = Changed Mind + Changed Direction",
                    "Ăn Năn = Đổi Tâm Trí + Đổi Hướng Đi",
                    "Pertobatan = Berubah Pikiran + Berubah Arah",
                ),
                "bullets": {
                    "zh-Hant": [
                        "希臘文 metanoia：心意更新、180° 轉向光",
                        "區分羞恥自責 vs 恩典中的誠實歸回",
                    ],
                    "en": [
                        "Metanoia means turning mind and footsteps 180 degrees",
                        "Shame condemns; grace invites honest return",
                    ],
                    "vi": [
                        "Metanoia là đổi mới tâm trí và quay bước 180 độ",
                        "Xấu hổ đẩy ra xa; ân điển mời gọi trở về chân thật",
                    ],
                    "id": [
                        "Metanoia berarti pembaruan pikiran dan arah 180 derajat",
                        "Rasa malu menghukum; anugerah mengundang pulang dengan jujur",
                    ],
                },
                "speaker_note": q(
                    "重點區分「羞恥定罪」與「聖靈溫柔光照」。",
                    "Distinguish toxic shame from gentle conviction.",
                    "Phân biệt mặc cảm lên án với sự cáo trách dịu dàng của Thánh Linh.",
                    "Bedakan rasa malu yang menghukum dengan teguran lembut Roh Kudus.",
                ),
            },
            {
                "slide_no": 5,
                "layout": "content",
                "title": q(
                    "悔改五步與恩典次序",
                    "Five Steps of Repentance & Grace Order",
                    "Năm Bước Ăn Năn Và Thứ Tự Ân Điển",
                    "Lima Langkah Pertobatan & Urutan Anugerah",
                ),
                "bullets": {
                    "zh-Hant": [
                        "知罪 → 悔罪 → 認罪 → 賠罪 → 恨罪",
                        "撒該先蒙耶穌接納，才甘心修復（路 19）",
                    ],
                    "en": [
                        "Conviction, sorrow, confession, repair, turning from evil",
                        "Jesus welcomed Zacchaeus first; restoration followed",
                    ],
                    "vi": [
                        "Nhận biết, đau buồn, xưng tội, bồi hoàn, ghét điều ác",
                        "Chúa tiếp nhận Xa-chê trước rồi sự phục hồi theo sau",
                    ],
                    "id": [
                        "Sadar, menyesal, mengaku, memulihkan, menjauhi dosa",
                        "Yesus menerima Zakheus dulu, lalu pemulihan menyusul",
                    ],
                },
                "speaker_note": q(
                    "提醒五步是方向不是通關門檻；涉家暴傷害絕不逼當面對質。",
                    "Emphasize grace first; never force unsafe face-to-face confrontation.",
                    "Nhấn mạnh ân điển trước; không ép nạn nhân gặp kẻ gây hại.",
                    "Tekankan anugerah dahulu; utamakan keamanan dalam pemulihan.",
                ),
            },
            {
                "slide_no": 6,
                "layout": "content",
                "title": q(
                    "主日敬拜與本週一句禱告",
                    "Sunday Worship & One Honest Prayer",
                    "Thờ Phượng Chúa Nhật & Lời Cầu Nguyện",
                    "Ibadah Minggu & Satu Doa Jujur",
                ),
                "bullets": {
                    "zh-Hant": [
                        "主日敬拜：認罪禱告與赦罪確據（依所屬教會程序）",
                        "本週行動：安靜向神說實話，願向祂轉身",
                    ],
                    "en": [
                        "Sunday worship: confession & assurance (per church liturgy)",
                        "This week: speak honestly to God and turn toward Him",
                    ],
                    "vi": [
                        "Thờ phượng: cầu nguyện xưng tội & đảm bảo tha thứ",
                        "Tuần này: nói thật với Chúa và quay bước hướng về Ngài",
                    ],
                    "id": [
                        "Ibadah Minggu: pengakuan dosa & berita anugerah",
                        "Minggu ini: jujur kepada Allah dan berbalik kepada-Nya",
                    ],
                },
                "speaker_note": q(
                    "以低壓、溫暖的一句禱告收尾，預告 L3 十字架救法。",
                    "Close with a gentle one-line prayer and preview L3.",
                    "Kết thúc bằng lời cầu nguyện ngắn nhẹ nhàng và giới thiệu L3.",
                    "Tutup dengan doa singkat yang hangat dan perkenalkan L3.",
                ),
            },
        ],
        "flashcards": [
            {
                "id": "l2-fc-1",
                "verse_key": "45:3:23",
                "gesture": "雙手上舉相接（複習）",
                "front": q(
                    "卡 1｜聖經裡「罪」最核心的意思是什麼？",
                    "Card 1 | What is the core biblical meaning of sin?",
                    "Thẻ 1 | Ý nghĩa cốt lõi của tội lỗi trong Kinh Thánh là gì?",
                    "Kartu 1 | Apa arti inti dosa menurut Alkitab?",
                ),
                "back": q(
                    "不只是犯錯清單，而是像射箭偏離靶心，整個人與賜生命的神斷了連結（羅 3:23）。",
                    "More than breaking rules—it is missing the mark and breaking relationship with God (Rom 3:23).",
                    "Không chỉ là danh sách lỗi lầm, mà như bắn trật mục tiêu và đứt kết nối với Đức Chúa Trời (Rô-ma 3:23).",
                    "Bukan sekadar daftar salah, melainkan meleset dari sasaran dan terputus relasi dari Allah (Rm 3:23).",
                ),
            },
            {
                "id": "l2-fc-2",
                "verse_key": "23:59:2",
                "gesture": "右手抱罪書下沉",
                "front": q(
                    "卡 2｜動作裡「右手抱罪書下沉」代表什麼？",
                    "Card 2 | What does the right hand sinking with the sin book show?",
                    "Thẻ 2 | Tay phải ôm sách tội hạ xuống biểu thị điều gì?",
                    "Kartu 2 | Apa makna tangan kanan memikul buku dosa lalu turun?",
                ),
                "back": q(
                    "代表罪使人與神隔絕；不是神冷漠丟下人，而是人偏行己路離了光（賽 59:2）。",
                    "Sin separates humanity from God; people turn away from the light, not God abandoning them (Isa 59:2).",
                    "Tội lỗi ngăn cách con người với Chúa; chính chúng ta đi lệch hướng chứ không phải Ngài bỏ rơi (Ê-sai 59:2).",
                    "Dosa memisahkan manusia dari Allah; manusia menjauh dari terang, bukan Allah yang menolak (Yes 59:2).",
                ),
            },
            {
                "id": "l2-fc-3",
                "verse_key": "45:3:23",
                "gesture": "下沉後三次上提撞壁",
                "front": q(
                    "卡 3｜好人多做善事，能靠自己修補隔絕嗎？",
                    "Card 3 | Can good deeds alone repair separation from God?",
                    "Thẻ 3 | Chỉ làm việc thiện có tự hàn gắn sự ngăn cách được không?",
                    "Kartu 3 | Bisakah perbuatan baik saja memperbaiki keterpisahan?",
                ),
                "back": q(
                    "不能。行善很有價值，但無法塗抹過去的虧欠與恢復與聖潔神的關係，因此我們需要救主。",
                    "No. Good deeds matter in life, yet cannot erase past guilt or restore holy fellowship on their own.",
                    "Không. Việc thiện đáng quý nhưng không thể tự xóa bỏ ngăn cách; vì thế chúng ta cần Đấng Cứu Thế.",
                    "Tidak. Kebaikan tetap mulia, tetapi tidak sanggup menghapus jurang dosa; kita membutuhkan Juruselamat.",
                ),
            },
            {
                "id": "l2-fc-4",
                "verse_key": "44:3:19-20",
                "gesture": "停步轉身 180° 面向前方",
                "front": q(
                    "卡 4｜「悔改」和「自責難過」有什麼不同？",
                    "Card 4 | How is repentance different from mere remorse?",
                    "Thẻ 4 | Ăn năn khác gì với chỉ buồn bã tự trách?",
                    "Kartu 4 | Apa bedanya pertobatan dengan sekadar rasa bersalah?",
                ),
                "back": q(
                    "自責只停在罵自己；悔改（metanoia）是心意更新、180° 轉身面向神，迎向安舒的日子（徒 3:19–20）。",
                    "Remorse loops in self-blame; repentance (metanoia) turns mind and life 180 degrees toward God's refreshing (Acts 3:19-20).",
                    "Tự trách chỉ quanh quẩn dằn vặt; ăn năn là đổi mới tâm trí và quay 180 độ về với Chúa để nhận sự tươi mới (Công 3:19-20).",
                    "Penyesalan hanya menyalahkan diri; pertobatan (metanoia) membalikkan hati 180 derajat kepada kelegaan dari Tuhan (Kis 3:19-20).",
                ),
            },
            {
                "id": "l2-fc-5",
                "verse_key": "20:28:13",
                "gesture": "放下重擔、雙手敞開",
                "front": q(
                    "卡 5｜遮掩過犯與誠實認罪，結局差在哪裡？",
                    "Card 5 | What is the difference between hiding sin and confessing it?",
                    "Thẻ 5 | Che giấu tội lỗi và thành thật xưng nhận khác nhau thế nào?",
                    "Kartu 5 | Apa bedanya menyembunyikan dosa dan mengakuinya?",
                ),
                "back": q(
                    "「遮掩自己罪過的，必不亨通；承認離棄罪過的，必蒙憐恤。」（箴 28:13）誠實帶來釋放與憐憫。",
                    "Whoever conceals sin does not prosper, but whoever confesses and turns away finds mercy (Prov 28:13).",
                    "Người giấu tội mình sẽ không may mắn, nhưng ai xưng ra và lìa bỏ nó sẽ được thương xót (Châm 28:13).",
                    "Siapa menyembunyikan pelanggaran tidak akan beruntung, tetapi yang mengakuinya dan meninggalkannya akan disayangi (Ams 28:13).",
                ),
            },
            {
                "id": "l2-fc-6",
                "verse_key": "44:3:19-20",
                "gesture": "向前跨出一步",
                "front": q(
                    "卡 6｜悔改五步是「先過五關才配蒙赦免」嗎？",
                    "Card 6 | Must we pass all five steps before God forgives us?",
                    "Thẻ 6 | Có phải hoàn thành đủ năm bước rồi mới xứng được tha thứ?",
                    "Kartu 6 | Haruskah menyelesaikan lima langkah dulu baru diampuni?",
                ),
                "back": q(
                    "不是！撒該是先被耶穌接納，才甘心償還（路 19:5–9）。赦免的根據永遠是基督的恩典。",
                    "No! Jesus welcomed Zacchaeus first, and joyful restitution flowed from grace (Luke 19:5-9).",
                    "Không! Chúa Giê-xu tiếp nhận Xa-chê trước, rồi lòng biết ơn mới dẫn đến bồi hoàn (Lu-ca 19:5-9).",
                    "Tidak! Yesus menerima Zakheus lebih dahulu, baru kemudian pemulihan mengalir dari kasih karunia (Luk 19:5-9).",
                ),
            },
        ],
        "quiz": [
            {
                "id": "l2-q1",
                "verse_key": "45:3:23",
                "question": q(
                    "1. 聖經說「世人都犯了罪，虧缺了神的榮耀」（羅 3:23），在動作版裡最貼近哪個畫面？",
                    "1. In Romans 3:23, 'all have sinned' is best pictured by which image in this lesson?",
                    "1. Trong Rô-ma 3:23, 'mọi người đều đã phạm tội' gần với hình ảnh nào nhất?",
                    "1. Dalam Roma 3:23, 'semua orang telah berbuat dosa' paling tepat digambarkan seperti apa?",
                ),
                "options": {
                    "zh-Hant": [
                        "只有犯重罪的人才算有罪",
                        "像射箭偏離靶心，人與神原本的關係出現隔絕",
                        "神拿放大鏡專門等著抓人把柄",
                        "只要外表禮貌就不算虧缺",
                    ],
                    "en": [
                        "Only people who commit major crimes are sinners",
                        "Missing the target—humanity is separated from God's fellowship",
                        "God waits with a magnifying glass to punish small mistakes",
                        "Polite manners remove all spiritual separation",
                    ],
                    "vi": [
                        "Chỉ người phạm trọng tội mới có tội",
                        "Như bắn trật mục tiêu—con người bị ngăn cách khỏi tương giao với Chúa",
                        "Chúa cầm kính lúp rình bắt lỗi từng chút",
                        "Chỉ cần cư xử lịch sự là không còn ngăn cách",
                    ],
                    "id": [
                        "Hanya pelaku kejahatan besar yang berdosa",
                        "Seperti panah meleset dari sasaran—manusia terpisah dari relasi dengan Allah",
                        "Allah menunggu dengan kaca pembesar untuk menghukum",
                        "Kesopanan lahiriah menghapus keterpisahan rohani",
                    ],
                },
                "answer_index": 1,
                "explanation": q(
                    "「罪」原意像射偏靶心（hamartia），核心是人偏離神、關係隔絕，而不只是違法清單。",
                    "Sin (hamartia) means missing the mark—broken alignment and separation from God.",
                    "Tội lỗi (hamartia) nghĩa là trật mục tiêu—lệch hướng và đứt kết nối với Đức Chúa Trời.",
                    "Dosa (hamartia) berarti meleset dari sasaran—relasi dan arah hidup menyimpang dari Allah.",
                ),
            },
            {
                "id": "l2-q2",
                "verse_key": "44:3:19-20",
                "question": q(
                    "2. 關於「悔改」（metanoia），以下哪一種理解最合乎聖經？",
                    "2. Which description best matches biblical repentance (metanoia)?",
                    "2. Mô tả nào đúng nhất với ý nghĩa 'ăn năn' (metanoia) trong Kinh Thánh?",
                    "2. Gambaran mana yang paling sesuai dengan pertobatan (metanoia) alkitabiah?",
                ),
                "options": {
                    "zh-Hant": [
                        "一定要當眾痛哭流涕才算真心悔改",
                        "不斷罵自己「我是爛人、沒救了」",
                        "心意更新並 180° 轉身面向神，走回光與生命的方向",
                        "把過去所有隱私細節全部公開交代",
                    ],
                    "en": [
                        "Crying loudly in public is required for genuine repentance",
                        "Repeating 'I am worthless and hopeless'",
                        "A renewed mind and a 180-degree turn toward God and His light",
                        "Revealing every private detail of your past in front of everyone",
                    ],
                    "vi": [
                        "Phải khóc thật lớn trước đám đông mới là ăn năn thật",
                        "Liên tục tự mắng mình vô dụng và hết hy vọng",
                        "Đổi mới tâm trí và quay 180 độ hướng về Đức Chúa Trời",
                        "Kể công khai mọi bí mật riêng tư trước cả nhóm",
                    ],
                    "id": [
                        "Harus menangis keras di depan umum baru dianggap tulus",
                        "Terus menghina diri sendiri sebagai orang tak berguna",
                        "Pembaruan pikiran dan berbalik 180 derajat menuju Allah dan terang-Nya",
                        "Membuka seluruh detail masa lalu di hadapan banyak orang",
                    ],
                },
                "answer_index": 2,
                "explanation": q(
                    "悔改不是自我定罪或情緒表演，而是從背對光轉為面向神（徒 3:19–20）。",
                    "Repentance is not theatrical grief or shame; it is turning around toward God's grace (Acts 3:19-20).",
                    "Ăn năn không phải diễn cảm xúc hay mặc cảm, mà là quay bước hướng về ân điển Chúa (Công 3:19-20).",
                    "Pertobatan bukan drama emosi atau rasa malu, melainkan berbalik menuju anugerah Allah (Kis 3:19-20).",
                ),
            },
            {
                "id": "l2-q3",
                "verse_key": "20:28:13",
                "question": q(
                    "3. 撒該說要償還訛詐人的錢（路 19:8–9），這件事在恩典次序上教導我們什麼？",
                    "3. What does Zacchaeus's story (Luke 19:5-9) teach about the order of grace and restitution?",
                    "3. Câu chuyện Xa-chê (Lu-ca 19:5-9) dạy gì về thứ tự giữa ân điển và sự bồi hoàn?",
                    "3. Apa yang diajarkan kisah Zakheus (Luk 19:5-9) tentang urutan anugerah dan pemulihan?",
                ),
                "options": {
                    "zh-Hant": [
                        "必須先賠完所有錢，耶穌才願意走進他家",
                        "耶穌先主動接納他，他在蒙恩之後甘心作出修復行動",
                        "只要有錢就能買到神的赦免",
                        "信主以後不需要對人負責",
                    ],
                    "en": [
                        "He had to pay everyone back before Jesus would visit him",
                        "Jesus welcomed him first, and joyful restoration grew out of grace",
                        "Money can buy God's forgiveness",
                        "Believers never need to care about repairing harm",
                    ],
                    "vi": [
                        "Ông phải đền hết tiền trước thì Chúa Giê-xu mới đến thăm",
                        "Chúa Giê-xu tiếp nhận ông trước, rồi sự bồi hoàn nảy nở từ ân điển",
                        "Tiền bạc có thể mua được sự tha thứ của Chúa",
                        "Tin Chúa rồi thì không cần quan tâm việc sửa sai",
                    ],
                    "id": [
                        "Ia harus melunasi semua dulu baru Yesus mau datang ke rumahnya",
                        "Yesus menerimanya lebih dahulu, lalu pemulihan lahir dari kasih karunia",
                        "Uang dapat membeli pengampunan Allah",
                        "Orang percaya tidak perlu peduli pada pemulihan relasi",
                    ],
                },
                "answer_index": 1,
                "explanation": q(
                    "修復與賠罪是蒙恩後的果子，不是換取赦免的入場券；且凡涉及安全風險必先以保護受害者為優先。",
                    "Restoration is the fruit of grace, never the price to earn forgiveness—and safety always comes first.",
                    "Sự phục hồi là bông trái của ân điển, không phải cái giá mua sự tha thứ; sự an toàn luôn ưu tiên hàng đầu.",
                    "Pemulihan adalah buah anugerah, bukan harga untuk membeli pengampunan; keamanan selalu yang utama.",
                ),
            },
            {
                "id": "l2-q4",
                "verse_key": "23:59:2",
                "question": q(
                    "4. 小組裡有新朋友說：「我一聽到『罪』就覺得自己很爛、神一定討厭我。」最適合怎麼回應？",
                    "4. A newcomer says, 'Hearing the word sin makes me feel worthless.' What is the healthiest response?",
                    "4. Một người mới nói: 'Nghe chữ tội lỗi tôi thấy mình thật tệ hại.' Phản hồi lành mạnh nhất là gì?",
                    "4. Seorang peserta baru berkata, 'Mendengar kata dosa membuat saya merasa tidak berharga.' Bagaimana respons terbaik?",
                ),
                "options": {
                    "zh-Hant": [
                        "請他立刻當眾列舉過去十件錯事",
                        "溫柔澄清：談罪不是貼標籤算舊帳，而是看見我們走偏了，天父正等我們轉身回家",
                        "告訴他只要心情別想就好，聖經沒在講罪",
                        "說他還不夠悔改，回家多哭幾次",
                    ],
                    "en": [
                        "Ask them to list ten past mistakes in front of the group",
                        "Gently clarify: talking about sin is not shaming—it reveals we drifted, and the Father welcomes us home",
                        "Tell them the Bible never really talks about sin",
                        "Say they have not cried enough yet",
                    ],
                    "vi": [
                        "Yêu cầu họ kể công khai mười lỗi sai trước cả nhóm",
                        "Nhẹ nhàng giải thích: nói về tội không để dán nhãn mà để thấy lối lệch và Cha đang đón ta quay về",
                        "Nói rằng Kinh Thánh không hề đề cập đến tội lỗi",
                        "Bảo họ về nhà khóc thêm mới đủ thành tâm",
                    ],
                    "id": [
                        "Meminta mereka menyebutkan sepuluh kesalahan di depan kelompok",
                        "Menjelaskan dengan lembut: membahas dosa bukan untuk mempermalukan, melainkan sadar kita menyimpang dan Bapa menanti kita pulang",
                        "Mengatakan Alkitab sebenarnya tidak membahas dosa",
                        "Menyuruh mereka menangis lebih keras lagi",
                    ],
                },
                "answer_index": 1,
                "explanation": q(
                    "區分「羞恥定罪」與「恩典光照」是本課牧養核心，絕不挖隱私或情緒勒索。",
                    "Distinguishing shaming from grace-filled invitation is the pastoral heart of L2.",
                    "Phân biệt lên án mặc cảm với lời mời ân điển là trọng tâm mục vụ của bài L2.",
                    "Membedakan penghukuman dari undangan anugerah adalah inti penggembalaan L2.",
                ),
            },
            {
                "id": "l2-q5",
                "verse_key": "20:28:13",
                "question": q(
                    "5. 當初信者已認罪，隔週又不小心犯了類似的小過失，該怎麼看待？",
                    "5. If a new believer confesses sin yet stumbles again next week, how should they view it?",
                    "5. Nếu tân tín hữu đã xưng tội nhưng tuần sau lại vấp ngã, họ nên nhìn nhận thế nào?",
                    "5. Jika orang percaya baru sudah mengaku dosa namun minggu depan terjatuh lagi, bagaimana sikap yang benar?",
                ),
                "options": {
                    "zh-Hant": [
                        "代表之前的悔改全部無效，神已經放棄他",
                        "悔改既是一次轉向，也是每天的轉向；跌倒了再向神誠實回頭，在群體裡一起成長",
                        "乾脆躲起來不要再回教會",
                        "假裝沒發生過，遮掩過去就好",
                    ],
                    "en": [
                        "Their earlier repentance failed and God gave up on them",
                        "Repentance is both an initial turn and a daily turning back to God's mercy in supportive fellowship",
                        "Hide away and stop attending church",
                        "Pretend nothing happened and cover it up",
                    ],
                    "vi": [
                        "Sự ăn năn trước đó vô hiệu và Chúa đã bỏ cuộc",
                        "Ăn năn vừa là bước quay đầu ban đầu vừa là hành trình mỗi ngày trở về với lòng thương xót Chúa trong hội thánh",
                        "Trốn tránh và ngừng đến nhóm",
                        "Giả vờ không có chuyện gì và che giấu đi",
                    ],
                    "id": [
                        "Pertobatan sebelumnya gagal dan Allah sudah menyerah",
                        "Pertobatan adalah langkah awal sekaligus berbalik setiap hari kepada kemurahan Tuhan dalam persekutuan",
                        "Menghindar dan berhenti bergereja",
                        "Berpura-pura tidak terjadi apa-apa dan menyembunyikannya",
                    ],
                },
                "answer_index": 1,
                "explanation": q(
                    "箴 28:13 應許承認離棄的必蒙憐恤；神的恩典沒有用完的時候，門訓同行幫助我們站穩。",
                    "Proverbs 28:13 promises mercy to honest confession; God's grace never runs dry.",
                    "Châm ngôn 28:13 hứa sự thương xót cho người thành thật xưng nhận; ân điển Chúa không bao giờ cạn.",
                    "Amsal 28:13 menjanjikan belas kasihan bagi pengakuan yang jujur; anugerah Allah tak pernah habis.",
                ),
            },
        ],
        "proto_content": {
            "hero_lead": q(
                "把「罪」聽成定罪羞辱，遇到軟弱只敢躲起來？本課用「180° 轉向光」幫你分清自責與回頭：悔改不是把自己打趴，而是轉身面向愛你的神。",
                "Afraid the word 'sin' only means shame and scorekeeping? Discover the 180-degree turn toward light: repentance is turning home to a loving God, not beating yourself down.",
                "Ngại chữ 'tội lỗi' vì sợ bị lên án? Bài học 'Quay 180 độ về ánh sáng' giúp phân biệt tự trách và quay về với Đức Chúa Trời yêu thương.",
                "Takut kata 'dosa' hanya berarti rasa malu? Temukan makna berbalik 180 derajat ke arah terang: pertobatan adalah pulang kepada Allah yang mengasihi, bukan menghakimi diri.",
            ),
            "worship_bridge": q(
                "⛪ 主日敬拜對應：認罪禱告與赦罪確據——在安靜中向神說實話，再領受祂赦免的應許（依所屬教會程序）。",
                "⛪ Sunday Worship Bridge: Prayer of Confession & Assurance of Pardon — speak honestly to God and receive His promise of mercy (according to your church's liturgy).",
                "⛪ Nhịp cầu Thờ phượng Chúa Nhật: Cầu nguyện xưng tội & Đảm bảo tha thứ — thành thật với Chúa và đón nhận lời hứa tha thứ (theo nghi thức hội thánh địa phương).",
                "⛪ Jembatan Ibadah Minggu: Doa Pengakuan Dosa & Berita Anugerah — jujur di hadapan Allah dan menerima janji pengampunan-Nya (sesuai liturgi gereja setempat).",
            ),
            "micro_theater": q(
                "🎬 情境開場（浪子與迷羊）：小羊並不是故意想掉進深谷，只是邊走邊分心、背對著光愈走愈遠；直到聽見牧羊人溫柔叫喚牠的名字，停下來轉身那一刻，回家的路就亮起來了。",
                "🎬 Opening Scene (Lost Sheep & Prodigal): The sheep did not plan to fall into a dark ravine—it simply drifted with its back to the light until the Shepherd called its name and it turned around.",
                "🎬 Tiểu phẩm mở đầu (Chiên lạc & Người con hoang đàng): Chú chiên không định rơi xuống vực tối, chỉ mải mê rẽ lối quay lưng với ánh sáng cho đến khi nghe tiếng Người Chăn gọi tên mình.",
                "🎬 Adegan Pembuka (Domba Hilang): Domba itu tidak berniat jatuh ke lembah gelap; ia hanya berjalan menyimpang membelakangi terang sampai mendengar suara Gembala memanggil namanya.",
            ),
            "take_home": q(
                "悔改不是把自己罵到無地自容，而是停下偏行的腳步，180° 轉身面向光。",
                "Repentance is not beating yourself down—it is stopping a drifting path and turning 180 degrees toward God's light.",
                "Ăn năn không phải tự dằn vặt đến tuyệt vọng, mà là dừng lối đi lệch và quay 180 độ về phía ánh sáng.",
                "Pertobatan bukan merendahkan diri sampai putus asa, melainkan berhenti dari jalan menyimpang dan berbalik 180 derajat menghadap terang.",
            ),
            "one_action": q(
                "今晚安靜 1 分鐘：想今天說話、情緒或決定上一個走偏的小地方，輕聲禱告：「主啊，求你光照我，幫助我願意向你轉身。」",
                "Pause for 1 quiet minute tonight: notice one small area in words, mood, or choices where you drifted, and pray: 'Lord, shine Your light and help me turn toward You.'",
                "Dành 1 phút yên lặng tối nay: nhớ một điểm nhỏ trong lời nói hay cảm xúc bị lệch hướng, rồi cầu nguyện: 'Lạy Chúa, xin soi sáng và giúp con quay về cùng Ngài.'",
                "Ambil 1 menit tenang malam ini: ingat satu hal kecil dalam perkataan atau sikap yang melenceng, lalu berdoa: 'Tuhan, terangi hatiku dan tolong aku berbalik kepada-Mu.'",
            ),
            "prayer_std": q(
                "天父，謝謝你沒有放棄我們。我承認自己有時偏行己路、與你隔絕。求你溫柔光照我，幫助我不是躲在羞愧裡，而是真心向你轉身；也預備我的心，認識你在基督裡為我預備的救恩。奉耶穌的名，阿們。",
                "Heavenly Father, thank You for never giving up on us. I admit I have drifted my own way. Shine Your gentle light so I do not hide in shame, but honestly turn toward You and receive the grace prepared in Christ. In Jesus' name, Amen.",
                "Lạy Cha Thiên Thượng, cảm ơn Ngài không từ bỏ chúng con. Con nhận biết mình nhiều lần đi lệch đường. Xin ánh sáng dịu dàng của Ngài giúp con không trốn trong xấu hổ mà quay về cùng Ngài, mở lòng đón ân điển trong Đấng Christ. Nhân danh Chúa Giê-xu, A-men.",
                "Bapa di surga, terima kasih Engkau tidak menyerah atas kami. Aku mengaku sering berjalan menurut caraku sendiri. Terangilah hatiku dengan lembut agar aku tidak bersembunyi dalam rasa malu, melainkan sungguh berbalik kepada-Mu dan menyambut kasih karunia dalam Kristus. Dalam nama Yesus, Amin.",
            ),
            "prayer_short": q(
                "主啊，求你光照我，幫助我願意向你轉身，重新走對的路。阿們。",
                "Lord, shine Your light on me and help me turn back toward Your path. Amen.",
                "Lạy Chúa, xin soi sáng con và giúp con quay bước đi lại con đường đúng. A-men.",
                "Tuhan, terangi aku dan tolong aku berbalik berjalan di jalan yang benar. Amin.",
            ),
            "turnaround_stages": [
                {
                    "angle": 0,
                    "tone": "mist",
                    "label": q("0° 背對光・偏行己路", "0° Back to the Light", "0° Quay Lưng Với Ánh Sáng", "0° Membelakangi Terang"),
                    "headline": q(
                        "走偏與隔絕：不是神冷漠，是人背對了生命的源頭",
                        "Drifting & Separation: Turning Away from the Source of Life",
                        "Lệch Hướng & Phân Cách: Xa Rời Nguồn Sự Sống",
                        "Menyimpang & Terpisah: Menjauh dari Sumber Hidup",
                    ),
                    "desc": q(
                        "罪（hamartia）像射箭偏離靶心，使人與神隔絕（羅 3:23；賽 59:2）。就算外表體面，心裡仍容易空虛、防衛或傷人。",
                        "Sin (hamartia) is missing the target—separation from God (Rom 3:23; Isa 59:2). Even a polite exterior can hide inner emptiness.",
                        "Tội lỗi (hamartia) như bắn trật đích, gây ngăn cách với Đức Chúa Trời (Rô-ma 3:23; Ê-sai 59:2).",
                        "Dosa (hamartia) seperti meleset dari sasaran—terpisah dari Allah (Rm 3:23; Yes 59:2) meski tampak baik dari luar.",
                    ),
                    "verse_key": "23:59:2",
                },
                {
                    "angle": 90,
                    "tone": "pause",
                    "label": q("90° 停步醒悟・自救撞壁", "90° Pause & Realize", "90° Dừng Lại & Tỉnh Thức", "90° Berhenti & Sadar"),
                    "headline": q(
                        "看清自救的極限：懊悔與好行為都無法自己抹平鴻溝",
                        "Seeing Our Limit: Remorse or Self-Effort Alone Cannot Cross the Gap",
                        "Nhận Ra Giới Hạn: Tự Cứu Không Thể Vượt Qua Hố Sâu",
                        "Menyadari Batas Diri: Usaha Sendiri Tak Mampu Menyeberangi Jurang",
                    ),
                    "desc": q(
                        "對應 L1 第 6 步「往上爬又落下」：誠實面對「我靠自己回不去」，不是絕望，而是放下驕傲、停止遮掩的轉折點（箴 28:13）。",
                        "Mirrors L1 Step 6: honestly admitting 'I cannot fix this alone' is not despair—it is the doorway out of hiding (Prov 28:13).",
                        "Tiếp nối bước 6 của L1: thành thật nhận mình không thể tự cứu là bước ngoặt rời bỏ sự che giấu (Châm 28:13).",
                        "Selaras langkah 6 L1: jujur mengakui kita tidak mampu menyelamatkan diri sendiri adalah titik balik berhenti bersembunyi (Ams 28:13).",
                    ),
                    "verse_key": "20:28:13",
                },
                {
                    "angle": 180,
                    "tone": "dawn",
                    "label": q("180° 轉身面向光・蒙恩歸回", "180° Turn Toward the Light", "180° Quay Về Ánh Sáng", "180° Berbalik ke Terang"),
                    "headline": q(
                        "真悔改（Metanoia）：心意更新、轉身迎向天父的恩典",
                        "True Repentance (Metanoia): Turning Home to Refreshing Grace",
                        "Ăn Năn Thật (Metanoia): Quay Về Đón Nhận Sự Tươi Mới",
                        "Pertobatan Sejati (Metanoia): Berbalik Menyambut Kelegaan Anugerah",
                    ),
                    "desc": q(
                        "「所以，你們當悔改歸正，使你們的罪得以塗抹，這樣，那安舒的日子就必從主面前來到。」（徒 3:19–20）下一課 L3 就看見耶穌如何為我們架起十架之橋！",
                        "Turn back to God so times of refreshing may come from the Lord (Acts 3:19-20). Next in L3, see how Jesus builds the Cross bridge!",
                        "Hãy ăn năn và trở lại để những kỳ tươi mới từ Chúa đến (Công 3:19-20). Bài L3 sẽ cho thấy Chúa Giê-xu bắc cầu Thập tự!",
                        "Bertobatlah dan sadarlah supaya masa kelegaan datang dari hadirat Tuhan (Kis 3:19-20). L3 akan menunjukkan jembatan Salib Kristus!",
                    ),
                    "verse_key": "44:3:19-20",
                },
            ],
            "repent_five_steps": [
                {
                    "step": 1,
                    "name": q("1. 知罪", "1. Conviction", "1. Nhận Biết Tội", "1. Sadar Dosa"),
                    "verse": "約 16:8 / Jn 16:8",
                    "desc": q(
                        "聖靈溫柔光照，讓我們看清自己偏離了神的方向，而不是靠別人羞辱定罪。",
                        "The Holy Spirit gently brings clarity about where we drifted, without toxic shaming.",
                        "Đức Thánh Linh dịu dàng soi sáng để ta thấy mình đã đi lệch, không bằng sự sỉ nhục.",
                        "Roh Kudus menerangi dengan lembut di mana kita menyimpang, bukan dengan mempermalukan.",
                    ),
                },
                {
                    "step": 2,
                    "name": q("2. 悔罪", "2. Godly Sorrow", "2. Đau Buồn Thật Lòng", "2. Penyesalan Tulus"),
                    "verse": "徒 8:22 / Acts 8:22",
                    "desc": q(
                        "心裡真實為傷害了神與人感到痛惜，不是只怕被抓到，而是渴望生命不再一樣。",
                        "Honest sorrow over hurting God and others—wanting a new heart, not merely fearing punishment.",
                        "Thật lòng buồn vì làm tổn thương Chúa và người khác, khao khát đời sống đổi mới.",
                        "Sedih dengan jujur karena melukai Allah dan sesama, rindu hati diperbarui.",
                    ),
                },
                {
                    "step": 3,
                    "name": q("3. 認罪", "3. Confession", "3. Xưng Nhận Tội", "3. Pengakuan"),
                    "verse": "箴 28:13 / Prov 28:13",
                    "desc": q(
                        "停止遮掩與推託，安靜向神說實話，領受祂信實赦免與憐恤的應許。",
                        "Stop hiding or making excuses; speak truthfully to God and receive His promised mercy.",
                        "Ngừng che giấu hay đổ lỗi; thành thật thưa với Đức Chúa Trời và nhận lời hứa thương xót.",
                        "Berhenti menyembunyikan atau berdalih; jujur kepada Allah dan menerima belas kasihan-Nya.",
                    ),
                },
                {
                    "step": 4,
                    "name": q("4. 賠罪／修復", "4. Wise Restitution", "4. Bồi Hoàn Khôn Ngoan", "4. Pemulihan Bijak"),
                    "verse": "路 19:8–9 / Luke 19:8-9",
                    "desc": q(
                        "在安全且可行的範圍內盡力修復虧欠（像撒該蒙恩後償還）；凡涉家暴或傷害，安全優先，絕不強迫面對加害者。",
                        "Repair harm where safe and wise (like Zacchaeus after receiving grace); in abuse or danger, safety always comes first.",
                        "Bồi hoàn trong khả năng an toàn (như Xa-chê sau khi nhận ân điển); khi có bạo hành, sự an toàn luôn đặt trên hết.",
                        "Memulihkan kerugian secara aman dan bijak (seperti Zakheus sesudah menerima anugerah); dalam kekerasan, keselamatan selalu utama.",
                    ),
                },
                {
                    "step": 5,
                    "name": q("5. 恨罪／離棄", "5. Turning Away", "5. Lìa Bỏ Điều Ác", "5. Meninggalkan Dosa"),
                    "verse": "詩 97:10 / Ps 97:10",
                    "desc": q(
                        "因為愛主、珍惜新關係，學習遠離破壞生命的習慣，在教會群體陪伴下持守新方向。",
                        "Out of love for the Lord, learn to step away from destructive habits with supportive community.",
                        "Vì yêu mến Chúa, học cách rời xa thói quen hủy hoại cùng sự nâng đỡ của hội thánh.",
                        "Karena mengasihi Tuhan, belajar menjauhi kebiasaan yang merusak bersama dukungan persekutuan.",
                    ),
                },
            ],
            "grace_order_note": q(
                "💡 恩典次序提醒：悔改五步是生命更新的「方向」，絕不是「要先過完五關才配得赦免」。撒該先被耶穌接納（路 19:5），才甘心償還；赦免的根據永遠是基督的恩典。",
                "💡 Order of Grace: These five steps are a healthy direction, NEVER a checklist to earn forgiveness. Jesus welcomed Zacchaeus first (Luke 19:5); grace always comes first.",
                "💡 Thứ tự Ân điển: Năm bước này là hướng đi lành mạnh, KHÔNG phải điều kiện để đổi lấy tha thứ. Chúa tiếp nhận Xa-chê trước (Lu-ca 19:5); ân điển luôn đi trước.",
                "💡 Urutan Anugerah: Lima langkah ini adalah arah pertumbuhan, BUKAN syarat untuk membeli pengampunan. Yesus menerima Zakheus lebih dahulu (Luk 19:5); anugerah selalu mendahului.",
            ),
            "sin_two_sides": {
                "commission_title": q(
                    "不該作的，卻去作（主動越界）",
                    "Sins of Commission (Crossing the Line)",
                    "Điều không nên làm lại làm",
                    "Melakukan yang Seharusnya Tidak Dilakukan",
                ),
                "commission_items": {
                    "zh-Hant": ["說謊欺瞞、背後毀謗", "失控傷人、記恨報復", "貪心自私、以自我為中心"],
                    "en": ["Lying, deceit, or gossiping behind backs", "Lashing out in anger or holding grudges", "Greed and self-centered pride"],
                    "vi": ["Nói dối, gian lận hoặc nói xấu sau lưng", "Nóng giận làm tổn thương, ôm lòng thù hận", "Tham lam và kiêu ngạo ích kỷ"],
                    "id": ["Berbohong, menipu, atau bergosip", "Melukai dengan amarah atau menyimpan dendam", "Keserakahan dan kesombongan egois"],
                },
                "omission_title": q(
                    "該作的，卻不去作（冷漠逃避）",
                    "Sins of Omission (Leaving Good Undone)",
                    "Điều nên làm lại bỏ qua",
                    "Melalaikan yang Seharusnya Dilakukan",
                ),
                "omission_items": {
                    "zh-Hant": ["明知當感恩卻把神與家人視為理所當然", "看見需要卻冷漠旁觀、不願伸手", "逃避責任、不願真誠道歉與和好"],
                    "en": ["Taking God and family for granted without gratitude", "Ignoring a neighbor's need in indifference", "Avoiding responsibility or refusing honest apology"],
                    "vi": ["Vô ơn, xem nhẹ tình yêu của Chúa và gia đình", "Thờ ơ trước nỗi khổ của người lân cận", "Trốn tránh trách nhiệm và ngại nói lời xin lỗi"],
                    "id": ["Tidak bersyukur dan menganggap remeh Allah serta keluarga", "Acuh tak acuh saat melihat sesama membutuhkan", "Menghindari tanggung jawab dan enggan meminta maaf"],
                },
            },
            "gestures": [
                {
                    "step": 1,
                    "title": q("1. 同在複習", "1. Original Fellowship", "1. Tương Giao Ban Đầu", "1. Persekutuan Mula-mula"),
                    "cue": q("雙手在上部並立相接", "Both hands joined above", "Hai tay nối nhau phía trên", "Kedua tangan bertemu di atas"),
                    "desc": q("回顧 L1：神創造人原本同在同行，沒有隔閡。", "Recall L1: God created humanity for warm fellowship.", "Nhớ lại L1: Chúa dựng nên con người để đồng hành cùng Ngài.", "Ingat L1: Allah menciptakan manusia untuk bersekutu dengan-Nya."),
                    "verse_ref": "創 1:27 / Gen 1:27",
                },
                {
                    "step": 2,
                    "title": q("2. 罪書下沉", "2. Sin Book Sinking", "2. Sách Tội Hạ Xuống", "2. Buku Dosa Menurun"),
                    "cue": q("右手托書慢慢下沉", "Right hand lowers with book", "Tay phải ôm sách hạ xuống", "Tangan kanan membawa buku turun"),
                    "desc": q("我們偏行己路，罪成為隔在人神之間的攔阻。", "Going our own way separates us from God.", "Tự đi lối riêng tạo nên ngăn cách với Chúa.", "Berjalan menurut cara sendiri memisahkan kita dari Allah."),
                    "verse_ref": "羅 3:23 / Rom 3:23",
                },
                {
                    "step": 3,
                    "title": q("3. 看清隔絕", "3. Seeing the Separation", "3. Thấy Sự Ngăn Cách", "3. Melihat Keterpisahan"),
                    "cue": q("雙手一上一下拉開距離", "Hands separated high and low", "Hai tay tách xa trên dưới", "Tangan terpisah atas dan bawah"),
                    "desc": q("溫和呈現關係斷裂（不恐嚇），明白為何心常失落。", "Gently show broken distance—never with fear tactics.", "Trình bày nhẹ nhàng sự xa cách—không dùng lời hù dọa.", "Tunjukkan jarak relasi secara lembut—tanpa menakut-nakuti."),
                    "verse_ref": "賽 59:2 / Isa 59:2",
                },
                {
                    "step": 4,
                    "title": q("4. 自救撞壁", "4. Self-Effort Falls Short", "4. Tự Cứu Không Tới", "4. Usaha Sendiri Gagal"),
                    "cue": q("右手向上試探三次仍落下", "Right hand reaches up 3 times and drops", "Tay phải cố vươn lên ba lần vẫn rơi", "Tangan kanan mencoba naik 3 kali lalu turun"),
                    "desc": q("靠功德、面子或硬撐，無法自己修補與聖潔神的鴻溝。", "Good deeds or trying harder cannot bridge the gap alone.", "Công đức hay tự gắng sức không thể tự nối lại nhịp cầu.", "Usaha atau amal sendiri tidak cukup menutup jurang dosa."),
                    "verse_ref": "弗 2:8-9 / Eph 2:8-9",
                },
                {
                    "step": 5,
                    "title": q("5. 停步認罪", "5. Pause & Confess", "5. Dừng Lại & Xưng Tội", "5. Berhenti & Mengaku"),
                    "cue": q("停下腳步、一手輕按心口", "Stop walking, hand gently on heart", "Dừng bước, đặt tay nhẹ lên ngực", "Berhenti melangkah, tangan di dada"),
                    "desc": q("不再遮掩辯解，誠實向神承認需要祂的憐憫。", "Stop hiding; honestly tell God we need His mercy.", "Ngừng che giấu; thành thật thưa cùng Chúa rằng ta cần Ngài.", "Berhenti menyembunyikan; jujur mengaku kita butuh kemurahan-Nya."),
                    "verse_ref": "箴 28:13 / Prov 28:13",
                },
                {
                    "step": 6,
                    "title": q("6. 180° 轉向神", "6. 180° Turn to God", "6. Quay 180° Về Chúa", "6. Berbalik 180°"),
                    "cue": q("放下罪書，身體轉回面向光", "Set book down, turn 180° forward", "Đặt sách xuống, quay hẳn về phía trước", "Letakkan buku, berbalik 180° ke depan"),
                    "desc": q("這就是悔改（metanoia）：面向神，預備在 L3 遇見十字架！", "This is repentance (metanoia)—facing God, ready for the Cross in L3!", "Đây là ăn năn thật—hướng về Chúa, sẵn sàng gặp Thập tự ở L3!", "Inilah pertobatan—menghadap Allah, siap menyambut Salib di L3!"),
                    "verse_ref": "徒 3:19-20 / Acts 3:19-20",
                },
            ],
            "child": {
                "parent_tip": q(
                    "👨‍👩‍👧 家長／老師陪玩提示：一起玩「轉向」與「配對」即可，不必一次做完；孩子答錯時先擁抱再重試。",
                    "👨‍👩‍👧 Parent/Teacher tip: Play turnaround + matching together; no need to finish all. Hug first when wrong, then retry.",
                    "👨‍👩‍👧 Gợi ý phụ huynh/giáo viên: Chơi quay người và ghép đôi cùng con; không cần làm hết. Ôm trước rồi thử lại.",
                    "👨‍👩‍👧 Tips orang tua/guru: Main berbalik + mencocokkan bersama; tidak harus selesai semua. Peluk dulu, lalu coba lagi.",
                ),
                "goals": {
                    "story": q("🎯 教導目標：明白走偏了仍可回家找天父。", "🎯 Goal: Even when we drift, we can turn home to Father God.", "🎯 Mục tiêu: Đi lệch vẫn có thể về nhà với Cha.", "🎯 Tujuan: Meski menyimpang, bisa pulang kepada Bapa."),
                    "climb": q("🎯 教導目標：分辨恐嚇與溫柔召喚。", "🎯 Goal: Tell scare tactics from the Shepherd's gentle call.", "🎯 Mục tiêu: Phân biệt lời hù dọa và tiếng gọi dịu dàng.", "🎯 Tujuan: Membedakan ancaman dari panggilan lembut."),
                    "match": q("🎯 教導目標：把「罪／悔改」對到正確畫面。", "🎯 Goal: Match sin/repentance pictures correctly.", "🎯 Mục tiêu: Ghép đúng hình ảnh tội lỗi / ăn năn.", "🎯 Tujuan: Mencocokkan gambar dosa/pertobatan."),
                },
                "story_frames": [
                    q(
                        "1. 小羊原本跟著牧羊人走在亮亮的大路上，卻被路邊蝴蝶吸引，一步步走偏了方向。",
                        "1. A little sheep walked on a bright road with the Shepherd, then chased a butterfly and wandered off.",
                        "1. Chú chiên nhỏ đi trên con đường sáng cùng Người Chăn, nhưng mải đuổi theo bướm nên rẽ lạc hướng.",
                        "1. Seekor domba kecil berjalan di jalan terang bersama Gembala, lalu mengejar kupu-kupu hingga tersesat.",
                    ),
                    q(
                        "2. 越走樹影越暗，小羊發現離家越來越遠，自己亂跳也找不到回去的路，心裡好緊張。",
                        "2. The trees grew shadowy and far from home; jumping around alone could not find the path back.",
                        "2. Bóng cây càng tối, chú chiên thấy xa nhà quá, tự nhảy tìm đường cũng không ra nên rất lo lắng.",
                        "2. Pohon makin gelap dan jauh dari rumah; melompat sendiri tidak bisa menemukan jalan pulang.",
                    ),
                    q(
                        "3. 牧羊人沒有生氣大罵「你好笨」，而是溫柔叫小羊的名字，陪牠一起 180° 轉過身來！",
                        "3. The Shepherd did not scold the sheep; He called its name gently and helped it turn 180 degrees around!",
                        "3. Người Chăn không hề mắng mỏ mà dịu dàng gọi tên chú chiên và cùng chú quay 180 độ trở lại!",
                        "3. Gembala tidak memarahi domba itu; Ia memanggil namanya dengan lembut dan menolongnya berbalik 180 derajat!",
                    ),
                    q(
                        "4. 走偏了沒關係，轉身回頭找天父！天父張開雙手歡喜帶小羊回家（路 15:4–7）。",
                        "4. Even if we wander, we can turn back to Father God—He joyfully welcomes us home (Luke 15:4-7)!",
                        "4. Đi lệch cũng đừng sợ—hãy quay về tìm Cha Thiên Thượng, Ngài vui mừng đón ta về nhà (Lu-ca 15:4-7)!",
                        "4. Walau sempat menyimpang, berbaliklah kepada Bapa di surga—Ia menyambut kita pulang dengan sukacita (Luk 15:4-7)!",
                    ),
                ],
                "activities": [
                    q(
                        "🔄 180° 大轉身遊戲：先面向側邊假裝走偏，聽到組長喊「轉向！」就一起笑著轉回前方，喊出「走偏沒關係，轉身找天父！」",
                        "🔄 180° Turnaround Game: Face sideways pretending to drift; when the leader calls 'Turn!', spin happily forward and cheer!",
                        "🔄 Trò chơi Quay 180°: Đứng quay sang bên giả vờ đi lạc; khi nghe 'Quay về!' cả nhóm vui vẻ quay mặt về trước!",
                        "🔄 Permainan Balik 180°: Berdiri menyamping seolah tersesat; saat pemimpin berseru 'Berbalik!', putar badan ke depan dengan gembira!",
                    ),
                    q(
                        "📕 放下罪書接 L1：右手捧一本書慢慢蹲下、跳三次跳不上去；說「天父對不起」，輕輕把書放下站起來面向前方。",
                        "📕 Put Down the Sin Book: Hold a book low, try hopping 3 times; then say 'Sorry, Father God', set it down, and face forward.",
                        "📕 Đặt sách xuống: Ôm sách ngồi thấp, thử nhảy 3 lần không lên nổi; nói lời xin lỗi rồi đặt sách xuống hướng về trước.",
                        "📕 Letakkan Buku Dosa: Pegang buku di bawah, coba melompat 3 kali; lalu katakan 'Maaf Bapa', letakkan buku dan hadap ke depan.",
                    ),
                    q(
                        "🎯 紙球射靶心：在紙上畫大靶心輪流丟紙球。沒丟中別難過——罪就像沒射中，天父願意牽我們的手重新瞄準！",
                        "🎯 Paper-Ball Target: Toss paper balls at a drawn target. Missing is okay—sin is missing the mark, and God helps us aim again!",
                        "🎯 Ném bóng giấy vào tâm: Ném trật cũng đừng buồn—tội lỗi như bắn trật đích và Cha luôn giúp ta ngắm lại!",
                        "🎯 Lempar Bola Kertas ke Target: Tidak kena tak apa—dosa seperti meleset, dan Bapa menolong kita membidik lagi!",
                    ),
                ],
                "action": q(
                    "今天如果不小心跟家人或同學吵架，勇敢說一句「對不起，我們重來」，再向天父說：「天父，謝謝你愛我，幫我走對的路。」",
                    "If you argue with family or a friend today, bravely say 'I'm sorry, let's try again,' and pray: 'Father God, thank You for loving me.'",
                    "Hôm nay nếu lỡ cãi nhau với người thân hay bạn bè, hãy dũng cảm nói 'Xin lỗi nhé' và thưa: 'Cha ơi, cảm ơn Cha yêu con.'",
                    "Jika hari ini bertengkar dengan keluarga atau teman, beranilah berkata 'Maaf ya', lalu berdoa: 'Bapa, terima kasih Engkau mengasihiku.'",
                ),
                "reassurance": q(
                    "💛 安心叮嚀：犯錯不代表你是壞小孩，天父永遠愛你；心裡有困惑都可以安心告訴爸媽或老師。",
                    "💛 Gentle Note: Making a mistake never makes you a 'bad kid.' Father God loves you and you can always talk to parents or teachers.",
                    "💛 Lời nhắn ấm áp: Mắc lỗi không khiến con thành đứa trẻ xấu. Cha Thiên Thượng luôn yêu con!",
                    "💛 Pesan Hangat: Berbuat salah tidak menjadikanmu anak nakal. Bapa di surga selalu mengasihimu!",
                ),
                "climb_qs": [
                    {"q": q("1. 小羊走偏了方向，牧羊人會很兇地罵牠永遠不理牠嗎？", "1. When the sheep wandered off, did the Shepherd yell and abandon it?", "1. Khi chú chiên đi lạc, Người Chăn có mắng và bỏ mặc nó không?", "1. Saat domba tersesat, apakah Gembala memarahi dan meninggalkannya?"), "ans": False},
                    {"q": q("2. 「罪」就像丟紙球沒丟中靶心，也像小手和天父分開了嗎？", "2. Is sin like missing the target and drifting apart from Father God?", "2. Tội lỗi có giống như ném trật mục tiêu và xa rời Cha Thiên Thượng không?", "2. Apakah dosa seperti meleset dari sasaran dan menjauh dari Bapa?"), "ans": True},
                    {"q": q("3. 光靠自己多跳幾下，就能自己跳過鴻溝嗎？", "3. Can we jump across the whole canyon all by ourselves?", "3. Chỉ tự nhảy thêm vài cái có vượt qua được hố sâu không?", "3. Bisakah kita melompati jurang yang lebar dengan kekuatan sendiri?"), "ans": False},
                    {"q": q("4. 「悔改」就像 180° 大轉身，勇敢回頭找天父嗎？", "4. Is repentance like making a 180-degree turn back to Father God?", "4. Ăn năn có giống như quay 180 độ dũng cảm trở về với Cha không?", "4. Apakah pertobatan seperti berbalik 180 derajat pulang kepada Bapa?"), "ans": True},
                ],
                "match_pairs": [
                    {"id": "a", "left": q("🐑 走偏的小羊", "🐑 Wandering Sheep", "🐑 Chú chiên lạc", "🐑 Domba tersesat"), "right": q("偏離原本有光的路", "Drifted from the bright path", "Đi lệch khỏi con đường sáng", "Menyimpang dari jalan terang")},
                    {"id": "b", "left": q("🎯 沒射中靶心", "🎯 Missing the Mark", "🎯 Bắn trật mục tiêu", "🎯 Meleset sasaran"), "right": q("聖經形容「罪」的畫面", "Bible picture of sin", "Hình ảnh Kinh Thánh về tội", "Gambaran Alkitab tentang dosa")},
                    {"id": "c", "left": q("🔄 180° 大轉身", "🔄 180° Turnaround", "🔄 Quay 180 độ", "🔄 Berbalik 180°"), "right": q("悔改＝轉向天父", "Repentance = turning to God", "Ăn năn = hướng về Cha", "Bertobat = menghadap Bapa")},
                    {"id": "d", "left": q("💛 牧羊人呼喚", "💛 Shepherd's Call", "💛 Tiếng gọi Người Chăn", "💛 Panggilan Gembala"), "right": q("溫柔帶我們回家", "Gently brings us home", "Dịu dàng đón ta về nhà", "Menyambut kita pulang")},
                ],
            },
            "advance": {
                "context": q(
                    "羅馬書 3:23 的「罪」與以賽亞書 59:2 的「隔絕」，揭示罪不只是個人違規清單，而是人離開生命源頭後的關係斷裂；而使徒行傳 3:19 的「悔改歸正」（metanoia + epistrepho）將內在心意更新與外在方向歸回結合成一體，並在路加福音 15 章（迷羊／失錢／浪子）中以天父主動尋回的恩典作根基。",
                    "Romans 3:23 and Isaiah 59:2 reveal sin as relational estrangement from the Source of life, not merely broken rules. Acts 3:19 pairs metanoia (renewed mind) with turning back—grounded in the Father's seeking grace of Luke 15.",
                    "Rô-ma 3:23 và Ê-sai 59:2 cho thấy tội lỗi là sự đứt gãy tương giao với Nguồn Sự Sống. Công vụ 3:19 kết hợp metanoia (đổi tâm trí) với hành động quay về trên nền tảng ân điển tìm kiếm của Cha trong Lu-ca 15.",
                    "Roma 3:23 dan Yesaya 59:2 menyingkapkan dosa sebagai keterasingan relasi dari Sumber Hidup. Kisah Para Rasul 3:19 memadukan metanoia (pembaruan pikiran) dan berbalik, berakar pada anugerah Bapa yang mencari di Lukas 15.",
                ),
                "ext_guard": q(
                    "外部背景參考（需連線開啟；神學立場依所屬教會）",
                    "External background only (online required; theology follows your local church).",
                    "Tham khảo bên ngoài (cần mạng; lập trường theo hội thánh của bạn).",
                    "Referensi eksternal (perlu daring; teologi mengikuti gereja setempat).",
                ),
                "word_study": [
                    {
                        "term": "ἁμαρτία (hamartia)",
                        "gloss": q("射箭未中靶心（羅 3:23）", "Missing the mark (Rom 3:23)", "Bắn trật mục tiêu (Rô-ma 3:23)", "Meleset dari sasaran (Rm 3:23)"),
                        "note": q(
                            "指向生命方向與神聖關係的錯位，超越單純外在道德清單。",
                            "Points to misaligned direction and broken fellowship, deeper than a rule list.",
                            "Chỉ sự lệch hướng và rạn nứt mối tương giao, sâu xa hơn danh sách quy tắc.",
                            "Menunjuk arah hidup yang melenceng dan relasi yang retak, lebih dalam dari daftar aturan.",
                        ),
                        "links": [
                            {"href": "https://en.wikipedia.org/wiki/Hamartia", "title": q("Wikipedia · Hamartia", "Wikipedia · Hamartia", "Wikipedia · Hamartia", "Wikipedia · Hamartia")},
                            {"href": "https://www.blueletterbible.org/lexicon/g266/kjv/tr/0-1/", "title": q("Blue Letter Bible · G266", "Blue Letter Bible · G266", "Blue Letter Bible · G266", "Blue Letter Bible · G266")},
                        ],
                    },
                    {
                        "term": "μετάνοια (metanoia)",
                        "gloss": q("心意更新、轉念歸回（徒 3:19）", "Change of mind & direction (Acts 3:19)", "Đổi mới tâm trí & hướng đi (Công 3:19)", "Pembaruan pikiran & arah (Kis 3:19)"),
                        "note": q(
                            "不同於只停在情緒懊惱（metamelomai）；真悔改帶來觀念與腳步的真實轉向。",
                            "Distinct from mere regret; true repentance reorients both convictions and footsteps.",
                            "Khác với chỉ hối tiếc cảm xúc; ăn năn thật đem lại sự xoay chuyển cả nhận thức lẫn bước đi.",
                            "Berbeda dari sekadar sesal emosional; pertobatan sejati mengubah cara pandang dan langkah hidup.",
                        ),
                        "links": [
                            {"href": "https://en.wikipedia.org/wiki/Metanoia_(theology)", "title": q("Wikipedia · Metanoia", "Wikipedia · Metanoia", "Wikipedia · Metanoia", "Wikipedia · Metanoia")},
                            {"href": "https://biblehub.com/greek/3341.htm", "title": q("BibleHub · G3341", "BibleHub · G3341", "BibleHub · G3341", "BibleHub · G3341")},
                        ],
                    },
                    {
                        "term": "בָּדַל (badal · 希伯來文)",
                        "gloss": q("隔開、阻斷（賽 59:2）", "To divide / separate (Isa 59:2)", "Ngăn cách / phân rẽ (Ê-sai 59:2)", "Memisahkan / menyekat (Yes 59:2)"),
                        "note": q(
                            "形容路斷了、相交被隔絕；因此救恩不是道德補課，而是神親自修復關係。",
                            "Pictures a severed road of communion; salvation is God personally restoring relationship.",
                            "Diễn tả con đường tương giao bị cắt đứt; sự cứu rỗi là Đức Chúa Trời đích thân phục hồi mối quan hệ.",
                            "Menggambarkan jalan persekutuan yang terputus; keselamatan adalah Allah sendiri memulihkan relasi.",
                        ),
                        "links": [
                            {"href": "https://biblehub.com/hebrew/914.htm", "title": q("BibleHub · H914 badal", "BibleHub · H914 badal", "BibleHub · H914 badal", "BibleHub · H914 badal")},
                        ],
                    },
                ],
                "tensions": [
                    {
                        "title": q("張力一：罪的嚴重性 ↔ 十字架的恩典", "Tension 1: Weight of Sin <-> Grace of the Cross", "Căng thẳng 1: Sức nặng tội lỗi <-> Ân điển Thập tự", "Ketegangan 1: Beratnya Dosa <-> Anugerah Salib"),
                        "body": q(
                            "只講罪的虧欠易滑向律法控告與無止盡自責；只講接納卻淡化罪的隔絕則使恩典廉價化。唯在基督十架裡，公義與慈愛同時成全。",
                            "Emphasizing sin without the Cross breeds legalism and despair; ignoring sin cheapens grace. At the Cross, justice and mercy meet.",
                            "Chỉ nói tội mà quên Thập tự dễ rơi vào luật pháp và tuyệt vọng; xem nhẹ tội làm rẻ rúng ân điển. Nơi Thập tự, công bình và thương xót gặp nhau.",
                            "Menekankan dosa tanpa Salib melahirkan legalisme dan keputusasaan; meremehkan dosa membuat anugerah murahan. Di Salib, keadilan dan kasih bertemu.",
                        ),
                        "links": [
                            {"href": "https://en.wikipedia.org/wiki/Christian_views_on_sin", "title": q("Wikipedia · Christian views on sin", "Wikipedia · Christian views on sin", "Wikipedia · Christian views on sin", "Wikipedia · Christian views on sin")},
                        ],
                    },
                    {
                        "title": q("張力二：個人真實轉向 ↔ 群體安全同行", "Tension 2: Personal Turn <-> Safe Community", "Căng thẳng 2: Quay về cá nhân <-> Cộng đồng nâng đỡ", "Ketegangan 2: Berbalik Pribadi <-> Persekutuan Aman"),
                        "body": q(
                            "悔改必須出於個人真實良心，別人不能代勞；但門徒不是孤島，真實的轉向會把人帶進彼此守望與門訓的教會群體中。",
                            "Repentance is a personal decision no one can outsource, yet healthy renewal unfolds inside a safe, supportive church community.",
                            "Ăn năn là quyết định cá nhân không ai làm thay, nhưng sự đổi mới bền vững lớn lên trong hội thánh nâng đỡ lẫn nhau.",
                            "Pertobatan adalah keputusan pribadi yang tak bisa diwakilkan, namun pemulihan bertumbuh sehat di dalam persekutuan gereja yang aman.",
                        ),
                        "links": [
                            {"href": "https://en.wikipedia.org/wiki/Repentance_in_Christianity", "title": q("Wikipedia · Repentance in Christianity", "Wikipedia · Repentance in Christianity", "Wikipedia · Repentance in Christianity", "Wikipedia · Repentance in Christianity")},
                        ],
                    },
                ],
                "god_views": [
                    {"w": q("神像警察專門抓把柄", "God is a police officer looking to trap us", "Đức Chúa Trời như cảnh sát rình bắt lỗi", "Allah seperti polisi mencari kesalahan"), "t": q("神是主動尋找迷羊、張臂等回頭的慈愛天父（路 15）", "God is the Shepherd and Father who seeks and welcomes us home (Luke 15)", "Ngài là Người Chăn và Cha yêu thương tìm kiếm, đón ta về (Lu-ca 15)", "Allah adalah Gembala dan Bapa yang mencari serta menyambut kita pulang (Luk 15)")},
                    {"w": q("「罪」只是做壞事犯法才算", "Sin only means breaking civil law", "Tội chỉ là phạm pháp nặng", "Dosa hanya berarti melanggar hukum berat"), "t": q("罪是偏離神、關係斷裂，包含該作卻不作（羅 3:23）", "Sin is relational estrangement—both doing wrong and omitting good (Rom 3:23)", "Tội là đứt gãy tương giao—gồm cả việc thiện bỏ qua (Rô-ma 3:23)", "Dosa adalah keterpisahan relasi—baik berbuat salah maupun melalaikan kebaikan (Rm 3:23)")},
                    {"w": q("悔改＝一定要痛哭才算數", "Repentance requires dramatic tears", "Ăn năn phải khóc thật nhiều mới đạt", "Bertobat harus menangis hebat baru sah"), "t": q("重點不在淚水多寡，而在心意與方向真實轉向神（徒 3:19）", "What matters is genuine turning of heart and direction, not emotional volume (Acts 3:19)", "Trọng tâm là sự quay chuyển thật của tâm trí và hướng đi (Công 3:19)", "Intinya adalah perubahan hati dan arah yang tulus kepada Allah (Kis 3:19)")},
                    {"w": q("悔改就是一直罵自己很爛", "Repentance means hating myself endlessly", "Ăn năn là liên tục tự chửi rủa bản thân", "Bertobat berarti terus membenci diri"), "t": q("羞恥定罪推人逃跑；聖靈光照帶人回到愛裡更新", "Toxic shame drives people into hiding; the Spirit's light draws us into renewal", "Mặc cảm đẩy ta trốn chạy; ánh sáng Thánh Linh kéo ta vào sự đổi mới", "Rasa malu mendorong kita bersembunyi; terang Roh menarik kita pada pembaruan")},
                    {"w": q("等我改好了才配去見神", "I must fix myself before coming to God", "Tôi phải sửa mình tốt rồi mới dám đến", "Saya harus memperbaiki diri dulu sebelum datang"), "t": q("撒該是先被耶穌接納，才得著力量改變生命（路 19:5）", "Jesus welcomed Zacchaeus first; transformation flowed from His acceptance (Luke 19:5)", "Chúa tiếp nhận Xa-chê trước rồi sự biến đổi mới xảy ra (Lu-ca 19:5)", "Yesus menerima Zakheus lebih dahulu; perubahan mengalir dari penerimaan-Nya (Luk 19:5)")},
                    {"w": q("認罪就要當眾交代所有隱私", "Confession means exposing all private pain publicly", "Xưng tội nghĩa là kể hết đời tư trước đám đông", "Mengaku dosa berarti membuka aib di depan umum"), "t": q("向神誠實認罪即可，深層傷痛由安全一對一牧養陪伴", "Confess honestly to God; deep personal wounds belong in safe one-on-one pastoral care", "Thành thật xưng tội với Chúa; nỗi đau sâu kín cần mục sư đồng hành riêng an toàn", "Jujurlah mengaku kepada Allah; luka mendalam didampingi secara pastoral pribadi yang aman")},
                    {"w": q("賠罪＝受害者也要去見加害者", "Restitution forces victims to face abusers", "Bồi hoàn bắt nạn nhân gặp lại kẻ bạo hành", "Pemulihan memaksa korban menemui pelaku"), "t": q("絕對不是！涉及家暴與權勢傷害時，安全與保護永遠優先", "Never! Where abuse or danger exists, safety and protection always come first", "Tuyệt đối không! Khi có bạo hành hay nguy hiểm, sự an toàn luôn ưu tiên tuyệt đối", "Sama sekali tidak! Dalam kekerasan atau bahaya, keamanan dan perlindungan selalu utama")},
                    {"w": q("又跌倒一次就代表沒救了", "Stumbling once again means I am hopeless", "Vấp ngã lần nữa nghĩa là hết cứu", "Jatuh sekali lagi berarti tak ada harapan"), "t": q("悔改是一次轉向也是每天的轉向，神的憐恤不枯竭（箴 28:13）", "Repentance is both a start and a daily turn; God's mercy never runs dry (Prov 28:13)", "Ăn năn là bước khởi đầu và hành trình mỗi ngày; lòng thương xót Chúa không bao giờ cạn (Châm 28:13)", "Pertobatan adalah awal sekaligus langkah harian; belas kasihan Allah tak pernah habis (Ams 28:13)")},
                ],
                "reflection_qs": [
                    q(
                        "對照路加福音 15 章的迷羊、失錢與浪子，你最容易在哪一種「走迷」裡看見自己？",
                        "Looking at the lost sheep, coin, and son in Luke 15, which picture resonates most with your own story?",
                        "Đối chiếu chiên lạc, đồng bạc mất và người con hoang đàng (Lu-ca 15), hình ảnh nào gần với bạn nhất?",
                        "Melihat domba, dirham, dan anak yang hilang di Lukas 15, gambaran mana yang paling dekat dengan pengalamanmu?",
                    ),
                    q(
                        "在你的經驗裡，「困在內疚自責」與「被恩典光照而轉向」有什麼真實差別？",
                        "In your own experience, how does being trapped in guilt feel different from turning toward grace?",
                        "Trong trải nghiệm của bạn, 'mắc kẹt trong tự trách' khác 'quay về với ân điển' ra sao?",
                        "Dalam pengalamanmu, apa perbedaan nyata antara terjebak rasa bersalah dan berbalik kepada anugerah?",
                    ),
                    q(
                        "為什麼真實的轉向需要安全群體的陪伴，而不能只靠一個人關起門來硬撐？",
                        "Why does lasting turnaround need safe fellowship rather than struggling alone behind closed doors?",
                        "Vì sao sự xoay chuyển bền vững cần cộng đồng an toàn thay vì tự chịu đựng một mình?",
                        "Mengapa pertobatan yang bertumbuh membutuhkan persekutuan yang aman daripada berjuang sendirian?",
                    ),
                ],
                "c_radiant_links": [
                    {
                        "href": "../radiant/t4_index.html#R-T1-SIN",
                        "title": q("C 層專題：罪論與悔改進深索引（R-T1-SIN）", "C-Layer Topic: Sin & Repentance Index (R-T1-SIN)", "Chuyên đề tầng C: Tội lỗi & Ăn năn (R-T1-SIN)", "Topik Lapisan C: Indeks Dosa & Pertobatan (R-T1-SIN)"),
                    },
                    {
                        "href": "../radiant/t4_index.html#R-T1-CORE",
                        "title": q("C 層總覽：約 3:16 核心真理資源（R-T1-CORE）", "C-Layer Overview: John 3:16 Core Resources (R-T1-CORE)", "Tổng quan tầng C: Tài nguyên Giăng 3:16 (R-T1-CORE)", "Ringkasan Lapisan C: Sumber Inti Yoh 3:16 (R-T1-CORE)"),
                    },
                ],
            },
            "appendix": {
                "child_facilitation": q(
                    "🧒 兒童遊戲帶領心法：先示範一次再一起玩；答錯先肯定勇氣再重試；「再玩一次」按鈕可重置配對與集星節奏；時間不夠只做轉向＋配對兩關。",
                    "🧒 Kids facilitation: Demo once, then play together; affirm courage before retry; use Replay to reset matching/stars; if short on time, only do turnaround + matching.",
                    "🧒 Dẫn dắt thiếu nhi: Làm mẫu một lần rồi chơi cùng; khích lệ trước khi thử lại; nút Chơi lại để reset; thiếu thời gian chỉ làm quay người + ghép đôi.",
                    "🧒 Fasilitasi anak: Demo sekali lalu main bersama; apresiasi dulu baru coba lagi; tombol Main Lagi mereset; jika waktu sempit, hanya berbalik + mencocokkan.",
                ),
                "schedule": [
                    q("00–05' 暖身與動作破冰：看「180° 轉向光」畫面，用輕鬆語氣開場。", "00-05' Warm-up: Show the 180-degree turnaround visual lightly.", "00-05' Khởi động: Xem hình quay 180 độ với không khí nhẹ nhàng.", "00-05' Pemanasan: Lihat gambar berbalik 180° dengan suasana hangat."),
                    q("05–15' 共讀核心與滑桿互動：操作 0°→90°→180° 滑桿，對照羅 3:23 與徒 3:19–20。", "05-15' Core & Slider: Walk through 0°->90°->180° with Rom 3:23 & Acts 3:19-20.", "05-15' Trọng tâm & Thanh trượt: Thực hành 0°->90°->180° cùng Rô-ma 3:23 & Công 3:19-20.", "05-15' Inti & Slider: Jelajahi 0°->90°->180° bersama Rm 3:23 & Kis 3:19-20."),
                    q("15–28' 白板兩欄與悔改五步：只談生活類別不挖隱私，強調撒該先蒙接納的恩典次序。", "15-28' Two-Column Sin & 5 Steps: Discuss categories only (no privacy probing); stress Zacchaeus's grace order.", "15-28' Hai mặt tội lỗi & 5 bước: Thảo luận tổng quát (không hỏi đời tư); nhấn mạnh ân điển trước.", "15-28' Dua Sisi Dosa & 5 Langkah: Bahas kategori umum (tanpa mengorek privasi); tekankan urutan anugerah."),
                    q("28–38' 主日敬拜對照與一句禱告：連結認罪與赦罪確據（依所屬教會程序），溫柔收束。", "28-38' Worship Bridge & Prayer: Connect to Sunday confession/pardon (per church liturgy) and close gently.", "28-38' Thờ phượng & Cầu nguyện: Kết nối phần xưng tội Chúa Nhật và kết thúc ấm áp.", "28-38' Ibadah Minggu & Doa: Hubungkan dengan pengakuan dosa Minggu dan tutup dengan hangat."),
                ],
                "worship_guide": q(
                    "⛪ 主日敬拜對照（認罪禱告與赦罪確據）：請學員留意下次主日安靜認罪的時刻；各教會傳統（私下認罪／會眾同誦／牧者宣赦）不同，一律尊重並標明「依所屬教會立場與程序」，課堂不要求公開講出個人罪行。",
                    "⛪ Sunday Worship Guide (Confession & Assurance): Invite learners to notice quiet confession time next Sunday. Respect church traditions (personal, corporate, pastoral assurance) per your local church's liturgy; never ask for public confession of private sins in class.",
                    "⛪ Hướng dẫn Thờ phượng: Mời học viên để ý phút xưng tội yên lặng ngày Chúa Nhật; tôn trọng nghi thức từng hội thánh, không yêu cầu xưng tội riêng tư công khai trong lớp.",
                    "⛪ Panduan Ibadah Minggu: Ajak peserta memperhatikan saat pengakuan dosa hari Minggu; hormati liturgi masing-masing gereja dan jangan meminta pengakuan dosa pribadi di depan kelas.",
                ),
                "props": q(
                    "道具清單：1 本輕書（當「罪書」接續 L1 第 5–6 步）、白板或紙張畫「罪的兩面」兩欄、5 張悔改五步小卡、兒童班可加紙球與手繪靶心。",
                    "Props: 1 light book ('sin book' linking L1 Steps 5-6), whiteboard for two-column sin list, 5 small cards for the five steps, plus paper balls & drawn target for kids.",
                    "Đạo cụ: 1 quyển sách nhẹ (nối bước 5-6 L1), bảng trắng chia 2 cột, 5 thẻ bước ăn năn, thêm bóng giấy và bia vẽ cho lớp thiếu nhi.",
                    "Alat peraga: 1 buku ringan (menyambung langkah 5-6 L1), papan tulis 2 kolom, 5 kartu langkah pertobatan, plus bola kertas dan target untuk anak.",
                ),
                "sticking_points": [
                    {
                        "q": q("卡點 A：「一聽到『罪』就覺得自己很糟糕、配不上。」", "Sticking Point A: 'Hearing sin makes me feel terrible and unworthy.'", "Điểm nghẽn A: 'Nghe chữ tội tôi thấy mình thật tồi tệ.'", "Kendala A: 'Mendengar kata dosa membuat saya merasa tidak layak.'"),
                        "a": q("降壓話術：「今天看罪不是拿放大鏡算舊帳，而是看我們有沒有走偏。天父不是在找碴，而是張開雙臂等我們轉身回家。」", "Gentle response: 'We are not scorekeeping old mistakes—we are noticing where we drifted so we can turn toward a Father waiting with open arms.'", "Lời dịu áp: 'Hôm nay không phải soi lỗi cũ, mà là nhận ra lối lệch để quay về vòng tay rộng mở của Cha.'", "Respons lembut: 'Kita tidak sedang menghitung kesalahan lama, melainkan melihat arah yang melenceng agar pulang ke pelukan Bapa.'"),
                    },
                    {
                        "q": q("卡點 B：「我沒哭得很慘，這樣算有悔改嗎？」", "Sticking Point B: 'I didn't cry hard—does my repentance count?'", "Điểm nghẽn B: 'Tôi không khóc lớn, vậy có tính là ăn năn không?'", "Kendala B: 'Saya tidak menangis keras, apakah pertobatan saya sah?'"),
                        "a": q("降壓話術：「悔改不是比誰哭得久，重點是心裡願不願意誠實向神轉身。一步一步轉過來，就非常珍貴。」", "Gentle response: 'Repentance is not measured by volume of tears, but by honestly turning your heart toward God step by step.'", "Lời dịu áp: 'Ăn năn không đo bằng nước mắt mà bằng tấm lòng thật sự quay hướng về Đức Chúa Trời từng bước một.'", "Respons lembut: 'Pertobatan tidak diukur dari banyaknya air mata, melainkan ketulusan hati berbalik kepada Allah selangkah demi selangkah.'"),
                    },
                    {
                        "q": q("卡點 C：「認罪完又犯一樣的小錯，是不是沒用了？」", "Sticking Point C: 'I stumbled again—was my confession useless?'", "Điểm nghẽn C: 'Xưng tội xong lại vấp nữa, có phải vô ích rồi không?'", "Kendala C: 'Saya jatuh lagi—apakah pengakuan saya sia-sia?'"),
                        "a": q("降壓話術：「悔改既是一次轉向，也是每天的轉向。跌倒了再回頭，神的恩典永不枯竭，我們一起找一個小小可行的下一步。」", "Gentle response: 'Repentance is both a turning point and a daily turn. God's grace never runs out—let's pick one small doable step together.'", "Lời dịu áp: 'Ăn năn vừa là bước ngoặt vừa là hành trình mỗi ngày. Ân điển Chúa không bao giờ cạn!'", "Respons lembut: 'Pertobatan adalah awal sekaligus langkah setiap hari. Anugerah Allah tak pernah habis—mari pilih satu langkah kecil bersama.'"),
                    },
                    {
                        "q": q("卡點 D：學員突然傾吐沉重創傷或成癮經歷", "Sticking Point D: A learner suddenly shares severe trauma or addiction", "Điểm nghẽn D: Học viên bất ngờ chia sẻ tổn thương sâu hoặc nghiện ngập", "Kendala D: Peserta tiba-tiba berbagi trauma berat atau kecanduan"),
                        "a": q("接住話術：「謝謝你這麼信任我們。你現在不用急著把細節都說完，也不用一個人扛著，我們先在主裡安靜接住你，課後陪你找牧者與專業資源一起走。」", "Care response: 'Thank you for trusting us. You do not have to share every detail right now or carry this alone—let's hold space gently and connect you with pastoral and professional support afterward.'", "Lời nâng đỡ: 'Cảm ơn bạn đã tin tưởng chia sẻ. Bạn không cần kể hết chi tiết ngay lúc này; chúng tôi sẽ đồng hành và kết nối mục sư cùng chuyên gia hỗ trợ sau buổi học.'", "Respons pendampingan: 'Terima kasih atas kepercayaanmu. Kamu tidak perlu membuka semua detail sekarang atau memikulnya sendiri; sesudah kelas kita akan menghubungi pendeta dan tenaga profesional.'"),
                    },
                ],
                "excuses": [
                    {"q": q("1. 我又沒犯什麼大惡，何必認罪？", "1. I haven't committed major crimes—why confess?", "1. Tôi đâu phạm trọng tội, sao phải xưng tội?", "1. Saya tidak melakukan kejahatan besar, mengapa mengaku dosa?"), "a": q("聖經說罪是與神關係隔絕（羅 3:23），不是只跟別人比誰犯錯比較重。", "Biblical sin is broken alignment with God (Rom 3:23), not merely comparing our score with others.", "Tội trong Kinh Thánh là sự ngăn cách với Chúa (Rô-ma 3:23), không chỉ so hơn thua đạo đức.", "Dosa dalam Alkitab adalah keterpisahan relasi dengan Allah (Rm 3:23), bukan membandingkan skor moral.")},
                    {"q": q("2. 講罪太負面，宗教不該只講正面能量嗎？", "2. Talking about sin sounds negative—why not stay purely positive?", "2. Nói về tội nghe tiêu cực quá?", "2. Membahas dosa terdengar negatif?"), "a": q("就像好醫生先說清病因才能對症開藥；看清隔絕是為了迎接醫治與真自由（徒 3:19–20）。", "Like a caring doctor naming an illness so real healing can begin—naming separation opens the door to refreshing grace.", "Như bác sĩ tận tâm chẩn đoán đúng bệnh để chữa lành—thấy rõ ngăn cách mở lối đến sự tươi mới.", "Seperti dokter yang jujur mendiagnosis penyakit agar kesembuhan sejati terjadi.")},
                    {"q": q("3. 我已經很難過了，這不算悔改嗎？", "3. I already feel really bad—isn't that repentance?", "3. Tôi đã rất buồn rồi, chưa đủ sao?", "3. Saya sudah sangat menyesal, bukankah itu pertobatan?"), "a": q("難過是好開始，但悔改比難過多一步：不是停在自責裡，而是轉身面向神走新路。", "Sorrow can be a start, yet repentance goes one step further: turning away from self-blame toward God's new direction.", "Buồn bã là khởi đầu, nhưng ăn năn tiến thêm một bước: quay khỏi tự trách để hướng về Chúa.", "Penyesalan adalah awal, tetapi pertobatan melangkah lebih jauh: berbalik dari menyalahkan diri menuju Allah.")},
                    {"q": q("4. 談悔改是不是教會要用罪惡感控制人？", "4. Is repentance just a way for churches to guilt-trip people?", "4. Có phải hội thánh dùng cảm giác tội lỗi để kiểm soát?", "4. Apakah pertobatan dipakai untuk mengendalikan lewat rasa bersalah?"), "a": q("真福音絕不靠羞辱控制；耶穌是先接納撒該、再帶出自由更新（路 19:5），任何逼迫都不是聖經做法。", "The true Gospel never manipulates through shame; Jesus welcomed Zacchaeus first into joyful freedom (Luke 19:5).", "Tin Lành thật không thao túng bằng mặc cảm; Chúa tiếp nhận Xa-chê trước để đem đến tự do (Lu-ca 19:5).", "Injil sejati tidak memanipulasi lewat rasa malu; Yesus menerima Zakheus lebih dahulu menuju kebebasan (Luk 19:5).")},
                    {"q": q("5. 我改不了壞習慣，先別信比較誠實吧？", "5. I can't quit my bad habits yet—shouldn't I wait?", "5. Tôi chưa bỏ được thói xấu, nên đợi đã?", "5. Saya belum bisa lepas dari kebiasaan buruk, sebaiknya menunggu?"), "a": q("如果病好了才看醫生就永遠不需要醫生；先向神轉身，由祂的恩典與群體陪你一步步改變。", "Nobody waits to get healthy before seeing a doctor—turn to God first and let His grace and community walk with you.", "Không ai đợi khỏi bệnh mới gặp bác sĩ—hãy quay về với Chúa trước để ân điển Ngài biến đổi từng bước.", "Tak seorang pun menunggu sembuh dulu baru ke dokter—berbaliklah kepada Allah dulu agar anugerah-Nya memulihkanmu.")},
                    {"q": q("6. 信耶穌的人還是會犯錯，那悔改有什麼用？", "6. Christians still make mistakes—what difference does repentance make?", "6. Người tin Chúa vẫn phạm lỗi thì ăn năn có ích gì?", "6. Orang Kristen juga masih salah—apa gunanya bertobat?"), "a": q("差別在於方向：不是從此完美無瑕，而是有了回家的羅盤，一走偏就願意立刻歸回恩典裡。", "The difference is direction: not instant perfection, but a compass home whenever we drift.", "Khác biệt nằm ở hướng đi: không phải hoàn hảo tức thì, mà có chiếc la bàn luôn dẫn quay về trong ân điển.", "Bedanya ada pada arah: bukan langsung sempurna, melainkan memiliki kompas untuk selalu pulang ke dalam anugerah.")},
                ],
                "do_not_use_redbox": q(
                    "🛡️ 本課刻意不採用紅框（必讀）：① 嚴禁使用原教材舊稿中涉及敏感生育或創傷之隱喻談論罪念；② 嚴禁點名政治人物或真實新聞人物舉例；③ 嚴禁逼問學員隱私或公開認罪；④ 談「賠罪」時必先評估安全，涉家暴／性侵／權勢傷害絕不要求受害者面對加害者；⑤ 本課不強迫決志，正式邀請留到 L4。",
                    "🛡️ Pastoral Red Box (Do Not Use): (1) Never use sensitive reproductive or trauma metaphors for sin; (2) No political or news figures as examples; (3) Never probe private wounds or force public confession; (4) Safety first on restitution—never require abuse victims to face perpetrators; (5) Do not pressure a decision prayer here (belongs gently in L4).",
                    "🛡️ Khung Đỏ Mục Vụ (Không Sử Dụng): (1) Không dùng ẩn dụ nhạy cảm gây tổn thương khi giảng về tội; (2) Không nêu tên chính trị gia hay nhân vật thời sự; (3) Không ép khai đời tư; (4) Bồi hoàn phải đặt an toàn lên trên—không ép nạn nhân gặp kẻ bạo hành; (5) Không ép cầu nguyện tin nhận ở L2 (để ở L4).",
                    "🛡️ Kotak Merah Pastoral (Jangan Dipakai): (1) Jangan gunakan metafora trauma atau sensitif untuk dosa; (2) Jangan memakai tokoh politik/berita; (3) Jangan mengorek privasi atau memaksa pengakuan terbuka; (4) Utamakan keamanan—jangan paksa korban kekerasan menemui pelaku; (5) Jangan memaksa doa keputusan di L2 (disiapkan lembut di L4).",
                ),
                "safety_lines": [
                    q(
                        "① 遇重度創傷或成癮議題：先接住、不追問、會後轉介——切勿在現場逼問細節或用「只要信就沒事」輕描淡寫；應溫柔接住情緒，會後依教會關懷流程轉介合適牧者或專業心理／諮商／社工資源。",
                        "1. Severe Trauma or Addiction: Receive gently, never probe details, and refer afterward—never dismiss pain with 'just have faith'; connect with trained pastors and licensed counselors/social workers.",
                        "1. Tổn thương sâu hoặc nghiện ngập: Lắng nghe dịu dàng, không gặng hỏi chi tiết và kết nối mục sư cùng chuyên gia tâm lý/công tác xã hội sau buổi học.",
                        "1. Trauma Berat atau Kecanduan: Terima dengan lembut, jangan mengorek detail, jangan meremehkan rasa sakit; hubungkan dengan pendeta dan konselor profesional sesudah kelas.",
                    ),
                    q(
                        "② 危機情況不等會後：若學員透露未成年人受虐，或出現明確自傷／自殺念頭與危險訊號，不要等課後才處理，應立即啟動教牧緊急關懷並聯繫法定保護或專業危機求助管道。",
                        "2. Immediate Crisis Protocol (Do Not Wait): If minor abuse or explicit self-harm/suicidal risk arises, act immediately—activate pastoral emergency care and contact protective/crisis hotlines right away.",
                        "2. Khủng hoảng khẩn cấp (Không chờ hết giờ): Nếu có dấu hiệu xâm hại trẻ vị thành niên hoặc nguy cơ tự hại/tự tử, hành động ngay lập tức qua quy trình khẩn cấp của hội thánh và đường dây bảo vệ chuyên môn.",
                        "2. Krisis Darurat (Jangan Menunggu): Jika terungkap kekerasan pada anak atau risiko menyakiti diri/bunuh diri, segera aktifkan respons darurat pastoral dan hubungi layanan perlindungan profesional.",
                    ),
                ],
            },
        },
    }

    digest = hashlib.sha256(json.dumps(pack, ensure_ascii=False, sort_keys=True).encode("utf-8")).hexdigest()[:12]
    pack["content_hash"] = digest

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    json_text = json.dumps(pack, ensure_ascii=False, indent=2)
    OUT_JSON.write_text(json_text + "\n", encoding="utf-8")

    js_text = (
        f"/* Auto-generated offline V2 study pack for T4-T1-L2 (file:// compatible, sha256:{digest}) */\n"
        "(function (g) {\n"
        "  g.B100_T4_STUDY_PACKS = g.B100_T4_STUDY_PACKS || {};\n"
        f'  g.B100_STUDY_PACK = g.B100_T4_STUDY_PACKS["T4-T1-L2"] = {json_text};\n'
        '})(typeof window !== "undefined" ? window : globalThis);\n'
    )
    OUT_JS.write_text(js_text, encoding="utf-8")
    print(f"OK {OUT_JSON.relative_to(ROOT)} ({OUT_JSON.stat().st_size} B) | {OUT_JS.relative_to(ROOT)} ({OUT_JS.stat().st_size} B) | hash={digest}")


if __name__ == "__main__":
    main()
