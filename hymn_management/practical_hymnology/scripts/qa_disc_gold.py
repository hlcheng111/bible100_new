# -*- coding: utf-8 -*-
"""金級學科頁自動檢查。用法：python scripts/qa_disc_gold.py [--offline] [檔名...]"""
import concurrent.futures as cf
import csv
import html
import json
import re
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.parse
import urllib.request
from html.parser import HTMLParser
from pathlib import Path

PH = Path(__file__).resolve().parents[1]
DISC = PH / "disciplines"
INV = PH.parent / "docs" / "audit_v1" / "HYMNS_INVENTORY.csv"
GOLD = ["C02-1-doctrine-of-god.html", "A02-2-choral-singing.html", "B01-1-literary-appreciation.html",
        "D01-3-song-selection.html", "E03-12-memory-ministry-with-the-elderly.html",
        "F01-one-song-many-disciplines-workshop.html", "0-2-learning-map-15-lenses.html"]
GOLD_B23 = ["0-1-what-is-practical-hymnology.html", "0-3-levels-pedagogy-assessment.html", "A01-1-score-reading.html",
            "A06-1-hymn-styles.html", "B01-4-rhyme-meter.html", "B02-2-text-tune-matching.html", "C01-4-psalms.html",
            "C03-1-creeds.html", "D01-9-church-year-festivals.html", "D01-4-song-leading.html", "E03-6-suffering-hope.html",
            "E03-8-forgiveness-gratitude.html", "F02-hymn-writing-workshop.html", "F04-capstone-project-hymn-resource-book.html"]
GOLD_B4 = ["A01-2-music-theory.html", "A02-1-vocal-technique.html", "B01-2-poetics-poetic-forms.html", "B03-1-hymn-translation.html",
           "C01-5-exegesis.html", "C02-2-christology.html", "C02-3-pneumatology.html", "D01-1-order-of-worship-liturgy.html",
           "D01-8-hymns-prayer.html", "D04-2-copyright-licensing.html", "E01-3-music-history.html",
           "E02-1-chinese-church-chinese-hymnody.html", "E03-2-relationships.html", "F03-field-study-of-hymnody.html"]
GOLD_B5 = ["A01-3-rhythm.html", "A01-6-musical-form.html", "B01-5-symbol-metaphor.html", "B03-2-indigenization.html",
           "C01-3-biblical-poetry.html", "C02-4-soteriology.html", "C02-6-eschatology.html", "C02-8-prayer.html",
           "D01-2-theology-of-worship.html", "D01-6-hymns-preaching.html", "D01-7-hymns-sacraments.html", "D03-1-gospel-songs.html",
           "E01-1-church-history.html", "E03-5-ageing-death.html"]
GOLD_B6 = ["A01-4-intervals.html", "A01-5-harmony.html", "B01-3-rhetoric.html", "B01-6-narrative-lyric.html",
           "C02-5-ecclesiology.html", "C02-9-grace-faith.html", "C03-2-history-of-doctrine.html", "D01-5-congregational-participation.html",
           "D02-1-choir-ministry.html", "D03-4-missiology.html", "E01-4-mission-history.html", "E02-5-european-american-traditions.html",
           "E03-3-marriage-family.html", "C01-2-biblical-theology.html"]
GOLD_B7 = ["A03-1-piano-organ.html", "A02-3-conducting.html", "A06-3-world-music.html", "C04-2-spiritual-traditions.html",
           "D02-2-worship-team.html", "D04-1-hymnal-editing.html", "E01-2-world-history.html", "E02-2-asian-churches.html",
           "E03-1-life-values-life-issues.html", "E03-4-work-money.html", "E03-7-emotion-stress.html", "C01-1-biblical-background.html",
           "C01-6-intertextuality.html", "C02-7-sacraments.html"]
GOLD_B8 = ["A03-2-other-instruments.html", "A03-3-ensemble-band.html", "A04-arranging-accompaniment.html", "A05-2-form-design.html", "A06-2-ethnomusicology.html",
           "B02-1-lyric-writing.html", "B02-3-hymn-writing.html", "C03-3-hymn-doctrine-dialogue.html", "C04-1-hymn-based-devotion.html", "D03-3-evangelism-music-evangelism.html",
           "D03-6-indigenous-hymnody-translation.html", "E01-6-hymns-as-historical-sources.html", "E02-3-african-churches.html", "E02-4-latin-american-churches.html"]
