# -*- coding: utf-8 -*-
"""金級科頁共用函式庫：HTML 片段、SVG 圖、頁面骨架。

由 scripts/build_disc_gold.py 呼叫；每科內容寫在 scripts/gold/pages/*.py。
"""
import csv
import html
import json
import math
import pathlib
import urllib.parse

HERE = pathlib.Path(__file__).resolve().parent
PH = HERE.parents[1]
HM = PH.parent
INVENTORY = HM / "docs" / "audit_v1" / "HYMNS_INVENTORY.csv"

VERIFIED_DATE = "2026-11-26"

DOORS = {
    "INTRO": dict(zh="導論", c="#b7791f", dark="#7a4f10", acc="#d97706", soft="#fdf1d8", ink="#7a4f10", dot="#fbbf24", en="#fde68a", anchor="intro"),
    "MUSIC": dict(zh="音樂", c="#be3a5a", dark="#8f2a44", acc="#e11d48", soft="#fde8ee", ink="#8f2a44", dot="#fb7185", en="#fecdd3", anchor="A"),
    "TEXT": dict(zh="文字", c="#2f7a5b", dark="#1f5a43", acc="#0d9488", soft="#dff5ea", ink="#1f5a43", dot="#34d399", en="#a7f3d0", anchor="B"),
    "THEO": dict(zh="信仰", c="#3b4ba8", dark="#27327a", acc="#7c3aed", soft="#e8ebff", ink="#27327a", dot="#818cf8", en="#ddd6fe", anchor="C"),
    "WORSHIP": dict(zh="教會", c="#c2562d", dark="#8f3d1f", acc="#ea580c", soft="#ffe9df", ink="#8f3d1f", dot="#fb923c", en="#fed7aa", anchor="D"),
    "LIFE": dict(zh="人生", c="#1d8a99", dark="#14636d", acc="#0891b2", soft="#dcf6f9", ink="#14636d", dot="#22d3ee", en="#a5f3fc", anchor="E"),
    "SYNTH": dict(zh="綜合", c="#6b3fa0", dark="#4a2a72", acc="#be185d", soft="#efe6fb", ink="#4a2a72", dot="#c084fc", en="#e9d5ff", anchor="F"),
}
DOOR_ORDER = ["INTRO", "MUSIC", "TEXT", "THEO", "WORSHIP", "LIFE", "SYNTH"]

SEC_COLORS = ["#c2410c", "#3b4ba8", "#0e7490", "#be185d", "#6d28d9", "#15803d"]
SEC_TITLES = [
    ("這科是什麼", "這科到底在學什麼？"),
    ("核心概念圖", "它長什麼樣子？"),
    ("子題地圖", "裡面有哪些路可走？"),
    ("實例拆解", "哪一首詩怎麼唱出來？"),
    ("學術註", "憑什麼這樣說？去哪查？"),
    ("練習與回流", "我現在能做一件什麼事？"),
]

PALETTE = [
    ("#cffafe", "#0e7490", "#155e75"),
    ("#ede9fe", "#6d28d9", "#4c1d95"),
    ("#ffe4e6", "#be123c", "#9f1239"),
    ("#d1fae5", "#047857", "#065f46"),
    ("#fef3c7", "#b45309", "#78350f"),
    ("#fce7f3", "#be185d", "#831843"),
]

_inv_cache = {}


def inventory():
    if not _inv_cache:
        with open(INVENTORY, encoding="utf-8-sig", newline="") as f:
            for row in csv.DictReader(f):
                _inv_cache[row["id"]] = row
    return _inv_cache


def esc(s):
    return html.escape(str(s), quote=True)


def href_attr(url):
    return html.escape(url, quote=True)


def bg_url(search, version="CUV"):
    return "https://www.biblegateway.com/passage/?search=%s&version=%s" % (
        urllib.parse.quote_plus(search), version)


def lk(kind, label, url, internal=False):
    if internal:
        return '<a href="%s">%s</a>' % (href_attr(url), label)
    return '<a class="lk %s" href="%s" target="_blank" rel="noopener">%s</a>' % (kind, href_attr(url), label)


def bib(label, search):
    return lk("bib", label, bg_url(search))


def en(label, url):
    return lk("en", label, url)


