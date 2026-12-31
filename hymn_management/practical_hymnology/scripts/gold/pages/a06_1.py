# -*- coding: utf-8 -*-
from pagekit import *

FILE = "A06-1-hymn-styles.html"

L_GREG = W("英維基 Gregorian chant", "Gregorian_chant")
L_CHOR = W("英維基 Chorale", "Chorale")
L_METR = W("英維基 Metrical psalter", "Metrical_psalter")
L_GEN = W("英維基 Genevan Psalter", "Genevan_Psalter")
L_SHAPE = W("英維基 Shape note", "Shape_note")
L_WOND = W("英維基 What Wondrous Love Is This", "What_Wondrous_Love_Is_This")
L_PREC = W("英維基 Take My Hand, Precious Lord", "Take_My_Hand,_Precious_Lord")
L_GOSP = W("英維基 Gospel music", "Gospel_music")
L_SPIR = W("英維基 Spirituals", "Spirituals")
L_CCM = W("英維基 Contemporary Christian music", "Contemporary_Christian_music")
L_HYMN = W("英維基 Hymn", "Hymn")
L_WALKER = web("Sacred Harp Publishing：William Walker 與《Wondrous Love》", "https://sacredharp.com/2013/12/31/william-walker-carolina-contributor-to-american-music/")
L_FASOLA = web("fasola.org：Sacred Harp 159 Wondrous Love 索引", "https://fasola.org/indexes/2025/?p=159")
B_COL = bib("西 3:16", "Colossians 3:16")


