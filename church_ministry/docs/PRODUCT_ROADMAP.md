# 樂以載道｜崇拜管理系統 · PRODUCT_ROADMAP

> 版本：V1 · 2026-05-06  
> 對齊：`WORSHIP_SET_CONTRACT_V1.md`  
> 產品一句話：用同一套 `hymn_id` 素材圖，打通學習 ↔ 崇拜調度 ↔ 人材服事；不是另起曲庫，也不是強制排班系統。

---

## 1. 系統憲法摘要（不可違反）

1. **樂以載道＝中央唯讀真相庫**  
   提供：`hymn_id`、受控詞表（global-terms / CONTROLLED_VOCAB）、Unit／Lab／pit、譜／投影／課文、`worship_hymn_link_map`。  
   **禁止**把詩單、工單、人材、本堂反饋寫進中央庫。

2. **模組之間只傳 ID**  
   允許：`hymn_id`、`plan_id`、`member_id`、`term_id`。  
   **禁止**複製完整詩歌正文、課文、分析長文到業務模組（避免多份真相）。

3. **多租戶預設私有**  
   各教會詩單／人材／崇拜記錄互相隔離；共享必須**手動標記公開**，預設關閉。

4. **推理功能有前置條件**  
   推薦、衝突檢查、統計、自動生成，依賴受控標籤覆蓋充足。  
   標籤／關聯不足時，UI 顯示「尚無」或「功能未開放」——**不臆造標籤、不灌內容**。

5. **實務反饋（pit）經審核才回流**  
   崇拜現場痛點 → 審核池 → 通過後才更新中央 pit／標籤／課補充。禁止業務層直接改中央素材。

6. **系統只建議，不強制**  
   詩單與人選最終由牧者／策劃同工確認；不做強制派工、不做強制決定詩單。

7. **階段邊界**  
   未明確要求跨階段，不超前實作（見 §4）。

契約細節（詩單鍵名、歌曲列 schema）：見同目錄 [`WORSHIP_SET_CONTRACT_V1.md`](./WORSHIP_SET_CONTRACT_V1.md)。

---

## 2. 架構概述

### 2.1 三層＋三模組

```mermaid
flowchart TB
  subgraph Material["① 素材層 · 唯讀中央庫"]
    HM["樂以載道 hymn_management"]
    HM --> ID["hymn_id"]
    HM --> VOCAB["CONTROLLED_VOCAB / global-terms"]
    HM --> LINK["worship_hymn_link_map"]
    HM --> RES["譜 · 投影 · Unit · Lab · 分析 · 十五看法"]
  end

  subgraph Learn["② 學習層 · 一詩多學"]
    U["12 Unit / 課文"]
    L["TH Lab / pit"]
    T["術語 · 五旅 · 十五看法"]
  end

  subgraph Ops["③ 事工調度層 · 本堂可寫"]
    AF["教會 A/F · Worship Set"]
    SM["Smart Ministry · member_id"]
  end

  Material --> Learn
  Material --> Ops
  Learn -.->|"裝備標籤回流建議"| SM
  AF -->|"plan_id + hymn_id[]"| SM
  Ops -.->|"反饋進審核池"| Material
```

| 角色 | 模組 | 職責 | 不負責 |
|------|------|------|--------|
| 中央素材 | 樂以載道 `hymn_management` | 查詢、深鏈、受控詞表、關聯表 | 詩單、排班、人材隱私 |
| 崇拜調度 | 教會 **A／F** | Worship Set 主入口、程序、匯出、本堂備註 | 複製課文；另造人員庫 |
| 人材工單 | **Smart Ministry** | `member_id`、服事履歷、裝備標籤、工單／報名 | 聖詩母本內容 |
| 推理層 | （掛 A/F 或共用 JS） | 推薦／衝突／統計＝**輔助建議** | 最終決策、強制派工 |
| 共享層 | （階段 4） | 自願公開樣本／互助標籤 | 預設暴露聯絡或人事 |

### 2.2 數據流（只傳 ID）