def zh(label, url):
    return lk("zh", label, url)


def web(label, url):
    return lk("web", label, url)


def med(label, url):
    return lk("med", label, url)


def yt_url(vid):
    return "https://www.youtube.com/watch?v=" + vid


def yt_btn(vid):
    return '<button class="vbtn" type="button" data-yt="%s">▶ 在頁內播放</button>' % vid


def ev(level, text=None):
    names = {1: "可核對", 2: "詮釋", 3: "待查證"}
    return '<span class="ev l%d">%s</span>' % (level, text or names[level])


def evc(level, links, text=None):
    return ev(level, text) + "<br>" + "\n".join(links)


def pending(text="待核"):
    return '<span class="pending">%s</span>' % text


def table(headers, rows, cls=""):
    th = "".join("<th>%s</th>" % h for h in headers)
    body = "\n".join("<tr>%s</tr>" % "".join("<td>%s</td>" % c for c in r) for r in rows)
    return '<div class="tablewrap"><table%s><thead><tr>%s</tr></thead><tbody>\n%s\n</tbody></table></div>' % (
        (' class="%s"' % cls) if cls else "", th, body)


def callout(label, text, kind=""):
    return '<div class="callout%s"><b>%s</b>%s</div>' % ((" " + kind) if kind else "", label, text)


def flow(steps, color="#be185d"):
    out = ['<div class="flow" style="--a:%s">' % color]
    for i, (small, big) in enumerate(steps):
        out.append('  <div class="st c%d"><small>%s</small><b>%s</b></div>' % (i % 5 + 1, small, big))
    out.append("</div>")
    return "\n".join(out)


def cards(items):
    return '<div class="cards">\n%s\n</div>' % "\n".join(
        '<div class="card"><h4>%s</h4><p>%s</p></div>' % (h, p) for h, p in items)


def tree(root, branches):
    out = ['<div class="tree" aria-label="子題樹狀圖">', '  <div class="root">%s</div>' % root]
    for name, items in branches:
        out.append('  <div class="br"><b>%s</b>%s</div>' % (name, "".join("<span>%s</span>" % i for i in items)))
    out.append("</div>")
    return "\n".join(out)


def sub(title, body, open_=True, block_tag=None, sid=None):
    tag = '<span class="block-tag">%s</span>' % block_tag if block_tag else ""
    return '<details class="sub"%s%s>\n<summary>%s%s</summary>\n<div class="sub-in">\n%s\n</div>\n</details>' % (
        " open" if open_ else "", (' id="%s"' % sid) if sid else "", tag, title, body)


def figure(svg, caption):
    return '<figure class="diagram">\n%s\n<figcaption>%s</figcaption>\n</figure>' % (svg, caption)


