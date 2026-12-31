# -*- coding: utf-8 -*-
from pagekit import *
from mini import mk

FILE = "C02-9-grace-faith.html"

L_GRACE = W("英維基 Grace in Christianity", "Grace_in_Christianity")
L_JUST = W("英維基 Justification (theology)", "Justification_(theology)")
L_AG = W("英維基 Amazing Grace", "Amazing_Grace")
L_NEWTON = W("英維基 John Newton", "John_Newton")
L_HFF = W("英維基 How Firm a Foundation", "How_Firm_a_Foundation")
B_EPH2 = bib("弗 2:8-9", "Ephesians 2:8-9")


def build():
    S = dict(
        code="C02.9", door="THEO", zh="恩典與信心", en="Grace & Faith", type="THEO 信仰概念型", typezh="信仰概念型",
        lens="看法 02 神學 · 01 經文", route="站內路線：聖經與神學（待編號）",
        lead="得救是做出來的，還是領受的？這一科只講五樣：恩典、信心、稱義、恩典的管道、各宗派的強調；再用站內兩首詩，看看信徒怎樣唱出領受。",
        hook="我們唱「奇異恩典」的時候，唱的是 John Newton 的詞；維基說，詩的信息是：不論人犯了什麼罪，赦免與救贖都有可能。",
        w1=("Amazing Grace, how sweet the sound", "John Newton 詩的首句（1779 年出版，公有領域）。站內詩頁題為「奇異恩典」。"),
        yt="Amazing+Grace+hymn+New+Britain", ytname="Amazing Grace",
        w3=("你們得救是本乎恩，也因著信；這並不是出於自己，乃是神所賜的；也不是出於行為，免得有人自誇。", "弗 2:8-9", B_EPH2),
        w4=("In Western Christian beliefs, grace is God's favor, and a \"share in the divine life of God\".",
            "在西方基督教的信仰裡，恩典是神的恩惠，也是「分享神的生命」。", L_GRACE), w4name="恩典",
        nb=[("C02.1 神論", "認識一位神", "C02-1-doctrine-of-god.html"), ("C02.2 基督論", "基督是誰", "C02-2-christology.html"),
            ("C02.4 救恩論", "救恩的意思", "C02-4-soteriology.html"), ("C02.7 聖禮", "洗禮與聖餐", "C02-7-sacraments.html"),
            ("C02.8 禱告", "神學與禱告", "C02-8-prayer.html"), ("C03.3 詩歌與教義對話", "詩與教義", "C03-3-hymn-doctrine-dialogue.html")],
        center="你在這裡 · 領受與相信", caption="恩典與信心在信仰門的神學概念一側：旁邊是神論、基督論、救恩論、聖禮與禱告，也連到詩歌與教義對話。方塊都可以點。",
        intro=("<p><strong>恩典與信心（Grace &amp; Faith）</strong>這一科問的是：救恩是賺來的，還是領受的？維基說，西方基督教視恩典為神的恩惠，是不能賺取的自發禮物；"
               "稱義是罪人在神眼中被算為或被成為義。本科只取五樣：<b>恩典、信心、稱義、恩典的管道、各宗派的強調</b>。"
               "救恩的整體見 C02.4，聖禮見 C02.7。</p>"),
        three=[("為什麼要學", "「奇異恩典」人人會唱；知道恩典的意思，才不會把它唱成一句口號。"),
               ("學完你能做什麼", "能說出恩典是什麼；能說出弗 2:8-9 說了什麼；能說出各宗派在稱義上的強調可以不同；能說出一首站內詩怎樣唱恩典。"),
               ("這科不做什麼", "不裁決各宗派的稱義之爭；不評論哪派較合聖經；不替人判斷誰得救。")],
        who=[("小白", "先讀開場詩的第一行，想想「奇異」的是什麼。"),
             ("教者", "用 4.1 的兩首詩，讓學員說說「恩典」在詩裡是誰給的。"),
             ("學者", "想核對，請看第 5 段與英維基各條目。")],
        f2=(("讀", "讀經文"), ("問", "是領受還是賺取"), ("比", "各宗派強調"), ("唱", "詩怎樣說")),
        warn="恩典的管道與稱義的方式，各宗派的強調不同；本頁只列維基的描述，不作裁決。請以所屬教會的信仰告白為準。",
        t32="恩典與信心五詞", r32intro="下表取自英維基；<b>只取最基本的意思</b>，不是完整的救恩教義。",
        tree=[("恩典", ["神的恩惠", "不能賺取"]), ("信心", ["因著信", "非出於行為"]), ("稱義", ["被算為義", "各宗派強調"])],
        r31=[
            ["恩典<div class=\"en-s\">Grace</div>", "西方基督教：神的恩惠，是不能賺取的自發禮物", "弗 2:8-9", "奇異恩典", evc(1, [L_GRACE, B_EPH2])],
            ["信心<div class=\"en-s\">Faith</div>", "經文說得救是因著信，不是出於行為", "弗 2:8-9", "穩當根基", evc(2, [B_EPH2, L_HFF], "詮釋")],
            ["稱義<div class=\"en-s\">Justification</div>", "罪人在神眼中被算為或被成為義的事件或過程", "—", "—", evc(1, [L_JUST])],
            ["恩典的管道<div class=\"en-s\">Means of grace</div>", "維基：路德宗說是「福音與聖禮」；各宗派的看法不同", "—", "—", evc(1, [L_GRACE])],
            ["發起者<div class=\"en-s\">Initiative</div>", "維基：西方基督教認為，恩典的關係中，主動的一方永遠是神", "弗 2:8-9", "奇異恩典", evc(1, [L_GRACE, B_EPH2])],
        ],
        r32=[
            ["恩典", "維基：西方的信仰裡，恩典是神的恩惠；是「慷慨、自由、全然意想不到而不配得」的禮物，不能賺取", "弗 2:8-9", "—", evc(1, [L_GRACE, B_EPH2], "可核對")],
            ["東西方的說法", "維基：東正教視恩典為神未受造的能力；東方基督徒常以彼後 1:4 的「與神的性情有份」來理解", "—", "—", evc(1, [L_GRACE], "可核對")],
            ["一致的地方", "維基：天主教、東正教與新教都同意恩典是神的恩賜，如弗 2:8", "弗 2:8-9", "—", evc(1, [L_GRACE, B_EPH2], "可核對")],
            ["稱義", "維基：罪人在神眼中被算為或被成為義的事件或過程；歷史上對稱義的方式有分歧", "—", "—", evc(1, [L_JUST], "可核對")],
            ["1999 共同宣言", "維基：多個大宗派已認可 1999 年路德宗與天主教的《稱義教義共同宣言》，指出各宗派的不同強調", "—", "—", evc(1, [L_JUST], "可核對")],
        ],
        bound_h="不作裁決：", bound_t="本表不裁決稱義是「算為義」還是「成為義」，也不評論各宗派的恩典觀；經文與詩的連結屬第二層詮釋。",
        cards=[
            dict(zh="奇異恩典", en="Amazing Grace, How Sweet the Sound", id="hymn_most_0121", rows=[
                ("詞", "John Newton；1779 年出版於 Olney Hymns（維基）"),
                ("信息", "維基：不論人犯了什麼罪，赦免與救贖都有可能；靈魂可以從絕望中被拯救"),
                ("作者", "維基：英國福音派聖公會神職；曾是奴隸船船長，後來成為廢奴支持者"),
                ("曲", "維基：1835 年起多配 New Britain")],
                ver=vf("詩的背景") + "：見 " + L_AG + "；" + vf("作者") + "：見 " + L_NEWTON,
                note="維基說詞出於 Newton 的個人經歷；每一句與恩典教義的對應，是本站的詮釋，不是維基的記載。"),
            dict(zh="穩當根基", en="How Firm a Foundation", id="hymn_most_0088", rows=[
                ("出處", "維基：1787 年收入 John Rippon 的 A Selection of Hymns；署名只作「K」"),
                ("作者", "維基：「K」可能指 Robert Keen(e)；也有人提出其他名字，作者未定"),
                ("曲", "維基：最常配 Foundation（1832 年見於 Joseph Funk 的曲集）"),
                ("流傳", "維基：1835 年收入摩門教首本詩本；也是 Robert E. Lee 喜愛的詩")],
                ver=vf("詩的來源") + "：見 " + L_HFF,
                note="本站詩庫另標作者為 George Keith；維基說作者未定，本站不作裁決。詩與「信心」的連結是本站詮釋。"),
        ],
        t41="站內兩首：領受與信靠",
        r41=[["奇異恩典（0121）", "唱出赦免與救贖不論罪的大小都有可能", "維基：1779 年；Newton 的經歷", evc(1, [L_AG, L_NEWTON])],
             ["穩當根基（0088）", "唱出信靠神的應許（詮釋）", "維基：1787 年；署名「K」，作者未定", evc(1, [L_HFF])]],
        obs=[("恩典是「給」的，不是「賺」的。", "維基說恩典不能賺取；弗 2:8-9 說得救不是出於行為。", "l1"),
             ("各宗派都說恩典，但管道的說法不同。", "維基說恩典的管道是分隔天主教與新教、加爾文與阿民念的「分水嶺」之一；本站不作裁決。", "l1"),
             ("詩把教義唱成了「我」。", "《奇異恩典》以第一人稱說出領受，是教學上的觀察，不是維基的記載。", "l2")],
        l1="Grace in Christianity、Justification (theology)、Amazing Grace、John Newton、How Firm a Foundation（英維基）；弗 2:8-9（和合本）。",
        l2="「詩把教義唱成了我」等教學說明；詩與恩典、信心的對應。",
        l3="各宗派稱義與恩典管道的完整比較；《穩當根基》作者的確定；各詩本的詩文差異；影片；教學的課時安排。",
        internal=[("C02-4-soteriology.html", "C02.4 救恩論（站內）"), ("C02-7-sacraments.html", "C02.7 聖禮（站內）"),
                  ("C03-3-hymn-doctrine-dialogue.html", "C03.3 詩歌與教義對話（站內）"), ("../prisms/prism_02_theology.html", "十五看法 · 02 神學（站內）"),
                  ("../prisms/prism_01_scripture.html", "十五看法 · 01 經文（站內）"), ("../yt_library.html", "聖詩影音庫（站內）")],
        wiki=[("Grace in Christianity", "Grace_in_Christianity"), ("Justification (theology)", "Justification_(theology)"),
              ("Amazing Grace", "Amazing_Grace"), ("John Newton", "John_Newton"), ("How Firm a Foundation", "How_Firm_a_Foundation")],
        card_name="恩典詩對照卡（可列印）",
        terms=["恩典 · Grace", "信心 · Faith", "稱義 · Justification", "恩典的管道 · Means of grace", "預先的恩典 · Prevenient grace", "公義 · Righteousness",
               "救贖 · Redemption", "赦免 · Forgiveness", "福音 · Gospel", "聖禮 · Sacrament"],
        bounds=["尚未有已核實的影片；請自行搜尋判斷。",
                "各宗派的稱義與恩典觀本站不裁決；請以所屬教會為準。",
                '<span class="pending">待核</span> 《穩當根基》的作者；各詩本的詩文差異。'],
        f6=(("讀", "練習 A：讀經文"), ("玩", "配對小遊戲"), ("說", "練習 B：討論"), ("備", "練習 C：備課")),
        ex=(("① 練習 A：讀經文 · 5 分鐘 · 個人", "讀弗 2:8-9，圈出「恩」「信」「行為」三個詞，寫下它們的關係，再說說《奇異恩典》哪一句與它最近。", "我的想法……"),
            ("② 配對小遊戲：這句話說的是什麼？", "答案取自 3.2 與維基 Grace in Christianity、Justification（第一層「可核對」）。"),
            ("③ 練習 B：小組討論 · 10 分鐘 · 小組", "你的教會怎樣說「恩典」和「行為」的關係？別的宗派可能怎樣不同？（討論，不作裁決）", "我們的討論記錄……"),
            ("④ 練習 C：備課 · 20 分鐘 · 教者", "設計一個 15 分鐘活動：用《奇異恩典》與弗 2:8-9，帶學員說說「領受」。結尾說明：各宗派的理解不同，請以所屬教會為準。"),
            '<a href="C02-4-soteriology.html">打開 C02.4 救恩論 →</a>',
            [("C02-4-soteriology.html", "同門 · 救恩", "C02.4 救恩論", "救恩的意思"),
             ("C03-3-hymn-doctrine-dialogue.html", "同門 · 延伸", "C03.3 詩歌與教義對話", "詩與教義"),
             ("C02-8-prayer.html", "同門 · 前一科", "C02.8 禱告", "神學與禱告")]),
        qa=[("維基說西方基督教視恩典為什麼？", "神的恩惠，不能賺取的禮物。"), ("弗 2:8-9 說得救是出於什麼？", "恩，並因著信，不是出於行為。"),
            ("《奇異恩典》的作詞者是誰？", "John Newton。"), ("《穩當根基》在維基署名什麼？", "K。")],
        pairs=[("神的恩惠，不能賺取的禮物", "恩典"), ("罪人在神眼中被算為或被成為義", "稱義"), ("《奇異恩典》的作詞者", "John Newton"),
               ("《穩當根基》1787 年的署名", "K"), ("弗 2:8-9 說得救不是出於", "行為")],
    )
    return mk(S)
