# -*- coding: utf-8 -*-
from gold_lib import *

FILE = "F01-one-song-many-disciplines-workshop.html"

L_AG = en("英維基 Amazing Grace", wiki_en("Amazing_Grace"))
L_AG_ZH = zh("中維基 奇異恩典", wiki_zh("奇異恩典"))
L_OLNEY = en("英維基 Olney Hymns", wiki_en("Olney_Hymns"))
L_NEWTON = en("英維基 John Newton", wiki_en("John_Newton"))
L_HHH = en("英維基 Holy, Holy, Holy!", wiki_en("Holy,_Holy,_Holy!_Lord_God_Almighty"))
L_SGA = en("英維基 Second Great Awakening", wiki_en("Second_Great_Awakening"))


def build():
    p = dict(code="F01", door="SYNTH", zh="一歌多學工作坊", en="One Song, Many Disciplines Workshop", type_label="SYNTH 綜合工作坊型",
             lens_badge="看法 01–15 · 全部", route_badge="站內路線：一首歌七扇門（待編號）")
    p["lead"] = ("同一首詩，音樂老師看到曲調，文學老師看到字句，神學老師看到經文，牧師看到主日，探訪同工看到某一位長者的臉。"
                 "這一科用《奇異恩典》做「貫穿」：一次只選一首歌，把學過的各扇門串成一張觀察表。")
    hook = "我們唱「奇異恩典，何等甘甜」的時候，是在唱一首 1779 年出版、卻在 1835 年才配上今天這個曲調的詩——你還能看見多少扇門？"
    p["opening"] = opening(
        hook,
        '<blockquote>Amazing grace! how sweet the sound,<br>That saved a wretch like me!<br>I once was lost, but now am found,<br>Was blind, but now I see.</blockquote>'
        '<p class="zh-t">John Newton，1779 年首次出版於 Olney Hymns（英文原詞，公有領域）。站內詩頁題為「奇異恩典」。</p>',
        '<p style="margin:0 0 6px">%s %s Tabernacle Choir《Amazing Grace》</p>'
        '<p style="margin:0 0 6px">%s %s 《Hymn History：Olney Hymns, Newton and Cowper》（David Duerr）<span class="pending">內容未逐字核對，只供參考</span></p>'
        '<p class="zh-t">先聽詩班，再看第二個影片的標題，想一想：這首詩背後有一個教會、一位牧師、一個小鎮。<br>'
        '<b>提醒：</b>第一個影片來自末世聖徒教會（摩門教）詩班，這裡只用來聽此詩的音樂，不代表認同其教義。</p>'
        '<div class="player" data-player></div>' % (
            yt_btn("C2arm5ydeJc"), med("YouTube", yt_url("C2arm5ydeJc")),
            yt_btn("0LjEfJ8xJ1A"), med("YouTube", yt_url("0LjEfJ8xJ1A"))),
        '<blockquote>弟兄們，這卻怎麼樣呢？你們聚會的時候，各人或有詩歌，或有教訓，或有啟示，或有方言，或有繙出來的話，凡事都當造就人。<br>—— 林前 14:26（和合本）</blockquote>'
        + bib("林前 14:26", "1 Corinthians 14:26"),
        '<blockquote>without a doubt the most famous of all the folk hymns</blockquote>'
        '<p class="zh-t"><b>意譯：</b>毫無疑問，是所有民謠聖詩中最著名的一首。<br>—— 美國歷史學者 Gilbert Chase，轉引自 '
        + L_AG + '。這是維基引述的評語，名人原文尚待查證。<span class="pending">原文待核</span></p>')

    neighbors = [
        dict(label="A02.2 合唱", sub="音樂門 · 聲部", href="A02-2-choral-singing.html"),
        dict(label="B01.1 文學賞析", sub="文字門 · 慢讀", href="B01-1-literary-appreciation.html"),
        dict(label="C02.1 神論", sub="信仰門 · 神是誰", href="C02-1-doctrine-of-god.html"),
        dict(label="D01.3 詩歌選擇", sub="教會門 · 選詩", href="D01-3-song-selection.html"),
        dict(label="E03.12 長者牧養", sub="人生門 · 陪伴", href="E03-12-memory-ministry-with-the-elderly.html"),
        dict(label="0.2 學習地圖", sub="導論門 · 十五看法", href="0-2-learning-map-15-lenses.html"),
    ]
    svg1 = radial("d1", "一歌多學工作坊在學科山脈中的位置", "中間是 F01 一歌多學工作坊，周圍六科是各扇門的金級代表頁，方塊可以點。",
                  "F01 一歌多學", "你在這裡 · 串起各門", neighbors, color="#6b3fa0")
    s1 = figure(svg1, "<b>這科在山脈的位置：</b>F01 站在所有門的後面，不教新知識，而是把各門的金級代表頁串在一首歌上。方塊都可以點，先去任何一扇門都可以。") + """
<p><strong>一歌多學工作坊</strong>是一個「帶一首歌走一圈」的練習：選一首詩，輪流用音樂、文字、信仰、教會、人生五扇門各看一次，
最後寫下「這首詩對我們教會意味著什麼」。目的不是找出唯一答案，而是學會<strong>從不同角度看同一首歌</strong>。</p>
""" + cards([
        ("為什麼同工要學", "每個老師只擅長一個角度，但會眾面前是一首完整的詩。工作坊讓不同恩賜的同工坐在一起，用同一首歌互相補充。"),
        ("學完你能做什麼", "能帶一個 60 分鐘的小組，用一張觀察表把一首詩看五遍；能分辨哪些觀察可核對、哪些是詮釋、哪些還要查證。"),
        ("這科不做什麼", "不取代各門的專科；不評哪一個角度才對；不替任何教派下結論。"),
    ]) + """
<h3 style="color:#c2410c;margin:16px 0 4px">適合誰</h3>
<ul>
<li><strong>小白</strong>：先看第 2 段的「七扇門」圖與時間線，再選一扇門進去。</li>
<li><strong>教者／同工</strong>：用 3.2 的觀察表當工作坊講義，每人認領一扇門。</li>
<li><strong>學者</strong>：想查來源，請看第 5 段的證據三層與資料清單。</li>
</ul>
""" + callout("目前狀態：", "金級（AI 起草・自動檢查通過・未經人審）。連結、經文與影片已由程式逐一檢查；內容須牧者或老師審閱。")
    p["s1"] = s1

    # ---------- s2
    years = [(1748, "風暴中悔改"), (1764, "按立為牧師"), (1773, "新年講道"), (1779, "Olney Hymns 出版"), (1835, "配上 NEW BRITAIN")]
    parts = ['<svg viewBox="0 0 640 170" role="img" aria-labelledby="d2aT d2aD" width="640">',
             '<title id="d2aT">奇異恩典的時間線</title>',
             '<desc id="d2aD">時間線由 1748 年到 1835 年，標示五個年份：1748 風暴中悔改、1764 按立為牧師、1773 新年講道、1779 Olney Hymns 出版、1835 配上 NEW BRITAIN 曲調。</desc>',
             '<line x1="40" y1="70" x2="600" y2="70" stroke="#6b5fa8" stroke-width="4" stroke-linecap="round"/>']
    cols = ["#c2410c", "#be185d", "#6d28d9", "#0e7490", "#15803d"]
    for i, ((yr, txt), c) in enumerate(zip(years, cols)):
        x = 70 + i * 125
        parts.append('<circle cx="%d" cy="70" r="14" fill="%s" stroke="#fff" stroke-width="3"/>' % (x, c))
        parts.append('<text x="%d" y="46" font-size="17" font-weight="800" fill="%s" text-anchor="middle">%d</text>' % (x, c, yr))
        parts.append('<text x="%d" y="112" font-size="13" font-weight="700" fill="#3b3470" text-anchor="middle">%s</text>' % (x, txt))
    parts.append('<text x="320" y="150" font-size="12" fill="#5b4fa3" text-anchor="middle">不是等比例時間線；年份取自維基「Amazing Grace」</text></svg>')
    door_q = [("MUSIC", "音樂", "用什麼曲調？"), ("TEXT", "文字", "用了什麼字？"), ("THEO", "信仰", "指向哪段經文？"),
              ("WORSHIP", "教會", "放在哪個位置？"), ("LIFE", "人生", "誰需要這首歌？"), ("INTRO", "導論", "用哪個看法？"),
              ("SYNTH", "綜合", "合起來怎麼說？")]
    g = ['<svg viewBox="0 0 640 190" role="img" aria-labelledby="d2bT d2bD" width="640">',
         '<title id="d2bT">一首歌的七扇門</title>',
         '<desc id="d2bD">七個彩色方塊，分別是音樂、文字、信仰、教會、人生、導論、綜合，每個方塊下面有一個提問。</desc>',
         '<g text-anchor="middle" font-weight="800">']
    for i, (k, nm, q) in enumerate(door_q):
        x = 12 + i * 90
        c = DOORS[k]["c"]
        g.append('<rect x="%d" y="30" width="82" height="86" rx="12" fill="%s" stroke="#fff" stroke-width="3"/>' % (x, c))
        g.append('<text x="%d" y="70" font-size="18" fill="#fff">%s</text>' % (x + 41, nm))
        g.append('<text x="%d" y="94" font-size="11" fill="#fff" font-weight="500">%s</text>' % (x + 41, k))
        g.append('<text x="%d" y="146" font-size="11.5" fill="%s">%s</text>' % (x + 41, DOORS[k]["dark"], q))
    g.append('</g><text x="320" y="178" font-size="12" fill="#5b4fa3" text-anchor="middle">同一首歌，換一扇門，就多看見一層</text></svg>')
    s2 = '<div class="dgrid">\n' + figure("\n".join(parts), "<b>圖 A · 時間線：</b>這首詩由 Newton 在 Olney 寫成，1779 年出版，1835 年才在美國配上今天最常用的曲調。維基列出的年份可核對。") + "\n" + figure(
        "\n".join(g), "<b>圖 B · 七扇門：</b>工作坊的方法是：同一首歌，輪流用不同的門問一句。這是教學設計（詮釋），不是研究結論。") + "\n</div>"
    s2 += callout("小提醒：", "維基寫「It is unknown if there was any music accompanying the verses」——也就是說，1773 年講道時這首詩有沒有配曲，並不清楚。工作坊裡請避免說得太肯定。", "warn")
    p["s2"] = s2

    # ---------- s3
    t = tree("一歌多學", [
        ("一首歌", ["選一首會眾熟悉的", "查清楚作者與年份", "打開站內詩頁"]),
        ("五扇門", ["音樂：曲調與聲部", "文字：字句與手法", "信仰：經文與教義", "教會：場合與位置", "人生：誰需要它"]),
        ("整合", ["寫一頁觀察表", "分辨可核對與詮釋", "帶回教會討論"]),
    ])
    r31 = [
        ["選歌<div class=\"en-s\">Choosing</div>", "不知道選哪首才適合做工作坊", "林前 14:26", "Amazing Grace",
         evc(1, [L_AG, bib("林前14:26", "1 Corinthians 14:26")])],
        ["曲調與版本<div class=\"en-s\">Tunes</div>", "不知道今天的曲調是不是原來的", "—", "Amazing Grace",
         evc(1, [L_AG, L_OLNEY])],
        ["詞的來歷<div class=\"en-s\">Origins</div>", "不知道詩是為什麼場合寫的", "代上 17:16–17", "Amazing Grace",
         evc(1, [L_AG, bib("代上17:16-17", "1 Chronicles 17:16-17")])],
        ["跨門整合<div class=\"en-s\">Integration</div>", "各科各自為政，串不起來", "—", "兩首對照",
         evc(2, [en("英維基 Hymnology", wiki_en("Hymnology"))], "詮釋（本站設計）")],
        ["工作坊流程<div class=\"en-s\">Workshop design</div>", "不知道 60 分鐘怎麼排", "—", "（見 6）",
         evc(3, ["本流程尚未在教會現場試過"], "待查證")],
        ["多語與跨文化<div class=\"en-s\">Cross-culture</div>", "不知道各文化怎樣唱同一首詩", "—", "—",
         evc(3, ["尚未逐一查證各語言版本"], "待查證")],
    ]
    sub31 = sub("3.1 子題表", table(["子題（中文 · English）", "學習痛點", "經文起點", "實例", "證據 · 查證連結"], r31)
                + '<p style="font-size:13px;color:#3b3470">%s（%s）：只確認「網頁存在、主題相符」。<b>該頁是否完全支持這一句話，請你自己點開核對</b>。</p>' % (vf("連結已由程式檢查可開"), VERIFIED_DATE))
    r32 = [
        ["音樂 MUSIC", "它配過什麼曲調？", "維基：曾與超過 20 種旋律相配，1835 年配上 NEW BRITAIN，是今天最常唱的", "A02.2 合唱", evc(1, [L_AG, L_OLNEY])],
        ["文字 TEXT", "有哪些對比與重複？", "「I once was lost, but now am found, / Was blind, but now I see」：兩組對比（lost/found、blind/see）（本站觀察）", "B01.1 文學賞析", evc(2, [L_AG], "詮釋（文字觀察）")],
        ["信仰 THEO", "它指向哪段經文？", "維基：此詩在 Olney Hymns 中的原題是「1 Chronicles 17:16–17, Faith's Review and Expectation」", "C02.1 神論", evc(1, [L_AG, bib("代上17:16-17", "1 Chronicles 17:16-17")])],
        ["教會 WORSHIP", "放在哪裡、誰在唱？", "維基：詩為 Olney 教會聚會而寫；Newton 與 Cowper 1768 年起辦每週禱告會", "D01.3 詩歌選擇", evc(1, [L_AG, L_OLNEY])],
        ["人生 LIFE", "誰的故事、誰需要？", "維基：Newton 1748 年在風暴中向神呼求；曾涉足奴隸貿易，後成為廢奴主義者", "E03.12 長者牧養", evc(1, [L_AG, L_NEWTON])],
        ["導論 INTRO", "用哪個看法開始？", "十五看法可作選擇題：先挑兩三個看法，再往下深入", "0.2 學習地圖", evc(2, [internal_links([("0-2-learning-map-15-lenses.html", "站內 0.2")])], "詮釋（本站設計）")],
    ]
    sub32 = sub("3.2 一首歌貫穿各門的觀察表：《Amazing Grace》", "<p>每一列是一扇門的一個觀察。<b>「可核對」欄的事實來自維基（英文）；「詮釋」是本站編輯的讀法。</b>工作坊時，每位同工認領一列。</p>"
                + table(["門", "問一個問題", "在《Amazing Grace》裡看到", "去哪一科深入", "證據 · 查證連結"], r32)
                + callout("界線：", "維基的「Amazing Grace」條目篇幅長，上表只摘取與工作坊有關的幾點。要引用時請回到原頁逐句核對。", "warn"),
                block_tag="科型專屬 · SYNTH")
    p["s3"] = t + "\n" + sub31 + "\n" + sub32

    # ---------- s4
    c1 = hymn_card("奇異恩典", "Amazing Grace", "hymn_most_0121", [
        ("詞", "John Newton（1779，Olney Hymns）"), ("今日常配曲調", "NEW BRITAIN（1835 年起）"), ("在美國", "第二次大覺醒期間廣泛使用")],
        vf("作者、出版年份、曲調、原題、第二次大覺醒") + "：見 " + L_AG + " " + L_OLNEY,
        extra_links=' &nbsp;·&nbsp; <a href="../lessons/lesson_amazing_grace.html">站內課：Amazing Grace →</a>')
    c2 = hymn_card("聖哉三一", "Holy, Holy, Holy! Lord God Almighty", "hymn_most_0102", [
        ("詞", "Reginald Heber（1783–1826）"), ("曲調", "NICAEA（J. B. Dykes）"), ("首次出版", "1826（身後）")],
        vf("作者、曲調、為三一主日而寫、首次出版年份") + "：見 " + L_HHH,
        extra_links=' &nbsp;·&nbsp; <a href="../units/unit12.html">第 12 課：禮拜・牧養 →</a>')
    f1 = flow([("① 選一首", "先查作者與年份"), ("② 各認一門", "每人一列觀察"), ("③ 對照", "放兩首詩比一比"), ("④ 合起來", "寫一頁帶回教會")], "#be185d")
    r41 = [
        ["作者", "John Newton", "Reginald Heber", evc(1, [L_AG, L_HHH])],
        ["年份", "1779（Olney Hymns）", "1826（身後首次出版）", evc(1, [L_OLNEY, L_HHH])],
        ["為什麼寫", "為 Olney 教會聚會；維基說是為新年講道而寫（1773）", "為三一主日而寫", evc(1, [L_AG, L_HHH])],
        ["經文背景", "代上 17:16–17", "啟 4:8–11；賽 6:3", evc(1, [L_AG, L_HHH, bib("啟4:8", "Revelation 4:8")])],
        ["今日常配曲調", "NEW BRITAIN（1835 年起）", "NICAEA（Dykes）", evc(1, [L_AG, L_HHH])],
        ["詩的口吻（本站觀察）", "「我」的見證：lost → found", "「我們」加入永恆的歌；維基：不是「由我們開始讚美」", evc(2, [L_AG, L_HHH], "詮釋（口吻對比）")],
    ]
    sub41 = sub("4.1 兩首詩對照", table(["項目", "Amazing Grace", "Holy, Holy, Holy", "證據 · 查證連結"], r41))
    sub42 = sub("4.2 三個觀察重點", """<ol>
<li><strong>同一首詩的曲調可以換。</strong>《Amazing Grace》維基記載與超過 20 種旋律相配，1835 年才配上 NEW BRITAIN。所以「這首詩的曲調」是歷史累積的結果。<span class="ev l1">可核對</span></li>
<li><strong>兩首詩的出發點不同。</strong>一首是個人見證（我曾失喪），一首是邀請會眾加入天上的敬拜；因此在崇拜中的位置也不同（見 D01.3）。<span class="ev l2">詮釋（本站觀察）</span></li>
<li><strong>一個小組，五種恩賜。</strong>音樂、文字、信仰、教會、人生各認一列，彼此補充，比一個人講完更能看見全貌。<span class="ev l2">詮釋（教學設計）</span></li>
</ol>""")
    p["s4"] = c1 + "\n" + c2 + "\n" + f1 + "\n" + sub41 + "\n" + sub42

    # ---------- s5
    ev3 = evidence_three(
        "Amazing Grace 的出版年份、原題、曲調、Olney 的背景、Newton 的生平（維基）；Holy, Holy, Holy 的作者、年份與經文背景（維基）；林前 14:26 與代上 17:16–17 的經文。",
        "「七扇門」的分法；「觀察表」的問法；兩首詩的「口吻」對比；「五種恩賜」的工作坊設計。",
        "工作坊流程是否適合各教會；不同語言版本與曲調的使用情況；影片中陳述的歷史細節（Hymn History 影片尚未逐字核對）。")
    internal = [
        '<a href="../lessons/lesson_amazing_grace.html">站內課：Amazing Grace</a>',
        '<a href="../hymn_amazing_grace.html">站內：Amazing Grace 專頁</a>',
        '<a href="../use_leading_amazing_grace.html">站內：帶領 Amazing Grace</a>',
        '<a href="../use_week_pack.html">站內：一週教學包</a>',
        '<a href="0-2-learning-map-15-lenses.html">0.2 學習地圖與十五稜鏡</a>',
    ]
    external = [
        '<a href="%s" target="_blank" rel="noopener">Wikipedia：Amazing Grace</a> · <a href="%s" target="_blank" rel="noopener">中文：奇異恩典</a> %s' % (wiki_en("Amazing_Grace"), wiki_zh("奇異恩典"), OK),
        '<a href="%s" target="_blank" rel="noopener">Wikipedia：Olney Hymns</a> %s' % (wiki_en("Olney_Hymns"), OK),
        '<a href="%s" target="_blank" rel="noopener">Wikipedia：John Newton</a> %s' % (wiki_en("John_Newton"), LINKOK),
        '<a href="%s" target="_blank" rel="noopener">Wikipedia：Holy, Holy, Holy! Lord God Almighty!</a> %s' % (wiki_en("Holy,_Holy,_Holy!_Lord_God_Almighty"), OK),
        '<a href="%s" target="_blank" rel="noopener">Wikipedia：Second Great Awakening</a> %s' % (wiki_en("Second_Great_Awakening"), LINKOK),
        '<a href="%s" target="_blank" rel="noopener">BibleGateway 和合本：歷代志上 17 章</a>' % href_attr(bg_url("1 Chronicles 17")),
    ]
    media_items = [
        yt_btn("C2arm5ydeJc") + ' <a href="%s" target="_blank" rel="noopener">Tabernacle Choir：Amazing Grace</a> %s <span class="pending">末世聖徒教會詩班，只供聽音樂</span>' % (yt_url("C2arm5ydeJc"), OK),
        yt_btn("0LjEfJ8xJ1A") + ' <a href="%s" target="_blank" rel="noopener">Hymn History：The Olney Hymns, Newton and Cowper（David Duerr）</a> %s <span class="pending">內容未逐字核對</span>' % (yt_url("0LjEfJ8xJ1A"), OK),
        '<a href="../yt_library.html">聖詩影音庫（站內）</a>',
    ]
    files = ["一歌多學觀察表（空白，可列印） %s" % ev(3, "待製作"),
             "工作坊主持人手冊（60 分鐘版） %s" % ev(3, "待製作")]
    sub51 = sub("5.1 證據三層", ev3)
    sub52 = sub("5.2 找資料（站內 · 站外 · 媒體 · 課件）", resources(internal, external, media_items, files), sid="s52")
    sub53 = sub("5.3 術語（中文 · English）", terms([
        "一歌多學 · One song many lenses", "工作坊 · Workshop", "觀察表 · Observation table", "民謠聖詩 · Folk hymn", "曲調 · Tune",
        "歌集 · Hymnal", "原題 · Original title", "大覺醒 · Great Awakening", "禱告會 · Prayer meeting", "見證 · Testimony",
        "整合 · Integration", "版本 · Version"]))
    sub54 = sub("5.4 教派界線與待查證清單", """<ul>
<li>《Amazing Grace》在各教派的位置不同：有的用於赦罪確據，有的用於見證或講道之後；本頁不替任何教派決定。</li>
<li>維基的條目會被編輯更新；引用時請回到原頁，並記下查閱日期。</li>
<li><span class="pending">待核</span> 工作坊流程在教會現場的可行性；Hymn History 影片的細節；不同語言版本的曲調使用。</li>
<li>Gilbert Chase 的評語為維基轉引；若要在教材中引用，請查證原書。</li>
<li>AI 起草內容不是神學或音樂權威，須由牧者與老師審閱後才可作教材使用。</li>
</ul>""")
    p["s5"] = sub51 + "\n" + sub52 + "\n" + ADDER_HTML + "\n" + sub53 + "\n" + sub54

    # ---------- s6
    steps_f = flow([("① 認 · 5 分鐘", "練習 A：認領一扇門"), ("② 玩 · 3 分鐘", "七門配對小遊戲"), ("③ 說 · 20 分鐘", "練習 B：小組輪流"), ("④ 備 · 30 分鐘", "練習 C：寫一頁")], "#15803d")
    exA = exercise("A", "① 練習 A：認領一扇門 · 5 分鐘 · 個人",
                   "從 3.2 的觀察表選一列（一扇門），打開對應的科，讀 5 分鐘，寫下你看到的一個發現。",
                   "我選的門是……我看到……")
    game = sub("② 七門配對小遊戲：這個觀察屬於哪扇門？", '<div class="game" id="game"></div>\n<button class="btn primary" id="gCheck" type="button">對答案</button>\n'
               '<button class="btn" id="gReset" type="button">重來</button>\n<div class="game-msg" id="gMsg"></div>\n'
               '<p style="font-size:13px;color:#3b3470">答案取自 3.2 的觀察表（維基與經文）；同一個觀察也可以同時屬於多扇門，這裡只選最貼近的一個。</p>')
    exB = exercise("B", "③ 練習 B：小組輪流 · 20 分鐘 · 小組",
                   "每人用一分鐘說「我這扇門看到什麼」，其他人只問一句：「你怎麼知道？」（可核對、詮釋、待查證）。然後大家一起回答：這首詩對我們教會意味著什麼？",
                   "我們的整合是……")
    exC = sub("④ 練習 C：備課 · 30 分鐘 · 教者", '<div class="ex"><p>用另一首詩（例如《聖哉三一》）做同樣的觀察表，寫成一頁 A4，備作下次工作坊的講義。'
              '<br>可以先從 <a href="D01-3-song-selection.html">D01.3 詩歌選擇</a> 找位置，再回到 <a href="0-2-learning-map-15-lenses.html">0.2 學習地圖</a> 選看法。</p></div>')
    qa = sub("自我檢核", qa_block([
        ("維基說《Amazing Grace》1779 年出版在哪裡？", "Newton 與 Cowper 的 Olney Hymns。"),
        ("今天最常配這首詩的曲調是什麼？從哪一年起？", "NEW BRITAIN，1835 年起（維基）。"),
        ("這首詩在 Olney Hymns 裡的原題是什麼？", "「1 Chronicles 17:16–17, Faith's Review and Expectation」。"),
        ("為什麼工作坊要分「可核對、詮釋、待查證」？", "因為不同角度看到的東西，有的是事實、有的是讀法、有的還沒查清楚，混在一起會誤導會眾。"),
    ]))
    nxt = next_cards([
        ("0-2-learning-map-15-lenses.html", "導論門", "0.2 學習地圖", "十五看法一覽"),
        ("D01-3-song-selection.html", "教會門", "D01.3 詩歌選擇", "選詩五問"),
        ("A02-2-choral-singing.html", "音樂門", "A02.2 合唱", "四個聲部"),
        ("../learn_landing.html", "回科目庫", "學聖詩 · 七門", "回七門總覽看其他科"),
        ("../landing.html", "回樂以載道", "總地圖", "換一首詩或換一個方向"),
    ])
    p["s6"] = steps_f + "\n" + exA + "\n" + game + "\n" + exB + "\n" + exC + "\n" + qa + "\n" + PLAN_HTML + '\n<h3 style="color:#15803d;margin:18px 0 4px">下一站</h3>\n' + nxt

    p["pairs"] = [("曾與超過 20 種旋律相配，1835 年配上 NEW BRITAIN", "音樂"),
                  ("lost/found、blind/see 兩組對比", "文字"),
                  ("原題指向代上 17:16–17（大衛：我是誰）", "信仰"),
                  ("1768 年起每週禱告會；詩為教會聚會而寫", "教會"),
                  ("1748 年風暴後悔改，後來成為廢奴主義者", "人生")]
    p["opts"] = ["音樂", "文字", "信仰", "教會", "人生"]
    return p

