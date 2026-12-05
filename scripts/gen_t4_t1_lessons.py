# -*- coding: utf-8 -*-
"""Generate T4-T1-L2..L6 (+ optional T2-L1 stub) with L1-aligned course chrome (Wave 1)."""
from pathlib import Path

base = Path(__file__).resolve().parents[1] / "languages" / "interactive" / "t4"
base.mkdir(parents=True, exist_ok=True)

CSS = """
    :root {
      --c-t1: #1d4ed8; --accent: #d68910; --ink: #0f172a; --muted: #475569;
      --bg: #f1f5f9; --card: #fff; --line: #cbd5e1;
    }
    * { box-sizing: border-box; }
    body { margin: 0; font-family: "Microsoft JhengHei", "Microsoft YaHei", sans-serif; background: var(--bg); color: var(--ink); font-size: 14px; line-height: 1.55; }
    .wrap { max-width: 920px; margin: 0 auto; padding: 12px 16px 28px; }
    .site-header { position: sticky; top: 0; z-index: 40; background: rgba(255,255,255,.97); border-bottom: 1px solid var(--line); box-shadow: 0 2px 8px rgba(15,23,42,.06); margin: 0 -16px 14px; padding: 8px 16px; }
    .header-top { display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 8px; }
    .brand { display: flex; align-items: center; gap: 8px; }
    .brand-logo { width: 32px; height: 32px; border-radius: 9px; background: linear-gradient(135deg,#1d4ed8,#4338ca); color:#fff; font-weight:800; font-size:11px; display:flex; align-items:center; justify-content:center; }
    .brand-sub { font-size: 10.5px; font-weight: 700; color: var(--c-t1); }
    .brand-title { margin: 0; font-size: 14.5px; font-weight: 800; }
    .pill-strip { display: flex; flex-wrap: wrap; gap: 6px; }
    .mini-tab { display: inline-flex; padding: 4px 10px; border-radius: 999px; font-size: 12px; font-weight: 800; border: 1.5px solid var(--line); background: #f8fafc; color: var(--muted); text-decoration: none; }
    .mini-tab.active { background: var(--c-t1); color: #fff; border-color: var(--c-t1); }
    .course-chrome { display: flex; flex-wrap: wrap; align-items: center; gap: 8px; font-size: 11.5px; font-weight: 700; color: var(--muted); padding: 6px 0 2px; border-bottom: 1px dashed var(--line); margin-top: 6px; }
    .course-chrome a { color: #1d4ed8; text-decoration: none; font-weight: 800; }
    .course-chrome a:hover { text-decoration: underline; }
    .tag-a { background: #e7f6ed; color: #1b5e3b; border-radius: 999px; padding: 2px 8px; font-size: 10px; font-weight: 800; }
    .tag-b { background: #eef2f7; color: #334155; border-radius: 999px; padding: 2px 8px; font-size: 10px; font-weight: 800; }
    .draft-bar { background: #fff8e6; color: #555; border: 1px dashed #f0c36d; border-radius: 8px; padding: 8px 12px; font-size: 12px; margin-bottom: 12px; }
    .tabs { display: flex; flex-wrap: wrap; gap: 6px; margin-bottom: 12px; }
    .tabs button { border: 1px solid #e0c878; background: #fff; color: #7a6500; border-radius: 999px; padding: 7px 12px; cursor: pointer; font-size: 12px; font-family: inherit; }
    .tabs button.active { background: var(--accent); color: #fff; border-color: var(--accent); }
    .panel { display: none; background: var(--card); border-radius: 12px; padding: 16px 18px; box-shadow: 0 2px 10px rgba(0,0,0,.06); }
    .panel.active { display: block; }
    h2 { font-size: 15px; color: #9a7b0a; margin: 14px 0 8px; }
    h2:first-child { margin-top: 0; }
    table { width: 100%; border-collapse: collapse; font-size: 12px; margin: 8px 0 12px; }
    th, td { border: 1px solid #e8e0cc; padding: 7px 8px; vertical-align: top; text-align: left; }
    th { background: #fff4d6; }
    .flash { background: #fff8e6; border-left: 4px solid var(--accent); padding: 10px 12px; border-radius: 6px; margin: 10px 0; }
    .ext-row { display: flex; flex-wrap: wrap; gap: 8px; margin: 8px 0 12px; }
    .ext-row a { font-size: 12px; font-weight: 700; color: #1d4ed8; text-decoration: none; background: #eff6ff; border: 1px solid #93c5fd; border-radius: 8px; padding: 6px 10px; }
    .nav-row { display: flex; justify-content: space-between; gap: 10px; margin-top: 14px; flex-wrap: wrap; }
    .nav-row a { color: #1d4ed8; text-decoration: none; font-size: 13px; font-weight: 800; }
    textarea { width: 100%; min-height: 80px; border: 1px solid #ddd; border-radius: 8px; padding: 8px; font-family: inherit; font-size: 13px; }
    .tools { display: flex; flex-wrap: wrap; gap: 8px; margin: 10px 0; }
    .tools button { font-family: inherit; font-size: 12px; border: 0; border-radius: 8px; padding: 8px 12px; background: #1a3a52; color: #fff; cursor: pointer; }
    ul { margin: 6px 0; padding-left: 18px; }
    details.pastor { background: #f8fafc; border: 1px solid #cbd5e1; border-radius: 8px; padding: 8px 10px; margin-top: 8px; }
    details.pastor summary { cursor: pointer; font-weight: 700; color: #7f1d1d; }
    @media print {
      .tabs, .tools, .draft-bar, .print-hide, .nav-row, .site-header { display: none !important; }
      .panel { display: block !important; box-shadow: none; page-break-after: always; }
    }
"""