```mermaid
sequenceDiagram
  participant AF as A/F Worship Set
  participant HM as 樂以載道
  participant SM as Smart Ministry
  participant Pool as 審核池

  AF->>HM: 查詢 hymn_id → 連結／標籤
  HM-->>AF: 深鏈（無則「尚無」）
  AF->>SM: plan_id + 需要角色
  SM->>HM: 讀詩標籤／Unit 裝備（ID）
  SM-->>AF: 候選人建議（人確認）
  AF->>Pool: 實務反饋 pit 草稿
  Pool->>HM: 審核通過後更新中央
```

### 2.3 讀寫邊界

| 資料 | 存放 | 讀寫 |
|------|------|------|
| 聖詩／課／Lab／詞表／link_map | 樂以載道靜態／JSON | 業務端**唯讀** |
| Worship Set（`worship_sunday_plan_v1`） | 本堂（localStorage → 日後可租戶後端） | A/F **可寫** |
| 人材／工單 | Smart Ministry canonical（`member_id`） | Smart Ministry **可寫** |
| 本堂自訂短稿／備註 | 掛在 `plan`／工單上 | **不覆蓋**中央範本 |
| 公開共享樣本 | 顯式 `public=true` 才可見 | 預設私有 |

---

## 3. 能力地圖（對齊產品想像；按階段解鎖）

### 3.1 內部 · 本教會

**A. Worship Set（詩單）**

- 手動／（後期）輔助生成詩單；每首一鍵跳：找歌與譜、聽示範、投影、領詩／司琴短卡、主日短稿、「懂」資源、Unit、Lab、五旅、十五看法。  
- 標籤：節期、主題、經文、難度、神學立場、會眾適配、崇拜位置（開場／回應／差遣等）。  
- 衝突檢查（例：受難期不選復活歡慶）——**階段 3**，且標籤覆蓋足夠才開。  
- 歷史存檔與統計：常唱、久未唱、主題／節期缺口；痛點回流審核池 → pit／Lab。  
- 匯出：程序表、投影清單、司琴包、本週資源夾（皆以 `hymn_id` 為真相）。

**B. 人材－工單雙向匹配**

- 人材：領詩／司琴／教詩／指揮；擅長詩風、難度、節期、時段；**已完成 Unit／Lab**＝聖詩裝備標籤。  
- 工單：主日、聖餐、婚喪、詩班、小組；綁 `plan_id`。  
- 工找人／人找工；履歷與培訓建議鏈回 Unit／Lab。  
- 哲學：**建議候選＋報名**，不強制排班。

**C. 主日以外場景（同一素材）**

- 詩班訓練：曲目拉譜／示範／十五看法；任務綁 Lab；排練 pit → 審核池。  
- 小組／團契／退修／婚喪／堅信：迷你詩單＋「活」反思禱告；禮儀視角短稿。  
- 個人／家庭靈修：經文→標籤推薦→唱‑懂‑活；筆記掛聖詩頁（本機／帳號，非中央母本）。

### 3.2 向外 · 友會／跨教會（階段 4）

- 輕隔離多租戶：共用中央素材；各堂獨立詩單／人材／記錄。  
- 公開 Worship Set 交換、聯合訓練班、跨教會三角色審核池、志願人材互助池（不露聯絡）、區域 pit 回流中央。

### 3.3 輕量衍生（多在階段 3～4）

- 講道－聖詩聯動、真實崇拜案例庫（≠ 26 篇分析範本）、詩集／版權對照提示、小教會節期模板策劃助手。

---

## 4. 四階段路線圖

```mermaid
flowchart LR
  P1["階段 1<br/>骨架 · 已完成"] --> P2["階段 2<br/>地基 · 詞表與關聯"]
  P2 --> P3["階段 3<br/>本堂完整場景"]
  P3 --> P4["階段 4<br/>跨教會共享 · 選配"]
```

### 階段 1｜Worship Set 骨架（**已完成**）

| 項目 | 內容 |
|------|------|
| 做什麼 | 手動詩單、`hymn_id` 歌曲列、合併舊鍵遷移、深鏈、匯出、A／F 主入口；樂以載道「使用」只深鏈 |
| Canonical | `worship_sunday_plan_v1`（禁止第三套歌單鍵） |
| 前置 | `source-hymns.json` 有穩定 `hymn_id` |
| 驗收 | 選詩存得住；奇異恩典等有鏈可點、無鏈顯示「尚無」；匯出程序／投影；不寫入中央庫 |
| **不做** | 自動推薦、衝突、工單、匹配、案例庫、跨教會 |

