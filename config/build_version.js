/**
 * 全站靜態資源版本號 — 上云／發版後改此處一字串即可 bust 快取
 * （殼頁 URL 的 ?v= 也應對齊此值；見 index.html 開頭 boot）
 */
(function (global) {
  "use strict";
  global.BIBLE100_BUILD_VERSION = "20261208c8";
  /** iframe／導航用：保證 ?v= 在 #hash 之前 */
  global.bible100NavBust = function (url) {
    if (!url) return url;
    var v = global.BIBLE100_BUILD_VERSION || "dev";
    var hashIdx = String(url).indexOf("#");
    if (hashIdx >= 0) {
      var base = url.slice(0, hashIdx);
      var hash = url.slice(hashIdx);
      return (
        base +
        (base.indexOf("?") >= 0 ? "&" : "?") +
        "v=" +
        encodeURIComponent(v) +
        hash
      );
    }
    return url + (url.indexOf("?") >= 0 ? "&" : "?") + "v=" + encodeURIComponent(v);
  };
  global.bible100CacheBust = function (url) {
    if (!url || url.indexOf("javascript:") === 0 || url.indexOf("#") === 0) return url;
    return global.bible100NavBust(url);
  };
  global.bible100AppendQuery = function (url, params) {
    if (!url) return url;
    var parts = [];
    Object.keys(params || {}).forEach(function (k) {
      if (params[k] != null && params[k] !== "") {
        parts.push(encodeURIComponent(k) + "=" + encodeURIComponent(String(params[k])));
      }
    });
    if (!parts.length) return global.bible100CacheBust ? global.bible100CacheBust(url) : url;
    var hashIdx = String(url).indexOf("#");
    var base = hashIdx >= 0 ? url.slice(0, hashIdx) : url;
    var hash = hashIdx >= 0 ? url.slice(hashIdx) : "";
    var sep = base.indexOf("?") >= 0 ? "&" : "?";
    return base + sep + parts.join("&") + hash;
  };
})(typeof window !== "undefined" ? window : this);
