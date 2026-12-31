# -*- coding: utf-8 -*-
from pagekit import *

FILE = "D01-2-theology-of-worship.html"

L_CW = W("英維基 Christian worship", "Christian_worship")
L_LIT = W("英維基 Liturgy", "Liturgy")
L_GRANT = W("英維基 Robert Grant (MP)", "Robert_Grant_(MP)")
L_HOLY = W("英維基 Holy God, We Praise Thy Name", "Holy_God,_We_Praise_Thy_Name")
L_P104 = W("英維基 Book of Psalms", "Book_of_Psalms")
B_JN4 = bib("約 4:24", "John 4:24")
B_PS95 = bib("詩 95:6", "Psalm 95:6")
B_PS29 = bib("詩 29:2", "Psalm 29:2")


def build():
    p = dict(code="D01.2", door="WORSHIP", zh="崇拜神學", en="Theology of Worship", type_label="WORSHIP 教會禮儀型",
             lens_badge="看法 08 禮儀 · 02 神學", route_badge="站內路線：主日崇拜（待編號）")
    p["lead"] = ("為什麼要敬拜？敬拜的時候，我們在做什麼？這一科只講五樣：敬拜、禮儀、靈與誠實、會眾的詩歌、信與禱的關係；"
                 "再用站內兩首詩，看看詩歌怎樣在崇拜裡說出對神的敬意。")
    hook = "我們唱「來敬拜榮耀王」的時候，唱的是 Robert Grant 根據詩篇 104 所寫的詩；維基說，這是他最著名的聖詩。"
    p["opening"] = opening(
        hook,
        '<blockquote>O worship the King</blockquote>'
        '<p class="zh-t">Robert Grant 詩的首句（公有領域；英維基 Robert Grant 條引錄）。站內詩頁題為「來敬拜榮耀王」。</p>',
        '<p style="margin:0 0 6px">%s</p>'
        '<p class="zh-t"><span class="pending">影片待補</span> 本科暫無已核實的影片；請按上方連結在 YouTube 搜尋，聽聽這首敬拜詩。</p>'
        % med("YouTube 搜尋", "https://www.youtube.com/results?search_query=O+Worship+the+King+hymn"),
        '<blockquote>神是個靈，所以拜他的必須用心靈和誠實拜他。<br>—— 約 4:24（和合本）</blockquote>' + B_JN4,
        '<span class="pending">名人引文待補</span>'
        '<blockquote>In Christianity, worship is the act of attributing reverent honour and homage to God.</blockquote>'
        '<p class="zh-t"><b>這是維基對「基督教敬拜」的描述，不是名人金句。</b>意譯：在基督教裡，敬拜是向神獻上敬重與尊榮的行動。</p>' + L_CW)

    neighbors = [
        dict(label="D01.1 崇拜程序與禮儀", sub="一堂崇拜的次序", href="D01-1-order-of-worship-liturgy.html"),
        dict(label="D01.3 詩歌選擇", sub="崇拜裡怎樣選", href="D01-3-song-selection.html"),
        dict(label="D01.5 會眾參與", sub="會眾怎樣一起唱", href="D01-5-congregational-participation.html"),
        dict(label="D01.8 詩歌與禱告", sub="崇拜裡的配合", href="D01-8-hymns-prayer.html"),
        dict(label="C02.1 神論", sub="我們敬拜誰", href="C02-1-doctrine-of-god.html"),
        dict(label="C04.3 聖詩神學總論", sub="詩歌的神學", href="C04-3-theology-of-hymnody.html"),
    ]
    intro = ('<p><strong>崇拜神學（Theology of Worship）</strong>這一科問的是：敬拜是什麼？詩歌在敬拜中做什麼？維基說，敬拜是向神獻上敬重與尊榮的行動；'
             '新約的敬拜多表現為讚美與感謝，是人對神榮耀的適當回應。本科只取五樣：<b>敬拜、禮儀、靈與誠實、會眾的詩歌、信與禱的關係</b>。'
             '崇拜的次序見 D01.1，選歌見 D01.3，會眾怎樣參與見 D01.5。</p>')
    three = [
        ("為什麼要學", "選詩、領詩、設計崇拜，都需要知道敬拜是什麼；否則只是在安排節目。"),
        ("學完你能做什麼", "能說出敬拜的基本意思；能分辨各傳統的崇拜風格；能說出一首詩在崇拜裡的作用。"),
        ("這科不做什麼", "不評論哪個教會的崇拜「更對」；不討論聖餐與洗禮的細節（見 D01.7）；不取代牧者與教會的決定。"),
    ]
    who = [("小白", "先看開場詩的第一行，想想「敬拜王」是什麼意思。"),
           ("教者", "用 4.1 的兩首詩，讓學員說說「這首詩在崇拜裡做什麼」。"),
           ("學者", "想核對，請看第 5 段與英維基各條目。")]
    s1 = std_s1("d1", "D01.2", "崇拜神學", "你在這裡 · 為何敬拜", neighbors, DOORS["WORSHIP"]["c"],
                "崇拜神學在教會門的主日崇拜區：旁邊是程序、選歌、會眾參與與禱告，也連到神論與詩歌神學。方塊都可以點。", intro, three, who)

    f2 = flow(steps4(("問", "敬拜誰"), ("想", "怎樣回應"), ("看", "詩的作用"), ("唱", "一起唱")), "#c2410c")
    s2 = f2 + "\n" + callout("小提醒：", "各傳統的崇拜風格差別很大（禮儀式、即興、靈恩）。本科只說維基所述的基本事實，不評論哪一種更好。", "warn")

    t = tree("崇拜神學", [
        ("對象", ["神的榮耀", "讚美與感謝"]),
        ("形式", ["禮儀", "即興"]),
        ("詩歌", ["會眾一起唱", "回應神"]),
    ])
    r31 = [
        ["敬拜<div class=\"en-s\">Worship</div>", "向神獻上敬重與尊榮的行動", "詩 95:6；詩 29:2", "來敬拜榮耀王", evc(1, [L_CW, B_PS95, B_PS29, L_GRANT])],
        ["禮儀<div class=\"en-s\">Liturgy</div>", "源自希臘文，意為「公共服事」，即「眾人的工作」", "—", "—", evc(1, [L_CW, L_LIT])],
        ["靈與誠實<div class=\"en-s\">Spirit &amp; truth</div>", "耶穌說真敬拜的人要用心靈和誠實拜父", "約 4:24", "—", evc(1, [L_CW, B_JN4])],
        ["會眾詩歌<div class=\"en-s\">Congregational hymn</div>", "崇拜中眾人一起唱的詩", "—", "赞美真神", evc(1, [L_CW, L_HOLY])],
        ["信與禱<div class=\"en-s\">Lex orandi</div>", "「禱告的規則就是信仰的規則」", "—", "—", evc(1, [L_CW])],
    ]
    r32 = [
        ["敬拜", "維基：向神獻上敬重與尊榮；新約多表現為讚美與感謝，是對神榮耀的適當回應", "詩 95:6；詩 29:2", "來敬拜榮耀王", evc(1, [L_CW, B_PS95, B_PS29], "可核對")],
        ["禮儀", "維基：希臘文 leitourgia 意為「公共服事」，字面是「眾人的工作」", "—", "—", evc(1, [L_CW], "可核對")],
        ["歷史上的崇拜", "維基：大部分歷史上的公共崇拜是禮儀式的，以禱告與詩歌為特色，文本取自聖經，尤其是詩篇", "—", "—", evc(1, [L_CW], "可核對")],
        ["風格差異", "維基：浸信會與衛理宗可能有即興禱告、見證與呼召；靈恩傳統視敬拜為更不拘形式的歸榮耀", "—", "—", evc(1, [L_CW], "可核對")],
        ["Lex orandi", "維基：拉丁文 lex orandi, lex credendi，意為崇拜的內容表達、教導並規範信仰", "—", "—", evc(1, [L_CW], "可核對")],
    ]
    sub32 = sub("3.2 崇拜神學五詞（WORSHIP 教會禮儀型）",
                "<p>下表取自英維基；<b>只取最基本的意思</b>，不是完整的崇拜神學。</p>"
                + table(["詞", "意思（維基）", "經文例", "本站詩例", "證據 · 查證連結"], r32)
                + callout("界線：", "本表不評論各傳統的崇拜風格孰優孰劣；各教會的決定請以牧者與教會的立場為準。", "warn"),
                block_tag="科型專屬 · WORSHIP")
    s3 = t + "\n" + table31(r31) + "\n" + sub32

    c1 = hymn_card("來敬拜榮耀王", "O Worship the King", "hymn_most_0002", [
        ("詞", "Robert Grant（1779–1838），英國律師與國會議員（維基）"),
        ("根據", "維基：以詩篇 104 為本；是他最著名的聖詩"),
        ("曲", "本站詩庫標示為「歸於」某作曲者，詳見站內詩頁"),
        ("用途", "敬拜王的詩")],
        vf("作者與根據的詩篇") + "：見 " + L_GRANT,
        extra_note="維基的 Grant 條目只簡述這首詩；曲調的細節請看站內詩頁。")
    c2 = hymn_card("赞美真神", "Holy God, We Praise Thy Name", "hymn_most_0147", [
        ("詞", "Ignaz Franz；1771 年（德文 Großer Gott, wir loben dich），釋義自 Te Deum（維基）"),
        ("英譯", "Clarence A. Walworth；1858 年（維基）"),
        ("用途", "維基：常作為重要禮儀場合的結束詩歌；也用於天主教的聖體降福禮"),
        ("結構", "維基：讚美父（英文 1–4 節）、子（5–7 節）與祈求（第 8 節）")],
        vf("作者與譯者") + "：見 " + L_HOLY,
        extra_note="維基記載這首詩在 1939–1941 年間曾被納粹時期的德國軍用與「德意志基督徒」詩本改寫；這提醒我們，崇拜用詩歌會表達並塑造信仰。")
    r41 = [
        ["來敬拜榮耀王（0002）", "敬拜王；以詩篇 104 為本", "維基：Grant 最著名的聖詩", evc(1, [L_GRANT])],
        ["赞美真神（0147）", "三一式結構：讚美父、子，並祈求；常作結束詩歌", "維基：1771 年德文原詩", evc(1, [L_HOLY])],
    ]
    sub41 = sub("4.1 站內兩首：敬拜王與三一式讚美", table(["聖詩", "崇拜上的看點", "備註", "證據 · 查證連結"], r41))
    sub42 = sub("4.2 三個觀察重點", """<ol>
<li><strong>敬拜是對神榮耀的回應。</strong>維基說新約的敬拜多是讚美與感謝。<span class="ev l1">可核對</span></li>
<li><strong>崇拜用的詩，會塑造我們的信仰。</strong>這是維基所說 lex orandi, lex credendi 的意思；《赞美真神》被改寫的歷史是一個提醒。<span class="ev l1">可核對</span></li>
<li><strong>詩的結構可以幫助敬拜。</strong>《赞美真神》先讚美父，再讚美子，最後祈求；這是維基所述的結構，怎樣運用是教學問題。<span class="ev l2">詮釋</span></li>
</ol>""")
    f4 = flow(steps4(("問", "敬拜誰"), ("想", "怎樣回應"), ("看", "詩的作用"), ("唱", "一起唱")), "#c2410c")
    s4 = f4 + "\n" + c1 + "\n" + c2 + "\n" + sub41 + "\n" + sub42

    s5 = std_s5(
        "Christian worship、Liturgy、Robert Grant (MP)、Holy God, We Praise Thy Name、Book of Psalms（英維基）；約 4:24、詩 95:6、詩 29:2（和合本）。",
        "「詩的結構可以幫助敬拜」等教學說明；詩例與崇拜概念的對應。",
        "各傳統崇拜神學的細節；《來敬拜榮耀王》的曲調與歷史；各詩本的詩文差異；影片；教學的課時安排。",
        ['<a href="D01-1-order-of-worship-liturgy.html">D01.1 崇拜程序與禮儀（站內）</a>', '<a href="D01-3-song-selection.html">D01.3 詩歌選擇（站內）</a>',
         '<a href="D01-5-congregational-participation.html">D01.5 會眾參與（站內）</a>', '<a href="../prisms/prism_08_liturgy.html">十五看法 · 08 禮儀（站內）</a>',
         '<a href="../prisms/prism_09_church.html">十五看法 · 09 教會（站內）</a>', '<a href="../yt_library.html">聖詩影音庫（站內）</a>'],
        [wiki_li("Christian worship", "Christian_worship", OK), wiki_li("Liturgy", "Liturgy", OK),
         wiki_li("Robert Grant (MP)", "Robert_Grant_(MP)", OK), wiki_li("Holy God, We Praise Thy Name", "Holy_God,_We_Praise_Thy_Name", OK),
         wiki_li("Book of Psalms", "Book_of_Psalms", OK)],
        ['<a href="https://www.youtube.com/results?search_query=O+Worship+the+King+hymn" target="_blank" rel="noopener">YouTube 搜尋：O Worship the King</a> %s <span class="pending">影片待補</span>' % OK],
        ["本科講義（PDF／投影片） %s" % ev(3, "待製作"), "崇拜神學討論卡（可列印） %s" % ev(3, "待製作")],
        ["敬拜 · Worship", "禮儀 · Liturgy", "靈與誠實 · Spirit and truth", "會眾詩歌 · Congregational hymn", "Lex orandi", "讚美 · Praise",
         "感謝 · Thanksgiving", "聖體降福禮 · Benediction", "詩篇 · Psalter", "三一 · Trinity"],
        ["尚未有已核實的影片；請自行搜尋判斷。",
         "各傳統的崇拜風格孰優孰劣，本站不評論。",
         '<span class="pending">待核</span> 《來敬拜榮耀王》的曲調；各詩本的詩文差異。'])

    s6 = std_s6(steps4(("看", "練習 A：問敬拜誰"), ("玩", "配對小遊戲"), ("說", "練習 B：討論"), ("備", "練習 C：備課")),
                ("① 練習 A：問敬拜誰 · 5 分鐘 · 個人", "選一首你教會常唱的詩，寫下它在敬拜誰、怎樣描述神、邀請會眾做什麼。",
                 "我選的詩與我的觀察……"),
                ("② 配對小遊戲：這句話說的是什麼？", "答案取自 3.2 與維基 Christian worship、Liturgy、Holy God（第一層「可核對」）。"),
                ("③ 練習 B：小組討論 · 10 分鐘 · 小組", "「用心靈和誠實」對我們的崇拜有什麼提醒？詩歌可以怎樣幫助、又可能怎樣妨礙？", "我們的討論記錄……"),
                ("④ 練習 C：備課 · 20 分鐘 · 教者", "設計一個 15 分鐘活動：用《來敬拜榮耀王》與詩 95:6，帶學員說說「敬拜」。結尾說明：各教會的崇拜風格不同，請以牧者的指引為準。"),
                '<a href="D01-3-song-selection.html">打開 D01.3 詩歌選擇 →</a>',
                [("維基說敬拜是什麼？", "向神獻上敬重與尊榮的行動。"),
                 ("leitourgia 的字面意思是什麼？", "眾人的工作（公共服事）。"),
                 ("《來敬拜榮耀王》以哪一篇詩篇為本？", "詩篇 104。"),
                 ("《赞美真神》的原作者是誰？", "Ignaz Franz。")],
                [("D01-3-song-selection.html", "同門 · 下一科", "D01.3 詩歌選擇", "崇拜裡怎樣選"),
                 ("C04-3-theology-of-hymnody.html", "跨門 · 信仰", "C04.3 聖詩神學總論", "詩歌的神學"),
                 ("D01-5-congregational-participation.html", "同門 · 延伸", "D01.5 會眾參與", "會眾怎樣一起唱")] + STD_NEXT_TAIL)
    pairs = [("向神獻上敬重與尊榮的行動", "敬拜"), ("leitourgia 的字面意思", "眾人的工作"),
             ("《來敬拜榮耀王》以哪一篇詩篇為本？", "詩篇 104"), ("《赞美真神》的原作者", "Ignaz Franz"),
             ("崇拜的內容表達、教導並規範信仰，拉丁文叫什麼？", "Lex orandi")]
    opts = ["敬拜", "眾人的工作", "詩篇 104", "Ignaz Franz", "Lex orandi"]
    return finish(p, s1, s2, s3, s4, s5, s6, pairs, opts)
