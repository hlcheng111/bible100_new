# -*- coding: utf-8 -*-
"""Emit T3 L5–L7 packs + reading_i18n (compact runtime).

Run: python scripts/_fill_t3_l5_l7_runtime.py
"""
from __future__ import annotations

import html as _html

from _t3_creed_common import (
    base_pack_shell,
    load_canon_verses,
    q,
    safety_appendix_common,
    scripture_from_key,
    write_pack,
    write_reading_i18n,
)


def _vt(verses, k, f):
    return _html.escape(verses[k][f], quote=False)


def _vr(verses, k, lg):
    return _html.escape(verses[k]["ref"][lg], quote=False)


def _compact_child(action_zh, action_en, action_vi, action_id):
    return {
        "parent_tip": q("👨‍👩‍👧 溫暖、短、可跟做；不逼表演。", "👨‍👩‍👧 Warm, short, doable; no performance pressure.", "👨‍👩‍👧 Ấm áp, ngắn, làm được; không ép biểu diễn.", "👨‍👩‍👧 Hangat, singkat, bisa dilakukan; tanpa paksaan unjuk."),
        "replay_hint": q("想再玩一次嗎？", "Play again?", "Chơi lại nhé?", "Main lagi?"),
        "goals": {
            "story": q("🎯 聽懂本課一句話。", "🎯 Catch this lesson's one line.", "🎯 Nghe một câu của bài.", "🎯 Dengar satu kalimat pelajaran."),
            "climb": q("🎯 知道神與我同在。", "🎯 Know God is with me.", "🎯 Biết Chúa ở với tôi.", "🎯 Tahu Allah beserta saya."),
            "match": q("🎯 把手勢和意思連起來！", "🎯 Match gesture to meaning!", "🎯 Ghép động tác với ý nghĩa!", "🎯 Cocokkan gestur dengan makna!"),
        },
        "story_frames": [
            q("1. 神愛我們，差祂的靈／家來幫助我們。", "1. God loves us and sends His Spirit / family to help us.", "1. Chúa yêu chúng ta và sai Thánh Linh／gia đình giúp chúng ta.", "1. Allah mengasihi kita dan mengutus Roh／keluarga-Nya menolong kita."),
            q("2. 我們可以用簡單手勢說「我信」。", "2. We can say 'I believe' with a simple gesture.", "2. Chúng ta có thể nói 'Tôi tin' bằng động tác đơn giản.", "2. Kita bisa berkata 'Aku percaya' dengan gestur sederhana."),
            q("3. 我們不是孤單的。", "3. We are not alone.", "3. Chúng ta không cô đơn.", "3. Kita tidak sendirian."),
            q("4. 今天可以做一個小行動回應。", "4. Today we can take one small response action.", "4. Hôm nay có thể làm một hành động nhỏ đáp lại.", "4. Hari ini kita bisa melakukan satu aksi kecil."),
        ],
        "activities": [
            q("✋ 跟做本課手勢一次。", "✋ Do this lesson's gesture once.", "✋ Làm động tác bài học một lần.", "✋ Lakukan gestur pelajaran sekali."),
            q("🗣️ 說出一句「我信…」。", "🗣️ Say one 'I believe…' line.", "🗣️ Nói một câu 'Tôi tin…'.", "🗣️ Ucapkan satu kalimat 'Aku percaya…'."),
            q("🎨 畫本課一個記號。", "🎨 Draw one symbol from this lesson.", "🎨 Vẽ một ký hiệu của bài.", "🎨 Gambar satu tanda dari pelajaran."),
        ],
        "climb_qs": [
            {"q": q("1. 神愛我們、與我們同在嗎？", "1. Does God love us and stay with us?", "1. Chúa yêu và ở với chúng ta phải không?", "1. Apakah Allah mengasihi dan menyertai kita?"), "ans": True},
            {"q": q("2. 信經手勢只是表演給別人看嗎？", "2. Are Creed gestures only for show?", "2. Động tác tín điều chỉ để biểu diễn phải không?", "2. Apakah gestur pengakuan hanya untuk pamer?"), "ans": False},
            {"q": q("3. 我們可以求神幫助我們明白嗎？", "3. Can we ask God to help us understand?", "3. Chúng ta có thể xin Chúa giúp hiểu phải không?", "3. Bisakah kita meminta Allah menolong kita mengerti?"), "ans": True},
            {"q": q("4. 孤單時神就不在了嗎？", "4. Is God gone when we feel lonely?", "4. Khi cô đơn thì Chúa biến mất phải không?", "4. Apakah Allah hilang saat kita kesepian?"), "ans": False},
        ],
        "match_pairs": [
            {"id": "c1", "left": q("拍胸", "Hand on heart", "Tay ngực", "Tangan di dada"), "right": q("我信", "I believe", "Tôi tin", "Aku percaya")},
            {"id": "c2", "left": q("本課手勢", "Lesson gesture", "Động tác bài", "Gestur pelajaran"), "right": q("記住真理", "Remember truth", "Nhớ lẽ thật", "Mengingat kebenaran")},
            {"id": "c3", "left": q("禱告一句", "One short prayer", "Một câu cầu nguyện", "Satu doa singkat"), "right": q("求神幫助", "Ask God's help", "Xin Chúa giúp", "Minta tolong Allah")},
            {"id": "c4", "left": q("家人／同伴", "Family / friends", "Gia đình／bạn", "Keluarga / sahabat"), "right": q("不孤單", "Not alone", "Không cô đơn", "Tidak sendirian")},
        ],
        "action": q(action_zh, action_en, action_vi, action_id),
        "reassurance": q("💛 你被愛，也不孤單。", "💛 You are loved and not alone.", "💛 Bạn được yêu và không cô đơn.", "💛 Kamu dikasihi dan tidak sendirian."),
    }


def _base_advance():
    return {
        "context": q("進階詞彙僅助理解；初信課堂守住本課一句話與手勢。", "Advanced terms only aid understanding; new-believer class keeps one line and the gesture.", "Thuật ngữ nâng cao chỉ hỗ trợ; lớp tân tín hữu giữ một câu và động tác.", "Istilah lanjutan hanya membantu; kelas pemula pegang satu kalimat dan gestur."),
        "ext_guard": q("細節依所屬教會；不把教義當棍子。", "Details follow your church; never weaponize doctrine.", "Chi tiết theo Hội Thánh; không lấy giáo lý làm gậy.", "Detail ikuti gereja; jangan senjata-doktrin."),
        "word_study": [],
        "tensions": [],
        "god_views": [],
        "reflection_qs": [
            q("本課哪一句最安慰你？", "Which line in this lesson comforts you most?", "Câu nào trong bài an ủi bạn nhất?", "Kalimat mana dalam pelajaran paling menghiburmu?"),
            q("這週你會用哪個小行動回應？", "What small action will you take this week?", "Tuần này bạn sẽ đáp lại bằng hành động nhỏ nào?", "Aksi kecil apa yang akan kamu lakukan minggu ini?"),
        ],
        "c_radiant_links": [
            {"href": "https://www.crcna.org/welcome/beliefs/confessions/heidelberg-catechism", "title": q("海德堡要理問答", "Heidelberg Catechism", "Giáo lý Heidelberg", "Katekismus Heidelberg")},
        ],
    }


def _base_appendix(schedule_items, redbox):
    return {
        "child_facilitation": q("兒童：短、暖、可跟做；不逼表演。", "Kids: short, warm, doable; no performance pressure.", "Thiếu nhi: ngắn, ấm, làm được; không ép biểu diễn.", "Anak: singkat, hangat, bisa dilakukan; tanpa unjuk paksa."),
        "schedule": schedule_items,
        "worship_guide": q("依所屬教會程序對照本課主日環節。", "Link this lesson to your church's Sunday order.", "Đối chiếu bài với chương trình Chúa Nhật Hội Thánh bạn.", "Tautkan pelajaran ke tata ibadah Minggu gereja Anda."),
        "props": [q("本課手勢圖＋討論小卡", "Gesture chart + discussion cards", "Hình động tác + thẻ thảo luận", "Bagan gestur + kartu diskusi")],
        "sticking_points": [
            {"q": q("卡點：聽不懂／受過傷。", "Point: hard to understand / wounded.", "Điểm: khó hiểu／từng bị tổn thương.", "Kendala: sulit mengerti／pernah terluka."),
             "a": q("先接住；疑問可以帶著；細節會後或依教會立場。", "Receive first; questions may stay open; details later or per church teaching.", "Đón nhận trước; câu hỏi có thể mang theo; chi tiết sau hoặc theo Hội Thánh.", "Terima dulu; pertanyaan boleh dibawa; detail belakangan atau sesuai gereja.")},
        ],
        "excuses": [
            {"q": q("「這跟我無關。」", "'This has nothing to do with me.'", "'Chuyện này chẳng liên quan tôi.'", "'Ini tidak berhubungan denganku.'"),
             "a": q("用本課一個小行動接上今天的生活即可。", "Connect with one small lesson action in today's life.", "Chỉ cần gắn một hành động nhỏ của bài vào đời hôm nay.", "Cukup tautkan satu aksi kecil pelajaran ke hidup hari ini.")},
        ],
        "do_not_use_redbox": redbox,
        **safety_appendix_common(),
    }


