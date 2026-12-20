# -*- coding: utf-8 -*-
"""LANG-TIER-02 · translate 草稿渲染靜態檢查。"""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def read(rel: str) -> str:
    return (ROOT / rel).read_text(encoding="utf-8", errors="replace")


def test_lang_draft_helper_api():
    js = read("js/b100_lang_draft.js")
    for key in (
        "B100LangDraft",
        "extractFromDocument",
        "extractFromIframe",
        "saveSnapshot",
        "loadSnapshot",
        "highlightGlossary",
        "buildPatchV0",
        "validatePatchV0",
        "fetchAndExtract",
        "b100-translate-source",
        "AUTO_EXTRACT_NO_CONTENT_MARKER",
    ):
        assert key in js


def test_lang_menu_passes_src_and_snapshot():
    js = read("js/b100_lang_menu.js")
    assert "target_lang=" in js
    assert "src=" in js
    assert "captureSnapshot" in js
    assert "B100LangDraft" in js
    assert "cleanUrl" in js


def test_index_loads_draft_helper():
    html = read("index.html")
    assert "b100_lang_draft.js" in html
    assert "b100_lang_menu.js" in html


def test_translate_has_dual_pane_and_watermark():
    html = read("help/translate.html")
    assert "DRAFT" in html
    assert "originalView" in html
    assert "draftEdit" in html
    assert "btnSendReview" in html
    assert "btnGoogle" in html
    assert "glossary-church-v1.json" in html or "loadGlossary" in html
    assert "lang-review-desk.html" in html


def test_hymn_landing_has_translate_marker():
    html = read("hymn_management/practical_hymnology/landing.html")
    assert "b100-translate-source" in html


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
