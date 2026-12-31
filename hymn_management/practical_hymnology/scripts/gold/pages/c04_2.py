# -*- coding: utf-8 -*-
from pagekit import *
from mini import mk

FILE = "C04-2-spiritual-traditions.html"

L_SPIR = W("英維基 Spirituality", "Spirituality")
L_TAIZE = W("英維基 Taizé Community", "Taizé_Community")
L_GREG = W("英維基 Gregorian chant", "Gregorian_chant")
L_CWM = W("英維基 Contemporary worship music", "Praise_and_worship_music")
B_PS46 = bib("詩 46:10", "Psalm 46:10")
B_EPH5 = bib("弗 5:19", "Ephesians 5:19")


def build():
    S = dict(
        code="C04.2", door="THEO", zh="詩歌與屬靈傳統", en="Spiritual Traditions", type="THEO 信仰概念型", typezh="信仰概念型",
        lens="看法 02 神學 · 08 禮儀", route="站內路線：聖經與神學（待編號）",
        lead="不同的教會傳統，用不同的方式唱出對神的渴慕。這一科只講五樣：屬靈傳統、素歌、泰澤、當代敬拜、安靜；再用站內兩首詩，看看詩歌怎樣幫助人安靜與祈禱。",
        hook="我們唱「求祢俯聽我」的時候，唱的是泰澤式的簡短祈禱歌；維基說，泰澤團體的簡單、沉思式的詩歌，幫助人祈禱與安靜。",
        w1=("O Lord, hear my prayer", "站內詩頁題為「求祢俯聽我」，曲名 HEAR MY PRAYER，標為泰澤（TAIZE，本站詩庫）。只引首句，不引全文。"),
        yt="Taize+O+Lord+hear+my+prayer+chant", ytname="O Lord, Hear My Prayer (Taizé)",
        w3=("你們要休息，要知道我是神！我必在外邦中被尊崇，在遍地上也被尊崇。", "詩 46:10", B_PS46),
        w4=("Central to its contemplative atmosphere are simple, meditative chants that support prayer and silence.",
            "泰澤團體的靜觀氣氛，核心是支持祈禱與靜默的簡單、沉思的詩歌。", L_TAIZE), w4name="泰澤",
        nb=[("C04.1 詩歌靈修法", "用詩歌靈修", "C04-1-hymn-based-devotion.html"), ("C04.3 聖詩神學總論", "詩歌的神學", "C04-3-theology-of-hymnody.html"),
            ("C02.8 禱告", "禱告的神學", "C02-8-prayer.html"), ("D01.8 詩歌與禱告", "崇拜中的禱告", "D01-8-hymns-prayer.html"),
            ("D01.2 敬拜神學", "敬拜的神學", "D01-2-theology-of-worship.html"), ("A06.1 聖詩風格", "各種風格", "A06-1-hymn-styles.html")],
        center="你在這裡 · 傳統與安靜", caption="詩歌與屬靈傳統在信仰門的詩歌神學區：旁邊是靈修法、詩歌神學、禱告、崇拜中的禱告與敬拜神學，也連到音樂門的聖詩風格。方塊都可以點。",
        intro=("<p><strong>詩歌與屬靈傳統（Spiritual Traditions）</strong>這一科問的是：不同的教會傳統怎樣用詩歌幫助人親近神？維基說，「屬靈」這個詞的意思隨時代而擴大；"
               "在早期基督教中，指向聖靈而活的生命。本科只取五樣：<b>屬靈傳統、素歌、泰澤、當代敬拜、安靜</b>。靈修法見 C04.1，禱告見 C02.8。</p>"),
        three=[("為什麼要學", "不同教會的詩歌風格很不同；知道各有傳統，才不會把「自己習慣的」當成「唯一的」。"),
               ("學完你能做什麼", "能說出素歌、泰澤與當代敬拜音樂各是什麼；能說出泰澤詩歌的特色；能說出一首站內詩怎樣幫助安靜祈禱；知道傳統不分高下。"),
               ("這科不做什麼", "不評各傳統的優劣；不教靈修技巧（見 C04.1）；不替教會決定用哪種傳統。")],
        who=[("小白", "先讀開場詩的第一行，想想這句祈禱可以怎樣重複地唱。"),
             ("教者", "用 4.1 的兩首詩，讓學員靜靜聽或唱一遍，再分享感受。"),
             ("學者", "想核對，請看第 5 段與英維基各條目。")],
        f2=(("靜", "靜下來"), ("唱", "唱一句"), ("想", "想一想"), ("禱", "禱告")),
        warn="傳統沒有高下；本頁只列維基的基本說明。靈修的做法請以牧者與教會的指導為準。",
        t32="屬靈傳統五件事", r32intro="下表取自英維基；<b>只取最基本的事實</b>，不是完整的靈修史。",
        tree=[("傳統", ["素歌", "泰澤", "當代敬拜"]), ("特色", ["安靜", "簡單"]), ("經文", ["詩 46:10", "弗 5:19"])],
        r31=[
            ["屬靈<div class=\"en-s\">Spirituality</div>", "維基：早期基督教用此詞指向聖靈而活的生命；意思隨時代擴大", "弗 5:19", "—", evc(1, [L_SPIR, B_EPH5])],
            ["素歌<div class=\"en-s\">Gregorian chant</div>", "西方素歌的主要傳統；單聲部、無伴奏、拉丁文為主", "—", "—", evc(1, [L_GREG])],
            ["泰澤<div class=\"en-s\">Taizé</div>", "1940 年由 Roger Schütz 創立的跨宗派團體；以簡單沉思的詩歌支持祈禱與靜默", "詩 46:10", "求祢俯聽我", evc(1, [L_TAIZE, B_PS46])],
            ["當代敬拜<div class=\"en-s\">Contemporary worship</div>", "維基：近 60 年發展，風格近流行音樂，多由敬拜樂隊帶領", "—", "—", evc(1, [L_CWM])],
            ["安靜<div class=\"en-s\">Stillness</div>", "詩 46:10 的「休息，要知道我是神」與簡短的祈禱歌，連在一起是詮釋", "詩 46:10", "求祢俯聽我", evc(2, [B_PS46, L_TAIZE], "詮釋")],
        ],
        r32=[
            ["屬靈", "維基：早期基督教指向聖靈而活的生命；中世紀後期擴大到精神層面；現代用法更廣", "弗 5:19", "—", evc(1, [L_SPIR, B_EPH5], "可核對")],
            ["素歌", "維基：西方素歌的核心傳統；單聲部、無伴奏的聖歌；約 9、10 世紀成形", "—", "—", evc(1, [L_GREG], "可核對")],
            ["素歌的用處", "維基：是羅馬禮的音樂，用於彌撒與修道院的日課", "—", "—", evc(1, [L_GREG], "可核對")],
            ["泰澤", "維基：1940 年由 Roger Schütz 創立；每年吸引逾十萬青年；核心是簡單沉思的詩歌", "詩 46:10", "求祢俯聽我", evc(1, [L_TAIZE, B_PS46], "可核對")],
            ["當代敬拜音樂", "維基：近 60 年發展；風格近流行音樂；1950 年代初泰澤團體用現代旋律的敬拜歌吸引青年", "—", "—", evc(1, [L_CWM], "可核對")],
        ],
        bound_h="不作裁決：", bound_t="各傳統對音樂、安靜與敬拜形式有不同主張；本頁不評各傳統的優劣，也不替任何教會定論。",
        cards=[
            dict(zh="求祢俯聽我", en="O Lord, Hear My Prayer", id="hymn_most_0093", rows=[
                ("題目", "O Lord, Hear My Prayer（本站詩庫）"),
                ("曲", "HEAR MY PRAYER；本站詩庫標為泰澤（TAIZE）"),
                ("泰澤的特色", "維基：簡單、沉思的詩歌，支持祈禱與靜默"),
                ("狀態", "這首詩本身暫無可核對的專條")],
                ver=vf("泰澤團體") + "：見 " + L_TAIZE + "；<span class=\"ev l3\">待查證</span> 這首詩的寫作與作者。",
                note="本站詩庫標為泰澤，是本站的資料；詩的作者與寫作暫未核實，也不採用未經核實的說法。"),
            dict(zh="慕主歌", en="Jesus, the Very Thought of Thee", id="hymn_most_0171", rows=[
                ("題目", "Jesus, the very thought of Thee（本站詩庫）"),
                ("作者", "St. Bernard of Clairvaux（本站詩庫標記）"),
                ("曲", "ST. AGNES（本站詩庫）"),
                ("狀態", "這首詩暫無可核對的專條")],
                ver=vf("詩的背景") + "：<span class=\"ev l3\">待查證</span>",
                note="本站只列詩庫資料；詩的作者歸屬與寫作背景暫未核實，亦不採用未經核實的說法。"),
        ],
        t41="站內兩首：幫助安靜與親近的詩",
        r41=[["求祢俯聽我（0093）", "簡短的祈禱詩，標為泰澤；可重複地唱", "維基：泰澤的特色；詩本身待查", evc(3, [L_TAIZE], "待查證")],
             ["慕主歌（0171）", "標題表達對耶穌的思慕；詩本身待查", "詩庫資料；背景待查", evc(3, [], "待查證")]],
        obs=[("傳統帶來不同的聲音。", "維基說素歌是單聲部無伴奏，當代敬拜近流行音樂；兩者差別很大。", "l1"),
             ("簡單也可以深。", "維基說泰澤的詩歌簡單、沉思，卻支持祈禱與靜默。", "l1"),
             ("詩幫助人靜下來。", "把兩首詩連到詩 46:10 的安靜，是教學上的連結，不是維基的記載。", "l2")],
        l1="Spirituality、Gregorian chant、Taizé Community、Contemporary worship music（英維基）；詩 46:10、弗 5:19（和合本）。",
        l2="「詩幫助人靜下來」等教學說明；詩與屬靈傳統的對應。",
        l3="兩首詩的作者與寫作背景；各教會傳統的實況；影片；教學的課時安排。",
        internal=[("C04-1-hymn-based-devotion.html", "C04.1 詩歌靈修法（站內）"), ("C02-8-prayer.html", "C02.8 禱告（站內）"),
                  ("D01-8-hymns-prayer.html", "D01.8 詩歌與禱告（站內）"), ("../prisms/prism_02_theology.html", "十五看法 · 02 神學（站內）"),
                  ("../prisms/prism_08_liturgy.html", "十五看法 · 08 禮儀（站內）"), ("../yt_library.html", "聖詩影音庫（站內）")],
        wiki=[("Spirituality", "Spirituality"), ("Gregorian chant", "Gregorian_chant"), ("Taizé Community", "Taizé_Community"),
              ("Contemporary worship music", "Praise_and_worship_music")],
        card_name="屬靈傳統檢視卡（可列印）",
        terms=["屬靈 · Spirituality", "素歌 · Plainchant", "泰澤 · Taizé", "當代敬拜 · Contemporary worship", "靜默 · Silence", "沉思 · Meditation",
               "祈禱 · Prayer", "修道 · Monastic", "傳統 · Tradition", "靈修 · Devotion"],
        bounds=["尚未有已核實的影片；請自行搜尋判斷。",
                "各傳統的優劣與靈修做法，本站不作裁決，也不給靈修指導。",
                '<span class="pending">待核</span> 兩首詩的作者與寫作背景。'],
        f6=(("靜", "練習 A：靜一靜"), ("玩", "配對小遊戲"), ("說", "練習 B：討論"), ("備", "練習 C：備課")),
        ex=(("① 練習 A：靜一靜 · 5 分鐘 · 個人", "讀詩 46:10 一遍，靜默一分鐘，再輕輕唱〈求祢俯聽我〉的首句幾次，寫下一句感受。", "我的感受……"),
            ("② 配對小遊戲：這句話說的是什麼？", "答案取自 3.2 與維基 Taizé Community、Gregorian chant（第一層「可核對」）。"),
            ("③ 練習 B：小組討論 · 10 分鐘 · 小組", "我們教會的傳統，與素歌、泰澤、當代敬拜有什麼相同或不同？（討論，沒有標準答案）", "我們的討論記錄……"),
            ("④ 練習 C：備課 · 20 分鐘 · 教者", "設計一個 15 分鐘活動：用詩 46:10 與〈求祢俯聽我〉，帶學員體驗「重複的祈禱歌」。結尾說明：各傳統沒有高下，本站不給靈修指導。"),
            '<a href="C04-1-hymn-based-devotion.html">打開 C04.1 詩歌靈修法 →</a>',
            [("C04-3-theology-of-hymnody.html", "同區 · 下一科", "C04.3 聖詩神學總論", "詩歌的神學"),
             ("C04-1-hymn-based-devotion.html", "同區 · 前科", "C04.1 詩歌靈修法", "用詩歌靈修"),
             ("C02-8-prayer.html", "同門 · 延伸", "C02.8 禱告", "禱告的神學")]),
        qa=[("泰澤團體是哪一年創立的？", "1940 年。"), ("素歌的特色之一是什麼？", "單聲部、無伴奏。"),
            ("維基說泰澤的詩歌有什麼特色？", "簡單、沉思。"), ("當代敬拜音樂的風格近什麼音樂？", "流行音樂。")],
        pairs=[("泰澤團體創立的年份", "1940"), ("素歌的聲部", "單聲部"), ("泰澤詩歌的特色", "簡單沉思"),
               ("當代敬拜音樂的風格近", "流行音樂"), ("詩 46:10 說要知道我是", "神")],
    )
    return mk(S)
