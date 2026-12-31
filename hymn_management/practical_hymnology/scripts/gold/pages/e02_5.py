# -*- coding: utf-8 -*-
from pagekit import *
from mini import mk

FILE = "E02-5-european-american-traditions.html"

L_GEN = W("英維基 Genevan Psalter", "Genevan_Psalter")
L_PSALTER = W("英維基 Psalter", "Psalter")
L_ANG = W("英維基 Anglican church music", "Anglican_church_music")
L_CM = W("英維基 Church music", "Church_music")
L_AG = W("英維基 Amazing Grace", "Amazing_Grace")
B_PS145 = bib("詩 145:4", "Psalm 145:4")


def build():
    S = dict(
        code="E02.5", door="LIFE", zh="歐美傳統", en="European & American Traditions", type="LIFE 歷史文化型", typezh="歷史文化型",
        lens="看法 07 歷史 · 09 教會", route="站內路線：教會歷史（待編號）",
        lead="我們今天唱的詩，很多來自歐洲與美洲。這一科只講五樣：詩篇歌集、日內瓦詩篇、英國聖公會音樂、教會音樂的歷史、美洲的詩；再用站內兩首詩，看看它們怎樣一代傳一代。",
        hook="我們唱「普天之下萬民萬族」的時候，本站詩庫標的曲名是 OLD HUNDREDTH；維基說，歸於 Louis Bourgeois 的曲調「Old 100th」（又稱 Doxology）出自日內瓦詩篇，在世界各地的詩本都找得到。",
        w1=("All people that on earth do dwell", "站內詩頁題為「普天之下萬民萬族」，曲名 OLD HUNDREDTH（本站詩庫）；英文首句為公有領域，只引首句。"),
        yt="Old+100th+Doxology+Genevan+Psalter+hymn", ytname="Old 100th (Doxology)",
        w3=("這代要對那代頌讚你的作為，也要傳揚你的大能。", "詩 145:4", B_PS145),
        w4=("The Genevan Psalter is a 1539 metrical psalter in French.",
            "日內瓦詩篇是 1539 年的法文韻文詩篇歌集。", L_GEN), w4name="日內瓦詩篇",
        nb=[("E02.1 華人教會與華人詩歌", "華人的詩", "E02-1-chinese-church-chinese-hymnody.html"), ("E02.2 亞洲教會", "亞洲的詩", "E02-2-asian-churches.html"),
            ("E02.3 非洲教會", "非洲的詩", "E02-3-african-churches.html"), ("E02.4 拉丁美洲教會", "拉丁美洲的詩", "E02-4-latin-american-churches.html"),
            ("E02.6 民族音樂學", "音樂與文化", "E02-6-ethnomusicology.html"), ("E01.3 音樂史", "音樂的歷史", "E01-3-music-history.html")],
        center="你在這裡 · 傳下來的詩", caption="歐美傳統在歷史門的文化區：旁邊是華人、亞洲、非洲、拉丁美洲的教會，也連到民族音樂學與音樂史。方塊都可以點。",
        intro=("<p><strong>歐美傳統（European &amp; American Traditions）</strong>這一科問的是：我們唱的詩，是從哪裡傳來的？維基說，日內瓦詩篇是 1539 年在加爾文監督下編的法文韻文詩篇歌集，"
               "其中一個曲調就是 Old 100th。本科只取五樣：<b>詩篇歌集、日內瓦詩篇、英國聖公會音樂、教會音樂的歷史、美洲的詩</b>。"
               "華人教會見 E02.1，民族音樂學見 E02.6。</p>"),
        three=[("為什麼要學", "我們唱的許多詩出自歐美；知道它們的來路，才分得出「傳來的」與「自己的」，也才懂得為什麼要有本土詩歌。"),
               ("學完你能做什麼", "能說出日內瓦詩篇是什麼；能說出 Old 100th 這個曲調的別名；能說出英國聖公會音樂的特色；能說出一首站內詩的作者。"),
               ("這科不做什麼", "不說歐美的詩比別處好；不寫完整的歐美教會音樂史；不替各教會的傳統定高下。")],
        who=[("小白", "先讀開場詩的第一行，想想這首詩是從哪裡傳到你的教會。"),
             ("教者", "用 4.1 的兩首詩，讓學員說說「這首詩是從哪裡來的」。"),
             ("學者", "想核對，請看第 5 段與英維基各條目。")],
        f2=(("問", "詩從哪裡來"), ("看", "歷史與歌集"), ("比", "不同的傳統"), ("想", "我們自己的詩")),
        warn="傳統不等於標準；各地教會有各自的詩歌與音樂，本頁只說歐美的一部分來路，不評高下。",
        t32="歐美傳統五件事", r32intro="下表取自英維基；<b>只取最基本的事實</b>，不是完整的歐美教會音樂史。",
        tree=[("歌集", ["詩篇歌集", "日內瓦詩篇"]), ("傳統", ["聖公會音樂", "教會音樂史"]), ("傳下來", ["Old 100th", "美洲的詩"])],
        r31=[
            ["詩篇歌集<div class=\"en-s\">Psalter</div>", "收錄詩篇的書；維基說，中世紀的詩篇歌集是富有信徒最常擁有的書", "詩 145:4", "—", evc(1, [L_PSALTER, B_PS145])],
            ["日內瓦詩篇<div class=\"en-s\">Genevan Psalter</div>", "1539 年在加爾文監督下編的法文韻文詩篇歌集", "—", "普天之下萬民萬族", evc(1, [L_GEN])],
            ["Old 100th<div class=\"en-s\">Old 100th</div>", "維基：歸於 Louis Bourgeois 的曲調，又稱「Doxology」，見於世界各地的詩本", "—", "普天之下萬民萬族", evc(1, [L_GEN])],
            ["聖公會音樂<div class=\"en-s\">Anglican church music</div>", "為聖公會崇拜而寫的音樂，多由詩班唱，可無伴奏或有管風琴", "—", "—", evc(1, [L_ANG])],
            ["傳下來<div class=\"en-s\">Handed on</div>", "詩篇說一代要對一代頌讚；詩一代傳一代，是詮釋的連結", "詩 145:4", "奇異恩典", evc(2, [B_PS145, L_AG], "詮釋")],
        ],
        r32=[
            ["日內瓦詩篇", "維基：1539 年在加爾文監督下編的法文韻文詩篇歌集，供日內瓦改革宗教會崇拜使用", "—", "—", evc(1, [L_GEN], "可核對")],
            ["編成的原因", "維基：改革前由少數人唱詩篇；加爾文認為全會眾都應參與，所以要編詩篇歌集", "—", "—", evc(1, [L_GEN], "可核對")],
            ["Old 100th", "維基：歸於 Louis Bourgeois 的旋律，被稱為「Old 100th」或「Doxology」，在世界各地的詩本都找得到", "—", "普天之下萬民萬族", evc(1, [L_GEN], "可核對")],
            ["聖公會音樂", "維基：為聖公會崇拜而寫，多由詩班唱；在英國、威爾斯、愛爾蘭、美國、加拿大、澳洲等聖公會中使用", "—", "—", evc(1, [L_ANG], "可核對")],
            ["〈奇異恩典〉", "維基：John Newton 的詞，1779 年出版於 Olney Hymns；最常配 New Britain 曲調（1835 年起）", "—", "奇異恩典", evc(1, [L_AG], "可核對")],
        ],
        bound_h="不作裁決：", bound_t="宗教改革後，各教會對唱詩篇與唱詩歌各有主張；維基只說有兩種不同的態度，本頁不替任何一方定論，也不評各教會的傳統。",
        cards=[
            dict(zh="普天之下萬民萬族", en="All People That on Earth Do Dwell", id="hymn_most_0001", rows=[
                ("曲", "OLD HUNDREDTH（本站詩庫）；維基稱此旋律歸於 Louis Bourgeois，又稱 Old 100th、Doxology"),
                ("出處", "維基：這旋律來自日內瓦詩篇，在世界各地的詩本都找得到"),
                ("詞", "英文首句為公有領域；詩的作者與寫作背景，這裡不列"),
                ("狀態", "這首詩本身暫無可核對的專條")],
                ver=vf("曲調的來歷") + "：見 " + L_GEN + "；<span class=\"ev l3\">待查證</span> 詞的作者與背景。",
                note="本站詩庫的曲名 OLD HUNDREDTH 與維基的 Old 100th 是否為同一曲調，請讀者看譜核對；本頁只引維基對曲調的說明。"),
            dict(zh="奇異恩典", en="Amazing Grace", id="hymn_most_0121", rows=[
                ("詞", "John Newton（維基：英國聖公會神職，1779 年出版於 Olney Hymns）"),
                ("曲", "維基：最常配 New Britain（1835 年起）；曾與 20 多個曲調相配"),
                ("傳開", "維基有專條，請見連結"),
                ("狀態", "本站只列維基的基本事實")],
                ver=vf("詩與曲的背景") + "：見 " + L_AG,
                note="這首詩在美洲的流傳與使用，本站只引維基條目；各地用法請見條目。"),
        ],
        t41="站內兩首：從歐洲傳下來的詩",
        r41=[["普天之下萬民萬族（0001）", "曲調出自日內瓦詩篇，傳遍各地詩本", "維基：Old 100th，歸於 Bourgeois", evc(1, [L_GEN])],
             ["奇異恩典（0121）", "英國聖公會神職的詞，配曲 New Britain", "維基：1779 年；1835 年起配 New Britain", evc(1, [L_AG])]],
        obs=[("詩篇歌集的原意是讓會眾唱。", "維基說加爾文認為全會眾都應參與敬拜，所以要編詩篇歌集。", "l1"),
             ("一個曲調可以走很遠。", "維基說 Old 100th 見於世界各地的詩本；這與開場詩的曲名相合（需看譜核對）。", "l1"),
             ("傳下來的同時，也要有自己的詩。", "把「傳統」連到本土詩歌（E02.1），是教學上的連結，不是維基的記載。", "l2")],
        l1="Genevan Psalter、Psalter、Anglican church music、Church music、Amazing Grace（英維基）；詩 145:4（和合本）。",
        l2="「傳下來也要有自己的詩」等教學說明；詩與歐美傳統的對應。",
        l3="《普天之下萬民萬族》詞的作者與背景；OLD HUNDREDTH 與 Old 100th 的對應；影片；教學的課時安排。",
        internal=[("E02-1-chinese-church-chinese-hymnody.html", "E02.1 華人教會與華人詩歌（站內）"), ("E01-3-music-history.html", "E01.3 音樂史（站內）"),
                  ("E02-6-ethnomusicology.html", "E02.6 民族音樂學（站內）"), ("../prisms/prism_07_history.html", "十五看法 · 07 歷史（站內）"),
                  ("../prisms/prism_09_church.html", "十五看法 · 09 教會（站內）"), ("../yt_library.html", "聖詩影音庫（站內）")],
        wiki=[("Genevan Psalter", "Genevan_Psalter"), ("Psalter", "Psalter"), ("Anglican church music", "Anglican_church_music"),
              ("Church music", "Church_music"), ("Amazing Grace", "Amazing_Grace")],
        card_name="詩的來路卡（可列印）",
        terms=["詩篇歌集 · Psalter", "日內瓦詩篇 · Genevan Psalter", "韻文詩篇 · Metrical psalm", "Old 100th · Doxology", "聖公會 · Anglican", "詩班 · Choir",
               "改革宗 · Reformed", "傳統 · Tradition", "曲調 · Tune", "本土化 · Indigenization"],
        bounds=["尚未有已核實的影片；請自行搜尋判斷。",
                "各教會對詩篇與詩歌的主張，本站不作裁決。",
                '<span class="pending">待核</span> 《普天之下萬民萬族》詞的作者與背景；曲名對應。'],
        f6=(("問", "練習 A：詩從哪裡來"), ("玩", "配對小遊戲"), ("說", "練習 B：討論"), ("備", "練習 C：備課")),
        ex=(("① 練習 A：詩從哪裡來 · 5 分鐘 · 個人", "選一首你教會常唱的詩，查它的作者與來歷（可用維基），寫一句話。", "我查到的……"),
            ("② 配對小遊戲：這句話說的是什麼？", "答案取自 3.2 與維基 Genevan Psalter、Anglican church music（第一層「可核對」）。"),
            ("③ 練習 B：小組討論 · 10 分鐘 · 小組", "從外地傳來的詩，在我們的教會裡有什麼好處，也有什麼要小心？（討論，沒有標準答案）", "我們的討論記錄……"),
            ("④ 練習 C：備課 · 20 分鐘 · 教者", "設計一個 15 分鐘活動：用詩 145:4 與 Old 100th，帶學員說說「一代傳一代」。結尾說明：各教會的傳統不同，本站不評高下。"),
            '<a href="E02-1-chinese-church-chinese-hymnody.html">打開 E02.1 華人教會與華人詩歌 →</a>',
            [("E02-6-ethnomusicology.html", "同門 · 下一科", "E02.6 民族音樂學", "音樂與文化"),
             ("E02-1-chinese-church-chinese-hymnody.html", "同門 · 前科", "E02.1 華人教會與華人詩歌", "華人的詩"),
             ("E01-3-music-history.html", "同門 · 延伸", "E01.3 音樂史", "音樂的歷史")]),
        qa=[("日內瓦詩篇是哪一年的詩篇歌集？", "1539 年。"), ("Old 100th 又叫什麼？", "Doxology。"),
            ("維基說日內瓦詩篇是在誰的監督下編成？", "加爾文。"), ("〈奇異恩典〉最常配哪個曲調？", "New Britain。")],
        pairs=[("日內瓦詩篇的年份", "1539"), ("Old 100th 的別名", "Doxology"), ("督導編日內瓦詩篇的人", "加爾文"),
               ("〈奇異恩典〉最常配的曲調", "New Britain"), ("維基歸屬於 Old 100th 的作曲者", "Louis Bourgeois")],
    )
    return mk(S)
