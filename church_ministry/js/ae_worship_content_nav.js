/**
 * 崇拜線：殼內連結只換右欄 contentFrame（對齊 index.html 規格）
 * 用法：連結加 data-b100-nav="content"；本腳本委派 click。
 * 獨立開檔（無 contentFrame）→ 不攔截，走預設導覽。
 */
(function () {
  function contentFrame() {
    try {
      if (!window.parent || window.parent === window) return null;
      return window.parent.document.getElementById("contentFrame");
    } catch (e) {
      return null;
    }
  }

  document.addEventListener(
    "click",
    function (ev) {
      var a = ev.target && ev.target.closest && ev.target.closest('a[data-b100-nav="content"]');
      if (!a) return;
      var href = a.getAttribute("href");
      if (!href || href.charAt(0) === "#") return;
      var cf = contentFrame();
      if (!cf) return;
      ev.preventDefault();
      try {
        cf.src = new URL(href, window.location.href).href;
      } catch (e2) {
        try {
          cf.setAttribute("src", href);
        } catch (e3) {}
      }
    },
    true
  );
})();
