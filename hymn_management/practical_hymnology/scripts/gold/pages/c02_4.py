# -*- coding: utf-8 -*-
from pagekit import *

FILE = "C02-4-soteriology.html"

L_SALV = W("英維基 Salvation in Christianity", "Salvation_in_Christianity")
L_JUST = W("英維基 Justification (theology)", "Justification_(theology)")
L_ACI = W("英維基 And Can It Be", "And_Can_It_Be_That_I_Should_Gain?")
L_JAIA = W("英維基 Just as I Am (hymn)", "Just_As_I_Am_(hymn)")
L_CW = W("英維基 Charles Wesley", "Charles_Wesley")
B_EPH2 = bib("弗 2:8–9", "Ephesians 2:8-9")
B_ROM3 = bib("羅 3:23–24", "Romans 3:23-24")
B_ROM10 = bib("羅 10:9", "Romans 10:9")
B_1COR15 = bib("林前 15:3–4", "1 Corinthians 15:3-4")


def build():
    p = dict(code="C02.4", door="THEO", zh="救恩論", en="Soteriology", type_label="THEO 信仰概念型",
             lens_badge="看法 02 神學 · 01 經文", route_badge="站內路線：聖經與神學（待編號）")
    p["lead"] = ("「得救」是什麼意思？聖詩裡常唱到救贖、赦罪、稱義，但各教會的說法並不完全一樣。這一科只講五樣：救恩、恩典、信心、稱義、贖罪；"
                 "再用站內兩首詩，看看詩人怎樣把個人的得救經歷唱出來。")
    hook = "我們唱「照我本相」的時候，唱的是 Charlotte Elliott 在 1835 年寫下的詩；維基說她那一夜因為覺得自己無用，陷入屬靈的掙扎。"
    p["opening"] = opening(
        hook,
        '<blockquote>Just as I am, without one plea</blockquote>'
        '<p class="zh-t">Charlotte Elliott 詩（1835；公有領域）第一行。站內詩頁題為「照我本相」。</p>',
        '<p style="margin:0 0 6px">%s</p>'
        '<p class="zh-t"><span class="pending">影片待補</span> 本科暫無已核實的影片；請按上方連結在 YouTube 搜尋，聽聽這首詩怎樣唱出「不靠自己」。</p>'
        % med("YouTube 搜尋", "https://www.youtube.com/results?search_query=Just+As+I+Am+hymn"),
        '<blockquote>你們得救是本乎恩，也因著信；這並不是出於自己，乃是神所賜的；也不是出於行為，免得有人自誇。<br>—— 弗 2:8–9（和合本）</blockquote>' + B_EPH2,
        '<span class="pending">名人引文待補</span>'
        '<blockquote>Although Christian denominations disagree on exactly how a person achieves salvation, most agree on the importance of following the teachings of Jesus in the Gospels.</blockquote>'
        '<p class="zh-t"><b>這是維基對「救恩」的描述，不是名人金句。</b>意譯：雖然各宗派對人怎樣得救並不完全一致，但多數都同意遵行福音書中耶穌教導的重要。</p>' + L_SALV)

    neighbors = [
        dict(label="C02.2 基督論", sub="耶穌是誰", href="C02-2-christology.html"),
        dict(label="C02.3 聖靈論", sub="聖靈做什麼", href="C02-3-pneumatology.html"),
        dict(label="C02.9 恩典與信心", sub="恩與信的關係", href="C02-9-grace-faith.html"),
        dict(label="C02.6 末世論", sub="終局與盼望", href="C02-6-eschatology.html"),
        dict(label="C03.3 詩歌與教義對話", sub="詩怎樣說教義", href="C03-3-hymn-doctrine-dialogue.html"),
        dict(label="D03.1 福音詩歌", sub="傳福音的詩歌", href="D03-1-gospel-songs.html"),
    ]
    intro = ('<p><strong>救恩論（Soteriology）</strong>這一科問的是：「得救」是什麼意思？維基說，基督教的救恩指人藉著神的恩典、接受耶穌基督並有信心，而達到的狀態；'
             '各宗派對怎樣得救有不同看法。本科只取五樣：<b>救恩、恩典、信心、稱義、贖罪</b>。'
             '基督是誰見 C02.2，恩典與信心見 C02.9，詩與教義的關係見 C03.3。</p>')
    three = [
        ("為什麼要學", "聖詩裡有許多救贖的字眼；懂得這些字眼，才不會只唱字面。"),
        ("學完你能做什麼", "能說出五個救恩詞各是什麼意思；知道各宗派在哪裡看法不同；能指出一首詩裡的救恩主題。"),
        ("這科不做什麼", "不判斷哪個宗派的救恩論正確；不討論預定與自由意志；不取代牧者的教導。"),
    ]
    who = [("小白", "先看開場詩的第一行，想想「照我本相」是什麼意思。"),
           ("教者", "用 4.1 的兩首詩，讓學員說說詩人怎樣描述得救。"),
           ("學者", "想核對，請看第 5 段與英維基各條目。")]
    s1 = std_s1("d1", "C02.4", "救恩論", "你在這裡 · 怎樣得救", neighbors, DOORS["THEO"]["c"],
                "救恩論在信仰門的教義區：旁邊是基督論、聖靈論、恩典與信心，也連到末世論與福音詩歌。方塊都可以點。", intro, three, who)

    f2 = flow(steps4(("讀", "讀救恩詞"), ("問", "是什麼意思"), ("比", "各宗派差異"), ("唱", "詩怎樣說")), "#c2410c")
    s2 = f2 + "\n" + callout("小提醒：", "各宗派對救恩的細節看法不同。本科只列維基所述的基本意思與主要差異，不作神學裁決，也不是任何宗派的立場聲明。", "warn")

    t = tree("救恩", [
        ("神的作為", ["恩典", "贖罪"]),
        ("人的回應", ["信心", "悔改"]),
        ("結果", ["稱義", "永生的盼望"]),
    ])
    r31 = [
        ["救恩<div class=\"en-s\">Salvation</div>", "人藉神的恩典、接受耶穌並有信心而達到的狀態", "弗 2:8–9", "怎能如此；照我本相", evc(1, [L_SALV, B_EPH2])],
        ["恩典<div class=\"en-s\">Grace</div>", "神白白的恩賜", "弗 2:8–9", "怎能如此", evc(1, [L_SALV, B_EPH2])],
        ["信心<div class=\"en-s\">Faith</div>", "接受耶穌基督的信靠", "羅 10:9", "照我本相", evc(1, [L_SALV, B_ROM10])],
        ["稱義<div class=\"en-s\">Justification</div>", "罪人被算為或被宣告為神眼中的義人", "羅 3:23–24", "—", evc(1, [L_JUST, B_ROM3])],
        ["贖罪<div class=\"en-s\">Atonement</div>", "耶穌的死作為人類罪的贖價", "林前 15:3–4", "怎能如此", evc(1, [L_SALV, B_1COR15, L_ACI])],
    ]
    r32 = [
        ["救恩", "維基：人藉神的恩典、接受耶穌基督並有信心而達到的狀態；已得救的人被視為脫離罪及其後果", "弗 2:8–9", "怎能如此；照我本相", evc(1, [L_SALV, B_EPH2], "可核對")],
        ["唯獨信心", "維基：有些宗派相信救恩可單靠信心（sola fide）而得", "羅 10:9", "—", evc(1, [L_SALV, B_ROM10], "可核對")],
        ["稱義", "維基：罪人被造成或被宣告為神眼中的義人；是歷史上宗教改革時的主要分歧點", "羅 3:23–24", "—", evc(1, [L_JUST, B_ROM3], "可核對")],
        ["一致與分歧", "維基：1999 年《因信稱義聯合宣言》獲天主教、路德宗、改革宗、聖公宗、衛理宗等認同；各宗派仍有不同的強調", "—", "—", evc(1, [L_JUST], "可核對")],
        ["贖罪理論", "維基：教父、中世紀作家與現代學者提出各種贖罪理論，例如贖價說", "林前 15:3–4", "—", evc(1, [L_SALV, B_1COR15], "可核對")],
    ]
    sub32 = sub("3.2 救恩五詞（THEO 信仰概念型）",
                "<p>下表取自英維基；<b>只取最基本的意思</b>，不是完整的救恩論。</p>"
                + table(["詞", "意思（維基）", "經文例", "本站詩例", "證據 · 查證連結"], r32)
                + callout("界線：", "本表不判斷各宗派的救恩論；「詩例」只標哪一首詩有這個主題；各宗派的細節請看牧者與該宗派的教導。", "warn"),
                block_tag="科型專屬 · THEO")
    s3 = t + "\n" + table31(r31) + "\n" + sub32

    c1 = hymn_card("怎能如此", "And Can It Be That I Should Gain?", "hymn_most_0122", [
        ("詞", "Charles Wesley；1738 年，為紀念他在該年 5 月 21 日的歸信而寫（維基）"),
        ("首次出版", "維基：1739 年 John Wesley 的 Hymns and Sacred Poems，題為「Free Grace」"),
        ("主題", "維基：藉耶穌的死與復活而得的個人救恩"),
        ("曲名", "SAGINA（本站詩庫）")],
        vf("詞的寫作背景與出版") + "：見 " + L_ACI + " 與 " + L_CW,
        extra_note="Wesley 屬衛理宗；他的救恩理解與其他宗派不一定相同，本站不作裁決。")
    c2 = hymn_card("照我本相", "Just As I Am", "hymn_most_0117", [
        ("詞", "Charlotte Elliott；1835 年，首見於 Christian Remembrancer（維基）"),
        ("曲", "維基：原曲 Woodworth 為 William B. Bradbury 所作，1849 年首次出版；Thomas Hastings 後來改編配此詩"),
        ("其他曲", "維基：至少有四首曲，如 Saffron Walden、Gwylfa、Misericordia"),
        ("故事", "維基引 Brownlie：她因覺得自己無用而陷入掙扎")],
        vf("詞曲作者與寫作故事") + "：見 " + L_JAIA,
        extra_note="維基只說她「懷疑自己的屬靈生命」，本站不加推測。")
    r41 = [
        ["怎能如此（0122）", "個人得救的見證：「為什麼是我？」；Wesley 1738 年歸信", "維基：1739 年出版，題為 Free Grace", evc(1, [L_ACI])],
        ["照我本相（0117）", "不靠自己、不靠行為的邀請；最常配 Woodworth 曲", "維基：1835 年首見於 Christian Remembrancer", evc(1, [L_JAIA])],
    ]
    sub41 = sub("4.1 站內兩首：個人得救的歌", table(["聖詩", "救恩上的看點", "備註", "證據 · 查證連結"], r41))
    sub42 = sub("4.2 三個觀察重點", """<ol>
<li><strong>救恩詩常從「我」出發。</strong>《怎能如此》是 Wesley 為自己的歸信而寫（維基）。<span class="ev l1">可核對</span></li>
<li><strong>「不靠自己」是共同的主題。</strong>《照我本相》與弗 2:8–9 都強調不是出於自己；這樣把詩與經文並讀是詮釋。<span class="ev l2">詮釋</span></li>
<li><strong>各宗派的重點不同。</strong>維基說 1999 年的聯合宣言之後，多數宗派在基本上有共識，但各自保留不同的強調。<span class="ev l1">可核對</span></li>
</ol>""")
    f4 = flow(steps4(("讀", "讀詩句"), ("找", "找救恩詞"), ("問", "是誰做的"), ("比", "與經文並讀")), "#c2410c")
    s4 = f4 + "\n" + c1 + "\n" + c2 + "\n" + sub41 + "\n" + sub42

    s5 = std_s5(
        "Salvation in Christianity、Justification (theology)、And Can It Be、Just as I Am (hymn)、Charles Wesley（英維基）；弗 2:8–9、羅 3:23–24、羅 10:9、林前 15:3–4（和合本）。",
        "「不靠自己是共同主題」等教學說明；詩例與救恩概念的對應。",
        "各宗派救恩論的細節（預定、自由意志、恩典的作用）；各詩本的詩文差異；影片；教學的課時安排。",
        ['<a href="C02-2-christology.html">C02.2 基督論（站內）</a>', '<a href="C02-9-grace-faith.html">C02.9 恩典與信心（站內）</a>',
         '<a href="C03-3-hymn-doctrine-dialogue.html">C03.3 詩歌與教義對話（站內）</a>', '<a href="../prisms/prism_02_theology.html">十五看法 · 02 神學（站內）</a>',
         '<a href="../prisms/prism_01_scripture.html">十五看法 · 01 經文（站內）</a>', '<a href="../yt_library.html">聖詩影音庫（站內）</a>'],
        [wiki_li("Salvation in Christianity", "Salvation_in_Christianity", OK), wiki_li("Justification (theology)", "Justification_(theology)", OK),
         wiki_li("And Can It Be", "And_Can_It_Be_That_I_Should_Gain?", OK), wiki_li("Just as I Am (hymn)", "Just_As_I_Am_(hymn)", OK),
         wiki_li("Charles Wesley", "Charles_Wesley", OK)],
        ['<a href="https://www.youtube.com/results?search_query=Just+As+I+Am+hymn" target="_blank" rel="noopener">YouTube 搜尋：Just As I Am</a> %s <span class="pending">影片待補</span>' % OK],
        ["本科講義（PDF／投影片） %s" % ev(3, "待製作"), "救恩詞對照卡（可列印） %s" % ev(3, "待製作")],
        ["救恩 · Salvation", "恩典 · Grace", "信心 · Faith", "稱義 · Justification", "贖罪 · Atonement", "唯獨信心 · Sola fide",
         "歸信 · Conversion", "贖價說 · Ransom theory", "永生 · Eternal life", "救贖 · Redemption"],
        ["尚未有已核實的影片；請自行搜尋判斷。",
         "各宗派的救恩論差異，本站不作裁決；請向牧者或該宗派查詢。",
         '<span class="pending">待核</span> 預定與自由意志；各詩本的詩文差異。'])

    s6 = std_s6(steps4(("看", "練習 A：找救恩詞"), ("玩", "配對小遊戲"), ("說", "練習 B：討論"), ("備", "練習 C：備課")),
                ("① 練習 A：找救恩詞 · 5 分鐘 · 個人", "選一首你喜歡的詩，找出它用了哪些救恩的詞（如恩典、赦罪、救贖），寫下它們的意思。",
                 "我選的詩與救恩詞……"),
                ("② 配對小遊戲：這句話說的是什麼？", "答案取自 3.2 與維基 Salvation in Christianity、Justification、And Can It Be（第一層「可核對」）。"),
                ("③ 練習 B：小組討論 · 10 分鐘 · 小組", "「照我本相」對你而言意味著什麼？為什麼說不靠自己，反而是最好的消息？", "我們的討論記錄……"),
                ("④ 練習 C：備課 · 20 分鐘 · 教者", "設計一個 15 分鐘活動：用《照我本相》與弗 2:8–9，帶學員說說「不靠自己」。結尾說明：各宗派的細節可請教牧者。"),
                '<a href="C02-9-grace-faith.html">打開 C02.9 恩典與信心 →</a>',
                [("維基說稱義是什麼？", "罪人被造成或被宣告為神眼中的義人。"),
                 ("《怎能如此》是誰寫的？", "Charles Wesley。"),
                 ("《照我本相》是誰寫的？", "Charlotte Elliott。"),
                 ("維基說哪一年有《因信稱義聯合宣言》？", "1999 年。")],
                [("C02-9-grace-faith.html", "同門 · 下一科", "C02.9 恩典與信心", "恩與信的關係"),
                 ("D03-1-gospel-songs.html", "跨門 · 教會", "D03.1 福音詩歌", "傳福音的詩歌"),
                 ("C03-3-hymn-doctrine-dialogue.html", "同門 · 延伸", "C03.3 詩歌與教義對話", "詩怎樣說教義")] + STD_NEXT_TAIL)
    pairs = [("罪人被造成或被宣告為神眼中的義人", "稱義"), ("《怎能如此》的作者", "Charles Wesley"),
             ("《照我本相》的作者", "Charlotte Elliott"), ("維基說《因信稱義聯合宣言》是哪一年？", "1999 年"),
             ("有些宗派相信救恩可單靠信心而得，維基用拉丁文怎麼說？", "sola fide")]
    opts = ["稱義", "Charles Wesley", "Charlotte Elliott", "1999 年", "sola fide"]
    return finish(p, s1, s2, s3, s4, s5, s6, pairs, opts)
