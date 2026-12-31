# -*- coding: utf-8 -*-
from pagekit import *

FILE = "B01-4-rhyme-meter.html"

L_METRE = W("英維基 Metre (hymn)", "Metre_(hymn)")
L_CM = W("英維基 Common metre", "Common_metre")
L_LM = W("英維基 Long metre", "Long_metre")
L_RHYME = W("英維基 Rhyme", "Rhyme")
L_TUNE = W("英維基 Hymn tune", "Hymn_tune")
L_AG = W("英維基 Amazing Grace", "Amazing_Grace")
L_OLNEY = W("英維基 Olney Hymns", "Olney_Hymns")
B_PS96 = bib("詩 96:1", "Psalm 96:1")
B_EPH = bib("弗 5:19", "Ephesians 5:19")


def bars():
    rows = [("C.M. 8.6.8.6", [8, 6, 8, 6], "#be185d"), ("L.M. 8.8.8.8", [8, 8, 8, 8], "#0e7490"), ("S.M. 6.6.8.6", [6, 6, 8, 6], "#6d28d9")]
    out = ""
    y = 40
    for name, ls, c in rows:
        out += '<text x="10" y="%d" font-size="14" font-weight="800" fill="%s">%s</text>' % (y + 14, c, name)
        for i, n in enumerate(ls):
            out += '<rect x="150" y="%d" width="%d" height="14" rx="4" fill="%s" opacity="%s"/>' % (y + i * 18 - 2, n * 40, c, "0.9" if n == 8 else "0.55")
            out += '<text x="%d" y="%d" font-size="11" fill="#fff" font-weight="800">%d</text>' % (158, y + i * 18 + 9, n)
        y += 92
    return ('<svg viewBox="0 0 520 300" role="img" aria-labelledby="d2aT d2aD" width="520"><title id="d2aT">三種最常見的聖詩格律</title>'
            '<desc id="d2aD">用橫條長度表示每行音節數：C.M. 每節四行，音節依序為 8、6、8、6；L.M. 四行都是 8；S.M. 依序為 6、6、8、6。</desc>'
            '<text x="10" y="22" font-size="13" fill="#5b4fa3">每條橫線 = 一行詞；長度 = 音節數</text>%s</svg>' % out)


