# -*- coding: utf-8 -*-
"""Expand wave/thick-shell seed lessons into T1-gold parity packs for T3/T4."""
from __future__ import annotations

from typing import Any


def _step(num, chip, title, action, script, verses, theology, qaQ, qaA, stage):
    return {
        "num": num, "chip": chip, "title": title, "action": action, "script": script,
        "verses": verses, "theology": theology, "qaQ": qaQ, "qaA": qaA, "stage": stage,
    }


def _parse_quiz(raw: list[str]) -> list[dict]:
    out = []
    for i, line in enumerate(raw or []):
        if "？" in line or "?" in line:
            sep = "？" if "？" in line else "?"
            q, _, rest = line.partition(sep)
            ans = rest.replace("　", " ").strip(" ：:")
            opts = [ans or "（見課文）", "無關選項 A", "無關選項 B", "無關選項 C"]
            out.append({"q": q.strip() + "？", "opts": opts, "ans": 0})
        else:
            out.append({"q": f"本課要點 {i+1}？", "opts": [line, "無關", "無關", "無關"], "ans": 0})
    while len(out) < 5:
        out.append({"q": f"本課檢核 {len(out)+1}？", "opts": ["見標準版走位與口訣", "跳過", "羞辱同學", "獵巫"], "ans": 0})
    return out[:5]


def _teacher_dict(teacher: list[str] | str, pastor: str) -> dict:
    if isinstance(teacher, dict):
        return teacher
    bits = teacher if isinstance(teacher, list) else [str(teacher)]
    rhythm = next((b for b in bits if "時間" in b or "′" in b), "5′ 銜接｜15′ 走位｜10′ 應用｜10′ 互教｜5′ 禱")
    props = next((b.replace("道具：", "") for b in bits if "道具" in b), "字卡／圖卡")
    traps = next((b.replace("陷阱：", "") for b in bits if "陷阱" in b), pastor)
    return {
        "recruit": "適合本柱進度班級；溫暖任務式，不考試羞辱。",
        "rhythm": rhythm.replace("時間：", ""),
        "props": props,
        "traps": traps,
        "encourage": "肯定敢跟做、敢開口的一小步。",
    }


