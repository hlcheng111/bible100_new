# Site Editor · 本機 MVP 收官交接（V1）

> **日期**：2026-12-02（Asia/Hong_Kong）  
> **碟上位置（約定）**：`bible100_new/tools/site_editor/`（**僅本機維護器**）  
> **本機啟動**：專案根 `run_site_editor.bat` → 瀏覽器開 http://127.0.0.1:8090/tools/site_editor/index.html  
> **會友／上雲入口**：**沒有**——不上 lovestoblog、不進頂欄「工具總覽」公開卡  
> **相關 chat**：Bible_new Project（BN-3）https://cursor.com/agents/bc-34bfd149-d7bf-45e0-be0a-4d014a47fc52  
> **工作 Agent（曾交付）**：`bc-d66f0cb5-5afb-4eee-8cff-7192a89775db`（HTML WYSIWYG editor progress）

---

## 0. 一句總評（COO → CEO）

**收官候選，尚未正式宣告收官；工具本身永不進會友雲端包。**

| 裁決 | 結論 |
|------|------|
| 本機 MVP 功能面 | 候選（交付方報 Node 41/41、瀏覽器 38/38、連結檢查 0 缺失；小白＋專業雙視角報告已交） |
| 本雲端 Agent 能否代跑 6 項 P0 | **不能**——截至本檔寫作時，`tools/site_editor/` **不在 GitHub／本雲端 checkout**（code search `total_count=0`；本機 `127.0.0.1:8090` 不可達） |
| A) 工具進 lovestoblog 包 | **否**（永遠僅本機維護器） |
| B) 用此工具改過的內容上雲 | **有條件可以**——須完成本檔 §2 六項實機勾選＋commit＋`file://` 回歸 |
| 上雲後還要開 `127.0.0.1:8090`？ | **否**（見 §0B） |

---

## 0B. FAQ（ERR_EMPTY_RESPONSE · 8090 · 放哪）

### 為什麼開 `http://127.0.0.1:8090/...` 出現 ERR_EMPTY_RESPONSE？

常見三因（依序自查）：

1. **本機 HTTP 沒在跑**——須先雙擊／執行 `run_site_editor.bat`（或等價腳本）；關掉後 8090 會空回應。  
2. **資料夾不在本機工作樹**——GitHub／本雲端 checkout **至今沒有** `tools/site_editor/`（仍只在曾交付的本機工作區、未 commit）。沒有檔＝伺服器也沒東西可送。  
3. **端口被佔／腳本崩潰**——任務管理員看是否有 python／npx 在聽 8090；關掉舊程序再重跑 bat。

**對照：** 倉庫裡現有的舊編輯器是 `tools/html_editor.html`（可經總站／說明開啟）；**不是** Site Editor。

### 約定：上雲後，會友／日常用不需要 `http://127.0.0.1:8090`

| 身份 | 怎麼開站 | 要不要 8090 |
|------|----------|-------------|
| 會友／老師看站（雲端） | `https://bible100.lovestoblog.com/index_v5.html` | **不要** |
| 本機驗收成品 | `file:///…/bible100_new/index_v5.html` | **不要**（站體驗真相） |
| **你（維護者）改 HTML** | 本機先跑 `run_site_editor.bat` → 8090 | **只要改頁時要**；改完關伺服器即可 |

8090＝**維護時臨時本機伺服器**，不是上雲產品的一部分。會友永遠不該被要求開 localhost。

### Site Editor 放哪？算「工具總覽」嗎？

| 層 | 答案 |
|----|------|
| **碟上路徑** | `tools/site_editor/`（與 `tools/html_editor.html` 同屬 tools 夾） |
| **啟動方式** | 根目錄 `run_site_editor.bat`（新分頁；勿塞進 `index_v5` 右欄當日常入口） |
| **頂欄「工具總覽」公開卡** | **不要**做成會友可點的雲端入口 |
| **維護者備忘** | 可在 `help/tools-overview.html`／`docs/TOOLS_AND_ENTRY_REFERENCE.md` 加一行「僅本機 · 跑 bat · 勿上雲」——**純說明、不連會友可點的雲端 URL** |
| **雲端包** | `config/cloud_pack_4p8_exclude.txt` 已預列 `tools/site_editor/`、`run_site_editor.bat` |

舊「工具總覽」裡的 **HTML 編輯器**＝`tools/html_editor.html`（輕量、站內可開）。**Site Editor**＝下一世代本機維護器，**另路徑、另啟動、不上雲**。

---

## 1. 已知交付範圍（來源：BN-3 交付摘要，非本 Agent 重跑）

### 已報完成（本機未 commit 時）

- 開啟即進 Word 式編輯（非說明牆）；示範頁可改且標「不寫入真實站」
- 左欄：搜尋／最近／資料夾樹；記住上次資料夾／頁面
- 工具列：存檔、Undo、B/I/U、色／螢光、連結、換圖、Word 貼上、插圖／插影片等
- header／footer／導覽：灰框鎖定＋提示；正文藍框可編
- 完整版 ↔ 手機輕量版互跳；桌面／平板／手機預覽
- 🧰：搜尋取代（先預覽再勾選）、補丁匯入、審核報告、備份備註
- 教學頁 `guide.html`（約 8 節）
- iframe 殼內開啟：提示改新分頁（交付宣稱）
- IndexedDB 未釋放卡住：已修（交付宣稱）

### 明確下一階段（不列本輪失敗）

PWA、ZIP／OPFS 沙箱、Electron、CSS 助手、MD↔HTML 雙向。

### 治理紅線

