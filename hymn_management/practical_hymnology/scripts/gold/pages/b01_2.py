# -*- coding: utf-8 -*-
from pagekit import *

FILE = "B01-2-poetics-poetic-forms.html"

L_POETRY = W("英維基 Poetry", "Poetry")
L_STANZA = W("英維基 Stanza", "Stanza")
L_QUAT = W("英維基 Quatrain", "Quatrain")
L_RHYME = W("英維基 Rhyme scheme", "Rhyme_scheme")
L_PRAISE = W("英維基 Praise, my soul, the King of heaven", "Praise,_my_soul,_the_King_of_heaven")
L_JOY = W("英維基 Joy to the World", "Joy_to_the_World")
L_PS98 = W("英維基 Psalm 98", "Psalm_98")
L_PS103 = W("英維基 Psalm 103", "Psalm_103")
B_PS98 = bib("詩 98:1", "Psalm 98:1")
B_PS103 = bib("詩 103:1-2", "Psalm 103:1-2")


def build():
    p = dict(code="B01.2", door="TEXT", zh="詩學與詩體", en="Poetics", type_label="TEXT 文字技術型",
             lens_badge="看法 03 文字 · 06 詞曲配合", route_badge="站內路線：文字技術（待編號）")
    p["lead"] = ("聖詩的詞是「寫成詩」的，不是隨便的句子。這一科只講最基本的五樣：詩節、四行詩、韻式、意譯詩篇、詩體；"
                 "讀懂它們，你就知道一首詩為什麼這樣一節一節地走。")
    hook = "我們唱「讚美」的時候，唱的是 Lyte 把詩篇 103 篇「自由意譯」成的詩：他沒有逐字翻，而是保留原詩的精神（維基）。"
    p["opening"] = opening(
        hook,
        '<blockquote>Praise, my soul, the King of heaven;<br>To His feet thy tribute bring;<br>Ransomed, healed, restored, forgiven,<br>Evermore His praises sing:<br>Alleluia! Alleluia!<br>Praise the everlasting King.</blockquote>'
        '<p class="zh-t">Henry F. Lyte 的詞（1834；公有領域）第一節。站內詩頁題為「讚美」。</p>',
        '<p style="margin:0 0 6px">%s <a href="https://www.youtube.com/results?search_query=Praise+my+soul+the+King+of+heaven" target="_blank" rel="noopener">到 YouTube 搜尋這首詩</a></p>'
        '<p class="zh-t"><span class="pending">影片待補</span>本站尚未挑選可核對的演唱版本；請搜尋後自行判斷。</p>' % med("YouTube", "https://www.youtube.com/results?search_query=Praise+my+soul+the+King+of+heaven"),
        '<blockquote>我的心哪，你要稱頌耶和華！凡在我裡面的，也要稱頌他的聖名！<br>—— 詩 103:1（和合本）</blockquote>' + B_PS103,
        '<span class="pending">名人引文待補</span>'
        '<blockquote>The stanza in poetry is analogous with the paragraph in prose: related thoughts are grouped into units.</blockquote>'
        '<p class="zh-t"><b>這是維基對「詩節」的描述，不是名人金句。</b>意譯：詩節之於詩，就像段落之於散文：相關的思想被放在一起。</p>' + L_STANZA)

    neighbors = [
        dict(label="B01.1 文學賞析", sub="先讀出味道", href="B01-1-literary-appreciation.html"),
        dict(label="B01.3 修辭", sub="詞怎麼打動人", href="B01-3-rhetoric.html"),
        dict(label="B01.4 押韻與格律", sub="韻與拍", href="B01-4-rhyme-meter.html"),
        dict(label="B01.5 象徵與隱喻", sub="詞中的畫面", href="B01-5-symbol-metaphor.html"),
        dict(label="B02.2 填詞與曲詞配合", sub="詞怎麼配曲", href="B02-2-text-tune-matching.html"),
        dict(label="C01.4 詩篇", sub="聖經的詩", href="C01-4-psalms.html"),
    ]
    intro = ('<p><strong>詩學與詩體（Poetics）</strong>這一科問的是：聖詩的詞是怎樣組成的？維基說詩（poetry）用語言的美感與節奏來傳達意義，詩人也常把這些技巧組成結構，結構可以嚴格或寬鬆。'
             '本科只取最基本的五樣，<b>押韻與格律</b>的細節見 B01.4，<b>填詞配曲</b>見 B02.2。</p>')
    three = [
        ("為什麼要學", "知道詩的結構，才能看出一首詩的重點在哪裡，也才能教別人讀。"),
        ("學完你能做什麼", "能指出一首詩有幾節、每節幾行；能用字母標出韻式；能說出「意譯」與「逐字翻」的分別。"),
        ("這科不做什麼", "不教寫詩（見 B02.1／B02.3）；不評價詩的好壞；不討論各國詩體的全部分類。"),
    ]
    who = [("小白", "先看開場《讚美》第一節，再看 3.2 的五個詞。"),
           ("教者", "帶人讀詩時，用 4.1 的兩首詩比較「意譯」。"),
           ("學者", "想查來源，請看第 5 段與英維基各條目。")]
    s1 = std_s1("d1", "B01.2", "詩學與詩體", "你在這裡 · 詩怎樣組成", neighbors, DOORS["TEXT"]["c"],
                "詩學是文字門的技術區：前面是賞析（B01.1），後面是修辭、押韻、象徵。方塊都可以點。", intro, three, who)

    f2 = flow(steps4(("讀一節", "找出詩節"), ("數行數", "四行？六行？"), ("標韻式", "用字母 A B"), ("比原詩", "看意譯")), "#7c3aed")
    s2 = f2 + "\n" + callout("小提醒：", "聖詩的「節」叫 stanza；在音樂裡同一個概念常叫 verse（節）。看詩本時留意兩種說法。", "warn")

    t = tree("詩學與詩體", [
        ("結構", ["詩節", "四行詩", "行數"]),
        ("聲音", ["韻式", "重複", "疊句"]),
        ("來源", ["詩篇", "意譯", "改寫"]),
    ])
    r31 = [
        ["詩<div class=\"en-s\">Poetry</div>", "用語言的美感與節奏傳意義", "詩 98:1", "—", evc(1, [L_POETRY, B_PS98])],
        ["詩節<div class=\"en-s\">Stanza</div>", "一組行，像散文的段落", "—", "讚美", evc(1, [L_STANZA, L_PRAISE])],
        ["四行詩<div class=\"en-s\">Quatrain</div>", "四行一節的詩節", "—", "讚美", evc(1, [L_QUAT, L_PRAISE])],
        ["韻式<div class=\"en-s\">Rhyme scheme</div>", "行尾押韻的模式，用字母標", "—", "讚美", evc(1, [L_RHYME, L_PRAISE])],
        ["意譯詩篇<div class=\"en-s\">Paraphrase</div>", "保留精神、不逐字翻", "詩 103:1-2", "讚美", evc(1, [L_PRAISE, B_PS103])],
        ["詩體<div class=\"en-s\">Poetic form</div>", "詩的結構類型", "—", "普世歡騰", evc(1, [L_POETRY, L_JOY])],
    ]
    r32 = [
        ["詩節<div class=\"en-s\">Stanza</div>", "維基：詩中的一組行，通常以空行或縮排分開；音樂裡常叫 verse", "—", "讚美", evc(1, [L_STANZA], "可核對")],
        ["四行詩<div class=\"en-s\">Quatrain</div>", "維基：由四行組成的詩節或整首詩", "—", "—", evc(1, [L_QUAT], "可核對")],
        ["韻式<div class=\"en-s\">Rhyme scheme</div>", "維基：行尾押韻的模式，用字母表示，同字母的行互相押韻", "—", "讚美", evc(1, [L_RHYME], "可核對")],
        ["常見四行韻式<div class=\"en-s\">Quatrain schemes</div>", "維基：最傳統常見的是 ABAA、AAAA、ABAB、ABBA", "—", "—", evc(1, [L_QUAT], "可核對")],
        ["意譯<div class=\"en-s\">Free paraphrase</div>", "維基：Lyte 的《讚美》是詩篇 103 篇的自由意譯", "詩 103:1-2", "讚美", evc(1, [L_PRAISE, L_PS103], "可核對")],
        ["基督教解讀<div class=\"en-s\">Christian interpretation</div>", "維基：《普世歡騰》是詩篇 98 篇的基督教解讀", "詩 98:1", "普世歡騰", evc(1, [L_JOY, L_PS98], "可核對")],
    ]
    sub32 = sub("3.2 詩學五詞（TEXT 文字技術型）",
                "<p>下表取自英維基對各條目的描述；<b>不是完整的詩學，只列讀聖詩最常用的詞</b>。</p>"
                + table(["詞", "意思（維基）", "經文例", "本站詩例", "證據 · 查證連結"], r32)
                + callout("界線：", "不同語言的詩體不同；本表只談英文詩傳統中最常見的說法，中文詩詞的格律另見 B01.4。", "warn"),
                block_tag="科型專屬 · TEXT")
    s3 = t + "\n" + table31(r31) + "\n" + sub32

    c1 = hymn_card("讚美", "Praise, my soul, the King of heaven", "hymn_most_0107", [
        ("詞", "Henry Francis Lyte；1834 年 The Spirit of the Psalms（維基）"), ("根據", "詩篇 103 篇的自由意譯（維基）"),
        ("曲", "現今詩本多用 John Goss 1868 年的曲（維基）"), ("特色", "保留詩篇的精神；結尾有疊句 Alleluia")],
        vf("Lyte 1834、詩篇 103 自由意譯、Goss 1868") + "：見 " + L_PRAISE,
        extra_note="看韻式：第一節四行的行尾是 heaven／bring／forgiven／sing，讀者可自行標出 A B A B（這是從上面詩句直接看到的，不是維基的說法）。")
    c2 = hymn_card("普世歡騰，救主降臨！", "Joy to the World", "hymn_most_0029", [
        ("詞", "Isaac Watts；1719 年；詩篇 98 篇的基督教解讀（維基）"), ("曲", "ANTIOCH；Lowell Mason 1848 年編曲，傳為韓德爾（維基）"),
        ("節數", "四節，第三節有時略去（維基）"), ("特色", "Watts 的書名是「以新約語言模仿的大衛詩篇」")],
        vf("Watts 1719、四節、詩篇 98 基督教解讀") + "：見 " + L_JOY,
        extra_note="與《讚美》比較：兩首都是詩篇的改寫；維基說前者是「自由意譯」，後者是「基督教的解讀」。")
    r41 = [
        ["讚美（0107）", "詩篇 103 篇的自由意譯", "英維基 Praise, my soul", evc(1, [L_PRAISE])],
        ["普世歡騰（0029）", "詩篇 98 篇的基督教解讀；四節", "英維基 Joy to the World", evc(1, [L_JOY])],
        ["比較重點", "同是詩篇改寫，改寫的方式不同", "站內比較", ev(2, "詮釋")],
    ]
    sub41 = sub("4.1 站內兩首：詩體怎樣看", table(["聖詩", "詩學上的看點", "備註", "證據 · 查證連結"], r41))
    sub42 = sub("4.2 三個觀察重點", """<ol>
<li><strong>詩節就是段落。</strong>維基說詩節之於詩，如同段落之於散文。<span class="ev l1">可核對</span></li>
<li><strong>意譯保留精神。</strong>維基說 Lyte 沒有逐字翻詩篇 103，而是保留精神。<span class="ev l1">可核對</span></li>
<li><strong>同一首詩篇，可以有不同的改寫。</strong>《讚美》與《普世歡騰》各有各的方式；這是教學比較。<span class="ev l2">詮釋</span></li>
</ol>""")
    f4 = flow(steps4(("讀", "讀一節"), ("數", "數行數"), ("標", "標韻式"), ("比", "對照詩篇")), "#7c3aed")
    s4 = f4 + "\n" + c1 + "\n" + c2 + "\n" + sub41 + "\n" + sub42

    s5 = std_s5(
        "詩、詩節、四行詩、韻式（英維基）；Praise, my soul, the King of heaven；Joy to the World；詩篇 98、103（英維基）；詩 98:1、103:1-2（和合本）。",
        "「意譯與基督教解讀的比較」「看韻式的步驟」等教學比較；站內詩例與詩學概念的對應。",
        "中文詩詞的格律；各國詩體；詩的好壞評價；中譯聖詩的詩體。",
        ['<a href="B01-1-literary-appreciation.html">B01.1 文學賞析（站內）</a>', '<a href="B01-4-rhyme-meter.html">B01.4 押韻與格律（站內）</a>',
         '<a href="B02-2-text-tune-matching.html">B02.2 填詞與曲詞配合（站內）</a>', '<a href="../prisms/prism_03_text.html">十五看法 · 03 文字（站內）</a>',
         '<a href="../prisms/prism_06_text_tune.html">十五看法 · 06 詞曲配合（站內）</a>', '<a href="../yt_library.html">聖詩影音庫（站內）</a>'],
        [wiki_li("Poetry", "Poetry", OK), wiki_li("Stanza", "Stanza", OK), wiki_li("Quatrain", "Quatrain", OK), wiki_li("Rhyme scheme", "Rhyme_scheme", OK),
         wiki_li("Praise, my soul, the King of heaven", "Praise,_my_soul,_the_King_of_heaven", OK), wiki_li("Joy to the World", "Joy_to_the_World", OK),
         wiki_li("Psalm 98", "Psalm_98", OK), wiki_li("Psalm 103", "Psalm_103", OK),
         ext_li("BibleGateway 和合本：詩篇 103 篇", bg_url("Psalm 103"))],
        ['<span class="pending">影片待補</span> 《讚美》演唱版本待挑選'],
        ["本科講義（PDF／投影片） %s" % ev(3, "待製作"), "韻式標註練習紙（可列印） %s" % ev(3, "待製作")],
        ["詩學 · Poetics", "詩節 · Stanza", "四行詩 · Quatrain", "韻式 · Rhyme scheme", "意譯 · Paraphrase", "詩體 · Poetic form",
         "疊句 · Refrain", "行 · Line", "音節 · Syllable", "節 · Verse"],
        ["本頁以英文詩傳統為主；中文詩詞的格律不同。",
         "「韻式標註」是直接從詩句看到的，不是維基對該詩的說法。",
         '<span class="pending">待核</span> 中譯聖詩的詩體；《讚美》各版本的詞句差異。'])

    s6 = std_s6(steps4(("看", "練習 A：標韻式"), ("玩", "配對小遊戲"), ("說", "練習 B：討論"), ("備", "練習 C：備課")),
                ("① 練習 A：標韻式 · 5 分鐘 · 個人", "讀《讚美》第一節，寫下每一行最後的字，把互相押韻的行標上同一個字母。再選教會的一首詩，做同樣的事。",
                 "我標出的韻式是……"),
                ("② 配對小遊戲：這句話說的是什麼？", "答案取自 3.2 與維基 Stanza、Quatrain、Rhyme scheme（第一層「可核對」）。"),
                ("③ 練習 B：小組討論 · 10 分鐘 · 小組", "你們讀過的詩篇，有沒有被改寫成詩歌的？是逐字，還是意譯？你比較喜歡哪一種？", "我們的討論記錄……"),
                ("④ 練習 C：備課 · 20 分鐘 · 教者", "設計一堂 15 分鐘的小課：讓學員讀詩篇 103:1-2，再讀《讚美》第一節，找出哪些意思保留、哪些被改寫。"),
                '<a href="B01-3-rhetoric.html">打開 B01.3 修辭 →</a>',
                [("維基怎樣說詩節？", "詩中的一組行，像散文的段落。"),
                 ("四行詩常見的韻式有哪些？", "ABAA、AAAA、ABAB、ABBA。"),
                 ("《讚美》是詩篇哪一篇的自由意譯？", "詩篇 103 篇。"),
                 ("《普世歡騰》是詩篇哪一篇的基督教解讀？", "詩篇 98 篇。")],
                [("B01-3-rhetoric.html", "同門 · 下一科", "B01.3 修辭", "詞怎麼打動人"),
                 ("B01-1-literary-appreciation.html", "同門 · 回看", "B01.1 文學賞析", "先讀出味道"),
                 ("C01-4-psalms.html", "跨門 · 信仰", "C01.4 詩篇", "聖經的詩")] + STD_NEXT_TAIL)
    pairs = [("詩中的一組行，如同散文的段落", "詩節"), ("由四行組成的詩節或整首詩", "四行詩"),
             ("行尾押韻的模式，用 A、B 等字母表示", "韻式"), ("保留原詩精神、不逐字翻的改寫", "意譯"),
             ("Watts 把詩篇 98 篇作的基督教解讀，站內詩題是什麼？", "普世歡騰")]
    opts = ["詩節", "四行詩", "韻式", "意譯", "普世歡騰"]
    return finish(p, s1, s2, s3, s4, s5, s6, pairs, opts)
