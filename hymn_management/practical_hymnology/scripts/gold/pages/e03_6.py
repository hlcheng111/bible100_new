# -*- coding: utf-8 -*-
from pagekit import *

FILE = "E03-6-suffering-hope.html"

L_LAMENT = W("英維基 Lament", "Lament")
L_LAMBOOK = W("英維基 Book of Lamentations", "Book_of_Lamentations")
L_IIW = W("英維基 It Is Well with My Soul", "It_Is_Well_with_My_Soul")
L_BALM = W("英維基 There Is a Balm in Gilead", "There_Is_a_Balm_in_Gilead")
L_SPIRIT = W("英維基 Spirituals", "Spirituals")
L_MATH = W("英維基 George Matheson", "George_Matheson")
L_PS = W("英維基 Psalms", "Psalms")
LOC1_URL = "https://www.loc.gov/collections/american-colony-in-jerusalem/articles-and-essays/a-community-in-jerusalem/saved-alone/"
LOC2_URL = "https://www.loc.gov/collections/american-colony-in-jerusalem/articles-and-essays/american-colony-in-jerusalem-timeline-1828-1980/1873-to-1881/"
L_LOC1 = web("美國國會圖書館：Saved Alone", LOC1_URL)
L_LOC2 = web("美國國會圖書館：American Colony 時間線 1873–1881", LOC2_URL)
B_PS34 = bib("詩 34:18", "Psalm 34:18")
B_PS22 = bib("詩 22:1", "Psalm 22:1")
B_ROM8 = bib("羅 8:18", "Romans 8:18")
B_REV21 = bib("啟 21:4", "Revelation 21:4")
B_JER8 = bib("耶 8:22", "Jeremiah 8:22")
B_JOHN11 = bib("約 11:35", "John 11:35")

SAFETY = ("金級（AI 起草・自動檢查通過・未經人審）。<b>本科只談陪伴與牧養，不是醫療、心理治療或危機處理的建議。</b>"
          "如果你或身邊的人正處於危險或非常痛苦之中，請立刻聯絡牧者、醫生或當地專業人員與緊急服務；本站不列任何熱線，以免錯漏。")


