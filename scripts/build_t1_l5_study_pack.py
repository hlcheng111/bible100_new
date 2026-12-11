# -*- coding: utf-8 -*-
"""Build bespoke 4-language lesson pack for T4-T1-L5 (Gospel Methods · Able to Share).

Pulls 100% verbatim official Scriptures directly from js/b100_canon_verses.js
(CUV Traditional / KJV / VI 1934 / ID AYT), computes SHA-256 content_hash, and writes:
  - languages/interactive/t4/packs/T4-T1-L5_study_pack.json
  - languages/interactive/t4/packs/T4-T1-L5_study_pack.js  (offline file://, zero fetch)

Run: python scripts/build_t1_l5_study_pack.py
"""
from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CANON_JS = ROOT / "js" / "b100_canon_verses.js"
OUT_DIR = ROOT / "languages" / "interactive" / "t4" / "packs"
OUT_JSON = OUT_DIR / "T4-T1-L5_study_pack.json"
OUT_JS = OUT_DIR / "T4-T1-L5_study_pack.js"

HERO = "assets/t1/T4-T1-L5_hero_notext.webp"
UNIT_ID = "T4-T1-L5"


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
    need_keys = ("45:1:16", "60:3:15", "46:15:3-4")
    for k in need_keys:
        if k not in verses:
            raise KeyError(f"Missing required canonical verse key {k} in js/b100_canon_verses.js")

    v_primary = verses["45:1:16"]
    scripture_primary = {
        "key": "45:1:16",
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
        "unit_id": UNIT_ID,
        "pillar": "P1",
        "module": "T4_四寶",
        "title": q(
            "佈道法精選／能講",
            "Gospel Methods · Able to Share",
            "Phương Pháp Chia Sẻ Tin Lành · Biết Nói",
            "Metode Injil · Sanggup Berbagi",
        ),
        "updated": "2026-12-11",
        "assets": {
            "hero_webp": HERO,
            "hero_images": {
                "default": HERO,
                "child": "assets/t1/kids/T4-T1-L5_child_story.webp",
                "advance": HERO,
            },
            "gallery": [
                "../../cn/T4/image_t1/image_t1_06.png",
                "../../cn/T4/image_t1/image_t1_05.png",
                "../../images/t4/t1/legacy/image019.jpg",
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
            "能用「以前／遇見／現在」說出一份三分鐘見證，並溫柔地用一種福音工具分享好消息。",
            "Share a three-minute testimony with Before / Meet / Now, and gently use one gospel tool to tell the good news.",
            "Kể một lời chứng ba phút bằng Trước / Gặp / Bây giờ, và dịu dàng dùng một công cụ Tin Lành để chia sẻ tin vui.",
            "Membagikan kesaksian tiga menit dengan Sebelum / Bertemu / Sekarang, serta memakai satu alat Injil dengan lembut untuk menyampaikan kabar baik.",
        ),
        "hymn_refs": [
            q("《我有一故事》", "I Love to Tell the Story", "Tôi Yêu Kể Câu Chuyện", "Aku Suka Menceritakan Kisah"),
            q("《去告訴人》", "Go Tell It on the Mountain", "Hãy Rao Trên Núi", "Beritakan di Gunung"),
            q("《奇妙救恩》", "Amazing Grace", "Ân Điển Lạ Lùng", "Anugerah yang Mengagumkan"),
        ],
        "rag_safety": {
            "canon_verse_locked": True,
            "pastor_review_required": False,
            "audience_level": "all",
            "do_not_teach_boundary": q(
                "不統計決志數字、不恐嚇、不辯論取勝；對方信不信交託給神；遇沉重創傷先接住、會後轉介。",
                "No counting decisions, no fear tactics, no winning debates; leave belief to God; receive heavy trauma first and refer afterward.",
                "Không đếm số quyết định, không hù dọa, không thắng tranh luận; để việc tin cho Đức Chúa Trời; gặp tổn thương nặng thì đón nhận trước và chuyển tuyến sau.",
                "Tanpa menghitung keputusan, tanpa menakut-nakuti, tanpa menang debat; serahkan kepercayaan kepada Allah; trauma berat diterima dulu lalu dirujuk setelah kelas.",
            ),
        },
        "slides": [
            {
                "slide_no": 1,
                "layout": "hero",
                "title": q("佈道法精選／能講", "Gospel Methods · Able to Share", "Phương Pháp Chia Sẻ Tin Lành · Biết Nói", "Metode Injil · Sanggup Berbagi"),
                "bullets": {
                    "zh-Hant": ["分享好消息，不是推銷", "也不是辯論賽"],
                    "en": ["Sharing good news, not selling", "And not a debate contest"],
                    "vi": ["Chia sẻ tin vui, không bán hàng", "Cũng không phải cuộc tranh luận"],
                    "id": ["Berbagi kabar baik, bukan menjual", "Dan bukan lomba debat"],
                },
                "speaker_note": q(
                    "用「推薦一家好店」的畫面開場：溫柔分享，不拿大聲公逼人。",
                    "Open with recommending a helpful shop: share gently; never shout people into buying.",
                    "Mở bằng hình ảnh giới thiệu một quán tốt: chia sẻ dịu dàng, không dùng loa ép người.",
                    "Buka dengan gambaran merekomendasikan toko yang menolong: berbagi lembut, jangan memaksa dengan pengeras suara.",
                ),
            },
            {
                "slide_no": 2,
                "layout": "content",
                "title": q("三分鐘見證三段", "Three-Minute Testimony in Three Parts", "Lời Chứng Ba Phút Ba Phần", "Kesaksian Tiga Menit Tiga Bagian"),
                "bullets": {
                    "zh-Hant": ["以前：卡住的地方", "遇見：怎樣認識耶穌", "現在：盼望怎麼陪我"],
                    "en": ["Before: where I was stuck", "Meet: how I came to know Jesus", "Now: how hope walks with me"],
                    "vi": ["Trước: chỗ tôi bị kẹt", "Gặp: tôi biết Chúa Giê-xu thế nào", "Bây giờ: hy vọng đồng hành ra sao"],
                    "id": ["Sebelum: di mana aku terjebak", "Bertemu: bagaimana aku mengenal Yesus", "Sekarang: bagaimana pengharapan menemani"],
                },
                "speaker_note": q(
                    "以前約五分之二、遇見幾句話、現在約五分之三；用「我」不用「我們」。",
                    "About two-fifths before, a few sentences for meeting Jesus, about three-fifths now; use 'I,' not 'we.'",
                    "Khoảng hai phần năm phần trước, vài câu phần gặp Chúa, khoảng ba phần năm phần bây giờ; dùng 'tôi', không 'chúng tôi'.",
                    "Sekitar dua perlima sebelum, beberapa kalimat bertemu Yesus, sekitar tiga perlima sekarang; pakai 'aku,' bukan 'kami.'",
                ),
            },
            {
                "slide_no": 3,
                "layout": "content",
                "title": q("成功的見證", "A Faithful Testimony", "Lời Chứng Trung Tín", "Kesaksian yang Setia"),
                "bullets": {
                    "zh-Hant": ["靠聖靈、採取主動", "單單傳講基督", "結果交託給神"],
                    "en": ["Depend on the Spirit; take initiative", "Speak of Christ alone", "Leave the result to God"],
                    "vi": ["Nương Thánh Linh; chủ động", "Chỉ nói về Đấng Christ", "Giao kết quả cho Đức Chúa Trời"],
                    "id": ["Bersandar pada Roh; ambil inisiatif", "Hanya memberitakan Kristus", "Serahkan hasil kepada Allah"],
                },
                "speaker_note": q(
                    "對方信不信不是成敗分數；先聽再講，整段不要太長。",
                    "Whether the other person believes is not a success score; listen first, then share; keep it brief.",
                    "Người kia tin hay không không phải điểm thành bại; nghe trước rồi nói; đừng dài quá.",
                    "Apakah orang itu percaya bukan nilai keberhasilan; dengarkan dulu, lalu berbagi; jangan terlalu panjang.",
                ),
            },
            {
                "slide_no": 4,
                "layout": "content",
                "title": q("一次學一種工具", "Learn One Tool at a Time", "Một Lần Học Một Công Cụ", "Pelajari Satu Alat Sekaligus"),
                "bullets": {
                    "zh-Hant": ["十步手勢（福音橋）", "五色珠：金黑紅白綠", "四個屬靈的原則"],
                    "en": ["Ten gestures (Gospel Bridge)", "Five beads: gold black red white green", "Four Spiritual Laws"],
                    "vi": ["Mười động tác (Cầu Tin Lành)", "Năm hạt: vàng đen đỏ trắng xanh", "Bốn Nguyên Tắc Thuộc Linh"],
                    "id": ["Sepuluh gerakan (Jembatan Injil)", "Lima manik: emas hitam merah putih hijau", "Empat Hukum Rohani"],
                },
                "speaker_note": q(
                    "三套都是同一個福音的不同講法；本課先選一套練熟。",
                    "All three tell the same gospel differently; this lesson picks one and practices it well.",
                    "Cả ba đều là cùng một Tin Lành kể khác cách; bài này chọn một bộ và luyện nhuần.",
                    "Ketiganya menyampaikan Injil yang sama dengan cara berbeda; pelajaran ini memilih satu dan melatihnya baik-baik.",
                ),
            },
            {
                "slide_no": 5,
                "layout": "content",
                "title": q("溫柔、敬畏地回答", "Answer with Gentleness and Respect", "Trả Lời Với Sự Hiền Hòa Và Kính Sợ", "Menjawab dengan Lemah Lembut dan Hormat"),
                "bullets": {
                    "zh-Hant": ["常作準備，不勉強", "尊重對方的自由", "先傾聽，再分享"],
                    "en": ["Be ready, never force", "Respect the other's freedom", "Listen first, then share"],
                    "vi": ["Sẵn sàng, không ép", "Tôn trọng sự tự do của người kia", "Nghe trước, rồi chia sẻ"],
                    "id": ["Siap sedia, jangan memaksa", "Hormati kebebasan orang lain", "Dengarkan dulu, lalu berbagi"],
                },
                "speaker_note": q(
                    "讀彼前 3:15：以溫柔、敬畏的心回答；不急著辯贏。",
                    "Read 1 Peter 3:15: answer with gentleness and respect; do not rush to win the argument.",
                    "Đọc 1 Phi-e-rơ 3:15: trả lời với sự hiền hòa và kính sợ; đừng vội thắng tranh luận.",
                    "Baca 1 Petrus 3:15: jawab dengan lemah lembut dan hormat; jangan buru-buru menang debat.",
                ),
            },
        ],
        "flashcards": [
            {
                "id": "l5-fc-1",
                "verse_key": "45:1:16",
                "front": q("為什麼不以福音為恥？", "Why are we not ashamed of the gospel?", "Vì sao không hổ thẹn về Tin Lành?", "Mengapa kita tidak malu akan Injil?"),
                "back": q("這福音本是神的大能，要救一切相信的。", "The gospel is the power of God unto salvation to every one that believes.", "Tin Lành là quyền phép của Đức Chúa Trời để cứu mọi kẻ tin.", "Injil adalah kuasa Allah untuk keselamatan setiap orang yang percaya."),
            },
            {
                "id": "l5-fc-2",
                "verse_key": "60:3:15",
                "front": q("有人問心中盼望的緣由時，該怎樣回答？", "How should we answer when asked about the hope within us?", "Khi có người hỏi lý do hy vọng trong lòng, phải trả lời thế nào?", "Bagaimana kita menjawab saat ditanya tentang pengharapan dalam hati?"),
                "back": q("常作準備，以溫柔、敬畏的心回答各人。", "Be ready always to give an answer with meekness and reverence.", "Hãy sẵn sàng trả lời với sự hiền hòa và kính sợ.", "Siap sedialah memberi jawaban dengan lemah lembut dan hormat."),
            },
            {
                "id": "l5-fc-3",
                "verse_key": "46:15:3-4",
                "front": q("保羅說「最要緊」的福音核心是什麼？", "What did Paul call the most important gospel core?", "Phao-lô gọi điều 'trước hết' của Tin Lành là gì?", "Apa yang Paulus sebut sebagai inti Injil yang terpenting?"),
                "back": q("基督為我們的罪死了、埋葬了，第三天復活了。", "Christ died for our sins, was buried, and rose again the third day.", "Đấng Christ chịu chết vì tội chúng ta, bị chôn, và sống lại ngày thứ ba.", "Kristus mati untuk dosa-dosa kita, dikuburkan, dan dibangkitkan pada hari ketiga."),
            },
            {
                "id": "l5-fc-4",
                "verse_key": "45:1:16",
                "front": q("「能講」最像哪一種態度？", "Which attitude best fits 'able to share'?", "'Biết nói' giống thái độ nào nhất?", "Sikap manakah yang paling cocok dengan 'sanggup berbagi'?"),
                "back": q("像推薦一家幫到你的店：誠實、自然、尊重人；不是逼人買單。", "Like recommending a shop that helped you: honest, natural, respectful; not forcing a sale.", "Như giới thiệu quán đã giúp bạn: thành thật, tự nhiên, tôn trọng; không ép mua.", "Seperti merekomendasikan toko yang menolongmu: jujur, alami, menghormati; bukan memaksa membeli."),
            },
        ],
        "quiz": [
            {
                "id": "l5-q1",
                "verse_key": "45:1:16",
                "question": q("本課說的「能講」最貼近哪一種？", "Which best describes 'able to share' in this lesson?", "Điều nào mô tả đúng nhất 'biết nói' trong bài?", "Manakah yang paling menggambarkan 'sanggup berbagi' dalam pelajaran ini?"),
                "options": {
                    "zh-Hant": ["用大聲公逼人決志", "把好消息誠實溫柔地分享出來", "一定要辯贏對方", "統計誰帶了幾個人信主"],
                    "en": ["Forcing decisions with a loudspeaker", "Sharing the good news honestly and gently", "Winning every argument", "Counting how many people you led"],
                    "vi": ["Dùng loa ép người quyết định", "Chia sẻ tin vui cách thành thật và dịu dàng", "Nhất định thắng tranh luận", "Đếm bao nhiêu người mình dẫn tin"],
                    "id": ["Memaksa keputusan dengan pengeras suara", "Berbagi kabar baik dengan jujur dan lembut", "Harus menang setiap debat", "Menghitung berapa orang yang kamu bawa percaya"],
                },
                "answer_index": 1,
                "explanation": q("能講是把恩典裡看見的光與路，用尊重人的方式說出來。", "Able to share means telling the light and the path you saw in grace, with respect for others.", "Biết nói là kể ánh sáng và đường bạn thấy trong ân điển, với sự tôn trọng người khác.", "Sanggup berbagi berarti menceritakan terang dan jalan yang kau lihat dalam anugerah, dengan menghormati orang lain."),
            },
            {
                "id": "l5-q2",
                "verse_key": "60:3:15",
                "question": q("彼前 3:15 提醒我們用什麼心回答？", "What heart does 1 Peter 3:15 call for when we answer?", "1 Phi-e-rơ 3:15 nhắc trả lời với tấm lòng nào?", "1 Petrus 3:15 mengingatkan menjawab dengan hati seperti apa?"),
                "options": {
                    "zh-Hant": ["溫柔、敬畏", "急躁、嘲諷", "恐嚇、施壓", "比較、業績"],
                    "en": ["Gentleness and reverence", "Impatience and mockery", "Fear and pressure", "Comparison and performance"],
                    "vi": ["Hiền hòa và kính sợ", "Nóng nảy và chế nhạo", "Hù dọa và gây áp lực", "So sánh và thành tích"],
                    "id": ["Lemah lembut dan hormat", "Tergesa dan mengejek", "Menakut-nakuti dan menekan", "Membandingkan dan prestasi"],
                },
                "answer_index": 0,
                "explanation": q("常作準備，卻以溫柔、敬畏的心回答各人。", "Be ready always, yet answer everyone with gentleness and reverence.", "Hãy sẵn sàng, nhưng trả lời mọi người với sự hiền hòa và kính sợ.", "Siap sedialah, namun jawablah setiap orang dengan lemah lembut dan hormat."),
            },
            {
                "id": "l5-q3",
                "verse_key": "46:15:3-4",
                "question": q("林前 15:3–4 的福音核心少了哪一項就不完整？", "Which piece is essential to the gospel core in 1 Cor 15:3-4?", "Phần nào là then chốt trong lõi Tin Lành ở 1 Cô 15:3-4?", "Bagian mana yang esensial dalam inti Injil 1 Kor 15:3-4?"),
                "options": {
                    "zh-Hant": ["基督為我們的罪死、埋葬、第三天復活", "只談正能量與勵志", "只邀請人來教會喝茶", "只批評別人的信仰"],
                    "en": ["Christ died for our sins, was buried, and rose the third day", "Only positive vibes and motivation", "Only inviting people for tea at church", "Only criticizing other faiths"],
                    "vi": ["Đấng Christ chết vì tội ta, bị chôn, sống lại ngày thứ ba", "Chỉ nói năng lượng tích cực", "Chỉ mời người đến hội thánh uống trà", "Chỉ chỉ trích đức tin người khác"],
                    "id": ["Kristus mati karena dosa kita, dikuburkan, bangkit hari ketiga", "Hanya energi positif dan motivasi", "Hanya mengundang orang minum teh di gereja", "Hanya mengkritik iman orang lain"],
                },
                "answer_index": 0,
                "explanation": q("個人感受與邀請很好，但不能稀釋基督的死、埋葬與復活。", "Personal feelings and invitations are good, but must not dilute Christ's death, burial, and resurrection.", "Cảm nhận cá nhân và lời mời thì tốt, nhưng không được pha loãng sự chết, chôn và sống lại của Đấng Christ.", "Perasaan pribadi dan undangan itu baik, tetapi tidak boleh mencairkan kematian, penguburan, dan kebangkitan Kristus."),
            },
            {
                "id": "l5-q4",
                "verse_key": "45:1:16",
                "question": q("怎樣才算「成功的見證」？", "What counts as a faithful testimony?", "Điều gì được xem là lời chứng trung tín?", "Apa yang dihitung sebagai kesaksian yang setia?"),
                "options": {
                    "zh-Hant": ["對方當場決志才算", "靠聖靈主動傳講基督，結果交託給神", "講得越長越成功", "一定要贏過對方的問題"],
                    "en": ["Only if they decide on the spot", "Rely on the Spirit, speak of Christ, leave the result to God", "The longer the talk, the better", "You must beat every hard question"],
                    "vi": ["Chỉ khi họ quyết định ngay", "Nương Thánh Linh, nói về Đấng Christ, giao kết quả cho Chúa", "Nói càng dài càng thành công", "Phải thắng mọi câu hỏi khó"],
                    "id": ["Hanya jika mereka memutuskan di tempat", "Bersandar pada Roh, memberitakan Kristus, serahkan hasil kepada Allah", "Semakin panjang semakin berhasil", "Harus mengalahkan setiap pertanyaan sulit"],
                },
                "answer_index": 1,
                "explanation": q("對方信不信不是成績單；我們負責忠心分享與陪伴。", "Whether they believe is not a report card; we are responsible for faithful sharing and companionship.", "Họ tin hay không không phải bảng điểm; chúng ta chịu trách nhiệm chia sẻ trung tín và đồng hành.", "Apakah mereka percaya bukan rapor; kita bertanggung jawab berbagi dengan setia dan mendampingi."),
            },
        ],
        "proto_content": {
            "hero_lead": q(
                "「能講」不是變成口若懸河的演講家，也不是把人辯倒；而是把你在恩典裡看見的光與路，用誠實、自然、尊重人的方式說出來——像推薦一家真的幫到你的店。",
                "'Able to share' is not becoming a smooth speaker or defeating someone in debate; it is telling the light and path you saw in grace—honestly, naturally, respectfully—like recommending a shop that truly helped you.",
                "'Biết nói' không phải trở thành diễn giả hùng hồn hay thắng tranh luận; mà là kể ánh sáng và đường bạn thấy trong ân điển—thành thật, tự nhiên, tôn trọng—như giới thiệu một quán thật sự đã giúp bạn.",
                "'Sanggup berbagi' bukan menjadi pembicara fasih atau mengalahkan orang dalam debat; melainkan menceritakan terang dan jalan yang kau lihat dalam anugerah—jujur, alami, menghormati—seperti merekomendasikan toko yang sungguh menolongmu.",
            ),
            "worship_bridge": q(
                "⛪ 主日敬拜對應：見證分享與歡迎新朋友——會後主動問候一位新朋友，就是把好消息活出來。（依所屬教會程序）",
                "⛪ Sunday Worship Bridge: Testimony and Welcoming Newcomers—greeting a new friend after the service is living out the good news. (Follow your church's order.)",
                "⛪ Nhịp cầu thờ phượng: Làm chứng và chào bạn mới—chào hỏi một người mới sau buổi lễ chính là sống ra tin vui. (Theo chương trình hội thánh.)",
                "⛪ Jembatan ibadah: Kesaksian dan Menyambut Teman Baru—menyapa seorang teman baru setelah ibadah adalah menghidupi kabar baik. (Ikuti tata gereja.)",
            ),
            "take_home": q(
                "分享好消息，是把恩典裡的光溫柔遞給人；對方聽不聽，可以交託給神。你不必一次學完所有工具，先練熟一種就好。",
                "Sharing good news gently passes on the light of grace; whether others listen can be left with God. You need not learn every tool at once—master one first.",
                "Chia sẻ tin vui là trao dịu dàng ánh sáng ân điển; họ nghe hay không có thể giao cho Đức Chúa Trời. Không cần học hết mọi công cụ một lần—hãy nhuần một bộ trước.",
                "Berbagi kabar baik berarti menyerahkan terang anugerah dengan lembut; apakah orang mendengar dapat diserahkan kepada Allah. Tidak perlu menguasai semua alat sekaligus—kuasai satu dulu.",
            ),
            "one_action": q(
                "今天用三句話寫下或默想：以前我常卡在……；後來我認識了耶穌……；現在這份盼望……。先對自己或信任的同工練習講一遍。",
                "Today write or quietly form three sentences: Before I often got stuck in…; Then I came to know Jesus…; Now this hope… Practice once with yourself or a trusted coworker.",
                "Hôm nay viết hoặc thầm nghĩ ba câu: Trước đây tôi thường kẹt ở…; Sau đó tôi nhận biết Chúa Giê-xu…; Bây giờ hy vọng này… Hãy luyện một lần với chính mình hoặc đồng công tin cậy.",
                "Hari ini tulis atau renungkan tiga kalimat: Sebelumnya aku sering terjebak di…; Kemudian aku mengenal Yesus…; Sekarang pengharapan ini… Latih sekali dengan diri sendiri atau rekan yang dipercaya.",
            ),
            "prayer_std": q(
                "主耶穌，謝謝你把好消息放在我心裡。求你給我勇氣與溫柔，讓我先聽人說話，再誠實分享你為我做的事；結果交在你手中。阿們。",
                "Lord Jesus, thank You for putting the good news in my heart. Give me courage and gentleness to listen first, then honestly share what You have done for me; I leave the result in Your hands. Amen.",
                "Lạy Chúa Giê-xu, cảm ơn Ngài đã đặt tin vui trong lòng con. Xin ban can đảm và sự dịu dàng để con nghe trước, rồi thành thật chia sẻ điều Ngài đã làm cho con; kết quả xin giao trong tay Ngài. A-men.",
                "Tuhan Yesus, terima kasih Engkau menaruh kabar baik dalam hatiku. Berilah keberanian dan kelembutan agar aku mendengar dulu, lalu jujur membagikan apa yang Engkau lakukan bagiku; hasilnya kuserahkan ke tangan-Mu. Amin.",
            ),
            "prayer_short": q(
                "主耶穌，幫助我溫柔地分享你的好消息。阿們。",
                "Lord Jesus, help me gently share Your good news. Amen.",
                "Lạy Chúa Giê-xu, xin giúp con dịu dàng chia sẻ tin vui của Ngài. A-men.",
                "Tuhan Yesus, tolong aku berbagi kabar baik-Mu dengan lembut. Amin.",
            ),
            "testimony_builder": {
                "storage_key": "b100_l5_testimony",
                "intro": q(
                    "用「以前／遇見／現在」寫一份約三分鐘的見證。不需要完美；誠實、簡短、用「我」來說就好。",
                    "Write a roughly three-minute testimony with Before / Meet / Now. It need not be perfect—honest, short, and in the first person is enough.",
                    "Viết lời chứng khoảng ba phút với Trước / Gặp / Bây giờ. Không cần hoàn hảo—thành thật, ngắn, dùng 'tôi' là đủ.",
                    "Tulis kesaksian sekitar tiga menit dengan Sebelum / Bertemu / Sekarang. Tidak perlu sempurna—jujur, singkat, dan pakai 'aku' sudah cukup.",
                ),
                "parts": [
                    {
                        "id": "before",
                        "label": q("以前（約五分之二）", "Before (about 2/5)", "Trước đây (khoảng 2/5)", "Sebelum (sekitar 2/5)"),
                        "prompt": q(
                            "那時我的生活、想法、卡住的地方是什麼？舉一個具體例子。",
                            "What was my life, thinking, or stuck place like then? Give one concrete example.",
                            "Lúc ấy đời sống, suy nghĩ, chỗ kẹt của tôi là gì? Hãy nêu một ví dụ cụ thể.",
                            "Bagaimana hidup, pikiran, atau tempat terjebakku saat itu? Berikan satu contoh konkret.",
                        ),
                        "gentle_examples": [
                            q("以前我常覺得自己要靠表現才被接納。", "Before, I often felt I had to perform to be accepted.", "Trước đây tôi thường cảm thấy phải thể hiện mới được chấp nhận.", "Dulu aku sering merasa harus tampil hebat agar diterima."),
                            q("以前我遇到壓力就容易鑽牛角尖、很孤單。", "Before, under pressure I easily spiraled and felt alone.", "Trước đây khi áp lực tôi dễ nghĩ quanh quẩn và thấy cô đơn.", "Dulu saat tertekan aku mudah berpikir berputar dan merasa sendiri."),
                        ],
                    },
                    {
                        "id": "meet",
                        "label": q("遇見（幾句話）", "Meet (a few sentences)", "Gặp Chúa (vài câu)", "Bertemu (beberapa kalimat)"),
                        "prompt": q(
                            "我第一次怎麼聽到耶穌？是什麼讓我願意相信？",
                            "How did I first hear about Jesus? What made me willing to believe?",
                            "Lần đầu tôi nghe về Chúa Giê-xu thế nào? Điều gì khiến tôi sẵn lòng tin?",
                            "Bagaimana aku pertama kali mendengar tentang Yesus? Apa yang membuatku mau percaya?",
                        ),
                        "gentle_examples": [
                            q("朋友溫柔地跟我分享約 3:16，我第一次覺得神真的愛我。", "A friend gently shared John 3:16, and I first felt that God truly loves me.", "Một người bạn dịu dàng chia sẻ Giăng 3:16, lần đầu tôi cảm thấy Đức Chúa Trời thật yêu tôi.", "Seorang teman lembut membagikan Yohanes 3:16, dan untuk pertama kalinya aku merasa Allah sungguh mengasihiku."),
                            q("在小組裡聽見「耶穌為我死而復活」，我決定把生命交給祂。", "In a small group I heard that Jesus died and rose for me, and I decided to entrust my life to Him.", "Trong nhóm nhỏ tôi nghe 'Chúa Giê-xu chết và sống lại vì tôi', và quyết định giao đời mình cho Ngài.", "Di kelompok kecil aku mendengar bahwa Yesus mati dan bangkit bagiku, lalu memutuskan menyerahkan hidup kepada-Nya."),
                        ],
                    },
                    {
                        "id": "now",
                        "label": q("現在（約五分之三）", "Now (about 3/5)", "Bây giờ (khoảng 3/5)", "Sekarang (sekitar 3/5)"),
                        "prompt": q(
                            "哪些想法、態度、行動開始改變？也可以誠實說還在學習的地方。",
                            "Which thoughts, attitudes, or actions began to change? You may honestly say where you are still learning.",
                            "Những suy nghĩ, thái độ, hành động nào bắt đầu đổi? Bạn cũng có thể thành thật nói chỗ còn đang học.",
                            "Pikiran, sikap, atau tindakan mana yang mulai berubah? Kamu juga boleh jujur mengatakan bagian yang masih dipelajari.",
                        ),
                        "gentle_examples": [
                            q("現在我知道失敗不代表被丟棄，還可以回到天父面前。", "Now I know failure does not mean being discarded; I can still return to the Father.", "Bây giờ tôi biết thất bại không có nghĩa bị bỏ rơi; tôi vẫn có thể trở về với Cha.", "Sekarang aku tahu kegagalan bukan berarti dibuang; aku masih bisa kembali kepada Bapa."),
                            q("現在我還在學溫柔待人，但心裡多了一份盼望與平安。", "Now I am still learning to treat people gently, but I have more hope and peace inside.", "Bây giờ tôi vẫn đang học đối xử dịu dàng, nhưng trong lòng có thêm hy vọng và bình an.", "Sekarang aku masih belajar memperlakukan orang dengan lembut, tetapi di dalam hati ada lebih banyak pengharapan dan damai."),
                        ],
                    },
                ],
                "checklist_7": [
                    q("① 避免教會術語（如「寶血」「重生」），改用白話。", "1. Avoid church jargon (such as 'blood of Christ' or 'born again'); use plain words.", "1. Tránh thuật ngữ hội thánh (như 'huyết báu', 'tái sanh'); dùng lời giản dị.", "1. Hindari istilah gereja (seperti 'darah Kristus' atau 'lahir baru'); pakai kata biasa."),
                    q("② 不批評其他宗教、團體或別人。", "2. Do not criticize other religions, groups, or people.", "2. Không chỉ trích tôn giáo, nhóm hoặc người khác.", "2. Jangan mengkritik agama, kelompok, atau orang lain."),
                    q("③ 用「我」不用「我們」。", "3. Use 'I,' not 'we.'", "3. Dùng 'tôi', không dùng 'chúng tôi'.", "3. Pakai 'aku,' bukan 'kami.'"),
                    q("④ 不講真實姓名，保護私隱。", "4. Do not use real names; protect privacy.", "4. Không nêu tên thật; bảo vệ riêng tư.", "4. Jangan menyebut nama asli; jaga privasi."),
                    q("⑤ 不作假見證、不誇大。", "5. Do not invent or exaggerate.", "5. Không bịa đặt hay phóng đại.", "5. Jangan mengarang atau melebih-lebihkan."),
                    q("⑥ 不說教、不指責。", "6. Do not preach at people or blame them.", "6. Không giảng đạo trách móc hay đổ lỗi.", "6. Jangan menggurui atau menyalahkan."),
                    q("⑦ 不要太注重理論；多用生活故事。", "7. Do not lean too hard on theory; use life stories.", "7. Đừng quá chú trọng lý thuyết; dùng câu chuyện đời sống.", "7. Jangan terlalu menekankan teori; gunakan kisah hidup."),
                ],
                "success_line": q(
                    "成功的見證：靠著聖靈的大能，採取主動，單單傳講基督，並把結果交託給神。",
                    "A faithful testimony: by the Spirit's power, take initiative, speak of Christ alone, and leave the result with God.",
                    "Lời chứng trung tín: nhờ quyền năng Thánh Linh, chủ động, chỉ nói về Đấng Christ, và giao kết quả cho Đức Chúa Trời.",
                    "Kesaksian yang setia: oleh kuasa Roh Kudus, ambil inisiatif, memberitakan Kristus saja, dan serahkan hasil kepada Allah.",
                ),
            },
            "flip_cards": [
                {
                    "id": "l5-flip-1",
                    "front": q("分享好消息像什麼？", "What is sharing good news like?", "Chia sẻ tin vui giống điều gì?", "Berbagi kabar baik seperti apa?"),
                    "back": q("像推薦一家幫到你的店或一位好老師：誠實、自然，不拿大聲公逼人。", "Like recommending a helpful shop or a good teacher: honest and natural, without a loudspeaker forcing anyone.", "Như giới thiệu quán đã giúp bạn hoặc một thầy tốt: thành thật, tự nhiên, không dùng loa ép người.", "Seperti merekomendasikan toko yang menolong atau guru yang baik: jujur dan alami, tanpa pengeras suara yang memaksa."),
                },
                {
                    "id": "l5-flip-2",
                    "front": q("三分鐘見證三段是什麼？", "What are the three parts of a three-minute testimony?", "Ba phần của lời chứng ba phút là gì?", "Apa tiga bagian kesaksian tiga menit?"),
                    "back": q("以前（卡住的地方）→ 遇見耶穌 → 現在（盼望怎麼陪我）。", "Before (where I was stuck) → Meeting Jesus → Now (how hope walks with me).", "Trước đây (chỗ kẹt) → Gặp Chúa Giê-xu → Bây giờ (hy vọng đồng hành thế nào).", "Sebelum (tempat terjebak) → Bertemu Yesus → Sekarang (bagaimana pengharapan menemani)."),
                },
                {
                    "id": "l5-flip-3",
                    "front": q("對方不信，算我失敗嗎？", "If they do not believe, did I fail?", "Họ không tin, tôi thất bại sao?", "Jika mereka tidak percaya, apakah aku gagal?"),
                    "back": q("不算。我們負責忠心分享與陪伴；相信與否是神的工作與對方的自由。", "No. We share and walk with them faithfully; believing is God's work and their free response.", "Không. Chúng ta chịu trách nhiệm chia sẻ và đồng hành trung tín; tin hay không là việc của Đức Chúa Trời và sự tự do của họ.", "Tidak. Kita berbagi dan mendampingi dengan setia; percaya atau tidak adalah karya Allah dan kebebasan mereka."),
                },
                {
                    "id": "l5-flip-4",
                    "front": q("一次要學幾種工具？", "How many tools should I learn at once?", "Một lần nên học mấy công cụ?", "Berapa alat yang harus kupelajari sekaligus?"),
                    "back": q("一次學一種就好：十步手勢、五色珠，或四個屬靈的原則——同一個福音的不同講法。", "One at a time: ten gestures, five beads, or the Four Spiritual Laws—different ways to tell the same gospel.", "Một lần một bộ: mười động tác, năm hạt, hoặc Bốn Nguyên Tắc Thuộc Linh—cùng một Tin Lành kể khác cách.", "Satu saja: sepuluh gerakan, lima manik, atau Empat Hukum Rohani—cara berbeda menyampaikan Injil yang sama."),
                },
            ],
            "gospel_tools": [
                {
                    "id": "ten_gestures",
                    "name": q("十步手勢（福音橋）", "Ten Gestures (Gospel Bridge)", "Mười Động Tác (Cầu Tin Lành)", "Sepuluh Gerakan (Jembatan Injil)"),
                    "summary": q(
                        "用身體記住神愛、人的分離、十架橋與信而得永生。適合邊講邊做，幫助自己也幫助別人記得住。",
                        "Use the body to remember God's love, human separation, the cross bridge, and believing unto eternal life. Good for speaking while moving so you and others remember.",
                        "Dùng thân thể nhớ tình yêu Đức Chúa Trời, sự cách biệt của con người, cầu thập tự và tin để được sự sống đời đời. Phù hợp vừa nói vừa làm để nhớ lâu.",
                        "Gunakan tubuh untuk mengingat kasih Allah, keterpisahan manusia, jembatan salib, dan percaya menuju hidup kekal. Cocok dibicarakan sambil bergerak agar mudah diingat.",
                    ),
                    "steps_hint": q(
                        "左手神、右手人 → 分開與罪 → 十架架橋 → 信靠、跟隨、走向永生（詳見 L1）。",
                        "Left hand God, right hand humanity → separation and sin → cross bridge → trust, follow, walk to eternal life (see L1).",
                        "Tay trái Đức Chúa Trời, tay phải loài người → cách biệt và tội → cầu thập tự → tin cậy, theo Chúa, đi đến sự sống đời đời (xem L1).",
                        "Tangan kiri Allah, tangan kanan manusia → keterpisahan dan dosa → jembatan salib → percaya, mengikut, berjalan ke hidup kekal (lihat L1).",
                    ),
                },
                {
                    "id": "five_beads",
                    "name": q("五色珠", "Five Color Beads", "Năm Hạt Màu", "Lima Manik Warna"),
                    "summary": q(
                        "五顆珠子串成手環或項鍊，一顆一顆講同一個好消息；很適合兒童與家庭分享。",
                        "Five beads on a bracelet or necklace tell the same good news bead by bead; especially helpful with children and families.",
                        "Năm hạt xâu thành vòng tay hoặc dây chuyền, kể tin vui từng hạt; rất hợp với trẻ em và gia đình.",
                        "Lima manik pada gelang atau kalung menyampaikan kabar baik satu per satu; sangat membantu dengan anak-anak dan keluarga.",
                    ),
                    "bead_colors": [
                        {
                            "id": "gold",
                            "color": q("金", "Gold", "Vàng", "Emas"),
                            "meaning": q("天父創造美好的世界", "The Father created a beautiful world", "Cha tạo dựng thế giới tốt đẹp", "Bapa menciptakan dunia yang indah"),
                        },
                        {
                            "id": "black",
                            "color": q("黑", "Black", "Đen", "Hitam"),
                            "meaning": q("人走偏了、做錯事", "People went astray and did wrong", "Con người đi lệch và làm sai", "Manusia menyimpang dan berbuat salah"),
                        },
                        {
                            "id": "red",
                            "color": q("紅", "Red", "Đỏ", "Merah"),
                            "meaning": q("耶穌為我們流血、救我們", "Jesus shed His blood and saves us", "Chúa Giê-xu đổ huyết và cứu chúng ta", "Yesus mencurahkan darah-Nya dan menyelamatkan kita"),
                        },
                        {
                            "id": "white",
                            "color": q("白", "White", "Trắng", "Putih"),
                            "meaning": q("心被洗得乾乾淨淨", "The heart is washed clean", "Lòng được rửa sạch", "Hati dibasuh hingga bersih"),
                        },
                        {
                            "id": "green",
                            "color": q("綠", "Green", "Xanh", "Hijau"),
                            "meaning": q("每天在愛裡長大", "Growing in love every day", "Mỗi ngày lớn lên trong tình yêu", "Bertumbuh dalam kasih setiap hari"),
                        },
                    ],
                },
                {
                    "id": "four_spiritual_laws",
                    "name": q("四個屬靈的原則", "Four Spiritual Laws", "Bốn Nguyên Tắc Thuộc Linh", "Empat Hukum Rohani"),
                    "summary": q(
                        "用四句清楚的話說明：神愛你；罪使人與神隔離；耶穌是唯一的道路；我們必須親自接待祂。適合一對一安靜說明。",
                        "Four clear sentences: God loves you; sin separates people from God; Jesus is the only way; we must personally receive Him. Good for quiet one-to-one explanation.",
                        "Bốn câu rõ ràng: Đức Chúa Trời yêu bạn; tội cách biệt người với Đức Chúa Trời; Chúa Giê-xu là đường duy nhất; chúng ta phải đích thân tiếp nhận Ngài. Phù hợp giải thích riêng một-một.",
                        "Empat kalimat jelas: Allah mengasihimu; dosa memisahkan manusia dari Allah; Yesus adalah satu-satunya jalan; kita harus secara pribadi menerima Dia. Cocok untuk penjelasan pribadi satu-satu.",
                    ),
                    "laws": [
                        q("① 神愛你，並為你的生命有奇妙的計劃。", "1. God loves you and has a wonderful plan for your life.", "1. Đức Chúa Trời yêu bạn và có kế hoạch lạ lùng cho đời bạn.", "1. Allah mengasihimu dan punya rencana indah bagi hidupmu."),
                        q("② 人因罪與神隔絕，不能認識並經歷神的愛。", "2. People are separated from God by sin and cannot know or experience His love.", "2. Người bị tội cách biệt khỏi Đức Chúa Trời, không thể biết và trải nghiệm tình yêu Ngài.", "2. Manusia terpisah dari Allah karena dosa dan tidak dapat mengenal serta mengalami kasih-Nya."),
                        q("③ 耶穌基督是神為人的罪所預備的唯一救法。", "3. Jesus Christ is God's only provision for people's sin.", "3. Chúa Giê-xu Christ là cách cứu duy nhất Đức Chúa Trời chuẩn bị cho tội loài người.", "3. Yesus Kristus adalah satu-satunya jalan yang Allah sediakan bagi dosa manusia."),
                        q("④ 我們必須親自接待耶穌基督作救主與生命的主。", "4. We must personally receive Jesus Christ as Savior and Lord of life.", "4. Chúng ta phải đích thân tiếp nhận Chúa Giê-xu Christ làm Cứu Chúa và Chúa của đời sống.", "4. Kita harus secara pribadi menerima Yesus Kristus sebagai Juruselamat dan Tuhan atas hidup."),
                    ],
                },
            ],
            "highlight_cards": [
                {
                    "title": q("以前・遇見・現在", "Before · Meet · Now", "Trước · Gặp · Bây giờ", "Sebelum · Bertemu · Sekarang"),
                    "body": q("三分鐘見證三段：以前卡住的地方；怎樣遇見耶穌；現在盼望怎麼陪我。用「我」說真實故事。", "Three parts in three minutes: where I was stuck; how I met Jesus; how hope walks with me now. Tell a true story with 'I.'", "Ba phần trong ba phút: chỗ tôi từng kẹt; tôi gặp Chúa Giê-xu thế nào; hy vọng đồng hành ra sao. Kể chuyện thật bằng 'tôi'.", "Tiga bagian dalam tiga menit: di mana aku terjebak; bagaimana aku bertemu Yesus; bagaimana pengharapan menemani sekarang. Ceritakan kisah nyata dengan 'aku'."),
                },
                {
                    "title": q("先聽再講", "Listen First, Then Share", "Nghe Trước, Rồi Chia Sẻ", "Dengarkan Dulu, Lalu Berbagi"),
                    "body": q("先花幾分鐘聽對方，再分享自己的見證，最後才談福音內容；整段不要太長。", "Spend a few minutes listening first, then share your testimony, and only then the gospel content; keep the whole talk brief.", "Dành vài phút nghe trước, rồi chia sẻ lời chứng của mình, sau cùng mới nói nội dung Tin Lành; cả đoạn đừng dài.", "Luangkan beberapa menit mendengar dulu, lalu bagikan kesaksianmu, baru kemudian isi Injil; jangan biarkan seluruhnya terlalu panjang."),
                },
                {
                    "title": q("結果交託給神", "Leave the Result with God", "Giao Kết Quả Cho Đức Chúa Trời", "Serahkan Hasil kepada Allah"),
                    "body": q("靠聖靈採取主動，單單傳講基督；對方信不信不是成績單，我們負責忠心與愛。", "By the Spirit take initiative and speak of Christ alone; whether they believe is not a score—we are responsible for faithfulness and love.", "Nhờ Thánh Linh chủ động và chỉ nói về Đấng Christ; họ tin hay không không phải bảng điểm—chúng ta chịu trách nhiệm trung tín và yêu thương.", "Oleh Roh ambil inisiatif dan memberitakan Kristus saja; apakah mereka percaya bukan nilai—kita bertanggung jawab atas kesetiaan dan kasih."),
                },
            ],
            "gestures": [
                {
                    "step": 1,
                    "title": q("1. 雙手打開傾聽", "1. Open Hands to Listen", "1. Hai Tay Mở Ra Lắng Nghe", "1. Tangan Terbuka Mendengarkan"),
                    "cue": q("雙手掌心向上，身體微微前傾", "Palms up, lean slightly forward", "Ngửa hai bàn tay, hơi nghiêng người về phía trước", "Telapak menghadap atas, sedikit condong ke depan"),
                    "desc": q("先聽懂對方的處境與心聲，不急著打斷。", "First hear the other's situation and heart; do not rush to interrupt.", "Trước hết nghe hoàn cảnh và tấm lòng của họ; đừng vội cắt lời.", "Dengarkan dulu situasi dan hati orang lain; jangan buru-buru memotong."),
                },
                {
                    "step": 2,
                    "title": q("2. 捧燈分享", "2. Hold a Lamp and Share", "2. Bưng Đèn Chia Sẻ", "2. Memegang Lampu dan Berbagi"),
                    "cue": q("雙手在胸前，像捧著一盞溫暖的燈", "Both hands at the chest, as if holding a warm lamp", "Hai tay trước ngực như bưng một ngọn đèn ấm", "Kedua tangan di dada seperti memegang lampu yang hangat"),
                    "desc": q("把你在恩典裡看見的光，溫柔遞給在乎的人。", "Gently pass on the light you saw in grace to someone you care about.", "Dịu dàng trao ánh sáng bạn thấy trong ân điển cho người bạn quan tâm.", "Dengan lembut serahkan terang yang kau lihat dalam anugerah kepada orang yang kau pedulikan."),
                },
                {
                    "step": 3,
                    "title": q("3. 指前方的路", "3. Point to the Path Ahead", "3. Chỉ Con Đường Phía Trước", "3. Menunjuk Jalan di Depan"),
                    "cue": q("一手輕輕指向前方", "One hand gently points forward", "Một tay chỉ nhẹ về phía trước", "Satu tangan menunjuk lembut ke depan"),
                    "desc": q("這是我走過、覺得很有幫助的一條路；你想不想一起聽聽看？", "This is a path I have walked and found helpful; would you like to hear about it together?", "Đây là con đường tôi đã đi và thấy rất hữu ích; bạn có muốn cùng nghe không?", "Ini jalan yang sudah kutempuh dan menolongku; maukah kamu mendengarkannya bersama?"),
                },
                {
                    "step": 4,
                    "title": q("4. 雙手向上領受", "4. Open Palms to Receive", "4. Hai Tay Ngửa Ra Đón Nhận", "4. Telapak Terbuka Menerima"),
                    "cue": q("雙手掌心向上輕輕張開", "Turn both palms up and open them gently", "Ngửa hai bàn tay và mở nhẹ", "Hadapkan kedua telapak ke atas dan buka perlahan"),
                    "desc": q("見證指向基督：我們接待祂、信靠祂，不是推銷自己。", "Testimony points to Christ: we receive and trust Him; we are not selling ourselves.", "Lời chứng hướng về Đấng Christ: chúng ta tiếp nhận và tin cậy Ngài, không bán chính mình.", "Kesaksian menunjuk kepada Kristus: kita menerima dan percaya kepada-Nya; kita bukan menjual diri."),
                },
                {
                    "step": 5,
                    "title": q("5. 同行兩步", "5. Walk Two Steps Together", "5. Đi Cùng Hai Bước", "5. Berjalan Dua Langkah Bersama"),
                    "cue": q("安全空間裡並肩走兩步；不方便就原地點頭", "Walk two steps side by side in a safe space; nod in place if moving is hard", "Đi cạnh nhau hai bước ở nơi an toàn; nếu khó đi thì gật đầu tại chỗ", "Berjalan berdampingan dua langkah di ruang aman; jika sulit, mengangguk di tempat"),
                    "desc": q("分享之後仍可陪伴；尊重對方願不願意，不糾纏。", "After sharing you can still walk with them; respect whether they are willing, without clinging.", "Sau khi chia sẻ vẫn có thể đồng hành; tôn trọng họ muốn hay không, không níu kéo.", "Setelah berbagi kamu masih bisa mendampingi; hormati apakah mereka mau, tanpa memaksa."),
                },
            ],
            "child": {
                "parent_tip": q(
                    "👨‍👩‍👧 先講公園溜滑梯的故事，再做三句話接力與五色珠；不問「你傳了幾個」，也不逼孩子一定要講給誰聽。",
                    "👨‍👩‍👧 Tell the park slide story first, then do the three-sentence relay and five beads; never ask 'How many did you tell?' or force a child to speak to someone.",
                    "👨‍👩‍👧 Kể chuyện cầu trượt ở công viên trước, rồi làm tiếp sức ba câu và năm hạt; không hỏi 'con đã nói với mấy người?' cũng không ép trẻ phải nói với ai.",
                    "👨‍👩‍👧 Ceritakan kisah perosotan di taman dulu, lalu lakukan estafet tiga kalimat dan lima manik; jangan bertanya 'sudah bilang ke berapa orang?' atau memaksa anak berbicara kepada seseorang.",
                ),
                "goals": {
                    "story": q("🎯 知道分享好消息像邀請朋友一起玩溜滑梯。", "🎯 Know that sharing good news is like inviting a friend to play on the slide.", "🎯 Biết chia sẻ tin vui giống mời bạn cùng chơi cầu trượt.", "🎯 Tahu bahwa berbagi kabar baik seperti mengundang teman bermain di perosotan."),
                    "climb": q("🎯 分辨強迫推銷和溫柔分享不一樣。", "🎯 Tell the difference between forcing a sale and gentle sharing.", "🎯 Phân biệt ép bán hàng và chia sẻ dịu dàng.", "🎯 Membedakan memaksa menjual dan berbagi dengan lembut."),
                    "match": q("🎯 配對五色珠與好消息。", "🎯 Match the five bead colors with the good news.", "🎯 Ghép năm màu hạt với tin vui.", "🎯 Cocokkan lima warna manik dengan kabar baik."),
                },
                "story_frames": [
                    q("1. 小朋友在公園發現一座超好玩、又很安全的溜滑梯，旁邊還有大哥哥大姐姐陪著玩。", "1. At the park a child found a super fun, safe slide, with bigger kids nearby to play along.", "1. Ở công viên, bạn nhỏ tìm thấy một cầu trượt rất vui và an toàn, bên cạnh còn các anh chị chơi cùng.", "1. Di taman, seorang anak menemukan perosotan yang sangat seru dan aman, dengan kakak-kakak bermain di dekatnya."),
                    q("2. 回到家或去學校時，小朋友好想跟好朋友說：「這個地方超棒，我們下次一起去！」", "2. Going home or to school, the child really wanted to tell a friend: 'That place is amazing—let's go together next time!'", "2. Về nhà hoặc đến trường, bạn nhỏ rất muốn nói với bạn thân: 'Chỗ đó tuyệt lắm, lần sau mình đi cùng nhau nhé!'", "2. Pulang atau ke sekolah, anak itu ingin sekali bilang ke teman: 'Tempat itu keren sekali, yuk kita pergi bareng lain kali!'"),
                    q("3. 分享耶穌的好消息也是一樣：不是拿著大聲公逼別人一定要聽，也不是背超難的課本。", "3. Sharing Jesus' good news is the same: not forcing people with a loudspeaker, and not memorizing a hard textbook.", "3. Chia sẻ tin vui về Chúa Giê-xu cũng vậy: không dùng loa ép người phải nghe, cũng không thuộc lòng bài khó.", "3. Berbagi kabar baik tentang Yesus sama saja: bukan memaksa dengan pengeras suara, dan bukan menghafal buku yang sulit."),
                    q("4. 而是像把神給我們的好禮物、好盼望，用輕鬆、開心的心情告訴身邊的人。", "4. It is like telling people nearby, with a light and happy heart, about the good gift and hope God has given us.", "4. Mà giống như kể cho người bên cạnh, với tấm lòng nhẹ nhàng vui vẻ, về món quà và hy vọng tốt đẹp Đức Chúa Trời ban.", "4. Melainkan seperti menceritakan kepada orang di sekitar, dengan hati ringan dan senang, tentang hadiah dan pengharapan baik yang Allah berikan."),
                ],
                "bead_colors": [
                    {"id": "gold", "color": q("🟡 金", "🟡 Gold", "🟡 Vàng", "🟡 Emas"), "meaning": q("天父創造美好的世界", "The Father created a beautiful world", "Cha tạo dựng thế giới tốt đẹp", "Bapa menciptakan dunia yang indah")},
                    {"id": "black", "color": q("⚫ 黑", "⚫ Black", "⚫ Đen", "⚫ Hitam"), "meaning": q("人走偏了、做錯事", "People went astray and did wrong", "Con người đi lệch và làm sai", "Manusia menyimpang dan berbuat salah")},
                    {"id": "red", "color": q("🔴 紅", "🔴 Red", "🔴 Đỏ", "🔴 Merah"), "meaning": q("耶穌為我們流血、救我們", "Jesus shed His blood and saves us", "Chúa Giê-xu đổ huyết và cứu chúng ta", "Yesus mencurahkan darah-Nya dan menyelamatkan kita")},
                    {"id": "white", "color": q("⚪ 白", "⚪ White", "⚪ Trắng", "⚪ Putih"), "meaning": q("心被洗得乾乾淨淨", "The heart is washed clean", "Lòng được rửa sạch", "Hati dibasuh hingga bersih")},
                    {"id": "green", "color": q("🟢 綠", "🟢 Green", "🟢 Xanh", "🟢 Hijau"), "meaning": q("每天在愛裡長大", "Growing in love every day", "Mỗi ngày lớn lên trong tình yêu", "Bertumbuh dalam kasih setiap hari")},
                ],
                "activities": [
                    q("🗣️ 三句話好消息接力：圍成圈練習（1）以前我常常……（2）後來我認識了耶穌，祂……（3）現在我覺得……，你想不想一起聽聽看？", "🗣️ Three-sentence good-news relay: in a circle practice (1) Before I often… (2) Then I came to know Jesus, He… (3) Now I feel…, would you like to hear together?", "🗣️ Tiếp sức tin vui ba câu: đứng vòng luyện (1) Trước đây tôi thường… (2) Sau đó tôi nhận biết Chúa Giê-xu, Ngài… (3) Bây giờ tôi thấy…, bạn muốn cùng nghe không?", "🗣️ Estafet kabar baik tiga kalimat: dalam lingkaran latih (1) Sebelumnya aku sering… (2) Kemudian aku mengenal Yesus, Ia… (3) Sekarang aku merasa…, maukah kamu mendengar bersama?"),
                    q("📿 五色珠手環：一顆一顆講金、黑、紅、白、綠；串好後講給一位家人聽。", "📿 Five-bead bracelet: tell gold, black, red, white, green one by one; then share it with a family member.", "📿 Vòng tay năm hạt: kể từng hạt vàng, đen, đỏ, trắng, xanh; rồi nói cho một người trong gia đình.", "📿 Gelang lima manik: ceritakan emas, hitam, merah, putih, hijau satu per satu; lalu bagikan kepada seorang anggota keluarga."),
                    q("🤲 接上 L1 十步手勢：把學過的動作做給爸媽看，也是一種很棒的分享。", "🤲 Link to L1 ten gestures: show Mom or Dad the motions you learned—that is a wonderful way to share.", "🤲 Nối với mười động tác L1: làm các động tác đã học cho ba mẹ xem—đó cũng là cách chia sẻ tuyệt vời.", "🤲 Sambungkan dengan sepuluh gerakan L1: tunjukkan gerakan yang sudah dipelajari kepada ayah atau ibu—itu juga cara berbagi yang indah."),
                    q("🗣️ 一句話小口訣：「好消息用愛分享，不強迫、不吵架！」", "🗣️ Little chant: 'Share good news with love—no forcing, no fighting!'", "🗣️ Câu đọc vui: 'Tin vui chia sẻ bằng tình yêu—không ép, không cãi!'", "🗣️ Yel kecil: 'Bagikan kabar baik dengan kasih—tanpa memaksa, tanpa bertengkar!'"),
                ],
                "climb_qs": [
                    {"q": q("1. 分享好消息要用大聲公逼別人一定要聽嗎？", "1. Must we force people with a loudspeaker to hear the good news?", "1. Chia sẻ tin vui có phải dùng loa ép người nghe không?", "1. Apakah berbagi kabar baik harus memaksa orang dengan pengeras suara?"), "ans": False},
                    {"q": q("2. 分享耶穌像邀請朋友一起玩好玩的溜滑梯嗎？", "2. Is sharing Jesus like inviting a friend to a fun slide?", "2. Chia sẻ về Chúa Giê-xu có giống mời bạn chơi cầu trượt vui không?", "2. Apakah berbagi tentang Yesus seperti mengundang teman ke perosotan yang seru?"), "ans": True},
                    {"q": q("3. 朋友現在不想聽，我們還可以做朋友嗎？", "3. If a friend does not want to listen now, can we still be friends?", "3. Nếu bạn chưa muốn nghe, chúng ta vẫn làm bạn được chứ?", "3. Jika teman belum mau mendengar, apakah kita masih bisa berteman?"), "ans": True},
                    {"q": q("4. 一定要把很難的課本全部背完才能分享嗎？", "4. Must we memorize a hard textbook completely before we can share?", "4. Phải thuộc hết bài khó mới được chia sẻ sao?", "4. Haruskah kita menghafal seluruh buku sulit sebelum bisa berbagi?"), "ans": False},
                    {"q": q("5. 五色珠可以一顆一顆講神的好消息嗎？", "5. Can the five beads tell God's good news one by one?", "5. Năm hạt màu có thể kể tin vui của Đức Chúa Trời từng hạt không?", "5. Bisakah lima manik menceritakan kabar baik Allah satu per satu?"), "ans": True},
                ],
                "match_pairs": [
                    {"id": "a", "left": q("🟡 金珠", "🟡 Gold bead", "🟡 Hạt vàng", "🟡 Manik emas"), "right": q("天父創造美好的世界", "The Father created a beautiful world", "Cha tạo dựng thế giới tốt đẹp", "Bapa menciptakan dunia yang indah")},
                    {"id": "b", "left": q("⚫ 黑珠", "⚫ Black bead", "⚫ Hạt đen", "⚫ Manik hitam"), "right": q("人走偏了、做錯事", "People went astray and did wrong", "Con người đi lệch và làm sai", "Manusia menyimpang dan berbuat salah")},
                    {"id": "c", "left": q("🔴 紅珠", "🔴 Red bead", "🔴 Hạt đỏ", "🔴 Manik merah"), "right": q("耶穌為我們流血、救我們", "Jesus shed His blood and saves us", "Chúa Giê-xu đổ huyết và cứu chúng ta", "Yesus mencurahkan darah-Nya dan menyelamatkan kita")},
                    {"id": "d", "left": q("⚪ 白珠／🟢 綠珠", "⚪ White / 🟢 Green", "⚪ Trắng / 🟢 Xanh", "⚪ Putih / 🟢 Hijau"), "right": q("心被洗淨，每天在愛裡長大", "Heart washed clean; growing in love each day", "Lòng được rửa sạch; mỗi ngày lớn lên trong tình yêu", "Hati dibasuh bersih; bertumbuh dalam kasih setiap hari")},
                ],
                "action": q(
                    "今天挑一位你喜歡的朋友或家人，用一句溫柔的話關心他（例如：「你今天過得開心嗎？」），不用急著講大道理。",
                    "Today pick a friend or family member you like, and care for them with one gentle sentence (for example, 'Did you have a happy day?'). No need to rush into a big talk.",
                    "Hôm nay chọn một bạn hoặc người thân bạn yêu mến, quan tâm bằng một câu dịu dàng (ví dụ: 'Hôm nay bạn vui chứ?'). Không cần vội nói lý thuyết lớn.",
                    "Hari ini pilih seorang teman atau anggota keluarga yang kamu sukai, dan pedulikan dengan satu kalimat lembut (misalnya: 'Hari ini kamu senang?'). Tidak perlu buru-buru menyampaikan ajaran besar.",
                ),
                "reassurance": q(
                    "💛 不用怕講錯或被拒絕。分享好消息是把自己的心意說出來；對方聽不聽都可以交給神。如果朋友現在不想聽，微笑說「沒關係，我們還是好朋友」就可以了。",
                    "💛 Do not fear saying it wrong or being refused. Sharing good news is speaking from the heart; whether others listen can be left with God. If a friend does not want to hear now, smile and say, 'That's okay—we are still friends.'",
                    "💛 Đừng sợ nói sai hoặc bị từ chối. Chia sẻ tin vui là nói tấm lòng của mình; họ nghe hay không có thể giao cho Đức Chúa Trời. Nếu bạn chưa muốn nghe, hãy mỉm cười nói: 'Không sao, chúng ta vẫn là bạn tốt.'",
                    "💛 Jangan takut salah bicara atau ditolak. Berbagi kabar baik adalah menyampaikan hati; apakah orang mendengar dapat diserahkan kepada Allah. Jika teman belum mau mendengar, tersenyumlah dan katakan: 'Tidak apa-apa, kita tetap teman baik.'",
                ),
            },
            "advance": {
                "context": q(
                    "在新約裡，傳揚福音常與「見證」（martyria）及「福音、好消息」（euangelion）相連。腓力對拿但業說「你來看」，沒有陷入冗長辯論；同時保羅在林前 15:3–4 守住「最要緊」的核心——基督為我們的罪死了、埋葬了、第三天復活了。能講，是忠實指明道路與恩典，而不是取代聖靈的工作。",
                    "In the New Testament, proclaiming the gospel often joins 'witness' (martyria) and 'good news' (euangelion). Philip told Nathanael, 'Come and see,' without a long debate; at the same time Paul in 1 Cor 15:3-4 kept what is 'of first importance'—Christ died for our sins, was buried, and rose the third day. Able to share means faithfully pointing to the path and grace, not replacing the Spirit's work.",
                    "Trong Tân Ước, rao truyền Tin Lành thường gắn với 'làm chứng' (martyria) và 'tin vui' (euangelion). Phi-líp bảo Na-tha-na-ên 'Hãy đến xem', không sa vào tranh luận dài; đồng thời Phao-lô trong 1 Cô 15:3-4 giữ điều 'trước hết'—Đấng Christ chết vì tội ta, bị chôn, sống lại ngày thứ ba. Biết nói là trung tín chỉ đường và ân điển, không thay thế công việc của Thánh Linh.",
                    "Dalam Perjanjian Baru, memberitakan Injil sering terhubung dengan 'kesaksian' (martyria) dan 'kabar baik' (euangelion). Filipus berkata kepada Natanael, 'Mari dan lihat,' tanpa debat panjang; sekaligus Paulus dalam 1 Kor 15:3-4 menjaga yang 'terpenting'—Kristus mati karena dosa kita, dikuburkan, dan bangkit hari ketiga. Sanggup berbagi berarti setia menunjuk jalan dan anugerah, bukan menggantikan karya Roh Kudus.",
                ),
                "ext_guard": q(
                    "外部詞條只供背景查考，需連線；直接佈道與友誼佈道的比重、主日台上見證安排，一律依所屬教會立場，不能取代經文與牧者審核。",
                    "External links are background only and need internet; the mix of direct and friendship evangelism, and who speaks testimony on Sunday, follow your church and do not replace Scripture or pastoral review.",
                    "Liên kết ngoài chỉ để tham khảo và cần mạng; tỉ lệ chứng đạo trực tiếp và chứng đạo bằng tình bạn, cũng như ai làm chứng trên lễ Chúa Nhật, theo hội thánh, không thay thế Kinh Thánh hay mục sư thẩm định.",
                    "Tautan luar hanya latar belakang dan memerlukan internet; perimbangan penginjilan langsung dan penginjilan persahabatan, serta siapa bersaksi di ibadah Minggu, mengikuti gereja dan tidak menggantikan Alkitab atau tinjauan pendeta.",
                ),
                "word_study": [
                    {
                        "term": q("μαρτυρία（martyria）／見證", "μαρτυρία (martyria) / witness", "μαρτυρία (martyria) / lời chứng", "μαρτυρία (martyria) / kesaksian"),
                        "gloss": q("作見證、指明所見所聞", "To bear witness; to point to what one has seen and heard", "Làm chứng; chỉ về điều mình đã thấy và nghe", "Memberi kesaksian; menunjuk apa yang dilihat dan didengar"),
                        "note": q("見證人最有力量的地方，往往不是高深術語，而是「我原本如何，如今發生了什麼轉變，以及這位主是誰」。", "A witness is most powerful not with hard terms, but with 'who I was, what changed, and who this Lord is.'", "Sức mạnh của người làm chứng thường không nằm ở thuật ngữ cao siêu, mà ở 'tôi vốn thế nào, điều gì đã đổi, và Chúa này là ai'.", "Kekuatan seorang saksi sering bukan pada istilah sulit, melainkan pada 'siapa diriku dulu, apa yang berubah, dan siapakah Tuhan ini'."),
                        "links": [
                            {"href": "https://en.wikipedia.org/wiki/Martyr", "title": q("Wikipedia｜Martyria / Martyr", "Wikipedia | Martyria / Martyr", "Wikipedia | Martyria / Martyr", "Wikipedia | Martyria / Martyr")},
                            {"href": "https://www.blueletterbible.org/lexicon/g3141/kjv/tr/0-1/", "title": q("BLB｜G3141", "BLB | G3141", "BLB | G3141", "BLB | G3141")},
                        ],
                    },
                    {
                        "term": q("εὐαγγέλιον（euangelion）／福音", "εὐαγγέλιον (euangelion) / gospel", "εὐαγγέλιον (euangelion) / Tin Lành", "εὐαγγέλιον (euangelion) / Injil"),
                        "gloss": q("好消息；神在基督裡的救贖信息", "Good news; God's saving message in Christ", "Tin vui; sứ điệp cứu rỗi của Đức Chúa Trời trong Đấng Christ", "Kabar baik; pesan keselamatan Allah dalam Kristus"),
                        "note": q("個人感受與邀請來教會很好，但不能把救恩稀釋成模糊的勵志雞湯；核心是基督的死、埋葬與復活。", "Personal feelings and inviting people to church are good, but salvation must not be diluted into vague motivational talk; the core is Christ's death, burial, and resurrection.", "Cảm nhận cá nhân và mời đến hội thánh thì tốt, nhưng không được pha loãng cứu rỗi thành lời khích lệ mơ hồ; lõi là sự chết, chôn và sống lại của Đấng Christ.", "Perasaan pribadi dan mengundang ke gereja itu baik, tetapi keselamatan tidak boleh dicairkan menjadi motivasi kabur; intinya adalah kematian, penguburan, dan kebangkitan Kristus."),
                        "links": [
                            {"href": "https://en.wikipedia.org/wiki/Gospel", "title": q("Wikipedia｜Gospel / Euangelion", "Wikipedia | Gospel / Euangelion", "Wikipedia | Gospel / Euangelion", "Wikipedia | Gospel / Euangelion")},
                            {"href": "https://www.blueletterbible.org/lexicon/g2098/kjv/tr/0-1/", "title": q("BLB｜G2098", "BLB | G2098", "BLB | G2098", "BLB | G2098")},
                        ],
                    },
                ],
                "tensions": [
                    {
                        "title": q("清楚見證核心救恩 ↔ 尊重自由回應", "Clear Core Gospel <-> Respect Free Response", "Làm Chứng Rõ Lõi Cứu Rỗi <-> Tôn Trọng Tự Do Đáp Ứng", "Kesaksian Inti Jelas <-> Menghormati Respons Bebas"),
                        "body": q("要把神愛世人、十字架與信而得永生說清楚，不能稀釋；同時相信與否是神的工作與個人自由，我們不靠情緒勒索或施壓。", "Say clearly God's love, the cross, and believing unto eternal life—without diluting; yet believing is God's work and free response, so we do not use emotional pressure.", "Hãy nói rõ Đức Chúa Trời yêu thương thế gian, thập tự và tin để được sự sống đời đời—không pha loãng; nhưng tin hay không là việc của Đức Chúa Trời và sự tự do cá nhân, ta không dùng áp lực cảm xúc.", "Sampaikan dengan jelas kasih Allah, salib, dan percaya menuju hidup kekal—tanpa mencairkan; namun percaya adalah karya Allah dan respons bebas, jadi kita tidak memakai tekanan emosional."),
                    },
                    {
                        "title": q("個人領受與見證 ↔ 群體同行／門訓", "Personal Witness <-> Walking with the Community", "Lời Chứng Cá Nhân <-> Đồng Hành Cộng Đồng / Môn Đồ Hóa", "Kesaksian Pribadi <-> Berjalan dengan Komunitas / Pemuridan"),
                        "body": q("每個信徒都可以用生命故事作見證，但見證不是孤立業績；它扎根於教會的教導、代禱與門訓陪伴。", "Every believer may witness with a life story, but testimony is not a solo scorecard; it is rooted in the church's teaching, prayer, and discipleship care.", "Mỗi tín hữu có thể làm chứng bằng câu chuyện đời sống, nhưng lời chứng không phải thành tích đơn độc; nó bám rễ trong sự dạy dỗ, cầu nguyện và môn đồ hóa của hội thánh.", "Setiap orang percaya boleh bersaksi dengan kisah hidup, tetapi kesaksian bukan skor pribadi; ia berakar pada pengajaran, doa, dan pemuridan gereja."),
                    },
                ],
                "source_notes": [
                    {
                        "title": q("耶穌的個人佈道例子", "Jesus' Personal Evangelism Examples", "Ví Dụ Chứng Đạo Cá Nhân Của Chúa Giê-xu", "Contoh Penginjilan Pribadi Yesus"),
                        "body": q("尼哥底母：切中核心卻給時間；撒該：先接納再開路；撒瑪利亞婦人：引起動機後溫和帶回中心。", "Nicodemus: go to the core yet give time; Zacchaeus: acceptance opens the way; the Samaritan woman: awaken interest, then gently return to the center.", "Ni-cô-đem: chạm lõi nhưng cho thời gian; Xa-chê: tiếp nhận trước rồi mở đường; người phụ nữ Sa-ma-ri: khơi động cơ rồi dịu dàng đưa về trung tâm.", "Nikodemus: menyentuh inti namun memberi waktu; Zakheus: penerimaan membuka jalan; perempuan Samaria: bangkitkan minat, lalu lembut kembali ke pusat."),
                    },
                    {
                        "title": q("直接佈道與友誼佈道", "Direct and Friendship Evangelism", "Chứng Đạo Trực Tiếp Và Bằng Tình Bạn", "Penginjilan Langsung dan Persahabatan"),
                        "body": q("直接佈道一次說明較完整但跟進較難；友誼佈道易跟進但要小心只交朋友忘了分享。兩者可以互補。", "Direct evangelism explains more completely at once but follow-up can be harder; friendship evangelism follows up more easily but must not stop at friendship without sharing. They can complement each other.", "Chứng đạo trực tiếp giải thích trọn hơn một lần nhưng theo dõi khó hơn; chứng đạo bằng tình bạn dễ theo dõi nhưng đừng chỉ kết bạn mà quên chia sẻ. Hai cách bổ sung nhau.", "Penginjilan langsung menjelaskan lebih lengkap sekaligus tetapi tindak lanjut bisa lebih sulit; penginjilan persahabatan lebih mudah ditindaklanjuti tetapi jangan berhenti di pertemanan tanpa berbagi. Keduanya saling melengkapi."),
                    },
                    {
                        "title": q("啟發性問題的藝術", "The Art of Stirring Questions", "Nghệ Thuật Câu Hỏi Gợi Mở", "Seni Pertanyaan yang Membangkitkan"),
                        "body": q("用「你覺得宇宙中可能有神存在嗎？」比「你信不信有神？」更能引發思考；不用「假定你今天死掉」這類容易讓人反感的問法。", "A question like 'Do you think there might be a God in the universe?' opens thought more than 'Do you believe in God?'; avoid questions like 'If you died today…' that often offend.", "Câu như 'Bạn nghĩ vũ trụ có thể có Đức Chúa Trời không?' gợi suy nghĩ hơn 'Bạn có tin có Đức Chúa Trời không?'; tránh câu kiểu 'Giả sử hôm nay bạn chết…' dễ gây phản cảm.", "Pertanyaan seperti 'Menurutmu mungkinkah ada Allah di alam semesta?' lebih membuka pikiran daripada 'Apakah kamu percaya ada Allah?'; hindari pertanyaan seperti 'Andai hari ini kamu mati…' yang sering menyinggung."),
                    },
                ],
                "god_views": [
                    {"w": q("能講＝變成辯論高手", "Able to share = becoming a debate champion", "Biết nói = thành cao thủ tranh luận", "Sanggup berbagi = jadi juara debat"), "t": q("能講＝忠實溫柔地指明恩典之路", "Able to share = faithfully and gently pointing to the path of grace", "Biết nói = trung tín dịu dàng chỉ đường ân điển", "Sanggup berbagi = setia dan lembut menunjuk jalan anugerah")},
                    {"w": q("對方不信＝我失敗了", "If they do not believe, I failed", "Họ không tin = tôi thất bại", "Jika mereka tidak percaya = aku gagal"), "t": q("結果交託給神；我們負責忠心與愛", "Leave the result with God; we are responsible for faithfulness and love", "Giao kết quả cho Đức Chúa Trời; chúng ta chịu trách nhiệm trung tín và yêu thương", "Serahkan hasil kepada Allah; kita bertanggung jawab atas kesetiaan dan kasih")},
                    {"w": q("一次要塞進五種方法才專業", "I must pack five methods into one lesson to look professional", "Một buổi phải nhồi năm phương pháp mới chuyên nghiệp", "Satu kelas harus memuat lima metode agar terlihat profesional"), "t": q("一次學一種工具，練熟再擴充", "Learn one tool at a time; expand after it is solid", "Một lần học một công cụ; nhuần rồi mới mở rộng", "Pelajari satu alat sekaligus; perluas setelah dikuasai")},
                    {"w": q("只要講感覺與正能量就夠", "Feelings and positive vibes are enough", "Chỉ cần nói cảm xúc và năng lượng tích cực là đủ", "Cukup berbicara perasaan dan energi positif"), "t": q("守住基督的死、埋葬與復活", "Keep Christ's death, burial, and resurrection", "Giữ sự chết, chôn và sống lại của Đấng Christ", "Jaga kematian, penguburan, dan kebangkitan Kristus")},
                ],
                "reflection_qs": [
                    q("腓力「你來看」的邀請，與林前 15:3–4「最要緊」的福音核心，在實際分享時如何取得平衡？", "How do you balance Philip's 'Come and see' invitation with the 'of first importance' gospel core in 1 Cor 15:3-4 when you actually share?", "Lời mời 'Hãy đến xem' của Phi-líp và lõi Tin Lành 'trước hết' trong 1 Cô 15:3-4 cân bằng thế nào khi bạn thật sự chia sẻ?", "Bagaimana kamu menyeimbangkan undangan Filipus 'Mari dan lihat' dengan inti Injil yang 'terpenting' dalam 1 Kor 15:3-4 saat benar-benar berbagi?"),
                    q("當對方提出尖銳質疑或暫時抗拒時，為什麼「先傾聽與尊重」比「急著說服」更貼近見證的本質？", "When someone raises sharp questions or resists for a time, why does listening and respect fit the heart of witness better than rushing to persuade?", "Khi người kia đặt câu hỏi sắc hoặc tạm kháng cự, vì sao 'nghe và tôn trọng trước' sát bản chất làm chứng hơn 'vội thuyết phục'?", "Saat seseorang mengajukan pertanyaan tajam atau sementara menolak, mengapa mendengar dan menghormati lebih dekat pada hakikat kesaksian daripada buru-buru meyakinkan?"),
                    q("如何避免把佈道法變成制式話術或業績壓力，讓它成為生命自然流露的愛？", "How can we keep gospel methods from becoming rigid scripts or performance pressure, so they become love flowing naturally from life?", "Làm sao tránh biến phương pháp chia sẻ thành kịch bản cứng hoặc áp lực thành tích, để nó trở thành tình yêu tự nhiên từ đời sống?", "Bagaimana kita mencegah metode Injil menjadi skrip kaku atau tekanan prestasi, sehingga menjadi kasih yang mengalir alami dari hidup?"),
                ],
            },
            "appendix": {
                "child_facilitation": q(
                    "🧒 先說公園溜滑梯，再玩三句話接力與五色珠；不問「你傳了幾個」，孩子想旁觀隨時可以。",
                    "🧒 Tell the park slide story first, then play the three-sentence relay and five beads; never ask 'How many did you tell?' and let children watch whenever they wish.",
                    "🧒 Kể chuyện cầu trượt công viên trước, rồi chơi tiếp sức ba câu và năm hạt; không hỏi 'con đã nói với mấy người?', trẻ muốn xem lúc nào cũng được.",
                    "🧒 Ceritakan perosotan taman dulu, lalu main estafet tiga kalimat dan lima manik; jangan bertanya 'sudah bilang ke berapa orang?', anak boleh mengamati kapan saja.",
                ),
                "schedule": [
                    q("00–05' 暖身：看「自然分享 vs. 強迫推銷」對比圖，問「推薦好東西時最怕哪一種推銷？」", "00-05' Warm-up: look at natural sharing vs. forced selling, and ask what kind of pushy pitch people dislike most.", "00-05' Khởi động: xem hình chia sẻ tự nhiên vs. ép bán, hỏi kiểu chào hàng nào khiến người ta khó chịu nhất.", "00-05' Pemanasan: lihat berbagi alami vs. penjualan dipaksa, tanya gaya jualan apa yang paling tidak disukai."),
                    q("05–15' 共讀課文：分享好消息不是推銷稿，也不是辯論賽；圈出最有感的一句。", "05-15' Read together: sharing good news is not a sales script or a debate; circle the sentence that speaks most.", "05-15' Cùng đọc: chia sẻ tin vui không phải bản bán hàng hay cuộc tranh luận; khoanh câu chạm lòng nhất.", "05-15' Baca bersama: berbagi kabar baik bukan skrip penjualan atau debat; lingkari kalimat yang paling menyentuh."),
                    q("15–25' 低壓練習：自願用三句話整理見證，兩兩練習；不強迫上台。", "15-25' Low-pressure practice: volunteers form a three-sentence testimony and practice in pairs; no forced stage time.", "15-25' Luyện nhẹ: tình nguyện viên sắp ba câu lời chứng và luyện theo cặp; không ép lên sân khấu.", "15-25' Latihan santai: sukarelawan menyusun kesaksian tiga kalimat dan berlatih berpasangan; tanpa wajib naik panggung."),
                    q("25–35' 生活行動與簡短禱告：帶出今天想關懷或為誰禱告的一步，記下後續關懷重點。", "25-35' Life action and short prayer: name one step of care or prayer for someone today, and note follow-up care points.", "25-35' Hành động đời sống và lời cầu nguyện ngắn: nêu một bước quan tâm hoặc cầu nguyện cho ai hôm nay, ghi điểm chăm sóc tiếp theo.", "25-35' Tindakan hidup dan doa singkat: sebutkan satu langkah peduli atau doa bagi seseorang hari ini, catat poin pendampingan lanjutan."),
                ],
                "worship_guide": q(
                    "⛪ 主日敬拜對照：本課對應「見證分享」與「歡迎新朋友」。三分鐘見證最常用在聚會後陪新朋友喝杯茶。誰可以在主日台上分享、要不要先給牧者看過，一律依所屬教會立場與程序。詩歌只列歌名，不貼歌詞。",
                    "⛪ Sunday Worship Map: this lesson matches Testimony and Welcoming Newcomers. A three-minute testimony is most often used after the service over tea with a new friend. Who may speak on Sunday and whether a pastor reviews first follow your church's position and order. List hymn titles only, no lyrics.",
                    "⛪ Đối chiếu thờ phượng Chúa Nhật: bài này ứng với Làm chứng và Chào bạn mới. Lời chứng ba phút thường dùng nhất sau buổi lễ uống trà với người mới. Ai được chia sẻ trên lễ Chúa Nhật và có cần mục sư xem trước, theo lập trường và chương trình hội thánh. Chỉ ghi tên thánh ca, không dán lời.",
                    "⛪ Peta ibadah Minggu: pelajaran ini sesuai Kesaksian dan Menyambut Teman Baru. Kesaksian tiga menit paling sering dipakai setelah ibadah sambil minum teh dengan teman baru. Siapa boleh bersaksi di panggung Minggu dan apakah perlu ditinjau gembala mengikuti pandangan dan tata gereja. Cantumkan judul lagu saja, tanpa lirik.",
                ),
                "props": q(
                    "道具：對比圖（自然分享 vs. 強迫推銷）、紙筆、五色珠或色紙、可選紙燈／手電筒；不需要決志統計表。",
                    "Props: a contrast picture (natural sharing vs. forced selling), paper and pen, five beads or colored paper, optional paper lamp or flashlight; no decision tally sheets.",
                    "Đạo cụ: hình so sánh (chia sẻ tự nhiên vs. ép bán), giấy bút, năm hạt hoặc giấy màu, tùy chọn đèn giấy／đèn pin; không cần bảng thống kê quyết định.",
                    "Alat: gambar perbandingan (berbagi alami vs. penjualan dipaksa), kertas dan pena, lima manik atau kertas warna, lampu kertas/senter opsional; tanpa lembar hitungan keputusan.",
                ),
                "andrew_action": {
                    "intro": q(
                        "安得烈行動（五步）：安得烈先領他的兄弟西門去見耶穌。名單只留在自己手上，不交出、不公開。",
                        "Andrew Action (five steps): Andrew first brought his brother Simon to Jesus. Keep the list only in your own hands—do not turn it in or make it public.",
                        "Hành động An-rê (năm bước): An-rê đã dẫn em mình là Si-môn đến gặp Chúa Giê-xu. Danh sách chỉ giữ riêng, không nộp, không công khai.",
                        "Tindakan Andreas (lima langkah): Andreas terlebih dahulu membawa saudaranya Simon kepada Yesus. Simpan daftar hanya di tanganmu—jangan diserahkan atau dipublikasikan.",
                    ),
                    "steps": [
                        {
                            "id": "claim",
                            "title": q("1. 認領", "1. Claim", "1. Nhận lãnh", "1. Mengakukan"),
                            "body": q("在禱告中寫下 1–10 位還沒認識耶穌的家人、朋友、同學、同事或鄰居。", "In prayer write 1–10 family, friends, classmates, coworkers, or neighbors who do not yet know Jesus.", "Trong cầu nguyện viết 1–10 người thân, bạn bè, bạn học, đồng nghiệp hoặc hàng xóm chưa nhận biết Chúa Giê-xu.", "Dalam doa tuliskan 1–10 keluarga, teman, teman sekelas, rekan kerja, atau tetangga yang belum mengenal Yesus."),
                        },
                        {
                            "id": "pray",
                            "title": q("2. 代禱", "2. Pray", "2. Cầu thay", "2. Mendoakan"),
                            "body": q("每天約 5 分鐘，為他們的身體、工作、情感、人際、靈性五方面祝福禱告。", "About five minutes a day, pray blessing over body, work, emotions, relationships, and spiritual life.", "Khoảng năm phút mỗi ngày, cầu nguyện chúc phước về thân thể, công việc, cảm xúc, quan hệ và đời sống thuộc linh.", "Sekitar lima menit sehari, doakan berkat atas tubuh, pekerjaan, perasaan, hubungan, dan kehidupan rohani."),
                        },
                        {
                            "id": "care",
                            "title": q("3. 關懷", "3. Care", "3. Quan tâm", "3. Peduli"),
                            "body": q("打電話、寫卡片、喝咖啡、探訪，先增進關係。", "Call, write a card, share coffee, or visit—grow the relationship first.", "Gọi điện, viết thiệp, uống cà phê, thăm viếng—trước hết gây dựng mối liên hệ.", "Telepon, tulis kartu, minum kopi, atau kunjungi—bangun hubungan dulu."),
                        },
                        {
                            "id": "invite",
                            "title": q("4. 邀請", "4. Invite", "4. Mời", "4. Mengundang"),
                            "body": q("邀請並陪同參加福音聚會或節慶活動（依所屬教會安排）。", "Invite and accompany them to a gospel gathering or seasonal event (as your church arranges).", "Mời và đồng hành đến buổi truyền giảng hoặc lễ hội (theo sắp xếp hội thánh).", "Undang dan dampingi mereka ke pertemuan Injil atau acara musim (sesuai tata gereja)."),
                        },
                        {
                            "id": "accompany",
                            "title": q("5. 陪伴", "5. Accompany", "5. Đồng hành", "5. Mendampingi"),
                            "body": q("對方願意回應時陪在旁邊，之後接上跟進與栽培（見 L6）。", "When they are willing to respond, stay beside them, then continue with follow-up and care (see L6).", "Khi họ sẵn lòng đáp ứng, ở bên cạnh, rồi tiếp tục theo dõi và chăm sóc (xem L6).", "Saat mereka mau merespons, dampingi di samping, lalu lanjutkan tindak lanjut dan pemuridan (lihat L6)."),
                        },
                    ],
                },
                "tools": [
                    q(
                        "✍️ 三分鐘見證工作坊：兩人一組各寫三段，再用七個留意互相檢查（術語？批評？誇大？）。不想寫自己故事的，可先寫「我希望認識耶穌後會有什麼改變」。",
                        "✍️ Three-minute testimony workshop: in pairs write three parts, then check each other with the seven tips (jargon? criticism? exaggeration?). Those who prefer not to write their own story may first write 'How I hope knowing Jesus would change me.'",
                        "✍️ Xưởng lời chứng ba phút: theo cặp viết ba phần, rồi kiểm tra nhau bằng bảy lưu ý (thuật ngữ? chỉ trích? phóng đại?). Ai chưa muốn viết chuyện mình có thể viết 'Tôi mong sau khi nhận biết Chúa Giê-xu sẽ thay đổi thế nào'.",
                        "✍️ Bengkel kesaksian tiga menit: berpasangan tulis tiga bagian, lalu periksa dengan tujuh tip (istilah? kritik? melebih-lebihkan?). Yang belum mau menulis kisah sendiri boleh menulis 'Bagaimana aku berharap mengenal Yesus akan mengubahku'.",
                    ),
                    q(
                        "🤝 個人佈道的分寸：不要辯論；不知道就說「我去找答案，下次再聊」；用問答對話，不要從頭講到尾；一對一陪談盡量安排同性別、年齡相近的同工。",
                        "🤝 Personal sharing boundaries: no debate; if you do not know, say 'I'll find out and talk next time'; use dialogue, not a monologue; for one-to-one talks prefer same-gender coworkers of similar age.",
                        "🤝 Phân chiều chứng đạo cá nhân: không tranh luận; không biết thì nói 'Tôi sẽ tìm câu trả lời, lần sau nói tiếp'; dùng hỏi đáp, đừng nói một mạch; trò chuyện một-một nên cùng giới tính, gần tuổi.",
                        "🤝 Batasan penginjilan pribadi: tanpa debat; jika tidak tahu, bilang 'Aku akan mencari jawaban, kita lanjut lain kali'; gunakan dialog, bukan monolog; percakapan satu-satu sebaiknya sejenis kelamin dan usia sebaya.",
                    ),
                    q(
                        "🔒 名單與私隱：安得烈名單與回應紀錄只留在個人或教會跟進流程，不貼群組、不公開個資。",
                        "🔒 Lists and privacy: Andrew lists and response notes stay in personal or church follow-up processes; never post them in group chats or expose personal data.",
                        "🔒 Danh sách và riêng tư: danh sách An-rê và ghi chú đáp ứng chỉ giữ trong quy trình theo dõi cá nhân hoặc hội thánh; không đăng nhóm, không lộ thông tin cá nhân.",
                        "🔒 Daftar dan privasi: daftar Andreas dan catatan respons hanya di proses pribadi atau tindak lanjut gereja; jangan unggah di grup atau membuka data pribadi.",
                    ),
                ],
                "sticking_points": [
                    {
                        "q": q("卡點 A：「我才剛信不久，什麼道理都還不太懂，怎麼敢跟別人講？」", "Sticking Point A: 'I just believed; I barely understand anything. How dare I tell others?'", "Điểm nghẽn A: 'Tôi mới tin, chưa hiểu gì nhiều, sao dám nói với người khác?'", "Kendala A: 'Aku baru percaya, hampir belum mengerti apa-apa. Bagaimana berani memberitahu orang lain?'"),
                        "a": q("分享好消息不是要你當神學老師。你只要誠實說出「我以前怎麼樣、我遇見了什麼、現在心裡有什麼不一樣」，這就是最真實的見證。", "Sharing good news does not make you a theology teacher. Honestly saying who you were, what you met, and what is different now is the most real testimony.", "Chia sẻ tin vui không đòi bạn làm giáo sư thần học. Chỉ cần thành thật nói 'tôi trước thế nào, tôi gặp gì, bây giờ lòng khác gì'—đó là lời chứng thật nhất.", "Berbagi kabar baik tidak menuntutmu jadi guru teologi. Cukup jujur mengatakan siapa dirimu dulu, apa yang kau jumpai, dan apa yang berbeda sekarang—itulah kesaksian paling nyata."),
                    },
                    {
                        "q": q("卡點 B：「我怕講出來會被朋友笑、被拒絕，甚至破壞感情。」", "Sticking Point B: 'I fear friends will laugh, refuse me, or that our friendship will break.'", "Điểm nghẽn B: 'Tôi sợ bạn cười, từ chối, thậm chí mất tình bạn.'", "Kendala B: 'Aku takut ditertawakan, ditolak, atau kehilangan persahabatan.'"),
                        "a": q("真正的分享是尊重對方的。我們先學著關心人、聽人說話；就算對方現在不想聽，也不用覺得自己失敗，我們照樣愛他、為他禱告。", "Real sharing respects the other person. First learn to care and listen; if they do not want to hear now, you have not failed—keep loving and praying for them.", "Chia sẻ thật sự là tôn trọng họ. Trước hãy học quan tâm và lắng nghe; nếu họ chưa muốn nghe, bạn không thất bại—cứ yêu thương và cầu nguyện cho họ.", "Berbagi yang sungguh menghormati orang lain. Belajar peduli dan mendengar dulu; jika mereka belum mau mendengar, kamu tidak gagal—tetap mengasihi dan mendoakan mereka."),
                    },
                    {
                        "q": q("卡點 C：「朋友問我很難的問題，我答不出來怎麼辦？」", "Sticking Point C: 'A friend asks a hard question and I cannot answer. What then?'", "Điểm nghẽn C: 'Bạn hỏi câu khó, tôi không trả lời được thì sao?'", "Kendala C: 'Teman bertanya soal sulit dan aku tidak bisa menjawab. Bagaimana?'"),
                        "a": q("答不出來很正常。你可以誠實說：「這個問題我也想知道，我去問問，下次再聊。」分享的是你遇見的耶穌，不是要贏辯論。", "Not knowing is normal. You may honestly say, 'I want to know that too; let me ask and talk next time.' You share the Jesus you met, not a debate win.", "Không trả lời được là bình thường. Bạn có thể thành thật nói: 'Tôi cũng muốn biết, để tôi hỏi rồi lần sau nói tiếp.' Bạn chia sẻ Chúa Giê-xu mình gặp, không phải thắng tranh luận.", "Tidak tahu itu wajar. Kamu boleh jujur bilang: 'Aku juga ingin tahu; biar kucari tahu dan kita lanjut lain kali.' Yang kau bagikan adalah Yesus yang kau jumpai, bukan kemenangan debat."),
                    },
                    {
                        "q": q("卡點 D：學員主動講出很重的過往（例如受虐、成癮）時怎麼接？", "Sticking Point D: How to respond when a learner voluntarily shares a heavy past (such as abuse or addiction)?", "Điểm nghẽn D: Khi học viên tự chia sẻ quá khứ nặng nề (như bị xâm hại, nghiện), đáp thế nào?", "Kendala D: Bagaimana menanggapi saat peserta menceritakan masa lalu yang berat (misalnya kekerasan atau kecanduan)?"),
                        "a": q("說：「謝謝你這麼信任地把這麼重的經歷說出來。在這些深沉的傷痛裡，你不需要急著扮演『很會講道的人』；我們先一起在主面前安靜、被神接住。」不追問細節。", "Say: 'Thank you for trusting us with something so heavy. In deep pain you do not need to play the skilled speaker; let us first be quiet before the Lord and be held by God.' Do not ask for details.", "Nói: 'Cảm ơn bạn đã tin tưởng kể trải nghiệm nặng nề. Trong nỗi đau sâu, bạn không cần vội đóng vai người giảng hay; trước hết hãy cùng yên lặng trước Chúa và được Đức Chúa Trời đỡ lấy.' Không gặng hỏi chi tiết.", "Katakan: 'Terima kasih sudah mempercayai kami dengan pengalaman yang berat. Di tengah luka dalam, kamu tidak perlu buru-buru berperan sebagai pembicara hebat; mari tenang di hadapan Tuhan dan didekap Allah.' Jangan menanyakan rincian."),
                    },
                ],
                "excuses": [
                    {"q": q("1. 我嘴笨，不會傳福音。", "1. I am clumsy with words; I cannot share the gospel.", "1. Tôi vụng miệng, không biết chia sẻ Tin Lành.", "1. Aku kikuk berbicara; aku tidak bisa berbagi Injil."), "a": q("先練一套動作或三句話見證；熟練後口自然開。分享的是你遇見的主，不是演講比賽。", "First practice one set of gestures or a three-sentence testimony; the mouth opens more naturally afterward. You share the Lord you met, not a speech contest.", "Trước hãy luyện một bộ động tác hoặc lời chứng ba câu; quen rồi miệng sẽ mở tự nhiên hơn. Bạn chia sẻ Chúa mình gặp, không phải cuộc thi diễn thuyết.", "Latih dulu satu set gerakan atau kesaksian tiga kalimat; setelah terbiasa mulut terbuka lebih alami. Yang kau bagikan adalah Tuhan yang kau jumpai, bukan lomba pidato.")},
                    {"q": q("2. 朋友會討厭我傳教。", "2. Friends will hate me for preaching.", "2. Bạn bè sẽ ghét tôi truyền đạo.", "2. Teman akan membenciku karena berkhotbah."), "a": q("用愛聆聽，在合適時候溫柔分享；對方現在不想聽，仍可作朋友、為他禱告。", "Listen with love and share gently at a fitting time; if they do not want to hear now, you can still be friends and pray for them.", "Hãy lắng nghe bằng tình yêu và chia sẻ dịu dàng lúc phù hợp; nếu họ chưa muốn nghe, vẫn làm bạn và cầu nguyện cho họ được.", "Dengarkan dengan kasih dan berbagi lembut pada waktu yang tepat; jika mereka belum mau mendengar, kamu tetap bisa berteman dan mendoakan mereka.")},
                    {"q": q("3. 方法太多了，不知選哪個。", "3. There are too many methods; I do not know which to pick.", "3. Quá nhiều phương pháp, không biết chọn cái nào.", "3. Terlalu banyak metode; aku tidak tahu harus memilih yang mana."), "a": q("本課幫你一次學一種：十步手勢、五色珠，或四個屬靈的原則——同一個福音的不同講法。", "This lesson helps you learn one at a time: ten gestures, five beads, or the Four Spiritual Laws—different ways to tell the same gospel.", "Bài này giúp bạn học một lần một bộ: mười động tác, năm hạt, hoặc Bốn Nguyên Tắc Thuộc Linh—cùng một Tin Lành kể khác cách.", "Pelajaran ini menolongmu belajar satu per satu: sepuluh gerakan, lima manik, atau Empat Hukum Rohani—cara berbeda menyampaikan Injil yang sama.")},
                    {"q": q("4. 我答不出難題，就不該開口。", "4. If I cannot answer hard questions, I should stay silent.", "4. Không trả lời được câu khó thì không nên mở miệng.", "4. Jika aku tidak bisa menjawab soal sulit, sebaiknya diam."), "a": q("答不出來很正常；誠實說「我去問問，下次再聊」反而顯得真誠。", "Not knowing is normal; honestly saying 'I'll ask and talk next time' actually shows sincerity.", "Không trả lời được là bình thường; thành thật nói 'Tôi sẽ hỏi rồi lần sau nói tiếp' lại tỏ ra chân thành.", "Tidak tahu itu wajar; jujur bilang 'Aku akan bertanya dan lanjut lain kali' justru menunjukkan ketulusan.")},
                ],
                "do_not_use_redbox": q(
                    "🛡️ 刻意不採用：① 不統計誰帶了幾個人決志；② 不用「今晚離世會去哪裡」或地獄畫面施壓；③ 不辯論取勝、不死纏爛打、不貼標籤；④ 原教材行政架構（隊長、栽培員等）只作教會同工參考，不放進初信者課堂；⑤ 主日台上見證安排依所屬教會立場與程序。",
                    "🛡️ Do Not Use: (1) Never count how many decisions someone led; (2) no pressuring with 'Where would you go if you left tonight' or hell scenes; (3) no winning debates, clinging, or labeling; (4) source admin structures (team leaders, nurture workers, etc.) are for church coworkers only, not new-believer class; (5) Sunday platform testimony follows your church's position and order.",
                    "🛡️ Không sử dụng: (1) Không đếm ai dẫn bao nhiêu người quyết định; (2) không dùng 'tối nay nếu rời thế gian sẽ đi đâu' hoặc hình ảnh địa ngục gây áp lực; (3) không thắng tranh luận, không níu kéo, không gắn nhãn; (4) khung hành chính trong giáo trình gốc (đội trưởng, người chăm sóc…) chỉ cho đồng công hội thánh, không đưa vào lớp tân tín hữu; (5) làm chứng trên lễ Chúa Nhật theo lập trường và chương trình hội thánh.",
                    "🛡️ Jangan gunakan: (1) Jangan menghitung berapa keputusan yang dibawa seseorang; (2) tanpa menekan dengan 'Jika malam ini kamu meninggal, ke mana?' atau gambaran neraka; (3) tanpa menang debat, memaksa, atau melabeli; (4) struktur administrasi bahan asli (ketua tim, pekerja pemuridan, dll.) hanya untuk rekan gereja, tidak dimasukkan ke kelas orang percaya baru; (5) kesaksian di panggung Minggu mengikuti pandangan dan tata gereja.",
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
