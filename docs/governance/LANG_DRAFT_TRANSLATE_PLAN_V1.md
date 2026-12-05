# 語言三檔＋各模組泛譯暫譯工程規劃 V1

**日期**：2026-12-02（Asia/Hong_Kong）  
**狀態**：A（頂欄三檔）已落地；B（各頁暫譯）可雲端測；C（教材專頁閉環）規劃中  

## 產品目標

1. **頂欄／側欄**：四語認路（中／EN／VI／ID）— chrome 級，不翻表單。  
2. **各模組資料頁**（如樂以載道）：可**泛譯暫譯**（機譯／擴充），標「非正式教材」。  
3. **教材與培訓**：走 **中文母本 → 泛譯草稿 → 人審 → `languages/id/…` 專頁**。

## 已落地（A）

| 項目 | 位置 |
|------|------|
| 頂欄「語言 ▾」三檔 | `index.html`（`hubLangMenu`） |
| 選單邏輯 | `js/b100_lang_menu.js` |
| 文案 pack | `js/hub_chrome_i18n_pack.js` |
| 草稿譯啟動器 | `help/translate.html`（`url` + `tl` + `mode=draft`） |
| 校對工作台 | `help/lang-review-desk.html` |
| 術語起步庫 | `config/i18n/glossary-church-v1.json` |

### 三檔行為

| 檔 | 行為 | 正式？ |
|----|------|--------|
| ① 介面認路 | 切 `b100_ui_locale`，譯頂欄／第二列 chrome | 是（認路） |
| ② 本頁草稿譯 | 取右欄 `contentFrame` URL → 開翻譯啟動器 | **否**（暫譯） |
| ③ 去校對 | 開校對工作台 → HTML 編輯器／教材入口 | 人審後才正式 |

## 雲端驗收（可測）

1. 上傳本次變更後開：  
   `https://bible100.lovestoblog.com/index.html?v=20261202lang`  
2. 進入任意模組（例：樂以載道 landing）。  
3. 頂欄「語言 ▾」→「暫譯 EN／ID」→ 應帶入右欄 HTTPS 網址。  
4. 用「新分頁開原頁 + 擴充」或 Google 網頁版查看暫譯。  
5. 「去校對」→ 校對工作台說明與編輯器連結可用。

`file://`：機譯服務讀不到本地檔；草稿譯請用 HTTPS／localhost。介面認路（①）在 file:// 仍可用。

## 下一波工程（B／C）— 不做大搬家

### B1 各模組暫譯穩定性

- 右欄換頁後，選單仍帶**當前** URL（已做）。  
- 可選：內容頁腳加「草稿譯」小連結（呼叫同一啟動器）— 僅高流量模組。  
- **不做**：DOM 即時機翻當正式版、Google 浮層寫進全站。

### B2 側欄四語認路補齊

- 沿用 `b100_chrome_i18n` + 各模 pack（CM 已有前例）。  
- 一次一模組；禁止 silent 換他模側欄。

### C 教材閉環（Materials → `languages/id`）

對齊 `IMPLEMENTATION_SUPPLEMENT_V1`：

1. 抽中文母本字串／段落（先一章示範）。  
2. AI／人工產 `ai_translated` 草稿（對照 glossary）。  
3. 雙欄校對（左中右目標語）；通過 → `human_reviewed`。  
4. 寫入 `languages/id/…` 專頁；頁首標校對狀態。  
5. **禁止**未審機譯覆蓋母本或直接當正式課。

### 明確不做（本期）

- 整站改 Next.js／Atoms 重建。  
- Cloudflare HTMLRewriter 當主線（傷 USB／file://）。  
- 五方 Agent 巨流水線進 `.cursorrules`。

## 測試

```powershell
python tests/test_hub_chrome_i18n.py
python tests/test_index_v5_shell.py
python tests/test_lang_menu_three_tiers.py
```

## FTP／鏡像

改動檔（納入 cloud pack）：`index.html`、`js/b100_lang_menu.js`、`js/hub_chrome_i18n_pack.js`、`js/b100_chrome_i18n.js`（若有）、`help/translate.html`、`help/lang-review-desk.html`、`config/i18n/glossary-church-v1.json`。  
本機有 `bible100_new_2` 時跑 `run_sync_cloud_mirror.bat`；否則手動上傳上列路徑。