def funnel(items):
    n = len(items)
    cols = ["#fde68a", "#fcd34d", "#fdba74", "#fda4af", "#d8b4fe", "#a5b4fc"]
    out = ['<div class="funnel">']
    for i, (a, b) in enumerate(items):
        w = 100 - i * (46 // max(n - 1, 1))
        out.append('<div class="fn" style="width:%d%%;background:%s"><b>%s</b> %s</div>' % (w, cols[i % len(cols)], a, b))
    out.append("</div>")
    return "\n".join(out)


def contrast(left_title, left_items, right_title, right_items, center, lc="#0d9488", rc="#c2562d"):
    li = "".join("<li>%s</li>" % i for i in left_items)
    ri = "".join("<li>%s</li>" % i for i in right_items)
    return (
        '<div class="contrast">'
        '<div class="side" style="--s:%s"><h5>%s</h5><ul>%s</ul></div>'
        '<div class="mid"><b>%s</b></div>'
        '<div class="side" style="--s:%s"><h5>%s</h5><ul>%s</ul></div>'
        "</div>" % (lc, left_title, li, center, rc, right_title, ri))


def _wrap_text(s, n):
    return [s[i:i + n] for i in range(0, len(s), n)]


def radial(did, title, desc, center, center_sub, nodes, color="#3b4ba8", w=640, h=300, edge_labels=None):
    """nodes: list of dict(label, sub, href, pal). 橢圓排列，最多 7 個。"""
    n = len(nodes)
    cx, cy = w / 2, h / 2
    rx, ry = w / 2 - 85, h / 2 - 50
    pos = []
    for i in range(n):
        ang = -math.pi / 2 + 2 * math.pi * i / n
        pos.append((cx + rx * math.cos(ang), cy + ry * math.sin(ang)))
    out = ['<svg viewBox="0 0 %d %d" role="img" aria-labelledby="%sT %sD" width="%d">' % (w, h, did, did, w),
           '<title id="%sT">%s</title><desc id="%sD">%s</desc>' % (did, esc(title), did, esc(desc))]
    out.append('<g stroke="%s" stroke-width="2" opacity=".55">' % color)
    for (x, y) in pos:
        out.append('<line x1="%.0f" y1="%.0f" x2="%.0f" y2="%.0f"/>' % (cx, cy, x, y))
    out.append("</g>")
    out.append('<g text-anchor="middle" font-weight="700">')
    for i, nd in enumerate(nodes):
        x, y = pos[i]
        fill, stroke, tc = PALETTE[nd.get("pal", i) % len(PALETTE)]
        inner = (
            '<rect x="%.0f" y="%.0f" width="150" height="52" rx="12" fill="%s" stroke="%s" stroke-width="2"/>'
            '<text x="%.0f" y="%.0f" font-size="14" fill="%s">%s</text>'
            '<text x="%.0f" y="%.0f" font-size="11" fill="%s" font-weight="400">%s</text>'
            % (x - 75, y - 26, fill, stroke, x, y - 4, tc, esc(nd["label"]), x, y + 14, tc, esc(nd.get("sub", ""))))
        if nd.get("href"):
            inner = '<a href="%s">%s</a>' % (href_attr(nd["href"]), inner)
        out.append(inner)
    out.append("</g>")
    out.append(
        '<g text-anchor="middle"><rect x="%.0f" y="%.0f" width="170" height="78" rx="16" fill="%s" stroke="%s" stroke-width="3"/>'
        '<text x="%.0f" y="%.0f" font-size="18" font-weight="800" fill="#fff">%s</text>'
        '<text x="%.0f" y="%.0f" font-size="12" fill="#fff" opacity=".92">%s</text></g>'
        % (cx - 85, cy - 39, color, color, cx, cy - 4, esc(center), cx, cy + 18, esc(center_sub))
    )
    out.append("</svg>")
    return "\n".join(out)


PRISMS = [
    ("01", "聖經", "prism_01_scripture.html", 0),
    ("02", "神學", "prism_02_theology.html", 0),
    ("03", "文本", "prism_03_text.html", 0),
    ("04", "音樂", "prism_04_music.html", 1),
    ("05", "曲調", "prism_05_tune.html", 1),
    ("06", "詞與曲", "prism_06_text_tune.html", 1),
    ("07", "歷史", "prism_07_history.html", 2),
    ("08", "禮儀", "prism_08_liturgy.html", 2),
    ("09", "教會", "prism_09_church.html", 2),
    ("10", "宣教", "prism_10_mission.html", 2),
    ("11", "翻譯", "prism_11_translation.html", 2),
    ("12", "牧養", "prism_12_pastoral.html", 3),
    ("13", "教育", "prism_13_learning.html", 3),
    ("14", "公共信仰", "prism_14_public.html", 3),
    ("15", "創作", "prism_15_making.html", 3),
]
PRISM_GROUPS = [("讀懂", "#0e7490"), ("唱懂", "#be3a5a"), ("放進時空", "#c2562d"), ("帶人用", "#6d28d9")]


def wheel15(did="d2w", highlight=(), center=("一首歌", "十五種看法")):
    w = h = 480
    cx = cy = 240
    R = 180
    out = ['<svg viewBox="0 0 %d %d" role="img" aria-labelledby="%sT %sD" width="440">' % (w, h, did, did),
           '<title id="%sT">十五種看法輪盤</title>' % did,
           '<desc id="%sD">中間一首歌，外圈十五種看法，四種顏色分成讀懂、唱懂、放進時空、帶人用四組，每個圓都可點進去。</desc>' % did]
    pts = []
    for i in range(15):
        ang = -math.pi / 2 + 2 * math.pi * i / 15
        pts.append((cx + R * math.cos(ang), cy + R * math.sin(ang)))
    out.append('<g stroke="#c4b5fd" stroke-width="1.6">')
    for x, y in pts:
        out.append('<line x1="%d" y1="%d" x2="%.0f" y2="%.0f"/>' % (cx, cy, x, y))
    out.append("</g>")
    out.append('<g text-anchor="middle" font-weight="800">')
    for (num, name, fn, g), (x, y) in zip(PRISMS, pts):
        col = PRISM_GROUPS[g][1]
        stroke = ' stroke="#fbbf24" stroke-width="4"' if num in highlight else ""
        fs = 11 if len(name) > 3 else 13
        out.append(
            '<a href="../prisms/%s"><circle cx="%.0f" cy="%.0f" r="33" fill="%s"%s/>'
            '<text x="%.0f" y="%.0f" font-size="10" fill="#fff" font-weight="400">%s</text>'
            '<text x="%.0f" y="%.0f" font-size="%d" fill="#fff">%s</text></a>'
            % (fn, x, y, col, stroke, x, y - 6, num, x, y + 11, fs, name))
    out.append("</g>")
    out.append(
        '<g text-anchor="middle"><circle cx="%d" cy="%d" r="62" fill="#fff" stroke="#be185d" stroke-width="3.5"/>'
        '<text x="%d" y="%d" font-size="19" font-weight="800" fill="#be185d">%s</text>'
        '<text x="%d" y="%d" font-size="12" fill="#9d174d">%s</text></g>' % (cx, cy, cx, cy - 2, center[0], cx, cy + 18, center[1]))
    out.append("</svg>")
    return "\n".join(out)


def _midi(note):
    names = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}
    return 12 * (int(note[-1]) + 1) + names[note[0]]


