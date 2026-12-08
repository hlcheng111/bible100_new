/**
 * 階段 4 · 跨教會選配（預設關閉）
 * 契約：church_ministry/docs/WORSHIP_CROSS_CHURCH_V1.md
 */
(function (win) {
  "use strict";

  var SETTINGS_KEY = "bible100_cross_church_v1";
  var REVIEW_KEY = "worship_cross_review_pool_v1";
  var HELP_KEY = "worship_cross_help_board_v1";

  function nowIso() {
    return new Date().toISOString();
  }

  function uid(prefix) {
    return (prefix || "id") + "_" + Date.now().toString(36) + "_" + Math.random().toString(36).slice(2, 8);
  }

  function readJson(key, fb) {
    try {
      var raw = localStorage.getItem(key);
      return raw ? JSON.parse(raw) : fb;
    } catch (e) {
      return fb;
    }
  }

  function writeJson(key, data) {
    try {
      localStorage.setItem(key, JSON.stringify(data));
      return true;
    } catch (e) {
      return false;
    }
  }

  function defaultSettings() {
    return {
      enabled: false,
      church_id: "local_default",
      church_label: "本堂",
      updated_at: ""
    };
  }

  function getSettings() {
    var s = readJson(SETTINGS_KEY, null);
    if (!s || typeof s !== "object") s = defaultSettings();
    if (typeof s.enabled !== "boolean") s.enabled = false;
    if (!s.church_id) s.church_id = "local_default";
    if (!s.church_label) s.church_label = "本堂";
    return s;
  }

  function saveSettings(partial) {
    var cur = getSettings();
    var next = {
      enabled: partial && typeof partial.enabled === "boolean" ? partial.enabled : cur.enabled,
      church_id: String((partial && partial.church_id) || cur.church_id || "local_default").trim() || "local_default",
      church_label: String((partial && partial.church_label) || cur.church_label || "本堂").trim() || "本堂",
      updated_at: nowIso()
    };
    writeJson(SETTINGS_KEY, next);
    return next;
  }

  function isEnabled() {
    return !!getSettings().enabled;
  }

  function readReviewPool() {
    var p = readJson(REVIEW_KEY, { version: 1, items: [] });
    if (!Array.isArray(p.items)) p.items = [];
    p.version = 1;
    return p;
  }

  function writeReviewPool(p) {
    p.updated_at = nowIso();
    writeJson(REVIEW_KEY, p);
  }

  function readHelpBoard() {
    var p = readJson(HELP_KEY, { version: 1, items: [] });
    if (!Array.isArray(p.items)) p.items = [];
    p.version = 1;
    return p;
  }

  function writeHelpBoard(p) {
    p.updated_at = nowIso();
    writeJson(HELP_KEY, p);
  }

  /** 去識別後寫入跨堂審核池；不改中央庫 */
  function shareFeedbackToCross(localItem) {
    if (!isEnabled()) return { success: false, error: "cross_disabled" };
    if (!localItem || !localItem.share_cross_church) return { success: false, error: "not_opted_in" };
    if (!localItem.summary) return { success: false, error: "missing_summary" };
    var s = getSettings();
    var pool = readReviewPool();
    var dup = pool.items.some(function (x) {
      return x.source_feedback_id === localItem.feedback_id && x.origin_church_id === s.church_id;
    });
    if (dup) return { success: false, error: "already_shared" };
    var rec = {
      cross_id: uid("xref"),
      source_feedback_id: String(localItem.feedback_id || ""),
      origin_church_id: s.church_id,
      origin_church_label: s.church_label,
      type: localItem.type || "",
      summary: String(localItem.summary || "").slice(0, 200),
      detail: String(localItem.detail || "").slice(0, 800),
      hymn_id: String(localItem.hymn_id || ""),
      suggested_term_ids: Array.isArray(localItem.suggested_term_ids)
        ? localItem.suggested_term_ids.slice()
        : [],
      shared_at: nowIso(),
      status: "open",
      tri_reviews: {
        beginner_ok: false,
        theology_ok: false,
        contract_ok: false
      },
      suggestion_note: "",
      reviewed_at: ""
    };
    pool.items.unshift(rec);
    writeReviewPool(pool);
    return { success: true, record: rec };
  }

  function listCrossReviews(opts) {
    opts = opts || {};
    if (!isEnabled()) return [];
    var items = readReviewPool().items.slice();
    if (opts.exclude_mine) {
      var cid = getSettings().church_id;
      items = items.filter(function (x) {
        return x.origin_church_id !== cid;
      });
    }
    return items;
  }

  function updateCrossReview(crossId, mutator) {
    if (!isEnabled()) return { success: false, error: "cross_disabled" };
    var pool = readReviewPool();
    var hit = null;
    pool.items.forEach(function (it) {
      if (it.cross_id === crossId) hit = it;
    });
    if (!hit) return { success: false, error: "not_found" };
    mutator(hit);
    hit.reviewed_at = nowIso();
    writeReviewPool(pool);
    return { success: true, record: hit };
  }

  function publishWorkOrderHelp(order) {
    if (!isEnabled()) return { success: false, error: "cross_disabled" };
    if (!order || !order.allow_cross_help) return { success: false, error: "not_allowed" };
    if (!order.work_order_id) return { success: false, error: "missing_work_order_id" };
    var s = getSettings();
    var board = readHelpBoard();
    var existingIdx = -1;
    board.items.forEach(function (it, i) {
      if (it.work_order_id === order.work_order_id && it.origin_church_id === s.church_id) existingIdx = i;
    });
    var rec = {
      help_id: existingIdx >= 0 ? board.items[existingIdx].help_id : uid("xhelp"),
      work_order_id: String(order.work_order_id),
      origin_church_id: s.church_id,
      origin_church_label: s.church_label,
      title: String(order.title || "崇拜服事求助"),
      when: String(order.when || ""),
      roles_needed: Array.isArray(order.roles_needed) ? order.roles_needed.slice() : [],
      theme_hint_ids: Array.isArray(order.theme_hint_ids) ? order.theme_hint_ids.slice() : [],
      plan_id: String(order.plan_id || ""),
      status: order.status === "closed" || order.status === "cancelled" ? "closed" : "open",
      applications:
        existingIdx >= 0 ? board.items[existingIdx].applications || [] : [],
      notes: String(order.notes || "").slice(0, 300),
      published_at: existingIdx >= 0 ? board.items[existingIdx].published_at : nowIso(),
      updated_at: nowIso()
    };
    if (existingIdx >= 0) board.items[existingIdx] = rec;
    else board.items.unshift(rec);
    writeHelpBoard(board);
    return { success: true, record: rec };
  }

  function listHelpBoard(opts) {
    opts = opts || {};
    if (!isEnabled()) return [];
    var items = readHelpBoard().items.filter(function (x) {
      return x.status === "open" || opts.include_closed;
    });
    if (opts.only_others) {
      var cid = getSettings().church_id;
      items = items.filter(function (x) {
        return x.origin_church_id !== cid;
      });
    }
    if (opts.only_mine) {
      var cid2 = getSettings().church_id;
      items = items.filter(function (x) {
        return x.origin_church_id === cid2;
      });
    }
    return items;
  }

  function applyCrossHelp(helpId, talentId, role) {
    if (!isEnabled()) return { success: false, error: "cross_disabled" };
    var tid = String(talentId || "").trim();
    if (!tid) return { success: false, error: "missing_talent_id" };
    var s = getSettings();
    var board = readHelpBoard();
    var hit = null;
    board.items.forEach(function (it) {
      if (it.help_id === helpId) hit = it;
    });
    if (!hit) return { success: false, error: "not_found" };
    if (hit.status !== "open") return { success: false, error: "not_open" };
    if (hit.origin_church_id === s.church_id) return { success: false, error: "own_church" };
    hit.applications = hit.applications || [];
    var dup = hit.applications.some(function (a) {
      return (
        a.applicant_church_id === s.church_id &&
        a.talent_id === tid &&
        a.role === String(role || "") &&
        a.status !== "withdrawn"
      );
    });
    if (dup) return { success: false, error: "already_applied" };
    hit.applications.push({
      applicant_church_id: s.church_id,
      applicant_church_label: s.church_label,
      talent_id: tid,
      role: String(role || ""),
      status: "applied",
      at: nowIso()
    });
    hit.updated_at = nowIso();
    writeHelpBoard(board);
    return { success: true, record: hit };
  }

  function setCrossHelpAppStatus(helpId, applicantChurchId, talentId, role, status) {
    if (!isEnabled()) return { success: false, error: "cross_disabled" };
    var s = getSettings();
    var board = readHelpBoard();
    var hit = null;
    board.items.forEach(function (it) {
      if (it.help_id === helpId) hit = it;
    });
    if (!hit) return { success: false, error: "not_found" };
    if (hit.origin_church_id !== s.church_id) return { success: false, error: "not_host" };
    var app = (hit.applications || []).filter(function (a) {
      return (
        a.applicant_church_id === applicantChurchId &&
        a.talent_id === talentId &&
        a.role === String(role || "")
      );
    })[0];
    if (!app) return { success: false, error: "app_not_found" };
    app.status = status;
    app.reviewed_at = nowIso();
    if (status === "confirmed") hit.status = "filled";
    hit.updated_at = nowIso();
    writeHelpBoard(board);
    return { success: true, record: hit };
  }

  win.WorshipCrossChurch = {
    SETTINGS_KEY: SETTINGS_KEY,
    REVIEW_KEY: REVIEW_KEY,
    HELP_KEY: HELP_KEY,
    getSettings: getSettings,
    saveSettings: saveSettings,
    isEnabled: isEnabled,
    shareFeedbackToCross: shareFeedbackToCross,
    listCrossReviews: listCrossReviews,
    updateCrossReview: updateCrossReview,
    publishWorkOrderHelp: publishWorkOrderHelp,
    listHelpBoard: listHelpBoard,
    applyCrossHelp: applyCrossHelp,
    setCrossHelpAppStatus: setCrossHelpAppStatus
  };
})(typeof window !== "undefined" ? window : this);
