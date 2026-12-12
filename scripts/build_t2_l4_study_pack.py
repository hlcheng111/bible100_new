# -*- coding: utf-8 -*-
"""Build T4-T2-L4 study pack (Thy will be done). Run: python scripts/build_t2_l4_study_pack.py"""
from __future__ import annotations

from _t2_three_wills_common import (
    base_pack_shell,
    load_canon_verses,
    q,
    safety_appendix_common,
    scripture_from_key,
    write_pack,
)

UNIT_ID = "T4-T2-L4"
HERO = "assets/t2/T4-T2-L4_hero_notext.webp"
CHILD = "assets/t2/kids/T4-T2-L4_child_story.webp"
KEYS = ("40:6:10", "45:12:2", "40:26:39")


def main() -> None:
    verses = load_canon_verses()
    for k in KEYS:
        if k not in verses:
            raise KeyError(k)
    pack = base_pack_shell(
        unit_id=UNIT_ID,
        title=q(
            "願你的旨意行在地上，如同行在天上",
            "Your Will Be Done on Earth as in Heaven",
            "Ý Cha được nên dưới đất như trên trời",
            "Jadilah Kehendak-Mu di Bumi seperti di Surga",
        ),
        hero=HERO,
        child=CHILD,
        gallery=["../../images/t4/t2/v3/v3_s024_steps_2_4.jpg"],
        scripture_primary=scripture_from_key(verses, "40:6:10"),
        memory_keys=list(KEYS),
        can_do=q(
            "能說明先順服已知的話，並用「尋求→明白→遵行→降服」走一小步；主日回應時說「主，我願意」。",
            "Explain obeying what is already known, take one step of seek→understand→obey→surrender, and say 'Lord, I am willing' in Sunday response.",
            "Giải thích vâng lời đã biết, đi một bước tìm→hiểu→vâng→đầu phục, và nói 'Chúa, con sẵn lòng' khi đáp ứng Chúa Nhật.",
            "Menjelaskan menaati yang sudah diketahui, mengambil satu langkah cari→mengerti→taat→menyerah, dan berkata 'Tuhan, aku bersedia' dalam respons Minggu.",
        ),
        hymn_refs=[
            q("《我願意》", "I Surrender All", "Con xin đầu phục", "Kupersembahkan Segalanya"),
            q("《求主潔淨我心》", "Create in Me a Clean Heart", "Xin tạo nơi con lòng sạch", "Ciptakan dalamku Hati yang Bersih"),
            q("《奇異恩典》", "Amazing Grace", "Ân Điển Lạ Lùng", "Anugerah yang Mengagumkan"),
        ],
        rag_boundary=q(
            "不把旨意變成猜謎焦慮；不可用「這是神旨意」控制人；奉獻不施壓比較。",
            "Do not turn God's will into guessing anxiety; do not control people with 'this is God's will'; no offering pressure/comparisons.",
            "Không biến ý Chúa thành lo đoán; không dùng 'đây là ý Chúa' để kiểm soát; không ép/so tiền dâng.",
            "Jangan jadikan kehendak Allah tebak-tebakan cemas; jangan kendalikan orang dengan 'ini kehendak Allah'; tanpa tekanan/perbandingan persembahan.",
        ),
    )
    pack["slides"] = [
        {"slide_no": 1, "layout": "hero", "title": q("先順服已知的話", "Obey what you know", "Vâng lời đã biết", "Taat pada yang sudah tahu"),
         "bullets": {"zh-Hant": ["旨意在話語裡", "從我開始"], "en": ["Will in the Word", "Starts with me"], "vi": ["Ý trong lời Chúa", "Bắt đầu từ tôi"], "id": ["Kehendak dalam Firman", "Mulai dari aku"]},
         "speaker_note": q("不是先猜學校工作。", "Not first guessing school/job.", "Không đoán trường/việc trước.", "Bukan menebak sekolah/pekerjaan dulu.")},
        {"slide_no": 2, "layout": "content", "title": q("第 4 步手勢", "Step 4 Gesture", "Động tác bước 4", "Gestur langkah 4"),
         "bullets": {"zh-Hant": ["捧經→在地→在天"], "en": ["Hold Word → earth → heaven"], "vi": ["Bưng Kinh → đất → trời"], "id": ["Pegang Firman → bumi → surga"]},
         "speaker_note": q("三拍慢慢做。", "Three beats, slowly.", "Ba nhịp, chậm.", "Tiga ketukan, pelan.")},
        {"slide_no": 3, "layout": "content", "title": q("主日回應奉獻", "Sunday response & offering", "Đáp ứng & dâng hiến", "Respons & persembahan"),
         "bullets": {"zh-Hant": ["主，我願意", "甘心交回"], "en": ["Lord, I am willing", "Gladly return"], "vi": ["Chúa, con sẵn lòng", "Vui vẻ giao lại"], "id": ["Tuhan, aku bersedia", "Dengan sukacita mengembalikan"]},
         "speaker_note": q("依教會程序；不比較金額。", "Follow church order; no amount comparison.", "Theo hội thánh; không so số tiền.", "Ikuti tata gereja; tanpa banding jumlah.")},
        {"slide_no": 4, "layout": "content", "title": q("四步驟", "Four steps", "Bốn bước", "Empat langkah"),
         "bullets": {"zh-Hant": ["尋求・明白", "遵行・降服"], "en": ["Seek · Understand", "Obey · Surrender"], "vi": ["Tìm · Hiểu", "Vâng · Đầu phục"], "id": ["Cari · Mengerti", "Taat · Menyerah"]},
         "speaker_note": q("客西馬尼：誠實＋降服。", "Gethsemane: honesty + surrender.", "Ghết-sê-ma-nê: thật lòng + đầu phục.", "Getsemani: jujur + menyerah.")},
        {"slide_no": 5, "layout": "content", "title": q("兩個準則", "Two tests", "Hai tiêu chuẩn", "Dua ujian"),
         "bullets": {"zh-Hant": ["造就人嗎？", "榮耀神嗎？"], "en": ["Build others?", "Glorify God?"], "vi": ["Gây dựng người?", "Tôn vinh Chúa?"], "id": ["Membangun orang?", "Memuliakan Allah?"]},
         "speaker_note": q("小決定也可自問。", "Ask even for small decisions.", "Hỏi cả quyết định nhỏ.", "Tanyakan juga untuk keputusan kecil.")},
    ]
    pack["flashcards"] = [
        {"id": "t2l4-fc-1", "verse_key": "40:6:10", "front": q("第三願是什麼？", "What is the third petition?", "Nguyện thứ ba?", "Permohonan ketiga?"), "back": q("願你的旨意行在地上，如同行在天上。", "Thy will be done in earth, as it is in heaven.", "Ý Cha được nên dưới đất như trên trời.", "Jadilah kehendak-Mu di bumi seperti di surga.")},
        {"id": "t2l4-fc-2", "verse_key": "45:12:2", "front": q("如何察驗神的旨意？", "How to prove God's will?", "Làm sao thử biết ý Chúa?", "Bagaimana membedakan kehendak Allah?"), "back": q("心意更新而變化，察驗善良、純全、可喜悅的旨意。", "Be transformed by renewing of mind; prove the good, acceptable, perfect will.", "Đổi mới tâm thần, thử biết ý tốt lành, đẹp lòng, trọn vẹn.", "Berubahlah oleh pembaruan akal budi; bedakan kehendak yang baik, berkenan, sempurna.")},
        {"id": "t2l4-fc-3", "verse_key": "40:26:39", "front": q("耶穌在客西馬尼怎麼禱告？", "How did Jesus pray in Gethsemane?", "Chúa Jêsus cầu ở Ghết-sê-ma-nê thế nào?", "Bagaimana Yesus berdoa di Getsemani?"), "back": q("不要照我的意思，只要照你的意思。", "Not as I will, but as thou wilt.", "Không theo ý Con, mà theo ý Cha.", "Jangan seperti yang Aku kehendaki, melainkan seperti kehendak-Mu.")},
    ]
    pack["quiz"] = [
        {"id": "t2l4-q1", "verse_key": "40:6:10",
         "question": q("走在神旨意中的第一步？", "First step in God's will?", "Bước đầu đi trong ý Chúa?", "Langkah pertama dalam kehendak Allah?"),
         "options": {"zh-Hant": ["先順服已經知道的話", "每天猜學校與工作", "等奇蹟信號才動", "叫別人替你決定一切"], "en": ["Obey what you already know", "Guess school/job daily", "Wait only for miracle signs", "Let others decide everything"], "vi": ["Vâng lời đã biết trước", "Đoán trường/việc mỗi ngày", "Chờ dấu lạ mới làm", "Để người khác quyết hết"], "id": ["Taat pada yang sudah diketahui", "Tebak sekolah/kerja tiap hari", "Tunggu tanda mujizat saja", "Biarkan orang lain putuskan semua"]},
         "answer_index": 0, "explanation": q("最清楚的旨意已在話語裡。", "The clearest will is already in the Word.", "Ý rõ nhất đã ở trong lời Chúa.", "Kehendak paling jelas sudah dalam Firman.")},
        {"id": "t2l4-q2", "verse_key": "40:26:39",
         "question": q("客西馬尼示範了什麼？", "Gethsemane models what?", "Ghết-sê-ma-nê nêu gương gì?", "Getsemani meneladankan apa?"),
         "options": {"zh-Hant": ["誠實說出心願，然後降服", "假裝不痛、什麼都不說", "強迫神照我的意思", "放棄一切努力叫聽天由命"], "en": ["Honest desire, then surrender", "Pretend no pain and say nothing", "Force God to my will", "Quit all effort as fatalism"], "vi": ["Nói thật nguyện vọng rồi đầu phục", "Giả không đau, không nói", "Ép Chúa theo ý tôi", "Bỏ hết nỗ lực gọi là số phận"], "id": ["Jujur menyatakan keinginan lalu menyerah", "Pura-pura tak sakit dan diam", "Memaksa Allah ikut keinginanku", "Berhenti berusaha disebut nasib"]},
         "answer_index": 0, "explanation": q("主動尋求與降服等候可以並存。", "Seeking and surrender can coexist.", "Tìm kiếm và đầu phục có thể đi cùng.", "Mencari dan menyerah bisa berdampingan.")},
        {"id": "t2l4-q3", "verse_key": "45:12:2",
         "question": q("做決定可問哪兩個準則？", "Which two tests for decisions?", "Hai tiêu chuẩn quyết định?", "Dua ujian untuk keputusan?"),
         "options": {"zh-Hant": ["造就人嗎？榮耀神嗎？", "賺最多嗎？最紅嗎？", "誰力氣大聽誰？", "哪個黨說了算？"], "en": ["Build others? Glorify God?", "Earn most? Most popular?", "Whoever is strongest?", "Which party decides?"], "vi": ["Gây dựng người? Tôn vinh Chúa?", "Kiếm nhiều nhất? Nổi nhất?", "Ai mạnh nghe nấy?", "Đảng nào quyết?"], "id": ["Membangun orang? Memuliakan Allah?", "Paling untung? Paling populer?", "Siapa paling kuat?", "Partai mana yang putuskan?"]},
         "answer_index": 0, "explanation": q("林前 10:23–24、10:31。", "1 Cor 10:23–24, 10:31.", "1 Cô 10:23–24, 10:31.", "1 Kor 10:23–24, 10:31.")},
        {"id": "t2l4-q4", "verse_key": "45:12:2",
         "question": q("「這是神的旨意」不應該用來？", "'This is God's will' should not be used to?", "'Đây là ý Chúa' không nên dùng để?", "'Ini kehendak Allah' tidak boleh dipakai untuk?"),
         "options": {"zh-Hant": ["控制別人的婚姻／工作／事奉去向", "邀請一起按聖經分辨", "鼓勵愛神愛人", "提醒順服已知的話"], "en": ["Control others' marriage/job/ministry path", "Invite biblical discernment together", "Encourage loving God and neighbor", "Remind obedience to known Word"], "vi": ["Kiểm soát hôn nhân/việc/sự vụ của người khác", "Mời cùng phân định theo Kinh Thánh", "Khuyến khích yêu Chúa yêu người", "Nhắc vâng lời đã biết"], "id": ["Mengendalikan pernikahan/kerja/pelayanan orang lain", "Mengundang discernment Alkitab bersama", "Mendorong mengasihi Allah dan sesama", "Mengingatkan ketaatan pada Firman yang sudah diketahui"]},
         "answer_index": 0, "explanation": q("神的旨意不是控制工具。", "God's will is not a control tool.", "Ý Chúa không phải công cụ kiểm soát.", "Kehendak Allah bukan alat kendali.")},
    ]
    pack["proto_content"] = {
        "hero_lead": q("第三願：願你的旨意行在地上，如同行在天上——先順服已經知道的話，從我開始。", "Third petition: Your will be done on earth as in heaven—first obey what you already know, starting with me.", "Nguyện ba: Ý Cha được nên dưới đất như trên trời—trước hãy vâng lời đã biết, bắt đầu từ tôi.", "Permohonan ketiga: Jadilah kehendak-Mu di bumi seperti di surga—lebih dulu taati yang sudah diketahui, mulai dari aku."),
        "worship_bridge": q("⛪ 主日對應：回應與奉獻——甘心說「主，我願意」。（依所屬教會程序）", "⛪ Sunday: response & offering—gladly say 'Lord, I am willing.' (Follow your church's order.)", "⛪ Chúa Nhật: Đáp ứng & dâng—vui nói 'Chúa, con sẵn lòng.' (Theo hội thánh.)", "⛪ Minggu: Respons & persembahan—sukacita berkata 'Tuhan, aku bersedia.' (Ikuti tata gereja.)"),
        "take_home": q("寫下一件「已知卻還沒做」的事，這週去做一次；並用兩個準則分辨小決定。", "Write one known-but-undone act; do it once this week; use two tests for small decisions.", "Viết một việc đã biết chưa làm; làm một lần tuần này; dùng hai tiêu chuẩn cho quyết định nhỏ.", "Tulis satu hal yang sudah diketahui tetapi belum dilakukan; lakukan sekali minggu ini; pakai dua ujian untuk keputusan kecil."),
        "micro_theater": q("📖 第 4 步：捧經→左右「在地」→升額相合「在天」。", "📖 Step 4: hold the Word → open left/right 'on earth' → raise to forehead together 'in heaven'.", "📖 Bước 4: bưng Kinh → mở trái/phải 'dưới đất' → nâng trán chạm 'trên trời'.", "📖 Langkah 4: pegang Firman → buka kiri/kanan 'di bumi' → angkat ke dahi bersama 'di surga'."),
        "one_action": q("這週做一件已知卻拖延的順服；主日回應時心裡說「主，我願意」。", "This week do one delayed obedience; at Sunday response say inwardly 'Lord, I am willing.'", "Tuần này làm một việc vâng đã trì hoãn; khi đáp ứng Chúa Nhật thầm nói 'Chúa, con sẵn lòng.'", "Minggu ini lakukan satu ketaatan yang ditunda; saat respons Minggu ucapkan dalam hati 'Tuhan, aku bersedia.'"),
        "prayer_std": q("天上的父，願你的旨意行在地上，如同行在天上。求你更新我的心意，幫助我誠實禱告也勇敢降服，先順服我已經知道的話。阿們。", "Father in heaven, thy will be done on earth as in heaven. Renew my mind; help me pray honestly and surrender bravely, first obeying what I already know. Amen.", "Cha trên trời, ý Cha được nên dưới đất như trên trời. Xin đổi mới tâm thần con; giúp con cầu thật và đầu phục can đảm, trước hết vâng lời đã biết. A-men.", "Bapa di surga, jadilah kehendak-Mu di bumi seperti di surga. Perbarui akal budiku; tolong aku berdoa jujur dan menyerah dengan berani, lebih dulu menaati yang sudah kuketahui. Amin."),
        "prayer_short": q("主，我願意。不要照我的意思，只要照你的意思。阿們。", "Lord, I am willing. Not as I will, but as You will. Amen.", "Chúa, con sẵn lòng. Không theo ý con, mà theo ý Cha. A-men.", "Tuhan, aku bersedia. Bukan seperti kehendakku, melainkan kehendak-Mu. Amin."),
        "will_steps": {
            "intro": q("點選四步驟：尋求→明白→遵行→降服。", "Tap four steps: Seek → Understand → Obey → Surrender.", "Chạm bốn bước: Tìm → Hiểu → Vâng → Đầu phục.", "Ketuk empat langkah: Cari → Mengerti → Taat → Menyerah."),
            "items": [
                {"id": "seek", "front": q("尋求", "Seek", "Tìm kiếm", "Mencari"), "back": q("信有神，且信祂賞賜尋求祂的人（來 11:6）。", "Believe God is, and rewards seekers (Heb 11:6).", "Tin có Đức Chúa Trời và Ngài thưởng người tìm Ngài (Hê 11:6).", "Percaya Allah ada dan memberi upah kepada pencari-Nya (Ibr 11:6).")},
                {"id": "understand", "front": q("明白", "Understand", "Hiểu", "Mengerti"), "back": q("心意更新，察驗神的旨意（羅 12:2）。", "Mind renewed to prove God's will (Rom 12:2).", "Đổi mới tâm thần để thử biết ý Chúa (Rô-ma 12:2).", "Akal budi diperbarui untuk membedakan kehendak Allah (Rm 12:2).")},
                {"id": "obey", "front": q("遵行", "Obey", "Vâng giữ", "Taat"), "back": q("遵行天父旨意的人（太 7:21）。", "Those who do the Father's will (Matt 7:21).", "Người làm theo ý Cha (Mat 7:21).", "Mereka yang melakukan kehendak Bapa (Mat 7:21).")},
                {"id": "surrender", "front": q("降服", "Surrender", "Đầu phục", "Menyerah"), "back": q("不要照我的意思，只要照你的意思（太 26:39）。", "Not as I will, but as You will (Matt 26:39).", "Không theo ý Con, mà theo ý Cha (Mat 26:39).", "Bukan kehendakku, melainkan kehendak-Mu (Mat 26:39).")},
            ],
        },
        "decision_tests": {
            "intro": q("面對小決定，問兩句：造就人嗎？榮耀神嗎？", "For small decisions, ask two questions: Does it build others? Does it glorify God?", "Với quyết định nhỏ, hỏi hai câu: Có gây dựng người không? Có tôn vinh Chúa không?", "Untuk keputusan kecil, tanya dua: Apakah membangun orang? Apakah memuliakan Allah?"),
            "items": [
                {"id": "edify", "front": q("造就人嗎？", "Build others?", "Gây dựng người?", "Membangun orang?"), "back": q("不求自己的益處，乃求別人的益處（林前 10:23–24）。", "Seek others' good, not only self (1 Cor 10:23–24).", "Không cầu ích riêng, nhưng ích người khác (1 Cô 10:23–24).", "Jangan cari keuntungan sendiri, tetapi orang lain (1 Kor 10:23–24).")},
                {"id": "glory", "front": q("榮耀神嗎？", "Glorify God?", "Tôn vinh Chúa?", "Memuliakan Allah?"), "back": q("或吃或喝，無論做甚麼，都要為榮耀神而行（林前 10:31）。", "Whatever you do, do all to the glory of God (1 Cor 10:31).", "Hoặc ăn hoặc uống, hãy làm vì sự vinh hiển Đức Chúa Trời (1 Cô 10:31).", "Apa pun yang kamu lakukan, lakukan untuk kemuliaan Allah (1 Kor 10:31).")},
            ],
        },
        "prayer_card": {
            "storage_key": "b100_t2_l4_prayer",
            "title": q("🕊️ 「主，我願意」小卡", "🕊️ 'Lord, I am willing' card", "🕊️ Thẻ 'Chúa, con sẵn lòng'", "🕊️ Kartu 'Tuhan, aku bersedia'"),
            "prompt": q("寫下一件已知卻還沒做的事，並對主說願意：", "Write one known-but-undone act, and tell the Lord you are willing:", "Viết một việc đã biết chưa làm, và thưa Chúa sẵn lòng:", "Tulis satu hal yang sudah diketahui belum dilakukan, dan bilang kepada Tuhan kau bersedia:"),
            "placeholder": q("主，這週我願意在＿＿上順服你。", "Lord, this week I am willing to obey You in ___.", "Chúa, tuần này con sẵn lòng vâng Ngài trong ___.", "Tuhan, minggu ini aku bersedia menaati-Mu dalam ___."),
            "save_hint": q("只存在本機，不會上傳。", "Saved only on this device.", "Chỉ lưu cục bộ.", "Hanya tersimpan lokal."),
            "care_note": q("旨意不是猜謎，也不是控制別人的工具。", "God's will is not a guessing game or a tool to control others.", "Ý Chúa không phải trò đoán, cũng không phải công cụ kiểm soát người khác.", "Kehendak Allah bukan tebak-tebakan atau alat mengendalikan orang lain."),
        },
        "action48": {
            "storage_key": "b100_t2_l4_action48",
            "label": q("48 小時行動打卡", "48-hour action check-in", "Đánh dấu 48 giờ", "Centang 48 jam"),
            "done": q("已完成：做過一件已知的順服", "Done: did one known obedience", "Đã xong: đã làm một việc vâng đã biết", "Selesai: sudah melakukan satu ketaatan yang sudah diketahui"),
            "todo": q("尚未打卡——選一件已知的事去做", "Not yet—pick one known act and do it", "Chưa—chọn một việc đã biết và làm", "Belum—pilih satu hal yang sudah diketahui dan lakukan"),
        },
        "highlight_cards": [
            {"title": q("先順服已知", "Obey the known", "Vâng lời đã biết", "Taat yang sudah tahu"), "body": q("最清楚的旨意在話語裡；從一件小事開始。", "Clearest will is in the Word; start with one small act.", "Ý rõ nhất ở lời Chúa; bắt đầu một việc nhỏ.", "Kehendak paling jelas dalam Firman; mulai dari satu tindakan kecil.")},
            {"title": q("四步驟", "Four steps", "Bốn bước", "Empat langkah"), "body": q("尋求→明白→遵行→降服。", "Seek → Understand → Obey → Surrender.", "Tìm → Hiểu → Vâng → Đầu phục.", "Cari → Mengerti → Taat → Menyerah.")},
            {"title": q("兩個準則", "Two tests", "Hai tiêu chuẩn", "Dua ujian"), "body": q("造就人嗎？榮耀神嗎？", "Build others? Glorify God?", "Gây dựng người? Tôn vinh Chúa?", "Membangun orang? Memuliakan Allah?")},
        ],
        "gestures": [
            {"step": 1, "title": q("1. 神的旨意（捧經）", "1. God's will (hold Word)", "1. Ý Chúa (bưng Kinh)", "1. Kehendak Allah (pegang Firman)"), "cue": q("兩掌心向上在肚腹前平放", "Palms up, level at the belly", "Hai lòng bàn tay ngửa trước bụng", "Telapak menghadap atas di depan perut"), "desc": q("旨意先在祂的話裡。", "Will is first in His Word.", "Ý trước hết ở trong lời Ngài.", "Kehendak pertama-tama dalam Firman-Nya.")},
            {"step": 2, "title": q("2. 在地（左右移開）", "2. On earth (open sideways)", "2. Dưới đất (mở sang hai bên)", "2. Di bumi (buka ke samping)"), "cue": q("兩掌同時向左右移開", "Both palms move left and right", "Hai tay mở sang trái phải", "Kedua tangan bergerak kiri dan kanan"), "desc": q("求旨意行在地上。", "Ask that His will be done on earth.", "Xin ý Ngài được nên dưới đất.", "Mohon kehendak-Nya jadi di bumi.")},
            {"step": 3, "title": q("3. 在天（升額相合）", "3. In heaven (raise & join)", "3. Trên trời (nâng trán chạm)", "3. Di surga (angkat & rapat)"), "cue": q("兩掌升到額頭再相合，掌心仍向上", "Raise to forehead and join, palms still up", "Nâng lên trán rồi chạm nhau, lòng bàn tay vẫn ngửa", "Angkat ke dahi lalu rapat, telapak tetap menghadap atas"), "desc": q("如同行在天上。", "As it is in heaven.", "Như đã nên trên trời.", "Seperti di surga.")},
        ],
        "child": {
            "parent_tip": q("👨‍👩‍👧 用「聽媽媽說的話就去做」比喻順服已知；再做三拍手勢。不施壓奉獻。", "👨‍👩‍👧 Use 'do what Mom already said' for known obedience; then three-beat gesture. No offering pressure.", "👨‍👩‍👧 Dùng 'làm điều mẹ đã nói' cho vâng đã biết; rồi động tác ba nhịp. Không ép dâng.", "👨‍👩‍👧 Pakai 'lakukan yang sudah Mama bilang' untuk ketaatan diketahui; lalu gestur tiga ketukan. Tanpa tekanan persembahan."),
            "goals": {
                "story": q("🎯 知道神的旨意是好的，可以信靠。", "🎯 Know God's will is good and trustworthy.", "🎯 Biết ý Chúa là tốt, đáng tin.", "🎯 Tahu kehendak Allah baik dan dapat dipercaya."),
                "climb": q("🎯 分辨：不是猜謎，也不是控制別人。", "🎯 Tell it is not guessing or controlling others.", "🎯 Phân biệt: không phải đoán, cũng không kiểm soát người.", "🎯 Bedakan: bukan tebak-tebakan atau mengendalikan orang."),
                "match": q("🎯 配對：尋求／明白／遵行／降服。", "🎯 Match: Seek / Understand / Obey / Surrender.", "🎯 Ghép: Tìm / Hiểu / Vâng / Đầu phục.", "🎯 Cocokkan: Cari / Mengerti / Taat / Menyerah."),
            },
            "story_frames": [
                q("1. 耶穌在園子裡很難過，祂誠實告訴天父自己的感覺。", "1. Jesus was very sad in the garden; He honestly told Father how He felt.", "1. Chúa Jêsus rất buồn trong vườn; Ngài thật lòng thưa Cha cảm xúc mình.", "1. Yesus sangat sedih di taman; Ia jujur memberitahu Bapa perasaannya."),
                q("2. 祂說：倘若可行，求你叫這杯離開我。", "2. He said: if possible, let this cup pass from Me.", "2. Ngài nói: nếu có thể, xin cho chén này lìa khỏi Con.", "2. Ia berkata: kalau mungkin, biarlah cawan ini berlalu dari-Ku."),
                q("3. 然後祂說：然而，不要照我的意思，只要照你的意思。", "3. Then He said: nevertheless, not as I will, but as You will.", "3. Rồi Ngài nói: song không theo ý Con, mà theo ý Cha.", "3. Lalu Ia berkata: akan tetapi, bukan kehendakku, melainkan kehendak-Mu."),
                q("4. 我們也可以先做已經知道的好事，並說：主，我願意。", "4. We too can first do the good we already know, and say: Lord, I am willing.", "4. Chúng ta cũng có thể trước làm điều tốt đã biết, và nói: Chúa, con sẵn lòng.", "4. Kita juga bisa lebih dulu melakukan kebaikan yang sudah diketahui, dan berkata: Tuhan, aku bersedia."),
            ],
            "activities": [
                q("📖 三拍手勢：捧書→左右→升額。", "📖 Three-beat gesture: hold book → sides → raise to forehead.", "📖 Động tác ba nhịp: bưng sách → hai bên → nâng trán.", "📖 Gestur tiga ketukan: pegang buku → samping → angkat ke dahi."),
                q("🗣️ 齊聲：主，我願意！", "🗣️ Together: Lord, I am willing!", "🗣️ Đồng thanh: Chúa, con sẵn lòng!", "🗣️ Bersama: Tuhan, aku bersedia!"),
                q("✅ 想一件「已經知道該做」的小事，這週做一次。", "✅ Think of one small known-to-do act; do it once this week.", "✅ Nghĩ một việc nhỏ đã biết nên làm; làm một lần tuần này.", "✅ Pikirkan satu tindakan kecil yang sudah diketahui; lakukan sekali minggu ini."),
            ],
            "climb_qs": [
                {"q": q("1. 神的旨意一定要靠猜謎才找得到嗎？", "1. Must God's will be found by guessing games?", "1. Ý Chúa phải đoán mới tìm ra sao?", "1. Apakah kehendak Allah harus ditebak-tebak?"), "ans": False},
                {"q": q("2. 先做已經知道的好事，是走在神旨意裡嗎？", "2. Is doing known good a walk in God's will?", "2. Làm điều tốt đã biết có phải đi trong ý Chúa không?", "2. Apakah melakukan kebaikan yang sudah diketahui termasuk berjalan dalam kehendak Allah?"), "ans": True},
                {"q": q("3. 可以用「這是神旨意」逼別人聽你嗎？", "3. May we force others with 'this is God's will'?", "3. Có được dùng 'đây là ý Chúa' để ép người khác không?", "3. Bolehkah memaksa orang lain dengan 'ini kehendak Allah'?"), "ans": False},
                {"q": q("4. 耶穌誠實說出難過，仍然信靠天父嗎？", "4. Did Jesus honestly share sorrow and still trust Father?", "4. Chúa Jêsus thật lòng nói buồn mà vẫn tin Cha chứ?", "4. Apakah Yesus jujur menyampaikan kesedihan dan tetap percaya kepada Bapa?"), "ans": True},
            ],
            "match_pairs": [
                {"id": "a", "left": q("尋求", "Seek", "Tìm", "Cari"), "right": q("來到神面前", "Come to God", "Đến với Chúa", "Datang kepada Allah")},
                {"id": "b", "left": q("明白", "Understand", "Hiểu", "Mengerti"), "right": q("心意更新", "Mind renewed", "Đổi mới tâm thần", "Akal budi diperbarui")},
                {"id": "c", "left": q("遵行", "Obey", "Vâng", "Taat"), "right": q("去做已知的話", "Do the known Word", "Làm lời đã biết", "Lakukan Firman yang sudah tahu")},
                {"id": "d", "left": q("降服", "Surrender", "Đầu phục", "Menyerah"), "right": q("照你的意思", "As You will", "Theo ý Cha", "Seperti kehendak-Mu")},
            ],
            "action": q("今天做一件已經知道該做的小事，並說：主，我願意。", "Today do one small known-to-do act and say: Lord, I am willing.", "Hôm nay làm một việc nhỏ đã biết nên làm và nói: Chúa, con sẵn lòng.", "Hari ini lakukan satu tindakan kecil yang sudah diketahui dan bilang: Tuhan, aku bersedia."),
            "reassurance": q("💛 神的旨意是好的；你可以慢慢學順服，不用害怕猜錯。", "💛 God's will is good; you may learn obedience slowly without fear of guessing wrong.", "💛 Ý Chúa là tốt; bạn có thể học vâng chậm, không sợ đoán sai.", "💛 Kehendak Allah itu baik; kamu boleh belajar taat pelan tanpa takut salah menebak."),
        },
        "advance": {
            "context": q("羅 12:1–2 把獻上身體與心意更新連在一起；太 26:39 顯示誠實與降服並存。旨意核心是愛神愛人（太 22:37–39）。", "Rom 12:1–2 joins living sacrifice with renewed mind; Matt 26:39 holds honesty and surrender. Core will is love God and neighbor (Matt 22:37–39).", "Rô-ma 12:1–2 nối dâng thân và đổi mới tâm thần; Mat 26:39 giữ thật lòng và đầu phục. Cốt lõi ý Chúa là yêu Chúa yêu người (Mat 22:37–39).", "Rm 12:1–2 menghubungkan persembahan tubuh dengan pembaruan akal budi; Mat 26:39 memegang kejujuran dan penyerahan. Inti kehendak adalah mengasihi Allah dan sesama (Mat 22:37–39)."),
            "ext_guard": q("外部詞條僅背景；不可用「神旨意」操控決定。", "External links background only; never weaponize 'God's will' to manipulate decisions.", "Liên kết ngoài chỉ nền; không dùng 'ý Chúa' thao túng quyết định.", "Tautan luar hanya latar; jangan senjatai 'kehendak Allah' untuk memanipulasi keputusan."),
            "word_study": [
                {"term": q("θέλημα／旨意", "θέλημα / will", "θέλημα / ý muốn", "θέλημα / kehendak"), "gloss": q("意願、旨意", "will / desire", "ý muốn", "kehendak / keinginan"), "note": q("顯明旨意在話語；應用需群體分辨。", "Revealed will is in the Word; application needs communal discernment.", "Ý tỏ lộ ở lời Chúa; áp dụng cần phân định cộng đồng.", "Kehendak yang dinyatakan ada dalam Firman; penerapan butuh discernment komunitas."), "links": [{"href": "https://www.blueletterbible.org/lexicon/g2307/kjv/tr/0-1/", "title": q("BLB｜G2307", "BLB | G2307", "BLB | G2307", "BLB | G2307")}]},
            ],
            "tensions": [
                {"title": q("主權 vs 選擇", "Sovereignty vs choice", "Chủ quyền vs lựa chọn", "Kedaulatan vs pilihan"), "body": q("神能轉惡為善；人的選擇仍真實要負責。", "God can turn evil for good; human choices remain real and responsible.", "Chúa có thể biến ác thành thiện; lựa chọn người vẫn thật và phải chịu trách nhiệm.", "Allah bisa mengubah yang jahat menjadi baik; pilihan manusia tetap nyata dan bertanggung jawab.")},
                {"title": q("尋求 vs 降服", "Seeking vs surrender", "Tìm kiếm vs đầu phục", "Mencari vs menyerah"), "body": q("不是聽天由命，也不是逼神照我的意思。", "Neither fatalism nor forcing God to my will.", "Không phải số phận, cũng không ép Chúa theo ý tôi.", "Bukan fatalisme, juga bukan memaksa Allah mengikuti keinginanku.")},
            ],
            "reflect": [
                q("哪一件「已知卻還沒做」的事，你這週可以做？", "Which known-but-undone act can you do this week?", "Việc 'đã biết chưa làm' nào bạn có thể làm tuần này?", "Hal yang sudah diketahui belum dilakukan mana yang bisa kamu lakukan minggu ini?"),
                q("最近一個小決定，用兩個準則怎麼看？", "How do the two tests read your latest small decision?", "Quyết định nhỏ gần đây, hai tiêu chuẩn nói gì?", "Bagaimana dua ujian membaca keputusan kecilmu terakhir?"),
            ],
        },
        "appendix": {
            "schedule": [
                q("① 第 4 步手勢 6 分", "1) Step 4 gesture · 6 min", "1) Động tác bước 4 · 6 phút", "1) Gestur langkah 4 · 6 mnt"),
                q("② 四步驟＋兩準則 12 分", "2) Four steps + two tests · 12 min", "2) Bốn bước + hai tiêu chuẩn · 12 phút", "2) Empat langkah + dua ujian · 12 mnt"),
                q("③ 共讀課文 8–10 分", "3) Shared reading · 8–10 min", "3) Đọc chung · 8–10 phút", "3) Baca bersama · 8–10 mnt"),
                q("④ 主日回應奉獻對照 5 分", "4) Sunday response map · 5 min", "4) Đối chiếu đáp ứng · 5 phút", "4) Peta respons Minggu · 5 mnt"),
                q("⑤ 「我願意」小卡＋行動 8 分", "5) Willing card + action · 8 min", "5) Thẻ sẵn lòng + hành động · 8 phút", "5) Kartu bersedia + aksi · 8 mnt"),
            ],
            "worship_notes": q("本課對應回應／奉獻。不公開比較金額；程序依所屬教會。", "Maps to response/offering. No public amount comparison; follow your church's order.", "Ứng đáp ứng/dâng. Không so số tiền công khai; theo hội thánh.", "Sejajar respons/persembahan. Tanpa perbandingan jumlah publik; ikuti tata gereja."),
            "props": [q("四步驟卡", "Four-step cards", "Thẻ bốn bước", "Kartu empat langkah"), q("兩個準則卡", "Two-test cards", "Thẻ hai tiêu chuẩn", "Kartu dua ujian")],
            "sticking_points": [
                {"q": q("卡點 A：初信者害怕「選錯就跌出旨意」。", "Point A: fear of falling out of God's will by one wrong choice.", "Điểm A: sợ chọn sai là rơi khỏi ý Chúa.", "Kendala A: takut salah pilih langsung keluar dari kehendak Allah."), "a": q("先從愛神愛人、順服已知的話做起；卸下猜謎焦慮。", "Start with love God/neighbor and known obedience; release guessing anxiety.", "Bắt đầu yêu Chúa yêu người và vâng lời đã biết; gỡ lo đoán.", "Mulai dari mengasihi Allah/sesama dan ketaatan diketahui; lepaskan kecemasan menebak.")},
                {"q": q("卡點 B：有人用「神旨意」安排別人人生。", "Point B: someone steers others' lives with 'God's will'.", "Điểm B: ai đó dùng 'ý Chúa' sắp xếp đời người khác.", "Kendala B: seseorang mengatur hidup orang lain dengan 'kehendak Allah'."), "a": q("要合乎聖經並群體分辨；不可操控婚姻／工作／事奉去向。", "Stay biblical and communal; never manipulate marriage/job/ministry direction.", "Giữ đúng Kinh Thánh và phân định cộng đồng; không thao túng hôn nhân/việc/sự vụ.", "Tetap alkitabiah dan komunal; jangan memanipulasi arah pernikahan/kerja/pelayanan.")},
            ],
            "excuses": [
                {"q": q("1. 我還看不清大方向，所以什麼都先不做。", "1. I don't see the big path, so I do nothing.", "1. Chưa thấy hướng lớn nên chưa làm gì.", "1. Belum melihat arah besar jadi tidak melakukan apa-apa."), "a": q("先做已經知道的一件小事。", "First do one small known act.", "Trước hãy làm một việc nhỏ đã biết.", "Lebih dulu lakukan satu tindakan kecil yang sudah diketahui.")},
                {"q": q("2. 願你的旨意＝聽天由命。", "2. Your will = fatalism.", "2. Ý Cha = phó mặc số phận.", "2. Kehendak-Mu = pasrah nasib."), "a": q("是相信神最好，並主動尋求與遵行。", "It means trusting God's best while actively seeking and obeying.", "Nghĩa là tin Chúa tốt nhất, vừa tìm vừa vâng.", "Artinya percaya yang terbaik dari Allah sambil aktif mencari dan taat.")},
            ],
            "do_not_use_redbox": q("🛡️ 刻意不採用：① 猜謎式焦慮；② 用旨意控制人；③ 奉獻金額比較／施壓；④ 宿命放棄一切努力。", "🛡️ Do Not Use: (1) guessing anxiety; (2) controlling with 'God's will'; (3) offering amount pressure/comparison; (4) fatalistic quitting.", "🛡️ Không dùng: (1) lo đoán; (2) kiểm soát bằng 'ý Chúa'; (3) ép/so tiền dâng; (4) bỏ cuộc kiểu định mệnh.", "🛡️ Jangan: (1) kecemasan menebak; (2) mengendalikan dengan 'kehendak Allah'; (3) tekanan/perbandingan jumlah persembahan; (4) menyerah fatalistik."),
            **safety_appendix_common(),
            "child_lead": q("兒童：客西馬尼短故事→三拍手勢→「主我願意」；不談奉獻金額。", "Kids: short Gethsemane story → three-beat gesture → 'Lord I am willing'; no offering amounts.", "Thiếu nhi: chuyện ngắn Ghết-sê-ma-nê → ba nhịp → 'Chúa con sẵn lòng'; không nói số tiền dâng.", "Anak: cerita singkat Getsemani → gestur tiga ketukan → 'Tuhan aku bersedia'; tanpa jumlah persembahan."),
        },
    }
    write_pack(UNIT_ID, pack)


if __name__ == "__main__":
    main()
