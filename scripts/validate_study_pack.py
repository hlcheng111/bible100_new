# -*- coding: utf-8 -*-
"""
Bible100 Study Pack Validator (Automated Safety & Schema Guardrail)
Checks a *_study_pack.json against:
  1. Required V1/V2 schema keys (notices V2-pending upgrades cleanly without false failures unless --strict)
  2. glossary.json forbidden terms across all nested strings (errors vs warnings)
  3. Exact character-for-character Scripture match with js/b100_canon_verses.js
  4. Multilingual PPTX slide bullet length thresholds (preventing VI/ID overflow)
  5. Companion .js file offline safety (must not call fetch())
  6. Optional Markdown mother draft scan (--md) for canonical spelling, pastoral red-lines, and jargon

Usage:
  python scripts/validate_study_pack.py --file languages/interactive/t4/packs/T4-T1-L1_study_pack.json --strict
  python scripts/validate_study_pack.py --md docs/curriculum/t1/L1*.md
  python scripts/validate_study_pack.py --file languages/interactive/t4/packs/T4-T1-L1_study_pack.json --strict --md docs/curriculum/t1/L1*.md
"""

import argparse
import glob
import json
import os
import re
import sys


REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GLOSSARY_PATH = os.path.join(REPO_ROOT, "docs", "curriculum", "glossary.json")
SCHEMA_PATH = os.path.join(REPO_ROOT, "docs", "curriculum", "study_pack.schema.json")
CANON_JS_PATH = os.path.join(REPO_ROOT, "js", "b100_canon_verses.js")


def iter_strings(obj, path="", lang_hint=None):
    if isinstance(obj, dict):
        for k, v in obj.items():
            hint = k if k in ("zh-Hant", "en", "vi", "id") else lang_hint
            yield from iter_strings(v, f"{path}.{k}" if path else k, hint)
    elif isinstance(obj, list):
        for idx, item in enumerate(obj):
            yield from iter_strings(item, f"{path}[{idx}]", lang_hint)
    elif isinstance(obj, str):
        yield path, lang_hint, obj


def parse_canon_verses(js_path):
    """Extract verse strings from js/b100_canon_verses.js."""
    if not os.path.exists(js_path):
        return {}
    raw = open(js_path, encoding="utf-8").read()
    # Try parsing var VERSES = {...}; JSON block directly first
    m_obj = re.search(r"var\s+VERSES\s*=\s*(\{.*?\});", raw, re.S)
    if m_obj:
        try:
            return json.loads(m_obj.group(1))
        except Exception:
            pass
    # Fallback regex for unquoted JS object literals
    verses = {}
    key_matches = re.finditer(r'"(\d+:\d+:\d+(?:-\d+)?)"\s*:\s*\{(.*?)\n\s*\},?', raw, re.S)
    for km in key_matches:
        key = km.group(1)
        block = km.group(2)
        entry = {}
        for field in ("cuv", "kjv", "vi1934", "id_ayt"):
            fm = re.search(rf'["\']?{field}["\']?\s*:\s*"((?:\\.|[^"])*)"', block)
            if fm:
                entry[field] = fm.group(1)
        verses[key] = entry
    return verses


