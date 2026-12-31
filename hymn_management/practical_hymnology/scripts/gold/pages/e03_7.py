# -*- coding: utf-8 -*-
from pagekit import *
from mini import mk

FILE = "E03-7-emotion-stress.html"

L_STRESS = W("英維基 Psychological stress", "Stress_(psychology)")
L_GRIEF = W("英維基 Grief", "Grief")
L_LAMENT = W("英維基 Lament", "Lament")
L_PS = W("英維基 Psalms", "Book_of_Psalms")
L_FIN = W("英維基 Finlandia", "Finlandia")
L_BSMS = W("英維基 Be Still, My Soul（消歧義）", "Be_Still,_My_Soul")
L_NEU = W("英維基 Georg Neumark", "Georg_Neumark")
B_PS42 = bib("詩 42:5", "Psalm 42:5")
B_1PET = bib("彼前 5:7", "1 Peter 5:7")

SAFETY = ("金級（AI 起草・自動檢查通過・未經人審）。<b>本科只談詩歌與情緒、壓力的學習，不是醫療、輔導、心理治療或危機處理的建議。</b>"
          "如果你或身邊的人正處於危險、嚴重的絕望或想傷害自己之中，請立刻聯絡牧者、醫生或當地專業人員與緊急服務；本站不列任何熱線，以免錯漏。")


