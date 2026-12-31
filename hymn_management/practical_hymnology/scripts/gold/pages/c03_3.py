# -*- coding: utf-8 -*-
from pagekit import *
from mini import mk

FILE = "C03-3-hymn-doctrine-dialogue.html"

L_CREED = W("英維基 Creed", "Creed")
L_LEX = W("英維基 Lex orandi, lex credendi", "Lex_orandi,_lex_credendi")
L_HYMNAL = W("英維基 Hymnal", "Hymnal")
L_HHH = W("英維基 Holy, Holy, Holy!", "Holy,_Holy,_Holy")
B_ROM10 = bib("羅 10:10", "Romans 10:10")


def build():
    S = dict(
        code="C03.3", door="THEO", zh="詩歌與教義對話", en="Hymns & Doctrine in Dialogue", type="THEO 信仰概念型", typezh="信仰概念型",
        lens="看法 02 神學 · 08 禮儀", route="站內路線：聖經與神學（待編號）",
        lead="我們唱的歌，也在說我們信什麼。這一科只講五樣：信經、祈禱與信仰的關係、聖詩集、詩中的教義、口裡承認；再用站內兩首三一的詩，看看詩歌怎樣與教義對話。",
        hook="我們唱「聖哉、聖哉、聖哉」的時候，也在說一個教義：三一。維基說，這首詩是為三一主日而寫，並改寫啟 4:1–11。",
        w1=("Holy, holy, holy! Lord God Almighty!", "站內詩頁題為「聖哉三一」（本站詩庫）。只引首句，不引全文。"),
        yt="Holy+Holy+Holy+Lord+God+Almighty+hymn+Nicaea", ytname="Holy, Holy, Holy",
        w3=("因為人心裡相信，就可以稱義；口裡承認，就可以得救。", "羅 10:10", B_ROM10),
        w4=("A creed, also known as a confession of faith, a symbol, or a statement of faith, is a statement of the shared beliefs of a community (often a religious community) which summarizes its core tenets.",
            "信經，也稱信仰告白，是一個群體（常是宗教群體）共同信仰的陳述，概括其核心教義。", L_CREED), w4name="信經",
        nb=[("C02.1 神論", "一位神", "C02-1-doctrine-of-god.html"), ("C02.2 基督論", "基督是誰", "C02-2-christology.html"),
            ("C02.3 聖靈論", "聖靈是誰", "C02-3-pneumatology.html"), ("C04.1 詩歌靈修法", "把詩歌帶進靈修", "C04-1-hymn-based-devotion.html"),
            ("B02.3 詩歌創作", "新創作的審查", "B02-3-hymn-writing.html"), ("C01.5 釋經", "讀經的方法", "C01-5-exegesis.html")],
        center="你在這裡 · 歌裡的教義", caption="詩歌與教義對話在信仰門的對話區：旁邊是神論、基督論、聖靈論，也連到詩歌靈修法、詩歌創作與釋經。方塊都可以點。",
        intro=("<p><strong>詩歌與教義對話（Hymns &amp; Doctrine in Dialogue）</strong>這一科問的是：一首詩怎樣說出教會的信仰？維基說，信經是群體共同信仰的陳述；"
               "羅 10:10 說：「口裡承認，就可以得救」。本科只取五樣：<b>信經、祈禱與信仰的關係、聖詩集、詩中的教義、口裡承認</b>。神論見 C02.1，詩歌創作見 B02.3。</p>"),
        three=[("為什麼要學", "會眾常常把歌詞當成自己的信仰告白；知道歌與教義的關係，才懂得分辨、選用，也才懂得帶領。"),
               ("學完你能做什麼", "能說出信經是什麼；能說出「祈禱的法則就是信仰的法則」的意思；能說出聖詩集的影響；能在一首詩裡認出一個教義。"),
               ("這科不做什麼", "不替任何宗派定教義；不審查某首詩的神學；不比較各宗派的信經。")],
        who=[("小白", "先讀開場詩的首句，想一想：這句話在說神的什麼？"),
             ("教者", "用 4.1 的兩首詩，讓學員說說「這首詩在說哪個教義」。"),
             ("學者", "想核對，請看第 5 段與英維基各條目。")],
        f2=(("唱", "唱出來"), ("問", "問在說什麼"), ("對", "對照聖經"), ("守", "守住信仰")),
        warn="各宗派的信經與教義各有不同；本頁只列維基的基本事實，不替任何宗派定論，也不審查任何一首詩的神學。",
        t32="詩歌與教義五件事", r32intro="下表取自英維基；<b>只取最基本的事實</b>，不是教義手冊。",
        tree=[("信仰", ["信經", "口裡承認"]), ("敬拜", ["祈禱", "聖詩集"]), ("詩例", ["三一", "啟 4"])],
        r31=[
            ["信經<div class=\"en-s\">Creed</div>", "維基：群體共同信仰的陳述，概括其核心教義", "羅 10:10", "聖哉三一", evc(1, [L_CREED, B_ROM10])],
            ["祈禱的法則<div class=\"en-s\">Lex orandi, lex credendi</div>", "維基：拉丁文「祈禱的法則就是信仰的法則」；指祈禱與信仰互相緊密，禮儀與神學不可分", "—", "—", evc(1, [L_LEX])],
            ["聖詩集<div class=\"en-s\">Hymnal</div>", "維基：聖詩的合集，用於會眾歌唱；引 Massey Shepherd：人民的神學主要由他們的詩歌塑造", "—", "—", evc(1, [L_HYMNAL])],
            ["詩中的教義", "維基：〈Holy, Holy, Holy〉為三一主日而寫，邀請敬拜者讚美三一神，改寫啟 4:1–11", "—", "聖哉三一", evc(1, [L_HHH])],
            ["口裡承認", "羅 10:10 說口裡承認；連到會眾唱出信仰，是詮釋", "羅 10:10", "聖哉三一", evc(2, [B_ROM10], "詮釋")],
        ],
        r32=[
            ["最早的信經", "維基：基督教最早的信經「耶穌是主」，出自保羅的著作", "—", "—", evc(1, [L_CREED], "可核對")],
            ["各宗派用的信經", "維基：許多宗派用尼西亞君士坦丁堡信經、使徒信經、亞他那修信經三個；也有宗派不用", "—", "—", evc(1, [L_CREED], "可核對")],
            ["祈禱的法則的起源", "維基：原句見於五世紀 Prosper of Aquitaine 的著作", "—", "—", evc(1, [L_LEX], "可核對")],
            ["聖詩集與神學", "維基：Shepherd 說，在教會歷史的各個時期，人民的神學主要由他們的詩歌塑造", "—", "—", evc(1, [L_HYMNAL], "可核對")],
            ["Heber 與聖詩", "維基：這首詩出版時，聖公會當局不贊成在教堂唱詩篇以外的聖詩；Heber 原意要爭取聖詩被接受", "—", "—", evc(1, [L_HHH], "可核對")],
        ],
        bound_h="不作裁決：", bound_t="各宗派對信經與教義的看法不同；一首詩是否「合乎教義」，要由各教會與老師判斷；本頁只列維基的基本事實，不替任何宗派定論。",
        cards=[
            dict(zh="聖哉三一", en="Holy, Holy, Holy! Lord God Almighty", id="hymn_most_0102", rows=[
                ("題目", "Holy, Holy, Holy! Lord God Almighty（本站詩庫題中文「聖哉三一」）"),
                ("詞", "Reginald Heber（維基）；首次出版於 1826 年，作者去世之後"),
                ("曲", "NICAEA，John Bacchus Dykes，見於《古今聖詩》（維基）"),
                ("狀態", "維基有專條，可核對")],
                ver=vf("詞與曲的來歷") + "：見 " + L_HHH + "。",
                note="維基說，這首詩為三一主日而寫，改寫啟示錄 4:1–11；它在聖公會傳統中很受歡迎。"),
            dict(zh="三一來臨歌", en="Come, Thou Almighty King", id="hymn_most_0099", rows=[
                ("題目", "Come, Thou Almighty King（本站詩庫題中文「三一來臨歌」）"),
                ("作者", "本站詩庫標為佚名"),
                ("曲", "ITALIAN HYMN（本站詩庫）"),
                ("狀態", "本頁未取得可核對的專條")],
                ver=vf("詩的背景") + "：<span class=\"ev l3\">待查證</span>",
                note="本站只列詩庫資料；詩的寫作背景與所說的教義暫未核實，也不採用未經核實的說法。"),
        ],
        t41="站內兩首：詩歌怎樣說出教義",
        r41=[["聖哉三一（0102）", "為三一主日而寫；改寫啟 4:1–11；邀請敬拜者讚美三一神", "維基：Heber 詞；Dykes 曲", evc(1, [L_HHH])],
             ["三一來臨歌（0099）", "標題提到三一；詩本身的背景待查", "詩庫資料；背景待查", evc(3, [], "待查證")]],
        obs=[("詩歌可以說出教義。", "維基說〈Holy, Holy, Holy〉邀請敬拜者讚美三一神，並改寫啟 4:1–11。", "l1"),
             ("禱告與信仰互相影響。", "維基說，祈禱的法則與信仰的法則互相緊密；聖詩集也塑造人民的神學。", "l1"),
             ("唱出來就是承認。", "把羅 10:10 的「口裡承認」連到會眾唱詩，是教學上的詮釋，不是維基的記載。", "l2")],
        l1="Creed、Lex orandi lex credendi、Hymnal、Holy Holy Holy（英維基）；羅 10:10（和合本）。",
        l2="「唱出來就是承認」等教學說明；詩與教義的對應。",
        l3="〈三一來臨歌〉的背景；各宗派對詩歌與教義的立場；影片；教學的課時安排。",
        internal=[("C02-1-doctrine-of-god.html", "C02.1 神論（站內）"), ("C04-1-hymn-based-devotion.html", "C04.1 詩歌靈修法（站內）"),
                  ("B02-3-hymn-writing.html", "B02.3 詩歌創作（站內）"), ("../prisms/prism_02_theology.html", "十五看法 · 02 神學（站內）"),
                  ("../prisms/prism_08_liturgy.html", "十五看法 · 08 禮儀（站內）"), ("../yt_library.html", "聖詩影音庫（站內）")],
        wiki=[("Creed", "Creed"), ("Lex orandi, lex credendi", "Lex_orandi,_lex_credendi"), ("Hymnal", "Hymnal"), ("Holy, Holy, Holy!", "Holy,_Holy,_Holy")],
        card_name="詩歌與教義檢視卡（可列印）",
        terms=["信經 · Creed", "信仰告白 · Confession of faith", "教義 · Doctrine", "三一 · Trinity", "祈禱的法則 · Lex orandi", "聖詩集 · Hymnal",
               "承認 · Confession", "三一主日 · Trinity Sunday", "禮儀 · Liturgy", "神學 · Theology"],
        bounds=["尚未有已核實的影片；請自行搜尋判斷。",
                "各宗派的教義與信經，本站不作裁決。",
                '<span class="pending">待核</span> 〈三一來臨歌〉的背景。'],
        f6=(("唱", "練習 A：唱出信"), ("玩", "配對小遊戲"), ("說", "練習 B：討論"), ("備", "練習 C：備課")),
        ex=(("① 練習 A：唱出信 · 5 分鐘 · 個人", "讀〈聖哉三一〉首句，寫下這一句在說神的什麼。", "我的一句話……"),
            ("② 配對小遊戲：這句話說的是什麼？", "答案取自 3.2 與維基 Creed、Lex orandi、Hymnal（第一層「可核對」）。"),
            ("③ 練習 B：小組討論 · 10 分鐘 · 小組", "會眾常把歌詞當成自己的告白，教會該怎樣幫助會眾唱得明白？（討論，沒有標準答案）", "我們的討論記錄……"),
            ("④ 練習 C：備課 · 20 分鐘 · 教者", "設計一個 15 分鐘活動：用〈聖哉三一〉，帶學員討論「這首詩在說哪個教義」。結尾說明：各宗派的教義不同，請以教會的立場為準。"),
            '<a href="C04-1-hymn-based-devotion.html">打開 C04.1 詩歌靈修法 →</a>',
            [("C04-1-hymn-based-devotion.html", "同區 · 下一科", "C04.1 詩歌靈修法", "把詩歌帶進靈修"),
             ("C02-1-doctrine-of-god.html", "同區 · 基礎", "C02.1 神論", "一位神"),
             ("B02-3-hymn-writing.html", "延伸", "B02.3 詩歌創作", "新創作的審查")]),
        qa=[("信經是什麼？", "群體共同信仰的陳述，概括核心教義。"), ("「祈禱的法則就是信仰的法則」說的是什麼？", "祈禱與信仰互相緊密。"),
            ("〈Holy, Holy, Holy〉為哪個節期而寫？", "三一主日。"), ("它改寫了啟示錄哪一段？", "啟 4:1–11。")],
        pairs=[("群體共同信仰的陳述", "信經"), ("祈禱與信仰互相緊密", "祈禱的法則"), ("聖詩的合集", "聖詩集"),
               ("為三一主日而寫的詩", "聖哉三一"), ("基督教最早的信經", "耶穌是主")],
    )
    return mk(S)
