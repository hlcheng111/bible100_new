@echo off
chcp 65001 >nul
REM 小白：雙擊一次即可常駐。之後只把 ZIP 丟進本資料夾。
cd /d "%~dp0..\..\.."
echo [info] 專案根：%CD%
echo [info] 監聽：hymn_management\docs\whatsapp_media
echo [info] 關閉本視窗 = 停止自動抽取
echo.
python hymn_management\scripts\watch_whatsapp_zip.py
if errorlevel 1 python3 hymn_management\scripts\watch_whatsapp_zip.py
pause
