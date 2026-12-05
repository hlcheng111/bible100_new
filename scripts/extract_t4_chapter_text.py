# -*- coding: utf-8 -*-
"""Extract readable teaching text from legacy T4 chapter HTML into markdown digests."""
from __future__ import annotations

import html
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "docs" / "curriculum" / "legacy_extracts"
OUT.mkdir(parents=True, exist_ok=True)

CHAPTERS = {
    "t1_ch1": ROOT / "languages" / "cn" / "T4" / "chapters" / "chapter1.html",
    "t2_ch5": ROOT / "languages" / "cn" / "T4" / "chapters" / "chapter5.html",
    "t3_ch9": ROOT / "languages" / "cn" / "T4" / "chapters" / "chapter9.html",
    "t4_ch13": ROOT / "languages" / "cn" / "T4" / "chapters" / "chapter13.html",
}


def clean_text(s: str) -> str:
    s = re.sub(r"<[^>]+>", " ", s)
    s = html.unescape(s)
    s = s.replace("\xa0", " ")
    s = re.sub(r"[ \t]+", " ", s)
    s = re.sub(r"\n{3,}", "\n\n", s)
    return s.strip()


def extract(path: Path) -> str:
    raw = path.read_text(encoding="utf-8", errors="replace")
    raw = re.sub(r"<script[\s\S]*?</script>", " ", raw, flags=re.I)
    raw = re.sub(r"<style[\s\S]*?</style>", " ", raw, flags=re.I)
    raw = re.sub(r"<!--[\s\S]*?-->", " ", raw)
    # Prefer main content after first big h1 about 約316 / 主禱文 etc.
    parts = []
    for m in re.finditer(r"<h[1-4][^>]*>([\s\S]*?)</h[1-4]>", raw, flags=re.I):
        title = clean_text(m.group(1))
        if len(title) >= 4:
            parts.append(f"\n## {title}\n")
    # Table cell dumps: gather meaningful Chinese paragraphs
    paras = []
    for m in re.finditer(r"<p[^>]*>([\s\S]*?)</p>", raw, flags=re.I):
        t = clean_text(m.group(1))
        if len(t) < 12:
            continue
        # skip UI chrome
        if any(x in t for x in ("學習路徑", "AI 助手", "進一步學習", "今日任務", "Microsoft FrontPage")):
            continue
        paras.append(t)
    # de-dupe while preserving order
    seen = set()
    uniq = []
    for p in paras:
        if p in seen:
            continue
        seen.add(p)
        uniq.append(p)
    body = "\n\n".join(uniq[:220])  # cap for readability
    head = f"# Legacy extract · `{path.relative_to(ROOT).as_posix()}`\n\n> Auto-extracted for T4 migration. Human review required.\n"
    return head + "\n".join(parts[:40]) + "\n\n---\n\n## Paragraphs\n\n" + body + "\n"


def main() -> None:
    for key, path in CHAPTERS.items():
        if not path.exists():
            print("missing", path)
            continue
        md = extract(path)
        out = OUT / f"{key}_extract.md"
        out.write_text(md, encoding="utf-8")
        print(f"wrote {out.relative_to(ROOT)} chars={len(md)}")


if __name__ == "__main__":
    main()
