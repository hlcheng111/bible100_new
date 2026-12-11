# -*- coding: utf-8 -*-
"""Wire B100KineticStage into T4-T1-L1.html (6-step + 10-step)."""
from __future__ import annotations

import re
from pathlib import Path

HTML = Path(__file__).resolve().parents[1] / "languages/interactive/t4/T4-T1-L1.html"

NEW_COACH10_SVG = '''        <div class="svg-box">
          <div class="svg-wrap">
            <svg id="kinetic10Svg" viewBox="0 0 600 310" style="width:100%; height:auto; display:block;" role="img" aria-label="John 3:16 kinetic stage"></svg>
            <!-- Compat stubs for legacy id probes (visuals owned by kinetic10Svg) -->
            <span id="svg-god-hand" hidden></span>
            <span id="svg-man-hand" hidden><span id="svg-sinbook"></span></span>
            <span id="svg-top-line" hidden></span>
            <span id="svg-join-arc" hidden></span>
            <span id="svg-chasm" hidden></span>
            <span id="svg-self-arrows" hidden></span>
            <span id="svg-cross-group" hidden></span>
            <span id="svg-rise-path" hidden></span>
            <span id="svg-eternal" hidden></span>
            <span id="svg-perish-badge" hidden><span id="svg-perish-text"></span></span>
          </div>

          <!-- 緊貼圖底的隨動解說條 -->
          <div id="live-caption" class="live-caption">
            <div style="display:flex; flex-wrap:wrap; justify-content:space-between; align-items:center; gap:6px; margin-bottom:4px;">
              <strong id="cap-title" style="font-size:14.5px; color:#0f172a;"></strong>
              <span id="cap-verses" style="font-size:11px; font-weight="800"; color:#1d4ed8;"></span>
            </div>
            <div id="cap-script" style="font-size:13px; font-weight:600; color:#1e293b;"></div>
            <div id="cap-action" style="font-size:12px; color:#475569; margin-top:4px;"></div>
          </div>
        </div>
'''

# Fix typo in template - I accidentally broke style attribute
NEW_COACH10_SVG = NEW_COACH10_SVG.replace('font-weight="800";', "font-weight:800;")

DRAW_GESTURE = r'''
  function kineticShowLabels() {
    return state.lang === "zh-Hant";
  }

  function kineticStep10(idx) {
    var kin = (pack.proto_content && pack.proto_content.kinetic_steps) || {};
    var list = kin.steps_10 || [];
    return list[idx] || null;
  }

  function drawGesture(idx) {
    var steps = gestureListForCoach();
    if (idx >= steps.length) idx = 0;
    state.stepIdx = idx;
    var s = steps[idx] || {};
    var kin = (pack.proto_content && pack.proto_content.kinetic_steps) || {};
    var map6 = kin.map_6_from_10 || [0, 1, 2, 4, 7, 9];
    var k10 = null;
    if ((state.coachMode || "10") === "6") {
      k10 = kineticStep10(map6[idx] != null ? map6[idx] : idx);
    } else {
      k10 = kineticStep10(idx);
    }
    var gEl = document.getElementById("gestureSvg");
    var pEl = document.getElementById("presSvg");
    var spec;
    if (k10 && k10.view_6 && window.B100KineticStage) {
      spec = k10.view_6;
    } else if (window.B100KineticStage && B100KineticStage.fromLegacyGesture) {
      spec = B100KineticStage.fromLegacyGesture(s, idx, steps.length);
    } else {
      spec = null;
    }
    if (spec && window.B100KineticStage) {
      var opts = {
        lang: state.lang,
        showLabels: kineticShowLabels(),
        counter: String(idx + 1) + " / " + steps.length
      };
      if (gEl) B100KineticStage.render(gEl, spec, opts);
      if (pEl) B100KineticStage.render(pEl, spec, opts);
    }
    var st = document.getElementById("stepTitle"); if (st) st.innerHTML = withBridge(s.title || s.name || (k10 && k10.cue) || {});
    var sc = document.getElementById("stepCue"); if (sc) sc.innerHTML = withBridge(s.cue || s.gesture || (k10 && k10.cue) || {});
    var sd = document.getElementById("stepDesc"); if (sd) sd.innerHTML = withBridge(s.desc || s.explain || {});
    var pc = document.getElementById("presCue"); if (pc) pc.innerHTML = withBridge(s.cue || s.gesture || (k10 && k10.cue) || {});
    var pills = document.getElementById("stepPills");
    if (pills) pills.innerHTML = steps.map(function (_, i) {
      return '<button type="button" class="step-pill' + (i === idx ? " active" : "") + '" data-step="' + i + '">' + (i + 1) + "</button>";
    }).join("");
  }
'''

