# -*- coding: utf-8 -*-
r"""
PC-Explorer-Style Static Directory & Gallery Generator (PC 檢視)
- Zero JS, static HTML, all internal links relative, original files stay on C:\ / F:\.
- Folder list pages (bible-workers.html, bible-mp4.html, xhs-art.html, etc.) render as
  PC Explorer Folder Icon Cards with cover thumbnails (first image -> first PDF page1 -> first video frame -> folder SVG).
- Only lists the current folder level (no flattening '00 MBTI' and '00 MBTI / 00 MBTI Web' together).
- Leaf folder pages render Images, PDFs (first-page thumb in knowledge_hub/thumbs/), MP4s (<video preload="metadata">),
  and Docs as unified visual cards, preserving exact URLs like f_2776b3bc53.html and f_603f7b00f5.html.
"""

from __future__ import annotations
import hashlib
import html
import urllib.parse
from collections import defaultdict
from datetime import datetime
from pathlib import Path

import pymupdf

from db import BASE_DIR, init_db, load_roots

THUMBS_DIR = BASE_DIR / "thumbs"

READABLE_EXTS = (
    ".pdf", ".pptx", ".ppt", ".docx", ".doc", ".txt", ".md",
    ".jpg", ".jpeg", ".png", ".webp", ".gif",
    ".mp4", ".mkv", ".avi", ".webm", ".mp3", ".wav", ".m4a", ".mid",
    ".htm", ".html",
)

IMG_EXTS = {".jpg", ".jpeg", ".png", ".webp", ".gif"}
VID_EXTS = {".mp4", ".mkv", ".avi", ".webm"}

EXT_PRIORITY_SQL = """
CASE LOWER(ext)
    WHEN '.pdf' THEN 1
    WHEN '.pptx' THEN 2 WHEN '.ppt' THEN 2
    WHEN '.docx' THEN 3 WHEN '.doc' THEN 3
    WHEN '.mp4' THEN 4 WHEN '.mkv' THEN 4 WHEN '.webm' THEN 4
    WHEN '.jpg' THEN 5 WHEN '.jpeg' THEN 5 WHEN '.png' THEN 5 WHEN '.webp' THEN 5
    WHEN '.mp3' THEN 6 WHEN '.wav' THEN 6 WHEN '.m4a' THEN 6
    WHEN '.txt' THEN 7 WHEN '.md' THEN 7
    ELSE 9
END
"""

EXCLUDE_NOISE_SQL = """
LOWER(rel_path) NOT LIKE '%_files/%'
AND LOWER(rel_path) NOT LIKE '%_files\\%'
AND LOWER(filename) NOT LIKE '%wikiwand%'
AND LOWER(ext) IN ({exts})
""".format(exts=",".join(f"'{e}'" for e in READABLE_EXTS))