def range_chart(did, rows, lo="G2", hi="G6", ticks=("C3", "C4", "C5", "C6"), title="", desc=""):
    """rows: list of (label, sub, low, high, color)."""
    lo_m, hi_m = _midi(lo), _midi(hi)
    left, right, w = 120, 24, 660
    scale = (w - left - right) / float(hi_m - lo_m)
    rh = 44
    h = 36 + rh * len(rows) + 40
    out = ['<svg viewBox="0 0 %d %d" role="img" aria-labelledby="%sT %sD" width="%d">' % (w, h, did, did, w),
           '<title id="%sT">%s</title><desc id="%sD">%s</desc>' % (did, esc(title), did, esc(desc))]
    for t in ticks:
        x = left + (_midi(t) - lo_m) * scale
        dash = ' stroke-dasharray="4 4"' if t == "C4" else ""
        col = "#be185d" if t == "C4" else "#c4b5fd"
        out.append('<line x1="%.0f" y1="22" x2="%.0f" y2="%d" stroke="%s" stroke-width="%s"%s/>' % (
            x, x, h - 30, col, 2 if t == "C4" else 1.2, dash))
        label = t + (" 中央C" if t == "C4" else "")
        out.append('<text x="%.0f" y="%d" font-size="12" font-weight="700" fill="%s" text-anchor="middle">%s</text>' % (
            x, h - 12, "#be185d" if t == "C4" else "#5b4fa3", label))
    for i, (lab, subt, lo_n, hi_n, col) in enumerate(rows):
        y = 34 + i * rh
        x1 = left + (_midi(lo_n) - lo_m) * scale
        x2 = left + (_midi(hi_n) - lo_m) * scale
        out.append('<text x="%d" y="%d" font-size="14" font-weight="800" fill="%s" text-anchor="end">%s</text>' % (left - 10, y + 17, col, esc(lab)))
        out.append('<text x="%d" y="%d" font-size="10.5" fill="#5b4fa3" text-anchor="end">%s</text>' % (left - 10, y + 31, esc(subt)))
        out.append('<rect x="%.0f" y="%d" width="%.0f" height="30" rx="8" fill="%s"/>' % (x1, y, x2 - x1, col))
        out.append('<text x="%.0f" y="%d" font-size="12.5" font-weight="700" fill="#fff" text-anchor="middle">%s–%s</text>' % (
            (x1 + x2) / 2, y + 20, lo_n, hi_n))
    out.append("</svg>")
    return "\n".join(out)


