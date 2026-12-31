# -*- coding: utf-8 -*-
from pagekit import *
from mini import mk

FILE = "A01-5-harmony.html"

L_HAR = W("英維基 Harmony", "Harmony")
L_CHOR = W("英維基 Chorale", "Chorale")
L_PRA = W("英維基 Praise to the Lord, the Almighty", "Praise_to_the_Lord,_the_Almighty")
L_NOW = W("英維基 Now Thank We All Our God", "Now_Thank_We_All_Our_God")
B_ROM15 = bib("羅 15:6", "Romans 15:6")
B_PS33 = bib("詩 33:3", "Psalm 33:3")


def build():
    S = dict(
        code="A01.5", door="MUSIC", zh="和聲", en="Harmony", type="MUSIC 音樂技術型", typezh="音樂技術型",
        lens="看法 04 音樂 · 05 曲調", route="站內路線：音樂技術（待編號）",
        lead="好幾個音同時響起，就有了和聲。這一科只講五樣：和聲、和弦、和弦進行、協和、四部合唱；再用站內兩首詩，看看和聲怎樣托著旋律。",
        hook="我們唱「赞美全能神」（Praise to the Lord, the Almighty）的時候，唱的是 Joachim Neander 1680 年的詩；維基說 Bach 曾用這個曲調寫過一首聖詠清唱劇。",
        w1=("Praise to the Lord, the Almighty, the King of creation", "Joachim Neander 詩的英譯首句（Catherine Winkworth 英譯，1863 年，公有領域）。站內詩頁題為「赞美全能神」，曲名 LOBE DEN HERREN。"),
        yt="Praise+to+the+Lord+the+Almighty+Lobe+den+Herren+hymn", ytname="Praise to the Lord, the Almighty",
        w3=("一心一口榮耀神─我們主耶穌基督的父！", "羅 15:6", B_ROM15),
        w4=("In music, harmony is the concept of combining different sounds in order to create new, distinct musical ideas.",
            "在音樂中，和聲是把不同的聲音結合起來，造出新而不同的音樂想法的概念。", L_HAR), w4name="和聲",
        nb=[("A01.1 讀譜", "認識五線譜", "A01-1-score-reading.html"), ("A01.2 樂理", "音階與調", "A01-2-music-theory.html"),
            ("A01.3 節奏", "拍子與速度", "A01-3-rhythm.html"), ("A01.4 音程", "兩音之間", "A01-4-intervals.html"),
            ("A01.6 曲式", "詩歌的結構", "A01-6-musical-form.html"), ("A02.2 合唱", "一起唱", "A02-2-choral-singing.html")],
        center="你在這裡 · 音疊在一起", caption="和聲在音樂門的樂理一側：旁邊是讀譜、樂理、節奏、音程與曲式，也連到合唱。方塊都可以點。",
        intro=("<p><strong>和聲（Harmony）</strong>這一科問的是：幾個音一起響起時，怎樣聽、怎樣叫？維基說，和聲是把不同聲音結合起來，造出新的音樂想法；"
               "它同時有「垂直」（音疊音）與「水平」（時間先後）兩面。本科只取五樣：<b>和聲、和弦、和弦進行、協和、四部合唱</b>。"
               "音與音的距離見 A01.4，怎樣合唱見 A02.2。</p>"),
        three=[("為什麼要學", "會眾唱詩常有四部和聲；知道和聲是什麼，才聽得出一首詩「托」在什麼上面。"),
               ("學完你能做什麼", "能說出和聲、和弦、和弦進行的基本意思；能說出四部合唱是哪四部；能指出一首詩的某處是旋律還是和聲。"),
               ("這科不做什麼", "不教和聲學的規則與作曲；不談爵士和弦的細節；不評論哪個編曲較好。")],
        who=[("小白", "先聽一遍開場詩，再只哼最高的一條線，想想少了什麼。"),
             ("教者", "用 4.1 的兩首詩，讓學員比較「只唱旋律」和「四部同唱」的分別。"),
             ("學者", "想核對，請看第 5 段與英維基各條目。")],
        f2=(("聽", "先聽整首"), ("分", "分出旋律"), ("找", "找出和弦"), ("合", "四部同唱")),
        warn="這裡只講和聲最基本的意思；和聲的規則與風格差異很大，細節請以樂理教材與老師為準。",
        t32="和聲五詞", r32intro="下表取自英維基；<b>只取最基本的意思</b>，不是完整的和聲學。",
        tree=[("和聲", ["垂直", "水平"]), ("和弦", ["三和弦", "和弦進行"]), ("合唱", ["協和", "四部 SATB"])],
        r31=[
            ["和聲<div class=\"en-s\">Harmony</div>", "把不同聲音結合起來，造出新的音樂想法；有垂直與水平兩面", "羅 15:6", "赞美全能神", evc(1, [L_HAR, B_ROM15])],
            ["和弦<div class=\"en-s\">Chord</div>", "把個別的音疊起來而成；三個成員的叫三和弦", "—", "—", evc(1, [L_HAR])],
            ["和弦進行<div class=\"en-s\">Chord progression</div>", "把和弦一個接一個，造出較大的結構", "—", "—", evc(1, [L_HAR])],
            ["協和<div class=\"en-s\">Consonance</div>", "和聲理論的核心概念，定義在歷史上不同，常與簡單的頻率比相連", "—", "—", evc(1, [L_HAR])],
            ["四部合唱<div class=\"en-s\">Four-part, SATB</div>", "維基：十七世紀末，為 SATB 四種聲部寫的四部編曲成為標準", "詩 33:3", "今齊來感謝神", evc(1, [L_CHOR, B_PS33])],
        ],
        r32=[
            ["和聲", "維基：把不同的聲音結合起來，造出新而不同的音樂想法；兼有垂直與水平兩面", "羅 15:6", "—", evc(1, [L_HAR, B_ROM15], "可核對")],
            ["和弦與和弦進行", "維基：和聲的研究是把個別的音疊成和弦，再把和弦接成和弦進行", "—", "—", evc(1, [L_HAR], "可核對")],
            ["協和", "維基：和聲的感知，大部分是辨認與處理協和；協和的定義在歷史上有變", "—", "—", evc(1, [L_HAR], "可核對")],
            ["聖詠", "維基：聖詠（chorale）原指路德會聖詩的曲調；常配上和聲，通常是四部和聲", "—", "—", evc(1, [L_CHOR], "可核對")],
            ["四部和聲", "維基：到十七世紀末，為 SATB 聲部寫的四部編曲已成標準", "詩 33:3", "今齊來感謝神", evc(1, [L_CHOR, B_PS33], "可核對")],
        ],
        bound_h="界線：", bound_t="本表不教和聲規則，也不評論各種風格；只取維基開頭與「聖詠」條的基本說明。",
        cards=[
            dict(zh="赞美全能神", en="Praise to the Lord, the Almighty", id="hymn_most_0109", rows=[
                ("詞", "Joachim Neander，1680 年出版的德文詩；英譯 Catherine Winkworth，1863 年（維基）"),
                ("曲", "LOBE DEN HERREN；維基：1665 年已出版，很可能源自民間曲調"),
                ("經文", "維基：詩文意譯詩篇 103 與 150 篇"),
                ("和聲", "維基：Bach 以此聖詠為基礎，寫了清唱劇 BWV 137（1725 年）")],
                ver=vf("詩與曲的歷史") + "：見 " + L_PRA,
                note="維基只說 Bach 用此聖詠寫了清唱劇，沒有說站內版本的四部和聲出自何人；本站不作斷言。"),
            dict(zh="今齊來感謝神", en="Now Thank We All Our God", id="hymn_most_0103", rows=[
                ("詞", "Martin Rinkart，約 1636 年的德文詩；英譯 Catherine Winkworth（維基）"),
                ("曲", "NUN DANKET ALL；維基：Johann Crüger 1647 年出版"),
                ("背景", "維基：Rinkart 在三十年戰爭期間，在 Eilenburg 作牧師"),
                ("和聲", "本科暫無該詩和聲的專條")],
                ver=vf("詩與曲的歷史") + "：見 " + L_NOW + "；" + vf("聖詠與四部和聲") + "：見 " + L_CHOR,
                note="維基說這首詩原是飯前的短禱，寫作日期有爭議；本站不作裁決。"),
        ],
        t41="站內兩首：路德會聖詠傳統的詩",
        r41=[["赞美全能神（0109）", "Bach 曾以其曲調寫清唱劇；詩意譯詩篇 103、150", "維基：1680 年詩；1863 年英譯", evc(1, [L_PRA])],
             ["今齊來感謝神（0103）", "德文聖詠；曲由 Crüger 1647 年出版；原是飯前短禱", "維基：日期有爭議", evc(1, [L_NOW, L_CHOR])]],
        obs=[("和聲有垂直，也有水平。", "維基說和聲同時關乎「音疊音」與「時間先後」，並與旋律、曲式相連。", "l1"),
             ("同一個曲調，可以有不同的和聲。", "維基說赞美全能神的曲調有多種版本；站內版本用哪一種四部和聲，本站沒有核實。", "l1"),
             ("四部和聲是會眾聽到的「厚度」。", "怎樣聽出這份厚度，是教學上的說明，不是維基的記載。", "l2")],
        l1="Harmony、Chorale、Praise to the Lord, the Almighty、Now Thank We All Our God（英維基）；羅 15:6、詩 33:3（和合本）。",
        l2="「四部和聲是會眾聽到的厚度」等教學說明；詩與和聲的對應。",
        l3="站內兩首詩的四部和聲由誰編；各版本和聲的差異；影片；教學的課時安排。",
        internal=[("A01-4-intervals.html", "A01.4 音程（站內）"), ("A01-6-musical-form.html", "A01.6 曲式（站內）"),
                  ("A02-2-choral-singing.html", "A02.2 合唱（站內）"), ("../prisms/prism_04_music.html", "十五看法 · 04 音樂（站內）"),
                  ("../prisms/prism_05_tune.html", "十五看法 · 05 曲調（站內）"), ("../yt_library.html", "聖詩影音庫（站內）")],
        wiki=[("Harmony", "Harmony"), ("Chorale", "Chorale"), ("Praise to the Lord, the Almighty", "Praise_to_the_Lord,_the_Almighty"),
              ("Now Thank We All Our God", "Now_Thank_We_All_Our_God")],
        card_name="旋律與和聲聽辨卡（可列印）",
        terms=["和聲 · Harmony", "和弦 · Chord", "三和弦 · Triad", "和弦進行 · Chord progression", "協和 · Consonance", "不協和 · Dissonance",
               "四部和聲 · Four-part harmony", "聖詠 · Chorale", "旋律 · Melody", "伴奏 · Accompaniment"],
        bounds=["尚未有已核實的影片；請自行搜尋判斷。",
                "站內兩首詩的四部和聲出處本站沒有核實。",
                '<span class="pending">待核</span> 各版本和聲的差異；兩首詩和聲的編者。'],
        f6=(("聽", "練習 A：分旋律"), ("玩", "配對小遊戲"), ("說", "練習 B：討論"), ("備", "練習 C：備課")),
        ex=(("① 練習 A：分旋律 · 5 分鐘 · 個人", "播放或彈奏《赞美全能神》，先只唱最高的一條旋律，再和別人一起唱四部，寫下兩者的分別。", "我聽到的分別……"),
            ("② 配對小遊戲：這句話說的是什麼？", "答案取自 3.2 與維基 Harmony、Chorale（第一層「可核對」）。"),
            ("③ 練習 B：小組討論 · 10 分鐘 · 小組", "會眾只唱旋律好，還是唱四部好？各有什麼好處？（討論，沒有標準答案）", "我們的討論記錄……"),
            ("④ 練習 C：備課 · 20 分鐘 · 教者", "設計一個 15 分鐘活動：用《赞美全能神》與羅 15:6，帶學員感受「眾聲合一」。結尾說明：和聲的規則請以樂理教材為準。"),
            '<a href="A01-6-musical-form.html">打開 A01.6 曲式 →</a>',
            [("A01-6-musical-form.html", "同門 · 下一科", "A01.6 曲式", "詩歌的結構"),
             ("A02-2-choral-singing.html", "跨科 · 聲樂", "A02.2 合唱", "一起唱"),
             ("A01-4-intervals.html", "同門 · 前一科", "A01.4 音程", "兩音之間")]),
        qa=[("維基說和聲有哪兩面？", "垂直與水平。"), ("維基說 Bach 用赞美全能神的聖詠寫了哪一類作品？", "清唱劇。"),
            ("SATB 是幾部合唱？", "四部。"), ("《今齊來感謝神》的曲，維基說誰在 1647 年出版？", "Johann Crüger。")],
        pairs=[("把不同聲音結合起來造出新音樂想法的概念", "和聲"), ("維基說 Bach 以赞美全能神的聖詠寫了", "清唱劇"),
               ("SATB 是幾部和聲", "四部"), ("1647 年出版《今齊來感謝神》曲調的人", "Johann Crüger"),
               ("維基說赞美全能神的詩意譯哪兩篇詩篇？", "103 與 150")],
    )
    return mk(S)
