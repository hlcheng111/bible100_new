# -*- coding: utf-8 -*-
"""Build bespoke 4-language lesson pack for T4-T1-L6 (New Life & Discipleship).

Pulls 100% verbatim official Scriptures from js/b100_canon_verses.js
(CUV / KJV / VI 1934 / ID AYT), computes SHA-256 content_hash, and writes:
  - languages/interactive/t4/packs/T4-T1-L6_study_pack.json
  - languages/interactive/t4/packs/T4-T1-L6_study_pack.js

Run: python scripts/build_t1_l6_study_pack.py
"""
from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CANON_JS = ROOT / "js" / "b100_canon_verses.js"
OUT_DIR = ROOT / "languages" / "interactive" / "t4" / "packs"
OUT_JSON = OUT_DIR / "T4-T1-L6_study_pack.json"
OUT_JS = OUT_DIR / "T4-T1-L6_study_pack.js"

HERO = "assets/t1/T4-T1-L6_hero_notext.webp"
UNIT_ID = "T4-T1-L6"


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
    need_keys = ("47:5:17", "51:2:6-7", "55:2:2")
    for k in need_keys:
        if k not in verses:
            raise KeyError(f"Missing required canonical verse key {k}")

    v_primary = verses["47:5:17"]
    scripture_primary = {
        "key": "47:5:17",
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
        "pillar": "P1",
        "module": "T4_四寶",
        "title": q(
            "新生活與門訓",
            "New Life and Discipleship",
            "Đời Sống Mới Và Môn Đồ Hóa",
            "Hidup Baru dan Pemuridan",
        ),
        "updated": "2026-12-11",
        "assets": {
            "hero_webp": HERO,
            "hero_images": {"default": HERO, "child": "assets/t1/kids/T4-T1-L6_child_story.webp", "advance": HERO},
            "gallery": [
                "../../cn/T4/image_t1/image_t1_08.png",
                "../../cn/T4/image_t1/image_t1_06.png",
                "../../images/t4/t1/legacy/image014.jpg",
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
            "能用「讀經、禱告、團契、關懷」說明新生活四拍，並知道門訓是溫柔陪伴，不是業績考核。",
            "Explain new life with the four beats—Scripture, prayer, fellowship, and caring witness—and know discipleship is gentle companionship, not a performance score.",
            "Giải thích đời sống mới bằng bốn nhịp—Kinh Thánh, cầu nguyện, thông công và quan tâm làm chứng—và biết môn đồ hóa là đồng hành dịu dàng, không phải bảng điểm thành tích.",
            "Menjelaskan hidup baru dengan empat ketukan—Firman, doa, persekutuan, dan peduli bersaksi—serta tahu pemuridan adalah pendampingan lembut, bukan skor prestasi.",
        ),
        "hymn_refs": [
            q("《天天與主同行》", "I Want to Walk as a Child of the Light", "Muốn Đi Với Chúa Mỗi Ngày", "Ingin Berjalan dengan Tuhan Setiap Hari"),
            q("《跟隨》", "I Have Decided to Follow Jesus", "Tôi Quyết Theo Chúa Giê-xu", "Aku Memutuskan Mengikut Yesus"),
            q("《奇異恩典》", "Amazing Grace", "Ân Điển Lạ Lùng", "Anugerah yang Mengagumkan"),
        ],
        "rag_safety": {
            "canon_verse_locked": True,
            "pastor_review_required": False,
            "audience_level": "all",
            "do_not_teach_boundary": q(
                "不把門訓變業績／KPI；不催逼讀經打卡；遇沉重創傷先接住、會後轉介。",
                "Do not turn discipleship into KPI scores; do not pressure reading check-ins; receive heavy trauma first and refer afterward.",
                "Không biến môn đồ hóa thành KPI; không ép điểm danh đọc Kinh; gặp tổn thương nặng thì đón nhận trước và chuyển tuyến sau.",
                "Jangan menjadikan pemuridan KPI; jangan menekan absensi baca Alkitab; trauma berat diterima dulu lalu dirujuk setelah kelas.",
            ),
        },
        "slides": [
            {
                "slide_no": 1,
                "layout": "hero",
                "title": q("新生活與門訓", "New Life and Discipleship", "Đời Sống Mới Và Môn Đồ Hóa", "Hidup Baru dan Pemuridan"),
                "bullets": {
                    "zh-Hant": ["領受救恩不是終點", "而是走進新生活的起點"],
                    "en": ["Receiving salvation is not the finish line", "It is the start of new life"],
                    "vi": ["Nhận cứu rỗi không phải đích đến", "Mà là khởi đầu đời sống mới"],
                    "id": ["Menerima keselamatan bukan garis akhir", "Melainkan awal hidup baru"],
                },
                "speaker_note": q(
                    "溫柔回顧 T1 六課；結業是接力，不是考試。",
                    "Gently review the six T1 lessons; graduation is a handoff, not an exam.",
                    "Nhẹ nhàng ôn sáu bài T1; tốt nghiệp là tiếp sức, không phải bài thi.",
                    "Tinjau enam pelajaran T1 dengan lembut; kelulusan adalah estafet, bukan ujian.",
                ),
            },
            {
                "slide_no": 2,
                "layout": "content",
                "title": q("新生活四拍", "Four Beats of New Life", "Bốn Nhịp Đời Sống Mới", "Empat Ketukan Hidup Baru"),
                "bullets": {
                    "zh-Hant": ["讀經・禱告", "團契・關懷見證"],
                    "en": ["Scripture · Prayer", "Fellowship · Caring witness"],
                    "vi": ["Kinh Thánh · Cầu nguyện", "Thông công · Quan tâm làm chứng"],
                    "id": ["Firman · Doa", "Persekutuan · Peduli bersaksi"],
                },
                "speaker_note": q(
                    "忙碌時一句短禱告也很好；節奏卡住一起調整。",
                    "On a busy day a short prayer is still good; if the rhythm sticks, adjust together.",
                    "Ngày bận rộn, một lời cầu nguyện ngắn vẫn tốt; nhịp kẹt thì cùng điều chỉnh.",
                    "Pada hari sibuk, doa singkat tetap baik; jika ritme macet, sesuaikan bersama.",
                ),
            },
            {
                "slide_no": 3,
                "layout": "content",
                "title": q("確據四件事", "Four Assurances", "Bốn Điều Chắc Chắn", "Empat Kepastian"),
                "bullets": {
                    "zh-Hant": ["已得救・能勝過試探", "認罪蒙赦免・禱告蒙垂聽"],
                    "en": ["Saved · Can overcome temptation", "Confessed and forgiven · Prayers heard"],
                    "vi": ["Đã được cứu · Thắng được cám dỗ", "Xưng tội được tha · Cầu nguyện được nhậm"],
                    "id": ["Sudah diselamatkan · Dapat mengalahkan pencobaan", "Mengaku dan diampuni · Doa didengar"],
                },
                "speaker_note": q(
                    "確據建立在神的話；不是今天的心情分數。",
                    "Assurance rests on God's word, not today's mood score.",
                    "Sự chắc chắn dựa trên Lời Chúa, không phải điểm tâm trạng hôm nay.",
                    "Kepastian bertumpu pada firman Allah, bukan skor perasaan hari ini.",
                ),
            },
            {
                "slide_no": 4,
                "layout": "content",
                "title": q("留下來的關鍵是朋友", "Friends Help Us Stay", "Bạn Bè Giúp Ta Ở Lại", "Teman Menolong Kita Bertahan"),
                "bullets": {
                    "zh-Hant": ["門訓先從同行開始", "群體裡一起慢慢長大"],
                    "en": ["Discipleship begins by walking together", "We grow slowly in community"],
                    "vi": ["Môn đồ hóa bắt đầu bằng đồng hành", "Cùng lớn lên chậm rãi trong cộng đồng"],
                    "id": ["Pemuridan dimulai dengan berjalan bersama", "Kita bertumbuh pelan dalam komunitas"],
                },
                "speaker_note": q(
                    "初信者穩定下來，常因教會裡有朋友。",
                    "New believers often stay because they found friends in church.",
                    "Người mới tin thường ở lại vì có bạn trong hội thánh.",
                    "Orang percaya baru sering bertahan karena punya teman di gereja.",
                ),
            },
            {
                "slide_no": 5,
                "layout": "content",
                "title": q("T1 結業・接上 T2", "T1 Complete · On to T2", "T1 Hoàn Tất · Tiếp T2", "T1 Selesai · Lanjut ke T2"),
                "bullets": {
                    "zh-Hant": ["祝賀走完過福音橋", "下一站：禱告屋主禱文"],
                    "en": ["Celebrate finishing the Gospel Bridge", "Next: Prayer House · Lord's Prayer"],
                    "vi": ["Chúc mừng hoàn thành Cầu Tin Lành", "Tiếp theo: Nhà cầu nguyện · Bài cầu nguyện chung"],
                    "id": ["Rayakan menyelesaikan Jembatan Injil", "Berikutnya: Rumah Doa · Doa Bapa Kami"],
                },
                "speaker_note": q(
                    "溫柔祝賀；提供回看 T1 總覽與前往 T2 的真實連結。",
                    "Congratulate gently; offer real links back to the T1 overview and on to T2.",
                    "Chúc mừng dịu dàng; cung cấp liên kết thật về tổng quan T1 và sang T2.",
                    "Ucapkan selamat dengan lembut; sediakan tautan nyata ke ringkasan T1 dan ke T2.",
                ),
            },
        ],
        "flashcards": [
            {
                "id": "l6-fc-1",
                "verse_key": "47:5:17",
                "front": q("在基督裡的人是什麼樣的？", "What is a person in Christ like?", "Người ở trong Đấng Christ như thế nào?", "Seperti apa orang yang ada di dalam Kristus?"),
                "back": q("他就是新造的人，舊事已過，都變成新的了。", "He is a new creature; old things are passed away; all things are become new.", "Người ấy là người dựng nên mới; những sự cũ đã qua, mọi sự đều trở nên mới.", "Ia adalah ciptaan baru; hal-hal yang lama sudah berlalu; hal-hal yang baru sudah datang."),
            },
            {
                "id": "l6-fc-2",
                "verse_key": "51:2:6-7",
                "front": q("接受了主基督耶穌之後該怎樣？", "After receiving Christ Jesus the Lord, what then?", "Sau khi nhận Chúa Giê-xu Christ thì sao?", "Setelah menerima Yesus Kristus sebagai Tuhan, lalu apa?"),
                "back": q("就當遵他而行，在他裡面生根建造，信心堅固，感謝的心更增長。", "Walk in Him, rooted and built up in Him, established in the faith, abounding with thanksgiving.", "Hãy bước đi trong Ngài, châm rễ lập nền, lấy đức tin làm bền vững, dư dật trong sự cảm tạ.", "Hiduplah terus dalam Dia, berakar dan dibangun, teguhkan iman, melimpah dengan ucapan syukur."),
            },
            {
                "id": "l6-fc-3",
                "verse_key": "55:2:2",
                "front": q("所領受的教訓要交託給誰？", "To whom should the teaching we received be entrusted?", "Điều đã được dạy phải giao phó cho ai?", "Kepada siapa pengajaran yang diterima harus dipercayakan?"),
                "back": q("交託那忠心能教導別人的人。", "Commit it to faithful people who will be able to teach others also.", "Giao phó cho người trung thành, cũng có tài dạy dỗ kẻ khác.", "Percayakan kepada orang yang setia, yang juga mampu mengajar orang lain."),
            },
            {
                "id": "l6-fc-4",
                "verse_key": "47:5:17",
                "front": q("門訓比較像什麼？", "What is discipleship more like?", "Môn đồ hóa giống điều gì hơn?", "Pemuridan lebih mirip apa?"),
                "back": q("在群體裡溫柔陪伴、慢慢長大；不是業績考核或 KPI。", "Gentle companionship and slow growth in community; not a performance score or KPI.", "Đồng hành dịu dàng và lớn lên chậm trong cộng đồng; không phải bảng điểm hay KPI.", "Pendampingan lembut dan pertumbuhan pelan dalam komunitas; bukan skor prestasi atau KPI."),
            },
        ],
        "quiz": [
            {
                "id": "l6-q1",
                "verse_key": "47:5:17",
                "question": q("本課說的「新生活」最貼近哪一種？", "Which best describes 'new life' in this lesson?", "Điều nào mô tả đúng nhất 'đời sống mới' trong bài?", "Manakah yang paling menggambarkan 'hidup baru' dalam pelajaran ini?"),
                "options": {
                    "zh-Hant": ["拿到證書就結束", "把救恩活進每天的日常節奏", "必須立刻成為完美門徒", "靠自己硬撐不需要群體"],
                    "en": ["A certificate and then you are done", "Living salvation into daily rhythms", "Becoming a perfect disciple at once", "Toughing it out alone without community"],
                    "vi": ["Nhận chứng chỉ rồi kết thúc", "Sống cứu rỗi vào nhịp sống hằng ngày", "Lập tức trở thành môn đồ hoàn hảo", "Tự gắng một mình không cần cộng đồng"],
                    "id": ["Dapat sertifikat lalu selesai", "Menghidupi keselamatan dalam ritme harian", "Seketika jadi murid sempurna", "Bertahan sendiri tanpa komunitas"],
                },
                "answer_index": 1,
                "explanation": q("新生活是把救恩活進日常；門訓是在群體裡慢慢長大。", "New life means living salvation into ordinary days; discipleship grows slowly in community.", "Đời sống mới là sống cứu rỗi vào đời thường; môn đồ hóa lớn lên chậm trong cộng đồng.", "Hidup baru berarti menghidupi keselamatan dalam hari biasa; pemuridan bertumbuh pelan dalam komunitas."),
            },
            {
                "id": "l6-q2",
                "verse_key": "51:2:6-7",
                "question": q("新生活四拍包含哪一項？", "Which belongs in the four beats of new life?", "Nhịp nào thuộc bốn nhịp đời sống mới?", "Manakah yang termasuk empat ketukan hidup baru?"),
                "options": {
                    "zh-Hant": ["讀經、禱告、團契、關懷見證", "只背很多術語", "比較誰帶了幾個人", "每天長時間禁食才算"],
                    "en": ["Scripture, prayer, fellowship, caring witness", "Only memorizing jargon", "Comparing how many people you led", "Long fasts every day only"],
                    "vi": ["Kinh Thánh, cầu nguyện, thông công, quan tâm làm chứng", "Chỉ thuộc nhiều thuật ngữ", "So ai dẫn bao nhiêu người", "Mỗi ngày phải kiêng ăn lâu mới được"],
                    "id": ["Firman, doa, persekutuan, peduli bersaksi", "Hanya menghafal istilah", "Membandingkan berapa orang yang dibawa", "Hanya puasa panjang setiap hari"],
                },
                "answer_index": 0,
                "explanation": q("四拍幫助我們親近神、與人同行；忙碌時一小步也好。", "The four beats help us draw near to God and walk with people; a small step on a busy day still counts.", "Bốn nhịp giúp ta đến gần Chúa và đồng hành với người; ngày bận một bước nhỏ vẫn quý.", "Empat ketukan menolong kita mendekat kepada Allah dan berjalan dengan orang; langkah kecil di hari sibuk tetap berharga."),
            },
            {
                "id": "l6-q3",
                "verse_key": "55:2:2",
                "question": q("門訓最健康的態度是？", "What is the healthiest attitude toward discipleship?", "Thái độ lành mạnh nhất với môn đồ hóa là gì?", "Sikap paling sehat terhadap pemuridan adalah?"),
                "options": {
                    "zh-Hant": ["溫柔陪伴，交託忠心能教導的人", "用 KPI 比較誰最會帶人", "強迫每個人上台分享", "沒帶人就是失敗"],
                    "en": ["Gentle companionship; entrust to faithful teachers", "KPI contests over who leads more", "Forcing everyone to speak on stage", "Failing if you have not led someone"],
                    "vi": ["Đồng hành dịu dàng; giao phó cho người trung thành biết dạy", "KPI so ai dẫn nhiều hơn", "Ép mọi người lên sân khấu chia sẻ", "Không dẫn ai là thất bại"],
                    "id": ["Pendampingan lembut; percayakan kepada pengajar yang setia", "Kontes KPI siapa membawa lebih banyak", "Memaksa semua naik panggung berbagi", "Gagal jika belum membawa seseorang"],
                },
                "answer_index": 0,
                "explanation": q("提後 2:2 指向忠心交託與教導，不是業績排名。", "2 Timothy 2:2 points to faithful entrusting and teaching, not a ranking of results.", "2 Ti 2:2 hướng về sự giao phó và dạy dỗ trung thành, không phải xếp hạng thành tích.", "2 Tim 2:2 menunjuk pada mempercayakan dan mengajar dengan setia, bukan peringkat hasil."),
            },
            {
                "id": "l6-q4",
                "verse_key": "47:5:17",
                "question": q("走完 T1 之後，合適的下一步是？", "After finishing T1, what is a fitting next step?", "Sau khi hoàn thành T1, bước tiếp theo phù hợp là gì?", "Setelah menyelesaikan T1, langkah berikutnya yang cocok adalah?"),
                "options": {
                    "zh-Hant": ["接上禱告與群體生活，並可走向 T2 禱告屋", "立刻停止學習", "必須一次背完所有教義", "和教會斷開連結自己摸索"],
                    "en": ["Continue in prayer and community, and you may enter T2 Prayer House", "Stop learning at once", "Memorize every doctrine in one sitting", "Leave the church and figure it out alone"],
                    "vi": ["Tiếp tục cầu nguyện và đời sống cộng đồng, có thể sang T2 Nhà cầu nguyện", "Ngừng học ngay", "Phải thuộc hết giáo lý một lần", "Rời hội thánh tự mò mẫm"],
                    "id": ["Lanjut dalam doa dan komunitas, dan boleh masuk T2 Rumah Doa", "Segera berhenti belajar", "Harus menghafal semua doktrin sekaligus", "Lepas dari gereja dan mencari sendiri"],
                },
                "answer_index": 0,
                "explanation": q("T1 結業是接力：新生活繼續，下一站可接 T2 主禱文。", "T1 graduation is a handoff: new life continues, and the next stop can be T2 Lord's Prayer.", "Tốt nghiệp T1 là tiếp sức: đời sống mới tiếp tục, trạm kế có thể là T2 Bài cầu nguyện chung.", "Kelulusan T1 adalah estafet: hidup baru berlanjut, stasiun berikutnya bisa T2 Doa Bapa Kami."),
            },
        ],
        "proto_content": {
            "hero_lead": q(
                "領受救恩不是終點，而是走進新生活的起點。「新生活」是把救恩活進每天的日常節奏；「門訓」是在群體與陪伴中，一起學習跟隨耶穌、讓生命慢慢長大——不是業績達標。",
                "Receiving salvation is not the finish line; it is the start of new life. New life means living salvation into daily rhythms; discipleship means learning to follow Jesus together in community—slowly growing, not hitting a sales quota.",
                "Nhận cứu rỗi không phải đích đến mà là khởi đầu đời sống mới. Đời sống mới là sống cứu rỗi vào nhịp sống hằng ngày; môn đồ hóa là cùng học theo Chúa Giê-xu trong cộng đồng—lớn lên chậm, không phải đạt chỉ tiêu.",
                "Menerima keselamatan bukan garis akhir; itu awal hidup baru. Hidup baru berarti menghidupi keselamatan dalam ritme harian; pemuridan berarti belajar mengikut Yesus bersama dalam komunitas—bertumbuh pelan, bukan memenuhi kuota.",
            ),
            "worship_bridge": q(
                "⛪ 主日敬拜對應：祝福差遣與小組接力——定下一週讀經禱告的一小步，並邀請一位朋友同行。（依所屬教會程序）",
                "⛪ Sunday Worship Bridge: Benediction and small-group handoff—set one small Scripture-and-prayer step for the week, and invite a friend to walk with you. (Follow your church's order.)",
                "⛪ Nhịp cầu thờ phượng: Chúc phước sai phái và tiếp sức nhóm nhỏ—đặt một bước nhỏ đọc Kinh và cầu nguyện trong tuần, và mời một người bạn đồng hành. (Theo chương trình hội thánh.)",
                "⛪ Jembatan ibadah: Berkat pengutusan dan estafet kelompok—tetapkan satu langkah kecil Firman dan doa minggu ini, dan undang seorang teman berjalan bersama. (Ikuti tata gereja.)",
            ),
            "take_home": q(
                "新生活四拍：讀經、禱告、團契、關懷見證。你不是一個人長大；忙碌時一小步也好。",
                "Four beats of new life: Scripture, prayer, fellowship, and caring witness. You do not grow alone; a small step on a busy day still counts.",
                "Bốn nhịp đời sống mới: Kinh Thánh, cầu nguyện, thông công và quan tâm làm chứng. Bạn không lớn một mình; ngày bận một bước nhỏ vẫn quý.",
                "Empat ketukan hidup baru: Firman, doa, persekutuan, dan peduli bersaksi. Kamu tidak bertumbuh sendirian; langkah kecil di hari sibuk tetap berharga.",
            ),
            "one_action": q(
                "挑出一位你心裡在乎的朋友或家人，這一週每天為他禱告，並找一個輕鬆機會問候關心——不說教、不施壓。",
                "Pick a friend or family member you care about; pray for them each day this week, and find a relaxed moment to check in—no lecturing, no pressure.",
                "Chọn một người bạn hoặc người thân bạn quan tâm; cầu nguyện cho họ mỗi ngày trong tuần này, và tìm lúc thoải mái hỏi thăm—không giảng đạo, không gây áp lực.",
                "Pilih seorang teman atau anggota keluarga yang kau pedulikan; doakan mereka setiap hari minggu ini, dan cari saat santai untuk menyapa—tanpa menggurui, tanpa menekan.",
            ),
            "prayer_std": q(
                "主耶穌，謝謝你讓我成為新造的人。求你幫助我在讀經、禱告、團契與關懷裡一步步長大，也幫助我溫柔陪伴別人。阿們。",
                "Lord Jesus, thank You for making me a new creation. Help me grow step by step in Scripture, prayer, fellowship, and care, and help me gently walk with others. Amen.",
                "Lạy Chúa Giê-xu, cảm ơn Ngài đã khiến con trở nên người dựng nên mới. Xin giúp con lớn lên từng bước trong Kinh Thánh, cầu nguyện, thông công và quan tâm, và giúp con dịu dàng đồng hành với người khác. A-men.",
                "Tuhan Yesus, terima kasih Engkau menjadikan aku ciptaan baru. Tolong aku bertumbuh selangkah demi selangkah dalam Firman, doa, persekutuan, dan peduli, serta menolong aku mendampingi orang lain dengan lembut. Amin.",
            ),
            "prayer_short": q(
                "主啊，幫助我每天一小步跟隨你。阿們。",
                "Lord, help me follow You one small step each day. Amen.",
                "Lạy Chúa, xin giúp con theo Ngài mỗi ngày một bước nhỏ. A-men.",
                "Tuhan, tolong aku mengikut Engkau satu langkah kecil setiap hari. Amin.",
            ),
            "four_beats": {
                "storage_key": "b100_l6_four_beats",
                "intro": q(
                    "每週選一小步打卡即可。忙碌時一句短禱告也很好；節奏卡住，我們一起調整就好。",
                    "Check in with one small step each week. On a busy day a short prayer is still good; if the rhythm sticks, we adjust together.",
                    "Mỗi tuần chọn một bước nhỏ để đánh dấu. Ngày bận, một lời cầu nguyện ngắn vẫn tốt; nhịp kẹt thì cùng điều chỉnh.",
                    "Centang satu langkah kecil tiap minggu. Di hari sibuk, doa singkat tetap baik; jika ritme macet, kita sesuaikan bersama.",
                ),
                "busy_note": q(
                    "💛 降壓提醒：屬靈習慣是幫助我們親近神，不是打擊你的鞭子。",
                    "💛 Soft reminder: spiritual habits help us draw near to God; they are not a whip against you.",
                    "💛 Nhắc dịu dàng: thói quen thuộc linh giúp ta đến gần Chúa, không phải roi đánh bạn.",
                    "💛 Pengingat lembut: kebiasaan rohani menolong kita mendekat kepada Allah, bukan cambuk yang memukulmu.",
                ),
                "items": [
                    {
                        "id": "read",
                        "icon": "📖",
                        "label": q("① 讀經", "1. Scripture", "1. Kinh Thánh", "1. Firman"),
                        "hint": q("讀幾節經文，認識基督多一點。", "Read a few verses and know Christ a little more.", "Đọc vài câu Kinh Thánh, biết Đấng Christ thêm một chút.", "Baca beberapa ayat dan mengenal Kristus sedikit lebih."),
                    },
                    {
                        "id": "pray",
                        "icon": "🙏",
                        "label": q("② 禱告", "2. Prayer", "2. Cầu nguyện", "2. Doa"),
                        "hint": q("和神交談；一句短禱告也可以。", "Talk with God; a short prayer is enough.", "Trò chuyện với Đức Chúa Trời; một lời cầu nguyện ngắn cũng được.", "Berbicara dengan Allah; doa singkat pun cukup."),
                    },
                    {
                        "id": "fellowship",
                        "icon": "🤝",
                        "label": q("③ 團契同行", "3. Fellowship", "3. Thông công đồng hành", "3. Persekutuan"),
                        "hint": q("和教會朋友一起學習、一起敬拜。", "Learn and worship with church friends.", "Cùng học và thờ phượng với bạn trong hội thánh.", "Belajar dan beribadah bersama teman gereja."),
                    },
                    {
                        "id": "care",
                        "icon": "💛",
                        "label": q("④ 關懷見證", "4. Caring witness", "4. Quan tâm làm chứng", "4. Peduli bersaksi"),
                        "hint": q("用愛與關懷表明新生命；可為一位朋友禱告。", "Show new life with love and care; you may pray for one friend.", "Bày tỏ đời sống mới bằng yêu thương và quan tâm; có thể cầu nguyện cho một người bạn.", "Tunjukkan hidup baru dengan kasih dan peduli; kamu boleh mendoakan seorang teman."),
                    },
                ],
            },
            "birthday_card": {
                "storage_key": "b100_l6_birthday_card",
                "title": q("🎂 屬靈生日卡（本機紀念）", "🎂 Spiritual birthday card (local keepsake)", "🎂 Thiệp sinh nhật thuộc linh (lưu cục bộ)", "🎂 Kartu ulang tahun rohani (kenang-kenangan lokal)"),
                "name_label": q("名字", "Name", "Tên", "Nama"),
                "date_label": q("記念日期", "Date to remember", "Ngày kỷ niệm", "Tanggal dikenang"),
                "verse_line": q("約翰福音 1:12：凡接待祂的，祂就賜他們權柄作神的兒女。", "John 1:12: to those who received Him, He gave the right to become children of God.", "Giăng 1:12: hễ ai đã nhận Ngài, Ngài ban cho quyền phép trở nên con cái Đức Chúa Trời.", "Yohanes 1:12: mereka yang menerima Dia diberi-Nya hak menjadi anak-anak Allah."),
                "save_hint": q("只存在你的裝置本機，不會上傳。", "Saved only on this device; nothing is uploaded.", "Chỉ lưu trên thiết bị này; không tải lên đâu cả.", "Hanya tersimpan di perangkat ini; tidak diunggah."),
            },
            "assurance_flip_cards": [
                {
                    "id": "saved",
                    "front": q("① 我已經得救", "1. I am saved", "1. Tôi đã được cứu", "1. Aku sudah diselamatkan"),
                    "back": q("神要我知道：有了神的兒子就有生命。（約一 5:11–12）", "God wants me to know: whoever has the Son has life. (1 John 5:11-12)", "Đức Chúa Trời muốn tôi biết: ai có Con thì có sự sống. (1 Giăng 5:11–12)", "Allah ingin aku tahu: siapa memiliki Anak memiliki hidup. (1 Yohanes 5:11–12)"),
                },
                {
                    "id": "temptation",
                    "front": q("② 我能勝過試探", "2. I can overcome temptation", "2. Tôi có thể thắng cám dỗ", "2. Aku dapat mengalahkan pencobaan"),
                    "back": q("神是信實的，必不叫我受試探過於所能受的。（林前 10:13）", "God is faithful; He will not let me be tempted beyond what I can bear. (1 Cor 10:13)", "Đức Chúa Trời là thành tín, chẳng để tôi bị cám dỗ quá sức chịu đựng. (1 Cô 10:13)", "Allah setia; Ia tidak membiarkan aku dicobai melebihi kemampuan. (1 Kor 10:13)"),
                },
                {
                    "id": "forgiven",
                    "front": q("③ 我認罪，祂必赦免", "3. When I confess, He forgives", "3. Tôi xưng tội, Ngài tha thứ", "3. Jika aku mengaku, Ia mengampuni"),
                    "back": q("我們若認自己的罪，神是信實的，必要赦免我們的罪。（約一 1:9）", "If we confess our sins, He is faithful and just to forgive us our sins. (1 John 1:9)", "Nếu chúng ta xưng tội mình, Đức Chúa Trời là thành tín công bình sẽ tha tội. (1 Giăng 1:9)", "Jika kita mengaku dosa kita, Ia adalah setia dan adil untuk mengampuni dosa kita. (1 Yohanes 1:9)"),
                },
                {
                    "id": "prayer",
                    "front": q("④ 祂垂聽我的禱告", "4. He hears my prayer", "4. Ngài nhậm lời cầu nguyện của tôi", "4. Ia mendengar doaku"),
                    "back": q("你們奉我的名無論求什麼，我必成就。（約 16:23–24）", "Whatever you ask in My name, I will do. (John 16:23-24)", "Các ngươi nhân danh ta cầu xin điều gì mặc dầu, ta sẽ làm. (Giăng 16:23–24)", "Apa pun yang kamu minta dalam nama-Ku, Aku akan melakukannya. (Yohanes 16:23–24)"),
                },
            ],
            "graduation_relay": {
                "title": q("🎉 T1 過福音橋結業 → T2 禱告屋", "🎉 T1 Gospel Bridge complete → T2 Prayer House", "🎉 Tốt nghiệp T1 Cầu Tin Lành → T2 Nhà cầu nguyện", "🎉 T1 Jembatan Injil selesai → T2 Rumah Doa"),
                "body": q(
                    "恭喜你走完 T1 六課！新生活才剛開始。你可以回看過福音橋總覽，或接續前往下一支柱「T2 主禱文（禱告屋）」。",
                    "Congratulations on finishing all six T1 lessons! New life is just beginning. You may revisit the Gospel Bridge overview, or continue to the next pillar: T2 Lord's Prayer (Prayer House).",
                    "Chúc mừng bạn đã hoàn thành cả sáu bài T1! Đời sống mới mới bắt đầu. Bạn có thể xem lại tổng quan Cầu Tin Lành, hoặc tiếp tục trụ tiếp theo: T2 Bài cầu nguyện chung (Nhà cầu nguyện).",
                    "Selamat menyelesaikan keenam pelajaran T1! Hidup baru baru saja dimulai. Kamu boleh meninjau kembali ringkasan Jembatan Injil, atau melanjutkan ke pilar berikutnya: T2 Doa Bapa Kami (Rumah Doa).",
                ),
                "links": [
                    {
                        "id": "t1",
                        "href": "../t4_t1_landing.html",
                        "label": q("回看 T1 過福音橋總覽", "Back to T1 Gospel Bridge overview", "Xem lại tổng quan T1 Cầu Tin Lành", "Kembali ke ringkasan T1 Jembatan Injil"),
                    },
                    {
                        "id": "t2",
                        "href": "../t4_t2_landing.html",
                        "label": q("前往 T2 禱告屋", "Go to T2 Prayer House", "Đến T2 Nhà cầu nguyện", "Menuju T2 Rumah Doa"),
                    },
                ],
            },
            "highlight_cards": [
                {
                    "title": q("新生活四拍", "Four Beats of New Life", "Bốn Nhịp Đời Sống Mới", "Empat Ketukan Hidup Baru"),
                    "body": q("讀經、禱告、團契同行、關懷見證——每週一小步；忙碌時一句短禱告也好。", "Scripture, prayer, fellowship, caring witness—one small step a week; a short prayer on a busy day still counts.", "Kinh Thánh, cầu nguyện, thông công, quan tâm làm chứng—mỗi tuần một bước nhỏ; ngày bận một lời cầu nguyện ngắn vẫn quý.", "Firman, doa, persekutuan, peduli bersaksi—satu langkah kecil per minggu; doa singkat di hari sibuk tetap berharga."),
                },
                {
                    "title": q("確據四件事", "Four Assurances", "Bốn Điều Chắc Chắn", "Empat Kepastian"),
                    "body": q("已得救、能勝過試探、認罪蒙赦免、禱告蒙垂聽——確據建立在神的話。", "Saved, able to overcome temptation, forgiven when we confess, heard in prayer—assurance rests on God's word.", "Đã được cứu, thắng được cám dỗ, xưng tội được tha, cầu nguyện được nhậm—sự chắc chắn dựa trên Lời Chúa.", "Diselamatkan, dapat mengalahkan pencobaan, diampuni saat mengaku, didengar dalam doa—kepastian bertumpu pada firman."),
                },
                {
                    "title": q("門訓＝溫柔陪伴", "Discipleship = Gentle Companionship", "Môn Đồ Hóa = Đồng Hành Dịu Dàng", "Pemuridan = Pendampingan Lembut"),
                    "body": q("留下來的關鍵常是朋友；不是 KPI，也不是逼人上台。", "People often stay because of friends; not KPI contests, and not forcing people on stage.", "Người ta thường ở lại vì có bạn; không phải KPI, cũng không ép lên sân khấu.", "Orang sering bertahan karena teman; bukan kontes KPI, dan bukan memaksa naik panggung."),
                },
            ],
            "gestures": [
                {
                    "step": 1,
                    "title": q("1. 雙手捧書", "1. Hands Holding a Book", "1. Hai Tay Bưng Sách", "1. Tangan Memegang Buku"),
                    "cue": q("雙手在胸前，像捧著一本打開的聖經", "Hands at the chest as if holding an open Bible", "Hai tay trước ngực như bưng Kinh Thánh mở", "Kedua tangan di dada seperti memegang Alkitab terbuka"),
                    "desc": q("對應四拍①讀經：天天認識基督多一點。", "Matches beat 1 Scripture: know Christ a little more each day.", "Ứng với nhịp 1 Kinh Thánh: mỗi ngày biết Đấng Christ thêm một chút.", "Sesuai ketukan 1 Firman: mengenal Kristus sedikit lebih setiap hari."),
                },
                {
                    "step": 2,
                    "title": q("2. 雙手合十禱告", "2. Hands Together in Prayer", "2. Chắp Tay Cầu Nguyện", "2. Tangan Berdoa"),
                    "cue": q("雙手輕輕合十或掌心向上", "Gently fold hands or turn palms up", "Chắp tay nhẹ hoặc ngửa bàn tay", "Lipat tangan lembut atau hadapkan telapak ke atas"),
                    "desc": q("對應四拍②禱告：和神交談，短短一句也好。", "Matches beat 2 Prayer: talk with God; even one short sentence.", "Ứng với nhịp 2 Cầu nguyện: trò chuyện với Chúa; dù chỉ một câu ngắn.", "Sesuai ketukan 2 Doa: berbicara dengan Allah; sekalipun satu kalimat singkat."),
                },
                {
                    "step": 3,
                    "title": q("3. 並肩同行", "3. Walk Side by Side", "3. Đi Vai Kề Vai", "3. Berjalan Berdampingan"),
                    "cue": q("兩人安全距離並肩走兩步，或原地並肩點頭", "Two people take two side-by-side steps in a safe space, or nod together in place", "Hai người đi hai bước vai kề vai ở nơi an toàn, hoặc gật đầu cùng tại chỗ", "Dua orang melangkah dua langkah berdampingan di ruang aman, atau mengangguk bersama di tempat"),
                    "desc": q("對應四拍③團契：群體裡一起慢慢長大。", "Matches beat 3 Fellowship: grow slowly together in community.", "Ứng với nhịp 3 Thông công: cùng lớn lên chậm trong cộng đồng.", "Sesuai ketukan 3 Persekutuan: bertumbuh pelan bersama dalam komunitas."),
                },
                {
                    "step": 4,
                    "title": q("4. 伸手關懷", "4. Reach Out in Care", "4. Đưa Tay Quan Tâm", "4. Mengulurkan Peduli"),
                    "cue": q("一手輕輕向前伸，像遞上一份關心", "One hand gently reaches forward as if offering care", "Một tay đưa nhẹ về phía trước như trao sự quan tâm", "Satu tangan terulur lembut ke depan seperti menawarkan kepedulian"),
                    "desc": q("對應四拍④關懷見證：用愛表明新生命。", "Matches beat 4 Caring witness: show new life with love.", "Ứng với nhịp 4 Quan tâm làm chứng: bày tỏ đời sống mới bằng tình yêu.", "Sesuai ketukan 4 Peduli bersaksi: tunjukkan hidup baru dengan kasih."),
                },
                {
                    "step": 5,
                    "title": q("5. 雙手向上感謝", "5. Hands Up in Thanks", "5. Hai Tay Giơ Lên Cảm Tạ", "5. Tangan Terangkat Bersyukur"),
                    "cue": q("雙手慢慢向上打開", "Both hands open slowly upward", "Hai tay từ từ mở lên", "Kedua tangan terbuka perlahan ke atas"),
                    "desc": q("接上西 2:7：感謝的心更增長；也祝賀走完 T1。", "Links to Col 2:7: thanksgiving abounds; also celebrate finishing T1.", "Nối với Cô-lô-se 2:7: dư dật trong sự cảm tạ; cũng chúc mừng hoàn thành T1.", "Tersambung dengan Kol 2:7: melimpah ucapan syukur; juga rayakan menyelesaikan T1."),
                },
            ],
            "child": {
                "parent_tip": q(
                    "👨‍👩‍👧 先講小樹苗故事，再做發芽長高與綠珠集星；不問「你傳了幾個」，也不比較誰長得比較快。",
                    "👨‍👩‍👧 Tell the little-tree story first, then do the grow-tall actions and green-bead stars; never ask 'How many did you tell?' or compare who grew faster.",
                    "👨‍👩‍👧 Kể chuyện cây non trước, rồi làm động tác nảy mầm và sao hạt xanh; không hỏi 'con đã nói với mấy người?' cũng không so ai lớn nhanh hơn.",
                    "👨‍👩‍👧 Ceritakan kisah pohon kecil dulu, lalu lakukan gerakan tumbuh tinggi dan bintang manik hijau; jangan bertanya 'sudah bilang ke berapa orang?' atau membandingkan siapa tumbuh lebih cepat.",
                ),
                "goals": {
                    "story": q("🎯 知道新生活像小樹苗慢慢長大。", "🎯 Know that new life is like a little tree growing slowly.", "🎯 Biết đời sống mới giống cây non lớn lên chậm.", "🎯 Tahu bahwa hidup baru seperti pohon kecil yang tumbuh pelan."),
                    "climb": q("🎯 分辨：長大需要時間，不用急。", "🎯 Tell that growing takes time; no need to rush.", "🎯 Phân biệt: lớn lên cần thời gian, không cần vội.", "🎯 Membedakan: bertumbuh butuh waktu; tidak perlu buru-buru."),
                    "match": q("🎯 配對讀經、禱告、朋友與關懷。", "🎯 Match Scripture, prayer, friends, and care.", "🎯 Ghép Kinh Thánh, cầu nguyện, bạn bè và quan tâm.", "🎯 Cocokkan Firman, doa, teman, dan peduli."),
                },
                "story_frames": [
                    q("1. 小朋友把一顆小小的新種子種在有陽光、有泥土的花盆裡。", "1. A child planted a tiny new seed in a pot with sunshine and soil.", "1. Bạn nhỏ trồng một hạt giống nhỏ xíu vào chậu có nắng và đất.", "1. Seorang anak menanam biji kecil di pot yang ada matahari dan tanah."),
                    q("2. 每天澆一點水、擦一擦葉子；剛開始好像只看到一點點小變化。", "2. Each day a little water and a wipe of the leaves; at first only tiny changes showed.", "2. Mỗi ngày tưới một chút nước, lau lá; lúc đầu chỉ thấy thay đổi tí xíu.", "2. Setiap hari disiram sedikit dan daun digosok; awalnya hanya perubahan kecil."),
                    q("3. 過了一陣子，小樹苗慢慢長高、長出新葉子，旁邊也有小花小草一起熱鬧。", "3. After a while the little tree grew taller, sprouted new leaves, and flowers and grass joined the fun.", "3. Một thời gian sau, cây non cao dần, ra lá mới, hoa cỏ bên cạnh cũng vui theo.", "3. Setelah beberapa waktu pohon kecil bertambah tinggi, berdaun baru, dan bunga rumput ikut ramai."),
                    q("4. 信了耶穌的新生活也一樣：讀一點聖經、跟天父說說話、和教會好朋友一起長大，一天比一天更像耶穌。", "4. New life after trusting Jesus is the same: a little Bible, a talk with Father, growing with church friends—becoming more like Jesus day by day.", "4. Đời sống mới sau khi tin Chúa Giê-xu cũng vậy: đọc chút Kinh Thánh, nói chuyện với Cha, cùng bạn hội thánh lớn lên—ngày càng giống Chúa Giê-xu.", "4. Hidup baru setelah percaya Yesus sama saja: baca Alkitab sedikit, bicara dengan Bapa, tumbuh bersama teman gereja—semakin menyerupai Yesus hari demi hari."),
                ],
                "tree_steps": [
                    {"id": "seed", "label": q("① 播種", "1. Plant", "1. Gieo hạt", "1. Menanam"), "hint": q("安安靜靜的小種子", "A quiet little seed", "Hạt giống yên lặng", "Biji kecil yang tenang")},
                    {"id": "water", "label": q("② 澆水", "2. Water", "2. Tưới nước", "2. Menyiram"), "hint": q("每天一點點愛與學習", "A little love and learning each day", "Mỗi ngày một chút yêu thương và học", "Sedikit kasih dan belajar setiap hari")},
                    {"id": "sun", "label": q("③ 曬太陽", "3. Sunshine", "3. Tắm nắng", "3. Berjemur"), "hint": q("迎著陽光慢慢長高", "Growing tall toward the sunshine", "Hướng nắng từ từ cao lên", "Tumbuh tinggi menghadap matahari")},
                    {"id": "friends", "label": q("④ 和朋友一起", "4. With friends", "4. Cùng bạn bè", "4. Bersama teman"), "hint": q("旁邊有小花小草一起熱鬧", "Flowers and grass grow nearby together", "Hoa cỏ bên cạnh cùng vui", "Bunga dan rumput tumbuh ramai di samping")},
                ],
                "activities": [
                    q("🌱 長大動作：先蹲低像小種子，慢慢站起雙手往上伸，再左右揮手和朋友一起長大。", "🌱 Grow-tall actions: squat like a seed, slowly stand with hands up, then wave side to side growing with friends.", "🌱 Động tác lớn lên: ngồi xổm như hạt, từ từ đứng đưa tay lên, rồi vẫy tay hai bên cùng bạn lớn lên.", "🌱 Gerakan tumbuh: jongkok seperti biji, perlahan berdiri angkat tangan, lalu melambai ke kiri-kanan tumbuh bersama teman."),
                    q("🟢 綠色珠子：代表每天在愛裡長大；幫家人做一件貼心小事也集一顆星。", "🟢 Green bead: growing in love each day; help a family member with one kind little task and earn a star.", "🟢 Hạt xanh: mỗi ngày lớn lên trong tình yêu; giúp người thân một việc nhỏ dễ thương cũng được một ngôi sao.", "🟢 Manik hijau: bertumbuh dalam kasih setiap hari; bantu keluarga satu hal kecil yang manis dan dapat bintang."),
                    q("🤲 接上 L1 第 10 步：兩手在上面並肩，一起慢慢往右走——和天父一起走，不孤單。", "🤲 Link to L1 step 10: both hands high side by side, walk slowly to the right—walking with Father, not alone.", "🤲 Nối bước 10 của L1: hai tay trên cao vai kề vai, đi chậm sang phải—đi với Cha, không cô đơn.", "🤲 Sambung langkah 10 L1: kedua tangan di atas berdampingan, berjalan pelan ke kanan—berjalan dengan Bapa, tidak sendirian."),
                    q("🗣️ 一句話小口訣：「天天親近神、和朋友一起長大！」", "🗣️ Little chant: 'Draw near to God each day, and grow up with friends!'", "🗣️ Câu đọc vui: 'Mỗi ngày đến gần Chúa, cùng bạn bè lớn lên!'", "🗣️ Yel kecil: 'Mendekat kepada Allah setiap hari, dan tumbuh bersama teman!'"),
                ],
                "climb_qs": [
                    {"q": q("1. 小樹苗一定要一天長成大樹才算好嗎？", "1. Must a little tree become a big tree in one day to count?", "1. Cây non phải một ngày thành cây lớn mới được sao?", "1. Haruskah pohon kecil jadi pohon besar dalam sehari baru dihitung?"), "ans": False},
                    {"q": q("2. 信耶穌以後，讀一點聖經、禱告、和朋友一起學習，算是在長大嗎？", "2. After trusting Jesus, is reading a little, praying, and learning with friends a way of growing?", "2. Sau khi tin Chúa Giê-xu, đọc chút Kinh, cầu nguyện và học với bạn, có phải đang lớn lên không?", "2. Setelah percaya Yesus, apakah membaca sedikit, berdoa, dan belajar dengan teman termasuk bertumbuh?"), "ans": True},
                    {"q": q("3. 一定要比別人長得更快才被天父愛嗎？", "3. Must I grow faster than others to be loved by Father?", "3. Phải lớn nhanh hơn người khác Cha mới yêu sao?", "3. Haruskah aku tumbuh lebih cepat dari orang lain agar Bapa mengasihi?"), "ans": False},
                    {"q": q("4. 忙碌時說一句短短的禱告，也很好嗎？", "4. Is a short prayer still good on a busy day?", "4. Ngày bận nói một lời cầu nguyện ngắn cũng tốt chứ?", "4. Apakah doa singkat di hari sibuk tetap baik?"), "ans": True},
                    {"q": q("5. 綠色珠子提醒我們每天在愛裡長大嗎？", "5. Does the green bead remind us to grow in love each day?", "5. Hạt xanh có nhắc ta mỗi ngày lớn lên trong tình yêu không?", "5. Apakah manik hijau mengingatkan kita bertumbuh dalam kasih setiap hari?"), "ans": True},
                ],
                "match_pairs": [
                    {"id": "a", "left": q("📖 讀經", "📖 Scripture", "📖 Kinh Thánh", "📖 Firman"), "right": q("認識耶穌多一點", "Know Jesus a little more", "Biết Chúa Giê-xu thêm một chút", "Mengenal Yesus sedikit lebih")},
                    {"id": "b", "left": q("🙏 禱告", "🙏 Prayer", "🙏 Cầu nguyện", "🙏 Doa"), "right": q("跟天父說說話", "Talk with our Father", "Nói chuyện với Cha", "Berbicara dengan Bapa")},
                    {"id": "c", "left": q("🤝 朋友", "🤝 Friends", "🤝 Bạn bè", "🤝 Teman"), "right": q("一起學習、不孤單", "Learn together, not alone", "Cùng học, không cô đơn", "Belajar bersama, tidak sendirian")},
                    {"id": "d", "left": q("🟢 綠珠／關懷", "🟢 Green bead / Care", "🟢 Hạt xanh / Quan tâm", "🟢 Manik hijau / Peduli"), "right": q("在愛裡長大、做貼心小事", "Grow in love; do a kind little thing", "Lớn lên trong tình yêu; làm việc nhỏ dễ thương", "Tumbuh dalam kasih; lakukan hal kecil yang manis")},
                ],
                "action": q(
                    "今天挑一位家人或朋友，在心裡替他禱告，並幫他做一件貼心的小事。",
                    "Today pick a family member or friend, pray for them in your heart, and do one kind little thing for them.",
                    "Hôm nay chọn một người thân hoặc bạn, thầm cầu nguyện cho họ, và giúp họ một việc nhỏ dễ thương.",
                    "Hari ini pilih anggota keluarga atau teman, doakan dalam hati, dan bantu mereka satu hal kecil yang manis.",
                ),
                "reassurance": q(
                    "💛 長大需要時間，不用急。每棵小樹速度不一樣，只要每天有一點點愛與學習就很棒。你不是一個人長大。",
                    "💛 Growing takes time; no rush. Every little tree grows at its own pace; a little love and learning each day is wonderful. You do not grow alone.",
                    "💛 Lớn lên cần thời gian, đừng vội. Mỗi cây non một tốc độ; mỗi ngày một chút yêu thương và học là rất tuyệt. Con không lớn một mình.",
                    "💛 Bertumbuh butuh waktu; tidak perlu buru-buru. Setiap pohon kecil punya ritme sendiri; sedikit kasih dan belajar setiap hari sudah indah. Kamu tidak bertumbuh sendirian.",
                ),
            },
            "advance": {
                "context": q(
                    "耶穌的呼召是「來跟從我」，進入門徒生命的道路；使徒行傳 2:42 顯示新生命在教訓、團契、記念主恩與禱告中成形。門訓的核心不是把人變成資訊機器或業績工具，而是在主的話語與群體同行中被聖靈更新。",
                    "Jesus' call is 'Follow Me,' into the path of disciple life; Acts 2:42 shows new life taking shape in teaching, fellowship, remembering the Lord, and prayer. Discipleship is not turning people into information machines or performance tools, but being renewed by the Spirit in the Lord's word and community.",
                    "Lời kêu gọi của Chúa Giê-xu là 'Hãy theo ta', bước vào đường đời môn đồ; Công vụ 2:42 cho thấy đời sống mới hình thành trong sự dạy dỗ, thông công, nhớ ơn Chúa và cầu nguyện. Cốt lõi môn đồ hóa không phải biến người thành máy thông tin hay công cụ thành tích, mà là được Thánh Linh đổi mới trong Lời Chúa và cộng đồng.",
                    "Panggilan Yesus adalah 'Ikutlah Aku,' masuk ke jalan hidup murid; Kisah 2:42 menunjukkan hidup baru terbentuk dalam pengajaran, persekutuan, mengingat Tuhan, dan doa. Inti pemuridan bukan menjadikan orang mesin informasi atau alat prestasi, melainkan diperbarui Roh Kudus dalam firman Tuhan dan komunitas.",
                ),
                "ext_guard": q(
                    "外部詞條只供背景查考，需連線；初信栽培課程名稱與安排依所屬教會立場，不能取代經文與牧者審核。",
                    "External links are background only and need internet; names and plans for new-believer courses follow your church and do not replace Scripture or pastoral review.",
                    "Liên kết ngoài chỉ để tham khảo và cần mạng; tên và sắp xếp khóa chăm sóc tân tín hữu theo hội thánh, không thay thế Kinh Thánh hay mục sư thẩm định.",
                    "Tautan luar hanya latar belakang dan memerlukan internet; nama dan rencana kursus orang percaya baru mengikuti gereja dan tidak menggantikan Alkitab atau tinjauan pendeta.",
                ),
                "word_study": [
                    {
                        "term": q("καινὴ κτίσις（kainē ktisis）／新造的人", "καινὴ κτίσις (kainē ktisis) / new creation", "καινὴ κτίσις (kainē ktisis) / người dựng nên mới", "καινὴ κτίσις (kainē ktisis) / ciptaan baru"),
                        "gloss": q("在基督裡的新創造", "A new creation in Christ", "Sự dựng nên mới trong Đấng Christ", "Ciptaan baru di dalam Kristus"),
                        "note": q("林後 5:17：舊事已過，都變成新的了——是恩典的禮物與成長方向，不是入門考核條件。", "2 Cor 5:17: old things passed away; all become new—a gift of grace and a direction of growth, not an entrance exam.", "2 Cô 5:17: sự cũ đã qua, mọi sự trở nên mới—là ân điển và hướng tăng trưởng, không phải điều kiện thi đầu vào.", "2 Kor 5:17: yang lama berlalu; yang baru datang—anugerah dan arah pertumbuhan, bukan ujian masuk."),
                        "links": [
                            {"href": "https://en.wikipedia.org/wiki/New_creation_(theology)", "title": q("Wikipedia｜New creation", "Wikipedia | New creation", "Wikipedia | New creation", "Wikipedia | New creation")},
                            {"href": "https://www.blueletterbible.org/lexicon/g2537/kjv/tr/0-1/", "title": q("BLB｜G2537 kainos", "BLB | G2537 kainos", "BLB | G2537 kainos", "BLB | G2537 kainos")},
                        ],
                    },
                    {
                        "term": q("μαθητής（mathētēs）／門徒", "μαθητής (mathētēs) / disciple", "μαθητής (mathētēs) / môn đồ", "μαθητής (mathētēs) / murid"),
                        "gloss": q("學習者、跟隨者", "Learner, follower", "Người học, người theo", "Pembelajar, pengikut"),
                        "note": q("門徒生命是在真實關係裡一起學習跟隨耶穌，不是僵化背誦或組織機器。", "Disciple life means learning to follow Jesus together in real relationships—not rigid memorizing or becoming an organization machine.", "Đời môn đồ là cùng học theo Chúa Giê-xu trong mối liên hệ thật—không phải thuộc lòng cứng nhắc hay máy tổ chức.", "Hidup murid berarti belajar mengikut Yesus bersama dalam hubungan nyata—bukan hafalan kaku atau mesin organisasi."),
                        "links": [
                            {"href": "https://en.wikipedia.org/wiki/Disciple_(Christianity)", "title": q("Wikipedia｜Disciple", "Wikipedia | Disciple", "Wikipedia | Disciple", "Wikipedia | Disciple")},
                            {"href": "https://www.blueletterbible.org/lexicon/g3101/kjv/tr/0-1/", "title": q("BLB｜G3101", "BLB | G3101", "BLB | G3101", "BLB | G3101")},
                        ],
                    },
                    {
                        "term": q("κοινωνία（koinōnia）／團契相交", "κοινωνία (koinōnia) / fellowship", "κοινωνία (koinōnia) / sự thông công", "κοινωνία (koinōnia) / persekutuan"),
                        "gloss": q("分享、相交、共同參與", "Sharing, communion, joint participation", "Chia sẻ, thông công, cùng tham dự", "Berbagi, persekutuan, ikut serta bersama"),
                        "note": q("初代教會在教訓、交接、擘餅、祈禱中成形；留下來的關鍵常是朋友與同行。", "The early church took shape in teaching, fellowship, breaking bread, and prayer; people often stay because of friends who walk with them.", "Hội thánh ban đầu hình thành trong sự dạy dỗ, thông công, bẻ bánh và cầu nguyện; người ta thường ở lại vì có bạn đồng hành.", "Gereja mula-mula terbentuk dalam pengajaran, persekutuan, memecahkan roti, dan doa; orang sering bertahan karena teman seperjalanan."),
                        "links": [
                            {"href": "https://en.wikipedia.org/wiki/Koinonia", "title": q("Wikipedia｜Koinonia", "Wikipedia | Koinonia", "Wikipedia | Koinonia", "Wikipedia | Koinonia")},
                            {"href": "https://www.blueletterbible.org/lexicon/g2842/kjv/tr/0-1/", "title": q("BLB｜G2842", "BLB | G2842", "BLB | G2842", "BLB | G2842")},
                        ],
                    },
                ],
                "tensions": [
                    {
                        "title": q("個人領受 ↔ 群體見證／門訓", "Personal Receiving <-> Community Witness / Discipleship", "Nhận Lãnh Cá Nhân <-> Làm Chứng Cộng Đồng / Môn Đồ Hóa", "Penerimaan Pribadi <-> Kesaksian Komunitas / Pemuridan"),
                        "body": q("救恩是個人真實領受，但生命成長不是孤島；群體裡的讀經、禱告與扶持能保護我們不走偏。", "Salvation is personally received, yet growth is not an island; Scripture, prayer, and support in community protect us from drifting.", "Cứu rỗi là nhận lãnh cá nhân thật, nhưng tăng trưởng không phải ốc đảo; Kinh Thánh, cầu nguyện và nâng đỡ trong cộng đồng giữ ta khỏi lệch hướng.", "Keselamatan diterima secara pribadi, namun pertumbuhan bukan pulau; Firman, doa, dan sokongan komunitas menjaga kita dari menyimpang."),
                    },
                    {
                        "title": q("恩典中的自由成長 ↔ 門訓的委身操練", "Free Growth in Grace <-> Committed Discipleship Habits", "Tăng Trưởng Tự Do Trong Ân Điển <-> Luyện Tập Cam Kết Môn Đồ", "Pertumbuhan Bebas dalam Anugerah <-> Latihan Komitmen Pemuridan"),
                        "body": q("新生命是恩典禮物，不是咬牙換來的；恩典也邀請健康節奏，而不是冷冰冰的考核或 KPI。", "New life is a gift of grace, not earned by gritted teeth; grace also invites healthy rhythms—not icy exams or KPIs.", "Đời sống mới là quà ân điển, không đổi bằng nghiến răng; ân điển cũng mời nhịp lành mạnh—không phải kỳ thi lạnh lẽo hay KPI.", "Hidup baru adalah anugerah, bukan hasil mengertakkan gigi; anugerah juga mengundang ritme sehat—bukan ujian dingin atau KPI."),
                    },
                ],
                "source_notes": [
                    {
                        "title": q("新造的人：七個改變", "New Creation: Seven Changes", "Người Dựng Nên Mới: Bảy Thay Đổi", "Ciptaan Baru: Tujuh Perubahan"),
                        "body": q("拒絕偶像→真神；謊言→真理；苦毒→饒恕；悖逆→順服；驕傲→謙卑；惡習→自由；咒詛→感謝。這是成長方向，不是入門條件。", "Idols→true God; lies→truth; bitterness→forgiveness; rebellion→obedience; pride→humility; bad habits→freedom; cursing→thanksgiving. These are directions of growth, not entrance conditions.", "Thần tượng→Đức Chúa Trời thật; dối→chân lý; cay đắng→tha thứ; bội nghịch→vâng phục; kiêu ngạo→khiêm nhường; thói xấu→tự do; rủa sả→cảm tạ. Đây là hướng tăng trưởng, không phải điều kiện đầu vào.", "Berhala→Allah yang benar; dusta→kebenaran; kepahitan→pengampunan; pemberontakan→ketaatan; kesombongan→kerendahan hati; kebiasaan buruk→kebebasan; kutuk→syukur. Ini arah pertumbuhan, bukan syarat masuk."),
                    },
                    {
                        "title": q("福音轉化四觀", "Four Views Transformed by the Gospel", "Bốn Quan Điểm Được Tin Lành Đổi Mới", "Empat Pandangan Diubah Injil"),
                        "body": q("世界觀：從只看地上到看見天上；人生觀：從自我到以神為中心；價值觀：從金錢掛帥到愛神愛人；生死觀：從滅亡到永生。", "Worldview: from earth-only to heaven in view; life-view: from self to God-centered; values: from money-first to loving God and people; life-and-death: from destruction to eternal life.", "Thế giới quan: từ chỉ thấy đất đến thấy trời; nhân sinh quan: từ cái tôi đến lấy Chúa làm trung tâm; giá trị: từ tiền bạc đến yêu Chúa yêu người; sống chết: từ hư mất đến sự sống đời đời.", "Pandangan dunia: dari hanya bumi ke surga terlihat; pandangan hidup: dari diri ke berpusat pada Allah; nilai: dari uang dulu ke mengasihi Allah dan orang; hidup-mati: dari kebinasaan ke hidup kekal."),
                    },
                    {
                        "title": q("恩典的途徑與試探", "Means of Grace and Temptation", "Các Đường Ân Điển Và Cám Dỗ", "Sarana Anugerah dan Pencobaan"),
                        "body": q("禱告、聖經、團契、禁食、聖餐是經歷恩典的管道，不是累積功德。試探≠犯罪（來 4:15）；向試探讓步才是犯罪，跌倒後有約一 1:9。", "Prayer, Scripture, fellowship, fasting, and the Lord's Supper are channels to experience grace, not merit banks. Temptation ≠ sin (Heb 4:15); yielding is sin, and 1 John 1:9 meets us after a fall.", "Cầu nguyện, Kinh Thánh, thông công, kiêng ăn, Tiệc Thánh là đường trải nghiệm ân điển, không phải ngân hàng công đức. Cám dỗ ≠ tội (Hê 4:15); nhượng bộ mới là tội, và 1 Giăng 1:9 đón sau khi vấp.", "Doa, Firman, persekutuan, puasa, dan Perjamuan adalah saluran mengalami anugerah, bukan bank jasa. Pencobaan ≠ dosa (Ibr 4:15); menyerah barulah dosa, dan 1 Yohanes 1:9 menanti setelah jatuh."),
                    },
                ],
                "god_views": [
                    {"w": q("信完幾堂課就畢業了", "Finishing a few classes means I graduated", "Học xong vài buổi là tốt nghiệp", "Selesai beberapa kelas berarti aku lulus"), "t": q("領受救恩是起點；新生活才剛開始", "Receiving salvation is the start; new life has just begun", "Nhận cứu rỗi là khởi đầu; đời sống mới mới bắt đầu", "Menerima keselamatan adalah awal; hidup baru baru dimulai")},
                    {"w": q("門訓＝業績 KPI", "Discipleship = KPI scores", "Môn đồ hóa = điểm KPI", "Pemuridan = skor KPI"), "t": q("門訓＝溫柔陪伴與忠心交託", "Discipleship = gentle companionship and faithful entrusting", "Môn đồ hóa = đồng hành dịu dàng và giao phó trung thành", "Pemuridan = pendampingan lembut dan mempercayakan dengan setia")},
                    {"w": q("忙就代表失敗", "Being busy means I failed", "Bận là thất bại", "Sibuk berarti gagal"), "t": q("一句短禱告也好；節奏可一起調整", "A short prayer still counts; rhythms can be adjusted together", "Một lời cầu nguyện ngắn vẫn quý; nhịp có thể cùng điều chỉnh", "Doa singkat tetap berharga; ritme bisa disesuaikan bersama")},
                    {"w": q("有試探＝沒得救", "Temptation means I am not saved", "Có cám dỗ = chưa được cứu", "Pencobaan berarti belum diselamatkan"), "t": q("試探≠犯罪；確據建立在神的話", "Temptation ≠ sin; assurance rests on God's word", "Cám dỗ ≠ tội; sự chắc chắn dựa trên Lời Chúa", "Pencobaan ≠ dosa; kepastian bertumpu pada firman")},
                ],
                "reflection_qs": [
                    q("對照使徒行傳 2:42，今天教會與小組的門訓最容易忽略哪一環（教訓、團契、記念主恩、禱告）？為什麼？", "Looking at Acts 2:42, which part of discipleship (teaching, fellowship, remembering the Lord, prayer) is easiest for churches and groups to neglect today, and why?", "Đối chiếu Công vụ 2:42, hội thánh và nhóm hôm nay dễ bỏ qua khâu môn đồ hóa nào (dạy dỗ, thông công, nhớ ơn Chúa, cầu nguyện)? Vì sao?", "Melihat Kisah 2:42, bagian pemuridan mana (pengajaran, persekutuan, mengingat Tuhan, doa) yang paling mudah diabaikan gereja dan kelompok hari ini, dan mengapa?"),
                    q("陪伴初信者時，如何拿捏「溫柔不施壓」與「建立穩定屬靈習慣」？", "When walking with a new believer, how do you hold 'gentle, no pressure' together with 'building steady spiritual habits'?", "Khi đồng hành tân tín hữu, làm sao giữ 'dịu dàng không gây áp lực' cùng với 'xây thói quen thuộc linh ổn định'?", "Saat mendampingi orang percaya baru, bagaimana menyeimbangkan 'lembut tanpa tekanan' dengan 'membangun kebiasaan rohani yang stabil'?"),
                    q("為什麼「新生活與門訓」自然成為從 T1 走向 T2（回應天父）的橋樑？", "Why does 'New Life and Discipleship' naturally bridge from T1 toward T2 (responding to the Father)?", "Vì sao 'Đời sống mới và môn đồ hóa' tự nhiên trở thành cầu từ T1 sang T2 (đáp ứng Cha)?", "Mengapa 'Hidup Baru dan Pemuridan' secara alami menjadi jembatan dari T1 menuju T2 (menanggapi Bapa)?"),
                ],
            },
            "appendix": {
                "child_facilitation": q(
                    "🧒 先說小樹苗，再玩發芽長高與綠珠集星；不問「你傳了幾個」，不比較誰長得快。",
                    "🧒 Tell the little-tree story first, then play grow-tall and green-bead stars; never ask 'How many did you tell?' or compare who grew faster.",
                    "🧒 Kể chuyện cây non trước, rồi chơi nảy mầm và sao hạt xanh; không hỏi 'con đã nói với mấy người?', không so ai lớn nhanh.",
                    "🧒 Ceritakan pohon kecil dulu, lalu main tumbuh tinggi dan bintang manik hijau; jangan bertanya 'sudah bilang ke berapa orang?' atau membandingkan siapa tumbuh lebih cepat.",
                ),
                "schedule": [
                    q("00–05' 暖身：回顧 T1 走過的路，看過橋終點→新生活畫面。", "00-05' Warm-up: review the T1 path; look at the bridge end → new-life picture.", "00-05' Khởi động: ôn đường T1; xem hình cuối cầu → đời sống mới.", "00-05' Pemanasan: tinjau jalur T1; lihat gambar ujung jembatan → hidup baru."),
                    q("05–15' 共讀：領受救恩是起點；圈出最有感的一句。", "05-15' Read together: receiving salvation is the start; circle the sentence that speaks most.", "05-15' Cùng đọc: nhận cứu rỗi là khởi đầu; khoanh câu chạm lòng nhất.", "05-15' Baca bersama: menerima keselamatan adalah awal; lingkari kalimat yang paling menyentuh."),
                    q("15–25' 低壓分享：走完 T1 哪裡最有共鳴？接下來想為誰禱告？", "15-25' Low-pressure sharing: what resonated most after T1? Whom do you want to pray for next?", "15-25' Chia sẻ nhẹ: sau T1 điều gì chạm nhất? Bạn muốn cầu nguyện cho ai tiếp?", "15-25' Berbagi santai: apa yang paling resonan setelah T1? Siapa yang ingin kau doakan berikutnya?"),
                    q("25–35' 四拍一小步＋結業禱告；記下跟進重點。", "25-35' One small four-beat step + closing prayer; note follow-up points.", "25-35' Một bước nhỏ bốn nhịp + lời cầu nguyện kết; ghi điểm theo dõi.", "25-35' Satu langkah kecil empat ketukan + doa penutup; catat poin tindak lanjut."),
                ],
                "worship_guide": q(
                    "⛪ 主日敬拜對照：祝福差遣。請學員想一件這一週要實踐的小事；並問一位同工「我可以參加哪個小組？」小組與栽培課程名稱依所屬教會立場與程序。詩歌只列歌名。",
                    "⛪ Sunday Worship Map: Benediction and Sending. Invite learners to name one small practice for the week, and ask a coworker, 'Which group can I join?' Group and nurture-course names follow your church's position and order. List hymn titles only.",
                    "⛪ Đối chiếu thờ phượng: Chúc phước sai phái. Mời học viên nêu một việc nhỏ tuần này; hỏi một đồng công 'Tôi có thể tham gia nhóm nào?' Tên nhóm và khóa chăm sóc theo lập trường và chương trình hội thánh. Chỉ ghi tên thánh ca.",
                    "⛪ Peta ibadah: Berkat dan Pengutusan. Undang peserta menyebut satu praktik kecil minggu ini; tanya seorang rekan 'Kelompok mana yang bisa kuhubungi?' Nama kelompok dan kursus mengikuti pandangan dan tata gereja. Cantumkan judul lagu saja.",
                ),
                "props": q(
                    "道具：過橋終點圖、四拍打卡卡、屬靈生日卡紙筆、確據四件事小卡、綠珠或綠紙；不需要業績統計表。",
                    "Props: bridge-end picture, four-beat check cards, spiritual birthday card paper and pen, four-assurance mini cards, green bead or green paper; no performance tally sheets.",
                    "Đạo cụ: hình cuối cầu, thẻ đánh dấu bốn nhịp, giấy bút thiệp sinh nhật thuộc linh, thẻ bốn điều chắc chắn, hạt xanh hoặc giấy xanh; không cần bảng thống kê thành tích.",
                    "Alat: gambar ujung jembatan, kartu empat ketukan, kertas pena kartu ulang tahun rohani, kartu empat kepastian, manik hijau atau kertas hijau; tanpa lembar hitungan prestasi.",
                ),
                "follow_up_tools": [
                    q(
                        "📞 柔化跟進節奏：決志後一天內一通電話或訊息；一週內邀請進入合適小組，最好有一位固定陪伴同工；之後接上教會現有初信栽培。對方暫時不方便時，留下「隨時可以找我」即可。",
                        "📞 Softened follow-up rhythm: within a day after responding, a call or message; within a week, invite into a fitting group with a steady companion if possible; then connect to your church's existing nurture path. If timing is hard, simply leave 'You can find me anytime.'",
                        "📞 Nhịp theo dõi dịu dàng: trong một ngày sau khi đáp ứng, một cuộc gọi hoặc tin nhắn; trong một tuần, mời vào nhóm phù hợp, tốt nhất có một đồng công đồng hành cố định; sau đó nối với khóa chăm sóc sẵn có của hội thánh. Nếu họ tạm chưa tiện, để lại 'lúc nào cũng tìm được tôi' là đủ.",
                        "📞 Ritme tindak lanjut yang lembut: dalam sehari setelah merespons, satu telepon atau pesan; dalam seminggu, undang ke kelompok yang cocok, idealnya ada seorang rekan pendamping tetap; lalu sambungkan ke jalur pemuridan gereja yang ada. Jika belum nyaman, cukup tinggalkan 'Kamu bisa mencariku kapan saja.'",
                    ),
                    q(
                        "🎂 屬靈生日卡：寫上名字、記念日期與約 1:12，由帶組同工簽名送給他。",
                        "🎂 Spiritual birthday card: write the name, remembrance date, and John 1:12; a group leader signs and gives it.",
                        "🎂 Thiệp sinh nhật thuộc linh: ghi tên, ngày kỷ niệm và Giăng 1:12; đồng công dẫn nhóm ký và tặng.",
                        "🎂 Kartu ulang tahun rohani: tulis nama, tanggal dikenang, dan Yohanes 1:12; pemimpin kelompok menandatangani dan memberikannya.",
                    ),
                    q(
                        "🤝 配對原則：陪伴同工盡量同性別、年齡相近、住得近，減少誤會，也比較容易常見面。",
                        "🤝 Pairing principle: companions preferably same gender, similar age, and nearby—fewer misunderstandings and easier to meet often.",
                        "🤝 Nguyên tắc ghép đôi: đồng công đồng hành nên cùng giới tính, gần tuổi, ở gần—ít hiểu lầm, dễ gặp thường xuyên hơn.",
                        "🤝 Prinsip pasangan: pendamping sebaiknya sejenis kelamin, usia sebaya, dan tinggal dekat—lebih sedikit salah paham dan lebih mudah sering bertemu.",
                    ),
                ],
                "sticking_points": [
                    {
                        "q": q("卡點 A：「上完課好像要開始做門徒、帶人，我還沒準備好。」", "Sticking Point A: 'After class it feels like I must start making disciples and leading people, but I am not ready.'", "Điểm nghẽn A: 'Học xong cứ như phải bắt đầu làm môn đồ, dẫn người, mà tôi chưa sẵn sàng.'", "Kendala A: 'Setelah kelas seolah aku harus mulai memuridkan dan membawa orang, padahal belum siap.'"),
                        "a": q("走完 T1 不是要你馬上變成滿分老師。新生活是一步一步長大；你還在學習、還在被陪伴，只要願意穩穩走、關心身邊的人，就已經在路上了。", "Finishing T1 does not mean becoming a perfect teacher overnight. New life grows step by step; you are still learning and being walked with. Willing to walk steadily and care for people nearby already means you are on the way.", "Hoàn thành T1 không đòi bạn lập tức thành giáo viên điểm tuyệt đối. Đời sống mới lớn từng bước; bạn vẫn đang học và được đồng hành. Chỉ cần sẵn lòng đi vững và quan tâm người bên cạnh là đã ở trên đường rồi.", "Menyelesaikan T1 tidak menuntutmu jadi guru sempurna semalam. Hidup baru tumbuh selangkah demi selangkah; kamu masih belajar dan didampingi. Mau berjalan mantap dan peduli orang di sekitar sudah berarti kamu di jalan."),
                    },
                    {
                        "q": q("卡點 B：「工作很忙，怕做不到規律讀經禱告，會有罪惡感。」", "Sticking Point B: 'Work is busy; I fear I cannot keep regular Scripture and prayer, and then I feel guilty.'", "Điểm nghẽn B: 'Công việc bận, sợ không giữ được đọc Kinh cầu nguyện đều, rồi mang tội lỗi cảm.'", "Kendala B: 'Pekerjaan sibuk; aku takut tidak mampu Firman dan doa yang teratur, lalu merasa bersalah.'"),
                        "a": q("屬靈習慣是幫助我們親近神，不是打擊你的鞭子。忙到沒時間長篇時，一句短禱告、幾節經文也可以；節奏卡住，一起調整就好。", "Spiritual habits help us draw near to God; they are not a whip. When there is no time for long sessions, a short prayer and a few verses still count; if the rhythm sticks, we adjust together.", "Thói quen thuộc linh giúp đến gần Chúa, không phải roi. Khi bận không có giờ dài, một lời cầu nguyện ngắn và vài câu Kinh vẫn quý; nhịp kẹt thì cùng điều chỉnh.", "Kebiasaan rohani menolong mendekat kepada Allah, bukan cambuk. Saat sibuk tanpa waktu panjang, doa singkat dan beberapa ayat tetap berharga; jika ritme macet, kita sesuaikan bersama."),
                    },
                    {
                        "q": q("卡點 C：「我比較內向，參加小組壓力很大。」", "Sticking Point C: 'I am more introverted; joining a group feels very stressful.'", "Điểm nghẽn C: 'Tôi hướng nội, tham gia nhóm rất áp lực.'", "Kendala C: 'Aku lebih introvert; ikut kelompok terasa sangat menekan.'"),
                        "a": q("沒關係，可以先從一對一陪伴開始，或先來小組坐著聽就好。群體是來幫助你的，不是要你表演。", "That is fine. You may begin with one-to-one companionship, or simply sit and listen in the group first. Community is here to help you, not to make you perform.", "Không sao. Có thể bắt đầu bằng đồng hành một-một, hoặc đến nhóm ngồi nghe trước. Cộng đồng để giúp bạn, không phải để bạn trình diễn.", "Tidak apa-apa. Boleh mulai dengan pendampingan satu-satu, atau duduk mendengar di kelompok dulu. Komunitas ada untuk menolongmu, bukan membuatmu tampil."),
                    },
                    {
                        "q": q("卡點 D：學員主動講出很重的過往（例如受虐、成癮）時怎麼接？", "Sticking Point D: How to respond when a learner voluntarily shares a heavy past (such as abuse or addiction)?", "Điểm nghẽn D: Khi học viên tự chia sẻ quá khứ nặng nề (như bị xâm hại, nghiện), đáp thế nào?", "Kendala D: Bagaimana menanggapi saat peserta menceritakan masa lalu yang berat (misalnya kekerasan atau kecanduan)?"),
                        "a": q("說：「謝謝你這麼信任地把這麼重的經歷說出來。走進新生活不代表過去的痛必須被假裝忘記；我們先一起在主面前安靜、被神接住。」不追問細節。", "Say: 'Thank you for trusting us with something so heavy. Entering new life does not mean past pain must be pretended away; let us first be quiet before the Lord and be held by God.' Do not ask for details.", "Nói: 'Cảm ơn bạn đã tin tưởng kể trải nghiệm nặng nề. Bước vào đời sống mới không có nghĩa nỗi đau cũ phải bị giả vờ quên; trước hết hãy cùng yên lặng trước Chúa và được Đức Chúa Trời đỡ lấy.' Không gặng hỏi chi tiết.", "Katakan: 'Terima kasih sudah mempercayai kami dengan pengalaman yang berat. Masuk hidup baru tidak berarti rasa sakit lama harus pura-pura dilupakan; mari tenang di hadapan Tuhan dan didekap Allah.' Jangan menanyakan rincian."),
                    },
                ],
                "excuses": [
                    {"q": q("1. 上完課就畢業了，不用再學。", "1. After class I graduated; no more learning needed.", "1. Học xong là tốt nghiệp, không cần học nữa.", "1. Setelah kelas aku lulus; tidak perlu belajar lagi."), "a": q("領受救恩是起點；新生活四拍才剛開始陪你長大。", "Receiving salvation is the start; the four beats of new life have just begun to walk with your growth.", "Nhận cứu rỗi là khởi đầu; bốn nhịp đời sống mới mới bắt đầu đồng hành để bạn lớn lên.", "Menerima keselamatan adalah awal; empat ketukan hidup baru baru mulai menemani pertumbuhanmu.")},
                    {"q": q("2. 門訓聽起來好嚴格，我一定做不到。", "2. Discipleship sounds so strict; I could never do it.", "2. Môn đồ hóa nghe nghiêm quá, tôi chắc không làm nổi.", "2. Pemuridan terdengar ketat sekali; aku pasti tidak mampu."), "a": q("門訓是溫柔陪伴，不是考核；每週一小步，忙碌時短禱告也好。", "Discipleship is gentle companionship, not an exam; one small step a week, and a short prayer on busy days still counts.", "Môn đồ hóa là đồng hành dịu dàng, không phải kỳ thi; mỗi tuần một bước nhỏ, ngày bận lời cầu nguyện ngắn vẫn quý.", "Pemuridan adalah pendampingan lembut, bukan ujian; satu langkah kecil per minggu, dan doa singkat di hari sibuk tetap berharga.")},
                    {"q": q("3. 我比較內向，不適合小組。", "3. I am introverted; groups are not for me.", "3. Tôi hướng nội, không hợp nhóm.", "3. Aku introvert; kelompok tidak cocok bagiku."), "a": q("可以先一對一或先坐著聽；群體是來幫助你，不是要你表演。", "You may begin one-to-one or simply sit and listen; community helps you; it does not demand a performance.", "Có thể bắt đầu một-một hoặc ngồi nghe trước; cộng đồng giúp bạn, không đòi trình diễn.", "Boleh mulai satu-satu atau duduk mendengar dulu; komunitas menolongmu, bukan menuntut penampilan.")},
                    {"q": q("4. 有試探就代表我沒有真的信。", "4. Temptation means I never truly believed.", "4. Có cám dỗ nghĩa là tôi chưa tin thật.", "4. Pencobaan berarti aku belum sungguh percaya."), "a": q("試探不等於犯罪；確據建立在神的話，跌倒後仍可認罪蒙赦免。", "Temptation is not the same as sin; assurance rests on God's word, and after a fall we may still confess and be forgiven.", "Cám dỗ không đồng nghĩa tội; sự chắc chắn dựa trên Lời Chúa, và sau khi vấp vẫn có thể xưng tội được tha.", "Pencobaan bukan dosa; kepastian bertumpu pada firman, dan setelah jatuh kita masih dapat mengaku dan diampuni.")},
                ],
                "do_not_use_redbox": q(
                    "🛡️ 刻意不採用：① 不把門訓變成業績排名、打卡考核或屬靈優越感；② 不比較誰帶了幾個人、誰出席率最高；③ 原教材三福／八課行政流程只作教會同工參考，不在初信者課堂講解；④ 跟進紀錄依教會流程保存，不公開個資；⑤ 小組與栽培課程依所屬教會立場與程序。",
                    "🛡️ Do Not Use: (1) Never turn discipleship into rankings, check-in exams, or spiritual superiority; (2) no comparing who led more people or who attended most; (3) source admin flows for methods/courses are for church coworkers only, not new-believer class; (4) follow-up records stay in church process—no public personal data; (5) groups and nurture courses follow your church's position and order.",
                    "🛡️ Không sử dụng: (1) Không biến môn đồ hóa thành xếp hạng, điểm danh thi cử hay cảm giác hơn người; (2) không so ai dẫn nhiều người hơn hay ai chuyên cần hơn; (3) quy trình hành chính trong giáo trình gốc chỉ cho đồng công hội thánh, không giảng trong lớp tân tín hữu; (4) hồ sơ theo dõi giữ theo quy trình hội thánh—không công khai thông tin cá nhân; (5) nhóm và khóa chăm sóc theo lập trường và chương trình hội thánh.",
                    "🛡️ Jangan gunakan: (1) Jangan menjadikan pemuridan peringkat, ujian absensi, atau superioritas rohani; (2) tanpa membandingkan siapa membawa lebih banyak atau siapa paling hadir; (3) alur administrasi bahan asli hanya untuk rekan gereja, tidak diajarkan di kelas orang percaya baru; (4) catatan tindak lanjut tetap dalam proses gereja—tanpa membuka data pribadi; (5) kelompok dan kursus mengikuti pandangan dan tata gereja.",
                ),
                "safety_lines": [
                    q(
                        "① 先接住、不追問、會後轉介：若學員分享受虐、成癮或其他沉重創傷，不在現場逼問細節，也不用「只要信就沒事」帶過；先溫柔接住，會後依教會流程轉介合適的牧者或心理、諮商、社工資源。",
                        "1. Receive, do not probe, refer afterward: if a learner shares abuse, addiction, or other heavy trauma, do not press for details or dismiss it with 'just believe and it will be fine'; receive gently first, then refer afterward to a suitable pastor or counseling, mental health, or social work resource.",
                        "1. Đón nhận, không gặng hỏi, chuyển tuyến sau buổi: nếu học viên chia sẻ bị xâm hại, nghiện hoặc tổn thương nặng khác, không ép hỏi chi tiết, không nói qua loa 'chỉ cần tin là ổn'; đón nhận dịu dàng trước, sau đó chuyển đến mục sư hoặc chuyên gia tâm lý, tham vấn, công tác xã hội phù hợp.",
                        "1. Terima, jangan mengorek, rujuk setelah kelas: jika peserta berbagi kekerasan, kecanduan, atau trauma berat lain, jangan menekan rincian atau menyepelekan dengan 'asal percaya pasti baik'; terima dengan lembut dulu, lalu rujuk setelah kelas kepada gembala atau tenaga konseling, psikologi, atau pekerja sosial yang sesuai.",
                    ),
                    q(
                        "② 危機情況不等會後：若學員透露未成年人受虐，或出現明確的自傷／自殺念頭與危險訊號，立即啟動教牧緊急關懷，並聯繫合適的保護或專業求助管道。",
                        "2. Crisis does not wait: if a learner discloses abuse of a minor or shows explicit self-harm or suicidal thoughts and danger signs, activate pastoral emergency care at once and contact appropriate protection or professional help channels.",
                        "2. Khủng hoảng không chờ hết buổi: nếu học viên tiết lộ trẻ vị thành niên bị xâm hại, hoặc có ý nghĩ tự hại/tự tử và dấu hiệu nguy hiểm rõ ràng, lập tức kích hoạt chăm sóc mục vụ khẩn cấp và liên hệ kênh bảo vệ hoặc hỗ trợ chuyên môn phù hợp.",
                        "2. Krisis tidak menunggu: jika peserta mengungkapkan kekerasan terhadap anak di bawah umur, atau muncul pikiran menyakiti diri/bunuh diri dan tanda bahaya yang jelas, segera aktifkan pendampingan pastoral darurat dan hubungi jalur perlindungan atau bantuan profesional yang sesuai.",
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