def build():
    p = dict(code="A06.1", door="MUSIC", zh="聖詩風格", en="Hymn Styles", type_label="MUSIC 音樂技術型",
             lens_badge="看法 04 音樂 · 07 歷史 · 09 教會", route_badge="站內路線：音樂技術（待編號）")
    p["lead"] = ("聖詩不只有一種聲音。有單音無伴奏的聖詠、為詩篇配曲的日內瓦詩篇、路德派的四部詩歌、美國南方的形狀音符、福音詩歌、現代敬拜歌。"
                 "這一科把它們排在一條時間線上，告訴你各自從哪裡來、怎樣唱；目的不是分高低，而是讓你聽出差別。")
    hook = "我們唱「奇妙大愛」的時候，聽起來和《千古保障》完全不同——這首詩的文字 1811 年印在美國南方的佈道會歌本裡，曲調來源更早。"
    p["opening"] = opening(
        hook,
        '<blockquote>What wondrous love is this! oh, my soul! oh, my soul!<br>What wondrous love is this!</blockquote>'
        '<p class="zh-t">1811 年文本（公有領域）的第一句，引自 Sacred Harp 索引頁（見 5.2）。站內詩頁題為「奇妙大愛」。</p>',
        '<p style="margin:0 0 6px">%s %s Sacred Harp 159《Wondrous Love》（頻道 stratfield142；Henderson, Texas, 2012，描述欄）</p>'
        '<p style="margin:0 0 6px">%s %s Mahalia Jackson《Precious Lord, Take My Hand》<span class="pending">非官方上傳，版權狀況待核</span></p>'
        '<p class="zh-t">先聽第一個，再聽第二個。哪個像你熟悉的教會？哪個像另一個世界？不用分對錯，只問：它們差在哪裡？</p>'
        '<div class="player" data-player></div>' % (
            yt_btn("aRpV9H9ZpB0"), med("YouTube", yt_url("aRpV9H9ZpB0")), yt_btn("as1rsZenwNc"), med("YouTube", yt_url("as1rsZenwNc"))),
        '<blockquote>當用各樣的智慧，把基督的道理豐豐富富的存在心裡，用詩章、頌詞、靈歌，彼此教導，互相勸戒，心被恩感，歌頌神。<br>—— 西 3:16（和合本）</blockquote>'
        + B_COL + '<p class="zh-t">「詩章、頌詞、靈歌」是否分別對應三種風格，是詮釋問題，本站不下定論。</p>',
        '<blockquote>When we have looked thoroughly everywhere and searched high and low, we shall find no better songs nor more appropriate to the purpose than the Psalms of David which the Holy Spirit made and spoke through him.</blockquote>'
        '<p class="zh-t"><b>意譯：</b>我們各處細察、高低尋找，都找不到比大衛的詩篇更好、更合用的歌，那是聖靈藉他寫出、說出的。<br>'
        '—— John Calvin；<b>此句由英維基 Metrical psalter 條目引述，原書出處本站未核對</b> <span class="pending">原書頁碼待補</span></p>' + L_METR)

    neighbors = [
        dict(label="A06.2 民族音樂學", sub="各地怎樣唱", href="A06-2-ethnomusicology.html"),
        dict(label="A06.3 世界音樂", sub="聖詩在各文化", href="A06-3-world-music.html"),
        dict(label="A01.1 讀譜", sub="先看懂譜", href="A01-1-score-reading.html"),
        dict(label="E01.3 音樂史", sub="風格的歷史背景", href="E01-3-music-history.html"),
        dict(label="D01.3 選詩", sub="崇拜怎樣配風格", href="D01-3-song-selection.html"),
        dict(label="B03.2 本色化", sub="風格與在地", href="B03-2-indigenization.html"),
    ]
    intro = ('<p><strong>聖詩風格（Hymn Styles）</strong>問的是：這首詩屬於哪個傳統、用什麼方式唱。本科把風格放在時間線上，'
             '共列七個傳統：聖詠、宗教改革詩歌（詩篇詩與路德詩歌）、英語聖詩、形狀音符、福音詩歌、靈歌、當代基督教音樂。'
             '<b>分法是本站選擇，教會音樂史家有不同分法；風格不等於價值。</b></p>')
    three = [
        ("為什麼要學", "會眾常因風格不同而爭論。先認清各風格的來歷，才不會只憑喜好說「這個才屬靈」。"),
        ("學完你能做什麼", "能說出七個傳統各自的來源與特徵；能聽出同一首詩在不同風格下的差別；能在選詩時說明理由。"),
        ("這科不做什麼", "不評哪一種風格比較屬靈；不教編曲技巧（見 A04）；不處理版權細節（見 D04.2）。"),
    ]
    who = [("小白", "先聽開場兩個影片，再看第 2 段的時間線。"),
           ("教者", "備課要比較風格時，用 3.2 的風格對照表。"),
           ("學者", "想查來源，請看第 5 段的證據三層與資料清單。")]
    s1 = std_s1("d1", "A06.1", "聖詩風格", "你在這裡 · 聖詩有幾種樣子", neighbors, DOORS["MUSIC"]["c"],
                "風格站在音樂門的末端：先讀譜（A01.1），再看曲調與和聲，最後才談風格。方塊都可以點。", intro, three, who)

    items = [(60, "約 9–10 世紀", "聖詠", "Gregorian chant", "#6d28d9"), (140, "1524", "路德詩歌", "Chorale", "#be185d"),
             (220, "1562", "日內瓦詩篇", "Genevan Psalter", "#0e7490"), (300, "1719", "Watts 的詩篇改寫", "Watts", "#c2410c"),
             (380, "1811 / 1840", "形狀音符", "Wondrous Love", "#15803d"), (460, "1874", "福音詩歌", "Gospel song", "#b45309"),
             (540, "1960 年代", "當代基督教音樂", "CCM", "#3b4ba8")]
    dots = ""
    for x, yr, zh_, en_, c in items:
        dots += ('<circle cx="%d" cy="110" r="10" fill="%s" stroke="#fff" stroke-width="2.5"/>'
                 '<text x="%d" y="82" font-size="12" font-weight="800" fill="%s" text-anchor="middle">%s</text>'
                 '<text x="%d" y="148" font-size="13" font-weight="800" fill="%s" text-anchor="middle">%s</text>'
                 '<text x="%d" y="166" font-size="10.5" fill="#4b4590" text-anchor="middle">%s</text>' % (x, c, x, c, yr, x, c, zh_, x, en_))
    tl = ('<svg viewBox="0 0 600 200" role="img" aria-labelledby="d2aT d2aD" width="600"><title id="d2aT">聖詩風格時間線</title>'
          '<desc id="d2aD">一條橫線上有七個點：約 9 至 10 世紀聖詠、1524 路德詩歌、1562 日內瓦詩篇、1719 Watts 詩篇改寫、1811 與 1840 形狀音符、1874 福音詩歌、1960 年代當代基督教音樂。</desc>'
          '<line x1="30" y1="110" x2="575" y2="110" stroke="#3b3470" stroke-width="3"/>%s'
          '<text x="300" y="30" font-size="13" fill="#5b4fa3" text-anchor="middle">每個年份都取自維基；時間線只是教學排序</text></svg>' % dots)
    s2 = figure(tl, "<b>圖 A · 時間線：</b>年份取自各維基條目（聖詠 9–10 世紀成形、路德詩本 1524、日內瓦詩篇 1562 完成、Watts 詩集 1719、"
                    "《Wondrous Love》文本 1811 與 1840 年與曲合刊、「gospel song」一詞 1874 年首見、CCM 源自 1960 年代耶穌運動）。") + "\n" + flow(
        steps4(("詞", "用哪種語言、哪種體裁"), ("曲", "單音還是四部"), ("人", "誰在唱：獨唱、詩班、會眾"), ("法", "有沒有伴奏、怎樣記譜")), "#3b4ba8")
    s2 += callout("小提醒：", "時間線只能顯示「大約何時出現」，風格之間常相互影響，例如《親愛主，牽我手》的曲調就是改寫自一首十九世紀的詩本曲調（見第 4 段）。", "warn")

    t = tree("聖詩風格", [
        ("古代到中世紀", ["聖詠 Gregorian chant"]),
        ("宗教改革", ["詩篇詩（Metrical psalter）", "路德詩歌（Chorale）"]),
        ("近代", ["英語聖詩（Watts）", "形狀音符（Shape note）", "福音詩歌（Gospel）", "靈歌（Spirituals）"]),
        ("當代", ["當代基督教音樂 CCM"]),
    ])
    r31 = [
        ["聖詠<div class=\"en-s\">Gregorian chant</div>", "不知道和詩本上的詩有什麼不同", "西 3:16", "—", evc(1, [L_GREG, B_COL])],
        ["詩篇詩<div class=\"en-s\">Metrical psalter</div>", "為什麼有些詩是「唱詩篇」", "詩 100", "普天之下萬民萬族", evc(1, [L_METR, L_GEN])],
        ["路德詩歌<div class=\"en-s\">Chorale</div>", "「Chorale」是詩還是曲", "—", "—", evc(1, [L_CHOR])],
        ["形狀音符<div class=\"en-s\">Shape note</div>", "譜上為什麼有三角形、方形", "—", "奇妙大愛", evc(1, [L_SHAPE, L_WOND, L_FASOLA])],
        ["福音詩歌<div class=\"en-s\">Gospel song</div>", "福音詩歌和聖詩的差別", "—", "親愛主，牽我手", evc(1, [L_GOSP, L_PREC])],
        ["當代基督教音樂<div class=\"en-s\">CCM</div>", "現代敬拜歌從哪裡來", "—", "—", evc(1, [L_CCM])],
    ]
    r32 = [
        ["聖詠", "約 9–10 世紀，西歐中部", "單音、無伴奏、多用拉丁文", "（影音例，見 5.2）", evc(1, [L_GREG], "可核對")],
        ["詩篇詩（日內瓦詩篇）", "宗教改革；1562 年完成", "把詩篇譯成韻文供會眾唱；加爾文原意用單線齊唱", "普天之下萬民萬族", evc(1, [L_METR, L_GEN], "可核對")],
        ["路德詩歌", "1524 年首批詩本", "德語；路德與同伴寫詞並配曲；常以四部和聲唱", "—", evc(1, [L_CHOR], "可核對")],
        ["英語聖詩（Watts 等）", "1719 年 Watts 詩篇改寫", "把詩篇「用新約的話」改寫成會眾詩", "千古保障", evc(1, [L_HYMN, W("英維基 O God, Our Help in Ages Past", "O_God,_Our_Help_in_Ages_Past")], "可核對")],
        ["形狀音符", "19 世紀美國歌唱學校", "把音符畫成不同形狀，幫助會眾學唱", "奇妙大愛", evc(1, [L_SHAPE, L_WOND], "可核對")],
        ["福音詩歌", "「gospel song」一詞 1874 年首見", "強調主唱、和聲，歌詞反映基督教教導", "親愛主，牽我手", evc(1, [L_GOSP, L_PREC], "可核對")],
        ["靈歌", "非裔美國人的基督教歌曲", "合併非洲文化與被奴役的經歷；多取材聖經故事", "（影音例待補）", evc(1, [L_SPIR], "可核對")],
        ["當代基督教音樂", "1960 年代耶穌運動", "流行音樂風格的基督教歌曲；超出聖詩、福音詩歌的傳統", "—", evc(1, [L_CCM], "可核對")],
    ]
    sub32 = sub("3.2 風格對照表（MUSIC 音樂技術型）",
                "<p>來歷與特徵取自各維基條目；<b>怎樣分類、哪一種適合你的教會，是教會與音樂史家的判斷</b>，本站只列證據。</p>"
                + table(["風格", "何時、何地", "特徵（維基）", "本站詩例", "證據 · 查證連結"], r32)
                + callout("界線：", "維基對福音音樂的定義也說「因文化與社會環境而異」。分類只是幫助理解，不是標籤。靈歌與福音詩歌的歷史涉及奴役與種族經驗，請以尊重的方式閱讀。", "warn"),
                block_tag="科型專屬 · MUSIC")
    p["s3"] = t + "\n" + table31(r31) + "\n" + sub32

    c1 = hymn_card("奇妙大愛", "What Wondrous Love Is This", "hymn_most_0042", [
        ("詞", "作者不詳；1811 年兩本詩本匿名刊出"), ("曲", "傳統曲調（多數資料指 1701 年敘事歌曲 Captain Kidd）"),
        ("合刊", "1840 年《Southern Harmony》（William Walker 編，形狀音符）"), ("和聲", "James Christopher 編三部和聲")],
        vf("文本首刊年份、曲調來源說法、合刊年份") + "：見 " + L_WOND + " " + L_FASOLA + " " + L_WALKER,
        extra_note="維基說「多數資料」把曲調歸於 Captain Kidd 敘事歌；這是史料推斷，本站不下定論。")
    c2 = hymn_card("親愛主，牽我手", "Take My Hand, Precious Lord", "hymn_most_0094", [
        ("詞", "Thomas A. Dorsey（1932 年喪妻喪子後寫）"), ("曲", "改編自 George N. Allen 的 MAITLAND（1844）"),
        ("首刊", "1938 年"), ("早期錄音", "1937 年 Heavenly Gospel Singers")],
        vf("作者、曲調來源、首刊與錄音年份") + "：見 " + L_PREC,
        extra_note="維基說 Dorsey 是從詩本《Must Jesus Bear the Cross Alone》熟悉這個曲調。詞的版權屬於版權人，本頁不引全文。")
    r41 = [
        ["文本首刊", "1811 年；Stith Mead《A General Selection》（Lynchburg, VA）與 Starke Dupuy 詩本都匿名刊出", "Sacred Harp Publishing 文章注 17", evc(1, [L_WALKER, L_FASOLA])],
        ["曲調的來源", "曲調與詞的格律同屬 Captain Kidd 敘事歌傳統（維基、Hymnary、ChoralWiki 都這樣說）", "曲調在口傳中流傳多年，James Christopher 把它記下並配和聲", evc(1, [L_WOND, L_WALKER])],
        ["詞曲首次合刊", "1840 年《Southern Harmony》（William Walker 編；形狀音符）", "三部（STB）；詞只有第一節", evc(1, [L_WOND, L_SHAPE, L_WALKER])],
        ["Sacred Harp 索引", "159 Wondrous Love；詞 1811 年 Mead's General Selection；曲 James Christopher 1840", "與維基一致", evc(1, [L_FASOLA])],
    ]
    r42 = [
        ["詞的起因", "1932 年 Dorsey 喪妻喪子", "維基記載其妻 Nettie Harper 與嬰兒相繼去世", evc(1, [L_PREC])],
        ["曲調的來源", "George N. Allen 1844 年的 MAITLAND", "Dorsey 從《Must Jesus Bear the Cross Alone》熟悉", evc(1, [L_PREC])],
        ["首刊與流傳", "1938 年首刊；超過 40 種語言", "維基記載", evc(1, [L_PREC])],
    ]
    sub41 = sub("4.1 《奇妙大愛》：文本、曲調與形狀音符", table(["問題", "答案（維基／索引）", "備註", "證據 · 查證連結"], r41))
    sub42b = sub("4.2 《親愛主，牽我手》：十九世紀曲調，二十世紀福音詩歌", table(["問題", "答案（維基）", "備註", "證據 · 查證連結"], r42))
    sub43 = sub("4.3 三個觀察重點", """<ol>
<li><strong>風格會互相借用。</strong>《親愛主，牽我手》的曲調改寫自詩本曲調；《奇妙大愛》的曲調可能來自敘事歌曲。<span class="ev l1">可核對</span></li>
<li><strong>記譜方式也是風格的一部分。</strong>形狀音符讓不識五線譜的會眾也能學唱。<span class="ev l1">可核對</span></li>
<li><strong>同一個曲調可以有不同身份。</strong>這是教學觀察：曲調只是材料，身份由怎樣唱、在哪裡唱決定。<span class="ev l2">詮釋（本站觀察）</span></li>
</ol>""")
    f4 = flow(steps4(("聖詠", "單音、無伴奏"), ("詩篇詩", "會眾齊唱詩篇"), ("福音詩歌", "主唱與和聲"), ("現代敬拜", "流行風格")), "#3b4ba8")
    p["s4"] = f4 + "\n" + c1 + "\n" + c2 + "\n" + sub41 + "\n" + sub42b + "\n" + sub43

    s5 = std_s5(
        "各風格的形成年代與基本特徵（英維基各條目）；《奇妙大愛》與《親愛主，牽我手》的來歷（英維基、Sacred Harp 索引）；西 3:16（和合本）。",
        "七個風格的分法與排序；風格之間「互相借用」的說法；西 3:16 與風格的關係。",
        "華人教會常見的風格（如粵語流行敬拜、讚美之泉類）的歷史；靈歌的影音例；各風格在你們教會的實際用法。",
        ['<a href="A06-2-ethnomusicology.html">A06.2 民族音樂學（站內）</a>', '<a href="A06-3-world-music.html">A06.3 世界音樂（站內）</a>',
         '<a href="../prisms/prism_04_music.html">十五看法 · 04 音樂（站內）</a>', '<a href="../prisms/prism_07_history.html">十五看法 · 07 歷史（站內）</a>',
         '<a href="../yt_library.html">聖詩影音庫（站內）</a>'],
        [wiki_li("Gregorian chant", "Gregorian_chant", OK), wiki_li("Chorale", "Chorale", OK), wiki_li("Metrical psalter", "Metrical_psalter", OK),
         wiki_li("Genevan Psalter", "Genevan_Psalter"), wiki_li("Shape note", "Shape_note", OK),
         wiki_li("What Wondrous Love Is This", "What_Wondrous_Love_Is_This", OK), wiki_li("Take My Hand, Precious Lord", "Take_My_Hand,_Precious_Lord", OK),
         wiki_li("Gospel music", "Gospel_music", OK), wiki_li("Spirituals", "Spirituals"),
         wiki_li("Contemporary Christian music", "Contemporary_Christian_music", OK),
         ext_li("fasola.org：Sacred Harp 159 Wondrous Love 索引", "https://fasola.org/indexes/2025/?p=159", OK),
         ext_li("Sacred Harp Publishing：William Walker 與《Wondrous Love》", "https://sacredharp.com/2013/12/31/william-walker-carolina-contributor-to-american-music/", OK),
         ext_li("BibleGateway 和合本：西 3 章", bg_url("Colossians 3"))],
        [yt_btn("aRpV9H9ZpB0") + ' <a href="%s" target="_blank" rel="noopener">Sacred Harp 159 Wondrous Love（stratfield142；Henderson, Texas 2012）</a> %s' % (yt_url("aRpV9H9ZpB0"), OK),
         yt_btn("as1rsZenwNc") + ' <a href="%s" target="_blank" rel="noopener">Mahalia Jackson：Precious Lord, Take My Hand（Thejazzsingers channel）</a> %s <span class="pending">非官方上傳，版權待核</span>' % (yt_url("as1rsZenwNc"), OK),
         yt_btn("_6gihw6tpGg") + ' <a href="%s" target="_blank" rel="noopener">Gregorian chants honoring the Holy Spirit（Schola Gregoriana Mediolanensis，描述欄 1997 專輯；很長）</a> %s' % (yt_url("_6gihw6tpGg"), OK)],
        ["本科講義（PDF／投影片） %s" % ev(3, "待製作"), "七個風格時間線（可列印） %s" % ev(3, "待製作")],
        ["風格 · Style", "聖詠 · Gregorian chant", "詩篇詩 · Metrical psalter", "路德詩歌 · Chorale", "形狀音符 · Shape note",
         "福音詩歌 · Gospel song", "靈歌 · Spirituals", "當代基督教音樂 · CCM", "單音 · Monophony", "會眾詩 · Congregational hymn"],
        ["各教會對風格的接納不同；有些改革宗教會只唱詩篇、不用樂器，是教派立場，本站並列不評。",
         "「福音詩歌」與「聖詩」的界線並不固定；維基也說福音音樂的定義因文化而異。",
         '<span class="pending">待核</span> 靈歌的影音例；華人教會風格的歷史；Calvin 原句出處。'])

    s6 = std_s6(steps4(("看", "練習 A：聽風格"), ("玩", "配對小遊戲"), ("說", "練習 B：討論"), ("備", "練習 C：備課")),
                ("① 練習 A：聽出差別 · 5 分鐘 · 個人", "聽開場兩個影片，各寫三個詞形容。再問：誰在唱？有沒有伴奏？旋律是單線還是和聲？",
                 "第一首像……第二首像……最大的不同是……"),
                ("② 配對小遊戲：這句話在說哪個風格？", "答案取自 3.2 的維基資料（第一層「可核對」）。"),
                ("③ 練習 B：小組討論 · 10 分鐘 · 小組", "你們教會主日最常用哪一種風格？有沒有哪一種幾乎沒唱過？為什麼？", "我們的討論記錄……"),
                ("④ 練習 C：備課 · 20 分鐘 · 教者", "設計 10 分鐘的「三種風格各唱一句」，讓大家聽出差別，再問：這些風格各適合在哪種聚會用？"),
                '<a href="A06-2-ethnomusicology.html">打開 A06.2 民族音樂學 →</a>',
                [("日內瓦詩篇是哪一年完成？", "1562 年（維基記載）。"),
                 ("路德派第一批詩本是哪一年出版？", "1524 年。"),
                 ("「gospel song」一詞首見於哪一年？", "1874 年（維基）。"),
                 ("為什麼不說某風格比較好？", "風格是來歷與唱法的描述，不是價值判斷；選詩須由教會與牧者判斷。")],
                [("A06-2-ethnomusicology.html", "同門 · 下一科", "A06.2 民族音樂學", "各地怎樣唱聖詩"),
                 ("A06-3-world-music.html", "同門 · 世界", "A06.3 世界音樂", "聖詩在各文化"),
                 ("D01-3-song-selection.html", "跨門 · 教會", "D01.3 選詩", "風格與崇拜選詩")] + STD_NEXT_TAIL)
    pairs = [("單音、無伴奏、多用拉丁文的西方傳統", "聖詠"), ("把詩篇譯成韻文供會眾唱，宗教改革的重要工程", "詩篇詩"),
             ("1524 年路德派出版第一批詩本的傳統", "路德詩歌"), ("用形狀音符幫助會眾學唱的記譜法", "形狀音符"),
             ("「gospel song」這個詞 1874 年首見", "福音詩歌")]
    opts = ["聖詠", "詩篇詩", "路德詩歌", "形狀音符", "福音詩歌"]
    return finish(p, s1, s2, p["s3"], p["s4"], s5, s6, pairs, opts)
