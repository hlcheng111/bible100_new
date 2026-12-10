# -*- coding: utf-8 -*-
"""Build js/b100_canon_verses.js with 100% verbatim 4-language official Scriptures
(CUV Traditional, KJV, VI 1934, ID AYT) for all 36 Four Pillars lessons.

Run: python scripts/build_canon_verses_36.py
"""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BIBLES = ROOT / "data" / "bibles"
CURRICULUM = ROOT / "docs" / "curriculum"
OUT_JS = ROOT / "js" / "b100_canon_verses.js"

# Canonical 66-book lookup: number -> (zh_full, zh_short, en_short, vi_short, id_short)
BOOKS: dict[int, tuple[str, str, str, str, str]] = {
    1: ("創世記", "創", "Gen", "Sáng", "Kej"),
    2: ("出埃及記", "出", "Exod", "Xuất", "Kel"),
    3: ("利未記", "利", "Lev", "Lê", "Im"),
    4: ("民數記", "民", "Num", "Dân", "Bil"),
    5: ("申命記", "申", "Deut", "Phục", "Ul"),
    6: ("約書亞記", "書", "Josh", "Giô-suê", "Yos"),
    7: ("士師記", "士", "Judg", "Các Quan Xét", "Hak"),
    8: ("路得記", "得", "Ruth", "Ru-tơ", "Rut"),
    9: ("撒母耳記上", "撒上", "1 Sam", "1 Sa", "1 Sam"),
    10: ("撒母耳記下", "撒下", "2 Sam", "2 Sa", "2 Sam"),
    11: ("列王紀上", "王上", "1 Kgs", "1 Vua", "1 Raj"),
    12: ("列王紀下", "王下", "2 Kgs", "2 Vua", "2 Raj"),
    13: ("歷代志上", "代上", "1 Chr", "1 Sử", "1 Taw"),
    14: ("歷代志下", "代下", "2 Chr", "2 Sử", "2 Taw"),
    15: ("以斯拉記", "拉", "Ezra", "Ê-xơ-ra", "Ezr"),
    16: ("尼希米記", "尼", "Neh", "Nê-hê-mi", "Neh"),
    17: ("以斯帖記", "斯", "Esth", "Ê-xơ-tê", "Est"),
    18: ("約伯記", "伯", "Job", "Gióp", "Ayb"),
    19: ("詩篇", "詩", "Ps", "Thi", "Mzm"),
    20: ("箴言", "箴", "Prov", "Châm", "Ams"),
    21: ("傳道書", "傳", "Eccl", "Truyền", "Pkh"),
    22: ("雅歌", "歌", "Song", "Nhã", "Kid"),
    23: ("以賽亞書", "賽", "Isa", "Ê-sai", "Yes"),
    24: ("耶利米書", "耶", "Jer", "Giê-rê-mi", "Yer"),
    25: ("耶利米哀歌", "哀", "Lam", "Ca Thương", "Rat"),
    26: ("以西結書", "結", "Ezek", "Ê-xê-chi-ên", "Yeh"),
    27: ("但以理書", "但", "Dan", "Đa-ni-ên", "Dan"),
    28: ("何西阿書", "何", "Hos", "Ô-sê", "Hos"),
    29: ("約珥書", "珥", "Joel", "Giô-ên", "Yl"),
    30: ("阿摩司書", "摩", "Amos", "A-mốt", "Am"),
    31: ("俄巴底亞書", "俄", "Obad", "Áp-đia", "Ob"),
    32: ("約拿書", "拿", "Jonah", "Giô-na", "Yun"),
    33: ("彌迦書", "彌", "Mic", "Mi-chê", "Mi"),
    34: ("那鴻書", "鴻", "Nah", "Na-hum", "Nah"),
    35: ("哈巴谷書", "哈", "Hab", "Ha-ba-cúc", "Hab"),
    36: ("西番雅書", "番", "Zeph", "Sô-phô-ni", "Zef"),
    37: ("哈該書", "該", "Hag", "A-ghê", "Hag"),
    38: ("撒迦利亞書", "亞", "Zech", "Xa-cha-ri", "Za"),
    39: ("瑪拉基書", "瑪", "Mal", "Ma-la-chi", "Mal"),
    40: ("馬太福音", "太", "Matt", "Mat", "Mat"),
    41: ("馬可福音", "可", "Mark", "Mác", "Mrk"),
    42: ("路加福音", "路", "Luke", "Lu-ca", "Luk"),
    43: ("約翰福音", "約", "Jn", "Giăng", "Yoh"),
    44: ("使徒行傳", "徒", "Acts", "Công", "Kis"),
    45: ("羅馬書", "羅", "Rom", "Rô-ma", "Rm"),
    46: ("哥林多前書", "林前", "1 Cor", "1 Cô", "1 Kor"),
    47: ("哥林多後書", "林後", "2 Cor", "2 Cô", "2 Kor"),
    48: ("加拉太書", "加", "Gal", "Ga-la-ti", "Gal"),
    49: ("以弗所書", "弗", "Eph", "Ê-phê-sô", "Ef"),
    50: ("腓立比書", "腓", "Phil", "Phi-líp", "Flp"),
    51: ("歌羅西書", "西", "Col", "Cô-lô-se", "Kol"),
    52: ("帖撒羅尼迦前書", "帖前", "1 Thess", "1 Tê", "1 Tes"),
    53: ("帖撒羅尼迦後書", "帖後", "2 Thess", "2 Tê", "2 Tes"),
    54: ("提摩太前書", "提前", "1 Tim", "1 Ti", "1 Tim"),
    55: ("提摩太後書", "提後", "2 Tim", "2 Ti", "2 Tim"),
    56: ("提多書", "多", "Titus", "Tít", "Tit"),
    57: ("腓利門書", "門", "Phlm", "Phi-lê-môn", "Flm"),
    58: ("希伯來書", "來", "Heb", "Hê-bơ-rơ", "Ibr"),
    59: ("雅各書", "雅", "Jas", "Gia-cơ", "Yak"),
    60: ("彼得前書", "彼前", "1 Pet", "1 Phi", "1 Ptr"),
    61: ("彼得後書", "彼後", "2 Pet", "2 Phi", "2 Ptr"),
    62: ("約翰一書", "約壹", "1 Jn", "1 Giăng", "1 Yoh"),
    63: ("約翰二書", "約貳", "2 Jn", "2 Giăng", "2 Yoh"),
    64: ("約翰三書", "約參", "3 Jn", "3 Giăng", "3 Yoh"),
    65: ("猶大書", "猶", "Jude", "Giu-đe", "Yud"),
    66: ("啟示錄", "啟", "Rev", "Khải", "Why"),
}

