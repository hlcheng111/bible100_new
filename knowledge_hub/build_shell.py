# -*- coding: utf-8 -*-
r"""
8-Gate / 117-Subcategory Knowledge Hub Wiki Shell Builder (--full)
- Modifies ONLY knowledge_hub/ (directory.html, shell/, dir/).
- Does NOT touch root index.html, hymnology-2026, or 教會事工.
- Does NOT scan F:\ 5TB (F_ARCHIVE), does NOT ingest, does NOT scrape Xiaohongshu, does NOT copy media.
- Preserves thumbs/, dir/f_2776b3bc53.html, and dir/f_603f7b00f5.html.
"""

from __future__ import annotations
import argparse
import hashlib
import html
import json
import re
import time
import urllib.parse
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path

import pymupdf

from db import BASE_DIR, init_db, load_roots
from taxonomy_rules import GATES, classify_item

SHELL_DIR = BASE_DIR / "shell"
DIR_OUT = BASE_DIR / "dir"
THUMBS_DIR = BASE_DIR / "thumbs"
PREVIEW_DIR = BASE_DIR / "preview"

READABLE_EXTS = (
    ".pdf", ".pptx", ".ppt", ".docx", ".doc", ".txt", ".md",
    ".jpg", ".jpeg", ".png", ".webp", ".gif",
    ".mp4", ".mkv", ".avi", ".webm", ".mp3", ".wav", ".m4a", ".mid",
    ".htm", ".html",
)
IMG_EXTS = {".jpg", ".jpeg", ".png", ".webp", ".gif"}
VID_EXTS = {".mp4", ".mkv", ".avi", ".webm"}
AUD_EXTS = {".mp3", ".wav", ".m4a"}
PDF_EXTS = {".pdf"}
PPT_EXTS = {".ppt", ".pptx"}
WEB_EXTS = {".htm", ".html"}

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
AND LOWER(rel_path) NOT LIKE '%.files/%'
AND LOWER(rel_path) NOT LIKE '%.files\\%'
AND LOWER(rel_path) NOT LIKE '%hts-cache%'
AND LOWER(rel_path) NOT LIKE '%.apk/%'
AND LOWER(rel_path) NOT LIKE '%.apk\\%'
AND LOWER(rel_path) NOT LIKE '%www.xn--%'
AND LOWER(rel_path) NOT LIKE '%_derived%'
AND LOWER(rel_path) NOT LIKE '%_vti_cnf%'
AND LOWER(filename) NOT LIKE '%wikiwand%'
AND LOWER(ext) IN ({exts})
""".format(exts=",".join(f"'{e}'" for e in READABLE_EXTS))

LEGACY_FOLDER_SLUGS = {
    ("hum-personality", ("00 MBTI", "00 MBTI Web")): "f_2776b3bc53",
    ("bible-workers", ("00 百步四寶 Infographs",)): "f_603f7b00f5",
}


def to_file_uri(win_path: str) -> str:
    posix = win_path.replace("\\", "/")
    return "file:///" + urllib.parse.quote(posix, safe="/:")


def item_full_path(it: dict, roots: dict) -> str:
    sid = it["storage_id"]
    root_str = roots[sid]["path"] if sid in roots else ""
    return str(Path(root_str) / it["rel_path"]) if root_str else it["rel_path"]


_NEW_THUMBS_LEFT = 250


def get_pdf_thumb_rel(pdf_path: Path) -> str | None:
    global _NEW_THUMBS_LEFT
    THUMBS_DIR.mkdir(parents=True, exist_ok=True)
    key = hashlib.md5(str(pdf_path).encode("utf-8")).hexdigest()[:14]
    out_jpg = THUMBS_DIR / f"{key}.jpg"
    if out_jpg.exists() and out_jpg.stat().st_size > 200:
        return f"../thumbs/{key}.jpg"
    if _NEW_THUMBS_LEFT <= 0 or not pdf_path.exists():
        return None
    try:
        doc = pymupdf.open(str(pdf_path))
        try:
            if len(doc) == 0:
                return None
            page = doc[0]
            zoom = min(1.0, 220.0 / max(1.0, page.rect.width))
            pix = page.get_pixmap(matrix=pymupdf.Matrix(zoom, zoom), alpha=False)
            pix.save(str(out_jpg))
            _NEW_THUMBS_LEFT -= 1
            return f"../thumbs/{key}.jpg"
        finally:
            doc.close()
    except Exception:
        return None


def get_ppt_slides_rel(full_path: str) -> list[str]:
    key = hashlib.md5(full_path.encode("utf-8")).hexdigest()[:14]
    pdir = PREVIEW_DIR / key
    if not pdir.exists():
        return []
    jpgs = [p for p in pdir.iterdir() if p.suffix.lower() in {".jpg", ".jpeg", ".png"}]
    def _num(p: Path) -> int:
        m = re.search(r"(\d+)", p.stem)
        return int(m.group(1)) if m else 0
    jpgs.sort(key=_num)
    return [f"../preview/{key}/{p.name}" for p in jpgs]


def load_local_links_map() -> dict[int, dict]:
    p = DIR_OUT / "local_links.json"
    if not p.exists():
        return {}
    try:
        data = json.loads(p.read_text(encoding="utf-8"))
        out: dict[int, dict] = {}
        for rec in data.get("youtube", []):
            out[rec["id"]] = {"kind": "youtube", "mode": rec["mode"], "urls": rec["urls"], "excerpt": rec["excerpt"]}
        for rec in data.get("xiaohongshu", []):
            if rec["id"] not in out:
                out[rec["id"]] = {"kind": "xiaohongshu", "mode": rec["mode"], "urls": rec["urls"], "excerpt": rec["excerpt"]}
        return out
    except Exception:
        return {}


def pick_thumb_html(items: list[dict], roots: dict) -> str:
    imgs = [x for x in items if (x["ext"] or "").lower() in IMG_EXTS]
    if imgs:
        uri = to_file_uri(item_full_path(imgs[0], roots))
        return f'<img src="{html.escape(uri)}" loading="lazy" alt="">'
    pdfs = [x for x in items if (x["ext"] or "").lower() == ".pdf"]
    if pdfs:
        t = get_pdf_thumb_rel(Path(item_full_path(pdfs[0], roots)))
        if t:
            return f'<img src="{html.escape(t)}" loading="lazy" alt="">'
        return '<span class="tbadge">PDF</span>'
    ppts = [x for x in items if (x["ext"] or "").lower() in PPT_EXTS]
    if ppts:
        slides = get_ppt_slides_rel(item_full_path(ppts[0], roots))
        if slides:
            return f'<img src="{html.escape(slides[0])}" loading="lazy" alt="">'
        return '<span class="tbadge">PPT</span>'
    vids = [x for x in items if (x["ext"] or "").lower() in VID_EXTS]
    if vids:
        uri = to_file_uri(item_full_path(vids[0], roots))
        return f'<video src="{html.escape(uri)}" preload="metadata" muted playsinline></video>'
    if items:
        ext = (items[0]["ext"] or "FILE").upper().lstrip(".")
        return f'<span class="tbadge">{html.escape(ext)}</span>'
    return '<span class="tbadge">DIR</span>'


def item_kind(ext: str) -> str:
    e = (ext or "").lower()
    if e in VID_EXTS:
        return "video"
    if e in IMG_EXTS:
        return "image"
    if e in PDF_EXTS:
        return "pdf"
    if e in AUD_EXTS:
        return "audio"
    return "other"


def hex_to_tint(hex_color: str, white_ratio: float = 0.90) -> str:
    h = hex_color.lstrip("#")
    if len(h) != 6:
        return "#f1f5f9"
    r, g, b = int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)
    nr = round(r * (1.0 - white_ratio) + 255 * white_ratio)
    ng = round(g * (1.0 - white_ratio) + 255 * white_ratio)
    nb = round(b * (1.0 - white_ratio) + 255 * white_ratio)
    return f"#{nr:02x}{ng:02x}{nb:02x}"


def format_kind_summary(kc: dict[str, int]) -> str:
    parts = [f"影片 {kc.get('video', 0):,}"]
    if kc.get("image", 0):
        parts.append(f"圖 {kc['image']:,}")
    if kc.get("pdf", 0):
        parts.append(f"PDF {kc['pdf']:,}")
    if kc.get("audio", 0):
        parts.append(f"音訊 {kc['audio']:,}")
    if kc.get("other", 0):
        parts.append(f"文件 {kc['other']:,}")
    return " · ".join(parts)


def media_group_key(ext: str) -> str:
    e = (ext or "").lower()
    if e in IMG_EXTS or e in PDF_EXTS:
        return "img_pdf"
    if e in PPT_EXTS:
        return "ppt"
    if e in WEB_EXTS:
        return "web"
    if e in AUD_EXTS:
        return "audio"
    if e in VID_EXTS:
        return "video"
    return "doc"


MEDIA_GROUP_LABELS = {
    "img_pdf": ("圖片與 PDF 預覽", "圖片／PDF"),
    "ppt": ("簡報投影片（右欄翻頁預覽）", "簡報"),
    "web": ("網頁與圖文筆記（整頁閱讀）", "網頁"),
    "audio": ("音訊播放清單", "音訊"),
    "video": ("影片播放清單", "影片"),
    "doc": ("文件／樂譜（文字預覽或本機開啟）", "文件／MIDI"),
}


def ext_action_note(ext: str, has_slides: bool = False, has_text: bool = False) -> str:
    e = ext.lower()
    if e in IMG_EXTS:
        return "右欄圖集翻頁（支援 ‹ › 與鍵盤 ← →）"
    if e == ".pdf":
        return "右欄閱讀 PDF（或新分頁開原檔）"
    if e in PPT_EXTS:
        return "右欄投影片翻頁預覽" if has_slides else "簡報預覽／若未轉圖可開原檔"
    if e in WEB_EXTS:
        return "右欄整頁預覽網頁（含原夾附圖）"
    if e in {".mp4", ".webm"}:
        return "右欄影片播放（可上一則／下一則）"
    if e in {".mp3", ".wav", ".m4a"}:
        return "右欄音訊播放（可連續聽下一首）"
    if e == ".mid":
        return "需用本機程式開啟／下載（瀏覽器不原生播放 .mid）"
    if e in {".txt", ".md", ".doc", ".docx"} and has_text:
        return "右欄閱讀文字／本機連結摘要"
    return "需用本機程式開啟／下載"


def stock_badge(cnt: int) -> tuple[str, str]:
    if cnt == 0:
        return ("待補", "#dc2626")
    if cnt < 30:
        return ("薄", "#d97706")
    return ("有", "#059669")


def node_page_id(sub_slug: str, path_tuple: tuple[str, ...]) -> str:
    if (sub_slug, path_tuple) in LEGACY_FOLDER_SLUGS:
        return LEGACY_FOLDER_SLUGS[(sub_slug, path_tuple)]
    raw = f"{sub_slug}:" + "/".join(path_tuple)
    return "n_" + hashlib.md5(raw.encode("utf-8")).hexdigest()[:10]


def content_shell(title: str, crumb_html: str, body_html: str) -> str:
    now_str = datetime.now().strftime("%Y-%m-%d %H:%M")
    return f"""<!DOCTYPE html>