def validate_pack(pack_path, strict=False):
    errors = []
    warnings = []
    info = []

    if not os.path.exists(pack_path):
        return [f"File not found: {pack_path}"], warnings, info

    try:
        pack = json.load(open(pack_path, encoding="utf-8"))
    except Exception as exc:
        return [f"Invalid JSON: {exc}"], warnings, info

    glossary = json.load(open(GLOSSARY_PATH, encoding="utf-8")) if os.path.exists(GLOSSARY_PATH) else {}
    schema = json.load(open(SCHEMA_PATH, encoding="utf-8")) if os.path.exists(SCHEMA_PATH) else {}
    canon = parse_canon_verses(CANON_JS_PATH)

    # 1. Required fields check
    v1_required = ["unit_id", "title", "updated", "translation_policy", "scripture_primary"]
    v2_added = ["pillar", "content_hash", "can_do", "hymn_refs", "rag_safety"]
    for k in v1_required:
        if k not in pack:
            errors.append(f"Missing V1 required field: {k}")
    for k in v2_added:
        if k not in pack:
            msg = f"Missing V2 schema upgrade field: {k}"
            (errors if strict else warnings).append(msg)

    # 2. Canonical verse lock check
    sp = pack.get("scripture_primary", {})
    vkey = sp.get("key")
    if vkey and vkey in canon:
        lang_map = [("zh-Hant", "cuv"), ("en", "kjv"), ("vi", "vi1934"), ("id", "id_ayt")]
        txt_obj = sp.get("text", {})
        for j_lang, c_field in lang_map:
            expected = canon[vkey].get(c_field)
            actual = txt_obj.get(j_lang)
            if expected and actual != expected:
                errors.append(f"Canon verse mismatch [{vkey} / {j_lang}]: does not match js/b100_canon_verses.js ({c_field})")
        info.append(f"Canon verse check ran for key {vkey} across 4 languages.")
    elif vkey:
        warnings.append(f"Verse key '{vkey}' not yet registered in js/b100_canon_verses.js")

    # 3. Glossary forbidden terms scan
    forbidden = glossary.get("forbidden_terms", {})
    for path, lang_hint, text in iter_strings(pack):
        rules = forbidden.get(lang_hint, []) if lang_hint else []
        for rule in rules:
            pat = rule.get("pattern", "")
            if pat and re.search(pat, text):
                msg = f"Forbidden term [{lang_hint}] '{pat}' at {path}: {rule.get('reason')}"
                if rule.get("severity") == "error":
                    errors.append(msg)
                else:
                    warnings.append(msg)

    # 4. Slide bullet length check (avoid PPTX overflow)
    limits = schema.get("pptx_line_limits", {})
    zh_max = limits.get("zh-Hant_max_chars_per_bullet", 18)
    en_max = limits.get("en_max_words_per_bullet", 12)
    vi_max = limits.get("vi_max_words_per_bullet", 14)
    id_max = limits.get("id_max_words_per_bullet", 14)

    long_bullets = []
    for slide in pack.get("slides", []):
        sno = slide.get("slide_no", "?")
        bullets = slide.get("bullets", {})
        for lang, items in bullets.items():
            for idx, b in enumerate(items):
                # Skip exact verbatim scripture bullet
                if "約 3:16" in b or "Jn 3:16" in b or "Giăng 3:16" in b or "Yoh 3:16" in b:
                    continue
                if lang == "zh-Hant" and len(b) > zh_max * 2:
                    long_bullets.append(f"slide {sno} [zh-Hant] len={len(b)}")
                elif lang == "en" and len(b.split()) > en_max * 1.8:
                    long_bullets.append(f"slide {sno} [en] words={len(b.split())}")
                elif lang == "vi" and len(b.split()) > vi_max * 1.8:
                    long_bullets.append(f"slide {sno} [vi] words={len(b.split())}")
                elif lang == "id" and len(b.split()) > id_max * 1.8:
                    long_bullets.append(f"slide {sno} [id] words={len(b.split())}")
    if long_bullets:
        warnings.append("Long slide bullets (>PPTX wrap budget): " + ", ".join(long_bullets[:6]))

    # 5. Companion .js wrapper offline check (no fetch)
    if pack_path.endswith(".json"):
        js_wrapper = pack_path[:-5] + ".js"
        if os.path.exists(js_wrapper):
            js_txt = open(js_wrapper, encoding="utf-8").read()
            if "fetch(" in js_txt:
                errors.append(f"Offline violation: {os.path.basename(js_wrapper)} contains fetch(), breaks file://")
            else:
                info.append(f"Offline JS wrapper OK (no fetch): {os.path.basename(js_wrapper)}")

    # 6. V2.1 assets.hero_images (compat with legacy hero_webp)
    assets = pack.get("assets") or {}
    hero_images = assets.get("hero_images")
    if isinstance(hero_images, dict):
        if not (hero_images.get("default") or assets.get("hero_webp")):
            msg = "assets.hero_images missing default (and no legacy hero_webp fallback)"
            (errors if strict else warnings).append(msg)
        else:
            info.append("assets.hero_images present (default" +
                        (", child" if hero_images.get("child") else "") +
                        (", advance" if hero_images.get("advance") else "") + ")")
    elif assets.get("hero_webp"):
        info.append("assets.hero_webp present (legacy; prefer hero_images.default)")
    else:
        msg = "Missing assets.hero_images.default or assets.hero_webp"
        (errors if strict else warnings).append(msg)

    return errors, warnings, info


