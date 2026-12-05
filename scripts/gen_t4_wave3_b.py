# -*- coding: utf-8 -*-
"""Wave 3: thicken T1 B/A follow-ups + generate T2-L2..L4; light SVG for T2-L1."""
from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "languages" / "interactive" / "t4"

CSS = r"""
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
    .brand-logo.t2 { background: linear-gradient(135deg,#047857,#0f766e); }
    .brand-sub { font-size: 10.5px; font-weight: 700; color: var(--c-t1); }
    .brand-sub.t2 { color: #047857; }
    .brand-title { margin: 0; font-size: 14.5px; font-weight: 800; }
    .pill-strip { display: flex; flex-wrap: wrap; gap: 6px; }
    .mini-tab { display: inline-flex; padding: 4px 10px; border-radius: 999px; font-size: 12px; font-weight: 800; border: 1.5px solid var(--line); background: #f8fafc; color: var(--muted); text-decoration: none; }
    .mini-tab.active { background: var(--c-t1); color: #fff; border-color: var(--c-t1); }
    .mini-tab.active.t2 { background: #047857; border-color: #047857; }
    .course-chrome { display: flex; flex-wrap: wrap; align-items: center; gap: 8px; font-size: 11.5px; font-weight: 700; color: var(--muted); padding: 6px 0 2px; border-bottom: 1px dashed var(--line); margin-top: 6px; }
    .course-chrome a { color: #1d4ed8; text-decoration: none; font-weight: 800; }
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
    .legacy-quote { border-left: 4px solid #b45309; background: #fffbeb; padding: 10px 12px; border-radius: 0 10px 10px 0; font-size: 13.5px; margin: 8px 0; }
    .legacy-quote cite { display:block; margin-top:6px; font-size:11.5px; color:#92400e; font-style:normal; }
    .thumb-row { display:grid; grid-template-columns: repeat(auto-fill,minmax(120px,1fr)); gap:8px; margin:8px 0 12px; }
    .thumb-row a { display:block; border:1px solid var(--line); border-radius:10px; overflow:hidden; background:#f8fafc; text-decoration:none; }
    .thumb-row img { width:100%; height:auto; display:block; }
    .thumb-row span { display:block; font-size:10px; color:#64748b; padding:4px 6px; text-align:center; }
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


def render_page(cfg: dict) -> str:
    pillar = cfg.get("pillar", "t1")
    logo_cls = " t2" if pillar == "t2" else ""
    active = {f"t{i}": "" for i in range(1, 5)}
    active[pillar] = " active" + (logo_cls if pillar == "t2" else "")
    steps_rows = "".join(
        f"<tr><td>{a}</td><td>{b}</td><td>{c}</td><td>{d}</td></tr>" for a, b, c, d in cfg["steps"]
    )
    truths = "".join(f"<li>{t}</li>" for t in cfg["truths"])
    quiz = "".join(f"<li>{q}</li>" for q in cfg["quiz"])
    child_do = "".join(f"<li>{x}</li>" for x in cfg["child_do"])
    advance = "".join(f"<li>{x}</li>" for x in cfg["advance"])
    teacher = "".join(f"<li>{x}</li>" for x in cfg["teacher"])
    c_links = "".join(f'<a href="{h}">{lab}</a>' for lab, h in cfg["c_links"])
    ext = "".join(
        f'<a href="{h}" target="_blank" rel="noopener noreferrer">{lab}</a>' for lab, h in cfg.get("ext_links", [])
    )
    quotes = "".join(
        f'<blockquote class="legacy-quote">{q}<cite>{src}</cite></blockquote>' for q, src in cfg.get("quotes", [])
    )
    thumbs = ""
    if cfg.get("thumbs"):
        items = "".join(
            f'<a href="{src}" target="_blank" rel="noopener"><img src="{src}" alt="{lab}" loading="lazy"><span>{lab}</span></a>'
            for lab, src in cfg["thumbs"]
        )
        thumbs = f'<h2>本課參考圖（系統圖庫）</h2><div class="thumb-row">{items}</div>'
    layer_tag = "tag-a" if cfg["layer"] == "A" else "tag-b"
    landing = cfg["landing"]
    return f"""<!DOCTYPE html>
<html lang="zh-Hant">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{cfg['id']}｜{cfg['title']}（{cfg['layer']}）</title>
  <style>{CSS}</style>