def build():
    S = dict(
        code="E03.7", door="LIFE", zh="情緒與壓力", en="Emotion & Stress", type="LIFE 人生牧養型", typezh="人生牧養型",
        lens="看法 12 牧養 · 01 經文 · 09 教會", route="站內路線：人生議題（待編號）", note=SAFETY,
        lead="情緒與壓力人人都有。這一科只講五樣：壓力、哀傷、哀歌、安靜、求助；再用站內兩首詩，看看詩歌怎樣陪人度過情緒的起伏。",
        hook="我們唱「我靈鎮靜」的時候，曲調用的是西貝流士的〈芬蘭頌〉；維基的消歧義頁說，〈Be Still, My Soul〉是配上 Finlandia 的基督教詩歌。",
        w1=("Be still, my soul", "站內詩頁題為「我灵镇静」，標為 Kathrina von Schlegel（本站詩庫），曲 FINLANDIA。只引首句，不引全文。"),
        yt="Be+Still+My+Soul+Finlandia+hymn", ytname="Be Still, My Soul",
        w3=("我的心哪，你為何憂悶？為何在我裡面煩躁？應當仰望神，因他笑臉幫助我；我還要稱讚他。", "詩 42:5", B_PS42),
        w4=("Grief is the response to the loss of something deemed important, in particular the death of a person or animal to which a bond or affection was formed.",
            "哀傷是對失去重要事物的反應，特別是對與之建立了連繫或感情的人或動物之死。", L_GRIEF), w4name="哀傷",
        nb=[("E03.5 老與死", "人生的終點", "E03-5-ageing-death.html"), ("E03.6 苦難與盼望", "難處與盼望", "E03-6-suffering-hope.html"),
            ("E03.8 饒恕與感恩", "放下與感恩", "E03-8-forgiveness-gratitude.html"), ("E03.10 時間管理", "壓力與時間", "E03-10-time-management.html"),
            ("E03.11 心理健康", "需要專業時", "E03-11-mental-health-pastoral-care.html"), ("C01.4 詩篇", "詩篇的哀歌", "C01-4-psalms.html")],
        center="你在這裡 · 情緒與壓力", caption="情緒與壓力在人生門的牧養區：旁邊是老與死、苦難盼望、饒恕感恩、時間管理，也連到心理健康與詩篇。方塊都可以點。",
        intro=("<p><strong>情緒與壓力（Emotion &amp; Stress）</strong>這一科問的是：詩歌怎樣陪人度過情緒與壓力？維基說，壓力是情感上的緊張與壓迫感，少量的壓力可以有益，過多的壓力則可能損害健康；"
               "而詩篇中有大量的哀歌。本科只取五樣：<b>壓力、哀傷、哀歌、安靜、求助</b>。心理健康見 E03.11，苦難見 E03.6。</p>"),
        three=[("為什麼要學", "每個人都有情緒起伏；知道詩篇與詩歌怎樣表達哀傷與安靜，是一份陪伴，不是醫治。"),
               ("學完你能做什麼", "能說出維基怎樣定義壓力與哀傷；能說出哀歌是什麼；能讀詩 42:5 並寫下一句；知道自己什麼時候需要專業協助。"),
               ("這科不做什麼", "不替人診斷情緒或心理問題；不給輔導或治療的建議；不評論任何人的情緒。")],
        who=[("小白", "先讀開場詩的第一行，靜一靜，輕輕呼吸三次。"),
             ("教者", "用 4.1 的兩首詩，讓學員說說「這首詩怎樣陪我」。"),
             ("學者", "想核對，請看第 5 段與英維基各條目。")],
        f2=(("覺", "覺察情緒"), ("讀", "讀詩篇"), ("唱", "唱一首詩"), ("求", "必要時求助")),
        warn="情緒與壓力的難處，需要牧者、醫生或專業人員陪著走。本頁不是醫療、輔導或危機建議；如有危險或想傷害自己，請立刻聯絡當地專業人員與緊急服務。",
        t32="情緒與壓力五件事", r32intro="下表取自英維基；<b>只取最基本的事實</b>，不是心理學手冊。",
        tree=[("情緒", ["壓力", "哀傷"]), ("表達", ["哀歌", "安靜"]), ("經文", ["詩 42:5", "彼前 5:7"])],
        r31=[
            ["壓力<div class=\"en-s\">Stress</div>", "維基：情感上的緊張與壓迫感；少量可能有益，過量可能損害健康", "彼前 5:7", "—", evc(1, [L_STRESS, B_1PET])],
            ["哀傷<div class=\"en-s\">Grief</div>", "維基：對失去重要事物的反應；也有身體、社會與靈性等層面", "詩 42:5", "—", evc(1, [L_GRIEF, B_PS42])],
            ["哀歌<div class=\"en-s\">Lament</div>", "維基：對哀傷或悔恨的強烈表達，常以音樂、詩或歌的形式", "詩 42:5", "—", evc(1, [L_LAMENT, B_PS42])],
            ["詩篇<div class=\"en-s\">Psalms</div>", "維基：詩篇有讚美詩，也有個人與群體的哀歌", "詩 42:5", "—", evc(1, [L_PS, B_PS42])],
            ["安靜<div class=\"en-s\">Stillness</div>", "把詩 42:5 與〈我靈鎮靜〉連在一起，是詮釋", "詩 42:5", "我灵镇静", evc(2, [B_PS42, L_BSMS], "詮釋")],
        ],
        r32=[
            ["壓力", "維基：心理學上，壓力是情感上的緊張與壓迫；少量可有益，過量可增加健康風險", "彼前 5:7", "—", evc(1, [L_STRESS, B_1PET], "可核對")],
            ["Selye 的分類", "維基：Hans Selye（1974）提出四種壓力，包括良性壓力與不良壓力", "—", "—", evc(1, [L_STRESS], "可核對")],
            ["哀傷", "維基：哀傷是對失去的反應；bereavement 指失去的狀態；人在一生中會因各種失落而哀傷", "詩 42:5", "—", evc(1, [L_GRIEF, B_PS42], "可核對")],
            ["哀歌", "維基：哀歌是對哀傷的強烈表達；是人類最古老的寫作形式之一，各文化都有", "—", "—", evc(1, [L_LAMENT], "可核對")],
            ["詩篇", "維基：詩篇是希伯來宗教詩歌的合集，共 150 篇；有讚美詩、哀歌、感恩等類型", "詩 42:5", "—", evc(1, [L_PS, B_PS42], "可核對")],
        ],
        bound_h="界線：", bound_t="情緒與壓力的處理方式，需要因人而異，並尋求專業協助；本頁只引用維基的說明與詩的資料，不給任何診斷或建議。",
        cards=[
            dict(zh="我灵镇静", en="Be Still, My Soul", id="hymn_most_0165", rows=[
                ("題目", "Be Still, My Soul（本站詩庫）"),
                ("作者", "Kathrina von Schlegel（本站詩庫標記）"),
                ("曲", "FINLANDIA（本站詩庫）；維基：Finlandia 是西貝流士 1899 年的交響詩，1900 年修訂"),
                ("狀態", "維基只有消歧義頁，說明它是配上 Finlandia 的詩歌；詩本身待查")],
                ver=vf("曲調背景") + "：見 " + L_FIN + " 與 " + L_BSMS + "；<span class=\"ev l3\">待查證</span> 這首詩的寫作背景。",
                note="維基只說明 Finlandia 這首曲子與詩歌的配搭；詩的作者與寫作背景暫未核實，也不採用未經核實的說法。"),
            dict(zh="解憂歌", en="（本站詩庫未列英文題）", id="hymn_most_0114", rows=[
                ("題目", "解憂歌（本站詩庫）；英文題目本站未列"),
                ("作者", "Thomas Moore（本站詩庫標記）"),
                ("曲", "CONSOLATOR（本站詩庫）"),
                ("狀態", "這首詩暫無可核對的專條")],
                ver=vf("詩的背景") + "：<span class=\"ev l3\">待查證</span>",
                note="本站只列詩庫資料；詩的英文題目、作者與背景暫未核實，也不採用未經核實的說法。"),
        ],
        t41="站內兩首：陪人安靜的詩",
        r41=[["我灵镇静（0165）", "請求安靜的詩；曲調 Finlandia 有清楚的來歷", "維基：Finlandia 是西貝流士的曲子", evc(1, [L_FIN, L_BSMS])],
             ["解憂歌（0114）", "標題表達解憂；詩本身待查", "詩庫資料；背景待查", evc(3, [], "待查證")]],
        obs=[("詩篇有大量哀歌。", "維基說詩篇包括個人與群體的哀歌；詩 42:5 是其中一例，連結是詮釋。", "l2"),
             ("曲子可以配上詩歌。", "維基說 Finlandia 原是交響詩，詩歌是配上這首曲子。", "l1"),
             ("詩歌是陪伴，不是治療。", "本科不把詩歌當成治療；需要時請找專業人員。", "l3")],
        l1="Stress (psychology)、Grief、Lament、Psalms、Finlandia、Be Still My Soul（消歧義）、Georg Neumark（英維基）；詩 42:5、彼前 5:7（和合本）。",
        l2="「詩歌是陪伴」等教學說明；詩與情緒壓力的對應。",
        l3="兩首詩的作者與寫作背景；情緒與壓力的處理方法；影片；教學的課時安排。",
        internal=[("E03-6-suffering-hope.html", "E03.6 苦難與盼望（站內）"), ("E03-11-mental-health-pastoral-care.html", "E03.11 心理健康（站內）"),
                  ("C01-4-psalms.html", "C01.4 詩篇（站內）"), ("../prisms/prism_01_scripture.html", "十五看法 · 01 經文（站內）"),
                  ("../prisms/prism_12_pastoral.html", "十五看法 · 12 牧養（站內）"), ("../yt_library.html", "聖詩影音庫（站內）")],
        wiki=[("Stress (psychology)", "Stress_(psychology)"), ("Grief", "Grief"), ("Lament", "Lament"), ("Psalms", "Book_of_Psalms"),
              ("Finlandia", "Finlandia")],
        card_name="情緒與壓力檢視卡（可列印）",
        terms=["壓力 · Stress", "哀傷 · Grief", "哀歌 · Lament", "安靜 · Stillness", "呼吸 · Breathing", "陪伴 · Companionship",
               "詩篇 · Psalms", "盼望 · Hope", "專業協助 · Professional help", "牧者 · Pastor"],
        bounds=["尚未有已核實的影片；請自行搜尋判斷。",
                "情緒與壓力的處理，本站不作裁決，也不給輔導與治療建議。",
                '<span class="pending">待核</span> 兩首詩的作者與寫作背景。'],
        f6=(("靜", "練習 A：靜一靜"), ("玩", "配對小遊戲"), ("說", "練習 B：討論"), ("備", "練習 C：備課")),
        ex=(("① 練習 A：靜一靜 · 5 分鐘 · 個人", "讀詩 42:5 一遍，輕輕呼吸三次，寫下一句：我現在的心情是什麼？（不需要分享）", "我的一句話……"),
            ("② 配對小遊戲：這句話說的是什麼？", "答案取自 3.2 與維基 Grief、Lament、Psalms（第一層「可核對」）。"),
            ("③ 練習 B：小組討論 · 10 分鐘 · 小組", "詩篇為什麼有那麼多哀歌？教會怎樣讓人安全地表達情緒？（討論，沒有標準答案）", "我們的討論記錄……"),
            ("④ 練習 C：備課 · 20 分鐘 · 教者", "設計一個 15 分鐘活動：用詩 42:5 與〈我灵镇静〉，帶學員安靜聆聽。結尾說明：本頁不是輔導，需要時請找牧者或專業人員。"),
            '<a href="E03-11-mental-health-pastoral-care.html">打開 E03.11 心理健康 →</a>',
            [("E03-8-forgiveness-gratitude.html", "同區 · 下一科", "E03.8 饒恕與感恩", "放下與感恩"),
             ("E03-6-suffering-hope.html", "同區 · 前科", "E03.6 苦難與盼望", "難處與盼望"),
             ("E03-11-mental-health-pastoral-care.html", "同區 · 需要時", "E03.11 心理健康", "需要專業時")]),
        qa=[("維基說少量壓力可能怎樣？", "可能有益。"), ("哀歌是什麼？", "對哀傷的強烈表達。"),
            ("詩篇共有多少篇（猶太與西方基督教傳統）？", "150 篇。"), ("Finlandia 是誰的作品？", "西貝流士。")],
        pairs=[("對失去的反應", "哀傷"), ("對哀傷的強烈表達", "哀歌"), ("詩篇的篇數", "150"),
               ("Finlandia 的作曲家", "西貝流士"), ("詩 42:5 要仰望的是", "神")],
    )
    return mk(S)
