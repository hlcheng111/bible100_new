# -*- coding: utf-8 -*-
from pagekit import *
from mini import mk

FILE = "E03-11-mental-health-pastoral-care.html"

L_MH = W("英維基 Mental health", "Mental_health")
L_DEP = W("英維基 Depression (mood)", "Depression__mood_")
L_LONE = W("英維基 Loneliness", "Loneliness")
L_PAST = W("英維基 Pastoral care", "Pastoral_care")
L_LAMENT = W("英維基 Lament", "Lament")
L_PS22 = W("英維基 Psalm 22", "Psalm_22")
L_PRECIOUS = W("英維基 Take My Hand, Precious Lord", "Precious_Lord__Take_My_Hand")
L_DEAR = W("英維基 Dear Lord and Father of Mankind", "Dear_Lord_and_Father_of_Mankind")
B_PS425 = bib("詩 42:5", "Psalm 42:5")
B_PS22 = bib("詩 22:1", "Psalm 22:1")


def build():
    S = dict(
        code="E03.11", door="LIFE", zh="心理健康與教牧關懷", en="Mental Health and Pastoral Care", type="LIFE 歷史文化型", typezh="歷史文化型",
        lens="看法 12 牧養 · 01 經文", route="站內路線：教會歷史（待編號）",
        lead="情緒低落、孤單、疲憊，不是軟弱，也不一定是不夠信。這一科只講五樣：心理健康、抑鬱、孤獨、教牧關懷、哀歌；再用站內兩首詩，看看詩歌怎樣陪伴受苦的人。本頁是陪伴的入門，不是醫療建議。",
        hook="我們唱「親愛主，牽我手」的時候，維基說，作者 Dorsey 是在妻子與初生兒子相繼離世後寫下這首詩。",
        w1=("Precious Lord, take my hand", "站內詩頁題為「親愛主，牽我手」，曲 PRECIOUS LORD（本站詩庫）。這首詩的版權狀況未核實，本頁只列標題，不引歌詞。"),
        yt="pastoral+care+mental+health+church+lament+hymn", ytname="教牧關懷與聖詩",
        w3=("我的心哪，你為何憂悶？為何在我裡面煩躁？應當仰望神，因我還要稱讚他；他笑臉幫助我，我的神。", "詩 42:5", B_PS425),
        w4=("Pastoral care refers to the relationship between a minister and their congregation or community.",
            "教牧關懷，在宗教事奉中，指牧者與會眾或社群之間的關係。", L_PAST), w4name="教牧關懷",
        nb=[("E03.7 情緒與壓力", "情緒與壓力", "E03-7-emotion-stress.html"), ("E03.6 苦難與盼望", "苦難與盼望", "E03-6-suffering-hope.html"),
            ("E03.5 衰老與死亡", "衰老與死亡", "E03-5-ageing-death.html"), ("E03.8 饒恕與感恩", "饒恕與感恩", "E03-8-forgiveness-gratitude.html"),
            ("E03.12 長者記憶事工", "長者事工", "E03-12-memory-ministry-with-the-elderly.html"), ("E03.10 時間管理", "時間管理", "E03-10-time-management.html")],
        center="你在這裡 · 心理健康與教牧關懷", caption="心理健康與教牧關懷在人生區：旁邊是情緒與壓力、苦難與盼望、衰老與死亡，也連到饒恕與感恩、長者記憶事工與時間管理。方塊都可以點。",
        intro=("<p><strong>心理健康與教牧關懷（Mental Health and Pastoral Care）</strong>這一科問的是：教會怎樣陪伴受苦的人？"
               "詩 42:5 說：「我的心哪，你為何憂悶？……應當仰望神」。本科只取五樣：<b>心理健康、抑鬱、孤獨、教牧關懷、哀歌</b>。情緒與壓力見 E03.7，苦難與盼望見 E03.6。</p>"
               "<p><b>重要：</b>本頁不是醫療、診斷或治療建議。若你或身邊的人有嚴重的情緒困擾或自傷念頭，請盡快聯絡當地的專業人員或緊急服務。</p>"),
        three=[("為什麼要學", "唱詩的人之中，有人正在受苦；了解陪伴的基本態度，才不會用一句詩或一節經文就打發人。"),
               ("學完你能做什麼", "能說出心理健康與教牧關懷的基本意思；能說出聖經有哀歌；知道何時需要轉介專業人員。"),
               ("這科不做什麼", "不提供診斷、藥物或治療建議；不把情緒困擾簡化為信心不足；不取代專業人員。")],
        who=[("小白", "先學會陪伴：聆聽，不急著勸；若覺得需要專業協助，鼓勵對方尋求。"),
             ("教者", "用 4.1 的兩首詩，讓學員說說「詩歌可以陪伴人，但不能取代專業」。"),
             ("學者", "想核對，請看第 5 段與英維基各條目。")],
        f2=(("聽", "先聆聽"), ("陪", "陪伴"), ("讀", "讀詩篇"), ("轉", "必要時轉介")),
        warn="本頁只列維基的基本定義與經文，不是醫療、診斷或治療建議。若有嚴重的情緒困擾或自傷念頭，請盡快聯絡當地專業人員或緊急服務。",
        t32="心理健康與教牧關懷五件事", r32intro="下表取自英維基與經文；<b>只取最基本的定義</b>，不是臨床資料。",
        tree=[("狀態", ["心理健康", "抑鬱"]), ("陪伴", ["孤獨", "教牧"]), ("聖經", ["哀歌", "詩篇"])],
        r31=[
            ["心理健康<div class=\"en-s\">Mental health</div>", "維基：包括情緒、心理與社交的福祉，影響思考、感知與行為", "—", "—", evc(1, [L_MH])],
            ["抑鬱<div class=\"en-s\">Depression</div>", "維基：情緒低落、對活動排斥的心理狀態；可能有多種起因，也可能是對失去親人等事件的正常暫時反應", "詩 42:5", "—", evc(1, [L_DEP, B_PS425])],
            ["孤獨<div class=\"en-s\">Loneliness</div>", "維基：對實際或感知到的社交孤立的不愉快情緒反應；大多數人一生中都曾有暫時的孤獨", "—", "—", evc(1, [L_LONE])],
            ["教牧關懷<div class=\"en-s\">Pastoral care</div>", "維基：在宗教事奉中，指牧者與會眾或社群的關係；醫療場所也指對病人、訪客與員工的情緒與靈性支持", "—", "親愛主，牽我手", evc(1, [L_PAST])],
            ["哀歌<div class=\"en-s\">Lament</div>", "維基：對悲傷強烈的表達，常以音樂、詩歌形式出現；最古老的文學形式之一", "詩 22:1", "—", evc(1, [L_LAMENT, B_PS22])],
        ],
        r32=[
            ["詩篇 22 篇", "維基：詩篇 22 篇是一個人向神呼求拯救，後十節轉為感謝；猶太、東正、天主教、聖公會、路德宗的禮儀都經常使用", "詩 22:1", "—", evc(1, [L_PS22, B_PS22], "可核對")],
            ["Dorsey 與這首詩", "維基：Dorsey 在 1932 年妻子與初生兒子相繼離世後，寫下〈親愛主，牽我手〉的歌詞", "—", "親愛主，牽我手", evc(1, [L_PRECIOUS], "可核對")],
            ["〈聽主微聲〉的來歷", "維基：詞取自 Whittier 的長詩，Garrett Horder 於 1884 年改編；英國多用 Repton 曲調，美國多用 Rest", "—", "聽主微聲", evc(1, [L_DEAR], "可核對")],
            ["抑鬱的普遍程度", "維基：截至 2020 年，約影響全球 3.5% 人口（約 2.8 億人）", "—", "—", evc(1, [L_DEP], "可核對")],
            ["各教會的牧養與轉介資源", "各地教會與專業機構的資源不同；本頁沒有可核對的專條", "—", "—", evc(3, [], "待查證")],
        ],
        bound_h="界線：", bound_t="本頁不是醫療、診斷或治療建議，也不取代專業人員；各地的牧養與轉介資源暫無可核對的專條，標為待查證。",
        cards=[
            dict(zh="親愛主，牽我手", en="Take My Hand, Precious Lord", id="hymn_most_0094", rows=[
                ("題目", "Take My Hand, Precious Lord（本站詩庫題中文「親愛主，牽我手」）"),
                ("詞", "Thomas A. Dorsey（維基）"),
                ("來歷", "維基：Dorsey 在 1932 年妻子與初生兒子相繼離世後寫下歌詞"),
                ("曲", "維基：Dorsey 改編自 George N. Allen 的曲調 Maitland")],
                ver=vf("來歷") + "：見 " + L_PRECIOUS + "。",
                note="這首詩的版權狀況未核實，本頁只列標題與維基的事實，不引歌詞；教學時請以敬重的態度對待作者的喪親經歷。"),
            dict(zh="聽主微聲", en="Dear Lord and Father of Mankind", id="hymn_most_0166", rows=[
                ("題目", "Dear Lord and Father of Mankind（本站詩庫題中文「聽主微聲」）"),
                ("詞", "維基：取自 John Greenleaf Whittier 的長詩 The Brewing of Soma"),
                ("改編", "維基：Garrett Horder 於 1884 年的 Congregational Hymns 中改編"),
                ("曲", "維基：英國多用 Repton（Parry），美國多用 Rest（Maker）")],
                ver=vf("來歷") + "：見 " + L_DEAR + "。",
                note="維基說，這首詩末段常漸強唱出；詩的內容與安靜有關，連到陪伴是教學上的詮釋。"),
        ],
        t41="站內兩首：陪伴與安靜",
        r41=[["親愛主，牽我手（0094）", "在喪親的痛苦中寫成", "維基：Dorsey；1932 年", evc(1, [L_PRECIOUS])],
             ["聽主微聲（0166）", "從長詩改編為詩歌", "維基：Whittier；Horder 1884", evc(1, [L_DEAR])]],
        obs=[("教牧關懷是牧者與會眾的關係。", "維基說，教牧關懷指牧者與會眾或社群之間的關係，醫療場所也包括情緒與靈性支持。", "l1"),
             ("聖經有哀歌。", "維基說，哀歌是對悲傷強烈的表達，是最古老的文學形式之一；詩篇 22 篇是一例。", "l1"),
             ("詩歌可以陪伴，但不能取代專業。", "這是教學上的詮釋與界線提醒。", "l2")],
        l1="Mental health、Depression (mood)、Loneliness、Pastoral care、Lament、Psalm 22、Take My Hand, Precious Lord、Dear Lord and Father of Mankind（英維基）；詩 42:5、詩 22:1（和合本）。",
        l2="「詩歌可以陪伴，但不能取代專業」等教學說明；詩與陪伴的對應。",
        l3="各地牧養與轉介資源；各教會的實務；影片；個別情況的處理，請由專業人員判斷。",
        internal=[("E03-7-emotion-stress.html", "E03.7 情緒與壓力（站內）"), ("E03-6-suffering-hope.html", "E03.6 苦難與盼望（站內）"),
                  ("E03-12-memory-ministry-with-the-elderly.html", "E03.12 長者記憶事工（站內）"), ("../prisms/prism_12_pastoral.html", "十五看法 · 12 牧養（站內）"),
                  ("../prisms/prism_01_scripture.html", "十五看法 · 01 經文（站內）"), ("../yt_library.html", "聖詩影音庫（站內）")],
        wiki=[("Mental health", "Mental_health"), ("Depression (mood)", "Depression__mood_"), ("Loneliness", "Loneliness"), ("Pastoral care", "Pastoral_care"), ("Lament", "Lament"), ("Psalm 22", "Psalm_22"), ("Grief", "Grief"), ("Hospice", "Hospice")],
        card_name="教牧關懷檢視卡（可列印）",
        terms=["心理健康 · Mental health", "抑鬱 · Depression", "孤獨 · Loneliness", "教牧關懷 · Pastoral care", "哀歌 · Lament", "悲傷 · Grief",
               "陪伴 · Companionship", "聆聽 · Listening", "轉介 · Referral", "安慰 · Comfort"],
        bounds=["尚未有已核實的影片；請自行搜尋判斷。",
                "本頁不是醫療、診斷或治療建議；有嚴重困擾請聯絡專業人員或緊急服務。",
                '<span class="pending">待核</span> 各地牧養與轉介資源。'],
        f6=(("想", "練習 A：回想"), ("玩", "配對小遊戲"), ("說", "練習 B：討論"), ("備", "練習 C：備課")),
        ex=(("① 練習 A：回想 · 5 分鐘 · 個人", "想一個曾經陪伴過你的人，寫下他做了什麼讓你覺得被陪伴。", "我的一句話……"),
            ("② 配對小遊戲：這句話說的是什麼？", "答案取自 3.2 與維基 Mental health、Loneliness、Pastoral care、Lament（第一層「可核對」）。"),
            ("③ 練習 B：小組討論 · 10 分鐘 · 小組", "陪伴受苦的人，哪些話不適合說？哪些態度更有幫助？什麼時候需要鼓勵對方尋求專業協助？（討論，沒有標準答案）", "我們的討論記錄……"),
            ("④ 練習 C：備課 · 20 分鐘 · 教者", "設計一個 15 分鐘活動：用詩 42:5 與一首詩，練習聆聽。結尾說明：本課不是醫療建議，必要時請轉介專業人員。"),
            '<a href="E03-7-emotion-stress.html">打開 E03.7 情緒與壓力 →</a>',
            [("E03-7-emotion-stress.html", "同區 · 相關", "E03.7 情緒與壓力", "情緒"),
             ("E03-6-suffering-hope.html", "同區 · 相關", "E03.6 苦難與盼望", "苦難"),
             ("E03-12-memory-ministry-with-the-elderly.html", "同區 · 下一科", "E03.12 長者記憶事工", "長者")]),
        qa=[("教牧關懷是什麼？", "牧者與會眾或社群之間的關係。"), ("哀歌是什麼？", "對悲傷強烈的表達。"),
            ("本頁是醫療建議嗎？", "不是。"), ("有嚴重困擾怎麼辦？", "請聯絡當地專業人員或緊急服務。")],
        pairs=[("對悲傷強烈的表達", "哀歌"), ("對社交孤立的不愉快反應", "孤獨"), ("牧者與會眾的關係", "教牧關懷"),
               ("情緒低落的心理狀態", "抑鬱"), ("詩 42:5 我的心哪為何憂悶", "仰望神")],
    )
    return mk(S)
