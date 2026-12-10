# -*- coding: utf-8 -*-
"""從使徒信經實踐執行手冊.md 產嵌入 HTML（導覽／L1 全表；L10 實用／辨別）。"""
from __future__ import annotations

import html
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HAND = ROOT / "languages/cn/T4/使徒信經實踐執行手冊.md"
OUT = ROOT / "docs/curriculum/t3"
CURRICULUM = OUT

# 手冊既有參考 → 每列外連課件（先用這些，不另開白名單）
LINK_WIKI_ZH = ("維基·信經", "https://zh.wikipedia.org/zh-hant/%E4%BD%BF%E5%BE%92%E4%BF%A1%E7%B6%93")
LINK_WIKI_EN = ("Wiki Creed", "https://en.wikipedia.org/wiki/Apostles'_Creed")
LINK_ELCHK = ("信義會譯本", "https://www.elchk.org.hk/%E9%97%9C%E6%96%BC%E6%9C%AC%E6%9C%83/%E6%9C%AC%E6%9C%83%E4%BF%A1%E4%BB%B0%E6%A0%B9%E5%9F%BA/%E4%BD%BF%E5%BE%92%E4%BF%A1%E7%B6%93/")
LINK_SKH = ("聖公會簡介", "https://dhk.hkskh.org/sttimothy/ministry_group.aspx?id=352")
LINK_UMC = ("UMC 譯本", "https://www.umc.org/en/content/apostles-creed-traditional-ecumenical")
LINK_HEID = ("海德堡 22–58", "https://www.crcna.org/welcome/beliefs/confessions/heidelberg-catechism")


def row_links(r: int) -> list[tuple[str, str]]:
    """依 R 行給 2～3 個手冊既有外連。"""
    base = [LINK_WIKI_ZH, LINK_ELCHK]
    if r <= 3:
        return [LINK_WIKI_ZH, LINK_UMC, LINK_HEID]
    if r <= 12:
        return [LINK_WIKI_EN, LINK_SKH, LINK_HEID]
    if r == 13:
        return [LINK_WIKI_ZH, LINK_SKH, LINK_UMC]
    if r <= 16:
        return [LINK_ELCHK, LINK_SKH, LINK_WIKI_ZH]
    return [LINK_HEID, LINK_WIKI_EN, LINK_ELCHK]


def esc(s: str) -> str:
    return html.escape(s, quote=False)


def parse_tables(md: str) -> dict[str, dict]:
    """切出手冊各大段。key = row_index | t1..t7 | refs | guide"""
    parts: dict[str, dict] = {}
    # 行號對照
    m = re.search(
        r"## 行號對照 Row Index.*?\n\n(\|.*?\n(?:\|.*?\n)+)",
        md,
        re.S,
    )
    if m:
        parts["row_index"] = {"title": "神學行號對照 R1–R19", "body": m.group(1)}
    for i, title in [
        (1, "表一　個人靈修"),
        (2, "表二　禱告框架"),
        (3, "表三　門徒訓練"),
        (4, "表四　兒童與家庭"),
        (5, "表五　佈道"),
        (6, "表六　詩歌"),
        (7, "表七　異端與極端辨識"),
    ]:
        pat = rf"# 表{['一','二','三','四','五','六','七'][i-1]}.*?\n(.*?)(?=\n# 表|\n# 附錄|\n## 參考資料|\Z)"
        mm = re.search(pat, md, re.S)
        if not mm:
            continue
        chunk = mm.group(1).strip()
        # 做法段 + 主表 + 執行指導
        parts[f"t{i}"] = {"title": title, "body": chunk}
    # 辨識五問在表七內
    refs = re.search(r"## 參考資料 References\n(.*?)(?=\Z)", md, re.S)
    if refs:
        parts["refs"] = {"title": "參考資料", "body": refs.group(1).strip()}
    return parts


