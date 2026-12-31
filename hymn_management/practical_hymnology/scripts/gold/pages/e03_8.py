# -*- coding: utf-8 -*-
from pagekit import *

FILE = "E03-8-forgiveness-gratitude.html"

L_FORG = W("英維基 Forgiveness", "Forgiveness")
L_NOW = W("英維基 Now Thank We All Our God", "Now_Thank_We_All_Our_God")
L_COME = W("英維基 Come, Ye Thankful People, Come", "Come,_Ye_Thankful_People,_Come")
L_PROD = W("英維基 Parable of the Prodigal Son", "Parable_of_the_Prodigal_Son")
B_COL3 = bib("西 3:13", "Colossians 3:13")
B_EPH4 = bib("弗 4:32", "Ephesians 4:32")
B_TH5 = bib("帖前 5:18", "1 Thessalonians 5:18")
B_PS51 = bib("詩 51:1", "Psalm 51:1")

SAFETY = ("金級（AI 起草・自動檢查通過・未經人審）。<b>本科只談饒恕與感恩的牧養與詩歌，不是醫療、心理治療或法律建議。</b>"
          "饒恕不等於回到危險的處境；如果涉及傷害、虐待或持續的危險，請先確保安全，並尋求牧者與專業人員的幫助。本站不列任何熱線，以免錯漏。")


