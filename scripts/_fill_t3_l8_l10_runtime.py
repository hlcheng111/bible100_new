# -*- coding: utf-8 -*-
"""Emit T3 L8–L10 packs + reading_i18n (compact runtime).

Run: python scripts/_fill_t3_l8_l10_runtime.py
Note: L10 third memory key uses 62:4:4 (約壹 4:4); Jude 3 not yet in canon.
"""
from __future__ import annotations

import html as _html

from _fill_t3_l5_l7_runtime import _base_advance, _base_appendix, _compact_child
from _t3_creed_common import (
    base_pack_shell,
    load_canon_verses,
    q,
    scripture_from_key,
    write_pack,
    write_reading_i18n,
)


def _vt(verses, k, f):
    return _html.escape(verses[k][f], quote=False)


def _vr(verses, k, lg):
    return _html.escape(verses[k]["ref"][lg], quote=False)


# ---------- L8 Communion + Forgiveness ----------
def build_l8(verses):
    unit = "T4-T3-L8"
    keys = ("62:1:3", "58:10:24-25", "19:103:12")
    pack = base_pack_shell(
        unit_id=unit,
        title=q("聖徒相通＋罪得赦免", "Communion of Saints & Forgiveness of Sins", "Sự thông công thánh đồ + tội được tha", "Persekutuan orang kudus & pengampunan dosa"),
        hero="assets/t3/T4-T3-L8_hero_notext.webp",
        child="assets/t3/kids/T4-T3-L8_child_story.webp",
        gallery=["../../images/t4/t3/v3/v3_s011_gestures_3.jpg"],
        scripture_primary=scripture_from_key(verses, "62:1:3"),
        memory_keys=list(keys),
        can_do=q(
            "能在位置 4 做出第 18–19 步，說出相通＋赦免，並為一位弟兄姊妹代禱、真心說平安。",
            "At Position 4 do Steps 18–19; name communion + forgiveness; pray for one person and speak peace.",
            "Tại Vị trí 4 làm Bước 18–19; nêu thông công + tha thứ; cầu cho một người và nói bình an.",
            "Di Posisi 4 lakukan Langkah 18–19; sebut persekutuan + pengampunan; doakan satu orang dan ucapkan damai.",
        ),
        hymn_refs=[q("《奇妙的恩典》", "Amazing Grace", "Ân Điển Lạ Lùng", "Anugerah Ajaib")],
        rag_boundary=q(
            "不逼迫受害者立刻原諒或回到危險關係；相通不是窺探；罪疚纏身者溫柔指向詩 103:12。",
            "Do not force victims to forgive instantly or return to danger; communion is not voyeurism; gently point the guilt-bound to Ps 103:12.",
            "Không ép nạn nhân tha ngay hoặc trở lại nguy hiểm; thông công không phải dò xét; dịu dàng chỉ người bị tội lỗi dày vò đến Thi 103:12.",
            "Jangan paksa korban mengampuni segera atau kembali ke bahaya; persekutuan bukan mengintai; arahkan yang terbelit rasa bersalah ke Mzm 103:12.",
        ),
    )
    pack["slides"] = [
        {"slide_no": 1, "layout": "hero", "title": q("位置 4：相通＋赦免", "Position 4: Communion + Forgiveness", "Vị trí 4: Thông công + Tha thứ", "Posisi 4: Persekutuan + Pengampunan"),
         "bullets": {"zh-Hant": ["第 18 步扶持", "第 19 步甩開"], "en": ["Step 18 support", "Step 19 release"], "vi": ["Bước 18 nâng đỡ", "Bước 19 buông"], "id": ["Langkah 18 menopang", "Langkah 19 melepaskan"]},
         "speaker_note": q("約壹 1:3。", "1 John 1:3.", "1 Giăng 1:3.", "1Yoh 1:3.")},
        {"slide_no": 2, "layout": "content", "title": q("縱橫十字架", "Vertical & horizontal cross", "Thập tự dọc ngang", "Salib vertikal & horizontal"),
         "bullets": {"zh-Hant": ["與神相交", "彼此相交"], "en": ["With God", "With one another"], "vi": ["Với Chúa", "Với nhau"], "id": ["Dengan Allah", "Dengan sesama"]},
         "speaker_note": q("來 10:24–25。", "Heb 10:24–25.", "Hê 10:24–25.", "Ibr 10:24–25.")},
        {"slide_no": 3, "layout": "content", "title": q("主日：認罪＋問安", "Sunday: confession + peace", "Chúa Nhật: xưng tội + bình an", "Minggu: pengakuan + damai"),
         "bullets": {"zh-Hant": ["赦罪宣告", "彼此說平安"], "en": ["Assurance of pardon", "Pass the peace"], "vi": ["Công bố tha tội", "Chào bình an"], "id": ["Jaminan pengampunan", "Salam damai"]},
         "speaker_note": q("依所屬教會程序。", "Follow your church order.", "Theo Hội Thánh bạn.", "Ikuti tata gereja.")},
        {"slide_no": 4, "layout": "content", "title": q("東離西有多遠", "As far as east from west", "Đông xa tây bao nhiêu", "Sejauh timur dari barat"),
         "bullets": {"zh-Hant": ["恩典釋放", "不是罪疚捆綁"], "en": ["Grace frees", "Not guilt bondage"], "vi": ["Ân điển giải phóng", "Không bị tội lỗi trói"], "id": ["Anugerah membebaskan", "Bukan belenggu rasa bersalah"]},
         "speaker_note": q("詩 103:12。", "Ps 103:12.", "Thi 103:12.", "Mzm 103:12.")},
        {"slide_no": 5, "layout": "content", "title": q("牧養界線", "Pastoral boundaries", "Ranh giới chăn bầy", "Batas pastoral"),
         "bullets": {"zh-Hant": ["饒恕≠硬吞傷痛", "不窺探不施壓"], "en": ["Forgive ≠ swallow harm", "No probing / pressure"], "vi": ["Tha ≠ nuốt tổn thương", "Không dò xét／ép"], "id": ["Ampuni ≠ menelan luka", "Tanpa mengorek / tekanan"]},
         "speaker_note": q("先接住，再轉介。", "Receive first, then refer.", "Đón trước, rồi chuyển tuyến.", "Terima dulu, lalu rujuk.")},
    ]
    pack["flashcards"] = [
        {"id": "t3l8-fc-1", "verse_key": "62:1:3",
         "front": q("相通最核心是什麼？", "What is the heart of communion?", "Trọng tâm của thông công là gì?", "Apa inti persekutuan?"),
         "back": q("與父並祂兒子相交，也彼此相交（約壹 1:3）。", "Fellowship with the Father and His Son, and with one another (1 John 1:3).", "Tương giao với Cha và Con Ngài, cũng với nhau (1 Giăng 1:3).", "Persekutuan dengan Bapa dan Anak-Nya, juga satu sama lain (1Yoh 1:3).")},
        {"id": "t3l8-fc-2", "verse_key": "58:10:24-25",
         "front": q("彼此相顧要我們做什麼？", "What does mutual care ask of us?", "Nhau chăm sóc đòi hỏi gì?", "Apa yang diminta saling peduli?"),
         "back": q("激發愛心、勉勵行善、不可停止聚會（來 10:24–25）。", "Stir love and good works; do not forsake assembling (Heb 10:24–25).", "Khuyến khích yêu thương và việc lành; đừng bỏ nhóm lại (Hê 10:24–25).", "Dorong kasih dan perbuatan baik; jangan tinggalkan pertemuan (Ibr 10:24–25).")},
        {"id": "t3l8-fc-3", "verse_key": "19:103:12",
         "front": q("神的赦免有多徹底？", "How complete is God's forgiveness?", "Sự tha thứ của Chúa triệt để đến đâu?", "Seberapa tuntas pengampunan Allah?"),
         "back": q("東離西有多遠，祂叫過犯離我們也有多遠（詩 103:12）。", "As far as the east is from the west, so far has He removed our transgressions (Ps 103:12).", "Đông xa tây bao nhiêu, Ngài đem sự vi phạm xa chúng ta bấy nhiêu (Thi 103:12).", "Sejauh timur dari barat, demikian Dia menjauhkan pelanggaran kita (Mzm 103:12).")},
    ]
    pack["quiz"] = [
        {"id": "t3l8-q1", "verse_key": "62:1:3",
         "question": q("「聖徒相通」最正確的理解？", "Best understanding of 'communion of saints'?", "Hiểu đúng nhất về 'thông công thánh đồ'?", "Pengertian terbaik 'persekutuan orang kudus'?"),
         "options": {"zh-Hant": ["被神分別的人彼此扶持，並與父和子相交", "只有特別完美的靈修高手才算聖徒", "相通就是必須公開所有隱私", "相通只限線上點讚不需見面"], "en": ["God's set-apart people support one another and share life with Father and Son", "Only elite spiritual athletes count as saints", "Communion means mandatory total privacy dump", "Online likes without gathering are enough"], "vi": ["Người được Chúa biệt riêng nâng đỡ nhau và tương giao với Cha và Con", "Chỉ cao thủ thuộc linh mới là thánh đồ", "Thông công = bắt buộc khoe hết chuyện riêng", "Chỉ like online, không cần nhóm lại"], "id": ["Orang yang dikuduskan saling menopang dan bersekutu dengan Bapa dan Anak", "Hanya atlet rohani elite yang kudus", "Persekutuan = wajib curhat semua rahasia", "Cukup like online tanpa berkumpul"]},
         "answer_index": 0, "explanation": q("約壹 1:3；聖徒＝屬神的人。", "1 John 1:3; saints = God's people.", "1 Giăng 1:3; thánh đồ = người thuộc Chúa.", "1Yoh 1:3; orang kudus = milik Allah.")},
        {"id": "t3l8-q2", "verse_key": "19:103:12",
         "question": q("罪得赦免後，最不該做什麼？", "After forgiveness, what should we NOT do?", "Sau khi được tha, KHÔNG nên làm gì?", "Setelah diampuni, apa yang TIDAK boleh?"),
         "options": {"zh-Hant": ["繼續用罪疚感自我定罪、不信神的話", "安靜認罪後相信神已赦免", "為別人代禱", "真心向人說平安"], "en": ["Keep self-condemning and distrust God's word", "Confess quietly then trust His pardon", "Intercede for others", "Speak peace sincerely"], "vi": ["Tiếp tục tự kết tội và không tin lời Chúa", "Xưng tội yên lặng rồi tin Ngài đã tha", "Cầu thay cho người khác", "Thật lòng nói bình an"], "id": ["Terus menghukum diri dan tidak percaya firman", "Mengaku diam-diam lalu percaya pengampunan-Nya", "Mendoakan orang lain", "Mengucapkan damai dengan tulus"]},
         "answer_index": 0, "explanation": q("詩 103:12：赦免是釋放。", "Ps 103:12: pardon frees.", "Thi 103:12: tha thứ giải phóng.", "Mzm 103:12: pengampunan membebaskan.")},
        {"id": "t3l8-q3", "verse_key": "58:10:24-25",
         "question": q("面對受過傷的人談饒恕，最該先？", "When wounded people hear 'forgive', first step?", "Với người từng tổn thương nghe 'tha thứ', việc đầu?", "Bagi yang terluka mendengar 'ampuni', langkah pertama?"),
         "options": {"zh-Hant": ["先接住；不逼立刻原諒或回到危險關係", "立刻要求公開原諒", "說不原諒就不屬靈", "追問細節當作小組娛樂"], "en": ["Receive first; never force instant forgiveness or unsafe return", "Demand public forgiveness now", "Say unforgiveness proves unspirituality", "Probe details for group entertainment"], "vi": ["Đón nhận trước; không ép tha ngay hoặc trở lại nguy hiểm", "Ép tha công khai ngay", "Bảo không tha là không thuộc linh", "Gặng hỏi chi tiết để giải trí nhóm"], "id": ["Terima dulu; jangan paksa ampunan instan atau kembali berbahaya", "Paksa ampunan publik sekarang", "Katakan tidak mengampuni = tidak rohani", "Mengorek detail untuk hiburan kelompok"]},
         "answer_index": 0, "explanation": q("饒恕是釋放，不是壓迫。", "Forgiveness frees; it does not oppress.", "Tha thứ giải phóng, không áp bức.", "Pengampunan membebaskan, bukan menindas.")},
    ]
    pack["proto_content"] = {
        "communion_desk": {
            "intro": q("點選相通／赦免：我被接進群體，也被接進饒恕。", "Tap communion / forgiveness: received into community and into pardon.", "Chạm thông công／tha thứ: được tiếp nhận vào cộng đồng và vào sự tha.", "Ketuk persekutuan / pengampunan: diterima ke komunitas dan ke pengampunan."),
            "positions": [
                {"id": "commune", "icon": "🤝", "badge": q("相通", "Communion", "Thông công", "Persekutuan"),
                 "label": q("第 18 步：彼此扶持", "Step 18: support one another", "Bước 18: nâng đỡ nhau", "Langkah 18: saling menopang"),
                 "creed": q("聖徒＝屬神的人；相通＝與神相交＋彼此相交。", "Saints = God's people; communion = with God and with one another.", "Thánh đồ = người thuộc Chúa; thông công = với Chúa + với nhau.", "Orang kudus = milik Allah; persekutuan = dengan Allah + sesama."),
                 "steps": q("拍胸 → 伸出雙肘彼此扶著左右移動。", "Heart → elbows linked, gently sway.", "Ngực → khuỷu tay chống đỡ, lay nhẹ.", "Dada → siku saling menopang, bergoyang lembut."),
                 "worship": q("主日彼此問安＝一家人。", "Sunday peace greeting = family.", "Chào bình an Chúa Nhật = gia đình.", "Salam damai Minggu = keluarga."),
                 "join": q("這週問一人：「我可以為你禱告什麼？」", "Ask one person this week: 'How can I pray for you?'", "Tuần này hỏi một người: 'Tôi có thể cầu nguyện gì cho bạn?'", "Minggu ini tanya satu orang: 'Apa yang bisa kudokan untukmu?'")},
                {"id": "forgive", "icon": "🕊️", "badge": q("赦免", "Forgiveness", "Tha thứ", "Pengampunan"),
                 "label": q("第 19 步：用力甩開", "Step 19: shake free", "Bước 19: buông mạnh", "Langkah 19: lepaskan kuat"),
                 "creed": q("東離西有多遠，過犯離我們也有多遠。", "As far as east from west, so far our sins removed.", "Đông xa tây bao nhiêu, tội xa chúng ta bấy nhiêu.", "Sejauh timur dari barat, demikian dosa dijauhkan."),
                 "steps": q("拍胸 → 兩手互勾像被困 → 用力甩開。", "Heart → hands locked as if bound → shake free.", "Ngực → hai tay móc như bị trói → buông mạnh.", "Dada → tangan terkunci seperti terikat → lepaskan kuat."),
                 "worship": q("認罪後相信赦罪宣告。", "After confession, trust the assurance of pardon.", "Sau xưng tội, tin lời công bố tha tội.", "Setelah mengaku, percaya jaminan pengampunan."),
                 "join": q("認了罪，就信神的話：已經赦免。", "After confessing, trust His word: already forgiven.", "Đã xưng, hãy tin lời Ngài: đã được tha.", "Setelah mengaku, percaya firman-Nya: sudah diampuni.")},
                {"id": "care", "icon": "💛", "badge": q("界線", "Boundary", "Ranh giới", "Batas"),
                 "label": q("饒恕≠危險和好", "Forgive ≠ unsafe reunion", "Tha ≠ hòa giải nguy hiểm", "Ampuni ≠ rekonsiliasi berbahaya"),
                 "creed": q("饒恕把報復交給神；和好需要悔改與安全。", "Forgiveness leaves vengeance to God; reconciliation needs repentance and safety.", "Tha thứ giao sự báo thù cho Chúa; hòa giải cần ăn năn và an toàn.", "Pengampunan menyerahkan pembalasan kepada Allah; rekonsiliasi butuh pertobatan dan keamanan."),
                 "steps": q("不逼受害者硬吞傷痛。", "Never force victims to swallow harm.", "Không ép nạn nhân nuốt tổn thương.", "Jangan paksa korban menelan luka."),
                 "worship": q("代禱要保密、安全。", "Intercession needs confidentiality and safety.", "Cầu thay cần bảo mật và an toàn.", "Doa syafaat perlu kerahasiaan dan keamanan."),
                 "join": q("「我先聽」也是參與相通。", "'I will listen first' is also communion.", "'Tôi nghe trước' cũng là thông công.", "'Aku dengar dulu' juga persekutuan.")},
            ],
            "care_note": q("💛 不逼立刻原諒；不窺探；罪疚纏身者一起讀詩 103:12。", "💛 No forced instant forgiveness; no probing; read Ps 103:12 with the guilt-bound.", "💛 Không ép tha ngay; không dò xét; đọc Thi 103:12 với người bị tội lỗi dày vò.", "💛 Tanpa ampunan dipaksa; tanpa mengorek; baca Mzm 103:12 bersama yang terbelit rasa bersalah."),
        },
        "hero_lead": q("位置 4 深練第 18–19 步：我被接進群體，也被接進饒恕。", "Position 4 · Steps 18–19: received into community and into forgiveness.", "Vị trí 4 · Bước 18–19: được tiếp nhận vào cộng đồng và vào sự tha thứ.", "Posisi 4 · Langkah 18–19: diterima ke komunitas dan ke pengampunan."),
        "worship_bridge": q("⛪ 主日對應：認罪／赦罪宣告、彼此問安、代禱。（依所屬教會程序）", "⛪ Sunday: confession / assurance, passing the peace, intercession. (Follow your church.)", "⛪ Chúa Nhật: xưng tội／công bố tha, chào bình an, cầu thay. (Theo Hội Thánh.)", "⛪ Minggu: pengakuan / jaminan, salam damai, syafaat. (Ikuti gereja.)"),
        "take_home": q("相通＋赦免：彼此扶持，罪得釋放。", "Communion + forgiveness: support one another; sins released.", "Thông công + tha thứ: nâng đỡ nhau; tội được giải phóng.", "Persekutuan + pengampunan: saling menopang; dosa dilepaskan."),
        "micro_theater": q("🤝 第 18 步扶肘 → 第 19 步甩開 → 說「平安」。", "🤝 Step 18 link elbows → Step 19 shake free → say 'Peace'.", "🤝 Bước 18 chống khuỷu → Bước 19 buông → nói 'Bình an'.", "🤝 Langkah 18 tautkan siku → Langkah 19 lepaskan → ucapkan 'Damai'."),
        "one_action": q("這週問一人「我可以為你禱告什麼？」並真的禱告；主日真心說一次平安。", "Ask one person how to pray and really pray; speak peace once on Sunday.", "Tuần này hỏi một người điều cầu nguyện và thật sự cầu; Chúa Nhật nói bình an một lần.", "Minggu ini tanya satu orang apa didoakan dan benar berdoa; ucapkan damai sekali di Minggu."),
        "prayer_std": q("天父，謝謝你先接納、先饒恕我們。教我們彼此扶持、活在赦免裡，也保護受傷的人。阿們。", "Father, thank You for receiving and forgiving us first. Teach us to support one another in pardon, and protect the wounded. Amen.", "Lạy Cha, cảm tạ Ngài đã tiếp nhận và tha chúng con trước. Xin dạy chúng con nâng đỡ nhau trong sự tha, và bảo vệ người tổn thương. A-men.", "Bapa, terima kasih Engkau menerima dan mengampuni kami lebih dulu. Ajar kami saling menopang dalam pengampunan, dan lindungilah yang terluka. Amin."),
        "prayer_short": q("主啊，謝謝你赦免我；教我扶持別人。阿們。", "Lord, thank You for forgiving me; teach me to support others. Amen.", "Lạy Chúa, cảm tạ Ngài tha con; xin dạy con nâng đỡ người khác. A-men.", "Tuhan, terima kasih Engkau mengampuniku; ajar aku menopang orang lain. Amin."),
        "forgive_cards": {
            "intro": q("點卡翻面：相通・赦免・平安・界線：", "Tap to flip: communion · forgiveness · peace · boundary:", "Chạm lật: thông công · tha · bình an · ranh giới:", "Ketuk balik: persekutuan · pengampunan · damai · batas:"),
            "items": [
                {"id": "k1", "front": q("🤝 相通", "🤝 Communion", "🤝 Thông công", "🤝 Persekutuan"),
                 "back": q("與父並子相交，也彼此相交（約壹 1:3）。", "With Father and Son, and with one another (1 John 1:3).", "Với Cha và Con, cũng với nhau (1 Giăng 1:3).", "Dengan Bapa dan Anak, juga sesama (1Yoh 1:3).")},
                {"id": "k2", "front": q("🕊️ 赦免", "🕊️ Forgiveness", "🕊️ Tha thứ", "🕊️ Pengampunan"),
                 "back": q("東離西有多遠（詩 103:12）。", "As far as east from west (Ps 103:12).", "Đông xa tây bao nhiêu (Thi 103:12).", "Sejauh timur dari barat (Mzm 103:12).")},
                {"id": "k3", "front": q("☮️ 平安", "☮️ Peace", "☮️ Bình an", "☮️ Damai"),
                 "back": q("真心看著對方說「平安」。", "Look them in the eye and say 'Peace'.", "Nhìn thẳng và nói 'Bình an'.", "Tatap mata dan ucapkan 'Damai'.")},
                {"id": "k4", "front": q("🛡️ 界線", "🛡️ Boundary", "🛡️ Ranh giới", "🛡️ Batas"),
                 "back": q("饒恕≠必須回到危險關係。", "Forgiveness ≠ required return to danger.", "Tha thứ ≠ bắt buộc trở lại nguy hiểm.", "Pengampunan ≠ wajib kembali ke bahaya.")},
            ],
            "care_note": q("💛 相通不是窺探；「我先聽」也算參與。", "💛 Communion is not probing; 'I listen first' counts.", "💛 Thông công không phải dò xét; 'tôi nghe trước' cũng là tham gia.", "💛 Persekutuan bukan mengorek; 'aku dengar dulu' tetap ikut."),
        },
        "confess_card": {
            "storage_key": "b100_t3_l8_note",
            "title": q("🌿 相通＋赦免小卡", "🌿 Communion + Forgiveness Card", "🌿 Thẻ Thông công + Tha thứ", "🌿 Kartu Persekutuan + Pengampunan"),
            "prompt": q("寫下要代禱的人，或一件要交給神、用力甩開的事：", "Name someone to pray for, or one thing to release to God:", "Ghi người cần cầu thay, hoặc việc cần buông cho Chúa:", "Tuliskan orang untuk didoakan, atau satu hal dilepaskan kepada Allah:"),
            "placeholder": q("主啊，我為＿＿禱告；謝謝你赦免＿＿。", "Lord, I pray for ___; thank You for forgiving ___.", "Lạy Chúa, con cầu cho ___; cảm tạ Ngài tha ___.", "Tuhan, aku berdoa bagi ___; terima kasih Engkau mengampuni ___."),
            "save_hint": q("只保存在你的本機瀏覽器，不會上傳。", "Saved only locally; never uploaded.", "Chỉ lưu cục bộ; không tải lên.", "Hanya tersimpan lokal; tidak diunggah."),
            "care_note": q("祂叫過犯離我們有多遠。", "He removes our transgressions far away.", "Ngài đem sự vi phạm xa chúng ta.", "Dia menjauhkan pelanggaran kita."),
        },
        "action48": {
            "storage_key": "b100_t3_l8_action48",
            "label": q("48 小時行動打卡", "48-hour action check-in", "Đánh dấu hành động 48 giờ", "Centang aksi 48 jam"),
            "done": q("已完成：代禱＋說平安！", "Done: prayed + spoke peace!", "Đã xong: cầu thay + nói bình an!", "Selesai: syafaat + ucapkan damai!"),
            "todo": q("尚未打卡——為一人禱告並說一次平安即可", "Not yet—pray for one and speak peace once", "Chưa—cầu cho một người và nói bình an một lần", "Belum—doakan satu orang dan ucapkan damai sekali"),
        },
        "highlight_cards": [
            {"title": q("相通", "Communion", "Thông công", "Persekutuan"), "body": q("與神相交，也彼此扶持。", "With God and supporting one another.", "Với Chúa và nâng đỡ nhau.", "Dengan Allah dan saling menopang.")},
            {"title": q("赦免", "Forgiveness", "Tha thứ", "Pengampunan"), "body": q("東離西有多遠。", "As far as east from west.", "Đông xa tây bao nhiêu.", "Sejauh timur dari barat.")},
            {"title": q("界線", "Boundary", "Ranh giới", "Batas"), "body": q("饒恕是釋放，不是壓迫。", "Forgiveness frees; it does not oppress.", "Tha thứ giải phóng, không áp bức.", "Pengampunan membebaskan, bukan menindas.")},
        ],
        "gestures": [
            {"step": 18, "title": q("第 18 步｜聖徒相通", "Step 18 · Communion of Saints", "Bước 18 · Thông công thánh đồ", "Langkah 18 · Persekutuan orang kudus"),
             "cue": q("拍胸＋雙肘相扶左右移動", "Heart + elbows linked, sway", "Ngực + khuỷu chống đỡ, lay", "Dada + siku saling menopang, bergoyang"),
             "verse_ref": "1 John 1:3", "desc": q("彼此提攜支持。", "Support and carry one another.", "Nâng đỡ và dìu dắt nhau.", "Saling menopang dan menguatkan.")},
            {"step": 19, "title": q("第 19 步｜罪得赦免", "Step 19 · Forgiveness of Sins", "Bước 19 · Tội được tha", "Langkah 19 · Pengampunan dosa"),
             "cue": q("拍胸＋雙手互勾再用力甩開", "Heart + locked hands then shake free", "Ngực + móc tay rồi buông mạnh", "Dada + tangan terkunci lalu lepaskan kuat"),
             "verse_ref": "Ps 103:12", "desc": q("罪得赦免、得釋放。", "Sins forgiven and released.", "Tội được tha và giải phóng.", "Dosa diampuni dan dilepaskan.")},
        ],
        "child": _compact_child(
            "今天為一位朋友禱告，並說一次「平安」。",
            "Pray for one friend today and say 'Peace' once.",
            "Hôm nay cầu cho một bạn và nói 'Bình an' một lần.",
            "Hari ini doakan satu sahabat dan ucapkan 'Damai' sekali.",
        ),
        "advance": {
            **_base_advance(),
            "tensions": [
                {"title": q("① 恩典釋放 vs 罪疚感", "1. Freedom of grace vs lingering guilt", "1. Ân điển giải phóng vs mặc cảm", "1. Kebebasan anugerah vs rasa bersalah"),
                 "body": q("認了罪就要信神的話；不要一直自我定罪。", "After confession, trust God's word; do not keep self-condemning.", "Đã xưng thì tin lời Chúa; đừng mãi tự kết tội.", "Setelah mengaku, percaya firman; jangan terus menghukum diri.")},
                {"title": q("② 饒恕 vs 和好", "2. Forgiveness vs reconciliation", "2. Tha thứ vs hòa giải", "2. Pengampunan vs rekonsiliasi"),
                 "body": q("饒恕把報復交給神；和好需要悔改與安全，不逼受害者。", "Forgiveness leaves vengeance to God; reconciliation needs repentance and safety—never force victims.", "Tha giao báo thù cho Chúa; hòa giải cần ăn năn và an toàn—không ép nạn nhân.", "Pengampunan menyerahkan pembalasan kepada Allah; rekonsiliasi butuh pertobatan dan keamanan—jangan paksa korban.")},
            ],
        },
        "appendix": _base_appendix(
            [
                q("① 位置 4＋第 18–19 步（8 分）", "1) Position 4 + Steps 18–19 (8 min)", "1) Vị trí 4 + Bước 18–19 (8 phút)", "1) Posisi 4 + Langkah 18–19 (8 mnt)"),
                q("② 相通赦免台＋翻卡（10 分）", "2) Communion desk + flip cards (10 min)", "2) Bàn thông công-tha + thẻ lật (10 phút)", "2) Meja persekutuan-ampun + kartu (10 mnt)"),
                q("③ 共讀＋主日問安對照（8 分）", "3) Reading + Sunday peace link (8 min)", "3) Đọc + đối chiếu chào bình an (8 phút)", "3) Baca + tautan salam damai (8 mnt)"),
                q("④ 代禱行動＋禱告（7 分）", "4) Intercession action + prayer (7 min)", "4) Hành động cầu thay + cầu nguyện (7 phút)", "4) Aksi syafaat + doa (7 mnt)"),
            ],
            q("🛡️ 不逼立刻原諒；不窺探隱私；不把罪疚當屬靈；危機訊號立刻轉介。", "🛡️ No forced instant forgiveness; no privacy probing; do not spiritualize guilt; refer crisis signals at once.", "🛡️ Không ép tha ngay; không dò xét riêng tư; không thần thánh hóa mặc cảm; tín hiệu khủng hoảng chuyển tuyến ngay.", "🛡️ Tanpa ampunan dipaksa; tanpa mengorek privasi; jangan menguduskan rasa bersalah; rujuk sinyal krisis segera."),
        ),
    }
    en = f"""<h2>Communion of Saints &amp; Forgiveness of Sins / L8 Communion &middot; Lesson 8 of 10</h2>
<section class="b100r-sec tone-plain"><h3>1. Opening: Received into Community and Forgiveness</h3>
<p>Still at <strong>Position 4</strong>, we practice <strong>Steps 18–19</strong>: communion and forgiveness. One line: <strong>I am received into community and into forgiveness.</strong></p>
<blockquote class="b100r-verse">I believe in the communion of saints; the forgiveness of sins.</blockquote>
</section>
<section class="b100r-sec tone-worship"><h3>2. To Confess Is to Worship</h3>
<p>Confession, assurance of pardon, passing the peace, and intercession. Follow your church's order.</p>
</section>
<section class="b100r-sec tone-word"><h3>3. Scripture &amp; Faith Context</h3>
<p>{_vr(verses,"62:1:3","en")} — "{_vt(verses,"62:1:3","kjv")}". {_vr(verses,"58:10:24-25","en")} — "{_vt(verses,"58:10:24-25","kjv")}". {_vr(verses,"19:103:12","en")} — "{_vt(verses,"19:103:12","kjv")}".</p>
<ol><li>Grace frees; do not live in self-condemnation.</li><li>Forgiveness is not forced unsafe reunion.</li></ol>
</section>
<section class="b100r-sec tone-walk"><h3>4. First Steps</h3>
<ul><li>Ask one person: How can I pray for you?</li><li>On Sunday, speak peace sincerely once.</li></ul>
</section>
<section class="b100r-sec tone-plain"><h3>5. Source Highlights</h3>
<ul><li>Vertical fellowship with God; horizontal care for one another.</li></ul>
<h4>Memory Verses (KJV)</h4>
<blockquote class="b100r-verse">"{_vt(verses,"62:1:3","kjv")}" ({_vr(verses,"62:1:3","en")})</blockquote>
<blockquote class="b100r-verse">"{_vt(verses,"58:10:24-25","kjv")}" ({_vr(verses,"58:10:24-25","en")})</blockquote>
<blockquote class="b100r-verse">"{_vt(verses,"19:103:12","kjv")}" ({_vr(verses,"19:103:12","en")})</blockquote>
</section>
<section class="b100r-sec tone-care"><h3>6. Pastoral Care</h3>
<ul><li>Do not force victims to forgive instantly or return to danger.</li><li>Communion is not voyeurism.</li><li>Heavy disclosures: receive, do not probe, refer.</li></ul>
</section>"""
    vi = f"""<h2>Thông công thánh đồ + Tội được tha / L8 Thông công &middot; Bài 8 / 10</h2>
<section class="b100r-sec tone-plain"><h3>1. Mở đầu: Được tiếp nhận vào cộng đồng và sự tha</h3>
<p>Vẫn ở <strong>Vị trí 4</strong>, tập <strong>Bước 18–19</strong>. Một câu: <strong>Tôi được tiếp nhận vào cộng đồng và vào sự tha thứ.</strong></p>
<blockquote class="b100r-verse">Tôi tin sự thông công của các thánh đồ; tội lỗi được tha.</blockquote>
</section>
<section class="b100r-sec tone-worship"><h3>2. Xưng tín là thờ phượng</h3>
<p>Xưng tội, công bố tha tội, chào bình an, cầu thay. Theo Hội Thánh bạn.</p>
</section>
<section class="b100r-sec tone-word"><h3>3. Kinh Thánh &amp; Bối cảnh</h3>
<p>{_vr(verses,"62:1:3","vi")} — "{_vt(verses,"62:1:3","vi1934")}". {_vr(verses,"58:10:24-25","vi")} — "{_vt(verses,"58:10:24-25","vi1934")}". {_vr(verses,"19:103:12","vi")} — "{_vt(verses,"19:103:12","vi1934")}".</p>
<ol><li>Ân điển giải phóng; đừng sống trong tự kết tội.</li><li>Tha thứ không phải ép trở lại nguy hiểm.</li></ol>
</section>
<section class="b100r-sec tone-walk"><h3>4. Tân tín hữu bước đi</h3>
<ul><li>Hỏi một người: Tôi có thể cầu nguyện gì cho bạn?</li><li>Chúa Nhật thật lòng nói bình an một lần.</li></ul>
</section>
<section class="b100r-sec tone-plain"><h3>5. Trọng tâm giáo trình gốc</h3>
<ul><li>Tương giao dọc với Chúa; ngang với nhau.</li></ul>
<h4>Câu gốc (VI 1934)</h4>
<blockquote class="b100r-verse">"{_vt(verses,"62:1:3","vi1934")}" ({_vr(verses,"62:1:3","vi")})</blockquote>
<blockquote class="b100r-verse">"{_vt(verses,"58:10:24-25","vi1934")}" ({_vr(verses,"58:10:24-25","vi")})</blockquote>
<blockquote class="b100r-verse">"{_vt(verses,"19:103:12","vi1934")}" ({_vr(verses,"19:103:12","vi")})</blockquote>
</section>
<section class="b100r-sec tone-care"><h3>6. Nhắc nhở chăn bầy</h3>
<ul><li>Không ép nạn nhân tha ngay hoặc trở lại nguy hiểm.</li><li>Thông công không phải dò xét.</li><li>Chia sẻ nặng: đón nhận, không gặng hỏi, chuyển tuyến.</li></ul>
</section>"""
    id_ = f"""<h2>Persekutuan Orang Kudus &amp; Pengampunan Dosa / L8 Persekutuan &middot; Pelajaran 8 dari 10</h2>
<section class="b100r-sec tone-plain"><h3>1. Pembuka: Diterima ke Komunitas dan Pengampunan</h3>
<p>Masih di <strong>Posisi 4</strong>, kita melatih <strong>Langkah 18–19</strong>. Satu kalimat: <strong>Aku diterima ke komunitas dan ke pengampunan.</strong></p>
<blockquote class="b100r-verse">Aku percaya kepada persekutuan orang kudus; pengampunan dosa.</blockquote>
</section>
<section class="b100r-sec tone-worship"><h3>2. Mengaku Iman adalah Menyembah</h3>
<p>Pengakuan, jaminan pengampunan, salam damai, dan syafaat. Ikuti tata gereja Anda.</p>
</section>
<section class="b100r-sec tone-word"><h3>3. Alkitab &amp; Konteks Iman</h3>
<p>{_vr(verses,"62:1:3","id")} — "{_vt(verses,"62:1:3","id_ayt")}". {_vr(verses,"58:10:24-25","id")} — "{_vt(verses,"58:10:24-25","id_ayt")}". {_vr(verses,"19:103:12","id")} — "{_vt(verses,"19:103:12","id_ayt")}".</p>
<ol><li>Anugerah membebaskan; jangan hidup dalam hukuman diri.</li><li>Pengampunan bukan paksaan kembali ke bahaya.</li></ol>
</section>
<section class="b100r-sec tone-walk"><h3>4. Langkah Awal</h3>
<ul><li>Tanya satu orang: Apa yang bisa kudokan untukmu?</li><li>Di Minggu, ucapkan damai sekali dengan tulus.</li></ul>
</section>
<section class="b100r-sec tone-plain"><h3>5. Sorotan Materi Sumber</h3>
<ul><li>Persekutuan vertikal dengan Allah; horizontal dengan sesama.</li></ul>
<h4>Ayat Hafalan (ID AYT)</h4>
<blockquote class="b100r-verse">"{_vt(verses,"62:1:3","id_ayt")}" ({_vr(verses,"62:1:3","id")})</blockquote>
<blockquote class="b100r-verse">"{_vt(verses,"58:10:24-25","id_ayt")}" ({_vr(verses,"58:10:24-25","id")})</blockquote>
<blockquote class="b100r-verse">"{_vt(verses,"19:103:12","id_ayt")}" ({_vr(verses,"19:103:12","id")})</blockquote>
</section>
<section class="b100r-sec tone-care"><h3>6. Penggembalaan</h3>
<ul><li>Jangan paksa korban mengampuni segera atau kembali ke bahaya.</li><li>Persekutuan bukan mengintai.</li><li>Cerita berat: terima, jangan mengorek, rujuk.</li></ul>
</section>"""
    write_pack(unit, pack)
    write_reading_i18n(unit, {
        "en": {"summary": "Full lesson text (quiet reading)", "meta": "~1100 words · ~7 min", "html": en},
        "vi": {"summary": "Bai doc day du", "meta": "~1000 tu · ~7 phut", "html": vi},
        "id": {"summary": "Bacaan lengkap", "meta": "~1000 kata · ~7 menit", "html": id_},
    }, expected_sections=6)