TREE = [
    {
        "slug": "bible",
        "title": "聖經與神學",
        "subtitle": "聖經百步、無愧工人、查經影音與基要教材",
        "children": [
            {"slug": "bible-workers", "title": "聖經百步與無愧工人", "where": "storage_id='C_WORKERS'"},
            {"slug": "bible-mp4", "title": "聖經研讀影音 (MP4)", "where": "storage_id='F_BIBLE_MP4'"},
        ],
    },
    {
        "slug": "hymns",
        "title": "聖詩與詩歌本",
        "subtitle": "各地詩歌本譜面、聖詩影音與實用聖詩學典藏",
        "children": [
            {"slug": "hymnbook-songzhu", "title": "09 頌主新歌（歌譜與詩本）", "where": "storage_id='C_HYMNBOOK' AND rel_path LIKE '09頌主新歌%'"},
            {"slug": "hymnbook-shengtu", "title": "聖徒詩歌與短歌", "where": "storage_id='C_HYMNBOOK' AND (rel_path LIKE '%圣徒%' OR rel_path LIKE '%聖徒%')"},
            {"slug": "ph-hymn-av", "title": "聖詩 MP3 & MP4 影音倉", "where": "storage_id='F_PH_HYMN'"},
            {"slug": "ph-practical", "title": "實用聖詩學文獻倉", "where": "storage_id='F_PH_PRACTICAL'"},
        ],
    },
    {
        "slug": "worship",
        "title": "崇拜與事奉",
        "subtitle": "實用崇拜學、崇拜禮儀與事奉培訓",
        "children": [
            {"slug": "pw-worship", "title": "實用崇拜學教材與講義", "where": "storage_id='F_PW_WORSHIP'"},
        ],
    },
    {
        "slug": "music",
        "title": "音樂與樂理",
        "subtitle": "音樂理論、和聲、和弦、節奏、視唱與爵士樂理",
        "children": [
            {
                "slug": "music-theory",
                "title": "音樂理論",
                "subtitle": "和聲、和弦、記譜節奏、視唱練耳與爵士樂理",
                "children": [
                    {
                        "slug": "harmony",
                        "title": "和聲",
                        "subtitle": "和弦結構、和弦進行與四部和聲寫作",
                        "children": [
                            {"slug": "chords", "title": "和弦（Triads & Chords）", "where": "storage_id='F_MUSIC_THEORY' AND (rel_path LIKE '%09 Triads%' OR rel_path LIKE '%Chords 和弦%' OR rel_path LIKE '%和弦進程%')"},
                            {"slug": "chord-progressions", "title": "和弦進行（Chord Progressions）", "where": "storage_id='F_MUSIC_THEORY' AND rel_path LIKE '%Chord Progressions%'"},
                            {"slug": "part-writing", "title": "和聲與聲部寫作（Harmony & Part Writing）", "where": "storage_id='F_MUSIC_THEORY' AND (rel_path LIKE '%10 Harmony%' OR rel_path LIKE '%和聲%')"},
                        ],
                    },
                    {"slug": "rhythm", "title": "記譜與節奏（Notation & Rhythm）", "where": "storage_id='F_MUSIC_THEORY' AND (rel_path LIKE '%Rhythm%' OR rel_path LIKE '%節奏%')"},
                    {"slug": "sight-singing", "title": "視唱練耳（Sight Singing & Ear Training）", "where": "storage_id='F_MUSIC_THEORY' AND (rel_path LIKE '%Sight Singing%' OR rel_path LIKE '%視唱%')"},
                    {"slug": "jazz", "title": "爵士樂理（Jazz Theory）", "where": "storage_id='F_MUSIC_THEORY' AND rel_path LIKE '%Jazz%'"},
                ],
            },
        ],
    },
    {
        "slug": "humanities",
        "title": "人文與通識圖文",
        "subtitle": "藝術書畫、建築、中外歷史、哲學心理與文學語文",
        "children": [
            {"slug": "xhs-art", "title": "藝術、中國/西方書畫與建築", "where": "storage_id='F_XHS' AND lcc_class='N'"},
            {"slug": "xhs-history", "title": "中外歷史與博物館", "where": "storage_id='F_XHS' AND lcc_class='D'"},
            {"slug": "xhs-philosophy", "title": "哲學與心理學", "where": "storage_id='F_XHS' AND lcc_class='B'"},
            {"slug": "xhs-literature", "title": "中外文學與語文", "where": "storage_id='F_XHS' AND lcc_class='P'"},
        ],
    },
]


def to_file_uri(win_path: str) -> str:
    posix = win_path.replace("\\", "/")
    return "file:///" + urllib.parse.quote(posix, safe="/:")


def item_full_path(it: dict, roots: dict) -> str:
    sid = it["storage_id"]
    root_str = roots[sid]["path"] if sid in roots else ""
    return str(Path(root_str) / it["rel_path"]) if root_str else it["rel_path"]


def ensure_pdf_thumb(pdf_path: Path) -> str | None:
    """Render first page of a PDF to knowledge_hub/thumbs/<md5>.jpg if not cached."""
    THUMBS_DIR.mkdir(parents=True, exist_ok=True)
    key = hashlib.md5(str(pdf_path).encode("utf-8")).hexdigest()[:14]
    out_jpg = THUMBS_DIR / f"{key}.jpg"
    if out_jpg.exists() and out_jpg.stat().st_size > 200:
        return f"../thumbs/{key}.jpg"
    if not pdf_path.exists():
        return None
    try:
        doc = pymupdf.open(str(pdf_path))
        try:
            if len(doc) == 0:
                return None
            page = doc[0]
            zoom = min(1.0, 260.0 / max(1.0, page.rect.width))
            pix = page.get_pixmap(matrix=pymupdf.Matrix(zoom, zoom), alpha=False)
            pix.save(str(out_jpg))
            return f"../thumbs/{key}.jpg"
        finally:
            doc.close()
    except Exception:
        return None


