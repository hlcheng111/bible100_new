# -*- coding: utf-8 -*-
from gold_lib import *

FILE = "0-2-learning-map-15-lenses.html"

L_HYMNOLOGY = en("英維基 Hymnology", wiki_en("Hymnology"))
L_HHH = en("英維基 Holy, Holy, Holy!", wiki_en("Holy,_Holy,_Holy!_Lord_God_Almighty"))
L_AG = en("英維基 Amazing Grace", wiki_en("Amazing_Grace"))
L_TRIN = en("英維基 Trinity Sunday", wiki_en("Trinity_Sunday"))
L_SGA = en("英維基 Second Great Awakening", wiki_en("Second_Great_Awakening"))
L_OLNEY = en("英維基 Olney Hymns", wiki_en("Olney_Hymns"))


def prism_link(num):
    for n, name, fn, g in PRISMS:
        if n == num:
            return '<a href="../prisms/%s">看法 %s %s</a>' % (fn, n, name)
    raise KeyError(num)


def build():
    p = dict(code="0.2", door="INTRO", zh="學習地圖與十五稜鏡", en="Learning Map & 15 Lenses", type_label="INTRO 導論型",
             lens_badge="看法 01–15 · 全部", route_badge="站內路線：新手第一站（待編號）")
    p["lead"] = ("一首詩可以從十五個方向看：聖經、神學、文本、音樂、曲調、詞與曲、歷史、禮儀、教會、宣教、翻譯、牧養、教育、公共信仰、創作。"
                 "這一科是整個學科山脈的「地圖」：幫你分清四組、看懂十五個看法各問什麼，並用兩首詩示範「一首歌，三個看法」。")
    hook = "我們唱「聖哉、聖哉、聖哉」的時候，有人在想經文，有人在想曲調，有人在想主日——同一首歌，其實有很多種看法。"
    p["opening"] = opening(
        hook,
        '<blockquote>Holy, Holy, Holy! Lord God Almighty!<br>Early in the morning our song shall rise to thee;<br>'
        'Holy, Holy, Holy! Merciful and Mighty!<br>God in three Persons, blessed Trinity!</blockquote>'
        '<p class="zh-t">Reginald Heber（英文原詞，公有領域）。站內詩頁題為「聖哉三一」。</p>',
        '<p style="margin:0 0 6px">%s %s Tabernacle Choir《Holy, Holy, Holy! Lord God Almighty》</p>'
        '<p style="margin:0 0 6px">%s %s Tabernacle Choir《Amazing Grace》</p>'
        '<p class="zh-t">兩首都聽一遍，問自己：我最先注意到的是什麼？是詞、是曲、還是我自己的經驗？<br>'
        '<b>提醒：</b>兩個影片都來自末世聖徒教會（摩門教）詩班，這裡只用來聽音樂，不代表認同其教義。</p>'
        '<div class="player" data-player></div>' % (
            yt_btn("rT1oK3FfA3M"), med("YouTube", yt_url("rT1oK3FfA3M")),
            yt_btn("C2arm5ydeJc"), med("YouTube", yt_url("C2arm5ydeJc"))),
        '<blockquote>當用詩章、頌詞、靈歌，彼此對說，口唱心和的讚美主。<br>—— 弗 5:19（和合本）</blockquote>'
        + bib("弗 5:19", "Ephesians 5:19"),
        '<blockquote>Rather, it\'s two disciplines: one that studies the texts and follows the rules of literary scholarship, '
        'the other that is trained in music and follows the rules of musicology.</blockquote>'
        '<p class="zh-t"><b>意譯：</b>聖詩學其實是兩個學科：一個研究文本、依文學研究的規則；另一個受過音樂訓練、依音樂學的規則。<br>'
        '—— 英維基「Hymnology」條目對聖詩學的描述 ' + L_HYMNOLOGY + '。這是維基的描述，<b>不是名人原話</b>；名人引文待補。<span class="pending">名人引文待補</span></p>')

    neighbors = [
        dict(label="0.1 甚麼是實用聖詩學", sub="先讀這一科", href="0-1-what-is-practical-hymnology.html"),
        dict(label="0.3 課程分級、教學法與評估", sub="怎樣學、怎樣量", href="0-3-levels-pedagogy-assessment.html"),
        dict(label="十五稜鏡總覽", sub="十五看法一覽", href="../prisms/index.html"),
        dict(label="F01 一歌多學", sub="把各門串起來", href="F01-one-song-many-disciplines-workshop.html"),
        dict(label="D01.3 詩歌選擇", sub="一個實用示範", href="D01-3-song-selection.html"),
        dict(label="學聖詩入口", sub="四扇門總覽", href="../door_learn.html"),
    ]
    svg1 = radial("d1", "學習地圖在學科山脈中的位置", "中間是 0.2 學習地圖與十五稜鏡，周圍六個入口是鄰居，方塊可以點。",
                  "0.2 學習地圖", "你在這裡 · 十五看法", neighbors, color="#b7791f")
    s1 = figure(svg1, "<b>這科在山脈的位置：</b>0.2 是導論門的地圖，先讀 0.1 知道甚麼是實用聖詩學，再來這裡看十五個看法；之後去各門深入。方塊都可以點。") + """
<p><strong>十五稜鏡（十五個看法）</strong>是本站看一首聖詩的方法：同一首詩像一塊稜鏡，從不同角度看，會照出不同的光。
這些看法分成四組：<strong>讀懂</strong>（01–03）、<strong>唱懂</strong>（04–06）、<strong>放進時空</strong>（07–11）、<strong>帶人用</strong>（12–15）。
你不需要一次看完十五個，只要每次選兩三個。</p>
""" + cards([
        ("為什麼要先學這張地圖", "聖詩學科很多，容易迷路。先有一張十五看法的地圖，你就知道每一科是在回答哪一類問題。"),
        ("學完你能做什麼", "能說出四組與十五個看法的名字；能為一首常唱的詩挑出三個看法；知道要往哪一扇門深入。"),
        ("這科不做什麼", "不替任何一個看法排高低；不要求一次學完；不把「十五」當成神學結構。"),
    ]) + """
<h3 style="color:#c2410c;margin:16px 0 4px">適合誰</h3>
<ul>
<li><strong>小白</strong>：先看第 2 段的輪盤圖，點一個你有興趣的看法進去。</li>
<li><strong>教者</strong>：備課時，用 3.2 的速查表為一首詩選三個看法。</li>
<li><strong>學者</strong>：想查來源，請看第 5 段的證據三層與資料清單。</li>
</ul>
""" + callout("目前狀態：", "金級（AI 起草・自動檢查通過・未經人審）。連結、經文與影片已由程式逐一檢查；「十五看法」是本站的教學框架，不是學界公認的標準分類。")
    p["s1"] = s1

    # ---------- s2
    wheel = wheel15("d2w", highlight=("03", "05", "08"), center=("一首歌", "十五種看法"))
    counts = [3, 3, 5, 4]
    bar = ['<svg viewBox="0 0 640 170" role="img" aria-labelledby="d2bT d2bD" width="640">',
           '<title id="d2bT">十五個看法分成四組</title>',
           '<desc id="d2bD">一條橫棒分四段：讀懂三個、唱懂三個、放進時空五個、帶人用四個，合共十五個。</desc>']
    x = 20
    for (gname, gcol), n in zip(PRISM_GROUPS, counts):
        w = n * 40
        bar.append('<rect x="%d" y="40" width="%d" height="56" rx="10" fill="%s" stroke="#fff" stroke-width="3"/>' % (x, w - 4, gcol))
        bar.append('<text x="%d" y="74" font-size="16" font-weight="800" fill="#fff" text-anchor="middle">%s</text>' % (x + (w - 4) / 2, gname))
        bar.append('<text x="%d" y="120" font-size="13" font-weight="700" fill="%s" text-anchor="middle">%d 個</text>' % (x + (w - 4) / 2, gcol, n))
        x += w
    bar.append('<text x="320" y="156" font-size="12" fill="#5b4fa3" text-anchor="middle">3 + 3 + 5 + 4 = 15</text></svg>')
    s2 = '<div class="dgrid">\n' + figure(wheel, "<b>圖 A · 輪盤：</b>中間是一首歌，外圈是十五個看法，四種顏色代表四組。每個圓都可以點進去。"
                                         "金色圈是下面第 4 段示範用到的三個看法：03 文本、05 曲調、08 禮儀。") + "\n" + figure(
        "\n".join(bar), "<b>圖 B · 四組：</b>讀懂（聖經、神學、文本）→ 唱懂（音樂、曲調、詞與曲）→ 放進時空（歷史、禮儀、教會、宣教、翻譯）→ 帶人用（牧養、教育、公共信仰、創作）。"
        "這是本站的分組（詮釋），學界沒有統一的分法。") + "\n</div>"
    s2 += callout("小提醒：", "維基說，聖詩學其實是研究文本與研究音樂的兩個學科湊在一起。十五個看法就是把這兩邊再加上歷史、教會、牧養等角度，是教學用的地圖，不是標準答案。", "warn")
    p["s2"] = s2

    # ---------- s3
    t = tree("十五稜鏡", [
        ("讀懂", ["01 聖經", "02 神學", "03 文本"]),
        ("唱懂", ["04 音樂", "05 曲調", "06 詞與曲"]),
        ("放進時空", ["07 歷史", "08 禮儀", "09 教會", "10 宣教", "11 翻譯"]),
        ("帶人用", ["12 牧養", "13 教育", "14 公共信仰", "15 創作"]),
    ])
    r31 = [
        ["十五看法怎麼用<div class=\"en-s\">How to use</div>", "十五個太多，不知道從哪開始", "弗 5:19", "Holy, Holy, Holy",
         evc(2, [prism_link("03"), L_HYMNOLOGY], "詮釋（本站框架）")],
        ["聖詩學是什麼<div class=\"en-s\">Hymnology</div>", "不知道這門學問在研究什麼", "—", "—",
         evc(1, [L_HYMNOLOGY, en("英維基 Hymn", wiki_en("Hymn"))])],
        ["一首歌，三個看法<div class=\"en-s\">Three lenses</div>", "不知道怎樣為一首詩挑看法", "—", "兩首詩示範（見 4）",
         evc(2, [L_HHH, L_AG], "詮釋（本站示範）")],
        ["四組怎麼分<div class=\"en-s\">Four groups</div>", "分不清哪些看法在問哪類問題", "—", "（見圖 B）",
         evc(2, [internal_links([("../prisms/index.html", "站內十五稜鏡總覽")])], "詮釋（本站分組）")],
        ["從哪扇門深入<div class=\"en-s\">Where next</div>", "挑好看法後，不知道去哪一科", "—", "（見 3.2）",
         evc(2, [internal_links([("../learn_landing.html", "站內科目庫 · 七門")])], "詮釋（本站對照）")],
        ["與其他學派的分法<div class=\"en-s\">Other frameworks</div>", "不知道別人怎樣把聖詩學分類", "—", "—",
         evc(3, ["尚未逐一查證其他分法"], "待查證")],
    ]
    sub31 = sub("3.1 子題表", table(["子題（中文 · English）", "學習痛點", "經文起點", "實例", "證據 · 查證連結"], r31)
                + '<p style="font-size:13px;color:#3b3470">%s（%s）：只確認「網頁存在、主題相符」。<b>該頁是否完全支持這一句話，請你自己點開核對</b>。</p>' % (vf("連結已由程式檢查可開"), VERIFIED_DATE))
    q = {
        "01": ("這首詩引用或呼應哪段經文？", "C01-1-biblical-background.html", "C01.1 聖經背景"),
        "02": ("這首詩在說什麼教義？", "C02-1-doctrine-of-god.html", "C02.1 神論"),
        "03": ("用了什麼字句與手法？", "B01-1-literary-appreciation.html", "B01.1 文學賞析"),
        "04": ("聲部與音域怎樣安排？", "A02-2-choral-singing.html", "A02.2 合唱"),
        "05": ("用什麼曲調？曲調從哪來？", None, None),
        "06": ("字和音怎樣貼在一起？", "B02-2-text-tune-matching.html", "B02.2 詞曲配合"),
        "07": ("什麼年代、什麼處境寫成？", None, None),
        "08": ("在崇拜的哪個位置、哪個節期用？", "D01-1-order-of-worship-liturgy.html", "D01.1 崇拜流程"),
        "09": ("教會怎樣選、怎樣帶？", "D01-3-song-selection.html", "D01.3 詩歌選擇"),
        "10": ("跨文化、跨語言怎樣唱？", None, None),
        "11": ("翻譯時失去或得到什麼？", "B03-1-hymn-translation.html", "B03.1 聖詩翻譯"),
        "12": ("陪伴誰、安慰誰？", "E03-12-memory-ministry-with-the-elderly.html", "E03.12 長者牧養"),
        "13": ("怎樣教、怎樣學？", "D02-9-congregational-music-education.html", "D02.9 會眾音樂教育"),
        "14": ("在社會與公共領域怎樣發聲？", None, None),
        "15": ("我想自己寫或改編。", "B02-3-hymn-writing.html", "B02.3 聖詩寫作"),
    }
    r32 = []
    for num, name, fn, g in PRISMS:
        ques, rel_fn, rel_name = q[num]
        rel = '<a href="%s">%s</a>' % (rel_fn, rel_name) if rel_fn else "（尚無金級代表頁）"
        r32.append(["%s %s<div class=\"en-s\">%s</div>" % (num, name, PRISM_GROUPS[g][0]), ques, rel, evc(2, [prism_link(num)], "詮釋（本站框架）")])
    sub32 = sub("3.2 十五看法速查表", "<p>每一列是一個看法：它問什麼、去哪一科深入。<b>「問什麼」是本站編輯的教學問法，屬詮釋；</b>連到各稜鏡頁，可核對本站內容。</p>"
                + table(["看法（組）", "這個看法問什麼", "去哪一科深入", "證據 · 查證連結"], r32)
                + callout("界線：", "「去哪一科」只列出目前已有金級代表頁或確實存在的科；其餘看法的科目對照還在整理，不要當成完整對應表。", "warn"),
                block_tag="科型專屬 · INTRO")
    p["s3"] = t + "\n" + sub31 + "\n" + sub32

    # ---------- s4
    c1 = hymn_card("聖哉三一", "Holy, Holy, Holy! Lord God Almighty", "hymn_most_0102", [
        ("詞", "Reginald Heber（1783–1826）"), ("曲調", "NICAEA（J. B. Dykes）"), ("首次出版", "1826（身後）")],
        vf("作者、曲調、為三一主日而寫、意譯啟 4:8–11") + "：見 " + L_HHH,
        extra_links=' &nbsp;·&nbsp; <a href="../units/unit10.html">第 10 課：聖詩神學 →</a>')
    c2 = hymn_card("奇異恩典", "Amazing Grace", "hymn_most_0121", [
        ("詞", "John Newton（1779，Olney Hymns）"), ("今日常配曲調", "NEW BRITAIN（1835 年起）")],
        vf("作者、出版年份、曲調、第二次大覺醒") + "：見 " + L_AG,
        extra_links=' &nbsp;·&nbsp; <a href="../lessons/lesson_amazing_grace.html">站內課：Amazing Grace →</a>')
    r41 = [
        ["03 文本", "詞意譯啟示錄 4:8–11；開頭一句同時呼應賽 6:3 與啟 4:8", "維基：reverent and faithful paraphrase of Revelation 4:8–11；opening line references Isaiah 6:3 and Revelation 4:8",
         evc(1, [L_HHH, bib("啟4:8", "Revelation 4:8"), bib("賽6:3", "Isaiah 6:3")])],
        ["05 曲調", "NICAEA 曲調由 Dykes 作，收入 Hymns Ancient and Modern（1861）", "維基：set to the tune \"Nicaea\" by John Bacchus Dykes, in Hymns Ancient and Modern",
         evc(1, [L_HHH])],
        ["08 禮儀", "為三一主日而寫；維基說也可作一般讚美詩全年使用", "維基：Intended for use on Trinity Sunday；can also be used as a general hymn of praise",
         evc(1, [L_HHH, L_TRIN])],
    ]
    r42 = [
        ["02 神學", "原題指向代上 17:16–17：「Faith's Review and Expectation」", "維基：the title was \"1 Chronicles 17:16–17, Faith's Review and Expectation\"",
         evc(1, [L_AG, bib("代上17:16-17", "1 Chronicles 17:16-17")])],
        ["06 詞與曲", "與超過 20 種旋律相配，1835 年配上 NEW BRITAIN", "維基：associated with more than 20 melodies; in 1835 joined to New Britain",
         evc(1, [L_AG, L_OLNEY])],
        ["07 歷史", "1779 年出版於 Olney Hymns；第二次大覺醒期間在美國廣泛使用", "維基：debuted in print in 1779 in Olney Hymns; used extensively during the Second Great Awakening",
         evc(1, [L_AG, L_SGA])],
    ]
    sub41 = sub("4.1 《聖哉三一》：三個看法（03、05、08）", table(["看法", "看到什麼", "維基怎麼說（原文摘錄）", "證據 · 查證連結"], r41))
    sub42 = sub("4.2 《奇異恩典》：三個看法（02、06、07）", table(["看法", "看到什麼", "維基怎麼說（原文摘錄）", "證據 · 查證連結"], r42))
    sub43 = sub("4.3 三個觀察重點", """<ol>
<li><strong>同一首詩，挑不同的三個看法，就看到不同的東西。</strong>這就是十五稜鏡的用法：不是一次看完，而是每次轉一個角度。<span class="ev l2">詮釋（本站框架）</span></li>
<li><strong>每個看法都有可核對的部分。</strong>上面兩個表格的右欄，都是維基的原文摘錄，可點開自己對照。<span class="ev l1">可核對</span></li>
<li><strong>看法之間會互相提醒。</strong>知道《聖哉三一》是為三一主日而寫（08 禮儀），再看文本（03），就更容易讀出「邀請加入」的口吻。<span class="ev l2">詮釋（本站觀察）</span></li>
</ol>""")
    p["s4"] = flow([("① 挑一首詩", "例：聖哉三一"), ("② 轉到看法 03", "看文字與手法"), ("③ 轉到看法 05", "看曲調"), ("④ 轉到看法 08", "看崇拜位置")], "#be185d") + "\n" + c1 + "\n" + c2 + "\n" + sub41 + "\n" + sub42 + "\n" + sub43

    # ---------- s5
    ev3 = evidence_three(
        "兩首詩的作者、年份、曲調、原題、經文背景（維基）；聖詩學的定義（維基）；各稜鏡頁在本站的存在與標題。",
        "「十五看法」的選擇與分組；每個看法的「問什麼」；各看法對應哪一科；「一首歌三個看法」的示範。",
        "學界是否有類似的分類；其他聖詩學課程的框架；十五看法在不同教派教學中的適用性。")
    internal = [
        '<a href="../prisms/index.html">十五稜鏡總覽（站內）</a>',
        '<a href="0-1-what-is-practical-hymnology.html">0.1 甚麼是實用聖詩學</a>',
        '<a href="0-3-levels-pedagogy-assessment.html">0.3 層級、教學與評量</a>',
        '<a href="F01-one-song-many-disciplines-workshop.html">F01 一歌多學工作坊</a>',
        '<a href="../door_learn.html">學聖詩入口（站內）</a>',
        '<a href="../resource_selector.html">資源選擇器（站內）</a>',
    ]
    external = [
        '<a href="%s" target="_blank" rel="noopener">Wikipedia：Hymnology</a> %s' % (wiki_en("Hymnology"), OK),
        '<a href="%s" target="_blank" rel="noopener">Wikipedia：Hymn</a> · <a href="%s" target="_blank" rel="noopener">中文：聖詩</a> %s' % (wiki_en("Hymn"), wiki_zh("聖詩"), LINKOK),
        '<a href="%s" target="_blank" rel="noopener">Wikipedia：Holy, Holy, Holy! Lord God Almighty!</a> %s' % (wiki_en("Holy,_Holy,_Holy!_Lord_God_Almighty"), OK),
        '<a href="%s" target="_blank" rel="noopener">Wikipedia：Amazing Grace</a> · <a href="%s" target="_blank" rel="noopener">中文：奇異恩典</a> %s' % (wiki_en("Amazing_Grace"), wiki_zh("奇異恩典"), OK),
        '<a href="%s" target="_blank" rel="noopener">Wikipedia：Trinity Sunday</a> %s' % (wiki_en("Trinity_Sunday"), LINKOK),
        '<a href="%s" target="_blank" rel="noopener">Wikipedia：Olney Hymns</a> %s' % (wiki_en("Olney_Hymns"), OK),
        '<a href="%s" target="_blank" rel="noopener">BibleGateway 和合本：以弗所書 5 章</a>' % href_attr(bg_url("Ephesians 5")),
    ]
    media_items = [
        yt_btn("rT1oK3FfA3M") + ' <a href="%s" target="_blank" rel="noopener">Tabernacle Choir：Holy, Holy, Holy! Lord God Almighty</a> %s <span class="pending">末世聖徒教會詩班，只供聽音樂</span>' % (yt_url("rT1oK3FfA3M"), OK),
        yt_btn("C2arm5ydeJc") + ' <a href="%s" target="_blank" rel="noopener">Tabernacle Choir：Amazing Grace</a> %s <span class="pending">末世聖徒教會詩班，只供聽音樂</span>' % (yt_url("C2arm5ydeJc"), OK),
        '<a href="../yt_library.html">聖詩影音庫（站內）</a>',
    ]
    files = ["十五看法輪盤（A4 可列印） %s" % ev(3, "待製作"), "一首歌三個看法・空白表 %s" % ev(3, "待製作")]
    sub51 = sub("5.1 證據三層", ev3)
    sub52 = sub("5.2 找資料（站內 · 站外 · 媒體 · 課件）", resources(internal, external, media_items, files), sid="s52")
    sub53 = sub("5.3 術語（中文 · English）", terms([
        "稜鏡 · Lens / Prism", "聖詩學 · Hymnology", "聖詩創作 · Hymnody", "文本 · Text", "曲調 · Tune", "禮儀 · Liturgy",
        "教會年曆 · Church year", "牧養 · Pastoral care", "翻譯 · Translation", "公共信仰 · Public faith", "創作 · Making", "學習地圖 · Learning map"]))
    sub54 = sub("5.4 教派界線與待查證清單", """<ul>
<li>「十五看法」是本站的教學框架，學界沒有公認的標準分類；其他課程可能用不同的分法。</li>
<li>維基的「Hymnology」條目對聖詩學的描述是它自己的說法，不同學者可能有不同看法。</li>
<li><span class="pending">待核</span> 與其他聖詩學課程框架的對照；十五看法中「公共信仰」「宣教」兩組的金級代表頁。</li>
<li>各教派對「聖詩該怎樣用」的做法不同；十五看法只是提供角度，不替任何教派下結論。</li>
<li>AI 起草內容不是聖詩學或神學權威，須由老師或牧者審閱後才可作教材使用。</li>
</ul>""")
    p["s5"] = sub51 + "\n" + sub52 + "\n" + ADDER_HTML + "\n" + sub53 + "\n" + sub54

    # ---------- s6
    steps_f = flow([("① 挑 · 5 分鐘", "練習 A：為一首詩挑三個看法"), ("② 玩 · 3 分鐘", "問題配看法小遊戲"), ("③ 說 · 10 分鐘", "練習 B：小組討論"), ("④ 備 · 20 分鐘", "練習 C：備課")], "#15803d")
    exA = exercise("A", "① 練習 A：為一首詩挑三個看法 · 5 分鐘 · 個人",
                   "想一首你這週唱過的詩。從 3.2 的十五看法裡挑三個，各寫一個你想問的問題，再寫下答案在哪裡找。",
                   "我選的詩是……三個看法是……")
    game = sub("② 問題配看法小遊戲：這個問題屬於哪個看法？", '<div class="game" id="game"></div>\n<button class="btn primary" id="gCheck" type="button">對答案</button>\n'
               '<button class="btn" id="gReset" type="button">重來</button>\n<div class="game-msg" id="gMsg"></div>\n'
               '<p style="font-size:13px;color:#3b3470">答案取自 3.2 的速查表（本站框架，屬詮釋）。同一個問題有時可屬兩個看法，這裡只選最貼近的一個。</p>')
    exB = exercise("B", "③ 練習 B：小組討論 · 10 分鐘 · 小組",
                   "你們小組裡，誰最常用哪一個看法？最少用哪一個？如果要補上最少用的那一個，下次可以用哪一首詩示範？",
                   "我們的討論記錄……")
    exC = sub("④ 練習 C：備課 · 20 分鐘 · 教者", '<div class="ex"><p>選一首詩，用「一首歌，三個看法」寫成一頁講義：左邊寫看法與問題，右邊寫答案與出處（標明可核對、詮釋、待查證）。</p>'
              '<a href="F01-one-song-many-disciplines-workshop.html">想做整個工作坊？打開 F01 →</a></div>')
    qa = sub("自我檢核", qa_block([
        ("十五個看法分成哪四組？各有幾個？", "讀懂 3、唱懂 3、放進時空 5、帶人用 4，共 15 個。"),
        ("維基怎樣描述「聖詩學」？", "它其實是兩個學科：一個研究文本、依文學研究的規則；另一個受音樂訓練、依音樂學的規則。"),
        ("《Amazing Grace》1835 年發生了什麼？", "與 NEW BRITAIN 曲調配在一起，至今最常這樣唱（維基）。"),
        ("為什麼本頁說十五看法不是「標準分類」？", "因為它是本站的教學框架，不是學界公認的分類。"),
    ]))
    nxt = next_cards([
        ("0-1-what-is-practical-hymnology.html", "同門 · 先讀", "0.1 甚麼是實用聖詩學", "先知道這門學問"),
        ("0-3-levels-pedagogy-assessment.html", "同門 · 下一科", "0.3 課程分級、教學法與評估", "怎樣學、怎樣量"),
        ("F01-one-song-many-disciplines-workshop.html", "綜合門", "F01 一歌多學", "把各門串起來"),
        ("../learn_landing.html", "回科目庫", "學聖詩 · 七門", "回七門總覽看其他科"),
        ("../landing.html", "回樂以載道", "總地圖", "換一首詩或換一個方向"),
    ])
    p["s6"] = steps_f + "\n" + exA + "\n" + game + "\n" + exB + "\n" + exC + "\n" + qa + "\n" + PLAN_HTML + '\n<h3 style="color:#15803d;margin:18px 0 4px">下一站</h3>\n' + nxt

    p["pairs"] = [("這首詩引用或呼應哪段經文？", "01 聖經"),
                  ("四個聲部怎樣疊起來？", "04 音樂"),
                  ("放在主日崇拜的哪個位置？", "08 禮儀"),
                  ("探訪長者時唱哪首最安穩？", "12 牧養"),
                  ("我想自己寫一節新詞", "15 創作")]
    p["opts"] = ["01 聖經", "04 音樂", "08 禮儀", "12 牧養", "15 創作"]
    return p
