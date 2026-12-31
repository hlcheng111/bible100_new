# -*- coding: utf-8 -*-
from pagekit import *

FILE = "D01-4-song-leading.html"

L_PREC = W("英維基 Precentor", "Precentor")
L_LINE = W("英維基 Lining out", "Lining_out")
L_CONG = W("英維基 Congregational singing", "Congregational_singing")
L_CW = W("英維基 Contemporary worship", "Contemporary_worship")
L_OLD = W("英維基 Old Hundredth", "Old_Hundredth")
L_MP = W("英維基 Metrical psalter", "Metrical_psalter")
UUA_URL = "https://www.uua.org/files/documents/poleyjoyce/leading_vocalist.pdf"
PCOG_URL = "https://songleading.pcog.org/videos/critical-moments"
MATH_URL = "https://www.themathesontrust.org/library/gaelic-psalm-chanting"
L_UUA = web("Joyce Poley：Leading Congregational Singing（UUA 檔案）", UUA_URL)
L_PCOG = web("songleading.pcog.org：Critical Moments（機構名稱待標）", PCOG_URL)
L_MATH = web("Matheson Trust：Gaelic Psalm Chanting", MATH_URL)
B_PS95 = bib("詩 95:1", "Psalm 95:1")
B_1COR = bib("林前 14:15", "1 Corinthians 14:15")


