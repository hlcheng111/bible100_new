# -*- coding: utf-8 -*-
from pagekit import *

FILE = "C03-1-creeds.html"

L_CREED = W("英維基 Creed", "Creed")
L_NICENE = W("英維基 Nicene Creed", "Nicene_Creed")
L_APOST = W("英維基 Apostles' Creed", "Apostles'_Creed")
L_GLORIA = W("英維基 Gloria Patri", "Gloria_Patri")
L_TRINSUN = W("英維基 Trinity Sunday", "Trinity_Sunday")
L_HHH = W("英維基 Holy, Holy, Holy! Lord God Almighty", "Holy,_Holy,_Holy!_Lord_God_Almighty")
L_CTAK = W("英維基 Come, Thou Almighty King", "Come,_Thou_Almighty_King")
L_HAM = W("英維基 Hymns Ancient and Modern", "Hymns_Ancient_and_Modern")
COS_URL = "https://music.churchofscotland.org.uk/hymn/111-holy-holy-holy-lord-god-almighty"
L_COS = web("蘇格蘭教會詩歌網：Holy, holy, holy（曲名說明）", COS_URL)
B_DEUT = bib("申 6:4", "Deuteronomy 6:4")
B_1COR = bib("林前 15:3-4", "1 Corinthians 15:3-4")
B_ROM = bib("羅 10:9", "Romans 10:9")
B_MATT = bib("太 28:19", "Matthew 28:19")
B_REV = bib("啟 4:8", "Revelation 4:8")