lessons = [
    dict(
        id="T4-T1-L2",
        layer="B",
        title="罪與悔改：隔離與歸回",
        goal="看清罪使人與神隔離，並用回轉（悔改）的動作走回路。",
        scripture="因為世人都犯了罪，虧缺了神的榮耀。（羅 3:23）｜罪的工價乃是死；惟有神的恩賜，在我們的主基督耶穌裡，乃是永生。（羅 6:23）",
        one="看清罪使人與神隔離，並用回轉（悔改）的動作走回路。",
        cue="罪使人與神隔離；悔改是回轉歸向神。",
        prev="T4-T1-L1.html",
        prev_label="← 上一課 L1",
        next="T4-T1-L3.html",
        next_label="下一課 L3 →",
        radiant="R-T1-SIN",
        c_links=[
            ("C・罪論／悔改", "../radiant/t4_index.html#R-T1-SIN"),
            ("C 工具箱", "../radiant/t4_index.html"),
        ],
        ext_links=[
            ("信望愛｜羅 3:23 ↗", "https://bible.fhl.net/new/read.php?VERSION=unv&TABFLAG=1&chineses=%E7%BE%85&chap=3&sec=23"),
            ("Bible Hub Parallel ↗", "https://biblehub.com/parallel/romans/3-23.htm"),
        ],
        steps=[
            ("1", "複習：左手＝神、右手＝人相接", "原初同在", "創造的愛"),
            ("2", "右手拿「罪書」下沉，與左手分開", "隔離", "人犯罪"),
            ("3", "右手移向「滅亡」方向（勿誇張驚嚇）", "後果", "罪的工價"),
            ("4", "承認：面向左手說「我離開了」", "認罪", "悔改開始"),
            ("5", "放下罪書，身體轉向神（左手）", "回轉", "悔改＝轉向"),
            ("6", "指向下一課十架橋（暫不完成）", "盼望", "需要救主"),
        ],
        truths=[
            "罪不只是「做壞事」，更是與聖潔的神關係破裂。",
            "悔改＝心思與方向回轉，不是自我懲罰表演。",
            "本課接上 L1 隔離動作，為 L3 十架鋪路。",
        ],
        quiz=[
            "罪書下沉代表什麼？　答：與神隔離",
            "悔改的核心動作是什麼？　答：轉向神",
            "本課主要經文？　答：羅 3:23；羅 6:23",
        ],
        child_one="我們用手比：做錯事會讓我們離開天父；說對不起，轉回來。",
        child_do=[
            "做「分開」再「轉回來」兩次。",
            "畫：一邊神的手，一邊我的手，中間一道裂縫，再畫一座橋（下週）。",
        ],
        advance=[
            "連讀：賽 59:2；約壹 1:8–9。",
            "Q：悔改和懊悔有何不同？懊悔停在情緒；悔改含回轉與信靠。",
        ],
        pastor="不公開示範驅魔細節；個人深處認罪轉介牧者。勿說「神拋棄人」。",
        teacher=[
            "時間：5′複習L1 · 15′罪隔動作 · 10′悔改轉向 · 10′互教 · 5′禱告",
            "道具：罪書／紙牌 · 地板箭頭「滅亡／永生」",
            "陷阱：勿說「神拋棄人」；強調人離開、神仍呼召歸回。",
            "分級：兒童班不細講地獄圖像。",
        ],
    ),
    dict(
        id="T4-T1-L3",
        layer="B",
        title="獨生子與十字架",
        goal="用十架把「神的手」與「人的手」重新接上，明白獨生子賜下之路。",
        scripture="神愛世人，甚至將他的獨生子賜給他們……（約 3:16）｜除他以外，別無拯救。（徒 4:12）",
        one="用十架把「神的手」與「人的手」重新接上，明白獨生子賜下之路。",
        cue="神將獨生子賜下；十架開路，使人能歸回。",
        prev="T4-T1-L2.html",
        prev_label="← 上一課 L2",
        next="T4-T1-L4.html",
        next_label="下一課 L4 →",
        radiant="R-T1-CROSS",
        c_links=[
            ("C・十字架", "../radiant/t4_index.html#R-T1-CROSS"),
            ("C 工具箱", "../radiant/t4_index.html"),
        ],
        ext_links=[
            ("信望愛｜約 3:16 ↗", "https://bible.fhl.net/new/read.php?VERSION=unv&TABFLAG=1&chineses=%E7%B4%84&chap=3&sec=16"),
            ("Bible Hub Parallel ↗", "https://biblehub.com/parallel/john/3-16.htm"),
        ],
        steps=[
            ("1", "複習隔離姿（L2）", "問題", "需要橋"),
            ("2", "雙手比「十」字（胸前十架即可）", "十字架", "獨生子賜下"),
            ("3", "以十架為橋：左右手經十架相接", "橋接", "歸回之路"),
            ("4", "口說：不是靠我爬回去，是祂來接我", "恩典", "唯獨基督"),
            ("5", "停在「信」的預備姿（指向 L4）", "邀請", "信而得生"),
        ],
        truths=[
            "十架是神的愛付出到極致，不是人感動神的業績。",
            "「獨生子」強調這條路的獨一與珍貴。",
            "動作版把抽象救恩變成可教的空間。",
        ],
        quiz=[
            "十架在動作裡扮演什麼？　答：橋接神與人",
            "為何強調獨生子？　答：唯一救主／極致的愛",
            "下節拍是什麼？　答：信",
        ],
        child_one="耶穌像一座橋，讓我們可以再靠近天父。",
        child_do=[
            "用手比大「十」字。",
            "兩人一組：溫柔比「橋」幫助左右手相接。",
        ],
        advance=[
            "連讀：約 3:14–18；賽 53:5–6。",
            "Q：其他善行能否代替十架？不能——橋只有這一座。",
        ],
        pastor="勿在兒童班細述酷刑細節。勿把十架講成勵志空殼。",
        teacher=[
            "時間：5′L2複習 · 15′十架橋 · 10′經文 · 10′互教 · 5′溫柔邀請",
            "道具：可拆式十字道具或手勢即可",
            "陷阱：勿把十架講成勵志象徵而抽空贖罪。",
            "分級：兒童班只用「橋」比喻。",
        ],
    ),
    dict(
        id="T4-T1-L4",
        layer="B",
        title="信而得永生：重生與確據",
        goal="完成「信 → 相接 → 走向永生」；分清真信心與感覺起伏。",
        scripture="叫一切信他的，不致滅亡，反得永生。（約 3:16）｜人若不是從水和聖靈生的，就不能進神的國。（約 3:5）",
        one="完成「信 → 相接 → 走向永生」；分清真信心與感覺起伏。",
        cue="信祂的人不致滅亡，反得永生。",
        prev="T4-T1-L3.html",
        prev_label="← 上一課 L3",
        next="T4-T1-L5.html",
        next_label="下一課 L5 →",
        radiant="R-T1-NEWLIFE",
        c_links=[
            ("C・新生命", "../radiant/t4_index.html#R-T1-NEWLIFE"),
            ("C 工具箱", "../radiant/t4_index.html"),
        ],
        ext_links=[
            ("信望愛｜約 3:16 ↗", "https://bible.fhl.net/new/read.php?VERSION=unv&TABFLAG=1&chineses=%E7%B4%84&chap=3&sec=16"),
            ("Blue Letter Bible ↗", "https://www.blueletterbible.org/verse/kjv/jhn/3/16/"),
        ],
        steps=[
            ("1", "十架橋已接上（L3）", "救恩成就", "客觀事實"),
            ("2", "口說「我信耶穌」並雙手穩穩相接", "信", "個人回應"),
            ("3", "相接的雙手移向「永生」方向", "得永生", "新身分"),
            ("4", "深呼吸：感覺會變，應許不變", "確據", "站在話語上"),
            ("5", "簡記：讀經／禱告／團契（L6展開）", "新生", "活出來"),
        ],
        truths=[
            "信是投靠基督，不是「信自己夠好」。",
            "重生是聖靈的工作；確據靠神的應許多於情緒。",
            "本課收束約 3:16 四節拍：愛／賜子／信／永生。",
        ],
        quiz=[
            "信之後雙手做什麼？　答：相接並走向永生",
            "確據主要靠什麼？　答：神的應許",
            "四節拍？　答：神愛／賜子／信／永生",
        ],
        child_one="我相信耶穌，天父就說：你是我的孩子。",
        child_do=["一起說「我信耶穌」並拍手相接。", "畫一顆心寫「永生」。"],
        advance=[
            "連讀：約 1:12–13；約壹 5:11–13。",
            "Q：沒感覺還算信嗎？感覺會上下；應許穩固。",
        ],
        pastor="洗禮教義差異標【牧者審核】，主課不爭論。邀請要清楚而溫柔，勿用恐嚇取得決志。",
        teacher=[
            "時間：5′串L1–L3 · 15′信與確據 · 10′見證 · 10′互教 · 5′祝福",
            "道具：永生方向標 · 約3:16卡",
            "陷阱：勿用恐嚇取得決志。",
            "分級：兒童班用「天父接納」語言。",
        ],
    ),
    dict(
        id="T4-T1-L5",
        layer="A",
        title="佈道法精選：教得出的一套",
        goal="選定「一套」主打佈道法，練到能在 5 分鐘內教另一個人。",
        scripture="你們要去，使萬民作我的門徒……（太 28:19–20）｜只要心裡相信……口裡承認。（羅 10:9–10）",
        one="選定「一套」主打佈道法，練到能在 5 分鐘內教另一個人。",
        cue="一套主打佈道法——記得住就能傳。",
        prev="T4-T1-L4.html",
        prev_label="← 上一課 L4",
        next="T4-T1-L6.html",
        next_label="下一課 L6 →",
        radiant="R-T1-EVANGELISM",
        c_links=[
            ("C・佈道工具箱", "../radiant/t4_index.html#R-T1-EVANGELISM"),
            ("C 工具箱", "../radiant/t4_index.html"),
            ("回 L1 全劇", "T4-T1-L1.html"),
        ],
        ext_links=[
            ("信望愛｜太 28:19 ↗", "https://bible.fhl.net/new/read.php?VERSION=unv&TABFLAG=1&chineses=%E5%A4%AA&chap=28&sec=19"),
        ],
        steps=[
            ("1", "先做約3:16骨架全劇（L1–L4串）", "共同語言", "A全劇底"),
            ("2", "介紹本班主打法（預設：約3:16動作版）", "選定一套", "避免工具過載"),
            ("3", "演示：開場→罪→十架→信→邀請", "流程", "可複製"),
            ("4", "學員兩兩互教 5 分鐘", "教得出", "提後2:2"),
            ("5", "其他套法在C放射，不本課全吞", "邊界", "C≠主線"),
        ],
        truths=[
            "主課只精選一套；三福／CWT／剪十架等進 C 工具箱（外連頁，不嵌整櫃）。",
            "傳福音是順服與愛，不是業績競賽。",
            "動作版本身就可以是主打法。",
        ],
        quiz=[
            "為何只選一套？　答：記得住、教得出",
            "其他佈道法去哪？　答：放射C工具箱",
            "本課層級？　答：A（第二全劇）",
        ],
        child_one="我們學一套簡單動作，告訴朋友：神好愛你。",
        child_do=["用約3:16動作對家人「教一次」。", "不比較哪個方法比較厲害。"],
        advance=[
            "可列工具箱清單供成人班選讀（見 radiant，勿整櫃塞進本頁）。",
            "文化差異／職場見證進進階，主課保持一套。",
        ],
        pastor="壓力傳銷式話術禁用。",
        teacher=[
            "時間：10′全劇複習 · 15′主打法 · 15′互教 · 5′分享與禱告",
            "道具：流程海報 · 計時器",
            "陷阱：勿同堂塞三套方法。",
            "分級：兒童班只練溫柔分享，不做推銷。",
        ],
    ),
    dict(
        id="T4-T1-L6",
        layer="B",
        title="新生活與門訓入門",
        goal="信了以後：建立讀經禱告團契＋「帶一人」的門訓節奏。",
        scripture="所以，你們若真與基督一同復活，就當求在上面的事。（西 3:1）｜你在許多見證人面前聽見我所教訓的，也要交託那忠心能教導別人的人。（提後 2:2）",
        one="信了以後：建立讀經禱告團契＋「帶一人」的門訓節奏。",
        cue="信了以後：讀經、禱告、團契；再帶一個人。",
        prev="T4-T1-L5.html",
        prev_label="← 上一課 L5",
        next="T4-T2-L1.html",
        next_label="閉環 → T2-L1",
        radiant="R-T1-DISCIPLE",
        c_links=[
            ("C・門訓", "../radiant/t4_index.html#R-T1-DISCIPLE"),
            ("C 工具箱", "../radiant/t4_index.html"),
            ("T2 Landing", "../../t4_t2_landing.html"),
        ],
        ext_links=[
            ("信望愛｜提後 2:2 ↗", "https://bible.fhl.net/new/read.php?VERSION=unv&TABFLAG=1&chineses=%E6%8F%90%E5%BE%8C&chap=2&sec=2"),
        ],
        steps=[
            ("1", "複習四節拍全劇", "根基", "不遺忘福音"),
            ("2", "三拍生活：讀經／禱告／團契（三指）", "新生活", "日常"),
            ("3", "第四拍：帶一人（指向身旁同伴）", "門訓", "再現"),
            ("4", "寫下「我要帶的那一位」（可心中默寫）", "具體", "不是口號"),
            ("5", "祝福：T1柱可告一段落，進 T2-L1", "接力", "導航閉環"),
        ],
        truths=[
            "得救是起點，不是畢業。",
            "門訓是交託可教之人，不是收集聽眾。",
            "T1 結束閉環進入 T2-L1（主禱文柱）；亦可回 T1／T 總 Landing。",
        ],
        quiz=[
            "新生活三拍？　答：讀經／禱告／團契",
            "門訓關鍵經文？　答：提後 2:2",
            "T1有幾課？　答：6",
        ],
        child_one="信耶穌以後：讀聖經、禱告、和朋友一起；也告訴另一個朋友。",
        child_do=["三指遊戲：讀／禱／伴。", "畫「我可以關心的一個人」。"],
        advance=[
            "門訓階段：初信跟讀→小組→能教（細則→C）。",
            "領袖培訓細節進 C／教會事工模組。",
        ],
        pastor="勿用羞恥逼「立刻帶人」；鼓勵小步驟。",
        teacher=[
            "時間：10′全劇 · 15′三拍生活 · 10′帶一人 · 10′見證 · 5′差遣",
            "道具：週曆卡 · 姓名卡（選）",
            "陷阱：勿用羞恥逼「立刻帶人」。",
            "結束：明示下一站 T2-L1／T2 Landing。",
        ],
    ),
]


