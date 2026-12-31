# -*- coding: utf-8 -*-
from pagekit import *
from mini import mk

FILE = "D03-6-indigenous-hymnody-translation.html"

L_INCULT = W("英維基 Inculturation", "Inculturation")
L_CONTEXT = W("英維基 Contextual theology", "Contextual_theology")
L_LIB = W("英維基 Liberation theology", "Liberation_theology")
L_LIB = W("英維基 Liberation theology", "Liberation_theology")
L_CROWTHER = W("英維基 Samuel Ajayi Crowther", "Samuel_Ajayi_Crowther")
B_PS96 = bib("詩 96:3", "Psalm 96:3")


def build():
    S = dict(
        code="D03.6", door="WORSHIP", zh="本土詩歌與翻譯", en="Indigenous Hymnody & Translation", type="WORSHIP 教會禮儀型", typezh="教會禮儀型",
        lens="看法 10 宣教 · 11 翻譯", route="站內路線：福音與宣教（待編號）",
        lead="福音要用各地人聽得懂的話與歌傳開。這一科只講五樣：本色化、處境神學、翻譯、保羅在雅典、在萬民中述說；再用站內兩首詩，看看一首詩怎樣走進另一個文化。",
        hook="本站詩庫收了一首題為「耶穌，耶穌，用疼充滿阮」的詩；詩庫記錄它的英文原題是 Jesu, Jesu, Fill Us with Your Love，作者 Tom Colvin。",
        w1=("Jesu, Jesu, Fill Us with Your Love", "站內詩頁題為「耶穌，耶穌，用疼充滿阮」（本站詩庫，曲 CHEREPONI）。此詩可能仍有版權，本頁只列題名，不引歌詞。"),
        yt="Jesu+Jesu+Fill+Us+With+Your+Love+Colvin", ytname="Jesu, Jesu, Fill Us with Your Love",
        w3=("在列邦中述說他的榮耀！在萬民中述說他的奇事！", "詩 96:3", B_PS96),
        w4=("In Christianity, inculturation is the adaptation of Christian teachings and practices to cultures.",
            "在基督教裡，本色化是讓基督教的教導與實踐適應各文化。", L_INCULT), w4name="本色化",
        nb=[("B03.1 聖詩翻譯", "翻譯的方法", "B03-1-hymn-translation.html"), ("B03.2 本色化", "本色化的原則", "B03-2-indigenization.html"),
            ("A06.2 民族音樂", "文化裡的音樂", "A06-2-ethnomusicology.html"), ("D03.5 跨文化宣教", "跨文化的歌", "D03-5-cross-cultural-mission.html"),
            ("E02.1 華人教會與華人詩歌", "華人的歌", "E02-1-chinese-church-chinese-hymnody.html"), ("E02.3 非洲教會", "非洲的歌", "E02-3-african-churches.html")],
        center="你在這裡 · 走進另一個文化", caption="本土詩歌與翻譯在崇拜門的福音區：旁邊是聖詩翻譯、本色化、民族音樂，也連到跨文化宣教、華人教會與非洲教會。方塊都可以點。",
        intro=("<p><strong>本土詩歌與翻譯（Indigenous Hymnody &amp; Translation）</strong>這一科問的是：一首詩怎樣在另一個文化裡扎根？維基說，本色化是讓基督教的教導與實踐適應各文化；"
               "詩 96:3 說：「在列邦中述說他的榮耀」。本科只取五樣：<b>本色化、處境神學、翻譯、保羅在雅典、在萬民中述說</b>。聖詩翻譯見 B03.1，華人詩歌見 E02.1。</p>"),
        three=[("為什麼要學", "福音要在各地生根，歌是最先進入人心的方式之一；知道本色化與翻譯的原則，才懂得尊重原作，也尊重當地的人。"),
               ("學完你能做什麼", "能說出本色化的意思；能說出處境神學是什麼；能說出 Crowther 為什麼重要；能說出翻譯與本色化的分別。"),
               ("這科不做什麼", "不替任何宗派定本色化的界線；不教翻譯的技術（見 B03.1）；不評論任何本土詩歌的好壞。")],
        who=[("小白", "先看開場詩的題目，想一想：它是用哪個地方的話在唱？"),
             ("教者", "用 4.1 的兩首詩，讓學員說說「這首詩為什麼走進我們這裡」。"),
             ("學者", "想核對，請看第 5 段與英維基各條目。")],
        f2=(("聽", "聽當地的歌"), ("譯", "翻成當地的話"), ("唱", "用當地的調"), ("守", "守住信仰")),
        warn="本色化與傳統的界線，各教會與各宗派看法不同；本頁只列維基的基本事實，不替任何宗派定論，也不評論任何本土詩歌。",
        t32="本土詩歌五件事", r32intro="下表取自英維基；<b>只取最基本的事實</b>，不是本色化手冊。",
        tree=[("文化", ["本色化", "處境神學"]), ("語言", ["翻譯", "當地的話"]), ("詩例", ["各地的歌", "萬方團契"])],
        r31=[
            ["本色化<div class=\"en-s\">Inculturation</div>", "維基：基督教的教導與實踐適應各文化；天主教與東正教常用這詞，新教多用「處境神學」", "詩 96:3", "耶穌，耶穌，用疼充滿阮", evc(1, [L_INCULT, B_PS96])],
            ["處境神學<div class=\"en-s\">Contextual theology</div>", "維基：回應特定處境的神學；這詞由 Shoki Coe 在宣教學中使用", "—", "—", evc(1, [L_CONTEXT])],
            ["翻譯<div class=\"en-s\">Translation</div>", "維基：Crowther 把英國聖公會的《公禱書》翻成約魯巴語，並編寫約魯巴語語法", "—", "—", evc(1, [L_CROWTHER])],
            ["保羅在雅典", "維基：保羅在雅典亞略巴古的講話，可視為最早的本色化嘗試之一（徒 17）", "—", "—", evc(1, [L_INCULT])],
            ["在萬民中述說", "詩 96:3 說在列邦述說他的榮耀；連到用各族語言唱詩，是詮釋", "詩 96:3", "耶穌，耶穌，用疼充滿阮", evc(2, [B_PS96], "詮釋")],
        ],
        r32=[
            ["Crowther 是誰", "維基：約魯巴語言學家與牧師，西非第一位非洲裔聖公會主教", "—", "—", evc(1, [L_CROWTHER], "可核對")],
            ["處境神學的例子", "維基：拉丁美洲解放神學、民眾神學、非洲神學都是處境神學的例子", "—", "—", evc(1, [L_CONTEXT, L_LIB], "可核對")],
            ["Shoki Coe 與台灣", "維基：Coe 認為只談三自公式不足以回應他家鄉台灣的社會政治處境", "—", "—", evc(1, [L_CONTEXT], "可核對")],
            ["耶路撒冷會議", "維基：約公元 50 年的教會會議，確認外邦人不必先成為猶太人，就可接納為基督徒", "—", "—", evc(1, [L_INCULT], "可核對")],
            ["「本色化」與「處境神學」", "維基：兩詞常因宗派而不同：天主教、東正教用前者，新教多用後者", "—", "—", evc(1, [L_INCULT], "可核對")],
        ],
        bound_h="不作裁決：", bound_t="一首詩本色化到什麼程度才合適，各教會與各宗派看法不同；本頁只列維基的基本事實，不替任何宗派定論，也不評論任何本土詩歌的好壞。",
        cards=[
            dict(zh="耶穌，耶穌，用疼充滿阮", en="Jesu, Jesu, Fill Us with Your Love", id="hymn_most_0069", rows=[
                ("題目", "Jesu, Jesu, Fill Us with Your Love（本站詩庫題為「耶穌，耶穌，用疼充滿阮」）"),
                ("詞", "Tom Colvin（本站詩庫）"),
                ("曲", "CHEREPONI（本站詩庫）"),
                ("狀態", "本頁未取得可核對的專條")],
                ver=vf("詩庫資料") + "：<span class=\"ev l3\">待查證</span> 詩的來源地與寫作背景。",
                note="本站只列詩庫資料；詩的來源、版權與本土化過程暫未核實，也不採用未經核實的說法。"),
            dict(zh="萬方團契", en="In Christ There Is No East or West", id="hymn_most_0066", rows=[
                ("題目", "In Christ There Is No East or West（本站詩庫題中文「萬方團契」）"),
                ("詞", "John Oxenham（本站詩庫）"),
                ("曲", "MCKEE（本站詩庫）"),
                ("狀態", "本頁未取得可核對的專條")],
                ver=vf("詩庫資料") + "：<span class=\"ev l3\">待查證</span> 詩的寫作背景。",
                note="本站只列詩庫資料；詩的寫作背景暫未核實，也不採用未經核實的說法。"),
        ],
        t41="站內兩首：走進另一個文化的詩",
        r41=[["耶穌，耶穌，用疼充滿阮（0069）", "標題用在地語言；詩的來源與背景待查", "詩庫資料；背景待查", evc(3, [], "待查證")],
             ["萬方團契（0066）", "標題談萬方一家；詩的背景待查", "詩庫資料；背景待查", evc(3, [], "待查證")]],
        obs=[("福音從一個文化進入另一個文化。", "維基說，本色化是讓基督教的教導與實踐適應各文化；早在使徒時代就已開始。", "l1"),
             ("翻譯是本色化的第一步。", "維基說，Crowther 把《公禱書》譯成約魯巴語。", "l1"),
             ("各族都用自己的話唱。", "把詩 96:3 連到各族語言的詩歌，是教學上的詮釋，不是維基的記載。", "l2")],
        l1="Inculturation、Contextual theology、Samuel Ajayi Crowther（英維基）；詩 96:3（和合本）。",
        l2="「各族都用自己的話唱」等教學說明；詩與本色化的對應。",
        l3="兩首詩的來源與版權；華人本土詩歌的具體個案；影片；教學的課時安排。",
        internal=[("B03-1-hymn-translation.html", "B03.1 聖詩翻譯（站內）"), ("B03-2-indigenization.html", "B03.2 本色化（站內）"),
                  ("E02-1-chinese-church-chinese-hymnody.html", "E02.1 華人教會與華人詩歌（站內）"), ("../prisms/prism_10_mission.html", "十五看法 · 10 宣教（站內）"),
                  ("../prisms/prism_11_translation.html", "十五看法 · 11 翻譯（站內）"), ("../yt_library.html", "聖詩影音庫（站內）")],
        wiki=[("Inculturation", "Inculturation"), ("Contextual theology", "Contextual_theology"), ("Samuel Ajayi Crowther", "Samuel_Ajayi_Crowther"), ("Bible translations", "Bible_translations"), ("Translation", "Translation")],
        card_name="本土詩歌檢視卡（可列印）",
        terms=["本色化 · Inculturation", "處境神學 · Contextual theology", "翻譯 · Translation", "本土詩歌 · Indigenous hymnody", "文化 · Culture", "語言 · Language",
               "宣教 · Mission", "原作 · Original", "當地 · Local", "傳承 · Tradition"],
        bounds=["尚未有已核實的影片；請自行搜尋判斷。",
                "本色化的界線，本站不作裁決。",
                '<span class="pending">待核</span> 兩首詩的來源與版權。'],
        f6=(("聽", "練習 A：看題目"), ("玩", "配對小遊戲"), ("說", "練習 B：討論"), ("備", "練習 C：備課")),
        ex=(("① 練習 A：看題目 · 5 分鐘 · 個人", "看〈耶穌，耶穌，用疼充滿阮〉的題目，想一想：這是用哪種語言寫的？你會怎樣用自己的話唱這首詩？", "我的一句話……"),
            ("② 配對小遊戲：這句話說的是什麼？", "答案取自 3.2 與維基 Inculturation、Contextual theology、Crowther（第一層「可核對」）。"),
            ("③ 練習 B：小組討論 · 10 分鐘 · 小組", "一首外來的詩，怎樣才能既保存原意，又讓當地人覺得是自己的歌？（討論，沒有標準答案）", "我們的討論記錄……"),
            ("④ 練習 C：備課 · 20 分鐘 · 教者", "設計一個 15 分鐘活動：用〈萬方團契〉與〈耶穌，耶穌，用疼充滿阮〉，帶學員討論「一首詩怎樣走進另一個文化」。結尾說明：本色化的界線，各教會不同。"),
            '<a href="B03-1-hymn-translation.html">打開 B03.1 聖詩翻譯 →</a>',
            [("B03-1-hymn-translation.html", "同區 · 延伸", "B03.1 聖詩翻譯", "翻譯的方法"),
             ("B03-2-indigenization.html", "同區 · 基礎", "B03.2 本色化", "本色化的原則"),
             ("E02-1-chinese-church-chinese-hymnody.html", "延伸", "E02.1 華人教會與華人詩歌", "華人的歌")]),
        qa=[("本色化是什麼？", "讓基督教的教導與實踐適應各文化。"), ("新教常用哪個詞代替「本色化」？", "處境神學。"),
            ("Crowther 把什麼翻成約魯巴語？", "英國聖公會的《公禱書》。"), ("誰在宣教學中使用「處境神學」一詞？", "Shoki Coe。")],
        pairs=[("讓基督教適應各文化", "本色化"), ("回應特定處境的神學", "處境神學"), ("西非第一位非洲裔聖公會主教", "Crowther"),
               ("把公禱書翻成約魯巴語", "翻譯"), ("約公元 50 年確認外邦人可接納", "耶路撒冷會議")],
    )
    return mk(S)
