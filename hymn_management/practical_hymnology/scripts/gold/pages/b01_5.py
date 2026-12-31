# -*- coding: utf-8 -*-
from pagekit import *

FILE = "B01-5-symbol-metaphor.html"

L_SYMBOL = W("英維基 Symbol", "Symbol")
L_META = W("英維基 Metaphor", "Metaphor")
L_SIMILE = W("英維基 Simile", "Simile")
L_IMAGERY = W("英維基 Imagery", "Imagery")
L_ALLEGORY = W("英維基 Allegory", "Allegory")
L_PS23 = W("英維基 Psalm 23", "Psalm_23")
L_LMS = W("英維基 The Lord's My Shepherd", "The_Lord's_My_Shepherd")
L_ROCK = W("英維基 Rock of Ages (Christian hymn)", "Rock_of_Ages_(Christian_hymn)")
B_PS23 = bib("詩 23:1", "Psalm 23:1")
B_PS18 = bib("詩 18:2", "Psalm 18:2")
B_JN15 = bib("約 15:5", "John 15:5")


def build():
    p = dict(code="B01.5", door="TEXT", zh="象徵與隱喻", en="Symbol & Metaphor", type_label="TEXT 文字技術型",
             lens_badge="看法 03 文字 · 01 經文", route_badge="站內路線：文字技術（待編號）")
    p["lead"] = ("詩歌常說「主是牧者」「主是磐石」，其實神不是羊的主人，也不是石頭。這一科只講五樣：象徵、隱喻、明喻、意象、寓言；"
                 "再用站內兩首詩，看看這些「圖像」是怎樣把意思帶進心裡的。")
    hook = "我們唱「主是牧者」的時候，其實是把詩篇 23 篇的畫面唱出來：維基說，以神為牧者的比喻，在古代以色列與美索不達米亞都很常見。"
    p["opening"] = opening(
        hook,
        '<blockquote>The LORD is my shepherd; I shall not want.<br>He maketh me to lie down in green pastures: he leadeth me beside the still waters.</blockquote>'
        '<p class="zh-t">英王欽定本（KJV）詩篇 23:1–2（公有領域；英維基 Psalm 23 引錄）。站內詩頁題為「主是牧者」。</p>',
        '<p style="margin:0 0 6px">%s</p>'
        '<p class="zh-t"><span class="pending">影片待補</span> 本科暫無已核實的影片；請按上方連結在 YouTube 搜尋，聽的時候留意「牧者」這個圖像在哪些句子出現。</p>'
        % med("YouTube 搜尋", "https://www.youtube.com/results?search_query=The+Lord%27s+My+Shepherd+Crimond"),
        '<blockquote>耶和華是我的牧者，我必不致缺乏。<br>—— 詩 23:1（和合本）</blockquote>' + B_PS23,
        '<span class="pending">名人引文待補</span>'
        '<blockquote>A metaphor is a figure of speech that, for literary effect, refers to one thing by mentioning another.</blockquote>'
        '<p class="zh-t"><b>這是維基對「隱喻」的描述，不是名人金句。</b>意譯：隱喻是一種修辭，為了文學效果，藉著提到一件事物來指另一件事物。</p>' + L_META)

    neighbors = [
        dict(label="B01.1 文學賞析", sub="怎樣讀一首詩", href="B01-1-literary-appreciation.html"),
        dict(label="B01.2 詩學與詩體", sub="詩的形式", href="B01-2-poetics-poetic-forms.html"),
        dict(label="B01.3 修辭", sub="說話的技巧", href="B01-3-rhetoric.html"),
        dict(label="B01.6 敘事與抒情", sub="講故事與抒發情感", href="B01-6-narrative-lyric.html"),
        dict(label="C01.3 聖經詩歌文學", sub="經文裡的詩", href="C01-3-biblical-poetry.html"),
        dict(label="B02.3 詩歌創作", sub="自己寫詩", href="B02-3-hymn-writing.html"),
    ]
    intro = ('<p><strong>象徵與隱喻（Symbol &amp; Metaphor）</strong>這一科問的是：詩歌怎樣用「圖像」說話？維基說象徵讓人能超越已知或所見的事物，'
             '把不同的概念與經驗連起來；隱喻則是以一事物指另一事物。本科只取五樣：<b>象徵、隱喻、明喻、意象、寓言</b>。'
             '更廣的修辭見 B01.3，經文裡的詩見 C01.3，自己寫詩見 B02.3。</p>')
    three = [
        ("為什麼要學", "詩歌少用抽象說明，多用圖像；看懂圖像，才不會只唱字面，也不會胡亂解釋。"),
        ("學完你能做什麼", "能分辨一句是隱喻還是明喻；能指出一首詩裡的主要意象；知道哪些解釋是詮釋、不是定論。"),
        ("這科不做什麼", "不教完整修辭學（見 B01.3）；不判定每個象徵「唯一正確」的意思；不處理其他宗教的象徵。"),
    ]
    who = [("小白", "先看開場「主是牧者」，找出歌詞裡的圖像。"),
           ("教者", "用 4.1 的兩首詩，讓學員說說圖像帶來什麼感覺。"),
           ("學者", "想核對，請看第 5 段與英維基各條目。")]
    s1 = std_s1("d1", "B01.5", "象徵與隱喻", "你在這裡 · 圖像說話", neighbors, DOORS["TEXT"]["c"],
                "象徵與隱喻在文字門的技術區：旁邊是賞析、詩體、修辭、敘事抒情，也連到聖經詩歌與寫作。方塊都可以點。", intro, three, who)

    f2 = flow(steps4(("看", "找出圖像"), ("問", "像什麼"), ("分", "隱喻或明喻"), ("想", "帶來什麼")), "#c2410c")
    s2 = f2 + "\n" + callout("小提醒：", "同一個圖像在不同經文裡可以有不同意思。本科只說「圖像怎樣運作」，不說每個圖像的標準答案。", "warn")

    t = tree("象徵與隱喻", [
        ("直接說", ["隱喻", "象徵"]),
        ("明說像", ["明喻", "意象"]),
        ("整篇說", ["寓言"]),
    ])
    r31 = [
        ["象徵<div class=\"en-s\">Symbol</div>", "用具體事物代表較抽象的想法", "—", "—", evc(1, [L_SYMBOL])],
        ["隱喻<div class=\"en-s\">Metaphor</div>", "藉提到一件事來指另一件事；比較是隱含的", "詩 23:1；詩 18:2", "主是牧者；萬古靈磐", evc(1, [L_META, B_PS23, B_PS18, L_LMS, L_ROCK])],
        ["明喻<div class=\"en-s\">Simile</div>", "明說「像」的比較", "—", "—", evc(1, [L_SIMILE])],
        ["意象<div class=\"en-s\">Imagery</div>", "用感官語言喚起心中圖像", "詩 23:1", "主是牧者", evc(1, [L_IMAGERY, L_LMS])],
        ["寓言<div class=\"en-s\">Allegory</div>", "整個故事或作品是道德或屬靈想法的象徵", "—", "—", evc(1, [L_ALLEGORY])],
    ]
    r32 = [
        ["象徵", "維基：用符號、標記或字詞代表意念、事物或關係；藝術中是用具體元素代表較抽象的想法", "—", "—", evc(1, [L_SYMBOL], "可核對")],
        ["隱喻", "維基：為文學效果，藉提到一件事物來指另一件；比較是隱含的", "詩 23:1；詩 18:2；約 15:5", "主是牧者；萬古靈磐", evc(1, [L_META, B_PS23, B_PS18, B_JN15], "可核對")],
        ["明喻", "維基：用明確字詞（如「像」）直接比較兩個不相干的事物", "—", "—", evc(1, [L_SIMILE], "可核對")],
        ["意象", "維基：用感官語言喚起心中的圖像或生動的感官印象", "詩 23:1", "主是牧者", evc(1, [L_IMAGERY, L_LMS], "可核對")],
        ["寓言", "維基：整個敘事或藝術作品，用來象徵道德或政治的想法；常把抽象概念擬人化", "—", "—", evc(1, [L_ALLEGORY], "可核對")],
    ]
    sub32 = sub("3.2 象徵與隱喻五詞（TEXT 文字技術型）",
                "<p>下表取自英維基；<b>只取最基本的意思</b>，不是完整的文學理論。</p>"
                + table(["詞", "意思（維基）", "經文例", "本站詩例", "證據 · 查證連結"], r32)
                + callout("界線：", "本表不解釋每個圖像的神學意思；經文例只示範「圖像怎樣出現」，不是說只有這一種解法。", "warn"),
                block_tag="科型專屬 · TEXT")
    s3 = t + "\n" + table31(r31) + "\n" + sub32

    c1 = hymn_card("主是牧者", "The Lord's My Shepherd", "hymn_most_0179", [
        ("詞", "維基：格律詩篇，常被歸於 Francis Rous；1650 年首見於蘇格蘭格律詩篇"),
        ("根據", "維基：以詩篇 23 篇為本"), ("曲", "維基：常配 Crimond 曲；一般歸於 Jessie Seymour Irvine"),
        ("格律", "維基：普通格律（8.6.8.6）")],
        vf("詩篇 23 篇的牧者意象") + "：見 " + L_PS23 + " 與 " + L_LMS,
        extra_note="維基說「牧者」意象在詩篇 23 篇裡不僅是保護，也是照顧者；這是維基引述的詮釋，不是唯一解釋。")
    c2 = hymn_card("萬古靈磐", "Rock of Ages, Cleft for Me", "hymn_most_0175", [
        ("詞", "Augustus Montague Toplady；1775–1776 年發表（維基）"),
        ("版本", "維基：詩文曾被不同宗派大幅修改"),
        ("起源傳說", "維基：有一個多數聖詩學者不相信的暴風雨傳說；另有 Brevint 講道的說法"),
        ("圖像", "磐石（詩題）")],
        vf("作者與發表年份") + "：見 " + L_ROCK,
        extra_note="詩的起源傳說有爭議，本站不作裁決，只照維基寫「多數聖詩學者不相信」。")
    r41 = [
        ["主是牧者（0179）", "隱喻：主＝牧者；意象：青草地、安靜的水", "維基：以詩篇 23 篇為本", evc(1, [L_LMS, L_PS23])],
        ["萬古靈磐（0175）", "隱喻：主＝磐石；詩題本身是一個圖像", "維基只記作者與發表年份；圖像的神學意思屬詮釋", evc(2, [L_ROCK])],
    ]
    sub41 = sub("4.1 站內兩首：牧者與磐石", table(["聖詩", "圖像上的看點", "備註", "證據 · 查證連結"], r41))
    sub42 = sub("4.2 三個觀察重點", """<ol>
<li><strong>隱喻是「直說」，明喻是「說像」。</strong>維基說隱喻的比較是隱含的，明喻則明說。<span class="ev l1">可核對</span></li>
<li><strong>牧者是古代很常見的圖像。</strong>維基說詩篇 23 篇用的是古代以色列與美索不達米亞都熟悉的比喻。<span class="ev l1">可核對</span></li>
<li><strong>圖像帶來的感受，要自己說。</strong>磐石給你什麼感覺？這是教學問題，不是維基內容。<span class="ev l2">詮釋</span></li>
</ol>""")
    f4 = flow(steps4(("看", "找出圖像"), ("問", "像什麼"), ("分", "隱喻或明喻"), ("想", "帶來什麼")), "#c2410c")
    s4 = f4 + "\n" + c1 + "\n" + c2 + "\n" + sub41 + "\n" + sub42

    s5 = std_s5(
        "Symbol、Metaphor、Simile、Imagery、Allegory、Psalm 23、The Lord's My Shepherd、Rock of Ages (Christian hymn)（英維基）；詩 23:1、詩 18:2、約 15:5（和合本）。",
        "「圖像帶來的感受」「磐石的神學意思」等教學提醒與詮釋；詩例與修辭概念的對應。",
        "各圖像在不同傳統的解釋；詩人的原意；各詩本的文字差異；影片；教學的課時安排。",
        ['<a href="B01-3-rhetoric.html">B01.3 修辭（站內）</a>', '<a href="C01-3-biblical-poetry.html">C01.3 聖經詩歌文學（站內）</a>',
         '<a href="B02-3-hymn-writing.html">B02.3 詩歌創作（站內）</a>', '<a href="../prisms/prism_03_text.html">十五看法 · 03 文字（站內）</a>',
         '<a href="../prisms/prism_01_scripture.html">十五看法 · 01 經文（站內）</a>', '<a href="../yt_library.html">聖詩影音庫（站內）</a>'],
        [wiki_li("Symbol", "Symbol", OK), wiki_li("Metaphor", "Metaphor", OK), wiki_li("Simile", "Simile", OK),
         wiki_li("Imagery", "Imagery", OK), wiki_li("Allegory", "Allegory", OK), wiki_li("Psalm 23", "Psalm_23", OK),
         wiki_li("The Lord's My Shepherd", "The_Lord's_My_Shepherd", OK),
         wiki_li("Rock of Ages (Christian hymn)", "Rock_of_Ages_(Christian_hymn)", OK)],
        ['<a href="https://www.youtube.com/results?search_query=The+Lord%%27s+My+Shepherd+Crimond" target="_blank" rel="noopener">YouTube 搜尋：The Lord\'s My Shepherd</a> %s <span class="pending">影片待補</span>' % OK],
        ["本科講義（PDF／投影片） %s" % ev(3, "待製作"), "找圖像練習卡（可列印） %s" % ev(3, "待製作")],
        ["象徵 · Symbol", "隱喻 · Metaphor", "明喻 · Simile", "意象 · Imagery", "寓言 · Allegory", "修辭 · Figure of speech",
         "擬人 · Personification", "圖像 · Image", "類比 · Analogy", "格律詩篇 · Metrical psalm"],
        ["尚未有已核實的影片；請自行搜尋判斷。",
         "磐石的神學意思、各傳統的解釋，本站不作裁決。",
         '<span class="pending">待核</span> 詩人原意；各詩本文字差異。'])

    s6 = std_s6(steps4(("看", "練習 A：找圖像"), ("玩", "配對小遊戲"), ("說", "練習 B：討論"), ("備", "練習 C：備課")),
                ("① 練習 A：找圖像 · 5 分鐘 · 個人", "選一首詩，找出三個圖像，寫下它們各是隱喻、明喻，還是兩者都不是。",
                 "我選的詩與三個圖像……"),
                ("② 配對小遊戲：這句話說的是什麼？", "答案取自 3.2 與維基 Symbol、Metaphor、Simile、Imagery、Allegory（第一層「可核對」）。"),
                ("③ 練習 B：小組討論 · 10 分鐘 · 小組", "「主是磐石」與「主像磐石」有什麼不同？哪一種給你更強的感覺？", "我們的討論記錄……"),
                ("④ 練習 C：備課 · 20 分鐘 · 教者", "設計一個 15 分鐘活動：用「主是牧者」帶學員畫出自己看到的圖像。結尾說明：每個人的圖像可以不同。"),
                '<a href="B01-6-narrative-lyric.html">打開 B01.6 敘事與抒情 →</a>',
                [("藉提到一件事來指另一件事，比較是隱含的，叫什麼？", "隱喻。"),
                 ("明說「像」的比較叫什麼？", "明喻。"),
                 ("用感官語言喚起心中圖像，叫什麼？", "意象。"),
                 ("整個故事是道德或屬靈想法的象徵，叫什麼？", "寓言。")],
                [("B01-6-narrative-lyric.html", "同門 · 下一科", "B01.6 敘事與抒情", "講故事與抒發情感"),
                 ("C01-3-biblical-poetry.html", "跨門 · 信仰", "C01.3 聖經詩歌文學", "經文裡的詩"),
                 ("B02-3-hymn-writing.html", "同門 · 延伸", "B02.3 詩歌創作", "自己寫詩")] + STD_NEXT_TAIL)
    pairs = [("藉提到一件事來指另一件事，比較是隱含的", "隱喻"), ("明說「像」的比較", "明喻"),
             ("用感官語言喚起心中的圖像", "意象"), ("整個故事是道德或屬靈想法的象徵", "寓言"),
             ("用具體事物代表較抽象的想法", "象徵")]
    opts = ["隱喻", "明喻", "意象", "寓言", "象徵"]
    return finish(p, s1, s2, s3, s4, s5, s6, pairs, opts)
