# 受控詞表 CONTROLLED_VOCAB（V1）

> 2026-05-06 · 階段 2A  
> 機讀 SSOT：[`../data/controlled_vocab_v1.json`](../data/controlled_vocab_v1.json)  
> 產品憲法：[`../../church_ministry/docs/PRODUCT_ROADMAP.md`](../../church_ministry/docs/PRODUCT_ROADMAP.md)  
> 詩單契約：[`../../church_ministry/docs/WORSHIP_SET_CONTRACT_V1.md`](../../church_ministry/docs/WORSHIP_SET_CONTRACT_V1.md)

## 定位

- **找歌／崇拜策劃用的封閉標籤**，不是 111 科學科代碼，也不是分析長文。  
- 正式欄位存 **`id`（英文蛇形）**；畫面可顯示 `zh`。  
- 樂以載道為中央唯讀真相；A／F、Smart Ministry **不得**私自發明同義正式標籤。

## 維度一覽

| 維度 | JSON key | 用途 |
|------|----------|------|
| 節期 | `season` | 教會年；與 `js/hymn_liturgical_calendar.js` 的 `code` **同一套 id** |
| 崇拜位置 | `worship_slot` | 開場／宣召／敬拜／回應／差遣／聖餐／其他 |
| 難度 | `difficulty` | 會眾易唱程度；未評＝`unknown` |
| 主題 | `theme` | 崇拜／神學主題短表（封閉） |
| 歌詞類型 | `lyric_type` | 可選；對齊聖詩學分析 |

同義詞只進各 term 的 `aliases`，**不另開主碼**。

## 清洗規範（強制）

1. 新增標籤＝改本詞表（MD 說明 + JSON），經人審後入庫。  
2. 禁止在詩單／工單把自由字串當成可篩選正式標籤（備註欄除外，備註非標籤）。  
3. 「悔改／認罪／悔罪」→ 統一 `theme:repentance`（aliases 吸納）。  
4. 節期中文「預苦期／大齋期」→ 統一 `season:lent`。  
5. Worship Set 若 UI 仍顯示中文 slot，對照 JSON `slot_zh_to_id` 轉正式 id；契約允許顯示快取中文。  
6. 沒有把握就不掛碼；消費端顯示「尚無」，禁止臆造。  
7. `conflict_hints` 僅供階段 3 引擎參考；階段 2 **不執行**自動擋歌。

## 與其他體系的分界

| 體系 | 關係 |
|------|------|
| 111 科／學科山脈 | **不是**本詞表；勿把科號當 theme id |
| 十五看法／五旅 | 內容視角；深鏈用 link_map，不塞進 theme |
| Unit／Lab | 課程資源 id；掛在 link_map／裝備標籤，不替代 theme |
| `source-hymns.json` | 曲目主索引；標籤另掛 link_map 或日後 meta，不改 2000 頁正文 |

## 誰可以讀

- 樂以載道工具、A／F Worship Set（唯讀拉取）  
- Smart Ministry 裝備標籤若引用，只能用本表 `id`  
- 推薦／衝突／統計：**標籤覆蓋不足時不得假裝完整**（見 PRODUCT_ROADMAP 憲法）

## 掛載位置（階段 2B）

核心抽樣聖詩的受控碼寫在：

`hymn_management/data/worship_hymn_link_map_v1.json`

可選欄位：`seasons[]`、`slots[]`、`themes[]`、`difficulty`、`lyric_type`（皆為詞表 id）。  
缺欄＝尚未標註＝UI「尚無」。

## 變更流程

1. 改 `controlled_vocab_v1.json`（遞增說明於 `updated`）  
2. 同步本 MD 維度說明（若有新維度）  
3. 勿在業務模組硬編碼另一份同義列表  
