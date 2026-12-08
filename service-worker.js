/**
 * Bible100 · Service Worker 停用器（20261208fix1）
 *
 * 舊版曾用 cache-first（bible100-v1）鎖住半年前的 index.html，
 * 手機／平板特別容易「永遠舊 UI」。此檔只負責：清快取 → 自我註銷。
 * 之後不再攔截任何網路請求。
 */
const KILL_TAG = "bible100-sw-kill-20261208b1";

self.addEventListener("install", function (e) {
  e.waitUntil(self.skipWaiting());
});

self.addEventListener("activate", function (e) {
  e.waitUntil(
    caches
      .keys()
      .then(function (keys) {
        return Promise.all(
          keys.map(function (k) {
            return caches.delete(k);
          })
        );
      })
      .then(function () {
        return self.registration.unregister();
      })
      .then(function () {
        return self.clients.claim();
      })
      .then(function () {
        return self.clients.matchAll({ type: "window" });
      })
      .then(function (clients) {
        clients.forEach(function (c) {
          try {
            c.postMessage({ type: "bible100-sw-killed", tag: KILL_TAG });
          } catch (err) {}
        });
      })
  );
});

/* 刻意不註冊 fetch：一律走網路，不再 cache-first */