def page_shell(title: str, breadcrumb_html: str, body_html: str, root_rel: str) -> str:
    now_str = datetime.now().strftime("%Y-%m-%d %H:%M")
    return f"""<!DOCTYPE html>
<html lang="zh-Hant">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{html.escape(title)} - 知識庫分類索引</title>
  <style>
    body {{ margin:0; font-family:"Microsoft JhengHei","PingFang TC",sans-serif; font-size:14px; font-weight:400; line-height:1.55; background:#fff; color:#202122; }}
    .wrap {{ max-width:1180px; margin:16px auto; padding:0 18px 36px; }}
    h1 {{ margin:0 0 4px; font-size:19px; font-weight:600; border-bottom:1px solid #a2a9b1; padding-bottom:6px; }}
    .meta {{ font-size:12px; color:#54595d; margin-bottom:10px; }}
    .crumb {{ font-size:13px; color:#54595d; margin-bottom:12px; }}
    .crumb a {{ color:#0645ad; text-decoration:none; }}
    .crumb a:hover {{ text-decoration:underline; }}
    table.idx-table {{ width:100%; border-collapse:collapse; background:#fff; border:1px solid #a2a9b1; margin-top:8px; }}
    table.idx-table th, table.idx-table td {{ padding:8px 10px; border:1px solid #c8ccd1; text-align:left; vertical-align:top; font-size:14px; font-weight:400; }}
    table.idx-table th {{ background:#eaecf0; font-weight:600; color:#202122; }}
    table.idx-table tr:hover {{ background:#f8f9fa; }}
    table.idx-table a {{ color:#0645ad; text-decoration:none; }}
    table.idx-table a:hover {{ text-decoration:underline; }}
    .sub-item {{ margin:2px 0; }}
    .sz {{ font-size:13px; color:#54595d; white-space:nowrap; text-align:right; }}
    .gallery {{ display:grid; grid-template-columns:repeat(auto-fill,minmax(185px,1fr)); gap:12px; margin-top:10px; }}
    .gal-card {{ border:1px solid #c8ccd1; background:#f8f9fa; border-radius:4px; padding:7px; text-align:center; display:flex; flex-direction:column; justify-content:space-between; }}
    .gal-thumb {{ width:100%; height:138px; display:flex; align-items:center; justify-content:center; background:#eaecf0; border-radius:2px; overflow:hidden; position:relative; }}
    .gal-thumb img, .gal-thumb video {{ width:100%; height:100%; object-fit:cover; display:block; }}
    .gal-badge {{ position:absolute; top:5px; left:5px; background:rgba(15,23,42,0.78); color:#fff; font-size:10px; padding:1px 5px; border-radius:3px; font-family:Consolas,monospace; }}
    .gal-folder-badge {{ position:absolute; bottom:5px; right:5px; background:rgba(29,78,216,0.85); color:#fff; font-size:10px; padding:1px 5px; border-radius:3px; }}
    .gal-doc-icon {{ font-size:13px; font-weight:700; color:#475569; font-family:Consolas,monospace; }}
    .gal-cap {{ margin-top:6px; font-size:12px; line-height:1.35; word-break:break-word; }}
    .gal-cap a {{ color:#0645ad; text-decoration:none; }}
    .gal-cap a:hover {{ text-decoration:underline; }}
    .folder-box {{ border:2px solid #eab308; background:#fefce8; }}
    footer.aux {{ margin-top:26px; padding-top:10px; border-top:1px solid #eaecf0; font-size:12px; color:#54595d; }}
    footer.aux a {{ color:#0645ad; text-decoration:none; margin-right:10px; }}
    footer.aux a:hover {{ text-decoration:underline; }}
  </style>
</head>
<body>
  <div class="wrap">
    <h1>{html.escape(title)}</h1>
    <div class="meta">知識庫 PC 檢視目錄（更新：{now_str}）</div>
    <nav class="crumb">{breadcrumb_html}</nav>
    {body_html}
    <footer class="aux">
      輔助：
      <a href="{root_rel}coverage_report.html">覆蓋率報告</a>
      <a href="{root_rel}hymn_1845_index.html">1,845 首表</a>
      <a href="{root_rel}catalog_master.html">全倉總表</a>
      <a href="{root_rel}static/index.html">搜尋控制台（需開伺服器）</a>
    </footer>
  </div>
</body>
</html>
"""


