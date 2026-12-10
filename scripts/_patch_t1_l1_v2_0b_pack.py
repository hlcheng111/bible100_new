# -*- coding: utf-8 -*-
"""One-shot: expand T4-T1-L1 study_pack gestures to 10 + interactive 4-lang cards."""
import hashlib
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[1]
JP = ROOT / "languages/interactive/t4/packs/T4-T1-L1_study_pack.json"
JS = ROOT / "languages/interactive/t4/packs/T4-T1-L1_study_pack.js"


def Q(zh, en, vi, id_):
    return {"zh-Hant": zh, "en": en, "vi": vi, "id": id_}


def main():
    pack = json.loads(JP.read_text(encoding="utf-8"))

    gestures = [
        {
            "step": 1,
            "title": Q("左手＝神", "Left Hand = God", "Tay trái = Đức Chúa Trời", "Tangan Kiri = Allah"),
            "cue": Q("「起初有一位真神…」", '"In the beginning, God…"', '"Ban đầu có Đức Chúa Trời…"', '"Pada mulanya Allah…"'),
            "desc": Q(
                "左手穩立左上方＝創造萬有的真神。",
                "Raise LEFT hand high: the holy Creator God.",
                "Giơ TAY TRÁI lên cao: Đức Chúa Trời Tạo Hóa.",
                "Angkat TANGAN KIRI: Allah Pencipta.",
            ),
            "left": {"x": 86, "y": 64, "label": "神 / God"},
            "right": {"x": 210, "y": 64, "label": "", "dim": True},
            "sin": False,
            "cross": False,
            "arrow": False,
        },
        {
            "step": 2,
            "title": Q("右手＝人", "Right Hand = Humanity", "Tay phải = Con người", "Tangan Kanan = Manusia"),
            "cue": Q("「神照自己形像造人…」", '"Created in God\'s image…"', '"Được dựng nên theo hình ảnh Chúa…"', '"Diciptakan menurut gambar Allah…"'),
            "desc": Q(
                "右手出現與神並立＝有自由意志的人。",
                "Raise RIGHT hand: humanity with free will.",
                "Giơ TAY PHẢI: con người có ý chí tự do.",
                "Angkat TANGAN KANAN: manusia berkehendak bebas.",
            ),
            "left": {"x": 120, "y": 64, "label": "神"},
            "right": {"x": 210, "y": 64, "label": "人"},
            "sin": False,
            "cross": False,
            "arrow": False,
        },
        {
            "step": 3,
            "title": Q("雙手相接・同在", "Hands Join · Fellowship", "Hai tay nối · Ở cùng", "Kedua Tangan Menyatu"),
            "cue": Q("「起初神與人同行」", '"God walked with people"', '"Ban đầu Chúa ở cùng người"', '"Allah berjalan bersama manusia"'),
            "desc": Q(
                "雙手在上部靠近相接：原初無隔閡。",
                "Hands join above: original harmony.",
                "Hai tay nối trên cao: hòa hợp ban đầu.",
                "Tangan menyatu di atas: persekutuan mula-mula.",
            ),
            "left": {"x": 180, "y": 64, "label": "神"},
            "right": {"x": 236, "y": 64, "label": "人"},
            "sin": False,
            "cross": False,
            "arrow": True,
        },
        {
            "step": 4,
            "title": Q("移向右方・神是愛", "Move Right · God Is Love", "Sang phải · Chúa là tình yêu", "Geser Kanan · Allah adalah Kasih"),
            "cue": Q("「神就是愛」", '"God is love"', '"Đức Chúa Trời là sự yêu thương"', '"Allah adalah kasih"'),
            "desc": Q(
                "相接手向右推進，指向豐盛與永生。",
                "Joined hands move right toward abundant life.",
                "Hai tay nối tiến sang phải hướng sự sống.",
                "Tangan menyatu bergerak ke kanan menuju hidup.",
            ),
            "left": {"x": 275, "y": 64, "label": "愛"},
            "right": {"x": 331, "y": 64, "label": "人"},
            "sin": False,
            "cross": False,
            "arrow": True,
        },
        {
            "step": 5,
            "title": Q("持罪書下沉", "Sin Book Sinks", "Sách tội chìm xuống", "Kitab Dosa Menurun"),
            "cue": Q("「世人都犯了罪…」", '"All have sinned…"', '"Mọi người đều đã phạm tội…"', '"Semua telah berbuat dosa…"'),
            "desc": Q(
                "右手帶罪書下沉，鴻溝裂開＝與神隔絕。",
                "Right hand sinks with the sin book; a chasm opens.",
                "Tay phải mang sách tội chìm xuống; vực sâu mở ra.",
                "Tangan kanan turun dengan kitab dosa; jurang terbuka.",
            ),
            "left": {"x": 120, "y": 64, "label": "神"},
            "right": {"x": 165, "y": 160, "label": "人"},
            "sin": True,
            "cross": False,
            "arrow": False,
        },
        {
            "step": 6,
            "title": Q("自救撞壁", "Self-Rescue Hits the Wall", "Tự cứu đụng tường", "Usaha Sendiri Gagal"),
            "cue": Q("「不是出於行為…」", '"Not of works…"', '"Chẳng phải bởi việc làm…"', '"Bukan hasil pekerjaan…"'),
            "desc": Q(
                "底部起伏三次仍夠不到神＝善行功德無法自救。",
                "Up-and-down efforts still can't reach God.",
                "Cố gắng lên xuống vẫn không với tới Chúa.",
                "Usaha naik turun tetap tak sampai kepada Allah.",
            ),
            "left": {"x": 120, "y": 64, "label": "神"},
            "right": {"x": 235, "y": 160, "label": "人"},
            "sin": True,
            "cross": False,
            "arrow": True,
        },
        {
            "step": 7,
            "title": Q("十架架橋", "Cross Bridge", "Cầu Thập tự", "Jembatan Salib"),
            "cue": Q("「將他的獨生子賜給他們」", '"Gave His only begotten Son"', '"Ban Con một của Ngài"', '"Mengaruniakan Anak-Nya yang tunggal"'),
            "desc": Q(
                "神下來＋彩色十架橫跨鴻溝＝唯一橋樑。",
                "God comes down; the Cross spans the chasm.",
                "Chúa xuống; Thập tự bắc ngang vực sâu.",
                "Allah turun; Salib merentang jurang.",
            ),
            "left": {"x": 208, "y": 150, "label": "神"},
            "right": {"x": 392, "y": 150, "label": "人"},
            "sin": False,
            "cross": True,
            "arrow": False,
        },
        {
            "step": 8,
            "title": Q("因信免死", "Believe · Do Not Perish", "Tin · Không hư mất", "Percaya · Tidak Binasa"),
            "cue": Q(
                "「叫一切信他的，不至滅亡」",
                '"Whosoever believeth… should not perish"',
                '"Hễ ai tin… không bị hư mất"',
                '"Setiap orang yang percaya… tidak binasa"',
            ),
            "desc": Q(
                "因信站上十架橋，脫離永死危機。",
                "By faith stand on the Cross bridge—rescued from perishing.",
                "Bởi đức tin đứng trên cầu Thập tự—thoát sự hư mất.",
                "Oleh iman berdiri di jembatan Salib—terlepas dari kebinasaan.",
            ),
            "left": {"x": 265, "y": 120, "label": "神"},
            "right": {"x": 335, "y": 120, "label": "人"},
            "sin": False,
            "cross": True,
            "arrow": False,
        },
        {
            "step": 9,
            "title": Q("升回上部", "Lifted Back Up", "Được nâng lên", "Diangkat Kembali"),
            "cue": Q("「得稱為神的兒女」", '"Children of God"', '"Trở nên con cái Đức Chúa Trời"', '"Menjadi anak-anak Allah"'),
            "desc": Q(
                "沿十架升回上部，恢復兒女關係。",
                "Rise along the Cross back to fellowship as God's child.",
                "Theo Thập tự lên lại tương giao làm con cái Chúa.",
                "Naik bersama Salib kembali sebagai anak Allah.",
            ),
            "left": {"x": 365, "y": 64, "label": "神"},
            "right": {"x": 420, "y": 64, "label": "人"},
            "sin": False,
            "cross": True,
            "arrow": True,
        },
        {
            "step": 10,
            "title": Q("走向永生", "Walk to Eternal Life", "Đi đến sự sống đời đời", "Menuju Hidup Kekal"),
            "cue": Q("「反得永生！」", '"Have everlasting life!"', '"Được sự sống đời đời!"', '"Beroleh hidup yang kekal!"'),
            "desc": Q(
                "上部並肩向右，與神同行直到永遠。",
                "Side by side with God toward eternal life.",
                "Đi cùng Chúa đến sự sống đời đời.",
                "Berjalan bersama Allah menuju hidup kekal.",
            ),
            "left": {"x": 418, "y": 64, "label": "永生"},
            "right": {"x": 472, "y": 64, "label": "同行"},
            "sin": False,
            "cross": True,
            "arrow": True,
        },
    ]

    pack["proto_content"]["gestures"] = gestures
    pack["proto_content"]["gesture_bridge_note"] = Q(
        "6 步＝核心骨架（四語通用）；10 步＝把同一套約 3:16 救恩故事拆細的慢動作。兩者對應，不是兩套福音。",
        "6 steps = core outline (4 langs); 10 steps = slow-motion of the SAME John 3:16 story—not two gospels.",
        "6 bước = khung chính (4 ngữ); 10 bước = bản chậm của CÙNG một câu chuyện Giăng 3:16.",
        "6 langkah = kerangka inti (4 bahasa); 10 langkah = gerak lambat dari kisah Yoh 3:16 yang SAMA.",
    )

    pack["proto_content"]["interactive"] = {
        "translation_note": "AI 暫譯｜待人審",
        "climb_qs": [
            {
                "q": Q(
                    "神把我們做成只會聽指令的機器人嗎？",
                    "Did God make us robots that only follow orders?",
                    "Đức Chúa Trời làm chúng ta thành robot chỉ biết tuân lệnh sao?",
                    "Apakah Allah menjadikan kita robot yang hanya menurut perintah?",
                ),
                "ans": False,
            },
            {
                "q": Q(
                    "「罪書」代表不聽神的話，把小手拉到谷底嗎？",
                    "Does the 'sin book' mean disobeying God and being pulled into the valley?",
                    "'Sách tội' có nghĩa không nghe Chúa và bị kéo xuống thung lũng không?",
                    "Apakah 'kitab dosa' berarti tidak taat dan ditarik ke lembah?",
                ),
                "ans": True,
            },
            {
                "q": Q(
                    "多做一點好事就能自己飛過大鴻溝嗎？",
                    "Can doing more good deeds fly us across the canyon alone?",
                    "Làm nhiều việc tốt có giúp ta tự bay qua vực sâu không?",
                    "Bisakah lebih banyak kebaikan membuat kita terbang sendiri melewati jurang?",
                ),
                "ans": False,
            },
            {
                "q": Q(
                    "耶穌變成愛心橋樑，牽小手回神爸爸身邊嗎？",
                    "Does Jesus become the love bridge that leads us home to the Father?",
                    "Chúa Giê-xu trở thành cầu yêu thương đưa ta về Cha phải không?",
                    "Apakah Yesus menjadi jembatan kasih yang membawa kita pulang kepada Bapa?",
                ),
                "ans": True,
            },
        ],
        "match_pairs": [
            {
                "id": "a",
                "left": Q("✋ 神爸爸大手", "✋ Father's big hand", "✋ Bàn tay lớn của Cha", "✋ Tangan besar Bapa"),
                "right": Q("在上面牽著我們", "Holding us from above", "Nắm tay chúng ta từ trên cao", "Memegang kita dari atas"),
            },
            {
                "id": "b",
                "left": Q("📕 重重罪書", "📕 Heavy sin book", "📕 Quyển sách tội nặng", "📕 Kitab dosa yang berat"),
                "right": Q("把小手拉到谷底", "Pulls the little hand into the valley", "Kéo bàn tay nhỏ xuống thung lũng", "Menarik tangan kecil ke lembah"),
            },
            {
                "id": "c",
                "left": Q("🪜 自救小梯子", "🪜 Self-rescue ladder", "🪜 Thang tự cứu", "🪜 Tangga usaha sendiri"),
                "right": Q("跳不過大鴻溝", "Can't jump the canyon", "Không nhảy qua được vực sâu", "Tidak mampu melompati jurang"),
            },
            {
                "id": "d",
                "left": Q("✝️ 彩色愛心十架", "✝️ Colorful Cross of love", "✝️ Thập tự yêu thương đầy màu", "✝️ Salib kasih berwarna"),
                "right": Q("接小手飛回天家", "Takes the little hand home", "Đón bàn tay nhỏ về nhà Cha", "Membawa tangan kecil pulang"),
            },
        ],
        "excuses": [
            {
                "q": Q("1. 我還年輕，等老了再信", "1. I'm young—I'll believe when I'm older", "1. Tôi còn trẻ, để già rồi tin", "1. Saya masih muda, nanti tua baru percaya"),
                "a": Q(
                    "生命在神手中，現在有神同行更有平安。",
                    "Life is in God's hand; walking with Him now brings peace.",
                    "Sự sống trong tay Chúa; đi cùng Ngài hôm nay mang lại bình an.",
                    "Hidup ada di tangan Allah; berjalan bersama-Nya sekarang memberi damai.",
                ),
            },
            {
                "q": Q(
                    "2. 宗教都勸人為善，何必只信耶穌？",
                    "2. All religions teach goodness—why only Jesus?",
                    "2. Tôn giáo nào cũng khuyên làm lành, sao chỉ tin Chúa Giê-xu?",
                    "2. Semua agama menganjurkan kebaikan—mengapa hanya Yesus?",
                ),
                "a": Q(
                    "行善無法抵銷過去罪債，唯有基督代贖解決根本問題。",
                    "Good deeds can't cancel past debt; only Christ's atonement solves the root.",
                    "Việc lành không xóa nợ tội; chỉ sự chuộc tội của Đấng Christ giải quyết gốc rễ.",
                    "Kebaikan tidak menghapus hutang dosa; hanya penebusan Kristus menyelesaikan akarnya.",
                ),
            },
            {
                "q": Q("3. 很多基督徒行為也不好", "3. Many Christians still behave badly", "3. Nhiều tín hữu vẫn sống chưa tốt", "3. Banyak orang Kristen masih berperilaku buruk"),
                "a": Q(
                    "教會是罪人的醫院，我們信的是完全的耶穌。",
                    "Church is a hospital for sinners; we trust the perfect Jesus.",
                    "Hội Thánh là bệnh viện cho tội nhân; chúng ta tin Chúa Giê-xu hoàn hảo.",
                    "Gereja adalah rumah sakit bagi orang berdosa; kita percaya kepada Yesus yang sempurna.",
                ),
            },
            {
                "q": Q("4. 我很忙，沒時間", "4. I'm too busy", "4. Tôi quá bận", "4. Saya terlalu sibuk"),
                "a": Q(
                    "信仰是得著面對忙碌與壓力的力量。",
                    "Faith gives strength to face busyness and stress.",
                    "Đức tin ban sức mạnh đối diện bận rộn và áp lực.",
                    "Iman memberi kekuatan menghadapi kesibukan dan tekanan.",
                ),
            },
            {
                "q": Q("5. 科學這麼發達", "5. Science is so advanced", "5. Khoa học quá phát triển", "5. Ilmu pengetahuan sudah maju"),
                "a": Q(
                    "科學研究自然律，聖經啟示創造自然律的神。",
                    "Science studies natural laws; Scripture reveals the Lawgiver.",
                    "Khoa học nghiên cứu luật tự nhiên; Kinh Thánh mặc khải Đấng tạo luật ấy.",
                    "Sains meneliti hukum alam; Alkitab menyatakan Sang Pemberi hukum.",
                ),
            },
            {
                "q": Q("6. 家裡拜祖先", "6. My family venerates ancestors", "6. Gia đình tôi thờ tổ tiên", "6. Keluarga saya menghormati leluhur"),
                "a": Q(
                    "基督徒最重視孝敬父母，只是用追思與感恩代替祭拜。",
                    "Christians honor parents deeply—through remembrance and thanks, not ritual worship.",
                    "Tín hữu rất coi trọng hiếu kính cha mẹ—bằng tưởng nhớ và biết ơn, không phải tế lễ.",
                    "Orang Kristen sangat menghormati orang tua—dengan mengenang dan bersyukur, bukan ritual pemujaan.",
                ),
            },
            {
                "q": Q("7. 等我改好再信", "7. I'll believe after I fix myself", "7. Để tôi sửa mình rồi mới tin", "7. Nanti saya bereskan diri dulu baru percaya"),
                "a": Q(
                    "先到耶穌面前，由祂賜力量更新生命。",
                    "Come to Jesus first; He gives power to renew life.",
                    "Hãy đến với Chúa Giê-xu trước; Ngài ban sức đổi mới.",
                    "Datang kepada Yesus dulu; Ia memberi kuasa memperbarui hidup.",
                ),
            },
            {
                "q": Q("8. 我自己撐得住", "8. I can handle life alone", "8. Tôi tự xoay xở được", "8. Saya bisa sendiri"),
                "a": Q(
                    "神願意親自背負你的重擔（太 11:28）。",
                    "God gladly carries your burdens (Matt 11:28).",
                    "Chúa muốn mang gánh nặng của bạn (Mat 11:28).",
                    "Allah rela menanggung bebanmu (Mat 11:28).",
                ),
            },
            {
                "q": Q("9. 看不到神怎麼信？", "9. How can I believe what I can't see?", "9. Không thấy Chúa thì tin sao?", "9. Bagaimana percaya yang tak kelihatan?"),
                "a": Q(
                    "如同風看不見卻能感受果效，神藉創造與生命改變顯明自己。",
                    "Like wind unseen yet felt, God is shown in creation and changed lives.",
                    "Như gió không thấy nhưng cảm được, Chúa bày tỏ qua tạo vật và đời sống đổi mới.",
                    "Seperti angin tak terlihat tapi terasa, Allah dinyatakan lewat ciptaan dan hidup yang diubah.",
                ),
            },
        ],
        "god_views": [
            {
                "w": Q("神像警察抓把柄", "God as a police officer catching faults", "Chúa như cảnh sát bắt lỗi", "Allah seperti polisi mencari kesalahan"),
                "t": Q("神是慈愛天父（路 15 章）", "God is a loving Father (Luke 15)", "Chúa là Cha yêu thương (Lu-ca 15)", "Allah adalah Bapa yang mengasihi (Luk 15)"),
            },
            {
                "w": Q("神像自動販賣機", "God as a vending machine", "Chúa như máy bán hàng tự động", "Allah seperti mesin penjual otomatis"),
                "t": Q("神按最高智慧回應禱告", "God answers prayer with perfect wisdom", "Chúa đáp lời cầu nguyện bằng sự khôn ngoan tối thượng", "Allah menjawab doa dengan hikmat sempurna"),
            },
            {
                "w": Q("神太忙不管小事", "God is too busy for small things", "Chúa quá bận không quan tâm chuyện nhỏ", "Allah terlalu sibuk untuk hal kecil"),
                "t": Q("連頭髮都被神數算（太 10:30）", "Even your hairs are numbered (Matt 10:30)", "Tóc trên đầu cũng được đếm (Mat 10:30)", "Rambutpun dihitung (Mat 10:30)"),
            },
            {
                "w": Q("神高高在上遙遠", "God is distant and far away", "Chúa cao xa cách biệt", "Allah jauh di atas sana"),
                "t": Q("道成肉身住在人中間（約 1:14）", "The Word became flesh and dwelt among us (Jn 1:14)", "Ngôi Lời trở nên xác thịt ở giữa chúng ta (Giăng 1:14)", "Firman itu telah menjadi manusia (Yoh 1:14)"),
            },
            {
                "w": Q("神易怒隨時懲罰", "God is easily angry and quick to punish", "Chúa dễ giận và sẵn sàng phạt", "Allah mudah marah dan cepat menghukum"),
                "t": Q("有豐盛慈愛與憐憫（拿 4:2）", "Abounding in love and mercy (Jonah 4:2)", "Đầy lòng thương xót (Giô-na 4:2)", "Berlimpah kasih dan belas kasihan (Yun 4:2)"),
            },
            {
                "w": Q("靠功德才配得愛", "You must earn love by merit", "Phải có công đức mới đáng được yêu", "Harus berjasa dulu baru dikasihi"),
                "t": Q("作罪人時基督已為我們死（羅 5:8）", "While we were sinners, Christ died for us (Rom 5:8)", "Khi còn là tội nhân, Đấng Christ đã chết vì chúng ta (Rô 5:8)", "Ketika kita masih berdosa, Kristus mati untuk kita (Rm 5:8)"),
            },
            {
                "w": Q("神只在教堂裡", "God only lives in church buildings", "Chúa chỉ ở trong nhà thờ", "Allah hanya di gedung gereja"),
                "t": Q("常與我們同在直到末了（太 28:20）", "I am with you always (Matt 28:20)", "Ta thường ở cùng các ngươi (Mat 28:20)", "Aku menyertai kamu senantiasa (Mat 28:20)"),
            },
            {
                "w": Q("神只愛完美的人", "God only loves perfect people", "Chúa chỉ yêu người hoàn hảo", "Allah hanya mengasihi orang sempurna"),
                "t": Q("耶穌來召罪人悔改（可 2:17）", "Jesus came to call sinners to repent (Mark 2:17)", "Chúa Giê-xu đến kêu kẻ có tội ăn năn (Mác 2:17)", "Yesus datang memanggil orang berdosa bertobat (Mrk 2:17)"),
            },
            {
                "w": Q("信主後不會遇苦難", "Believers never face suffering", "Tin Chúa rồi sẽ không gặp khổ", "Percaya = bebas dari penderitaan"),
                "t": Q("在主裡面有平安（約 16:33）", "In Me you may have peace (Jn 16:33)", "Trong Ta các ngươi có sự bình an (Giăng 16:33)", "Dalam Aku kamu beroleh damai (Yoh 16:33)"),
            },
            {
                "w": Q("愛與公義衝突", "Love and justice conflict", "Tình yêu và công chính xung đột", "Kasih dan keadilan bertentangan"),
                "t": Q("在十架上愛與公義完全相會", "At the Cross love and justice fully meet", "Trên Thập tự tình yêu và công chính gặp nhau", "Di Salib kasih dan keadilan bertemu sempurna"),
            },
        ],
    }

    pack["updated"] = "2026-12-10"
    pack.pop("content_hash", None)
    raw = json.dumps(pack, ensure_ascii=False, indent=2)
    h = hashlib.sha256(raw.encode("utf-8")).hexdigest()[:12]
    pack["content_hash"] = f"sha256:{h}"
    text = json.dumps(pack, ensure_ascii=False, indent=2) + "\n"
    JP.write_text(text, encoding="utf-8")

    body = json.dumps(pack, ensure_ascii=False, indent=2)
    js = (
        f"/* Auto-generated offline V2 study pack for T4-T1-L1 (file:// compatible, {pack['content_hash']}) */\n"
        "(function (g) {\n"
        "  g.B100_T4_STUDY_PACKS = g.B100_T4_STUDY_PACKS || {};\n"
        '  g.B100_STUDY_PACK = g.B100_T4_STUDY_PACKS["T4-T1-L1"] = '
        + body
        + ";\n"
        "})(typeof window !== 'undefined' ? window : globalThis);\n"
    )
    JS.write_text(js, encoding="utf-8")
    print("OK gestures=", len(gestures), "hash=", pack["content_hash"])


if __name__ == "__main__":
    main()
