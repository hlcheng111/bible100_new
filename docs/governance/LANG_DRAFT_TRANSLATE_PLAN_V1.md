# 語言三檔＋各模組泛譯暫譯工程規劃 V1

**日期**：2026-12-02（Asia/Hong_Kong）  
**狀態**：T01／T02／T03（落地產生器＋本機 apply）已交付；公網不自動寫檔

## 產品目標

1. **頂欄／側欄**：四語認路（中／EN／VI／ID）— chrome 級，不翻表單。  
2. **各模組資料頁**（如樂以載道）：可**泛譯暫譯**（機譯／擴充），標「非正式教材」。  
3. **教材與培訓**：走 **中文母本 → 泛譯草稿 → 人審 → Patch →（T03）`languages/<locale>/_from_patches/`**。

## 已落地

### LANG-TIER-01

| 項目 | 位置 |
|------|------|
| 頂欄「語言 ▾」三檔 | `index.html`（`hubLangMenu`） |
| 選單邏輯 | `js/b100_lang_menu.js` |
| 術語起步庫 | `config/i18n/glossary-church-v1.json` |

### LANG-TIER-02

| 項目 | 位置 |
|------|------|
| 共用抽取／快照／Patch | `js/b100_lang_draft.js` |
| URL＋快照透傳 | `js/b100_lang_menu.js` |
| 雙欄草稿台 | `help/translate.html` |
| 三欄校對＋Patch 下載 | `help/lang-review-desk.html` |
| Patch Schema v0 | `config/i18n/lang_patch.schema.v0.json` |
| 內容標記示範 | `hymn_management/practical_hymnology/landing.html` → `b100-translate-source` |

### LANG-TIER-03（本波）

| 項目 | 位置 |
|------|------|
| 瀏覽器落地產生器 | `help/lang-tier03-apply.html`（驗證 Patch → 下載 HTML） |
| 本機／CI 落地腳本 | `scripts/apply_lang_patch.py` |
| 預設落地區 | `languages/<locale>/_from_patches/` |
| 正式目錄（需旗標） | `--apply-official` → `languages/<locale>/pages/` |
| 測試 | `tests/test_lang_tier03_apply.py` |

**鐵律**：靜態公網**不會**自動寫伺服器檔；必須人下載／本機 apply 後再 FTP。仍要求 Patch `status=READY_FOR_PATCH` 且含 `actions_forbidden.write_languages_id`。

### 內容容器標記規範

1. **首選**：正文外包 `class="b100-translate-source"`（或 `data-b100-translate-source`）。  
2. **兜底 selector（依序）**：`main` → `article` → `[role=main]` → `.wrap` → `.content` → `#panel` → `.page-body` → `body`。  
3. **增量打標**，不強制一次改全站。

### 暫譯路徑 α

中文母本抽取 → Google／擴充參考 → 手貼／編輯草稿 → 校對台 → 下載 Patch JSON → **Tier‑03 產生 HTML** → FTP。  
**不做**站內自動 LLM；**不做**無 Patch 直寫 `languages/id`。

### Patch v0 鐵律

- `schema = bible100.lang_patch.v0`  
- 必須含 `actions_forbidden`（含 `write_languages_id`）  
- `deletion_declaration.deletes_assets = false`  
- 校對台只下載 Patch；T03 才產生靜態頁

## 雲端驗收（免 ?v=）

上傳新 `index.html` 後開：

1. `https://bible100.lovestoblog.com/index.html`（強刷／無痕）  
2. 語言 ▾ → 暫譯 ID → translate → 校對台 → 下載 Patch  
3. 開 `help/lang-tier03-apply.html` → 驗證 → 下載落地 HTML  
4. interconnect CI：`tests/test_church_interconnect_smoke.py --tier all` 須綠

`file://`：介面認路可用；fetch 母本常失敗，正式暫譯請用 HTTPS。

## 明確不做

- 公網自動寫入 `languages/*`  
- 側欄四語全面補齊  
- Next／Atoms 重建  
- 修改 modes／跑 `generate_config_embedded`（本波）

## 測試

```powershell
python tests/test_lang_menu_three_tiers.py
python tests/test_lang_translate_render.py
python tests/test_lang_review_patch_export.py
python tests/test_lang_tier03_apply.py
python tests/test_hub_chrome_i18n.py
python tests/test_index_v5_shell.py
python tests/test_church_interconnect_smoke.py --tier all
```

## FTP／鏡像

優先上傳：

- `index.html`
- `js/b100_lang_draft.js`
- `js/b100_lang_menu.js`
- `help/translate.html`
- `help/lang-review-desk.html`
- `help/lang-tier03-apply.html`
- `config/i18n/glossary-church-v1.json`
- `config/i18n/lang_patch.schema.v0.json`
- `hymn_management/practical_hymnology/landing.html`
- interconnect 補洞頁（`bible_study/workbench.html`、`bible_study/oia/index.html`、`church_ministry/dashboard_church_layout_v1.html`、`church_ministry/sidebar.html` 等）

本機有 `bible100_new_2` 時跑 `run_sync_cloud_mirror.bat`。
