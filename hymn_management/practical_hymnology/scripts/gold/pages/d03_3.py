# -*- coding: utf-8 -*-
from pagekit import *
from mini import mk

FILE = "D03-3-evangelism-music-evangelism.html"

L_EVAN = W("英維基 Evangelism", "Evangelism")
L_GMUSIC = W("英維基 Gospel music", "Gospel_music")
L_SANKEY = W("英維基 Ira D. Sankey", "Ira_D._Sankey")
L_MOODY = W("英維基 Dwight L. Moody", "Dwight_L._Moody")
L_JAIA = W("英維基 Just as I Am (hymn)", "Just_as_I_Am_(hymn)")
L_TELL = W("英維基 I Love to Tell the Story", "I_Love_to_Tell_the_Story")
B_MARK16 = bib("可 16:15", "Mark 16:15")


def build():
    S = dict(
        code="D03.3", door="WORSHIP", zh="佈道與音樂佈道", en="Evangelism & Music Evangelism", type="WORSHIP 教會禮儀型", typezh="教會禮儀型",
        lens="看法 10 宣教 · 09 教會", route="站內路線：福音與宣教（待編號）",
        lead="音樂可以幫人聽見福音。這一科只講五樣：傳福音、福音詩歌、Moody 與 Sankey 的搭配、呼召詩、往普天下去；再用站內兩首詩，看看詩歌怎樣與佈道連在一起。",
        hook="我們唱「照我本相」的時候，維基說，這首詩後來成為 Billy Graham 佈道大會上的呼召詩；Graham 自己 1934 年歸信，也是在聽見這首詩的時候。",
        w1=("Just as I am, without one plea", "站內詩頁題為「照我本相」（本站詩庫）。只引首句，不引全文。"),
        yt="Just+As+I+Am+Billy+Graham+crusade+choir", ytname="Just As I Am",
        w3=("他又對他們說：你們往普天下去，傳福音給萬民聽。", "可 16:15", B_MARK16),
        w4=("Evangelism, evangelisation, or witnessing, is the act of sharing the Christian gospel, the message and teachings of Jesus Christ.",
            "傳福音，或稱見證，是分享基督教福音（耶穌基督的信息與教導）的行動。", L_EVAN), w4name="傳福音",
        nb=[("D03.1 福音詩歌", "福音歌的歷史", "D03-1-gospel-songs.html"), ("D03.2 見證", "個人的見證", "D03-2-testimony.html"),
            ("D03.4 宣教學", "宣教的基礎", "D03-4-missiology.html"), ("D03.5 跨文化宣教", "跨文化的歌", "D03-5-cross-cultural-mission.html"),
            ("D03.6 本土詩歌與翻譯", "本色化", "D03-6-indigenous-hymnody-translation.html"), ("E01.4 宣教歷史", "宣教的歷史", "E01-4-mission-history.html")],
        center="你在這裡 · 用歌傳福音", caption="佈道與音樂佈道在崇拜門的福音區：旁邊是福音詩歌、見證、宣教學，也連到跨文化宣教、本土詩歌與翻譯、宣教歷史。方塊都可以點。",
        intro=("<p><strong>佈道與音樂佈道（Evangelism &amp; Music Evangelism）</strong>這一科問的是：音樂怎樣與傳福音配搭？維基說，傳福音是分享耶穌基督的福音；"
               "可 16:15 說：「往普天下去，傳福音給萬民聽」。本科只取五樣：<b>傳福音、福音詩歌、Moody 與 Sankey 的搭配、呼召詩、往普天下去</b>。福音詩歌見 D03.1，見證見 D03.2。</p>"),
        three=[("為什麼要學", "詩歌常是人第一次接觸福音的地方；知道音樂佈道的歷史，才懂得善用，也懂得謹慎。"),
               ("學完你能做什麼", "能說出傳福音的意思；能說出 Moody 與 Sankey 怎樣搭配；能說出呼召詩是什麼；能在一首詩裡認出傳福音的主題。"),
               ("這科不做什麼", "不教佈道的技巧；不評論某位佈道家或某種佈道會的得失；不替教會決定佈道的形式。")],
        who=[("小白", "先讀開場詩的首句，想一想：這句話為什麼適合在呼召的時候唱？"),
             ("教者", "用 4.1 的兩首詩，讓學員說說「為什麼這首詩常被用在佈道會」。"),
             ("學者", "想核對，請看第 5 段與英維基各條目。")],
        f2=(("聽", "聽見福音"), ("唱", "唱出信息"), ("應", "回應呼召"), ("傳", "往外去傳")),
        warn="佈道的方式各教會與各時代不同；本頁只列維基的基本事實，不評論任何佈道會或佈道家，也不替教會決定佈道的形式。",
        t32="佈道與音樂五件事", r32intro="下表取自英維基；<b>只取最基本的事實</b>，不是佈道手冊。",
        tree=[("福音", ["傳福音", "見證"]), ("搭配", ["講道", "歌唱"]), ("詩例", ["呼召詩", "分享的詩"])],
        r31=[
            ["傳福音<div class=\"en-s\">Evangelism</div>", "維基：分享基督教福音的行動；形式包括個人談話、講道、媒體，與宣教工作關係特別密切", "可 16:15", "照我本相", evc(1, [L_EVAN, B_MARK16])],
            ["福音詩歌<div class=\"en-s\">Gospel music / gospel song</div>", "維基：「gospel song」一詞最早的出版使用，出現在 1874 年", "—", "—", evc(1, [L_GMUSIC])],
            ["Moody 與 Sankey", "維基：1870 年 Sankey 被 Moody 邀請；兩人一起佈道到 1899 年，Moody 講道，Sankey 唱詩", "—", "—", evc(1, [L_SANKEY, L_MOODY])],
            ["呼召詩<div class=\"en-s\">Altar call song</div>", "維基：〈Just as I Am〉二十世紀後半成為 Billy Graham 佈道大會的呼召詩", "—", "照我本相", evc(1, [L_JAIA])],
            ["往普天下去", "可 16:15 說「往普天下去」；連到詩歌隨福音傳到各處，是詮釋", "可 16:15", "我愛傳揚主福音", evc(2, [B_MARK16], "詮釋")],
        ],
        r32=[
            ["「福音」一詞的意思", "維基：希臘文 euangelion，原指給報信者的賞賜，後來才指「好消息」本身", "—", "—", evc(1, [L_EVAN], "可核對")],
            ["Sankey 的貢獻", "維基：他是引進新音樂風格的先驅；除了唱詩，也作曲、編輯聖詩集（如《Gospel Hymns and Sacred Songs》）", "—", "—", evc(1, [L_SANKEY], "可核對")],
            ["Sankey 聖詩集的收益", "維基：出版這些聖詩集的收益，用於各種慈善用途", "—", "—", evc(1, [L_SANKEY], "可核對")],
            ["〈Just as I Am〉的作者", "維基：Charlotte Elliott 1835 年所寫；最初見於 Christian Remembrancer", "—", "—", evc(1, [L_JAIA], "可核對")],
            ["Graham 與這首詩", "維基：Graham 1934 年在一場復興聚會聽見這首呼召詩而歸信；1997 年他以詩名為書名", "—", "—", evc(1, [L_JAIA], "可核對")],
        ],
        bound_h="不作裁決：", bound_t="用音樂佈道是否合適、怎樣才合適，各教會與宣教者看法不同；本頁只列維基的基本事實，不評論任何佈道會或佈道家，也不替任何教會定論。",
        cards=[
            dict(zh="照我本相", en="Just As I Am, Without One Plea", id="hymn_most_0117", rows=[
                ("題目", "Just As I Am, Without One Plea（本站詩庫題中文「照我本相」）"),
                ("詞", "Charlotte Elliott，1835 年（維基）"),
                ("曲", "WOODWORTH，William B. Bradbury（維基）；本站詩庫亦標為 WOODWORTH"),
                ("狀態", "維基有專條，可核對")],
                ver=vf("詞與曲的來歷") + "：見 " + L_JAIA + "。",
                note="維基說，這首詩在 Billy Graham 佈道大會上用作呼召詩；曲調 Woodworth 原本是為另一首詩而寫，後來才被改配給這首詩。"),
            dict(zh="我愛傳揚主福音", en="I Love to Tell the Story", id="hymn_most_0064", rows=[
                ("題目", "I Love to Tell the Story（本站詩庫）"),
                ("詞", "Katherine Hankey，1866 年的詩（維基）"),
                ("曲", "HANKEY（本站詩庫）；維基：William G. Fischer 作曲，1869 年出版"),
                ("狀態", "維基有專條，可核對")],
                ver=vf("詞與曲的來歷") + "：見 " + L_TELL + "。",
                note="維基說，Hankey 在非洲宣教途中病後休養期間，寫下這首描述耶穌生平的長詩。"),
        ],
        t41="站內兩首：詩歌與佈道",
        r41=[["照我本相（0117）", "常用作呼召詩；曲調後來才配上", "維基：Graham 佈道大會的呼召詩", evc(1, [L_JAIA])],
             ["我愛傳揚主福音（0064）", "詩的主題是分享福音的故事；作者在宣教途中寫成", "維基：Hankey 病後休養時寫成長詩", evc(1, [L_TELL])]],
        obs=[("詩歌常是佈道會的一部分。", "維基說，Moody 講道，Sankey 唱詩；〈Just as I Am〉用作 Graham 佈道大會的呼召詩。", "l1"),
             ("一首詩可以陪人走向信仰。", "維基說，Graham 自己就是聽見這首呼召詩而歸信。", "l1"),
             ("傳福音是往外去。", "把可 16:15 連到詩歌與宣教，是教學上的詮釋，不是維基的記載。", "l2")],
        l1="Evangelism、Gospel music、Ira D. Sankey、Dwight L. Moody、Just as I Am (hymn)、I Love to Tell the Story（英維基）；可 16:15（和合本）。",
        l2="「傳福音是往外去」等教學說明；詩與佈道的對應。",
        l3="兩首詩在各地佈道會的實際使用；影片；教學的課時安排。",
        internal=[("D03-1-gospel-songs.html", "D03.1 福音詩歌（站內）"), ("D03-2-testimony.html", "D03.2 見證（站內）"),
                  ("D03-6-indigenous-hymnody-translation.html", "D03.6 本土詩歌與翻譯（站內）"), ("../prisms/prism_10_mission.html", "十五看法 · 10 宣教（站內）"),
                  ("../prisms/prism_09_church.html", "十五看法 · 09 教會（站內）"), ("../yt_library.html", "聖詩影音庫（站內）")],
        wiki=[("Evangelism", "Evangelism"), ("Gospel music", "Gospel_music"), ("Ira D. Sankey", "Ira_D._Sankey"), ("Dwight L. Moody", "Dwight_L._Moody"),
              ("Just as I Am (hymn)", "Just_as_I_Am_(hymn)"), ("I Love to Tell the Story", "I_Love_to_Tell_the_Story")],
        card_name="佈道與音樂檢視卡（可列印）",
        terms=["傳福音 · Evangelism", "見證 · Witnessing", "福音詩歌 · Gospel song", "呼召 · Altar call", "佈道會 · Crusade", "復興 · Revival",
               "宣教 · Mission", "福音 · Gospel", "回應 · Response", "好消息 · Good news"],
        bounds=["尚未有已核實的影片；請自行搜尋判斷。",
                "各種佈道形式的得失，本站不作裁決。",
                '<span class="pending">待核</span> 兩首詩在各地佈道會的實際使用。'],
        f6=(("聽", "練習 A：聽故事"), ("玩", "配對小遊戲"), ("說", "練習 B：討論"), ("備", "練習 C：備課")),
        ex=(("① 練習 A：聽故事 · 5 分鐘 · 個人", "讀〈我愛傳揚主福音〉首句，寫下一件你想與人分享的福音故事。", "我的一句話……"),
            ("② 配對小遊戲：這句話說的是什麼？", "答案取自 3.2 與維基 Evangelism、Sankey、Just as I Am（第一層「可核對」）。"),
            ("③ 練習 B：小組討論 · 10 分鐘 · 小組", "音樂怎樣幫助人聽見福音，又怎樣避免變成只是氣氛？（討論，沒有標準答案）", "我們的討論記錄……"),
            ("④ 練習 C：備課 · 20 分鐘 · 教者", "設計一個 15 分鐘活動：用〈照我本相〉與〈我愛傳揚主福音〉，帶學員討論「詩歌怎樣與傳福音配搭」。結尾說明：佈道的形式各教會不同。"),
            '<a href="D03-1-gospel-songs.html">打開 D03.1 福音詩歌 →</a>',
            [("D03-4-missiology.html", "同區 · 下一科", "D03.4 宣教學", "宣教的基礎"),
             ("D03-1-gospel-songs.html", "同區 · 前科", "D03.1 福音詩歌", "福音歌的歷史"),
             ("D03-6-indigenous-hymnody-translation.html", "延伸", "D03.6 本土詩歌與翻譯", "本色化")]),
        qa=[("傳福音是什麼？", "分享基督教的福音。"), ("Moody 與 Sankey 怎樣分工？", "Moody 講道，Sankey 唱詩。"),
            ("〈Just as I Am〉在 Graham 佈道會上的角色？", "呼召詩。"), ("Graham 哪一年歸信？", "1934 年。")],
        pairs=[("分享基督教福音的行動", "傳福音"), ("Moody 講道、Sankey 唱詩", "佈道搭配"), ("佈道會結尾的回應詩", "呼召詩"),
               ("Charlotte Elliott 1835 年所寫", "照我本相"), ("Hankey 病後寫下的長詩", "我愛傳揚主福音")],
    )
    return mk(S)
