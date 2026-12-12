# -*- coding: utf-8 -*-
"""Build T4-T2-L8 study pack (deliver from evil). Run: python scripts/build_t2_l8_study_pack.py"""
from __future__ import annotations

from _t2_three_wills_common import (
    base_pack_shell,
    load_canon_verses,
    q,
    safety_appendix_common,
    scripture_from_key,
    write_pack,
)

UNIT_ID = "T4-T2-L8"
HERO = "assets/t2/T4-T2-L8_hero_notext.webp"
CHILD = "assets/t2/kids/T4-T2-L8_child_story.webp"
KEYS = ("40:6:13", "53:3:3", "59:4:7", "62:4:4")


def main() -> None:
    verses = load_canon_verses()
    for k in KEYS:
        if k not in verses:
            raise KeyError(k)
    pack = base_pack_shell(
        unit_id=UNIT_ID,
        title=q("救我們脫離兇惡", "Deliver Us from Evil", "Xin cứu chúng tôi khỏi điều ác", "Lepaskanlah Kami dari yang Jahat"),
        hero=HERO,
        child=CHILD,
        gallery=["../../images/t4/t2/v3/v3_s025_steps_5_8.jpg", "../../images/t4/t2/v3/v3_s144_psalm121.jpg"],
        scripture_primary=scripture_from_key(verses, "40:6:13"),
        memory_keys=list(KEYS),
        can_do=q(
            "能在信靠中求保護，正視惡卻不活在恐懼；真實危險時禱告也求助。",
            "Ask protection in trust, face evil without living in fear, and seek practical help when danger is real.",
            "Cầu bảo vệ trong tin cậy, nhìn điều ác mà không sống trong sợ, và cầu giúp thực tế khi nguy hiểm thật.",
            "Memohon perlindungan dalam percaya, menghadapi yang jahat tanpa hidup dalam takut, dan mencari bantuan nyata saat bahaya nyata.",
        ),
        hymn_refs=[
            q("《堅固保障》", "A Mighty Fortress", "Đồn lũy vững vàng", "Benteng yang Kukuh"),
            q("《耶和華是我的牧者》", "The Lord Is My Shepherd", "Đức Giê-hô-va là Đấng chăn", "TUHAN Gembalaku"),
            q("《奇異恩典》", "Amazing Grace", "Ân Điển Lạ Lùng", "Anugerah yang Mengagumkan"),
        ],
        rag_boundary=q(
            "不講恐怖故事；不把憂鬱／創傷／疾病簡化成鬼魔；趕鬼不在本課。",
            "No horror stories; do not reduce depression/trauma/illness to demons; exorcism is out of this lesson.",
            "Không kể chuyện rùng rợn; không giản lược trầm cảm/chấn thương/bệnh thành quỷ; đuổi quỷ ngoài bài này.",
            "Tanpa cerita horor; jangan menyederhanakan depresi/trauma/penyakit jadi setan; pengusiran roh di luar pelajaran ini.",
        ),
    )
    pack["slides"] = [
        {"slide_no": 1, "layout": "hero", "title": q("救我們脫離兇惡", "Deliver us from evil", "Cứu khỏi điều ác", "Lepaskan dari yang jahat"),
         "bullets": {"zh-Hant": ["不是恐懼求保鑣", "信靠勝過黑暗的父"], "en": ["Not fear hiring a bodyguard", "Trust the Father who overcomes darkness"], "vi": ["Không sợ thuê vệ sĩ", "Tin Cha thắng bóng tối"], "id": ["Bukan takut sewa pengawal", "Percaya Bapa yang mengalahkan gelap"]},
         "speaker_note": q("第四求；太 6:13。", "Fourth ask; Matt 6:13.", "Cầu thứ tư; Mat 6:13.", "Permintaan keempat; Mat 6:13.")},
        {"slide_no": 2, "layout": "content", "title": q("第 8 步手勢", "Step 8 gesture", "Động tác bước 8", "Gestur langkah 8"),
         "bullets": {"zh-Hant": ["一手如盾", "擋開攻擊"], "en": ["One hand as a shield", "Block the attack"], "vi": ["Một tay như khiên", "Chắn đòn"], "id": ["Satu tangan seperti perisai", "Menahan serangan"]},
         "speaker_note": q("神是盾牌。", "God is our shield.", "Chúa là khiên.", "Allah adalah perisai.")},
        {"slide_no": 3, "layout": "content", "title": q("主日代禱保護", "Sunday protection prayer", "Cầu thay bảo vệ Chúa Nhật", "Doa perlindungan Minggu"),
         "bullets": {"zh-Hant": ["為受苦者求保護", "真實危險要求助"], "en": ["Pray protection for sufferers", "Real danger needs practical help"], "vi": ["Cầu bảo vệ người khổ", "Nguy hiểm thật cần giúp thực tế"], "id": ["Doakan perlindungan bagi yang menderita", "Bahaya nyata butuh bantuan praktis"]},
         "speaker_note": q("依教會程序。", "Follow church order.", "Theo hội thánh.", "Ikuti tata gereja.")},
        {"slide_no": 4, "layout": "content", "title": q("四幅保護圖", "Four protection pictures", "Bốn bức tranh bảo vệ", "Empat gambar perlindungan"),
         "bullets": {"zh-Hant": ["避難所・翅膀", "籬笆・出入保護"], "en": ["Refuge · wings", "Hedge · going out and in"], "vi": ["Nơi ẩn náu · cánh", "Hàng rào · ra vào"], "id": ["Perlindungan · sayap", "Pagar · keluar masuk"]},
         "speaker_note": q("詩 46:1；91:4；伯 1:10；121:8。", "Ps 46:1; 91:4; Job 1:10; 121:8.", "Thi 46:1; 91:4; Gióp 1:10; 121:8.", "Mzm 46:1; 91:4; Ayb 1:10; 121:8.")},
        {"slide_no": 5, "layout": "content", "title": q("正視惡・不恐懼", "Face evil · no fear", "Nhìn điều ác · không sợ", "Hadapi jahat · tanpa takut"),
         "bullets": {"zh-Hant": ["警醒但不害怕", "裡面的比世界的更大"], "en": ["Watchful but not afraid", "Greater is He in you"], "vi": ["Tỉnh thức nhưng không sợ", "Đấng trong anh em lớn hơn"], "id": ["Berjaga tetapi tidak takut", "Yang di dalammu lebih besar"]},
         "speaker_note": q("約壹 4:4；彼前 5:8。", "1 Jn 4:4; 1 Pet 5:8.", "1 Gi 4:4; 1 Phi 5:8.", "1 Yoh 4:4; 1 Ptr 5:8.")},
    ]
    pack["flashcards"] = [
        {"id": "t2l8-fc-1", "verse_key": "40:6:13", "front": q("第四求是什麼？", "What is the fourth ask?", "Cầu thứ tư?", "Permintaan keempat?"), "back": q("救我們脫離兇惡（或譯：脫離惡者）。", "Deliver us from evil.", "Xin cứu chúng tôi khỏi điều ác.", "Lepaskanlah kami dari yang jahat.")},
        {"id": "t2l8-fc-2", "verse_key": "53:3:3", "front": q("主怎樣保護？", "How does the Lord keep us?", "Chúa giữ thế nào?", "Bagaimana Tuhan menjaga?"), "back": q("主是信實的，要堅固你們，保護你們脫離那惡者。", "The Lord is faithful, who shall stablish you, and keep you from evil.", "Chúa là thành tín, sẽ làm cho anh em bền vững và giữ cho khỏi Ác giả.", "Tuhan itu setia. Ia akan menguatkan dan melindungi kamu dari yang jahat.")},
        {"id": "t2l8-fc-3", "verse_key": "59:4:7", "front": q("抵擋的次序？", "Order of resisting?", "Thứ tự chống trả?", "Urutan menolak?"), "back": q("先順服神，務要抵擋魔鬼，魔鬼就必逃跑。", "Submit to God. Resist the devil, and he will flee.", "Hãy phục Đức Chúa Trời; hãy chống trả ma quỉ, thì nó sẽ lánh xa.", "Serahkanlah dirimu kepada Allah. Lawanlah setan, maka dia akan lari.")},
        {"id": "t2l8-fc-4", "verse_key": "62:4:4", "front": q("為什麼可以不害怕？", "Why need we not fear?", "Sao không cần sợ?", "Mengapa tidak perlu takut?"), "back": q("那在你們裡面的，比那在世界上的更大。", "Greater is he that is in you, than he that is in the world.", "Đấng ở trong các con là lớn hơn kẻ ở trong thế gian.", "Dia yang ada di dalam dirimu lebih besar daripada dia yang ada di dunia.")},
    ]
    pack["quiz"] = [
        {"id": "t2l8-q1", "verse_key": "40:6:13",
         "question": q("求脫離兇惡主要是？", "Asking deliverance mainly means?", "Cầu cứu khỏi điều ác chủ yếu là?", "Meminta dilepaskan terutama berarti?"),
         "options": {"zh-Hant": ["在信靠中把生命交給勝過黑暗的父", "用恐懼請神當保鑣", "保證世上不再有苦難", "把一切困難都叫趕鬼"], "en": ["Entrust life to the Father who overcomes darkness", "Hire God as a fearful bodyguard", "Guarantee no more suffering", "Call every hardship an exorcism"], "vi": ["Giao đời sống cho Cha thắng bóng tối", "Thuê Chúa làm vệ sĩ vì sợ", "Bảo đảm hết khổ", "Gọi mọi khó khăn là đuổi quỷ"], "id": ["Menyerahkan hidup kepada Bapa yang mengalahkan gelap", "Menyewa Allah sebagai pengawal karena takut", "Menjamin tidak ada penderitaan", "Menyebut setiap kesulitan pengusiran roh"]},
         "answer_index": 0, "explanation": q("敬拜與信靠，不是恐懼交易。", "Worship and trust, not a fear bargain.", "Thờ phượng và tin cậy, không giao dịch sợ hãi.", "Ibadah dan percaya, bukan transaksi ketakutan.")},
        {"id": "t2l8-q2", "verse_key": "62:4:4",
         "question": q("面對惡該怎樣？", "Facing evil we should?", "Đối diện điều ác nên?", "Menghadapi yang jahat kita harus?"),
         "options": {"zh-Hant": ["警醒但不活在恐懼裡", "整天講恐怖故事", "把憂鬱一律說成被附", "拒絕任何實際求助"], "en": ["Be watchful but not live in fear", "Tell horror stories all day", "Call all depression possession", "Refuse any practical help"], "vi": ["Tỉnh thức nhưng không sống trong sợ", "Kể chuyện rùng rợn cả ngày", "Gọi mọi trầm cảm là bị quỷ", "Từ chối mọi giúp thực tế"], "id": ["Berjaga tetapi tidak hidup dalam takut", "Menceritakan horor sepanjang hari", "Menyebut semua depresi kerasukan", "Menolak bantuan praktis apa pun"]},
         "answer_index": 0, "explanation": q("約壹 4:4；不簡化成鬼魔問題。", "1 Jn 4:4; do not reduce to demons.", "1 Gi 4:4; đừng giản lược thành quỷ.", "1 Yoh 4:4; jangan disederhanakan jadi setan.")},
        {"id": "t2l8-q3", "verse_key": "59:4:7",
         "question": q("抵擋魔鬼的第一步？", "First step in resisting the devil?", "Bước đầu chống ma quỷ?", "Langkah pertama menolak setan?"),
         "options": {"zh-Hant": ["先順服神、親近神", "先自己硬撐不求幫助", "先公開羞辱軟弱的人", "先討論趕鬼技巧"], "en": ["First submit to God and draw near", "First tough it out alone", "First publicly shame the weak", "First debate exorcism techniques"], "vi": ["Trước hết phục và gần Chúa", "Trước hết tự cứng không xin giúp", "Trước hết làm nhục người yếu", "Trước hết bàn kỹ thuật đuổi quỷ"], "id": ["Pertama menyerahkan diri kepada Allah dan mendekat", "Pertama menahan sendiri tanpa minta tolong", "Pertama mempermalukan yang lemah di depan umum", "Pertama memperdebatkan teknik pengusiran"]},
         "answer_index": 0, "explanation": q("雅 4:7–8：先順服、親近。", "Jas 4:7–8: submit and draw near first.", "Gia 4:7–8: phục và gần trước.", "Yak 4:7–8: serahkan diri dan mendekat dulu.")},
        {"id": "t2l8-q4", "verse_key": "53:3:3",
         "question": q("真實危險時？", "When danger is real?", "Khi nguy hiểm thật?", "Saat bahaya nyata?"),
         "options": {"zh-Hant": ["禱告也向可信任的人／單位求助", "只禱告、禁止報案", "當眾追問細節", "叫孩子自己扛"], "en": ["Pray and also seek trusted people / agencies", "Pray only; forbid reporting", "Probe details in public", "Tell the child to carry it alone"], "vi": ["Cầu nguyện và cũng cầu người/đơn vị đáng tin", "Chỉ cầu, cấm báo", "Hỏi chi tiết trước đám đông", "Bảo trẻ tự gánh"], "id": ["Berdoa dan juga mencari orang/lembaga yang dipercaya", "Hanya doa, larang laporkan", "Menggali rincian di depan umum", "Menyuruh anak menanggung sendiri"]},
         "answer_index": 0, "explanation": q("禱告和求助不衝突。", "Prayer and seeking help are not in conflict.", "Cầu nguyện và cầu giúp không mâu thuẫn.", "Doa dan mencari bantuan tidak bertentangan.")},
    ]
    pack["proto_content"] = {
        "hero_lead": q("第四求：救我們脫離兇惡——在保護裡得平安，正視惡卻不恐懼。", "Fourth ask: deliver us from evil—peace under protection; face evil without fear.", "Cầu bốn: cứu khỏi điều ác—bình an trong bảo vệ; nhìn điều ác không sợ.", "Permintaan keempat: lepaskan dari yang jahat—damai dalam perlindungan; hadapi yang jahat tanpa takut."),
        "worship_bridge": q("⛪ 主日對應：代禱保護；散會帶著祝福走進一週。（依所屬教會程序）", "⛪ Sunday: intercession for protection; leave with blessing into the week. (Follow your church.)", "⛪ Chúa Nhật: cầu thay bảo vệ; ra về với phước vào tuần mới. (Theo hội thánh.)", "⛪ Minggu: syafaat perlindungan; pulang dengan berkat ke minggu depan. (Ikuti gereja.)"),
        "take_home": q("害怕時做第 8 步：天上的父，你是我的盾牌。真實危險立即求助。", "When afraid, do Step 8: Father, You are my shield. If danger is real, seek help at once.", "Khi sợ, làm bước 8: Cha, Ngài là khiên con. Nguy hiểm thật thì cầu giúp ngay.", "Saat takut, lakukan langkah 8: Bapa, Engkau perisaiku. Jika bahaya nyata, minta tolong segera."),
        "micro_theater": q("✋ 第 8 步：一手如盾擋在前面（擋開攻擊）。", "✋ Step 8: one hand as a shield in front (block the attack).", "✋ Bước 8: một tay như khiên chắn trước (chắn đòn).", "✋ Langkah 8: satu tangan seperti perisai di depan (menahan serangan)."),
        "one_action": q("這週害怕時做一次第 8 步；主日為一位受苦者代禱。", "This week do Step 8 once when afraid; on Sunday intercede for one sufferer.", "Tuần này khi sợ làm bước 8 một lần; Chúa Nhật cầu thay một người khổ.", "Minggu ini lakukan langkah 8 sekali saat takut; pada Minggu doakan satu orang yang menderita."),
        "prayer_std": q("天上的父，救我們脫離兇惡。你是避難所與盾牌；求你保護我們，也幫助我們把真實危險交給可信任的人。阿們。", "Father in heaven, deliver us from evil. You are our refuge and shield; protect us and help us bring real danger to trusted people. Amen.", "Cha trên trời, xin cứu chúng tôi khỏi điều ác. Ngài là nơi ẩn náu và khiên; xin giữ chúng tôi và giúp giao nguy hiểm thật cho người đáng tin. A-men.", "Bapa di surga, lepaskanlah kami dari yang jahat. Engkau perlindungan dan perisai; jagalah kami dan tolong kami membawa bahaya nyata kepada orang yang dipercaya. Amin."),
        "prayer_short": q("天上的父，你是我的盾牌，求你保護我、賜我平安。阿們。", "Father in heaven, You are my shield; protect me and give me peace. Amen.", "Cha trên trời, Ngài là khiên con; xin giữ con và ban bình an. A-men.", "Bapa di surga, Engkau perisaiku; lindungilah aku dan berilah damai. Amin."),
        "shield_cards": {
            "intro": q("點選：避難所／翅膀／籬笆／盾牌——神的保護圖畫。", "Tap: refuge / wings / hedge / shield—pictures of God's protection.", "Chạm: nơi ẩn náu / cánh / hàng rào / khiên—hình ảnh Chúa bảo vệ.", "Ketuk: perlindungan / sayap / pagar / perisai—gambar perlindungan Allah."),
            "items": [
                {"id": "refuge", "front": q("避難所", "Refuge", "Nơi ẩn náu", "Perlindungan"), "back": q("神是患難中隨時的幫助（詩 46:1）。", "God is a very present help in trouble (Ps 46:1).", "Đức Chúa Trời là sự giúp đỡ rất hiện diện trong hoạn nạn (Thi 46:1).", "Allah adalah pertolongan yang sangat nyata dalam kesesakan (Mzm 46:1).")},
                {"id": "wings", "front": q("翅膀", "Wings", "Cánh", "Sayap"), "back": q("投靠在他的翅膀底下（詩 91:4）。", "Under his wings shalt thou trust (Ps 91:4).", "Nương dưới cánh Ngài (Thi 91:4).", "Berteduh di bawah sayap-Nya (Mzm 91:4).")},
                {"id": "hedge", "front": q("籬笆", "Hedge", "Hàng rào", "Pagar"), "back": q("神四面圈上籬笆圍護（伯 1:10）。", "God has set a hedge about him (Job 1:10).", "Đức Chúa Trời rào bốn phía (Gióp 1:10).", "Allah memasang pagar sekeliling (Ayb 1:10).")},
                {"id": "inout", "front": q("出入保護", "Going out and in", "Ra vào được giữ", "Keluar masuk dijaga"), "back": q("你出你入，耶和華要保護你（詩 121:8）。", "The LORD shall preserve thy going out and thy coming in (Ps 121:8).", "Đức Giê-hô-va sẽ gìn giữ sự ra vào của con (Thi 121:8).", "TUHAN akan menjaga keluar masukmu (Mzm 121:8).")},
            ],
        },
        "stand_cards": {
            "intro": q("點選：正視惡≠恐懼；求脫離≠立刻沒有苦難。", "Tap: facing evil ≠ living in fear; asking deliverance ≠ instant end of all suffering.", "Chạm: nhìn điều ác ≠ sống trong sợ; cầu cứu ≠ hết khổ ngay.", "Ketuk: menghadapi yang jahat ≠ hidup dalam takut; mohon dilepaskan ≠ penderitaan langsung hilang."),
            "items": [
                {"id": "real", "front": q("惡是真實的", "Evil is real", "Điều ác là thật", "Yang jahat nyata"), "back": q("務要謹守警醒（彼前 5:8），但不把每件事都叫屬靈攻擊。", "Be sober, be vigilant (1 Pet 5:8), but do not name every issue a spiritual attack.", "Hãy tiết độ, tỉnh thức (1 Phi 5:8), nhưng đừng gọi mọi sự là tấn công thuộc linh.", "Sadarlah dan berjagalah (1 Ptr 5:8), tetapi jangan sebut setiap hal serangan rohani.")},
                {"id": "greater", "front": q("裡面的更大", "Greater within", "Đấng trong lớn hơn", "Yang di dalam lebih besar"), "back": q("那在你們裡面的，比那在世界上的更大（約壹 4:4）。", "Greater is he that is in you (1 Jn 4:4).", "Đấng ở trong các con lớn hơn (1 Gi 4:4).", "Dia yang di dalammu lebih besar (1 Yoh 4:4).")},
                {"id": "submit", "front": q("順服再抵擋", "Submit then resist", "Phục rồi chống", "Serahkan lalu lawan"), "back": q("先順服神、親近神（雅 4:7–8）。", "Submit to God and draw near first (Jas 4:7–8).", "Trước phục Chúa, đến gần Chúa (Gia 4:7–8).", "Serahkan diri kepada Allah dan mendekat dulu (Yak 4:7–8).")},
            ],
        },
        "prayer_card": {
            "storage_key": "b100_t2_l8_prayer",
            "title": q("🛡️ 盾牌小卡", "🛡️ Shield card", "🛡️ Thẻ khiên", "🛡️ Kartu perisai"),
            "prompt": q("害怕時對天父說：", "When afraid, say to Father:", "Khi sợ, thưa Cha:", "Saat takut, katakan kepada Bapa:"),
            "placeholder": q("天上的父，你是我的盾牌，求你保護我、賜我平安。", "Father in heaven, You are my shield; protect me and give me peace.", "Cha trên trời, Ngài là khiên con; xin giữ con và ban bình an.", "Bapa di surga, Engkau perisaiku; lindungilah aku dan berilah damai."),
            "save_hint": q("只存在本機，不會上傳。", "Saved only on this device.", "Chỉ lưu cục bộ.", "Hanya tersimpan lokal."),
            "care_note": q("真實危險：禱告也求助。不講恐怖故事，不把疾病簡化成鬼魔。", "Real danger: pray and seek help. No horror stories; do not reduce illness to demons.", "Nguy hiểm thật: cầu và xin giúp. Không kể chuyện rùng rợn; đừng giản bệnh thành quỷ.", "Bahaya nyata: berdoa dan minta tolong. Tanpa cerita horor; jangan menyederhanakan penyakit jadi setan."),
        },
        "action48": {
            "storage_key": "b100_t2_l8_action48",
            "label": q("48 小時行動打卡", "48-hour check-in", "Đánh dấu 48 giờ", "Centang 48 jam"),
            "done": q("已完成：害怕時做過第 8 步", "Done: used Step 8 when afraid", "Đã xong: đã làm bước 8 khi sợ", "Selesai: sudah pakai langkah 8 saat takut"),
            "todo": q("尚未打卡——害怕時做一次盾牌手勢即可", "Not yet—do the shield gesture once when afraid", "Chưa—khi sợ làm động tác khiên một lần", "Belum—saat takut lakukan gestur perisai sekali"),
        },
        "highlight_cards": [
            {"title": q("盾牌", "Shield", "Khiên", "Perisai"), "body": q("神是避難所與盾牌；一手擋前。", "God is refuge and shield; one hand in front.", "Chúa là nơi ẩn náu và khiên; một tay chắn trước.", "Allah adalah perlindungan dan perisai; satu tangan di depan.")},
            {"title": q("不恐懼", "No fear", "Không sợ", "Tanpa takut"), "body": q("裡面的比世界的更大。", "Greater is He in you than in the world.", "Đấng trong anh em lớn hơn thế gian.", "Yang di dalammu lebih besar daripada yang di dunia.")},
            {"title": q("也要求助", "Also seek help", "Cũng xin giúp", "Juga minta tolong"), "body": q("真實危險：禱告與求助不衝突。", "Real danger: prayer and help are not in conflict.", "Nguy hiểm thật: cầu nguyện và cầu giúp không mâu thuẫn.", "Bahaya nyata: doa dan bantuan tidak bertentangan.")},
        ],
        "gestures": [
            {"step": 1, "title": q("1. 盾牌", "1. Shield", "1. Khiên", "1. Perisai"), "cue": q("一手像拿盾擋在前面", "One hand held as a shield in front", "Một tay như cầm khiên chắn trước", "Satu tangan seperti memegang perisai di depan"), "desc": q("神是我們的盾牌。", "God is our shield.", "Chúa là khiên chúng ta.", "Allah adalah perisai kita.")},
        ],
        "child": {
            "parent_tip": q("👨‍👩‍👧 用「翅膀／盾牌」比喻；害怕就做手勢。不講鬼故事嚇人。", "👨‍👩‍👧 Use wings/shield pictures; gesture when afraid. No scary ghost stories.", "👨‍👩‍👧 Dùng cánh/khiên; khi sợ làm động tác. Không kể chuyện ma dọa.", "👨‍👩‍👧 Pakai gambar sayap/perisai; gestur saat takut. Tanpa cerita hantu menakutkan."),
            "goals": {
                "story": q("🎯 知道害怕時可以求天父保護。", "🎯 Know you may ask Father to protect you when afraid.", "🎯 Biết khi sợ có thể xin Cha bảo vệ.", "🎯 Tahu saat takut boleh meminta Bapa melindungi."),
                "climb": q("🎯 分辨：求保護≠永遠不會遇到困難。", "🎯 Tell: asking protection ≠ never facing hardship.", "🎯 Phân biệt: xin bảo vệ ≠ không bao giờ gặp khó.", "🎯 Bedakan: mohon perlindungan ≠ tidak pernah ada kesulitan."),
                "match": q("🎯 配對：盾牌／翅膀／求助／平安。", "🎯 Match: shield / wings / help / peace.", "🎯 Ghép: khiên / cánh / xin giúp / bình an.", "🎯 Cocokkan: perisai / sayap / minta tolong / damai."),
            },
            "story_frames": [
                q("1. 小雞遇到風雨，跑到母雞翅膀底下。", "1. Chicks run under the hen's wings when storms come.", "1. Gà con chạy dưới cánh mẹ khi mưa gió.", "1. Anak ayam berlari ke bawah sayap induk saat badai."),
                q("2. 天父的保護就像那對翅膀，溫暖又安全。", "2. Father's protection is like those wings—warm and safe.", "2. Sự bảo vệ của Cha như đôi cánh ấy—ấm và an toàn.", "2. Perlindungan Bapa seperti sayap itu—hangat dan aman."),
                q("3. 害怕時可以做盾牌手勢，說：你是我的盾牌。", "3. When afraid, do the shield gesture: You are my shield.", "3. Khi sợ, làm động tác khiên: Ngài là khiên con.", "3. Saat takut, lakukan gestur perisai: Engkau perisaiku."),
                q("4. 若真的有危險，要立刻告訴可信的大人。", "4. If danger is real, tell a trusted adult at once.", "4. Nếu nguy hiểm thật, nói ngay với người lớn đáng tin.", "4. Jika bahaya nyata, segera beri tahu orang dewasa yang dipercaya."),
            ],
            "activities": [
                q("✋ 第 8 步：盾牌擋前。", "✋ Step 8: shield in front.", "✋ Bước 8: khiên chắn trước.", "✋ Langkah 8: perisai di depan."),
                q("🗣️ 齊聲：你是我的盾牌！", "🗣️ Together: You are my shield!", "🗣️ Đồng thanh: Ngài là khiên con!", "🗣️ Bersama: Engkau perisaiku!"),
                q("🛡️ 「翅膀遊戲」：跑到安全的地方。", "🛡️ Wings game: run to a safe place.", "🛡️ Trò cánh: chạy đến chỗ an toàn.", "🛡️ Permainan sayap: lari ke tempat aman."),
            ],
            "climb_qs": [
                {"q": q("1. 害怕的時候，可以求天父保護嗎？", "1. When afraid, may you ask Father to protect you?", "1. Khi sợ, có được xin Cha bảo vệ không?", "1. Saat takut, bolehkah meminta Bapa melindungi?"), "ans": True},
                {"q": q("2. 求保護是不是表示永遠不會遇到困難？", "2. Does asking protection mean you will never face hardship?", "2. Xin bảo vệ có nghĩa không bao giờ gặp khó sao?", "2. Apakah mohon perlindungan berarti tidak pernah ada kesulitan?"), "ans": False},
                {"q": q("3. 真的有危險時，只要自己忍著、不要告訴大人嗎？", "3. If danger is real, should you just endure and not tell an adult?", "3. Nguy hiểm thật thì chỉ chịu, không nói người lớn sao?", "3. Jika bahaya nyata, haruskah hanya menahan dan tidak memberi tahu orang dewasa?"), "ans": False},
                {"q": q("4. 天父比世界上的惡更大嗎？", "4. Is Father greater than the evil in the world?", "4. Cha có lớn hơn điều ác trên thế gian không?", "4. Apakah Bapa lebih besar daripada yang jahat di dunia?"), "ans": True},
            ],
            "match_pairs": [
                {"id": "a", "left": q("盾牌", "Shield", "Khiên", "Perisai"), "right": q("擋開攻擊", "Block attack", "Chắn đòn", "Menahan serangan")},
                {"id": "b", "left": q("翅膀", "Wings", "Cánh", "Sayap"), "right": q("躲在安全裡", "Hide in safety", "Nấp chỗ an toàn", "Berlindung di tempat aman")},
                {"id": "c", "left": q("真實危險", "Real danger", "Nguy hiểm thật", "Bahaya nyata"), "right": q("告訴可信的大人", "Tell a trusted adult", "Nói người lớn đáng tin", "Beri tahu orang dewasa dipercaya")},
                {"id": "d", "left": q("裡面的更大", "Greater within", "Đấng trong lớn hơn", "Yang di dalam lebih besar"), "right": q("可以不害怕", "Need not fear", "Không cần sợ", "Tidak perlu takut")},
            ],
            "action": q("今天練習一次盾牌手勢，說「你是我的盾牌」。", "Practice the shield gesture once today: You are my shield.", "Hôm nay tập động tác khiên một lần: Ngài là khiên con.", "Hari ini latih gestur perisai sekali: Engkau perisaiku."),
            "reassurance": q("💛 天父看顧你；害怕可以說出來，也可以求幫助。", "💛 Father watches over you; you may name fear and ask for help.", "💛 Cha coi sóc bạn; sợ có thể nói ra và xin giúp.", "💛 Bapa menjaga kamu; takut boleh diucapkan dan minta tolong."),
        },
        "advance": {
            "context": q("原文 ponēros 可指邪惡或那惡者；約 17:15 求在世界中蒙保守。趕鬼不在本課。", "Greek ponēros may mean evil or the evil one; John 17:15 asks keeping in the world. Exorcism out of scope.", "Ponēros có thể chỉ điều ác hoặc kẻ ác; Gi 17:15 cầu được giữ trong thế gian. Đuổi quỷ ngoài phạm vi.", "Ponēros dapat berarti yang jahat atau si jahat; Yoh 17:15 memohon dijaga di dalam dunia. Pengusiran roh di luar cakupan."),
            "ext_guard": q("外部詞條僅背景；精神疾病需專業協助。", "External links background only; mental illness needs professional help.", "Liên kết ngoài chỉ nền; bệnh tâm thần cần hỗ trợ chuyên môn.", "Tautan luar hanya latar; penyakit jiwa butuh bantuan profesional."),
            "word_study": [
                {"term": q("πονηρός／兇惡、惡者", "πονηρός / evil, the evil one", "πονηρός / điều ác, kẻ ác", "πονηρός / yang jahat, si jahat"), "gloss": q("邪惡／那惡者", "evil / the evil one", "điều ác / kẻ ác", "yang jahat / si jahat"), "note": q("求脫離惡，不是把神當保鑣。", "Ask deliverance; do not treat God as a hired guard.", "Cầu cứu khỏi điều ác; đừng coi Chúa là vệ sĩ thuê.", "Mohon dilepaskan; jangan perlakukan Allah sebagai pengawal sewaan."), "links": [{"href": "https://www.blueletterbible.org/lexicon/g4190/kjv/tr/0-1/", "title": q("BLB｜G4190", "BLB | G4190", "BLB | G4190", "BLB | G4190")}]},
            ],
            "tensions": [
                {"title": q("正視惡 vs 不恐懼", "Real evil vs no fear", "Nhìn điều ác vs không sợ", "Jahatyata vs tanpa takut"), "body": q("警醒，但不把每件事都叫屬靈攻擊。", "Watchful, but do not name every issue a spiritual attack.", "Tỉnh thức, nhưng đừng gọi mọi sự là tấn công thuộc linh.", "Berjaga, tetapi jangan sebut setiap hal serangan rohani.")},
                {"title": q("求脫離 vs 苦難仍在", "Deliverance vs ongoing suffering", "Cầu cứu vs khổ còn", "Pelepasan vs penderitaan berlanjut"), "body": q("神可能陪我們走過患難，不一定立刻挪走。", "God may walk with us through trouble, not always remove it at once.", "Chúa có thể đi với ta trong hoạn nạn, không luôn cất ngay.", "Allah boleh berjalan bersama kita dalam kesusahan, tidak selalu menyingkirkannya seketika.")},
            ],
            "reflect": [
                q("你最需要哪一幅保護圖畫（避難所／翅膀／籬笆／盾牌）？", "Which protection picture do you need most (refuge/wings/hedge/shield)?", "Bạn cần bức tranh bảo vệ nào nhất (ẩn náu/cánh/hàng rào/khiên)?", "Gambar perlindungan mana yang paling kamu butuhkan (perlindungan/sayap/pagar/perisai)?"),
                q("若有真實危險，你會先找誰求助？", "If danger is real, whom will you seek first?", "Nếu nguy hiểm thật, bạn sẽ tìm ai trước?", "Jika bahaya nyata, siapa yang akan kamu cari lebih dulu?"),
            ],
        },
        "appendix": {
            "schedule": [
                q("① 第 8 步手勢 6 分", "1) Step 8 · 6 min", "1) Bước 8 · 6 phút", "1) Langkah 8 · 6 mnt"),
                q("② 保護四圖 12 分", "2) Four pictures · 12 min", "2) Bốn tranh · 12 phút", "2) Empat gambar · 12 mnt"),
                q("③ 共讀 8–10 分", "3) Shared reading · 8–10 min", "3) Đọc chung · 8–10 phút", "3) Baca bersama · 8–10 mnt"),
                q("④ 主日代禱對照 5 分", "4) Sunday map · 5 min", "4) Đối chiếu Chúa Nhật · 5 phút", "4) Peta Minggu · 5 mnt"),
                q("⑤ 盾牌小卡 8 分", "5) Shield card · 8 min", "5) Thẻ khiên · 8 phút", "5) Kartu perisai · 8 mnt"),
            ],
            "worship_notes": q("本課對應代禱保護。趕鬼不討論。依所屬教會程序。", "Maps to protection intercession. No exorcism discussion. Follow your church.", "Ứng cầu thay bảo vệ. Không bàn đuổi quỷ. Theo hội thánh.", "Sejajar syafaat perlindungan. Tanpa diskusi pengusiran roh. Ikuti gereja."),
            "props": [q("盾牌／翅膀圖卡", "Shield/wings cards", "Thẻ khiên/cánh", "Kartu perisai/sayap")],
            "sticking_points": [
                {"q": q("卡點 A：把憂鬱說成被附。", "Point A: naming depression as possession.", "Điểm A: gọi trầm cảm là bị quỷ.", "Kendala A: menyebut depresi sebagai kerasukan."), "a": q("溫柔帶回：需要牧者與專業一起陪伴。", "Gently return: needs pastor and professional care together.", "Nhẹ đưa về: cần mục sư và chuyên môn cùng đồng hành.", "Kembalikan lembut: butuh gembala dan bantuan profesional bersama.")},
                {"q": q("卡點 B：講恐怖故事嚇人。", "Point B: using horror stories to scare.", "Điểm B: kể chuyện rùng rợn dọa.", "Kendala B: memakai cerita horor untuk menakut-nakuti."), "a": q("立即停止；用盾牌與翅膀的溫暖圖畫。", "Stop at once; use warm shield and wings pictures.", "Dừng ngay; dùng hình khiên và cánh ấm áp.", "Hentikan segera; pakai gambar perisai dan sayap yang hangat.")},
            ],
            "excuses": [
                {"q": q("1. 求了保護就不該再害怕。", "1. If I asked protection I should never feel fear.", "1. Đã xin bảo vệ thì không được sợ nữa.", "1. Kalau sudah minta perlindungan, tidak boleh takut lagi."), "a": q("害怕可以帶到父面前；祂是盾牌。", "Fear may be brought to the Father; He is the shield.", "Sợ có thể mang đến Cha; Ngài là khiên.", "Takut boleh dibawa kepada Bapa; Ia adalah perisai.")},
                {"q": q("2. 禱告就好，不要報案。", "2. Prayer is enough; do not report.", "2. Cầu là đủ, đừng báo.", "2. Doa saja cukup, jangan laporkan."), "a": q("真實危險：禱告和求助不衝突。", "Real danger: prayer and seeking help are not in conflict.", "Nguy hiểm thật: cầu và xin giúp không mâu thuẫn.", "Bahaya nyata: doa dan mencari bantuan tidak bertentangan.")},
            ],
            "do_not_use_redbox": q("🛡️ 刻意不採用：① 恐怖故事嚇人；② 憂鬱／創傷＝被附；③ 趕鬼課；④ 禁止向單位求助。", "🛡️ Do Not Use: (1) horror stories; (2) depression/trauma = possession; (3) exorcism class; (4) forbidding agency help.", "🛡️ Không dùng: (1) chuyện rùng rợn; (2) trầm cảm/chấn thương = bị quỷ; (3) lớp đuổi quỷ; (4) cấm cầu đơn vị giúp.", "🛡️ Jangan: (1) cerita horor; (2) depresi/trauma = kerasukan; (3) kelas pengusiran; (4) melarang bantuan lembaga."),
            **safety_appendix_common(),
            "child_lead": q("兒童：翅膀故事→盾牌手勢→告訴可信大人。", "Kids: wings story → shield gesture → tell a trusted adult.", "Thiếu nhi: chuyện cánh → động tác khiên → nói người lớn đáng tin.", "Anak: cerita sayap → gestur perisai → beri tahu orang dewasa dipercaya."),
        },
    }
    write_pack(UNIT_ID, pack)


if __name__ == "__main__":
    main()
