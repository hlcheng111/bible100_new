# -*- coding: utf-8 -*-
from pagekit import *

FILE = "B03-2-indigenization.html"

L_INC = W("英維基 Inculturation", "Inculturation")
L_CTX = W("英維基 Contextual theology", "Contextual_theology")
L_LBBT = W("英維基 Let us break bread together", "Let_Us_Break_Bread_Together")
L_SPIR = W("英維基 Spirituals", "Spirituals")
B_ACTS17 = bib("徒 17:23", "Acts 17:23")
B_1COR9 = bib("林前 9:22", "1 Corinthians 9:22")
B_REV7 = bib("啟 7:9", "Revelation 7:9")


def build():
    p = dict(code="B03.2", door="TEXT", zh="本色化", en="Indigenization", type_label="TEXT 文字技術型",
             lens_badge="看法 11 翻譯 · 10 宣教", route_badge="站內路線：文字技術（待編號）")
    p["lead"] = ("同一個福音，在不同文化裡，用不同的聲音唱出來。這一科只講五樣：本色化、處境化、文化適應（inculturation）、"
                 "翻譯與本土詩歌；再用站內兩首詩，看看詩歌怎樣在不同的文化裡長出來。")
    hook = "我們唱「我們跪在主面前同擘餅」的時候，這首靈歌，是由沒有受過西方音樂訓練的非洲奴隸所作的：維基說，它屬於黑人靈歌的傳統。"
    p["opening"] = opening(
        hook,
        '<blockquote>Let us break bread together on our knees.</blockquote>'
        '<p class="zh-t">傳統靈歌（公有領域）第一行。站內詩頁題為「我們跪在主面前同擘餅」。</p>',
        '<p style="margin:0 0 6px">%s</p>'
        '<p class="zh-t"><span class="pending">影片待補</span> 本科暫無已核實的影片；請按上方連結在 YouTube 搜尋，聽聽這首靈歌的旋律與節奏。</p>'
        % med("YouTube 搜尋", "https://www.youtube.com/results?search_query=Let+us+break+bread+together+spiritual"),
        '<blockquote>我遊行的時候，觀看你們所敬拜的，遇見一座壇，上面寫著「未識之神」。<br>—— 徒 17:23（和合本）</blockquote>' + B_ACTS17,
        '<span class="pending">名人引文待補</span>'
        '<blockquote>Inculturation is the adaptation of Christian teachings and practices to cultures.</blockquote>'
        '<p class="zh-t"><b>這是維基對「文化適應」（inculturation）的描述，不是名人金句。</b>意譯：文化適應是把基督教的教導與實踐，適應不同文化。</p>' + L_INC)

    neighbors = [
        dict(label="B03.1 詩歌翻譯", sub="詩怎樣過語言", href="B03-1-hymn-translation.html"),
        dict(label="B03.3 跨文化傳播", sub="跨文化怎樣說", href="B03-3-cross-cultural-communication.html"),
        dict(label="D03.6 本土詩歌與翻譯", sub="宣教裡的詩歌", href="D03-6-indigenous-hymnody-translation.html"),
        dict(label="E02.1 華人詩歌", sub="華人的聖詩", href="E02-1-chinese-church-chinese-hymnody.html"),
        dict(label="E02.7 文化神學", sub="文化與信仰", href="E02-7-theology-of-culture.html"),
        dict(label="E01.4 宣教史", sub="福音怎樣傳開", href="E01-4-mission-history.html"),
    ]
    intro = ('<p><strong>本色化（Indigenization）</strong>這一科問的是：詩歌怎樣在不同的文化裡「長出來」，而不只是翻譯過去？'
             '維基說，文化適應是把基督教的教導與實踐適應不同文化，多為天主教與東正教所用；新教常用「處境神學」一詞。'
             '本科只取五樣：<b>本色化、處境化、文化適應、翻譯、本土詩歌</b>。翻譯見 B03.1，跨文化傳播見 B03.3，華人詩歌見 E02.1。</p>')
    three = [
        ("為什麼要學", "福音要在不同的文化裡被聽懂；詩歌最能把信仰帶進不同的語言與音樂。"),
        ("學完你能做什麼", "能分辨「翻譯」與「本色化」；能說出一首詩歌為什麼有文化的味道；知道這個題目有爭議。"),
        ("這科不做什麼", "不判斷哪個文化的詩歌較高級；不裁決歷史上的禮儀之爭；不處理其他宗教的本色化。"),
    ]
    who = [("小白", "先看開場的靈歌，聽聽它的旋律。"),
           ("教者", "用 4.1 的兩首詩，讓學員說說哪一首「有文化味道」。"),
           ("學者", "想核對，請看第 5 段與英維基各條目。")]
    s1 = std_s1("d1", "B03.2", "本色化", "你在這裡 · 文化裡長出來", neighbors, DOORS["TEXT"]["c"],
                "本色化在文字門的技術區：旁邊是翻譯與跨文化傳播，也連到宣教、華人詩歌與文化神學。方塊都可以點。", intro, three, who)

    f2 = flow(steps4(("聽", "先聽一首"), ("問", "誰的文化"), ("分", "翻譯或長出來"), ("想", "怎樣尊重")), "#c2410c")
    s2 = f2 + "\n" + callout("小提醒：", "「本色化」的歷史有很多爭議（例如維基提到的中國禮儀之爭）。本科只說概念，不評論誰對誰錯。", "warn")

    t = tree("本色化", [
        ("概念", ["本色化", "處境化", "文化適應"]),
        ("做法", ["翻譯", "本土詩歌"]),
        ("經文", ["保羅在雅典", "各族各民"]),
    ])
    r31 = [
        ["本色化<div class=\"en-s\">Indigenization</div>", "把信仰融入本地文化；常與處境化並提", "林前 9:22", "—", evc(1, [L_CTX, B_1COR9])],
        ["處境化<div class=\"en-s\">Contextualization</div>", "回應特定處境的神學；範圍比本色化更廣", "—", "—", evc(1, [L_CTX])],
        ["文化適應<div class=\"en-s\">Inculturation</div>", "把教導與實踐適應不同文化", "徒 17:23", "—", evc(1, [L_INC, B_ACTS17])],
        ["翻譯<div class=\"en-s\">Translation</div>", "把詩歌帶進另一種語言", "—", "耶穌，耶穌，用疼充滿阮", evc(3, [], "待查證")],
        ["本土詩歌<div class=\"en-s\">Indigenous hymnody</div>", "在本地文化裡長出來的詩歌", "啟 7:9", "我們跪在主面前同擘餅", evc(1, [L_LBBT, L_SPIR, B_REV7])],
    ]
    r32 = [
        ["本色化", "維基（處境神學條）引 Yesurathnam：處境化包含本色化與文化適應的一切，但還加上當代的現實", "林前 9:22", "—", evc(1, [L_CTX, B_1COR9], "可核對")],
        ["處境化", "維基：回應特定處境的神學；Bevans 認為它比本色化更廣、更批判", "—", "—", evc(1, [L_CTX], "可核對")],
        ["文化適應", "維基：把基督教的教導與實踐適應不同文化；徒 17 的保羅演講「可視為第一次嘗試」", "徒 17:23", "—", evc(1, [L_INC, B_ACTS17], "可核對")],
        ["歷史例子", "維基：Matteo Ricci 在中國調適天主教信仰；後來有中國禮儀之爭（1692、1742）", "—", "—", evc(1, [L_INC], "可核對")],
        ["靈歌", "維基：黑人靈歌多由未受西方音樂訓練的非洲奴隸所作", "啟 7:9", "我們跪在主面前同擘餅", evc(1, [L_LBBT, L_SPIR, B_REV7], "可核對")],
    ]
    sub32 = sub("3.2 本色化五詞（TEXT 文字技術型）",
                "<p>下表取自英維基；<b>只取最基本的意思</b>，不是完整的宣教學。</p>"
                + table(["詞", "意思（維基）", "經文例", "本站詩例", "證據 · 查證連結"], r32)
                + callout("界線：", "本表不判斷歷史上哪一方正確；「歷史例子」只是維基的記錄，不是本站的立場。", "warn"),
                block_tag="科型專屬 · TEXT")
    s3 = t + "\n" + table31(r31) + "\n" + sub32

    c1 = hymn_card("我們跪在主面前同擘餅", "Let Us Break Bread Together", "hymn_most_0137", [
        ("類型", "維基：傳統基督教詩歌；屬黑人靈歌傳統"),
        ("曲", "維基：旋律簡樸、大調；1926 年收入 The Second Book of Negro Spirituals 而廣為人知"),
        ("根源", "維基引 Canterbury Dictionary of Hymnology：形成於西非 Gullah/Geechee 奴隸文化"),
        ("用途", "維基：常用於聖餐禮拜")],
        vf("靈歌傳統與根源") + "：見 " + L_LBBT + " 與 " + L_SPIR,
        extra_note="維基另有「與地下鐵路有關」的說法，本站未核對，不採用。")
    c2 = hymn_card("耶穌，耶穌，用疼充滿阮", "Jesu, Jesu, Fill Us with Your Love", "hymn_most_0069", [
        ("詞", "Tom Colvin（本站詩庫）"), ("曲名", "CHEREPONI（本站詩庫）"),
        ("站內詩題", "閩南語詩題「耶穌，耶穌，用疼充滿阮」"), ("狀態", "本科暫無可核對的英維基條目")],
        '<span class="ev l3">待查證</span> 曲調與詩的來源，請見站內詩頁。',
        extra_note="本卡只列站內詩庫的資料，沒有外部核對；請勿當成已核實的歷史說明。")
    r41 = [
        ["我們跪在主面前同擘餅（0137）", "靈歌；旋律簡單；由未受西方音樂訓練的奴隸所作", "維基有條目", evc(1, [L_LBBT, L_SPIR])],
        ["耶穌，耶穌，用疼充滿阮（0069）", "站內有閩南語詩題；曲名 CHEREPONI", "本科暫無外部核對", evc(3, [], "待查證")],
    ]
    sub41 = sub("4.1 站內兩首：靈歌與閩南語詩題", table(["聖詩", "文化上的看點", "備註", "證據 · 查證連結"], r41))
    sub42 = sub("4.2 三個觀察重點", """<ol>
<li><strong>靈歌是在地長出來的。</strong>維基說它多由未受西方音樂訓練的奴隸所作。<span class="ev l1">可核對</span></li>
<li><strong>「翻譯」與「長出來」不同。</strong>翻譯是把一首詩帶過去；本色化是讓詩在當地生根。這是教學的分辨，不是維基的定義。<span class="ev l2">詮釋</span></li>
<li><strong>每種文化都有自己的聲音。</strong>啟 7:9 說有各國各族各民；這樣用是詮釋，不是經文本意的定論。<span class="ev l2">詮釋</span></li>
</ol>""")
    f4 = flow(steps4(("聽", "先聽一首"), ("問", "誰的文化"), ("分", "翻譯或長出來"), ("想", "怎樣尊重")), "#c2410c")
    s4 = f4 + "\n" + c1 + "\n" + c2 + "\n" + sub41 + "\n" + sub42

    s5 = std_s5(
        "Inculturation、Contextual theology、Let Us Break Bread Together、Spirituals（英維基）；徒 17:23、林前 9:22、啟 7:9（和合本）。",
        "「翻譯與長出來不同」「每種文化都有自己的聲音」等教學提醒；啟 7:9 的應用；詩例與概念的對應。",
        "各地本色化的具體例子；《耶穌，耶穌，用疼充滿阮》的來源；華人教會的本色化爭論；影片；教學的課時安排。",
        ['<a href="B03-1-hymn-translation.html">B03.1 詩歌翻譯（站內）</a>', '<a href="D03-6-indigenous-hymnody-translation.html">D03.6 本土詩歌與翻譯（站內）</a>',
         '<a href="E02-1-chinese-church-chinese-hymnody.html">E02.1 華人詩歌（站內）</a>', '<a href="../prisms/prism_11_translation.html">十五看法 · 11 翻譯（站內）</a>',
         '<a href="../prisms/prism_10_mission.html">十五看法 · 10 宣教（站內）</a>', '<a href="../yt_library.html">聖詩影音庫（站內）</a>'],
        [wiki_li("Inculturation", "Inculturation", OK), wiki_li("Contextual theology", "Contextual_theology", OK),
         wiki_li("Let Us Break Bread Together", "Let_Us_Break_Bread_Together", OK), wiki_li("Spirituals", "Spirituals", OK)],
        ['<a href="https://www.youtube.com/results?search_query=Let+us+break+bread+together+spiritual" target="_blank" rel="noopener">YouTube 搜尋：Let us break bread together</a> %s <span class="pending">影片待補</span>' % OK],
        ["本科講義（PDF／投影片） %s" % ev(3, "待製作"), "本色化討論卡（可列印） %s" % ev(3, "待製作")],
        ["本色化 · Indigenization", "處境化 · Contextualization", "文化適應 · Inculturation", "翻譯 · Translation", "靈歌 · Spiritual",
         "本土詩歌 · Indigenous hymnody", "處境神學 · Contextual theology", "禮儀之爭 · Rites controversy", "文化 · Culture", "宣教 · Mission"],
        ["尚未有已核實的影片；請自行搜尋判斷。",
         "歷史爭議（如中國禮儀之爭）只照維基記錄，本站不作裁決。",
         '<span class="pending">待核</span> 《耶穌，耶穌，用疼充滿阮》的來源；各地本色化的例子。'])

    s6 = std_s6(steps4(("看", "練習 A：聽一首"), ("玩", "配對小遊戲"), ("說", "練習 B：討論"), ("備", "練習 C：備課")),
                ("① 練習 A：聽一首 · 5 分鐘 · 個人", "聽開場的靈歌，寫下三樣你覺得「有文化味道」的地方（旋律、節奏、詞、唱法）。",
                 "我聽到的文化特色……"),
                ("② 配對小遊戲：這句話說的是什麼？", "答案取自 3.2 與維基 Inculturation、Contextual theology、Spirituals（第一層「可核對」）。"),
                ("③ 練習 B：小組討論 · 10 分鐘 · 小組", "一首詩翻成另一種語言之後，還需要什麼，才算在當地「長出來」？", "我們的討論記錄……"),
                ("④ 練習 C：備課 · 20 分鐘 · 教者", "設計一個 15 分鐘活動：用一首靈歌帶學員比較「翻譯」與「長出來」。結尾說明：不評論哪種文化較好。"),
                '<a href="B03-3-cross-cultural-communication.html">打開 B03.3 跨文化傳播 →</a>',
                [("維基說文化適應是什麼？", "把基督教的教導與實踐適應不同文化。"),
                 ("新教常用什麼詞代替 inculturation？", "處境神學（contextual theology）。"),
                 ("維基說靈歌多由誰所作？", "未受西方音樂訓練的非洲奴隸。"),
                 ("回應特定處境的神學叫什麼？", "處境神學。")],
                [("B03-3-cross-cultural-communication.html", "同門 · 下一科", "B03.3 跨文化傳播", "跨文化怎樣說"),
                 ("E02-1-chinese-church-chinese-hymnody.html", "跨門 · 人生", "E02.1 華人詩歌", "華人的聖詩"),
                 ("D03-6-indigenous-hymnody-translation.html", "跨門 · 教會", "D03.6 本土詩歌與翻譯", "宣教裡的詩歌")] + STD_NEXT_TAIL)
    pairs = [("把基督教的教導與實踐適應不同文化", "文化適應"), ("回應特定處境的神學", "處境神學"),
             ("多由未受西方音樂訓練的非洲奴隸所作的詩歌", "靈歌"), ("維基說 Matteo Ricci 在中國調適的是哪一種信仰？", "天主教"),
             ("把一首詩帶進另一種語言", "翻譯")]
    opts = ["文化適應", "處境神學", "靈歌", "翻譯", "天主教"]
    return finish(p, s1, s2, s3, s4, s5, s6, pairs, opts)
