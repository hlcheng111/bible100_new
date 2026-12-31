(function () {
  var st = document.body && document.body.getAttribute("data-ph-status");
  if (st !== "skeleton") return;
  if (document.getElementById("phSkelBanner")) return;
  var el = document.createElement("div");
  el.id = "phSkelBanner";
  el.setAttribute("role", "status");
  el.style.cssText =
    "margin:0 0 12px;padding:10px 12px;border-radius:10px;background:#fff7ed;border:1px solid #fed7aa;color:#9a3412;font-size:13px;line-height:1.5;";
  el.innerHTML =
    "<strong>骨架頁 · 待寫</strong>：這不是完整課文，也不是教會定論。請先走「一詩多學」12 Unit，或回總地圖。";
  var wrap = document.querySelector(".wrap") || document.body;
  wrap.insertBefore(el, wrap.firstChild);
})();

/* 科目頁「本頁六段」：總站 iframe／已有站內側欄／窄螢幕時，收成頁首細條（不佔左右空間、不夾在內容中間） */
(function () {
  var rail = document.querySelector(".rail");
  if (!rail) return;
  var doc = document.documentElement;
  var narrow = window.matchMedia ? window.matchMedia("(max-width: 860px)") : null;

  function inFrame() {
    try { return !!(window.parent && window.parent !== window); } catch (e) { return true; }
  }

  var style = document.createElement("style");
  style.textContent =
    "html.ph-rail-bar .layout{grid-template-columns:minmax(0,1fr);gap:12px;}" +
    "html.ph-rail-bar .rail{position:sticky;top:var(--ph-rail-top,0px);z-index:60;display:flex;flex-direction:row;flex-wrap:nowrap;align-items:center;gap:6px;overflow-x:auto;padding:6px 8px;border-radius:12px;box-shadow:0 3px 10px rgba(15,23,42,.12);-webkit-overflow-scrolling:touch;}" +
    "html.ph-rail-bar .rail h2,html.ph-rail-bar .rail .progress,html.ph-rail-bar .rail small{display:none;}" +
    "html.ph-rail-bar .rail a{flex:none;white-space:nowrap;padding:4px 10px 4px 6px;font-size:13px;}" +
    "html.ph-rail-bar{scroll-padding-top:calc(var(--ph-rail-top,0px) + 64px);}";
  document.head.appendChild(style);

  function stickyTop() {
    var h = 0;
    var bars = document.querySelectorAll(".ph-bar,.ph-hub-chrome");
    for (var i = 0; i < bars.length; i++) {
      var cs = window.getComputedStyle(bars[i]);
      if (cs.position === "sticky" || cs.position === "fixed") h += bars[i].offsetHeight || 0;
    }
    return h;
  }

  function apply() {
    var bar = inFrame() || document.body.classList.contains("ph-with-side") || (narrow && narrow.matches);
    doc.classList.toggle("ph-rail-bar", !!bar);
    doc.style.setProperty("--ph-rail-top", stickyTop() + "px");
  }

  apply();
  document.addEventListener("DOMContentLoaded", apply);
  window.addEventListener("load", apply);
  window.addEventListener("resize", apply);
  if (narrow && narrow.addEventListener) narrow.addEventListener("change", apply);
})();
