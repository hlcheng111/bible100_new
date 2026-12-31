# -*- coding: utf-8 -*-
from gold_lib import *

FILE = "D01-3-song-selection.html"

L_HHH = en("英維基 Holy, Holy, Holy!", wiki_en("Holy,_Holy,_Holy!_Lord_God_Almighty"))
L_RCL = en("英維基 Revised Common Lectionary", wiki_en("Revised_Common_Lectionary"))
L_TRIN = en("英維基 Trinity Sunday", wiki_en("Trinity_Sunday"))
L_WIS = en("英維基 When I Survey", wiki_en("When_I_Survey_the_Wondrous_Cross"))
L_ABIDE = en("英維基 Abide with Me", wiki_en("Abide_with_Me"))
L_OLD = en("英維基 Old Hundredth", wiki_en("Old_Hundredth"))
L_AG = en("英維基 Amazing Grace", wiki_en("Amazing_Grace"))
L_IIW = en("英維基 It Is Well with My Soul", wiki_en("It_Is_Well_with_My_Soul"))
L_VAN = web("Vanderbilt 讀經表（RCL 官方查詢）", "https://lectionary.library.vanderbilt.edu/")


def build():
    p = dict(code="D01.3", door="WORSHIP", zh="詩歌選擇", en="Song Selection", type_label="WORSHIP 教會禮儀型",
             lens_badge="看法 08 禮儀 · 09 教會 · 13 教育", route_badge="站內路線：主日崇拜（待編號）")
    p["lead"] = ("主日要唱哪幾首？這一科教你用「選詩五問」，從場合、經文、內容、會眾和位置，一步一步縮小範圍，而不是憑感覺挑。"
                 "你會看到五首常唱的詩，各自適合放在崇拜的哪個位置，以及這個建議有多少是可核對的、有多少是教學判斷。")
    hook = "我們唱「聖哉、聖哉、聖哉」的時候，有人想到三位一體，有人想到天上的敬拜——這首詩本來是為哪一個主日而寫的？"
    p["opening"] = opening(
        hook,
        '<blockquote>Holy, Holy, Holy! Lord God Almighty!<br>Early in the morning our song shall rise to thee;</blockquote>'
        '<p class="zh-t">Reginald Heber（英文原詞，公有領域）。站內詩頁題為「聖哉三一」。維基記載：這首詩是為三一主日而寫。</p>',
        '<p style="margin:0 0 6px">%s %s Tabernacle Choir《Holy, Holy, Holy! Lord God Almighty》</p>'
        '<p style="margin:0 0 6px">%s %s St. Olaf Cantorei 與會眾《Abide With Me》（晚上的詩）</p>'
        '<p class="zh-t">先聽一首開頭的詩、一首晚上的詩，問自己：如果放進主日崇拜，它們分別適合放在哪裡？<br>'
        '<b>提醒：</b>第一個影片來自末世聖徒教會（摩門教）詩班，這裡只用來聽此詩的音樂，不代表認同其教義。</p>'
        '<div class="player" data-player></div>' % (
            yt_btn("rT1oK3FfA3M"), med("YouTube", yt_url("rT1oK3FfA3M")),
            yt_btn("kkXI-8no9ZE"), med("YouTube", yt_url("kkXI-8no9ZE"))),
        '<blockquote>你們要向耶和華唱新歌！全地都要向耶和華歌唱！要向耶和華歌唱，稱頌他的名！天天傳揚他的救恩！'
        '在列邦中述說他的榮耀！在萬民中述說他的奇事！<br>—— 詩 96:1–3（和合本）</blockquote>'
        + bib("詩 96:1–3", "Psalm 96:1-3"),
        '<blockquote>The text does not "initiate praise", but is rather an invitation to join in an endless song.</blockquote>'
        '<p class="zh-t"><b>說明：</b>這是英維基對《Holy, Holy, Holy》的描述（意思是：這首詩不是「由我們開始」讚美，而是邀請我們加入一首永不止息的歌）；它是維基的評述，<b>不是名人原話</b>。'
        + " " + L_HHH + ' <span class="pending">名人引文待補</span></p>')

    neighbors = [
        dict(label="D01.1 崇拜流程", sub="崇拜有哪幾步", href="D01-1-order-of-worship-liturgy.html"),
        dict(label="D01.2 崇拜神學", sub="為什麼這樣敬拜", href="D01-2-theology-of-worship.html"),
        dict(label="D01.4 帶領詩歌", sub="誰帶、怎麼帶", href="D01-4-song-leading.html"),
        dict(label="D01.5 會眾參與", sub="全會眾一起唱", href="D01-5-congregational-participation.html"),
        dict(label="D01.6 詩歌與講道", sub="詩與道怎樣呼應", href="D01-6-hymns-preaching.html"),
        dict(label="D01.9 教會年曆", sub="節期與詩歌", href="D01-9-church-year-festivals.html"),
    ]
    svg1 = radial("d1", "詩歌選擇在學科山脈中的位置", "中間是 D01.3 詩歌選擇，周圍六科是鄰居，方塊可以點。",
                  "D01.3 詩歌選擇", "你在這裡 · 選詩五問", neighbors, color="#c2562d")
    s1 = figure(svg1, "<b>這科在山脈的位置：</b>選詩站在「崇拜怎麼排」（D01.1）與「怎麼帶會眾唱」（D01.4、D01.5）之中；"
                "要配合節期走 D01.9，要配合講道走 D01.6。方塊都可以點。") + """
<p><strong>詩歌選擇</strong>是為一次聚會挑出合適的詩，並決定放在哪一個位置。好的選詩不是挑「好聽的」，而是讓會眾在
<strong>對的時刻</strong>，唱出<strong>對的話</strong>，而且<strong>唱得到</strong>。</p>
""" + cards([
        ("為什麼同工要學", "每個主日都要選詩，但很少人教怎麼選。有一套固定的問法，新同工也能很快上手，也比較不會只選自己熟的那幾首。"),
        ("學完你能做什麼", "能用五個問題為一個主日縮小選詩範圍；能說出五首常唱詩各自適合的位置，並分辨哪些是歷史事實、哪些是教學建議。"),
        ("這科不做什麼", "不替任何教派規定崇拜程序；不評哪種風格才對；不教帶領技巧（見 D01.4）。"),
    ]) + """
<h3 style="color:#c2410c;margin:16px 0 4px">適合誰</h3>
<ul>
<li><strong>小白</strong>：先看第 2 段的「選詩五問」漏斗，再聽開場的兩首詩。</li>
<li><strong>教者／同工</strong>：備主日時，用 3.2 的位置表排出一個流程草稿，再到站內「主日排歌」工具試排。</li>
<li><strong>學者</strong>：想查來源，請看第 5 段的證據三層與資料清單。</li>
</ul>
""" + callout("目前狀態：", "金級（AI 起草・自動檢查通過・未經人審）。連結、經文與影片已由程式逐一檢查；選詩建議須由牧者或敬拜同工審閱。")
    p["s1"] = s1

    # ---------- s2
    fun = funnel([
        ("① 場合", "今天是什麼主日、節期？有沒有固定的讀經？"),
        ("② 經文", "講道或讀經的重點是什麼？哪些詩呼應它？"),
        ("③ 內容", "這首詩在說什麼？有沒有教義或用語要先看？"),
        ("④ 會眾", "會眾唱得到嗎？熟不熟？有沒有新來的人？"),
        ("⑤ 位置", "放在崇拜的哪一步？前後的詩接得上嗎？"),
    ])
    pos = ["開始", "讚美", "認罪", "恩典", "回應", "差遣"]
    colors = ["#c2410c", "#be185d", "#6d28d9", "#0e7490", "#15803d", "#3b4ba8"]
    parts = ['<svg viewBox="0 0 640 150" role="img" aria-labelledby="d2bT d2bD" width="640">',
             '<title id="d2bT">主日崇拜的六個位置</title>',
             '<desc id="d2bD">由左到右六個圓圈：開始、讚美、認罪、恩典、回應、差遣，以箭頭連成一條路。</desc>',
             '<g font-weight="800" text-anchor="middle">']
    for i, (nm, c) in enumerate(zip(pos, colors)):
        x = 60 + i * 104
        if i:
            parts.append('<line x1="%d" y1="70" x2="%d" y2="70" stroke="#6b5fa8" stroke-width="3"/>' % (x - 86, x - 36))
        parts.append('<circle cx="%d" cy="70" r="36" fill="%s" stroke="#fff" stroke-width="3"/><text x="%d" y="75" font-size="15" fill="#fff">%s</text>'
                     % (x, c, x, nm))
        parts.append('<text x="%d" y="132" font-size="12" fill="#3b3470" font-weight="600">%d</text>' % (x, i + 1))
    parts.append("</g></svg>")
    s2 = '<div class="dgrid">\n' + figure(fun, "<b>圖 A · 選詩五問：</b>由大到小，先問場合與經文，最後才問放哪裡。每一層都把選擇縮小一點。"
                                         "這是本站的教學框架（詮釋），不是任何教派的規定。") + "\n" + figure(
        "\n".join(parts), "<b>圖 B · 位置：</b>本站「主日排歌」工具把一個主日分成：開始、讚美、認罪、恩典、回應、差遣六個位置。"
        "這是便於排詩的分法；各教派、各教會的崇拜程序並不相同。") + "\n</div>"
    s2 += callout("小提醒：", "「五問」與「六個位置」是幫你排詩的工具，不是神學規定。實際的崇拜程序請依你所屬教會的傳統與牧者的帶領。", "warn")
    p["s2"] = s2

    # ---------- s3
    t = tree("詩歌選擇", [
        ("依據什麼選", ["節期與經文", "講道主題", "詩的內容", "會眾的處境"]),
        ("怎麼排", ["崇拜六個位置", "前後接得上", "調子與速度"]),
        ("要注意", ["會眾唱得到", "教義要查證", "版權與授權", "教派差異"]),
    ])
    r31 = [
        ["節期與經文選詩<div class=\"en-s\">Lectionary</div>", "不知道這個主日該唱什麼", "詩 96:1–3", "Holy, Holy, Holy",
         evc(1, [L_RCL, L_TRIN, L_VAN, bib("詩96:1-3", "Psalm 96:1-3")])],
        ["詩與經文的呼應<div class=\"en-s\">Hymn and Scripture</div>", "不知道這首詩背後引哪段經文", "啟 4:8", "Holy, Holy, Holy",
         evc(1, [L_HHH, bib("啟4:8", "Revelation 4:8"), bib("賽6:3", "Isaiah 6:3")])],
        ["崇拜中的位置<div class=\"en-s\">Placement</div>", "不知道詩該放前面還是後面", "路 24:29", "Abide With Me",
         evc(2, [L_ABIDE, bib("路24:29", "Luke 24:29")], "詮釋（位置建議）")],
        ["會眾唱得到<div class=\"en-s\">Singability</div>", "不知道哪首太高、太長或太新", "—", "（見 A02.2）",
         evc(1, [en("英維基 Vocal range", wiki_en("Vocal_range")), internal_links([("A02-2-choral-singing.html", "站內 A02.2 合唱")])])],
        ["教義與用語<div class=\"en-s\">Doctrine</div>", "不知道詩的內容是否合乎本教會的信仰", "加 6:14", "When I Survey",
         evc(1, [L_WIS, bib("加6:14", "Galatians 6:14")])],
        ["各教派的做法<div class=\"en-s\">Traditions differ</div>", "不知道別的傳統怎麼排", "—", "—",
         evc(3, ["尚未逐一查證各教派的程序"], "待查證")],
    ]
    sub31 = sub("3.1 子題表", table(["子題（中文 · English）", "學習痛點", "經文起點", "實例", "證據 · 查證連結"], r31)
                + '<p style="font-size:13px;color:#3b3470">%s（%s）：只確認「網頁存在、主題相符」。<b>該頁是否完全支持這一句話，請你自己點開核對</b>。</p>' % (vf("連結已由程式檢查可開"), VERIFIED_DATE))
    r32 = [
        ["① 開始", "把會眾召集到神面前", "All People That on Earth Do Dwell（站內 0001）",
         "維基：此詩是詩篇 100 的編寫；詩 100 有「進入他的門」的語言（詩 100:4）", evc(2, [L_OLD, bib("詩100", "Psalm 100")], "詮釋（位置建議）")],
        ["② 讚美", "宣告神是誰", "Holy, Holy, Holy（站內 0102）",
         "維基：邀請會眾加入「永不止息的歌」，並意譯啟 4:8–11", evc(2, [L_HHH], "詮釋（位置建議）")],
        ["③ 認罪・④ 恩典", "承認自己、領受赦免", "Amazing Grace（站內 0121）",
         "維基：信息是赦免與救贖不論罪的深淺都有可能", evc(2, [L_AG], "詮釋（位置建議）")],
        ["⑤ 回應", "在聽道之後，委身或見證", "When I Survey（0045）· It Is Well（0090）",
         "前者：第 2 節意譯加 6:14（維基）；後者：患難中的告白（維基記船難背景）", evc(2, [L_WIS, L_IIW], "詮釋（位置建議）")],
        ["⑥ 差遣", "帶著話語離開", "Abide With Me（站內 0095）",
         "詞的背景是路 24:29「日頭平西，請同我們住下」；常用於晚間或聚會結束（本站建議）", evc(2, [L_ABIDE, bib("路24:29", "Luke 24:29")], "詮釋（位置建議）")],
    ]
    sub32 = sub("3.2 崇拜位置與選詩表", "<p>下表把五首常唱詩排進六個位置。<b>「為什麼」欄裡的歷史與經文事實來自維基；「放在哪裡」是教學建議，各教會可以不同。</b></p>"
                + table(["位置", "這一步在做什麼（詮釋）", "候選詩", "為什麼（事實＋詮釋）", "證據 · 查證連結"], r32)
                + callout("界線：", "崇拜程序、聖餐、節期的做法在各教派差別很大；本表只是示範「怎樣把詩放進位置」，不是規定。", "warn"),
                block_tag="科型專屬 · WORSHIP")
    p["s3"] = t + "\n" + sub31 + "\n" + sub32

    # ---------- s4
    c1 = hymn_card("聖哉三一", "Holy, Holy, Holy! Lord God Almighty", "hymn_most_0102", [
        ("詞", "Reginald Heber（1783–1826）"), ("曲調", "NICAEA（J. B. Dykes）"), ("首次出版", "1826（身後）")],
        vf("作者、曲調、為三一主日而寫、意譯啟 4:8–11、首次出版年份") + "：見 " + L_HHH,
        extra_links=' &nbsp;·&nbsp; <a href="../units/unit12.html">第 12 課：禮拜・牧養 →</a>')
    c2 = hymn_card("與主同住", "Abide with Me", "hymn_most_0095", [
        ("詞", "Henry Francis Lyte（1847）"), ("曲調", "EVENTIDE（W. H. Monk，1861）"), ("經文背景", "路 24:29")],
        vf("作者、曲調、年份、經文背景") + "：見 " + L_ABIDE,
        extra_links=' &nbsp;·&nbsp; <a href="../units/unit12.html">第 12 課：禮拜・牧養 →</a>')
    c3 = hymn_card("每逢思念奇妙十架", "When I Survey the Wondrous Cross", "hymn_most_0045", [
        ("詞", "Isaac Watts（1707）"), ("經文", "第 2 節意譯加 6:14a；第 4 節意譯加 6:14b")],
        vf("作者、年份、與加 6:14 的關係") + "：見 " + L_WIS,
        extra_links=' &nbsp;·&nbsp; <a href="../units/unit12.html">第 12 課：禮拜・牧養 →</a>')
    f1 = flow([("① 問場合", "三一主日？晚堂？聖餐？"), ("② 問經文", "讀的經文是什麼？"), ("③ 選詩", "三五首，看內容"),
               ("④ 排位置", "放進六個位置"), ("⑤ 試唱", "會眾唱得到嗎")], "#be185d")
    r41 = [
        ["Holy, Holy, Holy", "三一主日", "讚美", "維基：為三一主日而寫；也可作一般讚美詩，全年使用", evc(1, [L_HHH, L_TRIN])],
        ["All People", "詩篇 100", "開始", "維基：編寫詩篇 100；曲調為 Old Hundredth", evc(1, [L_OLD])],
        ["Abide With Me", "晚間／結束", "差遣", "經文背景路 24:29；用於晚間場合是教學建議", evc(2, [L_ABIDE], "詮釋（位置）")],
        ["When I Survey", "十字架", "回應", "第 2、4 節意譯加 6:14；放在講道後是教學建議", evc(2, [L_WIS], "詮釋（位置）")],
        ["It Is Well", "患難中的告白", "回應／見證", "維基記載 1873 年船難背景；放位置是教學建議", evc(2, [L_IIW], "詮釋（位置）")],
    ]
    sub41 = sub("4.1 五首詩的場合與位置", table(["詩", "常見場合", "建議位置", "依據", "證據 · 查證連結"], r41))
    sub42 = sub("4.2 三個觀察重點", """<ol>
<li><strong>有的詩本來就有「指定場合」。</strong>維基記載《Holy, Holy, Holy》為三一主日而寫，並收在以教會年曆分組的詩集裡（1827）。<span class="ev l1">可核對</span></li>
<li><strong>同一首詩可以出現在不同位置。</strong>《Holy, Holy, Holy》維基說也可作一般讚美詩全年使用，所以「位置」不是唯一的。<span class="ev l1">可核對</span></li>
<li><strong>位置是「建議」，不是「規定」。</strong>把詩放在「回應」或「差遣」是常見做法，但不同傳統可以不同。<span class="ev l2">詮釋（本站觀察）</span></li>
</ol>""")
    p["s4"] = c1 + "\n" + c2 + "\n" + c3 + "\n" + f1 + "\n" + sub41 + "\n" + sub42

    # ---------- s5
    ev3 = evidence_three(
        "Holy, Holy, Holy 的作者、出版年份、為三一主日而寫、意譯啟 4:8–11（維基）；RCL 的結構與三年週期（維基）；各詩的作者、曲調、經文背景（維基）。",
        "「放在哪個位置」的建議；「選詩五問」的框架；「六個位置」的分法；各詩情感與場合的配合。",
        "各教派實際使用的崇拜程序；某些詩在特定傳統中的位置慣例；版權與授權情況（各地不同）。")
    internal = [
        '<a href="../use_setlist.html">主日排歌工具（站內）</a>',
        '<a href="../units/unit12.html">第 12 課：禮拜・牧養</a>',
        '<a href="../prisms/prism_08_liturgy.html">十五看法 · 08 禮儀</a>',
        '<a href="../prisms/prism_09_church.html">十五看法 · 09 教會</a>',
        '<a href="D01-1-order-of-worship-liturgy.html">D01.1 崇拜流程</a>',
        '<a href="D01-9-church-year-festivals.html">D01.9 教會年曆</a>',
    ]
    external = [
        '<a href="%s" target="_blank" rel="noopener">Wikipedia：Holy, Holy, Holy! Lord God Almighty!</a> %s' % (wiki_en("Holy,_Holy,_Holy!_Lord_God_Almighty"), OK),
        '<a href="%s" target="_blank" rel="noopener">Wikipedia：Revised Common Lectionary</a> %s' % (wiki_en("Revised_Common_Lectionary"), OK),
        '<a href="%s" target="_blank" rel="noopener">Wikipedia：Trinity Sunday</a> %s' % (wiki_en("Trinity_Sunday"), LINKOK),
        '<a href="%s" target="_blank" rel="noopener">Wikipedia：When I Survey the Wondrous Cross</a> %s' % (wiki_en("When_I_Survey_the_Wondrous_Cross"), OK),
        '<a href="%s" target="_blank" rel="noopener">Wikipedia：Abide with Me</a> %s' % (wiki_en("Abide_with_Me"), OK),
        '<a href="%s" target="_blank" rel="noopener">Wikipedia：Old Hundredth</a> %s' % (wiki_en("Old_Hundredth"), OK),
        '<a href="%s" target="_blank" rel="noopener">Wikipedia：Amazing Grace</a> %s' % (wiki_en("Amazing_Grace"), OK),
        '<a href="%s" target="_blank" rel="noopener">Wikipedia：It Is Well with My Soul</a> %s' % (wiki_en("It_Is_Well_with_My_Soul"), OK),
        '<a href="https://lectionary.library.vanderbilt.edu/" target="_blank" rel="noopener">Vanderbilt Divinity Library：Revised Common Lectionary</a> %s' % LINKOK,
        '<a href="%s" target="_blank" rel="noopener">BibleGateway 和合本：詩篇 96 篇</a>' % href_attr(bg_url("Psalm 96")),
    ]
    media_items = [
        yt_btn("rT1oK3FfA3M") + ' <a href="%s" target="_blank" rel="noopener">Tabernacle Choir：Holy, Holy, Holy! Lord God Almighty</a> %s <span class="pending">末世聖徒教會詩班，只供聽音樂</span>' % (yt_url("rT1oK3FfA3M"), OK),
        yt_btn("kkXI-8no9ZE") + ' <a href="%s" target="_blank" rel="noopener">St. Olaf Cantorei and Congregation：Abide With Me</a> %s' % (yt_url("kkXI-8no9ZE"), OK),
        '<a href="../yt_library.html">聖詩影音庫（站內）</a>',
    ]
    files = ["選詩五問・一頁卡（可列印） %s" % ev(3, "待製作"), "主日排歌表（空白範本） %s" % ev(3, "待製作")]
    sub51 = sub("5.1 證據三層", ev3)
    sub52 = sub("5.2 找資料（站內 · 站外 · 媒體 · 課件）", resources(internal, external, media_items, files), sid="s52")
    sub53 = sub("5.3 術語（中文 · English）", terms([
        "崇拜 · Worship", "禮儀 · Liturgy", "教會年曆 · Church year", "讀經表 · Lectionary", "三一主日 · Trinity Sunday",
        "會眾詩 · Congregational hymn", "召喚敬拜 · Call to worship", "認罪 · Confession", "回應詩 · Response hymn",
        "差遣 · Sending", "詩篇編寫 · Metrical psalm", "唱得到 · Singability"]))
    sub54 = sub("5.4 教派界線與待查證清單", """<ul>
<li>有固定讀經表（RCL）的教會與沒有的教會，選詩的出發點不同；本頁並列，不以其中一種為準。</li>
<li>「認罪」「恩典」「聖餐」等位置在各教派的有無與順序不同；本頁用的「六個位置」是本站排歌工具的分法。</li>
<li><span class="pending">待核</span> 各教派（長老會、浸信會、循道會、聖公會、靈恩派）的崇拜程序對照；中文教會常用詩本的位置慣例。</li>
<li>版權與授權：公有領域與有版權的詩歌處理不同，請依教會所在地的規定。</li>
<li>AI 起草內容不是禮儀或神學權威，須由牧者或敬拜同工審閱後才可作教材使用。</li>
</ul>""")
    p["s5"] = sub51 + "\n" + sub52 + "\n" + ADDER_HTML + "\n" + sub53 + "\n" + sub54

    # ---------- s6
    steps = flow([("① 排 · 10 分鐘", "練習 A：排一個主日"), ("② 玩 · 3 分鐘", "場合配詩小遊戲"), ("③ 說 · 10 分鐘", "練習 B：小組討論"), ("④ 備 · 20 分鐘", "練習 C：備課")], "#15803d")
    exA = exercise("A", "① 練習 A：排一個主日 · 10 分鐘 · 個人",
                   "用「選詩五問」為下個主日選三首詩：先寫場合與經文，再寫每首放在哪個位置、為什麼。想排進表格，可用站內「主日排歌」工具。",
                   "下主日的場合是……經文是……我選的三首是……")
    game = sub("② 場合配詩小遊戲：這個場合適合哪首詩？", '<div class="game" id="game"></div>\n<button class="btn primary" id="gCheck" type="button">對答案</button>\n'
               '<button class="btn" id="gReset" type="button">重來</button>\n<div class="game-msg" id="gMsg"></div>\n'
               '<p style="font-size:13px;color:#3b3470">答案取自 3.2 與 4.1（維基與經文背景）；「放哪裡」是建議，不是唯一答案。</p>')
    exB = exercise("B", "③ 練習 B：小組討論 · 10 分鐘 · 小組",
                   "你們教會選詩時，最常先問哪一個問題（場合、經文、內容、會眾、位置）？哪一個問題最常被忽略？",
                   "我們的討論記錄……")
    exC = sub("④ 練習 C：備課 · 20 分鐘 · 教者", '<div class="ex"><p>用四個主日的經文，各選一首詩，做成一頁「四週選詩表」，每週寫一句「為什麼選這首」。再給另一位同工看，問他能不能唱得到。</p>'
              '<a href="../use_setlist.html">打開主日排歌工具 →</a></div>')
    qa = sub("自我檢核", qa_block([
        ("選詩五問是哪五個？", "場合、經文、內容、會眾、位置。"),
        ("維基說《Holy, Holy, Holy》本來是為哪個主日而寫的？", "三一主日（Trinity Sunday），並意譯啟示錄 4:8–11；但也可作一般讚美詩全年使用。"),
        ("「這首詩放在回應最好」是事實還是建議？", "是教學建議（第二層詮釋）：不同傳統可以不同。"),
        ("為什麼本頁不說「某教派一定這樣排」？", "因為各教派的崇拜程序尚未逐一查證（第三層待查證）。"),
    ]))
    nxt = next_cards([
        ("D01-4-song-leading.html", "同門 · 下一科", "D01.4 帶領詩歌", "選好了，誰來帶"),
        ("D01-5-congregational-participation.html", "同門 · 延伸", "D01.5 會眾參與", "怎樣讓全會眾一起唱"),
        ("D01-9-church-year-festivals.html", "同門 · 節期", "D01.9 教會年曆", "節期與詩歌"),
        ("../learn_landing.html", "回科目庫", "學聖詩 · 七門", "回七門總覽看其他科"),
        ("../landing.html", "回樂以載道", "總地圖", "換一首詩或換一個方向"),
    ])
    p["s6"] = steps + "\n" + exA + "\n" + game + "\n" + exB + "\n" + exC + "\n" + qa + "\n" + PLAN_HTML + '\n<h3 style="color:#15803d;margin:18px 0 4px">下一站</h3>\n' + nxt

    p["pairs"] = [("三一主日（維基：此詩為這個主日而寫）", "Holy, Holy, Holy"),
                  ("編寫詩篇 100，適合開始時邀請會眾", "All People"),
                  ("路 24:29「日頭平西，請同我們住下」，晚間的場合", "Abide With Me"),
                  ("只誇基督的十字架（加 6:14）", "When I Survey"),
                  ("患難中的告白：愁苦如海浪，卻說 it is well", "It Is Well")]
    p["opts"] = ["Holy, Holy, Holy", "All People", "Abide With Me", "When I Survey", "It Is Well"]
    return p