RENDER_STEP = r'''
    function renderStep(idx) {
      currentStep = idx;
      const s = STEPS[idx];
      if (!s) return;
      const k = (window.B100_STUDY_PACK && B100_STUDY_PACK.proto_content &&
        B100_STUDY_PACK.proto_content.kinetic_steps &&
        B100_STUDY_PACK.proto_content.kinetic_steps.steps_10)
        ? B100_STUDY_PACK.proto_content.kinetic_steps.steps_10[idx] : null;
      const lang = (window.B100_STUDY_PACK && document.querySelector(".lang-btn.active"))
        ? (document.querySelector(".lang-btn.active").getAttribute("data-lang") || "zh-Hant")
        : "zh-Hant";
      const pick = (obj) => {
        if (!obj) return "";
        if (typeof obj === "string") return obj;
        return obj[lang] || obj.en || obj["zh-Hant"] || "";
      };
      const capTitle = document.getElementById("cap-title");
      if (capTitle) capTitle.textContent = (k && k.cue) ? pick(k.cue) : s.title;
      const cv = document.getElementById("cap-verses");
      if (cv) cv.textContent = `${s.verses}｜${s.theology}`;
      const cs = document.getElementById("cap-script");
      if (cs) cs.textContent = s.script;
      const ca = document.getElementById("cap-action");
      if (ca) ca.textContent = (lang === "zh-Hant" ? "✋ 動作：" : "✋ ") + s.action;

      const cap = document.getElementById("live-caption");
      if (cap) cap.className = "live-caption" + (s.stage === "sin" ? " stage-sin" : s.stage === "cross" ? " stage-cross" : s.stage === "life" ? " stage-life" : "");

      const svg = document.getElementById("kinetic10Svg");
      if (svg && window.B100KineticStage && k) {
        B100KineticStage.render(svg, k, {
          lang: lang,
          showLabels: lang === "zh-Hant",
          counter: String(idx + 1) + " / " + STEPS.length
        });
      } else if (svg && window.B100KineticStage) {
        // fallback from legacy STEPS coords
        const spec = {
          mode: "half",
          left: { x: s.svg.god[0], y: s.svg.god[1], shape: s.svg.cross > 0.5 ? "cross" : "open" },
          right: { x: s.svg.man[0], y: s.svg.man[1], shape: s.svg.sinbook > 0.5 ? "hold_sin" : "open", dim: s.svg.manOp < 0.5 },
          flows: [],
          props: { cross: s.svg.cross > 0.5, sinBook: s.svg.sinbook > 0.5, eternal: s.svg.eternal > 0.5 },
          labels: {
            left: { "zh-Hant": "神", en: "God", vi: "Chúa", id: "Allah" },
            right: { "zh-Hant": "人", en: "Human", vi: "Người", id: "Manusia" },
            sin: { "zh-Hant": "罪", en: "Sin", vi: "Tội", id: "Dosa" },
            eternal: { "zh-Hant": "永生", en: "Life", vi: "Sống", id: "Hidup" }
          }
        };
        if (s.svg.arrows > 0.5) spec.flows.push("bounce_fail");
        else if (s.svg.rise > 0.5) spec.flows.push("rise");
        else if (s.num === 5) spec.flows.push("drop");
        else if (s.num === 4) spec.flows.push("flow_r");
        B100KineticStage.render(svg, spec, { lang: lang, showLabels: lang === "zh-Hant", counter: (idx + 1) + " / " + STEPS.length });
      }

      const grid = document.getElementById("steps-grid");
      if (grid) grid.innerHTML = STEPS.map((item, i) => {
        const stCls = item.stage === "sin" ? "sin-step" : item.stage === "cross" ? "cross-step" : item.stage === "life" ? "life-step" : "";
        return `<button onclick="renderStep(${i})" class="step-chip ${stCls} ${i === idx ? 'active' : ''}">${item.chip}</button>`;
      }).join("");
    }
'''


