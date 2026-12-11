# -*- coding: utf-8 -*-
"""Extract Plan-B 316 stage from mockups/b100_316_stage_demo.html → shared JS/CSS."""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEMO = ROOT / "mockups/b100_316_stage_demo.html"
CSS_OUT = ROOT / "languages/interactive/t4/shared/b100_316_stage.css"
JS_OUT = ROOT / "languages/interactive/t4/shared/b100_316_stage.js"

# Control/caption IDs remapped so they never collide with lesson chrome (#btnNext etc.)
ID_REMAP = {
    "lblStepBadge": "b316_lblStepBadge",
    "lblCueBadge": "b316_lblCueBadge",
    "btnReplay": "b316_btnReplay",
    "btnPlay": "b316_btnPlay",
    "btnPrev": "b316_btnPrev",
    "btnNext": "b316_btnNext",
    "stepPills": "b316_stepPills",
    "stepTitle": "b316_stepTitle",
    "stepDesc": "b316_stepDesc",
    "cueTitle": "b316_cueTitle",
    "cueDesc": "b316_cueDesc",
}


def main() -> None:
    raw = DEMO.read_text(encoding="utf-8")
    css_m = re.search(r"<style>(.*?)</style>", raw, re.S)
    svg_m = re.search(
        r'(<svg id="salvationSvg".*?</svg>)',
        raw,
        re.S,
    )
    script_m = re.search(r"<script>\s*\(function \(\) \{(.*?)\}\)\(\);\s*</script>", raw, re.S)
    if not css_m or not svg_m or not script_m:
        raise SystemExit("parse demo failed")

    css = css_m.group(1)
    css = css.replace("svg#salvationSvg", ".b100-316-root svg#salvationSvg")
    css = css.replace(".stage-card", ".b100-316-root .stage-card")
    css = css.replace(".controls-row", ".b100-316-root .controls-row")
    css = css.replace(".step-pills", ".b100-316-root .step-pills")
    css = css.replace(".step-pill", ".b100-316-root .step-pill")
    css = css.replace(".svg-frame", ".b100-316-root .svg-frame")
    css = css.replace(".caption-grid", ".b100-316-root .caption-grid")
    css = css.replace(".info-box", ".b100-316-root .info-box")
    css = css.replace(".info-label", ".b100-316-root .info-label")
    css = css.replace(".info-title", ".b100-316-root .info-title")
    css = css.replace(".info-desc", ".b100-316-root .info-desc")
    css = css.replace(".btn ", ".b100-316-root .btn ")
    css = css.replace(".btn:", ".b100-316-root .btn:")
    css = css.replace(".btn.", ".b100-316-root .btn.")
    drop_blocks = [
        r"html\s*\{[^}]*\}",
        r"body\s*\{[^}]*\}",
        r"\*\s*\{[^}]*\}",
        r"\.wrap\s*\{[^}]*\}",
        r"\.topbar[^{]*\{[^}]*\}",
        r"\.topbar h1\s*\{[^}]*\}",
        r"\.topbar-sub\s*\{[^}]*\}",
        r"\.lang-group\s*\{[^}]*\}",
        r"@media \(max-width: 720px\)\s*\{[^}]*body[^}]*\}[^}]*\}",
    ]
    for pat in drop_blocks:
        css = re.sub(pat, "", css, flags=re.S)

    css_header = (
        "/* B100 316 Salvation Stage (Plan B) — extracted from mockups/b100_316_stage_demo.html */\n"
        ".b100-316-root { margin: 0; }\n"
        ".b100-316-root .stage-card { margin: 0; }\n"
    )
    CSS_OUT.write_text(css_header + css.strip() + "\n", encoding="utf-8")

    svg = svg_m.group(1)
    svg_js = svg.replace("\\", "\\\\").replace("`", "\\`").replace("${", "\\${")

    body = script_m.group(1)
    m_stop = re.search(
        r"function stopPlay\(\) \{\n"
        r"        if \(state\.timer\) \{\n"
        r"          clearInterval\(state\.timer\);\n"
        r"          state\.timer = null;\n"
        r"        \}\n"
        r"      \}",
        body,
    )
    if not m_stop:
        raise SystemExit("could not find complete stopPlay() to retain")
    body_core = body[: m_stop.end()]

    body_core = body_core.replace(
        'document.getElementById("pageTitle").textContent = ui.pageTitle;\n'
        '        document.getElementById("pageSub").textContent = ui.pageSub;',
        'var _pt = document.getElementById("pageTitle"); if (_pt) _pt.textContent = ui.pageTitle;\n'
        '        var _ps = document.getElementById("pageSub"); if (_ps) _ps.textContent = ui.pageSub;',
    )
    body_core = re.sub(
        r'\n\s*document\.querySelectorAll\("\.lang-group \.btn"\)\.forEach\(function \(b\) \{\s*'
        r'b\.classList\.toggle\("active", b\.getAttribute\("data-lang"\) === state\.lang\);\s*'
        r'\}\);',
        "",
        body_core,
    )

    for old, new in ID_REMAP.items():
        body_core = body_core.replace(f'getElementById("{old}")', f'getElementById("{new}")')

    # Null-safe play button + pills (prefixed)
    body_core = body_core.replace(
        'var pb = document.getElementById("b316_btnPlay");\n'
        '        pb.textContent = state.timer ? ui.btnStop : ui.btnPlay;\n'
        '        pb.classList.toggle("running", !!state.timer);',
        'var pb = document.getElementById("b316_btnPlay");\n'
        '        if (pb) {\n'
        '          pb.textContent = state.timer ? ui.btnStop : ui.btnPlay;\n'
        '          pb.classList.toggle("running", !!state.timer);\n'
        '        }',
    )
    body_core = body_core.replace(
        'var pills = document.getElementById("b316_stepPills");\n'
        '        pills.innerHTML = ui.steps.map(function (st, idx) {\n'
        '          return \'<button type="button" class="step-pill\' + (idx === state.step ? " active" : "") + \'" data-step="\' + idx + \'">\' + st.pill + "</button>";\n'
        '        }).join("");',
        'var pills = document.getElementById("b316_stepPills");\n'
        '        if (pills) {\n'
        '          pills.innerHTML = ui.steps.map(function (st, idx) {\n'
        '            return \'<button type="button" class="step-pill\' + (idx === state.step ? " active" : "") + \'" data-step="\' + idx + \'">\' + st.pill + "</button>";\n'
        '          }).join("");\n'
        '        }',
    )

    js = f'''/* B100 316 Salvation Stage (Plan B) — shared module
 * Source mockup: mockups/b100_316_stage_demo.html
 * API: window.B100_316_Stage.mount(hostEl, opts) → {{ setLang, goToStep, goToProcess, ... }}
 */
(function (g) {{
  "use strict";

  var SVG_MARKUP = `{svg_js}`;

{body_core}

  var _bootDone = false;

  function mount(host, opts) {{
    opts = opts || {{}};
    if (!host) throw new Error("B100_316_Stage.mount: host required");
    host.classList.add("b100-316-root");
    host.innerHTML =
      '<section class="stage-card" id="b316_stageCard">' +
      '<div class="controls-row">' +
      '<div class="step-pills" id="b316_stepPills" role="group" aria-label="Steps"></div>' +
      '<div style="display:flex;gap:6px;align-items:center;flex-wrap:wrap;">' +
      '<button type="button" class="btn" id="b316_btnPrev">◀</button>' +
      '<button type="button" class="btn" id="b316_btnReplay">↻</button>' +
      '<button type="button" class="btn play" id="b316_btnPlay">▶</button>' +
      '<button type="button" class="btn" id="b316_btnNext">▶</button>' +
      "</div></div>" +
      '<div class="svg-frame">' + SVG_MARKUP + "</div>" +
      '<div class="caption-grid">' +
      '<div class="info-box"><div class="info-label" id="b316_lblStepBadge"></div>' +
      '<h2 class="info-title" id="b316_stepTitle"></h2><p class="info-desc" id="b316_stepDesc"></p></div>' +
      '<div class="info-box cue"><div class="info-label" id="b316_lblCueBadge"></div>' +
      '<h2 class="info-title" id="b316_cueTitle"></h2><p class="info-desc" id="b316_cueDesc"></p></div>' +
      "</div></section>";

    if (opts.lang) state.lang = opts.lang;
    if (typeof opts.step === "number") state.step = opts.step;

    if (!_bootDone) {{
      document.getElementById("b316_stepPills").addEventListener("click", function (e) {{
        var btn = e.target.closest(".step-pill");
        if (!btn) return;
        stopPlay();
        state.step = Number(btn.getAttribute("data-step"));
        render();
      }});
      document.getElementById("b316_btnPrev").addEventListener("click", function () {{
        stopPlay();
        state.step = (state.step + 8) % 9;
        render();
      }});
      document.getElementById("b316_btnNext").addEventListener("click", function () {{
        stopPlay();
        state.step = (state.step + 1) % 9;
        render();
      }});
      document.getElementById("b316_btnReplay").addEventListener("click", function () {{
        resetAnimations();
        applyStepAnimations(state.step);
      }});
      document.getElementById("b316_btnPlay").addEventListener("click", function () {{
        if (state.timer) {{
          stopPlay();
          render();
          return;
        }}
        if (state.step === 0) state.step = 1;
        render();
        state.timer = setInterval(function () {{
          state.step = state.step >= 8 ? 1 : state.step + 1;
          render();
        }}, 2800);
        render();
      }});
      _bootDone = true;
    }}

    var _baseRender = render;
    render = function () {{
      _baseRender();
      if (typeof opts.onStep === "function") opts.onStep(state.step, state.lang);
    }};

    render();
    return {{
      setLang: function (lang) {{ state.lang = lang || "zh-Hant"; render(); }},
      goToStep: function (n) {{
        stopPlay();
        state.step = Math.max(0, Math.min(8, Number(n) || 0));
        render();
      }},
      goToProcess: function (pi) {{
        var map = [1, 1, 1, 2, 5, 8];
        this.goToStep(map[pi] != null ? map[pi] : 0);
      }},
      getStep: function () {{ return state.step; }},
      getLang: function () {{ return state.lang; }},
      replay: function () {{ resetAnimations(); applyStepAnimations(state.step); }},
      stop: stopPlay
    }};
  }}

  g.B100_316_Stage = {{ version: "1.0.0-planB", mount: mount, I18N: I18N }};
}})(typeof window !== "undefined" ? window : globalThis);
'''
    JS_OUT.write_text(js, encoding="utf-8")
    print("Wrote", CSS_OUT, "bytes", CSS_OUT.stat().st_size)
    print("Wrote", JS_OUT, "bytes", JS_OUT.stat().st_size)


if __name__ == "__main__":
    main()