def folder_href(slug: str, folder_key: str) -> str:
    h = hashlib.md5(f"{slug}:{folder_key}".encode("utf-8")).hexdigest()[:10]
    return f"f_{h}.html"


def pick_cover_html(items: list[dict], roots: dict, is_folder: bool = False, badge_text: str = "") -> str:
    """Pick first image -> first PDF page1 thumb -> first video frame -> clean icon."""
    imgs = [x for x in items if (x["ext"] or "").lower() in IMG_EXTS]
    if imgs:
        uri = to_file_uri(item_full_path(imgs[0], roots))
        badge = f'<span class="gal-badge">{html.escape(badge_text)}</span>' if badge_text else ""
        fb = '<span class="gal-folder-badge">資料夾</span>' if is_folder else ""
        return f'<div class="gal-thumb">{badge}<img src="{html.escape(uri)}" loading="lazy" alt="">{fb}</div>'

    pdfs = [x for x in items if (x["ext"] or "").lower() == ".pdf"]
    if pdfs:
        thumb = ensure_pdf_thumb(Path(item_full_path(pdfs[0], roots)))
        if thumb:
            badge = f'<span class="gal-badge">{html.escape(badge_text or "PDF")}</span>'
            fb = '<span class="gal-folder-badge">資料夾</span>' if is_folder else ""
            return f'<div class="gal-thumb">{badge}<img src="{html.escape(thumb)}" loading="lazy" alt="">{fb}</div>'

    vids = [x for x in items if (x["ext"] or "").lower() in VID_EXTS]
    if vids:
        uri = to_file_uri(item_full_path(vids[0], roots))
        badge = f'<span class="gal-badge">{html.escape(badge_text or "MP4")}</span>'
        fb = '<span class="gal-folder-badge">資料夾</span>' if is_folder else ""
        return f'<div class="gal-thumb">{badge}<video src="{html.escape(uri)}" preload="metadata" muted playsinline></video>{fb}</div>'

    lbl = "FOLDER" if is_folder else ((items[0]["ext"] or "FILE").upper().lstrip(".") if items else "EMPTY")
    return f'<div class="gal-thumb"><span class="gal-doc-icon">[{html.escape(lbl)}]</span></div>'


def render_item_card(it: dict, roots: dict) -> str:
    ext = (it["ext"] or "").lower()
    ext_lbl = ext.upper().lstrip(".") or "FILE"
    uri = to_file_uri(item_full_path(it, roots))
    title = html.escape(it["title"])

    if ext in IMG_EXTS:
        thumb = f'<div class="gal-thumb"><img src="{html.escape(uri)}" alt="{title}" loading="lazy"></div>'
    elif ext == ".pdf":
        t_path = ensure_pdf_thumb(Path(item_full_path(it, roots)))
        if t_path:
            thumb = f'<div class="gal-thumb"><span class="gal-badge">PDF</span><img src="{html.escape(t_path)}" alt="{title}" loading="lazy"></div>'
        else:
            thumb = f'<div class="gal-thumb"><span class="gal-badge">PDF</span><span class="gal-doc-icon">[PDF]</span></div>'
    elif ext in VID_EXTS:
        thumb = f'<div class="gal-thumb"><span class="gal-badge">{html.escape(ext_lbl)}</span><video src="{html.escape(uri)}" preload="metadata" muted playsinline></video></div>'
    else:
        thumb = f'<div class="gal-thumb"><span class="gal-doc-icon">[{html.escape(ext_lbl)}]</span></div>'

    return (
        f'<div class="gal-card">'
        f'<a href="{html.escape(uri)}" target="_blank">{thumb}</a>'
        f'<div class="gal-cap"><a href="{html.escape(uri)}" target="_blank">{title}</a></div>'
        f'</div>'
    )


