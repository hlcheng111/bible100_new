# -*- coding: utf-8 -*-
"""T1 L2–L6 gold dual-pane lessons (image + interactive) — template for other pillars.

Policy (overlay, not rewrite SSOT):
  - Lesson titles / theology = T4_THREE_LAYER_TABLE (罪／十架／信／佈道／門訓)
  - Drama role + must-do interaction + pastor risk = pedagogy layer from image_t1 cards
  - Hero art from languages/cn/T4/image_t1/ mapped by theme (not filename L#)
  - L1 remains handcrafted gold; this script only writes L2–L6

Run: python scripts/gen_t4_t1_gold_l2_l6.py
"""
from __future__ import annotations

import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "languages" / "interactive" / "t4"
SCRIPTS = Path(__file__).resolve().parent
IMG = "../../cn/T4/image_t1"


def _load(name: str, file: str):
    path = SCRIPTS / file
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    assert spec.loader
    spec.loader.exec_module(mod)
    return mod


# Theme-mapped hero (image_t1 filename ≠ SSOT L# — see docs)
GOLD = {
    "T4-T1-L2": dict(
        role="轉向者",
        grade="B-MVP",
        one_overlay="罪使人與神隔離；悔改是回轉歸向神。",
        must="兩站走位：隔離 → 轉向（勿渲染滅亡恐怖）",
        risk="勿說神拋棄人；勿細描地獄；懊悔≠悔改要講清。",
        hero=f"{IMG}/image_t1_04.png",
        hero_cap="參考圖：離開黑暗／轉向光（用於罪隔→回轉教法；定案主題＝罪與悔改）",
        thicken=["避險選擇站（聽過神 vs 轉向神）", "求救呼喊：知道有救≠投靠", "真假分類卡：懊悔／悔改"],
        interact_id="ix-l2",
    ),
    "T4-T1-L3": dict(
        role="賜予者",
        grade="B-MVP",
        one_overlay="神的愛不是空話，是把獨生子賜下——十架開路。",
        must="分卡辨認：哪一張代表「賜下／十架橋」",
        risk="孩童易把「獨生子」當普通禮物；勿變勵志空殼；酷刑細節【牧】攔截。",
        hero=f"{IMG}/image_t1_03.png",
        hero_cap="父賜獨生子示意（對齊定案：獨生子與十字架）",
        thicken=["十架橋 SVG 高亮", "不是我爬回去／是祂下來", "道具十架架鴻溝"],
        interact_id="ix-l3",
    ),
    "T4-T1-L4": dict(
        role="領受者／得生命者",
        grade="B-MVP",
        one_overlay="凡相信祂的，不致滅亡，反得永生。",
        must="門卡進入：知道故事 ≠ 相信投靠",
        risk="簡化「相信」成聽故事；永生誤解成長壽／今世福氣。",
        hero=f"{IMG}/image_t1_05.png",
        hero_cap="領受永生手勢主視覺；副圖可用 image_t1_04 對比滅亡／相信",
        hero2=f"{IMG}/image_t1_04.png",
        thicken=["手勢：敞開領受", "點名：我願意相信耶穌", "燈光對比（低齡）"],
        interact_id="ix-l4",
    ),
    "T4-T1-L5": dict(
        role="見證者",
        grade="A",
        one_overlay="約 3:16 是神愛的好消息——練成一套、教得出。",
        must="集體背誦約 3:16 ＋ 5 分鐘串講（開場→罪→十架→信→邀請）",
        risk="背誦流於機械；傳銷式壓力話術禁用；同堂勿塞多套方法。",
        hero=f"{IMG}/image_t1_06.png",
        hero_cap="經文牌匾／見證者主視覺（A 滿）；副圖 image_t1_07",
        hero2=f"{IMG}/image_t1_07.png",
        thicken=["愛／賜下／相信關鍵詞點亮", "兩兩互教計時", "其他佈道法→C"],
        interact_id="ix-l5",
    ),
    "T4-T1-L6": dict(
        role="傳揚者",
        grade="B-MVP",
        one_overlay="領受這份愛，也溫柔地告訴別人；四拍起步。",
        must="兩兩分享：我想告訴誰這個好消息（降壓：分享不是說教）",
        risk="壓力感太重，讓孩子覺得要「說教」；門訓勿變績效。",
        hero=f"{IMG}/image_t1_08.png",
        hero_cap="向同伴分享小場景（傳揚者）",
        thicken=["四拍指遊戲：讀／禱／團／帶", "屬靈生日卡示意", "指向 T2 主禱文"],
        interact_id="ix-l6",
    ),
}


