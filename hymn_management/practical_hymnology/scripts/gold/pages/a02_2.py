# -*- coding: utf-8 -*-
from gold_lib import *

FILE = "A02-2-choral-singing.html"

L_SATB = en("英維基 SATB", wiki_en("SATB"))
L_RANGE = en("英維基 Vocal range", wiki_en("Vocal_range"))
L_OLD = en("英維基 Old Hundredth", wiki_en("Old_Hundredth"))
L_WESLEY = web("Wesley 七條歌唱指引（全文）", "http://www.wsumc.net/wesley_rules.html")


def build():
    p = dict(code="A02.2", door="MUSIC", zh="合唱", en="Choral Singing", type_label="MUSIC 音樂技術型",
             lens_badge="看法 04 音樂 · 05 曲調 · 09 教會", route_badge="站內路線：詩班與會眾（待編號）")
    p["lead"] = ("一個人唱是一個聲音，四個人各唱一個聲部，疊起來就成了「和聲」。這一科幫你看懂四部合唱（SATB）怎樣分工、"
                 "音域大概在哪裡，也看一首會眾詩怎樣從單旋律走到四部、再走到合唱加會眾。")
    hook = "我們唱「普天之下萬民萬族」的時候，有人唱旋律、有人唱低音——四個聲部疊在一起，才叫合唱。"
    p["opening"] = opening(
        hook,
        '<blockquote>All people that on earth do dwell,<br>Sing to the Lord with cheerful voice;</blockquote>'
        '<p class="zh-t">William Kethe 的詩篇 100 編寫（英文原詞，公有領域）。站內詩頁題為「普天之下萬民萬族」。</p>',
        '<p style="margin:0 0 6px">%s %s St. Olaf Cantorei 與會眾合唱《Abide With Me》（EVENTIDE）</p>'
        '<p style="margin:0 0 6px">%s %s BBC 1953 年加冕禮全場轉播（很長）</p>'
        '<p class="zh-t">先聽第一個：詩班在唱，會眾也在唱，哪個聲部你最容易聽見？<br>'
        '<b>提醒：</b>第二個是整場轉播；維基記 Vaughan Williams 編的 Old Hundredth 在這場禮上首唱，<span class="pending">時間點待標</span>。</p>'
        '<div class="player" data-player></div>' % (
            yt_btn("kkXI-8no9ZE"), med("YouTube", yt_url("kkXI-8no9ZE")),
            yt_btn("52NTjasbmgw"), med("YouTube", yt_url("52NTjasbmgw"))),
        '<blockquote>但願賜忍耐安慰的神叫你們彼此同心，效法基督耶穌，一心一口榮耀神──我們主耶穌基督的父！<br>—— 羅 15:5–6（和合本）</blockquote>'
        + bib("羅 15:5–6", "Romans 15:5-6"),
        '<blockquote>Sing modestly. Do not bawl, so as to be heard above or distinct from the rest of the congregation, '
        'that you may not destroy the harmony; but strive to unite your voices together, so as to make one clear melodious sound.</blockquote>'
        '<p class="zh-t"><b>意譯：</b>要謙和地唱。不要大喊，蓋過或獨立於會眾之外，以免破壞和諧；要努力讓聲音合在一起，成為一個清晰悅耳的聲音。'
        '<br>—— John Wesley，《Directions for Singing》第五條（Select Hymns，1761）</p>'
        + L_WESLEY + " " + web("學術導讀（Methodist History）", "https://oro.open.ac.uk/40841"))

    # ---------- s1
    neighbors = [
        dict(label="A02.1 聲樂技巧", sub="先把自己的聲音唱好", href="A02-1-vocal-technique.html"),
        dict(label="A01.5 和聲", sub="四部怎樣疊成和弦", href="A01-5-harmony.html"),
        dict(label="A02.3 指揮", sub="誰來帶領合唱", href="A02-3-conducting.html"),
        dict(label="D02.1 詩班事工", sub="教會裡的詩班", href="D02-1-choir-ministry.html"),
        dict(label="D01.5 會眾參與", sub="全會眾一起唱", href="D01-5-congregational-participation.html"),
        dict(label="A04 編曲伴奏", sub="把旋律改成四部", href="A04-arranging-accompaniment.html"),
    ]
    svg1 = radial("d1", "合唱在學科山脈中的位置", "中間是 A02.2 合唱，周圍六科是它的鄰居，方塊可以點。",
                  "A02.2 合唱", "你在這裡 · 四部怎樣合", neighbors, color="#be3a5a")
    s1 = figure(svg1, "<b>這科在山脈的位置：</b>合唱站在「個人聲音」（A02.1）與「全體會眾」（D01.5）之間；"
                "要看懂和聲走 A01.5，要帶領走 A02.3。方塊都可以點。") + """
<p><strong>合唱（Choral Singing）</strong>是多人分聲部、同時唱出和聲的藝術。本科以最常見的<strong>四部（SATB）</strong>為主：
女高音 Soprano、女低音 Alto、男高音 Tenor、男低音 Bass。維基說，四部和聲是古典音樂常見的寫法，聖詩（chorales）和巴赫的大部分清唱劇都用它。</p>
""" + cards([
        ("為什麼詩歌班要學", "會眾詩本裡的四部譜，就是合唱的語言。看得懂四條線，才知道自己在整體裡的位置。"),
        ("學完你能做什麼", "能說出四個聲部的名字與大概音域；能在一首詩裡找到自己的聲部；知道「合」比「大聲」重要。"),
        ("這科不做什麼", "不教發聲細節（見 A02.1）；不教指揮手勢（見 A02.3）；不評哪間教會的詩班唱得好不好。"),
    ]) + """
<h3 style="color:#c2410c;margin:16px 0 4px">適合誰</h3>
<ul>
<li><strong>小白</strong>：先看第 2 段的音域圖，再聽開場的合唱版本，感受四條線疊在一起。</li>
<li><strong>教者</strong>：備課要講「聲部」時，可直接用 3.2 的四部聲部表。</li>
<li><strong>學者</strong>：想查來源，請看第 5 段的證據三層與資料清單。</li>
</ul>
""" + callout("目前狀態：", "金級（AI 起草・自動檢查通過・未經人審）。連結、經文與影片已由程式逐一檢查；內容仍須牧者或音樂老師審閱。")
    p["s1"] = s1

    # ---------- s2
    rows = [
        ("女高音", "Soprano", "C4", "G6", "#be123c"),
        ("女低音", "Alto（以 contralto 計）", "F3", "C5", "#b45309"),
        ("男高音", "Tenor", "D3", "A4", "#0e7490"),
        ("男低音", "Bass", "G2", "C4", "#3b4ba8"),
    ]
    chart = range_chart("d2a", rows, title="四個聲部的典型音域",
                        desc="橫軸由低音 G2 到高音 G6，四條橫棒代表女高音、女低音、男高音、男低音的典型音域，中央 C 以虛線標出。")
    stack = """<svg viewBox="0 0 420 300" role="img" aria-labelledby="d2bT d2bD" width="420">
<title id="d2bT">四條旋律線疊成和聲</title>
<desc id="d2bD">四條不同高度的彩色線由左到右各自進行；在虛線標示的同一時刻，四個圓點疊成一個和弦。</desc>
<g font-size="13" font-weight="800" text-anchor="end">
<text x="52" y="58" fill="#be123c">S</text><text x="52" y="116" fill="#b45309">A</text><text x="52" y="174" fill="#0e7490">T</text><text x="52" y="232" fill="#3b4ba8">B</text></g>
<g fill="none" stroke-width="4" stroke-linecap="round" stroke-linejoin="round">
<polyline points="64,52 120,40 176,52 232,64 288,52 344,40 400,52" stroke="#be123c"/>
<polyline points="64,116 120,116 176,104 232,116 288,128 344,116 400,116" stroke="#b45309"/>
<polyline points="64,180 120,172 176,180 232,172 288,168 344,180 400,174" stroke="#0e7490"/>
<polyline points="64,236 120,244 176,236 232,226 288,236 344,244 400,236" stroke="#3b4ba8"/>
</g>
<line x1="232" y1="24" x2="232" y2="262" stroke="#be185d" stroke-width="2.4" stroke-dasharray="6 5"/>
<g stroke="#fff" stroke-width="2.5"><circle cx="232" cy="64" r="9" fill="#be123c"/><circle cx="232" cy="116" r="9" fill="#b45309"/><circle cx="232" cy="172" r="9" fill="#0e7490"/><circle cx="232" cy="226" r="9" fill="#3b4ba8"/></g>
<text x="232" y="284" font-size="13" font-weight="800" fill="#be185d" text-anchor="middle">同一刻 = 一個和弦</text>
<text x="150" y="18" font-size="12" fill="#5b4fa3" text-anchor="middle">← 各聲部是自己的旋律線 →</text>
</svg>"""
    s2 = '<div class="dgrid">\n' + figure(chart, "<b>圖 A · 音域：</b>四個聲部各占一段音高，彼此有重疊，所以才能接得起來。數字是維基列的「典型」音域（C4 是中央 C）。"
                                       "維基也提醒：音域只是分類的因素之一，歌手最舒服的音區（tessitura）更重要。") + "\n" + figure(
        stack, "<b>圖 B · 結構：</b>每個聲部是一條自己的旋律線（橫看）；同一個時間點，四個聲部的音疊起來成為和聲（直看）。這是幫助理解的示意圖，不是某首詩的真實譜例。") + "\n</div>"
    s2 += callout("小提醒：", "維基說音域只列「典型」值；實際詩本為了讓會眾唱得到，多半用較窄的音區。想知道自己是哪個聲部，請由合唱指導或聲樂老師判斷，不要只看這張圖。", "warn")
    p["s2"] = s2

    # ---------- s3
    t = tree("合唱", [
        ("四個聲部", ["女高音 S", "女低音 A", "男高音 T", "男低音 B"]),
        ("聲部怎麼合", ["旋律與和聲", "音量平衡", "音色統一", "分部 divisi"]),
        ("在教會裡", ["會眾詩（四部詩本）", "詩班獻詩", "詩班＋會眾（如 Old Hundredth）"]),
    ])
    r31 = [
        ["四個聲部<div class=\"en-s\">SATB</div>", "不知道四個字母各代表誰", "—", "Old Hundredth",
         evc(1, [L_SATB, zh("中維基 合唱團", wiki_zh("合唱團"))])],
        ["音域<div class=\"en-s\">Vocal range</div>", "不知道自己該唱哪一部", "—", "（見 3.2）",
         evc(1, [L_RANGE, zh("中維基 音域", wiki_zh("音域"))])],
        ["記譜<div class=\"en-s\">Notation</div>", "四部譜上的符幹方向看不懂", "—", "（見 3.2）",
         evc(1, [L_SATB])],
        ["合而不是大聲<div class=\"en-s\">Blend</div>", "以為唱得越響越好", "羅 15:5–6", "Wesley 第五條",
         evc(1, [L_WESLEY, bib("羅15:5-6", "Romans 15:5-6")])],
        ["會眾與詩班<div class=\"en-s\">Congregation &amp; choir</div>", "不清楚誰唱什麼", "詩 100", "Old Hundredth",
         evc(1, [L_OLD, en("英維基 Genevan Psalter", wiki_en("Genevan_Psalter"))])],
        ["分部與加聲部<div class=\"en-s\">Divisi · descant</div>", "不知道「SSATB」「高音加花」是什麼", "—", "Abide With Me",
         evc(1, [L_SATB, en("英維基 Descant", wiki_en("Descant"))])],
    ]
    sub31 = sub("3.1 子題表", table(["子題（中文 · English）", "學習痛點", "經文起點", "實例", "證據 · 查證連結"], r31)
                + '<p style="font-size:13px;color:#3b3470">%s（%s）：只確認「網頁存在、主題相符」。<b>該頁是否完全支持這一句話，請你自己點開核對</b>。</p>' % (vf("連結已由程式檢查可開"), VERIFIED_DATE))
    r32 = [
        ["女高音<div class=\"en-s\">Soprano</div>", "C4–G6", "高音譜表；與女低音同一譜表時符幹向上",
         "最高的聲部；許多會眾詩的旋律在這一條線（本站觀察）", evc(1, [L_RANGE, L_SATB], "可核對（音域與記譜）")],
        ["女低音<div class=\"en-s\">Alto</div>", "F3–C5（維基以 contralto 列）", "高音譜表；與女高音同一譜表時符幹向下",
         "常是「夾在中間」的和聲線，容易被忽略，卻決定和弦顏色（本站觀察）", evc(1, [L_RANGE, L_SATB], "可核對（音域與記譜）")],
        ["男高音<div class=\"en-s\">Tenor</div>", "D3–A4", "低音譜表，與男低音同譜時符幹向上；自己一行時常寫高音譜表並標「低八度」",
         "男聲裡最高的一條，常與女聲旋律呼應（本站觀察）", evc(1, [L_RANGE, L_SATB], "可核對（音域與記譜）")],
        ["男低音<div class=\"en-s\">Bass</div>", "G2–C4", "低音譜表；符幹向下",
         "和聲的地基，決定和弦的根（本站觀察）", evc(1, [L_RANGE, L_SATB], "可核對（音域與記譜）")],
    ]
    sub32 = sub("3.2 四部聲部表", "<p>音域與記譜取自維基；「在合唱裡的角色」是本站教學觀察，可以討論。想聽四部怎樣分，可用站內 "
                + '<a href="../use_satb.html">SATB 分軌練唱工具</a>（需另備分軌）。</p>'
                + table(["聲部", "典型音域", "記譜（維基 SATB 表）", "常見角色（詮釋）", "證據 · 查證連結"], r32)
                + callout("界線：", "音域是「典型」值，不是規定；詩班指導會看歌手的實際音區。維基也記錄：英國有男聲用假聲唱 alto（male alto），其他地方多稱 countertenor。", "warn"),
                block_tag="科型專屬 · MUSIC")
    p["s3"] = t + "\n" + sub31 + "\n" + sub32

    # ---------- s4
    c1 = hymn_card("普天之下萬民萬族", "All People That on Earth Do Dwell · Old Hundredth", "hymn_most_0001", [
        ("曲調", "OLD 100TH（日內瓦詩篇 1551 年第二版）"), ("曲作者", "常歸於 Louis Bourgeois"),
        ("詞", "William Kethe（詩篇 100 編寫，Anglo-Genevan Psalter 1561）"), ("格律", "8.8.8.8（L.M.）")],
        vf("曲名、年份、格律、作者歸屬") + "：見 " + L_OLD + " " + web("RVW Society 作品表", "https://www.rvwsociety.com/list-of-works/"),
        extra_links=' &nbsp;·&nbsp; <a href="../units/unit10.html">第 10 課：聖詩神學 →</a>')
    f1 = flow([("① 單旋律", "日內瓦詩篇：加爾文要會眾以單線齊唱"), ("② 四部", "家中用的和聲版；巴赫也寫過四部聖詩（BWV 326、327）"),
               ("③ 詩班＋會眾", "Vaughan Williams 1953：SATB、會眾、管弦樂與管風琴"), ("④ 回到你", "你在哪一個聲部？")], "#be185d")
    c2 = hymn_card("與主同住", "Abide with Me · Eventide", "hymn_most_0095", [
        ("曲調", "EVENTIDE（W. H. Monk，1861）"), ("詞", "Henry Francis Lyte（1847）"), ("經文背景", "路 24:29"), ("格律", "10 10 10 10")],
        vf("曲名、年份、經文背景、Vaughan Williams 加花聲部") + "：見 " + en("英維基 Abide with Me", wiki_en("Abide_with_Me")),
        extra_links=' &nbsp;·&nbsp; <a href="../units/unit10.html">第 10 課：聖詩神學 →</a>')
    r41 = [
        ["日內瓦詩篇（1562 年完成）", "單旋律", "會眾齊唱（加爾文的原意）", evc(1, [L_OLD, en("英維基 Genevan Psalter", wiki_en("Genevan_Psalter"))])],
        ["同期的和聲版", "四部（家用）", "在家唱；加爾文原意是教會內唱單旋律（plainsong）", evc(1, [L_OLD])],
        ["巴赫 BWV 326、327", "四部聖詩（chorales）", "用同一曲調配「Herr Gott, dich loben alle wir」", evc(1, [L_OLD])],
        ["Vaughan Williams（1953）", "SATB＋會眾＋管弦樂、管風琴", "1953 年 6 月 2 日西敏寺加冕禮首唱", evc(1, [web("RVW Society 作品表", "https://www.rvwsociety.com/list-of-works/"), web("IMSLP", "https://imslp.org/wiki/The%20Old%20Hundredth%20Psalm%20Tune%20(Vaughan%20Williams,%20Ralph)")])],
        ["Abide With Me 的加花聲部", "descant（高於旋律的聲部）", "Vaughan Williams 為 1925 年《Songs of Praise》所寫", evc(1, [en("英維基 Abide with Me", wiki_en("Abide_with_Me")), en("英維基 Descant", wiki_en("Descant"))])],
    ]
    sub41 = sub("4.1 同一曲調，聲部怎樣長大", table(["版本", "聲部安排", "誰在唱／備註", "證據 · 查證連結"], r41))
    sub42 = sub("4.2 三個觀察重點", """<ol>
<li><strong>同一條旋律可以有很多種「聲部樣子」。</strong>從單線齊唱到四部再到詩班加會眾，旋律沒變，變的是疊了幾層。<span class="ev l1">可核對</span></li>
<li><strong>會眾的聲音是整體的一部分。</strong>Vaughan Williams 的編曲把「會眾」直接寫進樂譜（RVW Society 與 IMSLP 都列有 congregation）。<span class="ev l1">可核對</span></li>
<li><strong>加花聲部是「多一條線」，不是「更大聲」。</strong>descant 站在旋律上面，讓同一節詩有新的色彩。<span class="ev l2">詮釋（本站觀察）</span></li>
</ol>""")
    p["s4"] = c1 + "\n" + f1 + "\n" + c2 + "\n" + sub41 + "\n" + sub42

    # ---------- s5
    ev3 = evidence_three(
        "四聲部名稱、音域、記譜規則（英維基 SATB、Vocal range）；Old Hundredth 的年份、曲調來源與編曲（維基、RVW Society、IMSLP）；Wesley 第五條原文。",
        "各聲部在合唱裡的「角色」；「合比大聲重要」的教學推論；Old Hundredth 版本演進的敘述方式。",
        "站內教案是否與本頁一致；SATB 分軌工具實際可用的分軌來源；BBC 轉播中 Old Hundredth 的時間點。")
    internal = [
        '<a href="../use_satb.html">SATB 分軌練唱工具</a>（需另備分軌）',
        '<a href="../Applied-Hymnology/week2.html">第 2 週教案：聲樂與聖詩</a>',
        '<a href="../units/unit10.html">第 10 課：聖詩神學</a>',
        '<a href="../prisms/prism_04_music.html">十五看法 · 04 音樂</a>',
        '<a href="../prisms/prism_05_tune.html">十五看法 · 05 曲調</a>',
    ]
    external = [
        '<a href="%s" target="_blank" rel="noopener">Wikipedia：SATB</a> %s' % (wiki_en("SATB"), OK),
        '<a href="%s" target="_blank" rel="noopener">Wikipedia：Vocal range</a> · <a href="%s" target="_blank" rel="noopener">中文：音域</a> %s' % (wiki_en("Vocal_range"), wiki_zh("音域"), OK),
        '<a href="%s" target="_blank" rel="noopener">Wikipedia：Old Hundredth</a> %s' % (wiki_en("Old_Hundredth"), OK),
        '<a href="%s" target="_blank" rel="noopener">Wikipedia：Abide with Me</a> %s' % (wiki_en("Abide_with_Me"), OK),
        '<a href="%s" target="_blank" rel="noopener">Wikipedia：Genevan Psalter</a> %s' % (wiki_en("Genevan_Psalter"), LINKOK),
        '<a href="%s" target="_blank" rel="noopener">Wikipedia：Choir</a> · <a href="%s" target="_blank" rel="noopener">中文：合唱團</a> %s' % (wiki_en("Choir"), wiki_zh("合唱團"), LINKOK),
        '<a href="%s" target="_blank" rel="noopener">Wikipedia：Descant</a> %s' % (wiki_en("Descant"), LINKOK),
        '<a href="http://www.wsumc.net/wesley_rules.html" target="_blank" rel="noopener">Wesley：Directions for Singing（七條全文）</a> %s' % OK,
        '<a href="https://oro.open.ac.uk/40841" target="_blank" rel="noopener">Martin Clarke：Wesley 的歌唱指引（學術文章）</a> %s' % OK,
        '<a href="https://www.rvwsociety.com/list-of-works/" target="_blank" rel="noopener">Vaughan Williams Society：作品表</a> %s' % OK,
        '<a href="https://imslp.org/wiki/The%%20Old%%20Hundredth%%20Psalm%%20Tune%%20(Vaughan%%20Williams,%%20Ralph)" target="_blank" rel="noopener">IMSLP：Vaughan Williams《The Old Hundredth Psalm Tune》</a> %s' % OK,
        '<a href="%s" target="_blank" rel="noopener">BibleGateway 和合本：羅馬書 15 章</a>' % href_attr(bg_url("Romans 15")),
    ]
    media_items = [
        yt_btn("kkXI-8no9ZE") + ' <a href="%s" target="_blank" rel="noopener">St. Olaf Cantorei and Congregation：Abide With Me（EVENTIDE）</a> %s' % (yt_url("kkXI-8no9ZE"), OK),
        yt_btn("52NTjasbmgw") + ' <a href="%s" target="_blank" rel="noopener">BBC 1953 年加冕禮全場轉播（Archive of Recorded Church Music）</a> %s <span class="pending">時間點待標</span>' % (yt_url("52NTjasbmgw"), OK),
        '<a href="../yt_library.html">聖詩影音庫（站內）</a>',
    ]
    files = ["本科講義（PDF／投影片） %s" % ev(3, "待製作"), "四聲部音域對照表（可列印） %s" % ev(3, "待製作")]
    sub51 = sub("5.1 證據三層", ev3)
    sub52 = sub("5.2 找資料（站內 · 站外 · 媒體 · 課件）", resources(internal, external, media_items, files), sid="s52")
    sub53 = sub("5.3 術語（中文 · English）", terms([
        "聲部 · Voice part", "女高音 · Soprano", "女低音 · Alto", "男高音 · Tenor", "男低音 · Bass", "音域 · Vocal range",
        "音區 · Tessitura", "分部 · Divisi", "加花聲部 · Descant", "齊唱 · Unison", "和聲 · Harmony", "詩班 · Choir"]))
    sub54 = sub("5.4 教派界線與待查證清單", """<ul>
<li>是否用四部、是否有詩班、會眾要不要唱和聲，各教派與各教會做法不同；本站並列，不以單一做法為準。</li>
<li>學術文章指出 Wesley 在 Select Hymns 的曲譜中主張齊唱，同時又要求「合成一個清晰的聲音」；今天教會多唱四部，兩者如何取捨值得討論。</li>
<li><span class="pending">待核</span> 站內教案是否需要補一張四聲部對照圖；SATB 分軌工具的實際分軌。</li>
<li>AI 起草內容不是音樂或神學權威，須由詩班指導或牧者審閱後才可作教材使用。</li>
</ul>""")
    p["s5"] = sub51 + "\n" + sub52 + "\n" + ADDER_HTML + "\n" + sub53 + "\n" + sub54

    # ---------- s6
    steps = flow([("① 看 · 5 分鐘", "練習 A：找自己的聲部"), ("② 玩 · 3 分鐘", "配對小遊戲"), ("③ 說 · 10 分鐘", "練習 B：小組討論"), ("④ 備 · 20 分鐘", "練習 C：備課")], "#15803d")
    exA = exercise("A", "① 練習 A：找自己的聲部 · 5 分鐘 · 個人",
                   "打開本站詩頁「普天之下萬民萬族」，哼一遍旋律，看看自己最舒服的高度接近哪個聲部（不用定論）。寫下：哪一句最高？哪一句最低？",
                   "我哼的時候，最高的是……最低的是……我覺得自己比較像……")
    game = sub("② 配對小遊戲：這句話在說哪個聲部？", '<div class="game" id="game"></div>\n<button class="btn primary" id="gCheck" type="button">對答案</button>\n'
               '<button class="btn" id="gReset" type="button">重來</button>\n<div class="game-msg" id="gMsg"></div>\n'
               '<p style="font-size:13px;color:#3b3470">答案取自 3.2 的音域與記譜（維基 SATB、Vocal range，屬第一層「可核對」）。</p>')
    exB = exercise("B", "③ 練習 B：小組討論 · 10 分鐘 · 小組",
                   "Wesley 說「不要大喊，蓋過會眾」。在你們教會，詩班、領唱和會眾的聲音，哪一個最容易蓋過其他人？可以怎樣調整？",
                   "我們的討論記錄……")
    exC = sub("④ 練習 C：備課 · 20 分鐘 · 教者", '<div class="ex"><p>設計 5 分鐘的「四條線」示範：先讓全班齊唱旋律，再只讓一個聲部加進來，最後四部一起。寫下每一步的提示語。</p>'
              '<a href="../Applied-Hymnology/week2.html">打開第 2 週教案 →</a></div>')
    qa = sub("自我檢核", qa_block([
        ("SATB 是哪四個聲部？", "Soprano（女高音）、Alto（女低音）、Tenor（男高音）、Bass（男低音）。"),
        ("哪個聲部典型音域最低？大約從哪裡開始？", "男低音（Bass），維基列的典型音域約從 G2 到 C4。"),
        ("Wesley 第五條「Sing modestly」在說什麼？", "不要為了顯出自己而蓋過別人，要讓聲音合在一起，成為一個清晰悅耳的聲音。"),
        ("為什麼本站不直接說「這樣唱才對」？", "因為聲部分配與唱法屬教學與牧養判斷，本站只提供證據層次，最後須由詩班指導與教會把關。"),
    ]))
    nxt = next_cards([
        ("A02-3-conducting.html", "同門 · 下一科", "A02.3 指揮", "誰來帶領四條線一起走"),
        ("A01-5-harmony.html", "同門 · 理論", "A01.5 和聲", "四部疊起來的和弦怎麼聽"),
        ("D02-1-choir-ministry.html", "跨門 · 教會", "D02.1 詩班事工", "詩班在教會裡的位置"),
        ("../learn_landing.html", "回科目庫", "學聖詩 · 七門", "回七門總覽看其他科"),
        ("../landing.html", "回樂以載道", "總地圖", "換一首詩或換一個方向"),
    ])
    p["s6"] = steps + "\n" + exA + "\n" + game + "\n" + exB + "\n" + exC + "\n" + qa + "\n" + PLAN_HTML + '\n<h3 style="color:#15803d;margin:18px 0 4px">下一站</h3>\n' + nxt

    p["pairs"] = [("最高的聲部，典型音域從中央 C（C4）起", "女高音"),
                  ("男聲裡最高的聲部，典型約 D3–A4", "男高音"),
                  ("典型音域最低，約從 G2 起", "男低音"),
                  ("女聲裡最低的聲部，維基以 contralto 範圍 F3–C5 列", "女低音"),
                  ("與女高音同一譜表時，符幹向下", "女低音")]
    p["opts"] = ["女高音", "女低音", "男高音", "男低音"]
    return p



