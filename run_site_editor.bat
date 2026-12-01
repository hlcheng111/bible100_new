@echo off
chcp 65001 >nul
setlocal
cd /d "%~dp0"

echo.
echo  ========================================
echo   Site Editor · 僅本機維護（不可上雲）
echo  ========================================
echo.
echo  你只要雙擊本檔即可（維護端零折騰）。
echo  瀏覽器會自動開啟，不必手打 8090。
echo.
echo  會友看站請用 index.html（上雲零折騰），
echo  永遠不要叫會友開 localhost。
echo.
echo  關閉本黑色視窗 = 停止編輯器伺服器。
echo.

where py >nul 2>&1 && set "PY=py -3" && goto :have_py
where python >nul 2>&1 && set "PY=python" && goto :have_py
echo [錯誤] 找不到 Python 3。請先安裝後再雙擊本檔。
pause
exit /b 1

:have_py
REM 若 8090 已被佔用，先提示；仍嘗試開啟
%PY% -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8090/', timeout=1)" >nul 2>&1
if not errorlevel 1 (
  echo  偵測到 8090 已在跑，直接開啟編輯器…
  start "" "http://127.0.0.1:8090/tools/site_editor/index.html"
  goto :eof
)

start "Bible100-SiteEditor-8090" /min cmd /c "%PY% -m http.server 8090 --bind 127.0.0.1"

echo  等待伺服器就緒…
set /a _n=0
:wait_loop
set /a _n+=1
%PY% -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8090/tools/site_editor/index.html', timeout=1)" >nul 2>&1
if not errorlevel 1 goto :ready
if %_n% geq 30 goto :timeout
ping -n 1 127.0.0.1 >nul
goto :wait_loop

:timeout
echo [警告] 等了約 30 秒仍未就緒。請稍候手動開：
echo   http://127.0.0.1:8090/tools/site_editor/index.html
pause
goto :eof

:ready
start "" "http://127.0.0.1:8090/tools/site_editor/index.html"
echo  已開啟瀏覽器。此視窗可關閉；若要停伺服器，請關掉標題含 SiteEditor-8090 的視窗。
echo.
pause
