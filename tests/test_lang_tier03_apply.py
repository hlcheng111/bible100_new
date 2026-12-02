#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""LANG-TIER-03：Patch 落地腳本 + 產生器頁靜態檢查。"""
from __future__ import annotations

import json
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIX = ROOT / "tests" / "fixtures" / "lang_patch_v0_sample.json"
APPLY = ROOT / "scripts" / "apply_lang_patch.py"
PAGE = ROOT / "help" / "lang-tier03-apply.html"


def test_fixture_ready():
    data = json.loads(FIX.read_text(encoding="utf-8"))
    assert data["schema"] == "bible100.lang_patch.v0"
    assert data["status"] == "READY_FOR_PATCH"
    assert "write_languages_id" in data["actions_forbidden"]
    assert data["deletion_declaration"]["deletes_assets"] is False


def test_apply_page_exists():
    html = PAGE.read_text(encoding="utf-8")
    assert "Tier" in html and "03" in html
    assert "validatePatchV0" in html
    assert "READY_FOR_PATCH" in html
    assert "b100_lang_draft.js" in html
    assert "lang-review-desk.html" in html


def test_review_desk_links_tier03():
    desk = (ROOT / "help" / "lang-review-desk.html").read_text(encoding="utf-8")
    assert "lang-tier03-apply.html" in desk


def test_apply_dry_run():
    r = subprocess.run(
        [sys.executable, str(APPLY), str(FIX), "--dry-run"],
        cwd=str(ROOT),
        capture_output=True,
        text=True,
    )
    assert r.returncode == 0, r.stderr + r.stdout
    assert "OK validate" in r.stdout
    assert "dry-run" in r.stdout


def test_apply_writes_from_patches(tmp_path_factory=None):
    """寫入 repo languages/id/_from_patches 再刪除測試產物（保留目錄 index）。"""
    out = ROOT / "languages" / "id" / "_from_patches" / "demo.hymn.landing.id.html"
    if out.exists():
        out.unlink()
    r = subprocess.run(
        [sys.executable, str(APPLY), str(FIX)],
        cwd=str(ROOT),
        capture_output=True,
        text=True,
    )
    assert r.returncode == 0, r.stderr + r.stdout
    assert out.is_file(), out
    html = out.read_text(encoding="utf-8")
    assert 'lang="id"' in html
    assert "human_reviewed" in html
    assert "Ini adalah teks yang sudah diperiksa manusia." in html
    # 清理示範檔，避免誤當正式教材進 FTP 主線；保留目錄
    out.unlink(missing_ok=True)


def test_reject_non_ready():
    bad = json.loads(FIX.read_text(encoding="utf-8"))
    bad["status"] = "DRAFT"
    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False, encoding="utf-8") as f:
        json.dump(bad, f)
        path = f.name
    r = subprocess.run(
        [sys.executable, str(APPLY), path, "--dry-run"],
        cwd=str(ROOT),
        capture_output=True,
        text=True,
    )
    assert r.returncode != 0
    assert "READY_FOR_PATCH" in (r.stderr + r.stdout)


if __name__ == "__main__":
    test_fixture_ready()
    test_apply_page_exists()
    test_review_desk_links_tier03()
    test_apply_dry_run()
    test_apply_writes_from_patches()
    test_reject_non_ready()
    print("RESULT: OK — LANG-TIER-03 apply")
