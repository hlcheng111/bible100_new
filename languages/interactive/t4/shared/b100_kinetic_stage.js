/**
 * B100KineticStage — Bible100 gesture stage (View A · half-body · real hands)
 * Spec: docs/ACTION_NOTATION_AND_PROMPT_SPEC.md
 * Offline file:// · no deps · window.B100KineticStage
 */
(function (g) {
  "use strict";

  var CELLS = {
    TL: [0.18, 0.22], TC: [0.5, 0.2], TR: [0.82, 0.22],
    ML: [0.2, 0.48], MC: [0.5, 0.48], MR: [0.8, 0.48],
    BL: [0.22, 0.78], BC: [0.5, 0.78], BR: [0.78, 0.78]
  };

  function esc(s) {
    return String(s == null ? "" : s)
      .replace(/&/g, "&amp;").replace(/</g, "&lt;")
      .replace(/>/g, "&gt;").replace(/"/g, "&quot;");
  }

  function pick(obj, lang) {
    if (!obj) return "";
    if (typeof obj === "string") return obj;
    return obj[lang] || obj.en || obj["zh-Hant"] || "";
  }

  function cellXY(cell, w, h, fallback) {
    var p = CELLS[cell];
    if (!p) return fallback || { x: w * 0.5, y: h * 0.45 };
    return { x: w * p[0], y: h * p[1] };
  }

  function resolvePos(hand, w, h, side) {
    if (!hand) hand = {};
    if (typeof hand.x === "number" && typeof hand.y === "number") {
      return { x: hand.x, y: hand.y };
    }
    var fb = side === "L" ? { x: w * 0.28, y: h * 0.36 } : { x: w * 0.72, y: h * 0.36 };
    return cellXY(hand.cell, w, h, fb);
  }

  function torsoHalf(w, h) {
    var cx = w * 0.5, top = h * 0.12, mid = h * 0.42, waist = h * 0.72;
    return [
      '<g class="b100k-torso" opacity="0.55" fill="none" stroke="#94a3b8" stroke-width="2">',
      '<ellipse cx="' + cx + '" cy="' + (top + 14) + '" rx="18" ry="20" fill="#e2e8f0"/>',
      '<line x1="' + cx + '" y1="' + (top + 34) + '" x2="' + cx + '" y2="' + (mid - 4) + '"/>',
      '<path d="M' + (cx - 42) + ' ' + (mid - 2) + ' Q' + cx + ' ' + (mid - 18) + ' ' + (cx + 42) + ' ' + (mid - 2) + '"/>',
      '<line x1="' + (cx - 28) + '" y1="' + waist + '" x2="' + (cx + 28) + '" y2="' + waist + '" stroke-dasharray="4 3"/>',
      '<text x="' + (w * 0.06) + '" y="' + (mid - 8) + '" fill="#94a3b8" font-size="9" font-weight="700">↑</text>',
      '<text x="' + (w * 0.06) + '" y="' + (waist + 4) + '" fill="#94a3b8" font-size="9" font-weight="700">↓</text>',
      "</g>"
    ].join("");
  }

  function torsoFullStub(w, h) {
    return torsoHalf(w, h) +
      '<g opacity="0.35" stroke="#94a3b8" fill="none" stroke-width="2">' +
      '<line x1="' + (w * 0.45) + '" y1="' + (h * 0.72) + '" x2="' + (w * 0.42) + '" y2="' + (h * 0.92) + '"/>' +
      '<line x1="' + (w * 0.55) + '" y1="' + (h * 0.72) + '" x2="' + (w * 0.58) + '" y2="' + (h * 0.92) + '"/>' +
      "</g>";
  }

  /** Palm + forearm facing viewer (View A). side L|R */
  function handGroup(side, x, y, shape, op, label, showLabel, color, stroke) {
    var mirror = side === "R" ? -1 : 1;
    var arm = '<path d="M0 8 L0 36" stroke="' + stroke + '" stroke-width="7" stroke-linecap="round"/>';
    var palm =
      '<ellipse cx="0" cy="-2" rx="14" ry="16" fill="' + color + '" stroke="' + stroke + '" stroke-width="2"/>' +
      '<path d="M-10 -6 Q-14 -18 -6 -20" fill="' + color + '" stroke="' + stroke + '" stroke-width="1.5"/>' +
      '<path d="M-3 -10 Q-2 -24 2 -24" fill="' + color + '" stroke="' + stroke + '" stroke-width="1.5"/>' +
      '<path d="M4 -8 Q8 -22 10 -18" fill="' + color + '" stroke="' + stroke + '" stroke-width="1.5"/>' +
      '<path d="M9 -2 Q16 -12 14 -6" fill="' + color + '" stroke="' + stroke + '" stroke-width="1.5"/>';
    var extra = "";
    if (shape === "hold_sin") {
      extra =
        '<g transform="translate(0,22)">' +
        '<line x1="0" y1="-6" x2="0" y2="2" stroke="#dc2626" stroke-width="2"/>' +
        '<rect x="-16" y="2" width="32" height="18" rx="3" fill="#7f1d1d" stroke="#fca5a5"/>' +
        (showLabel && label
          ? '<text x="0" y="15" text-anchor="middle" fill="#fff" font-size="8" font-weight="800">' + esc(label) + "</text>"
          : "") +
        "</g>";
    } else if (shape === "pray") {
      palm =
        '<ellipse cx="-5" cy="-2" rx="11" ry="15" fill="' + color + '" stroke="' + stroke + '" stroke-width="2"/>' +
        '<ellipse cx="5" cy="-2" rx="11" ry="15" fill="' + color + '" stroke="' + stroke + '" stroke-width="2" opacity="0.95"/>';
    } else if (shape === "point") {
      palm += '<path d="M2 -22 L2 -34" stroke="' + stroke + '" stroke-width="3" stroke-linecap="round"/>';
    } else if (shape === "cross") {
      arm = '<path d="M0 0 L' + (36 * mirror) + ' 4" stroke="' + stroke + '" stroke-width="7" stroke-linecap="round"/>';
    } else if (shape === "rise" || shape === "join") {
      arm = '<path d="M0 10 L0 28" stroke="' + stroke + '" stroke-width="7" stroke-linecap="round"/>';
    }
    var lab = "";
    if (showLabel && label && shape !== "hold_sin") {
      lab = '<text x="0" y="48" text-anchor="middle" fill="' + color + '" font-size="10" font-weight="800">' + esc(label) + "</text>";
    }
    return (
      '<g class="b100k-hand b100k-' + side + '" transform="translate(' + x + "," + y + ') scale(' + mirror + ",1)" +
      '" opacity="' + (op == null ? 1 : op) + '">' + arm + palm + extra + lab + "</g>"
    );
  }

  function crossProp(cx, cy) {
    return (
      '<g class="b100k-cross" opacity="0.95">' +
      '<circle cx="' + cx + '" cy="' + cy + '" r="36" fill="#fde047" opacity="0.35"/>' +
      '<rect x="' + (cx - 7) + '" y="' + (cy - 40) + '" width="14" height="80" rx="3" fill="#dc2626"/>' +
      '<rect x="' + (cx - 28) + '" y="' + (cy - 8) + '" width="56" height="14" rx="3" fill="#dc2626"/>' +
      "</g>"
    );
  }

  function eternalBadge(x, y, label, show) {
    if (!show) return "";
    var t = show && label ? esc(label) : "∞";
    return (
      '<g class="b100k-eternal">' +
      '<rect x="' + (x - 28) + '" y="' + (y - 14) + '" width="56" height="28" rx="14" fill="#059669" stroke="#fbbf24" stroke-width="2"/>' +
      '<text x="' + x + '" y="' + (y + 4) + '" text-anchor="middle" fill="#fff" font-size="10" font-weight="800">' + t + "</text>" +
      "</g>"
    );
  }

  function arrowFlow(type, w, h, L, R) {
    var parts = [];
    if (type === "flow_r") {
      parts.push(
        '<path d="M' + (L.x + 20) + " " + L.y + " L" + (R.x - 20) + " " + R.y +
        '" stroke="#3b82f6" stroke-width="2.5" stroke-dasharray="5 4" fill="none"/>' +
        '<polygon points="' + (R.x - 18) + "," + (R.y - 5) + " " + (R.x - 8) + "," + R.y + " " +
        (R.x - 18) + "," + (R.y + 5) + '" fill="#3b82f6"/>'
      );
    } else if (type === "drop") {
      parts.push(
        '<path d="M' + R.x + " " + (R.y - 40) + " L" + R.x + " " + (R.y - 8) +
        '" stroke="#dc2626" stroke-width="3" stroke-dasharray="4 3"/>' +
        '<polygon points="' + R.x + "," + (R.y - 4) + " " + (R.x - 6) + "," + (R.y - 14) + " " +
        (R.x + 6) + "," + (R.y - 14) + '" fill="#dc2626"/>'
      );
    } else if (type === "bounce_fail") {
      var xs = [w * 0.28, w * 0.5, w * 0.72];
      var baseY = h * 0.82;
      xs.forEach(function (x) {
        parts.push(
          '<path d="M' + x + " " + baseY + " L" + x + " " + (baseY - 36) +
          '" stroke="#ea580c" stroke-width="2.5" stroke-dasharray="4 3"/>' +
          '<polygon points="' + x + "," + (baseY - 40) + " " + (x - 5) + "," + (baseY - 30) + " " +
          (x + 5) + "," + (baseY - 30) + '" fill="#ea580c"/>' +
          '<path d="M' + (x - 8) + " " + (baseY - 44) + " L" + (x + 8) + " " + (baseY - 28) +
          '" stroke="#b91c1c" stroke-width="2"/>' +
          '<path d="M' + (x + 8) + " " + (baseY - 44) + " L" + (x - 8) + " " + (baseY - 28) +
          '" stroke="#b91c1c" stroke-width="2"/>'
        );
      });
    } else if (type === "arc_down") {
      parts.push(
        '<path d="M' + L.x + " " + L.y + " Q" + ((L.x + R.x) / 2) + " " + (Math.max(L.y, R.y) + 40) +
        " " + R.x + " " + R.y + '" stroke="#d97706" stroke-width="2.5" fill="none" stroke-dasharray="5 4"/>'
      );
    } else if (type === "toss") {
      parts.push(
        '<path d="M' + L.x + " " + (L.y + 10) + " Q" + (L.x + 30) + " " + (L.y - 30) +
        " " + (L.x + 70) + " " + (L.y - 10) + '" stroke="#ea580c" stroke-width="2.5" fill="none" stroke-dasharray="4 3"/>' +
        '<polygon points="' + (L.x + 72) + "," + (L.y - 10) + " " + (L.x + 62) + "," + (L.y - 16) + " " +
        (L.x + 64) + "," + (L.y - 4) + '" fill="#ea580c"/>'
      );
    } else if (type === "rise") {
      var mx = (L.x + R.x) / 2;
      parts.push(
        '<path d="M' + mx + " " + (Math.max(L.y, R.y) + 20) + " L" + mx + " " + (Math.min(L.y, R.y) - 8) +
        '" stroke="#059669" stroke-width="3"/>' +
        '<polygon points="' + mx + "," + (Math.min(L.y, R.y) - 14) + " " + (mx - 6) + "," +
        (Math.min(L.y, R.y) - 4) + " " + (mx + 6) + "," + (Math.min(L.y, R.y) - 4) + '" fill="#059669"/>'
      );
    }
    return parts.join("");
  }

  function zones(w, h, showZoneText, lang) {
    var topLab = { "zh-Hant": "", en: "", vi: "", id: "" };
    // Zone band labels omitted by default to protect foreign CJK gate; bands stay color-only.
    return (
      '<rect x="4" y="4" width="' + (w - 8) + '" height="' + (h * 0.34) + '" rx="12" fill="#dbeafe" opacity="0.55"/>' +
      '<rect x="4" y="' + (h * 0.36) + '" width="' + (w - 8) + '" height="' + (h * 0.22) +
      '" rx="10" fill="#fee2e2" opacity="0.35"/>' +
      '<rect x="4" y="' + (h * 0.6) + '" width="' + (w - 8) + '" height="' + (h * 0.36) +
      '" rx="12" fill="#fee2e2" opacity="0.45"/>'
    );
  }

  /**
   * @param {SVGElement} svgEl
   * @param {object} stepSpec
   * @param {object} opts { lang, showLabels, bridge, counter }
   */
  function render(svgEl, stepSpec, opts) {
    if (!svgEl) return;
    opts = opts || {};
    var lang = opts.lang || "zh-Hant";
    var showLabels = opts.showLabels !== false && !!opts.showLabels;
    // Default: show labels only for zh-Hant unless explicitly forced
    if (opts.showLabels == null) showLabels = lang === "zh-Hant";
    var spec = stepSpec || {};
    var vb = (svgEl.getAttribute("viewBox") || "0 0 320 200").split(/\s+/).map(Number);
    var w = vb[2] || 320, h = vb[3] || 200;
    var mode = (spec.mode || "half").toLowerCase();
    var L = resolvePos(spec.left, w, h, "L");
    var R = resolvePos(spec.right, w, h, "R");
    var lShape = (spec.left && spec.left.shape) || "open";
    var rShape = (spec.right && spec.right.shape) || "open";
    var lOp = spec.left && spec.left.dim ? 0.35 : 1;
    var rOp = spec.right && spec.right.dim ? 0.35 : 1;
    var labels = spec.labels || {};
    var lLab = pick(labels.left, lang);
    var rLab = pick(labels.right, lang);
    var sinLab = pick(labels.sin || labels.sinBook, lang);
    var etLab = pick(labels.eternal, lang);
    if (rShape === "hold_sin" && !sinLab) sinLab = showLabels ? pick({ "zh-Hant": "罪", en: "Sin", vi: "Tội", id: "Dosa" }, lang) : "";

    var html = [];
    html.push(zones(w, h, false, lang));
    html.push(mode === "full" ? torsoFullStub(w, h) : torsoHalf(w, h));

    var flows = spec.flows || [];
    flows.forEach(function (f) {
      var t = typeof f === "string" ? f : f.type;
      html.push(arrowFlow(t, w, h, L, R));
    });

    var props = spec.props || {};
    if (props.cross || lShape === "cross" || rShape === "cross") {
      html.push(crossProp(w * 0.5, h * 0.48));
    }
    if (props.eternal) {
      html.push(eternalBadge(w * 0.86, h * 0.18, etLab || (showLabels ? "∞" : "∞"), true));
    }

    html.push(handGroup("L", L.x, L.y, lShape, lOp, lLab, showLabels, "#1d4ed8", "#fbbf24"));
    html.push(handGroup("R", R.x, R.y, rShape, rOp, rShape === "hold_sin" ? sinLab : rLab, showLabels, "#0d9488", "#99f6e4"));

    var counter = opts.counter || spec.counter || "";
    if (counter) {
      html.push(
        '<text x="' + (w / 2) + '" y="22" text-anchor="middle" fill="#0f172a" font-size="13" font-weight="800">' +
        esc(counter) + "</text>"
      );
    }

    svgEl.innerHTML = html.join("");
  }

  /** Map legacy pack gesture (left/right x,y + sin/cross/arrow) → kinetic stepSpec */
  function fromLegacyGesture(g, idx, total) {
    g = g || {};
    var left = g.left || {};
    var right = g.right || {};
    var shapeL = "open";
    var shapeR = "open";
    var flows = [];
    if (g.cross) {
      shapeL = "cross";
      shapeR = "cross";
    }
    if (g.sin) shapeR = "hold_sin";
    if (g.arrow) flows.push("flow_r");
    if (right.y && left.y && right.y - left.y > 40) flows.push("drop");
    return {
      mode: "half",
      left: { x: left.x, y: left.y, shape: shapeL, dim: !!left.dim },
      right: { x: right.x, y: right.y, shape: shapeR, dim: !!right.dim },
      flows: flows,
      props: { cross: !!g.cross, sinBook: !!g.sin, eternal: false },
      labels: {
        left: { "zh-Hant": "神", en: "God", vi: "Chúa", id: "Allah" },
        right: { "zh-Hant": "人", en: "Human", vi: "Người", id: "Manusia" },
        sin: { "zh-Hant": "罪", en: "Sin", vi: "Tội", id: "Dosa" }
      },
      counter: total ? String(idx + 1) + " / " + total : ""
    };
  }

  g.B100KineticStage = {
    version: "1.0.0",
    CELLS: CELLS,
    render: render,
    fromLegacyGesture: fromLegacyGesture,
    pick: pick
  };
})(typeof window !== "undefined" ? window : globalThis);
