# I18N 鎖 V1（介面語 ≠ 教材語 · 中標＋英橋 · 四語 UI · 頁文軌道）

> **拍板**：2026-12-08  
> **驗收殼**：`file:///C:/Users/hlche/.cursor/bible100_new/index.html` Ctrl+F5  
> **不上云則不打 ZIP**

---

## 產品拍板記錄（2026-12-08 · 主人同意）

1. **教材側欄**＝**3 層認路**（區／分類／課）；**課內 Tab**＝教學層（標準／兒童／進深／附錄）。**OT／NT 抄 T4 公式**，**T4 做完再做** OT／NT。側欄不必硬做第 4 層。
2. **非教材模組**＝Chrome **四語 UI**＋**中英標（主標＋英細字）**；**表單單語中文**；**無**教材式「整站分語目錄複製」。
3. **頂欄兩帶減行**可獨立開工；課綱四語產線／OT·NT 側欄定稿＝**另波**（本波不混做）。

---

## 一句話

**認路走四語 pack；上課走教材軌道；經文走譯本庫。中標題可附英細字；兩條河不准焊死。**

---

## 兩條河（永遠分開）

| 河 | 改什麼 | SSOT | 禁止 |
|----|--------|------|------|
| **介面語 UI／Chrome** | 頂欄、側欄認路、殼按鈕 | `js/hub_chrome_i18n_pack.js`（頂）· `js/b100_chrome_i18n.js` + 模組 pack（側） | 點介面語直接換課文（可詢問連動，不可默認） |
| **頁文／教材軌道** | 課文、章節 HTML、多語譯稿 | `languages/{cn,en,vi,id,…}/` · 母本 `docs/curriculum/mothers/` | 把課文鍵塞進頂欄 pack；AI 當經文正文 |

工作區**表單**預設留中文（見 pack 鍵 `hub.forms.note`）；要翻＝另開「表單 i18n 波」，不跟本鎖混做。

---

## 鎖 A · 中標題＋英細字（顯示契約）

| 規則 | 內容 |
|------|------|
| 結構 | 主標 `.t-zh`／主語 + 細字 `.t-en`／`data-i18n-bridge` |
| 字級 | 主約 10px／細約 7px（與殼頂鈕對齊）；側欄同比例 |
| `zh-Hant` | 可顯示英橋 |
| `en` | **藏**細字英（避免雙英） |
| `vi`／`id` | 主標＝本語，細字＝英橋 |
| 窄屏 | 可藏 `.t-en` 減高 |
| 文案來源 | 只准 pack／`labelZh`+`labelEn`／`i18nKey` |

**解鎖**：產品主人明示改顯示規則 → 只改殼 CSS + pack 規則 + 測試。  
**制新鎖**：新 Pattern 寫進本檔與 `UI_PATTERN_CATALOG.md`，禁止頁面私設第三套中英。

---

## 鎖 B · 四語 UI（認路完成＝合格）

| 層 | 範圍 | 鎖 |
|----|------|-----|
| **B0 殼** | 頂1／頂2／殼鈕 | `hub_chrome_i18n_pack.js` 四欄：`zh-Hant`／`en`／`vi`／`id` |
| **B1 模組 Chrome** | 側欄、模組提示列 | `i18nKey` → `cm_chrome_i18n_pack.js` 等；缺鍵須 fallback 中文 |
| **B2 表單** | 點名／CRM／學校 | 預設不翻 |

新字串：先加 pack 四欄，再掛 `data-i18n`／頂鈕渲染。

---

## 鎖 C · 頁文／教材翻譯

| 層 | 範圍 | 鎖 |
|----|------|-----|
| **C0 軌道** | cn／en／vi／id／… | 頂2 **A** 換軌道 |
| **C1 狀態** | draft／人審 | 小語種預設草稿；人審後才標正式 |
| **C2 經文** | 經節正文 | canon／譯本庫；禁止 AI 當 SSOT |
| **C3 母本** | 互動課／譯稿源 | `docs/curriculum/mothers/*.md` → 產 HTML／譯稿 |

---

## 新模組／新頁 checklist

- [ ] 有無自創翻譯表？（應掛 B0／B1 pack）
- [ ] 有無把課文塞進頂欄 pack？
- [ ] 頂／側鈕是否成對中＋英鍵（或 i18nKey）？
- [ ] landing 標題走 Chrome；正文走軌道／母本？
- [ ] 本輪「不可丟」是否寫明兩河分開？

