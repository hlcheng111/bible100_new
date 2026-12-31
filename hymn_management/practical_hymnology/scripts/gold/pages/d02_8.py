# -*- coding: utf-8 -*-
from pagekit import *
from mini import mk

FILE = "D02-8-music-ministry-administration.html"

L_LIB = W("英維基 Music library", "Music_library")
L_BUD = W("英維基 Budget", "Budget")
L_CCLI = W("英維基 Christian Copyright Licensing International", "Christian_Copyright_Licensing_International")
L_PD = W("英維基 Public domain", "Public_domain")
L_HYMNAL = W("英維基 Hymnal", "Hymnal")
L_STEW = W("英維基 Stewardship (theology)", "Stewardship_(theology)")
L_DOX = W("英維基 Doxology", "Doxology")
L_KEN = W("英維基 Thomas Ken", "Thomas_Ken")
L_CTF = W("英維基 Come Thou Fount of Every Blessing", "Come_Thou_Fount_of_Every_Blessing")
B_1COR1440 = bib("林前 14:40", "1 Corinthians 14:40")


def build():
    S = dict(
        code="D02.8", door="WORSHIP", zh="教會音樂行政", en="Music Ministry Administration", type="WORSHIP 教會禮儀型", typezh="教會禮儀型",
        lens="看法 09 教會 · 15 創作", route="站內路線：福音與宣教（待編號）",
        lead="聖樂事奉的背後，有許多看不見的行政：樂譜、預算、授權、記錄。這一科只講五樣：樂譜庫、預算、授權、公有領域、按著次序；再用站內兩首詩，看看詩歌本身與行政的關係。",
        hook="我們唱「頌讚三一神」的時候，維基說，作者 Thomas Ken 雖然寫過許多詩，最為人所知的，就是這一首。",
        w1=("Praise God, from whom all blessings flow", "站內詩頁題為「頌讚三一神」，曲 NEW DOXOLOGY（本站詩庫）。Ken 為十七世紀英國主教，此句屬公有領域，只引首句。"),
        yt="church+music+ministry+administration+copyright+library", ytname="教會音樂事工的行政",
        w3=("凡事都要規規矩矩地按著次序行。", "林前 14:40", B_1COR1440),
        w4=("A music library contains music-related materials for patron use.",
            "音樂圖書館收藏與音樂相關的資料，供使用者使用。", L_LIB), w4name="音樂圖書館",
        nb=[("D02.7 團隊合作", "與團隊配合", "D02-7-teamwork.html"), ("D02.9 會眾音樂教育", "教育", "D02-9-congregational-music-education.html"),
            ("D04.1 詩集與詩歌本編輯", "聖詩本", "D04-1-hymnal-editing.html"), ("D04.2 版權與授權", "版權與授權", "D04-2-copyright-licensing.html"),
            ("D02.6 領袖培訓", "培育", "D02-6-leadership-training.html"), ("D01.3 詩歌選擇", "選詩", "D01-3-song-selection.html")],
        center="你在這裡 · 教會音樂行政", caption="教會音樂行政在教會門的事奉區：旁邊是團隊合作、會眾音樂教育、領袖培訓，也連到聖詩本編輯、版權與選詩。方塊都可以點。",
        intro=("<p><strong>教會音樂行政（Music Ministry Administration）</strong>這一科問的是：聖樂事奉怎樣有秩序地運作？"
               "林前 14:40 說：「凡事都要規規矩矩地按著次序行」。本科只取五樣：<b>樂譜庫、預算、授權、公有領域、按著次序</b>。聖詩本編輯見 D04.1，版權見 D04.2。</p>"),
        three=[("為什麼要學", "行政做得好，事奉的人才能專心事奉；樂譜找不到、授權不清楚，會拖累整個團隊。"),
               ("學完你能做什麼", "能說出樂譜庫與預算各是什麼；能說出公有領域的意思；能列出一份簡單的行政清單。"),
               ("這科不做什麼", "不提供法律意見；不替任何教會定預算金額；不推薦任何授權公司。")],
        who=[("小白", "先想一首你常唱的詩，問問自己：這首詩的樂譜放在哪裡？"),
             ("教者", "用 4.1 的兩首詩，讓學員說說「這首詩的歌詞與曲，各自的來源是什麼」。"),
             ("學者", "想核對，請看第 5 段與英維基各條目。")],
        f2=(("存", "存樂譜"), ("算", "算預算"), ("問", "問授權"), ("記", "留記錄")),
        warn="授權與財務的規定，各國、各教會不同；本頁只列維基的基本事實與經文，不是法律或財務意見，也不推薦任何授權公司。",
        t32="教會音樂行政五件事", r32intro="下表取自英維基與經文；<b>只取最基本的事實</b>，不是行政手冊。",
        tree=[("行政", ["樂譜庫", "預算"]), ("授權", ["授權", "公有領域"]), ("詩例", ["作者", "來源"])],
        r31=[
            ["樂譜庫<div class=\"en-s\">Music library</div>", "維基：收藏音樂相關資料，包括印刷樂譜、數位樂譜與錄音", "—", "頌讚三一神", evc(1, [L_LIB])],
            ["預算<div class=\"en-s\">Budget</div>", "維基：為一段時間所做的計算計劃，通常是財務上的", "—", "—", evc(1, [L_BUD])],
            ["授權<div class=\"en-s\">Licensing</div>", "維基：CCLI 是 1988 年在美國成立的公司，提供詩歌與資源在基督教崇拜使用的版權授權", "—", "—", evc(1, [L_CCLI])],
            ["公有領域<div class=\"en-s\">Public domain</div>", "維基：沒有專屬智慧財產權的作品，任何人無須許可即可合法使用", "—", "—", evc(1, [L_PD])],
            ["按著次序", "林前 14:40：凡事都要規規矩矩地按著次序行", "林前 14:40", "—", evc(1, [B_1COR1440])],
        ],
        r32=[
            ["聖詩本<div class=\"en-s\">Hymnal</div>", "維基：聖詩的集子，通常是書，用於會眾詩歌", "—", "—", evc(1, [L_HYMNAL], "可核對")],
            ["管家<div class=\"en-s\">Stewardship</div>", "維基：人對所託付的資源有責任；在宗教機構中常指財務等資源的管理", "—", "—", evc(1, [L_STEW], "可核對")],
            ["頌榮詩<div class=\"en-s\">Doxology</div>", "維基：向神讚美的短詩，常加在詩篇與聖詩之後", "—", "頌讚三一神", evc(1, [L_DOX], "可核對")],
            ["Thomas Ken", "維基：他寫過許多詩，最為人所知的是 Praise God from whom all blessings flow", "—", "頌讚三一神", evc(1, [L_KEN], "可核對")],
            ["事工預算的金額與分配", "各教會的預算金額與分配比例各不相同；本頁沒有可核對的專條", "—", "—", evc(3, [], "待查證")],
        ],
        bound_h="界線：", bound_t="各國、各教會的授權與財務規定不同，本頁不提供法律或財務意見；預算的金額與分配暫無可核對的專條，標為待查證。",
        cards=[
            dict(zh="頌讚三一神", en="Praise God, from Whom All Blessings Flow", id="hymn_most_0146", rows=[
                ("題目", "Praise God, from Whom All Blessings Flow（本站詩庫題中文「頌讚三一神」）"),
                ("詞", "Thomas Ken（1637–1711），英國聖公會主教（維基）"),
                ("特色", "維基：頌榮詩是向神讚美的短詩；Ken 最為人所知的就是這一首"),
                ("曲", "NEW DOXOLOGY（本站詩庫）；維基說 Old Hundredth 也常配這首詩")],
                ver=vf("作者與體裁") + "：見 " + L_KEN + "、" + L_DOX + "。",
                note="維基沒有這首詩單獨的條目；以上來自作者與「頌榮」兩個條目。"),
            dict(zh="萬福源頭", en="Come, Thou Fount of Every Blessing", id="hymn_most_0100", rows=[
                ("題目", "Come, Thou Fount of Every Blessing（本站詩庫題中文「萬福源頭」）"),
                ("詞", "Robert Robinson，1757 年二十二歲時寫成（維基）"),
                ("曲", "NETTLETON；維基說這個曲調最早見於 1813 年的詩歌集"),
                ("狀態", "維基有專條，可核對")],
                ver=vf("來歷") + "：見 " + L_CTF + "。",
                note="維基說，作者後來離開信仰，一位年輕女子用這首詩勸他回轉；歌詞與曲調的出處不同，是行政上要分開記錄的。"),
        ],
        t41="站內兩首：作者、曲調與出處",
        r41=[["頌讚三一神（0146）", "頌榮詩；作者最有名的詩", "維基：作者與體裁條目", evc(1, [L_KEN, L_DOX])],
             ["萬福源頭（0100）", "詞與曲各有出處", "維基：1757 年；曲調 1813 年", evc(1, [L_CTF])]],
        obs=[("樂譜庫是收藏。", "維基說，音樂圖書館收藏音樂相關資料，包括數位樂譜與錄音。", "l1"),
             ("公有領域是無專屬權利。", "維基說，沒有專屬權利的作品，任何人無須許可即可使用。", "l1"),
             ("詞與曲要分開記錄。", "從 0100 的詞曲出處不同提醒我們，這是教學上的詮釋。", "l2")],
        l1="Music library、Budget、CCLI、Public domain、Hymnal、Stewardship (theology)、Doxology、Thomas Ken、Come Thou Fount of Every Blessing（英維基）；林前 14:40（和合本）。",
        l2="「詞與曲要分開記錄」等教學說明；詩與行政的對應。",
        l3="事工預算的金額與分配；各國授權細則；影片；各教會的行政流程。",
        internal=[("D02-7-teamwork.html", "D02.7 團隊合作（站內）"), ("D04-2-copyright-licensing.html", "D04.2 版權與授權（站內）"),
                  ("D04-1-hymnal-editing.html", "D04.1 詩集與詩歌本編輯（站內）"), ("../prisms/prism_09_church.html", "十五看法 · 09 教會（站內）"),
                  ("../prisms/prism_15_making.html", "十五看法 · 15 創作（站內）"), ("../yt_library.html", "聖詩影音庫（站內）")],
        wiki=[("Music library", "Music_library"), ("Budget", "Budget"), ("CCLI", "Christian_Copyright_Licensing_International"), ("Public domain", "Public_domain"), ("Hymnal", "Hymnal"), ("Stewardship (theology)", "Stewardship_(theology)"), ("Doxology", "Doxology"), ("Thomas Ken", "Thomas_Ken")],
        card_name="教會音樂行政檢視卡（可列印）",
        terms=["行政 · Administration", "樂譜庫 · Music library", "預算 · Budget", "授權 · Licensing", "公有領域 · Public domain", "聖詩本 · Hymnal",
               "管家 · Stewardship", "次序 · Order", "記錄 · Record", "清單 · Checklist"],
        bounds=["尚未有已核實的影片；請自行搜尋判斷。",
                "授權與財務規定各國不同，本頁不提供法律或財務意見。",
                '<span class="pending">待核</span> 事工預算的金額與分配。'],
        f6=(("想", "練習 A：回想"), ("玩", "配對小遊戲"), ("說", "練習 B：討論"), ("備", "練習 C：備課")),
        ex=(("① 練習 A：回想 · 5 分鐘 · 個人", "想一首你常唱的詩，寫下它的詞、曲各自的作者與來源（不確定就寫「待查」）。", "我的一句話……"),
            ("② 配對小遊戲：這句話說的是什麼？", "答案取自 3.2 與維基 Music library、Public domain、Hymnal（第一層「可核對」）。"),
            ("③ 練習 B：小組討論 · 10 分鐘 · 小組", "我們的樂譜怎樣存放？新同工能不能在十分鐘內找到需要的樂譜？（討論，沒有標準答案）", "我們的討論記錄……"),
            ("④ 練習 C：備課 · 20 分鐘 · 教者", "設計一個 15 分鐘活動：帶學員列出一份「事奉前的行政清單」。結尾說明：授權與財務規定各國不同。"),
            '<a href="D04-2-copyright-licensing.html">打開 D04.2 版權與授權 →</a>',
            [("D02-9-congregational-music-education.html", "同區 · 下一科", "D02.9 會眾音樂教育", "教育"),
             ("D02-7-teamwork.html", "同區 · 前科", "D02.7 團隊合作", "配搭"),
             ("D04-2-copyright-licensing.html", "延伸", "D04.2 版權與授權", "授權")]),
        qa=[("公有領域是什麼？", "沒有專屬權利的作品，任何人無須許可即可使用。"), ("林前 14:40 說什麼？", "凡事都要規規矩矩地按著次序行。"),
            ("0146 的作者是誰？", "Thomas Ken。"), ("本頁提供法律意見嗎？", "不提供。")],
        pairs=[("收藏音樂相關資料", "樂譜庫"), ("為一段時間做的計算計劃", "預算"), ("無專屬權利的作品", "公有領域"),
               ("聖詩的集子", "聖詩本"), ("按著次序行", "林前 14:40")],
    )
    return mk(S)
