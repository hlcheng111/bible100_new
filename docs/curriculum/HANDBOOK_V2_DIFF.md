# Bible100 總手冊 V1 → V2 差異與真相源對齊表（`HANDBOOK_V2_DIFF.md`）

> 狀態：**定案（2026-12-09）** · 叢書配套《技術附冊》之一  
> 用途：使《第一冊 64 課手冊 V2》、《第二冊通用操作手冊 V2》與本機 `bible100_new` Playbook (`T_REBUILD_PLAYBOOK.md`、`T2_TRIAGE_V1.md`、`T3_TRIAGE_V1.md`、`T4_TRIAGE_V2.md`) 維持**唯一數字真相（SSOT）**，杜絕「手冊講 30 課、站上跑 36 課」的分裂風險。

---

## 1. 課數與命名對齊（30 → 36；58 → 64）

| 項目 | V1 舊手冊數字 | **V2 與 repo 最新定案（SSOT）** | 備註 |
|---|---|---|---|
| 四寶主線課數 | 30 課（T1=6, T2=8, T3=8, T4=8） | **36 課**（T1=6, **T2=10**, **T3=10**, **T4=10**） | 對齊 12 月站內三份 Triage 文件與母稿 |
| 全站總主線 | 58 課 | **64 課**（OT 14 + NT 14 + 四寶 36）＋ C 層 | 未計入各寶導覽頁及 C 層放射工具箱 |
| 檔名與 Pillar 消歧 | 曾議改檔名為 `BP / P1-L1` | **保留既有 `T4-T{1..4}-L{n}.html` 檔名（零破壞）**；在 JSON 新增 `pillar: "P1".."P4"` 欄位 | 不打斷既有 36 頁 URL、`run-all-tests.ps1` 與連結 |

---

## 2. 唯一文字真相流（單向導出，絕不雙邊各寫一份）

```
docs/curriculum/t{n}/*.md   ←【唯一中文文字真相 SSOT】
   ├──► scripts/inject_curriculum_reading.py  → 注入 HTML 課文區與四分頁
   └──► languages/interactive/t4/packs/*_study_pack.json (+ .js 離線包裝)
            ├──► Google Drive 5TB：Python 一鍵產 4 語 .pptx
            ├──► 頁內四語翻轉閃卡 / 情境測驗 / hymn_refs
            └──►（Phase 2+）AI RAG 知識庫匯入
```

---

## 3. 五大工程與審校新規（V2 強制寫入產線）

1. **三條明示學習路徑＋Can-Do 驗收句**：每課目標必須能落為可觀測行動（動作＋一句話＋48 小時小行動），並標明屬於「慕道 6 課／初信 24 課／門訓 64 課」。
2. **人工審校分級算法**：聖經經文 `100%` 由 `js/b100_canon_verses.js` 鎖死（0 人工）；`child` 與 `appendix` 100% 牧者／母語人審；`standard` 與 `advance` 越／印尼文先掛 `ai_draft` 上線，逐課轉正並以 `review_status.{lang}` 鎖定防覆蓋。
3. **四語行長防爆版上限**：PPTX 單點上限為 中文 ≤18 字、英文 ≤12 詞、越／印尼文 ≤14 詞（由 `scripts/validate_study_pack.py` 自動稽核）。
4. **C 層放射統一規劃**：現行保留 `languages/interactive/radiant/t4_index.html`；後續 OT/NT 擴建時收斂至單一 `radiant/index.html` 三分頁，避免斷鏈 404。
5. **`file://` 離線硬規定**：嚴禁在互動頁用 `fetch()` 讀取本地 `.json`（CORS 會擋），一律同步產出 `*_study_pack.js` 全域掛載包裝檔並由安檢腳本驗證。
