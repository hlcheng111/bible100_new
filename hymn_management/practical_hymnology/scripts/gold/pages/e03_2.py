# -*- coding: utf-8 -*-
from pagekit import *

FILE = "E03-2-relationships.html"

L_IR = W("英維基 Interpersonal relationship", "Interpersonal_relationship")
L_FRIEND = W("英維基 Friendship", "Friendship")
L_KOIN = W("英維基 Koinonia", "Koinonia")
L_WAF = W("英維基 What a Friend We Have in Jesus", "What_a_Friend_We_Have_in_Jesus")
L_SCRIVEN = W("英維基 Joseph M. Scriven", "Joseph_M._Scriven")
L_FAW = W("英維基 John Fawcett (theologian)", "John_Fawcett_(theologian)")
L_DUNK = W("英維基 William Arthur Dunkerley", "William_Arthur_Dunkerley")
B_JN13 = bib("約 13:34", "John 13:34")
B_PR17 = bib("箴 17:17", "Proverbs 17:17")
B_EPH4 = bib("弗 4:32", "Ephesians 4:32")
B_ACTS2 = bib("徒 2:42", "Acts 2:42")
SAFETY = ("金級（AI 起草・自動檢查通過・未經人審）。<b>本科只談詩歌與人際關係的學習，不是輔導、醫療或危機處理的建議。</b>"
          "如果你或身邊的人正受到傷害或處於危險之中，請立刻聯絡牧者、醫生或當地專業人員與緊急服務；本站不列任何熱線，以免錯漏。")


