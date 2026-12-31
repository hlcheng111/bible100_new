# -*- coding: utf-8 -*-
from pagekit import *
from mini import mk

FILE = "E01-4-mission-history.html"

L_TL = W("英維基 Timeline of Christian missions", "History_of_Christian_missions")
L_GC = W("英維基 Great Commission", "Great_Commission")
L_WATTS = W("英維基 Isaac Watts", "Isaac_Watts")
L_MISS = W("英維基 Missiology", "Missiology")
B_PS67 = bib("詩 67:3", "Psalm 67:3")
B_REV7 = bib("啟 7:9", "Revelation 7:9")


def build():
    S = dict(
        code="E01.4", door="LIFE", zh="宣教史", en="Mission History", type="LIFE 歷史文化型", typezh="歷史文化型",
        lens="看法 07 歷史 · 09 教會", route="站內路線：教會歷史（待編號）",
        lead="福音是怎樣走到各地的？這一科只講五樣：大使命、早期的傳揚、近代的差會、中國的宣教、宣教與詩歌；再用站內兩首詩，看看詩歌怎樣陪著宣教走。",
        hook="我們唱「日月所照萬國萬方」的時候，唱的是 Isaac Watts 的詩；維基說，他是被稱為「英語聖詩之父」的作者，一生寫了約 750 首詩。",
        w1=("Jesus shall reign where'er the sun", "站內詩頁題為「日月所照萬國萬方（耶稣普治歌）」，作者 Isaac Watts，曲名 DUKE STREET（本站詩庫）。英文首句為公有領域，只引首句。"),
        yt="Jesus+Shall+Reign+Where%27er+the+Sun+Duke+Street+hymn", ytname="Jesus Shall Reign Where'er the Sun",
        w3=("神啊，願列邦稱讚你！願萬民都稱讚你！", "詩 67:3", B_PS67),
        w4=("Christian missions began from the earliest days of Christianity.",
            "維基說：基督教的宣教從最早的日子就開始。", L_TL), w4name="宣教時間線",
        nb=[("E01.1 教會歷史", "教會走過的路", "E01-1-church-history.html"), ("E01.2 世界史", "世界的背景", "E01-2-world-history.html"),
            ("E01.3 音樂史", "音樂的歷史", "E01-3-music-history.html"), ("E01.5 社會史", "社會的背景", "E01-5-social-history.html"),
            ("D03.4 宣教學", "宣教的學問", "D03-4-missiology.html"), ("E02.1 華人教會與華人詩歌", "華人教會的詩", "E02-1-chinese-church-chinese-hymnody.html")],
        center="你在這裡 · 宣教走過的路", caption="宣教史在歷史門的歷史區：旁邊是教會歷史、世界史、音樂史、社會史，也連到教會門的宣教學與華人教會。方塊都可以點。",
        intro=("<p><strong>宣教史（Mission History）</strong>這一科問的是：福音是怎樣一步一步傳開的？維基有一條很長的宣教時間線，從使徒時代一直列到近代。"
               "本科只取五樣：<b>大使命、早期的傳揚、近代的差會、中國的宣教、宣教與詩歌</b>。宣教學見 D03.4，華人教會見 E02.1。</p>"),
        three=[("為什麼要學", "每一首宣教詩背後，都有人走過的路；知道宣教的大概，才聽得懂詩裡的「萬國」是指誰。"),
               ("學完你能做什麼", "能說出宣教時間線的幾個重要年份；能說出大使命出自哪裡；能說出一首站內宣教詩的作者；知道宣教史有不同的評價。"),
               ("這科不做什麼", "不替歷史人物與差會定論；不教宣教策略（見 D03.4）；不寫完整的宣教通史。")],
        who=[("小白", "先讀開場詩的第一行，想想「日月所照」是指多大的地方。"),
             ("教者", "用 3.2 的年份表，讓學員自己排一條宣教的時間軸。"),
             ("學者", "想核對，請看第 5 段與英維基各條目。")],
        f2=(("讀", "讀大使命"), ("排", "排時間軸"), ("看", "多方評價"), ("唱", "宣教的詩")),
        warn="宣教史涉及不同教會、不同文化的經驗，也有被批評之處；本頁只列維基的時間線事實，不作評價。",
        t32="宣教史五件事", r32intro="下表取自英維基的宣教時間線；<b>只取幾個年份</b>，不是完整的宣教通史。",
        tree=[("起點", ["大使命", "使徒時代"]), ("傳開", ["中世紀", "近代差會"]), ("華人", ["耶穌會", "新教"])],
        r31=[
            ["大使命<div class=\"en-s\">Great Commission</div>", "復活的耶穌吩咐門徒向萬國傳福音；出自太 28:16–20", "詩 67:3", "—", evc(1, [L_GC, B_PS67])],
            ["使徒時代<div class=\"en-s\">Apostolic age</div>", "維基時間線：約 47 年起，保羅開始第一次宣教旅程", "—", "—", evc(1, [L_TL])],
            ["近代差會<div class=\"en-s\">Missionary societies</div>", "維基：1792 年 William Carey 組織浸信會差會，前往印度", "—", "—", evc(1, [L_TL])],
            ["中國的宣教<div class=\"en-s\">Missions in China</div>", "維基：1582 年耶穌會開始；1807 年 Robert Morrison 在廣州設立差會", "—", "—", evc(1, [L_TL])],
            ["宣教與詩歌<div class=\"en-s\">Mission &amp; hymns</div>", "站內〈日月所照萬國萬方〉是 Watts 的詩；詩的主題與宣教的連結屬詮釋", "啟 7:9", "日月所照萬國萬方", evc(2, [B_REV7, L_WATTS], "詮釋")],
        ],
        r32=[
            ["使徒時代", "維基時間線：約 33 年大使命與五旬節；約 47 年保羅開始第一次宣教旅程", "—", "—", evc(1, [L_TL, L_GC], "可核對")],
            ["早期傳揚", "維基：約 112 年 Pliny 報告基督教在 Bithynia 迅速增長；約 150 年福音到達葡萄牙與摩洛哥", "—", "—", evc(1, [L_TL], "可核對")],
            ["耶穌會", "維基：1542 年 Francis Xavier 到達果阿；1549 年到日本；1582 年 Ricci 等開始在中國", "—", "—", evc(1, [L_TL], "可核對")],
            ["摩拉維亞弟兄會", "維基：約 1731–1733 年，從 Herrnhut 開始宣教，先到加勒比海與格陵蘭", "—", "—", evc(1, [L_TL], "可核對")],
            ["近代新教", "維基：1792 年 Carey 組織浸信會差會；1807 年 Morrison 在廣州設立差會", "—", "—", evc(1, [L_TL], "可核對")],
        ],
        bound_h="不作裁決：", bound_t="宣教與殖民、文化的關係，歷來有不同評價；本頁只列維基時間線的事實，不替任何人或差會定論。",
        cards=[
            dict(zh="日月所照萬國萬方", en="Jesus Shall Reign Where'er the Sun", id="hymn_most_0054", rows=[
                ("詞", "Isaac Watts（本站詩庫）；維基說他被稱為「英語聖詩之父」，約有 750 首詩"),
                ("曲", "DUKE STREET（本站詩庫）"),
                ("別名", "站內稱「耶稣普治歌」"),
                ("狀態", "這首詩暫無可核對的專條")],
                ver=vf("作者") + "：見 " + L_WATTS + "；<span class=\"ev l3\">待查證</span> 詩的寫作背景與詩文。",
                note="這首詩本身暫未核實；以上只列本站詩庫與維基〈Isaac Watts〉的資料。"),
            dict(zh="萬方團契", en="In Christ There Is No East or West", id="hymn_most_0066", rows=[
                ("詞", "John Oxenham（本站詩庫）"),
                ("曲", "McKEE（本站詩庫）；編曲者見詩庫"),
                ("題目", "標題的「東與西」與宣教、教會合一有關（詮釋）"),
                ("狀態", "這首詩暫無可核對的專條")],
                ver=vf("詩的歷史") + "：<span class=\"ev l3\">待查證</span>",
                note="本站只列詩庫資料；詩的寫作背景暫未核實，亦不採用未經核實的說法。"),
        ],
        t41="站內兩首：與萬國有關的詩",
        r41=[["日月所照萬國萬方（0054）", "標題與詩 67:3 的「列邦」「萬民」主題相近（詮釋）", "作者 Watts；詩本身待查", evc(3, [L_WATTS], "待查證")],
             ["萬方團契（0066）", "標題提到「東與西」；主題與啟 7:9 的「各國各族」相近（詮釋）", "詩庫資料；詩本身待查", evc(3, [], "待查證")]],
        obs=[("宣教早已開始。", "維基時間線把大使命與五旬節列在約 33 年，保羅的旅程約 47 年。", "l1"),
             ("近代差會是有組織的。", "維基說 1792 年 Carey 組織浸信會差會；1807 年 Morrison 在廣州設立差會。", "l1"),
             ("詩把「萬民」唱出來。", "把兩首詩連到詩 67:3 與啟 7:9 的主題，是教學上的連結，不是維基的記載。", "l2")],
        l1="Timeline of Christian missions、Great Commission、Isaac Watts、Missiology（英維基）；詩 67:3、啟 7:9（和合本）。",
        l2="「詩把萬民唱出來」等教學說明；詩與宣教的對應。",
        l3="兩首詩的寫作背景與詩文；宣教與殖民、文化關係的評價；影片；教學的課時安排。",
        internal=[("E01-1-church-history.html", "E01.1 教會歷史（站內）"), ("D03-4-missiology.html", "D03.4 宣教學（站內）"),
                  ("E02-1-chinese-church-chinese-hymnody.html", "E02.1 華人教會與華人詩歌（站內）"), ("../prisms/prism_07_history.html", "十五看法 · 07 歷史（站內）"),
                  ("../prisms/prism_10_mission.html", "十五看法 · 10 宣教（站內）"), ("../yt_library.html", "聖詩影音庫（站內）")],
        wiki=[("Timeline of Christian missions", "History_of_Christian_missions"), ("Great Commission", "Great_Commission"),
              ("Isaac Watts", "Isaac_Watts"), ("Missiology", "Missiology")],
        card_name="宣教時間軸卡（可列印）",
        terms=["宣教 · Mission", "大使命 · Great Commission", "差會 · Mission society", "耶穌會 · Jesuits", "摩拉維亞 · Moravian", "浸信會 · Baptist",
               "使徒 · Apostle", "福音 · Gospel", "萬國 · All nations", "時間線 · Timeline"],
        bounds=["尚未有已核實的影片；請自行搜尋判斷。",
                "宣教與殖民、文化關係的評價，本站不作裁決。",
                '<span class="pending">待核</span> 兩首詩的寫作背景與詩文。'],
        f6=(("排", "練習 A：排時間軸"), ("玩", "配對小遊戲"), ("說", "練習 B：討論"), ("備", "練習 C：備課")),
        ex=(("① 練習 A：排時間軸 · 5 分鐘 · 個人", "從 3.2 選三個年份，排成一條時間軸，再寫一句：這三件事之間有什麼關係？", "我的時間軸……"),
            ("② 配對小遊戲：這句話說的是什麼？", "答案取自 3.2 與維基宣教時間線（第一層「可核對」）。"),
            ("③ 練習 B：小組討論 · 10 分鐘 · 小組", "你所在教會的福音，是怎樣傳到你那裡的？（討論，沒有標準答案）", "我們的討論記錄……"),
            ("④ 練習 C：備課 · 20 分鐘 · 教者", "設計一個 15 分鐘活動：用 3.2 的年份與《日月所照萬國萬方》，帶學員說說「萬國」。結尾說明：宣教史的評價不一，本站不作裁決。"),
            '<a href="D03-4-missiology.html">打開 D03.4 宣教學 →</a>',
            [("E01-5-social-history.html", "同門 · 下一科", "E01.5 社會史", "社會的背景"),
             ("D03-4-missiology.html", "跨門 · 教會", "D03.4 宣教學", "宣教的學問"),
             ("E02-1-chinese-church-chinese-hymnody.html", "同門 · 延伸", "E02.1 華人教會與華人詩歌", "華人教會的詩")]),
        qa=[("維基時間線說保羅約何時開始第一次宣教旅程？", "約 47 年。"), ("1792 年 Carey 組織了什麼？", "浸信會差會。"),
            ("1807 年 Morrison 在哪裡設立差會？", "廣州。"), ("〈日月所照萬國萬方〉的作者是誰？", "Isaac Watts。")],
        pairs=[("保羅開始第一次宣教旅程（約）", "47 年"), ("Carey 組織浸信會差會的年份", "1792"), ("Morrison 設立差會的城市", "廣州"),
               ("Xavier 到達果阿的年份", "1542"), ("〈日月所照萬國萬方〉的作者", "Isaac Watts")],
    )
    return mk(S)
