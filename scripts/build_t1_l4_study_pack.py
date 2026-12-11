# -*- coding: utf-8 -*-
"""Build bespoke 4-language lesson pack for T4-T1-L4 (Believe and Receive Eternal Life).

Pulls 100% verbatim official Scriptures directly from js/b100_canon_verses.js
(CUV Traditional / KJV / VI 1934 / ID AYT), computes SHA-256 content_hash, and writes:
  - languages/interactive/t4/packs/T4-T1-L4_study_pack.json
  - languages/interactive/t4/packs/T4-T1-L4_study_pack.js  (offline file://, zero fetch)

Run: python scripts/build_t1_l4_study_pack.py
"""
from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CANON_JS = ROOT / "js" / "b100_canon_verses.js"
OUT_DIR = ROOT / "languages" / "interactive" / "t4" / "packs"
OUT_JSON = OUT_DIR / "T4-T1-L4_study_pack.json"
OUT_JS = OUT_DIR / "T4-T1-L4_study_pack.js"

HERO = "assets/t1/T4-T1-L4_hero_notext.webp"
UNIT_ID = "T4-T1-L4"


def load_canon_verses() -> dict:
    raw = CANON_JS.read_text(encoding="utf-8")
    m = re.search(r"var\s+VERSES\s*=\s*(\{.*?\});", raw, re.S)
    if not m:
        raise RuntimeError("Could not parse var VERSES from js/b100_canon_verses.js")
    return json.loads(m.group(1))


def q(zh: str, en: str, vi: str, ind: str) -> dict[str, str]:
    return {"zh-Hant": zh, "en": en, "vi": vi, "id": ind}


