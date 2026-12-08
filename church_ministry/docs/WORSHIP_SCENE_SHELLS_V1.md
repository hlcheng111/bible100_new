# 崇拜場景殼 V1（階段 3.4）

> 2026-05-06 · 詩班／小組·禮儀／個人靈修  
> 對齊：`PRODUCT_ROADMAP.md`、`WORSHIP_SET_CONTRACT_V1.md`、`CONTROLLED_VOCAB.md`

## 目標

同一套 `hymn_id`＋link_map＋規則建議，服務主日以外場景。  
**薄殼**：選詩、深鏈、本堂備註、可選匯入主日 Worship Set（人確認）。

## 資料鍵

| 鍵 | 用途 |
|----|------|
| `worship_scene_set_v1` | 場景詩單列表（**唯一**場景業務鍵） |
| `worship_devotion_notes_v1` | 個人靈修筆記（依 `hymn_id`） |
| `worship_sunday_plan_v1` | 主日 canonical（場景頁只讀／可選匯入，不另造第三套主日鍵） |

### Scene set 一筆

```json
{
  "id": "scene-…",
  "kind": "rehearsal|smallgroup|personal_pack",
  "title": "",
  "date": "YYYY-MM-DD",
  "theme_term_id": "",
  "season": "",
  "liturgy_template": "",
  "plan_id": "",
  "songs": [
    { "hymn_id": "", "title_cache": "", "slot": "其他", "sort": 0, "note": "" }
  ],
  "notes": "",
  "updatedAt": ""
}
```

- `kind`：`rehearsal` 詩班 · `smallgroup` 小組／禮儀 · `personal_pack` 靈修小包  
- `liturgy_template`（可空）：`repentance`｜`comfort`｜`sending`｜`wedding`｜`funeral`｜`confirmation`  
- 歌曲列真相＝`hymn_id`；建議可忽略  

### 靈修筆記

```json
{ "version": 1, "notes": { "<hymn_id>": { "text": "", "updatedAt": "" } } }
```

## 頁面

| 頁 | 路徑 |
|----|------|
| 詩班 | `modules/worship/worship-scene-choir.html` |
| 小組／禮儀 | `modules/worship/worship-scene-group.html` |
| 靈修 | `modules/worship/worship-scene-devotion.html` |
| API | `js/ae_worship_scene_sets.js` |

## 禁止

- 另造主日歌單鍵；複製課文進場景存檔  
- 自動改中央 vocab／link_map  
- 3.3 工單／強制派工／跨教會（標「功能未開放」）  
- 為無標籤曲目假裝完整建議  

## 與主日關係

場景可「匯出 hymn_id 列表到目前主日詩單」——須使用者確認；預設不聯動。
