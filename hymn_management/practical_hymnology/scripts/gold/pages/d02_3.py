# -*- coding: utf-8 -*-
from pagekit import *
from mini import mk

FILE = "D02-3-band-accompaniment.html"

L_ACC = W("英維基 Accompaniment", "Accompaniment")
L_ENS = W("英維基 Musical ensemble", "Musical_ensemble")
L_CWM = W("英維基 Contemporary worship music", "Praise_and_worship_music")
L_PIANO = W("英維基 Piano", "Piano")
L_ORGAN = W("英維基 Pipe organ", "Pipe_organ")
L_BA = W("英維基 Blessed Assurance", "Blessed_Assurance")
L_PL = W("英維基 Take My Hand, Precious Lord", "Precious_Lord,_Take_My_Hand")
B_1CH15 = bib("代上 15:16", "1 Chronicles 15:16")


def build():
    S = dict(
        code="D02.3", door="WORSHIP", zh="樂隊與伴奏", en="Band and Accompaniment", type="WORSHIP 教會禮儀型", typezh="教會禮儀型",
        lens="看法 04 音樂 · 08 禮儀", route="站內路線：福音與宣教（待編號）",
        lead="司琴與樂手怎樣支持會眾唱詩？這一科只講五樣：伴奏是什麼、樂器的選擇、樂隊、敬拜樂隊的形式、事奉的心；再用站內兩首詩，看看伴奏與詩歌怎樣互相成全。",
        hook="我們唱「有福的確據」的時候，維基說，這首詩的曲調，是 Knapp 在鋼琴上彈出來的；Crosby 聽了，說出了第一句。",
        w1=("Blessed assurance, Jesus is mine!", "站內詩頁題為「有福的確據」，曲 ASSURANCE（本站詩庫）。只引首句，不引全文。"),
        yt="Blessed+Assurance+hymn+piano+accompaniment", ytname="有福的確據（鋼琴伴奏）",
        w3=("大衛吩咐利未人的首領，從他們的弟兄中派歌唱的人，用琵琶、琴、鈸作樂，揚起聲音，大發喜樂。", "代上 15:16", B_1CH15),
        w4=("Accompaniment is the musical part which provides the rhythmic and/or harmonic support for the melody.",
            "伴奏是為旋律提供節奏與和聲支持的音樂部分。", L_ACC), w4name="伴奏",
        nb=[("D02.2 敬拜團", "團隊", "D02-2-worship-team.html"), ("D02.4 音響與舞台技術", "聲音的另一面", "D02-4-sound-stage-technology.html"),
            ("D02.5 排練", "一起練", "D02-5-rehearsal.html"), ("A03.1 鋼琴與管風琴", "鍵盤的基本功", "A03-1-piano-organ.html"),
            ("A03.3 合奏與樂隊", "合奏的基本功", "A03-3-ensemble-band.html"), ("A04 編曲與伴奏", "怎樣配伴奏", "A04-arranging-accompaniment.html")],
        center="你在這裡 · 樂隊與伴奏", caption="樂隊與伴奏在教會門的事奉區：旁邊是敬拜團隊、音響、排練，也連到鍵盤、合奏與編曲。方塊都可以點。",
        intro=("<p><strong>樂隊與伴奏（Band and Accompaniment）</strong>這一科問的是：司琴與樂手怎樣用琴與樂器，支持會眾唱詩？"
               "代上 15:16 說：「用琵琶、琴、鈸作樂，揚起聲音，大發喜樂」。本科只取五樣：<b>伴奏、樂器的選擇、樂隊、敬拜樂隊、事奉的心</b>。樂器基本功見 A03，編曲見 A04。</p>"),
        three=[("為什麼要學", "伴奏做得好，會眾放心唱；做得不好，會眾反被帶亂。知道伴奏的角色，才知道自己在支持誰。"),
               ("學完你能做什麼", "能說出伴奏是什麼；能說出為什麼單一伴奏常用鍵盤或吉他；能說出敬拜樂隊的基本形式；能說出一首詩的伴奏與旋律的關係。"),
               ("這科不做什麼", "不教樂器技巧；不評價任何敬拜風格；不替任何教會定樂隊的編制。")],
        who=[("小白", "先聽一首你熟悉的詩的伴奏，只聽伴奏，不聽主旋律。"),
             ("教者", "用 4.1 的兩首詩，讓學員說說「伴奏在這裡做了什麼」。"),
             ("學者", "想核對，請看第 5 段與英維基各條目。")],
        f2=(("聽", "聽伴奏"), ("配", "配樂器"), ("合", "合在一起"), ("事", "事奉的心")),
        warn="伴奏與樂隊的做法，各教會因人數、樂器與傳統而不同；本頁只列維基的基本事實，不替任何教會定編制，也不評價任何風格。",
        t32="伴奏與樂隊五件事", r32intro="下表取自英維基；<b>只取最基本的事實</b>，不是樂隊訓練教材。",
        tree=[("伴奏", ["定義", "樂器"]), ("樂隊", ["合奏", "敬拜樂隊"]), ("詩例", ["鋼琴", "福音詩"])],
        r31=[
            ["伴奏<div class=\"en-s\">Accompaniment</div>", "維基：為旋律或主題提供節奏與和聲支持的音樂部分", "代上 15:16", "有福的確據", evc(1, [L_ACC, B_1CH15])],
            ["單一伴奏的樂器", "維基：一位樂手伴奏時，常用鋼琴、管風琴或吉他，因為這些樂器能同時彈和弦與低音", "—", "—", evc(1, [L_ACC])],
            ["樂隊<div class=\"en-s\">Musical ensemble</div>", "維基：一群演奏器樂或歌唱的人，通常有一個固定的名稱", "—", "—", evc(1, [L_ENS])],
            ["敬拜樂隊<div class=\"en-s\">Contemporary worship music</div>", "維基：當代敬拜音樂通常由敬拜樂隊或讚美團帶領，以吉他或鋼琴為主", "—", "—", evc(1, [L_CWM])],
            ["事奉的心", "代上 15:16 記錄大衛派歌唱的人與樂器；連到今日伴奏者的事奉，是教學上的詮釋", "代上 15:16", "—", evc(2, [B_1CH15], "詮釋")],
        ],
        r32=[
            ["鍵盤<div class=\"en-s\">Piano</div>", "維基：鋼琴是按鍵使槌敲弦發聲的鍵盤樂器", "—", "—", evc(1, [L_PIANO], "可核對")],
            ["管風琴<div class=\"en-s\">Pipe organ</div>", "維基：管風琴是以加壓空氣通過管子、由鍵盤選管發聲的樂器", "—", "—", evc(1, [L_ORGAN], "可核對")],
            ["伴奏的角色", "維基：在主調音樂中，清楚的人聲旋律由從屬的和弦來支持", "—", "—", evc(1, [L_ACC], "可核對")],
            ["有福的確據的來歷", "維基：1873 年，Knapp 在鋼琴上彈新曲調，Crosby 聽了說出「Blessed assurance; Jesus is mine」", "—", "有福的確據", evc(1, [L_BA], "可核對")],
            ["親愛主牽我手的曲調", "維基：Dorsey 的詞；音樂改編自 George N. Allen 的曲調 Maitland", "—", "親愛主，牽我手", evc(1, [L_PL], "可核對")],
        ],
        bound_h="界線：", bound_t="各教會的伴奏方式與樂隊編制不同，本頁不評價任何風格或編制；只取維基的基本事實，不是樂器教材。",
        cards=[
            dict(zh="有福的確據", en="Blessed Assurance, Jesus Is Mine!", id="hymn_most_0079", rows=[
                ("題目", "Blessed Assurance, Jesus Is Mine!（本站詩庫題中文「有福的確據」）"),
                ("詞", "Fanny Crosby，1873 年（維基）"),
                ("曲", "Phoebe Knapp，1873 年（維基）；本站詩庫曲名 ASSURANCE"),
                ("與伴奏的關係", "維基：曲調是 Knapp 在鋼琴上彈出的")],
                ver=vf("詞與曲的來歷") + "：見 " + L_BA + "。",
                note="維基說，當時 Knapp 家正在安裝管風琴，管風琴未完成，Knapp 用鋼琴彈出新曲調；這是「伴奏與詩歌一起誕生」的例子。"),
            dict(zh="親愛主，牽我手", en="Take My Hand, Precious Lord", id="hymn_most_0094", rows=[
                ("題目", "Take My Hand, Precious Lord（本站詩庫題中文「親愛主，牽我手」）"),
                ("詞", "Thomas A. Dorsey（維基）"),
                ("曲", "維基：Dorsey 改編自 George N. Allen 的曲調 Maitland"),
                ("類型", "維基稱為福音詩（gospel song）")],
                ver=vf("來歷") + "：見 " + L_PL + "。",
                note="維基說，這是福音詩，音樂改編自一首已有的聖詩曲調；可以用它說明「同一曲調有不同的伴奏與風格」。"),
        ],
        t41="站內兩首：伴奏與詩歌",
        r41=[["有福的確據（0079）", "曲調在鋼琴上誕生；伴奏與詩歌一起成形", "維基：Knapp 在鋼琴上彈出曲調", evc(1, [L_BA])],
             ["親愛主，牽我手（0094）", "福音詩；音樂改編自既有曲調", "維基：Dorsey 改編 Maitland", evc(1, [L_PL])]],
        obs=[("伴奏是支持，不是主角。", "維基說，伴奏為旋律提供節奏與和聲的支持。", "l1"),
             ("曲調可以在琴上誕生。", "維基說，《有福的確據》的曲調是 Knapp 在鋼琴上彈出的。", "l1"),
             ("伴奏是一種事奉。", "把代上 15:16 連到今日的伴奏者，是教學上的詮釋，不是維基的記載。", "l2")],
        l1="Accompaniment、Musical ensemble、Contemporary worship music、Piano、Pipe organ、Blessed Assurance、Take My Hand, Precious Lord（英維基）；代上 15:16（和合本）。",
        l2="「伴奏是一種事奉」等教學說明；詩與伴奏練習的對應。",
        l3="各教會的樂隊編制；各詩的具體伴奏譜；影片；教學的課時安排。",
        internal=[("D02-2-worship-team.html", "D02.2 敬拜團（站內）"), ("D02-4-sound-stage-technology.html", "D02.4 音響與舞台技術（站內）"),
                  ("A04-arranging-accompaniment.html", "A04 編曲與伴奏（站內）"), ("../prisms/prism_04_music.html", "十五看法 · 04 音樂（站內）"),
                  ("../prisms/prism_08_liturgy.html", "十五看法 · 08 禮儀（站內）"), ("../yt_library.html", "聖詩影音庫（站內）")],
        wiki=[("Accompaniment", "Accompaniment"), ("Musical ensemble", "Musical_ensemble"), ("Contemporary worship music", "Praise_and_worship_music"), ("Piano", "Piano"), ("Pipe organ", "Pipe_organ")],
        card_name="伴奏與樂隊檢視卡（可列印）",
        terms=["伴奏 · Accompaniment", "樂隊 · Ensemble", "敬拜樂隊 · Worship band", "司琴 · Accompanist", "鍵盤 · Keyboard", "和弦 · Chord",
               "低音 · Bass line", "節奏 · Rhythm", "鋼琴 · Piano", "管風琴 · Pipe organ"],
        bounds=["尚未有已核實的影片；請自行搜尋判斷。",
                "各教會的編制不同，本頁不替任何教會定論。",
                '<span class="pending">待核</span> 各詩的具體伴奏譜。'],
        f6=(("聽", "練習 A：聽伴奏"), ("玩", "配對小遊戲"), ("說", "練習 B：討論"), ("備", "練習 C：備課")),
        ex=(("① 練習 A：聽伴奏 · 5 分鐘 · 個人", "聽〈有福的確據〉的伴奏，寫下伴奏做的一件事，與一個你想問的問題。", "我的一句話……"),
            ("② 配對小遊戲：這句話說的是什麼？", "答案取自 3.2 與維基 Accompaniment、Musical ensemble、Contemporary worship music（第一層「可核對」）。"),
            ("③ 練習 B：小組討論 · 10 分鐘 · 小組", "伴奏者怎樣才不搶了會眾的聲音？我們教會目前最需要什麼樣的伴奏？（討論，沒有標準答案）", "我們的討論記錄……"),
            ("④ 練習 C：備課 · 20 分鐘 · 教者", "設計一個 15 分鐘活動：用〈有福的確據〉與〈親愛主，牽我手〉，帶學員比較兩首詩的伴奏方式。結尾說明：各教會編制不同。"),
            '<a href="D02-5-rehearsal.html">打開 D02.5 排練 →</a>',
            [("D02-4-sound-stage-technology.html", "同區 · 下一科", "D02.4 音響與舞台技術", "聲音的另一面"),
             ("D02-2-worship-team.html", "同區 · 前科", "D02.2 敬拜團", "團隊"),
             ("A04-arranging-accompaniment.html", "延伸", "A04 編曲與伴奏", "怎樣配伴奏")]),
        qa=[("伴奏是什麼？", "為旋律提供節奏與和聲支持的音樂部分。"), ("單一伴奏常用哪些樂器？", "鋼琴、管風琴或吉他。"),
            ("誰在鋼琴上彈出了有福的確據的曲調？", "Phoebe Knapp。"), ("本頁替教會定樂隊編制嗎？", "不定。")],
        pairs=[("為旋律提供支持", "伴奏"), ("一群演奏或歌唱的人", "樂隊"), ("敬拜音樂常由什麼帶領", "敬拜樂隊"),
               ("在鋼琴上彈出曲調的人", "Phoebe Knapp"), ("改編 Maitland 曲調的人", "Dorsey")],
    )
    return mk(S)
