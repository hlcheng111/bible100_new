# -*- coding: utf-8 -*-
from pagekit import *
from mini import mk

FILE = "E01-6-hymns-as-historical-sources.html"

L_PRIM = W("英維基 Primary source", "Primary_source")
L_FORT = W("英維基 A Mighty Fortress Is Our God", "A_Mighty_Fortress_Is_Our_God")
L_WELL = W("英維基 It Is Well with My Soul", "It_Is_Well_with_My_Soul")
L_HYMNAL = W("英維基 Hymnal", "Hymnal")
B_DEUT31 = bib("申 31:19", "Deuteronomy 31:19")


def build():
    S = dict(
        code="E01.6", door="LIFE", zh="詩歌作為史料", en="Hymns as Historical Sources", type="LIFE 歷史文化型", typezh="歷史文化型",
        lens="看法 07 歷史 · 09 教會", route="站內路線：教會歷史（待編號）",
        lead="一首老詩，也是一份歷史的記錄。這一科只講五樣：原始資料、次要資料、聖詩集作證據、多種起源說、歌作見證；再用站內兩首詩，看看詩歌怎樣被當作史料來讀。",
        hook="我們唱「上主是我堅固堡壘」的時候，維基說，這首詩被稱為「宗教改革的戰歌」；Luther 在 1527 至 1529 年間寫了詞，也作了曲。",
        w1=("Ein feste Burg ist unser Gott", "站內詩頁題為「上主是我堅固堡壘」（本站詩庫）。只引德文首句，不引全文。"),
        yt="Ein+feste+Burg+ist+unser+Gott+Luther+hymn", ytname="Ein feste Burg ist unser Gott",
        w3=("現在你要寫一篇歌，教導以色列人，傳給他們，使這歌見證他們的不是；", "申 31:19", B_DEUT31),
        w4=("In the study of history as an academic discipline, a primary source (also called an original source) is an artifact, document, diary, manuscript, autobiography, recording, or any other source of information that was created at the time under study.",
            "在歷史學裡，原始資料是在所研究的時期創作出來的文物、文件、日記、手稿、自傳、錄音或任何其他資訊來源。", L_PRIM), w4name="原始資料",
        nb=[("E01.1 教會歷史", "教會的歷史", "E01-1-church-history.html"), ("E01.3 音樂歷史", "音樂的歷史", "E01-3-music-history.html"),
            ("E01.4 宣教歷史", "宣教的歷史", "E01-4-mission-history.html"), ("E01.5 社會歷史", "社會的歷史", "E01-5-social-history.html"),
            ("D04.1 聖詩編輯", "聖詩集怎樣編", "D04-1-hymnal-editing.html"), ("E01.2 世界歷史", "世界的歷史", "E01-2-world-history.html")],
        center="你在這裡 · 讀老詩的歷史", caption="詩歌作為史料在人生門的歷史區：旁邊是教會歷史、音樂歷史、宣教歷史與社會歷史，也連到聖詩編輯與世界歷史。方塊都可以點。",
        intro=("<p><strong>詩歌作為史料（Hymns as Historical Sources）</strong>這一科問的是：一首老詩可以告訴我們什麼歷史？維基說，原始資料是在所研究時期創作的資料；"
               "申 31:19 說：「現在你要寫一篇歌，教導以色列人」。本科只取五樣：<b>原始資料、次要資料、聖詩集作證據、多種起源說、歌作見證</b>。教會歷史見 E01.1，聖詩編輯見 D04.1。</p>"),
        three=[("為什麼要學", "很多聖詩背後有動人的故事；知道哪些是可核對的史料，哪些只是流傳的說法，才不會把傳說當歷史。"),
               ("學完你能做什麼", "能說出原始資料與次要資料的分別；能說出聖詩集怎樣成為證據；能說出一首詩可以有多種起源說；能分辨「可核對」與「流傳」。"),
               ("這科不做什麼", "不替歷史爭議定論；不教歷史研究方法的細節；不評論任何一種起源說的對錯。")],
        who=[("小白", "先讀開場詩的故事，問自己：這個說法的出處是什麼？"),
             ("教者", "用 4.1 的兩首詩，讓學員說說「哪些部分有出處，哪些只是流傳」。"),
             ("學者", "想核對，請看第 5 段與英維基各條目。")],
        f2=(("問", "問出處"), ("查", "查原始資料"), ("比", "比較說法"), ("記", "記下來源")),
        warn="一首詩的背景故事不一定可靠；本頁只列維基的基本事實，不替歷史爭議定論，也不評論任何一種起源說的對錯。",
        t32="詩歌作史料五件事", r32intro="下表取自英維基；<b>只取最基本的事實</b>，不是歷史研究手冊。",
        tree=[("資料", ["原始資料", "次要資料"]), ("證據", ["聖詩集", "起源說"]), ("詩例", ["堅固堡壘", "我心靈得安"])],
        r31=[
            ["原始資料<div class=\"en-s\">Primary source</div>", "維基：在所研究時期創作的資料，是關於該主題的原始資訊來源", "申 31:19", "上主是我堅固堡壘", evc(1, [L_PRIM, B_DEUT31])],
            ["次要資料<div class=\"en-s\">Secondary source</div>", "維基：對原始資料的解釋、分析或評論；事後寫成的記述通常是次要資料", "—", "—", evc(1, [L_PRIM])],
            ["聖詩集作證據<div class=\"en-s\">Hymnal</div>", "維基：最早的聖詩集版本，可幫助推斷一首詩的寫作年代", "—", "上主是我堅固堡壘", evc(1, [L_FORT, L_HYMNAL])],
            ["多種起源說", "維基：Julian 記錄了〈A Mighty Fortress〉的四種起源說，彼此不同", "—", "上主是我堅固堡壘", evc(1, [L_FORT])],
            ["歌作見證", "申 31:19 說寫歌作見證；連到老詩為歷史作見證，是詮釋", "申 31:19", "我心靈得安", evc(2, [B_DEUT31], "詮釋")],
        ],
        r32=[
            ["原始與次要的分別", "維基：兩者是相對的，要看研究的情境與目的而定", "—", "—", evc(1, [L_PRIM], "可核對")],
            ["同一資料可兩用", "維基：回憶錄用來研究作者生平時是原始資料，用來研究更廣的社會時是次要資料", "—", "—", evc(1, [L_PRIM], "可核對")],
            ["〈A Mighty Fortress〉的年代", "維基：Luther 在 1527 至 1529 年間寫詞作曲；現存最早收錄的聖詩集是 1531 年的 Rauscher 聖詩集", "—", "—", evc(1, [L_FORT], "可核對")],
            ["「宗教改革的戰歌」", "維基：這首詩被稱為「Battle Hymn of the Reformation」，因它增加對改革者的支持", "—", "—", evc(1, [L_FORT], "可核對")],
            ["〈It Is Well with My Soul〉的出版", "維基：首次出版於 Sankey 與 Bliss 的《Gospel Hymns No. 2》（1876 年）", "—", "—", evc(1, [L_WELL], "可核對")],
        ],
        bound_h="界線：", bound_t="一首詩的背景故事常有不同說法；本頁只列維基有出處的事實，不把流傳的說法當作史實，也不替任何歷史爭議定論。",
        cards=[
            dict(zh="上主是我堅固堡壘", en="A Mighty Fortress Is Our God", id="hymn_most_0131", rows=[
                ("題目", "A Mighty Fortress Is Our God（德文原題 Ein feste Burg ist unser Gott）（本站詩庫題中文「上主是我堅固堡壘」）"),
                ("詞與曲", "Martin Luther，1527 至 1529 年間（維基）"),
                ("特色", "維基：至少被翻成英文七十次；首句改寫詩篇 46 篇"),
                ("狀態", "維基有專條，可核對")],
                ver=vf("詞與曲的來歷") + "：見 " + L_FORT + "。",
                note="維基列出四種關於起源的說法，並說明現存證據支持 1527 至 1529 年這個範圍；本頁不選擇其中哪一種。"),
            dict(zh="我心靈得安", en="It Is Well with My Soul", id="hymn_most_0090", rows=[
                ("題目", "It Is Well with My Soul（又名 When Peace, Like a River）（本站詩庫題中文「我心靈得安」）"),
                ("詞", "Horatio Spafford（維基）"),
                ("曲", "VILLE DU HAVRE，Philip Bliss（維基）；首次出版於 1876 年"),
                ("狀態", "維基有專條，可核對")],
                ver=vf("詞與曲的來歷") + "：見 " + L_WELL + "。",
                note="維基說，這首詩寫在一連串艱難的事件之後，包括 1871 年芝加哥大火與 1873 年的海難；本頁不引述個人的悲痛細節，只列出版事實。"),
        ],
        t41="站內兩首：怎樣把老詩當史料讀",
        r41=[["上主是我堅固堡壘（0131）", "有可核對的年代範圍；起源另有多種說法", "維基：1527–1529；四種起源說", evc(1, [L_FORT])],
             ["我心靈得安（0090）", "有可核對的出版事實；背後的故事要分清出處", "維基：1876 年《Gospel Hymns No. 2》", evc(1, [L_WELL])]],
        obs=[("一首詩有出處，也有傳說。", "維基說，〈A Mighty Fortress〉有四種起源說，現存證據支持 1527 至 1529 年這個年代範圍。", "l1"),
             ("聖詩集是重要的證據。", "維基說，最早收錄的聖詩集可幫助推斷詩的年代。", "l1"),
             ("老詩替歷史作見證。", "把申 31:19 的「寫一篇歌」連到詩歌作史料，是教學上的詮釋，不是維基的記載。", "l2")],
        l1="Primary source、A Mighty Fortress Is Our God、It Is Well with My Soul、Hymnal（英維基）；申 31:19（和合本）。",
        l2="「老詩替歷史作見證」等教學說明；詩與史料的對應。",
        l3="兩首詩的原始手稿與中文版本的來歷；影片；教學的課時安排。",
        internal=[("E01-1-church-history.html", "E01.1 教會歷史（站內）"), ("E01-3-music-history.html", "E01.3 音樂歷史（站內）"),
                  ("D04-1-hymnal-editing.html", "D04.1 聖詩編輯（站內）"), ("../prisms/prism_07_history.html", "十五看法 · 07 歷史（站內）"),
                  ("../prisms/prism_09_church.html", "十五看法 · 09 教會（站內）"), ("../yt_library.html", "聖詩影音庫（站內）")],
        wiki=[("Primary source", "Primary_source"), ("A Mighty Fortress Is Our God", "A_Mighty_Fortress_Is_Our_God"),
              ("It Is Well with My Soul", "It_Is_Well_with_My_Soul"), ("Hymnal", "Hymnal")],
        card_name="詩歌作史料檢視卡（可列印）",
        terms=["史料 · Historical source", "原始資料 · Primary source", "次要資料 · Secondary source", "聖詩集 · Hymnal", "起源說 · Origin theory", "集體記憶 · Collective memory",
               "出處 · Provenance", "手稿 · Manuscript", "見證 · Witness", "年代 · Dating"],
        bounds=["尚未有已核實的影片；請自行搜尋判斷。",
                "歷史爭議與各種起源說的對錯，本站不作裁決。",
                '<span class="pending">待核</span> 兩首詩的原始手稿與中文版本的來歷。'],
        f6=(("問", "練習 A：問出處"), ("玩", "配對小遊戲"), ("說", "練習 B：討論"), ("備", "練習 C：備課")),
        ex=(("① 練習 A：問出處 · 5 分鐘 · 個人", "選一首你知道背景故事的詩，寫下這個故事的出處是什麼，有沒有其他說法。", "我的一句話……"),
            ("② 配對小遊戲：這句話說的是什麼？", "答案取自 3.2 與維基 Primary source、A Mighty Fortress（第一層「可核對」）。"),
            ("③ 練習 B：小組討論 · 10 分鐘 · 小組", "當一首詩有幾種起源說時，教會講這首詩的故事，應該怎樣說才誠實？（討論，沒有標準答案）", "我們的討論記錄……"),
            ("④ 練習 C：備課 · 20 分鐘 · 教者", "設計一個 15 分鐘活動：用〈上主是我堅固堡壘〉與〈我心靈得安〉，帶學員分辨「可核對的」與「流傳的」。結尾說明：背景故事要註明出處。"),
            '<a href="E01-1-church-history.html">打開 E01.1 教會歷史 →</a>',
            [("E01-1-church-history.html", "同區 · 延伸", "E01.1 教會歷史", "教會的歷史"),
             ("E01-5-social-history.html", "同區 · 前科", "E01.5 社會歷史", "社會的歷史"),
             ("D04-1-hymnal-editing.html", "延伸", "D04.1 聖詩編輯", "聖詩集怎樣編")]),
        qa=[("原始資料是什麼時候創作的？", "在所研究的時期。"), ("維基列出〈A Mighty Fortress〉有幾種起源說？", "四種。"),
            ("現存最早收錄〈A Mighty Fortress〉的聖詩集是哪一年？", "1531 年。"), ("〈It Is Well〉首次出版於哪本聖詩集？", "Gospel Hymns No. 2。")],
        pairs=[("在所研究時期創作的資料", "原始資料"), ("對原始資料的評論", "次要資料"), ("稱為宗教改革的戰歌", "堅固堡壘"),
               ("曲調名 Ville du Havre", "我心靈得安"), ("可幫助推斷詩的年代", "最早的聖詩集")],
    )
    return mk(S)