# ---------- L5 Spirit ----------
def build_l5(verses):
    unit = "T4-T3-L5"
    keys = ("43:16:13", "45:8:16", "48:5:22-23")
    pack = base_pack_shell(
        unit_id=unit,
        title=q("我信聖靈", "I Believe in the Holy Spirit", "Tôi Tin Đức Thánh Linh", "Aku Percaya kepada Roh Kudus"),
        hero="assets/t3/T4-T3-L5_hero_notext.webp",
        child="assets/t3/kids/T4-T3-L5_child_story.webp",
        gallery=["../../images/t4/t3/v3/v3_s011_gestures_3.jpg"],
        scripture_primary=scripture_from_key(verses, "43:16:13"),
        memory_keys=list(keys),
        can_do=q(
            "能在位置 3 做出第 16 步，說出聖靈引導悔改、教導真理、榮耀耶穌，並在讀經前求光照。",
            "At Position 3 do Step 16; name the Spirit's convicting, teaching, and glorifying Jesus; pray for illumination before Scripture.",
            "Tại Vị trí 3 làm Bước 16; nêu Thánh Linh khiến ăn năn, dạy lẽ thật, tôn vinh Giê-xu; cầu xin soi sáng trước khi đọc Kinh Thánh.",
            "Di Posisi 3 lakukan Langkah 16; sebut Roh yang menegur, mengajar, memuliakan Yesus; berdoa pencerahan sebelum Alkitab.",
        ),
        hymn_refs=[q("《讓你大能改變我》", "Let Your Power Change Me", "Xin Quyền Năng Ngài Đổi Thay Con", "Biar Kuasa-Mu Mengubahkanku")],
        rag_boundary=q(
            "不以恩賜衡量屬靈；不逼「被充滿」表演；不批評他會靈恩立場；警惕用「聖靈說」操控人。",
            "Do not measure spirituality by gifts; no forced 'filling' shows; no criticizing other churches' Spirit practice; watch manipulative 'Spirit told me' claims.",
            "Không lấy ân tứ đo thuộc linh; không ép 'đầy dẫy' biểu diễn; không chỉ trích lập trường Hội Thánh khác; cảnh giác 'Thánh Linh bảo tôi' để thao túng.",
            "Jangan ukur kerohanian dari karunia; tanpa paksaan unjuk 'dipenuhi'; tanpa kritik praktik gereja lain; waspadai klaim 'Roh bilang' untuk mengontrol.",
        ),
    )
    pack["slides"] = [
        {"slide_no": 1, "layout": "hero", "title": q("位置 3：我信聖靈", "Position 3: Holy Spirit", "Vị trí 3: Thánh Linh", "Posisi 3: Roh Kudus"),
         "bullets": {"zh-Hant": ["保惠師常在", "第 16 步鴿子手勢"], "en": ["Helper stays with us", "Step 16 dove gesture"], "vi": ["Đấng Yên Ủi ở cùng", "Bước 16 động tác bồ câu"], "id": ["Penolong menyertai", "Langkah 16 gestur merpati"]},
         "speaker_note": q("約 14:16；太 3:16。", "John 14:16; Matt 3:16.", "Giăng 14:16; Mat 3:16.", "Yoh 14:16; Mat 3:16.")},
        {"slide_no": 2, "layout": "content", "title": q("聖靈三件事", "Three Works", "Ba việc", "Tiga karya"),
         "bullets": {"zh-Hant": ["引導悔改", "教導真理", "榮耀耶穌"], "en": ["Convict", "Teach truth", "Glorify Jesus"], "vi": ["Khiến ăn năn", "Dạy lẽ thật", "Tôn vinh Giê-xu"], "id": ["Menegur", "Mengajar kebenaran", "Memuliakan Yesus"]},
         "speaker_note": q("約 16:8–14。", "John 16:8–14.", "Giăng 16:8–14.", "Yoh 16:8–14.")},
        {"slide_no": 3, "layout": "content", "title": q("求光照", "Illumination", "Soi sáng", "Pencerahan"),
         "bullets": {"zh-Hant": ["證道前短禱", "讀經前求幫助"], "en": ["Short prayer before sermon", "Ask help before reading"], "vi": ["Cầu ngắn trước giảng", "Xin giúp trước khi đọc"], "id": ["Doa singkat sebelum khotbah", "Minta tolong sebelum membaca"]},
         "speaker_note": q("約 16:13。", "John 16:13.", "Giăng 16:13.", "Yoh 16:13.")},
        {"slide_no": 4, "layout": "content", "title": q("果子重於表演", "Fruit over show", "Trái hơn biểu diễn", "Buah di atas unjuk"),
         "bullets": {"zh-Hant": ["九種果子", "恩賜細節依教會"], "en": ["Ninefold fruit", "Gift details follow church"], "vi": ["Chín trái", "Chi tiết ân tứ theo Hội Thánh"], "id": ["Sembilan buah", "Detail karunia ikuti gereja"]},
         "speaker_note": q("加 5:22–23。", "Gal 5:22–23.", "Ga 5:22–23.", "Gal 5:22–23.")},
        {"slide_no": 5, "layout": "content", "title": q("牧養界線", "Pastoral boundaries", "Ranh giới chăn bầy", "Batas pastoral"),
         "bullets": {"zh-Hant": ["不逼表演", "警惕操控式『聖靈說』"], "en": ["No forced shows", "Watch manipulative Spirit-claims"], "vi": ["Không ép biểu diễn", "Cảnh giác thao túng bằng 'Thánh Linh bảo'"], "id": ["Tanpa unjuk paksa", "Waspadai klaim Roh yang mengontrol"]},
         "speaker_note": q("先認識，不追求表演。", "Know the Spirit; do not chase performance.", "Nhận biết; không đuổi theo biểu diễn.", "Mengenal; jangan mengejar unjuk.")},
    ]
    pack["flashcards"] = [
        {"id": "t3l5-fc-1", "verse_key": "43:16:13",
         "front": q("真理的聖靈來了要做什麼？", "What will the Spirit of truth do?", "Thánh Linh lẽ thật đến để làm gì?", "Apa yang dilakukan Roh kebenaran?"),
         "back": q("引導你們明白一切的真理（約 16:13）。", "Guide you into all truth (John 16:13).", "Dẫn các ngươi vào mọi lẽ thật (Giăng 16:13).", "Memimpin kamu ke dalam seluruh kebenaran (Yoh 16:13).")},
        {"id": "t3l5-fc-2", "verse_key": "45:8:16",
         "front": q("聖靈怎樣見證我們是神的兒女？", "How does the Spirit witness we are God's children?", "Thánh Linh làm chứng chúng ta là con cái Đức Chúa Trời thế nào?", "Bagaimana Roh bersaksi kita anak-anak Allah?"),
         "back": q("聖靈與我們的心同證我們是神的兒女（羅 8:16）。", "The Spirit itself beareth witness with our spirit (Rom 8:16).", "Thánh Linh làm chứng cùng lòng chúng ta (Rô-ma 8:16).", "Roh itu bersaksi bersama-sama dengan roh kita (Rm 8:16).")},
        {"id": "t3l5-fc-3", "verse_key": "48:5:22-23",
         "front": q("聖靈所結的果子有哪些？", "What is the fruit of the Spirit?", "Trái của Thánh Linh là gì?", "Apa buah Roh?"),
         "back": q("仁愛、喜樂、和平、忍耐、恩慈、良善、信實、溫柔、節制（加 5:22–23）。", "Love, joy, peace, longsuffering, gentleness, goodness, faith, meekness, temperance (Gal 5:22–23).", "Nhân từ, vui vẻ, bình an… (Ga 5:22–23).", "Kasih, sukacita, damai sejahtera… (Gal 5:22–23).")},
    ]
    pack["quiz"] = [
        {"id": "t3l5-q1", "verse_key": "43:16:13",
         "question": q("認識聖靈最該守住什麼？", "What must we keep when knowing the Spirit?", "Khi nhận biết Thánh Linh cần giữ gì?", "Apa yang harus dijaga saat mengenal Roh?"),
         "options": {"zh-Hant": ["祂是神、有位格；引導悔改、教導真理、榮耀耶穌——不是可操控的能量", "聖靈只是一種感覺或能量", "沒有某種恩賜就沒有聖靈", "課堂上必須展示被充滿"], "en": ["He is God with personhood; convicts, teaches, glorifies Jesus—not energy we control", "The Spirit is only a feeling or force", "No special gift means no Spirit", "Class must display being filled"], "vi": ["Ngài là Đức Chúa Trời có thân vị; khiến ăn năn, dạy lẽ thật, tôn vinh Giê-xu—không phải năng lượng điều khiển", "Thánh Linh chỉ là cảm giác", "Không có ân tứ đặc biệt thì không có Thánh Linh", "Lớp phải biểu diễn đầy dẫy"], "id": ["Ia Allah berpribadi; menegur, mengajar, memuliakan Yesus—bukan energi yang dikontrol", "Roh hanya perasaan", "Tanpa karunia khusus berarti tidak ada Roh", "Kelas harus unjuk dipenuhi"]},
         "answer_index": 0, "explanation": q("位格與能力要一起守；果子重於表演。", "Hold person and power together; fruit over show.", "Giữ thân vị và quyền năng; trái hơn biểu diễn.", "Pegang pribadi dan kuasa; buah di atas unjuk.")},
        {"id": "t3l5-q2", "verse_key": "45:8:16",
         "question": q("沒有說方言／特別感覺，代表沒有聖靈嗎？", "Does lacking tongues/feelings mean no Spirit?", "Không nói tiếng lạ／không cảm giác đặc biệt nghĩa là không có Thánh Linh?", "Tanpa bahasa roh/perasaan khusus berarti tidak ada Roh?"),
         "options": {"zh-Hant": ["不代表；能說『耶穌是主』也是聖靈工作", "一定代表沒有聖靈", "必須立刻學會某種恩賜才算", "要用表演證明有聖靈"], "en": ["No; confessing 'Jesus is Lord' is also the Spirit's work", "Yes, it proves no Spirit", "Must master a gift immediately", "Must prove by performance"], "vi": ["Không; xưng 'Giê-xu là Chúa' cũng là việc Thánh Linh", "Có, chứng tỏ không có Thánh Linh", "Phải lập tức có ân tứ mới tính", "Phải biểu diễn để chứng minh"], "id": ["Tidak; mengaku 'Yesus adalah Tuhan' juga karya Roh", "Ya, membuktikan tidak ada Roh", "Harus segera kuasai karunia", "Harus membuktikan dengan unjuk"]},
         "answer_index": 0, "explanation": q("林前 12:3；羅 8:16。", "1 Cor 12:3; Rom 8:16.", "1 Cô 12:3; Rô-ma 8:16.", "1 Kor 12:3; Rm 8:16.")},
        {"id": "t3l5-q3", "verse_key": "48:5:22-23",
         "question": q("初信課堂談聖靈恩賜時最該守住？", "Key boundary when teaching Spirit gifts to new believers?", "Ranh giới khi dạy ân tứ Thánh Linh cho tân tín hữu?", "Batas utama saat mengajar karunia Roh kepada pemula?"),
         "options": {"zh-Hant": ["先認識聖靈與果子；恩賜細節依所屬教會，不逼表演、不批評他會", "逼學員倒下發聲", "用『聖靈告訴我』要求別人給錢", "比較哪間教會比較屬靈"], "en": ["Know Spirit and fruit first; gift details follow church; no forced shows or church-bashing", "Force falling and shouting", "Use 'Spirit told me' to demand money", "Rank which church is more spiritual"], "vi": ["Trước hết nhận biết Thánh Linh và trái; chi tiết ân tứ theo Hội Thánh; không ép biểu diễn, không chỉ trích", "Ép ngã và kêu la", "Dùng 'Thánh Linh bảo tôi' đòi tiền", "So Hội Thánh nào thuộc linh hơn"], "id": ["Kenali Roh dan buah dulu; detail karunia ikuti gereja; tanpa unjuk paksa atau hina gereja lain", "Paksa rebah dan berteriak", "Pakai 'Roh bilang' untuk minta uang", "Bandingkan gereja mana lebih rohani"]},
         "answer_index": 0, "explanation": q("果子是生命記號；恩賜為建造，不是炫耀。", "Fruit marks life; gifts build up, not show off.", "Trái là dấu sự sống; ân tứ để gây dựng, không khoe.", "Buah menandai hidup; karunia membangun, bukan pamer.")},
    ]
    pack["proto_content"] = {
        "spirit_desk": {
            "intro": q("點選聖靈三件事：引導悔改、教導真理、榮耀耶穌。", "Tap three works: convict, teach truth, glorify Jesus.", "Chạm ba việc: khiến ăn năn, dạy lẽ thật, tôn vinh Giê-xu.", "Ketuk tiga karya: menegur, mengajar, memuliakan Yesus."),
            "positions": [
                {"id": "convict", "icon": "💔", "badge": q("①", "1", "1", "1"), "label": q("引導悔改", "Convict of sin", "Khiến ăn năn", "Menegur dosa"),
                 "creed": q("祂叫世人為罪、為義、為審判自己責備自己（約 16:8）。", "He will reprove the world of sin, righteousness, and judgment (John 16:8).", "Ngài sẽ khiến thế gian tự trách về tội, về sự công bình, về sự phán xét (Giăng 16:8).", "Ia akan menginsafkan dunia akan dosa, kebenaran, dan penghakiman (Yoh 16:8)."),
                 "steps": q("第 16 步：拍胸＋鴿子降到胸前。", "Step 16: heart + dove descending to chest.", "Bước 16: ngực + bồ câu hạ đến ngực.", "Langkah 16: dada + merpati turun ke dada."),
                 "worship": q("證道前：「聖靈，幫助我明白。」", "Before sermon: 'Spirit, help me understand.'", "Trước giảng: 'Thánh Linh, giúp con hiểu.'", "Sebelum khotbah: 'Roh, tolong aku mengerti.'"),
                 "join": q("悔改是恩典，不是表演羞愧。", "Conviction is grace, not a shame show.", "Sự cáo trách là ân điển, không phải biểu diễn xấu hổ.", "Peneguran adalah anugerah, bukan unjuk malu.")},
                {"id": "teach", "icon": "📖", "badge": q("②", "2", "2", "2"), "label": q("教導真理", "Teach the truth", "Dạy lẽ thật", "Mengajar kebenaran"),
                 "creed": q("真理的聖靈要引導你們明白一切的真理（約 16:13）。", "The Spirit of truth will guide you into all truth (John 16:13).", "Thánh Linh lẽ thật sẽ dẫn các ngươi vào mọi lẽ thật (Giăng 16:13).", "Roh kebenaran akan memimpin kamu ke dalam seluruh kebenaran (Yoh 16:13)."),
                 "steps": q("讀經前先做第 16 步求光照。", "Do Step 16 before reading Scripture.", "Trước khi đọc Kinh Thánh làm Bước 16 xin soi sáng.", "Lakukan Langkah 16 sebelum membaca Alkitab."),
                 "worship": q("求光照的禱告是敬拜的一部分。", "Prayer for illumination is part of worship.", "Lời cầu xin soi sáng là một phần thờ phượng.", "Doa pencerahan adalah bagian ibadah."),
                 "join": q("聽不懂時可以求幫助，不害羞。", "Ask for help when confused—no shame.", "Khi chưa hiểu cứ xin giúp, không xấu hổ.", "Saat bingung minta tolong—tanpa malu.")},
                {"id": "glorify", "icon": "✝️", "badge": q("③", "3", "3", "3"), "label": q("榮耀耶穌", "Glorify Jesus", "Tôn vinh Giê-xu", "Memuliakan Yesus"),
                 "creed": q("祂要榮耀我，因為祂要將受於我的告訴你們（約 16:14）。", "He shall glorify me: for he shall receive of mine, and shall shew it unto you (John 16:14).", "Ngài sẽ làm tôn vinh ta, vì Ngài sẽ lấy những điều thuộc về ta mà rao bảo cho các ngươi (Giăng 16:14).", "Ia akan memuliakan Aku, sebab Ia akan memberitakan kepadamu apa yang diterimanya dari pada-Ku (Yoh 16:14)."),
                 "steps": q("聖靈不搶戲；祂把目光指向耶穌。", "The Spirit does not steal the stage; He points to Jesus.", "Thánh Linh không giành sân khấu; Ngài hướng mắt về Giê-xu.", "Roh tidak merebut panggung; Ia menunjuk kepada Yesus."),
                 "worship": q("詩歌中把需要改變的事交給神。", "In song, hand one needed change to God.", "Khi hát, giao một điều cần đổi cho Chúa.", "Dalam pujian, serahkan satu perubahan kepada Allah."),
                 "join": q("聖靈是神，不是我們使用的工具。", "The Spirit is God, not a tool we use.", "Thánh Linh là Đức Chúa Trời, không phải công cụ ta dùng.", "Roh adalah Allah, bukan alat yang kita pakai.")},
            ],
            "care_note": q("💛 不以恩賜衡量屬靈；不逼表演；警惕用『聖靈說』操控人。", "💛 Do not measure by gifts; no forced shows; watch manipulative Spirit-claims.", "💛 Không lấy ân tứ đo thuộc linh; không ép biểu diễn; cảnh giác thao túng bằng 'Thánh Linh bảo'.", "💛 Jangan ukur dari karunia; tanpa unjuk paksa; waspadai klaim Roh yang mengontrol."),
        },
        "hero_lead": q("站在位置 3，深練第 16 步：聖靈是保惠師——引導、教導、榮耀耶穌。", "Stand at Position 3; Step 16: the Spirit is Helper—convicts, teaches, glorifies Jesus.", "Đứng Vị trí 3; Bước 16: Thánh Linh là Đấng Yên Ủi—khiến ăn năn, dạy, tôn vinh Giê-xu.", "Berdiri di Posisi 3; Langkah 16: Roh adalah Penolong—menegur, mengajar, memuliakan Yesus."),
        "worship_bridge": q("⛪ 主日對應：讀經／證道前求光照。（依所屬教會程序）", "⛪ Sunday: pray for illumination before Word/sermon. (Follow your church.)", "⛪ Chúa Nhật: cầu xin soi sáng trước bài đọc／giảng. (Theo Hội Thánh bạn.)", "⛪ Minggu: doa pencerahan sebelum Firman/khotbah. (Ikuti tata gereja.)"),
        "take_home": q("聖靈不是感覺表演；祂是常在身邊的神，結出生命的果子。", "The Spirit is not a feeling show; He is God with us, bearing life-fruit.", "Thánh Linh không phải biểu diễn cảm xúc; Ngài là Đức Chúa Trời ở cùng, kết trái sự sống.", "Roh bukan unjuk perasaan; Ia Allah yang menyertai, menghasilkan buah hidup."),
        "micro_theater": q("🕊️ 第 16 步：拍胸 → 拇指相勾高舉 → 雙掌如鴿降至胸前。", "🕊️ Step 16: heart → thumbs hooked high → palms descend like a dove.", "🕊️ Bước 16: ngực → ngón cái móc giơ cao → bàn tay như bồ câu hạ xuống.", "🕊️ Langkah 16: dada → ibu jari terkait tinggi → telapak turun seperti merpati."),
        "one_action": q("這週每次讀經前做第 16 步，說：「聖靈，求你幫助我明白。」", "Before each Bible reading this week, do Step 16: 'Holy Spirit, help me understand.'", "Mỗi lần đọc Kinh Thánh tuần này làm Bước 16: 'Thánh Linh, xin giúp con hiểu.'", "Sebelum tiap baca Alkitab minggu ini, Langkah 16: 'Roh Kudus, tolong aku mengerti.'"),
        "prayer_std": q("聖靈保惠師，謝謝你永遠與我們同在。求你引導我悔改、明白真理、把榮耀歸給耶穌。阿們。", "Holy Spirit, Helper, thank You for staying with us. Lead me to repentance, truth, and to glorify Jesus. Amen.", "Thánh Linh Đấng Yên Ủi, cảm tạ Ngài luôn ở cùng. Xin dẫn con ăn năn, hiểu lẽ thật, tôn vinh Giê-xu. A-men.", "Roh Kudus Penolong, terima kasih Engkau menyertai. Pimpin aku bertobat, mengerti kebenaran, dan memuliakan Yesus. Amin."),
        "prayer_short": q("聖靈，求你幫助我明白。阿們。", "Holy Spirit, help me understand. Amen.", "Thánh Linh, xin giúp con hiểu. A-men.", "Roh Kudus, tolong aku mengerti. Amin."),
        "fruit_cards": {
            "intro": q("點卡翻面：位格／果子／恩賜界線：", "Tap to flip: person / fruit / gift boundaries:", "Chạm lật thẻ: thân vị／trái／ranh giới ân tứ:", "Ketuk balik: pribadi / buah / batas karunia:"),
            "items": [
                {"id": "person", "front": q("🕊️ 聖靈是祂", "🕊️ The Spirit is He", "🕊️ Thánh Linh là Ngài", "🕊️ Roh adalah Dia"),
                 "back": q("有位格的神，會擔憂、教導、作見證——不是能量工具。", "Personal God who can be grieved, teach, and witness—not a tool of energy.", "Đức Chúa Trời có thân vị, có thể buồn, dạy, làm chứng—không phải công cụ năng lượng.", "Allah berpribadi yang dapat berdukacita, mengajar, bersaksi—bukan alat energi.")},
                {"id": "fruit", "front": q("🍇 九種果子", "🍇 Ninefold fruit", "🍇 Chín trái", "🍇 Sembilan buah"),
                 "back": q("仁愛、喜樂、和平、忍耐、恩慈、良善、信實、溫柔、節制（加 5:22–23）。", "Love, joy, peace, patience, kindness, goodness, faithfulness, gentleness, self-control (Gal 5:22–23).", "Nhân từ, vui vẻ, bình an… (Ga 5:22–23).", "Kasih, sukacita, damai… (Gal 5:22–23).")},
                {"id": "witness", "front": q("💛 同證兒女", "💛 Witness we are children", "💛 Làm chứng là con", "💛 Bersaksi kita anak"),
                 "back": q("聖靈與我們的心同證我們是神的兒女（羅 8:16）。", "The Spirit bears witness with our spirit that we are children of God (Rom 8:16).", "Thánh Linh làm chứng cùng lòng chúng ta rằng chúng ta là con cái Đức Chúa Trời (Rô-ma 8:16).", "Roh bersaksi bersama roh kita bahwa kita adalah anak-anak Allah (Rm 8:16).")},
                {"id": "boundary", "front": q("🛡️ 不追求表演", "🛡️ No performance chase", "🛡️ Không đuổi theo biểu diễn", "🛡️ Jangan kejar unjuk"),
                 "back": q("恩賜細節依所屬教會；不逼倒下發聲；警惕操控式『聖靈說』。", "Gift details follow your church; no forced falling/shouting; watch manipulative Spirit-claims.", "Chi tiết ân tứ theo Hội Thánh; không ép ngã／kêu; cảnh giác 'Thánh Linh bảo' thao túng.", "Detail karunia ikuti gereja; tanpa paksa rebah/teriak; waspadai klaim Roh yang mengontrol.")},
            ],
            "care_note": q("💛 沒有某種感覺，不代表沒有聖靈。", "💛 Lacking a feeling does not mean lacking the Spirit.", "💛 Không có cảm giác đặc biệt không có nghĩa không có Thánh Linh.", "💛 Tidak ada perasaan khusus tidak berarti tidak ada Roh."),
        },
        "confess_card": {
            "storage_key": "b100_t3_l5_note",
            "title": q("🌿 我的求光照小卡", "🌿 My Illumination Card", "🌿 Thẻ Xin Soi Sáng", "🌿 Kartu Pencerahan"),
            "prompt": q("寫下讀經前要對聖靈說的一句話，或一件想改變的事：", "Write one line to the Spirit before reading, or one change you desire:", "Ghi một câu nói với Thánh Linh trước khi đọc, hoặc một điều muốn đổi:", "Tuliskan satu kalimat kepada Roh sebelum membaca, atau satu perubahan yang diinginkan:"),
            "placeholder": q("聖靈，求你在＿＿上幫助我明白／改變。", "Holy Spirit, help me understand / change in ___.", "Thánh Linh, xin giúp con hiểu／đổi trong ___.", "Roh Kudus, tolong aku mengerti / berubah dalam ___."),
            "save_hint": q("只保存在你的本機瀏覽器，不會上傳。", "Saved only locally; never uploaded.", "Chỉ lưu cục bộ; không tải lên.", "Hanya tersimpan lokal; tidak diunggah."),
            "care_note": q("保惠師永遠與你同在。", "The Helper stays with you forever.", "Đấng Yên Ủi mãi ở cùng bạn.", "Sang Penolong menyertaimu selamanya."),
        },
        "action48": {
            "storage_key": "b100_t3_l5_action48",
            "label": q("48 小時行動打卡", "48-hour action check-in", "Đánh dấu hành động 48 giờ", "Centang aksi 48 jam"),
            "done": q("已完成：讀經前第 16 步求光照！", "Done: Step 16 illumination before reading!", "Đã xong: Bước 16 xin soi sáng trước khi đọc!", "Selesai: Langkah 16 pencerahan sebelum membaca!"),
            "todo": q("尚未打卡——讀經前做一次第 16 步即可", "Not yet—do Step 16 once before reading", "Chưa—trước khi đọc làm Bước 16 một lần", "Belum—sebelum membaca lakukan Langkah 16 sekali"),
        },
        "highlight_cards": [
            {"title": q("保惠師", "Helper", "Đấng Yên Ủi", "Penolong"), "body": q("永遠與我們同在，不是丟下我們。", "Stays with us forever; never abandons us.", "Mãi ở cùng chúng ta, không bỏ chúng ta.", "Menyertai selamanya; tidak meninggalkan kita.")},
            {"title": q("三件事", "Three works", "Ba việc", "Tiga karya"), "body": q("引導悔改、教導真理、榮耀耶穌。", "Convict, teach truth, glorify Jesus.", "Khiến ăn năn, dạy lẽ thật, tôn vinh Giê-xu.", "Menegur, mengajar, memuliakan Yesus.")},
            {"title": q("果子", "Fruit", "Trái", "Buah"), "body": q("生命記號重於恩賜表演。", "Life-fruit matters more than gift shows.", "Dấu sự sống quan trọng hơn biểu diễn ân tứ.", "Buah hidup lebih penting daripada unjuk karunia.")},
        ],
        "gestures": [
            {"step": 16, "title": q("第 16 步｜我信聖靈", "Step 16 · I Believe in the Holy Spirit", "Bước 16 · Tôi tin Đức Thánh Linh", "Langkah 16 · Aku Percaya kepada Roh Kudus"),
             "cue": q("拍胸＋拇指相勾高舉，雙掌如鴿降至胸前", "Heart + thumbs hooked high; palms descend like a dove", "Ngực + ngón cái móc giơ cao; bàn tay như bồ câu hạ xuống", "Dada + ibu jari terkait tinggi; telapak turun seperti merpati"),
             "verse_ref": "John 16:13", "desc": q("保惠師降臨同在，引導明白真理。", "The Helper comes to dwell and guide into truth.", "Đấng Yên Ủi đến ở cùng và dẫn vào lẽ thật.", "Penolong datang menyertai dan memimpin ke kebenaran.")},
        ],
        "child": _compact_child(
            "今天讀經前做第 16 步，說：「聖靈，求你幫助我明白。」",
            "Before reading today, do Step 16: 'Holy Spirit, help me understand.'",
            "Hôm nay trước khi đọc làm Bước 16: 'Thánh Linh, xin giúp con hiểu.'",
            "Hari ini sebelum membaca, Langkah 16: 'Roh Kudus, tolong aku mengerti.'",
        ),
        "advance": {
            **_base_advance(),
            "tensions": [
                {"title": q("① 位格 vs 能力", "1. Person vs Power", "1. Thân vị vs Quyền năng", "1. Pribadi vs Kuasa"),
                 "body": q("聖靈有能力，但不是可操控能量；祂是要我們順服的神。", "The Spirit has power, but is not controllable energy; He is God to obey.", "Thánh Linh có quyền năng nhưng không phải năng lượng điều khiển; Ngài là Đức Chúa Trời để chúng ta vâng phục.", "Roh berkuasa, tetapi bukan energi yang dikontrol; Ia Allah yang harus ditaati.")},
                {"title": q("② 恩賜 vs 果子", "2. Gifts vs Fruit", "2. Ân tứ vs Trái", "2. Karunia vs Buah"),
                 "body": q("恩賜叫人得益處；聖經更看重生命果子；細節依所屬教會。", "Gifts benefit others; Scripture prizes life-fruit; details follow your church.", "Ân tứ khiến người khác được ích; Kinh Thánh coi trọng trái sự sống; chi tiết theo Hội Thánh.", "Karunia bermanfaat; Alkitab lebih menekankan buah hidup; detail ikuti gereja.")},
            ],
        },
        "appendix": _base_appendix(
            [
                q("① 位置 3＋第 16 步（8 分）", "1) Position 3 + Step 16 (8 min)", "1) Vị trí 3 + Bước 16 (8 phút)", "1) Posisi 3 + Langkah 16 (8 mnt)"),
                q("② 三件事台＋果子翻卡（10 分）", "2) Three-works desk + fruit cards (10 min)", "2) Bàn ba việc + thẻ trái (10 phút)", "2) Meja tiga karya + kartu buah (10 mnt)"),
                q("③ 共讀＋求光照練習（8 分）", "3) Reading + illumination practice (8 min)", "3) Đọc + luyện xin soi sáng (8 phút)", "3) Baca + latihan pencerahan (8 mnt)"),
                q("④ 分享＋第 16 步行動（7 分）", "4) Share + Step 16 action (7 min)", "4) Chia sẻ + hành động Bước 16 (7 phút)", "4) Berbagi + aksi Langkah 16 (7 mnt)"),
            ],
            q("🛡️ 不以恩賜衡量屬靈；不逼表演；不批評他會；警惕操控式『聖靈說』。", "🛡️ No gift-measuring; no forced shows; no church-bashing; watch manipulative Spirit-claims.", "🛡️ Không lấy ân tứ đo thuộc linh; không ép biểu diễn; không chỉ trích Hội Thánh khác; cảnh giác thao túng.", "🛡️ Jangan ukur dari karunia; tanpa unjuk paksa; tanpa hina gereja lain; waspadai klaim Roh yang mengontrol."),
        ),
    }
    en = f"""<h2>I Believe in the Holy Spirit / L5 Spirit &middot; Lesson 5 of 10</h2>
<section class="b100r-sec tone-plain"><h3>1. Opening: Position 3 — The Helper Who Stays</h3>
<p>After the Ascension, Jesus promised another Helper who stays forever (John 14:16). Today at <strong>Position 3</strong> we practice <strong>Step 16</strong>: I believe in the Holy Spirit.</p>
<blockquote class="b100r-verse">I believe in the Holy Spirit.</blockquote>
<p>Step 16: hand on heart, thumbs hooked high, palms descend like a dove to the chest.</p>
</section>
<section class="b100r-sec tone-worship"><h3>2. To Confess Is to Worship: Prayer for Illumination</h3>
<p>Before Scripture or sermon, many churches pray for the Spirit to open hearts. Jesus said the Spirit of truth will guide into all truth ({_vr(verses,"43:16:13","en")}).</p>
</section>
<section class="b100r-sec tone-word"><h3>3. Scripture &amp; Faith Context: Who Is the Spirit?</h3>
<p>The Spirit is God with personhood—not mere energy. He convicts, teaches, and glorifies Jesus. {_vr(verses,"43:16:13","en")} — "{_vt(verses,"43:16:13","kjv")}". {_vr(verses,"45:8:16","en")} — "{_vt(verses,"45:8:16","kjv")}". Fruit: {_vr(verses,"48:5:22-23","en")} — "{_vt(verses,"48:5:22-23","kjv")}".</p>
<ol><li><strong>Person &amp; power</strong>: obey Him; do not use Him.</li><li><strong>Gifts &amp; fruit</strong>: fruit first; gift details follow your church.</li></ol>
</section>
<section class="b100r-sec tone-walk"><h3>4. First Steps</h3>
<ul><li>One picture: the Helper beside you when Scripture is hard.</li><li>One action: Step 16 before reading this week.</li><li>One Sunday: pray for illumination before the sermon.</li></ul>
</section>
<section class="b100r-sec tone-plain"><h3>5. Source Highlights</h3>
<ul><li>Convict, teach, glorify Jesus (John 16).</li><li>New life, presence, witness power.</li></ul>
<h4>Memory Verses (KJV)</h4>
<blockquote class="b100r-verse">"{_vt(verses,"43:16:13","kjv")}" ({_vr(verses,"43:16:13","en")})</blockquote>
<blockquote class="b100r-verse">"{_vt(verses,"45:8:16","kjv")}" ({_vr(verses,"45:8:16","en")})</blockquote>
<blockquote class="b100r-verse">"{_vt(verses,"48:5:22-23","kjv")}" ({_vr(verses,"48:5:22-23","en")})</blockquote>
</section>
<section class="b100r-sec tone-care"><h3>6. Pastoral Care: Knowing, Not Performing</h3>
<ul><li>Do not measure spirituality by a gift or feeling.</li><li>No forced filling shows in class.</li><li>Respect your church's teaching; do not bash others.</li><li>Watch manipulative "Spirit told me" claims.</li><li>Heavy disclosures: receive, do not probe, refer; crisis does not wait.</li></ul>
</section>"""
    vi = f"""<h2>Tôi Tin Đức Thánh Linh / L5 Thánh Linh &middot; Bài 5 / 10</h2>
<section class="b100r-sec tone-plain"><h3>1. Mở đầu: Vị trí 3 — Đấng Yên Ủi ở cùng</h3>
<p>Hôm nay tại <strong>Vị trí 3</strong> tập <strong>Bước 16</strong>: Tôi tin Đức Thánh Linh. Động tác như chim bồ câu hạ xuống.</p>
<blockquote class="b100r-verse">Tôi tin Đức Thánh Linh.</blockquote>
</section>
<section class="b100r-sec tone-worship"><h3>2. Xưng tín là thờ phượng: Cầu xin soi sáng</h3>
<p>Trước khi đọc Kinh Thánh／nghe giảng, xin Thánh Linh mở lòng. {_vr(verses,"43:16:13","vi")}.</p>
</section>
<section class="b100r-sec tone-word"><h3>3. Kinh Thánh &amp; Bối cảnh đức tin</h3>
<p>Thánh Linh là Đức Chúa Trời có thân vị. {_vr(verses,"43:16:13","vi")} — "{_vt(verses,"43:16:13","vi1934")}". {_vr(verses,"45:8:16","vi")} — "{_vt(verses,"45:8:16","vi1934")}". Trái: {_vr(verses,"48:5:22-23","vi")} — "{_vt(verses,"48:5:22-23","vi1934")}".</p>
<ol><li>Thân vị và quyền năng.</li><li>Ân tứ và trái — trọng trái; chi tiết theo Hội Thánh.</li></ol>
</section>
<section class="b100r-sec tone-walk"><h3>4. Tân tín hữu bước đi</h3>
<ul><li>Trước khi đọc làm Bước 16.</li><li>Chúa Nhật: cầu xin soi sáng trước bài giảng.</li></ul>
</section>
<section class="b100r-sec tone-plain"><h3>5. Trọng tâm giáo trình gốc</h3>
<ul><li>Khiến ăn năn, dạy lẽ thật, tôn vinh Giê-xu.</li></ul>
<h4>Câu gốc (VI 1934)</h4>
<blockquote class="b100r-verse">"{_vt(verses,"43:16:13","vi1934")}" ({_vr(verses,"43:16:13","vi")})</blockquote>
<blockquote class="b100r-verse">"{_vt(verses,"45:8:16","vi1934")}" ({_vr(verses,"45:8:16","vi")})</blockquote>
<blockquote class="b100r-verse">"{_vt(verses,"48:5:22-23","vi1934")}" ({_vr(verses,"48:5:22-23","vi")})</blockquote>
</section>
<section class="b100r-sec tone-care"><h3>6. Nhắc nhở chăn bầy</h3>
<ul><li>Không lấy ân tứ／cảm giác đo thuộc linh.</li><li>Không ép biểu diễn đầy dẫy.</li><li>Tôn trọng lập trường Hội Thánh; cảnh giác thao túng bằng 'Thánh Linh bảo'.</li><li>Chia sẻ nặng: đón nhận, không gặng hỏi, chuyển tuyến.</li></ul>
</section>"""
    id_ = f"""<h2>Aku Percaya kepada Roh Kudus / L5 Roh &middot; Pelajaran 5 dari 10</h2>
<section class="b100r-sec tone-plain"><h3>1. Pembuka: Posisi 3 — Penolong yang Menyertai</h3>
<p>Hari ini di <strong>Posisi 3</strong> kita melatih <strong>Langkah 16</strong>: Aku percaya kepada Roh Kudus. Gestur seperti merpati turun.</p>
<blockquote class="b100r-verse">Aku percaya kepada Roh Kudus.</blockquote>
</section>
<section class="b100r-sec tone-worship"><h3>2. Mengaku Iman adalah Menyembah: Doa Pencerahan</h3>
<p>Sebelum Firman/khotbah, banyak gereja berdoa agar Roh membuka hati. {_vr(verses,"43:16:13","id")}.</p>
</section>
<section class="b100r-sec tone-word"><h3>3. Alkitab &amp; Konteks Iman</h3>
<p>Roh adalah Allah berpribadi. {_vr(verses,"43:16:13","id")} — "{_vt(verses,"43:16:13","id_ayt")}". {_vr(verses,"45:8:16","id")} — "{_vt(verses,"45:8:16","id_ayt")}". Buah: {_vr(verses,"48:5:22-23","id")} — "{_vt(verses,"48:5:22-23","id_ayt")}".</p>
<ol><li>Pribadi dan kuasa.</li><li>Karunia dan buah — utamakan buah; detail ikuti gereja.</li></ol>
</section>
<section class="b100r-sec tone-walk"><h3>4. Langkah Awal</h3>
<ul><li>Lakukan Langkah 16 sebelum membaca.</li><li>Pada hari Minggu: doa pencerahan sebelum khotbah.</li></ul>
</section>
<section class="b100r-sec tone-plain"><h3>5. Sorotan Materi Sumber</h3>
<ul><li>Menegur, mengajar, memuliakan Yesus.</li></ul>
<h4>Ayat Hafalan (ID AYT)</h4>
<blockquote class="b100r-verse">"{_vt(verses,"43:16:13","id_ayt")}" ({_vr(verses,"43:16:13","id")})</blockquote>
<blockquote class="b100r-verse">"{_vt(verses,"45:8:16","id_ayt")}" ({_vr(verses,"45:8:16","id")})</blockquote>
<blockquote class="b100r-verse">"{_vt(verses,"48:5:22-23","id_ayt")}" ({_vr(verses,"48:5:22-23","id")})</blockquote>
</section>
<section class="b100r-sec tone-care"><h3>6. Penggembalaan</h3>
<ul><li>Jangan ukur kerohanian dari karunia/perasaan.</li><li>Tanpa paksaan unjuk dipenuhi.</li><li>Hormati pengajaran gereja; waspadai klaim Roh yang mengontrol.</li><li>Cerita berat: terima, jangan mengorek, rujuk.</li></ul>
</section>"""
    write_pack(unit, pack)
    write_reading_i18n(unit, {
        "en": {"summary": "Full lesson text (quiet reading)", "meta": "~1200 words · ~7 min", "html": en},
        "vi": {"summary": "Bai doc day du", "meta": "~1100 tu · ~7 phut", "html": vi},
        "id": {"summary": "Bacaan lengkap", "meta": "~1100 kata · ~7 menit", "html": id_},
    }, expected_sections=6)


