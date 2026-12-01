/**
 * Site Editor · IndexedDB（記住上次資料夾名／頁面；不永久鎖死 handle）
 */
(function (root, factory) {
  if (typeof module === 'object' && module.exports) {
    module.exports = factory();
  } else {
    root.SiteEditorIdb = factory();
  }
})(typeof globalThis !== 'undefined' ? globalThis : this, function () {
  'use strict';

  var DB_NAME = 'bible100_site_editor';
  var DB_VER = 1;
  var STORE = 'prefs';

  function openDb() {
    return new Promise(function (resolve, reject) {
      if (typeof indexedDB === 'undefined') {
        reject(new Error('無 IndexedDB'));
        return;
      }
      var req = indexedDB.open(DB_NAME, DB_VER);
      req.onupgradeneeded = function () {
        var db = req.result;
        if (!db.objectStoreNames.contains(STORE)) {
          db.createObjectStore(STORE);
        }
      };
      req.onsuccess = function () {
        resolve(req.result);
      };
      req.onerror = function () {
        reject(req.error || new Error('IDB open failed'));
      };
    });
  }

  function withStore(mode, fn) {
    return openDb().then(function (db) {
      return new Promise(function (resolve, reject) {
        var tx = db.transaction(STORE, mode);
        var st = tx.objectStore(STORE);
        Promise.resolve(fn(st))
          .then(function (v) {
            tx.oncomplete = function () {
              db.close();
              resolve(v);
            };
            tx.onerror = function () {
              db.close();
              reject(tx.error);
            };
          })
          .catch(function (e) {
            db.close();
            reject(e);
          });
      });
    });
  }

  function get(key) {
    return withStore('readonly', function (st) {
      return new Promise(function (resolve, reject) {
        var req = st.get(key);
        req.onsuccess = function () {
          resolve(req.result);
        };
        req.onerror = function () {
          reject(req.error);
        };
      });
    });
  }

  function set(key, value) {
    return withStore('readwrite', function (st) {
      return new Promise(function (resolve, reject) {
        var req = st.put(value, key);
        req.onsuccess = function () {
          resolve(true);
        };
        req.onerror = function () {
          reject(req.error);
        };
      });
    });
  }

  function clearAll() {
    return withStore('readwrite', function (st) {
      return new Promise(function (resolve, reject) {
        var req = st.clear();
        req.onsuccess = function () {
          resolve(true);
        };
        req.onerror = function () {
          reject(req.error);
        };
      });
    });
  }

  return {
    DB_NAME: DB_NAME,
    get: get,
    set: set,
    clearAll: clearAll
  };
});
