# -*- coding: utf-8 -*-
from pagekit import *

FILE = "E03-5-ageing-death.html"

L_OLD = W("英維基 Old age", "Old_age")
L_FUN = W("英維基 Funeral", "Funeral")
L_GRIEF = W("英維基 Grief", "Grief")
L_HOSP = W("英維基 Hospice", "Hospice")
L_ABIDE = W("英維基 Abide with Me", "Abide_with_Me")
L_NEARER = W("英維基 Nearer, My God, to Thee", "Nearer,_My_God,_to_Thee")
B_PS71 = bib("詩 71:9", "Psalm 71:9")
B_2COR4 = bib("林後 4:16", "2 Corinthians 4:16")
B_PS23 = bib("詩 23:4", "Psalm 23:4")
B_LK24 = bib("路 24:29", "Luke 24:29")

SAFETY = ("金級（AI 起草・自動檢查通過・未經人審）。<b>本科只談詩歌與老年、死亡、哀傷的學習，不是醫療、輔導或危機處理的建議。</b>"
          "如果你或身邊的人正處於危險、嚴重的悲傷或絕望之中，請立刻聯絡牧者、醫生或當地專業人員與緊急服務；本站不列任何熱線，以免錯漏。")


def build():
    p = dict(code="E03.5", door="LIFE", zh="老年與死亡", en="Ageing & Death", type_label="LIFE 人生牧養型",
             lens_badge="看法 12 牧養 · 01 經文 · 09 教會", route_badge="站內路線：人生議題（待編號）")
    p["lead"] = ("人老了、親人離世，詩歌常常陪著我們。這一科只講五樣：老年、死亡與喪禮、哀傷、臨終關懷、與主同在；"
                 "再用站內兩首詩，看看詩歌怎樣陪伴人走過最難的時刻。")
    hook = "我們唱「與主同住」（Abide with Me）的時候，唱的是 Henry Francis Lyte 的詩；維基說，這是一首祈求神在一生與死亡中都與我們同在的禱告。"
    p["opening"] = opening(
        hook,
        '<blockquote>Abide with Me</blockquote>'
        '<p class="zh-t">詩題（Henry Francis Lyte，1847 年，公有領域）。站內詩頁題為「與主同住」，曲名 EVENTIDE。</p>',
        '<p style="margin:0 0 6px">%s</p>'
        '<p class="zh-t"><span class="pending">影片待補</span> 本科暫無已核實的影片；請按上方連結在 YouTube 搜尋，聽聽這首詩。</p>'
        % med("YouTube 搜尋", "https://www.youtube.com/results?search_query=Abide+with+Me+Eventide+hymn"),
        '<blockquote>他們卻強留他，說：時候晚了，日頭已經平西了，請你同我們住下罷！耶穌就進去，要同他們住下。<br>—— 路 24:29（和合本）</blockquote>' + B_LK24,
        '<span class="pending">名人引文待補</span>'
        '<blockquote>Grief is the response to the loss of something deemed important.</blockquote>'
        '<p class="zh-t"><b>這是維基對「哀傷」的描述，不是名人金句。</b>意譯：哀傷是對重要事物失去的反應。</p>' + L_GRIEF)

    neighbors = [
        dict(label="E03.6 苦難與盼望", sub="在苦難中的詩", href="E03-6-suffering-hope.html"),
        dict(label="E03.11 心理健康", sub="牧養與專業的分工", href="E03-11-mental-health-pastoral-care.html"),
        dict(label="E03.12 長者牧養與記憶事工", sub="與長者同行", href="E03-12-memory-ministry-with-the-elderly.html"),
        dict(label="E03.8 饒恕與感恩", sub="感恩與饒恕", href="E03-8-forgiveness-gratitude.html"),
        dict(label="D01.8 詩歌與禱告", sub="崇拜裡的禱告", href="D01-8-hymns-prayer.html"),
        dict(label="C02.6 末世論", sub="盼望的神學", href="C02-6-eschatology.html"),
    ]
    intro = ('<p><strong>老年與死亡（Ageing &amp; Death）</strong>這一科問的是：詩歌怎樣陪伴人面對衰老、離世與哀傷？維基說，老年的界線隨文化與時代而不同；'
             '哀傷是對重要事物失去的反應；臨終關懷（hospice）著重減輕痛苦，並照顧臨終者的情緒與靈性需要。'
             '本科只取五樣：<b>老年、死亡與喪禮、哀傷、臨終關懷、與主同在</b>。這一頁不是醫療或輔導，請見上方說明。</p>')
    three = [
        ("為什麼要學", "喪禮與探訪常要選詩；知道詩的來歷，可以選得更謹慎、更體貼。"),
        ("學完你能做什麼", "能說出老年、哀傷、臨終關懷的基本意思；能為探訪或喪禮選出一首相配的詩；知道什麼時候要找專業人員。"),
        ("這科不做什麼", "不提供醫療、輔導或危機建議；不評論各傳統的喪禮；不談死後的教義細節（見 C02.6）；不取代牧者。"),
    ]
    who = [("小白", "先看開場詩的第一行，想想「與主同住」是在祈求什麼。"),
           ("教者", "用 4.1 的兩首詩，讓學員說說「探訪時會怎樣用這首詩」。"),
           ("學者", "想核對，請看第 5 段與英維基各條目。")]
    s1 = std_s1("e1", "E03.5", "老年與死亡", "你在這裡 · 陪伴與記念", neighbors, DOORS["LIFE"]["c"],
                "老年與死亡在人生門的牧養一側：旁邊是苦難與盼望、心理健康、長者牧養與饒恕感恩，也連到禱告與末世論。方塊都可以點。", intro, three, who, note=SAFETY)

    f2 = flow(steps4(("看", "老年的處境"), ("聽", "哀傷的聲音"), ("找", "找合適的詩"), ("陪", "陪伴與轉介")), "#0f766e")
    s2 = f2 + "\n" + callout("小提醒：", "本頁不是醫療、輔導或危機建議。遇到嚴重的悲傷、絕望或危險，請立刻聯絡牧者、醫生或當地專業人員與緊急服務；本站不列熱線。", "warn")

    t = tree("老年與死亡", [
        ("老年", ["衰弱", "孤單"]),
        ("死亡", ["喪禮", "哀傷"]),
        ("陪伴", ["臨終關懷", "與主同在"]),
    ])
    r31 = [
        ["老年<div class=\"en-s\">Old age</div>", "接近或超過預期壽命的年齡；界線隨文化與時代而異", "詩 71:9；林後 4:16", "與主同住", evc(1, [L_OLD, B_PS71, B_2COR4])],
        ["喪禮<div class=\"en-s\">Funeral</div>", "與遺體最後處理相關的儀式；各文化與宗教不同", "—", "與主同住", evc(1, [L_FUN, L_ABIDE])],
        ["哀傷<div class=\"en-s\">Grief</div>", "對重要事物失去的反應，尤其是死亡", "詩 23:4", "—", evc(1, [L_GRIEF, B_PS23])],
        ["臨終關懷<div class=\"en-s\">Hospice</div>", "著重減輕痛苦、照顧臨終者情緒與靈性需要的護理", "—", "—", evc(1, [L_HOSP])],
        ["與主同在<div class=\"en-s\">Presence</div>", "在老與死中求神同在", "詩 23:4；路 24:29", "與主同住；更加與主接近", evc(2, [B_PS23, B_LK24, L_ABIDE, L_NEARER], "詮釋")],
    ]
    r32 = [
        ["老年", "維基：老年是接近並超過預期壽命的年齡；不是明確的生理階段，界線隨文化與時代不同", "詩 71:9；林後 4:16", "—", evc(1, [L_OLD, B_PS71, B_2COR4], "可核對")],
        ["老年的處境", "維基：長者面對退休、孤單與年齡歧視等社會問題", "—", "—", evc(1, [L_OLD], "可核對")],
        ["喪禮", "維基：與遺體最後處理相關的儀式；常見動機包括哀悼、慶祝生命、安慰遺屬；各文化與宗教不同", "—", "與主同住", evc(1, [L_FUN], "可核對")],
        ["哀傷", "維基：對失去的反應；除情緒外，還有身體、認知、社會、靈性等層面", "詩 23:4", "—", evc(1, [L_GRIEF, B_PS23], "可核對")],
        ["臨終關懷", "維基：著重緩解痛苦，優先考慮舒適與生活質素，並照顧情緒與靈性需要", "—", "—", evc(1, [L_HOSP], "可核對")],
    ]
    sub32 = sub("3.2 老年與死亡五詞（LIFE 人生牧養型）",
                "<p>下表取自英維基；<b>只取最基本的意思</b>，不是完整的老年學、哀傷輔導或醫療資料。</p>"
                + table(["詞", "意思（維基）", "經文例", "本站詩例", "證據 · 查證連結"], r32)
                + callout("界線：", "本表不是醫療、輔導或危機建議；也不評論各文化與宗教的喪禮。遇到嚴重的悲傷、絕望或危險，請找牧者、醫生或專業人員與緊急服務。", "warn"),
                block_tag="科型專屬 · LIFE")
    s3 = t + "\n" + table31(r31) + "\n" + sub32

    c1 = hymn_card("與主同住", "Abide with Me", "hymn_most_0095", [
        ("詞", "Henry Francis Lyte（1793–1847），英國聖公會神職（維基）"),
        ("背景", "維基：1847 年寫於他因肺結核將離世之時；這首詩是祈求神在一生與死亡中同在"),
        ("經文", "維基：與路 24:29（門徒請耶穌同住）相連"),
        ("曲", "最常用 EVENTIDE（William Henry Monk）（維基）")],
        vf("作者與背景") + "：見 " + L_ABIDE,
        extra_note="維基說這首詩的寫作年份有爭議（1820 年探訪垂死朋友，或 1847 年）；本站不作裁決。維基又說它在 Lyte 的喪禮上首次被唱，並常用於基督徒的喪禮。")
    c2 = hymn_card("更加與主接近", "Nearer, My God, to Thee", "hymn_most_0173", [
        ("詞", "Sarah Flower Adams；1841 年（維基）"),
        ("主題", "維基：重述雅各的夢（創 28:11–12）"),
        ("首次配曲", "Eliza Flower（作者的姊妹）（維基）"),
        ("流傳", "維基：傳說是鐵達尼號樂隊最後演奏的歌（alleged），及 1906 年 SS Valencia 沉沒時唱的歌")],
        vf("作者與主題") + "：見 " + L_NEARER,
        extra_note="鐵達尼號的說法，維基標明是「傳說」，本站不當作事實；這首詩的主題是雅各的夢與親近神。")
    r41 = [
        ["與主同住（0095）", "祈求神在一生與死亡中同在；常用於喪禮", "維基：1847 年；喪禮用", evc(1, [L_ABIDE])],
        ["更加與主接近（0173）", "以雅各的夢為主題，在苦難中仍求親近神", "維基：1841 年；鐵達尼說法為傳說", evc(1, [L_NEARER])],
    ]
    sub41 = sub("4.1 站內兩首：陪伴人走過最後的路", table(["聖詩", "看點", "備註", "證據 · 查證連結"], r41))
    sub42 = sub("4.2 三個觀察重點", """<ol>
<li><strong>詩歌可以陪伴，不必解釋。</strong>《與主同住》是一首禱告；維基說它祈求神在一生與死亡中同在。<span class="ev l1">可核對</span></li>
<li><strong>流行的故事不一定是事實。</strong>鐵達尼號的說法，維基標明為傳說；詩的歷史要看史料。<span class="ev l1">可核對</span></li>
<li><strong>探訪時的詩，要先看對方的處境。</strong>同一首詩，對有些人是安慰，對另一些人可能太重；怎樣選，是牧養上的判斷。<span class="ev l2">詮釋</span></li>
</ol>""")
    f4 = flow(steps4(("看", "老年的處境"), ("聽", "哀傷的聲音"), ("找", "找合適的詩"), ("陪", "陪伴與轉介")), "#0f766e")
    s4 = f4 + "\n" + c1 + "\n" + c2 + "\n" + sub41 + "\n" + sub42

    s5 = std_s5(
        "Old age、Funeral、Grief、Hospice、Abide with Me、Nearer, My God, to Thee（英維基）；詩 71:9、林後 4:16、詩 23:4、路 24:29（和合本）。",
        "「探訪時的詩要先看對方處境」等牧養上的說明；詩與老年、死亡的對應。",
        "醫療、輔導、危機處理與任何熱線；各文化與宗教的喪禮細節；死後的教義；各詩本的詩文差異；影片；教學的課時安排。",
        ['<a href="E03-6-suffering-hope.html">E03.6 苦難與盼望（站內）</a>', '<a href="E03-11-mental-health-pastoral-care.html">E03.11 心理健康（站內）</a>',
         '<a href="E03-12-memory-ministry-with-the-elderly.html">E03.12 長者牧養與記憶事工（站內）</a>', '<a href="../prisms/prism_12_pastoral.html">十五看法 · 12 牧養（站內）</a>',
         '<a href="../prisms/prism_01_scripture.html">十五看法 · 01 經文（站內）</a>', '<a href="../yt_library.html">聖詩影音庫（站內）</a>'],
        [wiki_li("Old age", "Old_age", OK), wiki_li("Funeral", "Funeral", OK), wiki_li("Grief", "Grief", OK), wiki_li("Hospice", "Hospice", OK),
         wiki_li("Abide with Me", "Abide_with_Me", OK), wiki_li("Nearer, My God, to Thee", "Nearer,_My_God,_to_Thee", OK)],
        ['<a href="https://www.youtube.com/results?search_query=Abide+with+Me+Eventide+hymn" target="_blank" rel="noopener">YouTube 搜尋：Abide with Me</a> %s <span class="pending">影片待補</span>' % OK],
        ["本科講義（PDF／投影片） %s" % ev(3, "待製作"), "探訪選詩提醒卡（可列印） %s" % ev(3, "待製作")],
        ["老年 · Old age", "喪禮 · Funeral", "哀傷 · Grief", "喪親 · Bereavement", "臨終關懷 · Hospice", "安寧照顧 · Palliative care",
         "探訪 · Visitation", "與主同在 · Presence", "安慰 · Comfort", "記念 · Remembrance"],
        ["尚未有已核實的影片；請自行搜尋判斷。",
         "本頁不是醫療、輔導或危機建議，也沒有列出任何熱線。",
         '<span class="pending">待核</span> 兩首詩在探訪與喪禮上的實際使用情況；《與主同住》的寫作年份有爭議，本站不裁決。'])

    s6 = std_s6(steps4(("看", "練習 A：看處境"), ("玩", "配對小遊戲"), ("說", "練習 B：討論"), ("備", "練習 C：備課")),
                ("① 練習 A：看處境 · 5 分鐘 · 個人", "想一位你認識的長者（不必寫名字），寫下他可能的需要，再想一首可能陪伴他的詩，並說明為什麼。",
                 "我想到的處境與詩……"),
                ("② 配對小遊戲：這句話說的是什麼？", "答案取自 3.2 與維基 Old age、Grief、Abide with Me（第一層「可核對」）。"),
                ("③ 練習 B：小組討論 · 10 分鐘 · 小組", "探訪病重的人時，唱詩好還是只靜靜陪伴好？什麼時候要請牧者或專業人員？（討論，不是專業建議）", "我們的討論記錄……"),
                ("④ 練習 C：備課 · 20 分鐘 · 教者", "設計一個 15 分鐘活動：用《與主同住》與詩 23:4，帶學員說說「陪伴」。結尾說明：本活動不是輔導或醫療，遇到嚴重情況請轉介牧者或專業人員。"),
                '<a href="E03-6-suffering-hope.html">打開 E03.6 苦難與盼望 →</a>',
                [("維基說哀傷是什麼？", "對重要事物失去的反應。"),
                 ("《與主同住》的作詞者是誰？", "Henry Francis Lyte。"),
                 ("《與主同住》最常用的曲調叫什麼？", "EVENTIDE。"),
                 ("維基怎樣描述鐵達尼號演奏《更加與主接近》的說法？", "傳說（alleged）。")],
                [("E03-6-suffering-hope.html", "同門 · 下一科", "E03.6 苦難與盼望", "在苦難中的詩"),
                 ("C02-6-eschatology.html", "跨門 · 信仰", "C02.6 末世論", "盼望的神學"),
                 ("E03-12-memory-ministry-with-the-elderly.html", "同門 · 延伸", "E03.12 長者牧養與記憶事工", "與長者同行")] + STD_NEXT_TAIL)
    pairs = [("對重要事物失去的反應", "哀傷"), ("《與主同住》的作詞者", "Henry Francis Lyte"),
             ("《與主同住》最常用的曲調", "EVENTIDE"), ("鐵達尼號演奏《更加與主接近》的說法，維基稱為什麼？", "傳說"),
             ("著重減輕痛苦、照顧臨終者需要的護理", "臨終關懷")]
    opts = ["哀傷", "Henry Francis Lyte", "EVENTIDE", "傳說", "臨終關懷"]
    return finish(p, s1, s2, s3, s4, s5, s6, pairs, opts)