def rows(steps):
    return "".join(f"<tr><td>{a}</td><td>{b}</td><td>{c}</td><td>{d}</td></tr>" for a, b, c, d in steps)


def ul(items):
    return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def links_html(items):
    return "".join(f'<a href="{href}">{label}</a>' for label, href in items)


def ext_html(items):
    return "".join(
        f'<a href="{href}" target="_blank" rel="noopener noreferrer">{label}</a>'
        for label, href in items
    )


def render(L):
    tag_class = "tag-a" if L["layer"] == "A" else "tag-b"
    quiz_ul = "<ul>" + "".join(f"<li>{q}</li>" for q in L["quiz"]) + "</ul>"
    return f"""<!DOCTYPE html>
<html lang="zh-Hant">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{L['id']}｜{L['title']}（{L['layer']}）</title>
  <!-- 波1：依 T4-T1-L1 殼收斂導覽／B·C 外連 · docs/curriculum/T4_ENGINEERING_PLAN_V1.md -->
  <style>{CSS}</style>
</head>
<body>
  <div class="wrap">
    <header class="site-header print-hide">
      <div class="header-top">
        <div class="brand">
          <div class="brand-logo">T1</div>
          <div>
            <div class="brand-sub">信仰四寶 · T1 · 層級 {L['layer']}</div>
            <h1 class="brand-title">{L['id']}｜{L['title']}</h1>
          </div>
        </div>
        <div class="pill-strip">
          <a class="mini-tab active" href="../../t4_t1_landing.html">T1 316</a>
          <a class="mini-tab" href="../../t4_t2_landing.html">T2 主禱文</a>
          <a class="mini-tab" href="../../t4_t3_landing.html">T3 信經</a>
          <a class="mini-tab" href="../../t4_t4_landing.html">T4 軍裝</a>
        </div>
      </div>
      <div class="course-chrome" aria-label="課程導覽">
        <span class="{tag_class}">{L['layer']}</span>
        <span>{L['id']}</span>
        <a href="../../t4_landing.html">T 總覽</a>
        <a href="../../t4_t1_landing.html">T1 Landing</a>
        <a href="curriculum_table.html">課綱表</a>
        {links_html(L['c_links'])}
        <span style="flex:1 1 auto;"></span>
        <a href="{L['next']}">{L['next_label']}</a>
      </div>
    </header>

    <div class="draft-bar">母版狀態：<strong>draft</strong> · 課綱層 <strong>{L['layer']}</strong>（A=全劇／B=跟進）· C 只連工具箱錨點，不嵌整櫃 · 影片／深研外連開新分頁。</div>

    <div class="tabs print-hide" role="tablist">
      <button type="button" class="active" data-tab="standard">標準版</button>
      <button type="button" data-tab="child">兒童版</button>
      <button type="button" data-tab="advance">進階</button>
      <button type="button" data-tab="appendix">教師附錄</button>
    </div>

    <section id="standard" class="panel active">
      <h2>本課一句話</h2>
      <p>{L['one']}</p>
      <div class="flash"><strong>閃卡口訣：</strong>{L['cue']}</div>
      <h2>課目標</h2>
      <p>{L['goal']}</p>
      <h2>經文</h2>
      <p>{L['scripture']}</p>
      <h2>口訣 · 動作 · 走位</h2>
      <table>
        <thead><tr><th>步驟</th><th>動作</th><th>意義</th><th>福音進程</th></tr></thead>
        <tbody>{rows(L['steps'])}</tbody>
      </table>
      <h2>真理精義</h2>
      {ul(L['truths'])}
      <h2>放射理解（只連 C）</h2>
      <div class="ext-row">{links_html([(x[0], x[1]) for x in L['c_links']])}</div>
      <h2>資源／外連</h2>
      <div class="ext-row">{ext_html(L['ext_links'])}</div>
      <h2>操練／筆記</h2>
      <div class="tools print-hide">
        <button type="button" id="btnSave">儲存筆記</button>
        <button type="button" id="btnQuiz">顯示自測</button>
        <button type="button" onclick="window.print()">列印本課</button>
      </div>
      <textarea id="notes" placeholder="本課最想記住的一個動作或一句話…"></textarea>
      <div id="quiz" style="display:none;margin-top:10px;"><h2>教得出檢查</h2>{quiz_ul}</div>
    </section>

    <section id="child" class="panel">
      <h2>兒童版一句話</h2>
      <p>{L['child_one']}</p>
      <div class="flash">必留口訣：{L['cue']}</div>
      <h2>一起做</h2>
      {ul(L['child_do'])}
    </section>

    <section id="advance" class="panel">
      <h2>進階</h2>
      {ul(L['advance'])}
      <details class="pastor"><summary>【牧者審核】（預設摺疊）</summary><p>{L['pastor']}</p></details>
      <p style="margin-top:10px;">更深放射：{links_html([(L['radiant'], '../radiant/t4_index.html#' + L['radiant'])])}</p>
    </section>

    <section id="appendix" class="panel">
      <h2>教師附錄</h2>
      {ul(L['teacher'])}
      <p>素材索引：本課 HTML · <a href="../radiant/t4_index.html#{L['radiant']}">{L['radiant']}</a> · 舊 ch1 雙軌見 L1。</p>
    </section>

    <div class="nav-row print-hide">
      <a href="{L['prev']}">{L['prev_label']}</a>
      <a href="../../t4_t1_landing.html">T1 Landing</a>
      <a href="{L['next']}">{L['next_label']}</a>
    </div>
  </div>
  <script>
    (function () {{
      var key = 'bible100_t4_{L['id']}_notes';
      var notes = document.getElementById('notes');
      try {{ notes.value = localStorage.getItem(key) || ''; }} catch (e) {{}}
      document.getElementById('btnSave').onclick = function () {{
        try {{ localStorage.setItem(key, notes.value); alert('已儲存於本機'); }} catch (e) {{ alert('無法儲存'); }}
      }};
      document.getElementById('btnQuiz').onclick = function () {{
        var q = document.getElementById('quiz');
        q.style.display = q.style.display === 'none' ? 'block' : 'none';
      }};
      document.querySelectorAll('.tabs button').forEach(function (btn) {{
        btn.addEventListener('click', function () {{
          document.querySelectorAll('.tabs button').forEach(function (b) {{ b.classList.remove('active'); }});
          document.querySelectorAll('.panel').forEach(function (p) {{ p.classList.remove('active'); }});
          btn.classList.add('active');
          document.getElementById(btn.getAttribute('data-tab')).classList.add('active');
        }});
      }});
    }})();
  </script>
</body>
</html>
"""


