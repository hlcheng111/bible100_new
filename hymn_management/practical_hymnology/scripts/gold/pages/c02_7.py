# -*- coding: utf-8 -*-
from pagekit import *
from mini import mk

FILE = "C02-7-sacraments.html"

L_SAC = W("英維基 Sacrament", "Sacrament")
L_BAP = W("英維基 Baptism", "Baptism")
L_EUC = W("英維基 Eucharist", "Eucharist")
L_SAW = W("英維基 Michael Saward (priest)", "Michael_Saward_(priest)")
L_BUN = W("英維基 Bunessan", "Bunessan")
B_MATT28 = bib("太 28:19", "Matthew 28:19")
B_1COR = bib("林前 11:26", "1 Corinthians 11:26")
B_ROM6 = bib("羅 6:4", "Romans 6:4")


def build():
    S = dict(
        code="C02.7", door="THEO", zh="聖禮", en="Sacraments", type="THEO 信仰概念型", typezh="信仰概念型",
        lens="看法 02 神學 · 08 禮儀", route="站內路線：聖經與神學（待編號）",
        lead="洗禮與聖餐，是教會最古老的儀式。這一科只講五樣：聖禮是什麼、洗禮、聖餐、各宗派的不同、詩歌裡的聖禮；再用站內兩首詩，看看詩歌怎樣陪人走過這些儀式。",
        hook="我們唱「水禮印記」的時候，唱的是洗禮的詩；本站詩庫標為 Baptized in Water，作者 Michael Saward，曲 BUNESSAN。",
        w1=("Baptized in water", "站內詩頁題為「水禮印記」，標為 Michael Saward（本站詩庫），曲 BUNESSAN。只引首句，不引全文。"),
        yt="Baptized+in+water+sealed+by+the+Spirit+Bunessan", ytname="Baptized in Water",
        w3=("所以，你們要去，使萬民作我的門徒，奉父、子、聖靈的名給他們施洗，", "太 28:19", B_MATT28),
        w4=("A sacrament is a Christian rite which is recognized as being particularly important and significant.",
            "聖禮是基督教中被認為特別重要、有意義的禮儀。", L_SAC), w4name="聖禮",
        nb=[("C02.4 救恩論", "救恩的意義", "C02-4-soteriology.html"), ("C02.5 教會論", "教會是什麼", "C02-5-ecclesiology.html"),
            ("C02.8 禱告", "禱告的神學", "C02-8-prayer.html"), ("C02.9 恩典與信心", "恩典與信", "C02-9-grace-faith.html"),
            ("D01.7 詩歌與聖禮", "崇拜中的聖禮", "D01-7-hymns-sacraments.html"), ("C03.1 信經", "信仰的告白", "C03-1-creeds.html")],
        center="你在這裡 · 聖禮", caption="聖禮在信仰門的教義區：旁邊是救恩論、教會論、禱告、恩典與信心，也連到教會門的詩歌與聖禮和信經。方塊都可以點。",
        intro=("<p><strong>聖禮（Sacraments）</strong>這一科問的是：洗禮與聖餐是什麼？詩歌怎樣陪人走過？維基說，聖禮是基督教中特別重要的禮儀；"
               "各宗派對聖禮的數目與意義有不同看法。本科只取五樣：<b>聖禮是什麼、洗禮、聖餐、各宗派的不同、詩歌裡的聖禮</b>。教會論見 C02.5，崇拜中的聖禮見 D01.7。</p>"),
        three=[("為什麼要學", "洗禮與聖餐常有詩歌相伴；知道聖禮是什麼，才懂詩歌為什麼這樣唱。"),
               ("學完你能做什麼", "能說出聖禮的基本定義；能說出洗禮與聖餐各是什麼；能說出各宗派承認的聖禮數目不同；能說出一首站內詩怎樣與洗禮相連。"),
               ("這科不做什麼", "不評各宗派聖禮的對錯；不替任何一方定論；不寫完整的聖禮神學。")],
        who=[("小白", "先讀開場詩的第一行，想想你見過的洗禮。"),
             ("教者", "用 4.1 的兩首詩，讓學員說說「這首詩在什麼場合唱」。"),
             ("學者", "想核對，請看第 5 段與英維基各條目。")],
        f2=(("識", "認識聖禮"), ("看", "看經文"), ("比", "比較宗派"), ("唱", "唱一首詩")),
        warn="各宗派對聖禮的數目、意義與施行方式有不同主張；本頁只列維基的基本事實，不評各宗派。",
        t32="聖禮五件事", r32intro="下表取自英維基；<b>只取最基本的事實</b>，不是完整的聖禮神學。",
        tree=[("聖禮", ["洗禮", "聖餐"]), ("宗派", ["七項", "兩項"]), ("詩歌", ["水禮印記"])],
        r31=[
            ["聖禮<div class=\"en-s\">Sacrament</div>", "基督教中特別重要的禮儀；各宗派對數目與意義有不同看法", "太 28:19", "水禮印記", evc(1, [L_SAC, B_MATT28])],
            ["洗禮<div class=\"en-s\">Baptism</div>", "維基：基督教的入門禮，幾乎都用水；可用澆水或浸入", "羅 6:4", "水禮印記", evc(1, [L_BAP, B_ROM6])],
            ["聖餐<div class=\"en-s\">Eucharist</div>", "維基：又稱聖餐、主的晚餐；基督徒相信是耶穌在最後晚餐時所設立", "林前 11:26", "—", evc(1, [L_EUC, B_1COR])],
            ["七項與兩項<div class=\"en-s\">Seven and two</div>", "維基：天主教等承認七項；改革宗等主要承認洗禮與聖餐兩項", "—", "—", evc(1, [L_SAC])],
            ["詩歌裡的聖禮<div class=\"en-s\">Hymns</div>", "把洗禮的詩連到太 28:19 與羅 6:4，是詮釋", "太 28:19", "水禮印記", evc(2, [B_MATT28, B_ROM6], "詮釋")],
        ],
        r32=[
            ["聖禮的定義", "維基：許多宗派採用奧古斯丁的定義：由耶穌基督設立的、內在恩典的外在記號", "太 28:19", "—", evc(1, [L_SAC, B_MATT28], "可核對")],
            ["聖禮的數目", "維基：天主教、胡斯派、老天主教承認七項；改革宗傳統主要承認洗禮與聖餐兩項；聖公會與循道衛理教導「基督所設立的有兩項」", "—", "—", evc(1, [L_SAC], "可核對")],
            ["洗禮", "維基：基督教的入門禮；原字 báptisma 意為「浸」；可用澆水、浸入；大多數教會視為聖禮，部分視為禮儀（ordinance）", "羅 6:4", "—", evc(1, [L_BAP, B_ROM6], "可核對")],
            ["三一公式的洗禮", "維基：大多數主流教派按三一公式施洗，被視為教會合一的基礎", "太 28:19", "—", evc(1, [L_BAP, B_MATT28], "可核對")],
            ["聖餐", "維基：eucharistia 意為「感恩」；基督徒相信是耶穌在最後晚餐設立；大多數教會視為聖禮，部分視為禮儀", "林前 11:26", "—", evc(1, [L_EUC, B_1COR], "可核對")],
        ],
        bound_h="不作裁決：", bound_t="各宗派對聖禮的數目、意義、施洗的方式與對象，有不同主張；本頁只列維基的說明，不評各宗派，也不替任何一方定論。",
        cards=[
            dict(zh="水禮印記", en="Baptized in Water", id="hymn_most_0132", rows=[
                ("題目", "Baptized in Water（本站詩庫）"),
                ("作者", "Michael Saward（本站詩庫標記）；維基：英國聖公會神父、作家與詩歌作者（1932–2015）"),
                ("曲", "BUNESSAN（本站詩庫）；維基：本是蓋爾語聖誕歌的曲調"),
                ("狀態", "維基的 Saward 條未提這首詩；詩的寫作背景待查")],
                ver=vf("作者背景") + "：見 " + L_SAW + "；曲調見 " + L_BUN + "；<span class=\"ev l3\">待查證</span> 詩的寫作背景。",
                note="維基只說明 Saward 的身分與 Bunessan 的曲調背景，沒有說明這首詩；詩的背景本站暫未核實。"),
            dict(zh="（本站未列中文題）", en="Dying You Destroyed Our Death", id="hymn_most_0148", rows=[
                ("題目", "Dying you destroyed our death（本站詩庫）"),
                ("作者", "Curt Oliver（本站詩庫標記）"),
                ("曲", "MEMORIAL ACCLAMATION（本站詩庫）"),
                ("狀態", "這首歌暫無可核對的專條；本站詩庫的中文題目欄空缺，本站不補寫")],
                ver=vf("歌的背景") + "：<span class=\"ev l3\">待查證</span>",
                note="本站只列詩庫資料；歌的背景、版權與用途暫未核實，也不採用未經核實的說法，也不引全文。"),
        ],
        t41="站內兩首：與聖禮相關的詩",
        r41=[["水禮印記（0132）", "標題指向洗禮；曲調有清楚的來歷", "維基：Saward 的身分；Bunessan 的曲調", evc(1, [L_SAW, L_BUN])],
             ["Dying you destroyed our death（0148）", "曲名 MEMORIAL ACCLAMATION；詩本身待查", "詩庫資料；背景待查", evc(3, [], "待查證")]],
        obs=[("洗禮是入門禮。", "維基說洗禮是基督教的入門禮，幾乎都用水。", "l1"),
             ("聖餐與感恩相連。", "維基說 eucharistia 的原意是「感恩」。", "l1"),
             ("詩歌陪伴聖禮。", "把兩首詩連到洗禮與聖餐，是教學上的連結，不是維基對這兩首詩的記載。", "l2")],
        l1="Sacrament、Baptism、Eucharist、Michael Saward (priest)、Bunessan（英維基）；太 28:19、林前 11:26、羅 6:4（和合本）。",
        l2="「詩歌陪伴聖禮」等教學說明；詩與聖禮的對應。",
        l3="兩首詩的寫作背景與版權；各宗派聖禮的施行細節；影片；教學的課時安排。",
        internal=[("D01-7-hymns-sacraments.html", "D01.7 詩歌與聖禮（站內）"), ("C02-5-ecclesiology.html", "C02.5 教會論（站內）"),
                  ("C02-9-grace-faith.html", "C02.9 恩典與信心（站內）"), ("../prisms/prism_02_theology.html", "十五看法 · 02 神學（站內）"),
                  ("../prisms/prism_08_liturgy.html", "十五看法 · 08 禮儀（站內）"), ("../yt_library.html", "聖詩影音庫（站內）")],
        wiki=[("Sacrament", "Sacrament"), ("Baptism", "Baptism"), ("Eucharist", "Eucharist"),
              ("Michael Saward (priest)", "Michael_Saward_(priest)"), ("Bunessan", "Bunessan")],
        card_name="聖禮檢視卡（可列印）",
        terms=["聖禮 · Sacrament", "洗禮 · Baptism", "聖餐 · Eucharist", "禮儀 · Ordinance", "三一 · Trinity", "恩典 · Grace",
               "記號 · Sign", "紀念 · Memorial", "入門 · Initiation", "合一 · Unity"],
        bounds=["尚未有已核實的影片；請自行搜尋判斷。",
                "各宗派的聖禮數目、意義與施行方式，本站不作裁決。",
                '<span class="pending">待核</span> 兩首詩的寫作背景與版權。'],
        f6=(("想", "練習 A：我見過的"), ("玩", "配對小遊戲"), ("說", "練習 B：討論"), ("備", "練習 C：備課")),
        ex=(("① 練習 A：我見過的 · 5 分鐘 · 個人", "回想你見過的一次洗禮或聖餐，寫下當時唱的詩，或你的感受。", "我的一句話……"),
            ("② 配對小遊戲：這句話說的是什麼？", "答案取自 3.2 與維基 Sacrament、Baptism、Eucharist（第一層「可核對」）。"),
            ("③ 練習 B：小組討論 · 10 分鐘 · 小組", "我們教會怎樣看洗禮與聖餐？詩歌在其中有什麼作用？（討論，沒有標準答案）", "我們的討論記錄……"),
            ("④ 練習 C：備課 · 20 分鐘 · 教者", "設計一個 15 分鐘活動：用太 28:19 與〈水禮印記〉，帶學員認識洗禮。結尾說明：各宗派對聖禮的看法不同，本站不作裁決。"),
            '<a href="D01-7-hymns-sacraments.html">打開 D01.7 詩歌與聖禮 →</a>',
            [("C02-8-prayer.html", "同區 · 下一科", "C02.8 禱告", "禱告的神學"),
             ("C02-5-ecclesiology.html", "同區 · 前科", "C02.5 教會論", "教會是什麼"),
             ("D01-7-hymns-sacraments.html", "跨門 · 延伸", "D01.7 詩歌與聖禮", "崇拜中的聖禮")]),
        qa=[("天主教承認多少項聖禮？", "七項。"), ("洗禮是基督教的什麼禮？", "入門禮。"),
            ("eucharistia 的原意是什麼？", "感恩。"), ("Bunessan 本是什麼歌的曲調？", "蓋爾語聖誕歌。")],
        pairs=[("天主教承認的聖禮數目", "七"), ("基督教的入門禮", "洗禮"), ("eucharistia 的原意", "感恩"),
               ("改革宗主要承認的聖禮數目", "兩"), ("〈水禮印記〉的作者", "Michael Saward")],
    )
    return mk(S)
