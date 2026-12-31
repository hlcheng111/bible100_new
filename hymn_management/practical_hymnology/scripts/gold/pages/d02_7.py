# -*- coding: utf-8 -*-
from pagekit import *
from mini import mk

FILE = "D02-7-teamwork.html"

L_TEAM = W("英維基 Teamwork", "Teamwork")
L_KOIN = W("英維基 Koinonia", "Koinonia")
L_INTER = W("英維基 Interpersonal relationship", "Interpersonal_relationship")
L_ENS = W("英維基 Musical ensemble", "Musical_ensemble")
L_FAW = W("英維基 John Fawcett (theologian)", "John_Fawcett_(theologian)")
L_CHF = W("英維基 The Church's One Foundation", "The_Church's_One_Foundation")
B_EPH416 = bib("弗 4:16", "Ephesians 4:16")


def build():
    S = dict(
        code="D02.7", door="WORSHIP", zh="團隊合作", en="Teamwork", type="WORSHIP 教會禮儀型", typezh="教會禮儀型",
        lens="看法 09 教會 · 12 牧養", route="站內路線：福音與宣教（待編號）",
        lead="崇拜不是一個人的表演，而是許多人各按各職。這一科只講五樣：團隊合作、共同目標、溝通、團契、各按各職；再用站內兩首詩，看看合一的主題。",
        hook="我們唱「福哉主愛聖徒」的時候，維基說，作者 Fawcett 是在決定留在小教會、不去倫敦大教會之後，寫下這首詩的。",
        w1=("Blest be the tie that binds", "站內詩頁題為「福哉主愛聖徒」，曲 DENNIS（本站詩庫）。Fawcett 為十八世紀英國牧師，此句屬公有領域，只引首句。"),
        yt="church+worship+team+communication+teamwork", ytname="敬拜團隊的合作",
        w3=("全身都靠他連絡得合式，百節各按各職，照著各體的功用彼此相助，便叫身體漸漸增長，在愛中建立自己。", "弗 4:16", B_EPH416),
        w4=("Teamwork is the collaborative effort of a group to achieve a common goal or to complete a task in an effective and efficient way.",
            "團隊合作，是一群人為了共同目標、有效率地完成任務而做的合作努力。", L_TEAM), w4name="團隊合作",
        nb=[("D02.5 排練", "一起準備", "D02-5-rehearsal.html"), ("D02.6 領袖培訓", "培育", "D02-6-leadership-training.html"),
            ("D02.4 音響與舞台技術", "影音配合", "D02-4-sound-stage-technology.html"), ("D02.2 敬拜團", "團隊", "D02-2-worship-team.html"),
            ("D01.5 會眾參與", "與會眾同行", "D01-5-congregational-participation.html"), ("D02.8 教會音樂行政", "行政配合", "D02-8-music-ministry-administration.html")],
        center="你在這裡 · 團隊合作", caption="團隊合作在教會門的事奉區：旁邊是排練、領袖培訓、音響與舞台，也連到敬拜團隊、會眾參與與行政。方塊都可以點。",
        intro=("<p><strong>團隊合作（Teamwork）</strong>這一科問的是：聖樂事奉的人怎樣彼此配搭？"
               "弗 4:16 說：「百節各按各職，照著各體的功用彼此相助」。本科只取五樣：<b>團隊合作、共同目標、溝通、團契、各按各職</b>。排練見 D02.5，音響見 D02.4。</p>"),
        three=[("為什麼要學", "再好的個人，若各自為政，崇拜也會亂；知道怎樣配搭，每個人才能放心做好自己的一份。"),
               ("學完你能做什麼", "能說出團隊合作的基本意思；能說出溝通為什麼重要；能說出團契與一般團隊的差別。"),
               ("這科不做什麼", "不教管理學的細節；不評價任何團隊；不替教會定組織架構。")],
        who=[("小白", "先想一次崇拜，列出你看得到與看不到的事奉者。"),
             ("教者", "用 4.1 的兩首詩，讓學員說說「合一在這首詩裡怎樣表達」。"),
             ("學者", "想核對，請看第 5 段與英維基各條目。")],
        f2=(("同", "同一目標"), ("通", "彼此溝通"), ("分", "各按各職"), ("合", "合在一起")),
        warn="團隊的組成與運作，各教會因規模、傳統與人手而不同；本頁只列維基的基本事實與經文，不替任何教會定組織。",
        t32="團隊合作五件事", r32intro="下表取自英維基與經文；<b>只取最基本的事實</b>，不是管理教材。",
        tree=[("團隊", ["目標", "溝通"]), ("教會", ["團契", "各職"]), ("詩例", ["愛的聯繫", "合一"])],
        r31=[
            ["團隊合作<div class=\"en-s\">Teamwork</div>", "維基：一群人為共同目標，有效率地完成任務的合作努力", "弗 4:16", "福哉主愛聖徒", evc(1, [L_TEAM, B_EPH416])],
            ["共同目標與角色", "維基：團隊需要清楚的角色分工；共同目標能增加凝聚力", "—", "—", evc(1, [L_TEAM])],
            ["溝通<div class=\"en-s\">Communication</div>", "維基：團隊成員需要有效溝通，以克服障礙、化解衝突、避免混亂", "—", "—", evc(1, [L_TEAM])],
            ["團契<div class=\"en-s\">Koinonia</div>", "維基：基督徒之間、並與基督之間的連結，指基督徒群體的凝聚", "—", "—", evc(1, [L_KOIN])],
            ["各按各職", "弗 4:16 說百節各按各職，彼此相助，使身體在愛中建立自己", "弗 4:16", "—", evc(1, [B_EPH416])],
        ],
        r32=[
            ["人際關係<div class=\"en-s\">Interpersonal relationship</div>", "維基：兩人或以上之間的社會聯繫；關係在親密度、持續時間等方面各有不同", "—", "—", evc(1, [L_INTER], "可核對")],
            ["樂團<div class=\"en-s\">Musical ensemble</div>", "維基：一群演奏或演唱音樂的人，通常有一個固定的名稱", "—", "—", evc(1, [L_ENS], "可核對")],
            ["Fawcett 與這首詩", "維基：1782 年寫成，是他最有名的詩；起因是他決定留在原來的小教會", "—", "福哉主愛聖徒", evc(1, [L_FAW], "可核對")],
            ["講員與主領的溝通", "崇拜前，講員與主領怎樣交換信息，是各教會的做法；本頁沒有可核對的專條", "—", "—", evc(3, [], "待查證")],
            ["跨界團隊的配搭", "把弗 4:16 連到音樂、影音、行政等不同職事的配搭，是教學上的詮釋", "弗 4:16", "—", evc(2, [B_EPH416], "詮釋")],
        ],
        bound_h="界線：", bound_t="各教會的團隊運作不同，本頁不替任何教會定組織；講員與主領的溝通方式暫無可核對的專條，標為待查證。",
        cards=[
            dict(zh="福哉主愛聖徒", en="Blest Be the Tie That Binds", id="hymn_most_0063", rows=[
                ("題目", "Blest Be the Tie That Binds（本站詩庫題中文「福哉主愛聖徒」）"),
                ("詞", "John Fawcett（1739–1817），英國浸信會神學家、牧師與聖詩作者（維基）"),
                ("來歷", "維基：1782 年寫成，是他最有名的詩"),
                ("曲", "DENNIS（本站詩庫）")],
                ver=vf("作者的來歷") + "：見 " + L_FAW + "。",
                note="維基沒有這首詩單獨的條目；以上來自作者條目。題目中的「聯繫」可連到團契的主題，是教學上的詮釋。"),
            dict(zh="教會獨一的根基", en="The Church's One Foundation", id="hymn_most_0061", rows=[
                ("題目", "The Church's One Foundation（本站詩庫題中文「教會獨一的根基」）"),
                ("詞", "Samuel John Stone，1860 年代寫成（維基）"),
                ("背景", "維基：是對南非教會分裂的回應，收入《使徒信經十二首詩》，對應「聖而公之教會，聖徒相通」一條"),
                ("曲", "維基：常配 Samuel Sebastian Wesley 的 Aurelia")],
                ver=vf("來歷") + "：見 " + L_CHF + "。",
                note="維基說這首詩寫於教會內部爭議的背景之下；這提醒我們，合一不是自然發生的，這是教學上的詮釋。"),
        ],
        t41="站內兩首：合一與聯繫",
        r41=[["福哉主愛聖徒（0063）", "作者決定留在小教會後寫成", "維基：作者條目，1782 年", evc(1, [L_FAW])],
             ["教會獨一的根基（0061）", "寫於南非教會分裂的背景", "維基：1860 年代，Stone 所作", evc(1, [L_CHF])]],
        obs=[("團隊要有共同目標。", "維基說，共同目標能增加凝聚力。", "l1"),
             ("各按各職。", "弗 4:16 說百節各按各職，彼此相助。", "l1"),
             ("合一需要用心。", "從 0061 的背景提醒我們，合一不是自然發生的，這是教學上的詮釋。", "l2")],
        l1="Teamwork、Koinonia、Interpersonal relationship、Musical ensemble、John Fawcett (theologian)、The Church's One Foundation（英維基）；弗 4:16（和合本）。",
        l2="「合一需要用心」等教學說明；詩與團契的對應。",
        l3="講員與主領溝通的做法；影音團隊配合的細節；影片；各教會的組織方式。",
        internal=[("D02-5-rehearsal.html", "D02.5 排練（站內）"), ("D02-6-leadership-training.html", "D02.6 領袖培訓（站內）"),
                  ("D02-4-sound-stage-technology.html", "D02.4 音響與舞台技術（站內）"), ("../prisms/prism_09_church.html", "十五看法 · 09 教會（站內）"),
                  ("../prisms/prism_12_pastoral.html", "十五看法 · 12 牧養（站內）"), ("../yt_library.html", "聖詩影音庫（站內）")],
        wiki=[("Teamwork", "Teamwork"), ("Koinonia", "Koinonia"), ("Interpersonal relationship", "Interpersonal_relationship"), ("Musical ensemble", "Musical_ensemble"), ("John Fawcett (theologian)", "John_Fawcett_(theologian)"), ("The Church's One Foundation", "The_Church's_One_Foundation")],
        card_name="團隊合作檢視卡（可列印）",
        terms=["團隊 · Team", "合作 · Cooperation", "共同目標 · Common goal", "溝通 · Communication", "團契 · Koinonia", "角色 · Role",
               "合一 · Unity", "配搭 · Fitting together", "肢體 · Body", "衝突 · Conflict"],
        bounds=["尚未有已核實的影片；請自行搜尋判斷。",
                "各教會的團隊運作不同，本頁不替任何教會定論。",
                '<span class="pending">待核</span> 講員與主領溝通的做法。'],
        f6=(("想", "練習 A：回想"), ("玩", "配對小遊戲"), ("說", "練習 B：討論"), ("備", "練習 C：備課")),
        ex=(("① 練習 A：回想 · 5 分鐘 · 個人", "回想一次與別人配搭得好的事奉，寫下是什麼讓這次順暢。", "我的一句話……"),
            ("② 配對小遊戲：這句話說的是什麼？", "答案取自 3.2 與維基 Teamwork、Koinonia、Interpersonal relationship（第一層「可核對」）。"),
            ("③ 練習 B：小組討論 · 10 分鐘 · 小組", "我們的崇拜前，哪些信息最容易漏掉？可以怎樣補上？（討論，沒有標準答案）", "我們的討論記錄……"),
            ("④ 練習 C：備課 · 20 分鐘 · 教者", "設計一個 15 分鐘活動：用弗 4:16 讓學員畫出自己所屬團隊的「各按各職」。結尾說明：各教會做法不同。"),
            '<a href="D02-8-music-ministry-administration.html">打開 D02.8 教會音樂行政 →</a>',
            [("D02-8-music-ministry-administration.html", "同區 · 下一科", "D02.8 教會音樂行政", "行政"),
             ("D02-6-leadership-training.html", "同區 · 前科", "D02.6 領袖培訓", "培育"),
             ("D02-2-worship-team.html", "延伸", "D02.2 敬拜團", "團隊")]),
        qa=[("團隊合作是什麼？", "一群人為共同目標有效率地完成任務。"), ("弗 4:16 說什麼？", "百節各按各職，彼此相助，在愛中建立自己。"),
            ("0061 寫於什麼背景？", "南非教會分裂的背景。"), ("本頁替教會定組織嗎？", "不定。")],
        pairs=[("為共同目標合作", "團隊合作"), ("基督徒之間的連結", "團契"), ("克服障礙化解衝突", "溝通"),
               ("百節各按各職", "弗 4:16"), ("決定留下後寫成的詩", "福哉主愛聖徒")],
    )
    return mk(S)
