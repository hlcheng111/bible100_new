# -*- coding: utf-8 -*-
from pagekit import *

FILE = "F03-field-study-of-hymnody.html"

L_FIELD = W("英維基 Field research", "Fieldwork")
L_PO = W("英維基 Participant observation", "Participant_observation")
L_ETHNO = W("英維基 Ethnomusicology", "Ethnomusicology")
L_LINE = W("英維基 Lining out", "Lining_out")
L_SPIR = W("英維基 Spirituals", "Spirituals")
L_BALM = W("英維基 There Is a Balm in Gilead", "There_Is_a_Balm_in_Gilead")
L_OH = W("英維基 Old Hundredth", "Old_Hundredth")
L_GENEVA = W("英維基 Genevan Psalter", "Genevan_Psalter")
MATH_URL = "https://www.themathesontrust.org/library/gaelic-psalm-chanting"
L_MATH = web("Matheson Trust：Gaelic Psalm Chanting", MATH_URL)
B_ACTS17 = bib("徒 17:23", "Acts 17:23")
ETHICS = ("金級（AI 起草・自動檢查通過・未經人審）。<b>本科的倫理提醒只供學習參考，不是法律意見，也不能代替所屬機構的研究倫理規定。</b>"
          "拍照、錄音、錄影前，請先問清楚並取得同意。")


