# -*- coding: utf-8 -*-
"""Build T4-T2-L2 study pack (Hallowed be thy name). Run: python scripts/build_t2_l2_study_pack.py"""
from __future__ import annotations

from _t2_three_wills_common import (
    base_pack_shell,
    load_canon_verses,
    q,
    safety_appendix_common,
    scripture_from_key,
    write_pack,
)

UNIT_ID = "T4-T2-L2"
HERO = "assets/t2/T4-T2-L2_hero_notext.webp"
CHILD = "assets/t2/kids/T4-T2-L2_child_story.webp"
KEYS = ("40:6:9", "2:15:11", "19:8:1", "60:1:15")


def main() -> None:
    verses = load_canon_verses()
    for k in KEYS:
        if k not in verses:
            raise KeyError(k)
    pack = base_pack_shell(
        unit_id=UNIT_ID,
        title=q("願人都尊你的名為聖", "Hallowed Be Your Name", "Danh Cha được thánh", "Dikuduskanlah Nama-Mu"),
        hero=HERO,
        child=CHILD,
        gallery=["../../images/t4/t2/legacy/image001.png", "../../images/t4/t2/v3/v3_s024_steps_2_4.jpg"],
        scripture_primary=scripture_from_key(verses, "40:6:9"),
        memory_keys=list(KEYS),
        can_do=q(
            "能說明「尊名為聖」是把神放在最高，並用神的一個名字說一句真心禱告；主日唱詩時把歌獻給神。",
            "Explain that hallowing God's name puts God first, pray one honest line with one of God's names, and offer Sunday songs to God.",
            "Giải thích 'danh được thánh' là đặt Chúa cao nhất, dùng một danh Chúa nói một câu cầu thật, và dâng bài hát Chúa Nhật cho Ngài.",
            "Menjelaskan menguduskan nama Allah menempatkan Allah tertinggi, berdoa satu kalimat jujur dengan satu nama Allah, dan mempersembahkan nyanyian Minggu kepada-Nya.",
        ),
        hymn_refs=[
            q("《聖哉聖哉聖哉》", "Holy, Holy, Holy", "Thánh thay, Thánh thay", "Kudus, Kudus, Kudus"),
            q("《齊來崇拜》", "O Come, Let Us Adore Him", "Hãy đến thờ phượng", "Mari Menyembah"),
            q("《奇異恩典》", "Amazing Grace", "Ân Điển Lạ Lùng", "Anugerah yang Mengagumkan"),
        ],
        rag_boundary=q(
            "不用「不夠聖潔」定罪初信；不在小組點名言語失誤；不把敬拜變成表演比賽。",
            "Do not condemn new believers as 'not holy enough'; do not name speech mistakes in group; do not turn worship into a performance contest.",
            "Không kết tội người mới tin là 'chưa đủ thánh'; không nêu tên lỗi lời nói trong nhóm; không biến thờ phượng thành thi trình diễn.",
            "Jangan menghukum orang percaya baru sebagai 'kurang kudus'; jangan menamai kesalahan ucapan di kelompok; jangan jadikan ibadah kontes tampil.",
        ),
    )
    pack["slides"] = [
        {
            "slide_no": 1,
            "layout": "hero",
            "title": q("從父轉向你的名", "From Father to Your Name", "Từ Cha đến Danh Ngài", "Dari Bapa ke Nama-Mu"),
            "bullets": {
                "zh-Hant": ["先神後人", "第一願：尊名"],
                "en": ["God first", "1st petition: Name"],
                "vi": ["Chúa trước", "Nguyện 1: Danh"],
                "id": ["Allah dulu", "Permohonan 1: Nama"],
            },
            "speaker_note": q("銜接 L1；三願都是「你的」。", "Bridge from L1; three petitions are all 'Thy'.", "Nối L1; ba nguyện đều 'Cha'.", "Sambung L1; tiga permohonan semua 'Mu'."),
        },
        {
            "slide_no": 2,
            "layout": "content",
            "title": q("第 2 步手勢", "Step 2 Gesture", "Động tác bước 2", "Gestur langkah 2"),
            "bullets": {
                "zh-Hant": ["合掌＝尊", "分開＝分別為聖"],
                "en": ["Palms together = honor", "Apart = set apart"],
                "vi": ["Chắp tay = tôn", "Tách = biệt thánh"],
                "id": ["Tangan rapat = hormat", "Pisah = dikuduskan"],
            },
            "speaker_note": q("站第二位置，慢慢做。", "Stand in position two; move slowly.", "Đứng vị trí hai; làm chậm.", "Berdiri posisi dua; pelan."),
        },
        {
            "slide_no": 3,
            "layout": "content",
            "title": q("主日＝尊名", "Sunday = Hallow", "Chúa Nhật = tôn danh", "Minggu = kuduskan"),
            "bullets": {
                "zh-Hant": ["唱詩獻給神", "依教會程序"],
                "en": ["Songs to God", "Follow church order"],
                "vi": ["Hát dâng Chúa", "Theo hội thánh"],
                "id": ["Nyanyi bagi Allah", "Ikuti tata gereja"],
            },
            "speaker_note": q("不比歌聲，真心一句即可。", "Not a voice contest; one honest line is enough.", "Không thi giọng; một câu thật đủ.", "Bukan lomba suara; satu kalimat jujur cukup."),
        },
        {
            "slide_no": 4,
            "layout": "content",
            "title": q("聖的兩面", "Two Sides of Holy", "Hai mặt thánh", "Dua sisi kudus"),
            "bullets": {
                "zh-Hant": ["完全的好可效法", "尊榮只能敬拜"],
                "en": ["Goodness: imitate", "Majesty: adore"],
                "vi": ["Tốt: bắt chước", "Uy: thờ phượng"],
                "id": ["Baik: diteladani", "Agung: disembah"],
            },
            "speaker_note": q("品格可學，尊榮不可攀比。", "Character can be learned; glory cannot be matched.", "Tính cách học được; vinh quang không so.", "Karakter bisa ditiru; kemuliaan tidak disamai."),
        },
        {
            "slide_no": 5,
            "layout": "content",
            "title": q("用神的名字禱告", "Pray with God's Names", "Cầu bằng danh Chúa", "Doa dengan nama Allah"),
            "bullets": {
                "zh-Hant": ["以勒・沙龍", "羅以・尼西"],
                "en": ["Jireh · Shalom", "Roi · Nissi"],
                "vi": ["Ji-rê · Sha-lom", "Roi · Ni-si"],
                "id": ["Jireh · Shalom", "Roi · Nissi"],
            },
            "speaker_note": q("選一個名字說一句真心話。", "Pick one name and speak one honest line.", "Chọn một danh nói một câu thật.", "Pilih satu nama dan ucapkan satu kalimat jujur."),
        },
    ]
    pack["flashcards"] = [
        {"id": "t2l2-fc-1", "verse_key": "40:6:9", "front": q("第一願是什麼？", "What is the first petition?", "Nguyện thứ nhất là gì?", "Permohonan pertama apa?"), "back": q("願人都尊你的名為聖。", "Hallowed be thy name.", "Danh Cha được thánh.", "Dikuduskanlah nama-Mu.")},
        {"id": "t2l2-fc-2", "verse_key": "2:15:11", "front": q("「聖」的尊榮面是？", "What is the majesty side of holy?", "Mặt uy nghi của 'thánh'?", "Sisi keagungan 'kudus'?"), "back": q("無可比較的榮耀——只能敬拜。", "Incomparable glory—adore only.", "Vinh quang vô song—chỉ thờ phượng.", "Kemuliaan tak tertandingi—hanya menyembah.")},
        {"id": "t2l2-fc-3", "verse_key": "60:1:15", "front": q("品格面怎麼說？", "What about the character side?", "Mặt tính cách nói gì?", "Bagaimana sisi karakter?"), "back": q("那召你們的既是聖潔，你們也要聖潔。", "As he who called you is holy, be ye holy.", "Đấng gọi anh em là thánh, anh em cũng phải thánh.", "Seperti Dia yang memanggilmu kudus, kuduslah kamu.")},
        {"id": "t2l2-fc-4", "verse_key": "19:8:1", "front": q("詩篇怎麼讚美神的名？", "How does the Psalm praise His name?", "Thi thiên tôn danh thế nào?", "Bagaimana Mazmur memuji nama-Nya?"), "back": q("你的名在全地何其美！", "How excellent is thy name in all the earth!", "Danh Chúa sang cả trên khắp đất!", "Betapa mulia nama-Mu di seluruh bumi!")},
    ]
    pack["quiz"] = [
        {
            "id": "t2l2-q1",
            "verse_key": "40:6:9",
            "question": q("「尊名為聖」主要意思是？", "Hallowing the name mainly means?", "'Danh được thánh' nghĩa chính?", "Menguduskan nama terutama berarti?"),
            "options": {
                "zh-Hant": ["承認神本為聖，把祂放最高", "幫神變得更聖潔", "比誰唱得最大聲", "批評別的教會曲風"],
                "en": ["Admit God is holy and put Him first", "Make God holier", "Sing the loudest", "Criticize other church styles"],
                "vi": ["Nhận Chúa vốn thánh, đặt Ngài cao nhất", "Làm Chúa thánh hơn", "Hát to nhất", "Phê bình phong cách hội khác"],
                "id": ["Mengakui Allah kudus dan menempatkan-Nya tertinggi", "Membuat Allah lebih kudus", "Bernyanyi paling keras", "Mengkritik gaya gereja lain"],
            },
            "answer_index": 0,
            "explanation": q("不是幫神升級，是承認並高舉。", "Not upgrading God—acknowledging and exalting Him.", "Không nâng cấp Chúa—nhận và tôn cao.", "Bukan menaikkan Allah—mengakui dan meninggikan."),
        },
        {
            "id": "t2l2-q2",
            "verse_key": "40:6:9",
            "question": q("主日哪一段最貼近尊名？", "Which Sunday part best matches hallowing the name?", "Phần Chúa Nhật nào gần tôn danh nhất?", "Bagian Minggu mana paling dekat menguduskan nama?"),
            "options": {
                "zh-Hant": ["詩歌讚美", "比較奉獻金額", "點名言語失誤", "政黨討論"],
                "en": ["Praise songs", "Comparing offerings", "Naming speech faults", "Party politics"],
                "vi": ["Ca ngợi", "So tiền dâng", "Nêu lỗi lời nói", "Chính trị đảng"],
                "id": ["Nyanyian pujian", "Membandingkan persembahan", "Menamai salah ucap", "Politik partai"],
            },
            "answer_index": 0,
            "explanation": q("依所屬教會程序參與唱詩。", "Join praise according to your church's order.", "Tham gia hát theo chương trình hội thánh.", "Ikut pujian sesuai tata gereja Anda."),
        },
        {
            "id": "t2l2-q3",
            "verse_key": "2:15:11",
            "question": q("「品格可以效法，尊榮只能＿＿」？", "'Character can be imitated; majesty can only be ___'?", "'Tính cách bắt chước được, uy nghi chỉ có thể ___'?", "'Karakter bisa ditiru; keagungan hanya bisa ___'?"),
            "options": {
                "zh-Hant": ["敬拜", "複製", "辯論", "考試"],
                "en": ["Adored / worshiped", "Copied", "Debated", "Examined"],
                "vi": ["Thờ phượng", "Sao chép", "Tranh luận", "Thi cử"],
                "id": ["Disembah", "Disalin", "Didebatkan", "Diujikan"],
            },
            "answer_index": 0,
            "explanation": q("守住效法與敬拜的界線。", "Keep the line between imitation and adoration.", "Giữ ranh giới bắt chước và thờ phượng.", "Jaga batas peneladanan dan penyembahan."),
        },
        {
            "id": "t2l2-q4",
            "verse_key": "60:1:15",
            "question": q("「聖」成為什麼比較健康？", "What is a healthier way to speak of holiness?", "Nói về 'thánh' thế nào lành mạnh hơn?", "Cara lebih sehat berbicara tentang kekudusan?"),
            "options": {
                "zh-Hant": ["邀請，不是壓力定罪", "用定罪催逼立刻完美", "禁止再來聚會", "只比外表敬虔"],
                "en": ["An invitation, not condemning pressure", "Push for instant perfection by shame", "Ban from gathering", "Only compare outward piety"],
                "vi": ["Lời mời, không kết tội ép buộc", "Ép hoàn hảo ngay bằng xấu hổ", "Cấm đến nhóm", "Chỉ so vẻ ngoài"],
                "id": ["Undangan, bukan tekanan menghukum", "Paksa sempurna segera dengan malu", "Larang datang", "Hanya bandingkan kesalehan lahiriah"],
            },
            "answer_index": 0,
            "explanation": q("讓聖成為邀請。", "Let holiness be an invitation.", "Để sự thánh là lời mời.", "Jadikan kekudusan undangan."),
        },
    ]
    pack["proto_content"] = {
        "hero_lead": q(
            "從「天上的父」走進第一願：願人都尊你的名為聖——先把神放在最高，再用生活與詩歌高舉祂的名。",
            "From 'Our Father' into the first petition: Hallowed be thy name—put God first, then exalt His name in life and song.",
            "Từ 'Cha trên trời' vào nguyện thứ nhất: Danh Cha được thánh—đặt Chúa cao nhất, rồi tôn danh Ngài trong đời sống và bài hát.",
            "Dari 'Bapa di surga' ke permohonan pertama: Dikuduskanlah nama-Mu—tempatkan Allah tertinggi, lalu tinggikan nama-Nya dalam hidup dan nyanyian.",
        ),
        "worship_bridge": q(
            "⛪ 主日敬拜對應：詩歌讚美——把歌獻給神。（依所屬教會程序）",
            "⛪ Sunday Worship Bridge: Praise songs—offer the song to God. (Follow your church's order.)",
            "⛪ Nhịp thờ phượng: Ca ngợi—dâng bài hát cho Chúa. (Theo chương trình hội thánh.)",
            "⛪ Jembatan ibadah: Nyanyian pujian—persembahkan lagu kepada Allah. (Ikuti tata gereja.)",
        ),
        "take_home": q(
            "尊名＝承認神本為聖並高舉祂。今天用神的一個名字說一句禱告。",
            "Hallow = admit God is holy and exalt Him. Today pray one line with one of God's names.",
            "Tôn danh = nhận Chúa vốn thánh và tôn cao. Hôm nay cầu một câu với một danh Chúa.",
            "Kuduskan nama = mengakui Allah kudus dan meninggikan-Nya. Hari ini doakan satu kalimat dengan satu nama Allah.",
        ),
        "micro_theater": q(
            "🙌 第 2 步：合掌「尊」→ 上下分開「分別為聖」。",
            "🙌 Step 2: palms together 'honor' → apart up/down 'set apart as holy'.",
            "🙌 Bước 2: chắp tay 'tôn' → tách trên/dưới 'biệt ra thánh'.",
            "🙌 Langkah 2: tangan rapat 'hormat' → pisah atas/bawah 'dikuduskan'.",
        ),
        "one_action": q(
            "這一週用神的一個名字開始禱告；主日唱詩時在心裡說：願你的名被尊重。",
            "This week begin prayer with one of God's names; while singing on Sunday, say inwardly: may Your name be honored.",
            "Tuần này bắt đầu cầu bằng một danh Chúa; khi hát Chúa Nhật, thầm nói: nguyện danh Ngài được tôn trọng.",
            "Minggu ini mulai doa dengan satu nama Allah; saat menyanyi pada Minggu, ucapkan dalam hati: kiranya nama-Mu dihormati.",
        ),
        "prayer_std": q(
            "天上的父，願人都尊你的名為聖。求你幫助我們的言語與生活高舉你的名，也幫助我們真心唱詩讚美你。阿們。",
            "Our Father in heaven, hallowed be thy name. Help our words and lives exalt Your name, and help us sing Your praise sincerely. Amen.",
            "Lạy Cha trên trời, danh Cha được thánh. Xin giúp lời nói và đời sống chúng tôi tôn cao danh Ngài, và giúp chúng tôi hát ngợi chân thành. A-men.",
            "Bapa di surga, dikuduskanlah nama-Mu. Tolong perkataan dan hidup kami meninggikan nama-Mu, dan menolong kami memuji dengan sungguh. Amin.",
        ),
        "prayer_short": q(
            "耶和華以勒，今天我把＿＿交給你。阿們。",
            "Jehovah Jireh, today I entrust ___ to You. Amen.",
            "Giê-hô-va Ji-rê, hôm nay con giao ___ cho Ngài. A-men.",
            "TUHAN Jireh, hari ini aku serahkan ___ kepada-Mu. Amin.",
        ),
        "name_cards": {
            "intro": q(
                "點選神的名字小卡：每個名字都是一句可以說出口的禱告。",
                "Tap a name card: each name is a prayer you can speak aloud.",
                "Chạm thẻ danh Chúa: mỗi danh là một lời cầu có thể nói ra.",
                "Ketuk kartu nama: setiap nama adalah doa yang bisa diucapkan.",
            ),
            "items": [
                {"id": "jireh", "front": q("耶和華以勒", "Jehovah Jireh", "Giê-hô-va Ji-rê", "TUHAN Jireh"), "back": q("必預備——你知道我的需要，你必預備。", "The LORD will provide—You know my need; You will provide.", "Ngài sẽ sắm sẵn—Ngài biết nhu cầu con, Ngài sẽ sắm sẵn.", "TUHAN menyediakan—Engkau tahu kebutuhanku; Engkau akan menyediakan.")},
                {"id": "shalom", "front": q("耶和華沙龍", "Jehovah Shalom", "Giê-hô-va Sha-lom", "TUHAN Shalom"), "back": q("賜平安——無論什麼環境，你都賜我平安。", "The LORD is peace—in every circumstance You give me peace.", "Ngài ban bình an—trong mọi hoàn cảnh Ngài ban bình an.", "TUHAN adalah damai—dalam setiap keadaan Engkau memberi damai.")},
                {"id": "roi", "front": q("耶和華羅以", "Jehovah Roi", "Giê-hô-va Roi", "TUHAN Roi"), "back": q("我的牧者——你引導、餵養、保護我。", "The LORD is my shepherd—You lead, feed, and guard me.", "Ngài là Đấng chăn giữ—Ngài dẫn, nuôi và giữ con.", "TUHAN gembalaku—Engkau menuntun, memberi makan, dan menjaga.")},
                {"id": "nissi", "front": q("耶和華尼西", "Jehovah Nissi", "Giê-hô-va Ni-si", "TUHAN Nissi"), "back": q("我的旌旗——在爭戰中你帶領我得勝。", "The LORD is my banner—in the battle You lead me to victory.", "Ngài là cờ xí—trong trận chiến Ngài dẫn con thắng.", "TUHAN panji-ku—dalam peperangan Engkau membawa kemenangan.")},
            ],
        },
        "holy_sides": {
            "intro": q("翻開「聖的兩面」：完全的好可效法；尊貴無比只能敬拜。", "Flip two sides of holy: perfect goodness can be imitated; incomparable majesty can only be adored.", "Lật hai mặt thánh: sự tốt trọn có thể bắt chước; uy nghi vô song chỉ thờ phượng.", "Balik dua sisi kudus: kebaikan sempurna bisa diteladani; keagungan tak tertandingi hanya disembah."),
            "items": [
                {"id": "good", "front": q("完全的好", "Moral Perfection", "Hoàn toàn tốt", "Kesempurnaan moral"), "back": q("品格可以效法（彼前 1:15）。", "Character can be imitated (1 Pet 1:15).", "Tính cách có thể bắt chước (1 Phi 1:15).", "Karakter dapat diteladani (1 Ptr 1:15).")},
                {"id": "majesty", "front": q("尊貴無比", "Majestic Otherness", "Uy nghi vô song", "Keagungan unik"), "back": q("尊榮只能敬拜（出 15:11）。", "Majesty can only be worshiped (Exod 15:11).", "Uy nghi chỉ thờ phượng (Xuất 15:11).", "Keagungan hanya disembah (Kel 15:11).")},
            ],
        },
        "prayer_card": {
            "storage_key": "b100_t2_l2_prayer",
            "title": q("🕊️ 用神的名字禱告小卡", "🕊️ Pray-with-a-name card", "🕊️ Thẻ cầu bằng danh Chúa", "🕊️ Kartu doa dengan nama"),
            "prompt": q("選一個名字，寫一句今天的禱告：", "Pick a name and write today's prayer line:", "Chọn một danh, viết một câu cầu hôm nay:", "Pilih satu nama dan tulis doa hari ini:"),
            "placeholder": q("耶和華以勒，你是預備的神，今天我把＿＿交給你。", "Jehovah Jireh, You provide; today I entrust ___ to You.", "Giê-hô-va Ji-rê, Ngài sắm sẵn; hôm nay con giao ___ cho Ngài.", "TUHAN Jireh, Engkau menyediakan; hari ini aku serahkan ___."),
            "save_hint": q("只存在本機，不會上傳。", "Saved only on this device; nothing uploaded.", "Chỉ lưu cục bộ; không tải lên.", "Hanya tersimpan lokal; tidak diunggah."),
            "care_note": q("奉主名不是符咒；靠著基督來到父面前。", "'In Jesus' name' is not a charm; we come to the Father through Christ.", "'Nhân danh Chúa' không phải bùa chú; nhờ Đấng Christ đến với Cha.", "'Dalam nama Yesus' bukan jampi; kita datang kepada Bapa melalui Kristus."),
        },
        "action48": {
            "storage_key": "b100_t2_l2_action48",
            "label": q("48 小時行動打卡", "48-hour action check-in", "Đánh dấu hành động 48 giờ", "Centang aksi 48 jam"),
            "done": q("已完成：用神的名字說過一句禱告", "Done: prayed one line with God's name", "Đã xong: đã cầu một câu với danh Chúa", "Selesai: sudah berdoa satu kalimat dengan nama Allah"),
            "todo": q("尚未打卡——選一個名字開口即可", "Not yet—pick a name and speak", "Chưa—chọn một danh và nói", "Belum—pilih satu nama dan ucapkan"),
        },
        "highlight_cards": [
            {"title": q("先神後人", "God first", "Chúa trước", "Allah dulu"), "body": q("三願在上、四求在下：先尊名・國・旨意。", "Three petitions above, four asks below: Name · Kingdom · Will first.", "Ba nguyện trên, bốn cầu dưới: Danh · Nước · Ý trước.", "Tiga permohonan di atas, empat minta di bawah: Nama · Kerajaan · Kehendak dulu.")},
            {"title": q("聖＝邀請", "Holy = invitation", "Thánh = lời mời", "Kudus = undangan"), "body": q("不是用「不夠聖潔」定罪，而是邀請生活成為讚美。", "Not condemning with 'not holy enough,' but inviting life to become praise.", "Không kết tội 'chưa đủ thánh,' mà mời đời sống thành lời ngợi.", "Bukan menghukum 'kurang kudus,' melainkan mengundang hidup menjadi pujian.")},
            {"title": q("名字可禱告", "Names to pray", "Danh để cầu", "Nama untuk doa"), "body": q("以勒・沙龍・羅以・尼西——選一個說出口。", "Jireh · Shalom · Roi · Nissi—pick one and speak it.", "Ji-rê · Sha-lom · Roi · Ni-si—chọn một và nói.", "Jireh · Shalom · Roi · Nissi—pilih satu dan ucapkan.")},
        ],
        "gestures": [
            {"step": 1, "title": q("1. 尊（合掌）", "1. Honor (palms together)", "1. Tôn (chắp tay)", "1. Hormat (tangan rapat)"), "cue": q("兩手掌一上一下合上", "Palms meet, one above one below", "Hai bàn tay chạm nhau trên-dưới", "Kedua telapak bertemu atas-bawah"), "desc": q("敬重地把神的名放在心口。", "Honor God's name near the heart.", "Tôn danh Chúa nơi trái tim.", "Hormati nama Allah di hati.")},
            {"step": 2, "title": q("2. 分別為聖（分開）", "2. Set apart (hands apart)", "2. Biệt thánh (tách tay)", "2. Dikuduskan (tangan pisah)"), "cue": q("兩手同時向上下分開", "Hands move apart up and down", "Hai tay tách lên và xuống", "Tangan bergerak pisah atas dan bawah"), "desc": q("把神的名分別出來、放在最高。", "Set His name apart and highest.", "Tách danh Ngài ra, đặt cao nhất.", "Pisahkan nama-Nya dan tempatkan tertinggi.")},
        ],
        "child": {
            "parent_tip": q("👨‍👩‍👧 先講「名字很重要」：叫錯名字會尷尬；神的名字更要尊敬。再做合掌→分開。", "👨‍👩‍👧 First: names matter—wrong names feel awkward; God's name deserves honor. Then palms together → apart.", "👨‍👩‍👧 Trước: tên quan trọng—gọi sai tên khó chịu; danh Chúa càng đáng tôn. Rồi chắp tay → tách.", "👨‍👩‍👧 Dulu: nama penting—salah sebut terasa janggal; nama Allah lebih layak dihormati. Lalu tangan rapat → pisah."),
            "goals": {
                "story": q("🎯 知道神的名字很特別，要尊敬。", "🎯 Know God's name is special and to be honored.", "🎯 Biết danh Chúa đặc biệt, cần tôn trọng.", "🎯 Tahu nama Allah istimewa dan dihormati."),
                "climb": q("🎯 分辨：唱詩是獻給神，不是比賽。", "🎯 Tell that singing is for God, not a contest.", "🎯 Phân biệt: hát dâng Chúa, không thi thố.", "🎯 Bedakan: menyanyi bagi Allah, bukan kontes."),
                "match": q("🎯 配對：以勒／沙龍／羅以／尼西。", "🎯 Match: Jireh / Shalom / Roi / Nissi.", "🎯 Ghép: Ji-rê / Sha-lom / Roi / Ni-si.", "🎯 Cocokkan: Jireh / Shalom / Roi / Nissi."),
            },
            "story_frames": [
                q("1. 孩子們學到：名字很重要，叫錯名字會讓人難過。", "1. Kids learn: names matter; a wrong name can hurt.", "1. Các bạn học: tên quan trọng; gọi sai làm người buồn.", "1. Anak belajar: nama penting; salah sebut bisa menyakitkan."),
                q("2. 神的名字更特別——祂是聖潔、慈愛、可信靠的。", "2. God's name is even more special—He is holy, loving, and faithful.", "2. Danh Chúa còn đặc biệt hơn—Ngài thánh, yêu thương, đáng tin.", "2. Nama Allah lebih istimewa—Ia kudus, mengasihi, dan setia."),
                q("3. 大家合掌說「尊」，再分開說「分別為聖」。", "3. Together: palms 'honor,' then apart 'set apart as holy.'", "3. Cùng nhau: chắp tay 'tôn,' rồi tách 'biệt thánh.'", "3. Bersama: tangan rapat 'hormat,' lalu pisah 'dikuduskan.'"),
                q("4. 唱詩時，我們把歌送給天上的父，高舉祂的名。", "4. When we sing, we give the song to Father in heaven and lift His name.", "4. Khi hát, chúng ta dâng bài cho Cha trên trời và tôn danh Ngài.", "4. Saat menyanyi, kita persembahkan lagu kepada Bapa di surga dan tinggikan nama-Nya."),
            ],
            "activities": [
                q("🙌 合掌→分開，大聲說：願人都尊你的名為聖！", "🙌 Palms together→apart, say: Hallowed be Your name!", "🙌 Chắp→tách, nói: Danh Cha được thánh!", "🙌 Rapat→pisah, ucapkan: Dikuduskanlah nama-Mu!"),
                q("🗣️ 輪流說一個神的名字：以勒／沙龍／羅以／尼西。", "🗣️ Take turns saying a name: Jireh / Shalom / Roi / Nissi.", "🗣️ Lần lượt nói một danh: Ji-rê / Sha-lom / Roi / Ni-si.", "🗣️ Bergiliran sebut nama: Jireh / Shalom / Roi / Nissi."),
                q("🎵 唱一句最喜歡的詩歌，想像是唱給神聽。", "🎵 Sing one favorite line as if singing to God.", "🎵 Hát một câu yêu thích như đang hát cho Chúa.", "🎵 Nyanyikan satu baris favorit seolah bagi Allah."),
            ],
            "climb_qs": [
                {"q": q("1. 唱詩是要比誰聲音最大嗎？", "1. Is singing a contest for the loudest voice?", "1. Hát có phải thi ai to nhất không?", "1. Apakah menyanyi lomba suara paling keras?"), "ans": False},
                {"q": q("2. 神的名字很特別，要尊敬嗎？", "2. Is God's name special and to be honored?", "2. Danh Chúa đặc biệt và cần tôn trọng chứ?", "2. Apakah nama Allah istimewa dan harus dihormati?"), "ans": True},
                {"q": q("3. 「尊名為聖」是先求自己的願望嗎？", "3. Does hallowing the name mean asking for our wishes first?", "3. 'Danh được thánh' là xin điều mình muốn trước sao?", "3. Apakah menguduskan nama berarti minta keinginan kita dulu?"), "ans": False},
                {"q": q("4. 用神的名字說一句短禱告，神聽得懂嗎？", "4. Can God understand a short prayer using His name?", "4. Chúa có hiểu câu cầu ngắn dùng danh Ngài không?", "4. Apakah Allah mengerti doa singkat dengan nama-Nya?"), "ans": True},
            ],
            "match_pairs": [
                {"id": "a", "left": q("以勒", "Jireh", "Ji-rê", "Jireh"), "right": q("必預備", "Will provide", "Sắm sẵn", "Menyediakan")},
                {"id": "b", "left": q("沙龍", "Shalom", "Sha-lom", "Shalom"), "right": q("賜平安", "Gives peace", "Ban bình an", "Memberi damai")},
                {"id": "c", "left": q("羅以", "Roi", "Roi", "Roi"), "right": q("我的牧者", "My shepherd", "Đấng chăn giữ", "Gembalaku")},
                {"id": "d", "left": q("尼西", "Nissi", "Ni-si", "Nissi"), "right": q("我的旌旗", "My banner", "Cờ xí", "Panji-ku")},
            ],
            "action": q("今天吃飯前，用一個神的名字跟祂說謝謝。", "Before a meal today, thank Him using one of God's names.", "Hôm nay trước ăn, cảm ơn Ngài bằng một danh Chúa.", "Hari ini sebelum makan, ucapkan terima kasih dengan satu nama Allah."),
            "reassurance": q("💛 唱不好也沒關係；真心一句就是尊神的名。", "💛 Singing poorly is OK; one honest line still hallows His name.", "💛 Hát chưa hay cũng được; một câu thật vẫn tôn danh Ngài.", "💛 Menyanyi kurang bagus tidak apa; satu kalimat jujur tetap menguduskan nama-Nya."),
        },
        "advance": {
            "context": q(
                "「名」在聖經代表神的位格、屬性與作為。出 3:14「自有永有」、徒 4:12「別無拯救」都指向神的名。",
                "In Scripture, 'name' stands for God's person, attributes, and acts. Exod 3:14 'I AM' and Acts 4:12 'no other name' point to God's name.",
                "Trong Kinh Thánh, 'danh' chỉ ngôi vị, thuộc tính và công việc của Đức Chúa Trời. Xuất 3:14 và Công 4:12 đều hướng về danh Ngài.",
                "Dalam Alkitab, 'nama' menunjuk pribadi, sifat, dan karya Allah. Kel 3:14 dan Kis 4:12 mengarah kepada nama-Nya.",
            ),
            "ext_guard": q("外部詞條僅背景；禮儀差異依所屬教會立場。", "External links are background only; liturgy follows your church.", "Liên kết ngoài chỉ nền; nghi lễ theo hội thánh.", "Tautan luar hanya latar; liturgi mengikuti gereja Anda."),
            "word_study": [
                {"term": q("ἁγιάζω／尊為聖", "ἁγιάζω / to hallow", "ἁγιάζω / làm thánh", "ἁγιάζω / menguduskan"), "gloss": q("分別為聖、視為聖", "to set apart as holy", "biệt ra thánh", "menguduskan / memisahkan"), "note": q("不是使神變聖，是承認祂本為聖。", "Not making God holy; acknowledging He is holy.", "Không làm Chúa thánh hơn; nhận Ngài vốn thánh.", "Bukan membuat Allah kudus; mengakui Ia kudus."), "links": [{"href": "https://www.blueletterbible.org/lexicon/g37/kjv/tr/0-1/", "title": q("BLB｜G37", "BLB | G37", "BLB | G37", "BLB | G37")}]},
            ],
            "tensions": [
                {"title": q("效法還是敬拜？", "Imitation or adoration?", "Bắt chước hay thờ phượng?", "Meneladani atau menyembah?"), "body": q("品格可學；尊榮只能敬拜。", "Character can be learned; glory can only be adored.", "Tính cách học được; vinh quang chỉ thờ phượng.", "Karakter bisa dipelajari; kemuliaan hanya disembah.")},
                {"title": q("神的工作與我們的責任", "God's work & our part", "Việc Chúa & phần ta", "Karya Allah & bagian kita"), "body": q("最終是神使名被尊；我們的生活可成為讚美或羞辱。", "God finally hallows His name; our lives can praise or disgrace it.", "Cuối cùng Chúa làm danh được tôn; đời ta có thể tôn hoặc làm hổ thẹn.", "Allah akhirnya menguduskan nama-Nya; hidup kita bisa memuji atau mencemarkan.")},
            ],
            "reflect": [
                q("今天哪一句歌詞最幫助你尊神的名？", "Which lyric today most helped you hallow God's name?", "Câu hát nào hôm nay giúp bạn tôn danh Chúa nhất?", "Lirik mana hari ini paling menolong menguduskan nama Allah?"),
                q("你想用哪一個神的名字開始禱告？", "Which of God's names will you begin prayer with?", "Bạn muốn bắt đầu cầu bằng danh nào?", "Nama Allah mana yang akan kamu pakai memulai doa?"),
            ],
        },
        "appendix": {
            "schedule": [
                q("① 銜接 L1＋第 2 步 8 分", "1) Bridge L1 + Step 2 · 8 min", "1) Nối L1 + bước 2 · 8 phút", "1) Sambung L1 + langkah 2 · 8 mnt"),
                q("② 聖的兩面＋名字卡 10 分", "2) Holy sides + name cards · 10 min", "2) Hai mặt thánh + thẻ danh · 10 phút", "2) Dua sisi kudus + kartu nama · 10 mnt"),
                q("③ 共讀課文 8–10 分", "3) Shared reading · 8–10 min", "3) Đọc chung · 8–10 phút", "3) Baca bersama · 8–10 mnt"),
                q("④ 主日詩歌對照 5 分", "4) Sunday praise map · 5 min", "4) Đối chiếu ca ngợi · 5 phút", "4) Peta pujian Minggu · 5 mnt"),
                q("⑤ 低壓禱告＋行動 8 分", "5) Soft prayer + action · 8 min", "5) Cầu nhẹ + hành động · 8 phút", "5) Doa lembut + aksi · 8 mnt"),
            ],
            "worship_notes": q(
                "本課對應詩歌讚美。提醒：歌是唱給神聽的；曲風依所屬教會，不比較別會。",
                "This lesson maps to praise songs. Reminder: songs are for God; style follows your church—do not rank other churches.",
                "Bài này ứng ca ngợi. Nhắc: hát cho Chúa; phong cách theo hội thánh—không xếp hạng hội khác.",
                "Pelajaran ini sejajar nyanyian pujian. Pengingat: lagu bagi Allah; gaya mengikuti gereja—jangan meranking gereja lain.",
            ),
            "props": [
                q("名字四卡（以勒／沙龍／羅以／尼西）", "Four name cards (Jireh/Shalom/Roi/Nissi)", "Bốn thẻ danh", "Empat kartu nama"),
                q("聖的兩面對照卡", "Two-sides-of-holy card", "Thẻ hai mặt thánh", "Kartu dua sisi kudus"),
            ],
            "sticking_points": [
                {"q": q("卡點 A：「我唱不好。」", "Point A: 'I sing poorly.'", "Điểm A: 'Tôi hát dở.'", "Kendala A: 'Aku jelek menyanyi.'"), "a": q("真心一句即可；不比表現。", "One honest line is enough; not a performance contest.", "Một câu thật đủ; không thi trình diễn.", "Satu kalimat jujur cukup; bukan kontes tampil.")},
                {"q": q("卡點 B：有人覺得「聖」很壓力。", "Point B: Holiness feels like pressure.", "Điểm B: 'Thánh' tạo áp lực.", "Kendala B: 'Kudus' terasa menekan."), "a": q("聖是邀請認識神的美，不是立刻定罪。", "Holiness invites seeing God's beauty—not instant condemnation.", "Thánh mời nhìn vẻ đẹp Chúa—không kết tội ngay.", "Kekudusan mengundang melihat keindahan Allah—bukan hukuman instan.")},
            ],
            "excuses": [
                {"q": q("1. 尊名只是宗教口號。", "1. Hallowing the name is only a slogan.", "1. Tôn danh chỉ khẩu hiệu.", "1. Menguduskan nama hanya slogan."), "a": q("它邀請言語與生活高舉神。", "It invites speech and life to exalt God.", "Nó mời lời nói và đời sống tôn Chúa.", "Itu mengundang perkataan dan hidup meninggikan Allah.")},
                {"q": q("2. 奉主名禱告就能要什麼有什麼。", "2. Praying in Jesus' name gets anything I want.", "2. Nhân danh Chúa là muốn gì được nấy.", "2. Doa dalam nama Yesus bisa dapat apa saja."), "a": q("奉主名是靠基督來到父面前，不是符咒。", "It means coming to the Father through Christ—not a charm.", "Nghĩa là nhờ Đấng Christ đến với Cha—không phải bùa.", "Artinya datang kepada Bapa melalui Kristus—bukan jampi.")},
            ],
            "do_not_use_redbox": q(
                "🛡️ 刻意不採用：① 用「不夠聖潔」定罪初信；② 小組點名言語失誤；③ 比較敬拜表演；④ 伊斯蘭九十九尊名比較；⑤ 禮儀高下比較。",
                "🛡️ Do Not Use: (1) condemn new believers as unholy; (2) name speech faults in group; (3) worship performance contests; (4) Islamic 99-names comparison; (5) ranking liturgy.",
                "🛡️ Không dùng: (1) kết tội người mới; (2) nêu lỗi lời nói; (3) thi trình diễn thờ phượng; (4) so 99 danh; (5) xếp hạng nghi lễ.",
                "🛡️ Jangan: (1) menghukum orang baru; (2) menamai salah ucap; (3) kontes tampil ibadah; (4) banding 99 nama; (5) ranking liturgi.",
            ),
            **safety_appendix_common(),
            "child_lead": q(
                "兒童帶領：名字遊戲→手勢→短詩歌；不比較誰唱得好。",
                "Kids: name game → gesture → short song; do not compare singing.",
                "Thiếu nhi: trò tên → động tác → bài ngắn; không so ai hát hay.",
                "Anak: permainan nama → gestur → lagu pendek; jangan bandingkan suara.",
            ),
        },
    }
    write_pack(UNIT_ID, pack)


if __name__ == "__main__":
    main()
