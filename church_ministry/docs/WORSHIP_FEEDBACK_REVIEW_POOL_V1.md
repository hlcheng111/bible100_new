# 崇拜實務反饋 · 審核池契約 V1

> 2026-05-06 · 階段 2C  
> 對齊：[`PRODUCT_ROADMAP.md`](./PRODUCT_ROADMAP.md)、[`WORSHIP_SET_CONTRACT_V1.md`](./WORSHIP_SET_CONTRACT_V1.md)、[`../../hymn_management/docs/CONTROLLED_VOCAB.md`](../../hymn_management/docs/CONTROLLED_VOCAB.md)

## 憲法對齊

1. 樂以載道中央庫（詞表、link_map、課、pit 正式檔）＝**唯讀**，業務不得直接改。  
2. 崇拜／詩班／小組現場發現的問題 → **先進審核池** → `approved` 後由**維護者人工**更新中央。  
3. 系統**不自動 apply** 進中央檔（階段 2／3 皆然，除非日後另開契約）。  
4. 只傳 ID：`hymn_id`、`plan_id`、建議 `term_id`；禁止把整篇課文複製進反饋當「新真相」。

## 反饋類型（封閉）

| type id | 說明 |
|---------|------|
| `congregational_difficulty` | 會眾難唱／難懂／節奏吃力 |
| `tag_correction` | 建議改節期／主題／難度等（只提詞表 `term_id`） |
| `pit_lesson` | 課／Lab／教材痛點（課程向 pit） |
| `pit_worship` | 崇拜現場實務痛點（程序、短稿、領詩） |
| `link_fix` | 深鏈失效、缺譜／投影／課資源 |

## 狀態機

```text
draft → pending_review → approved | rejected
                              ↓
                         applied（可選）
```

| 狀態 | 含義 |
|------|------|
| `draft` | 本堂草稿，尚未送審 |
| `pending_review` | 等待審核 |
| `approved` | 審核通過；**仍須人工改中央** |
| `rejected` | 不採納（可留 reviewer_notes） |
| `applied` | 維護者已手動改完中央並勾記（系統不代改檔） |

## 一筆最小欄位

見機讀：`hymn_management/data/worship_feedback_review_pool_v1.schema.json`

必填概念：`feedback_id`、`type`、`summary`、`status`、`submitted_at`  
強烈建議：`hymn_id`（整場性反饋可空，但須在 detail 說明）  
可選：`plan_id`、`detail`、`suggested_term_ids[]`、`submitter_label`、`reviewer_notes`、`reviewed_at`、`review_checks`

## 三角色審核（本堂可一人分三次勾）

| 角色 | 看什麼 |
|------|--------|
| 小白可讀 | 摘要是否讓非專業同工看得懂 |
| 神學／牧養 | 建議是否妥當、會否誤導會眾 |
| UI／資料契約 | `hymn_id`／`term_id` 是否合法、會否造成雙真相 |

本堂三角色可一人分三次勾。跨教會專家池見階段 4：`WORSHIP_CROSS_CHURCH_V1.md`（預設關閉；本堂反饋欄 `share_cross_church` 預設 false）。

## 存放邊界

| 層 | 位置 | 讀寫 |
|----|------|------|
| 本堂草稿池 | `localStorage` 鍵 **`worship_feedback_review_pool_v1`** | 本堂可寫 |
| 可選匯出／inbox | `hymn_management/data/worship_feedback_review_pool_inbox/` | 人工放置 JSON；**非**中央真相 |
| 中央詞表／link_map／課 | `controlled_vocab_v1.json`、`worship_hymn_link_map_v1.json`、課文等 | 僅維護者在 `approved` 後**手動**改 |

說明：此鍵是**反饋業務鍵**，不是第三套歌單鍵；詩單仍唯一 `worship_sunday_plan_v1`。

## 空殼頁

`church_ministry/modules/worship/worship-feedback-inbox.html`  
用途：建立／列出草稿、推進狀態、匯出 JSON。  
`approved` 時必須提示：請人工更新中央；本頁不改中央檔。

## 禁止事項

- 反饋通過後自動改 `CONTROLLED_VOCAB`／link_map／課文  
- 用自由字串發明新正式標籤（建議只能引用既有 `term_id`）  
- 把 PII（電話、完整身分）寫進公開可同步的反饋正文  
- 未審核就當正式 pit／標籤使用  
- 與詩單 canonical 混用同一 localStorage 鍵  

## 與階段 3／4

- 階段 3：詩單統計／推薦可**讀取**已 `applied` 的教訓摘要（仍不自動改庫）。  
- 階段 4：跨教會審核池另約租戶與 opt-in；本契約預設本堂私有。
