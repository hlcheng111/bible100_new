# -*- coding: utf-8 -*-
from pagekit import *
from mini import mk

FILE = "A03-1-piano-organ.html"

L_PIANO = W("英維基 Piano", "Piano")
L_ORGAN = W("英維基 Pipe organ", "Pipe_organ")
L_FTB = W("英維基 For the Beauty of the Earth", "For_the_Beauty_of_the_Earth")
L_MATH = W("英維基 George Matheson", "O_Love_That_Wilt_Not_Let_Me_Go")
L_HYMNTUNE = W("英維基 Hymn tune", "Hymn_tune")
B_PS150 = bib("詩 150:4", "Psalm 150:4")


def build():
    S = dict(
        code="A03.1", door="MUSIC", zh="鋼琴與風琴", en="Piano & Organ", type="MUSIC 音樂技術型", typezh="音樂技術型",
        lens="看法 04 音樂 · 05 曲調", route="站內路線：音樂技術（待編號）",
        lead="鋼琴與風琴是教會最常見的伴奏樂器。這一科只講五樣：鋼琴、管風琴、兩者的分別、為詩歌伴奏、同一首詩可配不同曲調；再用站內兩首詩，看看伴奏怎樣跟著詩走。",
        hook="我們唱「環觀大地好風光」的時候，彈琴的人要選曲調；維基說，這首詩最常配的曲調，與〈As with Gladness Men of Old〉相同，也有好幾個別的曲調可用。",
        w1=("For the beauty of the earth", "Folliott S. Pierpoint 詩的首句（維基；公有領域）。站內詩頁題為「環觀大地好風光」，曲名 DIX（本站詩庫）。只引首句。"),
        yt="For+the+Beauty+of+the+Earth+Dix+hymn+organ", ytname="For the Beauty of the Earth",
        w3=("擊鼓跳舞讚美他！用絲弦的樂器和簫的聲音讚美他！", "詩 150:4", B_PS150),
        w4=("A piano is a keyboard instrument that produces sound when its keys are pressed.",
            "鋼琴是按下琴鍵發聲的鍵盤樂器。", L_PIANO), w4name="鋼琴",
        nb=[("A02.3 指揮", "怎樣帶領", "A02-3-conducting.html"), ("A03.2 其他樂器", "其他樂器", "A03-2-other-instruments.html"),
            ("A03.3 合奏與樂隊", "一起演奏", "A03-3-ensemble-band.html"), ("A04 編曲與配樂", "怎樣配伴奏", "A04-arranging-accompaniment.html"),
            ("A01.5 和聲", "和弦的基礎", "A01-5-harmony.html"), ("D02.3 樂隊與伴奏", "崇拜中的伴奏", "D02-3-band-accompaniment.html")],
        center="你在這裡 · 鍵盤伴奏", caption="鋼琴與風琴在音樂門的樂器區：旁邊是指揮、其他樂器、合奏、編曲與和聲，也連到教會門的樂隊與伴奏。方塊都可以點。",
        intro=("<p><strong>鋼琴與風琴（Piano &amp; Organ）</strong>這一科問的是：鍵盤樂器怎樣幫會眾唱詩？維基說，鋼琴是按鍵使琴槌敲弦的樂器；管風琴則是把加壓的風送過風管發聲，"
               "可以在按著琴鍵時一直持續發聲。本科只取五樣：<b>鋼琴、管風琴、兩者的分別、為詩歌伴奏、同一首詩的不同曲調</b>。"
               "編曲見 A04，崇拜的樂隊見 D02.3。</p>"),
        three=[("為什麼要學", "教會裡彈琴的人，不一定是專業樂手；知道兩種樂器的基本不同，才懂得為詩選合適的伴奏。"),
               ("學完你能做什麼", "能說出鋼琴與管風琴怎樣發聲；能說出兩者聲音持續的不同；能說出同一首詩可以配不同曲調；能說出一首站內詩的作者。"),
               ("這科不做什麼", "不教彈奏技巧；不評論樂器的優劣；不替教會決定用哪種樂器。")],
        who=[("小白", "先看開場詩的第一行，想想這首詩配什麼樣的琴聲。"),
             ("教者", "用 4.1 的兩首詩，讓學員說說「這首詩適合什麼樣的伴奏」。"),
             ("學者", "想核對，請看第 5 段與英維基各條目。")],
        f2=(("認", "認識樂器"), ("聽", "聽音色"), ("配", "配詩歌"), ("練", "練習伴奏")),
        warn="樂器的選擇要看教會的空間、預算與習慣；本頁只說基本事實，不是規定。",
        t32="鍵盤伴奏五件事", r32intro="下表取自英維基；<b>只取最基本的事實</b>，不是彈奏教材。",
        tree=[("鍵盤", ["鋼琴", "管風琴"]), ("發聲", ["琴槌敲弦", "風吹風管"]), ("詩歌", ["伴奏", "曲調"])],
        r31=[
            ["鋼琴<div class=\"en-s\">Piano</div>", "按下琴鍵，琴槌敲弦發聲；有平台式與直立式兩大類", "詩 150:4", "環觀大地好風光", evc(1, [L_PIANO, B_PS150])],
            ["管風琴<div class=\"en-s\">Pipe organ</div>", "把加壓的風送過風管發聲；有一至多層鍵盤，多數還有腳鍵盤", "—", "—", evc(1, [L_ORGAN])],
            ["聲音的持續<div class=\"en-s\">Sustain</div>", "維基：管風琴按著琴鍵就能一直持續發聲；鋼琴與大鍵琴按下後聲音會馬上減弱", "—", "—", evc(1, [L_ORGAN])],
            ["曲調<div class=\"en-s\">Hymn tune</div>", "同一首詩可配不同曲調", "—", "環觀大地好風光", evc(1, [L_HYMNTUNE, L_FTB])],
            ["伴奏的選擇<div class=\"en-s\">Choosing</div>", "怎樣配合詩的氣氛選伴奏，是教學上的詮釋", "詩 150:4", "偉大的愛", evc(2, [B_PS150, L_MATH], "詮釋")],
        ],
        r32=[
            ["鋼琴", "維基：鍵盤樂器；按鍵使琴槌敲弦；現代鋼琴多有 88 個琴鍵；分平台式與直立式", "詩 150:4", "—", evc(1, [L_PIANO, B_PS150], "可核對")],
            ["管風琴", "維基：把加壓的風送過按鍵選定的風管發聲；管組稱為 rank，音栓用來混合音色", "—", "—", evc(1, [L_ORGAN], "可核對")],
            ["管風琴的位置", "維基：安裝在教堂、會堂、音樂廳、學校等地；可演奏聖樂、世俗與流行音樂", "—", "—", evc(1, [L_ORGAN], "可核對")],
            ["管風琴的聲音", "維基：只要按著琴鍵，聲音就持續；與鋼琴、大鍵琴不同，後兩者按下後聲音馬上減弱", "—", "—", evc(1, [L_ORGAN, L_PIANO], "可核對")],
            ["〈環觀大地好風光〉的曲調", "維基：最廣用的曲調與〈As with Gladness Men of Old〉相同；另有 Lucerna Laudoniae、Warden、England's Lane 等", "—", "環觀大地好風光", evc(1, [L_FTB], "可核對")],
        ],
        bound_h="界線：", bound_t="本表不教彈奏，也不評各種樂器；樂器與詩的搭配屬第二層詮釋。",
        cards=[
            dict(zh="環觀大地好風光", en="For the Beauty of the Earth", id="hymn_most_0006", rows=[
                ("詞", "Folliott S. Pierpoint（1835–1917）；1864 年首次出現在聖餐詩集 Lyra Eucharistica（維基）"),
                ("曲", "維基：最常用的曲調即本站詩庫的 DIX（Conrad Kocher，1838 年）"),
                ("別的曲調", "維基：Lucerna Laudoniae、Warden、England's Lane 等"),
                ("特色", "維基：本是為聖餐而寫的詩，後來詩本改為一般用詩")],
                ver=vf("詩與曲的背景") + "：見 " + L_FTB,
                note="這首詩為聖餐而寫是維基的說法；本站不評各詩本的改動。"),
            dict(zh="偉大的愛", en="O Love That Wilt Not Let Me Go", id="hymn_most_0092", rows=[
                ("詞", "George Matheson（1842–1906），蘇格蘭牧師；十七歲起全盲（維基）"),
                ("寫作", "維基：他自述詩是在五分鐘內完成，沒有修改"),
                ("曲", "本站詩庫標有作曲者（名字不完整，本站不補寫）；維基〈Matheson〉條未列曲"),
                ("狀態", "這首詩本身暫無可核對的專條")],
                ver=vf("作者與寫作") + "：見 " + L_MATH + "；<span class=\"ev l3\">待查證</span> 曲調。",
                note="維基說這首詩寫於他妹妹出嫁的晚上；這是維基的記載，本站不作補充或推測。"),
        ],
        t41="站內兩首：鍵盤怎樣伴奏",
        r41=[["環觀大地好風光（0006）", "同一首詩有多個曲調，伴奏要看用哪個", "維基：DIX 最常用；另有 3 個曲調", evc(1, [L_FTB])],
             ["偉大的愛（0092）", "寫作故事感人；曲調本站待查", "維基：Matheson 條", evc(3, [L_MATH], "待查證")]],
        obs=[("曲調可以換，詩不變。", "維基說〈環觀大地好風光〉有好幾個曲調，各詩本選用不同。", "l1"),
             ("管風琴可以一直拖音。", "維基說管風琴按著琴鍵就持續發聲；這影響伴奏怎樣跟隨會眾。", "l1"),
             ("選伴奏要看詩的氣氛。", "把兩首詩配上不同的伴奏，是教學上的建議，不是維基的記載。", "l2")],
        l1="Piano、Pipe organ、Hymn tune、For the Beauty of the Earth、George Matheson（英維基）；詩 150:4（和合本）。",
        l2="「選伴奏要看詩的氣氛」等教學說明；詩與伴奏的對應。",
        l3="〈偉大的愛〉的曲調背景；各教會的樂器選擇；影片；教學的課時安排。",
        internal=[("A02-3-conducting.html", "A02.3 指揮（站內）"), ("A04-arranging-accompaniment.html", "A04 編曲與配樂（站內）"),
                  ("D02-3-band-accompaniment.html", "D02.3 樂隊與伴奏（站內）"), ("../prisms/prism_04_music.html", "十五看法 · 04 音樂（站內）"),
                  ("../prisms/prism_05_tune.html", "十五看法 · 05 曲調（站內）"), ("../yt_library.html", "聖詩影音庫（站內）")],
        wiki=[("Piano", "Piano"), ("Pipe organ", "Pipe_organ"), ("Hymn tune", "Hymn_tune"),
              ("For the Beauty of the Earth", "For_the_Beauty_of_the_Earth"), ("George Matheson", "O_Love_That_Wilt_Not_Let_Me_Go")],
        card_name="鍵盤伴奏檢視卡（可列印）",
        terms=["鋼琴 · Piano", "管風琴 · Pipe organ", "琴鍵 · Key", "腳鍵盤 · Pedalboard", "音栓 · Stop", "曲調 · Hymn tune",
               "伴奏 · Accompaniment", "持續音 · Sustain", "平台鋼琴 · Grand piano", "直立鋼琴 · Upright piano"],
        bounds=["尚未有已核實的影片；請自行搜尋判斷。",
                "各教會的樂器選擇與彈奏方法，本站不規定。",
                '<span class="pending">待核</span> 〈偉大的愛〉的曲調背景；各詩本的曲調選用。'],
        f6=(("認", "練習 A：認樂器"), ("玩", "配對小遊戲"), ("說", "練習 B：討論"), ("備", "練習 C：備課")),
        ex=(("① 練習 A：聽音色 · 5 分鐘 · 個人", "找一段鋼琴與一段管風琴彈同一首詩的錄音，寫下兩種聲音有什麼不同。", "我聽到……"),
            ("② 配對小遊戲：這句話說的是什麼？", "答案取自 3.2 與維基 Piano、Pipe organ（第一層「可核對」）。"),
            ("③ 練習 B：小組討論 · 10 分鐘 · 小組", "我們的教會用什麼樂器伴奏？換一種樂器，會有什麼不同？（討論，沒有標準答案）", "我們的討論記錄……"),
            ("④ 練習 C：備課 · 20 分鐘 · 教者", "設計一個 15 分鐘活動：用〈環觀大地好風光〉的不同曲調，帶學員聽聽「同一首詩，不同曲調」。結尾說明：樂器與曲調的選擇，請以教會的安排為準。"),
            '<a href="A03-2-other-instruments.html">打開 A03.2 其他樂器 →</a>',
            [("A03-2-other-instruments.html", "同區 · 下一科", "A03.2 其他樂器", "其他樂器"),
             ("A04-arranging-accompaniment.html", "同門 · 延伸", "A04 編曲與配樂", "怎樣配伴奏"),
             ("D02-3-band-accompaniment.html", "跨門 · 教會", "D02.3 樂隊與伴奏", "崇拜中的伴奏")]),
        qa=[("維基說鋼琴怎樣發聲？", "按鍵使琴槌敲弦。"), ("管風琴怎樣發聲？", "把加壓的風送過風管。"),
            ("管風琴與鋼琴相比，聲音有什麼不同？", "按著琴鍵，管風琴持續發聲。"), ("〈環觀大地好風光〉的作者是誰？", "Folliott S. Pierpoint。")],
        pairs=[("按鍵使琴槌敲弦的樂器", "鋼琴"), ("把加壓的風送過風管的樂器", "管風琴"), ("按著琴鍵仍持續發聲的樂器", "管風琴"),
               ("〈環觀大地好風光〉的作者", "Folliott S. Pierpoint"), ("〈偉大的愛〉作者的特點之一", "全盲")],
    )
    return mk(S)
