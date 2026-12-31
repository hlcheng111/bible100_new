# -*- coding: utf-8 -*-
from pagekit import *

FILE = "F02-hymn-writing-workshop.html"

L_METRE = W("英維基 Metre (hymn)", "Metre_(hymn)")
L_CM = W("英維基 Common metre", "Common_metre")
L_LM = W("英維基 Long metre", "Long_metre")
L_FPG = W("英維基 Fred Pratt Green", "Fred_Pratt_Green")
L_HS = W("英維基 The Hymn Society in the United States and Canada", "The_Hymn_Society_in_the_United_States_and_Canada")
L_OH = W("英維基 Old Hundredth", "Old_Hundredth")
TXT_URL = "https://thehymnsociety.org/text-writers-colloquium/"
TUNE_URL = "https://thehymnsociety.org/tune-writers-colloquium/"
L_TXT = web("Hymn Society：Text Writers Colloquium", TXT_URL)
L_TUNE = web("Hymn Society：Tune Writers Colloquium", TUNE_URL)
B_PS40 = bib("詩 40:3", "Psalm 40:3")
B_PS98 = bib("詩 98:1", "Psalm 98:1")


def build():
    p = dict(code="F02", door="SYNTH", zh="原創聖詩工作坊", en="Hymn Writing Workshop", type_label="SYNTH 綜合工作坊型",
             lens_badge="看法 15 創作 · 03 文字 · 05 曲調", route_badge="站內路線：綜合工作坊（待編號）")
    p["lead"] = ("寫一首新聖詩，不是等靈感，而是一個可以練習的流程：從經文開始，選格律，配上一首現成的曲，寫夠三節，再請人試唱、回饋。"
                 "這一科用 Hymn Society 的工作坊做法和英維基的格律說明，把這個流程拆成小步，讓小白也可以從一節開始。")
    hook = "我們唱「蒙主厚賜遍地美果」的時候，作者 Fred Pratt Green 是一位退休後才開始大量寫詩的衛理公會牧師（英維基）。"
    p["opening"] = opening(
        hook,
        '<blockquote>Praise God, from whom all blessings flow; <span class="pending">8</span><br>Praise Him, all creatures here below; <span class="pending">8</span><br>'
        'Praise Him above, ye heavenly host; <span class="pending">8</span><br>Praise Father, Son, and Holy Ghost. <span class="pending">8</span></blockquote>'
        '<p class="zh-t">Thomas Ken 的頌讚詩（公有領域）。每行 8 個音節，所以記作 8.8.8.8，即 Long Metre（L.M.）。站內詩頁題為「頌讚三一神」。</p>',
        '<p style="margin:0 0 6px">%s %s The Hymn Society 網上講座：C. Michael Hawn「Do You Have a Song?」（1:30:26）</p>'
        '<p class="zh-t"><b>提醒：</b>這是長片；本站未逐段核對它與「寫詩」的關係，只作為了解 Hymn Society 活動的入口。</p>'
        '<div class="player" data-player></div>' % (yt_btn("r-hVbxSevXs"), med("YouTube", yt_url("r-hVbxSevXs"))),
        '<blockquote>他使我口唱新歌，就是讚美我們神的話。許多人必看見而懼怕，並要倚靠耶和華。<br>—— 詩 40:3（和合本）</blockquote>' + B_PS40
        + '<blockquote>你們要向耶和華唱新歌！因為他行過奇妙的事；他的右手和聖臂施行救恩。<br>—— 詩 98:1（和合本）</blockquote>' + B_PS98,
        '<blockquote>It’s such a dangerous activity … you get this glow which you can mistake for religious experience.</blockquote>'
        '<p class="zh-t"><b>意譯：</b>這是一件很危險的事……你會得到一種光彩，可能誤以為是宗教經驗。<br>'
        '—— Fred Pratt Green 談唱詩，<b>此句由英維基 Fred Pratt Green 條目引述（轉引自 The Times 2000 年訃聞），原文出處本站未核對</b> '
        '<span class="pending">原書頁碼待補</span></p>' + L_FPG)

    neighbors = [
        dict(label="B02.1 詞作寫作", sub="先寫詞", href="B02-1-lyric-writing.html"),
        dict(label="B02.2 詞曲配合", sub="詞配曲", href="B02-2-text-tune-matching.html"),
        dict(label="B02.3 聖詩創作", sub="創作實務", href="B02-3-hymn-writing.html"),
        dict(label="A05.1 旋律與和聲寫作", sub="先寫曲", href="A05-1-melody-harmony-writing.html"),
        dict(label="F01 一首歌多科工作坊", sub="工作坊先修", href="F01-one-song-many-disciplines-workshop.html"),
        dict(label="F03 聖詩實地考察", sub="工作坊後續", href="F03-field-study-of-hymnody.html"),
    ]
    intro = ('<p><strong>原創聖詩工作坊</strong>這一科問的是：怎樣從零開始寫一首可以在教會唱的新詩？英維基說，格律（metre）標明詩每行的音節數，'
             '「提供一個將詩詞與合適曲調配對的方法」。Hymn Society 的寫詩工作坊也要求：<b>至少三節、最好是規則的格律、並建議一首現成的曲調</b>。'
             '本科只做三件事：<b>認識格律、走一遍寫詩流程、學會請人回饋</b>。<b>什麼才算好詩</b>，各傳統看法不同，本站不評分。</p>')
    three = [
        ("為什麼要學", "教會需要新的詩，也需要能自己動手的人；有流程，新手就能從一節開始。"),
        ("學完你能做什麼", "能數出一首詩每行的音節；能選一首現成曲調配上自己的詞；能寫出三節詩的草稿，並請人試唱。"),
        ("這科不做什麼", "不教作曲（見 A05.1）；不評分、不審核神學；不保證草稿可直接用於崇拜；版權問題見 D04.2。"),
    ]
    who = [("小白", "先在 3.2 的步驟表選一步，從一節開始寫。"),
           ("教者", "辦工作坊時，用 3.2 的步驟表分組。"),
           ("學者", "想查來源，請看第 5 段的證據三層與資料清單。")]
    s1 = std_s1("d1", "F02", "原創聖詩工作坊", "你在這裡 · 寫第一節", neighbors, DOORS["SYNTH"]["c"],
                "原創聖詩工作坊在綜合門：先修是 F01，後續是 F03。方塊都可以點。", intro, three, who)

    f2 = flow(steps4(("選經文", "從一段經文開始"), ("選格律與曲", "例如 L.M.、現成的曲調"), ("寫三節", "先寫，後改"), ("請人試唱", "回饋、再修")), "#7c3aed")
    s2 = f2 + "\n" + callout("小提醒：", "站內的現代詩（例如 Fred Pratt Green 的作品）仍受版權保護；本站只標來歷，不轉載全文。你的草稿用於崇拜或出版前，請看 D04.2。", "warn")

    t = tree("原創聖詩工作坊", [
        ("格律", ["音節數", "C.M.", "L.M."]),
        ("流程", ["選經文", "配既有曲", "寫三節"]),
        ("回饋", ["試唱", "請人讀", "修改"]),
    ])
    r31 = [
        ["格律<div class=\"en-s\">Metre</div>", "每行幾個音節", "—", "—", evc(1, [L_METRE])],
        ["普通格律<div class=\"en-s\">Common metre（C.M.）</div>", "8.6.8.6，四行", "—", "—", evc(1, [L_CM])],
        ["長格律<div class=\"en-s\">Long metre（L.M.）</div>", "8.8.8.8，四行", "—", "頌讚三一神；普天之下萬民萬族", evc(1, [L_LM, L_OH])],
        ["新歌<div class=\"en-s\">New song</div>", "聖經要我們唱新歌", "詩 40:3；詩 98:1", "—", evc(2, [B_PS40, B_PS98])],
        ["現代原創詩<div class=\"en-s\">Modern hymn text</div>", "牧者為禮儀需要而寫", "—", "蒙主厚賜遍地美果；音乐荣神", evc(1, [L_FPG])],
        ["寫詩工作坊<div class=\"en-s\">Writers colloquium</div>", "Hymn Society 的做法", "—", "—", evc(1, [L_TXT, L_TUNE])],
    ]
    r32 = [
        ["1 從經文開始<div class=\"en-s\">Start from Scripture</div>", "Richard Leach（Hymn Society 頁面）：常回應特定聖經段落，用新方式講熟悉的故事", "詩 40:3", "—", evc(1, [L_TXT], "可核對")],
        ["2 選格律<div class=\"en-s\">Choose a metre</div>", "維基：格律提供詩詞與曲調配對的方法", "—", "頌讚三一神", evc(1, [L_METRE], "可核對")],
        ["3 配現成曲調<div class=\"en-s\">Existing tune</div>", "工作坊要求：建議一首合適的現成曲調", "—", "普天之下萬民萬族", evc(1, [L_TXT], "可核對")],
        ["4 至少三節<div class=\"en-s\">At least three stanzas</div>", "工作坊要求：未發表的詩至少三節，最好是規則格律", "—", "—", evc(1, [L_TXT], "可核對")],
        ["5 請人回饋<div class=\"en-s\">Feedback</div>", "工作坊分兩部分：先講技巧，再讓導師對你的草稿回饋", "—", "—", evc(1, [L_TXT], "可核對")],
        ["6 曲調寫作<div class=\"en-s\">Tune writing</div>", "曲調工作坊：未發表的曲調，最好建議一首合適的現成詩詞", "—", "—", evc(1, [L_TUNE], "可核對")],
    ]
    sub32 = sub("3.2 寫詩工作坊步驟表（SYNTH 綜合工作坊型）",
                "<p>下表的「要求」取自 Hymn Society 網站上工作坊頁面（2026 年春季場次）的描述；<b>這是一個機構的做法，不是唯一的寫詩方法</b>。</p>"
                + table(["步驟", "做法（來源已標）", "經文例", "本站詩例", "證據 · 查證連結"], r32)
                + callout("界線：", "Hymn Society 是北美的機構，頁面上的收費、日期與導師可能已更新，本站只引用做法，不代為報名。", "warn"),
                block_tag="科型專屬 · SYNTH")
    p["s3"] = t + "\n" + table31(r31) + "\n" + sub32

    c1 = hymn_card("蒙主厚賜遍地美果", "For the Fruit of All Creation", "hymn_most_0083", [
        ("詞", "Fred Pratt Green（站內詩頁）"), ("曲", "AR HYD Y NOS（站內詩頁）"),
        ("作者", "英國衛理公會牧師；1928 年按立；退休後才開始大量寫詩（維基）"), ("特色", "維基：他的許多詩為現代教會的禮儀需要而寫")],
        vf("作者生平與寫作習慣") + "：見 " + L_FPG,
        extra_note="這首詩仍受版權保護，本站不轉載歌詞全文；寫作年份與背景本站未另核對。")
    c2 = hymn_card("音乐荣神", "When in Our Music God Is Glorified", "hymn_most_0181", [
        ("詞", "Fred Pratt Green（站內詩頁）"), ("曲", "ENGELBERG（站內詩頁）"),
        ("作者", "同一位作者；他的詩收入多個宗派的詩集（維基）"), ("特色", "一首「談詩歌本身」的詩，適合在工作坊作討論材料")],
        vf("作者資料") + "：見 " + L_FPG,
        extra_note="這首詩仍受版權保護，本站不轉載歌詞全文；歌詞內容的解讀屬詮釋，本站未另核對。")
    r41 = [
        ["頌讚三一神（0146）", "L.M.（8.8.8.8）的範例；Thomas Ken 的詞公有領域", "英維基 Long metre", evc(1, [L_LM])],
        ["普天之下萬民萬族（0001）", "站內詩頁標明曲調 Old Hundredth 與 L.M.", "英維基 Old Hundredth", evc(1, [L_OH])],
        ["蒙主厚賜遍地美果（0083）", "現代原創詩的例子（受版權保護）", "英維基 Fred Pratt Green", evc(1, [L_FPG])],
        ["音乐荣神（0181）", "同一作者；談詩歌本身（受版權保護）", "英維基 Fred Pratt Green", evc(1, [L_FPG])],
    ]
    sub41 = sub("4.1 站內四首：怎樣學寫詩", table(["聖詩", "為什麼放在這裡", "備註", "證據 · 查證連結"], r41))
    sub42 = sub("4.2 三個觀察重點", """<ol>
<li><strong>格律是工具，不是牢籠。</strong>維基說，格律提供詩詞與曲調配對的方法；有了格律，新詞就能借用現成的曲。<span class="ev l1">可核對</span></li>
<li><strong>專業寫作者也走流程。</strong>Hymn Society 的工作坊要求先有草稿、再有回饋。<span class="ev l1">可核對</span></li>
<li><strong>好詩要經過會眾的口。</strong>寫完不等於完成，試唱與修改是流程的一部分。<span class="ev l2">詮釋</span></li>
</ol>""")
    f4 = flow(steps4(("看範例", "L.M. 的頌讚詩"), ("選曲", "現成的曲調"), ("寫三節", "對照音節"), ("試唱修改", "請人回饋")), "#7c3aed")
    p["s4"] = f4 + "\n" + c1 + "\n" + c2 + "\n" + sub41 + "\n" + sub42

    s5 = std_s5(
        "格律（Metre）、Common metre、Long metre、Old Hundredth、Fred Pratt Green、The Hymn Society in the United States and Canada（英維基）；Hymn Society 的 Text Writers／Tune Writers Colloquium 頁面；詩 40:3、詩 98:1（和合本）。",
        "「流程六步」「格律是工具」等教學排序；站內詩例與寫作練習的對應。",
        "中文詞曲配合的聲調問題；中文聖詩的格律；華人教會的原創詩運動；各工作坊的實際成效；Pratt Green 詩作的寫作背景。",
        ['<a href="B02-1-lyric-writing.html">B02.1 詞作寫作（站內）</a>', '<a href="B02-2-text-tune-matching.html">B02.2 詞曲配合（站內）</a>',
         '<a href="D04-2-copyright-licensing.html">D04.2 版權與授權（站內）</a>', '<a href="../prisms/prism_15_making.html">十五看法 · 15 創作（站內）</a>',
         '<a href="../prisms/prism_03_text.html">十五看法 · 03 文字（站內）</a>', '<a href="../yt_library.html">聖詩影音庫（站內）</a>'],
        [wiki_li("Metre (hymn)", "Metre_(hymn)", OK), wiki_li("Common metre", "Common_metre", OK), wiki_li("Long metre", "Long_metre", OK),
         wiki_li("Old Hundredth", "Old_Hundredth", OK), wiki_li("Fred Pratt Green", "Fred_Pratt_Green", OK),
         wiki_li("The Hymn Society in the United States and Canada", "The_Hymn_Society_in_the_United_States_and_Canada", OK),
         ext_li("Hymn Society：Text Writers Colloquium", TXT_URL), ext_li("Hymn Society：Tune Writers Colloquium", TUNE_URL),
         ext_li("BibleGateway 和合本：詩篇 40 篇", bg_url("Psalm 40")), ext_li("BibleGateway 和合本：詩篇 98 篇", bg_url("Psalm 98"))],
        [yt_btn("r-hVbxSevXs") + ' <a href="%s" target="_blank" rel="noopener">The Hymn Society：C. Michael Hawn「Do You Have a Song?」（1:30:26，長片）</a> %s <span class="pending">與寫詩的關係待核</span>' % (yt_url("r-hVbxSevXs"), OK)],
        ["本科講義（PDF／投影片） %s" % ev(3, "待製作"), "寫詩工作坊單張（可列印） %s" % ev(3, "待製作")],
        ["格律 · Metre", "普通格律 · Common metre", "長格律 · Long metre", "音節 · Syllable", "詞 · Text", "曲調 · Tune",
         "草稿 · Draft", "試唱 · Sing-through", "回饋 · Feedback", "工作坊 · Workshop"],
        ["什麼才算好詩，各傳統看法不同；本站不評分。",
         "Hymn Society 的收費、日期與導師可能已更新；本站不代為報名。",
         '<span class="pending">待核</span> 中文格律與聲調；華人原創詩運動；Pratt Green 詩作的寫作背景。'])

    s6 = std_s6(steps4(("看", "練習 A：數音節"), ("玩", "配對小遊戲"), ("說", "練習 B：討論"), ("備", "練習 C：備課")),
                ("① 練習 A：數音節 · 5 分鐘 · 個人", "把開場的頌讚詩一行一行拍手，數每行音節。再選一首你熟悉的短詩，數一數它是不是 8.8.8.8 或 8.6.8.6。",
                 "我選的詩是……它的音節是……"),
                ("② 配對小遊戲：這句話說的是什麼？", "答案取自 3.2 與維基 Metre (hymn)、Common metre、Long metre、Fred Pratt Green（第一層「可核對」）。"),
                ("③ 練習 B：小組討論 · 10 分鐘 · 小組", "你覺得為什麼工作坊要求「建議一首現成的曲調」？你們教會有沒有人想嘗試寫新詩？需要什麼支援？", "我們的討論記錄……"),
                ("④ 練習 C：備課 · 20 分鐘 · 教者", "設計一堂 30 分鐘的小工作坊：讀詩 98:1，選 L.M. 曲調，每組寫一節四行詩，最後一起唱。留意草稿的版權與神學審核由教會負責。"),
                '<a href="F03-field-study-of-hymnody.html">打開 F03 聖詩實地考察 →</a>',
                [("L.M. 是什麼格律？", "8.8.8.8，四行，每行八個音節（維基）。"),
                 ("C.M. 是什麼格律？", "8.6.8.6，四行（維基）。"),
                 ("Fred Pratt Green 什麼時候開始大量寫詩？", "退休之後（維基）。"),
                 ("寫新詩前，可以先做什麼？", "選一段經文與一首現成曲調，再寫三節。")],
                [("F03-field-study-of-hymnody.html", "同門 · 下一科", "F03 聖詩實地考察", "走進教會"),
                 ("F01-one-song-many-disciplines-workshop.html", "同門 · 回看", "F01 一首歌多科工作坊", "先修"),
                 ("B02-3-hymn-writing.html", "跨門 · 文字", "B02.3 聖詩創作", "創作實務")] + STD_NEXT_TAIL)
    pairs = [("標明詩每行音節數的做法", "格律"), ("8.8.8.8，四行", "長格律"), ("8.6.8.6，四行", "普通格律"),
             ("Hymn Society 要求工作坊投稿至少幾節", "三節"), ("Fred Pratt Green 開始大量寫詩的時期", "退休後")]
    opts = ["格律", "長格律", "普通格律", "三節", "退休後"]
    return finish(p, s1, s2, p["s3"], p["s4"], s5, s6, pairs, opts)
