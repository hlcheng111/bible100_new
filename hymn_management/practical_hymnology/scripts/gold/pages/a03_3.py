# -*- coding: utf-8 -*-
from pagekit import *
from mini import mk

FILE = "A03-3-ensemble-band.html"

L_ENS = W("英維基 Musical ensemble", "Musical_ensemble")
L_CH = W("英維基 Chamber music", "Chamber_music")
L_ORCH = W("英維基 Orchestra", "Orchestra")
L_BRASS = W("英維基 Brass band", "Brass_band")
L_CWM = W("英維基 Contemporary worship music", "Praise_and_worship_music")
L_CROWN = W("英維基 Crown Him with Many Crowns", "Crown_Him_with_Many_Crowns")
L_HHH = W("英維基 Holy, Holy, Holy!", "Holy,_Holy,_Holy")
B_1CH = bib("代上 16:42", "1 Chronicles 16:42")


def build():
    S = dict(
        code="A03.3", door="MUSIC", zh="合奏與樂隊", en="Ensemble & Band", type="MUSIC 音樂技術型", typezh="音樂技術型",
        lens="看法 04 音樂 · 09 教會", route="站內路線：音樂技術（待編號）",
        lead="合奏是一群人把聲音合在一起。這一科只講五樣：合奏團體、室內樂、管弦樂團、銅管樂隊、敬拜樂隊；再用站內兩首詩，看看合奏可以怎樣陪伴一首詩。",
        hook="我們唱「来拥戴主为王」的時候，曲調叫 DIADEMATA；維基說，這首詩 1851 年出版，配的是 George Job Elvey 爵士寫的曲調。",
        w1=("Crown Him with many crowns", "站內詩頁題為「来拥戴主为王」，曲 DIADEMATA（本站詩庫）。只引首句，不引全文。"),
        yt="Crown+Him+with+Many+Crowns+Diademata+brass+organ", ytname="Crown Him with Many Crowns",
        w3=("希幔、耶杜頓同著他們吹號、敲鈸，大發響聲，並用別的樂器隨著歌頌神。", "代上 16:42", B_1CH),
        w4=("A musical ensemble, also known as a music group, musical group, or band, is a group of people who perform instrumental and/or vocal music, with the ensemble typically known by a distinct name.",
            "合奏團體，也稱音樂團體或樂隊，是一群演奏樂器或歌唱的人，通常有一個固定的名稱。", L_ENS), w4name="合奏團體",
        nb=[("A03.1 鋼琴與風琴", "鍵盤的伴奏", "A03-1-piano-organ.html"), ("A03.2 其他樂器", "各種樂器", "A03-2-other-instruments.html"),
            ("A04 編曲與配樂", "怎樣改編", "A04-arranging-accompaniment.html"), ("A02.3 指揮", "帶領合奏", "A02-3-conducting.html"),
            ("D02.2 敬拜團", "當代的帶領", "D02-2-worship-team.html"), ("D02.3 樂隊與伴奏", "崇拜的樂隊", "D02-3-band-accompaniment.html")],
        center="你在這裡 · 合在一起", caption="合奏與樂隊在音樂門的技術區：旁邊是鋼琴與風琴、其他樂器、編曲，也連到指揮、敬拜團與樂隊伴奏。方塊都可以點。",
        intro=("<p><strong>合奏與樂隊（Ensemble &amp; Band）</strong>這一科問的是：一群人的聲音怎樣合在一起？維基說，合奏團體是一群演奏樂器或歌唱的人，通常有固定的名稱；"
               "代上 16:42 記載有人吹號、敲鈸、用別的樂器歌頌神。本科只取五樣：<b>合奏團體、室內樂、管弦樂團、銅管樂隊、敬拜樂隊</b>。其他樂器見 A03.2，指揮見 A02.3。</p>"),
        three=[("為什麼要學", "知道合奏有哪些常見的組合，才能為一首詩選擇適合的伴奏，也才知道團隊裡每個人的位置。"),
               ("學完你能做什麼", "能說出合奏團體的意思；能說出室內樂與管弦樂團的不同；能說出銅管樂隊是什麼；能說出敬拜樂隊常見的樂器。"),
               ("這科不做什麼", "不教各種樂器的演奏；不替教會編排樂隊的人選；不評論各教會的樂隊形式。")],
        who=[("小白", "先讀代上 16:42，數一數裡面提到幾種聲音。"),
             ("教者", "用 4.1 的兩首詩，讓學員說說「這首詩適合小組還是大團體伴奏」。"),
             ("學者", "想核對，請看第 5 段與英維基各條目。")],
        f2=(("聽", "聽合奏"), ("分", "分聲部"), ("合", "合在一起"), ("讓", "讓會眾唱")),
        warn="合奏的形式沒有唯一的標準；各教會的條件不同，本頁只列維基的基本事實，不評各教會的做法。",
        t32="合奏與樂隊五件事", r32intro="下表取自英維基；<b>只取最基本的事實</b>，不是編制手冊。",
        tree=[("團體", ["合奏", "室內樂"]), ("大型", ["管弦樂團", "銅管樂隊"]), ("教會", ["敬拜樂隊", "會眾"])],
        r31=[
            ["合奏團體<div class=\"en-s\">Musical ensemble</div>", "維基：一群演奏樂器或歌唱的人，通常有固定的名稱", "代上 16:42", "来拥戴主为王", evc(1, [L_ENS, B_1CH])],
            ["室內樂<div class=\"en-s\">Chamber music</div>", "維基：為小組樂器而作，通常每個聲部一人，不同於管弦樂", "—", "—", evc(1, [L_CH])],
            ["管弦樂團<div class=\"en-s\">Orchestra</div>", "維基：大型樂器合奏，有弦樂、木管、銅管、敲擊四個組", "—", "—", evc(1, [L_ORCH])],
            ["銅管樂隊<div class=\"en-s\">Brass band</div>", "維基：以銅管樂器為主，通常加上敲擊的樂隊", "—", "—", evc(1, [L_BRASS])],
            ["合奏要互相配搭", "代上 16:42 的人一起吹號、敲鈸，連到今日的合奏，是詮釋", "代上 16:42", "来拥戴主为王", evc(2, [B_1CH], "詮釋")],
        ],
        r32=[
            ["合奏團體", "維基：可以只有器樂，也可以只有人聲，也可以兩者都有；例如爵士四重奏、樂團、合唱團", "—", "—", evc(1, [L_ENS], "可核對")],
            ["室內樂", "維基：為能坐進宮廷房間的小組而作；稱為「朋友的音樂」；超過 100 年來，主要由業餘者在家中演奏", "—", "—", evc(1, [L_CH], "可核對")],
            ["管弦樂團的大小", "維基：完整的西方樂團約 70 至 100 多人；室內樂團通常不超過約 50 人", "—", "—", evc(1, [L_ORCH], "可核對")],
            ["銅管樂隊", "維基：以銅管為主；加入木管的團體，可稱軍樂隊、管樂隊等", "—", "—", evc(1, [L_BRASS], "可核對")],
            ["敬拜樂隊", "維基：當代敬拜歌常由敬拜樂隊領奏，吉他或鋼琴領奏", "—", "—", evc(1, [L_CWM], "可核對")],
        ],
        bound_h="不作裁決：", bound_t="教會應該用什麼規模與形式的樂隊，各傳統與各教會不同；維基只說明合奏團體是什麼，本頁不替任何教會定論。",
        cards=[
            dict(zh="来拥戴主为王", en="Crown Him with Many Crowns", id="hymn_most_0056", rows=[
                ("題目", "Crown Him with Many Crowns（本站詩庫題中文「来拥戴主为王」）"),
                ("詞", "Matthew Bridges（本站詩庫）；維基：1851 年的詩，詞由 Bridges 與 Godfrey Thring 所寫"),
                ("曲", "DIADEMATA，George Job Elvey（維基）"),
                ("狀態", "維基有專條，可核對")],
                ver=vf("詞與曲的來歷") + "：見 " + L_CROWN + "。",
                note="維基說，這首詩 1851 年出版，共 12 節，有兩個各 6 節的版本；曲調是 Elvey 爵士的 Diademata。"),
            dict(zh="聖哉三一", en="Holy, Holy, Holy! Lord God Almighty", id="hymn_most_0102", rows=[
                ("題目", "Holy, Holy, Holy! Lord God Almighty（本站詩庫題中文「聖哉三一」）"),
                ("詞", "Reginald Heber（維基）"),
                ("曲", "NICAEA，John Bacchus Dykes（維基）"),
                ("狀態", "維基有專條，可核對")],
                ver=vf("詞與曲的來歷") + "：見 " + L_HHH + "。",
                note="維基說，詩寫給三一主日使用，詩人去世後的 1826 年首次出版；曲調 Nicaea 見於《古今聖詩》。"),
        ],
        t41="站內兩首：合奏怎樣陪伴一首詩",
        r41=[["来拥戴主为王（0056）", "宏大的詩，可由大型合奏伴奏（詮釋，本站未核實各教會的做法）", "維基：1851 年；曲調 Diademata", evc(2, [L_CROWN], "詮釋")],
             ["聖哉三一（0102）", "莊嚴的詩，可由小組或大團體伴奏（詮釋）", "維基：Heber 詞；Dykes 曲 Nicaea", evc(2, [L_HHH], "詮釋")]],
        obs=[("合奏是人的合作。", "維基說，合奏團體是一群有固定名稱的人；代上 16:42 記載有人一起吹號、敲鈸。", "l1"),
             ("不同的合奏有不同的大小。", "維基說，室內樂每部一人，管弦樂團可到 70 至 100 多人。", "l1"),
             ("伴奏要為會眾服務。", "把合奏連到會眾歌唱的目的，是教學上的詮釋，不是維基的記載。", "l2")],
        l1="Musical ensemble、Chamber music、Orchestra、Brass band、Contemporary worship music、Crown Him with Many Crowns、Holy Holy Holy（英維基）；代上 16:42（和合本）。",
        l2="「伴奏要為會眾服務」等教學說明；詩與合奏的對應。",
        l3="兩首詩在各教會的伴奏做法；影片；教學的課時安排。",
        internal=[("A03-2-other-instruments.html", "A03.2 其他樂器（站內）"), ("A02-3-conducting.html", "A02.3 指揮（站內）"),
                  ("D02-2-worship-team.html", "D02.2 敬拜團（站內）"), ("../prisms/prism_04_music.html", "十五看法 · 04 音樂（站內）"),
                  ("../prisms/prism_09_church.html", "十五看法 · 09 教會（站內）"), ("../yt_library.html", "聖詩影音庫（站內）")],
        wiki=[("Musical ensemble", "Musical_ensemble"), ("Chamber music", "Chamber_music"), ("Orchestra", "Orchestra"), ("Brass band", "Brass_band"),
              ("Contemporary worship music", "Praise_and_worship_music"), ("Crown Him with Many Crowns", "Crown_Him_with_Many_Crowns"),
              ("Holy, Holy, Holy!", "Holy,_Holy,_Holy")],
        card_name="合奏與樂隊檢視卡（可列印）",
        terms=["合奏 · Ensemble", "樂隊 · Band", "室內樂 · Chamber music", "管弦樂團 · Orchestra", "銅管樂隊 · Brass band", "敬拜樂隊 · Worship band",
               "聲部 · Part", "指揮 · Conductor", "平衡 · Balance", "配搭 · Cooperation"],
        bounds=["尚未有已核實的影片；請自行搜尋判斷。",
                "各教會樂隊的規模與形式，本站不作裁決。",
                '<span class="pending">待核</span> 兩首詩在各教會的伴奏做法。'],
        f6=(("聽", "練習 A：數聲音"), ("玩", "配對小遊戲"), ("說", "練習 B：討論"), ("備", "練習 C：備課")),
        ex=(("① 練習 A：數聲音 · 5 分鐘 · 個人", "讀代上 16:42，數一數裡面提到幾種聲音，寫下哪一種最容易被忽略。", "我的一句話……"),
            ("② 配對小遊戲：這句話說的是什麼？", "答案取自 3.2 與維基 Musical ensemble、Chamber music、Orchestra（第一層「可核對」）。"),
            ("③ 練習 B：小組討論 · 10 分鐘 · 小組", "合奏時，怎樣讓每個人都聽得見彼此，也讓會眾聽得見歌詞？（討論，沒有標準答案）", "我們的討論記錄……"),
            ("④ 練習 C：備課 · 20 分鐘 · 教者", "設計一個 15 分鐘活動：用代上 16:42 與〈来拥戴主为王〉，帶學員討論「一群人怎樣合在一起」。結尾說明：各教會的做法不同，請以教會的安排為準。"),
            '<a href="A02-3-conducting.html">打開 A02.3 指揮 →</a>',
            [("A04-arranging-accompaniment.html", "同區 · 下一科", "A04 編曲與配樂", "怎樣改編"),
             ("A03-2-other-instruments.html", "同區 · 前科", "A03.2 其他樂器", "各種樂器"),
             ("D02-2-worship-team.html", "同區 · 延伸", "D02.2 敬拜團", "當代的帶領")]),
        qa=[("維基說合奏團體通常有什麼？", "一個固定的名稱。"), ("室內樂通常每個聲部有幾人？", "一人。"),
            ("管弦樂團有哪四個組？", "弦樂、木管、銅管、敲擊。"), ("〈聖哉三一〉的曲調叫什麼？", "Nicaea。")],
        pairs=[("一群演奏或歌唱的人", "合奏團體"), ("每個聲部通常一人的音樂", "室內樂"), ("有弦樂、木管、銅管、敲擊四個組", "管弦樂團"),
               ("以銅管為主的樂隊", "銅管樂隊"), ("常帶領當代敬拜歌的團體", "敬拜樂隊")],
    )
    return mk(S)
