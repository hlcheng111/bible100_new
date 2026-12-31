# -*- coding: utf-8 -*-
from pagekit import *

FILE = "A01-3-rhythm.html"

L_RHY = W("英維基 Rhythm", "Rhythm")
L_METER = W("英維基 Metre (music)", "Meter_(music)")
L_SYNC = W("英維基 Syncopation", "Syncopation")
L_TEMPO = W("英維基 Tempo", "Tempo")
L_BEAT = W("英維基 Beat (music)", "Beat_(music)")
L_SN = W("英維基 Silent Night", "Silent_Night")
L_MF = W("英維基 A Mighty Fortress Is Our God", "A_Mighty_Fortress_Is_Our_God")
B_PS33 = bib("詩 33:3", "Psalm 33:3")


def build():
    p = dict(code="A01.3", door="MUSIC", zh="節奏", en="Rhythm", type_label="MUSIC 音樂技術型",
             lens_badge="看法 04 音樂 · 05 曲調", route_badge="站內路線：音樂技術（待編號）")
    p["lead"] = ("同一首詩，快一點慢一點、拍子換一換，感覺就不同。這一科只講五樣：節奏、拍、節拍（meter）、切分、速度；"
                 "再用站內兩首詩看看：一首曲的節奏，是怎樣隨時間改變的。")
    hook = "我們唱「平安夜」的時候，維基說今天通行的曲是緩慢、像搖籃曲的節奏；Gruber 的原曲卻是 6/8 拍、較明快的西西里舞曲節奏。"
    p["opening"] = opening(
        hook,
        '<blockquote>Stille Nacht, heilige Nacht,<br>Alles schläft; einsam wacht<br>Nur das traute, hochheilige Paar.</blockquote>'
        '<p class="zh-t">Joseph Mohr 的詞（1816；公有領域）第一節首三行。站內詩頁題為「平安夜，聖善夜，真寧靜」。</p>',
        '<p style="margin:0 0 6px">%s %s Stille Nacht（YouTube）</p>'
        '<p class="zh-t">聽一聽：留意每一小節裡，強拍與弱拍怎樣交替。本站未標註演唱者與頻道，請自行判斷。<span class="pending">頻道待標</span></p>'
        '<div class="player" data-player></div>' % (yt_btn("t_nYQzY9Ans"), med("YouTube", yt_url("t_nYQzY9Ans"))),
        '<blockquote>應當向他唱新歌，彈得巧妙，聲音洪亮。<br>—— 詩 33:3（和合本）</blockquote>' + B_PS33,
        '<span class="pending">名人引文待補</span>'
        '<blockquote>Rhythm generally means a "movement marked by the regulated succession of strong and weak elements."</blockquote>'
        '<p class="zh-t"><b>這是維基對「節奏」的描述，不是名人金句。</b>意譯：節奏一般指由強與弱的元素有規律交替而成的運動。</p>' + L_RHY)

    neighbors = [
        dict(label="A01.1 讀譜", sub="先看懂譜面", href="A01-1-score-reading.html"),
        dict(label="A01.2 樂理", sub="調、音階、拍號", href="A01-2-music-theory.html"),
        dict(label="A01.4 音程", sub="音與音的距離", href="A01-4-intervals.html"),
        dict(label="A01.6 曲式", sub="一首曲的結構", href="A01-6-musical-form.html"),
        dict(label="B01.4 押韻與格律", sub="詞的格律", href="B01-4-rhyme-meter.html"),
        dict(label="D01.4 領詩", sub="速度由誰帶", href="D01-4-song-leading.html"),
    ]
    intro = ('<p><strong>節奏（Rhythm）</strong>這一科問的是：一首詩的曲，快慢與強弱是怎樣排的？維基說節奏是強與弱有規律地交替；'
             '「拍」是時間的基本單位，「節拍」（meter）是反覆出現的重音型態，「速度」用每分鐘拍數表示。'
             '本科只取五樣：<b>節奏、拍、節拍、切分、速度</b>。拍號等見 A01.2，曲的結構見 A01.6。</p>')
    three = [
        ("為什麼要學", "領詩、彈琴、教新詩，都要先知道一首曲的拍子與速度。"),
        ("學完你能做什麼", "能用腳打出拍子；能說出強拍與弱拍；能分辨一首詩的曲，是平穩的還是帶切分的。"),
        ("這科不做什麼", "不教記譜細節（見 A01.1）；不評論哪一種速度才對；不處理各民族的複雜節奏系統。"),
    ]
    who = [("小白", "先看開場《平安夜》，再用腳打拍子。"),
           ("教者", "用 4.1 的兩首詩，讓學員比較同一首詩的不同版本。"),
           ("學者", "想核對，請看第 5 段與英維基各條目。")]
    s1 = std_s1("m3", "A01.3", "節奏", "你在這裡 · 強拍與弱拍", neighbors, DOORS["MUSIC"]["c"],
                "節奏在音樂門的技術區：旁邊是讀譜、樂理、音程與曲式。方塊都可以點。", intro, three, who)

    f2 = flow(steps4(("聽", "先聽一遍"), ("拍", "腳打拍子"), ("分", "強拍與弱拍"), ("比", "不同速度")), "#c2410c")
    s2 = f2 + "\n" + callout("小提醒：", "維基說「拍」常用來指好幾個相關的意思：脈搏、速度、節拍、具體節奏。討論時先說清楚你指的是哪一個。", "warn")

    t = tree("節奏", [
        ("基本單位", ["拍", "強拍", "弱拍"]),
        ("結構", ["節拍", "小節", "拍號"]),
        ("變化", ["切分", "速度", "版本差異"]),
    ])
    r31 = [
        ["節奏<div class=\"en-s\">Rhythm</div>", "強與弱元素的有規律交替", "詩 33:3", "平安夜", evc(1, [L_RHY, B_PS33, L_SN])],
        ["拍<div class=\"en-s\">Beat</div>", "音樂時間的基本單位，即脈搏", "—", "—", evc(1, [L_BEAT])],
        ["節拍<div class=\"en-s\">Metre</div>", "反覆出現的重音型態，不一定每一下都有聲音", "—", "上主是我堅固堡壘", evc(1, [L_METER, L_MF])],
        ["切分<div class=\"en-s\">Syncopation</div>", "把重音放在平常不會出現的位置", "—", "—", evc(1, [L_SYNC])],
        ["速度<div class=\"en-s\">Tempo</div>", "用每分鐘拍數表示的快慢", "—", "平安夜", evc(1, [L_TEMPO, L_SN])],
    ]
    r32 = [
        ["節奏<div class=\"en-s\">Rhythm</div>", "維基：強與弱的元素有規律地交替；常指音樂的拍子，也用於詩與其他週期現象", "詩 33:3", "平安夜", evc(1, [L_RHY, B_PS33], "可核對")],
        ["拍<div class=\"en-s\">Beat</div>", "維基：音樂時間的基本單位；常是聽眾會用腳打的那個節奏", "—", "—", evc(1, [L_BEAT], "可核對")],
        ["節拍<div class=\"en-s\">Metre</div>", "維基：反覆出現的型態與重音，如強拍；與節奏不同，節拍不一定每下都發聲", "—", "上主是我堅固堡壘", evc(1, [L_METER], "可核對")],
        ["切分<div class=\"en-s\">Syncopation</div>", "維基：對正常節奏的打斷，把重音放在平常不會出現的位置", "—", "—", evc(1, [L_SYNC], "可核對")],
        ["速度<div class=\"en-s\">Tempo</div>", "維基：以每分鐘拍數量度的速度或步伐，常也是一首曲性格的指標", "—", "平安夜", evc(1, [L_TEMPO], "可核對")],
    ]
    sub32 = sub("3.2 節奏五詞（MUSIC 音樂技術型）",
                "<p>下表取自英維基；<b>只取最基本的意思</b>，不是完整的節奏理論。</p>"
                + table(["詞", "意思（維基）", "經文例", "本站詩例", "證據 · 查證連結"], r32)
                + callout("界線：", "本表不比較哪一種速度更好；「詩例」只標哪一首的曲適合拿來觀察。", "warn"),
                block_tag="科型專屬 · MUSIC")
    s3 = t + "\n" + table31(r31) + "\n" + sub32

    c1 = hymn_card("平安夜，聖善夜，真寧靜", "Silent Night (Stille Nacht)", "hymn_most_0025", [
        ("詞", "Joseph Mohr；1816 年（維基）"), ("曲", "Franz Xaver Gruber；1818 年（維基）"),
        ("今日通行版本", "維基：緩慢、沉思、像搖籃曲或牧歌（pastorale）"), ("Gruber 原曲", "維基：moderato，6/8 拍，西西里舞曲（siciliana）節奏")],
        vf("今日版本與原曲的分別") + "：見 " + L_SN,
        extra_note="同一首詩，速度與節奏可以隨時間改變；哪一種「才對」，本站不作裁決。")
    c2 = hymn_card("上主是我堅固堡壘", "A Mighty Fortress Is Our God", "hymn_most_0131", [
        ("詞與曲", "維基：Martin Luther 於 1527–1529 年間所作"), ("原曲", "維基：稱為「節奏型」（rhythmic tune）；8 7 8 7 5 5 5 6 7"),
        ("後來版本", "維基：等長音（isometric）版本；8 7 8 7 6 6 6 6 7；更為通行"), ("維基引述", "1906 年 Rœhrich 說：真正的旋律與大多數教會所唱的相差很遠")],
        vf("節奏型與等長音版本") + "：見 " + L_MF,
        extra_note="維基說「更為通行」的是等長音版本；本站不評論哪一版較好。")
    r41 = [
        ["平安夜（0025）", "同一首詩：原曲 6/8 西西里舞曲節奏；今日緩慢像搖籃曲", "英維基 Silent Night", evc(1, [L_SN])],
        ["上主是我堅固堡壘（0131）", "節奏型原曲與等長音版本", "英維基 A Mighty Fortress", evc(1, [L_MF])],
    ]
    sub41 = sub("4.1 站內兩首：同一首詩的節奏，會隨時間改變", table(["聖詩", "節奏上的看點", "備註", "證據 · 查證連結"], r41))
    sub42 = sub("4.2 三個觀察重點", """<ol>
<li><strong>同一首詩，節奏可以不同。</strong>維基說《平安夜》今日的曲是緩慢的，Gruber 原曲卻是 6/8 拍的西西里舞曲節奏。<span class="ev l1">可核對</span></li>
<li><strong>「節奏型」與「等長音」。</strong>維基說路德原曲是節奏型，後來更通行的是等長音版本。<span class="ev l1">可核對</span></li>
<li><strong>先聽，再打拍子。</strong>這是教學建議，不是維基內容。<span class="ev l2">詮釋</span></li>
</ol>""")
    f4 = flow(steps4(("聽", "先聽一遍"), ("拍", "腳打拍子"), ("找", "強拍在哪"), ("比", "舊版與新版")), "#c2410c")
    s4 = f4 + "\n" + c1 + "\n" + c2 + "\n" + sub41 + "\n" + sub42

    s5 = std_s5(
        "Rhythm、Metre (music)、Syncopation、Tempo、Beat (music)、Silent Night、A Mighty Fortress Is Our God（英維基）；詩 33:3（和合本）。",
        "「先聽再打拍子」「同一首詩節奏可以不同」等教學提醒；詩例與節奏概念的對應。",
        "各民族的節奏系統；爵士與福音的切分實例；各詩本的速度標記；影片頻道；教學的課時安排。",
        ['<a href="A01-1-score-reading.html">A01.1 讀譜（站內）</a>', '<a href="A01-2-music-theory.html">A01.2 樂理（站內）</a>',
         '<a href="A01-6-musical-form.html">A01.6 曲式（站內）</a>', '<a href="../prisms/prism_04_music.html">十五看法 · 04 音樂（站內）</a>',
         '<a href="../prisms/prism_05_tune.html">十五看法 · 05 曲調（站內）</a>', '<a href="../yt_library.html">聖詩影音庫（站內）</a>'],
        [wiki_li("Rhythm", "Rhythm", OK), wiki_li("Metre (music)", "Meter_(music)", OK), wiki_li("Syncopation", "Syncopation", OK),
         wiki_li("Tempo", "Tempo", OK), wiki_li("Beat (music)", "Beat_(music)", OK), wiki_li("Silent Night", "Silent_Night", OK),
         wiki_li("A Mighty Fortress Is Our God", "A_Mighty_Fortress_Is_Our_God", OK)],
        [yt_btn("t_nYQzY9Ans") + ' <a href="%s" target="_blank" rel="noopener">Stille Nacht（頻道待標）</a> %s' % (yt_url("t_nYQzY9Ans"), OK)],
        ["本科講義（PDF／投影片） %s" % ev(3, "待製作"), "打拍子練習卡（可列印） %s" % ev(3, "待製作")],
        ["節奏 · Rhythm", "拍 · Beat", "節拍 · Metre", "切分 · Syncopation", "速度 · Tempo", "強拍 · Downbeat", "小節 · Bar",
         "拍號 · Time signature", "西西里舞曲 · Siciliana", "等長音 · Isometric"],
        ["影片頻道未標註；請自行判斷。",
         "「節奏型」與「等長音」的分別以維基為準，本站未核對原始樂譜。",
         '<span class="pending">待核</span> 各詩本的速度標記；各民族的節奏系統。'])

    s6 = std_s6(steps4(("看", "練習 A：打拍子"), ("玩", "配對小遊戲"), ("說", "練習 B：討論"), ("備", "練習 C：備課")),
                ("① 練習 A：打拍子 · 5 分鐘 · 個人", "聽開場的影片，用腳打拍子；每當你覺得聲音「重」，就拍一下手。寫下你每小節數到幾拍。",
                 "我的拍子與小節數……"),
                ("② 配對小遊戲：這句話說的是什麼？", "答案取自 3.2 與維基 Rhythm、Beat、Metre、Syncopation、Tempo（第一層「可核對」）。"),
                ("③ 練習 B：小組討論 · 10 分鐘 · 小組", "你們教會唱的《平安夜》是快一點還是慢一點？誰決定速度？", "我們的討論記錄……"),
                ("④ 練習 C：備課 · 20 分鐘 · 教者", "設計一個 15 分鐘活動：用同一首詩的兩種速度，讓學員比較感受。結尾說明：速度沒有唯一的對錯。"),
                '<a href="A01-4-intervals.html">打開 A01.4 音程 →</a>',
                [("維基說「拍」是什麼？", "音樂時間的基本單位，即脈搏。"),
                 ("速度用什麼單位量度？", "每分鐘拍數（bpm）。"),
                 ("Gruber 的《平安夜》原曲是幾拍？", "6/8 拍。"),
                 ("切分是什麼？", "把重音放在平常不會出現的位置。")],
                [("A01-4-intervals.html", "同門 · 下一科", "A01.4 音程", "音與音的距離"),
                 ("A01-6-musical-form.html", "同門 · 延伸", "A01.6 曲式", "一首曲的結構"),
                 ("D01-4-song-leading.html", "跨門 · 教會", "D01.4 領詩", "速度由誰帶")] + STD_NEXT_TAIL)
    pairs = [("反覆出現的重音型態", "節拍"), ("音樂時間的基本單位", "拍"),
             ("對正常節奏的打斷，重音放在平常不會出現的位置", "切分"), ("以每分鐘拍數量度的快慢", "速度"),
             ("維基說，Gruber 的《平安夜》原曲屬哪種舞曲節奏？", "西西里舞曲")]
    opts = ["節拍", "拍", "切分", "速度", "西西里舞曲"]
    return finish(p, s1, s2, s3, s4, s5, s6, pairs, opts)
