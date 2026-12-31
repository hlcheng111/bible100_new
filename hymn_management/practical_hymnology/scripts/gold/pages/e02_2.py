# -*- coding: utf-8 -*-
from pagekit import *
from mini import mk

FILE = "E02-2-asian-churches.html"

L_ASIA = W("英維基 Christianity in Asia", "Christianity_in_Asia")
L_CHN = W("英維基 Christianity in China", "Christianity_in_China")
L_IND = W("英維基 Christianity in India", "Christianity_in_India")
L_KOR = W("英維基 Christianity in Korea", "Christianity_in_Korea")
L_HUP = W("英維基 Hymns of Universal Praise", "Hymns_of_Universal_Praise")
L_JLM = W("英維基 Jesus Loves Me", "Jesus_Loves_Me")
L_AW = W("英維基 Anna Bartlett Warner", "Anna_Bartlett_Warner")
B_PS117 = bib("詩 117:1", "Psalm 117:1")


def build():
    S = dict(
        code="E02.2", door="LIFE", zh="亞洲教會", en="Asian Churches", type="LIFE 歷史文化型", typezh="歷史文化型",
        lens="看法 07 歷史 · 09 教會", route="站內路線：教會歷史（待編號）",
        lead="亞洲的教會有很古老的根。這一科只講五樣：亞洲的根、印度、中國、韓國、亞洲的詩本；再用站內兩首詩，看看詩歌怎樣在不同地方被唱。",
        hook="我們唱「耶穌愛我」的時候，唱的是一首 1860 年寫給垂死孩子的詩；維基說，它出自 Anna Bartlett Warner，曲調 1862 年由 Bradbury 加上，後來成為英語教會常唱的詩歌。",
        w1=("Jesus loves me, this I know", "站內詩頁題為「耶穌愛我！我知道」，標為 Anna B. Warner（本站詩庫）。只引首句；本站不引全文。"),
        yt="Jesus+Loves+Me+this+I+know+hymn", ytname="Jesus Loves Me",
        w3=("萬國啊，你們都當讚美耶和華！萬民哪，你們都當頌讚他！", "詩 117:1", B_PS117),
        w4=("Christianity in Asia has its roots in the very inception of Christianity, which originated from the life and teachings of Jesus in 1st-century Roman Judea.",
            "亞洲的基督教，根源於基督教的起初，源自耶穌在一世紀羅馬猶太地的生平與教導。", L_ASIA), w4name="亞洲的基督教",
        nb=[("E02.1 華人教會與詩歌", "華人的詩歌", "E02-1-chinese-church-chinese-hymnody.html"), ("E02.3 非洲教會", "非洲的詩歌", "E02-3-african-churches.html"),
            ("E02.4 拉丁美洲教會", "拉美的詩歌", "E02-4-latin-american-churches.html"), ("E02.5 歐美傳統", "歐美的詩歌", "E02-5-european-american-traditions.html"),
            ("E02.7 文化神學", "文化與信仰", "E02-7-theology-of-culture.html"), ("E01.4 宣教史", "福音的傳播", "E01-4-mission-history.html")],
        center="你在這裡 · 亞洲教會", caption="亞洲教會在人生門的歷史文化區：旁邊是華人教會、非洲、拉美、歐美傳統與文化神學，也連到宣教史。方塊都可以點。",
        intro=("<p><strong>亞洲教會（Asian Churches）</strong>這一科問的是：亞洲的教會有什麼歷史？詩歌在其中怎樣被唱？維基說，亞洲的基督教根源於基督教的起初；"
               "照傳統說法，使徒多馬曾把福音帶到波斯與印度。本科只取五樣：<b>亞洲的根、印度、中國、韓國、亞洲的詩本</b>。華人教會見 E02.1，宣教史見 E01.4。</p>"),
        three=[("為什麼要學", "亞洲的教會常被當成「新」的；知道它的古老，才不會把基督教只當成西方的。"),
               ("學完你能做什麼", "能說出亞洲基督教的古老根源；能說出印度、中國、韓國各一個歷史事實；能說出《普天頌讚》的編輯特點；能分辨「維基說」與「教學詮釋」。"),
               ("這科不做什麼", "不寫完整的亞洲教會史；不評論各國的宗教政策；不給任何國家的教會數字下定論。")],
        who=[("小白", "先讀開場詩的第一行，想想你的教會裡，誰教你唱這首詩。"),
             ("教者", "用 4.1 的兩首詩，讓學員說說「這首詩是從哪裡來的」。"),
             ("學者", "想核對，請看第 5 段與英維基各條目。")],
        f2=(("根", "亞洲的根"), ("地", "各地的教會"), ("本", "詩本與本地"), ("今", "今日的我們")),
        warn="各國教會的歷史與現況，維基各有不同的說明，數字常有爭議；本頁只列基本的事實，不評各國的宗教政策。",
        t32="亞洲教會五件事", r32intro="下表取自英維基；<b>只取最基本的事實</b>，不是完整的亞洲教會史。",
        tree=[("根源", ["一世紀", "多馬"]), ("各地", ["印度", "中國", "韓國"]), ("詩本", ["普天頌讚"])],
        r31=[
            ["亞洲的根<div class=\"en-s\">Roots</div>", "維基：根源於基督教的起初；亞美尼亞於 301 年成為第一個以基督教為國教的國家", "詩 117:1", "—", evc(1, [L_ASIA, B_PS117])],
            ["印度<div class=\"en-s\">India</div>", "維基：照傳統，多馬在主後 52 年到達；學者共識是遲至 600 年，馬拉巴爾已有基督徒群體", "—", "—", evc(1, [L_IND])],
            ["中國<div class=\"en-s\">China</div>", "維基：東方教會於 7 世紀唐朝傳入；16 世紀由耶穌會重新引入；19 世紀初新教宣教", "—", "—", evc(1, [L_CHN])],
            ["韓國<div class=\"en-s\">Korea</div>", "維基：天主教由學者從中國帶入；1883 年成立第一所新教教會 Sorae Church", "—", "—", evc(1, [L_KOR])],
            ["普天頌讚<div class=\"en-s\">Hymns of Universal Praise</div>", "維基：1936 年出版的中文詩本；六個宗派合編；要求至少 10% 是中國曲調", "詩 117:1", "—", evc(1, [L_HUP, B_PS117])],
        ],
        r32=[
            ["亞洲的根", "維基：根源於基督教的起初；使徒多馬照傳統曾到波斯與印度；4 世紀成為東羅馬帝國亞洲各省的主要宗教", "詩 117:1", "—", evc(1, [L_ASIA, B_PS117], "可核對")],
            ["印度", "維基：印度擁有世上最古老的連續基督教傳統之一；傳統說多馬於 52 年到達馬拉巴爾", "—", "—", evc(1, [L_IND], "可核對")],
            ["中國", "維基：東方教會於 7 世紀唐朝傳入，直到 16 世紀耶穌會重新引入才扎根；19 世紀初新教宣教", "—", "—", evc(1, [L_CHN], "可核對")],
            ["中國的數字", "維基：1949 年前約 400 萬基督徒；現今的數字常有爭議", "—", "—", evc(1, [L_CHN], "可核對")],
            ["韓國", "維基：天主教於朝鮮後期由學者從中國引入；1883 年 Sorae Church 成立；1884 年 Maclay 與 Allen 入韓", "—", "—", evc(1, [L_KOR], "可核對")],
        ],
        bound_h="不作裁決：", bound_t="各國教會的人數、歷史敘述與宗教政策，各方有不同的說法；本頁只列維基的說明，不評任何一方，也不替任何國家的教會定論。",
        cards=[
            dict(zh="耶穌愛我", en="Jesus Loves Me", id="hymn_most_0124", rows=[
                ("詞", "Anna Bartlett Warner（1824–1915）；1860 年出現於小說 Say and Seal，是對垂死孩子的安慰詩（維基）"),
                ("曲", "1862 年由 William Batchelder Bradbury 加上，並加了副歌（維基）"),
                ("用途", "維基：後來成為英語教會常唱的詩歌"),
                ("本站詩庫", "題為「耶穌愛我！我知道」；標 Anna B. Warner")],
                ver=vf("詩的歷史") + "：見 " + L_JLM + " 與 " + L_AW,
                note="維基只說明這首詩在英語教會的流傳；它在亞洲各地怎樣被翻譯與使用，本站暫未核實。"),
            dict(zh="何等爱耶稣", en="O, How I Love Jesus", id="hymn_most_0187", rows=[
                ("題目", "O, How I Love Jesus（本站詩庫）"),
                ("作者", "Frederick Whitfield（本站詩庫標記）"),
                ("曲", "OH, HOW I LOVE JESUS（本站詩庫）"),
                ("狀態", "這首詩暫無可核對的專條")],
                ver=vf("詩的背景") + "：<span class=\"ev l3\">待查證</span>",
                note="本站詩庫列出作者與曲名；詩的寫作背景與在亞洲的流傳暫未核實，也不採用未經核實的說法。"),
        ],
        t41="站內兩首：各地都在唱的詩",
        r41=[["耶穌愛我（0124）", "簡單的詩；有清楚的來歷", "維基：Warner 1860；Bradbury 1862", evc(1, [L_JLM, L_AW])],
             ["何等爱耶稣（0187）", "標題表達對耶穌的愛；詩本身待查", "詩庫資料；背景待查", evc(3, [], "待查證")]],
        obs=[("亞洲的根很古老。", "維基說亞洲基督教根源於基督教的起初；印度、中國的記載都早於現代宣教運動。", "l1"),
             ("詩本也有本土的意識。", "維基說《普天頌讚》的委員會要求至少 10% 是中國曲調。", "l1"),
             ("各地都用自己的語言唱。", "把詩 117:1 的「萬國萬民」連到各地的詩歌，是教學上的連結，不是維基的記載。", "l2")],
        l1="Christianity in Asia、Christianity in China、Christianity in India、Christianity in Korea、Hymns of Universal Praise、Jesus Loves Me、Anna Bartlett Warner（英維基）；詩 117:1（和合本）。",
        l2="「各地都用自己的語言唱」等教學說明；詩與亞洲教會的對應。",
        l3="兩首詩在亞洲各地的翻譯與流傳；各國教會的現況；影片；教學的課時安排。",
        internal=[("E02-1-chinese-church-chinese-hymnody.html", "E02.1 華人教會與詩歌（站內）"), ("E01-4-mission-history.html", "E01.4 宣教史（站內）"),
                  ("E02-7-theology-of-culture.html", "E02.7 文化神學（站內）"), ("../prisms/prism_07_history.html", "十五看法 · 07 歷史（站內）"),
                  ("../prisms/prism_10_mission.html", "十五看法 · 10 宣教（站內）"), ("../yt_library.html", "聖詩影音庫（站內）")],
        wiki=[("Christianity in Asia", "Christianity_in_Asia"), ("Christianity in China", "Christianity_in_China"), ("Christianity in India", "Christianity_in_India"),
              ("Christianity in Korea", "Christianity_in_Korea"), ("Hymns of Universal Praise", "Hymns_of_Universal_Praise")],
        card_name="亞洲教會檢視卡（可列印）",
        terms=["亞洲 · Asia", "多馬 · Thomas", "東方教會 · Church of the East", "耶穌會 · Jesuits", "宣教 · Mission", "本土化 · Contextualization",
               "詩本 · Hymnal", "曲調 · Tune", "翻譯 · Translation", "傳統 · Tradition"],
        bounds=["尚未有已核實的影片；請自行搜尋判斷。",
                "各國教會的人數與宗教政策，本站不作裁決。",
                '<span class="pending">待核</span> 兩首詩在亞洲的翻譯與流傳。'],
        f6=(("想", "練習 A：地圖"), ("玩", "配對小遊戲"), ("說", "練習 B：討論"), ("備", "練習 C：備課")),
        ex=(("① 練習 A：地圖 · 5 分鐘 · 個人", "在地圖上標出印度、中國、韓國，再寫下每個地方維基說的一個年代。", "我的地圖筆記……"),
            ("② 配對小遊戲：這句話說的是什麼？", "答案取自 3.2 與維基 Christianity in Asia、India、China、Korea（第一層「可核對」）。"),
            ("③ 練習 B：小組討論 · 10 分鐘 · 小組", "我們教會的詩歌，哪些是本地的曲調，哪些是翻譯來的？（討論，沒有標準答案）", "我們的討論記錄……"),
            ("④ 練習 C：備課 · 20 分鐘 · 教者", "設計一個 15 分鐘活動：用詩 117:1 與〈耶穌愛我〉，帶學員說說「這首詩從哪裡來，怎樣來到我們這裡」。結尾說明：各國教會的現況，本站不作裁決。"),
            '<a href="E02-1-chinese-church-chinese-hymnody.html">打開 E02.1 華人教會與詩歌 →</a>',
            [("E02-3-african-churches.html", "同區 · 下一科", "E02.3 非洲教會", "非洲的詩歌"),
             ("E02-1-chinese-church-chinese-hymnody.html", "同區 · 前科", "E02.1 華人教會與詩歌", "華人的詩歌"),
             ("E01-4-mission-history.html", "同門 · 延伸", "E01.4 宣教史", "福音的傳播")]),
        qa=[("哪個國家於 301 年成為第一個以基督教為國教的國家？", "亞美尼亞。"), ("維基說傳統認為多馬哪一年到達印度？", "52 年。"),
            ("《普天頌讚》是哪一年出版？", "1936 年。"), ("韓國第一所新教教會叫什麼？", "Sorae Church。")],
        pairs=[("第一個以基督教為國教的國家", "亞美尼亞"), ("傳統說多馬到達印度的年份", "52"), ("東方教會傳入中國的朝代", "唐朝"),
               ("《普天頌讚》要求中國曲調的最低比例", "10%"), ("Sorae Church 成立的年份", "1883")],
    )
    return mk(S)
