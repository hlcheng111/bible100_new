# -*- coding: utf-8 -*-
"""Generate T2 L1–L10 pages at near-L1 full-tab parity (chrome + depth).

Uses: scripts/_t1_l1_css_extract.css + scripts/_t2_parity_packs.py
Run: python scripts/gen_t4_t2_full_parity.py
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = Path(__file__).resolve().parent
OUT = ROOT / "languages" / "interactive" / "t4"
sys.path.insert(0, str(SCRIPTS))
from _t2_parity_packs import ALL_IDS, LESSONS  # noqa: E402
from _t2_parity_scenes import get_scene  # noqa: E402
from inject_curriculum_reading import inject_all  # noqa: E402

CSS = (SCRIPTS / "_t1_l1_css_extract.css").read_text(encoding="utf-8")

# 每課可選的額外分頁；內文來自母稿 docs/curriculum/t2/<課>.<id>.md（front matter `tab: <id>`）
EXTRA_TABS = {
    "T4-T2-L2": [
        {"id": "names", "label": "神的名號", "dot": "#7c3aed",
         "lens_c": "#6d28d9", "lens_b": "#f5f3ff", "lens_t": "🏷️ 聖父・聖子・聖靈：認識神的名號，並用來敬拜祂"},
    ],
}

EXTRA_CSS = r"""
.mini-tab[data-t="names"]{background:#f5f3ff;color:#6d28d9;border-color:#c4b5fd}
.mini-tab[data-t="names"].active{background:#6d28d9;border-color:#6d28d9}
.duo{display:grid;grid-template-columns:minmax(0,0.95fr) minmax(0,1.15fr);gap:14px;margin:8px 0;align-items:start}
@media(max-width:820px){.duo{grid-template-columns:1fr}}
.duo .hero-fig{margin:0;border-radius:16px;overflow:hidden;border:2px solid #93c5fd;background:#f8fafc;box-shadow:0 8px 24px rgba(29,78,216,.12)}
.duo .hero-fig img{width:100%;height:auto;display:block;object-fit:contain;background:#ffffff}
.duo .hero-fig figcaption{font-size:12px;color:#334155;padding:10px 12px;line-height:1.45;font-weight:700}
.game-banner{margin:0 0 10px;padding:10px 12px;border-radius:12px;background:linear-gradient(90deg,#eff6ff,#dbeafe);border:2px solid #93c5fd;color:#1e3a8a}
.game-banner strong{display:block;font-size:15px;font-weight:900;color:#1e3a8a}
.game-banner span{display:block;margin-top:4px;font-size:12.5px;opacity:.95;line-height:1.45;color:#1e40af}
.do-first{margin:0;padding:10px 12px;border-radius:12px;background:linear-gradient(90deg,#1d4ed8,#0f766e);color:#fff;font-size:13px;font-weight:800}
.path-map{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:10px;margin:12px 0}
@media(max-width:720px){.path-map{grid-template-columns:1fr 1fr}}
.path-card{display:block;text-decoration:none;color:inherit;border-radius:16px;padding:14px 12px;min-height:108px;border:2px solid transparent;box-shadow:0 4px 14px rgba(15,23,42,.08);transition:transform .15s,box-shadow .15s}
.path-card:hover{transform:translateY(-2px);box-shadow:0 8px 20px rgba(15,23,42,.14)}
.path-card .n{display:inline-flex;width:28px;height:28px;border-radius:999px;align-items:center;justify-content:center;font-weight:900;font-size:13px;margin-bottom:8px;background:rgba(255,255,255,.85)}
.path-card strong{display:block;font-size:14px;margin-bottom:4px}
.path-card span{display:block;font-size:12px;opacity:.92;line-height:1.4}
.path-card.p1{background:linear-gradient(145deg,#dbeafe,#93c5fd);border-color:#3b82f6;color:#1e3a8a}
.path-card.p2{background:linear-gradient(145deg,#ffedd5,#fdba74);border-color:#f59e0b;color:#9a3412}
.path-card.p3{background:linear-gradient(145deg,#d1fae5,#6ee7b7);border-color:#10b981;color:#065f46}
.path-card.p4{background:linear-gradient(145deg,#ede9fe,#c4b5fd);border-color:#8b5cf6;color:#5b21b6}
.sec-peek{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin:0 0 10px;padding:10px 12px;border-radius:12px;background:#fef3c7;border:1px solid #fcd34d;color:#78350f;font-size:13px;font-weight:800}
.sec-peek a{color:#1d4ed8;font-weight:900}
.quick-card{background:#fffdf7;border:2px solid var(--lc);border-left:10px solid var(--lc);border-radius:18px;padding:16px 18px;box-shadow:0 6px 18px -8px rgba(15,23,42,.18)}
.quick-card .qk{display:inline-block;font-size:13px;font-weight:900;color:#fff;background:var(--lc);border-radius:999px;padding:3px 12px}
.quick-card .ql{margin:10px 0 2px;font-size:13px;font-weight:900;color:var(--lc)}
.quick-card h2{margin:0;font-size:clamp(20px,4.6vw,26px);font-weight:900;line-height:1.35;color:#0f172a}
.quick-card .qt{margin:12px 0 0;padding:10px 14px;border-radius:12px;background:var(--lt);font-size:clamp(16px,3.8vw,19px);font-weight:900;color:#0f172a;line-height:1.45}
.quick-card .qt b{display:block;font-size:12.5px;color:var(--lc);margin-bottom:2px}
.quick-card .qv{margin:10px 0 0;font-size:13.5px;font-weight:700;color:#334155}
.quick-card .qw{margin:10px 0 0;padding:10px 14px;border-radius:12px;background:#f5f3ff;border:2px solid #c4b5fd;font-size:14.5px;font-weight:800;color:#2e1065;line-height:1.55}
.quick-card .qw b{display:block;font-size:12.5px;color:#6d28d9;margin-bottom:2px}
small.en{font-size:.78em;font-weight:700;color:#64748b;letter-spacing:.01em}
.hero h2 small.en{color:rgba(255,255,255,.85)}
.quick-steps{list-style:none;margin:14px 0 0;padding:0;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:8px}
@media(max-width:720px){.quick-steps{grid-template-columns:1fr 1fr}}
.quick-steps a{display:block;height:100%;text-decoration:none;color:#0f172a;background:#fff;border:2px solid #cbd5e1;border-radius:12px;padding:8px 10px}
.quick-steps a:hover{border-color:var(--lc)}
.quick-steps .n{display:inline-flex;width:24px;height:24px;border-radius:999px;align-items:center;justify-content:center;background:var(--lc);color:#fff;font-size:12.5px;font-weight:900;margin-right:6px}
.quick-steps strong{font-size:14.5px;font-weight:900}
.quick-steps span{display:block;margin-top:3px;font-size:12.5px;font-weight:700;color:#334155}
.look-first{margin:0;padding:10px 12px;border-radius:12px;background:var(--lt);border:2px solid var(--lc);color:#0f172a;font-size:14.5px;font-weight:900}
.lens-band{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:8px 12px;padding:12px 14px;border-radius:14px;background:var(--lb);border:2px solid var(--lc);border-left:10px solid var(--lc)}
.lens-band strong{display:block;font-size:clamp(16px,3.8vw,19px);font-weight:900;color:#0f172a;line-height:1.4}
.lens-band .lens-k{display:inline-block;font-size:12.5px;font-weight:900;color:#fff;background:var(--lc);border-radius:999px;padding:2px 10px;margin-bottom:4px}
.lens-band .btn{font-weight:900;border:2px solid var(--lc);color:var(--lc);background:#fff}
details.leader-notes{border:1px dashed #94a3b8;border-radius:12px;padding:8px 12px;background:#f8fafc}
details.leader-notes summary{cursor:pointer;font-size:13px;font-weight:900;color:#334155}
details.leader-notes .gold-meta{margin:10px 0 2px}
.gold-meta{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:8px;margin:0 0 10px}
.gold-meta .cell{background:#fff;border:1px solid #e2e8f0;border-radius:12px;padding:10px 12px;font-size:12.5px}
.gold-meta .cell b{display:block;font-size:10.5px;color:#64748b;margin-bottom:4px}
.gold-meta .risk{border-color:#fdba74;background:#fff7ed}
.content-card{border-radius:16px;padding:14px;border:2px solid #e2e8f0;background:#fff;box-shadow:0 3px 12px rgba(15,23,42,.05)}
.content-card.blue{border-color:#93c5fd;background:linear-gradient(180deg,#eff6ff,#fff)}
.content-card.amber{border-color:#fcd34d;background:linear-gradient(180deg,#fffbeb,#fff)}
.content-card.green{border-color:#6ee7b7;background:linear-gradient(180deg,#ecfdf5,#fff)}
.content-card .thumb{width:100%;max-height:140px;object-fit:contain;border-radius:12px;margin:0 0 10px;display:block;background:#f8fafc}
.ix-svg{width:100%;height:auto;display:block;border-radius:12px;min-height:200px}
.svg-box{border-radius:14px;border:2px solid #1e3a8a;overflow:hidden;background:#fff;box-shadow:0 8px 24px rgba(15,23,42,.12)}
.ix-cap{font-weight:700;font-size:13.5px;margin:8px 0 0}
.coach-panel{background:linear-gradient(180deg,#f8fafc,#eff6ff);border:2px solid #93c5fd;border-radius:16px;padding:14px;box-shadow:0 6px 18px rgba(29,78,216,.1)}
.coach-task{margin:0 0 8px;font-size:15px;font-weight:900;color:#1e3a8a}
.coach-help{margin:0 0 10px;font-size:12.5px;color:#475569;font-weight:600}
.pastor-box{border-left:4px solid #ea580c;background:#fff7ed;padding:10px 12px;border-radius:0 10px 10px 0;font-size:13px;margin:10px 0}
.diag-bar{font-size:12px;color:#475569;background:#f1f5f9;border:1px solid #e2e8f0;border-radius:10px;padding:10px 12px}
.live-caption{padding:12px 14px;background:#eff6ff;border-top:1px solid #bfdbfe}
.live-caption.stage-sin{background:#fef2f2;border-top-color:#fecaca}
.live-caption.stage-cross{background:#fff7ed;border-top-color:#fed7aa}
.live-caption.stage-life{background:#ecfdf5;border-top-color:#a7f3d0}
.steps-mini-grid{display:flex;flex-wrap:wrap;gap:6px;margin-top:8px}
.step-chip{border:1.5px solid #cbd5e1;background:#fff;border-radius:999px;padding:5px 10px;font-size:12px;font-weight:800;cursor:pointer;font-family:inherit}
.step-chip.active{background:#1d4ed8;color:#fff;border-color:#1d4ed8}
.step-chip.sin-step.active{background:#b91c1c;border-color:#b91c1c}
.step-chip.cross-step.active{background:#c2410c;border-color:#c2410c}
.step-chip.life-step.active{background:#047857;border-color:#047857}
.gallery-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(110px,1fr));gap:8px}
.gallery-grid a{display:block;border:1px solid #e2e8f0;border-radius:10px;overflow:hidden;text-decoration:none;background:#f8fafc}
.gallery-grid img{width:100%;height:auto;display:block}
.legacy-quote{border-left:4px solid #b45309;background:#fffbeb;padding:10px 12px;border-radius:0 10px 10px 0;font-size:13.5px;margin:0}
.legacy-quote cite{display:block;margin-top:6px;font-size:11.5px;color:#92400e;font-style:normal}
.box-soft{background:#f8fafc;border:1px solid #e2e8f0;border-radius:12px;padding:12px}
.box-tint-blue{background:#eff6ff;border:1px solid #93c5fd;border-radius:12px;padding:12px}
.box-tint-green{background:#ecfdf5;border:1px solid #6ee7b7;border-radius:12px;padding:12px}
.box-tint-amber{background:#fffbeb;border:1px solid #fcd34d;border-radius:12px;padding:12px}
.box-tint-indigo{background:#eef2ff;border:1px solid #a5b4fc;border-radius:12px;padding:12px}
.bar-track{height:8px;background:#e2e8f0;border-radius:999px;overflow:hidden}
.bar-fill{height:100%;background:#059669;border-radius:999px;transition:width .25s}
.check label{display:block;margin:6px 0;font-size:13px}
details.adv-q{border:1px solid #c4b5fd;border-radius:12px;padding:10px 12px;background:#f5f3ff;margin:0 0 8px}
details.adv-q summary{font-weight:800;cursor:pointer;color:#5b21b6}
.child-hero{display:grid;grid-template-columns:1fr;gap:12px}
/* Plan A: full-bleed 16:9 wordless child story WebP */
.child-story-hero{aspect-ratio:16/9;width:100%;max-width:680px;margin:8px auto 12px;padding:0;border-radius:14px;overflow:hidden;border:2px solid #a7f3d0;background:#ecfdf5}
.child-story-hero img{display:block;width:100%;height:100%;aspect-ratio:16/9;object-fit:cover;object-position:center;margin:0}
"""


def esc(s: str) -> str:
    return (
        str(s)
        .replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
    )


def js_str(s: str) -> str:
    return json.dumps(s, ensure_ascii=False)


def quiz_items(quiz: list) -> list:
    """頁面 JS 讀 q.tip；T2 題庫沒寫 tip 時補一句，避免顯示 undefined。"""
    return [{**q, "tip": q.get("tip") or "回看本課標準版的動作與經文。"} for q in quiz]


def climb_items(climb: list) -> list:
    """頁面是「是／否」題、比對布林 ans。

    題庫若已帶 ans（兒童可讀完整句），直接使用。
    舊格式 {q, a} 仍可轉成判斷句；錯項用相鄰答案，並打亂 True/False 次序。
    """
    if climb and all("ans" in c for c in climb):
        return [{"q": c["q"], "ans": bool(c["ans"])} for c in climb]
    # 打亂模式：避免固定 是否是否
    pattern = [True, False, False, True, False, True, True, False]
    out = []
    for i, c in enumerate(climb):
        if "ans" in c:
            out.append({"q": c["q"], "ans": bool(c["ans"])})
            continue
        is_true = pattern[i % len(pattern)]
        shown = c["a"] if is_true else climb[(i + 1) % len(climb)].get("a", c["a"])
        if shown == c["a"]:
            is_true = True
        else:
            is_true = False
        out.append({"q": f"{c['q']}——如果答案是「{shown}」，對嗎？", "ans": is_true})
    return out


def render(lesson: dict) -> str:
    lid = lesson["id"]
    n = len(lesson["steps"])
    layer_tag = "tag-a" if lesson["layer"] == "A" else "tag-b"
    layer_label = lesson["layer"]

    quotes_html = "".join(
        f'<blockquote class="legacy-quote">{esc(q["text"])}<cite>{esc(q["cite"])}</cite></blockquote>'
        for q in lesson["quotes"]
    )
    truths = "".join(f"<li>{esc(t)}</li>" for t in lesson.get("truths", []))
    checks = "".join(f'<label><input type="checkbox"> {esc(c)}</label>' for c in lesson.get("checkboxes", []))
    thicken = "".join(f"<li>{esc(t)}</li>" for t in lesson.get("thicken", []))
    child_do = "".join(f"<li>{esc(x)}</li>" for x in lesson.get("child_do", []))
    advance_bits = "".join(f"<p style='margin:0 0 8px;font-size:13px;'>{esc(p)}</p>" for p in lesson.get("advance_html_bits", []))
    key_bits = "".join(f"<li>{esc(x)}</li>" for x in lesson.get("greek_or_key", []))
    b_colors = ("blue", "amber", "green", "blue")
    b_follow = ""
    for bi, b in enumerate(lesson.get("b_follow", [])):
        bc = b_colors[bi % 4]
        # 不加 hero 縮圖：避免 B 卡「同圖重複／誤以為 316」
        b_follow += (
            f'<div class="content-card {bc}">'
            f'<strong style="font-size:15px;">{esc(b["title"])}</strong>'
            f'<p style="margin:8px 0 0;font-size:13.5px;line-height:1.55;">{esc(b["desc"])}</p>'
            f'<p style="margin:10px 0 0;font-size:12px;font-weight:800;opacity:.8;">本課延伸 · 不是下一課</p></div>'
        )
    practice_tips = "".join(f"<li>{esc(t)}</li>" for t in lesson.get("practice_tips", []))

    # gallery: hero + extras + common legacy samples
    gal = [lesson["hero_img"]] + list(lesson.get("gallery_extra") or [])
    # add a few stable legacy if exist as relative
    for extra in (
        "../../images/t4/t1/cover/chapte1.jpg",
        "../../images/t4/t1/cover/chapte2.jpg",
        "../../images/t4/t1/legacy/image011.jpg",
        "../../images/t4/t1/legacy/image012.jpg",
        "../../images/t4/t1/legacy/image014.jpg",
        "../../images/t4/t1/legacy/image019.jpg",
    ):
        if extra not in gal:
            gal.append(extra)
    gallery_js = json.dumps(gal, ensure_ascii=False)

    steps_js = json.dumps(lesson["steps"], ensure_ascii=False)
    quiz_js = json.dumps(quiz_items(lesson["quiz"]), ensure_ascii=False)
    climb_js = json.dumps(climb_items(lesson["climb"]), ensure_ascii=False)
    match_js = json.dumps(lesson["match"], ensure_ascii=False)
    c_tools_js = json.dumps(lesson["c_tools"], ensure_ascii=False)
    ai_js = json.dumps(lesson["ai_tools"], ensure_ascii=False)
    excuses_js = json.dumps(lesson["excuses"], ensure_ascii=False)
    tri_js = json.dumps(lesson["tri"], ensure_ascii=False)
    teacher = lesson["teacher"]
    svg_inner, scene_js = get_scene(lid)
    # f-string safe: escape JS braces
    # Inserted via {scene_js_fn} — do NOT double-brace; f-string only escapes template literals
    scene_js_fn = scene_js.strip()

    # path labels per lesson (4 stops)
    path4 = {
        "T4-T2-L1": ("跟做四區＋稱父", "聽溫暖教導", "過關檢核", "指向尊名 L2"),
        "T4-T2-L2": ("跟做合掌→分開", "聽溫暖教導", "過關檢核", "言語檢核帶走"),
        "T4-T2-L3": ("跟做王冠升降", "聽溫暖教導", "過關檢核", "代求帶走"),
        "T4-T2-L4": ("跟做托經→在地→在天", "聽溫暖教導", "過關檢核", "本週一件順服"),
        "T4-T2-L5": ("跟做口前→賜給→感恩", "聽溫暖教導", "過關檢核", "飯前一句感謝"),
        "T4-T2-L6": ("跟做雙揮免債", "聽溫暖教導", "過關檢核", "安靜寫一個名字"),
        "T4-T2-L7": ("跟做掌心外＋轉頭", "聽溫暖教導", "過關檢核", "指向 L8 脫離兇惡"),
        "T4-T2-L8": ("跟做盾牌＋翅膀", "聽溫暖教導", "過關檢核", "指向 L9 頌讚"),
        "T4-T2-L9": ("跟做國權榮＋阿們", "聽溫暖教導", "過關檢核", "10 步串念一次"),
        "T4-T2-L10": ("獨立走 10 步", "聽溫暖教導", "過關檢核", "每天一個禱告時段"),
    }.get(lid, tuple(lesson.get("path4") or ("跟做走位", "聽溫暖教導", "過關檢核", "本課行動")))

    # 祈禱就是敬拜：每課對應主日敬拜的一段（各教會程序不同，依所屬教會對照）
    worship = {
        "T4-T2-L1": "宣召、默禱——以兒女的身分來到父面前。提早坐好，默禱一句「天上的父，我來了」。",
        "T4-T2-L2": "詩歌讚美——尊神的名為聖。唱詩時留意：這句歌詞是對誰說的？",
        "T4-T2-L3": "讀經、證道——迎神的國掌權。聽道時問：神要在我生命哪裡作王？",
        "T4-T2-L4": "回應與奉獻——把自己獻上順服。記下一句這週要順服的話。",
        "T4-T2-L5": "代禱——為日用所需祈求、為供應感恩，也記念缺乏的人。",
        "T4-T2-L6": "認罪省察（有些教會在聖餐前）——承認虧欠，被饒恕也學饒恕。",
        "T4-T2-L7": "代禱守望——為彼此在試探中警醒；代表禱告時在心裡跟著禱告。",
        "T4-T2-L8": "代禱與保護——為教會、家人與世界求主救我們脫離兇惡。",
        "T4-T2-L9": "三一頌、祝福禱告——把榮耀歸給神，和大家一起真心說「阿們」。",
        "T4-T2-L10": "差遣——帶著主日的敬拜走進一週：禱告生活就是敬拜生活。",
    }.get(lid, "禱告就是敬拜：主日聚會的每一段都是一起向天父禱告。")

    # 首屏「3 秒看懂卡」：短名、今天學什麼、今天帶走一句話、主題色（深色字可讀）／淺底
    quick = {
        "T4-T2-L1": ("L1 稱父", "禱告是孩子對天上的父說話；主禱文是耶穌親自教的禱告。", "先叫一聲「父」，再開口說話。", "#1d4ed8", "#dbeafe"),
        "T4-T2-L2": ("L2 尊名", "第一願：願人都尊神的名為聖——從口裡的話開始分別為聖。", "我的嘴，也是尊神名的地方。", "#6d28d9", "#ede9fe"),
        "T4-T2-L3": ("L3 國度", "第二願：願神的國降臨——讓神在我心、我家、我城掌權。", "請神坐上我生命的寶座。", "#b45309", "#fef3c7"),
        "T4-T2-L4": ("L4 旨意", "第三願：願神的旨意行在地上——先順服已經知道的話。", "今天先順服一件我已經知道的事。", "#0f766e", "#ccfbf1"),
        "T4-T2-L5": ("L5 日用", "第一求：日用的飲食——每天倚靠神，帶著感恩領受。", "今天夠用，就說一聲謝謝。", "#c2410c", "#ffedd5"),
        "T4-T2-L6": ("L6 赦免", "第二求：免我們的債——被神饒恕的人，學習饒恕人。", "神先放過我，我也學著放下。", "#b91c1c", "#fee2e2"),
        "T4-T2-L7": ("L7 警醒", "第三求：不叫我們遇見試探——求神保守我的路，看見試探就轉身。", "在門口就轉身，不多看一眼。", "#334155", "#e2e8f0"),
        "T4-T2-L8": ("L8 拯救", "第四求：救我們脫離兇惡——神是我的盾牌，我躲在祂翅膀下。", "我害怕的時候，就向天父呼救。", "#0e7490", "#cffafe"),
        "T4-T2-L9": ("L9 頌讚", "國度、權柄、榮耀全是神的，直到永遠——用頌讚和「阿們」收尾。", "阿們＝是的，我誠心這樣求。", "#a16207", "#fef9c3"),
        "T4-T2-L10": ("L10 生活", "禱告是每天向天父說話；把主禱文放進早上、飯前、睡前。", "每天選一個時段，和天父說說話。", "#047857", "#d1fae5"),
    }.get(lid, (lid, lesson["one"], lesson["cue"], "#1d4ed8", "#dbeafe"))

    adv_list = lesson.get("advance_html_bits") or []
    adv_details = ""
    for idx, bit in enumerate(adv_list[:3]):
        adv_details += f"<details class='adv-q'><summary>進深問 {idx+1}</summary><p style='margin:8px 0 0;font-size:13px;line-height:1.55'>{esc(bit)}</p></details>"

    child_story_img = lesson.get("child_story_img") or f"assets/t2/kids/{lid}_child_story.webp"
    child_html = f"""
      <div class="box-tint-green">
        <strong style="color:#065f46;">🎈 兒童主秀｜今天只要會「身體記得住」</strong>
        <p style="margin:4px 0 0;font-size:13px;color:#065f46;">{esc(lesson['child_story'])}</p>
      </div>
      <div class="child-story-hero" id="childStoryHeroBox">
        <img src="{esc(child_story_img)}" alt="兒童故事大圖" width="960" height="540" loading="lazy">
      </div>
      <div class="child-hero">
        <div class="content-card green">
          <strong style="font-size:15px;">🎯 主活動（先做這個）</strong>
          <p style="margin:8px 0;font-size:13.5px;font-weight:700;color:#065f46;">{esc(lesson['must_interact'])}</p>
          <ul style="margin:0;padding-left:18px;font-size:13px;">{child_do}</ul>
          <p style="margin:10px 0 0;font-size:12px;color:#047857;">做完再玩下面小遊戲加分。</p>
        </div>
      </div>
      <div class="grid-2">
        <div class="box-tint-green">
          <div style="display:flex;justify-content:space-between;margin-bottom:6px;">
            <strong style="font-size:13px;color:#064e3b;">🪜 加分遊戲 A：對／錯</strong>
            <span id="climb-progress-label" style="font-size:11.5px;font-weight:800;color:#059669;">第 0 / 4 階</span>
          </div>
          <div class="bar-track" style="margin-bottom:8px;"><div id="climb-bar" class="bar-fill" style="width:10%;"></div></div>
          <div id="child-climb-list" class="stack" style="gap:6px;"></div>
        </div>
        <div class="box-tint-amber">
          <div style="display:flex;justify-content:space-between;margin-bottom:6px;">
            <strong style="font-size:13px;color:#92400e;">🧩 加分遊戲 B：配對</strong>
            <span id="match-score" style="font-size:11.5px;font-weight:800;color:#d97706;">0 / 4 配對</span>
          </div>
          <div class="grid-2" style="gap:6px;"><div id="match-left" class="stack" style="gap:5px;"></div><div id="match-right" class="stack" style="gap:5px;"></div></div>
          <div id="match-feedback" class="hidden" style="margin-top:6px;font-size:12px;font-weight:800;"></div>
        </div>
      </div>
    """

    advance_html = f"""
      <div class="content-card" style="border-color:#a5b4fc;background:linear-gradient(135deg,#eef2ff,#fff);margin-bottom:10px;">
        <strong style="font-size:16px;color:#3730a3;">🎓 進深版｜學者路徑（摺疊閱讀）</strong>
        <p style="margin:8px 0 0;font-size:13.5px;line-height:1.55;">本課定案主題：<strong>{esc(lesson['title'])}</strong>。先用 A 動作核「教得出」；這裡補<strong>為何如此教</strong>、經文張力與牧養界線。小白可先回標準版。</p>
      </div>
      <div class="content-card blue" style="margin-bottom:10px;">
        <strong>本課學術一句</strong>
        <p style="margin:8px 0 0;font-size:14px;font-weight:700;line-height:1.55;">{esc(lesson['one'])}</p>
        <p style="margin:8px 0 0;font-size:13px;">{esc(lesson['scripture'])}</p>
      </div>
      {adv_details}
      <div class="grid-2">
        <div class="content-card" style="border-color:#c4b5fd;"><strong>關鍵詞／原文線索</strong><ul style="margin:8px 0 0;padding-left:18px;font-size:13px;line-height:1.55;">{key_bits}</ul></div>
        <div class="content-card amber"><strong>【牧者審核】</strong><p style="margin:8px 0 0;font-size:13px;line-height:1.55;">{esc(lesson.get('pastor_box') or lesson['pastor_risk'])}</p>
        <p style="margin:10px 0 0;font-size:12.5px;">風險提醒：{esc(lesson['pastor_risk'])}</p></div>
      </div>
      <div class="box-soft" style="margin-top:10px;font-size:13px;">
        <strong>延伸研經（站外 · 需網路）</strong>
        <div class="grid-3" style="margin-top:8px;">
          <a class="box-soft" style="text-decoration:none;font-weight:800;color:#4338ca;" href="https://bible.fhl.net/" target="_blank" rel="noopener">信望愛 ↗</a>
          <a class="box-soft" style="text-decoration:none;font-weight:800;color:#4338ca;" href="https://biblehub.com/" target="_blank" rel="noopener">Bible Hub ↗</a>
          <a class="box-soft" style="text-decoration:none;font-weight:800;color:#4338ca;" href="../radiant/t4_index.html">C 放射庫</a>
        </div>
      </div>
    """

    extras = EXTRA_TABS.get(lid, [])
    extra_tabs_js = "".join(
        f'  {{ id: {js_str(t["id"])}, label: {js_str(t["label"])}, dot: {js_str(t["dot"])}, html: "" }},\n' for t in extras
    )
    extra_lens_js = "".join(
        f'  {t["id"]}: {{ c: {js_str(t["lens_c"])}, b: {js_str(t["lens_b"])}, t: {js_str(t["lens_t"])} }},\n' for t in extras
    )

    appendix_html = f"""
      <div class="content-card blue" style="margin-bottom:12px;">
        <strong style="font-size:16px;color:#1d4ed8;">📣 開場 30 秒（先念這個）</strong>
        <p style="margin:8px 0 0;font-size:14.5px;line-height:1.6;font-weight:700;">{esc(teacher['recruit'])}</p>
        <p style="margin:10px 0 0;padding:10px;background:#fff;border-radius:10px;font-size:13.5px;"><strong>今天唯一成功標準：</strong>{esc(lesson['must_interact'])}</p>
      </div>
      <div class="content-card green" style="margin-bottom:12px;" data-b100-legacy="rhythm">
        <strong>⏱ 建議時間盒（可抄白板）</strong>
        <p style="margin:8px 0 0;font-size:14px;line-height:1.6;">{esc(teacher['rhythm'])}</p>
      </div>
      <p class="box-soft" style="margin:0 0 12px;font-size:13.5px;"><strong>🧰 道具：</strong>{esc(teacher['props'])}</p>
      <div class="grid-2" style="font-size:13px;margin-bottom:12px;">
        <div class="content-card amber"><strong>⚠ 陷阱（上課中途自查）</strong><p style="margin:8px 0 0;line-height:1.55;">{esc(teacher['traps'])}</p>
        <p style="margin:8px 0 0;">牧者風險：{esc(lesson['pastor_risk'])}</p></div>
        <div class="content-card green"><strong>🚀 下課前鼓勵語</strong><p style="margin:8px 0 0;line-height:1.55;">{esc(teacher['encourage'])}</p>
        <p style="margin:8px 0 0;font-weight:700;">30 秒對練：{esc(lesson.get('drill_30s') or lesson['cue'])}</p></div>
      </div>
      <div class="content-card" style="border-color:#cbd5e1;">
        <strong>✅ 教師課後清單</strong>
        <div class="check" style="margin-top:8px;">
          <label><input type="checkbox"> 開場 30 秒已念、成功標準已寫白板</label>
          <label><input type="checkbox"> 走位演示至少兩輪（教師示範＋學員跟）</label>
          <label><input type="checkbox"> 必做互動完成：{esc(lesson['must_interact'])}</label>
          <label><input type="checkbox"> 檢核／測驗有人過關；敏感個案已轉介</label>
          <label><input type="checkbox"> 下一課連結已指出：{esc(lesson['next_label'])}</label>
        </div>
      </div>
    """

    return f"""<!DOCTYPE html>
<html lang="zh-Hant">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{esc(lid)}｜{esc(lesson['title'])}（{layer_label}）</title>
  <link rel="stylesheet" href="shared/t4_thin_shell.css" />
  <style>
{CSS}
{EXTRA_CSS}
  </style>
</head>
<body>
<header class="site-header">
  <div class="header-inner container">
    <div class="header-top">
      <div class="brand">
        <div class="brand-logo">T2</div>
        <div>
          <div class="brand-sub">信仰四寶 · T2 主禱文 · {layer_label} · 全 Tab 金標</div>
          <h1 class="brand-title">{esc(lid)}｜{esc(lesson['title'])}</h1>
        </div>
      </div>
      <div class="pill-strip">
        <a class="mini-tab" href="../../t4_t1_landing.html">T1 316</a>
        <a class="mini-tab t2 active" href="../../t4_t2_landing.html">T2 主禱文</a>
        <a class="mini-tab" href="../../t4_t3_landing.html">T3 信經</a>
        <a class="mini-tab" href="../../t4_t4_landing.html">T4 軍裝</a>
      </div>
    </div>
    <div class="course-chrome">
      <span class="{layer_tag}">{layer_label}</span>
      <span>{esc(lid)}</span>
      <span>角色：{esc(lesson['role'])}</span>
      <a href="../../t4_landing.html">T 總覽</a>
      <a href="../../t4_t2_landing.html">T2 導覽</a>
      <a href="T4-T2-L1.html">T2-L1 全劇</a>
      <a href="../radiant/t4_index.html">C 工具箱</a>
      <a href="{esc(lesson.get('old_ch') or '../../cn/T4/chapters/chapter5.html')}">{esc(lesson.get('old_label') or '舊 ch5')}</a>
      <span style="flex:1 1 auto;"></span>
      <a href="{esc(lesson['prev'])}">{esc(lesson['prev_label'])}</a>
      <a href="{esc(lesson['next'])}">{esc(lesson['next_label'])}</a>
    </div>
    <div id="layer-tabbar" class="pill-strip" role="tablist" aria-label="四色分層課件"></div>
    <nav id="t1-nav" class="pill-strip" aria-label="視角切換">
      <button type="button" onclick="switchView('l1')" data-v="l1" id="nav-l1" class="mini-tab active">① 動手學動作</button>
      <button type="button" onclick="switchView('b')" data-v="b" id="nav-b" class="mini-tab">② 懂核心真理</button>
      <button type="button" onclick="switchView('c')" data-v="c" id="nav-c" class="mini-tab">③ 延伸工具</button>
      <button type="button" onclick="switchView('practice')" data-v="practice" id="nav-practice" class="mini-tab">④ 實戰練習</button>
      <button type="button" onclick="switchView('trilingual')" data-v="trilingual" id="nav-trilingual" class="mini-tab">⑤ 多語對照</button>
    </nav>
  </div>
</header>

<main id="t1-main" class="container">
  <section id="view-layer" class="hidden stack">
    <div id="layer-content" class="card stack" style="gap:12px;"></div>
  </section>

  <section id="view-l1" class="stack">
    <div class="quick-card" style="--lc:{quick[3]};--lt:{quick[4]};">
      <span class="qk">{esc(quick[0])} · {esc(lesson['title'])}</span>
      <p class="ql">今天學什麼 <small class="en" lang="en">What We Learn Today</small></p>
      <h2>{esc(quick[1])}</h2>
      <p class="qt"><b>今天帶走一句話 <small class="en" lang="en">Take-Home Line</small></b>{esc(quick[2])}</p>
      <p class="qw"><b>⛪ 主日敬拜裡 <small class="en" lang="en">In Sunday Worship · Prayer Is Worship</small></b>{esc(worship)}</p>
      <p class="qv">{esc(lesson['hero_verse'])}</p>
      <ol class="quick-steps" aria-label="本課路徑">
        <li><a href="#sec-warm" data-read><span class="n">1</span><strong>靜心讀課文 <small class="en" lang="en">Read</small></strong><span>先看懂道理與故事</span></a></li>
        <li><a href="#sec-coach"><span class="n">2</span><strong>看圖・跟走位 <small class="en" lang="en">Watch & Move</small></strong><span>{esc(path4[0])}</span></a></li>
        <li><a href="#sec-check"><span class="n">3</span><strong>做過關檢核 <small class="en" lang="en">Check</small></strong><span>5 題測驗</span></a></li>
        <li><a href="#sec-act"><span class="n">4</span><strong>帶走一個行動 <small class="en" lang="en">Act</small></strong><span>{esc(path4[3])}</span></a></li>
      </ol>
    </div>

    <div class="card stack" style="gap:10px;--lc:{quick[3]};--lt:{quick[4]};" id="sec-coach">
      <p class="look-first">✋ 來動手：先看主題圖，再按「▶ 演示」跟著走位（約 2 分鐘）</p>
      <div class="duo">
        <figure class="hero-fig">
          <img src="{esc(lesson['hero_img'])}" alt="{esc(lesson['role'])}" loading="lazy">
          <figcaption>📷 {esc(lesson['hero_cap'])}<br>左＝本課主視覺（整張可見）；右＝本課走位遊戲（會動）。</figcaption>
        </figure>
        <div class="coach-panel">
          <div class="game-banner">
            <strong>{esc(lesson.get('game_label') or '本課走位遊戲')}</strong>
            <span>{esc(lesson.get('game_hint') or '圖會跟著步驟變。按演示即可。')}</span>
          </div>
          <p class="coach-task">✋ {esc(lesson['must_interact'])}</p>
          <div style="display:flex;flex-wrap:wrap;justify-content:flex-end;gap:5px;align-items:center;">
            <button type="button" class="btn" onclick="prevStep()">◀</button>
            <button type="button" class="btn btn-primary" id="autoplay-btn" onclick="toggleAutoPlay()">▶ 演示</button>
            <button type="button" class="btn" onclick="nextStep()">▶</button>
          </div>
          <div class="svg-box" style="margin-top:8px;">
            {svg_inner}
            <div id="live-caption" class="live-caption">
              <div style="display:flex;flex-wrap:wrap;justify-content:space-between;gap:6px;margin-bottom:4px;">
                <strong id="cap-title" style="font-size:15px;"></strong>
                <span id="cap-verses" style="font-size:12px;font-weight:800;color:#1d4ed8;"></span>
              </div>
              <div id="cap-script" style="font-size:14px;font-weight:700;"></div>
              <div id="cap-action" style="font-size:13px;color:#475569;margin-top:4px;"></div>
            </div>
          </div>
          <div id="steps-grid" class="steps-mini-grid"></div>
          <div class="pastor-box"><strong>牧者收束 <small class="en" lang="en">Pastoral Note</small>：</strong>動作只幫助記住；禱告的對象是天上的父。做對手勢 ≠ 已經在禱告，要用心向神說話。</div>
        </div>
      </div>
      <details class="leader-notes">
        <summary>🧑‍🏫 帶組者備註（教法角色・必做互動・牧者風險） <small class="en" lang="en">Leader Notes</small></summary>
        <div class="gold-meta">
          <div class="cell"><b>教法角色</b>{esc(lesson['role'])}</div>
          <div class="cell"><b>對齊等級</b>{esc(lesson['grade'])}</div>
          <div class="cell"><b>必做互動</b>{esc(lesson['must_interact'])}</div>
          <div class="cell risk"><b>牧者風險</b>{esc(lesson['pastor_risk'])}</div>
        </div>
      </details>
    </div>

    <div class="card stack" style="gap:12px;" id="sec-act">
      <div class="grid-2">
        <div class="content-card blue">
          <strong>🎯 本課一句 <small class="en" lang="en">Lesson in One Line</small></strong>
          <p style="margin:6px 0 0;font-size:14px;font-weight:700;">{esc(lesson['one'])}</p>
          <p style="margin:8px 0 0;font-size:12.5px;color:#1e3a8a;">{esc(lesson['goal'])}</p>
        </div>
        <div class="content-card amber">
          <strong>🤝 30 秒對練 <small class="en" lang="en">30-Second Pair Drill</small></strong>
          <p style="margin:8px 0;font-size:15px;font-weight:800;color:#9a3412;">{esc(lesson.get('drill_30s') or lesson['cue'])}</p>
          <div style="background:#fff;border-radius:10px;padding:10px;font-size:13px;"><strong>閃卡</strong><br>{esc(lesson['cue'])}</div>
          <p style="margin:10px 0 0;font-size:12.5px;">{esc(lesson['standard_focus'])}</p>
        </div>
      </div>
      <p style="margin:0;font-size:13px;"><strong>經文：</strong>{esc(lesson['scripture'])}</p>
    </div>

    <div class="sec-peek">⬇ 下面還有：<a href="#sec-warm">溫暖教導</a> · <a href="#sec-check">過關檢核</a> · 圖廊 —— 別停在上面喔</div>

    <div class="card stack" style="gap:12px;" id="sec-warm">
      <strong style="font-size:16px;">📜 舊課溫暖教導 <small class="en" lang="en">Warm Teaching</small></strong>
      <p style="margin:0;font-size:13px;color:#64748b;">這段是「心與口」——上面走位是手，這裡把話說溫柔。</p>
      <div class="grid-2">{quotes_html}</div>
      <div class="content-card green"><strong>真理要點 <small class="en" lang="en">Key Truths</small></strong><ul style="margin:8px 0 0;padding-left:18px;">{truths}</ul></div>
    </div>

    <div class="card stack" style="gap:12px;" id="sec-check">
      <div class="sec-peek" style="margin:0;">✅ 做完走位了嗎？這裡勾選／測驗才算本課過關</div>
      <div style="display:flex;flex-wrap:wrap;justify-content:space-between;gap:8px;align-items:center;">
        <strong style="font-size:16px;">✅ 課後實戰檢核 <small class="en" lang="en">Lesson Check</small></strong>
        <div style="display:flex;gap:6px;">
          <button type="button" class="btn btn-primary" id="chk-btn-quiz" onclick="switchCheckMode('quiz')">5 題測驗</button>
          <button type="button" class="btn" id="chk-btn-qa" onclick="switchCheckMode('qa')">步驟 Q&amp;A</button>
        </div>
      </div>
      <div id="check-mode-quiz" class="stack" style="gap:10px;">
        <div style="display:flex;justify-content:space-between;gap:8px;align-items:center;">
          <span id="quiz-score" style="font-size:12px;font-weight:800;color:#1d4ed8;">已作答 0 / 5 題</span>
          <button type="button" class="btn" id="teacher-ans-btn" onclick="toggleTeacherAnswers()">教師顯示答案</button>
        </div>
        <div id="quiz-container" class="grid-2"></div>
        <div id="quiz-feedback" class="hidden"></div>
        <div><button type="button" class="btn btn-primary" onclick="gradeQuiz()">批改測驗</button></div>
      </div>
      <div id="check-mode-qa" class="hidden stack" style="gap:8px;">
        <div id="step-qa-list" class="grid-2"></div>
      </div>
      <div class="check">{checks}</div>
    </div>

    <div class="card stack" style="gap:10px;">
      <div style="display:flex;justify-content:space-between;align-items:center;">
        <strong style="font-size:16px;">📝 教師備課筆記（本機） <small class="en" lang="en">Teacher Notes</small></strong>
        <span id="note-status" style="font-size:11.5px;font-weight:800;color:#059669;">就緒</span>
      </div>
      <div style="display:flex;flex-wrap:wrap;gap:5px;">
        <button type="button" class="btn btn-amber" onclick="insertNoteTemplate('recruit')">+ 招募</button>
        <button type="button" class="btn btn-amber" onclick="insertNoteTemplate('faq')">+ FAQ</button>
        <button type="button" class="btn btn-amber" onclick="insertNoteTemplate('props')">+ 道具</button>
      </div>
      <textarea id="teacher-note" oninput="saveTeacherNote()" rows="4" placeholder="備課筆記…"></textarea>
      <div style="display:flex;gap:8px;">
        <button type="button" class="btn btn-dark" onclick="exportTeacherNote()">匯出 .txt</button>
        <button type="button" class="btn" onclick="copyTeacherNote()">複製</button>
      </div>
    </div>

    <div class="card stack" style="gap:10px;">
      <strong style="font-size:16px;">🗂 本課圖廊 <small class="en" lang="en">Gallery</small></strong>
      <div id="gallery-grid" class="gallery-grid"></div>
    </div>
  </section>

  <section id="view-b" class="hidden stack">
    <div class="hero" style="background:linear-gradient(135deg,#9a3412,#c2410c 60%,#ea580c);">
      <h2>B 層跟進｜把本課再挖一層 <small class="en" lang="en">Follow-Up</small></h2>
      <p>不是跳下一課。這裡幫你：家庭複習、教會接棒、下週預習。</p>
    </div>
    <div class="path-map" style="grid-template-columns:repeat(3,minmax(0,1fr));">
      <div class="path-card p2"><span class="n">B1</span><strong>家庭／小組</strong><span>帶回一句話＋一個動作</span></div>
      <div class="path-card p3"><span class="n">B2</span><strong>教會接棒</strong><span>誰跟進初信／誰帶團契</span></div>
      <div class="path-card p4"><span class="n">B3</span><strong>下週預習</strong><span>看下一課入口再走</span></div>
    </div>
    <div class="grid-2">{b_follow}</div>
    <div class="content-card blue">
      <strong>帶走行動</strong>
      <p style="margin:8px 0;font-size:14px;">{esc(lesson['one'])}</p>
      <a class="btn btn-primary" href="{esc(lesson['next'])}">{esc(lesson['next_label'])}</a>
      <a class="btn" href="T4-T2-L1.html" style="margin-left:8px;">回 T2-L1 全劇</a>
      <a class="btn" href="../../t4_t2_landing.html" style="margin-left:8px;">T2 地圖</a>
    </div>
  </section>

  <section id="view-c" class="hidden stack">
    <div class="hero" style="background:linear-gradient(135deg,#5b21b6,#7c3aed 55%,#a78bfa);">
      <h2>C 層工具｜本課可立刻用 <small class="en" lang="en">Tools</small></h2>
      <p>主線課不塞爆。需要工具／AI／放射庫時再打開。⚠️ AI 草稿須人審。</p>
    </div>
    <div class="card stack" style="gap:12px;">
      <strong style="font-size:16px;">🧰 本課工具卡（有色有內容） <small class="en" lang="en">Tool Cards</small></strong>
      <div id="c-tools-grid" class="grid-2"></div>
    </div>
    <div class="card stack" style="gap:10px;">
      <strong style="font-size:16px;">✨ AI 備課 Prompt <small class="en" lang="en">AI Lesson-Prep Prompts</small></strong>
      <p style="margin:0;font-size:13px;color:#64748b;">複製後貼到你常用的 AI；產出只作草稿。</p>
      <div id="ai-toolbox-grid" class="grid-2"></div>
    </div>
    <div class="content-card green">
      <strong>還要更多？</strong>
      <p style="margin:8px 0;"><a class="btn btn-primary" href="../radiant/t4_index.html">開啟完整 C 工具箱</a>
      <a class="btn" href="../../cn/T4/chapters/chapter5.html" style="margin-left:8px;">舊 ch5 全文</a></p>
    </div>
  </section>

  <section id="view-practice" class="hidden stack">
    <div class="hero" style="background:linear-gradient(135deg,#0f766e,#059669 60%,#34d399);">
      <h2>實戰問答｜現場會碰到的話 <small class="en" lang="en">Practice Q&amp;A</small></h2>
      <p>左邊＝常見推託／疑惑；右邊＝你可以怎麼帶禱告與提醒。</p>
    </div>
    <div class="grid-2">
      <div class="content-card amber stack" style="gap:10px;">
        <strong style="font-size:16px;">💬 若有人這樣說… <small class="en" lang="en">If Someone Says…</small></strong>
        <div id="excuses-list" class="stack" style="gap:8px;"></div>
      </div>
      <div class="content-card green stack" style="gap:10px;">
        <strong style="font-size:16px;">🙏 帶領禱告（可照念） <small class="en" lang="en">Guided Prayer</small></strong>
        <div class="box-tint-blue" style="font-size:13.5px;line-height:1.55;">{esc(lesson.get('prayer_std') or '')}</div>
        <div class="box-tint-amber" style="font-size:13.5px;"><strong>短版：</strong>{esc(lesson.get('prayer_short') or '')}</div>
        <strong>現場小抄</strong>
        <ul style="margin:0;padding-left:18px;font-size:13.5px;line-height:1.55;">{practice_tips}</ul>
      </div>
    </div>
  </section>

  <section id="view-trilingual" class="hidden stack">
    <div class="hero" style="background:linear-gradient(135deg,#1e3a8a,#2563eb 55%,#38bdf8);">
      <h2>三語對照｜動作＋口語橋 <small class="en" lang="en">Trilingual Bridge</small></h2>
      <p>中文為準；英文／越文草稿供橋接，正式多語須母語同工校訂。<strong>非經文外語為 AI 暫譯｜待人審</strong>。</p>
    </div>
    <div class="content-card blue">
      <strong>怎麼用（小白）</strong>
      <p style="margin:8px 0 0;font-size:13.5px;">先做 A 走位 → 對表朗讀「手勢＋中文」→ 需要時看英／越欄。不要一次三語齊背。</p>
    </div>
    <div class="card stack" style="gap:10px;">
      <strong style="font-size:16px;">🌐 本課步驟表 <small class="en" lang="en">Step Table</small></strong>
      <div style="overflow-x:auto;">
        <table style="width:100%;border-collapse:collapse;font-size:13.5px;">
          <thead><tr>
            <th style="border:1px solid #e2e8f0;padding:10px;background:#dbeafe;">步</th>
            <th style="border:1px solid #e2e8f0;padding:10px;background:#dbeafe;">手勢</th>
            <th style="border:1px solid #e2e8f0;padding:10px;background:#dbeafe;">中文</th>
            <th style="border:1px solid #e2e8f0;padding:10px;background:#dbeafe;">English</th>
            <th style="border:1px solid #e2e8f0;padding:10px;background:#dbeafe;">Tiếng Việt</th>
          </tr></thead>
          <tbody id="tri-tbody"></tbody>
        </table>
      </div>
      <p style="margin:0;font-size:12.5px;color:#64748b;">閃卡口訣：{esc(lesson['cue'])}</p>
    </div>
  </section>

  <div id="self-check-bar" class="diag-bar" hidden style="margin:18px 0 28px;"></div>
</main>

<script src="shared/t4_thin_shell.js"></script>
<script>
const LESSON_ID = {js_str(lid)};
const NOTE_KEY = "bible100_t4_" + LESSON_ID + "_notes";
const STEPS = {steps_js};
const QUIZ = {quiz_js};
const CLIMB_QS = {climb_js};
const MATCH_PAIRS = {match_js};
const C_TOOLS = {c_tools_js};
const AI_TOOLS = {ai_js};
const EXCUSES = {excuses_js};
const TRI_ROWS = {tri_js};
const GALLERY = {gallery_js};
const TEACHER = {{
  recruit: {js_str(teacher['recruit'])},
  faq: {js_str(lesson.get('pastor_risk',''))},
  props: {js_str(teacher['props'])}
}};

const LAYER_TABS = [
  {{ id: "standard", label: "標準版", dot: "#2563eb", html: "" }},
  {{ id: "child", label: "兒童版", dot: "#059669", html: {js_str(child_html)} }},
  {{ id: "advance", label: "進深版", dot: "#4338ca", html: {js_str(advance_html)} }},
{extra_tabs_js}  {{ id: "appendix", label: "教師附錄", dot: "#475569", html: {js_str(appendix_html)} }}
];

const LAYER_LENS = {{
  child: {{ c: "#047857", b: "#ecfdf5", t: "🧒 用故事、動作和小遊戲一起懂" }},
  advance: {{ c: "#4338ca", b: "#eef2ff", t: "📖 看經文脈絡與信仰張力" }},
{extra_lens_js}  appendix: {{ c: "#b45309", b: "#fffbeb", t: "🧑‍🏫 帶組節奏、降壓話術與牧養界線" }}
}};

let currentLayer = "standard";
let currentStep = 0;
let autoTimer = null;
let showTeacherAnswers = false;
const userQuizAnswers = {{}};
const climbSolved = [false, false, false, false];
let selectedLeft = null;
const matchedIds = [];

function initLayerTabs() {{
  document.getElementById("layer-tabbar").innerHTML = LAYER_TABS.map(t => `
    <button type="button" onclick="switchLayer('${{t.id}}')" data-t="${{t.id}}" class="mini-tab ${{t.id === currentLayer ? 'active' : ''}}">
      <span class="dot" style="background:${{t.dot}};"></span>${{t.label}}
    </button>`).join("");
}}

function renderLayerContent() {{
  const box = document.getElementById("layer-content");
  box.innerHTML = "";
  if (currentLayer === "standard") return;
  const activeObj = LAYER_TABS.find(t => t.id === currentLayer);
  if (!activeObj) return;
  const lens = LAYER_LENS[currentLayer];
  const tpl = document.getElementById("b100-tab-" + currentLayer);
  box.innerHTML = `
    <div class="lens-band" style="--lc:${{lens.c}};--lb:${{lens.b}};">
      <div><span class="lens-k">${{activeObj.label}}</span><strong>${{lens.t}}</strong></div>
      <button type="button" onclick="switchLayer('standard')" class="btn">← 回標準版</button>
    </div>` + (tpl ? tpl.innerHTML : "") + activeObj.html;
  if (tpl) box.querySelectorAll("[data-b100-legacy]").forEach(el => el.remove());
  if (currentLayer === "child") {{ renderChildClimb(); renderMatchGame(); }}
}}

function switchLayer(id) {{
  currentLayer = id;
  document.querySelectorAll("#layer-tabbar .mini-tab").forEach(btn => {{
    btn.classList.toggle("active", btn.getAttribute("data-t") === id);
  }});
  if (id === "standard") {{
    document.getElementById("view-layer").classList.add("hidden");
    switchView("l1");
  }} else {{
    ["l1","b","c","practice","trilingual"].forEach(v => {{
      document.getElementById("view-" + v).classList.add("hidden");
      document.getElementById("nav-" + v).classList.remove("active");
    }});
    document.getElementById("view-layer").classList.remove("hidden");
    renderLayerContent();
    window.scrollTo({{ top: 0, behavior: "smooth" }});
  }}
}}

function switchView(view) {{
  currentLayer = "standard";
  document.querySelectorAll("#layer-tabbar .mini-tab").forEach(btn => {{
    btn.classList.toggle("active", btn.getAttribute("data-t") === "standard");
  }});
  document.getElementById("view-layer").classList.add("hidden");
  ["l1","b","c","practice","trilingual"].forEach(v => {{
    document.getElementById("view-" + v).classList.toggle("hidden", v !== view);
    document.getElementById("nav-" + v).classList.toggle("active", v === view);
  }});
}}

function applyScene(i) {{
{scene_js_fn}
}}
function renderStep(idx) {{
  currentStep = idx;
  const s = STEPS[idx];
  document.getElementById("cap-title").textContent = s.title;
  document.getElementById("cap-verses").textContent = s.verses + "｜" + s.theology;
  document.getElementById("cap-script").textContent = s.script;
  document.getElementById("cap-action").textContent = "✋ 現在跟我做：" + s.action;
  const cap = document.getElementById("live-caption");
  cap.className = "live-caption" + (s.stage === "sin" ? " stage-sin" : s.stage === "cross" ? " stage-cross" : s.stage === "life" ? " stage-life" : "");
  try {{ applyScene(idx); }} catch (e) {{ console.warn(e); }}
  document.getElementById("steps-grid").innerHTML = STEPS.map((item, i) => {{
    const stCls = item.stage === "sin" ? "sin-step" : item.stage === "cross" ? "cross-step" : item.stage === "life" ? "life-step" : "";
    return `<button type="button" onclick="renderStep(${{i}})" class="step-chip ${{stCls}} ${{i === idx ? 'active' : ''}}">${{item.chip}}</button>`;
  }}).join("");
}}
function nextStep() {{ renderStep((currentStep + 1) % STEPS.length); }}
function prevStep() {{ renderStep((currentStep - 1 + STEPS.length) % STEPS.length); }}
function toggleAutoPlay() {{
  const btn = document.getElementById("autoplay-btn");
  if (autoTimer) {{ clearInterval(autoTimer); autoTimer = null; btn.textContent = "▶ 演示"; return; }}
  btn.textContent = "⏸ 停止";
  autoTimer = setInterval(nextStep, 2800);
}}

function switchCheckMode(mode) {{
  document.getElementById("check-mode-quiz").classList.toggle("hidden", mode !== "quiz");
  document.getElementById("check-mode-qa").classList.toggle("hidden", mode !== "qa");
  document.getElementById("chk-btn-quiz").classList.toggle("btn-primary", mode === "quiz");
  document.getElementById("chk-btn-qa").classList.toggle("btn-primary", mode === "qa");
  if (mode === "qa") renderStepQA();
}}
function renderQuiz() {{
  document.getElementById("quiz-container").innerHTML = QUIZ.map((q, qi) => `
    <div class="box-soft">
      <strong style="font-size:13px;">${{q.q}}</strong>
      <div style="margin-top:6px;" class="stack" >
        ${{q.opts.map((o, oi) => `
          <label style="display:flex;gap:6px;align-items:flex-start;font-size:12.5px;">
            <input type="radio" name="quiz${{qi}}" value="${{oi}}" onchange="userQuizAnswers[${{qi}}]=${{oi}};updateQuizScore();">
            <span>${{o}}</span>
          </label>`).join("")}}
      </div>
      <div class="teacher-ans hidden" style="margin-top:6px;font-size:12px;color:#047857;">答案：${{q.opts[q.ans]}}｜${{q.tip}}</div>
    </div>`).join("");
}}
function updateQuizScore() {{
  document.getElementById("quiz-score").textContent = "已作答 " + Object.keys(userQuizAnswers).length + " / " + QUIZ.length + " 題";
}}
function toggleTeacherAnswers() {{
  showTeacherAnswers = !showTeacherAnswers;
  document.querySelectorAll(".teacher-ans").forEach(el => el.classList.toggle("hidden", !showTeacherAnswers));
  document.getElementById("teacher-ans-btn").textContent = showTeacherAnswers ? "隱藏答案" : "教師顯示答案";
}}
function gradeQuiz() {{
  let ok = 0;
  QUIZ.forEach((q, i) => {{ if (userQuizAnswers[i] === q.ans) ok++; }});
  const fb = document.getElementById("quiz-feedback");
  fb.classList.remove("hidden");
  fb.className = "box-tint-" + (ok >= 4 ? "green" : "amber");
  fb.innerHTML = `<strong>得分 ${{ok}} / ${{QUIZ.length}}</strong>` + (ok === QUIZ.length
    ? `<p style="margin:4px 0 0;font-size:13px;">全對了！可以試著把這課教給一位朋友。</p>`
    : `<p style="margin:4px 0 0;font-size:13px;">沒關係，再想想這幾題：</p><ul style="margin:4px 0 0;padding-left:18px;font-size:13px;">${{QUIZ.map((q, i) => userQuizAnswers[i] === q.ans ? "" : `<li>第 ${{i + 1}} 題${{userQuizAnswers[i] == null ? "（還沒作答）" : ""}}：${{q.tip}}</li>`).join("")}}</ul><p style="margin:4px 0 0;font-size:13px;">也可以回 A 動作核再走一輪教練。</p>`);
}}
function renderStepQA() {{
  document.getElementById("step-qa-list").innerHTML = STEPS.map(s => `
    <div class="box-soft"><strong style="font-size:13px;">${{s.qaQ}}</strong>
    <p style="margin:4px 0 0;font-size:12.5px;color:#334155;">${{s.qaA}}</p></div>`).join("");
}}

function renderChildClimb() {{
  const box = document.getElementById("child-climb-list");
  if (!box) return;
  box.innerHTML = CLIMB_QS.map((q, i) => `
    <div class="box-soft" style="padding:8px;">
      <div style="font-size:12.5px;font-weight:700;">${{q.q}}</div>
      <div style="margin-top:6px;display:flex;gap:6px;">
        <button type="button" class="btn" onclick="answerClimb(${{i}}, true)">是</button>
        <button type="button" class="btn" onclick="answerClimb(${{i}}, false)">否</button>
      </div>
      <div id="climb-fb-${{i}}" style="margin-top:4px;font-size:12px;font-weight:800;"></div>
    </div>`).join("");
}}
function answerClimb(i, val) {{
  const ok = CLIMB_QS[i].ans === val;
  climbSolved[i] = ok;
  const fb = document.getElementById("climb-fb-" + i);
  fb.textContent = ok ? "✓ 答對了" : "再想想喔";
  fb.style.color = ok ? "#047857" : "#b45309";
  const n = climbSolved.filter(Boolean).length;
  document.getElementById("climb-progress-label").textContent = "第 " + n + " / 4 階";
  document.getElementById("climb-bar").style.width = (10 + n * 22.5) + "%";
}}
function renderMatchGame() {{
  const L = document.getElementById("match-left");
  const R = document.getElementById("match-right");
  if (!L || !R) return;
  const left = MATCH_PAIRS.slice();
  const right = MATCH_PAIRS.slice().sort(() => Math.random() - 0.5);
  L.innerHTML = left.map(p => `<button type="button" class="btn" style="width:100%;" data-id="${{p.id}}" onclick="pickLeft('${{p.id}}', this)">${{p.left}}</button>`).join("");
  R.innerHTML = right.map(p => `<button type="button" class="btn" style="width:100%;" data-id="${{p.id}}" onclick="pickRight('${{p.id}}')">${{p.right}}</button>`).join("");
}}
function pickLeft(id, btn) {{
  selectedLeft = id;
  document.querySelectorAll("#match-left .btn").forEach(b => b.classList.remove("btn-primary"));
  btn.classList.add("btn-primary");
}}
function pickRight(id) {{
  const fb = document.getElementById("match-feedback");
  if (!selectedLeft) {{ fb.classList.remove("hidden"); fb.textContent = "先點左邊再點右邊"; return; }}
  if (selectedLeft === id) {{
    if (!matchedIds.includes(id)) matchedIds.push(id);
    fb.classList.remove("hidden"); fb.style.color = "#047857"; fb.textContent = "配對成功！";
    document.querySelectorAll(`[data-id="${{id}}"]`).forEach(b => {{ b.disabled = true; b.style.opacity = .5; }});
  }} else {{
    fb.classList.remove("hidden"); fb.style.color = "#b45309"; fb.textContent = "再配一次";
  }}
  selectedLeft = null;
  document.getElementById("match-score").textContent = matchedIds.length + " / 4 配對";
}}

function renderC() {{
  const hues = ["blue","amber","green","blue"];
  document.getElementById("c-tools-grid").innerHTML = C_TOOLS.map((t,i) => `
    <div class="content-card ${{hues[i%4]}}">
      <strong style="font-size:15px;">${{t.name}}</strong>
      <div style="margin:6px 0;font-size:12px;font-weight:800;opacity:.75;">適合：${{t.fit}}</div>
      <p style="margin:0;font-size:13.5px;line-height:1.55;">${{t.desc}}</p>
      <p style="margin:10px 0 0;font-size:12px;">本課選用 · 不必全做</p>
    </div>`).join("");
  document.getElementById("ai-toolbox-grid").innerHTML = AI_TOOLS.map(t => `
    <div class="content-card" style="border-color:#c4b5fd;background:linear-gradient(180deg,#f5f3ff,#fff);">
      <strong style="font-size:14.5px;color:#5b21b6;">${{t.title}}</strong>
      <p style="margin:6px 0 10px;font-size:13px;line-height:1.5;">${{t.desc}}</p>
      <button type="button" class="btn btn-primary" data-prompt="${{encodeURIComponent(t.prompt)}}" onclick="copyPrompt(this)">複製 Prompt</button>
      <span style="margin-left:8px;font-size:11.5px;color:#7c3aed;">⚠️ 草稿須人審</span>
    </div>`).join("");
}}
function copyPrompt(btn) {{
  const p = decodeURIComponent(btn.getAttribute("data-prompt") || "");
  navigator.clipboard.writeText(p).then(() => {{ btn.textContent = "已複製"; setTimeout(() => btn.textContent = "複製 Prompt", 1200); }});
}}
function renderExcuses() {{
  document.getElementById("excuses-list").innerHTML = EXCUSES.map((e,i) => `
    <details class="content-card amber" style="padding:12px 14px;" ${{i===0?"open":""}}>
      <summary style="cursor:pointer;font-weight:800;font-size:14px;">若有人說：「${{e.q}}」</summary>
      <p style="margin:10px 0 0;font-size:13.5px;line-height:1.55;color:#334155;"><strong>你可以這樣帶：</strong>${{e.a}}</p>
    </details>`).join("");
}}
function renderTri() {{
  document.getElementById("tri-tbody").innerHTML = TRI_ROWS.map(r => `
    <tr>
      <td style="border:1px solid #bfdbfe;padding:10px;font-weight:900;background:#eff6ff;">${{r.step}}</td>
      <td style="border:1px solid #e2e8f0;padding:10px;font-weight:700;">${{r.gesture}}</td>
      <td style="border:1px solid #e2e8f0;padding:10px;font-size:14px;font-weight:700;">${{r.zh}}</td>
      <td style="border:1px solid #e2e8f0;padding:10px;">${{r.en}}</td>
      <td style="border:1px solid #e2e8f0;padding:10px;">${{r.vi}}</td>
    </tr>`).join("");
}}
function renderGallery() {{
  document.getElementById("gallery-grid").innerHTML = GALLERY.map((src, i) => `
    <a href="${{src}}" target="_blank" rel="noopener"><img src="${{src}}" alt="圖${{i+1}}" loading="lazy"></a>`).join("");
}}

function saveTeacherNote() {{
  try {{ localStorage.setItem(NOTE_KEY, document.getElementById("teacher-note").value); document.getElementById("note-status").textContent = "已存"; }}
  catch (e) {{ document.getElementById("note-status").textContent = "無法存"; }}
}}
function insertNoteTemplate(kind) {{
  const map = {{ recruit: TEACHER.recruit, faq: TEACHER.faq, props: TEACHER.props }};
  const ta = document.getElementById("teacher-note");
  ta.value = (ta.value ? ta.value + "\\n\\n" : "") + (map[kind] || "");
  saveTeacherNote();
}}
function exportTeacherNote() {{
  const blob = new Blob([document.getElementById("teacher-note").value], {{ type: "text/plain" }});
  const a = document.createElement("a"); a.href = URL.createObjectURL(blob); a.download = LESSON_ID + "_notes.txt"; a.click();
}}
function copyTeacherNote() {{
  navigator.clipboard.writeText(document.getElementById("teacher-note").value);
}}

function selfCheck() {{
  const bar = document.getElementById("self-check-bar");
  if (!bar) return;
  const debug = window.B100ThinShell ? window.B100ThinShell.isDebug() : /(?:\\?|&)debug=1(?:&|$)/.test(location.search || "");
  bar.hidden = !debug;
  if (!debug) return;
  const ok = STEPS.length >= 5 && QUIZ.length === 5 && LAYER_TABS.length >= 4 && TRI_ROWS.length === STEPS.length;
  bar.innerHTML = ok
    ? `<span style="color:#047857;font-weight:800;">自測通過</span> · STEPS ${{STEPS.length}} · QUIZ ${{QUIZ.length}} · 圖廊 ${{GALLERY.length}} · 層 Tab ${{LAYER_TABS.length}} · 視窗 5`
    : `<span style="color:#b91c1c;font-weight:800;">自測未滿</span> · 請檢查資料包`;
}}

document.addEventListener("DOMContentLoaded", () => {{
  initLayerTabs();
  renderStep(0);
  renderQuiz();
  renderC();
  renderExcuses();
  renderTri();
  renderGallery();
  try {{ document.getElementById("teacher-note").value = localStorage.getItem(NOTE_KEY) || ""; }} catch (e) {{}}
  if (document.getElementById("sec-reading")) {{
    document.querySelectorAll("a[data-read]").forEach(a => {{ a.href = "#sec-reading"; }});
  }}
  selfCheck();
  if (window.B100ThinShell) {{
    window.B100ThinShell.applyDebugBarGate();
    window.B100ThinShell.hardenExternalLinks();
  }}
}});
</script>
</body>
</html>
"""


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    # T4-T2-L1～L10 已升 V2.2.1；重跑本腳本不得覆蓋
    SKIP_V2 = {
        "T4-T2-L1",
        "T4-T2-L2",
        "T4-T2-L3",
        "T4-T2-L4",
        "T4-T2-L5",
        "T4-T2-L6",
        "T4-T2-L7",
        "T4-T2-L8",
        "T4-T2-L9",
        "T4-T2-L10",
    }
    for uid in ALL_IDS:
        if uid in SKIP_V2:
            print(f"SKIP {uid} (V2.2.1 shell — use scripts/gen_t4_t2_l*_v2_page.py)")
            continue
        lesson = LESSONS[uid]
        path = OUT / f"{uid}.html"
        html = render(lesson)
        path.write_text(html, encoding="utf-8")
        # structural self-test
        need = ["layer-tabbar", "view-l1", "view-b", "view-c", "view-practice", "view-trilingual", "self-check-bar", "duo", "STEPS"]
        miss = [n for n in need if n not in html]
        print(f"OK {path.name} bytes={path.stat().st_size} miss={miss or '-'}")
    inject_all(track="t2")


if __name__ == "__main__":
    main()
