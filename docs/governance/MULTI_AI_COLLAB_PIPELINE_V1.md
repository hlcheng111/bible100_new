# Bible100 · 多 AI 一條龍協作約定（V1）

> 產品主人＝CEO；Cursor＝COO。  
> 目標：為 **bible100_new** 協作一條龍，**不浪費兩戶口額度**（Cursor 戶口 ＋ Google 戶口）。  
> 母本：Grok Canvas「三源綜合稽核」運作段 ＋ `docs/NotebookLM prompt.txt` 工具管線草稿。  
> 驗收真相仍是本機 `file:///…/index_v5.html`（Ctrl+F5）。

---

## 0. 兩戶口是什麼（先對齊）

| 戶口 | 含什麼 | 主要燒什麼 |
|------|--------|------------|
| **戶口 A · Cursor** | Cursor IDE／Agents／Grok（在 Cursor 內選）／Grok Build（雲端改碼）／Grok Bot（協調對話） | Agent 回合、高階模型、雲端 VM |
| **戶口 B · Google** | Gemini 聊天、Gemini Canvas、Google AI Studio、NotebookLM、Drive／Google One | Gemini 生成、Studio 實驗、NotebookLM notebook 次數 |

**鐵律：** 同一種工作**只走一戶口**。禁止「Cursor 做完再整段丟 Gemini 重做一遍」或兩邊同時全量稽核。

---

## 1. 角色（CEO／COO／參謀／工廠）

| 角色 | 誰 | 只做 | 不做 |
|------|-----|------|------|
| **CEO** | 你 | 定目標、完成標準、可否 merge／上雲；親手下 FileZilla（或單次明確授權）；GitHub 按 merge | 不親自寫大段程式、不兩邊重複問同一題 |
| **COO** | Cursor（本機 Agent） | 唯一改碼面：`bible100_new` 小切片改檔、測試、開／更新 PR、sync 提示 | 不擅自 FTP／merge／deploy；不一次大改多模組 |
| **參謀總管** | Grok Bot（優先）／輕量 Grok 對話 | 拆任務、驗收清單、三源／健康摘要、PR 要點、提醒何時 sync | 不重碼大改；不替代 COO 改檔 |
| **重工改碼** | Grok Build（Cursor Cloud／長跑） | 僅當本機不便或長任務；一任務一主題 | 不當日常閒聊；不當內容工廠 |
| **內容工廠** | Gemini／AI Studio／Gemini Canvas | 教材、簡報、翻譯草稿、對照表、Prompt 實驗 | 不直接改站上 HTML／不碰 PII |
| **知識庫蒸餾** | NotebookLM | 只吃白名單 Drive 資料夾 → 摘要／音頻／學習卡 | 不吃會友／報名／牧養 raw／Smart Ministry raw |

---

## 2. 一條龍（日常流水，從左到右只走一次）

```
CEO 一句目標
    ↓
參謀（Grok Bot）：拆成 1 個本輪切片 + 驗收 3 點 +「刻意不做」
    ↓
COO（Cursor）：改 bible100_new → 測 → PR／交付（頂／左／右怎麼驗）
    ↓（需要教材／簡報／多語草稿時才分叉）
內容工廠（Gemini 系）：產出 → 存入 Drive 約定資料夾
    ↓（累積可蒸餾時，一週最多 1～2 次）
NotebookLM：從白名單資料夾生成摘要／學習卡（人審後才當教材）
    ↓（累積可上線的 commit）
CEO：merge →（可選）sync ZIP → FileZilla 上傳
```

**分叉規則：** 程式／導覽／殼 → 只走 Cursor。文案／簡報／Notebook → 只走 Google。兩邊交接用**短摘要＋檔案路徑**，不要整段對話互貼重跑。

---

## 3. 工具路由卡（省額度 · 一看就選）

