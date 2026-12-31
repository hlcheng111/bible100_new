# -*- coding: utf-8 -*-
"""學習資源（studio）：掃描 studio/<科碼>/ → 檢查 → 產生 file:// 讀得到的 studio.js。

用法（在 hymn_management/practical_hymnology 下）：
    python scripts/build_studio.py            # 檢查並重建全部
    python scripts/build_studio.py --check    # 只檢查、不寫檔（有錯回傳 1）

資料夾名＝科碼把「.」換成「-」，例如 A01.1 → studio/A01-1/。
放檔規則見 studio/README.md。
"""
import csv
import html
import io
import json
import pathlib
import re
import sys
import urllib.parse

ROOT = pathlib.Path(__file__).resolve().parents[1]
STUDIO = ROOT / "studio"
DISC = ROOT / "disciplines"

DEFAULT_STATUS = "AI 草稿・待人審"
CLOUD_FILE_LIMIT_MB = 10
CLOUD_EXCLUDED_EXT = {"mp4", "pdf"}

KINDS = [
    dict(kind="video", label="影片概覽", verb="看", ext=["mp4", "webm"], url=True),
    dict(kind="audio", label="音頻概覽", verb="聽", ext=["mp3", "m4a", "wav", "ogg"], url=True),
    dict(kind="infographic", label="資訊圖", verb="看", ext=["png", "jpg", "jpeg", "webp", "svg"], url=True),
    dict(kind="mindmap", label="心智圖", verb="看", ext=["png", "jpg", "jpeg", "webp", "svg"], url=True),
    dict(kind="slides", label="簡報", verb="看", ext=["pdf", "pptx"], url=True),
    dict(kind="report", label="報告", verb="讀", ext=["md", "pdf"], url=True),
    dict(kind="flashcards", label="閃卡", verb="練", ext=["csv", "json"], url=False),
    dict(kind="quiz", label="測驗", verb="練", ext=["csv", "json"], url=False),
    dict(kind="datatable", label="資料表", verb="查", ext=["csv"], url=False),
]
KIND_BY_NAME = {k["kind"]: k for k in KINDS}
INFO_META = ("status", "source", "reviewer", "date")
ABS_PATH = re.compile(r"file:///|\b[A-Za-z]:\\")


class Report:
    def __init__(self):
        self.errors = []
        self.warns = []

    def err(self, where, msg):
        self.errors.append("%s：%s" % (where, msg))

    def warn(self, where, msg):
        self.warns.append("%s：%s" % (where, msg))


def discipline_map():
    out = {}
    for p in sorted(DISC.glob("*.html")):
        if p.name.startswith("_"):
            continue
        text = p.read_text(encoding="utf-8")
        m = re.search(r'<body[^>]*data-ph-code="([^"]+)"', text)
        if not m:
            continue
        t = re.search(r"<h1>(.*?)</h1>", text, re.S)
        out[m.group(1)] = dict(page=p.name, title=html.unescape(re.sub(r"<[^>]+>", "", t.group(1))).strip() if t else "")
    return out


def read_text(path):
    raw = path.read_bytes()
    for enc in ("utf-8-sig", "cp950", "gb18030"):
        try:
            return raw.decode(enc)
        except UnicodeDecodeError:
            continue
    raise ValueError("看不懂檔案編碼，請另存為 UTF-8")


def read_csv(path, header_words):
    rows = [[c.strip() for c in r] for r in csv.reader(io.StringIO(read_text(path)))]
    rows = [r for r in rows if any(r)]
    if rows and rows[0] and rows[0][0].strip().lower() in header_words:
        rows = rows[1:]
    return rows


