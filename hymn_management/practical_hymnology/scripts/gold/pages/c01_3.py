# -*- coding: utf-8 -*-
from pagekit import *

FILE = "C01-3-biblical-poetry.html"

L_BP = W("英維基 Biblical poetry", "Biblical_poetry")
L_PAR = W("英維基 Parallelism (rhetoric)", "Parallelism_(rhetoric)")
L_PSALMS = W("英維基 Book of Psalms", "Book_of_Psalms")
L_P72 = W("英維基 Psalm 72", "Psalm_72")
L_P23 = W("英維基 Psalm 23", "Psalm_23")
L_LMS = W("英維基 The Lord's My Shepherd", "The_Lord's_My_Shepherd")
L_WATTS = W("英維基 Isaac Watts", "Isaac_Watts")
B_PS19 = bib("詩 19:1", "Psalm 19:1")
B_AMOS = bib("摩 5:24", "Amos 5:24")
B_PROV = bib("箴 10:1", "Proverbs 10:1")
B_ISA2 = bib("賽 2:4", "Isaiah 2:4")
B_PS72 = bib("詩 72:1", "Psalm 72:1")


def build():
    p = dict(code="C01.3", door="THEO", zh="聖經詩歌文學", en="Biblical Poetry", type_label="THEO 信仰概念型",
             lens_badge="看法 01 經文 · 03 文字", route_badge="站內路線：聖經與神學（待編號）")
    p["lead"] = ("聖經裡有很多詩，詩篇更是以色列人的聖詩集。這一科只講五樣：希伯來詩歌、平行體、對比、離合詩（acrostic）、詩篇；"
                 "再用站內兩首詩，看看詩人怎樣把經文唱成聖詩。")
    hook = "我們唱「日月所照萬國萬方」的時候，維基說，Watts 這首詩是詩篇 72 篇的詩歌改寫；Watts 在 1719 年也出版過《以新約語言模仿大衛詩篇》。"
    p["opening"] = opening(
        hook,
        '<blockquote>Jesus shall reign where\'er the sun</blockquote>'
        '<p class="zh-t">Isaac Watts 詩的第一行（公有領域；英維基 Psalm 72 引錄）。站內詩頁題為「日月所照萬國萬方」。</p>',
        '<p style="margin:0 0 6px">%s</p>'
        '<p class="zh-t"><span class="pending">影片待補</span> 本科暫無已核實的影片；請按上方連結在 YouTube 搜尋，聽聽詩篇怎樣被唱成聖詩。</p>'
        % med("YouTube 搜尋", "https://www.youtube.com/results?search_query=Jesus+shall+reign+where%27er+the+sun+hymn"),
        '<blockquote>諸天述說神的榮耀；穹蒼傳揚他的手段。<br>—— 詩 19:1（和合本）</blockquote>' + B_PS19,
        '<span class="pending">名人引文待補</span>'
        '<blockquote>The distinguishing feature of the Hebrew poetry ... is the rhythmical balancing of parts, or parallelism of thought.</blockquote>'
        '<p class="zh-t"><b>這是維基在「聖經詩歌」條目所引的說法，不是名人金句。</b>意譯：希伯來詩歌的特色，是各部分有節奏地平衡，即思想的平行。</p>' + L_BP)

    neighbors = [
        dict(label="C01.1 聖經背景", sub="經文的歷史處境", href="C01-1-biblical-background.html"),
        dict(label="C01.2 聖經神學", sub="整本聖經的主線", href="C01-2-biblical-theology.html"),
        dict(label="C01.4 詩篇", sub="以色列的聖詩集", href="C01-4-psalms.html"),
        dict(label="C01.6 經文互文", sub="經文怎樣呼應", href="C01-6-intertextuality.html"),
        dict(label="B01.2 詩學與詩體", sub="詩的形式", href="B01-2-poetics-poetic-forms.html"),
        dict(label="B01.5 象徵與隱喻", sub="詩的圖像", href="B01-5-symbol-metaphor.html"),
    ]
    intro = ('<p><strong>聖經詩歌文學（Biblical Poetry）</strong>這一科問的是：聖經裡的詩，有什麼特色？維基說，古代希伯來人把一些經文稱為「詩」（psalms）或「歌」（chants），'
             '但舊約的詩有沒有規則的節奏或格律，至今沒有定論；許多特色在翻成英文時就失去了。本科只取五樣：<b>希伯來詩歌、平行體、對比、離合詩、詩篇</b>。'
             '詩篇本身見 C01.4，經文互相呼應見 C01.6，詩的圖像見 B01.5。</p>')
    three = [
        ("為什麼要學", "許多聖詩直接取自聖經的詩；懂得聖經詩的特色，才會讀得準、唱得有意義。"),
        ("學完你能做什麼", "能認出平行體與對比；知道離合詩是什麼；能說出一首聖詩與哪一篇詩篇有關。"),
        ("這科不做什麼", "不教希伯來文；不討論各卷的作者與年代；不判斷哪些經文「一定」是詩。"),
    ]
    who = [("小白", "先看開場詩篇 19:1，找出兩句話怎樣互相呼應。"),
           ("教者", "用 4.1 的兩首詩，讓學員比較詩篇與聖詩。"),
           ("學者", "想核對，請看第 5 段與英維基各條目。")]
    s1 = std_s1("d1", "C01.3", "聖經詩歌文學", "你在這裡 · 經文裡的詩", neighbors, DOORS["THEO"]["c"],
                "聖經詩歌文學在信仰門的聖經區：旁邊是背景、神學、詩篇、互文，也連到詩學與象徵。方塊都可以點。", intro, three, who)

    f2 = flow(steps4(("讀", "讀出聲來"), ("找", "找平行句"), ("分", "同義或對比"), ("想", "詩在說什麼")), "#c2410c")
    s2 = f2 + "\n" + callout("小提醒：", "維基說，連「平行」也不是判斷希伯來詩歌的絕對標準；本科只說這些是「常見的特色」，不是判斷的公式。", "warn")

    t = tree("聖經詩歌", [
        ("特色", ["平行體", "對比", "離合詩"]),
        ("書卷", ["詩篇", "箴言", "約伯記"]),
        ("入歌", ["詩篇改寫", "格律詩篇"]),
    ])
    r31 = [
        ["希伯來詩歌<div class=\"en-s\">Hebrew poetry</div>", "舊約稱為「詩」或「歌」的經文；節奏有無規則沒有定論", "—", "—", evc(1, [L_BP])],
        ["平行體<div class=\"en-s\">Parallelism</div>", "兩個相連的單位在意思上互相對應", "詩 19:1；摩 5:24", "—", evc(1, [L_BP, L_PAR, B_AMOS])],
        ["對比<div class=\"en-s\">Antithesis</div>", "第二個單位與第一個直接對比", "箴 10:1", "—", evc(1, [L_BP, B_PROV])],
        ["離合詩<div class=\"en-s\">Acrostic</div>", "用字母順序排在各段開頭", "詩 119", "—", evc(1, [L_BP])],
        ["詩篇<div class=\"en-s\">Psalms</div>", "希伯來宗教詩歌集；有 150 篇（猶太教與西方教會）", "詩 72:1", "日月所照萬國萬方；主是牧者", evc(1, [L_PSALMS, L_P72, L_P23, B_PS72])],
    ]
    r32 = [
        ["希伯來詩歌", "維基：古代希伯來人把一些經文稱為詩或歌；有無規則的節奏至今未決；翻成英文時失去許多特色", "—", "—", evc(1, [L_BP], "可核對")],
        ["平行體", "維基：兩個相連單位在意思上有顯著的對應；Robertson 說這是希伯來詩的特色", "詩 19:1；摩 5:24", "—", evc(1, [L_BP, L_PAR, B_AMOS], "可核對")],
        ["同義平行", "維基：第二個單位用變化的方式說同樣的事，例如摩 5:24、賽 2:4", "摩 5:24；賽 2:4", "—", evc(1, [L_BP, B_AMOS, B_ISA2], "可核對")],
        ["對比", "維基：第二個單位與第一個直接對比，從相反角度說同一點，例如箴 10:1", "箴 10:1", "—", evc(1, [L_BP, B_PROV], "可核對")],
        ["離合詩", "維基：字母順序出現在詩 9–10、25、34、37、111、112、119、145；箴 31:10–31；哀 1–4 的各段開頭", "詩 119", "—", evc(1, [L_BP], "可核對")],
    ]
    sub32 = sub("3.2 聖經詩歌五詞（THEO 信仰概念型）",
                "<p>下表取自英維基；<b>只取最基本的意思</b>，不是完整的詩歌學。</p>"
                + table(["詞", "意思（維基）", "經文例", "本站詩例", "證據 · 查證連結"], r32)
                + callout("界線：", "「詩 19:1 屬平行體」是本站的教學說明（第二層詮釋），維基沒有逐節標示；本表不判斷哪些經文「一定」是詩。", "warn"),
                block_tag="科型專屬 · THEO")
    s3 = t + "\n" + table31(r31) + "\n" + sub32

    c1 = hymn_card("日月所照萬國萬方", "Jesus Shall Reign Where'er the Sun", "hymn_most_0054", [
        ("詞", "Isaac Watts；維基稱是詩篇 72 篇的詩歌改寫"),
        ("相關作品", "維基（Watts 條）：Psalms of David Imitated in the Language of the New Testament（1719）"),
        ("詩篇 72", "維基：傳統上歸於所羅門；亦有解經者視之為指向比所羅門更大的那一位"),
        ("曲名", "DUKE STREET（本站詩庫）")],
        vf("詩篇 72 與 Watts 的改寫") + "：見 " + L_P72 + " 與 " + L_WATTS,
        extra_note="詩篇 72 是否指向基督，各傳統看法不同，本站只照維基引述 Matthew Henry 的說法，不作裁決。")
    c2 = hymn_card("主是牧者", "The Lord's My Shepherd", "hymn_most_0179", [
        ("詞", "維基：格律詩篇，常被歸於 Francis Rous；1650 年首見於蘇格蘭格律詩篇"),
        ("根據", "維基：以詩篇 23 篇為本"), ("曲", "維基：常配 Crimond 曲；一般歸於 Jessie Seymour Irvine"),
        ("格律", "維基：普通格律（8.6.8.6）")],
        vf("格律詩篇與詩 23") + "：見 " + L_LMS + " 與 " + L_P23,
        extra_note="維基說在宗教改革期間的蘇格蘭，唱詩篇是公共崇拜的中心。")
    r41 = [
        ["日月所照萬國萬方（0054）", "詩篇 72 的詩歌改寫；Watts 另有 1719 年的詩篇模仿集", "維基：Watts 的改寫", evc(1, [L_P72, L_WATTS])],
        ["主是牧者（0179）", "詩篇 23 的格律詩篇；普通格律（8.6.8.6）", "維基：蘇格蘭格律詩篇 1650", evc(1, [L_LMS, L_P23])],
    ]
    sub41 = sub("4.1 站內兩首：從詩篇到聖詩", table(["聖詩", "與詩篇的關係", "備註", "證據 · 查證連結"], r41))
    sub42 = sub("4.2 三個觀察重點", """<ol>
<li><strong>有些聖詩就是詩篇。</strong>維基說《主是牧者》是詩篇 23 的格律版，《日月所照萬國萬方》是詩篇 72 的改寫。<span class="ev l1">可核對</span></li>
<li><strong>平行體讀起來像「回聲」。</strong>詩 19:1 的兩句話互相對應；這是本站的教學說明。<span class="ev l2">詮釋</span></li>
<li><strong>翻譯會失去一些特色。</strong>維基說許多希伯來詩的特色在翻成英文時失去；中文也可能一樣。<span class="ev l1">可核對</span></li>
</ol>""")
    f4 = flow(steps4(("讀", "讀出聲來"), ("找", "找平行句"), ("分", "同義或對比"), ("想", "詩在說什麼")), "#c2410c")
    s4 = f4 + "\n" + c1 + "\n" + c2 + "\n" + sub41 + "\n" + sub42

    s5 = std_s5(
        "Biblical poetry、Parallelism (rhetoric)、Book of Psalms、Psalm 72、Psalm 23、The Lord's My Shepherd、Isaac Watts（英維基）；詩 19:1、摩 5:24、箴 10:1、賽 2:4、詩 72:1（和合本）。",
        "「詩 19:1 屬平行體」「平行體像回聲」等教學說明；詩例與詩歌概念的對應。",
        "各卷詩的年代與作者；希伯來文原文的格律；各譯本對平行體的處理；影片；教學的課時安排。",
        ['<a href="C01-4-psalms.html">C01.4 詩篇（站內）</a>', '<a href="C01-6-intertextuality.html">C01.6 經文互文（站內）</a>',
         '<a href="B01-5-symbol-metaphor.html">B01.5 象徵與隱喻（站內）</a>', '<a href="../prisms/prism_01_scripture.html">十五看法 · 01 經文（站內）</a>',
         '<a href="../prisms/prism_03_text.html">十五看法 · 03 文字（站內）</a>', '<a href="../yt_library.html">聖詩影音庫（站內）</a>'],
        [wiki_li("Biblical poetry", "Biblical_poetry", OK), wiki_li("Parallelism (rhetoric)", "Parallelism_(rhetoric)", OK),
         wiki_li("Book of Psalms", "Book_of_Psalms", OK), wiki_li("Psalm 72", "Psalm_72", OK), wiki_li("Psalm 23", "Psalm_23", OK),
         wiki_li("The Lord's My Shepherd", "The_Lord's_My_Shepherd", OK), wiki_li("Isaac Watts", "Isaac_Watts", OK)],
        ['<a href="https://www.youtube.com/results?search_query=Jesus+shall+reign+where%27er+the+sun+hymn" target="_blank" rel="noopener">YouTube 搜尋：Jesus shall reign</a> ' + OK + ' <span class="pending">影片待補</span>'],
        ["本科講義（PDF／投影片） %s" % ev(3, "待製作"), "找平行句練習卡（可列印） %s" % ev(3, "待製作")],
        ["希伯來詩歌 · Hebrew poetry", "平行體 · Parallelism", "同義平行 · Synonymous", "對比 · Antithesis", "離合詩 · Acrostic",
         "詩篇 · Psalms", "格律詩篇 · Metrical psalm", "箴言 · Proverbs", "詩節 · Strophe", "半行 · Hemistich"],
        ["尚未有已核實的影片；請自行搜尋判斷。",
         "詩篇 72 是否指向基督，各傳統看法不同，本站不作裁決。",
         '<span class="pending">待核</span> 各卷詩的年代與作者；各譯本的平行體處理。'])

    s6 = std_s6(steps4(("看", "練習 A：找平行"), ("玩", "配對小遊戲"), ("說", "練習 B：討論"), ("備", "練習 C：備課")),
                ("① 練習 A：找平行 · 5 分鐘 · 個人", "讀詩 19:1 與摩 5:24，各找出兩個互相對應的句子，寫下它們怎樣呼應。",
                 "我找到的平行句……"),
                ("② 配對小遊戲：這句話說的是什麼？", "答案取自 3.2 與維基 Biblical poetry、Parallelism、Book of Psalms（第一層「可核對」）。"),
                ("③ 練習 B：小組討論 · 10 分鐘 · 小組", "把詩篇唱成聖詩，有什麼好處？有什麼可能會失去的？", "我們的討論記錄……"),
                ("④ 練習 C：備課 · 20 分鐘 · 教者", "設計一個 15 分鐘活動：先讀詩 23，再唱《主是牧者》，讓學員比較兩者的相同與不同。結尾說明：兩者都是詩，但形式不同。"),
                '<a href="C01-4-psalms.html">打開 C01.4 詩篇 →</a>',
                [("維基說詩篇有幾篇（猶太與西方基督教傳統）？", "150 篇。"),
                 ("第二個單位與第一個直接對比，叫什麼？", "對比（antithesis）。"),
                 ("字母順序排在各段開頭的詩，叫什麼？", "離合詩（acrostic）。"),
                 ("維基說 Watts 的《日月所照萬國萬方》改寫自哪一篇詩篇？", "詩篇 72 篇。")],
                [("C01-4-psalms.html", "同門 · 下一科", "C01.4 詩篇", "以色列的聖詩集"),
                 ("B01-5-symbol-metaphor.html", "跨門 · 文字", "B01.5 象徵與隱喻", "詩的圖像"),
                 ("C01-6-intertextuality.html", "同門 · 延伸", "C01.6 經文互文", "經文怎樣呼應")] + STD_NEXT_TAIL)
    pairs = [("兩個相連單位在意思上互相對應", "平行體"), ("第二個單位與第一個直接對比", "對比"),
             ("字母順序排在各段開頭的詩", "離合詩"), ("維基說有幾篇的希伯來宗教詩歌集？", "150 篇"),
             ("維基說《日月所照萬國萬方》改寫自哪一篇詩篇？", "詩篇 72 篇")]
    opts = ["平行體", "對比", "離合詩", "150 篇", "詩篇 72 篇"]
    return finish(p, s1, s2, s3, s4, s5, s6, pairs, opts)
