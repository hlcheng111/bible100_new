# -*- coding: utf-8 -*-
from pagekit import *

FILE = "D01-6-hymns-preaching.html"

L_SERMON = W("英維基 Sermon", "Sermon")
L_HOMI = W("英維基 Homiletics", "Homiletics")
L_LATH = W("英維基 Mary Artemisia Lathbury", "Mary_Artemisia_Lathbury")
L_HOW = W("英維基 William Walsham How", "William_Walsham_How")
L_CWORSHIP = W("英維基 Christian worship", "Christian_worship")
B_NEH8 = bib("尼 8:8", "Nehemiah 8:8")
B_2TIM2 = bib("提後 2:15", "2 Timothy 2:15")
B_PS119 = bib("詩 119:105", "Psalm 119:105")


def build():
    p = dict(code="D01.6", door="WORSHIP", zh="詩歌與講道", en="Hymns & Preaching", type_label="WORSHIP 教會禮儀型",
             lens_badge="看法 08 禮儀 · 01 經文", route_badge="站內路線：主日崇拜（待編號）")
    p["lead"] = ("一堂崇拜裡，講道與詩歌常常一起走：詩歌預備心，講道講明，再用詩歌回應。這一科只講五樣：講道、講道學、經文、詩歌的位置、與講題相配；"
                 "再用站內兩首詩，看看詩歌怎樣與神的話連在一起。")
    hook = "我們唱「求主擘生命餅，供我需要」的時候，唱的是 Mary Lathbury 的詩；維基說她被稱為「Chautauqua 的桂冠詩人與聖徒」。"
    p["opening"] = opening(
        hook,
        '<blockquote>Break Thou the bread of life</blockquote>'
        '<p class="zh-t">Mary A. Lathbury 詩的首句（公有領域）。站內詩頁題為「求主擘生命餅，供我需要」。</p>',
        '<p style="margin:0 0 6px">%s</p>'
        '<p class="zh-t"><span class="pending">影片待補</span> 本科暫無已核實的影片；請按上方連結在 YouTube 搜尋，聽聽這首詩。</p>'
        % med("YouTube 搜尋", "https://www.youtube.com/results?search_query=Break+Thou+the+Bread+of+Life+hymn"),
        '<blockquote>他們清清楚楚地念神的律法書，講明意思，使百姓明白所念的。<br>—— 尼 8:8（和合本）</blockquote>' + B_NEH8,
        '<span class="pending">名人引文待補</span>'
        '<blockquote>Homiletics is the application of the general principles of rhetoric to the specific art of public preaching.</blockquote>'
        '<p class="zh-t"><b>這是維基對「講道學」的描述，不是名人金句。</b>意譯：講道學是把修辭的一般原則，應用在公開講道的特定藝術上。</p>' + L_HOMI)

    neighbors = [
        dict(label="D01.1 崇拜程序與禮儀", sub="一堂崇拜的次序", href="D01-1-order-of-worship-liturgy.html"),
        dict(label="D01.2 崇拜神學", sub="為何敬拜", href="D01-2-theology-of-worship.html"),
        dict(label="D01.3 詩歌選擇", sub="崇拜裡怎樣選", href="D01-3-song-selection.html"),
        dict(label="D01.8 詩歌與禱告", sub="崇拜裡的配合", href="D01-8-hymns-prayer.html"),
        dict(label="C01.5 聖經釋義", sub="怎樣讀懂經文", href="C01-5-exegesis.html"),
        dict(label="D01.7 詩歌與聖禮", sub="洗禮與聖餐", href="D01-7-hymns-sacraments.html"),
    ]
    intro = ('<p><strong>詩歌與講道（Hymns &amp; Preaching）</strong>這一科問的是：詩歌在講道的前後可以做什麼？維基說講道通常包括經文講解、勸勉與實際應用；'
             '講道學則是研究講道的構思、組織與傳遞。本科只取五樣：<b>講道、講道學、經文、詩歌的位置、與講題相配</b>。'
             '崇拜的次序見 D01.1，選歌見 D01.3，怎樣讀懂經文見 C01.5。</p>')
    three = [
        ("為什麼要學", "選詩時如果不知道講道的主題，詩與講道可能各說各話。"),
        ("學完你能做什麼", "能說出講道與講道學的基本意思；能為一個講題選出一首相配的詩；知道詩歌可放在崇拜的哪個位置。"),
        ("這科不做什麼", "不教怎樣預備講章；不評論哪位講員；不取代牧者對崇拜的安排。"),
    ]
    who = [("小白", "先看開場詩的第一行，想想「生命的餅」是什麼意思。"),
           ("教者", "用 4.1 的兩首詩，讓學員說說「這首詩適合什麼講題」。"),
           ("學者", "想核對，請看第 5 段與英維基各條目。")]
    s1 = std_s1("d1", "D01.6", "詩歌與講道", "你在這裡 · 詩與道相連", neighbors, DOORS["WORSHIP"]["c"],
                "詩歌與講道在教會門的主日崇拜區：旁邊是程序、崇拜神學、選歌與禱告，也連到釋經與聖禮。方塊都可以點。", intro, three, who)

    f2 = flow(steps4(("問", "講題是什麼"), ("找", "找相配的詩"), ("放", "放在哪裡"), ("唱", "一起唱")), "#c2410c")
    s2 = f2 + "\n" + callout("小提醒：", "詩歌放在講道前還是後，各教會的習慣不同。本科只說可以怎樣想，不是規定；請以牧者與教會的安排為準。", "warn")

    t = tree("詩歌與講道", [
        ("講道", ["經文講解", "勸勉", "應用"]),
        ("詩歌", ["預備心", "回應"]),
        ("相配", ["講題", "經文"]),
    ])
    r31 = [
        ["講道<div class=\"en-s\">Sermon</div>", "牧者向會眾的宗教演講；通常包括講解、勸勉與應用", "尼 8:8", "—", evc(1, [L_SERMON, B_NEH8])],
        ["講道學<div class=\"en-s\">Homiletics</div>", "把修辭原則應用在公開講道上的學問", "提後 2:15", "—", evc(1, [L_HOMI, B_2TIM2])],
        ["經文<div class=\"en-s\">Scripture</div>", "講道的根據", "詩 119:105", "求主擘生命餅，供我需要", evc(2, [B_PS119], "詮釋")],
        ["詩歌的位置<div class=\"en-s\">Placement</div>", "詩歌在講道前後的作用", "—", "—", evc(2, [L_CWORSHIP], "詮釋")],
        ["與講題相配<div class=\"en-s\">Matching</div>", "詩歌與講題的主題呼應", "—", "圣道化身", evc(2, [L_HOW], "詮釋")],
    ]
    r32 = [
        ["講道", "維基：宗教演說，多由牧者講；通常包括講解、勸勉與實際應用", "尼 8:8", "—", evc(1, [L_SERMON, B_NEH8], "可核對")],
        ["講道學", "維基：把一般修辭原則應用在公開講道的特定藝術；研究講章的構思、組織與傳遞", "提後 2:15", "—", evc(1, [L_HOMI, B_2TIM2], "可核對")],
        ["聖經中的講道", "維基：有些人視耶穌的登山寶訓與彼得在五旬節後的講論為講道", "—", "—", evc(1, [L_SERMON], "可核對")],
        ["兩種講道", "維基（講道學條）：福音性講道對外人，牧養性講道對已入門的人", "—", "—", evc(1, [L_HOMI], "可核對")],
        ["詩歌與講道", "本站的教學說明：詩歌可以預備心或回應講道，但如何安排由教會決定", "—", "求主擘生命餅，供我需要", evc(2, [L_CWORSHIP], "詮釋")],
    ]
    sub32 = sub("3.2 詩歌與講道五詞（WORSHIP 教會禮儀型）",
                "<p>下表前四行取自英維基；<b>只取最基本的意思</b>，不是完整的講道學。</p>"
                + table(["詞", "意思（維基）", "經文例", "本站詩例", "證據 · 查證連結"], r32)
                + callout("界線：", "本表不教怎樣講道，也不評論各教會的安排；第 5 行是本站的教學說明（第二層詮釋）。", "warn"),
                block_tag="科型專屬 · WORSHIP")
    s3 = t + "\n" + table31(r31) + "\n" + sub32

    c1 = hymn_card("求主擘生命餅，供我需要", "Break Thou the Bread of Life", "hymn_most_0130", [
        ("詞", "Mary Artemisia Lathbury（1841–1913），美國詩人（維基）"),
        ("身份", "維基：被稱為「Chautauqua 的桂冠詩人與聖徒」；曾任衛理宗主日學材料總編輯"),
        ("曲名", "TIM YOUNG（本站詩庫）"),
        ("狀態", "維基列出她的聖詩包括這一首；詩的詳細背景本科暫缺")],
        vf("作者的生平") + "：見 " + L_LATH,
        extra_note="這首詩與講道的關係（常在講道前後唱）是教會慣例，不是維基所述；本站不作斷言。")
    c2 = hymn_card("圣道化身", "O Word of God Incarnate", "hymn_most_0129", [
        ("詞", "William Walsham How（本站詩庫）"),
        ("身份", "維基：英國聖公會主教；Wakefield 的首任主教；以 For All the Saints 等聖詩著名"),
        ("曲名", "MUNICH（本站詩庫）"),
        ("狀態", "本科暫無該詩專屬的可核對條目")],
        vf("作者的身份") + "：見 " + L_HOW + "；<span class=\"ev l3\">待查證</span> 詩的來源與主題。",
        extra_note="這首詩以聖經（神的道）為主題，這是本站詩庫的說明，維基的 How 條目沒有詳述，故為待查證。")
    r41 = [
        ["求主擘生命餅，供我需要（0130）", "求主「擘開」生命的餅；與聽道、讀經的主題相近（詮釋）", "作者有維基條目；詩本身待查", evc(2, [L_LATH], "詮釋")],
        ["圣道化身（0129）", "以神的道為主題（本站詩庫）", "作者有維基條目；詩本身待查", evc(3, [], "待查證")],
    ]
    sub41 = sub("4.1 站內兩首：與神的話相連的詩", table(["聖詩", "與講道的關係", "備註", "證據 · 查證連結"], r41))
    sub42 = sub("4.2 三個觀察重點", """<ol>
<li><strong>講道是「講明」。</strong>尼 8:8 說祭司講明意思，使百姓明白；這與維基所說的講解、勸勉與應用相近。<span class="ev l2">詮釋</span></li>
<li><strong>詩歌可以預備心，也可以回應。</strong>這是教學說明，不是維基的記載。<span class="ev l2">詮釋</span></li>
<li><strong>詩與講題要相配。</strong>講「神的話」就選以神的話為主題的詩，是常見的做法；是否適合，由牧者決定。<span class="ev l2">詮釋</span></li>
</ol>""")
    f4 = flow(steps4(("問", "講題是什麼"), ("找", "找相配的詩"), ("放", "放在哪裡"), ("唱", "一起唱")), "#c2410c")
    s4 = f4 + "\n" + c1 + "\n" + c2 + "\n" + sub41 + "\n" + sub42

    s5 = std_s5(
        "Sermon、Homiletics、Mary Artemisia Lathbury、William Walsham How、Christian worship（英維基）；尼 8:8、提後 2:15、詩 119:105（和合本）。",
        "「詩歌可預備心也可回應」「詩與講題相配」等教學說明；兩首詩與講道的關係。",
        "各教會詩歌在崇拜中的位置；兩首詩的寫作背景；各詩本的詩文差異；影片；教學的課時安排。",
        ['<a href="D01-1-order-of-worship-liturgy.html">D01.1 崇拜程序與禮儀（站內）</a>', '<a href="D01-3-song-selection.html">D01.3 詩歌選擇（站內）</a>',
         '<a href="C01-5-exegesis.html">C01.5 聖經釋義（站內）</a>', '<a href="../prisms/prism_08_liturgy.html">十五看法 · 08 禮儀（站內）</a>',
         '<a href="../prisms/prism_01_scripture.html">十五看法 · 01 經文（站內）</a>', '<a href="../yt_library.html">聖詩影音庫（站內）</a>'],
        [wiki_li("Sermon", "Sermon", OK), wiki_li("Homiletics", "Homiletics", OK),
         wiki_li("Mary Artemisia Lathbury", "Mary_Artemisia_Lathbury", OK), wiki_li("William Walsham How", "William_Walsham_How", OK),
         wiki_li("Christian worship", "Christian_worship", OK)],
        ['<a href="https://www.youtube.com/results?search_query=Break+Thou+the+Bread+of+Life+hymn" target="_blank" rel="noopener">YouTube 搜尋：Break Thou the Bread of Life</a> %s <span class="pending">影片待補</span>' % OK],
        ["本科講義（PDF／投影片） %s" % ev(3, "待製作"), "選詩配講題練習卡（可列印） %s" % ev(3, "待製作")],
        ["講道 · Sermon", "講道學 · Homiletics", "講章 · Homily", "經文 · Scripture", "登山寶訓 · Sermon on the Mount", "福音性講道 · Missionary sermon",
         "牧養性講道 · Ministerial sermon", "崇拜程序 · Order of worship", "回應詩 · Response hymn", "講台 · Pulpit"],
        ["尚未有已核實的影片；請自行搜尋判斷。",
         "各教會詩歌在崇拜中的安排，本站不規定；請以牧者為準。",
         '<span class="pending">待核</span> 兩首詩的寫作背景；與講道的關係。'])

    s6 = std_s6(steps4(("看", "練習 A：問講題"), ("玩", "配對小遊戲"), ("說", "練習 B：討論"), ("備", "練習 C：備課")),
                ("① 練習 A：問講題 · 5 分鐘 · 個人", "選一個你熟悉的講題或經文，列出三首可能相配的詩，寫下為什麼相配。",
                 "我選的講題與三首詩……"),
                ("② 配對小遊戲：這句話說的是什麼？", "答案取自 3.2 與維基 Sermon、Homiletics（第一層「可核對」）。"),
                ("③ 練習 B：小組討論 · 10 分鐘 · 小組", "詩歌放在講道之前，與放在講道之後，有什麼不同的作用？", "我們的討論記錄……"),
                ("④ 練習 C：備課 · 20 分鐘 · 教者", "設計一個 15 分鐘活動：用《求主擘生命餅，供我需要》與尼 8:8，帶學員說說「聽道」。結尾說明：各教會的安排請以牧者為準。"),
                '<a href="D01-7-hymns-sacraments.html">打開 D01.7 詩歌與聖禮 →</a>',
                [("講道學是什麼？", "把修辭的一般原則應用在公開講道上的學問。"),
                 ("維基說講道通常包括哪三樣？", "講解、勸勉與應用。"),
                 ("《求主擘生命餅，供我需要》的作詞者是誰？", "Mary Lathbury。"),
                 ("維基說 William Walsham How 是什麼身份？", "英國聖公會主教。")],
                [("D01-7-hymns-sacraments.html", "同門 · 下一科", "D01.7 詩歌與聖禮", "洗禮與聖餐"),
                 ("C01-5-exegesis.html", "跨門 · 信仰", "C01.5 聖經釋義", "怎樣讀懂經文"),
                 ("D01-3-song-selection.html", "同門 · 延伸", "D01.3 詩歌選擇", "崇拜裡怎樣選")] + STD_NEXT_TAIL)
    pairs = [("把修辭原則應用在公開講道上的學問", "講道學"), ("《求主擘生命餅，供我需要》的作詞者", "Mary Lathbury"),
             ("維基說 William Walsham How 的身份", "聖公會主教"), ("維基說講道通常包括講解、勸勉與什麼？", "應用"),
             ("尼 8:8 說祭司對百姓做了什麼？", "講明意思")]
    opts = ["講道學", "Mary Lathbury", "聖公會主教", "應用", "講明意思"]
    return finish(p, s1, s2, s3, s4, s5, s6, pairs, opts)
