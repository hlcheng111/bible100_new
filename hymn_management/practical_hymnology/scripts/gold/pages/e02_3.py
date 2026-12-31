# -*- coding: utf-8 -*-
from pagekit import *
from mini import mk

FILE = "E02-3-african-churches.html"

L_AFRICA = W("英維基 Christianity in Africa", "Christianity_in_Africa")
L_NKOSI = W("英維基 Nkosi Sikelel' iAfrika", "Nkosi_Sikelel'_iAfrika")
L_SONTONGA = W("英維基 Enoch Sontonga", "Enoch_Sontonga")
L_CROWTHER = W("英維基 Samuel Ajayi Crowther", "Samuel_Ajayi_Crowther")
L_TELL = W("英維基 I Love to Tell the Story", "I_Love_to_Tell_the_Story")
B_PS47 = bib("詩 47:1", "Psalm 47:1")


def build():
    S = dict(
        code="E02.3", door="LIFE", zh="非洲教會", en="African Churches", type="LIFE 歷史文化型", typezh="歷史文化型",
        lens="看法 07 歷史 · 10 宣教", route="站內路線：各地教會（待編號）",
        lead="非洲的教會有很長的歷史，也有自己的歌。這一科只講五樣：非洲教會的歷史、衣索比亞教會、非洲自己的聖詩、Crowther 的翻譯、萬民歌頌；再用站內兩首詩，看看詩庫與非洲的關係。",
        hook="我們唱「我愛傳揚主福音」的時候，維基說，作者 Hankey 是在非洲宣教途中病後休養期間，寫下那首長詩。",
        w1=("I love to tell the story", "站內詩頁題為「我愛傳揚主福音」，曲 HANKEY（本站詩庫）。只引首句，不引全文。"),
        yt="Nkosi+Sikelel+iAfrika+hymn+choir", ytname="Nkosi Sikelel' iAfrika",
        w3=("萬民哪，你們都要拍掌！要用誇勝的聲音向神呼喊！", "詩 47:1", B_PS47),
        w4=("Christianity arrived to Africa in the 1st century AD; as of 2024, it is the largest religion on the continent.",
            "基督教在公元一世紀傳到非洲；到 2024 年，是非洲大陸最大的宗教。", L_AFRICA), w4name="非洲基督教",
        nb=[("E02.1 華人教會與華人詩歌", "華人的歌", "E02-1-chinese-church-chinese-hymnody.html"), ("E02.2 亞洲教會", "亞洲的歌", "E02-2-asian-churches.html"),
            ("E02.4 拉丁美洲教會", "拉美的歌", "E02-4-latin-american-churches.html"), ("E02.5 歐美傳統", "歐美的歌", "E02-5-european-american-traditions.html"),
            ("A06.2 民族音樂", "文化裡的音樂", "A06-2-ethnomusicology.html"), ("D03.6 本土詩歌與翻譯", "本色化", "D03-6-indigenous-hymnody-translation.html")],
        center="你在這裡 · 非洲的歌", caption="非洲教會在人生門的各地教會區：旁邊是華人教會、亞洲教會、拉丁美洲教會與歐美傳統，也連到民族音樂與本土詩歌。方塊都可以點。",
        intro=("<p><strong>非洲教會（African Churches）</strong>這一科問的是：非洲的教會有怎樣的歷史，又唱什麼歌？維基說，基督教在公元一世紀傳到非洲；"
               "詩 47:1 說：「萬民哪，你們都要拍掌」。本科只取五樣：<b>非洲教會的歷史、衣索比亞教會、非洲自己的聖詩、Crowther 的翻譯、萬民歌頌</b>。民族音樂見 A06.2，本土詩歌見 D03.6。</p>"),
        three=[("為什麼要學", "非洲是今日基督徒最多的大陸之一；知道非洲教會的歷史與歌，才不會只用一種眼光看世界教會。"),
               ("學完你能做什麼", "能說出基督教何時傳到非洲；能說出衣索比亞教會的特別之處；能說出一首非洲自己的聖詩；不用刻板印象概括非洲的教會音樂。"),
               ("這科不做什麼", "不用幾個詞概括整個非洲；不評論任何一國教會的音樂；不替任何教會定論。")],
        who=[("小白", "先聽一遍非洲自己的聖詩，說說你聽到了什麼。"),
             ("教者", "用 4.1 的兩首詩，讓學員說說「站內的詩庫與非洲有什麼關係」。"),
             ("學者", "想核對，請看第 5 段與英維基各條目。")],
        f2=(("聽", "聽非洲的歌"), ("問", "問歷史"), ("看", "看多樣"), ("敬", "敬重不同")),
        warn="非洲有五十多個國家與許多語言，教會的音樂非常多樣；本頁只列維基的基本事實，不以刻板印象概括，也不評論任何一國教會的音樂。",
        t32="非洲教會五件事", r32intro="下表取自英維基；<b>只取最基本的事實</b>，不是非洲教會史。",
        tree=[("歷史", ["一世紀", "衣索比亞"]), ("歌", ["Nkosi", "翻譯"]), ("詩例", ["我愛傳揚", "站內缺口"])],
        r31=[
            ["非洲教會的歷史<div class=\"en-s\">Christianity in Africa</div>", "維基：基督教公元一世紀傳到非洲；2024 年是非洲最大的宗教", "詩 47:1", "—", evc(1, [L_AFRICA, B_PS47])],
            ["衣索比亞教會", "維基：衣索比亞教會不是靠歐洲宣教士而成為基督教的，有自己獨特的習俗與聖經正典", "—", "—", evc(1, [L_AFRICA])],
            ["Nkosi Sikelel' iAfrika", "維基：1897 年由 Enoch Sontonga 在約翰內斯堡附近的衛理公會宣教學校所作；意思是「主啊，求你賜福非洲」", "—", "—", evc(1, [L_NKOSI, L_SONTONGA])],
            ["Crowther 的翻譯", "維基：Crowther 把《公禱書》翻成約魯巴語，也編寫約魯巴語語法", "—", "—", evc(1, [L_CROWTHER])],
            ["萬民歌頌", "詩 47:1 邀請萬民拍掌呼喊；連到各地用自己的方式敬拜，是詮釋", "詩 47:1", "—", evc(2, [B_PS47], "詮釋")],
        ],
        r32=[
            ["早期的非洲基督徒", "維基：多位北非基督徒影響了早期教會的發展與教義，如特土良、俄利根、亞他那修、奧古斯丁", "—", "—", evc(1, [L_AFRICA], "可核對")],
            ["亞克蘇姆帝國", "維基：四世紀的亞克蘇姆帝國（今衣索比亞與厄立特里亞）成為最早以基督教為國教的地區之一", "—", "—", evc(1, [L_AFRICA], "可核對")],
            ["Nkosi 的音樂", "維基：四部和聲支持重複的旋律，兼有西方聖詩寫法與南非本土旋律的特色", "—", "—", evc(1, [L_NKOSI], "可核對")],
            ["Nkosi 的歷史", "維基：1899 年首次公開唱出，後來成為泛非洲的解放之歌，多國國歌採用了它的版本", "—", "—", evc(1, [L_NKOSI], "可核對")],
            ["作者 Sontonga", "維基：南非作曲家，先作第一節與副歌；後來 Mqhayi 另加了七節", "—", "—", evc(1, [L_SONTONGA], "可核對")],
        ],
        bound_h="界線：", bound_t="非洲各國、各教會的音樂非常多樣，本頁不以「鼓」「律動」等詞概括；站內詩庫目前沒有一首已核實的非洲來源詩，本頁如實列出，不借用未核實的說法。",
        cards=[
            dict(zh="我愛傳揚主福音", en="I Love to Tell the Story", id="hymn_most_0064", rows=[
                ("題目", "I Love to Tell the Story（本站詩庫）"),
                ("詞", "Katherine Hankey，1866 年（維基）"),
                ("與非洲的關係", "維基：Hankey 在非洲宣教途中病後休養期間寫成"),
                ("狀態", "維基有專條，可核對")],
                ver=vf("詞的來歷") + "：見 " + L_TELL + "。",
                note="這首詩不是非洲人所作；它是外來宣教者在非洲寫下的詩，不能代表非洲教會自己的歌。"),
            dict(zh="耶穌，耶穌，用疼充滿阮", en="Jesu, Jesu, Fill Us with Your Love", id="hymn_most_0069", rows=[
                ("題目", "Jesu, Jesu, Fill Us with Your Love（本站詩庫題為「耶穌，耶穌，用疼充滿阮」）"),
                ("詞", "Tom Colvin（本站詩庫）"),
                ("曲", "CHEREPONI（本站詩庫）"),
                ("狀態", "本頁未取得可核對的專條")],
                ver=vf("詩庫資料") + "：<span class=\"ev l3\">待查證</span> 詩與非洲的關係。",
                note="本站只列詩庫資料；曲調來源與詩的背景暫未核實，也不採用未經核實的說法。"),
        ],
        t41="站內兩首：詩庫與非洲的關係",
        r41=[["我愛傳揚主福音（0064）", "宣教者在非洲病後寫下的詩；不是非洲教會自己的歌", "維基：Hankey 在非洲宣教途中寫成", evc(1, [L_TELL])],
             ["耶穌，耶穌，用疼充滿阮（0069）", "曲調名 CHEREPONI；與非洲的關係待查", "詩庫資料；背景待查", evc(3, [], "待查證")]],
        obs=[("非洲教會的歷史很長。", "維基說，基督教公元一世紀傳到非洲，衣索比亞教會更不是靠歐洲宣教士而成立的。", "l1"),
             ("非洲有自己的聖詩。", "維基說，Nkosi Sikelel' iAfrika 是 Sontonga 1897 年所作，後來成為泛非洲的解放之歌。", "l1"),
             ("各地以不同方式敬拜。", "把詩 47:1 連到各地的敬拜方式，是教學上的詮釋，不是維基的記載。", "l2")],
        l1="Christianity in Africa、Nkosi Sikelel' iAfrika、Enoch Sontonga、Samuel Ajayi Crowther、I Love to Tell the Story（英維基）；詩 47:1（和合本）。",
        l2="「各地以不同方式敬拜」等教學說明；詩與各地教會的對應。",
        l3="詩庫中與非洲有關的詩；各國教會的實際音樂；影片；教學的課時安排。",
        internal=[("E02-1-chinese-church-chinese-hymnody.html", "E02.1 華人教會與華人詩歌（站內）"), ("E02-4-latin-american-churches.html", "E02.4 拉丁美洲教會（站內）"),
                  ("A06-2-ethnomusicology.html", "A06.2 民族音樂（站內）"), ("../prisms/prism_07_history.html", "十五看法 · 07 歷史（站內）"),
                  ("../prisms/prism_10_mission.html", "十五看法 · 10 宣教（站內）"), ("../yt_library.html", "聖詩影音庫（站內）")],
        wiki=[("Christianity in Africa", "Christianity_in_Africa"), ("Nkosi Sikelel' iAfrika", "Nkosi_Sikelel'_iAfrika"), ("Enoch Sontonga", "Enoch_Sontonga"),
              ("Samuel Ajayi Crowther", "Samuel_Ajayi_Crowther"), ("I Love to Tell the Story", "I_Love_to_Tell_the_Story")],
        card_name="非洲教會檢視卡（可列印）",
        terms=["非洲教會 · African churches", "衣索比亞教會 · Ethiopian church", "解放之歌 · Liberation song", "國歌 · National anthem", "翻譯 · Translation", "宣教士 · Missionary",
               "本土 · Indigenous", "多樣 · Diversity", "約魯巴語 · Yoruba", "四部和聲 · Four-part harmony"],
        bounds=["尚未有已核實的影片；請自行搜尋判斷。",
                "非洲各國、各教會的音樂，本站不以刻板印象概括。",
                '<span class="pending">待核</span> 詩庫中與非洲有關的詩。'],
        f6=(("聽", "練習 A：聽非洲"), ("玩", "配對小遊戲"), ("說", "練習 B：討論"), ("備", "練習 C：備課")),
        ex=(("① 練習 A：聽非洲 · 5 分鐘 · 個人", "聽 Nkosi Sikelel' iAfrika 一遍，寫下你聽到的一個特點，與一個你想問的問題。", "我的一句話……"),
            ("② 配對小遊戲：這句話說的是什麼？", "答案取自 3.2 與維基 Christianity in Africa、Nkosi Sikelel' iAfrika（第一層「可核對」）。"),
            ("③ 練習 B：小組討論 · 10 分鐘 · 小組", "我們的詩庫該怎樣補上非洲教會自己的歌，才不會只是外來者的眼光？（討論，沒有標準答案）", "我們的討論記錄……"),
            ("④ 練習 C：備課 · 20 分鐘 · 教者", "設計一個 15 分鐘活動：用〈我愛傳揚主福音〉與 Nkosi Sikelel' iAfrika，帶學員比較「外來者寫的詩」與「當地人寫的詩」。結尾說明：非洲教會非常多樣。"),
            '<a href="A06-2-ethnomusicology.html">打開 A06.2 民族音樂 →</a>',
            [("E02-4-latin-american-churches.html", "同區 · 下一科", "E02.4 拉丁美洲教會", "拉美的歌"),
             ("E02-2-asian-churches.html", "同區 · 前科", "E02.2 亞洲教會", "亞洲的歌"),
             ("D03-6-indigenous-hymnody-translation.html", "延伸", "D03.6 本土詩歌與翻譯", "本色化")]),
        qa=[("基督教何時傳到非洲？", "公元一世紀。"), ("Nkosi Sikelel' iAfrika 是哪一年所作？", "1897 年。"),
            ("誰把《公禱書》翻成約魯巴語？", "Crowther。"), ("衣索比亞教會有什麼特別？", "不是靠歐洲宣教士而成為基督教的。")],
        pairs=[("公元一世紀傳到非洲", "基督教"), ("1897 年的非洲聖詩", "Nkosi Sikelel' iAfrika"), ("作 Nkosi 的人", "Enoch Sontonga"),
               ("把公禱書譯成約魯巴語", "Crowther"), ("在非洲病後寫下的長詩", "我愛傳揚主福音")],
    )
    return mk(S)
