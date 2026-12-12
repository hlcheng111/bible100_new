# -*- coding: utf-8 -*-
"""Build T4-T2-L7 study pack (lead us not into temptation). Run: python scripts/build_t2_l7_study_pack.py"""
from __future__ import annotations

from _t2_three_wills_common import (
    base_pack_shell,
    load_canon_verses,
    q,
    safety_appendix_common,
    scripture_from_key,
    write_pack,
)

UNIT_ID = "T4-T2-L7"
HERO = "assets/t2/T4-T2-L7_hero_notext.webp"
CHILD = "assets/t2/kids/T4-T2-L7_child_story.webp"
KEYS = ("40:6:13", "46:10:13", "40:26:41", "59:1:13")


def main() -> None:
    verses = load_canon_verses()
    for k in KEYS:
        if k not in verses:
            raise KeyError(k)
    pack = base_pack_shell(
        unit_id=UNIT_ID,
        title=q("不叫我們遇見試探", "Lead Us Not into Temptation", "Xin chớ đem chúng tôi vào sự cám dỗ", "Janganlah Membawa Kami ke dalam Pencobaan"),
        hero=HERO,
        child=CHILD,
        gallery=["../../images/t4/t2/v3/v3_s025_steps_5_8.jpg"],
        scripture_primary=scripture_from_key(verses, "40:6:13"),
        memory_keys=list(KEYS),
        can_do=q(
            "能分辨試探≠犯罪，並在門口轉身求出路；主日願意彼此守望（同性別、可信任）。",
            "Tell temptation ≠ sin, turn away early and ask for a way out, and welcome gender-safe mutual watchcare on Sunday.",
            "Phân biệt cám dỗ ≠ phạm tội, quay đi sớm và xin lối thoát, và sẵn sàng canh giữ nhau (cùng giới, đáng tin) Chúa Nhật.",
            "Membedakan pencobaan ≠ dosa, berbalik lebih awal dan mohon jalan keluar, serta menyambut saling menjaga sejenis kelamin yang dipercaya pada Minggu.",
        ),
        hymn_refs=[
            q("《堅固保障》", "A Mighty Fortress", "Đồn lũy vững vàng", "Benteng yang Kukuh"),
            q("《求主使我近十架》", "Near the Cross", "Xin cho con gần thập tự", "Dekat Salib"),
            q("《奇異恩典》", "Amazing Grace", "Ân Điển Lạ Lùng", "Anugerah yang Mengagumkan"),
        ],
        rag_boundary=q(
            "不恐嚇羞辱貼標籤；不把一切困難說成屬靈攻擊；守望要有界線；跌倒可回轉。",
            "No fear/shame/labels; do not call every hardship a spiritual attack; watchcare needs boundaries; the fallen may return.",
            "Không dọa nhục gắn nhãn; không gọi mọi khó khăn là tấn công thuộc linh; canh giữ cần ranh giới; ngã có thể trở lại.",
            "Tanpa takut/malu/label; jangan sebut setiap kesulitan serangan rohani; saling jaga butuh batas; yang jatuh boleh kembali.",
        ),
    )
    pack["slides"] = [
        {"slide_no": 1, "layout": "hero", "title": q("誠實軟弱・求保守", "Honest weakness · ask protection", "Thành thật yếu đuối · xin giữ", "Jujur lemah · mohon perlindungan"),
         "bullets": {"zh-Hant": ["不是神害人", "求分辨與出路"], "en": ["God does not tempt to evil", "Ask discernment & a way out"], "vi": ["Chúa không cám dỗ làm ác", "Xin phân biệt & lối thoát"], "id": ["Allah tidak mencobai kepada jahat", "Mohon pembedaan & jalan keluar"]},
         "speaker_note": q("雅 1:13–14。", "Jas 1:13–14.", "Gia 1:13–14.", "Yak 1:13–14.")},
        {"slide_no": 2, "layout": "content", "title": q("第 7 步手勢", "Step 7 gesture", "Động tác bước 7", "Gestur langkah 7"),
         "bullets": {"zh-Hant": ["掌心外擋＝不遇", "轉頭＝見試探就離"], "en": ["Palms out = not into", "Turn head = leave temptation"], "vi": ["Lòng bàn tay chắn = chớ vào", "Quay đầu = thấy cám dỗ thì đi"], "id": ["Telapak keluar = jangan masuk", "Palingkan kepala = tinggalkan pencobaan"]},
         "speaker_note": q("不靠近、不多看、轉身。", "Don't draw near, don't linger looking, turn.", "Đừng lại gần, đừng nhìn lâu, quay đi.", "Jangan mendekat, jangan lama memandang, berbalik.")},
        {"slide_no": 3, "layout": "content", "title": q("主日守望", "Sunday watchcare", "Canh giữ Chúa Nhật", "Saling jaga Minggu"),
         "bullets": {"zh-Hant": ["警醒禱告", "同性別可信任"], "en": ["Watch and pray", "Same-gender trusted peers"], "vi": ["Tỉnh thức cầu nguyện", "Cùng giới đáng tin"], "id": ["Berjaga dan berdoa", "Sebaya sejenis yang dipercaya"]},
         "speaker_note": q("太 26:41；依教會小組方式。", "Matt 26:41; follow church small-group ways.", "Mat 26:41; theo nhóm hội thánh.", "Mat 26:41; ikuti cara kelompok gereja.")},
        {"slide_no": 4, "layout": "content", "title": q("試探≠犯罪", "Tempted ≠ sinning", "Cám dỗ ≠ phạm tội", "Diccoba ≠ berdosa"),
         "bullets": {"zh-Hant": ["念頭可轉身", "約瑟三招"], "en": ["A thought can turn", "Joseph's three moves"], "vi": ["Ý nghĩ có thể quay", "Ba cách của Giô-sép"], "id": ["Pikiran bisa berbalik", "Tiga langkah Yusuf"]},
         "speaker_note": q("看見→喜愛→行動；越早轉身越好。", "See→desire→act; earlier turn is safer.", "Thấy→thích→làm; quay sớm càng tốt.", "Lihat→ingin→bertindak; semakin awal berbalik semakin aman.")},
        {"slide_no": 5, "layout": "content", "title": q("神必開出路", "God opens a way", "Chúa mở lối thoát", "Allah membuka jalan"),
         "bullets": {"zh-Hant": ["林前 10:13", "跌倒可回轉"], "en": ["1 Cor 10:13", "Fallen may return"], "vi": ["1 Cô 10:13", "Ngã có thể trở lại"], "id": ["1 Kor 10:13", "Yang jatuh boleh kembali"]},
         "speaker_note": q("不羞辱正在掙扎的人。", "Do not shame those who struggle.", "Không làm nhục người đang chiến đấu.", "Jangan mempermalukan yang sedang berjuang.")},
    ]
    pack["flashcards"] = [
        {"id": "t2l7-fc-1", "verse_key": "40:6:13", "front": q("第三求（上）是什麼？", "What is the third ask (first half)?", "Cầu thứ ba (nửa đầu)?", "Permintaan ketiga (bagian awal)?"), "back": q("不叫我們遇見試探。", "Lead us not into temptation.", "Xin chớ đem chúng tôi vào sự cám dỗ.", "Janganlah membawa kami ke dalam pencobaan.")},
        {"id": "t2l7-fc-2", "verse_key": "46:10:13", "front": q("受試探時神怎樣？", "In temptation, God…?", "Khi bị cám dỗ, Chúa…?", "Dalam pencobaan, Allah…?"), "back": q("信實的，總要開一條出路。", "Faithful… will… make a way to escape.", "Thành tín… sẽ mở lối thoát.", "Setia… akan… memberikan jalan keluar.")},
        {"id": "t2l7-fc-3", "verse_key": "40:26:41", "front": q("耶穌對門徒說？", "Jesus told the disciples?", "Chúa Jêsus bảo môn đồ?", "Yesus berkata kepada murid?"),"back": q("總要警醒禱告，免得入了迷惑。", "Watch and pray, that ye enter not into temptation.", "Hãy tỉnh thức và cầu nguyện, kẻo sa vào sự cám dỗ.", "Berjaga-jagalah dan berdoalah, supaya kamu jangan jatuh ke dalam pencobaan.")},
        {"id": "t2l7-fc-4", "verse_key": "59:1:13", "front": q("可以說「神試探我」嗎？", "May we say 'God tempts me'?", "Có được nói 'Chúa cám dỗ tôi' không?", "Bolehkah bilang 'Allah mencobai aku'?"),"back": q("不可；神不能被惡試探，也不試探人。", "No; God cannot be tempted with evil, neither tempteth he any man.", "Không; Đức Chúa Trời chẳng bị sự dữ cám dỗ, chính Ngài cũng không cám dỗ ai.", "Tidak; Allah tidak dapat dicobai oleh yang jahat, dan Ia sendiri tidak mencobai siapa pun.")},
    ]
    pack["quiz"] = [
        {"id": "t2l7-q1", "verse_key": "59:1:13",
         "question": q("「不叫我們遇見試探」主要意思？", "'Lead us not into temptation' mainly means?", "'Chớ đem vào cám dỗ' chủ yếu nghĩa?", "'Janganlah membawa kami ke dalam pencobaan' terutama berarti?"),
         "options": {"zh-Hant": ["承認軟弱，求保守與出路", "指控神會害人跌倒", "保證永遠沒有誘惑", "把一切困難都叫屬靈攻擊"], "en": ["Admit weakness; ask protection and a way out", "Accuse God of causing falls", "Guarantee zero temptation forever", "Call every hardship a spiritual attack"], "vi": ["Nhận yếu đuối; xin giữ và lối thoát", "Đổ lỗi Chúa khiến ngã", "Bảo đảm không còn cám dỗ", "Gọi mọi khó khăn là tấn công thuộc linh"], "id": ["Mengakui kelemahan; mohon perlindungan dan jalan keluar", "Menuduh Allah menyebabkan kejatuhan", "Menjamin nol pencobaan selamanya", "Menyebut setiap kesulitan serangan rohani"]},
         "answer_index": 0, "explanation": q("神不試探人作惡；我們求保守。", "God does not tempt to evil; we ask protection.", "Chúa không cám dỗ làm ác; ta xin giữ.", "Allah tidak mencobai kepada yang jahat; kita mohon perlindungan.")},
        {"id": "t2l7-q2", "verse_key": "46:10:13",
         "question": q("受試探等於犯罪嗎？", "Is being tempted the same as sinning?", "Bị cám dỗ có bằng phạm tội không?", "Apakah dicobai sama dengan berdosa?"),
         "options": {"zh-Hant": ["否；可及早轉身，也不養大私慾", "是；一有念頭就完了", "是；所以該被公開羞辱", "否；所以可以故意走進危險"], "en": ["No; turn early and do not feed desire", "Yes; one thought means ruin", "Yes; so public shame is required", "No; so you may walk into danger on purpose"], "vi": ["Không; quay sớm và đừng nuôi dục vọng", "Có; một ý nghĩ là xong", "Có; nên phải làm nhục công khai", "Không; nên cố ý vào chỗ nguy"], "id": ["Tidak; berbalik lebih awal dan jangan pelihara keinginan", "Ya; satu pikiran berarti hancur", "Ya; jadi malu publik wajib", "Tidak; jadi boleh sengaja masuk bahaya"]},
         "answer_index": 0, "explanation": q("來 4:15；雅 1:15。", "Heb 4:15; Jas 1:15.", "Hê 4:15; Gia 1:15.", "Ibr 4:15; Yak 1:15.")},
        {"id": "t2l7-q3", "verse_key": "40:26:41",
         "question": q("約瑟面對試探的實招？", "Joseph's practical moves?", "Cách thực tế của Giô-sép?", "Langkah praktis Yusuf?"),
         "options": {"zh-Hant": ["不聽從、不在一處、逃跑", "偷偷看久一點再決定", "只靠意志力硬撐不求出路", "公開羞辱對方才停"], "en": ["Refuse, avoid being alone together, flee", "Look longer in secret then decide", "White-knuckle alone with no way out", "Publicly shame the other first"], "vi": ["Không nghe, không ở cùng, chạy", "Lén nhìn lâu rồi quyết", "Chỉ cứng bằng ý chí không xin lối", "Làm nhục công khai đối phương trước"], "id": ["Menolak, menghindari berdua, melarikan diri", "Melihat lebih lama diam-diam lalu putuskan", "Mengandalkan tekad sendiri tanpa jalan keluar", "Mempermalukan lawan di depan umum dulu"]},
         "answer_index": 0, "explanation": q("創 39:10–12。", "Gen 39:10–12.", "Sáng 39:10–12.", "Kej 39:10–12.")},
        {"id": "t2l7-q4", "verse_key": "46:10:13",
         "question": q("牧養上應避免？", "Pastorally avoid?", "Nên tránh?", "Hindari?"),
         "options": {"zh-Hant": ["恐嚇羞辱貼標籤", "陪伴掙扎者並可轉介專業", "同性別可信任守望", "跌倒後指向施恩寶座"], "en": ["Fear, shame, and labels", "Companion struggling people and refer professionally when needed", "Same-gender trusted watchcare", "Point the fallen to the throne of grace"], "vi": ["Dọa nhục gắn nhãn", "Đồng hành người chiến đấu và chuyển chuyên môn khi cần", "Canh giữ cùng giới đáng tin", "Sau khi ngã hướng đến ngôi ân điển"], "id": ["Takut, malu, dan label", "Dampingi yang berjuang dan rujuk profesional bila perlu", "Saling jaga sejenis yang dipercaya", "Setelah jatuh arahkan ke takhta anugerah"]},
         "answer_index": 0, "explanation": q("不恐嚇、不羞辱、不貼標籤。", "No fear, no shame, no labels.", "Không dọa, không nhục, không gắn nhãn.", "Tanpa takut, tanpa malu, tanpa label.")},
    ]
    pack["proto_content"] = {
        "hero_lead": q("第三求：不叫我們遇見試探——誠實軟弱，求保守與出路；試探≠犯罪。", "Third ask: lead us not into temptation—honest about weakness, ask protection and a way out; temptation ≠ sin.", "Cầu ba: chớ đem vào cám dỗ—thành thật yếu đuối, xin giữ và lối thoát; cám dỗ ≠ phạm tội.", "Permintaan ketiga: janganlah membawa kami ke dalam pencobaan—jujur tentang kelemahan, mohon perlindungan dan jalan keluar; pencobaan ≠ dosa."),
        "worship_bridge": q("⛪ 主日對應：代禱守望——不獨自面對。（依所屬教會程序）", "⛪ Sunday: intercession & watchcare—do not face alone. (Follow your church's order.)", "⛪ Chúa Nhật: cầu thay & canh giữ—không đối diện một mình. (Theo hội thánh.)", "⛪ Minggu: syafaat & saling jaga—jangan hadapi sendirian. (Ikuti tata gereja.)"),
        "take_home": q("快發脾氣／說謊／明知不對時，停三秒做第 7 步求出路；找一位同性別可信任肢體互禱。", "When anger/lying/wrong urges rise, pause three seconds for Step 7 and a way out; pair with a trusted same-gender peer for prayer.", "Khi sắp nóng/nói dối/làm điều sai, dừng ba giây làm bước 7 xin lối thoát; tìm một anh chị cùng giới đáng tin cầu cho nhau.", "Saat marah/bohong/dorongan salah muncul, jeda tiga detik untuk langkah 7 dan jalan keluar; berpasangan dengan sebaya sejenis yang dipercaya untuk doa."),
        "micro_theater": q("✋ 第 7 步：兩掌外擋→頭轉向另一面（不靠近、不多看）。", "✋ Step 7: palms outward block → head turns aside (don't draw near, don't linger looking).", "✋ Bước 7: hai lòng bàn tay chắn ra → đầu quay sang bên (đừng lại gần, đừng nhìn lâu).", "✋ Langkah 7: telapak keluar menahan → kepala berpaling (jangan mendekat, jangan lama memandang)."),
        "one_action": q("這週遇試探時做第 7 步＋出路禱告；主日後約一位同性別肢體互禱一次。", "This week use Step 7 + way-out prayer when tempted; after Sunday arrange one mutual prayer with a same-gender peer.", "Tuần này khi bị cám dỗ làm bước 7 + cầu lối thoát; sau Chúa Nhật hẹn một anh chị cùng giới cầu một lần.", "Minggu ini pakai langkah 7 + doa jalan keluar saat dicobai; setelah Minggu atur satu doa saling dengan sebaya sejenis."),
        "prayer_std": q("天上的父，不叫我們遇見試探。求你保守我們的眼目與腳步，開出路叫我們能站穩；也幫助我們彼此守望，跌倒時坦然回轉。阿們。", "Father in heaven, lead us not into temptation. Guard our eyes and steps, open a way that we may stand; help us watch for one another and return boldly when we fall. Amen.", "Cha trên trời, xin chớ đem chúng tôi vào sự cám dỗ. Xin giữ mắt và bước chân, mở lối thoát để chúng tôi đứng vững; cũng giúp canh giữ nhau và trở lại cách mạnh dạn khi ngã. A-men.", "Bapa di surga, janganlah membawa kami ke dalam pencobaan. Jagalah mata dan langkah kami, bukakan jalan keluar supaya kami teguh; tolong kami saling menjaga dan kembali dengan berani ketika jatuh. Amin."),
        "prayer_short": q("天上的父，幫我停一下，求你給我出路。阿們。", "Father in heaven, help me pause; give me a way out. Amen.", "Cha trên trời, giúp con dừng lại; xin cho lối thoát. A-men.", "Bapa di surga, tolong aku berhenti sejenak; berikan jalan keluar. Amin."),
        "tempt_cards": {
            "intro": q("點選：試探≠犯罪；看見→喜愛→行動；約瑟三招。", "Tap: tempted ≠ sinning; see→desire→act; Joseph's three moves.", "Chạm: cám dỗ ≠ phạm tội; thấy→thích→làm; ba cách Giô-sép.", "Ketuk: dicoba ≠ berdosa; lihat→ingin→bertindak; tiga langkah Yusuf."),
            "items": [
                {"id": "notsin", "front": q("試探≠犯罪", "Tempted ≠ sin", "Cám dỗ ≠ tội", "Diccoba ≠ dosa"), "back": q("念頭可轉身；耶穌也曾受試探卻未犯罪（來 4:15）。", "A thought can turn; Jesus was tempted yet without sin (Heb 4:15).", "Ý nghĩ có thể quay; Chúa Jêsus也曾 bị cám dỗ nhưng không phạm tội (Hê 4:15).", "Pikiran bisa berbalik; Yesus dicobai namun tanpa dosa (Ibr 4:15).")},
                {"id": "see", "front": q("看見→喜愛→行動", "See → desire → act", "Thấy → thích → làm", "Lihat → ingin → bertindak"), "back": q("越早在「看見」時轉身越穩。", "The earlier you turn at 'see,' the steadier.", "Quay càng sớm lúc 'thấy' càng vững.", "Semakin awal berbalik saat 'lihat,' semakin teguh.")},
                {"id": "joseph", "front": q("約瑟三招", "Joseph's three", "Ba cách Giô-sép", "Tiga langkah Yusuf"), "back": q("不聽從、不在一處、逃跑（創 39）。", "Refuse, avoid being alone together, flee (Gen 39).", "Không nghe, không ở cùng, chạy (Sáng 39).", "Menolak, menghindari berdua, melarikan diri (Kej 39).")},
                {"id": "wayout", "front": q("神開出路", "God's way out", "Chúa mở lối", "Jalan keluar Allah"), "back": q("信實的，必不叫過於所能受（林前 10:13）。", "Faithful; will not suffer you to be tempted above that ye are able (1 Cor 10:13).", "Thành tín; chẳng để các ngươi bị cám dỗ quá sức (1 Cô 10:13).", "Setia; tidak akan membiarkan kamu dicobai melampaui kekuatanmu (1 Kor 10:13).")},
            ],
        },
        "watch_prompt": {
            "intro": q("寫下一位同性別、可信任、可彼此守望禱告的人（可不公開）。", "Write one same-gender trusted person for mutual watchcare prayer (need not be public).", "Viết một người cùng giới, đáng tin, có thể canh giữ cầu nguyện (không bắt buộc công khai).", "Tulis satu orang sejenis yang dipercaya untuk doa saling jaga (tidak harus publik)."),
            "storage_key": "b100_t2_l7_watch",
        },
        "prayer_card": {
            "storage_key": "b100_t2_l7_prayer",
            "title": q("🕊️ 出路小卡", "🕊️ Way-out card", "🕊️ Thẻ lối thoát", "🕊️ Kartu jalan keluar"),
            "prompt": q("當試探靠近時，你要停三秒對天父說：", "When temptation nears, pause three seconds and say to Father:", "Khi cám dỗ đến gần, dừng ba giây thưa Cha:", "Saat pencobaan mendekat, jeda tiga detik dan bilang kepada Bapa:"),
            "placeholder": q("天上的父，幫我停一下，求你給我出路。", "Father in heaven, help me pause; give me a way out.", "Cha trên trời, giúp con dừng lại; xin cho lối thoát.", "Bapa di surga, tolong aku berhenti sejenak; berikan jalan keluar."),
            "save_hint": q("只存在本機，不會上傳。", "Saved only on this device.", "Chỉ lưu cục bộ.", "Hanya tersimpan lokal."),
            "care_note": q("一邊求保守，一邊故意走進危險，是在試探神；守望選同性別可信任者。", "Asking protection while walking into danger tests God; choose same-gender trusted watchcare.", "Xin giữ mà cố ý vào chỗ nguy là thử Chúa; chọn người cùng giới đáng tin canh giữ.", "Memohon perlindungan sambil masuk bahaya mencobai Allah; pilih saling jaga sejenis yang dipercaya."),
        },
        "action48": {
            "storage_key": "b100_t2_l7_action48",
            "label": q("48 小時行動打卡", "48-hour check-in", "Đánh dấu 48 giờ", "Centang 48 jam"),
            "done": q("已完成：遇試探時做過第 7 步求出路", "Done: used Step 7 for a way out when tempted", "Đã xong: đã làm bước 7 xin lối khi bị cám dỗ", "Selesai: sudah pakai langkah 7 mohon jalan keluar saat dicobai"),
            "todo": q("尚未打卡——下次停三秒做一次即可", "Not yet—next time pause three seconds once", "Chưa—lần tới dừng ba giây một lần", "Belum—lain kali jeda tiga detik sekali"),
        },
        "highlight_cards": [
            {"title": q("試探≠犯罪", "Tempted ≠ sin", "Cám dỗ ≠ tội", "Diccoba ≠ dosa"), "body": q("念頭可轉身；不養大私慾。", "A thought can turn; do not feed desire.", "Ý nghĩ có thể quay; đừng nuôi dục vọng.", "Pikiran bisa berbalik; jangan pelihara keinginan.")},
            {"title": q("出路", "Way out", "Lối thoát", "Jalan keluar"), "body": q("神是信實的，總要開出路（林前 10:13）。", "God is faithful and will make a way (1 Cor 10:13).", "Chúa thành tín và sẽ mở lối (1 Cô 10:13).", "Allah setia dan akan memberi jalan (1 Kor 10:13).")},
            {"title": q("守望有界線", "Watchcare with limits", "Canh giữ có ranh giới", "Saling jaga berbatas"), "body": q("同性別、可信任；分享程度由當事人決定。", "Same-gender, trusted; disclosure level chosen by the person.", "Cùng giới, đáng tin; mức chia sẻ do đương sự quyết.", "Sejenis, dipercaya; tingkat berbagi ditentukan orangnya.")},
        ],
        "gestures": [
            {"step": 1, "title": q("1. 不遇（外擋）", "1. Not into (block)", "1. Chớ vào (chắn)", "1. Jangan masuk (tahan)"), "cue": q("兩手心向外相併擋在前面", "Palms outward joined as a front block", "Hai lòng bàn tay ra ngoài chặn trước", "Telapak menghadap keluar digabung menahan di depan"), "desc": q("求保守，不靠近陷阱。", "Ask protection; do not draw near the trap.", "Xin giữ; đừng lại gần bẫy.", "Mohon perlindungan; jangan mendekati perangkap.")},
            {"step": 2, "title": q("2. 見試探（轉頭）", "2. See temptation (turn)", "2. Thấy cám dỗ (quay đầu)", "2. Melihat pencobaan (berpaling)"), "cue": q("頭側向另一面", "Head turns to the other side", "Đầu nghiêng sang bên kia", "Kepala berpaling ke sisi lain"), "desc": q("不多看，轉身離開。", "Do not linger looking; turn and leave.", "Đừng nhìn lâu; quay đi.", "Jangan lama memandang; berbalik dan pergi.")},
        ],
        "child": {
            "parent_tip": q("👨‍👩‍👧 用「岔路提燈」比喻；練習停三秒轉身。不羞辱、不貼標籤。", "👨‍👩‍👧 Use fork-in-road lantern; practice three-second turn. No shame, no labels.", "👨‍👩‍👧 Dùng đèn ở ngã ba; tập dừng ba giây quay. Không nhục, không gắn nhãn.", "👨‍👩‍👧 Pakai lentera di persimpangan; latih jeda tiga detik berbalik. Tanpa malu, tanpa label."),
            "goals": {
                "story": q("🎯 知道可以求天父幫忙走對的路。", "🎯 Know you may ask Father to help take the good path.", "🎯 Biết có thể xin Cha giúp đi đường tốt.", "🎯 Tahu boleh meminta Bapa menolong berjalan di jalan baik."),
                "climb": q("🎯 分辨：被引誘的念頭≠已經做錯。", "🎯 Tell a tempting thought ≠ already doing wrong.", "🎯 Phân biệt: ý nghĩ cám dỗ ≠ đã làm sai.", "🎯 Bedakan: pikiran pencobaan ≠ sudah berbuat salah."),
                "match": q("🎯 配對：停一下／轉身／找人禱告／神開出路。", "🎯 Match: pause / turn / pray with someone / God opens a way.", "🎯 Ghép: dừng / quay / cầu với ai đó / Chúa mở lối.", "🎯 Cocokkan: jeda / berbalik / doa dengan seseorang / Allah membuka jalan."),
            },
            "story_frames": [
                q("1. 山路上有坑洞，天父牽著你的手提醒你。", "1. On a steep path there are holes; Father holds your hand and warns you.", "1. Đường núi có hố; Cha nắm tay và nhắc bạn.", "1. Di jalan curam ada lubang; Bapa memegang tanganmu dan mengingatkan."),
                q("2. 祂也指一條穩當的小路繞過去——那就是出路。", "2. He also points a safer path around—that is the way out.", "2. Ngài cũng chỉ lối nhỏ vững để vòng qua—đó là lối thoát.", "2. Ia juga menunjuk jalan kecil yang lebih aman—itulah jalan keluar."),
                q("3. 若心裡浮起不好的念頭，可以停三秒說：幫我停一下。", "3. If a wrong urge rises, pause three seconds: help me stop.", "3. Nếu nổi ý xấu, dừng ba giây: giúp con dừng lại.", "3. Jika dorongan salah muncul, jeda tiga detik: tolong aku berhenti."),
                q("4. 也可以請可信的大人或朋友一起禱告。", "4. You may also ask a trusted adult or friend to pray with you.", "4. Cũng có thể nhờ người lớn hoặc bạn đáng tin cầu cùng.", "4. Kamu juga boleh meminta orang dewasa atau teman yang dipercaya berdoa bersama."),
            ],
            "activities": [
                q("✋ 第 7 步：擋→轉。", "✋ Step 7: block → turn.", "✋ Bước 7: chắn → quay.", "✋ Langkah 7: tahan → berpaling."),
                q("🗣️ 齊聲：幫我停一下，給我出路！", "🗣️ Together: Help me pause; give me a way out!", "🗣️ Đồng thanh: Giúp con dừng lại; cho lối thoát!", "🗣️ Bersama: Tolong aku berhenti; berikan jalan keluar!"),
                q("🛤️ 「岔路遊戲」：選亮的那一條走。", "🛤️ Fork game: choose the lit path.", "🛤️ Trò ngã ba: chọn lối sáng.", "🛤️ Permainan persimpangan: pilih jalan yang terang."),
            ],
            "climb_qs": [
                {"q": q("1. 心裡閃過壞念頭，就等於已經犯罪了嗎？", "1. Does a bad thought flash mean you already sinned?", "1. Ý xấu loé lên là đã phạm tội sao?", "1. Apakah kilasan pikiran buruk berarti sudah berdosa?"), "ans": False},
                {"q": q("2. 可以求天父幫忙停一下、給出路嗎？", "2. May you ask Father to help you pause and give a way out?", "2. Có được xin Cha giúp dừng và cho lối thoát không?", "2. Bolehkah meminta Bapa menolong berhenti dan memberi jalan keluar?"), "ans": True},
                {"q": q("3. 故意走進容易做錯的地方，還一邊求保守，好嗎？", "3. Is it wise to walk into easy-to-fall places while asking protection?", "3. Cố ý vào chỗ dễ sai mà vẫn xin giữ, có khôn không?", "3. Apakah bijak sengaja masuk tempat mudah jatuh sambil mohon perlindungan?"), "ans": False},
                {"q": q("4. 跌倒了，還可以回轉求幫助嗎？", "4. If you fall, may you still return and ask for help?", "4. Ngã rồi còn được trở lại xin giúp không?", "4. Jika jatuh, bolehkah tetap kembali dan minta tolong?"), "ans": True},
            ],
            "match_pairs": [
                {"id": "a", "left": q("停三秒", "Pause 3 sec", "Dừng 3 giây", "Jeda 3 dtk"), "right": q("求出路", "Ask way out", "Xin lối thoát", "Mohon jalan keluar")},
                {"id": "b", "left": q("轉身", "Turn", "Quay đi", "Berbalik"), "right": q("不多看", "Don't linger looking", "Đừng nhìn lâu", "Jangan lama memandang")},
                {"id": "c", "left": q("守望", "Watchcare", "Canh giữ", "Saling jaga"), "right": q("找可信的人", "Find trusted person", "Tìm người đáng tin", "Cari orang dipercaya")},
                {"id": "d", "left": q("神信實", "God faithful", "Chúa thành tín", "Allah setia"), "right": q("開出路", "Opens a way", "Mở lối", "Membuka jalan")},
            ],
            "action": q("今天練習一次：停三秒，說「幫我停一下」。", "Practice once today: pause three seconds and say 'help me stop'.", "Hôm nay tập một lần: dừng ba giây nói 'giúp con dừng lại'.", "Hari ini latihan sekali: jeda tiga detik dan bilang 'tolong aku berhenti'."),
            "reassurance": q("💛 被引誘不表示你完蛋；天父會開出路，也歡迎你回轉。", "💛 Being tempted does not mean you are finished; Father opens a way and welcomes your return.", "💛 Bị cám dỗ không nghĩa là xong; Cha mở lối và chào đón bạn trở lại.", "💛 Dicobai tidak berarti kamu selesai; Bapa membuka jalan dan menyambut kembalimu."),
        },
        "advance": {
            "context": q("雅 1:13–15 釐清試探來源與私慾；林前 10:13 給出路應許；太 26:41 把警醒放在群體。趕鬼捆綁不在本課範圍。", "Jas 1:13–15 clarifies source and desire; 1 Cor 10:13 promises a way out; Matt 26:41 places watching in community. Exorcism/binding is out of this lesson's scope.", "Gia 1:13–15 làm rõ nguồn và dục vọng; 1 Cô 10:13 hứa lối thoát; Mat 26:41 đặt tỉnh thức trong cộng đồng. Đuổi quỷ/trói buộc ngoài phạm vi bài này.", "Yak 1:13–15 memperjelas sumber dan keinginan; 1 Kor 10:13 menjanjikan jalan keluar; Mat 26:41 menempatkan berjaga dalam komunitas. Pengusiran roh/pengikatan di luar cakupan pelajaran ini."),
            "ext_guard": q("外部詞條僅背景；成癮個案需專業協助。", "External links background only; addiction cases need professional help.", "Liên kết ngoài chỉ nền; nghiện cần hỗ trợ chuyên môn.", "Tautan luar hanya latar; kasus kecanduan butuh bantuan profesional."),
            "word_study": [
                {"term": q("πειρασμός／試探", "πειρασμός / temptation", "πειρασμός / cám dỗ", "πειρασμός / pencobaan"), "gloss": q("試驗／試探", "test / temptation", "thử / cám dỗ", "ujian / pencobaan"), "note": q("神試驗信心，卻不試探人作惡。", "God may test faith but does not tempt to evil.", "Chúa có thể thử đức tin nhưng không cám dỗ làm ác.", "Allah boleh menguji iman tetapi tidak mencobai kepada yang jahat."), "links": [{"href": "https://www.blueletterbible.org/lexicon/g3986/kjv/tr/0-1/", "title": q("BLB｜G3986", "BLB | G3986", "BLB | G3986", "BLB | G3986")}]},
            ],
            "tensions": [
                {"title": q("受試探 vs 犯罪", "Tempted vs sinning", "Bị cám dỗ vs phạm tội", "Diccoba vs berdosa"), "body": q("念頭可轉身；也不把念頭養大。", "A thought can turn; do not feed it.", "Ý nghĩ có thể quay; cũng đừng nuôi lớn.", "Pikiran bisa berbalik; jangan dipelihara.")},
                {"title": q("求保守 vs 走進危險", "Ask protection vs enter danger", "Xin giữ vs vào chỗ nguy", "Mohon perlindungan vs masuk bahaya"), "body": q("故意走進易跌倒環境是試探神。", "Walking into easy-to-fall settings on purpose tests God.", "Cố ý vào chỗ dễ ngã là thử Chúa.", "Sengaja masuk tempat mudah jatuh mencobai Allah.")},
            ],
            "reflect": [
                q("你最常在哪一類「看見」需要提早轉身？", "In which kind of 'seeing' do you most need an early turn?", "Bạn cần quay sớm nhất ở loại 'thấy' nào?", "Pada jenis 'melihat' mana kamu paling perlu berbalik lebih awal?"),
                q("你願意約哪一位同性別肢體彼此守望？", "Which same-gender peer will you ask for mutual watchcare?", "Bạn sẵn sàng hẹn anh chị cùng giới nào canh giữ nhau?", "Sebaya sejenis mana yang akan kamu minta untuk saling jaga?"),
            ],
        },
        "appendix": {
            "schedule": [
                q("① 第 7 步手勢 6 分", "1) Step 7 · 6 min", "1) Bước 7 · 6 phút", "1) Langkah 7 · 6 mnt"),
                q("② 試探卡＋出路 12 分", "2) Tempt cards + way out · 12 min", "2) Thẻ cám dỗ + lối thoát · 12 phút", "2) Kartu pencobaan + jalan keluar · 12 mnt"),
                q("③ 共讀 8–10 分", "3) Shared reading · 8–10 min", "3) Đọc chung · 8–10 phút", "3) Baca bersama · 8–10 mnt"),
                q("④ 主日守望對照 5 分", "4) Sunday watchcare map · 5 min", "4) Đối chiếu canh giữ · 5 phút", "4) Peta saling jaga · 5 mnt"),
                q("⑤ 出路小卡＋互禱約定 8 分", "5) Way-out card + prayer pair · 8 min", "5) Thẻ lối thoát + hẹn cầu · 8 phút", "5) Kartu jalan keluar + pasangan doa · 8 mnt"),
            ],
            "worship_notes": q("本課對應代禱守望。同性別可信任；趕鬼捆綁不討論。依所屬教會程序。", "Maps to intercession/watchcare. Same-gender trusted peers; no exorcism discussion. Follow your church.", "Ứng cầu thay/canh giữ. Cùng giới đáng tin; không bàn đuổi quỷ. Theo hội thánh.", "Sejajar syafaat/saling jaga. Sebaya sejenis dipercaya; tanpa diskusi pengusiran roh. Ikuti gereja."),
            "props": [q("岔路／提燈圖卡", "Fork/lantern cards", "Thẻ ngã ba/đèn", "Kartu persimpangan/lentera"), q("約瑟三招卡", "Joseph three-move cards", "Thẻ ba cách Giô-sép", "Kartu tiga langkah Yusuf")],
            "sticking_points": [
                {"q": q("卡點 A：把一切困難說成趕鬼。", "Point A: framing every hardship as needing exorcism.", "Điểm A: gọi mọi khó khăn là cần đuổi quỷ.", "Kendala A: menyebut setiap kesulitan butuh pengusiran roh."), "a": q("溫柔帶回本課：壓力／疲累／人際可用愛心與實際方法；趕鬼不在本課。", "Gently return to lesson: stress/fatigue/conflict may need love and practical help; exorcism out of scope.", "Nhẹ đưa về bài: áp lực/mệt/quan hệ cần yêu thương và cách thực tế; đuổi quỷ ngoài phạm vi.", "Kembalikan lembut ke pelajaran: tekanan/lelah/konflik butuh kasih dan cara praktis; pengusiran di luar cakupan.")},
                {"q": q("卡點 B：羞辱正在掙扎的人。", "Point B: shaming someone who struggles.", "Điểm B: làm nhục người đang chiến đấu.", "Kendala B: mempermalukan yang berjuang."), "a": q("立即制止；指出試探≠犯罪，需要陪伴與可能的專業協助。", "Stop it at once; name temptation≠sin; need companioning and possible professional help.", "Chặn ngay; nêu cám dỗ≠tội; cần đồng hành và có thể hỗ trợ chuyên môn.", "Hentikan segera; sebut pencobaan≠dosa; butuh dampingan dan mungkin bantuan profesional.")},
            ],
            "excuses": [
                {"q": q("1. 我一有念頭就完了。", "1. One thought means I'm finished.", "1. Một ý nghĩ là xong.", "1. Satu pikiran berarti aku selesai."), "a": q("受試探≠犯罪；停三秒求出路。", "Tempted ≠ sinning; pause three seconds for a way out.", "Cám dỗ ≠ phạm tội; dừng ba giây xin lối thoát.", "Diccoba ≠ berdosa; jeda tiga detik mohon jalan keluar.")},
                {"q": q("2. 守望太麻煩，我一個人撐就好。", "2. Watchcare is too much; I'll tough it alone.", "2. Canh giữ phiền; tôi tự cứng là được.", "2. Saling jaga terlalu ribet; aku tahan sendiri saja."), "a": q("耶穌對一群人說警醒禱告；找一位可信任的人。", "Jesus told a group to watch and pray; find one trusted person.", "Chúa Jêsus bảo một nhóm tỉnh thức cầu nguyện; tìm một người đáng tin.", "Yesus berkata kepada sekelompok orang untuk berjaga dan berdoa; temukan satu orang yang dipercaya.")},
            ],
            "do_not_use_redbox": q("🛡️ 刻意不採用：① 恐嚇羞辱貼標籤；② 一切困難＝屬靈攻擊／趕鬼課；③ 異性一對一深聊守望；④ 跌倒後禁止回轉。", "🛡️ Do Not Use: (1) fear/shame/labels; (2) every hardship = spiritual attack/exorcism class; (3) deep opposite-gender one-to-one watchcare; (4) forbidding return after a fall.", "🛡️ Không dùng: (1) dọa nhục gắn nhãn; (2) mọi khó khăn = tấn công thuộc linh/đuổi quỷ; (3) canh giữ sâu một-một khác giới; (4) cấm trở lại sau khi ngã.", "🛡️ Jangan: (1) takut/malu/label; (2) setiap kesulitan = serangan rohani/kelas pengusiran; (3) saling jaga mendalam lawan jenis satu-lawan-satu; (4) melarang kembali setelah jatuh."),
            **safety_appendix_common(),
            "child_lead": q("兒童：岔路故事→手勢→停三秒口令；不羞辱。", "Kids: fork story → gesture → three-second cue; no shame.", "Thiếu nhi: chuyện ngã ba → động tác → khẩu lệnh ba giây; không nhục.", "Anak: cerita persimpangan → gestur → isyarat tiga detik; tanpa malu."),
        },
    }
    write_pack(UNIT_ID, pack)


if __name__ == "__main__":
    main()
