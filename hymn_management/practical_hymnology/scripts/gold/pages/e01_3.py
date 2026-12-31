# -*- coding: utf-8 -*-
from pagekit import *

FILE = "E01-3-music-history.html"

L_GREG = W("英維基 Gregorian chant", "Gregorian_chant")
L_CHOR = W("英維基 Chorale", "Chorale")
L_GENEVA = W("英維基 Genevan Psalter", "Genevan_Psalter")
L_HAM = W("英維基 Hymns Ancient and Modern", "Hymns_Ancient_and_Modern")
L_MF = W("英維基 A Mighty Fortress Is Our God", "A_Mighty_Fortress_Is_Our_God")
L_OH = W("英維基 Old Hundredth", "Old_Hundredth")
L_OCOE = W("英維基 O Come, O Come, Emmanuel", "O_Come,_O_Come,_Emmanuel")
B_PS46 = bib("詩 46:1", "Psalm 46:1")
B_PS100 = bib("詩 100:1-2", "Psalm 100:1-2")


def build():
    p = dict(code="E01.3", door="LIFE", zh="音樂史", en="Music History", type_label="LIFE 歷史文化型",
             lens_badge="看法 04 音樂 · 07 歷史", route_badge="站內路線：教會歷史（待編號）")
    p["lead"] = ("聖詩的音樂不是一下子出現的。這一科只走四站：格里高利聖歌、路德的聖詩曲（chorale）、日內瓦詩篇集、近代英國聖詩集，"
                 "再用站內三首詩看一看「一首曲怎樣走過時間」。")
    hook = "我們唱「上主是我堅固堡壘」的時候，維基說路德在 1527 至 1529 年間寫了詞，也譜了曲。"
    p["opening"] = opening(
        hook,
        '<blockquote>Ein feste Burg ist unser Gott,<br>ein gute Wehr und Waffen.</blockquote>'
        '<p class="zh-t">Martin Luther 的詞（1527–1529；公有領域）第一節首兩行。站內詩頁題為「上主是我堅固堡壘」。</p>',
        '<p style="margin:0 0 6px">%s <a href="https://www.youtube.com/results?search_query=Ein+feste+Burg+ist+unser+Gott" target="_blank" rel="noopener">到 YouTube 搜尋這首詩</a></p>'
        '<p class="zh-t"><span class="pending">影片待補</span>本站尚未挑選可核對的演唱版本；請搜尋後自行判斷。</p>' % med("YouTube", "https://www.youtube.com/results?search_query=Ein+feste+Burg+ist+unser+Gott"),
        '<blockquote>神是我們的避難所，是我們的力量，是我們在患難中隨時的幫助。<br>—— 詩 46:1（和合本）</blockquote>' + B_PS46
        + '<p class="zh-t">維基說這首詩的第一行意譯自詩篇 46 篇的第一句。<span class="ev l1">可核對</span></p>',
        '<span class="pending">名人引文待補</span>'
        '<blockquote>Gregorian chant is the central tradition of Western plainchant, a form of monophonic, unaccompanied sacred song in Latin.</blockquote>'
        '<p class="zh-t"><b>這是維基對「格里高利聖歌」的描述，不是名人金句。</b>意譯：格里高利聖歌是西方素歌的核心傳統，單音、無伴奏的拉丁聖樂。</p>' + L_GREG)

    neighbors = [
        dict(label="E01.1 教會史", sub="教會走過的路", href="E01-1-church-history.html"),
        dict(label="E01.2 世界史", sub="大時代背景", href="E01-2-world-history.html"),
        dict(label="E01.4 宣教史", sub="詩歌跟著傳教士", href="E01-4-mission-history.html"),
        dict(label="E01.6 詩歌作為史料", sub="用詩讀歷史", href="E01-6-hymns-as-historical-sources.html"),
        dict(label="A06.1 聖詩風格", sub="不同風格", href="A06-1-hymn-styles.html"),
        dict(label="E02.1 華人詩歌", sub="中國這一站", href="E02-1-chinese-church-chinese-hymnody.html"),
    ]
    intro = ('<p><strong>音樂史（Music History）</strong>這一科問的是：聖詩的曲是怎樣走到今天的？本科只取四站：'
             '<b>格里高利聖歌</b>（9–10 世紀發展，維基）、<b>路德的聖詩曲</b>（1524 年出版的第一批詩集，維基）、'
             '<b>日內瓦詩篇集</b>（1539 年起，1562 年完整，維基）、<b>《古今聖詩》</b>（1861 年首版，維基）。'
             '華人這一站見 E02.1，風格分類見 A06.1。</p>')
    three = [
        ("為什麼要學", "知道一首曲來自哪個時代，才知道為什麼它唱起來是這樣。"),
        ("學完你能做什麼", "能說出四站的次序；能指出站內三首詩各屬哪一站；知道「傳說」與「有證據」的分別。"),
        ("這科不做什麼", "不寫完整的西方音樂史；不評論各傳統的高低；不處理各國的詳細發展。"),
    ]
    who = [("小白", "先看開場《上主是我堅固堡壘》，再看 3.2 的四站表。"),
           ("教者", "用 4.1 的三首詩，讓學員排時間先後。"),
           ("學者", "想核對，請看第 5 段與英維基各條目。")]
    s1 = std_s1("e1", "E01.3", "音樂史", "你在這裡 · 聖詩的曲走過的四站", neighbors, DOORS["LIFE"]["c"],
                "音樂史在人生門的歷史區：旁邊是教會史、世界史與宣教史。方塊都可以點。", intro, three, who)

    f2 = flow(steps4(("聖歌", "9–10 世紀"), ("路德", "1524 起"), ("日內瓦", "1539–1562"), ("英國", "1861")), "#0f766e")
    s2 = f2 + "\n" + callout("小提醒：", "維基說，人們常傳說格里高利一世「發明」了聖歌，但學者認為他只是下令把旋律編集起來。傳說與證據要分開看。", "warn")

    t = tree("聖詩音樂史", [
        ("拉丁聖歌", ["格里高利聖歌", "素歌"]),
        ("宗教改革", ["路德聖詩曲", "日內瓦詩篇集"]),
        ("近代英國", ["古今聖詩集", "詩集編輯"]),
    ])
    r31 = [
        ["格里高利聖歌<div class=\"en-s\">Gregorian chant</div>", "單音、無伴奏的拉丁聖樂", "—", "以馬內利，懇求降臨", evc(1, [L_GREG, L_OCOE])],
        ["路德聖詩曲<div class=\"en-s\">Chorale</div>", "路德把聖詩譯成德文後出現的曲式", "詩 46:1", "上主是我堅固堡壘", evc(1, [L_CHOR, L_MF, B_PS46])],
        ["日內瓦詩篇集<div class=\"en-s\">Genevan Psalter</div>", "1539 年起，加爾文主持的法文詩篇集", "詩 100:1-2", "普天之下萬民萬族", evc(1, [L_GENEVA, L_OH, B_PS100])],
        ["古今聖詩集<div class=\"en-s\">Hymns A&M</div>", "1861 年首版的英國聖公會詩集", "—", "—", evc(1, [L_HAM])],
    ]
    r32 = [
        ["格里高利聖歌<div class=\"en-s\">Gregorian chant</div>", "維基：9–10 世紀主要發展於西歐與中歐；單音、無伴奏、拉丁文", "—", "以馬內利，懇求降臨", evc(1, [L_GREG], "可核對")],
        ["路德聖詩曲<div class=\"en-s\">Chorale</div>", "維基：路德把聖詩譯成德文；按他方法的第一批詩集 1524 年出版", "—", "上主是我堅固堡壘", evc(1, [L_CHOR], "可核對")],
        ["日內瓦詩篇集<div class=\"en-s\">Genevan Psalter</div>", "維基：1539 年起；加爾文希望全會眾參與詩篇歌唱；1562 年出齊 150 篇", "詩 100:1-2", "普天之下萬民萬族", evc(1, [L_GENEVA, B_PS100], "可核對")],
        ["古今聖詩集<div class=\"en-s\">Hymns A&M</div>", "維基：英國聖公會常用詩集；1861 年首版；牛津運動的成果", "—", "—", evc(1, [L_HAM], "可核對")],
        ["傳說與證據<div class=\"en-s\">Legend vs evidence</div>", "維基：格里高利一世「發明」聖歌是傳說；學者認為他只是下令編集", "—", "—", evc(1, [L_GREG], "可核對")],
    ]
    sub32 = sub("3.2 聖詩音樂史四站（LIFE 歷史文化型）",
                "<p>下表取自英維基；<b>這是很粗的四站，不是完整的音樂史</b>。</p>"
                + table(["站", "意思（維基）", "經文例", "本站詩例", "證據 · 查證連結"], r32)
                + callout("界線：", "各站的年份以維基為準，本站未另核對原始史料。", "warn"),
                block_tag="科型專屬 · LIFE")
    s3 = t + "\n" + table31(r31) + "\n" + sub32

    c1 = hymn_card("以馬內利，懇求降臨", "O Come, O Come, Emmanuel", "hymn_most_0017", [
        ("詞", "拉丁文 Veni, veni, Emmanuel；英文由 Neale 翻譯（維基）"), ("曲", "VENI EMMANUEL"),
        ("素歌背景", "維基：詩的前身是降臨期的 O 對經（plainchant antiphons）"), ("年份", "拉丁詩 1710 年首次見於印刷，11、12 世紀之說證據不足（維基）")],
        vf("素歌背景、1710") + "：見 " + L_OCOE,
        extra_note="維基說：1966 年有人在 15 世紀方濟會禮儀書中找到同一旋律，但不知詞是否曾配這首曲。")
    c2 = hymn_card("上主是我堅固堡壘", "A Mighty Fortress Is Our God", "hymn_most_0131", [
        ("詞與曲", "維基：路德於 1527–1529 年間寫詞作曲"), ("曲", "EIN' FESTE BURG（維基：8 7 8 7 5 5 5 6 7）"),
        ("經文", "維基：第一行意譯自詩篇 46 篇"), ("名稱", "維基：被稱為「宗教改革的戰歌」（Battle Hymn of the Reformation）")],
        vf("路德 1527–1529、詩 46") + "：見 " + L_MF,
        extra_note="維基列出四種寫作背景的說法，並未定論；本站不作裁決。")
    c3 = hymn_card("普天之下萬民萬族", "All People That on Earth Do Dwell", "hymn_most_0001", [
        ("曲調", "OLD HUNDREDTH（維基：長韻 L.M.，出自日內瓦詩篇集第二版）"), ("作曲", "維基：一般歸於 Louis Bourgeois，名稱源自詩篇 100 篇的英譯"),
        ("詞", "維基：Kethe 的詩篇 100 篇英譯 All People That on Earth Do Dwell"), ("站內詩頁曲調", "站內詩庫標 GENEVAN 134 / OLD 100")],
        vf("日內瓦、Bourgeois、Kethe") + "：見 " + L_OH + " " + L_GENEVA,
        extra_note="維基說這首曲最初配的是詩篇 134 篇；與詩篇 100 篇的連結是後來的事。")
    r41 = [
        ["以馬內利（0017）", "素歌背景；詩 1710 年才見於印刷", "英維基 O Come…", evc(1, [L_OCOE])],
        ["上主是我堅固堡壘（0131）", "路德 1527–1529；宗教改革戰歌", "英維基 A Mighty Fortress", evc(1, [L_MF])],
        ["普天之下萬民萬族（0001）", "日內瓦詩篇集的曲，今天仍廣用", "英維基 Old Hundredth", evc(1, [L_OH, L_GENEVA])],
    ]
    sub41 = sub("4.1 站內三首：聖詩音樂史上的三個點", table(["聖詩", "歷史上的看點", "備註", "證據 · 查證連結"], r41))
    sub42 = sub("4.2 三個觀察重點", """<ol>
<li><strong>曲與詞的年份可以不同。</strong>《以馬內利》的曲有 15 世紀的記錄，詞卻要到 1710 年才見於印刷。<span class="ev l1">可核對</span></li>
<li><strong>宗教改革讓會眾開口唱。</strong>維基說加爾文希望整個會眾參與詩篇歌唱；路德把詩譯成德文。<span class="ev l1">可核對</span></li>
<li><strong>一首曲可以配很多詩。</strong>《普天之下萬民萬族》的曲最初配詩篇 134 篇，後來才配 100 篇與頌榮。<span class="ev l1">可核對</span></li>
</ol>""")
    f4 = flow(steps4(("聽曲", "先聽旋律"), ("查年份", "維基與詩頁"), ("排站", "放在四站中"), ("問史料", "傳說還是證據")), "#0f766e")
    s4 = f4 + "\n" + c1 + "\n" + c2 + "\n" + c3 + "\n" + sub41 + "\n" + sub42

    s5 = std_s5(
        "Gregorian chant、Chorale、Genevan Psalter、Hymns Ancient and Modern、A Mighty Fortress Is Our God、Old Hundredth、O Come, O Come, Emmanuel（英維基）；詩 46:1、詩 100:1-2（和合本）。",
        "「傳說與證據」「一首曲可以配很多詩」等教學提醒；四站的簡化排列。",
        "原始史料與年代的細節；各傳統的完整音樂史；中文詩集與華人詩歌的音樂史（見 E02.1）；影片與錄音。",
        ['<a href="E01-1-church-history.html">E01.1 教會史（站內）</a>', '<a href="E01-4-mission-history.html">E01.4 宣教史（站內）</a>',
         '<a href="E01-6-hymns-as-historical-sources.html">E01.6 詩歌作為史料（站內）</a>', '<a href="../prisms/prism_07_history.html">十五看法 · 07 歷史（站內）</a>',
         '<a href="../prisms/prism_04_music.html">十五看法 · 04 音樂（站內）</a>', '<a href="../yt_library.html">聖詩影音庫（站內）</a>'],
        [wiki_li("Gregorian chant", "Gregorian_chant", OK), wiki_li("Chorale", "Chorale", OK), wiki_li("Genevan Psalter", "Genevan_Psalter", OK),
         wiki_li("Hymns Ancient and Modern", "Hymns_Ancient_and_Modern", OK), wiki_li("A Mighty Fortress Is Our God", "A_Mighty_Fortress_Is_Our_God", OK),
         wiki_li("Old Hundredth", "Old_Hundredth", OK), wiki_li("O Come, O Come, Emmanuel", "O_Come,_O_Come,_Emmanuel", OK)],
        ['<span class="pending">影片待補</span> 本科尚未挑選影片'],
        ["本科講義（PDF／投影片） %s" % ev(3, "待製作"), "四站時間線（可列印） %s" % ev(3, "待製作")],
        ["格里高利聖歌 · Gregorian chant", "素歌 · Plainchant", "聖詩曲 · Chorale", "詩篇集 · Psalter", "日內瓦詩篇集 · Genevan Psalter",
         "古今聖詩集 · Hymns A&M", "旋律 · Melody", "曲調 · Tune", "長韻 · Long metre", "宗教改革 · Reformation"],
        ["年份以維基為準，本站未另核對原始史料。",
         "「聖詩音樂史四站」是教學上的簡化。",
         '<span class="pending">待核</span> 英國以外的聖詩集；18 世紀的英國聖詩（Watts、Wesley）；中文聖詩集。'])

    s6 = std_s6(steps4(("看", "練習 A：排時間"), ("玩", "配對小遊戲"), ("說", "練習 B：討論"), ("備", "練習 C：備課")),
                ("① 練習 A：排時間 · 5 分鐘 · 個人", "把站內三首詩（0017、0131、0001）的曲，依你查到的年份排先後。寫下你的根據。",
                 "我的排列與根據……"),
                ("② 配對小遊戲：這句話說的是什麼？", "答案取自 3.2 與維基 Gregorian chant、Chorale、Genevan Psalter、Hymns A&M（第一層「可核對」）。"),
                ("③ 練習 B：小組討論 · 10 分鐘 · 小組", "你們教會常唱的詩，哪一首的曲最古老？你怎麼知道？", "我們的討論記錄……"),
                ("④ 練習 C：備課 · 20 分鐘 · 教者", "設計一個 15 分鐘活動：播放或唱三首詩的第一句，讓學員猜屬哪一站，再核對維基。"),
                '<a href="E01-4-mission-history.html">打開 E01.4 宣教史 →</a>',
                [("日內瓦詩篇集始於哪一年？", "1539 年。"),
                 ("路德聖詩曲的第一批詩集何時出版？", "1524 年。"),
                 ("《古今聖詩集》首版是哪一年？", "1861 年。"),
                 ("格里高利聖歌的特色？", "單音、無伴奏的拉丁聖樂。")],
                [("E01-4-mission-history.html", "同門 · 下一科", "E01.4 宣教史", "詩歌跟著傳教士"),
                 ("E01-6-hymns-as-historical-sources.html", "同門 · 延伸", "E01.6 詩歌作為史料", "用詩讀歷史"),
                 ("A06-1-hymn-styles.html", "跨門 · 音樂", "A06.1 聖詩風格", "不同風格")] + STD_NEXT_TAIL)
    pairs = [("單音、無伴奏的拉丁聖樂", "格里高利聖歌"), ("路德把聖詩譯成德文後出現的曲式", "聖詩曲"),
             ("1539 年起、加爾文主持的法文詩篇集", "日內瓦詩篇集"), ("1861 年首版的英國聖公會詩集", "古今聖詩集"),
             ("維基說，格里高利一世「發明」聖歌是傳說還是證據？", "傳說")]
    opts = ["格里高利聖歌", "聖詩曲", "日內瓦詩篇集", "古今聖詩集", "傳說"]
    return finish(p, s1, s2, s3, s4, s5, s6, pairs, opts)
