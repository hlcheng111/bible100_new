# -*- coding: utf-8 -*-
"""
v1.1 Hybrid Taxonomy:
- LCC (Library of Congress Classification)
- True Dewey Decimal (杜威十進制: 220 聖經, 264/782.27 崇拜聖詩, 781 樂理, 700 藝術, etc.)
- Zheng's Hymnology Code (鄭氏聖詩碼, reserved/inferred for hymns)
- Media Attribute Code (IMG-SCO, DOC-PDF, VID-MP4, etc.)
Supports both Traditional & Simplified Chinese keywords.
"""

from __future__ import annotations
import os
import re
from dataclasses import dataclass
from typing import Tuple


@dataclass(frozen=True)
class Classification:
    lcc_class: str        # e.g. "BV", "BS", "M", "N"
    lcc_label: str        # e.g. "實用神學、崇拜與聖詩學"
    dewey_sub: str        # True Dewey e.g. "782.27", "220.6", "781.2"
    zheng_code: str       # Zheng hymnology code if applicable, else ""
    subject_path: str     # e.g. "實用神學與聖詩 > 聖詩與詩集"
    media_code: str       # e.g. "IMG-SCO", "DOC-PDF", "VID-MP4"
    media_type: str       # e.g. "image", "pdf", "doc", "ppt", "audio", "video", "web", "other"
    call_number: str      # e.g. "BV | 782.27 | IMG-SCO"


LCC_CLASSES = {
    "BS": "聖經研究與查經教材",
    "BR": "教會歷史",
    "BT": "教義神學與基要真理",
    "BV": "實用神學、崇拜與聖詩學",
    "BQ": "佛教與東方宗教比較",
    "M":  "音樂、樂理、總譜與聲樂",
    "B":  "哲學、心理學與人格探索",
    "D":  "中外歷史與博物館典藏",
    "G":  "地理與旅遊文化",
    "H":  "社會、經濟、管理思維",
    "N":  "藝術、美術、書畫與建築",
    "P":  "語文、語言學習與中外文學",
    "Q":  "科學、醫藥與跨學科學習",
    "T":  "電腦科技、應用與筆記導圖",
    "U":  "軍事與戰略",
    "Z":  "圖書目錄、OCR掃描、網站與軟體典藏",
}