# ---------- L9 Resurrection + Eternal Life ----------
def build_l9(verses):
    unit = "T4-T3-L9"
    keys = ("43:11:25-26", "43:17:3", "66:21:4")
    pack = base_pack_shell(
        unit_id=unit,
        title=q("身體復活＋永生。阿們", "Resurrection of the Body & Life Everlasting. Amen", "Thân thể sống lại + sự sống đời đời. A-men", "Kebangkitan tubuh & hidup kekal. Amin"),
        hero="assets/t3/T4-T3-L9_hero_notext.webp",
        child="assets/t3/kids/T4-T3-L9_child_story.webp",
        gallery=["../../images/t4/t3/v3/v3_s011_gestures_3.jpg"],
        scripture_primary=scripture_from_key(verses, "43:11:25-26"),
        memory_keys=list(keys),
        can_do=q(
            "能在位置 5 做出第 20–22 步，說出身體復活＋永生＋阿們，並帶著盼望回應祝福差遣。",
            "At Position 5 do Steps 20–22; name resurrection, everlasting life, and Amen; respond to benediction with hope.",
            "Tại Vị trí 5 làm Bước 20–22; nêu sống lại, sự sống đời đời, A-men; đáp lời chúc phước bằng hy vọng.",
            "Di Posisi 5 lakukan Langkah 20–22; sebut kebangkitan, hidup kekal, dan Amin; respons berkat dengan pengharapan.",
        ),
        hymn_refs=[q("《我知救贖主活著》", "I Know That My Redeemer Lives", "Tôi Biết Đấng Cứu Chuộc Tôi Sống", "Kuhetahui Penebusku Hidup")],
        rag_boundary=q(
            "不用地獄畫面恐嚇；不在課堂判斷他人親人永恆歸宿；末世時序依所屬教會；陪伴哀傷先聽。",
            "No hell-scare tactics; do not judge others' loved ones' eternal destiny in class; end-times details follow your church; listen first in grief.",
            "Không dùng hình ảnh địa ngục dọa; không phán xét số phận đời đời người thân tại lớp; chi tiết tận thế theo Hội Thánh; lắng nghe trước khi an ủi.",
            "Tanpa taktik takut neraka; jangan menilai nasib kekal kerabat di kelas; detail akhir zaman ikuti gereja; dengarkan dulu dalam duka.",
        ),
    )
    pack["slides"] = [
        {"slide_no": 1, "layout": "hero", "title": q("位置 5：盼望往前", "Position 5: Hope forward", "Vị trí 5: Hy vọng tiến tới", "Posisi 5: Harapan maju"),
         "bullets": {"zh-Hant": ["走出三角", "第 20–22 步"], "en": ["Out of the triangle", "Steps 20–22"], "vi": ["Ra khỏi tam giác", "Bước 20–22"], "id": ["Keluar segitiga", "Langkah 20–22"]},
         "speaker_note": q("約 11:25–26。", "John 11:25–26.", "Giăng 11:25–26.", "Yoh 11:25–26.")},
        {"slide_no": 2, "layout": "content", "title": q("身體也要復活", "Bodies raised too", "Thân thể cũng sống lại", "Tubuh juga dibangkitkan"),
         "bullets": {"zh-Hant": ["不是只有靈魂", "靈性的身體"], "en": ["Not soul-only", "Spiritual body"], "vi": ["Không chỉ linh hồn", "Thân thể thuộc linh"], "id": ["Bukan hanya jiwa", "Tubuh rohani"]},
         "speaker_note": q("林前 15:42–44。", "1 Cor 15:42–44.", "1 Cô 15:42–44.", "1Kor 15:42–44.")},
        {"slide_no": 3, "layout": "content", "title": q("永生已開始", "Eternal life already begun", "Sự sống đời đời đã bắt đầu", "Hidup kekal sudah mulai"),
         "bullets": {"zh-Hant": ["認識神就是永生", "現在就有"], "en": ["Knowing God is eternal life", "Already now"], "vi": ["Biết Chúa là sự sống đời đời", "Ngay bây giờ"], "id": ["Mengenal Allah adalah hidup kekal", "Sudah sekarang"]},
         "speaker_note": q("約 17:3；約 5:24。", "John 17:3; 5:24.", "Giăng 17:3; 5:24.", "Yoh 17:3; 5:24.")},
        {"slide_no": 4, "layout": "content", "title": q("擦去一切眼淚", "Wipe every tear", "Lau sạch mọi nước mắt", "Menghapus segala air mata"),
         "bullets": {"zh-Hant": ["將來真會擦乾", "今天眼淚也真"], "en": ["Tears will be wiped", "Today's tears are real"], "vi": ["Nước mắt sẽ được lau", "Hôm nay nước mắt cũng thật"], "id": ["Air mata akan dihapus", "Air mata hari ini nyata"]},
         "speaker_note": q("啟 21:4。", "Rev 21:4.", "Khải 21:4.", "Why 21:4.")},
        {"slide_no": 5, "layout": "content", "title": q("阿們＝誠心所願", "Amen = so be it", "A-men = thành tâm mong ước", "Amin = sungguh demikian"),
         "bullets": {"zh-Hant": ["祝福差遣", "帶盼望回家"], "en": ["Benediction & sending", "Go home in hope"], "vi": ["Chúc phước & sai phái", "Về nhà với hy vọng"], "id": ["Berkat & pengutusan", "Pulang dengan pengharapan"]},
         "speaker_note": q("第 22 步合十。", "Step 22 hands together.", "Bước 22 chắp tay.", "Langkah 22 tangan berpadu.")},
    ]
    pack["flashcards"] = [
        {"id": "t3l9-fc-1", "verse_key": "43:11:25-26",
         "front": q("耶穌對馬大說什麼？", "What did Jesus say to Martha?", "Giê-xu nói gì với Ma-thê?", "Apa kata Yesus kepada Marta?"),
         "back": q("復活在我，生命也在我……你信這話嗎？（約 11:25–26）", "I am the resurrection and the life… Believest thou this? (John 11:25–26)", "Ta là sự sống lại và sự sống… Ngươi tin điều đó chăng? (Giăng 11:25–26)", "Akulah kebangkitan dan hidup… Percayakah engkau akan hal ini? (Yoh 11:25–26)")},
        {"id": "t3l9-fc-2", "verse_key": "43:17:3",
         "front": q("什麼是永生？", "What is eternal life?", "Sự sống đời đời là gì?", "Apa itu hidup kekal?"),
         "back": q("認識獨一真神，並認識祂所差來的耶穌（約 17:3）。", "To know the only true God, and Jesus Christ whom He sent (John 17:3).", "Nhận biết Đức Chúa Trời chân thật duy nhất, và Jêsus Christ mà Ngài đã sai đến (Giăng 17:3).", "Mengenal Allah yang benar dan Yesus Kristus yang diutus-Nya (Yoh 17:3).")},
        {"id": "t3l9-fc-3", "verse_key": "66:21:4",
         "front": q("新天新地有什麼應許？", "What promise for the new creation?", "Lời hứa cho trời mới đất mới?", "Janji bagi ciptaan baru?"),
         "back": q("神要擦去一切眼淚；不再有死亡、悲哀、哭號、疼痛（啟 21:4）。", "God shall wipe away all tears; no more death, sorrow, crying, pain (Rev 21:4).", "Đức Chúa Trời sẽ lau sạch mọi nước mắt; chẳng còn sự chết, buồn rầu, khóc lóc, đau đớn (Khải 21:4).", "Allah akan menghapus segala air mata; tidak ada lagi maut, perkabungan, ratap, kesakitan (Why 21:4).")},
    ]
    pack["quiz"] = [
        {"id": "t3l9-q1", "verse_key": "43:11:25-26",
         "question": q("基督徒的盼望只是「靈魂上天」嗎？", "Is Christian hope only 'soul going to heaven'?", "Hy vọng Cơ Đốc chỉ là 'linh hồn lên trời'?", "Apakah pengharapan Kristen hanya 'jiwa ke surga'?"),
         "options": {"zh-Hant": ["不是；信經說身體也要復活", "是；身體不重要", "不知道，課堂不必講", "只有特別聖徒身體才復活"], "en": ["No; the Creed confesses bodily resurrection", "Yes; the body does not matter", "Unknown; skip in class", "Only elite saints' bodies rise"], "vi": ["Không; Tín điều xưng thân thể cũng sống lại", "Có; thân thể không quan trọng", "Không biết; lớp khỏi nói", "Chỉ thánh đồ đặc biệt mới sống lại thân"], "id": ["Tidak; Pengakuan mengaku kebangkitan tubuh", "Ya; tubuh tidak penting", "Tidak tahu; lewati di kelas", "Hanya tubuh orang kudus elite yang bangkit"]},
         "answer_index": 0, "explanation": q("約 11:25–26；身體復活。", "John 11:25–26; bodily resurrection.", "Giăng 11:25–26; thân thể sống lại.", "Yoh 11:25–26; kebangkitan tubuh.")},
        {"id": "t3l9-q2", "verse_key": "43:17:3",
         "question": q("永生最核心是？", "Heart of eternal life?", "Trọng tâm sự sống đời đời?", "Inti hidup kekal?"),
         "options": {"zh-Hant": ["認識神與耶穌的關係，現在就開始", "只是死後活很久", "靠自己修煉得來", "只有天堂門票無關今天"], "en": ["Knowing God and Jesus—already begun now", "Only living long after death", "Self-made by spiritual techniques", "Only a heaven ticket unrelated to today"], "vi": ["Nhận biết Chúa và Giê-xu—đã bắt đầu ngay", "Chỉ sống lâu sau khi chết", "Tự tu luyện mà được", "Chỉ vé thiên đàng, chẳng liên quan hôm nay"], "id": ["Mengenal Allah dan Yesus—sudah mulai sekarang", "Hanya hidup lama setelah mati", "Dicapai dengan teknik sendiri", "Hanya tiket surga tanpa kaitan hari ini"]},
         "answer_index": 0, "explanation": q("約 17:3。", "John 17:3.", "Giăng 17:3.", "Yoh 17:3.")},
        {"id": "t3l9-q3", "verse_key": "66:21:4",
         "question": q("陪伴哀傷的人，最該先？", "With the grieving, first step?", "Với người đau buồn, việc đầu?", "Bagi yang berdukacita, langkah pertama?"),
         "options": {"zh-Hant": ["先聽、先安慰；不急著塞教條", "立刻講地獄恐嚇", "當場判斷親人是否上天堂", "說哭就是信心小"], "en": ["Listen and comfort first; do not rush doctrines", "Scare with hell immediately", "Judge the loved one's destiny on the spot", "Say tears prove weak faith"], "vi": ["Nghe và an ủi trước; không vội nhồi giáo điều", "Dọa địa ngục ngay", "Phán xét số phận người thân tại chỗ", "Bảo khóc là đức tin yếu"], "id": ["Dengar dan hibur dulu; jangan buru-buru doktrin", "Takuti dengan neraka segera", "Nilai nasib kekasih di tempat", "Katakan menangis = iman lemah"]},
         "answer_index": 0, "explanation": q("耶穌在墳前也哭了；啟 21:4 是盼望。", "Jesus wept at the tomb; Rev 21:4 is hope.", "Giê-xu cũng khóc trước mộ; Khải 21:4 là hy vọng.", "Yesus menangis di kubur; Why 21:4 adalah pengharapan.")},
    ]
    pack["proto_content"] = {
        "hope_desk": {
            "intro": q("點選復活／永生／阿們：盼望有身體、有將來。", "Tap resurrection / life / Amen: hope with a body and a future.", "Chạm sống lại／sự sống／A-men: hy vọng có thân thể và tương lai.", "Ketuk kebangkitan / hidup / Amin: pengharapan bertubuh dan bermasa depan."),
            "positions": [
                {"id": "rise", "icon": "🌱", "badge": q("復活", "Rise", "Sống lại", "Bangkit"),
                 "label": q("第 20 步：倒下再起", "Step 20: down then up", "Bước 20: cúi rồi đứng", "Langkah 20: tunduk lalu bangkit"),
                 "creed": q("身體要復活；不是飄渺的影子。", "The body will rise; not a vague shadow.", "Thân thể sẽ sống lại; không phải bóng mờ.", "Tubuh akan bangkit; bukan bayangan kabur."),
                 "steps": q("拍胸 → 彎腰手下垂 → 伸起雙手到腰。", "Heart → bend down → rise hands to waist.", "Ngực → cúi xuống → đưa tay lên ngang eo.", "Dada → membungkuk → angkat tangan ke pinggang."),
                 "worship": q("安息禮拜帶盼望陪伴。", "Funeral services held in hope.", "Lễ an nghỉ kèm hy vọng.", "Ibadah penghiburan dengan pengharapan."),
                 "join": q("照顧身體、尊重別人的身體。", "Care for the body; honor others' bodies.", "Chăm sóc thân thể; tôn trọng thân thể người khác.", "Rawat tubuh; hormati tubuh orang lain.")},
                {"id": "life", "icon": "🌅", "badge": q("永生", "Life", "Đời đời", "Kekal"),
                 "label": q("第 21 步：望天", "Step 21: look up", "Bước 21: nhìn trời", "Langkah 21: pandang langit"),
                 "creed": q("認識神就是永生；現在就開始。", "Knowing God is eternal life; it begins now.", "Biết Chúa là sự sống đời đời; bắt đầu ngay.", "Mengenal Allah adalah hidup kekal; mulai sekarang."),
                 "steps": q("拍胸 → 雙手向上到頭頂，望天。", "Heart → hands to the sky, look up.", "Ngực → tay lên đỉnh đầu, nhìn trời.", "Dada → tangan ke atas kepala, pandang langit."),
                 "worship": q("祝福差遣＝被差回家。", "Benediction = sent home in mission.", "Chúc phước = được sai về nhà.", "Berkat = diutus pulang."),
                 "join": q("每天望天說：謝謝你給我永生。", "Daily look up: thank You for eternal life.", "Mỗi ngày nhìn trời: cảm tạ sự sống đời đời.", "Setiap hari pandang langit: terima kasih atas hidup kekal.")},
                {"id": "amen", "icon": "🙏", "badge": q("阿們", "Amen", "A-men", "Amin"),
                 "label": q("第 22 步：誠心所願", "Step 22: so be it", "Bước 22: thành tâm mong ước", "Langkah 22: sungguh demikian"),
                 "creed": q("對整篇信經說：是的，我願意這樣活。", "Say yes to the whole Creed: I will live this way.", "Nói có với cả Tín điều: tôi muốn sống như vậy.", "Katakan ya pada seluruh Pengakuan: aku mau hidup demikian."),
                 "steps": q("兩手合十。", "Hands together.", "Chắp hai tay.", "Tangan berpadu."),
                 "worship": q("說阿們後帶盼望走出教會。", "After Amen, leave church in hope.", "Sau A-men, ra khỏi nhà thờ với hy vọng.", "Setelah Amin, tinggalkan gereja dengan pengharapan."),
                 "join": q("想一件這週要帶著盼望面對的事。", "Name one thing to face with hope this week.", "Nghĩ một việc tuần này đối diện bằng hy vọng.", "Sebut satu hal dihadapi dengan pengharapan minggu ini.")},
            ],
            "care_note": q("💛 陪伴哀傷先聽；不用恐懼逼決志；不在課堂判斷他人親人歸宿。", "💛 Listen first in grief; no fear tactics; do not judge others' loved ones in class.", "💛 Lắng nghe trước khi an ủi; không dùng sợ hãi ép quyết định; không phán xét người thân tại lớp.", "💛 Dengarkan dulu dalam duka; tanpa taktik takut; jangan menilai kerabat di kelas."),
        },
        "hero_lead": q("走出三角到位置 5：盼望有身體、有將來。阿們。", "Out of the triangle to Position 5: hope with a body and a future. Amen.", "Ra khỏi tam giác đến Vị trí 5: hy vọng có thân thể và tương lai. A-men.", "Keluar segitiga ke Posisi 5: pengharapan bertubuh dan bermasa depan. Amin."),
        "worship_bridge": q("⛪ 主日對應：祝福差遣、盼望詩歌、安息禮拜的安慰。（依所屬教會程序）", "⛪ Sunday: benediction, hope hymns, comfort at funerals. (Follow your church.)", "⛪ Chúa Nhật: chúc phước, thánh ca hy vọng, an ủi lễ an nghỉ. (Theo Hội Thánh.)", "⛪ Minggu: berkat, nyanyian pengharapan, penghiburan di pemakaman. (Ikuti gereja.)"),
        "take_home": q("復活＋永生＋阿們：倒下再起，望天，誠心所願。", "Resurrection + life + Amen: rise, look up, so be it.", "Sống lại + đời đời + A-men: đứng dậy, nhìn trời, thành tâm mong ước.", "Kebangkitan + hidup + Amin: bangkit, pandang langit, sungguh demikian."),
        "micro_theater": q("🌱 彎腰倒下 → 起來望天 → 合十說阿們。", "🌱 Bend down → rise and look up → Amen with hands together.", "🌱 Cúi xuống → đứng nhìn trời → chắp tay A-men.", "🌱 Tunduk → bangkit pandang langit → Amin dengan tangan berpadu."),
        "one_action": q("每天做一次第 20–21 步並說謝謝永生；主日祝福後真心說阿們。", "Do Steps 20–21 daily with thanks for eternal life; say Amen sincerely after benediction.", "Mỗi ngày làm Bước 20–21 và cảm tạ sự sống đời đời; sau chúc phước nói A-men thành tâm.", "Lakukan Langkah 20–21 setiap hari dengan syukur hidup kekal; ucapkan Amin tulus setelah berkat."),
        "prayer_std": q("主耶穌，謝謝你是復活與生命。擦乾我們的眼淚，教我們帶著永生的盼望走出去。阿們。", "Lord Jesus, thank You that You are the resurrection and the life. Wipe our tears; send us out in eternal hope. Amen.", "Lạy Chúa Giê-xu, cảm tạ Ngài là sự sống lại và sự sống. Xin lau nước mắt chúng con; sai chúng con đi với hy vọng đời đời. A-men.", "Tuhan Yesus, terima kasih Engkau adalah kebangkitan dan hidup. Hapus air mata kami; utus kami dengan pengharapan kekal. Amin."),
        "prayer_short": q("主啊，謝謝你給我永生。阿們。", "Lord, thank You for eternal life. Amen.", "Lạy Chúa, cảm tạ sự sống đời đời. A-men.", "Tuhan, terima kasih atas hidup kekal. Amin."),
        "hope_cards": {
            "intro": q("點卡翻面：復活・永生・阿們・安慰：", "Tap to flip: rise · life · Amen · comfort:", "Chạm lật: sống lại · đời đời · A-men · an ủi:", "Ketuk balik: bangkit · hidup · Amin · penghiburan:"),
            "items": [
                {"id": "h1", "front": q("🌱 復活", "🌱 Rise", "🌱 Sống lại", "🌱 Bangkit"),
                 "back": q("復活在我，生命也在我（約 11:25）。", "I am the resurrection and the life (John 11:25).", "Ta là sự sống lại và sự sống (Giăng 11:25).", "Akulah kebangkitan dan hidup (Yoh 11:25).")},
                {"id": "h2", "front": q("🌅 永生", "🌅 Life", "🌅 Đời đời", "🌅 Kekal"),
                 "back": q("認識神就是永生（約 17:3）。", "Knowing God is eternal life (John 17:3).", "Nhận biết Chúa là sự sống đời đời (Giăng 17:3).", "Mengenal Allah adalah hidup kekal (Yoh 17:3).")},
                {"id": "h3", "front": q("🙏 阿們", "🙏 Amen", "🙏 A-men", "🙏 Amin"),
                 "back": q("誠心所願——對整篇信經說是。", "So be it—yes to the whole Creed.", "Thành tâm mong ước—nói có với cả Tín điều.", "Sungguh demikian—ya pada seluruh Pengakuan.")},
                {"id": "h4", "front": q("💧 眼淚", "💧 Tears", "💧 Nước mắt", "💧 Air mata"),
                 "back": q("神要擦去一切眼淚（啟 21:4）。", "God will wipe every tear (Rev 21:4).", "Đức Chúa Trời sẽ lau sạch mọi nước mắt (Khải 21:4).", "Allah akan menghapus segala air mata (Why 21:4).")},
            ],
            "care_note": q("💛 今天的眼淚是真的；將來被擦乾也是真的。", "💛 Today's tears are real; future wiping is also real.", "💛 Nước mắt hôm nay là thật; ngày được lau cũng thật.", "💛 Air mata hari ini nyata; penghapusan kelak juga nyata."),
        },
        "confess_card": {
            "storage_key": "b100_t3_l9_note",
            "title": q("🌿 盼望小卡", "🌿 Hope Card", "🌿 Thẻ Hy vọng", "🌿 Kartu Pengharapan"),
            "prompt": q("寫下一件要帶著永生盼望面對的事，或一位需要安慰的人：", "Name one thing to face with eternal hope, or someone who needs comfort:", "Ghi một việc đối diện bằng hy vọng đời đời, hoặc người cần an ủi:", "Tuliskan satu hal dihadapi dengan pengharapan kekal, atau orang yang perlu dihibur:"),
            "placeholder": q("主啊，為＿＿我帶著盼望；求你安慰＿＿。", "Lord, for ___ I walk in hope; comfort ___.", "Lạy Chúa, vì ___ con bước với hy vọng; xin an ủi ___.", "Tuhan, bagi ___ aku melangkah dalam pengharapan; hiburlah ___."),
            "save_hint": q("只保存在你的本機瀏覽器，不會上傳。", "Saved only locally; never uploaded.", "Chỉ lưu cục bộ; không tải lên.", "Hanya tersimpan lokal; tidak diunggah."),
            "care_note": q("你信這話嗎？", "Believest thou this?", "Ngươi tin điều đó chăng?", "Percayakah engkau akan hal ini?"),
        },
        "action48": {
            "storage_key": "b100_t3_l9_action48",
            "label": q("48 小時行動打卡", "48-hour action check-in", "Đánh dấu hành động 48 giờ", "Centang aksi 48 jam"),
            "done": q("已完成：望天＋說阿們！", "Done: looked up + said Amen!", "Đã xong: nhìn trời + nói A-men!", "Selesai: pandang langit + ucapkan Amin!"),
            "todo": q("尚未打卡——做一次第 20–21 步並說阿們即可", "Not yet—do Steps 20–21 once and say Amen", "Chưa—làm Bước 20–21 một lần và nói A-men", "Belum—lakukan Langkah 20–21 sekali dan ucapkan Amin"),
        },
        "highlight_cards": [
            {"title": q("身體復活", "Bodily rise", "Thân thể sống lại", "Tubuh bangkit"), "body": q("倒下再起，不是影子。", "Down then up—not a shadow.", "Cúi rồi đứng—không phải bóng.", "Tunduk lalu bangkit—bukan bayangan.")},
            {"title": q("永生", "Eternal life", "Sự sống đời đời", "Hidup kekal"), "body": q("認識神，現在就開始。", "Knowing God—begun now.", "Biết Chúa—bắt đầu ngay.", "Mengenal Allah—mulai sekarang.")},
            {"title": q("阿們", "Amen", "A-men", "Amin"), "body": q("誠心所願。", "So be it.", "Thành tâm mong ước.", "Sungguh demikian.")},
        ],
        "gestures": [
            {"step": 20, "title": q("第 20 步｜身體復活", "Step 20 · Bodily Resurrection", "Bước 20 · Thân thể sống lại", "Langkah 20 · Kebangkitan tubuh"),
             "cue": q("拍胸＋彎腰再起來到腰", "Heart + bend then rise to waist", "Ngực + cúi rồi đứng ngang eo", "Dada + tunduk lalu bangkit ke pinggang"),
             "verse_ref": "John 11:25", "desc": q("身體要復活。", "The body will rise.", "Thân thể sẽ sống lại.", "Tubuh akan bangkit.")},
            {"step": 21, "title": q("第 21 步｜永生", "Step 21 · Everlasting Life", "Bước 21 · Sự sống đời đời", "Langkah 21 · Hidup kekal"),
             "cue": q("拍胸＋雙手望天", "Heart + hands look to heaven", "Ngực + tay nhìn trời", "Dada + tangan pandang langit"),
             "verse_ref": "John 17:3", "desc": q("永生是認識神。", "Eternal life is knowing God.", "Sự sống đời đời là nhận biết Chúa.", "Hidup kekal adalah mengenal Allah.")},
            {"step": 22, "title": q("第 22 步｜阿們", "Step 22 · Amen", "Bước 22 · A-men", "Langkah 22 · Amin"),
             "cue": q("兩手合十", "Hands together", "Chắp hai tay", "Tangan berpadu"),
             "verse_ref": "Amen", "desc": q("誠心所願。", "So be it.", "Thành tâm mong ước.", "Sungguh demikian.")},
        ],
        "child": _compact_child(
            "今天望天說謝謝，並說一次阿們。",
            "Look up, say thank You, and say Amen once today.",
            "Hôm nay nhìn trời nói cảm ơn, và nói A-men một lần.",
            "Hari ini pandang langit, ucapkan terima kasih, dan Amin sekali.",
        ),
        "advance": {
            **_base_advance(),
            "tensions": [
                {"title": q("① 靈魂與身體", "1. Soul & body", "1. Linh hồn & thân thể", "1. Jiwa & tubuh"),
                 "body": q("信仰不看輕身體；耶穌取了身體，也要使身體復活。", "Faith does not despise the body; Jesus took a body and will raise bodies.", "Đức tin không coi thường thân thể; Giê-xu lấy thân thể và sẽ khiến thân thể sống lại.", "Iman tidak meremehkan tubuh; Yesus mengambil tubuh dan akan membangkitkan tubuh.")},
                {"title": q("② 已經有，還沒完全", "2. Already / not yet", "2. Đã có / chưa trọn", "2. Sudah / belum sepenuhnya"),
                 "body": q("永生現在開始；身體復活與新天新地仍在將來。", "Eternal life begins now; bodily resurrection and new creation remain future.", "Sự sống đời đời bắt đầu ngay; thân thể sống lại và trời mới đất mới còn ở tương lai.", "Hidup kekal mulai sekarang; kebangkitan tubuh dan ciptaan baru masih di masa depan.")},
            ],
        },
        "appendix": _base_appendix(
            [
                q("① 位置 5＋第 20–22 步（8 分）", "1) Position 5 + Steps 20–22 (8 min)", "1) Vị trí 5 + Bước 20–22 (8 phút)", "1) Posisi 5 + Langkah 20–22 (8 mnt)"),
                q("② 盼望台＋翻卡（10 分）", "2) Hope desk + flip cards (10 min)", "2) Bàn hy vọng + thẻ lật (10 phút)", "2) Meja pengharapan + kartu (10 mnt)"),
                q("③ 共讀＋祝福差遣對照（8 分）", "3) Reading + benediction link (8 min)", "3) Đọc + đối chiếu chúc phước (8 phút)", "3) Baca + tautan berkat (8 mnt)"),
                q("④ 分享＋望天行動（7 分）", "4) Share + look-up action (7 min)", "4) Chia sẻ + hành động nhìn trời (7 phút)", "4) Berbagi + aksi pandang langit (7 mnt)"),
            ],
            q("🛡️ 不用恐懼逼決志；不判斷他人親人歸宿；末世細節不在小組爭辯；哀傷先聽。", "🛡️ No fear tactics; no judging others' loved ones; no end-times debates in class; listen first in grief.", "🛡️ Không dùng sợ hãi ép quyết định; không phán xét người thân; không tranh tận thế tại lớp; lắng nghe trước khi an ủi.", "🛡️ Tanpa taktik takut; tanpa menilai kerabat; tanpa debat akhir zaman di kelas; dengarkan dulu dalam duka."),
        ),
    }
    en = f"""<h2>Resurrection of the Body &amp; Life Everlasting / L9 Hope &middot; Lesson 9 of 10</h2>
<section class="b100r-sec tone-plain"><h3>1. Opening: Out of the Triangle in Hope</h3>
<p>We move to <strong>Position 5</strong> and practice <strong>Steps 20–22</strong>. One line: <strong>Hope has a body and a future.</strong></p>
<blockquote class="b100r-verse">I believe in the resurrection of the body; and the life everlasting. Amen.</blockquote>
</section>
<section class="b100r-sec tone-worship"><h3>2. To Confess Is to Worship: Benediction &amp; Sending</h3>
<p>Blessing, hope hymns, and comfort at funerals. Follow your church's order.</p>
</section>
<section class="b100r-sec tone-word"><h3>3. Scripture &amp; Faith Context</h3>
<p>{_vr(verses,"43:11:25-26","en")} — "{_vt(verses,"43:11:25-26","kjv")}". {_vr(verses,"43:17:3","en")} — "{_vt(verses,"43:17:3","kjv")}". {_vr(verses,"66:21:4","en")} — "{_vt(verses,"66:21:4","kjv")}".</p>
<ol><li>Soul and body: bodies will rise.</li><li>Already / not yet: eternal life now; fullness later.</li></ol>
</section>
<section class="b100r-sec tone-walk"><h3>4. First Steps</h3>
<ul><li>Daily Steps 20–21 with thanks.</li><li>After benediction, say Amen sincerely.</li></ul>
</section>
<section class="b100r-sec tone-plain"><h3>5. Source Highlights</h3>
<ul><li>Whole-person salvation; eternal life as knowing God.</li></ul>
<h4>Memory Verses (KJV)</h4>
<blockquote class="b100r-verse">"{_vt(verses,"43:11:25-26","kjv")}" ({_vr(verses,"43:11:25-26","en")})</blockquote>
<blockquote class="b100r-verse">"{_vt(verses,"43:17:3","kjv")}" ({_vr(verses,"43:17:3","en")})</blockquote>
<blockquote class="b100r-verse">"{_vt(verses,"66:21:4","kjv")}" ({_vr(verses,"66:21:4","en")})</blockquote>
</section>
<section class="b100r-sec tone-care"><h3>6. Pastoral Care</h3>
<ul><li>Listen first in grief; Jesus also wept.</li><li>No hell-scare tactics; no judging others' loved ones in class.</li><li>Heavy disclosures: receive, do not probe, refer.</li></ul>
</section>"""
    vi = f"""<h2>Thân thể sống lại + Sự sống đời đời / L9 Hy vọng &middot; Bài 9 / 10</h2>
<section class="b100r-sec tone-plain"><h3>1. Mở đầu: Ra khỏi tam giác với hy vọng</h3>
<p>Đến <strong>Vị trí 5</strong>, tập <strong>Bước 20–22</strong>. Một câu: <strong>Hy vọng có thân thể và tương lai.</strong></p>
<blockquote class="b100r-verse">Tôi tin sự sống lại của thân thể; và sự sống đời đời. A-men.</blockquote>
</section>
<section class="b100r-sec tone-worship"><h3>2. Xưng tín là thờ phượng: Chúc phước &amp; sai phái</h3>
<p>Lời chúc phước, thánh ca hy vọng, an ủi lễ an nghỉ. Theo Hội Thánh bạn.</p>
</section>
<section class="b100r-sec tone-word"><h3>3. Kinh Thánh &amp; Bối cảnh</h3>
<p>{_vr(verses,"43:11:25-26","vi")} — "{_vt(verses,"43:11:25-26","vi1934")}". {_vr(verses,"43:17:3","vi")} — "{_vt(verses,"43:17:3","vi1934")}". {_vr(verses,"66:21:4","vi")} — "{_vt(verses,"66:21:4","vi1934")}".</p>
<ol><li>Linh hồn và thân thể.</li><li>Đã có / chưa trọn.</li></ol>
</section>
<section class="b100r-sec tone-walk"><h3>4. Tân tín hữu bước đi</h3>
<ul><li>Mỗi ngày Bước 20–21 và cảm tạ.</li><li>Sau chúc phước nói A-men thành tâm.</li></ul>
</section>
<section class="b100r-sec tone-plain"><h3>5. Trọng tâm giáo trình gốc</h3>
<ul><li>Cứu rỗi cả người; sự sống đời đời là nhận biết Chúa.</li></ul>
<h4>Câu gốc (VI 1934)</h4>
<blockquote class="b100r-verse">"{_vt(verses,"43:11:25-26","vi1934")}" ({_vr(verses,"43:11:25-26","vi")})</blockquote>
<blockquote class="b100r-verse">"{_vt(verses,"43:17:3","vi1934")}" ({_vr(verses,"43:17:3","vi")})</blockquote>
<blockquote class="b100r-verse">"{_vt(verses,"66:21:4","vi1934")}" ({_vr(verses,"66:21:4","vi")})</blockquote>
</section>
<section class="b100r-sec tone-care"><h3>6. Nhắc nhở chăn bầy</h3>
<ul><li>Lắng nghe trước khi an ủi; Giê-xu cũng khóc.</li><li>Không dùng sợ hãi; không phán xét người thân tại lớp.</li><li>Chia sẻ nặng: đón nhận, không gặng hỏi, chuyển tuyến.</li></ul>
</section>"""
    id_ = f"""<h2>Kebangkitan Tubuh &amp; Hidup Kekal / L9 Pengharapan &middot; Pelajaran 9 dari 10</h2>
<section class="b100r-sec tone-plain"><h3>1. Pembuka: Keluar Segitiga dengan Pengharapan</h3>
<p>Kita ke <strong>Posisi 5</strong> dan melatih <strong>Langkah 20–22</strong>. Satu kalimat: <strong>Pengharapan bertubuh dan bermasa depan.</strong></p>
<blockquote class="b100r-verse">Aku percaya kepada kebangkitan tubuh; dan hidup yang kekal. Amin.</blockquote>
</section>
<section class="b100r-sec tone-worship"><h3>2. Mengaku Iman adalah Menyembah: Berkat &amp; Pengutusan</h3>
<p>Berkat, nyanyian pengharapan, penghiburan di pemakaman. Ikuti tata gereja Anda.</p>
</section>
<section class="b100r-sec tone-word"><h3>3. Alkitab &amp; Konteks Iman</h3>
<p>{_vr(verses,"43:11:25-26","id")} — "{_vt(verses,"43:11:25-26","id_ayt")}". {_vr(verses,"43:17:3","id")} — "{_vt(verses,"43:17:3","id_ayt")}". {_vr(verses,"66:21:4","id")} — "{_vt(verses,"66:21:4","id_ayt")}".</p>
<ol><li>Jiwa dan tubuh.</li><li>Sudah / belum sepenuhnya.</li></ol>
</section>
<section class="b100r-sec tone-walk"><h3>4. Langkah Awal</h3>
<ul><li>Setiap hari Langkah 20–21 dengan syukur.</li><li>Setelah berkat, ucapkan Amin dengan tulus.</li></ul>
</section>
<section class="b100r-sec tone-plain"><h3>5. Sorotan Materi Sumber</h3>
<ul><li>Keselamatan seutuh orang; hidup kekal adalah mengenal Allah.</li></ul>
<h4>Ayat Hafalan (ID AYT)</h4>
<blockquote class="b100r-verse">"{_vt(verses,"43:11:25-26","id_ayt")}" ({_vr(verses,"43:11:25-26","id")})</blockquote>
<blockquote class="b100r-verse">"{_vt(verses,"43:17:3","id_ayt")}" ({_vr(verses,"43:17:3","id")})</blockquote>
<blockquote class="b100r-verse">"{_vt(verses,"66:21:4","id_ayt")}" ({_vr(verses,"66:21:4","id")})</blockquote>
</section>
<section class="b100r-sec tone-care"><h3>6. Penggembalaan</h3>
<ul><li>Dengarkan dulu dalam duka; Yesus juga menangis.</li><li>Tanpa taktik takut; jangan menilai kerabat di kelas.</li><li>Cerita berat: terima, jangan mengorek, rujuk.</li></ul>
</section>"""
    write_pack(unit, pack)
    write_reading_i18n(unit, {
        "en": {"summary": "Full lesson text (quiet reading)", "meta": "~1100 words · ~7 min", "html": en},
        "vi": {"summary": "Bai doc day du", "meta": "~1000 tu · ~7 phut", "html": vi},
        "id": {"summary": "Bacaan lengkap", "meta": "~1000 kata · ~7 menit", "html": id_},
    }, expected_sections=6)


