# -*- coding: utf-8 -*-
"""頂欄語言三檔選單靜態檢查。"""
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[1]


def read(rel: str) -> str:
    return (ROOT / rel).read_text(encoding="utf-8", errors="replace")


def test_index_has_three_tier_menu():
    html = read("index.html")
    assert 'id="hubLangMenu"' in html
    assert 'id="btnHubLangMenu"' in html
    assert 'id="hubLangDropdown"' in html
    assert 'data-lang-action="draft"' in html
    assert 'data-lang-action="review"' in html
    assert "b100_lang_menu.js" in html
    assert "hub-lang-pills" in html
    assert 'data-locale="vi"' in html


def test_lang_menu_js_api():
    js = read("js/b100_lang_menu.js")
    assert "B100LangMenu" in js
    assert "translatePagePath" in js
    assert "toHttpHintUrl" in js
    assert "lang-review-desk.html" in js
    assert "mode=draft" in js
    assert "target_lang=" in js
    assert "captureSnapshot" in js
    # 深層／hash／query 透傳相關
    assert "location.hash" in js or "hash" in js
    assert "src=" in js


def test_translate_accepts_tl_and_draft_banner():
    html = read("help/translate.html")
    assert 'id="tlSel"' in html or 'id="trans-tl"' in html
    assert "暫譯" in html or "DRAFT" in html
    assert "非正式" in html
    assert "draftEdit" in html
    assert "btnSendReview" in html


def test_review_desk_exists():
    html = read("help/lang-review-desk.html")
    assert "教材校對工作台" in html
    assert "languages/id" in html
    assert "html_editor.html" in html
    assert "lang_patch" in html or "buildPatchV0" in html or "B100LangDraft" in html


def test_glossary_json_valid():
    data = json.loads(read("config/i18n/glossary-church-v1.json"))
    assert data.get("schema_version") == 1
    terms = data.get("terms") or []
    assert len(terms) >= 10
    for t in terms:
        for loc in ("zh-Hant", "en", "id"):
            assert t.get(loc), f"missing {loc} in {t.get('key')}"


def test_hub_pack_has_menu_keys():
    js = read("js/hub_chrome_i18n_pack.js")
    for key in ("hub.lang.ui", "hub.lang.draft", "hub.lang.review", "hub.lang.draft_hint"):
        assert key in js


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
