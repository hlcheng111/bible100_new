# -*- coding: utf-8 -*-
from pagekit import *
from mini import mk

FILE = "E03-1-life-values-life-issues.html"

L_MOL = W("英維基 Meaning of life", "Meaning_of_life")
L_DEAR = W("英維基 Dear Lord and Father of Mankind", "Dear_Lord_and_Father_of_Mankind")
L_WHIT = W("英維基 John Greenleaf Whittier", "John_Greenleaf_Whittier")
L_PS = W("英維基 Psalms", "Book_of_Psalms")
L_VOC = W("英維基 Vocation", "Vocation")
B_PS90 = bib("詩 90:12", "Psalm 90:12")

SAFETY = ("金級（AI 起草・自動檢查通過・未經人審）。<b>本科只談詩歌與人生價值、人生課題的學習，不是醫療、輔導或危機處理的建議。</b>"
          "如果你或身邊的人正處於危險、嚴重的絕望或想傷害自己之中，請立刻聯絡牧者、醫生或當地專業人員與緊急服務；本站不列任何熱線，以免錯漏。")


def build():
    S = dict(
        code="E03.1", door="LIFE", zh="人生價值與課題", en="Life Values & Life Issues", type="LIFE 人生牧養型", typezh="人生牧養型",
        lens="看法 12 牧養 · 01 經文 · 09 教會", route="站內路線：人生議題（待編號）", note=SAFETY,
        lead="人生有許多大問題：我為什麼活著？什麼最重要？這一科只講五樣：人生的意義、價值、時間、安靜、詩歌的陪伴；再用站內兩首詩，看看詩歌怎樣陪人思想。",
        hook="我們唱「聽主微聲」的時候，唱的是一首請求安靜的詩；維基說，它的詞取自 Whittier 的長詩〈The Brewing of Soma〉，1884 年由 Garrett Horder 改編成詩歌。",
        w1=("Dear Lord and Father of mankind", "站內詩頁題為「聽主微聲」，標為 John Greenleaf Whittier（本站詩庫）。只引首句；詩已屬公有領域，但本站只引首句。"),
        yt="Dear+Lord+and+Father+of+Mankind+hymn+Repton", ytname="Dear Lord and Father of Mankind",
        w3=("求你指教我們怎樣數算自己的日子，好叫我們得著智慧的心。", "詩 90:12", B_PS90),
        w4=("The meaning of life is the concept of an individual's life, human life, or existence in general having an inherent significance or a philosophical point.",
            "人生的意義，是指個人的生命、人類的生命，或存在本身，有某種內在的意義或哲學上的要點的概念。", L_MOL), w4name="人生的意義",
        nb=[("E03.2 人際關係", "人與人之間", "E03-2-relationships.html"), ("E03.3 婚姻與家庭", "家的功課", "E03-3-marriage-family.html"),
            ("E03.4 工作與金錢", "工作與金錢", "E03-4-work-money.html"), ("E03.6 苦難與盼望", "難處與盼望", "E03-6-suffering-hope.html"),
            ("E03.10 時間管理", "數算日子", "E03-10-time-management.html"), ("E03.11 心理健康", "需要專業時", "E03-11-mental-health-pastoral-care.html")],
        center="你在這裡 · 人生的大問題", caption="人生價值與課題在人生門的牧養區：旁邊是人際關係、婚姻家庭、工作金錢、苦難盼望、時間管理，也連到心理健康。方塊都可以點。",
        intro=("<p><strong>人生價值與課題（Life Values &amp; Life Issues）</strong>這一科問的是：詩歌怎樣陪人思想人生的大問題？維基說，關於人生意義，不同的文化與思想有許多不同的答案，沒有共識。"
               "本科只取五樣：<b>人生的意義、價值、時間、安靜、詩歌的陪伴</b>。苦難見 E03.6，時間見 E03.10，需要專業協助見 E03.11。</p>"),
        three=[("為什麼要學", "人生的大問題常在安靜時浮現；詩歌可以陪人思想，但不能代替答案。"),
               ("學完你能做什麼", "能說出維基怎樣說人生的意義；能說出一首站內詩的來歷；能讀詩 90:12 並寫下一句；知道自己什麼時候需要專業協助。"),
               ("這科不做什麼", "不替人回答人生的意義；不給輔導或人生決定的建議；不評論任何人的人生選擇。")],
        who=[("小白", "先讀開場詩的第一行，靜一靜，想想你現在最想問的一個問題。"),
             ("教者", "用 4.1 的兩首詩，讓學員說說「這首詩給我什麼」。"),
             ("學者", "想核對，請看第 5 段與英維基各條目。")],
        f2=(("問", "問大問題"), ("讀", "讀經文"), ("唱", "唱一首詩"), ("求", "必要時求助")),
        warn="人生的大問題需要牧者或親友陪著想。本頁不是醫療、輔導或危機建議；如有危險或想傷害自己，請立刻聯絡當地專業人員與緊急服務。",
        t32="人生課題五件事", r32intro="下表取自英維基；<b>只取最基本的事實</b>，不是人生輔導手冊。",
        tree=[("人生", ["意義", "價值", "時間"]), ("詩歌", ["安靜", "陪伴"]), ("經文", ["詩 90:12"])],
        r31=[
            ["人生意義<div class=\"en-s\">Meaning of life</div>", "維基：不同文化與思想有許多不同答案，沒有共識", "詩 90:12", "聽主微聲", evc(1, [L_MOL, B_PS90])],
            ["使命<div class=\"en-s\">Vocation</div>", "維基：原意是「呼召」，在基督教中最早出現", "—", "—", evc(1, [L_VOC])],
            ["聽主微聲<div class=\"en-s\">Dear Lord and Father of Mankind</div>", "詞取自 Whittier 的〈The Brewing of Soma〉；1884 年 Horder 改編", "—", "聽主微聲", evc(1, [L_DEAR, L_WHIT])],
            ["詩篇<div class=\"en-s\">Psalms</div>", "詩篇是希伯來宗教詩歌的合集；有讚美詩，也有個人與群體的哀歌", "詩 90:12", "—", evc(1, [L_PS, B_PS90])],
            ["數算日子<div class=\"en-s\">Number our days</div>", "把詩 90:12 連到人生的思想，是詮釋", "詩 90:12", "聽主微聲", evc(2, [B_PS90], "詮釋")],
        ],
        r32=[
            ["人生的意義", "維基：指人生有某種內在的意義或要點；有許多答案，沒有共識", "詩 90:12", "—", evc(1, [L_MOL, B_PS90], "可核對")],
            ["各種答案", "維基：人生的意義激發了許多哲學、科學、神學與形而上學的討論", "—", "—", evc(1, [L_MOL], "可核對")],
            ["使命與呼召", "維基：vocation 源於拉丁文 vocatio（呼召）；原先出現在基督教內", "—", "—", evc(1, [L_VOC], "可核對")],
            ["〈聽主微聲〉的詞", "維基：取自 Whittier 的長詩〈The Brewing of Soma〉，1872 年 4 月刊於 The Atlantic Monthly", "—", "聽主微聲", evc(1, [L_DEAR], "可核對")],
            ["〈聽主微聲〉的曲", "維基：許多國家多用 Parry 的 Repton，美國多用 Maker 的 Rest", "—", "聽主微聲", evc(1, [L_DEAR], "可核對")],
        ],
        bound_h="界線：", bound_t="人生的意義有許多不同的答案；本頁只引用維基的說明與詩的資料，不替任何人回答，也不給人生決定的建議。",
        cards=[
            dict(zh="聽主微聲", en="Dear Lord and Father of Mankind", id="hymn_most_0166", rows=[
                ("詞", "John Greenleaf Whittier 的長詩〈The Brewing of Soma〉；1884 年由 Garrett Horder 改編（維基）"),
                ("詩人", "維基：Whittier 是美國貴格會詩人，也是廢奴運動的倡導者"),
                ("曲", "Repton（Hubert Parry）或 Rest（Frederick Charles Maker）（維基）"),
                ("結構", "維基：有些編者省略第四節，或調整節的次序")],
                ver=vf("詩的歷史") + "：見 " + L_DEAR,
                note="維基只列詩的來歷與用法；各詩本的具體字句，請讀者自己對照。"),
            dict(zh="天父領我", en="He Leadeth Me", id="hymn_most_0089", rows=[
                ("題目", "He Leadeth Me（本站詩庫）"),
                ("作者", "Gilmore（本站詩庫標記）；維基的消歧義頁說是 Joseph Henry Gilmore 的詩"),
                ("曲", "AUGHTON（本站詩庫）"),
                ("狀態", "這首詩暫無可核對的專條")],
                ver=vf("詩的背景") + "：<span class=\"ev l3\">待查證</span>",
                note="本站只列詩庫資料；詩的寫作背景暫未核實，也不採用未經核實的說法。"),
        ],
        t41="站內兩首：陪人思想的詩",
        r41=[["聽主微聲（0166）", "請求安靜的詩；有清楚的來歷", "維基：Whittier 的詩，Horder 改編", evc(1, [L_DEAR, L_WHIT])],
             ["天父領我（0089）", "標題表達被引領；詩本身待查", "詩庫資料；背景待查", evc(3, [], "待查證")]],
        obs=[("安靜與人生的問題相連。", "維基說〈聽主微聲〉的詞出自一首長詩，被改編成詩歌；許多詩本用它來帶領安靜。", "l1"),
             ("同一首詩，不同曲調。", "維基說同一首詩在英國多配 Repton，在美國多配 Rest。", "l1"),
             ("詩幫助人思想。", "把兩首詩連到詩 90:12 的思想，是教學上的連結，不是維基的記載。", "l2")],
        l1="Meaning of life、Dear Lord and Father of Mankind、John Greenleaf Whittier、Vocation、Psalms（英維基）；詩 90:12（和合本）。",
        l2="「詩幫助人思想」等教學說明；詩與人生課題的對應。",
        l3="〈天父領我〉的來歷；人生意義的各種哲學答案；影片；教學的課時安排。",
        internal=[("E03-6-suffering-hope.html", "E03.6 苦難與盼望（站內）"), ("E03-10-time-management.html", "E03.10 時間管理（站內）"),
                  ("E03-11-mental-health-pastoral-care.html", "E03.11 心理健康（站內）"), ("../prisms/prism_01_scripture.html", "十五看法 · 01 經文（站內）"),
                  ("../prisms/prism_12_pastoral.html", "十五看法 · 12 牧養（站內）"), ("../yt_library.html", "聖詩影音庫（站內）")],
        wiki=[("Meaning of life", "Meaning_of_life"), ("Dear Lord and Father of Mankind", "Dear_Lord_and_Father_of_Mankind"),
              ("John Greenleaf Whittier", "John_Greenleaf_Whittier"), ("Vocation", "Vocation"), ("Psalms", "Book_of_Psalms")],
        card_name="人生課題檢視卡（可列印）",
        terms=["人生意義 · Meaning of life", "價值 · Values", "使命 · Vocation", "時間 · Time", "智慧 · Wisdom", "安靜 · Stillness",
               "思想 · Reflection", "詩篇 · Psalms", "陪伴 · Companionship", "專業協助 · Professional help"],
        bounds=["尚未有已核實的影片；請自行搜尋判斷。",
                "人生的意義與人生決定，本站不作裁決，也不給輔導。",
                '<span class="pending">待核</span> 〈天父領我〉的來歷。'],
        f6=(("想", "練習 A：靜一靜"), ("玩", "配對小遊戲"), ("說", "練習 B：討論"), ("備", "練習 C：備課")),
        ex=(("① 練習 A：靜一靜 · 5 分鐘 · 個人", "讀詩 90:12 一遍，靜默一分鐘，寫下一句：我現在最想看重什麼？", "我的一句話……"),
            ("② 配對小遊戲：這句話說的是什麼？", "答案取自 3.2 與維基 Meaning of life、Dear Lord and Father of Mankind（第一層「可核對」）。"),
            ("③ 練習 B：小組討論 · 10 分鐘 · 小組", "一首詩怎樣能陪人思想大問題，又不替人回答？（討論，沒有標準答案）", "我們的討論記錄……"),
            ("④ 練習 C：備課 · 20 分鐘 · 教者", "設計一個 15 分鐘活動：用詩 90:12 與〈聽主微聲〉，帶學員安靜思想。結尾說明：本頁不是輔導，需要時請找牧者或專業人員。"),
            '<a href="E03-6-suffering-hope.html">打開 E03.6 苦難與盼望 →</a>',
            [("E03-2-relationships.html", "同區 · 下一科", "E03.2 人際關係", "人與人之間"),
             ("E03-10-time-management.html", "同區 · 延伸", "E03.10 時間管理", "數算日子"),
             ("E03-11-mental-health-pastoral-care.html", "同區 · 需要時", "E03.11 心理健康", "需要專業時")]),
        qa=[("〈聽主微聲〉的詞取自誰的長詩？", "Whittier 的〈The Brewing of Soma〉。"), ("它是哪一年由誰改編成詩歌？", "1884 年，Garrett Horder。"),
            ("美國多用哪個曲調？", "Rest。"), ("詩 90:12 求神指教我們什麼？", "數算自己的日子。")],
        pairs=[("〈聽主微聲〉的詞的來源長詩", "The Brewing of Soma"), ("改編成詩歌的人", "Garrett Horder"), ("英國多用的曲調", "Repton"),
               ("美國多用的曲調", "Rest"), ("詩 90:12 要數算的是", "日子")],
    )
    return mk(S)