def interact_l2() -> str:
    return r"""
<div class="ix" id="ix-l2">
  <strong>✋ 必做互動｜兩站走位</strong>
  <p class="ix-hint">點選高亮。遊戲只是幫助明白；對象是神，不是卡片。</p>
  <svg viewBox="0 0 640 180" class="ix-svg">
    <rect id="l2a0" x="40" y="30" width="220" height="120" rx="16" fill="#fee2e2" stroke="#b91c1c" stroke-width="3"/>
    <text x="150" y="85" text-anchor="middle" font-size="15" font-weight="800">1 隔離</text>
    <text x="150" y="110" text-anchor="middle" font-size="12">罪書下沉・分開</text>
    <rect id="l2a1" x="380" y="30" width="220" height="120" rx="16" fill="#fff" stroke="#94a3b8" stroke-width="2"/>
    <text x="490" y="85" text-anchor="middle" font-size="15" font-weight="800">2 轉向</text>
    <text x="490" y="110" text-anchor="middle" font-size="12">回轉歸向神</text>
    <path d="M270 90 H370" stroke="#64748b" stroke-width="3" marker-end="url(#arr)"/>
    <defs><marker id="arr" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto"><path d="M0,0 L6,3 L0,6 Z" fill="#64748b"/></marker></defs>
  </svg>
  <div class="ix-btns">
    <button type="button" class="ix-btn primary" onclick="l2Pos(0)">1 隔離</button>
    <button type="button" class="ix-btn" onclick="l2Pos(1)">2 轉向</button>
  </div>
  <p id="l2cap" class="ix-cap">第1站：右手拿罪書下沉，與神的手分開——隔離是真的。</p>
</div>
<script>
var L2C=["第1站：右手拿罪書下沉，與神的手分開——隔離是真的。","第2站：口說「我離開了」，放下罪書，身體轉向神——悔改是回轉，不是表演。"];
function l2Pos(i){for(var k=0;k<2;k++){var el=document.getElementById("l2a"+k);if(!el)continue;el.setAttribute("stroke",k===i?"#1d4ed8":"#94a3b8");el.setAttribute("stroke-width",k===i?"4":"2");el.setAttribute("fill",k===i?(i===0?"#fee2e2":"#dbeafe"):"#fff");}document.getElementById("l2cap").textContent=L2C[i];}
</script>
"""


