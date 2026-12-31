# -*- coding: utf-8 -*-
from pagekit import *

FILE = "B02-2-text-tune-matching.html"

L_PROS = W("英維基 Prosody (music)", "Prosody_(music)")
L_WP = W("英維基 Word painting", "Word_painting")
L_METRE = W("英維基 Metre (hymn)", "Metre_(hymn)")
L_CM = W("英維基 Common metre", "Common_metre")
L_TUNE = W("英維基 Hymn tune", "Hymn_tune")
L_OGOD = W("英維基 O God, Our Help in Ages Past", "O_God,_Our_Help_in_Ages_Past")
L_JOY = W("英維基 Joy to the World", "Joy_to_the_World")
B_PS90 = bib("詩 90:1", "Psalm 90:1")
B_PS1195 = bib("詩 119:54", "Psalm 119:54")


def build():
    p = dict(code="B02.2", door="TEXT", zh="填詞與曲詞配合", en="Text–Tune Matching", type_label="TEXT 文字型",
             lens_badge="看法 06 詞曲配合 · 05 曲調", route_badge="站內路線：文字詩學（待編號）")
    p["lead"] = ("詞和曲不是天生一對。有的曲調先有，詞後來才配上；有的詞配過好幾個曲調。"
                 "「配得好」是什麼意思？維基給了一個說法：重音落在強拍、樂句停在語句自然停頓處、長音不給不重要的字。這一科教你三個檢查問題。")
    hook = "我們唱「千古保障」的時候，詞和曲其實是不同時候的作品——曲調 ST. ANNE 在 1708 年首刊，當時是為詩篇 62 篇的另一個版本而用。"
    p["opening"] = opening(
        hook,
        '<blockquote>O God, our help in ages past,<br>Our hope for years to come,<br>Our shelter from the stormy blast,<br>And our eternal home.</blockquote>'
        '<p class="zh-t">Isaac Watts 的詩篇 90 篇改寫（公有領域）第一節。站內詩頁題為「千古保障」。</p>',
        '<p style="margin:0 0 6px">%s %s 《O God, Our Help in Ages Past》ST. ANNE（Grace Community Church 會眾，Sun Valley, CA；上傳頻道 Martijn de Groot）</p>'
        '<p class="zh-t">聽一次，留意每一行的重音是否落在強拍上、每一句結束時是否剛好換氣。這就是「曲詞配合」。</p>'
        '<div class="player" data-player></div>' % (yt_btn("yKP_XxCBDZY"), med("YouTube", yt_url("yKP_XxCBDZY"))),
        '<blockquote>主啊，你世世代代作我們的居所。<br>—— 詩 90:1（和合本）</blockquote>' + B_PS90
        + '<p class="zh-t">這是《千古保障》所改寫的詩篇。維基說 Watts 在 1719 年把詩篇用「新約的話」改寫。</p>',
        '<blockquote>To the Common Tunes sing all entitled Common Metre.</blockquote>'
        '<p class="zh-t"><b>意譯：</b>凡標為 Common Metre 的，可配用一般通行的曲調。<br>'
        '—— Isaac Watts 1719 年序言；<b>此句由英維基 Joy to the World 條目引述，原書出處本站未核對</b> <span class="pending">原書頁碼待補</span></p>' + L_JOY)

    neighbors = [
        dict(label="B01.4 押韻與格律", sub="格子先量好", href="B01-4-rhyme-meter.html"),
        dict(label="B02.1 填詞", sub="先寫詞", href="B02-1-lyric-writing.html"),
        dict(label="B02.3 聖詩寫作", sub="詞曲合成", href="B02-3-hymn-writing.html"),
        dict(label="A05.1 旋律與和聲寫作", sub="先寫曲", href="A05-1-melody-harmony-writing.html"),
        dict(label="B03.1 聖詩翻譯", sub="換語言再配曲", href="B03-1-hymn-translation.html"),
        dict(label="D01.3 選詩", sub="崇拜怎樣配詞曲", href="D01-3-song-selection.html"),
    ]
    intro = ('<p><strong>曲詞配合（Text–Tune Matching）</strong>問的是：這個詞配這個曲，唱起來自然嗎？'
             '維基稱音樂裡的「prosody」是「作曲者把歌詞的音節分配到旋律上的方式」。本科用三個問題檢查：<b>格律對不對？重音對拍嗎？樂句停在哪裡？</b>'
             '另外，詞畫（word painting）是更進階的做法。<b>中文與粵語的聲調與旋律是否相合，本科未涵蓋</b>，標為待查證。</p>')
    three = [
        ("為什麼要學", "選詩、換曲、填詞都會遇到：詞和曲不順時，會眾唱得吃力，字音也聽不清。"),
        ("學完你能做什麼", "能用三個問題檢查一首詩的詞曲配合；知道換曲的條件；能說出「字畫」是什麼。"),
        ("這科不做什麼", "不教作曲（見 A05.1）；不教寫詞（見 B02.1）；不處理中文聲調的專門議題（待編）。"),
    ]
    who = [("小白", "先聽開場《千古保障》，看每行重音落在哪裡。"),
           ("教者", "備課要講配合時，用 3.2 的原則對照表。"),
           ("學者", "想查來源，請看第 5 段的證據三層與資料清單。")]
    s1 = std_s1("d1", "B02.2", "曲詞配合", "你在這裡 · 詞與曲的橋", neighbors, DOORS["TEXT"]["c"],
                "曲詞配合在文字門的末端：格律（B01.4）量好格子，這科看詞曲是否貼合，再到寫作（B02.3）。方塊都可以點。", intro, three, who)

    ques = flow(steps4(("格律", "音節數與詩步對不對"), ("重音", "重音字是否落在強拍或高音"), ("樂句", "停頓是否在語句自然停頓處"), ("長音", "長音是否給了重要的字")), "#0e7490")
    s2 = ques + "\n" + callout("四個檢查問題：", "取自維基 Prosody (music) 與 Metre (hymn)：重音對拍、樂句對語句、長音給重要的字、格律相符。這不是唯一標準；有些作曲者刻意讓音樂與文字形成對比（維基也這樣說）。", "warn")
    rows = [("詞", "#0e7490"), ("格律", "#be185d"), ("曲調", "#6d28d9"), ("唱出來", "#15803d")]
    svg = '<svg viewBox="0 0 600 120" role="img" aria-labelledby="d2bT d2bD" width="600"><title id="d2bT">詞曲配合的四步</title><desc id="d2bD">詞經過格律連到曲調，最後唱出來；曲調也可以回頭換。</desc>'
    for i, (txt, c) in enumerate(rows):
        x = 20 + i * 150
        svg += '<rect x="%d" y="30" width="120" height="48" rx="12" fill="%s"/><text x="%d" y="60" font-size="16" font-weight="800" fill="#fff" text-anchor="middle">%s</text>' % (x, c, x + 60, txt)
        if i < 3:
            svg += '<path d="M%d 54 L%d 54" stroke="#3b3470" stroke-width="3" marker-end="url(#ar)"/>' % (x + 122, x + 146)
    svg += '<defs><marker id="ar" markerWidth="8" markerHeight="8" refX="6" refY="4" orient="auto"><path d="M0 0 L8 4 L0 8 z" fill="#3b3470"/></marker></defs>'
    svg += '<path d="M470 82 Q320 112 170 82" stroke="#c2410c" stroke-width="2.5" fill="none" stroke-dasharray="5 4"/><text x="320" y="108" font-size="12" fill="#c2410c" text-anchor="middle">可回頭換曲（同格律）</text></svg>'
    s2 = figure(svg, "<b>圖 A · 流程：</b>詞經格律連到曲調再唱出；曲調可以換（維基 Metre (hymn)：同格律、詩步也相符時可換）。") + "\n" + s2

    t = tree("曲詞配合", [
        ("基本配合", ["格律相符", "重音對拍", "樂句對語句"]),
        ("進階", ["長音給重要的字", "情緒配合", "字畫 Word painting"]),
        ("實務", ["換曲", "翻譯後再配", "中文聲調（待編）"]),
    ])
    r31 = [
        ["格律相符<div class=\"en-s\">Metre match</div>", "不是每首詩都能配每個曲", "詩 90:1", "千古保障", evc(1, [L_METRE, L_CM, B_PS90])],
        ["重音對拍<div class=\"en-s\">Prosody</div>", "唱起來彆扭的字", "—", "千古保障", evc(1, [L_PROS])],
        ["樂句對語句<div class=\"en-s\">Phrase = sentence</div>", "換氣換在句子中間", "—", "千古保障", evc(1, [L_PROS])],
        ["情緒配合<div class=\"en-s\">Mood</div>", "歡喜的詞配悲傷的曲", "—", "普世歡騰", evc(1, [L_PROS, L_JOY])],
        ["字畫<div class=\"en-s\">Word painting</div>", "曲怎樣畫出字的意思", "詩 119:54", "—", evc(1, [L_WP, B_PS1195])],
        ["換曲<div class=\"en-s\">Tune change</div>", "同一首詩有多個曲調", "—", "千古保障；普世歡騰", evc(1, [L_OGOD, L_JOY, L_TUNE])],
    ]
    r32 = [
        ["格律相符", "音節數與詩步要對得上曲調", "維基：同格律、詩步也相符，可配任何同格律的曲", "千古保障（C.M.）", evc(1, [L_METRE], "可核對")],
        ["重音對拍", "重音字落在強拍或突出的旋律音，唱起來近乎說話", "維基 Prosody：重音音節落在重音拍或突出旋律音就是好 prosody", "千古保障", evc(1, [L_PROS], "可核對")],
        ["樂句對語句", "音樂的停頓放在說話會停的地方", "維基 Prosody", "千古保障", evc(1, [L_PROS], "可核對")],
        ["長音給重要的字", "不把長音配給不重要的音節", "維基 Prosody", "—", evc(1, [L_PROS], "可核對")],
        ["情緒配合", "憂傷的詞用小調和聲；也可刻意對比", "維基 Prosody：作曲者也可能用對比的情緒", "—", evc(1, [L_PROS], "可核對")],
        ["字畫", "曲反映詞的字面意思", "維基 Word painting：Handel《彌賽亞》valley 落在低音，exalted 上行；Thomas Campion（1601）批評過度字畫為「兒戲」", "—", evc(1, [L_WP], "可核對")],
        ["中文／粵語聲調", "字的聲調與旋律是否相合", "維基未討論；本站未核對中文聖詩實例", "—", ev(3, "待查證")],
    ]
    sub32 = sub("3.2 配合原則對照表（TEXT 文字型）",
                "<p>原則取自維基 Prosody (music)、Metre (hymn)、Word painting；<b>「好」的標準仍會因文化、時代與會眾而異</b>。</p>"
                + table(["原則", "意思", "依據", "本站詩例", "證據 · 查證連結"], r32)
                + callout("界線：", "中文聖詩常見「倒字」（字音聲調與旋律方向相反）的討論，本站尚未找到可核對的來源，不下斷言。", "warn"),
                block_tag="科型專屬 · TEXT")
    p["s3"] = t + "\n" + table31(r31) + "\n" + sub32

    c1 = hymn_card("千古保障", "O God, Our Help in Ages Past", "hymn_most_0084", [
        ("詞", "Isaac Watts；詩 90 篇改寫；1719 年收入《Psalms of David Imitated》"), ("曲", "ST. ANNE，William Croft，1708"),
        ("格律", "C.M. 86.86"), ("改動", "1738 年 John Wesley 把首句由 Our God 改為 O God")],
        vf("作者、年份、曲調來源、首句改動") + "：見 " + L_OGOD,
        extra_note="維基說：ST. ANNE 1708 年首刊，原意配詩篇 62 篇的一個版本；後來才與 Watts 的詩連在一起。")
    c2 = hymn_card("普世歡騰，救主降臨！", "Joy to the World", "hymn_most_0029", [
        ("詞", "Isaac Watts，1719；詩 98 篇與創 3 章的基督教解讀"), ("曲", "今日常用 ANTIOCH：1848 年 Lowell Mason 編；歸於 Handel 的曲調"),
        ("備註", "1719 年首刊時，附的曲調與今日不同")],
        vf("作者、年份、曲調來源") + "：見 " + L_JOY,
        extra_note="維基說：今日常用的曲調是 1848 年版本中第四個出版的版本。曲調歸於 Handel 是「歸屬」，不是定論。")
    r41 = [
        ["千古保障：詞", "Watts 1719；詩 90 篇改寫", "1738 年 Wesley 改首句", evc(1, [L_OGOD])],
        ["千古保障：曲", "ST. ANNE，1708 年首刊（Croft）；原意配詩篇 62 篇的版本", "後來才與 Watts 的詩連在一起", evc(1, [L_OGOD])],
        ["普世歡騰：詞", "Watts 1719；詩篇 98 與創 3 章的解讀", "標題 The Messiah's Coming and Kingdom", evc(1, [L_JOY])],
        ["普世歡騰：曲", "1719 年首刊的曲調與今日不同；今日 ANTIOCH 出自 1848 年 Mason 版本", "第四個出版的版本", evc(1, [L_JOY])],
        ["Watts 序言", "「配合舊詩篇本的曲調」；「Common Metre 可配通行的曲」", "維基引述；原書未核", evc(2, [L_JOY], "維基引述")],
    ]
    sub41 = sub("4.1 兩首詩的詞曲，怎樣走到一起", table(["問題", "答案（維基）", "備註", "證據 · 查證連結"], r41))
    sub42 = sub("4.2 三個觀察重點", """<ol>
<li><strong>詞與曲常常在不同時間誕生。</strong>《千古保障》的曲調 1708 年首刊，詞 1719 年出版。<span class="ev l1">可核對</span></li>
<li><strong>格律是橋，不是鎖。</strong>Watts 的序言與維基都說，同格律的曲可以換用。<span class="ev l1">可核對</span></li>
<li><strong>「配得好」是長期選擇的結果。</strong>《普世歡騰》今日常用的曲，是 1848 年才出版的第四個版本。<span class="ev l2">詮釋（本站觀察）</span></li>
</ol>""")
    f4 = flow(steps4(("曲調 1708", "ST. ANNE 首刊"), ("詞 1719", "Watts 詩篇改寫"), ("配上", "詞曲後來才相遇"), ("傳唱", "成為今日的《千古保障》")), "#0e7490")
    p["s4"] = f4 + "\n" + c1 + "\n" + c2 + "\n" + sub41 + "\n" + sub42

    s5 = std_s5(
        "格律縮寫與換曲條件（Metre (hymn)、Common metre）；prosody 的定義與標準（Prosody (music)）；字畫的例子與批評（Word painting）；ST. ANNE 與 Joy to the World 的詞曲歷史（維基）。",
        "三個檢查問題的選擇；「格律是橋，不是鎖」；各會眾對「配得好」的不同標準。",
        "中文、粵語聖詩的詞曲配合與聲調問題；華人詩本實例；Watts 序言的原文頁碼。",
        ['<a href="B01-4-rhyme-meter.html">B01.4 押韻與格律（站內）</a>', '<a href="B02-1-lyric-writing.html">B02.1 填詞（站內）</a>',
         '<a href="../prisms/prism_06_text_tune.html">十五看法 · 06 詞曲配合（站內）</a>', '<a href="../prisms/prism_05_tune.html">十五看法 · 05 曲調（站內）</a>',
         '<a href="../yt_library.html">聖詩影音庫（站內）</a>'],
        [wiki_li("Prosody (music)", "Prosody_(music)", OK), wiki_li("Word painting", "Word_painting", OK), wiki_li("Metre (hymn)", "Metre_(hymn)", OK),
         wiki_li("Common metre", "Common_metre", OK), wiki_li("Hymn tune", "Hymn_tune", OK),
         wiki_li("O God, Our Help in Ages Past", "O_God,_Our_Help_in_Ages_Past", OK), wiki_li("Joy to the World", "Joy_to_the_World", OK),
         ext_li("BibleGateway 和合本：詩篇 90 篇", bg_url("Psalm 90")), ext_li("BibleGateway 和合本：詩篇 119 篇", bg_url("Psalm 119"))],
        [yt_btn("yKP_XxCBDZY") + ' <a href="%s" target="_blank" rel="noopener">O God, Our Help in Ages Past（Grace Community Church，Sun Valley, CA；上傳者 Martijn de Groot）</a> %s' % (yt_url("yKP_XxCBDZY"), OK),
         yt_btn("z50HteIPWi8") + ' <a href="%s" target="_blank" rel="noopener">O God, Our Help in Ages Past · St. Anne（Andrew Remillard；1:21）</a> %s' % (yt_url("z50HteIPWi8"), OK)],
        ["本科講義（PDF／投影片） %s" % ev(3, "待製作"), "詞曲配合檢查表（可列印） %s" % ev(3, "待製作")],
        ["曲詞配合 · Text–tune matching", "韻律 · Prosody", "字畫 · Word painting", "格律 · Metre", "重音 · Stress", "樂句 · Phrase",
         "強拍 · Strong beat", "曲調 · Hymn tune", "換曲 · Re-tuning", "兒戲 · Childish observing (Campion)"],
        ["本頁只談英語聖詩；中文、粵語的聲調與旋律另需專門討論（待編入）。",
         "「配得好」的標準因時代、教派與文化而異；本站不給唯一答案。",
         '<span class="pending">待核</span> 中文聖詩的倒字實例；Watts 序言原文；各詩本對 ST. ANNE 作者的標注是否一致。'])

    s6 = std_s6(steps4(("看", "練習 A：四個問題"), ("玩", "配對小遊戲"), ("說", "練習 B：討論"), ("備", "練習 C：備課")),
                ("① 練習 A：檢查一首詩 · 5 分鐘 · 個人", "選一首站內詩，問四個問題：格律對嗎？重音落在強拍嗎？換氣在哪裡？長音給了哪個字？寫下一個你覺得很順和一個覺得彆扭的地方。",
                 "很順的是……彆扭的是……"),
                ("② 配對小遊戲：這句話說的是哪個原則？", "答案取自 3.2 的維基資料（第一層「可核對」）。"),
                ("③ 練習 B：小組討論 · 10 分鐘 · 小組", "你們教會有沒有「唱起來彆扭」的詩？是詞的問題、曲的問題，還是兩者不配？", "我們的討論記錄……"),
                ("④ 練習 C：備課 · 20 分鐘 · 教者", "設計 10 分鐘活動：用同一首 C.M. 的詞，換兩個 C.M. 曲調各唱一次，讓學員用四個問題比較。"),
                '<a href="B02-3-hymn-writing.html">打開 B02.3 聖詩寫作 →</a>',
                [("ST. ANNE 1708 年原本配什麼？", "維基：配詩篇 62 篇的一個版本。"),
                 ("什麼叫 prosody？", "把歌詞音節分配到旋律上的方式，讓字唱得像說話一樣自然。"),
                 ("字畫會不會過度？", "會。維基引 Thomas Campion（1601）批評過度字畫是「兒戲」。"),
                 ("中文聖詩的倒字怎辦？", "本站待查證；建議先找該詩本編者或音樂老師的意見。")],
                [("B02-3-hymn-writing.html", "同門 · 下一科", "B02.3 聖詩寫作", "詞與曲合成"),
                 ("B01-4-rhyme-meter.html", "同門 · 回看", "B01.4 押韻與格律", "格子先量好"),
                 ("A05-1-melody-harmony-writing.html", "跨門 · 音樂", "A05.1 旋律與和聲寫作", "先寫曲")] + STD_NEXT_TAIL)
    pairs = [("重音字要落在強拍或突出的旋律音", "重音對拍"), ("音樂的停頓要放在說話會停的地方", "樂句對語句"),
             ("不要把長音配給不重要的字", "長音給重要的字"), ("曲把 valley 唱低、exalted 唱高", "字畫"),
             ("ST. ANNE 1708 年先出，後來才配上 Watts 的詩", "詞曲後來才配對")]
    opts = ["重音對拍", "樂句對語句", "長音給重要的字", "字畫", "詞曲後來才配對"]
    return finish(p, s1, s2, p["s3"], p["s4"], s5, s6, pairs, opts)
