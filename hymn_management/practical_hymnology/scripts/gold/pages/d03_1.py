# -*- coding: utf-8 -*-
from pagekit import *

FILE = "D03-1-gospel-songs.html"

L_GMUSIC = W("英維基 Gospel music", "Gospel_music")
L_SANKEY = W("英維基 Ira D. Sankey", "Ira_D._Sankey")
L_CROSBY = W("英維基 Fanny Crosby", "Fanny_Crosby")
L_BLESSED = W("英維基 Blessed Assurance", "Blessed_Assurance")
L_PRECIOUS = W("英維基 Take My Hand, Precious Lord", "Precious_Lord,_Take_My_Hand")
L_DORSEY = W("英維基 Thomas A. Dorsey", "Thomas_A._Dorsey")
L_EVANG = W("英維基 Evangelism", "Evangelism")
B_ROM1 = bib("羅 1:16", "Romans 1:16")
B_1COR15 = bib("林前 15:3", "1 Corinthians 15:3")
B_MT28 = bib("太 28:19", "Matthew 28:19")


def build():
    p = dict(code="D03.1", door="WORSHIP", zh="福音詩歌", en="Gospel Songs", type_label="WORSHIP 教會禮儀型",
             lens_badge="看法 10 宣教 · 09 教會", route_badge="站內路線：福音與宣教（待編號）")
    p["lead"] = ("福音詩歌是向人傳福音、也讓信徒確信的詩歌。這一科只講五樣：福音詩歌、佈道會、福音（evangelism）、黑人福音詩歌、詩歌與見證；"
                 "再用站內兩首詩，看看兩個不同傳統的福音詩歌。")
    hook = "我們唱「有福的確據」的時候，唱的是 Fanny Crosby 1873 年的詩；維基記載，她聽到 Phoebe Knapp 彈的新曲時說：「Blessed assurance; Jesus is mine。」"
    p["opening"] = opening(
        hook,
        '<blockquote>Blessed assurance, Jesus is mine!</blockquote>'
        '<p class="zh-t">Fanny Crosby 詩的首句（1873 年，公有領域）。站內詩頁題為「有福的確據」。</p>',
        '<p style="margin:0 0 6px">%s</p>'
        '<p class="zh-t"><span class="pending">影片待補</span> 本科暫無已核實的影片；請按上方連結在 YouTube 搜尋，聽聽這首詩。</p>'
        % med("YouTube 搜尋", "https://www.youtube.com/results?search_query=Blessed+Assurance+Fanny+Crosby+hymn"),
        '<blockquote>我不以福音為恥；這福音本是神的大能，要救一切相信的，先是猶太人，後是希利尼人。<br>—— 羅 1:16（和合本）</blockquote>' + B_ROM1,
        '<span class="pending">名人引文待補</span>'
        '<blockquote>Evangelism is the act of sharing the Christian gospel, the message and teachings of Jesus Christ.</blockquote>'
        '<p class="zh-t"><b>這是維基對「佈道／傳福音」的描述，不是名人金句。</b>意譯：傳福音是分享基督教福音，即耶穌基督的信息與教導。</p>' + L_EVANG)

    neighbors = [
        dict(label="D03.2 見證", sub="詩歌與個人見證", href="D03-2-testimony.html"),
        dict(label="D03.3 佈道與音樂佈道", sub="用音樂傳福音", href="D03-3-evangelism-music-evangelism.html"),
        dict(label="D03.6 本土詩歌與翻譯", sub="各地的福音詩歌", href="D03-6-indigenous-hymnody-translation.html"),
        dict(label="D01.3 詩歌選擇", sub="崇拜裡怎樣選", href="D01-3-song-selection.html"),
        dict(label="C02.9 恩典與信心", sub="福音的內容", href="C02-9-grace-faith.html"),
        dict(label="E01.4 宣教史", sub="福音怎樣傳開", href="E01-4-mission-history.html"),
    ]
    intro = ('<p><strong>福音詩歌（Gospel Songs）</strong>這一科問的是：福音詩歌是什麼？維基說福音音樂是傳統的基督教音樂類型，以突出的人聲與反映基督教教導的歌詞為特色；'
             '「gospel song」一詞最早的出版記錄在 1874 年。本科只取五樣：<b>福音詩歌、佈道會、福音、黑人福音詩歌、詩歌與見證</b>。'
             '見證見 D03.2，音樂佈道見 D03.3。</p>')
    three = [
        ("為什麼要學", "福音詩歌是很多教會最熟悉的詩歌；知道它的來歷，可以更用心地選與唱。"),
        ("學完你能做什麼", "能說出福音詩歌的基本意思；能分辨 Sankey 時代的福音詩歌與 Dorsey 的黑人福音詩歌；能為一次佈道會選詩。"),
        ("這科不做什麼", "不評論各教會的佈道方式；不判斷哪種福音音樂更好；不取代牧者與教會的決定。"),
    ]
    who = [("小白", "先看開場詩的第一行，想想「確據」是什麼意思。"),
           ("教者", "用 4.1 的兩首詩，讓學員說說「這兩首詩有什麼不同」。"),
           ("學者", "想核對，請看第 5 段與英維基各條目。")]
    s1 = std_s1("d1", "D03.1", "福音詩歌", "你在這裡 · 傳與信", neighbors, DOORS["WORSHIP"]["c"],
                "福音詩歌在教會門的福音與宣教區：旁邊是見證、音樂佈道與本土詩歌，也連到恩典與信心和宣教史。方塊都可以點。", intro, three, who)

    f2 = flow(steps4(("問", "對誰唱"), ("想", "傳什麼"), ("找", "找相配的詩"), ("唱", "一起唱")), "#c2410c")
    s2 = f2 + "\n" + callout("小提醒：", "「福音詩歌」一詞有兩層：19 世紀佈道會的 gospel hymn，與 20 世紀黑人教會的 gospel music。兩者相關但不是同一回事。", "warn")

    t = tree("福音詩歌", [
        ("傳福音", ["佈道會", "個人見證"]),
        ("詩歌", ["簡單易唱", "副歌"]),
        ("傳統", ["Sankey 時代", "黑人福音音樂"]),
    ])
    r31 = [
        ["福音詩歌<div class=\"en-s\">Gospel song</div>", "「gospel song」一詞最早的出版記錄在 1874 年", "羅 1:16", "有福的確據", evc(1, [L_GMUSIC, B_ROM1, L_BLESSED])],
        ["佈道會<div class=\"en-s\">Revival</div>", "Moody 講道、Sankey 唱詩的巡迴聚會", "太 28:19", "—", evc(1, [L_SANKEY, B_MT28])],
        ["傳福音<div class=\"en-s\">Evangelism</div>", "分享基督教福音，即耶穌基督的信息與教導", "林前 15:3", "—", evc(1, [L_EVANG, B_1COR15])],
        ["黑人福音音樂<div class=\"en-s\">Black gospel</div>", "Dorsey 被稱為「福音音樂之父」", "—", "親愛主，牽我手", evc(1, [L_DORSEY, L_PRECIOUS])],
        ["詩歌與見證<div class=\"en-s\">Song &amp; testimony</div>", "福音詩歌常表達個人的信靠", "—", "有福的確據", evc(2, [L_BLESSED], "詮釋")],
    ]
    r32 = [
        ["福音音樂", "維基：傳統的基督教音樂類型，以突出人聲與反映基督教教導的歌詞為特色", "羅 1:16", "有福的確據", evc(1, [L_GMUSIC, B_ROM1], "可核對")],
        ["gospel song 一詞", "維基：該詞最早的出版使用在 1874 年", "—", "—", evc(1, [L_GMUSIC], "可核對")],
        ["Sankey 與 Moody", "維基：Moody 講道、Sankey 唱詩；Sankey 編了 Gospel Hymns and Sacred Songs 等詩集", "—", "有福的確據", evc(1, [L_SANKEY], "可核對")],
        ["Fanny Crosby", "維基：與 Sankey 是好友；Sankey 認為 Moody 與 Sankey 佈道的成功大半歸功於她的詩", "—", "有福的確據", evc(1, [L_CROSBY], "可核對")],
        ["Dorsey 與福音音樂", "維基：被稱為「福音音樂之父」；《親愛主，牽我手》為他的詞，1938 年出版", "—", "親愛主，牽我手", evc(1, [L_DORSEY, L_PRECIOUS], "可核對")],
    ]
    sub32 = sub("3.2 福音詩歌五詞（WORSHIP 教會禮儀型）",
                "<p>下表取自英維基；<b>只取最基本的事實</b>，不是完整的福音音樂史。</p>"
                + table(["詞", "意思（維基）", "經文例", "本站詩例", "證據 · 查證連結"], r32)
                + callout("界線：", "本表不評論各教會的佈道方式，也不判斷福音詩歌與其他詩歌孰優孰劣。", "warn"),
                block_tag="科型專屬 · WORSHIP")
    s3 = t + "\n" + table31(r31) + "\n" + sub32

    c1 = hymn_card("有福的確據", "Blessed Assurance", "hymn_most_0079", [
        ("詞", "Fanny Crosby；1873 年（維基）"),
        ("曲", "Phoebe Knapp；1873 年（維基）"),
        ("出版", "維基：1873 年 7 月刊於 Palmer's Guide to Holiness"),
        ("故事", "維基：Crosby 聽到 Knapp 彈的新曲，回答曲子在說「Blessed assurance; Jesus is mine」")],
        vf("詞曲與出版") + "：見 " + L_BLESSED,
        extra_note="維基說這首詩反映 Crosby 的信心之路；是否為「第一次出版」不確定，維基只說它幫助詩歌普及。")
    c2 = hymn_card("親愛主，牽我手", "Take My Hand, Precious Lord", "hymn_most_0094", [
        ("詞", "Thomas A. Dorsey（維基）"),
        ("曲", "Dorsey 改編自 George N. Allen 的曲調 Maitland（維基）"),
        ("背景", "維基：寫於 1932 年，Dorsey 的妻子與初生兒子相繼離世之後"),
        ("出版", "維基：1938 年首次出版；已有四十多種語言版本")],
        vf("詞曲與背景") + "：見 " + L_PRECIOUS,
        extra_note="這是維基所述的創作背景；詩與喪親的關係屬牧養層面，需要時請諮詢牧者。")
    r41 = [
        ["有福的確據（0079）", "Sankey 時代的福音詩歌；個人信靠的確據", "維基：1873 年詞曲", evc(1, [L_BLESSED])],
        ["親愛主，牽我手（0094）", "黑人福音音樂傳統；呼求主牽手", "維基：1938 年出版", evc(1, [L_PRECIOUS])],
    ]
    sub41 = sub("4.1 站內兩首：兩個福音詩歌的傳統", table(["聖詩", "看點", "備註", "證據 · 查證連結"], r41))
    sub42 = sub("4.2 三個觀察重點", """<ol>
<li><strong>福音詩歌常從個人經驗出發。</strong>《有福的確據》說「Jesus is mine」，這是維基所述的詩的主題。<span class="ev l1">可核對</span></li>
<li><strong>福音詩歌有不同的傳統。</strong>Sankey 時代的 gospel hymn 與 Dorsey 的黑人 gospel 是兩條相關但不同的路。<span class="ev l1">可核對</span></li>
<li><strong>福音詩歌可以安慰人。</strong>《親愛主，牽我手》寫於喪親之後；它怎樣幫助人，是牧養上的觀察。<span class="ev l2">詮釋</span></li>
</ol>""")
    f4 = flow(steps4(("問", "對誰唱"), ("想", "傳什麼"), ("找", "找相配的詩"), ("唱", "一起唱")), "#c2410c")
    s4 = f4 + "\n" + c1 + "\n" + c2 + "\n" + sub41 + "\n" + sub42

    s5 = std_s5(
        "Gospel music、Ira D. Sankey、Fanny Crosby、Blessed Assurance、Take My Hand Precious Lord、Thomas A. Dorsey、Evangelism（英維基）；羅 1:16、林前 15:3、太 28:19（和合本）。",
        "「福音詩歌從個人經驗出發」「詩歌安慰人」等教學說明；兩首詩的對照。",
        "福音音樂史的細節；各教會佈道方式；各詩本的詩文差異；影片；教學的課時安排。",
        ['<a href="D03-2-testimony.html">D03.2 見證（站內）</a>', '<a href="D03-3-evangelism-music-evangelism.html">D03.3 佈道與音樂佈道（站內）</a>',
         '<a href="D03-6-indigenous-hymnody-translation.html">D03.6 本土詩歌與翻譯（站內）</a>', '<a href="../prisms/prism_10_mission.html">十五看法 · 10 宣教（站內）</a>',
         '<a href="../prisms/prism_09_church.html">十五看法 · 09 教會（站內）</a>', '<a href="../yt_library.html">聖詩影音庫（站內）</a>'],
        [wiki_li("Gospel music", "Gospel_music", OK), wiki_li("Ira D. Sankey", "Ira_D._Sankey", OK),
         wiki_li("Fanny Crosby", "Fanny_Crosby", OK), wiki_li("Blessed Assurance", "Blessed_Assurance", OK),
         wiki_li("Take My Hand, Precious Lord", "Precious_Lord,_Take_My_Hand", OK), wiki_li("Thomas A. Dorsey", "Thomas_A._Dorsey", OK),
         wiki_li("Evangelism", "Evangelism", OK)],
        ['<a href="https://www.youtube.com/results?search_query=Blessed+Assurance+Fanny+Crosby+hymn" target="_blank" rel="noopener">YouTube 搜尋：Blessed Assurance</a> %s <span class="pending">影片待補</span>' % OK],
        ["本科講義（PDF／投影片） %s" % ev(3, "待製作"), "福音詩歌對照卡（可列印） %s" % ev(3, "待製作")],
        ["福音詩歌 · Gospel song", "福音音樂 · Gospel music", "佈道 · Evangelism", "佈道會 · Revival meeting", "副歌 · Refrain", "確據 · Assurance",
         "見證 · Testimony", "呼召 · Altar call", "福音詩集 · Gospel hymnal", "黑人教會 · Black church"],
        ["尚未有已核實的影片；請自行搜尋判斷。",
         "各教會的佈道方式，本站不評論。",
         '<span class="pending">待核</span> 兩首詩在各教會的使用情況。'])

    s6 = std_s6(steps4(("看", "練習 A：問對象"), ("玩", "配對小遊戲"), ("說", "練習 B：討論"), ("備", "練習 C：備課")),
                ("① 練習 A：問對象 · 5 分鐘 · 個人", "選一首福音詩歌，寫下它對誰說話（未信的人？已信的人？）、說了什麼福音內容。",
                 "我選的詩與我的觀察……"),
                ("② 配對小遊戲：這句話說的是什麼？", "答案取自 3.2 與維基 Gospel music、Blessed Assurance、Precious Lord（第一層「可核對」）。"),
                ("③ 練習 B：小組討論 · 10 分鐘 · 小組", "《有福的確據》與《親愛主，牽我手》有什麼不同？它們各適合在什麼場合唱？", "我們的討論記錄……"),
                ("④ 練習 C：備課 · 20 分鐘 · 教者", "設計一個 15 分鐘活動：用《有福的確據》與羅 1:16，帶學員說說「福音」。結尾說明：各教會的做法不同，請以牧者的指引為準。"),
                '<a href="D03-2-testimony.html">打開 D03.2 見證 →</a>',
                [("「gospel song」一詞最早的出版記錄在哪一年？", "1874 年。"),
                 ("《有福的確據》的作詞者是誰？", "Fanny Crosby。"),
                 ("《親愛主，牽我手》的作詞者是誰？", "Thomas A. Dorsey。"),
                 ("Moody 講道時負責唱詩的是誰？", "Ira D. Sankey。")],
                [("D03-2-testimony.html", "同門 · 下一科", "D03.2 見證", "詩歌與個人見證"),
                 ("C02-9-grace-faith.html", "跨門 · 信仰", "C02.9 恩典與信心", "福音的內容"),
                 ("D03-3-evangelism-music-evangelism.html", "同門 · 延伸", "D03.3 佈道與音樂佈道", "用音樂傳福音")] + STD_NEXT_TAIL)
    pairs = [("「gospel song」一詞最早的出版年份", "1874"), ("《有福的確據》的作詞者", "Fanny Crosby"),
             ("《親愛主，牽我手》的作詞者", "Thomas A. Dorsey"), ("與 Moody 同行、負責唱詩的人", "Ira D. Sankey"),
             ("維基稱 Dorsey 為什麼之父？", "福音音樂")]
    opts = ["1874", "Fanny Crosby", "Thomas A. Dorsey", "Ira D. Sankey", "福音音樂"]
    return finish(p, s1, s2, s3, s4, s5, s6, pairs, opts)
