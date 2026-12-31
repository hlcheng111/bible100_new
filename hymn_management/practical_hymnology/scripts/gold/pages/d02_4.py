# -*- coding: utf-8 -*-
from pagekit import *
from mini import mk

FILE = "D02-4-sound-stage-technology.html"

L_SRS = W("英維基 Sound reinforcement system", "Sound_reinforcement_system")
L_MIX = W("英維基 Mixing console", "Mixing_console")
L_MIC = W("英維基 Microphone", "Microphone")
L_HGTA = W("英維基 How Great Thou Art", "How_Great_Thou_Art")
L_PTL = W("英維基 Praise to the Lord, the Almighty", "Praise_to_the_Lord,_the_Almighty")
B_1COR149 = bib("林前 14:9", "1 Corinthians 14:9")


def build():
    S = dict(
        code="D02.4", door="WORSHIP", zh="音響與舞台技術", en="Sound and Stage Technology", type="WORSHIP 教會禮儀型", typezh="教會禮儀型",
        lens="看法 08 禮儀 · 15 創作", route="站內路線：福音與宣教（待編號）",
        lead="音響不是為了聲音大，而是為了讓人聽得明白。這一科只講五樣：音響系統、混音台、麥克風、歌詞投影、聽得明白；再用站內兩首詩，看看大聚會裡詩歌怎樣被聽見。",
        hook="我們唱「祢真偉大」的時候，維基說，這首詩因為 Billy Graham 的大型佈道會而廣為人知。",
        w1=("How Great Thou Art", "站內詩頁題為「祢真偉大」，曲 HOW GREAT THOU ART（本站詩庫）。英文版是 1949 年的意譯，可能仍受版權保護，所以只列標題，不引歌詞。"),
        yt="church+sound+system+mixer+basics+worship", ytname="教會音響基本認識",
        w3=("你們也是如此，舌頭若不說容易明白的話，怎能知道所說的是什麼呢？這就是向空說話了。", "林前 14:9", B_1COR149),
        w4=("A sound reinforcement system makes live or pre-recorded sounds louder and may also distribute those sounds to a larger or more distant audience.",
            "擴音系統把現場或預錄的聲音變大，也把聲音傳給更大或更遠的聽眾。", L_SRS), w4name="擴音系統",
        nb=[("D02.3 樂隊與伴奏", "聲音的來源", "D02-3-band-accompaniment.html"), ("D02.5 排練", "一起練", "D02-5-rehearsal.html"),
            ("D02.7 團隊合作", "與影音團隊配合", "D02-7-teamwork.html"), ("D04.3 科技與數碼聖詩", "數碼工具", "D04-3-technology-digital-hymnody.html"),
            ("D04.4 多媒體與網絡敬拜", "多媒體", "D04-4-multimedia-online-worship.html"), ("D04.2 版權與授權", "歌詞投影的版權", "D04-2-copyright-licensing.html")],
        center="你在這裡 · 音響與舞台技術", caption="音響與舞台技術在教會門的事奉區：旁邊是樂隊、排練、團隊合作，也連到數碼聖詩、多媒體與版權。方塊都可以點。",
        intro=("<p><strong>音響與舞台技術（Sound and Stage Technology）</strong>這一科問的是：音響與投影怎樣幫助會眾聽明白、唱出來？"
               "林前 14:9 說：「舌頭若不說容易明白的話，怎能知道所說的是什麼呢？」本科只取五樣：<b>音響系統、混音台、麥克風、歌詞投影、聽得明白</b>。多媒體見 D04.4，版權見 D04.2。</p>"),
        three=[("為什麼要學", "音響做得好，會眾聽得清楚、唱得安心；做得不好，聲音大卻聽不明白，反而成了阻礙。"),
               ("學完你能做什麼", "能說出擴音系統由哪幾樣組成；能說出混音台與麥克風各做什麼；能說出為什麼「聽得明白」比「聲音大」重要。"),
               ("這科不做什麼", "不教設備操作的細節；不推薦任何品牌；不替任何教會定音響的規格。")],
        who=[("小白", "先坐在會堂不同位置聽一次，說說哪裡聽得最清楚。"),
             ("教者", "用 4.1 的兩首詩，讓學員說說「這首詩在大聚會裡怎樣才唱得整齊」。"),
             ("學者", "想核對，請看第 5 段與英維基各條目。")],
        f2=(("聽", "聽現場"), ("調", "調聲音"), ("看", "看歌詞"), ("問", "問會眾")),
        warn="音響與投影的做法，各教會因場地、設備與人手而不同；本頁只列維基的基本事實，不是設備操作手冊，也不推薦任何品牌。",
        t32="音響與舞台五件事", r32intro="下表取自英維基；<b>只取最基本的事實</b>，不是音響教材。",
        tree=[("音響", ["系統", "混音"]), ("輸入", ["麥克風", "歌詞"]), ("詩例", ["大聚會", "清楚"])],
        r31=[
            ["擴音系統<div class=\"en-s\">Sound reinforcement system</div>", "維基：由麥克風、訊號處理器、放大器與喇叭組成，由混音台控制，把聲音變大並傳給更遠的聽眾", "林前 14:9", "祢真偉大", evc(1, [L_SRS, B_1COR149])],
            ["混音台<div class=\"en-s\">Mixing console</div>", "維基：把多個音訊訊號混合的電子設備，用於錄音與擴音系統", "—", "—", evc(1, [L_MIX])],
            ["麥克風<div class=\"en-s\">Microphone</div>", "維基：把聲音轉成電訊號的轉換器", "—", "—", evc(1, [L_MIC])],
            ["歌詞投影", "把歌詞投在螢幕上讓會眾看見；本頁暫無可核對的專條，也不推薦任何軟體", "—", "—", evc(3, [], "待查證")],
            ["聽得明白", "林前 14:9 說話要容易明白；連到音響的目的是讓人聽明白，是教學上的詮釋", "林前 14:9", "—", evc(2, [B_1COR149], "詮釋")],
        ],
        r32=[
            ["系統可大可小", "維基：擴音系統可以像演唱會那樣複雜，也可以只是一支麥克風接一個小喇叭", "—", "—", evc(1, [L_SRS], "可核對")],
            ["輸入來源", "維基：混音台的輸入包括麥克風、電子樂器訊號與預錄的聲音", "—", "—", evc(1, [L_MIX], "可核對")],
            ["常見的麥克風", "維基：最常見的有動圈式、電容式與接觸式", "—", "—", evc(1, [L_MIC], "可核對")],
            ["回授<div class=\"en-s\">Feedback</div>", "維基：回授抑制器偵測不想要的回授，自動抑制；回授會產生刺耳的聲音", "—", "—", evc(1, [L_SRS], "可核對")],
            ["「祢真偉大」的背景", "維基：1885 年瑞典 Boberg 的詩，1949 年 Hine 的英文意譯；由 Billy Graham 的佈道會廣為流傳", "—", "祢真偉大", evc(1, [L_HGTA], "可核對")],
        ],
        bound_h="界線：", bound_t="各教會的音響與投影做法不同，本頁不推薦任何品牌或軟體；只取維基的基本事實，不是設備操作手冊。「歌詞投影」暫無可核對的專條，標為待查證。",
        cards=[
            dict(zh="祢真偉大", en="How Great Thou Art", id="hymn_most_0105", rows=[
                ("題目", "How Great Thou Art（本站詩庫題中文「祢真偉大」）"),
                ("原詩", "瑞典文 O Store Gud，1885 年，Carl Boberg（維基）"),
                ("英文版", "1949 年，Stuart K. Hine 的意譯（維基）"),
                ("流傳", "維基：由 Billy Graham 的佈道會中廣為流傳")],
                ver=vf("來歷") + "：見 " + L_HGTA + "。",
                note="維基只說明這首詩的來歷與流傳；沒有談音響。大聚會需要擴音，是教學上的提醒，各教會做法不同。"),
            dict(zh="赞美全能神", en="Praise to the Lord, the Almighty", id="hymn_most_0109", rows=[
                ("題目", "Praise to the Lord, the Almighty（本站詩庫題中文「赞美全能神」）"),
                ("原詩", "德文 Lobe den Herren，Joachim Neander，1680 年（維基）"),
                ("英譯", "Catherine Winkworth，1863 年（維基）"),
                ("內容", "維基：詞意譯詩 103 與詩 150")],
                ver=vf("來歷") + "：見 " + L_PTL + "。",
                note="維基只說明來歷與詩篇的關係；沒有談音響。這首詩的歌詞能被聽明白，是教學上的提醒。"),
        ],
        t41="站內兩首：詩歌怎樣被聽見",
        r41=[["祢真偉大（0105）", "在大型聚會中廣為流傳；維基沒有談音響", "維基：Billy Graham 佈道會", evc(1, [L_HGTA])],
             ["赞美全能神（0109）", "意譯詩 103、詩 150；維基沒有談音響", "維基：Neander 德文詞，Winkworth 英譯", evc(1, [L_PTL])]],
        obs=[("音響是一個系統。", "維基說，擴音系統由麥克風、處理器、放大器、喇叭與混音台組成。", "l1"),
             ("系統可大可小。", "維基說，擴音系統可以很複雜，也可以只有一支麥克風。", "l1"),
             ("目的是讓人聽明白。", "把林前 14:9 連到音響的目的，是教學上的詮釋，不是維基的記載。", "l2")],
        l1="Sound reinforcement system、Mixing console、Microphone、How Great Thou Art、Praise to the Lord, the Almighty（英維基）；林前 14:9（和合本）。",
        l2="「音響的目的是讓人聽明白」等教學說明；詩與音響練習的對應。",
        l3="歌詞投影的做法；各教會設備與操作；影片；教學的課時安排。",
        internal=[("D02-3-band-accompaniment.html", "D02.3 樂隊與伴奏（站內）"), ("D02-7-teamwork.html", "D02.7 團隊合作（站內）"),
                  ("D04-4-multimedia-online-worship.html", "D04.4 多媒體與網絡敬拜（站內）"), ("../prisms/prism_08_liturgy.html", "十五看法 · 08 禮儀（站內）"),
                  ("../prisms/prism_15_making.html", "十五看法 · 15 創作（站內）"), ("../yt_library.html", "聖詩影音庫（站內）")],
        wiki=[("Sound reinforcement system", "Sound_reinforcement_system"), ("Mixing console", "Mixing_console"), ("Microphone", "Microphone"), ("How Great Thou Art", "How_Great_Thou_Art"), ("Praise to the Lord, the Almighty", "Praise_to_the_Lord,_the_Almighty")],
        card_name="音響與舞台檢視卡（可列印）",
        terms=["音響 · Sound system", "擴音 · Sound reinforcement", "混音台 · Mixing console", "麥克風 · Microphone", "喇叭 · Loudspeaker", "放大器 · Amplifier",
               "回授 · Feedback", "歌詞投影 · Lyric projection", "舞台 · Stage", "技術團隊 · Tech team"],
        bounds=["尚未有已核實的影片；請自行搜尋判斷。",
                "本頁不推薦任何品牌或軟體。",
                '<span class="pending">待核</span> 歌詞投影的做法。'],
        f6=(("聽", "練習 A：聽現場"), ("玩", "配對小遊戲"), ("說", "練習 B：討論"), ("備", "練習 C：備課")),
        ex=(("① 練習 A：聽現場 · 5 分鐘 · 個人", "在會堂三個不同的位置各聽一句，寫下哪裡最清楚、哪裡最不清楚。", "我的一句話……"),
            ("② 配對小遊戲：這句話說的是什麼？", "答案取自 3.2 與維基 Sound reinforcement system、Mixing console、Microphone（第一層「可核對」）。"),
            ("③ 練習 B：小組討論 · 10 分鐘 · 小組", "為了讓會眾聽明白歌詞，我們的音響與投影還有什麼可以改進？（討論，沒有標準答案）", "我們的討論記錄……"),
            ("④ 練習 C：備課 · 20 分鐘 · 教者", "設計一個 15 分鐘活動：帶學員在會堂走一圈，找出聽得最清楚與最不清楚的位置，並說明可能原因。結尾說明：各教會設備不同。"),
            '<a href="D04-4-multimedia-online-worship.html">打開 D04.4 多媒體與網絡敬拜 →</a>',
            [("D02-5-rehearsal.html", "同區 · 下一科", "D02.5 排練", "一起練"),
             ("D02-3-band-accompaniment.html", "同區 · 前科", "D02.3 樂隊與伴奏", "聲音的來源"),
             ("D04-4-multimedia-online-worship.html", "延伸", "D04.4 多媒體與網絡敬拜", "多媒體")]),
        qa=[("擴音系統由什麼組成？", "麥克風、訊號處理器、放大器、喇叭，由混音台控制。"), ("混音台做什麼？", "把多個音訊訊號混合。"),
            ("音響的目的是什麼？", "讓人聽得明白（教學詮釋）。"), ("本頁推薦品牌嗎？", "不推薦。")],
        pairs=[("把聲音變大並傳給更遠的聽眾", "擴音系統"), ("混合多個音訊訊號", "混音台"), ("把聲音轉成電訊號", "麥克風"),
               ("不想要的刺耳聲音", "回授"), ("O Store Gud 的作者", "Carl Boberg")],
    )
    return mk(S)