def build():
    p = dict(code="E03.8", door="LIFE", zh="饒恕與感恩", en="Forgiveness & Gratitude", type_label="LIFE 人生牧養型",
             lens_badge="看法 12 牧養 · 01 經文 · 03 文字", route_badge="站內路線：人生議題（待編號）")
    p["lead"] = ("饒恕與感恩都不是一句口號。聖經要我們彼此饒恕、凡事謝恩，但也沒有說這很容易。"
                 "這一科用兩首站內的感恩詩，看感恩可以在極艱難的處境中出現，再用維基對饒恕的說明，分清饒恕「是」什麼、「不是」什麼。")
    hook = "我們唱「今齊來感謝神」的時候，作者 Rinkart 在 1637 年主持了超過 4,000 場葬禮，其中包括他妻子的葬禮（英維基）。"
    p["opening"] = opening(
        hook,
        '<blockquote>Now thank we all our God,<br>With heart and hands and voices,<br>Who wondrous things hath done,<br>In whom this world rejoices;</blockquote>'
        '<p class="zh-t">Martin Rinkart 德文原詩約 1636 年；英譯 Catherine Winkworth（公有領域）第一節。站內詩頁題為「今齊來感謝神」。</p>',
        '<p style="margin:0 0 6px">%s %s Now Thank We All Our God（Martijn de Groot 上傳；說明提到 Grace Community Church, Sun Valley, CA；3:11）</p>'
        '<p class="zh-t">另一段：%s %s Now Thank We All（Andrew Remillard；2:10）</p>'
        '<div class="player" data-player></div>' % (yt_btn("sR6Kajdtt3M"), med("YouTube", yt_url("sR6Kajdtt3M")), yt_btn("97RSripZ3OI"), med("YouTube", yt_url("97RSripZ3OI"))),
        '<blockquote>凡事謝恩；因為這是神在基督耶穌裡向你們所定的旨意。<br>—— 帖前 5:18（和合本）</blockquote>' + B_TH5
        + '<p class="zh-t">「凡事謝恩」不是說每件事都是好事，而是在每種處境中都可以向神感恩。</p>',
        '<blockquote>Forgiveness, in a psychological sense, is the intentional and voluntary process by which one who has felt wronged, harmed, or hurt changes their feelings and attitude towards the offender.</blockquote>'
        '<p class="zh-t"><b>意譯：</b>心理學上，饒恕是感到被冒犯、傷害的人，有意地、自願地改變對冒犯者的感受與態度的過程。<br>—— 英維基 Forgiveness 條目的描述，<b>不是名人金句</b></p>' + L_FORG)

    neighbors = [
        dict(label="E03.6 苦難與盼望", sub="先走過傷痛", href="E03-6-suffering-hope.html"),
        dict(label="E03.7 情緒與壓力", sub="日常的重擔", href="E03-7-emotion-stress.html"),
        dict(label="E03.2 人際關係", sub="饒恕發生的地方", href="E03-2-relationships.html"),
        dict(label="E03.11 心理健康與牧養", sub="專業與牧養", href="E03-11-mental-health-pastoral-care.html"),
        dict(label="C02.4 救恩論", sub="神的饒恕", href="C02-4-soteriology.html"),
        dict(label="D01.8 詩與禱告", sub="用詩歌禱告", href="D01-8-hymns-prayer.html"),
    ]
    intro = ('<p><strong>饒恕與感恩</strong>這一科問的是：詩歌怎樣幫助人饒恕別人、也幫助人在處境中感恩？英維基說，「饒恕在基督教倫理中居於核心」；'
             '兩首站內的感恩詩，一首來自 17 世紀歐洲的瘟疫與戰亂，一首來自 19 世紀英國的收成節。本科只看三件事：<b>饒恕「是」什麼、「不是」什麼；感恩詩的來歷；陪伴時的界線</b>。'
             '<b>饒恕是否必須和好、是否有條件</b>，各神學傳統與理論不同，本站不裁決。</p>')
    three = [
        ("為什麼要學", "每個教會都有受傷的人和需要感恩的人；饒恕與感恩常被說得太輕，也常被說得太重。"),
        ("學完你能做什麼", "能說出饒恕與縱容、遺忘、和好的分別；能認出兩首感恩詩的來歷；能為一次小組設計「饒恕」與「感恩」兩種不同的詩歌用法。"),
        ("這科不做什麼", "不是醫療、治療或法律建議；不要求任何人饒恕；不把饒恕當成「留在危險裡」的理由。"),
    ]
    who = [("小白", "先看開場的詩與經文，再讀 3.2 的「不是」。"),
           ("教者", "備課要講饒恕時，用 3.2 的分別表。"),
           ("學者", "想查來源，請看第 5 段的證據三層與資料清單。")]
    s1 = std_s1("d1", "E03.8", "饒恕與感恩", "你在這裡 · 從傷痛到感謝", neighbors, DOORS["LIFE"]["c"],
                "饒恕與感恩在人生門的牧養一側：前一科看苦難（E03.6），這科看饒恕與感恩。方塊都可以點。", intro, three, who, note=SAFETY)

    f2 = flow(steps4(("看清楚", "傷害是真的"), ("交給神", "禱告、詩篇"), ("慢慢來", "不急著說「我饒恕了」"), ("安全優先", "必要時找牧者與專業人員")), "#be185d")
    s2 = f2 + "\n" + callout("小提醒：", "饒恕不是任務，也不是要在一堂課內完成的事；感恩也不是要求人「必須開心」。", "warn")
    s2 += callout("界線：", "如果有持續的傷害、虐待或危險，請先確保安全，找牧者與專業人員幫忙；本科不處理這些情況。", "warn")

    t = tree("饒恕與感恩", [
        ("饒恕", ["饒恕是什麼", "饒恕不是什麼", "浪子的比喻"]),
        ("感恩", ["飯前禱告", "艱難中的感恩", "收成感恩"]),
        ("詩例", ["今齊來感謝神", "年終感頌", "求寬恕我"]),
    ])
    r31 = [
        ["饒恕<div class=\"en-s\">Forgiveness</div>", "饒恕是什麼", "西 3:13", "—", evc(1, [L_FORG, B_COL3])],
        ["彼此饒恕<div class=\"en-s\">Forgive one another</div>", "神怎樣饒恕我們", "弗 4:32", "—", evc(1, [B_EPH4])],
        ["浪子的比喻<div class=\"en-s\">Prodigal Son</div>", "維基稱它為饒恕的比喻", "—", "—", evc(1, [L_PROD, L_FORG])],
        ["求神寬恕<div class=\"en-s\">Seeking forgiveness</div>", "向神認罪的詩篇", "詩 51:1", "求寬恕我", evc(2, [B_PS51])],
        ["凡事謝恩<div class=\"en-s\">Give thanks</div>", "感恩的聖經根據", "帖前 5:18", "今齊來感謝神", evc(1, [B_TH5, L_NOW])],
        ["收成感恩<div class=\"en-s\">Harvest thanks</div>", "感恩與節期", "—", "年終感頌", evc(1, [L_COME])],
    ]
    r32 = [
        ["不是縱容<div class=\"en-s\">Condoning</div>", "維基：看出行為有害，卻因「慈愛」而放過", "—", "—", evc(1, [L_FORG], "可核對")],
        ["不是開脫<div class=\"en-s\">Excusing / pardoning</div>", "維基：僅僅免去對方的責任", "—", "—", evc(1, [L_FORG], "可核對")],
        ["不是遺忘<div class=\"en-s\">Forgetting</div>", "維基：試圖抹去對冒犯的記憶", "—", "—", evc(1, [L_FORG], "可核對")],
        ["不一定等於和好<div class=\"en-s\">Reconciliation</div>", "維基：理論家對饒恕是否包含和好，意見不同", "—", "—", evc(1, [L_FORG], "可核對")],
        ["可以不等對方回應<div class=\"en-s\">Without response</div>", "維基：許多情況下，饒恕不需對方回應", "—", "—", evc(1, [L_FORG], "可核對")],
    ]
    sub32 = sub("3.2 饒恕與相近概念的分別（LIFE 人生牧養型）",
                "<p>下表取自英維基 Forgiveness 條目對心理學意義上饒恕的描述；<b>這是一種說法，各神學傳統與理論並不完全一致</b>。</p>"
                + table(["概念", "意思（維基）", "經文例", "本站詩例", "證據 · 查證連結"], r32)
                + callout("界線：", "這張表是幫助分辨詞語，不是勸人立刻饒恕。涉及傷害或虐待時，安全與公義的問題要先由牧者與專業人員處理。", "warn"),
                block_tag="科型專屬 · LIFE")
    p["s3"] = t + "\n" + table31(r31) + "\n" + sub32

    c1 = hymn_card("今齊來感謝神", "Now Thank We All Our God（Nun danket alle Gott）", "hymn_most_0103", [
        ("詞", "Martin Rinkart，約 1636（德文）；Catherine Winkworth 英譯"), ("曲", "NUN DANKET；Johann Crüger，1647 年 Praxis pietatis melica"),
        ("原題", "Rinkart 的 Jesu Hertz-Büchlein 中，題為「Tisch-Gebetlein」，是飯前小禱告"), ("背景", "Rinkart 1637 年大瘟疫時是 Eilenburg 唯一在世的牧師，主持逾 4,000 場葬禮")],
        vf("1636、1647、Tisch-Gebetlein、4,000 場葬禮") + "：見 " + L_NOW,
        extra_note="維基說，這詩確切的寫作日期有爭議；本站只引用維基提到的年份範圍。")
    c2 = hymn_card("年終感頌", "Come, Ye Thankful People, Come", "hymn_most_0096", [
        ("詞", "Henry Alford，1844（原題 After Harvest）"), ("曲", "ST. GEORGE'S WINDSOR；George Elvey，1858"),
        ("用途", "收成節詩；也常在美國感恩節使用（維基）"), ("備註", "Hymns Ancient and Modern 1861 年版有修訂（維基）")],
        vf("Alford 1844、After Harvest、Elvey 1858") + "：見 " + L_COME,
        extra_note="站內詩頁的曲名與維基的曲名可能不同；以站內詩頁為準，維基提供背景。")
    r41 = [
        ["今齊來感謝神（0103）", "感恩可以出現在極艱難的時代", "英維基 Now Thank We All Our God", evc(1, [L_NOW])],
        ["年終感頌（0096）", "感恩與收成、年終節日有關", "英維基 Come, Ye Thankful People, Come", evc(1, [L_COME])],
        ["求寬恕我（0118）", "站內詩頁標明作者 Rosamond E. Herklots；曲 DETROIT／ST. ETHELDREDA", "歌詞內容與寫作背景本站未另核對", ev(3, "待查證")],
    ]
    sub41 = sub("4.1 站內三首：感恩與饒恕", table(["聖詩", "為什麼放在這裡", "備註", "證據 · 查證連結"], r41))
    sub42 = sub("4.2 三個觀察重點", """<ol>
<li><strong>感恩不是只在順境才有。</strong>Rinkart 的詩在瘟疫與戰亂的環境中出現，而且原是一個飯前小禱告。<span class="ev l1">可核對</span></li>
<li><strong>饒恕不等於縱容、遺忘，也不一定等於和好。</strong>這些分別有助於牧養，也能避免把人推進不安全的處境。<span class="ev l1">可核對</span></li>
<li><strong>求寬恕與饒恕別人是兩個動作。</strong>站內有求寬恕的詩，但這科不替任何人決定誰先誰後。<span class="ev l2">詮釋</span></li>
</ol>""")
    f4 = flow(steps4(("艱難的環境", "戰亂、瘟疫"), ("寫成禱告", "飯前小禱告"), ("配上曲", "Crüger 1647"), ("今天的會眾", "唱出感恩")), "#be185d")
    p["s4"] = f4 + "\n" + c1 + "\n" + c2 + "\n" + sub41 + "\n" + sub42

    s5 = std_s5(
        "饒恕（Forgiveness）、浪子的比喻、Now Thank We All Our God、Come, Ye Thankful People, Come（英維基）；西 3:13、弗 4:32、帖前 5:18、詩 51:1（和合本）。",
        "「饒恕不是什麼」的教學排序；站內詩例與感恩、饒恕場合的對應。",
        "各神學傳統對饒恕條件的不同看法；饒恕的心理學與醫學研究；華人教會的饒恕牧養經驗；《求寬恕我》的歌詞與寫作背景。",
        ['<a href="E03-6-suffering-hope.html">E03.6 苦難與盼望（站內）</a>', '<a href="E03-2-relationships.html">E03.2 人際關係（站內）</a>',
         '<a href="../prisms/prism_12_pastoral.html">十五看法 · 12 牧養（站內）</a>', '<a href="../prisms/prism_03_text.html">十五看法 · 03 文字（站內）</a>',
         '<a href="../yt_library.html">聖詩影音庫（站內）</a>'],
        [wiki_li("Forgiveness", "Forgiveness", OK), wiki_li("Parable of the Prodigal Son", "Parable_of_the_Prodigal_Son", OK),
         wiki_li("Now Thank We All Our God", "Now_Thank_We_All_Our_God", OK), wiki_li("Come, Ye Thankful People, Come", "Come,_Ye_Thankful_People,_Come", OK),
         ext_li("BibleGateway 和合本：歌羅西書 3 章", bg_url("Colossians 3")), ext_li("BibleGateway 和合本：詩篇 51 篇", bg_url("Psalm 51"))],
        [yt_btn("sR6Kajdtt3M") + ' <a href="%s" target="_blank" rel="noopener">Now Thank We All Our God（Martijn de Groot 上傳；3:11）</a> %s' % (yt_url("sR6Kajdtt3M"), OK),
         yt_btn("97RSripZ3OI") + ' <a href="%s" target="_blank" rel="noopener">Now Thank We All（Andrew Remillard；2:10）</a> %s' % (yt_url("97RSripZ3OI"), OK)],
        ["本科講義（PDF／投影片） %s" % ev(3, "待製作"), "小組帶領單張（可列印） %s" % ev(3, "待製作")],
        ["饒恕 · Forgiveness", "感恩 · Gratitude", "縱容 · Condoning", "和好 · Reconciliation", "悔改 · Repentance", "浪子的比喻 · Prodigal Son",
         "收成節 · Harvest festival", "飯前禱告 · Table prayer", "牧養 · Pastoral care", "安全 · Safety"],
        ["饒恕的條件與次序，各神學傳統不同；本站不裁決。",
         "本科不是醫療、心理治療或法律建議；涉及傷害或危險時，請先尋求牧者與專業人員。",
         '<span class="pending">待核</span> 《求寬恕我》歌詞與背景；華人教會饒恕牧養經驗；饒恕的醫學研究。'])

    s6 = std_s6(steps4(("看", "練習 A：感恩清單"), ("玩", "配對小遊戲"), ("說", "練習 B：討論"), ("備", "練習 C：備課")),
                ("① 練習 A：感恩清單 · 5 分鐘 · 個人", "寫下三件這個星期讓你感謝的事（可以很小）。再選一首站內的感恩詩，看哪一句最像你的感謝。",
                 "我感謝……我選的詩是……最像我的一句是……"),
                ("② 配對小遊戲：這句話說的是什麼？", "答案取自 3.2 與維基 Forgiveness、Now Thank We All Our God、Come, Ye Thankful People, Come、Parable of the Prodigal Son（第一層「可核對」）。"),
                ("③ 練習 B：小組討論 · 10 分鐘 · 小組", "你覺得「饒恕」與「縱容」有什麼不同？你們教會有沒有一個安全的空間，讓人可以說出受傷的事，而不被催促？", "我們的討論記錄……"),
                ("④ 練習 C：備課 · 20 分鐘 · 教者", "設計一堂 15 分鐘的「感恩」小組：讀帖前 5:18，簡短講 Rinkart 的故事，再一起唱《今齊來感謝神》。另備一頁「饒恕不是什麼」的說明，並預備轉介資源。"),
                '<a href="E03-6-suffering-hope.html">打開 E03.6 苦難與盼望 →</a>',
                [("Rinkart 原稿把這首詩放在什麼標題下？", "Tisch-Gebetlein，飯前小禱告（維基）。"),
                 ("1637 年 Rinkart 主持了多少場葬禮？", "超過 4,000 場（維基）。"),
                 ("Alford 的 Come, Ye Thankful People, Come 原題是什麼？", "After Harvest（維基）。"),
                 ("饒恕就是縱容嗎？", "不是；維基區分饒恕與縱容、開脫、遺忘；理論家對是否包含和好意見不同。")],
                [("E03-6-suffering-hope.html", "同門 · 回看", "E03.6 苦難與盼望", "先走過傷痛"),
                 ("E03-7-emotion-stress.html", "同門 · 下一科", "E03.7 情緒與壓力", "日常的重擔"),
                 ("C02-4-soteriology.html", "跨門 · 信仰", "C02.4 救恩論", "神的饒恕")] + STD_NEXT_TAIL)
    pairs = [("有意、自願地改變對冒犯者的感受與態度", "饒恕"), ("Rinkart 原稿把這詩放在的小禱告類型", "飯前禱告"),
             ("1637 年 Rinkart 主持超過 4,000 場什麼", "葬禮"), ("Alford 的 After Harvest 屬於哪種節日詩", "收成節"),
             ("維基稱這則比喻是關於饒恕的著名比喻", "浪子的比喻")]
    opts = ["饒恕", "飯前禱告", "葬禮", "收成節", "浪子的比喻"]
    return finish(p, s1, s2, p["s3"], p["s4"], s5, s6, pairs, opts)
