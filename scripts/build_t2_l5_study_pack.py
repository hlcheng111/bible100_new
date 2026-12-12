# -*- coding: utf-8 -*-
"""Build T4-T2-L5 study pack (daily bread). Run: python scripts/build_t2_l5_study_pack.py"""
from __future__ import annotations

from _t2_three_wills_common import (
    base_pack_shell,
    load_canon_verses,
    q,
    safety_appendix_common,
    scripture_from_key,
    write_pack,
)

UNIT_ID = "T4-T2-L5"
HERO = "assets/t2/T4-T2-L5_hero_notext.webp"
CHILD = "assets/t2/kids/T4-T2-L5_child_story.webp"
KEYS = ("40:6:11", "40:6:34", "40:6:32", "20:30:8")


def main() -> None:
    verses = load_canon_verses()
    for k in KEYS:
        if k not in verses:
            raise KeyError(k)
    pack = base_pack_shell(
        unit_id=UNIT_ID,
        title=q("我們日用的飲食，今日賜給我們", "Give Us This Day Our Daily Bread", "Xin cho chúng tôi hôm nay đồ ăn đủ dùng", "Berikanlah Kami pada Hari Ini Makanan Kami yang Cukup"),
        hero=HERO,
        child=CHILD,
        gallery=["../../images/t4/t2/v3/v3_s025_steps_5_8.jpg"],
        scripture_primary=scripture_from_key(verses, "40:6:11"),
        memory_keys=list(KEYS),
        can_do=q(
            "能把每天的需要交託天父，並在感恩中盡本分；主日代禱時記念缺乏的人。",
            "Entrust daily needs to the Father, work faithfully with thanksgiving, and remember those in need during Sunday intercession.",
            "Giao nhu cầu hằng ngày cho Cha, làm bổn phận với lòng biết ơn, và nhớ người thiếu thốn trong lời cầu thay Chúa Nhật.",
            "Menyerahkan kebutuhan harian kepada Bapa, bekerja setia dengan syukur, dan mengingat yang berkekurangan dalam doa syafaat Minggu.",
        ),
        hymn_refs=[
            q("《感恩歌》", "Now Thank We All Our God", "Hãy cảm tạ Chúa", "Marilah Bersyukur"),
            q("《主是我供應》", "Jehovah Jireh", "Chúa là Đấng sắm sẵn", "TUHAN Menyediakan"),
            q("《奇異恩典》", "Amazing Grace", "Ân Điển Lạ Lùng", "Anugerah yang Mengagumkan"),
        ],
        rag_boundary=q(
            "不講成功神學；不對受苦者說「信心太小」；分享不比較金額。",
            "No prosperity gospel; never tell sufferers their faith is too small; sharing without comparing amounts.",
            "Không thần học thành công; không bảo người khổ 'đức tin quá nhỏ'; chia sẻ không so số tiền.",
            "Tanpa teologi kemakmuran; jangan bilang penderita imannya terlalu kecil; berbagi tanpa membandingkan jumlah.",
        ),
    )
    pack["slides"] = [
        {"slide_no": 1, "layout": "hero", "title": q("日用的飲食", "Daily bread", "Đồ ăn đủ dùng", "Roti sehari-hari"),
         "bullets": {"zh-Hant": ["不是提款機", "承認恩典供應"], "en": ["Not an ATM", "Admit grace & provision"], "vi": ["Không phải máy rút tiền", "Nhận ân điển cung ứng"], "id": ["Bukan ATM", "Akui anugerah & penyediaan"]},
         "speaker_note": q("從三願走進四求第一求。", "From three petitions into first of four asks.", "Từ ba nguyện vào cầu thứ nhất trong bốn cầu.", "Dari tiga permohonan ke permintaan pertama dari empat.")},
        {"slide_no": 2, "layout": "content", "title": q("第 5 步手勢", "Step 5 gesture", "Động tác bước 5", "Gestur langkah 5"),
         "bullets": {"zh-Hant": ["口前＝飲食", "劃圓到腹＝賜給"], "en": ["Mouth = bread", "Arc to belly = give"], "vi": ["Trước miệng = đồ ăn", "Vòng xuống bụng = ban"], "id": ["Mulut = makanan", "Busur ke perut = beri"]},
         "speaker_note": q("站第三位置。", "Stand in position three.", "Đứng vị trí ba.", "Berdiri di posisi tiga.")},
        {"slide_no": 3, "layout": "content", "title": q("主日代禱感恩", "Sunday intercession", "Cầu thay & cảm tạ", "Syafaat & syukur"),
         "bullets": {"zh-Hant": ["我們的需要", "先謝再求"], "en": ["Our needs", "Thanks then ask"], "vi": ["Nhu cầu chúng ta", "Tạ ơn rồi cầu"], "id": ["Kebutuhan kami", "Syukur lalu mohon"]},
         "speaker_note": q("依教會程序。", "Follow church order.", "Theo hội thánh.", "Ikuti tata gereja.")},
        {"slide_no": 4, "layout": "content", "title": q("嗎哪四點", "Manna four points", "Ma-na bốn điểm", "Empat poin manna"),
         "bullets": {"zh-Hant": ["每天收每天的", "剛剛好・不囤積"], "en": ["Daily portion", "Just enough · no hoarding"], "vi": ["Phần mỗi ngày", "Vừa đủ · không tích trữ"], "id": ["Bagian harian", "Cukup · tanpa menimbun"]},
         "speaker_note": q("出 16；太 6:25–34。", "Exod 16; Matt 6:25–34.", "Xuất 16; Mat 6:25–34.", "Kel 16; Mat 6:25–34.")},
        {"slide_no": 5, "layout": "content", "title": q("三件功課", "Three lessons", "Ba bài học", "Tiga pelajaran"),
         "bullets": {"zh-Hant": ["盡力・分享", "知足"], "en": ["Work · Share", "Contentment"], "vi": ["Làm việc · Chia sẻ", "Biết đủ"], "id": ["Bekerja · Berbagi", "Puas"]},
         "speaker_note": q("供應是恩典不是交易。", "Provision is grace, not a deal.", "Cung ứng là ân điển, không giao dịch.", "Penyediaan adalah anugerah, bukan transaksi.")},
    ]
    pack["flashcards"] = [
        {"id": "t2l5-fc-1", "verse_key": "40:6:11", "front": q("第一求是什麼？", "What is the first ask?", "Cầu thứ nhất?", "Permintaan pertama?"), "back": q("我們日用的飲食，今日賜給我們。", "Give us this day our daily bread.", "Xin cho chúng tôi hôm nay đồ ăn đủ dùng.", "Berikanlah kami pada hari ini makanan kami yang cukup.")},
        {"id": "t2l5-fc-2", "verse_key": "40:6:34", "front": q("明天怎麼辦？", "What about tomorrow?", "Còn ngày mai?", "Bagaimana dengan besok?"), "back": q("不要為明天憂慮；一天的難處一天當就夠了。", "Take no thought for the morrow; sufficient unto the day is the evil thereof.", "Đừng lo về ngày mai; sự khó nhọc ngày nào đủ cho ngày ấy.", "Janganlah kuatir akan hari besok; kesusahan sehari cukuplah untuk sehari.")},
        {"id": "t2l5-fc-3", "verse_key": "40:6:32", "front": q("天父知道什麼？", "What does the Father know?", "Cha biết gì?", "Bapa mengetahui apa?"), "back": q("你們需用的這一切東西，你們的天父是知道的。", "Your heavenly Father knoweth that ye have need of all these things.", "Cha các ngươi ở trên trời đã biết các ngươi cần mọi điều ấy.", "Bapamu yang di surga mengetahui bahwa kamu memerlukan semuanya itu.")},
        {"id": "t2l5-fc-4", "verse_key": "20:30:8", "front": q("亞古珥求什麼？", "What did Agur ask?", "A-gu-rơ cầu gì?", "Apa yang diminta Agur?"), "back": q("使我也不貧窮也不富足；賜給我需用的飲食。", "Give me neither poverty nor riches; feed me with food convenient for me.", "Xin đừng để tôi nghèo cũng đừng giàu; hãy ban đồ ăn cần dùng.", "Jangan berikan kepadaku kemiskinan atau kekayaan; berikan makanan yang kubutuhkan.")},
    ]
    pack["quiz"] = [
        {"id": "t2l5-q1", "verse_key": "40:6:11",
         "question": q("求日用飲食主要是？", "Asking daily bread mainly means?", "Cầu đồ ăn đủ dùng chủ yếu là?", "Meminta roti sehari-hari terutama berarti?"),
         "options": {"zh-Hant": ["承認每天供應出於天父恩典", "把神當提款機", "保證立刻發財", "叫人不做工"], "en": ["Admit daily provision is the Father's grace", "Treat God as an ATM", "Guarantee instant riches", "Excuse not working"], "vi": ["Nhận cung ứng hằng ngày là ân điển Cha", "Coi Chúa là máy rút tiền", "Bảo đảm giàu ngay", "Bào chữa không làm việc"], "id": ["Mengakui penyediaan harian adalah anugerah Bapa", "Memperlakukan Allah sebagai ATM", "Menjamin kaya seketika", "Membenarkan tidak bekerja"]},
         "answer_index": 0, "explanation": q("信靠且盡本分。", "Trust and do your part.", "Tin cậy và làm bổn phận.", "Percaya dan kerjakan bagianmu.")},
        {"id": "t2l5-q2", "verse_key": "40:6:32",
         "question": q("嗎哪精神提醒？", "Manna spirit reminds us?", "Tinh thần ma-na nhắc?", "Semangat manna mengingatkan?"),
         "options": {"zh-Hant": ["每天收每天的分，剛剛好", "盡量囤積到明天", "埋怨就能多得", "只顧自己不管別人"], "en": ["Gather each day's portion—just enough", "Hoard for tomorrow", "Complaining gets more", "Only care for self"], "vi": ["Mỗi ngày lấy phần ngày ấy—vừa đủ", "Tích trữ đến mai", "Phàn nàn sẽ được nhiều", "Chỉ lo mình"], "id": ["Kumpulkan bagian tiap hari—cukup saja", "Menimbun untuk besok", "Mengeluh mendapat lebih", "Hanya peduli diri"]},
         "answer_index": 0, "explanation": q("出 16：剛剛好，不囤積焦慮。", "Exod 16: just enough; no hoarding anxiety.", "Xuất 16: vừa đủ; không tích trữ lo âu.", "Kel 16: cukup saja; tanpa menimbun kecemasan.")},
        {"id": "t2l5-q3", "verse_key": "40:6:34",
         "question": q("信靠供應與盡本分的關係？", "Trust and work relate how?", "Tin cậy và làm việc liên hệ thế nào?", "Percaya dan bekerja berhubungan bagaimana?"),
         "options": {"zh-Hant": ["做工也不憂慮；交託不逃避", "只禱告不做工", "只靠自己不算計神", "信主就保證永不生病"], "en": ["Work without anxious worry; entrust without escaping duty", "Only pray, never work", "Only self-reliance, never entrust", "Faith guarantees never being sick"], "vi": ["Làm việc không lo âu; giao phó không trốn tránh", "Chỉ cầu không làm", "Chỉ tự lực không giao", "Tin là không bao giờ bệnh"], "id": ["Bekerja tanpa kuatir; menyerahkan tanpa lari dari tugas", "Hanya berdoa, tidak bekerja", "Hanya mengandalkan diri", "Iman menjamin tidak pernah sakit"]},
         "answer_index": 0, "explanation": q("兩個張力要並存。", "Hold both tensions together.", "Giữ cả hai sự căng.", "Pegang kedua ketegangan bersama.")},
        {"id": "t2l5-q4", "verse_key": "20:30:8",
         "question": q("牧養上應避免？", "Pastorally avoid?", "Về chăn dắt nên tránh?", "Secara pastoral hindari?"),
         "options": {"zh-Hant": ["成功神學與「信心太小」定罪", "傾聽失業病痛的現實", "鼓勵知足與分享", "需要時轉介關懷同工"], "en": ["Prosperity gospel and blaming 'little faith'", "Listening to job loss and illness", "Encouraging contentment and sharing", "Referring to care workers when needed"], "vi": ["Thần học thành công và kết tội 'đức tin nhỏ'", "Lắng nghe thất nghiệp bệnh tật", "Khuyến khích biết đủ và chia sẻ", "Chuyển cho đồng công chăm sóc khi cần"], "id": ["Teologi kemakmuran dan menyalahkan 'iman kecil'", "Mendengarkan pengangguran dan sakit", "Mendorong kepuasan dan berbagi", "Merujuk ke pelayan peduli bila perlu"]},
         "answer_index": 0, "explanation": q("供應是恩典，不是交易。", "Provision is grace, not a deal.", "Cung ứng là ân điển, không giao dịch.", "Penyediaan adalah anugerah, bukan transaksi.")},
    ]
    pack["proto_content"] = {
        "hero_lead": q("第一求：日用的飲食——把今天的需要交給供應的天父，盡本分也不囤積焦慮。", "First ask: daily bread—bring today's needs to the providing Father; work faithfully without hoarding anxiety.", "Cầu một: đồ ăn đủ dùng—giao nhu cầu hôm nay cho Cha cung ứng; làm bổn phận không tích trữ lo âu.", "Permintaan pertama: roti sehari-hari—bawa kebutuhan hari ini kepada Bapa yang menyediakan; bekerja setia tanpa menimbun kecemasan."),
        "worship_bridge": q("⛪ 主日對應：代禱與感恩——為「我們」求，也記念缺乏的人。（依所屬教會程序）", "⛪ Sunday: intercession & thanksgiving—ask for 'our' needs and remember those in lack. (Follow your church's order.)", "⛪ Chúa Nhật: cầu thay & cảm tạ—cầu cho 'chúng tôi' và nhớ người thiếu. (Theo hội thánh.)", "⛪ Minggu: syafaat & syukur—mohon untuk 'kami' dan ingat yang berkekurangan. (Ikuti tata gereja.)"),
        "take_home": q("吃飯前做第 5 步＋一句感謝；代禱時記念一位缺乏或生病的人。", "Before meals do Step 5 + one thanks; in intercession remember someone in need or illness.", "Trước ăn làm bước 5 + một câu cảm ơn; khi cầu thay nhớ một người thiếu hoặc bệnh.", "Sebelum makan lakukan langkah 5 + satu syukur; dalam syafaat ingat seseorang yang berkekurangan atau sakit."),
        "micro_theater": q("🍞 第 5 步：一手口前（飲食）→ 劃半圓落到肚腹（賜給）。", "🍞 Step 5: hand at mouth (bread) → half-circle to belly (give).", "🍞 Bước 5: tay trước miệng (đồ ăn) → nửa vòng xuống bụng (ban).", "🍞 Langkah 5: tangan di mulut (makanan) → setengah lingkaran ke perut (beri)."),
        "one_action": q("這週每天吃飯前十秒手勢＋禱告；主日代禱記念一位缺乏者。", "Each meal this week: ten-second gesture + prayer; Sunday intercession for someone in need.", "Mỗi bữa tuần này: mười giây động tác + cầu; Chúa Nhật cầu thay cho người thiếu.", "Setiap makan minggu ini: gestur sepuluh detik + doa; syafaat Minggu bagi yang berkekurangan."),
        "prayer_std": q("天上的父，我們日用的飲食，今日賜給我們。謝謝你的供應；求你幫助我們盡本分、知足，並記念缺乏的人。阿們。", "Father in heaven, give us this day our daily bread. Thank You for provision; help us work faithfully, be content, and remember those in need. Amen.", "Cha trên trời, xin cho chúng tôi hôm nay đồ ăn đủ dùng. Cảm ơn sự cung ứng; giúp chúng tôi làm bổn phận, biết đủ, và nhớ người thiếu. A-men.", "Bapa di surga, berikanlah kami pada hari ini makanan kami yang cukup. Terima kasih atas penyediaan; tolong kami bekerja setia, puas, dan mengingat yang berkekurangan. Amin."),
        "prayer_short": q("天上的父，謝謝你今天的供應。阿們。", "Father in heaven, thank You for today's provision. Amen.", "Cha trên trời, cảm ơn sự cung ứng hôm nay. A-men.", "Bapa di surga, terima kasih atas penyediaan hari ini. Amin."),
        "manna_cards": {
            "intro": q("點選嗎哪四點：埋怨→每天收→剛剛好→不留到明天。", "Tap four manna points: complain → daily gather → just enough → none left for tomorrow.", "Chạm bốn điểm ma-na: phàn nàn → lấy mỗi ngày → vừa đủ → không để đến mai.", "Ketuk empat poin manna: mengeluh → kumpulkan harian → cukup → tidak disimpan sampai besok."),
            "items": [
                {"id": "complain", "front": q("缺乏易埋怨", "Lack → complain", "Thiếu → phàn nàn", "Kekurangan → mengeluh"), "back": q("神仍說：我要將糧食從天降給你們（出 16:4）。", "God still said: I will rain bread from heaven (Exod 16:4).", "Chúa vẫn phán: Ta sẽ mưa bánh từ trời (Xuất 16:4).", "Allah tetap berfirman: Aku akan menurunkan roti dari langit (Kel 16:4).")},
                {"id": "daily", "front": q("每天的分", "Daily portion", "Phần mỗi ngày", "Bagian harian"), "back": q("每天收每天的分（出 16:4）。", "Gather a day's portion each day (Exod 16:4).", "Mỗi ngày lấy phần ngày ấy (Xuất 16:4).", "Kumpulkan bagian sehari tiap hari (Kel 16:4).")},
                {"id": "enough", "front": q("剛剛好", "Just enough", "Vừa đủ", "Cukup saja"), "back": q("多收無餘，少收無缺（出 16:18）。", "He that gathered much had nothing over… (Exod 16:18).", "Kẻ thâu nhiều không dư, kẻ thâu ít không thiếu (Xuất 16:18).", "Yang mengumpulkan banyak tidak berlebih… (Kel 16:18).")},
                {"id": "nohoard", "front": q("不囤積", "No hoarding", "Không tích trữ", "Tanpa menimbun"), "back": q("留到明天就生蟲變臭（出 16:19–20）。", "Left till morning, it bred worms and stank (Exod 16:19–20).", "Để đến mai thì sinh trùng và hôi (Xuất 16:19–20).", "Disimpan sampai pagi berulat dan berbau (Kel 16:19–20).")},
            ],
        },
        "lesson_triad": {
            "intro": q("三件功課：盡力工作交託憂慮；分享給缺乏的人；知足。", "Three lessons: work hard and cast cares; share with those in need; be content.", "Ba bài học: làm việc hết sức và trao lo âu; chia sẻ với người thiếu; biết đủ.", "Tiga pelajaran: bekerja sungguh dan serahkan kuatir; berbagi dengan yang berkekurangan; puas."),
            "items": [
                {"id": "work", "front": q("盡力＋交託", "Work + entrust", "Làm hết sức + giao", "Bekerja + serahkan"), "back": q("將一切憂慮卸給神（彼前 5:7）。", "Casting all your care upon him (1 Pet 5:7).", "Hãy trao mọi điều lo âu cho Đức Chúa Trời (1 Phi 5:7).", "Serahkanlah segala kekuatiranmu kepada-Nya (1 Ptr 5:7).")},
                {"id": "share", "front": q("嗎哪精神＝分享", "Manna spirit = share", "Tinh thần ma-na = chia sẻ", "Semangat manna = berbagi"), "back": q("「我們的」飲食包括記念缺糧的人。", "'Our' bread includes remembering the hungry.", "'Chúng tôi' gồm nhớ người đói.", "'Kami' mencakup mengingat yang lapar.")},
                {"id": "content", "front": q("知足", "Contentment", "Biết đủ", "Puas"), "back": q("也不貧窮也不富足；需用的飲食（箴 30:8）。", "Neither poverty nor riches; food convenient for me (Prov 30:8).", "Không nghèo không giàu; đồ ăn cần dùng (Châm 30:8).", "Jangan miskin atau kaya; makanan yang kubutuhkan (Ams 30:8).")},
            ],
        },
        "prayer_card": {
            "storage_key": "b100_t2_l5_prayer",
            "title": q("🕊️ 今日供應小卡", "🕊️ Today's provision card", "🕊️ Thẻ cung ứng hôm nay", "🕊️ Kartu penyediaan hari ini"),
            "prompt": q("寫下今天需要智慧與平安的一件事：", "Write one matter needing wisdom and peace today:", "Viết một việc hôm nay cần khôn ngoan và bình an:", "Tulis satu perkara yang butuh hikmat dan damai hari ini:"),
            "placeholder": q("天上的父，謝謝你今天的供應；求你幫助我在＿＿有智慧與平安。", "Father in heaven, thank You for today's provision; help me with wisdom and peace in ___.", "Cha trên trời, cảm ơn cung ứng hôm nay; xin giúp con khôn ngoan và bình an trong ___.", "Bapa di surga, terima kasih atas penyediaan hari ini; tolong aku dengan hikmat dan damai dalam ___."),
            "save_hint": q("只存在本機，不會上傳。", "Saved only on this device.", "Chỉ lưu cục bộ.", "Hanya tersimpan lokal."),
            "care_note": q("禱告不是交易；匱乏中仍信靠神的同在。", "Prayer is not a deal; in lack we still trust God's presence.", "Cầu nguyện không phải giao dịch; trong thiếu thốn vẫn tin sự hiện diện của Chúa.", "Doa bukan transaksi; dalam kekurangan kita tetap percaya kehadiran Allah."),
        },
        "action48": {
            "storage_key": "b100_t2_l5_action48",
            "label": q("48 小時行動打卡", "48-hour check-in", "Đánh dấu 48 giờ", "Centang 48 jam"),
            "done": q("已完成：吃飯前做過第 5 步感謝", "Done: Step 5 thanks before a meal", "Đã xong: đã làm bước 5 cảm ơn trước bữa", "Selesai: sudah langkah 5 syukur sebelum makan"),
            "todo": q("尚未打卡——下一餐前做一次即可", "Not yet—do it once before the next meal", "Chưa—làm một lần trước bữa tới", "Belum—lakukan sekali sebelum makan berikutnya"),
        },
        "highlight_cards": [
            {"title": q("今日賜給", "This day", "Hôm nay ban", "Pada hari ini"), "body": q("不囤積焦慮；一天的難處一天當。", "No hoarded anxiety; sufficient unto the day.", "Không tích trữ lo âu; khó nhọc ngày nào đủ ngày ấy.", "Tanpa menimbun kuatir; kesusahan sehari cukuplah.")},
            {"title": q("信靠＋盡本分", "Trust + work", "Tin + làm", "Percaya + bekerja"), "body": q("做工也不憂慮；交託不逃避。", "Work without anxious worry; entrust without escaping.", "Làm việc không lo âu; giao không trốn.", "Bekerja tanpa kuatir; serahkan tanpa lari.")},
            {"title": q("恩典非交易", "Grace not deal", "Ân điển không giao dịch", "Anugerah bukan transaksi"), "body": q("不講成功神學；陪伴現實困境。", "No prosperity gospel; accompany real hardship.", "Không thần học thành công; đồng hành khó khăn thật.", "Tanpa teologi kemakmuran; dampingi kesulitan nyata.")},
        ],
        "gestures": [
            {"step": 1, "title": q("1. 飲食（口前）", "1. Bread (at mouth)", "1. Đồ ăn (trước miệng)", "1. Makanan (di mulut)"), "cue": q("一手放在口前", "One hand before the mouth", "Một tay trước miệng", "Satu tangan di depan mulut"), "desc": q("承認身體與日常需要。", "Admit bodily and daily needs.", "Nhận nhu cầu thân thể và hằng ngày.", "Akui kebutuhan tubuh dan harian.")},
            {"step": 2, "title": q("2. 賜給（到腹）", "2. Give (to belly)", "2. Ban (xuống bụng)", "2. Beri (ke perut)"), "cue": q("該手劃半圓落到肚腹", "That hand arcs down to the belly", "Tay ấy vẽ nửa vòng xuống bụng", "Tangan itu membuat busur ke perut"), "desc": q("供應從神來到生命裡。", "Provision comes from God into life.", "Cung ứng từ Chúa vào sự sống.", "Penyediaan datang dari Allah ke dalam hidup.")},
        ],
        "child": {
            "parent_tip": q("👨‍👩‍👧 用「每天的麵包／飯」比喻嗎哪；吃飯前一起做手勢說謝謝。不講發財保證。", "👨‍👩‍👧 Use daily bread/rice for manna; before meals gesture and say thanks. No get-rich promises.", "👨‍👩‍👧 Dùng cơm/bánh hằng ngày cho ma-na; trước ăn làm động tác cảm ơn. Không hứa giàu.", "👨‍👩‍👧 Pakai roti/nasi harian untuk manna; sebelum makan gestur dan ucapkan terima kasih. Tanpa janji kaya."),
            "goals": {
                "story": q("🎯 知道每天的飯是天父的禮物。", "🎯 Know daily food is Father's gift.", "🎯 Biết đồ ăn hằng ngày là quà của Cha.", "🎯 Tahu makanan harian adalah hadiah Bapa."),
                "climb": q("🎯 分辨：信靠不是叫人不做功課／家務。", "🎯 Tell trust is not skipping chores/homework.", "🎯 Phân biệt: tin cậy không phải trốn việc nhà/bài tập.", "🎯 Bedakan: percaya bukan menghindari pekerjaan rumah."),
                "match": q("🎯 配對：每天收／剛剛好／分享／知足。", "🎯 Match: daily gather / just enough / share / content.", "🎯 Ghép: lấy mỗi ngày / vừa đủ / chia sẻ / biết đủ.", "🎯 Cocokkan: kumpulkan harian / cukup / berbagi / puas."),
            },
            "story_frames": [
                q("1. 曠野裡，天父每天早上給以色列人剛剛好的嗎哪。", "1. In the wilderness, Father gave Israel just-enough manna each morning.", "1. Trong đồng vắng, Cha ban ma-na vừa đủ mỗi sáng.", "1. Di padang gurun, Bapa memberi manna yang cukup tiap pagi."),
                q("2. 留到明天的會壞掉——提醒我們不要囤積害怕。", "2. What was kept till tomorrow spoiled—don't hoard fear.", "2. Để đến mai thì hỏng—đừng tích trữ sợ hãi.", "2. Yang disimpan sampai besok rusak—jangan menimbun rasa takut."),
                q("3. 我們吃飯前也可以說：謝謝天父今天的供應。", "3. Before meals we can say: thank You, Father, for today's provision.", "3. Trước ăn cũng có thể nói: cảm ơn Cha về cung ứng hôm nay.", "3. Sebelum makan kita bisa bilang: terima kasih Bapa atas penyediaan hari ini."),
                q("4. 「我們的」飯，也提醒我們記得肚子餓的朋友。", "4. 'Our' bread also reminds us of hungry friends.", "4. 'Chúng tôi' cũng nhắc nhớ bạn đang đói.", "4. 'Kami' juga mengingatkan teman yang lapar."),
            ],
            "activities": [
                q("🍞 第 5 步手勢＋齊聲：今日賜給我們！", "🍞 Step 5 + together: Give us this day!", "🍞 Bước 5 + đồng thanh: Xin cho hôm nay!", "🍞 Langkah 5 + bersama: Berikanlah pada hari ini!"),
                q("🙏 吃飯前十秒感謝遊戲。", "🙏 Ten-second thank-you game before meals.", "🙏 Trò cảm ơn mười giây trước bữa.", "🙏 Permainan syukur sepuluh detik sebelum makan."),
                q("🤝 想一位需要幫助的人，為他禱告一句。", "🤝 Think of someone in need; pray one line for them.", "🤝 Nghĩ một người cần giúp; cầu một câu cho họ.", "🤝 Pikirkan seseorang yang membutuhkan; doakan satu kalimat."),
            ],
            "climb_qs": [
                {"q": q("1. 求日用飲食是把神當提款機嗎？", "1. Is asking daily bread treating God like an ATM?", "1. Cầu đồ ăn là coi Chúa như máy rút tiền sao?", "1. Apakah meminta roti sehari-hari memperlakukan Allah seperti ATM?"), "ans": False},
                {"q": q("2. 天父知道我們今天需要什麼嗎？", "2. Does Father know what we need today?", "2. Cha có biết hôm nay chúng ta cần gì không?", "2. Apakah Bapa tahu apa yang kita butuhkan hari ini?"), "ans": True},
                {"q": q("3. 信靠神就可以完全不做該做的事嗎？", "3. Does trusting God mean skipping what we should do?", "3. Tin Chúa thì được bỏ hết việc phải làm sao?", "3. Apakah percaya kepada Allah berarti meninggalkan tugas yang harus dikerjakan?"), "ans": False},
                {"q": q("4. 「我們的」飲食也包括記念別人嗎？", "4. Does 'our' bread include remembering others?", "4. 'Chúng tôi' có gồm nhớ người khác không?", "4. Apakah 'kami' mencakup mengingat orang lain?"), "ans": True},
            ],
            "match_pairs": [
                {"id": "a", "left": q("每天收", "Daily gather", "Lấy mỗi ngày", "Kumpulkan harian"), "right": q("不囤積焦慮", "No hoarded anxiety", "Không tích trữ lo âu", "Tanpa menimbun kuatir")},
                {"id": "b", "left": q("剛剛好", "Just enough", "Vừa đủ", "Cukup saja"), "right": q("天父知道需要", "Father knows needs", "Cha biết nhu cầu", "Bapa tahu kebutuhan")},
                {"id": "c", "left": q("分享", "Share", "Chia sẻ", "Berbagi"), "right": q("記念缺乏的人", "Remember those in lack", "Nhớ người thiếu", "Ingat yang berkekurangan")},
                {"id": "d", "left": q("知足", "Content", "Biết đủ", "Puas"), "right": q("也不貧也不富足", "Neither poor nor rich", "Không nghèo không giàu", "Tidak miskin tidak kaya")},
            ],
            "action": q("下一餐前做第 5 步，說謝謝天父。", "Before the next meal, do Step 5 and thank Father.", "Trước bữa tới làm bước 5 và cảm ơn Cha.", "Sebelum makan berikutnya, lakukan langkah 5 dan ucapkan terima kasih kepada Bapa."),
            "reassurance": q("💛 供應是禮物；慢一點、少一點也仍然被愛。", "💛 Provision is a gift; slower or less still means you are loved.", "💛 Cung ứng là món quà; chậm hơn, ít hơn vẫn được yêu.", "💛 Penyediaan adalah hadiah; lebih lambat atau lebih sedikit tetap dikasihi."),
        },
        "advance": {
            "context": q("太 6:25–34 連於登山寶訓的焦慮教導；出 16 嗎哪試驗信靠。腓 2:27、提後 4:20 提醒同工也會生病——禱告非保證。", "Matt 6:25–34 sits in the Sermon on anxiety; Exod 16 tests trust. Phil 2:27 and 2 Tim 4:20 show coworkers can be sick—prayer is not a guarantee.", "Mat 6:25–34 nằm trong dạy về lo âu; Xuất 16 thử lòng tin. Phil 2:27 và 2 Ti 4:20 cho thấy đồng công cũng bệnh—cầu nguyện không bảo đảm.", "Mat 6:25–34 berada dalam pengajaran tentang kekuatiran; Kel 16 menguji percaya. Flp 2:27 dan 2 Tim 4:20 menunjukkan rekan sekerja bisa sakit—doa bukan jaminan."),
            "ext_guard": q("外部詞條僅背景；拒絕成功神學口號。", "External links background only; refuse prosperity slogans.", "Liên kết ngoài chỉ nền; từ chối khẩu hiệu thần học thành công.", "Tautan luar hanya latar; tolak slogan teologi kemakmuran."),
            "word_study": [
                {"term": q("ἄρτος／餅・飲食", "ἄρτος / bread", "ἄρτος / bánh", "ἄρτος / roti"), "gloss": q("餅；可引申日常所需", "bread; can extend to daily needs", "bánh; có thể chỉ nhu cầu hằng ngày", "roti; dapat meluas ke kebutuhan harian"), "note": q("日用＝今天的份，不是囤積恐懼。", "Daily = today's portion, not hoarded fear.", "Hằng ngày = phần hôm nay, không sợ tích trữ.", "Sehari-hari = bagian hari ini, bukan ketakutan menimbun."), "links": [{"href": "https://www.blueletterbible.org/lexicon/g740/kjv/tr/0-1/", "title": q("BLB｜G740", "BLB | G740", "BLB | G740", "BLB | G740")}]},
            ],
            "tensions": [
                {"title": q("信靠 vs 盡本分", "Trust vs work", "Tin cậy vs bổn phận", "Percaya vs bekerja"), "body": q("交託不逃避；做工不焦慮。", "Entrust without escaping; work without anxiety.", "Giao không trốn; làm không lo âu.", "Serahkan tanpa lari; bekerja tanpa kuatir.")},
                {"title": q("祈求 vs 等候", "Ask vs wait", "Cầu xin vs chờ đợi", "Memohon vs menunggu"), "body": q("神眷顧，但不保證立刻富足無病。", "God cares, but does not guarantee instant wealth or health.", "Chúa chăm sóc, nhưng không bảo đảm giàu khỏe ngay.", "Allah peduli, tetapi tidak menjamin kaya sehat seketika.")},
            ],
            "reflect": [
                q("你今天最想把哪一件需要交託天父？", "Which need will you entrust to the Father today?", "Hôm nay bạn muốn giao việc nào cho Cha?", "Kebutuhan mana yang akan kamu serahkan kepada Bapa hari ini?"),
                q("「我們的」飲食邀請你記念誰？", "Whom does 'our' bread invite you to remember?", "'Chúng tôi' mời bạn nhớ ai?", "'Kami' mengundangmu mengingat siapa?"),
            ],
        },
        "appendix": {
            "schedule": [
                q("① 第 5 步手勢 6 分", "1) Step 5 · 6 min", "1) Bước 5 · 6 phút", "1) Langkah 5 · 6 mnt"),
                q("② 嗎哪卡＋三功課 12 分", "2) Manna cards + triad · 12 min", "2) Thẻ ma-na + ba bài · 12 phút", "2) Kartu manna + triad · 12 mnt"),
                q("③ 共讀 8–10 分", "3) Shared reading · 8–10 min", "3) Đọc chung · 8–10 phút", "3) Baca bersama · 8–10 mnt"),
                q("④ 主日代禱對照 5 分", "4) Sunday intercession map · 5 min", "4) Đối chiếu cầu thay · 5 phút", "4) Peta syafaat · 5 mnt"),
                q("⑤ 供應小卡＋行動 8 分", "5) Provision card + action · 8 min", "5) Thẻ cung ứng + hành động · 8 phút", "5) Kartu penyediaan + aksi · 8 mnt"),
            ],
            "worship_notes": q("本課對應代禱／感恩。先謝再求；「我們」包括缺乏者。依所屬教會程序。", "Maps to intercession/thanksgiving. Thanks then ask; 'our' includes those in lack. Follow your church.", "Ứng cầu thay/cảm tạ. Tạ ơn rồi cầu; 'chúng tôi' gồm người thiếu. Theo hội thánh.", "Sejajar syafaat/syukur. Syukur lalu mohon; 'kami' mencakup yang berkekurangan. Ikuti gereja."),
            "props": [q("嗎哪四點卡", "Four manna cards", "Bốn thẻ ma-na", "Empat kartu manna"), q("麵包／飯象徵物（可選）", "Bread/rice symbol (optional)", "Biểu tượng bánh/cơm (tuỳ chọn)", "Simbol roti/nasi (opsional)")],
            "sticking_points": [
                {"q": q("卡點 A：失業／病痛學員在場。", "Point A: unemployed/ill learner present.", "Điểm A: học viên thất nghiệp/bệnh.", "Kendala A: peserta pengangguran/sakit."), "a": q("先傾聽與實際關懷；不說「信心太小」。", "Listen and care practically; never say 'little faith'.", "Lắng nghe và quan tâm thực tế; đừng nói 'đức tin nhỏ'.", "Dengarkan dan peduli secara praktis; jangan bilang 'iman kecil'.")},
                {"q": q("卡點 B：有人把供應講成發財保證。", "Point B: someone sells provision as get-rich guarantee.", "Điểm B: ai đó biến cung ứng thành bảo đảm giàu.", "Kendala B: seseorang menjual penyediaan sebagai jaminan kaya."), "a": q("溫柔糾正：恩典不是交易；引用太 6:32–34。", "Gently correct: grace is not a deal; cite Matt 6:32–34.", "Sửa nhẹ: ân điển không giao dịch; dẫn Mat 6:32–34.", "Koreksi lembut: anugerah bukan transaksi; kutip Mat 6:32–34.")},
            ],
            "excuses": [
                {"q": q("1. 神會供應，所以我可以躺平。", "1. God provides, so I can do nothing.", "1. Chúa cung ứng nên tôi có thể nằm im.", "1. Allah menyediakan jadi aku boleh diam saja."), "a": q("今日賜給，同時盡本分做工。", "Daily bread comes with faithful work.", "Ban hôm nay, đồng thời làm bổn phận.", "Roti harian bersama pekerjaan yang setia.")},
                {"q": q("2. 我必須囤很多才安心。", "2. I must hoard a lot to feel safe.", "2. Tôi phải tích rất nhiều mới yên.", "2. Aku harus menimbun banyak baru tenang."), "a": q("嗎哪提醒：剛剛好＋交託明天。", "Manna: just enough + entrust tomorrow.", "Ma-na: vừa đủ + giao ngày mai.", "Manna: cukup saja + serahkan hari besok.")},
            ],
            "do_not_use_redbox": q("🛡️ 刻意不採用：① 成功神學；② 「信心小所以受苦」；③ 比較奉獻／分享金額；④ 保證立刻痊癒發財。", "🛡️ Do Not Use: (1) prosperity gospel; (2) blaming suffering on little faith; (3) comparing offering/share amounts; (4) promising instant healing/riches.", "🛡️ Không dùng: (1) thần học thành công; (2) kết tội khổ vì đức tin nhỏ; (3) so tiền dâng/chia sẻ; (4) hứa lành/giàu ngay.", "🛡️ Jangan: (1) teologi kemakmuran; (2) menyalahkan penderitaan pada iman kecil; (3) banding jumlah persembahan/berbagi; (4) janji sembuh/kaya seketika."),
            **safety_appendix_common(),
            "child_lead": q("兒童：嗎哪故事→手勢→吃飯感謝；不講發財。", "Kids: manna story → gesture → meal thanks; no get-rich talk.", "Thiếu nhi: chuyện ma-na → động tác → cảm ơn bữa ăn; không nói giàu.", "Anak: cerita manna → gestur → syukur makan; tanpa bicara kaya."),
        },
    }
    write_pack(UNIT_ID, pack)


if __name__ == "__main__":
    main()