def build_folder_tree(slug: str, title: str, parent_crumbs: str, rows: list[dict], roots: dict, dir_out: Path):
    """
    Build true hierarchical PC-Explorer folder levels:
    Level 1: top folder (e.g. '00 MBTI') -> if it has subfolders, renders subfolder cards + direct file cards!
    Preserves exact hash f_{md5(slug:fkey)[:10]}.html so f_2776b3bc53.html and f_603f7b00f5.html keep their URLs.
    """
    # Group by (top_dir, sub_dir_or_empty)
    top_map: dict[str, dict[str, list[dict]]] = defaultdict(lambda: defaultdict(list))
    root_files: list[dict] = []

    for r in rows:
        parts = Path(r["rel_path"]).parts[:-1]
        if not parts:
            root_files.append(r)
        elif len(parts) == 1:
            top_map[parts[0]][""].append(r)
        else:
            top_map[parts[0]][parts[1]].append(r)

    # Render Level-1 cards (only top-level folders + root files!)
    top_cards = []
    sorted_tops = sorted(top_map.keys())[:100]

    for top_dir in sorted_tops:
        sub_dict = top_map[top_dir]
        all_under_top = [x for lst in sub_dict.values() for x in lst]
        sub_names = sorted(k for k in sub_dict.keys() if k)

        if not sub_names:
            # Top folder has only direct files -> link straight to its gallery page
            f_href = folder_href(slug, top_dir)
            cover = pick_cover_html(all_under_top, roots, is_folder=True, badge_text=f"{len(all_under_top)} 檔")
            top_cards.append(
                f'<div class="gal-card folder-box">'
                f'<a href="{f_href}">{cover}</a>'
                f'<div class="gal-cap"><a href="{f_href}">{html.escape(top_dir)}</a></div>'
                f'</div>'
            )
            # Render leaf folder page
            f_crumbs = parent_crumbs + f' › <strong>{html.escape(top_dir)}</strong>'
            cards_html = "".join(render_item_card(it, roots) for it in all_under_top[:120])
            note = f'<div class="meta">共 {len(all_under_top):,} 筆教材（顯示前 {min(120, len(all_under_top))} 筆，點縮圖或題名開原檔；PDF 若被翻譯擴充攔截請允許存取檔案網址）。</div>'
            (dir_out / f_href).write_text(page_shell(top_dir, f_crumbs, note + f'<div class="gallery">{cards_html}</div>', "../"), encoding="utf-8")
        else:
            # Top folder has subfolders -> link to Level-2 folder page
            t_href = folder_href(slug, top_dir)
            cover = pick_cover_html(all_under_top, roots, is_folder=True, badge_text=f"{len(sub_names)} 夾 / {len(all_under_top)} 檔")
            top_cards.append(
                f'<div class="gal-card folder-box">'
                f'<a href="{t_href}">{cover}</a>'
                f'<div class="gal-cap"><a href="{t_href}">{html.escape(top_dir)}</a></div>'
                f'</div>'
            )

            # Render Level-2 folder page (subfolders as cards + direct files if any)
            sub_cards = []
            for sub_name in sub_names[:100]:
                sub_items = sub_dict[sub_name]
                fkey = f"{top_dir} / {sub_name}"
                s_href = folder_href(slug, fkey)
                s_cover = pick_cover_html(sub_items, roots, is_folder=True, badge_text=f"{len(sub_items)} 檔")
                sub_cards.append(
                    f'<div class="gal-card folder-box">'
                    f'<a href="{s_href}">{s_cover}</a>'
                    f'<div class="gal-cap"><a href="{s_href}">{html.escape(sub_name)}</a></div>'
                    f'</div>'
                )
                # Render Level-3 leaf gallery page (e.g. dir/f_2776b3bc53.html!)
                s_crumbs = parent_crumbs + f' › <a href="{t_href}">{html.escape(top_dir)}</a> › <strong>{html.escape(fkey)}</strong>'
                s_cards_html = "".join(render_item_card(it, roots) for it in sub_items[:120])
                s_note = f'<div class="meta">共 {len(sub_items):,} 筆教材（顯示前 {min(120, len(sub_items))} 筆，點縮圖或題名開原檔）。</div>'
                (dir_out / s_href).write_text(page_shell(fkey, s_crumbs, s_note + f'<div class="gallery">{s_cards_html}</div>', "../"), encoding="utf-8")

            direct_items = sub_dict.get("", [])
            direct_html = ""
            if direct_items:
                direct_cards = "".join(render_item_card(it, roots) for it in direct_items[:80])
                direct_html = f'<h2 style="font-size:15px;margin:18px 0 6px;">本層檔案（{len(direct_items)} 筆）</h2><div class="gallery">{direct_cards}</div>'

            t_crumbs = parent_crumbs + f' › <strong>{html.escape(top_dir)}</strong>'
            t_body = (
                f'<div class="meta">資料夾：{html.escape(top_dir)}（{len(sub_names)} 個子夾，共 {len(all_under_top):,} 筆）</div>'
                f'<div class="gallery">{"".join(sub_cards)}</div>'
                f'{direct_html}'
            )
            (dir_out / t_href).write_text(page_shell(top_dir, t_crumbs, t_body, "../"), encoding="utf-8")

    # Root-level direct files (e.g. images directly in C:\100 無愧工人\)
    root_html = ""
    if root_files:
        rcards = "".join(render_item_card(it, roots) for it in root_files[:60])
        root_html = f'<h2 style="font-size:15px;margin:18px 0 6px;">根目錄檔案（{len(root_files)} 筆）</h2><div class="gallery">{rcards}</div>'

    return f'<div class="meta">共 {len(sorted_tops)} 個資料夾、{len(rows):,} 筆教材（點資料夾封面進入）</div><div class="gallery">{"".join(top_cards)}</div>{root_html}'