ZH_TO_NUM: dict[str, int] = {}
for num, (zh_full, zh_short, *_rest) in BOOKS.items():
    ZH_TO_NUM[zh_full] = num
    ZH_TO_NUM[zh_short] = num


def clean_cuv(raw: str) -> str:
    s = re.sub(r"<[^>]+>|\{|\}|\u3000", "", raw)
    s = re.sub(r"\s+", " ", s).strip()
    # Normalize Bible100 canonical CUV spelling
    s = s.replace("不致滅亡", "不至滅亡").replace("儆醒", "警醒").replace("阿門", "阿們").replace("衪", "祂")
    return s


def clean_latin(raw: str) -> str:
    s = re.sub(r"<[^>]+>", "", raw)
    s = re.sub(r"\s+", " ", s).strip()
    s = re.sub(r"\s+([,.;:?!\)\]])", r"\1", s)
    return s


def load_bibles() -> tuple[dict, dict, dict, dict]:
    cuv_raw = json.loads((BIBLES / "信望愛(和合本).json").read_text(encoding="utf-8"))["Bible"]["data"]
    cuv = {(int(r["Book"]), int(r["Chapter"]), int(r["Verse"])): clean_cuv(r["Scripture"]) for r in cuv_raw}

    def load_clean(name: str) -> dict[tuple[int, int, int], str]:
        rows = json.loads((BIBLES / "clean" / name).read_text(encoding="utf-8"))["data"]
        return {(int(r["b"]), int(r["c"]), int(r["v"])): clean_latin(r["t"]) for r in rows}

    kjv = load_clean("KJV.json")
    vi = load_clean("vi1934.json")
    id_ayt = load_clean("id_ayt.json")
    return cuv, kjv, vi, id_ayt


def parse_ref(ref_str: str) -> tuple[int, int, int, int]:
    m = re.match(r"^([^\d\s]+)\s*(\d+):(\d+)(?:[–\-](\d+))?(?:\s*[上中下])?$", ref_str.strip())
    if not m:
        raise ValueError(f"Cannot parse scripture reference: {ref_str!r}")
    book_name, chap_s, v1_s, v2_s = m.groups()
    if book_name not in ZH_TO_NUM:
        raise KeyError(f"Unknown Traditional Chinese book name: {book_name!r}")
    b = ZH_TO_NUM[book_name]
    c = int(chap_s)
    v1 = int(v1_s)
    v2 = int(v2_s) if v2_s else v1
    return b, c, v1, v2


def canonical_key(b: int, c: int, v1: int, v2: int) -> str:
    return f"{b}:{c}:{v1}" if v1 == v2 else f"{b}:{c}:{v1}-{v2}"


def join_range(table: dict[tuple[int, int, int], str], b: int, c: int, v1: int, v2: int, sep: str = " ") -> str:
    parts = []
    for v in range(v1, v2 + 1):
        txt = table.get((b, c, v))
        if not txt:
            raise KeyError(f"Missing verse {(b, c, v)}")
        parts.append(txt)
    return sep.join(parts)


