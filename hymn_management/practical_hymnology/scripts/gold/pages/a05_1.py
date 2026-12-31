# -*- coding: utf-8 -*-
from pagekit import *
from mini import mk

FILE = "A05-1-melody-harmony-writing.html"

L_MEL = W("英維基 Melody", "Melody")
L_HAR = W("英維基 Harmony", "Harmony")
L_CTP = W("英維基 Counterpoint", "Counterpoint")
L_VL = W("英維基 Voice leading", "Voice_leading")
L_4P = W("英維基 Four-part harmony", "Four-part_harmony")
L_HT = W("英維基 Hymn tune", "Hymn_tune")
L_HZ = W("英維基 Harmonization", "Harmonization")
L_FIN = W("英維基 Finlandia", "Finlandia")
L_JOY = W("英維基 The Hymn of Joy", "Joyful,_Joyful,_We_Adore_Thee")
L_ODE = W("英維基 Ode to Joy", "Ode_to_Joy")
B_PS96 = bib("詩 96:1", "Psalm 96:1")


def build():
    S = dict(
        code="A05.1", door="MUSIC", zh="旋律與和聲寫作", en="Melody and Harmony Writing", type="MUSIC 音樂技術型", typezh="音樂技術型",
        lens="看法 04 音樂 · 05 曲調", route="站內路線：音樂技術（待編號）",
        lead="寫一首聖詩曲調，先要認得旋律與和聲這兩樣。這一科只講五樣：旋律、和聲、對位、聲部進行、四部和聲；再用站內兩首詩，看看一個曲調怎樣被配上和聲、配上不同的詞。",
        hook="我們唱「快樂快樂，我們崇拜」的時候，維基說，歌詞是 van Dyke 1907 年寫的，配的卻是貝多芬第九交響曲終樂章的旋律。",
        w1=("Joyful, joyful, we adore Thee", "站內詩頁題為「快樂快樂，我們祟拜」，曲 HYMN TO JOY（本站詩庫）。只引首句，不引全文。"),
        yt="Ode+to+Joy+Beethoven+Symphony+9+finale", ytname="貝多芬第九交響曲終樂章",
        w3=("你們要向耶和華唱新歌；全地都要向耶和華歌唱！", "詩 96:1", B_PS96),
        w4=("A melody is a linear succession of musical tones that the listener perceives as a single entity.",
            "旋律是聽者聽成一個整體的、一串線性相連的音。", L_MEL), w4name="旋律",
        nb=[("A05.2 曲式設計", "整首的形狀", "A05-2-form-design.html"), ("A04 編曲與伴奏", "配和聲", "A04-arranging-accompaniment.html"),
            ("A01.5 和聲", "和聲的基礎", "A01-5-harmony.html"), ("A01.2 樂理", "音與調", "A01-2-music-theory.html"),
            ("B02.2 詞曲配合", "詞與曲相配", "B02-2-text-tune-matching.html"), ("B02.3 寫聖詩", "詞的寫作", "B02-3-hymn-writing.html")],
        center="你在這裡 · 旋律與和聲寫作", caption="旋律與和聲寫作在音樂門的創作區：旁邊是曲式、編曲、和聲基礎與樂理，也連到詞曲配合與寫聖詩。方塊都可以點。",
        intro=("<p><strong>旋律與和聲寫作（Melody and Harmony Writing）</strong>這一科問的是：一個曲調是怎樣寫出來的？又怎樣配上和聲？"
               "詩 96:1 說：「你們要向耶和華唱新歌」。本科只取五樣：<b>旋律、和聲、對位、聲部進行、四部和聲</b>。曲式見 A05.2，編曲見 A04。</p>"),
        three=[("為什麼要學", "會眾唱的是旋律，伴奏與詩班唱的是和聲；知道兩者的分工，才聽得出一首詩為什麼好唱、好聽。"),
               ("學完你能做什麼", "能說出旋律與和聲各是什麼；能說出對位與四部和聲的意思；能說出同一個曲調可以配不同的詞。"),
               ("這科不做什麼", "不教作曲技巧的全部；不評論任何作曲家的風格；不替任何一首曲調定好壞。")],
        who=[("小白", "先用一個音一個音哼出一首你熟悉的詩的旋律，再聽聽伴奏加了什麼。"),
             ("教者", "用 4.1 的兩首詩，讓學員比較「旋律」與「配上的詞」是否一定綁在一起。"),
             ("學者", "想核對，請看第 5 段與英維基各條目。")],
        f2=(("哼", "哼旋律"), ("聽", "聽和聲"), ("辨", "辨聲部"), ("試", "試寫短句")),
        warn="本頁只講旋律與和聲的基本概念，不是作曲課；寫作要靠樂理、聽覺與老師的指導。凡引維基的事實，都可點開核對。",
        t32="旋律與和聲五件事", r32intro="下表取自英維基；<b>只取最基本的定義</b>，不是作曲教材。",
        tree=[("旋律", ["音高節奏", "樂句"]), ("和聲", ["和弦", "進行"]), ("詩例", ["不同的詞", "同一曲調"])],
        r31=[
            ["旋律<div class=\"en-s\">Melody</div>", "維基：旋律是聽者聽成一個整體的、一串線性相連的音；是音高與節奏的結合", "詩 96:1", "快樂快樂，我們祟拜", evc(1, [L_MEL, B_PS96])],
            ["和聲<div class=\"en-s\">Harmony</div>", "維基：把不同的聲音結合起來；有「垂直」與「水平」兩個面向", "—", "—", evc(1, [L_HAR])],
            ["對位<div class=\"en-s\">Counterpoint</div>", "維基：兩條以上同時進行的旋律線，在和聲上互相依靠，在節奏與線條上各自獨立", "—", "—", evc(1, [L_CTP])],
            ["四部和聲<div class=\"en-s\">Four-part harmony</div>", "維基：為四個聲部寫的音樂，通常是女高音、女低音、男高音、男低音", "—", "—", evc(1, [L_4P])],
            ["新歌與舊歌", "詩 96:1 說向耶和華唱新歌；連到「新寫的曲調」，是教學上的詮釋", "詩 96:1", "—", evc(2, [B_PS96], "詮釋")],
        ],
        r32=[
            ["聖詩曲調<div class=\"en-s\">Hymn tune</div>", "維基：聖詩曲調是配聖詩詞的旋律；一般有四部和聲，和弦變換較頻繁", "—", "—", evc(1, [L_HT], "可核對")],
            ["聲部進行<div class=\"en-s\">Voice leading</div>", "維基：各聲部旋律線的進行與彼此互動；原則是平滑、獨立、盡量少大跳", "—", "—", evc(1, [L_VL], "可核對")],
            ["和聲化<div class=\"en-s\">Harmonization</div>", "維基：為一條旋律配上和弦伴奏", "—", "—", evc(1, [L_HZ], "可核對")],
            ["Finlandia 的來歷", "維基：Sibelius 的交響詩，1899 年寫成、1900 年修訂；其中的聖詩段落是 Sibelius 自己的創作，不是民謠", "—", "—", evc(1, [L_FIN], "可核對")],
            ["同一曲調配不同的詞", "維基：Finlandia 的旋律也配上基督教聖詩的詞，如 Be Still, My Soul", "—", "—", evc(1, [L_FIN], "可核對")],
        ],
        bound_h="界線：", bound_t="本頁只取維基的基本定義，不教作曲的全部技巧，也不評論任何曲調的好壞；站內詩庫的曲調資料只列詩庫所記，未核實的標「待查證」。",
        cards=[
            dict(zh="快樂快樂，我們祟拜", en="Joyful, Joyful, We Adore Thee", id="hymn_most_0111", rows=[
                ("題目", "Joyful, Joyful, We Adore Thee（本站詩庫題中文「快樂快樂，我們祟拜」）"),
                ("詞", "Henry van Dyke，1907 年（維基）"),
                ("曲", "HYMN TO JOY（本站詩庫）；維基：旋律出自貝多芬第九交響曲終樂章"),
                ("狀態", "維基有專條，可核對")],
                ver=vf("詞與曲的來歷") + "：見 " + L_JOY + " 與 " + L_ODE + "。",
                note="維基說，這首詩是 1907 年的詞，配的是貝多芬第九交響曲終樂章的旋律；這是「現成旋律配新詞」的例子。"),
            dict(zh="我靈鎮靜", en="Be Still, My Soul", id="hymn_most_0165", rows=[
                ("題目", "Be Still, My Soul（本站詩庫題中文「我灵镇静」）"),
                ("曲", "FINLANDIA（本站詩庫）；維基：旋律出自 Sibelius 的 Finlandia"),
                ("維基說", "Finlandia 的聖詩段落也配基督教聖詩的詞，其中包括 Be Still, My Soul"),
                ("狀態", "這首詩暫無可核對的專條")],
                ver=vf("曲的來歷") + "：見 " + L_FIN + "；<span class=\"ev l3\">待查證</span> 詞的作者與寫作背景。",
                note="本站只列詩庫資料與維基 Finlandia 的說法；詞的作者與背景暫未核實，也不引全文。"),
        ],
        t41="站內兩首：旋律怎樣配詞",
        r41=[["快樂快樂，我們祟拜（0111）", "貝多芬的旋律，配 van Dyke 1907 年的詞", "維基：詞 1907 年；旋律出自第九交響曲終樂章", evc(1, [L_JOY, L_ODE])],
             ["我靈鎮靜（0165）", "Sibelius 的 Finlandia 旋律，配聖詩的詞；詞的背景待查", "維基 Finlandia；詞的背景待查", evc(1, [L_FIN])]],
        obs=[("旋律是整體，和聲是疊加。", "維基說，旋律是聽成一個整體的一串音；和聲是把不同的聲音結合起來。", "l1"),
             ("曲調可以換詞。", "維基說，Finlandia 的旋律也配基督教聖詩的詞；貝多芬的旋律也配 van Dyke 的詞。", "l1"),
             ("新歌連到新寫的曲調。", "把詩 96:1 連到新寫的曲調，是教學上的詮釋，不是維基的記載。", "l2")],
        l1="Melody、Harmony、Counterpoint、Voice leading、Four-part harmony、Hymn tune、Harmonization、Finlandia、Ode to Joy、Joyful, Joyful, We Adore Thee（英維基）；詩 96:1（和合本）。",
        l2="「新歌連到新寫的曲調」等教學說明；詩與寫作練習的對應。",
        l3="詩 0165 的詞作者與背景；各曲調的和聲細節；影片；教學的課時安排。",
        internal=[("A05-2-form-design.html", "A05.2 曲式設計（站內）"), ("A04-arranging-accompaniment.html", "A04 編曲與伴奏（站內）"),
                  ("A01-5-harmony.html", "A01.5 和聲（站內）"), ("../prisms/prism_04_music.html", "十五看法 · 04 音樂（站內）"),
                  ("../prisms/prism_05_tune.html", "十五看法 · 05 曲調（站內）"), ("../yt_library.html", "聖詩影音庫（站內）")],
        wiki=[("Melody", "Melody"), ("Harmony", "Harmony"), ("Counterpoint", "Counterpoint"), ("Voice leading", "Voice_leading"), ("Four-part harmony", "Four-part_harmony")],
        card_name="旋律與和聲檢視卡（可列印）",
        terms=["旋律 · Melody", "和聲 · Harmony", "對位 · Counterpoint", "聲部進行 · Voice leading", "四部和聲 · Four-part harmony", "聖詩曲調 · Hymn tune",
               "和聲化 · Harmonization", "樂句 · Phrase", "和弦 · Chord", "聲部 · Voice part"],
        bounds=["尚未有已核實的影片；請自行搜尋判斷。",
                "本頁只講基本概念，不是作曲課。",
                '<span class="pending">待核</span> 詩 0165 的詞作者與背景。'],
        f6=(("哼", "練習 A：哼旋律"), ("玩", "配對小遊戲"), ("說", "練習 B：討論"), ("備", "練習 C：備課")),
        ex=(("① 練習 A：哼旋律 · 5 分鐘 · 個人", "選一首你熟悉的詩，只哼旋律，再請人彈和弦；寫下你聽到「加了和聲之後」的一個不同。", "我的一句話……"),
            ("② 配對小遊戲：這句話說的是什麼？", "答案取自 3.2 與維基 Melody、Harmony、Counterpoint（第一層「可核對」）。"),
            ("③ 練習 B：小組討論 · 10 分鐘 · 小組", "同一個曲調配不同的詞，我們的會眾會有什麼感覺？（討論，沒有標準答案）", "我們的討論記錄……"),
            ("④ 練習 C：備課 · 20 分鐘 · 教者", "設計一個 15 分鐘活動：用〈快樂快樂，我們祟拜〉與〈我靈鎮靜〉，帶學員說說「曲調與詞可以分開嗎」。結尾說明：寫作要靠樂理與老師指導。"),
            '<a href="A05-2-form-design.html">打開 A05.2 曲式設計 →</a>',
            [("A05-2-form-design.html", "同區 · 下一科", "A05.2 曲式設計", "整首的形狀"),
             ("A04-arranging-accompaniment.html", "同區 · 前科", "A04 編曲與伴奏", "配和聲"),
             ("B02-2-text-tune-matching.html", "延伸", "B02.2 詞曲配合", "詞與曲相配")]),
        qa=[("旋律是什麼？", "聽成一個整體的一串音。"), ("對位是什麼？", "兩條以上同時進行、互相依靠又各自獨立的旋律線。"),
            ("四部和聲通常哪四個聲部？", "女高音、女低音、男高音、男低音。"), ("同一個曲調可以配不同的詞嗎？", "可以。")],
        pairs=[("聽成一個整體的一串音", "旋律"), ("把不同的聲音結合起來", "和聲"), ("兩線同時進行又各自獨立", "對位"),
               ("為四個聲部寫的音樂", "四部和聲"), ("Sibelius 的交響詩", "Finlandia")],
    )
    return mk(S)
