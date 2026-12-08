# 可獨立上雲清單 V1（2026-12-08 · P2）

> 驗收仍以本機 `file:///…/index.html` 為準。上雲＝用戶明確說「上云」後才 sync／FTP ZIP。  
> 「可獨立」＝該模組 `index.html` 可單獨雙擊／單獨掛到子網域，含頂欄＋`sidebarFrame`＋`contentFrame`，並掛 `B100ShellContract.validate`。

## 清單

| 模組 | 獨立入口 | ShellContract | 預設側欄 | 預設內容 | 可獨立上雲？ | 備註 |
|------|----------|---------------|----------|----------|--------------|------|
| 總站 Hub | `index.html` | ✓ | 依 mode | 依 mode | 主站 | 正式殼 |
| 教材 | `languages/index.html` | ✓（P2 掛） | `index_cn.html` 等 | 語種 landing | **是** | 多語 topbar 切側欄 |
| 研讀 | `bible_study/index.html` | ✓ | `sidebar.html` | `_landing/home.html` | **是** | |
| 教會 | `church_ministry/index.html` | ✓ | `sidebar_church_layout_v1` | `_landing/gateway.html` | **是** | 金樣 |
| 樂以載道 | `hymn_management/index.html` | ✓ | `sidebar_lexidao` | PH landing | **是** | |
| 學校 | `school_management/index.html` | ✓ | `sidebar.html` | `_landing/home.html` | **是** | |
| AI Lab | `ai_tools/index.html` | ✓ | `sidebar_lab.html` | `_landing/home.html` | **是** | Smart／Plan 捷徑只換右欄 |
| 門訓動力 | `disciple_dynamics/index.html` | ✓ | 模組側欄 | dashboard | **是** | 掛在教材頂2 |
| 智慧事奉 | `smart_ministry/index.html` | ✓ | 自有側欄 | landing | **是** | 亦可從 AI 軟 landing 進入 |
| 難題 Q&A | `qna/index.html` | 內容桌 | Hub 用 `sidebar_landing` | home／ask／bank soft | **條件式** | 非標準雙 iframe；Hub 路徑已齊 soft landing |
| 教會規劃 | `church_planning/` 內容頁 | Hub 外層雙欄 | `sidebar_plan` | `index_plan` | Hub 內優先 | 勿殼中殼 |

## 契約檢查（開發）

各獨立殼應：

1. 有 `.topbar`／`.shell-toolbar`／`#topWrap` 之一  
2. `iframe#sidebarFrame` 或 `name="sidebarFrame"`  
3. `iframe#contentFrame` 或 `name="contentFrame"`  
4. 載入 `js/shell_contract.js` 並 `B100ShellContract.validate('…/index.html')`  
5. 有 `postMessage` relay（`bible100-shell`／`navigate`）若需與總站互通  

靜態回歸：`python tests/test_soft_landings_p0.py` · `python tests/test_b100_module_nav_contract.py`

## 層1 不必每區一個殼

層1 以 **soft landing** 為獨立 App 首屏即可；真正雙欄殼仍用模組 L0 `index.html`。日後若某區要拆子網域，再複製 L0 契約並鎖預設 `?focus=`。
