/**
 * 階段 3.4 · 場景詩單（詩班／小組／靈修包）
 * 鍵：worship_scene_set_v1 · worship_devotion_notes_v1
 * 契約：church_ministry/docs/WORSHIP_SCENE_SHELLS_V1.md
 */
(function (win) {
  "use strict";

  var SCENE_KEY = "worship_scene_set_v1";
  var NOTES_KEY = "worship_devotion_notes_v1";
  var KINDS = ["rehearsal", "smallgroup", "personal_pack"];
  var TEMPLATES = [
    { id: "", zh: "（無模板）" },
    { id: "repentance", zh: "悔改", theme: "repentance" },
    { id: "comfort", zh: "安慰", theme: "comfort" },
    { id: "sending", zh: "差遣", theme: "sending" },
    { id: "wedding", zh: "婚禮", theme: "church" },
    { id: "funeral", zh: "喪禮", theme: "comfort" },
    { id: "confirmation", zh: "堅信禮", theme: "lordship" }
  ];

  function readJson(key, fb) {
    try {
      var raw = localStorage.getItem(key);
      return raw ? JSON.parse(raw) : fb;
    } catch (e) {
      return fb;
    }
  }

  function writeScenes(list) {
    localStorage.setItem(SCENE_KEY, JSON.stringify(list));
  }

  function normalizeSong(raw, idx) {
    var s = raw || {};
    return {
      hymn_id: String(s.hymn_id || s.hymnId || "").trim(),
      title_cache: String(s.title_cache || s.title || s.name || "").trim(),
      slot: String(s.slot || "其他").trim() || "其他",
      sort: typeof s.sort === "number" ? s.sort : idx || 0,
      note: String(s.note || "").trim()
    };
  }

  function normalizeScene(raw) {
    var s = raw || {};
    if (!s.id) return null;
    var kind = KINDS.indexOf(s.kind) >= 0 ? s.kind : "rehearsal";
    var songs = (Array.isArray(s.songs) ? s.songs : []).map(normalizeSong);
    songs.sort(function (a, b) {
      return (a.sort || 0) - (b.sort || 0);
    });
    songs.forEach(function (x, i) {
      x.sort = i;
    });
    return {
      id: String(s.id),
      kind: kind,
      title: String(s.title || "").trim(),
      date: String(s.date || "").trim(),
      theme_term_id: String(s.theme_term_id || "").trim(),
      season: String(s.season || "").trim(),
      liturgy_template: String(s.liturgy_template || "").trim(),
      plan_id: String(s.plan_id || "").trim(),
      songs: songs,
      notes: String(s.notes || "").trim(),
      updatedAt: s.updatedAt || ""
    };
  }

  function listScenes(kind) {
    var list = readJson(SCENE_KEY, []);
    if (!Array.isArray(list)) list = [];
    list = list.map(normalizeScene).filter(Boolean);
    if (kind) {
      list = list.filter(function (s) {
        return s.kind === kind;
      });
    }
    return list;
  }

  function getScene(id) {
    return (
      listScenes().filter(function (s) {
        return String(s.id) === String(id);
      })[0] || null
    );
  }

  function saveScene(scene) {
    scene = normalizeScene(scene);
    if (!scene) return null;
    scene.updatedAt = new Date().toISOString();
    var list = listScenes();
    var idx = -1;
    list.forEach(function (s, i) {
      if (String(s.id) === String(scene.id)) idx = i;
    });
    if (idx >= 0) list[idx] = scene;
    else list.unshift(scene);
    writeScenes(list.slice(0, 60));
    return scene;
  }

  function deleteScene(id) {
    writeScenes(
      listScenes().filter(function (s) {
        return String(s.id) !== String(id);
      })
    );
  }

  function createScene(kind, extras) {
    extras = extras || {};
    var scene = normalizeScene({
      id: "scene-" + Date.now(),
      kind: kind || "rehearsal",
      title: extras.title || "",
      date: extras.date || new Date().toISOString().slice(0, 10),
      theme_term_id: extras.theme_term_id || "",
      season: extras.season || "",
      liturgy_template: extras.liturgy_template || "",
      plan_id: extras.plan_id || "",
      songs: [],
      notes: extras.notes || ""
    });
    return saveScene(scene);
  }

  function exportPlain(scene) {
    scene = normalizeScene(scene);
    if (!scene) return "";
    var lines = [
      "【場景詩單 · " + scene.kind + "】",
      "標題：" + (scene.title || "—"),
      "日期：" + (scene.date || "—"),
      "主題 term：" + (scene.theme_term_id || "—"),
      "節期：" + (scene.season || "—"),
      "模板：" + (scene.liturgy_template || "—"),
      "scene_id：" + scene.id,
      "",
      "— 詩歌 —"
    ];
    (scene.songs || []).forEach(function (s, i) {
      lines.push(
        i +
          1 +
          ". [" +
          (s.slot || "其他") +
          "] " +
          (s.title_cache || s.hymn_id || "—") +
          (s.hymn_id ? " (" + s.hymn_id + ")" : " （待補 ID）") +
          (s.note ? "｜" + s.note : "")
      );
    });
    if (scene.notes) {
      lines.push("", "— 備註 —", scene.notes);
    }
    return lines.join("\n");
  }

  /** 匯入目前主日詩單（人確認後呼叫）；只追加有 hymn_id 的列 */
  function importFromActiveSundayPlan(scene) {
    var P = win.WorshipSundayPlan;
    if (!P || !scene) return { ok: false, reason: "no_api" };
    var plan = P.getActivePlan();
    if (!plan) return { ok: false, reason: "no_plan" };
    scene = normalizeScene(scene);
    var existing = {};
    (scene.songs || []).forEach(function (s) {
      if (s.hymn_id) existing[s.hymn_id] = true;
    });
    var added = 0;
    (plan.songs || []).forEach(function (s) {
      if (!s || !s.hymn_id || existing[s.hymn_id]) return;
      scene.songs.push(
        normalizeSong(
          {
            hymn_id: s.hymn_id,
            title_cache: s.title_cache || s.title || "",
            slot: s.slot || "其他",
            note: "自主日 plan " + plan.id
          },
          scene.songs.length
        )
      );
      existing[s.hymn_id] = true;
      added += 1;
    });
    scene.plan_id = plan.id;
    saveScene(scene);
    return { ok: true, added: added, plan_id: plan.id };
  }

  /** 把場景 hymn_id 追加進目前主日詩單 */
  function pushToActiveSundayPlan(scene) {
    var P = win.WorshipSundayPlan;
    if (!P || !scene) return { ok: false, reason: "no_api" };
    var plan = P.getActivePlan();
    if (!plan) return { ok: false, reason: "no_plan" };
    scene = normalizeScene(scene);
    plan.songs = plan.songs || [];
    var existing = {};
    plan.songs.forEach(function (s) {
      if (s.hymn_id) existing[s.hymn_id] = true;
    });
    var added = 0;
    (scene.songs || []).forEach(function (s) {
      if (!s.hymn_id || existing[s.hymn_id]) return;
      plan.songs.push(
        P.normalizeSong(
          {
            hymn_id: s.hymn_id,
            title_cache: s.title_cache,
            slot: s.slot || "其他",
            note: s.note || "自場景 " + scene.id,
            status: "draft"
          },
          plan.songs.length
        )
      );
      existing[s.hymn_id] = true;
      added += 1;
    });
    P.savePlan(plan);
    return { ok: true, added: added, plan_id: plan.id };
  }

  function readNotes() {
    var data = readJson(NOTES_KEY, { version: 1, notes: {} });
    if (!data.notes) data.notes = {};
    data.version = 1;
    return data;
  }

  function getNote(hymnId) {
    var n = readNotes().notes[String(hymnId || "")];
    return n && n.text ? String(n.text) : "";
  }

  function setNote(hymnId, text) {
    hymnId = String(hymnId || "").trim();
    if (!hymnId) return;
    var data = readNotes();
    data.notes[hymnId] = {
      text: String(text || ""),
      updatedAt: new Date().toISOString()
    };
    localStorage.setItem(NOTES_KEY, JSON.stringify(data));
  }

  win.WorshipSceneSets = {
    SCENE_KEY: SCENE_KEY,
    NOTES_KEY: NOTES_KEY,
    KINDS: KINDS,
    TEMPLATES: TEMPLATES,
    listScenes: listScenes,
    getScene: getScene,
    saveScene: saveScene,
    deleteScene: deleteScene,
    createScene: createScene,
    normalizeScene: normalizeScene,
    normalizeSong: normalizeSong,
    exportPlain: exportPlain,
    importFromActiveSundayPlan: importFromActiveSundayPlan,
    pushToActiveSundayPlan: pushToActiveSundayPlan,
    getNote: getNote,
    setNote: setNote,
    readNotes: readNotes
  };
})(window);