<html lang="zh-Hant">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{html.escape(title)}</title>
  <style>
    body {{ margin:0; font-family:"Microsoft JhengHei","PingFang TC",sans-serif; font-size:14px; line-height:1.5; background:#fff; color:#1e293b; }}
    .cwrap {{ max-width:980px; margin:14px auto; padding:0 16px 36px; }}
    h1 {{ margin:0 0 4px; font-size:18px; font-weight:700; border-bottom:1px solid #cbd5e1; padding-bottom:5px; }}
    .meta {{ font-size:12px; color:#64748b; margin-bottom:10px; }}
    .crumb {{ font-size:12.5px; color:#64748b; margin-bottom:12px; display:flex; flex-wrap:wrap; gap:6px; align-items:center; }}
    .crumb a {{ color:#0645ad; text-decoration:none; }}
    .crumb a:hover {{ text-decoration:underline; }}
    .guide3 {{ background:#f8fafc; border-left:4px solid #1d4ed8; padding:10px 14px; border-radius:4px; margin:10px 0 14px; font-size:13px; color:#334155; }}
    .guide3 .gtag {{ font-size:11.5px; color:#1d4ed8; font-weight:700; margin-bottom:4px; }}
    .guide3 div {{ margin:2px 0; }}
    .todo-box {{ background:#fef2f2; border:1px solid #fecaca; color:#991b1b; padding:12px 14px; border-radius:6px; margin:12px 0; font-size:13.5px; }}
    .play-cta {{ display:inline-block; margin:4px 0 12px; padding:6px 14px; background:#b45309; color:#fff; text-decoration:none; border-radius:5px; font-size:13px; font-weight:600; }}
    .play-cta:hover {{ background:#92400e; }}
    .grp-head {{ font-size:14px; font-weight:700; color:#0f172a; margin:14px 0 8px; padding-bottom:3px; border-bottom:1px dashed #cbd5e1; }}
    .wall {{ display:flex; flex-direction:column; gap:8px; }}
    .wrow {{ display:flex; align-items:center; gap:12px; padding:7px 10px; border:1px solid #e2e8f0; border-radius:6px; background:#f8fafc; }}
    .wrow:hover {{ border-color:#94a3b8; background:#f1f5f9; }}
    .wthumb {{ width:88px; height:64px; flex:0 0 88px; background:#e2e8f0; border-radius:4px; overflow:hidden; display:flex; align-items:center; justify-content:center; }}
    .wthumb img, .wthumb video {{ width:100%; height:100%; object-fit:cover; display:block; }}
    .tbadge {{ font-size:11px; font-weight:700; color:#475569; font-family:Consolas,monospace; }}
    .winfo {{ min-width:0; flex:1; }}
    .wtitle {{ font-size:14px; font-weight:600; word-break:break-word; }}
    .wtitle a {{ color:#0645ad; text-decoration:none; }}
    .wtitle a:hover {{ text-decoration:underline; }}
    .wsub {{ font-size:12px; color:#64748b; margin-top:2px; }}
    .pager {{ margin:14px 0; display:flex; gap:8px; flex-wrap:wrap; align-items:center; font-size:13px; }}
    .pager a, .pager span {{ padding:3px 9px; border:1px solid #cbd5e1; border-radius:4px; text-decoration:none; color:#0645ad; }}
    .pager span.cur {{ background:#1d4ed8; color:#fff; border-color:#1d4ed8; }}
    .igrid {{ display:grid; grid-template-columns:repeat(auto-fill, minmax(150px, 1fr)); gap:10px; margin:8px 0 14px; }}
    .icard {{ border:1px solid #e2e8f0; border-radius:6px; background:#f8fafc; overflow:hidden; cursor:pointer; display:flex; flex-direction:column; transition:border-color 0.15s; }}
    .icard:hover {{ border-color:#1d4ed8; background:#fff; }}
    .ithumb {{ width:100%; height:128px; background:#e2e8f0; overflow:hidden; display:flex; align-items:center; justify-content:center; }}
    .ithumb img {{ width:100%; height:100%; object-fit:cover; display:block; }}
    .ititle {{ padding:6px 8px; font-size:12px; font-weight:600; color:#1e293b; word-break:break-word; line-height:1.35; }}
    .kfilter-bar {{ display:flex; flex-wrap:wrap; align-items:center; gap:6px; margin:10px 0 12px; padding:8px 10px; background:#f8fafc; border:1px solid #e2e8f0; border-radius:6px; }}
    .kf-lbl {{ font-size:12.5px; font-weight:700; color:#475569; margin-right:2px; }}
    .kf-btn {{ padding:4px 10px; font-size:12.5px; border:1px solid #cbd5e1; border-radius:999px; background:#fff; color:#334155; cursor:pointer; }}
    .kf-btn:hover {{ background:#f1f5f9; border-color:#94a3b8; }}
    .kf-btn.active {{ background:#1d4ed8; color:#fff; border-color:#1d4ed8; font-weight:600; }}
    .kf-btn.zero {{ color:#94a3b8; }}
    .kf-cnt {{ font-size:12px; color:#64748b; margin-left:auto; }}
    .khidden {{ display:none !important; }}
    #khLb {{ display:none; position:fixed; inset:0; z-index:999; background:rgba(15,23,42,0.9); flex-direction:column; align-items:center; justify-content:center; padding:14px; }}
    #khLb.open {{ display:flex; }}
    .lb-bar {{ display:flex; align-items:center; gap:10px; margin-bottom:10px; color:#fff; font-size:13px; flex-wrap:wrap; justify-content:center; }}
    .lb-btn {{ background:#1e293b; color:#fff; border:1px solid #475569; border-radius:5px; padding:5px 12px; font-size:13px; cursor:pointer; text-decoration:none; }}
    .lb-btn:hover {{ background:#334155; }}
    .lb-img {{ max-width:94vw; max-height:78vh; object-fit:contain; border-radius:4px; background:#000; }}
    .lb-cap {{ color:#e2e8f0; font-size:13px; margin-top:8px; max-width:90vw; text-align:center; word-break:break-word; }}
  </style>
</head>
<body>
  <div class="cwrap">
    <h1>{html.escape(title)}</h1>
    <div class="meta">更新：{now_str} ｜ 原檔保留於 C:\\ / F:\\（未搬動或修改；自動歸類，待人工確認）</div>
    <nav class="crumb">{crumb_html}</nav>
    {body_html}
  </div>
  <div id="khLb" onclick="if(event.target===this)closeLb()">
    <div class="lb-bar">
      <button class="lb-btn" onclick="stepLb(-1)">‹ 上一張</button>
      <span id="lbCnt">1 / 1</span>
      <button class="lb-btn" onclick="stepLb(1)">下一張 ›</button>
      <a id="lbRaw" href="#" target="_blank" class="lb-btn">↗ 開原圖</a>
      <button class="lb-btn" onclick="closeLb()" style="background:#b91c1c;border-color:#dc2626;">✕ 關閉</button>
    </div>
    <img id="lbImg" class="lb-img" src="" alt="">
    <div id="lbCap" class="lb-cap"></div>
  </div>
  <script>
    (function(){{
      var cfg = window.KH_LB_CFG || {{offset:0, total:0, prevPage:'', nextPage:''}};
      var cur = 0;
      function visibleCards() {{
        var cross = document.getElementById('kfCrossBox');
        var scope = (cross && cross.style.display !== 'none') ? cross : document;
        return Array.prototype.slice.call(scope.querySelectorAll('.icard:not(.khidden)'));
      }}
      window.openLb = function(i) {{
        var cards = visibleCards();
        if (!cards.length) return;
        cur = Math.max(0, Math.min(cards.length - 1, i));
        var c = cards[cur];
        var total = (window._khFilterActive || (document.getElementById('kfCrossBox') && document.getElementById('kfCrossBox').style.display !== 'none')) ? cards.length : (cfg.total || cards.length);
        var offset = (window._khFilterActive || (document.getElementById('kfCrossBox') && document.getElementById('kfCrossBox').style.display !== 'none')) ? 0 : (cfg.offset || 0);
        document.getElementById('lbImg').src = c.getAttribute('data-src');
        document.getElementById('lbCap').textContent = c.getAttribute('data-title');
        document.getElementById('lbRaw').href = c.getAttribute('data-src');
        document.getElementById('lbCnt').textContent = (offset + cur + 1) + ' / ' + total;
        document.getElementById('khLb').classList.add('open');
      }};
      window.openLbEl = function(el) {{
        var cards = visibleCards();
        var idx = cards.indexOf(el);
        openLb(idx >= 0 ? idx : 0);
      }};
      window.closeLb = function() {{
        document.getElementById('khLb').classList.remove('open');
        document.getElementById('lbImg').src = '';
        if (location.hash && location.hash.indexOf('#lb=') === 0) {{
          try {{ history.replaceState(null, '', location.pathname + location.search); }} catch(e) {{ location.hash = ''; }}
        }}
      }};
      window.stepLb = function(d) {{
        var cards = visibleCards();
        if (!cards.length) return;
        var n = cur + d;
        if (n >= 0 && n < cards.length) {{
          openLb(n);
        }} else if (!window._khFilterActive && n >= cards.length && cfg.nextPage) {{
          location.href = cfg.nextPage + '#lb=0';
        }} else if (!window._khFilterActive && n < 0 && cfg.prevPage) {{
          location.href = cfg.prevPage + '#lb=last';
        }}
      }};
      document.addEventListener('keydown', function(ev) {{
        var lb = document.getElementById('khLb');
        if (!lb.classList.contains('open')) return;
        if (ev.key === 'Escape') closeLb();
        if (ev.key === 'ArrowLeft') stepLb(-1);
        if (ev.key === 'ArrowRight') stepLb(1);
      }});
      var initCards = visibleCards();
      if (location.hash === '#lb=0' && initCards.length) openLb(0);
      if (location.hash === '#lb=last' && initCards.length) openLb(initCards.length - 1);
    }})();

    (function(){{
      var bar = document.getElementById('kFilterBar');
      if (!bar) return;
      var btns = Array.prototype.slice.call(bar.querySelectorAll('.kf-btn'));
      var statusEl = document.getElementById('kfStatus');
      var staticWrap = document.getElementById('kfStaticWrap');
      var crossBox = document.getElementById('kfCrossBox');
      var allUrl = window.KH_ALL_URL || '';
      var crossPage = 0;
      var crossSize = 80;
      var curKind = 'all';

      function esc(s) {{ return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;'); }}

      function setActiveBtn(kind) {{
        btns.forEach(function(b) {{
          b.classList.toggle('active', b.getAttribute('data-kind') === kind);
        }});
      }}

      function renderCross(kind, page) {{
        var items = (window.KH_ALL_ITEMS || []).filter(function(it) {{ return it[0] === kind; }});
        crossPage = Math.max(0, page);
        var totalPages = Math.max(1, Math.ceil(items.length / crossSize));
        if (crossPage >= totalPages) crossPage = totalPages - 1;
        var chunk = items.slice(crossPage * crossSize, (crossPage + 1) * crossSize);
        if (statusEl) statusEl.textContent = '跨分頁篩選：共 ' + items.length + ' 筆（第 ' + (crossPage + 1) + ' / ' + totalPages + ' 頁）';
        if (!items.length) {{
          crossBox.innerHTML = '<div class="meta" style="padding:12px 0;">此資料夾沒有符合該種類的檔案。</div>';
          return;
        }}
        var pagerHtml = '';
        if (totalPages > 1) {{
          var pBtns = [];
          if (crossPage > 0) pBtns.push('<a href="javascript:void(0)" onclick="khCrossGo(' + (crossPage - 1) + ')">‹ 上一頁</a>');
          var startP = Math.max(0, crossPage - 4), endP = Math.min(totalPages, startP + 10);
          for (var i = startP; i < endP; i++) {{
            pBtns.push(i === crossPage ? '<span class="cur">' + (i + 1) + '</span>' : '<a href="javascript:void(0)" onclick="khCrossGo(' + i + ')">' + (i + 1) + '</a>');
          }}
          if (crossPage + 1 < totalPages) pBtns.push('<a href="javascript:void(0)" onclick="khCrossGo(' + (crossPage + 1) + ')">下一頁 ›</a>');
          pagerHtml = '<div class="pager">篩選頁次：' + pBtns.join('') + '<span>共 ' + totalPages + ' 頁</span></div>';
        }}
        var out = [pagerHtml];
        if (kind === 'image') {{
          out.push('<div class="igrid">');
          chunk.forEach(function(it) {{
            out.push('<div class="icard" data-kind="image" data-src="' + esc(it[3]) + '" data-title="' + esc(it[2]) + '" onclick="openLbEl(this)"><div class="ithumb"><img src="' + esc(it[3]) + '" loading="lazy" alt=""></div><div class="ititle">' + esc(it[2]) + '</div></div>');
          }});
          out.push('</div>');
        }} else {{
          out.push('<div class="wall">');
          var back = location.pathname.split('/').pop() || 'home.html';
          chunk.forEach(function(it) {{
            var extLow = (it[1] || 'file').toLowerCase();
            var vurl = 'view.html?src=' + encodeURIComponent(it[3]) + '&title=' + encodeURIComponent(it[2]) + '&ext=' + encodeURIComponent(extLow) + '&back=' + encodeURIComponent(back);
            var th = (kind === 'video')
              ? '<video src="' + esc(it[3]) + '" preload="metadata" muted playsinline></video>'
              : '<span class="tbadge">' + esc(it[1] || 'FILE') + '</span>';
            out.push('<div class="wrow" data-kind="' + esc(it[0]) + '"><a href="' + esc(vurl) + '" class="wthumb">' + th + '</a><div class="winfo"><div class="wtitle"><a href="' + esc(vurl) + '">' + esc(it[2]) + '</a></div><div class="wsub">' + esc(it[1]) + ' ｜ 跨分頁篩選結果</div></div></div>');
          }});
          out.push('</div>');
        }}
        out.push(pagerHtml);
        crossBox.innerHTML = out.join('');
      }}

      window.khCrossGo = function(p) {{ renderCross(curKind, p); window.scrollTo(0, 0); }};

      window.applyKindFilter = function(kind) {{
        curKind = kind || 'all';
        setActiveBtn(curKind);
        window._khFilterActive = (curKind !== 'all');
        if (allUrl && staticWrap && crossBox) {{
          if (curKind === 'all') {{
            crossBox.style.display = 'none';
            staticWrap.classList.remove('khidden');
            if (statusEl) statusEl.textContent = statusEl.getAttribute('data-default') || '';
            return;
          }}
          staticWrap.classList.add('khidden');
          crossBox.style.display = 'block';
          if (window.KH_ALL_ITEMS) {{
            renderCross(curKind, 0);
          }} else {{
            crossBox.innerHTML = '<div class="meta">載入全夾索引中...</div>';
            var sc = document.createElement('script');
            sc.src = allUrl;
            sc.onload = function() {{ renderCross(curKind, 0); }};
            sc.onerror = function() {{ crossBox.innerHTML = '<div class="todo-box">無法載入全夾索引（' + esc(allUrl) + '）。</div>'; }};
            document.body.appendChild(sc);
          }}
          return;
        }}
        var items = Array.prototype.slice.call(document.querySelectorAll('.kh-item'));
        var shown = 0;
        items.forEach(function(el) {{
          var ok = (curKind === 'all') || (el.getAttribute('data-kind') === curKind);
          el.classList.toggle('khidden', !ok);
          if (ok) shown++;
        }});
        var secs = Array.prototype.slice.call(document.querySelectorAll('.kh-sec'));
        secs.forEach(function(sec) {{
          var hasVis = sec.querySelector('.kh-item:not(.khidden)') !== null;
          sec.classList.toggle('khidden', !hasVis);
        }});
        var emptyEl = document.getElementById('kfEmptyMsg');
        if (emptyEl) emptyEl.classList.toggle('khidden', shown > 0);
        if (statusEl) {{
          statusEl.textContent = (curKind === 'all') ? (statusEl.getAttribute('data-default') || '') : ('顯示 ' + shown + ' 筆');
        }}
      }};

      var qp = new URLSearchParams(location.search);
      var initK = qp.get('kind');
      if (initK) applyKindFilter(initK);
    }})();
  </script>
</body>
</html>
"""


def build_outer_shell(
    active_cat: dict | None,
    active_sub: dict | None,
    root_rel: str,
    side_src_override: str | None = None,
    content_src_override: str | None = None,
) -> str:
    links = []
    home_href = f"{root_rel}directory.html"
    h_style = (
        "color:#0f172a;background:#e2e8f0;border:1.5px solid #64748b;font-weight:700;"
        if active_cat is None
        else "color:#334155;background:#f8fafc;border:1px solid #cbd5e1;font-weight:500;"
    )
    links.append(f'<a href="{home_href}" class="t1-txt" style="{h_style}">首頁</a>')
    for cat in GATES:
        href = f"{root_rel}shell/cat_{cat['slug']}.html"
        is_act = active_cat is not None and active_cat["slug"] == cat["slug"]
        bg_tint = hex_to_tint(cat["color"], 0.80 if is_act else 0.91)
        bd_tint = cat["color"] if is_act else hex_to_tint(cat["color"], 0.68)
        style = (
            f"color:{cat['color']};background:{bg_tint};border:1.5px solid {bd_tint};font-weight:700;"
            if is_act
            else f"color:{cat['color']};background:{bg_tint};border:1px solid {bd_tint};font-weight:600;"
        )
        links.append(f'<a href="{href}" class="t1-txt" style="{style}">{html.escape(cat["title"])}</a>')

    search_cat = active_cat["slug"] if active_cat else "all"

    top2_html = ""
    if active_cat is not None:
        top2_links = []
        for sub in active_cat["subs"]:
            href = f"{root_rel}shell/sub_{sub['slug']}.html"
            is_act = active_sub is not None and sub["slug"] == active_sub["slug"]
            cls = "t2-txt active" if is_act else "t2-txt"
            style = f' style="color:{active_cat["color"]};border-bottom-color:{active_cat["color"]};"' if is_act else ""
            top2_links.append(f'<a href="{href}" class="{cls}"{style}>{html.escape(sub["title"])}</a>')
        top2_html = f'<nav class="topbar2">{"".join(top2_links)}</nav>'

    if active_cat is None:
        page_title = "知識庫目錄總覽"
        side_src = side_src_override or f"{root_rel}shell/side_home.html"
        content_src = content_src_override or f"{root_rel}dir/home.html"
    elif active_sub is None:
        page_title = f"{active_cat['title']}｜知識庫目錄"
        side_src = side_src_override or f"{root_rel}shell/side_cat_{active_cat['slug']}.html"
        content_src = content_src_override or f"{root_rel}dir/cat_{active_cat['slug']}.html"
    else:
        page_title = f"{active_cat['title']} · {active_sub['title']}｜知識庫目錄"
        side_src = side_src_override or f"{root_rel}shell/side_{active_sub['slug']}.html"
        content_src = content_src_override or f"{root_rel}dir/sub_{active_sub['slug']}.html"

    return f"""<!DOCTYPE html>
<html lang="zh-Hant">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{html.escape(page_title)}</title>
  <style>
    * {{ box-sizing:border-box; }}
    html, body {{ margin:0; padding:0; height:100%; font-family:"Microsoft JhengHei","PingFang TC",sans-serif; background:#f1f5f9; color:#0f172a; }}
    .app {{ display:flex; flex-direction:column; height:100vh; }}
    .topbar1 {{ background:#fff; border-bottom:1px solid #cbd5e1; padding:7px 14px; display:flex; align-items:center; gap:12px; flex-wrap:wrap; }}
    .t1-links {{ display:flex; align-items:center; gap:7px; flex-wrap:nowrap; overflow-x:auto; scrollbar-width:none; padding:1px 0; }}
    .t1-links::-webkit-scrollbar {{ display:none; }}
    .t1-txt {{ font-size:13px; text-decoration:none; white-space:nowrap; padding:3px 9px; border-radius:6px; transition:filter 0.15s; }}
    .t1-txt:hover {{ filter:brightness(0.95); text-decoration:none; }}
    .t1-right {{ margin-left:auto; display:flex; align-items:center; gap:8px; flex-wrap:wrap; }}
    .top-search {{ display:flex; align-items:center; gap:4px; }}
    .top-search input {{ width:155px; padding:3px 8px; font-size:12.5px; border:1px solid #cbd5e1; border-radius:4px; background:#f8fafc; color:#0f172a; }}
    .top-search button {{ padding:3px 8px; font-size:12px; background:#f1f5f9; color:#334155; border:1px solid #cbd5e1; border-radius:4px; cursor:pointer; }}
    details.adv-menu {{ position:relative; font-size:12px; }}
    details.adv-menu summary {{ cursor:pointer; color:#64748b; list-style:none; padding:2px 6px; }}
    details.adv-menu summary::-webkit-details-marker {{ display:none; }}
    .adv-drop {{ position:absolute; right:0; top:24px; background:#fff; border:1px solid #cbd5e1; border-radius:6px; padding:6px 10px; min-width:175px; box-shadow:0 4px 12px rgba(0,0,0,0.12); z-index:50; display:flex; flex-direction:column; gap:5px; }}
    .adv-drop a {{ color:#334155; text-decoration:none; font-size:12.5px; }}
    .adv-drop a:hover {{ color:#1d4ed8; text-decoration:underline; }}
    .topbar2 {{ background:#f8fafc; border-bottom:1px solid #cbd5e1; padding:5px 14px; display:flex; align-items:center; gap:14px; flex-wrap:nowrap; overflow-x:auto; scrollbar-width:thin; }}
    .t2-txt {{ font-size:12.5px; text-decoration:none; color:#475569; padding:2px 0; white-space:nowrap; flex:0 0 auto; }}
    .t2-txt:hover {{ color:#0f172a; text-decoration:underline; }}
    .t2-txt.active {{ font-weight:700; border-bottom:2px solid #1d4ed8; }}
    .main {{ flex:1; display:flex; min-height:0; position:relative; }}
    .side-frame {{ width:275px; min-width:240px; border:none; border-right:1px solid #cbd5e1; background:#f8fafc; height:100%; }}
    .content-frame {{ flex:1; border:none; background:#fff; height:100%; width:100%; }}
    .mob-toggle {{ display:none; background:#f1f5f9; color:#0f172a; border:1px solid #cbd5e1; border-radius:4px; padding:2px 8px; font-size:13px; cursor:pointer; }}
    @media (max-width: 768px) {{
      .mob-toggle {{ display:inline-block; }}
      .top-search input {{ width:110px; }}
      .side-frame {{ position:absolute; left:0; top:0; bottom:0; z-index:20; display:none; width:82%; max-width:300px; box-shadow:4px 0 16px rgba(0,0,0,0.25); }}
      .side-frame.open {{ display:block; }}
    }}
  </style>
</head>
<body>
  <div class="app">
    <header class="topbar1">
      <button class="mob-toggle" onclick="document.getElementById('sf').classList.toggle('open')">☰ 目錄</button>
      <div class="t1-links">{"".join(links)}</div>
      <div class="t1-right">
        <form class="top-search" action="{root_rel}dir/search.html" method="get" target="contentFrame">
          <input type="hidden" name="cat" value="{search_cat}">
          <input type="text" name="q" placeholder="搜尋檔名 / 資料夾...">
          <button type="submit">搜尋</button>
        </form>
        <details class="adv-menu">
          <summary>進階 ▾</summary>
          <div class="adv-drop">
            <a href="{root_rel}coverage_report.html" target="contentFrame">覆蓋率報告</a>
            <a href="{root_rel}hymn_1845_index.html" target="contentFrame">1,845 首表</a>
            <a href="{root_rel}catalog_master.html" target="contentFrame">全倉總表</a>
            <a href="{root_rel}static/index.html" target="_blank">全文搜尋台（需開伺服器）</a>
          </div>
        </details>
      </div>
    </header>
    {top2_html}
    <div class="main">
      <iframe id="sf" name="sidebarFrame" class="side-frame" src="{side_src}"></iframe>
      <iframe name="contentFrame" class="content-frame" src="{content_src}"></iframe>
    </div>
  </div>
</body>
</html>
"""


def build_home_sidebar(yilz_img_page: str) -> str:
    return f"""<!DOCTYPE html>
<html lang="zh-Hant">
<head>
  <meta charset="UTF-8">
  <style>
    body {{ margin:0; padding:12px 12px 24px; font-family:"Microsoft JhengHei","PingFang TC",sans-serif; background:#f8fafc; color:#1e293b; font-size:13px; line-height:1.55; }}
    .s-head {{ font-size:13px; font-weight:700; color:#0f172a; padding-bottom:6px; margin:0 0 8px; border-bottom:1px solid #cbd5e1; }}
    .step-box {{ background:#fff; border:1px solid #e2e8f0; border-radius:6px; padding:8px 10px; margin-bottom:14px; }}
    .step-box div {{ margin:4px 0; }}
    .q-link {{ display:block; padding:6px 8px; margin:4px 0; background:#fff; border:1px solid #e2e8f0; border-radius:5px; color:#0645ad; text-decoration:none; font-weight:600; font-size:13px; }}
    .q-link:hover {{ border-color:#94a3b8; background:#f1f5f9; text-decoration:underline; }}
    .s-note {{ font-size:12px; color:#475569; margin-top:10px; line-height:1.5; }}
  </style>
  <script>
    function closeMobileMap() {{
      try {{
        var sf = parent.document.getElementById('sf');
        if (sf && sf.classList.contains('open')) sf.classList.remove('open');
      }} catch(e) {{}}
    }}
  </script>
</head>
<body>
  <div class="s-head">3 步使用說明</div>
  <div class="step-box">
    <div>① <strong>點頂欄選主題</strong>（八大學問門）</div>
    <div>② <strong>看第二排選子類</strong>（左右可滑動）</div>
    <div>③ <strong>左欄走資料夾，右欄連看教材</strong></div>
  </div>
  <div class="s-head">常用直達</div>
  <a class="q-link" href="../dir/f_603f7b00f5.html" target="contentFrame" onclick="closeMobileMap()">百步聖經（四寶圖解）</a>
  <a class="q-link" href="../shell/sub_hymn-chinese-books.html" target="_top">各地華人詩本（C:\\诗歌本）</a>
  <a class="q-link" href="../dir/{yilz_img_page}" target="contentFrame" onclick="closeMobileMap()">以樂載道圖集（39 張圖）</a>
  <div class="s-note">
    還有<strong>神學、教會與崇拜、樂理、藝術、歷史、人文</strong>等主題，請點上方頂欄切換。
  </div>
</body>
</html>
"""


def build_home_content(gate_counts: dict[str, int], gate_empty_counts: dict[str, int]) -> str:
    now_str = datetime.now().strftime("%Y-%m-%d %H:%M")
    cat_rows = []
    for cat in GATES:
        cnt = gate_counts.get(cat["slug"], 0)
        emp = gate_empty_counts.get(cat["slug"], 0)
        sub_names = " · ".join(html.escape(s["title"]) for s in cat["subs"])
        cat_rows.append(
            f'<div class="gate-item">'
            f'<div class="gate-top">'
            f'<a href="../shell/cat_{cat["slug"]}.html" target="_top" class="gate-title" style="color:{cat["color"]};">{html.escape(cat["title"])}</a>'
            f'<span class="gate-cnt">（{len(cat["subs"])} 個學問子類，待補 {emp} 個，約 {cnt:,} 筆）</span>'
            f'</div>'
            f'<div class="gate-desc">{html.escape(cat["desc"])}</div>'
            f'<div class="gate-subs">子類：{sub_names}</div>'
            f'</div>'
        )
    return f"""<!DOCTYPE html>
<html lang="zh-Hant">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>知識庫首頁入門</title>
  <style>
    body {{ margin:0; font-family:"Microsoft JhengHei","PingFang TC",sans-serif; font-size:14px; line-height:1.55; background:#fff; color:#1e293b; }}
    .cwrap {{ max-width:920px; margin:18px auto; padding:0 18px 40px; }}
    h1 {{ margin:0 0 6px; font-size:20px; font-weight:700; color:#0f172a; }}
    .intro {{ background:#f8fafc; border-left:4px solid #1d4ed8; padding:10px 14px; border-radius:4px; margin:10px 0 16px; font-size:13.5px; color:#334155; }}
    .sbox {{ display:flex; gap:8px; margin:14px 0 20px; flex-wrap:wrap; }}
    .sbox input {{ flex:1; min-width:220px; padding:8px 12px; font-size:14px; border:1px solid #cbd5e1; border-radius:6px; }}
    .sbox button {{ padding:8px 16px; font-size:14px; font-weight:600; background:#1d4ed8; color:#fff; border:none; border-radius:6px; cursor:pointer; }}
    h2 {{ font-size:15px; font-weight:700; color:#0f172a; border-bottom:1px solid #cbd5e1; padding-bottom:4px; margin:18px 0 10px; }}
    .gate-list {{ display:flex; flex-direction:column; gap:9px; }}
    .gate-item {{ padding:9px 12px; border:1px solid #e2e8f0; border-radius:6px; background:#fff; }}
    .gate-item:hover {{ border-color:#94a3b8; background:#f8fafc; }}
    .gate-top {{ display:flex; align-items:baseline; gap:8px; flex-wrap:wrap; }}
    .gate-title {{ font-size:15.5px; font-weight:700; text-decoration:none; }}
    .gate-title:hover {{ text-decoration:underline; }}
    .gate-cnt {{ font-size:12px; color:#64748b; }}
    .gate-desc {{ font-size:13px; color:#475569; margin-top:2px; }}
    .gate-subs {{ font-size:12px; color:#64748b; margin-top:3px; line-height:1.5; }}
    .adv {{ margin-top:22px; padding-top:12px; border-top:1px solid #e2e8f0; font-size:12.5px; color:#64748b; display:flex; gap:14px; flex-wrap:wrap; }}
    .adv a {{ color:#475569; text-decoration:none; }}
    .adv a:hover {{ color:#1d4ed8; text-decoration:underline; }}
  </style>
</head>
<body>
  <div class="cwrap">
    <h1>本機知識庫目錄（學問綱目版）</h1>
    <div class="intro">
      這裡依 <strong>8 大學問門、117 個學問子類</strong>整理本機資料（更新：{now_str}）。<br>
      原檔都留在原本的 <code>C:\\</code> 與 <code>F:\\</code> 資料夾中，不會搬動或修改；標示「待補」者為日後補館目標，內容採自動歸類、尚未逐一人工審核。
    </div>
    <form class="sbox" action="search.html" method="get">
      <input type="text" name="q" placeholder="輸入詩名、書名、課名或資料夾關鍵字搜尋..." required>
      <button type="submit">搜尋目錄</button>
    </form>
    <h2>請選擇想看的主題門</h2>
    <div class="gate-list">
      {"".join(cat_rows)}
    </div>
    <div class="adv">
      <span>進階／工程工具：</span>
      <a href="../coverage_report.html">覆蓋率報告</a>
      <a href="../hymn_1845_index.html">1,845 首表</a>
      <a href="../catalog_master.html">全倉總表</a>
      <a href="../static/index.html" target="_blank">全文搜尋台（需開本機伺服器）</a>
    </div>
  </div>
</body>
</html>
"""


def build_gate_sidebar(cat: dict, sub_counts: dict[str, int]) -> str:
    items = []
    for sub in cat["subs"]:
        cnt = sub_counts.get(sub["slug"], 0)
        badge, bcol = stock_badge(cnt)
        items.append(
            f'<div class="s-leaf">'
            f'<a href="../shell/sub_{sub["slug"]}.html" target="_top">{html.escape(sub["title"])}</a> '
            f'<span class="scnt" style="color:{bcol};font-weight:600;">[{badge}]</span> '
            f'<span class="scnt">({cnt:,})</span>'
            f'</div>'
        )
    return f"""<!DOCTYPE html>
<html lang="zh-Hant">
<head>
  <meta charset="UTF-8">
  <style>
    body {{ margin:0; padding:10px 10px 24px; font-family:"Microsoft JhengHei","PingFang TC",sans-serif; background:#f8fafc; color:#1e293b; }}
    .s-head {{ font-size:13px; font-weight:700; color:{cat['color']}; padding-bottom:6px; margin-bottom:8px; border-bottom:1px solid #cbd5e1; }}
    .s-leaf {{ margin:4px 0; padding:3px 4px; border-radius:4px; font-size:13px; }}
    .s-leaf:hover {{ background:#e2e8f0; }}
    a {{ color:#0f172a; text-decoration:none; font-weight:600; }}
    a:hover {{ text-decoration:underline; color:{cat['color']}; }}
    .scnt {{ font-size:11px; color:#64748b; }}
  </style>
</head>
<body>
  <div class="s-head">{html.escape(cat['title'])} · 學問子類</div>
  {"".join(items)}
</body>
</html>
"""


def build_gate_landing(cat: dict, sub_counts: dict[str, int]) -> str:
    urgent = f'<div class="todo-box"><strong>補館優先：</strong>{html.escape(cat["urgent_note"])}</div>' if cat.get("urgent_note") else ""
    first_nonempty = next((s["title"] for s in cat["subs"] if sub_counts.get(s["slug"], 0) > 0), cat["subs"][0]["title"])
    cards = []
    for idx, sub in enumerate(cat["subs"], 1):
        cnt = sub_counts.get(sub["slug"], 0)
        badge, bcol = stock_badge(cnt)
        see = f'<div class="sc-meta"><strong>另見：</strong>{html.escape(sub["see_also"])}</div>' if sub.get("see_also") else ""
        cards.append(
            f'<div class="sub-card">'
            f'<div class="sc-top">'
            f'<a href="../shell/sub_{sub["slug"]}.html" target="_top">{idx}. {html.escape(sub["title"])}</a>'
            f'<span class="sc-badge" style="color:{bcol};border-color:{bcol};">{badge}</span>'
            f'<span class="sc-cnt">（{cnt:,} 筆）</span>'
            f'</div>'
            f'<div class="sc-meta"><strong>細目：</strong>{html.escape(sub["detail"])}</div>'
            f'{see}'
            f'</div>'
        )
    return content_shell(
        f"{cat['title']}｜學問入門總覽",
        f'<a href="home.html">知識庫首頁</a><span>›</span><span>{html.escape(cat["title"])}</span>',
        f"""
        <div class="guide3" style="border-left-color:{cat['color']};">
          <div class="gtag" style="color:{cat['color']};">{html.escape(cat['title'])} · 門類說明</div>
          <div>{html.escape(cat['desc'])}</div>
          <div><strong>建議起點：</strong>可先點選「{html.escape(first_nonempty)}」，或從上方第二排子類直接進入；標示「待補」者為日後補館目標。</div>
        </div>
        {urgent}
        <style>
          .sub-card {{ border:1px solid #e2e8f0; border-radius:6px; padding:10px 14px; margin-bottom:9px; background:#f8fafc; }}
          .sub-card:hover {{ border-color:{cat['color']}; background:#fff; }}
          .sc-top {{ display:flex; align-items:center; gap:8px; flex-wrap:wrap; }}
          .sc-top a {{ font-size:15px; font-weight:700; color:{cat['color']}; text-decoration:none; }}
          .sc-top a:hover {{ text-decoration:underline; }}
          .sc-badge {{ font-size:11px; font-weight:700; border:1px solid; padding:0 5px; border-radius:4px; }}
          .sc-cnt {{ font-size:12px; color:#64748b; }}
          .sc-meta {{ font-size:12.5px; color:#475569; margin-top:3px; }}
        </style>
        {"".join(cards)}
        """,
    )


def build_view_html() -> str:
    return """<!DOCTYPE html>
<html lang="zh-Hant">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>教材閱讀與播放台</title>
  <style>
    body { margin:0; font-family:"Microsoft JhengHei","PingFang TC",sans-serif; font-size:14px; background:#fff; color:#1e293b; }
    .vbar { background:#f8fafc; border-bottom:1px solid #cbd5e1; padding:9px 14px; display:flex; align-items:center; gap:8px; flex-wrap:wrap; }
    .vbtn { display:inline-block; padding:5px 11px; border-radius:5px; font-size:13px; font-weight:600; text-decoration:none; cursor:pointer; border:1px solid #cbd5e1; background:#fff; color:#0f172a; }
    .vbtn:hover { background:#e2e8f0; }
    .vback { background:#1d4ed8; color:#fff; border-color:#1d4ed8; }
    .vback:hover { background:#1e40af; }
    .vnav { display:inline-flex; align-items:center; gap:6px; margin-left:6px; }
    .vcnt { font-size:13px; font-weight:700; color:#b45309; min-width:54px; text-align:center; }
    .vbtn.disabled { opacity:0.4; pointer-events:none; }
    .vwrap { max-width:1020px; margin:12px auto; padding:0 16px 32px; }
    .vcrumb { font-size:12px; color:#64748b; margin-bottom:4px; }
    .vgrp { display:inline-block; font-size:11.5px; color:#b45309; background:#fef3c7; padding:1px 7px; border-radius:4px; margin-bottom:6px; font-weight:600; }
    h1 { margin:0 0 10px; font-size:17.5px; font-weight:700; word-break:break-word; }
    .stage { border:1px solid #e2e8f0; border-radius:8px; background:#f8fafc; padding:12px; text-align:center; }
    .stage img { max-width:100%; max-height:76vh; height:auto; border-radius:4px; }
    .stage video { max-width:100%; max-height:74vh; background:#000; border-radius:4px; }
    .stage audio { width:100%; max-width:620px; margin:20px auto; }
    .stage iframe { width:100%; height:76vh; border:1px solid #cbd5e1; background:#fff; border-radius:4px; }
    .vnote { font-size:13px; color:#475569; margin:14px auto; max-width:580px; line-height:1.6; }
  </style>
</head>
<body>
  <div class="vbar">
    <a id="backBtn" href="home.html" class="vbtn vback">← 返回目錄</a>
    <span id="navBox" class="vnav" style="display:none;">
      <a id="prevBtn" href="#" class="vbtn">‹ 上一張</a>
      <span id="cntLbl" class="vcnt">1 / 1</span>
      <a id="nextBtn" href="#" class="vbtn">下一張 ›</a>
    </span>
    <a id="openBtn" href="#" target="_blank" class="vbtn">↗ 在新分頁開啟原檔</a>
    <a href="home.html" class="vbtn" style="margin-left:auto;">知識庫首頁</a>
  </div>
  <div class="vwrap">
    <div id="crumb" class="vcrumb"></div>
    <div id="grpBadge" class="vgrp" style="display:none;"></div>
    <h1 id="title">載入中...</h1>
    <div id="stage" class="stage"></div>
  </div>
  <script>
    (function(){
      var p = new URLSearchParams(location.search);
      var pl = p.get('pl') || '';
      var g = p.get('g') || '';
      var idx = parseInt(p.get('i') || '0', 10) || 0;

      function renderItem(src, title, ext, back, crumb, list, grpName, extra) {
        document.title = title + '｜知識庫';
        document.getElementById('title').textContent = title;
        document.getElementById('crumb').textContent = crumb;
        document.getElementById('backBtn').href = back || 'home.html';
        document.getElementById('openBtn').href = src || '#';

        if (list && list.length > 0) {
          var nav = document.getElementById('navBox');
          nav.style.display = 'inline-flex';
          var isAudioVid = (grpName === 'audio' || grpName === 'video');
          var pb = document.getElementById('prevBtn');
          var nb = document.getElementById('nextBtn');
          pb.textContent = isAudioVid ? '‹ 上一則' : '‹ 上一張';
          nb.textContent = isAudioVid ? '下一則 ›' : '下一張 ›';
          document.getElementById('cntLbl').textContent = (idx + 1) + ' / ' + list.length;

          if (idx > 0) {
            pb.href = 'view.html?pl=' + encodeURIComponent(pl) + '&g=' + encodeURIComponent(g) + '&i=' + (idx - 1);
            pb.classList.remove('disabled');
          } else {
            pb.href = '#'; pb.classList.add('disabled');
          }
          if (idx < list.length - 1) {
            nb.href = 'view.html?pl=' + encodeURIComponent(pl) + '&g=' + encodeURIComponent(g) + '&i=' + (idx + 1);
            nb.classList.remove('disabled');
          } else {
            nb.href = '#'; nb.classList.add('disabled');
          }
          document.addEventListener('keydown', function(ev) {
            if (ev.key === 'ArrowLeft' && idx > 0) location.href = pb.href;
            if (ev.key === 'ArrowRight' && idx < list.length - 1) location.href = nb.href;
          });
          var badge = document.getElementById('grpBadge');
          var grpLabels = { img_pdf:'圖片／PDF 序列（不混音訊與簡報）', ppt:'簡報序列（右欄投影片翻頁）', web:'網頁整頁閱讀（含原夾附圖）', audio:'音訊連續播放序列', video:'影片播放序列', doc:'文件／文字與 MIDI 序列' };
          badge.textContent = grpLabels[grpName] || grpName;
          badge.style.display = 'inline-block';
        }

        var st = document.getElementById('stage');
        st.innerHTML = '';
        if (!src) { st.innerHTML = '<div class="vnote">找不到檔案路徑，請返回目錄重新選擇。</div>'; return; }

        var slides = extra && extra.slides ? extra.slides : [];
        var textPrev = extra && extra.text ? extra.text : '';
        var linkInfo = extra && extra.link ? extra.link : null;

        if (linkInfo) {
          var lbox = document.createElement('div');
          lbox.style.cssText = 'text-align:left;background:#fffbeb;border:1px solid #fde68a;border-radius:6px;padding:10px 14px;margin-bottom:12px;font-size:13px;';
          var lhead = linkInfo.kind === 'youtube' ? '本機文件含 YouTube 連結（未連網下載）' : '本機文件含小紅書連結／摘錄（僅本地摘錄，未連網抓取）';
          var lmsg = linkInfo.mode === 'local_video' ? '同夾已有本機影片檔，可直接在目錄播放。' : (linkInfo.mode === 'local_img_or_html' ? '同夾已有本機圖片／網頁，可直接在目錄預覽。' : (linkInfo.kind === 'youtube' ? '本機無影片檔，需連網才看得到。' : '僅本地摘錄，未連網抓取。'));
          var urlsHtml = (linkInfo.urls || []).map(function(u){ return '<div><a href="' + u + '" target="_blank" style="color:#1d4ed8;word-break:break-all;">' + u + '</a></div>'; }).join('');
          lbox.innerHTML = '<strong style="color:#b45309;">' + lhead + '</strong><div style="margin:4px 0;color:#475569;">' + lmsg + '</div>' + urlsHtml;
          st.appendChild(lbox);
        }

        if ((ext === 'ppt' || ext === 'pptx') && slides.length > 0) {
          var sIdx = 0;
          var sBar = document.createElement('div');
          sBar.style.cssText = 'display:flex;align-items:center;justify-content:center;gap:10px;margin-bottom:10px;';
          var sPrev = document.createElement('button'); sPrev.className = 'vbtn'; sPrev.textContent = '‹ 上一頁投影片';
          var sLbl = document.createElement('span'); sLbl.className = 'vcnt';
          var sNext = document.createElement('button'); sNext.className = 'vbtn'; sNext.textContent = '下一頁投影片 ›';
          var sImg = document.createElement('img');
          function showSlide(n) {
            if (n < 0) n = 0;
            if (n >= slides.length) n = slides.length - 1;
            sIdx = n;
            sImg.src = slides[sIdx];
            sLbl.textContent = (sIdx + 1) + ' / ' + slides.length + ' 頁';
            sPrev.disabled = (sIdx === 0);
            sNext.disabled = (sIdx === slides.length - 1);
          }
          sPrev.onclick = function(){ showSlide(sIdx - 1); };
          sNext.onclick = function(){ showSlide(sIdx + 1); };
          document.addEventListener('keydown', function(ev){
            if (ev.key === 'ArrowLeft') showSlide(sIdx - 1);
            if (ev.key === 'ArrowRight') showSlide(sIdx + 1);
          });
          sBar.appendChild(sPrev); sBar.appendChild(sLbl); sBar.appendChild(sNext);
          st.appendChild(sBar);
          st.appendChild(sImg);
          showSlide(0);
        } else if (['jpg','jpeg','png','webp','gif'].indexOf(ext) >= 0) {
          var img = document.createElement('img'); img.src = src; img.alt = title; st.appendChild(img);
        } else if (ext === 'pdf' || ext === 'htm' || ext === 'html') {
          var ifr = document.createElement('iframe'); ifr.src = src; st.appendChild(ifr);
          var tip = document.createElement('div'); tip.className = 'vnote';
          tip.textContent = (ext === 'pdf')
            ? '若本機 PDF 被翻譯擴充攔截而未顯示，請點上方「↗ 在新分頁開啟原檔」，或在擴充設定開啟「允許存取檔案網址」。'
            : '此頁附圖在原資料夾（_files），未拆檔；若預覽空白可點上方「↗ 在新分頁開啟原檔」。';
          st.appendChild(tip);
        } else if (ext === 'mp4' || ext === 'webm') {
          var vid = document.createElement('video'); vid.src = src; vid.controls = true; st.appendChild(vid);
        } else if (ext === 'mp3' || ext === 'wav' || ext === 'm4a') {
          var aud = document.createElement('audio'); aud.src = src; aud.controls = true; st.appendChild(aud);
        } else if (ext === 'mid') {
          st.innerHTML = '<div class="vnote"><strong>MIDI 樂譜檔 (.mid)</strong><br>瀏覽器無法原生播放 .mid，需用本機程式開啟／下載，請點上方「↗ 在新分頁開啟原檔」。</div>';
        } else if (textPrev) {
          var pre = document.createElement('pre');
          pre.style.cssText = 'text-align:left;white-space:pre-wrap;word-break:break-word;background:#fff;border:1px solid #cbd5e1;padding:14px;border-radius:6px;max-height:70vh;overflow:auto;font-family:inherit;font-size:13.5px;line-height:1.6;';
          pre.textContent = textPrev;
          st.appendChild(pre);
        } else {
          var noteDiv = document.createElement('div');
          noteDiv.className = 'vnote';
          noteDiv.innerHTML = '<strong>' + ext.toUpperCase() + ' 檔案</strong><br>此檔尚未有右欄文字／投影片快取，請點上方「↗ 在新分頁開啟原檔」以本機程式開啟。';
          st.appendChild(noteDiv);
        }
      }

      if (pl) {
        var sc = document.createElement('script'); sc.src = pl + '.js';
        sc.onload = function() {
          var data = window.KH_PL || {};
          var list = (data.groups || {})[g] || [];
          if (idx < 0) idx = 0;
          if (idx >= list.length) idx = Math.max(0, list.length - 1);
          var it = list[idx] || [];
          renderItem(it[0] || '', it[1] || '未命名教材', (it[2] || '').toLowerCase(), data.back || 'home.html', data.crumb || '', list, g, {slides: it[3] || [], text: it[4] || '', link: it[5] || null});
        };
        sc.onerror = function() { renderItem('', '載入播放清單失敗', '', 'home.html', '', null, '', null); };
        document.body.appendChild(sc);
      } else {
        renderItem(p.get('src') || '', p.get('title') || '未命名教材', (p.get('ext') || '').toLowerCase(), p.get('back') || 'home.html', p.get('crumb') || '', null, '', null);
      }
    })();
  </script>
</body>
</html>
"""


def build_search_html() -> str:
    opts = ['<option value="all">全部主題（先搜資料夾）</option>'] + [
        f'<option value="{c["slug"]}">{html.escape(c["title"])}（含檔名）</option>' for c in GATES
    ]
    return f"""<!DOCTYPE html>
<html lang="zh-Hant">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>離線目錄搜尋</title>
  <style>
    body {{ margin:0; font-family:"Microsoft JhengHei","PingFang TC",sans-serif; font-size:14px; background:#fff; color:#1e293b; }}
    .cwrap {{ max-width:960px; margin:14px auto; padding:0 16px 36px; }}
    h1 {{ margin:0 0 8px; font-size:18px; font-weight:700; border-bottom:1px solid #cbd5e1; padding-bottom:5px; }}
    .sform {{ display:flex; gap:8px; flex-wrap:wrap; margin:10px 0 14px; }}
    .sform input {{ flex:1; min-width:200px; padding:7px 10px; font-size:14px; border:1px solid #cbd5e1; border-radius:6px; }}
    .sform select {{ padding:7px 10px; font-size:13.5px; border:1px solid #cbd5e1; border-radius:6px; background:#fff; }}
    .sform button {{ padding:7px 14px; font-size:13.5px; font-weight:600; background:#1d4ed8; color:#fff; border:none; border-radius:6px; cursor:pointer; }}
    .meta {{ font-size:12.5px; color:#64748b; margin-bottom:10px; }}
    .res-list {{ display:flex; flex-direction:column; gap:7px; }}
    .rrow {{ padding:8px 10px; border:1px solid #e2e8f0; border-radius:6px; background:#f8fafc; }}
    .rrow:hover {{ border-color:#94a3b8; background:#f1f5f9; }}
    .rtitle {{ font-size:14px; font-weight:600; }}
    .rtitle a {{ color:#0645ad; text-decoration:none; }}
    .rtitle a:hover {{ text-decoration:underline; }}
    .rsub {{ font-size:12px; color:#64748b; margin-top:2px; }}
  </style>
</head>
<body>
  <div class="cwrap">
    <h1>離線目錄搜尋</h1>
    <div style="font-size:12.5px;color:#64748b;margin-bottom:8px;"><a href="home.html" style="color:#0645ad;text-decoration:none;">← 返回知識庫首頁</a></div>
    <form class="sform" method="get" action="search.html">
      <input id="qInput" type="text" name="q" placeholder="輸入關鍵字（詩名、書名、主題、檔名）...">
      <select id="catSel" name="cat">{"".join(opts)}</select>
      <select id="kindSel" name="kind">
        <option value="all">全部種類</option>
        <option value="video">影片 (MP4/MKV/WEBM)</option>
        <option value="image">圖片 (JPG/PNG/WEBP/GIF)</option>
        <option value="pdf">PDF</option>
        <option value="audio">音訊 (MP3/WAV/M4A)</option>
        <option value="other">簡報 / 網頁 / 文件</option>
      </select>
      <button type="submit">搜尋</button>
    </form>
    <div id="status" class="meta">輸入關鍵字即可搜尋（支援 file:// 免伺服器使用；選單一主題可依種類篩選單檔）。</div>
    <div id="results" class="res-list"></div>
  </div>
  <script src="search_folders.js"></script>
  <script>
    (function(){{
      var p = new URLSearchParams(location.search);
      var q = (p.get('q') || '').trim();
      var cat = p.get('cat') || 'all';
      var kind = p.get('kind') || 'all';
      document.getElementById('qInput').value = q;
      document.getElementById('catSel').value = cat;
      document.getElementById('kindSel').value = kind;
      if (!q && (cat === 'all' || kind === 'all')) return;

      var ql = q.toLowerCase();
      var out = [];
      var folders = window.KH_FOLDERS || [];
      if (q) {{
        for (var i = 0; i < folders.length; i++) {{
          var f = folders[i];
          if (cat !== 'all' && f[0] !== cat) continue;
          if ((f[4] + ' ' + f[5] + ' ' + f[3]).toLowerCase().indexOf(ql) >= 0) {{
            out.push({{ catTitle:f[1], subTitle:f[3], title:f[4], path:f[5], cnt:f[6], href:f[7] }});
            if (out.length >= 120) break;
          }}
        }}
      }}
      function extKind(extUpper) {{
        var e = (extUpper || '').toLowerCase();
        if (e === 'mp4' || e === 'mkv' || e === 'avi' || e === 'webm') return 'video';
        if (e === 'jpg' || e === 'jpeg' || e === 'png' || e === 'webp' || e === 'gif') return 'image';
        if (e === 'pdf') return 'pdf';
        if (e === 'mp3' || e === 'wav' || e === 'm4a') return 'audio';
        return 'other';
      }}
      var kindLabelMap = {{all:'全部種類', video:'影片', image:'圖片', pdf:'PDF', audio:'音訊', other:'簡報/網頁/文件'}};
      function esc(s){{ return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;'); }}
      function render(fileHits) {{
        var st = document.getElementById('status');
        var box = document.getElementById('results');
        var qTxt = q ? ('關鍵字「' + q + '」') : '無關鍵字';
        var kTxt = kind !== 'all' ? (' · 種類「' + (kindLabelMap[kind] || kind) + '」') : '';
        var tail = (cat === 'all')
          ? (kind !== 'all' ? '（目前「全部主題」僅搜資料夾；要依種類篩單檔請先選主題門類）' : '（切換主題下拉可進一步搜該主題內所有檔名）')
          : ('、' + fileHits.length + ' 個檔案（最多各顯示 120 筆）');
        st.textContent = qTxt + kTxt + '：找到 ' + out.length + ' 個資料夾' + tail;
        if (!out.length && !fileHits.length) {{ box.innerHTML = '<div class="meta">沒有符合的項目。</div>'; return; }}
        var htmlParts = [];
        out.forEach(function(d){{
          htmlParts.push('<div class="rrow"><div class="rtitle">📁 <a href="' + d.href + '">' + esc(d.title) + '</a></div><div class="rsub">' + esc(d.catTitle) + ' › ' + esc(d.subTitle) + ' ｜ ' + esc(d.path) + '（' + d.cnt + ' 筆）</div></div>');
        }});
        fileHits.forEach(function(x){{
          var vurl = 'view.html?src=' + encodeURIComponent(x[5]) + '&title=' + encodeURIComponent(x[1]) + '&ext=' + encodeURIComponent(x[2].toLowerCase()) + '&back=' + encodeURIComponent(x[4]) + '&crumb=' + encodeURIComponent(x[3]);
          htmlParts.push('<div class="rrow"><div class="rtitle">📄 <a href="' + vurl + '">' + esc(x[1]) + '</a></div><div class="rsub">' + esc(x[2]) + ' ｜ 資料夾：<a href="' + x[4] + '">' + esc(x[3]) + '</a></div></div>');
        }});
        box.innerHTML = htmlParts.join('');
      }}
      if (cat === 'all') {{ render([]); }}
      else {{
        var sc = document.createElement('script');
        sc.src = 'idx_' + cat + '.js';
        sc.onload = function(){{
          var files = window.KH_FILES || [];
          var hits = [];
          for (var j = 0; j < files.length; j++) {{
            var it = files[j];
            if (kind !== 'all' && extKind(it[2]) !== kind) continue;
            if (ql && (it[1] + ' ' + it[3]).toLowerCase().indexOf(ql) < 0) continue;
            hits.push(it);
            if (hits.length >= 120) break;
          }}
          render(hits);
        }};
        sc.onerror = function(){{ render([]); }};
        document.body.appendChild(sc);
      }}
    }})();
  </script>
</body>
</html>
"""


def build_sidebar_html(sub_title: str, tree_html: str) -> str:
    return f"""<!DOCTYPE html>
<html lang="zh-Hant">
<head>
  <meta charset="UTF-8">
  <style>
    body {{ margin:0; padding:10px 10px 24px; font-family:"Microsoft JhengHei","PingFang TC",sans-serif; background:#f8fafc; color:#1e293b; }}
    .s-head {{ font-size:13px; font-weight:700; color:#0f172a; padding-bottom:6px; margin-bottom:8px; border-bottom:1px solid #cbd5e1; }}
    .s-grp, .s-leaf {{ margin:3px 0; }}
    summary {{ cursor:pointer; list-style:none; padding:3px 4px; border-radius:4px; }}
    summary::-webkit-details-marker {{ display:none; }}
    summary:hover, .s-leaf:hover {{ background:#e2e8f0; }}
    .s-sub {{ padding-left:10px; border-left:2px solid #cbd5e1; margin-left:4px; }}
    a {{ color:#1e40af; text-decoration:none; word-break:break-word; }}
    a:hover {{ text-decoration:underline; }}
    .scnt {{ font-size:11px; color:#64748b; }}
    .d1 > summary a, .d1.s-leaf a {{ font-size:13.5px; font-weight:600; color:#0f172a; }}
    .d2 > summary a, .d2.s-leaf a {{ font-size:12.5px; font-weight:500; color:#1d4ed8; }}
    .d3 > summary a, .d3.s-leaf a {{ font-size:12px; font-weight:400; color:#047857; }}
    .d4 > summary a, .d4.s-leaf a {{ font-size:11.5px; font-weight:400; color:#6d28d9; }}
  </style>
  <script>
    function closeMobileMap() {{
      try {{
        var sf = parent.document.getElementById('sf');
        if (sf && sf.classList.contains('open')) sf.classList.remove('open');
      }} catch(e) {{}}
    }}
  </script>
</head>
<body>
  <div class="s-head">{html.escape(sub_title)} · 資料夾地圖</div>
  {tree_html or '<div style="font-size:12px;color:#64748b;">本子類目前無資料夾（待補或直接於右欄列出）。</div>'}
</body>
</html>
"""


def insert_into_tree(root_node: dict, rel_parts: tuple[str, ...], item: dict):
    k = item_kind(item.get("ext", ""))
    node = root_node
    for part in rel_parts[:4]:
        if part not in node["dirs"]:
            node["dirs"][part] = {
                "dirs": {},
                "files": [],
                "count": 0,
                "sample_files": [],
                "kind_counts": {"video": 0, "image": 0, "pdf": 0, "audio": 0, "other": 0},
            }
        node = node["dirs"][part]
        node["count"] += 1
        node["kind_counts"][k] = node["kind_counts"].get(k, 0) + 1
        if len(node["sample_files"]) < 5:
            node["sample_files"].append(item)
    node["files"].append(item)


def render_sub_tree(
    cat: dict,
    sub: dict,
    tree_node: dict,
    path_tuple: tuple[str, ...],
    parents: list[tuple[str, str]],
    roots: dict,
    depth: int,
    folder_index: list,
    cat_file_index: list,
    local_links_map: dict[int, dict],
) -> tuple[str, str, int]:
    children: dict = tree_node["dirs"]
    files: list[dict] = tree_node["files"]
    total_cnt = tree_node["count"]

    if path_tuple:
        pid = node_page_id(sub["slug"], path_tuple)
        my_href = f"{pid}.html"
        cur_title = path_tuple[-1]
        folder_index.append([cat["slug"], cat["title"], sub["slug"], sub["title"], cur_title, " / ".join(path_tuple), total_cnt, my_href])
    else:
        pid = f"sub_{sub['slug']}"
        my_href = f"{pid}.html"
        cur_title = sub["title"]

    crumbs = [
        '<a href="home.html">知識庫首頁</a>',
        f'<a href="cat_{cat["slug"]}.html">{html.escape(cat["title"])}</a>',
        f'<a href="sub_{sub["slug"]}.html">{html.escape(sub["title"])}</a>',
    ]
    crumb_texts = [cat["title"], sub["title"]]
    for p_t, p_h in parents:
        crumbs.append(f'<a href="{p_h}">{html.escape(p_t)}</a>')
        crumb_texts.append(p_t)
    if path_tuple:
        crumbs.append(html.escape(cur_title))
        crumb_texts.append(cur_title)
    crumb_html = "<span>›</span>".join(crumbs)
    crumb_plain = " › ".join(crumb_texts)

    if sub["slug"] == "hymn-chinese-books" and depth == 0:
        sorted_child_names = sorted(children.keys(), key=lambda k: (1 if k.lower() == "music" else 0, k))
    else:
        sorted_child_names = sorted(children.keys())

    child_entries = []
    sidebar_children_html = []
    for cname in sorted_child_names:
        cnode = children[cname]
        c_side, c_href, c_cnt = render_sub_tree(
            cat, sub, cnode, (*path_tuple, cname), [*parents, (cur_title, my_href)] if path_tuple else [],
            roots, depth + 1, folder_index, cat_file_index, local_links_map,
        )
        child_entries.append((cname, c_href, c_cnt, cnode["sample_files"], cnode["kind_counts"]))
        sidebar_children_html.append(c_side)

    page_size = 80
    num_file_pages = max(1, (len(files) + page_size - 1) // page_size)

    grouped: dict[str, list[tuple[dict, int, bool, bool, dict | None]]] = {
        "img_pdf": [], "ppt": [], "web": [], "audio": [], "video": [], "doc": []
    }
    pl_groups: dict[str, list] = {
        "img_pdf": [], "ppt": [], "web": [], "audio": [], "video": [], "doc": []
    }
    for it in files:
        gk = media_group_key(it["ext"])
        full_p = item_full_path(it, roots)
        uri = to_file_uri(full_p)
        ext_clean = (it["ext"] or "").lower().lstrip(".")
        slides = get_ppt_slides_rel(full_p) if gk == "ppt" else []
        text_prev = ""
        if gk == "doc" and ext_clean in {"txt", "md", "doc", "docx"}:
            t = (it.get("transcript_or_text") or "").strip()
            if not t and ext_clean in {"txt", "md"}:
                try:
                    fp = Path(full_p)
                    if fp.exists() and fp.stat().st_size <= 262_144:
                        t = fp.read_text(encoding="utf-8", errors="ignore").strip()
                except Exception:
                    t = ""
            if t:
                text_prev = t[:4000]
        linfo = local_links_map.get(it.get("id"))
        idx_in_grp = len(pl_groups[gk])
        pl_groups[gk].append([uri, it["title"], ext_clean, slides, text_prev, linfo])
        grouped[gk].append((it, idx_in_grp, bool(slides), bool(text_prev), linfo))
        cat_file_index.append([sub["slug"], it["title"], (ext_clean or "FILE").upper(), cur_title, my_href, uri])

    pl_id = f"pl_{pid}"
    if files and len(files) <= 200:
        (DIR_OUT / f"{pl_id}.js").write_text(
            "window.KH_PL=" + json.dumps({"back": my_href, "crumb": crumb_plain, "groups": pl_groups}, ensure_ascii=False, separators=(",", ":")) + ";",
            encoding="utf-8",
        )

    if depth == 0:
        badge, bcol = stock_badge(total_cnt)
        see = f'<div><strong>另見：</strong>{html.escape(sub["see_also"])}</div>' if sub.get("see_also") else ""
        if total_cnt == 0:
            guide_html = (
                f'<div class="todo-box"><strong>待補：這是以後補館目標</strong>（目前尚未收錄對應檔案）。</div>'
                f'<div class="guide3" style="border-left-color:{cat["color"]};">'
                f'<div class="gtag" style="color:{cat["color"]};">子類細目（{html.escape(sub["title"])}）</div>'
                f'<div><strong>細目：</strong>{html.escape(sub["detail"])}</div>{see}</div>'
            )
        else:
            guide_html = (
                f'<div class="guide3" style="border-left-color:{cat["color"]};">'
                f'<div class="gtag" style="color:{cat["color"]};">自動歸類，待人工確認 ｜ 庫況：<span style="color:{bcol};">{badge}</span>（{total_cnt:,} 筆）</div>'
                f'<div><strong>細目：</strong>{html.escape(sub["detail"])}</div>'
                f'{see}'
                f'<div><strong>建議起點：</strong>點下方第一個資料夾或左側地圖開始瀏覽。</div>'
                f'</div>'
            )
    else:
        types_summary = [f"{MEDIA_GROUP_LABELS[gk][1]} {len(grouped[gk])} 筆" for gk in ("img_pdf", "ppt", "web", "audio", "video", "doc") if grouped[gk]]
        if child_entries:
            types_summary.append(f"子資料夾 {len(child_entries)} 個")
        type_str = "、".join(types_summary) or "空資料夾"
        cta_html = ""
        if files and len(files) <= 200:
            has_imgs = any((x[0]["ext"] or "").lower() in IMG_EXTS for x in grouped["img_pdf"])
            has_pdfs = any((x[0]["ext"] or "").lower() in PDF_EXTS for x in grouped["img_pdf"])
            if has_imgs:
                start_tip = "點下方縮圖，同一頁放大瀏覽（支援 ‹ › 與鍵盤 ← →）。"
                cta_html = ""
            elif has_pdfs:
                first_pdf_idx = next(x[1] for x in grouped["img_pdf"] if (x[0]["ext"] or "").lower() in PDF_EXTS)
                start_tip = "從第 1 份 PDF 開始閱讀。"
                cta_html = f'<a class="play-cta" href="view.html?pl={pl_id}&amp;g=img_pdf&amp;i={first_pdf_idx}">▶ 開啟 PDF 連續瀏覽</a>'
            elif grouped["ppt"]:
                start_tip = f'從第 1 份簡報開始翻頁預覽（共 {len(grouped["ppt"])} 份）。'
                cta_html = f'<a class="play-cta" href="view.html?pl={pl_id}&amp;g=ppt&amp;i=0">▶ 開啟簡報右欄預覽（共 {len(grouped["ppt"])} 份）</a>'
            elif grouped["web"]:
                start_tip = f'從第 1 份網頁開始整頁閱讀（共 {len(grouped["web"])} 頁，附圖保留在原夾）。'
                cta_html = f'<a class="play-cta" href="view.html?pl={pl_id}&amp;g=web&amp;i=0">▶ 開啟網頁整頁閱讀（共 {len(grouped["web"])} 頁）</a>'
            elif grouped["video"]:
                start_tip = f'從第 1 則影片開始播放（共 {len(grouped["video"])} 則）。'
                cta_html = f'<a class="play-cta" href="view.html?pl={pl_id}&amp;g=video&amp;i=0">▶ 從第 1 則影片開始播放（共 {len(grouped["video"])} 則）</a>'
            elif grouped["audio"]:
                start_tip = f'從第 1 首音訊開始連續播放（共 {len(grouped["audio"])} 首）。'
                cta_html = f'<a class="play-cta" href="view.html?pl={pl_id}&amp;g=audio&amp;i=0">▶ 從第 1 首音訊開始播放（共 {len(grouped["audio"])} 首）</a>'
            else:
                start_tip = "點下方任一檔案查看文字或原檔開啟方式。"
        elif child_entries:
            start_tip = f'可先點進下方第一個子資料夾「{html.escape(child_entries[0][0])}」。'
        else:
            start_tip = "點下方任一檔案開啟預覽或原檔。"

        guide_html = (
            f'<div class="guide3" style="border-left-color:{cat["color"]};">'
            f'<div class="gtag" style="color:{cat["color"]};">自動整理，待人工確認</div>'
            f'<div><strong>1. 這夾是什麼：</strong>{html.escape(cur_title)}（隸屬「{html.escape(sub["title"])}」，共 {total_cnt:,} 筆）。</div>'
            f'<div><strong>2. 含哪幾種檔：</strong>{html.escape(type_str)}。</div>'
            f'<div><strong>3. 建議起點：</strong>{start_tip}</div>'
            f'</div>' + cta_html
        )

    folder_wall_html = ""
    if child_entries:
        f_rows = []
        for cname, c_href, c_cnt, c_samples, c_kc in child_entries:
            th = pick_thumb_html(c_samples, roots)
            ksum = format_kind_summary(c_kc)
            f_rows.append(
                f'<div class="wrow"><a href="{c_href}" class="wthumb">{th}</a>'
                f'<div class="winfo"><div class="wtitle"><a href="{c_href}">{html.escape(cname)}</a></div>'
                f'<div class="wsub">資料夾 ｜ 共 {c_cnt:,} 筆（{html.escape(ksum)}）</div></div></div>'
            )
        folder_wall_html = f'<div class="wall" style="margin-bottom:16px;">{"".join(f_rows)}</div>'

    file_kind_counts = Counter(item_kind(it.get("ext", "")) for it in files)
    filter_bar_html = ""
    if files:
        kind_btns = [
            ("all", "全部", len(files)),
            ("video", "影片", file_kind_counts["video"]),
            ("image", "圖片", file_kind_counts["image"]),
            ("pdf", "PDF", file_kind_counts["pdf"]),
            ("audio", "音訊", file_kind_counts["audio"]),
            ("other", "簡報網頁文件", file_kind_counts["other"]),
        ]
        btns_html = []
        for kcode, klabel, kcnt in kind_btns:
            cls = "kf-btn active" if kcode == "all" else ("kf-btn zero" if kcnt == 0 else "kf-btn")
            btns_html.append(
                f'<button type="button" class="{cls}" data-kind="{kcode}" onclick="applyKindFilter(\'{kcode}\')">'
                f'{klabel} ({kcnt:,})</button>'
            )
        default_st = f"本夾直屬檔案共 {len(files):,} 筆" + ("（跨分頁篩選）" if len(files) > 200 else "")
        filter_bar_html = (
            f'<div id="kFilterBar" class="kfilter-bar">'
            f'<span class="kf-lbl">篩選種類：</span>{"".join(btns_html)}'
            f'<span id="kfStatus" class="kf-cnt" data-default="{default_st}">{default_st}</span>'
            f'</div>'
        )

    if len(files) <= 200:
        # Separate pure images (thumbnail grid + same-page Lightbox, 80/page) from PDFs & other media
        img_entries = [x for x in grouped["img_pdf"] if (x[0]["ext"] or "").lower() in IMG_EXTS]
        pdf_entries = [x for x in grouped["img_pdf"] if (x[0]["ext"] or "").lower() in PDF_EXTS]

        other_sec_parts = []
        if pdf_entries:
            p_rows = []
            for it, idx_in_grp, has_slides, has_text, linfo in pdf_entries:
                th = pick_thumb_html([it], roots)
                vhref = f"view.html?pl={pl_id}&g=img_pdf&i={idx_in_grp}"
                p_rows.append(
                    f'<div class="wrow kh-item" data-kind="pdf"><a href="{html.escape(vhref)}" class="wthumb">{th}</a>'
                    f'<div class="winfo"><div class="wtitle"><a href="{html.escape(vhref)}">{html.escape(it["title"])}</a></div>'
                    f'<div class="wsub">PDF ｜ 右欄閱讀 PDF（或新分頁開原檔）</div></div></div>'
                )
            other_sec_parts.append(f'<div class="kh-sec"><div class="grp-head">PDF 文件（{len(pdf_entries)}）</div><div class="wall">{"".join(p_rows)}</div></div>')

        for gk in ("ppt", "web", "video", "audio", "doc"):
            grp_items = grouped[gk]
            if not grp_items:
                continue
            rows_html = []
            for it, idx_in_grp, has_slides, has_text, linfo in grp_items:
                th = pick_thumb_html([it], roots)
                ext_raw = (it["ext"] or "").lower()
                ext_lbl = ext_raw.upper().lstrip(".") or "FILE"
                dk = item_kind(ext_raw)
                vhref = f"view.html?pl={pl_id}&g={gk}&i={idx_in_grp}"
                note = ext_action_note(ext_raw, has_slides=has_slides, has_text=has_text)
                if linfo:
                    tag = "YouTube連結" if linfo["kind"] == "youtube" else "小紅書摘錄"
                    note = f"{tag}（{linfo['mode']}）｜ {note}"
                rows_html.append(
                    f'<div class="wrow kh-item" data-kind="{dk}"><a href="{html.escape(vhref)}" class="wthumb">{th}</a>'
                    f'<div class="winfo"><div class="wtitle"><a href="{html.escape(vhref)}">{html.escape(it["title"])}</a></div>'
                    f'<div class="wsub">{html.escape(ext_lbl)} ｜ {html.escape(note)}</div></div></div>'
                )
            other_sec_parts.append(f'<div class="kh-sec"><div class="grp-head">{html.escape(MEDIA_GROUP_LABELS[gk][0])}（{len(grp_items)}）</div><div class="wall">{"".join(rows_html)}</div></div>')

        img_page_size = 80
        num_img_pages = max(1, (len(img_entries) + img_page_size - 1) // img_page_size)
        for ip in range(num_img_pages):
            p_href = my_href if ip == 0 else f"{my_href[:-5]}_p{ip + 1}.html"
            img_chunk = img_entries[ip * img_page_size : (ip + 1) * img_page_size]
            img_pager = ""
            if num_img_pages > 1:
                p_links = [
                    f'<span class="cur">{i + 1}</span>' if i == ip
                    else f'<a href="{my_href if i == 0 else my_href[:-5] + "_p" + str(i + 1) + ".html"}">{i + 1}</a>'
                    for i in range(num_img_pages)
                ]
                img_pager = f'<div class="pager">圖片頁次：{"".join(p_links)}（每頁 {img_page_size} 張）</div>'

            img_grid_html = ""
            if img_chunk:
                prev_p = "" if ip == 0 else (my_href if ip == 1 else f"{my_href[:-5]}_p{ip}.html")
                next_p = f"{my_href[:-5]}_p{ip + 2}.html" if ip + 1 < num_img_pages else ""
                lb_cfg = json.dumps({"offset": ip * img_page_size, "total": len(img_entries), "prevPage": prev_p, "nextPage": next_p})
                icards = []
                for local_i, (it, idx_in_grp, _, _, _) in enumerate(img_chunk):
                    uri = to_file_uri(item_full_path(it, roots))
                    icards.append(
                        f'<div class="icard kh-item" data-kind="image" data-src="{html.escape(uri)}" data-title="{html.escape(it["title"])}" onclick="openLb({local_i})">'
                        f'<div class="ithumb"><img src="{html.escape(uri)}" loading="lazy" alt=""></div>'
                        f'<div class="ititle">{html.escape(it["title"])}</div>'
                        f'</div>'
                    )
                img_grid_html = (
                    f'<script>window.KH_LB_CFG={lb_cfg};</script>'
                    f'<div class="kh-sec"><div class="grp-head">圖片縮圖牆（共 {len(img_entries)} 張，點圖同頁放大）</div>'
                    + img_pager
                    + f'<div class="igrid">{"".join(icards)}</div>'
                    + img_pager
                    + '</div>'
                )

            empty_msg = '<div id="kfEmptyMsg" class="meta khidden" style="padding:10px 0;">此頁沒有符合該種類的檔案。</div>' if files else ""
            body = (
                guide_html
                + (folder_wall_html if ip == 0 else "")
                + filter_bar_html
                + empty_msg
                + img_grid_html
                + ("".join(other_sec_parts) if ip == 0 else "")
            )
            (DIR_OUT / p_href).write_text(content_shell(cur_title, crumb_html, body), encoding="utf-8")
    else:
        all_id = f"all_{pid}.js"
        all_items_payload = []
        for it in files:
            ext_raw = (it["ext"] or "").lower()
            ext_lbl = ext_raw.upper().lstrip(".") or "FILE"
            all_items_payload.append([
                item_kind(ext_raw),
                ext_lbl,
                it["title"],
                to_file_uri(item_full_path(it, roots)),
            ])
        (DIR_OUT / all_id).write_text(
            "window.KH_ALL_ITEMS=" + json.dumps(all_items_payload, ensure_ascii=False, separators=(",", ":")) + ";",
            encoding="utf-8",
        )

        page_size = 80
        num_file_pages = max(1, (len(files) + page_size - 1) // page_size)
        for p_idx in range(num_file_pages):
            chunk = files[p_idx * page_size : (p_idx + 1) * page_size]
            p_href = my_href if p_idx == 0 else f"{my_href[:-5]}_p{p_idx + 1}.html"
            p_links = [f'<span class="cur">{i + 1}</span>' if i == p_idx else f'<a href="{my_href if i == 0 else my_href[:-5] + "_p" + str(i + 1) + ".html"}">{i + 1}</a>' for i in range(min(num_file_pages, 20))]
            if num_file_pages > 20:
                p_links.append(f'<span>共 {num_file_pages} 頁</span>')
            pager_html = f'<div class="pager">頁次：{"".join(p_links)}</div>'

            img_chunk = [it for it in chunk if (it["ext"] or "").lower() in IMG_EXTS]
            other_chunk = [it for it in chunk if (it["ext"] or "").lower() not in IMG_EXTS]
            img_grid_html = ""
            if img_chunk:
                icards = []
                for local_i, it in enumerate(img_chunk):
                    uri = to_file_uri(item_full_path(it, roots))
                    icards.append(
                        f'<div class="icard kh-item" data-kind="image" data-src="{html.escape(uri)}" data-title="{html.escape(it["title"])}" onclick="openLb({local_i})">'
                        f'<div class="ithumb"><img src="{html.escape(uri)}" loading="lazy" alt=""></div>'
                        f'<div class="ititle">{html.escape(it["title"])}</div>'
                        f'</div>'
                    )
                img_grid_html = f'<div class="igrid">{"".join(icards)}</div>'

            f_items = []
            for it in other_chunk:
                th = pick_thumb_html([it], roots)
                ext_raw = (it["ext"] or "").lower()
                ext_lbl = ext_raw.upper().lstrip(".") or "FILE"
                dk = item_kind(ext_raw)
                uri = to_file_uri(item_full_path(it, roots))
                vhref = "view.html?" + urllib.parse.urlencode({"src": uri, "title": it["title"], "ext": ext_raw.lstrip("."), "back": p_href, "crumb": crumb_plain})
                f_items.append(
                    f'<div class="wrow kh-item" data-kind="{dk}"><a href="{html.escape(vhref)}" class="wthumb">{th}</a>'
                    f'<div class="winfo"><div class="wtitle"><a href="{html.escape(vhref)}">{html.escape(it["title"])}</a></div>'
                    f'<div class="wsub">{html.escape(ext_lbl)} ｜ {html.escape(ext_action_note(ext_raw))}</div></div></div>'
                )
            wall_html = f'<div class="wall">{"".join(f_items)}</div>' if f_items else ""
            body = (
                (guide_html if p_idx == 0 else "")
                + (folder_wall_html if p_idx == 0 else "")
                + f'<script>window.KH_ALL_URL="{all_id}";</script>'
                + filter_bar_html
                + f'<div id="kfStaticWrap">{pager_html}{img_grid_html}{wall_html}{pager_html}</div>'
                + '<div id="kfCrossBox" style="display:none;"></div>'
            )
            (DIR_OUT / p_href).write_text(content_shell(cur_title, crumb_html, body), encoding="utf-8")

    if depth == 0:
        return "".join(sidebar_children_html), my_href, total_cnt

    if not sidebar_children_html and len(files) > 200 and depth < 4:
        range_links = []
        for i in range(min(num_file_pages, 25)):
            ihref = my_href if i == 0 else f"{my_href[:-5]}_p{i + 1}.html"
            s_num, e_num = i * page_size + 1, min(len(files), (i + 1) * page_size)
            range_links.append(
                f'<div class="s-leaf d{min(depth + 1, 4)}">'
                f'<a href="../dir/{ihref}" target="contentFrame" onclick="closeMobileMap()">第 {s_num}–{e_num} 筆</a> '
                f'<span class="scnt">({e_num - s_num + 1})</span></div>'
            )
        side_html = (
            f'<details class="s-grp d{min(depth, 4)}">'
            f'<summary><a href="../dir/{my_href}" target="contentFrame" onclick="closeMobileMap()">{html.escape(cur_title)}</a> '
            f'<span class="scnt">({total_cnt:,})</span></summary>'
            f'<div class="s-sub">{"".join(range_links)}</div></details>'
        )
        return side_html, my_href, total_cnt

    if depth >= 4 or not sidebar_children_html:
        side_html = (
            f'<div class="s-leaf d{min(depth, 4)}">'
            f'<a href="../dir/{my_href}" target="contentFrame" onclick="closeMobileMap()">{html.escape(cur_title)}</a> '
            f'<span class="scnt">({total_cnt:,})</span></div>'
        )
    else:
        open_attr = " open" if (depth == 1 and len(sorted_child_names) <= 15) or (depth == 2 and len(sorted_child_names) <= 12) else ""
        side_html = (
            f'<details class="s-grp d{min(depth, 4)}"{open_attr}>'
            f'<summary><a href="../dir/{my_href}" target="contentFrame" onclick="closeMobileMap()">{html.escape(cur_title)}</a> '
            f'<span class="scnt">({total_cnt:,})</span></summary>'
            f'<div class="s-sub">{"".join(sidebar_children_html)}</div></details>'
        )
    return side_html, my_href, total_cnt


def clean_old_generated_pages():
    """Remove stale n_*, sub_*, cat_*, pl_*, idx_* while preserving thumbs/ and fixed f_*.html."""
    preserve = {"f_2776b3bc53.html", "f_603f7b00f5.html"}
    for f in DIR_OUT.glob("*.html"):
        if f.name in preserve:
            continue
        if f.name.startswith(("n_", "sub_", "cat_")):
            f.unlink()
    for f in DIR_OUT.glob("pl_*.js"):
        f.unlink()
    for f in DIR_OUT.glob("all_*.js"):
        f.unlink()
    for f in DIR_OUT.glob("idx_*.js"):
        f.unlink()
    for f in SHELL_DIR.glob("*.html"):
        f.unlink()


def verify_links() -> list[str]:
    broken: list[str] = []
    # Check directory.html + all shell/*.html + all dir/cat_*.html
    check_files = [BASE_DIR / "directory.html", *SHELL_DIR.glob("*.html"), *DIR_OUT.glob("cat_*.html")]
    for fpath in check_files:
        txt = fpath.read_text(encoding="utf-8", errors="ignore")
        for m in re.finditer(r'(?:href|src)="([^"]+)"', txt):
            url = m.group(1)
            if url.startswith(("http", "file:", "#", "javascript:", "'", '"')):
                continue
            url_clean = url.split("?")[0].split("#")[0]
            if not url_clean:
                continue
            target = (fpath.parent / url_clean).resolve()
            if not target.exists():
                broken.append(f"{fpath.name} -> {url}")
    return broken


def build_full() -> dict:
    t0 = time.time()
    SHELL_DIR.mkdir(parents=True, exist_ok=True)
    DIR_OUT.mkdir(parents=True, exist_ok=True)
    clean_old_generated_pages()

    conn = init_db()
    roots = load_roots()
    local_links_map = load_local_links_map()
    rows = [
        dict(r) for r in conn.execute(
            f"""
            SELECT id, storage_id, rel_path, filename, title, ext, file_size, lcc_class, transcript_or_text
            FROM items
            WHERE status='active' AND {EXCLUDE_NOISE_SQL}
            ORDER BY {EXT_PRIORITY_SQL}, title ASC
            """
        ).fetchall()
    ]
    conn.close()

    # Single primary assignment per item
    buckets: dict[tuple[str, str], list[dict]] = defaultdict(list)
    staging_folders: Counter = Counter()
    for r in rows:
        cslug, sslug = classify_item(r["storage_id"], r["rel_path"], r["filename"], r["ext"] or "", r["lcc_class"])
        buckets[(cslug, sslug)].append(r)
        if sslug == "hum-staging":
            parts = Path(r["rel_path"]).parts[:-1]
            fname = parts[0] if parts else "(root)"
            staging_folders[f"{r['storage_id']}/{fname}"] += 1

    folder_index: list = []
    gate_counts: dict[str, int] = {}
    gate_empty: dict[str, int] = {}
    gate_reports: list[dict] = []

    for cat in GATES:
        cat_file_index: list = []
        sub_counts: dict[str, int] = {}
        empty_cnt = 0
        cat_total = 0

        for sub in cat["subs"]:
            sub_rows = buckets.get((cat["slug"], sub["slug"]), [])
            cnt = len(sub_rows)
            sub_counts[sub["slug"]] = cnt
            cat_total += cnt
            if cnt == 0:
                empty_cnt += 1

            root_tree = {"dirs": {}, "files": [], "count": cnt, "sample_files": sub_rows[:5]}
            for r in sub_rows:
                insert_into_tree(root_tree, Path(r["rel_path"]).parts[:-1], r)

            side_tree_html, _, _ = render_sub_tree(
                cat, sub, root_tree, (), [], roots, depth=0, folder_index=folder_index, cat_file_index=cat_file_index, local_links_map=local_links_map,
            )
            (SHELL_DIR / f"side_{sub['slug']}.html").write_text(build_sidebar_html(sub["title"], side_tree_html), encoding="utf-8")
            (SHELL_DIR / f"sub_{sub['slug']}.html").write_text(build_outer_shell(cat, sub, "../"), encoding="utf-8")

        gate_counts[cat["slug"]] = cat_total
        gate_empty[cat["slug"]] = empty_cnt
        gate_reports.append({
            "slug": cat["slug"],
            "title": cat["title"],
            "subs": len(cat["subs"]),
            "empty_subs": empty_cnt,
            "items": cat_total,
        })

        # Gate landing + sidebar
        (DIR_OUT / f"cat_{cat['slug']}.html").write_text(build_gate_landing(cat, sub_counts), encoding="utf-8")
        (SHELL_DIR / f"side_cat_{cat['slug']}.html").write_text(build_gate_sidebar(cat, sub_counts), encoding="utf-8")
        (SHELL_DIR / f"cat_{cat['slug']}.html").write_text(build_outer_shell(cat, None, "../"), encoding="utf-8")

        (DIR_OUT / f"idx_{cat['slug']}.js").write_text(
            "window.KH_FILES=" + json.dumps(cat_file_index, ensure_ascii=False, separators=(",", ":")) + ";",
            encoding="utf-8",
        )

    # Dynamic page ID for 以樂載道 39 images so Home shortcut is guaranteed valid
    yilz_img_page = node_page_id("hymn-courses", ("0 以樂載道 2017", "00 以樂載道_2017課程教材  images")) + ".html"

    (DIR_OUT / "search_folders.js").write_text(
        "window.KH_FOLDERS=" + json.dumps(folder_index, ensure_ascii=False, separators=(",", ":")) + ";",
        encoding="utf-8",
    )
    (DIR_OUT / "search.html").write_text(build_search_html(), encoding="utf-8")
    (DIR_OUT / "view.html").write_text(build_view_html(), encoding="utf-8")
    (DIR_OUT / "home.html").write_text(build_home_content(gate_counts, gate_empty), encoding="utf-8")
    (SHELL_DIR / "side_home.html").write_text(build_home_sidebar(yilz_img_page), encoding="utf-8")
    (BASE_DIR / "directory.html").write_text(build_outer_shell(None, None, "./"), encoding="utf-8")

    broken = verify_links()
    return {
        "mode": "full",
        "total_items": len(rows),
        "gates": gate_reports,
        "folders_indexed": len(folder_index),
        "shell_pages": len(list(SHELL_DIR.glob("*.html"))),
        "dir_pages": len(list(DIR_OUT.glob("*.html"))),
        "yilz_img_page": yilz_img_page,
        "broken_links_count": len(broken),
        "broken_links_sample": broken[:20],
        "staging_top30": staging_folders.most_common(30),
        "elapsed_s": round(time.time() - t0, 2),
    }


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--full", action="store_true", help="Full 8-gate / 117-sub rebuild")
    args = ap.parse_args()
    res = build_full()
    print(json.dumps(res, ensure_ascii=False, indent=2))
