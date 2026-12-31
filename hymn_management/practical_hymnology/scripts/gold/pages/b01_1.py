# -*- coding: utf-8 -*-
from gold_lib import *

FILE = "B01-1-literary-appreciation.html"

L_IIW = en("英維基 It Is Well with My Soul", wiki_en("It_Is_Well_with_My_Soul"))
L_WIS = en("英維基 When I Survey the Wondrous Cross", wiki_en("When_I_Survey_the_Wondrous_Cross"))
L_SIM = en("英維基 Simile", wiki_en("Simile"))
L_REF = en("英維基 Refrain", wiki_en("Refrain"))
L_APO = en("英維基 Apostrophe", wiki_en("Apostrophe_(figure_of_speech)"))
L_SYM = en("英維基 Symbol", wiki_en("Symbol"))
L_HYM = en("英維基 Hymnology", wiki_en("Hymnology"))
L_WATTS = en("英維基 Isaac Watts", wiki_en("Isaac_Watts"))


def build():
    p = dict(code="B01.1", door="TEXT", zh="文學賞析", en="Literary Appreciation", type_label="TEXT 文字詩學型",
             lens_badge="看法 03 文本 · 06 詞與曲 · 15 創作", route_badge="站內路線：讀懂歌詞（待編號）")
    p["lead"] = ("歌詞也是詩。這一科教你用「慢讀」的方法看一首聖詩：它用了什麼比喻？哪一句一直重複？前後怎樣對比？"
                 "你不用先懂文學理論，只要學會問五個問題，就能把一首每週在唱的歌，讀出新的味道。")
    hook = "我們唱「每逢思念奇妙十架」的時候，其實是在跟 Isaac Watts 三百年前寫的詩對話——他用了哪些字，讓你停下來？"
    p["opening"] = opening(
        hook,
        '<blockquote>When I survey the wondrous cross<br>On which the Prince of glory died,<br>My richest gain I count but loss,<br>And pour contempt on all my pride.</blockquote>'
        '<p class="zh-t">Isaac Watts，1707 年（英文原詞，公有領域）。站內詩頁題為「每逢思念奇妙十架」。</p>',
        '<p style="margin:0 0 6px">%s %s Tabernacle Choir《It Is Well with My Soul》（Mack Wilberg 編）</p>'
        '<p style="margin:0 0 6px">%s %s First Dallas 詩班與樂團</p>'
        '<p class="zh-t">聽的時候只做一件事：每一節最後一句，是不是都回到同一句話？<br>'
        '<b>提醒：</b>第一個影片來自末世聖徒教會（摩門教）的詩班，這裡只用來聽此詩的音樂與疊句，不代表認同其教義。</p>'
        '<div class="player" data-player></div>' % (
            yt_btn("Eg5O2y1UXw4"), med("YouTube", yt_url("Eg5O2y1UXw4")),
            yt_btn("zzFQQgIRZhk"), med("YouTube", yt_url("zzFQQgIRZhk"))),
        '<blockquote>我心裡湧出美辭；我論到我為王做的事，我的舌頭是快手筆。<br>—— 詩 45:1（和合本）</blockquote>'
        + bib("詩 45:1", "Psalm 45:1"),
        '<blockquote>I would that the reader, as the poet, recognise that hymns are poems to be read slowly.</blockquote>'
        '<p class="zh-t"><b>說明：</b>這句話是本站編輯為引導而寫的「提醒語」，<b>不是任何名人的引文</b>。'
        '名人引文須逐一查證後才放進這一格；現階段此格誠實標示為「待補」。<span class="pending">名人引文待補</span></p>')

    neighbors = [
        dict(label="B01.2 詩學與詩體", sub="詩的形式與種類", href="B01-2-poetics-poetic-forms.html"),
        dict(label="B01.3 修辭", sub="說話的技巧", href="B01-3-rhetoric.html"),
        dict(label="B01.4 韻律格律", sub="押韻與節拍", href="B01-4-rhyme-meter.html"),
        dict(label="B01.5 象徵與隱喻", sub="圖像怎樣說話", href="B01-5-symbol-metaphor.html"),
        dict(label="B01.6 敘事與抒情", sub="故事與心聲", href="B01-6-narrative-lyric.html"),
        dict(label="B02.2 詞曲配合", sub="字與音怎樣貼", href="B02-2-text-tune-matching.html"),
    ]
    svg1 = radial("d1", "文學賞析在學科山脈中的位置", "中間是 B01.1 文學賞析，周圍六科是鄰居，方塊可以點。",
                  "B01.1 文學賞析", "你在這裡 · 慢讀歌詞", neighbors, color="#2f7a5b")
    s1 = figure(svg1, "<b>這科在山脈的位置：</b>文學賞析是文字門的第一步；看形式走 B01.2，看修辭走 B01.3，看押韻走 B01.4，看圖像走 B01.5。方塊都可以點。") + """
<p><strong>文學賞析</strong>是把歌詞當作「作品」來慢慢讀：作者想說什麼、用什麼方法說、讀者（會眾）會感受到什麼。
聖詩有一個特別之處：它同時是文學、禱告和會眾的共同語言，所以賞析不是為了挑剔，而是為了<strong>唱得更明白</strong>。</p>
""" + cards([
        ("為什麼詩歌班要學", "歌詞天天唱，卻很少慢讀。知道作者用了比喻、重複、對比，才會知道哪一句該唱得重、哪一句該停一停。"),
        ("學完你能做什麼", "能對一首詩問五個問題（明喻、疊句、對比、呼告、象徵），能把一節詩對上經文，也能說出哪些是「可核對」、哪些只是你的感受。"),
        ("這科不做什麼", "不教作詞（見 B02.1）；不評哪首詩寫得好不好；不把任何一種讀法當成唯一答案。"),
    ]) + """
<h3 style="color:#c2410c;margin:16px 0 4px">適合誰</h3>
<ul>
<li><strong>小白</strong>：先聽開場的《It Is Well》，再看第 2 段的「河與海」對比圖。</li>
<li><strong>教者</strong>：講一首詩時，可直接用 3.2 的詩節對照表當講義。</li>
<li><strong>學者</strong>：想查來源，請看第 5 段的證據三層與資料清單。</li>
</ul>
""" + callout("目前狀態：", "金級（AI 起草・自動檢查通過・未經人審）。連結、經文與影片已由程式逐一檢查；內容仍須牧者或老師審閱。")
    p["s1"] = s1

    # ---------- s2
    nodes = [
        dict(label="明喻 Simile", sub="像……一樣", pal=0),
        dict(label="疊句 Refrain", sub="一再回來的一句", pal=1),
        dict(label="對比 Contrast", sub="兩邊放在一起", pal=2),
        dict(label="呼告 Apostrophe", sub="直接向神說話", pal=3),
        dict(label="象徵 Symbol", sub="一個東西指向更多", pal=4),
    ]
    svg_a = radial("d2a", "讀一節詩的五個問題", "中間是一節詩，周圍是五個可以問的問題：明喻、疊句、對比、呼告、象徵。",
                   "一節詩", "問五個問題", nodes, color="#2f7a5b", h=280)
    left = ["Peace like a river（平安如江河）", "attendeth my way（陪著我走路）", "是被「給予」的，像水一樣流過來"]
    right = ["Sorrows like sea billows（愁苦如海浪）", "roll（一波一波滾來）", "是不斷襲來的，無法自己擋住"]
    s2 = '<div class="dgrid">\n' + figure(svg_a, "<b>圖 A · 觀察點：</b>讀歌詞時，不用背術語，只要對每一節問這五個問題，就能看見作者怎樣說話。") + "\n" + figure(
        contrast("平安 Peace（河）", left, "愁苦 Sorrows（海）", right, "同一句裡：<br>peace like a river<br>vs sorrows like sea billows"),
        "<b>圖 B · 對比：</b>《It Is Well》第 1 節把兩個「像」並排：平安像江河，愁苦像海浪。兩邊都用水來比，卻帶出相反的感受，最後落在同一個疊句「It is well」。"
        "這是本站編輯的讀法（詮釋），歌詞原文可核對。") + "\n</div>"
    s2 += callout("小提醒：", "「這是明喻」「這是疊句」可以核對；「作者為什麼這樣用」多半是詮釋，可以討論。賞析是邀請你多看一眼，不是給你標準答案。", "warn")
    p["s2"] = s2

    # ---------- s3
    t = tree("文學賞析", [
        ("看什麼", ["字句與意象", "修辭手法", "結構與段落", "聲音與節奏"]),
        ("怎麼讀", ["慢讀三遍", "圈出重複", "對照經文", "對照歷史背景"]),
        ("怎麼用", ["備課講義", "小組討論", "寫自己的詩（B02）"]),
    ])
    r31 = [
        ["明喻<div class=\"en-s\">Simile</div>", "不知道「像」字在詩裡做什麼", "—", "It Is Well 第 1 節",
         evc(1, [L_SIM, zh("中維基 明喻", wiki_zh("明喻"))])],
        ["疊句<div class=\"en-s\">Refrain</div>", "不知道為什麼每節最後都回到同一句", "—", "It Is Well",
         evc(1, [L_REF])],
        ["呼告<div class=\"en-s\">Apostrophe</div>", "不知道詩人為什麼突然向神說話", "詩 45:1", "It Is Well · When I Survey",
         evc(1, [L_APO, bib("詩45:1", "Psalm 45:1")])],
        ["象徵與意象<div class=\"en-s\">Symbol · imagery</div>", "不知道「十架」「江河」除了字面還有什麼", "加 6:14", "When I Survey",
         evc(1, [L_SYM, bib("加6:14", "Galatians 6:14")])],
        ["詩與經文<div class=\"en-s\">Hymn and Scripture</div>", "不知道哪一句是引經文、哪一句是作者自己的話", "加 6:14", "When I Survey 第 2、4 節",
         evc(1, [L_WIS, bib("加6:14", "Galatians 6:14")])],
        ["歷史背景<div class=\"en-s\">Context</div>", "不知道作者為什麼寫這首詩", "—", "It Is Well",
         evc(1, [L_IIW, en("英維基 Ville du Havre", wiki_en("SS_Ville_du_Havre"))])],
    ]
    sub31 = sub("3.1 子題表", table(["子題（中文 · English）", "學習痛點", "經文起點", "實例", "證據 · 查證連結"], r31)
                + '<p style="font-size:13px;color:#3b3470">%s（%s）：只確認「網頁存在、主題相符」。<b>該頁是否完全支持這一句話，請你自己點開核對</b>。</p>' % (vf("連結已由程式檢查可開"), VERIFIED_DATE))
    r32 = [
        ["1", "When peace like a river attendeth my way, / When sorrows like sea billows roll",
         "明喻＋對比（水的兩種樣子）", "—", evc(1, [L_IIW], "可核對（歌詞）")],
        ["2", "Though Satan should buffet, though trials should come",
         "讓步句型（「縱然……」），把苦難先承認再翻轉", "—", evc(2, [L_IIW], "詮釋（句型觀察）")],
        ["3", "My sin, oh the bliss of this glorious thought!",
         "呼告＋重複「My sin」，把焦點放在罪被處理", "西 2:14（釘在十字架上）", evc(2, [bib("西2:14", "Colossians 2:14"), L_IIW], "詮釋（常被連到西 2:14）")],
        ["4", "And Lord, haste the day when my faith shall be sight",
         "向神呼求（呼告）；期待的語氣", "—", evc(2, [L_IIW], "詮釋（主題為末世盼望）")],
        ["全詩", "It is well, it is well with my soul",
         "疊句：每節都回到這一句", "—", evc(1, [L_IIW, L_REF], "可核對（疊句存在）")],
    ]
    sub32 = sub("3.2 詩節對照表：《It Is Well with My Soul》", "<p>下表取每節的第一句（英文原詞，公有領域），旁邊寫它用了什麼手法。"
                "「手法」欄只有「明喻」「疊句」這類名詞可核對，「為什麼這樣用」屬詮釋。想看全詩請按站內詩頁。</p>"
                + table(["詩節", "原詞（節錄）", "手法（觀察）", "對應經文", "證據 · 查證連結"], r32)
                + callout("界線：", "不同詩本的節數與用字可能不同；本表以「第 1–4 節常見版本」為準，未逐本比對，遇到不同版本請以你手上的詩本為準。", "warn"),
                block_tag="科型專屬 · TEXT")
    p["s3"] = t + "\n" + sub31 + "\n" + sub32

    # ---------- s4
    c1 = hymn_card("我心靈得安寧", "When Peace like a River · It Is Well with My Soul", "hymn_most_0090", [
        ("曲調", "VILLE DU HAVRE（Philip P. Bliss）"), ("詞", "Horatio G. Spafford"),
        ("首次出版", "Gospel Hymns No. 2（1876）")],
        vf("作者、曲作者、出版書名與年份、船難背景") + "：見 " + L_IIW + " " + web("Library of Congress 手稿", "https://www.loc.gov/item/mamcol.016/"),
        extra_links=' &nbsp;·&nbsp; <a href="../units/unit10.html">第 10 課：聖詩神學 →</a>')
    f1 = flow([("① 背景", "1873 年船難，家人遇難"), ("② 一個句子", "「It is well」成為每節的結尾"),
               ("③ 兩個「像」", "平安像江河，愁苦像海浪"), ("④ 回到你", "你的「It is well」是怎樣說出口的？")], "#be185d")
    c2 = hymn_card("每逢思念奇妙十架", "When I Survey the Wondrous Cross", "hymn_most_0045", [
        ("詞", "Isaac Watts（1707，Hymns and Spiritual Songs）"), ("常見曲調", "HAMBURG · ROCKINGHAM")],
        vf("作者、年份、與加 6:14 的關係、常見曲調") + "：見 " + L_WIS + " " + L_WATTS,
        extra_links=' &nbsp;·&nbsp; <a href="../units/unit10.html">第 10 課：聖詩神學 →</a>')
    r41 = [
        ["第 1 節第 2 行", "On which the Prince of glory died", "維基：原句為「Where the young Prince of Glory dy'd」，Watts 在 1709 年版自己改了，避免被誤會是指威廉王子",
         evc(1, [L_WIS])],
        ["第 2 節前半", "Forbid it, Lord, that I should boast, / Save in the death of Christ my God", "維基：第 2 節第一對句意譯加 6:14a",
         evc(1, [L_WIS, bib("加6:14", "Galatians 6:14")])],
        ["第 4 節", "His dying crimson, like a robe, / Spreads o'er his body on the tree", "「like a robe」是明喻；維基記載此節自 1757 年 Whitefield 起常被省略",
         evc(1, [L_WIS])],
        ["作為作品", "—", "維基說這首詩「可看為英國文學的巴洛克」，並且是離開「只用詩篇意譯」的創新之作",
         evc(1, [L_WIS])],
    ]
    sub41 = sub("4.1 《When I Survey》的幾個文字細節", table(["位置", "原詞", "觀察", "證據 · 查證連結"], r41))
    sub42 = sub("4.2 三個觀察重點", """<ol>
<li><strong>同一首詩，作者也會改字。</strong>Watts 自己在 1709 年版改了第 1 節第 2 行，說明「用字」是被認真斟酌過的。<span class="ev l1">可核對</span></li>
<li><strong>有的句子是引經文，有的是作者的話。</strong>《When I Survey》第 2、4 節的對句意譯加 6:14；其餘多是 Watts 自己的詩句。<span class="ev l1">可核對</span></li>
<li><strong>重複不是囉嗦，是記憶的錨。</strong>《It Is Well》每節回到同一句，會眾因此能在不同的情境裡反覆唱出同一個告白。<span class="ev l2">詮釋（本站觀察）</span></li>
</ol>""")
    p["s4"] = c1 + "\n" + f1 + "\n" + c2 + "\n" + sub41 + "\n" + sub42

    # ---------- s5
    ev3 = evidence_three(
        "兩首詩的作者、年份、出版書名、船難背景（維基與 Library of Congress）；Watts 改第 1 節第 2 行、第 4 節常被省略、第 2 與 4 節對應加 6:14（維基）；修辭名詞定義（維基）。",
        "各節「手法」欄的讀法；「疊句像記憶的錨」「河與海的對比」這類推論；哪些意象是「象徵」。",
        "不同詩本與不同譯本的用字差異；《It Is Well》各節與經文的完整對照；中文譯詞與英文原詞的差距。")
    internal = [
        '<a href="../units/unit10.html">第 10 課：聖詩神學</a>',
        '<a href="../prisms/prism_03_text.html">十五看法 · 03 文本</a>',
        '<a href="../prisms/prism_06_text_tune.html">十五看法 · 06 詞與曲</a>',
        '<a href="B02-1-lyric-writing.html">B02.1 作詞（延伸：自己寫）</a>',
    ]
    external = [
        '<a href="%s" target="_blank" rel="noopener">Wikipedia：It Is Well with My Soul</a> %s' % (wiki_en("It_Is_Well_with_My_Soul"), OK),
        '<a href="%s" target="_blank" rel="noopener">Wikipedia：When I Survey the Wondrous Cross</a> %s' % (wiki_en("When_I_Survey_the_Wondrous_Cross"), OK),
        '<a href="%s" target="_blank" rel="noopener">Wikipedia：Isaac Watts</a> %s' % (wiki_en("Isaac_Watts"), LINKOK),
        '<a href="%s" target="_blank" rel="noopener">Wikipedia：Simile</a> · <a href="%s" target="_blank" rel="noopener">中文：明喻</a> %s' % (wiki_en("Simile"), wiki_zh("明喻"), LINKOK),
        '<a href="%s" target="_blank" rel="noopener">Wikipedia：Refrain</a> %s' % (wiki_en("Refrain"), LINKOK),
        '<a href="%s" target="_blank" rel="noopener">Wikipedia：Apostrophe（修辭）</a> %s' % (wiki_en("Apostrophe_(figure_of_speech)"), LINKOK),
        '<a href="%s" target="_blank" rel="noopener">Wikipedia：Hymnology</a> %s' % (wiki_en("Hymnology"), LINKOK),
        '<a href="https://www.loc.gov/item/mamcol.016/" target="_blank" rel="noopener">Library of Congress：Spafford 手稿影像</a> %s' % LINKOK,
        '<a href="%s" target="_blank" rel="noopener">BibleGateway 和合本：詩篇 45 篇</a>' % href_attr(bg_url("Psalm 45")),
    ]
    media_items = [
        yt_btn("Eg5O2y1UXw4") + ' <a href="%s" target="_blank" rel="noopener">Tabernacle Choir：It Is Well with My Soul（Mack Wilberg 編）</a> %s <span class="pending">末世聖徒教會詩班，只供聽音樂</span>' % (yt_url("Eg5O2y1UXw4"), OK),
        yt_btn("zzFQQgIRZhk") + ' <a href="%s" target="_blank" rel="noopener">First Dallas 詩班與樂團：It Is Well With My Soul（2018）</a> %s' % (yt_url("zzFQQgIRZhk"), OK),
        '<a href="../yt_library.html">聖詩影音庫（站內）</a>',
    ]
    files = ["詩節對照表（可列印，含空白欄） %s" % ev(3, "待製作"), "十首常唱聖詩的修辭速查卡 %s" % ev(3, "待製作")]
    sub51 = sub("5.1 證據三層", ev3)
    sub52 = sub("5.2 找資料（站內 · 站外 · 媒體 · 課件）", resources(internal, external, media_items, files), sid="s52")
    sub53 = sub("5.3 術語（中文 · English）", terms([
        "明喻 · Simile", "隱喻 · Metaphor", "疊句 · Refrain", "呼告 · Apostrophe", "象徵 · Symbol", "意象 · Imagery",
        "對比 · Contrast", "節 · Stanza", "韻腳 · Rhyme", "意譯 · Paraphrase", "文本 · Text", "巴洛克 · Baroque"]))
    sub54 = sub("5.4 教派界線與待查證清單", """<ul>
<li>聖詩的節數、用字在不同詩本會有差異；本頁以常見版本為準，未逐本比對。</li>
<li>歌詞與經文的關係（引用、意譯、呼應）屬詮釋，各教派的讀法可能不同；本表只標示「維基明確記載」的對應。</li>
<li><span class="pending">待核</span> 《It Is Well》各節與經文的完整對照；中文詩本譯詞與原詞的差距。</li>
<li>名人談歌詞的引文尚未查證，故開場「想」一格誠實標示為待補。</li>
<li>AI 起草內容不是文學或神學權威，須由老師或牧者審閱後才可作教材使用。</li>
</ul>""")
    p["s5"] = sub51 + "\n" + sub52 + "\n" + ADDER_HTML + "\n" + sub53 + "\n" + sub54

    # ---------- s6
    steps = flow([("① 讀 · 5 分鐘", "練習 A：慢讀一節"), ("② 玩 · 3 分鐘", "手法配對小遊戲"), ("③ 說 · 10 分鐘", "練習 B：小組討論"), ("④ 備 · 20 分鐘", "練習 C：備課")], "#15803d")
    exA = exercise("A", "① 練習 A：慢讀一節 · 5 分鐘 · 個人",
                   "打開站內詩頁「我心靈得安寧」，讀第 1 節三遍。第一遍讀字面，第二遍圈出重複的字，第三遍問：哪一句最讓我停下來？",
                   "我圈出的重複字是……最讓我停下來的一句是……")
    game = sub("② 配對小遊戲：這一句用了什麼手法？", '<div class="game" id="game"></div>\n<button class="btn primary" id="gCheck" type="button">對答案</button>\n'
               '<button class="btn" id="gReset" type="button">重來</button>\n<div class="game-msg" id="gMsg"></div>\n'
               '<p style="font-size:13px;color:#3b3470">答案取自 3.2 與 4.1（歌詞原文與維基）；「手法」名詞可核對，用意屬詮釋。</p>')
    exB = exercise("B", "③ 練習 B：小組討論 · 10 分鐘 · 小組",
                   "《It Is Well》每節回到同一句。你們教會唱這首詩的時候，通常在什麼場合？這一句在那個場合裡，是安慰、是宣告，還是別的？",
                   "我們的討論記錄……")
    exC = sub("④ 練習 C：備課 · 20 分鐘 · 教者", '<div class="ex"><p>選一首你常帶的詩，做一張「詩節對照表」：每節一列，寫下第一句、一個手法、一個你想問會眾的問題。</p>'
              '<a href="B01-2-poetics-poetic-forms.html">想看詩的形式？打開 B01.2 →</a></div>')
    qa = sub("自我檢核", qa_block([
        ("「Peace like a river」是什麼修辭？", "明喻（simile）：用「like」把平安比成江河。"),
        ("《When I Survey》第 2 節與哪節經文有關？", "維基記載：第 2 節第一對句意譯加拉太書 6:14 前半。"),
        ("Watts 在 1709 年改了第 1 節哪一行？為什麼？", "第 2 行原為「Where the young Prince of Glory dy'd」，改為「On which the Prince of glory died」，避免被誤會指威廉王子（維基記載）。"),
        ("為什麼本頁在「手法」欄只標名詞、不下定論？", "因為「這是明喻」可核對，但「作者為什麼這樣用」是詮釋，須讓讀者自己判斷。"),
    ]))
    nxt = next_cards([
        ("B01-2-poetics-poetic-forms.html", "同門 · 下一科", "B01.2 詩學與詩體", "詩有哪些形式"),
        ("B01-5-symbol-metaphor.html", "同門 · 延伸", "B01.5 象徵與隱喻", "圖像怎樣說話"),
        ("B02-1-lyric-writing.html", "同門 · 創作", "B02.1 作詞", "自己寫一節"),
        ("../learn_landing.html", "回科目庫", "學聖詩 · 七門", "回七門總覽看其他科"),
        ("../landing.html", "回樂以載道", "總地圖", "換一首詩或換一個方向"),
    ])
    p["s6"] = steps + "\n" + exA + "\n" + game + "\n" + exB + "\n" + exC + "\n" + qa + "\n" + PLAN_HTML + '\n<h3 style="color:#15803d;margin:18px 0 4px">下一站</h3>\n' + nxt

    p["pairs"] = [("Peace like a river（平安如江河）", "明喻"),
                  ("每一節最後都回到「It is well with my soul」", "疊句"),
                  ("Sorrows like sea billows 與 peace like a river 放在同一句", "對比"),
                  ("His dying crimson, like a robe", "明喻"),
                  ("詩人直接向神說話：Forbid it, Lord", "呼告")]
    p["opts"] = ["明喻", "疊句", "對比", "呼告", "象徵"]
    return p