---

## 已成範本（請用這些當樣板；file:// 可直開或經殼）

基底：`file:///C:/Users/hlche/.cursor/bible100_new/`

### 1）頂／側欄 UI（鎖 A + B0／B1）

| 用途 | 怎麼看 | 地址 |
|------|--------|------|
| **總站殼 · 四語頂欄** | 開殼 → 點右上「介面語」中／EN／VI／ID；看模式鈕主標＋細字英 | `file:///C:/Users/hlche/.cursor/bible100_new/index.html` |
| **頂欄文案 SSOT** | 工程對照（非頁面） | `js/hub_chrome_i18n_pack.js` |
| **側欄 · 中＋英橋 data-i18n** | 殼 → 教會事工 → 左欄 | 側欄檔：`church_ministry/sidebar_church_layout_v1.html`（經殼載入） |
| **側欄 pack** | 工程對照 | `church_ministry/js/cm_chrome_i18n_pack.js` |
| **執行引擎** | 工程對照 | `js/b100_chrome_i18n.js` |

殼內路徑（推薦小白）：

1. 開 `index.html`  
2. 頂欄點 **教會事工** → 左欄見 `data-i18n` + bridge  
3. 切換 **介面語 VI／ID** → 頂鈕變本語＋英細字  

### 2）門口 Landing（鎖 C3 標題層 · Pattern P-LANDING）

| 模組 | 範本頁（可直開） |
|------|------------------|
| **教材門口（首選）** | `file:///C:/Users/hlche/.cursor/bible100_new/languages/_landing/home.html` |
| **研讀門口** | `file:///C:/Users/hlche/.cursor/bible100_new/bible_study/_landing/home.html` |
| **學校門口** | `file:///C:/Users/hlche/.cursor/bible100_new/school_management/_landing/home.html` |
| **AI 門口** | `file:///C:/Users/hlche/.cursor/bible100_new/ai_tools/_landing/home.html` |
| **教會閘道** | `file:///C:/Users/hlche/.cursor/bible100_new/church_ministry/_landing/gateway.html` |

共用皮：`css/b100_landing_shared.css` · `js/b100_landing_shell.js`／`b100_landing_host.js`  
殼內：頂欄對應模式 → 右欄即上表 defaultEntry。

### 3）教材翻譯（鎖 C · 母本 → 中文課 → 小語種草稿）

| 角色 | 地址 |
|------|------|
| **中文母本 SSOT（Markdown）** | `file:///C:/Users/hlche/.cursor/bible100_new/docs/curriculum/mothers/T4-T1-L1.md` |
| **中文互動課（正式產物方向）** | `file:///C:/Users/hlche/.cursor/bible100_new/languages/interactive/t4/T4-T1-L1.html` |
| **中文章節（軌道 cn）** | `file:///C:/Users/hlche/.cursor/bible100_new/languages/cn/T4/chapters/chapter1.html` |
| **越語譯稿／章（草稿軌道 vi）** | `file:///C:/Users/hlche/.cursor/bible100_new/languages/vi/T4/chapters/chapter1.html` |
| **印尼譯稿／章（草稿軌道 id）** | `file:///C:/Users/hlche/.cursor/bible100_new/languages/id/T4/chapters/chapter1.html` |
| **軌道側欄（換教材語）** | 殼 → **教材與培訓** → 頂2「教材」語言鈕；側欄 `languages/index_cn.html` |

對照心法：

```
母本 mothers/T4-T1-L1.md
  → 中文互動 languages/interactive/t4/T4-T1-L1.html
  → 軌道譯稿 languages/vi|id/T4/chapters/chapter1.html（draft，須人審）
```

---

## 解鎖／制新鎖

| 動作 | 條件 | 做法 |
|------|------|------|
| 守鎖 | 日常加模加頁 | 掛 pack／Pattern；測通 |
| 解鎖 | 主人明示 | 改本檔 + SSOT + 測試；寫「不可丟」 |
| 制新鎖 | 合理新形態（如第 5 介面語） | 升格本檔章節 + `row()` 加欄 + 測試 |

---

## 相關

- 殼頂2 A/B/C：`docs/governance/B100_SHELL_UNIFIED_V1.md`
- Pattern 目錄：`docs/governance/UI_PATTERN_CATALOG.md`
- 側欄 IA：`docs/governance/SIDEBAR_IA_CONTRACT_V1.md`
- 規則：`.cursor/rules/bible100-i18n-lock.mdc`
