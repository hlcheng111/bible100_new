# -*- coding: utf-8 -*-
import math

from pagekit import *

FILE = "D01-9-church-year-festivals.html"

L_LY = W("英維基 Liturgical year", "Liturgical_year")
L_ADV = W("英維基 Advent", "Advent")
L_LENT = W("英維基 Lent", "Lent")
L_EAST = W("英維基 Easter", "Easter")
L_PENT = W("英維基 Pentecost", "Pentecost")
L_PALM = W("英維基 Palm Sunday", "Palm_Sunday")
L_LECT = W("英維基 Lectionary", "Lectionary")
L_RCL = W("英維基 Revised Common Lectionary", "Revised_Common_Lectionary")
L_OCOME = W("英維基 O Come, O Come, Emmanuel", "O_Come,_O_Come,_Emmanuel")
L_TRIN = W("英維基 Trinity Sunday", "Trinity_Sunday")
L_JOY = W("英維基 Joy to the World", "Joy_to_the_World")
L_THANK = W("英維基 Come, Ye Thankful People, Come", "Come,_Ye_Thankful_People,_Come")
L_EVID = web("Andrew Remillard 影片描述（Easter Hymn）", yt_url("-aVbNZ3j98Q"))
B_LUKE2 = bib("路 2:11", "Luke 2:11")
B_LUKE24 = bib("路 24:6", "Luke 24:6")
B_ACTS2 = bib("徒 2:1-4", "Acts 2:1-4")


