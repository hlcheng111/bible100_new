# -*- coding: utf-8 -*-
from pagekit import *

FILE = "A01-6-musical-form.html"

L_FORM = W("英維基 Musical form", "Musical_form")
L_STROPHIC = W("英維基 Strophic form", "Strophic_form")
L_THROUGH = W("英維基 Through-composed", "Through-composed")
L_REFRAIN = W("英維基 Refrain", "Refrain")
L_TUNE = W("英維基 Hymn tune", "Hymn_tune")
L_JOY = W("英維基 Joy to the World", "Joy_to_the_World")
L_STORY = W("英維基 I Love to Tell the Story", "I_Love_to_Tell_the_Story")
B_PS98 = bib("詩 98:1", "Psalm 98:1")


def build():
    p = dict(code="A01.6", door="MUSIC", zh="曲式", en="Musical Form", type_label="MUSIC 音樂技術型",
             lens_badge="看法 04 音樂 · 05 曲調", route_badge="站內路線：音樂技術（待編號）")
    p["lead"] = ("一首詩有四節，曲卻只有一段，唱四次，這是最常見的聖詩曲式。這一科只講四樣：分節歌（strophic）、"
                 "變化分節、通譜體（through-composed）、副歌；再用站內兩首詩，認出它們在一首詩的哪個位置。")
    hook = "我們唱「普世歡騰」的時候，每一節都唱同一段旋律：維基說，這叫分節歌，是最簡單也最持久的曲式。"
    p["opening"] = opening(
        hook,
        '<blockquote>Joy to the world! the Lord is come;<br>Let earth receive her King;<br>Let every heart prepare Him room,<br>And heaven and nature sing.</blockquote>'
        '<p class="zh-t">Isaac Watts 的詞（1719；公有領域）第一節。站內詩頁題為「普世歡騰，救主降臨！」。</p>',
        '<p style="margin:0 0 6px">%s</p>'
        '<p class="zh-t"><span class="pending">影片待補</span> 本科暫無已核實的《普世歡騰》影片；請按上方連結在 YouTube 搜尋，並留意每一節的旋律是否相同。</p>'
        % med("YouTube 搜尋", "https://www.youtube.com/results?search_query=Joy+to+the+World+hymn"),
        '<blockquote>你們要向耶和華唱新歌！因為他行過奇妙的事；他的右手和聖臂施行救恩。<br>—— 詩 98:1（和合本）</blockquote>' + B_PS98,
        '<span class="pending">名人引文待補</span>'
        '<blockquote>Strophic form is a song structure in which all verses or stanzas of the text are sung to the same music.</blockquote>'
        '<p class="zh-t"><b>這是維基對「分節歌」的描述，不是名人金句。</b>意譯：分節歌是一種歌曲結構，每節詩詞都用同一段音樂來唱。</p>' + L_STROPHIC)

    neighbors = [
        dict(label="A01.2 樂理", sub="調、音階、拍號", href="A01-2-music-theory.html"),
        dict(label="A01.3 節奏", sub="拍子與時值", href="A01-3-rhythm.html"),
        dict(label="A01.5 和聲", sub="多聲部怎麼疊", href="A01-5-harmony.html"),
        dict(label="A05.2 曲式設計", sub="自己設計結構", href="A05-2-form-design.html"),
        dict(label="B02.2 填詞與曲詞配合", sub="詞怎樣配曲", href="B02-2-text-tune-matching.html"),
        dict(label="D01.3 詩歌選擇", sub="崇拜裡怎樣選", href="D01-3-song-selection.html"),
    ]
    intro = ('<p><strong>曲式（Musical Form）</strong>這一科問的是：一首詩的曲，結構是怎樣排的？維基說「曲式」指一首樂曲或演奏的結構。'
             '聖詩最常見的是<b>分節歌</b>：每一節用同一段曲。本科只取四樣：<b>分節歌、變化分節、通譜體、副歌</b>。'
             '節奏見 A01.3，和聲見 A01.5，自己設計見 A05.2。</p>')
    three = [
        ("為什麼要學", "知道曲式，才知道一首詩要重複唱幾次，會眾才能很快學會。"),
        ("學完你能做什麼", "能說出一首詩是分節歌、有副歌，還是通譜體；能指出副歌在哪裡。"),
        ("這科不做什麼", "不教作曲（見 A05）；不分析複雜的古典曲式；不評論哪種曲式較好。"),
    ]
    who = [("小白", "先看開場《普世歡騰》，數一數每一節的旋律是否一樣。"),
           ("教者", "用 4.1 的兩首詩，讓學員認出「分節」與「副歌」。"),
           ("學者", "想核對，請看第 5 段與英維基各條目。")]
    s1 = std_s1("m6", "A01.6", "曲式", "你在這裡 · 同一段曲重複唱", neighbors, DOORS["MUSIC"]["c"],
                "曲式在音樂門的技術區：旁邊是樂理、節奏、和聲，也連到作曲與選歌。方塊都可以點。", intro, three, who)

    f2 = flow(steps4(("聽", "先聽一遍"), ("數", "數有幾節"), ("比", "每節曲是否同"), ("找", "有沒有副歌")), "#c2410c")
    s2 = f2 + "\n" + callout("小提醒：", "維基說「副歌」（refrain）與「合唱段」（chorus）常被混用，但嚴格來說不同：副歌是一節裡反覆的一行，合唱段則是獨立的段落。討論時先說清楚。", "warn")

    t = tree("曲式", [
        ("每節同曲", ["分節歌 A A A", "變化分節 A A′ A″"]),
        ("每節新曲", ["通譜體"]),
        ("有反覆段", ["副歌", "合唱段"]),
    ])
    r31 = [
        ["曲式<div class=\"en-s\">Form</div>", "一首樂曲或演奏的結構", "—", "—", evc(1, [L_FORM])],
        ["分節歌<div class=\"en-s\">Strophic</div>", "每節詩詞都用同一段音樂", "詩 98:1", "普世歡騰，救主降臨！", evc(1, [L_STROPHIC, L_JOY])],
        ["變化分節<div class=\"en-s\">Modified strophic</div>", "有些節稍作變化（A A′ A″）", "—", "—", evc(1, [L_STROPHIC])],
        ["通譜體<div class=\"en-s\">Through-composed</div>", "每一節都有新的音樂", "—", "—", evc(1, [L_THROUGH, L_STROPHIC])],
        ["副歌<div class=\"en-s\">Refrain</div>", "詩或歌裡反覆出現的行或句", "—", "我愛傳揚主福音", evc(1, [L_REFRAIN, L_STORY])],
    ]
    r32 = [
        ["分節歌", "維基：又稱 AAA 歌曲形式；所有詩節都用同一音樂；是最簡單也最持久的曲式", "詩 98:1", "普世歡騰，救主降臨！", evc(1, [L_STROPHIC, L_JOY], "可核對")],
        ["變化分節", "維基：在某些詩節稍作變化（A A′ A″），像簡單的主題與變奏", "—", "—", evc(1, [L_STROPHIC], "可核對")],
        ["通譜體", "維基：與分節歌對比，每一節都有新的音樂", "—", "—", evc(1, [L_STROPHIC, L_THROUGH], "可核對")],
        ["副歌", "維基：詩或歌裡反覆的行或句，即歌的「合唱段」", "—", "我愛傳揚主福音", evc(1, [L_REFRAIN, L_STORY], "可核對")],
        ["詩曲配合", "維基：許多曲子可配同一詩，只要格律相合", "—", "—", evc(1, [L_TUNE], "可核對")],
    ]
    sub32 = sub("3.2 曲式五詞（MUSIC 音樂技術型）",
                "<p>下表取自英維基；<b>只取最基本的意思</b>，不是完整的曲式學。</p>"
                + table(["詞", "意思（維基）", "經文例", "本站詩例", "證據 · 查證連結"], r32)
                + callout("界線：", "本表不判斷哪種曲式較好；「詩例」只標哪一首適合拿來認識這種曲式。", "warn"),
                block_tag="科型專屬 · MUSIC")
    s3 = t + "\n" + table31(r31) + "\n" + sub32

    c1 = hymn_card("普世歡騰，救主降臨！", "Joy to the World", "hymn_most_0029", [
        ("詞", "Isaac Watts；1719 年（維基）"), ("今日曲", "Lowell Mason 於 1848 年的編曲，曲調傳說出自 Handel（維基稱「attributed」）"),
        ("詞的來源", "維基：是對詩 98 與創世記 3 的基督教詮釋"), ("曲名", "Antioch（維基）")],
        vf("曲調來源與詩 98") + "：見 " + L_JOY,
        extra_note="曲調是否真的出自 Handel，本站不作裁決，只照維基寫「被認為出自」。")
    c2 = hymn_card("我愛傳揚主福音", "I Love to Tell the Story", "hymn_most_0064", [
        ("詞", "Katherine Hankey；1866 年（維基）"), ("曲", "William G. Fischer；1869 年，收入 Fischer's Joyful Songs（維基）"),
        ("副歌", "維基：「I love to tell the story, 'twill be my theme in glory, To tell the old, old story of Jesus and His love」"),
        ("看點", "每節之後都回到同一個副歌")],
        vf("詞曲作者與副歌") + "：見 " + L_STORY,
        extra_note="副歌在每節之後重複出現，這是辨認「有副歌」的簡單方法。")
    r41 = [
        ["普世歡騰（0029）", "分節歌：每節同一段曲", "維基：今日通行的是 Mason 1848 年的編曲", evc(1, [L_JOY])],
        ["我愛傳揚主福音（0064）", "有副歌：每節之後回到同一句", "維基列出副歌原文", evc(1, [L_STORY])],
    ]
    sub41 = sub("4.1 站內兩首：分節歌與副歌", table(["聖詩", "曲式上的看點", "備註", "證據 · 查證連結"], r41))
    sub42 = sub("4.2 三個觀察重點", """<ol>
<li><strong>四節詩，同一段曲。</strong>維基說分節歌是最簡單也最持久的曲式。<span class="ev l1">可核對</span></li>
<li><strong>副歌像一個「錨」。</strong>每一節之後都回到同一句，會眾很快就能跟著唱。<span class="ev l2">詮釋</span></li>
<li><strong>詞多曲少，是為了好教好學。</strong>這是教學建議，不是維基內容。<span class="ev l2">詮釋</span></li>
</ol>""")
    f4 = flow(steps4(("聽", "先聽一遍"), ("數", "數有幾節"), ("比", "每節曲是否同"), ("找", "有沒有副歌")), "#c2410c")
    s4 = f4 + "\n" + c1 + "\n" + c2 + "\n" + sub41 + "\n" + sub42

    s5 = std_s5(
        "Musical form、Strophic form、Refrain、Hymn tune、Joy to the World、I Love to Tell the Story（英維基）；詩 98:1（和合本）。",
        "「副歌像錨」「詞多曲少好教好學」等教學提醒；詩例與曲式概念的對應。",
        "古典曲式（奏鳴曲式、迴旋曲式）；福音詩的歷史；各詩本的曲式標示；影片；教學的課時安排。",
        ['<a href="A01-3-rhythm.html">A01.3 節奏（站內）</a>', '<a href="A01-5-harmony.html">A01.5 和聲（站內）</a>',
         '<a href="A05-2-form-design.html">A05.2 曲式設計（站內）</a>', '<a href="../prisms/prism_04_music.html">十五看法 · 04 音樂（站內）</a>',
         '<a href="../prisms/prism_05_tune.html">十五看法 · 05 曲調（站內）</a>', '<a href="../yt_library.html">聖詩影音庫（站內）</a>'],
        [wiki_li("Musical form", "Musical_form", OK), wiki_li("Strophic form", "Strophic_form", OK), wiki_li("Through-composed", "Through-composed", OK),
         wiki_li("Refrain", "Refrain", OK), wiki_li("Hymn tune", "Hymn_tune", OK), wiki_li("Joy to the World", "Joy_to_the_World", OK),
         wiki_li("I Love to Tell the Story", "I_Love_to_Tell_the_Story", OK)],
        ['<a href="https://www.youtube.com/results?search_query=Joy+to+the+World+hymn" target="_blank" rel="noopener">YouTube 搜尋：Joy to the World</a> %s <span class="pending">影片待補</span>' % OK],
        ["本科講義（PDF／投影片） %s" % ev(3, "待製作"), "曲式認識卡（可列印） %s" % ev(3, "待製作")],
        ["曲式 · Form", "分節歌 · Strophic", "通譜體 · Through-composed", "副歌 · Refrain", "合唱段 · Chorus", "詩節 · Stanza",
         "樂句 · Phrase", "曲調 · Tune", "主題與變奏 · Theme and variations", "AAA 形式"],
        ["尚未有已核實的影片；請自行搜尋判斷。",
         "「曲調出自 Handel」只是維基所述的「被認為」，本站不作裁決。",
         '<span class="pending">待核</span> 各詩本的曲式標示；古典曲式。'])

    s6 = std_s6(steps4(("看", "練習 A：數節數"), ("玩", "配對小遊戲"), ("說", "練習 B：討論"), ("備", "練習 C：備課")),
                ("① 練習 A：數一數 · 5 分鐘 · 個人", "選一首你教會常唱的詩，數一數有幾節、每節曲是否相同、有沒有副歌。寫下你的結論。",
                 "我選的詩與結論……"),
                ("② 配對小遊戲：這句話說的是什麼？", "答案取自 3.2 與維基 Strophic form、Refrain、Through-composed（第一層「可核對」）。"),
                ("③ 練習 B：小組討論 · 10 分鐘 · 小組", "分節歌四節唱同一段曲，對新來的人有什麼好處？有什麼可能的壞處？", "我們的討論記錄……"),
                ("④ 練習 C：備課 · 20 分鐘 · 教者", "設計一個 15 分鐘活動：帶新朋友學一首有副歌的詩，先教副歌，再教詩節。結尾說明：副歌不是唯一的教法。"),
                '<a href="A01-5-harmony.html">打開 A01.5 和聲 →</a>',
                [("維基說分節歌是什麼？", "每一節詩詞都用同一段音樂。"),
                 ("每一節都有新音樂的曲式叫什麼？", "通譜體。"),
                 ("維基說 Joy to the World 通行的曲，是誰在 1848 年編的？", "Lowell Mason。"),
                 ("反覆出現的行或句叫什麼？", "副歌。")],
                [("A01-5-harmony.html", "同門 · 下一科", "A01.5 和聲", "多聲部怎麼疊"),
                 ("A05-2-form-design.html", "同門 · 延伸", "A05.2 曲式設計", "自己設計結構"),
                 ("D01-3-song-selection.html", "跨門 · 教會", "D01.3 詩歌選擇", "崇拜裡怎樣選")] + STD_NEXT_TAIL)
    pairs = [("每一節詩詞都用同一段音樂", "分節歌"), ("每一節都有新的音樂", "通譜體"),
             ("詩或歌裡反覆出現的行或句", "副歌"), ("維基說 Joy to the World 通行的曲，是誰在 1848 年編的？", "Lowell Mason"),
             ("一首樂曲或演奏的結構", "曲式")]
    opts = ["分節歌", "通譜體", "副歌", "Lowell Mason", "曲式"]
    return finish(p, s1, s2, s3, s4, s5, s6, pairs, opts)
