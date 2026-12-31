# -*- coding: utf-8 -*-
from pagekit import *

FILE = "C02-8-prayer.html"

L_CP = W("英維基 Christian prayer", "Christian_prayer")
L_LP = W("英維基 Lord's Prayer", "Lord's_Prayer")
L_NEARER = W("英維基 Nearer, My God, to Thee", "Nearer,_My_God,_to_Thee")
L_HAWKS = W("英維基 Annie Hawks", "Annie_Hawks")
B_MT6 = bib("太 6:9–10", "Matthew 6:9-10")
B_LK11 = bib("路 11:1", "Luke 11:1")
B_PHIL4 = bib("腓 4:6", "Philippians 4:6")
B_1TH5 = bib("帖前 5:17", "1 Thessalonians 5:17")


def build():
    p = dict(code="C02.8", door="THEO", zh="禱告", en="Prayer", type_label="THEO 信仰概念型",
             lens_badge="看法 02 神學 · 08 禮儀", route_badge="站內路線：聖經與神學（待編號）")
    p["lead"] = ("許多聖詩本身就是禱告。這一科只講五樣：禱告、主禱文、祈求與感謝、固定時辰、禱告的姿勢；"
                 "再用站內兩首詩，看看詩人怎樣把禱告唱出來。（崇拜中詩歌與禱告怎樣配合，見 D01.8。）")
    hook = "我們唱「更加與主接近」的時候，是在唱一首禱告：維基說，這首詩是 Sarah Flower Adams 在 1841 年所寫，改寫自雅各的夢。"
    p["opening"] = opening(
        hook,
        '<blockquote>Nearer, my God, to Thee, nearer to Thee!<br>E\'en though it be a cross that raiseth me;</blockquote>'
        '<p class="zh-t">Sarah Flower Adams 詩（1841；公有領域；英維基引錄）第一節首二行。站內詩頁題為「更加與主接近」。</p>',
        '<p style="margin:0 0 6px">%s</p>'
        '<p class="zh-t"><span class="pending">影片待補</span> 本科暫無已核實的影片；請按上方連結在 YouTube 搜尋，聽聽這首禱告詩。</p>'
        % med("YouTube 搜尋", "https://www.youtube.com/results?search_query=Nearer+My+God+to+Thee+hymn"),
        '<blockquote>所以，你們禱告要這樣說：我們在天上的父：願人都尊你的名為聖。願你的國降臨；願你的旨意行在地上，如同行在天上。<br>—— 太 6:9–10（和合本）</blockquote>' + B_MT6,
        '<span class="pending">名人引文待補</span>'
        '<blockquote>The most prominent prayer among Christians is the Lord\'s Prayer, which according to the gospel accounts is how Jesus taught his disciples to pray.</blockquote>'
        '<p class="zh-t"><b>這是維基對「基督教禱告」的描述，不是名人金句。</b>意譯：基督徒最主要的禱告是主禱文；福音書記載，這是耶穌教導門徒禱告的方式。</p>' + L_CP)

    neighbors = [
        dict(label="C02.1 神論", sub="我們向誰禱告", href="C02-1-doctrine-of-god.html"),
        dict(label="C02.3 聖靈論", sub="聖靈與禱告", href="C02-3-pneumatology.html"),
        dict(label="C02.9 恩典與信心", sub="恩與信的關係", href="C02-9-grace-faith.html"),
        dict(label="C01.4 詩篇", sub="以色列的禱告詩", href="C01-4-psalms.html"),
        dict(label="D01.8 詩歌與禱告", sub="崇拜裡的配合", href="D01-8-hymns-prayer.html"),
        dict(label="C04.1 詩歌靈修法", sub="用詩歌個人靈修", href="C04-1-hymn-based-devotion.html"),
    ]
    intro = ('<p><strong>禱告（Prayer）</strong>這一科問的是：基督徒的禱告是什麼？有什麼形式？聖詩怎樣唱禱告？維基說，禱告可以是即興的，也可以是照著文本讀的；'
             '最主要的禱告是主禱文。本科只取五樣：<b>禱告、主禱文、祈求與感謝、固定時辰、禱告的姿勢</b>。'
             '崇拜中詩歌與禱告的配合見 D01.8，用詩歌個人靈修見 C04.1。</p>')
    three = [
        ("為什麼要學", "許多聖詩本身就是禱告；懂得禱告的形式，才懂得詩在「對誰說話」。"),
        ("學完你能做什麼", "能說出五個禱告詞各是什麼意思；能分辨詩是對神說話，還是對人說話；知道各傳統的禱告習慣不同。"),
        ("這科不做什麼", "不教某種「正確」的禱告方式；不評論各傳統的禱告習慣；不取代牧者的教導。"),
    ]
    who = [("小白", "先看開場詩的第一行，想想「這是對誰說的話」。"),
           ("教者", "用 4.1 的兩首詩，讓學員說說「這首詩是在向誰說話」。"),
           ("學者", "想核對，請看第 5 段與英維基各條目。")]
    s1 = std_s1("d1", "C02.8", "禱告", "你在這裡 · 向神說話", neighbors, DOORS["THEO"]["c"],
                "禱告在信仰門的教義區：旁邊是神論、聖靈論、恩典與信心，也連到詩篇、崇拜與靈修。方塊都可以點。", intro, three, who)

    f2 = flow(steps4(("讀", "讀詩句"), ("問", "對誰說話"), ("分", "祈求或感謝"), ("唱", "唱成禱告")), "#c2410c")
    s2 = f2 + "\n" + callout("小提醒：", "各傳統的禱告習慣（固定時辰、姿勢、用文本或即興）不同。本科只說維基所述的基本事實，不評論哪一種較好。", "warn")

    t = tree("禱告", [
        ("內容", ["祈求", "感謝", "讚美"]),
        ("形式", ["即興", "文本", "主禱文"]),
        ("習慣", ["固定時辰", "姿勢"]),
    ])
    r31 = [
        ["禱告<div class=\"en-s\">Prayer</div>", "基督教虔誠生活的重要活動，有多種形式", "帖前 5:17", "更加與主接近", evc(1, [L_CP, B_1TH5, L_NEARER])],
        ["主禱文<div class=\"en-s\">Lord's Prayer</div>", "耶穌教導門徒的禱告", "太 6:9–10；路 11:1", "—", evc(1, [L_LP, L_CP, B_MT6, B_LK11])],
        ["祈求與感謝<div class=\"en-s\">Petition &amp; thanks</div>", "把所要的告訴神，並帶著感謝", "腓 4:6", "我時刻需要你", evc(2, [B_PHIL4, L_HAWKS], "詮釋")],
        ["固定時辰<div class=\"en-s\">Fixed hours</div>", "早期教會即有每日固定時辰禱告的教導", "—", "—", evc(1, [L_CP])],
        ["姿勢<div class=\"en-s\">Gesture</div>", "常見姿勢：合手、低頭、跪下、俯伏", "—", "—", evc(1, [L_CP])],
    ]
    r32 = [
        ["禱告", "維基：基督教虔誠生活的重要活動；可以是即興的，也可以是照著文本（如日課經）讀的", "帖前 5:17", "更加與主接近", evc(1, [L_CP, B_1TH5], "可核對")],
        ["主禱文", "維基：基督徒最主要的禱告；福音書記載是耶穌教導門徒的方式（如太 6:9–13）", "太 6:9–10；路 11:1", "—", evc(1, [L_CP, L_LP, B_MT6, B_LK11], "可核對")],
        ["一日三次", "維基：《十二使徒遺訓》指示信徒每日三次唸主禱文，受舊約詩 55:17 與但 6:10 的影響", "—", "—", evc(1, [L_CP], "可核對")],
        ["七個時辰", "維基：自早期教會就教導每日七次的固定禱告；Hippolytus 的《使徒傳統》", "—", "—", evc(1, [L_CP], "可核對")],
        ["姿勢", "維基：常見的禱告姿勢包括合手、低頭、跪下與俯伏", "—", "—", evc(1, [L_CP], "可核對")],
    ]
    sub32 = sub("3.2 禱告五詞（THEO 信仰概念型）",
                "<p>下表取自英維基；<b>只取最基本的意思</b>，不是完整的禱告神學。</p>"
                + table(["詞", "意思（維基）", "經文例", "本站詩例", "證據 · 查證連結"], r32)
                + callout("界線：", "本表不評論各傳統的禱告習慣；「詩例」只標哪一首詩可用來觀察「向神說話」這種形式。", "warn"),
                block_tag="科型專屬 · THEO")
    s3 = t + "\n" + table31(r31) + "\n" + sub32

    c1 = hymn_card("更加與主接近", "Nearer, My God, to Thee", "hymn_most_0173", [
        ("詞", "Sarah Flower Adams；1841 年於 Loughton, Essex（維基）"),
        ("經文根據", "維基：改寫創 28:11–12 雅各的夢"),
        ("曲", "維基：英國多配 Horbury（Dykes，1861）；其他地方多配 Bethany（Mason，1856）"),
        ("傳說", "維基：相傳是 Titanic 沉沒前樂隊所奏的最後一首（維基稱 alleged）")],
        vf("詞的寫作背景與曲調") + "：見 " + L_NEARER,
        extra_note="Titanic 的說法只是「相傳」，本站不作裁決。")
    c2 = hymn_card("我時刻需要你", "I Need Thee Every Hour", "hymn_most_0070", [
        ("詞", "Annie S. Hawks；1872 年於 Brooklyn（維基）"),
        ("曲", "Robert Lowry；他把五段詩配曲並加上副歌（維基引 Lowry）"),
        ("影響", "維基：據說在她去世時，是被翻譯成最多外語的現代聖詩"),
        ("曲名", "NEED（本站詩庫）")],
        vf("詞曲作者與寫作年份") + "：見 " + L_HAWKS,
        extra_note="維基引 Hawks 的話：這首詩「是預言性的，不是出於個人的悲傷」；本站只照引。")
    r41 = [
        ["更加與主接近（0173）", "向神說話：「更加與主接近」；改寫雅各的夢", "維基：1841 年；創 28", evc(1, [L_NEARER])],
        ["我時刻需要你（0070）", "祈求：「我時刻需要你」；Lowry 加上副歌", "維基：1872 年；Hawks 條", evc(1, [L_HAWKS])],
    ]
    sub41 = sub("4.1 站內兩首：把禱告唱出來", table(["聖詩", "禱告上的看點", "備註", "證據 · 查證連結"], r41))
    sub42 = sub("4.2 三個觀察重點", """<ol>
<li><strong>詩是「你」在說話。</strong>兩首詩都直接向神說「Thee」；這是辨認禱告詩的簡單方法。<span class="ev l2">詮釋</span></li>
<li><strong>同一首詩可以配不同的曲。</strong>維基說《更加與主接近》在英國多配 Horbury，其他地方多配 Bethany。<span class="ev l1">可核對</span></li>
<li><strong>禱告可以先是詩，後是曲。</strong>Hawks 先寫詞，Lowry 後來才配曲並加上副歌（維基）。<span class="ev l1">可核對</span></li>
</ol>""")
    f4 = flow(steps4(("讀", "讀詩句"), ("問", "對誰說話"), ("分", "祈求或感謝"), ("唱", "唱成禱告")), "#c2410c")
    s4 = f4 + "\n" + c1 + "\n" + c2 + "\n" + sub41 + "\n" + sub42

    s5 = std_s5(
        "Christian prayer、Lord's Prayer、Nearer, My God, to Thee、Annie Hawks（英維基）；太 6:9–10、路 11:1、腓 4:6、帖前 5:17（和合本）。",
        "「詩是『你』在說話」「祈求與感謝」等教學說明；詩例與禱告概念的對應。",
        "各傳統的禱告神學；詩篇作為禱告；各詩本的詩文差異；影片；教學的課時安排。",
        ['<a href="D01-8-hymns-prayer.html">D01.8 詩歌與禱告（站內）</a>', '<a href="C04-1-hymn-based-devotion.html">C04.1 詩歌靈修法（站內）</a>',
         '<a href="C01-4-psalms.html">C01.4 詩篇（站內）</a>', '<a href="../prisms/prism_02_theology.html">十五看法 · 02 神學（站內）</a>',
         '<a href="../prisms/prism_08_liturgy.html">十五看法 · 08 禮儀（站內）</a>', '<a href="../yt_library.html">聖詩影音庫（站內）</a>'],
        [wiki_li("Christian prayer", "Christian_prayer", OK), wiki_li("Lord's Prayer", "Lord's_Prayer", OK),
         wiki_li("Nearer, My God, to Thee", "Nearer,_My_God,_to_Thee", OK), wiki_li("Annie Hawks", "Annie_Hawks", OK)],
        ['<a href="https://www.youtube.com/results?search_query=Nearer+My+God+to+Thee+hymn" target="_blank" rel="noopener">YouTube 搜尋：Nearer, My God, to Thee</a> %s <span class="pending">影片待補</span>' % OK],
        ["本科講義（PDF／投影片） %s" % ev(3, "待製作"), "禱告詞對照卡（可列印） %s" % ev(3, "待製作")],
        ["禱告 · Prayer", "主禱文 · Lord's Prayer", "祈求 · Petition", "感謝 · Thanksgiving", "固定時辰 · Fixed hours", "日課經 · Breviary",
         "姿勢 · Gesture", "格律詩篇 · Metrical psalm", "副歌 · Refrain", "靈修 · Devotion"],
        ["尚未有已核實的影片；請自行搜尋判斷。",
         "各傳統的禱告習慣，本站不評論；Titanic 的說法只是「相傳」。",
         '<span class="pending">待核</span> 各詩本的詩文差異；各傳統的禱告神學。'])

    s6 = std_s6(steps4(("看", "練習 A：對誰說話"), ("玩", "配對小遊戲"), ("說", "練習 B：討論"), ("備", "練習 C：備課")),
                ("① 練習 A：對誰說話 · 5 分鐘 · 個人", "選一首詩，找出它是對神說話（你），還是對人說話（我們）；寫下三個證據。",
                 "我選的詩與三個證據……"),
                ("② 配對小遊戲：這句話說的是什麼？", "答案取自 3.2 與維基 Christian prayer、Lord's Prayer、Nearer My God To Thee（第一層「可核對」）。"),
                ("③ 練習 B：小組討論 · 10 分鐘 · 小組", "唱一首禱告詩，和默默禱告有什麼不同？各有什麼好處？", "我們的討論記錄……"),
                ("④ 練習 C：備課 · 20 分鐘 · 教者", "設計一個 15 分鐘活動：先讀太 6:9–10，再唱一首禱告詩，讓學員說說「這首詩在禱告什麼」。結尾說明：各傳統的禱告方式不同。"),
                '<a href="D01-8-hymns-prayer.html">打開 D01.8 詩歌與禱告 →</a>',
                [("維基說基督徒最主要的禱告是什麼？", "主禱文。"),
                 ("《更加與主接近》改寫自哪個故事？", "雅各的夢。"),
                 ("《我時刻需要你》是誰寫的詞？", "Annie S. Hawks。"),
                 ("《更加與主接近》在英國多配哪一首曲？", "Horbury。")],
                [("D01-8-hymns-prayer.html", "跨門 · 教會", "D01.8 詩歌與禱告", "崇拜裡的配合"),
                 ("C04-1-hymn-based-devotion.html", "同門 · 延伸", "C04.1 詩歌靈修法", "用詩歌個人靈修"),
                 ("C01-4-psalms.html", "同門 · 聖經", "C01.4 詩篇", "以色列的禱告詩")] + STD_NEXT_TAIL)
    pairs = [("基督徒最主要的禱告", "主禱文"), ("《更加與主接近》改寫自誰的夢？", "雅各的夢"),
             ("《我時刻需要你》的作詞者", "Annie S. Hawks"), ("《更加與主接近》在英國多配哪一首曲？", "Horbury"),
             ("維基說，禱告可以是即興的，也可以是照著什麼讀的？", "文本")]
    opts = ["主禱文", "雅各的夢", "Annie S. Hawks", "Horbury", "文本"]
    return finish(p, s1, s2, s3, s4, s5, s6, pairs, opts)