def hymn_card(title, en_title, hid, metas, vf_html, extra_links="", extra_note=""):
    row = inventory().get(hid)
    if row is None:
        raise KeyError("hymn_id not in inventory: " + hid)
    rel = "../../" + urllib.parse.quote(row["html_relpath"].replace("\\", "/"), safe="/")
    ms = "".join("<span>%s <b>%s</b></span>" % (a, b) for a, b in metas)
    return (
        '<div class="hymn">\n<div>\n<h3>%s <span class="en-s">%s</span></h3>\n<div class="meta">\n<span>站內編號 <b>%s</b></span>%s\n</div>\n'
        '<p style="margin:6px 0 0;font-size:13px">%s</p>%s\n</div>\n'
        '<div><a href="%s">打開本站詩頁（歌詞）→</a>%s</div>\n</div>'
        % (title, en_title, hid, ms, vf_html, extra_note, href_attr(rel), extra_links))


def vf(text):
    return '<span class="vf">✓ %s</span>' % text


def terms(items):
    return '<div class="terms">%s</div>' % "".join("<span>%s</span>" % i for i in items)


def next_cards(items):
    return '<div class="next">\n%s\n</div>' % "\n".join(
        '<a href="%s"><small>%s</small><b>%s</b>%s</a>' % (href_attr(h), s, b, t) for h, s, b, t in items)


def qa_block(items):
    return "\n".join('<details class="q"><summary>%s</summary><p>%s</p></details>' % (q, a) for q, a in items)


def exercise(letter, title_min, text, placeholder, extra=""):
    return sub(
        title_min,
        '<div class="ex"><p>%s</p>%s\n<textarea id="note%s" data-note="%s" placeholder="%s"></textarea>\n<span class="saved" id="saved%s"></span></div>'
        % (text, extra, letter, letter, esc(placeholder), letter))


def evidence_three(l1, l2, l3, flow_steps=None):
    pyr = ('<div class="pyr">\n<div class="p1">第一層 可核對：點開連結就能自己看到</div>\n'
           '<div class="p2">第二層 詮釋：本站教學推論，可以討論</div>\n<div class="p3">第三層 待查證：核實前不寫成定論</div>\n</div>')
    cs = cards([
        ('<span class="ev l1">第一層 可核對</span>', l1),
        ('<span class="ev l2">第二層 詮釋</span>', l2),
        ('<span class="ev l3">第三層 待查證</span>', l3),
    ])
    fl = flow(flow_steps or [("查證路徑 ①", "站內詩頁"), ("②", "維基（先看概覽）"), ("③", "經文原文（多版本）"), ("④", "原典、學術書、牧者")], "#6d28d9")
    return pyr + "\n" + cs + "\n" + fl


def res_list(items):
    """items: list of html strings (each already contains links & ev)."""
    return "<ul>\n%s\n</ul>" % "\n".join("<li>%s</li>" % i for i in items)


def resources(internal, external, media_items, files, players=True):
    media = res_list(media_items)
    media += '\n<div class="player" data-player></div>\n<p style="font-size:12.5px;color:#3b3470;margin:4px 0 0">若頁內播放顯示錯誤，請按「YouTube」連結在新分頁開啟。本機 file:// 開啟時，YouTube 有時不允許內嵌；上雲後多半正常。</p>'
    return (
        '<p>這裡是「深入研究的起點」。每條資料都標明狀態：<span class="ev l1">已開啟確認</span> 表示本站編輯者實際開過；'
        '<span class="ev l2">連結可開</span> 表示自動檢查網頁存在（內容未逐字核）；<span class="ev l3">用戶提供</span> 表示來自同工推薦、尚未核實。</p>\n'
        '<div class="res-grid">\n'
        '<div class="res r1"><h4>站內課件</h4>\n%s</div>\n'
        '<div class="res r2"><h4>站外資料與教學網站</h4>\n%s</div>\n'
        '<div class="res r3 wide"><h4>媒體（聽 · 看）</h4>\n%s</div>\n'
        '<div class="res r4 wide"><h4>可下載課件</h4>\n%s</div>\n</div>'
        % (res_list(internal), res_list(external), media, res_list(files)))


