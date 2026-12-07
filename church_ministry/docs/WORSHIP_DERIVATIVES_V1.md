# 崇拜輕量衍生 V1（階段 3.5）

> 對齊：`PRODUCT_ROADMAP.md`、`ae_worship_suggest.js`（3.1）、`worship_season_templates_v1.json`  
> 入口：`modules/worship/worship-set-editor.html`（講道聯動／節期模板／詩集提示）

## 邊界

- **復用** `WorshipSuggest.suggestHymns`；不另寫推薦打分。  
- 模板／建議皆可忽略；寫入詩單須人手點選或確認套用。  
- 只讀詞表／link_map／source 欄位；**不改寫**中央 vocab／link_map。  
- 無版權／詩集欄＝UI 顯示「尚無」（不臆造）。

## 能力

| 能力 | 說明 |
|------|------|
| 講道－聖詩聯動 | 講題／經文關鍵字 → 對 `theme` 詞表 id → `suggestHymns` → 手動「加入詩單」 |
| 節期模板包 | 靜態 JSON；僅受控 `season_id`／`theme_ids`／`hymn_id`＋slot；套用＝複製草稿 |
| 版權／詩集提示 | 讀 source 既有 `hymnal`／`catalogNumber` 等；缺則「尚無」 |

## 模板檔

`church_ministry/data/worship_season_templates_v1.json`

- `templates[].id`、`title_zh`、`season_id`（可空）、`theme_ids[]`、`songs[{hymn_id,slot_zh,note}]`  
- `slot_zh` 必須是詩單 SLOT 中文（開場／宣召／…）

## 禁止

自動生講章、自動鎖定詩單、通知推送、跨堂、另造推薦引擎。
