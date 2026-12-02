# WhatsApp 匯出放置處

## 本機先對齊分支（否則看不到 .bat）

```powershell
cd C:\Users\hlche\.cursor\bible100_new
git fetch origin
git checkout cursor/whatsapp-media-catalog-dcf0
git pull
```

## 放 ZIP／TXT

例如（檔名可用）：

- `xMT1A 初級樂理的 WhatsApp 對話.zip`（會對應 MT1A）
- `xCWH2. 實用聖詩學  Applied Hymnology.zip`

## 抽取

雙擊 `run_extract_catalog.bat`，或：

```powershell
cd C:\Users\hlche\.cursor\bible100_new
python hymn_management\scripts\build_whatsapp_media_pages.py --extract
```

新列預設：`license=待審核`、`review_status=pending`。

## 審核 → 再生頁

在 `media_catalog.csv` 把要播的改 `review_status=ok` 並填 `license`，再雙擊 `run_csv_regen.bat`。

播放器**只顯示 ok**。大 ZIP **不要** commit（已在 `.gitignore` 的 `*.zip`）。

> Cloud Agent 讀不到你 Windows 本機路徑；代跑抽取請在本機執行，或把 ZIP 附到對話／同步進 Agent 工作區後再說「代跑」。
