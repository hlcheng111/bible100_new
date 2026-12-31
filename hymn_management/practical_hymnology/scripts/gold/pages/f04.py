# -*- coding: utf-8 -*-
from pagekit import *

FILE = "F04-capstone-project-hymn-resource-book.html"

L_HYMNAL = W("英維基 Hymnal", "Hymnal")
L_HYMNOLOGY = W("英維基 Hymnology", "Hymnology")
L_AM = W("英維基 Hymns Ancient and Modern", "Hymns_Ancient_and_Modern")
L_HHH = W("英維基 Holy, Holy, Holy! Lord God Almighty!", "Holy,_Holy,_Holy!_Lord_God_Almighty!")
L_COME = W("英維基 Come, Ye Thankful People, Come", "Come,_Ye_Thankful_People,_Come")
L_NOW = W("英維基 Now Thank We All Our God", "Now_Thank_We_All_Our_God")
B_COR10 = bib("林前 10:31", "1 Corinthians 10:31")


def build():
    p = dict(code="F04", door="SYNTH", zh="畢業製作：聖詩資源冊", en="Capstone: Hymn Resource Book", type_label="SYNTH 綜合工作坊型",
             lens_badge="看法 13 學習 · 14 公共 · 15 創作", route_badge="站內路線：綜合工作坊（待編號）")
    p["lead"] = ("學完前面的科，最好留下一件可以給別人用的東西。這一科的畢業製作是做一本「聖詩資源冊」："
                 "選一個主題，挑幾首詩，每首記下詞、曲、來源、版權與教學用法，再編好索引。它不是考試，而是一個你自己的小詩本。")
    hook = "我們唱「聖哉三一」的時候，曲調 NICAEA 是 Dykes 為 1861 年第一版《Hymns Ancient and Modern》寫的（英維基）。"
    p["opening"] = opening(
        hook,
        '<blockquote>Holy, Holy, Holy! Lord God Almighty!<br>Early in the morning our song shall rise to Thee;<br>Holy, Holy, Holy! Merciful and Mighty!<br>God in three Persons, blessed Trinity!</blockquote>'
        '<p class="zh-t">Reginald Heber 的詞（公有領域）第一節。站內詩頁題為「聖哉三一」。</p>',
        '<p style="margin:0 0 6px">%s %s Holy Holy Holy（Andrew Remillard；2:09）</p>'
        '<div class="player" data-player></div>' % (yt_btn("cGg7MGYt8GQ"), med("YouTube", yt_url("cGg7MGYt8GQ"))),
        '<blockquote>所以，你們或吃或喝，無論做甚麼，都要為榮耀神而行。<br>—— 林前 10:31（和合本）</blockquote>' + B_COR10
        + '<p class="zh-t">做一本詩本，也是「無論做甚麼」的一件事：為榮耀神，也為幫助別人。</p>',
        '<blockquote>In all periods of the Church\'s history, the theology of the people has been chiefly molded by their hymns.</blockquote>'
        '<p class="zh-t"><b>意譯：</b>在教會歷史的每個時期，人民的神學主要是由他們的詩歌塑造的。<br>'
        '—— 禮儀學者 Massey H. Shepherd；<b>此句由英維基 Hymnal 條目引述，原書出處本站未核對</b> <span class="pending">原書頁碼待補</span></p>' + L_HYMNAL)

    neighbors = [
        dict(label="F01 一首歌多科工作坊", sub="第一步", href="F01-one-song-many-disciplines-workshop.html"),
        dict(label="F02 原創聖詩工作坊", sub="第二步", href="F02-hymn-writing-workshop.html"),
        dict(label="F03 聖詩實地考察", sub="第三步", href="F03-field-study-of-hymnody.html"),
        dict(label="D04.1 詩本編輯", sub="編輯做法", href="D04-1-hymnal-editing.html"),
        dict(label="D04.2 版權與授權", sub="版權", href="D04-2-copyright-licensing.html"),
        dict(label="C04.3 聖詩神學", sub="神學反思", href="C04-3-theology-of-hymnody.html"),
    ]
    intro = ('<p><strong>畢業製作：聖詩資源冊</strong>這一科問的是：怎樣把學過的整理成一件可以給別人用的東西？英維基說，詩本是「一組聖詩的集合，通常是書的形式，用於會眾詠唱」，'
             '編者要「選編詩文與曲調」，並且幾乎都附有「首行索引」。本科只做三件事：<b>選主題與詩、為每首詩建立條目、編索引並自我檢查</b>。'
             '<b>什麼是好詩本</b>，各教會、各傳統看法不同，本站不評分，也不頒授學位。</p>')
    three = [
        ("為什麼要學", "整理是最好的學習；一本小詩本，可以給小組、主日學或家人使用。"),
        ("學完你能做什麼", "能選定一個主題，列出六至八首詩，為每首寫好條目；能編出首行索引；能說明每首詩的版權狀況。"),
        ("這科不做什麼", "不評分、不頒授學位或證書；不處理詳細的出版與授權（見 D04.2）；不保證你的資源冊可直接出版。"),
    ]
    who = [("小白", "先看 4.1 的迷你條目示範，照樣做一首。"),
           ("教者", "指導學員時，用 3.2 的組成表當檢查清單。"),
           ("學者", "想查來源，請看第 5 段的證據三層與資料清單。")]
    s1 = std_s1("d1", "F04", "畢業製作：聖詩資源冊", "你在這裡 · 做你自己的詩本", neighbors, DOORS["SYNTH"]["c"],
                "畢業製作在綜合門的最後：前面是 F01 到 F03。方塊都可以點。", intro, three, who)

    f2 = flow(steps4(("選主題", "例如：感恩、節期、苦難"), ("選六至八首", "站內已核實的詩"), ("寫條目", "詞、曲、來源、版權、教學"), ("編索引", "首行索引、曲調索引")), "#7c3aed")
    s2 = f2 + "\n" + callout("小提醒：", "資源冊裡的歌詞若仍受版權保護，只列首行、作者與來源，不轉載全文；公開分發前請先看 D04.2。", "warn")

    t = tree("聖詩資源冊", [
        ("詩本", ["什麼是詩本", "首行索引", "曲調名"]),
        ("編者", ["選詩選曲", "詩人與音樂人", "學術註"]),
        ("條目", ["詞", "曲", "版權與教學"]),
    ])
    r31 = [
        ["詩本<div class=\"en-s\">Hymnal</div>", "一組聖詩的集合", "—", "—", evc(1, [L_HYMNAL])],
        ["首行索引<div class=\"en-s\">First line index</div>", "維基：幾乎每本詩本都有", "—", "—", evc(1, [L_HYMNAL])],
        ["聖詩學<div class=\"en-s\">Hymnology</div>", "維基：研究詩文與曲調的學問", "—", "—", evc(1, [L_HYMNOLOGY])],
        ["Hymns Ancient and Modern<div class=\"en-s\">1861</div>", "聖公會常用的詩本", "—", "聖哉三一", evc(1, [L_AM, L_HHH])],
        ["詩與神學<div class=\"en-s\">Hymns and theology</div>", "詩歌如何塑造信仰", "林前 10:31", "—", evc(2, [L_HYMNAL, B_COR10])],
        ["畢業製作<div class=\"en-s\">Capstone</div>", "做一本聖詩資源冊", "—", "—", ev(3, "本站的設計，非外部標準")],
    ]
    r32 = [
        ["詩文<div class=\"en-s\">Texts</div>", "維基：多數詩本在歷史上只有詩文，沒有曲譜", "—", "—", evc(1, [L_HYMNAL], "可核對")],
        ["曲調名<div class=\"en-s\">Tune names</div>", "維基：曲調有名字，如 New Britain", "—", "聖哉三一（NICAEA）", evc(1, [L_HYMNAL], "可核對")],
        ["首行索引<div class=\"en-s\">First line index</div>", "維基：首行索引幾乎都有", "—", "—", evc(1, [L_HYMNAL], "可核對")],
        ["編者選編<div class=\"en-s\">Editors</div>", "維基：編者選編詩文與曲調；委員會通常有詩人與音樂人", "—", "—", evc(1, [L_HYMNAL], "可核對")],
        ["詩文與音樂<div class=\"en-s\">Text and music</div>", "維基：聖詩學包含詩文研究與音樂學兩個領域", "—", "—", evc(1, [L_HYMNOLOGY], "可核對")],
        ["版權狀況<div class=\"en-s\">Copyright</div>", "每首詩要標明是否受版權保護", "—", "—", ev(3, "見 D04.2，本站另頁")],
    ]
    sub32 = sub("3.2 資源冊的組成與檢查（SYNTH 綜合工作坊型）",
                "<p>下表取自英維基 Hymnal 與 Hymnology 條目對詩本的描述，最後一行是本站的提醒。<b>這是檢查清單，不是評分表。</b></p>"
                + table(["組成", "意思（維基）", "經文例", "本站詩例", "證據 · 查證連結"], r32)
                + callout("界線：", "各教會與出版社的詩本規格不同；這張表只列共通的要素，不代表任何一本詩本的標準。", "warn"),
                block_tag="科型專屬 · SYNTH")
    p["s3"] = t + "\n" + table31(r31) + "\n" + sub32

    c1 = hymn_card("聖哉三一", "Holy, Holy, Holy! Lord God Almighty!", "hymn_most_0102", [
        ("詞", "Reginald Heber；1826 年死後出版（維基）"), ("曲", "NICAEA；John Bacchus Dykes，1861 年第一版 Hymns A&M"),
        ("曲名", "NICAEA 紀念 325 年的尼西亞會議（維基）"), ("詩本", "收入 Hymns Ancient and Modern（1861）、The English Hymnal（1906）等")],
        vf("1826、Dykes 與 NICAEA、1861") + "：見 " + L_HHH + " " + L_AM,
        extra_note="作為資源冊條目示範：這一首的詞公有領域，可以標「可轉載」；曲譜版本的版權另查。")
    c2 = hymn_card("年終感頌", "Come, Ye Thankful People, Come", "hymn_most_0096", [
        ("詞", "Henry Alford，1844（原題 After Harvest）"), ("曲", "ST. GEORGE'S WINDSOR；George Elvey，1858"),
        ("詩本", "Hymns Ancient and Modern 1861 年版有修訂（維基）"), ("用途", "收成節詩；也常在美國感恩節使用（維基）")],
        vf("Alford 1844、Elvey 1858、A&M 1861 修訂") + "：見 " + L_COME + " " + L_AM,
        extra_note="作為資源冊條目示範：同一首詩在不同詩本中，文字可能有修訂；條目要標明用的是哪一本。")
    r41 = [
        ["聖哉三一（0102）", "詞：Heber；曲：NICAEA（Dykes，1861）；詩本：A&M 1861", "主題：三一神；教學：配合 C03.1 信經", evc(1, [L_HHH, L_AM])],
        ["年終感頌（0096）", "詞：Alford 1844；曲：ST. GEORGE'S WINDSOR；詩本：A&M 1861 修訂", "主題：感恩；教學：配合 E03.8", evc(1, [L_COME, L_AM])],
        ["今齊來感謝神（0103）", "詞：Rinkart 約 1636；英譯：Winkworth；曲：Crüger 1647", "主題：感恩；教學：配合 E03.8", evc(1, [L_NOW])],
    ]
    sub41 = sub("4.1 迷你條目示範：三首詩的資源冊條目", table(["聖詩", "條目（詞・曲・詩本）", "主題與教學", "證據 · 查證連結"], r41))
    sub42 = sub("4.2 三個觀察重點", """<ol>
<li><strong>條目要記詞、曲、來源三欄。</strong>維基說詩文、曲調各有名稱，編者把它們配成一首。<span class="ev l1">可核對</span></li>
<li><strong>同一首詩在不同詩本中可能不同。</strong>例如 Alford 的詩在 A&amp;M 1861 年版有修訂；條目要標明用的是哪一本。<span class="ev l1">可核對</span></li>
<li><strong>詩本是教會的神學課本。</strong>維基引述 Shepherd 說，人民的神學主要由詩歌塑造；所以選詩是一件嚴肅的事。<span class="ev l2">詮釋</span></li>
</ol>""")
    f4 = flow(steps4(("選主題", "感恩"), ("挑三首", "0102、0096、0103"), ("寫條目", "詞、曲、詩本"), ("編索引", "按首行排列")), "#7c3aed")
    p["s4"] = f4 + "\n" + c1 + "\n" + c2 + "\n" + sub41 + "\n" + sub42

    s5 = std_s5(
        "詩本（Hymnal）、聖詩學（Hymnology）、Hymns Ancient and Modern、Holy Holy Holy、Come Ye Thankful People Come、Now Thank We All Our God（英維基）；林前 10:31（和合本）。",
        "「條目三欄」「詩本是神學課本」等教學排序；畢業製作的步驟與清單。",
        "華人教會詩本的編輯慣例；各出版社的授權做法；資源冊的評分標準；數位詩本的格式。",
        ['<a href="D04-1-hymnal-editing.html">D04.1 詩本編輯（站內）</a>', '<a href="D04-2-copyright-licensing.html">D04.2 版權與授權（站內）</a>',
         '<a href="F03-field-study-of-hymnody.html">F03 聖詩實地考察（站內）</a>', '<a href="../prisms/prism_13_learning.html">十五看法 · 13 學習（站內）</a>',
         '<a href="../prisms/prism_14_public.html">十五看法 · 14 公共（站內）</a>', '<a href="../yt_library.html">聖詩影音庫（站內）</a>'],
        [wiki_li("Hymnal", "Hymnal", OK), wiki_li("Hymnology", "Hymnology", OK), wiki_li("Hymns Ancient and Modern", "Hymns_Ancient_and_Modern", OK),
         wiki_li("Holy, Holy, Holy! Lord God Almighty!", "Holy,_Holy,_Holy!_Lord_God_Almighty!", OK),
         wiki_li("Come, Ye Thankful People, Come", "Come,_Ye_Thankful_People,_Come", OK), wiki_li("Now Thank We All Our God", "Now_Thank_We_All_Our_God", OK),
         ext_li("BibleGateway 和合本：哥林多前書 10 章", bg_url("1 Corinthians 10"))],
        [yt_btn("cGg7MGYt8GQ") + ' <a href="%s" target="_blank" rel="noopener">Holy Holy Holy（Andrew Remillard；2:09）</a> %s' % (yt_url("cGg7MGYt8GQ"), OK)],
        ["本科講義（PDF／投影片） %s" % ev(3, "待製作"), "資源冊條目範本（可列印） %s" % ev(3, "待製作")],
        ["詩本 · Hymnal", "聖詩學 · Hymnology", "首行索引 · First line index", "曲調名 · Tune name", "編者 · Editor", "條目 · Entry",
         "版權 · Copyright", "公有領域 · Public domain", "資源冊 · Resource book", "畢業製作 · Capstone"],
        ["什麼是好詩本，各教會與傳統看法不同；本站不評分，也不頒授學位。",
         "各出版社的授權做法不同；公開分發前請先看 D04.2。",
         '<span class="pending">待核</span> 華人教會詩本編輯慣例；數位詩本格式；資源冊的評分標準。'])

    s6 = std_s6(steps4(("看", "練習 A：寫一條"), ("玩", "配對小遊戲"), ("說", "練習 B：討論"), ("備", "練習 C：製作")),
                ("① 練習 A：寫一個條目 · 10 分鐘 · 個人", "仿照 4.1 的示範，選一首站內的詩，寫出：首行、詞作者、曲調名、來源（資料連結）、版權狀況、一句教學用途。",
                 "首行……詞……曲……來源……版權……教學……"),
                ("② 配對小遊戲：這句話說的是什麼？", "答案取自 3.2 與維基 Hymnal、Hymnology、Hymns Ancient and Modern（第一層「可核對」）。"),
                ("③ 練習 B：小組討論 · 10 分鐘 · 小組", "你們教會的詩本是怎樣選出來的？有沒有首行索引或主題索引？如果要加一個索引，你會加哪一個？", "我們的討論記錄……"),
                ("④ 練習 C：畢業製作 · 數週 · 個人或小組", "選一個主題，列六至八首詩，每首寫好條目，編出首行索引與曲調索引，最後請一位同工閱讀並回饋。完成後，列出尚未核實的地方。"),
                '<a href="D04-1-hymnal-editing.html">打開 D04.1 詩本編輯 →</a>',
                [("詩本通常有哪一種索引？", "首行索引（維基）。"),
                 ("Dykes 的 NICAEA 是為哪一本詩本寫的？", "1861 年第一版 Hymns Ancient and Modern（維基）。"),
                 ("聖詩學包括哪兩個領域？", "詩文研究與音樂學（維基）。"),
                 ("條目要寫哪三欄？", "詞、曲、來源；另加版權與教學用途。")],
                [("D04-1-hymnal-editing.html", "跨門 · 教會", "D04.1 詩本編輯", "編輯做法"),
                 ("F03-field-study-of-hymnody.html", "同門 · 回看", "F03 聖詩實地考察", "走進教會"),
                 ("D04-2-copyright-licensing.html", "跨門 · 教會", "D04.2 版權與授權", "版權")] + STD_NEXT_TAIL)
    pairs = [("一組聖詩的集合，通常是書", "詩本"), ("幾乎每本詩本都有的索引", "首行索引"),
             ("研究詩文與曲調的學問", "聖詩學"), ("NICAEA 為哪一本詩本第一版而寫", "Hymns Ancient and Modern"),
             ("每首詩要標明是否受保護的事", "版權")]
    opts = ["詩本", "首行索引", "聖詩學", "Hymns Ancient and Modern", "版權"]
    return finish(p, s1, s2, p["s3"], p["s4"], s5, s6, pairs, opts)
