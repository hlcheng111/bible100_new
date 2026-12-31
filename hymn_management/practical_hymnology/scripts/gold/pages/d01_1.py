# -*- coding: utf-8 -*-
from pagekit import *

FILE = "D01-1-order-of-worship-liturgy.html"

L_LIT = W("英維基 Liturgy", "Liturgy")
L_GP = W("英維基 Gloria Patri", "Gloria_Patri")
L_DOX = W("英維基 Doxology", "Doxology")
B_LUKE = bib("路 2:14", "Luke 2:14")
B_MATT = bib("太 28:19", "Matthew 28:19")
B_1COR = bib("林前 14:40", "1 Corinthians 14:40")
YT_SEARCH = "https://www.youtube.com/results?search_query=Gloria+Patri+hymn"


def build():
    p = dict(code="D01.1", door="WORSHIP", zh="崇拜程序與禮儀", en="Order of Worship", type_label="WORSHIP 教會禮儀型",
             lens_badge="看法 08 禮儀 · 09 教會", route_badge="站內路線：主日崇拜（待編號）")
    p["lead"] = ("崇拜不是一串節目，而是一個有次序的回應：讚美、感謝、紀念、祈求、悔改。這一科用兩首短的頌榮詩，"
                 "看「次序」和「禮儀」怎樣在詩歌裡出現，也提醒你：各教會的次序不同，本頁不定標準。")
    hook = "我們唱「榮耀都歸與聖父」的時候，唱的是一首很短的頌榮：維基稱它為小頌榮（Gloria Patri），見於各種基督教禮儀。"
    p["opening"] = opening(
        hook,
        '<blockquote>Glory to the Father, and to the Son, and to the Holy Spirit,<br>Both now and ever, and unto the ages of ages. Amen.</blockquote>'
        '<p class="zh-t">英維基所載的英文版本（古代希臘文頌榮的現代譯文）。站內詩頁題為「榮耀都歸與聖父」。</p>',
        '<p style="margin:0 0 6px">%s <a href="%s" target="_blank" rel="noopener">到 YouTube 搜尋 Gloria Patri</a></p>'
        '<p class="zh-t"><span class="pending">影片待補</span>本站尚未挑選可核對的演唱版本；請搜尋後自行判斷。</p>' % (med("YouTube", YT_SEARCH), YT_SEARCH),
        '<blockquote>凡事都要規規矩矩的按著次序行。<br>—— 林前 14:40（和合本）</blockquote>' + B_1COR + ' ' + B_LUKE,
        '<span class="pending">名人引文待補</span>'
        '<blockquote>Liturgy is the customary public ritual of worship performed by a religious group.</blockquote>'
        '<p class="zh-t"><b>這是維基對「禮儀」的開場定義，不是名人金句。</b>意譯：禮儀是一個宗教團體慣常的公開敬拜儀式。</p>' + L_LIT)

    neighbors = [
        dict(label="D01.2 崇拜神學", sub="為什麼這樣敬拜", href="D01-2-theology-of-worship.html"),
        dict(label="D01.3 詩歌選擇", sub="選哪首詩", href="D01-3-song-selection.html"),
        dict(label="D01.4 領詩", sub="崇拜中帶唱", href="D01-4-song-leading.html"),
        dict(label="D01.5 會眾參與", sub="人人開口", href="D01-5-congregational-participation.html"),
        dict(label="D01.8 詩歌與禱告", sub="歌也是禱告", href="D01-8-hymns-prayer.html"),
        dict(label="D01.9 節期與教會年曆", sub="一年的節奏", href="D01-9-church-year-festivals.html"),
    ]
    intro = ('<p><strong>崇拜程序與禮儀（Order of Worship）</strong>這一科問的是：崇拜有哪些環節？詩歌放在哪裡？維基說禮儀是宗教團體慣常的公開敬拜儀式，'
             '是對神聖的共同回應：讚美、感謝、紀念、祈求、悔改。各教會的次序不同，本科不定標準，只幫你<b>看懂三件事：禮儀的意思、頌榮、詩歌的位置</b>。</p>')
    three = [
        ("為什麼要學", "知道每個環節的意思，才知道詩歌放在哪裡、為什麼放。"),
        ("學完你能做什麼", "能說出禮儀的意思；能分辨小頌榮與大頌榮；能指出你教會的詩歌在崇拜中的位置。"),
        ("這科不做什麼", "不規定崇拜的標準次序；不評價哪個宗派的禮儀對；不取代牧者或崇拜委員會。"),
    ]
    who = [("小白", "先看開場的小頌榮，再看 3.2。"),
           ("教者", "帶人認識崇拜時，用 4.1 的兩首頌榮詩。"),
           ("學者", "想查來源，請看第 5 段與英維基各條目。")]
    s1 = std_s1("d1", "D01.1", "崇拜程序與禮儀", "你在這裡 · 崇拜的次序", neighbors, DOORS["WORSHIP"]["c"],
                "崇拜程序在教會門的崇拜區起點：後面是崇拜神學、選詩、領詩。方塊都可以點。", intro, three, who)

    f2 = flow(steps4(("召集", "聚在一起"), ("回應", "讚美、感謝、悔改"), ("頌榮", "歸榮耀給神"), ("差遣", "回到生活")), "#0369a1")
    s2 = f2 + "\n" + callout("小提醒：", "上面四步是教學示意，不是標準崇拜次序；各教會與宗派的次序不同，請按你教會的傳統。", "warn")

    t = tree("崇拜程序與禮儀", [
        ("禮儀", ["公開儀式", "共同回應", "次序"]),
        ("頌榮", ["小頌榮", "大頌榮", "三一頌榮"]),
        ("詩歌", ["榮耀都歸與聖父", "頌讚三一神", "位置"]),
    ])
    r31 = [
        ["禮儀<div class=\"en-s\">Liturgy</div>", "宗教團體慣常的公開敬拜儀式", "林前 14:40", "—", evc(1, [L_LIT, B_1COR])],
        ["字源<div class=\"en-s\">Leitourgia</div>", "希臘文「為人民的工作或服務」", "—", "—", evc(1, [L_LIT])],
        ["頌榮<div class=\"en-s\">Doxology</div>", "歸榮耀給神的短詩", "—", "頌讚三一神", evc(1, [L_DOX])],
        ["小頌榮<div class=\"en-s\">Gloria Patri</div>", "又稱 Lesser Doxology", "太 28:19", "榮耀都歸與聖父", evc(1, [L_GP, B_MATT])],
        ["大頌榮<div class=\"en-s\">Gloria in Excelsis Deo</div>", "以天使報信的話開頭", "路 2:14", "—", evc(1, [L_DOX, B_LUKE])],
        ["三一頌榮<div class=\"en-s\">Trinitarian doxology</div>", "向父、子、聖靈歸榮耀", "太 28:19", "頌讚三一神", evc(1, [L_DOX, B_MATT])],
    ]
    r32 = [
        ["禮儀<div class=\"en-s\">Liturgy</div>", "維基：宗教團體慣常的公開敬拜儀式；是對神聖的共同回應，包括讚美、感謝、紀念、祈求或悔改", "林前 14:40", "—", evc(1, [L_LIT, B_1COR], "可核對")],
        ["禮儀的字源<div class=\"en-s\">Etymology</div>", "維基：來自希臘文 leitourgia，意思是「為人民的工作或服務」", "—", "—", evc(1, [L_LIT], "可核對")],
        ["頌榮<div class=\"en-s\">Doxology</div>", "維基：向神讚美的短詩，常加在聖詠、詩篇與詩歌的結尾", "—", "頌讚三一神", evc(1, [L_DOX], "可核對")],
        ["小頌榮<div class=\"en-s\">Gloria Patri</div>", "維基：又稱 Minor Doxology 或 Lesser Doxology，用以區別大頌榮 Gloria in Excelsis", "—", "榮耀都歸與聖父", evc(1, [L_GP], "可核對")],
        ["大頌榮<div class=\"en-s\">Greater Doxology</div>", "維基：以路 2:14 天使向牧羊人報信的話開頭，後來加上其他詩節", "路 2:14", "—", evc(1, [L_DOX, B_LUKE], "可核對")],
        ["三一頌榮<div class=\"en-s\">Trinitarian doxology</div>", "維基：基督教傳統中，頌榮通常向三位一體的神；詩的最後一節常是頌榮", "太 28:19", "頌讚三一神", evc(1, [L_DOX, L_GP], "可核對")],
    ]
    sub32 = sub("3.2 崇拜與頌榮五詞（WORSHIP 教會禮儀型）",
                "<p>下表取自英維基對各條目的描述；<b>不是完整的禮儀學，只列讀聖詩最常用的幾個詞</b>。</p>"
                + table(["詞", "意思（維基）", "經文例", "本站詩例", "證據 · 查證連結"], r32)
                + callout("界線：", "各宗派的崇拜次序與禮儀不同；本表不定標準，也不取代教會的傳統。", "warn"),
                block_tag="科型專屬 · WORSHIP")
    s3 = t + "\n" + table31(r31) + "\n" + sub32

    c1 = hymn_card("榮耀都歸與聖父", "Gloria Patri", "hymn_most_0145", [
        ("名稱", "維基：Gloria Patri，又稱 Glory Be、Minor Doxology、Lesser Doxology"), ("根據", "維基：三一頌榮在尼西亞派基督教中成為通用，與太 28:19 的施洗公式相應"),
        ("曲", "站內詩庫標 GLORIA PATRI"), ("特色", "維基：希臘文、敘利亞文等有多種古版本")],
        vf("Minor Doxology、太 28:19、多種古版本") + "：見 " + L_GP,
        extra_note="維基：後半句偶有修改，有時兩半之間還插入其他詩句；你教會的版本請以自己的詩本為準。")
    c2 = hymn_card("頌讚三一神", "Praise God, from whom all blessings flow (Doxology)", "hymn_most_0146", [
        ("詞", "Thomas Ken；1674 年（維基）"), ("本是", "寫給 Winchester College 晨禱與晚禱用，兩首詩的末節（維基）"),
        ("後來", "這一節脫離原詩，單獨流傳（維基）"), ("曲", "站內詩庫標 NEW DOXOLOGY")],
        vf("Ken、1674、Winchester College") + "：見 " + L_DOX,
        extra_note="維基說頌榮常加在詩歌結尾；你可以看看你教會的詩集，哪些詩的最後一節是頌榮。")
    r41 = [
        ["榮耀都歸與聖父（0145）", "小頌榮：簡短的頌榮", "英維基 Gloria Patri", evc(1, [L_GP])],
        ["頌讚三一神（0146）", "Thomas Ken 的四句頌榮；原是晨晚禱詩的末節", "英維基 Doxology", evc(1, [L_DOX])],
        ["比較重點", "同是頌榮，一首來自古禱文，一首來自詩的末節", "站內比較", ev(2, "詮釋")],
    ]
    sub41 = sub("4.1 站內兩首：頌榮在崇拜裡", table(["聖詩", "禮儀上的看點", "備註", "證據 · 查證連結"], r41))
    sub42 = sub("4.2 三個觀察重點", """<ol>
<li><strong>頌榮常放在結尾。</strong>維基說頌榮常加在聖詠、詩篇與詩歌的結尾。<span class="ev l1">可核對</span></li>
<li><strong>同是頌榮，有大小之分。</strong>維基說 Gloria Patri 是小頌榮，Gloria in Excelsis 是大頌榮。<span class="ev l1">可核對</span></li>
<li><strong>你的教會把詩放在哪裡，是你的傳統。</strong>這是教學提醒，不是標準。<span class="ev l2">詮釋</span></li>
</ol>""")
    f4 = flow(steps4(("看次序", "你教會的程序單"), ("找頌榮", "哪裡有頌榮"), ("找詩", "詩放在哪裡"), ("問為何", "為什麼放這裡")), "#0369a1")
    s4 = f4 + "\n" + c1 + "\n" + c2 + "\n" + sub41 + "\n" + sub42

    s5 = std_s5(
        "Liturgy、Gloria Patri、Doxology（英維基）；路 2:14、太 28:19、林前 14:40（和合本）。",
        "「頌榮常放結尾」等教學觀察；詩例與禮儀概念的對應。",
        "各宗派的崇拜次序；華人教會的崇拜流程；中文詩本中頌榮的位置與版本。",
        ['<a href="D01-2-theology-of-worship.html">D01.2 崇拜神學（站內）</a>', '<a href="D01-3-song-selection.html">D01.3 詩歌選擇（站內）</a>',
         '<a href="D01-9-church-year-festivals.html">D01.9 節期與教會年曆（站內）</a>', '<a href="../prisms/prism_08_liturgy.html">十五看法 · 08 禮儀（站內）</a>',
         '<a href="../prisms/prism_09_church.html">十五看法 · 09 教會（站內）</a>', '<a href="../yt_library.html">聖詩影音庫（站內）</a>'],
        [wiki_li("Liturgy", "Liturgy", OK), wiki_li("Gloria Patri", "Gloria_Patri", OK), wiki_li("Doxology", "Doxology", OK),
         ext_li("BibleGateway 和合本：路加福音 2 章", bg_url("Luke 2"))],
        ['<span class="pending">影片待補</span> 小頌榮與頌榮的演唱版本待挑選'],
        ["本科講義（PDF／投影片） %s" % ev(3, "待製作"), "崇拜次序對照表（可列印） %s" % ev(3, "待製作")],
        ["禮儀 · Liturgy", "頌榮 · Doxology", "小頌榮 · Gloria Patri", "大頌榮 · Gloria in Excelsis", "三一頌榮 · Trinitarian doxology",
         "崇拜 · Worship", "次序 · Order", "回應 · Response", "公開儀式 · Public ritual", "程序單 · Order sheet"],
        ["各宗派的崇拜次序不同；本頁不定標準。",
         "「召集、回應、頌榮、差遣」是教學示意，不是維基的說法。",
         '<span class="pending">待核</span> 華人教會的崇拜流程；中文詩本中頌榮的版本。'])

    s6 = std_s6(steps4(("看", "練習 A：看程序單"), ("玩", "配對小遊戲"), ("說", "練習 B：討論"), ("備", "練習 C：備課")),
                ("① 練習 A：看程序單 · 5 分鐘 · 個人", "拿一張你教會的崇拜程序單，圈出所有唱詩的環節，再問：每個環節是讚美、感謝、悔改還是祈求？",
                 "我圈出的環節是……"),
                ("② 配對小遊戲：這句話說的是什麼？", "答案取自 3.2 與維基 Liturgy、Gloria Patri、Doxology（第一層「可核對」）。"),
                ("③ 練習 B：小組討論 · 10 分鐘 · 小組", "你們教會有沒有頌榮？放在哪裡？要不要改？", "我們的討論記錄……"),
                ("④ 練習 C：備課 · 20 分鐘 · 教者", "設計一個 15 分鐘小活動：讓學員認識小頌榮與大頌榮的分別，再試著唱《榮耀都歸與聖父》。"),
                '<a href="D01-2-theology-of-worship.html">打開 D01.2 崇拜神學 →</a>',
                [("禮儀的希臘文字源是什麼意思？", "為人民的工作或服務。"),
                 ("小頌榮的英文名是什麼？", "Gloria Patri。"),
                 ("大頌榮以哪段經文的話開頭？", "路 2:14，天使報信的話。"),
                 ("《頌讚三一神》的詞作者是誰？", "Thomas Ken，1674 年。")],
                [("D01-2-theology-of-worship.html", "同門 · 下一科", "D01.2 崇拜神學", "為什麼這樣敬拜"),
                 ("D01-9-church-year-festivals.html", "同門 · 延伸", "D01.9 節期與教會年曆", "一年的節奏"),
                 ("C02-1-doctrine-of-god.html", "跨門 · 信仰", "C02.1 神論", "一位神")] + STD_NEXT_TAIL)
    pairs = [("宗教團體慣常的公開敬拜儀式", "禮儀"), ("向神讚美的短詩，常加在詩歌結尾", "頌榮"),
             ("又稱 Lesser Doxology 的 Gloria Patri", "小頌榮"), ("以天使報信的話開頭的頌榮", "大頌榮"),
             ("《頌讚三一神》的詞作者", "Ken")]
    opts = ["禮儀", "頌榮", "小頌榮", "大頌榮", "Ken"]
    return finish(p, s1, s2, s3, s4, s5, s6, pairs, opts)