def build():
    p = dict(code="D01.9", door="WORSHIP", zh="節期與教會年曆", en="Church Year & Festivals", type_label="WORSHIP 教會禮儀型",
             lens_badge="看法 08 禮儀 · 09 教會 · 07 歷史", route_badge="站內路線：主日崇拜（待編號）")
    p["lead"] = ("教會年曆是一年的節奏：等候、慶祝、省察、復活、聖靈降臨。每個節期有自己的心情、顏色、經文，也有適合唱的歌。"
                 "選詩的時候，如果知道今天是哪個節期，就不會在降臨節唱復活的歌，也不會在復活節只唱降臨的歌。"
                 "這一科教你認出主要節期，再把站內詩例放到對的節期裡。")
    hook = "我們唱「以馬內利，懇求降臨」的時候，唱的是降臨節的歌——歌詞是把降臨節最後幾天晚禱用的 O Antiphons 改寫成可唱的詩。"
    p["opening"] = opening(
        hook,
        '<blockquote>O come, O come, Emmanuel,<br>and ransom captive Israel,<br>that mourns in lonely exile here<br>until the Son of God appear.<br>'
        'Rejoice! Rejoice! Emmanuel<br>shall come to you, O Israel!</blockquote>'
        '<p class="zh-t">John Mason Neale 1851 英譯（公有領域）第一節；影片描述欄所載文本。站內詩頁題為「以馬內利，懇求降臨」。</p>',
        '<p style="margin:0 0 6px">%s %s O Come O Come Emmanuel（Sunday 7pm Choir，聖弗朗西斯沙雷氏堂，加拿大 Ajax；2:49）</p>'
        '<p class="zh-t">先聽一次，留意「Rejoice!」那句——整首歌在等候中帶著盼望。這就是降臨節的心情。</p>'
        '<div class="player" data-player></div>' % (yt_btn("Ley1aOPDHCE"), med("YouTube", yt_url("Ley1aOPDHCE"))),
        '<blockquote>因今天在大衛的城裡，為你們生了救主，就是主基督。<br>—— 路 2:11（和合本）</blockquote>' + B_LUKE2
        + '<p class="zh-t">降臨節是為聖誕節預備；這節經文是聖誕的宣告。</p>',
        '<blockquote>降臨節是一個等候與預備的時期：預備慶祝耶穌的誕生，也預備盼望祂再來。</blockquote>'
        '<p class="zh-t"><b>改寫自英維基 Advent 條目的描述</b>，不是名人金句。維基說降臨節從聖誕前第四個主日開始，在西方教會是教會年曆的開始。</p>' + L_ADV)

    neighbors = [
        dict(label="D01.1 崇拜程序", sub="節期在崇拜", href="D01-1-order-of-worship-liturgy.html"),
        dict(label="D01.2 崇拜神學", sub="為什麼有節期", href="D01-2-theology-of-worship.html"),
        dict(label="D01.3 選詩", sub="按節期選", href="D01-3-song-selection.html"),
        dict(label="D01.6 詩與講道", sub="講道與節期", href="D01-6-hymns-preaching.html"),
        dict(label="D01.7 詩與聖禮", sub="洗禮與聖餐", href="D01-7-hymns-sacraments.html"),
        dict(label="E01.3 聖詩音樂史", sub="節期詩的歷史", href="E01-3-music-history.html"),
    ]
    intro = ('<p><strong>教會年曆（Liturgical year）</strong>，維基說，是「決定節日何時慶祝、哪些經文要讀的一整套禮儀日與節期」。'
             '不同教會的日期略有不同，但次序和邏輯大致相同；<b>也有不採用教會年曆的教會</b>。'
             '本科只看三件事：<b>主要節期有哪些、每個節期的心情、站內詩例放在哪個節期</b>。'
             '各教派的細節（例如節期顏色、主日名稱）<b>本站只報導，不裁決</b>。</p>')
    three = [
        ("為什麼要學", "選詩要看節期；備課要看節期；帶會眾要看節期。節期是崇拜的節奏。"),
        ("學完你能做什麼", "能說出降臨、聖誕、四旬期、復活、五旬節、三一主日的次序；能把站內詩例放在對的節期；能按節期列出一個月的選詩草稿。"),
        ("這科不做什麼", "不寫每年精確日期；不比較各教派的節期系統；不替教會決定要不要守節期。"),
    ]
    who = [("小白", "先聽開場《以馬內利，懇求降臨》，看第 2 段的年曆圖。"),
           ("教者", "備課要排選詩時，用 3.2 的節期表。"),
           ("學者", "想查來源，請看第 5 段的證據三層與資料清單。")]
    s1 = std_s1("d1", "D01.9", "節期與教會年曆", "你在這裡 · 一年的節奏", neighbors, DOORS["WORSHIP"]["c"],
                "節期在教會門的崇拜一側：先看崇拜程序（D01.1），再看選詩（D01.3），這科把「一年」的節奏放進來。方塊都可以點。", intro, three, who)

    items = [("降臨節", "#6d28d9", "等候"), ("聖誕", "#c2410c", "慶祝"), ("四旬期", "#be185d", "省察"), ("復活節", "#15803d", "復活"), ("五旬節", "#b45309", "聖靈"), ("三一主日", "#0e7490", "三位一體")]
    cx, cy, r = 300, 120, 80
    segs = ""
    for i, (nm, c, sub_) in enumerate(items):
        a = -math.pi / 2 + i * 2 * math.pi / len(items)
        x = cx + r * math.cos(a)
        y = cy + r * math.sin(a)
        segs += ('<circle cx="%d" cy="%d" r="26" fill="%s" stroke="#fff" stroke-width="3"/>'
                 '<text x="%d" y="%d" font-size="11" font-weight="800" fill="#fff" text-anchor="middle">%s</text>'
                 '<text x="%d" y="%d" font-size="10" fill="#fff" text-anchor="middle">%s</text>' % (x, y, c, x, y - 1, nm, x, y + 12, sub_))
    svg = ('<svg viewBox="0 0 600 240" role="img" aria-labelledby="d2aT d2aD" width="600"><title id="d2aT">教會年曆的主要節期</title>'
           '<desc id="d2aD">一個圓圈上有六個節期：降臨節、聖誕、四旬期、復活節、五旬節、三一主日，順時針排列。</desc>'
           '<circle cx="%d" cy="%d" r="%d" fill="none" stroke="#3b3470" stroke-width="2" stroke-dasharray="4 4"/>%s'
           '<text x="%d" y="%d" font-size="13" font-weight="800" fill="#3b3470" text-anchor="middle">一年</text></svg>' % (cx, cy, r, segs, cx, cy + 5))
    s2 = figure(svg, "<b>圖 A · 年曆圖：</b>順時針是教學排序；降臨節為西方教會年曆之始（維基 Advent）；三一主日在五旬節後第一個主日（維基 Trinity Sunday）。實際日期每年不同。") + "\n" + flow(
        steps4(("認節期", "今天是哪一節"), ("看心情", "等候、慶祝、省察"), ("找經文", "經課表"), ("選詩", "對得上節期")), "#3b4ba8")
    s2 += callout("小提醒：", "維基說，西方與東方教會的節期次序不全相同；降臨節在東方教會稱 Nativity Fast，意義也不同。本科以西方教會年曆為基礎。", "warn")

    t = tree("教會年曆", [
        ("節期", ["降臨", "聖誕", "四旬期", "復活", "五旬節", "三一主日"]),
        ("工具", ["經課表", "節期顏色", "崇拜程序"]),
        ("用詩", ["降臨詩", "聖誕詩", "復活詩", "三一頌讚"]),
    ])
    r31 = [
        ["教會年曆<div class=\"en-s\">Liturgical year</div>", "為什麼要按節期崇拜", "—", "—", evc(1, [L_LY])],
        ["降臨節<div class=\"en-s\">Advent</div>", "怎樣唱等候與盼望", "路 2:11", "以馬內利，懇求降臨", evc(1, [L_ADV, B_LUKE2])],
        ["四旬期<div class=\"en-s\">Lent</div>", "復活節前 40 天", "—", "—", evc(1, [L_LENT])],
        ["復活節<div class=\"en-s\">Easter</div>", "怎樣唱復活的喜樂", "路 24:6", "基督耶穌今復生", evc(1, [L_EAST, B_LUKE24])],
        ["五旬節<div class=\"en-s\">Pentecost</div>", "聖靈降臨的主日", "徒 2:1-4", "—", evc(1, [L_PENT, B_ACTS2])],
        ["經課表<div class=\"en-s\">Lectionary</div>", "每個主日讀什麼經文", "—", "—", evc(1, [L_LECT, L_RCL])],
    ]
    r32 = [
        ["降臨節<div class=\"en-s\">Advent</div>", "等候與預備；西方教會年曆之始；從聖誕前第四個主日開始", "路 2:11", "以馬內利，懇求降臨", evc(1, [L_ADV], "可核對")],
        ["四旬期<div class=\"en-s\">Lent</div>", "復活節前的 40 天預備；西方教會自聖灰星期三起", "—", "—", evc(1, [L_LENT], "可核對")],
        ["棕枝主日<div class=\"en-s\">Palm Sunday</div>", "復活節前的主日，紀念耶穌進耶路撒冷；聖週的第一天", "—", "—", evc(1, [L_PALM], "可核對")],
        ["復活節<div class=\"en-s\">Easter</div>", "紀念耶穌復活；復活節期持續七週", "路 24:6", "基督耶穌今復生", evc(1, [L_EAST], "可核對")],
        ["五旬節<div class=\"en-s\">Pentecost</div>", "復活節後第 49 天；紀念聖靈降臨", "徒 2:1-4", "—", evc(1, [L_PENT], "可核對")],
        ["三一主日<div class=\"en-s\">Trinity Sunday</div>", "五旬節後第一個主日；紀念三位一體", "—", "聖哉三一", evc(1, [L_TRIN], "可核對")],
    ]
    sub32 = sub("3.2 主要節期表（WORSHIP 教會禮儀型）",
                "<p>本表只列「西方教會常見」節期。<b>各教派是否守這些節期、怎樣稱呼，看法不同，本站不裁決。</b></p>"
                + table(["節期", "意義（維基）", "經文例", "本站詩例", "證據 · 查證連結"], r32)
                + callout("界線：", "有些教會不採用教會年曆，而以其他方式安排主日；華人教會怎樣用年曆，本科未逐一調查。", "warn"),
                block_tag="科型專屬 · WORSHIP")
    p["s3"] = t + "\n" + table31(r31) + "\n" + sub32

    c1 = hymn_card("以馬內利，懇求降臨", "O Come, O Come, Emmanuel", "hymn_most_0017", [
        ("詞", "拉丁文原詩，維基說是 O Antiphons 的韻文改寫；1710 年首見印刷"), ("曲", "VENI EMMANUEL；曲調見於 15 世紀法蘭西斯會遊行本（1966 年被 Mary Berry 發現）"),
        ("英譯", "John Mason Neale 1851；Hymns Ancient and Modern"), ("備註", "文本是否真有中世紀起源，維基說證據不足")],
        vf("1710 年首見、O Antiphons、1851 英譯") + "：見 " + L_OCOME,
        extra_note="維基說，曲調與詩詞是否曾經一起唱，並無記錄。所以「古老的降臨詩」是說它的素材古老，不是說整首歌在中世紀已完整成形。")
    c2 = hymn_card("基督耶穌今復生", "Christ the Lord Is Risen Today", "hymn_most_0046", [
        ("詞", "Charles Wesley 1739（影片描述）"), ("曲", "站內詩目標 LLANFAIR；影片用 EASTER HYMN 曲調（Lyra Davidica 1708）"),
        ("節期", "復活節"), ("備註", "同一詞可以配不同曲調")],
        vf("1739 與 1708 的標注取自影片描述，非原始文獻") + "：見 " + L_EVID,
        extra_note="影片所載歌詞每行都以 Alleluia 結尾；這首詩在站內標為復活節詩例。",
    )
    r41 = [
        ["降臨", "以馬內利，懇求降臨（0017）", "維基 O Come, O Come, Emmanuel", evc(1, [L_OCOME])],
        ["聖誕", "普世歡騰，救主降臨！（0029）", "維基 Joy to the World", evc(1, [L_JOY])],
        ["復活", "基督耶穌今復生（0046）", "影片描述（Remillard）", evc(2, [L_EVID])],
        ["復活", "復活良辰（0150）", "站內詩目標「John of Damascus, 8th cent.」；本站未核對", ev(3, "待查證")],
        ["三一主日", "聖哉三一（0102）", "維基說 Heber 的詩為三一主日而寫（見 C03.1）", evc(1, [W("英維基 Holy, Holy, Holy", "Holy,_Holy,_Holy!_Lord_God_Almighty")])],
        ["感恩／收成", "年終感頌（0096）", "維基說是英國收成節詩，後來也用於美國感恩節", evc(1, [L_THANK])],
    ]
    sub41 = sub("4.1 站內詩例，放在哪個節期", table(["節期", "站內詩例", "備註", "證據 · 查證連結"], r41))
    sub42 = sub("4.2 三個觀察重點", """<ol>
<li><strong>節期是歌的「時間地址」。</strong>同一首歌，在對的節期唱，意義更深；在錯的節期，可能讓人困惑。<span class="ev l2">詮釋</span></li>
<li><strong>同一個詞，可以有不同曲調。</strong>《基督耶穌今復生》站內標 LLANFAIR，影片用 EASTER HYMN 曲調。<span class="ev l1">可核對</span></li>
<li><strong>古老的素材，不一定是古老的詩。</strong>維基說 O Antiphons 很古老，但《Veni, Veni Emmanuel》要到 1710 年才首見印刷。<span class="ev l1">可核對</span></li>
</ol>""")
    f4 = flow(steps4(("節期", "降臨節"), ("素材", "O Antiphons"), ("詩", "Veni Emmanuel / Neale 1851"), ("會眾唱", "以馬內利，懇求降臨")), "#3b4ba8")
    p["s4"] = f4 + "\n" + c1 + "\n" + c2 + "\n" + sub41 + "\n" + sub42

    s5 = std_s5(
        "教會年曆、降臨節、四旬期、復活節、棕枝主日、五旬節、經課表、三一主日、O Come O Come Emmanuel、Joy to the World、Come Ye Thankful People（英維基）；路 2:11、路 24:6、徒 2:1-4（和合本）。",
        "「節期是歌的時間地址」「同一詞不同曲」等教學排序；站內詩例與節期的對應。",
        "各教派對節期的處理（不守節期的教會、節期顏色）；華人教會的年曆實踐；《復活良辰》的作者與年代；各節期詳細選詩建議。",
        ['<a href="D01-1-order-of-worship-liturgy.html">D01.1 崇拜程序（站內）</a>', '<a href="D01-3-song-selection.html">D01.3 選詩（站內）</a>',
         '<a href="../prisms/prism_08_liturgy.html">十五看法 · 08 禮儀（站內）</a>', '<a href="../prisms/prism_09_church.html">十五看法 · 09 教會（站內）</a>',
         '<a href="../yt_library.html">聖詩影音庫（站內）</a>'],
        [wiki_li("Liturgical year", "Liturgical_year", OK), wiki_li("Advent", "Advent", OK), wiki_li("Lent", "Lent", OK),
         wiki_li("Easter", "Easter", OK), wiki_li("Pentecost", "Pentecost", OK), wiki_li("Palm Sunday", "Palm_Sunday", OK),
         wiki_li("Lectionary", "Lectionary", OK), wiki_li("Revised Common Lectionary", "Revised_Common_Lectionary", OK),
         wiki_li("O Come, O Come, Emmanuel", "O_Come,_O_Come,_Emmanuel", OK), wiki_li("Trinity Sunday", "Trinity_Sunday", OK),
         wiki_li("Joy to the World", "Joy_to_the_World", OK), wiki_li("Come, Ye Thankful People, Come", "Come,_Ye_Thankful_People,_Come", OK),
         ext_li("BibleGateway 和合本：路加福音 2 章", bg_url("Luke 2")), ext_li("BibleGateway 和合本：使徒行傳 2 章", bg_url("Acts 2"))],
        [yt_btn("Ley1aOPDHCE") + ' <a href="%s" target="_blank" rel="noopener">O Come O Come Emmanuel（Sunday 7pm Choir，Ajax, Canada；2:49）</a> %s' % (yt_url("Ley1aOPDHCE"), OK),
         yt_btn("-aVbNZ3j98Q") + ' <a href="%s" target="_blank" rel="noopener">Christ the Lord is Risen Today (Easter Hymn)（Andrew Remillard；1:53）</a> %s' % (yt_url("-aVbNZ3j98Q"), OK)],
        ["本科講義（PDF／投影片） %s" % ev(3, "待製作"), "節期選詩表（可列印） %s" % ev(3, "待製作")],
        ["教會年曆 · Liturgical year", "降臨節 · Advent", "聖誕節 · Christmas", "四旬期 · Lent", "復活節 · Easter", "五旬節 · Pentecost",
         "三一主日 · Trinity Sunday", "經課表 · Lectionary", "棕枝主日 · Palm Sunday", "聖週 · Holy Week"],
        ["不同教派的節期次序與日期不同；本站不裁決。",
         "不採用教會年曆的教會，這科只供認識，不作要求。",
         '<span class="pending">待核</span> 《復活良辰》作者與年代；華人教會年曆實踐；各節期顏色。'])

    s6 = std_s6(steps4(("看", "練習 A：認節期"), ("玩", "配對小遊戲"), ("說", "練習 B：討論"), ("備", "練習 C：備課")),
                ("① 練習 A：今天是哪一個節期？ · 5 分鐘 · 個人", "查一查你教會下個月的主日是哪個節期。再問：站內詩例有沒有適合這個節期的歌？",
                 "下個月的節期是……我會選……因為……"),
                ("② 配對小遊戲：這句話說的是什麼？", "答案取自 3.2 與維基 Liturgical year、Advent、Lent、Pentecost、Lectionary（第一層「可核對」）。"),
                ("③ 練習 B：小組討論 · 10 分鐘 · 小組", "你們教會有沒有按教會年曆選詩？如果沒有，你覺得哪一個節期最值得先加進來？", "我們的討論記錄……"),
                ("④ 練習 C：備課 · 20 分鐘 · 教者", "按降臨四週，排一個月的選詩表：每週一首，說明那週的主題與經文。注意第一週與最後一週的心情差別。"),
                '<a href="D01-3-song-selection.html">打開 D01.3 選詩 →</a>',
                [("降臨節什麼時候開始？", "聖誕前第四個主日（維基）。"),
                 ("四旬期有多少天？", "40 天（維基）。"),
                 ("五旬節是復活節後第幾天？", "第 49 天，或用包含算法是第 50 天（維基）。"),
                 ("節期怎樣選詩？", "沒有唯一答案；先看經課表與當天主題，再查詩的內容。")],
                [("D01-3-song-selection.html", "同門 · 下一科", "D01.3 選詩", "按節期選"),
                 ("D01-1-order-of-worship-liturgy.html", "同門 · 回看", "D01.1 崇拜程序", "節期在崇拜"),
                 ("D01-4-song-leading.html", "同門 · 帶領", "D01.4 領詩", "怎樣帶會眾唱")] + STD_NEXT_TAIL)
    pairs = [("一整年的禮儀節期與經文安排", "教會年曆"), ("聖誕前第四個主日開始，等候與預備", "降臨節"),
             ("復活節前 40 天的預備", "四旬期"), ("復活節後第 49 天，紀念聖靈降臨", "五旬節"),
             ("列出每個主日應讀經文的清單", "經課表")]
    opts = ["教會年曆", "降臨節", "四旬期", "五旬節", "經課表"]
    return finish(p, s1, s2, p["s3"], p["s4"], s5, s6, pairs, opts)
