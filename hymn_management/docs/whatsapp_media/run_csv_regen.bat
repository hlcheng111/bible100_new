@echo off
REM Sheet/Excel 加列並存成 media_catalog.csv 後，再生成頁面資料。
cd /d "%~dp0..\..\.."
python hymn_management\scripts\build_whatsapp_media_pages.py --csv-only
if errorlevel 1 python3 hymn_management\scripts\build_whatsapp_media_pages.py --csv-only
echo.
echo 完成後請 Ctrl+F5 重新整理目錄頁／播放器
pause
