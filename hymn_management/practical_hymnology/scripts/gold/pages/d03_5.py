# -*- coding: utf-8 -*-
from pagekit import *
from mini import mk

FILE = "D03-5-cross-cultural-mission.html"

L_GC = W("英維基 Great Commission", "Great_Commission")
L_MISSIO = W("英維基 Missiology", "Missiology")
L_UPG = W("英維基 Unreached people group", "Unreached_people_group")
L_INCULT = W("英維基 Inculturation", "Inculturation")
L_CAREY = W("英維基 William Carey (missionary)", "William_Carey_(missionary)")
L_LIFT = W("英維基 Lift High the Cross", "Lift_High_the_Cross")
L_WATTS = W("英維基 Isaac Watts", "Isaac_Watts")
B_REV79 = bib("啟 7:9", "Revelation 7:9")


def build():
    S = dict(
        code="D03.5", door="WORSHIP", zh="跨文化宣教", en="Cross-Cultural Mission", type="WORSHIP 教會禮儀型", typezh="教會禮儀型",
        lens="看法 10 宣教 · 11 翻譯", route="站內路線：福音與宣教（待編號）",
        lead="宣教是把福音帶到另一種語言與文化中。這一科只講五樣：大使命、宣教學、未得之民、本地化、各國各族的敬拜；再用站內兩首詩，看看詩歌與宣教的關係。",
        hook="我們唱「高舉十架」的時候，維基說，這首詩是 1887 年為英國的福音傳播會而寫的。",
        w1=("Lift high the cross", "站內詩頁題為「高舉十架」，曲 CRUCIFER（本站詩庫）。Kitchin 為十九世紀英國教長，詩的原文為公有領域，只引首句。"),
        yt="cross+cultural+mission+hymn+world+church+worship", ytname="宣教與詩歌",
        w3=("此後我觀看，見有許多的人，沒有人能數過來，是從各國、各族、各民、各方來的，站在寶座和羔羊面前。", "啟 7:9", B_REV79),
        w4=("In Christianity, the Great Commission is the instruction of the resurrected Jesus Christ to his disciples to spread the gospel to all the nations of the world.",
            "大使命，是復活的耶穌吩咐門徒，把福音傳給世上萬民。", L_GC), w4name="大使命",
        nb=[("D03.4 宣教學", "宣教", "D03-4-missiology.html"), ("D03.6 本土詩歌與翻譯", "本土聖詩", "D03-6-indigenous-hymnody-translation.html"),
            ("B03.1 詩歌翻譯", "翻譯", "B03-1-hymn-translation.html"), ("B03.3 跨文化傳播", "跨文化", "B03-3-cross-cultural-communication.html"),
            ("E01.4 宣教史", "宣教史", "E01-4-mission-history.html"), ("E02.7 文化神學", "文化神學", "E02-7-theology-of-culture.html")],
        center="你在這裡 · 跨文化宣教", caption="跨文化宣教在教會門的福音區：旁邊是宣教學、本土聖詩與翻譯，也連到聖詩翻譯、跨文化傳播、宣教史與文化神學。方塊都可以點。",
        intro=("<p><strong>跨文化宣教（Cross-Cultural Mission）</strong>這一科問的是：福音走到另一種文化時，詩歌扮演什麼角色？"
               "啟 7:9 說，將來有「從各國、各族、各民、各方來的」人站在寶座前。本科只取五樣：<b>大使命、宣教學、未得之民、本地化、各國各族</b>。宣教學見 D03.4，翻譯見 B03.1。</p>"),
        three=[("為什麼要學", "宣教不只是「把我們的帶過去」，也要學習聆聽另一種文化；詩歌是最容易被接受、也最容易被誤解的一環。"),
               ("學完你能做什麼", "能說出大使命與宣教學的基本意思；能說出什麼是未得之民與本地化；能舉出兩首與宣教有關的詩。"),
               ("這科不做什麼", "不替任何差會或國家下定論；不評價宣教的功過；不把宣教等同於任何一種文化。")],
        who=[("小白", "先想一位你認識的宣教士，記下他去了哪裡。"),
             ("教者", "用 4.1 的兩首詩，讓學員說說「這首詩怎樣談到萬國」。"),
             ("學者", "想核對，請看第 5 段與英維基各條目。")],
        f2=(("差", "被差遣"), ("學", "學文化"), ("傳", "傳福音"), ("唱", "唱新歌")),
        warn="宣教歷史與評價複雜，本頁只列維基的基本事實與經文，不評價任何差會或宣教方式，也不涉及個別國家的現況。",
        t32="跨文化宣教五件事", r32intro="下表取自英維基與經文；<b>只取最基本的事實</b>，不是宣教學教材。",
        tree=[("宣教", ["大使命", "宣教學"]), ("對象", ["未得之民", "本地化"]), ("詩例", ["十架", "萬國"])],
        r31=[
            ["大使命<div class=\"en-s\">Great Commission</div>", "維基：復活的耶穌吩咐門徒把福音傳給萬民，經文見馬太福音 28:16–20", "啟 7:9", "高舉十架", evc(1, [L_GC, B_REV79])],
            ["宣教學<div class=\"en-s\">Missiology</div>", "維基：對基督教宣教歷史與方法的學術研究，19 世紀起發展為學科", "—", "—", evc(1, [L_MISSIO])],
            ["未得之民<div class=\"en-s\">Unreached people group</div>", "維基：沒有本地、自行擴展的基督教會運動的族群", "—", "—", evc(1, [L_UPG])],
            ["本地化<div class=\"en-s\">Inculturation</div>", "維基：基督教教導與實踐適應各種文化；新教常稱為「處境神學」", "—", "—", evc(1, [L_INCULT])],
            ["各國各族", "啟 7:9：從各國、各族、各民、各方來的人站在寶座和羔羊面前", "啟 7:9", "—", evc(1, [B_REV79])],
        ],
        r32=[
            ["William Carey", "維基：被稱為「現代宣教之父」；他的文章促成了浸信會差會的成立", "—", "—", evc(1, [L_CAREY], "可核對")],
            ["Carey 在印度", "維基：1793 年前往加爾各答，後來在賽蘭坡辦學校", "—", "—", evc(1, [L_CAREY], "可核對")],
            ["高舉十架", "維基：1887 年由 George Kitchin 為福音傳播會而寫；1916 年修訂", "—", "高舉十架", evc(1, [L_LIFT], "可核對")],
            ["日月所照萬國萬方", "維基：Watts 的詩，改寫自詩篇 72 篇", "—", "日月所照萬國萬方", evc(1, [L_WATTS], "可核對")],
            ["各地宣教詩歌的選用", "各地教會如何選用、翻譯宣教詩歌，各有不同；本頁沒有可核對的專條", "—", "—", evc(3, [], "待查證")],
        ],
        bound_h="界線：", bound_t="宣教歷史複雜，本頁不評價任何差會；各地宣教詩歌的選用暫無可核對的專條，標為待查證。",
        cards=[
            dict(zh="高舉十架", en="Lift High the Cross", id="hymn_most_0065", rows=[
                ("題目", "Lift High the Cross（本站詩庫題中文「高舉十架」）"),
                ("詞", "George W. Kitchin，1887 年寫成，1916 年由 Michael R. Newbolt 修訂（維基）"),
                ("背景", "維基：為福音傳播會而寫，在溫徹斯特座堂首次演唱"),
                ("曲", "維基：1916 年配上 Sydney Nicholson 的 Crucifer；與本站詩庫一致")],
                ver=vf("來歷") + "：見 " + L_LIFT + "。",
                note="維基說，這首詩原是節日詩歌，後來常在大齋期、聖週與進堂、散會時使用；它與宣教的關連來自為福音傳播會而寫。"),
            dict(zh="日月所照萬國萬方", en="Jesus Shall Reign Where'er the Sun", id="hymn_most_0054", rows=[
                ("題目", "Jesus Shall Reign Where'er the Sun（本站詩庫題中文「日月所照萬國萬方」）"),
                ("詞", "Isaac Watts（1674–1748），英國公理會牧師與聖詩作者（維基）"),
                ("特色", "維基：這首詩根據詩篇 72 篇"),
                ("曲", "DUKE STREET（本站詩庫）")],
                ver=vf("作者與經文") + "：見 " + L_WATTS + "；<span class=\"ev l3\">待查證</span> 這首詩與宣教的歷史關係。",
                note="維基沒有這首詩單獨的條目；題目談到萬國萬方，可連到本科主題，是教學上的詮釋。"),
        ],
        t41="站內兩首：詩與萬國",
        r41=[["高舉十架（0065）", "為福音傳播會而寫", "維基：1887 年", evc(1, [L_LIFT])],
             ["日月所照萬國萬方（0054）", "題目談到萬國萬方（詩庫題目）", "維基：根據詩篇 72 篇", evc(1, [L_WATTS])]],
        obs=[("大使命是向萬民。", "維基說，復活的耶穌吩咐門徒把福音傳給萬民。", "l1"),
             ("本地化是適應文化。", "維基說，本地化是基督教教導與實踐適應各種文化。", "l1"),
             ("將來各國各族同敬拜。", "啟 7:9 的景象連到今天的多元敬拜，是教學上的詮釋。", "l2")],
        l1="Great Commission、Missiology、Unreached people group、Inculturation、William Carey (missionary)、Lift High the Cross、Isaac Watts（英維基）；啟 7:9（和合本）。",
        l2="「多元敬拜」等教學說明；詩與宣教的對應。",
        l3="各地宣教詩歌的選用；日月所照萬國萬方的詩史；影片；個別差會的做法與評價。",
        internal=[("D03-4-missiology.html", "D03.4 宣教學（站內）"), ("D03-6-indigenous-hymnody-translation.html", "D03.6 本土詩歌與翻譯（站內）"),
                  ("B03-1-hymn-translation.html", "B03.1 詩歌翻譯（站內）"), ("../prisms/prism_10_mission.html", "十五看法 · 10 宣教（站內）"),
                  ("../prisms/prism_11_translation.html", "十五看法 · 11 翻譯（站內）"), ("../yt_library.html", "聖詩影音庫（站內）")],
        wiki=[("Great Commission", "Great_Commission"), ("Missiology", "Missiology"), ("Unreached people group", "Unreached_people_group"), ("Inculturation", "Inculturation"), ("William Carey (missionary)", "William_Carey_(missionary)"), ("Lift High the Cross", "Lift_High_the_Cross"), ("Isaac Watts", "Isaac_Watts")],
        card_name="跨文化宣教檢視卡（可列印）",
        terms=["宣教 · Mission", "大使命 · Great Commission", "宣教學 · Missiology", "未得之民 · Unreached people group", "本地化 · Inculturation", "差會 · Mission society",
               "文化 · Culture", "萬國 · All nations", "翻譯 · Translation", "差遣 · Sending"],
        bounds=["尚未有已核實的影片；請自行搜尋判斷。",
                "宣教歷史複雜，本頁不評價任何差會或宣教方式。",
                '<span class="pending">待核</span> 各地宣教詩歌的選用。'],
        f6=(("想", "練習 A：回想"), ("玩", "配對小遊戲"), ("說", "練習 B：討論"), ("備", "練習 C：備課")),
        ex=(("① 練習 A：回想 · 5 分鐘 · 個人", "回想一位你認識的宣教士，寫下一件你想為他禱告的事。", "我的一句話……"),
            ("② 配對小遊戲：這句話說的是什麼？", "答案取自 3.2 與維基 Great Commission、Missiology、Inculturation（第一層「可核對」）。"),
            ("③ 練習 B：小組討論 · 10 分鐘 · 小組", "一首來自別的文化的詩歌，我們聽起來最陌生的是什麼？最能共鳴的又是什麼？（討論，沒有標準答案）", "我們的討論記錄……"),
            ("④ 練習 C：備課 · 20 分鐘 · 教者", "設計一個 15 分鐘活動：用啟 7:9 帶領學員為不同語言的人禱告，並唱一首與萬國有關的詩。結尾說明：不評價任何差會。"),
            '<a href="D03-6-indigenous-hymnody-translation.html">打開 D03.6 本土詩歌與翻譯 →</a>',
            [("D04-1-hymnal-editing.html", "下一區 · 聖詩本", "D04.1 詩集與詩歌本編輯", "出版"),
             ("D03-4-missiology.html", "同區 · 前科", "D03.4 宣教學", "宣教"),
             ("D03-6-indigenous-hymnody-translation.html", "延伸", "D03.6 本土詩歌與翻譯", "本土")]),
        qa=[("大使命是什麼？", "復活的耶穌吩咐門徒把福音傳給萬民。"), ("未得之民是什麼？", "沒有本地自行擴展的教會運動的族群。"),
            ("高舉十架為誰而寫？", "福音傳播會（維基）。"), ("本頁評價差會嗎？", "不評價。")],
        pairs=[("把福音傳給萬民", "大使命"), ("研究宣教的學科", "宣教學"), ("沒有本地教會運動的族群", "未得之民"),
               ("適應文化的做法", "本地化"), ("為福音傳播會而寫", "高舉十架")],
    )
    return mk(S)
