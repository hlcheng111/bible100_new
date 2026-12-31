# -*- coding: utf-8 -*-
from pagekit import *
from mini import mk

FILE = "E02-4-latin-american-churches.html"

L_LATAM = W("英維基 Religion in Latin America", "Christianity_in_Latin_America")
L_LIB = W("英維基 Liberation theology", "Liberation_theology")
L_CTX = W("英維基 Contextual theology", "Contextual_theology")
L_INC = W("英維基 Inculturation", "Inculturation")
L_KAAN = W("英維基 Fred Kaan", "Fred_Kaan")
B_LK152 = bib("路 1:52-53", "Luke 1:52-53")


def build():
    S = dict(
        code="E02.4", door="LIFE", zh="拉丁美洲教會", en="Latin American Churches", type="LIFE 歷史文化型", typezh="歷史文化型",
        lens="看法 02 神學 · 10 宣教", route="站內路線：各地教會（待編號）",
        lead="拉丁美洲的教會有天主教的長歷史，也有新教與靈恩派的增長。這一科只講五樣：基督教的分布、解放神學、處境神學、本色化、站內兩首詩；也如實說明站內詩庫還沒有已核實的拉丁美洲來源詩。",
        hook="我們唱「求主醫治萬族」的時候，維基說，作者 Kaan 曾訪問過八十三個國家的信仰群體。",
        w1=("For the healing of the nations", "站內詩頁題為「求主醫治萬族」，曲 ST. THOMAS（本站詩庫）。只引首句，不引全文。"),
        yt="Latin+American+church+hymn+worship", ytname="拉丁美洲教會的敬拜",
        w3=("他叫有權柄的失位，叫卑賤的升高；叫飢餓的得飽美食，叫富足的空手回去。", "路 1:52-53", B_LK152),
        w4=("Liberation theology is a Christian theological approach emphasizing the liberation of the oppressed.",
            "解放神學是強調被壓迫者得釋放的基督教神學進路。", L_LIB), w4name="解放神學",
        nb=[("E02.1 華人教會與華人詩歌", "華人的歌", "E02-1-chinese-church-chinese-hymnody.html"), ("E02.2 亞洲教會", "亞洲的歌", "E02-2-asian-churches.html"),
            ("E02.3 非洲教會", "非洲的歌", "E02-3-african-churches.html"), ("E02.5 歐美傳統", "歐美的歌", "E02-5-european-american-traditions.html"),
            ("B03.2 本色化", "文字的本色化", "B03-2-indigenization.html"), ("D03.6 本土詩歌與翻譯", "本色化", "D03-6-indigenous-hymnody-translation.html")],
        center="你在這裡 · 拉美的歌", caption="拉丁美洲教會在人生門的各地教會區：旁邊是華人、亞洲、非洲教會與歐美傳統，也連到本色化與本土詩歌。方塊都可以點。",
        intro=("<p><strong>拉丁美洲教會（Latin American Churches）</strong>這一科問的是：拉丁美洲的教會有怎樣的面貌，又怎樣在自己的處境裡讀聖經、唱詩？"
               "路 1:52-53 說：「他叫有權柄的失位，叫卑賤的升高」。本科只取五樣：<b>基督教的分布、解放神學、處境神學、本色化、站內兩首詩</b>。"
               "解放神學有爭議，本頁只說維基記載的事實，不作裁決。</p>"),
        three=[("為什麼要學", "拉丁美洲是世界第二大基督教人口所在地（維基引 2014 年 Pew 調查）；知道它的面貌與關切，才不會只用一種眼光看世界教會。"),
               ("學完你能做什麼", "能說出拉丁美洲基督教的大致分布；能說出解放神學起於哪裡、何時；能說出處境神學與本色化的差別；能指出站內詩庫的缺口。"),
               ("這科不做什麼", "不替解放神學作神學裁決；不評論任何國家或教派；不用幾個詞概括整個拉丁美洲。")],
        who=[("小白", "先讀一遍路 1:52-53，說說這段話與哪些處境有關。"),
             ("教者", "用 4.1 的兩首詩，讓學員說說「這首詩適合在哪種處境裡唱」。"),
             ("學者", "想核對，請看第 5 段與英維基各條目。")],
        f2=(("看", "看分布"), ("問", "問處境"), ("辨", "辨本色化"), ("敬", "敬重不同")),
        warn="解放神學在教會內外都有爭議；本頁只引維基的基本事實，不作神學裁決，也不替任何一方定論。拉丁美洲有許多國家與教派，本頁不以幾個詞概括。",
        t32="拉美教會五件事", r32intro="下表取自英維基；<b>只取最基本的事實</b>，不是拉丁美洲教會史。",
        tree=[("面貌", ["分布", "增長"]), ("神學", ["解放", "處境"]), ("詩例", ["求主醫治", "站內缺口"])],
        r31=[
            ["基督教的分布<div class=\"en-s\">Christianity in Latin America</div>", "維基：多數拉美人是基督徒，以天主教為主；新教在增加，靈恩派增長特別大", "路 1:52-53", "—", evc(1, [L_LATAM, B_LK152])],
            ["解放神學<div class=\"en-s\">Liberation theology</div>", "維基：這個詞起於 1960 年代的拉丁美洲天主教神學家，強調被壓迫者得釋放", "—", "—", evc(1, [L_LIB])],
            ["處境神學<div class=\"en-s\">Contextual theology</div>", "維基：回應特定處境的神學；拉丁美洲解放神學是其中一例", "—", "—", evc(1, [L_CTX])],
            ["本色化<div class=\"en-s\">Inculturation</div>", "維基有專條；處境神學與本色化的差別，維基引 Bevans 的說法", "—", "—", evc(1, [L_INC, L_CTX])],
            ["把路加福音的話連到各處境", "路 1:52-53 提到失位、升高、飢餓得飽；連到各地人的處境，是教學上的詮釋", "路 1:52-53", "—", evc(2, [B_LK152], "詮釋")],
        ],
        r32=[
            ["天主教為主", "維基：拉美基督徒（約 90%）多為天主教徒", "—", "—", evc(1, [L_LATAM], "可核對")],
            ["新教與靈恩派", "維基：新教在巴西、洪都拉斯、瓜地馬拉等地增加；靈恩派增長很大", "—", "—", evc(1, [L_LATAM], "可核對")],
            ["世界第二大基督教人口", "維基引 2014 年 Pew 調查：拉丁美洲與加勒比海的基督徒人口，居世界第二", "—", "—", evc(1, [L_LATAM], "可核對")],
            ["解放神學的人物", "維基：Gutiérrez、Boff、Segundo、Sobrino 等推廣「優先關懷窮人」一詞", "—", "—", evc(1, [L_LIB], "可核對")],
            ["新教的聲音", "維基：新教也有解放神學的倡導者，如 Alves、Míguez Bonino、Padilla", "—", "—", evc(1, [L_LIB], "可核對")],
        ],
        bound_h="不作裁決：", bound_t="解放神學的神學取向與政治含義有爭議；本頁只引維基的事實。站內詩庫目前沒有一首已核實的拉丁美洲來源詩，本頁如實列出，不借用未核實的說法。",
        cards=[
            dict(zh="求主醫治萬族", en="For the Healing of the Nations", id="hymn_most_0068", rows=[
                ("題目", "For the Healing of the Nations（本站詩庫）"),
                ("詞", "Fred Kaan（本站詩庫）"),
                ("曲", "ST. THOMAS（本站詩庫）"),
                ("作者背景", "維基：荷蘭裔牧師，曾任公理會世界宣教協會主席，自稱訪問過 83 國的信仰群體")],
                ver=vf("作者背景") + "：見 " + L_KAAN + "。",
                note="這首詩不是拉丁美洲人所作；它放在這裡，只是說明「為萬族祈求」的詩，可以進到各地不同處境。"),
            dict(zh="恩惠主宰", en="God of Grace and God of Glory", id="hymn_most_0142", rows=[
                ("題目", "God of Grace and God of Glory（本站詩庫）"),
                ("詞", "Harry Emerson Fosdick（本站詩庫）"),
                ("曲", "CWM RHONDDA（本站詩庫）"),
                ("狀態", "本頁未取得可核對的專條")],
                ver=vf("詩庫資料") + "：<span class=\"ev l3\">待查證</span> 詩的背景與在拉美教會的使用。",
                note="本站只列詩庫資料；詩的背景暫未核實，不採用未經核實的說法。"),
        ],
        t41="站內兩首：詩庫與拉丁美洲的關係",
        r41=[["求主醫治萬族（0068）", "作者訪問過許多國家；不是拉美教會自己的歌", "維基：Kaan 條目", evc(1, [L_KAAN])],
             ["恩惠主宰（0142）", "詩庫資料；背景與在拉美的使用待查", "詩庫資料；背景待查", evc(3, [], "待查證")]],
        obs=[("拉丁美洲基督徒很多。", "維基說，約九成拉美人是基督徒，居世界第二，以天主教為主。", "l1"),
             ("解放神學起於拉美。", "維基說，這個詞起於 1960 年代的拉丁美洲天主教神學家。", "l1"),
             ("路 1:52-53 與各處境的連結。", "把這段話連到各地人的處境，是教學上的詮釋，不是維基的記載。", "l2")],
        l1="Religion in Latin America、Liberation theology、Contextual theology、Inculturation、Fred Kaan（英維基）；路 1:52-53（和合本）。",
        l2="「路加福音這段話連到各處境」等教學說明；詩與各處境的對應。",
        l3="詩庫中與拉丁美洲有關的詩；詩 0142 的背景；各國教會的實際音樂；影片；教學的課時安排。",
        internal=[("E02-3-african-churches.html", "E02.3 非洲教會（站內）"), ("E02-5-european-american-traditions.html", "E02.5 歐美傳統（站內）"),
                  ("D03-6-indigenous-hymnody-translation.html", "D03.6 本土詩歌與翻譯（站內）"), ("../prisms/prism_02_theology.html", "十五看法 · 02 神學（站內）"),
                  ("../prisms/prism_10_mission.html", "十五看法 · 10 宣教（站內）"), ("../yt_library.html", "聖詩影音庫（站內）")],
        wiki=[("Religion in Latin America", "Christianity_in_Latin_America"), ("Liberation theology", "Liberation_theology"), ("Contextual theology", "Contextual_theology"),
              ("Inculturation", "Inculturation"), ("Fred Kaan", "Fred_Kaan")],
        card_name="拉美教會檢視卡（可列印）",
        terms=["拉丁美洲教會 · Latin American churches", "解放神學 · Liberation theology", "處境神學 · Contextual theology", "本色化 · Inculturation", "優先關懷窮人 · Option for the poor",
               "靈恩派 · Pentecostalism", "天主教 · Catholicism", "新教 · Protestantism", "處境 · Context", "宣教 · Mission"],
        bounds=["尚未有已核實的影片；請自行搜尋判斷。",
                "解放神學有爭議，本頁不作神學裁決。",
                '<span class="pending">待核</span> 詩庫中與拉丁美洲有關的詩。'],
        f6=(("讀", "練習 A：讀經"), ("玩", "配對小遊戲"), ("說", "練習 B：討論"), ("備", "練習 C：備課")),
        ex=(("① 練習 A：讀經 · 5 分鐘 · 個人", "讀路 1:52-53，寫下一個你想到的處境，與一個你想問的問題。", "我的一句話……"),
            ("② 配對小遊戲：這句話說的是什麼？", "答案取自 3.2 與維基 Religion in Latin America、Liberation theology（第一層「可核對」）。"),
            ("③ 練習 B：小組討論 · 10 分鐘 · 小組", "我們的詩庫該怎樣補上拉丁美洲教會自己的歌？（討論，沒有標準答案）", "我們的討論記錄……"),
            ("④ 練習 C：備課 · 20 分鐘 · 教者", "設計一個 15 分鐘活動：用〈求主醫治萬族〉與路 1:52-53，帶學員說說「這首詩適合在哪種處境裡唱」。結尾說明：解放神學有爭議，本課不作裁決。"),
            '<a href="D03-6-indigenous-hymnody-translation.html">打開 D03.6 本土詩歌與翻譯 →</a>',
            [("E02-5-european-american-traditions.html", "同區 · 下一科", "E02.5 歐美傳統", "歐美的歌"),
             ("E02-3-african-churches.html", "同區 · 前科", "E02.3 非洲教會", "非洲的歌"),
             ("D03-6-indigenous-hymnody-translation.html", "延伸", "D03.6 本土詩歌與翻譯", "本色化")]),
        qa=[("解放神學起於哪裡、何時？", "1960 年代的拉丁美洲天主教神學家。"), ("拉美基督徒大多屬哪一派？", "天主教。"),
            ("處境神學是什麼？", "回應特定處境的神學。"), ("本頁對解放神學作裁決嗎？", "不作。")],
        pairs=[("1960 年代拉美天主教神學家", "解放神學"), ("回應特定處境的神學", "處境神學"), ("拉美基督徒多屬", "天主教"),
               ("新教增長特別大的一派", "靈恩派"), ("荷蘭裔、作求主醫治萬族的牧師", "Fred Kaan")],
    )
    return mk(S)