T2_L1_STUB = """<!DOCTYPE html>
<html lang="zh-Hant">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>T4-T2-L1｜主禱文全劇＋天上的父（A・波1閉環 stub）</title>
  <style>
    body { margin:0; font-family:"Microsoft JhengHei","Microsoft YaHei",sans-serif; background:#f1f5f9; color:#0f172a; font-size:14px; line-height:1.55; }
    .wrap { max-width:920px; margin:0 auto; padding:16px; }
    .card { background:#fff; border-radius:12px; padding:18px; box-shadow:0 2px 10px rgba(15,23,42,.06); }
    .tag { display:inline-block; background:#e7f6ed; color:#1b5e3b; border-radius:999px; padding:2px 8px; font-size:11px; font-weight:800; }
    a { color:#059669; font-weight:700; text-decoration:none; }
    .nav { display:flex; flex-wrap:wrap; gap:12px; margin-top:14px; }
    .note { background:#ecfdf5; border:1px dashed #6ee7b7; border-radius:8px; padding:10px 12px; font-size:12px; margin-top:12px; }
  </style>
</head>
<body>
  <div class="wrap">
    <div class="card">
      <span class="tag">A · stub（波1閉環）</span>
      <h1 style="margin:8px 0;">T4-T2-L1｜主禱文全劇＋天上的父</h1>
      <p>本頁為 <strong>T1-L6 → T2-L1 導航閉環</strong> 佔位。完整 A 課（遷舊 ch5＋走位圖）屬工程規劃 <strong>波2</strong>。</p>
      <div class="note">小白可先回 T2 Landing 看柱地圖；老師可開舊 ch5 備課。</div>
      <div class="nav">
        <a href="T4-T1-L6.html">← 回 T1-L6</a>
        <a href="../../t4_t2_landing.html">T2 Landing</a>
        <a href="../../t4_landing.html">T 總覽</a>
        <a href="../../cn/T4/chapters/chapter5.html">舊 ch5 雙軌</a>
        <a href="../radiant/t4_index.html#T2">C・T2</a>
      </div>
    </div>
  </div>
</body>
</html>
"""


def main():
    for L in lessons:
        path = base / f"{L['id']}.html"
        path.write_text(render(L), encoding="utf-8")
        print("wrote", path)
    stub = base / "T4-T2-L1.html"
    stub.write_text(T2_L1_STUB, encoding="utf-8")
    print("wrote", stub)


if __name__ == "__main__":
    main()
