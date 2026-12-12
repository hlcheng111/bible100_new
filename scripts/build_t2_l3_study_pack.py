# -*- coding: utf-8 -*-
"""Build T4-T2-L3 study pack (Thy kingdom come). Run: python scripts/build_t2_l3_study_pack.py"""
from __future__ import annotations

from _t2_three_wills_common import (
    base_pack_shell,
    load_canon_verses,
    q,
    safety_appendix_common,
    scripture_from_key,
    write_pack,
)

UNIT_ID = "T4-T2-L3"
HERO = "assets/t2/T4-T2-L3_hero_notext.webp"
CHILD = "assets/t2/kids/T4-T2-L3_child_story.webp"
KEYS = ("40:6:10", "40:6:33", "45:14:17", "41:1:15")


def main() -> None:
    verses = load_canon_verses()
    for k in KEYS:
        if k not in verses:
            raise KeyError(k)
    pack = base_pack_shell(
        unit_id=UNIT_ID,
        title=q("願你的國降臨", "Your Kingdom Come", "Nước Cha được đến", "Datanglah Kerajaan-Mu"),
        hero=HERO,
        child=CHILD,
        gallery=["../../images/t4/t2/v3/v3_s024_steps_2_4.jpg"],
        scripture_primary=scripture_from_key(verses, "40:6:10"),
        memory_keys=list(KEYS),
        can_do=q(
            "能說明神的國是神作王掌權，並為一件「我還自己作王」的事禱告；主日聽道時記下一句可讓神作王的話。",
            "Explain that God's kingdom is God's reign, pray over one area where I still rule myself, and note one Sunday Word for God to reign.",
            "Giải thích nước Chúa là Chúa trị vì, cầu cho một chỗ mình còn tự làm vua, và ghi một câu Chúa Nhật để Chúa trị vì.",
            "Menjelaskan kerajaan Allah adalah pemerintahan Allah, berdoa untuk satu area di mana aku masih berkuasa sendiri, dan mencatat satu firman Minggu agar Allah memerintah.",
        ),
        hymn_refs=[
            q("《國度降臨》", "Your Kingdom Come", "Nguyện nước Chúa đến", "Datanglah Kerajaan-Mu"),
            q("《這是耶和華所定的日子》", "This Is the Day", "Đây là ngày Chúa làm", "Inilah Hari yang Diciptakan TUHAN"),
            q("《奇異恩典》", "Amazing Grace", "Ân Điển Lạ Lùng", "Anugerah yang Mengagumkan"),
        ],
        rag_boundary=q(
            "不談政黨時事；不把國度講成速成奇蹟；不用「國度要求」控制人。",
            "No party politics; do not sell the kingdom as instant miracles; do not control people with 'kingdom demands.'",
            "Không chính trị đảng; không biến nước Chúa thành phép lạ tức thì; không dùng 'yêu cầu nước Chúa' để kiểm soát.",
            "Tanpa politik partai; jangan jual kerajaan sebagai mujizat instan; jangan kendalikan orang dengan 'tuntutan kerajaan.'",
        ),
    )
    pack["slides"] = [
        {"slide_no": 1, "layout": "hero", "title": q("請神作王", "Invite God to reign", "Mời Chúa trị vì", "Undang Allah memerintah"),
         "bullets": {"zh-Hant": ["國＝掌權", "心・家・教會・世界"], "en": ["Kingdom = reign", "Heart · home · church · world"], "vi": ["Nước = trị vì", "Lòng · nhà · hội · thế giới"], "id": ["Kerajaan = pemerintahan", "Hati · rumah · gereja · dunia"]},
         "speaker_note": q("不是地圖領土，是神作王。", "Not map territory—God's reign.", "Không phải lãnh thổ bản đồ—Chúa trị vì.", "Bukan wilayah peta—pemerintahan Allah.")},
        {"slide_no": 2, "layout": "content", "title": q("第 3 步手勢", "Step 3 Gesture", "Động tác bước 3", "Gestur langkah 3"),
         "bullets": {"zh-Hant": ["王冠舉頂", "降至肚腹＝降臨"], "en": ["Crown at head", "Lower to belly = come"], "vi": ["Vương miện trên đầu", "Hạ bụng = đến"], "id": ["Mahkota di kepala", "Turun ke perut = datang"]},
         "speaker_note": q("慢慢降下，臨到生命中心。", "Lower slowly to life's center.", "Hạ chậm vào trung tâm sự sống.", "Turunkan pelan ke pusat hidup.")},
        {"slide_no": 3, "layout": "content", "title": q("主日讀經聽道", "Sunday Word", "Đọc Kinh & nghe đạo", "Firman Minggu"),
         "bullets": {"zh-Hant": ["神說話", "我願被改變"], "en": ["God speaks", "I welcome change"], "vi": ["Chúa phán", "Tôi muốn đổi mới"], "id": ["Allah berbicara", "Aku mau diubah"]},
         "speaker_note": q("依教會程序；不為政黨站台。", "Follow church order; no party platform.", "Theo hội thánh; không đứng đảng.", "Ikuti gereja; tanpa panggung partai.")},
        {"slide_no": 4, "layout": "content", "title": q("已經／尚未", "Already / Not yet", "Đã đến / Chưa trọn", "Sudah / Belum"),
         "bullets": {"zh-Hant": ["在耶穌裡已來", "仍盼望完全"], "en": ["Already in Jesus", "Still hope for fullness"], "vi": ["Đã đến trong Chúa Jêsus", "Vẫn mong trọn vẹn"], "id": ["Sudah dalam Yesus", "Masih menanti kepenuhan"]},
         "speaker_note": q("一邊經歷，一邊盼望。", "Experience and hope together.", "Vừa trải nghiệm vừa hy vọng.", "Alami dan berharap bersama.")},
        {"slide_no": 5, "layout": "content", "title": q("先求祂的國", "Seek first the kingdom", "Trước hãy tìm nước Chúa", "Carilah dahulu kerajaan"),
         "bullets": {"zh-Hant": ["太 6:33", "作鹽作光"], "en": ["Matt 6:33", "Salt & light"], "vi": ["Mat 6:33", "Muối & ánh sáng"], "id": ["Mat 6:33", "Garam & terang"]},
         "speaker_note": q("神掌權在先，供應在後。", "God's reign first, provision after.", "Chúa trị vì trước, cung ứng sau.", "Pemerintahan Allah dulu, penyediaan kemudian.")},
    ]
    pack["flashcards"] = [
        {"id": "t2l3-fc-1", "verse_key": "40:6:10", "front": q("第二願是什麼？", "What is the second petition?", "Nguyện thứ hai?", "Permohonan kedua?"), "back": q("願你的國降臨。", "Thy kingdom come.", "Nước Cha được đến.", "Datanglah kerajaan-Mu.")},
        {"id": "t2l3-fc-2", "verse_key": "40:6:33", "front": q("要先求什麼？", "Seek first what?", "Trước hãy tìm gì?", "Carilah dahulu apa?"), "back": q("先求祂的國和祂的義。", "Seek first His kingdom and righteousness.", "Tìm nước Đức Chúa Trời và sự công bình.", "Carilah dahulu Kerajaan dan kebenaran-Nya.")},
        {"id": "t2l3-fc-3", "verse_key": "45:14:17", "front": q("神的國在乎？", "The kingdom consists in?", "Nước Chúa tại?", "Kerajaan Allah tentang?"), "back": q("公義、和平，並聖靈中的喜樂。", "Righteousness, peace, and joy in the Holy Ghost.", "Công bình, bình an, vui vẻ bởi Đức Thánh Linh.", "Kebenaran, damai, dan sukacita dalam Roh Kudus.")},
        {"id": "t2l3-fc-4", "verse_key": "41:1:15", "front": q("耶穌開始傳道說？", "Jesus began preaching:", "Chúa Jêsus bắt đầu giảng:", "Yesus mulai memberitakan:"), "back": q("神的國近了。你們當悔改，信福音！", "The kingdom of God is at hand: repent… believe the gospel.", "Nước Đức Chúa Trời đã đến gần; hãy ăn năn và tin Tin Lành.", "Kerajaan Allah sudah dekat. Bertobatlah dan percayalah kepada Injil!")},
    ]
    pack["quiz"] = [
        {"id": "t2l3-q1", "verse_key": "40:6:10",
         "question": q("「國」在本課主要指？", "In this lesson, 'kingdom' mainly means?", "Trong bài này 'nước' chủ yếu nghĩa?", "Dalam pelajaran ini 'kerajaan' terutama berarti?"),
         "options": {"zh-Hant": ["神作王掌權", "一塊地圖領土", "某個政黨執政", "速成奇蹟配方"], "en": ["God's reign", "A map territory", "A political party in power", "An instant-miracle formula"], "vi": ["Chúa trị vì", "Lãnh thổ trên bản đồ", "Một đảng cầm quyền", "Công thức phép lạ tức thì"], "id": ["Pemerintahan Allah", "Wilayah di peta", "Partai berkuasa", "Formula mujizat instan"]},
         "answer_index": 0, "explanation": q("國＝神愛護子民、子民擁戴祂為王。", "Kingdom = God cares for His people; they crown Him King.", "Nước = Chúa yêu dân; dân tôn Ngài làm Vua.", "Kerajaan = Allah memelihara umat; umat mengakui-Nya Raja.")},
        {"id": "t2l3-q2", "verse_key": "41:1:15",
         "question": q("「已經／尚未」是指？", "'Already / not yet' means?", "'Đã đến / chưa trọn' nghĩa?", "'Sudah / belum' berarti?"),
         "options": {"zh-Hant": ["在耶穌裡已來，仍盼望完全", "國度永遠不會來", "一信就立刻沒有苦難", "必須加入某黨"], "en": ["Already in Jesus, still hope for fullness", "The kingdom will never come", "Faith instantly ends all suffering", "Must join a party"], "vi": ["Đã đến trong Chúa Jêsus, vẫn mong trọn", "Nước sẽ không bao giờ đến", "Tin là hết khổ ngay", "Phải vào một đảng"], "id": ["Sudah dalam Yesus, masih menanti kepenuhan", "Kerajaan takkan datang", "Iman langsung hilangkan penderitaan", "Harus masuk partai"]},
         "answer_index": 0, "explanation": q("一邊經歷，一邊盼望。", "We experience and hope together.", "Vừa trải nghiệm vừa hy vọng.", "Kita alami dan berharap bersama.")},
        {"id": "t2l3-q3", "verse_key": "40:6:33",
         "question": q("三願四求的次序提醒我們？", "The order of petitions reminds us?", "Thứ tự ba nguyện bốn cầu nhắc?", "Urutan permohonan mengingatkan?"),
         "options": {"zh-Hant": ["神掌權在先，供應在後", "先求財富再談神", "先批評政府再說禱告", "先比較教會再敬拜"], "en": ["God's reign first, provision after", "Wealth first, God later", "Critique government before prayer", "Compare churches before worship"], "vi": ["Chúa trị vì trước, cung ứng sau", "Giàu trước, Chúa sau", "Phê bình chính phủ trước khi cầu", "So hội thánh trước khi thờ"], "id": ["Pemerintahan Allah dulu, penyediaan kemudian", "Kekayaan dulu, Allah kemudian", "Kritik pemerintah sebelum doa", "Bandingkan gereja sebelum ibadah"]},
         "answer_index": 0, "explanation": q("先求祂的國和祂的義。", "Seek first His kingdom and His righteousness.", "Trước hãy tìm nước Ngài và sự công bình.", "Carilah dahulu Kerajaan dan kebenaran-Nya.")},
        {"id": "t2l3-q4", "verse_key": "45:14:17",
         "question": q("為在位者禱告時應避免？", "When praying for authorities, avoid?", "Khi cầu cho người cầm quyền, tránh?", "Saat mendoakan penguasa, hindari?"),
         "options": {"zh-Hant": ["點名政黨與時事站台", "引提前 2:1–2 溫柔代求", "求敬虔平安度日", "為社會有益的事祈求"], "en": ["Naming parties and political platforms", "Gently citing 1 Tim 2:1–2", "Asking for a quiet godly life", "Praying for the common good"], "vi": ["Nêu đảng và lập trường thời sự", "Dịu dàng dẫn 1 Ti 2:1–2", "Cầu đời sống tin kính bình an", "Cầu điều ích cho xã hội"], "id": ["Menamai partai dan platform politik", "Mengutip 1 Tim 2:1–2 dengan lembut", "Memohon hidup saleh yang tenang", "Mendoakan kebaikan bersama"]},
         "answer_index": 0, "explanation": q("小組成為不同立場都能安心的地方。", "Keep the group safe for people of different views.", "Giữ nhóm an toàn cho mọi lập trường.", "Jaga kelompok aman bagi pandangan berbeda.")},
    ]
    pack["proto_content"] = {
        "hero_lead": q("第二願：願你的國降臨——請神在我心、我家、教會與世界作王。", "Second petition: Your kingdom come—invite God to reign in heart, home, church, and world.", "Nguyện hai: Nước Cha được đến—mời Chúa trị vì trong lòng, nhà, hội thánh và thế giới.", "Permohonan kedua: Datanglah kerajaan-Mu—undang Allah memerintah di hati, rumah, gereja, dan dunia."),
        "worship_bridge": q("⛪ 主日對應：讀經與證道——讓神的話作王。（依所屬教會程序）", "⛪ Sunday: Scripture & sermon—let God's Word reign. (Follow your church's order.)", "⛪ Chúa Nhật: Đọc Kinh & giảng—để lời Chúa trị vì. (Theo hội thánh.)", "⛪ Minggu: Firman & khotbah—biarkan firman Allah memerintah. (Ikuti tata gereja.)"),
        "take_home": q("神的國＝神作王。寫下一處「我還自己作王」的地方，每天一句：請你作王。", "Kingdom = God's reign. Write one place where I still rule myself; pray daily: please reign here.", "Nước Chúa = Chúa trị vì. Viết một chỗ mình còn tự làm vua; mỗi ngày: xin Ngài trị vì.", "Kerajaan = pemerintahan Allah. Tulis satu area di mana aku masih berkuasa; doa harian: perintahlah di sini."),
        "micro_theater": q("👑 第 3 步：王冠舉頂 → 慢慢降到肚腹（降臨）。", "👑 Step 3: crown at head → slowly lower to the belly (come).", "👑 Bước 3: vương miện trên đầu → hạ chậm xuống bụng (đến).", "👑 Langkah 3: mahkota di kepala → turunkan pelan ke perut (datang)."),
        "one_action": q("寫下一處「自己作王」的事，每天禱告；主日聽道記下一句帶回家。", "Write one self-rule area; pray daily; on Sunday note one line to take home.", "Viết một chỗ tự trị; cầu mỗi ngày; Chúa Nhật ghi một câu mang về.", "Tulis satu area kuasa diri; doa harian; pada Minggu catat satu kalimat dibawa pulang."),
        "prayer_std": q("天上的父，願你的國降臨。求你在我心裡作王，也在我家與教會中掌權；教導我們先求你的國和你的義。阿們。", "Father in heaven, thy kingdom come. Reign in my heart, home, and church; teach us to seek first Your kingdom and righteousness. Amen.", "Cha trên trời, nước Cha được đến. Xin trị vì trong lòng, nhà và hội thánh; dạy chúng tôi trước tìm nước và sự công bình Ngài. A-men.", "Bapa di surga, datanglah kerajaan-Mu. Perintahlah di hatiku, rumah, dan gereja; ajar kami mencari dahulu kerajaan dan kebenaran-Mu. Amin."),
        "prayer_short": q("神啊，請你在＿＿這件事上作王。阿們。", "God, please reign in ___ today. Amen.", "Đức Chúa Trời ơi, xin trị vì trong việc ___. A-men.", "Allah, perintahlah dalam hal ___ hari ini. Amin."),
        "kingdom_cards": {
            "intro": q("點選兩張國度卡：已經來了／尚未完全；芥菜種／麵酵。", "Tap kingdom cards: already / not yet; mustard seed / yeast.", "Chạm thẻ nước Chúa: đã đến / chưa trọn; hạt cải / men.", "Ketuk kartu kerajaan: sudah / belum; biji sesawi / ragi."),
            "items": [
                {"id": "already", "front": q("已經來了", "Already", "Đã đến", "Sudah datang"), "back": q("在耶穌裡，神的國臨到我們了。", "In Jesus, the kingdom has come upon us.", "Trong Chúa Jêsus, nước Đức Chúa Trời đã đến.", "Dalam Yesus, kerajaan telah datang kepada kita.")},
                {"id": "notyet", "front": q("尚未完全", "Not yet", "Chưa trọn", "Belum penuh"), "back": q("世界仍有苦難；我們一邊經歷一邊盼望。", "Suffering remains; we experience and hope together.", "Thế giới còn khổ; vừa trải nghiệm vừa hy vọng.", "Penderitaan masih ada; kita alami dan berharap bersama.")},
                {"id": "mustard", "front": q("芥菜種", "Mustard seed", "Hạt cải", "Biji sesawi"), "back": q("開始很小，卻會長成別人的庇蔭。", "Starts tiny, grows into shelter for others.", "Bắt đầu nhỏ, lớn thành bóng mát cho người khác.", "Mulai kecil, tumbuh menjadi naungan bagi orang lain.")},
                {"id": "yeast", "front": q("麵酵", "Yeast", "Men", "Ragi"), "back": q("安靜從裡面影響，祝福全團。", "Quietly works from within to bless the whole.", "Lặng lẽ từ trong ảnh hưởng cả khối.", "Bekerja diam dari dalam memberkati seluruh adonan.")},
            ],
        },
        "reign_prompt": {
            "intro": q("寫下一個「我還自己作王」的地方（時間、金錢、脾氣、手機……）。", "Write one place where I still reign myself (time, money, temper, phone…).", "Viết một chỗ mình còn tự làm vua (thời gian, tiền, tính khí, điện thoại…).", "Tulis satu area di mana aku masih berkuasa sendiri (waktu, uang, amarah, ponsel…)."),
            "storage_key": "b100_t2_l3_reign",
        },
        "prayer_card": {
            "storage_key": "b100_t2_l3_prayer",
            "title": q("🕊️ 請神作王禱告小卡", "🕊️ Invite-God-to-reign card", "🕊️ Thẻ mời Chúa trị vì", "🕊️ Kartu undang Allah memerintah"),
            "prompt": q("用一句話請神在那件事上作王：", "In one line, invite God to reign there:", "Một câu mời Chúa trị vì tại đó:", "Dalam satu kalimat, undang Allah memerintah di situ:"),
            "placeholder": q("神啊，請你在＿＿這件事上作王。", "God, please reign in ___.", "Đức Chúa Trời ơi, xin trị vì trong ___.", "Allah, perintahlah dalam ___."),
            "save_hint": q("只存在本機，不會上傳。", "Saved only on this device.", "Chỉ lưu cục bộ.", "Hanya tersimpan lokal."),
            "care_note": q("國度是恩典，不是口號；也不是叫某人作王。", "The kingdom is grace, not a slogan—and not crowning a human controller.", "Nước Chúa là ân điển, không khẩu hiệu—cũng không để ai đó làm vua.", "Kerajaan adalah anugerah, bukan slogan—dan bukan menobatkan pengendali manusia."),
        },
        "action48": {
            "storage_key": "b100_t2_l3_action48",
            "label": q("48 小時行動打卡", "48-hour action check-in", "Đánh dấu 48 giờ", "Centang 48 jam"),
            "done": q("已完成：為「請神作王」說過一句禱告", "Done: prayed one 'reign here' line", "Đã xong: đã cầu một câu 'xin trị vì'", "Selesai: sudah berdoa satu kalimat 'perintahlah'"),
            "todo": q("尚未打卡——寫下一處並開口禱告", "Not yet—write one area and pray", "Chưa—viết một chỗ và cầu", "Belum—tulis satu area dan berdoa"),
        },
        "highlight_cards": [
            {"title": q("國＝掌權", "Kingdom = reign", "Nước = trị vì", "Kerajaan = pemerintahan"), "body": q("請神在心、家、教會、世界作王。", "Invite God to reign in heart, home, church, world.", "Mời Chúa trị vì trong lòng, nhà, hội, thế giới.", "Undang Allah memerintah di hati, rumah, gereja, dunia.")},
            {"title": q("已經／尚未", "Already / not yet", "Đã / chưa", "Sudah / belum"), "body": q("在耶穌裡已來；仍盼望完全。", "Already in Jesus; still hope for fullness.", "Đã đến trong Chúa Jêsus; vẫn mong trọn.", "Sudah dalam Yesus; masih menanti kepenuhan.")},
            {"title": q("先求祂的國", "Seek first", "Trước tìm nước", "Carilah dahulu"), "body": q("神掌權在先，供應在後（太 6:33）。", "Reign first, provision after (Matt 6:33).", "Trị vì trước, cung ứng sau (Mat 6:33).", "Pemerintahan dulu, penyediaan kemudian (Mat 6:33).")},
        ],
        "gestures": [
            {"step": 1, "title": q("1. 王國（王冠）", "1. Kingdom (crown)", "1. Vương quốc (vương miện)", "1. Kerajaan (mahkota)"), "cue": q("拇指食指中指攏合舉到頭頂", "Thumb, index, middle form a crown at the head", "Ngón cái-trỏ-giữa chụm lên đỉnh đầu", "Ibu jari-telunjuk-tengah membentuk mahkota di kepala"), "desc": q("宣告：神是王。", "Declare: God is King.", "Tuyên bố: Chúa là Vua.", "Nyatakan: Allah adalah Raja.")},
            {"step": 2, "title": q("2. 降臨（降下）", "2. Come (lower)", "2. Đến (hạ xuống)", "2. Datang (turun)"), "cue": q("慢慢降到肚腹", "Lower slowly to the belly", "Hạ chậm xuống bụng", "Turunkan pelan ke perut"), "desc": q("臨到我生命的中心。", "Come to the center of my life.", "Đến trung tâm sự sống tôi.", "Datang ke pusat hidupku.")},
        ],
        "child": {
            "parent_tip": q("👨‍👩‍👧 用「請神坐王位」比喻；再做王冠升降。不談政治。", "👨‍👩‍👧 Use 'invite God to the throne'; then crown up/down. No politics.", "👨‍👩‍👧 Dùng hình 'mời Chúa ngồi ngai'; rồi nâng/hạ vương miện. Không chính trị.", "👨‍👩‍👧 Pakai 'undang Allah ke takhta'; lalu mahkota naik/turun. Tanpa politik."),
            "goals": {
                "story": q("🎯 知道神想在我們心裡作王。", "🎯 Know God wants to reign in our hearts.", "🎯 Biết Chúa muốn trị vì trong lòng.", "🎯 Tahu Allah ingin memerintah di hati."),
                "climb": q("🎯 分辨：國度不是口號或政黨。", "🎯 Tell kingdom is not a slogan or party.", "🎯 Phân biệt: nước Chúa không phải khẩu hiệu/đảng.", "🎯 Bedakan: kerajaan bukan slogan/partai."),
                "match": q("🎯 配對：芥菜種／麵酵／已經／尚未。", "🎯 Match: mustard / yeast / already / not yet.", "🎯 Ghép: hạt cải / men / đã / chưa.", "🎯 Cocokkan: sesawi / ragi / sudah / belum."),
            },
            "story_frames": [
                q("1. 有一粒小小的芥菜種，看起來不起眼。", "1. A tiny mustard seed looked unimportant.", "1. Một hạt cải nhỏ trông chẳng đáng kể.", "1. Sebuah biji sesawi kecil tampak tak penting."),
                q("2. 埋進土裡以後，它慢慢長大，小鳥來休息。", "2. Planted in soil, it grew; birds rested in it.", "2. Gieo xuống đất, nó lớn dần; chim đến nghỉ.", "2. Ditanam di tanah, ia tumbuh; burung beristirahat di situ."),
                q("3. 神的國也像這樣：開始很小，卻會長大祝福別人。", "3. God's kingdom is like that: small start, grows to bless others.", "3. Nước Chúa cũng vậy: bắt đầu nhỏ, lớn lên ban phước.", "3. Kerajaan Allah seperti itu: mulai kecil, tumbuh memberkati."),
                q("4. 我們可以說：神啊，請你在我心裡作王！", "4. We can say: God, please reign in my heart!", "4. Chúng ta có thể nói: Chúa ơi, xin trị vì trong lòng con!", "4. Kita bisa berkata: Allah, perintahlah di hatiku!"),
            ],
            "activities": [
                q("👑 做王冠手勢：舉高→慢慢放下到心口。", "👑 Crown gesture: lift high → lower slowly to the heart.", "👑 Động tác vương miện: nâng cao → hạ chậm về tim.", "👑 Gestur mahkota: angkat tinggi → turunkan pelan ke hati."),
                q("🌱 用兩粒「種子」（紙團）說說：從小會長大。", "🌱 Use two paper 'seeds' to say: small can grow.", "🌱 Dùng hai 'hạt' giấy: nhỏ sẽ lớn.", "🌱 Pakai dua 'biji' kertas: yang kecil bisa tumbuh."),
                q("🗣️ 齊聲：願你的國降臨！", "🗣️ Together: Your kingdom come!", "🗣️ Đồng thanh: Nước Cha được đến!", "🗣️ Bersama: Datanglah kerajaan-Mu!"),
            ],
            "climb_qs": [
                {"q": q("1. 神的國是一塊地圖上的國家嗎？", "1. Is God's kingdom a country on a map?", "1. Nước Chúa là nước trên bản đồ sao?", "1. Apakah kerajaan Allah negara di peta?"), "ans": False},
                {"q": q("2. 我們可以請神在心裡作王嗎？", "2. May we invite God to reign in our hearts?", "2. Chúng ta có thể mời Chúa trị vì trong lòng không?", "2. Bolehkah kita mengundang Allah memerintah di hati?"), "ans": True},
                {"q": q("3. 國度禱告是要大家加入某一個政黨嗎？", "3. Does kingdom prayer mean joining a political party?", "3. Cầu nước Chúa là vào một đảng sao?", "3. Apakah doa kerajaan berarti masuk partai politik?"), "ans": False},
                {"q": q("4. 小小的順服也可以像芥菜種長大嗎？", "4. Can small obedience grow like a mustard seed?", "4. Vâng phục nhỏ cũng lớn như hạt cải chứ?", "4. Bisakah ketaatan kecil tumbuh seperti biji sesawi?"), "ans": True},
            ],
            "match_pairs": [
                {"id": "a", "left": q("芥菜種", "Mustard", "Hạt cải", "Sesawi"), "right": q("從小長大", "Grows from small", "Từ nhỏ lớn lên", "Tumbuh dari yang kecil")},
                {"id": "b", "left": q("麵酵", "Yeast", "Men", "Ragi"), "right": q("從裡面影響", "Works from within", "Từ trong ảnh hưởng", "Bekerja dari dalam")},
                {"id": "c", "left": q("已經", "Already", "Đã đến", "Sudah"), "right": q("在耶穌裡", "In Jesus", "Trong Chúa Jêsus", "Dalam Yesus")},
                {"id": "d", "left": q("尚未", "Not yet", "Chưa trọn", "Belum"), "right": q("仍盼望", "Still hope", "Vẫn hy vọng", "Masih berharap")},
            ],
            "action": q("今天對神說一次：請你在我心裡作王。", "Today tell God once: please reign in my heart.", "Hôm nay nói với Chúa một lần: xin trị vì trong lòng con.", "Hari ini bilang kepada Allah sekali: perintahlah di hatiku."),
            "reassurance": q("💛 國度是恩典；慢慢長大就可以。", "💛 The kingdom is grace; growing slowly is OK.", "💛 Nước Chúa là ân điển; lớn dần cũng được.", "💛 Kerajaan adalah anugerah; tumbuh pelan tidak apa."),
        },
        "advance": {
            "context": q("可 1:15 宣告國度近了；太 12:28 說國度已臨到；路 17:21 心裡／中間並存。國度影響公共生活，卻≠政黨動員。", "Mark 1:15 announces the kingdom near; Matt 12:28 says it has come; Luke 17:21 holds within/among. It shapes public life but is not party mobilization.", "Mác 1:15 công bố nước gần; Mat 12:28 nói đã đến; Lu 17:21 giữ trong/giữa. Ảnh hưởng đời công nhưng ≠ vận động đảng.", "Mrk 1:15 mengumumkan kerajaan dekat; Mat 12:28 berkata telah datang; Luk 17:21 memegang dalam/di tengah. Membentuk hidup publik tetapi bukan mobilisasi partai."),
            "ext_guard": q("外部詞條僅背景；政治立場不進小組。", "External links background only; politics stay out of group.", "Liên kết ngoài chỉ nền; chính trị không vào nhóm.", "Tautan luar hanya latar; politik tidak masuk kelompok."),
            "word_study": [
                {"term": q("βασιλεία／國度", "βασιλεία / kingdom", "βασιλεία / nước", "βασιλεία / kerajaan"), "gloss": q("王權、掌權範圍", "reign / rule", "quyền cai trị", "pemerintahan / kuasa raja"), "note": q("重點是神作王，不是地圖邊界。", "Focus is God's reign, not map borders.", "Trọng tâm là Chúa trị vì, không biên giới bản đồ.", "Fokus pemerintahan Allah, bukan batas peta."), "links": [{"href": "https://www.blueletterbible.org/lexicon/g932/kjv/tr/0-1/", "title": q("BLB｜G932", "BLB | G932", "BLB | G932", "BLB | G932")}]},
            ],
            "tensions": [
                {"title": q("已經 vs 尚未", "Already vs not yet", "Đã đến vs chưa trọn", "Sudah vs belum"), "body": q("在耶穌裡已臨到；完全成就仍在盼望中。", "Already present in Jesus; fullness still hoped for.", "Đã hiện diện trong Chúa Jêsus; sự trọn vẫn mong.", "Sudah hadir dalam Yesus; kepenuhan masih dinantikan.")},
                {"title": q("心裡 vs 中間", "Within vs among", "Trong lòng vs ở giữa", "Dalam vs di tengah"), "body": q("個人讓神作王，也在群體作鹽作光；≠政黨。", "Personal reign and communal salt/light; ≠ party politics.", "Cá nhân để Chúa trị vì và cộng đồng làm muối/sáng; ≠ đảng.", "Pemerintahan pribadi dan garam/terang komunitas; ≠ partai.")},
            ],
            "reflect": [
                q("今天神要在你生命哪裡作王？", "Where does God want to reign in your life today?", "Hôm nay Chúa muốn trị vì nơi nào trong đời bạn?", "Di mana Allah ingin memerintah dalam hidupmu hari ini?"),
                q("你的小順服可以像芥菜種祝福誰？", "Whom could your small obedience bless like a mustard seed?", "Sự vâng phục nhỏ có thể ban phước ai như hạt cải?", "Siapa yang bisa diberkati ketaatan kecilmu seperti biji sesawi?"),
            ],
        },
        "appendix": {
            "schedule": [
                q("① 第 3 步手勢 6 分", "1) Step 3 gesture · 6 min", "1) Động tác bước 3 · 6 phút", "1) Gestur langkah 3 · 6 mnt"),
                q("② 國度卡＋請神作王 12 分", "2) Kingdom cards + reign prompt · 12 min", "2) Thẻ nước + mời trị vì · 12 phút", "2) Kartu kerajaan + undangan · 12 mnt"),
                q("③ 共讀課文 8–10 分", "3) Shared reading · 8–10 min", "3) Đọc chung · 8–10 phút", "3) Baca bersama · 8–10 mnt"),
                q("④ 主日讀經聽道對照 5 分", "4) Sunday Word map · 5 min", "4) Đối chiếu đọc/nghe · 5 phút", "4) Peta firman Minggu · 5 mnt"),
                q("⑤ 代求清單精簡＋行動 8 分", "5) Brief intercession + action · 8 min", "5) Cầu thay ngắn + hành động · 8 phút", "5) Syafaat singkat + aksi · 8 mnt"),
            ],
            "worship_notes": q("本課對應讀經／證道。為在位者禱告只引提前 2:1–2，不點名時事。", "Maps to Scripture/sermon. Pray for authorities via 1 Tim 2:1–2 only—no naming current politics.", "Ứng đọc Kinh/giảng. Cầu cho người cầm quyền chỉ dẫn 1 Ti 2:1–2—không nêu thời sự.", "Sejajar firman/khotbah. Doa bagi penguasa hanya 1 Tim 2:1–2—tanpa menamai politik terkini."),
            "props": [q("王冠手勢示範卡", "Crown-gesture cue card", "Thẻ động tác vương miện", "Kartu isyarat mahkota"), q("芥菜種／麵酵圖卡", "Mustard/yeast picture cards", "Thẻ hạt cải/men", "Kartu sesawi/ragi")],
            "sticking_points": [
                {"q": q("卡點 A：把國度講成奇蹟速成。", "Point A: selling instant miracles.", "Điểm A: biến nước Chúa thành phép lạ tức thì.", "Kendala A: menjual mujizat instan."), "a": q("陪學員一邊經歷一邊盼望；不保證立刻沒事。", "Walk with them in already/not-yet; do not promise instant fixes.", "Đồng hành đã/chưa; không hứa hết ngay.", "Dampingi sudah/belum; jangan janjikan selesai instan.")},
                {"q": q("卡點 B：有人用「國度」要求服從自己。", "Point B: someone uses 'kingdom' to demand obedience to self.", "Điểm B: ai đó dùng 'nước Chúa' để đòi phục mình.", "Kendala B: seseorang memakai 'kerajaan' untuk menuntut patuh kepadanya."), "a": q("讓神作王≠讓某人作王；要合乎聖經並群體分辨。", "God's reign ≠ crowning a person; stay biblical and communal discernment.", "Chúa trị vì ≠ ai đó làm vua; đúng Kinh Thánh và phân định cộng đồng.", "Pemerintahan Allah ≠ menobatkan orang; tetap alkitabiah dan discernment komunitas.")},
            ],
            "excuses": [
                {"q": q("1. 國度太抽象，跟我無關。", "1. Kingdom is too abstract for me.", "1. Nước Chúa quá trừu tượng.", "1. Kerajaan terlalu abstrak."), "a": q("從心裡一件小事請神作王開始。", "Start by inviting God to reign in one small heart matter.", "Bắt đầu bằng một việc nhỏ trong lòng mời Chúa trị vì.", "Mulai dengan mengundang Allah memerintah di satu perkara hati kecil.")},
                {"q": q("2. 先把自己顧好，再談神的國。", "2. Fix myself first, then the kingdom.", "2. Lo bản thân trước rồi mới nước Chúa.", "2. Urus diriku dulu, baru kerajaan."), "a": q("耶穌說先求祂的國和祂的義。", "Jesus said seek first His kingdom and righteousness.", "Chúa Jêsus bảo trước tìm nước và sự công bình Ngài.", "Yesus berkata carilah dahulu kerajaan dan kebenaran-Nya.")},
            ],
            "do_not_use_redbox": q("🛡️ 刻意不採用：① 政黨時事點名；② 國度＝速成奇蹟；③ 用國度控制人；④ 比較教會政治立場。", "🛡️ Do Not Use: (1) naming parties/current politics; (2) kingdom as instant miracle; (3) controlling people with kingdom talk; (4) ranking churches by politics.", "🛡️ Không dùng: (1) nêu đảng/thời sự; (2) nước Chúa = phép lạ tức thì; (3) dùng nước Chúa kiểm soát; (4) xếp hội theo chính trị.", "🛡️ Jangan: (1) menamai partai/politik terkini; (2) kerajaan = mujizat instan; (3) mengendalikan dengan bahasa kerajaan; (4) meranking gereja menurut politik."),
            **safety_appendix_common(),
            "child_lead": q("兒童：種子故事→王冠手勢→齊聲一句；不談政治。", "Kids: seed story → crown gesture → one line together; no politics.", "Thiếu nhi: chuyện hạt → động tác vương miện → đồng thanh; không chính trị.", "Anak: cerita biji → gestur mahkota → satu kalimat bersama; tanpa politik."),
        },
    }
    write_pack(UNIT_ID, pack)


if __name__ == "__main__":
    main()