ADDER_HTML = """<details class="sub" id="adder">
<summary>＋ 我也想補一條資料（小白編輯入口，不用寫程式）</summary>
<div class="sub-in">
<p>找到好連結或好影片？填下面四格，頁面會馬上把它放進「你補的資料」清單（只存在你這部電腦）。要正式放進本科，按「複製資料卡」交給維護者。</p>
<div class="form-grid">
<div><label for="cType">放在哪一類</label>
<select id="cType"><option value="internal">站內課件</option><option value="external" selected>站外資料</option><option value="teach">教學網站</option><option value="media">媒體（影片／音樂）</option><option value="file">可下載課件</option></select></div>
<div><label for="cStatus">這條資料的狀態</label>
<select id="cStatus"><option value="用戶提供・待核" selected>用戶提供・待核</option><option value="已開啟確認">我已開啟確認</option><option value="AI草稿・待人審">AI 草稿・待人審</option></select></div>
<div class="full"><label for="cTitle">標題</label><input id="cTitle" type="text" placeholder="例：某某老師談這一科的講座"></div>
<div class="full"><label for="cUrl">網址（http 或 https 開頭）</label><input id="cUrl" type="url" placeholder="https://..."></div>
<div class="full"><label for="cNote">一句備註（選填）：這條資料為什麼值得看？</label><input id="cNote" type="text" placeholder="例：用歌曲對比說明"></div>
</div>
<button class="btn pink" id="cAdd" type="button">加入清單</button>
<span class="saved" id="cMsg"></span>
<h4 style="margin:12px 0 4px;color:#6d28d9">你補的資料（草稿，未審）</h4>
<ul class="custom-list" id="cList"></ul>
<p style="margin:6px 0">
<button class="btn" id="cCopyJson" type="button">複製資料卡（JSON，給維護者）</button>
<button class="btn" id="cCopyHtml" type="button">複製 HTML 片段</button>
<button class="btn" id="cClear" type="button">清空我補的</button></p>
<textarea class="out" id="cOut" readonly placeholder="按上面的「複製」後，內容也會出現在這裡，可手動全選複製。"></textarea>
<div class="callout"><b>要排版很自由的頁面？</b>用站內 <a href="../../../tools/html_editor.html">網頁編輯器</a>（所見即所得，可插圖片、YouTube、表格，需上網載入編輯元件），操作說明見 <a href="../../../help/edit-website-guide.html">編輯網站教學</a>。它適合寫「自由頁」；本科的六段資料卡則用上面的表單，才能保持格式一致、可被山脈搜尋到。</div>
</div>
</details>"""

PLAN_HTML = """<details class="sub">
<summary>將來還會加什麼互動？小白編輯怎樣一起做？</summary>
<div class="sub-in">
<div class="tablewrap"><table class="plan">
<thead><tr><th>形式</th><th>現在狀態</th><th>小白怎樣加</th></tr></thead>
<tbody>
<tr><td>筆記、自我檢核</td><td><span class="ev l1">已有</span></td><td>不用加，每科自動有</td></tr>
<tr><td>配對遊戲</td><td><span class="ev l1">已有</span></td><td>填「題目 ↔ 答案」成對資料，頁面自動變成遊戲</td></tr>
<tr><td>YouTube 影片</td><td><span class="ev l1">可貼連結／頁內播放</span></td><td>用 5.2「補一條資料」貼網址，審稿後上架；進階再加「看片問題」</td></tr>
<tr><td>看片後的問答</td><td><span class="ev l3">規劃</span></td><td>每段影片配 2 條問題，格式同「自我檢核」</td></tr>
<tr><td>聽辨題（聽曲調選答案）</td><td><span class="ev l3">規劃</span></td><td>貼音檔或影片時間點＋選項</td></tr>
<tr><td>互動小遊戲／測驗網頁</td><td><span class="ev l3">規劃</span></td><td>用 AI 工具做成單一 HTML 檔，放進科目的互動資料夾，本頁以框架嵌入（先審稿，再上架）</td></tr>
</tbody>
</table></div>
<div class="callout ok"><b>協作五步：</b>
① 找到好資料，用「補一條資料」填表 → ② 複製資料卡 → ③ 交給維護者（或交給 Cursor 助手）寫入本科資料檔 → ④ 審稿者親自點開連結，把「待核」改成「已核實」→ ⑤ 上架並標明審稿人與日期。<br>
守則：每條資料必須有連結和狀態；AI 草稿一律標「待人審」；教派分歧並列；敏感資料不放進來。</div>
</div>
</details>"""


