# -*- coding: utf-8 -*-
from pagekit import *
from mini import mk

FILE = "A06-3-world-music.html"

L_WM = W("英維基 World music", "World_music")
L_ETH = W("英維基 Ethnomusicology", "Ethnomusicology")
L_HGTA = W("英維基 How Great Thou Art", "How_Great_Thou_Art")
L_BUN = W("英維基 Bunessan", "Bunessan")
L_INC = W("英維基 Inculturation", "Inculturation")
B_PS96 = bib("詩 96:1", "Psalm 96:1")
B_REV7 = bib("啟 7:9", "Revelation 7:9")


def build():
    S = dict(
        code="A06.3", door="MUSIC", zh="世界音樂", en="World Music", type="MUSIC 音樂技術型", typezh="音樂技術型",
        lens="看法 04 音樂 · 07 歷史", route="站內路線：音樂技術（待編號）",
        lead="世界各地的人怎樣用自己的音樂敬拜？這一科只講五樣：世界音樂是什麼、民族音樂學、詩歌的旅行、文化化、新歌；再用站內兩首詩，看看一首詩怎樣走過不同的地方。",
        hook="我們唱「祢真偉大」的時候，唱的是從瑞典詩翻成英文再傳開的詩；維基說，原詩是 1885 年瑞典牧師 Carl Boberg 寫的〈O Store Gud〉。",
        w1=("O Lord my God, when I in awesome wonder", "站內詩頁題為「祢真偉大」（本站詩庫）；英文版是 1949 年的意譯，可能仍有版權，本站只引首句。"),
        yt="How+Great+Thou+Art+O+Store+Gud+hymn", ytname="How Great Thou Art",
        w3=("你們要向耶和華唱新歌！全地都要向耶和華歌唱！", "詩 96:1", B_PS96),
        w4=("World music is an English phrase for styles of music from primarily non-English-speaking countries.",
            "世界音樂是一個英文詞，指主要來自非英語國家的各種音樂風格。", L_WM), w4name="世界音樂",
        nb=[("A06.1 聖詩風格", "各種風格", "A06-1-hymn-styles.html"), ("A06.2 民族音樂", "民族的歌", "A06-2-ethnomusicology.html"),
            ("E02.6 民族音樂學", "文化與音樂", "E02-6-ethnomusicology.html"), ("E02.7 文化神學", "文化與信仰", "E02-7-theology-of-culture.html"),
            ("B03.2 本色化", "詩的在地化", "B03-2-indigenization.html"), ("D03.6 本土詩歌與翻譯", "本土的詩", "D03-6-indigenous-hymnody-translation.html")],
        center="你在這裡 · 世界的歌", caption="世界音樂在音樂門的風格區：旁邊是聖詩風格、民族音樂與民族音樂學，也連到文化神學、本色化與本土詩歌。方塊都可以點。",
        intro=("<p><strong>世界音樂（World Music）</strong>這一科問的是：不同地方的音樂，怎樣進入教會的敬拜？維基說，「世界音樂」是一個含義很廣的詞，1980 年代起成為音樂市場的分類；"
               "這個詞也被稱為「來自遠方的地方音樂」。本科只取五樣：<b>世界音樂是什麼、民族音樂學、詩歌的旅行、文化化、新歌</b>。"
               "民族音樂學見 E02.6，本土詩歌見 D03.6。</p>"),
        three=[("為什麼要學", "今天教會的詩，來自許多地方；知道「世界音樂」這個詞的來歷，才不會把別人的音樂當成「異國情調」。"),
               ("學完你能做什麼", "能說出世界音樂這個詞的來歷；能說出民族音樂學是什麼；能說出一首站內詩怎樣從一地傳到另一地；能分辨「傳來」與「自己的」。"),
               ("這科不做什麼", "不評論各地音樂的高下；不教各地音樂的演奏法；不替教會決定用什麼風格。")],
        who=[("小白", "先讀開場詩的第一行，想想這首詩是從哪裡來的。"),
             ("教者", "用 4.1 的兩首詩，讓學員說說「這首詩從哪裡來，怎樣來到我們這裡」。"),
             ("學者", "想核對，請看第 5 段與英維基各條目。")],
        f2=(("問", "從哪裡來"), ("聽", "聽不同的音樂"), ("比", "比較"), ("唱", "唱一首新歌")),
        warn="各地音樂都有自己的價值；本頁只列維基的基本說明，不評高下，也不把任何地方的音樂當成「標準」。",
        t32="世界音樂五件事", r32intro="下表取自英維基；<b>只取最基本的事實</b>，不是世界音樂的全面介紹。",
        tree=[("名稱", ["世界音樂", "民族音樂學"]), ("旅行", ["瑞典詩", "蘇格蘭曲調"]), ("唱新歌", ["萬國", "新歌"])],
        r31=[
            ["世界音樂<div class=\"en-s\">World music</div>", "主要來自非英語國家的各種音樂風格；1980 年代起成為市場分類", "詩 96:1", "祢真偉大", evc(1, [L_WM, B_PS96])],
            ["民族音樂學<div class=\"en-s\">Ethnomusicology</div>", "研究音樂與文化關係的學科", "—", "—", evc(1, [L_ETH])],
            ["詩歌的旅行<div class=\"en-s\">Travelling hymn</div>", "維基：〈祢真偉大〉由瑞典詩譯成英文，並傳到各地", "—", "祢真偉大", evc(1, [L_HGTA])],
            ["曲調的旅行<div class=\"en-s\">Travelling tune</div>", "維基：蘇格蘭蓋爾語聖誕歌的曲調 Bunessan，1930 年代被用於〈Morning Has Broken〉", "—", "破曉的晨曦", evc(1, [L_BUN])],
            ["萬國的歌<div class=\"en-s\">All nations</div>", "啟 7:9 的「各國各族」與詩 96:1 的「新歌」，連到世界各地的歌聲，是詮釋", "啟 7:9", "—", evc(2, [B_REV7, B_PS96], "詮釋")],
        ],
        r32=[
            ["世界音樂", "維基：指主要來自非英語國家的音樂風格；含義廣，沒有統一的定義", "詩 96:1", "—", evc(1, [L_WM, B_PS96], "可核對")],
            ["這個詞的來歷", "維基：據說是民族音樂學家 Robert E. Brown 在 1960 年代初提出；1980 年代成為市場與媒體的分類", "—", "—", evc(1, [L_WM], "可核對")],
            ["民族音樂學", "維基有專條；本站的 E02.6 另作介紹", "—", "—", evc(1, [L_ETH], "可核對")],
            ["〈祢真偉大〉", "維基：據 Carl Boberg 1885 年的瑞典詩〈O Store Gud〉；1949 年由 Stuart K. Hine 意譯為英文", "—", "祢真偉大", evc(1, [L_HGTA], "可核對")],
            ["〈破曉的晨曦〉的曲調", "維基：Bunessan 本是 Mary Macdonald 的蓋爾語聖誕歌曲調；1930 年代被用於〈Morning Has Broken〉", "—", "破曉的晨曦", evc(1, [L_BUN], "可核對")],
        ],
        bound_h="界線：", bound_t="本表不評各地音樂的高下，也不替任何文化定論；詩歌的旅行與「萬國敬拜」的連結屬第二層詮釋。",
        cards=[
            dict(zh="祢真偉大", en="How Great Thou Art", id="hymn_most_0105", rows=[
                ("詞", "維基：據瑞典詩人 Carl Boberg 1885 年的〈O Store Gud〉；1949 年由英國宣教士 Stuart K. Hine 意譯"),
                ("傳開", "維基：由 George Beverly Shea 與 Cliff Barrows 在葛理翰佈道會上推廣"),
                ("靈感", "維基：Boberg 在雷雨過後聽到教堂鐘聲與鳥鳴而寫"),
                ("排名", "維基：2001 年《今日基督教》調查中名列第二，僅次於〈奇異恩典〉")],
                ver=vf("詩的歷史") + "：見 " + L_HGTA,
                note="英文版是 1949 年的意譯，不是逐字翻譯；本站只引維基的說明，不引全文。"),
            dict(zh="破曉的晨曦", en="Morning Has Broken", id="hymn_most_0163", rows=[
                ("詞", "Eleanor Farjeon（本站詩庫標記）"),
                ("曲", "BUNESSAN（本站詩庫與維基）"),
                ("曲調的來歷", "維基：Bunessan 本是蓋爾語聖誕歌 Leanabh an Àigh 的曲調，Mary Macdonald 所用；1930 年代被用於這首詩"),
                ("狀態", "詩本身暫無可核對的專條；本站只引〈Bunessan〉條的曲調說明")],
                ver=vf("曲調的來歷") + "：見 " + L_BUN + "；<span class=\"ev l3\">待查證</span> 詩的寫作背景。",
                note="維基〈Bunessan〉條是村莊的條目，其中有一段講曲調；詩的作者與背景，本站暫未核實。"),
        ],
        t41="站內兩首：走過不同地方的詩",
        r41=[["祢真偉大（0105）", "瑞典詩，英國宣教士意譯，傳到各地", "維基：1885 年；1949 年英譯", evc(1, [L_HGTA])],
             ["破曉的晨曦（0163）", "曲調來自蘇格蘭蓋爾語聖誕歌", "維基：Bunessan；1930 年代", evc(1, [L_BUN])]],
        obs=[("詩可以跨語言傳開。", "維基說〈祢真偉大〉由瑞典詩意譯成英文，再傳到各地。", "l1"),
             ("曲調也會旅行。", "維基說 Bunessan 本是蓋爾語聖誕歌的曲調，後來用在另一首詩上。", "l1"),
             ("世界各地都有自己的歌。", "把這兩首詩連到詩 96:1 的新歌，是教學上的連結，不是維基的記載。", "l2")],
        l1="World music、Ethnomusicology、How Great Thou Art、Bunessan、Inculturation（英維基）；詩 96:1（和合本）。",
        l2="「世界各地都有自己的歌」等教學說明；詩與世界音樂的對應。",
        l3="〈破曉的晨曦〉的寫作背景；各地教會的音樂實況；影片；教學的課時安排。",
        internal=[("A06-1-hymn-styles.html", "A06.1 聖詩風格（站內）"), ("E02-6-ethnomusicology.html", "E02.6 民族音樂學（站內）"),
                  ("D03-6-indigenous-hymnody-translation.html", "D03.6 本土詩歌與翻譯（站內）"), ("../prisms/prism_04_music.html", "十五看法 · 04 音樂（站內）"),
                  ("../prisms/prism_07_history.html", "十五看法 · 07 歷史（站內）"), ("../yt_library.html", "聖詩影音庫（站內）")],
        wiki=[("World music", "World_music"), ("Ethnomusicology", "Ethnomusicology"), ("How Great Thou Art", "How_Great_Thou_Art"),
              ("Bunessan", "Bunessan"), ("Inculturation", "Inculturation")],
        card_name="世界音樂檢視卡（可列印）",
        terms=["世界音樂 · World music", "民族音樂學 · Ethnomusicology", "曲調 · Tune", "翻譯 · Translation", "意譯 · Loose translation", "蓋爾語 · Gaelic",
               "文化化 · Inculturation", "新歌 · New song", "傳統 · Tradition", "風格 · Style"],
        bounds=["尚未有已核實的影片；請自行搜尋判斷。",
                "各地音樂的評價與演奏方法，本站不作判斷。",
                '<span class="pending">待核</span> 〈破曉的晨曦〉的寫作背景；各地教會的音樂實況。'],
        f6=(("問", "練習 A：從哪裡來"), ("玩", "配對小遊戲"), ("說", "練習 B：討論"), ("備", "練習 C：備課")),
        ex=(("① 練習 A：從哪裡來 · 5 分鐘 · 個人", "選一首你教會常唱的詩，查它的詞與曲各從哪裡來，寫一句話。", "我查到的……"),
            ("② 配對小遊戲：這句話說的是什麼？", "答案取自 3.2 與維基 How Great Thou Art、Bunessan（第一層「可核對」）。"),
            ("③ 練習 B：小組討論 · 10 分鐘 · 小組", "從別的地方傳來的詩，與我們自己的歌，在敬拜中怎樣並存？（討論，沒有標準答案）", "我們的討論記錄……"),
            ("④ 練習 C：備課 · 20 分鐘 · 教者", "設計一個 15 分鐘活動：用詩 96:1 與〈祢真偉大〉，帶學員說說「新歌」。結尾說明：各地音樂都有價值，本站不評高下。"),
            '<a href="E02-6-ethnomusicology.html">打開 E02.6 民族音樂學 →</a>',
            [("A06-2-ethnomusicology.html", "同區 · 前科", "A06.2 民族音樂", "民族的歌"),
             ("E02-6-ethnomusicology.html", "跨門 · 歷史", "E02.6 民族音樂學", "文化與音樂"),
             ("D03-6-indigenous-hymnody-translation.html", "跨門 · 教會", "D03.6 本土詩歌與翻譯", "本土的詩")]),
        qa=[("維基說〈祢真偉大〉的原詩是哪國的詩？", "瑞典。"), ("1949 年誰把這首詩意譯為英文？", "Stuart K. Hine。"),
            ("Bunessan 本是什麼歌的曲調？", "蓋爾語聖誕歌。"), ("據說誰提出「世界音樂」這個詞？", "Robert E. Brown。")],
        pairs=[("〈祢真偉大〉原詩的語言", "瑞典文"), ("〈祢真偉大〉的英文意譯者", "Stuart K. Hine"), ("Bunessan 原屬的歌種", "蓋爾語聖誕歌"),
               ("「世界音樂」詞的提出者", "Robert E. Brown"), ("「世界音樂」成為分類的年代", "1980 年代")],
    )
    return mk(S)
