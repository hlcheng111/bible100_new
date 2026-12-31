# -*- coding: utf-8 -*-
from pagekit import *
from mini import mk

FILE = "B02-3-hymn-writing.html"

L_WATTS = W("英維基 Isaac Watts", "Isaac_Watts")
L_WESLEY = W("英維基 Charles Wesley", "Charles_Wesley")
L_JOY = W("英維基 Joy to the World", "Joy_to_the_World")
L_ACIB = W("英維基 And Can It Be", "And_Can_It_Be")
L_HYMN = W("英維基 Hymn", "Hymn")
B_PS40 = bib("詩 40:3", "Psalm 40:3")


def build():
    S = dict(
        code="B02.3", door="TEXT", zh="詩歌創作", en="Hymn Writing", type="TEXT 文字技術型", typezh="文字技術型",
        lens="看法 03 文本 · 15 創作", route="站內路線：文字技術（待編號）",
        lead="詩歌創作是寫新的歌給教會唱。這一科只講五樣：寫詩歌的人、用新詩寫信仰經驗、改寫詩篇、先有詞後配曲、神學審查；再用站內兩首詩，看看兩位寫詩人怎樣創作。",
        hook="我們唱「怎能如此」的時候，維基說，這首詩是 Charles Wesley 為了紀念 1738 年 5 月 21 日的歸信經歷而寫。",
        w1=("And can it be that I should gain", "站內詩頁題為「怎能如此」（本站詩庫）。只引首句，不引全文。"),
        yt="And+Can+It+Be+Charles+Wesley+hymn", ytname="And Can It Be",
        w3=("他使我口唱新歌，就是讚美我們神的話。許多人必看見而懼怕，並要倚靠耶和華。", "詩 40:3", B_PS40),
        w4=("A hymn is a type of song, and partially synonymous with devotional song, specifically written for the purpose of adoration or prayer, and typically addressed to a deity or deities, or to a prominent figure or personification.",
            "聖詩是一種歌，與靈修之歌部分同義，專為敬拜或禱告而寫，通常向神明或重要的人物稱頌。", L_HYMN), w4name="聖詩",
        nb=[("B02.1 歌詞寫作", "歌詞的基本", "B02-1-lyric-writing.html"), ("B02.2 詞曲配合", "詞與曲相配", "B02-2-text-tune-matching.html"),
            ("A05.1 旋律與和聲寫作", "曲調的創作", "A05-1-melody-harmony-writing.html"), ("A05.2 曲式設計", "歌的結構", "A05-2-form-design.html"),
            ("C03.3 詩歌與教義對話", "神學的審查", "C03-3-hymn-doctrine-dialogue.html"), ("B01.2 詩學與詩體", "詩的形式", "B01-2-poetics-poetic-forms.html")],
        center="你在這裡 · 寫新的歌", caption="詩歌創作在文字門的技術區：旁邊是歌詞寫作、詞曲配合、旋律與和聲寫作，也連到曲式設計、詩歌與教義對話、詩學與詩體。方塊都可以點。",
        intro=("<p><strong>詩歌創作（Hymn Writing）</strong>這一科問的是：新的詩歌是怎樣寫成的？維基說，聖詩是專為敬拜或禱告而寫的歌；"
               "詩 40:3 說：「他使我口唱新歌」。本科只取五樣：<b>寫詩歌的人、用新詩寫信仰經驗、改寫詩篇、先有詞後配曲、神學審查</b>。歌詞基本見 B02.1，神學審查見 C03.3。</p>"),
        three=[("為什麼要學", "每一代教會都需要新的歌；知道前人怎樣創作，才懂得學習，也才知道創作要負的責任。"),
               ("學完你能做什麼", "能說出聖詩是什麼；能說出 Watts 與 Wesley 各自的貢獻；能說出什麼是改寫詩篇；知道創作的詩歌需要審查。"),
               ("這科不做什麼", "不教作詞作曲的技巧（見 B02.1、A05.1）；不替教會審查神學；不評論任何創作的好壞。")],
        who=[("小白", "先讀開場詩的首句，想一想：這句話為什麼適合唱出來？"),
             ("教者", "用 4.1 的兩首詩，讓學員說說「兩位作者各自為什麼寫」。"),
             ("學者", "想核對，請看第 5 段與英維基各條目。")],
        f2=(("讀", "讀前人"), ("寫", "試著寫"), ("審", "請人審"), ("唱", "唱出來")),
        warn="創作的詩歌必須經教會與老師審查神學；本頁只列維基的基本事實，不評論任何創作的好壞，也不替任何教會定論。",
        t32="詩歌創作五件事", r32intro="下表取自英維基；<b>只取最基本的事實</b>，不是創作手冊。",
        tree=[("人", ["Watts", "Wesley"]), ("寫法", ["新詩", "改寫詩篇"]), ("配搭", ["先詞後曲", "神學審查"])],
        r31=[
            ["聖詩<div class=\"en-s\">Hymn</div>", "維基：專為敬拜或禱告而寫的歌；一本聖詩的合集稱為 hymnal", "詩 40:3", "怎能如此", evc(1, [L_HYMN, B_PS40])],
            ["Isaac Watts", "維基：英國公理會牧師、聖詩作者，有約 750 首聖詩，被稱為「英語聖詩之父」", "—", "普世歡騰，救主降臨！", evc(1, [L_WATTS])],
            ["Charles Wesley", "維基：英國聖公會牧師、衛理公會領袖，一生寫了超過 6,500 首聖詩", "—", "怎能如此", evc(1, [L_WESLEY])],
            ["改寫詩篇", "維基：Watts 的 1719 年詩篇集，書名說詩篇要「用新約的語言模仿」", "—", "普世歡騰，救主降臨！", evc(1, [L_WATTS, L_JOY])],
            ["新歌要審查", "詩 40:3 的「新歌」連到新創作要經教會審查，是詮釋", "詩 40:3", "怎能如此", evc(2, [B_PS40], "詮釋")],
        ],
        r32=[
            ["Watts 的貢獻", "維基：他帶動改變，在崇拜中加入「基督徒經驗的原創歌」；舊傳統主要用聖經的詩篇", "—", "—", evc(1, [L_WATTS], "可核對")],
            ["Watts 的詩篇改寫", "維基：他提出把詩篇改成帶有基督徒觀點的聖詩", "—", "—", evc(1, [L_WATTS], "可核對")],
            ["Wesley 的特色", "維基：他的聖詩有強烈的教義內容", "—", "—", evc(1, [L_WESLEY], "可核對")],
            ["〈And Can It Be〉的曲調", "維基：早期版本配過多種曲調；今日幾乎都配 Sagina，那是二十世紀才開始的配搭", "—", "—", evc(1, [L_ACIB], "可核對")],
            ["〈And Can It Be〉的出版", "維基：原詩六節，1739 年首次出版於 John Wesley 的《Hymns and Sacred Poems》，題為「Free Grace」", "—", "—", evc(1, [L_ACIB], "可核對")],
        ],
        bound_h="界線：", bound_t="新創作的詩歌是否適合崇拜，要由各教會與老師審查；本頁只列維基的基本事實，不替任何教會定論，也不評論任何創作的好壞。",
        cards=[
            dict(zh="普世歡騰，救主降臨！", en="Joy to the World", id="hymn_most_0029", rows=[
                ("題目", "Joy to the World（本站詩庫）"),
                ("詞", "Isaac Watts，1719 年（維基）"),
                ("寫法", "維基：對詩篇 98 篇與創世記 3 章的基督教詮釋"),
                ("狀態", "維基有專條，可核對")],
                ver=vf("詞的來歷") + "：見 " + L_JOY + "。",
                note="維基說，這首詩 1719 年首次出版，題為「The Messiah's Coming and Kingdom」，收在 Watts 的詩篇改寫集。"),
            dict(zh="怎能如此", en="And Can It Be", id="hymn_most_0122", rows=[
                ("題目", "And Can It Be That I Should Gain?（本站詩庫題中文「怎能如此」）"),
                ("詞", "Charles Wesley，1738 年（維基）"),
                ("寫法", "維基：為紀念他 1738 年 5 月 21 日的歸信而寫"),
                ("狀態", "維基有專條，可核對")],
                ver=vf("詞的來歷") + "：見 " + L_ACIB + "。",
                note="維基說，這首詩以第一人稱的反問開始，每一節都回到個人信仰與救恩的經驗。"),
        ],
        t41="站內兩首：兩位作者怎樣創作",
        r41=[["普世歡騰，救主降臨！（0029）", "把詩篇 98 篇改寫成基督徒的詩；是改寫詩篇的實例", "維基：1719 年；詩篇 98 篇與創世記 3 章", evc(1, [L_JOY])],
             ["怎能如此（0122）", "為紀念歸信的經歷而寫；曲調是後來才定下來的", "維基：1738 年；1739 年出版；今配 Sagina", evc(1, [L_ACIB])]],
        obs=[("創作常來自真實的經歷。", "維基說，〈And Can It Be〉為紀念 Wesley 的歸信而寫。", "l1"),
             ("創作也常從聖經出發。", "維基說，〈Joy to the World〉是對詩篇 98 篇的基督教詮釋。", "l1"),
             ("新歌要經教會審查。", "把詩 40:3 的「新歌」連到審查，是教學上的詮釋，不是維基的記載。", "l2")],
        l1="Hymn、Isaac Watts、Charles Wesley、Joy to the World、And Can It Be（英維基）；詩 40:3（和合本）。",
        l2="「新歌要經教會審查」等教學說明；詩與創作的對應。",
        l3="兩首詩的中文翻譯過程；影片；教學的課時安排。",
        internal=[("B02-1-lyric-writing.html", "B02.1 歌詞寫作（站內）"), ("C03-3-hymn-doctrine-dialogue.html", "C03.3 詩歌與教義對話（站內）"),
                  ("A05-1-melody-harmony-writing.html", "A05.1 旋律與和聲寫作（站內）"), ("../prisms/prism_03_text.html", "十五看法 · 03 文本（站內）"),
                  ("../prisms/prism_15_making.html", "十五看法 · 15 創作（站內）"), ("../yt_library.html", "聖詩影音庫（站內）")],
        wiki=[("Hymn", "Hymn"), ("Isaac Watts", "Isaac_Watts"), ("Charles Wesley", "Charles_Wesley"), ("Joy to the World", "Joy_to_the_World"),
              ("And Can It Be", "And_Can_It_Be")],
        card_name="詩歌創作檢視卡（可列印）",
        terms=["聖詩 · Hymn", "詩篇改寫 · Psalm imitation", "新歌 · New song", "歸信 · Conversion", "作者 · Author", "教義 · Doctrine",
               "審查 · Review", "出版 · Publication", "曲調 · Tune", "創作 · Composition"],
        bounds=["尚未有已核實的影片；請自行搜尋判斷。",
                "新創作的審查，由教會與老師負責（見 C03.3）。",
                '<span class="pending">待核</span> 兩首詩的中文翻譯過程。'],
        f6=(("讀", "練習 A：讀前人"), ("玩", "配對小遊戲"), ("說", "練習 B：討論"), ("備", "練習 C：備課")),
        ex=(("① 練習 A：讀前人 · 5 分鐘 · 個人", "讀〈And Can It Be〉首句，寫下作者想表達的一個感受。", "我的一句話……"),
            ("② 配對小遊戲：這句話說的是什麼？", "答案取自 3.2 與維基 Hymn、Isaac Watts、Charles Wesley（第一層「可核對」）。"),
            ("③ 練習 B：小組討論 · 10 分鐘 · 小組", "一首新寫的詩歌，教會應該怎樣審查，才能既鼓勵創作又守護信仰？（討論，沒有標準答案）", "我們的討論記錄……"),
            ("④ 練習 C：備課 · 20 分鐘 · 教者", "設計一個 15 分鐘活動：用〈普世歡騰，救主降臨！〉與〈怎能如此〉，帶學員討論「兩位作者各為什麼寫」。結尾說明：新創作要經教會審查。"),
            '<a href="C03-3-hymn-doctrine-dialogue.html">打開 C03.3 詩歌與教義對話 →</a>',
            [("C03-3-hymn-doctrine-dialogue.html", "延伸", "C03.3 詩歌與教義對話", "神學的審查"),
             ("B02-2-text-tune-matching.html", "同區 · 前科", "B02.2 詞曲配合", "詞與曲相配"),
             ("A05-1-melody-harmony-writing.html", "延伸", "A05.1 旋律與和聲寫作", "曲調的創作")]),
        qa=[("〈And Can It Be〉為紀念什麼而寫？", "Wesley 1738 年 5 月 21 日的歸信。"), ("Watts 的 1719 年詩篇集說詩篇要怎樣模仿？", "用新約的語言。"),
            ("〈And Can It Be〉今日幾乎都配哪個曲調？", "Sagina。"), ("〈Joy to the World〉是對哪一篇詩篇的詮釋？", "詩篇 98 篇。")],
        pairs=[("專為敬拜或禱告而寫的歌", "聖詩"), ("約 750 首聖詩的作者", "Isaac Watts"), ("寫了超過 6,500 首聖詩", "Charles Wesley"),
               ("用新約的語言模仿詩篇", "改寫詩篇"), ("今日幾乎都配的曲調", "Sagina")],
    )
    return mk(S)