def build():
    p = dict(code="E03.6", door="LIFE", zh="苦難與盼望", en="Suffering & Hope", type_label="LIFE 人生牧養型",
             lens_badge="看法 12 牧養 · 01 經文 · 04 音樂", route_badge="站內路線：人生議題（待編號）")
    p["lead"] = ("苦難來的時候，詩歌不是用來讓人「快點好起來」，而是陪人走過去。聖經裡有哀歌，教會歷史裡也有許多在傷痛中寫下的詩，"
                 "像《我心靈得安》。這一科不教你怎樣解決苦難，只教你怎樣用詩歌陪伴人，並且知道什麼時候應該請牧者或專業人員幫忙。")
    hook = "我們唱「我心靈得安」的時候，唱的是一位剛失去四個女兒的父親寫的詩。美國國會圖書館的展覽頁記載了這段經歷。"
    p["opening"] = opening(
        hook,
        '<blockquote>When peace, like a river, attendeth my way,<br>When sorrows like sea billows roll;<br>'
        'Whatever my lot, Thou hast taught me to say,<br>It is well, it is well with my soul.</blockquote>'
        '<p class="zh-t">Horatio G. Spafford 1873（公有領域）第一節。站內詩頁題為「我心靈得安」。</p>',
        '<p style="margin:0 0 6px">%s %s It is Well with My Soul（Hugh Bonneville 旁白；The Tabernacle Choir 製作）%s</p>'
        '<p class="zh-t"><b>提醒：</b>這段影片由末世聖徒教會的詩班製作，這裡只用來聽旁白與音樂，不代表認同其教義。聽的時候，如果覺得太沉重，隨時可以停下來。</p>'
        '<div class="player" data-player></div>' % (yt_btn("ReApJymYSiw"), med("YouTube", yt_url("ReApJymYSiw")), LDS),
        '<blockquote>耶和華靠近傷心的人，拯救靈性痛悔的人。<br>—— 詩 34:18（和合本）</blockquote>' + B_PS34
        + '<p class="zh-t">先停在這一句：神靠近傷心的人。不需要急著下結論。</p>',
        '<blockquote>I am quite sure that the whole work was completed in five minutes, and equally sure that it never received at my hands any retouching or correction.</blockquote>'
        '<p class="zh-t"><b>意譯：</b>我很確定整首詩五分鐘就寫完，也確定我沒有改過一個字。<br>'
        '—— George Matheson 談〈O Love That Wilt Not Let Me Go〉；<b>此句由英維基 George Matheson 條目引述，原書出處本站未核對</b> '
        '<span class="pending">原書頁碼待補</span></p>' + L_MATH)

    neighbors = [
        dict(label="E03.5 老年與死亡", sub="人生終點", href="E03-5-ageing-death.html"),
        dict(label="E03.7 情緒與壓力", sub="日常的重擔", href="E03-7-emotion-stress.html"),
        dict(label="E03.8 饒恕與感恩", sub="走過苦難之後", href="E03-8-forgiveness-gratitude.html"),
        dict(label="E03.11 心理健康與牧養", sub="專業與牧養", href="E03-11-mental-health-pastoral-care.html"),
        dict(label="C01.4 詩篇", sub="哀歌的根", href="C01-4-psalms.html"),
        dict(label="D01.8 詩與禱告", sub="用詩歌禱告", href="D01-8-hymns-prayer.html"),
    ]
    intro = ('<p><strong>苦難與盼望</strong>這一科問的是：當人在苦難中，聖詩能做什麼？英維基說，哀歌（lament）是「對悲痛的強烈表達，常以音樂、詩或歌的形式」，'
             '而且是「人類最古老的書寫形式之一」。聖經的詩篇與耶利米哀歌都有哀歌。本科只看三件事：<b>哀歌的傳統、幾首在苦難中寫成或流傳的詩、陪伴時要留意的界線</b>。'
             '<b>苦難為什麼會發生、神為什麼容許</b>屬神義論，神學立場不同，本站不裁決。</p>')
    three = [
        ("為什麼要學", "苦難是每個人遲早要面對的事；教會需要懂得用詩歌陪伴，而不是只唱快樂的歌。"),
        ("學完你能做什麼", "能說出哀歌的常見結構；能認出三首站內詩例的來歷；能為一次探訪寫一張「陪伴小抄」，並知道什麼時候轉介。"),
        ("這科不做什麼", "不是醫療、治療或危機處理；不診斷任何人；不保證詩歌一定有效；不解釋「神為什麼讓這事發生」。"),
    ]
    who = [("小白", "先停在開場的詩篇 34:18，再慢慢看第 4 段的詩例。"),
           ("教者", "備課要講苦難時，用 3.2 的哀歌結構表。"),
           ("學者", "想查來源，請看第 5 段的證據三層與資料清單。")]
    s1 = std_s1("d1", "E03.6", "苦難與盼望", "你在這裡 · 詩歌陪人走過", neighbors, DOORS["LIFE"]["c"],
                "苦難與盼望在人生門的牧養一側：前一科看老年與死亡（E03.5），這科看苦難，之後是饒恕與感恩（E03.8）。方塊都可以點。", intro, three, who, note=SAFETY)

    f2 = flow(steps4(("先陪伴", "不急著安慰"), ("容許哀", "哀歌是聖經的語言"), ("輕輕唱", "選一首短的、熟的"), ("必要時轉介", "牧者、醫生、專業人員")), "#be185d")
    s2 = f2 + "\n" + callout("小提醒：", "同一首歌，可能讓一位長者安穩，也可能讓另一位想起難過的事。先問對方，並允許他不唱、不聽、不說話。", "warn")
    s2 += callout("界線：", "如果對方有傷害自己或他人的想法、或持續出現嚴重的情緒或身體問題，請轉介牧者與專業人員，本科不處理。", "warn")

    t = tree("苦難與盼望", [
        ("哀歌", ["聖經的哀歌", "哀歌的結構", "耶利米哀歌"]),
        ("詩例", ["我心靈得安", "基列乳香", "偉大的愛"]),
        ("陪伴", ["先聽", "輕輕唱", "轉介"]),
    ])
    r31 = [
        ["哀歌<div class=\"en-s\">Lament</div>", "什麼是哀歌", "詩 22:1", "—", evc(1, [L_LAMENT, B_PS22])],
        ["耶利米哀歌<div class=\"en-s\">Lamentations</div>", "舊約中集中的哀歌", "—", "—", evc(1, [L_LAMBOOK])],
        ["神靠近傷心的人<div class=\"en-s\">God near the brokenhearted</div>", "陪伴時可以停在哪一句", "詩 34:18", "—", evc(1, [B_PS34])],
        ["將來的榮耀<div class=\"en-s\">Future glory</div>", "盼望怎樣談才不輕率", "羅 8:18", "—", evc(2, [B_ROM8])],
        ["擦去眼淚<div class=\"en-s\">Wiping tears</div>", "終末的盼望", "啟 21:4", "—", evc(2, [B_REV21])],
        ["靈歌與乳香<div class=\"en-s\">Spirituals</div>", "苦難中流傳的歌", "耶 8:22", "基列乳香", evc(1, [L_BALM, B_JER8])],
    ]
    r32 = [
        ["呼求神<div class=\"en-s\">Address to God</div>", "哀歌常以呼求開始", "詩 22:1", "—", evc(1, [L_LAMENT, B_PS22], "可核對")],
        ["描述苦痛<div class=\"en-s\">Description of suffering</div>", "說出痛苦，不隱藏", "—", "—", evc(1, [L_LAMENT], "可核對")],
        ["求助與拯救<div class=\"en-s\">Petition</div>", "向神求幫助", "—", "—", evc(1, [L_LAMENT], "可核對")],
        ["認罪或表明清白<div class=\"en-s\">Confession / innocence</div>", "有些哀歌有這一部分", "—", "—", evc(1, [L_LAMENT], "可核對")],
        ["許願<div class=\"en-s\">Vow</div>", "預備回應神的拯救", "—", "—", evc(1, [L_LAMENT], "可核對")],
        ["感恩之歌<div class=\"en-s\">Thanksgiving</div>", "哀歌常以感恩收結", "—", "—", evc(1, [L_LAMENT], "可核對")],
    ]
    sub32 = sub("3.2 哀歌的常見結構（LIFE 人生牧養型）",
                "<p>下表取自英維基 Lament 條目對聖經哀歌的描述；<b>不是每一篇哀歌都有全部成分</b>，維基舉詩 3 與詩 44 為個人與群體哀歌的例子。</p>"
                + table(["成分", "意思（維基）", "經文例", "本站詩例", "證據 · 查證連結"], r32)
                + callout("界線：", "這張表是幫助認識聖經哀歌的結構，不是陪伴的步驟。真實的陪伴要先聽，不要急著把人帶進任何「公式」。", "warn"),
                block_tag="科型專屬 · LIFE")
    p["s3"] = t + "\n" + table31(r31) + "\n" + sub32

    c1 = hymn_card("我心靈得安", "It Is Well with My Soul（When Peace Like a River）", "hymn_most_0090", [
        ("詞", "Horatio G. Spafford；1873（國會圖書館）"), ("曲", "VILLE DU HAVRE；Philip P. Bliss"),
        ("首次發表", "1876 年 Gospel Hymns No. 2；Chicago Farwell Hall 首唱（國會圖書館）"), ("背景", "1873 年 Ville du Havre 號沉沒，Spafford 的四個女兒遇難、妻子獲救")],
        vf("事件年份、首唱時地、出版") + "：見 " + L_LOC1 + " " + L_LOC2 + " " + L_IIW,
        extra_note="這首詩的來歷有不同的敘述版本；本站以國會圖書館展覽頁與英維基為準，傷亡人數不同來源說法不一，故不引用。")
    c2 = hymn_card("基列乳香", "There Is a Balm in Gilead", "hymn_most_0123", [
        ("性質", "傳統非裔美國人靈歌，至少可追溯到 19 世紀"), ("經文", "耶 8:22「在基列豈沒有乳香呢？」"),
        ("歷史", "副歌見於 Washington Glass 1854 年的《The Sinner's Cure》"), ("備註", "維基說靈歌的詞語注重新約的救恩")],
        vf("19 世紀、耶 8:22、1854 年 Glass 詩") + "：見 " + L_BALM + " " + L_SPIRIT,
        extra_note="靈歌有許多版本與歌詞；本站不引用歌詞全文，只標來歷。")
    r41 = [
        ["我心靈得安（0090）", "喪失之後寫成；不輕易說「一切都好」", "美國國會圖書館；英維基", evc(1, [L_LOC1, L_IIW])],
        ["基列乳香（0123）", "把苦難放在聖經與團體記憶中", "英維基 There Is a Balm in Gilead", evc(1, [L_BALM])],
        ["偉大的愛（0092）", "George Matheson 寫成；他失明（維基）", "英維基 George Matheson", evc(1, [L_MATH])],
    ]
    sub41 = sub("4.1 站內三首：苦難中的詩", table(["聖詩", "為什麼適合陪伴", "備註", "證據 · 查證連結"], r41))
    sub42 = sub("4.2 三個觀察重點", """<ol>
<li><strong>哀歌是聖經的語言。</strong>維基說，聖經詩篇與耶利米哀歌都有哀歌；教會不必只唱喜樂的歌。<span class="ev l1">可核對</span></li>
<li><strong>這些詩不是從「已經沒事」寫出來的。</strong>《我心靈得安》是喪失之後寫的；靈歌在艱難的處境中流傳。<span class="ev l1">可核對</span></li>
<li><strong>同一首歌，對不同人效果不同。</strong>所以陪伴前要先問，也要允許對方拒絕。<span class="ev l2">詮釋</span></li>
</ol>""")
    f4 = flow(steps4(("經歷喪失", "Spafford 1873"), ("寫成詩", "歌詞"), ("配上曲", "Bliss 1876"), ("陪伴人", "輕輕唱、先問對方")), "#be185d")
    p["s4"] = f4 + "\n" + c1 + "\n" + c2 + "\n" + sub41 + "\n" + sub42

    s5 = std_s5(
        "哀歌（Lament）、耶利米哀歌、靈歌、George Matheson、基列乳香、It Is Well with My Soul（英維基）；Spafford 家事件與詩的年份（美國國會圖書館）；詩 22:1、詩 34:18、羅 8:18、啟 21:4、耶 8:22（和合本）。",
        "「哀歌是聖經的語言」「詩不是從已經沒事寫出來」等教學排序；站內詩例與陪伴場合的對應。",
        "神義論與苦難的神學解釋（各派不同）；詩歌與創傷的醫學研究；華人教會的苦難牧養經驗；Spafford 事件的不同敘述版本。",
        ['<a href="E03-5-ageing-death.html">E03.5 老年與死亡（站內）</a>', '<a href="E03-11-mental-health-pastoral-care.html">E03.11 心理健康與牧養（站內）</a>',
         '<a href="../prisms/prism_12_pastoral.html">十五看法 · 12 牧養（站內）</a>', '<a href="../prisms/prism_01_scripture.html">十五看法 · 01 經文（站內）</a>',
         '<a href="../yt_library.html">聖詩影音庫（站內）</a>'],
        [wiki_li("Lament", "Lament", OK), wiki_li("Book of Lamentations", "Book_of_Lamentations", OK), wiki_li("Spirituals", "Spirituals", OK),
         wiki_li("There Is a Balm in Gilead", "There_Is_a_Balm_in_Gilead", OK), wiki_li("It Is Well with My Soul", "It_Is_Well_with_My_Soul", OK),
         wiki_li("George Matheson", "George_Matheson", OK), wiki_li("Psalms", "Psalms", OK),
         ext_li("美國國會圖書館：Saved Alone", LOC1_URL), ext_li("美國國會圖書館：American Colony 時間線 1873–1881", LOC2_URL),
         ext_li("BibleGateway 和合本：詩篇 34 篇", bg_url("Psalm 34")), ext_li("BibleGateway 和合本：羅馬書 8 章", bg_url("Romans 8"))],
        [yt_btn("ReApJymYSiw") + ' <a href="%s" target="_blank" rel="noopener">It is Well with My Soul（Hugh Bonneville 旁白；The Tabernacle Choir 製作）</a> %s %s' % (yt_url("ReApJymYSiw"), OK, LDS)],
        ["本科講義（PDF／投影片） %s" % ev(3, "待製作"), "陪伴小抄（可列印） %s" % ev(3, "待製作")],
        ["苦難 · Suffering", "盼望 · Hope", "哀歌 · Lament", "靈歌 · Spiritual", "陪伴 · Accompaniment", "轉介 · Referral",
         "耶利米哀歌 · Lamentations", "乳香 · Balm", "牧養 · Pastoral care", "安慰 · Comfort"],
        ["苦難為何發生、神為何容許，屬神義論，各派不同；本站不裁決。",
         "本科不是醫療、心理治療或危機處理；如有需要，請轉介牧者與專業人員。",
         '<span class="pending">待核</span> Spafford 事件的不同敘述；華人教會苦難牧養經驗；詩歌與創傷的醫學研究。'])

    s6 = std_s6(steps4(("看", "練習 A：陪伴小抄"), ("玩", "配對小遊戲"), ("說", "練習 B：討論"), ("備", "練習 C：備課")),
                ("① 練習 A：寫陪伴小抄 · 5 分鐘 · 個人", "想一位正在經歷苦難的人（不必寫名字）。寫下：我可以先做什麼？我不應該做什麼？有哪一首短詩可以輕輕唱或讀？什麼時候我應該請牧者或專業人員幫忙？",
                 "我會先……我不會……我可以……我會轉介，如果……"),
                ("② 配對小遊戲：這句話說的是什麼？", "答案取自 3.2 與維基 Lament、There Is a Balm in Gilead、Spirituals（第一層「可核對」）。"),
                ("③ 練習 B：小組討論 · 10 分鐘 · 小組", "你們教會怎樣陪伴經歷苦難的人？有沒有哀歌的空間？哪些做法讓人覺得被接納，哪些做法讓人更孤單？", "我們的討論記錄……"),
                ("④ 練習 C：備課 · 20 分鐘 · 教者", "設計 15 分鐘的「哀歌」小組：讀詩 22:1 或詩 34:18，簡單分享，再選一首短詩輕輕唱。先講好規則：可以不唱、不說，隨時離開，並預備好轉介資源。"),
                '<a href="E03-8-forgiveness-gratitude.html">打開 E03.8 饒恕與感恩 →</a>',
                [("哀歌是什麼？", "對悲痛的強烈表達，常以音樂、詩或歌的形式（維基）。"),
                 ("《我心靈得安》首次在哪裡唱？", "Chicago Farwell Hall，1876 年（國會圖書館）。"),
                 ("基列乳香出自聖經哪裡？", "耶利米書 8:22（維基）。"),
                 ("什麼時候要轉介？", "對方有傷害自己或他人的想法、或持續出現嚴重情緒或身體問題時，請找牧者與專業人員。")],
                [("E03-8-forgiveness-gratitude.html", "同門 · 下一科", "E03.8 饒恕與感恩", "走過苦難之後"),
                 ("E03-5-ageing-death.html", "同門 · 回看", "E03.5 老年與死亡", "人生終點"),
                 ("C01-4-psalms.html", "跨門 · 信仰", "C01.4 詩篇", "哀歌的根")] + STD_NEXT_TAIL)
    pairs = [("對悲痛的強烈表達，常以歌或詩的形式", "哀歌"), ("舊約中集中記錄哀歌的書卷", "耶利米哀歌"),
             ("非裔美國人在艱難處境中傳唱的歌", "靈歌"), ("耶 8:22 所說的「在基列豈沒有……呢？」", "乳香"),
             ("對方有嚴重的困難時，請牧者與專業人員幫忙", "轉介")]
    opts = ["哀歌", "耶利米哀歌", "靈歌", "乳香", "轉介"]
    return finish(p, s1, s2, p["s3"], p["s4"], s5, s6, pairs, opts)
