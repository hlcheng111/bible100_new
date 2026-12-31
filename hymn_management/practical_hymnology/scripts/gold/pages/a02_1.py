# -*- coding: utf-8 -*-
from pagekit import *

FILE = "A02-1-vocal-technique.html"

L_PED = W("英維基 Vocal pedagogy", "Vocal_pedagogy")
L_RANGE = W("英維基 Vocal range", "Vocal_range")
L_TYPE = W("英維基 Voice type", "Voice_type")
L_SING = W("英維基 Singing", "Singing")
L_DOX = W("英維基 Doxology", "Doxology")
L_JOY = W("英維基 Joy to the World", "Joy_to_the_World")
B_1COR = bib("林前 14:15", "1 Corinthians 14:15")
B_PS33 = bib("詩 33:3", "Psalm 33:3")


def build():
    p = dict(code="A02.1", door="MUSIC", zh="聲樂", en="Vocal Technique", type_label="MUSIC 音樂技術型",
             lens_badge="看法 04 音樂 · 08 禮儀", route_badge="站內路線：音樂技術（待編號）")
    p["lead"] = ("人人都有一把聲音，它是第一件樂器。這一科不是要你變成歌唱家，而是讓你知道怎樣用聲音唱得輕鬆、唱得久，並且能教別人。"
                 "重點五樣：呼吸、姿勢、咬字、音域、暖聲。")
    hook = "我們唱「頌讚三一神」的時候，四句詩就是四口氣：只要換氣換在句末，會眾就能一口氣唱到底。"
    p["opening"] = opening(
        hook,
        '<blockquote>Praise God, from whom all blessings flow;<br>Praise Him, all creatures here below;<br>Praise Him above, ye heavenly host;<br>Praise Father, Son, and Holy Ghost.</blockquote>'
        '<p class="zh-t">Thomas Ken 的詞（1674；公有領域）。站內詩頁題為「頌讚三一神」。</p>',
        '<p style="margin:0 0 6px">%s %s Song Leading（頻道待標）</p>'
        '<p class="zh-t">頻道待標；與本科關係待核，請聽後自行判斷。</p>'
        '<div class="player" data-player></div>' % (yt_btn("6Iis0_JfQOk"), med("YouTube", yt_url("6Iis0_JfQOk"))),
        '<blockquote>我要用靈歌唱，也要用悟性歌唱。<br>—— 林前 14:15（和合本）</blockquote>' + B_1COR,
        '<span class="pending">名人引文待補</span>'
        '<blockquote>Singing is the art of creating music with the voice. It is the oldest form of musical expression.</blockquote>'
        '<p class="zh-t"><b>這是維基對「唱歌」的開場描述，不是名人金句。</b>意譯：唱歌是用聲音創造音樂的藝術，是最古老的音樂表達形式。</p>' + L_SING)

    neighbors = [
        dict(label="A01.2 樂理", sub="調與音階", href="A01-2-music-theory.html"),
        dict(label="A02.2 合唱", sub="一起唱", href="A02-2-choral-singing.html"),
        dict(label="A02.3 指揮", sub="帶著唱", href="A02-3-conducting.html"),
        dict(label="D01.4 領詩", sub="崇拜中帶唱", href="D01-4-song-leading.html"),
        dict(label="D02.1 詩班", sub="教會的合唱隊", href="D02-1-choir-ministry.html"),
        dict(label="D02.5 排練", sub="練習的節奏", href="D02-5-rehearsal.html"),
    ]
    intro = ('<p><strong>聲樂（Vocal Technique）</strong>：怎樣運用聲音唱歌。英維基說「聲樂教學」（vocal pedagogy）研究怎樣教唱歌、唱歌怎樣運作、技巧如何達成，'
             '常見的學習範圍包括呼吸與氣息支持、姿勢、發聲、共鳴、咬字、聲區、音域與聲音健康。本科取其中最常用的五樣。<b>合唱、指揮、領詩</b>分別見 A02.2、A02.3、D01.4。</p>')
    three = [
        ("為什麼要學", "會眾與領詩人都靠聲音；方法對了，唱得久、唱得輕鬆，也不容易受傷。"),
        ("學完你能做什麼", "能說出呼吸、姿勢、咬字、音域、暖聲五件事；能帶一個 3 分鐘的暖聲；知道音域怎樣影響選調。"),
        ("這科不做什麼", "不教專業聲樂訓練；不作醫療判斷；聲音有不適請找專業人士。"),
    ]
    who = [("小白", "先看開場的《頌讚三一神》，再看 3.2 的五件事。"),
           ("教者", "帶會眾前，用 4.1 的三個練習做 3 分鐘暖聲。"),
           ("學者", "想查來源，請看第 5 段與英維基各條目。")]
    s1 = std_s1("d1", "A02.1", "聲樂", "你在這裡 · 用聲音唱", neighbors, DOORS["MUSIC"]["c"],
                "聲樂在音樂門的第二區起點：前面是樂理（A01.2），後面是合唱、指揮。方塊都可以點。", intro, three, who,
                note="本頁只談一般的唱歌方法，不是醫療或聲音治療的建議；聲音持續沙啞或疼痛，請找醫生或專業聲樂老師。")

    f2 = flow(steps4(("站好", "姿勢放鬆"), ("吸氣", "氣息有支持"), ("出聲", "咬字清楚"), ("收聲", "句末換氣")), "#0d9488")
    s2 = f2 + "\n" + callout("小提醒：", "唱不上去時不要硬撐；先降低一個調，比拉傷聲音好。", "warn")

    t = tree("聲樂", [
        ("身體", ["姿勢", "呼吸", "氣息支持"]),
        ("聲音", ["發聲", "共鳴", "咬字"]),
        ("範圍", ["音域", "聲部", "暖聲"]),
    ])
    r31 = [
        ["聲樂教學<div class=\"en-s\">Vocal pedagogy</div>", "教人唱歌的學問", "林前 14:15", "—", evc(1, [L_PED, B_1COR])],
        ["呼吸<div class=\"en-s\">Breath support</div>", "氣息要有支持", "—", "頌讚三一神", evc(1, [L_PED, L_DOX])],
        ["姿勢<div class=\"en-s\">Posture</div>", "站坐的方式影響氣息", "—", "—", evc(1, [L_PED])],
        ["咬字<div class=\"en-s\">Diction</div>", "母音與子音要清楚", "—", "普世歡騰", evc(1, [L_PED, L_JOY])],
        ["音域<div class=\"en-s\">Vocal range</div>", "聲音能唱的高低範圍", "—", "—", evc(1, [L_RANGE])],
        ["聲部<div class=\"en-s\">Voice type</div>", "把聲音分成類別", "—", "—", evc(1, [L_TYPE])],
    ]
    r32 = [
        ["呼吸與氣息支持<div class=\"en-s\">Breath support</div>", "維基：聲樂教學的常見題目之一", "—", "頌讚三一神", evc(1, [L_PED], "可核對")],
        ["姿勢<div class=\"en-s\">Posture</div>", "維基：同屬聲樂教學的常見題目", "—", "—", evc(1, [L_PED], "可核對")],
        ["咬字<div class=\"en-s\">Diction</div>", "維基：母音與發音是常見題目", "—", "普世歡騰", evc(1, [L_PED], "可核對")],
        ["音域<div class=\"en-s\">Vocal range</div>", "維基：歌唱時，通常指「音樂上有用」的音，而不是最低到最高", "—", "—", evc(1, [L_RANGE], "可核對")],
        ["聲部分類<div class=\"en-s\">Voice type</div>", "維基：分類方法發展於歐洲古典音樂，不一定適用於其他唱法", "—", "—", evc(1, [L_TYPE], "可核對")],
        ["暖聲<div class=\"en-s\">Warm-up</div>", "維基：練習的目的之一是暖聲與擴展音域", "—", "—", evc(1, [L_SING], "可核對")],
    ]
    sub32 = sub("3.2 聲樂五件事（MUSIC 音樂技術型）",
                "<p>下表取自英維基對各條目的描述；<b>不是完整的聲樂課程，只列教會唱詩最常用的幾件事</b>。</p>"
                + table(["項目", "意思（維基）", "經文例", "本站詩例", "證據 · 查證連結"], r32)
                + callout("界線：", "聲部分類是歐洲古典的傳統；會眾唱詩通常不需要分得這麼細。", "warn"),
                block_tag="科型專屬 · MUSIC")
    s3 = t + "\n" + table31(r31) + "\n" + sub32

    c1 = hymn_card("頌讚三一神", "Praise God, from whom all blessings flow (Doxology)", "hymn_most_0146", [
        ("詞", "Thomas Ken；1674 年（維基）"), ("本是", "Ken 為兩首詩寫的末節，後來單獨流傳（維基）"),
        ("格律", "四句，常見教會用作崇拜中的短唱"), ("用在", "適合作暖聲：句短、每句一口氣")],
        vf("Thomas Ken、1674、兩首詩的末節") + "：見 " + L_DOX,
        extra_note="暖聲小方法（教學建議，非維基說法）：先用嘴唇輕輕哼，再開口唱；每句在句末換氣。")
    c2 = hymn_card("普世歡騰，救主降臨！", "Joy to the World", "hymn_most_0029", [
        ("詞", "Isaac Watts；1719 年；詩篇 98 篇的基督教解讀（維基）"), ("曲", "ANTIOCH；Lowell Mason 1848 年編曲，傳為韓德爾（維基）"),
        ("備註", "四節，第三節有時略去（維基）"), ("用在", "可作咬字與音域的練習材料（教學建議）")],
        vf("Watts 1719、Mason 1848、四節") + "：見 " + L_JOY,
        extra_note="曲調傳為韓德爾，但維基說是「歸於」，不是確定；教學時請用「傳為」。")
    r41 = [
        ["頌讚三一神（0146）", "暖聲：四句詩，每句一口氣", "英維基 Doxology", evc(1, [L_DOX])],
        ["普世歡騰（0029）", "音域與咬字：維基描述四節，第三節常略去", "英維基 Joy to the World", evc(1, [L_JOY])],
        ["聲樂小提醒", "不適請停；用降調代替硬唱", "站內提醒", ev(2, "詮釋")],
    ]
    sub41 = sub("4.1 站內兩首：聲樂在哪裡聽得到", table(["聖詩", "聲樂上的看點", "備註", "證據 · 查證連結"], r41))
    sub42 = sub("4.2 三個觀察重點", """<ol>
<li><strong>短句最好換氣。</strong>《頌讚三一神》四句，每句一口氣；這是教學觀察，不是維基的說法。<span class="ev l2">詮釋</span></li>
<li><strong>音域看會眾，不看詩本。</strong>維基說歌唱時的音域，通常指「音樂上有用」的音。<span class="ev l1">可核對</span></li>
<li><strong>暖聲是為了擴展與準備。</strong>維基說練習目的包括暖聲與擴展音域。<span class="ev l1">可核對</span></li>
</ol>""")
    f4 = flow(steps4(("站", "放鬆肩膀"), ("哼", "輕輕哼"), ("唱", "一句一口氣"), ("停", "不適就停")), "#0d9488")
    s4 = f4 + "\n" + c1 + "\n" + c2 + "\n" + sub41 + "\n" + sub42

    s5 = std_s5(
        "聲樂教學、歌唱、音域、聲部分類（英維基）；Doxology、Joy to the World（英維基）；林前 14:15、詩 33:3（和合本）。",
        "「句短一口氣」「暖聲小方法」等教學建議；站內詩例與聲樂概念的對應。",
        "聲部在華人教會的實際分法；聲音健康的醫療建議；兒童與長者的聲音。",
        ['<a href="A02-2-choral-singing.html">A02.2 合唱（站內）</a>', '<a href="D01-4-song-leading.html">D01.4 領詩（站內）</a>',
         '<a href="D02-1-choir-ministry.html">D02.1 詩班（站內）</a>', '<a href="../prisms/prism_04_music.html">十五看法 · 04 音樂（站內）</a>',
         '<a href="../prisms/prism_08_liturgy.html">十五看法 · 08 禮儀（站內）</a>', '<a href="../yt_library.html">聖詩影音庫（站內）</a>'],
        [wiki_li("Vocal pedagogy", "Vocal_pedagogy", OK), wiki_li("Vocal range", "Vocal_range", OK), wiki_li("Voice type", "Voice_type", OK),
         wiki_li("Singing", "Singing", OK), wiki_li("Doxology", "Doxology", OK), wiki_li("Joy to the World", "Joy_to_the_World", OK),
         ext_li("BibleGateway 和合本：詩篇 33 篇", bg_url("Psalm 33"))],
        [yt_btn("6Iis0_JfQOk") + ' <a href="%s" target="_blank" rel="noopener">Song Leading（頻道待標；與本科關係待核）</a>' % yt_url("6Iis0_JfQOk")],
        ["本科講義（PDF／投影片） %s" % ev(3, "待製作"), "3 分鐘暖聲卡（可列印） %s" % ev(3, "待製作")],
        ["聲樂 · Vocal technique", "呼吸 · Breath support", "姿勢 · Posture", "咬字 · Diction", "音域 · Vocal range", "聲部 · Voice type",
         "暖聲 · Warm-up", "共鳴 · Resonance", "發聲 · Phonation", "氣息支持 · Air support"],
        ["本頁不是醫療或聲音治療建議；聲音持續不適請找專業人士。",
         "聲部分類來自歐洲古典傳統，不一定適用於會眾唱詩。",
         '<span class="pending">待核</span> 影片與本科的關係；華人教會的聲部分法。'])

    s6 = std_s6(steps4(("看", "練習 A：暖聲"), ("玩", "配對小遊戲"), ("說", "練習 B：討論"), ("備", "練習 C：備課")),
                ("① 練習 A：3 分鐘暖聲 · 個人", "站好，肩膀放鬆；先輕輕哼，再用《頌讚三一神》四句各唱一遍，每句句末換氣。感覺喉嚨緊，就停。",
                 "我覺得哪一句最難……"),
                ("② 配對小遊戲：這句話說的是什麼？", "答案取自 3.2 與維基 Vocal pedagogy、Vocal range、Voice type（第一層「可核對」）。"),
                ("③ 練習 B：小組討論 · 10 分鐘 · 小組", "你們教會的詩，有沒有哪首太高或太低？用什麼辦法？", "我們的討論記錄……"),
                ("④ 練習 C：備課 · 20 分鐘 · 教者", "設計一個 3 分鐘暖聲：站姿、哼聲、一首短詩。寫下你怎樣提醒會眾不要硬撐。"),
                '<a href="A02-2-choral-singing.html">打開 A02.2 合唱 →</a>',
                [("維基說的聲樂教學包括哪些題目？", "呼吸與氣息支持、姿勢、發聲、共鳴、咬字等。"),
                 ("歌唱的音域通常指什麼？", "「音樂上有用」的音，不是最低到最高。"),
                 ("聲部分類來自哪裡？", "歐洲古典音樂的傳統。"),
                 ("唱不上去時怎麼辦？", "先降低一個調，不要硬撐。")],
                [("A02-2-choral-singing.html", "同門 · 下一科", "A02.2 合唱", "一起唱"),
                 ("A01-2-music-theory.html", "同門 · 回看", "A01.2 樂理", "調與音階"),
                 ("D01-4-song-leading.html", "跨門 · 敬拜", "D01.4 領詩", "崇拜中帶唱")] + STD_NEXT_TAIL)
    pairs = [("歌唱時，通常指「音樂上有用」的那段聲音高低範圍", "音域"), ("聲樂教學中，說明氣息要有支持的題目", "呼吸"),
             ("把聲音分成類別的方法，發展於歐洲古典音樂", "聲部分類"), ("母音與子音要清楚，才讓會眾聽得懂", "咬字"),
             ("練習前先做，目的之一是暖聲與擴展音域", "暖聲")]
    opts = ["音域", "呼吸", "聲部分類", "咬字", "暖聲"]
    return finish(p, s1, s2, s3, s4, s5, s6, pairs, opts)