def main() -> None:
    verses = load_canon_verses()
    need_keys = ("43:1:12", "45:10:9", "66:3:20", "62:5:12-13")
    for k in need_keys + ("43:3:16",):
        if k not in verses:
            raise KeyError(f"Missing required canonical verse key {k} in js/b100_canon_verses.js")

    def ex(key: str, field: str, text: str) -> str:
        """Return a partial excerpt of an official verse; fail the build if it is not verbatim."""
        if text not in verses[key][field]:
            raise ValueError(f"Excerpt is not verbatim from {key}/{field}: {text!r}")
        return text

    # Jn 3:16 partial quotation (verbatim pieces only) for the advance context.
    jn316 = q(
        ex("43:3:16", "cuv", "叫一切信他的，不至滅亡，反得永生"),
        ex("43:3:16", "kjv", "whosoever believeth in him should not perish, but have everlasting life"),
        ex("43:3:16", "vi1934", "hễ ai tin Con ấy không bị hư mất mà được sự sống đời đời"),
        ex("43:3:16", "id_ayt", "setiap orang yang percaya kepada-Nya tidak binasa, melainkan memperoleh hidup yang kekal"),
    )

    v_primary = verses["43:1:12"]
    scripture_primary = {
        "key": "43:1:12",
        "ref": {
            "zh-Hant": v_primary["ref"]["zh"],
            "en": v_primary["ref"]["en"],
            "vi": v_primary["ref"]["vi"],
            "id": v_primary["ref"]["id"],
        },
        "text": {
            "zh-Hant": v_primary["cuv"],
            "en": v_primary["kjv"],
            "vi": v_primary["vi1934"],
            "id": v_primary["id_ayt"],
        },
        "source": {
            "zh-Hant": "CUV",
            "en": "KJV",
            "vi": "VI 1934",
            "id": "ID AYT",
        },
    }

    decision_prayer = q(
        "親愛的主耶穌：我知道我是個罪人，需要你的赦免；我相信你為我的罪而死，我要離開罪惡。現在請你進入我的心和我的生命中，我要接受你作我的救主。我要奉你為我的主，跟從你，並加入教會的團契生活。奉主耶穌的名禱告，阿們。",
        "Dear Lord Jesus, I know that I am a sinner and need Your forgiveness. I believe You died for my sin, and I want to turn away from sin. Now please come into my heart and my life; I receive You as my Savior. I want to follow You as my Lord and to join the fellowship of the church. In the name of the Lord Jesus I pray. Amen.",
        "Lạy Chúa Giê-xu thân yêu, con biết con là người có tội và cần sự tha thứ của Ngài. Con tin Ngài đã chết vì tội con, và con muốn lìa bỏ tội lỗi. Bây giờ xin Ngài vào lòng con và vào đời sống con; con tiếp nhận Ngài làm Cứu Chúa của con. Con xin dâng Ngài làm Chúa của con, theo Ngài và gia nhập sự thông công của hội thánh. Con cầu nguyện nhân danh Chúa Giê-xu. A-men.",
        "Tuhan Yesus yang terkasih, aku tahu bahwa aku seorang berdosa dan membutuhkan pengampunan-Mu. Aku percaya Engkau mati karena dosaku, dan aku mau berbalik dari dosa. Sekarang masuklah ke dalam hatiku dan hidupku; aku menerima Engkau sebagai Juruselamatku. Aku mau mengikut Engkau sebagai Tuhanku dan bergabung dalam persekutuan gereja. Dalam nama Tuhan Yesus aku berdoa. Amin.",
    )

    pack = {
        "unit_id": UNIT_ID,
        "pillar": "P1",
        "module": "T4_四寶",
        "title": q(
            "信而得永生",
            "Believe and Receive Eternal Life",
            "Tin Và Nhận Sự Sống Đời Đời",
            "Percaya Dan Menerima Hidup Yang Kekal",
        ),
        "updated": "2026-12-11",
        "assets": {
            "hero_webp": HERO,
            "hero_images": {
                "default": HERO,
                "child": "assets/t1/kids/T4-T1-L4_child_story.webp",
                "advance": HERO,
            },
            "gallery": [
                "../../cn/T4/image_t1/image_t1_05.png",
                "../../cn/T4/image_t1/image_t1_04.png",
                "../../images/t4/t1/legacy/image014.jpg",
            ],
        },
        "translation_policy": {
            "canonical_verse_locked": True,
            "status": {
                "zh-Hant": "mother_ssot",
                "en": "ai_draft_needs_review",
                "vi": "ai_draft_needs_review",
                "id": "ai_draft_needs_review",
            },
            "note": "經文一律取自正式譯本（和合本／KJV／VI 1934／ID AYT）；非經文之 EN／VI／ID 教學文字為 AI 暫譯｜待人審。",
        },
        "scripture_primary": scripture_primary,
        "memory_verse_keys": list(need_keys),
        "can_do": q(
            "能用「承認、相信、邀請」說明什麼是「信」，並知道永生從今天起就與神連結。",
            "Explain what it means to believe through Admit, Believe, and Invite, and know that eternal life begins today in connection with God.",
            "Giải thích 'tin' là gì qua ba bước Thừa nhận, Tin, Mời Chúa vào, và biết sự sống đời đời bắt đầu từ hôm nay trong mối liên hệ với Đức Chúa Trời.",
            "Menjelaskan arti percaya melalui Mengaku, Percaya, dan Mengundang, serta tahu bahwa hidup yang kekal dimulai hari ini dalam hubungan dengan Allah.",
        ),
        "hymn_refs": [
            q("《我知所信》", "I Know Whom I Have Believed", "Tôi Biết Đấng Tôi Tin", "Aku Tahu Siapa yang Kupercaya"),
            q("《照我本相》", "Just As I Am", "Xin Cứ Như Con Đang Có", "Sebagaimana Adanya Aku"),
            q("《信靠順服》", "Trust and Obey", "Tin Cậy Và Vâng Lời", "Percaya dan Taat"),
        ],
        "rag_safety": {
            "canon_verse_locked": True,
            "pastor_review_required": False,
            "audience_level": "all",
            "do_not_teach_boundary": q(
                "不恐嚇、不逼表態、不把決志當成績；沒準備好完全可以，信心不以情緒高低來量度；遇沉重創傷先接住、會後轉介。",
                "No fear tactics, no pressure to respond, no counting decisions; not being ready is fine, faith is not measured by mood; receive heavy trauma first and refer afterward.",
                "Không hù dọa, không ép đáp ứng, không đếm số quyết định; chưa sẵn sàng vẫn bình thường, đức tin không đo bằng cảm xúc; gặp tổn thương nặng thì lắng nghe trước và chuyển tuyến sau.",
                "Tanpa menakut-nakuti, tanpa menekan respons, tanpa menghitung keputusan; belum siap itu wajar, iman tidak diukur dengan perasaan; trauma berat diterima dulu lalu dirujuk setelah kelas.",
            ),
        },
        "slides": [
            {
                "slide_no": 1,
                "layout": "hero",
                "title": q("信而得永生", "Believe and Receive Eternal Life", "Tin Và Nhận Sự Sống Đời Đời", "Percaya Dan Menerima Hidup Yang Kekal"),
                "bullets": {
                    "zh-Hant": ["信，是把生命交託並跟隨", "永生，從今天起與神連結"],
                    "en": ["Faith is entrusting your life and following", "Eternal life begins today, joined to God"],
                    "vi": ["Tin là phó thác đời mình và theo Chúa", "Sự sống đời đời bắt đầu từ hôm nay"],
                    "id": ["Percaya berarti menyerahkan hidup dan mengikut", "Hidup kekal dimulai hari ini bersama Allah"],
                },
                "speaker_note": q(
                    "用「把背包交給同行者」的畫面開場；語氣輕鬆，不催逼任何人表態。",
                    "Open with the picture of handing your backpack to a companion; keep it relaxed and never press anyone to respond.",
                    "Mở đầu bằng hình ảnh trao ba lô cho người đồng hành; giọng nhẹ nhàng, không thúc ép ai đáp ứng.",
                    "Buka dengan gambaran menyerahkan ransel kepada teman seperjalanan; santai dan jangan menekan siapa pun untuk merespons.",
                ),
            },
            {
                "slide_no": 2,
                "layout": "content",
                "title": q("信不只是知道", "Believing Is More Than Knowing", "Tin Không Chỉ Là Biết", "Percaya Lebih Dari Sekadar Tahu"),
                "bullets": {
                    "zh-Hant": ["像乘客把自己交給駕駛", "真實的信會帶出行動"],
                    "en": ["Like a passenger trusting the driver", "Real faith leads to action"],
                    "vi": ["Như hành khách giao mình cho tài xế", "Đức tin thật sinh ra hành động"],
                    "id": ["Seperti penumpang mempercayai pengemudi", "Iman yang nyata melahirkan tindakan"],
                },
                "speaker_note": q(
                    "約 1:12 的「接待」與「信他名」放在一起：信是伸手領受，不是只有點頭。",
                    "Hold John 1:12 together: receiving and believing in His name means reaching out, not merely nodding.",
                    "Đặt Giăng 1:12 lại với nhau: nhận và tin danh Ngài là đưa tay ra, không chỉ gật đầu.",
                    "Satukan Yohanes 1:12: menerima dan percaya dalam nama-Nya berarti mengulurkan tangan, bukan sekadar mengangguk.",
                ),
            },
            {
                "slide_no": 3,
                "layout": "content",
                "title": q("決志的 ABC", "The ABC of Responding", "ABC Của Sự Đáp Ứng", "ABC Menanggapi Injil"),
                "bullets": {
                    "zh-Hant": ["A 承認：我需要神的赦免", "B 相信：耶穌為我死而復活", "C 邀請：請耶穌進入我的生命"],
                    "en": ["A Admit: I need God's forgiveness", "B Believe: Jesus died and rose for me", "C Invite: Jesus, come into my life"],
                    "vi": ["A Thừa nhận: con cần sự tha thứ", "B Tin: Chúa chết và sống lại vì con", "C Mời: xin Chúa vào đời con"],
                    "id": ["A Mengaku: aku butuh pengampunan", "B Percaya: Yesus mati dan bangkit bagiku", "C Mengundang: Yesus, masuklah hidupku"],
                },
                "speaker_note": q(
                    "ABC 是一張地圖，不是考試；約 1:12、羅 10:9、啟 3:20 分別對應領受、相信與邀請。",
                    "ABC is a map, not an exam; John 1:12, Romans 10:9, and Revelation 3:20 point to receiving, believing, and inviting.",
                    "ABC là tấm bản đồ, không phải bài thi; Giăng 1:12, Rô-ma 10:9, Khải 3:20 chỉ về nhận, tin và mời.",
                    "ABC adalah peta, bukan ujian; Yohanes 1:12, Roma 10:9, Wahyu 3:20 menunjuk pada menerima, percaya, dan mengundang.",
                ),
            },
            {
                "slide_no": 4,
                "layout": "content",
                "title": q("事實、信心、感覺", "Fact, Faith, Feeling", "Sự Kiện, Đức Tin, Cảm Xúc", "Fakta, Iman, Perasaan"),
                "bullets": {
                    "zh-Hant": ["神的話是火車頭", "信心是中間的車廂", "感覺是最後一節，會起伏"],
                    "en": ["God's word is the engine", "Faith is the middle car", "Feeling is the last car and may vary"],
                    "vi": ["Lời Chúa là đầu tàu", "Đức tin là toa giữa", "Cảm xúc là toa cuối, có lên xuống"],
                    "id": ["Firman Allah adalah lokomotif", "Iman adalah gerbong tengah", "Perasaan gerbong akhir, bisa naik turun"],
                },
                "speaker_note": q(
                    "沒有最後一節，火車照樣往前走；提醒學員：今天心情平淡不代表沒有信。",
                    "The train still moves without the last car; remind learners that a flat mood today does not mean no faith.",
                    "Không có toa cuối, đoàn tàu vẫn chạy; nhắc rằng hôm nay tâm trạng bình thường không có nghĩa là không tin.",
                    "Tanpa gerbong terakhir, kereta tetap berjalan; ingatkan bahwa suasana hati datar tidak berarti tidak percaya.",
                ),
            },
            {
                "slide_no": 5,
                "layout": "content",
                "title": q("確據與安靜回應", "Assurance and a Quiet Response", "Sự Chắc Chắn Và Đáp Ứng Yên Lặng", "Kepastian Dan Respons Yang Tenang"),
                "bullets": {
                    "zh-Hant": ["確據來自神的話，不靠心情", "今天還沒準備好，也沒關係"],
                    "en": ["Assurance rests on God's word, not mood", "Not being ready today is perfectly fine"],
                    "vi": ["Sự chắc chắn dựa trên Lời Chúa, không dựa tâm trạng", "Hôm nay chưa sẵn sàng cũng không sao"],
                    "id": ["Kepastian bersandar pada firman, bukan suasana hati", "Belum siap hari ini juga tidak apa-apa"],
                },
                "speaker_note": q(
                    "讀約壹 5:12–13，問「照這節經文，有了神兒子的人有什麼？」；不追問、不統計。",
                    "Read 1 John 5:12-13 and ask, 'According to this verse, what does the one who has the Son have?' No probing, no counting.",
                    "Đọc 1 Giăng 5:12-13 và hỏi: 'Theo câu này, người có Con Đức Chúa Trời thì có gì?' Không gặng hỏi, không thống kê.",
                    "Baca 1 Yohanes 5:12-13 dan tanya: 'Menurut ayat ini, apa yang dimiliki orang yang memiliki Anak?' Tanpa mengorek, tanpa menghitung.",
                ),
            },
        ],
        "flashcards": [
            {
                "id": "l4-fc-1",
                "verse_key": "43:1:12",
                "front": q("「信」是怎樣的一個動作？", "What kind of action is believing?", "Tin là hành động như thế nào?", "Percaya itu tindakan seperti apa?"),
                "back": q("接待耶穌、信靠祂的名；凡這樣領受的人，祂賜他們作神兒女的權柄。", "Receiving Jesus and trusting His name; to all who receive Him He gives the right to become God's children.", "Nhận Chúa Giê-xu và tin cậy danh Ngài; ai nhận Ngài thì được quyền làm con cái Đức Chúa Trời.", "Menerima Yesus dan memercayai nama-Nya; siapa menerima Dia diberi hak menjadi anak Allah."),
            },
            {
                "id": "l4-fc-2",
                "verse_key": "45:10:9",
                "front": q("信的內容包括哪兩件事？", "What two things does faith hold on to?", "Đức tin nắm giữ hai điều nào?", "Iman berpegang pada dua hal apa?"),
                "back": q("口裡認耶穌為主，心裡信神叫祂從死裡復活。", "Confessing Jesus as Lord and believing in the heart that God raised Him from the dead.", "Xưng Chúa Giê-xu là Chúa và tin trong lòng rằng Đức Chúa Trời đã khiến Ngài sống lại.", "Mengaku Yesus adalah Tuhan dan percaya dalam hati bahwa Allah membangkitkan Dia."),
            },
            {
                "id": "l4-fc-3",
                "verse_key": "66:3:20",
                "front": q("耶穌怎樣對待我們的心門？", "How does Jesus treat the door of our heart?", "Chúa Giê-xu đối xử thế nào với cánh cửa lòng ta?", "Bagaimana Yesus memperlakukan pintu hati kita?"),
                "back": q("祂站在門外叩門，等我們自己聽見、自己開門，不會硬闖。", "He stands and knocks, waiting for us to hear and open; He does not force the door.", "Ngài đứng gõ cửa, chờ ta nghe và tự mở; Ngài không xông vào.", "Ia berdiri dan mengetuk, menunggu kita mendengar dan membuka; Ia tidak memaksa."),
            },
            {
                "id": "l4-fc-4",
                "verse_key": "62:5:12-13",
                "front": q("我怎麼知道自己有永生？", "How can I know I have eternal life?", "Làm sao tôi biết mình có sự sống đời đời?", "Bagaimana aku tahu aku memiliki hidup yang kekal?"),
                "back": q("看神話語所寫的：有了神的兒子就有生命；確據建立在神的話，不是今天的心情。", "Look at what God wrote: whoever has the Son has life. Assurance rests on God's word, not today's mood.", "Nhìn điều Chúa đã viết: ai có Con thì có sự sống. Sự chắc chắn dựa trên Lời Chúa, không dựa tâm trạng.", "Lihat yang Allah tuliskan: siapa memiliki Anak memiliki hidup. Kepastian bersandar pada firman, bukan perasaan hari ini."),
            },
        ],
        "quiz": [
            {
                "id": "l4-q1",
                "verse_key": "43:1:12",
                "question": q("本課說的「信」最貼近哪一種？", "Which best describes the faith in this lesson?", "Điều nào mô tả đúng nhất đức tin trong bài?", "Manakah yang paling menggambarkan iman dalam pelajaran ini?"),
                "options": {
                    "zh-Hant": ["只在頭腦裡覺得有道理", "把生命交託給主並跟隨", "只在心情好的時候相信", "做夠多好事才算信"],
                    "en": ["Only agreeing in the mind", "Entrusting my life to the Lord and following", "Believing only when I feel good", "Doing enough good deeds"],
                    "vi": ["Chỉ đồng ý trong đầu", "Phó thác đời mình cho Chúa và theo Ngài", "Chỉ tin khi vui", "Làm đủ việc lành mới là tin"],
                    "id": ["Hanya setuju di pikiran", "Menyerahkan hidup kepada Tuhan dan mengikut", "Percaya hanya saat perasaan baik", "Berbuat cukup banyak kebaikan"],
                },
                "answer_index": 1,
                "explanation": q("信是接待耶穌、倚靠祂並跟隨祂，不只是知道。", "Faith receives Jesus, relies on Him, and follows Him; it is more than knowing.", "Đức tin là nhận Chúa, nương cậy và theo Ngài, không chỉ là biết.", "Iman menerima Yesus, bersandar dan mengikut Dia; lebih dari sekadar tahu."),
            },
            {
                "id": "l4-q2",
                "verse_key": "45:10:9",
                "question": q("羅馬書 10:9 把「信」和什麼放在一起？", "What does Romans 10:9 place together with believing?", "Rô-ma 10:9 đặt điều gì cùng với việc tin?", "Roma 10:9 menyandingkan apa dengan percaya?"),
                "options": {
                    "zh-Hant": ["口裡認耶穌為主", "背誦很多經文", "加入最多活動", "保持天天情緒高昂"],
                    "en": ["Confessing Jesus as Lord with the mouth", "Memorizing many verses", "Joining many activities", "Staying emotionally high every day"],
                    "vi": ["Miệng xưng Chúa Giê-xu là Chúa", "Thuộc nhiều câu Kinh Thánh", "Tham gia nhiều hoạt động", "Ngày nào cũng phấn chấn"],
                    "id": ["Mengaku Yesus adalah Tuhan dengan mulut", "Menghafal banyak ayat", "Mengikuti banyak kegiatan", "Selalu bersemangat setiap hari"],
                },
                "answer_index": 0,
                "explanation": q("心裡信、口裡認，是同一個信靠的兩面。", "Believing in the heart and confessing with the mouth are two sides of one trust.", "Tin trong lòng và xưng ra miệng là hai mặt của một sự tin cậy.", "Percaya dalam hati dan mengaku dengan mulut adalah dua sisi dari satu kepercayaan."),
            },
            {
                "id": "l4-q3",
                "verse_key": "66:3:20",
                "question": q("啟示錄 3:20 的耶穌是什麼樣子？", "What is Jesus like in Revelation 3:20?", "Chúa Giê-xu trong Khải huyền 3:20 như thế nào?", "Seperti apa Yesus dalam Wahyu 3:20?"),
                "options": {
                    "zh-Hant": ["強行破門而入", "站在門外叩門，等人開門", "要人先把自己改好", "只對特別的人說話"],
                    "en": ["Breaks the door down", "Stands and knocks, waiting for the door to open", "Demands we fix ourselves first", "Speaks only to special people"],
                    "vi": ["Phá cửa xông vào", "Đứng gõ cửa, chờ người mở", "Đòi ta tự sửa mình trước", "Chỉ nói với người đặc biệt"],
                    "id": ["Mendobrak pintu", "Berdiri dan mengetuk, menunggu dibukakan", "Menuntut kita memperbaiki diri dulu", "Hanya berbicara kepada orang istimewa"],
                },
                "answer_index": 1,
                "explanation": q("耶穌尊重我們，邀請而不強迫。", "Jesus respects us; He invites and does not force.", "Chúa Giê-xu tôn trọng ta; Ngài mời chứ không ép.", "Yesus menghormati kita; Ia mengundang dan tidak memaksa."),
            },
            {
                "id": "l4-q4",
                "verse_key": "62:5:12-13",
                "question": q("照約翰一書 5:12–13，確據建立在哪裡？", "According to 1 John 5:12-13, where does assurance rest?", "Theo 1 Giăng 5:12-13, sự chắc chắn dựa trên điều gì?", "Menurut 1 Yohanes 5:12-13, kepastian bersandar pada apa?"),
                "options": {
                    "zh-Hant": ["今天感覺有多強烈", "別人有沒有稱讚我", "神話語所寫的：有了神的兒子就有生命", "我做了多少事奉"],
                    "en": ["How strong I feel today", "Whether others praise me", "What God wrote: whoever has the Son has life", "How much service I have done"],
                    "vi": ["Hôm nay tôi cảm thấy mạnh đến đâu", "Người khác có khen tôi không", "Điều Chúa viết: ai có Con thì có sự sống", "Tôi đã phục vụ bao nhiêu"],
                    "id": ["Seberapa kuat perasaanku hari ini", "Apakah orang lain memuji aku", "Yang Allah tuliskan: siapa memiliki Anak memiliki hidup", "Seberapa banyak pelayananku"],
                },
                "answer_index": 2,
                "explanation": q("確據來自神的話；情緒會起伏，神的話不改變。", "Assurance comes from God's word; moods rise and fall, His word does not change.", "Sự chắc chắn đến từ Lời Chúa; cảm xúc lên xuống, Lời Chúa không đổi.", "Kepastian datang dari firman Allah; perasaan naik turun, firman-Nya tidak berubah."),
            },
        ],
        "proto_content": {
            "hero_lead": q(
                "「信」不是只在頭腦裡點頭，而是像把背包交給可靠的同行者，把整個人生交給耶穌並跟隨祂；「永生」也不是遙遠的以後，而是從今天起，與賜生命的神連在一起。",
                "Believing is not just nodding in the mind; it is like handing your backpack to a trustworthy companion and entrusting your whole life to Jesus. Eternal life is not far away; it begins today, joined to the God who gives life.",
                "Tin không chỉ là gật đầu trong trí; giống như trao ba lô cho người đồng hành đáng tin, ta phó thác cả đời mình cho Chúa Giê-xu và theo Ngài. Sự sống đời đời không ở xa; nó bắt đầu từ hôm nay, nối ta với Đức Chúa Trời là nguồn sự sống.",
                "Percaya bukan sekadar mengangguk di pikiran; seperti menyerahkan ransel kepada teman seperjalanan yang dapat dipercaya, kita menyerahkan seluruh hidup kepada Yesus dan mengikut Dia. Hidup yang kekal bukan nanti-nanti; ia dimulai hari ini, tersambung dengan Allah sumber hidup.",
            ),
            "worship_bridge": q(
                "⛪ 主日敬拜對應：回應邀請與洗禮——觀禮或回應時，可在心裡說「我信」，並為受洗者禱告；邀請與洗禮的方式、時機一律依所屬教會程序。",
                "⛪ Sunday Worship Bridge: Response and Baptism—when watching or responding, you may quietly say 'I believe' in your heart and pray for those being baptized; the manner and timing of invitation and baptism follow your church's order.",
                "⛪ Nhịp cầu thờ phượng: Đáp ứng và Báp-têm—khi dự lễ hoặc đáp ứng, bạn có thể thầm nói 'con tin' trong lòng và cầu nguyện cho người chịu báp-têm; cách thức và thời điểm mời gọi, báp-têm theo chương trình hội thánh.",
                "⛪ Jembatan ibadah: Respons dan Baptisan—saat menyaksikan atau merespons, kamu boleh berkata 'aku percaya' dalam hati dan mendoakan yang dibaptis; cara dan waktu undangan serta baptisan mengikuti tata ibadah gerejamu.",
            ),
            "take_home": q(
                "信，就是把生命交給值得信靠的主；永生，是從今天起與神連結的新生命。你不必靠感覺證明，只要願意靠近。",
                "To believe is to entrust your life to the Lord who can be trusted; eternal life is a new life joined to God from today. You do not need feelings as proof, only willingness to draw near.",
                "Tin là phó thác đời mình cho Chúa đáng tin cậy; sự sống đời đời là đời sống mới nối với Đức Chúa Trời từ hôm nay. Bạn không cần cảm xúc để chứng minh, chỉ cần sẵn lòng đến gần.",
                "Percaya berarti menyerahkan hidup kepada Tuhan yang layak dipercaya; hidup yang kekal adalah hidup baru yang tersambung dengan Allah mulai hari ini. Kamu tidak perlu bukti perasaan, cukup mau mendekat.",
            ),
            "one_action": q(
                "今天挑一個讓你不安或需要做決定的時刻，在心裡輕輕說：「主啊，我願意把這件事交託給你，求你帶領我信靠你、跟著你走。」",
                "Today, pick one moment that makes you uneasy or needs a decision, and quietly say: 'Lord, I want to entrust this to You; lead me to trust You and follow You.'",
                "Hôm nay, chọn một lúc bạn bất an hoặc cần quyết định, và thầm thưa: 'Lạy Chúa, con muốn phó thác việc này cho Ngài; xin dẫn con tin cậy và theo Ngài.'",
                "Hari ini, pilih satu saat yang membuatmu gelisah atau perlu keputusan, lalu katakan pelan: 'Tuhan, aku mau menyerahkan hal ini kepada-Mu; pimpin aku untuk percaya dan mengikut Engkau.'",
            ),
            "prayer_std": q(
                "主耶穌，謝謝你站在門外輕輕叩門，從不強迫我。求你幫助我分辨什麼是知道、什麼是真正的信靠；我願意把生命交給你，也求你讓我認識你所賜的永生。阿們。",
                "Lord Jesus, thank You for knocking gently at the door and never forcing me. Help me tell the difference between knowing about You and truly trusting You. I want to entrust my life to You; let me know the eternal life You give. Amen.",
                "Lạy Chúa Giê-xu, cảm ơn Ngài đứng gõ cửa nhẹ nhàng và không bao giờ ép con. Xin giúp con phân biệt biết về Ngài và thật sự tin cậy Ngài. Con muốn phó thác đời con cho Ngài; xin cho con biết sự sống đời đời Ngài ban. A-men.",
                "Tuhan Yesus, terima kasih Engkau mengetuk pintu dengan lembut dan tidak pernah memaksaku. Tolong aku membedakan antara tahu tentang Engkau dan sungguh percaya kepada-Mu. Aku mau menyerahkan hidupku; biarlah aku mengenal hidup kekal yang Kauberikan. Amin.",
            ),
            "prayer_short": q(
                "主耶穌，我願意信靠你、跟著你走。阿們。",
                "Lord Jesus, I want to trust You and follow You. Amen.",
                "Lạy Chúa Giê-xu, con muốn tin cậy và theo Ngài. A-men.",
                "Tuhan Yesus, aku mau percaya dan mengikut Engkau. Amin.",
            ),
            "faith_train_cars": [
                {
                    "id": "fact",
                    "tone": "fact",
                    "label": q("火車頭｜事實", "Engine | Fact", "Đầu tàu | Sự kiện", "Lokomotif | Fakta"),
                    "headline": q("神的話與基督復活是不變的事實", "God's Word and Christ's Resurrection Are Unchanging Facts", "Lời Chúa Và Sự Sống Lại Của Đấng Christ Là Sự Kiện Không Đổi", "Firman Allah Dan Kebangkitan Kristus Adalah Fakta Yang Tetap"),
                    "desc": q(
                        "火車頭是神話語裡的事實：耶穌為我們死，又從死裡復活。這些不會因我們今天的心情而改變。",
                        "The engine is the fact in God's word: Jesus died for us and rose from the dead. This does not change with today's mood.",
                        "Đầu tàu là sự kiện trong Lời Chúa: Chúa Giê-xu đã chết vì ta và sống lại. Điều này không đổi theo tâm trạng hôm nay.",
                        "Lokomotifnya adalah fakta dalam firman Allah: Yesus mati bagi kita dan bangkit dari kematian. Ini tidak berubah mengikuti suasana hati hari ini.",
                    ),
                    "verse_key": "45:10:9",
                },
                {
                    "id": "faith",
                    "tone": "faith",
                    "label": q("中間車廂｜信心", "Middle Car | Faith", "Toa giữa | Đức tin", "Gerbong Tengah | Iman"),
                    "headline": q("信心是把事實當作真的，並把自己交上去", "Faith Takes the Fact as True and Entrusts Oneself", "Đức Tin Nhận Sự Kiện Là Thật Và Phó Thác Chính Mình", "Iman Menerima Fakta Itu Benar Dan Menyerahkan Diri"),
                    "desc": q(
                        "信心緊緊連著火車頭：接待耶穌、倚靠祂的名，生命就和祂連在一起。信心是決定與信靠，不是情緒。",
                        "Faith is coupled to the engine: receive Jesus, rely on His name, and your life is joined to Him. Faith is trust and decision, not emotion.",
                        "Đức tin nối liền với đầu tàu: nhận Chúa Giê-xu, nương cậy danh Ngài thì đời ta nối với Ngài. Đức tin là tin cậy và quyết định, không phải cảm xúc.",
                        "Iman terhubung erat dengan lokomotif: menerima Yesus, bersandar pada nama-Nya, maka hidup kita tersambung dengan-Nya. Iman adalah percaya dan memutuskan, bukan emosi.",
                    ),
                    "verse_key": "43:1:12",
                },
                {
                    "id": "feeling",
                    "tone": "feeling",
                    "label": q("最後一節｜感覺", "Last Car | Feeling", "Toa cuối | Cảm xúc", "Gerbong Akhir | Perasaan"),
                    "headline": q("感覺會跟上來，但沒有它火車照樣前進", "Feelings May Follow, but the Train Moves Without Them", "Cảm Xúc Có Thể Theo Sau, Nhưng Tàu Vẫn Chạy Nếu Thiếu", "Perasaan Bisa Menyusul, Tetapi Kereta Tetap Berjalan Tanpanya"),
                    "desc": q(
                        "平安、喜樂常會隨後而來，也可能某天很平淡。要知道自己有永生，是看神所寫的，不是看今天的心情。",
                        "Peace and joy often follow, and some days feel flat. To know you have eternal life, look at what God wrote, not at today's mood.",
                        "Bình an, vui mừng thường theo sau, và có ngày thấy bình thường. Để biết mình có sự sống đời đời, hãy nhìn điều Chúa đã viết, không phải tâm trạng hôm nay.",
                        "Damai dan sukacita sering menyusul, dan ada hari yang terasa datar. Untuk tahu kita memiliki hidup yang kekal, lihat yang Allah tuliskan, bukan suasana hati hari ini.",
                    ),
                    "verse_key": "62:5:12-13",
                },
            ],
            "abc_steps": [
                {
                    "id": "A",
                    "tone": "admit",
                    "label": q("A｜承認", "A | Admit", "A | Thừa nhận", "A | Mengaku"),
                    "title": q("我需要神的赦免", "I Need God's Forgiveness", "Con Cần Sự Tha Thứ Của Chúa", "Aku Butuh Pengampunan Allah"),
                    "body": q(
                        "誠實地承認：我不是十全十美，我的人生需要神的赦免。承認不是羞辱，而是願意把真實的自己帶到神面前。",
                        "Honestly admit: I am not perfect, and my life needs God's forgiveness. Admitting is not shame; it is bringing the real me before God.",
                        "Thành thật thừa nhận: tôi không hoàn hảo, đời tôi cần sự tha thứ của Chúa. Thừa nhận không phải là xấu hổ, mà là mang con người thật của mình đến trước Chúa.",
                        "Mengaku dengan jujur: aku tidak sempurna, hidupku butuh pengampunan Allah. Mengaku bukan memalukan, melainkan membawa diri yang sebenarnya kepada Allah.",
                    ),
                    "verse_key": "62:5:12-13",
                },
                {
                    "id": "B",
                    "tone": "believe",
                    "label": q("B｜相信", "B | Believe", "B | Tin", "B | Percaya"),
                    "title": q("耶穌為我死，又復活", "Jesus Died for Me and Rose Again", "Chúa Giê-xu Chết Vì Con Và Sống Lại", "Yesus Mati Bagiku Dan Bangkit"),
                    "body": q(
                        "相信耶穌是神的兒子，為我的罪死在十字架上，第三天復活。相信不只是知道這些，而是把自己交託給祂。",
                        "Believe that Jesus is the Son of God who died on the cross for my sin and rose on the third day. Believing is not only knowing this but entrusting myself to Him.",
                        "Tin Chúa Giê-xu là Con Đức Chúa Trời, đã chết trên thập tự vì tội tôi và sống lại ngày thứ ba. Tin không chỉ là biết điều ấy mà là phó thác chính mình cho Ngài.",
                        "Percaya bahwa Yesus adalah Anak Allah yang mati di salib karena dosaku dan bangkit pada hari ketiga. Percaya bukan sekadar tahu, melainkan menyerahkan diri kepada-Nya.",
                    ),
                    "verse_key": "45:10:9",
                },
                {
                    "id": "C",
                    "tone": "invite",
                    "label": q("C｜邀請", "C | Invite", "C | Mời Chúa vào", "C | Mengundang"),
                    "title": q("請耶穌進入我的生命", "Jesus, Come into My Life", "Xin Chúa Giê-xu Vào Đời Con", "Yesus, Masuklah Ke Dalam Hidupku"),
                    "body": q(
                        "邀請耶穌進入我的生命，作我的救主，也作帶領我一生的主。祂在門外叩門，等我們自己開門。",
                        "Invite Jesus into my life as my Savior and as the Lord who leads my whole life. He knocks at the door and waits for us to open it.",
                        "Mời Chúa Giê-xu vào đời tôi làm Cứu Chúa và làm Chúa dẫn dắt cả đời tôi. Ngài gõ cửa và chờ ta tự mở.",
                        "Mengundang Yesus masuk ke dalam hidupku sebagai Juruselamat dan Tuhan yang memimpin seluruh hidupku. Ia mengetuk pintu dan menunggu kita membukanya.",
                    ),
                    "verse_key": "66:3:20",
                },
            ],
            "decision_prayer": decision_prayer,
            "decision_hint": q(
                "這段禱告不是咒語，也不必一字不差；重要的是心裡真的願意。若今天還沒準備好，完全沒關係，可以先帶回家想一想，等願意的時候再禱告。",
                "This prayer is not a magic formula and need not be word-perfect; what matters is a willing heart. If you are not ready today, that is completely fine. Take it home, think it over, and pray when you are willing.",
                "Lời cầu nguyện này không phải câu thần chú và không cần đúng từng chữ; điều quan trọng là lòng thật sự sẵn lòng. Nếu hôm nay chưa sẵn sàng, hoàn toàn không sao; hãy mang về suy nghĩ và cầu nguyện khi bạn sẵn lòng.",
                "Doa ini bukan mantra dan tidak harus persis kata demi kata; yang penting hati yang sungguh mau. Jika hari ini belum siap, tidak apa-apa. Bawa pulang, pikirkan, dan berdoalah saat kamu mau.",
            ),
            "response_storage_key": "b100_l4_response",
            "response_options": [
                {
                    "id": "ready",
                    "label": q("我今天願意跟著禱告", "I am willing to pray along today", "Hôm nay tôi sẵn lòng cầu nguyện theo", "Hari ini aku mau berdoa bersama"),
                    "reply": q("謝謝你的誠實。願你知道神樂意接待你；建議找牧者或組長聊聊下一步。", "Thank you for your honesty. God gladly receives you; consider talking with a pastor or group leader about next steps.", "Cảm ơn sự thành thật của bạn. Đức Chúa Trời vui lòng đón nhận bạn; hãy trò chuyện với mục sư hoặc trưởng nhóm về bước tiếp theo.", "Terima kasih atas kejujuranmu. Allah dengan senang hati menerimamu; pertimbangkan berbincang dengan gembala atau pemimpin kelompok tentang langkah berikutnya."),
                },
                {
                    "id": "thinking",
                    "label": q("我想再想一想", "I want to think it over", "Tôi muốn suy nghĩ thêm", "Aku ingin memikirkannya dulu"),
                    "reply": q("沒關係，慢慢來。耶穌不催逼你；等你願意時，隨時可以回來禱告。", "That is fine; take your time. Jesus does not rush you; come back to pray whenever you are willing.", "Không sao, cứ từ từ. Chúa Giê-xu không thúc ép bạn; khi nào sẵn lòng, bạn có thể quay lại cầu nguyện.", "Tidak apa-apa, pelan-pelan saja. Yesus tidak mendesakmu; kembalilah berdoa kapan pun kamu mau."),
                },
                {
                    "id": "questions",
                    "label": q("我有問題想問", "I have questions to ask", "Tôi có câu hỏi muốn hỏi", "Aku punya pertanyaan"),
                    "reply": q("很好，發問是認真的表現。可以把問題帶給組長或牧者，一起慢慢找答案。", "Good; asking questions is a sign of taking this seriously. Bring them to your leader or pastor and find answers together.", "Tốt, đặt câu hỏi là dấu hiệu nghiêm túc. Hãy mang câu hỏi đến trưởng nhóm hoặc mục sư để cùng tìm câu trả lời.", "Bagus, bertanya menunjukkan kesungguhan. Bawa pertanyaanmu kepada pemimpin atau gembala dan temukan jawabannya bersama."),
                },
            ],
            "highlight_cards": [
                {
                    "title": q("ABC：承認・相信・邀請", "ABC: Admit, Believe, Invite", "ABC: Thừa Nhận, Tin, Mời Chúa Vào", "ABC: Mengaku, Percaya, Mengundang"),
                    "body": q("A 承認自己需要赦免；B 相信耶穌為我死而復活；C 邀請耶穌進入生命，作救主也作主。這是一張地圖，不是考試。", "A admit I need forgiveness; B believe Jesus died and rose for me; C invite Jesus into my life as Savior and Lord. This is a map, not an exam.", "A thừa nhận cần được tha thứ; B tin Chúa Giê-xu chết và sống lại vì tôi; C mời Ngài vào đời tôi làm Cứu Chúa và Chúa. Đây là tấm bản đồ, không phải bài thi.", "A mengaku butuh pengampunan; B percaya Yesus mati dan bangkit bagiku; C mengundang Yesus ke dalam hidupku sebagai Juruselamat dan Tuhan. Ini peta, bukan ujian."),
                },
                {
                    "title": q("事實・信心・感覺", "Fact, Faith, Feeling", "Sự Kiện, Đức Tin, Cảm Xúc", "Fakta, Iman, Perasaan"),
                    "body": q("像一列火車：事實是火車頭，信心是中間車廂，感覺是最後一節。沒有最後一節，火車照樣往前走。", "Like a train: fact is the engine, faith the middle car, feeling the last car. The train keeps moving without the last car.", "Như một đoàn tàu: sự kiện là đầu tàu, đức tin là toa giữa, cảm xúc là toa cuối. Không có toa cuối, tàu vẫn chạy.", "Seperti kereta: fakta adalah lokomotif, iman gerbong tengah, perasaan gerbong terakhir. Tanpa gerbong terakhir, kereta tetap berjalan."),
                },
                {
                    "title": q("得救的確據", "Assurance of Salvation", "Sự Chắc Chắn Về Cứu Rỗi", "Kepastian Keselamatan"),
                    "body": q("得救不憑感覺，因為感覺會隨環境與情緒改變；不一定有典型經歷，每個人信主的經過不同；也不靠行為，全是神的恩典。", "Salvation does not rest on feelings, which change with circumstances and mood; it needs no typical experience, for each story differs; and it is not by works, but entirely God's grace.", "Cứu rỗi không dựa vào cảm xúc vì cảm xúc đổi theo hoàn cảnh; không cần trải nghiệm điển hình vì mỗi người một khác; cũng không bởi việc làm mà hoàn toàn bởi ân điển Chúa.", "Keselamatan tidak bertumpu pada perasaan yang berubah mengikuti keadaan; tidak perlu pengalaman tertentu karena kisah tiap orang berbeda; juga bukan karena perbuatan, melainkan sepenuhnya anugerah Allah."),
                },
            ],
            "gestures": [
                {
                    "step": 1,
                    "title": q("1. 手放胸前", "1. Hand on Heart", "1. Tay Đặt Trước Ngực", "1. Tangan di Dada"),
                    "cue": q("右手輕輕放在胸前", "Rest your right hand gently on your chest", "Đặt nhẹ tay phải trước ngực", "Letakkan tangan kanan dengan lembut di dada"),
                    "desc": q("對應 A 承認：誠實面對自己的需要，不用羞愧。", "Matches A Admit: face your need honestly, without shame.", "Ứng với A Thừa nhận: thành thật đối diện nhu cầu, không xấu hổ.", "Sesuai A Mengaku: hadapi kebutuhanmu dengan jujur, tanpa rasa malu."),
                },
                {
                    "step": 2,
                    "title": q("2. 雙手向上領受", "2. Open Palms to Receive", "2. Hai Tay Ngửa Ra Đón Nhận", "2. Telapak Terbuka Menerima"),
                    "cue": q("雙手掌心向上，輕輕張開", "Turn both palms up and open them gently", "Ngửa hai bàn tay lên và mở nhẹ", "Hadapkan kedua telapak ke atas dan buka perlahan"),
                    "desc": q("約 1:12：接待祂的，就得著作神兒女的權柄。", "John 1:12: to those who receive Him, the right to be God's children.", "Giăng 1:12: ai nhận Ngài thì được quyền làm con Đức Chúa Trời.", "Yohanes 1:12: siapa menerima Dia diberi hak menjadi anak Allah."),
                },
                {
                    "step": 3,
                    "title": q("3. 握住方向盤", "3. Hold the Steering Wheel", "3. Nắm Vô Lăng", "3. Memegang Kemudi"),
                    "cue": q("雙手在身前，像交出方向盤", "Hands in front, as if handing over the wheel", "Hai tay phía trước như trao vô lăng", "Kedua tangan di depan seperti menyerahkan kemudi"),
                    "desc": q("對應 B 相信：像乘客把自己交給可靠的駕駛。", "Matches B Believe: like a passenger trusting a reliable driver.", "Ứng với B Tin: như hành khách giao mình cho tài xế đáng tin.", "Sesuai B Percaya: seperti penumpang mempercayai pengemudi yang andal."),
                },
                {
                    "step": 4,
                    "title": q("4. 輕輕敲門再開門", "4. Gently Knock, Then Open the Door", "4. Gõ Cửa Nhẹ Rồi Mở Cửa", "4. Ketuk Pelan Lalu Buka Pintu"),
                    "cue": q("一手輕敲，另一手慢慢推開", "One hand knocks softly, the other slowly opens", "Một tay gõ nhẹ, tay kia từ từ mở ra", "Satu tangan mengetuk pelan, tangan lain membuka perlahan"),
                    "desc": q("啟 3:20：耶穌叩門，由我們自己決定是否開門。", "Revelation 3:20: Jesus knocks, and we decide whether to open.", "Khải huyền 3:20: Chúa Giê-xu gõ cửa, ta tự quyết định mở hay không.", "Wahyu 3:20: Yesus mengetuk, kita sendiri yang memutuskan membuka."),
                },
                {
                    "step": 5,
                    "title": q("5. 向前走兩步", "5. Two Steps Forward", "5. Bước Hai Bước Về Phía Trước", "5. Dua Langkah ke Depan"),
                    "cue": q("安全空間裡向前走兩步；不方便就原地點頭", "Take two steps forward in a safe space; nod in place if moving is hard", "Bước hai bước ở nơi an toàn; nếu khó đi thì gật đầu tại chỗ", "Lakukan dua langkah di ruang aman; jika sulit, mengangguk di tempat"),
                    "desc": q("對應 C 邀請後的跟隨：願意一步一步跟著祂走，不勉強、不比較。", "Following after C Invite: willing to walk with Him step by step, without pressure or comparison.", "Theo sau C Mời Chúa vào: sẵn lòng đi với Ngài từng bước, không ép buộc, không so sánh.", "Mengikut setelah C Mengundang: mau berjalan bersama-Nya selangkah demi selangkah, tanpa tekanan atau perbandingan."),
                },
            ],
            "child": {
                "parent_tip": q(
                    "👨‍👩‍👧 先講船長的故事，再做動作；不用問孩子「你信了沒有」，也不要在孩子面前記錄誰舉手。孩子想旁觀就讓他旁觀。",
                    "👨‍👩‍👧 Tell the captain story first, then do the actions; do not ask a child 'Have you believed?' and never track who raises a hand. Let a child watch if he or she prefers.",
                    "👨‍👩‍👧 Kể chuyện thuyền trưởng trước rồi mới làm động tác; không hỏi trẻ 'con tin chưa?' và không ghi lại ai giơ tay. Trẻ muốn quan sát thì cứ để trẻ xem.",
                    "👨‍👩‍👧 Ceritakan kisah nakhoda dulu, lalu lakukan gerakan; jangan bertanya 'sudah percaya belum?' dan jangan mencatat siapa yang mengangkat tangan. Biarkan anak mengamati jika ia mau.",
                ),
                "goals": {
                    "story": q("🎯 知道「信」是把自己交給可靠的船長。", "🎯 Know that believing means trusting yourself to a reliable captain.", "🎯 Biết 'tin' là giao mình cho thuyền trưởng đáng tin.", "🎯 Tahu bahwa percaya berarti menyerahkan diri kepada nakhoda yang dapat dipercaya."),
                    "climb": q("🎯 分辨「知道」和「信靠」不一樣。", "🎯 Tell the difference between knowing and trusting.", "🎯 Phân biệt 'biết' và 'tin cậy'.", "🎯 Membedakan 'tahu' dan 'percaya'."),
                    "match": q("🎯 配對信、永生、叩門與信實。", "🎯 Match faith, eternal life, the knock, and faithfulness.", "🎯 Ghép đức tin, sự sống đời đời, tiếng gõ cửa và sự thành tín.", "🎯 Cocokkan iman, hidup kekal, ketukan pintu, dan kesetiaan."),
                },
                "story_frames": [
                    q("1. 小船在大海裡遇到風浪，小朋友緊緊抓著船邊，心裡有點緊張。", "1. A little boat met big waves at sea, and a child held the side tightly, feeling nervous.", "1. Chiếc thuyền nhỏ gặp sóng gió giữa biển, em bé nắm chặt mạn thuyền, lòng hơi lo.", "1. Perahu kecil dihantam ombak di laut, dan anak itu memegang sisi perahu erat-erat, merasa cemas."),
                    q("2. 一位經驗豐富、又很愛護大家的船長走過來，握住小朋友的手說：「我來掌舵。」", "2. A kind and experienced captain came, took the child's hand, and said, 'I will steer.'", "2. Một thuyền trưởng giàu kinh nghiệm và yêu thương đến, nắm tay em bé nói: 'Để ta cầm lái.'", "2. Seorang nakhoda berpengalaman dan penuh kasih datang, menggenggam tangan anak itu dan berkata: 'Aku yang memegang kemudi.'"),
                    q("3. 小朋友不再硬撐，把小船交給船長，跟著祂穩穩穿過浪花。", "3. The child stopped holding on alone, trusted the boat to the captain, and sailed steadily through the waves.", "3. Em bé thôi gắng gượng một mình, giao thuyền cho thuyền trưởng và đi vững qua sóng.", "3. Anak itu berhenti bertahan sendiri, menyerahkan perahu kepada nakhoda, lalu melewati ombak dengan mantap."),
                    q("4. 他們來到平靜明亮的海灣。原來「信」就是把自己交給值得信靠的船長，「永生」是從今天起和天父連在一起。", "4. They reached a calm, bright bay. Believing means trusting the reliable captain, and eternal life means being joined to our Father from today.", "4. Họ đến vịnh bình yên sáng rỡ. Tin là giao mình cho thuyền trưởng đáng tin, còn sự sống đời đời là nối với Cha từ hôm nay.", "4. Mereka tiba di teluk yang tenang dan terang. Percaya berarti menyerahkan diri kepada nakhoda yang dapat dipercaya; hidup kekal berarti tersambung dengan Bapa mulai hari ini."),
                ],
                "activities": [
                    q("🚪 敲門小遊戲（啟示錄 3:20）：一位小朋友輕輕敲門問「我可以進來嗎？」另一位自己決定要不要開門；說明耶穌很有禮貌，會等我們自己開門。", "🚪 Knock-Knock Game (Revelation 3:20): One child knocks gently and asks, 'May I come in?' Another decides whether to open; explain that Jesus is polite and waits for us to open.", "🚪 Trò gõ cửa (Khải huyền 3:20): Một bạn gõ nhẹ hỏi 'Mình vào được không?', bạn kia tự quyết định mở hay không; giải thích Chúa Giê-xu rất lịch sự và chờ ta tự mở.", "🚪 Permainan Ketuk Pintu (Wahyu 3:20): Satu anak mengetuk pelan dan bertanya 'Boleh masuk?', anak lain memutuskan membuka atau tidak; jelaskan Yesus sopan dan menunggu kita membuka."),
                    q("⭐ 信任跟隨星星：組長手持一顆紙星慢慢走兩步，小朋友選擇跟著走；想旁觀的小朋友可以坐著看，不勉強、不比較。", "⭐ Trust-and-Follow Star: The leader walks two slow steps holding a paper star; children choose to follow. Those who prefer to watch may sit, with no pressure or comparison.", "⭐ Ngôi sao tin cậy theo sau: Trưởng nhóm cầm ngôi sao giấy đi chậm hai bước, các em chọn đi theo; em nào muốn quan sát thì ngồi xem, không ép, không so sánh.", "⭐ Bintang Percaya dan Ikut: Pemimpin membawa bintang kertas berjalan dua langkah pelan, anak-anak memilih ikut; yang ingin mengamati boleh duduk, tanpa tekanan atau perbandingan."),
                    q("🤲 接上 L1 手勢（第 8–9 步）：右手（我們）伸出去，左手（天父）穩穩握住，兩手一起慢慢往上升；肩膀不舒服就只用手指比一比。", "🤲 Link to L1 gestures (steps 8-9): the right hand (us) reaches out, the left hand (Father) holds it firmly, and both rise slowly; use fingers only if shoulders hurt.", "🤲 Nối với động tác L1 (bước 8–9): tay phải (chúng ta) đưa ra, tay trái (Cha) nắm vững, hai tay cùng từ từ đưa lên; nếu đau vai thì chỉ dùng ngón tay.", "🤲 Sambung gerakan L1 (langkah 8–9): tangan kanan (kita) terulur, tangan kiri (Bapa) menggenggam erat, keduanya naik perlahan; jika bahu sakit gunakan jari saja."),
                    q("🗣️ 一句話小口訣：「信靠耶穌不孤單，新生命從今天開始！」", "🗣️ Little Chant: 'Trusting Jesus, I am not alone; new life begins today!'", "🗣️ Câu đọc vui: 'Tin cậy Chúa Giê-xu, con không cô đơn; sự sống mới bắt đầu từ hôm nay!'", "🗣️ Yel kecil: 'Percaya Yesus, aku tidak sendirian; hidup baru dimulai hari ini!'"),
                ],
                "climb_qs": [
                    {"q": q("1. 只說「我聽懂了」就是信靠耶穌嗎？", "1. Is saying 'I understand' the same as trusting Jesus?", "1. Chỉ nói 'con hiểu rồi' có phải là tin cậy Chúa Giê-xu không?", "1. Apakah hanya berkata 'aku mengerti' sama dengan percaya kepada Yesus?"), "ans": False},
                    {"q": q("2. 信靠像把自己交給可靠的船長嗎？", "2. Is trusting like handing yourself to a reliable captain?", "2. Tin cậy có giống giao mình cho thuyền trưởng đáng tin không?", "2. Apakah percaya seperti menyerahkan diri kepada nakhoda yang dapat dipercaya?"), "ans": True},
                    {"q": q("3. 耶穌會用力把門撞開嗎？", "3. Does Jesus break the door down?", "3. Chúa Giê-xu có phá cửa xông vào không?", "3. Apakah Yesus mendobrak pintu?"), "ans": False},
                    {"q": q("4. 有時候心情平平的，耶穌還是愛我嗎？", "4. When my mood is flat, does Jesus still love me?", "4. Khi tâm trạng bình thường, Chúa Giê-xu vẫn yêu con chứ?", "4. Saat perasaanku biasa saja, apakah Yesus tetap mengasihiku?"), "ans": True},
                    {"q": q("5. 要考一百分、做得很完美才能信靠耶穌嗎？", "5. Must I score perfectly and be flawless to trust Jesus?", "5. Phải đạt trăm điểm và hoàn hảo mới tin cậy Chúa Giê-xu được sao?", "5. Haruskah aku sempurna dan bernilai seratus untuk percaya kepada Yesus?"), "ans": False},
                ],
                "match_pairs": [
                    {"id": "a", "left": q("⛵ 信", "⛵ Faith", "⛵ Đức tin", "⛵ Iman"), "right": q("把自己交給可靠的船長", "Trusting a reliable captain", "Giao mình cho thuyền trưởng đáng tin", "Menyerahkan diri kepada nakhoda terpercaya")},
                    {"id": "b", "left": q("🌟 永生", "🌟 Eternal life", "🌟 Sự sống đời đời", "🌟 Hidup kekal"), "right": q("從今天起和天父連在一起", "Joined to our Father from today", "Nối với Cha từ hôm nay", "Tersambung dengan Bapa mulai hari ini")},
                    {"id": "c", "left": q("🚪 叩門", "🚪 The knock", "🚪 Tiếng gõ cửa", "🚪 Ketukan pintu"), "right": q("耶穌邀請，不強迫", "Jesus invites, never forces", "Chúa Giê-xu mời, không ép", "Yesus mengundang, tidak memaksa")},
                    {"id": "d", "left": q("💛 心情", "💛 Mood", "💛 Tâm trạng", "💛 Suasana hati"), "right": q("會起伏，愛不會改變", "Goes up and down; love does not change", "Lên xuống, tình yêu không đổi", "Naik turun; kasih tidak berubah")},
                ],
                "action": q("今天遇到有點擔心的小事，先停一停，在心裡說：「耶穌，我願意信靠你，請你幫我、陪我走這一步。」", "When something small worries you today, pause and say in your heart: 'Jesus, I want to trust You; please help me and walk this step with me.'", "Hôm nay gặp việc nhỏ làm con lo, hãy dừng lại và thầm nói: 'Chúa Giê-xu, con muốn tin cậy Ngài; xin giúp con và đi cùng con bước này.'", "Hari ini saat ada hal kecil yang mencemaskan, berhenti sejenak dan katakan dalam hati: 'Yesus, aku mau percaya kepada-Mu; tolong aku dan temani langkah ini.'"),
                "reassurance": q("💛 不用怕自己不夠好。信靠耶穌不是比賽誰考一百分，而是願意把心交給愛我們的天父。心情有時開心、有時平淡，都很正常，耶穌的愛不會改變。", "💛 You do not need to be good enough. Trusting Jesus is not a contest for a perfect score; it is willingly giving your heart to the Father who loves us. Moods may be happy or plain, and that is normal; Jesus' love never changes.", "💛 Con không cần sợ mình chưa đủ tốt. Tin cậy Chúa Giê-xu không phải cuộc thi lấy trăm điểm, mà là sẵn lòng giao tấm lòng cho Cha yêu thương ta. Tâm trạng lúc vui lúc bình thường đều bình thường; tình yêu Chúa Giê-xu không đổi.", "💛 Kamu tidak perlu takut kurang baik. Percaya kepada Yesus bukan lomba nilai seratus, melainkan mau menyerahkan hati kepada Bapa yang mengasihi kita. Perasaan kadang senang kadang biasa, itu wajar; kasih Yesus tidak pernah berubah."),
            },
            "advance": {
                "context": q(
                    f"約翰福音 3:16 說「{jn316['zh-Hant']}」，把救恩的回應指向「信」。在約翰福音裡，「信」（pisteuō）常以動詞出現，是把整個人生託付、倚靠並跟隨基督；「永生」（zōē aiōnios）不只是時間的延長，更是神自己的生命進入信徒裡面，使人認識獨一真神與祂所差來的耶穌基督。永生既是當下已經開始的生命，也指向將來完全的盼望。",
                    f"John 3:16 says '{jn316['en']}', directing the response of salvation to believing. In John, believing (pisteuō) often appears as a verb: entrusting, relying on, and following Christ with the whole life. Eternal life (zōē aiōnios) is not only length of time but God's own life entering the believer, so that we know the only true God and Jesus Christ whom He sent. It has already begun and also points to full hope ahead.",
                    f"Giăng 3:16 nói '{jn316['vi']}', hướng sự đáp ứng của cứu rỗi về việc tin. Trong Giăng, 'tin' (pisteuō) thường là động từ: phó thác, nương cậy và theo Đấng Christ bằng cả đời. 'Sự sống đời đời' (zōē aiōnios) không chỉ là thời gian kéo dài mà là chính sự sống của Đức Chúa Trời vào trong tín hữu, để biết Đức Chúa Trời chân thật duy nhất và Chúa Giê-xu Christ Đấng Ngài sai đến. Sự sống ấy đã bắt đầu và cũng hướng về hy vọng trọn vẹn phía trước.",
                    f"Yohanes 3:16 berkata '{jn316['id']}', mengarahkan respons keselamatan pada percaya. Dalam Yohanes, percaya (pisteuō) sering berbentuk kata kerja: menyerahkan, bersandar, dan mengikut Kristus dengan seluruh hidup. Hidup kekal (zōē aiōnios) bukan hanya waktu yang panjang tetapi hidup Allah sendiri masuk ke dalam orang percaya, sehingga mengenal satu-satunya Allah yang benar dan Yesus Kristus yang diutus-Nya. Hidup itu sudah dimulai dan juga menunjuk pada pengharapan penuh ke depan.",
                ),
                "ext_guard": q(
                    "外部詞條只供背景查考，需連線；受洗、受聖靈與決志方式的差異依所屬教會立場，不能取代經文與牧者審核。",
                    "External links are background only and require internet; differences on baptism, the Holy Spirit, and ways of responding follow your church and do not replace Scripture or pastoral review.",
                    "Liên kết ngoài chỉ để tham khảo và cần mạng; khác biệt về báp-têm, Đức Thánh Linh và cách đáp ứng theo hội thánh, không thay thế Kinh Thánh hay mục sư thẩm định.",
                    "Tautan luar hanya latar belakang dan memerlukan internet; perbedaan tentang baptisan, Roh Kudus, dan cara merespons mengikuti gereja dan tidak menggantikan Alkitab atau tinjauan pendeta.",
                ),
                "word_study": [
                    {
                        "term": q("πιστεύω（pisteuō）／信", "πιστεύω (pisteuō) / to believe", "πιστεύω (pisteuō) / tin", "πιστεύω (pisteuō) / percaya"),
                        "gloss": q("信靠、託付、倚靠", "To trust, entrust, rely on", "Tin cậy, phó thác, nương cậy", "Mempercayai, menyerahkan, bersandar"),
                        "note": q("約翰福音多用動詞形，強調「信」是持續的信靠與跟隨行動，而不只是頭腦的同意或一時的情緒。", "John favors the verb form, stressing faith as ongoing trust and following, not only mental assent or a passing emotion.", "Giăng ưa dùng động từ, nhấn mạnh đức tin là sự tin cậy và theo Chúa liên tục, không chỉ là đồng ý trong đầu hay cảm xúc thoáng qua.", "Yohanes banyak memakai bentuk kata kerja, menekankan iman sebagai kepercayaan dan pengikutan yang berkelanjutan, bukan hanya persetujuan pikiran atau emosi sesaat."),
                        "links": [
                            {"href": "https://en.wikipedia.org/wiki/Pistis", "title": q("Wikipedia｜Pistis", "Wikipedia | Pistis", "Wikipedia | Pistis", "Wikipedia | Pistis")},
                            {"href": "https://www.blueletterbible.org/lexicon/g4100/kjv/tr/0-1/", "title": q("BLB｜G4100", "BLB | G4100", "BLB | G4100", "BLB | G4100")},
                        ],
                    },
                    {
                        "term": q("ζωὴ αἰώνιος（zōē aiōnios）／永生", "ζωὴ αἰώνιος (zōē aiōnios) / eternal life", "ζωὴ αἰώνιος (zōē aiōnios) / sự sống đời đời", "ζωὴ αἰώνιος (zōē aiōnios) / hidup yang kekal"),
                        "gloss": q("屬神的生命，品質與時間兼備", "God's own life, in both quality and duration", "Sự sống thuộc về Đức Chúa Trời, cả chất lượng lẫn thời gian", "Hidup dari Allah, dalam mutu dan lamanya"),
                        "note": q("永生不只是「活得很久」，更是認識神與耶穌基督的生命；從信的那一刻就已開始，並盼望將來完全成全。", "Eternal life is more than living long; it is the life of knowing God and Jesus Christ, begun at the moment of faith and awaiting full completion.", "Sự sống đời đời không chỉ là sống lâu mà là đời sống biết Đức Chúa Trời và Chúa Giê-xu Christ, bắt đầu từ lúc tin và chờ ngày trọn vẹn.", "Hidup kekal bukan hanya hidup lama, melainkan hidup mengenal Allah dan Yesus Kristus, dimulai saat percaya dan menantikan kegenapan penuh."),
                        "links": [
                            {"href": "https://en.wikipedia.org/wiki/Eternal_life_(Christianity)", "title": q("Wikipedia｜Eternal life", "Wikipedia | Eternal life", "Wikipedia | Eternal life", "Wikipedia | Eternal life")},
                            {"href": "https://www.blueletterbible.org/lexicon/g2222/kjv/tr/0-1/", "title": q("BLB｜G2222", "BLB | G2222", "BLB | G2222", "BLB | G2222")},
                        ],
                    },
                ],
                "tensions": [
                    {
                        "title": q("信心領受恩典 ↔ 生命跟隨", "Faith Receives Grace <-> Life of Following", "Đức Tin Nhận Ân Điển <-> Đời Sống Theo Chúa", "Iman Menerima Anugerah <-> Hidup Mengikut"),
                        "body": q("得救是本乎恩、藉著信，不是功德換來的；但真實的信心不會停在原地，會自然帶出跟隨與順服。把信變成「做夠才算」會落入焦慮，把信簡化成口號又會失去生命。", "Salvation is by grace through faith, not earned; yet real faith does not stand still and naturally brings following and obedience. Turning faith into 'doing enough' breeds anxiety, while reducing it to a slogan loses life.", "Cứu rỗi bởi ân điển qua đức tin, không do công đức; nhưng đức tin thật không đứng yên mà sinh ra sự theo Chúa và vâng phục. Biến đức tin thành 'làm đủ mới được' gây lo âu, còn giản lược thành khẩu hiệu thì mất sự sống.", "Keselamatan oleh anugerah melalui iman, bukan jasa; namun iman yang nyata tidak diam, melainkan melahirkan pengikutan dan ketaatan. Menjadikan iman 'berbuat cukup' menimbulkan cemas, menyederhanakannya jadi slogan menghilangkan hidup."),
                    },
                    {
                        "title": q("已得永生 ↔ 尚待完全", "Already Received <-> Not Yet Complete", "Đã Nhận <-> Chưa Trọn Vẹn", "Sudah Diterima <-> Belum Genap"),
                        "body": q("因基督的代贖，信的人今天已經從滅亡的結局進入永生；同時仍在世上經歷軟弱與盼望的拉扯，等候將來在神國裡完全得著。", "Because of Christ's atonement, believers have already passed from the destiny of destruction into eternal life; yet we still live with weakness and hope, awaiting full possession in God's kingdom.", "Nhờ sự chuộc tội của Đấng Christ, người tin đã vượt từ kết cục hư mất sang sự sống đời đời; nhưng vẫn còn yếu đuối và hy vọng, chờ ngày trọn vẹn trong nước Đức Chúa Trời.", "Karena penebusan Kristus, orang percaya sudah berpindah dari kebinasaan menuju hidup kekal; namun masih bergumul dengan kelemahan dan pengharapan, menantikan penggenapan penuh dalam kerajaan Allah."),
                    },
                ],
                "source_notes": [
                    {
                        "title": q("信不只是知道", "Believing Is More Than Knowing", "Tin Không Chỉ Là Biết", "Percaya Lebih Dari Sekadar Tahu"),
                        "body": q("雅各書 2:19 提醒：單有知識不等於得救的信。信是把神的應許接受為事實，並像乘客把生命交在駕駛手裡一樣付諸行動。（原教材將出處誤植為 2:9，此處已更正。）", "James 2:19 reminds us that knowledge alone is not saving faith. Faith accepts God's promise as fact and acts on it, like a passenger placing his life in the driver's hands. (The source misprinted the reference as 2:9; corrected here.)", "Gia-cơ 2:19 nhắc rằng chỉ có hiểu biết chưa phải đức tin cứu rỗi. Đức tin nhận lời hứa của Chúa là sự thật và hành động theo, như hành khách đặt mạng sống vào tay tài xế. (Giáo trình gốc in nhầm là 2:9; đã sửa.)", "Yakobus 2:19 mengingatkan bahwa pengetahuan saja bukan iman yang menyelamatkan. Iman menerima janji Allah sebagai fakta dan bertindak, seperti penumpang menyerahkan hidup kepada pengemudi. (Bahan asli keliru menulis 2:9; sudah dikoreksi.)"),
                    },
                    {
                        "title": q("確據建立在神的作為", "Assurance Rests on What God Has Done", "Sự Chắc Chắn Dựa Trên Việc Chúa Làm", "Kepastian Bertumpu pada Karya Allah"),
                        "body": q("神的話（約壹 5:11–13）、基督的保守（約 10:28–29）與基督的代求（來 7:25）是確據的根基，不是人今天的感受。", "God's word (1 John 5:11-13), Christ's keeping (John 10:28-29), and Christ's intercession (Hebrews 7:25) are the ground of assurance, not today's feelings.", "Lời Chúa (1 Giăng 5:11–13), sự gìn giữ của Đấng Christ (Giăng 10:28–29) và sự cầu thay của Ngài (Hê-bơ-rơ 7:25) là nền của sự chắc chắn, không phải cảm xúc hôm nay.", "Firman Allah (1 Yohanes 5:11–13), pemeliharaan Kristus (Yohanes 10:28–29), dan syafaat Kristus (Ibrani 7:25) adalah dasar kepastian, bukan perasaan hari ini."),
                    },
                    {
                        "title": q("決志與悔改", "Responding and Repentance", "Đáp Ứng Và Ăn Năn", "Menanggapi Dan Bertobat"),
                        "body": q("ABC 包含願意離開罪惡、讓耶穌掌管生活。決志不是先把自己改好才能來，也不是沒有方向轉變的口頭表態。", "ABC includes a willingness to turn from sin and let Jesus lead. Responding does not mean fixing yourself first, nor is it a verbal statement with no change of direction.", "ABC gồm sự sẵn lòng lìa bỏ tội và để Chúa Giê-xu dẫn dắt. Đáp ứng không phải tự sửa mình trước rồi mới đến, cũng không phải lời nói suông không đổi hướng.", "ABC mencakup kemauan berbalik dari dosa dan membiarkan Yesus memimpin. Merespons bukan memperbaiki diri dulu baru datang, juga bukan sekadar ucapan tanpa perubahan arah."),
                    },
                    {
                        "title": q("宗派差異的提醒", "A Note on Denominational Differences", "Lưu Ý Về Khác Biệt Hệ Phái", "Catatan tentang Perbedaan Denominasi"),
                        "body": q("原教材另談受洗與受聖靈（徒 2:38）；各教會對受洗與聖靈工作的教導不同。T1 只建立「因信靠恩得救」的共同基礎，其餘依所屬教會立場進一步學習。", "The source also discusses baptism and receiving the Spirit (Acts 2:38); churches teach these differently. This unit builds only the shared base of salvation by grace through faith; learn more according to your church's position.", "Giáo trình gốc còn bàn về báp-têm và nhận Đức Thánh Linh (Công vụ 2:38); các hội thánh dạy khác nhau. Phần này chỉ xây nền chung 'được cứu bởi ân điển qua đức tin'; học thêm theo lập trường hội thánh.", "Bahan asli juga membahas baptisan dan menerima Roh (Kisah 2:38); gereja mengajarkannya secara berbeda. Unit ini hanya membangun dasar bersama keselamatan oleh anugerah melalui iman; pelajari lebih lanjut sesuai pandangan gerejamu."),
                    },
                ],
                "god_views": [
                    {"w": q("信就是點頭覺得有道理", "Believing means nodding that it makes sense", "Tin là gật đầu thấy có lý", "Percaya berarti mengangguk karena masuk akal"), "t": q("信是把生命交託並跟隨，會帶出行動", "Faith entrusts the whole life and follows, leading to action", "Đức tin là phó thác cả đời và theo Chúa, sinh ra hành động", "Iman menyerahkan seluruh hidup dan mengikut, melahirkan tindakan")},
                    {"w": q("永生是死後才開始的事", "Eternal life starts only after death", "Sự sống đời đời chỉ bắt đầu sau khi chết", "Hidup kekal baru dimulai setelah mati"), "t": q("永生從信的今天就開始，並指向將來完全", "Eternal life begins today and points to full completion ahead", "Sự sống đời đời bắt đầu từ hôm nay và hướng về sự trọn vẹn", "Hidup kekal dimulai hari ini dan menunjuk pada kegenapan penuh")},
                    {"w": q("感覺不到就是沒信", "If I feel nothing, I do not believe", "Không cảm thấy gì là không tin", "Jika tidak merasakan apa-apa berarti tidak percaya"), "t": q("確據建立在神的話，感覺會起伏", "Assurance rests on God's word; feelings fluctuate", "Sự chắc chắn dựa trên Lời Chúa; cảm xúc lên xuống", "Kepastian bertumpu pada firman; perasaan naik turun")},
                    {"w": q("要先把自己改好才能來", "I must fix myself before coming", "Phải tự sửa mình trước rồi mới đến", "Aku harus memperbaiki diri dulu sebelum datang"), "t": q("得救全是神的恩典，不靠行為", "Salvation is entirely God's grace, not works", "Cứu rỗi hoàn toàn là ân điển Chúa, không bởi việc làm", "Keselamatan sepenuhnya anugerah Allah, bukan perbuatan")},
                ],
                "reflection_qs": [
                    q("為什麼約翰福音常把「信」寫成動詞？這對你理解「信靠」與「跟隨」有什麼幫助？", "Why does John often write 'believe' as a verb, and how does this help you understand trusting and following?", "Vì sao Giăng thường viết 'tin' là động từ, và điều đó giúp bạn hiểu 'tin cậy' và 'theo Chúa' thế nào?", "Mengapa Yohanes sering menulis 'percaya' sebagai kata kerja, dan bagaimana itu membantumu memahami percaya dan mengikut?"),
                    q("「已經得著永生」與「仍在等待完全」這兩句話，如何在順境與逆境中幫助你保持清醒與盼望？", "How do 'already received eternal life' and 'still awaiting completion' help you stay clear-minded and hopeful in good times and hard times?", "'Đã nhận sự sống đời đời' và 'còn chờ trọn vẹn' giúp bạn tỉnh táo và hy vọng thế nào trong lúc thuận và nghịch?", "Bagaimana 'sudah menerima hidup kekal' dan 'masih menanti kegenapan' menolongmu tetap jernih dan berharap di masa baik maupun sulit?"),
                    q("當初信者問「我怎麼知道自己真的信了」，你會引導他看什麼，而不是看什麼？", "When a new believer asks 'How do I know I truly believe?', what would you guide them to look at, and what not to look at?", "Khi tân tín hữu hỏi 'làm sao tôi biết mình thật sự tin', bạn hướng họ nhìn vào điều gì và không nhìn vào điều gì?", "Saat orang percaya baru bertanya 'bagaimana aku tahu aku sungguh percaya', kepada apa kamu mengarahkannya melihat, dan apa yang tidak?"),
                ],
            },
            "appendix": {
                "child_facilitation": q(
                    "🧒 先說船長的故事，再玩敲門與跟隨星星；不問「你信了沒」、不記錄誰舉手，孩子想旁觀隨時可以。",
                    "🧒 Tell the captain story first, then play the knock game and follow-the-star; never ask 'Have you believed?' or record who raises a hand, and let children watch whenever they wish.",
                    "🧒 Kể chuyện thuyền trưởng trước, rồi chơi gõ cửa và theo ngôi sao; không hỏi 'con tin chưa?', không ghi ai giơ tay, trẻ muốn xem lúc nào cũng được.",
                    "🧒 Ceritakan kisah nakhoda dulu, lalu main ketuk pintu dan ikut bintang; jangan bertanya 'sudah percaya?' atau mencatat siapa mengangkat tangan, anak boleh mengamati kapan saja.",
                ),
                "schedule": [
                    q("00–05' 暖身：看「信入」圖或做交託動作，說明信不是靠自己硬撐。", "00-05' Warm-up: look at the picture of entrusting or do a simple trust action; faith is not holding on by yourself.", "00-05' Khởi động: xem hình phó thác hoặc làm động tác tin cậy; đức tin không phải tự gắng gượng.", "00-05' Pemanasan: lihat gambar menyerahkan diri atau lakukan gerakan percaya; iman bukan bertahan sendiri."),
                    q("05–15' 共讀課文：信是交託與跟隨、永生是從今天起的新生命；請大家圈出最有感的一句。", "05-15' Read together: faith is entrusting and following, eternal life is new life from today; circle the sentence that speaks most.", "05-15' Cùng đọc: tin là phó thác và theo Chúa, sự sống đời đời là đời sống mới từ hôm nay; khoanh câu chạm lòng nhất.", "05-15' Baca bersama: iman adalah menyerahkan dan mengikut, hidup kekal adalah hidup baru mulai hari ini; lingkari kalimat yang paling menyentuh."),
                    q("15–25' 低壓分享：邀請分享對「信」或「永生」最直覺的想法或疑問；不急著表態的人完全被尊重。", "15-25' Low-pressure sharing: invite first impressions or questions about faith or eternal life; anyone not ready to respond is fully respected.", "15-25' Chia sẻ nhẹ nhàng: mời nói cảm nhận hoặc thắc mắc về đức tin, sự sống đời đời; ai chưa muốn đáp ứng được hoàn toàn tôn trọng.", "15-25' Berbagi santai: undang kesan atau pertanyaan tentang iman dan hidup kekal; yang belum siap merespons sepenuhnya dihormati."),
                    q("25–35' 生活行動與簡短禱告：帶出一件想交託的小事，記下後續關懷重點。", "25-35' Life action and short prayer: name one small thing to entrust, and note follow-up care points.", "25-35' Hành động đời sống và lời cầu nguyện ngắn: nêu một việc nhỏ muốn phó thác, ghi lại điểm chăm sóc tiếp theo.", "25-35' Tindakan hidup dan doa singkat: sebutkan satu hal kecil untuk diserahkan, catat poin pendampingan lanjutan."),
                ],
                "worship_guide": q(
                    "⛪ 主日敬拜對照：本課對應「回應邀請」與「洗禮」。若教會近期有洗禮，鼓勵學員去觀禮，留意受洗者回答的問題並對照 ABC。決志的方式（舉手、走到台前、會後陪談）及洗禮的方式、年齡與時機，一律依所屬教會立場與程序；課堂只作介紹，不代替教會安排洗禮。詩歌只列歌名，不貼歌詞。",
                    "⛪ Sunday Worship Map: this lesson matches the Response and Baptism moments. If your church has a baptism soon, encourage learners to attend and notice the questions the candidate answers, comparing them with ABC. Ways of responding (raising a hand, coming forward, talking after the service) and the mode, age, and timing of baptism follow your church's position and order; class only introduces and does not arrange baptism. List hymn titles only, no lyrics.",
                    "⛪ Đối chiếu thờ phượng Chúa Nhật: bài này ứng với phần Đáp ứng và Báp-têm. Nếu hội thánh sắp có báp-têm, khuyến khích học viên đến dự, chú ý các câu hỏi người chịu báp-têm trả lời và đối chiếu với ABC. Cách đáp ứng (giơ tay, bước lên, trò chuyện sau lễ) và cách thức, độ tuổi, thời điểm báp-têm theo lập trường và chương trình hội thánh; lớp chỉ giới thiệu, không thay hội thánh sắp xếp báp-têm. Chỉ ghi tên thánh ca, không dán lời.",
                    "⛪ Peta ibadah Minggu: pelajaran ini sesuai dengan bagian Respons dan Baptisan. Jika gereja akan mengadakan baptisan, dorong peserta hadir dan perhatikan pertanyaan yang dijawab calon baptis, lalu bandingkan dengan ABC. Cara merespons (angkat tangan, maju, berbincang setelah ibadah) serta cara, usia, dan waktu baptisan mengikuti pandangan dan tata ibadah gereja; kelas hanya memperkenalkan, tidak mengatur baptisan. Cantumkan judul lagu saja, tanpa lirik.",
                ),
                "props": q(
                    "道具：一張「信入」圖或手繪船圖、一顆紙星、一扇可輕敲的門（或桌面）、紙筆；不需要任何登記表格或統計表。",
                    "Props: a picture of entrusting or a hand-drawn boat, a paper star, a door (or table) to knock on, paper and pen; no sign-up forms or tally sheets needed.",
                    "Đạo cụ: hình phó thác hoặc tranh thuyền vẽ tay, một ngôi sao giấy, một cánh cửa (hoặc mặt bàn) để gõ, giấy bút; không cần mẫu đăng ký hay bảng thống kê.",
                    "Alat: gambar menyerahkan diri atau gambar perahu, bintang kertas, pintu (atau meja) untuk diketuk, kertas dan pena; tidak perlu formulir pendaftaran atau tabel hitungan.",
                ),
                "tools": [
                    q(
                        "🔵🔵 兩個圓圈三問（陪談用）：問一「哪一個圓圈代表你現在的生命？」（左邊自己作主，右邊基督作主）；問二「你願意哪一個圓圈代表你的生命？」；問三（讀完決志禱告後）「這個禱告合乎你的心願嗎？」若對方說「還不確定」或「不願意」，回答：「謝謝你誠實。我相信有一天你會想接受基督；讓我告訴你，到那時可以怎樣禱告。」然後溫和收住，不追問、不加壓。",
                        "🔵🔵 Two Circles, Three Questions (for one-to-one talks): Q1 'Which circle represents your life now?' (left: self on the throne, right: Christ on the throne). Q2 'Which circle would you like to represent your life?' Q3 (after reading the commitment prayer) 'Does this prayer express your desire?' If the answer is 'not sure' or 'no,' say: 'Thank you for being honest. I trust that someday you may want to receive Christ; let me tell you how you could pray then.' Then close gently, no probing, no pressure.",
                        "🔵🔵 Hai vòng tròn, ba câu hỏi (khi trò chuyện riêng): Hỏi 1 'Vòng nào đại diện đời bạn bây giờ?' (trái: tự làm chủ, phải: Đấng Christ làm chủ). Hỏi 2 'Bạn muốn vòng nào đại diện đời mình?' Hỏi 3 (sau khi đọc lời cầu nguyện) 'Lời cầu nguyện này có đúng với mong muốn của bạn không?' Nếu họ nói 'chưa chắc' hay 'không', hãy nói: 'Cảm ơn bạn thành thật. Tôi tin một ngày nào đó bạn sẽ muốn tiếp nhận Đấng Christ; để tôi nói bạn có thể cầu nguyện thế nào lúc đó.' Rồi kết thúc nhẹ nhàng, không gặng hỏi, không gây áp lực.",
                        "🔵🔵 Dua Lingkaran, Tiga Pertanyaan (untuk percakapan pribadi): Tanya 1 'Lingkaran mana yang mewakili hidupmu sekarang?' (kiri: diri sendiri di takhta, kanan: Kristus di takhta). Tanya 2 'Lingkaran mana yang kamu inginkan mewakili hidupmu?' Tanya 3 (setelah membaca doa komitmen) 'Apakah doa ini sesuai keinginanmu?' Jika menjawab 'belum yakin' atau 'tidak', katakan: 'Terima kasih sudah jujur. Aku percaya suatu hari kamu mungkin ingin menerima Kristus; biar kuberi tahu bagaimana kamu bisa berdoa saat itu.' Lalu akhiri dengan lembut, tanpa mengorek, tanpa menekan.",
                    ),
                    q(
                        "🙏 跟讀禱告怎麼帶：你講一句、對方跟一句；句子短、速度慢、中間停頓；語氣認真誠懇；對方不想跟讀時，就改由你為他祝福禱告。",
                        "🙏 Leading a follow-along prayer: you say one line, they repeat one line; keep lines short, pace slow, with pauses and a sincere tone. If they prefer not to repeat, bless them with your own prayer instead.",
                        "🙏 Dẫn cầu nguyện theo: bạn nói một câu, người kia nói theo một câu; câu ngắn, chậm, có quãng nghỉ, giọng chân thành. Nếu họ không muốn nói theo, hãy cầu nguyện chúc phước cho họ.",
                        "🙏 Memimpin doa ikut: kamu ucapkan satu kalimat, mereka mengulang satu kalimat; kalimat pendek, pelan, ada jeda, nada tulus. Jika mereka tidak ingin mengulang, doakan dan berkati mereka.",
                    ),
                    q(
                        "📖 禱告後幫他看確據：一起讀約翰一書 5:12–13，問「照這節經文，有了神兒子的人有什麼？」而不是問「你現在有沒有感覺？」",
                        "📖 Help them see assurance afterward: read 1 John 5:12-13 together and ask, 'According to this verse, what does the one who has the Son have?' rather than 'Do you feel anything now?'",
                        "📖 Giúp thấy sự chắc chắn sau đó: cùng đọc 1 Giăng 5:12–13 và hỏi 'Theo câu này, người có Con Đức Chúa Trời thì có gì?' thay vì 'Bây giờ bạn có cảm thấy gì không?'",
                        "📖 Bantu melihat kepastian sesudahnya: baca bersama 1 Yohanes 5:12–13 dan tanya 'Menurut ayat ini, apa yang dimiliki orang yang memiliki Anak?' bukan 'Apakah kamu merasakan sesuatu sekarang?'",
                    ),
                    q(
                        "🔒 記錄與私隱：回應日期與跟進同工只記在教會的跟進流程或本機紀錄，不貼到群組、不公開個資；教會若使用其他陪談版本，依所屬教會的程序。",
                        "🔒 Records and privacy: keep response dates and follow-up workers only in the church's follow-up process or local notes; never post them in group chats or expose personal data. If your church uses another counseling guide, follow your church's order.",
                        "🔒 Ghi chép và riêng tư: chỉ ghi ngày đáp ứng và người theo dõi trong quy trình theo dõi của hội thánh hoặc ghi chú cục bộ; không đăng lên nhóm, không công khai thông tin cá nhân. Nếu hội thánh dùng tài liệu khác, theo chương trình hội thánh.",
                        "🔒 Catatan dan privasi: catat tanggal respons dan pendamping hanya dalam proses tindak lanjut gereja atau catatan lokal; jangan unggah di grup atau membuka data pribadi. Jika gereja memakai panduan lain, ikuti tata gereja.",
                    ),
                ],
                "sticking_points": [
                    {
                        "q": q("卡點 A：「我好像沒有什麼特別的感覺或情緒，這樣算『真的信』嗎？」", "Sticking Point A: 'I do not feel anything special. Does that count as real faith?'", "Điểm nghẽn A: 'Tôi không có cảm xúc đặc biệt, vậy có phải là tin thật không?'", "Kendala A: 'Aku tidak merasakan apa-apa yang istimewa. Apakah itu iman yang sungguh?'"),
                        "a": q("信心不是靠每天的情緒高低來算分。情緒會起伏，但耶穌是穩定的；只要你願意把心交給祂、想跟著祂走，這份信就很真實了。", "Faith is not scored by daily emotional highs. Feelings rise and fall, but Jesus is steady; if you are willing to give Him your heart and follow, your faith is real.", "Đức tin không tính điểm theo cảm xúc mỗi ngày. Cảm xúc lên xuống nhưng Chúa Giê-xu vững vàng; nếu bạn sẵn lòng giao lòng và theo Ngài, đức tin ấy là thật.", "Iman tidak dinilai dari tinggi rendahnya emosi harian. Perasaan naik turun, tetapi Yesus tetap; jika kamu mau menyerahkan hati dan mengikut-Nya, imanmu nyata."),
                    },
                    {
                        "q": q("卡點 B：「『永生』聽起來好遙遠，我現在每天還是有很多煩惱。」", "Sticking Point B: 'Eternal life sounds so far away; I still have many worries every day.'", "Điểm nghẽn B: 'Sự sống đời đời nghe xa quá, mỗi ngày tôi vẫn nhiều lo lắng.'", "Kendala B: 'Hidup kekal terdengar jauh; setiap hari aku masih banyak kekhawatiran.'"),
                        "a": q("永生不只是以後的事，也代表今天不再一個人面對煩惱，有神陪我們一起走、一起學習。", "Eternal life is not only for later; it also means we no longer face worries alone today, for God walks and learns with us.", "Sự sống đời đời không chỉ là chuyện sau này; nó còn nghĩa là hôm nay ta không còn một mình đối diện lo lắng, vì có Chúa cùng đi cùng học.", "Hidup kekal bukan hanya nanti; itu juga berarti hari ini kita tidak lagi menghadapi kekhawatiran sendirian, karena Allah berjalan dan belajar bersama kita."),
                    },
                    {
                        "q": q("卡點 C：「我信了，可是家人反對，怎麼辦？」", "Sticking Point C: 'I believe, but my family objects. What should I do?'", "Điểm nghẽn C: 'Tôi tin rồi nhưng gia đình phản đối, phải làm sao?'", "Kendala C: 'Aku percaya, tetapi keluargaku menentang. Bagaimana?'"),
                        "a": q("謝謝你說出來，這真的不容易。信耶穌不是要你和家人對立；先用更多的愛與尊重活出來。什麼時候、怎樣受洗，可以和牧者一起慢慢商量。", "Thank you for sharing; this is not easy. Trusting Jesus does not mean opposing your family; live it out first with more love and respect. When and how to be baptized can be discussed slowly with a pastor.", "Cảm ơn bạn đã nói ra, điều này không dễ. Tin Chúa Giê-xu không có nghĩa đối lập gia đình; trước hết hãy sống ra bằng nhiều yêu thương và tôn trọng hơn. Khi nào và cách nào báp-têm có thể từ từ bàn với mục sư.", "Terima kasih sudah berbagi; ini tidak mudah. Percaya kepada Yesus bukan berarti melawan keluarga; hidupi dulu dengan lebih banyak kasih dan hormat. Kapan dan bagaimana dibaptis dapat dibicarakan pelan-pelan dengan gembala."),
                    },
                    {
                        "q": q("卡點 D：學員主動講出很重的過往（例如受虐、成癮）時怎麼接？", "Sticking Point D: How to respond when a learner voluntarily shares a heavy past (such as abuse or addiction)?", "Điểm nghẽn D: Khi học viên tự chia sẻ quá khứ nặng nề (như bị xâm hại, nghiện), đáp thế nào?", "Kendala D: Bagaimana menanggapi saat peserta menceritakan masa lalu yang berat (misalnya kekerasan atau kecanduan)?"),
                        "a": q("說：「謝謝你這麼信任地說出來。在恩典裡，你不需要靠假裝沒事或拚命表現來換取被接納；我們先一起在主面前安靜、被神接住。」不追問細節。", "Say: 'Thank you for trusting us with this. In grace you do not need to pretend or perform to be accepted; let us first be quiet before the Lord and be held by God.' Do not ask for details.", "Nói: 'Cảm ơn bạn đã tin tưởng nói ra. Trong ân điển, bạn không cần giả vờ hay cố gắng thể hiện để được chấp nhận; trước hết hãy cùng yên lặng trước Chúa và được Đức Chúa Trời đỡ lấy.' Không gặng hỏi chi tiết.", "Katakan: 'Terima kasih sudah mempercayai kami. Dalam anugerah, kamu tidak perlu berpura-pura atau tampil hebat untuk diterima; mari tenang di hadapan Tuhan dan didekap Allah.' Jangan menanyakan rincian."),
                    },
                ],
                "excuses": [
                    {"q": q("1. 我信自己、努力做好人就夠了。", "1. Believing in myself and trying to be good is enough.", "1. Tin vào bản thân và cố làm người tốt là đủ.", "1. Percaya diri dan berusaha menjadi baik sudah cukup."), "a": q("努力值得珍惜，但得救不靠行為，全是神的恩典；信是接待耶穌並把生命交給祂。", "Effort is precious, but salvation is not by works; it is entirely God's grace, received by trusting Jesus with your life.", "Nỗ lực đáng quý, nhưng cứu rỗi không bởi việc làm mà hoàn toàn bởi ân điển; tin là nhận Chúa Giê-xu và giao đời mình cho Ngài.", "Usaha berharga, tetapi keselamatan bukan karena perbuatan, melainkan sepenuhnya anugerah Allah; percaya berarti menerima Yesus dan menyerahkan hidup kepada-Nya.")},
                    {"q": q("2. 我沒有像別人那樣的信主經歷。", "2. I do not have a dramatic story like other people.", "2. Tôi không có câu chuyện tin Chúa đặc biệt như người khác.", "2. Aku tidak punya kisah percaya yang dramatis seperti orang lain."), "a": q("不一定有典型的經歷；每個人信主的經過不同，重點是你是否接待耶穌、信靠祂。", "A typical experience is not required; every story differs. What matters is whether you receive and trust Jesus.", "Không nhất thiết có trải nghiệm điển hình; mỗi người một khác. Điều quan trọng là bạn có nhận và tin cậy Chúa Giê-xu hay không.", "Pengalaman tertentu tidak diharuskan; kisah setiap orang berbeda. Yang penting apakah kamu menerima dan memercayai Yesus.")},
                    {"q": q("3. 我今天心情很平淡，是不是沒信進去？", "3. My mood is flat today; did I not really believe?", "3. Hôm nay tôi thấy bình thường, có phải chưa tin thật không?", "3. Hari ini perasaanku datar; apakah aku belum sungguh percaya?"), "a": q("感覺會隨環境、情緒、精神改變；確據建立在神的話，不是今天的心情。", "Feelings change with circumstances, emotions, and energy; assurance rests on God's word, not today's mood.", "Cảm xúc đổi theo hoàn cảnh, tâm trạng, sức lực; sự chắc chắn dựa trên Lời Chúa, không dựa tâm trạng hôm nay.", "Perasaan berubah mengikuti keadaan, emosi, dan tenaga; kepastian bertumpu pada firman Allah, bukan suasana hati hari ini.")},
                    {"q": q("4. 我還沒準備好，可以先不禱告嗎？", "4. I am not ready; may I skip the prayer for now?", "4. Tôi chưa sẵn sàng, có thể chưa cầu nguyện được không?", "4. Aku belum siap; bolehkah aku tidak berdoa dulu?"), "a": q("當然可以。禱告不是咒語，不必一字不差；帶回家想一想，等願意的時候再禱告。", "Of course. The prayer is not a magic formula and need not be word-perfect; take it home and pray when you are willing.", "Tất nhiên được. Lời cầu nguyện không phải câu thần chú, không cần đúng từng chữ; hãy mang về suy nghĩ và cầu nguyện khi sẵn lòng.", "Tentu boleh. Doa bukan mantra dan tidak harus persis; bawa pulang, pikirkan, dan berdoalah saat kamu mau.")},
                ],
                "do_not_use_redbox": q(
                    "🛡️ 刻意不採用：① 不用「今天幾人舉手、幾人決志」當成果，也不統計舉手；② 不用「假如你今晚離開世界……」之類診斷問句施壓；③ 不逼表態、不公開點名、不要求跟讀；④ 不把信心當情緒考卷；⑤ 受洗與決志方式依所屬教會立場與程序。",
                    "🛡️ Do Not Use: (1) Never treat 'how many raised hands or decisions today' as success, and never count hands; (2) no pressuring diagnostic questions such as 'If you left this world tonight...'; (3) no forced responses, public naming, or required repeating; (4) do not turn faith into a mood exam; (5) follow your church's position and order for baptism and ways of responding.",
                    "🛡️ Không sử dụng: (1) Không xem 'hôm nay bao nhiêu người giơ tay, quyết định' là thành quả và không đếm tay; (2) không dùng câu hỏi gây áp lực như 'nếu tối nay bạn rời thế gian...'; (3) không ép đáp ứng, không gọi tên công khai, không bắt nói theo; (4) không biến đức tin thành bài thi cảm xúc; (5) báp-têm và cách đáp ứng theo lập trường và chương trình hội thánh.",
                    "🛡️ Jangan gunakan: (1) Jangan menganggap 'berapa yang angkat tangan atau memutuskan hari ini' sebagai keberhasilan, dan jangan menghitung tangan; (2) tanpa pertanyaan menekan seperti 'jika malam ini kamu meninggal...'; (3) tanpa memaksa respons, menyebut nama di depan umum, atau mewajibkan mengulang doa; (4) jangan menjadikan iman ujian perasaan; (5) baptisan dan cara merespons mengikuti pandangan dan tata gereja.",
                ),
                "safety_lines": [
                    q(
                        "① 先接住、不追問、會後轉介：若學員分享受虐、成癮或其他沉重創傷，不在現場逼問細節，也不用「只要信就沒事」帶過；先溫柔接住，會後依教會流程轉介合適的牧者或心理、諮商、社工資源。",
                        "1. Receive, do not probe, refer afterward: if a learner shares abuse, addiction, or other heavy trauma, do not press for details or dismiss it with 'just believe and it will be fine'; receive gently first, then refer afterward to a suitable pastor or counseling, mental health, or social work resource.",
                        "1. Đón nhận, không gặng hỏi, chuyển tuyến sau buổi: nếu học viên chia sẻ bị xâm hại, nghiện hoặc tổn thương nặng khác, không ép hỏi chi tiết, không nói qua loa 'chỉ cần tin là ổn'; đón nhận dịu dàng trước, sau đó chuyển đến mục sư hoặc chuyên gia tâm lý, tham vấn, công tác xã hội phù hợp.",
                        "1. Terima, jangan mengorek, rujuk setelah kelas: jika peserta berbagi kekerasan, kecanduan, atau trauma berat lain, jangan menekan rincian atau menyepelekan dengan 'asal percaya pasti baik'; terima dengan lembut dulu, lalu rujuk setelah kelas kepada gembala atau tenaga konseling, psikologi, atau pekerja sosial yang sesuai.",
                    ),
                    q(
                        "② 危機情況不等會後：若學員透露未成年人受虐，或出現明確的自傷／自殺念頭與危險訊號，立即啟動教牧緊急關懷，並聯繫合適的保護或專業求助管道。",
                        "2. Crisis does not wait: if a learner discloses abuse of a minor or shows explicit self-harm or suicidal thoughts and danger signs, activate pastoral emergency care at once and contact appropriate protection or professional help channels.",
                        "2. Khủng hoảng không chờ hết buổi: nếu học viên tiết lộ trẻ vị thành niên bị xâm hại, hoặc có ý nghĩ tự hại/tự tử và dấu hiệu nguy hiểm rõ ràng, lập tức kích hoạt chăm sóc mục vụ khẩn cấp và liên hệ kênh bảo vệ hoặc hỗ trợ chuyên môn phù hợp.",
                        "2. Krisis tidak menunggu: jika peserta mengungkapkan kekerasan terhadap anak di bawah umur, atau muncul pikiran menyakiti diri/bunuh diri dan tanda bahaya yang jelas, segera aktifkan pendampingan pastoral darurat dan hubungi jalur perlindungan atau bantuan profesional yang sesuai.",
                    ),
                ],
            },
        },
    }

    digest = hashlib.sha256(json.dumps(pack, ensure_ascii=False, sort_keys=True).encode("utf-8")).hexdigest()[:12]
    pack["content_hash"] = digest

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    json_text = json.dumps(pack, ensure_ascii=False, indent=2)
    OUT_JSON.write_text(json_text + "\n", encoding="utf-8")

    js_text = (
        f"/* Auto-generated offline lesson pack for {UNIT_ID} (file:// compatible, sha256:{digest}) */\n"
        "(function (g) {\n"
        "  g.B100_T4_STUDY_PACKS = g.B100_T4_STUDY_PACKS || {};\n"
        f'  g.B100_STUDY_PACK = g.B100_T4_STUDY_PACKS["{UNIT_ID}"] = {json_text};\n'
        '})(typeof window !== "undefined" ? window : globalThis);\n'
    )
    OUT_JS.write_text(js_text, encoding="utf-8")
    print(f"OK {OUT_JSON.relative_to(ROOT)} ({OUT_JSON.stat().st_size} B) | {OUT_JS.relative_to(ROOT)} ({OUT_JS.stat().st_size} B) | hash={digest}")


if __name__ == "__main__":
    main()