EXTRA_CSS = """
  .funnel { display:flex; flex-direction:column; align-items:center; gap:4px; margin:10px 0; }
  .funnel .fn { padding:7px 14px; border-radius:10px; text-align:center; font-size:14px; color:#1e1b4b; }
  .funnel .fn b { color:#7c2d12; }
  .contrast { display:grid; grid-template-columns:1fr auto 1fr; gap:10px; align-items:stretch; margin:10px 0; }
  .contrast .side { border:2px solid var(--s); border-radius:12px; padding:8px 12px; background:#fff; }
  .contrast .side h5 { margin:0 0 4px; color:var(--s); font-size:1rem; }
  .contrast .side ul { margin:0; padding-left:1.1em; font-size:14px; }
  .contrast .mid { display:flex; align-items:center; justify-content:center; text-align:center; background:var(--door-soft); border-radius:12px; padding:8px 12px; color:var(--door-ink); }
  @media (max-width:620px) { .contrast { grid-template-columns:1fr; } }
  .mini-note { font-size:13px; color:#3b3470; }
"""


def door_css(d):
    return (
        "\n  :root { --door:%(c)s; --door-soft:%(soft)s; --door-ink:%(ink)s; }\n"
        "  .hero { background:linear-gradient(120deg,%(dark)s 0%%,%(c)s 45%%,%(acc)s 100%%); }\n"
        "  .hero .en { color:%(en)s; }\n"
        "  .hero .badge.state { color:#fff; }\n" % d)


def trail(door_key):
    out = ['<nav class="trail" aria-label="學聖詩 · 科目庫 七門">', '  <span class="brand"><a href="../learn_landing.html">學聖詩 · 科目庫</a></span>']
    for k in DOOR_ORDER:
        d = DOORS[k]
        here = ' class="here" aria-current="page"' if k == door_key else ""
        out.append('  <a href="../learn_landing.html#%s"%s style="--c:%s"><i></i>%s</a>' % (d["anchor"], here, d["dot"], d["zh"]))
    out.append("</nav>")
    return "\n".join(out)


def game_js(pairs, opts):
    return "  var PAIRS = %s;\n  var OPTS = %s;\n" % (
        json.dumps([{"q": q, "a": a} for q, a in pairs], ensure_ascii=False, indent=2),
        json.dumps(opts, ensure_ascii=False))


def opening(hook, w1, w2, w3, w4):
    def win(cls, head, body):
        return '<div class="win %s"><header>%s</header><div class="in">\n%s\n</div></div>' % (cls, head, body)
    return (
        '<section class="opening" id="open" aria-labelledby="openT">\n'
        '<h2 id="openT">開場一景</h2>\n'
        '<span class="sub">先唱、先聽、先讀、先想——你早就上過這一科的第一堂</span>\n'
        '<p class="hook">%s</p>\n<div class="win-grid">\n%s\n%s\n%s\n%s\n</div>\n'
        '<p class="zh-t" style="margin:10px 0 0;font-size:13px;color:#7c2d12">每一科開頭都會有這「四扇窗」：唱的、聽的、讀的、想的，讓你先感到「這跟我每週唱的有關」，再往下學。</p>\n</section>'
        % (hook, win("w1", "唱 ♪ 歌詞", w1), win("w2", "聽 ♫ 演唱與演奏", w2), win("w3", "讀 ✎ 經文或文字", w3), win("w4", "想 ❝ 名人怎麼說", w4)))


def section(idx, body, open_=True):
    ttl, q = SEC_TITLES[idx]
    return (
        '<details class="sec" id="s%d"%s>\n<summary><span class="tri">▶</span><span class="num">%d</span>'
        '<span><span class="ttl">%s</span><span class="q">%s</span></span><span class="hint"></span></summary>\n'
        '<div class="sec-body">\n%s\n</div>\n</details>' % (idx + 1, " open" if open_ else "", idx + 1, ttl, q, body))