def build():
    p = dict(code="D01.4", door="WORSHIP", zh="領詩", en="Song Leading", type_label="WORSHIP 教會禮儀型",
             lens_badge="看法 08 禮儀 · 09 教會 · 13 教育", route_badge="站內路線：主日崇拜（待編號）")
    p["lead"] = ("領詩是站在會眾前面，帶大家一起唱。好的領詩不是自己唱得最好，而是讓會眾敢開口、跟得上、唱得到。"
                 "古時候沒有詩本，領詩的人每次先唱一行，會眾再跟著唱；今天有投影和詩本，但「起音、換節、結尾」三個關鍵時刻，仍是領詩的功夫。"
                 "這一科教你認識領詩的歷史與基本動作。")
    hook = "我們唱「頌讚三一神」的時候，總要有人先開口——古時候，領唱的人每次只唱一行，會眾再照著唱一行，這叫 lining out。"
    p["opening"] = opening(
        hook,
        '<blockquote><b>領：</b>Praise God, from whom all blessings flow;<br><b>眾：</b>（跟著唱同一行）<br>'
        '<b>領：</b>Praise Him, all creatures here below;<br><b>眾：</b>（跟著唱同一行）</blockquote>'
        '<p class="zh-t">Thomas Ken 的 Doxology（公有領域）前兩行，示範領與眾的分行唱法。站內詩頁題為「頌讚三一神」。示範排版是本站教學用，不是歷史錄音。</p>',
        '<p style="margin:0 0 6px">%s %s Gaelic Psalm Singing, Isle of Lewis, Scotland（頻道待標）</p>'
        '<p class="zh-t">這是領唱者先唱一行、會眾跟著唱的蓋爾語詩篇。先聽一次，留意領唱者先開口，會眾陸續加入。</p>'
        '<div class="player" data-player></div>' % (yt_btn("SJedqeSK7Es"), med("YouTube", yt_url("SJedqeSK7Es"))),
        '<blockquote>來啊，我們要向耶和華歌唱，向拯救我們的磐石歡呼！<br>—— 詩 95:1（和合本）</blockquote>' + B_PS95
        + '<p class="zh-t">「來啊，我們要……」是邀請——領詩的第一個動作，就是把大家請來一起唱。</p>',
        '<blockquote>我要用靈歌唱，也要用悟性歌唱。<br>—— 林前 14:15（和合本）</blockquote>' + B_1COR
        + '<p class="zh-t">英維基 Lining out 條目說，這種分行唱法「可以看作一種呼與應」。這是<b>維基描述</b>，不是名人金句。</p>' + L_LINE)

    neighbors = [
        dict(label="D01.3 選詩", sub="先選好詩", href="D01-3-song-selection.html"),
        dict(label="D01.5 會眾參與", sub="讓大家一起唱", href="D01-5-congregational-participation.html"),
        dict(label="D01.1 崇拜程序", sub="領詩在崇拜", href="D01-1-order-of-worship-liturgy.html"),
        dict(label="D01.9 節期", sub="按節期領詩", href="D01-9-church-year-festivals.html"),
        dict(label="A02.3 指揮", sub="手勢與拍子", href="A02-3-conducting.html"),
        dict(label="D02.1 詩班事工", sub="與詩班配搭", href="D02-1-choir-ministry.html"),
    ]
    intro = ('<p><strong>領詩（Song leading）</strong>是帶領會眾歌唱。維基說，precentor（領詩者）一詞源自拉丁文，意思是「在前面唱的人」，'
             '這個角色從猶太會堂帶進早期教會。本科只看三件事：<b>領詩的歷史、領詩的基本動作、怎樣因應不同的場合</b>。'
             '不同教會的領詩風格（傳統、當代、無伴奏）<b>差別很大，本站只報導，不評誰對誰錯</b>。</p>')
    three = [
        ("為什麼要學", "會眾唱得好不好，常看領詩的人。領詩會影響大家敢不敢開口。"),
        ("學完你能做什麼", "能說出 precentor 與 lining out 的意思；能列出領詩三個關鍵時刻；能為一首站內詩例寫出領詩小抄。"),
        ("這科不做什麼", "不教指揮技術（見 A02.3）；不教聲樂（見 A02.1）；不評哪種領詩風格比較好。"),
    ]
    who = [("小白", "先聽開場蓋爾語詩篇，看領與眾怎樣分行唱。"),
           ("教者", "備課要教領詩時，用 3.2 的基本動作表。"),
           ("學者", "想查來源，請看第 5 段的證據三層與資料清單。")]
    s1 = std_s1("d1", "D01.4", "領詩", "你在這裡 · 帶會眾一起唱", neighbors, DOORS["WORSHIP"]["c"],
                "領詩在教會門的崇拜一側：先選詩（D01.3），再領詩（D01.4），然後讓全體參與（D01.5）。方塊都可以點。", intro, three, who)

    f2 = flow(steps4(("起音", "讓大家知道從哪個音開始"), ("起唱", "第一句一起進"), ("換節", "看著會眾換下一節"), ("結尾", "一起收")), "#3b4ba8")
    items = [(70, "17 世紀", "領唱一行", "Lining out", "#6d28d9"), (190, "宗教改革後", "會眾齊唱", "Congregational", "#be185d"),
             (310, "常規唱法", "熟悉的曲調", "Regular singing", "#0e7490"), (430, "20 世紀", "敬拜帶領", "Worship leader", "#c2410c"),
             (540, "今天", "多種並存", "Many styles", "#15803d")]
    dots = ""
    for x, yr, zh_, en_, c in items:
        dots += ('<circle cx="%d" cy="110" r="10" fill="%s" stroke="#fff" stroke-width="2.5"/>'
                 '<text x="%d" y="82" font-size="12" font-weight="800" fill="%s" text-anchor="middle">%s</text>'
                 '<text x="%d" y="148" font-size="13" font-weight="800" fill="%s" text-anchor="middle">%s</text>'
                 '<text x="%d" y="166" font-size="10.5" fill="#4b4590" text-anchor="middle">%s</text>' % (x, c, x, c, yr, x, c, zh_, x, en_))
    svg = ('<svg viewBox="0 0 600 200" role="img" aria-labelledby="d2aT d2aD" width="600"><title id="d2aT">領詩方式的演變</title>'
           '<desc id="d2aD">一條橫線上有五個點：17 世紀領唱一行、宗教改革後會眾齊唱、常規唱法、20 世紀敬拜帶領、今天多種並存。</desc>'
           '<line x1="30" y1="110" x2="570" y2="110" stroke="#3b3470" stroke-width="3"/>%s'
           '<text x="300" y="30" font-size="13" fill="#5b4fa3" text-anchor="middle">教學排序；日期取自維基，各地情況不同</text></svg>' % dots)
    s2 = figure(svg, "<b>圖 A · 領詩方式的演變：</b>lining out 出現在 17 世紀英國（維基 Lining out）；會眾齊唱大致由宗教改革帶動（維基 Congregational singing）；"
                     "當代敬拜在 20 世紀西方福音派出現（維基 Contemporary worship）。這是教學排序，不是全球通史。") + "\n" + f2
    s2 += callout("小提醒：", "維基說，lining out 今天仍存在於蘇格蘭路易斯島的蓋爾語詩篇、阿帕拉契山區的 Old Regular Baptists，以及許多非裔美國人會眾的非正式崇拜中。", "warn")

    t = tree("領詩", [
        ("歷史", ["Precentor", "Lining out", "規則唱法", "敬拜帶領"]),
        ("動作", ["起音", "拍子與手勢", "眼神與呼吸", "換節與結尾"]),
        ("場合", ["無伴奏", "鋼琴／風琴", "樂團", "線上"]),
    ])
    r31 = [
        ["領詩者<div class=\"en-s\">Precentor</div>", "這個角色從哪裡來", "詩 95:1", "—", evc(1, [L_PREC, B_PS95])],
        ["分行唱法<div class=\"en-s\">Lining out</div>", "為什麼要領唱一行再唱一行", "—", "主是牧者", evc(1, [L_LINE, L_MATH])],
        ["會眾齊唱<div class=\"en-s\">Congregational singing</div>", "會眾什麼時候開始一起唱", "林前 14:15", "—", evc(1, [L_CONG, B_1COR])],
        ["常規唱法<div class=\"en-s\">Regular singing</div>", "熟悉的曲調配多首詩", "—", "普天之下萬民萬族", evc(1, [L_LINE, L_OLD])],
        ["當代敬拜<div class=\"en-s\">Contemporary worship</div>", "敬拜帶領怎樣不同", "—", "—", evc(1, [L_CW])],
        ["領詩基本動作<div class=\"en-s\">Basics</div>", "起音、關鍵時刻、眼神", "—", "—", evc(1, [L_UUA, L_PCOG])],
    ]
    r32 = [
        ["起音<div class=\"en-s\">Starting note</div>", "UUA 文件說有三種做法：領者自己唱出、用樂器彈、或先唱一句作引子", "—", "—", evc(1, [L_UUA], "實務建議")],
        ["音域<div class=\"en-s\">Pitch range</div>", "UUA 文件說，粗略指引是中央 C 下方的 A 到高音 D 之間；太低失去光彩，太高很多人放棄", "—", "—", evc(1, [L_UUA], "實務建議")],
        ["麥克風<div class=\"en-s\">Microphone</div>", "UUA 文件說，帶超過約 30 人的團體，通常需要擴音；新歌要讓會眾聽得清楚", "—", "—", evc(1, [L_UUA], "實務建議")],
        ["三個關鍵時刻<div class=\"en-s\">Critical moments</div>", "PCOG 教材說：開始、換節之間、結束；這三個時刻最需要領詩的人", "—", "—", evc(1, [L_PCOG], "實務建議")],
        ["眼神與呼吸<div class=\"en-s\">Eye and breath</div>", "PCOG 教材說：看著會眾，不是看詩本；呼吸會帶動會眾；大手勢在要做的前一拍", "—", "—", evc(1, [L_PCOG], "實務建議")],
        ["肢體<div class=\"en-s\">Body language</div>", "UUA 文件說：領詩不同於指揮詩班，肢體可以較不正式，簡單、自然、邀請", "—", "—", evc(1, [L_UUA], "實務建議")],
    ]
    sub32 = sub("3.2 領詩基本動作表（WORSHIP 教會禮儀型）",
                "<p>下表是兩份實務材料的摘要，<b>不是唯一標準</b>；每個教會、每位會眾、每個場合不同。</p>"
                + table(["動作", "實務說法（來源已標）", "經文例", "本站詩例", "證據 · 查證連結"], r32)
                + callout("界線：", "UUA 為 Unitarian Universalist Association 的檔案；PCOG 材料的機構名稱本站未核對（頁面只標 pcog）。引用它們只是參考做法，不代表認同其信仰立場。", "warn"),
                block_tag="科型專屬 · WORSHIP")
    p["s3"] = t + "\n" + table31(r31) + "\n" + sub32

    c1 = hymn_card("普天之下萬民萬族", "All People That on Earth Do Dwell · Old Hundredth", "hymn_most_0001", [
        ("詞", "詩 100 篇的改寫"), ("曲", "OLD 100TH；歸於 Louis Bourgeois"), ("格律", "L.M."),
        ("與領詩的關係", "維基說，lining out 後來多被「常規唱法」取代：會眾熟悉少數曲調（例如 Old 100th），配上標準格律的多首詩")],
        vf("lining out 被常規唱法取代、Old 100th 例子") + "：見 " + L_LINE + " " + L_OLD,
        extra_note="這是一首適合「會眾自己開口」的曲調：L.M. 格律的詩可以套用同一曲調，不需要領唱者每次教一行。")
    c2 = hymn_card("主是牧者", "The Lord's My Shepherd (Crimond)", "hymn_most_0179", [
        ("詞", "詩 23 篇的韻文改寫；Scottish Psalter 1650"), ("曲", "CRIMOND；曲調作者說法不一"), ("格律", "C.M."),
        ("與領詩的關係", "維基說，lining out 迅速傳入蘇格蘭教會，在英國保存最久")],
        vf("lining out 與蘇格蘭教會的關係、1650 年蘇格蘭詩篇") + "：見 " + L_LINE + " " + L_MP,
        extra_note="維基只說 lining out 在蘇格蘭保存最久；這首詩在當時是否以此方式唱，本站未核對。")
    r41 = [
        ["領者先開口", "Gaelic Psalm 影片：領唱者先唱一行", "影片；Matheson Trust", evc(1, [L_MATH])],
        ["會眾跟著唱", "維基：lining out 可視為呼與應", "維基 Lining out", evc(1, [L_LINE])],
        ["改成常規唱法", "熟悉曲調配多首詩（Old 100th）", "維基 Lining out", evc(1, [L_LINE, L_OLD])],
        ["今天仍存在", "路易斯島、Old Regular Baptists、非裔美國人會眾", "維基 Lining out", evc(1, [L_LINE])],
    ]
    sub41 = sub("4.1 從「領一行」到「一起唱」", table(["階段", "做法", "來源", "證據 · 查證連結"], r41))
    sub42 = sub("4.2 三個觀察重點", """<ol>
<li><strong>領詩的角色比聖詩更古老。</strong>維基說，領詩者的角色從猶太會堂帶進早期教會。<span class="ev l1">可核對</span></li>
<li><strong>分行唱法不是落後，是因應當時情況。</strong>維基說，lining out 是在許多會眾不識字、詩本又貴的情況下出現。<span class="ev l1">可核對</span></li>
<li><strong>起音、關鍵時刻、眼神，這三件事適用於任何風格。</strong>這是兩份實務材料的共同重點。<span class="ev l2">詮釋</span></li>
</ol>""")
    f4 = flow(steps4(("聽原唱", "領者先唱一行"), ("跟著唱", "會眾重複"), ("熟悉曲調", "改成常規唱法"), ("領詩", "起音、換節、結尾")), "#3b4ba8")
    p["s4"] = f4 + "\n" + c1 + "\n" + c2 + "\n" + sub41 + "\n" + sub42

    s5 = std_s5(
        "Precentor、Lining out、Congregational singing、Contemporary worship、Old Hundredth、Metrical psalter（英維基）；詩 95:1、林前 14:15（和合本）；UUA 文件與 PCOG 教材的領詩建議（原文已讀，但為實務建議）。",
        "「領詩角色比聖詩古老」「三件事適用於任何風格」等教學排序。",
        "各教派的領詩風格（無伴奏、敬拜帶領、詩班領詩）；華人教會的領詩傳統；粵語、普通話的領詩用語；PCOG 機構名稱。",
        ['<a href="D01-3-song-selection.html">D01.3 選詩（站內）</a>', '<a href="D01-5-congregational-participation.html">D01.5 會眾參與（站內）</a>',
         '<a href="../prisms/prism_08_liturgy.html">十五看法 · 08 禮儀（站內）</a>', '<a href="../prisms/prism_09_church.html">十五看法 · 09 教會（站內）</a>',
         '<a href="../yt_library.html">聖詩影音庫（站內）</a>'],
        [wiki_li("Precentor", "Precentor", OK), wiki_li("Lining out", "Lining_out", OK), wiki_li("Congregational singing", "Congregational_singing", OK),
         wiki_li("Contemporary worship", "Contemporary_worship", OK), wiki_li("Old Hundredth", "Old_Hundredth", OK),
         wiki_li("Metrical psalter", "Metrical_psalter", OK),
         ext_li("Joyce Poley：Leading Congregational Singing（UUA 檔案）", UUA_URL),
         ext_li("songleading.pcog.org：Critical Moments（機構名稱待標）", PCOG_URL),
         ext_li("Matheson Trust：Gaelic Psalm Chanting", MATH_URL),
         ext_li("BibleGateway 和合本：詩篇 95 篇", bg_url("Psalm 95"))],
        [yt_btn("SJedqeSK7Es") + ' <a href="%s" target="_blank" rel="noopener">Gaelic Psalm Singing - Isle of Lewis, Scotland（頻道待標）</a> %s' % (yt_url("SJedqeSK7Es"), OK),
         yt_btn("6Iis0_JfQOk") + ' <a href="%s" target="_blank" rel="noopener">Song Leading（教學影片；頻道待標）</a> %s' % (yt_url("6Iis0_JfQOk"), OK)],
        ["本科講義（PDF／投影片） %s" % ev(3, "待製作"), "領詩小抄範本（可列印） %s" % ev(3, "待製作")],
        ["領詩 · Song leading", "領詩者 · Precentor", "分行唱法 · Lining out", "呼與應 · Call and response", "會眾齊唱 · Congregational singing",
         "起音 · Starting note", "音域 · Pitch range", "敬拜帶領 · Worship leader", "常規唱法 · Regular singing", "手勢 · Gesture"],
        ["不同教會的領詩風格差別很大；本站只報導，不評誰對誰錯。",
         "UUA 與 PCOG 材料只作實務參考，不代表認同其信仰立場。",
         '<span class="pending">待核</span> PCOG 機構名稱；華人教會領詩傳統；頻道待標的兩段影片。'])

    s6 = std_s6(steps4(("看", "練習 A：領詩小抄"), ("玩", "配對小遊戲"), ("說", "練習 B：討論"), ("備", "練習 C：備課")),
                ("① 練習 A：寫領詩小抄 · 5 分鐘 · 個人", "選一首站內詩例，寫下：從哪個音開始？第一句怎樣進？換節時看哪裡？最後一個字怎樣收？",
                 "我選的詩是……起音……換節……結尾……"),
                ("② 配對小遊戲：這句話說的是什麼？", "答案取自 3.2 與維基 Precentor、Lining out、Congregational singing（第一層「可核對」）。"),
                ("③ 練習 B：小組討論 · 10 分鐘 · 小組", "你們教會有誰在領詩？他／她怎樣開始一首歌？會眾有沒有跟得上？你觀察到哪一個關鍵時刻最容易出問題？", "我們的討論記錄……"),
                ("④ 練習 C：備課 · 20 分鐘 · 教者", "設計 15 分鐘的領詩工作坊：先聽 Gaelic Psalm，再練習起音，最後兩人一組輪流領一首短詩。"),
                '<a href="D01-5-congregational-participation.html">打開 D01.5 會眾參與 →</a>',
                [("precentor 一詞是什麼意思？", "拉丁文，「在前面唱的人」（維基）。"),
                 ("lining out 哪一年被西敏會議規範？", "1644 年（維基）。"),
                 ("領詩的三個關鍵時刻是什麼？", "開始、換節之間、結束（PCOG 教材）。"),
                 ("哪一種領詩風格最好？", "沒有唯一答案；看會眾、場合與傳統。")],
                [("D01-5-congregational-participation.html", "同門 · 下一科", "D01.5 會眾參與", "讓大家一起唱"),
                 ("D01-3-song-selection.html", "同門 · 回看", "D01.3 選詩", "先選好詩"),
                 ("A02-3-conducting.html", "跨門 · 音樂", "A02.3 指揮", "手勢與拍子")] + STD_NEXT_TAIL)
    pairs = [("拉丁文，「在前面唱的人」", "Precentor"), ("領唱者先唱一行，會眾跟著唱", "Lining out"),
             ("會眾一起唱，維基說大致由宗教改革帶動", "會眾齊唱"), ("領詩前要讓會眾知道從哪個音開始", "起音"),
             ("1644 年規範 lining out 的會議", "西敏會議")]
    opts = ["Precentor", "Lining out", "會眾齊唱", "起音", "西敏會議"]
    return finish(p, s1, s2, p["s3"], p["s4"], s5, s6, pairs, opts)