實作錨點：`worship-set-editor.html`、`ae_worship_sunday_plan.js`、`worship_hymn_link_map_v1.json`、`WORSHIP_SET_CONTRACT_V1.md`。

---

### 階段 2｜地基建設（下一優先）

**目標：** 讓推薦／衝突／統計「有資格」被打開；本階段仍**不**做推薦引擎本體與工單。

| 項目 | 內容 |
|------|------|
| 做什麼 | ① 正式 `CONTROLLED_VOCAB`（節期、崇拜場景／位置、難度、主題／神學受控碼）<br>② 擴充 `worship_hymn_link_map`（至少核心 10～26 首鏈齊；標「尚無」誠實）<br>③ 標籤清洗規範：同義合併、禁止業務端私自加同義標籤<br>④ 文件化：公共唯讀 vs 本堂可寫；反饋→審核池流程（可先文件＋空殼，不強制後端） |
| 前置 | 階段 1 驗收通過 |
| 驗收 | 詞表檔存在且被引用；抽樣聖詩可讀出受控碼或明確「尚無」；link_map 覆蓋達約定抽樣；契約／本 roadmap 同步 |
| **不做** | 自動推薦 UI、衝突引擎、Smart Ministry 工單、跨教會、臆造填滿 2000 首標籤 |
| **進度（2026-12-06）** | 階段 2～4 已落地。體驗：嚮導＋雙視野＋工單三卡；**輕量主題色**（`worship_theme.css`）＋獨立**操作指引** `worship-guide.html`。 |
| **進度（2026-12-07）** | A／F 部門台同規（同工三卡＋管理地圖）；地圖釘死 ✅／🔧／📋；工單台 **`plan_id` 下拉綁定 → 本場資源**（參數深鏈；目標頁完整預載仍屬後續）。 |

---

### 階段 3｜本教會完整場景

**前置硬條件：** 階段 2 詞表＋核心詩標籤／關聯覆蓋達「可推理」門檻（產品主人核定比例後才開）。

| 項目 | 內容 |
|------|------|
| 做什麼 | 規則型推薦（主題／節期／時長／會眾）＋標籤衝突檢查；詩單統計（常唱／久未／缺口）；反饋進審核池（人審後回流）；Smart Ministry：聖詩裝備標籤、工單綁 `plan_id`、雙向報名；詩班訓練／小組禮儀／個人靈修場景（復用同一 link_map）；講道－聖詩聯動、節期模板、版權／詩集提示（若對照資料已有） |
| 驗收 | 推薦可關閉且標「建議」；無標籤時不瞎推；工單不強制指派；匯出仍只依 `hymn_id`；中央庫仍無業務寫入 |
| **不做** | 跨租戶共享、人材互助池公開、跨教會審核池 |

---

### 階段 4｜跨教會共享（選配）

**前置：** 階段 3 本堂閉環穩定；有租戶識別／隔離方案；隱私規範書面化。

| 項目 | 內容 |
|------|------|
| 做什麼 | 多租戶隔離強化；Worship Set／案例庫「手動公開」；聯合訓練進度；志願人材互助（無聯絡預設）；跨教會三角色審核池（小白｜神學｜UI）反哺中央；區域 pit 回流 |
| 驗收 | 預設互不可見人事；公開為 opt-in；複製公開詩單到本堂後可改且不回寫他人庫 |
| **不做** | 預設公開聯絡方式；自動把友會資料寫入中央母本（未經審核） |
| **進度（4.1＋4.2）** | 全域開關預設關；跨堂審核池＋互助板本機鍵已落地；真多租戶雲端同步仍屬後續 |

---

## 5. 各階段前置條件（總表）