def build():
    p = dict(code="F03", door="SYNTH", zh="田野考察", en="Field Study of Hymnody", type_label="SYNTH 綜合工作坊型",
             lens_badge="看法 13 學習 · 04 音樂 · 09 教會", route_badge="站內路線：綜合工作坊（待編號）")
    p["lead"] = ("書本以外，還有一個老師：真實的教會。田野考察就是走進一個群體，看他們怎樣唱、誰領、怎樣回應。"
                 "這一科只教三件事：準備、觀察、記錄；也提醒一件最重要的事：先問，先取得同意。這不是法律意見。")
    hook = "我們聽「蓋爾語詩篇」的時候，維基說這種領唱者先唱一行、會眾再跟著唱的方式，在蘇格蘭路易斯島仍然保存。"
    p["opening"] = opening(
        hook,
        '<p style="margin:0 0 6px"><b>田野筆記示範（本站教學用，不是真實紀錄）：</b></p>'
        '<ul style="margin:0 0 6px 18px"><li>誰先開口？</li><li>會眾怎樣加入？</li><li>用什麼語言？有沒有詩本？</li><li>唱多快？唱多久？</li></ul>',
        '<p style="margin:0 0 6px">%s %s Gaelic Psalm Singing, Isle of Lewis, Scotland（頻道待標）</p>'
        '<p class="zh-t">先聽一次，不看字幕，用上面四條寫筆記。這是公開影片，只供學習觀察。</p>'
        '<div class="player" data-player></div>' % (yt_btn("SJedqeSK7Es"), med("YouTube", yt_url("SJedqeSK7Es"))),
        '<blockquote>我遊行的時候，觀看你們所敬拜的，遇見一座壇，上面寫著未識之神。<br>—— 徒 17:23 上半（和合本）</blockquote>' + B_ACTS17
        + '<p class="zh-t">保羅是「觀看」才開口。這是應用，不是經文本義在談田野研究。<span class="ev l2">詮釋</span></p>',
        '<span class="pending">名人引文待補</span>'
        '<blockquote>Ethnomusicologists can become participant observers, learning to perform the music they are studying.</blockquote>'
        '<p class="zh-t"><b>這是維基對「民族音樂學」的描述，不是名人金句。</b>意譯：民族音樂學者可以成為參與觀察者，學習演奏他們所研究的音樂。</p>' + L_ETHNO)

    neighbors = [
        dict(label="F01 一歌多學工作坊", sub="一首歌多個角度", href="F01-one-song-many-disciplines-workshop.html"),
        dict(label="F02 原創聖詩工作坊", sub="自己寫詩", href="F02-hymn-writing-workshop.html"),
        dict(label="F04 畢業製作：聖詩資源冊", sub="最後的作品", href="F04-capstone-project-hymn-resource-book.html"),
        dict(label="A06.2 民族音樂", sub="音樂的文化背景", href="A06-2-ethnomusicology.html"),
        dict(label="E02.6 民族音樂學", sub="學術的看法", href="E02-6-ethnomusicology.html"),
        dict(label="D01.4 領詩", sub="領唱的方式", href="D01-4-song-leading.html"),
    ]
    intro = ('<p><strong>田野考察（Field Study of Hymnody）</strong>這一科問的是：怎樣走進真實的教會，學習他們怎樣唱？'
             '維基說田野研究是在實驗室、圖書館或辦公室以外收集原始資料；參與觀察的目標是透過深入參與，熟悉一個群體及其做法。'
             '本科取三步：<b>準備、觀察、記錄</b>，並提醒：<b>先問、先取得同意</b>。</p>')
    three = [
        ("為什麼要學", "真實教會的唱法是書本上找不到的；走進去看，才懂得為什麼這樣唱。"),
        ("學完你能做什麼", "能列出一份田野筆記的問題；知道參與觀察與知情同意；能把一次觀察整理成一頁筆記。"),
        ("這科不做什麼", "不教正式的學術研究方法；不提供法律或研究倫理審查意見；不鼓勵未經同意的拍攝與錄音。"),
    ]
    who = [("小白", "先看開場的筆記示範，再聽影片。"),
           ("教者", "帶學員到一間教會之前，先一起練習 6 的筆記。"),
           ("學者", "想核對，請看第 5 段與英維基各條目。")]
    s1 = std_s1("f3", "F03", "田野考察", "你在這裡 · 走進真實的教會", neighbors, DOORS["SYNTH"]["c"],
                "田野考察在綜合門的工作坊區：旁邊是一歌多學、原創聖詩與畢業製作。方塊都可以點。", intro, three, who, note=ETHICS)

    f2 = flow(steps4(("準備", "問好、取同意"), ("觀察", "誰領、怎樣唱"), ("記錄", "筆記一頁"), ("回頭", "謝謝與分享")), "#7c3aed")
    s2 = f2 + "\n" + callout("小提醒：", "先問、先取得同意，再拍照、錄音或錄影。本頁不是法律意見；正式研究請按所屬機構的規定。", "warn")

    t = tree("田野考察", [
        ("準備", ["問好", "取得同意", "選問題"]),
        ("觀察", ["誰領", "怎樣唱", "怎樣回應"]),
        ("記錄", ["筆記", "回頭謝謝", "整理"]),
    ])
    r31 = [
        ["田野研究<div class=\"en-s\">Fieldwork</div>", "在實驗室或圖書館以外收集原始資料", "徒 17:23", "—", evc(1, [L_FIELD, B_ACTS17])],
        ["參與觀察<div class=\"en-s\">Participant observation</div>", "透過深入參與熟悉一個群體及其做法", "—", "—", evc(1, [L_PO])],
        ["民族音樂學<div class=\"en-s\">Ethnomusicology</div>", "研究音樂與文化背景的學科", "—", "基列乳香", evc(1, [L_ETHNO, L_SPIR])],
        ["領唱先唱一行<div class=\"en-s\">Lining out</div>", "領者先唱一行，會眾再跟著唱", "—", "—", evc(1, [L_LINE])],
        ["知情同意<div class=\"en-s\">Informed consent</div>", "參與觀察中最突出的倫理問題之一", "—", "—", evc(1, [L_PO])],
    ]
    r32 = [
        ["田野研究<div class=\"en-s\">Field research</div>", "維基：在實驗室、圖書館或工作場所以外收集原始資料；方法包括非正式訪談、直接觀察、參與群體生活等", "—", "—", evc(1, [L_FIELD], "可核對")],
        ["參與觀察<div class=\"en-s\">Participant observation</div>", "維基：透過深入參與，熟悉一個群體及其做法，通常需要一段較長的時間", "徒 17:23", "—", evc(1, [L_PO, B_ACTS17], "可核對")],
        ["民族音樂學的田野<div class=\"en-s\">Ethnomusicology fieldwork</div>", "維基：研究者可成為參與觀察者，學習演奏所研究的音樂", "—", "基列乳香", evc(1, [L_ETHNO], "可核對")],
        ["知情同意<div class=\"en-s\">Informed consent</div>", "維基：參與觀察中，最突出的倫理問題是知情同意與自願參與；民族音樂學自 1970 年代更重視錄音前取得同意", "—", "—", evc(1, [L_PO, L_ETHNO], "可核對")],
        ["領唱先唱一行<div class=\"en-s\">Lining out</div>", "維基：領者逐行唱出，會眾跟著唱；可視為一種呼與應；路易斯島的蓋爾語詩篇仍保存這種做法", "—", "—", evc(1, [L_LINE], "可核對")],
    ]
    sub32 = sub("3.2 田野考察五詞（SYNTH 綜合工作坊型）",
                "<p>下表取自英維基；<b>只供學習參考，不是正式的研究方法教科書</b>。</p>"
                + table(["詞", "意思（維基）", "經文例", "本站詩例", "證據 · 查證連結"], r32)
                + callout("界線：", "本表不是法律意見，也不能代替所屬機構的研究倫理規定。", "warn"),
                block_tag="科型專屬 · SYNTH")
    s3 = t + "\n" + table31(r31) + "\n" + sub32

    c1 = hymn_card("基列乳香", "There Is a Balm in Gilead", "hymn_most_0123", [
        ("性質", "傳統非裔美國人靈歌，至少可追溯到 19 世紀（維基）"), ("經文", "耶 8:22「在基列豈沒有乳香呢？」"),
        ("田野可問", "這首歌在這個群體怎樣唱？誰領？用在什麼時候？"), ("提醒", "不同群體的唱法和詞可以不同；先問再記")],
        vf("19 世紀、耶 8:22") + "：見 " + L_BALM + " " + L_SPIR,
        extra_note="靈歌有許多版本與歌詞；本站不引用歌詞全文。「田野可問」是本站教學用的問題，不是維基內容。")
    c2 = hymn_card("普天之下萬民萬族", "All People That on Earth Do Dwell", "hymn_most_0001", [
        ("曲調", "OLD HUNDREDTH（維基：出自日內瓦詩篇集第二版）"), ("作曲", "維基：一般歸於 Louis Bourgeois"),
        ("田野可問", "這個群體用什麼速度唱？有沒有人先領一行？"), ("提醒", "同一個曲調，在不同群體可能唱得很不同")],
        vf("曲調來源") + "：見 " + L_OH + " " + L_GENEVA,
        extra_note="「田野可問」是本站教學用的問題，不是維基內容；各地唱法本站未核對。")
    r41 = [
        ["基列乳香（0123）", "傳統靈歌；去不同群體問唱法", "英維基 There Is a Balm…", evc(1, [L_BALM, L_SPIR])],
        ["普天之下萬民萬族（0001）", "同一曲調，不同群體的速度與領法可能不同", "英維基 Old Hundredth", evc(1, [L_OH, L_GENEVA])],
        ["蓋爾語詩篇（影片）", "領唱先唱一行、會眾跟著唱的實例", "影片；Matheson Trust", evc(1, [L_LINE, L_MATH])],
    ]
    sub41 = sub("4.1 三個田野例子：兩首詩與一段影片", table(["例子", "田野上的看點", "備註", "證據 · 查證連結"], r41))
    sub42 = sub("4.2 三個觀察重點", """<ol>
<li><strong>誰先開口？</strong>維基說領唱先唱一行、會眾跟著唱，是一種呼與應。<span class="ev l1">可核對</span></li>
<li><strong>先問，先取得同意。</strong>維基說參與觀察中最突出的倫理問題，是知情同意與自願參與。<span class="ev l1">可核對</span></li>
<li><strong>同一首歌，不同群體唱得不同。</strong>這是教學提醒，本站未核對各地實例。<span class="ev l2">詮釋</span></li>
</ol>""")
    f4 = flow(steps4(("問好", "取得同意"), ("看與聽", "誰領、怎樣唱"), ("寫", "一頁筆記"), ("回頭", "謝謝")), "#7c3aed")
    s4 = f4 + "\n" + c1 + "\n" + c2 + "\n" + sub41 + "\n" + sub42

    s5 = std_s5(
        "Field research、Participant observation、Ethnomusicology、Lining out、Spirituals、There Is a Balm in Gilead、Old Hundredth、Genevan Psalter（英維基）；Matheson Trust 蓋爾語詩篇介紹；徒 17:23（和合本）。",
        "「田野可問」的問題清單；筆記示範；「同一首歌，不同群體」的教學提醒。",
        "正式研究方法與倫理審查；各國錄音與私隱的規定；各群體唱法的實地資料；影片頻道的確認；法律意見。",
        ['<a href="F01-one-song-many-disciplines-workshop.html">F01 一歌多學工作坊（站內）</a>', '<a href="F04-capstone-project-hymn-resource-book.html">F04 畢業製作：聖詩資源冊（站內）</a>',
         '<a href="A06-2-ethnomusicology.html">A06.2 民族音樂（站內）</a>', '<a href="E02-6-ethnomusicology.html">E02.6 民族音樂學（站內）</a>',
         '<a href="../prisms/prism_13_learning.html">十五看法 · 13 學習（站內）</a>', '<a href="../yt_library.html">聖詩影音庫（站內）</a>'],
        [wiki_li("Field research", "Fieldwork", OK), wiki_li("Participant observation", "Participant_observation", OK),
         wiki_li("Ethnomusicology", "Ethnomusicology", OK), wiki_li("Lining out", "Lining_out", OK), wiki_li("Spirituals", "Spirituals", OK),
         wiki_li("There Is a Balm in Gilead", "There_Is_a_Balm_in_Gilead", OK), wiki_li("Old Hundredth", "Old_Hundredth", OK),
         ext_li("Matheson Trust：Gaelic Psalm Chanting", MATH_URL, OK)],
        [yt_btn("SJedqeSK7Es") + ' <a href="%s" target="_blank" rel="noopener">Gaelic Psalm Singing - Isle of Lewis, Scotland（頻道待標）</a> %s' % (yt_url("SJedqeSK7Es"), OK)],
        ["本科講義（PDF／投影片） %s" % ev(3, "待製作"), "田野筆記一頁表（可列印） %s" % ev(3, "待製作")],
        ["田野研究 · Fieldwork", "參與觀察 · Participant observation", "知情同意 · Informed consent", "民族音樂學 · Ethnomusicology", "領唱先唱一行 · Lining out",
         "呼與應 · Call and response", "田野筆記 · Field notes", "靈歌 · Spirituals", "群體 · Community", "回饋 · Giving back"],
        [ETHICS,
         "「田野可問」的問題是本站教學用的問題，不是維基內容。",
         '<span class="pending">待核</span> 影片頻道；各地教會的實地唱法；各國的錄音與私隱規定。'])

    s6 = std_s6(steps4(("看", "練習 A：一頁筆記"), ("玩", "配對小遊戲"), ("說", "練習 B：討論"), ("備", "練習 C：備課")),
                ("① 練習 A：一頁筆記 · 10 分鐘 · 個人", "聽開場的影片一次，用「誰先開口、會眾怎樣加入、語言與詩本、速度與長短」寫一頁筆記。",
                 "我的田野筆記……"),
                ("② 配對小遊戲：這句話說的是什麼？", "答案取自 3.2 與維基 Field research、Participant observation、Ethnomusicology、Lining out（第一層「可核對」）。"),
                ("③ 練習 B：小組討論 · 10 分鐘 · 小組", "去一間教會觀察前，要先問誰？要取得誰的同意？可以拍照或錄音嗎？", "我們的討論記錄……"),
                ("④ 練習 C：備課 · 20 分鐘 · 教者", "設計一次 30 分鐘的觀察活動：出發前、現場、回來後各做什麼？結尾要提醒：先問、先取得同意；本頁不是法律意見。"),
                '<a href="F04-capstone-project-hymn-resource-book.html">打開 F04 畢業製作：聖詩資源冊 →</a>',
                [("田野研究在哪裡收集原始資料？", "實驗室、圖書館或工作場所以外。"),
                 ("參與觀察最突出的倫理問題是？", "知情同意與自願參與。"),
                 ("領唱先唱一行、會眾再跟著唱，叫什麼？", "Lining out。"),
                 ("本頁是法律意見嗎？", "不是。")],
                [("F04-capstone-project-hymn-resource-book.html", "同門 · 下一科", "F04 畢業製作：聖詩資源冊", "最後的作品"),
                 ("F01-one-song-many-disciplines-workshop.html", "同門 · 回看", "F01 一歌多學工作坊", "一首歌多個角度"),
                 ("D01-4-song-leading.html", "跨門 · 教會", "D01.4 領詩", "領唱的方式")] + STD_NEXT_TAIL)
    pairs = [("在實驗室或圖書館以外收集原始資料", "田野研究"), ("透過深入參與熟悉一個群體", "參與觀察"),
             ("領者先唱一行，會眾再跟著唱", "領唱先唱一行"), ("參與觀察中最突出的倫理問題", "知情同意"),
             ("去一間教會拍攝或錄音之前，要先做什麼？", "先問並取得同意")]
    opts = ["田野研究", "參與觀察", "領唱先唱一行", "知情同意", "先問並取得同意"]
    return finish(p, s1, s2, s3, s4, s5, s6, pairs, opts)
