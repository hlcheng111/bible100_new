# -*- coding: utf-8 -*-
"""Build bespoke V2 4-language study pack for T4-T1-L3 (The Only Son & the Cross).

Pulls 100% verbatim official Scriptures directly from js/b100_canon_verses.js
(CUV Traditional / KJV / VI 1934 / ID AYT), computes SHA-256 content_hash, and writes:
  - languages/interactive/t4/packs/T4-T1-L3_study_pack.json
  - languages/interactive/t4/packs/T4-T1-L3_study_pack.js  (offline file://, zero fetch)

Run: python scripts/build_t1_l3_study_pack.py
"""
from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CANON_JS = ROOT / "js" / "b100_canon_verses.js"
OUT_DIR = ROOT / "languages" / "interactive" / "t4" / "packs"
OUT_JSON = OUT_DIR / "T4-T1-L3_study_pack.json"
OUT_JS = OUT_DIR / "T4-T1-L3_study_pack.js"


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
    need_keys = ("43:14:6", "44:4:12", "45:5:8", "60:3:18")
    for k in need_keys:
        if k not in verses:
            raise KeyError(f"Missing required canonical verse key {k} in js/b100_canon_verses.js")

    v_primary = verses["43:14:6"]
    scripture_primary = {
        "key": "43:14:6",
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
        "unit_id": "T4-T1-L3",
        "pillar": "P1",
        "module": "T4_四寶",
        "title": q(
            "獨生子與十字架",
            "The Only Son & the Cross",
            "Con Một Và Thập Tự Giá",
            "Anak Tunggal Dan Salib",
        ),
        "updated": "2026-12-11",
        "assets": {
            "hero_webp": "assets/t1/T4-T1-L3_hero_notext.webp",
            "hero_images": {
                "default": "assets/t1/T4-T1-L3_hero_notext.webp",
                "child": "assets/t1/kids/T4-T1-L3_child_story.webp",
                "advance": "assets/t1/T4-T1-L3_hero_notext.webp",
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
            "note": "經文 100% 取自 js/b100_canon_verses.js；非經文之 EN／VI／ID 教學文字為 AI 暫譯｜待人審。",
        },
        "scripture_primary": scripture_primary,
        "memory_verse_keys": list(need_keys),
        "can_do": q(
            "能用「十架成橋」說明耶穌是唯一救法，並分辨神人和好與人際和好的方向。",
            "Explain how the Cross becomes the bridge of salvation and distinguish vertical and horizontal reconciliation.",
            "Giải thích Thập tự giá trở thành nhịp cầu cứu rỗi và phân biệt sự hòa giải với Chúa cùng với con người.",
            "Menjelaskan Salib sebagai jembatan keselamatan serta membedakan pendamaian dengan Allah dan dengan sesama.",
        ),
        "hymn_refs": [
            q("《十字架永是我的榮耀》", "The Old Rugged Cross", "Thập Tự Xưa", "Salib Tua"),
            q("《寶架清影》", "When I Survey the Wondrous Cross", "Khi Tôi Nhìn Thập Tự Giá", "Bila Kurenungkan Salib-Nya"),
            q("《奇異恩典》", "Amazing Grace", "Ân Điển Diệu Kỳ", "Anugerah Ajaib"),
        ],
        "rag_safety": {
            "canon_verse_locked": True,
            "pastor_review_required": False,
            "audience_level": "all",
            "do_not_teach_boundary": q(
                "不以血腥畫面恐嚇、不逼哭、不逼公開創傷；談十架時以基督主動的愛與和好為中心，遇創傷立即轉介。",
                "No graphic fear, forced tears, or public trauma disclosure; center the Cross on Christ's willing love and refer trauma safely.",
                "Không dùng hình ảnh đẫm máu để hù dọa, không ép khóc hay kể tổn thương; đặt tình yêu tự nguyện của Đấng Christ làm trung tâm.",
                "Jangan memakai gambaran berdarah untuk menakut-nakuti, memaksa tangis, atau membuka trauma; pusatkan pada kasih Kristus yang rela.",
            ),
        },
        "slides": [
            {
                "slide_no": 1,
                "layout": "hero",
                "title": q("獨生子與十字架", "The Only Son & the Cross", "Con Một Và Thập Tự Giá", "Anak Tunggal Dan Salib"),
                "bullets": {
                    "zh-Hant": ["人的努力撞上鴻溝", "神的兒子親自走下來"],
                    "en": ["Human effort meets a gap", "God's Son comes down to us"],
                    "vi": ["Nỗ lực con người gặp vực sâu", "Con Đức Chúa Trời xuống với chúng ta"],
                    "id": ["Usaha manusia terbentur jurang", "Anak Allah turun mendatangi kita"],
                },
                "speaker_note": q(
                    "用三步十架橋開場：撞壁、降下、成橋；不使用血腥細節。",
                    "Open with the three-step Cross bridge: wall, descent, bridge—without graphic detail.",
                    "Mở đầu bằng ba bước: bức tường, đi xuống, nhịp cầu—không dùng chi tiết gây sợ.",
                    "Buka dengan tiga langkah: tembok, turun, jembatan—tanpa rincian mengerikan.",
                ),
            },
            {
                "slide_no": 2,
                "layout": "content",
                "title": q("耶穌是道路", "Jesus Is the Way", "Chúa Giê-xu Là Con Đường", "Yesus Adalah Jalan"),
                "bullets": {
                    "zh-Hant": ["救恩不是多選一", "名字本身不能當功德"],
                    "en": ["Salvation is not one option among many", "A religious label cannot earn rescue"],
                    "vi": ["Sự cứu rỗi không phải một lựa chọn tùy ý", "Danh xưng tôn giáo không mua được ơn cứu rỗi"],
                    "id": ["Keselamatan bukan salah satu pilihan", "Label agama tidak dapat membeli keselamatan"],
                },
                "speaker_note": q(
                    "以約翰福音 14:6 與使徒行傳 4:12 說明救恩在基督裡，語氣堅定而尊重。",
                    "Use John 14:6 and Acts 4:12 to locate salvation in Christ with conviction and respect.",
                    "Dùng Giăng 14:6 và Công vụ 4:12 để trình bày sự cứu rỗi trong Đấng Christ cách vững vàng và tôn trọng.",
                    "Gunakan Yohanes 14:6 dan Kisah 4:12 untuk menjelaskan keselamatan dalam Kristus dengan tegas dan hormat.",
                ),
            },
            {
                "slide_no": 3,
                "layout": "content",
                "title": q("神先愛，基督代我們死", "God Loved First", "Đức Chúa Trời Yêu Trước", "Allah Lebih Dahulu Mengasihi"),
                "bullets": {
                    "zh-Hant": ["十架顯明主動的愛", "代贖不是交換功德"],
                    "en": ["The Cross reveals initiating love", "Atonement is not a merit exchange"],
                    "vi": ["Thập tự bày tỏ tình yêu đi bước trước", "Sự chuộc tội không phải đổi công đức"],
                    "id": ["Salib menyatakan kasih yang lebih dahulu", "Penebusan bukan pertukaran jasa"],
                },
                "speaker_note": q(
                    "羅馬書 5:8 的次序是：我們仍作罪人時，基督已為我們死。",
                    "Keep Romans 5:8 in order: while we were still sinners, Christ died for us.",
                    "Giữ đúng thứ tự Rô-ma 5:8: khi chúng ta còn là tội nhân, Đấng Christ đã chết thay.",
                    "Jaga urutan Roma 5:8: ketika kita masih berdosa, Kristus telah mati bagi kita.",
                ),
            },
            {
                "slide_no": 4,
                "layout": "content",
                "title": q("十架帶來兩種和好", "Two Directions of Reconciliation", "Hai Chiều Hòa Giải", "Dua Arah Pendamaian"),
                "bullets": {
                    "zh-Hant": ["向上：人與神和好", "向外：彼此走向和平"],
                    "en": ["Vertical: reconciled to God", "Horizontal: pursue peace with people"],
                    "vi": ["Chiều dọc: hòa thuận với Đức Chúa Trời", "Chiều ngang: tìm hòa bình với nhau"],
                    "id": ["Vertikal: didamaikan dengan Allah", "Horizontal: mengejar damai dengan sesama"],
                },
                "speaker_note": q(
                    "彼得前書 3:18 是正式展示經文；歌羅西書 1:20 只作延伸教學，不冒充本課鎖定經文。",
                    "Use 1 Peter 3:18 as the formal verse; Colossians 1:20 is teaching context, not a locked pack quotation.",
                    "Dùng 1 Phi-e-rơ 3:18 làm câu chính; Cô-lô-se 1:20 chỉ là bối cảnh giảng dạy.",
                    "Gunakan 1 Petrus 3:18 sebagai ayat resmi; Kolose 1:20 hanya konteks pengajaran.",
                ),
            },
        ],
        "flashcards": [
            {
                "id": "l3-fc-1",
                "verse_key": "43:14:6",
                "front": q("耶穌如何介紹自己？", "How did Jesus describe Himself?", "Chúa Giê-xu giới thiệu chính Ngài thế nào?", "Bagaimana Yesus menjelaskan diri-Nya?"),
                "back": q("祂是道路、真理、生命；人到父那裡去是藉著祂。", "He is the way, the truth, and the life; we come to the Father through Him.", "Ngài là đường đi, lẽ thật và sự sống; chúng ta đến cùng Cha bởi Ngài.", "Ia adalah jalan, kebenaran, dan hidup; kita datang kepada Bapa melalui-Nya."),
            },
            {
                "id": "l3-fc-2",
                "verse_key": "44:4:12",
                "front": q("為何自己的功德不能成橋？", "Why can our merit not become the bridge?", "Vì sao công đức của ta không thể làm nhịp cầu?", "Mengapa jasa kita tidak dapat menjadi jembatan?"),
                "back": q("救恩不在人的功德或名號裡，而在神所賜的救主耶穌裡。", "Salvation rests not in human merit or labels, but in Jesus, God's given Savior.", "Sự cứu rỗi không ở công đức hay danh xưng con người, nhưng ở Chúa Giê-xu.", "Keselamatan bukan pada jasa atau label manusia, melainkan dalam Yesus."),
            },
            {
                "id": "l3-fc-3",
                "verse_key": "45:5:8",
                "front": q("十字架先顯明誰的行動？", "Whose action does the Cross reveal first?", "Thập tự giá trước hết bày tỏ hành động của ai?", "Tindakan siapa yang pertama dinyatakan Salib?"),
                "back": q("神先愛我們；基督在我們仍軟弱時已為我們付上代價。", "God loved first; Christ bore the cost while we were still helpless.", "Đức Chúa Trời yêu trước; Đấng Christ trả giá khi chúng ta còn yếu đuối.", "Allah lebih dahulu mengasihi; Kristus menanggung harga saat kita masih lemah."),
            },
            {
                "id": "l3-fc-4",
                "verse_key": "60:3:18",
                "front": q("十架橋帶來哪兩種和好？", "What two reconciliations flow from the Cross?", "Hai sự hòa giải nào tuôn chảy từ Thập tự?", "Dua pendamaian apa yang mengalir dari Salib?"),
                "back": q("先藉基督與神和好，再學習以恩典和真理修復人際關係。", "First reconciliation with God through Christ, then grace-shaped repair with people.", "Trước hết hòa thuận với Đức Chúa Trời qua Đấng Christ, rồi học phục hồi với con người.", "Pertama didamaikan dengan Allah melalui Kristus, lalu belajar memulihkan relasi."),
            },
        ],
        "quiz": [
            {
                "id": "l3-q1",
                "verse_key": "43:14:6",
                "question": q("耶穌所說通往父的道路是什麼？", "What is the way to the Father?", "Con đường đến cùng Cha là gì?", "Apakah jalan kepada Bapa?"),
                "options": {
                    "zh-Hant": ["累積足夠功德", "藉著耶穌基督", "加入最多活動", "從不承認需要"],
                    "en": ["Earn enough merit", "Through Jesus Christ", "Join the most activities", "Never admit need"],
                    "vi": ["Tích đủ công đức", "Qua Chúa Giê-xu Christ", "Tham gia nhiều hoạt động", "Không bao giờ nhận mình cần Chúa"],
                    "id": ["Mengumpulkan cukup jasa", "Melalui Yesus Kristus", "Mengikuti paling banyak kegiatan", "Tidak pernah mengaku butuh"],
                },
                "answer_index": 1,
                "explanation": q("耶穌不是只指路，祂自己就是道路。", "Jesus does not merely point to a road; He is the Way.", "Chúa Giê-xu không chỉ đường; chính Ngài là Con Đường.", "Yesus bukan sekadar menunjukkan jalan; Ia adalah Jalan."),
            },
            {
                "id": "l3-q2",
                "verse_key": "45:5:8",
                "question": q("羅馬書 5:8 顯明神何時愛我們？", "When did God show His love in Romans 5:8?", "Rô-ma 5:8 cho thấy Chúa yêu ta khi nào?", "Kapan Allah menunjukkan kasih-Nya dalam Roma 5:8?"),
                "options": {
                    "zh-Hant": ["等我們完全改好", "我們仍作罪人時", "只有成功時", "付清功德後"],
                    "en": ["After we became perfect", "While we were still sinners", "Only when successful", "After paying with merit"],
                    "vi": ["Sau khi ta hoàn hảo", "Khi ta còn là tội nhân", "Chỉ khi thành công", "Sau khi trả đủ công đức"],
                    "id": ["Sesudah kita sempurna", "Ketika kita masih berdosa", "Hanya ketika berhasil", "Setelah membayar dengan jasa"],
                },
                "answer_index": 1,
                "explanation": q("十架的愛是神先走向我們，不是我們先配得。", "The love of the Cross moves toward us before we deserve it.", "Tình yêu Thập tự đến với chúng ta trước khi ta xứng đáng.", "Kasih Salib mendatangi kita sebelum kita layak."),
            },
            {
                "id": "l3-q3",
                "verse_key": "60:3:18",
                "question": q("十架橋的橫向一臂提醒什麼？", "What does the horizontal arm remind us?", "Thanh ngang Thập tự nhắc ta điều gì?", "Apa yang diingatkan lengan horizontal Salib?"),
                "options": {
                    "zh-Hant": ["忽略所有傷害", "在安全與真理中學習和好", "強迫受害者見加害者", "關係不用界線"],
                    "en": ["Ignore all harm", "Pursue repair with truth and safety", "Force victims to meet abusers", "Relationships need no boundaries"],
                    "vi": ["Bỏ qua mọi tổn thương", "Tìm phục hồi trong sự thật và an toàn", "Ép nạn nhân gặp người gây hại", "Quan hệ không cần ranh giới"],
                    "id": ["Mengabaikan semua luka", "Mengejar pemulihan dalam kebenaran dan keamanan", "Memaksa korban menemui pelaku", "Relasi tidak perlu batas"],
                },
                "answer_index": 1,
                "explanation": q("基督的和好不取消真理、安全與健康界線。", "Christ-shaped reconciliation never removes truth, safety, or healthy boundaries.", "Sự hòa giải trong Đấng Christ không bỏ qua sự thật, an toàn và ranh giới.", "Pendamaian dalam Kristus tidak menghapus kebenaran, keamanan, dan batas sehat."),
            },
            {
                "id": "l3-q4",
                "verse_key": "44:4:12",
                "question": q("下列哪一句最合乎本課？", "Which statement best fits this lesson?", "Câu nào phù hợp nhất với bài học?", "Pernyataan mana paling sesuai?"),
                "options": {
                    "zh-Hant": ["宗教表現能買救恩", "救恩在耶穌裡，是白白恩典", "哭得多就更得救", "名字寫下便自動得救"],
                    "en": ["Religious performance buys salvation", "Salvation is grace in Jesus", "More tears earn more rescue", "Writing a name saves automatically"],
                    "vi": ["Thành tích tôn giáo mua được cứu rỗi", "Sự cứu rỗi là ân điển trong Chúa Giê-xu", "Khóc nhiều thì được cứu hơn", "Viết tên là tự động được cứu"],
                    "id": ["Prestasi agama membeli keselamatan", "Keselamatan adalah anugerah dalam Yesus", "Lebih banyak tangis lebih menyelamatkan", "Menulis nama otomatis menyelamatkan"],
                },
                "answer_index": 1,
                "explanation": q("寫名字是安靜回應愛的教具，不是得救公式。", "The name card is a gentle response tool, not a salvation formula.", "Thẻ tên là công cụ đáp lại tình yêu, không phải công thức cứu rỗi.", "Kartu nama adalah sarana merespons kasih, bukan rumus keselamatan."),
            },
        ],
        "proto_content": {
            "hero_lead": q(
                "當人的好行為、功德與宗教努力都跨不過罪的鴻溝，神沒有站在遠處責備；祂的獨生子親自走下來，讓十字架成為回家的橋。",
                "When good deeds, merit, and religion cannot cross the gap, God does not remain distant; His Only Son comes down and makes the Cross our bridge home.",
                "Khi việc lành, công đức và nỗ lực tôn giáo không vượt được vực sâu, Con Một của Đức Chúa Trời đi xuống và biến Thập tự thành nhịp cầu về nhà.",
                "Ketika perbuatan baik, jasa, dan usaha agama tidak mampu menyeberangi jurang, Anak Tunggal Allah turun dan menjadikan Salib jembatan pulang.",
            ),
            "worship_bridge": q(
                "⛪ 主日敬拜對應：聖餐——記念基督為我們捨身的愛，依所屬教會立場與程序領受。",
                "⛪ Sunday Worship Bridge: Holy Communion—remember Christ's self-giving love according to your church's teaching and practice.",
                "⛪ Nhịp cầu thờ phượng: Tiệc Thánh—tưởng nhớ tình yêu hy sinh của Đấng Christ theo giáo huấn và nghi thức hội thánh.",
                "⛪ Jembatan ibadah: Perjamuan Kudus—mengingat kasih pengorbanan Kristus sesuai ajaran dan tata gereja.",
            ),
            "take_home": q(
                "十字架不是叫人害怕的刑具圖，而是神的兒子親自承擔、把我們帶回父懷中的愛之橋。",
                "The Cross is not a picture used to terrify; it is the bridge of love built by the Son who bears our cost and brings us to the Father.",
                "Thập tự không phải hình ảnh để hù dọa, nhưng là nhịp cầu tình yêu do Con Đức Chúa Trời gánh thay và đưa ta về với Cha.",
                "Salib bukan gambar untuk menakut-nakuti, melainkan jembatan kasih yang dibangun Anak Allah untuk membawa kita kepada Bapa.",
            ),
            "one_action": q(
                "今晚把自己的名字輕輕放進這句話：「耶穌為你，也為我。」安靜感謝祂一分鐘。",
                "Tonight place your name gently into this sentence: 'Jesus, for you and for me,' and thank Him quietly for one minute.",
                "Tối nay hãy đặt tên mình vào câu: 'Chúa Giê-xu vì bạn và vì tôi,' rồi yên lặng cảm tạ Ngài một phút.",
                "Malam ini letakkan namamu dalam kalimat: 'Yesus, bagi kamu dan bagiku,' lalu bersyukur dalam hening satu menit.",
            ),
            "prayer_std": q(
                "主耶穌，謝謝你不是遠遠指路，而是親自成為道路；謝謝你在十字架上顯明神的愛，使我能回到父面前。求你教我領受恩典，也在真理與安全中作和平的人。阿們。",
                "Lord Jesus, thank You for not merely pointing to a way but becoming the Way. Thank You for revealing God's love at the Cross and bringing me to the Father. Teach me to receive grace and pursue peace with truth and safety. Amen.",
                "Lạy Chúa Giê-xu, cảm ơn Ngài không chỉ đường nhưng chính là Con Đường. Cảm ơn Ngài bày tỏ tình yêu Đức Chúa Trời nơi Thập tự. Xin dạy con nhận ân điển và sống hòa bình trong sự thật cùng an toàn. A-men.",
                "Tuhan Yesus, terima kasih Engkau bukan hanya menunjukkan jalan tetapi menjadi Jalan. Terima kasih menyatakan kasih Allah di Salib. Ajarku menerima anugerah dan mengejar damai dalam kebenaran serta keamanan. Amin.",
            ),
            "prayer_short": q(
                "主耶穌，謝謝你為我成為回家的橋。阿們。",
                "Lord Jesus, thank You for becoming my bridge home. Amen.",
                "Lạy Chúa Giê-xu, cảm ơn Ngài trở nên nhịp cầu đưa con về nhà. A-men.",
                "Tuhan Yesus, terima kasih menjadi jembatan pulang bagiku. Amin.",
            ),
            "cross_bridge_steps": [
                {
                    "id": "wall",
                    "tone": "wall",
                    "svg_hint": "gap",
                    "label": q("第一步｜努力撞壁", "Step 1 | Effort Meets the Wall", "Bước 1 | Nỗ Lực Gặp Tường", "Langkah 1 | Usaha Terbentur"),
                    "headline": q("好行為、功德與宗教表現都不能跨過鴻溝", "Good Deeds, Merit, and Religion Cannot Cross the Gap", "Việc Lành, Công Đức Và Tôn Giáo Không Vượt Được Vực", "Perbuatan Baik, Jasa, Dan Agama Tak Menyeberangi Jurang"),
                    "desc": q(
                        "行善與敬虔操練有其價值，卻不能抹去罪或換取救恩；我們需要的不是更高梯子，而是神所賜的救主。",
                        "Good works and spiritual practice have value, but they cannot erase sin or purchase salvation; we need God's given Savior, not a taller ladder.",
                        "Việc lành và đời sống kính sợ Chúa có giá trị, nhưng không thể xóa tội hay mua cứu rỗi; ta cần Đấng Cứu Thế Đức Chúa Trời ban.",
                        "Perbuatan baik dan ibadah bernilai, tetapi tidak menghapus dosa atau membeli keselamatan; kita membutuhkan Juruselamat pemberian Allah.",
                    ),
                    "verse_key": "44:4:12",
                },
                {
                    "id": "descend",
                    "tone": "descend",
                    "svg_hint": "descend",
                    "label": q("第二步｜聖子降下", "Step 2 | The Son Comes Down", "Bước 2 | Con Ngài Đi Xuống", "Langkah 2 | Sang Anak Turun"),
                    "headline": q("神親自走向我們，獨生子承擔代價", "God Comes to Us; the Only Son Bears the Cost", "Đức Chúa Trời Đến Với Ta; Con Một Gánh Giá", "Allah Mendatangi Kita; Anak Tunggal Menanggung Harga"),
                    "desc": q(
                        "銜接 L1 第 7 步：左手從上降下，主耶穌接過罪書；不是我們先爬到神面前，而是神在基督裡先愛我們。",
                        "Link to L1 Step 7: the left hand descends and Jesus takes the sin book; we do not climb to God first—God loves us first in Christ.",
                        "Nối với bước 7 L1: tay trái hạ xuống và Chúa Giê-xu nhận sách tội; không phải ta leo lên trước, nhưng Đức Chúa Trời yêu ta trước trong Đấng Christ.",
                        "Sambung L1 langkah 7: tangan kiri turun dan Yesus menerima buku dosa; bukan kita lebih dahulu naik, Allah lebih dahulu mengasihi dalam Kristus.",
                    ),
                    "verse_key": "45:5:8",
                },
                {
                    "id": "bridge",
                    "tone": "bridge",
                    "svg_hint": "bridge",
                    "label": q("第三步｜十架成橋", "Step 3 | The Cross Becomes the Bridge", "Bước 3 | Thập Tự Thành Nhịp Cầu", "Langkah 3 | Salib Menjadi Jembatan"),
                    "headline": q("向上與神和好，向外學習彼此和好", "Reconciled Upward to God and Outward to One Another", "Hòa Giải Với Chúa Và Với Nhau", "Didamaikan Dengan Allah Dan Sesama"),
                    "desc": q(
                        "十架直向顯明人藉基督回到神面前；橫向提醒蒙恩的人在真理、安全與界線中追求和平。歌羅西書 1:20 可作延伸教學。",
                        "The vertical beam pictures access to God through Christ; the horizontal beam calls people of grace to pursue peace with truth, safety, and boundaries. Colossians 1:20 may extend the teaching.",
                        "Thanh dọc chỉ việc đến cùng Đức Chúa Trời qua Đấng Christ; thanh ngang kêu gọi người nhận ân điển tìm hòa bình trong sự thật, an toàn và ranh giới. Có thể học thêm Cô-lô-se 1:20.",
                        "Balok vertikal menggambarkan jalan kepada Allah melalui Kristus; balok horizontal memanggil penerima anugerah mengejar damai dalam kebenaran, keamanan, dan batas. Kolose 1:20 dapat menjadi pelajaran lanjutan.",
                    ),
                    "verse_key": "60:3:18",
                },
            ],
            "name_card": {
                "prompt": q(
                    "把你的名字寫進「耶穌為你，也為我」：不是完成一項宗教任務，而是安靜領受祂已先愛你的好消息。",
                    "Write your name into 'Jesus, for you and for me'—not as a religious task, but as a quiet response to His prior love.",
                    "Hãy viết tên bạn vào câu 'Chúa Giê-xu vì bạn và vì tôi'—không phải làm nhiệm vụ tôn giáo, nhưng đáp lại tình yêu đi bước trước.",
                    "Tuliskan namamu dalam kalimat 'Yesus, bagi kamu dan bagiku'—bukan tugas agama, melainkan respons tenang pada kasih-Nya yang lebih dahulu.",
                ),
                "placeholder": q("我的名字", "My name", "Tên tôi", "Namaku"),
                "response": q(
                    "你的名字已被輕輕放進這句愛的提醒裡。願你知道：神看見你，不催逼你，十架的恩典正向你敞開。",
                    "Your name now rests inside this reminder of love. God sees you without pressure, and the grace of the Cross is open to you.",
                    "Tên bạn đã được đặt vào lời nhắc tình yêu này. Đức Chúa Trời thấy bạn, không thúc ép, và ân điển Thập tự mở ra cho bạn.",
                    "Namamu kini berada dalam pengingat kasih ini. Allah melihatmu tanpa tekanan, dan anugerah Salib terbuka bagimu.",
                ),
                "storage_key": "b100_l3_name_card",
            },
            "highlight_cards": [
                {
                    "title": q("唯一救法", "The Only Saving Way", "Con Đường Cứu Rỗi Duy Nhất", "Satu-Satunya Jalan Keselamatan"),
                    "body": q("耶穌不是眾多自救方法之一；祂是神主動賜下、把人帶到父面前的道路。", "Jesus is not one self-help option; He is God's given Way who brings us to the Father.", "Chúa Giê-xu không phải một cách tự cứu; Ngài là Con Đường Đức Chúa Trời ban để đưa ta đến cùng Cha.", "Yesus bukan satu pilihan menolong diri; Ia adalah Jalan pemberian Allah yang membawa kita kepada Bapa."),
                },
                {
                    "title": q("寶血功效", "The Saving Work of Christ's Blood", "Công Hiệu Huyết Báu", "Kuasa Darah Kristus"),
                    "body": q("「寶血」指向基督真實捨命、完成代贖；重點不是渲染血腥，而是祂甘願付上愛的代價。", "'Precious blood' points to Christ's real self-giving atonement; the focus is willing love, not graphic imagery.", "'Huyết báu' chỉ sự hy sinh thật và công việc chuộc tội của Đấng Christ; trọng tâm là tình yêu tự nguyện, không phải hình ảnh đáng sợ.", "'Darah yang berharga' menunjuk pengorbanan dan penebusan Kristus; pusatnya kasih yang rela, bukan gambaran mengerikan."),
                },
                {
                    "title": q("兩種和好", "Two Reconciliations", "Hai Sự Hòa Giải", "Dua Pendamaian"),
                    "body": q("直向是人藉基督與神和好；橫向是蒙恩後學習向人道歉、饒恕與修復，同時保留真理、安全和健康界線。", "Vertical reconciliation is peace with God through Christ; horizontal reconciliation seeks apology, forgiveness, and repair while keeping truth, safety, and healthy boundaries.", "Chiều dọc là hòa thuận với Đức Chúa Trời qua Đấng Christ; chiều ngang là học xin lỗi, tha thứ và phục hồi với sự thật, an toàn cùng ranh giới.", "Pendamaian vertikal adalah damai dengan Allah melalui Kristus; horizontal belajar meminta maaf, mengampuni, dan memulihkan dengan kebenaran, keamanan, serta batas sehat."),
                },
            ],
            "gestures": [
                {
                    "step": 1,
                    "title": q("1. 人在下方", "1. Humanity Below", "1. Con Người Ở Dưới", "1. Manusia Di Bawah"),
                    "cue": q("右手抱一本輕書停在胸前下方", "Hold a light book low with the right hand", "Tay phải ôm sách nhẹ ở phía dưới", "Tangan kanan memegang buku ringan di bawah"),
                    "desc": q("回顧罪使關係隔絕，不用羞辱語氣。", "Recall separation without shaming language.", "Nhắc lại sự ngăn cách mà không làm nhục.", "Ingat keterpisahan tanpa bahasa mempermalukan."),
                },
                {
                    "step": 2,
                    "title": q("2. 努力撞壁", "2. Effort Meets the Wall", "2. Nỗ Lực Gặp Tường", "2. Usaha Terbentur"),
                    "cue": q("右手連續三次向上，仍停在原位", "Reach upward three times, returning to the same place", "Tay phải vươn lên ba lần rồi trở lại", "Tangan kanan mencoba naik tiga kali lalu kembali"),
                    "desc": q("好行為值得鼓勵，卻不能成為買救恩的功德。", "Good deeds matter but cannot purchase salvation.", "Việc lành đáng quý nhưng không mua được cứu rỗi.", "Perbuatan baik bernilai tetapi tidak membeli keselamatan."),
                },
                {
                    "step": 3,
                    "title": q("3. 左手降下", "3. Left Hand Descends", "3. Tay Trái Hạ Xuống", "3. Tangan Kiri Turun"),
                    "cue": q("左手從上方慢慢降到右手旁", "Lower the left hand slowly beside the right", "Hạ tay trái từ trên xuống cạnh tay phải", "Turunkan tangan kiri perlahan di samping kanan"),
                    "desc": q("銜接 L1 第 7 步：神的兒子主動來到我們中間。", "Link L1 Step 7: God's Son comes down to us.", "Nối bước 7 L1: Con Đức Chúa Trời chủ động đến với ta.", "Sambung L1 langkah 7: Anak Allah datang kepada kita."),
                },
                {
                    "step": 4,
                    "title": q("4. 接過罪書", "4. Take the Sin Book", "4. Nhận Sách Tội", "4. Menerima Buku Dosa"),
                    "cue": q("左手接過右手的書，右手得釋放", "Left hand takes the book; right hand is released", "Tay trái nhận sách, tay phải được tự do", "Tangan kiri menerima buku, tangan kanan dibebaskan"),
                    "desc": q("基督不是旁觀者，祂親自承擔我們不能付的代價。", "Christ is not a spectator; He bears the cost we cannot pay.", "Đấng Christ không đứng nhìn; Ngài gánh giá ta không thể trả.", "Kristus bukan penonton; Ia menanggung harga yang tak mampu kita bayar."),
                },
                {
                    "step": 5,
                    "title": q("5. 雙臂成十架", "5. Arms Form the Cross", "5. Hai Tay Thành Thập Tự", "5. Kedua Lengan Membentuk Salib"),
                    "cue": q("安全地向兩側張開雙臂，保持自然呼吸", "Open both arms safely to the sides and breathe naturally", "Dang hai tay an toàn sang hai bên, thở tự nhiên", "Rentangkan kedua lengan dengan aman dan bernapas alami"),
                    "desc": q("直向記得與神和好，橫向記得在恩典中走向人。", "Remember reconciliation upward to God and outward to people.", "Nhớ hòa giải với Chúa theo chiều dọc và với người theo chiều ngang.", "Ingat pendamaian kepada Allah secara vertikal dan kepada sesama secara horizontal."),
                },
            ],
            "child": {
                "parent_tip": q(
                    "👨‍👩‍👧 先講「愛的橋」，再做動作；不用描述釘傷或流血細節。孩子若害怕，立刻停下、擁抱並重申耶穌的愛。",
                    "👨‍👩‍👧 Begin with the 'bridge of love,' not injury details. If a child is afraid, pause, offer comfort, and restate Jesus' love.",
                    "👨‍👩‍👧 Bắt đầu bằng 'nhịp cầu tình yêu,' không kể chi tiết thương tích. Nếu trẻ sợ, hãy dừng lại, ôm con và nhắc tình yêu Chúa.",
                    "👨‍👩‍👧 Mulai dengan 'jembatan kasih,' bukan rincian luka. Jika anak takut, berhenti, peluk, dan tegaskan kasih Yesus.",
                ),
                "goals": {
                    "story": q("🎯 看懂耶穌為我們搭起愛的橋。", "🎯 See Jesus build the bridge of love.", "🎯 Hiểu Chúa Giê-xu bắc nhịp cầu tình yêu.", "🎯 Melihat Yesus membangun jembatan kasih."),
                    "climb": q("🎯 分辨十架是愛的記號，不是嚇人的圖。", "🎯 Know the Cross as love, not a scare image.", "🎯 Biết Thập tự là dấu tình yêu, không phải hình để hù.", "🎯 Mengenal Salib sebagai kasih, bukan gambar menakutkan."),
                    "match": q("🎯 配對聖子、十架、恩典與和好。", "🎯 Match Son, Cross, grace, and reconciliation.", "🎯 Ghép Con Ngài, Thập tự, ân điển và hòa giải.", "🎯 Mencocokkan Anak, Salib, anugerah, dan pendamaian."),
                },
                "story_frames": [
                    q("1. 兩座山中間有一道深深的谷，小朋友想靠紙板自己走過去，紙板卻太短。", "1. A deep valley lay between two hills; a child's paper board was too short to cross.", "1. Giữa hai ngọn đồi có vực sâu; tấm bìa của em bé quá ngắn để đi qua.", "1. Ada jurang dalam di antara dua bukit; papan kertas anak terlalu pendek."),
                    q("2. 大家堆上好行為積木，仍然碰不到另一邊；好行為很好，卻不是買回家的票。", "2. They stacked good-deed blocks, but still could not reach; good deeds are good, but not a ticket home.", "2. Các em xếp khối việc lành nhưng vẫn không tới; việc lành tốt nhưng không phải vé về nhà.", "2. Mereka menumpuk balok perbuatan baik tetapi tetap tidak sampai; kebaikan bukan tiket pulang."),
                    q("3. 耶穌從另一邊走下來，把堅固的十架橋放在谷上，說：「我來帶你回家。」", "3. Jesus came down and laid a strong Cross bridge over the valley: 'I came to bring you home.'", "3. Chúa Giê-xu đi xuống, đặt nhịp cầu Thập tự vững chắc và nói: 'Ta đến đưa con về nhà.'", "3. Yesus turun, meletakkan jembatan Salib yang kuat, dan berkata: 'Aku datang membawamu pulang.'"),
                    q("4. 小朋友牽著耶穌的手走過橋，也學習向朋友伸手說：「我們和好吧。」", "4. The child crossed holding Jesus' hand and learned to say to a friend, 'Let us make peace.'", "4. Em bé nắm tay Chúa qua cầu rồi học nói với bạn: 'Chúng ta làm hòa nhé.'", "4. Anak menyeberang sambil memegang tangan Yesus lalu berkata kepada teman: 'Mari berdamai.'"),
                ],
                "activities": [
                    q("🌉 紙橋實驗：兩張椅子留一小段安全距離，用短紙條示範不夠，再用長紙板平放成橋；只作桌面演示，不讓孩子踩踏。", "🌉 Paper Bridge: Leave a small safe gap between chairs, show a short strip falling short, then lay a long card bridge; tabletop demo only—no climbing.", "🌉 Cầu giấy: Để khoảng cách nhỏ an toàn giữa hai ghế, thử giấy ngắn rồi đặt bìa dài làm cầu; chỉ minh họa trên bàn, không cho trẻ bước lên.", "🌉 Jembatan Kertas: Buat jarak kecil aman antara kursi, coba kertas pendek lalu karton panjang; hanya demonstrasi meja, jangan diinjak."),
                    q("✝️ 雙臂十架：左手慢慢降下、接過輕書，再自然張開雙臂；肩膀不舒服就只用手指比十字。", "✝️ Arms as Cross: Lower the left hand, take a light book, then open both arms naturally; use two fingers instead if shoulders hurt.", "✝️ Tay thành Thập tự: Hạ tay trái, nhận sách nhẹ rồi dang hai tay; nếu đau vai thì dùng hai ngón tay làm dấu.", "✝️ Lengan Salib: Turunkan tangan kiri, ambil buku ringan, lalu rentangkan lengan; jika bahu sakit gunakan dua jari."),
                    q("🟥 紅色名字卡：在紅紙心上寫名字，旁邊寫「為你，也為我」；不把卡片當成得救符咒。", "🟥 Red Name Card: Write a name on a red paper heart with 'for you and for me'; never treat the card as a saving charm.", "🟥 Thẻ tên đỏ: Viết tên trên trái tim giấy đỏ cùng câu 'vì bạn và vì tôi'; không xem thẻ như bùa cứu rỗi.", "🟥 Kartu Nama Merah: Tulis nama pada hati kertas merah dengan 'bagi kamu dan bagiku'; bukan jimat keselamatan."),
                ],
                "climb_qs": [
                    {"q": q("1. 十字架是神愛我們的記號嗎？", "1. Is the Cross a sign of God's love?", "1. Thập tự có phải dấu tình yêu của Chúa không?", "1. Apakah Salib tanda kasih Allah?"), "ans": True},
                    {"q": q("2. 老師需要用可怕流血畫面，孩子才會懂嗎？", "2. Must teachers use frightening bloody pictures?", "2. Giáo viên có cần hình ảnh đẫm máu đáng sợ không?", "2. Haruskah guru memakai gambar berdarah yang menakutkan?"), "ans": False},
                    {"q": q("3. 好行為很寶貴，但不能買到救恩，對嗎？", "3. Are good deeds valuable but unable to buy salvation?", "3. Việc lành quý giá nhưng không mua được cứu rỗi, đúng không?", "3. Apakah perbuatan baik bernilai tetapi tidak membeli keselamatan?"), "ans": True},
                    {"q": q("4. 耶穌主動走向我們、帶我們回父家嗎？", "4. Does Jesus come to us and bring us to the Father?", "4. Chúa Giê-xu có đến với ta và đưa ta về cùng Cha không?", "4. Apakah Yesus datang kepada kita dan membawa kita kepada Bapa?"), "ans": True},
                    {"q": q("5. 和好就是不管安全、一定要立刻見傷害你的人嗎？", "5. Does reconciliation mean ignoring safety and meeting someone harmful immediately?", "5. Hòa giải có nghĩa bỏ qua an toàn và gặp ngay người làm hại mình không?", "5. Apakah pendamaian berarti mengabaikan keamanan dan segera menemui orang yang menyakiti?"), "ans": False},
                ],
                "match_pairs": [
                    {"id": "a", "left": q("👑 神的獨生子", "👑 God's Only Son", "👑 Con Một Đức Chúa Trời", "👑 Anak Tunggal Allah"), "right": q("主動來找我們", "Comes to us first", "Chủ động đến với ta", "Lebih dahulu datang kepada kita")},
                    {"id": "b", "left": q("✝️ 十字架", "✝️ The Cross", "✝️ Thập Tự Giá", "✝️ Salib"), "right": q("神愛的橋", "God's bridge of love", "Nhịp cầu tình yêu của Chúa", "Jembatan kasih Allah")},
                    {"id": "c", "left": q("🎁 恩典", "🎁 Grace", "🎁 Ân Điển", "🎁 Anugerah"), "right": q("白白領受，不靠功德買", "Received freely, not bought by merit", "Nhận nhưng không, không mua bằng công đức", "Diterima cuma-cuma, bukan dibeli jasa")},
                    {"id": "d", "left": q("🤝 和好", "🤝 Reconciliation", "🤝 Hòa Giải", "🤝 Pendamaian"), "right": q("與神和好，也學習彼此和平", "Peace with God and with one another", "Hòa thuận với Chúa và với nhau", "Damai dengan Allah dan sesama")},
                ],
                "action": q("今天主動向一位家人說一句感謝；若有小摩擦，在安全情況下說：「對不起，我們可以重來嗎？」", "Thank one family member today; after a small conflict, when safe, say: 'I am sorry. Can we try again?'", "Hôm nay cảm ơn một người trong gia đình; nếu có xích mích nhỏ và an toàn, hãy nói: 'Xin lỗi, chúng ta làm lại nhé?'", "Hari ini ucapkan terima kasih kepada keluarga; bila ada konflik kecil dan aman, katakan: 'Maaf, boleh kita mulai lagi?'"),
                "reassurance": q("💛 耶穌的十字架不是要嚇你。你可以慢慢問問題；若心裡害怕或想起難過的事，請立刻告訴可信任的大人。", "💛 Jesus' Cross is not meant to scare you. Ask questions slowly; if you feel afraid or remember something painful, tell a trusted adult now.", "💛 Thập tự của Chúa Giê-xu không để làm con sợ. Nếu con sợ hoặc nhớ chuyện đau buồn, hãy nói ngay với người lớn đáng tin.", "💛 Salib Yesus bukan untuk menakutimu. Jika takut atau teringat hal menyakitkan, segera beri tahu orang dewasa tepercaya."),
            },
            "advance": {
                "context": q(
                    "約翰福音 14:6 與使徒行傳 4:12 宣告救恩集中在基督；羅馬書 5:8 顯明救恩源於神主動的愛；彼得前書 3:18 則把十架目的說成「引我們到神面前」。本課以十架橋統整基督的獨特性、代贖與和好。",
                    "John 14:6 and Acts 4:12 locate salvation in Christ; Romans 5:8 grounds it in God's initiating love; 1 Peter 3:18 states the Cross's purpose: to bring us to God. The bridge joins Christ's uniqueness, atonement, and reconciliation.",
                    "Giăng 14:6 và Công vụ 4:12 đặt sự cứu rỗi trong Đấng Christ; Rô-ma 5:8 đặt nền trên tình yêu đi bước trước; 1 Phi-e-rơ 3:18 nói mục đích là đưa ta đến cùng Đức Chúa Trời.",
                    "Yohanes 14:6 dan Kisah 4:12 menempatkan keselamatan dalam Kristus; Roma 5:8 berakar pada kasih Allah yang memulai; 1 Petrus 3:18 menyatakan tujuannya membawa kita kepada Allah.",
                ),
                "ext_guard": q(
                    "外部詞條只供背景查考，需連線；贖罪理論與聖餐詮釋依所屬教會立場，不能取代經文與牧者審核。",
                    "External links are background only and require internet; atonement theories and Communion interpretations follow your church and do not replace Scripture or pastoral review.",
                    "Liên kết ngoài chỉ để tham khảo và cần mạng; cách hiểu chuộc tội cùng Tiệc Thánh theo hội thánh, không thay thế Kinh Thánh hay mục sư thẩm định.",
                    "Tautan luar hanya latar belakang dan memerlukan internet; teori penebusan serta Perjamuan mengikuti gereja dan tidak menggantikan Alkitab atau tinjauan pendeta.",
                ),
                "word_study": [
                    {
                        "term": q("μονογενής（monogenēs）", "μονογενής (monogenēs)", "μονογενής (monogenēs)", "μονογενής (monogenēs)"),
                        "gloss": q("獨一、獨特的兒子", "Only, unique Son", "Con duy nhất, độc nhất", "Anak yang satu-satunya dan unik"),
                        "note": q("強調聖子與父獨特的關係與身分，不是說祂是受造物。", "Stresses the Son's unique relation and identity with the Father, not that He is created.", "Nhấn mạnh mối quan hệ và thân vị độc nhất của Con với Cha, không nói Ngài là thọ tạo.", "Menekankan relasi dan identitas unik Anak dengan Bapa, bukan bahwa Ia diciptakan."),
                        "links": [
                            {"href": "https://en.wikipedia.org/wiki/Monogenes", "title": q("Wikipedia｜Monogenēs", "Wikipedia | Monogenēs", "Wikipedia | Monogenēs", "Wikipedia | Monogenēs")},
                            {"href": "https://www.blueletterbible.org/lexicon/g3439/kjv/tr/0-1/", "title": q("BLB｜G3439", "BLB | G3439", "BLB | G3439", "BLB | G3439")},
                        ],
                    },
                    {
                        "term": q("ἱλασμός（hilasmos）／代贖", "ἱλασμός (hilasmos) / atonement", "ἱλασμός (hilasmos) / sự chuộc tội", "ἱλασμός (hilasmos) / penebusan"),
                        "gloss": q("處理罪、恢復關係的贖罪工作", "Atoning work that deals with sin and restores relationship", "Công việc chuộc tội xử lý tội lỗi và phục hồi tương giao", "Karya penebusan yang menangani dosa dan memulihkan relasi"),
                        "note": q("不同傳統對贖罪模型有不同側重；共同核心是基督主動捨己，救恩出於恩典。", "Traditions emphasize different atonement models; the shared center is Christ's self-giving grace.", "Các truyền thống nhấn mạnh mô hình chuộc tội khác nhau; trung tâm chung là ân điển tự hiến của Đấng Christ.", "Tradisi menekankan model penebusan berbeda; pusat bersama adalah anugerah pengorbanan Kristus."),
                        "links": [
                            {"href": "https://en.wikipedia.org/wiki/Salvation_in_Christianity#Atonement", "title": q("Wikipedia｜Atonement", "Wikipedia | Atonement", "Wikipedia | Atonement", "Wikipedia | Atonement")},
                            {"href": "https://www.blueletterbible.org/lexicon/g2434/kjv/tr/0-1/", "title": q("BLB｜G2434", "BLB | G2434", "BLB | G2434", "BLB | G2434")},
                        ],
                    },
                    {
                        "term": q("καταλλαγή（katallagē）／和好", "καταλλαγή (katallagē) / reconciliation", "καταλλαγή (katallagē) / sự hòa giải", "καταλλαγή (katallagē) / pendamaian"),
                        "gloss": q("敵對關係被改變、恢復和平", "A changed relationship restored to peace", "Mối quan hệ thù nghịch được đổi thành hòa bình", "Relasi bermusuhan diubah menjadi damai"),
                        "note": q("神人和好是根基；人際和好是福音果子，但不能越過公義、安全與健康界線。", "Reconciliation with God is foundational; interpersonal repair is gospel fruit without bypassing justice, safety, or boundaries.", "Hòa giải với Đức Chúa Trời là nền tảng; phục hồi với người là bông trái Tin Lành nhưng không bỏ qua công lý, an toàn và ranh giới.", "Pendamaian dengan Allah adalah dasar; pemulihan antarmanusia adalah buah Injil tanpa melewati keadilan, keamanan, dan batas."),
                        "links": [
                            {"href": "https://en.wikipedia.org/wiki/Reconciliation_(theology)", "title": q("Wikipedia｜Reconciliation", "Wikipedia | Reconciliation", "Wikipedia | Reconciliation", "Wikipedia | Reconciliation")},
                            {"href": "https://www.blueletterbible.org/lexicon/g2643/kjv/tr/0-1/", "title": q("BLB｜G2643", "BLB | G2643", "BLB | G2643", "BLB | G2643")},
                        ],
                    },
                ],
                "tensions": [
                    {
                        "title": q("獨一救法 ↔ 尊重對話", "Unique Salvation <-> Respectful Dialogue", "Cứu Rỗi Duy Nhất <-> Đối Thoại Tôn Trọng", "Keselamatan Unik <-> Dialog Hormat"),
                        "body": q("忠於基督的獨特性，不等於傲慢貶低別人；以溫柔、誠實與可聆聽的態度作見證。", "Faithfulness to Christ's uniqueness never licenses contempt; witness with gentleness, honesty, and listening.", "Trung tín với tính độc nhất của Đấng Christ không cho phép khinh thường; hãy làm chứng dịu dàng, thành thật và biết lắng nghe.", "Setia pada keunikan Kristus tidak membenarkan penghinaan; bersaksilah dengan lembut, jujur, dan mau mendengar."),
                    },
                    {
                        "title": q("罪的代價 ↔ 神主動的愛", "Cost of Sin <-> God's Initiating Love", "Giá Tội Lỗi <-> Tình Yêu Đi Bước Trước", "Harga Dosa <-> Kasih Allah Yang Memulai"),
                        "body": q("只講代價會落入恐懼，只講接納會淡化十架；羅馬書 5:8 把真實罪況與主動恩典放在一起。", "Cost without love breeds fear; acceptance without the Cross becomes thin. Romans 5:8 holds real sin and initiating grace together.", "Chỉ nói giá phải trả gây sợ hãi; chỉ nói tiếp nhận làm nhẹ Thập tự. Rô-ma 5:8 giữ cả tội thật và ân điển đi bước trước.", "Harga tanpa kasih melahirkan takut; penerimaan tanpa Salib menjadi tipis. Roma 5:8 menyatukan dosa nyata dan anugerah yang memulai."),
                    },
                    {
                        "title": q("和好呼召 ↔ 安全界線", "Call to Reconcile <-> Safety Boundaries", "Kêu Gọi Hòa Giải <-> Ranh Giới An Toàn", "Panggilan Berdamai <-> Batas Keamanan"),
                        "body": q("饒恕與和好不是否認傷害；家暴、性侵或權勢傷害必先保護受害者，並尋求教牧與專業協助。", "Forgiveness and reconciliation do not deny harm; abuse or power harm requires protection and pastoral-professional care first.", "Tha thứ và hòa giải không phủ nhận tổn thương; bạo hành hay lạm quyền cần bảo vệ nạn nhân và tìm hỗ trợ mục vụ, chuyên môn trước.", "Pengampunan dan pendamaian tidak menyangkal luka; kekerasan atau penyalahgunaan kuasa memerlukan perlindungan serta bantuan pastoral-profesional lebih dahulu."),
                    },
                ],
                "god_views": [
                    {"w": q("神只在遠處等我爬上去", "God waits far away for me to climb up", "Đức Chúa Trời đứng xa chờ tôi leo lên", "Allah menunggu jauh sampai saya naik"), "t": q("神在基督裡主動走向我們，先顯明愛", "God comes to us in Christ and loves first", "Đức Chúa Trời đến với ta trong Đấng Christ và yêu trước", "Allah mendatangi kita dalam Kristus dan lebih dahulu mengasihi")},
                    {"w": q("做更多善事就能買到救恩", "More good deeds can purchase salvation", "Làm thêm việc lành sẽ mua được cứu rỗi", "Lebih banyak kebaikan membeli keselamatan"), "t": q("善行是蒙恩後的果子，不是買恩典的價錢", "Good works are fruit of grace, not its purchase price", "Việc lành là bông trái ân điển, không phải giá mua", "Perbuatan baik adalah buah anugerah, bukan harga pembelian")},
                    {"w": q("十字架主要是用來嚇人", "The Cross is mainly meant to frighten", "Thập tự chủ yếu để hù dọa", "Salib terutama untuk menakut-nakuti"), "t": q("十字架顯明神主動、付代價的愛", "The Cross reveals God's initiating, costly love", "Thập tự bày tỏ tình yêu đi bước trước và trả giá", "Salib menyatakan kasih Allah yang memulai dan berkorban")},
                    {"w": q("與神和好後，人際傷害就不用處理", "Peace with God makes human harm irrelevant", "Hòa với Chúa rồi thì tổn thương giữa người không cần xử lý", "Damai dengan Allah membuat luka antarmanusia tak perlu ditangani"), "t": q("福音帶出誠實修復，也尊重公義、安全與界線", "The gospel bears honest repair with justice, safety, and boundaries", "Tin Lành sinh ra sự phục hồi thật với công lý, an toàn và ranh giới", "Injil menghasilkan pemulihan jujur dengan keadilan, keamanan, dan batas")},
                    {"w": q("寫下名字就自動完成得救", "Writing my name automatically saves me", "Viết tên là tự động được cứu", "Menulis nama otomatis menyelamatkan"), "t": q("名字卡只是回應教具；救恩在基督，不在卡片或儀式", "The card is only a response tool; salvation is in Christ, not a card or ritual", "Thẻ tên chỉ là công cụ đáp lại; cứu rỗi ở trong Đấng Christ, không ở nghi thức", "Kartu hanya sarana merespons; keselamatan dalam Kristus, bukan kartu atau ritual")},
                ],
                "reflection_qs": [
                    q("你最容易用哪一種「好行為梯子」證明自己值得被愛？這如何使你疲累？", "Which 'good-deed ladder' do you use to prove you deserve love, and how does it exhaust you?", "Bạn thường dùng 'chiếc thang việc lành' nào để chứng minh mình đáng được yêu, và nó làm bạn mệt ra sao?", "Tangga perbuatan baik apa yang kamu pakai untuk membuktikan layak dikasihi, dan bagaimana itu melelahkanmu?"),
                    q("羅馬書 5:8 的「神先愛」如何改變你看十字架的方式？", "How does God's prior love in Romans 5:8 change the way you see the Cross?", "Tình yêu đi bước trước trong Rô-ma 5:8 thay đổi cách bạn nhìn Thập tự thế nào?", "Bagaimana kasih Allah yang lebih dahulu dalam Roma 5:8 mengubah pandanganmu tentang Salib?"),
                    q("在你目前的關係裡，哪一個小步驟能兼顧和平、真理與安全？", "What small step in a current relationship can honor peace, truth, and safety together?", "Trong một mối quan hệ hiện tại, bước nhỏ nào vừa giữ hòa bình, sự thật và an toàn?", "Dalam relasi saat ini, langkah kecil apa yang menjaga damai, kebenaran, dan keamanan?"),
                ],
                "c_radiant_links": [
                    {"href": "../radiant/t4_index.html#R-T1-CROSS", "title": q("C 層專題｜十架與代贖", "C-Layer | Cross & Atonement", "Tầng C | Thập Tự Và Chuộc Tội", "Lapisan C | Salib & Penebusan")},
                    {"href": "https://en.wikipedia.org/wiki/Salvation_in_Christianity", "title": q("外部背景｜基督教救恩觀", "External Background | Christian Salvation", "Tham Khảo Ngoài | Cứu Rỗi Cơ Đốc", "Latar Eksternal | Keselamatan Kristen")},
                    {"href": "https://www.blueletterbible.org/lexicon/g2643/kjv/tr/0-1/", "title": q("原文字典｜和好 G2643", "Lexicon | Reconciliation G2643", "Từ Điển | Hòa Giải G2643", "Leksikon | Pendamaian G2643")},
                ],
            },
            "appendix": {
                "child_facilitation": q(
                    "🧒 先讓孩子用紙橋玩出「不夠長／耶穌搭橋」，再做雙臂動作；不用釘子、紅液體或逼真受傷道具。孩子不想做動作可旁觀。",
                    "🧒 Let children discover 'too short / Jesus builds the bridge' with paper first; use no nails, red liquid, or realistic injury props. Observation is always allowed.",
                    "🧒 Cho trẻ khám phá 'quá ngắn / Chúa bắc cầu' bằng giấy trước; không dùng đinh, chất lỏng đỏ hay đạo cụ vết thương. Trẻ có thể chỉ quan sát.",
                    "🧒 Biarkan anak menemukan 'terlalu pendek / Yesus membangun jembatan' dengan kertas; tanpa paku, cairan merah, atau alat luka. Anak boleh hanya mengamati.",
                ),
                "schedule": [
                    q("00–05' 暖身：紙橋實驗，說明好行為有價值卻不能買救恩。", "00-05' Warm-up: Paper bridge; good deeds matter but cannot buy salvation.", "00-05' Khởi động: Cầu giấy; việc lành quý nhưng không mua cứu rỗi.", "00-05' Pemanasan: Jembatan kertas; kebaikan bernilai tetapi tidak membeli keselamatan."),
                    q("05–15' 十架橋三步：撞壁、聖子降下、十架成橋。", "05-15' Three bridge steps: wall, Son descends, Cross becomes bridge.", "05-15' Ba bước: bức tường, Con Ngài đi xuống, Thập tự thành cầu.", "05-15' Tiga langkah: tembok, Anak turun, Salib menjadi jembatan."),
                    q("15–25' 四節經文與三張重點卡：唯一救法、寶血功效、兩種和好。", "15-25' Four verses and three highlights: only way, saving blood, two reconciliations.", "15-25' Bốn câu Kinh Thánh và ba điểm: con đường duy nhất, huyết báu, hai hòa giải.", "15-25' Empat ayat dan tiga sorotan: satu jalan, darah Kristus, dua pendamaian."),
                    q("25–35' 名字卡與安靜回應：不點名、不逼哭、不統計決志。", "25-35' Name card and quiet response: no public naming, forced tears, or decision counts.", "25-35' Thẻ tên và đáp ứng yên lặng: không gọi tên công khai, ép khóc hay đếm quyết định.", "25-35' Kartu nama dan respons hening: tanpa menyebut nama, memaksa tangis, atau menghitung keputusan."),
                    q("35–45' 聖餐敬拜連結、禱告與安全收束。", "35-45' Communion bridge, prayer, and a safe close.", "35-45' Kết nối Tiệc Thánh, cầu nguyện và kết thúc an toàn.", "35-45' Jembatan Perjamuan, doa, dan penutup aman."),
                ],
                "worship_guide": q(
                    "⛪ 聖餐帶領：說明餅與杯記念基督為我們捨身的愛；誰可領受、如何領受及餅杯觀點依所屬教會立場與程序。本課不自行主持聖餐，只作敬拜連結與預備。",
                    "⛪ Holy Communion: Explain bread and cup as remembrance of Christ's self-giving love. Eligibility, manner, and interpretation follow your church. This lesson prepares; it does not independently administer Communion.",
                    "⛪ Tiệc Thánh: Giải thích bánh và chén tưởng nhớ tình yêu hy sinh của Đấng Christ. Người dự, cách dự và cách hiểu theo hội thánh. Bài học chỉ chuẩn bị, không tự cử hành.",
                    "⛪ Perjamuan Kudus: Jelaskan roti dan cawan mengingat kasih pengorbanan Kristus. Peserta, cara, dan tafsir mengikuti gereja. Pelajaran hanya mempersiapkan, bukan menyelenggarakan sendiri.",
                ),
                "props": q(
                    "道具：一本輕書、兩張椅子、短紙條與長紙板、紅色名字卡、粗頭筆；禁止釘子、刀具、紅色液體或逼真傷口圖。",
                    "Props: one light book, two chairs, short paper, long card, red name cards, broad markers; no nails, blades, red liquid, or realistic wound images.",
                    "Đạo cụ: sách nhẹ, hai ghế, giấy ngắn, bìa dài, thẻ tên đỏ, bút lớn; không dùng đinh, dao, chất lỏng đỏ hay hình vết thương.",
                    "Alat: buku ringan, dua kursi, kertas pendek, karton panjang, kartu merah, spidol; tanpa paku, pisau, cairan merah, atau gambar luka.",
                ),
                "sticking_points": [
                    {
                        "q": q("卡點 A：「我一直很努力做好人，為何還需要十字架？」", "Sticking Point A: 'I try hard to be good. Why do I need the Cross?'", "Điểm nghẽn A: 'Tôi cố làm người tốt, sao còn cần Thập tự?'", "Kendala A: 'Saya berusaha baik, mengapa masih perlu Salib?'"),
                        "a": q("肯定善行，再澄清：善行是美好果子，卻不能抹去隔絕；十架不是否定努力，而是神親自完成我們做不到的修復。", "Affirm good deeds, then clarify: they are good fruit but cannot erase separation; the Cross completes the repair we cannot.", "Khẳng định việc lành rồi giải thích: đó là bông trái tốt nhưng không xóa được ngăn cách; Thập tự hoàn tất điều ta không thể.", "Hargai kebaikan lalu jelaskan: itu buah baik tetapi tidak menghapus keterpisahan; Salib menyelesaikan yang tak mampu kita lakukan."),
                    },
                    {
                        "q": q("卡點 B：「說耶穌是唯一道路，會不會不尊重別人？」", "Sticking Point B: 'Is saying Jesus is the only Way disrespectful?'", "Điểm nghẽn B: 'Nói Chúa Giê-xu là đường duy nhất có thiếu tôn trọng không?'", "Kendala B: 'Apakah Yesus satu-satunya Jalan berarti tidak hormat?'"),
                        "a": q("忠實與溫柔可以同時存在：清楚說明自己的信仰，也真誠聆聽、不嘲諷、不強迫。", "Conviction and gentleness can coexist: speak clearly, listen sincerely, never mock or coerce.", "Vững tin và dịu dàng có thể đi cùng: trình bày rõ, lắng nghe thật, không chế giễu hay ép buộc.", "Keyakinan dan kelembutan dapat bersama: jelaskan dengan terang, dengarkan tulus, jangan mengejek atau memaksa."),
                    },
                    {
                        "q": q("卡點 C：「十字架讓我想起暴力或創傷。」", "Sticking Point C: 'The Cross brings back violence or trauma.'", "Điểm nghẽn C: 'Thập tự làm tôi nhớ bạo lực hay tổn thương.'", "Kendala C: 'Salib mengingatkan saya pada kekerasan atau trauma.'"),
                        "a": q("立即停止細節，說：「謝謝你告訴我。你不用繼續聽或分享；我們先到安全安靜的地方，課後陪你找牧者與專業資源。」", "Stop details immediately: 'Thank you for telling me. You need not continue listening or sharing. Let us move somewhere safe and connect you with pastoral and professional care.'", "Dừng chi tiết ngay: 'Cảm ơn bạn đã nói. Bạn không cần nghe hay kể tiếp. Chúng ta đến nơi an toàn và kết nối mục sư cùng chuyên gia.'", "Hentikan rincian: 'Terima kasih sudah memberi tahu. Kamu tak perlu lanjut mendengar atau berbagi. Mari ke tempat aman dan hubungkan dengan pendeta serta tenaga profesional.'"),
                    },
                ],
                "excuses": [
                    {"q": q("1. 我信自己、努力行善就夠了。", "1. Believing in myself and doing good is enough.", "1. Tin vào bản thân và làm lành là đủ.", "1. Percaya diri dan berbuat baik sudah cukup."), "a": q("努力與善行值得珍惜，但救恩不是自我改善工程；耶穌親自把我們帶到父面前。", "Effort and goodness matter, but salvation is not self-improvement; Jesus brings us to the Father.", "Nỗ lực và việc lành quý giá, nhưng cứu rỗi không phải tự cải thiện; Chúa Giê-xu đưa ta đến Cha.", "Usaha dan kebaikan berharga, tetapi keselamatan bukan perbaikan diri; Yesus membawa kita kepada Bapa.")},
                    {"q": q("2. 十字架太殘酷，我不想聽。", "2. The Cross feels too cruel; I do not want to hear it.", "2. Thập tự quá đau đớn, tôi không muốn nghe.", "2. Salib terasa terlalu kejam; saya tidak mau mendengar."), "a": q("你可以按自己的節奏停下。這課不渲染血腥，而是看見基督自願承擔、帶人回家的愛。", "You may pause at your pace. This lesson avoids graphic detail and centers Christ's willing love that brings us home.", "Bạn có thể dừng theo nhịp của mình. Bài học không mô tả ghê sợ nhưng tập trung vào tình yêu tự nguyện đưa ta về nhà.", "Kamu boleh berhenti sesuai ritme. Pelajaran ini menghindari rincian mengerikan dan berpusat pada kasih Kristus yang rela.")},
                    {"q": q("3. 與人和好是否等於立刻恢復關係？", "3. Does reconciliation require immediate restored contact?", "3. Hòa giải có buộc phải lập tức nối lại quan hệ không?", "3. Apakah pendamaian mengharuskan hubungan segera dipulihkan?"), "a": q("不一定。饒恕、和好與重新信任有不同節奏；安全、公義、悔改果子與健康界線都要被尊重。", "Not always. Forgiveness, reconciliation, and rebuilt trust move at different speeds; safety, justice, fruit, and boundaries matter.", "Không nhất thiết. Tha thứ, hòa giải và xây lại niềm tin có nhịp khác nhau; cần tôn trọng an toàn, công lý và ranh giới.", "Tidak selalu. Pengampunan, pendamaian, dan kepercayaan pulih dengan ritme berbeda; keamanan, keadilan, buah, dan batas penting.")},
                    {"q": q("4. 名字卡是不是一寫就得救？", "4. Does writing the name card save me automatically?", "4. Viết thẻ tên có tự động được cứu không?", "4. Apakah menulis kartu nama otomatis menyelamatkan?"), "a": q("不是。卡片只是幫助你安靜思想；救恩在耶穌基督裡，不在紙張、動作或情緒表現。", "No. The card supports reflection; salvation is in Jesus Christ, not paper, gestures, or emotion.", "Không. Thẻ chỉ giúp suy ngẫm; cứu rỗi ở trong Chúa Giê-xu Christ, không ở giấy, động tác hay cảm xúc.", "Tidak. Kartu hanya membantu merenung; keselamatan dalam Yesus Kristus, bukan kertas, gerakan, atau emosi.")},
                ],
                "do_not_use_redbox": q(
                    "🛡️ 刻意不採用：① 不用血腥、釘傷、紅液體或逼真受刑圖嚇人；② 不強迫流淚、公開名字、重演創傷或作即時決志；③ 不把人際和好說成受害者必須回到危險關係；④ 不自行主持聖餐，依所屬教會立場與程序；⑤ 創傷揭露立刻停止課堂追問並轉介。",
                    "🛡️ Do Not Use: (1) No graphic blood, wounds, red liquid, or realistic execution images; (2) no forced tears, public names, trauma reenactment, or pressured decisions; (3) never send victims back into danger; (4) do not administer Communion independently; follow church practice; (5) stop probing and refer trauma.",
                    "🛡️ Không sử dụng: (1) Không dùng hình máu, vết đinh, chất lỏng đỏ hay cảnh hành hình; (2) không ép khóc, công khai tên, diễn lại tổn thương hay quyết định ngay; (3) không đưa nạn nhân trở lại nguy hiểm; (4) không tự cử hành Tiệc Thánh; (5) ngừng gặng hỏi và chuyển tuyến.",
                    "🛡️ Jangan gunakan: (1) Tanpa darah grafis, luka paku, cairan merah, atau gambar eksekusi; (2) tanpa memaksa tangis, membuka nama, mengulang trauma, atau keputusan; (3) jangan kembalikan korban ke bahaya; (4) jangan adakan Perjamuan sendiri; (5) berhenti menggali dan rujuk trauma.",
                ),
                "safety_lines": [
                    q(
                        "① 先接住、不追問、會後轉介：若學員因暴力、喪親或宗教創傷被觸發，立即允許離席與安靜陪伴，不問細節；會後依教會流程連結合適牧者、心理師、諮商師或社工。",
                        "1. Receive, do not probe, refer afterward: if violence, bereavement, or religious trauma is triggered, allow exit and quiet support immediately; connect with trained pastoral and licensed professional care.",
                        "1. Đón nhận, không gặng hỏi, chuyển tuyến sau buổi: nếu bạo lực, mất người thân hay tổn thương tôn giáo bị khơi lại, cho phép rời lớp và hỗ trợ yên lặng; kết nối mục sư cùng chuyên gia.",
                        "1. Terima, jangan mengorek, rujuk setelah kelas: bila kekerasan, dukacita, atau trauma agama terpicu, izinkan keluar dan dampingi tenang; hubungkan dengan pendeta serta tenaga profesional.",
                    ),
                    q(
                        "② 危機情況不等會後：若揭露未成年人受虐、即時家暴危險，或明確自傷／自殺風險，立刻啟動法定保護、教牧危機流程與所在地緊急專業資源。",
                        "2. Crisis does not wait: for disclosed child abuse, immediate domestic danger, or explicit self-harm/suicide risk, activate legal protection, pastoral crisis response, and local emergency services now.",
                        "2. Khủng hoảng không chờ hết buổi: nếu có xâm hại trẻ em, nguy hiểm bạo hành tức thời, hoặc nguy cơ tự hại/tự tử rõ ràng, lập tức kích hoạt bảo vệ pháp lý và dịch vụ khẩn cấp.",
                        "2. Krisis tidak menunggu: bila ada kekerasan anak, bahaya rumah tangga segera, atau risiko menyakiti diri/bunuh diri yang jelas, aktifkan perlindungan hukum, respons pastoral, dan layanan darurat setempat.",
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
        f"/* Auto-generated offline V2 study pack for T4-T1-L3 (file:// compatible, sha256:{digest}) */\n"
        "(function (g) {\n"
        "  g.B100_T4_STUDY_PACKS = g.B100_T4_STUDY_PACKS || {};\n"
        f'  g.B100_STUDY_PACK = g.B100_T4_STUDY_PACKS["T4-T1-L3"] = {json_text};\n'
        '})(typeof window !== "undefined" ? window : globalThis);\n'
    )
    OUT_JS.write_text(js_text, encoding="utf-8")
    print(f"OK {OUT_JSON.relative_to(ROOT)} ({OUT_JSON.stat().st_size} B) | {OUT_JS.relative_to(ROOT)} ({OUT_JS.stat().st_size} B) | hash={digest}")


if __name__ == "__main__":
    main()