def validate_markdown_file(md_path, glossary=None):
    """Scan a curriculum mother .md file for canonical spelling, pastoral red-lines, and jargon."""
    errors = []
    warnings = []
    info = []

    if not os.path.exists(md_path):
        return [f"Markdown file not found: {md_path}"], warnings, info

    raw = open(md_path, encoding="utf-8").read()
    lines = raw.splitlines()
    is_teacher = md_path.lower().endswith(".teacher.md")
    glossary = glossary or {}

    in_frontmatter = False
    body_start_line = 0
    if lines and lines[0].strip() == "---":
        in_frontmatter = True
        for idx in range(1, len(lines)):
            if lines[idx].strip() == "---":
                in_frontmatter = False
                body_start_line = idx + 1
                break

    meta_markers = ("待校對", "偶作", "坊間", "印本", "原教材", "作「", "混用", "統一")
    trauma_guardrail_markers = ("刻意不採用", "先接住", "不追問", "受虐、墮胎", "卡點", "不用", "不搬")

    vi_rules = glossary.get("forbidden_terms", {}).get("vi", [])
    jargon_patterns = [
        (r"\bstudy[\s_]?pack\b", "工程黑話 'study pack' 不應出現在學員/教師母稿正文"),
        (r"\b(?:TODO|FIXME|TBD)\s*:", "母稿殘留開發標記 TODO/FIXME/TBD"),
    ]

    for lineno in range(body_start_line + 1, len(lines) + 1):
        line = lines[lineno - 1]
        loc = f"{md_path}:{lineno}"

        is_meta_note = is_teacher and any(m in line for m in meta_markers)

        if "不致滅亡" in line:
            msg = f"[{loc}] 出現「不致滅亡」：和合本統一用「不至滅亡」"
            (warnings if is_meta_note else errors).append(msg)

        if "阿門" in line:
            msg = f"[{loc}] 出現「阿門」：和合本統一用「阿們」"
            (warnings if is_meta_note else errors).append(msg)

        if "儆醒" in line:
            msg = f"[{loc}] 出現「儆醒」：和合本統一用「警醒」"
            (warnings if is_meta_note else errors).append(msg)

        if "衪" in line:
            errors.append(f"[{loc}] 出現錯字「衪」（示字旁），請改為「祂」")

        if "籐牌" in line and "盾牌" not in line:
            warnings.append(f"[{loc}] 出現「籐牌」，請依和合本統一為「盾牌」（或加註對照說明）")

        if "墮胎" in line:
            allowed_trauma_line = is_teacher and any(m in line for m in trauma_guardrail_markers)
            if not allowed_trauma_line:
                errors.append(f"[{loc}] 牧養紅線違規：出現「墮胎」（僅教師附錄固定創傷轉介／刻意不採用條目允許）")

        for rule in vi_rules:
            pat = rule.get("pattern", "")
            if pat and re.search(pat, line):
                msg = f"[{loc}] 越文禁詞 '{pat}': {rule.get('reason')}"
                if rule.get("severity") == "error":
                    errors.append(msg)
                else:
                    warnings.append(msg)

        for pat, reason in jargon_patterns:
            if re.search(pat, line, re.I):
                errors.append(f"[{loc}] {reason}")

    if not errors and not warnings:
        info.append(f"Mother markdown OK: {md_path}")
    else:
        info.append(f"Mother markdown scanned: {md_path}")
    return errors, warnings, info


def expand_md_inputs(md_inputs):
    """Expand file paths, globs, and directories into sorted unique .md file paths."""
    paths = []
    seen = set()
    for item in md_inputs or []:
        if os.path.isdir(item):
            candidates = sorted(glob.glob(os.path.join(item, "*.md")))
        elif any(ch in item for ch in ("*", "?", "[")):
            candidates = sorted(glob.glob(item))
        else:
            candidates = [item]
        for c in candidates:
            norm = os.path.normpath(c)
            if norm not in seen:
                seen.add(norm)
                paths.append(c)
    return paths


def main():
    parser = argparse.ArgumentParser(description="Validate Bible100 study pack JSON and/or mother markdown drafts.")
    parser.add_argument("--file", required=False, help="Path to *_study_pack.json")
    parser.add_argument("--strict", action="store_true", help="Fail if V2 schema fields are missing")
    parser.add_argument("--md", nargs="+", required=False, help="Mother markdown path(s), glob(s), or directory(ies) to scan")
    args = parser.parse_args()

    if not args.file and not args.md:
        parser.error("Provide at least one of --file or --md")

    total_errors = []
    total_warnings = []

    if args.file:
        errors, warnings, info = validate_pack(args.file, strict=args.strict)
        print(f"=== Bible100 Study Pack Audit: {args.file} ===")
        for item in info:
            print(f"  [OK]   {item}")
        for w in warnings:
            print(f"  [WARN] {w}")
        for e in errors:
            print(f"  [ERR]  {e}")
        total_errors.extend(errors)
        total_warnings.extend(warnings)

    if args.md:
        glossary = json.load(open(GLOSSARY_PATH, encoding="utf-8")) if os.path.exists(GLOSSARY_PATH) else {}
        md_files = expand_md_inputs(args.md)
        print(f"=== Bible100 Mother Markdown Audit ({len(md_files)} file(s)) ===")
        for md_path in md_files:
            m_err, m_warn, m_info = validate_markdown_file(md_path, glossary=glossary)
            for item in m_info:
                print(f"  [OK]   {item}")
            for w in m_warn:
                print(f"  [WARN] {w}")
            for e in m_err:
                print(f"  [ERR]  {e}")
            total_errors.extend(m_err)
            total_warnings.extend(m_warn)

    print(f"Summary: {len(total_errors)} error(s), {len(total_warnings)} warning(s)")
    raise SystemExit(1 if total_errors else 0)


if __name__ == "__main__":
    main()