def interact_l3() -> str:
    return r"""
<div class="ix" id="ix-l3">
  <strong>✋ 必做互動｜分卡：哪張＝「賜下／十架」</strong>
  <p class="ix-hint">點選卡片。正確＝獨生子賜下成為橋；不是普通禮物盒。</p>
  <div class="ix-cards" id="l3cards">
    <button type="button" class="ix-card" data-ok="0" onclick="l3Pick(this,false)">普通禮物盒</button>
    <button type="button" class="ix-card" data-ok="1" onclick="l3Pick(this,true)">獨生子賜下・十架橋</button>
    <button type="button" class="ix-card" data-ok="0" onclick="l3Pick(this,false)">自己爬回去</button>
    <button type="button" class="ix-card" data-ok="0" onclick="l3Pick(this,false)">多做善事抵罪</button>
  </div>
  <p id="l3cap" class="ix-cap">請選出代表「賜下」的那一張。</p>
  <svg viewBox="0 0 640 140" class="ix-svg" style="margin-top:8px">
    <rect x="40" y="40" width="120" height="70" rx="10" fill="#dbeafe" stroke="#1d4ed8" stroke-width="2"/>
    <text x="100" y="80" text-anchor="middle" font-size="13" font-weight="800">神的手</text>
    <rect id="l3bridge" x="200" y="55" width="240" height="40" rx="8" fill="#fef3c7" stroke="#b45309" stroke-width="2" opacity="0.35"/>
    <text x="320" y="80" text-anchor="middle" font-size="12" font-weight="800">十架橋（點對才亮）</text>
    <rect x="480" y="40" width="120" height="70" rx="10" fill="#dcfce7" stroke="#047857" stroke-width="2"/>
    <text x="540" y="80" text-anchor="middle" font-size="13" font-weight="800">人的手</text>
  </svg>
</div>
<script>
function l3Pick(btn,ok){document.querySelectorAll("#l3cards .ix-card").forEach(function(b){b.classList.remove("ok","bad");});btn.classList.add(ok?"ok":"bad");document.getElementById("l3bridge").setAttribute("opacity",ok?"1":"0.35");document.getElementById("l3cap").textContent=ok?"對：不是我爬回去，是祂下來接我——獨生子賜下成為橋。":"再想：普通禮物／自救都不是「賜下獨生子」。";}
</script>
"""


def interact_l4() -> str:
    return r"""
<div class="ix" id="ix-l4">
  <strong>✋ 必做互動｜門卡：知道 ≠ 相信投靠</strong>
  <p class="ix-hint">只有「相信投靠」可進入生命圈。遊戲≠得救；回應的對象是耶穌。</p>
  <div class="ix-cards">
    <button type="button" class="ix-card" onclick="l4Gate(false)">我聽過約 3:16</button>
    <button type="button" class="ix-card" onclick="l4Gate(false)">我知道耶穌的故事</button>
    <button type="button" class="ix-card" onclick="l4Gate(true)">我相信耶穌，願意投靠祂</button>
  </div>
  <svg viewBox="0 0 640 170" class="ix-svg">
    <circle id="l4life" cx="420" cy="85" r="70" fill="#ecfdf5" stroke="#047857" stroke-width="3" opacity="0.4"/>
    <text x="420" y="80" text-anchor="middle" font-size="14" font-weight="800">生命圈</text>
    <text x="420" y="100" text-anchor="middle" font-size="11">不致滅亡・反得永生</text>
    <rect id="l4out" x="40" y="40" width="160" height="90" rx="12" fill="#f1f5f9" stroke="#94a3b8" stroke-width="2"/>
    <text x="120" y="90" text-anchor="middle" font-size="13" font-weight="700">門外</text>
  </svg>
  <p id="l4cap" class="ix-cap">選一張門卡看看能否進入。</p>
  <div class="ix-btns" style="margin-top:6px">
    <button type="button" class="ix-btn" onclick="l4Hand()">加厚：領受手勢</button>
  </div>
</div>
<script>
function l4Gate(ok){document.getElementById("l4life").setAttribute("opacity",ok?"1":"0.35");document.getElementById("l4out").setAttribute("stroke",ok?"#94a3b8":"#b91c1c");document.getElementById("l4cap").textContent=ok?"進入：相信是投靠祂，不是只知道故事。永生＝與神同在的生命，不是只會長壽。":"仍在門外：知道故事 ≠ 相信投靠。";}
function l4Hand(){document.getElementById("l4cap").textContent="手勢：雙掌向上敞開——「主啊，我願意領受你所賜的生命。」（回應，不是靠手勢得救）";}
</script>
"""


