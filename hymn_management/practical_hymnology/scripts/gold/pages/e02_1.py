# -*- coding: utf-8 -*-
from pagekit import *

FILE = "E02-1-chinese-church-chinese-hymnody.html"

L_HUP = W("英維基 Hymns of Universal Praise", "Hymns_of_Universal_Praise")
L_CIC = W("英維基 Christianity in China", "Christianity_in_China")
L_MF = W("英維基 A Mighty Fortress Is Our God", "A_Mighty_Fortress_Is_Our_God")
L_OH = W("英維基 Old Hundredth", "Old_Hundredth")
L_GENEVA = W("英維基 Genevan Psalter", "Genevan_Psalter")
B_PS96 = bib("詩 96:1", "Psalm 96:1")
PEND_CARD = "華人原創詩與中文詩本編號，本站詩庫尚未核對，待補。"


def build():
    p = dict(code="E02.1", door="LIFE", zh="華人詩歌", en="Chinese Church & Chinese Hymnody", type_label="LIFE 歷史文化型",
             lens_badge="看法 07 歷史 · 10 宣教", route_badge="站內路線：各地教會（待編號）")
    p["lead"] = ("華人教會唱的詩，一部分是外來的，一部分是為中文寫的。這一科只講維基有記載的幾件事：基督教怎樣來到中國、"
                 "《普天頌讚》怎樣在 1936 年編成，以及中國曲調的位置。華人原創詩的細節，本站還沒核對，會寫「待核」，不虛構。")
    hook = "我們翻開《普天頌讚》的時候，維基說它是 1936 年出版的華人聖詩集，由六個宗派合編。"
    p["opening"] = opening(
        hook,
        '<p style="margin:0 0 6px"><span class="pending">待核</span>本站詩庫目前沒有核對過的華人原創詩，所以不在這裡放歌詞，也不虛構詩題。</p>',
        '<p style="margin:0 0 6px"><span class="pending">影片待補</span>本科尚未挑選可核對的影片。</p>',
        '<blockquote>你們要向耶和華唱新歌！全地都要向耶和華歌唱！<br>—— 詩 96:1（和合本）</blockquote>' + B_PS96
        + '<p class="zh-t">這是應用性引用：「全地都要歌唱」可以連到各地教會的詩歌，但經文本身不是在談華人教會。<span class="ev l2">詮釋</span></p>',
        '<blockquote>The first edition, HUP1936, established the foundation of Chinese hymnody.</blockquote>'
        '<p class="zh-t"><b>這是維基轉述香港聖詩學者 Andrew Leung 的看法，不是原文逐字引文。</b>意譯：1936 年首版奠定了華人聖詩的基礎。</p>' + L_HUP)

    neighbors = [
        dict(label="E02.2 亞洲教會", sub="鄰近的亞洲教會", href="E02-2-asian-churches.html"),
        dict(label="E02.5 歐美傳統", sub="傳來的那一邊", href="E02-5-european-american-traditions.html"),
        dict(label="E02.6 民族音樂學", sub="學術的看法", href="E02-6-ethnomusicology.html"),
        dict(label="E02.7 文化神學", sub="信仰與文化", href="E02-7-theology-of-culture.html"),
        dict(label="E01.4 宣教史", sub="宣教的路", href="E01-4-mission-history.html"),
        dict(label="B03.2 本土化", sub="詩歌怎樣本地化", href="B03-2-indigenization.html"),
    ]
    intro = ('<p><strong>華人詩歌（Chinese Church & Chinese Hymnody）</strong>這一科問的是：華人教會的詩，從哪裡來？'
             '維基說基督教（東方教會）在 7 世紀唐朝已到中國，16 世紀耶穌會再度傳入，19 世紀初新教差會也進來；'
             '1936 年出版的《普天頌讚》是早期普世合一的華人聖詩集。'
             '<b>華人原創詩的細節，本站尚未核對，標「待核」。</b></p>')
    three = [
        ("為什麼要學", "知道華人教會的詩來自哪裡，才不會把「外來的」或「本地的」說得太簡單。"),
        ("學完你能做什麼", "能說出《普天頌讚》三個版本的年份；知道它由哪些宗派合編；知道中國曲調在其中的位置。"),
        ("這科不做什麼", "不評價詩的好壞；不寫完整的華人聖詩史；不列未核對的華人原創詩。"),
    ]
    who = [("小白", "先看 3.2 的五件事。"),
           ("教者", "用 4.1 兩首詩，問學員：這首詩在中文教會裡是怎樣被唱的？"),
           ("學者", "想核對，請看第 5 段與英維基各條目。")]
    s1 = std_s1("e2", "E02.1", "華人詩歌", "你在這裡 · 華人教會與詩歌", neighbors, DOORS["LIFE"]["c"],
                "華人詩歌在人生門的各地教會區：旁邊是亞洲、歐美與文化神學。方塊都可以點。", intro, three, who)

    f2 = flow(steps4(("來華", "7 世紀起"), ("傳入", "16–19 世紀"), ("合編", "1936"), ("增訂", "1977 · 2006")), "#0f766e")
    s2 = f2 + "\n" + callout("小提醒：", "維基也說，中國基督徒的人數很難準確統計，各方的估計有爭議。本頁不談數字。", "warn")

    t = tree("華人詩歌", [
        ("基督教來華", ["7 世紀", "16 世紀", "19 世紀"]),
        ("《普天頌讚》", ["1936", "1977", "2006"]),
        ("曲調", ["中國曲調", "外來曲調"]),
    ])
    r31 = [
        ["基督教來華<div class=\"en-s\">Christianity in China</div>", "東方教會 7 世紀到唐朝；16 世紀耶穌會；19 世紀新教", "詩 96:1", "—", evc(1, [L_CIC, B_PS96])],
        ["《普天頌讚》<div class=\"en-s\">Hymns of Universal Praise</div>", "1936 年出版的華人聖詩集", "—", "—", evc(1, [L_HUP])],
        ["中國曲調<div class=\"en-s\">Chinese tunes</div>", "編委要求至少 10% 是中國曲調", "—", "—", evc(1, [L_HUP])],
        ["外來詩的中文版<div class=\"en-s\">Translated hymns</div>", "站內詩庫有中文詩題；中文詩本編號待核", "—", "上主是我堅固堡壘", evc(1, [L_MF])],
        ["華人原創詩<div class=\"en-s\">Chinese original hymns</div>", "本站詩庫尚未核對", "—", "—", ev(3, "待核")],
    ]
    r32 = [
        ["《普天頌讚》<div class=\"en-s\">HUP</div>", "維基：1936 年出版；被視為早期普世合一的華人聖詩集", "—", "—", evc(1, [L_HUP], "可核對")],
        ["合編宗派<div class=\"en-s\">Six denominations</div>", "維基：六個宗派合編；1910 年愛丁堡世界宣教大會間接推動", "—", "—", evc(1, [L_HUP], "可核對")],
        ["中國曲調<div class=\"en-s\">Chinese tunes</div>", "維基：劉廷芳領導的編委要求至少 10% 是中國曲調；1934 年徵集，約 500 首投稿，少數入選", "—", "—", evc(1, [L_HUP], "可核對")],
        ["三個版本<div class=\"en-s\">Editions</div>", "維基：1936、1977、2006 三版；後兩版由香港的 Chinese Christian Literature Council 出版", "—", "—", evc(1, [L_HUP], "可核對")],
        ["景教來華<div class=\"en-s\">Church of the East</div>", "維基：8 世紀西安碑記載 635 年基督徒抵達唐都長安；領隊為阿羅本", "—", "—", evc(1, [L_CIC], "可核對")],
    ]
    sub32 = sub("3.2 華人詩歌五件事（LIFE 歷史文化型）",
                "<p>下表取自英維基；<b>不是完整的華人聖詩史</b>。</p>"
                + table(["項目", "意思（維基）", "經文例", "本站詩例", "證據 · 查證連結"], r32)
                + callout("界線：", "華人原創詩、詩作者與中文詩本編號，本站尚未核對，不在此列。", "warn"),
                block_tag="科型專屬 · LIFE")
    s3 = t + "\n" + table31(r31) + "\n" + sub32

    c1 = hymn_card("上主是我堅固堡壘", "A Mighty Fortress Is Our God", "hymn_most_0131", [
        ("站內詩題", "上主是我堅固堡壘（站內詩庫）"), ("詞與曲", "維基：路德 1527–1529 年間寫詞作曲；曲調 EIN' FESTE BURG"),
        ("英文翻譯", "維基：至少有七十種英文翻譯，也譯成多種語言"), ("中文版本", "中文詩本編號與譯者：待核")],
        vf("路德、翻譯數目") + "：見 " + L_MF,
        extra_note=PEND_CARD)
    c2 = hymn_card("普天之下萬民萬族", "All People That on Earth Do Dwell", "hymn_most_0001", [
        ("站內詩題", "普天之下萬民萬族（站內詩庫）"), ("曲調", "OLD HUNDREDTH（維基：出自日內瓦詩篇集第二版）"),
        ("作曲", "維基：一般歸於 Louis Bourgeois"), ("中文版本", "中文詩本編號與譯者：待核")],
        vf("曲調來源") + "：見 " + L_OH + " " + L_GENEVA,
        extra_note=PEND_CARD)
    r41 = [
        ["上主是我堅固堡壘（0131）", "外來的詩進入中文詩本；中文版本本站待核", "英維基 A Mighty Fortress", evc(1, [L_MF])],
        ["普天之下萬民萬族（0001）", "日內瓦詩篇集的曲在中文教會也被唱；中文版本待核", "英維基 Old Hundredth", evc(1, [L_OH])],
    ]
    sub41 = sub("4.1 站內兩首：外來的詩，中文版本待核", table(["聖詩", "看點", "備註", "證據 · 查證連結"], r41))
    sub42 = sub("4.2 三個觀察重點", """<ol>
<li><strong>合編，不是單一宗派。</strong>維基說《普天頌讚》由六個宗派合編。<span class="ev l1">可核對</span></li>
<li><strong>編委要求一定比例的中國曲調。</strong>維基說至少 10%，並曾徵集新曲。<span class="ev l1">可核對</span></li>
<li><strong>華人教會的詩，有外來的，也有本地的。</strong>本站只核對了外來的那一部分。<span class="ev l2">詮釋</span></li>
</ol>""")
    f4 = flow(steps4(("看來源", "外來或本地"), ("看詩本", "哪一版"), ("看曲調", "中國或外來"), ("看作者", "待核")), "#0f766e")
    s4 = f4 + "\n" + c1 + "\n" + c2 + "\n" + sub41 + "\n" + sub42

    s5 = std_s5(
        "Hymns of Universal Praise、Christianity in China、A Mighty Fortress Is Our God、Old Hundredth、Genevan Psalter（英維基）；詩 96:1（和合本）。",
        "「合編」「中國曲調」「外來與本地」等教學提醒；站內兩首詩的對照。",
        "華人原創詩與作者；中文詩本編號與譯者；各時期的中文詩本；中國以外的華人教會；影片與錄音。",
        ['<a href="E02-2-asian-churches.html">E02.2 亞洲教會（站內）</a>', '<a href="E02-6-ethnomusicology.html">E02.6 民族音樂學（站內）</a>',
         '<a href="E01-4-mission-history.html">E01.4 宣教史（站內）</a>', '<a href="../prisms/prism_10_mission.html">十五看法 · 10 宣教（站內）</a>',
         '<a href="../prisms/prism_07_history.html">十五看法 · 07 歷史（站內）</a>', '<a href="../yt_library.html">聖詩影音庫（站內）</a>'],
        [wiki_li("Hymns of Universal Praise", "Hymns_of_Universal_Praise", OK), wiki_li("Christianity in China", "Christianity_in_China", OK),
         wiki_li("A Mighty Fortress Is Our God", "A_Mighty_Fortress_Is_Our_God", OK), wiki_li("Old Hundredth", "Old_Hundredth", OK),
         wiki_li("Genevan Psalter", "Genevan_Psalter", OK)],
        ['<span class="pending">影片待補</span> 本科尚未挑選影片'],
        ["本科講義（PDF／投影片） %s" % ev(3, "待製作"), "《普天頌讚》三版對照表（可列印） %s" % ev(3, "待製作")],
        ["華人聖詩 · Chinese hymnody", "普天頌讚 · HUP", "合編 · Ecumenical", "中國曲調 · Chinese tunes", "景教 · Church of the East",
         "愛丁堡宣教大會 · Edinburgh 1910", "本地化 · Indigenization", "詩本 · Hymnal", "譯本 · Translation", "教會 · Church"],
        ["年份與數字以維基為準，本站未另核對。",
         "維基也說，中國基督徒人數的估計有爭議；本頁不談數字。",
         '<span class="pending">待核</span> 華人原創詩與作者；各時期的中文詩本；中文詩本編號與譯者。'])

    s6 = std_s6(steps4(("看", "練習 A：問來源"), ("玩", "配對小遊戲"), ("說", "練習 B：討論"), ("備", "練習 C：備課")),
                ("① 練習 A：問來源 · 5 分鐘 · 個人", "選你教會常唱的三首詩，各寫下：是外來的還是本地寫的？你怎麼知道？哪裡查？",
                 "我的三首與答案……"),
                ("② 配對小遊戲：這句話說的是什麼？", "答案取自 3.2 與維基 Hymns of Universal Praise、Christianity in China（第一層「可核對」）。"),
                ("③ 練習 B：小組討論 · 10 分鐘 · 小組", "你們教會的詩本是哪一本？出版於哪一年？有沒有中國曲調？", "我們的討論記錄……"),
                ("④ 練習 C：備課 · 20 分鐘 · 教者", "設計一個 15 分鐘活動：讓學員查自己詩本的出版年份，與維基《普天頌讚》三版對照。"),
                '<a href="E02-2-asian-churches.html">打開 E02.2 亞洲教會 →</a>',
                [("《普天頌讚》首版哪一年出版？", "1936 年。"),
                 ("編委要求中國曲調至少佔多少？", "10%。"),
                 ("合編宗派有多少個？", "六個。"),
                 ("維基說基督徒（東方教會）7 世紀到哪個朝代？", "唐朝。")],
                [("E02-2-asian-churches.html", "同門 · 下一科", "E02.2 亞洲教會", "鄰近的亞洲教會"),
                 ("E02-6-ethnomusicology.html", "同門 · 延伸", "E02.6 民族音樂學", "學術的看法"),
                 ("B03-2-indigenization.html", "跨門 · 文字", "B03.2 本土化", "詩歌怎樣本地化")] + STD_NEXT_TAIL)
    pairs = [("1936 年出版、由六個宗派合編的華人聖詩集", "普天頌讚"), ("編委要求至少 10% 屬於哪種曲調？", "中國曲調"),
             ("維基說基督教（東方教會）7 世紀到哪個朝代的中國？", "唐朝"), ("1910 年間接推動合編的大會在哪個城市？", "愛丁堡"),
             ("華人原創詩的細節，本站標註什麼？", "待核")]
    opts = ["普天頌讚", "中國曲調", "唐朝", "愛丁堡", "待核"]
    return finish(p, s1, s2, s3, s4, s5, s6, pairs, opts)
