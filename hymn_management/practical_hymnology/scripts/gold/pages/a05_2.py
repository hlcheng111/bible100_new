# -*- coding: utf-8 -*-
from pagekit import *
from mini import mk

FILE = "A05-2-form-design.html"

L_STROPHIC = W("英維基 Strophic form", "Strophic_form")
L_THROUGH = W("英維基 Through-composed music", "Through-composed")
L_REFRAIN = W("英維基 Refrain", "Refrain")
L_VC = W("英維基 Verse–chorus form", "Verse–chorus_form")
L_TELL = W("英維基 I Love to Tell the Story", "I_Love_to_Tell_the_Story")
L_ANNE = W("英維基 Our God, Our Help in Ages Past", "Our_God,_Our_Help_in_Ages_Past")
B_PS47 = bib("詩 47:7", "Psalm 47:7")


def build():
    S = dict(
        code="A05.2", door="MUSIC", zh="曲式設計", en="Form Design", type="MUSIC 音樂技術型", typezh="音樂技術型",
        lens="看法 04 音樂 · 06 詞曲配合", route="站內路線：音樂技術（待編號）",
        lead="曲式是一首歌的結構。這一科只講五樣：分節曲式、通作曲式、副歌、主歌副歌曲式、曲式與歌詞的配合；再用站內兩首詩，看看結構怎樣幫助歌詞。",
        hook="我們唱「我愛傳揚主福音」的時候，會回到同一段副歌；維基記載，這首詩的副歌是「I love to tell the story, 'twill be my theme in glory」。",
        w1=("I love to tell the story", "站內詩頁題為「我愛傳揚主福音」，曲 HANKEY（本站詩庫）。只引首句，不引全文。"),
        yt="I+Love+to+Tell+the+Story+hymn", ytname="I Love to Tell the Story",
        w3=("因為神是全地的王；你們要用悟性歌頌。", "詩 47:7", B_PS47),
        w4=("Strophic form is a song structure in which all verses or stanzas of the text are sung to the same music.",
            "分節曲式是一種歌曲結構：歌詞的每一節都唱同一段音樂。", L_STROPHIC), w4name="分節曲式",
        nb=[("A01.6 曲式", "曲式的基礎", "A01-6-musical-form.html"), ("A05.1 旋律與和聲寫作", "自己寫曲", "A05-1-melody-harmony-writing.html"),
            ("A04 編曲與配樂", "怎樣改編", "A04-arranging-accompaniment.html"), ("B02.2 詞曲配合", "詞與曲相配", "B02-2-text-tune-matching.html"),
            ("B01.2 詩學與詩體", "詩的結構", "B01-2-poetics-poetic-forms.html"), ("A06.1 聖詩風格", "風格的分類", "A06-1-hymn-styles.html")],
        center="你在這裡 · 歌的結構", caption="曲式設計在音樂門的技術區：旁邊是曲式、旋律與和聲寫作、編曲，也連到詞曲配合、詩學與詩體、聖詩風格。方塊都可以點。",
        intro=("<p><strong>曲式設計（Form Design）</strong>這一科問的是：一首歌的結構，怎樣配合歌詞？維基說，分節曲式是歌詞每一節都唱同一段音樂，聖詩是常見的例子；"
               "詩 47:7 說要「用悟性歌頌」。本科只取五樣：<b>分節曲式、通作曲式、副歌、主歌副歌曲式、結構與歌詞的配合</b>。曲式基礎見 A01.6，詞曲配合見 B02.2。</p>"),
        three=[("為什麼要學", "會眾要記得、唱得來，結構很重要；知道一首歌的結構，才懂得怎樣選歌、怎樣帶領。"),
               ("學完你能做什麼", "能說出分節曲式與通作曲式的分別；能說出副歌是什麼；能說出主歌副歌曲式的特色；能在一首詩裡認出副歌。"),
               ("這科不做什麼", "不教作曲技巧（見 A05.1）；不評論各種結構的好壞；不替教會決定要用哪一種結構的歌。")],
        who=[("小白", "先唱或聽開場詩，找出重複的那一段。"),
             ("教者", "用 4.1 的兩首詩，讓學員說說「哪一首有副歌，哪一首沒有」。"),
             ("學者", "想核對，請看第 5 段與英維基各條目。")],
        f2=(("聽", "聽結構"), ("分", "分段落"), ("配", "配歌詞"), ("唱", "帶會眾唱")),
        warn="一首歌的結構沒有「最好」的唯一標準；本頁只列維基的基本定義，不評論各種結構的好壞。",
        t32="曲式設計五件事", r32intro="下表取自英維基；<b>只取最基本的事實</b>，不是作曲教科書。",
        tree=[("結構", ["分節", "通作"]), ("重複", ["副歌", "主歌副歌"]), ("配合", ["歌詞", "詩例"])],
        r31=[
            ["分節曲式<div class=\"en-s\">Strophic form</div>", "維基：歌詞每一節都唱同一段音樂；民歌、流行歌與聖詩都是例子", "詩 47:7", "—", evc(1, [L_STROPHIC, B_PS47])],
            ["通作曲式<div class=\"en-s\">Through-composed</div>", "維基：連續、不分段、不重複的音樂；每一節都配新的音樂", "—", "—", evc(1, [L_THROUGH])],
            ["副歌<div class=\"en-s\">Refrain</div>", "維基：在詩或音樂中重複的一行或幾行，也就是歌的「合唱」部分", "—", "我愛傳揚主福音", evc(1, [L_REFRAIN, L_TELL])],
            ["主歌副歌曲式<div class=\"en-s\">Verse–chorus form</div>", "維基：可追溯至 1840 年代；副歌是歌的重點，與主歌形成對比", "—", "—", evc(1, [L_VC])],
            ["結構與歌詞的配合", "把詩 47:7「用悟性歌頌」連到歌的結構要幫助人明白歌詞，是詮釋", "詩 47:7", "我愛傳揚主福音", evc(2, [B_PS47], "詮釋")],
        ],
        r32=[
            ["分節曲式", "維基：也稱 AAA 曲式；是最簡單、最持久的曲式，可寫成 A A A", "—", "—", evc(1, [L_STROPHIC], "可核對")],
            ["分節曲式的例子", "維基：民歌、敘事歌、聖詩與聖歌，都有分節曲式的例子", "—", "—", evc(1, [L_STROPHIC], "可核對")],
            ["通作曲式", "維基：與重複曲式相反，不重用素材；最明顯的是為詩配樂時，每一節都有新的音樂", "—", "—", evc(1, [L_THROUGH], "可核對")],
            ["副歌", "維基：流行音樂中，副歌常與主歌在旋律、節奏與和聲上形成對比，力度與樂器也常增加", "—", "—", evc(1, [L_REFRAIN], "可核對")],
            ["主歌副歌曲式", "維基：與以副歌為重點的 32 小節曲式不同，這種曲式強調的是副歌", "—", "—", evc(1, [L_VC], "可核對")],
        ],
        bound_h="界線：", bound_t="哪一種結構「更適合崇拜」，各教會的看法不同；本頁只列維基的定義，不替任何教會定論，也不評各種結構的好壞。",
        cards=[
            dict(zh="我愛傳揚主福音", en="I Love to Tell the Story", id="hymn_most_0064", rows=[
                ("題目", "I Love to Tell the Story（本站詩庫）"),
                ("詞", "Katherine Hankey，1866 年的詩（維基）"),
                ("曲", "HANKEY（本站詩庫）；維基：曲調由 William G. Fischer 所作，1869 年出版"),
                ("狀態", "維基有專條，可核對")],
                ver=vf("詞與曲的來歷") + "：見 " + L_TELL + "。",
                note="維基記載，這首詩的副歌是「I love to tell the story, 'twill be my theme in glory, To tell the old, old story of Jesus and His love.」"),
            dict(zh="千古保障", en="Our God, Our Help in Ages Past", id="hymn_most_0084", rows=[
                ("題目", "O God, Our Help in Ages Past（本站詩庫）"),
                ("詞", "Isaac Watts，1708 年，改寫詩篇 90 篇（維基）"),
                ("曲", "ST. ANNE，William Croft，1708 年，普通格律 86.86（維基）"),
                ("狀態", "維基有專條，可核對")],
                ver=vf("詞與曲的來歷") + "：見 " + L_ANNE + "。",
                note="維基說，這首詩原有 9 節，現今通常只唱 6 節；曲調 St. Anne 是普通格律，每節的歌詞都配同一個曲調。"),
        ],
        t41="站內兩首：結構怎樣幫助歌詞",
        r41=[["我愛傳揚主福音（0064）", "有副歌；維基記載了副歌的歌詞", "維基：副歌「I love to tell the story…」", evc(1, [L_TELL, L_REFRAIN])],
             ["千古保障（0084）", "同一個曲調 St. Anne 配每一節歌詞，是聖詩常見的分節結構（詮釋，本站未逐節核實）", "維基：St. Anne 是普通格律 86.86", evc(2, [L_ANNE, L_STROPHIC], "詮釋")]],
        obs=[("副歌是會眾最容易記住的地方。", "維基說副歌是重複的幾行，也就是歌的「合唱」部分；連到會眾記憶，是詮釋。", "l2"),
             ("聖詩常是分節曲式。", "維基說聖詩是分節曲式的例子；每節歌詞唱同一段音樂。", "l1"),
             ("結構是為了明白歌詞。", "把結構連到詩 47:7 的「用悟性歌頌」，是教學上的詮釋，不是維基的記載。", "l2")],
        l1="Strophic form、Through-composed music、Refrain、Verse–chorus form、I Love to Tell the Story、Our God Our Help in Ages Past（英維基）；詩 47:7（和合本）。",
        l2="「結構是為了明白歌詞」等教學說明；詩與曲式的對應。",
        l3="兩首詩每節歌詞與曲式的逐項核對；影片；教學的課時安排。",
        internal=[("A01-6-musical-form.html", "A01.6 曲式（站內）"), ("A05-1-melody-harmony-writing.html", "A05.1 旋律與和聲寫作（站內）"),
                  ("B02-2-text-tune-matching.html", "B02.2 詞曲配合（站內）"), ("../prisms/prism_04_music.html", "十五看法 · 04 音樂（站內）"),
                  ("../prisms/prism_06_text_tune.html", "十五看法 · 06 詞曲配合（站內）"), ("../yt_library.html", "聖詩影音庫（站內）")],
        wiki=[("Strophic form", "Strophic_form"), ("Through-composed music", "Through-composed"), ("Refrain", "Refrain"),
              ("Verse–chorus form", "Verse–chorus_form"), ("I Love to Tell the Story", "I_Love_to_Tell_the_Story"),
              ("Our God, Our Help in Ages Past", "Our_God,_Our_Help_in_Ages_Past")],
        card_name="曲式設計檢視卡（可列印）",
        terms=["曲式 · Form", "分節曲式 · Strophic form", "通作曲式 · Through-composed", "副歌 · Refrain", "主歌 · Verse", "合唱段 · Chorus",
               "結構 · Structure", "重複 · Repetition", "對比 · Contrast", "高潮 · Climax"],
        bounds=["尚未有已核實的影片；請自行搜尋判斷。",
                "各種結構的好壞，本站不作裁決。",
                '<span class="pending">待核</span> 兩首詩每節歌詞與曲式的逐項核對。'],
        f6=(("聽", "練習 A：找重複"), ("玩", "配對小遊戲"), ("說", "練習 B：討論"), ("備", "練習 C：備課")),
        ex=(("① 練習 A：找重複 · 5 分鐘 · 個人", "聽〈我愛傳揚主福音〉一遍，寫下哪一段重複出現。", "我的一句話……"),
            ("② 配對小遊戲：這句話說的是什麼？", "答案取自 3.2 與維基 Strophic form、Refrain（第一層「可核對」）。"),
            ("③ 練習 B：小組討論 · 10 分鐘 · 小組", "副歌怎樣幫助會眾記住一首詩？有副歌的歌與沒有副歌的歌，帶領時有什麼不同？（討論，沒有標準答案）", "我們的討論記錄……"),
            ("④ 練習 C：備課 · 20 分鐘 · 教者", "設計一個 15 分鐘活動：用〈我愛傳揚主福音〉與〈千古保障〉，帶學員比較結構。結尾說明：各種結構沒有最好的標準。"),
            '<a href="B02-2-text-tune-matching.html">打開 B02.2 詞曲配合 →</a>',
            [("B02-2-text-tune-matching.html", "同區 · 延伸", "B02.2 詞曲配合", "詞與曲相配"),
             ("A05-1-melody-harmony-writing.html", "同區 · 前科", "A05.1 旋律與和聲寫作", "自己寫曲"),
             ("A01-6-musical-form.html", "同區 · 基礎", "A01.6 曲式", "曲式的基礎")]),
        qa=[("分節曲式是什麼？", "歌詞每一節都唱同一段音樂。"), ("通作曲式是什麼？", "每一節都配新的音樂。"),
            ("副歌是什麼？", "重複出現的幾行，也就是歌的「合唱」部分。"), ("St. Anne 是什麼格律？", "普通格律 86.86。")],
        pairs=[("每一節都唱同一段音樂", "分節曲式"), ("每一節都配新音樂", "通作曲式"), ("重複出現的幾行", "副歌"),
               ("強調副歌的曲式", "主歌副歌曲式"), ("St. Anne 的格律", "普通格律")],
    )
    return mk(S)

