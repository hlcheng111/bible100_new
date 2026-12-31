# -*- coding: utf-8 -*-
from pagekit import *

FILE = "D04-2-copyright-licensing.html"

L_CR = W("英維基 Copyright", "Copyright")
L_PD = W("英維基 Public domain", "Public_domain")
L_CCLI = W("英維基 Christian Copyright Licensing International", "Christian_Copyright_Licensing_International")
L_BERNE = W("英維基 Berne Convention", "Berne_Convention_for_the_Protection_of_Literary_and_Artistic_Works")
L_DOX = W("英維基 Doxology", "Doxology")
L_SN = W("英維基 Silent Night", "Silent_Night")
L_FPG = W("英維基 Fred Pratt Green", "Fred_Pratt_Green")
B_ROM = bib("羅 13:7", "Romans 13:7")
NOT_LEGAL = "本頁不是法律意見；版權因國家、作品、版本而異，要用在印刷、投影、錄音、翻譯或改編時，請向版權持有人、授權機構或法律專業人士查詢。"


def build():
    p = dict(code="D04.2", door="WORSHIP", zh="版權與授權", en="Copyright & Licensing", type_label="WORSHIP 教會禮儀型",
             lens_badge="看法 14 公共 · 09 教會", route_badge="站內路線：詩集與資源（待編號）")
    p["lead"] = ("教會天天用詩，投影、印本、錄音都碰到版權。這一科不是法律課，只幫你看懂四個詞：版權、公有領域、授權、國際公約，"
                 "再用站內三首詩看看「古老的詞」「新的譯本」「近代的詩」有什麼不同。" + NOT_LEGAL)
    hook = "我們唱「平安夜」的時候，原詞與曲是公有領域，但維基說較新的譯本通常不是：同一首詩，不同版本，版權不同。"
    p["opening"] = opening(
        hook,
        '<blockquote>Praise God, from whom all blessings flow;<br>Praise Him, all creatures here below;<br>Praise Him above, ye heavenly host;<br>Praise Father, Son, and Holy Ghost.</blockquote>'
        '<p class="zh-t">Thomas Ken 的詞（1674），本站當作公有領域的例子，但你要在自己國家用，請先查證。站內詩頁題為「頌讚三一神」。</p>',
        '<p style="margin:0 0 6px"><span class="pending">影片待補</span>本科沒有挑選影片；版權不能靠影片判斷。</p>',
        '<blockquote>凡人所當得的，就給他。<br>—— 羅 13:7 上半（和合本）</blockquote>' + B_ROM
        + '<p class="zh-t">此處是應用性引用，不是經文本義就在談版權。<span class="ev l2">詮釋</span></p>',
        '<span class="pending">名人引文待補</span>'
        '<blockquote>The public domain (PD) consists of all creative works to which no exclusive intellectual property rights apply.</blockquote>'
        '<p class="zh-t"><b>這是維基對「公有領域」的描述，不是名人金句。</b>意譯：公有領域包括所有沒有專屬知識產權的創作。</p>' + L_PD)

    neighbors = [
        dict(label="D04.1 詩集與詩歌本編輯", sub="編詩集要注意", href="D04-1-hymnal-editing.html"),
        dict(label="D04.3 科技與數碼聖詩", sub="投影與數碼", href="D04-3-technology-digital-hymnody.html"),
        dict(label="D04.4 多媒體與網絡敬拜", sub="直播與影片", href="D04-4-multimedia-online-worship.html"),
        dict(label="D01.3 詩歌選擇", sub="選詩前先想", href="D01-3-song-selection.html"),
        dict(label="B03.1 詩歌翻譯", sub="譯本的版權", href="B03-1-hymn-translation.html"),
        dict(label="D02.4 音響與舞台技術", sub="崇拜的製作", href="D02-4-sound-stage-technology.html"),
    ]
    intro = ('<p><strong>版權與授權（Copyright & Licensing）</strong>這一科問的是：教會用詩，要注意什麼？維基說版權是給創作者專屬的複製、發行、改編、展示與表演權，通常有期限；'
             '公有領域則是沒有專屬權利的作品。維基也說，在敬拜中「表演」作品，在若干國家有豁免，但製作複本、翻譯或改編則沒有。'
             '本科取四個詞：<b>版權、公有領域、授權、國際公約</b>。' + NOT_LEGAL + '</p>')
    three = [
        ("為什麼要學", "投影、印本、錄音、翻譯都可能涉及版權；知道基本概念，才知道什麼時候要問。"),
        ("學完你能做什麼", "能說出版權與公有領域的分別；知道授權機構的作用；知道要查證的幾件事。"),
        ("這科不做什麼", "不提供法律意見；不判斷某首詩在你國家是否受保護；不教你如何規避授權。"),
    ]
    who = [("小白", "先看開場的頌榮，再看 3.2。"),
           ("教者", "選詩或編印本前，用 4.1 的三首例子問一問。"),
           ("學者", "想查來源，請看第 5 段與英維基各條目。")]
    s1 = std_s1("d1", "D04.2", "版權與授權", "你在這裡 · 用詩要問的事", neighbors, DOORS["WORSHIP"]["c"],
                "版權與授權在教會門的資源區：前面是詩集編輯，後面是科技與多媒體。方塊都可以點。", intro, three, who,
                note="金級（AI 起草・自動檢查通過・未經人審）。<b>" + NOT_LEGAL + "</b>")

    f2 = flow(steps4(("看作品", "誰寫的、哪一年"), ("看版本", "原詞、譯本、編曲"), ("看用途", "唱、印、投影、錄音"), ("問清楚", "向權利人或機構")), "#0369a1")
    s2 = f2 + "\n" + callout("小提醒：", NOT_LEGAL, "warn")

    t = tree("版權與授權", [
        ("權利", ["複製", "發行", "改編", "表演"]),
        ("狀態", ["受保護", "公有領域", "授權"]),
        ("範圍", ["各國不同", "國際公約", "用途"]),
    ])
    r31 = [
        ["版權<div class=\"en-s\">Copyright</div>", "創作者專屬的複製、發行、改編等權利", "羅 13:7", "—", evc(1, [L_CR, B_ROM])],
        ["公有領域<div class=\"en-s\">Public domain</div>", "沒有專屬權利的作品", "—", "頌讚三一神", evc(1, [L_PD, L_DOX])],
        ["授權機構<div class=\"en-s\">CCLI</div>", "為教會提供詩歌授權的機構", "—", "—", evc(1, [L_CCLI])],
        ["國際公約<div class=\"en-s\">Berne Convention</div>", "1886 年起的跨國版權保護", "—", "—", evc(1, [L_BERNE])],
        ["新譯本<div class=\"en-s\">New translation</div>", "原詞公有，譯本不一定", "—", "平安夜", evc(1, [L_SN])],
        ["近代詩<div class=\"en-s\">Modern hymn</div>", "作者去世未滿保護期", "—", "蒙主厚賜遍地美果", evc(1, [L_FPG, L_CR])],
    ]
    r32 = [
        ["版權<div class=\"en-s\">Copyright</div>", "維基：擁有人專屬複製、發行、改編、展示與表演創作的法律權利，通常有期限；保護表達，不保護概念", "—", "—", evc(1, [L_CR], "可核對")],
        ["保護期限<div class=\"en-s\">Term</div>", "維基：世界大部分地方的預設期限是作者去世後再加 50 或 70 年", "—", "—", evc(1, [L_CR], "可核對")],
        ["公有領域<div class=\"en-s\">Public domain</div>", "維基：沒有專屬知識產權的作品；任何人可不經許可合法使用", "—", "頌讚三一神", evc(1, [L_PD], "可核對")],
        ["授權機構<div class=\"en-s\">CCLI</div>", "維基：1988 年創立的私人公司，為基督教敬拜提供歌曲等資源的版權授權", "—", "—", evc(1, [L_CCLI], "可核對")],
        ["敬拜豁免與限制<div class=\"en-s\">Worship exemption</div>", "維基：在若干國家，崇拜中的表演有豁免；但製作複本、翻譯或編曲沒有", "—", "—", evc(1, [L_CCLI], "可核對")],
        ["國際公約<div class=\"en-s\">Berne Convention</div>", "維基：作品一經「固定」即自動受保護；各締約國互相承認對方公民的權利", "—", "—", evc(1, [L_BERNE], "可核對")],
    ]
    sub32 = sub("3.2 版權與授權五詞（WORSHIP 教會禮儀型）",
                "<p>下表取自英維基對各條目的描述；<b>不是法律意見，也不是完整的版權法</b>。</p>"
                + table(["詞", "意思（維基）", "經文例", "本站詩例", "證據 · 查證連結"], r32)
                + callout("界線：", NOT_LEGAL, "warn"),
                block_tag="科型專屬 · WORSHIP")
    s3 = t + "\n" + table31(r31) + "\n" + sub32

    c1 = hymn_card("頌讚三一神", "Praise God, from whom all blessings flow (Doxology)", "hymn_most_0146", [
        ("詞", "Thomas Ken；1674 年（維基）"), ("狀態", "年代久遠，本站視為公有領域的例子；各國規定與各版本的編曲、排版仍須查證"),
        ("曲", "站內詩庫標 NEW DOXOLOGY"), ("用途提醒", "原詞可以用，不代表現代編曲或翻譯也可以")],
        vf("Ken、1674") + "：見 " + L_DOX,
        extra_note=NOT_LEGAL)
    c2 = hymn_card("平安夜，聖善夜，真寧靜", "Silent Night (Stille Nacht)", "hymn_most_0025", [
        ("原詞與曲", "維基：原詞與曲屬公有領域"), ("新譯本", "維基：較新的翻譯通常不是公有領域"),
        ("英文版本", "最常唱的是 1859 年 Young 的譯本（維基）；1998 年另有 Klein 的新譯"), ("中文版本", "本站尚未核對中文譯本的版權")],
        vf("原詞與曲公有、新譯本通常不是") + "：見 " + L_SN,
        extra_note="同一首詩，原詞、舊譯本、新譯本、近年編曲，可能各有不同的版權狀態；要用哪一個版本，要問清楚。")
    c3 = hymn_card("蒙主厚賜遍地美果", "For the Fruit of All Creation", "hymn_most_0083", [
        ("詞", "Fred Pratt Green（維基：1903–2000）"), ("狀態", "作者 2000 年去世；維基說多數地區是去世後再加 50 或 70 年，故一般仍在保護期（各國不同，須查證）"),
        ("本站做法", "本站不轉載歌詞全文，只引維基的作者資料"), ("曲", "AR HYD Y NOS（站內詩頁）")],
        vf("Pratt Green 1903–2000") + "：見 " + L_FPG + " " + L_CR,
        extra_note="這是「近代詩」的例子：想印、投影或錄音，先問版權持有人或授權機構。")
    r41 = [
        ["頌讚三一神（0146）", "古老的詞：視為公有領域的例子", "英維基 Doxology", evc(1, [L_DOX])],
        ["平安夜（0025）", "原詞與曲公有，新譯本通常不是", "英維基 Silent Night", evc(1, [L_SN])],
        ["蒙主厚賜遍地美果（0083）", "近代詩：作者 2000 年去世，一般仍在保護期", "英維基 Fred Pratt Green", evc(1, [L_FPG, L_CR])],
    ]
    sub41 = sub("4.1 站內三首：三種不同的版權情況", table(["聖詩", "版權上的看點", "備註", "證據 · 查證連結"], r41))
    sub42 = sub("4.2 三個觀察重點", """<ol>
<li><strong>同一首詩，不同版本，版權可以不同。</strong>維基說《平安夜》原詞與曲公有，新譯本通常不是。<span class="ev l1">可核對</span></li>
<li><strong>敬拜表演與製作複本不同。</strong>維基說在若干國家，崇拜中的表演有豁免，但製作複本、翻譯、編曲沒有。<span class="ev l1">可核對</span></li>
<li><strong>用之前先問。</strong>這是提醒，不是法律意見。<span class="ev l2">詮釋</span></li>
</ol>""")
    f4 = flow(steps4(("看作品", "誰、哪一年"), ("看版本", "原詞或譯本"), ("看用途", "唱、印、投影"), ("問清楚", "向權利人")), "#0369a1")
    s4 = f4 + "\n" + c1 + "\n" + c2 + "\n" + c3 + "\n" + sub41 + "\n" + sub42

    s5 = std_s5(
        "Copyright、Public domain、CCLI、Berne Convention、Doxology、Silent Night、Fred Pratt Green（英維基）；羅 13:7（和合本）。",
        "「同一首詩，不同版本」「用之前先問」等教學提醒；詩例與版權概念的對應。",
        "各國版權法細節；你教會所在地的授權規定；中文詩本與譯本的版權；詩集、投影與錄音的授權；法律意見。",
        ['<a href="D04-1-hymnal-editing.html">D04.1 詩集與詩歌本編輯（站內）</a>', '<a href="D04-3-technology-digital-hymnody.html">D04.3 科技與數碼聖詩（站內）</a>',
         '<a href="B03-1-hymn-translation.html">B03.1 詩歌翻譯（站內）</a>', '<a href="../prisms/prism_14_public.html">十五看法 · 14 公共（站內）</a>',
         '<a href="../prisms/prism_09_church.html">十五看法 · 09 教會（站內）</a>', '<a href="../yt_library.html">聖詩影音庫（站內）</a>'],
        [wiki_li("Copyright", "Copyright", OK), wiki_li("Public domain", "Public_domain", OK),
         wiki_li("Christian Copyright Licensing International", "Christian_Copyright_Licensing_International", OK),
         wiki_li("Berne Convention", "Berne_Convention_for_the_Protection_of_Literary_and_Artistic_Works", OK),
         wiki_li("Doxology", "Doxology", OK), wiki_li("Silent Night", "Silent_Night", OK), wiki_li("Fred Pratt Green", "Fred_Pratt_Green", OK)],
        ['<span class="pending">影片待補</span> 本科沒有挑選影片'],
        ["本科講義（PDF／投影片） %s" % ev(3, "待製作"), "用詩前自問五題（可列印） %s" % ev(3, "待製作")],
        ["版權 · Copyright", "公有領域 · Public domain", "授權 · License", "CCLI", "伯爾尼公約 · Berne Convention", "保護期 · Term",
         "表演 · Performance", "複本 · Copy", "譯本 · Translation", "改編 · Arrangement"],
        [NOT_LEGAL,
         "「同一首詩，不同版本」等是教學提醒，不是法律結論。",
         '<span class="pending">待核</span> 你教會所在地的授權規定；中文詩本與譯本的版權。'])

    s6 = std_s6(steps4(("看", "練習 A：問五題"), ("玩", "配對小遊戲"), ("說", "練習 B：討論"), ("備", "練習 C：備課")),
                ("① 練習 A：用詩前問五題 · 5 分鐘 · 個人", "選你教會常用的一首詩，寫下：誰寫的？哪一年？用的是原詞、譯本還是新編曲？你想唱、印、投影還是錄音？要問誰？",
                 "我的五個答案……"),
                ("② 配對小遊戲：這句話說的是什麼？", "答案取自 3.2 與維基 Copyright、Public domain、CCLI、Berne Convention（第一層「可核對」）。"),
                ("③ 練習 B：小組討論 · 10 分鐘 · 小組", "你們教會怎樣處理投影與印本的詩？誰負責問授權？", "我們的討論記錄……"),
                ("④ 練習 C：備課 · 20 分鐘 · 教者", "設計一個 15 分鐘小活動：給學員三首詩（古老、新譯、近代），問他們各要問什麼。結尾要說明：這不是法律意見。"),
                '<a href="D04-3-technology-digital-hymnody.html">打開 D04.3 科技與數碼聖詩 →</a>',
                [("公有領域的意思？", "沒有專屬知識產權的作品。"),
                 ("《平安夜》的新譯本通常是公有領域嗎？", "通常不是（維基）。"),
                 ("維基說多數地區的預設保護期是？", "作者去世後再加 50 或 70 年。"),
                 ("本頁是法律意見嗎？", "不是。")],
                [("D04-3-technology-digital-hymnody.html", "同門 · 下一科", "D04.3 科技與數碼聖詩", "投影與數碼"),
                 ("D04-1-hymnal-editing.html", "同門 · 回看", "D04.1 詩集與詩歌本編輯", "編詩集要注意"),
                 ("B03-1-hymn-translation.html", "跨門 · 文字", "B03.1 詩歌翻譯", "譯本的版權")] + STD_NEXT_TAIL)
    pairs = [("創作者專屬的複製、發行、改編等權利", "版權"), ("沒有專屬知識產權、任何人可合法使用的作品狀態", "公有領域"),
             ("為教會敬拜提供歌曲版權授權的機構縮寫", "CCLI"), ("1886 年起，各國互相承認作者權利的國際公約", "伯爾尼公約"),
             ("維基說，《平安夜》較新的譯本通常是公有領域嗎？", "不是")]
    opts = ["版權", "公有領域", "CCLI", "伯爾尼公約", "不是"]
    return finish(p, s1, s2, s3, s4, s5, s6, pairs, opts)