def md_table_to_html(table_md: str, add_ext: bool = True, id_prefix: str = "hb") -> str:
    lines = [ln for ln in table_md.strip().splitlines() if ln.strip().startswith("|")]
    if len(lines) < 2:
        return f"<pre>{esc(table_md[:200])}</pre>"
    rows = []
    for ln in lines:
        cells = [c.strip() for c in ln.strip().strip("|").split("|")]
        rows.append(cells)
    # drop sep
    data = [rows[0]]
    for r in rows[1:]:
        if all(re.fullmatch(r":?-{3,}:?", c or "-") for c in r):
            continue
        data.append(r)
    heads = data[0]
    if add_ext and "外連" not in "".join(heads):
        heads = heads + ["外連課件"]
    thead = "<thead><tr>" + "".join(f"<th>{esc(h)}</th>" for h in heads) + "</tr></thead>"
    trs = []
    for i, r in enumerate(data[1:]):
        while len(r) < len(data[0]):
            r.append("")
        r = r[: len(data[0])]
        rid = ""
        m = re.search(r"\bR(\d+)\b", r[0])
        if m:
            n = int(m.group(1))
            rid = f' id="{id_prefix}-r{n}"'
            band = (
                "map-band-father"
                if n <= 3
                else "map-band-son"
                if n <= 12
                else "map-band-spirit"
                if n == 13
                else "map-band-church"
                if n <= 16
                else "map-band-hope"
            )
        else:
            band = "map-band-zebra-a" if i % 2 == 0 else "map-band-zebra-b"
            n = 0
        cells_html = []
        for c in r:
            # keep markdown links in cells
            cell = esc(c)
            cell = re.sub(
                r"\[(.+?)\]\((https?://[^\s)]+)\)",
                r'<a href="\2" target="_blank" rel="noopener">\1</a>',
                c,
            )
            if cell == c:
                cell = esc(c)
            else:
                # partially processed - re-do properly
                parts = []
                last = 0
                for lm in re.finditer(r"\[(.+?)\]\((https?://[^\s)]+)\)", c):
                    parts.append(esc(c[last : lm.start()]))
                    parts.append(
                        f'<a href="{esc(lm.group(2))}" target="_blank" rel="noopener">{esc(lm.group(1))}</a>'
                    )
                    last = lm.end()
                parts.append(esc(c[last:]))
                cell = "".join(parts)
            cells_html.append(f"<td>{cell}</td>")
        if add_ext and "外連" not in "".join(data[0]):
            if n:
                links = " · ".join(
                    f'<a class="b100r-ext" href="{esc(u)}" target="_blank" rel="noopener">{esc(lab)}</a>'
                    for lab, u in row_links(n)
                )
            else:
                links = (
                    f'<a class="b100r-ext" href="{LINK_WIKI_ZH[1]}" target="_blank" rel="noopener">{LINK_WIKI_ZH[0]}</a>'
                )
            cells_html.append(f"<td class='b100r-ext-cell'>{links}</td>")
        trs.append(f'<tr{rid} class="{band} map-zebra-{i % 2}">{"".join(cells_html)}</tr>')
    return f'<div class="b100r-map b100r-handbook-table"><table>{thead}<tbody>{"".join(trs)}</tbody></table></div>'


def extract_first_table(chunk: str) -> tuple[str, str]:
    """回傳 (引言含做法, 第一個 markdown 表到下一個 ##/表 前)."""
    # 做法段落
    intro_end = chunk.find("\n|")
    if intro_end < 0:
        return chunk, ""
    intro = chunk[:intro_end].strip()
    rest = chunk[intro_end:]
    # 主表：到 **執行 or **辨識 or --- 
    m = re.search(r"(\n\|.*?\n(?:\|.*?\n)+)", rest, re.S)
    if not m:
        return intro, ""
    table = m.group(1)
    after = rest[m.end() :]
    return intro + ("\n\n" + after.strip() if after.strip().startswith("**") else ""), table


def inline_md_links(text: str) -> str:
    out = []
    last = 0
    for m in re.finditer(r"\[(.+?)\]\((https?://[^\s)]+|[^)\s]+)\)", text):
        out.append(esc(text[last : m.start()]))
        href = m.group(2)
        out.append(
            f'<a href="{esc(href)}" target="_blank" rel="noopener">{esc(m.group(1))}</a>'
            if href.startswith("http")
            else f'<a href="{esc(href)}">{esc(m.group(1))}</a>'
        )
        last = m.end()
    out.append(esc(text[last:]))
    # bold
    s = "".join(out)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    return s


def paraize(text: str) -> str:
    blocks = []
    for para in re.split(r"\n\n+", text.strip()):
        para = para.strip()
        if not para:
            continue
        if para.startswith("|"):
            blocks.append(md_table_to_html(para, add_ext=False))
            continue
        if para.startswith("**") and para.endswith("**") is False:
            # keep as p
            pass
        lines = para.splitlines()
        if all(ln.startswith("|") for ln in lines if ln.strip()):
            blocks.append(md_table_to_html(para, add_ext=False))
        else:
            blocks.append(f"<p>{inline_md_links(para)}</p>")
    return "\n".join(blocks)


