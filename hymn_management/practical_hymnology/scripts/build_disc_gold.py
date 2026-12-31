# -*- coding: utf-8 -*-
"""產生「金級」學科頁（一科六問）。

用法（在 hymn_management/practical_hymnology 下）：
    python scripts/build_disc_gold.py            # 產生全部第 1 批
    python scripts/build_disc_gold.py a02_2      # 只產生某一科

C02.1 以 disciplines/_sample_C02-1_v2.html 為母本；其餘六科由 scripts/gold/pages/*.py 的資料產生。
"""
import importlib
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
GOLD = ROOT / "scripts" / "gold"
sys.path.insert(0, str(GOLD))
sys.path.insert(0, str(GOLD / "pages"))

import gold_lib  # noqa: E402

PAGES = ["a02_2", "b01_1", "d01_3", "e03_12", "f01", "p0_2", "p0_1", "p0_3", "a01_1", "a06_1", "b01_4", "b02_2", "c01_4", "c03_1", "d01_9", "d01_4", "e03_6", "e03_8", "f02", "f04", "a01_2", "a02_1", "b01_2", "b03_1", "c01_5", "c02_2", "c02_3", "d01_1", "d01_8", "d04_2", "e01_3", "e02_1", "e03_2", "f03", "a01_3", "a01_6", "b01_5", "b03_2", "c01_3", "c02_4", "c02_6", "c02_8", "d01_2", "d01_6", "d01_7", "d03_1", "e01_1", "e03_5", "a01_4", "a01_5", "b01_3", "b01_6", "c02_5", "c02_9", "c03_2", "d01_5", "d02_1", "d03_4", "e01_4", "e02_5", "e03_3", "c01_2", "a03_1", "a02_3", "a06_3", "c04_2", "d02_2", "d04_1", "e01_2", "e02_2", "e03_1", "e03_4", "e03_7", "c01_1", "c01_6", "c02_7", "a03_2", "a03_3", "a04", "a05_2", "a06_2", "b02_1", "b02_3", "c03_3", "c04_1", "d03_3", "d03_6", "e01_6", "e02_3", "e02_4", "a05_1", "b03_3", "c04_3", "d02_3", "d02_4", "d02_5", "d02_6", "d02_7", "d02_8", "d02_9", "d03_2", "d03_5", "d04_3", "d04_4", "e01_5", "e02_6", "e02_7", "e03_9", "e03_10", "e03_11"]
PAGES = [m for m in PAGES if (GOLD / 'pages' / (m + '.py')).exists()]
OUT = ROOT / "disciplines"


def build_c02_1():
    src = (OUT / "_sample_C02-1_v2.html").read_text(encoding="utf-8")
    rep = [
        ("<title>C02.1 神論 Doctrine of God · 一科六問（樣板 v3）· 樂以載道</title>",
         "<title>C02.1 神論 Doctrine of God · 一科六問 · 樂以載道</title>"),
        ('data-ph-status="sample_v3"', 'data-ph-status="gold_auto"'),
        ('<span class="badge state">金級樣板 · 初稿待人審（AI 起草，非定本）</span>',
         '<span class="badge state">金級・AI 起草・自動檢查通過・未經人審</span>'),
        ("<b>目前狀態：</b>金級樣板（初稿待人審）。內容是 AI 依站內資料與已開啟確認的公開網頁起草，不是定本，仍須牧者或老師審閱。",
         "<b>目前狀態：</b>金級（AI 起草・自動檢查通過・未經人審）。連結、經文與影片已由程式逐一檢查；內容仍須牧者或老師審閱，不是定本。"),
    ]
    for a, b in rep:
        if a not in src:
            raise SystemExit("C02.1 母本找不到：" + a[:40])
        src = src.replace(a, b)
    old_foot = src[src.index('<p class="footnote">'):src.index("</p>", src.index('<p class="footnote">')) + 4]
    new_foot = ('<p class="footnote">狀態說明：本頁為「一科六問」金級頁（信仰門 THEO）。內容由 AI 依站內資料與已開啟確認的公開網頁起草，'
                '已通過自動檢查（連結、經文、影片、結構），<b>尚未經牧者或老師人審</b>，不是定本、不是教會定論。'
                '規格見 <code>docs/KB_PDR_V1.md</code>。</p>')
    src = src.replace(old_foot, new_foot)
    if "discipline_skel_banner.js" not in src:
        src = src.replace("</body>", '<script src="../js/discipline_skel_banner.js"></script>\n</body>')
    if "ph_studio.js" not in src:
        src = src.replace("</body>", '<script src="../js/ph_studio.js"></script>\n</body>')
    if "ph_module_bar.js" not in src:
        src = src.replace('<body data-b100-module="hymn_management" data-ph-code="C02.1" data-ph-status="gold_auto">',
                          '<body data-b100-module="hymn_management" data-ph-code="C02.1" data-ph-status="gold_auto">\n<script src="../ph_module_bar.js" data-root="../"></script>')
    (OUT / "C02-1-doctrine-of-god.html").write_text(src, encoding="utf-8", newline="\n")
    print("wrote C02-1-doctrine-of-god.html (from sample)")


def main(argv):
    css = (GOLD / "tpl_style.css").read_text(encoding="utf-8")
    js = (GOLD / "tpl_script.js").read_text(encoding="utf-8")
    wanted = argv or (["c02_1"] + PAGES)
    for name in wanted:
        if name == "c02_1":
            build_c02_1()
            continue
        mod = importlib.import_module(name)
        page = mod.build()
        html = gold_lib.render(page, css, js)
        (OUT / mod.FILE).write_text(html, encoding="utf-8", newline="\n")
        print("wrote", mod.FILE, len(html))


if __name__ == "__main__":
    main(sys.argv[1:])
