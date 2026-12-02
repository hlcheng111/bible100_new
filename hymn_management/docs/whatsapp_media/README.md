# WhatsApp 匯出放置處

把匯出的 ZIP 或 `_chat.txt` 放在這裡，例如：

- `xMT1A 初級樂理.zip`
- `xCWH2. 實用聖詩學  Applied Hymnology.zip`

然後執行：

```powershell
python hymn_management/scripts/build_whatsapp_media_pages.py --extract
```

大 ZIP **不要** commit 進 Git；只提交產生的 `media_catalog.csv` 與頁面。
