# -*- coding: utf-8 -*-
from pagekit import *
from mini import mk

FILE = "A04-arranging-accompaniment.html"

L_ARR = W("英維基 Arrangement (music)", "Arrangement_(music)")
L_HARM = W("英維基 Harmonization", "Harmonization")
L_ACC = W("英維基 Accompaniment", "Accompaniment")
L_FB = W("英維基 Figured bass", "Figured_bass")
L_DESC = W("英維基 Descant", "Descant")
L_JOYW = W("英維基 Joy to the World", "Joy_to_the_World")
L_SURV = W("英維基 When I Survey the Wondrous Cross", "When_I_Survey_the_Wondrous_Cross")
B_PS149 = bib("詩 149:3", "Psalm 149:3")


def build():
    S = dict(
        code="A04", door="MUSIC", zh="編曲與配樂", en="Arranging & Accompaniment", type="MUSIC 音樂技術型", typezh="音樂技術型",
        lens="看法 04 音樂 · 05 曲調", route="站內路線：音樂技術（待編號）",
        lead="編曲是把一首現成的音樂改成另一個樣子。這一科只講五樣：編曲、和聲、伴奏、通奏低音、高聲部；再用站內兩首詩，看看一首詩的曲調怎樣被改編與配搭。",
        hook="我們唱「普世歡騰，救主降臨！」的時候，常用的曲調是 1848 年的改編本；維基說，那是 Lowell Mason 改編的、據說是韓德爾所作的旋律。",
        w1=("Joy to the world! the Lord is come", "站內詩頁題為「普世歡騰，救主降臨！」，曲 ANTIOCH（本站詩庫）。只引首句，不引全文。"),
        yt="Joy+to+the+World+hymn+ANTIOCH+arrangement", ytname="Joy to the World",
        w3=("願他們跳舞讚美他的名，擊鼓彈琴歌頌他！", "詩 149:3", B_PS149),
        w4=("In music, an arrangement is a musical adaptation of an existing composition.",
            "在音樂裡，編曲是對一首現有作品的改編。", L_ARR), w4name="編曲",
        nb=[("A03.1 鋼琴與風琴", "鍵盤的伴奏", "A03-1-piano-organ.html"), ("A03.2 其他樂器", "各種樂器", "A03-2-other-instruments.html"),
            ("A03.3 合奏與樂隊", "合在一起", "A03-3-ensemble-band.html"), ("A05.1 旋律與和聲寫作", "自己寫曲", "A05-1-melody-harmony-writing.html"),
            ("A01.5 和聲", "和聲的基礎", "A01-5-harmony.html"), ("D02.3 樂隊與伴奏", "崇拜的伴奏", "D02-3-band-accompaniment.html")],
        center="你在這裡 · 改編與伴奏", caption="編曲在音樂門的技術區：旁邊是鋼琴與風琴、其他樂器、合奏與樂隊，也連到旋律與和聲寫作、和聲、樂隊伴奏。方塊都可以點。",
        intro=("<p><strong>編曲與配樂（Arranging）</strong>這一科問的是：一首現成的詩，怎樣被改編、配上和聲與伴奏？維基說，編曲是對現有作品的改編，可以包括重新配和聲、改寫旋律、配器或擴展結構；"
               "詩 149:3 提到跳舞、擊鼓、彈琴。本科只取五樣：<b>編曲、和聲、伴奏、通奏低音、高聲部</b>。和聲基礎見 A01.5，寫曲見 A05.1。</p>"),
        three=[("為什麼要學", "每首詩在不同教會都可能有不同的伴奏；知道編曲在做什麼，才懂得挑選、使用，也尊重原作。"),
               ("學完你能做什麼", "能說出編曲的意思；能說出和聲與伴奏的分別；能說出什麼是高聲部；知道通奏低音是巴洛克時期的伴奏寫法。"),
               ("這科不做什麼", "不教編曲的技術步驟；不教版權處理（見 D04.2）；不評論某一種編曲的好壞。")],
        who=[("小白", "先聽一遍開場詩，再聽另一種編曲，說說哪裡不同。"),
             ("教者", "用 4.1 的兩首詩，讓學員說說「同一個曲調可以有哪些不同的聽感」。"),
             ("學者", "想核對，請看第 5 段與英維基各條目。")],
        f2=(("讀", "讀原曲"), ("改", "改和聲"), ("配", "配伴奏"), ("守", "守住會眾")),
        warn="改編的版權與授權有規定，見 D04.2；本頁只列維基的基本事實，不評論任何一種編曲的好壞。",
        t32="編曲與配樂五件事", r32intro="下表取自英維基；<b>只取最基本的事實</b>，不是編曲手冊。",
        tree=[("改編", ["編曲", "重配和聲"]), ("支持", ["伴奏", "通奏低音"]), ("裝飾", ["高聲部", "詩例"])],
        r31=[
            ["編曲<div class=\"en-s\">Arrangement</div>", "維基：對現有作品的改編；可包括重新配和聲、改寫旋律、配器或擴展結構", "詩 149:3", "普世歡騰，救主降臨！", evc(1, [L_ARR, B_PS149])],
            ["和聲<div class=\"en-s\">Harmonization</div>", "維基：為一條旋律配上和弦的伴奏；重新配和聲是改變原旋律的和聲", "—", "—", evc(1, [L_HARM])],
            ["伴奏<div class=\"en-s\">Accompaniment</div>", "維基：為旋律提供節奏或和聲支持的音樂部分；單一樂器多用鍵盤或吉他", "詩 149:3", "—", evc(1, [L_ACC, B_PS149])],
            ["通奏低音<div class=\"en-s\">Figured bass</div>", "維基：在低音上標數字，表示該彈的音程與和弦；和巴洛克時期的通奏低音關係密切", "—", "—", evc(1, [L_FB])],
            ["高聲部<div class=\"en-s\">Descant</div>", "維基：在聖詩中，高聲部是比主旋律更高的對旋律，通常在最後或倒數第二節唱", "—", "—", evc(1, [L_DESC])],
        ],
        r32=[
            ["編曲的定義", "維基：編曲是對現有作品的改編；和配器不同，配器只是把音符分配給樂器", "—", "—", evc(1, [L_ARR], "可核對")],
            ["編曲的內容", "維基：可包括重新配和聲、旋律改寫、配器或形式發展；也可加入引子、過渡、轉調與結尾", "—", "—", evc(1, [L_ARR], "可核對")],
            ["重新配和聲", "維基：保留原旋律，改變伴隨的和聲，通常為增加趣味或變化", "—", "—", evc(1, [L_HARM], "可核對")],
            ["伴奏", "維基：伴奏可以由一人以鋼琴、管風琴或吉他擔任，也可以由一個合奏團體擔任", "—", "—", evc(1, [L_ACC], "可核對")],
            ["通奏低音", "維基：巴洛克時期（約 1600 至 1750 年）幾乎所有類型都用的即興伴奏；現代音樂中少見", "—", "—", evc(1, [L_FB], "可核對")],
        ],
        bound_h="界線：", bound_t="哪一種編曲「更適合崇拜」，各教會的看法不同；本頁只列維基的定義，不替任何教會定論，也不評各種編曲的好壞。",
        cards=[
            dict(zh="普世歡騰，救主降臨！", en="Joy to the World", id="hymn_most_0029", rows=[
                ("題目", "Joy to the World（本站詩庫）"),
                ("詞", "Isaac Watts，1719 年（維基）"),
                ("曲", "ANTIOCH（本站詩庫）；維基：通常唱 1848 年 Lowell Mason 的改編本，原曲據說屬韓德爾"),
                ("狀態", "維基有專條，可核對")],
                ver=vf("詞與曲的來歷") + "：見 " + L_JOYW + "。",
                note="維基說，這首詩是對詩篇 98 篇與創世記 3 章的基督教詮釋；目前通用的曲調來自 Mason 1848 年編的《The National Psalmist》。"),
            dict(zh="每逢思念奇妙十架", en="When I Survey the Wondrous Cross", id="hymn_most_0045", rows=[
                ("題目", "When I Survey the Wondrous Cross（本站詩庫）"),
                ("詞", "Isaac Watts，1707 年出版於《Hymns and Spiritual Songs》（維基）"),
                ("曲", "HAMBURG（本站詩庫）；維基：通常唱 Rockingham 或 Hamburg 兩種曲調"),
                ("狀態", "維基有專條，可核對")],
                ver=vf("詞與曲的來歷") + "：見 " + L_SURV + "。",
                note="維基說，這首詩在英文聖詩史上很重要，因為它不是只改寫聖經經文；同一首詩可以配不同的曲調。"),
        ],
        t41="站內兩首：同一首詩，可以怎樣被配搭",
        r41=[["普世歡騰，救主降臨！（0029）", "現行的曲調是 Mason 的改編本，是一個編曲的實例", "維基：1848 年；原曲據說屬韓德爾", evc(1, [L_JOYW])],
             ["每逢思念奇妙十架（0045）", "維基說通常配 Rockingham 或 Hamburg；同一首詩可以換曲調", "維基：兩種常用曲調", evc(1, [L_SURV])]],
        obs=[("編曲是改編，不是重寫。", "維基說，編曲是對現有作品的改編，保留原作的核心。", "l1"),
             ("同一首詩可以配不同的曲調。", "維基說〈When I Survey…〉通常配 Rockingham 或 Hamburg；曲調不同，聽感也不同。", "l1"),
             ("改編要為會眾服務。", "把編曲連到詩 149:3 的歌頌與會眾的敬拜，是教學上的詮釋，不是維基的記載。", "l2")],
        l1="Arrangement (music)、Harmonization、Accompaniment、Figured bass、Descant、Joy to the World、When I Survey the Wondrous Cross（英維基）；詩 149:3（和合本）。",
        l2="「改編要為會眾服務」等教學說明；詩與編曲的對應。",
        l3="兩首詩各種編曲的來歷與版權；影片；教學的課時安排。",
        internal=[("A03-1-piano-organ.html", "A03.1 鋼琴與風琴（站內）"), ("A01-5-harmony.html", "A01.5 和聲（站內）"),
                  ("D04-2-copyright-licensing.html", "D04.2 版權與授權（站內）"), ("../prisms/prism_04_music.html", "十五看法 · 04 音樂（站內）"),
                  ("../prisms/prism_05_tune.html", "十五看法 · 05 曲調（站內）"), ("../yt_library.html", "聖詩影音庫（站內）")],
        wiki=[("Arrangement (music)", "Arrangement_(music)"), ("Harmonization", "Harmonization"), ("Accompaniment", "Accompaniment"),
              ("Figured bass", "Figured_bass"), ("Descant", "Descant"), ("Joy to the World", "Joy_to_the_World"),
              ("When I Survey the Wondrous Cross", "When_I_Survey_the_Wondrous_Cross")],
        card_name="編曲與配樂檢視卡（可列印）",
        terms=["編曲 · Arrangement", "和聲 · Harmonization", "重新配和聲 · Reharmonization", "伴奏 · Accompaniment", "通奏低音 · Figured bass", "高聲部 · Descant",
               "配器 · Orchestration", "旋律 · Melody", "對位 · Counterpoint", "改編 · Adaptation"],
        bounds=["尚未有已核實的影片；請自行搜尋判斷。",
                "各種編曲的好壞，本站不作裁決。",
                '<span class="pending">待核</span> 兩首詩各種編曲的來歷與版權。'],
        f6=(("聽", "練習 A：聽不同"), ("玩", "配對小遊戲"), ("說", "練習 B：討論"), ("備", "練習 C：備課")),
        ex=(("① 練習 A：聽不同 · 5 分鐘 · 個人", "聽同一首詩的兩種編曲，寫下一個不同的地方（節奏、伴奏或和聲）。", "我的一句話……"),
            ("② 配對小遊戲：這句話說的是什麼？", "答案取自 3.2 與維基 Arrangement、Harmonization、Descant（第一層「可核對」）。"),
            ("③ 練習 B：小組討論 · 10 分鐘 · 小組", "編曲怎樣才能幫助會眾唱，而不是搶走會眾的注意？（討論，沒有標準答案）", "我們的討論記錄……"),
            ("④ 練習 C：備課 · 20 分鐘 · 教者", "設計一個 15 分鐘活動：用〈普世歡騰，救主降臨！〉的兩種編曲，帶學員比較。結尾說明：改編要留意版權（見 D04.2），各教會的做法不同。"),
            '<a href="A05-1-melody-harmony-writing.html">打開 A05.1 旋律與和聲寫作 →</a>',
            [("A05-1-melody-harmony-writing.html", "同區 · 下一科", "A05.1 旋律與和聲寫作", "自己寫曲"),
             ("A03-3-ensemble-band.html", "同區 · 前科", "A03.3 合奏與樂隊", "合在一起"),
             ("D04-2-copyright-licensing.html", "延伸", "D04.2 版權與授權", "改編的規定")]),
        qa=[("編曲和配器哪個範圍較大？", "編曲；配器只是分配音符給樂器。"), ("聖詩的高聲部通常在哪一節唱？", "最後或倒數第二節。"),
            ("通奏低音是哪個時期的伴奏寫法？", "巴洛克時期。"), ("〈Joy to the World〉通用曲調是誰改編的？", "Lowell Mason（1848 年）。")],
        pairs=[("對現有作品的改編", "編曲"), ("為旋律配上和弦", "和聲"), ("提供節奏或和聲支持的部分", "伴奏"),
               ("在低音上標數字的記譜", "通奏低音"), ("比主旋律更高的對旋律", "高聲部")],
    )
    return mk(S)