GOLD_B9 = ["A05-1-melody-harmony-writing.html", "B03-3-cross-cultural-communication.html", "C04-3-theology-of-hymnody.html", "D02-3-band-accompaniment.html", "D02-4-sound-stage-technology.html", "D02-5-rehearsal.html", "D02-6-leadership-training.html", "D02-7-teamwork.html", "D02-8-music-ministry-administration.html", "D02-9-congregational-music-education.html", "D03-2-testimony.html", "D03-5-cross-cultural-mission.html", "D04-3-technology-digital-hymnody.html", "D04-4-multimedia-online-worship.html", "E01-5-social-history.html", "E02-6-ethnomusicology.html", "E02-7-theology-of-culture.html", "E03-9-character-leadership.html", "E03-10-time-management.html", "E03-11-mental-health-pastoral-care.html"]
GOLD = GOLD + GOLD_B23 + GOLD_B4 + GOLD_B5 + GOLD_B6 + GOLD_B7 + GOLD_B8 + GOLD_B9
BOT_HOSTS = ("oro.open.ac.uk", "hymnary.org", "canticasacra.com", "dementiauk.org", "alzheimers.org.uk", "loc.gov", "lectionary.library.vanderbilt.edu")
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/124 Safari/537.36",
      "Accept-Language": "en,zh;q=0.8"}
PLACEHOLDERS = ["待寫", "TODO", "lorem", "（骨架）", "sample_v3"]
VOID = {"meta", "link", "br", "img", "hr", "input", "source", "area", "base", "col", "embed", "param", "track", "wbr", "path", "circle", "rect", "line", "ellipse", "polygon", "polyline", "stop"}


