# -*- coding: utf-8 -*-
from pagekit import *
from mini import mk

FILE = "D03-2-testimony.html"

L_TEST = W("英維基 Testimony", "Testimony")
L_CONV = W("英維基 Conversion to Christianity", "Conversion_to_Christianity")
L_BORN = W("英維基 Born again", "Born_again")
L_EVAN = W("英維基 Evangelism", "Evangelism")
L_NEWTON = W("英維基 John Newton", "John_Newton")
L_AG = W("英維基 Amazing Grace", "Amazing_Grace")
L_IEW = W("英維基 It Is Well with My Soul", "It_Is_Well_with_My_Soul")
L_SPAF = W("英維基 Horatio Spafford", "Horatio_Spafford")
B_PS6616 = bib("詩 66:16", "Psalm 66:16")


def build():
    S = dict(
        code="D03.2", door="WORSHIP", zh="見證", en="Testimony", type="WORSHIP 教會禮儀型", typezh="教會禮儀型",
        lens="看法 10 宣教 · 12 牧養", route="站內路線：福音與宣教（待編號）",
        lead="見證是用自己的話，說神為自己做了什麼。這一科只講五樣：見證、信主經歷、重生、傳福音、恩典的故事；再用站內兩首詩，看看詩背後的人生。",
        hook="我們唱「奇異恩典」的時候，維基說，作者 Newton 在 1748 年的一場風暴中開始禱告，這成了他信主的轉捩點。",
        w1=("Amazing grace, how sweet the sound", "站內詩頁題為「奇異恩典」（本站詩庫）。Newton 為十八世紀英國牧師，此句屬公有領域，只引首句。"),
        yt="christian+testimony+hymn+story+John+Newton", ytname="聖詩背後的見證故事",
        w3=("凡敬畏神的人，你們都來聽，我要述說他為我所行的事。", "詩 66:16", B_PS6616),
        w4=("Christians use the term 'to testify' or 'to give one's testimony' to mean 'to tell the story of how one became a Christian'.",
            "基督徒說「作見證」，是指講述自己怎樣成為基督徒的故事。", L_TEST), w4name="見證",
        nb=[("D03.1 福音詩歌", "福音", "D03-1-gospel-songs.html"), ("D03.3 佈道與音樂佈道", "佈道", "D03-3-evangelism-music-evangelism.html"),
            ("D03.4 宣教學", "宣教", "D03-4-missiology.html"), ("E03.6 苦難與盼望", "苦難與盼望", "E03-6-suffering-hope.html"),
            ("E03.8 饒恕與感恩", "感恩", "E03-8-forgiveness-gratitude.html"), ("D01.7 詩歌與聖禮", "洗禮", "D01-7-hymns-sacraments.html")],
        center="你在這裡 · 見證", caption="見證在教會門的福音區：旁邊是福音詩歌、佈道音樂、宣教學，也連到苦難與盼望、饒恕與感恩，以及聖詩與聖禮。方塊都可以點。",
        intro=("<p><strong>見證（Testimony）</strong>這一科問的是：怎樣把自己的信主經歷，說得誠實而動人？"
               "詩 66:16 說：「凡敬畏神的人，你們都來聽，我要述說他為我所行的事」。本科只取五樣：<b>見證、信主經歷、重生、傳福音、恩典的故事</b>。福音詩歌見 D03.1，佈道見 D03.3。</p>"),
        three=[("為什麼要學", "見證不是演講比賽，而是把自己的真實經歷說出來；知道怎樣說，才不會變成誇張或炫耀。"),
               ("學完你能做什麼", "能說出「作見證」的意思；能說出見證常出現在哪些場合；能寫下自己的一句話見證。"),
               ("這科不做什麼", "不替任何人寫見證；不評斷任何人的信主經歷是否「夠好」；不把別人的苦難當成教材消費。")],
        who=[("小白", "先想一件神為你做過的小事，用一句話寫下來。"),
             ("教者", "用 4.1 的兩首詩，讓學員說說「詩背後的故事怎樣影響這首詩」。"),
             ("學者", "想核對，請看第 5 段與英維基各條目。")],
        f2=(("想", "想經歷"), ("寫", "寫一句"), ("說", "說出來"), ("聽", "聽別人")),
        warn="每個人的信主經歷都不同，本頁只列維基的基本事實與經文，不評價任何人的見證，也不替任何人定見證的格式。",
        t32="見證五件事", r32intro="下表取自英維基與經文；<b>只取最基本的事實</b>，不是見證寫作教材。",
        tree=[("見證", ["經歷", "重生"]), ("場合", ["洗禮", "佈道"]), ("詩例", ["風暴", "平安"])],
        r31=[
            ["見證<div class=\"en-s\">Testimony</div>", "維基：基督徒說「作見證」，是指講述自己怎樣成為基督徒的故事", "詩 66:16", "奇異恩典", evc(1, [L_TEST, B_PS6616])],
            ["見證的場合", "維基：基督徒常在自己的洗禮、崇拜聚會與佈道聚會中作見證", "—", "—", evc(1, [L_TEST])],
            ["信主經歷<div class=\"en-s\">Conversion</div>", "維基：由非基督徒成為基督徒的轉變，會帶來行為、思想與倫理的改變", "—", "—", evc(1, [L_CONV])],
            ["重生<div class=\"en-s\">Born again</div>", "維基：福音派中常用的詞，指「屬靈的重生」", "—", "—", evc(1, [L_BORN])],
            ["傳福音<div class=\"en-s\">Evangelism</div>", "維基：分享基督教福音，可以是個人談話、講道、媒體等形式", "—", "—", evc(1, [L_EVAN])],
        ],
        r32=[
            ["Newton 的轉變", "維基：1748 年回英國的航程上遇上風暴，開始禱告；他一直紀念這一天", "—", "奇異恩典", evc(1, [L_NEWTON], "可核對")],
            ["Newton 後來的路", "維基：他後來成為牧師與廢奴運動的支持者", "—", "奇異恩典", evc(1, [L_NEWTON], "可核對")],
            ["Spafford 與這首詩", "維基：詩寫於他經歷芝加哥大火與家庭重大喪失之後；曲為 Philip Bliss 所作", "—", "我心靈得安", evc(1, [L_IEW, L_SPAF], "可核對")],
            ["見證的格式與長度", "各教會對見證的長度與格式要求不同；本頁沒有可核對的專條", "—", "—", evc(3, [], "待查證")],
            ["詩與見證", "把詩連到個人見證，作為開場，是教學上的詮釋", "詩 66:16", "—", evc(2, [B_PS6616], "詮釋")],
        ],
        bound_h="界線：", bound_t="每個人的經歷都不同，本頁不評價任何人的見證；各教會對見證的格式暫無可核對的專條，標為待查證。",
        cards=[
            dict(zh="奇異恩典", en="Amazing Grace, How Sweet the Sound", id="hymn_most_0121", rows=[
                ("題目", "Amazing Grace, How Sweet the Sound（本站詩庫題中文「奇異恩典」）"),
                ("詞", "John Newton（1725–1807），英國聖公會牧師（維基）"),
                ("背景", "維基：1748 年的風暴中開始禱告，後來成為牧師與廢奴運動的支持者"),
                ("出版", "維基：詩於 1779 年出版")],
                ver=vf("來歷") + "：見 " + L_AG + "、" + L_NEWTON + "。",
                note="維基說，Newton 根據自己的親身經歷寫下這首詩；這是個人見證化為詩歌的例子。"),
            dict(zh="我心靈得安", en="When Peace Like a River (It Is Well with My Soul)", id="hymn_most_0090", rows=[
                ("題目", "It Is Well with My Soul（本站詩庫題中文「我心靈得安」）"),
                ("詞", "Horatio Spafford（1828–1888），美國律師與長老會長老（維基）"),
                ("曲", "維基：Philip Bliss 作曲；本站詩庫標為 VILLE DU HAVRE"),
                ("出版", "維基：1876 年收入《Gospel Hymns No. 2》")],
                ver=vf("來歷") + "：見 " + L_IEW + "、" + L_SPAF + "。",
                note="維基說，這首詩寫於作者經歷重大喪失之後；教學時請以尊重的態度對待這段故事，不把別人的苦難當成教材消費。"),
        ],
        t41="站內兩首：詩背後的人生",
        r41=[["奇異恩典（0121）", "作者親身的信主經歷", "維基：1748 年風暴；1779 年出版", evc(1, [L_AG, L_NEWTON])],
             ["我心靈得安（0090）", "寫於重大喪失之後", "維基：Spafford；1876 年出版", evc(1, [L_IEW, L_SPAF])]],
        obs=[("見證是講述自己的故事。", "維基說，基督徒說「作見證」，是講述自己怎樣成為基督徒的故事。", "l1"),
             ("見證常在聚會中出現。", "維基說，基督徒常在洗禮、崇拜與佈道聚會中作見證。", "l1"),
             ("詩可以是見證的開場。", "把詩連到個人見證，是教學上的詮釋。", "l2")],
        l1="Testimony、Conversion to Christianity、Born again、Evangelism、John Newton、Amazing Grace、It Is Well with My Soul、Horatio Spafford（英維基）；詩 66:16（和合本）。",
        l2="「詩可以是見證的開場」等教學說明；詩與個人見證的對應。",
        l3="各教會對見證的長度與格式；影片；個別人物的見證細節。",
        internal=[("D03-1-gospel-songs.html", "D03.1 福音詩歌（站內）"), ("D03-3-evangelism-music-evangelism.html", "D03.3 佈道與音樂佈道（站內）"),
                  ("E03-6-suffering-hope.html", "E03.6 苦難與盼望（站內）"), ("../prisms/prism_10_mission.html", "十五看法 · 10 宣教（站內）"),
                  ("../prisms/prism_12_pastoral.html", "十五看法 · 12 牧養（站內）"), ("../yt_library.html", "聖詩影音庫（站內）")],
        wiki=[("Testimony", "Testimony"), ("Conversion to Christianity", "Conversion_to_Christianity"), ("Born again", "Born_again"), ("Evangelism", "Evangelism"), ("John Newton", "John_Newton"), ("It Is Well with My Soul", "It_Is_Well_with_My_Soul"), ("Horatio Spafford", "Horatio_Spafford")],
        card_name="見證檢視卡（可列印）",
        terms=["見證 · Testimony", "信主 · Conversion", "重生 · Born again", "傳福音 · Evangelism", "恩典 · Grace", "洗禮 · Baptism",
               "經歷 · Experience", "故事 · Story", "誠實 · Honesty", "聆聽 · Listening"],
        bounds=["尚未有已核實的影片；請自行搜尋判斷。",
                "每個人的經歷都不同，本頁不評價任何人的見證。",
                '<span class="pending">待核</span> 各教會對見證的格式與長度。'],
        f6=(("想", "練習 A：回想"), ("玩", "配對小遊戲"), ("說", "練習 B：討論"), ("備", "練習 C：備課")),
        ex=(("① 練習 A：回想 · 5 分鐘 · 個人", "用一句話寫下一件神為你做過的事（不必公開，也不必勉強）。", "我的一句話……"),
            ("② 配對小遊戲：這句話說的是什麼？", "答案取自 3.2 與維基 Testimony、Conversion to Christianity、Evangelism（第一層「可核對」）。"),
            ("③ 練習 B：小組討論 · 10 分鐘 · 小組", "聽見別人的見證時，怎樣的回應最能鼓勵人？（討論，沒有標準答案）", "我們的討論記錄……"),
            ("④ 練習 C：備課 · 20 分鐘 · 教者", "設計一個 15 分鐘活動：先唱一首詩，再邀請自願的學員用一句話分享。結尾說明：不勉強任何人分享。"),
            '<a href="D03-1-gospel-songs.html">打開 D03.1 福音詩歌 →</a>',
            [("D03-3-evangelism-music-evangelism.html", "同區 · 下一科", "D03.3 佈道與音樂佈道", "佈道"),
             ("D03-1-gospel-songs.html", "同區 · 前科", "D03.1 福音詩歌", "福音"),
             ("E03-6-suffering-hope.html", "延伸", "E03.6 苦難與盼望", "盼望")]),
        qa=[("作見證是什麼意思？", "講述自己怎樣成為基督徒的故事。"), ("見證常在哪些場合？", "洗禮、崇拜與佈道聚會。"),
            ("Newton 的轉變在哪一年？", "1748 年。"), ("本頁評價見證嗎？", "不評價。")],
        pairs=[("講述怎樣成為基督徒", "見證"), ("非信徒成為基督徒", "信主"), ("屬靈的重生", "重生"),
               ("分享福音", "傳福音"), ("風暴中開始禱告", "奇異恩典")],
    )
    return mk(S)