def expand(seed: dict[str, Any]) -> dict[str, Any]:
    lid = seed["id"]
    pillar = seed.get("pillar") or lid.split("-")[1].lower()
    logo = seed.get("logo") or pillar.upper()
    layer = seed.get("layer", "B")
    title = seed["title"]
    steps_raw = seed.get("steps") or []
    thumbs = seed.get("thumbs") or []
    hero = thumbs[0][1] if thumbs else f"../../images/t4/{pillar}/legacy/image001.jpg"
    gallery_extra = [t[1] for t in thumbs[1:3]] if len(thumbs) > 1 else []
    if not gallery_extra:
        gallery_extra = [f"../../images/t4/{pillar}/legacy/image002.jpg"]

    role_map = {
        "T4-T3-L1": "認信者", "T4-T3-L2": "敬拜創造主", "T4-T3-L3": "仰望十架者",
        "T4-T3-L4": "盼望者", "T4-T3-L5": "同行者", "T4-T3-L6": "家中一員",
        "T4-T3-L7": "相交／得赦", "T4-T3-L8": "永生盼望者",
        "T4-T4-L1": "站穩者", "T4-T4-L2": "束腰者", "T4-T4-L3": "護心者",
        "T4-T4-L4": "使者", "T4-T4-L5": "舉盾者", "T4-T4-L6": "戴盔者",
        "T4-T4-L7": "持劍者", "T4-T4-L8": "全副穿戴者",
    }
    game_map = {
        "T4-T3-L1": ("本課遊戲｜信經三段地圖", "父／子／靈＋盼望三區會亮；本課建全劇骨架。"),
        "T4-T3-L2": ("本課遊戲｜托住天地", "雙手打開托天地＋按胸護理。"),
        "T4-T3-L3": ("本課遊戲｜降生→十架線", "搖籃→前走→十架→埋葬節點。"),
        "T4-T3-L4": ("本課遊戲｜復活→升天→再來", "升起／指天／向前三段。"),
        "T4-T3-L5": ("本課遊戲｜鴿子降臨", "從頭撥至胸前：聖靈同在。"),
        "T4-T3-L6": ("本課遊戲｜屋頂之家", "雙手過頭中指相觸如家。"),
        "T4-T3-L7": ("本課遊戲｜握手＋甩脫", "相通握手；赦免大力甩開。"),
        "T4-T3-L8": ("本課遊戲｜倒下再起＋望天", "復活起來；永生望天。"),
        "T4-T4-L1": ("本課遊戲｜站穩＋六件點名", "雙腳站穩後點名六件順序。"),
        "T4-T4-L2": ("本課遊戲｜束帶子", "腰際束帶：真理綁穩。"),
        "T4-T4-L3": ("本課遊戲｜護心鏡", "雙手護胸：公義遮胸。"),
        "T4-T4-L4": ("本課遊戲｜穿鞋踏出", "踏步穿鞋：平安福音。"),
        "T4-T4-L5": ("本課遊戲｜舉盾滅火", "前臂橫舉：信心盾牌。"),
        "T4-T4-L6": ("本課遊戲｜戴盔守護", "雙手戴頭：救恩身分。"),
        "T4-T4-L7": ("本課遊戲｜持劍／持經", "向前持道：聖靈寶劍。"),
        "T4-T4-L8": ("本課遊戲｜六件串穿＋禱告", "前三＋後三＋舉手禱告收束。"),
    }
    glabel, ghint = game_map.get(lid, ("本課走位遊戲", "跟著演示做動作。"))

    steps = []
    for i, s in enumerate(steps_raw[:6], 1):
        if isinstance(s, dict):
            steps.append(s)
            continue
        num, action, title_s, chip = s[0], s[1], s[2], s[3] if len(s) > 3 else "節點"
        steps.append(_step(
            i, f"{i} {chip}", title_s, action,
            seed.get("cue", title),
            (seed.get("scripture") or "")[:40],
            chip, f"{title_s}是什麼？", action, "core" if i < 5 else "life",
        ))
    while len(steps) < 6:
        n = len(steps) + 1
        steps.append(_step(n, f"{n} 應用", "本課帶走", "說出一句口訣", seed.get("cue", ""), "", "應用", "帶走什麼？", seed.get("cue", ""), "life"))

    quotes = [{"text": q[0], "cite": q[1]} for q in (seed.get("quotes") or [])]
    while len(quotes) < 3:
        quotes.append({"text": seed.get("one", title), "cite": "本課一句"})

    truths = list(seed.get("truths") or [])
    while len(truths) < 3:
        truths.append("跟做走位，溫柔應用。")

    next_id = seed.get("next", "")
    prev_id = seed.get("prev", "")
    checkboxes = [
        "能完成本課必做走位",
        f"能說出口訣：{seed.get('cue', title)}",
        "能指出與上一課／下一課的銜接",
        "牧者護欄已提醒同工",
    ]
    climb = [
        {"q": "本課口訣？", "a": seed.get("cue", title)},
        {"q": "必做？", "a": seed.get("goal", "跟做走位")[:40]},
        {"q": "主經文焦點？", "a": (seed.get("scripture") or "")[:36]},
        {"q": "下一站？", "a": seed.get("next_label", "見導覽")},
    ]
    match = [
        {"id": "a", "left": "口訣", "right": seed.get("cue", "")[:20]},
        {"id": "b", "left": "動作1", "right": (steps_raw[0][1] if steps_raw else "開場")[:24]},
        {"id": "c", "left": "護欄", "right": (seed.get("pastor") or "")[:24]},
        {"id": "d", "left": "兒童", "right": (seed.get("child_one") or "")[:24]},
    ]
    child_do = list(seed.get("child_do") or ["跟著老師做動作。", "說出口訣一句。"])
    advance = list(seed.get("advance") or ["進深細節見 C／牧者。"])
    while len(advance) < 3:
        advance.append("學術／爭議細節不進標準版。")

    excuses = [
        {"q": "我跟不上動作怎辦？", "a": "慢速第二輪即可；重點記得口訣與一件帶走。"},
        {"q": "一定要背很長？", "a": "本課先穩口訣與走位；長文可分段。"},
        {"q": "小孩聽不懂？", "a": f"用兒童句：{seed.get('child_one', '跟老師做。')}"},
        {"q": "這跟生活有關嗎？", "a": seed.get("goal", "本週做一個小行動。")},
        {"q": "講太深了？", "a": "標準版只做走位；細節進進深／C。"},
        {"q": "我常缺課？", "a": "從本課口訣＋銜接句補起，再回看上一課。"},
    ]
    ai_tools = [
        {
            "title": "溫暖對話草稿",
            "desc": "學員卡住時。",
            "prompt": f"用經文脈絡溫暖回應學員對「{title}」的困惑。口訣：{seed.get('cue')}。勿羞辱，勿恐嚇。",
        },
        {
            "title": "兒童故事",
            "desc": "150 字內。",
            "prompt": f"寫 150 字兒童故事，主題：{seed.get('child_one', title)}。",
        },
        {
            "title": "討論題",
            "desc": "3 題。",
            "prompt": f"為主日學設計 3 個討論題，主題「{title}」，附教師提示。",
        },
        {
            "title": "越文橋接",
            "desc": "口訣。",
            "prompt": f"將「{seed.get('cue', title)}」翻成簡短英／越口訣各一句。",
        },
    ]
    tri = []
    for i, s in enumerate(steps[:6], 1):
        tri.append({
            "step": str(i),
            "gesture": s.get("chip", str(i)),
            "zh": s.get("action", "")[:40],
            "en": s.get("title", "")[:40],
            "vi": "(草稿) " + s.get("action", "")[:24],
        })

    old_ch = seed.get("old_ch") or (
        "../../cn/T4/chapters/chapter9.html" if pillar == "t3" else "../../cn/T4/chapters/chapter13.html"
    )
    old_label = seed.get("old_label") or ("舊 ch9" if pillar == "t3" else "舊 ch13")
    landing = seed.get("landing") or f"../../t4_{pillar}_landing.html"

    must = seed.get("must_interact") or (
        "跟做本課走位至少兩輪，並說出口訣：" + seed.get("cue", title)
    )

    return {
        "id": lid,
        "pillar": pillar,
        "logo": logo,
        "layer": layer,
        "title": title,
        "role": role_map.get(lid, "門徒"),
        "grade": "A-全劇" if layer == "A" else "B-MVP",
        "prev": prev_id,
        "next": next_id,
        "prev_label": seed.get("prev_label", "← 上一課"),
        "next_label": seed.get("next_label", "下一課 →"),
        "landing": landing,
        "old_ch": old_ch,
        "old_label": old_label,
        "hero_title": title,
        "hero_lead": seed.get("one", "") + " " + seed.get("link_a", ""),
        "hero_verse": (seed.get("scripture") or "").split("｜")[0],
        "cue": seed.get("cue", title),
        "one": seed.get("one", title),
        "goal": seed.get("goal", "能跟做走位並說出口訣。"),
        "scripture": seed.get("scripture", ""),
        "pastor_risk": seed.get("pastor", "溫柔教導；敏感個案轉介。"),
        "must_interact": must,
        "game_label": glabel,
        "game_hint": ghint,
        "hero_img": hero,
        "hero_cap": f"主視覺·{title}（lesson／legacy；待主題卡可替）",
        "path4": ["跟做走位", "聽溫暖教導", "過關檢核", "本課行動"],
        "quotes": quotes,
        "steps": steps,
        "truths": truths,
        "checkboxes": checkboxes,
        "thicken": list(seed.get("advance") or ["進深見 C"])[:3],
        "quiz": _parse_quiz(seed.get("quiz") or []),
        "climb": climb,
        "match": match,
        "child_story": seed.get("child_one", ""),
        "child_do": child_do,
        "advance_html_bits": advance,
        "pastor_box": "【牧者】" + seed.get("pastor", "溫柔牧養；勿羞辱。"),
        "greek_or_key": [
            "本課關鍵口訣：" + seed.get("cue", ""),
            "銜接：" + seed.get("link_a", ""),
            "兒童句：" + seed.get("child_one", ""),
            "進深：" + (advance[0] if advance else "見 C"),
        ],
        "teacher": _teacher_dict(seed.get("teacher") or [], seed.get("pastor", "")),
        "standard_focus": seed.get("goal", ""),
        "drill_30s": f"口訣？—{seed.get('cue', title)}！動作？—跟演示！帶走？—一小步！",
        "b_follow": [
            {"title": "經文連讀", "desc": seed.get("scripture", "")[:120]},
            {"title": "討論題", "desc": f"本週如何活出「{seed.get('cue', title)}」？"},
            {"title": "家庭卡", "desc": seed.get("child_one", "親子一起說出口訣。")},
            {"title": "銜接下課", "desc": seed.get("next_label", "見導覽")},
        ],
        "c_tools": [
            {"name": f"C・{logo}", "fit": "延伸", "desc": "../radiant/t4_index.html"},
            {"name": old_label, "fit": "備查", "desc": old_ch},
            {"name": f"{logo} Landing", "fit": "導覽", "desc": landing},
            {"name": "互教", "fit": "複習", "desc": "兩兩重做走位 2 分鐘"},
        ],
        "ai_tools": ai_tools,
        "excuses": excuses,
        "practice_tips": [
            "演示兩輪：教師先做，學員再跟。",
            "口訣上白板，動作放慢。",
            "敏感話題不公開點名。",
            "課末明確指出下一課連結。",
        ],
        "prayer_std": f"天父，謝謝你藉「{title}」教導我們。求你幫助我們跟做、記住、活出。奉耶穌的名，阿們。",
        "prayer_short": "天父，幫助我們跟從你。阿們。",
        "tri": tri,
        "gallery_extra": gallery_extra,
    }