def interact_l5() -> str:
    return r"""
<div class="ix" id="ix-l5">
  <strong>✋ 必做互動｜背誦＋串講一套（A）</strong>
  <p class="ix-hint">先點亮四節拍，再按「串講」走 5 分鐘流程。背誦要連意義，不機械。</p>
  <svg viewBox="0 0 720 160" class="ix-svg">
    <rect id="l5k0" x="20" y="40" width="150" height="80" rx="12" fill="#dbeafe" stroke="#1d4ed8" stroke-width="3"/>
    <text x="95" y="85" text-anchor="middle" font-size="14" font-weight="800">愛</text>
    <rect id="l5k1" x="190" y="40" width="150" height="80" rx="12" fill="#fff" stroke="#94a3b8" stroke-width="2"/>
    <text x="265" y="85" text-anchor="middle" font-size="14" font-weight="800">賜下</text>
    <rect id="l5k2" x="360" y="40" width="150" height="80" rx="12" fill="#fff" stroke="#94a3b8" stroke-width="2"/>
    <text x="435" y="85" text-anchor="middle" font-size="14" font-weight="800">信</text>
    <rect id="l5k3" x="530" y="40" width="170" height="80" rx="12" fill="#fff" stroke="#94a3b8" stroke-width="2"/>
    <text x="615" y="85" text-anchor="middle" font-size="14" font-weight="800">永生</text>
  </svg>
  <div class="ix-btns">
    <button type="button" class="ix-btn primary" onclick="l5Pos(0)">1 愛</button>
    <button type="button" class="ix-btn" onclick="l5Pos(1)">2 賜下</button>
    <button type="button" class="ix-btn" onclick="l5Pos(2)">3 信</button>
    <button type="button" class="ix-btn" onclick="l5Pos(3)">4 永生</button>
    <button type="button" class="ix-btn" onclick="l5Recite()">集體背約 3:16</button>
  </div>
  <p id="l5cap" class="ix-cap">第1拍：神愛世人——開場。</p>
  <p id="l5verse" class="ix-verse">神愛世人，甚至將他的獨生子賜給他們，叫一切信他的，不致滅亡，反得永生。（約 3:16）</p>
</div>
<script>
var L5C=["第1拍：神愛世人——開場。","第2拍：甚至將獨生子賜下——十架。","第3拍：叫一切信他的——個人投靠。","第4拍：不致滅亡，反得永生——收束邀請。"];
function l5Pos(i){for(var k=0;k<4;k++){var el=document.getElementById("l5k"+k);if(!el)continue;el.setAttribute("stroke",k===i?"#1d4ed8":"#94a3b8");el.setAttribute("stroke-width",k===i?"4":"2");el.setAttribute("fill",k===i?"#dbeafe":"#fff");}document.getElementById("l5cap").textContent=L5C[i]+"　串講：開場→罪→十架→信→邀請（只練一套）。";}
function l5Recite(){document.getElementById("l5cap").textContent="一起慢讀一遍：每句連動作意義——愛／賜下／信／永生。不要只衝速度。";var v=document.getElementById("l5verse");v.style.background="#fff7ed";setTimeout(function(){v.style.background="";},1200);}
</script>
"""


