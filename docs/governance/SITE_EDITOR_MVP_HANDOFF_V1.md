# Site Editor · 本機 MVP 收官交接（V1.1）

> **日期**：2026-12-02（Asia/Hong_Kong）  
> **碟上位置**：`bible100_new/tools/site_editor/`（**僅本機維護器**）  
> **本機啟動**：專案根 `run_site_editor.bat` → http://127.0.0.1:8090/tools/site_editor/index.html  
> **會友／上雲入口**：**沒有**——不上 lovestoblog、不進頂欄「工具總覽」公開卡  
> **站體驗真相（上雲零折騰）**：本機 `file:///…/bible100_new/index.html`；雲端 `https://bible100.lovestoblog.com/index.html`  
> **舊書籤**：`index_v5.html` 僅轉址到 `index.html`，匯報／驗收請寫 **index.html**

---

## 0. 一句總評（COO → CEO）

**已在 Git 重建 MVP，並通過自動測；工具永不進會友雲端包。第三方 AI 不必整套重測——你本機只抽驗 P0 資料夾權限即可。**

| 裁決 | 結論 |
|------|------|
| 本機 MVP 功能面 | **已重建入庫**（`tools/site_editor/` + `run_site_editor.bat`） |
| COO 自動測 | **已跑** `python3 tests/test_site_editor_mvp.py`（含 Node P0 單元＋HTTP 煙霧） |
| A) 工具進 lovestoblog 包 | **否**（`cloud_pack_4p8_exclude.txt` 已排除） |
| B) 用此工具改過的內容上雲 | **有條件可以**——走零折騰殼／內容包；驗收 **index.html** |
| 上雲後還要開 `127.0.0.1:8090`？ | **否** |
| 要你再找第三方 AI 全套重測？ | **不必**（見 §3） |

---

## 0B. FAQ（路徑 · 8090 · 零折騰）

### ERR_EMPTY_RESPONSE？

1. 先跑 `run_site_editor.bat`  
2. 確認資料夾 `tools/site_editor/` 存在（本版已入 Git）  
3. 端口 8090 被佔則關舊程序再開  

**不要**開 Cursor `molten/media-cache/downloads/…` 副本；那不是專案檔。

### 上雲零折騰（與本工具分離）

| 身份 | 怎麼開 | 8090 |
|------|--------|------|
| 會友／老師（雲端） | `https://bible100.lovestoblog.com/index.html` | **不要** |
| 本機驗收成品 | `file:///…/bible100_new/index.html` | **不要** |
| 你（維護者）改 HTML | `run_site_editor.bat` → 8090 | **只有改頁時** |

零折騰＝成套根入口（`index.html`＋`.htaccess`＋自動版戳）→ sync → FTP ZIP；**不**叫小白改 `?v=`、**不**叫會友開 localhost。

### 放哪？算「工具總覽」嗎？

| 層 | 答案 |
|----|------|
| 碟上 | `tools/site_editor/` |
| 啟動 | `run_site_editor.bat`（新分頁） |
| 工具總覽公開卡 | **不要**（僅備忘列「僅本機」） |
| 舊 `tools/html_editor.html` | 站內輕量編輯器，**不是** Site Editor |

---

## 1. 本版交付範圍（重建）

- 開啟即編輯示範頁（標「不寫入真實站」）
- 左欄搜尋／檔案列表；IndexedDB 記上次資料夾名／頁路徑（重開須再授權）
- 工具列：存檔、Undo、B/I/U、色／螢光、連結、插圖／影片、Word 貼上清文字、桌面／平板／手機預覽寬
- header／footer／nav 灰框鎖定；正文藍框可編
- 完整版 ↔ `mobile.html`；`guide.html` 八節
- 🧰 搜尋取代：先預覽 → 勾選 → 套用；取消不寫檔
- 補丁 `*.edits.json` 匯出／匯入；存檔可加備份備註 → `_edit_backup/`（勿 commit）
- iframe 內開啟：全屏提示改新分頁

### 明確不做（P2）

PWA、ZIP／OPFS 沙箱、Electron、CSS 助手、MD↔HTML 雙向。

---

## 2. P0 六項（自動測＋本機抽驗）

| # | 項目 | COO 自動測 | 你本機（Chrome） |
|---|------|------------|------------------|
| 1 | 示範頁隔離 | ✅ `assertNotDemoWrite('demo')` | 改示範頁 → 開真實夾 → 站檔無該改動 |
| 2 | 殼鎖定 | ✅ detect／strip | 示範頁灰框 header／footer／nav |
| 3 | 權限重開 | ✅ 文案＋IDB API 契約 | 關瀏覽器重開 → 再按「開啟資料夾」 |
| 4 | 搜尋取代 | ✅ preview／只套用 selected | 🧰 勾選前後對照 |
| 5 | 補丁／備份 | ✅ schema roundtrip | 匯出 json；存檔寫備註 |
| 6 | iframe 提示 | ✅ evaluate blocked | （可選）總站右欄硬塞連結應被擋 |

**放行：** 自動測綠＋你抽驗 #1／#3 過 → 可宣告本機 MVP 收官。

---

## 3. 要第三方 AI 重測嗎？

**建議：不必整套七身份重測。**

| 做法 | 何時 |
|------|------|
| **COO 自動測（已做）** | 每次改 `tools/site_editor/` |
| **你本機 5 分鐘抽驗** | 收官前（尤其資料夾授權 #3） |
| **第三方 AI 全套** | 僅當你不放心、或大改寫檔安全邏輯後 |

舊第三方報告的「未實機」問題，已由入庫＋自動測取代；再付額度整套重跑 CP 值低。

---

## 4. 上雲（A／B）＋零折騰

### A) 工具本身

**否。** exclude 已列 `tools/site_editor/`、`run_site_editor.bat`。

### B) 改過的內容

可以，條件：

1. 非示範垃圾進包  
2. 本機 `file:///…/index.html` 看受影響頁正常  
3. 走零折騰：`bible100_new` → sync → FTP ZIP → 驗收雲端 **index.html**（勿再叫改 `?v=`）

---

## 5. 自動測指令

```bash
python3 tests/test_site_editor_mvp.py
node tools/site_editor/tests/run_node_unit.js
```

本機 Windows：雙擊 `run_site_editor.bat`，開 Chrome 新分頁。

---

## 6. 開場句（新 chat 複製）

```
讀 docs/governance/SITE_EDITOR_MVP_HANDOFF_V1.md（V1.1）。
站入口是 index.html（零折騰）；Site Editor 僅本機 tools/site_editor/。
本輪：修 P0 或缺測項；不要拉 P2；工具永不進會友雲端包。
```

---

## 7. 與其他約定

| 檔 | 關係 |
|----|------|
| 上雲零折騰 rule／流程 | 殼包 SSOT；本工具排除在外 |
| `MULTI_AI_COLLAB_PIPELINE_V1.md` | 兩戶口；本檔＝模具收官 |
| `tools/html_editor.html` | 舊輕量編輯器，並存、不取代 |

**刻意不做：** 不把編輯器塞進雲端包；不以 `index_v5` 當驗收主入口；不重跑第三方全套除非你點名。

---

**版本**：V1.1 · 2026-12-02  
**狀態**：已重建＋自動測；待主人本機抽驗 #1／#3 後可宣告收官。
