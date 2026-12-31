# -*- coding: utf-8 -*-
from pagekit import *
from mini import mk

FILE = "D02-1-choir-ministry.html"

L_CHOIR = W("英維基 Choir", "Choir")
L_CANTOR = W("英維基 Cantor (Christianity)", "Cantor_(church)")
L_ANTH = W("英維基 Anthem", "Anthem")
L_FPG = W("英維基 Fred Pratt Green", "Fred_Pratt_Green")
L_ACG = W("英維基 All Creatures of Our God and King", "All_Creatures_of_Our_God_and_King")
L_CONG = W("英維基 Congregational singing", "Congregational_singing")
B_1CH15 = bib("代上 15:16", "1 Chronicles 15:16")


def build():
    S = dict(
        code="D02.1", door="WORSHIP", zh="詩班", en="Choir Ministry", type="WORSHIP 教會禮儀型", typezh="教會禮儀型",
        lens="看法 08 禮儀 · 09 教會", route="站內路線：主日崇拜（待編號）",
        lead="詩班不是台上的表演，而是帶領會眾的事奉。這一科只講五樣：詩班、領唱、短篇讚美詩（anthem）、詩班與會眾、事奉的心；再用站內兩首詩，看看詩班與會眾怎樣一起唱。",
        hook="我們唱「音乐荣神」的時候，唱的是 Fred Pratt Green 的詩；維基把這首詩列在他的作品之中，他是英國衛理公會的牧師與詩歌作者。",
        w1=("When in our music God is glorified", "Fred Pratt Green 詩的首句（本站詩庫）。站內詩頁題為「音乐荣神」，曲名 ENGELBERG。本站只引首句，不引全文（可能仍有版權）。"),
        yt="When+in+Our+Music+God+Is+Glorified+Engelberg+hymn", ytname="When in Our Music God Is Glorified",
        w3=("大衛吩咐利未人的族長，派他們歌唱的弟兄用琴瑟和鈸作樂，歡歡喜喜地大聲歌頌。", "代上 15:16", B_1CH15),
        w4=("A choir is a musical ensemble of singers.", "詩班（choir）是歌唱者的音樂團體。", L_CHOIR), w4name="詩班",
        nb=[("D01.4 領詩", "怎樣帶會眾唱", "D01-4-song-leading.html"), ("D01.5 會眾參與", "大家一起唱", "D01-5-congregational-participation.html"),
            ("D02.2 敬拜團", "敬拜團的事奉", "D02-2-worship-team.html"), ("D02.3 樂隊與伴奏", "樂器的幫助", "D02-3-band-accompaniment.html"),
            ("D02.5 排練", "怎樣好好排練", "D02-5-rehearsal.html"), ("A02.2 合唱", "音樂技術上的合唱", "A02-2-choral-singing.html")],
        center="你在這裡 · 帶領的歌聲", caption="詩班在教會門的音樂事奉區：旁邊是領詩、會眾參與、敬拜團、樂隊與排練，也連到音樂門的合唱。方塊都可以點。",
        intro=("<p><strong>詩班（Choir Ministry）</strong>這一科問的是：詩班在崇拜裡做什麼？維基說，詩班是歌唱者的音樂團體，常與教會相連；"
               "教會的詩班除了帶領會眾歌唱，有些還會唱完整的禮儀。本科只取五樣：<b>詩班、領唱、短篇讚美詩、詩班與會眾、事奉的心</b>。"
               "會眾參與見 D01.5，排練見 D02.5。</p>"),
        three=[("為什麼要學", "教會裡有詩班的，常把詩班當成「台上的人」；知道詩班的角色，才不會把崇拜變成表演。"),
               ("學完你能做什麼", "能說出詩班是什麼；能說出領唱與詩班的分別；能說出短篇讚美詩（anthem）是什麼；能說明詩班怎樣幫助會眾，而不是取代會眾。"),
               ("這科不做什麼", "不教指揮與排練技巧（見 A02.3、D02.5）；不評論各教會的詩班；不替教會決定詩班的編制。")],
        who=[("小白", "先讀開場詩的第一行，想想「音樂」與「榮耀神」的關係。"),
             ("教者", "用 4.1 的兩首詩，讓學員說說「詩班可以怎樣唱這首詩」。"),
             ("學者", "想核對，請看第 5 段與英維基各條目。")],
        f2=(("想", "為誰而唱"), ("練", "好好預備"), ("唱", "帶領會眾"), ("謝", "感謝回顧")),
        warn="詩班的編制與角色，各教會的習慣不同；本頁只說可以怎樣想，不是規定。請以牧者與教會的安排為準。",
        t32="詩班事奉五詞", r32intro="下表取自英維基；<b>只取最基本的意思</b>，不是完整的詩班事工手冊。",
        tree=[("詩班", ["歌唱者", "領唱"]), ("曲目", ["聖詩", "短篇讚美詩"]), ("心態", ["帶領會眾", "事奉的心"])],
        r31=[
            ["詩班<div class=\"en-s\">Choir</div>", "歌唱者的音樂團體；常與教會相連，有領導者指揮", "代上 15:16", "音乐荣神", evc(1, [L_CHOIR, B_1CH15])],
            ["領唱<div class=\"en-s\">Cantor</div>", "教會的主要歌唱者與教導者，負責詩班與崇拜音樂的預備", "—", "—", evc(1, [L_CANTOR])],
            ["短篇讚美詩<div class=\"en-s\">Anthem</div>", "短篇的聖樂合唱曲；約 1550 年起在英語教會使用，用英文詞", "—", "—", evc(1, [L_ANTH])],
            ["詩班與會眾<div class=\"en-s\">Choir &amp; congregation</div>", "維基：教會詩班除領唱會眾歌唱，有些還唱完整的禮儀", "—", "—", evc(1, [L_CHOIR, L_CONG])],
            ["事奉的心<div class=\"en-s\">Spirit of service</div>", "詩班歌唱是對神的事奉；經文記載利未人被派歌唱", "代上 15:16", "音乐荣神", evc(2, [B_1CH15, L_FPG], "詮釋")],
        ],
        r32=[
            ["詩班", "維基：歌唱者的音樂團體；多由指揮帶領；可以無伴奏，也可有鋼琴、管風琴或樂隊", "代上 15:16", "—", evc(1, [L_CHOIR, B_1CH15], "可核對")],
            ["詩班與教會", "維基：「choir」一詞常指教會的團體；在劇院或音樂廳的叫 chorus，但分別不嚴格", "—", "—", evc(1, [L_CHOIR], "可核對")],
            ["教會詩班的工作", "維基：除帶領會眾歌唱聖詩與禮儀音樂外，有些教會詩班也唱完整的禮儀", "—", "—", evc(1, [L_CHOIR], "可核對")],
            ["領唱", "維基：領唱是教會的主要歌唱者與教導者，要能選曲、指揮、辨別並糾正歌唱者的錯誤", "—", "—", evc(1, [L_CANTOR], "可核對")],
            ["短篇讚美詩", "維基：anthem 指短篇的聖樂合唱曲，約 1550 年起在英語教會使用；與拉丁文的 motet 相對", "—", "—", evc(1, [L_ANTH], "可核對")],
        ],
        bound_h="界線：", bound_t="本表不教指揮與排練，也不規定各教會的詩班編制；詩班歌唱與事奉的連結屬第二層詮釋。",
        cards=[
            dict(zh="音乐荣神", en="When in Our Music God Is Glorified", id="hymn_most_0181", rows=[
                ("詞", "Fred Pratt Green（1903–2000），英國衛理公會牧師與詩歌作者（維基）"),
                ("曲", "ENGELBERG（本站詩庫）"),
                ("特色", "維基：他的詩多為滿足現代教會禮儀的需要而寫"),
                ("狀態", "維基有他的條目；這首詩本身暫無可核對的專條")],
                ver=vf("作者的生平") + "：見 " + L_FPG + "；<span class=\"ev l3\">待查證</span> 詩的寫作背景。",
                note="這首詩的內容（音樂與榮耀神的關係）來自本站詩庫的標題；詩的背景本站暫未核實。"),
            dict(zh="真神所造萬象生靈", en="All Creatures of Our God and King", id="hymn_most_0104", rows=[
                ("詞", "維基：英文由 William Henry Draper 據聖方濟 1225 年的〈太陽頌〉改寫；1919 年首次收入詩本"),
                ("原文", "維基：〈太陽頌〉本身根據詩篇 148 篇"),
                ("緣起", "維基：Draper 為教會兒童的聖靈降臨節慶典而寫"),
                ("曲", "維基：通常配 Lasst uns erfreuen（1623 年的德國復活節詩）")],
                ver=vf("詩的歷史") + "：見 " + L_ACG,
                note="本站詩庫把作者標為聖方濟；維基說英文詞是 Draper 的改寫，兩者並無衝突，但請看維基的完整說明。"),
        ],
        t41="站內兩首：詩班可以帶領的詩",
        r41=[["音乐荣神（0181）", "標題說音樂中神被榮耀（本站詩庫）", "維基：作者條目；詩本身待查", evc(3, [L_FPG], "待查證")],
             ["真神所造萬象生靈（0104）", "原是為兒童慶典而寫；曲調來自德國復活節詩", "維基：1919 年；曲 Lasst uns erfreuen", evc(1, [L_ACG])]],
        obs=[("詩班是帶領，不是取代。", "維基說教會詩班的工作包括帶領會眾歌唱；這與 D01.5 的會眾歌唱相互配合。", "l1"),
             ("同一首詩，詩班與會眾可以分工。", "《真神所造萬象生靈》原本是為兒童慶典而寫；各教會怎樣分工，由教會決定。", "l1"),
             ("唱得好，是為了事奉。", "把詩班歌唱連到代上 15:16 的事奉，是教學上的連結，不是維基的記載。", "l2")],
        l1="Choir、Cantor (Christianity)、Anthem、Fred Pratt Green、All Creatures of Our God and King、Congregational singing（英維基）；代上 15:16（和合本）。",
        l2="「唱得好是為了事奉」等教學說明；詩與詩班事奉的對應。",
        l3="《音乐荣神》的寫作背景；各教會詩班的編制；各詩本的詩文差異；影片；教學的課時安排。",
        internal=[("D01-5-congregational-participation.html", "D01.5 會眾參與（站內）"), ("D02-5-rehearsal.html", "D02.5 排練（站內）"),
                  ("A02-3-conducting.html", "A02.3 指揮（站內）"), ("../prisms/prism_08_liturgy.html", "十五看法 · 08 禮儀（站內）"),
                  ("../prisms/prism_09_church.html", "十五看法 · 09 教會（站內）"), ("../yt_library.html", "聖詩影音庫（站內）")],
        wiki=[("Choir", "Choir"), ("Cantor (Christianity)", "Cantor_(church)"), ("Anthem", "Anthem"), ("Fred Pratt Green", "Fred_Pratt_Green"),
              ("All Creatures of Our God and King", "All_Creatures_of_Our_God_and_King")],
        card_name="詩班事奉檢視卡（可列印）",
        terms=["詩班 · Choir", "領唱 · Cantor", "短篇讚美詩 · Anthem", "指揮 · Conductor", "會眾 · Congregation", "無伴奏 · A cappella",
               "管風琴 · Organ", "禮儀 · Liturgy", "事奉 · Service", "排練 · Rehearsal"],
        bounds=["尚未有已核實的影片；請自行搜尋判斷。",
                "各教會詩班的編制與角色，本站不規定；請以牧者與教會為準。",
                '<span class="pending">待核</span> 《音乐荣神》的寫作背景；各詩本的詩文差異。'],
        f6=(("想", "練習 A：為誰而唱"), ("玩", "配對小遊戲"), ("說", "練習 B：討論"), ("備", "練習 C：備課")),
        ex=(("① 練習 A：為誰而唱 · 5 分鐘 · 個人", "想想你上一次在詩班或會眾中唱詩：你是為誰而唱？寫下一句話。", "我的一句話……"),
            ("② 配對小遊戲：這句話說的是什麼？", "答案取自 3.2 與維基 Choir、Cantor、Anthem（第一層「可核對」）。"),
            ("③ 練習 B：小組討論 · 10 分鐘 · 小組", "詩班可以怎樣幫助會眾，而不是取代會眾？（討論，沒有標準答案）", "我們的討論記錄……"),
            ("④ 練習 C：備課 · 20 分鐘 · 教者", "設計一個 15 分鐘活動：用代上 15:16 與《真神所造萬象生靈》，帶學員說說「詩班的事奉」。結尾說明：各教會的編制請以牧者為準。"),
            '<a href="D02-2-worship-team.html">打開 D02.2 敬拜團 →</a>',
            [("D02-2-worship-team.html", "同門 · 下一科", "D02.2 敬拜團", "敬拜團的事奉"),
             ("D01-5-congregational-participation.html", "同門 · 前科", "D01.5 會眾參與", "大家一起唱"),
             ("A02-2-choral-singing.html", "跨門 · 音樂", "A02.2 合唱", "音樂技術上的合唱")]),
        qa=[("維基說詩班是什麼？", "歌唱者的音樂團體。"), ("領唱（cantor）是什麼人？", "教會的主要歌唱者與教導者。"),
            ("《真神所造萬象生靈》的英文詞由誰改寫？", "William Henry Draper。"), ("維基說 anthem 約從何時起在英語教會使用？", "約 1550 年。")],
        pairs=[("歌唱者的音樂團體", "詩班"), ("教會的主要歌唱者與教導者", "領唱"), ("《真神所造萬象生靈》英文詞的改寫者", "William Henry Draper"),
               ("anthem 在英語教會開始使用的年份", "1550"), ("Fred Pratt Green 的身份", "衛理公會牧師")],
    )
    return mk(S)