def yt_id(url):
    u = urllib.parse.urlparse(url)
    host = u.netloc.lower().replace("www.", "").replace("m.", "")
    if host == "youtu.be":
        return u.path.strip("/").split("/")[0] or None
    if host in ("youtube.com", "youtube-nocookie.com", "music.youtube.com"):
        q = urllib.parse.parse_qs(u.query).get("v")
        if q:
            return q[0]
        m = re.match(r"/(embed|shorts|live)/([\w-]{6,})", u.path)
        if m:
            return m.group(2)
    return None


def inline_md(s):
    s = html.escape(s, quote=False)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<!\*)\*(?!\s)(.+?)(?<!\s)\*(?!\*)", r"<em>\1</em>", s)

    def link(m):
        url = html.unescape(m.group(2))
        if not re.match(r"https?://", url):
            return m.group(1)
        return '<a href="%s" target="_blank" rel="noopener">%s</a>' % (html.escape(url, quote=True), m.group(1))
    return re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", link, s)


def md_to_html(text):
    out, para, lst = [], [], None

    def flush_para():
        if para:
            out.append("<p>%s</p>" % inline_md(" ".join(para)))
            para.clear()

    def close_list():
        nonlocal lst
        if lst:
            out.append("</%s>" % lst)
            lst = None

    for line in text.splitlines():
        s = line.strip()
        h = re.match(r"(#{1,4})\s+(.*)", s)
        li = re.match(r"([-*]|\d+[.)])\s+(.*)", s)
        if not s:
            flush_para()
            close_list()
        elif h:
            flush_para()
            close_list()
            lv = min(len(h.group(1)) + 3, 6)
            out.append("<h%d>%s</h%d>" % (lv, inline_md(h.group(2)), lv))
        elif li:
            flush_para()
            tag = "ol" if li.group(1)[0].isdigit() else "ul"
            if lst != tag:
                close_list()
                out.append("<%s>" % tag)
                lst = tag
            out.append("<li>%s</li>" % inline_md(li.group(2)))
        elif s.startswith(">"):
            flush_para()
            close_list()
            out.append("<blockquote>%s</blockquote>" % inline_md(s.lstrip("> ")))
        else:
            close_list()
            para.append(s)
    flush_para()
    close_list()
    return "\n".join(out)


def parse_flashcards(path, rep, where):
    cards = []
    if path.suffix.lower() == ".json":
        data = json.loads(read_text(path))
        if isinstance(data, dict):
            data = data.get("cards") or data.get("flashcards") or []
        for c in data:
            f = c.get("front") or c.get("q") or c.get("question") or ""
            b = c.get("back") or c.get("a") or c.get("answer") or ""
            cards.append(dict(f=str(f).strip(), b=str(b).strip()))
    else:
        for i, r in enumerate(read_csv(path, {"正面", "front", "問題", "question", "題目", "q"}), 1):
            if len(r) < 2:
                rep.err(where, "第 %d 張只有一欄（要「正面,背面」兩欄）" % i)
                continue
            cards.append(dict(f=r[0], b=r[1]))
    cards = [c for c in cards if c["f"] and c["b"]]
    if not cards:
        rep.err(where, "沒有可用的閃卡")
    return cards


