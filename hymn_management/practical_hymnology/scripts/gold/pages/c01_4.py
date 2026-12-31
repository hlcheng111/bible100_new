# -*- coding: utf-8 -*-
from pagekit import *

FILE = "C01-4-psalms.html"

L_PS = W("英維基 Psalms", "Psalms")
L_MP = W("英維基 Metrical psalter", "Metrical_psalter")
L_GEN = W("英維基 Genevan Psalter", "Genevan_Psalter")
L_OLD = W("英維基 Old Hundredth", "Old_Hundredth")
L_JOY = W("英維基 Joy to the World", "Joy_to_the_World")
L_OGOD = W("英維基 O God, Our Help in Ages Past", "O_God,_Our_Help_in_Ages_Past")
L_PRAISE = W("英維基 Praise, My Soul, the King of Heaven", "Praise,_My_Soul,_the_King_of_Heaven")
B_PS23 = bib("詩 23:1", "Psalm 23:1")
B_PS100 = bib("詩 100:1-2", "Psalm 100:1-2")
B_PS150 = bib("詩 150:6", "Psalm 150:6")


def build():
    p = dict(code="C01.4", door="THEO", zh="詩篇", en="The Psalms", type_label="THEO 信仰釋經型",
             lens_badge="看法 01 經文 · 08 禮儀 · 12 牧養", route_badge="站內路線：聖經與詩歌（待編號）")
    p["lead"] = ("詩篇是聖詩的母親。它有 150 篇，分五卷；有讚美、有哀歌、有感恩、有智慧。"
                 "很多我們熟悉的聖詩，其實是詩篇的改寫——例如《千古保障》（詩 90）、《普世歡騰》（詩 98）、《主是牧者》（詩 23）。"
                 "這一科教你認出詩篇的類型，再看它怎樣變成會眾能唱的歌。")
    hook = "我們唱「主是我的牧者」的時候，其實是在唱詩篇 23 篇——1650 年蘇格蘭詩篇集把它改寫成可唱的韻文。"
    p["opening"] = opening(
        hook,
        '<blockquote>The Lord\'s my Shepherd, I\'ll not want.<br>He makes me down to lie<br>In pastures green: he leadeth me<br>The quiet waters by.</blockquote>'
        '<p class="zh-t">Scottish Psalter 1650 的詩 23 篇改寫（公有領域）第一節；影片描述欄所載文本。站內詩頁題為「主是牧者」。</p>',
        '<p style="margin:0 0 6px">%s %s Crimond 曲調（Winchester Cathedral Choir；上傳者 Achilles Buchanan）</p>'
        '<p class="zh-t">先聽，再看和合本的第一句，比較「改寫成可唱的韻文」與原文的距離。</p>'
        '<div class="player" data-player></div>' % (yt_btn("kbGsIVeKU_E"), med("YouTube", yt_url("kbGsIVeKU_E"))),
        '<blockquote>耶和華是我的牧者，我必不致缺乏。<br>—— 詩 23:1（和合本）</blockquote>' + B_PS23
        + '<p class="zh-t">把這一句和上面的英文韻文比一比：句子的次序一樣嗎？</p>',
        '<blockquote>When we have looked thoroughly everywhere and searched high and low, we shall find no better songs nor more appropriate to the purpose than the Psalms of David which the Holy Spirit made and spoke through him.</blockquote>'
        '<p class="zh-t"><b>意譯：</b>我們各處細察、高低尋找，都找不到比大衛的詩篇更好、更合用的歌，那是聖靈藉他寫出、說出的。<br>'
        '—— John Calvin；<b>此句由英維基 Metrical psalter 條目引述，原書出處本站未核對</b> <span class="pending">原書頁碼待補</span></p>' + L_MP)

    neighbors = [
        dict(label="C01.3 聖經詩歌", sub="希伯來詩的特色", href="C01-3-biblical-poetry.html"),
        dict(label="C01.5 釋經", sub="怎樣讀一篇詩篇", href="C01-5-exegesis.html"),
        dict(label="C01.6 經文互涉", sub="詩篇在新約", href="C01-6-intertextuality.html"),
        dict(label="C04.1 以詩歌靈修", sub="用詩篇祈禱", href="C04-1-hymn-based-devotion.html"),
        dict(label="A06.1 聖詩風格", sub="詩篇詩的音樂", href="A06-1-hymn-styles.html"),
        dict(label="D01.1 崇拜程序", sub="詩篇在崇拜", href="D01-1-order-of-worship-liturgy.html"),
    ]
    intro = ('<p><strong>詩篇（The Psalms）</strong>是舊約的一卷詩歌集；維基說，它是「希伯來宗教詩歌的選集」，猶太教與西方基督教傳統有 150 篇。'
             '書分五卷，每卷結尾有一首頌讚。本科只看三件事：<b>詩篇的類型、詩篇怎樣變成聖詩、讀詩篇時的幾個提醒</b>。'
             '作者、年代等學術議題，<b>學界與教會傳統看法不同，本站只報導，不裁決</b>。</p>')
    three = [
        ("為什麼要學", "會眾最常唱的聖詩，許多出自詩篇。懂詩篇，才懂為什麼唱、怎樣唱。"),
        ("學完你能做什麼", "能說出詩篇的五卷與主要類型；能認出站內詩例對應哪一篇詩篇；能說明「韻文詩篇」是什麼。"),
        ("這科不做什麼", "不逐篇釋經（見 C01.5）；不裁決作者與年代；不評哪個詩篇版本比較好。"),
    ]
    who = [("小白", "先聽開場《主是牧者》，看第 2 段的五卷圖。"),
           ("教者", "備課要講詩篇類型時，用 3.2 的類型表。"),
           ("學者", "想查來源，請看第 5 段的證據三層與資料清單。")]
    s1 = std_s1("d1", "C01.4", "詩篇", "你在這裡 · 聖詩的母親", neighbors, DOORS["THEO"]["c"],
                "詩篇在信仰門的聖經一側：先認識聖經詩歌（C01.3），再看詩篇（C01.4），然後學釋經（C01.5）。方塊都可以點。", intro, three, who)

    books = [("卷一", "1–41", "#be185d"), ("卷二", "42–72", "#0e7490"), ("卷三", "73–89", "#6d28d9"), ("卷四", "90–106", "#c2410c"), ("卷五", "107–150", "#15803d")]
    wbars = ""
    for i, (b, r, c) in enumerate(books):
        x = 30 + i * 110
        wbars += ('<rect x="%d" y="50" width="100" height="70" rx="12" fill="%s"/>'
                  '<text x="%d" y="82" font-size="16" font-weight="800" fill="#fff" text-anchor="middle">%s</text>'
                  '<text x="%d" y="104" font-size="13" fill="#fff" text-anchor="middle">詩 %s</text>'
                  '<text x="%d" y="142" font-size="11" fill="%s" text-anchor="middle">結尾頌讚</text>' % (x, c, x + 50, b, x + 50, r, x + 50, c))
    svg = ('<svg viewBox="0 0 600 170" role="img" aria-labelledby="d2aT d2aD" width="600"><title id="d2aT">詩篇五卷</title>'
           '<desc id="d2aD">詩篇分五卷：卷一 1 至 41、卷二 42 至 72、卷三 73 至 89、卷四 90 至 106、卷五 107 至 150，每卷結尾有一首頌讚。</desc>'
           '<text x="300" y="30" font-size="13" fill="#5b4fa3" text-anchor="middle">150 篇 · 五卷（卷次範圍取自維基 Psalms）</text>%s</svg>' % wbars)
    s2 = figure(svg, "<b>圖 A · 五卷：</b>卷次範圍取自維基 Psalms；維基說這種分法「可能是編者仿效摩西五經」。") + "\n" + flow(
        steps4(("認類型", "讚美、哀歌、感恩、智慧"), ("看原文", "和合本與原詩"), ("改寫成歌", "韻文詩篇"), ("會眾唱", "詩篇詩、聖詩")), "#3b4ba8")
    s2 += callout("小提醒：", "維基說，希伯來與希臘手稿的詩篇編號大多相差一；基督新教譯本用希伯來編號，其他傳統不同。查資料時要先確認編號系統。", "warn")

    t = tree("詩篇", [
        ("結構", ["150 篇", "五卷與頌讚", "標題與作者標注"]),
        ("類型", ["讚美", "哀歌（群體、個人）", "感恩", "君王", "智慧", "朝聖"]),
        ("入歌", ["韻文詩篇", "日內瓦詩篇", "蘇格蘭詩篇", "詩篇改寫的聖詩"]),
    ])
    r31 = [
        ["五卷結構<div class=\"en-s\">Five books</div>", "150 篇怎樣整理", "詩 150:6", "—", evc(1, [L_PS, B_PS150])],
        ["詩篇類型<div class=\"en-s\">Types</div>", "怎麼知道這篇是哀歌還是讚美", "詩 100:1-2", "普天之下萬民萬族", evc(1, [L_PS, B_PS100])],
        ["標題與作者<div class=\"en-s\">Superscriptions</div>", "「大衛的詩」是什麼意思", "詩 23:1", "主是牧者", evc(1, [L_PS, B_PS23])],
        ["韻文詩篇<div class=\"en-s\">Metrical psalter</div>", "為什麼要把詩篇改成韻文", "—", "主是牧者", evc(1, [L_MP])],
        ["日內瓦詩篇<div class=\"en-s\">Genevan Psalter</div>", "Old Hundredth 的來歷", "詩 100:1-2", "普天之下萬民萬族", evc(1, [L_GEN, L_OLD])],
        ["詩篇改寫<div class=\"en-s\">Paraphrase</div>", "Watts 為什麼「用新約的話」改寫", "—", "千古保障；普世歡騰", evc(1, [L_OGOD, L_JOY])],
    ]
    r32 = [
        ["讚美詩<div class=\"en-s\">Hymns</div>", "為神在創造或歷史中的作為而唱；常以呼召讚美開頭", "詩 100", "普天之下萬民萬族", evc(1, [L_PS], "可核對")],
        ["群體哀歌<div class=\"en-s\">Communal laments</div>", "以色列群體為災難哀哭；用「我們」", "—", "—", evc(1, [L_PS], "可核對")],
        ["個人哀歌<div class=\"en-s\">Individual laments</div>", "個人的哀求；用「我」", "詩 22:1", "—", evc(1, [L_PS], "可核對")],
        ["君王詩<div class=\"en-s\">Royal psalms</div>", "與君王有關", "—", "—", evc(1, [L_PS], "可核對")],
        ["個人感恩詩<div class=\"en-s\">Individual thanksgivings</div>", "個人為所蒙的拯救感恩", "—", "—", evc(1, [L_PS], "可核對")],
        ["智慧詩<div class=\"en-s\">Wisdom</div>", "教導怎樣生活", "詩 1", "—", evc(1, [L_PS], "可核對")],
        ["朝聖詩<div class=\"en-s\">Pilgrimage / Ascents</div>", "上行之詩（維基提到詩 120–134）", "詩 120–134", "—", evc(1, [L_PS], "可核對")],
    ]
    sub32 = sub("3.2 詩篇類型表（THEO 信仰釋經型）",
                "<p>類型名稱取自維基 Psalms 所介紹的 Gunkel 分類與其他類別；<b>某一篇屬哪一類，學者分法不同</b>，本表只列名稱，不替每篇定類。</p>"
                + table(["類型", "特徵（維基）", "經文例", "本站詩例", "證據 · 查證連結"], r32)
                + callout("界線：", "維基說，現代學者不接受「大衛作者」是歷史事實，而視為把經文連到著名人物的方式；許多教會傳統對此有不同理解。本站只報導，不裁決。", "warn"),
                block_tag="科型專屬 · THEO")
    p["s3"] = t + "\n" + table31(r31) + "\n" + sub32

    c1 = hymn_card("主是牧者", "The Lord's My Shepherd (Crimond)", "hymn_most_0179", [
        ("詞", "詩 23 篇的韻文改寫；Scottish Psalter 1650"), ("曲", "CRIMOND；影片描述標 Jessie Seymour Irvine（1872）；亦有作 David Grant 的說法"),
        ("格律", "C.M.（維基 Metrical psalter 說蘇格蘭詩篇多用 C.M.）"), ("備註", "曲調作者說法不一，本站未核")],
        vf("1650 蘇格蘭詩篇、詩 23 篇改寫") + "：見 " + L_MP,
        extra_note="維基稱「主是牧者」是 1650 年蘇格蘭詩篇中最廣為人知的詩之一；曲調作者請見唱片或詩本註明。")
    c2 = hymn_card("普天之下萬民萬族", "All People That on Earth Do Dwell · Old Hundredth", "hymn_most_0001", [
        ("詞", "詩 100 篇的改寫"), ("曲", "OLD 100TH；歸於 Louis Bourgeois"), ("來源", "日內瓦詩篇 1551 年版首見，當時配詩 134 篇"),
        ("格律", "L.M.")],
        vf("Old 100th 來源、與詩 134 篇的關係") + "：見 " + L_GEN + " " + L_OLD,
        extra_note="維基說 1551 年版把這曲調配詩 134 篇；今日它多配詩 100 篇。曲調作者是「歸屬」，不是定論。")
    r41 = [
        ["詩 23", "主是牧者（Scottish Psalter 1650）", "維基 Metrical psalter", evc(1, [L_MP])],
        ["詩 90", "千古保障（Watts 1719 改寫）", "維基 O God, Our Help", evc(1, [L_OGOD])],
        ["詩 98", "普世歡騰（Watts 1719；亦含創 3 章）", "維基 Joy to the World", evc(1, [L_JOY])],
        ["詩 100", "普天之下萬民萬族（Old Hundredth）", "維基 Old Hundredth", evc(1, [L_OLD, L_GEN])],
        ["詩 103", "讚美，我靈，天上君王（Lyte 改寫）", "站內詩目標註；維基條目", evc(1, [L_PRAISE])],
    ]
    sub41 = sub("4.1 從詩篇到聖詩：站內五首", table(["詩篇", "聖詩", "備註", "證據 · 查證連結"], r41))
    sub42 = sub("4.2 三個觀察重點", """<ol>
<li><strong>詩篇是先於聖詩的歌本。</strong>維基說，宗教改革前，平信徒通常不齊唱聖詩；改革家推動可唱的詩篇版本。<span class="ev l1">可核對</span></li>
<li><strong>改寫可以很貼近，也可以「用新約的話」。</strong>蘇格蘭詩篇貼近原文；Watts 刻意改寫成基督教用語。<span class="ev l1">可核對</span></li>
<li><strong>同一首詩篇，可以有不同曲調。</strong>Old Hundredth 先配詩 134，後多配詩 100。<span class="ev l1">可核對</span></li>
</ol>""")
    f4 = flow(steps4(("詩篇", "詩 23 原文"), ("韻文改寫", "Scottish Psalter 1650"), ("曲調", "CRIMOND"), ("會眾唱", "《主是牧者》")), "#3b4ba8")
    p["s4"] = f4 + "\n" + c1 + "\n" + c2 + "\n" + sub41 + "\n" + sub42

    s5 = std_s5(
        "詩篇 150 篇、五卷範圍、書名來源、類型名稱與編號差異（英維基 Psalms）；日內瓦詩篇與蘇格蘭詩篇的歷史（英維基）；詩 1:1、23:1、100:1-2、150:6（和合本）。",
        "詩篇類型的教學排序；「詩篇是聖詩的母親」的說法；每首站內詩例與詩篇的對應。",
        "作者與年代的各派看法；各教會對詩篇詩與樂器的立場（維基提到部分改革宗教會不用樂器）；華人教會的詩篇詩傳統。",
        ['<a href="C01-3-biblical-poetry.html">C01.3 聖經詩歌（站內）</a>', '<a href="C01-5-exegesis.html">C01.5 釋經（站內）</a>',
         '<a href="../prisms/prism_01_scripture.html">十五看法 · 01 經文（站內）</a>', '<a href="../prisms/prism_08_liturgy.html">十五看法 · 08 禮儀（站內）</a>',
         '<a href="../yt_library.html">聖詩影音庫（站內）</a>'],
        [wiki_li("Psalms", "Psalms", OK), wiki_li("Metrical psalter", "Metrical_psalter", OK), wiki_li("Genevan Psalter", "Genevan_Psalter", OK),
         wiki_li("Old Hundredth", "Old_Hundredth", OK), wiki_li("Joy to the World", "Joy_to_the_World", OK),
         wiki_li("O God, Our Help in Ages Past", "O_God,_Our_Help_in_Ages_Past", OK),
         wiki_li("Praise, My Soul, the King of Heaven", "Praise,_My_Soul,_the_King_of_Heaven"),
         ext_li("BibleGateway 和合本：詩篇 23 篇", bg_url("Psalm 23")), ext_li("BibleGateway 和合本：詩篇 100 篇", bg_url("Psalm 100"))],
        [yt_btn("kbGsIVeKU_E") + ' <a href="%s" target="_blank" rel="noopener">Psalm 23 · The Lord\'s My Shepherd · Crimond（Winchester Cathedral Choir；上傳者 Achilles Buchanan）</a> %s' % (yt_url("kbGsIVeKU_E"), OK),
         yt_btn("SWr0DrDewGM") + ' <a href="%s" target="_blank" rel="noopener">The Lord\'s My Shepherd (Crimond)（Andrew Remillard；1:41）</a> %s' % (yt_url("SWr0DrDewGM"), OK)],
        ["本科講義（PDF／投影片） %s" % ev(3, "待製作"), "詩篇類型卡（可列印） %s" % ev(3, "待製作")],
        ["詩篇 · Psalms", "讚美 · Praise", "哀歌 · Lament", "感恩 · Thanksgiving", "君王詩 · Royal psalm", "智慧詩 · Wisdom psalm",
         "韻文詩篇 · Metrical psalter", "日內瓦詩篇 · Genevan Psalter", "標題 · Superscription", "頌讚 · Doxology"],
        ["作者與年代是學術與信仰議題；學界與教會傳統看法不同，本站不裁決。",
         "詩篇編號在希伯來與希臘手稿中不同；查資料時請先確認。",
         '<span class="pending">待核</span> CRIMOND 曲調作者；Calvin 原句出處；華人教會的詩篇詩傳統。'])

    s6 = std_s6(steps4(("看", "練習 A：認類型"), ("玩", "配對小遊戲"), ("說", "練習 B：討論"), ("備", "練習 C：備課")),
                ("① 練習 A：讀一篇詩篇 · 5 分鐘 · 個人", "選一篇你熟悉的詩篇，問：它是讚美、哀歌、感恩，還是智慧？哪一句讓你這樣判斷？再問：站內有沒有改寫這篇的聖詩？",
                 "我選的詩篇是……我認為它是……因為……"),
                ("② 配對小遊戲：這句話說的是什麼？", "答案取自 3.2 與維基 Psalms（第一層「可核對」）。"),
                ("③ 練習 B：小組討論 · 10 分鐘 · 小組", "你們教會唱詩篇多嗎？是整篇唱、還是唱改寫的聖詩？會眾更喜歡哪一種？", "我們的討論記錄……"),
                ("④ 練習 C：備課 · 20 分鐘 · 教者", "設計 10 分鐘的「同一篇詩篇、三種呈現」活動：和合本朗讀、韻文詩篇、現代改寫聖詩，讓學員比較。"),
                '<a href="C01-5-exegesis.html">打開 C01.5 釋經 →</a>',
                [("詩篇分幾卷？", "五卷；每卷結尾有一首頌讚（維基）。"),
                 ("希伯來文書名是什麼意思？", "Tehillim，意思是「讚美」（維基）。"),
                 ("1562 年的日內瓦詩篇有什麼特別？", "第一次出版 150 篇都有韻文版（維基）。"),
                 ("詩篇的作者怎樣答？", "學界與教會傳統看法不同；本站不裁決，先讀經文與註釋。")],
                [("C01-5-exegesis.html", "同門 · 下一科", "C01.5 釋經", "怎樣讀一篇詩篇"),
                 ("C01-3-biblical-poetry.html", "同門 · 回看", "C01.3 聖經詩歌", "希伯來詩的特色"),
                 ("C04-1-hymn-based-devotion.html", "跨門 · 信仰", "C04.1 以詩歌靈修", "用詩篇祈禱")] + STD_NEXT_TAIL)
    pairs = [("詩篇分成幾部分，每部分結尾有頌讚", "五卷"), ("希伯來文書名，意思是「讚美」", "Tehillim"),
             ("把詩篇譯成可唱的韻文", "韻文詩篇"), ("1562 年完成 150 篇的詩篇集", "日內瓦詩篇"),
             ("希伯來與希臘手稿的詩篇編號大多相差一", "詩篇編號不同")]
    opts = ["五卷", "Tehillim", "韻文詩篇", "日內瓦詩篇", "詩篇編號不同"]
    return finish(p, s1, s2, p["s3"], p["s4"], s5, s6, pairs, opts)