GATE_ICONS = {
    "bible": "📖",
    "hymns": "🎵",
    "worship": "🕊️",
    "music": "🎼",
    "humanities": "🏛️",
}


def pick_category_cover_src(rows: list[dict], roots: dict) -> tuple[str, str]:
    """Return (kind, src) where kind is 'img' | 'thumb' | 'vid' | 'none'."""
    imgs = [x for x in rows if (x["ext"] or "").lower() in IMG_EXTS]
    if imgs:
        return ("img", to_file_uri(item_full_path(imgs[0], roots)))
    pdfs = [x for x in rows if (x["ext"] or "").lower() == ".pdf"]
    if pdfs:
        t = ensure_pdf_thumb(Path(item_full_path(pdfs[0], roots)))
        if t:
            # t is "../thumbs/xxx.jpg"
            return ("thumb", t.replace("../", ""))
    vids = [x for x in rows if (x["ext"] or "").lower() in VID_EXTS]
    if vids:
        return ("vid", to_file_uri(item_full_path(vids[0], roots)))
    return ("none", "")


def render_cover_box(cover_tuple: tuple[str, str], root_rel: str, badge_text: str, icon: str = "📁") -> str:
    kind, src = cover_tuple
    badge = f'<span class="gal-badge">{html.escape(badge_text)}</span>' if badge_text else ""
    if kind == "img":
        return f'<div class="gal-thumb">{badge}<img src="{html.escape(src)}" loading="lazy" alt=""></div>'
    if kind == "thumb":
        rel_src = f"{root_rel}{src}"
        return f'<div class="gal-thumb">{badge}<img src="{html.escape(rel_src)}" loading="lazy" alt=""></div>'
    if kind == "vid":
        return f'<div class="gal-thumb">{badge}<video src="{html.escape(src)}" preload="metadata" muted playsinline></video></div>'
    return f'<div class="gal-thumb">{badge}<span style="font-size:42px;">{icon}</span></div>'


