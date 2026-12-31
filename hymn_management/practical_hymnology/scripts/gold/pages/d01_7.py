# -*- coding: utf-8 -*-
from pagekit import *

FILE = "D01-7-hymns-sacraments.html"

L_BAP = W("英維基 Baptism", "Baptism")
L_EUC = W("英維基 Eucharist", "Eucharist")
L_MORTAL = W("英維基 Let all mortal flesh keep silence", "Let_All_Mortal_Flesh_Keep_Silence")
L_BREAD = W("英維基 Let us break bread together", "Let_Us_Break_Bread_Together")
L_SAWARD = W("英維基 Michael Saward (priest)", "Michael_Saward_(priest)")
B_MT28 = bib("太 28:19", "Matthew 28:19")
B_1COR11 = bib("林前 11:26", "1 Corinthians 11:26")
B_ROM6 = bib("羅 6:4", "Romans 6:4")


def build():
    p = dict(code="D01.7", door="WORSHIP", zh="詩歌與聖禮", en="Hymns & Sacraments", type_label="WORSHIP 教會禮儀型",
             lens_badge="看法 08 禮儀 · 02 神學", route_badge="站內路線：主日崇拜（待編號）")
    p["lead"] = ("洗禮與聖餐是教會最古老的兩個儀式，詩歌常在其中。這一科只講五樣：洗禮、聖餐、聖禮與禮儀（ordinance）、各傳統的差異、聖禮中的詩歌；"
                 "再用站內兩首詩，看看詩歌怎樣陪伴聖餐。")
    hook = "我們唱「凡有血氣皆當靜默」的時候，唱的是一首非常古老的聖餐詩；維基說，它最早可追溯到至少主後 275 年。"
    p["opening"] = opening(
        hook,
        '<blockquote>Let all mortal flesh keep silence</blockquote>'
        '<p class="zh-t">這首詩的英文首句（公有領域）。站內詩頁題為「凡有血氣皆當靜默」。</p>',
        '<p style="margin:0 0 6px">%s</p>'
        '<p class="zh-t"><span class="pending">影片待補</span> 本科暫無已核實的影片；請按上方連結在 YouTube 搜尋，聽聽這首詩。</p>'
        % med("YouTube 搜尋", "https://www.youtube.com/results?search_query=Let+all+mortal+flesh+keep+silence+Picardy"),
        '<blockquote>你們每逢吃這餅，喝這杯，是表明主的死，直等到他來。<br>—— 林前 11:26（和合本）</blockquote>' + B_1COR11,
        '<span class="pending">名人引文待補</span>'
        '<blockquote>Baptism is a Christian rite of initiation almost invariably with the use of water.</blockquote>'
        '<p class="zh-t"><b>這是維基對「洗禮」的描述，不是名人金句。</b>意譯：洗禮是基督教的入門儀式，幾乎總是用水。</p>' + L_BAP)

    neighbors = [
        dict(label="D01.1 崇拜程序與禮儀", sub="一堂崇拜的次序", href="D01-1-order-of-worship-liturgy.html"),
        dict(label="D01.2 崇拜神學", sub="為何敬拜", href="D01-2-theology-of-worship.html"),
        dict(label="D01.6 詩歌與講道", sub="詩與道相連", href="D01-6-hymns-preaching.html"),
        dict(label="D01.8 詩歌與禱告", sub="崇拜裡的配合", href="D01-8-hymns-prayer.html"),
        dict(label="C02.7 聖禮", sub="聖禮的神學", href="C02-7-sacraments.html"),
        dict(label="D01.9 節期與教會年曆", sub="一年的節期", href="D01-9-church-year-festivals.html"),
    ]
    intro = ('<p><strong>詩歌與聖禮（Hymns &amp; Sacraments）</strong>這一科問的是：洗禮與聖餐裡，詩歌可以做什麼？維基說兩者在多數教會是聖禮（sacrament），在另一些教會是儀式（ordinance）。'
             '本科只取五樣：<b>洗禮、聖餐、聖禮與儀式、各傳統的差異、聖禮中的詩歌</b>。'
             '聖禮的神學見 C02.7，崇拜的次序見 D01.1。</p>')
    three = [
        ("為什麼要學", "洗禮與聖餐的詩歌要小心選：選錯了，可能與教會的理解不合。"),
        ("學完你能做什麼", "能說出洗禮與聖餐的基本意思；能分辨各傳統的差異；能為一次聖餐選出一首相配的詩。"),
        ("這科不做什麼", "不裁決聖禮的教義爭議（如基督怎樣臨在、嬰孩是否受洗）；不取代牧者與教會的決定。"),
    ]
    who = [("小白", "先看開場詩的第一行，想想「靜默」在聖餐裡是什麼意思。"),
           ("教者", "用 4.1 的兩首詩，讓學員說說「這首詩適合在聖餐的哪個時刻」。"),
           ("學者", "想核對，請看第 5 段與英維基各條目。")]
    s1 = std_s1("d1", "D01.7", "詩歌與聖禮", "你在這裡 · 水與餅", neighbors, DOORS["WORSHIP"]["c"],
                "詩歌與聖禮在教會門的主日崇拜區：旁邊是程序、崇拜神學、講道與禱告，也連到聖禮神學與節期。方塊都可以點。", intro, three, who,
                note="金級（AI 起草・自動檢查通過・未經人審）。聖禮的教義各傳統看法不同，本站只說維基所述的事實，不作裁決；請以牧者與教會的立場為準。")

    f2 = flow(steps4(("問", "哪個聖禮"), ("想", "教會怎麼理解"), ("找", "找相配的詩"), ("唱", "一起唱")), "#c2410c")
    s2 = f2 + "\n" + callout("小提醒：", "洗禮與聖餐的意義，各傳統有不同的理解。選詩前請先問牧者，確認詩的內容與教會的理解相符。", "warn")

    t = tree("詩歌與聖禮", [
        ("洗禮", ["水", "三一之名"]),
        ("聖餐", ["餅與杯", "記念"]),
        ("差異", ["聖禮／儀式", "嬰孩／信徒"]),
    ])
    r31 = [
        ["洗禮<div class=\"en-s\">Baptism</div>", "基督教的入門儀式，幾乎總是用水", "太 28:19；羅 6:4", "—", evc(1, [L_BAP, B_MT28, B_ROM6])],
        ["聖餐<div class=\"en-s\">Eucharist</div>", "又稱主餐；耶穌在最後晚餐設立；原意是「感恩」", "林前 11:26", "凡有血氣皆當靜默", evc(1, [L_EUC, B_1COR11, L_MORTAL])],
        ["聖禮／儀式<div class=\"en-s\">Sacrament / ordinance</div>", "多數教會稱聖禮，另一些稱儀式", "—", "—", evc(1, [L_BAP, L_EUC])],
        ["各傳統的差異<div class=\"en-s\">Traditions differ</div>", "基督怎樣臨在、嬰孩或信徒受洗，各傳統不同", "—", "—", evc(1, [L_BAP, L_EUC])],
        ["聖禮中的詩歌<div class=\"en-s\">Hymns</div>", "詩歌可陪伴聖禮", "—", "我們跪在主面前同擘餅", evc(1, [L_BREAD, L_MORTAL])],
    ]
    r32 = [
        ["洗禮", "維基：基督教的入門儀式，幾乎總是用水；可用灑水、倒水或浸入；傳統上為三一各位施行一次", "太 28:19；羅 6:4", "—", evc(1, [L_BAP, B_MT28, B_ROM6], "可核對")],
        ["聖餐", "維基：又稱主餐，原文意為「感恩」；多數教會視為聖禮，另一些視為儀式；基督徒相信是耶穌在最後晚餐設立", "林前 11:26", "凡有血氣皆當靜默", evc(1, [L_EUC, B_1COR11], "可核對")],
        ["洗禮的差異", "維基：多數基督徒為嬰孩施洗；浸信會等只承認信徒洗禮；貴格會、救世軍等不施行水洗", "—", "—", evc(1, [L_BAP], "可核對")],
        ["聖餐的差異", "維基：基督徒大多承認基督在聖餐中有特別的臨在，但對如何臨在看法不同；餅酒的種類也不同", "—", "—", evc(1, [L_EUC], "可核對")],
        ["聖餐詩", "維基：Let all mortal flesh 原是為聖雅各禮儀的奉獻時刻而作的希臘文詩", "—", "凡有血氣皆當靜默", evc(1, [L_MORTAL], "可核對")],
    ]
    sub32 = sub("3.2 詩歌與聖禮五詞（WORSHIP 教會禮儀型）",
                "<p>下表取自英維基；<b>只取最基本的事實</b>，不是完整的聖禮神學。</p>"
                + table(["詞", "意思（維基）", "經文例", "本站詩例", "證據 · 查證連結"], r32)
                + callout("不作裁決：", "洗禮與聖餐的教義（聖禮或儀式？基督怎樣臨在？嬰孩或信徒？）是歷史上的爭議。本表只列維基所述各傳統的立場，不判斷誰對；請以牧者與教會的立場為準。", "warn"),
                block_tag="科型專屬 · WORSHIP")
    s3 = t + "\n" + table31(r31) + "\n" + sub32

    c1 = hymn_card("凡有血氣皆當靜默", "Let All Mortal Flesh Keep Silence", "hymn_most_0133", [
        ("來源", "維基：古老的聖餐詩；原為聖雅各禮儀奉獻時的希臘文詩；可追溯到至少主後 275 年"),
        ("經文根據", "維基：據哈巴谷書 2:20 與撒迦利亞書 2:13"),
        ("曲", "PICARDY（法國中世紀民謠）；Vaughan Williams 的編曲使它在各教會普及（維基）"),
        ("英譯", "Gerard Moultrie 自希臘文翻譯（維基）")],
        vf("來源與英譯") + "：見 " + L_MORTAL,
        extra_note="這是維基所述的歷史；各教會如何在崇拜中使用，請看自己教會的安排。")
    c2 = hymn_card("我們跪在主面前同擘餅", "Let Us Break Bread Together", "hymn_most_0137", [
        ("類型", "傳統基督教詩歌；維基說是黑人靈歌的傳統"),
        ("出版", "維基：1926 年在 The Second Book of Negro Spirituals 發表後廣為人知"),
        ("曲調", "旋律簡單、大調（維基）"),
        ("用途", "維基：常用於聖餐禮拜")],
        vf("類型與出版") + "：見 " + L_BREAD,
        extra_note="維基提到這首詩與「地下鐵路」逃亡的說法；本站未能核實，不採用。")
    r41 = [
        ["凡有血氣皆當靜默（0133）", "古老的聖餐詩，主題是在神面前靜默", "維基：至少主後 275 年", evc(1, [L_MORTAL])],
        ["我們跪在主面前同擘餅（0137）", "靈歌傳統，旋律簡單；用於聖餐", "維基：1926 年出版", evc(1, [L_BREAD])],
    ]
    sub41 = sub("4.1 站內兩首：古老聖餐詩與靈歌", table(["聖詩", "聖餐上的看點", "備註", "證據 · 查證連結"], r41))
    sub42 = sub("4.2 三個觀察重點", """<ol>
<li><strong>聖餐詩可以很古老。</strong>《凡有血氣皆當靜默》據維基可追溯到至少主後 275 年。<span class="ev l1">可核對</span></li>
<li><strong>聖餐詩可以很簡單。</strong>《我們跪在主面前同擘餅》的旋律簡單、詩詞簡單；維基說它常用於聖餐禮拜。<span class="ev l1">可核對</span></li>
<li><strong>同一個聖禮，詩可以有不同的氣氛。</strong>一首靜默、一首親切；怎樣選，是帶領者與牧者的決定。<span class="ev l2">詮釋</span></li>
</ol>""")
    f4 = flow(steps4(("問", "哪個聖禮"), ("想", "教會怎麼理解"), ("找", "找相配的詩"), ("唱", "一起唱")), "#c2410c")
    s4 = f4 + "\n" + c1 + "\n" + c2 + "\n" + sub41 + "\n" + sub42

    s5 = std_s5(
        "Baptism、Eucharist、Let All Mortal Flesh Keep Silence、Let us break bread together、Michael Saward (priest)（英維基）；太 28:19、羅 6:4、林前 11:26（和合本）。",
        "「聖餐詩的氣氛」等教學說明；詩例與聖禮的對應。",
        "各傳統聖禮神學的細節；《水禮印記》（0132）的詩歌背景（本科暫無該詩的可核對條目）；各詩本的詩文差異；影片；教學的課時安排。",
        ['<a href="D01-1-order-of-worship-liturgy.html">D01.1 崇拜程序與禮儀（站內）</a>', '<a href="D01-2-theology-of-worship.html">D01.2 崇拜神學（站內）</a>',
         '<a href="C02-7-sacraments.html">C02.7 聖禮（站內）</a>', '<a href="../prisms/prism_08_liturgy.html">十五看法 · 08 禮儀（站內）</a>',
         '<a href="../prisms/prism_02_theology.html">十五看法 · 02 神學（站內）</a>', '<a href="../yt_library.html">聖詩影音庫（站內）</a>'],
        [wiki_li("Baptism", "Baptism", OK), wiki_li("Eucharist", "Eucharist", OK),
         wiki_li("Let All Mortal Flesh Keep Silence", "Let_All_Mortal_Flesh_Keep_Silence", OK),
         wiki_li("Let us break bread together", "Let_Us_Break_Bread_Together", OK),
         wiki_li("Michael Saward (priest)", "Michael_Saward_(priest)", OK)],
        ['<a href="https://www.youtube.com/results?search_query=Let+all+mortal+flesh+keep+silence+Picardy" target="_blank" rel="noopener">YouTube 搜尋：Let all mortal flesh keep silence</a> %s <span class="pending">影片待補</span>' % OK],
        ["本科講義（PDF／投影片） %s" % ev(3, "待製作"), "聖禮選詩討論卡（可列印） %s" % ev(3, "待製作")],
        ["洗禮 · Baptism", "聖餐 · Eucharist", "主餐 · Lord's Supper", "聖禮 · Sacrament", "儀式 · Ordinance", "嬰孩洗禮 · Infant baptism",
         "信徒洗禮 · Believer's baptism", "最後晚餐 · Last Supper", "靈歌 · Spiritual", "聖雅各禮儀 · Liturgy of St James"],
        ["尚未有已核實的影片；請自行搜尋判斷。",
         "聖禮的教義爭議，本站不裁決。",
         '<span class="pending">待核</span> 《水禮印記》的詩歌背景；詩與各教會聖餐實踐的關係。'])

    s6 = std_s6(steps4(("看", "練習 A：問聖禮"), ("玩", "配對小遊戲"), ("說", "練習 B：討論"), ("備", "練習 C：備課")),
                ("① 練習 A：問聖禮 · 5 分鐘 · 個人", "寫下你的教會怎樣稱呼洗禮與聖餐（聖禮或儀式？），再選一首你教會在聖餐時唱的詩，寫下它說了什麼。",
                 "我的教會與我選的詩……"),
                ("② 配對小遊戲：這句話說的是什麼？", "答案取自 3.2 與維基 Baptism、Eucharist、Let All Mortal Flesh（第一層「可核對」）。"),
                ("③ 練習 B：小組討論 · 10 分鐘 · 小組", "一首靜默的聖餐詩與一首親切的聖餐詩，各適合在聖餐的哪個時刻？為什麼？", "我們的討論記錄……"),
                ("④ 練習 C：備課 · 20 分鐘 · 教者", "設計一個 15 分鐘活動：用《凡有血氣皆當靜默》與林前 11:26，帶學員說說「聖餐」。結尾說明：各教會的理解不同，請以牧者的指引為準。"),
                '<a href="D01-8-hymns-prayer.html">打開 D01.8 詩歌與禱告 →</a>',
                [("維基說洗禮是什麼？", "基督教的入門儀式，幾乎總是用水。"),
                 ("Eucharist 的原文意思是什麼？", "感恩。"),
                 ("《凡有血氣皆當靜默》的曲調叫什麼？", "PICARDY。"),
                 ("《我們跪在主面前同擘餅》屬於哪種傳統？", "黑人靈歌。")],
                [("D01-8-hymns-prayer.html", "同門 · 下一科", "D01.8 詩歌與禱告", "崇拜裡的配合"),
                 ("C02-7-sacraments.html", "跨門 · 信仰", "C02.7 聖禮", "聖禮的神學"),
                 ("D01-9-church-year-festivals.html", "同門 · 延伸", "D01.9 節期與教會年曆", "一年的節期")] + STD_NEXT_TAIL)
    pairs = [("基督教的入門儀式，幾乎總是用水", "洗禮"), ("Eucharist 的原文意思", "感恩"),
             ("《凡有血氣皆當靜默》的曲調", "PICARDY"), ("《我們跪在主面前同擘餅》屬於哪種傳統？", "黑人靈歌"),
             ("多數教會稱聖餐為聖禮，另一些稱它為什麼？", "儀式")]
    opts = ["洗禮", "感恩", "PICARDY", "黑人靈歌", "儀式"]
    return finish(p, s1, s2, s3, s4, s5, s6, pairs, opts)
