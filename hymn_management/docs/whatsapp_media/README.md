# WhatsApp 匯出放置處

## 小白零點 extract bat（推薦）

1. 雙擊一次 `start_watch.bat`（可放進開機啟動）
2. 之後只把 ZIP **丟進本資料夾**
3. 自動：抽連結 → `media_catalog.csv` + `*.zip-manifest.json` → 重生頁面

或對 Cursor Agent 說：「ZIP 已放好，請跑 extract」（Agent 用 Python `zipfile`，**不必**你先手動解壓）。

## 手動／相容舊流程

```powershell
python hymn_management/scripts/build_whatsapp_media_pages.py --extract
python hymn_management/scripts/build_whatsapp_media_pages.py --extract --zip "xMT1A 初級樂理的 WhatsApp 對話.zip"
```

大 ZIP **不要** commit；只提交 CSV、manifest、頁面。
