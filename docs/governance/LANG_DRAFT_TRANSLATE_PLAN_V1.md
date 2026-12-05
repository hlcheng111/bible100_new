# 語言三檔＋各模組泛譯暫譯工程規劃 V1

**日期**：2026-12-02（Asia/Hong_Kong）  
**狀態**：A（T01）已交付；**LANG-TIER-02（整包輕量）** 本波落地；C／T03 專頁落地仍封控  

## 產品目標

1. **頂欄／側欄**：四語認路（中／EN／VI／ID）— chrome 級，不翻表單。  
2. **各模組資料頁**（如樂以載道）：可**泛譯暫譯**（機譯／擴充），標「非正式教材」。  
3. **教材與培訓**：走 **中文母本 → 泛譯草稿 → 人審 → Patch →（T03）`languages/id/…` 專頁**。

## 已落地

### LANG-TIER-01（PR#8）

| 項目 | 位置 |
|------|------|
| 頂欄「語言 ▾」三檔 | `index.html`（`hubLangMenu`） |
| 選單邏輯 | `js/b100_lang_menu.js` |
| 術語起步庫 | `config/i18n/glossary-church-v1.json` |

### LANG-TIER-02（本波 · 整包輕量）

| 項目 | 位置 |
|------|------|
| 共用抽取／快照／Patch | `js/b100_lang_draft.js` |
| URL＋快照透傳 | `js/b100_lang_menu.js`（`src`／`target_lang`／`title`／`warn`） |
| 雙欄草稿台 | `help/translate.html`（抽取、水印、glossary、送校對） |
| 三欄校對＋Patch 下載 | `help/lang-review-desk.html` |
| Patch Schema v0 | `config/i18n/lang_patch.schema.v0.json` |
| 內容標記示範 | `hymn_management/practical_hymnology/landing.html` → `b100-translate-source` |

### 內容容器標記規範

1. **首選**：正文外包 `class="b100-translate-source"`（或 `data-b100-translate-source`）。  
2. **兜底 selector（依序）**：`main` → `article` → `[role=main]` → `.wrap` → `.content` → `#panel` → `.page-body` → `body`。  
3. 兜底時 translate 頁提示 `AUTO_EXTRACT_NO_CONTENT_MARKER`／`NO_CONTENT_MARKER`。  
4. **增量打標**，不強制一次改全站。

### 暫譯路徑 α（本期）

中文母本抽取 → Google／擴充參考 → 手貼／編輯草稿 → 校對台 → **下載 Patch JSON**。  
**不做**站內自動 LLM 引擎；**不做**自動寫入 `languages/id`。

### Patch v0 鐵律

- `schema = bible100.lang_patch.v0`  
- 必須含 `actions_forbidden`（含 `write_languages_id`）  
- `deletion_declaration.deletes_assets = false`（譯文新增／修訂）  
- 校對台只下載檔案；不碰 manifest、不跑 `generate_config_embedded`

## 雲端驗收（T02）

版本參數：`?v=20261202lang_tier02`

1. `https://bible100.lovestoblog.com/index.html?v=20261202lang_tier02`  
2. 開樂以載道 landing →「語言 ▾」→「暫譯 ID」  
3. translate：見母本抽取、DRAFT 水印、可編輯草稿、可送校對台  
4. 校對台：三欄 → 填 asset_id → 下載 Patch JSON  
5. 確認 Patch 含 `write_languages_id` 禁止項，且無自動落地

`file://`：① 介面認路可用；② 依賴 iframe 快照（fetch 常失敗）；正式暫譯測請用 HTTPS。

## Tier‑03（只規劃，不實作）

Patch 經 Gate／人審放行後：生成／更新 `languages/id/…`、資產列與 checksum。  
**禁止**繞過 Patch 直接寫譯文資產。

## 明確不做（T02）

- 自動落地 `languages/id`  
- 側欄四語全面補齊  
- Next／Atoms 重建、Cloudflare HTMLRewriter 當主線  
- 修改 modes／跑 `generate_config_embedded`

## 測試

```powershell
python tests/test_lang_menu_three_tiers.py
python tests/test_lang_translate_render.py
python tests/test_lang_review_patch_export.py
python tests/test_hub_chrome_i18n.py
python tests/test_index_v5_shell.py
```

## FTP／鏡像

優先上傳：

- `index.html`
- `js/b100_lang_draft.js`
- `js/b100_lang_menu.js`
- `help/translate.html`
- `help/lang-review-desk.html`
- `config/i18n/glossary-church-v1.json`
- `config/i18n/lang_patch.schema.v0.json`
- `hymn_management/practical_hymnology/landing.html`

本機有 `bible100_new_2` 時跑 `run_sync_cloud_mirror.bat`。