def parse_quiz(path, rep, where):
    items = []
    if path.suffix.lower() == ".json":
        data = json.loads(read_text(path))
        if isinstance(data, dict):
            data = data.get("questions") or data.get("quiz") or []
        raw = [(q.get("question") or q.get("q") or "", list(q.get("options") or []), q.get("answer"), q.get("explain") or "") for q in data]
    else:
        raw = []
        for r in read_csv(path, {"題目", "question", "問題", "q"}):
            if len(r) < 4:
                raw.append((r[0] if r else "", [], None, ""))
                continue
            explain = r[-1] if len(r) >= 5 else ""
            answer = r[-2] if len(r) >= 5 else r[-1]
            opts = r[1:-2] if len(r) >= 5 else r[1:-1]
            raw.append((r[0], opts, answer, explain))
    for i, (q, opts, ans, explain) in enumerate(raw, 1):
        opts = [str(o).strip() for o in opts if str(o).strip()]
        if not q or len(opts) < 2:
            rep.err(where, "第 %d 題缺題目或少於兩個選項" % i)
            continue
        idx = None
        a = str(ans).strip() if ans is not None else ""
        if isinstance(ans, int) and 0 <= ans < len(opts):
            idx = ans
        elif len(a) == 1 and a.upper() in "ABCDEF" and "ABCDEF".index(a.upper()) < len(opts):
            idx = "ABCDEF".index(a.upper())
        elif a.isdigit() and 1 <= int(a) <= len(opts):
            idx = int(a) - 1
        elif a in opts:
            idx = opts.index(a)
        if idx is None:
            rep.err(where, "第 %d 題的答案「%s」對不上選項（請填 A／B／C／D）" % (i, a))
            continue
        items.append(dict(q=str(q).strip(), o=opts, a=idx, e=str(explain).strip()))
    if not items:
        rep.err(where, "沒有可用的題目")
    return items


def parse_info(path, rep, where):
    info = {}
    if not path.exists():
        return info
    for n, line in enumerate(read_text(path).splitlines(), 1):
        s = line.strip()
        if not s or s.startswith("#"):
            continue
        m = re.match(r"([A-Za-z]+)\s*[:：]\s*(.*)", s)
        if not m:
            rep.warn(where, "第 %d 行看不懂（格式是「名稱: 內容」）" % n)
            continue
        key, val = m.group(1).lower(), m.group(2).strip()
        if not val:
            continue
        if ABS_PATH.search(val):
            rep.err(where, "第 %d 行用了本機絕對路徑（雲端打不開）：%s" % (n, val))
            continue
        if key in INFO_META:
            info[key] = val
        elif key in KIND_BY_NAME:
            if not KIND_BY_NAME[key]["url"]:
                rep.warn(where, "%s 不能只貼網址，要放檔案" % key)
            elif not re.match(r"https?://", val):
                rep.err(where, "%s 的網址要用 http 或 https 開頭" % key)
            else:
                info[key] = val
        else:
            rep.warn(where, "不認得的名稱「%s」" % key)
    return info


def build_folder(folder, code, page, rep):
    where = "studio/%s" % folder.name
    info = parse_info(folder / "info.txt", rep, where + "/info.txt")
    files = {p.name.lower(): p for p in folder.iterdir() if p.is_file()}
    known = {"info.txt", "studio.js", "readme.md"}
    items = []
    for k in KINDS:
        hits = [files["%s.%s" % (k["kind"], e)] for e in k["ext"] if "%s.%s" % (k["kind"], e) in files]
        known.update(p.name.lower() for p in hits)
        url = info.get(k["kind"])
        if len(hits) > 1:
            rep.warn(where, "%s 有多個檔（%s），只用第一個" % (k["label"], "、".join(p.name for p in hits)))
        if not hits and not url:
            continue
        item = dict(kind=k["kind"], label=k["label"], verb=k["verb"])
        if url:
            item["url"] = url
            vid = yt_id(url)
            if vid:
                item["yt"] = vid
        if hits:
            p = hits[0]
            ext = p.suffix.lower().lstrip(".")
            size_mb = p.stat().st_size / 1048576.0
            item["file"] = p.name
            item["ext"] = ext
            item["sizeKB"] = int(round(p.stat().st_size / 1024.0))
            fw = "%s/%s" % (where, p.name)
            if size_mb > CLOUD_FILE_LIMIT_MB:
                rep.warn(fw, "%.1f MB，超過雲端單檔約 %d MB 上限；請壓縮或改貼網址" % (size_mb, CLOUD_FILE_LIMIT_MB))
            if ext in CLOUD_EXCLUDED_EXT:
                item["localOnly"] = True
                if not url:
                    rep.warn(fw, ".%s 不會同步上雲；雲端版請在 info.txt 補 %s: 網址" % (ext, k["kind"]))
            try:
                if k["kind"] == "report" and ext == "md":
                    text = read_text(p)
                    if ABS_PATH.search(text):
                        rep.err(fw, "內文用了本機絕對路徑（雲端打不開）")
                    item["html"] = md_to_html(text)
                elif k["kind"] == "flashcards":
                    item["cards"] = parse_flashcards(p, rep, fw)
                elif k["kind"] == "quiz":
                    item["quiz"] = parse_quiz(p, rep, fw)
                elif k["kind"] == "datatable":
                    rows = read_csv(p, set())
                    if len(rows) < 2:
                        rep.err(fw, "資料表至少要有標題列和一列資料")
                    if len(rows) > 301:
                        rep.warn(fw, "超過 300 列，頁面只顯示前 300 列")
                    item["table"] = dict(head=rows[0] if rows else [], rows=rows[1:301])
            except (ValueError, json.JSONDecodeError, csv.Error) as e:
                rep.err(fw, "讀不到：%s" % e)
                continue
            if item.get("cards") == [] or item.get("quiz") == []:
                continue
        items.append(item)
    for name, p in files.items():
        if name not in known:
            rep.warn("%s/%s" % (where, p.name), "檔名不認得，不會顯示（標準檔名見 studio/README.md）")
    data = dict(code=code, dir=folder.name, page=page["page"], title=page["title"],
                status=info.get("status", DEFAULT_STATUS), source=info.get("source", ""),
                reviewer=info.get("reviewer", ""), date=info.get("date", ""), items=items)
    return data


