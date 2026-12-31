# -*- coding: utf-8 -*-
from pagekit import *

FILE = "B03-1-hymn-translation.html"

L_TRANS = W("英維基 Translation", "Translation")
L_SN = W("英維基 Silent Night", "Silent_Night")
L_OCOE = W("英維基 O Come, O Come, Emmanuel", "O_Come,_O_Come,_Emmanuel")
L_NEALE = W("英維基 John Mason Neale", "John_Mason_Neale")
L_WINK = W("英維基 Catherine Winkworth", "Catherine_Winkworth")
B_ACTS8 = bib("徒 2:8", "Acts 2:8")
B_ACTS11 = bib("徒 2:11", "Acts 2:11")


def build():
    p = dict(code="B03.1", door="TEXT", zh="詩歌翻譯", en="Hymn Translation", type_label="TEXT 文字技術型",
             lens_badge="看法 11 翻譯 · 03 文字", route_badge="站內路線：文字技術（待編號）")
    p["lead"] = ("一首詩要走到另一種語言，不是換字而已：要保留意思，也要能唱。這一科用三個真實例子：《平安夜》、《以馬內利，懇求降臨》，"
                 "以及兩位翻譯者的故事，讓你知道翻譯聖詩有哪些選擇與取捨。")
    hook = "我們唱「平安夜」的時候，最常聽到的英文版是 1859 年 John Freeman Young 從原詩六節中譯出的三節（維基）；這首詩已被譯成約 300 種語言。"
    p["opening"] = opening(
        hook,
        '<blockquote>Stille Nacht, heilige Nacht,<br>Alles schläft, einsam wacht<br>Nur das traute hochheilige Paar.</blockquote>'
        '<p class="zh-t">Joseph Mohr 的德文原詞（1816；公有領域）開頭。站內詩頁題為「平安夜，聖善夜，真寧靜」。</p>',
        '<p style="margin:0 0 6px">%s %s Stille Nacht（德文原詞；頻道待標）</p>'
        '<p class="zh-t">請聽聽原詞的音節，與你熟悉的英文或中文版比較。</p>'
        '<div class="player" data-player></div>' % (yt_btn("t_nYQzY9Ans"), med("YouTube", yt_url("t_nYQzY9Ans"))),
        '<blockquote>我們各人，怎麼聽見他們說我們生來所用的鄉談呢？<br>—— 徒 2:8（和合本）</blockquote>' + B_ACTS8,
        '<span class="pending">名人引文待補</span>'
        '<blockquote>Translation ... is the communication of the meaning of a source-language text by means of an equivalent target-language text.</blockquote>'
        '<p class="zh-t"><b>這是維基對「翻譯」的定義，不是名人金句。</b>意譯：翻譯是用一個對等的目標語言文本，傳達來源語言文本的意思。</p>' + L_TRANS)

    neighbors = [
        dict(label="B01.2 詩學與詩體", sub="詩怎樣組成", href="B01-2-poetics-poetic-forms.html"),
        dict(label="B02.2 填詞與曲詞配合", sub="詞怎樣配曲", href="B02-2-text-tune-matching.html"),
        dict(label="B03.2 本色化", sub="融入本地文化", href="B03-2-indigenization.html"),
        dict(label="B03.3 跨文化傳播", sub="走到別的文化", href="B03-3-cross-cultural-communication.html"),
        dict(label="D03.6 本土詩歌與翻譯", sub="宣教中的翻譯", href="D03-6-indigenous-hymnody-translation.html"),
        dict(label="A06.2 民族音樂", sub="各民族的音樂", href="A06-2-ethnomusicology.html"),
    ]
    intro = ('<p><strong>詩歌翻譯（Hymn Translation）</strong>這一科問的是：聖詩怎樣從一種語言走到另一種語言？維基說翻譯是「用對等的目標語言文本，傳達來源語言文本的意思」；'
             '但聖詩還要能唱，所以譯者常要在<b>意思、格律與曲調</b>之間取捨。<b>本色化與跨文化傳播</b>見 B03.2、B03.3。</p>')
    three = [
        ("為什麼要學", "小語種教會多靠翻譯而來的詩歌；知道翻譯的取捨，才不會把譯本當原文。"),
        ("學完你能做什麼", "能說出翻譯聖詩的三個取捨；能比較同一首詩的不同譯本；知道草稿須由人校對。"),
        ("這科不做什麼", "不教翻譯技巧的全部；不評價哪個譯本最好；本站機器翻譯只是草稿。"),
    ]
    who = [("小白", "先看開場《平安夜》的德文與英文，再看 3.2 的五個詞。"),
           ("教者", "帶人比較譯本時，用 4.1 的兩首詩。"),
           ("學者", "想查來源，請看第 5 段與英維基各條目。")]
    s1 = std_s1("d1", "B03.1", "詩歌翻譯", "你在這裡 · 詩怎樣過語言", neighbors, DOORS["TEXT"]["c"],
                "詩歌翻譯在文字門的末端：前面是詩學、押韻，後面是本色化與跨文化。方塊都可以點。", intro, three, who)

    f2 = flow(steps4(("讀原文", "先懂原詩"), ("定取捨", "意思、格律、曲調"), ("試唱", "配曲調唱出來"), ("請人校", "人審後才用")), "#7c3aed")
    s2 = f2 + "\n" + callout("小提醒：", "本站的小語種內容多為 AI 草稿，須由人校對；譯本不能代替原文。", "warn")

    t = tree("詩歌翻譯", [
        ("原文", ["原詞", "原曲", "原意"]),
        ("取捨", ["意思", "格律", "能唱"]),
        ("譯者", ["Winkworth", "Neale", "Young"]),
    ])
    r31 = [
        ["翻譯<div class=\"en-s\">Translation</div>", "用對等文本傳達意思", "徒 2:8", "平安夜", evc(1, [L_TRANS, B_ACTS8])],
        ["譯者<div class=\"en-s\">Translator</div>", "把外語聖詩帶給英語會眾的人", "—", "—", evc(1, [L_WINK, L_NEALE])],
        ["Young 譯本<div class=\"en-s\">Young translation</div>", "1859，三節", "—", "平安夜", evc(1, [L_SN])],
        ["Neale 譯本<div class=\"en-s\">Neale translation</div>", "1851，拉丁到英文", "—", "以馬內利，懇求降臨", evc(1, [L_OCOE, L_NEALE])],
        ["新譯<div class=\"en-s\">New translation</div>", "1998，Klein 試圖回到原詞", "—", "平安夜", evc(1, [L_SN])],
        ["小語種草稿<div class=\"en-s\">AI draft</div>", "機器翻譯，須人校", "—", "—", ev(3, "待查證")],
    ]
    r32 = [
        ["翻譯的定義<div class=\"en-s\">Translation</div>", "維基：用對等的目標語言文本傳達來源文本的意思", "徒 2:8", "平安夜", evc(1, [L_TRANS], "可核對")],
        ["翻譯者<div class=\"en-s\">Translator</div>", "維基：Winkworth 把德國聖詩傳統翻成英文；Neale 翻譯了許多中世紀的拉丁文與希臘文聖詩", "—", "—", evc(1, [L_WINK, L_NEALE], "可核對")],
        ["取捨一：只譯部分<div class=\"en-s\">Partial translation</div>", "維基：Young 只譯了 Mohr 六節中的三節", "—", "平安夜", evc(1, [L_SN], "可核對")],
        ["取捨二：重譯原詞<div class=\"en-s\">Re-translation</div>", "維基：Klein 的新譯把 Young 的 Holy infant, so tender and mild 改回 Holy infant with curly hair", "—", "平安夜", evc(1, [L_SN], "可核對")],
        ["取捨三：同一詩有多譯本<div class=\"en-s\">Several translations</div>", "維基：Neale 1851 的譯本最常用，但也有別的英文譯本", "—", "以馬內利，懇求降臨", evc(1, [L_OCOE], "可核對")],
        ["版權<div class=\"en-s\">Copyright</div>", "維基：原詞與曲屬公有領域，但較新的譯本通常不是", "—", "平安夜", evc(1, [L_SN], "可核對")],
    ]
    sub32 = sub("3.2 翻譯聖詩五個取捨（TEXT 文字技術型）",
                "<p>下表取自英維基對各條目的描述；<b>不是完整的翻譯學，只列聖詩最常見的幾個取捨</b>。</p>"
                + table(["項目", "意思（維基）", "經文例", "本站詩例", "證據 · 查證連結"], r32)
                + callout("界線：", "本頁只列英文的例子；中文譯本的來源與版權另待查證。", "warn"),
                block_tag="科型專屬 · TEXT")
    s3 = t + "\n" + table31(r31) + "\n" + sub32

    c1 = hymn_card("平安夜，聖善夜，真寧靜", "Silent Night (Stille Nacht)", "hymn_most_0025", [
        ("詞", "Joseph Mohr；1816 年寫，原詞六節（維基）"), ("曲", "Franz Xaver Gruber；1818 年平安夜首唱（維基）"),
        ("英文", "最常唱的版本是 John Freeman Young 1859 年的譯本，只譯三節（維基）"), ("版權", "原詞與曲屬公有領域；較新的譯本通常不是（維基）")],
        vf("Mohr 1816、Gruber 1818、Young 1859、三節、約 300 種語言") + "：見 " + L_SN,
        extra_note="中文《平安夜》的譯者與版本本站尚未核對，請以你手上的詩本為準。")
    c2 = hymn_card("以馬內利，懇求降臨", "O come, O come, Emmanuel", "hymn_most_0017", [
        ("詞", "拉丁文 Veni, veni, Emmanuel；最早印刷 1710 年（維基）"), ("英譯", "John Mason Neale，1851 年（維基）"),
        ("來源", "是 O Antiphons 的格律意譯；O Antiphons 是降臨期前夕的聖詠（維基）"), ("曲", "VENI EMMANUEL；維基說同一曲也配過其他語言的詞")],
        vf("1710、Neale 1851、O Antiphons") + "：見 " + L_OCOE + " " + L_NEALE,
        extra_note="維基提醒：此詩常被說是中世紀的作品，但證據不足；教學時請用「最早印刷 1710 年」這個可核對的說法。")
    r41 = [
        ["平安夜（0025）", "六節取三節；新譯回到原詞的用字", "英維基 Silent Night", evc(1, [L_SN])],
        ["以馬內利，懇求降臨（0017）", "拉丁文格律意譯；Neale 英譯 1851", "英維基 O Come, O Come, Emmanuel", evc(1, [L_OCOE])],
        ["比較重點", "同一首詩，譯者的取捨不同", "站內比較", ev(2, "詮釋")],
    ]
    sub41 = sub("4.1 站內兩首：翻譯的取捨看哪裡", table(["聖詩", "翻譯上的看點", "備註", "證據 · 查證連結"], r41))
    sub42 = sub("4.2 三個觀察重點", """<ol>
<li><strong>譯本可以只譯一部分。</strong>維基說 Young 的 1859 年譯本只譯了原詩六節中的三節。<span class="ev l1">可核對</span></li>
<li><strong>最流行的譯本不一定最貼近原文。</strong>維基說 1998 年的新譯嘗試回到 Mohr 的用字。<span class="ev l1">可核對</span></li>
<li><strong>譯者的名字值得記住。</strong>Winkworth 與 Neale 都被維基稱為把外語聖詩帶給英語會眾的重要譯者。<span class="ev l1">可核對</span></li>
</ol>""")
    f4 = flow(steps4(("找原詞", "先看原文"), ("比譯本", "兩個版本對看"), ("看取捨", "少了什麼"), ("試唱", "能不能唱")), "#7c3aed")
    s4 = f4 + "\n" + c1 + "\n" + c2 + "\n" + sub41 + "\n" + sub42

    s5 = std_s5(
        "翻譯、Silent Night、O come O come Emmanuel、John Mason Neale、Catherine Winkworth（英維基）；徒 2:8、2:11（和合本）。",
        "「翻譯聖詩的三個取捨」等教學歸納；站內詩例與翻譯概念的對應。",
        "中文《平安夜》與《以馬內利》的譯者與版本；小語種譯本的校對與版權；各譯本的神學差異。",
        ['<a href="B03-2-indigenization.html">B03.2 本色化（站內）</a>', '<a href="B03-3-cross-cultural-communication.html">B03.3 跨文化傳播（站內）</a>',
         '<a href="D03-6-indigenous-hymnody-translation.html">D03.6 本土詩歌與翻譯（站內）</a>', '<a href="../prisms/prism_11_translation.html">十五看法 · 11 翻譯（站內）</a>',
         '<a href="../prisms/prism_03_text.html">十五看法 · 03 文字（站內）</a>', '<a href="../yt_library.html">聖詩影音庫（站內）</a>'],
        [wiki_li("Translation", "Translation", OK), wiki_li("Silent Night", "Silent_Night", OK),
         wiki_li("O Come, O Come, Emmanuel", "O_Come,_O_Come,_Emmanuel", OK), wiki_li("John Mason Neale", "John_Mason_Neale", OK),
         wiki_li("Catherine Winkworth", "Catherine_Winkworth", OK), ext_li("BibleGateway 和合本：使徒行傳 2 章", bg_url("Acts 2"))],
        [yt_btn("t_nYQzY9Ans") + ' <a href="%s" target="_blank" rel="noopener">Stille Nacht（德文原詞；頻道待標）</a>' % yt_url("t_nYQzY9Ans")],
        ["本科講義（PDF／投影片） %s" % ev(3, "待製作"), "譯本對照表（可列印） %s" % ev(3, "待製作")],
        ["翻譯 · Translation", "譯者 · Translator", "意譯 · Paraphrase", "原文 · Source text", "譯本 · Version", "公有領域 · Public domain",
         "格律 · Metre", "對等 · Equivalence", "校對 · Proofreading", "草稿 · Draft"],
        ["小語種內容多為 AI 草稿，須人校對，不能視為正式神學教材。",
         "譯本不能代替原文；選譯本時請留意版權。",
         '<span class="pending">待核</span> 中文《平安夜》譯者；《以馬內利》中譯；小語種版本。'])

    s6 = std_s6(steps4(("看", "練習 A：比譯本"), ("玩", "配對小遊戲"), ("說", "練習 B：討論"), ("備", "練習 C：備課")),
                ("① 練習 A：比譯本 · 5 分鐘 · 個人", "找《平安夜》的兩個版本（例如你教會的中文詩本與英文版），逐行對照：哪裡意思相同？哪裡不同？",
                 "我發現的一處不同……"),
                ("② 配對小遊戲：這句話說的是什麼？", "答案取自 3.2 與維基 Translation、Silent Night、O come O come Emmanuel（第一層「可核對」）。"),
                ("③ 練習 B：小組討論 · 10 分鐘 · 小組", "如果一首詩的譯本要少唱幾節，誰來決定？你會保留哪些節？", "我們的討論記錄……"),
                ("④ 練習 C：備課 · 20 分鐘 · 教者", "設計一個 15 分鐘小活動：給學員同一首詩的兩個譯本，讓他們指出取捨並討論哪個比較適合你教會。"),
                '<a href="B03-2-indigenization.html">打開 B03.2 本色化 →</a>',
                [("Young 的《平安夜》譯本是哪一年？", "1859 年，只譯三節。"),
                 ("《以馬內利，懇求降臨》最常用的英譯是誰的？", "John Mason Neale，1851 年。"),
                 ("原詞與曲屬公有領域，新譯本呢？", "通常不是（維基）。"),
                 ("小語種 AI 草稿可以直接當教材嗎？", "不可以，須人校對。")],
                [("B03-2-indigenization.html", "同門 · 下一科", "B03.2 本色化", "融入本地文化"),
                 ("B01-2-poetics-poetic-forms.html", "同門 · 回看", "B01.2 詩學與詩體", "詩怎樣組成"),
                 ("D03-6-indigenous-hymnody-translation.html", "跨門 · 宣教", "D03.6 本土詩歌與翻譯", "宣教中的翻譯")] + STD_NEXT_TAIL)
    pairs = [("用對等的目標語言文本，傳達來源文本意思的做法", "翻譯"), ("1859 年把《平安夜》譯成英文、只譯三節的人", "Young"),
             ("1851 年把《以馬內利，懇求降臨》譯成英文的人", "Neale"), ("原詞與曲屬於這個性質，較新的譯本通常不是", "公有領域"),
             ("小語種 AI 譯本在正式使用前必須經過", "人校對")]
    opts = ["翻譯", "Young", "Neale", "公有領域", "人校對"]
    return finish(p, s1, s2, s3, s4, s5, s6, pairs, opts)
