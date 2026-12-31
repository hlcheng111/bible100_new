# -*- coding: utf-8 -*-
from pagekit import *
from mini import mk

FILE = "E03-4-work-money.html"

L_WE = W("英維基 Work ethic", "Work_ethic")
L_STEW = W("英維基 Stewardship (theology)", "Stewardship_(theology)")
L_TITHE = W("英維基 Tithe", "Tithe")
L_GLAD = W("英維基 Washington Gladden", "Washington_Gladden")
L_VOC = W("英維基 Vocation", "Vocation")
L_SG = W("英維基 Social Gospel", "Social_Gospel")
L_FRH = W("英維基 Frances Ridley Havergal", "Frances_Ridley_Havergal")
B_COL3 = bib("西 3:23", "Colossians 3:23")
B_PS24 = bib("詩 24:1", "Psalm 24:1")

SAFETY = ("金級（AI 起草・自動檢查通過・未經人審）。<b>本科只談詩歌與工作、金錢的學習，不是財務、投資、法律、醫療或輔導的建議。</b>"
          "如果你或身邊的人正面對失業、債務、工作壓力或嚴重的困境，請聯絡牧者、有資格的專業人員或當地的支援機構；本站不列任何熱線與機構，以免錯漏。")


def build():
    S = dict(
        code="E03.4", door="LIFE", zh="工作與金錢", en="Work & Money", type="LIFE 人生牧養型", typezh="人生牧養型",
        lens="看法 12 牧養 · 01 經文 · 09 教會", route="站內路線：人生議題（待編號）", note=SAFETY,
        lead="工作與金錢是每天的功課。這一科只講五樣：工作倫理、使命、管家、奉獻、社會福音；再用站內兩首詩，看看詩歌怎樣陪人在工作中事奉。",
        hook="我們唱「與主偕行」的時候，唱的是一位牧者寫的詩；維基說，Washington Gladden 是美國公理會牧師，也是社會福音運動的領袖，寫過數以百計的詩、聖詩與文章。",
        w1=("O Master, let me walk with Thee", "站內詩頁題為「與主偕行」，標為 Washington Gladden（本站詩庫），曲 MARYTON。只引首句；詩已屬公有領域，但本站只引首句。"),
        yt="O+Master+let+me+walk+with+Thee+Maryton+hymn", ytname="O Master, Let Me Walk with Thee",
        w3=("無論做甚麼，都要從心裡做，像是給主做的，不是給人做的，", "西 3:23", B_COL3),
        w4=("Work ethic is a belief that work and diligence have a moral benefit and an inherent ability, virtue, or value to strengthen character and individual abilities.",
            "工作倫理是一種信念：認為工作與勤奮有道德上的益處，並有內在的能力、美德或價值，可以強化品格與個人能力。", L_WE), w4name="工作倫理",
        nb=[("E03.1 人生價值與課題", "人生的大問題", "E03-1-life-values-life-issues.html"), ("E03.2 人際關係", "職場關係", "E03-2-relationships.html"),
            ("E03.3 婚姻與家庭", "家與工作", "E03-3-marriage-family.html"), ("E03.9 品格與領袖", "工作中的品格", "E03-9-character-leadership.html"),
            ("E03.10 時間管理", "工作與時間", "E03-10-time-management.html"), ("E03.11 心理健康", "需要專業時", "E03-11-mental-health-pastoral-care.html")],
        center="你在這裡 · 工作與金錢", caption="工作與金錢在人生門的牧養區：旁邊是人生課題、人際關係、婚姻家庭、品格領袖、時間管理，也連到心理健康。方塊都可以點。",
        intro=("<p><strong>工作與金錢（Work &amp; Money）</strong>這一科問的是：詩歌怎樣陪人面對工作與金錢？維基說，工作倫理是相信工作與勤奮有道德價值；"
               "在基督教神學中，管家（stewardship）說明人對所得的資源有責任。本科只取五樣：<b>工作倫理、使命、管家、奉獻、社會福音</b>。"
               "時間見 E03.10，品格見 E03.9。</p>"),
        three=[("為什麼要學", "多數人每天工作；知道經文與詩歌怎樣看工作與金錢，才不會把工作當成唯一，也不把金錢當成罪。"),
               ("學完你能做什麼", "能說出工作倫理與使命各是什麼；能說出管家與奉獻的基本意思；能說出社會福音是什麼；知道自己什麼時候需要專業協助。"),
               ("這科不做什麼", "不給財務、投資、法律的建議；不評論任何人的收入或奉獻；不替教會決定奉獻的方式。")],
        who=[("小白", "先讀開場詩的第一行，想想你的工作裡，什麼是「與主同行」。"),
             ("教者", "用 4.1 的兩首詩，讓學員說說「我的工作怎樣也是事奉」。"),
             ("學者", "想核對，請看第 5 段與英維基各條目。")],
        f2=(("工", "認真工作"), ("管", "好好管理"), ("獻", "感恩奉獻"), ("求", "必要時求助")),
        warn="工作與金錢的難處，需要牧者與有資格的專業人員陪著走。本頁不是財務、法律或輔導建議；若面對困境，請聯絡當地專業人員與支援機構。",
        t32="工作與金錢五件事", r32intro="下表取自英維基；<b>只取最基本的事實</b>，不是理財手冊。",
        tree=[("工作", ["倫理", "使命"]), ("金錢", ["管家", "奉獻"]), ("社會", ["社會福音"])],
        r31=[
            ["工作倫理<div class=\"en-s\">Work ethic</div>", "維基：相信工作與勤奮有道德上的益處", "西 3:23", "與主偕行", evc(1, [L_WE, B_COL3])],
            ["使命<div class=\"en-s\">Vocation</div>", "維基：源於拉丁文 vocatio（呼召）；原先出現在基督教內", "—", "—", evc(1, [L_VOC])],
            ["管家<div class=\"en-s\">Stewardship</div>", "維基：人對神所交託的世界與資源有責任", "詩 24:1", "—", evc(1, [L_STEW, B_PS24])],
            ["十一奉獻<div class=\"en-s\">Tithe</div>", "維基：十分之一，奉獻給宗教組織；今日多為自願", "—", "—", evc(1, [L_TITHE])],
            ["社會福音<div class=\"en-s\">Social Gospel</div>", "維基：把基督教倫理應用到社會問題的運動；Gladden 是領袖之一", "—", "與主偕行", evc(1, [L_SG, L_GLAD])],
        ],
        r32=[
            ["工作倫理", "維基：相信工作與勤奮有道德上的益處，能強化品格；支持者視為自尊與滿足的來源", "西 3:23", "—", evc(1, [L_WE, B_COL3], "可核對")],
            ["使命", "維基：vocation 原意是「呼召」；在基督教中早期用於神職人員，後來擴大", "—", "—", evc(1, [L_VOC], "可核對")],
            ["管家", "維基：神學上相信人對世界、人類及所得的資源負責；在基督教中也用於教會的財務管理", "詩 24:1", "—", evc(1, [L_STEW, B_PS24], "可核對")],
            ["十一奉獻", "維基：tithe 源自古英文「十分之一」；今日多為自願，過去多為實物；各宗派看法不同", "—", "—", evc(1, [L_TITHE], "可核對")],
            ["Washington Gladden", "維基：美國公理會牧師，社會福音的早期領袖；寫過數以百計的詩、聖詩、文章與書", "—", "與主偕行", evc(1, [L_GLAD, L_SG], "可核對")],
        ],
        bound_h="不作裁決：", bound_t="各宗派對十一奉獻、財富與社會責任有不同主張；本頁只列維基的說明，不評任何做法，也不給財務建議。",
        cards=[
            dict(zh="與主偕行", en="O Master, Let Me Walk with Thee", id="hymn_most_0071", rows=[
                ("題目", "O Master, Let Me Walk with Thee（本站詩庫）"),
                ("作者", "Washington Gladden（本站詩庫標記）；維基：美國公理會牧師、社會福音領袖"),
                ("曲", "MARYTON（本站詩庫）"),
                ("狀態", "維基的人物條目未提這首詩；詩的寫作背景待查")],
                ver=vf("作者背景") + "：見 " + L_GLAD + "；<span class=\"ev l3\">待查證</span> 這首詩的寫作背景。",
                note="維基只說明 Gladden 的身分與寫作，沒有說明這首詩；本站不採用未經核實的說法。"),
            dict(zh="主，懇求你向我說話", en="Lord, Speak to Me, That I May Speak", id="hymn_most_0128", rows=[
                ("題目", "Lord, Speak to Me, That I May Speak（本站詩庫）"),
                ("作者", "Frances R. Havergal（本站詩庫標記）；維基：英國宗教詩人與詩歌作者（1836–1879）"),
                ("曲", "本站詩庫另列作曲者；曲名不完整，本站不補寫"),
                ("狀態", "維基的人物條目未提這首詩；詩的背景待查")],
                ver=vf("作者背景") + "：見 " + L_FRH + "；<span class=\"ev l3\">待查證</span> 這首詩的寫作背景。",
                note="維基列出 Havergal 最著名的詩歌是〈Take My Life and Let It Be〉與〈Thy Life for Me〉；本詩的背景暫未核實。"),
        ],
        t41="站內兩首：在工作中事奉",
        r41=[["與主偕行（0071）", "作者是社會福音的領袖；詩本身待查", "維基：Gladden 的身分", evc(1, [L_GLAD])],
             ["主，懇求你向我說話（0128）", "作者是英國詩人；詩本身待查", "維基：Havergal 的身分", evc(1, [L_FRH])]],
        obs=[("工作也可以是呼召。", "維基說 vocation 的原意是呼召，原先出現在基督教內；這與西 3:23 的連結是詮釋。", "l2"),
             ("詩人本身是牧者與作家。", "維基說 Gladden 寫過數以百計的詩、聖詩、文章與書。", "l1"),
             ("管家的觀念連到金錢。", "維基說管家是對所得資源的責任；詩 24:1 與此的連結是詮釋，不是維基的記載。", "l2")],
        l1="Work ethic、Vocation、Stewardship (theology)、Tithe、Social Gospel、Washington Gladden、Frances Ridley Havergal（英維基）；西 3:23、詩 24:1（和合本）。",
        l2="「工作也可以是呼召」等教學說明；詩與工作金錢的對應。",
        l3="兩首詩的寫作背景；各宗派的奉獻教導；影片；教學的課時安排。",
        internal=[("E03-9-character-leadership.html", "E03.9 品格與領袖（站內）"), ("E03-10-time-management.html", "E03.10 時間管理（站內）"),
                  ("E03-11-mental-health-pastoral-care.html", "E03.11 心理健康（站內）"), ("../prisms/prism_01_scripture.html", "十五看法 · 01 經文（站內）"),
                  ("../prisms/prism_12_pastoral.html", "十五看法 · 12 牧養（站內）"), ("../yt_library.html", "聖詩影音庫（站內）")],
        wiki=[("Work ethic", "Work_ethic"), ("Stewardship (theology)", "Stewardship_(theology)"), ("Tithe", "Tithe"),
              ("Washington Gladden", "Washington_Gladden"), ("Vocation", "Vocation"), ("Social Gospel", "Social_Gospel")],
        card_name="工作與金錢檢視卡（可列印）",
        terms=["工作倫理 · Work ethic", "使命 · Vocation", "管家 · Stewardship", "十一奉獻 · Tithe", "社會福音 · Social Gospel", "勤奮 · Diligence",
               "感恩 · Gratitude", "公義 · Justice", "同行 · Walking with", "專業協助 · Professional help"],
        bounds=["尚未有已核實的影片；請自行搜尋判斷。",
                "奉獻的方式與財務決定，本站不作裁決，也不給財務建議。",
                '<span class="pending">待核</span> 兩首詩的寫作背景。'],
        f6=(("想", "練習 A：我的工作"), ("玩", "配對小遊戲"), ("說", "練習 B：討論"), ("備", "練習 C：備課")),
        ex=(("① 練習 A：我的工作 · 5 分鐘 · 個人", "讀西 3:23，寫下一件你這週的工作，並問：我可以怎樣把它當成「給主做的」？", "我的一句話……"),
            ("② 配對小遊戲：這句話說的是什麼？", "答案取自 3.2 與維基 Work ethic、Stewardship、Tithe（第一層「可核對」）。"),
            ("③ 練習 B：小組討論 · 10 分鐘 · 小組", "工作與事奉可以怎樣連在一起，又不把工作當成唯一？（討論，沒有標準答案）", "我們的討論記錄……"),
            ("④ 練習 C：備課 · 20 分鐘 · 教者", "設計一個 15 分鐘活動：用西 3:23 與〈與主偕行〉，帶學員思想「工作中的同行」。結尾說明：本頁不給財務建議，需要時請找專業人員。"),
            '<a href="E03-9-character-leadership.html">打開 E03.9 品格與領袖 →</a>',
            [("E03-5-ageing-death.html", "同區 · 下一科", "E03.5 老與死", "人生的終點"),
             ("E03-9-character-leadership.html", "同區 · 延伸", "E03.9 品格與領袖", "工作中的品格"),
             ("E03-10-time-management.html", "同區 · 延伸", "E03.10 時間管理", "工作與時間")]),
        qa=[("維基說工作倫理是什麼信念？", "相信工作與勤奮有道德上的益處。"), ("Washington Gladden 是什麼身分？", "美國公理會牧師、社會福音領袖。"),
            ("tithe 的原意是多少？", "十分之一。"), ("vocation 源於拉丁文的什麼？", "呼召。")],
        pairs=[("相信工作與勤奮有道德益處", "工作倫理"), ("vocation 的原意", "呼召"), ("tithe 的原意", "十分之一"),
               ("對神所交託的資源負責", "管家"), ("與主偕行的作者", "Washington Gladden")],
    )
    return mk(S)
