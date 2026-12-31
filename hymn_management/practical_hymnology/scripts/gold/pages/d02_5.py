# -*- coding: utf-8 -*-
from pagekit import *
from mini import mk

FILE = "D02-5-rehearsal.html"

L_REH = W("英維基 Rehearsal", "Rehearsal")
L_SIGHT = W("英維基 Sight-reading", "Sight-reading")
L_COND = W("英維基 Conducting", "Conducting")
L_CHOIR = W("英維基 Choir", "Choir")
L_ENS = W("英維基 Musical ensemble", "Musical_ensemble")
L_RISEN = W("英維基 Christ the Lord Is Risen Today", "Christ_the_Lord_Is_Risen_Today")
L_AG = W("英維基 Amazing Grace", "Amazing_Grace")
B_COL323 = bib("西 3:23", "Colossians 3:23")


def build():
    S = dict(
        code="D02.5", door="WORSHIP", zh="排練", en="Rehearsal", type="WORSHIP 教會禮儀型", typezh="教會禮儀型",
        lens="看法 08 禮儀 · 13 教育", route="站內路線：福音與宣教（待編號）",
        lead="排練不是多唱幾遍，而是把許多人的準備協調成一次敬拜。這一科只講五樣：排練是什麼、排練與練習、初排、彩排、從心裡做；再用站內兩首詩，看看排練時要留意什麼。",
        hook="我們唱「基督耶穌今復生」的時候，維基說，每句後面的「哈利路亞」是後來才加上去的，可能是為了配合常用的曲調。",
        w1=("Christ the Lord is risen today", "站內詩頁題為「基督耶穌今復生」，曲 LLANFAIR（本站詩庫）。只引首句，不引全文。"),
        yt="church+choir+rehearsal+tips+worship+team", ytname="詩班與敬拜團隊排練",
        w3=("無論做什麼，都要從心裡做，像是給主做的，不是給人做的。", "西 3:23", B_COL323),
        w4=("A rehearsal is an activity in the performing arts that occurs as preparation for a performance.",
            "排練是表演藝術中，為了一次表演而做的準備活動。", L_REH), w4name="排練",
        nb=[("D02.2 敬拜團", "團隊", "D02-2-worship-team.html"), ("D02.3 樂隊與伴奏", "伴奏", "D02-3-band-accompaniment.html"),
            ("D02.7 團隊合作", "合作", "D02-7-teamwork.html"), ("A02.3 指揮", "指揮的基本功", "A02-3-conducting.html"),
            ("A01.1 讀譜", "讀譜", "A01-1-score-reading.html"), ("D02.1 詩班事工", "詩班", "D02-1-choir-ministry.html")],
        center="你在這裡 · 排練", caption="排練在教會門的事奉區：旁邊是敬拜團隊、樂隊、團隊合作，也連到指揮、識譜與詩班事工。方塊都可以點。",
        intro=("<p><strong>排練（Rehearsal）</strong>這一科問的是：一群人怎樣有效地準備一次敬拜？"
               "西 3:23 說：「無論做什麼，都要從心裡做，像是給主做的」。本科只取五樣：<b>排練、排練與練習、初排、彩排、從心裡做</b>。指揮見 A02.3，團隊合作見 D02.7。</p>"),
        three=[("為什麼要學", "準備不足，敬拜時容易亂；準備過度，反而失去自然。知道排練在做什麼，才知道怎樣安排時間。"),
               ("學完你能做什麼", "能說出排練與個人練習的差別；能說出初排與彩排各做什麼；能列出一次排練的簡單流程。"),
               ("這科不做什麼", "不教指揮技巧；不替任何教會定排練時數；不把排練當成屬靈表現的指標。")],
        who=[("小白", "先回想你上一次參與排練，印象最深的是哪一刻。"),
             ("教者", "用 4.1 的兩首詩，讓學員說說「排練時這首詩最需要留意哪裡」。"),
             ("學者", "想核對，請看第 5 段與英維基各條目。")],
        f2=(("備", "備好"), ("排", "排流程"), ("練", "練難處"), ("合", "合在一起")),
        warn="排練的長短與方式，各教會因人數、場地與傳統而不同；本頁只列維基的基本事實，不替任何教會定排練時數，也不評價任何排練方式。",
        t32="排練五件事", r32intro="下表取自英維基；<b>只取最基本的事實</b>，不是排練教材。",
        tree=[("排練", ["是什麼", "與練習"]), ("階段", ["初排", "彩排"]), ("詩例", ["復活節", "恩典"])],
        r31=[
            ["排練<div class=\"en-s\">Rehearsal</div>", "維基：為一次表演做的準備活動，確保所有細節都準備好並互相協調", "西 3:23", "基督耶穌今復生", evc(1, [L_REH, B_COL323])],
            ["排練與練習", "維基：個人準備叫練習；與樂團一起練叫排練；排練通常指團體活動", "—", "—", evc(1, [L_REH])],
            ["初排", "維基：音樂的初期排練，常集中處理困難的段落", "—", "—", evc(1, [L_REH])],
            ["彩排<div class=\"en-s\">Dress rehearsal</div>", "維基：音樂的彩排是表演前的最後一次排練，通常把整首完整演出", "—", "—", evc(1, [L_REH])],
            ["從心裡做", "西 3:23 說像是給主做的；連到排練的態度，是教學上的詮釋", "西 3:23", "—", evc(2, [B_COL323], "詮釋")],
        ],
        r32=[
            ["規模可大可小", "維基：排練可以只有兩個人，也可以有一百多位演奏者與合唱團", "—", "—", evc(1, [L_REH], "可核對")],
            ["視奏<div class=\"en-s\">Sight-reading</div>", "維基：讀並演奏、演唱自己沒看過、沒學過的樂譜", "—", "—", evc(1, [L_SIGHT], "可核對")],
            ["指揮<div class=\"en-s\">Conducting</div>", "維基：指揮的主要職責包括詮釋樂譜、定速度、確保各聲部準確進入", "—", "—", evc(1, [L_COND], "可核對")],
            ["「基督耶穌今復生」的哈利路亞", "維基：每句後的 Alleluia 是後來由不知名者加上的，可能是為配合常用曲調 Easter Hymn", "—", "基督耶穌今復生", evc(1, [L_RISEN], "可核對")],
            ["「奇異恩典」的來歷", "維基：1779 年出版，英國牧師 John Newton 所作", "—", "奇異恩典", evc(1, [L_AG], "可核對")],
        ],
        bound_h="界線：", bound_t="各教會的排練方式不同，本頁不替任何教會定時數；只取維基的基本事實。「團隊靈修」的做法暫無可核對的專條，標為待查證。",
        cards=[
            dict(zh="基督耶穌今復生", en="Christ the Lord Is Risen Today", id="hymn_most_0046", rows=[
                ("題目", "Christ the Lord Is Risen Today（本站詩庫題中文「基督耶穌今復生」）"),
                ("詞", "多數詩節為 Charles Wesley，1739 年（維基）"),
                ("特色", "維基：每句後的「Alleluia」拖長音，是後來由不知名者加上的"),
                ("曲", "維基提到常用曲調 Easter Hymn；本站詩庫標的是 LLANFAIR，兩者不同")],
                ver=vf("來歷") + "：見 " + L_RISEN + "。",
                note="維基說這首詩因為拖長的「Alleluia」而廣為人知；排練時，這些長音的進入與收尾，是教學上值得留意的地方。"),
            dict(zh="奇異恩典", en="Amazing Grace, How Sweet the Sound", id="hymn_most_0121", rows=[
                ("題目", "Amazing Grace, How Sweet the Sound（本站詩庫題中文「奇異恩典」）"),
                ("詞", "John Newton，1779 年出版（維基）"),
                ("主題", "維基：無論犯了什麼罪，赦免與救贖都是可能的"),
                ("狀態", "維基有專條，可核對")],
                ver=vf("來歷") + "：見 " + L_AG + "。",
                note="維基說這首詩是世上唱得最多、錄得最多的聖詩之一；因為太熟，排練時反而容易唱得不留心，這是教學上的提醒。"),
        ],
        t41="站內兩首：排練時要留意什麼",
        r41=[["基督耶穌今復生（0046）", "拖長的 Alleluia 要齊進齊收", "維基：Alleluia 為後來所加", evc(1, [L_RISEN])],
             ["奇異恩典（0121）", "太熟的詩，排練時也要留心", "維基：1779 年，Newton 所作", evc(1, [L_AG])]],
        obs=[("排練是團體的準備。", "維基說，個人準備叫練習，與樂團一起練才叫排練。", "l1"),
             ("彩排是最後一次完整演出。", "維基說，音樂的彩排通常是表演前的最後一次排練，把整首完整演出。", "l1"),
             ("從心裡做。", "把西 3:23 連到排練的態度，是教學上的詮釋，不是維基的記載。", "l2")],
        l1="Rehearsal、Sight-reading、Conducting、Christ the Lord Is Risen Today、Amazing Grace（英維基）；西 3:23（和合本）。",
        l2="「從心裡做」等教學說明；詩與排練練習的對應。",
        l3="團隊靈修的做法；各教會排練的時數與流程；影片；教學的課時安排。",
        internal=[("D02-2-worship-team.html", "D02.2 敬拜團（站內）"), ("D02-7-teamwork.html", "D02.7 團隊合作（站內）"),
                  ("A02-3-conducting.html", "A02.3 指揮（站內）"), ("../prisms/prism_08_liturgy.html", "十五看法 · 08 禮儀（站內）"),
                  ("../prisms/prism_13_learning.html", "十五看法 · 13 教育（站內）"), ("../yt_library.html", "聖詩影音庫（站內）")],
        wiki=[("Rehearsal", "Rehearsal"), ("Sight-reading", "Sight-reading"), ("Conducting", "Conducting"), ("Christ the Lord Is Risen Today", "Christ_the_Lord_Is_Risen_Today"), ("Amazing Grace", "Amazing_Grace")],
        card_name="排練檢視卡（可列印）",
        terms=["排練 · Rehearsal", "練習 · Practice", "初排 · Early rehearsal", "彩排 · Dress rehearsal", "視奏 · Sight-reading", "指揮 · Conducting",
               "速度 · Tempo", "進入 · Entry", "團隊 · Team", "流程 · Run order"],
        bounds=["尚未有已核實的影片；請自行搜尋判斷。",
                "各教會的排練方式不同，本頁不替任何教會定論。",
                '<span class="pending">待核</span> 團隊靈修的做法。'],
        f6=(("想", "練習 A：回想"), ("玩", "配對小遊戲"), ("說", "練習 B：討論"), ("備", "練習 C：備課")),
        ex=(("① 練習 A：回想 · 5 分鐘 · 個人", "回想你上一次的排練，寫下一件做得好的事，與一件想改進的事。", "我的一句話……"),
            ("② 配對小遊戲：這句話說的是什麼？", "答案取自 3.2 與維基 Rehearsal、Sight-reading、Conducting（第一層「可核對」）。"),
            ("③ 練習 B：小組討論 · 10 分鐘 · 小組", "排練時，怎樣才能同時顧到「技巧」與「彼此的關係」？（討論，沒有標準答案）", "我們的討論記錄……"),
            ("④ 練習 C：備課 · 20 分鐘 · 教者", "設計一個 60 分鐘排練流程：先靈修、再初排難處、最後完整走一遍。結尾說明：各教會時數不同。"),
            '<a href="D02-7-teamwork.html">打開 D02.7 團隊合作 →</a>',
            [("D02-6-leadership-training.html", "同區 · 下一科", "D02.6 領袖培訓", "培育"),
             ("D02-4-sound-stage-technology.html", "同區 · 前科", "D02.4 音響與舞台技術", "聲音"),
             ("A02-3-conducting.html", "延伸", "A02.3 指揮", "指揮的基本功")]),
        qa=[("排練與練習有什麼不同？", "個人準備叫練習；團體一起練叫排練。"), ("彩排是什麼？", "表演前的最後一次排練，通常完整演出。"),
            ("初排常做什麼？", "集中處理困難的段落。"), ("本頁替教會定排練時數嗎？", "不定。")],
        pairs=[("為一次表演做的準備", "排練"), ("表演前最後一次排練", "彩排"), ("讀沒看過的樂譜", "視奏"),
               ("定速度、確保進入的人", "指揮"), ("哈利路亞是後來加的", "基督耶穌今復生")],
    )
    return mk(S)