# ---------- L6 Trinity ----------
def build_l6(verses):
    unit = "T4-T3-L6"
    keys = ("40:28:19", "47:13:14", "43:15:26")
    pack = base_pack_shell(
        unit_id=unit,
        title=q("三位一體：同一位神", "The Trinity: One True God", "Ba Ngôi: Một Đức Chúa Trời", "Tritunggal: Satu Allah yang Benar"),
        hero="assets/t3/T4-T3-L6_hero_notext.webp",
        child="assets/t3/kids/T4-T3-L6_child_story.webp",
        gallery=["../../images/t4/t3/v3/v3_s005_position_map.jpg"],
        scripture_primary=scripture_from_key(verses, "40:28:19"),
        memory_keys=list(keys),
        can_do=q(
            "能站回三角三個角落，說出「一位神、三個位格、同愛同工」，並用祝福／洗禮公式敬拜三一神。",
            "Return to three triangle corners; confess one God, three persons, one love; worship with baptism/blessing formulas.",
            "Đứng lại ba góc tam giác; xưng một Đức Chúa Trời, ba thân vị, cùng yêu thương; thờ phượng bằng công thức báp têm／chúc phước.",
            "Kembali ke tiga sudut; mengaku satu Allah, tiga pribadi, satu kasih; menyembah dengan rumus baptisan/berkat.",
        ),
        hymn_refs=[q("《三一頌》", "Doxology / Trinity Hymn", "Ca Tôn Vinh Ba Ngôi", "Doksologi Tritunggal")],
        rag_boundary=q(
            "比喻有極限不強辯；不說聖子就是聖父；不貼『聽不懂＝信心小』；細節奧祕可保留。",
            "Analogies have limits—no endless debates; do not collapse Son into Father; never label confusion as weak faith.",
            "Ẩn dụ có giới hạn—không tranh cãi vô tận; không nói Con chính là Cha; không gắn nhãn 'không hiểu = đức tin yếu'.",
            "Analogi terbatas—tanpa debat tanpa akhir; jangan menyamakan Anak dengan Bapa; jangan label bingung sebagai iman lemah.",
        ),
    )
    pack["slides"] = [
        {"slide_no": 1, "layout": "hero", "title": q("三角＝三一", "Triangle = Trinity", "Tam giác = Ba Ngôi", "Segitiga = Tritunggal"),
         "bullets": {"zh-Hant": ["一位神", "三個位格同愛同工"], "en": ["One God", "Three persons, one love"], "vi": ["Một Đức Chúa Trời", "Ba thân vị cùng yêu thương"], "id": ["Satu Allah", "Tiga pribadi, satu kasih"]},
         "speaker_note": q("太 28:19。", "Matt 28:19.", "Mat 28:19.", "Mat 28:19.")},
        {"slide_no": 2, "layout": "content", "title": q("三個角落", "Three corners", "Ba góc", "Tiga sudut"),
         "bullets": {"zh-Hant": ["位置1父", "位置2子", "位置3聖靈"], "en": ["Pos1 Father", "Pos2 Son", "Pos3 Spirit"], "vi": ["Vị trí1 Cha", "Vị trí2 Con", "Vị trí3 Thánh Linh"], "id": ["Pos1 Bapa", "Pos2 Anak", "Pos3 Roh"]},
         "speaker_note": q("第 1／4／16 步。", "Steps 1 / 4 / 16.", "Bước 1／4／16.", "Langkah 1／4／16.")},
        {"slide_no": 3, "layout": "content", "title": q("救贖同工", "Salvation together", "Cứu rỗi đồng công", "Keselamatan bersama"),
         "bullets": {"zh-Hant": ["父預備", "子完成", "靈施行"], "en": ["Father prepares", "Son accomplishes", "Spirit applies"], "vi": ["Cha sắm sẵn", "Con hoàn thành", "Thánh Linh thi hành"], "id": ["Bapa menyediakan", "Anak menggenapi", "Roh menerapkan"]},
         "speaker_note": q("弗 1:3–14。", "Eph 1:3–14.", "Ê-phê-sô 1:3–14.", "Ef 1:3–14.")},
        {"slide_no": 4, "layout": "content", "title": q("敬拜認識", "Know by worship", "Nhận biết bằng thờ phượng", "Mengenal lewat ibadah"),
         "bullets": {"zh-Hant": ["奉父子聖靈施洗", "三一祝福"], "en": ["Baptize in Father, Son, Spirit", "Trinitarian blessing"], "vi": ["Nhân danh Cha, Con, Thánh Linh", "Lời chúc phước Ba Ngôi"], "id": ["Baptis dalam Bapa, Anak, Roh", "Berkat Tritunggal"]},
         "speaker_note": q("林後 13:14。", "2 Cor 13:14.", "2 Cô 13:14.", "2 Kor 13:14.")},
        {"slide_no": 5, "layout": "content", "title": q("奧祕可敬拜", "Mystery to worship", "Huyền nhiệm để thờ", "Misteri untuk disembah"),
         "bullets": {"zh-Hant": ["比喻有極限", "聽不懂不是信心小"], "en": ["Analogies limited", "Confusion ≠ weak faith"], "vi": ["Ẩn dụ có giới hạn", "Không hiểu ≠ đức tin yếu"], "id": ["Analogi terbatas", "Bingung ≠ iman lemah"]},
         "speaker_note": q("用敬拜勝過強辯。", "Worship over forced arguments.", "Thờ phượng hơn tranh cãi ép.", "Ibadah di atas debat paksa.")},
    ]
    pack["flashcards"] = [
        {"id": "t3l6-fc-1", "verse_key": "40:28:19",
         "front": q("大使命怎樣提到三一神？", "How does the Great Commission name the Trinity?", "Đại mạng lệnh nhắc Ba Ngôi thế nào?", "Bagaimana Amanat Agung menyebut Tritunggal?"),
         "back": q("奉父、子、聖靈的名給他們施洗（太 28:19）。", "Baptizing them in the name of the Father, and of the Son, and of the Holy Ghost (Matt 28:19).", "Nhân danh Cha, Con, và Thánh Linh mà làm báp têm (Mat 28:19).", "Baptiskan mereka dalam nama Bapa dan Anak dan Roh Kudus (Mat 28:19).")},
        {"id": "t3l6-fc-2", "verse_key": "47:13:14",
         "front": q("林後 13:14 祝福提到誰？", "Whom does 2 Cor 13:14 bless in?", "2 Cô 13:14 chúc phước nhắc những ai?", "Siapa yang disebut dalam berkat 2 Kor 13:14?"),
         "back": q("主耶穌的恩惠、神的慈愛、聖靈的感動。", "The grace of the Lord Jesus Christ, the love of God, and the communion of the Holy Ghost.", "Ơn của Chúa Giê-xu, sự yêu thương của Đức Chúa Trời, sự thông công của Đức Thánh Linh.", "Kasih karunia Tuhan Yesus, kasih Allah, dan persekutuan Roh Kudus.")},
        {"id": "t3l6-fc-3", "verse_key": "43:15:26",
         "front": q("聖靈從哪裡來、為誰作見證？", "From where does the Spirit come, and for whom does He witness?", "Thánh Linh từ đâu đến và làm chứng về ai?", "Dari mana Roh datang, dan bagi siapa Ia bersaksi?"),
         "back": q("從父出來的真理聖靈，為子作見證（約 15:26）。", "The Spirit of truth proceeds from the Father and testifies of Jesus (John 15:26).", "Thánh Linh lẽ thật từ Cha mà ra, làm chứng về Con (Giăng 15:26).", "Roh kebenaran keluar dari Bapa dan bersaksi tentang Anak (Yoh 15:26).")},
    ]
    pack["quiz"] = [
        {"id": "t3l6-q1", "verse_key": "40:28:19",
         "question": q("三位一體正確認信是？", "Right confession of the Trinity?", "Xưng nhận đúng về Ba Ngôi?", "Pengakuan yang benar tentang Tritunggal?"),
         "options": {"zh-Hant": ["一位神、三個位格，同榮同愛同工", "三位就是三位不同的神", "聖子其實就是聖父換個名字", "聽不懂就代表沒有信心"], "en": ["One God, three persons, same glory and love", "Three separate gods", "The Son is only another name for the Father", "Confusion proves no faith"], "vi": ["Một Đức Chúa Trời, ba thân vị, đồng vinh và yêu thương", "Ba vị thần khác nhau", "Con chỉ là tên khác của Cha", "Không hiểu chứng tỏ không có đức tin"], "id": ["Satu Allah, tiga pribadi, sama kemuliaan dan kasih", "Tiga allah terpisah", "Anak hanyalah nama lain Bapa", "Bingung membuktikan tidak beriman"]},
         "answer_index": 0, "explanation": q("太 28:19；耶穌受洗時三位同在。", "Matt 28:19; all three present at Jesus' baptism.", "Mat 28:19; ba thân vị cùng hiện diện khi Giê-xu chịu báp têm.", "Mat 28:19; ketiga pribadi hadir saat baptisan Yesus.")},
        {"id": "t3l6-q2", "verse_key": "47:13:14",
         "question": q("初信課堂談三一時最該避免？", "What to avoid when teaching Trinity to new believers?", "Khi dạy Ba Ngôi cho tân tín hữu nên tránh gì?", "Apa yang dihindari saat mengajar Tritunggal kepada pemula?"),
         "options": {"zh-Hant": ["用有限比喻強辯到底，並羞辱聽不懂的人", "用祝福／洗禮公式敬拜", "承認奧祕並溫柔解答", "站回三角三個角落複習"], "en": ["Force endless analogy debates and shame the confused", "Worship with blessing/baptism formulas", "Admit mystery and answer gently", "Review three triangle corners"], "vi": ["Ép tranh luận ẩn dụ vô tận và làm xấu hổ người chưa hiểu", "Thờ phượng bằng lời chúc／báp têm", "Nhận huyền nhiệm và đáp dịu dàng", "Ôn lại ba góc tam giác"], "id": ["Memaksa debat analogi tanpa akhir dan mempermalukan yang bingung", "Menyembah dengan rumus berkat/baptisan", "Mengakui misteri dan menjawab lembut", "Mengulas tiga sudut segitiga"]},
         "answer_index": 0, "explanation": q("比喻有極限；敬拜幫助認識。", "Analogies are limited; worship helps knowing.", "Ẩn dụ có giới hạn; thờ phượng giúp nhận biết.", "Analogi terbatas; ibadah membantu mengenal.")},
        {"id": "t3l6-q3", "verse_key": "43:15:26",
         "question": q("聖靈與聖子的關係？", "How are Spirit and Son related?", "Thánh Linh và Con liên hệ thế nào?", "Bagaimana hubungan Roh dan Anak?"),
         "options": {"zh-Hant": ["聖靈從父而來，為子作見證、榮耀子", "聖靈與耶穌無關", "聖靈取代聖子", "聖靈只是聖子的另一個名字"], "en": ["The Spirit proceeds from the Father and witnesses to / glorifies the Son", "The Spirit is unrelated to Jesus", "The Spirit replaces the Son", "The Spirit is only another name for the Son"], "vi": ["Thánh Linh từ Cha mà ra, làm chứng và tôn vinh Con", "Thánh Linh không liên quan Giê-xu", "Thánh Linh thay thế Con", "Thánh Linh chỉ là tên khác của Con"], "id": ["Roh keluar dari Bapa dan bersaksi / memuliakan Anak", "Roh tidak berhubungan dengan Yesus", "Roh menggantikan Anak", "Roh hanyalah nama lain Anak"]},
         "answer_index": 0, "explanation": q("約 15:26；16:14。", "John 15:26; 16:14.", "Giăng 15:26; 16:14.", "Yoh 15:26; 16:14.")},
    ]
    pack["proto_content"] = {
        "trinity_desk": {
            "intro": q("點選三角三個角落：父、子、聖靈——同一位神。", "Tap three corners: Father, Son, Spirit—one God.", "Chạm ba góc: Cha, Con, Thánh Linh—một Đức Chúa Trời.", "Ketuk tiga sudut: Bapa, Anak, Roh—satu Allah."),
            "positions": [
                {"id": "father", "icon": "☝️", "badge": q("位置 1", "Pos 1", "Vị trí 1", "Posisi 1"),
                 "label": q("聖父", "Father", "Cha", "Bapa"),
                 "creed": q("我信上帝，全能的父，創造天地的主。", "I believe in God the Father Almighty, Maker of heaven and earth.", "Tôi tin Đức Chúa Trời Toàn Năng là Cha, Đấng dựng nên trời đất.", "Aku percaya kepada Allah, Bapa yang Mahakuasa, Khalik langit dan bumi."),
                 "steps": q("第 1 步：拍胸＋食指向上。", "Step 1: heart + finger up.", "Bước 1: ngực + chỉ lên.", "Langkah 1: dada + telunjuk ke atas."),
                 "worship": q("向父禱告、感謝創造與護理。", "Pray to the Father; thank Him for creation and care.", "Cầu nguyện cùng Cha; cảm tạ sáng tạo và chăm sóc.", "Berdoa kepada Bapa; syukuri ciptaan dan pemeliharaan."),
                 "join": q("父預備救恩。", "The Father prepares salvation.", "Cha sắm sẵn sự cứu rỗi.", "Bapa menyediakan keselamatan.")},
                {"id": "son", "icon": "✝️", "badge": q("位置 2", "Pos 2", "Vị trí 2", "Posisi 2"),
                 "label": q("聖子", "Son", "Con", "Anak"),
                 "creed": q("我信我主耶穌基督，上帝的獨生子。", "I believe in Jesus Christ His only Son our Lord.", "Tôi tin Chúa Giê-xu Christ, Con một Đức Chúa Trời.", "Aku percaya kepada Yesus Kristus, Anak-Nya yang tunggal, Tuhan kita."),
                 "steps": q("第 4 步：拍胸＋食指向上（同信一位神）。", "Step 4: heart + finger up (same one God).", "Bước 4: ngực + chỉ lên (cùng một Đức Chúa Trời).", "Langkah 4: dada + telunjuk (Allah yang sama)."),
                 "worship": q("奉子的名祈求；記念十架與復活。", "Pray in the Son's name; remember cross and resurrection.", "Nhân danh Con mà cầu; nhớ thập tự và phục sinh.", "Berdoa dalam nama Anak; ingat salib dan kebangkitan."),
                 "join": q("子完成救恩。", "The Son accomplishes salvation.", "Con hoàn thành sự cứu rỗi.", "Anak menggenapi keselamatan.")},
                {"id": "spirit", "icon": "🕊️", "badge": q("位置 3", "Pos 3", "Vị trí 3", "Posisi 3"),
                 "label": q("聖靈", "Spirit", "Thánh Linh", "Roh"),
                 "creed": q("我信聖靈。", "I believe in the Holy Spirit.", "Tôi tin Đức Thánh Linh.", "Aku percaya kepada Roh Kudus."),
                 "steps": q("第 16 步：鴿子降至胸前。", "Step 16: dove descends to chest.", "Bước 16: bồ câu hạ đến ngực.", "Langkah 16: merpati turun ke dada."),
                 "worship": q("靠聖靈的幫助禱告與明白。", "Pray and understand by the Spirit's help.", "Nhờ Thánh Linh giúp cầu nguyện và hiểu.", "Berdoa dan mengerti oleh pertolongan Roh."),
                 "join": q("聖靈施行救恩、為子作見證。", "The Spirit applies salvation and witnesses to the Son.", "Thánh Linh thi hành cứu rỗi và làm chứng về Con.", "Roh menerapkan keselamatan dan bersaksi tentang Anak.")},
            ],
            "care_note": q("💛 比喻有極限；聽不懂不是信心小；不把聖子說成就是聖父。", "💛 Analogies limited; confusion ≠ weak faith; do not collapse Son into Father.", "💛 Ẩn dụ có giới hạn; không hiểu ≠ đức tin yếu; không nói Con chính là Cha.", "💛 Analogi terbatas; bingung ≠ iman lemah; jangan menyamakan Anak dengan Bapa."),
        },
        "hero_lead": q("站回三角三個角落：一位神，三個位格，同愛同工。", "Return to three corners: one God, three persons, one love at work.", "Đứng lại ba góc: một Đức Chúa Trời, ba thân vị, cùng yêu thương làm việc.", "Kembali ke tiga sudut: satu Allah, tiga pribadi, satu kasih bekerja."),
        "worship_bridge": q("⛪ 主日對應：洗禮公式／三一祝福／三一頌。（依所屬教會程序）", "⛪ Sunday: baptism formula / Trinitarian blessing / Doxology. (Follow your church.)", "⛪ Chúa Nhật: công thức báp têm／chúc phước Ba Ngôi／Ca Tôn Vinh. (Theo Hội Thánh bạn.)", "⛪ Minggu: rumus baptisan / berkat Tritunggal / Doksologi. (Ikuti tata gereja.)"),
        "take_home": q("不用完美比喻才能敬拜；向父禱告、奉子的名、靠聖靈幫助。", "You need no perfect analogy to worship: pray to the Father, in the Son's name, by the Spirit's help.", "Không cần ẩn dụ hoàn hảo mới thờ: cầu cùng Cha, nhân danh Con, nhờ Thánh Linh giúp.", "Tak perlu analogi sempurna untuk menyembah: berdoa kepada Bapa, dalam nama Anak, oleh pertolongan Roh."),
        "micro_theater": q("🔺 三角巡禮：位置1第1步 → 位置2第4步 → 位置3第16步。", "🔺 Triangle walk: Pos1 Step1 → Pos2 Step4 → Pos3 Step16.", "🔺 Đi tam giác: Vị trí1 Bước1 → Vị trí2 Bước4 → Vị trí3 Bước16.", "🔺 Jalan segitiga: Pos1 Langkah1 → Pos2 Langkah4 → Pos3 Langkah16."),
        "one_action": q("這週每次禱告記得：向父、奉子的名、靠聖靈幫助。", "Each prayer this week: to the Father, in the Son's name, by the Spirit's help.", "Mỗi lần cầu nguyện tuần này: cùng Cha, nhân danh Con, nhờ Thánh Linh.", "Tiap doa minggu ini: kepada Bapa, dalam nama Anak, oleh pertolongan Roh."),
        "prayer_std": q("父、子、聖靈，同一位神，謝謝你同愛同工拯救我們。教我們用敬拜認識你，不用強辯代替敬畏。阿們。", "Father, Son, and Holy Spirit, one God, thank You for saving us in shared love. Teach us to know You by worship, not by forced debate. Amen.", "Cha, Con, Thánh Linh, một Đức Chúa Trời, cảm tạ Ngài cứu chúng con trong tình yêu đồng công. Xin dạy nhận biết bằng thờ phượng, không bằng tranh cãi ép. A-men.", "Bapa, Anak, dan Roh Kudus, satu Allah, terima kasih Engkau menyelamatkan kami dalam kasih bersama. Ajar kami mengenal-Mu lewat ibadah, bukan debat paksa. Amin."),
        "prayer_short": q("父、子、聖靈，同一位真神，願你得榮耀。阿們。", "Father, Son, and Holy Spirit, one true God, be glorified. Amen.", "Cha, Con, Thánh Linh, một Đức Chúa Trời chân thật, nguyện Ngài được tôn vinh. A-men.", "Bapa, Anak, dan Roh Kudus, satu Allah yang benar, dimuliakanlah Engkau. Amin."),
        "triad_cards": {
            "intro": q("點卡翻面：一位神・三個位格・救贖同工・比喻界線：", "Tap to flip: one God · three persons · shared salvation · analogy limits:", "Chạm lật thẻ: một Đức Chúa Trời · ba thân vị · cứu rỗi đồng công · giới hạn ẩn dụ:", "Ketuk balik: satu Allah · tiga pribadi · keselamatan bersama · batas analogi:"),
            "items": [
                {"id": "one", "front": q("① 一位神", "1. One God", "1. Một Đức Chúa Trời", "1. Satu Allah"),
                 "back": q("不是三位神；父、子、聖靈同為獨一真神。", "Not three gods; Father, Son, and Spirit are the one true God.", "Không phải ba thần; Cha, Con, Thánh Linh là một Đức Chúa Trời chân thật.", "Bukan tiga allah; Bapa, Anak, dan Roh adalah satu Allah yang benar.")},
                {"id": "three", "front": q("② 三個位格", "2. Three persons", "2. Ba thân vị", "2. Tiga pribadi"),
                 "back": q("父不是子，子不是聖靈；耶穌受洗時三位同在。", "Father is not the Son; Son is not the Spirit; all three present at Jesus' baptism.", "Cha không phải Con; Con không phải Thánh Linh; ba thân vị cùng hiện diện khi Giê-xu chịu báp têm.", "Bapa bukan Anak; Anak bukan Roh; ketiganya hadir saat baptisan Yesus.")},
                {"id": "save", "front": q("③ 同愛同工", "3. Shared saving work", "3. Đồng công cứu rỗi", "3. Karya keselamatan bersama"),
                 "back": q("父預備、子完成、聖靈施行。", "Father prepares, Son accomplishes, Spirit applies.", "Cha sắm sẵn, Con hoàn thành, Thánh Linh thi hành.", "Bapa menyediakan, Anak menggenapi, Roh menerapkan.")},
                {"id": "limit", "front": q("④ 比喻有極限", "4. Analogies limited", "4. Ẩn dụ có giới hạn", "4. Analogi terbatas"),
                 "back": q("水／太陽等比喻易出錯；最好以信心敬拜，不強辯。", "Water/sun analogies easily err; better to worship in faith than force debates.", "Ẩn dụ nước／mặt trời dễ sai; tốt hơn thờ bằng đức tin hơn tranh cãi ép.", "Analogi air/matahari mudah keliru; lebih baik menyembah dalam iman daripada memaksa debat.")},
            ],
            "care_note": q("💛 聽不懂不是信心小；奧祕可以帶著，一起敬拜。", "💛 Confusion is not weak faith; mystery may remain while we worship together.", "💛 Không hiểu không phải đức tin yếu; huyền nhiệm có thể mang theo khi cùng thờ phượng.", "💛 Bingung bukan iman lemah; misteri boleh dibawa sambil bersama menyembah."),
        },
        "confess_card": {
            "storage_key": "b100_t3_l6_note",
            "title": q("🌿 我的三一敬拜小卡", "🌿 My Trinity Worship Card", "🌿 Thẻ Thờ Phượng Ba Ngôi", "🌿 Kartu Ibadah Tritunggal"),
            "prompt": q("寫下一句向父／奉子／靠聖靈的禱告：", "Write one prayer to the Father / in the Son / by the Spirit:", "Ghi một lời cầu cùng Cha／nhân danh Con／nhờ Thánh Linh:", "Tuliskan satu doa kepada Bapa / dalam nama Anak / oleh Roh:"),
            "placeholder": q("父啊，奉耶穌的名，靠聖靈幫助，我為＿＿感謝／祈求。", "Father, in Jesus' name, by the Spirit's help, I thank / ask for ___.", "Lạy Cha, nhân danh Giê-xu, nhờ Thánh Linh giúp, con cảm tạ／cầu xin về ___.", "Bapa, dalam nama Yesus, oleh pertolongan Roh, aku bersyukur / memohon ___."),
            "save_hint": q("只保存在你的本機瀏覽器，不會上傳。", "Saved only locally; never uploaded.", "Chỉ lưu cục bộ; không tải lên.", "Hanya tersimpan lokal; tidak diunggah."),
            "care_note": q("敬拜幫助認識，強辯不一定幫助。", "Worship helps knowing; forced debate often does not.", "Thờ phượng giúp nhận biết; tranh cãi ép thường không giúp.", "Ibadah membantu mengenal; debat paksa sering tidak."),
        },
        "action48": {
            "storage_key": "b100_t3_l6_action48",
            "label": q("48 小時行動打卡", "48-hour action check-in", "Đánh dấu hành động 48 giờ", "Centang aksi 48 jam"),
            "done": q("已完成：一次禱告記得向父、奉子、靠聖靈！", "Done: one prayer remembering Father, Son, Spirit!", "Đã xong: một lời cầu nhớ Cha, Con, Thánh Linh!", "Selesai: satu doa mengingat Bapa, Anak, Roh!"),
            "todo": q("尚未打卡——做一次三一禱告即可", "Not yet—pray once with Father, Son, Spirit in view", "Chưa—cầu một lần hướng về Cha, Con, Thánh Linh", "Belum—berdoa sekali mengingat Bapa, Anak, Roh"),
        },
        "highlight_cards": [
            {"title": q("一位神", "One God", "Một Đức Chúa Trời", "Satu Allah"), "body": q("不是三神；是獨一真神。", "Not three gods; the one true God.", "Không phải ba thần; Đức Chúa Trời chân thật duy nhất.", "Bukan tiga allah; satu Allah yang benar.")},
            {"title": q("三個位格", "Three persons", "Ba thân vị", "Tiga pribadi"), "body": q("有分別，卻同榮同愛。", "Distinct, yet same glory and love.", "Có phân biệt nhưng đồng vinh và yêu thương.", "Berbeda, namun sama kemuliaan dan kasih.")},
            {"title": q("同愛同工", "Shared work", "Đồng công", "Karya bersama"), "body": q("父預備、子完成、靈施行。", "Father prepares, Son finishes, Spirit applies.", "Cha sắm sẵn, Con hoàn thành, Thánh Linh thi hành.", "Bapa menyediakan, Anak menggenapi, Roh menerapkan.")},
        ],
        "gestures": [
            {"step": 1, "title": q("第 1 步｜父", "Step 1 · Father", "Bước 1 · Cha", "Langkah 1 · Bapa"),
             "cue": q("拍胸＋食指向上", "Heart + finger up", "Ngực + chỉ lên", "Dada + telunjuk"), "verse_ref": "Matt 28:19",
             "desc": q("我信上帝，全能的父。", "I believe in God the Father Almighty.", "Tôi tin Đức Chúa Trời Toàn Năng là Cha.", "Aku percaya kepada Allah Bapa yang Mahakuasa.")},
            {"step": 4, "title": q("第 4 步｜子", "Step 4 · Son", "Bước 4 · Con", "Langkah 4 · Anak"),
             "cue": q("拍胸＋食指向上", "Heart + finger up", "Ngực + chỉ lên", "Dada + telunjuk"), "verse_ref": "Matt 28:19",
             "desc": q("我信我主耶穌基督。", "I believe in Jesus Christ our Lord.", "Tôi tin Chúa Giê-xu Christ.", "Aku percaya kepada Yesus Kristus Tuhan kita.")},
            {"step": 16, "title": q("第 16 步｜聖靈", "Step 16 · Spirit", "Bước 16 · Thánh Linh", "Langkah 16 · Roh"),
             "cue": q("鴿子降至胸前", "Dove descends to chest", "Bồ câu hạ đến ngực", "Merpati turun ke dada"), "verse_ref": "John 15:26",
             "desc": q("我信聖靈。", "I believe in the Holy Spirit.", "Tôi tin Đức Thánh Linh.", "Aku percaya kepada Roh Kudus.")},
        ],
        "child": _compact_child(
            "今天禱告時說：謝謝父、謝謝耶穌、謝謝聖靈幫助我。",
            "In prayer today say: thank You Father, thank You Jesus, thank You Holy Spirit for helping me.",
            "Hôm nay khi cầu nguyện nói: cảm ơn Cha, cảm ơn Giê-xu, cảm ơn Thánh Linh giúp con.",
            "Dalam doa hari ini ucapkan: terima kasih Bapa, terima kasih Yesus, terima kasih Roh yang menolongku.",
        ),
        "advance": {
            **_base_advance(),
            "tensions": [
                {"title": q("① 一位 vs 三位", "1. One vs Three", "1. Một vs Ba", "1. Satu vs Tiga"),
                 "body": q("不是三神，也不是一個位格換面具；是一位神、三個位格。", "Not three gods, nor one person in masks; one God in three persons.", "Không phải ba thần, cũng không phải một thân vị đổi mặt nạ; một Đức Chúa Trời, ba thân vị.", "Bukan tiga allah, bukan satu pribadi berganti topeng; satu Allah dalam tiga pribadi.")},
            ],
        },
        "appendix": _base_appendix(
            [
                q("① 三角三角落巡禮（10 分）", "1) Walk three corners (10 min)", "1) Đi ba góc (10 phút)", "1) Jalan tiga sudut (10 mnt)"),
                q("② 三一台＋翻卡（10 分）", "2) Trinity desk + flip cards (10 min)", "2) Bàn Ba Ngôi + thẻ (10 phút)", "2) Meja Tritunggal + kartu (10 mnt)"),
                q("③ 共讀＋祝福公式（8 分）", "3) Reading + blessing formula (8 min)", "3) Đọc + công thức chúc phước (8 phút)", "3) Baca + rumus berkat (8 mnt)"),
                q("④ 分享＋三一禱告行動（7 分）", "4) Share + Trinity prayer action (7 min)", "4) Chia sẻ + hành động cầu Ba Ngôi (7 phút)", "4) Berbagi + aksi doa Tritunggal (7 mnt)"),
            ],
            q("🛡️ 比喻不強辯；不羞辱聽不懂者；不把聖子說成聖父；不陷入無止盡神學辯論。", "🛡️ No forced analogy debates; no shaming the confused; no collapsing Son into Father; no endless speculative fights.", "🛡️ Không ép tranh ẩn dụ; không làm xấu hổ người chưa hiểu; không nói Con là Cha; không tranh thần học vô tận.", "🛡️ Tanpa debat analogi paksa; tanpa mempermalukan yang bingung; tanpa menyamakan Anak dengan Bapa; tanpa spekulasi tanpa akhir."),
        ),
    }
    en = f"""<h2>The Trinity: One True God / L6 Trinity &middot; Lesson 6 of 10</h2>
<section class="b100r-sec tone-plain"><h3>1. Opening: Three Corners, One God</h3>
<p>After Father (L2), Son (L3–L4), and Spirit (L5), we return to the <strong>three corners</strong> and hold them together: one God, three persons, one love.</p>
<blockquote class="b100r-verse">I believe in God the Father… and in Jesus Christ… I believe in the Holy Spirit.</blockquote>
</section>
<section class="b100r-sec tone-worship"><h3>2. To Confess Is to Worship: Baptism &amp; Blessing</h3>
<p>Baptism and blessing name Father, Son, and Spirit together ({_vr(verses,"40:28:19","en")}; {_vr(verses,"47:13:14","en")}).</p>
</section>
<section class="b100r-sec tone-word"><h3>3. Scripture &amp; Faith Context</h3>
<p>{_vr(verses,"40:28:19","en")} — "{_vt(verses,"40:28:19","kjv")}". {_vr(verses,"47:13:14","en")} — "{_vt(verses,"47:13:14","kjv")}". {_vr(verses,"43:15:26","en")} — "{_vt(verses,"43:15:26","kjv")}". Father prepares, Son accomplishes, Spirit applies.</p>
<ol><li>One God, three persons.</li><li>Analogies help a little and fail quickly—worship over forced debate.</li></ol>
</section>
<section class="b100r-sec tone-walk"><h3>4. First Steps</h3>
<ul><li>Walk Positions 1–2–3 with Steps 1, 4, 16.</li><li>Pray: to the Father, in the Son's name, by the Spirit's help.</li></ul>
</section>
<section class="b100r-sec tone-plain"><h3>5. Source Highlights</h3>
<ul><li>Triangle layout teaches Trinity.</li><li>Best response is faith-filled worship, not perfect analogies.</li></ul>
<h4>Memory Verses (KJV)</h4>
<blockquote class="b100r-verse">"{_vt(verses,"40:28:19","kjv")}" ({_vr(verses,"40:28:19","en")})</blockquote>
<blockquote class="b100r-verse">"{_vt(verses,"47:13:14","kjv")}" ({_vr(verses,"47:13:14","en")})</blockquote>
<blockquote class="b100r-verse">"{_vt(verses,"43:15:26","kjv")}" ({_vr(verses,"43:15:26","en")})</blockquote>
</section>
<section class="b100r-sec tone-care"><h3>6. Pastoral Care</h3>
<ul><li>Analogies have limits; do not shame the confused.</li><li>Do not say the Son is the Father.</li><li>Heavy disclosures: receive, do not probe, refer.</li></ul>
</section>"""
    vi = f"""<h2>Ba Ngôi: Một Đức Chúa Trời / L6 Ba Ngôi &middot; Bài 6 / 10</h2>
<section class="b100r-sec tone-plain"><h3>1. Mở đầu: Ba góc, một Đức Chúa Trời</h3>
<p>Đứng lại <strong>ba góc</strong>: Cha, Con, Thánh Linh — một Đức Chúa Trời, ba thân vị, cùng yêu thương.</p>
<blockquote class="b100r-verse">Tôi tin Đức Chúa Trời… tôi tin Chúa Giê-xu… tôi tin Đức Thánh Linh.</blockquote>
</section>
<section class="b100r-sec tone-worship"><h3>2. Xưng tín là thờ phượng</h3>
<p>Báp têm và lời chúc phước nêu Cha, Con, Thánh Linh ({_vr(verses,"40:28:19","vi")}; {_vr(verses,"47:13:14","vi")}).</p>
</section>
<section class="b100r-sec tone-word"><h3>3. Kinh Thánh &amp; Bối cảnh đức tin</h3>
<p>{_vr(verses,"40:28:19","vi")} — "{_vt(verses,"40:28:19","vi1934")}". {_vr(verses,"47:13:14","vi")} — "{_vt(verses,"47:13:14","vi1934")}". {_vr(verses,"43:15:26","vi")} — "{_vt(verses,"43:15:26","vi1934")}".</p>
<ol><li>Một Đức Chúa Trời, ba thân vị.</li><li>Ẩn dụ có giới hạn — thờ phượng hơn tranh cãi ép.</li></ol>
</section>
<section class="b100r-sec tone-walk"><h3>4. Tân tín hữu bước đi</h3>
<ul><li>Đi Vị trí 1–2–3 với Bước 1, 4, 16.</li><li>Cầu nguyện: cùng Cha, nhân danh Con, nhờ Thánh Linh.</li></ul>
</section>
<section class="b100r-sec tone-plain"><h3>5. Trọng tâm giáo trình gốc</h3>
<ul><li>Bố cục tam giác dạy Ba Ngôi.</li></ul>
<h4>Câu gốc (VI 1934)</h4>
<blockquote class="b100r-verse">"{_vt(verses,"40:28:19","vi1934")}" ({_vr(verses,"40:28:19","vi")})</blockquote>
<blockquote class="b100r-verse">"{_vt(verses,"47:13:14","vi1934")}" ({_vr(verses,"47:13:14","vi")})</blockquote>
<blockquote class="b100r-verse">"{_vt(verses,"43:15:26","vi1934")}" ({_vr(verses,"43:15:26","vi")})</blockquote>
</section>
<section class="b100r-sec tone-care"><h3>6. Nhắc nhở chăn bầy</h3>
<ul><li>Không làm xấu hổ người chưa hiểu.</li><li>Không nói Con chính là Cha.</li><li>Chia sẻ nặng: đón nhận, không gặng hỏi, chuyển tuyến.</li></ul>
</section>"""
    id_ = f"""<h2>Tritunggal: Satu Allah yang Benar / L6 Tritunggal &middot; Pelajaran 6 dari 10</h2>
<section class="b100r-sec tone-plain"><h3>1. Pembuka: Tiga Sudut, Satu Allah</h3>
<p>Kita kembali ke <strong>tiga sudut</strong>: Bapa, Anak, Roh — satu Allah, tiga pribadi, satu kasih.</p>
<blockquote class="b100r-verse">Aku percaya kepada Allah… kepada Yesus Kristus… kepada Roh Kudus.</blockquote>
</section>
<section class="b100r-sec tone-worship"><h3>2. Mengaku Iman adalah Menyembah</h3>
<p>Baptisan dan berkat menyebut Bapa, Anak, dan Roh ({_vr(verses,"40:28:19","id")}; {_vr(verses,"47:13:14","id")}).</p>
</section>
<section class="b100r-sec tone-word"><h3>3. Alkitab &amp; Konteks Iman</h3>
<p>{_vr(verses,"40:28:19","id")} — "{_vt(verses,"40:28:19","id_ayt")}". {_vr(verses,"47:13:14","id")} — "{_vt(verses,"47:13:14","id_ayt")}". {_vr(verses,"43:15:26","id")} — "{_vt(verses,"43:15:26","id_ayt")}".</p>
<ol><li>Satu Allah, tiga pribadi.</li><li>Analogi terbatas — ibadah di atas debat paksa.</li></ol>
</section>
<section class="b100r-sec tone-walk"><h3>4. Langkah Awal</h3>
<ul><li>Jalan Posisi 1–2–3 dengan Langkah 1, 4, 16.</li><li>Berdoa: kepada Bapa, dalam nama Anak, oleh pertolongan Roh.</li></ul>
</section>
<section class="b100r-sec tone-plain"><h3>5. Sorotan Materi Sumber</h3>
<ul><li>Tata letak segitiga mengajarkan Tritunggal.</li></ul>
<h4>Ayat Hafalan (ID AYT)</h4>
<blockquote class="b100r-verse">"{_vt(verses,"40:28:19","id_ayt")}" ({_vr(verses,"40:28:19","id")})</blockquote>
<blockquote class="b100r-verse">"{_vt(verses,"47:13:14","id_ayt")}" ({_vr(verses,"47:13:14","id")})</blockquote>
<blockquote class="b100r-verse">"{_vt(verses,"43:15:26","id_ayt")}" ({_vr(verses,"43:15:26","id")})</blockquote>
</section>
<section class="b100r-sec tone-care"><h3>6. Penggembalaan</h3>
<ul><li>Jangan mempermalukan yang bingung.</li><li>Jangan menyamakan Anak dengan Bapa.</li><li>Cerita berat: terima, jangan mengorek, rujuk.</li></ul>
</section>"""
    write_pack(unit, pack)
    write_reading_i18n(unit, {
        "en": {"summary": "Full lesson text (quiet reading)", "meta": "~1100 words · ~7 min", "html": en},
        "vi": {"summary": "Bai doc day du", "meta": "~1000 tu · ~7 phut", "html": vi},
        "id": {"summary": "Bacaan lengkap", "meta": "~1000 kata · ~7 menit", "html": id_},
    }, expected_sections=6)


