# -*- coding: utf-8 -*-
from pagekit import *

FILE = "A01-2-music-theory.html"

L_MT = W("英維基 Music theory", "Music_theory")
L_KEY = W("英維基 Key (music)", "Key_(music)")
L_SCALE = W("英維基 Scale (music)", "Scale_(music)")
L_TIME = W("英維基 Time signature", "Time_signature")
L_PENTA = W("英維基 Pentatonic scale", "Pentatonic_scale")
L_TUNE = W("英維基 Hymn tune", "Hymn_tune")
L_HHH = W("英維基 Holy, Holy, Holy! Lord God Almighty!", "Holy,_Holy,_Holy!_Lord_God_Almighty!")
L_AG = W("英維基 Amazing Grace", "Amazing_Grace")
B_EPH5 = bib("弗 5:19", "Ephesians 5:19")


def build():
    p = dict(code="A01.2", door="MUSIC", zh="樂理", en="Music Theory", type_label="MUSIC 音樂技術型",
             lens_badge="看法 04 音樂 · 05 曲調", route_badge="站內路線：音樂技術（待編號）")
    p["lead"] = ("樂理不是要你背一大堆術語，而是幫你知道一首歌為什麼「聽起來像這樣」。這一科只講五樣：調、音階、拍號、轉調、五聲音階。"
                 "每一樣都配上站內的聖詩，讓你在唱的時候就能認出它們。")
    hook = "我們唱「聖哉三一」的時候，手上的譜常常比原曲低一個全音：英維基說，它的原調是 E 大調，但詩本裡常常降低一調來配合會眾。"
    p["opening"] = opening(
        hook,
        '<blockquote>Holy, Holy, Holy! Lord God Almighty!<br>Early in the morning our song shall rise to Thee;<br>Holy, Holy, Holy! Merciful and Mighty!<br>God in three Persons, blessed Trinity!</blockquote>'
        '<p class="zh-t">Reginald Heber 的詞（公有領域）第一節。站內詩頁題為「聖哉三一」。</p>',
        '<p style="margin:0 0 6px">%s %s Holy Holy Holy（Andrew Remillard；2:09）</p>'
        '<p class="zh-t">聽一聽：旋律多是同音反覆、少有大跳，像誦唱（維基的描述）。</p>'
        '<div class="player" data-player></div>' % (yt_btn("cGg7MGYt8GQ"), med("YouTube", yt_url("cGg7MGYt8GQ"))),
        '<blockquote>用詩章、頌詞、靈歌彼此對說，口唱心和地讚美主。<br>—— 弗 5:19（和合本）</blockquote>' + B_EPH5,
        '<span class="pending">名人引文待補</span>'
        '<blockquote>The first refers to the "rudiments" needed to understand music notation such as key signatures, time signatures, and rhythmic notation.</blockquote>'
        '<p class="zh-t"><b>這是維基對「樂理」其中一個意思的描述，不是名人金句。</b>意譯：樂理的第一個意思，是看懂記譜所需的基本功，例如調號、拍號和節奏記號。</p>' + L_MT)

    neighbors = [
        dict(label="A01.1 讀譜", sub="先看懂譜面", href="A01-1-score-reading.html"),
        dict(label="A01.3 節奏", sub="拍子與時值", href="A01-3-rhythm.html"),
        dict(label="A01.4 音程", sub="音與音的距離", href="A01-4-intervals.html"),
        dict(label="A01.5 和聲", sub="多聲部怎麼疊", href="A01-5-harmony.html"),
        dict(label="B01.4 押韻與格律", sub="詞的格律", href="B01-4-rhyme-meter.html"),
        dict(label="A05.1 旋律與和聲寫作", sub="自己寫曲", href="A05-1-melody-harmony-writing.html"),
    ]
    intro = ('<p><strong>樂理（Music Theory）</strong>這一科問的是：聖詩的曲調是用什麼規則排出來的？維基說樂理有三個意思：看懂記譜的基本功、歷代學者對音樂的看法、以及找出音樂的一般原理。'
             '本科只取第一個：<b>讀懂曲調背後最基本的五樣</b>。<b>和聲、曲式與作曲</b>分別見 A01.5、A01.6、A05.1。</p>')
    three = [
        ("為什麼要學", "知道曲調的規則，才能幫會眾選合適的調、換合適的曲，也才能和別人談論一首歌。"),
        ("學完你能做什麼", "能說出調和音階的分別；能看出拍號；能解釋為什麼詩本常把調降低；能認出五聲音階。"),
        ("這科不做什麼", "不教作曲、不教和聲；不要求你識譜很快；不討論各派音樂理論的爭論。"),
    ]
    who = [("小白", "先看開場的《聖哉三一》，再看 3.2 的五個詞。"),
           ("教者", "教人認調時，用 3.2 的表加上 NICAEA 這個例子。"),
           ("學者", "想查來源，請看第 5 段的證據三層與資料清單。")]
    s1 = std_s1("d1", "A01.2", "樂理", "你在這裡 · 曲調的規則", neighbors, DOORS["MUSIC"]["c"],
                "樂理在音樂門的起點：前面是讀譜（A01.1），後面是節奏、音程、和聲。方塊都可以點。", intro, three, who)

    f2 = flow(steps4(("找中心音", "調：曲子停在哪裡"), ("排音階", "一排高低的音"), ("數拍子", "拍號：每小節幾拍"), ("配會眾", "必要時轉調")), "#0d9488")
    s2 = f2 + "\n" + callout("小提醒：", "調的高低不影響詞意，只影響會眾唱不唱得到；調太高，後排的人會停唱。", "warn")

    t = tree("樂理", [
        ("調與音階", ["調", "音階", "五聲音階"]),
        ("拍子", ["拍號", "簡單拍", "複合拍"]),
        ("轉調", ["降調", "升調", "配會眾"]),
    ])
    r31 = [
        ["樂理<div class=\"en-s\">Music theory</div>", "看懂記譜的基本功", "弗 5:19", "—", evc(1, [L_MT, B_EPH5])],
        ["調<div class=\"en-s\">Key</div>", "曲子穩定的中心音與大小調", "—", "聖哉三一", evc(1, [L_KEY, L_HHH])],
        ["音階<div class=\"en-s\">Scale</div>", "從一個音到它的八度的一串音", "—", "—", evc(1, [L_SCALE])],
        ["拍號<div class=\"en-s\">Time signature</div>", "每小節放幾拍", "—", "—", evc(1, [L_TIME])],
        ["五聲音階<div class=\"en-s\">Pentatonic</div>", "每八度只有五個音", "—", "—", evc(1, [L_PENTA])],
        ["曲調<div class=\"en-s\">Hymn tune</div>", "配詩詞的旋律", "—", "奇異恩典", evc(1, [L_TUNE, L_AG])],
    ]
    r32 = [
        ["調<div class=\"en-s\">Key</div>", "維基：調有兩個成分，主音與大小調", "—", "聖哉三一", evc(1, [L_KEY], "可核對")],
        ["音階<div class=\"en-s\">Scale</div>", "維基：音階來自拉丁文 scala，意思是梯子", "—", "—", evc(1, [L_SCALE], "可核對")],
        ["拍號<div class=\"en-s\">Time signature</div>", "維基：簡單拍如 2/4、3/4、4/4；複合拍如 6/8、9/8、12/8", "—", "—", evc(1, [L_TIME], "可核對")],
        ["轉調<div class=\"en-s\">Transposition</div>", "維基：NICAEA 原是 E 大調，詩本常降低一個全音", "—", "聖哉三一", evc(1, [L_HHH], "可核對")],
        ["五聲音階<div class=\"en-s\">Pentatonic scale</div>", "維基：每八度五個音，許多古文明各自發展出來", "—", "—", evc(1, [L_PENTA], "可核對")],
        ["曲調與格律<div class=\"en-s\">Tune and metre</div>", "維基：長格律（L.M.）的詩可配任何 L.M. 曲調", "—", "—", evc(1, [L_TUNE], "可核對")],
    ]
    sub32 = sub("3.2 聖詩樂理五詞（MUSIC 音樂技術型）",
                "<p>下表取自英維基對各條目的描述；<b>不是完整的樂理，只是讀聖詩最常用的幾個詞</b>。</p>"
                + table(["詞", "意思（維基）", "經文例", "本站詩例", "證據 · 查證連結"], r32)
                + callout("界線：", "音樂理論有不同的傳統與流派；這張表只列最基本、各派共通的說法。", "warn"),
                block_tag="科型專屬 · MUSIC")
    p["s3"] = t + "\n" + table31(r31) + "\n" + sub32

    c1 = hymn_card("聖哉三一", "Holy, Holy, Holy! Lord God Almighty!", "hymn_most_0102", [
        ("詞", "Reginald Heber；1826 年死後出版（維基）"), ("曲", "NICAEA；John Bacchus Dykes，1861 年第一版 Hymns A&M"),
        ("調", "原曲 E 大調；詩本常降低一個全音（維基）"), ("旋律", "少大跳、多同音反覆，像誦唱（維基）")],
        vf("Dykes、E 大調、降低一個全音、旋律特色") + "：見 " + L_HHH,
        extra_note="看調：翻開詩本，看第一行譜號後面的升降記號與拍號；你的詩本可能與維基說的調不同。")
    c2 = hymn_card("奇異恩典", "Amazing Grace", "hymn_most_0121", [
        ("詞", "John Newton；1779 年 Olney Hymns 首次出版（維基）"), ("曲", "New Britain；1835 年 William Walker 在 Southern Harmony 配上（維基）"),
        ("來源", "New Britain 是兩個曲調 Gallaher 與 St. Mary 的混合（維基）"), ("備註", "同一首詞，曾配過不同曲調；曲調與詞可以分開")],
        vf("Olney Hymns 1779、Walker 1835、Gallaher 與 St. Mary") + "：見 " + L_AG + " " + L_TUNE,
        extra_note="這首詞與曲在歷史上不是一直綁在一起；這正是「詞與曲分開」的例子。")
    r41 = [
        ["聖哉三一（0102）", "同一首曲，有不同的調：原調與降調版", "英維基 Holy, Holy, Holy!", evc(1, [L_HHH])],
        ["奇異恩典（0121）", "同一首詞，曲調 New Britain 是後來配上的", "英維基 Amazing Grace", evc(1, [L_AG])],
        ["頌讚三一神（0146）", "L.M. 格律；可配任何 L.M. 曲調", "英維基 Hymn tune", evc(1, [L_TUNE])],
    ]
    sub41 = sub("4.1 站內三首：樂理在哪裡聽得到", table(["聖詩", "樂理上的看點", "備註", "證據 · 查證連結"], r41))
    sub42 = sub("4.2 三個觀察重點", """<ol>
<li><strong>調可以換，詞意不變。</strong>維基說 NICAEA 原是 E 大調，詩本常降低一個全音。<span class="ev l1">可核對</span></li>
<li><strong>詞與曲可以分開。</strong>維基說，同一首詞曾配過不同曲調；同一個格律的詩也可以換曲。<span class="ev l1">可核對</span></li>
<li><strong>理論是為了方便唱。</strong>選調、換調，目的是讓會眾唱得到。<span class="ev l2">詮釋</span></li>
</ol>""")
    f4 = flow(steps4(("看調號", "譜號後的升降記號"), ("看拍號", "每小節幾拍"), ("試音階", "從主音唱上去"), ("試轉調", "配會眾的音域")), "#0d9488")
    p["s4"] = f4 + "\n" + c1 + "\n" + c2 + "\n" + sub41 + "\n" + sub42

    s5 = std_s5(
        "樂理、調、音階、拍號、五聲音階、聖詩曲調、Holy Holy Holy、Amazing Grace（英維基）；弗 5:19（和合本）。",
        "「調可以換」「詞與曲可分開」等教學排序；站內詩例與樂理概念的對應。",
        "各派樂理的差異；中文聖詩的調式；五聲音階與華人詩歌的關係；各詩本實際採用的調。",
        ['<a href="A01-1-score-reading.html">A01.1 讀譜（站內）</a>', '<a href="A01-3-rhythm.html">A01.3 節奏（站內）</a>',
         '<a href="A01-5-harmony.html">A01.5 和聲（站內）</a>', '<a href="../prisms/prism_04_music.html">十五看法 · 04 音樂（站內）</a>',
         '<a href="../prisms/prism_05_tune.html">十五看法 · 05 曲調（站內）</a>', '<a href="../yt_library.html">聖詩影音庫（站內）</a>'],
        [wiki_li("Music theory", "Music_theory", OK), wiki_li("Key (music)", "Key_(music)", OK), wiki_li("Scale (music)", "Scale_(music)", OK),
         wiki_li("Time signature", "Time_signature", OK), wiki_li("Pentatonic scale", "Pentatonic_scale", OK), wiki_li("Hymn tune", "Hymn_tune", OK),
         wiki_li("Holy, Holy, Holy! Lord God Almighty!", "Holy,_Holy,_Holy!_Lord_God_Almighty!", OK), wiki_li("Amazing Grace", "Amazing_Grace", OK),
         ext_li("BibleGateway 和合本：以弗所書 5 章", bg_url("Ephesians 5"))],
        [yt_btn("cGg7MGYt8GQ") + ' <a href="%s" target="_blank" rel="noopener">Holy Holy Holy（Andrew Remillard；2:09）</a> %s' % (yt_url("cGg7MGYt8GQ"), OK)],
        ["本科講義（PDF／投影片） %s" % ev(3, "待製作"), "樂理五詞小抄（可列印） %s" % ev(3, "待製作")],
        ["樂理 · Music theory", "調 · Key", "音階 · Scale", "拍號 · Time signature", "五聲音階 · Pentatonic", "轉調 · Transposition",
         "主音 · Tonic", "大調 · Major", "小調 · Minor", "曲調 · Hymn tune"],
        ["樂理有不同傳統與流派；本站只列基本、共通的說法。",
         "各詩本實際採用的調可能與維基不同；以你手上的詩本為準。",
         '<span class="pending">待核</span> 中文聖詩的調式；五聲音階與華人詩歌；各詩本的調。'])

    s6 = std_s6(steps4(("看", "練習 A：找調"), ("玩", "配對小遊戲"), ("說", "練習 B：討論"), ("備", "練習 C：備課")),
                ("① 練習 A：找調與拍號 · 5 分鐘 · 個人", "翻開你教會的詩本，選三首詩，寫下它們的調（升降記號）與拍號。再試著唱一唱每首的第一個音。",
                 "第一首……調……拍號……"),
                ("② 配對小遊戲：這句話說的是什麼？", "答案取自 3.2 與維基 Key (music)、Scale (music)、Time signature、Pentatonic scale（第一層「可核對」）。"),
                ("③ 練習 B：小組討論 · 10 分鐘 · 小組", "你們教會有沒有因為調太高而停唱的詩？可以降低一個全音嗎？誰來決定？", "我們的討論記錄……"),
                ("④ 練習 C：備課 · 20 分鐘 · 教者", "設計一堂 15 分鐘的「認調」小課：用《聖哉三一》讓學員看原調與降調的譜，再一起唱兩個版本，比較哪個容易唱。"),
                '<a href="A01-3-rhythm.html">打開 A01.3 節奏 →</a>',
                [("調有哪兩個成分？", "主音與大小調（維基）。"),
                 ("音階這個詞原來是什麼意思？", "拉丁文 scala，意思是梯子（維基）。"),
                 ("NICAEA 原是什麼調？", "E 大調；詩本常降低一個全音（維基）。"),
                 ("為什麼要轉調？", "讓會眾唱得到；詞意不變。")],
                [("A01-3-rhythm.html", "同門 · 下一科", "A01.3 節奏", "拍子與時值"),
                 ("A01-1-score-reading.html", "同門 · 回看", "A01.1 讀譜", "先看懂譜面"),
                 ("B01-4-rhyme-meter.html", "跨門 · 文字", "B01.4 押韻與格律", "詞的格律")] + STD_NEXT_TAIL)
    pairs = [("曲子穩定的中心音與大小調的組合", "調"), ("從一個音到它的八度的一串音，像梯子", "音階"),
             ("寫在譜上、說明每小節放幾拍的記號", "拍號"), ("把整首歌升高或降低一個調", "轉調"),
             ("每八度只有五個音的音階", "五聲音階")]
    opts = ["調", "音階", "拍號", "轉調", "五聲音階"]
    return finish(p, s1, s2, p["s3"], p["s4"], s5, s6, pairs, opts)
