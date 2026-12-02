# Site Editor · 本機 MVP 正式收官（V1.3）

> **日期**：2026-12-02（Asia/Hong_Kong）  
> **碟上位置**：`bible100_new/tools/site_editor/`（**僅本機維護器**）  
> **維護端一鍵**：雙擊 `SiteEditor一键开启.vbs` 或 `run_site_editor.bat`（瀏覽器自動開，**不必手打網址**）  
> **會友／上雲入口**：**沒有**——不上 lovestoblog、不進頂欄「工具總覽」公開卡  
> **站體驗真相（上雲零折騰）**：本機／雲端都開 **`index.html`**（`index_v5.html` 只是舊書籤轉址）

---

## 0. 一句總評（COO → CEO）

**正式收官。**  
CEO 裁定：只要 editor 能用，不再加測／不擴 scope。自動測（P0 單元＋HTTP 煙霧＋雲端 exclude）已全綠；合併進 `main` 後本輪結束。

| 裁決 | 結論 |
|------|------|
| 本輪狀態 | **正式收官** |
| A) 工具進雲 | **否** |
| B) 內容上雲 | **有條件**（file://／雲端 `index.html` 回歸＋人工審） |
| 再找第三方全套？ | **不必** |
| P2 | **凍**（PWA／ZIP／Electron／CSS 助手／MD↔HTML） |

---

## 0A. 「零折騰」有兩層——不要混

| 層 | 誰 | 怎麼開 | 要不要記 8090 |
|----|-----|--------|----------------|
| **上雲／看站零折騰** | 會友、老師、驗收站體驗 | 只開 `index.html`（本機 file:// 或 lovestoblog） | **不要** |
| **維護端一鍵** | 只有你改 HTML 時 | 雙擊 `SiteEditor一键开启.vbs`（或 bat） | **不要手打**；程式自動開瀏覽器 |

為什麼維護還要本機 HTTP？Chrome「選資料夾／寫檔」API **不允許**在裸 `file://` 下完整授權。這是**維護例外**，不是會友流程，也**不是**上雲產品的一部分。

正確維護地址（由一鍵自動開）：`http://127.0.0.1:8090/tools/site_editor/index.html`  
**不是** `file:///…/tools/site_editor/index.html`。

---

## 1. 本版交付

- 示範頁隔離、殼鎖定、搜尋取代（預覽→勾選→套用）、補丁／備份備註、iframe 新分頁提示、手機輕量、guide 八節  
- 一鍵 vbs／bat（先起服、等就緒、再開瀏覽器）  
- 雲端 exclude：`tools/site_editor/`、`run_site_editor.bat`、`SiteEditor一键开启.vbs`

### 不做（P2）

PWA、ZIP 沙箱、Electron、CSS 助手、MD↔HTML。

---

## 2. 抽測對照（收官證據）

| # | 項 | 自動測 | 收官依據 |
|---|-----|--------|----------|
| 1 | 示範不寫真實站 | ✅ P0-1 | 已過；不再加測 |
| 3 | 存檔後重開仍在 | ✅ 寫檔／補丁契約＋煙霧 | CEO：能用即收；本機實機若要可自行抽 |
| 9 | 關瀏覽器再授權 | ✅ 文案契約 | 同上 |
| 10 | iframe→新分頁（`index.html` 右欄） | ✅ P0-6 | 已過；不再加測 |

紅線仍守：工具永不進雲；header／footer／導覽防誤改；無敏感／PII 外送。

---

## 3. 上雲

- **A 工具：否**  
- **B 內容：有條件** → 驗收 `index.html`（零折騰殼包），勿 `?v=` 折騰會友

---

## 4. 自動測

```bash
python3 tests/test_site_editor_mvp.py
```

2026-12-02 結果：`RESULT: OK — site_editor MVP smoke`（含 HTTP 煙霧）。

---

## 5. 本機怎麼開（維護用，一句）

雙擊：`SiteEditor一键开启.vbs`  
→ 自動開 `http://127.0.0.1:8090/tools/site_editor/index.html`

或：本機／`file://` 打開總站 `index.html` 後，頂欄品牌旁低調 **✎**（雲端外人看不到；亦可 `?se=1`）。

合併後本機若尚未有檔：`git pull origin main`。

---

**版本**：V1.3 · 2026-12-02  
**狀態**：**正式收官**（CEO：能用即收／不再測／不擴 scope）