def interact_l6() -> str:
    return r"""
<div class="ix" id="ix-l6">
  <strong>✋ 必做互動｜兩兩分享（降壓）</strong>
  <p class="ix-hint">分享＝關心朋友，不是上台說教。四拍是生活節奏，不是績效表。</p>
  <svg viewBox="0 0 640 150" class="ix-svg">
    <rect id="l6p0" x="16" y="30" width="140" height="90" rx="12" fill="#dbeafe" stroke="#1d4ed8" stroke-width="3"/>
    <text x="86" y="80" text-anchor="middle" font-size="13" font-weight="800">讀經</text>
    <rect id="l6p1" x="172" y="30" width="140" height="90" rx="12" fill="#fff" stroke="#94a3b8" stroke-width="2"/>
    <text x="242" y="80" text-anchor="middle" font-size="13" font-weight="800">禱告</text>
    <rect id="l6p2" x="328" y="30" width="140" height="90" rx="12" fill="#fff" stroke="#94a3b8" stroke-width="2"/>
    <text x="398" y="80" text-anchor="middle" font-size="13" font-weight="800">團契</text>
    <rect id="l6p3" x="484" y="30" width="140" height="90" rx="12" fill="#fff" stroke="#94a3b8" stroke-width="2"/>
    <text x="554" y="80" text-anchor="middle" font-size="13" font-weight="800">帶一人</text>
  </svg>
  <div class="ix-btns">
    <button type="button" class="ix-btn primary" onclick="l6Pos(0)">讀</button>
    <button type="button" class="ix-btn" onclick="l6Pos(1)">禱</button>
    <button type="button" class="ix-btn" onclick="l6Pos(2)">團</button>
    <button type="button" class="ix-btn" onclick="l6Pos(3)">帶</button>
    <button type="button" class="ix-btn" onclick="l6Share()">我想告訴誰？</button>
  </div>
  <p id="l6cap" class="ix-cap">四拍之一：天天讀神話語。</p>
</div>
<script>
var L6C=["四拍之一：天天讀神話語。","四拍之二：天天與天父說話。","四拍之三：加入愛主的群體。","四拍之四：溫柔帶一人認識主（提後2:2）。"];
function l6Pos(i){for(var k=0;k<4;k++){var el=document.getElementById("l6p"+k);if(!el)continue;el.setAttribute("stroke",k===i?"#1d4ed8":"#94a3b8");el.setAttribute("stroke-width",k===i?"4":"2");el.setAttribute("fill",k===i?"#dbeafe":"#fff");}document.getElementById("l6cap").textContent=L6C[i];}
function l6Share(){document.getElementById("l6cap").textContent="兩兩輕聲說：我想把這好消息告訴______。不必演講；一句關心就好。";}
</script>
"""


INTERACT = {
    "T4-T1-L2": interact_l2,
    "T4-T1-L3": interact_l3,
    "T4-T1-L4": interact_l4,
    "T4-T1-L5": interact_l5,
    "T4-T1-L6": interact_l6,
}

EXTRA_CSS = r"""
.gold-meta{display:grid;grid-template-columns:repeat(auto-fit,minmax(160px,1fr));gap:8px;margin:0 0 12px}
.gold-meta .cell{background:#fff;border:1px solid #e2e8f0;border-radius:12px;padding:10px 12px;font-size:12.5px}
.gold-meta .cell b{display:block;font-size:10.5px;color:#64748b;margin-bottom:4px;letter-spacing:.02em}
.gold-meta .risk{border-color:#fdba74;background:#fff7ed}
.duo{display:grid;grid-template-columns:1.05fr 1fr;gap:12px;margin:12px 0}
@media(max-width:820px){.duo{grid-template-columns:1fr}}
.duo .hero{margin:0;border-radius:14px;overflow:hidden;border:1px solid #e2e8f0;background:#0f172a}
.duo .hero img{width:100%;height:auto;display:block;vertical-align:middle}
.duo .hero figcaption{font-size:11.5px;color:#cbd5e1;padding:8px 10px;background:#0f172a}
.ix{background:#f8fafc;border:1px solid #e2e8f0;border-radius:14px;padding:12px}
.ix-hint{margin:6px 0 8px;font-size:12.5px;color:#64748b}
.ix-svg{width:100%;height:auto;background:#fff;border-radius:12px;border:1px solid #e2e8f0}
.ix-btns{display:flex;flex-wrap:wrap;gap:6px;margin-top:8px}
.ix-btn{font-family:inherit;font-size:12px;font-weight:700;border:1px solid #cbd5e1;border-radius:8px;padding:6px 10px;background:#fff;cursor:pointer}
.ix-btn.primary{background:#1d4ed8;color:#fff;border-color:#1d4ed8}
.ix-cap{font-weight:700;font-size:13.5px;margin:8px 0 0}
.ix-verse{font-size:13px;line-height:1.55;padding:8px 10px;border-left:4px solid #d68910;background:#fff8e6;border-radius:0 8px 8px 0;margin:8px 0 0}
.ix-cards{display:flex;flex-wrap:wrap;gap:8px;margin:8px 0}
.ix-card{font-family:inherit;font-size:12.5px;font-weight:700;border:2px solid #cbd5e1;border-radius:12px;padding:12px 14px;background:#fff;cursor:pointer;min-width:120px}
.ix-card.ok{border-color:#047857;background:#ecfdf5}
.ix-card.bad{border-color:#b91c1c;background:#fef2f2}
.thicken{font-size:12.5px;color:#475569;margin:8px 0 0;padding-left:18px}
.pastor-box{border-left:4px solid #ea580c;background:#fff7ed;padding:10px 12px;border-radius:0 10px 10px 0;font-size:13px;margin:10px 0}
"""


