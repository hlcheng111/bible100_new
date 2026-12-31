# -*- coding: utf-8 -*-
from gold_lib import *

FILE = "E03-12-memory-ministry-with-the-elderly.html"

U_AS_IDEAS = "https://www.alzheimers.org.uk/get-support/publications-and-factsheets/dementia-together/musical-ideas-prompt-conversation-memories-dementia"
U_DUK = "https://www.dementiauk.org/information-and-support/living-with-dementia/music-and-dementia/"
U_S4B = "https://www.alzheimers.org.uk/get-support/dementia-support-services/your-local-services/singing-for-the-brain"
U_S4B_EVAL = "https://www.alzheimers.org.uk/sites/default/files/2024-10/evaluation-report.pdf"
U_AS_SESS = "https://www.alzheimers.org.uk/get-support/publications-and-factsheets/dementia-together/music-sessions-care-homes-community-groups"

L_AS_IDEAS = web("Alzheimer's Society：音樂與回憶的點子", U_AS_IDEAS)
L_DUK = web("Dementia UK：音樂與失智", U_DUK)
L_S4B = web("Singing for the Brain", U_S4B)
L_ABIDE = en("英維基 Abide with Me", wiki_en("Abide_with_Me"))
L_AG = en("英維基 Amazing Grace", wiki_en("Amazing_Grace"))
L_OLD = en("英維基 Old Hundredth", wiki_en("Old_Hundredth"))