# Ordered rules: specific religious/music/hymn rules BEFORE broad philosophy/archive rules.
# (regex_pattern, lcc_class, true_dewey, subject_path)
CLASS_RULES: list[tuple[str, str, str, str]] = [
    # 1. 聖詩學 / 崇拜 / 詩歌本 (BV + Dewey 782.27 / 264)
    (r"(實用聖詩|实用圣诗|hymn|聖樂|圣乐|hkcms|smscatalog|詩歌本|诗歌本|頌主|颂主|讚美詩|赞美诗|讚美|赞美|生命聖詩|生命圣诗|世紀頌讚|世纪颂赞|聖徒詩歌|圣徒诗歌|聖徒短歌|圣徒短歌|教會聖詩|教会圣诗|和散那|聖詠|圣咏|聖歌|圣歌|靈音|灵音|敬拜團|敬拜团|心靈的歌|心灵的歌|神詩|神诗|天歌|原創詩歌|原创诗歌|和弦簡譜|和弦简谱)", "BV", "782.27", "實用神學與聖詩 > 聖詩與詩歌本"),
    (r"(實用崇拜|实用崇拜|worship|更美的事奉)", "BV", "264.00", "實用神學與聖詩 > 崇拜學與事奉"),
    (r"(事工培訓|事工培训|教牧|church planting|士每拿|空中神學院|空中神学院)", "BV", "253.00", "實用神學與聖詩 > 教牧與事工培訓"),
    (r"(主日學|主日学|師資培訓|师资培训|四重寶貝|四重宝贝|s0[0-5]|兒童天地|儿童天地)", "BV", "268.00", "實用神學與聖詩 > 兒童與主日學教材"),

    # 2. 聖經研究 (BS + Dewey 220)
    (r"(聖經|圣经|bible|無愧工人|无愧工人|一百步|百步|walk thru|四律|精讀|精读|析義|析义|holy land|聖地|圣地|theword|新約|新约|舊約|旧约)", "BS", "220.60", "聖經研究 > 聖經百步與研經教材"),

    # 3. 教會歷史與基督教 (BR + Dewey 270)
    (r"(church history|教會歷史|教会历史|church_web|church\s+mp4|基督教)", "BR", "270.00", "教會歷史 > 教會史與基督教文獻"),

    # 4. 教義神學 (BT + Dewey 230)
    (r"(教義神學|教义神学|世界觀|世界观|神學|神学)", "BT", "230.00", "教義神學 > 系統與基要神學"),

    # 5. 音樂與樂理 (M + Dewey 780/781) — placed BEFORE general archive rules
    (r"(music theory|樂理|乐理|音樂理論|音乐理论|節奏|节奏|視唱|视唱|music score|classical|樂器|乐器|歌唱|合唱|音樂_應用|音乐_应用|音樂_聲樂|音乐_声乐|music graphic|music\s+longplay|download music|混音|web music)", "M", "781.20", "音樂 > 樂理、視唱與演奏"),

    # 6. 其他宗教 (BQ / B)
    (r"(佛法|佛教|佛學|佛学)", "BQ", "294.30", "宗教比較 > 佛教與東方宗教"),
    (r"(學問_宗教|学问_宗教)", "B", "200.00", "哲學與宗教 > 宗教學"),

    # 7. 哲學與心理 (B + Dewey 100/150)
    (r"(學問_哲学|学问_哲学|哲學|哲学)", "B", "100.00", "哲學與心理 > 哲學思想"),
    (r"(學問_心理學|学问_心理学|人格測試|人格测试|mbti)", "B", "150.00", "哲學與心理 > 心理學與人格"),

    # 8. 歷史與博物館 (D + Dewey 900/951)
    (r"(歷史_中國|历史_中国|博物館_中國|博物馆_中国)", "D", "951.00", "歷史 > 中國歷史與博物"),
    (r"(歷史_外國|历史_外国|博物館_外國|博物馆_外国)", "D", "909.00", "歷史 > 世界歷史與博物"),

    # 9. 地理與旅遊 (G + Dewey 910)
    (r"(學問_地理|学问_地理|旅遊_中國|旅游_中国|旅遊_外國|旅游_外国)", "G", "910.00", "地理與旅遊 > 地理與人文旅遊"),

    # 10. 社會、經濟、管理 (H + Dewey 300/330/658)
    (r"(社會學人類學|社会学人类学)", "H", "301.00", "社會與管理 > 社會學與人類學"),
    (r"(經濟財務|经济财务)", "H", "330.00", "社會與管理 > 經濟與財務"),
    (r"(管理思維|管理思维|business\s*&\s*management)", "H", "658.00", "社會與管理 > 管理思維"),

    # 11. 藝術、書畫、建築 (N + Dewey 700/720/759)
    (r"(藝術_書畫_中國|艺术_书画_中国)", "N", "759.95", "藝術 > 中國書畫"),
    (r"(藝術_書畫_西方|艺术_书画_西方)", "N", "759.00", "藝術 > 西方書畫"),
    (r"(學問_建築_中國|学问_建筑_中国)", "N", "722.10", "藝術 > 中國建築"),
    (r"(藝術__美術|艺术__美术|ppt_arts|grαphic|graphic|infographic)", "N", "700.00", "藝術 > 美術與資訊圖表"),

    # 12. 語文與文學 (P + Dewey 400/800)
    (r"(學問_文學_中國|学问_文学_中国|語文-中文|语文-中文)", "P", "895.10", "語文與文學 > 中文與中國文學"),
    (r"(學問_文學_外国|学问_文学_外国|語文\s*英文|语文\s*英文|語言學習|语言学习)", "P", "400.00", "語文與文學 > 外國文學與語言"),

    # 13. 科學、醫藥、軍事、電腦應用 (Q/T/U)
    (r"(學問_醫葯|学问_医药|醫藥|医药)", "Q", "610.00", "科學與應用 > 醫藥健康"),
    (r"(跨學科學習|跨学科学习)", "Q", "500.00", "科學與應用 > 跨學科學習"),
    (r"(應用_電腦|应用_电脑|應用_筆記導圖|应用_笔记导图|應用_生活|应用_生活|computer)", "T", "004.00", "科學與應用 > 電腦與生活筆記"),
    (r"(學問_軍事|学问_军事)", "U", "355.00", "軍事 > 軍事知識"),

    # 14. 典藏、圖書、備份、軟體 (Z + Dewey 000/010) — note: generic "download" removed!
    (r"(6万本图书|ocr\s*scan|web\s*bk|joomla|flippingbook|photo\s*\(|software|program|資料導航|资料导航|本地资源库|temp\s*ppt)", "Z", "010.00", "總類典藏 > 圖書、網頁備份與軟體"),
]


