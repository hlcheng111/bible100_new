# WhatsApp 匯出放置處

把匯出的 ZIP 或 `_chat.txt` 放在這裡，例如：

- `xMT1A 初級樂理.zip`
- `xCWH2. 實用聖詩學  Applied Hymnology.zip`

然後執行（或雙擊 `run_extract_catalog.bat`）：

```powershell
python hymn_management/scripts/build_whatsapp_media_pages.py --extract
```

新抽出列預設：`license=待審核`、`review_status=pending`。  
在 `media_catalog.csv` 把要播的改成 `review_status=ok` 並填 license，再：

```powershell
python hymn_management/scripts/build_whatsapp_media_pages.py --csv-only
```

播放器**只顯示 ok**。大 ZIP **不要** commit；只提交 CSV 與頁面。
