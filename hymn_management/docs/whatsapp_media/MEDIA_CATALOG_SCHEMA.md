# WhatsApp 課件媒體目錄 · CSV 契約

## SSOT

- 正式表：`hymn_management/docs/whatsapp_media/media_catalog.csv`
- Google Sheets：匯出／貼上同一欄位後覆蓋此 CSV，再跑腳本
- `file://` 頁面讀：`hymn_management/whatsapp_media/media_catalog_embedded.js`（由腳本生成）
- ZIP 成員清單：`*.zip-manifest.json`（文字，給 Cursor 稽核用）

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

## 與 inventory 審核模型對照

| media_catalog | inventory |
|---------------|-----------|
| license=待審核 | license_note=PENDING_AUTH_REVIEW |
| pending / ok / reject | REVIEW_MANUAL / APPROVE / REJECT |
| 目錄頁全量 | 審核台 |
| 播放器僅 ok | 發布白名單 |

## 審核規則

1. 新抽取預設：`license=待審核`、`review_status=pending`
2. 人工改為 `ok` 並填妥 license 後，跑 `--csv-only`
3. 再抽取 ZIP：**不覆蓋**已有 license／review_status／note／title
4. `reject`／`pending` 不進播放器

## 誰解 ZIP？（重要）

| 角色 | 能否讀 ZIP |
|------|------------|
| Cursor 對話直接貼 ZIP／@workspace 掃二進制 | ❌ |
| 本腳本 `zipfile`（Agent 或監聽器呼叫） | ✅ 不需手動解壓到資料夾 |
| `*.zip-manifest.json` | 文字清單；**不能代替解壓**，是解壓／讀包之後的產物 |

小白零點 bat 的本機過渡：開 `start_watch.bat` 常駐 → 只丟 ZIP 進資料夾即自動 extract+regen。  
長期：網頁上傳 + Worker（未做）。

## 更新流程

1. ZIP 放入本資料夾（或 `--zip 路徑`）→  
   `python hymn_management/scripts/build_whatsapp_media_pages.py --extract`
2. 產出：`media_catalog.csv` + `<zip名>.zip-manifest.json` + embed JS
3. 審核 CSV → `--csv-only` → 強刷目錄／播放器

## 播放策略

- 僅 `review_status=ok` 進入播放器
- YouTube：嵌入；其他：清單／新分頁
