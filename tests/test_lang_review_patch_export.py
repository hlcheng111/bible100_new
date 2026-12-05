# -*- coding: utf-8 -*-
"""LANG-TIER-02 · 校對台 Patch v0 匯出靜態檢查。"""
from pathlib import Path
import json
import re

ROOT = Path(__file__).resolve().parents[1]


def read(rel: str) -> str:
    return (ROOT / rel).read_text(encoding="utf-8", errors="replace")


def test_schema_v0_file():
    data = json.loads(read("config/i18n/lang_patch.schema.v0.json"))
    assert data.get("$id") == "bible100.lang_patch.v0"
    assert "write_languages_id" in json.dumps(data)
    assert "payload" in data["properties"]
    assert "deletion_declaration" in data["properties"]


def test_review_desk_three_columns_and_export():
    html = read("help/lang-review-desk.html")
    assert "reviewedEdit" in html
    assert "originalView" in html
    assert "draftView" in html
    assert "btnExport" in html
    assert "READY_FOR_PATCH" in html
    assert "lang_patch.schema.v0.json" in html
    assert "buildPatchV0" in html or "B100LangDraft" in html
    # 禁止暗示自動落地
    assert "不寫" in html or "不寫入" in html or "不寫" in html


def test_build_patch_contract_in_js():
    js = read("js/b100_lang_draft.js")
    assert "bible100.lang_patch.v0" in js
    assert "write_languages_id" in js
    assert "mutate_manifest" in js
    assert "deletes_assets" in js
    assert "reviewed_text" in js


def test_validate_patch_logic_smoke():
    """輕量模擬：從 JS 字串確認驗證必要欄位名存在。"""
    js = read("js/b100_lang_draft.js")
    assert re.search(r"validatePatchV0\s*\(", js)
    assert "payload.reviewed_text" in js or "reviewed_text" in js


if __name__ == "__main__":
    import sys

    fails = 0
    for name, fn in list(globals().items()):
        if name.startswith("test_") and callable(fn):
            try:
                fn()
                print("OK", name)
            except AssertionError as e:
                print("FAIL", name, e)
                fails += 1
    sys.exit(1 if fails else 0)
