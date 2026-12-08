# 崇拜詩單編輯器 · 多步嚮導體驗改造計劃 V1

> 狀態：**已落地（2026-12-06）** · 追加同工／進階雙視野  
> 範圍：僅 `church_ministry/modules/worship/worship-set-editor.html` 的**流程體驗**  
> 對齊：已封存的崇拜線穩定基線（階段 1～4 功能不變）  
> 雙視野：預設 `view-staff` 隱藏 `.admin-only`（plan_id／遷移／契約／跨堂等）；勾選「顯示進階與管理資訊」才放出。偏好鍵 `worship_editor_view_mode_v1`。

---

## 1. 目標與非目標

### 目標

把「平攤多卡片」改成**一條主線故事**，小白 4 步內完成：建本場 → 拿建議／模板 → 調詩單 → 發工單／匯出。

### 非目標（硬邊界）

| 禁止 | 說明 |
|------|------|
| 不改底層 JS API | `ae_worship_sunday_plan.js`／`ae_worship_suggest.js`／`ae_worship_cross_church.js`／`smart_ministry_canonical_store.js` **函式簽名與行為不變** |
| 不改資料 schema | `worship_sunday_plan_v1`、詞表、link_map、工單／跨堂鍵 **欄位不變** |
| 不改業務規則 | 建議仍可忽略；衝突仍只提示；不自動寫中央庫；不強制派工 |
| 不新造第二套編輯器頁 | 只重組**同一頁** DOM／CSS／薄包裝腳本 |
| 不做跨頁 SPA 框架 | 不加 React／路由庫 |

---

## 2. 主線四步（固定）

| 步 | 名稱 | 對應現有區塊（搬移／包一層，不重寫邏輯） | 使用者完成條件（UX 判定，非新欄位） |
|----|------|------------------------------------------|--------------------------------------|
| **1** | 建立崇拜本場 | 詩單列表＋`editorCard` 欄位（日期｜節期｜經文｜主題｜負責人｜講題｜儲存） | 有 `current` 且已按過儲存，或至少填了日期／主題之一並儲存 |
| **2** | 取得詩建議／套用模板 | `suggestCard`＋`sermonCard`＋`templateCard` | 可跳過；有建議加入或套用模板，或使用者按「略過，自己選詩」 |
| **3** | 調整詩單 | `songsCard`＋衝突盒＋備註 | 詩歌列 ≥1，或明確「本場無歌（僅存草稿）」 |
| **4** | 發工單／匯出 | `btnExport`／投影／`btnWorkOrder`＋匯出區 | 匯出過或開過工單深鏈，或按「稍後再做」完成嚮導 |

文案每步固定一句：**「以下為建議／範本，可自行修改；系統不強制。」**

---

## 3. 狀態指示器（本場進度）

在頁頂（hero 下）固定一條：

```text
草稿 → 已排好 → 已發工單
```

| 顯示狀態 | 推導規則（只讀現有 plan，不新增 schema） |
|----------|------------------------------------------|
| **草稿** | 有 plan；`songs.length === 0` 或 `status === 'draft'` 且無匯出／工單動作紀錄 |
| **已排好** | `songs.length ≥ 1`（或使用者在步 3 確認保留空歌單以外的完成） |
| **已發工單** | 本頁 session 內點過「開崇拜工單」；或 `note`／既有欄位無法可靠判斷時，**僅以本頁 session 旗標**（`sessionStorage` 可選）— **不寫入 plan canonical** |

說明：若要坚持「重整後仍記得已發工單」，可用極薄 `sessionStorage` 鍵 `worship_editor_ux_flags_v1`（**非**詩單真相）；**禁止**為此改 `worship_sunday_plan_v1`。

`status` 下拉（draft／used／archived）維持原樣，與指示器並存、不互相覆寫。

---

## 4. 資訊架構（同一頁）

