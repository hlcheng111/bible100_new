# -*- coding: utf-8 -*-
"""Extract 二川 4T canon text + stage deferred images (ARCHIVE → site staging)."""
from __future__ import annotations

import csv
import re
import shutil
import zipfile
from pathlib import Path
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
BASE = Path(r"C:\00 四重寶貝 (越南文)\00 四寶百步 (越南文)  專文 _二川")
OUT_DOC = ROOT / "docs" / "curriculum" / "legacy_extracts"
OUT_IMG = ROOT / "languages" / "images" / "t4" / "canon_vi_erchuan"
OUT_DOC.mkdir(parents=True, exist_ok=True)
OUT_IMG.mkdir(parents=True, exist_ok=True)

W_T = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}t"
W_P = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}p"


def docx_paras(path: Path, max_chars: int = 120000) -> str:
    with zipfile.ZipFile(path) as z:
        xml = z.read("word/document.xml")
    root = ET.fromstring(xml)
    lines = []
    for p in root.iter(W_P):
        texts = [t.text or "" for t in p.iter(W_T)]
        line = "".join(texts).strip()
        if line:
            lines.append(line)
    return "\n".join(lines)[:max_chars]


def main() -> None:
    rows: list[dict] = []

    # Prefer smaller action-version docx; skip (1) duplicates / huge OT NT OBS
    t1 = sorted(BASE.glob("T1_*.docx"), key=lambda p: p.stat().st_size)[0]
    t2_cands = [p for p in BASE.glob("T2_*.docx") if "(1)" not in p.name]
    t2 = sorted(t2_cands, key=lambda p: p.stat().st_size)[0]
    t3 = sorted(BASE.glob("T3_*.docx"), key=lambda p: p.stat().st_size)[0]
    t4 = sorted(BASE.glob("T4_【屬靈軍裝】*.docx"), key=lambda p: p.stat().st_size)[0]
    table = next(BASE.glob("BT03T00*Table).docx"))

    targets = [
        ("erchuan_BT03_4T_table", table, 160000),
        ("erchuan_T1_316_action", t1, 90000),
        ("erchuan_T2_prayer_action", t2, 90000),
        ("erchuan_T3_creed_action", t3, 90000),
        ("erchuan_T4_armor_action", t4, 90000),
    ]

    for key, path, lim in targets:
        print("EXTRACT", path.name, path.stat().st_size)
        text = docx_paras(path, lim)
        out = OUT_DOC / f"{key}.md"
        out.write_text(
            f"# Erchuan extract · `{path.name}`\n\n"
            f"> Auto-extracted from ARCHIVE. Human review required. Do not treat as SSOT over site outline.\n\n"
            f"```\n{text}\n```\n",
            encoding="utf-8",
        )
        print(" wrote", out.name, "chars", len(text))

    # Stage table companion images
    src_files = next(BASE.glob("BT03T00*Table).files"))
    img_dir = OUT_IMG / "4t_table"
    img_dir.mkdir(parents=True, exist_ok=True)
    for f in sorted(src_files.glob("image*")):
        dest = img_dir / f.name
        shutil.copy2(f, dest)
        rows.append(
            {
                "file": f"languages/images/t4/canon_vi_erchuan/4t_table/{f.name}",
                "source": "BT03 精簡表版 4T Table.files",
                "status": "staged_for_later",
                "suggested_use": "Landing / curriculum infographic / VI bridge TBD",
                "size": str(dest.stat().st_size),
            }
        )
        print("img", f.name)

    # Why&How pptx text + media
    pptx = next(BASE.glob("BT004T1_*.pptx"))
    with zipfile.ZipFile(pptx) as z:
        slides = sorted(n for n in z.namelist() if n.startswith("ppt/slides/slide") and n.endswith(".xml"))
        bits = []
        for sn in slides:
            xml = z.read(sn).decode("utf-8", errors="ignore")
            texts = re.findall(r"<a:t>([^<]*)</a:t>", xml)
            line = " ".join(t.strip() for t in texts if t.strip())
            if line:
                bits.append(f"### {sn}\n{line}\n")
        ppt_text = "\n".join(bits)
        (OUT_DOC / "erchuan_whyhow_pptx.md").write_text(
            f"# Why&How PPT extract\n\n> `{pptx.name}`\n\n{ppt_text}\n",
            encoding="utf-8",
        )
        print("pptx text chars", len(ppt_text), "slides", len(slides))

        media_dir = OUT_IMG / "whyhow_pptx"
        media_dir.mkdir(exist_ok=True)
        medias = [n for n in z.namelist() if n.startswith("ppt/media/")]
        for n in medias:
            name = Path(n).name
            data = z.read(n)
            (media_dir / name).write_bytes(data)
            rows.append(
                {
                    "file": f"languages/images/t4/canon_vi_erchuan/whyhow_pptx/{name}",
                    "source": pptx.name,
                    "status": "staged_for_later",
                    "suggested_use": "t4_landing Why&How / multilingual bridge",
                    "size": str(len(data)),
                }
            )
        print("pptx media", len(medias))

    obs = next(BASE.glob("Open Bible Stories*.docx"))
    (OUT_DOC / "erchuan_obs_inventory.md").write_text(
        f"""# Open Bible Stories · inventory (deferred)

> Source: `{obs.name}` ({obs.stat().st_size:,} bytes)
> Status: **not bulk-imported** (~111MB). Child/story C-track later.
> Map: `child` Tab illustrations / radiant C — **not** a second curriculum.
> When needed: extract selected stories only into `languages/images/t4/canon_vi_erchuan/obs/`.
""",
        encoding="utf-8",
    )

    # Huge .doc full ref — inventory only
    big_doc = next(BASE.glob("BT03T00-4寶參考資料*.doc"))
    (OUT_DOC / "erchuan_BT03_full_doc_inventory.md").write_text(
        f"""# BT03 4寶參考資料全文 · inventory

> Source: `{big_doc.name}` ({big_doc.stat().st_size:,} bytes, .doc)
> Status: staged as ARCHIVE pointer only (too large / binary .doc).
> Prefer: 精簡表版 docx extract `erchuan_BT03_4T_table.md` + action-version T1–T4 docx.
> Future: convert to docx offline if full prose needed for C/advance.
""",
        encoding="utf-8",
    )

    man = OUT_IMG / "_manifest_staged.csv"
    with man.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["file", "source", "status", "suggested_use", "size"])
        w.writeheader()
        w.writerows(rows)
    print("manifest", len(rows), "->", man)


if __name__ == "__main__":
    main()