EXT_TO_MEDIA: dict[str, Tuple[str, str]] = {
    ".pdf":  ("DOC-PDF", "pdf"),
    ".doc":  ("DOC-WORD", "doc"),
    ".docx": ("DOC-WORD", "doc"),
    ".ppt":  ("DOC-PPT", "ppt"),
    ".pptx": ("DOC-PPT", "ppt"),
    ".txt":  ("DOC-TXT", "text"),
    ".md":   ("DOC-TXT", "text"),
    ".rtf":  ("DOC-TXT", "text"),
    ".htm":  ("DOC-WEB", "web"),
    ".html": ("DOC-WEB", "web"),
    ".csv":  ("DOC-DAT", "data"),
    ".json": ("DOC-DAT", "data"),
    ".xlsx": ("DOC-DAT", "data"),
    ".xls":  ("DOC-DAT", "data"),
    ".jpg":  ("IMG-GEN", "image"),
    ".jpeg": ("IMG-GEN", "image"),
    ".png":  ("IMG-GEN", "image"),
    ".webp": ("IMG-GEN", "image"),
    ".gif":  ("IMG-GEN", "image"),
    ".bmp":  ("IMG-GEN", "image"),
    ".svg":  ("IMG-GEN", "image"),
    ".mp3":  ("AUD-MP3", "audio"),
    ".wav":  ("AUD-WAV", "audio"),
    ".m4a":  ("AUD-M4A", "audio"),
    ".mid":  ("AUD-MID", "audio"),
    ".midi": ("AUD-MID", "audio"),
    ".mp4":  ("VID-MP4", "video"),
    ".mkv":  ("VID-MP4", "video"),
    ".avi":  ("VID-AVI", "video"),
    ".flv":  ("VID-FLV", "video"),
    ".mov":  ("VID-MP4", "video"),
    ".wmv":  ("VID-WMV", "video"),
    ".zip":  ("ARC-ZIP", "archive"),
    ".rar":  ("ARC-ZIP", "archive"),
    ".7z":   ("ARC-ZIP", "archive"),
    ".exe":  ("APP-EXE", "software"),
    ".msi":  ("APP-EXE", "software"),
}


def classify_path(rel_path: str, filename: str = "", storage_id: str = "") -> Classification:
    """Assign LCC + True Dewey + Zheng code + Media attribute code."""
    combined = f"{rel_path} {filename}".lower()

    lcc_class = "Z"
    dewey_sub = "000.00"
    subject_path = "總類典藏 > 待編目"
    zheng_code = ""

    # Storage-level defaults before keyword matching
    lock_bv = False
    if storage_id in {"C_HYMNBOOK", "F_PH_HYMN"}:
        lcc_class = "BV"
        dewey_sub = "782.27"
        subject_path = "實用神學與聖詩 > 聖詩與詩歌本"
        lock_bv = True
    elif storage_id == "F_BIBLE_MP4":
        lcc_class = "BS"
        dewey_sub = "220.60"
        subject_path = "聖經研究 > 聖經影音教材"

    if not lock_bv:
        for pattern, lcc, dewey, subj in CLASS_RULES:
            if re.search(pattern, combined, re.IGNORECASE):
                lcc_class = lcc
                dewey_sub = dewey
                subject_path = subj
                break

    # Extract Zheng-style history code if present in path/filename (e.g. H04B-01J, E03D_03A, D02-03A)
    m_zheng = re.search(r"\b([A-N]\d{2}[A-Z]?[-_]\d{2}[A-Z]?)\b", f"{rel_path} {filename}")
    if lcc_class == "BV" and m_zheng:
        zheng_code = m_zheng.group(1)

    ext = os.path.splitext(filename or rel_path)[1].lower()
    media_code, media_type = EXT_TO_MEDIA.get(ext, ("OTH-BIN", "other"))

    if media_type == "image":
        if any(k in combined for k in ("歌谱", "歌譜", "簡譜", "简谱", "樂譜", "乐谱", "score", "hymn", "诗歌本", "詩歌本")):
            media_code = "IMG-SCO"
        elif any(k in combined for k in ("infograph", "chart", "導圖", "导图", "年代", "四律")):
            media_code = "IMG-INF"

    call_parts = [lcc_class, dewey_sub]
    if zheng_code:
        call_parts.append(zheng_code)
    call_parts.append(media_code)
    call_number = " | ".join(call_parts)

    return Classification(
        lcc_class=lcc_class,
        lcc_label=LCC_CLASSES.get(lcc_class, "其他"),
        dewey_sub=dewey_sub,
        zheng_code=zheng_code,
        subject_path=subject_path,
        media_code=media_code,
        media_type=media_type,
        call_number=call_number,
    )
