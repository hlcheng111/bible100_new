# T4 工程規劃表 V1（5 Landing ＋ 波次產線）

> 定案：2026-05-22／執行中  
> 樣板源：`languages/cn/T4/chapters/t1_t4_t1_3_16_1.html` → 正式課 `languages/interactive/t4/T4-T1-L1.html`  
> 綱目 SSOT：`T4_LESSON_TAB_OUTLINE_V1.md`

---

## 1. 站點地圖（5 個 Landing ＋ 課頁）

| # | 頁 | 路徑（約定） | 職責 | 媒體（NotebookLM／你供圖後掛） |
|---|-----|--------------|------|--------------------------------|
| 0 | **T 總 Landing** | `languages/t4_landing.html` | 四寶理念、A/B/C、流動路線圖、進 T1–T4 | 總覽 infographic、overview 影片位、PPT 封面 |
| 1 | **T1 Landing** | `languages/t4_t1_landing.html` | 約3:16 柱：6 課地圖、L1 開課、舊 ch1 | 316 走位圖、短片、Infograph |
| 2 | **T2 Landing** | `languages/t4_t2_landing.html` | 主禱文柱：8 課地圖、L1、舊 ch5 | 主禱文全劇圖／影片位 |
| 3 | **T3 Landing** | `languages/t4_t3_landing.html` | 信經柱：8 課、舊 ch9 | 信經走位圖／影片位 |
| 4 | **T4 Landing（軍裝柱）** | `languages/t4_t4_landing.html` | 軍裝柱：8 課、舊 ch13 | 六件裝備圖／影片位 |

**課頁：** `languages/interactive/t4/T4-T{1-4}-L{n}.html`（主線 30）  
**C：** `languages/interactive/radiant/t4_index.html`（工具箱＋AI；不進主線課數）

流動（小白）：

```
t4_landing（總）
  → t4_t1_landing → T4-T1-L1…L6
  → t4_t2_landing → T4-T2-L1…L8
  → t4_t3_landing → …
  → t4_t4_landing → …
  → radiant（C）
```

NotebookLM 製作包（你上傳後產出，Agent 掛站）：

- 各 Landing 文案：理念 1 屏、路線圖說明、本柱 3 句、FAQ  
- 圖片／簡報封面位：`languages/images/t4/`（相對路徑）  
- Overview 影片：先 YouTube／Drive 連結欄位，不塞進站內大檔  

---

## 2. 波次與狀態

| 波 | 內容 | 狀態 | 建議對話 |
|----|------|------|----------|
| **0** | 黃金範本收成正式 **T4-T1-L1**（SVG10＋四Tab＋遊戲＋教師＋AI）；接線；舊原型雙軌 | **✅ 本對話完成** | 本 chat |
| **0b** | 5 Landing 骨架頁（總＋T1–T4）＋側欄連結；媒體位留空 | **✅ 骨架完成**（圖／片待 NotebookLM） | 本 chat |
| **1** | T1 L2–L6（B/A）依樣板殼＋MVP；導航閉環到 T2-L1 | **✅ 本對話完成**（L2–L6 殼對齊 L1 chrome；C 只錨點；L6→T2-L1 stub） | 本 chat |
| **1.5** | T1-L1 補遷舊 ch1：溫暖教導＋全圖廊；圖庫 `languages/images/t4/` | **✅ 完成** | 本 chat |
| **2** | 抽共用 `t4-lesson-shell`；T2/T3/T4-L1 遷 ch5/9/13 文＋圖 | **✅ 完成**（SVG 全劇動畫可後續加厚） | 本 chat |
| **3** | 各寶 B 課分批：T1-L2～L6 加厚；T2/T3/T4 各 L2～L4；T2-L1 簡易 SVG | **✅ 完成** | 本 chat |
| **4** | T2/T3/T4 **L5–L8**（含 T4-L8 A 全劇 SVG）；二川母庫抽文＋越文橋；暫存圖入 `canon_vi_erchuan/` | **✅ 本批完成**（T3/T4-L1 厚 SVG、C AI、Landing 美編仍後加） | 本 chat |
| **4b** | **29 課升 L1 厚殼**（視窗：A／B／C／實戰問答／三語＋四分支；檢核∈A、問答→C）；保留 T1-L1 金範本 | **✅ 殼已升** | 本 chat |
| **4c** | **各柱 A 課厚 SVG＋圖廊**（T2/T3/T4-L1 可點走位；B 課按課再加） | **✅ T2/T3/T4-L1 完成**；其餘課之後按課加厚 | 本 chat |
| **4d** | **T1 L2–L6 金標圖文並列**（定案主題＋教法角色疊加；`image_t1`；產線 `gen_t4_t1_gold_l2_l6.py`；範本 `T1_GOLD_DUAL_PANE_V1.md`） | **✅ 完成**（可複製到 T2–T4） | 本 chat |
| **4e** | **T1 L2–L6 全 Tab 對齊 L1 氣勢**（四色層＋五視窗＋教練／測驗／兒童遊戲／三語／自測；`gen_t4_t1_full_parity.py`＋`_t1_parity_packs.py`） | **✅ 完成** | 本 chat |
| **4f** | **小白路徑＋有戲走位**（四色路徑卡；每課場景 SVG；下游吸晴；兒童主秀／進深摺疊／教師開場30秒；`_t1_parity_scenes.py`） | **✅ 完成** | 本 chat |
| **5** | Landing 美編＋圖精選；C AI；其餘課 SVG／圖廊；工具／HTML editor 入口巡檢 | **Landing v4 ✅**（五頁五骨架：亮底四門／橫向渡河／屋平面／豎軸朝聖／工坊三段；禁止同模卡片） | 本 chat |

---

## 3. 波0 驗收標準（T4-T1-L1）

- [x] `interactive/t4/T4-T1-L1.html`＝範本血肉（非薄骨架）  
- [x] unit 標示 A／連下一課 L2／回 T1 Landing／回 T 總 Landing  
- [x] 四 Tab＋10 步 SVG＋兒童遊戲＋附錄節奏＋AI Prompt 可 file:// 開  
- [x] `chapters/t1_t4_t1_3_16_1.html` 導向正式課（避免雙真相）  
- [x] 課綱表／側欄／t4_landing 指到正式 L1  
- [x] **口訣 SSOT：** 本課 A 教練＝**10 步**（請人審後標記 branches-human-approved）

---

## 4. 其餘 29 課原則（給新 chat 複製）

1. **殼**複製自 L1 互動設計；**血肉**按課換 STEPS／LAYER_TABS。  
2. B 課：一焦點；頁內不嵌整櫃 C。  
3. T2–T4 的 A 課：換該寶走位圖，勿硬套 316 SVG 路徑。  
4. 閘門：草稿 → 人審 → approved → 上線。  
5. 站內 &lt;5GB；影片外連。

---

## 5. 新 chat 還是續聊？

| 情境 | 建議 |
|------|------|
| 波0／0b（L1＋5 Landing 骨架） | **本對話做完** |
| 波1 起（T1 其餘＋T2–T4 批量） | **另開 new chat**，開頭貼：`@docs/curriculum/T4_ENGINEERING_PLAN_V1.md` ＋「從波1 執行」 |
| 原因 | 避免上下文過長；規劃表當交接單 |

---

## 6. 相關檔

- `T4_LESSON_TAB_OUTLINE_V1.md` · `T4_THREE_LAYER_TABLE_V1.md` · `STORAGE_THREE_TIER_V1.md`  
- `languages/interactive/t4/curriculum_table.html`  
- 原型倉：`languages/cn/T4/chapters/t1_t4_t1_3_16_1.html`（波0 後改導向）
