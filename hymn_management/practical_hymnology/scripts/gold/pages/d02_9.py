# -*- coding: utf-8 -*-
from pagekit import *
from mini import mk

FILE = "D02-9-congregational-music-education.html"

L_CONG = W("英維基 Congregational singing", "Congregational_singing")
L_SOL = W("英維基 Solfège", "Solfège")
L_SHAPE = W("英維基 Shape note", "Shape_note")
L_LINING = W("英維基 Lining out", "Lining_out")
L_SIGHT = W("英維基 Sight-reading", "Sight-reading")
L_SH = W("英維基 Sacred Harp", "Sacred_Harp")
L_MEDU = W("英維基 Music education", "Music_education")
L_OLD = W("英維基 Old 100th", "Old_Hundredth")
L_MF = W("英維基 A Mighty Fortress Is Our God", "A_Mighty_Fortress_Is_Our_God")
B_PS477 = bib("詩 47:7", "Psalm 47:7")


def build():
    S = dict(
        code="D02.9", door="WORSHIP", zh="會眾音樂教育", en="Congregational Music Education", type="WORSHIP 教會禮儀型", typezh="教會禮儀型",
        lens="看法 13 教育 · 08 禮儀", route="站內路線：福音與宣教（待編號）",
        lead="會眾不是聽眾，而是歌唱的人。這一科只講五樣：會眾歌唱、用悟性歌頌、讀譜的輔助、形狀音符、逐句帶唱；再用站內兩首詩，看看會眾怎樣學會唱。",
        hook="我們唱「上主是我堅固堡壘」的時候，維基說，這首詩的詞與曲，都是改教家路德在 1527 至 1529 年間寫成的。",
        w1=("Ein feste Burg ist unser Gott", "站內詩頁題為「上主是我堅固堡壘」，曲 EIN' FESTE BURG（本站詩庫）。路德為十六世紀改教家，此句屬公有領域，只引首句（德文）。"),
        yt="congregational+singing+teaching+hymns+church+music+education", ytname="會眾歌唱的教導",
        w3=("因為神是全地的王；你們要用悟性歌頌他。", "詩 47:7", B_PS477),
        w4=("Congregational singing is the practice of the congregation participating in the music of a church.",
            "會眾歌唱，是會眾參與教會音樂的做法。", L_CONG), w4name="會眾歌唱",
        nb=[("D02.8 教會音樂行政", "行政", "D02-8-music-ministry-administration.html"), ("D02.6 領袖培訓", "培育", "D02-6-leadership-training.html"),
            ("D01.5 會眾參與", "崇拜中的參與", "D01-5-congregational-participation.html"), ("D01.4 領詩", "領唱", "D01-4-song-leading.html"),
            ("A01.1 讀譜", "讀譜", "A01-1-score-reading.html"), ("D01.3 詩歌選擇", "選詩", "D01-3-song-selection.html")],
        center="你在這裡 · 會眾音樂教育", caption="會眾音樂教育在教會門的事奉區：旁邊是行政、領袖培訓，也連到會眾參與、帶領會眾唱詩、識譜與選詩。方塊都可以點。",
        intro=("<p><strong>會眾音樂教育（Congregational Music Education）</strong>這一科問的是：怎樣幫助會眾學會唱、也唱得明白？"
               "詩 47:7 說：「你們要用悟性歌頌他」。本科只取五樣：<b>會眾歌唱、悟性、讀譜輔助、形狀音符、逐句帶唱</b>。會眾參與見 D01.5，識譜見 A01.1。</p>"),
        three=[("為什麼要學", "會眾不會唱，崇拜就容易變成聽詩班唱；會眾唱得明白，詩歌才成為全體的敬拜。"),
               ("學完你能做什麼", "能說出會眾歌唱的歷史由來；能說出幾種幫助會眾學唱的做法；能想出一個適合自己教會的小練習。"),
               ("這科不做什麼", "不替教會定教學課程；不評價任何會眾的程度；不推薦特定的教材。")],
        who=[("小白", "先留意下一次崇拜，會眾在哪一首詩唱得最大聲。"),
             ("教者", "用 4.1 的兩首詩，讓學員說說「這首詩怎樣教會眾唱」。"),
             ("學者", "想核對，請看第 5 段與英維基各條目。")],
        f2=(("聽", "聽示範"), ("跟", "跟著唱"), ("明", "明白意思"), ("唱", "自己唱")),
        warn="會眾教育的做法，各教會因會眾背景、年齡與傳統而不同；本頁只列維基的基本事實與經文，不替任何教會定教學課程。",
        t32="會眾音樂教育五件事", r32intro="下表取自英維基與經文；<b>只取最基本的事實</b>，不是教學教材。",
        tree=[("歌唱", ["會眾", "悟性"]), ("輔助", ["讀譜", "帶唱"]), ("詩例", ["改教", "詩篇"])],
        r31=[
            ["會眾歌唱<div class=\"en-s\">Congregational singing</div>", "維基：會眾參與教會的音樂；與只由詩班或領唱者唱相對；大致是宗教改革的產物", "詩 47:7", "上主是我堅固堡壘", evc(1, [L_CONG, B_PS477])],
            ["用悟性歌頌", "詩 47:7：因為神是全地的王，要用悟性歌頌他", "詩 47:7", "—", evc(1, [B_PS477])],
            ["唱名<div class=\"en-s\">Solfège</div>", "維基：教導聽覺技巧、音高與視唱時使用的輔助記憶法", "—", "—", evc(1, [L_SOL])],
            ["形狀音符<div class=\"en-s\">Shape note</div>", "維基：為方便會眾與社群歌唱而設計的記譜法，19 世紀成為美國歌唱學校的教學工具", "—", "—", evc(1, [L_SHAPE])],
            ["逐句帶唱<div class=\"en-s\">Lining out</div>", "維基：由領唱者一句一句帶唱的無伴奏唱法；1644 年威斯敏斯特會議為「會眾中許多人不能讀」的情況而提出", "—", "—", evc(1, [L_LINING])],
        ],
        r32=[
            ["視奏<div class=\"en-s\">Sight-reading</div>", "維基：讀並演奏、演唱自己沒看過、沒學過的樂譜", "—", "—", evc(1, [L_SIGHT], "可核對")],
            ["Sacred Harp", "維基：Sacred Harp 是 1844 年印行的形狀音符曲集；歌唱傳統源於 1770–1820 年間的歌唱學校", "—", "—", evc(1, [L_SH], "可核對")],
            ["音樂教育<div class=\"en-s\">Music education</div>", "維基：音樂教育是培養音樂教師的領域，也是研究音樂教與學的研究領域", "—", "—", evc(1, [L_MEDU], "可核對")],
            ["日內瓦詩篇與會眾歌唱", "維基：加爾文教導，以本地語言共同唱詩篇，是教會生活的基礎；Old 100th 曲調出自日內瓦詩篇", "—", "—", evc(1, [L_OLD], "可核對")],
            ["各教會會眾的識譜程度", "各教會會眾的識譜程度與學習需要不同；本頁沒有可核對的專條", "—", "—", evc(3, [], "待查證")],
        ],
        bound_h="界線：", bound_t="各教會的會眾背景不同，本頁不替任何教會定教學課程；會眾識譜程度暫無可核對的專條，標為待查證。",
        cards=[
            dict(zh="上主是我堅固堡壘", en="A Mighty Fortress Is Our God", id="hymn_most_0131", rows=[
                ("題目", "A Mighty Fortress Is Our God（本站詩庫題中文「上主是我堅固堡壘」）"),
                ("詞曲", "維基：路德於 1527–1529 年間寫成詞並作曲"),
                ("特色", "維基：被稱為「宗教改革的戰歌」；已有至少七十種英譯"),
                ("曲", "EIN' FESTE BURG（本站詩庫）")],
                ver=vf("來歷") + "：見 " + L_MF + "。",
                note="維基說，這首詩在路德宗傳統與更廣的新教中都廣為人知；曲調有力，常被用來教會眾齊唱，這是教學上的詮釋。"),
            dict(zh="稱謝歌", en="From All That Dwell Below the Skies", id="hymn_most_0106", rows=[
                ("題目", "From All That Dwell Below the Skies（本站詩庫題中文「稱謝歌」）"),
                ("詞", "Isaac Watts（本站詩庫）"),
                ("曲", "OLD HUNDREDTH（本站詩庫）；維基說這個曲調出自日內瓦詩篇"),
                ("狀態", "這首詩本身暫無可核對的專條")],
                ver=vf("曲調的來歷") + "：見 " + L_OLD + "；<span class=\"ev l3\">待查證</span> 這首詩的寫作背景。",
                note="維基說，Old 100th 是西方基督教傳統中最有名的旋律之一；這首詩的詞作背景本站暫未核實。"),
        ],
        t41="站內兩首：會眾怎樣學會唱",
        r41=[["上主是我堅固堡壘（0131）", "有力的曲調，利於齊唱（詮釋）", "維基：路德 1527–1529 年", evc(1, [L_MF])],
             ["稱謝歌（0106）", "配 Old Hundredth 曲調", "維基：曲調條目；詩本身待查", evc(1, [L_OLD])]],
        obs=[("會眾歌唱是改教的產物。", "維基說，會眾歌唱大致是宗教改革的發明；之前教會的歌唱多由專業者擔任。", "l1"),
             ("輔助工具是為了讓人能唱。", "維基說，形狀音符是為方便會眾歌唱而設計的。", "l1"),
             ("唱出悟性。", "把詩 47:7 連到會眾教育，是教學上的詮釋。", "l2")],
        l1="Congregational singing、Solfège、Shape note、Lining out、Sight-reading、Sacred Harp、Music education、Old 100th、A Mighty Fortress Is Our God（英維基）；詩 47:7（和合本）。",
        l2="「唱出悟性」等教學說明；詩與會眾教育的對應。",
        l3="各教會會眾的識譜程度；稱謝歌的詩史；影片；各教會的教學課程。",
        internal=[("D01-5-congregational-participation.html", "D01.5 會眾參與（站內）"), ("D01-4-song-leading.html", "D01.4 領詩（站內）"),
                  ("A01-1-score-reading.html", "A01.1 讀譜（站內）"), ("../prisms/prism_13_learning.html", "十五看法 · 13 教育（站內）"),
                  ("../prisms/prism_08_liturgy.html", "十五看法 · 08 禮儀（站內）"), ("../yt_library.html", "聖詩影音庫（站內）")],
        wiki=[("Congregational singing", "Congregational_singing"), ("Solfège", "Solfège"), ("Shape note", "Shape_note"), ("Lining out", "Lining_out"), ("Sacred Harp", "Sacred_Harp"), ("Music education", "Music_education"), ("Old 100th", "Old_Hundredth")],
        card_name="會眾音樂教育檢視卡（可列印）",
        terms=["會眾歌唱 · Congregational singing", "唱名 · Solfège", "形狀音符 · Shape note", "逐句帶唱 · Lining out", "視奏 · Sight-reading", "音樂教育 · Music education",
               "悟性 · Understanding", "齊唱 · Unison", "示範 · Model", "學唱 · Learning to sing"],
        bounds=["尚未有已核實的影片；請自行搜尋判斷。",
                "各教會的教學做法不同，本頁不替任何教會定論。",
                '<span class="pending">待核</span> 會眾識譜程度與學習需要。'],
        f6=(("想", "練習 A：回想"), ("玩", "配對小遊戲"), ("說", "練習 B：討論"), ("備", "練習 C：備課")),
        ex=(("① 練習 A：回想 · 5 分鐘 · 個人", "回想你怎樣學會第一首聖詩，寫下是誰、用什麼方法教你。", "我的一句話……"),
            ("② 配對小遊戲：這句話說的是什麼？", "答案取自 3.2 與維基 Congregational singing、Shape note、Lining out（第一層「可核對」）。"),
            ("③ 練習 B：小組討論 · 10 分鐘 · 小組", "我們教會有哪些人最需要幫助才能唱得安心？可以用哪一種方法？（討論，沒有標準答案）", "我們的討論記錄……"),
            ("④ 練習 C：備課 · 20 分鐘 · 教者", "設計一個 15 分鐘活動：用「逐句帶唱」教會眾學一首新詩。結尾說明：各教會做法不同。"),
            '<a href="D01-5-congregational-participation.html">打開 D01.5 會眾參與 →</a>',
            [("D03-1-gospel-songs.html", "下一區 · 福音", "D03.1 福音詩歌", "福音"),
             ("D02-8-music-ministry-administration.html", "同區 · 前科", "D02.8 教會音樂行政", "行政"),
             ("D01-5-congregational-participation.html", "延伸", "D01.5 會眾參與", "參與")]),
        qa=[("會眾歌唱起源於何時？", "維基說，大致是宗教改革的發明。"), ("形狀音符為什麼設計？", "為方便會眾與社群歌唱。"),
            ("逐句帶唱是什麼？", "領唱者一句一句帶唱的唱法。"), ("本頁替教會定課程嗎？", "不定。")],
        pairs=[("會眾參與教會音樂", "會眾歌唱"), ("教聽覺與視唱的記憶法", "唱名"), ("為會眾設計的記譜法", "形狀音符"),
               ("領唱者一句一句帶唱", "逐句帶唱"), ("用悟性歌頌", "詩 47:7")],
    )
    return mk(S)
