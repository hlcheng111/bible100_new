# -*- coding: utf-8 -*-
from pagekit import *
from mini import mk

FILE = "E02-6-ethnomusicology.html"

L_ETHNO = W("英維基 Ethnomusicology", "Ethnomusicology")
L_FIELD = W("英維基 Field research", "Fieldwork")
L_PART = W("英維基 Participant observation", "Participant_observation")
L_WORLD = W("英維基 World music", "World_music")
L_LOMAX = W("英維基 Alan Lomax", "Alan_Lomax")
L_PENTA = W("英維基 Pentatonic scale", "Pentatonic_scale")
L_SPIR = W("英維基 Spirituals", "Spirituals")
L_WYT = W("英維基 Were You There", "Were_You_There")
L_WONDER = W("英維基 What Wondrous Love Is This", "What_Wondrous_Love_Is_This")
B_PS869 = bib("詩 86:9", "Psalm 86:9")


def build():
    S = dict(
        code="E02.6", door="LIFE", zh="民族音樂學", en="Ethnomusicology", type="LIFE 歷史文化型", typezh="歷史文化型",
        lens="看法 05 曲調 · 07 歷史", route="站內路線：各地教會（待編號）",
        lead="每個民族都有自己的歌，民族音樂學學習怎樣聆聽、記錄、尊重這些歌。這一科只講五樣：民族音樂學、田野調查、參與觀察、世界音樂、萬民敬拜；再用站內兩首詩，看看民間歌曲怎樣進入聖詩。",
        hook="我們唱「你在那裡」的時候，維基說，這首非裔美國人靈歌可能是十九世紀被奴役的人所作，1899 年才首次出版。",
        w1=("Were you there when they crucified my Lord", "站內詩頁題為「主捨命十架時，你在那裡」，曲 WERE YOU THERE（本站詩庫）。這首靈歌的歌詞屬公有領域，只引首句。"),
        yt="ethnomusicology+fieldwork+hymn+folk+music+church", ytname="民族音樂學與聖詩",
        w3=("主啊，你所造的萬民都要來敬拜你；他們也要榮耀你的名。", "詩 86:9", B_PS869),
        w4=("Ethnomusicology is the multidisciplinary study of music in its cultural context.",
            "民族音樂學，是在文化脈絡中研究音樂的跨學科領域。", L_ETHNO), w4name="民族音樂學",
        nb=[("E02.1 華人詩歌", "華人", "E02-1-chinese-church-chinese-hymnody.html"), ("E02.2 亞洲教會", "亞洲", "E02-2-asian-churches.html"),
            ("E02.3 非洲教會", "非洲", "E02-3-african-churches.html"), ("E02.7 文化神學", "文化神學", "E02-7-theology-of-culture.html"),
            ("A06.2 民族音樂學（音樂）", "音樂視角", "A06-2-ethnomusicology.html"), ("E01.3 音樂史", "音樂史", "E01-3-music-history.html")],
        center="你在這裡 · 民族音樂學", caption="民族音樂學在各地教會區：旁邊是華人詩歌、亞洲教會、非洲教會，也連到文化神學、音樂視角的民族音樂學與音樂史。方塊都可以點。",
        intro=("<p><strong>民族音樂學（Ethnomusicology）</strong>這一科問的是：怎樣在文化脈絡中聆聽並記錄別人的歌？"
               "詩 86:9 說：「主啊，你所造的萬民都要來敬拜你」。本科只取五樣：<b>民族音樂學、田野調查、參與觀察、世界音樂、萬民敬拜</b>。文化神學見 E02.7，音樂視角見 A06.2。</p>"),
        three=[("為什麼要學", "每個民族的歌都有它的故事；不先聆聽，就容易以自己的標準評判別人的敬拜。"),
               ("學完你能做什麼", "能說出民族音樂學與田野調查的基本意思；能說出為什麼要尊重在地的歌；能舉出兩首由民間歌曲進入聖詩的例子。"),
               ("這科不做什麼", "不替任何民族的音樂下定論；不把某一種音樂當成標準；不教田野調查的操作細節。")],
        who=[("小白", "先聽一首你不熟悉的民族的歌，記下你的第一個感受。"),
             ("教者", "用 4.1 的兩首詩，讓學員說說「這首詩的來源，與一般聖詩有什麼不同」。"),
             ("學者", "想核對，請看第 5 段與英維基各條目。")],
        f2=(("聽", "先聆聽"), ("記", "記下來"), ("問", "問故事"), ("敬", "存敬意")),
        warn="音樂與文化的關係複雜，本頁只列維基的基本事實與經文，不評價任何民族的音樂，也不替任何教會定論。",
        t32="民族音樂學五件事", r32intro="下表取自英維基與經文；<b>只取最基本的事實</b>，不是田野調查手冊。",
        tree=[("學科", ["民族音樂學", "世界音樂"]), ("方法", ["田野", "參與"]), ("詩例", ["靈歌", "民謠"])],
        r31=[
            ["民族音樂學<div class=\"en-s\">Ethnomusicology</div>", "維基：在文化脈絡中研究音樂的跨學科領域；最初關注非西方音樂，後來擴展到所有音樂", "詩 86:9", "主捨命十架時，你在那裡", evc(1, [L_ETHNO, B_PS869])],
            ["田野調查<div class=\"en-s\">Field research</div>", "維基：在實驗室、圖書館以外的環境收集原始資料，如訪談與直接觀察", "—", "—", evc(1, [L_FIELD])],
            ["參與觀察<div class=\"en-s\">Participant observation</div>", "維基：透過深入參與，對一個群體及其做法取得貼近而熟悉的認識", "—", "—", evc(1, [L_PART])],
            ["世界音樂<div class=\"en-s\">World music</div>", "維基：主要來自非英語國家的音樂風格；定義寬泛，也有不同說法", "—", "—", evc(1, [L_WORLD])],
            ["萬民敬拜", "詩 86:9：主所造的萬民都要來敬拜祢，也要榮耀祢的名", "詩 86:9", "—", evc(1, [B_PS869])],
        ],
        r32=[
            ["Alan Lomax", "維基：美國民族音樂學家，以大量民間音樂的田野錄音聞名，對保存民間音樂傳統有重要作用", "—", "—", evc(1, [L_LOMAX], "可核對")],
            ["五聲音階<div class=\"en-s\">Pentatonic scale</div>", "維基：每八度有五個音的音階；許多古代文明各自獨立發展出來，至今仍在多種音樂風格中使用", "—", "—", evc(1, [L_PENTA], "可核對")],
            ["靈歌<div class=\"en-s\">Spirituals</div>", "維基：與非裔美國人相關的基督教音樂類型", "—", "主捨命十架時，你在那裡", evc(1, [L_SPIR], "可核對")],
            ["「奇妙大愛」的來歷", "維基：美國南方的基督教民謠聖詩；詞約 1811 年首次出版；曲大多認為源自英國民謠", "—", "奇妙大愛", evc(1, [L_WONDER], "可核對")],
            ["各地教會詩歌的田野記錄", "各地教會自己的詩歌是否已被記錄與保存，各有不同；本頁沒有可核對的專條", "—", "—", evc(3, [], "待查證")],
        ],
        bound_h="界線：", bound_t="各民族的音樂有各自的脈絡，本頁不評價任何音樂；各地教會詩歌的田野記錄暫無可核對的專條，標為待查證。",
        cards=[
            dict(zh="主捨命十架時，你在那裡", en="Were You There (When They Crucified My Lord)", id="hymn_most_0176", rows=[
                ("題目", "Were You There（本站詩庫題中文「主捨命十架時，你在那裡」）"),
                ("類型", "維基：非裔美國人靈歌，可能由十九世紀被奴役的非裔美國人所作"),
                ("出版", "維基：1899 年首次出版於《Old Plantation Hymns》"),
                ("影響", "維基：1940 年收入聖公會詩本，是第一首被收入美國主要詩本的靈歌")],
                ver=vf("來歷") + "：見 " + L_WYT + "、" + L_SPIR + "。",
                note="維基說，這首歌在出版之前已有文字記載；教學時請以尊重的態度對待靈歌背後的歷史。"),
            dict(zh="奇妙大愛", en="What Wondrous Love Is This", id="hymn_most_0042", rows=[
                ("題目", "What Wondrous Love Is This（本站詩庫題中文「奇妙大愛」）"),
                ("類型", "維基：美國南方的基督教民謠聖詩"),
                ("出版", "維基：詞約 1811 年首次出版，當時屬第二次大覺醒運動"),
                ("曲", "維基：曲調源自一首流行的英國民謠；與本站詩庫的 WONDROUS LOVE 一致")],
                ver=vf("來歷") + "：見 " + L_WONDER + "。",
                note="維基說，早期版本的作者多為匿名；這是民間歌曲進入聖詩的例子。"),
        ],
        t41="站內兩首：民間歌曲進入聖詩",
        r41=[["主捨命十架時，你在那裡（0176）", "非裔美國人靈歌", "維基：1899 年首次出版", evc(1, [L_WYT])],
             ["奇妙大愛（0042）", "美國南方的民謠聖詩", "維基：約 1811 年；曲源自英國民謠", evc(1, [L_WONDER])]],
        obs=[("民族音樂學是在文化脈絡中研究音樂。", "維基說，民族音樂學最初關注非西方音樂，後來擴展到所有音樂。", "l1"),
             ("田野調查要走出圖書館。", "維基說，田野調查是在實驗室、圖書館以外收集資料。", "l1"),
             ("先聆聽，再評論。", "把民族音樂學連到聖詩的態度，是教學上的詮釋。", "l2")],
        l1="Ethnomusicology、Field research、Participant observation、World music、Alan Lomax、Pentatonic scale、Spirituals、Were You There、What Wondrous Love Is This（英維基）；詩 86:9（和合本）。",
        l2="「先聆聽，再評論」等教學說明；詩與民族音樂學的對應。",
        l3="各地教會詩歌的田野記錄；影片；個別民族音樂的詳細介紹。",
        internal=[("E02-1-chinese-church-chinese-hymnody.html", "E02.1 華人詩歌（站內）"), ("E02-7-theology-of-culture.html", "E02.7 文化神學（站內）"),
                  ("A06-2-ethnomusicology.html", "A06.2 民族音樂學（站內）"), ("../prisms/prism_05_tune.html", "十五看法 · 05 曲調（站內）"),
                  ("../prisms/prism_07_history.html", "十五看法 · 07 歷史（站內）"), ("../yt_library.html", "聖詩影音庫（站內）")],
        wiki=[("Ethnomusicology", "Ethnomusicology"), ("Field research", "Fieldwork"), ("Participant observation", "Participant_observation"), ("World music", "World_music"), ("Alan Lomax", "Alan_Lomax"), ("Pentatonic scale", "Pentatonic_scale"), ("Spirituals", "Spirituals"), ("Were You There", "Were_You_There")],
        card_name="民族音樂學檢視卡（可列印）",
        terms=["民族音樂學 · Ethnomusicology", "田野調查 · Fieldwork", "參與觀察 · Participant observation", "世界音樂 · World music", "五聲音階 · Pentatonic", "靈歌 · Spirituals",
               "民謠 · Folk song", "保存 · Preservation", "聆聽 · Listening", "脈絡 · Context"],
        bounds=["尚未有已核實的影片；請自行搜尋判斷。",
                "各民族音樂有各自的脈絡，本頁不評價任何音樂。",
                '<span class="pending">待核</span> 各地教會詩歌的田野記錄。'],
        f6=(("想", "練習 A：回想"), ("玩", "配對小遊戲"), ("說", "練習 B：討論"), ("備", "練習 C：備課")),
        ex=(("① 練習 A：回想 · 5 分鐘 · 個人", "聽一首你不熟悉的民族的歌，寫下一個你注意到的特點，以及一個你想問的問題。", "我的一句話……"),
            ("② 配對小遊戲：這句話說的是什麼？", "答案取自 3.2 與維基 Ethnomusicology、Field research、World music（第一層「可核對」）。"),
            ("③ 練習 B：小組討論 · 10 分鐘 · 小組", "我們教會有沒有自己的歌？有沒有人記錄過？（討論，沒有標準答案）", "我們的討論記錄……"),
            ("④ 練習 C：備課 · 20 分鐘 · 教者", "設計一個 15 分鐘活動：請學員帶一首長輩會唱的歌，說說它的來源。結尾說明：以尊重的態度聆聽。"),
            '<a href="E02-7-theology-of-culture.html">打開 E02.7 文化神學 →</a>',
            [("E02-7-theology-of-culture.html", "同區 · 下一科", "E02.7 文化神學", "文化神學"),
             ("E02-5-european-american-traditions.html", "同區 · 前科", "E02.5 歐美傳統", "歐美"),
             ("A06-2-ethnomusicology.html", "延伸", "A06.2 民族音樂學", "音樂視角")]),
        qa=[("民族音樂學是什麼？", "在文化脈絡中研究音樂的跨學科領域。"), ("田野調查是什麼？", "在實驗室、圖書館以外收集原始資料。"),
            ("0176 何時首次出版？", "1899 年。"), ("本頁評價任何音樂嗎？", "不評價。")],
        pairs=[("在文化脈絡中研究音樂", "民族音樂學"), ("在圖書館以外收集資料", "田野調查"), ("貼近群體取得認識", "參與觀察"),
               ("每八度五個音", "五聲音階"), ("1899 年首次出版的靈歌", "你在那裡")],
    )
    return mk(S)