def rail():
    out = ['<aside class="rail" aria-label="本頁六段">', "<h2>本頁六段</h2>"]
    for i, (ttl, _) in enumerate(SEC_TITLES):
        out.append('<a href="#s%d" data-s="s%d" style="--c:%s"><b>%d</b>%s</a>' % (i + 1, i + 1, SEC_COLORS[i], i + 1, ttl))
    out.append('<div class="progress"><i id="bar"></i></div>\n<small id="barText">已讀 0 / 6</small>\n</aside>')
    return "\n".join(out)


def render(P, css, js_tpl):
    d = DOORS[P["door"]]
    code = P["code"]
    badges = "\n".join('<span class="badge">%s</span>' % b for b in
                       [code, "%s · %s" % (d["zh"], P["type_label"]), P["lens_badge"], P["route_badge"]])
    badges += '\n<span class="badge state">金級・AI 起草・自動檢查通過・未經人審</span>'
    secs = "\n\n".join(section(i, P["s%d" % (i + 1)], open_=(i < 4)) for i in range(6))
    js = js_tpl.replace("__CODE__", code).replace("__GAME__", game_js(P["pairs"], P["opts"]))
    title = "%s %s %s · 一科六問 · 樂以載道" % (code, P["zh"], P["en"])
    foot = (
        '<p class="footnote">狀態說明：本頁為「一科六問」金級頁（%s %s）。內容由 AI 依站內資料與已開啟確認的公開網頁起草，'
        '已通過自動檢查（連結、經文、影片、結構），<b>尚未經牧者或老師人審</b>，不是定本、不是教會定論。'
        '規格見 <code>docs/KB_PDR_V1.md</code>；重新產生：<code>python scripts/build_disc_gold.py</code>。</p>' % (d["zh"], P["type_label"]))
    crumb = ""
    return """<!DOCTYPE html>
<html lang="zh-Hant">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>%(title)s</title>
<style>
%(css)s
%(extra)s
%(doorcss)s
</style>
</head>
<body data-b100-module="hymn_management" data-ph-code="%(code)s" data-ph-status="gold_auto">
<script src="../ph_module_bar.js?v=20261127b" data-root="../"></script>

%(trail)s

<div class="wrap">

<header class="hero">
<div class="badges">
%(badges)s
</div>
<h1>%(zh)s</h1>
<p class="en">%(en)s</p>
<p class="lead">%(lead)s</p>
</header>

<div class="tip" id="tip">
<span class="tri">▶</span>
<span><b>小提醒：</b>每個彩色大標題左邊的小三角 <b>▶</b>，就是「可以點開」；點開後變 <b>▼</b>，再點一下就收合。右邊的「點開看／點此收合」也一樣。</span>
<button type="button" id="tipClose">知道了</button>
</div>

%(opening)s

<div class="tools">
<button class="btn primary" id="expandAll" type="button">▼ 全部展開</button>
<button class="btn" id="collapseAll" type="button">▶ 全部收合</button>
<span class="tag-line">一科六問 · 約 15 分鐘讀完第 1–4 段</span>
</div>

<div class="layout">
%(rail)s

<main>

%(secs)s

%(foot)s
</main>
</div>
</div>

<script>
%(js)s
</script>
<script src="../js/discipline_skel_banner.js"></script>
<script src="../js/ph_studio.js"></script>
</body>
</html>
""" % dict(title=esc(title), css=css, extra=EXTRA_CSS, doorcss=door_css(d), code=code, trail=trail(P["door"]),
           crumb=crumb, badges=badges, zh=P["zh"], en=P["en"], lead=P["lead"], opening=P["opening"],
           rail=rail(), secs=secs, foot=foot, js=js)


def wiki_en(page):
    return "https://en.wikipedia.org/wiki/" + urllib.parse.quote(page, safe="(),_'#")


def wiki_zh(page):
    return "https://zh.wikipedia.org/wiki/" + urllib.parse.quote(page, safe="#")


OK = '<span class="ev l1">已開啟確認</span>'
LINKOK = '<span class="ev l2">連結可開</span>'
USERPROV = '<span class="ev l3">用戶提供</span>'


def internal_links(items):
    return " ".join('<a href="%s">%s</a>' % (href_attr(h), t) for h, t in items)


def pair_rows(headers, rows):
    return table(headers, rows)

