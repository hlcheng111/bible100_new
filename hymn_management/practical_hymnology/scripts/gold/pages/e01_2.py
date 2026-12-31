# -*- coding: utf-8 -*-
from pagekit import *
from mini import mk

FILE = "E01-2-world-history.html"

L_HC = W("英維基 History of Christianity", "History_of_Christianity")
L_EC = W("英維基 Early Christianity", "Early_Christianity")
L_REF = W("英維基 Reformation", "Protestant_Reformation")
L_HG = W("英維基 Holy God, We Praise Thy Name", "Holy_God,_We_Praise_Thy_Name")
L_MF = W("英維基 A Mighty Fortress Is Our God", "A_Mighty_Fortress_Is_Our_God")
L_NEU = W("英維基 Georg Neumark", "Georg_Neumark")
B_ACTS17 = bib("徒 17:26", "Acts 17:26")
B_GAL4 = bib("加 4:4", "Galatians 4:4")


def build():
    S = dict(
        code="E01.2", door="LIFE", zh="世界史", en="World History", type="LIFE 歷史文化型", typezh="歷史文化型",
        lens="看法 07 歷史 · 09 教會", route="站內路線：教會歷史（待編號）",
        lead="教會的歷史，是在世界的歷史中走過來的。這一科只講五樣：早期教會、君士坦丁與尼西亞、宗教改革、詩歌與時代、神掌管歷史；再用站內兩首詩，看看詩歌怎樣帶著時代的印記。",
        hook="我們唱「赞美真神」的時候，唱的是一首 1771 年的德文詩歌；維基說，它是 Ignaz Franz 對四世紀拉丁文〈Te Deum〉的意譯。",
        w1=("Holy God, we praise Thy name", "站內詩頁題為「赞美真神」，標為 Ignaz Franz（本站詩庫）。只引首句；英文由 Clarence A. Walworth 於 1858 年翻譯（維基），本站只引首句。"),
        yt="Holy+God+We+Praise+Thy+Name+hymn", ytname="Holy God, We Praise Thy Name",
        w3=("他從一本造出萬族的人，住在全地上，並且預先定準他們的年限和所住的疆界，", "徒 17:26", B_ACTS17),
        w4=("The history of Christianity begins with Jesus, an itinerant Jewish preacher and teacher, who was crucified in Jerusalem c. AD 30–33.",
            "基督教的歷史始於耶穌，一位四處遊歷的猶太傳道人與教師，約在主後 30–33 年於耶路撒冷被釘十字架。", L_HC), w4name="基督教歷史",
        nb=[("E01.1 教會歷史", "教會的足跡", "E01-1-church-history.html"), ("E01.3 音樂史", "音樂的足跡", "E01-3-music-history.html"),
            ("E01.4 宣教史", "福音的傳播", "E01-4-mission-history.html"), ("E01.5 社會史", "教會與社會", "E01-5-social-history.html"),
            ("E01.6 詩歌作為歷史資料", "詩歌是史料", "E01-6-hymns-as-historical-sources.html"), ("C03.2 教義史", "教義的發展", "C03-2-history-of-doctrine.html")],
        center="你在這裡 · 世界史", caption="世界史在人生門的歷史文化區：旁邊是教會歷史、音樂史、宣教史、社會史與詩歌作為史料，也連到信仰門的教義史。方塊都可以點。",
        intro=("<p><strong>世界史（World History）</strong>這一科問的是：教會與詩歌怎樣在世界歷史中走過來？維基說，基督教始於耶穌，後來傳遍世界，成為信徒最多的宗教；"
               "第四世紀，君士坦丁在 313 年頒佈米蘭敕令，使基督教合法。本科只取五樣：<b>早期教會、君士坦丁與尼西亞、宗教改革、詩歌與時代、神掌管歷史</b>。"
               "教會歷史見 E01.1，教義史見 C03.2。</p>"),
        three=[("為什麼要學", "每首詩都出自一個時代；知道時代，才懂詩為何這樣寫、這樣唱。"),
               ("學完你能做什麼", "能說出早期教會與尼西亞公會議的年代；能說出宗教改革的開端；能說出兩首站內詩的時代背景；能分辨「維基說」與「教學詮釋」。"),
               ("這科不做什麼", "不寫完整的世界史；不評論各宗派的歷史爭論；不替任何歷史事件作神學裁決。")],
        who=[("小白", "先讀開場詩的第一行，想想這首詩是哪個年代寫的。"),
             ("教者", "用 4.1 的兩首詩，讓學員把詩放到時間軸上。"),
             ("學者", "想核對，請看第 5 段與英維基各條目。")],
        f2=(("古", "古代教會"), ("改", "宗教改革"), ("詩", "詩與時代"), ("今", "今日的我們")),
        warn="歷史的解釋有不同看法；本頁只列維基的基本事實，不評各宗派的歷史爭論。",
        t32="世界史五件事", r32intro="下表取自英維基；<b>只取最基本的事實</b>，不是完整的教會史。",
        tree=[("古代", ["早期教會", "尼西亞"]), ("中世紀以後", ["宗教改革"]), ("詩歌", ["Te Deum", "Luther"])],
        r31=[
            ["基督教歷史<div class=\"en-s\">History of Christianity</div>", "始於耶穌；後來傳遍世界，成為世上最大的宗教", "加 4:4", "—", evc(1, [L_HC, B_GAL4])],
            ["早期教會<div class=\"en-s\">Early Christianity</div>", "維基：指到主後 325 年第一次尼西亞公會議為止的時期", "—", "—", evc(1, [L_EC])],
            ["宗教改革<div class=\"en-s\">Reformation</div>", "維基：通常以 1517 年 Luther 發表《九十五條論綱》為開端", "—", "—", evc(1, [L_REF])],
            ["赞美真神<div class=\"en-s\">Holy God, We Praise Thy Name</div>", "維基：Ignaz Franz 於 1771 年寫的德文詩，意譯四世紀的〈Te Deum〉", "—", "赞美真神", evc(1, [L_HG])],
            ["神掌管歷史<div class=\"en-s\">Providence</div>", "徒 17:26 說神定準萬族的年限與疆界；與歷史的連結是詮釋", "徒 17:26", "赞美真神", evc(2, [B_ACTS17], "詮釋")],
        ],
        r32=[
            ["耶穌與早期教會", "維基：耶穌約在主後 30–33 年被釘十字架；跟隨者宣告他復活；第三世紀信徒已逾百萬", "加 4:4", "—", evc(1, [L_HC, B_GAL4], "可核對")],
            ["君士坦丁與尼西亞", "維基：313 年米蘭敕令使基督教合法；325 年尼西亞信經", "—", "—", evc(1, [L_HC], "可核對")],
            ["早期教會的範圍", "維基：早期教會指到 325 年第一次尼西亞公會議為止的時期，包括使徒時代", "—", "—", evc(1, [L_EC], "可核對")],
            ["宗教改革", "維基：16 世紀歐洲的神學運動；通常以 1517 年 Luther 的《九十五條論綱》為開端", "—", "—", evc(1, [L_REF], "可核對")],
            ["〈A Mighty Fortress〉", "維基：〈A Mighty Fortress〉是 Luther 在 1527–1529 年間寫的詞與曲；至少被翻譯成英文七十次；首句意譯詩 46 篇", "—", "—", evc(1, [L_MF], "可核對")],
        ],
        bound_h="不作裁決：", bound_t="歷史事件的年代與解釋，學者有不同看法；宗派間對教會歷史也有不同的敘述；本頁只列維基的說明，不替任何一方定論。",
        cards=[
            dict(zh="赞美真神", en="Holy God, We Praise Thy Name", id="hymn_most_0147", rows=[
                ("詞", "Ignaz Franz 於 1771 年寫的德文詩〈Großer Gott, wir loben dich〉（維基）"),
                ("來源", "維基：是四世紀拉丁文〈Te Deum〉的意譯"),
                ("英譯", "維基：Clarence A. Walworth 於 1858 年翻譯"),
                ("用途", "維基：常作崇拜與重要場合的結束詩")],
                ver=vf("詩的歷史") + "：見 " + L_HG,
                note="維基只列詩的來歷與用法；各詩本的具體字句，請讀者自己對照。"),
            dict(zh="等候倚靠", en="If Thou but Suffer God to Guide Thee", id="hymn_most_0160", rows=[
                ("題目", "If Thou but Suffer God to Guide Thee（本站詩庫）"),
                ("作者", "Georg Neumark（本站詩庫標記）；維基：德國詩人與聖詩作曲者（1621–1681）"),
                ("曲", "NEUMARK（WER NUR DEN…）（本站詩庫）"),
                ("維基", "維基說 Neumark 的名詩〈Wer nur den lieben Gott läßt walten〉出現於 1641 年；與本站這首詩的對應，仍待核實")],
                ver=vf("作者背景") + "：見 " + L_NEU + "；<span class=\"ev l3\">待查證</span> 本站這首詩與德文詩的對應。",
                note="本站詩庫標示的曲名與維基所述的德文詩同名；英文詩的翻譯者與年份暫未核實，也不採用未經核實的說法。"),
        ],
        t41="站內兩首：帶著時代印記的詩",
        r41=[["赞美真神（0147）", "意譯四世紀的〈Te Deum〉；有清楚的歷史", "維基：Franz 1771；Walworth 1858", evc(1, [L_HG])],
             ["等候倚靠（0160）", "作者是德國詩人；詩的對應待查", "維基：Neumark 的生平", evc(3, [L_NEU], "待查證")]],
        obs=[("一首詩可以跨越很多世紀。", "維基說〈赞美真神〉的德文詞寫於 1771 年，所意譯的〈Te Deum〉是四世紀的詩。", "l1"),
             ("改革時代也有詩歌。", "維基說 Luther 在 1527–1529 年間寫了〈A Mighty Fortress〉的詞與曲。", "l1"),
             ("神在歷史中。", "把徒 17:26 連到歷史的解釋，是教學上的連結，不是維基的記載。", "l2")],
        l1="History of Christianity、Early Christianity、Reformation、Holy God We Praise Thy Name、A Mighty Fortress Is Our God、Georg Neumark（英維基）；徒 17:26、加 4:4（和合本）。",
        l2="「神在歷史中」等教學說明；詩與時代的對應。",
        l3="〈等候倚靠〉英文詩的翻譯者與年份；各宗派的歷史敘述；影片；教學的課時安排。",
        internal=[("E01-1-church-history.html", "E01.1 教會歷史（站內）"), ("E01-3-music-history.html", "E01.3 音樂史（站內）"),
                  ("E01-6-hymns-as-historical-sources.html", "E01.6 詩歌作為歷史資料（站內）"), ("../prisms/prism_07_history.html", "十五看法 · 07 歷史（站內）"),
                  ("../prisms/prism_09_church.html", "十五看法 · 09 教會（站內）"), ("../yt_library.html", "聖詩影音庫（站內）")],
        wiki=[("History of Christianity", "History_of_Christianity"), ("Early Christianity", "Early_Christianity"), ("Reformation", "Protestant_Reformation"),
              ("Holy God, We Praise Thy Name", "Holy_God,_We_Praise_Thy_Name"), ("A Mighty Fortress Is Our God", "A_Mighty_Fortress_Is_Our_God")],
        card_name="世界史檢視卡（可列印）",
        terms=["早期教會 · Early Church", "尼西亞 · Nicaea", "米蘭敕令 · Edict of Milan", "宗教改革 · Reformation", "路德 · Luther", "九十五條論綱 · Ninety-five Theses",
               "感恩頌 · Te Deum", "時代 · Era", "傳統 · Tradition", "史料 · Source"],
        bounds=["尚未有已核實的影片；請自行搜尋判斷。",
                "歷史事件的解釋與各宗派的敘述，本站不作裁決。",
                '<span class="pending">待核</span> 〈等候倚靠〉英文詩的翻譯者與年份。'],
        f6=(("想", "練習 A：時間軸"), ("玩", "配對小遊戲"), ("說", "練習 B：討論"), ("備", "練習 C：備課")),
        ex=(("① 練習 A：時間軸 · 5 分鐘 · 個人", "畫一條時間軸，標出：30–33、313、325、1517，再把〈赞美真神〉的 1771 放上去。", "我的時間軸……"),
            ("② 配對小遊戲：這句話說的是什麼？", "答案取自 3.2 與維基 History of Christianity、Reformation（第一層「可核對」）。"),
            ("③ 練習 B：小組討論 · 10 分鐘 · 小組", "我們教會的詩歌，哪些來自古代，哪些來自改革以後？（討論，沒有標準答案）", "我們的討論記錄……"),
            ("④ 練習 C：備課 · 20 分鐘 · 教者", "設計一個 15 分鐘活動：用徒 17:26 與〈赞美真神〉，帶學員把詩放到歷史中。結尾說明：歷史的解釋有不同看法，本站不作裁決。"),
            '<a href="E01-1-church-history.html">打開 E01.1 教會歷史 →</a>',
            [("E01-3-music-history.html", "同區 · 下一科", "E01.3 音樂史", "音樂的足跡"),
             ("E01-1-church-history.html", "同區 · 前科", "E01.1 教會歷史", "教會的足跡"),
             ("E01-6-hymns-as-historical-sources.html", "同區 · 延伸", "E01.6 詩歌作為歷史資料", "詩歌是史料")]),
        qa=[("維基說米蘭敕令是哪一年？", "313 年。"), ("尼西亞信經是哪一年？", "325 年。"),
            ("宗教改革通常以哪一年為開端？", "1517 年。"), ("〈赞美真神〉的德文詞是誰寫的？", "Ignaz Franz。")],
        pairs=[("米蘭敕令的年份", "313"), ("尼西亞信經的年份", "325"), ("宗教改革的開端年份", "1517"),
               ("〈赞美真神〉德文詞的年份", "1771"), ("〈赞美真神〉意譯的四世紀詩", "Te Deum")],
    )
    return mk(S)
