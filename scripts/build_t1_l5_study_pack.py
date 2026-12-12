# -*- coding: utf-8 -*-
"""Build 4-language study pack for T4-T1-L5 (Evangelism Toolkit / Able to Share).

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
HERO = "../../cn/T4/image_t1/image_t1_06.png"
UNIT_ID = "T4-T1-L5"


def load_canon_verses() -> dict:
    raw = CANON_JS.read_text(encoding="utf-8")
    m = re.search(r"var\s+VERSES\s*=\s*(\{.*?\});", raw, re.S)
    if not m:
        raise RuntimeError("Could not parse var VERSES from js/b100_canon_verses.js")
    return json.loads(m.group(1))


def q(zh: str, en: str, vi: str, ind: str) -> dict[str, str]:
    return {"zh-Hant": zh, "en": en, "vi": vi, "id": ind}


def scripture_block(verses: dict, key: str) -> dict:
    v = verses[key]
    return {
        "key": key,
        "ref": {"zh-Hant": v["ref"]["zh"], "en": v["ref"]["en"], "vi": v["ref"]["vi"], "id": v["ref"]["id"]},
        "text": {"zh-Hant": v["cuv"], "en": v["kjv"], "vi": v["vi1934"], "id": v["id_ayt"]},
        "source": {"zh-Hant": "CUV", "en": "KJV", "vi": "VI 1934", "id": "ID AYT"},
    }


def main() -> None:
    verses = load_canon_verses()
    need_keys = ("45:1:16", "60:3:15", "46:15:3-4")
    for k in need_keys:
        if k not in verses:
            raise KeyError(f"Missing {k}")

    pack = {
        "unit_id": UNIT_ID,
        "pillar": "P1",
        "module": "T4_四寶",
        "title": q("佈道法精選", "Evangelism Toolkit", "Phương Pháp Chia Sẻ Tin Lành", "Peralatan Pemberitaan"),
        "updated": "2026-12-11",
        "assets": {
            "hero_webp": "assets/t1/T4-T1-L5_hero_notext.webp",
            "hero_images": {"default": HERO, "child": HERO, "advance": HERO},
            "gallery": [HERO, "../../cn/T4/image_t1/image_t1_05.png"],
        },
        "translation_policy": {
            "canonical_verse_locked": True,
            "status": {
                "zh-Hant": "mother_ssot",
                "en": "ai_draft_needs_review",
                "vi": "ai_draft_needs_review",
                "id": "ai_draft_needs_review",
            },
            "note": "經文一律取自正式譯本；非經文之 EN／VI／ID 教學文字為 AI 暫譯｜待人審。",
        },
        "scripture_primary": scripture_block(verses, "45:1:16"),
        "memory_verse_keys": list(need_keys),
        "can_do": q(
            "能用三句話自然分享自己的見證，並知道三種福音工具可擇一練習。",
            "Share a simple three-part testimony and practice one of three gospel tools.",
            "Chia sẻ lời chứng ba câu và luyện một trong ba công cụ Tin Lành.",
            "Membagikan kesaksian tiga bagian dan berlatih satu dari tiga alat Injil.",
        ),
        "hymn_refs": [
            q("《我要見證》", "I Love to Tell the Story", "Tôi Thích Kể Câu Chuyện", "Aku Suka Menceritakan"),
            q("《你是否知道》", "Do You Know Jesus?", "Bạn Có Biết Chúa Giê-xu?", "Apakah Kamu Mengenal Yesus?"),
            q("《奇妙的救恩》", "Wonderful Grace of Jesus", "Ân Điển Diệu Kỳ", "Anugerah Ajaib Yesus"),
        ],
        "rag_safety": {
            "canon_verse_locked": True,
            "pastor_review_required": False,
            "audience_level": "all",
            "do_not_teach_boundary": q(
                "不統計決志、不恐嚇、不辯論贏人；尊重自由回應；遇創傷先接住再轉介。",
                "No decision counting, fear tactics, or debate wins; respect free response; receive trauma gently then refer.",
                "Không đếm quyết định, không hù dọa, không tranh luận để thắng; tôn trọng tự do đáp ứng; đón nhận tổn thương rồi chuyển tuyến.",
                "Jangan menghitung keputusan, menakut-nakuti, atau menang debat; hormati respons bebas; terima trauma lalu rujuk.",
            ),
        },
        "slides": [
            {
                "slide_no": 1,
                "layout": "hero",
                "title": q("佈道法精選", "Evangelism Toolkit", "Phương Pháp Chia Sẻ", "Peralatan Pemberitaan"),
                "bullets": {
                    "zh-Hant": ["分享好消息", "不是推銷稿"],
                    "en": ["Share good news", "Not a sales pitch"],
                    "vi": ["Chia sẻ tin vui", "Không phải bán hàng"],
                    "id": ["Bagikan kabar baik", "Bukan jualan"],
                },
                "speaker_note": q("用自然分享 vs 強迫推銷開場。", "Open with natural share vs hard sell.", "Mở bằng chia sẻ tự nhiên vs ép buộc.", "Buka dengan berbagi alami vs memaksa."),
            },
            {
                "slide_no": 2,
                "layout": "content",
                "title": q("三分鐘見證", "Three-Minute Testimony", "Lời Chứng Ba Phút", "Kesaksian Tiga Menit"),
                "bullets": {
                    "zh-Hant": ["信主前", "怎樣信主", "信主後"],
                    "en": ["Before Christ", "How I believed", "Life now"],
                    "vi": ["Trước khi tin", "Cách tôi tin", "Đời sống nay"],
                    "id": ["Sebelum percaya", "Bagaimana percaya", "Hidup sekarang"],
                },
                "speaker_note": q("強調用「我」、白話、保護私隱。", "Stress 'I', plain words, privacy.", "Nhấn mạnh 'tôi', lời giản dị, riêng tư.", "Tekankan 'aku', bahasa sederhana, privasi."),
            },
            {
                "slide_no": 3,
                "layout": "content",
                "title": q("一次學一種工具", "Learn One Tool at a Time", "Học Một Công Cụ", "Belajar Satu Alat"),
                "bullets": {
                    "zh-Hant": ["十步手勢", "五色珠", "四個屬靈原則"],
                    "en": ["Ten gestures", "Five beads", "Four Laws"],
                    "vi": ["Mười động tác", "Năm hạt màu", "Bốn nguyên tắc"],
                    "id": ["Sepuluh gestur", "Lima manik", "Empat hukum"],
                },
                "speaker_note": q("三種工具講同一個福音。", "Three tools, one gospel.", "Ba công cụ, một Tin Lành.", "Tiga alat, satu Injil."),
            },
            {
                "slide_no": 4,
                "layout": "content",
                "title": q("溫柔回答盼望", "Gentle Hope Answers", "Trả Lời Hy Vọng", "Jawaban Pengharapan"),
                "bullets": {
                    "zh-Hant": ["先聽再講", "結果交託神"],
                    "en": ["Listen first", "Leave results to God"],
                    "vi": ["Nghe trước", "Giao kết quả cho Chúa"],
                    "id": ["Dengar dulu", "Serahkan hasil kepada Allah"],
                },
                "speaker_note": q("彼前 3:15：溫柔敬畏。", "1 Pet 3:15: gentleness and respect.", "1 Phi 3:15: nhu mì kính sợ.", "1 Ptr 3:15: lemah lembut dan hormat."),
            },
        ],
        "flashcards": [
            {"id": "l5-fc-1", "verse_key": "45:1:16", "front": q("羅 1:16 說福音是什麼？", "What does Rom 1:16 call the gospel?", "Rô-ma 1:16 gọi Tin Lành là gì?", "Apa sebutan Rm 1:16 bagi Injil?"), "back": q("神的大能，要救一切相信的。", "The power of God unto salvation for everyone who believes.", "Quyền phép của Đức Chúa Trời để cứu mọi kẻ tin.", "Kuasa Allah untuk keselamatan bagi setiap orang yang percaya.")},
            {"id": "l5-fc-2", "verse_key": "60:3:15", "front": q("有人問盼望緣由時該怎樣？", "How should we answer hope questions?", "Khi được hỏi về hy vọng thì sao?", "Bagaimana menjawab pertanyaan tentang pengharapan?"), "back": q("常作準備，以溫柔、敬畏的心回答。", "Be ready always, with gentleness and respect.", "Thường sẵn sàng, trả lời cách nhu mì kính sợ.", "Selalu siap menjawab dengan lemah lembut dan hormat.")},
            {"id": "l5-fc-3", "verse_key": "46:15:3-4", "front": q("福音最要緊的核心是什麼？", "What is the gospel core?", "Cốt lõi Tin Lành là gì?", "Apa inti Injil?"), "back": q("基督為我們的罪死了、埋葬了、第三天復活了。", "Christ died for our sins, was buried, and rose the third day.", "Đấng Christ chết vì tội chúng ta, bị chôn, ngày thứ ba sống lại.", "Kristus mati karena dosa kita, dikuburkan, dan bangkit pada hari ketiga.")},
            {"id": "l5-fc-4", "verse_key": "45:1:16", "front": q("成功的見證看什麼？", "What measures a successful witness?", "Thế nào là lời chứng thành công?", "Apa ukuran kesaksian berhasil?"), "back": q("忠心分享並把結果交託給神，不是看對方有沒有決志。", "Faithful sharing while leaving results to God—not counting decisions.", "Trung tín chia sẻ và giao kết quả cho Chúa—không đếm quyết định.", "Setia membagikan dan menyerahkan hasil kepada Allah—bukan menghitung keputusan.")},
        ],
        "quiz": [
            {
                "id": "l5-q1",
                "verse_key": "46:15:3-4",
                "question": q("本課說福音核心包括？", "This lesson's gospel core includes?", "Cốt lõi Tin Lành trong bài gồm?", "Inti Injil dalam pelajaran ini mencakup?"),
                "options": {
                    "zh-Hant": ["只談正能量", "基督死、埋葬、復活", "先贏辯論", "統計決志數"],
                    "en": ["Only positive vibes", "Christ died, buried, rose", "Win the debate first", "Count decisions"],
                    "vi": ["Chỉ nói năng lượng tích cực", "Đấng Christ chết, chôn, sống lại", "Thắng tranh luận trước", "Đếm quyết định"],
                    "id": ["Hanya energi positif", "Kristus mati, dikubur, bangkit", "Menang debat dulu", "Hitung keputusan"],
                },
                "answer_index": 1,
                "explanation": q("林前 15:3–4 是核心。", "1 Cor 15:3-4 is the core.", "1 Cô 15:3–4 là cốt lõi.", "1 Kor 15:3–4 adalah inti."),
            },
            {
                "id": "l5-q2",
                "verse_key": "60:3:15",
                "question": q("分享時最合宜的態度？", "Best attitude when sharing?", "Thái độ phù hợp khi chia sẻ?", "Sikap terbaik saat berbagi?"),
                "options": {
                    "zh-Hant": ["強迫推銷", "溫柔敬畏、先聽再講", "批評別的宗教", "公開別人姓名"],
                    "en": ["Hard sell", "Gentle respect; listen first", "Criticize other faiths", "Name people publicly"],
                    "vi": ["Ép bán", "Nhu mì kính sợ; nghe trước", "Chê tôn giáo khác", "Nói tên người công khai"],
                    "id": ["Jualan paksa", "Lemah lembut hormat; dengar dulu", "Kritik agama lain", "Sebut nama orang di depan umum"],
                },
                "answer_index": 1,
                "explanation": q("彼前 3:15。", "1 Peter 3:15.", "1 Phi-e-rơ 3:15.", "1 Petrus 3:15."),
            },
            {
                "id": "l5-q3",
                "verse_key": "45:1:16",
                "question": q("三種福音工具應如何學？", "How to learn the three tools?", "Học ba công cụ thế nào?", "Bagaimana belajar tiga alat?"),
                "options": {
                    "zh-Hant": ["一次全背完", "一次學一種就好", "只學最難的", "不要練習"],
                    "en": ["Memorize all at once", "Learn one at a time", "Only the hardest", "Never practice"],
                    "vi": ["Học hết một lần", "Học một loại một lần", "Chỉ học cái khó nhất", "Không luyện"],
                    "id": ["Hafal semua sekaligus", "Belajar satu per satu", "Hanya yang tersulit", "Jangan berlatih"],
                },
                "answer_index": 1,
                "explanation": q("同一福音，不同講法。", "Same gospel, different forms.", "Cùng Tin Lành, cách nói khác.", "Injil sama, bentuk berbeda."),
            },
            {
                "id": "l5-q4",
                "verse_key": "60:3:15",
                "question": q("對方暫時不想聽時？", "If someone is not ready to listen?", "Khi người kia chưa muốn nghe?", "Jika seseorang belum mau mendengar?"),
                "options": {
                    "zh-Hant": ["死纏爛打", "尊重對方，仍愛他、為他禱告", "公開貼標籤", "從此絕交"],
                    "en": ["Keep pressuring", "Respect them; keep loving and praying", "Label them publicly", "Cut them off"],
                    "vi": ["Quấy rầy mãi", "Tôn trọng; vẫn yêu và cầu nguyện", "Gắn nhãn công khai", "Cắt đứt quan hệ"],
                    "id": ["Terus mendesak", "Hormati; tetap mengasihi dan berdoa", "Beri label di depan umum", "Putus hubungan"],
                },
                "answer_index": 1,
                "explanation": q("尊重自由回應。", "Respect free response.", "Tôn trọng tự do đáp ứng.", "Hormati respons bebas."),
            },
        ],
        "proto_content": {
            "hero_lead": q(
                "分享好消息不是推銷稿，也不是辯論賽；把你在恩典裡看見的光，用誠實、自然、尊重的方式說出來。",
                "Sharing good news is not a sales pitch or a debate contest; speak honestly, naturally, and with respect about the light you have seen in grace.",
                "Chia sẻ tin vui không phải bán hàng hay tranh luận; hãy nói thật, tự nhiên và tôn trọng về ánh sáng bạn thấy trong ân điển.",
                "Membagikan kabar baik bukan jualan atau debat; sampaikan dengan jujur, alami, dan hormat tentang terang yang kau lihat dalam anugerah.",
            ),
            "worship_bridge": q(
                "⛪ 主日敬拜對應：見證分享與歡迎新朋友——會後主動問候一位新朋友，就是把好消息活出來（依所屬教會程序）。",
                "⛪ Sunday Worship Bridge: testimony and welcoming newcomers—greeting a new friend after the service is living out the good news (follow your church's order).",
                "⛪ Nhịp cầu thờ phượng: lời chứng và chào đón bạn mới—chào một người mới sau buổi lễ là sống tin vui (theo chương trình hội thánh).",
                "⛪ Jembatan ibadah: kesaksian dan menyambut pendatang baru—menyapa seorang teman baru setelah ibadah adalah menghidupi kabar baik (ikuti tata gereja).",
            ),
            "take_home": q(
                "成功的見證是靠著聖靈採取主動、單單傳講基督，並把結果交託給神。",
                "A faithful witness acts in the Spirit, speaks of Christ alone, and leaves the results with God.",
                "Lời chứng trung tín là nhờ Thánh Linh chủ động nói về Đấng Christ và giao kết quả cho Chúa.",
                "Kesaksian setia adalah bertindak dalam Roh, memberitakan Kristus saja, dan menyerahkan hasil kepada Allah.",
            ),
            "one_action": q(
                "今天用三句話（信主前／遇見耶穌／如今盼望）先對自己或信任的同工練習講一遍。",
                "Today practice your three sentences (before / meeting Jesus / hope now) with yourself or a trusted teammate.",
                "Hôm nay luyện ba câu (trước / gặp Chúa Giê-xu / hy vọng nay) với chính mình hoặc một đồng công tin cậy.",
                "Hari ini latih tiga kalimat (sebelum / bertemu Yesus / pengharapan kini) dengan diri sendiri atau rekan tepercaya.",
            ),
            "prayer_std": q(
                "主耶穌，謝謝你的好消息。求你教我先聽人、再說你，用溫柔敬畏分享，不強迫、不炫耀。阿們。",
                "Lord Jesus, thank You for the good news. Teach me to listen first, then speak of You with gentleness and respect—no pressure, no showing off. Amen.",
                "Lạy Chúa Giê-xu, cảm ơn tin vui. Xin dạy con nghe trước rồi nói về Ngài cách nhu mì kính sợ—không ép, không khoe. A-men.",
                "Tuhan Yesus, terima kasih atas kabar baik. Ajar aku mendengar dulu lalu berbicara tentang Engkau dengan lembut dan hormat—tanpa memaksa, tanpa pamer. Amin.",
            ),
            "prayer_short": q(
                "主啊，給我勇氣溫柔分享。阿們。",
                "Lord, give me courage to share gently. Amen.",
                "Lạy Chúa, xin cho con can đảm chia sẻ dịu dàng. A-men.",
                "Tuhan, beri aku keberanian berbagi dengan lembut. Amin.",
            ),
            "testimony_builder": {
                "storage_key": "b100_l5_testimony",
                "prompts": {
                    "before": q("信主前：那時我的生活、想法、卡住的地方…", "Before Christ: my life, thoughts, and stuck places…", "Trước khi tin: đời sống, suy nghĩ, chỗ kẹt…", "Sebelum percaya: hidup, pikiran, tempat macet…"),
                    "meet_jesus": q("怎樣信主：我第一次怎麼聽到耶穌？是什麼讓我願意相信？", "How I believed: how I first heard of Jesus; what made me willing to trust.", "Cách tôi tin: lần đầu nghe về Chúa Giê-xu; điều khiến tôi sẵn lòng tin.", "Bagaimana aku percaya: pertama kali mendengar Yesus; apa yang membuatku mau percaya."),
                    "now_hope": q("信主後／如今：哪些改變開始發生？如今的新盼望與邀請…", "Life now: what began to change; hope today and a gentle invitation…", "Đời sống nay: thay đổi bắt đầu; hy vọng hôm nay và lời mời dịu dàng…", "Hidup kini: perubahan yang mulai; pengharapan hari ini dan undangan lembut…"),
                },
                "gentle_examples": {
                    "before": q("以前我常覺得自己要靠表現才被接納，心裡很累。", "I used to feel I had to perform to be accepted, and I was tired inside.", "Trước đây tôi cứ thấy phải thể hiện mới được chấp nhận, trong lòng rất mệt.", "Dulu aku merasa harus berprestasi agar diterima, dan hatiku lelah."),
                    "meet_jesus": q("後來朋友溫柔地跟我講耶穌為我的罪死而復活，我願意信靠祂。", "Later a friend gently shared that Jesus died and rose for my sin, and I chose to trust Him.", "Sau đó một người bạn dịu dàng nói Chúa Giê-xu đã chết và sống lại vì tội tôi, và tôi sẵn lòng tin cậy Ngài.", "Lalu seorang teman dengan lembut memberitahu bahwa Yesus mati dan bangkit karena dosaku, dan aku mau percaya kepada-Nya."),
                    "now_hope": q("現在我仍在學習，但知道我不孤單；你若願意，我很樂意跟你慢慢聊聊。", "I am still learning, but I know I am not alone; if you are willing, I would love to talk slowly with you.", "Tôi vẫn đang học, nhưng biết mình không đơn độc; nếu bạn sẵn lòng, tôi rất muốn trò chuyện từ từ với bạn.", "Aku masih belajar, tetapi tahu aku tidak sendirian; jika kamu mau, aku senang berbicara pelan-pelan denganmu."),
                },
                "checklist_7": [
                    q("用白話，少用教會術語", "Use plain words; avoid church jargon", "Nói giản dị; tránh thuật ngữ nhà thờ", "Bahasa sederhana; hindari istilah gereja"),
                    q("不批評其他宗教、團體或別人", "Do not criticize other religions, groups, or people", "Không chỉ trích tôn giáo, nhóm hoặc người khác", "Jangan kritik agama, kelompok, atau orang lain"),
                    q("用「我」不用「我們」", "Say \"I\", not \"we\"", "Dùng \"tôi\", không \"chúng tôi\"", "Pakai \"aku\", bukan \"kami\""),
                    q("不講真實姓名，保護私隱", "Protect privacy; no real names of others", "Bảo vệ riêng tư; không nói tên thật người khác", "Lindungi privasi; jangan sebut nama asli orang lain"),
                    q("不作假見證、不誇大", "No false witness or exaggeration", "Không làm chứng dối, không phóng đại", "Jangan kesaksian palsu atau melebih-lebihkan"),
                    q("不說教、不指責", "No lecturing or blaming", "Không giảng đạo, không đổ lỗi", "Jangan menguliahi atau menyalahkan"),
                    q("不要太注重理論", "Do not lean too heavily on theory", "Đừng quá chú trọng lý thuyết", "Jangan terlalu menekankan teori"),
                ],
            },
            "flip_cards": [
                {"id": "f1", "front": q("焦慮：我一開口就像在推銷。", "Anxiety: The moment I speak it feels like selling.", "Lo lắng: Vừa mở miệng đã như bán hàng.", "Cemas: Begitu bicara terasa seperti menjual."), "back": q("自然分享：像推薦一家幫到你的店——誠實、可拒絕、仍是朋友。", "Natural share: like recommending a shop that helped you—honest, free to decline, still friends.", "Chia sẻ tự nhiên: như giới thiệu quán giúp bạn—thật, có thể từ chối, vẫn là bạn.", "Berbagi alami: seperti merekomendasikan toko yang menolongmu—jujur, boleh menolak, tetap teman.")},
                {"id": "f2", "front": q("焦慮：我必須把對方辯倒。", "Anxiety: I must win the argument.", "Lo lắng: Tôi phải thắng tranh luận.", "Cemas: Aku harus menang debat."), "back": q("溫柔回答：先聽懂對方，再分享你遇見的耶穌；答不出來就說下次再聊。", "Gentle answer: listen first, then share Jesus you met; if stuck, say you'll talk next time.", "Trả lời dịu dàng: nghe trước, rồi chia sẻ Chúa Giê-xu bạn gặp; không biết thì hẹn lần sau.", "Jawaban lembut: dengar dulu, lalu bagikan Yesus yang kau temui; jika bingung, bilang lain kali.")},
                {"id": "f3", "front": q("焦慮：沒決志就代表我失敗。", "Anxiety: No decision means I failed.", "Lo lắng: Không quyết định là tôi thất bại.", "Cemas: Tidak ada keputusan berarti aku gagal."), "back": q("把結果交託神：你負責忠心分享與陪伴，信靠是神的工作與個人自由。", "Leave results with God: you share and walk with people; believing is God's work and free response.", "Giao kết quả cho Chúa: bạn trung tín chia sẻ; tin là việc của Chúa và tự do cá nhân.", "Serahkan hasil kepada Allah: kamu setia berbagi; percaya adalah pekerjaan Allah dan respons bebas.")},
                {"id": "f4", "front": q("焦慮：我道理不夠，不敢開口。", "Anxiety: I do not know enough theology to speak.", "Lo lắng: Tôi chưa đủ lý thuyết để nói.", "Cemas: Teologiku kurang, takut bicara."), "back": q("三句話就夠：以前／遇見耶穌／如今盼望——真實比完美更有力量。", "Three sentences are enough: before / meeting Jesus / hope now—honesty beats perfection.", "Ba câu là đủ: trước / gặp Chúa / hy vọng nay—thành thật mạnh hơn hoàn hảo.", "Tiga kalimat cukup: sebelum / bertemu Yesus / pengharapan kini—kejujuran lebih kuat dari sempurna.")},
            ],
            "gospel_tools": [
                {
                    "id": "ten_gestures",
                    "title": q("① L1 十步手勢（福音橋）", "1) L1 Ten Gestures (Gospel Bridge)", "1) Mười động tác L1 (Cầu Tin Lành)", "1) Sepuluh gestur L1 (Jembatan Injil)"),
                    "body": q("用身體記住新生命劇的大綱：神愛、人罪、自救碰壁、十架成橋、因信站上、得永生。適合現場示範。", "Remember the New Life Drama with your body: God's love, sin, self-rescue hitting a wall, Cross as bridge, standing by faith, eternal life. Great for live demo.", "Ghi nhớ kịch Bản Sống Mới bằng cơ thể: tình yêu Chúa, tội, tự cứu đụng tường, Thập tự thành cầu, đứng bởi đức tin, sự sống đời đời.", "Ingat Drama Hidup Baru dengan tubuh: kasih Allah, dosa, usaha sendiri terbentur, Salib jadi jembatan, berdiri oleh iman, hidup kekal."),
                    "note": q("一次學一種就好。", "Learn one tool at a time.", "Học một loại một lần là đủ.", "Belajar satu alat saja dulu."),
                },
                {
                    "id": "five_beads",
                    "title": q("② 五色珠", "2) Five-Color Beads", "2) Năm hạt màu", "2) Lima manik warna"),
                    "body": q("金：天父創造美好世界；黑：人走偏做錯；紅：耶穌為我們流血拯救；白：心被洗乾淨；綠：每天在愛裡長大。", "Gold: the Father created a good world; black: we went astray; red: Jesus shed His blood to save; white: hearts washed clean; green: growing in love each day.", "Vàng: Cha tạo thế giới tốt đẹp; đen: người đi lệch; đỏ: Chúa Giê-xu đổ huyết cứu; trắng: lòng được rửa sạch; xanh: lớn lên trong yêu thương mỗi ngày.", "Emas: Bapa menciptakan dunia baik; hitam: manusia menyimpang; merah: Yesus mencurahkan darah menyelamatkan; putih: hati dibasuh bersih; hijau: tumbuh dalam kasih setiap hari."),
                    "note": q("一次學一種就好。", "Learn one tool at a time.", "Học một loại một lần là đủ.", "Belajar satu alat saja dulu."),
                    "beads": [
                        {"id": "gold", "hex": "#f59e0b", "label": q("金", "Gold", "Vàng", "Emas"), "story": q("天父創造美好的世界", "The Father created a good world", "Cha tạo thế giới tốt đẹp", "Bapa menciptakan dunia yang baik")},
                        {"id": "black", "hex": "#334155", "label": q("黑", "Black", "Đen", "Hitam"), "story": q("人走偏了、做錯事", "People went astray and did wrong", "Con người đi lệch, làm sai", "Manusia menyimpang dan berbuat salah")},
                        {"id": "red", "hex": "#dc2626", "label": q("紅", "Red", "Đỏ", "Merah"), "story": q("耶穌為我們流血、救我們", "Jesus shed His blood and saves us", "Chúa Giê-xu đổ huyết, cứu chúng ta", "Yesus mencurahkan darah dan menyelamatkan kita")},
                        {"id": "white", "hex": "#f8fafc", "label": q("白", "White", "Trắng", "Putih"), "story": q("心被洗得乾乾淨淨", "Hearts are washed clean", "Lòng được rửa sạch sẽ", "Hati dibasuh hingga bersih")},
                        {"id": "green", "hex": "#16a34a", "label": q("綠", "Green", "Xanh", "Hijau"), "story": q("每天在愛裡長大", "Growing in love every day", "Mỗi ngày lớn lên trong yêu thương", "Tumbuh dalam kasih setiap hari")},
                    ],
                },
                {
                    "id": "four_laws",
                    "title": q("③ 四個屬靈的原則", "3) Four Spiritual Laws", "3) Bốn nguyên tắc thuộc linh", "3) Empat Hukum Rohani"),
                    "body": q("用簡短原則說明神的愛與計劃、人的罪與隔絕、耶穌是唯一的道路、以及個人必須領受。與十步手勢、五色珠講的是同一個福音。", "Short principles: God's love and plan, human sin and separation, Jesus as the only way, and a personal response. Same gospel as the gestures and beads.", "Nguyên tắc ngắn: tình yêu và kế hoạch Đức Chúa Trời, tội và sự ngăn cách, Chúa Giê-xu là đường duy nhất, và mỗi người cần tiếp nhận. Cùng Tin Lành với động tác và hạt màu.", "Prinsip singkat: kasih dan rencana Allah, dosa dan keterpisahan, Yesus satu-satunya jalan, dan respons pribadi. Injil yang sama dengan gestur dan manik."),
                    "note": q("一次學一種就好。", "Learn one tool at a time.", "Học một loại một lần là đủ.", "Belajar satu alat saja dulu."),
                },
            ],
            "highlight_cards": [
                {"title": q("三句話見證", "Three-Sentence Testimony", "Lời chứng ba câu", "Kesaksian tiga kalimat"), "body": q("信主前／怎樣信主／信主後——真實、簡短、可練習。", "Before / how I believed / after—honest, short, practiceable.", "Trước / cách tin / sau—thật, ngắn, luyện được.", "Sebelum / bagaimana percaya / sesudah—jujur, singkat, bisa dilatih.")},
                {"title": q("七個留意", "Seven Care Points", "Bảy điều lưu ý", "Tujuh hal diperhatikan"), "body": q("白話、不批評、用「我」、護私隱、不誇大、不指責、少理論。", "Plain words, no criticizing, say I, privacy, no exaggeration, no blame, less theory.", "Lời giản dị, không chỉ trích, dùng tôi, riêng tư, không phóng đại, không đổ lỗi, ít lý thuyết.", "Bahasa sederhana, tanpa kritik, pakai aku, privasi, tanpa melebihkan, tanpa menyalahkan, sedikit teori.")},
                {"title": q("三種工具同一福音", "Three Tools, One Gospel", "Ba công cụ, một Tin Lành", "Tiga alat, satu Injil"), "body": q("十步手勢、五色珠、四個屬靈的原則——擇一練熟即可。", "Ten gestures, five beads, Four Spiritual Laws—master one.", "Mười động tác, năm hạt, bốn nguyên tắc—thành thạo một là đủ.", "Sepuluh gestur, lima manik, Empat Hukum—kuasai satu saja.")},
            ],
            "gestures": [
                {"step": 1, "title": q("1. 捧燈", "1. Hold the lamp", "1. Nâng đèn", "1. Mengangkat lampu"), "cue": q("雙手在胸前輕輕捧著", "Cup both hands gently at the chest", "Hai tay nâng nhẹ trước ngực", "Kedua tangan menopang di dada"), "desc": q("想像把盼望的燈舉高一點給朋友看。", "Imagine lifting the lamp of hope a little for a friend.", "Tưởng tượng nâng đèn hy vọng cho bạn thấy.", "Bayangkan mengangkat lampu pengharapan bagi teman.")},
                {"step": 2, "title": q("2. 先聽", "2. Listen first", "2. Nghe trước", "2. Dengar dulu"), "cue": q("一隻手靠近耳旁", "One hand near the ear", "Một tay đặt gần tai", "Satu tangan dekat telinga"), "desc": q("先花幾分鐘聽對方，再分享。", "Listen a few minutes before sharing.", "Nghe vài phút rồi mới chia sẻ.", "Dengar beberapa menit sebelum berbagi.")},
                {"step": 3, "title": q("3. 指路", "3. Point the way", "3. Chỉ đường", "3. Menunjuk jalan"), "cue": q("手掌向前、溫柔指出", "Palm forward, gently pointing", "Lòng bàn tay chỉ về phía trước nhẹ nhàng", "Telapak tangan menunjuk ke depan dengan lembut"), "desc": q("指向基督，不是指向自己的功勞。", "Point to Christ, not your merit.", "Chỉ về Đấng Christ, không phải công đức mình.", "Arahkan ke Kristus, bukan jasa diri.")},
                {"step": 4, "title": q("4. 交託", "4. Entrust", "4. Phó thác", "4. Menyerahkan"), "cue": q("雙手向上敞開", "Open both hands upward", "Hai tay mở lên trên", "Kedua tangan terbuka ke atas"), "desc": q("把結果交託給神。", "Leave the outcome with God.", "Giao kết quả cho Chúa.", "Serahkan hasil kepada Allah.")},
                {"step": 5, "title": q("5. 同行", "5. Walk with", "5. Đồng hành", "5. Berjalan bersama"), "cue": q("兩手並排向前", "Both hands side by side forward", "Hai tay song song về phía trước", "Kedua tangan sejajar ke depan"), "desc": q("邀請與陪伴，不孤單作戰。", "Invite and accompany; do not fight alone.", "Mời và đồng hành; không chiến đấu một mình.", "Undang dan dampingi; jangan berperang sendirian.")},
            ],
            "child": {
                "parent_tip": q("👨‍👩‍👧 先講「好玩的好消息」再練三句話；不強迫孩子對陌生人講道。", "👨‍👩‍👧 Tell the fun good-news story first, then practice three sentences; never force a child to preach to strangers.", "👨‍👩‍👧 Kể chuyện tin vui vui vẻ trước, rồi luyện ba câu; đừng ép trẻ giảng cho người lạ.", "👨‍👩‍👧 Ceritakan kabar baik yang menyenangkan dulu, lalu latih tiga kalimat; jangan paksa anak berkhotbah ke orang asing."),
                "goals": {
                    "story": q("🎯 明白分享好消息像邀請朋友去好玩又安全的地方。", "🎯 See that sharing good news is like inviting a friend to a fun, safe place.", "🎯 Hiểu chia sẻ tin vui như mời bạn đến chỗ vui và an toàn.", "🎯 Mengerti berbagi kabar baik seperti mengundang teman ke tempat yang menyenangkan dan aman."),
                    "climb": q("🎯 知道不強迫、不吵架。", "🎯 Know: no forcing, no arguing.", "🎯 Biết: không ép, không cãi.", "🎯 Tahu: tanpa memaksa, tanpa bertengkar."),
                    "match": q("🎯 配對五色珠與意思。", "🎯 Match five bead colors to meanings.", "🎯 Ghép năm màu hạt với ý nghĩa.", "🎯 Mencocokkan lima warna manik dengan artinya."),
                },
                "story_frames": [
                    q("1. 小朋友在公園發現一座超好玩又安全的溜滑梯。", "1. A child finds a fun, safe slide at the park.", "1. Một bạn nhỏ tìm thấy cầu trượt vui và an toàn ở công viên.", "1. Seorang anak menemukan perosotan yang seru dan aman di taman."),
                    q("2. 他好想告訴好朋友：「這裡超棒，我們一起去！」", "2. He wants to tell a friend: 'This place is great—let's go together!'", "2. Bạn ấy muốn nói với bạn thân: 'Chỗ này tuyệt, mình đi cùng nhau!'", "2. Ia ingin bilang ke teman: 'Tempat ini keren, yuk pergi bersama!'"),
                    q("3. 分享耶穌的好消息也是一樣：不是拿大聲公逼人。", "3. Sharing Jesus' good news is the same: no megaphone pressure.", "3. Chia sẻ tin vui về Chúa Giê-xu cũng vậy: không dùng loa ép người.", "3. Membagikan kabar baik tentang Yesus sama: tanpa paksaan megafon."),
                    q("4. 用開心、有禮貌的心說出神給的好禮物與好盼望。", "4. Speak God's good gift and hope with joy and manners.", "4. Nói món quà và hy vọng từ Chúa bằng lòng vui và lịch sự.", "4. Sampaikan pemberian dan pengharapan dari Allah dengan sukacita dan sopan."),
                ],
                "activities": [
                    q("🟡 三句話好消息接力：以前我常常…／後來我認識了耶穌…／現在我覺得…你想不想一起聽聽看？", "🟡 Three-sentence relay: I used to… / Later I met Jesus… / Now I feel… want to hear more?", "🟡 Tiếp sức ba câu: Trước tôi thường… / Sau tôi biết Chúa Giê-xu… / Nay tôi thấy… bạn muốn nghe thêm không?", "🟡 Estafet tiga kalimat: Dulu aku sering… / Lalu aku mengenal Yesus… / Sekarang aku merasa… mau dengar lagi?"),
                    q("🟢 五色珠手環：點金黑紅白綠，一顆一顆講故事給家人聽。", "🟢 Five-bead bracelet: tap gold-black-red-white-green and tell each color story to family.", "🟢 Vòng năm hạt: chạm vàng-đen-đỏ-trắng-xanh và kể từng màu cho gia đình.", "🟢 Gelang lima manik: ketuk emas-hitam-merah-putih-hijau dan ceritakan tiap warna ke keluarga."),
                    q("🔵 接上 L1 手勢：把十步做給爸媽看，也是一種分享。", "🔵 Link L1 gestures: show the ten steps to parents as a way to share.", "🔵 Nối động tác L1: làm mười bước cho bố mẹ xem cũng là chia sẻ.", "🔵 Sambung gestur L1: tunjukkan sepuluh langkah ke orang tua sebagai cara berbagi."),
                ],
                "bead_colors": [
                    {"id": "gold", "hex": "#f59e0b", "label": q("金", "Gold", "Vàng", "Emas"), "story": q("天父創造美好的世界", "The Father created a good world", "Cha tạo thế giới tốt đẹp", "Bapa menciptakan dunia yang baik")},
                    {"id": "black", "hex": "#334155", "label": q("黑", "Black", "Đen", "Hitam"), "story": q("人走偏了、做錯事", "People went astray and did wrong", "Con người đi lệch, làm sai", "Manusia menyimpang dan berbuat salah")},
                    {"id": "red", "hex": "#dc2626", "label": q("紅", "Red", "Đỏ", "Merah"), "story": q("耶穌為我們流血、救我們", "Jesus shed His blood and saves us", "Chúa Giê-xu đổ huyết, cứu chúng ta", "Yesus mencurahkan darah dan menyelamatkan kita")},
                    {"id": "white", "hex": "#e2e8f0", "label": q("白", "White", "Trắng", "Putih"), "story": q("心被洗得乾乾淨淨", "Hearts are washed clean", "Lòng được rửa sạch sẽ", "Hati dibasuh hingga bersih")},
                    {"id": "green", "hex": "#16a34a", "label": q("綠", "Green", "Xanh", "Hijau"), "story": q("每天在愛裡長大", "Growing in love every day", "Mỗi ngày lớn lên trong yêu thương", "Tumbuh dalam kasih setiap hari")},
                ],
                "climb_qs": [
                    {"q": q("1. 分享好消息可以像邀請朋友去好玩的地方嗎？", "1. Can sharing good news be like inviting a friend to a fun place?", "1. Chia sẻ tin vui có giống mời bạn đến chỗ vui không?", "1. Apakah berbagi kabar baik bisa seperti mengundang teman ke tempat menyenangkan?"), "ans": True},
                    {"q": q("2. 要用大聲公逼別人一定要聽嗎？", "2. Must we use a megaphone to force people to listen?", "2. Có cần dùng loa ép người khác nghe không?", "2. Haruskah memakai megafon memaksa orang mendengar?"), "ans": False},
                    {"q": q("3. 朋友暫時不想聽，我們還可以做朋友嗎？", "3. If a friend is not ready to listen, can we still be friends?", "3. Nếu bạn chưa muốn nghe, mình vẫn là bạn được không?", "3. Jika teman belum mau mendengar, apakah kita tetap bisa berteman?"), "ans": True},
                    {"q": q("4. 五色珠裡紅色提醒耶穌救我們嗎？", "4. Does the red bead remind us Jesus saves us?", "4. Hạt đỏ có nhắc Chúa Giê-xu cứu chúng ta không?", "4. Apakah manik merah mengingatkan Yesus menyelamatkan kita?"), "ans": True},
                    {"q": q("5. 被拒絕就代表自己很失敗嗎？", "5. Does being turned down mean you failed?", "5. Bị từ chối có nghĩa mình thất bại không?", "5. Apakah ditolak berarti kamu gagal?"), "ans": False},
                ],
                "match_pairs": [
                    {"id": "a", "left": q("💛 金色", "💛 Gold", "💛 Vàng", "💛 Emas"), "right": q("天父創造", "Father creates", "Cha tạo dựng", "Bapa menciptakan")},
                    {"id": "b", "left": q("🖤 黑色", "🖤 Black", "🖤 Đen", "🖤 Hitam"), "right": q("人走偏了", "We went astray", "Người đi lệch", "Manusia menyimpang")},
                    {"id": "c", "left": q("❤️ 紅色", "❤️ Red", "❤️ Đỏ", "❤️ Merah"), "right": q("耶穌拯救", "Jesus saves", "Chúa Giê-xu cứu", "Yesus menyelamatkan")},
                    {"id": "d", "left": q("🤍 白色", "🤍 White", "🤍 Trắng", "🤍 Putih"), "right": q("心被洗淨", "Heart washed clean", "Lòng được rửa", "Hati dibasuh bersih")},
                ],
                "action": q("今天用一句溫柔的話關心一位朋友或家人（例如：「你今天過得開心嗎？」）。", "Today care for a friend or family member with one gentle sentence (e.g., 'Did you have a good day?').", "Hôm nay quan tâm một bạn hoặc người nhà bằng một câu dịu dàng (ví dụ: 'Hôm nay bạn vui không?').", "Hari ini peduli pada teman atau keluarga dengan satu kalimat lembut (misalnya: 'Apakah harimu menyenangkan?')."),
                "reassurance": q("💛 不用怕講錯或被拒絕；尊重別人的心意，微笑說「沒關係，我們還是好朋友」。", "💛 Do not fear mistakes or rejection; respect others and smile, 'It's okay—we are still friends.'", "💛 Đừng sợ nói sai hoặc bị từ chối; tôn trọng người khác và mỉm cười: 'Không sao, mình vẫn là bạn.'", "💛 Jangan takut salah atau ditolak; hormati orang lain dan tersenyum: 'Tidak apa-apa, kita tetap teman.'"),
            },
            "advance": {
                "context": q(
                    "新約常把傳揚福音連於「見證」（martyria）與「福音／好消息」（euangelion）。腓力對拿但業說「你來看」（約 1:45–46）；門徒領受聖靈能力後作見證（徒 1:8）。能講不只是分享感受，更要守住林前 15:3–4 的核心：基督為我們的罪死了、埋葬了、第三天復活了。",
                    "The New Testament links gospel sharing to 'witness' (martyria) and 'good news' (euangelion). Philip told Nathanael, 'Come and see' (Jn 1:45-46); disciples witness after receiving the Spirit (Acts 1:8). Able-to-share means more than feelings: keep the 1 Cor 15:3-4 core—Christ died for our sins, was buried, and rose the third day.",
                    "Tân Ước nối việc rao Tin Lành với 'chứng' (martyria) và 'tin vui' (euangelion). Phi-líp nói với Na-tha-na-ên 'Hãy đến xem' (Giăng 1:45–46); môn đồ làm chứng sau khi nhận Thánh Linh (Công 1:8). 'Biết nói' không chỉ cảm xúc mà giữ cốt lõi 1 Cô 15:3–4.",
                    "Perjanjian Baru menghubungkan pemberitaan dengan 'kesaksian' (martyria) dan 'kabar baik' (euangelion). Filipus berkata kepada Natanael, 'Mari dan lihatlah' (Yoh 1:45-46); murid bersaksi setelah menerima Roh (Kis 1:8). Mampu berbagi bukan hanya perasaan: jaga inti 1 Kor 15:3-4.",
                ),
                "ext_guard": q(
                    "外部詞條只供背景查考，需連線；佈道方法差異依所屬教會立場，不能取代經文與牧者審核。",
                    "External links are background only and need internet; method differences follow your church and do not replace Scripture or pastoral review.",
                    "Liên kết ngoài chỉ tham khảo và cần mạng; khác biệt phương pháp theo hội thánh, không thay Kinh Thánh hay mục sư thẩm định.",
                    "Tautan luar hanya latar belakang dan butuh internet; perbedaan metode mengikuti gereja dan tidak menggantikan Alkitab atau tinjauan gembala.",
                ),
                "word_study": [
                    {
                        "term": q("μαρτυρία（martyria）／見證", "μαρτυρία (martyria) / witness", "μαρτυρία (martyria) / lời chứng", "μαρτυρία (martyria) / kesaksian"),
                        "gloss": q("作見證、指出所見所信", "To bear witness; point to what is seen and believed", "Làm chứng; chỉ về điều đã thấy và tin", "Bersaksi; menunjuk apa yang dilihat dan dipercaya"),
                        "note": q("見證人指向基督，不是炫耀自己。", "A witness points to Christ, not to self-display.", "Người làm chứng chỉ về Đấng Christ, không khoe mình.", "Saksi menunjuk kepada Kristus, bukan memamerkan diri."),
                        "links": [
                            {"href": "https://en.wikipedia.org/wiki/Martyr", "title": q("Wikipedia｜Martyria", "Wikipedia | Martyria", "Wikipedia | Martyria", "Wikipedia | Martyria")},
                            {"href": "https://www.blueletterbible.org/lexicon/g3141/kjv/tr/0-1/", "title": q("BLB｜G3141", "BLB | G3141", "BLB | G3141", "BLB | G3141")},
                        ],
                    },
                    {
                        "term": q("εὐαγγέλιον（euangelion）／福音", "εὐαγγέλιον (euangelion) / gospel", "εὐαγγέλιον (euangelion) / Tin Lành", "εὐαγγέλιον (euangelion) / Injil"),
                        "gloss": q("好消息：神在基督裡的救贖", "Good news: God's salvation in Christ", "Tin vui: sự cứu rỗi của Đức Chúa Trời trong Đấng Christ", "Kabar baik: keselamatan Allah dalam Kristus"),
                        "note": q("好消息有核心內容，不只是勵志口號。", "Good news has core content, not mere motivational slogans.", "Tin vui có nội dung cốt lõi, không chỉ khẩu hiệu.", "Kabar baik punya inti, bukan sekadar slogan motivasi."),
                        "links": [
                            {"href": "https://en.wikipedia.org/wiki/The_gospel", "title": q("Wikipedia｜Gospel", "Wikipedia | Gospel", "Wikipedia | Gospel", "Wikipedia | Gospel")},
                            {"href": "https://www.blueletterbible.org/lexicon/g2098/kjv/tr/0-1/", "title": q("BLB｜G2098", "BLB | G2098", "BLB | G2098", "BLB | G2098")},
                        ],
                    },
                ],
                "tensions": [
                    {"title": q("清楚核心 vs 尊重自由", "Clear core vs free response", "Cốt lõi rõ vs tự do đáp ứng", "Inti jelas vs respons bebas"), "body": q("把救恩說清楚，但不靠情緒勒索或辯論贏人；回應交託給神。", "Speak salvation clearly without emotional coercion or debate wins; leave response with God.", "Nói rõ cứu rỗi, không ép cảm xúc hay thắng tranh luận; giao đáp ứng cho Chúa.", "Sampaikan keselamatan jelas tanpa paksaan emosi atau menang debat; serahkan respons kepada Allah.")},
                    {"title": q("個人見證 vs 群體同行", "Personal witness vs community", "Lời chứng cá nhân vs cộng đồng", "Kesaksian pribadi vs komunitas"), "body": q("見證扎根教會與門訓，不是孤軍業績。", "Witness is rooted in church and discipleship, not lone performance metrics.", "Lời chứng bám hội thánh và môn đồ hóa, không phải thành tích cá nhân.", "Kesaksian berakar di gereja dan pemuridan, bukan metrik prestasi sendirian.")},
                ],
                "god_views": [
                    {"w": q("佈道＝推銷數字", "Evangelism = sales numbers", "Truyền giảng = con số bán", "Penginjilan = angka jualan"), "t": q("忠心分享，結果交託神", "Faithful sharing; results with God", "Trung tín chia sẻ; kết quả thuộc về Chúa", "Setia berbagi; hasil pada Allah")},
                    {"w": q("必須辯論贏才算", "Must win debates", "Phải thắng tranh luận mới tính", "Harus menang debat"), "t": q("先傾聽，溫柔回答", "Listen first; answer gently", "Nghe trước; trả lời dịu dàng", "Dengar dulu; jawab dengan lembut")},
                    {"w": q("只談感覺不談十字架", "Feelings only, no Cross", "Chỉ cảm xúc, không Thập tự", "Hanya perasaan, tanpa Salib"), "t": q("守住死、埋葬、復活的核心", "Keep death, burial, resurrection", "Giữ chết, chôn, sống lại", "Jaga mati, dikubur, bangkit")},
                ],
                "reflection_qs": [
                    q("「你來看」的邀請與林前 15:3–4 的核心，實際分享時如何平衡？", "How do you balance 'Come and see' with the 1 Cor 15:3-4 core when sharing?", "Làm sao cân bằng lời mời 'Hãy đến xem' với cốt lõi 1 Cô 15:3–4 khi chia sẻ?", "Bagaimana menyeimbangkan 'Mari dan lihatlah' dengan inti 1 Kor 15:3-4 saat berbagi?"),
                    q("對方尖銳質疑時，為何先傾聽比急著說服更貼近見證本質？", "When someone pushes back sharply, why is listening first closer to true witness than rushing to persuade?", "Khi bị chất vấn gay gắt, vì sao nghe trước sát bản chất làm chứng hơn ép thuyết phục?", "Saat ada sanggahan tajam, mengapa mendengar dulu lebih dekat pada kesaksian sejati daripada buru-buru meyakinkan?"),
                    q("如何避免把佈道法變成制式話術或業績壓力？", "How do you keep methods from becoming scripts or performance pressure?", "Làm sao tránh biến phương pháp thành kịch bản cứng hoặc áp lực thành tích?", "Bagaimana mencegah metode jadi skrip kaku atau tekanan prestasi?"),
                ],
            },
            "appendix": {
                "child_facilitation": q(
                    "🧒 先說溜滑梯故事，再玩五色珠與三句話接力；不強迫上台，不統計誰講得最好。",
                    "🧒 Tell the slide story first, then beads and three-sentence relay; no forced stage time, no ranking speakers.",
                    "🧒 Kể chuyện cầu trượt trước, rồi hạt màu và tiếp sức ba câu; không ép lên sân khấu, không xếp hạng.",
                    "🧒 Ceritakan perosotan dulu, lalu manik dan estafet tiga kalimat; tanpa memaksa naik panggung, tanpa peringkat.",
                ),
                "schedule": [
                    q("00–05' 暖身：自然分享 vs 強迫推銷。", "00-05' Warm-up: natural share vs hard sell.", "00-05' Khởi động: chia sẻ tự nhiên vs ép buộc.", "00-05' Pemanasan: berbagi alami vs memaksa."),
                    q("05–15' 共讀課文：好消息不是推銷稿；圈出有感句。", "05-15' Read: good news is not a sales pitch; circle a line that speaks.", "05-15' Đọc: tin vui không phải bán hàng; khoanh câu chạm lòng.", "05-15' Baca: kabar baik bukan jualan; lingkari kalimat yang menyentuh."),
                    q("15–25' 低壓練習三句話見證（自願）。", "15-25' Low-pressure three-sentence practice (voluntary).", "15-25' Luyện ba câu nhẹ nhàng (tự nguyện).", "15-25' Latihan tiga kalimat santai (sukarela)."),
                    q("25–35' 生活行動與簡短禱告。", "25-35' Life action and short prayer.", "25-35' Hành động đời sống và cầu nguyện ngắn.", "25-35' Tindakan hidup dan doa singkat."),
                ],
                "worship_guide": q(
                    "⛪ 本課對應見證分享與歡迎新朋友。下一次主日主動打招呼、陪坐、會後介紹一位同工——這就是安得烈行動的「陪伴」。誰可上台見證依所屬教會程序。",
                    "⛪ This lesson matches testimony and welcoming newcomers. Next Sunday: greet, sit with, and introduce a teammate after service—Andrew Action 'accompany'. Who speaks on stage follows your church's order.",
                    "⛪ Bài này ứng với lời chứng và chào bạn mới. Chúa Nhật tới: chào, ngồi cùng, giới thiệu một đồng công sau lễ—bước 'đồng hành' của An-đrê. Ai lên sân khấu theo chương trình hội thánh.",
                    "⛪ Pelajaran ini sesuai kesaksian dan menyambut pendatang baru. Minggu depan: sapa, duduk bersama, perkenalkan rekan setelah ibadah—langkah 'mendampingi' Andreas. Siapa naik panggung mengikuti tata gereja.",
                ),
                "props": q(
                    "道具：對比圖卡、紙筆、五色珠或彩色圓貼、計時器；不需要決志統計表。",
                    "Props: contrast cards, paper, five beads or color dots, timer; no decision tally sheets.",
                    "Đạo cụ: thẻ đối chiếu, giấy bút, năm hạt hoặc chấm màu, đồng hồ; không cần bảng đếm quyết định.",
                    "Alat: kartu kontras, kertas pena, lima manik atau stiker warna, timer; tanpa lembar hitung keputusan.",
                ),
                "tools": [
                    q("安得烈行動五步：認領（名單自留不公開）→ 代禱 → 關懷 → 邀請 → 陪伴（接上 L6 跟進）。", "Andrew Action five steps: recognize (private list) → pray → care → invite → accompany (link to L6 follow-up).", "Năm bước An-đrê: nhận lãnh (danh sách riêng) → cầu thay → quan tâm → mời → đồng hành (nối L6).", "Lima langkah Andreas: mengenali (daftar pribadi) → doa → peduli → undang → dampingi (sambung L6)."),
                    q("三分鐘見證工作坊：兩人一組寫三段，用七個留意互查。", "Three-minute workshop: pairs write three parts; check with the seven care points.", "Xưởng lời chứng ba phút: cặp viết ba phần; kiểm bằng bảy lưu ý.", "Bengkel tiga menit: berpasangan tulis tiga bagian; cek dengan tujuh perhatian."),
                    q("個人佈道分寸：不辯論；不知道就說下次再聊；一對一盡量同性別、年齡相近。", "Personal sharing boundaries: no debate; if unsure, talk next time; one-to-one prefer same gender and similar age.", "Phân biên cá nhân: không tranh luận; không biết thì hẹn lần sau; một-một ưu tiên cùng giới, tuổi gần.", "Batas berbagi pribadi: tanpa debat; jika tidak tahu, lain kali; satu-satu utamakan gender sama dan usia dekat."),
                ],
                "sticking_points": [
                    {"q": q("卡點 A：我才剛信不久，怎麼敢講？", "Point A: I just believed; how dare I speak?", "Điểm A: Tôi mới tin, sao dám nói?", "Kendala A: Baru percaya, berani bicara?"), "a": q("你只要誠實說以前／遇見／如今，不必當神學老師。", "Just honestly say before / meeting / now; you need not be a theology teacher.", "Chỉ cần nói thật trước / gặp / nay; không cần làm giáo sư thần học.", "Cukup jujur bilang sebelum / bertemu / kini; tidak perlu jadi guru teologi.")},
                    {"q": q("卡點 B：怕被笑、被拒絕。", "Point B: Fear of mockery or rejection.", "Điểm B: Sợ bị cười, bị từ chối.", "Kendala B: Takut diejek atau ditolak."), "a": q("先關心、先聽；對方現在不想聽也不算失敗，仍可愛他、為他禱告。", "Care and listen first; if they are not ready, you did not fail—keep loving and praying.", "Quan tâm và nghe trước; nếu họ chưa muốn nghe, bạn không thất bại—vẫn yêu và cầu nguyện.", "Peduli dan dengar dulu; jika belum mau mendengar, kamu tidak gagal—tetap mengasihi dan berdoa.")},
                    {"q": q("卡點 C：答不出苦難問題怎麼辦？", "Point C: What if I cannot answer suffering questions?", "Điểm C: Không trả lời được câu hỏi về khổ nạn?", "Kendala C: Tidak bisa jawab pertanyaan penderitaan?"), "a": q("誠實說「我也想知道，我去問問，下次再聊」——分享的是耶穌，不是贏辯論。", "Honestly say you'll ask and talk next time—you share Jesus, not a debate win.", "Thành thật nói sẽ hỏi rồi nói tiếp lần sau—bạn chia sẻ Chúa Giê-xu, không thắng tranh luận.", "Jujur bilang akan bertanya dan bicara lain kali—kamu membagikan Yesus, bukan menang debat.")},
                    {"q": q("卡點 D：學員講出沉重過往（受虐、成癮）時？", "Point D: When a learner shares heavy past (abuse, addiction)?", "Điểm D: Khi học viên chia sẻ quá khứ nặng (xâm hại, nghiện)?", "Kendala D: Saat peserta berbagi masa lalu berat (kekerasan, kecanduan)?"), "a": q("先接住：「謝謝你信任地說出來。」不追問細節，會後轉介。", "Receive first: 'Thank you for trusting us.' No probing details; refer afterward.", "Đón nhận trước: 'Cảm ơn bạn tin tưởng nói ra.' Không gặng hỏi; chuyển tuyến sau.", "Terima dulu: 'Terima kasih sudah mempercayai kami.' Jangan mengorek; rujuk setelahnya.")},
                ],
                "excuses": [
                    {"q": q("1. 每個宗教都一樣。", "1. All religions are the same.", "1. Mọi tôn giáo đều giống nhau.", "1. Semua agama sama."), "a": q("先聽對方為何這樣想，再溫柔分享你遇見的基督死而復活。", "Listen why they think so, then gently share Christ crucified and risen whom you met.", "Hãy nghe vì sao họ nghĩ vậy, rồi dịu dàng chia sẻ Đấng Christ chết và sống lại bạn gặp.", "Dengar mengapa mereka berpikir begitu, lalu lembut bagikan Kristus yang mati dan bangkit yang kau temui.")},
                    {"q": q("2. 我不會講大道理。", "2. I cannot speak deep theology.", "2. Tôi không biết nói thần học sâu.", "2. Aku tidak bisa teologi dalam."), "a": q("三句話見證就夠；重點是真實，不是術語。", "A three-sentence testimony is enough; honesty matters more than jargon.", "Ba câu lời chứng là đủ; thành thật quan trọng hơn thuật ngữ.", "Kesaksian tiga kalimat cukup; kejujuran lebih penting daripada istilah.")},
                    {"q": q("3. 被拒絕就很丟臉。", "3. Rejection is shameful.", "3. Bị từ chối thật xấu hổ.", "3. Ditolak itu memalukan."), "a": q("結果交託神；尊重對方的「現在不想聽」仍是愛。", "Leave results with God; respecting 'not now' is still love.", "Giao kết quả cho Chúa; tôn trọng 'chưa muốn nghe' vẫn là yêu.", "Serahkan hasil kepada Allah; menghormati 'belum mau mendengar' tetap kasih.")},
                    {"q": q("4. 一定要一次講完整套工具。", "4. I must use every tool at once.", "4. Phải dùng hết mọi công cụ một lần.", "4. Harus memakai semua alat sekaligus."), "a": q("一次學一種就好：手勢、五色珠或四個屬靈原則擇一。", "Learn one at a time: gestures, beads, or Four Laws—pick one.", "Học một loại: động tác, hạt màu hoặc bốn nguyên tắc—chọn một.", "Belajar satu: gestur, manik, atau Empat Hukum—pilih satu.")},
                ],
                "do_not_use_redbox": q(
                    "🛡️ 刻意不採用：① 不統計誰帶了幾人決志；② 不用「今晚離世」或地獄畫面施壓；③ 不強迫上台或跟讀；④ 不把佈道當業績比賽；⑤ 見證上台安排依所屬教會程序。",
                    "🛡️ Do Not Use: (1) no counting who led how many decisions; (2) no 'if you die tonight' or hell-scare pressure; (3) no forced stage or forced repeating; (4) no treating witness as a performance contest; (5) stage testimony follows your church's order.",
                    "🛡️ Không dùng: (1) không đếm ai dẫn bao nhiêu quyết định; (2) không ép bằng 'nếu tối nay chết' hay hình ảnh địa ngục; (3) không ép lên sân khấu hay nói theo; (4) không biến làm chứng thành cuộc thi thành tích; (5) lên sân khấu theo chương trình hội thánh.",
                    "🛡️ Jangan gunakan: (1) tanpa menghitung siapa membawa berapa keputusan; (2) tanpa tekanan 'jika malam ini mati' atau gambaran neraka; (3) tanpa memaksa panggung atau mengulang; (4) tanpa menjadikan kesaksian kontes prestasi; (5) kesaksian panggung mengikuti tata gereja.",
                ),
                "safety_lines": [
                    q(
                        "① 先接住、不追問、會後轉介：若學員分享受虐、成癮或其他沉重創傷，不在現場逼問細節，也不用「只要信就沒事」帶過。",
                        "1. Receive, do not probe, refer afterward: if a learner shares abuse, addiction, or other heavy trauma, do not press for details or dismiss with 'just believe'.",
                        "1. Đón nhận, không gặng hỏi, chuyển tuyến sau: nếu học viên chia sẻ xâm hại, nghiện hoặc tổn thương nặng, không ép hỏi chi tiết, không nói 'chỉ cần tin là ổn'.",
                        "1. Terima, jangan mengorek, rujuk setelahnya: jika peserta berbagi kekerasan, kecanduan, atau trauma berat, jangan tekan rincian atau bilang 'asal percaya pasti baik'.",
                    ),
                    q(
                        "② 危機情況不等會後：未成年人受虐或明確自傷／自殺危險訊號，立即啟動教牧緊急關懷並聯繫保護／專業管道。",
                        "2. Crisis does not wait: minor abuse or clear self-harm/suicide danger signs require immediate pastoral emergency care and protection/professional channels.",
                        "2. Khủng hoảng không chờ: xâm hại trẻ vị thành niên hoặc tín hiệu tự hại/tự tử rõ ràng cần chăm sóc mục vụ khẩn cấp và kênh bảo vệ/chuyên môn ngay.",
                        "2. Krisis tidak menunggu: kekerasan terhadap anak atau tanda bahaya menyakiti diri/bunuh diri yang jelas membutuhkan pendampingan pastoral darurat dan saluran perlindungan/profesional segera.",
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
    print(f"OK {OUT_JSON.relative_to(ROOT)} ({OUT_JSON.stat().st_size} B) hash={digest}")


if __name__ == "__main__":
    main()
