# -*- coding: utf-8 -*-
"""Align T4-T1-L1 scripture_primary with b100_canon_verses.js; rebuild offline JS."""
from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PACK = ROOT / "languages/interactive/t4/packs/T4-T1-L1_study_pack.json"
JS = ROOT / "languages/interactive/t4/packs/T4-T1-L1_study_pack.js"
CANON = ROOT / "js/b100_canon_verses.js"


def main() -> None:
    raw = CANON.read_text(encoding="utf-8")
    m = re.search(r"var\s+VERSES\s*=\s*(\{.*?\});", raw, re.S)
    if not m:
        raise SystemExit("parse VERSES failed")
    verses = json.loads(m.group(1))
    v = verses["43:3:16"]
    pack = json.loads(PACK.read_text(encoding="utf-8"))
    pack["scripture_primary"]["text"] = {
        "zh-Hant": v["cuv"],
        "en": v["kjv"],
        "vi": v["vi1934"],
        "id": v["id_ayt"],
    }
    digest = hashlib.sha256(
        json.dumps(pack, ensure_ascii=False, sort_keys=True).encode("utf-8")
    ).hexdigest()[:12]
    pack["content_hash"] = digest
    PACK.write_text(json.dumps(pack, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    uid = pack["unit_id"]
    js_body = (
        "/* Auto-built offline study pack — do not network-fetch */\n"
        "(function (g) {\n"
        "  g.B100_T4_STUDY_PACKS = g.B100_T4_STUDY_PACKS || {};\n"
        f"  g.B100_T4_STUDY_PACKS[{json.dumps(uid)}] = {json.dumps(pack, ensure_ascii=False)};\n"
        f"  g.B100_STUDY_PACK = g.B100_T4_STUDY_PACKS[{json.dumps(uid)}];\n"
        "})(typeof window !== 'undefined' ? window : globalThis);\n"
    )
    JS.write_text(js_body, encoding="utf-8")
    print("hash=", digest)
    print("zh=", pack["scripture_primary"]["text"]["zh-Hant"][:24])
    print("id=", pack["scripture_primary"]["text"]["id"][:48])
    print("has fetch(=", "fetch(" in js_body)


if __name__ == "__main__":
    main()