def dual_pane(g: dict, uid: str) -> str:
    hero2 = ""
    if g.get("hero2"):
        hero2 = f'<p style="margin:8px 0 0;font-size:12px;"><a href="{g["hero2"]}" target="_blank" rel="noopener">副圖開啟 ↗</a></p>'
    thick = "".join(f"<li>{t}</li>" for t in g.get("thicken", []))
    return f"""
<div class="gold-meta">
  <div class="cell"><b>教法角色</b>{g['role']}</div>
  <div class="cell"><b>對齊等級</b>{g['grade']}</div>
  <div class="cell"><b>必做互動</b>{g['must']}</div>
  <div class="cell risk"><b>牧者風險</b>{g['risk']}</div>
</div>
<div class="duo">
  <figure class="hero">
    <img src="{g['hero']}" alt="{g['role']}" loading="lazy">
    <figcaption>{g['hero_cap']}</figcaption>
  </figure>
  <div>{INTERACT[uid]()}{hero2}
    <p style="margin:10px 0 4px;font-size:12px;font-weight:800;color:#64748b;">加厚備選</p>
    <ul class="thicken">{thick}</ul>
  </div>
</div>
<div class="pastor-box"><strong>牧者收束：</strong>遊戲／卡片／動作只幫助明白真理；相信的對象是耶穌，不是遊戲本身。做了動作 ≠ 已經得救——要保留「回應福音、投靠祂」的教導。不渲染滅亡恐怖畫面。</div>
"""


def build_thumbs(base: list, g: dict) -> list:
    out = [("金標主視覺", g["hero"])]
    if g.get("hero2"):
        out.append(("金標副圖", g["hero2"]))
    seen = {s for _, s in out}
    for lab, src in base or []:
        if src not in seen:
            out.append((lab, src))
            seen.add(src)
    return out


def main() -> None:
    thick = _load("gen_t4_thick_shell", "gen_t4_thick_shell.py")
    w3 = _load("gen_t4_wave3_b", "gen_t4_wave3_b.py")
    if ".duo{" not in thick.CSS:
        thick.CSS = thick.CSS + "\n" + EXTRA_CSS

    by_id = {c["id"]: dict(c) for c in w3.T1}
    OUT.mkdir(parents=True, exist_ok=True)
    marker = '<section class="view active" data-view-panel="a">'
    for uid, g in GOLD.items():
        cfg = dict(by_id[uid])
        cfg["thumbs"] = build_thumbs(cfg.get("thumbs"), g)
        cfg["extra_html"] = ""  # dual pane injected at top of A
        dual = dual_pane(g, uid)
        html = thick.render(cfg)
        if ".duo{" not in html:
            html = html.replace("</style>", EXTRA_CSS + "\n</style>", 1)
        insert = f'<div class="card"><h2>圖文互動並列（金標）</h2>{dual}</div>\n'
        if marker not in html:
            raise SystemExit(f"marker missing in {uid}")
        html = html.replace(marker, marker + "\n" + insert, 1)
        path = OUT / f"{uid}.html"
        path.write_text(html, encoding="utf-8")
        print("gold", path.name, g["grade"], g["role"])


if __name__ == "__main__":
    main()