def render_node(conn, roots: dict, node: dict, parents: list[tuple[str, str]], dir_out: Path, gate_icon: str = "📁") -> tuple[int, tuple[str, str]]:
    slug = node["slug"]
    title = node["title"]
    my_href = f"{slug}.html"
    icon = GATE_ICONS.get(slug, gate_icon)

    crumbs = ['<a href="../directory.html">知識庫分類索引</a>']
    for p_title, p_href in parents:
        crumbs.append(f'<a href="{p_href}">{html.escape(p_title)}</a>')
    crumbs.append(html.escape(title))
    crumb_html = " › ".join(crumbs)

    if "children" in node:
        total = 0
        cards = []
        first_cover: tuple[str, str] = ("none", "")
        for ch in node["children"]:
            ch_cnt, ch_cover = render_node(conn, roots, ch, [*parents, (title, my_href)], dir_out, gate_icon=icon)
            total += ch_cnt
            if first_cover[0] == "none" and ch_cover[0] != "none":
                first_cover = ch_cover
            cov_html = render_cover_box(ch_cover, "../", f"{ch_cnt:,} 筆", icon=icon)
            cards.append(
                f'<div class="gal-card folder-box">'
                f'<a href="{ch["slug"]}.html">{cov_html}</a>'
                f'<div class="gal-cap"><a href="{ch["slug"]}.html">{html.escape(ch["title"])}</a></div>'
                f'</div>'
            )
        body = f'<div class="meta">共 {len(node["children"])} 個分類、{total:,} 筆可讀教材（點封面進入）</div><div class="gallery">{"".join(cards)}</div>'
        (dir_out / my_href).write_text(page_shell(title, crumb_html, body, "../"), encoding="utf-8")
        node["count"] = total
        node["cover"] = first_cover
        return total, first_cover

    where = node["where"]
    rows = [
        dict(r) for r in conn.execute(
            f"""
            SELECT storage_id, rel_path, title, ext, file_size
            FROM items
            WHERE status='active' AND ({where}) AND {EXCLUDE_NOISE_SQL}
            ORDER BY {EXT_PRIORITY_SQL}, title ASC
            """
        ).fetchall()
    ]
    cnt = len(rows)
    node["count"] = cnt
    node_cover = pick_category_cover_src(rows, roots)
    node["cover"] = node_cover

    parent_crumbs = " › ".join(
        ['<a href="../directory.html">知識庫分類索引</a>']
        + [f'<a href="{p_href}">{html.escape(p_title)}</a>' for p_title, p_href in parents]
        + [f'<a href="{my_href}">{html.escape(title)}</a>']
    )
    body = build_folder_tree(slug, title, parent_crumbs, rows, roots, dir_out)
    (dir_out / my_href).write_text(page_shell(title, crumb_html, body, "../"), encoding="utf-8")
    return cnt, node_cover


def build_directory() -> dict:
    conn = init_db()
    roots = load_roots()
    dir_out = BASE_DIR / "dir"
    dir_out.mkdir(parents=True, exist_ok=True)

    gate_cards = []
    total_all = 0
    for gate in TREE:
        gate_cnt, gate_cover = render_node(conn, roots, gate, [], dir_out)
        total_all += gate_cnt
        icon = GATE_ICONS.get(gate["slug"], "📁")
        cov_html = render_cover_box(gate_cover, "./", f"{gate_cnt:,} 筆", icon=icon)
        gate_cards.append(
            f'<div class="gal-card folder-box">'
            f'<a href="dir/{gate["slug"]}.html">{cov_html}</a>'
            f'<div class="gal-cap"><a href="dir/{gate["slug"]}.html">{html.escape(gate["title"])}</a></div>'
            f'</div>'
        )

    conn.close()

    home_body = (
        f'<div class="meta">五大主題（共 {total_all:,} 筆可讀教材，點圖卡進入瀏覽）</div>'
        f'<div class="gallery">{"".join(gate_cards)}</div>'
    )
    home_html = page_shell("知識庫分類索引", "知識庫分類索引", home_body, "./")
    home_path = BASE_DIR / "directory.html"
    home_path.write_text(home_html, encoding="utf-8")

    generated_files = list(dir_out.glob("*.html"))
    thumbs_count = len(list(THUMBS_DIR.glob("*.jpg"))) if THUMBS_DIR.exists() else 0
    return {
        "home": str(home_path),
        "dir_pages": len(generated_files),
        "thumbs_generated": thumbs_count,
    }


if __name__ == "__main__":
    print(build_directory())
