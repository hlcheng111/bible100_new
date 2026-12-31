# -*- coding: utf-8 -*-
from pagekit import *
from mini import mk

FILE = "C02-5-ecclesiology.html"

L_ECC = W("英維基 Ecclesiology", "Ecclesiology")
L_MARKS = W("英維基 Four Marks of the Church", "Four_Marks_of_the_Church")
L_COF = W("英維基 The Church's One Foundation", "The_Church's_One_Foundation")
L_STONE = W("英維基 Samuel John Stone", "Samuel_John_Stone")
L_DWIGHT = W("英維基 Timothy Dwight IV", "Timothy_Dwight_IV")
B_MT16 = bib("太 16:18", "Matthew 16:18")
B_1COR12 = bib("林前 12:27", "1 Corinthians 12:27")


def build():
    S = dict(
        code="C02.5", door="THEO", zh="教會論", en="Ecclesiology", type="THEO 信仰概念型", typezh="信仰概念型",
        lens="看法 02 神學 · 09 教會", route="站內路線：聖經與神學（待編號）",
        lead="教會是什麼？這一科只講五樣：教會論、教會的四個特質、建造在磐石上、基督的身體、詩歌裡的教會；再用站內兩首詩，看看信徒怎樣唱出「教會」。",
        hook="我們唱「教會獨一的根基」的時候，唱的是 Samuel John Stone 在 1860 年代寫的詩；維基說，這首詩是為回應南非教會的分裂而寫。",
        w1=("The Church's one foundation is Jesus Christ her Lord", "Samuel John Stone 詩的首句（1860 年代，公有領域）。站內詩頁題為「教會獨一的根基」，曲名 AURELIA。"),
        yt="The+Church%27s+One+Foundation+Aurelia+hymn", ytname="The Church's One Foundation",
        w3=("我還告訴你，你是彼得，我要把我的教會建造在這磐石上；陰間的權柄（權柄：原文是門），不能勝過他。", "太 16:18", B_MT16),
        w4=("In Christian theology, ecclesiology is the study of the Church, the origins of Christianity, its relationship to Jesus, its role in salvation, its polity, its discipline, its eschatology, and its leadership.",
            "在基督教神學中，教會論是對教會的研究：基督教的起源、與耶穌的關係、在救恩裡的角色、體制、紀律、末世論與領導。", L_ECC), w4name="教會論",
        nb=[("C02.1 神論", "認識一位神", "C02-1-doctrine-of-god.html"), ("C02.4 救恩論", "救恩的意思", "C02-4-soteriology.html"),
            ("C02.6 末世論", "盼望的神學", "C02-6-eschatology.html"), ("C02.7 聖禮", "洗禮與聖餐", "C02-7-sacraments.html"),
            ("C03.1 信經", "教會的信仰告白", "C03-1-creeds.html"), ("D01.1 崇拜程序與禮儀", "教會怎樣敬拜", "D01-1-order-of-worship-liturgy.html")],
        center="你在這裡 · 教會是什麼", caption="教會論在信仰門的神學概念一側：旁邊是神論、救恩論、末世論與聖禮，也連到信經與崇拜。方塊都可以點。",
        intro=("<p><strong>教會論（Ecclesiology）</strong>這一科問的是：教會是什麼？維基說，教會論是對教會的研究，包括它與耶穌的關係、在救恩裡的角色、體制與領導；"
               "傳統上用「一、聖、公、使徒」四個詞來描述教會。本科只取五樣：<b>教會論、四個特質、磐石、基督的身體、詩歌裡的教會</b>。"
               "信經見 C03.1，聖禮見 C02.7。</p>"),
        three=[("為什麼要學", "會眾唱「教會」的詩很多；不知道教會論，容易把「教會」只當成一座建築或一個聚會。"),
               ("學完你能做什麼", "能說出教會論是什麼；能說出尼西亞信經的四個詞；能說出一首站內詩怎樣描寫教會；知道各宗派對這些詞的解釋可以不同。"),
               ("這科不做什麼", "不裁決各宗派的教會觀；不評論哪個體制較合聖經；不替教會決定怎樣治理。")],
        who=[("小白", "先讀開場詩的第一行，想想「根基」是什麼意思。"),
             ("教者", "用 4.1 的兩首詩，讓學員說說「教會」在詩裡是誰。"),
             ("學者", "想核對，請看第 5 段與英維基各條目。")],
        f2=(("讀", "讀經文"), ("問", "教會是什麼"), ("比", "各宗派說法"), ("唱", "詩怎樣說")),
        warn="各宗派對「教會」的理解不同；本頁只列維基與信經用語，不作裁決。請以所屬教會的信仰告白為準。",
        t32="教會論五詞", r32intro="下表取自英維基；<b>只取最基本的意思</b>，不是完整的教會論。",
        tree=[("教會", ["教會論", "四個特質"]), ("經文", ["磐石", "基督的身體"]), ("詩歌", ["根基", "愛教會"])],
        r31=[
            ["教會論<div class=\"en-s\">Ecclesiology</div>", "對教會的研究：起源、與耶穌的關係、救恩角色、體制、紀律、末世論、領導", "太 16:18", "教會獨一的根基", evc(1, [L_ECC, B_MT16])],
            ["四個特質<div class=\"en-s\">Four Marks</div>", "尼西亞信經的「一、聖、公、使徒」教會", "—", "—", evc(1, [L_MARKS])],
            ["磐石<div class=\"en-s\">Rock</div>", "太 16:18 的「磐石」指什麼，各宗派解釋不同", "太 16:18", "教會獨一的根基", evc(2, [B_MT16, L_COF], "詮釋")],
            ["基督的身體<div class=\"en-s\">Body of Christ</div>", "經文以身體與肢體描述信徒與基督、信徒之間的關係", "林前 12:27", "—", evc(2, [B_1COR12], "詮釋")],
            ["詩歌裡的教會<div class=\"en-s\">Church in hymns</div>", "維基：Stone 的詩出自使徒信經第九條「聖而公的教會」", "—", "教會獨一的根基；我爱教會", evc(1, [L_COF, L_STONE])],
        ],
        r32=[
            ["教會論", "維基：對教會的研究；也可指某個宗派自己的教會特色，如天主教、新教的教會論", "太 16:18", "—", evc(1, [L_ECC, B_MT16], "可核對")],
            ["早期的爭議", "維基：早期有外邦信徒的地位、由長老會議或單一主教治理、羅馬主教的權威、教會與國家等問題", "—", "—", evc(1, [L_ECC], "可核對")],
            ["四個特質", "維基：「一、聖、公、使徒」出自 381 年君士坦丁堡會議完成的尼西亞信經；各宗派解釋很不同", "—", "—", evc(1, [L_MARKS], "可核對")],
            ["「公」字的處理", "維基：有些新教徒在信經中把 catholic 換成 universal", "—", "—", evc(1, [L_MARKS], "可核對")],
            ["詩的背景", "維基：Stone 的〈教會獨一的根基〉是為回應南非教會的分裂而寫，收入 1866 年 Lyra Fidelium", "—", "教會獨一的根基", evc(1, [L_COF, L_STONE], "可核對")],
        ],
        bound_h="不作裁決：", bound_t="本表不裁決各宗派的教會觀，也不評論哪一種體制較合聖經；「磐石」與「基督的身體」的經文應用屬第二層詮釋。",
        cards=[
            dict(zh="教會獨一的根基", en="The Church's One Foundation", id="hymn_most_0061", rows=[
                ("詞", "Samuel John Stone，1860 年代（維基）；英國聖公會司鐸"),
                ("背景", "維基：回應南非教會因 Colenso 主教引起的分裂；收入 1866 年 Lyra Fidelium，位於使徒信經第九條"),
                ("曲", "維基：通常配 Samuel Sebastian Wesley 的 Aurelia"),
                ("流傳", "維基：後來被改為五節收入 Hymns Ancient and Modern；1885 年增三節作遊行詩")],
                ver=vf("詩的背景") + "：見 " + L_COF + "；" + vf("作者") + "：見 " + L_STONE,
                note="維基說這首詩源於一場教會的分裂；詩如何評價那場爭議，本站不作斷言。"),
            dict(zh="我爱教會", en="I Love Your Church, O Lord", id="hymn_most_0060", rows=[
                ("詞", "Timothy Dwight（本站詩庫）"),
                ("作者", "維基：1752–1817，美國公理會牧師、神學家、耶魯學院第八任校長"),
                ("曲", "ST. THOMAS（本站詩庫）"),
                ("狀態", "維基的 Dwight 條目沒有提這首詩，本科暫無該詩專條")],
                ver=vf("作者的身份") + "：見 " + L_DWIGHT + "；<span class=\"ev l3\">待查證</span> 詩的來源與背景。",
                note="本站詩庫把這首詩歸給 Dwight；維基的 Dwight 條目沒有提到，故這一點為待查證。"),
        ],
        t41="站內兩首：詩歌怎樣唱教會",
        r41=[["教會獨一的根基（0061）", "以基督為教會的根基；寫於教會分裂之時", "維基：1866 年；Aurelia 曲", evc(1, [L_COF, L_STONE])],
             ["我爱教會（0060）", "表達對教會的愛（本站詩庫）", "維基：只有作者條目；詩本身待查", evc(3, [L_DWIGHT], "待查證")]],
        obs=[("教會的詩，常常出自教會的難處。", "維基說《教會獨一的根基》是為回應分裂而寫；這是歷史背景，不是對那場爭議的裁決。", "l1"),
             ("信經用字，各宗派理解不同。", "維基說「一、聖、公、使徒」被多個宗派誦讀，但解釋很不同；有些新教徒把 catholic 換成 universal。", "l1"),
             ("「根基」可以連到不同經文。", "把詩的「根基」連到太 16:18 或林前 12 章，是教學上的連結，不是維基的記載。", "l2")],
        l1="Ecclesiology、Four Marks of the Church、The Church's One Foundation、Samuel John Stone、Timothy Dwight IV（英維基）；太 16:18、林前 12:27（和合本）。",
        l2="「根基連到太 16:18」「基督的身體」等經文應用；詩與教會論的對應。",
        l3="《我爱教會》的作者與背景；各宗派教會觀的比較；各詩本的詩文差異；影片；教學的課時安排。",
        internal=[("C02-1-doctrine-of-god.html", "C02.1 神論（站內）"), ("C02-7-sacraments.html", "C02.7 聖禮（站內）"),
                  ("C03-1-creeds.html", "C03.1 信經（站內）"), ("../prisms/prism_02_theology.html", "十五看法 · 02 神學（站內）"),
                  ("../prisms/prism_09_church.html", "十五看法 · 09 教會（站內）"), ("../yt_library.html", "聖詩影音庫（站內）")],
        wiki=[("Ecclesiology", "Ecclesiology"), ("Four Marks of the Church", "Four_Marks_of_the_Church"),
              ("The Church's One Foundation", "The_Church's_One_Foundation"), ("Samuel John Stone", "Samuel_John_Stone"),
              ("Timothy Dwight IV", "Timothy_Dwight_IV")],
        card_name="教會詩對照卡（可列印）",
        terms=["教會論 · Ecclesiology", "教會 · Church", "一 · One", "聖 · Holy", "公 · Catholic", "使徒 · Apostolic",
               "尼西亞信經 · Nicene Creed", "基督的身體 · Body of Christ", "根基 · Foundation", "分裂 · Schism"],
        bounds=["尚未有已核實的影片；請自行搜尋判斷。",
                "各宗派的教會觀本站不裁決；請以所屬教會為準。",
                '<span class="pending">待核</span> 《我爱教會》的作者與背景；各詩本的詩文差異。'],
        f6=(("讀", "練習 A：讀經文"), ("玩", "配對小遊戲"), ("說", "練習 B：討論"), ("備", "練習 C：備課")),
        ex=(("① 練習 A：讀經文 · 5 分鐘 · 個人", "讀太 16:18 與林前 12:27，寫下這兩處經文各怎樣描述教會，並說說《教會獨一的根基》的第一行與哪一處較近。", "我的想法……"),
            ("② 配對小遊戲：這句話說的是什麼？", "答案取自 3.2 與維基 Ecclesiology、Four Marks of the Church（第一層「可核對」）。"),
            ("③ 練習 B：小組討論 · 10 分鐘 · 小組", "你的教會怎樣理解「一、聖、公、使徒」？別的宗派可能怎樣不同？（討論，不作裁決）", "我們的討論記錄……"),
            ("④ 練習 C：備課 · 20 分鐘 · 教者", "設計一個 15 分鐘活動：用《教會獨一的根基》與太 16:18，帶學員說說「教會是誰」。結尾說明：各宗派的理解不同，請以所屬教會為準。"),
            '<a href="C02-7-sacraments.html">打開 C02.7 聖禮 →</a>',
            [("C02-7-sacraments.html", "同門 · 下一科", "C02.7 聖禮", "洗禮與聖餐"),
             ("C03-1-creeds.html", "同門 · 信經", "C03.1 信經", "教會的信仰告白"),
             ("D01-1-order-of-worship-liturgy.html", "跨門 · 教會", "D01.1 崇拜程序與禮儀", "教會怎樣敬拜")]),
        qa=[("維基說教會論是對什麼的研究？", "對教會的研究。"), ("尼西亞信經用哪四個詞描述教會？", "一、聖、公、使徒。"),
            ("《教會獨一的根基》的作詞者是誰？", "Samuel John Stone。"), ("維基說這首詩寫於什麼事之後？", "南非教會的分裂。")],
        pairs=[("對教會的研究", "教會論"), ("尼西亞信經描述教會的四個詞，第一個是", "一"), ("《教會獨一的根基》的作詞者", "Samuel John Stone"),
               ("《教會獨一的根基》通常配的曲名", "Aurelia"), ("維基說這首詩是為回應什麼而寫", "教會的分裂")],
    )
    return mk(S)
