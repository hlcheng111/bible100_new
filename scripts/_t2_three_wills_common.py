# -*- coding: utf-8 -*-
"""Shared helpers for T2 L2–L4 (three petitions) V2 packs + page generation."""
from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CANON_JS = ROOT / "js" / "b100_canon_verses.js"
OUT_DIR = ROOT / "languages" / "interactive" / "t4" / "packs"
PAGE_DIR = ROOT / "languages" / "interactive" / "t4"


def q(zh: str, en: str, vi: str, ind: str) -> dict[str, str]:
    return {"zh-Hant": zh, "en": en, "vi": vi, "id": ind}


def load_canon_verses() -> dict:
    raw = CANON_JS.read_text(encoding="utf-8")
    m = re.search(r"var\s+VERSES\s*=\s*(\{.*?\});", raw, re.S)
    if not m:
        raise RuntimeError("Could not parse var VERSES from js/b100_canon_verses.js")
    return json.loads(m.group(1))


def scripture_from_key(verses: dict, key: str) -> dict:
    v = verses[key]
    return {
        "key": key,
        "ref": {
            "zh-Hant": v["ref"]["zh"],
            "en": v["ref"]["en"],
            "vi": v["ref"]["vi"],
            "id": v["ref"]["id"],
        },
        "text": {
            "zh-Hant": v["cuv"],
            "en": v["kjv"],
            "vi": v["vi1934"],
            "id": v["id_ayt"],
        },
        "source": {"zh-Hant": "CUV", "en": "KJV", "vi": "VI 1934", "id": "ID AYT"},
    }


def write_pack(unit_id: str, pack: dict) -> None:
    digest = hashlib.sha256(json.dumps(pack, ensure_ascii=False, sort_keys=True).encode("utf-8")).hexdigest()[:12]
    pack["content_hash"] = digest
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    out_json = OUT_DIR / f"{unit_id}_study_pack.json"
    out_js = OUT_DIR / f"{unit_id}_study_pack.js"
    json_text = json.dumps(pack, ensure_ascii=False, indent=2)
    out_json.write_text(json_text + "\n", encoding="utf-8")
    js_text = (
        f"/* Auto-generated offline lesson pack for {unit_id} (file:// compatible, sha256:{digest}) */\n"
        "(function (g) {\n"
        "  g.B100_T4_STUDY_PACKS = g.B100_T4_STUDY_PACKS || {};\n"
        f'  g.B100_STUDY_PACK = g.B100_T4_STUDY_PACKS["{unit_id}"] = {json_text};\n'
        '})(typeof window !== "undefined" ? window : globalThis);\n'
    )
    out_js.write_text(js_text, encoding="utf-8")
    print(f"OK {out_json.relative_to(ROOT)} | hash={digest}")


def base_pack_shell(
    *,
    unit_id: str,
    title: dict,
    hero: str,
    child: str,
    gallery: list[str],
    scripture_primary: dict,
    memory_keys: list[str],
    can_do: dict,
    hymn_refs: list,
    rag_boundary: dict,
) -> dict:
    return {
        "unit_id": unit_id,
        "pillar": "P2",
        "module": "T4_四寶",
        "title": title,
        "updated": "2026-12-12",
        "assets": {
            "hero_webp": hero,
            "hero_images": {"default": hero, "child": child, "advance": hero},
            "gallery": gallery,
        },
        "translation_policy": {
            "canonical_verse_locked": True,
            "status": {
                "zh-Hant": "mother_ssot",
                "en": "ai_draft_needs_review",
                "vi": "ai_draft_needs_review",
                "id": "ai_draft_needs_review",
            },
            "note": "經文一律取自正式譯本（和合本／KJV／VI 1934／ID AYT）；非經文之 EN／VI／ID 教學文字為 AI 暫譯｜待人審。",
        },
        "scripture_primary": scripture_primary,
        "memory_verse_keys": memory_keys,
        "can_do": can_do,
        "hymn_refs": hymn_refs,
        "rag_safety": {
            "canon_verse_locked": True,
            "pastor_review_required": False,
            "audience_level": "all",
            "do_not_teach_boundary": rag_boundary,
        },
    }


def safety_appendix_common() -> dict:
    return {
        "safety_lines": [
            q(
                "① 先接住、不追問、會後轉介：若學員分享受虐、成癮或其他沉重創傷，不在現場逼問細節；先溫柔接住，會後依教會流程轉介。",
                "1. Receive, do not probe, refer afterward: if a learner shares abuse, addiction, or other heavy trauma, do not press for details; receive gently first, then refer afterward through church process.",
                "1. Đón nhận, không gặng hỏi, chuyển tuyến sau: nếu học viên chia sẻ xâm hại, nghiện hoặc tổn thương nặng, không ép hỏi chi tiết; đón dịu dàng trước, rồi chuyển theo quy trình hội thánh.",
                "1. Terima, jangan mengorek, rujuk setelah kelas: jika peserta berbagi kekerasan, kecanduan, atau trauma berat, jangan menekan rincian; terima lembut dulu, lalu rujuk lewat proses gereja.",
            ),
            q(
                "② 危機情況不等會後：若透露未成年人受虐，或出現自傷／自殺危險訊號，立即啟動教牧緊急關懷並聯繫合適保護管道。",
                "2. Crisis does not wait: if a minor's abuse is disclosed, or self-harm/suicide danger signs appear, activate pastoral emergency care at once and contact appropriate protection channels.",
                "2. Khủng hoảng không chờ: nếu tiết lộ trẻ bị xâm hại, hoặc có dấu hiệu tự hại/tự tử, lập tức kích hoạt chăm sóc mục vụ khẩn cấp và liên hệ kênh bảo vệ phù hợp.",
                "2. Krisis tidak menunggu: jika kekerasan terhadap anak diungkapkan, atau muncul tanda bahaya menyakiti diri/bunuh diri, segera aktifkan pendampingan darurat dan hubungi jalur perlindungan yang sesuai.",
            ),
        ]
    }
