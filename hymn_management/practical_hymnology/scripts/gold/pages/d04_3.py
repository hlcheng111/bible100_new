# -*- coding: utf-8 -*-
from pagekit import *
from mini import mk

FILE = "D04-3-technology-digital-hymnody.html"

L_SHEET = W("英維基 Sheet music", "Sheet_music")
L_OMR = W("英維基 Optical music recognition", "Optical_music_recognition")
L_XML = W("英維基 MusicXML", "MusicXML")
L_HYMNARY = W("英維基 Hymnary.org", "Hymnary.org")
L_PD = W("英維基 Public domain", "Public_domain")
L_ABIDE = W("英維基 Abide with Me", "Abide_with_Me")
L_FRIEND = W("英維基 What a Friend We Have in Jesus", "What_a_Friend_We_Have_in_Jesus")
B_DAN124 = bib("但 12:4", "Daniel 12:4")


def build():
    S = dict(
        code="D04.3", door="WORSHIP", zh="科技與數碼聖詩", en="Technology & Digital Hymnody", type="WORSHIP 教會禮儀型", typezh="教會禮儀型",
        lens="看法 14 公共 · 15 創作", route="站內路線：福音與宣教（待編號）",
        lead="數位工具改變了找詩、讀譜、存譜的方式，但沒有改變唱詩的目的。這一科只講五樣：數位樂譜、樂譜識別、交換格式、詩歌資料庫、知識增長；再用站內兩首詩，看看老詩怎樣走進數位時代。",
        hook="我們唱「與主同住」的時候，維基說，這首詩是 1847 年作者在病重時寫成的，今天卻可以在網上查到。",
        w1=("Abide with me; fast falls the eventide", "站內詩頁題為「與主同住」，曲 EVENTIDE（本站詩庫）。Lyte 為十九世紀英國聖公會牧師，此句屬公有領域，只引首句。"),
        yt="digital+hymnal+music+notation+software+church", ytname="數位樂譜與聖詩資料庫",
        w3=("但以理啊，你要隱藏這話，封閉這書，直到末時。必有多人來往奔跑，知識就必增長。", "但 12:4", B_DAN124),
        w4=("MusicXML is an XML-based file format for representing Western musical notation.",
            "MusicXML 是用來表示西方記譜法的檔案格式。", L_XML), w4name="MusicXML",
        nb=[("D04.4 多媒體與網絡敬拜", "網絡敬拜", "D04-4-multimedia-online-worship.html"), ("D04.2 版權與授權", "授權", "D04-2-copyright-licensing.html"),
            ("D04.1 詩集與詩歌本編輯", "編輯", "D04-1-hymnal-editing.html"), ("D02.4 音響與舞台技術", "投影", "D02-4-sound-stage-technology.html"),
            ("D02.8 教會音樂行政", "樂譜庫", "D02-8-music-ministry-administration.html"), ("A01.1 讀譜", "讀譜", "A01-1-score-reading.html")],
        center="你在這裡 · 科技與數碼聖詩", caption="科技與數碼聖詩在教會門的出版區：旁邊是多媒體與網絡敬拜、版權與授權、詩集編輯，也連到音響、行政與讀譜。方塊都可以點。",
        intro=("<p><strong>科技與數碼聖詩（Technology & Digital Hymnody）</strong>這一科問的是：數位工具怎樣幫助我們找詩、讀譜、存譜？"
               "但 12:4 說：「必有多人來往奔跑，知識就必增長」。本科只取五樣：<b>數位樂譜、樂譜識別、交換格式、詩歌資料庫、知識增長</b>。版權見 D04.2，網絡敬拜見 D04.4。</p>"),
        three=[("為什麼要學", "數位工具讓找詩更快，也讓出錯更快；知道它們各自能做什麼、不能做什麼，才用得安心。"),
               ("學完你能做什麼", "能說出數位樂譜、樂譜識別與 MusicXML 的基本意思；能說出詩歌資料庫的用處；能說出公有領域的意思。"),
               ("這科不做什麼", "不推薦任何軟體；不評價任何 AI 工具；不替教會決定要用哪些數位工具。")],
        who=[("小白", "先試試在詩歌資料庫查一首你熟悉的詩。"),
             ("教者", "用 4.1 的兩首詩，讓學員說說「這首詩的來歷，我們怎樣在網上核對」。"),
             ("學者", "想核對，請看第 5 段與英維基各條目。")],
        f2=(("找", "找詩"), ("讀", "讀譜"), ("存", "存檔"), ("核", "核對來源")),
        warn="數位工具變化很快，本頁只列維基的基本事實與經文，不推薦任何軟體，也不評價任何 AI 工具；AI 檢索的準確度，請自行核對。",
        t32="科技與數碼聖詩五件事", r32intro="下表取自英維基與經文；<b>只取最基本的事實</b>，不是軟體教學。",
        tree=[("數位", ["樂譜", "識別"]), ("資料", ["格式", "資料庫"]), ("詩例", ["老詩", "新工具"])],
        r31=[
            ["數位樂譜<div class=\"en-s\">Sheet music</div>", "維基：1980 年代起，樂譜也可以在電腦螢幕上呈現，並有可以電子記譜、播放的軟體", "但 12:4", "與主同住", evc(1, [L_SHEET, B_DAN124])],
            ["樂譜識別<div class=\"en-s\">Optical music recognition</div>", "維基：研究怎樣讓電腦讀樂譜，產生可供機器使用的版本", "—", "—", evc(1, [L_OMR])],
            ["交換格式<div class=\"en-s\">MusicXML</div>", "維基：以 XML 為基礎的西方記譜檔案格式，開放、有完整文件，設計用於不同記譜軟體之間交換樂譜", "—", "—", evc(1, [L_XML])],
            ["詩歌資料庫<div class=\"en-s\">Hymnary.org</div>", "維基：線上的聖詩、作者與詩集資料庫；公有領域聖詩的全文可供查閱", "—", "—", evc(1, [L_HYMNARY])],
            ["知識增長", "但 12:4：必有多人來往奔跑，知識就必增長", "但 12:4", "—", evc(1, [B_DAN124])],
        ],
        r32=[
            ["公有領域<div class=\"en-s\">Public domain</div>", "維基：沒有專屬智慧財產權的作品，任何人無須許可即可合法使用", "—", "—", evc(1, [L_PD], "可核對")],
            ["旋律搜尋", "維基：Hymnary.org 的使用者可以輸入旋律的音符來搜尋", "—", "—", evc(1, [L_HYMNARY], "可核對")],
            ["「與主同住」的來歷", "維基：1847 年 Lyte 病重時寫成；最常配 W. H. Monk 的 Eventide", "—", "與主同住", evc(1, [L_ABIDE], "可核對")],
            ["「耶穌恩友」的來歷", "維基：Scriven 1855 年寫成的詩；曲為 Converse 於 1868 年所作", "—", "耶穌恩友", evc(1, [L_FRIEND], "可核對")],
            ["AI 智慧檢索的準確度", "用 AI 檢索聖詩資料的準確度，因工具而異；本頁沒有可核對的專條", "—", "—", evc(3, [], "待查證")],
        ],
        bound_h="界線：", bound_t="數位工具變化很快，本頁不推薦任何軟體；AI 智慧檢索的準確度暫無可核對的專條，標為待查證，請自行核對來源。",
        cards=[
            dict(zh="與主同住", en="Abide With Me", id="hymn_most_0095", rows=[
                ("題目", "Abide With Me（本站詩庫題中文「與主同住」）"),
                ("詞", "Henry Francis Lyte（1793–1847），英國聖公會牧師（維基）"),
                ("來歷", "維基：1847 年他因肺結核將要離世時寫成，是向神的禱告"),
                ("曲", "維基：最常配 William Henry Monk 的 Eventide；與本站詩庫一致")],
                ver=vf("來歷") + "：見 " + L_ABIDE + "。",
                note="維基說，這首詩的寫作年份有爭議（有說是 1820 年）；數位時代更需要核對來源，這是教學上的提醒。"),
            dict(zh="耶穌恩友", en="What a Friend We Have in Jesus", id="hymn_most_0138", rows=[
                ("題目", "What a Friend We Have in Jesus（本站詩庫題中文「耶穌恩友」）"),
                ("詞", "Joseph M. Scriven，1855 年寫成安慰母親的詩（維基）"),
                ("曲", "維基：Charles Crozat Converse，1868 年"),
                ("特色", "維基：有多種語言與不同歌詞的版本；詩最初匿名發表")],
                ver=vf("來歷") + "：見 " + L_FRIEND + "。",
                note="維基說，作者最初匿名發表，到 1880 年代才得到完整的署名；數位資料庫讓這類出處更容易被追查，這是教學上的詮釋。"),
        ],
        t41="站內兩首：老詩與數位時代",
        r41=[["與主同住（0095）", "老詩在網上可以查到來歷", "維基：1847 年；有年份爭議", evc(1, [L_ABIDE])],
             ["耶穌恩友（0138）", "詞、曲年份可以分別核對", "維基：1855 年詩；1868 年曲", evc(1, [L_FRIEND])]],
        obs=[("數位樂譜是新的載體。", "維基說，1980 年代起，樂譜也可以在螢幕上呈現。", "l1"),
             ("交換格式讓樂譜能互通。", "維基說，MusicXML 設計用於不同記譜軟體之間交換樂譜。", "l1"),
             ("老詩需要核對來源。", "從 0095 的年份爭議提醒我們，這是教學上的詮釋。", "l2")],
        l1="Sheet music、Optical music recognition、MusicXML、Hymnary.org、Public domain、Abide with Me、What a Friend We Have in Jesus（英維基）；但 12:4（和合本）。",
        l2="「老詩需要核對來源」等教學說明；詩與數位工具的對應。",
        l3="AI 智慧檢索的準確度；各軟體的功能比較；影片；各教會的數位化做法。",
        internal=[("D04-4-multimedia-online-worship.html", "D04.4 多媒體與網絡敬拜（站內）"), ("D04-2-copyright-licensing.html", "D04.2 版權與授權（站內）"),
                  ("D04-1-hymnal-editing.html", "D04.1 詩集與詩歌本編輯（站內）"), ("../prisms/prism_14_public.html", "十五看法 · 14 公共信仰（站內）"),
                  ("../prisms/prism_15_making.html", "十五看法 · 15 創作（站內）"), ("../yt_library.html", "聖詩影音庫（站內）")],
        wiki=[("Sheet music", "Sheet_music"), ("Optical music recognition", "Optical_music_recognition"), ("MusicXML", "MusicXML"), ("Hymnary.org", "Hymnary.org"), ("Public domain", "Public_domain"), ("Abide with Me", "Abide_with_Me"), ("What a Friend We Have in Jesus", "What_a_Friend_We_Have_in_Jesus")],
        card_name="數碼聖詩檢視卡（可列印）",
        terms=["數位樂譜 · Digital score", "樂譜識別 · OMR", "交換格式 · MusicXML", "資料庫 · Database", "公有領域 · Public domain", "檢索 · Search",
               "核對 · Verify", "來源 · Source", "存檔 · Archive", "格式 · Format"],
        bounds=["尚未有已核實的影片；請自行搜尋判斷。",
                "數位工具變化很快，本頁不推薦任何軟體。",
                '<span class="pending">待核</span> AI 智慧檢索的準確度。'],
        f6=(("想", "練習 A：回想"), ("玩", "配對小遊戲"), ("說", "練習 B：討論"), ("備", "練習 C：備課")),
        ex=(("① 練習 A：回想 · 5 分鐘 · 個人", "想一首你常唱的詩，試著在詩歌資料庫查它的作者與年份，寫下查到什麼。", "我的一句話……"),
            ("② 配對小遊戲：這句話說的是什麼？", "答案取自 3.2 與維基 Sheet music、MusicXML、Hymnary.org（第一層「可核對」）。"),
            ("③ 練習 B：小組討論 · 10 分鐘 · 小組", "當網上的資料彼此矛盾時，我們怎樣決定相信哪一個？（討論，沒有標準答案）", "我們的討論記錄……"),
            ("④ 練習 C：備課 · 20 分鐘 · 教者", "設計一個 15 分鐘活動：帶學員用資料庫核對兩首詩的作者與年份。結尾說明：AI 檢索的結果也要核對。"),
            '<a href="D04-4-multimedia-online-worship.html">打開 D04.4 多媒體與網絡敬拜 →</a>',
            [("D04-4-multimedia-online-worship.html", "同區 · 下一科", "D04.4 多媒體與網絡敬拜", "網絡"),
             ("D04-2-copyright-licensing.html", "同區 · 前科", "D04.2 版權與授權", "授權"),
             ("D02-8-music-ministry-administration.html", "延伸", "D02.8 教會音樂行政", "樂譜庫")]),
        qa=[("MusicXML 是什麼？", "表示西方記譜法的檔案格式。"), ("Hymnary.org 是什麼？", "線上的聖詩資料庫。"),
            ("公有領域是什麼？", "沒有專屬權利、無須許可即可使用的作品。"), ("本頁推薦軟體嗎？", "不推薦。")],
        pairs=[("讀樂譜的電腦研究", "樂譜識別"), ("交換樂譜的格式", "MusicXML"), ("線上聖詩資料庫", "Hymnary.org"),
               ("無專屬權利的作品", "公有領域"), ("知識就必增長", "但 12:4")],
    )
    return mk(S)
