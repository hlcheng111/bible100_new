# -*- coding: utf-8 -*-
"""Build T4-T2-L10 study pack (prayer life + T2 finale). Run: python scripts/build_t2_l10_study_pack.py"""
from __future__ import annotations

from _t2_three_wills_common import (
    base_pack_shell,
    load_canon_verses,
    q,
    safety_appendix_common,
    scripture_from_key,
    write_pack,
)

UNIT_ID = "T4-T2-L10"
HERO = "assets/t2/T4-T2-L10_hero_notext.webp"
CHILD = "assets/t2/kids/T4-T2-L10_child_story.webp"
KEYS = ("40:6:6", "50:4:6-7", "52:5:16-18", "41:1:35")


def main() -> None:
    verses = load_canon_verses()
    for k in KEYS:
        if k not in verses:
            raise KeyError(k)
    pack = base_pack_shell(
        unit_id=UNIT_ID,
        title=q("每天與天父同行", "A Life of Prayer", "Mỗi ngày đồng hành với Cha", "Hidup Doa Setiap Hari"),
        hero=HERO,
        child=CHILD,
        gallery=["../../images/t4/t2/v3/v3_s233_devotion_menu.jpg"],
        scripture_primary=scripture_from_key(verses, "40:6:6"),
        memory_keys=list(KEYS),
        can_do=q(
            "能每天簡簡單單向父說話（約兩分鐘 10 步），並把主日差遣帶進一週；不打卡不比較。",
            "Talk simply to the Father each day (about two minutes, 10 steps), carry Sunday sending into the week, with no scorekeeping.",
            "Nói chuyện đơn giản với Cha mỗi ngày (khoảng hai phút, 10 bước), mang sự sai phái Chúa Nhật vào tuần; không chấm công, không so sánh.",
            "Berbicara sederhana kepada Bapa setiap hari (sekitar dua menit, 10 langkah), membawa pengutusan Minggu ke sepanjang minggu; tanpa absen, tanpa membandingkan.",
        ),
        hymn_refs=[
            q("《與主更親近》", "Nearer, My God, to Thee", "Gần Chúa hơn", "Lebih Dekat, Ya Allah"),
            q("《每時每刻》", "Moment by Moment", "Từng lúc từng lúc", "Dari Saat ke Saat"),
            q("《奇異恩典》", "Amazing Grace", "Ân Điển Lạ Lùng", "Anugerah yang Mengagumkan"),
        ],
        rag_boundary=q(
            "不打卡不排名；不把未蒙應允歸咎信心不夠；禁食自願且顧身體。",
            "No check-in rankings; unanswered prayer is not blamed on weak faith; fasting is voluntary and body-aware.",
            "Không chấm công xếp hạng; không đổ không đáp vì đức tin yếu; kiêng ăn tự nguyện và giữ sức khỏe.",
            "Tanpa absen peringkat; doa tak terjawab tidak disalahkan pada iman lemah; puasa sukarela dan jaga tubuh.",
        ),
    )
    pack["slides"] = [
        {"slide_no": 1, "layout": "hero", "title": q("活出來", "Live it out", "Sống ra", "Hidupkan"),
         "bullets": {"zh-Hant": ["不是背誦比賽", "每天向父說話"], "en": ["Not a recitation contest", "Talk to Father each day"], "vi": ["Không phải thi thuộc lòng", "Mỗi ngày nói với Cha"], "id": ["Bukan lomba hafalan", "Berbicara kepada Bapa setiap hari"]},
         "speaker_note": q("太 6:6–8。", "Matt 6:6–8.", "Mat 6:6–8.", "Mat 6:6–8.")},
        {"slide_no": 2, "layout": "content", "title": q("10 步約兩分鐘", "10 steps · ~2 min", "10 bước · ~2 phút", "10 langkah · ~2 mnt"),
         "bullets": {"zh-Hant": ["早上或睡前", "從稱父到阿們"], "en": ["Morning or bedtime", "From Our Father to Amen"], "vi": ["Sáng hoặc trước ngủ", "Từ Lạy Cha đến A-men"], "id": ["Pagi atau sebelum tidur", "Dari Bapa Kami sampai Amin"]},
         "speaker_note": q("完整手勢一遍即可。", "One full gesture pass is enough.", "Một lượt động tác đủ.", "Satu kali gestur lengkap cukup.")},
        {"slide_no": 3, "layout": "content", "title": q("主日差遣", "Sunday sending", "Sai phái Chúa Nhật", "Pengutusan Minggu"),
         "bullets": {"zh-Hant": ["主日是起點", "一週是延續"], "en": ["Sunday is the start", "The week continues it"], "vi": ["Chúa Nhật là khởi", "Tuần là tiếp nối"], "id": ["Minggu adalah awal", "Pekan adalah kelanjutan"]},
         "speaker_note": q("徒 2:42。", "Acts 2:42.", "Công 2:42.", "Kis 2:42.")},
        {"slide_no": 4, "layout": "content", "title": q("神回應四種", "Four answers", "Bốn cách đáp", "Empat jawaban"),
         "bullets": {"zh-Hant": ["好・不・等", "更好的安排"], "en": ["Yes · No · Wait", "Something better"], "vi": ["Được · Không · Đợi", "Cách tốt hơn"], "id": ["Ya · Tidak · Tunggu", "Yang lebih baik"]},
         "speaker_note": q("林後 12:8–9。", "2 Cor 12:8–9.", "2 Cô 12:8–9.", "2 Kor 12:8–9.")},
        {"slide_no": 5, "layout": "content", "title": q("結業→T3", "Graduate → T3", "Tốt nghiệp → T3", "Lulus → T3"),
         "bullets": {"zh-Hant": ["回看禱告屋", "前往認信路"], "en": ["Review Prayer House", "Go to Confession Road"], "vi": ["Xem lại Nhà Cầu", "Đến Đường Xưng Tín"], "id": ["Tinjau Rumah Doa", "Menuju Jalan Pengakuan"]},
         "speaker_note": q("關係不是業績。", "Relationship, not performance.", "Quan hệ, không thành tích.", "Relasi, bukan prestasi.")},
    ]
    pack["flashcards"] = [
        {"id": "t2l10-fc-1", "verse_key": "40:6:6", "front": q("禱告時要怎樣？", "When you pray, do what?", "Khi cầu nguyện thì sao?", "Ketika berdoa, apa?"), "back": q("進內屋，關上門，禱告你在暗中的父。", "Enter into thy closet… pray to thy Father which is in secret.", "Hãy vào phòng riêng, đóng cửa, cầu nguyện Cha ở nơi kín nhiệm.", "Masuklah ke dalam kamarmu, tutup pintunya, berdoalah kepada Bapamu yang tersembunyi.")},
        {"id": "t2l10-fc-2", "verse_key": "50:4:6-7", "front": q("掛慮怎麼辦？", "What about anxiety?", "Lo âu thì sao?", "Bagaimana dengan kuatir?"), "back": q("藉著禱告祈求感謝告訴神；平安必保守你們。", "By prayer and supplication with thanksgiving… the peace of God shall keep you.", "Dùng lời cầu nguyện, nài xin và tạ ơn trình cho Đức Chúa Trời; sự bình an sẽ giữ gìn.", "Dalam doa dan permohonan serta ucapan syukur… damai sejahtera Allah akan memelihara.")},
        {"id": "t2l10-fc-3", "verse_key": "52:5:16-18", "front": q("神的旨意包括？", "God's will includes?", "Ý Chúa gồm?", "Kehendak Allah mencakup?"), "back": q("常常喜樂，不住地禱告，凡事謝恩。", "Rejoice evermore. Pray without ceasing. In every thing give thanks.", "Hãy vui mừng mãi mãi, cầu nguyện không thôi, phàm việc gì cũng tạ ơn.", "Bersukacitalah selalu! Teruslah berdoa! Mengucap syukurlah dalam segala hal.")},
        {"id": "t2l10-fc-4", "verse_key": "41:1:35", "front": q("耶穌怎樣禱告？", "How did Jesus pray?", "Chúa Jêsus cầu thế nào?", "Bagaimana Yesus berdoa?"), "back": q("天未亮起來，到安靜的地方禱告。", "Rising a great while before day… departed into a solitary place, and there prayed.", "Trời còn mờ mờ Ngài chờ dậy, đi vào nơi vắng vẻ cầu nguyện.", "Pagi-pagi benar… Yesus bangun dan pergi ke tempat yang sunyi, lalu Dia berdoa.")},
    ]
    pack["quiz"] = [
        {"id": "t2l10-q1", "verse_key": "40:6:6",
         "question": q("禱告生活主要是？", "A life of prayer is mainly?", "Đời sống cầu nguyện chủ yếu là?", "Hidup doa terutama adalah?"),
         "options": {"zh-Hant": ["每天簡簡單單向天父說話", "比賽誰背得最快", "公開檢查時數排名", "用許多重複話換垂聽"], "en": ["Talk simply to the Father each day", "Race who recites fastest", "Public hour rankings", "Many empty repeats to be heard"], "vi": ["Mỗi ngày nói chuyện đơn giản với Cha", "Thi thuộc nhanh nhất", "Xếp hạng giờ công khai", "Lặp lời rỗng để được nghe"], "id": ["Berbicara sederhana kepada Bapa setiap hari", "Lomba siapa paling cepat menghafal", "Peringkat jam secara publik", "Pengulangan kosong supaya didengar"]},
         "answer_index": 0, "explanation": q("太 6:6–8：暗中的父早已知道。", "Matt 6:6–8: the Father in secret already knows.", "Mat 6:6–8: Cha kín nhiệm đã biết.", "Mat 6:6–8: Bapa yang tersembunyi sudah tahu.")},
        {"id": "t2l10-q2", "verse_key": "52:5:16-18",
         "question": q("漏了一天禱告？", "If you miss a day of prayer?", "Lỡ một ngày cầu?", "Jika terlewat satu hari doa?"),
         "options": {"zh-Hant": ["明天再回來就好，不排名", "必須補時數才算基督徒", "在小組公開點名", "表示神已棄絕"], "en": ["Come back tomorrow; no ranking", "Must make up hours to count as a Christian", "Public roll-call in small group", "Means God has rejected you"], "vi": ["Ngày mai trở lại; không xếp hạng", "Phải bù giờ mới là tín đồ", "Điểm danh công khai nhóm", "Nghĩa là Chúa đã bỏ"], "id": ["Kembali besok; tanpa peringkat", "Harus mengganti jam supaya dihitung orang Kristen", "Absen publik di kelompok", "Berarti Allah menolakmu"]},
         "answer_index": 0, "explanation": q("關係不是業績。", "Relationship, not performance.", "Quan hệ, không thành tích.", "Relasi, bukan prestasi.")},
        {"id": "t2l10-q3", "verse_key": "50:4:6-7",
         "question": q("神回應禱告可能是？", "God's answer may be?", "Chúa đáp có thể là?", "Jawaban Allah bisa?"),
         "options": {"zh-Hant": ["好、不、等、或更好的安排", "永遠只有立刻好", "不就是你有罪", "等就是不愛你"], "en": ["Yes, no, wait, or something better", "Always instant yes only", "No means you are guilty", "Wait means He does not love you"], "vi": ["Được, không, đợi, hoặc cách tốt hơn", "Luôn chỉ được ngay", "Không nghĩa là có tội", "Đợi nghĩa là không yêu"], "id": ["Ya, tidak, tunggu, atau yang lebih baik", "Selalu hanya ya seketika", "Tidak berarti kamu bersalah", "Tunggu berarti Ia tidak mengasihi"]},
         "answer_index": 0, "explanation": q("林後 12：恩典夠用。", "2 Cor 12: grace is sufficient.", "2 Cô 12: ân điển đủ dùng.", "2 Kor 12: anugerah cukup.")},
        {"id": "t2l10-q4", "verse_key": "41:1:35",
         "question": q("T2 結業下一步？", "After T2 graduation, next?", "Sau tốt nghiệp T2, bước tới?", "Setelah lulus T2, selanjutnya?"),
         "options": {"zh-Hant": ["可回看禱告屋，也可前往 T3 認信路", "必須刪掉主禱文不再用", "只能停在 T2 永遠不進 T3", "把未蒙應允的人趕出小組"], "en": ["You may review Prayer House or go to T3 Confession Road", "Must delete the Lord's Prayer", "Must stay in T2 forever, never T3", "Expel those whose prayers were unanswered"], "vi": ["Có thể xem lại Nhà Cầu hoặc đến T3 Đường Xưng Tín", "Phải xóa Kinh Lạy Cha", "Chỉ ở T2 mãi, không T3", "Đuổi người không được đáp"], "id": ["Boleh meninjau Rumah Doa atau ke T3 Jalan Pengakuan", "Harus menghapus Doa Bapa Kami", "Hanya tinggal di T2 selamanya, tidak ke T3", "Mengusir yang doanya tidak terjawab"]},
         "answer_index": 0, "explanation": q("禱告生活走進認信與每天同行。", "Prayer life walks on into confession and daily walking with the Father.", "Đời sống cầu đi vào xưng tín và đồng hành mỗi ngày.", "Hidup doa berjalan ke pengakuan dan berjalan bersama Bapa setiap hari.")},
    ]
    pack["proto_content"] = {
        "hero_lead": q("學完十步，最重要的是活出來：每天簡簡單單向天父說話。", "After ten steps, the point is to live it: talk simply to the Father each day.", "Học xong mười bước, điều quan trọng là sống ra: mỗi ngày nói chuyện đơn giản với Cha.", "Setelah sepuluh langkah, yang penting dihidupkan: berbicara sederhana kepada Bapa setiap hari."),
        "worship_bridge": q("⛪ 主日對應：差遣——把禱告帶進星期一到星期六。（依所屬教會程序）", "⛪ Sunday: sending—carry prayer into Monday–Saturday. (Follow your church.)", "⛪ Chúa Nhật: sai phái—mang cầu nguyện vào thứ Hai–Bảy. (Theo hội thánh.)", "⛪ Minggu: pengutusan—bawa doa ke Senin–Sabtu. (Ikuti gereja.)"),
        "take_home": q("這週每天一次 10 步；再為一人把名字放進主禱文祝福。", "This week: one 10-step prayer daily; bless one person by placing their name in the Lord's Prayer.", "Tuần này: mỗi ngày một lần 10 bước; đặt tên một người vào Kinh Lạy Cha mà chúc phước.", "Minggu ini: satu doa 10 langkah setiap hari; berkati satu orang dengan menaruh namanya ke Doa Bapa Kami."),
        "micro_theater": q("✋ 本課：完整走一遍 10 步（約兩分鐘），從稱父到阿們。", "✋ This lesson: walk all 10 steps once (~2 min), from Our Father to Amen.", "✋ Bài này: đi hết 10 bước một lần (~2 phút), từ Lạy Cha đến A-men.", "✋ Pelajaran ini: jalankan 10 langkah sekali (~2 mnt), dari Bapa Kami sampai Amin."),
        "one_action": q("選早上或睡前一個時段，連續七天做 10 步；漏了明天回來。", "Pick morning or bedtime for seven days of 10 steps; if you miss, come back tomorrow.", "Chọn sáng hoặc trước ngủ bảy ngày 10 bước; lỡ thì ngày mai trở lại.", "Pilih pagi atau sebelum tidur tujuh hari 10 langkah; jika terlewat, kembali besok."),
        "prayer_std": q("天上的父，教我們每天進內屋向你說話。不論你說好、不、等或更好的安排，我們願意同行。阿們。", "Father in heaven, teach us to enter the closet and speak with You each day. Whether You say yes, no, wait, or something better, we will walk with You. Amen.", "Cha trên trời, dạy chúng tôi vào phòng riêng nói với Ngài mỗi ngày. Dù Ngài nói được, không, đợi hay cách tốt hơn, chúng tôi sẵn sàng đồng hành. A-men.", "Bapa di surga, ajar kami masuk ke kamar dan berbicara dengan-Mu setiap hari. Entah Engkau berkata ya, tidak, tunggu, atau yang lebih baik, kami rela berjalan bersama-Mu. Amin."),
        "prayer_short": q("天上的父，這一週我願意每天和你說話。阿們。", "Father in heaven, this week I want to talk with You each day. Amen.", "Cha trên trời, tuần này con muốn nói với Ngài mỗi ngày. A-men.", "Bapa di surga, minggu ini aku ingin berbicara dengan-Mu setiap hari. Amin."),
        "rhythm_cards": {
            "intro": q("點選每天節奏：內屋／5 分鐘快餐／四種回應／為人祝福。", "Tap daily rhythm: closet / 5-min snack / four answers / bless someone.", "Chạm nhịp mỗi ngày: phòng riêng / 5 phút / bốn đáp / chúc một người.", "Ketuk irama harian: kamar / snack 5 mnt / empat jawaban / berkati seseorang."),
            "items": [
                {"id": "closet", "front": q("內屋", "Closet", "Phòng riêng", "Kamar"), "back": q("關上門，禱告暗中的父（太 6:6）。", "Shut the door; pray to the Father in secret (Matt 6:6).", "Đóng cửa, cầu Cha kín nhiệm (Mat 6:6).", "Tutup pintu; berdoa kepada Bapa yang tersembunyi (Mat 6:6).")},
                {"id": "snack", "front": q("5 分鐘快餐", "5-minute snack", "Bữa 5 phút", "Snack 5 menit"), "back": q("禱告→讀一節→默想一句→再禱告。", "Pray → read a verse → linger on one line → pray again.", "Cầu → đọc một câu → suy một dòng → cầu lại.", "Doa → baca satu ayat → renungkan satu baris → doa lagi.")},
                {"id": "answers", "front": q("四種回應", "Four answers", "Bốn đáp", "Empat jawaban"), "back": q("好／不／等／更好的安排。", "Yes / no / wait / something better.", "Được / không / đợi / cách tốt hơn.", "Ya / tidak / tunggu / yang lebih baik.")},
                {"id": "bless", "front": q("為人祝福", "Bless someone", "Chúc một người", "Berkati seseorang"), "back": q("把名字放進主禱文每一句。", "Place their name in each line of the Lord's Prayer.", "Đặt tên họ vào mỗi câu Kinh Lạy Cha.", "Masukkan namanya ke setiap baris Doa Bapa Kami.")},
            ],
        },
        "grad_card": {
            "title": q("🎉 T2 禱告屋結業 → 前往 T3 認信路", "🎉 T2 Prayer House complete → T3 Confession Road", "🎉 Tốt nghiệp Nhà Cầu T2 → Đường Xưng Tín T3", "🎉 Lulus Rumah Doa T2 → Jalan Pengakuan T3"),
            "intro": q("十步已經走完。可以回看禱告屋，或帶著每天向父說話，走上認信路。", "Ten steps are complete. Review the Prayer House, or walk Confession Road still talking with the Father each day.", "Mười bước đã xong. Có thể xem lại Nhà Cầu, hoặc bước Đường Xưng Tín vẫn nói với Cha mỗi ngày.", "Sepuluh langkah selesai. Tinjau Rumah Doa, atau berjalan di Jalan Pengakuan sambil tetap berbicara dengan Bapa setiap hari."),
            "back_t2": q("回看 T2 禱告屋", "Review T2 Prayer House", "Xem lại Nhà Cầu T2", "Tinjau Rumah Doa T2"),
            "go_t3": q("前往 T3 認信路", "Go to T3 Confession Road", "Đến Đường Xưng Tín T3", "Menuju Jalan Pengakuan T3"),
            "href_t2": "../../t4_t2_landing.html",
            "href_t3": "../../t4_t3_landing.html",
        },
        "prayer_card": {
            "storage_key": "b100_t2_l10_prayer",
            "title": q("🏡 內屋小卡", "🏡 Closet card", "🏡 Thẻ phòng riêng", "🏡 Kartu kamar"),
            "prompt": q("這週我要每天和天父說話的時段：", "The time I will talk with Father each day this week:", "Khung giờ tuần này con nói với Cha mỗi ngày:", "Waktu minggu ini aku berbicara dengan Bapa setiap hari:"),
            "placeholder": q("例如：起床後兩分鐘／睡前兩分鐘。漏了明天再回來。", "e.g. two minutes after waking / two minutes before sleep. If I miss, I come back tomorrow.", "Vd: hai phút sau khi dậy / trước ngủ. Lỡ thì ngày mai trở lại.", "Mis. dua menit setelah bangun / sebelum tidur. Jika terlewat, kembali besok."),
            "save_hint": q("只存在本機，不會上傳。", "Saved only on this device.", "Chỉ lưu cục bộ.", "Hanya tersimpan lokal."),
            "care_note": q("不打卡、不比較；不把未蒙應允歸咎信心不夠。", "No check-in, no comparing; unanswered prayer is not blamed on weak faith.", "Không chấm công, không so; không đổ không đáp vì đức tin yếu.", "Tanpa absen, tanpa membandingkan; doa tak terjawab tidak disalahkan pada iman lemah."),
        },
        "action48": {
            "storage_key": "b100_t2_l10_action48",
            "label": q("48 小時行動打卡", "48-hour check-in", "Đánh dấu 48 giờ", "Centang 48 jam"),
            "done": q("已完成：做過一遍 10 步主禱文", "Done: walked the 10-step Lord's Prayer once", "Đã xong: đã đi một lượt 10 bước Kinh Lạy Cha", "Selesai: sudah menjalankan Doa Bapa Kami 10 langkah sekali"),
            "todo": q("尚未打卡——選一個時段做一遍 10 步即可", "Not yet—pick a time and walk 10 steps once", "Chưa—chọn một lúc đi 10 bước một lần", "Belum—pilih waktu dan jalankan 10 langkah sekali"),
        },
        "highlight_cards": [
            {"title": q("向父說話", "Talk to Father", "Nói với Cha", "Berbicara kepada Bapa"), "body": q("不是表演，也不是背誦比賽。", "Not performance, not a recitation contest.", "Không trình diễn, cũng không thi thuộc lòng.", "Bukan pertunjukan, bukan lomba hafalan.")},
            {"title": q("四種回應", "Four answers", "Bốn đáp", "Empat jawaban"), "body": q("好、不、等、或更好的安排。", "Yes, no, wait, or something better.", "Được, không, đợi, hoặc cách tốt hơn.", "Ya, tidak, tunggu, atau yang lebih baik.")},
            {"title": q("漏了就回來", "Missed? Come back", "Lỡ thì trở lại", "Terlewat? Kembali"), "body": q("明天再回來；不排名。", "Come back tomorrow; no ranking.", "Ngày mai trở lại; không xếp hạng.", "Kembali besok; tanpa peringkat.")},
        ],
        "gestures": [
            {"step": 1, "title": q("1–10. 全劇", "1–10. Full set", "1–10. Cả bộ", "1–10. Satu set"), "cue": q("從稱父走到阿們，約兩分鐘", "From Our Father to Amen, about two minutes", "Từ Lạy Cha đến A-men, khoảng hai phút", "Dari Bapa Kami sampai Amin, sekitar dua menit"), "desc": q("每天一次即可，漏了明天回來。", "Once a day is enough; if you miss, come back tomorrow.", "Mỗi ngày một lần là đủ; lỡ thì ngày mai trở lại.", "Sekali sehari cukup; jika terlewat, kembali besok.")},
        ],
        "child": {
            "parent_tip": q("👨‍👩‍👧 用「內屋／清晨小路」；一起做一遍 10 步。不計時數、不比較孩子。", "👨‍👩‍👧 Use closet / dawn path; do 10 steps together. No timers, no comparing children.", "👨‍👩‍👧 Dùng phòng riêng / đường sớm; làm 10 bước cùng nhau. Không đếm giờ, không so trẻ.", "👨‍👩‍👧 Pakai kamar / jalan fajar; lakukan 10 langkah bersama. Tanpa jam, tanpa membandingkan anak."),
            "goals": {
                "story": q("🎯 知道可以每天跟天父說說話。", "🎯 Know you may talk with Father every day.", "🎯 Biết mỗi ngày có thể nói với Cha.", "🎯 Tahu setiap hari boleh berbicara dengan Bapa."),
                "climb": q("🎯 分辨：漏了一天≠被棄絕。", "🎯 Tell: missing a day ≠ being rejected.", "🎯 Phân biệt: lỡ một ngày ≠ bị bỏ.", "🎯 Bedakan: terlewat satu hari ≠ ditolak."),
                "match": q("🎯 配對：內屋／10 步／為人祝福／漏了回來。", "🎯 Match: closet / 10 steps / bless someone / come back if missed.", "🎯 Ghép: phòng riêng / 10 bước / chúc người / lỡ thì trở lại.", "🎯 Cocokkan: kamar / 10 langkah / berkati orang / terlewat lalu kembali."),
            },
            "story_frames": [
                q("1. 天還沒亮，耶穌到安靜的地方跟天父說話。", "1. Before dawn, Jesus went to a quiet place to talk with the Father.", "1. Trời chưa sáng, Chúa Jêsus đến chỗ yên nói với Cha.", "1. Sebelum fajar, Yesus pergi ke tempat sunyi berbicara dengan Bapa."),
                q("2. 我們也可以有自己的小角落：床邊、上學路上。", "2. We can have a little corner too: bedside, on the way to school.", "2. Ta cũng có góc nhỏ: bên giường, trên đường tới trường.", "2. Kita juga bisa punya sudut kecil: tepi tempat tidur, di jalan ke sekolah."),
                q("3. 每天做一遍 10 步，大約兩分鐘。", "3. Walk the 10 steps once a day—about two minutes.", "3. Mỗi ngày đi 10 bước một lần—khoảng hai phút.", "3. Jalankan 10 langkah sekali sehari—sekitar dua menit."),
                q("4. 若有一天忘了，明天再回來就好。", "4. If you forget one day, just come back tomorrow.", "4. Nếu quên một ngày, ngày mai trở lại là được.", "4. Jika lupa satu hari, kembali saja besok."),
            ],
            "activities": [
                q("✋ 一起走一遍 10 步。", "✋ Walk all 10 steps together.", "✋ Đi hết 10 bước cùng nhau.", "✋ Jalankan 10 langkah bersama."),
                q("🗣️ 齊聲：這一週我願意每天和你說話。", "🗣️ Together: This week I want to talk with You each day.", "🗣️ Đồng thanh: Tuần này con muốn nói với Ngài mỗi ngày.", "🗣️ Bersama: Minggu ini aku ingin berbicara dengan-Mu setiap hari."),
                q("📝 把一位家人的名字放進「願你的國降臨」。", "📝 Put a family member's name into 'Thy kingdom come'.", "📝 Đặt tên một người nhà vào 'Nước Cha được đến'.", "📝 Masukkan nama seorang keluarga ke 'Datanglah Kerajaan-Mu'."),
            ],
            "climb_qs": [
                {"q": q("1. 可以每天跟天父說說話嗎？", "1. May you talk with Father every day?", "1. Có được nói với Cha mỗi ngày không?", "1. Bolehkah berbicara dengan Bapa setiap hari?"), "ans": True},
                {"q": q("2. 禱告是比賽誰背得比較快嗎？", "2. Is prayer a race to recite fastest?", "2. Cầu nguyện là thi thuộc nhanh hơn sao?", "2. Apakah doa lomba siapa paling cepat menghafal?"), "ans": False},
                {"q": q("3. 漏了一天，明天還可以回來嗎？", "3. If you miss a day, may you come back tomorrow?", "3. Lỡ một ngày, ngày mai còn trở lại được không?", "3. Jika terlewat satu hari, bolehkah kembali besok?"), "ans": True},
                {"q": q("4. 神說「等」是不是表示祂不愛你？", "4. If God says wait, does it mean He does not love you?", "4. Chúa nói 'đợi' có nghĩa Ngài không yêu sao?", "4. Jika Allah berkata tunggu, apakah berarti Ia tidak mengasihi?"), "ans": False},
            ],
            "match_pairs": [
                {"id": "a", "left": q("內屋", "Closet", "Phòng riêng", "Kamar"), "right": q("關上門說話", "Shut the door and talk", "Đóng cửa mà nói", "Tutup pintu dan berbicara")},
                {"id": "b", "left": q("10 步", "10 steps", "10 bước", "10 langkah"), "right": q("約兩分鐘", "About two minutes", "Khoảng hai phút", "Sekitar dua menit")},
                {"id": "c", "left": q("為人祝福", "Bless someone", "Chúc người", "Berkati orang"), "right": q("放進主禱文", "Place in the Lord's Prayer", "Đặt vào Kinh Lạy Cha", "Masukkan ke Doa Bapa Kami")},
                {"id": "d", "left": q("漏了一天", "Missed a day", "Lỡ một ngày", "Terlewat satu hari"), "right": q("明天回來", "Come back tomorrow", "Ngày mai trở lại", "Kembali besok")},
            ],
            "action": q("今天和家人一起做一遍 10 步。", "Walk the 10 steps once today with family.", "Hôm nay làm 10 bước một lần với gia đình.", "Hari ini jalankan 10 langkah sekali bersama keluarga."),
            "reassurance": q("💛 天父喜歡你來說話；不是在算你的分數。", "💛 Father loves you coming to talk; He is not scoring you.", "💛 Cha vui khi bạn đến nói; Ngài không chấm điểm.", "💛 Bapa senang kamu datang berbicara; Ia tidak menilai skor."),
        },
        "advance": {
            "context": q("太 6:6–8 與路 18:1 並讀：反對空洞重複，卻要常常禱告。方法是幫助不是規條。", "Read Matt 6:6–8 with Luke 18:1: oppose empty repeats, yet pray always. Methods help; they are not laws.", "Đọc Mat 6:6–8 với Lu 18:1: chống lặp rỗng, nhưng cầu luôn. Phương pháp giúp, không phải luật.", "Baca Mat 6:6–8 bersama Luk 18:1: menolak pengulangan kosong, namun berdoa terus. Metode menolong, bukan hukum."),
            "ext_guard": q("外部詞條僅背景；禁食須顧身體，先問醫生。", "External links background only; fasting must consider the body—ask a doctor first.", "Liên kết ngoài chỉ nền; kiêng ăn phải giữ sức—hỏi bác sĩ trước.", "Tautan luar hanya latar; puasa harus jaga tubuh—tanya dokter dulu."),
            "word_study": [
                {"term": q("ταμεῖον／內屋", "ταμεῖον / inner room", "ταμεῖον / phòng trong", "ταμεῖον / kamar dalam"), "gloss": q("內室、隱密處", "inner room, secret place", "phòng trong, chỗ kín", "kamar dalam, tempat tersembunyi"), "note": q("關係優先於表演。", "Relationship before performance.", "Quan hệ trước trình diễn.", "Relasi sebelum pertunjukan."), "links": [{"href": "https://www.blueletterbible.org/lexicon/g5009/kjv/tr/0-1/", "title": q("BLB｜G5009", "BLB | G5009", "BLB | G5009", "BLB | G5009")}]},
            ],
            "tensions": [
                {"title": q("父早已知道 vs 仍要求", "He already knows vs still ask", "Cha đã biết vs vẫn cầu", "Bapa sudah tahu vs tetap mohon"), "body": q("禱告是關係中的信靠，不是通報新聞。", "Prayer is trust in relationship, not news briefing.", "Cầu là tin cậy trong quan hệ, không phải báo tin.", "Doa adalah percaya dalam relasi, bukan laporan berita.")},
                {"title": q("不要重複話 vs 常常禱告", "No empty repeats vs pray always", "Đừng lặp rỗng vs cầu luôn", "Jangan pengulangan kosong vs berdoa terus"), "body": q("反對以為話多必蒙垂聽；每天用心不是空洞。", "Oppose thinking many words force an answer; daily heart-prayer is not empty.", "Chống nghĩ nói nhiều ắt được nghe; cầu mỗi ngày bằng lòng không rỗng.", "Menolak anggapan banyak kata memaksa jawaban; doa harian dengan hati bukan kosong.")},
            ],
            "reflect": [
                q("你的「內屋」會是哪一個小角落？", "Which small corner will be your closet?", "Góc nhỏ nào sẽ là phòng riêng của bạn?", "Sudut kecil mana yang akan menjadi kamarmu?"),
                q("你願意把誰的名字放進這週的主禱文？", "Whose name will you place in this week's Lord's Prayer?", "Bạn muốn đặt tên ai vào Kinh Lạy Cha tuần này?", "Nama siapa yang akan kamu masukkan ke Doa Bapa Kami minggu ini?"),
            ],
        },
        "appendix": {
            "schedule": [
                q("① 10 步全劇 8 分", "1) Full 10 steps · 8 min", "1) Cả 10 bước · 8 phút", "1) 10 langkah lengkap · 8 mnt"),
                q("② 節奏四卡 10 分", "2) Rhythm cards · 10 min", "2) Bốn thẻ nhịp · 10 phút", "2) Kartu irama · 10 mnt"),
                q("③ 共讀 8–10 分", "3) Shared reading · 8–10 min", "3) Đọc chung · 8–10 phút", "3) Baca bersama · 8–10 mnt"),
                q("④ 差遣對照 5 分", "4) Sending map · 5 min", "4) Đối chiếu sai phái · 5 phút", "4) Peta pengutusan · 5 mnt"),
                q("⑤ 結業接力＋內屋小卡 8 分", "5) Graduation + closet card · 8 min", "5) Tốt nghiệp + thẻ phòng · 8 phút", "5) Kelulusan + kartu kamar · 8 mnt"),
            ],
            "worship_notes": q("本課對應差遣。不打卡排名。依所屬教會程序。", "Maps to sending. No ranking check-in. Follow your church.", "Ứng sai phái. Không chấm công xếp hạng. Theo hội thánh.", "Sejajar pengutusan. Tanpa absen peringkat. Ikuti gereja."),
            "props": [q("10 步提示卡", "10-step cue cards", "Thẻ gợi 10 bước", "Kartu isyarat 10 langkah")],
            "sticking_points": [
                {"q": q("卡點 A：公開檢查禱告次數。", "Point A: public counting of prayer times.", "Điểm A: kiểm công khai số lần cầu.", "Kendala A: menghitung kali doa secara publik."), "a": q("立即停止；改為自願分享一句感謝。", "Stop at once; invite one voluntary thanks instead.", "Dừng ngay; mời một lời tạ ơn tự nguyện.", "Hentikan segera; undang satu syukur sukarela.")},
                {"q": q("卡點 B：把未蒙應允說成有罪。", "Point B: blaming unanswered prayer on sin.", "Điểm B: đổ không đáp vì có tội.", "Kendala B: menyalahkan doa tak terjawab pada dosa."), "a": q("溫柔帶回：神可說不或等；不怪罪人。", "Gently return: God may say no or wait; do not blame the sufferer.", "Nhẹ đưa về: Chúa có thể nói không hoặc đợi; đừng trách người khổ.", "Kembalikan lembut: Allah boleh berkata tidak atau tunggu; jangan menyalahkan yang menderita.")},
            ],
            "excuses": [
                {"q": q("1. 我沒時間做 10 步。", "1. I have no time for 10 steps.", "1. Tôi không có giờ làm 10 bước.", "1. Aku tidak punya waktu untuk 10 langkah."), "a": q("大約兩分鐘；5 分鐘快餐也可以。", "About two minutes; a 5-minute snack also works.", "Khoảng hai phút; bữa 5 phút cũng được.", "Sekitar dua menit; snack 5 menit juga bisa.")},
                {"q": q("2. 漏了就沒資格再禱告。", "2. If I miss I am not qualified to pray again.", "2. Lỡ thì không đủ tư cách cầu nữa.", "2. Jika terlewat, aku tidak layak berdoa lagi."), "a": q("明天回來就好；父不是在打卡。", "Come back tomorrow; Father is not running a time clock.", "Ngày mai trở lại; Cha không chấm công.", "Kembali besok; Bapa tidak sedang absen.")},
            ],
            "do_not_use_redbox": q("🛡️ 刻意不採用：① 時數排名；② 未蒙應允＝信心不夠／有罪；③ 強迫禁食不喝水；④ 攔人進入 T3。", "🛡️ Do Not Use: (1) hour rankings; (2) unanswered = weak faith/sin; (3) forced dry fasts; (4) blocking people from T3.", "🛡️ Không dùng: (1) xếp hạng giờ; (2) không đáp = đức tin yếu/tội; (3) ép kiêng không uống nước; (4) chặn người vào T3.", "🛡️ Jangan: (1) peringkat jam; (2) tak terjawab = iman lemah/dosa; (3) puasa kering dipaksa; (4) menghalangi orang masuk T3."),
            **safety_appendix_common(),
            "child_lead": q("兒童：清晨故事→10 步一遍→漏了明天回來。", "Kids: dawn story → one 10-step pass → if missed, come back tomorrow.", "Thiếu nhi: chuyện bình minh → một lượt 10 bước → lỡ thì ngày mai trở lại.", "Anak: cerita fajar → satu kali 10 langkah → jika terlewat, kembali besok."),
        },
    }
    write_pack(UNIT_ID, pack)


if __name__ == "__main__":
    main()
