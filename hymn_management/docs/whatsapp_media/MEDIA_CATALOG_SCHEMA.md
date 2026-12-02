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

## 更新流程

1. **舊匯出**：把 WhatsApp ZIP／TXT 放進本資料夾 →  
   `python hymn_management/scripts/build_whatsapp_media_pages.py --extract`
2. **Sheet 加列**：編輯 CSV（或從 Sheets 下載覆蓋）→  
   `python hymn_management/scripts/build_whatsapp_media_pages.py --csv-only`
3. 瀏覽器打開 `hymn_management/whatsapp_media/index.html`（或總站詩歌管理右欄）強刷。

## 播放策略

- YouTube：播放器頁嵌入
- 其他類型：目錄／播放器左側清單，點擊新分頁開啟