- 站體驗收真相仍是 `file:///…/index_v5.html`；本工具例外需本機 HTTP。
- 不可破壞全站殼／`data-b100-nav`／鏡像雙軌；內容上雲走 sync→ZIP→FileZilla，**不**把編輯器當會友入口。

---

## 2. P0 六項實機勾選表（CEO／同工在本機勾）

> 環境：Windows · Chrome／Edge · `C:\Users\hlche\.cursor\bible100_new` · `run_site_editor.bat`  
> 本雲端 Agent：**全部列「待本機勾」**（無源碼／無 8090）。

| # | 項目 | 怎麼算過 | 本機結果 | 證據（截圖／一句） |
|---|------|----------|----------|-------------------|
| 1 | 示範頁隔離 | 未開資料夾時改示範頁；開真實資料夾後該改動**不**出現在任何站檔 | ☐ 過 ☐ 不過 | |
| 2 | 殼鎖定 | 開含 `<header>`／`<footer>`／導覽之頁；灰框／強警告；點擊不可當正文亂改 | ☐ 過 ☐ 不過 | |
| 3 | 權限重開 | 關瀏覽器重開；資料夾權限重授後能回到可編狀態或清楚提示再授權 | ☐ 過 ☐ 不過 | |
| 4 | 搜尋取代 | 🧰 全站搜尋：先預覽差異 → **勾選後才**套用；取消不寫檔 | ☐ 過 ☐ 不過 | |
| 5 | 補丁／備份 | 匯出 `*.edits.json`、再匯入；備份可加備註且可追溯 | ☐ 過 ☐ 不過 | |
| 6 | iframe 提示 | 自 `index_v5` 右欄／殼內開編輯器時，提示或強制新分頁（權限才完整） | ☐ 過 ☐ 不過 | |

**放行規則：** 六項皆 ☐ 過 → 才可：

1. 本機 `git status` 確認 `tools/site_editor/` 出現  
2. **單獨 commit**（訊息建議：`tools: Site Editor 本機 MVP 收官候選`）  
3. 介面＋`guide.html` 雙重標「僅本機維護工具／勿當會友雲端入口」  
4. 正式宣告「本機 MVP 功能收官」

任一 ☐ 不過 → 只修該項，不宣告收官、不上內容雲（若該項影響寫檔安全）。

---

## 3. 第三方雙報告合併裁決（已採）

| 來源 | 採納 |
|------|------|
| 報告甲（偏嚴、多「未驗證」） | 未實機＝不能當綠燈；先跑 §2 |
| 報告乙（功能面偏樂觀） | 工具永不進雲；內容有條件上雲；範圍凍結 P2 |

**下一刀（只推一個）：** 完成本檔 §2 六勾 → 再 commit。不要同時開 PWA／Electron。

---

## 4. 上雲（A／B）

### A) 工具本身進雲端包

**否。**  
條件：維持 Local-Only；雲端鏡像 exclude 或文件註明「維護工具不上傳／不上首頁」。若未來要「雲端版編輯器」，另開專案＋安全稽核，不在本 MVP。

### B) 用此工具改過的內容包上雲

**有條件可以。** 放行條件：

1. §2 六項全過，且該次改動有備份備註／補丁可追溯  
2. 無人審示範頁／測試垃圾進內容包  
3. `file://` 打開受影響頁：殼、側欄、相對路徑正常  
4. 走既有 `bible100_new` → sync → FTP ZIP（零折騰殼策略若已落地則沿用）；**內容包勿誤帶半套殼**

---

## 5. 為何本 Agent 無法代跑（給協調用）

| 檢查 | 結果 |
|------|------|
| 路徑 `tools/site_editor/`（本 checkout） | 不存在 |
| GitHub code search `site_editor` @ `hlcheng111/bible100_new` | `total_count=0`（預設分支無此碼） |
| `http://127.0.0.1:8090/...`（本雲端 VM） | 不可達 |
| 遠端 branches | `main`／既有 cursor 分支均無 Site Editor 專支可見 |

→ 程式仍在**主人本機工作樹且未進 Git**。交接優先動作是 **本機勾 §2 → commit 進 Git**，之後雲端 Agent 才能代跑自動測／補 P0。

---

## 6. 本機 commit 前最小檔案預期（供 `git status` 對照）

主人本機預期會出現（名稱以實況為準）：

- `tools/site_editor/`（`index.html`、`guide.html`、assets、測試等）
- 可能：`run_site_editor.bat`（若在根或 tools）
- **不要**把 `_edit_backup/`、本機 edits 垃圾、含 PII 的試改頁打進 commit

排除：`data/`、大媒體、`.env`、credentials（站規）。

---

## 7. 開場句（新總協調／Site Editor chat 複製）

```
讀 docs/governance/SITE_EDITOR_MVP_HANDOFF_V1.md。
本輪只做：§2 六項本機勾選結果入檔（或修不過的那一項）。
工具永不進會友雲端包。未六勾全過不宣告收官。
```

---

## 8. 與其他約定

| 檔 | 關係 |
|----|------|
| `MULTI_AI_COLLAB_PIPELINE_V1.md` | 工具路由／兩戶口；本檔＝Site Editor 收官閘門 |
| 聖詩學三線（模具／111+／上雲） | Site Editor＝「模具」線；上雲零折騰屬殼包，與此工具本體分離 |
| `bible100-collaboration` | 產品默契；本檔為專題交接 |

**刻意不做：** 不在無源碼狀態假裝已重跑 6 項；不重建整套編輯器；不把 P2 拉進本輪。

---

**版本**：V1 · 2026-12-02  
**狀態**：交接已寫；§2 待主人本機勾選後可升 V1.1（勾選結果表填實）並宣告收官。