def build():
    p = dict(code="E03.12", door="LIFE", zh="長者牧養與記憶事工", en="Memory Ministry with the Elderly", type_label="LIFE 人生牧養型",
             lens_badge="看法 12 牧養 · 04 音樂 · 09 教會", route_badge="站內路線：牧養長者（待編號）")
    p["lead"] = ("當記憶漸漸模糊，有些老歌卻還在。這一科幫你看見：為什麼熟悉的詩歌能陪伴長者，怎樣用最簡單的方法（問、播、哼、陪）與他們相處，"
                 "以及什麼時候該停下來。本科只談陪伴與牧養，不是醫療建議。")
    hook = "我們唱「與主同住」的時候，有人想到黃昏，也有人想到一位年老的親人——當記憶漸漸模糊，哪些歌還在？"
    p["opening"] = opening(
        hook,
        '<blockquote>Abide with me; fast falls the eventide;<br>The darkness deepens; Lord, with me abide.</blockquote>'
        '<p class="zh-t">Henry Francis Lyte，1847 年（英文原詞，公有領域）。站內詩頁題為「與主同住」。詞的經文背景是路 24:29。</p>',
        '<p style="margin:0 0 6px">%s %s St. Olaf Cantorei 與會眾《Abide With Me》</p>'
        '<p style="margin:0 0 6px">%s %s 另一個《Abide With Me》錄音<span class="pending">演唱者與版本未明，只供聽旋律</span></p>'
        '<p class="zh-t">聽的時候想一位長者：他聽到這首歌，會想起什麼？<br>'
        '<b>提醒：</b>每個人的反應不同；如果對方聽了不安，請先關掉，再坐下來陪他（見 3.2）。</p>'
        '<div class="player" data-player></div>' % (
            yt_btn("kkXI-8no9ZE"), med("YouTube", yt_url("kkXI-8no9ZE")),
            yt_btn("PmjuqZSH_aY"), med("YouTube", yt_url("PmjuqZSH_aY"))),
        '<blockquote>我年老的時候，求你不要丟棄我！我力氣衰弱的時候，求你不要離棄我！<br>—— 詩 71:9（和合本）</blockquote>'
        '<blockquote>神啊，我到年老髮白的時候，求你不要離棄我！等我將你的能力指示下代，將你的大能指示後世的人。<br>—— 詩 71:18（和合本）</blockquote>'
        + bib("詩 71:9", "Psalm 71:9") + " " + bib("詩 71:18", "Psalm 71:18"),
        '<blockquote>Even when dementia causes memory problems, many people continue to remember tunes and lyrics.</blockquote>'
        '<p class="zh-t"><b>意譯：</b>即使失智造成記憶問題，許多人仍然記得曲調和歌詞。<br>—— Alzheimer\'s Society（英國），2021 年文章 '
        + L_AS_IDEAS + '。這是機構的說法，<b>不是名人原話</b>；名人引文待補。<span class="pending">名人引文待補</span></p>')

    neighbors = [
        dict(label="E03.5 老年與死亡", sub="面對年老與別離", href="E03-5-ageing-death.html"),
        dict(label="E03.6 受苦與盼望", sub="苦難中的詩歌", href="E03-6-suffering-hope.html"),
        dict(label="E03.11 心理健康牧養", sub="情緒與關懷", href="E03-11-mental-health-pastoral-care.html"),
        dict(label="E03.2 人際關係", sub="與家人同行", href="E03-2-relationships.html"),
        dict(label="D01.8 詩歌與禱告", sub="把詩當禱告", href="D01-8-hymns-prayer.html"),
        dict(label="D01.5 會眾參與", sub="大家一起唱", href="D01-5-congregational-participation.html"),
    ]
    svg1 = radial("d1", "長者牧養在學科山脈中的位置", "中間是 E03.12 長者牧養與記憶事工，周圍六科是鄰居，方塊可以點。",
                  "E03.12 長者牧養", "你在這裡 · 陪伴", neighbors, color="#1d8a99")
    s1 = figure(svg1, "<b>這科在山脈的位置：</b>長者牧養站在「面對年老」（E03.5）與「陪伴情緒」（E03.11）之間；"
                "想把詩當禱告走 D01.8，想帶小組唱走 D01.5。方塊都可以點。") + """
<p><strong>長者牧養與記憶事工</strong>是用熟悉的詩歌、經文和陪伴，與年長者（包括記憶退化的長者）同行。
這一科的重點不是「治療」，而是<strong>讓他知道自己沒有被丟下</strong>：一首他認得的歌、一句他熟悉的經文、一個願意坐下來的人。</p>
""" + cards([
        ("為什麼同工要學", "很多教會有年長的肢體和他們的家人。知道一些簡單的做法，探訪時就不會只是「說話」，也能一起唱、一起靜。"),
        ("學完你能做什麼", "能用「問、播、哼、陪」四個動作與長者互動；能選出幾首合適的詩；知道什麼時候該停止，並用一句話安慰對方。"),
        ("這科不做什麼", "不是醫療或治療建議；不替任何人診斷；不保證詩歌一定有效。需要專業協助時，請找醫生與社工。"),
    ]) + """
<h3 style="color:#c2410c;margin:16px 0 4px">適合誰</h3>
<ul>
<li><strong>小白</strong>：先聽開場的《Abide With Me》，再看第 2 段的「陪伴五個面向」。</li>
<li><strong>教者／探訪同工</strong>：備探訪時，用 3.2 的情境表選詩，帶著 4.2 的「四個動作」去。</li>
<li><strong>學者</strong>：想查來源，請看第 5 段的證據三層與資料清單。</li>
</ul>
""" + callout("目前狀態：", "金級（AI 起草・自動檢查通過・未經人審）。連結、經文與影片已由程式逐一檢查；內容僅為陪伴與牧養參考，不是醫療建議，須由牧者或專業同工審閱。")
    p["s1"] = s1

    # ---------- s2
    nodes = [
        dict(label="記憶回想", sub="連到過去", pal=0),
        dict(label="溝通表達", sub="說不出的用歌說", pal=1),
        dict(label="情緒安穩", sub="放鬆、減少不安", pal=2),
        dict(label="與人連結", sub="一起唱、同在", pal=3),
        dict(label="生活節奏", sub="洗澡、睡前", pal=4),
        dict(label="留意反應", sub="不舒服就停", pal=5),
    ]
    svg_a = radial("d2a", "陪伴長者的六個面向", "中間是一首熟悉的歌，周圍六個面向：記憶回想、溝通表達、情緒安穩、與人連結、生活節奏、留意反應。",
                   "一首熟悉的歌", "六個面向", nodes, color="#1d8a99", h=290)
    steps = [("迎接", "5 分"), ("暖身", "5 分"), ("熟悉的歌", "10 分"), ("回憶分享", "5 分"), ("安靜收尾", "5 分")]
    cols = ["#c2410c", "#be185d", "#6d28d9", "#0e7490", "#15803d"]
    parts = ['<svg viewBox="0 0 640 150" role="img" aria-labelledby="d2bT d2bD" width="640">',
             '<title id="d2bT">一次三十分鐘小聚會的流程</title>',
             '<desc id="d2bD">五個圓圈由左到右：迎接、暖身、熟悉的歌、回憶分享、安靜收尾，下方標示建議的分鐘數。</desc>',
             '<g font-weight="800" text-anchor="middle">']
    for i, ((nm, mm), c) in enumerate(zip(steps, cols)):
        x = 70 + i * 125
        if i:
            parts.append('<line x1="%d" y1="68" x2="%d" y2="68" stroke="#6b5fa8" stroke-width="3"/>' % (x - 90, x - 38))
        parts.append('<circle cx="%d" cy="68" r="38" fill="%s" stroke="#fff" stroke-width="3"/>'
                     '<text x="%d" y="73" font-size="14" fill="#fff">%s</text>'
                     '<text x="%d" y="132" font-size="13" fill="#3b3470" font-weight="700">%s</text>' % (x, c, x, nm, x, mm))
    parts.append("</g></svg>")
    s2 = '<div class="dgrid">\n' + figure(svg_a, "<b>圖 A · 面向：</b>音樂可能幫到的地方不只是「記憶」。Dementia UK 與 Alzheimer's Society 都提到：回想、表達感受、放鬆、一起參與，以及留意反應。") + "\n" + figure(
        "\n".join(parts), "<b>圖 B · 流程示意：</b>一次三十分鐘小聚會的安排建議。這是本站編輯的示意（詮釋），不是研究結論；"
        "Singing for the Brain 有自己的固定流程，請看官方說明。") + "\n</div>"
    s2 += callout("小提醒：", "這一科是牧養陪伴，不是醫療。每個人的經歷與反應不同；同一首歌可能讓一位長者安穩，也可能讓另一位想起難過的事。", "warn")
    p["s2"] = s2

    # ---------- s3
    t = tree("長者牧養與記憶事工", [
        ("四個動作", ["問：他喜歡什麼歌", "播：一起聽", "哼：不用唱得好", "陪：不說話也可以"]),
        ("可用的素材", ["熟悉的老詩", "熟悉的經文", "照片與舊物", "簡單的拍手"]),
        ("要留意", ["對方的反應", "不要硬要唱", "家人的感受", "專業協助"]),
    ])
    r31 = [
        ["先問他喜歡什麼<div class=\"en-s\">Ask first</div>", "不知道該選哪首歌", "—", "Abide With Me",
         evc(1, [L_DUK], "可核對（Dementia UK）")],
        ["名曲猜猜看<div class=\"en-s\">Name that tune</div>", "不知道探訪時可以玩什麼", "—", "Amazing Grace",
         evc(1, [L_AS_IDEAS], "可核對（Alzheimer's Society）")],
        ["哼唱、拍手、踏腳<div class=\"en-s\">Hum · clap · tap</div>", "長者不會唱或不想唱", "—", "—",
         evc(1, [L_AS_IDEAS])],
        ["生活節奏裡的音樂<div class=\"en-s\">Routine</div>", "洗澡、穿衣、睡前常常不安", "—", "Abide With Me",
         evc(1, [L_DUK])],
        ["唱歌小組<div class=\"en-s\">Singing groups</div>", "想在教會或社區辦一個小組", "—", "（見 4.2）",
         evc(1, [L_S4B, web("S4B 評估報告（PDF）", U_S4B_EVAL), web("Alzheimer's Society：音樂小組", U_AS_SESS)])],
        ["年老與求主不離棄<div class=\"en-s\">Old age and faith</div>", "怎樣用經文陪伴", "詩 71:9、18", "Abide With Me",
         evc(1, [bib("詩71:9", "Psalm 71:9"), bib("詩71:18", "Psalm 71:18")])],
    ]
    sub31 = sub("3.1 子題表", table(["子題（中文 · English）", "學習痛點", "經文起點", "實例", "證據 · 查證連結"], r31)
                + '<p style="font-size:13px;color:#3b3470">%s（%s）：只確認「網頁存在、主題相符」。<b>該頁是否完全支持這一句話，請你自己點開核對</b>。</p>' % (vf("連結已由程式檢查可開"), VERIFIED_DATE))
    r32 = [
        ["黃昏、睡前", "安靜、陪伴", "Abide With Me（0095）",
         "詞的背景是路 24:29「日頭平西，請同我們住下」（維基）；Dementia UK 提到溫和的音樂可成為睡前流程的一部分", evc(2, [L_ABIDE, L_DUK], "詮釋（選詩建議）")],
        ["想一起回想", "連結過去", "Amazing Grace（0121）",
         "維基：這是世界上最常被唱與錄的詩歌之一；Alzheimer's Society 建議用「播第一句猜歌名」", evc(2, [L_AG, L_AS_IDEAS], "詮釋（選詩建議）")],
        ["聚會開頭、感恩", "邀請、歡迎", "All People（0001）",
         "維基：此詩是詩篇 100 的編寫；詩 100 是「稱謝詩」（和合本標題）", evc(2, [L_OLD], "詮釋（選詩建議）")],
        ["長者不會唱或不想唱", "仍然參與", "（不需要詩）",
         "Alzheimer's Society：不會唱或彈樂器的人，仍可能喜歡哼唱、吹口哨、拍手或踏腳", evc(1, [L_AS_IDEAS])],
        ["他聽了不安、難過", "安慰、停止", "（先關掉音樂）",
         "Dementia UK：若對方不舒服，關掉音樂，坐下來陪他並給予安慰；音樂也可能引出不好的回憶", evc(1, [L_DUK])],
    ]
    sub32 = sub("3.2 牧養情境與詩歌表", "<p>下表從「探訪的情境」出發。<b>「為什麼」欄裡，詩的背景來自維基，音樂與失智的做法來自兩個機構網頁；「選詩建議」是教學建議。</b></p>"
                + table(["情境", "需要什麼", "可選詩", "為什麼（事實＋詮釋）", "證據 · 查證連結"], r32)
                + callout("界線：", "這裡的做法只是陪伴參考。每位長者的信仰背景、教派與經歷不同，請先問他本人或家人；如有醫療需要，請由專業人員處理。", "warn"),
                block_tag="科型專屬 · LIFE")
    p["s3"] = t + "\n" + sub31 + "\n" + sub32

    # ---------- s4
    c1 = hymn_card("與主同住", "Abide with Me · Eventide", "hymn_most_0095", [
        ("詞", "Henry Francis Lyte（1847）"), ("曲調", "EVENTIDE（W. H. Monk，1861）"), ("經文背景", "路 24:29")],
        vf("作者、曲調、年份、經文背景") + "：見 " + L_ABIDE,
        extra_links=' &nbsp;·&nbsp; <a href="../units/unit12.html">第 12 課：禮拜・牧養 →</a>')
    c2 = hymn_card("奇異恩典", "Amazing Grace", "hymn_most_0121", [
        ("詞", "John Newton（1779 年首次出版於 Olney Hymns）"), ("常配曲調", "NEW BRITAIN（1835 年起）")],
        vf("作者、出版年份、曲調配搭") + "：見 " + L_AG,
        extra_links=' &nbsp;·&nbsp; <a href="../units/unit12.html">第 12 課：禮拜・牧養 →</a>')
    f1 = flow([("① 問", "你最喜歡哪一首歌？"), ("② 播", "先輕輕播，看他的反應"), ("③ 哼", "跟著哼，不用唱得好"),
               ("④ 陪", "不安就停，坐下陪他")], "#be185d")
    r41 = [
        ["問", "問他或家人他喜歡什麼；或試他年輕時流行的歌", "Dementia UK：問當事人或家人朋友，或試他年輕時或文化背景中的音樂", evc(1, [L_DUK])],
        ["播", "從安靜溫和的音樂開始，看他怎樣反應", "Dementia UK：Start with quiet, gentle music and see how the person reacts", evc(1, [L_DUK])],
        ["猜", "播第一句，看他能不能說出歌名", "Alzheimer's Society：name that tune，播第一句", evc(1, [L_AS_IDEAS])],
        ["哼", "哼唱、吹口哨、拍手、踏腳", "Alzheimer's Society：不會唱的人也可能喜歡這些", evc(1, [L_AS_IDEAS])],
        ["陪", "不舒服就關掉音樂，坐下來安慰", "Dementia UK：When to stop", evc(1, [L_DUK])],
    ]
    sub41 = sub("4.1 「問、播、猜、哼、陪」對照表", table(["動作", "怎麼做", "依據（兩個機構網頁）", "證據 · 查證連結"], r41))
    sub42 = sub("4.2 三個觀察重點", """<ol>
<li><strong>熟悉比好聽重要。</strong>兩個機構都建議選當事人認得、喜歡的音樂；本站的《Abide With Me》與《Amazing Grace》只是「很多教會長者可能熟悉」的候選，實際要問本人。<span class="ev l1">可核對（機構建議）</span><span class="ev l2">詮釋（候選詩）</span></li>
<li><strong>小組也可以辦。</strong>Alzheimer's Society 有 Singing for the Brain 小組，評估報告列出受訪者回報的記憶、說話與精神的改變（受訪者自述，不是醫學證明）。<span class="ev l1">可核對（報告內容）</span></li>
<li><strong>停下來也是牧養。</strong>當對方不安時關掉音樂、坐下陪伴，比堅持唱完更重要。<span class="ev l1">可核對（Dementia UK）</span></li>
</ol>""")
    p["s4"] = c1 + "\n" + c2 + "\n" + f1 + "\n" + sub41 + "\n" + sub42

    # ---------- s5
    ev3 = evidence_three(
        "兩個機構網頁（Alzheimer's Society、Dementia UK）列出的做法：問、播、猜、哼、停；Singing for the Brain 的介紹與評估報告；兩首詩的作者、年份、經文背景（維基）；詩 71 的經文。",
        "「選詩建議」（哪首適合哪個情境）；「四個動作」的整理；「三十分鐘流程」的安排；「陪伴五個面向」的分法。",
        "華人教會長者的實際詩歌偏好；中文機構資料（如香港、台灣的失智症協會）；個別長者的信仰與創傷背景。")
    internal = [
        '<a href="../units/unit12.html">第 12 課：禮拜・牧養</a>',
        '<a href="../prisms/prism_12_pastoral.html">十五看法 · 12 牧養</a>',
        '<a href="E03-5-ageing-death.html">E03.5 老年與死亡</a>',
        '<a href="E03-11-mental-health-pastoral-care.html">E03.11 心理健康牧養</a>',
        '<a href="../use_cards.html">詩歌卡片（站內）</a>',
    ]
    external = [
        '<a href="%s" target="_blank" rel="noopener">Alzheimer\'s Society：音樂與回憶的點子</a> %s' % (U_AS_IDEAS, OK),
        '<a href="%s" target="_blank" rel="noopener">Dementia UK：Music and dementia</a> %s' % (U_DUK, OK),
        '<a href="%s" target="_blank" rel="noopener">Alzheimer\'s Society：Singing for the Brain</a> %s' % (U_S4B, OK),
        '<a href="%s" target="_blank" rel="noopener">Singing for the Brain 評估報告（PDF）</a> %s' % (U_S4B_EVAL, LINKOK),
        '<a href="%s" target="_blank" rel="noopener">Alzheimer\'s Society：音樂小組（安老院與社區）</a> %s' % (U_AS_SESS, LINKOK),
        '<a href="%s" target="_blank" rel="noopener">Wikipedia：Abide with Me</a> %s' % (wiki_en("Abide_with_Me"), OK),
        '<a href="%s" target="_blank" rel="noopener">Wikipedia：Amazing Grace</a> %s' % (wiki_en("Amazing_Grace"), OK),
        '<a href="%s" target="_blank" rel="noopener">BibleGateway 和合本：詩篇 71 篇</a>' % href_attr(bg_url("Psalm 71")),
    ]
    media_items = [
        yt_btn("kkXI-8no9ZE") + ' <a href="%s" target="_blank" rel="noopener">St. Olaf Cantorei and Congregation：Abide With Me</a> %s' % (yt_url("kkXI-8no9ZE"), OK),
        yt_btn("PmjuqZSH_aY") + ' <a href="%s" target="_blank" rel="noopener">Abide With Me（w3tno 上載）</a> %s <span class="pending">演唱者與版本未明</span>' % (yt_url("PmjuqZSH_aY"), OK),
        '<a href="../yt_library.html">聖詩影音庫（站內）</a>',
    ]
    files = ["探訪小卡：問、播、猜、哼、陪（可列印） %s" % ev(3, "待製作"), "長者常唱詩歌清單（請教會長者自己填） %s" % ev(3, "待製作")]
    sub51 = sub("5.1 證據三層", ev3)
    sub52 = sub("5.2 找資料（站內 · 站外 · 媒體 · 課件）", resources(internal, external, media_items, files), sid="s52")
    sub53 = sub("5.3 術語（中文 · English）", terms([
        "失智症 · Dementia", "記憶事工 · Memory ministry", "回想 · Reminiscence", "探訪 · Visitation", "牧養關懷 · Pastoral care",
        "唱歌小組 · Singing group", "名曲猜猜看 · Name that tune", "個人播放清單 · Personal playlist", "安養 · Elder care",
        "同在 · Presence", "老年 · Ageing", "照顧者 · Carer"]))
    sub54 = sub("5.4 教派界線與待查證清單", """<ul>
<li>本頁不是醫療建議，也不提供診斷；各種記憶退化的原因與狀況不同，請由專業人員評估。</li>
<li>不同教派對長者探訪、聖餐、為病人禱告的做法不同；本頁只談詩歌與陪伴。</li>
<li><span class="pending">待核</span> 華人教會長者最熟悉的詩歌名單；中文機構（香港、台灣失智症協會等）的音樂與失智資料。</li>
<li>音樂也可能引發不好的回憶（Dementia UK 提醒），請隨時留意對方反應。</li>
<li>AI 起草內容不是醫療或牧養權威，須由牧者與專業同工審閱後才可作教材使用。</li>
</ul>""")
    p["s5"] = sub51 + "\n" + sub52 + "\n" + ADDER_HTML + "\n" + sub53 + "\n" + sub54

    # ---------- s6
    steps_f = flow([("① 問 · 5 分鐘", "練習 A：列一個清單"), ("② 玩 · 3 分鐘", "情境配對小遊戲"), ("③ 說 · 10 分鐘", "練習 B：小組討論"), ("④ 備 · 20 分鐘", "練習 C：備一次探訪")], "#15803d")
    exA = exercise("A", "① 練習 A：列一個清單 · 5 分鐘 · 個人",
                   "想一位你認識的長者，寫下他可能熟悉的三首歌（先不要查）。再找機會問他或他的家人，看看你猜得對不對。",
                   "我猜他熟悉的三首歌是……")
    game = sub("② 情境配對小遊戲：這時候可以怎樣做？", '<div class="game" id="game"></div>\n<button class="btn primary" id="gCheck" type="button">對答案</button>\n'
               '<button class="btn" id="gReset" type="button">重來</button>\n<div class="game-msg" id="gMsg"></div>\n'
               '<p style="font-size:13px;color:#3b3470">答案取自 Dementia UK 與 Alzheimer\'s Society 的網頁（第一層「可核對」）。</p>')
    exB = exercise("B", "③ 練習 B：小組討論 · 10 分鐘 · 小組",
                   "你們教會有沒有長者小組？他們最常提到的一首詩是什麼？如果有一位長者聽到這首詩反而難過，我們可以怎樣陪他？",
                   "我們的討論記錄……")
    exC = sub("④ 練習 C：備課 · 20 分鐘 · 教者", '<div class="ex"><p>設計一次 30 分鐘的探訪或小聚：寫下「迎接、暖身、熟悉的歌、回憶分享、安靜收尾」各做什麼，並寫一句「如果他不安，我會說……」。</p>'
              '<a href="E03-11-mental-health-pastoral-care.html">想看情緒關懷？打開 E03.11 →</a></div>')
    qa = sub("自我檢核", qa_block([
        ("兩個機構都建議怎樣選音樂？", "選當事人認得、喜歡的音樂；可問他或家人，或試他年輕時或文化背景中的音樂。"),
        ("Alzheimer's Society 建議的「名曲猜猜看」怎麼玩？", "播一首歌的第一句，看對方能不能說出歌名。"),
        ("如果對方聽了不安，怎麼辦？", "關掉音樂，坐下來陪他，給予安慰（Dementia UK）。"),
        ("為什麼本頁不說「這首詩一定有效」？", "因為每個人的經歷不同；本頁只列兩個機構的建議，詩歌候選是教學建議，須問本人。"),
    ]))
    nxt = next_cards([
        ("E03-5-ageing-death.html", "同門 · 面對年老", "E03.5 老年與死亡", "年老的各種面貌"),
        ("E03-11-mental-health-pastoral-care.html", "同門 · 關懷", "E03.11 心理健康牧養", "情緒與關懷"),
        ("D01-8-hymns-prayer.html", "跨門 · 教會", "D01.8 詩歌與禱告", "把詩當作禱告"),
        ("../learn_landing.html", "回科目庫", "學聖詩 · 七門", "回七門總覽看其他科"),
        ("../landing.html", "回樂以載道", "總地圖", "換一首詩或換一個方向"),
    ])
    p["s6"] = steps_f + "\n" + exA + "\n" + game + "\n" + exB + "\n" + exC + "\n" + qa + "\n" + PLAN_HTML + '\n<h3 style="color:#15803d;margin:18px 0 4px">下一站</h3>\n' + nxt

    p["pairs"] = [("他聽到一首歌，開始不安或哭", "關掉音樂，坐下陪伴"),
                  ("想知道他喜歡什麼歌", "問他或家人，或試他年輕時的歌"),
                  ("他不會唱也不會彈樂器", "哼唱、吹口哨、拍手、踏腳"),
                  ("想幫他說出一些往事", "配合照片一起聽"),
                  ("洗澡或穿衣時他很緊張", "播他喜歡的音樂幫助放鬆")]
    p["opts"] = ["關掉音樂，坐下陪伴", "問他或家人，或試他年輕時的歌", "哼唱、吹口哨、拍手、踏腳", "配合照片一起聽", "播他喜歡的音樂幫助放鬆"]
    return p

