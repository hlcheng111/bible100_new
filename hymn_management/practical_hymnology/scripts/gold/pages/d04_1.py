# -*- coding: utf-8 -*-
from pagekit import *
from mini import mk

FILE = "D04-1-hymnal-editing.html"

L_HYMNAL = W("英維基 Hymnal", "Hymnal")
L_HUP = W("英維基 Hymns of Universal Praise", "Hymns_of_Universal_Praise")
L_HAM = W("英維基 Hymns Ancient and Modern", "Hymns_Ancient_and_Modern")
L_FTB = W("英維基 For the Beauty of the Earth", "For_the_Beauty_of_the_Earth")
L_TUNE = W("英維基 Hymn tune", "Hymn_tune")
B_COL3 = bib("西 3:16", "Colossians 3:16")


def build():
    S = dict(
        code="D04.1", door="WORSHIP", zh="詩集與詩歌本編輯", en="Hymnal Editing", type="WORSHIP 教會禮儀型", typezh="教會禮儀型",
        lens="看法 08 禮儀 · 15 製作", route="站內路線：詩歌製作（待編號）",
        lead="一本詩歌本是怎樣編出來的？這一科只講五樣：詩歌本是什麼、詩歌本的內容、普天頌讚、聖詩古今、編輯的選擇；再用站內兩首詩，看看一首詩怎樣在不同詩本裡改動。",
        hook="我們唱「環觀大地好風光」的時候，各詩本的字句可能不同；維基說，它原是 1864 年的聖餐詩，第三節的「sinking sense」在各詩本中都改成了「linking sense」。",
        w1=("For the beauty of the earth", "Folliott S. Pierpoint 詩的首句（維基；公有領域）。站內詩頁題為「環觀大地好風光」，曲名 DIX（本站詩庫）。只引首句。"),
        yt="For+the+Beauty+of+the+Earth+Dix+hymn", ytname="For the Beauty of the Earth",
        w3=("當用各樣的智慧，把基督的道理豐豐富富的存在心裡，用詩章、頌詞、靈歌，彼此教導，互相勸戒，心被恩感，歌頌神。", "西 3:16", B_COL3),
        w4=("A hymnal or hymnary is a collection of hymns, usually in the form of a book.",
            "詩歌本是詩歌的合集，通常以書的形式出現。", L_HYMNAL), w4name="詩歌本",
        nb=[("D04.2 版權與授權", "用詩的規矩", "D04-2-copyright-licensing.html"), ("D04.3 科技與數碼聖詩", "數碼的詩", "D04-3-technology-digital-hymnody.html"),
            ("D04.4 多媒體與網絡敬拜", "網上敬拜", "D04-4-multimedia-online-worship.html"), ("D03.6 本土詩歌與翻譯", "詩歌本土化", "D03-6-indigenous-hymnody-translation.html"),
            ("D01.3 選詩", "怎樣選詩", "D01-3-song-selection.html"), ("B03.1 詩歌翻譯", "翻譯的詩", "B03-1-hymn-translation.html")],
        center="你在這裡 · 編詩歌本", caption="詩集與詩歌本編輯在教會門的詩歌製作區：旁邊是版權、數碼詩歌、網上敬拜與本土詩歌，也連到選詩與翻譯。方塊都可以點。",
        intro=("<p><strong>詩集與詩歌本編輯（Hymnal Editing）</strong>這一科問的是：一本詩歌本怎樣編出來？維基說，詩歌本是詩歌的合集，用於會眾歌唱；"
               "神學家 Massey H. Shepherd 說，在教會歷史上，人民的神學主要是由他們的詩歌塑造的。本科只取五樣：<b>詩歌本是什麼、詩歌本的內容、普天頌讚、聖詩古今、編輯的選擇</b>。"
               "版權見 D04.2，翻譯見 B03.1。</p>"),
        three=[("為什麼要學", "詩歌本是會眾每週都翻的書；知道它怎麼編，才懂得為什麼各本的字句有出入。"),
               ("學完你能做什麼", "能說出詩歌本是什麼；能說出詩歌本通常包含什麼；能說出《普天頌讚》的編輯特點；能說出同一首詩在不同詩本中的改動。"),
               ("這科不做什麼", "不教排版與出版；不評論各詩本；不處理版權問題（見 D04.2）。")],
        who=[("小白", "先看開場詩的第一行，想想你的詩本裡的字句與別人的有什麼不同。"),
             ("教者", "用 4.1 的兩首詩，讓學員比較兩本詩歌本裡同一首詩的不同。"),
             ("學者", "想核對，請看第 5 段與英維基各條目。")],
        f2=(("選", "選詩"), ("校", "校字句"), ("配", "配曲調"), ("排", "排編號")),
        warn="詩歌本的編輯涉及神學、版權與教會習慣；本頁只列維基的基本事實，不替任何詩本定論。",
        t32="詩歌本五件事", r32intro="下表取自英維基；<b>只取最基本的事實</b>，不是編輯手冊。",
        tree=[("詩歌本", ["詩文", "曲調"]), ("名本", ["普天頌讚", "聖詩古今"]), ("編輯", ["選擇", "修改"])],
        r31=[
            ["詩歌本<div class=\"en-s\">Hymnal</div>", "詩歌的合集，用於會眾歌唱；多數世紀中只有詩文，後來才加曲調與和聲", "西 3:16", "環觀大地好風光", evc(1, [L_HYMNAL, B_COL3])],
            ["詩的索引<div class=\"en-s\">Indexing</div>", "維基：詩以首句索引，曲調有名稱，有時以地名命名", "—", "—", evc(1, [L_HYMNAL, L_TUNE])],
            ["普天頌讚<div class=\"en-s\">Hymns of Universal Praise</div>", "1936 年出版的中文詩本，是早期的跨宗派嘗試", "—", "—", evc(1, [L_HUP])],
            ["聖詩古今<div class=\"en-s\">Hymns Ancient and Modern</div>", "英國聖公會常用的詩本，1861 年首次出版", "—", "環觀大地好風光", evc(1, [L_HAM, L_FTB])],
            ["編輯的選擇<div class=\"en-s\">Editorial choice</div>", "選詩、改字、配曲都是編輯的取捨；與詩的教導的連結是詮釋", "西 3:16", "環觀大地好風光", evc(2, [B_COL3, L_FTB], "詮釋")],
        ],
        r32=[
            ["詩歌本", "維基：詩歌的合集，通常是書；可只有詩文，後來加上曲調與和聲", "西 3:16", "—", evc(1, [L_HYMNAL, B_COL3], "可核對")],
            ["詩歌本的重要", "維基引 Massey H. Shepherd：在教會歷史上，人民的神學主要由他們的詩歌塑造", "—", "—", evc(1, [L_HYMNAL], "可核對")],
            ["普天頌讚", "維基：1936 年出版；由六個宗派合編；委員會要求至少 10% 是中國的曲調", "—", "—", evc(1, [L_HUP], "可核對")],
            ["聖詩古今", "維基：英國聖公會常用；1861 年首次出版，源於牛津運動", "—", "—", evc(1, [L_HAM], "可核對")],
            ["〈環觀大地好風光〉", "維基：1864 年首次出現於聖餐詩集 Lyra Eucharistica；原是聖餐詩；第三節「sinking sense」在各詩本中都改為「linking sense」", "—", "環觀大地好風光", evc(1, [L_FTB], "可核對")],
        ],
        bound_h="不作裁決：", bound_t="各教會對詩歌本應包含什麼，有不同主張；詩文是否可以修改也有爭論；本頁只列維基的事實，不評任何詩本。",
        cards=[
            dict(zh="環觀大地好風光", en="For the Beauty of the Earth", id="hymn_most_0006", rows=[
                ("詞", "Folliott S. Pierpoint；1864 年首次出現於聖餐詩集 Lyra Eucharistica（維基）"),
                ("改動", "維基：第三節末句「sinking sense」與其他詩本一樣改為「linking sense」；英國詩本《English Hymnal》（1933）用原詩的大部分，但以副歌取代原末兩行"),
                ("曲", "維基：最常用的曲調即 DIX（原為 Conrad Kocher 於 1838 年所作）；近來常用 Lucerna Laudoniae"),
                ("意義", "同一首詩在不同詩本中有不同的文字，是編輯選擇的結果")],
                ver=vf("詩的歷史") + "：見 " + L_FTB,
                note="維基只說明改動的大概，具體各詩本的差異，請讀者自己對照。"),
            dict(zh="祢的信實廣大", en="Great Is Thy Faithfulness", id="hymn_most_0076", rows=[
                ("題目", "Great Is Thy Faithfulness（本站詩庫）"),
                ("作者", "Thomas O. Chisholm（本站詩庫標記）"),
                ("曲", "FAITHFULNESS（本站詩庫）"),
                ("狀態", "這首詩暫無可核對的專條；可能仍有版權，本站不引全文")],
                ver=vf("詩的背景") + "：<span class=\"ev l3\">待查證</span>",
                note="本站只列詩庫資料；詩的版權與背景暫未核實，也不引全文。"),
        ],
        t41="站內兩首：詩本裡的詩",
        r41=[["環觀大地好風光（0006）", "同一首詩，各詩本字句與曲調略有不同", "維基：第三節「sinking sense」各詩本都改為「linking sense」", evc(1, [L_FTB])],
             ["祢的信實廣大（0076）", "站內詩例；詩本身待查", "詩庫資料；背景待查", evc(3, [], "待查證")]],
        obs=[("詩歌本塑造信仰。", "維基引 Shepherd 的話：人民的神學主要是由他們的詩歌塑造的。", "l1"),
             ("中文詩本有自己的編輯原則。", "維基說《普天頌讚》要求至少 10% 是中國曲調。", "l1"),
             ("編輯是在選擇。", "把兩首詩連到西 3:16 的互相教導，是教學上的連結，不是維基的記載。", "l2")],
        l1="Hymnal、Hymns of Universal Praise、Hymns Ancient and Modern、For the Beauty of the Earth、Hymn tune（英維基）；西 3:16（和合本）。",
        l2="「編輯是在選擇」等教學說明；詩與編輯的對應。",
        l3="〈祢的信實廣大〉的背景與版權；各詩本的具體字句差異；影片；教學的課時安排。",
        internal=[("D04-2-copyright-licensing.html", "D04.2 版權與授權（站內）"), ("D01-3-song-selection.html", "D01.3 選詩（站內）"),
                  ("B03-1-hymn-translation.html", "B03.1 詩歌翻譯（站內）"), ("../prisms/prism_08_liturgy.html", "十五看法 · 08 禮儀（站內）"),
                  ("../prisms/prism_15_making.html", "十五看法 · 15 製作（站內）"), ("../yt_library.html", "聖詩影音庫（站內）")],
        wiki=[("Hymnal", "Hymnal"), ("Hymns of Universal Praise", "Hymns_of_Universal_Praise"), ("Hymns Ancient and Modern", "Hymns_Ancient_and_Modern"),
              ("For the Beauty of the Earth", "For_the_Beauty_of_the_Earth"), ("Hymn tune", "Hymn_tune")],
        card_name="詩歌本編輯檢視卡（可列印）",
        terms=["詩歌本 · Hymnal", "詩文 · Text", "曲調 · Tune", "首句索引 · Incipit", "和聲 · Harmony", "編輯 · Editor",
               "修訂 · Revision", "跨宗派 · Ecumenical", "版權 · Copyright", "編號 · Number"],
        bounds=["尚未有已核實的影片；請自行搜尋判斷。",
                "詩文可否修改，各教會有不同看法，本站不作裁決。",
                '<span class="pending">待核</span> 〈祢的信實廣大〉的背景與版權；各詩本的具體差異。'],
        f6=(("比", "練習 A：比較詩本"), ("玩", "配對小遊戲"), ("說", "練習 B：討論"), ("備", "練習 C：備課")),
        ex=(("① 練習 A：比較詩本 · 5 分鐘 · 個人", "找兩本詩歌本，看同一首詩的字句與曲調有什麼不同，寫下一處。", "我發現……"),
            ("② 配對小遊戲：這句話說的是什麼？", "答案取自 3.2 與維基 Hymnal、Hymns of Universal Praise（第一層「可核對」）。"),
            ("③ 練習 B：小組討論 · 10 分鐘 · 小組", "編輯一本詩歌本，應該怎樣選詩？誰來決定？（討論，沒有標準答案）", "我們的討論記錄……"),
            ("④ 練習 C：備課 · 20 分鐘 · 教者", "設計一個 15 分鐘活動：用西 3:16 與兩本詩歌本，帶學員比較「同一首詩，不同字句」。結尾說明：詩本的差異各有緣由，本站不作裁決。"),
            '<a href="D04-2-copyright-licensing.html">打開 D04.2 版權與授權 →</a>',
            [("D04-2-copyright-licensing.html", "同區 · 下一科", "D04.2 版權與授權", "用詩的規矩"),
             ("D01-3-song-selection.html", "同門 · 延伸", "D01.3 選詩", "怎樣選詩"),
             ("B03-1-hymn-translation.html", "跨門 · 文字", "B03.1 詩歌翻譯", "翻譯的詩")]),
        qa=[("維基說詩歌本是什麼？", "詩歌的合集，通常是書。"), ("《普天頌讚》是哪一年出版的？", "1936 年。"),
            ("《聖詩古今》是哪一年首次出版？", "1861 年。"), ("《普天頌讚》要求至少多少中國曲調？", "10%。")],
        pairs=[("詩歌的合集，通常是書", "詩歌本"), ("《普天頌讚》出版年份", "1936"), ("《聖詩古今》首次出版年份", "1861"),
               ("《普天頌讚》要求中國曲調的最低比例", "10%"), ("〈環觀大地好風光〉首次出現的年份", "1864")],
    )
    return mk(S)
