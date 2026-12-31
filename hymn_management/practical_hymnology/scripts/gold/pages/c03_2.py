# -*- coding: utf-8 -*-
from pagekit import *
from mini import mk

FILE = "C03-2-history-of-doctrine.html"

L_HIST = W("英維基 History of Christian theology", "History_of_Christian_theology")
L_NICCREED = W("英維基 Nicene Creed", "Nicene_Creed")
L_NICAEA = W("英維基 First Council of Nicaea", "First_Council_of_Nicaea")
L_CHAL = W("英維基 Council of Chalcedon", "Council_of_Chalcedon")
L_HHH = W("英維基 Holy, Holy, Holy! Lord God Almighty", "Holy,_Holy,_Holy!_Lord_God_Almighty")
L_CTAK = W("英維基 Come Thou Almighty King", "Come,_Thou_Almighty_King")
B_JUDE = bib("猶 1:3", "Jude 1:3")


def build():
    S = dict(
        code="C03.2", door="THEO", zh="教義史", en="History of Doctrine", type="THEO 信仰概念型", typezh="信仰概念型",
        lens="看法 02 神學 · 07 歷史", route="站內路線：聖經與神學（待編號）",
        lead="教會的教導不是一天寫成的。這一科只講五樣：教義史、尼西亞公會議、尼西亞信經、迦克墩公會議、詩歌裡的教義；再用站內兩首三一詩，看看教義怎樣被唱出來。",
        hook="我們唱「聖哉三一」的時候，唱的是 Reginald Heber 的詩；維基說，這首詩是為三一主日而寫的，並意譯啟示錄 4 章。",
        w1=("Holy, Holy, Holy! Lord God Almighty!", "Reginald Heber 詩的首句（1826 年身後出版，公有領域）。站內詩頁題為「聖哉三一」，曲名 NICAEA。"),
        yt="Holy+Holy+Holy+Lord+God+Almighty+Nicaea+hymn", ytname="Holy, Holy, Holy! Lord God Almighty",
        w3=("親愛的弟兄阿，我想盡心寫信給你們，論我們同得救恩的時候，就不得不寫信勸你們，要為從前一次交付聖徒的真道竭力的爭辯。", "猶 1:3", B_JUDE),
        w4=("Historical theology is the academic study of the development of Christian theology.",
            "歷史神學是對基督教神學發展的學術研究。", L_HIST), w4name="歷史神學",
        nb=[("C02.1 神論", "認識一位神", "C02-1-doctrine-of-god.html"), ("C02.2 基督論", "基督是誰", "C02-2-christology.html"),
            ("C02.5 教會論", "教會是什麼", "C02-5-ecclesiology.html"), ("C03.1 信經", "教會的信仰告白", "C03-1-creeds.html"),
            ("C03.3 詩歌與教義對話", "詩與教義", "C03-3-hymn-doctrine-dialogue.html"), ("E01.1 教會史", "教會走過的路", "E01-1-church-history.html")],
        center="你在這裡 · 教導的來歷", caption="教義史在信仰門的教義一側：旁邊是神論、基督論、教會論、信經與詩歌教義對話，也連到教會史。方塊都可以點。",
        intro=("<p><strong>教義史（History of Doctrine）</strong>這一科問的是：教會的某些教導，是怎樣一步步說出來的？維基說，三一教義是教會對聖經資料持續探索的結果，"
               "在 325 年第一次尼西亞公會議中成形，後來又被修訂。本科只取五樣：<b>教義史、尼西亞公會議、尼西亞信經、迦克墩公會議、詩歌裡的教義</b>。"
               "信經見 C03.1，教會史見 E01.1。</p>"),
        three=[("為什麼要學", "會眾唱三一詩、信經詩，常不知道那些字是經過怎樣的爭論才定下來的；知道來歷，唱時更明白。"),
               ("學完你能做什麼", "能說出尼西亞公會議與尼西亞信經的關係；能說出迦克墩公會議說了什麼；能說出各宗派對這些教義的看法可以不同；能說出一首站內詩怎樣唱三一。"),
               ("這科不做什麼", "不裁決教義之爭；不評論非三一論各派；不替任何宗派說誰對誰錯。")],
        who=[("小白", "先讀開場詩的第一行，想想「三次說聖」是在說什麼。"),
             ("教者", "用 4.1 的兩首詩，讓學員說說「這首詩唱的是哪一條教導」。"),
             ("學者", "想核對，請看第 5 段與英維基各條目。")],
        f2=(("問", "爭論是什麼"), ("看", "公會議說了什麼"), ("比", "各宗派看法"), ("唱", "詩怎樣說")),
        warn="教義之爭是複雜的歷史與神學問題；本頁只列維基的描述，不作裁決。請以所屬教會的信仰告白為準。",
        t32="教義史五詞", r32intro="下表取自英維基；<b>只取最基本的意思</b>，不是完整的教義史。",
        tree=[("教義史", ["三一教義", "歷史神學"]), ("公會議", ["尼西亞 325", "迦克墩 451"]), ("詩歌", ["三一詩", "信經詩"])],
        r31=[
            ["歷史神學<div class=\"en-s\">Historical theology</div>", "對基督教神學發展的學術研究", "猶 1:3", "—", evc(1, [L_HIST, B_JUDE])],
            ["尼西亞公會議<div class=\"en-s\">Council of Nicaea</div>", "325 年由君士坦丁一世召開的首次大公會議", "—", "聖哉三一", evc(1, [L_NICAEA])],
            ["尼西亞信經<div class=\"en-s\">Nicene Creed</div>", "325 年首次採納；381 年被君士坦丁堡會議修訂", "—", "—", evc(1, [L_NICCREED])],
            ["迦克墩公會議<div class=\"en-s\">Council of Chalcedon</div>", "451 年第四次大公會議，發表《迦克墩定義》", "—", "—", evc(1, [L_CHAL])],
            ["詩歌裡的教義<div class=\"en-s\">Doctrine in hymns</div>", "維基：Heber 的詩為三一主日而寫；另一首三一詩作者不詳", "—", "聖哉三一；三一來臨歌", evc(1, [L_HHH, L_CTAK])],
        ],
        r32=[
            ["三一教義的來歷", "維基：三一教義是教會持續探索聖經資料的結果，在 325 年尼西亞公會議中成形，後來又被修訂", "猶 1:3", "—", evc(1, [L_HIST, B_JUDE], "可核對")],
            ["尼西亞公會議", "維基：325 年在尼西亞召開，至少 200 位主教出席；處理聖子的神性、制定信經第一部分、規定復活節日期", "—", "—", evc(1, [L_NICAEA], "可核對")],
            ["尼西亞信經", "維基：原版於 325 年採納；傳統看法是 381 年被君士坦丁堡會議修訂", "—", "—", evc(1, [L_NICCREED], "可核對")],
            ["迦克墩公會議", "維基：451 年召開，520 多位主教出席；回應 Eutyches 與 Nestorius 的教導，發表《迦克墩定義》", "—", "—", evc(1, [L_CHAL], "可核對")],
            ["詩的歷史", "維基：〈聖哉三一〉為三一主日而寫；〈三一來臨歌〉作者不詳，1757 年見於 Whitefield 詩集", "—", "聖哉三一；三一來臨歌", evc(1, [L_HHH, L_CTAK], "可核對")],
        ],
        bound_h="不作裁決：", bound_t="本表不裁決各次公會議的決定是否正確，也不評論非三一論各派；詩與教義的連結屬第二層詮釋。",
        cards=[
            dict(zh="聖哉三一", en="Holy, Holy, Holy! Lord God Almighty", id="hymn_most_0102", rows=[
                ("詞", "Reginald Heber（1783–1826），英國聖公會主教（維基）"),
                ("用途", "維基：為三一主日而寫，邀請會眾讚美三一神；意譯啟示錄 4:1–11"),
                ("曲", "維基：Nicaea（John Bacchus Dykes），收入 Hymns Ancient and Modern"),
                ("出版", "維基：1826 年身後首次出版")],
                ver=vf("詩的背景") + "：見 " + L_HHH,
                note="維基說曲名 Nicaea 是向 325 年第一次尼西亞公會議致敬；詩的神學論述，本站不作裁決。"),
            dict(zh="三一來臨歌", en="Come Thou Almighty King", id="hymn_most_0099", rows=[
                ("標題", "維基：最早的印本題為 An Hymn to the Trinity（1757 年）"),
                ("作者", "維基：作者不詳；維多利亞與愛德華時代的詩歌學者歸給 Charles Wesley，現代詩本多標「佚名」"),
                ("格律", "維基：6,6,4,6,6,6,4；Wesley 的詩集中沒有這首詩的紀錄"),
                ("狀態", "維基沒有說明詩文的教義論述")],
                ver=vf("詩的背景") + "：見 " + L_CTAK,
                note="作者仍有爭議，本站不作裁決。"),
        ],
        t41="站內兩首：把三一教義唱出來",
        r41=[["聖哉三一（0102）", "三次說「聖」，並讚美三一神；為三一主日而寫", "維基：1826 年；意譯啟 4 章", evc(1, [L_HHH])],
             ["三一來臨歌（0099）", "以〈對三一的詩〉為題；作者不詳", "維基：1757 年；Wesley 歸屬有爭議", evc(1, [L_CTAK])]],
        obs=[("教義是慢慢說清楚的。", "維基說三一教義是持續探索的結果，在 325 年成形，後來又被修訂。", "l1"),
             ("信經有不止一個版本。", "維基說原版於 325 年採納，傳統看法是 381 年被修訂，修訂版又稱尼西亞—君士坦丁堡信經。", "l1"),
             ("詩把教義變成可唱的話。", "兩首三一詩把教義變成會眾可唱的話，是教學上的說明，不是維基的記載。", "l2")],
        l1="History of Christian theology、Nicene Creed、First Council of Nicaea、Council of Chalcedon、Holy, Holy, Holy! Lord God Almighty、Come, Thou Almighty King（英維基）；猶 1:3（和合本）。",
        l2="「詩把教義變成可唱的話」等教學說明；詩與教義的對應。",
        l3="各公會議的完整過程；各宗派對三一與基督論的看法；《三一來臨歌》作者的確定；各詩本的詩文差異；影片；教學的課時安排。",
        internal=[("C03-1-creeds.html", "C03.1 信經（站內）"), ("C02-2-christology.html", "C02.2 基督論（站內）"),
                  ("E01-1-church-history.html", "E01.1 教會史（站內）"), ("../prisms/prism_02_theology.html", "十五看法 · 02 神學（站內）"),
                  ("../prisms/prism_07_history.html", "十五看法 · 07 歷史（站內）"), ("../yt_library.html", "聖詩影音庫（站內）")],
        wiki=[("History of Christian theology", "History_of_Christian_theology"), ("Nicene Creed", "Nicene_Creed"),
              ("First Council of Nicaea", "First_Council_of_Nicaea"), ("Council of Chalcedon", "Council_of_Chalcedon"),
              ("Holy, Holy, Holy! Lord God Almighty", "Holy,_Holy,_Holy!_Lord_God_Almighty"), ("Come, Thou Almighty King", "Come,_Thou_Almighty_King")],
        card_name="教義年表練習卡（可列印）",
        terms=["教義 · Doctrine", "歷史神學 · Historical theology", "三一 · Trinity", "公會議 · Council", "尼西亞信經 · Nicene Creed", "迦克墩定義 · Chalcedonian Definition",
               "大公會議 · Ecumenical council", "非三一論 · Nontrinitarianism", "三一主日 · Trinity Sunday", "異端 · Heresy"],
        bounds=["尚未有已核實的影片；請自行搜尋判斷。",
                "各次公會議與各宗派的教義判斷本站不裁決；請以所屬教會為準。",
                '<span class="pending">待核</span> 《三一來臨歌》作者；各詩本的詩文差異。'],
        f6=(("問", "練習 A：排年表"), ("玩", "配對小遊戲"), ("說", "練習 B：討論"), ("備", "練習 C：備課")),
        ex=(("① 練習 A：排年表 · 5 分鐘 · 個人", "把 325、381、451 三個年份排成一條線，寫下各年發生了什麼，再說說兩首詩與哪一年較近。", "我的年表……"),
            ("② 配對小遊戲：這句話說的是什麼？", "答案取自 3.2 與維基 Nicene Creed、Council of Chalcedon（第一層「可核對」）。"),
            ("③ 練習 B：小組討論 · 10 分鐘 · 小組", "為什麼教會需要把教導說清楚？你的教會怎樣處理不同的看法？（討論，不作裁決）", "我們的討論記錄……"),
            ("④ 練習 C：備課 · 20 分鐘 · 教者", "設計一個 15 分鐘活動：用《聖哉三一》與猶 1:3，帶學員說說「教導的來歷」。結尾說明：各宗派的理解不同，請以所屬教會為準。"),
            '<a href="C03-3-hymn-doctrine-dialogue.html">打開 C03.3 詩歌與教義對話 →</a>',
            [("C03-3-hymn-doctrine-dialogue.html", "同門 · 下一科", "C03.3 詩歌與教義對話", "詩與教義"),
             ("C03-1-creeds.html", "同門 · 前一科", "C03.1 信經", "教會的信仰告白"),
             ("E01-1-church-history.html", "跨門 · 歷史", "E01.1 教會史", "教會走過的路")]),
        qa=[("尼西亞信經的原版在哪一年採納？", "325 年。"), ("迦克墩公會議在哪一年召開？", "451 年。"),
            ("《聖哉三一》的作詞者是誰？", "Reginald Heber。"), ("維基說《三一來臨歌》的作者是誰？", "作者不詳。")],
        pairs=[("尼西亞信經的原版採納年份", "325"), ("迦克墩公會議召開年份", "451"), ("《聖哉三一》的作詞者", "Reginald Heber"),
               ("維基說《三一來臨歌》的作者", "不詳"), ("《聖哉三一》是為哪個節期寫的", "三一主日")],
    )
    return mk(S)