def render_table_section(key: str, title: str, body: str, open_: bool = True) -> str:
    # Split intro (method) and main pipe table(s)
    chunks = []
    # Find all markdown tables
    pos = 0
    intro_parts = []
    tables = []
    for m in re.finditer(r"(^\|.*(?:\n\|.*)*)", body, re.M):
        if m.start() > pos:
            intro_parts.append(body[pos : m.start()].strip())
        tables.append(m.group(1))
        pos = m.end()
    tail = body[pos:].strip()
    intro = "\n\n".join(p for p in intro_parts if p)
    open_attr = " open" if open_ else ""
    aid = f"hb-{key}"
    inner = []
    if intro:
        inner.append(paraize(intro))
    for i, t in enumerate(tables):
        # first table gets 外連 column if it's the R-row main table
        add_ext = bool(re.search(r"\bR\d+\b", t)) and i == 0
        # 執行指導等小表不加每列外連
        if "執行指導" in (intro_parts[i] if i < len(intro_parts) else "") or "項目" in t.split("\n")[0]:
            add_ext = False
        if i > 0:
            add_ext = "行 Row" in t.split("\n")[0] or "信經句" in t.split("\n")[0]
        inner.append(md_table_to_html(t, add_ext=add_ext, id_prefix=f"{aid}"))
    if tail and not tail.startswith("|"):
        inner.append(paraize(tail))
    return (
        f'<details class="b100r-handbook-details"{open_attr} id="{aid}">'
        f"<summary>{esc(title)}</summary>\n"
        f'<div class="b100r-handbook-body">\n'
        + "\n".join(inner)
        + "\n</div></details>\n"
    )


def build_nav(items: list[tuple[str, str]]) -> str:
    links = "".join(
        f'<a class="b100r-hb-navpill" href="#{aid}">{esc(label)}</a>' for aid, label in items
    )
    return (
        '<nav class="b100r-handbook-nav" aria-label="手冊各表導航">'
        '<div class="b100r-hb-navlabel">跳到各表 · Jump</div>'
        f'<div class="b100r-hb-navrow">{links}</div></nav>\n'
    )


def wrap_handbook_fold(inner: str, summary: str) -> str:
    """Outer fold so beginners are not flooded by the 16-table wall."""
    return (
        f'<details class="b100-handbook-fold">'
        f"<summary>{esc(summary)}</summary>\n"
        f"{inner}\n"
        f"</details>\n"
    )


def build_full() -> str:
    md = HAND.read_text(encoding="utf-8")
    parts = parse_tables(md)
    nav_items = [("hb-row_index", "行號／神學綱要")]
    for i in range(1, 8):
        nav_items.append((f"hb-t{i}", f"表{['一','二','三','四','五','六','七'][i-1]}"))
    nav_items.append(("hb-refs", "參考連結"))
    out = [
        '<div class="b100r-handbook-embed">',
        build_nav(nav_items),
        '<p class="b100r-handbook-note">以下為《使徒信經實踐執行手冊》全文嵌入（神學行號＋七表＋指引）。'
        "列色相隔；每列「外連課件」先用手冊既有公開參考連結。"
        "SSOT：<code>languages/cn/T4/使徒信經實踐執行手冊.md</code></p>",
    ]
    if "row_index" in parts:
        out.append(
            render_table_section(
                "row_index",
                "神學行號對照 R1–R19 · Doctrinal Row Index",
                parts["row_index"]["body"],
                True,
            )
        )
    for i in range(1, 8):
        k = f"t{i}"
        if k not in parts:
            continue
        out.append(render_table_section(k, parts[k]["title"] + " · 含指引", parts[k]["body"], True))
    if "refs" in parts:
        refs_html = "<ul>" + "".join(
            f"<li>{inline_md_links(ln[2:].strip() if ln.startswith('- ') else ln)}</li>"
            for ln in parts["refs"]["body"].splitlines()
            if ln.strip()
        ) + "</ul>"
        out.append(
            f'<details class="b100r-handbook-details" open id="hb-refs">'
            f"<summary>參考資料 References（手冊外連）</summary>"
            f'<div class="b100r-handbook-body">{refs_html}</div></details>'
        )
    out.append("</div>")
    return wrap_handbook_fold(
        "\n".join(out),
        "📖 展開《使徒信經實踐執行手冊》完整 16 表（供備課／進深查閱）",
    )


