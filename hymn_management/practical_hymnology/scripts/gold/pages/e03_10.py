# -*- coding: utf-8 -*-
from pagekit import *
from mini import mk

FILE = "E03-10-time-management.html"

L_TIME = W("英維基 Time management", "Time_management")
L_QUIET = W("英維基 Quiet time", "Quiet_time")
L_WORK = W("英維基 Work ethic", "Work_ethic")
L_HAWKS = W("英維基 Annie Hawks", "I_Need_Thee_Every_Hour")
B_EPH515 = bib("弗 5:15-16", "Ephesians 5:15-16")
B_PS9012 = bib("詩 90:12", "Psalm 90:12")


def build():
    S = dict(
        code="E03.10", door="LIFE", zh="時間管理", en="Time Management", type="LIFE 歷史文化型", typezh="歷史文化型",
        lens="看法 12 牧養 · 13 教育", route="站內路線：教會歷史（待編號）",
        lead="時間是最公平的資源，也是最容易流走的。這一科只講五樣：時間管理、愛惜光陰、數算日子、靈修、工作倫理；再用站內兩首詩，看看詩歌怎樣陪人度過一天。",
        hook="我們唱「我時刻需要你」的時候，維基說，作者 Annie Hawks 的這首詩，是她最廣為人知的作品。",
        w1=("I need thee every hour", "站內詩頁題為「我時刻需要你」，曲 NEED（本站詩庫）。Hawks 為十九世紀美國詩人，此句屬公有領域，只引首句。"),
        yt="time+management+christian+redeem+the+time+hymn", ytname="時間管理與聖詩",
        w3=("你們要謹慎行事，不要像愚昧人，當像智慧人；要愛惜光陰，因為現今的世代邪惡。", "弗 5:15-16", B_EPH515),
        w4=("Time management is the process of planning and exercising conscious control of time spent on specific activities.",
            "時間管理，是對花在特定活動上的時間進行計劃並有意識地掌控的過程。", L_TIME), w4name="時間管理",
        nb=[("E03.4 工作與金錢", "工作與金錢", "E03-4-work-money.html"), ("E03.7 情緒與壓力", "情緒與壓力", "E03-7-emotion-stress.html"),
            ("E03.9 品格與領導", "品格與領導", "E03-9-character-leadership.html"), ("E03.11 心理健康", "心理健康", "E03-11-mental-health-pastoral-care.html"),
            ("E03.5 衰老與死亡", "衰老與死亡", "E03-5-ageing-death.html"), ("C04.1 詩歌靈修", "詩歌靈修", "C04-1-hymn-based-devotion.html")],
        center="你在這裡 · 時間管理", caption="時間管理在人生區：旁邊是工作與金錢、情緒與壓力、品格與領導，也連到心理健康、衰老與死亡、詩歌靈修。方塊都可以點。",
        intro=("<p><strong>時間管理（Time Management）</strong>這一科問的是：信仰怎樣看待我們的時間？"
               "弗 5:15-16 說：「要愛惜光陰，因為現今的世代邪惡」。本科只取五樣：<b>時間管理、愛惜光陰、數算日子、靈修、工作倫理</b>。情緒與壓力見 E03.7，詩歌靈修見 C04.1。</p>"),
        three=[("為什麼要學", "事奉和家庭都需要時間；不會安排，就容易疲累，也容易忽略最重要的事。"),
               ("學完你能做什麼", "能說出時間管理的基本意思；能說出經文怎樣談時間；能舉出兩首與日常生活有關的詩。"),
               ("這科不做什麼", "不提供效率技巧的課程；不把忙碌當成屬靈的標準；不替任何生活方式背書。")],
        who=[("小白", "先看看你今天的時間花在哪裡，不用評分，只是看見。"),
             ("教者", "用 4.1 的兩首詩，讓學員說說「這首詩適合一天的哪個時刻」。"),
             ("學者", "想核對，請看第 5 段與英維基各條目。")],
        f2=(("看", "看時間"), ("讀", "讀經文"), ("問", "問優先"), ("安", "安排一件")),
        warn="時間管理的做法因人而異，本頁只列維基的基本定義與經文，不提供效率技巧，也不評價任何人的生活。",
        t32="時間管理五件事", r32intro="下表取自英維基與經文；<b>只取最基本的定義</b>，不是效率課程。",
        tree=[("時間", ["管理", "光陰"]), ("經文", ["弗 5", "詩 90"]), ("習慣", ["靈修", "工作"])],
        r31=[
            ["時間管理<div class=\"en-s\">Time management</div>", "維基：對特定活動的時間進行計劃並有意識掌控，以提高效能與效率", "弗 5:15-16", "我時刻需要你", evc(1, [L_TIME, B_EPH515])],
            ["愛惜光陰", "弗 5:15-16：要謹慎行事，像智慧人，要愛惜光陰", "弗 5:15-16", "—", evc(2, [B_EPH515], "詮釋")],
            ["數算日子", "詩 90:12：求你指教我們怎樣數算自己的日子，好叫我們得著智慧的心", "詩 90:12", "—", evc(2, [B_PS9012], "詮釋")],
            ["靈修<div class=\"en-s\">Quiet time</div>", "維基：個人定期的基督教靈性活動，如禱告、默想、敬拜、讀經", "—", "我時刻需要你", evc(1, [L_QUIET])],
            ["工作倫理<div class=\"en-s\">Work ethic</div>", "維基：相信工作與勤奮有道德益處，能加強品格與能力", "—", "—", evc(1, [L_WORK])],
        ],
        r32=[
            ["Hawks 與她的詩", "維基：美國詩人，作品逾 400 首；〈我時刻需要你〉是她最著名的作品", "—", "我時刻需要你", evc(1, [L_HAWKS], "可核對")],
            ["各文化的時間觀", "維基：各文化看時間的方式不同，會影響時間的安排", "—", "—", evc(1, [L_TIME], "可核對")],
            ["靈修的三個要素", "維基：Billy Graham 認為靈修包括禱告、讀經與默想三個要素，許多人也加上寫日誌", "—", "—", evc(1, [L_QUIET], "可核對")],
            ["「靈修」一詞", "維基：「quiet time」一詞多為二十世紀新教徒，主要是福音派所用；也稱「晨更」", "—", "—", evc(1, [L_QUIET], "可核對")],
            ["今天人們怎樣使用時間", "今天的人怎樣分配時間，因環境不同；本頁沒有可核對的專條", "—", "—", evc(3, [], "待查證")],
        ],
        bound_h="界線：", bound_t="時間管理因人而異，本頁不提供效率技巧；今天人們怎樣使用時間，暫無可核對的專條，標為待查證。",
        cards=[
            dict(zh="我時刻需要你", en="I Need Thee Every Hour", id="hymn_most_0070", rows=[
                ("題目", "I Need Thee Every Hour（本站詩庫題中文「我時刻需要你」）"),
                ("詞", "Annie S. Hawks（1836–1918），美國詩人（維基）"),
                ("特色", "維基：這是她最廣為人知的作品"),
                ("曲", "NEED（本站詩庫）")],
                ver=vf("作者") + "：見 " + L_HAWKS + "。",
                note="維基說，Hawks 的牧師 Robert Lowry 曾鼓勵她寫詩；詩的內容與時刻、依靠有關，連到時間管理是教學上的詮釋。"),
            dict(zh="早晨金光照亮", en="When Morning Gilds the Skies", id="hymn_most_0081", rows=[
                ("題目", "When Morning Gilds the Skies（本站詩庫題中文「早晨金光照亮」）"),
                ("詞", "Edward Caswall（本站詩庫）"),
                ("曲", "LAUDES DOMINI（本站詩庫）"),
                ("歷史", "<span class=\"ev l3\">待查證</span>")],
                ver=vf("詞曲資料") + "：<span class=\"ev l3\">待查證</span> 本頁沒有可核對的維基條目。",
                note="只有本站詩庫資料；詩的歷史未核實。若要引用，請自行查證。"),
        ],
        t41="站內兩首：一天的時刻",
        r41=[["我時刻需要你（0070）", "每個時刻都需要主", "維基：Hawks 最著名的作品", evc(1, [L_HAWKS])],
             ["早晨金光照亮（0081）", "清晨的詩", "本站詩庫；歷史待查證", evc(3, [], "待查證")]],
        obs=[("時間管理是有意識地掌控時間。", "維基說，時間管理是計劃並有意識掌控時間的過程。", "l1"),
             ("各文化看時間不同。", "維基說，各文化看時間的方式不同，會影響時間的安排。", "l1"),
             ("愛惜光陰與數算日子。", "把兩節經文連到時間管理，是教學上的詮釋。", "l2")],
        l1="Time management、Quiet time、Work ethic、Annie Hawks（英維基）；弗 5:15-16、詩 90:12（和合本）。",
        l2="「愛惜光陰與數算日子」等教學說明；詩與一天時刻的對應。",
        l3="今天人們使用時間的資料；0081 的歷史；影片。",
        internal=[("E03-7-emotion-stress.html", "E03.7 情緒與壓力（站內）"), ("E03-4-work-money.html", "E03.4 工作與金錢（站內）"),
                  ("C04-1-hymn-based-devotion.html", "C04.1 詩歌靈修（站內）"), ("../prisms/prism_12_pastoral.html", "十五看法 · 12 牧養（站內）"),
                  ("../prisms/prism_13_learning.html", "十五看法 · 13 教育（站內）"), ("../yt_library.html", "聖詩影音庫（站內）")],
        wiki=[("Time management", "Time_management"), ("Quiet time", "Quiet_time"), ("Work ethic", "Work_ethic"), ("Annie Hawks", "I_Need_Thee_Every_Hour"), ("Stress (psychology)", "Stress__psychology_"), ("Meaning of life", "Meaning_of_life"), ("Christian prayer", "Christian_prayer")],
        card_name="時間管理檢視卡（可列印）",
        terms=["時間管理 · Time management", "光陰 · Time", "數算 · Number our days", "智慧 · Wisdom", "靈修 · Quiet time", "工作倫理 · Work ethic",
               "優先 · Priority", "安息 · Rest", "管家 · Steward", "每日 · Daily"],
        bounds=["尚未有已核實的影片；請自行搜尋判斷。",
                "時間管理因人而異，本頁不提供效率技巧。",
                '<span class="pending">待核</span> 今天人們使用時間的資料；0081 的歷史。'],
        f6=(("想", "練習 A：回想"), ("玩", "配對小遊戲"), ("說", "練習 B：討論"), ("備", "練習 C：備課")),
        ex=(("① 練習 A：回想 · 5 分鐘 · 個人", "讀詩 90:12，寫下你這個星期最想用時間做的一件事。", "我的一句話……"),
            ("② 配對小遊戲：這句話說的是什麼？", "答案取自 3.2 與維基 Time management、Quiet time、Work ethic（第一層「可核對」）。"),
            ("③ 練習 B：小組討論 · 10 分鐘 · 小組", "什麼最容易佔用我們的時間？怎樣為重要的事留位置？（討論，沒有標準答案）", "我們的討論記錄……"),
            ("④ 練習 C：備課 · 20 分鐘 · 教者", "設計一個 15 分鐘活動：用弗 5:15-16 與一首詩，請學員安排一天中和神相處的時刻。結尾說明：不評價任何人的忙碌。"),
            '<a href="E03-7-emotion-stress.html">打開 E03.7 情緒與壓力 →</a>',
            [("E03-11-mental-health-pastoral-care.html", "同區 · 下一科", "E03.11 心理健康", "心理"),
             ("E03-7-emotion-stress.html", "延伸", "E03.7 情緒與壓力", "壓力"),
             ("E03-9-character-leadership.html", "同區 · 前科", "E03.9 品格與領導", "品格")]),
        qa=[("時間管理是什麼？", "計劃並有意識掌控時間的過程。"), ("弗 5:15-16 說什麼？", "要謹慎行事，愛惜光陰。"),
            ("詩 90:12 說什麼？", "求主指教我們數算自己的日子。"), ("本頁提供效率技巧嗎？", "不提供。")],
        pairs=[("計劃並掌控時間", "時間管理"), ("要愛惜光陰", "弗 5:15-16"), ("數算自己的日子", "詩 90:12"),
               ("個人定期的靈性活動", "靈修"), ("相信勤奮有道德益處", "工作倫理")],
    )
    return mk(S)
