# -*- coding: utf-8 -*-
"""學習資源（studio）：建置腳本、產出同步、科目頁掛載。"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import build_studio  # noqa: E402


def main() -> None:
    errors: list[str] = []

    if build_studio.main(["--check"]) != 0:
        errors.append("build_studio --check 有錯誤")

    for folder in sorted(p for p in build_studio.STUDIO.iterdir() if p.is_dir() and not p.name.startswith(("_", "."))):
        if not (folder / "studio.js").is_file():
            errors.append(f"studio/{folder.name} 沒有 studio.js（請跑 build_studio.py）")
    index = (build_studio.STUDIO / "studio_index.js").read_text(encoding="utf-8")
    if '"A01.1": "A01-1"' not in index:
        errors.append("studio_index.js 沒有登記 A01.1")
    a011 = (build_studio.STUDIO / "A01-1" / "studio.js").read_text(encoding="utf-8")
    for need in ('"kind": "flashcards"', '"kind": "quiz"', "待人審"):
        if need not in a011:
            errors.append(f"A01-1/studio.js 缺 {need}")

    html = build_studio.md_to_html("# T\n<script>x</script> [a](javascript:alert(1)) [b](https://e.com)")
    if "<script>" in html or "javascript:" in html or 'href="https://e.com"' not in html:
        errors.append("md_to_html 沒有擋住 script／javascript 連結")
    for url, vid in [("https://youtu.be/t_nYQzY9Ans", "t_nYQzY9Ans"),
                     ("https://www.youtube.com/watch?v=t_nYQzY9Ans&t=3", "t_nYQzY9Ans"),
                     ("https://example.com/v", None)]:
        if build_studio.yt_id(url) != vid:
            errors.append(f"yt_id({url}) 錯")

    disc = ROOT / "disciplines"
    missing = [p.name for p in disc.glob("*.html")
               if not p.name.startswith("_") and p.name != "index.html"
               and "ph_studio.js" not in p.read_text(encoding="utf-8")]
    if missing:
        errors.append(f"{len(missing)} 個科目頁沒掛 ph_studio.js，例：{missing[:3]}")

    if errors:
        for e in errors:
            print("FAIL:", e)
        sys.exit(1)
    print("OK: studio 建置、產出與科目頁掛載通過")


if __name__ == "__main__":
    main()
