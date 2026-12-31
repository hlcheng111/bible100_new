# -*- coding: utf-8 -*-
from pagekit import *
from mini import mk

FILE = "D02-6-leadership-training.html"

L_MENTOR = W("英維基 Mentorship", "Mentorship")
L_DISC = W("英維基 Disciple (Christianity)", "Discipleship")
L_CANTOR = W("英維基 Cantor (Christianity)", "Cantor_(church)")
L_PREC = W("英維基 Precentor", "Precentor")
L_VOC = W("英維基 Vocation", "Vocation")
L_FRH = W("英維基 Frances Ridley Havergal", "Frances_Ridley_Havergal")
B_2TIM22 = bib("提後 2:2", "2 Timothy 2:2")


def build():
    S = dict(
        code="D02.6", door="WORSHIP", zh="領袖培訓", en="Leadership Training", type="WORSHIP 教會禮儀型", typezh="教會禮儀型",
        lens="看法 12 牧養 · 13 教育", route="站內路線：福音與宣教（待編號）",
        lead="聖樂事奉不能只靠一個人。這一科只講五樣：把所學交托給別人、指導、門徒、聖樂領唱者、呼召；再用站內兩首詩，看看事奉者的祈禱與委身。",
        hook="我們唱「主，懇求你向我說話」的時候，維基說，作者 Havergal 的這首詩，被列為她比較重要的詩歌之一。",
        w1=("Lord, speak to me, that I may speak", "站內詩頁題為「主，懇求你向我說話」，曲 CAN（本站詩庫）。Havergal 為十九世紀英國詩人，此句屬公有領域，只引首句。"),
        yt="church+music+ministry+leadership+training+worship+leader", ytname="聖樂事奉者培育",
        w3=("你在許多見證人面前聽見我所傳的，這些言語要交托那忠心能教導別人的人。", "提後 2:2", B_2TIM22),
        w4=("A mentor is someone who teaches or gives help and advice to a less experienced and often younger person.",
            "導師，是教導、幫助並指點較沒經驗、也常常較年輕的人的人。", L_MENTOR), w4name="導師",
        nb=[("D02.5 排練", "實習的場合", "D02-5-rehearsal.html"), ("D02.7 團隊合作", "與團隊共事", "D02-7-teamwork.html"),
            ("D02.2 敬拜團", "團隊", "D02-2-worship-team.html"), ("D01.4 領詩", "領唱", "D01-4-song-leading.html"),
            ("D02.9 會眾音樂教育", "教導會眾", "D02-9-congregational-music-education.html"), ("E03.9 品格與領導", "品格", "E03-9-character-leadership.html")],
        center="你在這裡 · 領袖培訓", caption="領袖培訓在教會門的事奉區：旁邊是排練、團隊合作、敬拜團隊，也連到帶領會眾唱詩、會眾音樂教育與品格。方塊都可以點。",
        intro=("<p><strong>領袖培訓（Leadership Training）</strong>這一科問的是：聖樂事奉者怎樣被培育，又怎樣培育下一代？"
               "提後 2:2 說：「這些言語要交托那忠心能教導別人的人」。本科只取五樣：<b>交托、導師、門徒、領唱者、呼召</b>。團隊合作見 D02.7，品格見 E03.9。</p>"),
        three=[("為什麼要學", "一個人事奉得再好，離開了就斷了；培育別人，事奉才能延續。"),
               ("學完你能做什麼", "能說出導師與門徒的基本意思；能說出聖樂領唱者在教會歷史上的角色；能想出一位可以栽培的人。"),
               ("這科不做什麼", "不替教會定培訓課程；不評價任何人是否適合當領袖；不用管理學理論替代信仰的呼召。")],
        who=[("小白", "先想一位曾經教過你的人，記下他教你的一件事。"),
             ("教者", "用 4.1 的兩首詩，讓學員說說「事奉者需要怎樣的祈禱」。"),
             ("學者", "想核對，請看第 5 段與英維基各條目。")],
        f2=(("看", "看榜樣"), ("學", "跟著學"), ("試", "試著做"), ("傳", "交給人")),
        warn="領袖的培育方式，各教會因傳統、規模與人手而不同；本頁只列維基的基本事實與經文，不替任何教會定培訓課程。",
        t32="領袖培訓五件事", r32intro="下表取自英維基與經文；<b>只取最基本的事實</b>，不是培訓課程。",
        tree=[("培育", ["交托", "導師"]), ("身份", ["門徒", "領唱"]), ("詩例", ["祈禱", "委身"])],
        r31=[
            ["交托<div class=\"en-s\">Passing on</div>", "提後 2:2：把所聽見的交托給忠心、能教導別人的人", "提後 2:2", "主，懇求你向我說話", evc(1, [B_2TIM22])],
            ["導師<div class=\"en-s\">Mentor</div>", "維基：教導、幫助並指點較沒經驗者的人；導師不一定比對方資深，重點是有經驗可供學習", "—", "—", evc(1, [L_MENTOR])],
            ["門徒<div class=\"en-s\">Disciple</div>", "維基：基督徒的門徒是耶穌的委身跟隨者；古代的門徒是刻意的學徒關係，會模仿老師的生活與教導", "—", "—", evc(1, [L_DISC])],
            ["聖樂領唱者<div class=\"en-s\">Cantor</div>", "維基：基督教的 cantor 是教會的首席歌唱者，通常也是教導者，負責詩班與崇拜的準備", "—", "—", evc(1, [L_CANTOR])],
            ["呼召<div class=\"en-s\">Vocation</div>", "維基：Vocation 源自拉丁文「呼召」，這個詞最初出現在基督教的脈絡", "—", "—", evc(1, [L_VOC])],
        ],
        r32=[
            ["領唱的古老稱呼<div class=\"en-s\">Precentor</div>", "維基：precentor 是協助推動崇拜的人；拉丁文意思是「在前面唱的人」", "—", "—", evc(1, [L_PREC], "可核對")],
            ["敬拜帶領者的職分", "維基：在一些福音派教會，敬拜帶領者在崇拜中帶領敬拜，也帶領敬拜團隊排練", "—", "—", evc(1, [L_CANTOR], "可核對")],
            ["聖經學院的敬拜培訓", "維基：一些聖經學院提供敬拜方面的培訓", "—", "—", evc(1, [L_CANTOR], "可核對")],
            ["Havergal 與她的詩", "維基：英國詩人與聖詩作者，她的詩被列為較重要的詩歌之一", "—", "主，懇求你向我說話", evc(1, [L_FRH], "可核對")],
            ["梯隊傳承", "把提後 2:2 連到聖樂事奉的接棒，是教學上的詮釋", "提後 2:2", "—", evc(2, [B_2TIM22], "詮釋")],
        ],
        bound_h="界線：", bound_t="各教會的培育方式不同，本頁不替任何教會定培訓課程；只取維基與經文的基本事實。",
        cards=[
            dict(zh="主，懇求你向我說話", en="Lord, Speak to Me, That I May Speak", id="hymn_most_0128", rows=[
                ("題目", "Lord, Speak to Me, That I May Speak（本站詩庫題中文「主，懇求你向我說話」）"),
                ("詞", "Frances R. Havergal（1836–1879），英國詩人與聖詩作者（維基）"),
                ("特色", "維基：這首詩列於她比較重要的詩歌之中"),
                ("曲", "CAN（本站詩庫）")],
                ver=vf("作者的生平") + "：見 " + L_FRH + "；<span class=\"ev l3\">待查證</span> 這首詩的寫作背景。",
                note="這首詩的題目（求主向我說話，使我能向人說話）本身像事奉者的祈禱；詩的寫作背景本站暫未核實。"),
            dict(zh="憑你意行", en="Have Thine Own Way, Lord", id="hymn_most_0125", rows=[
                ("題目", "Have Thine Own Way, Lord（本站詩庫題中文「憑你意行」）"),
                ("詞", "Adelaide A. Pollard（本站詩庫）"),
                ("曲", "ADELAIDE（本站詩庫）"),
                ("狀態", "這首詩暫無可核對的專條")],
                ver=vf("歌的背景") + "：<span class=\"ev l3\">待查證</span>",
                note="這首詩的題目表達交託與順服，是事奉者常用的祈禱；詩的背景本站暫未核實。"),
        ],
        t41="站內兩首：事奉者的祈禱",
        r41=[["主，懇求你向我說話（0128）", "求主說話，使人能向人說話（詩庫題目）", "維基：作者條目；詩本身待查", evc(1, [L_FRH])],
             ["憑你意行（0125）", "表達交託與順服（詩庫題目）", "詩庫資料；背景待查", evc(3, [], "待查證")]],
        obs=[("培育是交托。", "提後 2:2 說，把所聽見的交托給忠心、能教導別人的人。", "l1"),
             ("導師的重點是有可學的經驗。", "維基說，導師不一定比對方資深，重點是有經驗可供學習。", "l1"),
             ("梯隊傳承。", "把提後 2:2 連到聖樂事奉的接棒，是教學上的詮釋。", "l2")],
        l1="Mentorship、Disciple (Christianity)、Cantor (Christianity)、Precentor、Vocation、Frances Ridley Havergal（英維基）；提後 2:2（和合本）。",
        l2="「梯隊傳承」等教學說明；詩與事奉祈禱的對應。",
        l3="憑你意行的詩史；各教會培訓課程；影片；聖樂事奉者的資格標準。",
        internal=[("D02-5-rehearsal.html", "D02.5 排練（站內）"), ("D02-7-teamwork.html", "D02.7 團隊合作（站內）"),
                  ("E03-9-character-leadership.html", "E03.9 品格與領導（站內）"), ("../prisms/prism_12_pastoral.html", "十五看法 · 12 牧養（站內）"),
                  ("../prisms/prism_13_learning.html", "十五看法 · 13 教育（站內）"), ("../yt_library.html", "聖詩影音庫（站內）")],
        wiki=[("Mentorship", "Mentorship"), ("Disciple (Christianity)", "Discipleship"), ("Cantor (Christianity)", "Cantor_(church)"), ("Precentor", "Precentor"), ("Vocation", "Vocation"), ("Frances Ridley Havergal", "Frances_Ridley_Havergal")],
        card_name="領袖培訓檢視卡（可列印）",
        terms=["領袖 · Leader", "培訓 · Training", "導師 · Mentor", "門徒 · Disciple", "領唱者 · Cantor", "呼召 · Vocation",
               "交托 · Entrust", "傳承 · Succession", "栽培 · Nurture", "忠心 · Faithful"],
        bounds=["尚未有已核實的影片；請自行搜尋判斷。",
                "各教會的培訓方式不同，本頁不替任何教會定論。",
                '<span class="pending">待核</span> 憑你意行的詩史。'],
        f6=(("想", "練習 A：回想"), ("玩", "配對小遊戲"), ("說", "練習 B：討論"), ("備", "練習 C：備課")),
        ex=(("① 練習 A：回想 · 5 分鐘 · 個人", "想一位曾經教過你事奉的人，寫下他教你的一件事。", "我的一句話……"),
            ("② 配對小遊戲：這句話說的是什麼？", "答案取自 3.2 與維基 Mentorship、Disciple (Christianity)、Cantor (Christianity)（第一層「可核對」）。"),
            ("③ 練習 B：小組討論 · 10 分鐘 · 小組", "我們的團隊裡，誰是下一位可以栽培的人？可以從哪一件小事開始？（討論，沒有標準答案）", "我們的討論記錄……"),
            ("④ 練習 C：備課 · 20 分鐘 · 教者", "設計一個 15 分鐘活動：用提後 2:2 分組討論「交托」與「忠心」的意思。結尾說明：各教會做法不同。"),
            '<a href="D02-7-teamwork.html">打開 D02.7 團隊合作 →</a>',
            [("D02-7-teamwork.html", "同區 · 下一科", "D02.7 團隊合作", "共事"),
             ("D02-5-rehearsal.html", "同區 · 前科", "D02.5 排練", "準備"),
             ("E03-9-character-leadership.html", "延伸", "E03.9 品格與領導", "品格")]),
        qa=[("提後 2:2 說什麼？", "把所聽見的交托給忠心、能教導別人的人。"), ("導師一定比對方資深嗎？", "不一定，重點是有經驗可供學習。"),
            ("Precentor 是什麼意思？", "「在前面唱的人」。"), ("本頁替教會定培訓課程嗎？", "不定。")],
        pairs=[("教導並幫助經驗較少的人", "導師"), ("耶穌的委身跟隨者", "門徒"), ("在前面唱的人", "領唱者"),
               ("源自拉丁文的呼召", "Vocation"), ("交托忠心能教導別人的人", "提後 2:2")],
    )
    return mk(S)
