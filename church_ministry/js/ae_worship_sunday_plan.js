/**
 * W5 · 主日崇拜策劃 SSOT（worship_sunday_plan_v1）
 * Worship Set 契約：church_ministry/docs/WORSHIP_SET_CONTRACT_V1.md
 */
(function (win) {
  "use strict";

  var PLAN_KEY = "worship_sunday_plan_v1";
  var ACTIVE_KEY = "worship_sunday_plan_active_id";
  var PLAYLIST_LEGACY_KEY = "hymn_playlist_services";
  var PLAYLIST_MIGRATED_FLAG = "worship_sunday_plan_playlist_migrated_v1";
  var SLOT_OPTIONS = ["開場", "宣召", "敬拜", "回應", "差遣", "聖餐", "其他"];

  var _linkMap = null;
  var _hymnIndex = null;
  var _linkMapPromise = null;
  var _hymnIndexPromise = null;

  function readJson(key, fb) {
    try {
      var raw = localStorage.getItem(key);
      return raw ? JSON.parse(raw) : fb;
    } catch (e) {
      return fb;
    }
  }

  function writePlans(list) {
    localStorage.setItem(PLAN_KEY, JSON.stringify(list));
  }

  function hymnMgmtBaseFrom(pageHref) {
    try {
      var u = new URL(pageHref || win.location.href);
      var path = u.pathname.replace(/\\/g, "/");
      var idx = path.toLowerCase().indexOf("/church_ministry/");
      if (idx >= 0) {
        return u.origin + path.slice(0, idx) + "/hymn_management/";
      }
      idx = path.toLowerCase().indexOf("/hymn_management/");
      if (idx >= 0) {
        return u.origin + path.slice(0, idx) + "/hymn_management/";
      }
    } catch (e) {}
    return "../../hymn_management/";
  }

  function resolveHymnMgmtUrl(rel, pageHref) {
    if (!rel) return "";
    var base = hymnMgmtBaseFrom(pageHref);
    if (/^https?:\/\//i.test(rel)) return rel;
    return base + String(rel).replace(/^\//, "");
  }

  function displayTitle(song) {
    if (!song) return "—";
    return song.title_cache || song.title || song.hymn_id || "待補歌名";
  }

  function normalizeSong(raw, idx) {
    var s = raw || {};
    var hymnId = String(s.hymn_id || s.hymnId || "").trim();
    var titleCache = String(s.title_cache || s.title || s.name || "").trim();
    var slot = String(s.slot || "其他").trim() || "其他";
    if (SLOT_OPTIONS.indexOf(slot) < 0) slot = "其他";
    return {
      hymn_id: hymnId,
      title_cache: titleCache,
      title: titleCache,
      slot: slot,
      sort: typeof s.sort === "number" ? s.sort : idx || 0,
      note: String(s.note || "").trim(),
      status: s.status === "done" ? "done" : "draft"
    };
  }

  function normalizePlan(raw) {
    var plan = raw || {};
    if (!plan.id) return null;
    plan.date = plan.date || "";
    plan.liturgySeason = plan.liturgySeason || "";
    plan.theme = plan.theme || "";
    plan.owner = plan.owner || (plan.teams && plan.teams.worship_lead) || "";
    plan.status = plan.status || "draft";
    plan.pulpit = plan.pulpit || {};
    plan.teams = plan.teams || {};
    if (plan.owner && !plan.teams.worship_lead) plan.teams.worship_lead = plan.owner;
    plan.rehearsal = plan.rehearsal || {};
    plan.pipeline = plan.pipeline || {};
    plan.source = plan.source || "manual";
    plan.songs = (Array.isArray(plan.songs) ? plan.songs : []).map(normalizeSong);
    plan.songs.sort(function (a, b) {
      return (a.sort || 0) - (b.sort || 0);
    });
    plan.songs.forEach(function (s, i) {
      s.sort = i;
    });
    return plan;
  }

  function listPlans() {
    var list = readJson(PLAN_KEY, []);
    if (!Array.isArray(list)) list = [];
    return list.map(normalizePlan).filter(Boolean);
  }

  function getActiveId() {
    return localStorage.getItem(ACTIVE_KEY) || "";
  }

  function setActiveId(id) {
    if (id) localStorage.setItem(ACTIVE_KEY, String(id));
    else localStorage.removeItem(ACTIVE_KEY);
  }

  function getActivePlan() {
    var id = getActiveId();
    var list = listPlans();
    if (id) {
      var hit = list.filter(function (p) {
        return String(p.id) === String(id);
      })[0];
      if (hit) return hit;
    }
    var upcoming = list
      .filter(function (p) {
        return p.date;
      })
      .sort(function (a, b) {
        return String(a.date).localeCompare(String(b.date));
      });
    return upcoming[0] || null;
  }

  function getPlanById(id) {
    return (
      listPlans().filter(function (p) {
        return String(p.id) === String(id);
      })[0] || null
    );
  }

  function recomputePipeline(plan) {
    plan = normalizePlan(plan) || plan;
    var p = plan.pulpit || {};
    var songs = plan.songs || [];
    var t = plan.teams || {};
    var pipe = plan.pipeline || {};

    if (p.speaker && p.sermonTitle) pipe.pulpit = pipe.pulpit === "blocked" ? "blocked" : "done";
    else if (p.sermonTitle || p.speaker) pipe.pulpit = "draft";
    else pipe.pulpit = pipe.pulpit || "pending";

    var doneSongs = songs.filter(function (s) {
      var named = !!(s.hymn_id || s.title_cache || s.title);
      return named && s.status === "done";
    }).length;
    if (songs.length >= 2 && doneSongs >= 2) pipe.songs = "done";
    else if (songs.length) pipe.songs = "draft";
    else pipe.songs = "pending";

    var teamFilled = t.worship_lead && t.sound && t.hospitality;
    if (teamFilled && t.choir) pipe.teams = t._blocked ? "blocked" : "done";
    else if (t.worship_lead || t.sound) pipe.teams = t._blocked ? "blocked" : "draft";
    else pipe.teams = "pending";

    var rh = plan.rehearsal || {};
    if (rh.done) pipe.rehearsal = "done";
    else if (rh.date) pipe.rehearsal = "draft";
    else pipe.rehearsal = "pending";

    var allDone =
      pipe.pulpit === "done" &&
      pipe.songs === "done" &&
      pipe.teams === "done" &&
      pipe.rehearsal === "done";
    pipe.ready = allDone ? "done" : pipe.ready === "done" ? "draft" : "pending";

    plan.pipeline = pipe;
    plan.alerts = [];
    if (pipe.teams === "blocked") {
      plan.alerts.push("影音或招待人力未齊，請調整排班或啟動簡約模式");
    }
    if (pipe.songs === "draft" && pipe.pulpit === "done") {
      plan.alerts.push("講題已定，請完成選歌");
    }
    var missingId = songs.filter(function (s) {
      return !s.hymn_id;
    }).length;
    if (missingId) {
      plan.alerts.push("有 " + missingId + " 首尚缺 hymn_id，請在 Worship Set 編輯器補選");
    }
    return plan;
  }

  function savePlan(plan) {
    plan = normalizePlan(plan);
    if (!plan || !plan.id) return plan;
    plan.updatedAt = new Date().toISOString();
    recomputePipeline(plan);
    var list = listPlans();
    var idx = -1;
    list.forEach(function (p, i) {
      if (String(p.id) === String(plan.id)) idx = i;
    });
    if (idx >= 0) list[idx] = plan;
    else list.unshift(plan);
    writePlans(list.slice(0, 40));
    setActiveId(plan.id);
    return plan;
  }

  function deletePlan(id) {
    var list = listPlans().filter(function (p) {
      return String(p.id) !== String(id);
    });
    writePlans(list);
    if (getActiveId() === String(id)) setActiveId(list[0] ? list[0].id : "");
    return list;
  }

  function seedDemoPentecost() {
    var plan = {
      id: "plan-demo-pentecost-2026",
      date: "2026-06-14",
      liturgySeason: "聖靈降臨期",
      liturgyColor: "green",
      theme: "聖靈同工，差遣教會",
      owner: "王姊妹",
      status: "draft",
      pulpit: {
        speaker: "張牧師",
        sermonTitle: "風起的日子",
        scripture: "徒 2:1-21",
        status: "done"
      },
      songs: [
        { slot: "宣召", title_cache: "讚美之泉", hymn_id: "", status: "done", sort: 0, note: "示範：待補 hymn_id" },
        { slot: "敬拜", title_cache: "聖靈降臨在這裡", hymn_id: "", status: "done", sort: 1, note: "示範：待補 hymn_id" },
        {
          slot: "回應",
          title_cache: "奇異恩典",
          hymn_id: "hymn_most_0121",
          status: "draft",
          sort: 2,
          note: "示範：已綁 hymn_id"
        }
      ],
      teams: {
        worship_lead: "王姊妹",
        choir: "詩班聯合獻詩（SATB）",
        sound: "李弟兄",
        stream: "陳弟兄 · 單機直播",
        hospitality: "趙姊妹、周弟兄"
      },
      rehearsal: { date: "2026-06-12", time: "19:30", place: "副堂", done: false },
      pipeline: {},
      source: "demo"
    };
    return savePlan(plan);
  }

  function createEmptyPlan(date) {
    var d = date || new Date().toISOString().slice(0, 10);
    var plan = {
      id: "plan-" + Date.now(),
      date: d,
      liturgySeason: "",
      theme: "",
      owner: "",
      status: "draft",
      pulpit: {},
      songs: [],
      teams: {},
      rehearsal: {},
      pipeline: {},
      source: "manual"
    };
    return savePlan(plan);
  }

  function advanceStep(planId, step) {
    var plan = getPlanById(planId);
    if (!plan) return null;
    if (!plan.pipeline) plan.pipeline = {};
    var cur = plan.pipeline[step] || "pending";
    if (cur === "pending") plan.pipeline[step] = "draft";
    else if (cur === "draft") plan.pipeline[step] = "done";
    else if (cur === "blocked") plan.pipeline[step] = "draft";
    if (step === "rehearsal" && plan.pipeline[step] === "done" && plan.rehearsal) {
      plan.rehearsal.done = true;
    }
    return savePlan(plan);
  }

  function migrateFromPlaylistServices(force) {
    if (!force && localStorage.getItem(PLAYLIST_MIGRATED_FLAG) === "1") {
      return { migrated: 0, skipped: true };
    }
    var services = readJson(PLAYLIST_LEGACY_KEY, []);
    if (!Array.isArray(services) || !services.length) {
      localStorage.setItem(PLAYLIST_MIGRATED_FLAG, "1");
      return { migrated: 0, skipped: false };
    }
    var existing = listPlans();
    var existingIds = {};
    existing.forEach(function (p) {
      existingIds[String(p.id)] = true;
    });
    var count = 0;
    services.forEach(function (svc) {
      if (!svc) return;
      var id = String(svc.id || "plan-migrated-" + Date.now() + "-" + count);
      if (existingIds[id]) return;
      var songs = [];
      var scripture = "";
      (svc.items || []).forEach(function (it, i) {
        if (!it) return;
        if (it.type === "sermon") {
          if (it.scripture) scripture = it.scripture;
          return;
        }
        if (it.type === "hymn" || it.hymnId || it.hymn_id) {
          songs.push(
            normalizeSong(
              {
                hymn_id: it.hymnId || it.hymn_id || "",
                title_cache: it.name || it.title || "",
                slot: it.slot || "其他",
                note: it.note || "",
                status: "draft",
                sort: i
              },
              songs.length
            )
          );
        }
      });
      var plan = normalizePlan({
        id: id,
        date: svc.date || "",
        theme: svc.theme || "",
        owner: svc.leader || "",
        status: "draft",
        pulpit: { scripture: scripture, sermonTitle: "" },
        songs: songs,
        teams: { worship_lead: svc.leader || "" },
        rehearsal: {},
        pipeline: {},
        source: "migrated_playlist",
        notes: svc.notes || ""
      });
      existing.unshift(plan);
      existingIds[id] = true;
      count += 1;
    });
    writePlans(existing.slice(0, 40));
    localStorage.setItem(PLAYLIST_MIGRATED_FLAG, "1");
    return { migrated: count, skipped: false };
  }

  function loadLinkMap(pageHref) {
    if (_linkMap) return Promise.resolve(_linkMap);
    if (_linkMapPromise) return _linkMapPromise;
    var url = resolveHymnMgmtUrl("data/worship_hymn_link_map_v1.json", pageHref);
    _linkMapPromise = fetch(url)
      .then(function (r) {
        return r.ok ? r.json() : null;
      })
      .then(function (data) {
        _linkMap = (data && data.hymns) || {};
        return _linkMap;
      })
      .catch(function () {
        _linkMap = {};
        return _linkMap;
      });
    return _linkMapPromise;
  }

  function loadHymnIndex(pageHref) {
    if (_hymnIndex) return Promise.resolve(_hymnIndex);
    if (_hymnIndexPromise) return _hymnIndexPromise;
    var url = resolveHymnMgmtUrl("data/source-hymns.json", pageHref);
    _hymnIndexPromise = fetch(url)
      .then(function (r) {
        return r.ok ? r.json() : null;
      })
      .then(function (data) {
        var map = {};
        ((data && data.hymns) || []).forEach(function (h) {
          if (h && h.id) map[h.id] = h;
        });
        _hymnIndex = map;
        return _hymnIndex;
      })
      .catch(function () {
        _hymnIndex = {};
        return _hymnIndex;
      });
    return _hymnIndexPromise;
  }

  function shortTitleFromSource(h) {
    if (!h) return "";
    var raw = h.title_zh || h.title_en || "";
    var m = raw.match(/[\u4e00-\u9fff][\u4e00-\u9fff\u3000-\u303f\s]{1,20}/);
    if (m) return m[0].replace(/\s+/g, " ").trim();
    return (raw || h.number || h.id || "").slice(0, 40);
  }

  /** 八週 Lab：link_map 缺 lab 時依 hymn_id 補上（file:// 友善） */
  var FALLBACK_LAB_BY_HYMN = {
    hymn_most_0121: "practical_hymnology/labs/lab_exercise.html?week=1",
    hymn_most_0102: "practical_hymnology/labs/lab_exercise.html?week=2",
    hymn_most_0131: "practical_hymnology/labs/lab_exercise.html?week=3",
    hymn_most_0025: "practical_hymnology/labs/lab_exercise.html?week=5",
    hymn_most_0046: "practical_hymnology/labs/lab_exercise.html?week=8"
  };

  function resolveHymnLinks(hymnId, pageHref) {
    hymnId = String(hymnId || "").trim();
    return Promise.all([loadLinkMap(pageHref), loadHymnIndex(pageHref)]).then(function (pair) {
      var linkMap = pair[0] || {};
      var index = pair[1] || {};
      var row = linkMap[hymnId] || {};
      var src = index[hymnId] || null;
      var title =
        row.title_zh || (src ? shortTitleFromSource(src) : "") || hymnId || "";
      var pptRel =
        row.ppt ||
        (hymnId ? "ppt_generator.html?ids=" + encodeURIComponent(hymnId) + "&from=playlist" : null);
      var sourcePage = row.source_page || null;
      if (!sourcePage && src && src.sourcePath) {
        var sp = String(src.sourcePath).replace(/^\.\.\//, "");
        sourcePage = "hymn/" + sp;
      }
      var labRel = row.lab || FALLBACK_LAB_BY_HYMN[hymnId] || null;
      function abs(rel) {
        return rel ? resolveHymnMgmtUrl(rel, pageHref) : "";
      }
      return {
        hymn_id: hymnId,
        title_cache: title,
        ppt: abs(pptRel),
        ppt_rel: pptRel,
        lesson: abs(row.lesson || null),
        analyze: abs(row.analyze || null),
        lab: abs(labRel),
        source_page: abs(sourcePage),
        has_lesson: !!row.lesson,
        has_analyze: !!row.analyze,
        has_lab: !!labRel,
        has_source: !!sourcePage,
        has_ppt: !!pptRel,
        seasons: Array.isArray(row.seasons) ? row.seasons.slice() : [],
        slots: Array.isArray(row.slots) ? row.slots.slice() : [],
        themes: Array.isArray(row.themes) ? row.themes.slice() : [],
        difficulty: row.difficulty || "",
        lyric_type: row.lyric_type || "",
        has_tags: !!(
          (row.seasons && row.seasons.length) ||
          (row.themes && row.themes.length) ||
          row.difficulty ||
          row.lyric_type
        )
      };
    });
  }

  function refreshTitleCache(plan, pageHref) {
    plan = normalizePlan(plan);
    if (!plan) return Promise.resolve(plan);
    return loadHymnIndex(pageHref).then(function (index) {
      (plan.songs || []).forEach(function (s) {
        if (s.hymn_id && index[s.hymn_id]) {
          s.title_cache = shortTitleFromSource(index[s.hymn_id]) || s.title_cache;
          s.title = s.title_cache;
        }
      });
      return plan;
    });
  }

  function exportPlanPlainText(plan) {
    plan = normalizePlan(plan);
    if (!plan) return "";
    var lines = [];
    lines.push("【崇拜程序／Worship Set】");
    lines.push("日期：" + (plan.date || "—"));
    lines.push("節期：" + (plan.liturgySeason || "—"));
    lines.push("主題：" + (plan.theme || "—"));
    lines.push("經文：" + ((plan.pulpit && plan.pulpit.scripture) || "—"));
    lines.push("負責人：" + (plan.owner || (plan.teams && plan.teams.worship_lead) || "—"));
    lines.push("狀態：" + (plan.status || "draft"));
    lines.push("plan_id：" + plan.id);
    lines.push("");
    lines.push("— 詩歌 —");
    (plan.songs || []).forEach(function (s, i) {
      lines.push(
        i +
          1 +
          ". [" +
          (s.slot || "其他") +
          "] " +
          displayTitle(s) +
          (s.hymn_id ? " (" + s.hymn_id + ")" : " （待補 hymn_id）") +
          (s.note ? "｜備註：" + s.note : "")
      );
    });
    if (!(plan.songs || []).length) lines.push("（尚未選歌）");
    lines.push("");
    lines.push("— 講台 —");
    lines.push("講員：" + ((plan.pulpit && plan.pulpit.speaker) || "—"));
    lines.push("講題：" + ((plan.pulpit && plan.pulpit.sermonTitle) || "—"));
    return lines.join("\n");
  }

  function openPptForPlan(plan) {
    plan = normalizePlan(plan);
    var ids = (plan.songs || [])
      .map(function (s) {
        return s.hymn_id;
      })
      .filter(Boolean);
    if (!ids.length) return { ok: false, reason: "no_hymn_id" };
    try {
      localStorage.setItem("ppt_generator_hymn_ids", JSON.stringify(ids));
    } catch (e) {}
    var url =
      resolveHymnMgmtUrl("ppt_generator.html", win.location.href) +
      "?from=playlist&ids=" +
      encodeURIComponent(ids.join(","));
    win.open(url, "_blank");
    return { ok: true, ids: ids, url: url };
  }

  win.WorshipSundayPlan = {
    PLAN_KEY: PLAN_KEY,
    ACTIVE_KEY: ACTIVE_KEY,
    PLAYLIST_LEGACY_KEY: PLAYLIST_LEGACY_KEY,
    SLOT_OPTIONS: SLOT_OPTIONS,
    listPlans: listPlans,
    getActivePlan: getActivePlan,
    getPlanById: getPlanById,
    setActiveId: setActiveId,
    savePlan: savePlan,
    deletePlan: deletePlan,
    normalizePlan: normalizePlan,
    normalizeSong: normalizeSong,
    displayTitle: displayTitle,
    recomputePipeline: recomputePipeline,
    seedDemoPentecost: seedDemoPentecost,
    createEmptyPlan: createEmptyPlan,
    advanceStep: advanceStep,
    stepStatus: function (plan, step) {
      if (!plan.pipeline) plan.pipeline = {};
      return plan.pipeline[step] || "pending";
    },
    migrateFromPlaylistServices: migrateFromPlaylistServices,
    loadLinkMap: loadLinkMap,
    loadHymnIndex: loadHymnIndex,
    resolveHymnLinks: resolveHymnLinks,
    refreshTitleCache: refreshTitleCache,
    exportPlanPlainText: exportPlanPlainText,
    openPptForPlan: openPptForPlan,
    resolveHymnMgmtUrl: resolveHymnMgmtUrl,
    hymnMgmtBaseFrom: hymnMgmtBaseFrom
  };
})(window);
