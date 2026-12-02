@echo off
REM 把 WhatsApp 匯出 ZIP/TXT 放在本資料夾後雙擊，或於專案根目錄執行。
cd /d "%~dp0..\..\.."
python hymn_management\scripts\build_whatsapp_media_pages.py --extract
if errorlevel 1 python3 hymn_management\scripts\build_whatsapp_media_pages.py --extract
echo.
echo 完成後請用 file:// 打開 hymn_management\whatsapp_media\index.html 並 Ctrl+F5
pause
