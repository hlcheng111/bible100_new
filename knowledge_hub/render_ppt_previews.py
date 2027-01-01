# -*- coding: utf-8 -*-
r"""
Render PPT/PPTX slide previews to knowledge_hub/preview/<md5>/ using local PowerPoint COM.
Uses a per-file timeout so any password-protected/stuck .ppt is skipped cleanly.
Does NOT modify original .ppt/.pptx files on C:\ or F:\.
"""
from __future__ import annotations
import hashlib
import subprocess
from pathlib import Path

from db import BASE_DIR, init_db, load_roots

PREVIEW_DIR = BASE_DIR / "preview"


def ppt_cache_key(full_path: str) -> str:
    return hashlib.md5(full_path.encode("utf-8")).hexdigest()[:14]


def collect_target_ppts() -> list[tuple[str, str]]:
    conn = init_db()
    roots = load_roots()
    rows = conn.execute(
        """
        SELECT storage_id, rel_path FROM items
        WHERE status='active' AND LOWER(ext) IN ('.ppt', '.pptx')
          AND (
            (storage_id='F_PW_WORSHIP' AND (rel_path LIKE '大复兴%' OR rel_path LIKE '天主教儀式與聖人%'))
            OR (storage_id='F_PH_PRACTICAL' AND rel_path LIKE '0 以樂載道 2017%')
          )
        ORDER BY storage_id, rel_path
        """
    ).fetchall()
    conn.close()

    targets = []
    for sid, rp in rows:
        root = roots[sid]["path"] if sid in roots else ""
        full = str(Path(root) / rp) if root else rp
        key = ppt_cache_key(full)
        out_dir = PREVIEW_DIR / key
        if out_dir.exists() and (any(out_dir.glob("*.jpg")) or any(out_dir.glob("*.JPG"))):
            continue
        if Path(full).exists():
            targets.append((full, str(out_dir)))
    return targets


def render_one(src: str, out_dir: str, timeout_s: int = 18) -> bool:
    src_esc = src.replace("'", "''")
    out_esc = out_dir.replace("'", "''")
    cmd = (
        f"$app = New-Object -ComObject PowerPoint.Application; "
        f"$app.DisplayAlerts = 1; $app.AutomationSecurity = 3; "
        f"New-Item -ItemType Directory -Force -Path '{out_esc}' | Out-Null; "
        f"$p = $app.Presentations.Open('{src_esc}', -1, -1, 0); "
        f"$p.Export('{out_esc}', 'JPG', 960, 720); "
        f"$p.Close(); $app.Quit()"
    )
    try:
        r = subprocess.run(
            ["powershell", "-NoProfile", "-Command", cmd],
            capture_output=True,
            text=True,
            timeout=timeout_s,
        )
        return r.returncode == 0 and (any(Path(out_dir).glob("*.jpg")) or any(Path(out_dir).glob("*.JPG")))
    except subprocess.TimeoutExpired:
        subprocess.run(["powershell", "-NoProfile", "-Command", "Stop-Process -Name POWERPNT -Force -ErrorAction SilentlyContinue"], capture_output=True)
        return False


if __name__ == "__main__":
    PREVIEW_DIR.mkdir(parents=True, exist_ok=True)
    targets = collect_target_ppts()
    ok, fail = 0, 0
    for src, out_dir in targets:
        if render_one(src, out_dir):
            ok += 1
        else:
            fail += 1
    print({"requested": len(targets), "ok": ok, "fail": fail})