| 階段 | 必須先有 |
|------|----------|
| 1 | 穩定 `hymn_id`；A/F 可寫本機鍵；契約 V1 |
| 2 | 階段 1 完成；決定受控維度清單；抽樣聖詩名單 |
| 3 | 階段 2 詞表＋核心覆蓋達標；Smart Ministry `member_id` 可用；審核池規則（哪怕人工表） |
| 4 | 階段 3 穩定；租戶 ID；共享／隱私政策；opt-in UX |

---

## 6. 驗收邊界（產品主人口徑）

- **完成階段 N**＝該階段「做什麼」可在約定入口點到，且「不做」清單未被偷渡。  
- UI 文案區分：**「功能未開放」（階段未到）** vs **「資料尚無」（關聯／標籤缺）**。  
- 視覺：崇拜調度頁沿用既有 A/F／工作台風格；樂以載道學習頁維持既有殼；不另起第三套視覺系統。  
- 匯出產物一律可追溯到 `hymn_id` 列表。  
- file://／本機 HTTP 差異若影響讀 JSON，文件與 UI 需註明（階段 1 已有後備抽樣）。

---

## 7. 全域禁止事項

- 另起第二套曲庫或第三套 localStorage 詩單鍵。  
- 在 Smart Ministry 或 A/F 複製課文／分析正文當「快取真相」。  
- 未審核反饋直接改中央 `meta`／課／pit 正式檔。  
- 標籤不足時假裝推薦完整。  
- 強制排班／強制詩單。  
- 跨教會預設共享人事或聯絡。  
- 未點名階段卻實作該階段功能（開發紀律）。

---

## 8. 開發節奏（給 Cursor／同工）

1. 收到需求 → 回覆「確認規範已讀」→ 標明階段 → 實作計劃（檔案／schema／驗收）→ **確認後再寫碼**。  
2. 任何 schema 變更先改本 roadmap 或 `WORSHIP_SET_CONTRACT_V1.md`，再動程式。  
3. 階段 2 完成前，不開階段 3 推薦／工單 UI（可留「功能未開放」佔位）。

---

## 9. 關鍵路徑速查

| 資源 | 路徑 |
|------|------|
| 本路線圖 | `church_ministry/docs/PRODUCT_ROADMAP.md` |
| 詩單契約 | `church_ministry/docs/WORSHIP_SET_CONTRACT_V1.md` |
| 詩單編輯 | `church_ministry/modules/worship/worship-set-editor.html` |
| Plan API | `church_ministry/js/ae_worship_sunday_plan.js` |
| 關聯表 | `hymn_management/data/worship_hymn_link_map_v1.json` |
| 選詩源 | `hymn_management/data/source-hymns.json` |
| 受控詞表（階段 2A） | `hymn_management/docs/CONTROLLED_VOCAB.md` · `hymn_management/data/controlled_vocab_v1.json` |
| 審核池（階段 2C） | `church_ministry/docs/WORSHIP_FEEDBACK_REVIEW_POOL_V1.md` · `modules/worship/worship-feedback-inbox.html` · 鍵 `worship_feedback_review_pool_v1` |
| 核心 26 覆蓋表 | `hymn_management/data/worship_core26_link_status_v1.json`（linked 24／pending 1／empty 1） |
| 場景殼（3.4） | `docs/WORSHIP_SCENE_SHELLS_V1.md` · `worship-scene-choir/group/devotion.html` · 鍵 `worship_scene_set_v1` |
| 人材工單（3.3） | `docs/WORSHIP_WORK_ORDER_V1.md` · `smart_ministry/worship_workbench.html` · assessments `hymn_equipment` · `worship_work_orders[]` |
| 輕量衍生（3.5） | `docs/WORSHIP_DERIVATIVES_V1.md` · `data/worship_season_templates_v1.json` · 詩單編輯器聯動／模板卡 · 復用 `suggestHymns` |
| 跨教會選配（4） | `docs/WORSHIP_CROSS_CHURCH_V1.md` · `js/ae_worship_cross_church.js` · `worship-cross-hub.html` · 鍵 `bible100_cross_church_v1`／`worship_cross_review_pool_v1`／`worship_cross_help_board_v1` |

---

*本文件為產品與工程共用北極星；細節欄位以 `WORSHIP_SET_CONTRACT_V1.md` 為準，衝突時契約優先於想像清單。*
