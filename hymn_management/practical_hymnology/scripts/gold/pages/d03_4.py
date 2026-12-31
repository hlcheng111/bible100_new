# -*- coding: utf-8 -*-
from pagekit import *
from mini import mk

FILE = "D03-4-missiology.html"

L_MISS = W("英維基 Missiology", "Missiology")
L_GC = W("英維基 Great Commission", "Great_Commission")
L_LHC = W("英維基 Lift High the Cross", "Lift_High_the_Cross")
L_SUS = W("英維基 Stand Up, Stand Up for Jesus", "Stand_Up,_Stand_Up_for_Jesus")
L_HIST = W("英維基 History of Christian missions", "History_of_Christian_missions")
B_ACTS1 = bib("徒 1:8", "Acts 1:8")
B_MT28 = bib("太 28:19", "Matthew 28:19")


def build():
    S = dict(
        code="D03.4", door="WORSHIP", zh="宣教學", en="Missiology", type="WORSHIP 教會禮儀型", typezh="教會禮儀型",
        lens="看法 10 宣教 · 01 經文", route="站內路線：福音與宣教（待編號）",
        lead="教會為什麼要出去？這一科只講五樣：宣教學、大使命、宣教的歷史、宣教與詩歌、背後的人；再用站內兩首詩，看看詩歌怎樣帶著人出發。",
        hook="我們唱「高舉十架」的時候，唱的是 George Kitchin 1887 年的詩；維基說，他是為英國聖公會的「福音傳播會」而寫。",
        w1=("Lift high the cross, the love of Christ proclaim", "站內詩頁題為「高舉十架」（本站詩庫）；首句為公有領域的英文詩句，只引首句，不引全文。"),
        yt="Lift+High+the+Cross+Crucifer+hymn", ytname="Lift High the Cross",
        w3=("但聖靈降臨在你們身上，你們就必得著能力，並要在耶路撒冷、猶太全地，和撒瑪利亞，直到地極，作我的見證。", "徒 1:8", B_ACTS1),
        w4=("Missiology is the academic study of the Christian mission history and methodology.",
            "宣教學是對基督教宣教歷史與方法的學術研究。", L_MISS), w4name="宣教學",
        nb=[("D03.1 福音詩歌", "詩歌與福音", "D03-1-gospel-songs.html"), ("D03.2 見證", "個人的見證", "D03-2-testimony.html"),
            ("D03.3 佈道與音樂佈道", "用音樂佈道", "D03-3-evangelism-music-evangelism.html"), ("D03.5 跨文化宣教", "走進別的文化", "D03-5-cross-cultural-mission.html"),
            ("D03.6 本土詩歌與翻譯", "詩歌在地化", "D03-6-indigenous-hymnody-translation.html"), ("E01.4 宣教史", "宣教走過的路", "E01-4-mission-history.html")],
        center="你在這裡 · 差遣與出發", caption="宣教學在教會門的福音宣教區：旁邊是福音詩歌、見證、佈道、跨文化宣教與本土詩歌，也連到歷史門的宣教史。方塊都可以點。",
        intro=("<p><strong>宣教學（Missiology）</strong>這一科問的是：教會的宣教怎樣被研究？維基說，宣教學是對基督教宣教歷史與方法的學術研究，約在 19 世紀成為一門學科；"
               "大使命指復活的耶穌吩咐門徒向萬民傳福音。本科只取五樣：<b>宣教學、大使命、宣教的歷史、宣教與詩歌、背後的人</b>。"
               "宣教史見 E01.4，跨文化宣教見 D03.5。</p>"),
        three=[("為什麼要學", "宣教詩常在差遣禮與宣教主日唱；知道宣教學的基本意思，才聽得出詩裡的「出去」是什麼。"),
               ("學完你能做什麼", "能說出宣教學是什麼；能說出大使命出自哪裡；能說出一首站內宣教詩的來歷；知道各教會的宣教觀可以不同。"),
               ("這科不做什麼", "不教宣教策略；不評論各差會；不討論宣教的歷史對錯（見 E01.4）。")],
        who=[("小白", "先讀開場詩的第一行，想想「高舉十架」是在做什麼。"),
             ("教者", "用 4.1 的兩首詩，讓學員說說「詩怎樣鼓勵人出去」。"),
             ("學者", "想核對，請看第 5 段與英維基各條目。")],
        f2=(("讀", "讀大使命"), ("問", "為何出去"), ("看", "歷史與方法"), ("唱", "宣教的詩")),
        warn="宣教的做法與歷史評價很複雜；本頁只列維基的基本說明，不作評價。請以所屬教會與差會為準。",
        t32="宣教學五詞", r32intro="下表取自英維基；<b>只取最基本的意思</b>，不是完整的宣教學。",
        tree=[("宣教", ["大使命", "見證"]), ("學問", ["宣教學", "宣教史"]), ("詩歌", ["出發", "站立"])],
        r31=[
            ["宣教學<div class=\"en-s\">Missiology</div>", "對基督教宣教歷史與方法的學術研究；約 19 世紀成為學科", "徒 1:8", "高舉十架", evc(1, [L_MISS, B_ACTS1])],
            ["大使命<div class=\"en-s\">Great Commission</div>", "復活的耶穌吩咐門徒向萬國傳福音；出自太 28:16–20", "太 28:19", "—", evc(1, [L_GC, B_MT28])],
            ["宣教史<div class=\"en-s\">History of missions</div>", "宣教的歷史", "—", "—", evc(1, [L_HIST])],
            ["宣教與詩歌<div class=\"en-s\">Mission &amp; hymns</div>", "維基：〈高舉十架〉為福音傳播會而寫", "—", "高舉十架", evc(1, [L_LHC])],
            ["背後的人<div class=\"en-s\">The people</div>", "維基：〈興起為耶穌〉據 Dudley Tyng 的臨終話而寫", "—", "兴起为耶稣", evc(1, [L_SUS])],
        ],
        r32=[
            ["宣教學", "維基：對基督教宣教歷史與方法的學術研究；是跨學科的探究，約 19 世紀成為學科", "徒 1:8", "—", evc(1, [L_MISS, B_ACTS1], "可核對")],
            ["焦點的轉變", "維基：宣教學歷史上關注歐美的新舊教向各洲的宣教；今日西方基督徒減少，南半球福音派與五旬節派興起", "—", "—", evc(1, [L_MISS], "可核對")],
            ["大使命", "維基：復活的耶穌吩咐門徒向萬國傳福音，並奉父、子、聖靈的名施洗；出自太 28:16–20", "太 28:19", "—", evc(1, [L_GC, B_MT28], "可核對")],
            ["〈高舉十架〉", "維基：Kitchin 於 1887 年為福音傳播會而寫，1916 年由 Newbolt 修訂；常在大齋期或遊行時唱", "—", "高舉十架", evc(1, [L_LHC], "可核對")],
            ["〈興起為耶穌〉", "維基：Duffield 於 1858 年據 Dudley Atkins Tyng 的臨終話而寫", "—", "兴起为耶稣", evc(1, [L_SUS], "可核對")],
        ],
        bound_h="界線：", bound_t="本表不教宣教策略，也不評價歷史上的差會；詩與宣教的連結屬第二層詮釋。",
        cards=[
            dict(zh="高舉十架", en="Lift High the Cross", id="hymn_most_0065", rows=[
                ("詞", "George Kitchin，1887 年；1916 年由 Michael R. Newbolt 修訂（維基）"),
                ("緣起", "維基：Kitchin 時任溫徹斯特教長，為福音傳播會而寫；被視為節日詩，首次在溫徹斯特座堂唱"),
                ("曲", "維基：1916 年起配 Crucifer（Sydney Nicholson）"),
                ("用途", "維基：常在大齋期或聖週唱，也用作遊行詩")],
                ver=vf("詩的歷史") + "：見 " + L_LHC,
                note="維基說有人認為詩受君士坦丁大帝見十字架的故事啟發；這只是推測，本站不採為事實。"),
            dict(zh="兴起为耶稣", en="Stand Up, Stand Up for Jesus", id="hymn_most_0156", rows=[
                ("詞", "George Duffield Jr.，1858 年（維基）；長老會牧師"),
                ("緣起", "維基：據 Dudley Atkins Tyng 的臨終話「要為耶穌站立」而寫"),
                ("曲", "維基：傳統曲調 Webb（George James Webb），取自 Schubert〈Die Forelle〉的旋律"),
                ("背景", "維基：Tyng 因反對奴隸制而離開原來的聖公會團體")],
                ver=vf("詩的歷史") + "：見 " + L_SUS,
                note="維基說曲調 Webb 取自 Schubert 的旋律；詩的內容與宣教的關係是本站詮釋。"),
        ],
        t41="站內兩首：差遣與站立的詩",
        r41=[["高舉十架（0065）", "為福音傳播會而寫；常作遊行詩", "維基：1887 年；Newbolt 1916 年修訂", evc(1, [L_LHC])],
             ["兴起为耶稣（0156）", "據一位年輕牧師的臨終話而寫", "維基：1858 年；曲取自 Schubert", evc(1, [L_SUS])]],
        obs=[("詩常為特定的場合而寫。", "維基說〈高舉十架〉為福音傳播會而寫，〈興起為耶穌〉據臨終話而寫。", "l1"),
             ("宣教學是學問，不只是熱心。", "維基說宣教學是跨學科的探究，使用神學、歷史與社會科學方法。", "l1"),
             ("宣教詩是在「出去」之前唱的。", "把這兩首詩連到大使命（太 28:19），是教學上的連結，不是維基的記載。", "l2")],
        l1="Missiology、Great Commission、History of Christian missions、Lift High the Cross、Stand Up, Stand Up for Jesus（英維基）；徒 1:8、太 28:19（和合本）。",
        l2="「宣教詩是出去之前唱的」等教學說明；詩與宣教的對應。",
        l3="各差會與宣教方法的評價；兩首詩各詩本的詩文差異；影片；教學的課時安排。",
        internal=[("D03-1-gospel-songs.html", "D03.1 福音詩歌（站內）"), ("D03-5-cross-cultural-mission.html", "D03.5 跨文化宣教（站內）"),
                  ("E01-4-mission-history.html", "E01.4 宣教史（站內）"), ("../prisms/prism_10_mission.html", "十五看法 · 10 宣教（站內）"),
                  ("../prisms/prism_01_scripture.html", "十五看法 · 01 經文（站內）"), ("../yt_library.html", "聖詩影音庫（站內）")],
        wiki=[("Missiology", "Missiology"), ("Great Commission", "Great_Commission"), ("History of Christian missions", "History_of_Christian_missions"),
              ("Lift High the Cross", "Lift_High_the_Cross"), ("Stand Up, Stand Up for Jesus", "Stand_Up,_Stand_Up_for_Jesus")],
        card_name="宣教詩對照卡（可列印）",
        terms=["宣教學 · Missiology", "大使命 · Great Commission", "宣教 · Mission", "差會 · Mission society", "見證 · Witness", "福音 · Gospel",
               "遊行詩 · Processional hymn", "跨文化 · Cross-cultural", "本色化 · Indigenization", "差遣 · Sending"],
        bounds=["尚未有已核實的影片；請自行搜尋判斷。",
                "各差會與宣教方法的評價，本站不作判斷。",
                '<span class="pending">待核</span> 兩首詩各詩本的詩文差異；與宣教關係的實際用法。'],
        f6=(("讀", "練習 A：讀大使命"), ("玩", "配對小遊戲"), ("說", "練習 B：討論"), ("備", "練習 C：備課")),
        ex=(("① 練習 A：讀大使命 · 5 分鐘 · 個人", "讀徒 1:8 與太 28:19，寫下「出去」在兩處經文裡各指什麼，再說說《高舉十架》的哪一句與它最近。", "我的想法……"),
            ("② 配對小遊戲：這句話說的是什麼？", "答案取自 3.2 與維基 Missiology、Great Commission（第一層「可核對」）。"),
            ("③ 練習 B：小組討論 · 10 分鐘 · 小組", "宣教詩應在差遣禮上唱，還是平時也唱？為什麼？（討論，沒有標準答案）", "我們的討論記錄……"),
            ("④ 練習 C：備課 · 20 分鐘 · 教者", "設計一個 15 分鐘活動：用《高舉十架》與徒 1:8，帶學員說說「差遣」。結尾說明：各教會與差會的做法不同，請以所屬教會為準。"),
            '<a href="E01-4-mission-history.html">打開 E01.4 宣教史 →</a>',
            [("D03-5-cross-cultural-mission.html", "同門 · 下一科", "D03.5 跨文化宣教", "走進別的文化"),
             ("E01-4-mission-history.html", "跨門 · 歷史", "E01.4 宣教史", "宣教走過的路"),
             ("D03-6-indigenous-hymnody-translation.html", "同門 · 延伸", "D03.6 本土詩歌與翻譯", "詩歌在地化")]),
        qa=[("維基說宣教學是什麼？", "對基督教宣教歷史與方法的學術研究。"), ("大使命出自哪一段經文？", "太 28:16–20。"),
            ("〈高舉十架〉是哪一年寫的？", "1887 年。"), ("〈興起為耶穌〉據誰的臨終話而寫？", "Dudley Atkins Tyng。")],
        pairs=[("對基督教宣教歷史與方法的學術研究", "宣教學"), ("大使命出自太", "28:16–20"), ("〈高舉十架〉的寫作年份", "1887"),
               ("〈興起為耶穌〉的作詞者", "George Duffield Jr."), ("〈高舉十架〉維基稱它是為哪個團體而寫", "福音傳播會")],
    )
    return mk(S)