def main() -> None:
    text = HTML.read_text(encoding="utf-8")

    if "b100_kinetic_stage.js" not in text:
        text = text.replace(
            '<script src="shared/t4_thin_shell.js"></script>',
            '<script src="shared/b100_kinetic_stage.js"></script>\n'
            '<script src="shared/t4_thin_shell.js"></script>',
            1,
        )

    # mapHint copy
    text = text.replace(
        'data-i18n-zh="這張全景＝過去「防迷路圖＋神愛世人骨架」的合併版：點進程即可連動下方雙手教練。"',
        'data-i18n-zh="點選下方 6 個福音進程，即時看重點並連動下方雙手教練。"',
        1,
    )
    text = text.replace(
        'data-i18n-en="This panorama merges the old overview + skeleton map: tap a process to jump the gesture coach below."',
        'data-i18n-en="Tap one of the 6 gospel process buttons to see the key point and jump the hand coach below."',
        1,
    )
    text = text.replace(
        'data-i18n-vi="Bản đồ này gộp toàn cảnh + khung xương: chạm tiến trình để nhảy tới huấn luyện tay."',
        'data-i18n-vi="Chạm một trong 6 tiến trình phúc âm để xem trọng điểm và nhảy tới huấn luyện tay bên dưới."',
        1,
    )
    text = text.replace(
        'data-i18n-id="Peta ini menggabungkan panoráma + kerangka: ketuk proses untuk loncat ke pelatih gerakan."',
        'data-i18n-id="Ketuk salah satu dari 6 proses Injil untuk melihat poin utama dan loncat ke pelatih tangan di bawah."',
        1,
    )
    text = text.replace(
        ">這張全景＝過去「防迷路圖＋神愛世人骨架」的合併版：點進程即可連動下方雙手教練。</p>",
        ">點選下方 6 個福音進程，即時看重點並連動下方雙手教練。</p>",
        1,
    )

    # Replace coach10 SVG block (from <div class="svg-box"> through live-caption closing, before steps-grid)
    text2, n = re.subn(
        r'<div class="svg-box">\s*<div class="svg-wrap">\s*<svg viewBox="0 0 600 310".*?</div>\s*'
        r'<!-- 緊貼圖底的隨動解說條 -->\s*<div id="live-caption"[^>]*>.*?</div>\s*</div>',
        NEW_COACH10_SVG.rstrip() + "\n",
        text,
        count=1,
        flags=re.S,
    )
    if n != 1:
        raise SystemExit(f"coach10 svg replace failed: {n}")
    text = text2

    # Replace drawGesture function
    text2, n = re.subn(
        r"  function drawGesture\(idx\) \{.*?\n  \}\n\n  function applyCoachMode",
        DRAW_GESTURE.rstrip() + "\n\n  function applyCoachMode",
        text,
        count=1,
        flags=re.S,
    )
    if n != 1:
        raise SystemExit(f"drawGesture replace failed: {n}")
    text = text2

    # Replace renderStep
    text2, n = re.subn(
        r"    function renderStep\(idx\) \{.*?\n    \}\n\n    function nextStep",
        RENDER_STEP.rstrip() + "\n\n    function nextStep",
        text,
        count=1,
        flags=re.S,
    )
    if n != 1:
        raise SystemExit(f"renderStep replace failed: {n}")
    text = text2

    # Soften hardcoded Chinese title on coach10 chrome (i18n-ish static EN-friendly short)
    text = text.replace(
        "<strong style=\"font-size:15px;\">✋ 316 救恩圖 × 10 步雙手軌跡</strong>",
        "<strong style=\"font-size:15px;\" id=\"hdrCoach10Title\">✋ John 3:16 · 10-step hands</strong>",
        1,
    )

    HTML.write_text(text, encoding="utf-8")
    print(f"Patched {HTML}")


if __name__ == "__main__":
    main()
