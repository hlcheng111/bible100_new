# -*- coding: utf-8 -*-
"""WhatsApp 課件媒體目錄：解析、CSV 契約、頁面存在。"""
from __future__ import annotations

import csv
import importlib.util
import textwrap
import unittest
from pathlib import Path

HYMN = Path(__file__).resolve().parents[1]
ROOT = HYMN.parent
SCRIPT = HYMN / "scripts" / "build_whatsapp_media_pages.py"


def load_builder():
    spec = importlib.util.spec_from_file_location("build_whatsapp_media_pages", SCRIPT)
    mod = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(mod)
    return mod


class WhatsappMediaCatalogTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.b = load_builder()

    def test_pages_exist(self):
        for name in ("index.html", "player.html", "media_catalog_embedded.js"):
            path = HYMN / "whatsapp_media" / name
            self.assertTrue(path.is_file(), path)

    def test_csv_header_contract(self):
        csv_path = HYMN / "docs" / "whatsapp_media" / "media_catalog.csv"
        self.assertTrue(csv_path.is_file())
        with csv_path.open(encoding="utf-8-sig", newline="") as f:
            reader = csv.reader(f)
            header = next(reader)
        self.assertEqual(header, self.b.FIELDNAMES)

    def test_parse_chat_links(self):
        sample = textwrap.dedent(
            """
            [12/01/2025, 10:00:00 AM] Teacher: 第一課 https://www.youtube.com/watch?v=dQw4w9WgXcQ
            [12/01/2025, 10:05:00 AM] Teacher: 講義 https://drive.google.com/file/d/abc123/view?usp=sharing
            續行 https://youtu.be/oHg5SJYRHA0?t=12
            """
        ).strip()
        rows = self.b.parse_chat_text(sample, "MT1A", "初級樂理", "fixture")
        self.assertEqual(len(rows), 3)
        self.assertEqual(rows[0]["media_type"], "youtube")
        self.assertEqual(self.b.youtube_id(rows[0]["url"]), "dQw4w9WgXcQ")
        self.assertEqual(rows[1]["media_type"], "drive")
        self.assertTrue(rows[2]["url"].startswith("https://youtu.be/"))
        self.assertEqual(rows[0]["license"], "待審核")
        self.assertEqual(rows[0]["review_status"], "pending")

    def test_merge_preserves_review(self):
        existing = [
            {
                "course_id": "MT1A",
                "course_name": "初級樂理",
                "title": "已審標題",
                "url": "https://www.youtube.com/watch?v=dQw4w9WgXcQ",
                "media_type": "youtube",
                "date": "",
                "note": "人工備註",
                "source_group": "old",
                "license": "CC-BY",
                "review_status": "ok",
            }
        ]
        incoming = self.b.parse_chat_text(
            "[1/1/2026, 10:00] T: https://www.youtube.com/watch?v=dQw4w9WgXcQ",
            "MT1A",
            "初級樂理",
            "new",
        )
        merged = self.b.merge_rows(existing, incoming)
        self.assertEqual(len(merged), 1)
        self.assertEqual(merged[0]["review_status"], "ok")
        self.assertEqual(merged[0]["license"], "CC-BY")
        self.assertEqual(merged[0]["title"], "已審標題")

    def test_course_hints(self):
        self.assertEqual(self.b.course_from_name("xMT1A 初級樂理.zip")[0], "MT1A")
        self.assertEqual(
            self.b.course_from_name("xCWH2. 實用聖詩學  Applied Hymnology.zip")[0], "CWH2"
        )

    def test_sidebar_links(self):
        lex = (HYMN / "sidebar_lexidao.html").read_text(encoding="utf-8")
        self.assertIn("whatsapp_media/index.html", lex)
        side = (HYMN / "sidebar.html").read_text(encoding="utf-8")
        self.assertIn("whatsapp_media/index.html", side)

    def test_embed_has_known_courses(self):
        text = (HYMN / "whatsapp_media" / "media_catalog_embedded.js").read_text(encoding="utf-8")
        self.assertIn("B100_WHATSAPP_MEDIA_CATALOG", text)
        self.assertIn("MT1A", text)
        self.assertIn("CWH2", text)
        self.assertIn("review_status=ok", text)

    def test_player_filters_ok_only(self):
        html = (HYMN / "whatsapp_media" / "player.html").read_text(encoding="utf-8")
        self.assertIn('review_status', html)
        self.assertIn('=== "ok"', html)

    def test_zip_manifest_and_extract(self):
        import tempfile
        import zipfile
        from pathlib import Path as P

        with tempfile.TemporaryDirectory() as td:
            zpath = P(td) / "xMT1A 初級樂理 test.zip"
            with zipfile.ZipFile(zpath, "w") as zf:
                zf.writestr(
                    "_chat.txt",
                    "[01/11/2026, 14:23] A: https://youtu.be/aaaaaaaaaaa demo\n",
                )
                zf.writestr("photo.jpg", b"x")
            # process into EXPORT_DIR via --zip absolute path through process_one_path
            rows = self.b.process_one_path(zpath)
            self.assertEqual(len(rows), 1)
            self.assertEqual(rows[0]["review_status"], "pending")
            self.assertEqual(rows[0]["course_id"], "MT1A")
            man = self.b.EXPORT_DIR / f"{zpath.stem}.zip-manifest.json"
            self.assertTrue(man.is_file(), man)
            text = man.read_text(encoding="utf-8")
            self.assertIn("chat_text", text)
            self.assertIn("image", text)
            man.unlink(missing_ok=True)

    def test_watch_script_exists(self):
        self.assertTrue((HYMN / "scripts" / "watch_whatsapp_zip.py").is_file())
        self.assertTrue((HYMN / "docs" / "whatsapp_media" / "start_watch.bat").is_file())


if __name__ == "__main__":
    unittest.main()
