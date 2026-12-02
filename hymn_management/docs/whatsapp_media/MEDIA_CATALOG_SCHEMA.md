# WhatsApp 課件媒體目錄 · CSV 契約

## SSOT

- 正式表：`hymn_management/docs/whatsapp_media/media_catalog.csv`
- Google Sheets：匯出／貼上同一欄位後覆蓋此 CSV，再跑腳本
- `file://` 頁面讀：`hymn_management/whatsapp_media/media_catalog_embedded.js`（由腳本生成）

## 欄位（第一列表頭凍結）

| 欄位 | 說明 |
|------|------|
| course_id | `MT1A` / `CWH2` / … |
| course_name | 顯示名稱 |
| title | 標題或訊息摘要 |
| url | 完整網址 |
| media_type | `youtube` / `vimeo` / `drive` / `audio` / `video` / `pdf` / `link` |
| date | WhatsApp 訊息日期（可空） |
| note | 備註（可空） |
| source_group | 來源群／檔名 |
| license | 授權：`待審核`／`自有原創`／`CC-BY`／`禁止使用` 等 |
| review_status | `pending`／`ok`／`reject`（**播放器只顯示 ok**） |

## 審核規則

1. 新抽取預設：`license=待審核`、`review_status=pending`
2. 人工在 CSV／Sheets 改為 `ok` 並填妥 license 後，跑 `--csv-only`
3. 再抽取 ZIP 時：**不會覆蓋**已有的 license／review_status／note／title
4. `reject` 或 `pending` 不會出現在播放器清單

## 更新流程

1. **舊匯出**：把 WhatsApp ZIP／TXT 放進本資料夾 →  
   `python hymn_management/scripts/build_whatsapp_media_pages.py --extract`
2. **審核**：改 `review_status`／`license` →  
   `python hymn_management/scripts/build_whatsapp_media_pages.py --csv-only`
3. 瀏覽器打開 `hymn_management/whatsapp_media/index.html`（或總站詩歌管理右欄）強刷。

## 播放策略

- 僅 `review_status=ok` 進入播放器
- YouTube：嵌入；其他類型：清單／新分頁開啟
