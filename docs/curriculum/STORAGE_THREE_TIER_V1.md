# 百步四寶｜三層儲存架構 V1（先定法，再搬檔）

> 狀態：定案紀錄（2026-05-22）  
> 適用：T4 → OT → NT 出版與站內接線  
> 網站硬上限：**&lt;5GB**（其中教會事工等模組預留 **≥1GB**）

---

## 1. 三層（不要兩極）

| 層 | 名稱 | 容量心智 | 放什麼 | 不放什麼 |
|----|------|----------|--------|----------|
| **A 站內殼** | Bible100 網站（`bible100_new`） | 教材互動總量約 **2.5–3.5GB**；全站 **&lt;5GB**；模組預留 **≥1GB** | HTML／互動課、壓縮圖、短動圖、課綱表、**外連鈕** | 完整 PPT 全集、長視頻、多版本母庫 |
| **B Drive 學生包** | Google Drive（免費額度與 Gmail／Photos **共用**；課程包實用目標 **8–10GB**） | 可下載、可分享 | 定稿 PDF、Infograph、作業紙、精選 PPT→PDF、語橋 | 原始全庫 `.ppt`、視頻母檔、`~$`、網頁 `.files` 快取 |
| **C YouTube** | 頻道＋播放清單 | 長片主倉 | OT／NT／T4 教學長片、課堂錄影 | 當雜物檔案櫃 |

口訣：**站＝導覽＋課文殼；Drive＝可下載教材；YT＝可觀看課程。**

---

## 2. 與「課綱 A／B／C」的接線（勿混淆）

| 儲存層（本文件） | 課綱層（見 `T4_THREE_LAYER_TABLE_V1.md`） | 站內落點 |
|------------------|------------------------------------------|----------|
| 站內殼 | **課綱 A＋B** 主線互動頁 | `languages/interactive/…` |
| Drive | A／B 定稿 PDF；部分 C 精選工具 PDF | Landing「下載教材」外連 |
| YouTube | A 全劇示範片；B 節點講解；C 不強制全上 | Landing「看影片」外連 |
| 放射索引頁 | **課綱 C**（永不整批變主線課） | `languages/interactive/radiant/` |

---

## 3. 本機 CANON（精華夾，尚未強制搬檔）

建議路徑（執行波再建立）：`C:\Bible100_CANON\` 或 `C:\100 無愧工人\_CANON_出版精華\`

- 原庫（`C:\00 四重寶貝*`、`C:\100 無愧工人\…`）＝**ARCHIVE 只讀倉**  
- 只從 CANON 餵站／Drive／YT  
- 必備 `_manifest.csv`：檔名｜用途｜unit_id｜Drive URL｜YT URL

---

## 4. 網站配額守門

| 用途 | 建議 |
|------|------|
| OT／NT／T4 互動＋圖＋少量封面級 PDF | 2.5–3.5GB |
| 教會事工／學校／AI 等 | **≥1GB 預留** |
| 緩衝／更新 | ~0.5GB |
| **禁止** | 把 OT/NT 視頻母檔、越南 4000+ `.files` 整包 sync 進站 |

---

## 5. 出版順序（定案）

1. **先 T4**：三層課綱表 → 主線互動 → 放射索引 → Drive／YT 連結欄位  
2. **再 OT／NT**：同公式重檢課數 → 互動產線（見 `OT_NT_CURRICULUM_COUNTS_V1.md`）  
3. 搬檔／上傳 Drive／YT：課綱穩定後再批量，避免反工  

---

## 6. 相關檔

- `T4_THREE_LAYER_TABLE_V1.md` — T4 課綱 A／B／C 定案表  
- `T4_CURRICULUM_STRUCTURE_V1.md` — 結構說明（隨本定案更新）  
- `OT_NT_CURRICULUM_COUNTS_V1.md` — OT／NT 課數公式（實作排後）  
- `t4_coverage.csv` / `t4_radiant_index.csv`
