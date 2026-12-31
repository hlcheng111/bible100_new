# -*- coding: utf-8 -*-
from pagekit import *
from mini import mk

FILE = "A06-2-ethnomusicology.html"

L_ETHNO = W("英維基 Ethnomusicology", "Ethnomusicology")
L_PENTA = W("英維基 Pentatonic scale", "Pentatonic_scale")
L_LOMAX = W("英維基 Alan Lomax", "Alan_Lomax")
L_SPIR = W("英維基 Spirituals", "Spiritual_(music)")
L_WERE = W("英維基 Were You There", "Were_You_There")
L_WWL = W("英維基 What Wondrous Love Is This", "What_Wondrous_Love_Is_This")
B_REV7 = bib("啟 7:9-10", "Revelation 7:9-10")


def build():
    S = dict(
        code="A06.2", door="MUSIC", zh="民族音樂", en="Ethnomusicology", type="MUSIC 音樂技術型", typezh="音樂技術型",
        lens="看法 04 音樂 · 07 歷史", route="站內路線：音樂技術（待編號）",
        lead="民族音樂學是在文化裡看音樂。這一科只講五樣：民族音樂學、田野調查、五聲音階、黑人靈歌、各國各族的歌；再用站內兩首詩，看看一首詩的音樂背景。",
        hook="我們唱「主捨命十架時，你在那裡」的時候，維基說這是一首黑人靈歌，1899 年首次印出，但在那之前已有文字描述。",
        w1=("Were you there when they crucified my Lord", "站內詩頁題為「主捨命十架時 你在那裡」（本站詩庫，屬靈歌）。只引首句，不引全文。"),
        yt="Were+You+There+spiritual+Paul+Robeson", ytname="Were You There",
        w3=("此後，我觀看，見有許多的人，沒有人能數過來，是從各國、各族、各民、各方來的，站在寶座和羔羊面前，身穿白衣，手拿棕樹枝，大聲喊著說：願救恩歸與坐在寶座上我們的神，也歸與羔羊！", "啟 7:9-10", B_REV7),
        w4=("Ethnomusicology is the multidisciplinary study of music in its cultural context.",
            "民族音樂學是在文化脈絡裡研究音樂的跨學科學問。", L_ETHNO), w4name="民族音樂學",
        nb=[("A06.1 聖詩風格", "風格的分類", "A06-1-hymn-styles.html"), ("A06.3 世界音樂", "各地的音樂", "A06-3-world-music.html"),
            ("D03.6 本土詩歌與翻譯", "本色化", "D03-6-indigenous-hymnody-translation.html"), ("E02.3 非洲教會", "非洲的歌", "E02-3-african-churches.html"),
            ("E02.4 拉丁美洲教會", "拉美的歌", "E02-4-latin-american-churches.html"), ("A01.4 音程", "五聲音階的基礎", "A01-4-intervals.html")],
        center="你在這裡 · 文化裡的音樂", caption="民族音樂在音樂門的風格區：旁邊是聖詩風格、世界音樂，也連到本土詩歌、非洲教會、拉丁美洲教會與音程。方塊都可以點。",
        intro=("<p><strong>民族音樂（Ethnomusicology）</strong>這一科問的是：一首詩的音樂，在它的文化裡是什麼？維基說，民族音樂學是在文化脈絡裡研究音樂的跨學科學問；"
               "啟 7:9-10 描寫從各國、各族、各民、各方來的人，一起向神呼喊。本科只取五樣：<b>民族音樂學、田野調查、五聲音階、黑人靈歌、各國各族的歌</b>。世界音樂見 A06.3，本土詩歌見 D03.6。</p>"),
        three=[("為什麼要學", "聖詩不只來自西方；知道音樂與文化的關係，才懂得尊重不同地方的敬拜歌。"),
               ("學完你能做什麼", "能說出民族音樂學是什麼；能說出田野調查是什麼；能說出五聲音階是什麼；能說出黑人靈歌的來歷。"),
               ("這科不做什麼", "不替任何一種音樂排高低；不教田野調查的方法；不評論各文化的敬拜音樂是否合適。")],
        who=[("小白", "先聽一遍開場的靈歌，說說你聽到了什麼感覺。"),
             ("教者", "用 4.1 的兩首詩，讓學員說說「一首詩的音樂，來自哪個文化」。"),
             ("學者", "想核對，請看第 5 段與英維基各條目。")],
        f2=(("聽", "聽不同的歌"), ("問", "問背景"), ("比", "比較文化"), ("敬", "敬重他人")),
        warn="音樂沒有「高等」與「低等」之分；本頁只列維基的基本事實，不評論任何文化的音樂。",
        t32="民族音樂五件事", r32intro="下表取自英維基；<b>只取最基本的事實</b>，不是民族音樂學教科書。",
        tree=[("研究", ["民族音樂學", "田野調查"]), ("音階", ["五聲音階", "各地應用"]), ("詩例", ["黑人靈歌", "白人靈歌"])],
        r31=[
            ["民族音樂學<div class=\"en-s\">Ethnomusicology</div>", "維基：在文化脈絡裡研究音樂的跨學科學問", "啟 7:9-10", "—", evc(1, [L_ETHNO, B_REV7])],
            ["田野調查<div class=\"en-s\">Fieldwork</div>", "維基：在創作音樂的人當中進行，也學習當地語言與文化；研究者可以成為參與觀察者", "—", "—", evc(1, [L_ETHNO])],
            ["五聲音階<div class=\"en-s\">Pentatonic scale</div>", "維基：每個八度有五個音的音階；許多古文明各自發展出來", "—", "—", evc(1, [L_PENTA])],
            ["黑人靈歌<div class=\"en-s\">Spirituals</div>", "維基：與非裔美國人相關的基督教音樂，結合非洲文化影響與被奴役的經驗", "—", "主捨命十架時 你在那裡", evc(1, [L_SPIR, L_WERE])],
            ["各國各族的歌", "啟 7:9-10 提到各國各族的人一起敬拜；連到各地的聖詩，是詮釋", "啟 7:9-10", "—", evc(2, [B_REV7], "詮釋")],
        ],
        r32=[
            ["民族音樂學的起源", "維基：由比較音樂學發展而來，最初關注非西方音樂，後來擴及所有的音樂", "—", "—", evc(1, [L_ETHNO], "可核對")],
            ["Alan Lomax", "維基：美國民族音樂學家，以民歌的田野錄音聞名；在國會圖書館美國民歌檔案擔任主任", "—", "—", evc(1, [L_LOMAX], "可核對")],
            ["五聲音階的類型", "維基：分為有半音的與沒有半音的兩類；與七聲音階（如大調）相對", "—", "—", evc(1, [L_PENTA], "可核對")],
            ["五聲音階的分布", "維基：蘇格蘭、中國、非洲、美洲原住民、印度、中南美洲、澳洲、芬蘭等地都有", "—", "—", evc(1, [L_PENTA], "可核對")],
            ["黑人靈歌的角色", "維基：靈歌常有聖經中拯救與解放的主題，也是社群團結與安慰的來源", "—", "—", evc(1, [L_SPIR], "可核對")],
        ],
        bound_h="界線：", bound_t="某一種文化的音樂能不能、該不該用在崇拜，各教會與各文化的看法不同；本頁只列維基的基本事實，不替任何教會定論，也不比較各文化音樂的高低。",
        cards=[
            dict(zh="主捨命十架時 你在那裡", en="Were You There", id="hymn_most_0176", rows=[
                ("題目", "Were You There (When They Crucified My Lord)（本站詩庫題中文「主捨命十架時 你在那裡」）"),
                ("類型", "非裔美國人的靈歌（維基）"),
                ("來歷", "維基：1899 年首次印於 Barton 的《Old Plantation Hymns》；很可能由十九世紀被奴役的非裔美國人所作"),
                ("狀態", "維基有專條，可核對")],
                ver=vf("來歷") + "：見 " + L_WERE + "。",
                note="維基說，1940 年這首歌被收進美國聖公會聖詩集，是第一首進入主要美國聖詩集的靈歌。"),
            dict(zh="奇妙大愛", en="What Wondrous Love Is This", id="hymn_most_0042", rows=[
                ("題目", "What Wondrous Love Is This（本站詩庫題中文「奇妙大愛」）"),
                ("類型", "美國南方的基督教民間聖詩（維基）；本站詩庫標為白人靈歌"),
                ("來歷", "維基：歌詞約 1811 年首次出版；曲調源自一首英國民謠"),
                ("狀態", "維基有專條，可核對")],
                ver=vf("來歷") + "：見 " + L_WWL + "。",
                note="維基說，歌詞首次印於 1811 年前後的營會歌本，當時正是第二次大覺醒運動期間；今日許多宗派的聖詩集都有收錄。"),
        ],
        t41="站內兩首：音樂背後的文化",
        r41=[["主捨命十架時 你在那裡（0176）", "非裔美國人的靈歌；1899 年首次印出", "維基：很可能由被奴役的非裔美國人所作", evc(1, [L_WERE, L_SPIR])],
             ["奇妙大愛（0042）", "美國南方的民間聖詩；歌詞約 1811 年出版；曲調源自英國民謠", "維基：第二次大覺醒期間的營會歌本", evc(1, [L_WWL])]],
        obs=[("音樂是在文化裡長出來的。", "維基說，民族音樂學是在文化脈絡裡研究音樂；兩首詩都有各自的歷史背景。", "l1"),
             ("不同的文化有不同的歌。", "維基說靈歌結合非洲文化影響與被奴役的經驗；White spiritual 則來自美國南方的營會。", "l1"),
             ("各國各族一起敬拜。", "把民族音樂連到啟 7:9-10 的各國各族，是教學上的詮釋，不是維基的記載。", "l2")],
        l1="Ethnomusicology、Pentatonic scale、Alan Lomax、Spirituals、Were You There、What Wondrous Love Is This（英維基）；啟 7:9-10（和合本）。",
        l2="「各國各族一起敬拜」等教學說明；詩與文化背景的對應。",
        l3="兩首詩在各教會的使用情況；影片；教學的課時安排。",
        internal=[("A06-1-hymn-styles.html", "A06.1 聖詩風格（站內）"), ("A06-3-world-music.html", "A06.3 世界音樂（站內）"),
                  ("D03-6-indigenous-hymnody-translation.html", "D03.6 本土詩歌與翻譯（站內）"), ("../prisms/prism_04_music.html", "十五看法 · 04 音樂（站內）"),
                  ("../prisms/prism_07_history.html", "十五看法 · 07 歷史（站內）"), ("../yt_library.html", "聖詩影音庫（站內）")],
        wiki=[("Ethnomusicology", "Ethnomusicology"), ("Pentatonic scale", "Pentatonic_scale"), ("Alan Lomax", "Alan_Lomax"),
              ("Spirituals", "Spiritual_(music)"), ("Were You There", "Were_You_There"), ("What Wondrous Love Is This", "What_Wondrous_Love_Is_This")],
        card_name="民族音樂檢視卡（可列印）",
        terms=["民族音樂學 · Ethnomusicology", "田野調查 · Fieldwork", "五聲音階 · Pentatonic scale", "靈歌 · Spiritual", "民歌 · Folk song", "文化脈絡 · Cultural context",
               "參與觀察 · Participant observation", "口傳 · Oral tradition", "本色化 · Indigenization", "世界音樂 · World music"],
        bounds=["尚未有已核實的影片；請自行搜尋判斷。",
                "各文化音樂的高低與是否適合崇拜，本站不作裁決。",
                '<span class="pending">待核</span> 兩首詩在各教會的使用情況。'],
        f6=(("聽", "練習 A：聽背景"), ("玩", "配對小遊戲"), ("說", "練習 B：討論"), ("備", "練習 C：備課")),
        ex=(("① 練習 A：聽背景 · 5 分鐘 · 個人", "聽〈主捨命十架時 你在那裡〉一遍，寫下你聽到的一個感覺，與一個你想問的背景問題。", "我的一句話……"),
            ("② 配對小遊戲：這句話說的是什麼？", "答案取自 3.2 與維基 Ethnomusicology、Pentatonic scale、Spirituals（第一層「可核對」）。"),
            ("③ 練習 B：小組討論 · 10 分鐘 · 小組", "來自不同文化的歌，怎樣才能被尊重地帶進教會？（討論，沒有標準答案）", "我們的討論記錄……"),
            ("④ 練習 C：備課 · 20 分鐘 · 教者", "設計一個 15 分鐘活動：用〈主捨命十架時 你在那裡〉與〈奇妙大愛〉，帶學員討論「歌的文化背景」。結尾說明：各教會與各文化的做法不同。"),
            '<a href="A06-3-world-music.html">打開 A06.3 世界音樂 →</a>',
            [("A06-3-world-music.html", "同區 · 下一科", "A06.3 世界音樂", "各地的音樂"),
             ("A06-1-hymn-styles.html", "同區 · 前科", "A06.1 聖詩風格", "風格的分類"),
             ("D03-6-indigenous-hymnody-translation.html", "延伸", "D03.6 本土詩歌與翻譯", "本色化")]),
        qa=[("民族音樂學研究什麼？", "在文化脈絡裡的音樂。"), ("五聲音階每個八度有幾個音？", "五個。"),
            ("〈Were You There〉首次印於哪一年？", "1899 年。"), ("〈What Wondrous Love Is This〉的歌詞約何時出版？", "約 1811 年。")],
        pairs=[("在文化脈絡裡研究音樂", "民族音樂學"), ("在創作音樂的人當中進行", "田野調查"), ("每個八度有五個音", "五聲音階"),
               ("結合非洲文化與被奴役的經驗", "黑人靈歌"), ("1899 年首次印出的靈歌", "Were You There")],
    )
    return mk(S)
