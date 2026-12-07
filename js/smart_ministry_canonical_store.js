/**
 * Smart Ministry — Canonical 資料層 v1
 * 儲存鍵：bible100_smart_ministry_main
 * 規格：見 smart_ministry/docs/SMART_MINISTRY_DATA_RULES.md
 */
(function (global) {
    'use strict';

    var MAIN_KEY = 'bible100_smart_ministry_main';
    var MEMBER_KEY = 'memberSystemData';
    var LEGACY_SIMPLE = 'bible100_main';
    var LEGACY_PREFIX = 'bible100_smart_ministry_';
    var LEGACY_LINKING = 'smart_ministry_linking';
    var MIGRATION_FLAG = 'smart_ministry_canonical_migrated_v1';

    function nowIso() {
        return new Date().toISOString();
    }

    function uid(prefix) {
        return (prefix || 'id') + '_' + Date.now().toString(36) + '_' + Math.random().toString(36).slice(2, 9);
    }

    function safeParse(raw, fb) {
        try {
            return raw ? JSON.parse(raw) : fb;
        } catch (e) {
            return fb;
        }
    }

    function getChurchId() {
        try {
            if (typeof window !== 'undefined') {
                var params = new URLSearchParams(window.location && window.location.search ? window.location.search : '');
                return params.get('church_id') || window.CURRENT_CHURCH_ID || 'default';
            }
        } catch (e) {}
        return 'default';
    }

    function storageGet(key) {
        try {
            if (global.PersistenceProvider && typeof global.PersistenceProvider.getInstance === 'function') {
                return global.PersistenceProvider.getInstance().getItem(key);
            }
        } catch (e) {}
        warnStorageBypass('smart_ministry_get:' + key);
        return typeof localStorage !== 'undefined' ? localStorage.getItem(key) : null;
    }

    function storageSet(key, value) {
        try {
            if (global.PersistenceProvider && typeof global.PersistenceProvider.getInstance === 'function') {
                global.PersistenceProvider.getInstance().setItem(key, value);
                return;
            }
        } catch (e) {}
        warnStorageBypass('smart_ministry_set:' + key);
        if (typeof localStorage !== 'undefined') localStorage.setItem(key, value);
    }

    var _storageWarned = {};
    function warnStorageBypass(reason) {
        var key = String(reason || 'unknown');
        if (_storageWarned[key]) return;
        _storageWarned[key] = true;
        try { console.warn('[DataPolicy] fallback localStorage path:', key); } catch (e) {}
    }

    function emptyMain() {
        return {
            schema_version: 1.1,
            talents: [],
            talent_skill: [],
            ministry_assignment: [],
            ministries: [],
            assessments: [],
            worship_work_orders: [],
            meta: { updated_at: nowIso(), church_id: getChurchId() }
        };
    }

    function loadMain() {
        var raw = storageGet(MAIN_KEY);
        var data = safeParse(raw, null);
        if (!data || typeof data !== 'object') return emptyMain();
        if (!Array.isArray(data.talents)) data.talents = [];
        if (!Array.isArray(data.talent_skill)) data.talent_skill = [];
        if (!Array.isArray(data.ministry_assignment)) data.ministry_assignment = [];
        if (!Array.isArray(data.ministries)) data.ministries = [];
        if (!Array.isArray(data.assessments)) data.assessments = [];
        if (!Array.isArray(data.worship_work_orders)) data.worship_work_orders = [];
        if (data.schema_version == null) data.schema_version = 1;
        if (Number(data.schema_version) < 1.1) data.schema_version = 1.1;
        if (!data.meta) data.meta = {};
        if (!data.meta.church_id) data.meta.church_id = getChurchId();
        return data;
    }

    function saveMain(data) {
        data.meta = data.meta || {};
        data.meta.updated_at = nowIso();
        data.meta.church_id = data.meta.church_id || getChurchId();
        try {
            storageSet(MAIN_KEY, JSON.stringify(data));
            return true;
        } catch (e) {
            console.error('SmartMinistryCanonical save failed', e);
            return false;
        }
    }

    /**
     * 解析人才列上的主鍵：優先 talent_id（= member_id），否則用列 id
     */
    function resolveTalentId(row) {
        if (!row) return null;
        if (row.talent_id != null && row.talent_id !== '') return String(row.talent_id);
        if (row.member_id != null && row.member_id !== '') return String(row.member_id);
        if (row.id != null) return 'legacy_talent_' + String(row.id);
        return null;
    }

    // ---------- Public API ----------

    var SmartMinistryCanonical = {
        MAIN_KEY: MAIN_KEY,

        getStore: loadMain,
        saveStore: saveMain,

        loadTalentById: function (talentId) {
            var id = String(talentId);
            var m = loadMain();
            return m.talents.find(function (t) {
                return String(t.talent_id) === id || String(t.id) === id || resolveTalentId(t) === id;
            }) || null;
        },

        listTalents: function () {
            return loadMain().talents.slice();
        },

        /**
         * 建立或更新 canonical.talents；若表單含 member_id / 已存在會友則 talent_id 對齊會友
         * @param {Object} form — 至少 name；可含 talent_id, member_id, phone, gift, mbti, ...
         */
        saveOrUpdateTalent: function (form) {
            var m = loadMain();
            var tid = form.talent_id != null ? String(form.talent_id) : (form.member_id != null ? String(form.member_id) : null);
            if (!tid) {
                tid = uid('talent');
            }
            var existingIdx = m.talents.findIndex(function (t) {
                return String(t.talent_id) === tid || (form.id != null && String(t.id) === String(form.id));
            });
            var row = existingIdx >= 0 ? Object.assign({}, m.talents[existingIdx]) : {};
            Object.assign(row, form, {
                talent_id: tid,
                member_id: form.member_id != null ? String(form.member_id) : (form.memberId != null ? String(form.memberId) : tid),
                memberId: form.memberId != null ? String(form.memberId) : (form.member_id != null ? String(form.member_id) : tid),
                church_id: form.church_id || row.church_id || getChurchId(),
                updated_at: nowIso(),
                created_at: row.created_at || nowIso(),
                status: form.status || row.status || 'active'
            });
            if (row.id == null) row.id = tid;
            if (existingIdx >= 0) m.talents[existingIdx] = row;
            else m.talents.push(row);
            saveMain(m);
            return { success: true, talent_id: tid, record: row };
        },

        attachAssessmentToTalent: function (talentId, type, payload, summary) {
            var tid = String(talentId);
            var m = loadMain();
            var rec = {
                id: uid('asm'),
                talent_id: tid,
                church_id: getChurchId(),
                type: type,
                instrument_version: (payload && payload.instrument_version) || 'v1',
                scoring_version: (payload && payload.scoring_version) || 'v1',
                payload: payload || {},
                summary: summary || {},
                created_at: nowIso(),
                updated_at: nowIso()
            };
            m.assessments.push(rec);
            saveMain(m);
            try {
                if (global.ChurchDataBridge && typeof global.ChurchDataBridge.createGiftAssessmentSnapshot === 'function') {
                    global.ChurchDataBridge.createGiftAssessmentSnapshot({
                        church_id: rec.church_id,
                        member_id: rec.talent_id,
                        instrument_key: type || 'gift_assessment',
                        instrument_version: rec.instrument_version,
                        scoring_version: rec.scoring_version,
                        submitted_at: rec.created_at,
                        raw_answers: rec.payload || {},
                        normalized_scores: (rec.summary && rec.summary.scores) ? rec.summary.scores : {},
                        ai_summary: (rec.summary && rec.summary.ai_summary) ? rec.summary.ai_summary : '',
                        ai_model: (rec.summary && rec.summary.ai_model) ? rec.summary.ai_model : ''
                    });
                }
            } catch (e) {}
            return rec;
        },

        listAssessmentsForTalent: function (talentId) {
            var tid = String(talentId);
            return loadMain().assessments.filter(function (a) {
                return String(a.talent_id) === tid;
            });
        },

        /** 聖詩裝備（assessments.type = hymn_equipment）；每位 talent 保留最新一筆邏輯＝覆寫同 type */
        getHymnEquipment: function (talentId) {
            var tid = String(talentId || '');
            if (!tid) return null;
            var rows = loadMain().assessments.filter(function (a) {
                return String(a.talent_id) === tid && a.type === 'hymn_equipment';
            });
            if (!rows.length) return null;
            rows.sort(function (a, b) {
                return String(b.updated_at || b.created_at || '').localeCompare(String(a.updated_at || a.created_at || ''));
            });
            return rows[0];
        },

        saveHymnEquipment: function (talentId, payload, summary) {
            var tid = String(talentId || '');
            if (!tid) return { success: false, error: 'missing_talent_id' };
            var m = loadMain();
            var existingIdx = -1;
            m.assessments.forEach(function (a, i) {
                if (String(a.talent_id) === tid && a.type === 'hymn_equipment') existingIdx = i;
            });
            var pl = payload || {};
            var rec = {
                id: existingIdx >= 0 ? m.assessments[existingIdx].id : uid('asm'),
                talent_id: tid,
                church_id: getChurchId(),
                type: 'hymn_equipment',
                instrument_version: 'worship_v1',
                scoring_version: 'v1',
                payload: {
                    roles: Array.isArray(pl.roles) ? pl.roles : [],
                    theme_ids: Array.isArray(pl.theme_ids) ? pl.theme_ids : [],
                    season_ids: Array.isArray(pl.season_ids) ? pl.season_ids : [],
                    difficulty_max: pl.difficulty_max || 'unknown',
                    unit_done: Array.isArray(pl.unit_done) ? pl.unit_done : [],
                    notes: String(pl.notes || '')
                },
                summary: summary || { label: 'hymn_equipment' },
                created_at: existingIdx >= 0 ? m.assessments[existingIdx].created_at : nowIso(),
                updated_at: nowIso()
            };
            if (existingIdx >= 0) m.assessments[existingIdx] = rec;
            else m.assessments.push(rec);
            saveMain(m);
            return { success: true, record: rec };
        },

        listHymnEquipmentAll: function () {
            var m = loadMain();
            var byTalent = {};
            m.assessments.forEach(function (a) {
                if (a.type !== 'hymn_equipment') return;
                var tid = String(a.talent_id);
                var prev = byTalent[tid];
                if (!prev || String(a.updated_at || '') > String(prev.updated_at || '')) byTalent[tid] = a;
            });
            return Object.keys(byTalent).map(function (k) {
                return byTalent[k];
            });
        },

        listWorshipWorkOrders: function () {
            return loadMain().worship_work_orders.slice();
        },

        getWorshipWorkOrder: function (workOrderId) {
            var id = String(workOrderId || '');
            return (
                loadMain().worship_work_orders.filter(function (w) {
                    return String(w.work_order_id) === id;
                })[0] || null
            );
        },

        saveWorshipWorkOrder: function (order) {
            if (!order || !order.work_order_id) return { success: false, error: 'missing_work_order_id' };
            var m = loadMain();
            var rec = {
                work_order_id: String(order.work_order_id),
                title: String(order.title || ''),
                when: String(order.when || ''),
                plan_id: String(order.plan_id || ''),
                scene_id: String(order.scene_id || ''),
                roles_needed: Array.isArray(order.roles_needed) ? order.roles_needed.slice() : [],
                theme_hint_ids: Array.isArray(order.theme_hint_ids) ? order.theme_hint_ids.slice() : [],
                status: order.status || 'open',
                signups: Array.isArray(order.signups) ? order.signups : [],
                assignee_talent_ids: Array.isArray(order.assignee_talent_ids) ? order.assignee_talent_ids : [],
                allow_cross_help: !!order.allow_cross_help,
                notes: String(order.notes || ''),
                created_at: order.created_at || nowIso(),
                updated_at: nowIso()
            };
            var idx = -1;
            m.worship_work_orders.forEach(function (w, i) {
                if (String(w.work_order_id) === rec.work_order_id) idx = i;
            });
            if (idx >= 0) {
                rec.created_at = m.worship_work_orders[idx].created_at || rec.created_at;
                if (order.allow_cross_help == null && m.worship_work_orders[idx].allow_cross_help) {
                    rec.allow_cross_help = true;
                }
                m.worship_work_orders[idx] = rec;
            } else m.worship_work_orders.unshift(rec);
            saveMain(m);
            return { success: true, record: rec };
        },

        createWorshipWorkOrder: function (fields) {
            fields = fields || {};
            return this.saveWorshipWorkOrder({
                work_order_id: uid('wo'),
                title: fields.title || '崇拜服事工單',
                when: fields.when || '',
                plan_id: fields.plan_id || '',
                scene_id: fields.scene_id || '',
                roles_needed: fields.roles_needed || ['song_leader'],
                theme_hint_ids: fields.theme_hint_ids || [],
                status: 'open',
                signups: [],
                assignee_talent_ids: [],
                allow_cross_help: !!fields.allow_cross_help,
                notes: fields.notes || ''
            });
        },

        signupWorshipWorkOrder: function (workOrderId, talentId, role) {
            var tid = String(talentId || '');
            if (!tid) return { success: false, error: 'missing_talent_id' };
            var m = loadMain();
            var idx = m.worship_work_orders.findIndex(function (w) {
                return String(w.work_order_id) === String(workOrderId);
            });
            if (idx < 0) return { success: false, error: 'not_found' };
            var w = m.worship_work_orders[idx];
            if (w.status !== 'open') return { success: false, error: 'not_open' };
            w.signups = w.signups || [];
            var dup = w.signups.some(function (s) {
                return String(s.talent_id) === tid && String(s.role) === String(role || '') && s.status !== 'withdrawn';
            });
            if (dup) return { success: false, error: 'already_signed' };
            w.signups.push({
                talent_id: tid,
                role: String(role || ''),
                status: 'applied',
                at: nowIso()
            });
            w.updated_at = nowIso();
            m.worship_work_orders[idx] = w;
            saveMain(m);
            return { success: true, record: w };
        },

        setSignupStatus: function (workOrderId, talentId, role, status) {
            var m = loadMain();
            var idx = m.worship_work_orders.findIndex(function (w) {
                return String(w.work_order_id) === String(workOrderId);
            });
            if (idx < 0) return { success: false, error: 'not_found' };
            var w = m.worship_work_orders[idx];
            var hit = (w.signups || []).filter(function (s) {
                return String(s.talent_id) === String(talentId) && String(s.role) === String(role || '');
            })[0];
            if (!hit) return { success: false, error: 'signup_not_found' };
            hit.status = status;
            hit.reviewed_at = nowIso();
            if (status === 'confirmed') {
                w.assignee_talent_ids = w.assignee_talent_ids || [];
                if (w.assignee_talent_ids.indexOf(String(talentId)) < 0) {
                    w.assignee_talent_ids.push(String(talentId));
                }
            }
            w.updated_at = nowIso();
            m.worship_work_orders[idx] = w;
            saveMain(m);
            return { success: true, record: w };
        },

        /**
         * 試用：把分數最高的一位填進工單並標成已安排。
         * 只在按鍵時執行；只填第一個所需角色；可再到工單改。
         */
        trialAssignTopForWorshipWorkOrder: function (workOrderId) {
            var suggestions = this.suggestForWorshipWorkOrder(workOrderId);
            if (!suggestions.length) return { success: false, error: 'no_candidate' };
            var top = suggestions[0];
            var w0 = this.getWorshipWorkOrder(workOrderId);
            if (!w0) return { success: false, error: 'not_found' };
            if (w0.status && w0.status !== 'open') return { success: false, error: 'not_open' };
            var role = (w0.roles_needed && w0.roles_needed[0]) || (top.roles && top.roles[0]) || 'song_leader';
            var signed = this.signupWorshipWorkOrder(workOrderId, top.talent_id, role);
            if (!signed.success && signed.error !== 'already_signed') return signed;
            var confirmed = this.setSignupStatus(workOrderId, top.talent_id, role, 'confirmed');
            if (!confirmed.success) return confirmed;
            var rec = confirmed.record;
            rec.status = 'filled';
            var stamp = '試用已填入：' + (top.name || top.talent_id) + '（' + role + '）';
            rec.notes = rec.notes ? (rec.notes + '\n' + stamp) : stamp;
            var saved = this.saveWorshipWorkOrder(rec);
            if (!saved.success) return saved;
            return { success: true, record: saved.record, picked: top, role: role };
        },

        /** 從工單 when 字串推可服事時段碼（與裝備 available_slots 對齊） */
        _inferSlotsFromWhen: function (whenRaw) {
            var s = String(whenRaw || '').toLowerCase();
            var zh = String(whenRaw || '');
            var slots = [];
            var isSun =
                /主日|週日|周日|星期日|星期天/.test(zh) ||
                /\bsun(day)?\b/.test(s) ||
                /\b週?\s*日\b/.test(zh);
            var isSat = /週六|周六|星期六/.test(zh) || /\bsat(urday)?\b/.test(s);
            var isAm = /上午|早堂|早上|am\b|晨/.test(zh + s);
            var isPm = /下午|晚堂|晚上|傍晚|pm\b|夜/.test(zh + s);
            var isWeekdayEve = /平日|週一|週二|週三|週四|週五|周一|周二|周三|周四|周五/.test(zh);
            if (isSun && isAm) slots.push('sunday_am');
            if (isSun && isPm) slots.push('sunday_pm');
            if (isSun && !isAm && !isPm) {
                slots.push('sunday_am');
                slots.push('sunday_pm');
            }
            if (isSat) slots.push('saturday');
            if (isWeekdayEve) slots.push('weekday_eve');
            return slots;
        },

        /** 工找人：角色／主題＋可服事時段＋過往履歷；自動填入請另按 trialAssign */
        suggestForWorshipWorkOrder: function (workOrderId) {
            var self = this;
            var w = this.getWorshipWorkOrder(workOrderId);
            if (!w) return [];
            var equip = this.listHymnEquipmentAll();
            var talents = this.listTalents();
            var allOrders = this.listWorshipWorkOrders() || [];
            var nameOf = {};
            talents.forEach(function (t) {
                nameOf[String(t.talent_id)] = t.name || t.talent_id;
            });
            var needed = w.roles_needed || [];
            var themes = w.theme_hint_ids || [];
            var needSlots = self._inferSlotsFromWhen(w.when);
            var out = [];
            equip.forEach(function (eq) {
                var t = talents.filter(function (x) {
                    return String(x.talent_id) === String(eq.talent_id);
                })[0];
                if (t && (t.status === 'pause_service' || t.service_status === 'pause')) return;
                var mc = t && t.matching_constraints;
                if (typeof mc === 'string') {
                    try {
                        mc = JSON.parse(mc);
                    } catch (e) {
                        mc = {};
                    }
                }
                if (mc && mc.hard_stop) return;
                if (mc && mc.no_sunday_morning && needSlots.indexOf('sunday_am') >= 0) return;
                var pl = eq.payload || {};
                var roles = pl.roles || [];
                var score = 0;
                var reasons = [];
                needed.forEach(function (r) {
                    if (roles.indexOf(r) >= 0) {
                        score += 3;
                        reasons.push('角色:' + r);
                    }
                });
                themes.forEach(function (th) {
                    if ((pl.theme_ids || []).indexOf(th) >= 0) {
                        score += 2;
                        reasons.push('主題:' + th);
                    }
                });

                var avail = pl.available_slots || [];
                var flexible = avail.indexOf('flexible') >= 0 || !avail.length;
                if (needSlots.length && avail.length && !flexible) {
                    var hitSlot = needSlots.some(function (sl) {
                        return avail.indexOf(sl) >= 0;
                    });
                    if (hitSlot) {
                        score += 2;
                        reasons.push('時段對得上');
                    } else {
                        score -= 2;
                        reasons.push('時段可能不合');
                    }
                } else if (needSlots.length && flexible) {
                    if (!avail.length) reasons.push('未填可服事時段');
                    else reasons.push('時段彈性');
                } else if (!needSlots.length) {
                    reasons.push('工單未標時段');
                }

                var past = [];
                allOrders.forEach(function (wo) {
                    if (String(wo.work_order_id) === String(workOrderId)) return;
                    var confirmed = (wo.signups || []).some(function (s) {
                        return (
                            String(s.talent_id) === String(eq.talent_id) &&
                            s.status === 'confirmed'
                        );
                    });
                    var assigned =
                        (wo.assignee_talent_ids || []).indexOf(String(eq.talent_id)) >= 0;
                    if (confirmed || assigned) past.push(wo);
                });
                if (past.length) {
                    var sameRole = past.some(function (wo) {
                        return (wo.signups || []).some(function (s) {
                            return (
                                String(s.talent_id) === String(eq.talent_id) &&
                                s.status === 'confirmed' &&
                                needed.indexOf(s.role) >= 0
                            );
                        });
                    });
                    if (sameRole) {
                        score += 1;
                        reasons.push('有過往同類服事');
                    } else {
                        score += 1;
                        reasons.push('有過往服事履歷:' + past.length);
                    }
                    if (past.length >= 3) {
                        score -= 1;
                        reasons.push('近期服事較多請再核');
                    }
                } else {
                    reasons.push('尚無服事履歷');
                }

                if (score <= 0 && needed.length && reasons.indexOf('時段可能不合') < 0) return;
                if (score <= 0) {
                    score = 1;
                    if (reasons.indexOf('有聖詩裝備') < 0 && reasons.indexOf('時段可能不合') < 0) {
                        reasons.push('有聖詩裝備');
                    }
                }
                out.push({
                    talent_id: eq.talent_id,
                    name: nameOf[String(eq.talent_id)] || eq.talent_id,
                    score: score,
                    reasons: reasons,
                    roles: roles,
                    theme_ids: pl.theme_ids || [],
                    available_slots: avail,
                    past_count: past.length
                });
            });
            out.sort(function (a, b) {
                return b.score - a.score;
            });
            return out;
        },

        /** 以技能列陣列覆寫該人才之 talent_skill（canonical 唯一真相） */
        setTalentSkills: function (talentId, skillsArray) {
            var tid = String(talentId);
            var m = loadMain();
            m.talent_skill = m.talent_skill.filter(function (r) {
                return String(r.talent_id) !== tid;
            });
            (skillsArray || []).forEach(function (sk) {
                var skillId = sk.skill_id != null ? sk.skill_id : sk.id;
                m.talent_skill.push({
                    id: uid('ts'),
                    talent_id: tid,
                    church_id: getChurchId(),
                    skill_code: sk.skill_code || sk.code || String(skillId),
                    skill_name: sk.skill_name || sk.name || '',
                    skill_id_ref: skillId != null ? skillId : null,
                    category: sk.category || '',
                    level: sk.level || '',
                    source: sk.source || 'manual',
                    created_at: nowIso(),
                    updated_at: nowIso()
                });
            });
            saveMain(m);
            return { success: true, count: (skillsArray || []).length };
        },

        listTalentSkills: function (talentId) {
            var tid = String(talentId);
            return loadMain().talent_skill.filter(function (r) {
                return String(r.talent_id) === tid;
            });
        },

        /** 供配對頁：技能字串（canonical + 人才列上舊 skills_legacy） */
        getSkillsDisplayString: function (talentRow) {
            var tid = resolveTalentId(talentRow);
            if (!tid) return '';
            var parts = this.listTalentSkills(tid).map(function (r) {
                return r.skill_name || r.skill_code || '';
            }).filter(Boolean);
            if (parts.length) return parts.join(',');
            return (talentRow.skills_legacy || talentRow.skills || '') + '';
        },

        /** 單筆新增（與舊 UI 相容） */
        addTalentSkillLink: function (talentId, skillRow) {
            var tid = String(talentId);
            var m = loadMain();
            var skillId = skillRow.id != null ? skillRow.id : skillRow.skill_id;
            var dup = m.talent_skill.some(function (r) {
                return String(r.talent_id) === tid && String(r.skill_id_ref) === String(skillId);
            });
            if (dup) return { success: false, reason: 'duplicate' };
            m.talent_skill.push({
                id: uid('ts'),
                talent_id: tid,
                church_id: getChurchId(),
                skill_code: skillRow.skill_code || String(skillId),
                skill_name: skillRow.name || skillRow.skill_name || '',
                skill_id_ref: skillId,
                category: skillRow.category || '',
                level: skillRow.level || '',
                source: 'manual',
                created_at: nowIso(),
                updated_at: nowIso()
            });
            saveMain(m);
            return { success: true };
        },

        removeTalentSkillLink: function (talentId, skillIdRef) {
            var tid = String(talentId);
            var sid = String(skillIdRef);
            var m = loadMain();
            var before = m.talent_skill.length;
            m.talent_skill = m.talent_skill.filter(function (r) {
                if (String(r.talent_id) !== tid) return true;
                return String(r.skill_id_ref) !== sid;
            });
            saveMain(m);
            return { success: true, removed: before - m.talent_skill.length };
        },

        clearTalentSkills: function (talentId) {
            return this.setTalentSkills(talentId, []);
        },

        addMinistryAssignment: function (rec) {
            var m = loadMain();
            var row = Object.assign({
                id: uid('ma'),
                church_id: getChurchId(),
                status: 'proposed',
                source: 'rules_matching',
                created_at: nowIso(),
                updated_at: nowIso()
            }, rec);
            if (!row.talent_id || !row.ministry_id) {
                return { success: false, error: 'talent_id and ministry_id required' };
            }
            row.talent_id = String(row.talent_id);
            row.ministry_id = String(row.ministry_id);
            var dup = m.ministry_assignment.some(function (x) {
                return String(x.talent_id) === row.talent_id && String(x.ministry_id) === row.ministry_id;
            });
            if (dup) {
                return { success: false, duplicate: true };
            }
            m.ministry_assignment.push(row);
            saveMain(m);
            return { success: true, record: row };
        },

        listMinistryAssignments: function () {
            return loadMain().ministry_assignment.slice();
        },

        updateMinistryAssignmentById: function (assignmentId, patch) {
            var aid = String(assignmentId);
            var m = loadMain();
            var idx = m.ministry_assignment.findIndex(function (x) { return String(x.id) === aid; });
            if (idx < 0) return { success: false, error: 'not_found' };
            m.ministry_assignment[idx] = Object.assign({}, m.ministry_assignment[idx], patch || {}, { updated_at: nowIso() });
            saveMain(m);
            return { success: true, record: m.ministry_assignment[idx] };
        },

        /** 覆寫全部事奉配對（慎用） */
        setMinistryAssignments: function (rows) {
            var m = loadMain();
            m.ministry_assignment = (rows || []).map(function (r) {
                return Object.assign({ updated_at: nowIso() }, r);
            });
            saveMain(m);
            return { success: true, count: m.ministry_assignment.length };
        },

        listMinistriesCatalog: function () {
            return loadMain().ministries.slice();
        },

        upsertMinistryCatalog: function (ministryRow) {
            var m = loadMain();
            var mid = ministryRow.ministry_id != null ? String(ministryRow.ministry_id) : String(ministryRow.id);
            var idx = m.ministries.findIndex(function (x) {
                return String(x.ministry_id || x.id) === mid;
            });
            var row = Object.assign({}, ministryRow, {
                ministry_id: mid,
                id: ministryRow.id != null ? ministryRow.id : mid,
                updated_at: nowIso(),
                created_at: (idx >= 0 ? m.ministries[idx].created_at : null) || nowIso()
            });
            if (idx >= 0) m.ministries[idx] = row;
            else m.ministries.push(row);
            saveMain(m);
            return row;
        },

        /**
         * 一次性：合併 memberSystemData、bible100_main、legacy unified 表、smart_ministry_linking
         */
        migrateLegacyToCanonical: function (options) {
            options = options || {};
            if (!options.force && storageGet(MIGRATION_FLAG) === '1') {
                return { migrated: false, reason: 'already_done' };
            }

            var m = loadMain();
            var seenTalent = {};
            m.talents.forEach(function (t) {
                seenTalent[resolveTalentId(t)] = true;
            });

            // 1) memberSystemData → talents
            var memData = safeParse(storageGet(MEMBER_KEY), null);
            if (memData && Array.isArray(memData.members)) {
                memData.members.forEach(function (mem) {
                    var tid = String(mem.id);
                    if (seenTalent[tid]) return;
                    m.talents.push({
                        talent_id: tid,
                        id: tid,
                        name: mem.name || '',
                        gender: mem.gender,
                        contact: { phone: mem.phone, email: mem.email },
                        registration_source: 'memberSystemData',
                        gift: mem.gifts,
                        notes: '',
                        status: mem.status || 'active',
                        created_at: nowIso(),
                        updated_at: nowIso()
                    });
                    seenTalent[tid] = true;
                });
            }

            // 2) bible100_main simpleDB
            var simple = safeParse(storageGet(LEGACY_SIMPLE), {});
            var st = simple.talents && simple.talents.data ? simple.talents.data : [];
            st.forEach(function (t) {
                var tid = 'legacy_main_' + String(t.id);
                if (seenTalent[tid]) return;
                m.talents.push({
                    talent_id: tid,
                    id: tid,
                    name: t.name || '',
                    mbti: t.mbti,
                    gift: t.gift,
                    skills_legacy: t.skills,
                    registration_source: 'bible100_main',
                    created_at: t.createdAt || nowIso(),
                    updated_at: nowIso(),
                    status: 'active',
                    _legacy_simple_id: t.id
                });
                seenTalent[tid] = true;
            });
            var smin = simple.ministries && simple.ministries.data ? simple.ministries.data : [];
            smin.forEach(function (min) {
                var mid = String(min.id);
                if (m.ministries.some(function (x) { return String(x.ministry_id || x.id) === mid; })) return;
                m.ministries.push({
                    ministry_id: mid,
                    id: min.id,
                    name: min.name || '',
                    requires: min.requires,
                    urgency: min.urgency,
                    created_at: min.createdAt || nowIso(),
                    updated_at: nowIso()
                });
            });

            // 3) bible100_smart_ministry_talents
            var ut = safeParse(storageGet(LEGACY_PREFIX + 'talents'), []);
            if (Array.isArray(ut)) {
                ut.forEach(function (t) {
                    var tid = t.talent_id != null ? String(t.talent_id) : String(t.id);
                    if (!seenTalent[tid]) {
                        m.talents.push(Object.assign({}, t, {
                            talent_id: tid,
                            registration_source: t.registration_source || 'unified_legacy',
                            updated_at: nowIso()
                        }));
                        seenTalent[tid] = true;
                    }
                });
            }

            // 4) linking → talent_skill & ministry_assignment
            var linkData = safeParse(storageGet(LEGACY_LINKING), { links: {} });
            var links = linkData.links || {};
            Object.keys(links).forEach(function (k) {
                var L = links[k];
                if (!L || !L.type) return;
                if (L.type === 'talent_skill') {
                    var tsId = 'legacy_ts_' + k;
                    if (m.talent_skill.some(function (r) { return r.id === tsId; })) return;
                    var src = String(L.sourceId);
                    var tgt = String(L.targetId);
                    m.talent_skill.push({
                        id: tsId,
                        talent_id: src,
                        skill_id_ref: tgt,
                        skill_code: tgt,
                        skill_name: '',
                        source: 'migrated_linking',
                        created_at: L.createdAt || nowIso(),
                        updated_at: nowIso()
                    });
                }
                if (L.type === 'ministry_assignment') {
                    var maId = 'legacy_ma_' + k;
                    if (m.ministry_assignment.some(function (r) { return r.id === maId; })) return;
                    m.ministry_assignment.push({
                        id: maId,
                        talent_id: String(L.sourceId),
                        ministry_id: String(L.targetId),
                        ministry_name: '',
                        status: 'proposed',
                        source: 'migrated_linking',
                        metadata: L.metadata || {},
                        created_at: L.createdAt || nowIso(),
                        updated_at: nowIso()
                    });
                }
            });

            saveMain(m);
            try {
                storageSet(MIGRATION_FLAG, '1');
            } catch (e2) {}
            return { migrated: true, talents: m.talents.length, talent_skill: m.talent_skill.length, ministry_assignment: m.ministry_assignment.length };
        },

        exportAll: function () {
            return JSON.stringify(loadMain(), null, 2);
        },

        resolveTalentId: resolveTalentId
    };

    global.SmartMinistryCanonical = SmartMinistryCanonical;
})(typeof window !== 'undefined' ? window : this);
