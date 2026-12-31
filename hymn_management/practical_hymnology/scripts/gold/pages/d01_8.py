# -*- coding: utf-8 -*-
from pagekit import *

FILE = "D01-8-hymns-prayer.html"

L_PRAYER = W("英維基 Prayer", "Prayer")
L_ABIDE = W("英維基 Abide with Me", "Abide_with_Me")
L_LORD = W("英維基 Lord's Prayer", "Lord's_Prayer")
L_TAIZE = W("英維基 Taizé Community", "Taizé_Community")
B_LUKE24 = bib("路 24:29", "Luke 24:29")
B_LUKE11 = bib("路 11:1", "Luke 11:1")
B_MATT6 = bib("太 6:9", "Matthew 6:9")
YT_SEARCH = "https://www.youtube.com/results?search_query=Abide+with+me+hymn+Eventide"


def build():
    p = dict(code="D01.8", door="WORSHIP", zh="詩歌與禱告", en="Hymns & Prayer", type_label="WORSHIP 教會禮儀型",
             lens_badge="看法 08 禮儀 · 12 牧養", route_badge="站內路線：主日崇拜（待編號）")
    p["lead"] = ("很多詩其實就是禱告，只是配上了旋律。這一科用兩首站內的詩，看「唱」和「禱告」怎樣合在一起，"
                 "也介紹泰澤那種簡短反覆的祈禱歌，讓你知道詩歌可以不只是「唱」，也可以是「默想」。")
    hook = "我們唱「與主同住」的時候，是在禱告：維基說這首詩是「求神一生與我同在、直到死亡」的禱告，經文背景是路 24:29。"
    p["opening"] = opening(
        hook,
        '<blockquote>Abide with me; fast falls the eventide;<br>The darkness deepens; Lord, with me abide;<br>When other helpers fail and comforts flee,<br>Help of the helpless, O abide with me.</blockquote>'
        '<p class="zh-t">Henry F. Lyte 的詞（1847；公有領域）第一節。站內詩頁題為「與主同住」。</p>',
        '<p style="margin:0 0 6px">%s <a href="%s" target="_blank" rel="noopener">到 YouTube 搜尋這首詩</a></p>'
        '<p class="zh-t"><span class="pending">影片待補</span>本站尚未挑選可核對的演唱版本；請搜尋後自行判斷。</p>' % (med("YouTube", YT_SEARCH), YT_SEARCH),
        '<blockquote>他們卻強留他，說：時候晚了，日頭已經平西了，請你同我們住下罷！耶穌就進去，要同他們住下。<br>—— 路 24:29（和合本）</blockquote>' + B_LUKE24,
        '<span class="pending">名人引文待補</span>'
        '<blockquote>Prayer may take the form of a hymn, incantation, formal creedal statement, or a spontaneous utterance in the praying person.</blockquote>'
        '<p class="zh-t"><b>這是維基對「禱告」的描述，不是名人金句。</b>意譯：禱告可以是詩歌、咒語、正式的信條，或是禱告者自發的話語。</p>' + L_PRAYER)

    neighbors = [
        dict(label="C02.8 禱告", sub="禱告的神學", href="C02-8-prayer.html"),
        dict(label="D01.1 崇拜程序與禮儀", sub="詩放在哪裡", href="D01-1-order-of-worship-liturgy.html"),
        dict(label="D01.2 崇拜神學", sub="為什麼這樣敬拜", href="D01-2-theology-of-worship.html"),
        dict(label="D01.6 詩歌與講道", sub="詩與信息", href="D01-6-hymns-preaching.html"),
        dict(label="C04.1 詩歌靈修法", sub="用詩默想", href="C04-1-hymn-based-devotion.html"),
        dict(label="E03.5 老年與死亡", sub="告別的日子", href="E03-5-ageing-death.html"),
    ]
    intro = ('<p><strong>詩歌與禱告（Hymns & Prayer）</strong>這一科問的是：詩歌怎樣成為禱告？維基說禱告可以是詩歌、信條，也可以是自發的話語，可以獨自禱告，也可以在團體中禱告。'
             '本科取三件事：<b>詩如禱告、主禱文、泰澤的簡短祈禱歌</b>。<b>禱告的神學</b>見 C02.8。</p>')
    three = [
        ("為什麼要學", "會眾唱詩時，不一定意識到自己在禱告；知道這點，唱詩會更有意識。"),
        ("學完你能做什麼", "能說出詩可以是禱告；能找出詩裡的呼求；知道泰澤式祈禱歌的特色。"),
        ("這科不做什麼", "不教各宗派的禱告方式；不評價哪種禱告好；不取代牧者或屬靈導師。"),
    ]
    who = [("小白", "先看開場的《與主同住》與路 24:29，再看 3.2。"),
           ("教者", "帶人默想時，用 4.1 的兩首詩。"),
           ("學者", "想查來源，請看第 5 段與英維基各條目。")]
    s1 = std_s1("d1", "D01.8", "詩歌與禱告", "你在這裡 · 唱成禱告", neighbors, DOORS["WORSHIP"]["c"],
                "詩歌與禱告在教會門的崇拜區：前面是詩與講道，後面是節期。方塊都可以點。", intro, three, who)

    f2 = flow(steps4(("靜下來", "安靜一刻"), ("唱或默想", "慢慢地"), ("找呼求", "詩裡向神求什麼"), ("說出來", "自己的話")), "#0369a1")
    s2 = f2 + "\n" + callout("小提醒：", "唱詩可以是禱告，但不是每首詩都適合當作自己的禱告；請按你當下的情況選詩，並可以與牧者或屬靈導師同行。", "warn")

    t = tree("詩歌與禱告", [
        ("禱告", ["讚美", "感謝", "祈求"]),
        ("詩如禱告", ["與主同住", "呼求", "默想"]),
        ("簡短祈禱歌", ["泰澤", "反覆", "安靜"]),
    ])
    r31 = [
        ["禱告<div class=\"en-s\">Prayer</div>", "與敬拜對象溝通的行為", "太 6:9", "—", evc(1, [L_PRAYER, B_MATT6])],
        ["主禱文<div class=\"en-s\">Lord's Prayer</div>", "歸於耶穌的核心禱文", "太 6:9；路 11:1", "主禱文", evc(1, [L_LORD, B_MATT6, B_LUKE11])],
        ["詩作禱告<div class=\"en-s\">Hymn as prayer</div>", "禱告可以是詩歌", "路 24:29", "與主同住", evc(1, [L_PRAYER, L_ABIDE, B_LUKE24])],
        ["泰澤<div class=\"en-s\">Taizé</div>", "簡短反覆、支持禱告與安靜的歌", "—", "求祢俯聽我", evc(1, [L_TAIZE])],
        ["同在<div class=\"en-s\">Abiding</div>", "求神與我們同住", "路 24:29", "與主同住", evc(1, [L_ABIDE, B_LUKE24])],
        ["頌榮<div class=\"en-s\">Doxology</div>", "禱告以頌榮結束", "—", "榮耀都歸與聖父", ev(2, "詮釋")],
    ]
    r32 = [
        ["禱告<div class=\"en-s\">Prayer</div>", "維基：藉有意的溝通，與敬拜對象建立關係；可以是詩歌、信條或自發的話語", "太 6:9", "—", evc(1, [L_PRAYER, B_MATT6], "可核對")],
        ["禱告的形式<div class=\"en-s\">Forms of prayer</div>", "維基：可以是禮儀的一部分；可以獨自，也可以在團體中", "—", "—", evc(1, [L_PRAYER], "可核對")],
        ["主禱文<div class=\"en-s\">Lord's Prayer</div>", "維基：歸於耶穌的核心禱文；馬太與路加各有一個版本，兩者的關係有學術辯論", "太 6:9；路 11:1", "主禱文", evc(1, [L_LORD, B_MATT6, B_LUKE11], "可核對")],
        ["主禱文的用途<div class=\"en-s\">Liturgical use</div>", "維基：大多數基督教宗派在崇拜中使用，禮儀上多用馬太版本", "—", "主禱文", evc(1, [L_LORD], "可核對")],
        ["與主同住<div class=\"en-s\">Abide with Me</div>", "維基：求神一生與我同在、直到死亡的禱告；多配 Eventide（W. H. Monk）", "路 24:29", "與主同住", evc(1, [L_ABIDE, B_LUKE24], "可核對")],
        ["泰澤祈禱歌<div class=\"en-s\">Taizé chants</div>", "維基：簡單、默想式的詩歌，支持禱告與安靜；常是詩篇或其他經文的短句", "—", "求祢俯聽我", evc(1, [L_TAIZE], "可核對")],
    ]
    sub32 = sub("3.2 詩歌與禱告五詞（WORSHIP 教會禮儀型）",
                "<p>下表取自英維基對各條目的描述；<b>不是完整的禱告神學，只列讀聖詩最常用的幾個詞</b>。</p>"
                + table(["詞", "意思（維基）", "經文例", "本站詩例", "證據 · 查證連結"], r32)
                + callout("界線：", "各宗派對禱告的理解與方式不同；本表不評價，也不取代教會的教導。", "warn"),
                block_tag="科型專屬 · WORSHIP")
    s3 = t + "\n" + table31(r31) + "\n" + sub32

    c1 = hymn_card("與主同住", "Abide With Me", "hymn_most_0095", [
        ("詞", "Henry Francis Lyte（1793–1847），英國聖公會牧者（維基）"), ("內容", "求神一生與我同在、直到死亡的禱告（維基）"),
        ("曲", "最常配 EVENTIDE，作者 William Henry Monk（維基）"), ("經文", "維基：背景是路 24:29，以馬忤斯的門徒挽留耶穌")],
        vf("Lyte、Eventide、路 24:29") + "：見 " + L_ABIDE,
        extra_note="維基說這首詩的寫作年份有爭議：一說 1820 年，一說 1847 年他生病時；本頁不作裁決，教學時請說「Lyte 的詩，晚年與病重時相連」或直接引用兩種說法。")
    c2 = hymn_card("求祢俯聽我", "（泰澤式祈禱歌）", "hymn_most_0093", [
        ("類型", "站內詩庫標示為 TAIZE 類"), ("泰澤", "維基：1940 年由 Brother Roger 創立的修士團體，位於法國"),
        ("特色", "維基：簡單、默想式的詩歌，支持禱告與安靜；歌常用多種語言"), ("作曲", "維基：早期音樂多由 Jacques Berthier 作；本詩的作曲者本站未核對")],
        vf("泰澤、1940、簡單默想式詩歌") + "：見 " + L_TAIZE,
        extra_note="這首詩的英文名與曲作者本站尚未核對，故只用維基對泰澤的描述；請以你詩本為準。")
    r41 = [
        ["與主同住（0095）", "整首是向神的呼求：求祢同住", "英維基 Abide with Me", evc(1, [L_ABIDE])],
        ["求祢俯聽我（0093）", "泰澤式：短、反覆、默想", "英維基 Taizé Community", evc(1, [L_TAIZE])],
        ["比較重點", "一首是詩人的長禱，一首是會眾反覆的短禱", "站內比較", ev(2, "詮釋")],
    ]
    sub41 = sub("4.1 站內兩首：詩怎樣成為禱告", table(["聖詩", "禱告上的看點", "備註", "證據 · 查證連結"], r41))
    sub42 = sub("4.2 三個觀察重點", """<ol>
<li><strong>詩可以就是禱告。</strong>維基說禱告可以是詩歌；《與主同住》是求神同在的禱告。<span class="ev l1">可核對</span></li>
<li><strong>泰澤的歌短而反覆。</strong>維基說它支持禱告與安靜，常是詩篇等經文的短句。<span class="ev l1">可核對</span></li>
<li><strong>不同的詩適合不同的時候。</strong>長禱適合獨處，短反覆適合團體默想；這是教學觀察。<span class="ev l2">詮釋</span></li>
</ol>""")
    f4 = flow(steps4(("靜", "安靜一刻"), ("唱", "慢慢唱"), ("找", "找出呼求"), ("說", "用自己的話")), "#0369a1")
    s4 = f4 + "\n" + c1 + "\n" + c2 + "\n" + sub41 + "\n" + sub42

    s5 = std_s5(
        "Prayer、Lord's Prayer、Abide with Me、Taizé Community（英維基）；太 6:9、路 11:1、路 24:29（和合本）。",
        "「長禱」與「短反覆」的比較；詩例與禱告概念的對應。",
        "各宗派的禱告傳統；華人教會的禱告用詩；《求祢俯聽我》的原曲與作者；《與主同住》的寫作年份。",
        ['<a href="C02-8-prayer.html">C02.8 禱告（站內）</a>', '<a href="D01-1-order-of-worship-liturgy.html">D01.1 崇拜程序與禮儀（站內）</a>',
         '<a href="C04-1-hymn-based-devotion.html">C04.1 詩歌靈修法（站內）</a>', '<a href="../prisms/prism_08_liturgy.html">十五看法 · 08 禮儀（站內）</a>',
         '<a href="../prisms/prism_12_pastoral.html">十五看法 · 12 牧養（站內）</a>', '<a href="../yt_library.html">聖詩影音庫（站內）</a>'],
        [wiki_li("Prayer", "Prayer", OK), wiki_li("Lord's Prayer", "Lord's_Prayer", OK), wiki_li("Abide with Me", "Abide_with_Me", OK),
         wiki_li("Taizé Community", "Taizé_Community", OK), ext_li("BibleGateway 和合本：路加福音 24 章", bg_url("Luke 24"))],
        ['<span class="pending">影片待補</span> 《與主同住》與泰澤祈禱歌的演唱版本待挑選'],
        ["本科講義（PDF／投影片） %s" % ev(3, "待製作"), "唱詩禱告默想卡（可列印） %s" % ev(3, "待製作")],
        ["禱告 · Prayer", "主禱文 · Lord's Prayer", "同在 · Abide", "泰澤 · Taizé", "呼求 · Invocation", "默想 · Meditation",
         "頌榮 · Doxology", "晚禱 · Evening prayer", "安靜 · Silence", "反覆 · Repetition"],
        ["各宗派對禱告的理解不同；本頁不評價。",
         "「長禱」「短反覆」的比較是教學歸納，不是維基的原話。",
         '<span class="pending">待核</span> 《求祢俯聽我》的英文名與曲作者；《與主同住》的寫作年份；中文詩本版本。'])

    s6 = std_s6(steps4(("看", "練習 A：找呼求"), ("玩", "配對小遊戲"), ("說", "練習 B：討論"), ("備", "練習 C：備課")),
                ("① 練習 A：找呼求 · 5 分鐘 · 個人", "慢慢讀《與主同住》第一節，找出詩裡向神求的句子；再用自己的話寫下一句今天想向神說的話。",
                 "我想向神說……"),
                ("② 配對小遊戲：這句話說的是什麼？", "答案取自 3.2 與維基 Prayer、Abide with Me、Taizé Community（第一層「可核對」）。"),
                ("③ 練習 B：小組討論 · 10 分鐘 · 小組", "你們什麼時候最想唱《與主同住》這類詩？短而反覆的歌會不會幫助你安靜？", "我們的討論記錄……"),
                ("④ 練習 C：備課 · 20 分鐘 · 教者", "設計一個 15 分鐘小活動：先靜默一分鐘，再慢唱《與主同住》，最後請學員寫一句自己的禱告。"),
                '<a href="D01-9-church-year-festivals.html">打開 D01.9 節期與教會年曆 →</a>',
                [("維基說禱告可以是什麼形式？", "詩歌、信條或自發的話語。"),
                 ("《與主同住》最常配哪個曲調？", "Eventide（W. H. Monk）。"),
                 ("泰澤的音樂有什麼特色？", "簡單、默想式、短句、反覆。"),
                 ("主禱文在禮儀上多用哪個福音書的版本？", "馬太。")],
                [("D01-9-church-year-festivals.html", "同門 · 下一科", "D01.9 節期與教會年曆", "一年的節奏"),
                 ("D01-1-order-of-worship-liturgy.html", "同門 · 回看", "D01.1 崇拜程序與禮儀", "詩放在哪裡"),
                 ("C02-8-prayer.html", "跨門 · 信仰", "C02.8 禱告", "禱告的神學")] + STD_NEXT_TAIL)
    pairs = [("與敬拜對象溝通的行為，可以是詩歌", "禱告"), ("歸於耶穌的核心禱文，馬太與路加各有版本", "主禱文"),
             ("《與主同住》最常配的曲調", "Eventide"), ("簡單默想式、支持禱告與安靜的歌，來自法國的修士團體", "泰澤"),
             ("《與主同住》的經文背景是路加福音第幾章？", "路 24")]
    opts = ["禱告", "主禱文", "Eventide", "泰澤", "路 24"]
    return finish(p, s1, s2, s3, s4, s5, s6, pairs, opts)
