# -*- coding: utf-8 -*-
from pagekit import *
from mini import mk

FILE = "D04-4-multimedia-online-worship.html"

L_STREAM = W("英維基 Streaming media", "Streaming_media")
L_LIVE = W("英維基 Live streaming", "Live_streaming")
L_WEBCAST = W("英維基 Webcast", "Webcast")
L_ONLINE = W("英維基 Internet church", "Online_church")
L_SCREEN = W("英維基 Projection screen", "Projection_screen")
L_CWM = W("英維基 Contemporary worship music", "Praise_and_worship_music")
L_HHH = W("英維基 Holy, Holy, Holy! Lord God Almighty", "Holy,_Holy,_Holy")
L_CROWN = W("英維基 Crown Him with Many Crowns", "Crown_Him_with_Many_Crowns")
B_PS194 = bib("詩 19:4", "Psalm 19:4")


def build():
    S = dict(
        code="D04.4", door="WORSHIP", zh="多媒體與網絡敬拜", en="Multimedia & Online Worship", type="WORSHIP 教會禮儀型", typezh="教會禮儀型",
        lens="看法 14 公共 · 08 禮儀", route="站內路線：福音與宣教（待編號）",
        lead="聲音與影像可以走得很遠，但敬拜的重點仍是同一位神。這一科只講五樣：串流、直播、網絡教會、投影、傳到地極；再用站內兩首詩，看看老詩怎樣走進多媒體。",
        hook="我們唱「聖哉三一」的時候，維基說，這首詩原是為三一主日寫的，邀請會眾一起讚美三位一體的神。",
        w1=("Holy, holy, holy! Lord God Almighty", "站內詩頁題為「聖哉三一」，曲 NICAEA（本站詩庫）。Heber 為十九世紀英國聖公會主教，此句屬公有領域，只引首句。"),
        yt="church+online+worship+live+stream+multimedia", ytname="網絡敬拜與多媒體",
        w3=("他的量帶通遍天下，他的言語傳到地極。", "詩 19:4", B_PS194),
        w4=("Livestreaming is the streaming of video or audio in real time or near real time.",
            "直播，是即時或接近即時地傳送影像或聲音。", L_LIVE), w4name="直播",
        nb=[("D04.3 科技與數碼聖詩", "數位工具", "D04-3-technology-digital-hymnody.html"), ("D04.2 版權與授權", "授權", "D04-2-copyright-licensing.html"),
            ("D02.4 音響與舞台技術", "音響", "D02-4-sound-stage-technology.html"), ("D02.7 團隊合作", "影音團隊", "D02-7-teamwork.html"),
            ("D01.1 崇拜程序與禮儀", "崇拜程序", "D01-1-order-of-worship-liturgy.html"), ("D01.5 會眾參與", "參與", "D01-5-congregational-participation.html")],
        center="你在這裡 · 多媒體與網絡敬拜", caption="多媒體與網絡敬拜在教會門的出版區：旁邊是科技與數碼聖詩、版權與授權、音響與舞台，也連到影音團隊、崇拜程序與會眾參與。方塊都可以點。",
        intro=("<p><strong>多媒體與網絡敬拜（Multimedia & Online Worship）</strong>這一科問的是：影像與網絡怎樣服事敬拜，又有什麼要留意？"
               "詩 19:4 說：「他的言語傳到地極」。本科只取五樣：<b>串流、直播、網絡教會、投影、傳到地極</b>。數位工具見 D04.3，版權見 D04.2。</p>"),
        three=[("為什麼要學", "網絡讓不能到場的人也能參與，但也帶來新的問題：怎樣不變成「看表演」？怎樣尊重授權？"),
               ("學完你能做什麼", "能說出串流、直播與網絡教會的基本意思；能說出投影幕是什麼；能列出網絡敬拜要留意的事。"),
               ("這科不做什麼", "不推薦任何平台；不評價網絡敬拜是否「真正」敬拜；不替教會決定要不要直播。")],
        who=[("小白", "先想一位不能到教會的人，他可以怎樣參與敬拜。"),
             ("教者", "用 4.1 的兩首詩，讓學員說說「這首詩在網上唱，和在會堂唱有什麼不同」。"),
             ("學者", "想核對，請看第 5 段與英維基各條目。")],
        f2=(("播", "播出去"), ("看", "看得見"), ("唱", "一起唱"), ("連", "保持連結")),
        warn="網絡敬拜在神學與牧養上有不同看法，本頁只列維基的基本事實與經文，不評價任何立場，也不推薦任何平台。",
        t32="多媒體與網絡敬拜五件事", r32intro="下表取自英維基與經文；<b>只取最基本的事實</b>，不是技術手冊。",
        tree=[("傳送", ["串流", "直播"]), ("場景", ["網絡教會", "投影"]), ("詩例", ["三一", "萬冠"])],
        r31=[
            ["串流<div class=\"en-s\">Streaming media</div>", "維基：多媒體資料經網絡傳送、即時或接近即時播放的方式，與先下載完整檔案不同", "詩 19:4", "聖哉三一", evc(1, [L_STREAM, B_PS194])],
            ["直播<div class=\"en-s\">Livestreaming</div>", "維基：即時或接近即時地傳送影像或聲音，與隨選影片不同", "—", "—", evc(1, [L_LIVE])],
            ["網絡廣播<div class=\"en-s\">Webcast</div>", "維基：經網絡把單一內容傳給許多同時的觀眾，可以是直播，也可以是隨選", "—", "—", evc(1, [L_WEBCAST])],
            ["網絡教會<div class=\"en-s\">Internet church</div>", "維基：基督徒群體用網絡進行禱告、討論、講道與崇拜等活動的各種方式", "—", "—", evc(1, [L_ONLINE])],
            ["傳到地極", "詩 19:4：他的言語傳到地極", "詩 19:4", "—", evc(1, [B_PS194])],
        ],
        r32=[
            ["投影幕<div class=\"en-s\">Projection screen</div>", "維基：用來顯示投影影像給觀眾看的表面與支架；可以固定安裝，也可以攜帶", "—", "—", evc(1, [L_SCREEN], "可核對")],
            ["敬拜音樂<div class=\"en-s\">Contemporary worship music</div>", "維基：又稱讚美敬拜音樂，風格近似流行音樂，常由敬拜團帶領", "—", "—", evc(1, [L_CWM], "可核對")],
            ["網絡教會的起步", "維基：網絡教會在 2000 年代初開始受歡迎；有些教會傳統認為網絡聚會不能取代面對面的聚會", "—", "—", evc(1, [L_ONLINE], "可核對")],
            ["「聖哉三一」的來歷", "維基：Heber 所作，為三一主日而寫；1826 年身後出版，配 Dykes 的 Nicaea", "—", "聖哉三一", evc(1, [L_HHH], "可核對")],
            ["線上崇拜的授權細則", "網絡直播與線上使用詩歌的授權細則，因地區與詩歌而異；本頁沒有可核對的專條", "—", "—", evc(3, [], "待查證")],
        ],
        bound_h="界線：", bound_t="網絡敬拜在神學與牧養上有不同看法，本頁不評價任何立場；線上授權細則暫無可核對的專條，標為待查證，請參考 D04.2。",
        cards=[
            dict(zh="聖哉三一", en="Holy, Holy, Holy! Lord God Almighty", id="hymn_most_0102", rows=[
                ("題目", "Holy, Holy, Holy! Lord God Almighty!（本站詩庫題中文「聖哉三一」）"),
                ("詞", "Reginald Heber（1783–1826），英國聖公會主教（維基）"),
                ("特色", "維基：為三一主日而寫，改寫自啟 4:1–11"),
                ("曲", "維基：Dykes 的 Nicaea；與本站詩庫一致")],
                ver=vf("來歷") + "：見 " + L_HHH + "。",
                note="維基說，這首詩至今仍在許多基督教傳統中流傳；不論在會堂或網上，它邀請會眾一起讚美，這是教學上的詮釋。"),
            dict(zh="來擁戴主為王", en="Crown Him with Many Crowns", id="hymn_most_0056", rows=[
                ("題目", "Crown Him with Many Crowns（本站詩庫題中文「來擁戴主為王」）"),
                ("詞", "維基：1851 年的詩，詞由 Matthew Bridges 與 Godfrey Thring 所寫"),
                ("曲", "維基：Diademata，George Job Elvey 作；與本站詩庫一致"),
                ("特色", "維基：收入許多不同宗派的詩本")],
                ver=vf("來歷") + "：見 " + L_CROWN + "。",
                note="維基說，這首詩有兩個各六節的版本；收入許多宗派的詩本，說明同一首詩可以在不同傳統中共用。"),
        ],
        t41="站內兩首：同一首詩，不同場景",
        r41=[["聖哉三一（0102）", "為三一主日而寫；會堂與網上都能唱", "維基：Heber；1826 年出版", evc(1, [L_HHH])],
             ["來擁戴主為王（0056）", "收入許多宗派的詩本", "維基：1851 年；Diademata", evc(1, [L_CROWN])]],
        obs=[("直播是即時傳送。", "維基說，直播是即時或接近即時地傳送影像或聲音。", "l1"),
             ("網絡教會有不同看法。", "維基說，有些傳統認為網絡聚會不能取代面對面的聚會，也承認網絡能豐富信仰生活。", "l1"),
             ("同一首詩在不同場景。", "會堂與網上的唱法有何不同，是教學上的詮釋。", "l2")],
        l1="Streaming media、Live streaming、Webcast、Internet church、Projection screen、Contemporary worship music、Holy, Holy, Holy! Lord God Almighty、Crown Him with Many Crowns（英維基）；詩 19:4（和合本）。",
        l2="「同一首詩在不同場景」等教學說明；詩與網絡敬拜的對應。",
        l3="線上崇拜的授權細則；各平台的比較；影片；各教會對網絡敬拜的神學立場。",
        internal=[("D04-3-technology-digital-hymnody.html", "D04.3 科技與數碼聖詩（站內）"), ("D04-2-copyright-licensing.html", "D04.2 版權與授權（站內）"),
                  ("D02-4-sound-stage-technology.html", "D02.4 音響與舞台技術（站內）"), ("../prisms/prism_14_public.html", "十五看法 · 14 公共信仰（站內）"),
                  ("../prisms/prism_08_liturgy.html", "十五看法 · 08 禮儀（站內）"), ("../yt_library.html", "聖詩影音庫（站內）")],
        wiki=[("Streaming media", "Streaming_media"), ("Live streaming", "Live_streaming"), ("Webcast", "Webcast"), ("Internet church", "Online_church"), ("Projection screen", "Projection_screen"), ("Contemporary worship music", "Praise_and_worship_music"), ("Crown Him with Many Crowns", "Crown_Him_with_Many_Crowns")],
        card_name="網絡敬拜檢視卡（可列印）",
        terms=["串流 · Streaming", "直播 · Livestreaming", "網絡廣播 · Webcast", "網絡教會 · Internet church", "投影 · Projection", "多媒體 · Multimedia",
               "授權 · Licensing", "參與 · Participation", "平台 · Platform", "觀眾 · Audience"],
        bounds=["尚未有已核實的影片；請自行搜尋判斷。",
                "網絡敬拜有不同神學與牧養看法，本頁不評價任何立場。",
                '<span class="pending">待核</span> 線上崇拜的授權細則。'],
        f6=(("想", "練習 A：回想"), ("玩", "配對小遊戲"), ("說", "練習 B：討論"), ("備", "練習 C：備課")),
        ex=(("① 練習 A：回想 · 5 分鐘 · 個人", "回想一次你在網上參與崇拜（或看過別人參與）的經驗，寫下一個感受。", "我的一句話……"),
            ("② 配對小遊戲：這句話說的是什麼？", "答案取自 3.2 與維基 Streaming media、Live streaming、Webcast（第一層「可核對」）。"),
            ("③ 練習 B：小組討論 · 10 分鐘 · 小組", "怎樣讓網上的人不只是「看」，也能「唱」和「連結」？（討論，沒有標準答案）", "我們的討論記錄……"),
            ("④ 練習 C：備課 · 20 分鐘 · 教者", "設計一個 15 分鐘活動：列出一次線上崇拜前要檢查的事（影音、字幕、授權）。結尾說明：授權見 D04.2。"),
            '<a href="D04-2-copyright-licensing.html">打開 D04.2 版權與授權 →</a>',
            [("E01-1-church-history.html", "下一區 · 歷史", "E01.1 教會史", "歷史"),
             ("D04-3-technology-digital-hymnody.html", "同區 · 前科", "D04.3 科技與數碼聖詩", "數位"),
             ("D04-2-copyright-licensing.html", "延伸", "D04.2 版權與授權", "授權")]),
        qa=[("直播是什麼？", "即時或接近即時地傳送影像或聲音。"), ("網絡廣播是什麼？", "把單一內容傳給許多同時的觀眾。"),
            ("聖哉三一為哪個主日而寫？", "三一主日。"), ("本頁推薦平台嗎？", "不推薦。")],
        pairs=[("即時傳送影像或聲音", "直播"), ("經網絡傳給許多觀眾", "網絡廣播"), ("用網絡進行崇拜等活動", "網絡教會"),
               ("顯示投影影像的表面", "投影幕"), ("言語傳到地極", "詩 19:4")],
    )
    return mk(S)