| 你想做的事 | 用哪個 | 戶口 | 不要用 |
|------------|--------|------|--------|
| 改站、修連結、跑測試、PR | **Cursor COO** | A | Gemini／NotebookLM |
| 拆任務、週摘要、驗收清單、三源健康 | **Grok Bot** | A（便宜回合） | 不要再開第二個全量 Cursor Cloud |
| 長跑／雲端大改（少用） | **Grok Build** | A | 日常小改；不要與本機 Cursor 同題並行 |
| 備課 Prompt、簡報大綱、多語草稿 | **Gemini** 或 **AI Studio** | B | Cursor 高階模型硬扛長文 |
| 可視化草案／一頁對照（Google 側） | **Gemini Canvas** | B | 與 Cursor Canvas 重複做同一張 |
| 知識庫／音頻導讀／學習卡 | **NotebookLM** | B | 丟敏感 raw；天天重建 notebook |
| 決策 merge／FTP | **你（CEO）** | — | 把上傳授權散給多個 Bot |

---

## 4. 不浪費兩戶口額（硬規則）

1. **一題一戶口**：開工前先選 A 或 B；換戶口只為「交接產物」，不為「再問一次同一題」。  
2. **Cursor 內的 Grok ≠ 再開一個 Grok Bot 全量重跑**：Bot 只做協調；改碼留在同一個 Cursor 執行緒或明確「接續 PR」。  
3. **Grok Build 與本機 Cursor 不同時啃同一檔**：先選一條路徑，另一條待命或只做 review。  
4. **Google 側：Studio 實驗 → 定稿進 Drive → NotebookLM 蒸餾**；禁止 Studio／Gemini／NotebookLM 各生成一版互不理會。  
5. **批次上雲**：小改累積後才 sync→ZIP→FTP；每次小改都上傳＝浪費你的時間與重複驗證。  
6. **節奏上限（建議）**  
   - Grok Bot 三源／健康：**≤ 1 次／週**  
   - NotebookLM 重建／大蒸餾：**≤ 1～2 次／週**  
   - Grok Build 長跑：**按里程碑**，非每日  
   - Gemini／Studio 長簡報：**按課分段**，不一次燒 100 步  
7. **敏感資料**：問卷 raw、牧養筆記、Smart Ministry raw、會友 PII → **永不進** NotebookLM／公開 Gemini 專案／公開 API。

---

## 5. Drive 三層（給 Google 戶口用 · 精簡版）

延續既有草稿，日常只維持這三層（名稱可微調，勿再發明第四套）：

| 層 | 放什麼 | 誰寫 |
|----|--------|------|
| `Prompts/` | 用過的提示詞 | Gemini／Studio／你貼入 |
| `Results/` | Drafts／Final／Comparisons | 內容工廠 |
| `Reports/` | Summaries／KnowledgeBase／ActionPlans | 人審後精華；**NotebookLM 主要吃這層** |

NotebookLM：**只掛** `Reports/`（必要時加 `Results/Final`），不要掛整個 Drive。

---

## 6. 開場貼句（新 chat 複製）

```
依 MULTI_AI_COLLAB_PIPELINE_V1：
我＝CEO；Cursor＝COO；Grok Bot＝參謀；Gemini 系＝內容工廠；NotebookLM＝白名單蒸餾。
本輪只走戶口：A Cursor / B Google（擇一）。
本輪只做：________。驗收：file:///…/index_v5.html 頂／左／右。
刻意不做：________。禁止同題雙戶口重跑。
```

---

## 7. 與現有約定的關係

| 檔 | 關係 |
|----|------|
| `.cursor/skills/bible100-collaboration/SKILL.md` | 產品默契母本；本檔＝**多 AI 工具路由＋省額**專頁 |
| Grok Canvas「三源綜合稽核」 | 本檔 §1～§4 吸收其「你／總管／Cursor」運作段 |
| `docs/NotebookLM prompt.txt` | 歷史長草稿；本檔 §5 為**日常可執行精簡版**（暫不重做 Firebase 聚合平台） |
| `PRODUCT_CONSTITUTION_V1.md` | 一波一主題、編號追；本檔服從憲法 |

**刻意不做（本 V1）：** 不新建 ChatHub／Firebase 聚合站；不要求 API key 自動化；不把 Grok／Gemini 做成站內預設權威。

---

**版本**：V1 · 2026-12-01（Asia/Hong_Kong）  
**狀態**：可複製執行；之後若額度方案變更，只改 §0／§4 數字，不改角色心智。
