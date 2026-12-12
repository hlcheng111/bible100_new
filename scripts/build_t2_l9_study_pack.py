# -*- coding: utf-8 -*-
"""Build T4-T2-L9 study pack (doxology + amen). Run: python scripts/build_t2_l9_study_pack.py"""
from __future__ import annotations

from _t2_three_wills_common import (
    base_pack_shell,
    load_canon_verses,
    q,
    safety_appendix_common,
    scripture_from_key,
    write_pack,
)

UNIT_ID = "T4-T2-L9"
HERO = "assets/t2/T4-T2-L9_hero_notext.webp"
CHILD = "assets/t2/kids/T4-T2-L9_child_story.webp"
KEYS = ("40:6:13", "13:29:11", "19:90:2", "47:1:20")


def main() -> None:
    verses = load_canon_verses()
    for k in KEYS:
        if k not in verses:
            raise KeyError(k)
    pack = base_pack_shell(
        unit_id=UNIT_ID,
        title=q("國度、權柄、榮耀全是你的，阿們", "Thine Is the Kingdom… Amen", "Vì nước, quyền, vinh hiển đều thuộc về Cha. A-men", "Karena Engkaulah Kerajaan… Amin"),
        hero=HERO,
        child=CHILD,
        gallery=["../../images/t4/t2/v3/v3_s026_steps_9_10.jpg"],
        scripture_primary=scripture_from_key(verses, "40:6:13"),
        memory_keys=list(KEYS),
        can_do=q(
            "能用第 9–10 步以讚美收尾並真心說阿們；承認神有權說「不」或「等」。",
            "End prayer with praise using Steps 9–10 and say Amen in truth; admit God may say no or wait.",
            "Kết thúc cầu bằng ngợi khen bước 9–10 và nói A-men thật lòng; nhận Chúa có quyền nói không hoặc đợi.",
            "Mengakhiri doa dengan pujian langkah 9–10 dan mengucap Amin sungguh; mengakui Allah berhak berkata tidak atau tunggu.",
        ),
        hymn_refs=[
            q("《三一頌》", "Doxology", "Bài Tam Vị", "Doksologi"),
            q("《榮耀歸神》", "To God Be the Glory", "Vinh quang thuộc Đức Chúa Trời", "Kemuliaan bagi Allah"),
            q("《奇異恩典》", "Amazing Grace", "Ân Điển Lạ Lùng", "Anugerah yang Mengagumkan"),
        ],
        rag_boundary=q(
            "讚美不是表演；哀哭也可說阿們；古卷問題一句話說清，不安撫成「聖經有錯」。",
            "Praise is not performance; mourners may say Amen; explain manuscripts in one sentence—do not leave people thinking the Bible is broken.",
            "Ngợi khen không phải trình diễn; người khóc vẫn nói A-men; nói cổ bản một câu—đừng để tưởng Kinh Thánh sai.",
            "Pujian bukan pertunjukan; yang berdukacita boleh Amin; jelaskan naskah dalam satu kalimat—jangan biarkan orang pikir Alkitab rusak.",
        ),
    )
    pack["slides"] = [
        {"slide_no": 1, "layout": "hero", "title": q("因為——所以敢求", "For—therefore we dare ask", "Vì—nên dám cầu", "Karena—maka kami berani mohon"),
         "bullets": {"zh-Hant": ["國度權柄榮耀是你的", "以讚美收尾"], "en": ["Kingdom, power, glory are Yours", "End in praise"], "vi": ["Nước, quyền, vinh hiển thuộc Cha", "Kết bằng ngợi khen"], "id": ["Kerajaan, kuasa, kemuliaan milik-Mu", "Akhiri dengan pujian"]},
         "speaker_note": q("第 9–10 步。", "Steps 9–10.", "Bước 9–10.", "Langkah 9–10.")},
        {"slide_no": 2, "layout": "content", "title": q("第 9–10 步手勢", "Steps 9–10 gestures", "Động tác bước 9–10", "Gestur langkah 9–10"),
         "bullets": {"zh-Hant": ["王冠・握拳・向上・你的・永遠", "合十＝阿們"], "en": ["Crown · fists · up · Thine · forever", "Hands together = Amen"], "vi": ["Vương miện · nắm · lên · của Ngài · đời đời", "Chắp tay = A-men"], "id": ["Mahkota · kepalan · ke atas · milik-Mu · selamanya", "Tangan terkatup = Amin"]},
         "speaker_note": q("第四位置＋中間。", "Position four + center.", "Vị trí bốn + giữa.", "Posisi empat + tengah.")},
        {"slide_no": 3, "layout": "content", "title": q("主日頌讚與阿們", "Sunday doxology & Amen", "Ngợi khen Chúa Nhật & A-men", "Doksologi Minggu & Amin"),
         "bullets": {"zh-Hant": ["三一頌", "用心說阿們"], "en": ["Doxology", "Say Amen with the heart"], "vi": ["Bài Tam Vị", "Nói A-men bằng lòng"], "id": ["Doksologi", "Ucapkan Amin dengan hati"]},
         "speaker_note": q("依教會程序。", "Follow church order.", "Theo hội thánh.", "Ikuti tata gereja.")},
        {"slide_no": 4, "layout": "content", "title": q("四個是你的", "Four 'Thine'", "Bốn 'thuộc về Ngài'", "Empat 'milik-Mu'"),
         "bullets": {"zh-Hant": ["國度・權柄", "榮耀・直到永遠"], "en": ["Kingdom · power", "Glory · forever"], "vi": ["Nước · quyền", "Vinh hiển · đời đời"], "id": ["Kerajaan · kuasa", "Kemuliaan · selamanya"]},
         "speaker_note": q("代上 29:11；詩 90:2。", "1 Chr 29:11; Ps 90:2.", "1 Sử 29:11; Thi 90:2.", "1 Taw 29:11; Mzm 90:2.")},
        {"slide_no": 5, "layout": "content", "title": q("阿們＝我願意", "Amen = I agree", "A-men = tôi đồng ý", "Amin = aku setuju"),
         "bullets": {"zh-Hant": ["全人放進禱告", "神可說不或等"], "en": ["Put your whole self in the prayer", "God may say no or wait"], "vi": ["Đặt cả con người vào lời cầu", "Chúa có thể nói không hoặc đợi"], "id": ["Masukkan seluruh diri ke dalam doa", "Allah boleh berkata tidak atau tunggu"]},
         "speaker_note": q("林後 1:20；太 26:39。", "2 Cor 1:20; Matt 26:39.", "2 Cô 1:20; Mat 26:39.", "2 Kor 1:20; Mat 26:39.")},
    ]
    pack["flashcards"] = [
        {"id": "t2l9-fc-1", "verse_key": "40:6:13", "front": q("頌讚怎麼說？", "How does the doxology run?", "Lời ngợi khen thế nào?", "Bagaimana doksologi berbunyi?"), "back": q("因為國度、權柄、榮耀，全是你的，直到永遠。阿們！", "For thine is the kingdom, and the power, and the glory, for ever. Amen.", "Vì nước, quyền, vinh hiển đều thuộc về Cha đời đời. A-men.", "Karena Engkaulah Sang Pemilik Kerajaan, dan kuasa, dan kemuliaan sampai selama-lamanya. Amin.")},
        {"id": "t2l9-fc-2", "verse_key": "13:29:11", "front": q("大衛怎樣讚美？", "How did David praise?", "Đa-vít ngợi khen thế nào?", "Bagaimana Daud memuji?"), "back": q("尊大、能力、榮耀、強勝、威嚴都是你的；國度也是你的。", "Thine is the greatness, and the power, and the glory… thine is the kingdom.", "Sự cao cả, quyền năng, vinh quang… nước thuộc về Ngài.", "Kebesaran, kekuatan, kemuliaan… kerajaan adalah milik-Mu.")},
        {"id": "t2l9-fc-3", "verse_key": "19:90:2", "front": q("神到永遠怎樣？", "From everlasting God is…?", "Từ đời đời Chúa là…?", "Dari selama-lamanya Allah…?"), "back": q("從亙古到永遠，你是神。", "From everlasting to everlasting, thou art God.", "Từ trước vô cùng cho đến đời đời Chúa là Đức Chúa Trời.", "Dari selama-lamanya sampai selama-lamanya, Engkau adalah Allah.")},
        {"id": "t2l9-fc-4", "verse_key": "47:1:20", "front": q("阿們與應許？", "Amen and the promises?", "A-men và lời hứa?", "Amin dan janji?"), "back": q("神的應許在基督都是是的；藉著他也是阿們。", "All the promises of God in him are yea, and in him Amen.", "Các lời hứa đều là phải trong Ngài; bởi Ngài chúng tôi nói A-men.", "Semua janji Allah adalah ya di dalam Kristus; melalui Dia kami mengucapkan Amin.")},
    ]
    pack["quiz"] = [
        {"id": "t2l9-q1", "verse_key": "40:6:13",
         "question": q("「因為」提醒我們？", "The word 'for' reminds us?", "Chữ 'vì' nhắc?", "Kata 'karena' mengingatkan?"),
         "options": {"zh-Hant": ["我們敢求，是因國度權柄榮耀是神的", "禱告是為了改變神的心意", "沒有古卷就不能禱告這句", "讚美必須笑著才算有信心"], "en": ["We dare ask because kingdom, power, and glory are God's", "Prayer exists to change God's mind", "Without early manuscripts we cannot pray this line", "Praise must be smiling to prove faith"], "vi": ["Ta dám cầu vì nước, quyền, vinh hiển thuộc Chúa", "Cầu để đổi ý Chúa", "Không cổ bản thì không cầu câu này", "Ngợi khen phải cười mới có đức tin"], "id": ["Kami berani mohon karena kerajaan, kuasa, kemuliaan milik Allah", "Doa ada untuk mengubah pikiran Allah", "Tanpa naskah awal tidak boleh doakan kalimat ini", "Pujian harus tersenyum untuk membuktikan iman"]},
         "answer_index": 0, "explanation": q("頌讚是祈求的根據。", "Praise grounds our asking.", "Ngợi khen là nền của sự cầu.", "Pujian adalah dasar permohonan.")},
        {"id": "t2l9-q2", "verse_key": "47:1:20",
         "question": q("說阿們主要是？", "Saying Amen mainly is?", "Nói A-men chủ yếu là?", "Mengucap Amin terutama adalah?"),
         "options": {"zh-Hant": ["把全人放進剛才的禱告", "只是禮貌性的句號", "強迫哀傷的人立刻快樂", "證明自己比別人屬靈"], "en": ["Put your whole self into the prayer just said", "Only a polite period", "Force mourners to be instantly happy", "Prove you are more spiritual"], "vi": ["Đặt cả con người vào lời cầu vừa nói", "Chỉ dấu chấm lịch sự", "Ép người buồn vui ngay", "Chứng tỏ mình thuộc linh hơn"], "id": ["Memasukkan seluruh diri ke doa yang baru diucapkan", "Hanya titik sopan", "Memaksa yang berduka segera gembira", "Membuktikan diri lebih rohani"]},
         "answer_index": 0, "explanation": q("阿們＝誠心所願。", "Amen = so be it, I agree.", "A-men = thật vậy, tôi đồng ý.", "Amin = jadilah demikian, aku setuju.")},
        {"id": "t2l9-q3", "verse_key": "13:29:11",
         "question": q("古卷沒有這句頌讚時？", "When some manuscripts lack the doxology?", "Khi một số cổ bản không có lời ngợi khen?", "Jika sebagian naskah tidak punya doksologi?"),
         "options": {"zh-Hant": ["承認事實，內容仍與全本聖經一致，可安心使用", "證明聖經不可信", "必須刪掉主禱文", "只有學者才能禱告"], "en": ["Admit the fact; the content matches all Scripture, so we may use it in peace", "Prove the Bible untrustworthy", "Must delete the Lord's Prayer", "Only scholars may pray"], "vi": ["Nhận sự thật; nội dung khớp cả Kinh Thánh, dùng yên lòng", "Chứng Kinh Thánh không tin được", "Phải xóa Kinh Lạy Cha", "Chỉ học giả mới cầu"], "id": ["Akui faktanya; isinya selaras seluruh Alkitab, jadi boleh dipakai dengan damai", "Membuktikan Alkitab tidak dapat dipercaya", "Harus menghapus Doa Bapa Kami", "Hanya ahli yang boleh berdoa"]},
         "answer_index": 0, "explanation": q("一句話說清即可。", "One clear sentence is enough.", "Một câu nói rõ là đủ.", "Satu kalimat yang jelas sudah cukup.")},
        {"id": "t2l9-q4", "verse_key": "19:90:2",
         "question": q("神說「不」的時候？", "When God says no?", "Khi Chúa nói không?", "Ketika Allah berkata tidak?"),
         "options": {"zh-Hant": ["祂仍然是好父親；禱告是進入祂的旨意", "表示禱告失敗必須重來", "表示你被棄絕", "表示權柄不在神"], "en": ["He is still a good Father; prayer enters His will", "Prayer failed and must restart", "You are rejected", "Power is not God's"], "vi": ["Ngài vẫn là Cha tốt; cầu là vào ý Ngài", "Cầu thất bại phải làm lại", "Bạn bị từ bỏ", "Quyền không thuộc Chúa"], "id": ["Ia tetap Bapa yang baik; doa masuk ke kehendak-Nya", "Doa gagal harus diulang", "Kamu ditolak", "Kuasa bukan milik Allah"]},
         "answer_index": 0, "explanation": q("客西馬尼：不要照我的意思。", "Gethsemane: not my will.", "Ghết-sê-ma-nê: không theo ý con.", "Getsemani: bukan kehendakku.")},
    ]
    pack["proto_content"] = {
        "hero_lead": q("頌讚＋阿們：因為國度權柄榮耀是你的，所以我們敢求，並把全人說「是的」。", "Doxology + Amen: because kingdom, power, and glory are Yours, we dare ask and say yes with our whole self.", "Ngợi khen + A-men: vì nước, quyền, vinh hiển thuộc Cha, ta dám cầu và nói phải bằng cả con người.", "Doksologi + Amin: karena kerajaan, kuasa, kemuliaan milik-Mu, kami berani mohon dan berkata ya dengan seluruh diri."),
        "worship_bridge": q("⛪ 主日對應：三一頌、祝福與會眾阿們。（依所屬教會程序）", "⛪ Sunday: doxology, benediction, congregational Amen. (Follow your church.)", "⛪ Chúa Nhật: bài Tam Vị, chúc phước, A-men hội chúng. (Theo hội thánh.)", "⛪ Minggu: doksologi, berkat, Amin jemaat. (Ikuti gereja.)"),
        "take_home": q("每天禱告結束做第 9–10 步，加一句今天要感謝的事；主日用心說阿們。", "End daily prayer with Steps 9–10 plus one thanks; say Amen with the heart on Sunday.", "Mỗi ngày kết cầu bằng bước 9–10 thêm một lời tạ ơn; Chúa Nhật nói A-men bằng lòng.", "Akhiri doa harian dengan langkah 9–10 plus satu syukur; ucapkan Amin dengan hati pada Minggu."),
        "micro_theater": q("✋ 第 9 步：王冠→握拳→向上→你的→永遠；第 10 步：合十阿們。", "✋ Step 9: crown → fists → up → Thine → forever; Step 10: hands together Amen.", "✋ Bước 9: vương miện → nắm → lên → của Ngài → đời đời; Bước 10: chắp tay A-men.", "✋ Langkah 9: mahkota → kepalan → ke atas → milik-Mu → selamanya; Langkah 10: tangan terkatup Amin."),
        "one_action": q("這週每天禱告收尾做第 9–10 步；主日每次阿們知道自己在同意什麼。", "This week end prayer with Steps 9–10 daily; on Sunday know what you Amen.", "Tuần này mỗi ngày kết cầu bước 9–10; Chúa Nhật biết mình A-men điều gì.", "Minggu ini akhiri doa dengan langkah 9–10 setiap hari; pada Minggu tahu apa yang kamu Amin-kan."),
        "prayer_std": q("天上的父，因為國度、權柄、榮耀全是你的，直到永遠。我們把所求的交託給你；求你教我們真心說阿們。阿們。", "Father in heaven, for thine is the kingdom, and the power, and the glory, for ever. We entrust our asking to You; teach us to say Amen in truth. Amen.", "Cha trên trời, vì nước, quyền, vinh hiển đều thuộc về Cha đời đời. Chúng tôi giao lời cầu; xin dạy chúng tôi nói A-men thật. A-men.", "Bapa di surga, karena Engkaulah kerajaan, kuasa, dan kemuliaan sampai selama-lamanya. Kami menyerahkan permohonan; ajar kami mengucap Amin dengan sungguh. Amin."),
        "prayer_short": q("國度、權柄、榮耀全是你的，直到永遠。阿們！", "Thine is the kingdom, and the power, and the glory, for ever. Amen!", "Nước, quyền, vinh hiển đều thuộc về Cha đời đời. A-men!", "Engkaulah kerajaan, kuasa, dan kemuliaan sampai selama-lamanya. Amin!"),
        "thine_cards": {
            "intro": q("點選四個「是你的」：國度／權柄／榮耀／直到永遠。", "Tap four 'Thine': kingdom / power / glory / forever.", "Chạm bốn 'thuộc về Ngài': nước / quyền / vinh hiển / đời đời.", "Ketuk empat 'milik-Mu': kerajaan / kuasa / kemuliaan / selamanya."),
            "items": [
                {"id": "kingdom", "front": q("國度是你的", "Thine is the kingdom", "Nước thuộc về Ngài", "Kerajaan milik-Mu"), "back": q("你的國是永遠的國（詩 145:13）；回扣 L3。", "Thy kingdom is an everlasting kingdom (Ps 145:13); echoes L3.", "Nước Ngài còn đến đời đời (Thi 145:13); gợi L3.", "Kerajaan-Mu kerajaan kekal (Mzm 145:13); menggemakan L3.")},
                {"id": "power", "front": q("權柄是你的", "Thine is the power", "Quyền thuộc về Ngài", "Kuasa milik-Mu"), "back": q("天上地下所有的權柄都賜給我了（太 28:18）。", "All power is given unto me in heaven and in earth (Matt 28:18).", "Hết mọi quyền trên trời dưới đất đã giao cho ta (Mat 28:18).", "Kepada-Ku telah diberikan segala kuasa di sorga dan di bumi (Mat 28:18).")},
                {"id": "glory", "front": q("榮耀是你的", "Thine is the glory", "Vinh hiển thuộc về Ngài", "Kemuliaan milik-Mu"), "back": q("無論做甚麼，都要為榮耀神而行（林前 10:31）。", "Do all to the glory of God (1 Cor 10:31).", "Mọi sự hãy vì sự vinh hiển Đức Chúa Trời (1 Cô 10:31).", "Lakukan semuanya untuk kemuliaan Allah (1 Kor 10:31).")},
                {"id": "forever", "front": q("直到永遠", "Forever", "Đến đời đời", "Selama-lamanya"), "back": q("從亙古到永遠，你是神（詩 90:2）。", "From everlasting to everlasting, thou art God (Ps 90:2).", "Từ trước vô cùng đến đời đời Chúa là Đức Chúa Trời (Thi 90:2).", "Dari selama-lamanya sampai selama-lamanya, Engkau adalah Allah (Mzm 90:2).")},
            ],
        },
        "amen_cards": {
            "intro": q("點選：阿們＝誠心所願；讚美不是表演。", "Tap: Amen = so be it; praise is not performance.", "Chạm: A-men = thật vậy; ngợi khen không phải trình diễn.", "Ketuk: Amin = jadilah demikian; pujian bukan pertunjukan."),
            "items": [
                {"id": "yes", "front": q("阿們", "Amen", "A-men", "Amin"), "back": q("把自己全人放進剛才的禱告。", "Put your whole self into the prayer just said.", "Đặt cả con người vào lời cầu vừa nói.", "Masukkan seluruh diri ke doa yang baru diucapkan.")},
                {"id": "no", "front": q("神可說不", "God may say no", "Chúa có thể nói không", "Allah boleh berkata tidak"), "back": q("不要照我的意思，只要照你的意思（太 26:39）。", "Not as I will, but as thou wilt (Matt 26:39).", "Xin đừng theo ý con, mà theo ý Cha (Mat 26:39).", "Bukan seperti yang kukehendaki, melainkan seperti yang Engkau kehendaki (Mat 26:39).")},
                {"id": "thanks", "front": q("先感恩", "Thanks first", "Tạ ơn trước", "Syukur dulu"), "back": q("還沒看見答案，就先在信靠中感謝。", "Give thanks in trust before the answer is seen.", "Chưa thấy đáp, đã tạ ơn trong tin cậy.", "Bersyukur dalam percaya sebelum jawaban terlihat.")},
            ],
        },
        "prayer_card": {
            "storage_key": "b100_t2_l9_prayer",
            "title": q("👑 頌讚小卡", "👑 Praise card", "👑 Thẻ ngợi khen", "👑 Kartu pujian"),
            "prompt": q("今天要感謝神的一件事：", "One thing to thank God for today:", "Một điều tạ ơn Chúa hôm nay:", "Satu hal untuk bersyukur kepada Allah hari ini:"),
            "placeholder": q("國度、權柄、榮耀全是你的。今天我要謝謝你……", "Thine is the kingdom, power, and glory. Today I thank You for…", "Nước, quyền, vinh hiển thuộc Cha. Hôm nay con tạ ơn vì…", "Engkaulah kerajaan, kuasa, kemuliaan. Hari ini aku bersyukur karena…"),
            "save_hint": q("只存在本機，不會上傳。", "Saved only on this device.", "Chỉ lưu cục bộ.", "Hanya tersimpan lokal."),
            "care_note": q("讚美不是硬撐表演；哀哭的人也可以說阿們。", "Praise is not forced performance; mourners may say Amen.", "Ngợi khen không phải trình diễn gượng; người khóc vẫn nói A-men.", "Pujian bukan pertunjukan dipaksa; yang berdukacita boleh Amin."),
        },
        "action48": {
            "storage_key": "b100_t2_l9_action48",
            "label": q("48 小時行動打卡", "48-hour check-in", "Đánh dấu 48 giờ", "Centang 48 jam"),
            "done": q("已完成：禱告收尾做過第 9–10 步", "Done: ended prayer with Steps 9–10", "Đã xong: kết cầu bằng bước 9–10", "Selesai: mengakhiri doa dengan langkah 9–10"),
            "todo": q("尚未打卡——下次禱告收尾做一次即可", "Not yet—end the next prayer with the gestures once", "Chưa—lần cầu tới kết bằng động tác một lần", "Belum—akhiri doa berikutnya dengan gestur sekali"),
        },
        "highlight_cards": [
            {"title": q("因為", "For", "Vì", "Karena"), "body": q("國度權柄榮耀是神的，所以敢求。", "Kingdom, power, glory are God's, so we dare ask.", "Nước, quyền, vinh hiển thuộc Chúa, nên dám cầu.", "Kerajaan, kuasa, kemuliaan milik Allah, jadi kami berani mohon.")},
            {"title": q("阿們", "Amen", "A-men", "Amin"), "body": q("全人放進禱告；不是禮貌句號。", "Whole self into the prayer; not a polite period.", "Cả con người vào lời cầu; không phải dấu chấm lịch sự.", "Seluruh diri ke dalam doa; bukan titik sopan.")},
            {"title": q("不是表演", "Not performance", "Không trình diễn", "Bukan pertunjukan"), "body": q("哀哭也可以說阿們。", "Mourners may say Amen too.", "Người khóc cũng nói A-men được.", "Yang berdukacita juga boleh Amin.")},
        ],
        "gestures": [
            {"step": 9, "title": q("9. 頌讚", "9. Praise", "9. Ngợi khen", "9. Pujian"), "cue": q("王冠→握拳→向上→你的→永遠", "Crown → fists → up → Thine → forever", "Vương miện → nắm → lên → của Ngài → đời đời", "Mahkota → kepalan → ke atas → milik-Mu → selamanya"), "desc": q("國度、權柄、榮耀全是你的。", "Thine is the kingdom, power, and glory.", "Nước, quyền, vinh hiển thuộc Cha.", "Engkaulah kerajaan, kuasa, kemuliaan.")},
            {"step": 10, "title": q("10. 阿們", "10. Amen", "10. A-men", "10. Amin"), "cue": q("兩手合十，拇指交叉", "Hands together, thumbs crossed", "Hai tay chắp, ngón cái bắt chéo", "Tangan terkatup, ibu jari menyilang"), "desc": q("誠心所願。", "So be it.", "Thật vậy.", "Jadilah demikian.")},
        ],
        "child": {
            "parent_tip": q("👨‍👩‍👧 用「回來謝謝」的故事；練習王冠與合十。不強迫笑著讚美。", "👨‍👩‍👧 Use the come-back-to-thank story; practice crown and Amen hands. Do not force smiling praise.", "👨‍👩‍👧 Dùng chuyện quay lại cảm ơn; tập vương miện và chắp tay. Đừng ép cười ngợi khen.", "👨‍👩‍👧 Pakai cerita kembali mengucap syukur; latih mahkota dan tangan Amin. Jangan memaksa pujian tersenyum."),
            "goals": {
                "story": q("🎯 知道禱告結束要回來謝謝天父。", "🎯 Know prayer ends by coming back to thank Father.", "🎯 Biết kết thúc cầu là quay lại tạ ơn Cha.", "🎯 Tahu doa diakhiri dengan kembali bersyukur kepada Bapa."),
                "climb": q("🎯 分辨：說阿們＝我願意，不是隨便點頭。", "🎯 Tell: Amen = I agree, not a casual nod.", "🎯 Phân biệt: A-men = tôi đồng ý, không gật cho có.", "🎯 Bedakan: Amin = aku setuju, bukan anggukan asal."),
                "match": q("🎯 配對：國度／權柄／榮耀／阿們。", "🎯 Match: kingdom / power / glory / Amen.", "🎯 Ghép: nước / quyền / vinh hiển / A-men.", "🎯 Cocokkan: kerajaan / kuasa / kemuliaan / Amin."),
            },
            "story_frames": [
                q("1. 十個長大痲瘋的人得潔淨，只有一個人回來謝謝耶穌。", "1. Ten were cleansed; only one came back to thank Jesus.", "1. Mười người được sạch; chỉ một người quay lại tạ ơn Chúa Jêsus.", "1. Sepuluh orang ditahirkan; hanya satu kembali mengucap syukur kepada Yesus."),
                q("2. 頌讚就是回來說謝謝。", "2. Praise is coming back to say thank You.", "2. Ngợi khen là quay lại nói cảm ơn.", "2. Pujian adalah kembali untuk mengucapkan terima kasih."),
                q("3. 兩手做王冠、向上，說：全是你的。", "3. Hands make a crown, then up: all is Yours.", "3. Tay làm vương miện, rồi giơ lên: đều thuộc về Ngài.", "3. Tangan membuat mahkota, lalu ke atas: semuanya milik-Mu."),
                q("4. 合十說阿們，表示我真心願意。", "4. Hands together: Amen—I really mean it.", "4. Chắp tay: A-men—con thật lòng.", "4. Tangan terkatup: Amin—aku sungguh-sungguh."),
            ],
            "activities": [
                q("✋ 第 9–10 步：王冠到合十。", "✋ Steps 9–10: crown to Amen.", "✋ Bước 9–10: vương miện đến chắp tay.", "✋ Langkah 9–10: mahkota sampai Amin."),
                q("🗣️ 齊聲：全是你的，直到永遠。阿們！", "🗣️ Together: All is Yours forever. Amen!", "🗣️ Đồng thanh: Đều thuộc về Ngài đời đời. A-men!", "🗣️ Bersama: Semuanya milik-Mu selamanya. Amin!"),
                q("🙏 說一件今天要謝謝的事。", "🙏 Name one thanks for today.", "🙏 Nói một điều tạ ơn hôm nay.", "🙏 Sebut satu syukur untuk hari ini."),
            ],
            "climb_qs": [
                {"q": q("1. 禱告結束，可以回來謝謝天父嗎？", "1. May we come back to thank Father at the end of prayer?", "1. Kết thúc cầu có được quay lại tạ ơn Cha không?", "1. Bolehkah kembali bersyukur kepada Bapa di akhir doa?"), "ans": True},
                {"q": q("2. 說阿們只是隨便點頭嗎？", "2. Is Amen only a casual nod?", "2. Nói A-men chỉ là gật cho có sao?", "2. Apakah Amin hanya anggukan asal?"), "ans": False},
                {"q": q("3. 難過的時候，還可以說阿們嗎？", "3. When sad, may you still say Amen?", "3. Khi buồn vẫn nói A-men được không?", "3. Saat sedih, bolehkah tetap Amin?"), "ans": True},
                {"q": q("4. 讚美是不是一定要笑著表演才算真？", "4. Must praise be a smiling performance to be real?", "4. Ngợi khen phải cười trình diễn mới thật sao?", "4. Haruskah pujian berupa pertunjukan tersenyum supaya nyata?"), "ans": False},
            ],
            "match_pairs": [
                {"id": "a", "left": q("國度", "Kingdom", "Nước", "Kerajaan"), "right": q("王冠", "Crown", "Vương miện", "Mahkota")},
                {"id": "b", "left": q("權柄", "Power", "Quyền", "Kuasa"), "right": q("握拳", "Fists", "Nắm tay", "Kepalan")},
                {"id": "c", "left": q("榮耀", "Glory", "Vinh hiển", "Kemuliaan"), "right": q("手向上", "Hands up", "Tay giơ lên", "Tangan ke atas")},
                {"id": "d", "left": q("阿們", "Amen", "A-men", "Amin"), "right": q("合十＝我願意", "Hands together = I agree", "Chắp tay = tôi đồng ý", "Tangan terkatup = aku setuju")},
            ],
            "action": q("今天禱告結束說一次：全是你的。阿們！", "End prayer once today: All is Yours. Amen!", "Hôm nay kết cầu một lần: Đều thuộc về Ngài. A-men!", "Hari ini akhiri doa sekali: Semuanya milik-Mu. Amin!"),
            "reassurance": q("💛 謝謝不必很大聲；小聲真心也可以。", "💛 Thanks need not be loud; a quiet true heart is enough.", "💛 Tạ ơn không cần lớn tiếng; lòng thật nhỏ nhẹ cũng được.", "💛 Syukur tidak harus keras; hati yang tulus pelan pun cukup."),
        },
        "advance": {
            "context": q("部分古卷無頌讚句，但內容與代上 29:11 等一致。禱告進入神的旨意，神可說不。", "Some manuscripts lack the doxology, yet it matches 1 Chr 29:11. Prayer enters God's will; He may say no.", "Một số cổ bản không có lời ngợi khen, nhưng khớp 1 Sử 29:11. Cầu vào ý Chúa; Ngài có thể nói không.", "Sebagian naskah tidak punya doksologi, namun selaras 1 Taw 29:11. Doa masuk kehendak Allah; Ia boleh berkata tidak."),
            "ext_guard": q("外部詞條僅背景；醫治宣告依所屬教會，不在本課強推。", "External links background only; healing claims follow your church, not pushed here.", "Liên kết ngoài chỉ nền; tuyên bố chữa lành theo hội thánh, không ép ở đây.", "Tautan luar hanya latar; klaim kesembuhan mengikuti gereja, tidak dipaksakan di sini."),
            "word_study": [
                {"term": q("ἀμήν／阿們", "ἀμήν / Amen", "ἀμήν / A-men", "ἀμήν / Amin"), "gloss": q("誠心所願、是的", "so be it, yes", "thật vậy, phải", "jadilah demikian, ya"), "note": q("把自己放進禱告。", "Place yourself inside the prayer.", "Đặt mình vào lời cầu.", "Masukkan diri ke dalam doa."), "links": [{"href": "https://www.blueletterbible.org/lexicon/g281/kjv/tr/0-1/", "title": q("BLB｜G281", "BLB | G281", "BLB | G281", "BLB | G281")}]},
            ],
            "tensions": [
                {"title": q("古卷 vs 仍可禱告", "Manuscripts vs still praying it", "Cổ bản vs vẫn cầu", "Naskah vs tetap mendoakannya"), "body": q("承認抄本事實；內容全本聖經都在宣告。", "Admit the manuscript fact; the content is declared across Scripture.", "Nhận sự thật cổ bản; nội dung cả Kinh Thánh đang tuyên.", "Akui fakta naskah; isinya dinyatakan di seluruh Alkitab.")},
                {"title": q("權柄全是神的 vs 聽到不／等", "All power His vs hearing no/wait", "Quyền thuộc Chúa vs nghe không/đợi", "Kuasa milik-Nya vs mendengar tidak/tunggu"), "body": q("禱告不是改變神，而是進入祂的旨意。", "Prayer does not change God; it enters His will.", "Cầu không đổi Chúa; vào ý Ngài.", "Doa tidak mengubah Allah; ia masuk ke kehendak-Nya.")},
            ],
            "reflect": [
                q("你最容易忘記把哪一個「是你的」說出來？", "Which 'Thine' do you most easily forget to say?", "Bạn dễ quên nói 'thuộc về Ngài' nào nhất?", "Milik-Mu yang mana yang paling mudah kamu lupa ucapkan?"),
                q("最近一次說阿們時，你知道自己在同意什麼嗎？", "Last time you said Amen, did you know what you were agreeing to?", "Lần A-men gần nhất, bạn có biết mình đồng ý điều gì không?", "Terakhir kali kamu Amin, apakah kamu tahu apa yang kamu setujui?"),
            ],
        },
        "appendix": {
            "schedule": [
                q("① 第 9–10 步 8 分", "1) Steps 9–10 · 8 min", "1) Bước 9–10 · 8 phút", "1) Langkah 9–10 · 8 mnt"),
                q("② 四個是你的 12 分", "2) Four Thine · 12 min", "2) Bốn thuộc về Ngài · 12 phút", "2) Empat milik-Mu · 12 mnt"),
                q("③ 共讀 8–10 分", "3) Shared reading · 8–10 min", "3) Đọc chung · 8–10 phút", "3) Baca bersama · 8–10 mnt"),
                q("④ 主日阿們對照 5 分", "4) Sunday Amen map · 5 min", "4) Đối chiếu A-men · 5 phút", "4) Peta Amin Minggu · 5 mnt"),
                q("⑤ 頌讚小卡 8 分", "5) Praise card · 8 min", "5) Thẻ ngợi khen · 8 phút", "5) Kartu pujian · 8 mnt"),
            ],
            "worship_notes": q("本課對應三一頌與祝福阿們。依所屬教會程序。", "Maps to doxology and Amen after blessing. Follow your church.", "Ứng bài Tam Vị và A-men sau chúc phước. Theo hội thánh.", "Sejajar doksologi dan Amin setelah berkat. Ikuti gereja."),
            "props": [q("王冠／合十圖卡", "Crown/Amen cards", "Thẻ vương miện/chắp tay", "Kartu mahkota/Amin")],
            "sticking_points": [
                {"q": q("卡點 A：強迫笑著讚美。", "Point A: forcing smiling praise.", "Điểm A: ép cười ngợi khen.", "Kendala A: memaksa pujian tersenyum."), "a": q("立刻放下；哀哭也可以說阿們。", "Release it at once; mourners may say Amen.", "Buông ngay; người khóc vẫn nói A-men được.", "Lepaskan segera; yang berdukacita boleh Amin.")},
                {"q": q("卡點 B：因古卷不安，以為聖經有錯。", "Point B: manuscript anxiety as if the Bible is broken.", "Điểm B: lo cổ bản như Kinh Thánh sai.", "Kendala B: cemas naskah seolah Alkitab rusak."), "a": q("一句話說明：內容與全本聖經一致，可安心使用。", "One sentence: content matches all Scripture; use it in peace.", "Một câu: nội dung khớp cả Kinh Thánh; dùng yên lòng.", "Satu kalimat: isi selaras seluruh Alkitab; pakai dengan damai.")},
            ],
            "excuses": [
                {"q": q("1. 我不會大聲讚美就不是真信。", "1. If I cannot praise loudly I am not a true believer.", "1. Không ngợi khen lớn tiếng thì không phải tin thật.", "1. Jika tidak memuji keras, aku bukan orang percaya sungguh."), "a": q("讚美不是表演；小聲真心也可以。", "Praise is not performance; a quiet true heart is enough.", "Ngợi khen không phải trình diễn; lòng thật nhỏ nhẹ cũng được.", "Pujian bukan pertunjukan; hati tulus pelan pun cukup.")},
                {"q": q("2. 神說不就是祂不好。", "2. If God says no He is not good.", "2. Chúa nói không thì Ngài không tốt.", "2. Jika Allah berkata tidak, Ia tidak baik."), "a": q("客西馬尼也這樣禱告；祂仍是好父親。", "Gethsemane prayed this way too; He is still a good Father.", "Ghết-sê-ma-nê cũng cầu vậy; Ngài vẫn là Cha tốt.", "Getsemani juga berdoa demikian; Ia tetap Bapa yang baik.")},
            ],
            "do_not_use_redbox": q("🛡️ 刻意不採用：① 強迫表演式讚美；② 用古卷製造恐慌；③ 把「不蒙應允」當棄絕；④ 聖徒權柄／醫治強推。", "🛡️ Do Not Use: (1) forced performance praise; (2) manuscript panic; (3) unanswered prayer as rejection; (4) pushing saints' authority/healing claims.", "🛡️ Không dùng: (1) ép trình diễn ngợi khen; (2) gây hoảng vì cổ bản; (3) không đáp = bị bỏ; (4) ép quyền thánh đồ/chữa lành.", "🛡️ Jangan: (1) pujian pertunjukan dipaksa; (2) kepanikan naskah; (3) doa tak terjawab sebagai penolakan; (4) memaksakan kuasa orang kudus/klaim kesembuhan."),
            **safety_appendix_common(),
            "child_lead": q("兒童：回來謝謝→王冠手勢→合十阿們。", "Kids: come back to thank → crown → Amen hands.", "Thiếu nhi: quay lại cảm ơn → vương miện → chắp tay A-men.", "Anak: kembali bersyukur → mahkota → tangan Amin."),
        },
    }
    write_pack(UNIT_ID, pack)


if __name__ == "__main__":
    main()