class P(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack, self.errs, self.links, self.ids = [], [], [], []
        self.scripts, self._in_script, self._buf = [], False, []
        self.yt, self.hymn_ids = [], []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if a.get("id"):
            self.ids.append(a["id"])
        if tag == "a" and a.get("href"):
            self.links.append(a["href"])
        if a.get("data-yt"):
            self.yt.append(a["data-yt"])
        if tag == "script":
            self._in_script, self._buf = True, []
            if a.get("src"):
                self.links.append(a["src"])
        if tag == "link" and a.get("href"):
            self.links.append(a["href"])
        if tag not in VOID:
            self.stack.append(tag)

    def handle_startendtag(self, tag, attrs):
        pass

    def handle_endtag(self, tag):
        if tag == "script":
            self.scripts.append("".join(self._buf))
            self._in_script = False
        if tag in VOID:
            return
        if not self.stack or self.stack[-1] != tag:
            self.errs.append("unbalanced </%s> (stack top %s)" % (tag, self.stack[-1] if self.stack else None))
            if tag in self.stack:
                while self.stack and self.stack.pop() != tag:
                    pass
        else:
            self.stack.pop()

    def handle_data(self, d):
        if self._in_script:
            self._buf.append(d)


def fetch(url, timeout=20):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.status, r.read(300000).decode("utf-8", "replace")


def check_url(url):
    host = urllib.parse.urlparse(url).netloc
    try:
        for attempt in range(6):
            try:
                st, _ = fetch(url)
                return url, "ok", st
            except urllib.error.HTTPError as e:
                if e.code != 429 or attempt == 5:
                    raise
                time.sleep(3 * (attempt + 1))
    except urllib.error.HTTPError as e:
        bot = any(b in host for b in BOT_HOSTS) and e.code in (401, 403, 406, 429)
        return url, ("warn" if bot else "fail"), e.code
    except Exception as e:
        return url, ("warn" if any(b in host for b in BOT_HOSTS) else "fail"), str(e)[:80]


def norm_cjk(s):
    return "".join(re.findall(r"[\u3400-\u9fff]", s))


def main():
    offline = "--offline" in sys.argv
    names = [a for a in sys.argv[1:] if not a.startswith("--")] or GOLD
    inv = set()
    with open(INV, encoding="utf-8-sig", newline="") as f:
        for r in csv.DictReader(f):
            inv.add(r["id"])
    fails, warns = [], []
    ext, yts, bgs = {}, {}, {}
    for name in names:
        path = DISC / name
        txt = path.read_text(encoding="utf-8")
        def F(m): fails.append("%s: %s" % (name, m))
        def W(m): warns.append("%s: %s" % (name, m))
        if 'data-ph-status="gold_auto"' not in txt:
            F("缺 data-ph-status=gold_auto")
        if "discipline_skel_banner.js" not in txt:
            F("缺 discipline_skel_banner.js")
        if "ph_studio.js" not in txt:
            F("缺 ph_studio.js（學習資源）")
        for ph in PLACEHOLDERS:
            if ph in txt:
                F("含占位文字 " + ph)
        p = P()
        p.feed(txt)
        if p.stack:
            F("未關閉標籤 %s" % p.stack[:5])
        for e in p.errs[:5]:
            F(e)
        dup = {i for i in p.ids if p.ids.count(i) > 1}
        if dup:
            F("重複 id %s" % sorted(dup))
        for i in range(1, 7):
            m = re.search(r'<details class="sec" id="s%d"' % i, txt)
            if not m:
                F("缺第 %d 段" % i)
                continue
            seg = txt[m.start():]
            nxt = re.search(r'<details class="sec" id="s%d"' % (i + 1), seg)
            seg = seg[:nxt.start()] if nxt else seg
            if not re.search(r'<svg|class="tree"|class="flow"|class="pyr"|class="funnel"|class="contrast"', seg):
                F("第 %d 段沒有圖" % i)
        if txt.count('class="win ') < 4:
            F("開場一景不足 4 窗")
        if txt.count('class="hymn"') < (1 if name.startswith("C02-1") else 2):
            F("詩例卡不足")
        n_ev = len(re.findall(r'class="ev l[123]"', txt))
        if n_ev < 12:
            F("證據標記太少 %d" % n_ev)
        n_lk = len(re.findall(r'class="lk ', txt))
        if n_lk < 15:
            F("外連結太少 %d" % n_lk)
        m = re.search(r"var PAIRS = (\[.*?\]);", txt, re.S)
        if not m or len(re.findall(r'\bq\s*:|"q"\s*:', m.group(1))) < 5:
            F("遊戲 PAIRS < 5")
        for need in ['id="noteA"', 'id="noteB"', 'class="q"', 'class="next"', 'data-adder' if False else 'id="adder"', 'class="sub"']:
            if need not in txt:
                F("缺 " + need)
        for hid in set(re.findall(r"hymn_(?:most|more)_\d+|hymn_[a-z]+_\d+", txt)):
            if hid not in inv:
                F("hymn_id 不在清單 " + hid)
        for sc in p.scripts:
            if sc.strip() and not offline:
                with tempfile.NamedTemporaryFile("w", suffix=".js", delete=False, encoding="utf-8") as tf:
                    tf.write(sc)
                r = subprocess.run(["node", "--check", tf.name], capture_output=True, text=True)
                if r.returncode:
                    F("內嵌 JS 語法錯誤 " + r.stderr[:150].replace("\n", " "))
        for l in p.links:
            if l.startswith(("#", "mailto:", "javascript:")) or not l:
                continue
            if l.startswith("http"):
                ext.setdefault(l, []).append(name)
                if "biblegateway.com" in l:
                    bgs.setdefault(l, []).append(name)
                continue
            u = urllib.parse.unquote(l.split("#")[0].split("?")[0])
            if u and not (path.parent / u).resolve().exists():
                F("站內連結不存在 " + l)
        for v in set(p.yt):
            yts.setdefault(v, []).append(name)
        for v in re.findall(r"youtube\.com/watch\?v=([\w-]{11})", txt):
            yts.setdefault(v, []).append(name)
        for bm in re.finditer(r"<blockquote>(.*?)</blockquote>", txt, re.S):
            b = bm.group(1)
            if "和合本" in b:
                scope = txt[bm.start():bm.end() + 700]
                refs = [html.unescape(x) for x in re.findall(r'href="(https://www\.biblegateway\.com/[^"]+)"', scope)]
                if not refs:
                    refs = [None]
                bgs.setdefault(("QUOTE", name, b), refs)

    if not offline:
        wiki = {}
        for u in list(ext):
            m = re.match(r"https://(en|zh)\.wikipedia\.org/wiki/([^#?]+)", u)
            if m:
                wiki.setdefault(m.group(1), {})[urllib.parse.unquote(m.group(2)).replace("_", " ")] = u
        for lang, titles in wiki.items():
            tl = sorted(titles)
            for i in range(0, len(tl), 1):
                time.sleep(0.7)
                chunk = tl[i:i + 1]
                api = "https://%s.wikipedia.org/w/api.php?action=query&format=json&redirects=1&titles=%s" % (
                    lang, urllib.parse.quote("|".join(chunk)))
                data = None
                for attempt in range(6):
                    try:
                        data = json.loads(fetch(api)[1])
                        break
                    except urllib.error.HTTPError as e:
                        if e.code != 429:
                            break
                        time.sleep(5 * (attempt + 1))
                if data is None:
                    warns.append("維基 API 無法查詢 %s %s" % (lang, chunk[:3]))
                    continue
                q = data["query"]
                alias = {x["from"]: x["to"] for x in q.get("normalized", [])}
                alias.update({x["from"]: x["to"] for x in q.get("redirects", [])})
                missing = {pg["title"] for pg in q["pages"].values() if "missing" in pg}
                for t in chunk:
                    cur = t
                    for _ in range(3):
                        cur = alias.get(cur, cur)
                    if cur in missing:
                        fails.append("維基頁不存在 %s:%s <- %s" % (lang, t, sorted(set(ext[titles[t]]))))
        urls = [u for u in ext if "youtube.com/watch" not in u and "wikipedia.org" not in u]
        with cf.ThreadPoolExecutor(2) as ex:
            for url, st, code in ex.map(check_url, urls):
                if st == "fail":
                    fails.append("外連結失敗 %s (%s) <- %s" % (url, code, sorted(set(ext[url]))))
                elif st == "warn":
                    warns.append("外連結被擋/待核 %s (%s)" % (url, code))
        def oembed(v):
            try:
                st, body = fetch("https://www.youtube.com/oembed?url=https://www.youtube.com/watch?v=%s&format=json" % v)
                return v, True, json.loads(body).get("title", "")
            except Exception as e:
                return v, False, str(e)[:60]
        with cf.ThreadPoolExecutor(6) as ex:
            for v, ok, t in ex.map(oembed, sorted(yts)):
                (warns if ok else fails).append("YouTube %s %s <- %s" % (v, t, sorted(set(yts[v]))) if not ok else "")
                if ok:
                    print("YT ok", v, t[:70])
        warns[:] = [w for w in warns if w]
        for key, refs in list(bgs.items()):
            if isinstance(key, tuple):
                _, name, b = key
                bt = norm_cjk(re.sub(r"<[^>]+>", "", b.split("—")[0]))
                ok = False
                for r in refs:
                    if not r:
                        continue
                    try:
                        _, body = fetch(r)
                        m = re.search(r'og:description" content="([^"]*)"', body)
                        desc = norm_cjk(html.unescape(m.group(1))) if m else norm_cjk(re.sub(r"<[^>]+>", "", body))
                        grams = [bt[i:i + 4] for i in range(max(len(bt) - 3, 1))]
                        cov = sum(1 for g in grams if g in desc) / float(len(grams))
                        if cov >= 0.85:
                            ok = True
                        else:
                            warns.append("%s: 和合本引文覆蓋率 %.2f %s" % (name, cov, bt[:20]))
                    except Exception as e:
                        warns.append("BG 讀取失敗 %s" % r)
                if not ok:
                    warns.append("%s: 和合本引文未能在連結頁自動比對 %s" % (name, bt[:30]))
    print("\n== FAIL %d ==" % len(fails))
    for f in fails:
        print("FAIL", f)
    print("\n== WARN %d ==" % len(warns))
    for w in warns:
        print("WARN", w)
    print("\n頁數 %d · 失敗 %d · 警告 %d" % (len(names), len(fails), len(warns)))
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
