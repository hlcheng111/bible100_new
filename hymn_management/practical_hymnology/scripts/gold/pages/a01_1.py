# -*- coding: utf-8 -*-
from pagekit import *

FILE = "A01-1-score-reading.html"

L_STAFF = W("英維基 Staff (music)", "Staff_(music)")
L_CLEF = W("英維基 Clef", "Clef")
L_TIME = W("英維基 Time signature", "Time_signature")
L_KEY = W("英維基 Key signature", "Key_signature")
L_FERM = W("英維基 Fermata", "Fermata")
L_SILENT = W("英維基 Silent Night", "Silent_Night")
L_OLD = W("英維基 Old Hundredth", "Old_Hundredth")
L_SNARCH = web("Stille Nacht 官網：樂譜與手稿說明（德文）", "https://www.stillenacht.at/text-und-musik")
B_PS33 = bib("詩 33:3", "Psalm 33:3")


def build():
    p = dict(code="A01.1", door="MUSIC", zh="讀譜", en="Score Reading", type_label="MUSIC 音樂技術型",
             lens_badge="看法 04 音樂 · 05 曲調", route_badge="站內路線：音樂技術（待編號）")
    p["lead"] = ("譜是詩本上那幾條橫線和小圓點。你不需要懂全部，先學會四件事：五線、譜號、調號、拍號。"
                 "學會它們，你就能知道一首詩「從哪個音開始、走得多快、哪裡該停」。這一科不要求你會唱準，只幫你看懂譜面上的路標。")
    hook = "我們唱「平安夜」的時候，譜上寫著 6/8、D 大調——原來這首詩的第一版就是這樣寫的。"
    p["opening"] = opening(
        hook,
        '<blockquote>Silent night, holy night!<br>All is calm, all is bright.</blockquote>'
        '<p class="zh-t">英文常用譯本（John Freeman Young，1859 年；公有領域）的開頭兩句。站內詩頁題為「平安夜，聖善夜，真寧靜」。</p>',
        '<p style="margin:0 0 6px">%s %s Stille Nacht 原版（1818 年 Oberndorf 版，6 節）；<b>演唱者為 Rafael Fingerlos 等</b></p>'
        '<p class="zh-t">這個版本是「原版」——兩個獨唱聲、吉他伴奏。慢一點、輕一點。你覺得它和你聽慣的《平安夜》哪裡不同？</p>'
        '<div class="player" data-player></div>' % (yt_btn("t_nYQzY9Ans"), med("YouTube", yt_url("t_nYQzY9Ans"))),
        '<blockquote>應當向他唱新歌，彈得巧妙，聲音洪亮。<br>—— 詩 33:3（和合本）</blockquote>' + B_PS33,
        '<span class="pending">名人引文待補</span>'
        '<blockquote>The musical staff is analogous to a mathematical graph of pitch with respect to time.</blockquote>'
        '<p class="zh-t"><b>這是維基對五線譜的描述，不是某位名人的話。</b>意譯：五線譜就像一張以時間為橫軸、音高為縱軸的圖。</p>' + L_STAFF)

    neighbors = [
        dict(label="A01.2 音樂理論", sub="譜背後的規則", href="A01-2-music-theory.html"),
        dict(label="A01.3 節奏", sub="拍子與時值", href="A01-3-rhythm.html"),
        dict(label="A01.5 和聲", sub="多聲部怎麼疊", href="A01-5-harmony.html"),
        dict(label="A02.2 合唱", sub="四部譜怎麼分", href="A02-2-choral-singing.html"),
        dict(label="D01.4 領詩", sub="帶人唱，先看懂譜", href="D01-4-song-leading.html"),
        dict(label="A04 編曲伴奏", sub="把譜改成伴奏", href="A04-arranging-accompaniment.html"),
    ]
    intro = ('<p><strong>讀譜（Score Reading）</strong>是看懂記譜符號的能力。本科只講聖詩本最常用的四樣：<strong>五線、譜號、調號、拍號</strong>，'
             '再加一個常見的記號：<strong>延長記號</strong>。維基說，拍號緊接在調號之後（沒有調號時接在譜號之後），所以讀的順序是：譜號 → 調號 → 拍號。</p>')
    three = [
        ("為什麼要學", "詩本上的譜是會眾唱詩的共同語言。看得懂譜面的路標，就不再靠「跟著別人唱」。"),
        ("學完你能做什麼", "能指出一首詩的譜號、調號、拍號；知道延長記號代表什麼；能說出自己手上這個版本和別的版本的不同。"),
        ("這科不做什麼", "不教視唱技巧（要靠練習）；不教樂理細節（見 A01.2）；不評誰唱得準不準。"),
    ]
    who = [("小白", "先看第 2 段的五線圖，再聽開場的《平安夜》原版。"),
           ("教者", "備課要教「看譜」時，可直接用 3.2 的符號對照表。"),
           ("學者", "想查來源，請看第 5 段的證據三層與資料清單。")]
    s1 = std_s1("d1", "A01.1", "讀譜", "你在這裡 · 譜面的路標", neighbors, DOORS["MUSIC"]["c"],
                "讀譜站在音樂門最前面：先看懂符號（A01.1），再學規則（A01.2）、節奏（A01.3）、和聲（A01.5）。方塊都可以點。",
                intro, three, who)

    staff = """<svg viewBox="0 0 640 250" role="img" aria-labelledby="d2aT d2aD" width="640">
<title id="d2aT">五線譜的四個路標</title>
<desc id="d2aD">五條橫線由下往上編為第一線到第五線；左邊依序是譜號、調號、拍號；右邊有一個延長記號。這是示意圖，不是某首詩的真實譜例。</desc>
<g font-family="inherit" text-anchor="middle">
<g stroke="#3b3470" stroke-width="2">
<line x1="40" y1="90" x2="600" y2="90"/><line x1="40" y1="116" x2="600" y2="116"/><line x1="40" y1="142" x2="600" y2="142"/><line x1="40" y1="168" x2="600" y2="168"/><line x1="40" y1="194" x2="600" y2="194"/></g>
<g font-size="12" fill="#5b4fa3" text-anchor="end"><text x="34" y="198">1</text><text x="34" y="172">2</text><text x="34" y="146">3</text><text x="34" y="120">4</text><text x="34" y="94">5</text></g>
<rect x="46" y="76" width="64" height="132" rx="10" fill="#ecfeff" stroke="#0e7490" stroke-width="2.4" opacity="0.9"/>
<text x="78" y="148" font-size="16" font-weight="800" fill="#155e75">譜號</text><text x="78" y="168" font-size="11" fill="#155e75">Clef</text>
<rect x="124" y="76" width="92" height="132" rx="10" fill="#fff1f2" stroke="#be185d" stroke-width="2.4" opacity="0.9"/>
<text x="170" y="136" font-size="16" font-weight="800" fill="#9d174d">調號</text><text x="170" y="156" font-size="11" fill="#9d174d">Key signature</text><text x="170" y="178" font-size="12" fill="#9d174d">♯ ♯（D 大調）</text>
<rect x="230" y="76" width="64" height="132" rx="10" fill="#fef3c7" stroke="#b45309" stroke-width="2.4" opacity="0.9"/>
<text x="262" y="132" font-size="16" font-weight="800" fill="#92400e">拍號</text><text x="262" y="154" font-size="22" font-weight="800" fill="#92400e">6</text><text x="262" y="180" font-size="22" font-weight="800" fill="#92400e">8</text>
<g fill="#6d28d9"><ellipse cx="350" cy="142" rx="11" ry="8"/><ellipse cx="410" cy="129" rx="11" ry="8"/><ellipse cx="470" cy="116" rx="11" ry="8"/><ellipse cx="530" cy="129" rx="11" ry="8"/></g>
<path d="M512 96 Q530 72 548 96" stroke="#c2410c" stroke-width="3" fill="none"/><circle cx="530" cy="88" r="4" fill="#c2410c"/>
<text x="530" y="62" font-size="14" font-weight="800" fill="#c2410c">延長記號</text><text x="530" y="226" font-size="12" fill="#c2410c">Fermata</text>
<text x="320" y="24" font-size="13" fill="#5b4fa3">讀的順序：譜號 → 調號 → 拍號 → 音符</text>
<text x="320" y="244" font-size="11" fill="#5b4fa3">音符位置只是示意，不是真實譜例</text>
</g></svg>"""
    s2 = figure(staff, "<b>圖 A · 路標：</b>五條線由下往上數。維基說，高音譜號把 G4 放在第二線；調號在譜號之後；拍號在調號之後。"
                "「D 大調 = 兩個升記號（F♯、C♯）」「6/8 是每小節六個八分音符」也都取自維基。") + "\n" + flow(
        steps4(("譜號", "決定每條線是哪個音"), ("調號", "整首詩哪些音升或降"), ("拍號", "一小節幾拍、走多快的格子"), ("音符", "再讀音高與長短")), "#be3a5a")
    s2 += callout("小提醒：", "圖上的音符位置只是示意。維基也說五線譜不像真正的圖表：同樣一格的距離，在不同調裡代表的半音數不同。", "warn")

    t = tree("讀譜", [
        ("五線與譜號", ["五線", "高音譜號 G", "低音譜號 F"]),
        ("調與拍", ["調號", "拍號", "小節"]),
        ("在詩本裡", ["延長記號", "不同版本的譜", "分部與合唱"]),
    ])
    r31 = [
        ["五線<div class=\"en-s\">Staff</div>", "不知道線和空格怎麼數", "—", "平安夜", evc(1, [L_STAFF])],
        ["譜號<div class=\"en-s\">Clef</div>", "高音、低音譜號的差別", "—", "—", evc(1, [L_CLEF])],
        ["調號<div class=\"en-s\">Key signature</div>", "開頭那幾個 ♯ ♭ 是什麼", "詩 33:3", "平安夜", evc(1, [L_KEY, B_PS33])],
        ["拍號<div class=\"en-s\">Time signature</div>", "6/8 和 4/4 有什麼不同", "—", "平安夜", evc(1, [L_TIME, L_SILENT])],
        ["延長記號<div class=\"en-s\">Fermata</div>", "圓點上的弧線要拉多長", "—", "—", evc(1, [L_FERM])],
        ["不同版本的譜<div class=\"en-s\">Versions</div>", "為什麼同一首詩譜不一樣", "—", "平安夜；Old Hundredth", evc(1, [L_SNARCH, L_OLD])],
    ]
    r32 = [
        ["五線<div class=\"en-s\">Staff</div>", "譜的底", "（通常）五條橫線，由下往上叫第一至第五線", evc(1, [L_STAFF], "可核對")],
        ["高音譜號<div class=\"en-s\">G-clef / treble</div>", "每行最左", "把 G4 放在第二線，常用於高聲部", evc(1, [L_CLEF], "可核對")],
        ["低音譜號<div class=\"en-s\">F-clef / bass</div>", "每行最左", "把 F3 放在第四線，常用於低聲部", evc(1, [L_CLEF], "可核對")],
        ["調號<div class=\"en-s\">Key signature</div>", "譜號之後", "一組 ♯ 或 ♭；D 大調有兩個升記號（F♯、C♯）；全曲有效，直到出現新調號", evc(1, [L_KEY], "可核對")],
        ["拍號<div class=\"en-s\">Time signature</div>", "調號之後", "上數字＝一小節有幾個單位，下數字＝單位是哪種音符；6/8 屬「複拍」，三個一組", evc(1, [L_TIME], "可核對")],
        ["延長記號<div class=\"en-s\">Fermata</div>", "音符上方", "音符要拉得比原來長；長多少由演奏者或指揮決定，常見是兩倍", evc(1, [L_FERM], "可核對")],
    ]
    sub32 = sub("3.2 譜面符號對照表（MUSIC 音樂技術型）",
                "<p>符號名稱與定義取自維基；本站只列聖詩本最常見的幾個。</p>" + table(["符號", "位置", "意思（維基）", "證據 · 查證連結"], r32)
                + callout("界線：", "「長多少」「怎樣唱得好」不是譜面能完全決定的，須由指揮、領詩或老師判斷。本站不給唯一答案。", "warn"),
                block_tag="科型專屬 · MUSIC")
    p["s3"] = t + "\n" + table31(r31) + "\n" + sub32

    c1 = hymn_card("平安夜，聖善夜，真寧靜", "Silent Night · Stille Nacht", "hymn_most_0025", [
        ("詞", "Joseph Mohr（1816）"), ("曲", "Franz Xaver Gruber（1818）"),
        ("首唱", "1818 年平安夜，Oberndorf"), ("原版譜面", "D 大調、6/8（Gruber 手稿 I）")],
        vf("作者、年份、原版 6/8 與今日版本較慢") + "：見 " + L_SILENT + " " + L_SNARCH,
        extra_note="維基記：今日常唱的版本是慢而安靜的搖籃曲，與 Gruber 原版略有不同，特別是最後一句；原版是 moderato、6/8 的 siciliana 節奏。")
    c2 = hymn_card("普天之下萬民萬族", "All People That on Earth Do Dwell · Old Hundredth", "hymn_most_0001", [
        ("曲調", "OLD 100TH（日內瓦詩篇）"), ("詞", "William Kethe（詩 100 編寫，1561）"), ("格律", "L.M.（四行、每行八音節）"),
        ("備註", "維基：曲調的節奏在歷史上曾被改動")],
        vf("曲調來源、格律、節奏曾被改動、Bach 的四部版本") + "：見 " + L_OLD)
    r41 = [
        ["Gruber 手稿 I（1818 年平安夜，已佚）", "D 大調、6/8；兩個獨唱聲加合唱；吉他伴奏", "來自 Stille Nacht 官網的手稿說明", evc(1, [L_SNARCH])],
        ["Gruber 手稿 II（約 1854）", "D 大調、6/8；兩個獨唱聲與合唱；無伴奏；缺第三節", "同上", evc(1, [L_SNARCH])],
        ["Gruber 手稿 VII（約 1860）", "D 大調、6/8；女高音與女低音；風琴伴奏；六節", "同上", evc(1, [L_SNARCH])],
        ["今日常唱的版本", "慢而柔的搖籃曲；最後一句與原版略不同", "維基；是否都寫 6/8 本站未逐本查證", evc(1, [L_SILENT])],
    ]
    f4 = flow(steps4(("同一首詩", "平安夜"), ("手稿一", "D 大調、6/8、吉他"), ("手稿七", "D 大調、6/8、風琴"), ("今日版本", "慢、柔、細節略不同")), "#be3a5a")
    sub41 = sub("4.1 《平安夜》的譜面，一路怎樣不同", table(["版本", "譜面特徵", "備註", "證據 · 查證連結"], r41))
    sub42 = sub("4.2 三個觀察重點", """<ol>
<li><strong>譜面符號會同時出現在每個版本。</strong>《平安夜》的手稿不論是吉他、風琴還是合唱，官網都記為 D 大調、6/8。<span class="ev l1">可核對</span></li>
<li><strong>同一個符號，演奏起來可以不一樣。</strong>原版是 moderato 的 siciliana，今日版本是慢的搖籃曲。<span class="ev l1">可核對</span></li>
<li><strong>Old Hundredth 的節奏曾被改動。</strong>維基明說「sometimes rhythmically modified」，所以讀譜時要看清自己手上是哪個版本。<span class="ev l1">可核對</span></li>
</ol>""")
    p["s4"] = f4 + "\n" + c1 + "\n" + c2 + "\n" + sub41 + "\n" + sub42

    s5 = std_s5(
        "五線、譜號、調號、拍號、延長記號的定義與讀序（英維基）；《平安夜》手稿的調與拍號（Stille Nacht 官網手稿說明）；《平安夜》與 Old Hundredth 的歷史（英維基）。",
        "「四個路標」的教學順序；「譜是共同語言」的說法；各版本差異對會眾的意義。",
        "站內詩本各版本的譜面是否一致；視唱訓練的教材與方法；中文教會常用的簡譜與五線譜對照。",
        ['<a href="A01-2-music-theory.html">A01.2 音樂理論（站內）</a>', '<a href="A01-3-rhythm.html">A01.3 節奏（站內）</a>',
         '<a href="../prisms/prism_04_music.html">十五看法 · 04 音樂（站內）</a>', '<a href="../prisms/prism_05_tune.html">十五看法 · 05 曲調（站內）</a>',
         '<a href="../yt_library.html">聖詩影音庫（站內）</a>'],
        [wiki_li("Staff (music)", "Staff_(music)", OK), wiki_li("Clef", "Clef", OK), wiki_li("Time signature", "Time_signature", OK),
         wiki_li("Key signature", "Key_signature", OK), wiki_li("Fermata", "Fermata", OK), wiki_li("Silent Night", "Silent_Night", OK),
         wiki_li("Old Hundredth", "Old_Hundredth", OK),
         ext_li("Stille Nacht 官網：樂譜與手稿說明（德文）", "https://www.stillenacht.at/text-und-musik", OK),
         ext_li("BibleGateway 和合本：詩篇 33 篇", bg_url("Psalm 33"))],
        [yt_btn("t_nYQzY9Ans") + ' <a href="%s" target="_blank" rel="noopener">Stille Nacht 原版（Rafael Fingerlos 等；Oberndorf 版六節）</a> %s' % (yt_url("t_nYQzY9Ans"), OK)],
        ["本科講義（PDF／投影片） %s" % ev(3, "待製作"), "四個路標對照卡（可列印） %s" % ev(3, "待製作")],
        ["五線譜 · Staff", "譜號 · Clef", "高音譜號 · Treble / G-clef", "低音譜號 · Bass / F-clef", "調號 · Key signature",
         "拍號 · Time signature", "小節 · Bar / measure", "延長記號 · Fermata", "視唱 · Sight-singing", "簡譜 · Numbered notation"],
        ["本頁只談西式五線譜；華人教會常見的簡譜（數字譜）另需補充，本站尚未收錄。",
         "各教會對「拍子要不要嚴格」的做法不同；本站只列譜面規則，不替教會決定唱法。",
         '<span class="pending">待核</span> 中文詩本的簡譜對照；視唱教材；站內各詩譜面是否同一版本。'])

    s6 = std_s6(steps4(("看", "練習 A：找路標"), ("玩", "配對小遊戲"), ("說", "練習 B：討論"), ("備", "練習 C：備課")),
                ("① 練習 A：找四個路標 · 5 分鐘 · 個人", "打開本站任一首詩的譜，寫下：它的譜號是什麼？調號有幾個升降記號？拍號是什麼？有沒有延長記號？",
                 "譜號……調號……拍號……延長記號……"),
                ("② 配對小遊戲：這個符號是什麼？", "答案取自 3.2 的維基定義（第一層「可核對」）。"),
                ("③ 練習 B：小組討論 · 10 分鐘 · 小組", "你們教會的詩本上有沒有譜？大家主要看五線譜、簡譜，還是只聽人唱？這對學新詩有什麼影響？", "我們的討論記錄……"),
                ("④ 練習 C：備課 · 20 分鐘 · 教者", "設計 5 分鐘的「四個路標」示範：用一首詩，讓學員依序找出譜號、調號、拍號、延長記號。"),
                '<a href="A01-2-music-theory.html">打開 A01.2 音樂理論 →</a>',
                [("讀譜的順序是什麼？", "譜號、調號、拍號，之後才是音符（維基：拍號緊接調號，沒調號時接譜號）。"),
                 ("D 大調有幾個升記號？", "兩個：F♯ 與 C♯。"),
                 ("6/8 是什麼意思？", "一小節六個八分音符，三個一組（複拍）。"),
                 ("延長記號要拉多長？", "由演奏者或指揮決定，常見是兩倍；不是固定的規則。")],
                [("A01-2-music-theory.html", "同門 · 下一科", "A01.2 音樂理論", "譜背後的規則"),
                 ("A01-3-rhythm.html", "同門 · 節奏", "A01.3 節奏", "拍子與時值"),
                 ("D01-4-song-leading.html", "跨門 · 教會", "D01.4 領詩", "看懂譜後怎樣帶人唱")] + STD_NEXT_TAIL)
    pairs = [("把 G4 放在第二線的譜號", "高音譜號"), ("把 F3 放在第四線的譜號", "低音譜號"),
             ("拍號上面的數字代表", "一小節幾個單位"), ("拍號下面的數字代表", "單位是哪種音符"),
             ("音符上方的弧線加點，音要拉長", "延長記號")]
    opts = ["高音譜號", "低音譜號", "一小節幾個單位", "單位是哪種音符", "延長記號"]
    return finish(p, s1, s2, p["s3"], p["s4"], s5, s6, pairs, opts)
