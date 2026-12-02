@echo off
REM 把 WhatsApp 匯出 ZIP/TXT 放在本資料夾後雙擊。
REM 例：xMT1A 初級樂理的 WhatsApp 對話.zip
cd /d "%~dp0..\..\.."
echo [info] 專案根：%CD%
echo [info] 掃描：hymn_management\docs\whatsapp_media\*.zip / *.txt
dir /b "hymn_management\docs\whatsapp_media\*.zip" 2>nul
dir /b "hymn_management\docs\whatsapp_media\*.txt" 2>nul
echo.
python hymn_management\scripts\build_whatsapp_media_pages.py --extract
if errorlevel 1 python3 hymn_management\scripts\build_whatsapp_media_pages.py --extract
echo.
echo 完成後：開 media_catalog.csv 把要播的改 review_status=ok + 填 license
echo 再雙擊 run_csv_regen.bat，然後 Ctrl+F5 開 whatsapp_media\index.html
pause
