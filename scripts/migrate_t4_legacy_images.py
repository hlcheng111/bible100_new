# -*- coding: utf-8 -*-
"""Migrate T4 legacy chapter images into languages/images/t4/ and build manifest."""
from __future__ import annotations

import csv
import hashlib
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
IMG_ROOT = ROOT / "languages" / "images" / "t4"
MANIFEST = IMG_ROOT / "_manifest.csv"

PILLARS = {
    "t1": {
        "legacy_files": ROOT / "languages" / "cn" / "T4" / "chapters" / "chapter1.files",
        "legacy_html": ROOT / "languages" / "cn" / "T4" / "chapters" / "chapter1.html",
        "extra_globs": [
            ROOT / "languages" / "images" / "image_T4" / "chapte1.jpg",
            ROOT / "languages" / "images" / "image_T4" / "chapte2.jpg",
        ],
        "ppt_dir": ROOT / "languages" / "images" / "image_T4" / "1 約316 佈道法 動作版",
    },
    "t2": {
        "legacy_files": ROOT / "languages" / "cn" / "T4" / "chapters" / "chapter5.files",
        "legacy_html": ROOT / "languages" / "cn" / "T4" / "chapters" / "chapter5.html",
        "extra_globs": [],
        "ppt_dir": ROOT / "languages" / "images" / "image_T4" / "2 主禱文動作版",
    },
    "t3": {
        "legacy_files": ROOT / "languages" / "cn" / "T4" / "chapters" / "chapter9.files",
        "legacy_html": ROOT / "languages" / "cn" / "T4" / "chapters" / "chapter9.html",
        "extra_globs": [],
        "ppt_dir": ROOT / "languages" / "images" / "image_T4" / "3 使徒信經動作版",
    },
    "t4": {
        "legacy_files": ROOT / "languages" / "cn" / "T4" / "chapters" / "chapter13.files",
        "legacy_html": ROOT / "languages" / "cn" / "T4" / "chapters" / "chapter13.html",
        "extra_globs": [],
        "ppt_dir": ROOT / "languages" / "images" / "image_T4" / "4 屬靈軍裝動作版",
    },
}


def sha1(path: Path) -> str:
    h = hashlib.sha1()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()[:12]


def ensure_dirs(pillar: str) -> dict[str, Path]:
    base = IMG_ROOT / pillar
    dirs = {
        "legacy": base / "legacy",
        "cover": base / "cover",
        "lesson": base / "lesson",
        "external": base / "external_refs",
    }
    for d in dirs.values():
        d.mkdir(parents=True, exist_ok=True)
    (IMG_ROOT / "shared").mkdir(parents=True, exist_ok=True)
    return dirs


def copy_tree_images(src: Path, dest: Path, pillar: str, source_tag: str, rows: list[dict]) -> None:
    if not src.exists():
        return
    for path in sorted(src.rglob("*")):
        if not path.is_file():
            continue
        if path.suffix.lower() not in {".jpg", ".jpeg", ".png", ".gif", ".webp", ".svg"}:
            continue
        rel_name = path.name
        # avoid collisions by prefixing hash if needed
        target = dest / rel_name
        if target.exists() and sha1(target) != sha1(path):
            target = dest / f"{path.stem}_{sha1(path)[:6]}{path.suffix.lower()}"
        if not target.exists():
            shutil.copy2(path, target)
        rows.append(
            {
                "pillar": pillar,
                "slot": dest.name,
                "filename": target.name,
                "rel_path": str(target.relative_to(ROOT)).replace("\\", "/"),
                "source": source_tag,
                "orig_name": path.name,
                "sha1_12": sha1(target),
                "bytes": target.stat().st_size,
                "unit_hint": f"T4-{pillar.upper()}-L1",
                "note": "",
            }
        )


def extract_external_urls(html_path: Path, pillar: str, rows: list[dict]) -> None:
    if not html_path.exists():
        return
    text = html_path.read_text(encoding="utf-8", errors="replace")
    urls = set(re.findall(r"https?://[^\s\"'<>]+", text, flags=re.I))
    out = IMG_ROOT / pillar / "external_refs" / "urls.txt"
    lines = []
    for u in sorted(urls):
        if any(ext in u.lower() for ext in (".jpg", ".jpeg", ".png", ".gif", ".webp", "ytimg", "pinimg", "bing.com/th")):
            lines.append(u)
            rows.append(
                {
                    "pillar": pillar,
                    "slot": "external",
                    "filename": "",
                    "rel_path": "",
                    "source": "html-external",
                    "orig_name": u[:200],
                    "sha1_12": "",
                    "bytes": 0,
                    "unit_hint": f"T4-{pillar.upper()}-L1",
                    "note": "external-url-keep-as-link-or-download-later",
                }
            )
    out.write_text("\n".join(lines) + ("\n" if lines else ""), encoding="utf-8")


def main() -> None:
    IMG_ROOT.mkdir(parents=True, exist_ok=True)
    rows: list[dict] = []
    for pillar, cfg in PILLARS.items():
        dirs = ensure_dirs(pillar)
        copy_tree_images(cfg["legacy_files"], dirs["legacy"], pillar, f"{pillar}-chapter.files", rows)
        for extra in cfg["extra_globs"]:
            if not extra.exists() or not extra.is_file():
                continue
            target = dirs["cover"] / extra.name
            if not target.exists():
                shutil.copy2(extra, target)
            rows.append(
                {
                    "pillar": pillar,
                    "slot": "cover",
                    "filename": target.name,
                    "rel_path": str(target.relative_to(ROOT)).replace("\\", "/"),
                    "source": "image_T4",
                    "orig_name": extra.name,
                    "sha1_12": sha1(target),
                    "bytes": target.stat().st_size,
                    "unit_hint": f"T4-{pillar.upper()}-L1",
                    "note": "landing/cover",
                }
            )
        # Prefer ppt screenshot folder into lesson (canonical teaching visuals)
        if cfg["ppt_dir"].exists():
            copy_tree_images(cfg["ppt_dir"], dirs["lesson"], pillar, "image_T4-ppt-folder", rows)
        extract_external_urls(cfg["legacy_html"], pillar, rows)

    # Deduplicate rows by rel_path+orig for externals
    seen = set()
    uniq = []
    for r in rows:
        key = (r["rel_path"], r["orig_name"], r["slot"])
        if key in seen:
            continue
        seen.add(key)
        uniq.append(r)

    with MANIFEST.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(
            f,
            fieldnames=[
                "pillar",
                "slot",
                "filename",
                "rel_path",
                "source",
                "orig_name",
                "sha1_12",
                "bytes",
                "unit_hint",
                "note",
            ],
        )
        w.writeheader()
        w.writerows(uniq)

    # gallery index helper for L1
    t1_legacy = sorted((IMG_ROOT / "t1" / "legacy").glob("*"))
    t1_cover = sorted((IMG_ROOT / "t1" / "cover").glob("*"))
    t1_lesson = sorted((IMG_ROOT / "t1" / "lesson").glob("*"))
    print(f"manifest rows: {len(uniq)}")
    print(f"t1 legacy: {len(t1_legacy)} cover: {len(t1_cover)} lesson: {len(t1_lesson)}")
    print(f"wrote {MANIFEST.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