def build():
    p = dict(code="E03.2", door="LIFE", zh="人際關係", en="Relationships", type_label="LIFE 人生牧養型",
             lens_badge="看法 12 牧養 · 01 經文 · 09 教會", route_badge="站內路線：人生議題（待編號）")
    p["lead"] = ("人生裡有很多關係：朋友、弟兄姊妹、同工。聖詩裡常唱到「朋友」和「團契」。這一科只用三首詩，加上維基對人際關係、友誼、團契的描述，"
                 "幫你開始想：我們怎樣用詩歌談關係？這不是輔導課，也不是醫療或危機建議。")
    hook = "我們唱「耶穌恩友」的時候，維基說 Scriven 1855 年寫這首詩，是為了安慰在愛爾蘭的母親，他自己當時在加拿大。"
    p["opening"] = opening(
        hook,
        '<blockquote>What a friend we have in Jesus,<br>All our sins and griefs to bear!</blockquote>'
        '<p class="zh-t">Joseph M. Scriven 的詞（1855；公有領域）第一節首兩行。站內詩頁題為「耶穌恩友」。</p>',
        '<p style="margin:0 0 6px">%s <a href="https://www.youtube.com/results?search_query=What+a+Friend+We+Have+in+Jesus" target="_blank" rel="noopener">到 YouTube 搜尋這首詩</a></p>'
        '<p class="zh-t"><span class="pending">影片待補</span>本站尚未挑選可核對的演唱版本；請搜尋後自行判斷。</p>' % med("YouTube", "https://www.youtube.com/results?search_query=What+a+Friend+We+Have+in+Jesus"),
        '<blockquote>朋友乃時常親愛，弟兄為患難而生。<br>—— 箴 17:17（和合本）</blockquote>' + B_PR17
        + '<p class="zh-t">這節經文談朋友與弟兄；它與詩的連結是應用，不是原意。<span class="ev l2">詮釋</span></p>',
        '<span class="pending">名人引文待補</span>'
        '<blockquote>Relations vary in degrees of intimacy, self-disclosure, duration, reciprocity, and power distribution.</blockquote>'
        '<p class="zh-t"><b>這是維基對「人際關係」的描述，不是名人金句。</b>意譯：關係在親密度、自我表露、時間長短、互惠與權力分配上各不相同。</p>' + L_IR)

    neighbors = [
        dict(label="E03.1 人生價值與課題", sub="先看人生的大問題", href="E03-1-life-values-life-issues.html"),
        dict(label="E03.3 婚姻與家庭", sub="最近的一群人", href="E03-3-marriage-family.html"),
        dict(label="E03.7 情緒與壓力", sub="關係裡的心情", href="E03-7-emotion-stress.html"),
        dict(label="E03.8 饒恕與感恩", sub="關係裡的修復", href="E03-8-forgiveness-gratitude.html"),
        dict(label="E03.11 心理健康", sub="牧養與專業界線", href="E03-11-mental-health-pastoral-care.html"),
        dict(label="D01.5 會眾參與", sub="一起唱", href="D01-5-congregational-participation.html"),
    ]
    intro = ('<p><strong>人際關係（Relationships）</strong>這一科問的是：聖詩怎樣談關係？維基說人際關係是兩個或以上的人之間的社會連結，'
             '內容包括家庭、友誼、愛、婚姻、工作、鄰舍、互助等；基督教的「團契」（koinonia）則是基督徒彼此之間、以及與基督之間的連結。'
             '本科取三首詩作例子。<b>這不是輔導課，也不是醫療或危機建議。</b></p>')
    three = [
        ("為什麼要學", "詩歌常談朋友與團契；知道它們的來歷，才知道怎樣用得合宜。"),
        ("學完你能做什麼", "能說出人際關係與團契的描述；能指出三首詩的作者與來歷；知道哪些問題要找牧者或專業人員。"),
        ("這科不做什麼", "不做輔導，也不提供醫療或危機建議；不評論任何人的關係；不列熱線。"),
    ]
    who = [("小白", "先看開場《耶穌恩友》，再看 3.2 的五個詞。"),
           ("教者", "用 4.1 的三首詩，問學員：這首詩怎樣說朋友或團契？"),
           ("學者", "想核對，請看第 5 段與英維基各條目。")]
    s1 = std_s1("e3", "E03.2", "人際關係", "你在這裡 · 詩歌與朋友、團契", neighbors, DOORS["LIFE"]["c"],
                "人際關係在人生門的牧養一側：旁邊是人生價值、婚姻家庭與饒恕感恩。方塊都可以點。", intro, three, who, note=SAFETY)

    f2 = flow(steps4(("看關係", "朋友、團契"), ("看詩", "詩怎樣說"), ("看經文", "彼此相愛"), ("看界線", "何時找人")), "#0f766e")
    s2 = f2 + "\n" + callout("小提醒：", "本頁不是輔導、醫療或危機建議。遇到傷害、虐待、危機，請立刻聯絡牧者、醫生或當地專業人員與緊急服務；本站不列熱線。", "warn")

    t = tree("人際關係", [
        ("朋友", ["友誼", "耶穌恩友"]),
        ("團契", ["彼此連結", "萬方團契"]),
        ("同心", ["聖徒相交", "福哉主愛聖徒"]),
    ])
    r31 = [
        ["人際關係<div class=\"en-s\">Interpersonal relationship</div>", "兩人或以上之間的社會連結", "—", "—", evc(1, [L_IR])],
        ["友誼<div class=\"en-s\">Friendship</div>", "人與人之間互相關愛的關係", "箴 17:17", "耶穌恩友", evc(1, [L_FRIEND, B_PR17, L_WAF])],
        ["團契<div class=\"en-s\">Koinonia</div>", "基督徒彼此之間、與基督之間的連結", "徒 2:42", "萬方團契", evc(1, [L_KOIN, B_ACTS2, L_DUNK])],
        ["彼此相愛<div class=\"en-s\">Love one another</div>", "耶穌給門徒的新命令", "約 13:34", "福哉主愛聖徒", evc(1, [B_JN13, L_FAW])],
        ["彼此饒恕<div class=\"en-s\">Forgive one another</div>", "和合本：彼此饒恕，正如神在基督裡饒恕了你們", "弗 4:32", "—", evc(1, [B_EPH4])],
    ]
    r32 = [
        ["人際關係<div class=\"en-s\">Interpersonal relationship</div>", "維基：兩個或以上的人之間的社會連結；主題包括家庭、友誼、愛、婚姻、工作、鄰舍、互助", "—", "—", evc(1, [L_IR], "可核對")],
        ["友誼<div class=\"en-s\">Friendship</div>", "維基：人與人之間互相關愛的關係，比「相識」或「同事」更強", "箴 17:17", "耶穌恩友", evc(1, [L_FRIEND, B_PR17], "可核對")],
        ["團契<div class=\"en-s\">Koinonia</div>", "維基：基督徒彼此之間、以及與基督之間的連結；源自希臘文 κοινωνία，意思包括交通、同分享", "徒 2:42", "萬方團契", evc(1, [L_KOIN, B_ACTS2], "可核對")],
        ["詩的來歷<div class=\"en-s\">Origin of a hymn</div>", "維基：《耶穌恩友》是 Scriven 1855 年為安慰母親而寫，起初匿名發表，1880 年代才獲署名", "—", "耶穌恩友", evc(1, [L_WAF, L_SCRIVEN], "可核對")],
        ["團契詩<div class=\"en-s\">Fellowship hymns</div>", "維基：Dunkerley（筆名 John Oxenham）1908 年寫《萬方團契》，收入 336 本詩集", "—", "萬方團契", evc(1, [L_DUNK], "可核對")],
    ]
    sub32 = sub("3.2 人際關係五詞（LIFE 人生牧養型）",
                "<p>下表取自英維基與和合本；<b>只是學習上的整理，不是輔導。</b></p>"
                + table(["詞", "意思（維基）", "經文例", "本站詩例", "證據 · 查證連結"], r32)
                + callout("界線：", "遇到傷害、虐待或危機，請找牧者、醫生或專業人員與緊急服務；本站不列熱線，也不提供輔導。", "warn"),
                block_tag="科型專屬 · LIFE")
    s3 = t + "\n" + table31(r31) + "\n" + sub32

    c1 = hymn_card("耶穌恩友", "What a Friend We Have in Jesus", "hymn_most_0138", [
        ("詞", "Joseph M. Scriven；1855 年（維基）"), ("曲", "Charles Crozat Converse；1868 年（維基）"),
        ("來歷", "維基：為安慰在愛爾蘭的母親而寫；起初匿名，1880 年代才獲署名"), ("特色", "維基：有多種語言與版本；曾被批評為偏感性，但仍受歡迎")],
        vf("1855、1868、母親") + "：見 " + L_WAF + " " + L_SCRIVEN,
        extra_note="詩的來歷以維基為準；詩中「朋友」的神學意思屬詮釋，本站不作定論。")
    c2 = hymn_card("福哉主愛聖徒", "Blest Be the Tie That Binds", "hymn_most_0063", [
        ("詞", "John Fawcett（維基：1739–1817，浸信會牧者與詩人）"), ("曲", "DENNIS（站內詩頁）"),
        ("來歷", "維基：1772 年他本打算接受倫敦的邀請，最後一刻留在原來的教會；為紀念此事，1782 年寫了這首詩"), ("特色", "維基：他最著名的詩")],
        vf("Fawcett、1782") + "：見 " + L_FAW,
        extra_note="詩的背景是維基的敘述；本站未另核對原始史料。")
    c3 = hymn_card("萬方團契", "In Christ There Is No East or West", "hymn_most_0066", [
        ("詞", "John Oxenham（筆名；本名 William Arthur Dunkerley，維基）"), ("曲", "MC KEE（站內詩頁）"),
        ("年份", "維基：1908 年寫成"), ("流傳", "維基：收入 336 本不同宗派的詩集，包括聖公會與天主教")],
        vf("Dunkerley、1908、336 本詩集") + "：見 " + L_DUNK,
        extra_note="詩詞全文不在本頁；詩中的主題屬詮釋，本站未另核對。")
    r41 = [
        ["耶穌恩友（0138）", "一首寫給母親的安慰詩，後來成為廣為人唱的詩", "英維基 What a Friend…", evc(1, [L_WAF, L_SCRIVEN])],
        ["福哉主愛聖徒（0063）", "一位牧者留下來之後寫的詩", "英維基 John Fawcett", evc(1, [L_FAW])],
        ["萬方團契（0066）", "一位用筆名寫詩的作者與多宗派詩集", "英維基 William Arthur Dunkerley", evc(1, [L_DUNK])],
    ]
    sub41 = sub("4.1 站內三首：三種「關係」的詩", table(["聖詩", "關係上的看點", "備註", "證據 · 查證連結"], r41))
    sub42 = sub("4.2 三個觀察重點", """<ol>
<li><strong>詩歌常從真實的關係寫出來。</strong>維基說《耶穌恩友》是為安慰母親而寫。<span class="ev l1">可核對</span></li>
<li><strong>團契不只是「很熟」。</strong>維基說 koinonia 是基督徒彼此之間，也是與基督之間的連結。<span class="ev l1">可核對</span></li>
<li><strong>詩歌可以陪伴，但不是輔導。</strong>遇到傷害或危機，請找牧者與專業人員。<span class="ev l2">詮釋</span></li>
</ol>""")
    f4 = flow(steps4(("看詩的來歷", "維基與詩頁"), ("看關係", "朋友、團契"), ("看經文", "彼此相愛"), ("看界線", "何時找人")), "#0f766e")
    s4 = f4 + "\n" + c1 + "\n" + c2 + "\n" + c3 + "\n" + sub41 + "\n" + sub42

    s5 = std_s5(
        "Interpersonal relationship、Friendship、Koinonia、What a Friend We Have in Jesus、Joseph M. Scriven、John Fawcett (theologian)、William Arthur Dunkerley（英維基）；箴 17:17、約 13:34、弗 4:32、徒 2:42（和合本）。",
        "「詩歌可以陪伴，但不是輔導」「詩的來歷與關係」等教學提醒。",
        "輔導方法；家庭與婚姻關係（見 E03.3）；衝突與修復（見 E03.8）；心理健康（見 E03.11）；熱線與專業轉介；影片。",
        ['<a href="E03-3-marriage-family.html">E03.3 婚姻與家庭（站內）</a>', '<a href="E03-8-forgiveness-gratitude.html">E03.8 饒恕與感恩（站內）</a>',
         '<a href="E03-11-mental-health-pastoral-care.html">E03.11 心理健康（站內）</a>', '<a href="../prisms/prism_12_pastoral.html">十五看法 · 12 牧養（站內）</a>',
         '<a href="../prisms/prism_01_scripture.html">十五看法 · 01 經文（站內）</a>', '<a href="../yt_library.html">聖詩影音庫（站內）</a>'],
        [wiki_li("Interpersonal relationship", "Interpersonal_relationship", OK), wiki_li("Friendship", "Friendship", OK),
         wiki_li("Koinonia", "Koinonia", OK), wiki_li("What a Friend We Have in Jesus", "What_a_Friend_We_Have_in_Jesus", OK),
         wiki_li("Joseph M. Scriven", "Joseph_M._Scriven", OK), wiki_li("John Fawcett (theologian)", "John_Fawcett_(theologian)", OK),
         wiki_li("William Arthur Dunkerley", "William_Arthur_Dunkerley", OK)],
        ['<span class="pending">影片待補</span> 本科尚未挑選影片'],
        ["本科講義（PDF／投影片） %s" % ev(3, "待製作"), "三首詩來歷對照表（可列印） %s" % ev(3, "待製作")],
        ["人際關係 · Relationship", "友誼 · Friendship", "團契 · Koinonia", "互惠 · Reciprocity", "親密 · Intimacy",
         "彼此相愛 · Love one another", "聖徒相交 · Communion of saints", "牧養 · Pastoral care", "界線 · Boundary", "陪伴 · Accompaniment"],
        ["本頁不是輔導、醫療或危機建議；不列熱線。",
         "詩的神學意思屬詮釋，不是定論。",
         '<span class="pending">待核</span> 中文詩本的編號與譯者；各詩的原始史料。'])

    s6 = std_s6(steps4(("看", "練習 A：看關係"), ("玩", "配對小遊戲"), ("說", "練習 B：討論"), ("備", "練習 C：備課")),
                ("① 練習 A：看關係 · 5 分鐘 · 個人", "選一首你最熟的詩，寫下：它說的是朋友、團契，還是別的？詩的來歷你知道嗎？去查一下。",
                 "我的選擇與來歷……"),
                ("② 配對小遊戲：這句話說的是什麼？", "答案取自 3.2 與維基 Interpersonal relationship、Koinonia、What a Friend We Have in Jesus（第一層「可核對」）。"),
                ("③ 練習 B：小組討論 · 10 分鐘 · 小組", "你們小組怎樣用詩歌彼此關心？有沒有哪些事其實應該找牧者或專業人員？", "我們的討論記錄……"),
                ("④ 練習 C：備課 · 20 分鐘 · 教者", "設計一個 15 分鐘活動：讀三首詩的來歷，再問學員：這首詩怎樣說關係？結尾提醒：這不是輔導，遇到危機請找專業人員。"),
                '<a href="E03-3-marriage-family.html">打開 E03.3 婚姻與家庭 →</a>',
                [("維基說《耶穌恩友》是為誰而寫？", "為安慰母親。"),
                 ("團契的希臘文是？", "κοινωνία（koinonia）。"),
                 ("《萬方團契》維基說哪一年寫成？", "1908 年。"),
                 ("本頁是輔導建議嗎？", "不是。")],
                [("E03-3-marriage-family.html", "同門 · 下一科", "E03.3 婚姻與家庭", "最近的一群人"),
                 ("E03-8-forgiveness-gratitude.html", "同門 · 延伸", "E03.8 饒恕與感恩", "關係裡的修復"),
                 ("E03-11-mental-health-pastoral-care.html", "同門 · 界線", "E03.11 心理健康", "牧養與專業界線")] + STD_NEXT_TAIL)
    pairs = [("《耶穌恩友》的詞作者是誰？", "Scriven"), ("基督徒彼此之間、與基督之間的連結，希臘文叫什麼？", "團契"),
             ("維基說《萬方團契》收入多少本詩集？", "336 本"), ("《福哉主愛聖徒》的詞作者是誰？", "Fawcett"),
             ("遇到傷害或危機，本頁建議找誰？", "牧者與專業人員")]
    opts = ["Scriven", "團契", "336 本", "Fawcett", "牧者與專業人員"]
    return finish(p, s1, s2, s3, s4, s5, s6, pairs, opts)