</head>
<body>
  <div class="wrap">
    <header class="site-header print-hide">
      <div class="header-top">
        <div class="brand">
          <div class="brand-logo{logo_cls}">{cfg['logo']}</div>
          <div>
            <div class="brand-sub{logo_cls}">信仰四寶 · {cfg['logo']} · 層級 {cfg['layer']} · 波3</div>
            <h1 class="brand-title">{cfg['id']}｜{cfg['title']}</h1>
          </div>
        </div>
        <div class="pill-strip">
          <a class="mini-tab{active['t1']}" href="../../t4_t1_landing.html">T1 316</a>
          <a class="mini-tab{active['t2']}" href="../../t4_t2_landing.html">T2 主禱文</a>
          <a class="mini-tab{active['t3']}" href="../../t4_t3_landing.html">T3 信經</a>
          <a class="mini-tab{active['t4']}" href="../../t4_t4_landing.html">T4 軍裝</a>
        </div>
      </div>
      <div class="course-chrome">
        <span class="{layer_tag}">{cfg['layer']}</span>
        <span>{cfg['id']}</span>
        <a href="../../t4_landing.html">T 總覽</a>
        <a href="{landing}">{cfg['logo']} Landing</a>
        <a href="curriculum_table.html">課綱表</a>
        {c_links}
        <span style="flex:1 1 auto;"></span>
        <a href="{cfg['next']}">{cfg['next_label']}</a>
      </div>
    </header>

    <div class="draft-bar">母版狀態：<strong>draft</strong> · 波3 加厚（舊頁溫暖教導＋圖庫）· C 只錨點 · 一課一焦點。</div>

    <div class="tabs print-hide" role="tablist">
      <button type="button" class="active" data-tab="standard">標準版</button>
      <button type="button" data-tab="child">兒童版</button>
      <button type="button" data-tab="advance">進階</button>
      <button type="button" data-tab="appendix">教師附錄</button>
    </div>

    <section id="standard" class="panel active">
      <h2>本課一句話</h2>
      <p>{cfg['one']}</p>
      <div class="flash"><strong>閃卡口訣：</strong>{cfg['cue']}</div>
      <h2>課目標</h2>
      <p>{cfg['goal']}</p>
      <h2>經文</h2>
      <p>{cfg['scripture']}</p>
      <h2>銜接 A 骨架</h2>
      <p style="font-size:13px;color:#475569;">{cfg.get('link_a', '')}</p>
      <h2>口訣 · 動作 · 走位</h2>
      <table>
        <thead><tr><th>步驟</th><th>動作</th><th>意義</th><th>福音／禱程</th></tr></thead>
        <tbody>{steps_rows}</tbody>
      </table>
      <h2>舊頁溫暖教導</h2>
      {quotes or '<p style="color:#64748b;font-size:13px;">（見舊頁雙軌與摘錄）</p>'}
      {thumbs}
      <h2>真理精義</h2>
      <ul>{truths}</ul>
      <h2>放射理解（只連 C）</h2>
      <div class="ext-row">{c_links}</div>
      <h2>資源／外連</h2>
      <div class="ext-row">{ext}<a href="{cfg.get('old_ch', '#')}">{cfg.get('old_label', '舊頁')}</a></div>
      <h2>操練／筆記</h2>
      <div class="tools print-hide">
        <button type="button" id="btnSave">儲存筆記</button>
        <button type="button" id="btnQuiz">顯示自測</button>
        <button type="button" onclick="window.print()">列印本課</button>
      </div>
      <textarea id="notes" placeholder="本課最想記住的一個動作或一句話…"></textarea>
      <div id="quiz" style="display:none;margin-top:10px;"><h2>教得出檢查</h2><ul>{quiz}</ul></div>
    </section>

    <section id="child" class="panel">
      <h2>兒童版一句話</h2>
      <p>{cfg['child_one']}</p>
      <div class="flash">必留口訣：{cfg['cue']}</div>
      <h2>一起做</h2>
      <ul>{child_do}</ul>
    </section>

    <section id="advance" class="panel">
      <h2>進階</h2>
      <ul>{advance}</ul>
      <details class="pastor"><summary>【牧者審核】（預設摺疊）</summary><p>{cfg['pastor']}</p></details>
    </section>

    <section id="appendix" class="panel">
      <h2>教師附錄</h2>
      <ul>{teacher}</ul>
      <p>素材索引：本課 HTML · 摘錄 <a href="../../../docs/curriculum/legacy_extracts/{cfg.get('extract', '')}">{cfg.get('extract', '')}</a></p>
    </section>

    <div class="nav-row print-hide">
      <a href="{cfg['prev']}">{cfg['prev_label']}</a>
      <a href="{landing}">{cfg['logo']} Landing</a>
      <a href="{cfg['next']}">{cfg['next_label']}</a>
    </div>
  </div>
  <script>
    (function () {{
      var key = 'bible100_t4_{cfg['id']}_notes';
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


T1 = [
    dict(
        id="T4-T1-L2",
        pillar="t1",
        logo="T1",
        layer="B",
        title="罪與悔改：隔離與歸回",
        landing="../../t4_t1_landing.html",
        old_ch="../../cn/T4/chapters/chapter1.html",
        old_label="舊 ch1",
        extract="t1_ch1_extract.md",
        prev="T4-T1-L1.html",
        prev_label="← 上一課 L1",
        next="T4-T1-L3.html",
        next_label="下一課 L3 →",
        one="看清罪使人與神隔離，並用回轉（悔改）的動作走回路。",
        goal="能解釋「罪書下沉」與「轉向神」；銜接 L1 第 5–6 步，為十架鋪路。",
        scripture="「因為世人都犯了罪，虧缺了神的榮耀。」（羅 3:23）｜「罪的工價乃是死；惟有神的恩賜……乃是永生。」（羅 6:23）｜「你們的罪孽使你們與神隔絕。」（賽 59:2）",
        cue="罪使人與神隔離；悔改是回轉歸向神。",
        link_a="對齊 L1 第 5 步「罪墜」＋第 6 步「自救撞壁」——本課把隔離講透，並練習「轉向」尚未架橋。",
        steps=[
            ("1", "複習：左手＝神、右手＝人相接（L1 1–4）", "原初同在", "創造的愛"),
            ("2", "右手拿罪書下沉，與左手分開", "隔離", "人犯罪"),
            ("3", "右手移向滅亡方向（勿誇張驚嚇）", "後果", "罪的工價"),
            ("4", "嘗試上爬／行善姿，仍夠不到左手", "無法自救", "人靠自己"),
            ("5", "口說「我離開了」；放下罪書，身體轉向神", "認罪＋回轉", "悔改"),
            ("6", "指向下一課十架橋（暫不完成）", "盼望", "需要救主"),
        ],
        quotes=[
            (
                "人（右手）因犯罪（拿起罪書或重物）降下，與神（左手）隔離……我們最初選擇了背叛祂，偏行己路；今天仍走這條路，結果與神隔離。",
                "舊 ch1｜人犯罪",
            ),
            (
                "自古以來，人類想盡方法要架通鴻溝……善行、尋永生之道、修行……結果都失敗了。「你們得救是本乎恩，也因著信……也不是出於行為。」（弗 2:8-9）",
                "舊 ch1｜人靠自己",
            ),
            (
                "悔改不是自我懲罰表演：承認需要（我是罪人）→ 願意轉離罪 → 相信唯有基督能接我回去（下課十架）。",
                "舊 ch1｜決志節奏（本課先練前兩拍）",
            ),
        ],
        thumbs=[
            ("罪隔示意", "../../images/t4/t1/legacy/image011.jpg"),
            ("橋／隔離圖", "../../images/t4/t1/legacy/image012.jpg"),
            ("四律參考", "../../images/t4/t1/legacy/image014.jpg"),
        ],
        truths=[
            "罪不只是「做壞事」，更是與聖潔的神關係破裂。",
            "懊悔停在情緒；悔改含回轉與信靠。",
            "本課接 L1 隔離，為 L3 十架鋪路——先認病，再談藥。",
        ],
        quiz=["罪書下沉代表？　與神隔離", "為何爬不回去？　無法自救", "悔改核心動作？　轉向神"],
        child_one="做錯事會讓我們離開天父；說對不起，轉回來。",
        child_do=["做「分開」再「轉回來」兩次。", "畫裂縫，下週再畫橋。"],
        advance=["連讀：賽 59:2；箴 14:12；約壹 1:8–9。", "討論：好人還需要悔改嗎？"],
        pastor="勿說「神拋棄人」；個人深處認罪轉介牧者。兒童班不細講地獄圖像。",
        teacher=[
            "時間：5′L1複習 · 15′罪隔 · 10′無法自救 · 10′轉向 · 5′禱告",
            "道具：罪書／紙牌 · 箭頭「滅亡／永生」",
            "陷阱：勿羞辱學員；強調神仍呼召歸回。",
        ],
        c_links=[("C・罪論／悔改", "../radiant/t4_index.html#R-T1-SIN"), ("C 工具箱", "../radiant/t4_index.html")],
        ext_links=[
            ("羅 3:23 ↗", "https://bible.fhl.net/new/read.php?VERSION=unv&TABFLAG=1&chineses=%E7%BE%85&chap=3&sec=23"),
        ],
    ),
    dict(
        id="T4-T1-L3",
        pillar="t1",
        logo="T1",
        layer="B",
        title="獨生子與十字架",
        landing="../../t4_t1_landing.html",
        old_ch="../../cn/T4/chapters/chapter1.html",
        old_label="舊 ch1",
        extract="t1_ch1_extract.md",
        prev="T4-T1-L2.html",
        prev_label="← 上一課 L2",
        next="T4-T1-L4.html",
        next_label="下一課 L4 →",
        one="用十架把「神的手」與「人的手」重新接上，明白獨生子賜下之路。",
        goal="能邊做邊說：不是我爬回去，是祂下來接我；銜接 L1 第 7 步。",
        scripture="「神愛世人，甚至將他的獨生子賜給他們……」（約 3:16）｜「在神和人中間，只有一位中保……基督耶穌。」（提前 2:5）｜「惟有基督在我們還作罪人的時候為我們死。」（羅 5:8）",
        cue="神將獨生子賜下；十架開路，使人能歸回。",
        link_a="對齊 L1 第 7 步「道成肉身＋十架架橋」——本課特寫這座橋。",
        steps=[
            ("1", "複習隔離姿（L2）", "問題", "需要橋"),
            ("2", "左手向下：神派人／道成肉身", "降臨", "神救贖"),
            ("3", "左手拿起罪書重物：承擔罪債", "代替", "義替不義"),
            ("4", "雙手伸展成十／或道具十架架橋", "十字架", "唯一中保"),
            ("5", "口說：不是靠我爬回去，是祂來接我", "恩典", "唯獨基督"),
            ("6", "停在「信」的預備姿（指向 L4）", "邀請", "信而得生"),
        ],
        quotes=[
            (
                "左手開始向下，喻神愛人，派獨生子到世上來；左手拿起右手的重物，喻承擔人的罪。耶穌死在十字架上又復活，償清罪債，架通鴻溝。",
                "舊 ch1｜神救贖",
            ),
            (
                "「因為只有一位神，在神和人中間，只有一位中保，乃是降世為人的基督耶穌。」（提前 2:5）「因基督也曾一次為罪受苦（有古卷：受死），就是義的代替不義的……」（彼前 3:18）",
                "舊 ch1｜經文",
            ),
            (
                "左手將重物拋去，喻神除去罪；兩手伸展向兩旁，喻十字架——神已經預備唯一救法，人必須信靠接受。",
                "舊 ch1｜神的救法",
            ),
        ],
        thumbs=[
            ("福音橋", "../../images/t4/t1/legacy/image009.jpg"),
            ("十架示意", "../../images/t4/t1/legacy/image010.jpg"),
            ("封面圖", "../../images/t4/t1/cover/chapte1.jpg"),
        ],
        truths=[
            "十架是神的愛付出到極致，不是人感動神的業績。",
            "「獨生子」強調這條路的獨一與珍貴。",
            "勿把十架講成勵志空殼——橋只有這一座。",
        ],
        quiz=["十架扮演？　橋接神與人", "中保是誰？　基督耶穌", "下節拍？　信"],
        child_one="耶穌像一座橋，讓我們可以再靠近天父。",
        child_do=["用手比大「十」字。", "兩人溫柔比「橋」幫助相接。"],
        advance=["連讀：約 3:14–18；賽 53:5–6；西 1:20。", "Q：其他善行能代替十架嗎？不能。"],
        pastor="兒童班不細述酷刑；勿把十架講成勵志象徵而抽空贖罪。",
        teacher=[
            "時間：5′L2 · 15′十架橋 · 10′經文 · 10′互教 · 5′溫柔邀請",
            "道具：十字道具或手勢",
            "陷阱：勿羞辱「還在谷底」的人。",
        ],
        c_links=[("C・十字架", "../radiant/t4_index.html#R-T1-CROSS"), ("C 工具箱", "../radiant/t4_index.html")],
        ext_links=[("約 3:16 ↗", "https://bible.fhl.net/new/read.php?VERSION=unv&TABFLAG=1&chineses=%E7%B4%84&chap=3&sec=16")],
    ),
    dict(
        id="T4-T1-L4",
        pillar="t1",
        logo="T1",
        layer="B",
        title="信而得永生：重生與確據",
        landing="../../t4_t1_landing.html",
        old_ch="../../cn/T4/chapters/chapter1.html",
        old_label="舊 ch1",
        extract="t1_ch1_extract.md",
        prev="T4-T1-L3.html",
        prev_label="← 上一課 L3",
        next="T4-T1-L5.html",
        next_label="下一課 L5 →",
        one="完成「信 → 相接 → 走向永生」；分清真信心與感覺起伏。",
        goal="能帶出溫柔邀請與決志四拍；銜接 L1 第 8–10 步。",
        scripture="「叫一切信他的，不致滅亡，反得永生。」（約 3:16）｜「凡接待他的……作神的兒女。」（約 1:12）｜「人有了神的兒子就有生命……要叫你們知道自己有永生。」（約一 5:12-13）",
        cue="信祂的人不致滅亡，反得永生。",
        link_a="對齊 L1 第 8–10 步：站上十架橋 → 升回 → 走向永生。",
        steps=[
            ("1", "十架橋已接上（L3）", "救恩成就", "客觀事實"),
            ("2", "四拍：認需要→轉離罪→信死而復活→請主進來", "回應", "決志節奏"),
            ("3", "口說「我信耶穌」並雙手穩穩相接", "信", "個人投靠"),
            ("4", "相接雙手移向「永生」；約一 5:13 確據", "得永生", "新身分"),
            ("5", "深呼吸：感覺會變，應許不變", "確據", "站在話語上"),
        ],
        quotes=[
            (
                "現在，你還有什麼理由不接受耶穌？只要：①承認需要（我是罪人）②願意轉離罪（悔改）③相信耶穌為你死而復活④藉禱告請祂進入並掌管生命。",
                "舊 ch1｜信而得救",
            ),
            (
                "「凡接待他的，就是信他名的人，他就賜他們權柄作神的兒女。」（約 1:12）「凡求告主名的，就必得救。」（羅 10:13）",
                "舊 ch1｜神的保證",
            ),
            (
                "「人有了神的兒子就有生命……要叫你們知道自己有永生。」（約一 5:12-13）這只是在基督裏新生命之開端。",
                "舊 ch1｜作神兒女",
            ),
        ],
        thumbs=[
            ("接待／叩門示意", "../../images/t4/t1/legacy/image019.jpg"),
            ("生命方向", "../../images/t4/t1/legacy/image020.png"),
            ("封面圖2", "../../images/t4/t1/cover/chapte2.jpg"),
        ],
        truths=[
            "信是投靠基督，不是「信自己夠好」。",
            "確據靠神的應許多於情緒。",
            "收束約 3:16：愛／賜子／信／永生。",
        ],
        quiz=["信之後雙手？　相接走向永生", "確據靠？　神的應許", "四節拍？　愛／賜子／信／永生"],
        child_one="我相信耶穌，天父就說：你是我的孩子。",
        child_do=["一起說「我信耶穌」並拍手相接。", "畫心寫「永生」。"],
        advance=["連讀：羅 10:9–13；約 5:24。", "洗禮教義差異標【牧】，主課不爭論。"],
        pastor="邀請要清楚而溫柔，勿用恐嚇取得決志。",
        teacher=[
            "時間：5′串L1–L3 · 15′信與確據 · 10′見證 · 10′互教 · 5′祝福",
            "道具：永生方向標 · 約3:16卡",
            "陷阱：勿催逼；給人安靜回應空間。",
        ],
        c_links=[("C・新生命", "../radiant/t4_index.html#R-T1-NEWLIFE"), ("C 工具箱", "../radiant/t4_index.html")],
        ext_links=[("約一 5:13 ↗", "https://bible.fhl.net/new/read.php?VERSION=unv&TABFLAG=1&chineses=%E7%B4%84%E4%B8%80&chap=5&sec=13")],
    ),
    dict(
        id="T4-T1-L5",
        pillar="t1",
        logo="T1",
        layer="A",
        title="佈道法精選：教得出的一套",
        landing="../../t4_t1_landing.html",
        old_ch="../../cn/T4/chapters/chapter1.html",
        old_label="舊 ch1",
        extract="t1_ch1_extract.md",
        prev="T4-T1-L4.html",
        prev_label="← 上一課 L4",
        next="T4-T1-L6.html",
        next_label="下一課 L6 →",
        one="選定「一套」主打佈道法，練到能在 5 分鐘內教另一個人。",
        goal="以約 3:16 動作版為主打，串 L1–L4 成可教流程；其他套法只連 C。",
        scripture="「你們要去，使萬民作我的門徒……」（太 28:19–20）｜「只要心裏相信……口裏承認。」（羅 10:9–10）",
        cue="一套主打佈道法——記得住就能傳。",
        link_a="第二個 A：把 L1 全劇＋L2–L4 節點串成「開場→罪→十架→信→邀請」。",
        steps=[
            ("1", "先做約3:16骨架全劇（L1）", "共同語言", "A全劇底"),
            ("2", "串 L2 隔離／L3 十架／L4 信", "節點", "可複製"),
            ("3", "演示：開場→罪→十架→信→邀請", "流程", "5 分鐘"),
            ("4", "學員兩兩互教", "教得出", "提後2:2"),
            ("5", "其他套法（五色／五指／羅馬路…）→C", "邊界", "C≠主線"),
        ],
        quotes=[
            (
                "舊頁「傳福音工具」含：福音橋、五色福音、五指、羅馬路、三福故事編織——本課只選定一套主打，其餘進 C 工具箱，避免同堂塞爆。",
                "舊 ch1｜Tools（參考庫）",
            ),
            (
                "個人見證可用 Before／During／After；本課互教時可各說 1 分鐘見證＋4 分鐘動作。",
                "舊 ch1｜Personal Witness",
            ),
        ],
        thumbs=[
            ("五色／工具", "../../images/t4/t1/legacy/image015.gif"),
            ("生命方向圖", "../../images/t4/t1/legacy/image016.gif"),
            ("基督為主", "../../images/t4/t1/legacy/image018.gif"),
        ],
        truths=[
            "主課只精選一套；其餘進 C。",
            "傳福音是順服與愛，不是業績競賽。",
            "動作版本身就可以是主打法。",
        ],
        quiz=["為何只選一套？　記得住教得出", "其他法去哪？　C 工具箱", "本課層級？　A"],
        child_one="我們學一套簡單動作，告訴朋友：神好愛你。",
        child_do=["對家人教一次約3:16動作。", "不比較哪個方法比較厲害。"],
        advance=["可列工具箱清單供成人選讀（見 radiant）。", "職場見證進進階。"],
        pastor="壓力傳銷式話術禁用。",
        teacher=[
            "時間：10′全劇 · 15′主打法 · 15′互教 · 5′分享禱告",
            "道具：流程海報 · 計時器",
            "陷阱：勿同堂塞三套方法。",
        ],
        c_links=[
            ("C・佈道工具箱", "../radiant/t4_index.html#R-T1-EVANGELISM"),
            ("回 L1 全劇", "T4-T1-L1.html"),
        ],
        ext_links=[],
    ),
    dict(
        id="T4-T1-L6",
        pillar="t1",
        logo="T1",
        layer="B",
        title="新生活與門訓入門",
        landing="../../t4_t1_landing.html",
        old_ch="../../cn/T4/chapters/chapter1.html",
        old_label="舊 ch1",
        extract="t1_ch1_extract.md",
        prev="T4-T1-L5.html",
        prev_label="← 上一課 L5",
        next="T4-T2-L1.html",
        next_label="下一柱 T2-L1 →",
        one="信了以後：讀經／禱告／團契／帶一人——四拍起步。",
        goal="能說出新生活四拍＋提後 2:2；銜接 L1 第 9–10 步與舊表「即時栽培」。",
        scripture="「你在許多見證人面前聽見我所教訓的，也要交託那忠心能教導別人的人。」（提後 2:2）｜約 1:12",
        cue="讀經・禱告・團契・帶一人。",
        link_a="L1 升回／永生之後的生活；柱末可轉 T2 主禱文。",
        steps=[
            ("1", "複習：信而相接走向永生", "新身分", "作神兒女"),
            ("2", "四拍：讀經／禱告／團契／見證", "養成", "建立新生命"),
            ("3", "即時栽培：歡迎、屬靈生日卡、介紹途徑", "跟進", "舊表節奏"),
            ("4", "帶一人：提後 2:2 交託可教之人", "門訓", "不是收集聽眾"),
            ("5", "指向 T2-L1：用主禱文學與父說話", "轉柱", "敬拜禱告"),
        ],
        quotes=[
            (
                "要建立新生命，你必須：天天讀聖經；天天禱告；把基督介紹給別人；加入傳揚基督的教會；在饑渴世代作基督的代表。",
                "舊 ch1｜歸入教會",
            ),
            (
                "即時栽培：①神的家歡迎你 ②簽署屬靈生日卡 ③介紹靈命成長途徑 ④需要時預告轉介。",
                "舊 ch1｜即時栽培",
            ),
        ],
        thumbs=[
            ("成長示意", "../../images/t4/t1/legacy/image022.jpg"),
            ("團契／教會", "../../images/t4/t1/legacy/image023.jpg"),
        ],
        truths=[
            "得救是起點，不是畢業。",
            "門訓是交託可教之人。",
            "standard 只留四拍；細則進 advance／C／教會模組。",
        ],
        quiz=["四拍？　讀經禱告團契帶一人", "即時栽培一例？　屬靈生日卡", "下一柱？　T2 主禱文"],
        child_one="信耶穌之後，我們每天跟天父說話、讀故事、跟教會家人在一起。",
        child_do=["三指遊戲：讀／禱／愛。", "說出一位想關心的朋友。"],
        advance=["門訓階段、初信八課→C／教會事工。", "連教會模組報到流程。"],
        pastor="敏感個案轉介牧者；勿把門訓變成績效壓力。",
        teacher=[
            "時間：5′確據 · 15′四拍 · 10′即時栽培 · 10′帶一人 · 5′差遣轉 T2",
            "道具：屬靈生日卡樣張 · 四拍海報",
            "陷阱：L6 勿灌全套門訓手冊。",
        ],
        c_links=[("C・門訓／栽培", "../radiant/t4_index.html#R-T1-DISCIPLE"), ("T2 Landing", "../../t4_t2_landing.html")],
        ext_links=[],
    ),
]

T2 = [
    dict(
        id="T4-T2-L2",
        pillar="t2",
        logo="T2",
        layer="B",
        title="尊名為聖",
        landing="../../t4_t2_landing.html",
        old_ch="../../cn/T4/chapters/chapter5.html",
        old_label="舊 ch5",
        extract="t2_ch5_extract.md",
        prev="T4-T2-L1.html",
        prev_label="← 上一課 L1",
        next="T4-T2-L3.html",
        next_label="下一課 L3 →",
        one="第一願：願人都尊你的名為聖——用動作與生活把神的名分別出來。",
        goal="能做出「尊／分別為聖」手勢，並檢核言語與生活是否輕慢聖名。",
        scripture="「願人都尊你的名為聖。」（太 6:9）",
        cue="尊你的名為聖——口與生活都分別出來。",
        link_a="接 L1「天上的父」之後第一願；椅子／走位可停在第二位置。",
        steps=[
            ("1", "站第二位置（或標記點）", "進入第一願", "走位"),
            ("2", "兩手掌一上一下合上（尊）", "尊敬", "口訣"),
            ("3", "兩手上下分開至頭及腹（分別為聖）", "聖別", "動作"),
            ("4", "口說：願人都尊你的名為聖", "宣言", "禱文"),
            ("5", "生活檢核：言語／玩笑／誓言", "應用", "本週"),
        ],
        quotes=[
            (
                "兩手掌一上一下合上，（尊）；兩手同時向上下分開至頭及腹處。（分別為聖）——願人都尊你的名為聖。",
                "舊 ch5｜尊名動作",
            ),
            ("神的名不是口頭禪；尊名＝在心思、言語、決定上把祂分別為聖。", "舊 ch5 精神｜應用"),
        ],
        thumbs=[
            ("主禱文圖1", "../../images/t4/t2/lesson/1ed1e2b3-991f-41d5-8235-e0448971b649.jpg"),
            ("主禱文圖2", "../../images/t4/t2/lesson/14e7b101-54dc-419c-8b5c-1c6d043209c9.jpg"),
        ],
        truths=["第一願先對準神，再談我們的求。", "虛妄起誓／輕慢聖名要温柔提醒。", "兒童：尊重天父的名字。"],
        quiz=["第一願原文？　願人都尊你的名為聖", "合掌再分開代表？　尊／分別為聖", "本週檢核？　言語與玩笑"],
        child_one="天父的名字好寶貴，我們說話要尊敬祂。",
        child_do=["做合掌再分開兩次。", "說：願人都尊你的名為聖。"],
        advance=["聖名／虛妄起誓經文連讀。", "文化中「神啊」口頭禪討論。"],
        pastor="避免羞辱學員過去的口頭禪；引導更新即可。",
        teacher=["時間：5′L1 · 15′動作 · 10′生活檢核 · 10′互教 · 5′禱", "道具：第二位置標記", "陷阱：勿變律法棍。"],
        c_links=[("C 工具箱", "../radiant/t4_index.html"), ("T2 Landing", "../../t4_t2_landing.html")],
        ext_links=[],
    ),
    dict(
        id="T4-T2-L3",
        pillar="t2",
        logo="T2",
        layer="B",
        title="國度降臨",
        landing="../../t4_t2_landing.html",
        old_ch="../../cn/T4/chapters/chapter5.html",
        old_label="舊 ch5",
        extract="t2_ch5_extract.md",
        prev="T4-T2-L2.html",
        prev_label="← 上一課 L2",
        next="T4-T2-L4.html",
        next_label="下一課 L4 →",
        one="第二願：願你的國降臨——求神的掌權臨到我心、我家、我城。",
        goal="能用走位表達「國度臨到」，並分辨國度張力（已然／未然）淺層。",
        scripture="「願你的國降臨。」（太 6:10）｜「國度……全是你的。」（太 6:13）",
        cue="願你的國降臨——神掌權，我降服。",
        link_a="接尊名；可與結尾「國度權柄榮耀」呼應，但本課焦點＝第二願。",
        steps=[
            ("1", "進入國度位置／向前一步", "臨到", "走位"),
            ("2", "兩手指作王冠形（可簡化）", "王權", "動作"),
            ("3", "口說：願你的國降臨", "宣言", "禱文"),
            ("4", "雙手打開：求臨到家庭／教會／社區", "擴展", "代求"),
            ("5", "安靜：哪裡我還自己作王？", "降服", "反省"),
        ],
        quotes=[
            (
                "因爲國度、權柄、榮耀，全是你的……國度：上帝掌管一切（詩 103:19）。七大祈求的憑據，是神真有國度。",
                "舊 ch5｜國度／頌讚",
            ),
            ("願望信徒選擇順從神——國度先臨到「我」。", "舊 ch5｜應用精神"),
        ],
        thumbs=[
            ("國度圖", "../../images/t4/t2/lesson/441e0085-ffb7-4946-a53f-3b25739e620c.jpg"),
            ("走位參考", "../../images/t4/t2/legacy/image010.jpg"),
        ],
        truths=["國度是神的掌權，不是我的地盤擴張。", "已然／未然張力留給進階。", "兒童：國王來了，我們歡迎。"],
        quiz=["第二願？　願你的國降臨", "王冠手勢意義？　神掌權", "反省一句？　哪裡我還自己作王"],
        child_one="我們歡迎天父作我們的好國王。",
        child_do=["向前一步說「願你的國降臨」。", "畫一頂小皇冠寫「天父」。"],
        advance=["國度張力：已降臨／將完全。", "勿把國度＝某政黨。"],
        pastor="政治動員話術勿進主課。",
        teacher=["時間：5′尊名複習 · 15′國度動作 · 10′代求 · 10′互教 · 5′禱", "道具：位置標記", "陷阱：勿恐嚇「你不在國度裡」。"],
        c_links=[("C 工具箱", "../radiant/t4_index.html")],
        ext_links=[],
    ),
    dict(
        id="T4-T2-L4",
        pillar="t2",
        logo="T2",
        layer="B",
        title="旨意成就",
        landing="../../t4_t2_landing.html",
        old_ch="../../cn/T4/chapters/chapter5.html",
        old_label="舊 ch5",
        extract="t2_ch5_extract.md",
        prev="T4-T2-L3.html",
        prev_label="← 上一課 L3",
        next="../../t4_t2_landing.html",
        next_label="回 T2 課表（L5+ 產線中）→",
        one="第三願：願你的旨意行在地上，如同行在天上——學習順服勝過自我主張。",
        goal="能說出「認知旨意」優先順服；辨旨途徑有界，不搞占卜式指引。",
        scripture="「願你的旨意行在地上，如同行在天上。」（太 6:10）｜「惟獨遵行我天父旨意的人才能進去。」（太 7:21）",
        cue="願你的旨意成就——先順服已知的話。",
        link_a="三願收束：尊名→國度→旨意；接著才進入「求」。",
        steps=[
            ("1", "兩掌手心向上於腹前（如承載聖經／旨意）", "領受", "動作"),
            ("2", "口說：願你的旨意行在地上如同行在天上", "宣言", "禱文"),
            ("3", "對照：主權／認知／寬容旨意（只點名）", "分辨", "淺教"),
            ("4", "本週一句：有否順服已知的認知旨意？", "檢核", "應用"),
            ("5", "指向下課「日用飲食」：先求神的國與義", "銜接", "馬太6:33"),
        ],
        quotes=[
            (
                "兩掌手心向上於肚腹處平放……願你的旨意行在地上，如同行在天上。神的旨意：主權旨意／認知旨意／寬容旨意。願望信徒選擇順從神的認知旨意，由你我做起。",
                "舊 ch5｜旨意",
            ),
            ("馬太 7:21：惟獨遵行我天父旨意的人才能進去——不是只會稱呼「主啊」。", "舊 ch5｜經文"),
        ],
        thumbs=[
            ("旨意圖", "../../images/t4/t2/lesson/d2ae55d6-1035-4064-ac6c-06ab82d3a322.jpg"),
            ("legacy", "../../images/t4/t2/legacy/image015.jpg"),
        ],
        truths=["先順服聖經已清楚的旨意。", "三分類只點名，細辯進 advance。", "辨旨有界：不搞抽籤式迷信。"],
        quiz=["第三願？　願旨意行在地上如在天上", "優先順服？　認知旨意", "太7:21提醒？　遵行不只稱呼"],
        child_one="我們聽天父的話，像在天上那樣聽話。",
        child_do=["雙手捧「聖經」姿說第三願。", "說一件本週要聽話的事。"],
        advance=["三旨意定義進牧者／進階。", "職業抉擇案例有界討論。"],
        pastor="勿用「神的旨意」操控人；敏感抉擇轉介牧者。",
        teacher=["時間：5′國度 · 15′旨意動作 · 10′檢核 · 10′互教 · 5′禱", "道具：聖經或空本", "陷阱：勿變成宿命論。"],
        c_links=[("C 工具箱", "../radiant/t4_index.html")],
        ext_links=[],
    ),
]


T3 = [
    dict(
        id="T4-T3-L2", pillar="t3", logo="T3", layer="B", title="我信上帝（父）",
        landing="../../t4_t3_landing.html", old_ch="../../cn/T4/chapters/chapter9.html", old_label="舊 ch9",
        extract="t3_ch9_extract.md", prev="T4-T3-L1.html", prev_label="← 上一課 L1",
        next="T4-T3-L3.html", next_label="下一課 L3 →",
        one="信經第一句：我信上帝，全能的父，創造天地的主。",
        goal="能做出「我信父／創造」動作節點，並用一句話說創造與護理。",
        scripture="「我信上帝，全能的父，創造天地的主。」｜創 1:1",
        cue="我信父——創造天地的主。",
        link_a="接 T3-L1 全劇；本課特寫「父＋創造」節點。",
        steps=[
            ("1", "手勢向上：呼喊「我信」", "認信", "開場"),
            ("2", "雙手打開如托住天地", "創造", "全能父"),
            ("3", "按胸：祂也護理我", "護理", "個人"),
            ("4", "口說信經首句", "背誦", "統一"),
            ("5", "指向下課：道成肉身線", "銜接", "基督"),
        ],
        quotes=[
            ("使徒信經是崇拜中的統一認信、教導中的信仰大綱、辨別異端的試金石。", "舊 ch9｜目的"),
            ("三位一體是一神的概念；本課先穩「父＋創造」，三一細圖→C／牧者。", "舊 ch9｜護欄"),
        ],
        thumbs=[("信經圖", "../../images/t4/t3/lesson/0e960a71-bc62-446e-aebb-f49b7f6dfcbf.jpg")],
        truths=["先認創造主，再談救贖主。", "異端圖不進 standard。", "兒童：天父造世界。"],
        quiz=["首句？　我信上帝全能的父創造天地的主", "本課焦點？　父與創造", "三一細講去哪？　C／牧者"],
        child_one="天父造了天和地，也顧念我。",
        child_do=["雙手打開說「天父造世界」。", "畫太陽月亮與自己。"],
        advance=["三一異端對照→C【牧】。", "自然神論差異一句。"],
        pastor="異端圖僅牧者區；主課不點名攻訐。",
        teacher=["時間：5′全劇 · 15′父／創造 · 10′背誦 · 10′互教 · 5′禱", "道具：信經卡", "陷阱：勿灌系統神學全書。"],
        c_links=[("C 工具箱", "../radiant/t4_index.html")], ext_links=[],
    ),
    dict(
        id="T4-T3-L3", pillar="t3", logo="T3", layer="B", title="降生到十架",
        landing="../../t4_t3_landing.html", old_ch="../../cn/T4/chapters/chapter9.html", old_label="舊 ch9",
        extract="t3_ch9_extract.md", prev="T4-T3-L2.html", prev_label="← 上一課 L2",
        next="T4-T3-L4.html", next_label="下一課 L4 →",
        one="主軸＝道成肉身→十架節點（不是灌整本福音書）。",
        goal="能用短時間線：降生→受苦→釘十架，連上「我信耶穌基督」。",
        scripture="「我信我主耶穌基督……因聖靈感孕，由童貞女馬利亞所生……在本丟彼拉多手下受難，被釘於十字架，受死，埋葬。」",
        cue="降生到十架——祂為我來、為我死。",
        link_a="信經基督段前半；生平細目不灌滿。",
        steps=[
            ("1", "搖籃／降生手勢", "道成肉身", "降生"),
            ("2", "向前走：在地生活（簡）", "真實人性", "節點"),
            ("3", "比十字：受難釘死", "十架", "核心"),
            ("4", "雙手放下：埋葬", "死透", "真實"),
            ("5", "指向下課：復活", "盼望", "銜接"),
        ],
        quotes=[
            ("基本動作把信經變成可走位的地圖；本課只走「降生到十架」一段。", "舊 ch9｜基本動作精神"),
            ("勿把本課變成四福音精讀——那是進深／C。", "綱目易過載護欄"),
        ],
        thumbs=[("基督段", "../../images/t4/t3/legacy/image010.jpg")],
        truths=["焦點是節點不是百科。", "十架不可勵志空殼化。", "兒童：聖誕到十架一條線。"],
        quiz=["本課主軸？　道成肉身到十架", "下節？　復活升天再來", "勿做什麼？　灌全生平"],
        child_one="耶穌為我們生下來，也为我们上十字架。",
        child_do=["比小十字。", "說：耶穌愛我。"],
        advance=["賽53／基督論→C。", "時間線道具可加。"],
        pastor="兒童班不細述酷刑。",
        teacher=["時間：5′父 · 20′時間線 · 10′互教 · 5′禱", "道具：簡易時間線紙", "陷阱：勿變歷史課堆砌。"],
        c_links=[("C 工具箱", "../radiant/t4_index.html")], ext_links=[],
    ),
    dict(
        id="T4-T3-L4", pillar="t3", logo="T3", layer="B", title="復活升天再來",
        landing="../../t4_t3_landing.html", old_ch="../../cn/T4/chapters/chapter9.html", old_label="舊 ch9",
        extract="t3_ch9_extract.md", prev="T4-T3-L3.html", prev_label="← 上一課 L3",
        next="../../t4_t3_landing.html", next_label="回 T3 課表（L5+ 產線中）→",
        one="三動作段：第三天復活、升天、將來再來審判。",
        goal="能做出復活／升天／再來三段，兒童班不恐嚇。",
        scripture="「第三天從死人中復活；升天，坐在全能父上帝的右邊；將來必從那裏降臨，審判活人死人。」",
        cue="復活・升天・再來——活的主。",
        link_a="基督段後半；審判張力標牧者／兒童攔截。",
        steps=[
            ("1", "雙手升起：復活", "得勝", "第三天"),
            ("2", "指天：升天坐右邊", "尊榮", "升天"),
            ("3", "雙手向前：再來", "盼望", "降臨"),
            ("4", "安靜：審判是公義的盼望（成人）", "張力", "淺"),
            ("5", "指向聖靈段（L5）", "銜接", "我信聖靈"),
        ],
        quotes=[
            ("為什麼要讀使徒信經？它把創造、基督、聖靈、教會、赦罪、復活、永生串成可教之路。", "舊 ch9｜意義"),
            ("兒童班用「耶穌活了」語言；勿用恐嚇取得順服。", "綱目護欄"),
        ],
        thumbs=[("復活段", "../../images/t4/t3/lesson/16dc7461-8155-4e57-9b9e-8bcfc6e68b0e.jpg")],
        truths=["復活是歷史與盼望。", "再來帶盼望多於恐嚇。", "審判細節進 advance。"],
        quiz=["三動作？　復活升天再來", "兒童焦點？　耶穌活了", "下段？　聖靈"],
        child_one="耶穌活了！有一天祂還要再來。",
        child_do=["舉手說「耶穌活了」。", "畫空墳墓與太陽。"],
        advance=["審判張力【牧】。", "末世異端→C。"],
        pastor="勿恐嚇兒童；成人班可溫柔談公義。",
        teacher=["時間：5′十架 · 15′三段 · 10′互教 · 5′盼望禱", "道具：空墳墓圖", "陷阱：勿末世時間表辯論。"],
        c_links=[("C 工具箱", "../radiant/t4_index.html")], ext_links=[],
    ),
]

T4 = [
    dict(
        id="T4-T4-L2", pillar="t4", logo="T4", layer="B", title="真理帶子",
        landing="../../t4_t4_landing.html", old_ch="../../cn/T4/chapters/chapter13.html", old_label="舊 ch13",
        extract="t4_ch13_extract.md", prev="T4-T4-L1.html", prev_label="← 上一課 L1",
        next="T4-T4-L3.html", next_label="下一課 L3 →",
        one="束腰＝真理：先用神的真實把生命綁穩。",
        goal="能做出「束帶子」動作，並檢核本週一句謊言／自我欺騙。",
        scripture="「所以要站穩了，用真理當作帶子束腰。」（弗 6:14）",
        cue="真理帶子——說實話、站在真實裡。",
        link_a="接 L1 穿戴總覽；第一件裝備。",
        steps=[
            ("1", "雙手在腰際作束帶", "束腰", "動作"),
            ("2", "口說：用真理當作帶子", "宣言", "經文"),
            ("3", "對照：謊言讓人鬆散跌倒", "對比", "應用"),
            ("4", "本週檢核：我在哪裡不說實話？", "悔改", "生活"),
            ("5", "指向護心鏡", "銜接", "下一件"),
        ],
        quotes=[
            ("弗 6:10-18 是軍裝脊骨：先在主裡剛強，再穿戴全副軍裝。", "舊 ch13｜經文"),
            ("每件裝備先做、再說、再懂——避免只聽理論卻穿不上。", "舊 ch13｜教學節奏"),
        ],
        thumbs=[("軍裝圖", "../../images/t4/t4/lesson/1f3afc77-ef50-4168-b28a-75c6016a613a.jpg")],
        truths=["真理是神的真實，不是「我的感覺」。", "兒童：說實話。", "爭戰焦點靠主站穩。"],
        quiz=["帶子代表？　真理", "經文？　弗6:14", "本週檢核？　謊言／不誠實"],
        child_one="我們把「說實話」當作帶子綁好。",
        child_do=["作束腰動作。", "說一句真話感謝。"],
        advance=["真理是什麼：命題／位格基督。", "媒體謊言辨識。"],
        pastor="反獵巫：勿把情緒問題一律當鬼附。",
        teacher=["時間：5′總覽 · 15′帶子 · 10′檢核 · 10′互教 · 5′禱", "道具：布帶或手勢", "陷阱：勿羞辱說謊者。"],
        c_links=[("C 工具箱", "../radiant/t4_index.html")], ext_links=[],
    ),
    dict(
        id="T4-T4-L3", pillar="t4", logo="T4", layer="B", title="公義護心鏡",
        landing="../../t4_t4_landing.html", old_ch="../../cn/T4/chapters/chapter13.html", old_label="舊 ch13",
        extract="t4_ch13_extract.md", prev="T4-T4-L2.html", prev_label="← 上一課 L2",
        next="T4-T4-L4.html", next_label="下一課 L4 →",
        one="護心鏡＝公義：心被基督的義保護，也活出正直。",
        goal="能區分「稱義」與「生活義」淺層，做出護心動作。",
        scripture="「用公義當作護心鏡遮胸。」（弗 6:14）",
        cue="公義護心——心歸耶穌，行得正直。",
        link_a="第二件裝備；良心案例進教師附錄。",
        steps=[
            ("1", "雙手護胸如鏡甲", "護心", "動作"),
            ("2", "口說：公義遮胸", "宣言", "經文"),
            ("3", "先：因信稱義（祂的義）", "稱義", "福音"),
            ("4", "再：生活選擇正直", "成聖淺", "應用"),
            ("5", "指向福音鞋", "銜接", "下一步"),
        ],
        quotes=[
            ("穿戴是操練：把盔甲變成生活習慣，而不是一次性表演。", "舊頁精神｜應用"),
            ("爭戰真實，但焦點不是獵巫，而是靠主站穩。", "綱目護欄"),
        ],
        thumbs=[("護心", "../../images/t4/t4/lesson/27299743-2126-48d5-a5f2-3d1607c8db9a.jpg")],
        truths=["先披上基督的義。", "生活義是果不是根。", "兒童：保護小心心。"],
        quiz=["護心鏡？　公義", "先稱義還是先表現？　先稱義", "下件？　福音鞋"],
        child_one="耶穌保護我們的心，我們也選擇做好的事。",
        child_do=["雙手護胸。", "說一件想做的好事。"],
        advance=["稱義與成聖張力。", "良心敏感個案轉介。"],
        pastor="良心苛責／羞辱轉介牧養。",
        teacher=["時間：5′帶子 · 15′護心 · 10′案例 · 10′互教 · 5′禱", "道具：紙胸甲", "陷阱：勿變道德主義。"],
        c_links=[("C 工具箱", "../radiant/t4_index.html")], ext_links=[],
    ),
    dict(
        id="T4-T4-L4", pillar="t4", logo="T4", layer="B", title="平安福音鞋",
        landing="../../t4_t4_landing.html", old_ch="../../cn/T4/chapters/chapter13.html", old_label="舊 ch13",
        extract="t4_ch13_extract.md", prev="T4-T4-L3.html", prev_label="← 上一課 L3",
        next="../../t4_t4_landing.html", next_label="回 T4 課表（L5+ 產線中）→",
        one="腳穿平安福音：隨時準備走出去分享和平。",
        goal="能做出穿鞋動作，並訂本週「一步」分享或和好行動。",
        scripture="「又用平安的福音當作預備走路的鞋穿在腳上。」（弗 6:15）",
        cue="平安福音鞋——走出去，把和平帶給人。",
        link_a="第三件；宣教步伐＝本週一步即可。",
        steps=[
            ("1", "踏步／穿鞋姿", "預備", "動作"),
            ("2", "口說：平安的福音", "宣言", "經文"),
            ("3", "指向門外：我願走一步", "差遣", "應用"),
            ("4", "本週承諾：一人／一句／一個和好", "具體", "作業"),
            ("5", "指向盾牌（下批）", "銜接", "L5"),
        ],
        quotes=[
            ("靠主站穩，以真理帶子束腰，活出福音的平安。", "綱目／舊頁精神"),
            ("本週一步勝過空談大使命。", "教師應用"),
        ],
        thumbs=[("鞋／步伐", "../../images/t4/t4/lesson/33ab4861-d0a3-4805-96fb-149fb5f85ecc.jpg")],
        truths=["福音是平安不是好勝。", "先穿好再走。", "兒童：穿鞋去分享愛。"],
        quiz=["鞋代表？　平安福音", "本週作業？　一步具體行動", "下件？　信心盾牌"],
        child_one="我們穿好鞋，把耶穌的愛帶給朋友。",
        child_do=["踏三步說「平安」。", "想一位要關心的人。"],
        advance=["宣教步伐與本地鄰舍。", "勿變推銷。"],
        pastor="焦慮／社交恐懼者給小步選項。",
        teacher=["時間：5′護心 · 15′鞋 · 10′訂一步 · 10′互教 · 5′差遣", "道具：紙鞋或脚印", "陷阱：勿比較誰走得遠。"],
        c_links=[("C 工具箱", "../radiant/t4_index.html")], ext_links=[],
    ),
]


def patch_t2_l1_svg() -> None:
    path = OUT / "T4-T2-L1.html"
    if not path.exists():
        return
    text = path.read_text(encoding="utf-8")
    marker = '<div class="media-slot">互動 SVG 全劇動畫'
    svg = """
    <section class="card stack" id="t2-svg-coach">
      <strong>✋ 簡易走位示意（波3 穿插・可後加厚）</strong>
      <p style="margin:0;font-size:13px;color:#64748b;">四位置：父 → 尊名 → 國度／旨意 → 求／頌讚。點下方按鈕切換高亮。</p>
      <svg viewBox="0 0 640 220" style="width:100%;max-width:640px;height:auto;background:#f8fafc;border-radius:12px;border:1px solid #e2e8f0;">
        <rect id="p0" x="20" y="40" width="130" height="120" rx="14" fill="#dbeafe" stroke="#1d4ed8" stroke-width="3"/>
        <text x="85" y="105" text-anchor="middle" font-size="14" font-weight="800">1 天上的父</text>
        <rect id="p1" x="170" y="40" width="130" height="120" rx="14" fill="#ecfdf5" stroke="#94a3b8" stroke-width="2"/>
        <text x="235" y="105" text-anchor="middle" font-size="14" font-weight="800">2 尊名為聖</text>
        <rect id="p2" x="320" y="40" width="130" height="120" rx="14" fill="#fef3c7" stroke="#94a3b8" stroke-width="2"/>
        <text x="385" y="100" text-anchor="middle" font-size="13" font-weight="800">3 國度／旨意</text>
        <rect id="p3" x="470" y="40" width="150" height="120" rx="14" fill="#fae8ff" stroke="#94a3b8" stroke-width="2"/>
        <text x="545" y="100" text-anchor="middle" font-size="13" font-weight="800">4 求＋頌讚</text>
        <path d="M150 100 H170 M300 100 H320 M450 100 H470" stroke="#64748b" stroke-width="3" marker-end="url(#arr)"/>
        <defs><marker id="arr" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto"><path d="M0,0 L6,3 L0,6 Z" fill="#64748b"/></marker></defs>
      </svg>
      <div style="display:flex;flex-wrap:wrap;gap:6px;margin-top:8px;">
        <button type="button" class="btn btn-primary" onclick="t2Pos(0)">1 父</button>
        <button type="button" class="btn" onclick="t2Pos(1)">2 尊名</button>
        <button type="button" class="btn" onclick="t2Pos(2)">3 國度／旨意</button>
        <button type="button" class="btn" onclick="t2Pos(3)">4 求／頌讚</button>
      </div>
      <p id="t2-pos-cap" style="font-size:13.5px;font-weight:700;">第 1 位：一手按胸（我們）＋指天＋雙手向天（父）。</p>
    </section>
    <script>
      const T2CAPS=["第 1 位：一手按胸（我們）＋指天＋雙手向天（父）。","第 2 位：合掌再分開——願人都尊你的名為聖。","第 3 位：國度降臨／旨意成就——神掌權，我順服。","第 4 區：日用、赦免、試探、頌讚——把求帶來，把榮耀歸給祂。"];
      const T2COLORS=["#dbeafe","#ecfdf5","#fef3c7","#fae8ff"];
      function t2Pos(i){
        for(let k=0;k<4;k++){
          const el=document.getElementById("p"+k);
          el.setAttribute("stroke", k===i ? "#047857" : "#94a3b8");
          el.setAttribute("stroke-width", k===i ? "4" : "2");
          el.setAttribute("fill", T2COLORS[k]);
        }
        document.getElementById("t2-pos-cap").textContent=T2CAPS[i];
      }
    </script>
"""
    if "t2-svg-coach" in text:
        print("T2-L1 SVG already present")
        return
    if marker in text:
        text = text.replace(marker, svg + "\n    <!-- " + marker.lstrip("<"), 1)
        # cleanup broken comment - simpler replace whole media-slot div
    # robust: replace media-slot block
    import re

    text2, n = re.subn(
        r'<div class="media-slot">互動 SVG 全劇動畫[\s\S]*?</div>',
        svg,
        text,
        count=1,
    )
    if n:
        path.write_text(text2, encoding="utf-8")
        print("patched T4-T2-L1.svg coach")
    else:
        # insert before footer-nav
        if "t2-svg-coach" not in text and '<div class="footer-nav">' in text:
            path.write_text(text.replace('<div class="footer-nav">', svg + '\n    <div class="footer-nav">', 1), encoding="utf-8")
            print("patched T4-T2-L1 via footer-nav")
        else:
            print("WARN: could not patch T2-L1 SVG")


def main() -> None:
    for cfg in T1 + T2 + T3 + T4:
        path = OUT / f"{cfg['id']}.html"
        path.write_text(render_page(cfg), encoding="utf-8")
        print("wrote", path.relative_to(ROOT))
    # T2-L1 SVG patched manually in repo if placeholder remains
    if "t2-svg-coach" not in (OUT / "T4-T2-L1.html").read_text(encoding="utf-8"):
        patch_t2_l1_svg()
    else:
        print("T2-L1 SVG coach OK")


if __name__ == "__main__":
    main()