# ---------- L10 Guard the Faith ----------
def build_l10(verses):
    unit = "T4-T3-L10"
    # Jude 3 not in canon yet → use 62:4:4 (1 John 4:4) as third memory key
    keys = ("62:4:1", "44:17:11", "62:4:4")
    pack = base_pack_shell(
        unit_id=unit,
        title=q("守住核心：從我信到阿們", "Hold the Core: From I Believe to Amen", "Giữ lõi: Từ Tôi tin đến A-men", "Pegang Inti: Dari Aku Percaya sampai Amin"),
        hero="assets/t3/T4-T3-L10_hero_notext.webp",
        child="assets/t3/kids/T4-T3-L10_child_story.webp",
        gallery=["../../images/t4/t3/v3/v3_s005_position_map.jpg"],
        scripture_primary=scripture_from_key(verses, "62:4:1"),
        memory_keys=list(keys),
        can_do=q(
            "能全篇走一次 22 步，用三個辨別問題守住核心，並知道有疑問先問牧者。",
            "Walk all 22 steps once; use three discernment questions; take doubts to a pastor first.",
            "Đi đủ 22 bước một lần; dùng ba câu hỏi phân biệt; có nghi vấn hỏi mục sư trước.",
            "Jalani 22 langkah sekali; pakai tiga pertanyaan pembeda; bawa keraguan ke gembala dulu.",
        ),
        hymn_refs=[q("《堅固保障》", "A Mighty Fortress", "Đồn Lũy Vững Vàng", "Benteng yang Kokoh")],
        rag_boundary=q(
            "不嘲笑受騙者；不把宗派差異說成異端；離開控制性團體需牧者陪伴；不製造恐慌。",
            "Do not mock the deceived; do not call denominational differences heresy; leaving controlling groups needs pastoral care; no panic-mongering.",
            "Không chế nhạo người bị lừa; không gọi khác biệt hệ phái là dị giáo; rời nhóm kiểm soát cần mục sư đồng hành; không gây hoảng loạn.",
            "Jangan mencemooh yang tertipu; jangan sebut perbedaan denominasi sebagai bidat; meninggalkan kelompok mengontrol butuh pendampingan gembala; tanpa menyebar panik.",
        ),
    )
    pack["slides"] = [
        {"slide_no": 1, "layout": "hero", "title": q("全篇走一次＋守望", "Whole Creed + Watch", "Đi cả tín điều + canh giữ", "Seluruh Pengakuan + berjaga"),
         "bullets": {"zh-Hant": ["22 步回顧", "位置 5 守門"], "en": ["22-step review", "Position 5 watch"], "vi": ["Ôn 22 bước", "Vị trí 5 canh cửa"], "id": ["Ulas 22 langkah", "Posisi 5 berjaga"]},
         "speaker_note": q("約壹 4:1。", "1 John 4:1.", "1 Giăng 4:1.", "1Yoh 4:1.")},
        {"slide_no": 2, "layout": "content", "title": q("三個辨別問題", "Three discernment questions", "Ba câu hỏi phân biệt", "Tiga pertanyaan pembeda"),
         "bullets": {"zh-Hant": ["怎樣講耶穌？", "怎樣講得救？", "要我保密離開嗎？"], "en": ["How about Jesus?", "How about salvation?", "Secret / leave church?"], "vi": ["Nói về Giê-xu thế nào?", "Nói về cứu rỗi thế nào?", "Bảo mật／rời Hội Thánh?"], "id": ["Bagaimana tentang Yesus?", "Bagaimana tentang keselamatan?", "Rahasia / tinggalkan gereja?"]},
         "speaker_note": q("先熟悉真鈔。", "Know the real bill first.", "Quen tờ tiền thật trước.", "Kenali uang asli dulu.")},
        {"slide_no": 3, "layout": "content", "title": q("宗派≠異端", "Denomination ≠ heresy", "Hệ phái ≠ dị giáo", "Denominasi ≠ bidat"),
         "bullets": {"zh-Hant": ["核心相同可不同", "極端／異端／邪教有別"], "en": ["Same core, different forms", "Extreme / heresy / cult differ"], "vi": ["Cùng lõi, khác hình thức", "Cực đoan／dị giáo／tà giáo khác nhau"], "id": ["Inti sama, bentuk beda", "Ekstrem / bidat / kultus berbeda"]},
         "speaker_note": q("徒 17:11。", "Acts 17:11.", "Công 17:11.", "Kis 17:11.")},
        {"slide_no": 4, "layout": "content", "title": q("公開有牧養", "Open & shepherded", "Công khai có chăn bầy", "Terbuka & digembalakan"),
         "bullets": {"zh-Hant": ["不靠秘密教導", "疑問問牧者"], "en": ["No secret teaching", "Ask your pastor"], "vi": ["Không dựa dạy bí mật", "Hỏi mục sư"], "id": ["Tanpa ajaran rahasia", "Tanya gembala"]},
         "speaker_note": q("約壹 4:4。", "1 John 4:4.", "1 Giăng 4:4.", "1Yoh 4:4.")},
        {"slide_no": 5, "layout": "content", "title": q("往 T4 穿戴", "Onward to T4 armor", "Tiến tới T4 trang bị", "Menuju T4 perlengkapan"),
         "bullets": {"zh-Hant": ["守住核心", "不疑神疑鬼"], "en": ["Hold the core", "Watchful, not paranoid"], "vi": ["Giữ lõi", "Cảnh giác, không đa nghi"], "id": ["Pegang inti", "Waspada, bukan paranoid"]},
         "speaker_note": q("畢業接力。", "Graduation relay.", "Chuyển giao tốt nghiệp.", "Estafet kelulusan.")},
    ]
    pack["flashcards"] = [
        {"id": "t3l10-fc-1", "verse_key": "62:4:1",
         "front": q("為什麼要試驗諸靈？", "Why test the spirits?", "Vì sao thử các thần?", "Mengapa menguji roh-roh?"),
         "back": q("世上有許多假先知；不可都信（約壹 4:1）。", "Many false prophets are gone out; believe not every spirit (1 John 4:1).", "Có nhiều tiên tri giả; chớ tin mọi thần (1 Giăng 4:1).", "Banyak nabi palsu; jangan percaya setiap roh (1Yoh 4:1).")},
        {"id": "t3l10-fc-2", "verse_key": "44:17:11",
         "front": q("庇哩亞人怎樣聽道？", "How did the Bereans listen?", "Người Bê-rê nghe đạo thế nào?", "Bagaimana orang Berea mendengarkan?"),
         "back": q("甘心領受，天天考查聖經（徒 17:11）。", "Received the word readily, and searched the scriptures daily (Acts 17:11).", "Sẵn lòng chịu lấy đạo, ngày nào cũng tra xem Kinh Thánh (Công 17:11).", "Menerima firman dengan rela hati dan setiap hari menyelidiki Kitab Suci (Kis 17:11).")},
        {"id": "t3l10-fc-3", "verse_key": "62:4:4",
         "front": q("我們為何能得勝？", "Why can we overcome?", "Vì sao chúng ta thắng được?", "Mengapa kita dapat menang?"),
         "back": q("那在你們裡面的，比那在世界上的更大（約壹 4:4）。", "Greater is he that is in you, than he that is in the world (1 John 4:4).", "Đấng ở trong các con lớn hơn kẻ ở trong thế gian (1 Giăng 4:4).", "Ia yang di dalam kamu lebih besar dari pada ia yang di dalam dunia (1Yoh 4:4).")},
    ]
    pack["quiz"] = [
        {"id": "t3l10-q1", "verse_key": "62:4:1",
         "question": q("守住信仰的安全感主要來自？", "Security in guarding the faith mainly comes from?", "Sự an toàn khi giữ đức tin chủ yếu đến từ?", "Keamanan menjaga iman terutama dari?"),
         "options": {"zh-Hant": ["熟悉真的福音（真鈔），不是蒐集異端清單", "每天轉發恐嚇文", "只相信網路匿名老師", "懷疑所有其他教會"], "en": ["Knowing the true gospel (the real bill), not collecting heresy lists", "Forwarding scare posts daily", "Trusting only anonymous online teachers", "Suspecting every other church"], "vi": ["Quen phúc âm thật (tiền thật), không sưu tầm danh sách dị giáo", "Mỗi ngày chuyển bài dọa", "Chỉ tin giáo sư ẩn danh trên mạng", "Nghi mọi Hội Thánh khác"], "id": ["Mengenal injil yang benar (uang asli), bukan mengumpulkan daftar bidat", "Meneruskan postingan takut setiap hari", "Hanya percaya guru anonim online", "Mencurigai semua gereja lain"]},
         "answer_index": 0, "explanation": q("約壹 4:1：試驗，先認識真的。", "1 John 4:1: test; know the real first.", "1 Giăng 4:1: thử; quen cái thật trước.", "1Yoh 4:1: uji; kenali yang asli dulu.")},
        {"id": "t3l10-q2", "verse_key": "44:17:11",
         "question": q("聽到「新教導」時，最好？", "Hearing a 'new teaching', best move?", "Nghe 'dạy mới', nên làm gì?", "Mendengar 'ajaran baru', langkah terbaik?"),
         "options": {"zh-Hant": ["用三問＋查經，有疑就問牧者", "立刻保密不准告訴家人", "一口全收因為講員很有名", "一口全拒不用查經"], "en": ["Use three questions + Scripture; ask a pastor if unsure", "Keep it secret from family at once", "Accept all because the speaker is famous", "Reject all without checking Scripture"], "vi": ["Dùng ba câu hỏi + tra Kinh; nghi thì hỏi mục sư", "Bảo mật ngay, không cho gia đình biết", "Nhận hết vì diễn giả nổi tiếng", "Từ chối hết không cần tra Kinh"], "id": ["Pakai tiga pertanyaan + Alkitab; ragu tanya gembala", "Rahasiakan segera dari keluarga", "Terima semua karena pembicara terkenal", "Tolak semua tanpa memeriksa Alkitab"]},
         "answer_index": 0, "explanation": q("徒 17:11 庇哩亞榜樣。", "Acts 17:11 Berean pattern.", "Công 17:11 gương Bê-rê.", "Kis 17:11 pola Berea.")},
        {"id": "t3l10-q3", "verse_key": "62:4:4",
         "question": q("宗派不同等於異端嗎？", "Do denominational differences equal heresy?", "Khác hệ phái có bằng dị giáo?", "Apakah beda denominasi sama dengan bidat?"),
         "options": {"zh-Hant": ["不等于；核心相同時差異不是異端", "等於；只有我們這間才是真教會", "等於；敬拜風格不同就是假的", "不用分，全部一樣"], "en": ["No; differences with the same core are not heresy", "Yes; only our brand is the true church", "Yes; different worship styles are false", "No need to distinguish; all identical"], "vi": ["Không; khác biệt cùng lõi không phải dị giáo", "Có; chỉ hội chúng ta mới thật", "Có; khác kiểu thờ phượng là giả", "Không cần phân; tất cả giống nhau"], "id": ["Tidak; perbedaan dengan inti sama bukan bidat", "Ya; hanya merek kita yang benar", "Ya; gaya ibadah beda = palsu", "Tidak perlu bedakan; semua sama"]},
         "answer_index": 0, "explanation": q("守住核心，也尊重不同。", "Hold the core; respect differences.", "Giữ lõi; tôn trọng khác biệt.", "Pegang inti; hormati perbedaan.")},
    ]
    pack["proto_content"] = {
        "discern_desk": {
            "intro": q("點選三問：守住核心，不疑神疑鬼。", "Tap the three questions: hold the core; watchful, not paranoid.", "Chạm ba câu hỏi: giữ lõi; cảnh giác, không đa nghi.", "Ketuk tiga pertanyaan: pegang inti; waspada, bukan paranoid."),
            "positions": [
                {"id": "q1", "icon": "✝️", "badge": q("① 耶穌", "1 Jesus", "1 Giê-xu", "1 Yesus"),
                 "label": q("它怎樣講耶穌？", "How does it speak of Jesus?", "Nó nói về Giê-xu thế nào?", "Bagaimana ia berbicara tentang Yesus?"),
                 "creed": q("否認耶穌是神也是人、否認死與復活＝偏離核心。", "Denying Jesus as God and man, or His death and resurrection = off the core.", "Phủ nhận Giê-xu là Đức Chúa Trời và người, hoặc sự chết và sống lại = lệch lõi.", "Menyangkal Yesus sebagai Allah dan manusia, atau kematian dan kebangkitan-Nya = keluar dari inti."),
                 "steps": q("全篇 22 步已把耶穌的路走完。", "All 22 steps already walk Jesus' path.", "Cả 22 bước đã đi đường của Giê-xu.", "Seluruh 22 langkah sudah menempuh jalan Yesus."),
                 "worship": q("公開讀經聽道可查考。", "Public Scripture reading can be examined.", "Đọc Kinh và nghe giảng công khai có thể tra xét.", "Pembacaan Alkitab publik dapat diperiksa."),
                 "join": q("有疑問帶去問牧者。", "Take questions to your pastor.", "Có nghi vấn mang hỏi mục sư.", "Bawa pertanyaan ke gembala.")},
                {"id": "q2", "icon": "🎁", "badge": q("② 得救", "2 Salvation", "2 Cứu rỗi", "2 Keselamatan"),
                 "label": q("它怎樣講得救？", "How does it speak of salvation?", "Nó nói về cứu rỗi thế nào?", "Bagaimana ia berbicara tentang keselamatan?"),
                 "creed": q("單靠耶穌不夠、另加祕密條件＝警訊。", "Jesus alone is not enough + secret conditions = warning.", "Chỉ Giê-xu chưa đủ + điều kiện bí mật = cảnh báo.", "Yesus saja tidak cukup + syarat rahasia = peringatan."),
                 "steps": q("信經已含赦罪、復活、永生。", "The Creed already holds pardon, resurrection, life.", "Tín điều đã gồm tha tội, sống lại, sự sống đời đời.", "Pengakuan sudah memuat pengampunan, kebangkitan, hidup."),
                 "worship": q("在有牧養的聚會裡宣信。", "Confess in shepherded worship.", "Xưng tín trong nhóm có chăn bầy.", "Mengaku dalam ibadah yang digembalakan."),
                 "join": q("那在你們裡面的更大（約壹 4:4）。", "Greater is He who is in you (1 John 4:4).", "Đấng ở trong các con lớn hơn (1 Giăng 4:4).", "Ia yang di dalam kamu lebih besar (1Yoh 4:4).")},
                {"id": "q3", "icon": "🚪", "badge": q("③ 關係", "3 Relations", "3 Quan hệ", "3 Relasi"),
                 "label": q("要我保密、離開教會嗎？", "Must I keep secrets / leave church?", "Bảo tôi giữ bí mật／rời Hội Thánh?", "Haruskah aku rahasia / tinggalkan gereja?"),
                 "creed": q("切斷家人、神化領袖、唯一真教會＝警訊。", "Cutting family, deifying leaders, 'only true church' = warning.", "Cắt gia đình, thần thánh hóa lãnh đạo, 'Hội Thánh thật duy nhất' = cảnh báo.", "Memutus keluarga, mendewakan pemimpin, 'satu-satunya gereja benar' = peringatan."),
                 "steps": q("健康信仰在公開牧養中扎根。", "Healthy faith roots in open pastoral care.", "Đức tin khỏe mạnh bám rễ nơi chăn bầy công khai.", "Iman sehat berakar dalam penggembalaan terbuka."),
                 "worship": q("下主日完整宣認信經。", "Next Sunday confess the whole Creed.", "Chúa Nhật sau xưng cả Tín điều.", "Minggu depan mengaku seluruh Pengakuan."),
                 "join": q("離開控制性團體要請牧者陪伴。", "Leaving controlling groups needs pastoral accompaniment.", "Rời nhóm kiểm soát cần mục sư đồng hành.", "Meninggalkan kelompok mengontrol butuh pendampingan gembala.")},
            ],
            "care_note": q("💛 不嘲笑受騙者；不把宗派差異說成異端；要警醒不要疑神疑鬼。", "💛 Do not mock the deceived; denomination ≠ heresy; watchful, not paranoid.", "💛 Không chế nhạo người bị lừa; hệ phái ≠ dị giáo; cảnh giác, không đa nghi.", "💛 Jangan mencemooh yang tertipu; denominasi ≠ bidat; waspada, bukan paranoid."),
        },
        "grad_card": {
            "intro": q("🎓 T3 認信路走完：守住核心，再往 T4 穿戴架。", "🎓 T3 confession path complete: hold the core, then on to T4 armor rack.", "🎓 Lộ trình xưng tín T3 xong: giữ lõi, rồi tới giá trang bị T4.", "🎓 Jalan pengakuan T3 selesai: pegang inti, lalu ke rak perlengkapan T4."),
            "back_t3": q("回看 T3 認信路", "Back to T3 Confession Path", "Về Lộ trình Xưng tín T3", "Kembali ke Jalan Pengakuan T3"),
            "go_t4": q("前往 T4 穿戴架", "Go to T4 Armor Rack", "Đến Giá trang bị T4", "Menuju Rak Perlengkapan T4"),
            "href_t3": "../../t4_t3_landing.html",
            "href_t4": "../../t4_t4_landing.html",
        },
        "hero_lead": q("全篇 22 步走一次，站在位置 5 守望：守住核心，不疑神疑鬼。", "Walk all 22 steps; stand watch at Position 5: hold the core, not paranoia.", "Đi đủ 22 bước; đứng canh ở Vị trí 5: giữ lõi, không đa nghi.", "Jalani 22 langkah; berjaga di Posisi 5: pegang inti, bukan paranoia."),
        "worship_bridge": q("⛪ 主日對應：全篇宣信、讀經查考、有疑問問牧者。（依所屬教會程序）", "⛪ Sunday: whole-Creed confession, Scripture checking, ask your pastor. (Follow your church.)", "⛪ Chúa Nhật: xưng cả Tín điều, tra Kinh, hỏi mục sư. (Theo Hội Thánh.)", "⛪ Minggu: mengaku seluruh Pengakuan, memeriksa Alkitab, tanya gembala. (Ikuti gereja.)"),
        "take_home": q("三問守門：耶穌？得救？保密離開？", "Three-question gate: Jesus? Salvation? Secret leave?", "Ba câu hỏi cửa: Giê-xu? Cứu rỗi? Bí mật／rời?", "Tiga pertanyaan pintu: Yesus? Keselamatan? Rahasia pergi?"),
        "micro_theater": q("🛡️ 走完 22 步 → 三問過一遍 → 說「我信…阿們」。", "🛡️ Finish 22 steps → run three questions → say 'I believe… Amen'.", "🛡️ Xong 22 bước → ba câu hỏi → nói 'Tôi tin… A-men'.", "🛡️ Selesai 22 langkah → tiga pertanyaan → ucapkan 'Aku percaya… Amin'."),
        "one_action": q("這週若聽到新教導，先過三問；有疑就問牧者。下主日完整宣認信經。", "If you hear a new teaching this week, run three questions; ask a pastor if unsure. Confess the whole Creed next Sunday.", "Tuần này nếu nghe dạy mới, qua ba câu hỏi; nghi thì hỏi mục sư. Chúa Nhật sau xưng cả Tín điều.", "Minggu ini jika dengar ajaran baru, lewatkan tiga pertanyaan; ragu tanya gembala. Minggu depan mengaku seluruh Pengakuan."),
        "prayer_std": q("主啊，謝謝你賜下信經幫助我們守住核心。教我們警醒卻不疑神疑鬼，在公開有牧養的教會裡成長。阿們。", "Lord, thank You for the Creed that helps us hold the core. Teach us to be watchful without paranoia, growing in open, shepherded church. Amen.", "Lạy Chúa, cảm tạ Tín điều giúp chúng con giữ lõi. Xin dạy cảnh giác mà không đa nghi, lớn lên trong Hội Thánh công khai có chăn bầy. A-men.", "Tuhan, terima kasih atas Pengakuan yang menolong kami memegang inti. Ajar kami waspada tanpa paranoia, bertumbuh di gereja terbuka yang digembalakan. Amin."),
        "prayer_short": q("主啊，教我守住核心。阿們。", "Lord, teach me to hold the core. Amen.", "Lạy Chúa, xin dạy con giữ lõi. A-men.", "Tuhan, ajar aku memegang inti. Amin."),
        "confess_card": {
            "storage_key": "b100_t3_l10_note",
            "title": q("🌿 守門三問小卡", "🌿 Three-Question Guard Card", "🌿 Thẻ Ba Câu Hỏi Canh Cửa", "🌿 Kartu Tiga Pertanyaan Penjaga"),
            "prompt": q("寫下一個你想查考的教導，或要請教牧者的問題：", "Note one teaching to examine, or a question for your pastor:", "Ghi một lời dạy cần tra xét, hoặc câu hỏi hỏi mục sư:", "Tuliskan satu ajaran untuk diperiksa, atau pertanyaan bagi gembala:"),
            "placeholder": q("主啊，關於＿＿我想查考；求你給我智慧與牧者陪伴。", "Lord, about ___ I want to examine; give wisdom and pastoral care.", "Lạy Chúa, về ___ con muốn tra xét; xin ban khôn ngoan và mục sư đồng hành.", "Tuhan, tentang ___ ingin kuperiksa; berilah hikmat dan pendampingan gembala."),
            "save_hint": q("只保存在你的本機瀏覽器，不會上傳。", "Saved only locally; never uploaded.", "Chỉ lưu cục bộ; không tải lên.", "Hanya tersimpan lokal; tidak diunggah."),
            "care_note": q("那在你們裡面的更大。", "Greater is He who is in you.", "Đấng ở trong các con lớn hơn.", "Ia yang di dalam kamu lebih besar."),
        },
        "action48": {
            "storage_key": "b100_t3_l10_action48",
            "label": q("48 小時行動打卡", "48-hour action check-in", "Đánh dấu hành động 48 giờ", "Centang aksi 48 jam"),
            "done": q("已完成：三問＋全篇宣信！", "Done: three questions + whole Creed!", "Đã xong: ba câu hỏi + xưng cả Tín điều!", "Selesai: tiga pertanyaan + seluruh Pengakuan!"),
            "todo": q("尚未打卡——過一次三問或完整宣信即可", "Not yet—run three questions or confess the whole Creed once", "Chưa—qua ba câu hỏi hoặc xưng cả Tín điều một lần", "Belum—lewati tiga pertanyaan atau mengaku seluruh Pengakuan sekali"),
        },
        "highlight_cards": [
            {"title": q("試驗諸靈", "Test the spirits", "Thử các thần", "Uji roh-roh"), "body": q("不可都信；先認識真的。", "Believe not every spirit; know the real first.", "Chớ tin mọi thần; quen cái thật trước.", "Jangan percaya setiap roh; kenali yang asli dulu.")},
            {"title": q("庇哩亞", "Bereans", "Bê-rê", "Berea"), "body": q("甘心領受，天天查經。", "Receive readily; search daily.", "Sẵn lòng chịu lấy; tra Kinh hằng ngày.", "Terima dengan rela; selidiki setiap hari.")},
            {"title": q("更大", "Greater", "Lớn hơn", "Lebih besar"), "body": q("那在你們裡面的更大。", "Greater is He who is in you.", "Đấng ở trong các con lớn hơn.", "Ia yang di dalam kamu lebih besar.")},
        ],
        "gestures": [
            {"step": 1, "title": q("全篇回顧｜22 步", "Full review · 22 steps", "Ôn toàn bộ · 22 bước", "Ulasan penuh · 22 langkah"),
             "cue": q("位置 1→5 走完再說阿們", "Positions 1→5 then Amen", "Vị trí 1→5 rồi A-men", "Posisi 1→5 lalu Amin"),
             "verse_ref": "1 John 4:1", "desc": q("守住核心，站在門口守望。", "Hold the core; stand watch at the gate.", "Giữ lõi; đứng canh nơi cửa.", "Pegang inti; berjaga di pintu.")},
        ],
        "child": _compact_child(
            "今天記住三問：耶穌？得救？保密離開？",
            "Remember three questions today: Jesus? Salvation? Secret leave?",
            "Hôm nay nhớ ba câu hỏi: Giê-xu? Cứu rỗi? Bí mật／rời?",
            "Hari ini ingat tiga pertanyaan: Yesus? Keselamatan? Rahasia pergi?",
        ),
        "advance": {
            **_base_advance(),
            "tensions": [
                {"title": q("① 守住核心 vs 尊重不同", "1. Hold core vs respect differences", "1. Giữ lõi vs tôn trọng khác biệt", "1. Pegang inti vs hormati perbedaan"),
                 "body": q("信經是共同根基；宗派差異不是自動等於異端。", "The Creed is shared foundation; denominational differences are not automatic heresy.", "Tín điều là nền chung; khác hệ phái không tự động là dị giáo.", "Pengakuan adalah fondasi bersama; perbedaan denominasi bukan otomatis bidat.")},
                {"title": q("② 警醒 vs 疑神疑鬼", "2. Watchful vs paranoid", "2. Cảnh giác vs đa nghi", "2. Waspada vs paranoid"),
                 "body": q("安全感來自認識真福音，不是蒐集異端清單。", "Security comes from knowing the true gospel, not collecting heresy lists.", "An toàn đến từ quen phúc âm thật, không từ sưu tầm danh sách dị giáo.", "Keamanan datang dari mengenal injil yang benar, bukan mengumpulkan daftar bidat.")},
            ],
        },
        "appendix": _base_appendix(
            [
                q("① 全篇 22 步回顧（10 分）", "1) Full 22-step review (10 min)", "1) Ôn đủ 22 bước (10 phút)", "1) Ulasan 22 langkah (10 mnt)"),
                q("② 三問辨別台（10 分）", "2) Three-question desk (10 min)", "2) Bàn ba câu hỏi (10 phút)", "2) Meja tiga pertanyaan (10 mnt)"),
                q("③ 共讀＋公開宣信對照（8 分）", "3) Reading + public confession link (8 min)", "3) Đọc + đối chiếu xưng tín công khai (8 phút)", "3) Baca + tautan pengakuan publik (8 mnt)"),
                q("④ 畢業接力＋禱告（7 分）", "4) Graduation relay + prayer (7 min)", "4) Chuyển giao tốt nghiệp + cầu nguyện (7 phút)", "4) Estafet kelulusan + doa (7 mnt)"),
            ],
            q("🛡️ 不嘲笑受騙者；不把宗派當異端；不製造末日恐慌；離開控制性團體需牧者陪伴。", "🛡️ Do not mock the deceived; denomination ≠ heresy; no end-time panic; leaving controlling groups needs pastoral care.", "🛡️ Không chế nhạo người bị lừa; hệ phái ≠ dị giáo; không gây hoảng tận thế; rời nhóm kiểm soát cần mục sư.", "🛡️ Jangan mencemooh yang tertipu; denominasi ≠ bidat; tanpa panik akhir zaman; meninggalkan kelompok mengontrol butuh gembala."),
        ),
    }
    en = f"""<h2>Hold the Core: From I Believe to Amen / L10 Guard &middot; Lesson 10 of 10</h2>
<section class="b100r-sec tone-plain"><h3>1. Opening: Whole Creed, Standing Watch</h3>
<p>Walk all <strong>22 steps</strong>, then stay at <strong>Position 5</strong> to watch. One line: <strong>Hold the core; do not become paranoid.</strong></p>
<blockquote class="b100r-verse">Beloved, believe not every spirit, but try the spirits…</blockquote>
</section>
<section class="b100r-sec tone-worship"><h3>2. To Confess Is to Worship: Open &amp; Shepherded</h3>
<p>Public confession, Scripture that can be checked, and pastoral care. Follow your church's order.</p>
</section>
<section class="b100r-sec tone-word"><h3>3. Scripture &amp; Faith Context</h3>
<p>{_vr(verses,"62:4:1","en")} — "{_vt(verses,"62:4:1","kjv")}". {_vr(verses,"44:17:11","en")} — "{_vt(verses,"44:17:11","kjv")}". {_vr(verses,"62:4:4","en")} — "{_vt(verses,"62:4:4","kjv")}".</p>
<ol><li>Hold the core; respect denominational differences.</li><li>Be watchful, not paranoid—know the real gospel first.</li></ol>
</section>
<section class="b100r-sec tone-walk"><h3>4. First Steps</h3>
<ul><li>Run three questions on any new teaching.</li><li>Confess the whole Creed next Sunday.</li></ul>
</section>
<section class="b100r-sec tone-plain"><h3>5. Source Highlights</h3>
<ul><li>Creed as guardrail; denomination / extreme / heresy / cult distinctions.</li></ul>
<h4>Memory Verses (KJV)</h4>
<blockquote class="b100r-verse">"{_vt(verses,"62:4:1","kjv")}" ({_vr(verses,"62:4:1","en")})</blockquote>
<blockquote class="b100r-verse">"{_vt(verses,"44:17:11","kjv")}" ({_vr(verses,"44:17:11","en")})</blockquote>
<blockquote class="b100r-verse">"{_vt(verses,"62:4:4","kjv")}" ({_vr(verses,"62:4:4","en")})</blockquote>
</section>
<section class="b100r-sec tone-care"><h3>6. Pastoral Care: Guard Without Shutting Out</h3>
<ul><li>Do not mock the deceived.</li><li>Denomination is not heresy.</li><li>Leaving controlling groups needs pastoral accompaniment.</li><li>Heavy disclosures: receive, do not probe, refer.</li></ul>
</section>"""
    vi = f"""<h2>Giữ lõi: Từ Tôi tin đến A-men / L10 Canh giữ &middot; Bài 10 / 10</h2>
<section class="b100r-sec tone-plain"><h3>1. Mở đầu: Cả tín điều, đứng canh</h3>
<p>Đi đủ <strong>22 bước</strong>, rồi ở lại <strong>Vị trí 5</strong> canh cửa. Một câu: <strong>Giữ lõi; đừng đa nghi.</strong></p>
<blockquote class="b100r-verse">Hỡi những kẻ rất yêu dấu, chớ tin mọi thần, nhưng hãy thử cho biết các thần…</blockquote>
</section>
<section class="b100r-sec tone-worship"><h3>2. Xưng tín là thờ phượng: Công khai có chăn bầy</h3>
<p>Xưng tín công khai, Kinh Thánh có thể tra xét, có mục sư chăn bầy. Theo Hội Thánh bạn.</p>
</section>
<section class="b100r-sec tone-word"><h3>3. Kinh Thánh &amp; Bối cảnh</h3>
<p>{_vr(verses,"62:4:1","vi")} — "{_vt(verses,"62:4:1","vi1934")}". {_vr(verses,"44:17:11","vi")} — "{_vt(verses,"44:17:11","vi1934")}". {_vr(verses,"62:4:4","vi")} — "{_vt(verses,"62:4:4","vi1934")}".</p>
<ol><li>Giữ lõi; tôn trọng khác biệt hệ phái.</li><li>Cảnh giác, không đa nghi—quen phúc âm thật trước.</li></ol>
</section>
<section class="b100r-sec tone-walk"><h3>4. Tân tín hữu bước đi</h3>
<ul><li>Ba câu hỏi với mọi lời dạy mới.</li><li>Chúa Nhật sau xưng cả Tín điều.</li></ul>
</section>
<section class="b100r-sec tone-plain"><h3>5. Trọng tâm giáo trình gốc</h3>
<ul><li>Tín điều như lan can; phân biệt hệ phái／cực đoan／dị giáo／tà giáo.</li></ul>
<h4>Câu gốc (VI 1934)</h4>
<blockquote class="b100r-verse">"{_vt(verses,"62:4:1","vi1934")}" ({_vr(verses,"62:4:1","vi")})</blockquote>
<blockquote class="b100r-verse">"{_vt(verses,"44:17:11","vi1934")}" ({_vr(verses,"44:17:11","vi")})</blockquote>
<blockquote class="b100r-verse">"{_vt(verses,"62:4:4","vi1934")}" ({_vr(verses,"62:4:4","vi")})</blockquote>
</section>
<section class="b100r-sec tone-care"><h3>6. Nhắc nhở chăn bầy</h3>
<ul><li>Không chế nhạo người bị lừa.</li><li>Hệ phái không phải dị giáo.</li><li>Rời nhóm kiểm soát cần mục sư đồng hành.</li><li>Chia sẻ nặng: đón nhận, không gặng hỏi, chuyển tuyến.</li></ul>
</section>"""
    id_ = f"""<h2>Pegang Inti: Dari Aku Percaya sampai Amin / L10 Berjaga &middot; Pelajaran 10 dari 10</h2>
<section class="b100r-sec tone-plain"><h3>1. Pembuka: Seluruh Pengakuan, Berjaga</h3>
<p>Jalani semua <strong>22 langkah</strong>, lalu tinggal di <strong>Posisi 5</strong> berjaga. Satu kalimat: <strong>Pegang inti; jangan menjadi paranoid.</strong></p>
<blockquote class="b100r-verse">Saudara-saudara yang kekasih, janganlah percaya akan setiap roh, tetapi ujilah roh-roh…</blockquote>
</section>
<section class="b100r-sec tone-worship"><h3>2. Mengaku Iman adalah Menyembah: Terbuka &amp; Digembalakan</h3>
<p>Pengakuan publik, Alkitab yang dapat diperiksa, dan penggembalaan. Ikuti tata gereja Anda.</p>
</section>
<section class="b100r-sec tone-word"><h3>3. Alkitab &amp; Konteks Iman</h3>
<p>{_vr(verses,"62:4:1","id")} — "{_vt(verses,"62:4:1","id_ayt")}". {_vr(verses,"44:17:11","id")} — "{_vt(verses,"44:17:11","id_ayt")}". {_vr(verses,"62:4:4","id")} — "{_vt(verses,"62:4:4","id_ayt")}".</p>
<ol><li>Pegang inti; hormati perbedaan denominasi.</li><li>Waspada, bukan paranoid—kenali injil yang benar dulu.</li></ol>
</section>
<section class="b100r-sec tone-walk"><h3>4. Langkah Awal</h3>
<ul><li>Tiga pertanyaan untuk setiap ajaran baru.</li><li>Minggu depan mengaku seluruh Pengakuan.</li></ul>
</section>
<section class="b100r-sec tone-plain"><h3>5. Sorotan Materi Sumber</h3>
<ul><li>Pengakuan sebagai pagar; bedakan denominasi / ekstrem / bidat / kultus.</li></ul>
<h4>Ayat Hafalan (ID AYT)</h4>
<blockquote class="b100r-verse">"{_vt(verses,"62:4:1","id_ayt")}" ({_vr(verses,"62:4:1","id")})</blockquote>
<blockquote class="b100r-verse">"{_vt(verses,"44:17:11","id_ayt")}" ({_vr(verses,"44:17:11","id")})</blockquote>
<blockquote class="b100r-verse">"{_vt(verses,"62:4:4","id_ayt")}" ({_vr(verses,"62:4:4","id")})</blockquote>
</section>
<section class="b100r-sec tone-care"><h3>6. Penggembalaan: Berjaga tanpa Menutup Pintu</h3>
<ul><li>Jangan mencemooh yang tertipu.</li><li>Denominasi bukan bidat.</li><li>Meninggalkan kelompok mengontrol butuh pendampingan gembala.</li><li>Cerita berat: terima, jangan mengorek, rujuk.</li></ul>
</section>"""
    write_pack(unit, pack)
    write_reading_i18n(unit, {
        "en": {"summary": "Full lesson text (quiet reading)", "meta": "~1100 words · ~7 min", "html": en},
        "vi": {"summary": "Bai doc day du", "meta": "~1000 tu · ~7 phut", "html": vi},
        "id": {"summary": "Bacaan lengkap", "meta": "~1000 kata · ~7 menit", "html": id_},
    }, expected_sections=6)


def main() -> None:
    verses = load_canon_verses()
    build_l8(verses)
    build_l9(verses)
    build_l10(verses)
    print("DONE L8–L10 runtime emit")


if __name__ == "__main__":
    main()
