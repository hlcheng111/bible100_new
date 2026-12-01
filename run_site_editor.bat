@echo off
chcp 65001 >nul
setlocal
cd /d "%~dp0"
echo.
echo  Site Editor · 僅本機維護（不上雲）
echo  會友入口請用 index.html（上雲零折騰），不要用 8090。
echo.
echo  啟動 http://127.0.0.1:8090/tools/site_editor/index.html
echo  關閉本視窗即停止伺服器。
echo.
where py >nul 2>&1 && (
  start "" "http://127.0.0.1:8090/tools/site_editor/index.html"
  py -3 -m http.server 8090 --bind 127.0.0.1
  goto :eof
)
where python >nul 2>&1 && (
  start "" "http://127.0.0.1:8090/tools/site_editor/index.html"
  python -m http.server 8090 --bind 127.0.0.1
  goto :eof
)
echo [錯誤] 找不到 Python。請安裝 Python 3 後再試。
pause