def js_dump(obj):
    return json.dumps(obj, ensure_ascii=False, indent=1).replace("</", "<\\/")


def main(argv):
    check_only = "--check" in argv
    rep = Report()
    pages = discipline_map()
    by_dir = {c.replace(".", "-"): c for c in pages}
    index = {}
    outputs = []
    if not STUDIO.is_dir():
        print("找不到 studio/ 資料夾")
        return 1
    for folder in sorted(p for p in STUDIO.iterdir() if p.is_dir() and not p.name.startswith(("_", "."))):
        code = by_dir.get(folder.name)
        if not code:
            rep.err("studio/%s" % folder.name, "資料夾名對不上任何科目（例：A01.1 要寫成 A01-1）")
            continue
        data = build_folder(folder, code, pages[code], rep)
        index[code] = folder.name
        body = ("/* 自動產生：python scripts/build_studio.py（請勿手改，改 studio/%s/ 裡的檔再重跑） */\n"
                "window.PH_STUDIO_DATA = window.PH_STUDIO_DATA || {};\n"
                "window.PH_STUDIO_DATA[%s] = %s;\n") % (folder.name, json.dumps(code), js_dump(data))
        outputs.append((folder / "studio.js", body))
        n = len(data["items"])
        print("%-8s %-6s %d 項：%s" % (folder.name, code, n, "、".join(i["label"] for i in data["items"]) or "（全部準備中）"))
    kinds = [dict(kind=k["kind"], label=k["label"], verb=k["verb"], ext=k["ext"], url=k["url"]) for k in KINDS]
    idx_body = ("/* 自動產生：python scripts/build_studio.py（請勿手改） */\n"
                "window.PH_STUDIO_INDEX = %s;\nwindow.PH_STUDIO_KINDS = %s;\n") % (js_dump(index), js_dump(kinds))
    outputs.append((STUDIO / "studio_index.js", idx_body))
    for w in rep.warns:
        print("提醒  " + w)
    for e in rep.errors:
        print("錯誤  " + e)
    if not check_only:
        for path, body in outputs:
            path.write_text(body, encoding="utf-8", newline="\n")
        print("已寫入 %d 個檔。" % len(outputs))
    print("結果：錯誤 %d、提醒 %d" % (len(rep.errors), len(rep.warns)))
    return 1 if rep.errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