def build_practice() -> str:
    """L10：靈修／禱告／佈道／辨識＋行號＋參考。"""
    md = HAND.read_text(encoding="utf-8")
    parts = parse_tables(md)
    keys = [
        ("row_index", "神學行號對照（速查）"),
        ("t1", None),
        ("t2", None),
        ("t5", None),
        ("t7", None),
        ("refs", "參考資料"),
    ]
    nav = [("hb10-row_index", "行號"), ("hb10-t1", "表一靈修"), ("hb10-t2", "表二禱告"), ("hb10-t5", "表五佈道"), ("hb10-t7", "表七辨識"), ("hb10-refs", "參考")]
    out = [
        '<div class="b100r-handbook-embed">',
        build_nav([(a, b) for a, b in nav]),
        '<p class="b100r-handbook-note">L10 頁底：實用／辨別相關表（靈修·禱告·佈道·辨識）。七表全文見導覽／L1 頁底。</p>',
    ]
    if "row_index" in parts:
        # re-id prefix
        html_sec = render_table_section("row_index", "神學行號對照 R1–R19", parts["row_index"]["body"], True)
        out.append(html_sec.replace('id="hb-', 'id="hb10-').replace('href="#hb-', 'href="#hb10-'))
    for k, title_override in [("t1", None), ("t2", None), ("t5", None), ("t7", None)]:
        if k not in parts:
            continue
        title = title_override or (parts[k]["title"] + " · 含指引")
        sec = render_table_section(k, title, parts[k]["body"], True)
        out.append(sec.replace('id="hb-', 'id="hb10-'))
    if "refs" in parts:
        refs_html = "<ul>" + "".join(
            f"<li>{inline_md_links(ln[2:].strip() if ln.startswith('- ') else ln)}</li>"
            for ln in parts["refs"]["body"].splitlines()
            if ln.strip()
        ) + "</ul>"
        out.append(
            f'<details class="b100r-handbook-details" open id="hb10-refs">'
            f"<summary>參考資料 References</summary>"
            f'<div class="b100r-handbook-body">{refs_html}</div></details>'
        )
    out.append("</div>")
    return wrap_handbook_fold(
        "\n".join(out),
        "📖 展開《使徒信經實踐執行手冊》實用／辨別表（供備課／進深查閱）",
    )


MARKER_FULL = "<!-- B100-HANDBOOK-FULL -->"
MARKER_PRACTICE = "<!-- B100-HANDBOOK-PRACTICE -->"


def upsert_md(path: Path, heading: str, marker: str, note_md: str) -> None:
    s = path.read_text(encoding="utf-8")
    block = f"\n## {heading}\n\n{note_md}\n\n{marker}\n"
    if marker in s:
        # replace from heading if present
        s = re.sub(
            rf"\n## {re.escape(heading.split('{{')[0].strip())}[\s\S]*?{re.escape(marker)}\n?",
            block,
            s,
            count=1,
        )
        if marker not in s:
            s = s.rstrip() + block
    else:
        # remove old 帶組地圖 partial if replacing landing story - keep but append handbook
        s = s.rstrip() + block
    path.write_text(s, encoding="utf-8")
    print("md", path.name)


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    full = build_full()
    practice = build_practice()
    (OUT / "_handbook_embed_full.html").write_text(full, encoding="utf-8")
    (OUT / "_handbook_embed_practice.html").write_text(practice, encoding="utf-8")
    print("wrote embeds", len(full), len(practice))

    upsert_md(
        CURRICULUM / "landing.md",
        "使徒信經實踐手冊全文（神學行號＋七表） {{Apostles' Creed Handbook · Full}}",
        MARKER_FULL,
        "頁底完整嵌入；頂部可跳到各表。外連先用手冊既有公開參考。",
    )
    upsert_md(
        CURRICULUM / "L1.md",
        "使徒信經實踐手冊全文（神學行號＋七表） {{Apostles' Creed Handbook · Full}}",
        MARKER_FULL,
        "頁底完整嵌入；頂部可跳到各表。與導覽同一份 SSOT。",
    )
    upsert_md(
        CURRICULUM / "L10.md",
        "實用／辨別手冊表（頁底） {{Practice & Discernment Tables}}",
        MARKER_PRACTICE,
        "含行號速查、表一靈修、表二禱告、表五佈道、表七辨識。七表全文見導覽／L1。",
    )
    # soften old 帶組地圖 copy on landing
    land = (CURRICULUM / "landing.md").read_text(encoding="utf-8")
    land = land.replace(
        "為避免小白迷路、維護爆炸：我們不新開一課、不加第五分頁。\n\n"
        "- **[L1 信經總覽](interactive/t4/T4-T3-L1.html)**：五欄「神學綱要」——信經句 · 教義綱目 · 經文 · 本課 · 步／位置（R1–R19）。\n"
        "- **[L10 守住信仰](interactive/t4/T4-T3-L10.html)**：四欄「實用＋辨別」——五塊摘要（β）＋完整 19 行（α）。\n"
        "- 完整七表實踐 SSOT：[使徒信經實踐執行手冊](cn/T4/使徒信經實踐執行手冊.md)（靈修／禱告／門訓／家庭／佈道／詩歌／辨識）。",
        "完整手冊（神學行號＋七表）嵌在本頁底部；L1 頁底同份。"
        " L10 頁底另放實用／辨別相關表。"
        " 原始 SSOT：[使徒信經實踐執行手冊](cn/T4/使徒信經實踐執行手冊.md)。",
    )
    (CURRICULUM / "landing.md").write_text(land, encoding="utf-8")


if __name__ == "__main__":
    main()
