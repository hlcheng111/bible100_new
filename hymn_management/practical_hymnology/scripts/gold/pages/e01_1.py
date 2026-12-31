# -*- coding: utf-8 -*-
from pagekit import *

FILE = "E01-1-church-history.html"

L_HIST = W("英維基 History of Christianity", "History_of_Christianity")
L_EARLY = W("英維基 Early Christianity", "Early_Christianity")
L_REF = W("英維基 Reformation", "Protestant_Reformation")
L_SAINTS = W("英維基 For All the Saints", "For_All_the_Saints")
L_FABER = W("英維基 Frederick William Faber", "Frederick_William_Faber")
L_HOW = W("英維基 William Walsham How", "William_Walsham_How")
B_HEB12 = bib("來 12:1", "Hebrews 12:1")
B_HEB13 = bib("來 13:7", "Hebrews 13:7")
B_ACTS11 = bib("徒 11:26", "Acts 11:26")


def build():
    p = dict(code="E01.1", door="LIFE", zh="教會史", en="Church History", type_label="LIFE 歷史文化型",
             lens_badge="看法 07 歷史 · 09 教會", route_badge="站內路線：教會歷史（待編號）")
    p["lead"] = ("教會走過兩千年，詩歌一直跟著走。這一科只講五樣：早期教會、君士坦丁與尼西亞、分裂、宗教改革、聖徒的記念；"
                 "再用站內兩首詩，看看詩歌怎樣記念前人的信仰。")
    hook = "我們唱「仿效聖徒」（For All the Saints）的時候，唱的是 William Walsham How 的詩；維基說它在 1864 年首次印行，1906 年起配上 Vaughan Williams 的 Sine Nomine 曲調。"
    p["opening"] = opening(
        hook,
        '<blockquote>For All the Saints</blockquote>'
        '<p class="zh-t">詩題（William Walsham How，1864 年，公有領域）。站內詩頁題為「仿效聖徒」，曲名 SINE NOMINE。</p>',
        '<p style="margin:0 0 6px">%s</p>'
        '<p class="zh-t"><span class="pending">影片待補</span> 本科暫無已核實的影片；請按上方連結在 YouTube 搜尋，聽聽這首詩。</p>'
        % med("YouTube 搜尋", "https://www.youtube.com/results?search_query=For+All+the+Saints+Sine+Nomine"),
        '<blockquote>從前引導你們、傳神之道給你們的人，你們要想念他們，效法他們的信心，留心看他們為人的結局。<br>—— 來 13:7（和合本）</blockquote>' + B_HEB13,
        '<span class="pending">名人引文待補</span>'
        '<blockquote>Early Christianity describes the historical era of the Christian religion up to the First Council of Nicaea in 325 AD.</blockquote>'
        '<p class="zh-t"><b>這是維基對「早期基督教」的描述，不是名人金句。</b>意譯：早期基督教指直到主後 325 年第一次尼西亞大公會議為止的歷史時期。</p>' + L_EARLY)

    neighbors = [
        dict(label="E01.2 世界史", sub="教會與世界", href="E01-2-world-history.html"),
        dict(label="E01.3 音樂史", sub="聖詩的曲走過的路", href="E01-3-music-history.html"),
        dict(label="E01.4 宣教史", sub="福音怎樣傳開", href="E01-4-mission-history.html"),
        dict(label="E01.6 詩歌作為史料", sub="詩歌怎樣當證據", href="E01-6-hymns-as-historical-sources.html"),
        dict(label="C03.1 信經", sub="早期教會的信仰告白", href="C03-1-creeds.html"),
        dict(label="C03.2 教義史", sub="教義怎樣形成", href="C03-2-history-of-doctrine.html"),
    ]
    intro = ('<p><strong>教會史（Church History）</strong>這一科問的是：教會怎樣走到今天？維基說基督教歷史始於耶穌（約主後 30–33 年被釘十架），'
             '兩千年間傳遍世界。本科只取五樣：<b>早期教會、君士坦丁與尼西亞、分裂、宗教改革、聖徒的記念</b>。'
             '聖詩的曲史見 E01.3，宣教史見 E01.4，信經見 C03.1。</p>')
    three = [
        ("為什麼要學", "知道教會的歷史，才知道我們唱的詩從哪裡來，也不會把某一個時代當成全部。"),
        ("學完你能做什麼", "能說出教會史的幾個大站；能把一首詩放在歷史的位置；知道哪些是維基記載、哪些是詮釋。"),
        ("這科不做什麼", "不寫完整教會史；不裁決各宗派對歷史事件的評價；不取代教會史課程。"),
    ]
    who = [("小白", "先看開場詩的第一行，想想「聖徒」指的是誰。"),
           ("教者", "用 3.2 的時間線，讓學員把一首詩放在歷史裡。"),
           ("學者", "想核對，請看第 5 段與英維基各條目。")]
    s1 = std_s1("e1", "E01.1", "教會史", "你在這裡 · 兩千年的路", neighbors, DOORS["LIFE"]["c"],
                "教會史在人生門的歷史文化一側：旁邊是世界史、音樂史、宣教史與詩歌作史料，也連到信經與教義史。方塊都可以點。", intro, three, who)

    f2 = flow(steps4(("早期", "至 325 年"), ("帝國", "313–476"), ("分裂", "1054"), ("改革", "1517 起")), "#0f766e")
    s2 = f2 + "\n" + callout("小提醒：", "這四站是維基所述的粗線條，不是完整歷史；各宗派對這些事件的評價不同，本科不作裁決。", "warn")

    t = tree("教會史", [
        ("早期", ["耶穌與使徒", "尼西亞 325"]),
        ("中世紀", ["羅馬陷落 476", "東西分裂 1054"]),
        ("近代", ["宗教改革 1517", "傳遍各地"]),
    ])
    r31 = [
        ["早期教會<div class=\"en-s\">Early Christianity</div>", "直到 325 年尼西亞會議為止的時期", "徒 11:26", "—", evc(1, [L_EARLY, B_ACTS11])],
        ["教會<div class=\"en-s\">Ekklesia</div>", "希臘文原意「聚集」；新約多譯為「教會」", "徒 11:26", "—", evc(1, [L_EARLY, B_ACTS11])],
        ["宗教改革<div class=\"en-s\">Reformation</div>", "16 世紀西方教會的神學運動；通常以 1517 年為起點", "—", "—", evc(1, [L_REF])],
        ["聖徒的記念<div class=\"en-s\">Saints</div>", "記念前人的信心", "來 12:1；來 13:7", "仿效聖徒", evc(2, [B_HEB12, B_HEB13, L_SAINTS], "詮釋")],
        ["聖詩與歷史<div class=\"en-s\">Hymn &amp; history</div>", "詩有自己的年代與背景", "—", "守信歌", evc(1, [L_FABER])],
    ]
    r32 = [
        ["基督教的開始", "維基：始於耶穌，約主後 30–33 年在耶路撒冷被釘十架；其追隨者宣告他復活", "—", "—", evc(1, [L_HIST], "可核對")],
        ["君士坦丁與尼西亞", "維基：313 年米蘭敕令使基督教合法；325 年尼西亞信經", "—", "—", evc(1, [L_HIST], "可核對")],
        ["羅馬陷落與東西分裂", "維基：476 年羅馬陷落，西方分裂；1054 年東西教會大分裂", "—", "—", evc(1, [L_HIST], "可核對")],
        ["宗教改革", "維基：通常從 1517 年路德的《九十五條論綱》算起；改革者主張因信稱義", "—", "—", evc(1, [L_REF], "可核對")],
        ["聖徒與詩", "維基：《For All the Saints》1864 年首次印行；1906 年《英國聖詩集》配上 Sine Nomine", "來 12:1", "仿效聖徒", evc(1, [L_SAINTS, B_HEB12], "可核對")],
    ]
    sub32 = sub("3.2 教會史五站（LIFE 歷史文化型）",
                "<p>下表取自英維基；<b>只取最基本的年份與事件</b>，不是完整的教會史。</p>"
                + table(["站", "事件（維基）", "經文例", "本站詩例", "證據 · 查證連結"], r32)
                + callout("不作裁決：", "分裂與改革是歷史上的爭議事件，各宗派的評價不同。本表只列維基所述的年份與事件，不判斷誰對；請以教會的立場與專門的教會史著作為準。", "warn"),
                block_tag="科型專屬 · LIFE")
    s3 = t + "\n" + table31(r31) + "\n" + sub32

    c1 = hymn_card("仿效聖徒", "For All the Saints", "hymn_most_0062", [
        ("詞", "William Walsham How；1864 年首次印行於 Earl Nelson 編的 Hymns for Saints' Days（維基）"),
        ("曲", "SINE NOMINE；Ralph Vaughan Williams，1906 年《英國聖詩集》（維基）"),
        ("曲名", "拉丁文「無名」，與萬聖節（11 月 1 日）有關（維基）"),
        ("結構", "維基：多數為齊唱；第 4、5、6 節為和聲")],
        vf("詞曲與曲名") + "：見 " + L_SAINTS,
        extra_note="維基列出作詞者 How 為英國聖公會主教（見 D01.6）；這首詩與聖徒節的關係見維基。")
    c2 = hymn_card("守信歌", "Faith of Our Fathers", "hymn_most_0152", [
        ("詞", "Frederick William Faber；1849 年（維基消歧義頁）"),
        ("身份", "維基：英國詩人與神學家；1845 年由聖公會改信天主教；1847 年受聖職"),
        ("評價", "維基：這首是他最著名的作品"),
        ("版本", "維基：原有英文與愛爾蘭文兩個版本")],
        vf("作者與年份") + "：見 " + L_FABER,
        extra_note="這首詩在不同教會傳統中的意義有別（Faber 後來是天主教徒）；本站只列維基所述的事實，不作評價。")
    r41 = [
        ["仿效聖徒（0062）", "記念聖徒；1906 年配上現代曲調", "維基：1864 年首次印行", evc(1, [L_SAINTS])],
        ["守信歌（0152）", "表達對前人信仰的堅持；作者後來成為天主教徒", "維基：1849 年", evc(1, [L_FABER])],
    ]
    sub41 = sub("4.1 站內兩首：記念前人的信仰", table(["聖詩", "歷史上的看點", "備註", "證據 · 查證連結"], r41))
    sub42 = sub("4.2 三個觀察重點", """<ol>
<li><strong>詩可以記念前人。</strong>《仿效聖徒》用於聖徒節；來 13:7 勸人想念前人、效法他們的信心。<span class="ev l2">詮釋</span></li>
<li><strong>曲與詞可以不同年代。</strong>《仿效聖徒》詞在 1864 年，現在常用的曲在 1906 年。<span class="ev l1">可核對</span></li>
<li><strong>同一首詩在不同傳統裡意義不同。</strong>作者的教會歸屬（如 Faber）會影響詩被怎樣理解；本站不作評價。<span class="ev l1">可核對</span></li>
</ol>""")
    f4 = flow(steps4(("聽曲", "先聽旋律"), ("查年份", "維基與詩頁"), ("排站", "放在歷史中"), ("問史料", "傳說還是證據")), "#0f766e")
    s4 = f4 + "\n" + c1 + "\n" + c2 + "\n" + sub41 + "\n" + sub42

    s5 = std_s5(
        "History of Christianity、Early Christianity、Reformation、For All the Saints、Frederick William Faber、William Walsham How（英維基）；來 12:1、來 13:7、徒 11:26（和合本）。",
        "「詩可以記念前人」等教學說明；詩與歷史站的對應。",
        "完整教會史；各宗派對歷史事件的評價；《守信歌》的版本細節；各詩本的詩文差異；影片；教學的課時安排。",
        ['<a href="E01-3-music-history.html">E01.3 音樂史（站內）</a>', '<a href="E01-4-mission-history.html">E01.4 宣教史（站內）</a>',
         '<a href="E01-6-hymns-as-historical-sources.html">E01.6 詩歌作為史料（站內）</a>', '<a href="../prisms/prism_07_history.html">十五看法 · 07 歷史（站內）</a>',
         '<a href="../prisms/prism_09_church.html">十五看法 · 09 教會（站內）</a>', '<a href="../yt_library.html">聖詩影音庫（站內）</a>'],
        [wiki_li("History of Christianity", "History_of_Christianity", OK), wiki_li("Early Christianity", "Early_Christianity", OK),
         wiki_li("Reformation", "Protestant_Reformation", OK), wiki_li("For All the Saints", "For_All_the_Saints", OK),
         wiki_li("Frederick William Faber", "Frederick_William_Faber", OK), wiki_li("William Walsham How", "William_Walsham_How", OK)],
        ['<a href="https://www.youtube.com/results?search_query=For+All+the+Saints+Sine+Nomine" target="_blank" rel="noopener">YouTube 搜尋：For All the Saints</a> %s <span class="pending">影片待補</span>' % OK],
        ["本科講義（PDF／投影片） %s" % ev(3, "待製作"), "教會史時間線（可列印） %s" % ev(3, "待製作")],
        ["教會 · Church", "早期教會 · Early Church", "使徒 · Apostle", "尼西亞 · Nicaea", "米蘭敕令 · Edict of Milan", "東西分裂 · East–West Schism",
         "宗教改革 · Reformation", "聖徒 · Saints", "萬聖節 · All Saints' Day", "史料 · Source"],
        ["尚未有已核實的影片；請自行搜尋判斷。",
         "各宗派對分裂與改革的評價，本站不裁決。",
         '<span class="pending">待核</span> 《守信歌》的版本細節；兩首詩在各傳統的使用情況。'])

    s6 = std_s6(steps4(("看", "練習 A：排時間"), ("玩", "配對小遊戲"), ("說", "練習 B：討論"), ("備", "練習 C：備課")),
                ("① 練習 A：排時間 · 5 分鐘 · 個人", "選一首你熟悉的詩，查它的詞與曲的年份，把它放進 3.2 的時間線裡，寫下它在哪一站。",
                 "我選的詩與年份……"),
                ("② 配對小遊戲：這句話說的是什麼？", "答案取自 3.2 與維基 History of Christianity、For All the Saints（第一層「可核對」）。"),
                ("③ 練習 B：小組討論 · 10 分鐘 · 小組", "為什麼教會要記念前人？來 13:7 說的「效法他們的信心」是什麼意思？", "我們的討論記錄……"),
                ("④ 練習 C：備課 · 20 分鐘 · 教者", "設計一個 15 分鐘活動：用《仿效聖徒》與來 13:7，帶學員說說「教會的歷史」。結尾說明：各宗派對歷史的評價不同，請以教會的指引為準。"),
                '<a href="E01-2-world-history.html">打開 E01.2 世界史 →</a>',
                [("維基說 313 年發生什麼事？", "米蘭敕令使基督教合法。"),
                 ("宗教改革通常從哪一年算起？", "1517 年。"),
                 ("《仿效聖徒》的作詞者是誰？", "William Walsham How。"),
                 ("《仿效聖徒》現在常用的曲調叫什麼？", "SINE NOMINE。")],
                [("E01-2-world-history.html", "同門 · 下一科", "E01.2 世界史", "教會與世界"),
                 ("C03-1-creeds.html", "跨門 · 信仰", "C03.1 信經", "早期教會的信仰告白"),
                 ("E01-3-music-history.html", "同門 · 延伸", "E01.3 音樂史", "聖詩的曲走過的路")] + STD_NEXT_TAIL)
    pairs = [("使基督教合法的 313 年敕令", "米蘭敕令"), ("宗教改革通常的起點年份", "1517"),
             ("《仿效聖徒》的作詞者", "William Walsham How"), ("《仿效聖徒》常用的曲調", "SINE NOMINE"),
             ("維基說早期基督教到哪一個會議為止？", "第一次尼西亞大公會議")]
    opts = ["米蘭敕令", "1517", "William Walsham How", "SINE NOMINE", "第一次尼西亞大公會議"]
    return finish(p, s1, s2, s3, s4, s5, s6, pairs, opts)
