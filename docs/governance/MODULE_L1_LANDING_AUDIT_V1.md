# 七模 · 層1 Landing／可獨立殼 審計 V1（2026-12-08 · P0–P2）

> 原則：各大模組及其**層1**都可能獨立成站／App → 需要 **index（殼）+ 側欄 + L1 landing**。  
> 共用皮：`css/b100_zone_landing.css`（kicker／H1／lead／CTA／note）。

## 模組級（L0）

| 模組 | index／殼 | 側欄 | 模組 landing | dashboard | ShellContract | 狀態 |
|------|-----------|------|--------------|-----------|---------------|------|
| 教材 | `languages/index.html` | `languages/index_cn.html` | `_landing/home.html` | 可選 | ✓ 已掛 | 可獨立 |
| 研讀 | `bible_study/index.html` | `sidebar.html` | `_landing/home.html` | `dashboard.html` | ✓ | 可獨立 |
| 難題 | Hub：`sidebar_landing`＋內容；Standalone：`qna/index.html`＝工作桌 | `sidebar_landing.html` | `_landing/home.html` | 無 | 內容桌非雙 iframe 殼 | 見下註 |
| 教會 | `church_ministry/index.html` | `sidebar_church_layout_v1` | `gateway` | ✓ | ✓ | 金樣 |
| 樂以載道 | `hymn_management/index.html` | `sidebar_lexidao` | `practical…/landing.html` | ✓ | ✓ | 可獨立 |
| 學校 | `school_management/index.html` | `sidebar.html` | `_landing/home.html` | ✓ | ✓ | 可獨立 |
| AI | `ai_tools/index.html` | `sidebar_lab.html` | `_landing/home.html` | ✓ | ✓ | 可獨立 |

**Q&A 註：** Hub 預設右欄＝`_landing/home.html`；`qna/index.html` 是題庫工作桌（自帶內欄），不是第二套 Hub 殼。獨立上雲可開 `qna/index.html` 單頁桌，或日後再包薄殼。

## 層1 soft landing（P0 已補）

| 模組 | 層1 | landing | modes／側欄 |
|------|-----|---------|-------------|
| 教材 | 百步 steps | `_landing/steps.html` | 頂2「百步」＋側欄首鏈 |
| 教材 | 四寶 | `t4_landing.html` | 有 |
| 研讀 | commentary／interlinear／deepen／versions… | 見 `_landing/*` | 有 |
| 學校 | workbench | `_landing/workbench.html` | 頂2＋側欄 |
| 學校 | graduation | `_landing/graduation.html` | 頂2＋側欄 |
| AI | smart／workbench／ministry／plan | `_landing/{smart,workbench,ministry,plan}.html` | 頂2＋側欄（**留 AI 側欄**） |
| Q&A | ask／bank | `_landing/ask.html`、`bank.html` | 頂2 已開；預設進 home |
| 教會 A–H | 區 landing | `_landing/{zone}.html` | 金樣 |

## 波次狀態

| 波 | 內容 | 狀態 |
|----|------|------|
| P0 | 缺 soft landing 補齊 | **完成** |
| P1 | 統一 `b100_zone_landing.css` 皮 | **完成**（新頁用；舊大 landing 可漸遷） |
| P2 | ShellContract 掛載＋可獨立上雲清單 | **完成** → `STANDALONE_CLOUD_READY_V1.md` |
