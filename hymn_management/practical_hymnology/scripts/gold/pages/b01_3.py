# -*- coding: utf-8 -*-
from pagekit import *
from mini import mk

FILE = "B01-3-rhetoric.html"

L_RHE = W("英維基 Rhetoric", "Rhetoric")
L_RQ = W("英維基 Rhetorical question", "Rhetorical_question")
L_PAR = W("英維基 Parallelism (rhetoric)", "Parallelism_(rhetoric)")
L_ALAS = W("英維基 Alas! and Did My Saviour Bleed", "Alas!_and_Did_My_Saviour_Bleed")
L_SURV = W("英維基 When I Survey the Wondrous Cross", "When_I_Survey_the_Wondrous_Cross")
B_COL4 = bib("西 4:6", "Colossians 4:6")
B_GAL6 = bib("加 6:14", "Galatians 6:14")


def build():
    S = dict(
        code="B01.3", door="TEXT", zh="修辭", en="Rhetoric", type="TEXT 文字技術型", typezh="文字技術型",
        lens="看法 03 文字 · 01 經文", route="站內路線：文字技術（待編號）",
        lead="詩人怎樣用字，才能說服人、打動人？這一科只講五樣：修辭、三種訴求、修辭問句、排比、用字的取捨；再用站內兩首 Watts 的詩，看看用字怎樣影響歌唱的人。",
        hook="我們唱「痛哉！主血傾流」的時候，唱的是 Isaac Watts 1707 年的詩；維基說，第一段末句的用字曾被批評，所以很多詩本把「蟲」改成了別的字。",
        w1=("Alas! and did my Saviour bleed, and did my Sovereign die?", "Isaac Watts 詩的首句（1707 年，公有領域）。站內詩頁題為「痛哉！主血傾流」，曲名 MARTYRDOM。"),
        yt="Alas+and+Did+My+Saviour+Bleed+Martyrdom+hymn", ytname="Alas! and Did My Saviour Bleed",
        w3=("你們的言語要常常帶著和氣，好像用鹽調和，就可知道該怎樣回答各人。", "西 4:6", B_COL4),
        w4=("Rhetoric is the art of persuasion.", "修辭是說服的藝術。", L_RHE), w4name="修辭",
        nb=[("B01.1 文學賞析", "怎樣細讀一首詩", "B01-1-literary-appreciation.html"), ("B01.2 詩學與詩體", "詩的種類", "B01-2-poetics-poetic-forms.html"),
            ("B01.4 押韻與格律", "聲音的規則", "B01-4-rhyme-meter.html"), ("B01.5 象徵與隱喻", "詩的圖像", "B01-5-symbol-metaphor.html"),
            ("B01.6 敘事與抒情", "講故事與抒情", "B01-6-narrative-lyric.html"), ("B02.1 歌詞寫作", "自己試寫", "B02-1-lyric-writing.html")],
        center="你在這裡 · 用字的力量", caption="修辭在文字門的文學賞析一側：旁邊是賞析、詩體、押韻、象徵與敘事抒情，也連到歌詞寫作。方塊都可以點。",
        intro=("<p><strong>修辭（Rhetoric）</strong>這一科問的是：寫詩的人用什麼方法，叫聽的人明白、相信、被感動？維基說，修辭是說服的藝術；"
               "它研究說話與寫作的人怎樣告知、說服與激勵聽眾。本科只取五樣：<b>修辭、三種訴求、修辭問句、排比、用字的取捨</b>。"
               "詩的圖像見 B01.5，聲音的規則見 B01.4。</p>"),
        three=[("為什麼要學", "唱詩的人會跟著詩的用字去想、去信；知道修辭，才能分辨一句詩是在告訴你、勸你，還是在問你。"),
               ("學完你能做什麼", "能說出修辭是什麼；能說出三種訴求；能在一首詩裡找出一個問句或排比；能說明改一個字會怎樣影響歌唱的人。"),
               ("這科不做什麼", "不教演講稿的寫法；不評論哪個詩本改得好；不替教會決定要不要改詩的用字。")],
        who=[("小白", "先讀開場詩的第一行，想想它是在問問題，還是在驚嘆。"),
             ("教者", "用 4.1 的兩首詩，讓學員找出詩人用了哪些方法打動人。"),
             ("學者", "想核對，請看第 5 段與英維基各條目。")],
        f2=(("讀", "讀一句詩"), ("問", "它想做什麼"), ("找", "找出方法"), ("想", "改了會怎樣")),
        warn="修辭只是「怎樣說」，不是「說的對不對」。一句詩有沒有說服力，並不代表它的神學正確；這裡不作這類判斷。",
        t32="修辭五詞", r32intro="下表取自英維基；<b>只取最基本的意思</b>，不是完整的修辭學。",
        tree=[("修辭", ["說服", "三種訴求"]), ("方法", ["修辭問句", "排比"]), ("用字", ["取捨", "改字"])],
        r31=[
            ["修辭<div class=\"en-s\">Rhetoric</div>", "說服的藝術；研究說話與寫作的人怎樣告知、說服、激勵", "西 4:6", "痛哉！主血傾流", evc(1, [L_RHE, B_COL4])],
            ["三種訴求<div class=\"en-s\">Logos, pathos, ethos</div>", "維基：Aristotle 指出的三種說服聽眾的訴求", "—", "—", evc(1, [L_RHE])],
            ["修辭問句<div class=\"en-s\">Rhetorical question</div>", "為了表達意見、引人思想而問，不是為了取得資料", "—", "痛哉！主血傾流", evc(1, [L_RQ])],
            ["排比<div class=\"en-s\">Parallelism</div>", "把意思相等的詞或句併列，造出明確的模式；常見於聖經詩歌", "—", "—", evc(1, [L_PAR])],
            ["用字的取捨<div class=\"en-s\">Word choice</div>", "詩人或編者怎樣選字、改字", "加 6:14", "痛哉！主血傾流；每逢思念奇妙十架", evc(1, [L_ALAS, L_SURV, B_GAL6])],
        ],
        r32=[
            ["修辭", "維基：說服的藝術；是古典「三藝」（文法、邏輯、修辭）之一", "西 4:6", "—", evc(1, [L_RHE, B_COL4], "可核對")],
            ["三種訴求", "維基：Aristotle 指出邏輯（logos）、情感（pathos）、品格（ethos）三種訴求", "—", "—", evc(1, [L_RHE], "可核對")],
            ["修辭問句", "維基：為了取得資料以外的目的而問；例子包括以賽亞書 5:3–4", "—", "痛哉！主血傾流", evc(1, [L_RQ], "可核對")],
            ["排比", "維基：把意思相等的詞或句併列；很常見於聖經詩歌與箴言", "—", "—", evc(1, [L_PAR], "可核對")],
            ["改字的例子", "維基：Watts 在 1709 年改了《每逢思念奇妙十架》第一段第二行，以免被誤會指向某位王子", "加 6:14", "每逢思念奇妙十架", evc(1, [L_SURV, B_GAL6], "可核對")],
        ],
        bound_h="界線：", bound_t="本表不教寫作，也不判斷哪句詩較有說服力；詩首句是否算修辭問句，是本站的詮釋，不是維基所說。",
        cards=[
            dict(zh="痛哉！主血傾流", en="Alas! and Did My Saviour Bleed", id="hymn_most_0044", rows=[
                ("詞", "Isaac Watts，1707 年首次出版於 Hymns and Spiritual Songs（維基）"),
                ("內容", "維基：詩句描寫耶穌被釘，並思想人應當怎樣回應"),
                ("曲", "維基：常配 Martyrdom，傳為 Hugh Wilson 所改編"),
                ("用字", "維基：第一段末句「worm」曾被批評，不少詩本改為「one」或「sinners」")],
                ver=vf("詩的歷史與批評") + "：見 " + L_ALAS,
                note="詩首句是一連串問句，是否稱為修辭問句，是本站的詮釋；維基沒有這樣說。要不要改詩的用字，由各教會決定。"),
            dict(zh="每逢思念奇妙十架", en="When I Survey the Wondrous Cross", id="hymn_most_0045", rows=[
                ("詞", "Isaac Watts，1707 年出版（維基）"),
                ("特色", "維基：是早期英語詩歌只用聖經改寫的風格之外的創新"),
                ("經文", "維基：第二段前兩行意譯加 6:14a；第四段後兩行意譯加 6:14b"),
                ("用字", "維基：Watts 在 1709 年改了第一段第二行；第四段在 1757 年起常被略去")],
                ver=vf("詩的歷史與用字") + "：見 " + L_SURV,
                note="維基說這首詩的文字「可被視為英語文學的巴洛克」；這是維基的評語，不是定論。"),
        ],
        t41="站內兩首：看詩人怎樣用字",
        r41=[["痛哉！主血傾流（0044）", "一連串問句；第一段末句的用字曾被批評，詩本多有改動", "維基：1707 年；1885 年加副歌", evc(1, [L_ALAS])],
             ["每逢思念奇妙十架（0045）", "意譯加 6:14；Watts 自己改過字；第四段常被略去", "維基：1709 年改第一段第二行", evc(1, [L_SURV, B_GAL6])]],
        obs=[("改一個字，唱的人就換了一種說法。", "維基說《痛哉！主血傾流》的「worm」在不少詩本被改；這是詩本編者的選擇，是否更好由各教會判斷。", "l1"),
             ("詩人自己也會改字。", "維基說 Watts 在 1709 年改了《每逢思念奇妙十架》的一行，以免誤會。", "l1"),
             ("問句可以是一種帶領。", "《痛哉！主血傾流》以問句開始，帶領唱詩的人思想；這是教學上的詮釋，不是維基的記載。", "l2")],
        l1="Rhetoric、Rhetorical question、Parallelism (rhetoric)、Alas! and Did My Saviour Bleed、When I Survey the Wondrous Cross（英維基）；西 4:6、加 6:14（和合本）。",
        l2="「問句是一種帶領」「詩首句算修辭問句」等教學說明；詩與修辭方法的對應。",
        l3="詩的原文逐行分析；各詩本改字的完整對照；影片；教學的課時安排。",
        internal=[("B01-1-literary-appreciation.html", "B01.1 文學賞析（站內）"), ("B01-4-rhyme-meter.html", "B01.4 押韻與格律（站內）"),
                  ("B01-5-symbol-metaphor.html", "B01.5 象徵與隱喻（站內）"), ("../prisms/prism_03_text.html", "十五看法 · 03 文字（站內）"),
                  ("../prisms/prism_01_scripture.html", "十五看法 · 01 經文（站內）"), ("../yt_library.html", "聖詩影音庫（站內）")],
        wiki=[("Rhetoric", "Rhetoric"), ("Rhetorical question", "Rhetorical_question"), ("Parallelism (rhetoric)", "Parallelism_(rhetoric)"),
              ("Alas! and Did My Saviour Bleed", "Alas!_and_Did_My_Saviour_Bleed"), ("When I Survey the Wondrous Cross", "When_I_Survey_the_Wondrous_Cross")],
        card_name="找修辭方法練習卡（可列印）",
        terms=["修辭 · Rhetoric", "說服 · Persuasion", "邏輯訴求 · Logos", "情感訴求 · Pathos", "品格訴求 · Ethos", "修辭問句 · Rhetorical question",
               "排比 · Parallelism", "用字 · Diction", "詩本 · Hymnal", "修訂 · Revision"],
        bounds=["尚未有已核實的影片；請自行搜尋判斷。",
                "本頁不判斷哪個版本的用字較好；請以教會決定為準。",
                '<span class="pending">待核</span> 兩首詩各詩本的用字差異；首句是否算修辭問句。'],
        f6=(("讀", "練習 A：找方法"), ("玩", "配對小遊戲"), ("說", "練習 B：討論"), ("備", "練習 C：備課")),
        ex=(("① 練習 A：找方法 · 5 分鐘 · 個人", "讀《痛哉！主血傾流》的第一段，圈出一個問句或一組排比，寫下它想帶領唱詩的人想什麼。", "我圈出的句子與想法……"),
            ("② 配對小遊戲：這句話說的是什麼？", "答案取自 3.2 與維基 Rhetoric、Rhetorical question（第一層「可核對」）。"),
            ("③ 練習 B：小組討論 · 10 分鐘 · 小組", "詩本把一個字改了，會讓唱的人想到什麼不同的東西？教會應該怎樣決定要不要改？（討論，沒有標準答案）", "我們的討論記錄……"),
            ("④ 練習 C：備課 · 20 分鐘 · 教者", "設計一個 15 分鐘活動：用《痛哉！主血傾流》與西 4:6，帶學員說說「用字的力量」。結尾說明：用字取捨由各教會決定。"),
            '<a href="B01-4-rhyme-meter.html">打開 B01.4 押韻與格律 →</a>',
            [("B01-4-rhyme-meter.html", "同門 · 下一科", "B01.4 押韻與格律", "聲音的規則"),
             ("B02-1-lyric-writing.html", "跨科 · 創作", "B02.1 歌詞寫作", "自己試寫"),
             ("B01-5-symbol-metaphor.html", "同門 · 延伸", "B01.5 象徵與隱喻", "詩的圖像")]),
        qa=[("維基說修辭是什麼？", "說服的藝術。"), ("Aristotle 指出哪三種訴求？", "邏輯、情感、品格。"),
            ("維基說 Watts 在哪一年改了《每逢思念奇妙十架》的一行？", "1709 年。"), ("維基說《痛哉！主血傾流》的哪一個字曾被批評？", "worm（蟲）。")],
        pairs=[("說服的藝術", "修辭"), ("Aristotle 三種訴求中，logos 指", "邏輯"), ("Watts 改了《每逢思念奇妙十架》一行的年份", "1709"),
               ("《痛哉！主血傾流》曾被批評的字", "worm"), ("為了取得資料以外的目的而問的句子", "修辭問句")],
    )
    return mk(S)