def build():
    p = dict(code="B01.4", door="TEXT", zh="押韻與格律", en="Rhyme and Metre", type_label="TEXT 文字型",
             lens_badge="看法 03 文字 · 06 詞曲配合", route_badge="站內路線：文字詩學（待編號）")
    p["lead"] = ("為什麼很多聖詩可以換一個曲調唱？因為它們共用同一個「格子」：每行幾個音節、重音落在哪裡、哪幾行押韻。"
                 "這個格子叫格律。學會三個縮寫 C.M.、L.M.、S.M.，你就能看懂詩本後面的「格律索引」。")
    hook = "我們唱「奇異恩典」的時候，每一行其實有固定的音節數——8、6、8、6，數一數就知道。"
    p["opening"] = opening(
        hook,
        '<blockquote>Amazing grace, how sweet the sound<br>That saved a wretch like me.<br>I once was lost, but now am found,<br>Was blind, but now I see.</blockquote>'
        '<p class="zh-t">John Newton（1779 年；公有領域）第一節。數一數：8-6-8-6。站內詩頁題為「奇異恩典」。</p>',
        '<p style="margin:0 0 6px">%s %s Olney Hymns 的歷史簡介 <span class="pending">頻道待標</span></p>'
        '<p class="zh-t">這個影片介紹《奇異恩典》的出處詩集；聽的時候，留意哪一行長、哪一行短，哪兩行的字尾聲音相同。</p>'
        '<div class="player" data-player></div>' % (yt_btn("0LjEfJ8xJ1A"), med("YouTube", yt_url("0LjEfJ8xJ1A"))),
        '<blockquote>你們要向耶和華唱新歌！全地都要向耶和華歌唱！<br>—— 詩 96:1（和合本）</blockquote>' + B_PS96
        + '<p class="zh-t">「唱新歌」的新詩要放進舊曲或新曲，格律就是橋。</p>',
        '<span class="pending">名人引文待補</span>'
        '<blockquote>A hymn may be sung to any tune in the same metre, as long as the poetic foot (such as iambic, trochaic) also conforms.</blockquote>'
        '<p class="zh-t"><b>這是維基對聖詩格律的說明，不是某位名人的話。</b>意譯：只要格律相同、詩步也相符，一首詩可以配任何同格律的曲調。</p>' + L_METRE)

    neighbors = [
        dict(label="B01.1 文學賞析", sub="先讀懂詩", href="B01-1-literary-appreciation.html"),
        dict(label="B01.2 詩學", sub="詩的體裁", href="B01-2-poetics-poetic-forms.html"),
        dict(label="B01.3 修辭", sub="詞的力量", href="B01-3-rhetoric.html"),
        dict(label="B01.5 象徵比喻", sub="詞的意象", href="B01-5-symbol-metaphor.html"),
        dict(label="B02.2 曲詞配合", sub="格律怎樣配曲", href="B02-2-text-tune-matching.html"),
        dict(label="A01.3 節奏", sub="拍子與音節", href="A01-3-rhythm.html"),
    ]
    intro = ('<p><strong>押韻與格律（Rhyme and Metre）</strong>問兩件事：一行有幾個音節、重音怎樣排（格律）；字尾聲音是否相同（押韻）。'
             '維基說，聖詩格律是「用音節數把詞與曲調配起來的方法」。本科只講英語聖詩常見的幾種；<b>中文與粵語的押韻、聲調另有規則，本科未涵蓋</b>。</p>')
    three = [
        ("為什麼要學", "詩本後面的格律索引、同一首詩可配不同曲，都靠格律。看懂它，就知道為什麼某首詩能換曲唱。"),
        ("學完你能做什麼", "能數出一首詩每行的音節；認出 C.M.、L.M.、S.M.；知道為什麼不是任何詩都能配任何曲。"),
        ("這科不做什麼", "不教中文平仄與粵語聲調（待編）；不教寫詞（見 B02.1）；不評哪種格律比較好。"),
    ]
    who = [("小白", "先數開場《奇異恩典》第一節，再看第 2 段的橫條圖。"),
           ("教者", "備課要講格律時，用 3.2 的格律速查表。"),
           ("學者", "想查來源，請看第 5 段的證據三層與資料清單。")]
    s1 = std_s1("d1", "B01.4", "押韻與格律", "你在這裡 · 詞的格子", neighbors, DOORS["TEXT"]["c"],
                "押韻與格律在文字門的中間：先讀懂詩（B01.1），再看格律，最後到曲詞配合（B02.2）。方塊都可以點。", intro, three, who)

    s2 = figure(bars(), "<b>圖 A · 三種格律：</b>音節數與縮寫取自維基 Metre (hymn)：C.M. 8.6.8.6；L.M. 8.8.8.8；S.M. 6.6.8.6。") + "\n" + flow(
        steps4(("數音節", "每行幾個"), ("找重音", "輕重怎樣排"), ("看押韻", "哪幾行字尾相同"), ("對曲調", "同格律才能換")), "#0e7490")
    s2 += callout("小提醒：", "維基也說，同格律還要詩步（抑揚格、揚抑格）相符，才能順利換曲，不是只數音節。", "warn")

    t = tree("押韻與格律", [
        ("格律", ["音節數（8.6.8.6）", "詩步（抑揚、揚抑）", "常用縮寫 C.M. L.M. S.M."]),
        ("押韻", ["完全韻", "行末韻位（ABAB）"]),
        ("換曲", ["格律索引", "同格律異曲"]),
    ])
    r31 = [
        ["音節數<div class=\"en-s\">Syllable count</div>", "不知道一行該有幾個音", "詩 96:1", "奇異恩典", evc(1, [L_METRE, B_PS96])],
        ["常用縮寫<div class=\"en-s\">C.M. · L.M. · S.M.</div>", "詩本後面那些縮寫是什麼", "—", "奇異恩典；萬古；福哉主愛", evc(1, [L_METRE, L_CM, L_LM])],
        ["詩步<div class=\"en-s\">Iambic · Trochaic</div>", "為什麼同樣音節數也不一定能換曲", "—", "神聖主愛", evc(1, [L_METRE])],
        ["押韻<div class=\"en-s\">Rhyme</div>", "哪幾行該押韻", "—", "奇異恩典", evc(1, [L_RHYME, L_CM])],
        ["換曲<div class=\"en-s\">Tune swapping</div>", "同一首詩配多個曲", "弗 5:19", "奇異恩典", evc(1, [L_CM, L_TUNE, B_EPH])],
        ["例外<div class=\"en-s\">Irregular</div>", "有些詩每節不一樣長", "—", "齊來，忠信聖徒", evc(1, [L_METRE])],
    ]
    r32 = [
        ["C.M.（Common Metre）", "8.6.8.6", "抑揚格；四步、三步交替", "第 2、4 行押韻；有時 1、3 也押", "奇異恩典", evc(1, [L_METRE, L_CM], "可核對")],
        ["L.M.（Long Metre）", "8.8.8.8", "抑揚四步", "第 2、4 行押韻；常 1、3 也押", "普天之下萬民萬族；每逢思念奇妙十架", evc(1, [L_LM], "可核對")],
        ["S.M.（Short Metre）", "6.6.8.6", "抑揚格", "第 2、4 行押韻；有時 1、3 也押", "福哉主愛聖徒", evc(1, [L_METRE], "可核對")],
        ["8.7.8.7", "8.7.8.7", "多為揚抑格（強弱）", "—", "神聖主愛超乎萬愛", evc(1, [L_METRE], "可核對")],
        ["10.10.10.10", "10.10.10.10", "—", "—", "與主同住", evc(1, [L_METRE], "可核對")],
        ["揚抑抑格", "—", "維基舉為例：Great Is Thy Faithfulness", "—", "祢的信實廣大", evc(1, [L_METRE], "可核對")],
        ["不規則 Irregular", "每節不同", "—", "—", "齊來，忠信聖徒", evc(1, [L_METRE], "可核對")],
    ]
    sub32 = sub("3.2 格律速查表（TEXT 文字型）",
                "<p>縮寫、音節數與例子取自維基 Metre (hymn)、Common metre、Long metre；本站只列最常見的，並對應站內詩例。</p>"
                + table(["格律", "音節數", "詩步／重音", "押韻（維基）", "本站詩例", "證據 · 查證連結"], r32)
                + callout("界線：", "各地、各時期的格律名稱略有不同（維基提到 Peculiar Metre 等已少用的名稱）。中文詩與粵語聲調不在本表範圍。", "warn"),
                block_tag="科型專屬 · TEXT")
    p["s3"] = t + "\n" + table31(r31) + "\n" + sub32

    c1 = hymn_card("奇異恩典", "Amazing Grace, How Sweet the Sound", "hymn_most_0121", [
        ("詞", "John Newton；1779 年首刊"), ("格律", "C.M. 8.6.8.6（維基）"), ("曲", "今日最常配 NEW BRITAIN；首刊後 56 年才配上"),
        ("出處", "Olney Hymns")],
        vf("作者、格律、首刊年份與配曲時間") + "：見 " + L_CM + " " + L_AG + " " + L_OLNEY,
        extra_note="維基說，因為同屬 C.M.，《奇異恩典》的詞可以換唱《House of the Rising Sun》等曲。曲調是否適合崇拜，須由教會判斷。")
    c2 = hymn_card("福哉主愛聖徒", "Blest Be the Tie That Binds", "hymn_most_0063", [
        ("詞", "John Fawcett"), ("格律", "S.M. 6.6.8.6（維基 Metre (hymn) 列為例）"), ("曲", "站內詩頁標 DENNIS"),
        ("備註", "詞曲年份本站未逐項核對")],
        vf("S.M. 格律") + "：見 " + L_METRE,
        extra_note="這張卡只為說明 S.M.：第三行比其他行長，是最容易認的特徵。")
    r41 = [
        ["《奇異恩典》", "C.M. 8.6.8.6；第 2、4 行押韻", "詞 1779 年首刊；NEW BRITAIN 曲調於 56 年後配上", evc(1, [L_CM, L_AG])],
        ["《福哉主愛聖徒》", "S.M. 6.6.8.6", "維基以它為 S.M. 例子", evc(1, [L_METRE])],
        ["《普天之下萬民萬族》", "L.M. 8.8.8.8；詩 100 篇的改寫；曲調來自 16 世紀日內瓦詩篇", "維基 Long metre", evc(1, [L_LM])],
        ["《每逢思念奇妙十架》", "L.M.；維基稱為耶穌受難日常用詩", "維基 Long metre", evc(1, [L_LM])],
        ["《神聖主愛超乎萬愛》", "8.7.8.7，揚抑格", "維基舉開頭兩行為例", evc(1, [L_METRE])],
    ]
    sub41 = sub("4.1 站內詩例的格律", table(["詩", "格律／押韻", "備註", "證據 · 查證連結"], r41))
    sub42 = sub("4.2 三個觀察重點", """<ol>
<li><strong>同格律可換曲。</strong>維基說，只要格律與詩步相符，一首詩可以配任何同格律的曲。<span class="ev l1">可核對</span></li>
<li><strong>詞與曲不一定同時誕生。</strong>《奇異恩典》1779 年首刊，過了 56 年才配上今日常用曲。<span class="ev l1">可核對</span></li>
<li><strong>能換不等於該換。</strong>能不能換、適不適合你的會眾，是教學判斷。<span class="ev l2">詮釋（本站觀察）</span></li>
</ol>""")
    f4 = flow(steps4(("詞", "奇異恩典（C.M.）"), ("格律", "8.6.8.6"), ("曲調", "NEW BRITAIN 或其他 C.M. 曲"), ("結果", "同一首詩，不同聲音")), "#0e7490")
    p["s4"] = f4 + "\n" + c1 + "\n" + c2 + "\n" + sub41 + "\n" + sub42

    s5 = std_s5(
        "C.M.、L.M.、S.M. 的音節數與押韻位置；《奇異恩典》1779 年首刊、56 年後配曲的說法；Old Hundredth 屬 L.M.（維基）；詩 96:1、弗 5:19（和合本）。",
        "「格律是詞與曲之間的橋」；「能換曲不等於該換」；格律與詩步的關係對教學的意義。",
        "中文、粵語聖詩的押韻與聲調；華人教會常用的格律索引；各詩本的格律標註是否一致。",
        ['<a href="B01-2-poetics-poetic-forms.html">B01.2 詩學與詩體（站內）</a>', '<a href="B02-2-text-tune-matching.html">B02.2 曲詞配合（站內）</a>',
         '<a href="../prisms/prism_03_text.html">十五看法 · 03 文字（站內）</a>', '<a href="../prisms/prism_06_text_tune.html">十五看法 · 06 詞曲配合（站內）</a>',
         '<a href="../yt_library.html">聖詩影音庫（站內）</a>'],
        [wiki_li("Metre (hymn)", "Metre_(hymn)", OK), wiki_li("Common metre", "Common_metre", OK), wiki_li("Long metre", "Long_metre", OK),
         wiki_li("Rhyme", "Rhyme", OK), wiki_li("Hymn tune", "Hymn_tune", OK), wiki_li("Amazing Grace", "Amazing_Grace", OK),
         wiki_li("Olney Hymns", "Olney_Hymns"),
         ext_li("BibleGateway 和合本：詩篇 96 篇", bg_url("Psalm 96")), ext_li("BibleGateway 和合本：以弗所書 5 章", bg_url("Ephesians 5"))],
        [yt_btn("0LjEfJ8xJ1A") + ' <a href="%s" target="_blank" rel="noopener">Olney Hymns 歷史簡介（頻道待標）</a> %s' % (yt_url("0LjEfJ8xJ1A"), OK)],
        ["本科講義（PDF／投影片） %s" % ev(3, "待製作"), "格律速查卡（可列印） %s" % ev(3, "待製作")],
        ["格律 · Metre", "音節 · Syllable", "抑揚格 · Iambic", "揚抑格 · Trochaic", "押韻 · Rhyme", "四行詩節 · Quatrain",
         "常用格律 · Common metre (C.M.)", "長格律 · Long metre (L.M.)", "短格律 · Short metre (S.M.)", "格律索引 · Metrical index"],
        ["本頁只談英語聖詩；中文詩的平仄、粵語聲調與「倒字」問題不在此，待編入 B02.2。",
         "各地詩本對格律的叫法與縮寫略有不同；有些縮寫已少用。",
         '<span class="pending">待核</span> 中文聖詩的押韻慣例；華人詩本的格律索引；詩 96:1 與格律的連結只是教學比喻。'])

    s6 = std_s6(steps4(("看", "練習 A：數音節"), ("玩", "配對小遊戲"), ("說", "練習 B：討論"), ("備", "練習 C：備課")),
                ("① 練習 A：數一首詩 · 5 分鐘 · 個人", "選一首站內英文詩，數每行音節，寫成 8.6.8.6 這樣的數字。再問：它屬哪一種？哪兩行押韻？", "每行音節……格律是……押韻的行是……"),
                ("② 配對小遊戲：這個格律是什麼？", "答案取自 3.2 的維基定義（第一層「可核對」）。"),
                ("③ 練習 B：小組討論 · 10 分鐘 · 小組", "你們教會有沒有把一首詩換曲唱的經驗？為什麼換？會眾有什麼反應？", "我們的討論記錄……"),
                ("④ 練習 C：備課 · 20 分鐘 · 教者", "設計 5 分鐘活動：用《奇異恩典》的詞，換一個 C.M. 曲調試唱，再問：哪裡順、哪裡別扭？"),
                '<a href="B02-2-text-tune-matching.html">打開 B02.2 曲詞配合 →</a>',
                [("C.M. 的音節是什麼？", "8.6.8.6。"),
                 ("S.M. 與 C.M. 最大的不同？", "S.M. 是 6.6.8.6，前兩行短，第三行最長。"),
                 ("為什麼同格律才能換曲？", "音節數與詩步要對得上曲調的節拍與重音。"),
                 ("維基怎樣看詩步不規則的詩？", "維基說，好的聖詩很少有明顯的格律替換；但也有例外，如「齊來，忠信聖徒」屬不規則。")],
                [("B02-2-text-tune-matching.html", "同門 · 下一科", "B02.2 曲詞配合", "格律怎樣配曲"),
                 ("B01-2-poetics-poetic-forms.html", "同門 · 詩體", "B01.2 詩學與詩體", "詩的體裁"),
                 ("A01-3-rhythm.html", "跨門 · 音樂", "A01.3 節奏", "拍子與音節")] + STD_NEXT_TAIL)
    pairs = [("8.6.8.6 的四行詩節", "C.M."), ("8.8.8.8 的四行詩節", "L.M."), ("6.6.8.6，第三行最長", "S.M."),
             ("每節音節數不一致的詩", "不規則格律"), ("重音為「強弱」的 8.7.8.7 詩", "揚抑格")]
    opts = ["C.M.", "L.M.", "S.M.", "不規則格律", "揚抑格"]
    return finish(p, s1, s2, p["s3"], p["s4"], s5, s6, pairs, opts)