```text
[麵包屑] A／F → 崇拜詩單編輯
[返回] 明顯按鈕 → dept_A_worship / dept_F_hymns
[狀態條] 草稿 → 已排好 → 已發工單
[步驟條] ① 本場  ② 建議／模板  ③ 調詩單  ④ 工單／匯出   + 上一步／下一步

主流程區（預設展開）
  └─ 僅顯示「目前步驟」內容（他步摺疊為摘要列）

輔助工具（預設摺疊 <details>）
  ├─ 本堂詩單統計（3.2）
  ├─ 契約／Roadmap 連結
  ├─ 遷移舊播放列表
  └─ 跨教會／反饋／場景殼捷徑（可選連結列）
```

**空狀態：** 無任何 plan 時，隱藏步驟 2～4，中央大卡片：

> 還沒有本場，請先建立崇拜本場  
> ［＋ 新建本場］［載入示範］

---

## 5. 實作策略（薄改）

| 層 | 做法 |
|----|------|
| HTML | 用 wrapper：`#wizardShell`、`#step1`…`#step4`、`#auxTools`；**保留既有 `id`**（`editorCard`、`btnSuggest`…）以免大改腳本 |
| CSS | 步驟條、狀態點、空狀態、`<details>`、按鈕 `:disabled`／`.is-loading`、成功／錯誤 toast 區 |
| JS | 頁內新增 **僅 UI** 的 `wizard` 小區塊（同檔底部 IIFE 內）：`goStep(n)`、`refreshChrome()`、綁「下一步」；**呼叫既有** `saveCurrent`／`runSuggest`／`applyTemplate`／`addHymn`／既有 click handlers，不複製業務 |
| Loading | 對已是 Promise 的路徑（`ensureSuggestData`、`loadTemplates`、`loadHymns`）包一層按鈕 `disabled`＋短文「載入中…」；無新 API |
| 錯誤 | 沿用 `.msg.err`；空 talent／無 plan 等既有提示統一放到步驟腳註 |

### 明確不重寫

- `WorshipSundayPlan.*`、`WorshipSuggest.*` 全部照舊  
- 選詩搜尋、衝突、統計、模板套用、工單深鏈 URL 不變  

---

## 6. 文案原則（小白）

- 步驟標題任務式，例如「① 先建立這一場崇拜」  
- 禁用工程首屏：「canonical」「schema」「localStorage」放到輔助摺疊  
- 建議／模板旁固定灰字：「只是建議，可自行修改」  
- 衝突黃標維持：「可仍保留，請策劃確認」  

---

## 7. 驗收門檻

1. 無 plan → 只見空狀態＋新建／示範；不露出一堆隱藏失敗的卡片。  
2. 四步可前進／後退；跳步不丟已填資料（同一 `current`）。  
3. 步 2 建議／模板行為與改前一致（同一按鈕、同一 API）。  
4. 步 4 匯出／開工單深鏈與改前一致。  
5. 輔助工具預設摺疊；統計仍可用。  
6. 麵包屑＋返回 A／F 一屏內可見。  
7. **回歸：** 儲存後 `localStorage` 詩單結構與改前相容；不寫新業務鍵進 plan。  
8. file:// 可操作（模板內嵌後備仍在）。

---

## 8. 檔案清單（實作時）

| 檔案 | 動作 |
|------|------|
| `modules/worship/worship-set-editor.html` | 主改：結構包裝＋CSS＋wizard UI JS |
| `docs/WORSHIP_EDITOR_WIZARD_UX_V1.md` | 本計劃；實作後標「已落地」 |
| `docs/PRODUCT_ROADMAP.md` | 一行「體驗優化包」進度（可選） |
| 底層 `js/*`、data schema | **不動** |

---

## 9. 工作量與節奏

- 預估：單頁重排＋chrome，**一批交付**（不做多 PR）。  
- 不做：行動 App、動畫庫、無障礙大改（僅維持鍵盤可點既有控件）。  
- 確認口令後才改碼；**預設不出 ZIP**（除非另指示）。

---

## 10. 確認口令

回覆：

```text
確認，開始嚮導體驗改造
```

即只改 `worship-set-editor.html`（＋本文件狀態），按上表驗收。
