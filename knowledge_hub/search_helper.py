# -*- coding: utf-8 -*-
"""
Traditional <-> Simplified Chinese query expansion & smart search helper.
Ensures searching "聖經" also matches "圣经", and searching "圣哉" matches "聖哉",
including 2-character CJK substring queries that SQLite unicode61 misses.
"""

from __future__ import annotations

# High-frequency Traditional -> Simplified pairs for Bible, Hymnology, Music, Humanities
_T2S_PAIRS = (
    "聖圣經经詩诗讚赞頌颂樂乐調调節节傳传學学歷历畫画書书藝艺術术國国語语"
    "文文聽听聲声譜谱簡简體体雲云網网資资庫库隱隐實实總总錄录類类編编碼码號号"
    "導导圖图視视頻频音音響响靈灵愛爱榮荣歸归獻献禱祷啟启贖赎義义悔悔喜喜"
    "哀哀傷伤靜静門门訓训練练無无紅红華华臺台灣湾廣广東东亞亚歐欧羅罗臘腊"
    "猶犹舊旧約约創创記记講讲課课釋释註注證证據据代代頁页檔档夾夹徑径盤盘"
    "倉仓館馆單单階阶弦弦鋼钢獨独會会敬敬奉奉養养輔辅兒儿師师培培"
    "主主耶耶穌稣基基神神"
)

_T2S: dict[str, str] = {}
_S2T: dict[str, str] = {}
for i in range(0, len(_T2S_PAIRS) - 1, 2):
    t, s = _T2S_PAIRS[i], _T2S_PAIRS[i + 1]
    if t != s:
        _T2S[t] = s
        _S2T[s] = t


def expand_cjk_variants(query: str) -> list[str]:
    """Return unique [original, simplified, traditional] variants of a query."""
    q = query.strip()
    if not q:
        return []
    sim = "".join(_T2S.get(ch, ch) for ch in q)
    tra = "".join(_S2T.get(ch, ch) for ch in q)
    variants = []
    for v in (q, sim, tra):
        if v and v not in variants:
            variants.append(v)
    return variants