# ---------- L7 Church ----------
def build_l7(verses):
    unit = "T4-T3-L7"
    keys = ("40:16:18", "49:4:4-6", "46:12:27")
    pack = base_pack_shell(
        unit_id=unit,
        title=q("我信聖而公之教會", "I Believe in the Holy Catholic Church", "Tôi Tin Hội Thánh Thánh Và Công", "Aku Percaya kepada Gereja yang Kudus dan Am"),
        hero="assets/t3/T4-T3-L7_hero_notext.webp",
        child="assets/t3/kids/T4-T3-L7_child_story.webp",
        gallery=["../../images/t4/t3/v3/v3_s011_gestures_3.jpg"],
        scripture_primary=scripture_from_key(verses, "40:16:18"),
        memory_keys=list(keys),
        can_do=q(
            "能在位置 4 做出第 17 步屋頂手勢，說出聖・公・一，並以「教會是家」回應主日聚集。",
            "At Position 4 do Step 17 roof gesture; name holy·catholic·one; respond to Sunday gathering as family.",
            "Tại Vị trí 4 làm Bước 17 mái nhà; nêu thánh·công·một; đáp Chúa Nhật như về nhà.",
            "Di Posisi 4 lakukan Langkah 17 atap; sebut kudus·am·satu; respons ibadah Minggu sebagai keluarga.",
        ),
        hymn_refs=[q("《這是神的家》", "This Is God's House", "Đây Là Nhà Đức Chúa Trời", "Inilah Rumah Allah")],
        rag_boundary=q(
            "接住被教會傷過的人；不排他比較；不過度理想化；聖禮細節依所屬教會。",
            "Receive the church-wounded; no exclusivism; no naive idealism; sacrament details follow your church.",
            "Đón nhận người từng bị Hội Thánh làm tổn thương; không độc quyền so sánh; không lý tưởng hóa quá mức; chi tiết thánh lễ theo Hội Thánh.",
            "Terima yang terluka gereja; tanpa eksklusivisme; tanpa idealisme naif; detail sakramen ikuti gereja."),
    )
    pack["slides"] = [
        {"slide_no": 1, "layout": "hero", "title": q("位置 4：教會是家", "Position 4: Church is family", "Vị trí 4: Hội Thánh là nhà", "Posisi 4: Gereja adalah keluarga"),
         "bullets": {"zh-Hant": ["走進三角中間", "第 17 步屋頂"], "en": ["Into triangle center", "Step 17 roof"], "vi": ["Vào giữa tam giác", "Bước 17 mái nhà"], "id": ["Masuk pusat segitiga", "Langkah 17 atap"]},
         "speaker_note": q("弗 2:19。", "Eph 2:19.", "Ê-phê-sô 2:19.", "Ef 2:19.")},
        {"slide_no": 2, "layout": "content", "title": q("聖・公・一", "Holy · Catholic · One", "Thánh · Công · Một", "Kudus · Am · Satu"),
         "bullets": {"zh-Hant": ["屬神分別", "普世公平", "一主一信一洗"], "en": ["Set apart to God", "Universal & equal", "One Lord, faith, baptism"], "vi": ["Thuộc về Chúa", "Phổ quát & bình đẳng", "Một Chúa, một đức tin, một báp têm"], "id": ["Dikuduskan bagi Allah", "Universal & setara", "Satu Tuhan, iman, baptisan"]},
         "speaker_note": q("彼前 2:9；弗 4:4–6。", "1 Pet 2:9; Eph 4:4–6.", "1 Phi 2:9; Ê-phê-sô 4:4–6.", "1Ptr 2:9; Ef 4:4–6.")},
        {"slide_no": 3, "layout": "content", "title": q("主日回家", "Sunday homecoming", "Chúa Nhật về nhà", "Minggu pulang ke rumah"),
         "bullets": {"zh-Hant": ["聚集問安", "洗禮加入家"], "en": ["Gather & greet", "Baptism joins the family"], "vi": ["Nhóm lại chào hỏi", "Báp têm gia nhập nhà"], "id": ["Berkumpul & menyapa", "Baptisan masuk keluarga"]},
         "speaker_note": q("林前 12:13。", "1 Cor 12:13.", "1 Cô 12:13.", "1 Kor 12:13.")},
        {"slide_no": 4, "layout": "content", "title": q("理想與現實", "Ideal & reality", "Lý tưởng & thực tế", "Ideal & realitas"),
         "bullets": {"zh-Hant": ["有軟弱仍是家", "一起被更新"], "en": ["Weak yet still family", "Renewed together"], "vi": ["Yếu đuối vẫn là nhà", "Cùng được đổi mới"], "id": ["Lemah namun tetap keluarga", "Diperbarui bersama"]},
         "speaker_note": q("太 16:18。", "Matt 16:18.", "Mat 16:18.", "Mat 16:18.")},
        {"slide_no": 5, "layout": "content", "title": q("牧養界線", "Pastoral boundaries", "Ranh giới chăn bầy", "Batas pastoral"),
         "bullets": {"zh-Hant": ["接住受傷者", "不排他不比較"], "en": ["Receive the wounded", "No exclusivism"], "vi": ["Đón người bị tổn thương", "Không độc quyền so sánh"], "id": ["Terima yang terluka", "Tanpa eksklusivisme"]},
         "speaker_note": q("先聽，再指路。", "Listen first, then guide.", "Nghe trước, rồi hướng dẫn.", "Dengar dulu, lalu menuntun.")},
    ]
    pack["flashcards"] = [
        {"id": "t3l7-fc-1", "verse_key": "40:16:18",
         "front": q("耶穌怎樣說到教會？", "How does Jesus speak of the church?", "Giê-xu nói về Hội Thánh thế nào?", "Bagaimana Yesus berbicara tentang gereja?"),
         "back": q("我要把我的教會建造在這磐石上；陰間的權柄不能勝過他（太 16:18）。", "I will build my church; the gates of hell shall not prevail against it (Matt 16:18).", "Ta sẽ lập Hội Thánh ta trên đá này; các cửa âm phủ chẳng thắng được hội thánh (Mat 16:18).", "Aku akan mendirikan jemaat-Ku; alam maut tidak akan menguasainya (Mat 16:18).")},
        {"id": "t3l7-fc-2", "verse_key": "49:4:4-6",
         "front": q("教會的「一」包括什麼？", "What does the church's oneness include?", "'Một' của Hội Thánh gồm gì?", "Apa yang termasuk dalam kesatuan gereja?"),
         "back": q("一體、一靈、一望、一主、一信、一洗、一神（弗 4:4–6）。", "One body, Spirit, hope, Lord, faith, baptism, God (Eph 4:4–6).", "Một thân, một Thánh Linh, một sự trông cậy, một Chúa, một đức tin, một báp têm, một Đức Chúa Trời (Ê-phê-sô 4:4–6).", "Satu tubuh, Roh, pengharapan, Tuhan, iman, baptisan, Allah (Ef 4:4–6).")},
        {"id": "t3l7-fc-3", "verse_key": "46:12:27",
         "front": q("信徒與教會身體的關係？", "How do believers relate to the church body?", "Tín hữu liên hệ thân thể Hội Thánh thế nào?", "Bagaimana orang percaya berhubungan dengan tubuh gereja?"),
         "back": q("你們就是基督的身子，並且各自作肢體（林前 12:27）。", "Ye are the body of Christ, and members in particular (1 Cor 12:27).", "Anh em là thân của Đấng Christ, và mỗi người là chi thể của thân ấy (1 Cô 12:27).", "Kamu adalah tubuh Kristus dan kamu masing-masing adalah anggotanya (1 Kor 12:27).")},
    ]
    pack["quiz"] = [
        {"id": "t3l7-q1", "verse_key": "40:16:18",
         "question": q("「教會」最核心要守住什麼？", "What is the core to keep about 'church'?", "Trọng tâm cần giữ về 'Hội Thánh'?", "Apa inti yang harus dijaga tentang 'gereja'?"),
         "options": {"zh-Hant": ["耶穌的教會／神的家，不是只指一棟建築或一塊招牌", "只有我們這間堂會才是真教會", "教會裡的人必須先完美才算家人", "教會出問題就該永遠離開且不再信任任何人"], "en": ["Jesus' church / God's family—not merely a building or brand", "Only our local brand is the true church", "People must be perfect before counting as family", "Any failure means leave forever and trust no one"], "vi": ["Hội Thánh của Giê-xu／nhà Đức Chúa Trời—không chỉ là tòa nhà hay bảng hiệu", "Chỉ hội chúng ta mới là Hội Thánh thật", "Phải hoàn hảo mới được là người nhà", "Có vấn đề thì bỏ mãi và không tin ai nữa"], "id": ["Gereja Yesus / keluarga Allah—bukan sekadar gedung atau merek", "Hanya merek lokal kita yang benar", "Orang harus sempurna dulu baru keluarga", "Ada masalah berarti pergi selamanya dan tidak percaya siapa pun"]},
         "answer_index": 0, "explanation": q("太 16:18；弗 2:19。", "Matt 16:18; Eph 2:19.", "Mat 16:18; Ê-phê-sô 2:19.", "Mat 16:18; Ef 2:19.")},
        {"id": "t3l7-q2", "verse_key": "49:4:4-6",
         "question": q("「公」最不該被理解成？", "What should 'catholic/universal' NOT mean?", "'Công' KHÔNG nên hiểu là gì?", "Apa yang TIDAK boleh dimaksud 'am/katholik'?"),
         "options": {"zh-Hant": ["某一宗派獨佔『唯一真教會』並輕看其他教會", "普世的家、在神面前人人平等", "各國各族同屬基督身體", "合一不是外表完全一樣"], "en": ["One denomination monopolizing 'the only true church' and despising others", "A universal family equal before God", "All nations belonging to Christ's body", "Unity that is not mere outward uniformity"], "vi": ["Một hệ phái độc quyền 'Hội Thánh thật duy nhất' và coi thường hội khác", "Gia đình phổ quát, bình đẳng trước Chúa", "Mọi dân tộc thuộc thân Đấng Christ", "Hiệp một không phải đồng nhất bề ngoài"], "id": ["Satu denominasi memonopoli 'satu-satunya gereja benar' dan merendahkan yang lain", "Keluarga universal setara di hadapan Allah", "Segala bangsa termasuk tubuh Kristus", "Kesatuan yang bukan sekadar keseragaman luar"]},
         "answer_index": 0, "explanation": q("公＝普世與公平；不排他。", "Catholic = universal and equitable; not exclusive.", "Công = phổ quát và công bằng; không độc quyền.", "Am = universal dan adil; tidak eksklusif.")},
        {"id": "t3l7-q3", "verse_key": "46:12:27",
         "question": q("面對被教會傷害過的人，最該先做什麼？", "What comes first with someone wounded by church?", "Với người từng bị Hội Thánh làm tổn thương, việc đầu tiên là gì?", "Apa yang pertama bagi yang terluka oleh gereja?"),
         "options": {"zh-Hant": ["先聽、先接住，不急著說『你要原諒／快回來』", "立刻要求公開原諒", "否認傷害說過『教會不可能錯』", "比較哪間教會比較好逼他換堂"], "en": ["Listen and receive first; do not rush 'forgive / come back now'", "Demand public forgiveness immediately", "Deny harm saying 'church cannot be wrong'", "Force a church comparison and switch"], "vi": ["Nghe và đón nhận trước; không vội bảo 'hãy tha／hãy trở lại ngay'", "Ép tha thứ công khai ngay", "Phủ nhận tổn thương bảo 'Hội Thánh không thể sai'", "Ép so sánh và đổi hội"], "id": ["Dengar dan terima dulu; jangan buru-buru 'ampuni / cepat kembali'", "Paksa pengampunan publik segera", "Menyangkal luka dengan 'gereja tak mungkin salah'", "Paksa membandingkan dan pindah gereja"]},
         "answer_index": 0, "explanation": q("教會是家，不是完美俱樂部；先牧養再引導。", "Church is family, not a perfect club; care first, then guide.", "Hội Thánh là nhà, không phải câu lạc bộ hoàn hảo; chăn bầy trước, rồi hướng dẫn.", "Gereja adalah keluarga, bukan klub sempurna; rawat dulu, lalu menuntun.")},
    ]
    pack["proto_content"] = {
        "church_desk": {
            "intro": q("點選聖・公・一：教會是神呼召出來的家。", "Tap holy · catholic · one: the church is God's called family.", "Chạm thánh · công · một: Hội Thánh là gia đình Đức Chúa Trời kêu gọi.", "Ketuk kudus · am · satu: gereja adalah keluarga yang dipanggil Allah."),
            "positions": [
                {"id": "holy", "icon": "✨", "badge": q("聖", "Holy", "Thánh", "Kudus"),
                 "label": q("分別為聖屬神", "Set apart to God", "Được biệt riêng thuộc Chúa", "Dikuduskan bagi Allah"),
                 "creed": q("教會聖，不是因為人完美，而是因為屬於聖潔的神。", "The church is holy not because people are perfect, but because she belongs to the holy God.", "Hội Thánh thánh không vì người hoàn hảo, nhưng vì thuộc về Đức Chúa Trời thánh khiết.", "Gereja kudus bukan karena orang sempurna, melainkan karena milik Allah yang kudus."),
                 "steps": q("第 17 步：拍胸＋雙手過頭中指相碰如屋頂。", "Step 17: heart + hands overhead, middle fingers touch like a roof.", "Bước 17: ngực + hai tay trên đầu ngón giữa chạm như mái nhà.", "Langkah 17: dada + tangan di atas kepala, jari tengah bertemu seperti atap."),
                 "worship": q("主日聚集＝家人回家。", "Sunday gathering = family coming home.", "Nhóm Chúa Nhật = gia đình về nhà.", "Persekutuan Minggu = keluarga pulang ke rumah."),
                 "join": q("你也是肢體之一（林前 12:27）。", "You too are a member (1 Cor 12:27).", "Bạn cũng là một chi thể (1 Cô 12:27).", "Kamu juga adalah anggota (1 Kor 12:27).")},
                {"id": "catholic", "icon": "🌍", "badge": q("公", "Catholic", "Công", "Am"),
                 "label": q("普世與公平", "Universal & equal", "Phổ quát & bình đẳng", "Universal & setara"),
                 "creed": q("公＝普世的家，不是某一宗派獨佔；在神面前人人平等。", "Catholic = universal family, not one brand's monopoly; equal before God.", "Công = gia đình phổ quát, không độc quyền hệ phái; bình đẳng trước Chúa.", "Am = keluarga universal, bukan monopoli merek; setara di hadapan Allah."),
                 "steps": q("屋頂下可容納各國各族。", "Under one roof: every nation and people.", "Dưới một mái nhà: mọi dân tộc.", "Di bawah satu atap: segala bangsa."),
                 "worship": q("為本地教會與他處教會各禱告一次。", "Pray once for your church and once for a church elsewhere.", "Cầu một lần cho Hội Thánh mình và một lần cho Hội Thánh nơi khác.", "Berdoa sekali bagi gerejamu dan sekali bagi gereja di tempat lain."),
                 "join": q("不把自己的堂會吹捧成唯一真教會。", "Do not boast your local church as the only true church.", "Đừng khoe hội chúng ta là Hội Thánh thật duy nhất.", "Jangan membanggakan gereja lokal sebagai satu-satunya gereja benar.")},
                {"id": "one", "icon": "🤝", "badge": q("一", "One", "Một", "Satu"),
                 "label": q("一主一信一洗", "One Lord, faith, baptism", "Một Chúa, đức tin, báp têm", "Satu Tuhan, iman, baptisan"),
                 "creed": q("身體只有一個，聖靈只有一個……一主，一信，一洗，一神（弗 4:4–6）。", "One body, one Spirit… one Lord, one faith, one baptism, one God (Eph 4:4–6).", "Chỉ có một thân, một Thánh Linh… một Chúa, một đức tin, một báp têm, một Đức Chúa Trời (Ê-phê-sô 4:4–6).", "Satu tubuh, satu Roh… satu Tuhan, satu iman, satu baptisan, satu Allah (Ef 4:4–6)."),
                 "steps": q("合一不是外表完全一樣，而是在基督裡的連結。", "Unity is not outward uniformity, but bond in Christ.", "Hiệp một không phải đồng nhất bề ngoài, mà liên kết trong Đấng Christ.", "Kesatuan bukan keseragaman luar, melainkan ikatan dalam Kristus."),
                 "worship": q("記住一位弟兄姊妹的名字，下次叫出。", "Remember one brother's/sister's name and use it next time.", "Nhớ tên một anh chị em và gọi tên lần sau.", "Ingat satu nama saudara dan sebutkan lain kali."),
                 "join": q("有軟弱仍是家；一起被神更新。", "Weakness remains, yet still family—renewed together by God.", "Dù yếu đuối vẫn là nhà—cùng được Chúa đổi mới.", "Meski lemah tetap keluarga—diperbarui bersama oleh Allah.")},
            ],
            "care_note": q("💛 接住被教會傷過的人；不急著說『你要原諒／快回來』；聖禮細節依所屬教會。", "💛 Receive the church-wounded; do not rush 'forgive / come back'; sacrament details follow your church.", "💛 Đón người từng bị tổn thương; không vội 'hãy tha／hãy trở lại'; chi tiết thánh lễ theo Hội Thánh.", "💛 Terima yang terluka gereja; jangan buru-buru 'ampuni / cepat kembali'; detail sakramen ikuti gereja."),
        },
        "hero_lead": q("走進位置 4，深練第 17 步：教會不是建築招牌，而是神呼召出來的家。", "Enter Position 4; Step 17: church is not a building brand, but God's called family.", "Vào Vị trí 4; Bước 17: Hội Thánh không phải bảng hiệu tòa nhà, mà gia đình Đức Chúa Trời kêu gọi.", "Masuk Posisi 4; Langkah 17: gereja bukan merek gedung, melainkan keluarga yang dipanggil Allah."),
        "worship_bridge": q("⛪ 主日對應：全會眾聚集、問安、洗禮／彼此為肢體。（依所屬教會程序）", "⛪ Sunday: congregational gathering, greeting, baptism / membership as body. (Follow your church.)", "⛪ Chúa Nhật: nhóm lại, chào hỏi, báp têm／làm chi thể. (Theo Hội Thánh bạn.)", "⛪ Minggu: persekutuan jemaat, salam, baptisan / keanggotaan tubuh. (Ikuti tata gereja.)"),
        "take_home": q("聖・公・一：屬神的家，普世的家，合一的家。", "Holy · catholic · one: God's family, universal family, united family.", "Thánh · công · một: nhà thuộc Chúa, nhà phổ quát, nhà hiệp một.", "Kudus · am · satu: keluarga Allah, keluarga universal, keluarga bersatu."),
        "micro_theater": q("🏠 第 17 步：拍胸 → 雙手過頭中指相碰如屋頂 → 說『教會是家』。", "🏠 Step 17: heart → roof with middle fingers → say 'church is family'.", "🏠 Bước 17: ngực → mái nhà bằng ngón giữa → nói 'Hội Thánh là nhà'.", "🏠 Langkah 17: dada → atap dengan jari tengah → ucapkan 'gereja adalah keluarga'."),
        "one_action": q("這週為你的教會禱告一次，並為另一處教會禱告一次；記住一位弟兄姊妹的名字。", "Pray once for your church and once for another church this week; remember one name.", "Tuần này cầu một lần cho Hội Thánh mình và một lần cho Hội Thánh khác; nhớ một tên anh chị em.", "Minggu ini doakan gerejamu sekali dan gereja lain sekali; ingat satu nama saudara."),
        "prayer_std": q("主耶穌，謝謝你建造教會作神的家。醫治受傷的肢體，教我們活出聖・公・一，成為彼此的家人。阿們。", "Lord Jesus, thank You for building the church as God's household. Heal wounded members; teach us holy·catholic·one life as family. Amen.", "Lạy Chúa Giê-xu, cảm tạ Ngài dựng Hội Thánh làm nhà Đức Chúa Trời. Xin chữa lành chi thể bị tổn thương; dạy chúng con sống thánh·công·một như gia đình. A-men.", "Tuhan Yesus, terima kasih Engkau mendirikan gereja sebagai rumah Allah. Sembuhkan anggota yang terluka; ajar kami hidup kudus·am·satu sebagai keluarga. Amin."),
        "prayer_short": q("主啊，謝謝你把我放在教會這個家。阿們。", "Lord, thank You for placing me in the church family. Amen.", "Lạy Chúa, cảm tạ Ngài đặt con trong gia đình Hội Thánh. A-men.", "Tuhan, terima kasih Engkau menempatkanku dalam keluarga gereja. Amin."),
        "family_cards": {
            "intro": q("點卡翻面：家・聖・公・一與受傷照顧：", "Tap to flip: family · holy · catholic · one and care for the wounded:", "Chạm lật thẻ: nhà · thánh · công · một và chăm sóc người tổn thương:", "Ketuk balik: keluarga · kudus · am · satu dan perawatan yang terluka:"),
            "items": [
                {"id": "home", "front": q("🏠 教會是家", "🏠 Church is family", "🏠 Hội Thánh là nhà", "🏠 Gereja adalah keluarga"),
                 "back": q("不再作外人，是神家裡的人了（弗 2:19）。", "No more strangers; fellow citizens of God's household (Eph 2:19).", "Không còn khách lạ; là người nhà Đức Chúa Trời (Ê-phê-sô 2:19).", "Bukan orang asing lagi; warga rumah tangga Allah (Ef 2:19).")},
                {"id": "holy", "front": q("✨ 聖", "✨ Holy", "✨ Thánh", "✨ Kudus"),
                 "back": q("屬神、分別出來；不是因為我們完美。", "Belonging to God and set apart—not because we are perfect.", "Thuộc về Chúa và được biệt riêng—không vì chúng ta hoàn hảo.", "Milik Allah dan dikuduskan—bukan karena kita sempurna.")},
                {"id": "one", "front": q("🤝 一", "🤝 One", "🤝 Một", "🤝 Satu"),
                 "back": q("一主一信一洗；合一不是外表完全一樣。", "One Lord, faith, baptism; unity is not mere uniformity.", "Một Chúa, đức tin, báp têm; hiệp một không phải đồng nhất bề ngoài.", "Satu Tuhan, iman, baptisan; kesatuan bukan sekadar keseragaman.")},
                {"id": "wound", "front": q("🩹 受傷時", "🩹 When wounded", "🩹 Khi bị tổn thương", "🩹 Saat terluka"),
                 "back": q("先聽先接住；不急著『你要原諒／快回來』；會後轉介牧者。", "Listen and receive first; do not rush 'forgive / come back'; refer afterward.", "Nghe và đón trước; không vội 'hãy tha／hãy trở lại'; chuyển tuyến sau.", "Dengar dan terima dulu; jangan buru-buru 'ampuni / cepat kembali'; rujuk setelahnya.")},
            ],
            "care_note": q("💛 教會有軟弱仍是家；一起成為更好的家人。", "💛 The church is weak yet still family; become better family together.", "💛 Hội Thánh yếu đuối vẫn là nhà; cùng trở thành người nhà tốt hơn.", "💛 Gereja lemah namun tetap keluarga; bersama menjadi keluarga yang lebih baik."),
        },
        "confess_card": {
            "storage_key": "b100_t3_l7_note",
            "title": q("🌿 我的教會之家小卡", "🌿 My Church-Family Card", "🌿 Thẻ Nhà Hội Thánh", "🌿 Kartu Keluarga Gereja"),
            "prompt": q("寫下要為誰／哪間教會禱告，或一位要記住名字的弟兄姊妹：", "Name who/which church you will pray for, or one name to remember:", "Ghi người／Hội Thánh bạn sẽ cầu nguyện, hoặc một tên cần nhớ:", "Tuliskan siapa/gereja yang akan didoakan, atau satu nama untuk diingat:"),
            "placeholder": q("主啊，我為＿＿教會／＿＿弟兄姊妹禱告；教我活出『教會是家』。", "Lord, I pray for ___ church / ___ brother or sister; teach me 'church is family'.", "Lạy Chúa, con cầu cho Hội Thánh ___／anh chị ___ ; xin dạy con sống 'Hội Thánh là nhà'.", "Tuhan, aku berdoa bagi gereja ___ / saudara ___; ajar aku 'gereja adalah keluarga'."),
            "save_hint": q("只保存在你的本機瀏覽器，不會上傳。", "Saved only locally; never uploaded.", "Chỉ lưu cục bộ; không tải lên.", "Hanya tersimpan lokal; tidak diunggah."),
            "care_note": q("陰間的權柄不能勝過祂的教會。", "The gates of hell shall not prevail against His church.", "Các cửa âm phủ chẳng thắng được Hội Thánh Ngài.", "Alam maut tidak akan menguasai jemaat-Nya."),
        },
        "action48": {
            "storage_key": "b100_t3_l7_action48",
            "label": q("48 小時行動打卡", "48-hour action check-in", "Đánh dấu hành động 48 giờ", "Centang aksi 48 jam"),
            "done": q("已完成：為教會禱告＋記住一個名字！", "Done: prayed for church + remembered one name!", "Đã xong: cầu cho Hội Thánh + nhớ một tên!", "Selesai: doakan gereja + ingat satu nama!"),
            "todo": q("尚未打卡——為教會禱告一次並記住一個名字即可", "Not yet—pray once for church and remember one name", "Chưa—cầu một lần cho Hội Thánh và nhớ một tên", "Belum—doakan gereja sekali dan ingat satu nama"),
        },
        "highlight_cards": [
            {"title": q("耶穌的教會", "Jesus' church", "Hội Thánh của Giê-xu", "Gereja Yesus"), "body": q("祂建造，陰間不能勝過。", "He builds; hell cannot prevail.", "Ngài xây dựng; âm phủ chẳng thắng được.", "Ia mendirikan; maut tidak menguasai.")},
            {"title": q("聖・公・一", "Holy · Catholic · One", "Thánh · Công · Một", "Kudus · Am · Satu"), "body": q("屬神、普世、合一的家。", "God's, universal, united family.", "Nhà thuộc Chúa, phổ quát, hiệp một.", "Keluarga milik Allah, universal, bersatu.")},
            {"title": q("肢體", "Members", "Chi thể", "Anggota"), "body": q("各自作肢體，彼此需要。", "Each a member; we need one another.", "Mỗi người là chi thể; cần lẫn nhau.", "Masing-masing anggota; saling membutuhkan.")},
        ],
        "gestures": [
            {"step": 17, "title": q("第 17 步｜聖而公之教會", "Step 17 · Holy Catholic Church", "Bước 17 · Hội Thánh Thánh Và Công", "Langkah 17 · Gereja yang Kudus dan Am"),
             "cue": q("拍胸＋雙手過頭中指相碰如屋頂", "Heart + middle fingers touch overhead like a roof", "Ngực + ngón giữa chạm trên đầu như mái nhà", "Dada + jari tengah bertemu di atas kepala seperti atap"),
             "verse_ref": "Matt 16:18", "desc": q("教會是家：神呼召出來的一家人。", "Church is family: the household God called together.", "Hội Thánh là nhà: gia đình Đức Chúa Trời kêu gọi.", "Gereja adalah keluarga: rumah tangga yang dipanggil Allah.")},
        ],
        "child": _compact_child(
            "今天為你的教會說一句謝謝，並記住一位朋友的名字。",
            "Say thank You for your church today and remember one friend's name.",
            "Hôm nay nói cảm ơn Hội Thánh và nhớ tên một bạn.",
            "Hari ini ucapkan terima kasih bagi gerejamu dan ingat satu nama sahabat.",
        ),
        "advance": {
            **_base_advance(),
            "tensions": [
                {"title": q("① 理想 vs 現實", "1. Ideal vs Reality", "1. Lý tưởng vs Thực tế", "1. Ideal vs Realitas"),
                 "body": q("教會有軟弱，仍是蒙恩罪人的家；不要因問題否認家，也不要因理想否認問題。", "The church is weak yet a household of grace; deny neither problems nor belonging.", "Hội Thánh yếu đuối vẫn là nhà của tội nhân được ơn; đừng vì vấn đề phủ nhận nhà, cũng đừng vì lý tưởng phủ nhận vấn đề.", "Gereja lemah namun tetap rumah anugerah; jangan menyangkal masalah maupun rumah.")},
                {"title": q("② 合一 vs 多元", "2. Unity vs Diversity", "2. Hiệp một vs Đa dạng", "2. Kesatuan vs Keberagaman"),
                 "body": q("『公』提醒真心信靠基督的人都屬同一教會；不排他、不輕看。", "'Catholic' reminds all who trust Christ belong to one church; no exclusivism or contempt.", "'Công' nhắc mọi người thật tin Đấng Christ đều thuộc một Hội Thánh; không độc quyền, không coi thường.", "'Am' mengingatkan semua yang percaya Kristus termasuk satu gereja; tanpa eksklusivisme atau merendahkan.")},
            ],
        },
        "appendix": _base_appendix(
            [
                q("① 位置 4＋第 17 步（8 分）", "1) Position 4 + Step 17 (8 min)", "1) Vị trí 4 + Bước 17 (8 phút)", "1) Posisi 4 + Langkah 17 (8 mnt)"),
                q("② 聖公一台＋家庭翻卡（10 分）", "2) Holy-catholic-one desk + family cards (10 min)", "2) Bàn thánh-công-một + thẻ gia đình (10 phút)", "2) Meja kudus-am-satu + kartu keluarga (10 mnt)"),
                q("③ 共讀＋主日回家對照（8 分）", "3) Reading + Sunday homecoming link (8 min)", "3) Đọc + đối chiếu Chúa Nhật về nhà (8 phút)", "3) Baca + tautan Minggu pulang ke rumah (8 mnt)"),
                q("④ 分享＋禱告／記名字行動（7 分）", "4) Share + pray/name action (7 min)", "4) Chia sẻ + cầu／nhớ tên (7 phút)", "4) Berbagi + doa/ingat nama (7 mnt)"),
            ],
            q("🛡️ 不排他比較；不否認受傷；不急著逼原諒；聖禮細節不在小組爭辯。", "🛡️ No exclusivist ranking; do not deny wounds; do not force quick forgiveness; no sacrament debates in class.", "🛡️ Không độc quyền so sánh; không phủ nhận tổn thương; không ép tha thứ nhanh; không tranh thánh lễ tại lớp.", "🛡️ Tanpa peringkat eksklusif; jangan menyangkal luka; jangan paksa ampunan cepat; tanpa debat sakramen di kelas."),
        ),
    }
    en = f"""<h2>I Believe in the Holy Catholic Church / L7 Church &middot; Lesson 7 of 10</h2>
<section class="b100r-sec tone-plain"><h3>1. Opening: Position 4 — The Church Is a Family</h3>
<p>We step into the <strong>center of the triangle (Position 4)</strong> and practice <strong>Step 17</strong>: I believe in the holy catholic church—the household God called.</p>
<blockquote class="b100r-verse">I believe in the holy catholic church.</blockquote>
</section>
<section class="b100r-sec tone-worship"><h3>2. To Confess Is to Worship: Sunday Homecoming</h3>
<p>Gathering, greeting, baptism, and mutual care are family life. Follow your church's order.</p>
</section>
<section class="b100r-sec tone-word"><h3>3. Scripture &amp; Faith Context: Holy, Catholic, One</h3>
<p>{_vr(verses,"40:16:18","en")} — "{_vt(verses,"40:16:18","kjv")}". {_vr(verses,"49:4:4-6","en")} — "{_vt(verses,"49:4:4-6","kjv")}". {_vr(verses,"46:12:27","en")} — "{_vt(verses,"46:12:27","kjv")}".</p>
<ol><li>Ideal and reality: weak yet still family.</li><li>Unity and diversity: no exclusivist monopoly.</li></ol>
</section>
<section class="b100r-sec tone-walk"><h3>4. First Steps</h3>
<ul><li>Pray for your church and another church.</li><li>Remember one name and use it next Sunday.</li></ul>
</section>
<section class="b100r-sec tone-plain"><h3>5. Source Highlights</h3>
<ul><li>Holy, catholic, one; church is family under one roof.</li></ul>
<h4>Memory Verses (KJV)</h4>
<blockquote class="b100r-verse">"{_vt(verses,"40:16:18","kjv")}" ({_vr(verses,"40:16:18","en")})</blockquote>
<blockquote class="b100r-verse">"{_vt(verses,"49:4:4-6","kjv")}" ({_vr(verses,"49:4:4-6","en")})</blockquote>
<blockquote class="b100r-verse">"{_vt(verses,"46:12:27","kjv")}" ({_vr(verses,"46:12:27","en")})</blockquote>
</section>
<section class="b100r-sec tone-care"><h3>6. Pastoral Care: Family, Not a Perfect Club</h3>
<ul><li>Receive the church-wounded; do not rush forgiveness commands.</li><li>No exclusivism or church-bashing.</li><li>Sacrament details follow your church.</li><li>Heavy disclosures: receive, do not probe, refer.</li></ul>
</section>"""
    vi = f"""<h2>Tôi Tin Hội Thánh Thánh Và Công / L7 Hội Thánh &middot; Bài 7 / 10</h2>
<section class="b100r-sec tone-plain"><h3>1. Mở đầu: Vị trí 4 — Hội Thánh là gia đình</h3>
<p>Bước vào <strong>Vị trí 4</strong>, tập <strong>Bước 17</strong>: Hội Thánh là nhà Đức Chúa Trời kêu gọi.</p>
<blockquote class="b100r-verse">Tôi tin Hội Thánh thánh và công.</blockquote>
</section>
<section class="b100r-sec tone-worship"><h3>2. Xưng tín là thờ phượng: Chúa Nhật về nhà</h3>
<p>Nhóm lại, chào hỏi, báp têm, chăm sóc nhau — đời sống gia đình. Theo Hội Thánh bạn.</p>
</section>
<section class="b100r-sec tone-word"><h3>3. Kinh Thánh &amp; Bối cảnh đức tin</h3>
<p>{_vr(verses,"40:16:18","vi")} — "{_vt(verses,"40:16:18","vi1934")}". {_vr(verses,"49:4:4-6","vi")} — "{_vt(verses,"49:4:4-6","vi1934")}". {_vr(verses,"46:12:27","vi")} — "{_vt(verses,"46:12:27","vi1934")}".</p>
<ol><li>Lý tưởng và thực tế.</li><li>Hiệp một và đa dạng — không độc quyền.</li></ol>
</section>
<section class="b100r-sec tone-walk"><h3>4. Tân tín hữu bước đi</h3>
<ul><li>Cầu cho Hội Thánh mình và một Hội Thánh khác.</li><li>Nhớ một tên anh chị em.</li></ul>
</section>
<section class="b100r-sec tone-plain"><h3>5. Trọng tâm giáo trình gốc</h3>
<ul><li>Thánh · công · một; Hội Thánh là nhà.</li></ul>
<h4>Câu gốc (VI 1934)</h4>
<blockquote class="b100r-verse">"{_vt(verses,"40:16:18","vi1934")}" ({_vr(verses,"40:16:18","vi")})</blockquote>
<blockquote class="b100r-verse">"{_vt(verses,"49:4:4-6","vi1934")}" ({_vr(verses,"49:4:4-6","vi")})</blockquote>
<blockquote class="b100r-verse">"{_vt(verses,"46:12:27","vi1934")}" ({_vr(verses,"46:12:27","vi")})</blockquote>
</section>
<section class="b100r-sec tone-care"><h3>6. Nhắc nhở chăn bầy</h3>
<ul><li>Đón người từng bị tổn thương; không vội ép tha thứ.</li><li>Không độc quyền so sánh.</li><li>Chi tiết thánh lễ theo Hội Thánh.</li><li>Chia sẻ nặng: đón nhận, không gặng hỏi, chuyển tuyến.</li></ul>
</section>"""
    id_ = f"""<h2>Aku Percaya kepada Gereja yang Kudus dan Am / L7 Gereja &middot; Pelajaran 7 dari 10</h2>
<section class="b100r-sec tone-plain"><h3>1. Pembuka: Posisi 4 — Gereja adalah Keluarga</h3>
<p>Kita masuk <strong>Posisi 4</strong> dan melatih <strong>Langkah 17</strong>: gereja adalah rumah tangga yang dipanggil Allah.</p>
<blockquote class="b100r-verse">Aku percaya kepada gereja yang kudus dan am.</blockquote>
</section>
<section class="b100r-sec tone-worship"><h3>2. Mengaku Iman adalah Menyembah: Minggu Pulang ke Rumah</h3>
<p>Berkumpul, menyapa, baptisan, saling peduli — hidup keluarga. Ikuti tata gereja Anda.</p>
</section>
<section class="b100r-sec tone-word"><h3>3. Alkitab &amp; Konteks Iman</h3>
<p>{_vr(verses,"40:16:18","id")} — "{_vt(verses,"40:16:18","id_ayt")}". {_vr(verses,"49:4:4-6","id")} — "{_vt(verses,"49:4:4-6","id_ayt")}". {_vr(verses,"46:12:27","id")} — "{_vt(verses,"46:12:27","id_ayt")}".</p>
<ol><li>Ideal dan realitas.</li><li>Kesatuan dan keberagaman — tanpa eksklusivisme.</li></ol>
</section>
<section class="b100r-sec tone-walk"><h3>4. Langkah Awal</h3>
<ul><li>Doakan gerejamu dan gereja lain.</li><li>Ingat satu nama saudara.</li></ul>
</section>
<section class="b100r-sec tone-plain"><h3>5. Sorotan Materi Sumber</h3>
<ul><li>Kudus · am · satu; gereja adalah keluarga.</li></ul>
<h4>Ayat Hafalan (ID AYT)</h4>
<blockquote class="b100r-verse">"{_vt(verses,"40:16:18","id_ayt")}" ({_vr(verses,"40:16:18","id")})</blockquote>
<blockquote class="b100r-verse">"{_vt(verses,"49:4:4-6","id_ayt")}" ({_vr(verses,"49:4:4-6","id")})</blockquote>
<blockquote class="b100r-verse">"{_vt(verses,"46:12:27","id_ayt")}" ({_vr(verses,"46:12:27","id")})</blockquote>
</section>
<section class="b100r-sec tone-care"><h3>6. Penggembalaan</h3>
<ul><li>Terima yang terluka gereja; jangan buru-buru memaksa ampunan.</li><li>Tanpa eksklusivisme.</li><li>Detail sakramen ikuti gereja.</li><li>Cerita berat: terima, jangan mengorek, rujuk.</li></ul>
</section>"""
    write_pack(unit, pack)
    write_reading_i18n(unit, {
        "en": {"summary": "Full lesson text (quiet reading)", "meta": "~1100 words · ~7 min", "html": en},
        "vi": {"summary": "Bai doc day du", "meta": "~1000 tu · ~7 phut", "html": vi},
        "id": {"summary": "Bacaan lengkap", "meta": "~1000 kata · ~7 menit", "html": id_},
    }, expected_sections=6)


def main() -> None:
    verses = load_canon_verses()
    build_l5(verses)
    build_l6(verses)
    build_l7(verses)
    print("DONE L5–L7 runtime emit")


if __name__ == "__main__":
    main()