def collect_lesson_refs() -> tuple[dict[str, list[str]], list[tuple[int, int, int, int]]]:
    lesson_keys: dict[str, list[str]] = {}
    unique_ranges: dict[str, tuple[int, int, int, int]] = {}

    # Always include pillar core passages
    for core_ref in ("約翰福音 3:16", "馬太福音 6:9–13", "以弗所書 6:10–18"):
        b, c, v1, v2 = parse_ref(core_ref)
        unique_ranges[canonical_key(b, c, v1, v2)] = (b, c, v1, v2)

    for track, count in (("t1", 6), ("t2", 10), ("t3", 10), ("t4", 10)):
        for n in range(1, count + 1):
            uid = f"T4-{track.upper()}-L{n}"
            md_path = CURRICULUM / track / f"L{n}.md"
            txt = md_path.read_text(encoding="utf-8")
            m = re.search(r"### 本課必背經文.*?(?=\n##|\Z)", txt, re.S)
            keys: list[str] = []
            if uid == "T4-T1-L1":
                keys.append("43:3:16")
            if m:
                for raw_ref in re.findall(r"（([^）]*\d+:\d+[^）]*)）", m.group(0)):
                    b, c, v1, v2 = parse_ref(raw_ref)
                    k = canonical_key(b, c, v1, v2)
                    unique_ranges[k] = (b, c, v1, v2)
                    if k not in keys:
                        keys.append(k)
            lesson_keys[uid] = keys

    ordered_ranges = sorted(unique_ranges.values(), key=lambda x: (x[0], x[1], x[2], x[3]))
    return lesson_keys, ordered_ranges


def main() -> None:
    cuv, kjv, vi, id_ayt = load_bibles()
    lesson_keys, ordered_ranges = collect_lesson_refs()

    verses_out: dict[str, dict] = {}
    for b, c, v1, v2 in ordered_ranges:
        key = canonical_key(b, c, v1, v2)
        _zh_full, zh_s, en_s, vi_s, id_s = BOOKS[b]
        span = f"{c}:{v1}" if v1 == v2 else f"{c}:{v1}-{v2}"
        verses_out[key] = {
            "ref": {
                "zh": f"{zh_s} {span}",
                "en": f"{en_s} {span}",
                "vi": f"{vi_s} {span}",
                "id": f"{id_s} {span}",
            },
            "cuv": join_range(cuv, b, c, v1, v2, sep=""),
            "kjv": join_range(kjv, b, c, v1, v2, sep=" "),
            "vi1934": join_range(vi, b, c, v1, v2, sep=" "),
            "id_ayt": join_range(id_ayt, b, c, v1, v2, sep=" "),
            "source": {"cuv": "CUV", "kjv": "KJV", "vi1934": "VI 1934", "id_ayt": "ID AYT"},
        }

    # Sanity verification across all 4 translations
    for k, row in verses_out.items():
        for lang_k in ("cuv", "kjv", "vi1934", "id_ayt"):
            if not row[lang_k]:
                raise RuntimeError(f"Empty {lang_k} text for {k}")

    js_header = """/**
 * Bible100 · 四寶 36 課課頁引經「正式譯本」總表（非 AI，自動由本機四語聖經 JSON 抽取鎖定）
 * 來源標記：cuv=和合本繁體、kjv=KJV、vi1934=越文1934、id_ayt=印尼 AYT
 * 產生器：scripts/build_canon_verses_36.py（切勿手工亂改經文）
 * Key 格式：「書號:章:節」或「書號:章:節-節」
 */
(function (global) {
  "use strict";

"""
    js_body = (
        "  var VERSES = " + json.dumps(verses_out, ensure_ascii=False, indent=2) + ";\n\n"
        "  var LESSON_VERSES = " + json.dumps(lesson_keys, ensure_ascii=False, indent=2) + ";\n\n"
    )
    js_footer = """  function get(key) {
    return VERSES[String(key || "").trim()] || null;
  }

  function getForLesson(lessonId) {
    var keys = LESSON_VERSES[String(lessonId || "").trim()] || [];
    return keys.map(function (k) {
      return { key: k, data: VERSES[k] || null };
    }).filter(function (x) { return !!x.data; });
  }

  function pickText(row, prefer) {
    if (!row) return "";
    prefer = prefer || "cuv";
    if (prefer === "zh" || prefer === "zh-Hant" || prefer === "cn") prefer = "cuv";
    if (prefer === "en") prefer = "kjv";
    if (prefer === "vi") prefer = "vi1934";
    if (prefer === "id") prefer = "id_ayt";
    return row[prefer] || row.cuv || row.kjv || "";
  }

  function pickRef(row, locale) {
    if (!row || !row.ref) return "";
    locale = locale || "zh";
    if (locale === "zh-Hant" || locale === "cn") locale = "zh";
    return row.ref[locale] || row.ref.zh || "";
  }

  global.B100CanonVerses = {
    VERSES: VERSES,
    LESSON_VERSES: LESSON_VERSES,
    get: get,
    getForLesson: getForLesson,
    pickText: pickText,
    pickRef: pickRef,
  };
})(typeof window !== "undefined" ? window : this);
"""
    OUT_JS.write_text(js_header + js_body + js_footer, encoding="utf-8")
    print(f"OK {OUT_JS.relative_to(ROOT)} | unique_verses={len(verses_out)} | lessons_mapped={len(lesson_keys)} | bytes={OUT_JS.stat().st_size}")


if __name__ == "__main__":
    main()
