# -*- coding: utf-8 -*-
from pagekit import *
from mini import mk

FILE = "B02-1-lyric-writing.html"

L_LYR = W("英維基 Lyrics", "Lyrics")
L_METRE = W("英維基 Metre (hymn)", "Metre_(hymn)")
L_CM = W("英維基 Common metre", "Common_metre")
L_AG = W("英維基 Amazing Grace", "Amazing_Grace")
L_WAF = W("英維基 What a Friend We Have in Jesus", "What_a_Friend_We_Have_in_Jesus")
B_PS45 = bib("詩 45:1", "Psalm 45:1")


def build():
    S = dict(
        code="B02.1", door="TEXT", zh="歌詞寫作", en="Lyric Writing", type="TEXT 文字技術型", typezh="文字技術型",
        lens="看法 03 文本 · 15 創作", route="站內路線：文字技術（待編號）",
        lead="歌詞是寫給人唱的字。這一科只講五樣：歌詞、格律、普通格律、同格律換曲、寫給人唱的字；再用站內兩首詩，看看歌詞怎樣寫成。",
        hook="我們唱「奇異恩典」的時候，維基說，Newton 是為了 1773 年元旦的一篇講道而寫這首詩，1779 年才出版。",
        w1=("Amazing grace! how sweet the sound", "站內詩頁題為「奇異恩典」（本站詩庫）。只引首句，不引全文。"),
        yt="Amazing+Grace+hymn+John+Newton+lyrics+story", ytname="Amazing Grace",
        w3=("我心裡湧出美辭；我論到我為王做的事，我的舌頭是快手筆。", "詩 45:1", B_PS45),
        w4=("Lyrics are words that make up a song, usually consisting of verses and choruses. The writer of lyrics is a lyricist.",
            "歌詞是構成一首歌的字，通常包括主歌與副歌；寫歌詞的人稱為作詞人。", L_LYR), w4name="歌詞",
        nb=[("B01.4 押韻與格律", "格律的基礎", "B01-4-rhyme-meter.html"), ("B02.2 詞曲配合", "詞與曲相配", "B02-2-text-tune-matching.html"),
            ("B02.3 詩歌創作", "自己創作", "B02-3-hymn-writing.html"), ("B01.5 象徵與隱喻", "字裡的意象", "B01-5-symbol-metaphor.html"),
            ("B01.2 詩學與詩體", "詩的形式", "B01-2-poetics-poetic-forms.html"), ("A05.2 曲式設計", "歌的結構", "A05-2-form-design.html")],
        center="你在這裡 · 寫給人唱的字", caption="歌詞寫作在文字門的技術區：旁邊是押韻與格律、詞曲配合、詩歌創作，也連到象徵與隱喻、詩學與詩體、曲式設計。方塊都可以點。",
        intro=("<p><strong>歌詞寫作（Lyric Writing）</strong>這一科問的是：寫給人唱的字，要留意什麼？維基說，歌詞是構成一首歌的字，寫的人稱為作詞人；"
               "詩 45:1 說：「我心裡湧出美辭」。本科只取五樣：<b>歌詞、格律、普通格律、同格律換曲、寫給人唱的字</b>。押韻格律見 B01.4，詞曲配合見 B02.2。</p>"),
        three=[("為什麼要學", "歌詞是會眾最常「記住」的神學；知道歌詞怎樣寫成，才懂得評估、選用，也才能試著自己寫。"),
               ("學完你能做什麼", "能說出歌詞的意思；能說出格律是什麼；能說出普通格律 86.86；知道同格律的歌詞可以換曲。"),
               ("這科不做什麼", "不教作詞的技巧（見 B02.3）；不審查神學內容（見 C03）；不評論某一首歌詞的好壞。")],
        who=[("小白", "先讀開場詩的首句，數一數每行有幾個音節。"),
             ("教者", "用 4.1 的兩首詩，讓學員說說「為什麼這首詩容易記」。"),
             ("學者", "想核對，請看第 5 段與英維基各條目。")],
        f2=(("讀", "讀歌詞"), ("數", "數音節"), ("配", "配曲調"), ("唱", "唱出來")),
        warn="歌詞的好壞沒有唯一標準；本頁只列維基的基本事實，不評論任何一首歌詞，也不審查神學內容。",
        t32="歌詞寫作五件事", r32intro="下表取自英維基；<b>只取最基本的事實</b>，不是作詞教科書。",
        tree=[("文字", ["歌詞", "作詞人"]), ("格律", ["音節數", "普通格律"]), ("配曲", ["同格律", "詩例"])],
        r31=[
            ["歌詞<div class=\"en-s\">Lyrics</div>", "維基：構成一首歌的字，通常包括主歌與副歌；寫的人稱為作詞人", "詩 45:1", "奇異恩典", evc(1, [L_LYR, B_PS45])],
            ["聖詩格律<div class=\"en-s\">Hymn metre</div>", "維基：說明聖詩每一節各行的音節數，用來為詩配上合適的曲調", "—", "—", evc(1, [L_METRE])],
            ["普通格律<div class=\"en-s\">Common metre</div>", "維基：四行一節，交替為八音節與六音節（86.86）；〈Amazing Grace〉是例子", "—", "奇異恩典", evc(1, [L_CM, L_AG])],
            ["同格律換曲", "維基：同一格律的聖詩，可以配同一格律的任何曲調", "—", "—", evc(1, [L_METRE])],
            ["寫給人唱的字", "詩 45:1 說「我心裡湧出美辭」；連到寫歌詞要考慮人唱得出來，是詮釋", "詩 45:1", "奇異恩典", evc(2, [B_PS45], "詮釋")],
        ],
        r32=[
            ["「歌詞」一詞的來源", "維基：lyric 來自希臘文，與豎琴有關；原意是「配著豎琴的詩」；「lyrics」作歌詞用的記錄見於 1876 年", "—", "—", evc(1, [L_LYR], "可核對")],
            ["格律的作用", "維基：格律讓歌詞與合適的曲調配搭；多數聖詩集有格律索引", "—", "—", evc(1, [L_METRE], "可核對")],
            ["86.86 與 87.87", "維基：86.86 多是抑揚格；87.87 多是揚抑格", "—", "—", evc(1, [L_METRE], "可核對")],
            ["普通格律的例子", "維基：民謠〈Tam Lin〉、聖詩〈Amazing Grace〉、聖誕歌〈O Little Town of Bethlehem〉都用普通格律", "—", "—", evc(1, [L_CM], "可核對")],
            ["〈Amazing Grace〉的曲調", "維基：1779 年出版後 56 年，才與現今最常用的曲調 New Britain 配在一起", "—", "—", evc(1, [L_CM], "可核對")],
        ],
        bound_h="界線：", bound_t="歌詞的神學是否準確，要由教會與老師審查（見 C03）；本頁只列維基的基本事實，不替任何教會定論，也不評論任何一首歌詞的好壞。",
        cards=[
            dict(zh="奇異恩典", en="Amazing Grace", id="hymn_most_0121", rows=[
                ("題目", "Amazing Grace（本站詩庫題中文「奇異恩典」）"),
                ("詞", "John Newton，1779 年出版（維基）"),
                ("格律", "普通格律 86.86（維基）"),
                ("狀態", "維基有專條，可核對")],
                ver=vf("詞的來歷") + "：見 " + L_AG + "。",
                note="維基說，Newton 在 Olney 擔任牧師時開始寫詩，這首詩是為 1773 年元旦的講道而寫；不能確定當時有沒有曲調，也許是會眾直接唱誦。"),
            dict(zh="耶穌恩友", en="What a Friend We Have in Jesus", id="hymn_most_0138", rows=[
                ("題目", "What a Friend We Have in Jesus（本站詩庫題中文「耶穌恩友」）"),
                ("詞", "Joseph M. Scriven，1855 年的詩（維基）"),
                ("曲", "Charles Crozat Converse，1868 年（維基）"),
                ("狀態", "維基有專條，可核對")],
                ver=vf("詞與曲的來歷") + "：見 " + L_WAF + "。",
                note="維基說，Scriven 原先是為安慰住在愛爾蘭的母親而寫這首詩，當時他自己在加拿大；最初匿名出版，1880 年代才得到署名。"),
        ],
        t41="站內兩首：歌詞怎樣寫成",
        r41=[["奇異恩典（0121）", "為一篇講道而寫；普通格律 86.86；曲調後來才配上", "維基：1773 年講道；1779 年出版", evc(1, [L_AG, L_CM])],
             ["耶穌恩友（0138）", "原本是安慰母親的詩；後來才配上曲調", "維基：1855 年的詩；1868 年曲", evc(1, [L_WAF])]],
        obs=[("歌詞常有明確的寫作原因。", "維基說，〈Amazing Grace〉為講道而寫，〈What a Friend〉為安慰母親而寫。", "l1"),
             ("歌詞與曲調可以分開。", "維基說，〈Amazing Grace〉出版後 56 年才與現今的曲調配在一起。", "l1"),
             ("歌詞要讓人唱得出來。", "把詩 45:1 的「美辭」連到可唱性，是教學上的詮釋，不是維基的記載。", "l2")],
        l1="Lyrics、Metre (hymn)、Common metre、Amazing Grace、What a Friend We Have in Jesus（英維基）；詩 45:1（和合本）。",
        l2="「歌詞要讓人唱得出來」等教學說明；詩與歌詞寫作的對應。",
        l3="兩首詩在中文版本的格律與翻譯；影片；教學的課時安排。",
        internal=[("B01-4-rhyme-meter.html", "B01.4 押韻與格律（站內）"), ("B02-2-text-tune-matching.html", "B02.2 詞曲配合（站內）"),
                  ("B02-3-hymn-writing.html", "B02.3 詩歌創作（站內）"), ("../prisms/prism_03_text.html", "十五看法 · 03 文本（站內）"),
                  ("../prisms/prism_15_making.html", "十五看法 · 15 創作（站內）"), ("../yt_library.html", "聖詩影音庫（站內）")],
        wiki=[("Lyrics", "Lyrics"), ("Metre (hymn)", "Metre_(hymn)"), ("Common metre", "Common_metre"), ("Amazing Grace", "Amazing_Grace"),
              ("What a Friend We Have in Jesus", "What_a_Friend_We_Have_in_Jesus")],
        card_name="歌詞寫作檢視卡（可列印）",
        terms=["歌詞 · Lyrics", "作詞人 · Lyricist", "格律 · Metre", "普通格律 · Common metre", "音節 · Syllable", "抑揚格 · Iambic",
               "押韻 · Rhyme", "主歌 · Verse", "副歌 · Chorus", "可唱性 · Singability"],
        bounds=["尚未有已核實的影片；請自行搜尋判斷。",
                "歌詞的神學審查，由教會與老師負責（見 C03）。",
                '<span class="pending">待核</span> 兩首詩的中文版本格律與翻譯。'],
        f6=(("讀", "練習 A：數音節"), ("玩", "配對小遊戲"), ("說", "練習 B：討論"), ("備", "練習 C：備課")),
        ex=(("① 練習 A：數音節 · 5 分鐘 · 個人", "取〈Amazing Grace〉首節，逐行數音節，看是不是 8.6.8.6。", "我的一句話……"),
            ("② 配對小遊戲：這句話說的是什麼？", "答案取自 3.2 與維基 Lyrics、Metre (hymn)、Common metre（第一層「可核對」）。"),
            ("③ 練習 B：小組討論 · 10 分鐘 · 小組", "一首歌詞要容易唱，要留意哪些地方？（討論，沒有標準答案）", "我們的討論記錄……"),
            ("④ 練習 C：備課 · 20 分鐘 · 教者", "設計一個 15 分鐘活動：用〈奇異恩典〉與〈耶穌恩友〉，帶學員討論「這首歌詞為什麼被寫」。結尾說明：歌詞的神學由教會與老師審查。"),
            '<a href="B02-2-text-tune-matching.html">打開 B02.2 詞曲配合 →</a>',
            [("B02-2-text-tune-matching.html", "同區 · 下一科", "B02.2 詞曲配合", "詞與曲相配"),
             ("B01-4-rhyme-meter.html", "同區 · 基礎", "B01.4 押韻與格律", "格律的基礎"),
             ("B02-3-hymn-writing.html", "同區 · 延伸", "B02.3 詩歌創作", "自己創作")]),
        qa=[("歌詞是誰寫的？", "作詞人（lyricist）。"), ("普通格律是怎樣的音節模式？", "86.86。"),
            ("〈Amazing Grace〉為什麼而寫？", "為 1773 年元旦的一篇講道。"), ("〈What a Friend〉原本是為誰而寫？", "為安慰住在愛爾蘭的母親。")],
        pairs=[("構成一首歌的字", "歌詞"), ("說明每行音節數", "格律"), ("八音節與六音節交替", "普通格律"),
               ("為安慰母親而寫的詩", "耶穌恩友"), ("為 1773 年元旦講道而寫", "奇異恩典")],
    )
    return mk(S)