def build():
    p = dict(code="C03.1", door="THEO", zh="信經", en="Creeds", type_label="THEO 信仰釋經型",
             lens_badge="看法 02 神學 · 08 禮儀", route_badge="站內路線：教義與詩歌（待編號）")
    p["lead"] = ("信經是教會把信仰濃縮成幾句話的宣告，可以一起說、一起背。聖詩常在歌中唱出同樣的信仰——"
                 "例如《聖哉三一》唱三位一體，《榮耀都歸與聖父》（Gloria Patri）直接頌讚父、子、聖靈。"
                 "這一科教你認識使徒信經與尼西亞信經的來歷，再看聖詩怎樣把信經的內容唱出來。")
    hook = "我們唱「聖哉、聖哉、聖哉」的時候，曲調的名字叫 NICAEA——據蘇格蘭教會詩歌網站說明，這名字取自 325 年的尼西亞大公會議，也就是尼西亞信經誕生的地方。"
    p["opening"] = opening(
        hook,
        '<blockquote>Holy, Holy, Holy! Lord God Almighty!<br>Early in the morning our song shall rise to Thee;<br>'
        'Holy, Holy, Holy! merciful and mighty!<br>God in three Persons, blessed Trinity!</blockquote>'
        '<p class="zh-t">Reginald Heber 1826（公有領域）第一節；影片描述欄所載文本。站內詩頁題為「聖哉三一」。</p>',
        '<p style="margin:0 0 6px">%s %s Holy, Holy, Holy! Lord God Almighty!（NICAEA；Andrew Remillard，2:09）</p>'
        '<p class="zh-t">先聽一次，留意歌詞最後一行「God in three Persons, blessed Trinity」——這就是信經所說的三位一體。</p>'
        '<div class="player" data-player></div>' % (yt_btn("cGg7MGYt8GQ"), med("YouTube", yt_url("cGg7MGYt8GQ"))),
        '<blockquote>我當日所領受又傳給你們的：第一，就是基督照聖經所說，為我們的罪死了，而且埋葬了；又照聖經所說，第三天復活了。<br>—— 林前 15:3-4（和合本）</blockquote>' + B_1COR
        + '<p class="zh-t">請把這段和使徒信經比一比，看看哪些字句重疊。</p>',
        '<blockquote>你若口裡認耶穌為主，心裡信神叫他從死裡復活，就必得救。<br>—— 羅 10:9（和合本）</blockquote>' + B_ROM
        + '<p class="zh-t">英維基 Creed 條目說，基督教最早的信經是「Jesus is Lord」（耶穌是主），出自保羅的書信。這是<b>維基描述</b>，不是名人金句。</p>' + L_CREED)

    neighbors = [
        dict(label="C03.2 教義史", sub="信經怎樣形成", href="C03-2-history-of-doctrine.html"),
        dict(label="C03.3 詩與教義對話", sub="聖詩唱教義", href="C03-3-hymn-doctrine-dialogue.html"),
        dict(label="C02.1 神論", sub="一位神", href="C02-1-doctrine-of-god.html"),
        dict(label="C02.2 基督論", sub="耶穌是主", href="C02-2-christology.html"),
        dict(label="C01.6 經文互涉", sub="信經與經文", href="C01-6-intertextuality.html"),
        dict(label="D01.1 崇拜程序", sub="信經在崇拜", href="D01-1-order-of-worship-liturgy.html"),
    ]
    intro = ('<p><strong>信經（Creed）</strong>，維基說，是「一個群體共同信仰的陳述，歸納其核心教義」。'
             '基督教常用三篇：尼西亞-君士坦丁堡信經、使徒信經、亞他那修信經；但<b>有些教會不使用這些信經</b>。'
             '本科只看三件事：<b>兩篇信經的來歷、聖詩怎樣唱出信經的內容、怎樣帶會眾認識信經</b>。'
             '各教派怎樣理解與使用信經，<b>本站只報導，不裁決</b>。</p>')
    three = [
        ("為什麼要學", "唱聖詩時，我們常常在唱信經的內容而不自知。懂信經，就明白很多聖詩為什麼這樣寫。"),
        ("學完你能做什麼", "能說出尼西亞與使徒兩篇信經的大約來歷；能指出站內詩例的哪一句對應信經；能帶一個 10 分鐘的小活動。"),
        ("這科不做什麼", "不逐條解釋教義（見 C03.2、C02）；不比較各教派的信經立場；不寫整篇信經全文。"),
    ]
    who = [("小白", "先聽開場《聖哉三一》，看第 2 段的時間線。"),
           ("教者", "備課要講信經時，用 3.2 的信經對照表。"),
           ("學者", "想查來源，請看第 5 段的證據三層與資料清單。")]
    s1 = std_s1("d1", "C03.1", "信經", "你在這裡 · 信仰的簡短宣告", neighbors, DOORS["THEO"]["c"],
                "信經在信仰門的教義一側：先認識信經（C03.1），再看教義史（C03.2），最後看詩與教義怎樣對話（C03.3）。方塊都可以點。", intro, three, who)

    tl = timeline_svg("信經與相關聖詩時間線",
                      "一條橫線上有七個點：保羅書信的耶穌是主、四世紀古羅馬信條、325 尼西亞、381 君士坦丁堡、390 米蘭會議信函首次提到使徒信經、1826 Heber 的詩、1861 Hymns Ancient and Modern。",
                      [("新約時期", "「耶穌是主」", "Jesus is Lord", "#be185d"), ("4 世紀", "古羅馬信條", "Old Roman Symbol", "#6d28d9"),
                       ("325", "尼西亞會議", "Nicaea", "#0e7490"), ("381", "君士坦丁堡", "Constantinople", "#c2410c"),
                       ("390", "「使徒信經」一詞", "Synod of Milan", "#15803d"), ("1826", "Heber 的詩出版", "Holy Holy Holy", "#b45309"),
                       ("1861", "配 NICAEA 曲", "Hymns A&amp;M", "#3b4ba8")],
                      "年份取自維基與蘇格蘭教會詩歌網；時間線只是教學排序")
    s2 = figure(tl, "<b>圖 A · 時間線：</b>「Jesus is Lord」取自維基 Creed；325 與 381 取自維基 Nicene Creed；古羅馬信條與 390 年取自維基 Apostles' Creed；"
                    "1826 與 1861 取自維基 Holy, Holy, Holy。") + "\n" + flow(
        steps4(("宣告", "一句話或幾句話"), ("共同說", "會眾一起說或唱"), ("對照經文", "每句找出處"), ("聖詩回應", "歌裡的同一個信仰")), "#3b4ba8")
    s2 += callout("小提醒：", "維基說，使徒信經「沒有明說耶穌與聖靈的神性」，所以中世紀拉丁傳統才以為它比尼西亞信經更早；但各教派怎樣理解這點，不同。", "warn")

    t = tree("信經", [
        ("兩篇主要", ["使徒信經", "尼西亞信經", "（亞他那修信經）"]),
        ("用在哪裡", ["崇拜", "洗禮與教導", "聖詩與頌讚"]),
        ("相關聖詩", ["三一頌讚", "Gloria Patri", "信經改寫的詩"]),
    ])
    r31 = [
        ["信經是什麼<div class=\"en-s\">What is a creed</div>", "為什麼教會需要信經", "申 6:4", "—", evc(1, [L_CREED, B_DEUT])],
        ["最早的信仰宣告<div class=\"en-s\">Earliest confession</div>", "「耶穌是主」從哪裡來", "羅 10:9", "—", evc(1, [L_CREED, B_ROM])],
        ["尼西亞信經<div class=\"en-s\">Nicene Creed</div>", "325 與 381 年發生了什麼", "—", "聖哉三一", evc(1, [L_NICENE])],
        ["使徒信經<div class=\"en-s\">Apostles' Creed</div>", "為什麼叫「使徒」信經", "林前 15:3-4", "—", evc(1, [L_APOST, B_1COR])],
        ["三一頌讚<div class=\"en-s\">Trinitarian doxology</div>", "怎樣用歌唱出父子聖靈", "太 28:19", "榮耀都歸與聖父", evc(1, [L_GLORIA, B_MATT])],
        ["三一主日<div class=\"en-s\">Trinity Sunday</div>", "哪一天紀念三位一體", "啟 4:8", "聖哉三一", evc(1, [L_TRINSUN, B_REV])],
    ]
    r32 = [
        ["使徒信經<div class=\"en-s\">Apostles' Creed</div>", "可能由四世紀古羅馬信條發展而來；西方拉丁禮自 8 世紀使用；390 年米蘭會議信函首次提到名稱", "林前 15:3-4", "—", evc(1, [L_APOST], "可核對")],
        ["尼西亞信經<div class=\"en-s\">Nicene Creed</div>", "原版 325 年尼西亞會議通過；381 年君士坦丁堡會議修訂（傳統看法）；又稱尼西亞-君士坦丁堡信經", "—", "聖哉三一", evc(1, [L_NICENE], "可核對")],
        ["亞他那修信經<div class=\"en-s\">Athanasian Creed</div>", "維基列為三篇常用信經之一；本站未逐條核對", "—", "—", ev(3, "待查證")],
        ["Gloria Patri<div class=\"en-s\">Minor Doxology</div>", "短的三一頌讚；維基說，這種並列三位的頌讚在尼西亞傳統中成為通行", "太 28:19", "榮耀都歸與聖父", evc(1, [L_GLORIA], "可核對")],
    ]
    sub32 = sub("3.2 信經對照表（THEO 信仰釋經型）",
                "<p>本表只列「來歷」，不比較條文。各教派怎樣理解信經的權威，<b>看法不同，本站不裁決</b>。</p>"
                + table(["信經／頌讚", "來歷（維基）", "經文例", "本站詩例", "證據 · 查證連結"], r32)
                + callout("界線：", "有些基督教群體不使用任何信經（維基也這樣說）；華人教會使用信經的情況，本科未逐一調查。", "warn"),
                block_tag="科型專屬 · THEO")
    p["s3"] = t + "\n" + table31(r31) + "\n" + sub32

    c1 = hymn_card("聖哉三一", "Holy, Holy, Holy! Lord God Almighty", "hymn_most_0102", [
        ("詞", "Reginald Heber；1826 年死後出版"), ("曲", "NICAEA；John Bacchus Dykes；1861 Hymns Ancient and Modern"),
        ("經文", "維基說是啟 4:1-11 的改寫；用於三一主日"), ("備註", "曲名由來：蘇格蘭教會詩歌網說取自 325 年尼西亞會議")],
        vf("詞曲作者、年份、三一主日用途") + "：見 " + L_HHH + " " + L_COS,
        extra_note="維基稱 Heber 想用這首詩爭取教會接納聖詩；當時英國國教當局只認可韻文詩篇。詩的最後一行唱「三位一體」，與尼西亞信經的重點相連。")
    c2 = hymn_card("三一來臨歌（求大君王來臨）", "Come, Thou Almighty King", "hymn_most_0099", [
        ("詞", "作者不詳；十九世紀有人歸於 Charles Wesley，維基說現代詩本多標為匿名"), ("曲", "ITALIAN HYMN；Felice Giardini；1769 刊於 Madan 曲集"),
        ("首刊", "1757 年 Whitefield 詩集的活頁，標題 An Hymn to the Trinity"), ("格律", "6.6.4.6.6.6.4")],
        vf("首刊年份、作者爭議、曲調來歷") + "：見 " + L_CTAK,
        extra_note="維基說這首詩原是配英國皇室頌歌的曲調而寫，後來才改配 ITALIAN HYMN；作者歸屬只有推測。")
    r41 = [
        ["聖哉三一", "最後一行「God in three Persons, blessed Trinity」", "維基 Holy Holy Holy；影片描述", evc(1, [L_HHH])],
        ["三一來臨歌", "首刊標題就叫「向三位一體的詩」", "維基 Come, Thou Almighty King", evc(1, [L_CTAK])],
        ["榮耀都歸與聖父（站內 0145）", "向父、子、聖靈並列頌讚", "維基 Gloria Patri", evc(1, [L_GLORIA])],
    ]
    sub41 = sub("4.1 站內三首，怎樣唱信經", table(["聖詩", "對應信經的哪一點", "備註", "證據 · 查證連結"], r41))
    sub42 = sub("4.2 三個觀察重點", """<ol>
<li><strong>信經先於許多聖詩。</strong>尼西亞信經 325 年成形；Heber 的詩 1826 年才出版。<span class="ev l1">可核對</span></li>
<li><strong>聖詩常用「三位並列」的唱法。</strong>Gloria Patri 就是把父、子、聖靈並列頌讚；維基說這種頌讚在尼西亞傳統中成為通行。<span class="ev l1">可核對</span></li>
<li><strong>同一個信仰，可以用說的，也可以用唱的。</strong>會眾一起說，是信經；一起唱，是聖詩。<span class="ev l2">詮釋</span></li>
</ol>""")
    f4 = flow(steps4(("信經一句", "God in three Persons"), ("對照經文", "太 28:19"), ("聖詩一行", "聖哉三一"), ("會眾唱", "三位一體")), "#3b4ba8")
    p["s4"] = f4 + "\n" + c1 + "\n" + c2 + "\n" + sub41 + "\n" + sub42

    s5 = std_s5(
        "信經定義與「Jesus is Lord」、尼西亞信經 325/381、使徒信經來歷與 390 年首見、Gloria Patri、三一主日（英維基）；Holy, Holy, Holy 與 Come, Thou Almighty King 的詞曲資料（英維基；蘇格蘭教會詩歌網）；申 6:4、林前 15:3-4、羅 10:9（和合本）。",
        "「信經先於聖詩」「說的與唱的」等教學排序；每首站內詩例與信經的對應。",
        "各教派對信經權威的立場；亞他那修信經的內容；華人教會使用信經的情況；尼西亞信經 381 年修訂的學術爭論。",
        ['<a href="C03-2-history-of-doctrine.html">C03.2 教義史（站內）</a>', '<a href="C03-3-hymn-doctrine-dialogue.html">C03.3 詩與教義對話（站內）</a>',
         '<a href="../prisms/prism_02_theology.html">十五看法 · 02 神學（站內）</a>', '<a href="../prisms/prism_08_liturgy.html">十五看法 · 08 禮儀（站內）</a>',
         '<a href="../yt_library.html">聖詩影音庫（站內）</a>'],
        [wiki_li("Creed", "Creed", OK), wiki_li("Nicene Creed", "Nicene_Creed", OK), wiki_li("Apostles' Creed", "Apostles'_Creed", OK),
         wiki_li("Gloria Patri", "Gloria_Patri", OK), wiki_li("Trinity Sunday", "Trinity_Sunday", OK),
         wiki_li("Holy, Holy, Holy! Lord God Almighty", "Holy,_Holy,_Holy!_Lord_God_Almighty", OK),
         wiki_li("Come, Thou Almighty King", "Come,_Thou_Almighty_King", OK), wiki_li("Hymns Ancient and Modern", "Hymns_Ancient_and_Modern", OK),
         ext_li("蘇格蘭教會詩歌網：Holy, holy, holy", COS_URL),
         ext_li("BibleGateway 和合本：哥林多前書 15 章", bg_url("1 Corinthians 15"))],
        [yt_btn("cGg7MGYt8GQ") + ' <a href="%s" target="_blank" rel="noopener">Holy, Holy, Holy! Lord God Almighty! (Nicaea)（Andrew Remillard；2:09）</a> %s' % (yt_url("cGg7MGYt8GQ"), OK),
         yt_btn("fH6tbslLEaE") + ' <a href="%s" target="_blank" rel="noopener">Holy, Holy, Holy! Lord God Almighty (with lyrics)（Neil &amp; Lisa Music Ministry；4:16）</a> %s' % (yt_url("fH6tbslLEaE"), OK)],
        ["本科講義（PDF／投影片） %s" % ev(3, "待製作"), "兩篇信經對照卡（可列印） %s" % ev(3, "待製作")],
        ["信經 · Creed", "使徒信經 · Apostles' Creed", "尼西亞信經 · Nicene Creed", "三位一體 · Trinity", "頌讚 · Doxology",
         "三一主日 · Trinity Sunday", "大公會議 · Ecumenical council", "古羅馬信條 · Old Roman Symbol", "亞他那修信經 · Athanasian Creed", "三一頌 · Gloria Patri"],
        ["信經的使用與權威，各教派不同；本站只報導，不裁決。",
         "維基說使徒信經與尼西亞信經的神學重點不同；本站未逐條比較。",
         '<span class="pending">待核</span> 亞他那修信經內容；華人教會使用信經的情況；各詩本對 NICAEA 曲名由來的說明。'])

    s6 = std_s6(steps4(("看", "練習 A：找對應"), ("玩", "配對小遊戲"), ("說", "練習 B：討論"), ("備", "練習 C：備課")),
                ("① 練習 A：詩裡的信經 · 5 分鐘 · 個人", "選一首你熟悉的聖詩，問：它有哪一句像在說「我信……」？它說的是聖父、聖子，還是聖靈？再問：這一句可以對照哪一節經文？",
                 "我選的詩是……我找到的一句是……它對應的經文是……"),
                ("② 配對小遊戲：這句話說的是什麼？", "答案取自 3.2 與維基 Creed、Nicene Creed、Apostles' Creed（第一層「可核對」）。"),
                ("③ 練習 B：小組討論 · 10 分鐘 · 小組", "你們教會崇拜時會一起說信經嗎？還是只唱聖詩？你覺得「說」和「唱」，哪一種更能記住信仰？", "我們的討論記錄……"),
                ("④ 練習 C：備課 · 20 分鐘 · 教者", "設計 10 分鐘的「同一個信仰、兩種呈現」活動：先讓學員默讀使徒信經一小段，再唱《聖哉三一》第一節，問：兩者說的是同一件事嗎？"),
                '<a href="C03-2-history-of-doctrine.html">打開 C03.2 教義史 →</a>',
                [("信經最早的形式是什麼？", "「耶穌是主」，出自保羅書信（維基 Creed）。"),
                 ("尼西亞信經哪一年修訂？", "381 年，君士坦丁堡會議（傳統看法）。"),
                 ("「使徒信經」這名稱最早見於哪裡？", "米蘭會議 390 年信函（維基）。"),
                 ("信經的權威怎樣答？", "各教派看法不同；本站只報導，不裁決。")],
                [("C03-2-history-of-doctrine.html", "同門 · 下一科", "C03.2 教義史", "信經怎樣形成"),
                 ("C03-3-hymn-doctrine-dialogue.html", "同門 · 對話", "C03.3 詩與教義對話", "聖詩唱教義"),
                 ("C02-1-doctrine-of-god.html", "同門 · 回看", "C02.1 神論", "一位神")] + STD_NEXT_TAIL)
    pairs = [("一個群體共同信仰的簡短陳述", "信經"), ("325 年通過、381 年修訂", "尼西亞信經"),
             ("源自四世紀古羅馬信條，西方教會常用", "使徒信經"), ("向父、子、聖靈並列頌讚的短詩", "Gloria Patri"),
             ("五旬節後第一個主日，紀念三位一體", "三一主日")]
    opts = ["信經", "尼西亞信經", "使徒信經", "Gloria Patri", "三一主日"]
    return finish(p, s1, s2, p["s3"], p["s4"], s5, s6, pairs, opts)
