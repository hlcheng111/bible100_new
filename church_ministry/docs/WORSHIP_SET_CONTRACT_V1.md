# Worship Set 契約 V1（崇拜詩單）

> 2026-05-06 · 階段 1 · 憲法級邊界（實作已落地編輯器）  
> 產品：崇拜管理系統（三模組互通，非孤島）

## 模組邊界

| 模組 | 職責 | 不負責 |
|------|------|--------|
| `hymn_management`（樂以載道） | 唯讀：`hymn_id`、關聯表、譜／投影／Unit／Lab／分析 | 不存詩單、不排班 |
| 教會 A／F | 可寫：Worship Set、程序、匯出、本堂備註 | 不複製聖詩正文／課文 |
| Smart Ministry | 人／工單（階段 1 不動） | — |

跨模組只傳：`hymn_id`、`plan_id`、`member_id`、`term_id`。  
系統只建議，不強制派工、不強制決定詩單。

## Canonical 儲存（禁止第三套鍵）

| 鍵 | 用途 |
|----|------|
| `worship_sunday_plan_v1` | **唯一**詩單／主日策劃列表（canonical） |
| `worship_sunday_plan_active_id` | 目前編輯中的 `plan_id` |
| `hymn_playlist_services` | **舊鍵**；階段 1 啟動時一次性遷移後**只讀不寫** |

## Plan schema（最小）

```json
{
  "id": "plan-…",
  "date": "YYYY-MM-DD",
  "liturgySeason": "",
  "theme": "",
  "owner": "",
  "status": "draft",
  "pulpit": { "speaker": "", "sermonTitle": "", "scripture": "", "status": "" },
  "songs": [],
  "teams": {},
  "rehearsal": {},
  "pipeline": {},
  "source": "manual|demo|migrated_playlist",
  "updatedAt": "ISO-8601"
}
```

- `id`＝`plan_id`
- 經文放 `pulpit.scripture`
- 負責人：`owner`（可與 `teams.worship_lead` 同步顯示）
- `status`：`draft`｜`used`｜`archived`（階段 1 以 draft／used 為主）

## Song row schema

```json
{
  "hymn_id": "hymn_most_0121",
  "title_cache": "奇異恩典",
  "slot": "回應",
  "sort": 0,
  "note": "",
  "status": "draft"
}
```

- **真相**：`hymn_id`（缺則 UI 標「待補 ID」，不可當正式完成）
- **顯示快取**：`title_cache`（可從 `source-hymns.json` 刷新）；舊欄 `title` 讀入時併入 `title_cache`
- **slot**：UI 可顯示中文（開場｜宣召｜敬拜｜回應｜差遣｜聖餐｜其他）；正式碼見受控詞表 `worship_slot`（`opening`／`call`／`praise`／`response`／`sending`／`communion`／`other`）。對照：`controlled_vocab_v1.json` → `slot_zh_to_id`。

## 受控詞表（階段 2）

- 人讀：`hymn_management/docs/CONTROLLED_VOCAB.md`  
- 機讀：`hymn_management/data/controlled_vocab_v1.json`  
- 節期／主題／難度等**只准用詞表 `id`**；業務端禁止私自發明同義正式標籤。

## 唯讀關聯表

路徑：`hymn_management/data/worship_hymn_link_map_v1.json`  
欄位：`ppt`／`lesson`／`analyze`／`lab`／`source_page`（相對 `hymn_management/`；空＝UI「尚無」）  
可選標籤（皆為詞表 id）：`seasons[]`／`slots[]`／`themes[]`／`difficulty`／`lyric_type`  
可選：`core_index`（對齊樂以載道二十六首範本編號字串 `"01"`…`"25"`）  
覆蓋狀態表：`hymn_management/data/worship_core26_link_status_v1.json`  
禁止臆造標籤或複製課文進詩單。

## 選詩源

`hymn_management/data/source-hymns.json` → 以 `id` 為 `hymn_id`。

## 匯出

- 純文字崇拜程序表（本機產生）
- 投影：寫入 `ppt_generator_hymn_ids` 並開啟 `ppt_generator.html?ids=…&from=playlist`

## 實務反饋（階段 2C）

崇拜現場痛點**不得**直接改中央詞表／link_map／課文。  
流程與狀態機見：[`WORSHIP_FEEDBACK_REVIEW_POOL_V1.md`](./WORSHIP_FEEDBACK_REVIEW_POOL_V1.md)  
空殼頁：`modules/worship/worship-feedback-inbox.html`（本機鍵 `worship_feedback_review_pool_v1`；通過後僅人工改庫）。

## 階段 3.1／3.2（已開）

- **規則建議**：只從 `worship_hymn_link_map` 已標籤曲目建議；無標籤不進池；結果可忽略。  
- **衝突提示**：讀 `controlled_vocab_v1.json` → `conflict_hints`；黃標，不強制擋加入。  
- **本堂統計**：讀 `worship_sunday_plan_v1` 常唱／久未／主題·節期缺口。  
- 實作：`church_ministry/js/ae_worship_suggest.js` · `worship-set-editor.html`

## 場景殼（階段 3.4）

見 [`WORSHIP_SCENE_SHELLS_V1.md`](./WORSHIP_SCENE_SHELLS_V1.md)。  
鍵 `worship_scene_set_v1`（kind＝rehearsal｜smallgroup｜personal_pack）；與主日鍵分離。

## 階段 1／延後不做

案例庫、跨教會、工單報名、Smart Ministry 裝備標籤（**3.3 延後**）、強制派工。
