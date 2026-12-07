/**
 * 階段 3.1／3.2／3.5 · 規則建議＋本堂詩單統計＋輕量衍生輔助
 * 只讀 link_map＋controlled_vocab＋模板 JSON；不寫中央庫；結果僅建議。
 * 契約：PRODUCT_ROADMAP · CONTROLLED_VOCAB · WORSHIP_SET_CONTRACT · WORSHIP_DERIVATIVES_V1
 */
(function (win) {
  "use strict";

  var _vocab = null;
  var _vocabPromise = null;
  var _templates = null;
  var _templatesPromise = null;
  var EMBEDDED_SEASON_TEMPLATES = {"version":1,"updated":"2026-12-06","note":"本堂節期／場合範本。只存受控 id 與 link_map 已有 hymn_id。套用＝複製進草稿，可改可刪，不鎖定。","templates":[{"id":"tpl_advent","title_zh":"將臨期 · 等候與盼望","season_id":"advent","theme_ids":["christmas_nativity","peace"],"note":"示範曲目可換；建議可忽略。","songs":[{"hymn_id":"hymn_most_0017","slot_zh":"開場","note":"懇求以馬內利"},{"hymn_id":"hymn_most_0020","slot_zh":"敬拜","note":"當世界還未曾創造"},{"hymn_id":"hymn_most_0025","slot_zh":"回應","note":"平安夜（亦可留聖誕）"}]},{"id":"tpl_lent","title_zh":"預苦期 · 十架與悔改","season_id":"lent","theme_ids":["cross","repentance","grace"],"note":"受難氣氛；避免主打復活歡慶（見 conflict_hints）。","songs":[{"hymn_id":"hymn_most_0121","slot_zh":"敬拜","note":"奇異恩典"},{"hymn_id":"hymn_00_0012","slot_zh":"回應","note":"你是否在場"},{"hymn_id":"hymn_most_0122","slot_zh":"差遣","note":"怎能如此"}]},{"id":"tpl_easter","title_zh":"復活節 · 復活歡慶","season_id":"easter","theme_ids":["resurrection","praise"],"songs":[{"hymn_id":"hymn_most_0046","slot_zh":"開場","note":"基督耶穌今復生"},{"hymn_id":"hymn_pwc_0001","slot_zh":"敬拜","note":"祂是主"},{"hymn_id":"hymn_most_0122","slot_zh":"回應","note":"怎能如此"}]},{"id":"tpl_communion","title_zh":"聖餐主日","season_id":"ordinary","theme_ids":["communion","grace","cross"],"songs":[{"hymn_id":"hymn_most_0133","slot_zh":"聖餐","note":"凡有血氣皆當靜默"},{"hymn_id":"hymn_most_0121","slot_zh":"回應","note":"奇異恩典"},{"hymn_id":"hymn_00_0001","slot_zh":"差遣","note":"主耶和華求祢引領"}]},{"id":"tpl_wedding","title_zh":"婚禮／誓約（示範）","season_id":"","theme_ids":["church","peace","comfort"],"note":"場合範本；無專屬 season_id。曲目請本堂替換。","songs":[{"hymn_id":"hymn_most_0077","slot_zh":"開場","note":"神聖主愛"},{"hymn_id":"hymn_most_0095","slot_zh":"回應","note":"與主同住"},{"hymn_id":"hymn_most_0001","slot_zh":"差遣","note":"普天之下萬民萬族"}]},{"id":"tpl_funeral","title_zh":"追思／安葬（示範）","season_id":"","theme_ids":["comfort","pilgrimage","peace"],"note":"安慰為主；請按牧養情境調整。","songs":[{"hymn_id":"hymn_00_0093","slot_zh":"開場","note":"主是我牧者"},{"hymn_id":"hymn_00_0001","slot_zh":"回應","note":"主耶和華求祢引領"},{"hymn_id":"hymn_most_0095","slot_zh":"差遣","note":"與主同住"}]},{"id":"tpl_confirmation","title_zh":"堅信／堅信禮（示範）","season_id":"ordinary","theme_ids":["lordship","church","sending"],"songs":[{"hymn_id":"hymn_pwc_0001","slot_zh":"敬拜","note":"祂是主"},{"hymn_id":"hymn_most_0131","slot_zh":"回應","note":"堅固保障"},{"hymn_id":"hymn_00_0117","slot_zh":"差遣","note":"我，海天之主（Here I Am, Lord）"}]}]};

  /** file:// 讀不到 JSON 時的節期擋歌規則 */
  var EMBEDDED_CONFLICT_HINTS = [
    {
      id: "lent_vs_resurrection_joy",
      when_season: ["lent", "holy_week", "good_friday"],
      avoid_themes: ["resurrection"],
      note: "預苦／受難不宜主打復活歡慶；建議池預設排除，策劃可勾選仍顯示後手動加入"
    },
    {
      id: "advent_vs_easter_only",
      when_season: ["advent"],
      avoid_themes: ["resurrection"],
      note: "將臨期焦點在等候／降生預備，不宜主打復活歡慶"
    },
    {
      id: "lent_vs_christmas_nativity",
      when_season: ["lent", "holy_week", "good_friday"],
      avoid_themes: ["christmas_nativity"],
      note: "預苦／受難不宜主打聖誕降生歡慶"
    }
  ];

  function P() {
    return win.WorshipSundayPlan || null;
  }

  function loadVocab(pageHref) {
    if (_vocab) return Promise.resolve(_vocab);
    if (_vocabPromise) return _vocabPromise;
    var api = P();
    var url = api
      ? api.resolveHymnMgmtUrl("data/controlled_vocab_v1.json", pageHref)
      : "../../hymn_management/data/controlled_vocab_v1.json";
    _vocabPromise = fetch(url)
      .then(function (r) {
        return r.ok ? r.json() : null;
      })
      .then(function (data) {
        _vocab = data || { dimensions: {}, conflict_hints: EMBEDDED_CONFLICT_HINTS.slice(), slot_zh_to_id: {} };
        if (!_vocab.conflict_hints || !_vocab.conflict_hints.length) {
          _vocab.conflict_hints = EMBEDDED_CONFLICT_HINTS.slice();
        }
        return _vocab;
      })
      .catch(function () {
        _vocab = { dimensions: {}, conflict_hints: EMBEDDED_CONFLICT_HINTS.slice(), slot_zh_to_id: {} };
        return _vocab;
      });
    return _vocabPromise;
  }

  function slotToId(slotZh, vocab) {
    var map = (vocab && vocab.slot_zh_to_id) || {};
    if (map[slotZh]) return map[slotZh];
    var known = ["opening", "call", "praise", "response", "sending", "communion", "other"];
    if (known.indexOf(slotZh) >= 0) return slotZh;
    return "";
  }

  function seasonToId(raw, vocab) {
    if (!raw) return "";
    var s = String(raw).trim();
    if (!s) return "";
    var terms = (((vocab || {}).dimensions || {}).season || {}).terms || [];
    var i;
    for (i = 0; i < terms.length; i++) {
      if (terms[i].id === s) return s;
      if (terms[i].zh === s) return terms[i].id;
      var aliases = terms[i].aliases || [];
      if (aliases.indexOf(s) >= 0) return terms[i].id;
    }
    // loose contains
    for (i = 0; i < terms.length; i++) {
      if (s.indexOf(terms[i].zh) >= 0) return terms[i].id;
    }
    return "";
  }

  function seasonIdToZh(seasonId, vocab) {
    var terms = (((vocab || {}).dimensions || {}).season || {}).terms || [];
    for (var i = 0; i < terms.length; i++) {
      if (terms[i].id === seasonId) return terms[i].zh || seasonId;
    }
    return seasonId || "";
  }

  /** 講題／經文關鍵字 → theme 詞表 id（可多個）；完全依 CONTROLLED_VOCAB */
  function themesFromText(text, vocab) {
    var raw = String(text || "").trim();
    if (!raw) return [];
    var lower = raw.toLowerCase();
    var terms = (((vocab || {}).dimensions || {}).theme || {}).terms || [];
    var out = [];
    terms.forEach(function (t) {
      if (!t || !t.id) return;
      var hit = false;
      if (lower.indexOf(String(t.id).toLowerCase()) >= 0) hit = true;
      if (!hit && t.zh && raw.indexOf(t.zh) >= 0) hit = true;
      (t.aliases || []).forEach(function (a) {
        if (a && raw.indexOf(a) >= 0) hit = true;
        if (a && lower.indexOf(String(a).toLowerCase()) >= 0) hit = true;
      });
      if (hit && out.indexOf(t.id) < 0) out.push(t.id);
    });
    return out;
  }

  /**
   * 3.5 講道聯動：對每個 theme_id 呼叫既有 suggestHymns，合併去重。
   * 不另寫打分公式。
   */
  function suggestForSermon(linkMap, vocab, opts) {
    opts = opts || {};
    var themes = Array.isArray(opts.theme_ids) ? opts.theme_ids.slice() : [];
    if (!themes.length && opts.text) themes = themesFromText(opts.text, vocab);
    if (opts.theme && themes.indexOf(opts.theme) < 0) themes.unshift(String(opts.theme));
    themes = themes.filter(Boolean);
    if (!themes.length) {
      return { theme_ids: [], rows: [], note: "未對到 theme 詞表；請改選主題或換關鍵字。" };
    }
    var exclude = opts.excludeIds || [];
    var merged = {};
    themes.forEach(function (th) {
      suggestHymns(linkMap, vocab, {
        season: opts.season,
        theme: th,
        slot: opts.slot,
        difficulty: opts.difficulty,
        excludeIds: exclude,
        limit: opts.limit || 12,
        includeSeasonBlocked: !!opts.includeSeasonBlocked
      }).forEach(function (row) {
        var prev = merged[row.hymn_id];
        if (!prev || row.score > prev.score) {
          merged[row.hymn_id] = row;
        } else if (prev && row.reasons) {
          row.reasons.forEach(function (r) {
            if (prev.reasons.indexOf(r) < 0) prev.reasons.push(r);
          });
        }
      });
    });
    var rows = Object.keys(merged).map(function (k) {
      return merged[k];
    });
    rows.sort(function (a, b) {
      return b.score - a.score;
    });
    if (opts.limit) rows = rows.slice(0, opts.limit);
    return { theme_ids: themes, rows: rows, note: "建議可忽略；沿用 3.1 suggestHymns。" };
  }

  function loadSeasonTemplates(pageHref) {
    if (_templates) return Promise.resolve(_templates);
    if (_templatesPromise) return _templatesPromise;
    var url = "../../data/worship_season_templates_v1.json";
    try {
      if (pageHref) {
        var u = new URL(url, pageHref);
        url = u.href;
      }
    } catch (e) {}
    _templatesPromise = fetch(url)
      .then(function (r) {
        return r.ok ? r.json() : null;
      })
      .then(function (data) {
        _templates = data && Array.isArray(data.templates) ? data : EMBEDDED_SEASON_TEMPLATES;
        return _templates;
      })
      .catch(function () {
        _templates = EMBEDDED_SEASON_TEMPLATES; _templates._from_embed = true;
        return _templates;
      });
    return _templatesPromise;
  }

  function listSeasonTemplates() {
    return ((_templates && _templates.templates) || []).slice();
  }

  /**
   * 詩集／版權提示：只讀 source 既有欄；缺＝尚無。
   * hymnRow 來自 source-hymns 索引列；可空。
   */
  function metaHintsForHymn(hymnRow, linkRow) {
    var h = hymnRow || {};
    var hymnal = String(h.hymnal || h.collection || "").trim();
    var catalog = String(h.catalogNumber || h.catalog || "").trim();
    var copyright = String(h.copyright || h.rights || "").trim();
    var publisher = String(h.publisher || "").trim();
    return {
      hymnal: hymnal || "",
      hymnal_label: hymnal ? hymnal : "尚無",
      catalog: catalog || "",
      copyright: copyright || "",
      copyright_label: copyright || publisher || "尚無",
      publisher: publisher || "",
      title_zh: (linkRow && linkRow.title_zh) || h.title_zh || h.id || "",
      has_any: !!(hymnal || catalog || copyright || publisher)
    };
  }

  /**
   * opts: { season, theme, slot, difficulty, excludeIds, limit, includeSeasonBlocked }
   * season/slot 可中文或 id；theme/difficulty 用詞表 id
   * 預設排除節期衝突曲目；includeSeasonBlocked=true 時改為黃標仍列出
   */
  function suggestHymns(linkMap, vocab, opts) {
    opts = opts || {};
    var seasonId = seasonToId(opts.season, vocab);
    var themeId = String(opts.theme || "").trim();
    var slotId = slotToId(opts.slot || "", vocab);
    if (!slotId && opts.slot) slotId = String(opts.slot).trim();
    var diff = String(opts.difficulty || "").trim();
    var exclude = {};
    (opts.excludeIds || []).forEach(function (id) {
      if (id) exclude[String(id)] = true;
    });
    var limit = opts.limit || 12;
    var includeBlocked = !!opts.includeSeasonBlocked;
    var hints = (vocab && vocab.conflict_hints) || EMBEDDED_CONFLICT_HINTS;
    var rows = [];
    var blocked = [];

    Object.keys(linkMap || {}).forEach(function (hid) {
      if (exclude[hid]) return;
      var row = linkMap[hid] || {};
      var seasons = row.seasons || [];
      var themes = row.themes || [];
      var slots = row.slots || [];
      var hasAnyTag = seasons.length || themes.length || slots.length || row.difficulty;
      if (!hasAnyTag) return; // 無標籤不進建議池

      var score = 0;
      var reasons = [];
      if (seasonId && seasons.indexOf(seasonId) >= 0) {
        score += 3;
        reasons.push("節期");
      }
      if (themeId && themes.indexOf(themeId) >= 0) {
        score += 3;
        reasons.push("主題");
      }
      if (slotId && slots.indexOf(slotId) >= 0) {
        score += 2;
        reasons.push("位置");
      }
      if (diff && row.difficulty === diff) {
        score += 1;
        reasons.push("難度");
      }
      if (score <= 0) return;

      var warnings = [];
      hints.forEach(function (h) {
        var when = h.when_season || [];
        var avoid = h.avoid_themes || [];
        if (seasonId && when.indexOf(seasonId) >= 0) {
          avoid.forEach(function (t) {
            if (themes.indexOf(t) >= 0) {
              warnings.push(h.note || h.id || "節期不合適");
            }
          });
        }
      });

      var item = {
        hymn_id: hid,
        title_zh: row.title_zh || hid,
        score: score,
        reasons: reasons,
        warnings: warnings,
        season_blocked: warnings.length > 0,
        seasons: seasons,
        themes: themes,
        slots: slots,
        difficulty: row.difficulty || "",
        core_index: row.core_index || ""
      };
      if (warnings.length && !includeBlocked) {
        blocked.push(item);
        return;
      }
      rows.push(item);
    });

    rows.sort(function (a, b) {
      if (b.score !== a.score) return b.score - a.score;
      return String(a.title_zh).localeCompare(String(b.title_zh), "zh");
    });
    var sliced = rows.slice(0, limit);
    sliced._blocked_count = blocked.length;
    sliced._blocked_sample = blocked.slice(0, 5);
    return sliced;
  }

  /** 檢查詩單內既有列相對本場節期的衝突提示 */
  function checkPlanConflicts(plan, linkMap, vocab) {
    var seasonId = seasonToId((plan && plan.liturgySeason) || "", vocab);
    if (!seasonId) return [];
    var hints = (vocab && vocab.conflict_hints) || [];
    var out = [];
    ((plan && plan.songs) || []).forEach(function (s, idx) {
      if (!s || !s.hymn_id) return;
      var row = (linkMap || {})[s.hymn_id] || {};
      var themes = row.themes || [];
      hints.forEach(function (h) {
        var when = h.when_season || [];
        var avoid = h.avoid_themes || [];
        if (when.indexOf(seasonId) < 0) return;
        avoid.forEach(function (t) {
          if (themes.indexOf(t) >= 0) {
            out.push({
              sort: idx,
              hymn_id: s.hymn_id,
              title: (win.WorshipSundayPlan && win.WorshipSundayPlan.displayTitle
                ? win.WorshipSundayPlan.displayTitle(s)
                : s.title_cache) || s.hymn_id,
              hint_id: h.id,
              note: h.note || "標籤衝突提示"
            });
          }
        });
      });
    });
    return out;
  }

  /**
   * 本堂統計：常唱／久未／主題與節期缺口（僅已標籤曲目）
   * plans: WorshipSundayPlan.listPlans()
   * linkMap: hymns object
   */
  function computePlanStats(plans, linkMap, vocab) {
    var counts = {};
    var lastUsed = {};
    (plans || []).forEach(function (plan) {
      var d = plan.date || "";
      ((plan.songs || [])).forEach(function (s) {
        var id = s && s.hymn_id;
        if (!id) return;
        counts[id] = (counts[id] || 0) + 1;
        if (!lastUsed[id] || String(d) > String(lastUsed[id])) lastUsed[id] = d;
      });
    });

    var frequent = Object.keys(counts)
      .map(function (id) {
        var row = (linkMap || {})[id] || {};
        return {
          hymn_id: id,
          title_zh: row.title_zh || id,
          count: counts[id],
          last_date: lastUsed[id] || ""
        };
      })
      .sort(function (a, b) {
        return b.count - a.count;
      });

    var taggedIds = Object.keys(linkMap || {}).filter(function (id) {
      var r = linkMap[id] || {};
      return (r.seasons && r.seasons.length) || (r.themes && r.themes.length);
    });

    var never = taggedIds
      .filter(function (id) {
        return !counts[id];
      })
      .map(function (id) {
        var row = linkMap[id] || {};
        return { hymn_id: id, title_zh: row.title_zh || id, core_index: row.core_index || "" };
      })
      .sort(function (a, b) {
        return String(a.core_index || a.hymn_id).localeCompare(String(b.core_index || b.hymn_id));
      });

    var themeTerms = ((((vocab || {}).dimensions || {}).theme || {}).terms) || [];
    var seasonTerms = ((((vocab || {}).dimensions || {}).season || {}).terms) || [];

    function gapFor(dimTerms, field) {
      return dimTerms
        .map(function (t) {
          var inMap = taggedIds.filter(function (id) {
            return ((linkMap[id] || {})[field] || []).indexOf(t.id) >= 0;
          });
          var used = inMap.filter(function (id) {
            return !!counts[id];
          });
          return {
            id: t.id,
            zh: t.zh,
            tagged: inMap.length,
            used_in_plans: used.length,
            gap: inMap.length === 0 ? "詞表有碼但 link_map 尚無掛載" : used.length === 0 ? "有掛載但本堂詩單尚未用過" : ""
          };
        })
        .filter(function (g) {
          return g.gap;
        });
    }

    return {
      plan_count: (plans || []).length,
      song_rows_with_id: Object.keys(counts).length,
      frequent: frequent.slice(0, 15),
      never_used_tagged: never.slice(0, 20),
      theme_gaps: gapFor(themeTerms, "themes"),
      season_gaps: gapFor(seasonTerms, "seasons"),
      note: "僅統計本機 worship_sunday_plan_v1；建議池只含已標籤曲目。缺口≠全曲庫真相。"
    };
  }

  function readySuggest(pageHref) {
    var api = P();
    if (!api) return Promise.reject(new Error("WorshipSundayPlan missing"));
    return Promise.all([api.loadLinkMap(pageHref), loadVocab(pageHref)]).then(function (pair) {
      return { linkMap: pair[0] || {}, vocab: pair[1] || {} };
    });
  }

  win.WorshipSuggest = {
    loadVocab: loadVocab,
    suggestHymns: suggestHymns,
    suggestForSermon: suggestForSermon,
    themesFromText: themesFromText,
    loadSeasonTemplates: loadSeasonTemplates,
    listSeasonTemplates: listSeasonTemplates,
    metaHintsForHymn: metaHintsForHymn,
    seasonIdToZh: seasonIdToZh,
    checkPlanConflicts: checkPlanConflicts,
    computePlanStats: computePlanStats,
    readySuggest: readySuggest,
    seasonToId: seasonToId,
    slotToId: slotToId
  };
})(window);
