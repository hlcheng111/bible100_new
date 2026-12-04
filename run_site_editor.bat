@echo off
chcp 65001 >nul
setlocal EnableExtensions
cd /d "%~dp0"

set "EDITOR_URL=http://127.0.0.1:8090/tools/site_editor/index.html"
set "PORT=8090"

echo.
echo  ========================================
echo   Site Editor · 僅本機維護（不可上雲）
echo  ========================================
echo.
echo  雙擊本檔即可；瀏覽器會自動開，不必手打網址。
echo  會友看站請用 index.html（不要叫會友開 localhost）。
echo.
echo  關閉標題含 SiteEditor-%PORT% 的視窗 = 停止伺服器。
echo.

where py >nul 2>&1 && set "PY=py -3" && goto :have_py
where python >nul 2>&1 && set "PY=python" && goto :have_py
echo [錯誤] 找不到 Python 3。請先安裝並勾「Add to PATH」後再雙擊本檔。
pause
exit /b 1

:have_py
REM 健康檢查：必須能打開 Site Editor 頁（光 8090 有回應不夠）
call :probe_editor
if not errorlevel 1 (
  echo  偵測到 Site Editor 已就緒，直接開啟…
  start "" "%EDITOR_URL%"
  goto :done
)

echo  8090 未就緒或舊行程壞掉，正在清理後重啟…
call :kill_port
ping -n 2 127.0.0.1 >nul

start "Bible100-SiteEditor-%PORT%" /min cmd /c "cd /d ""%~dp0"" && %PY% -m http.server %PORT% --bind 127.0.0.1"

echo  等待伺服器就緒…
set /a _n=0
:wait_loop
set /a _n+=1
call :probe_editor
if not errorlevel 1 goto :ready
if %_n% geq 40 goto :timeout
ping -n 1 127.0.0.1 >nul
goto :wait_loop

:timeout
echo [錯誤] 等了約 40 秒仍未就緒。
echo   請在本專案根目錄手動執行：
echo     %PY% -m http.server %PORT% --bind 127.0.0.1
echo   再開：%EDITOR_URL%
echo.
echo   若仍 ERR_EMPTY_RESPONSE，請執行：
echo     netstat -ano ^| findstr :%PORT%
echo   結束佔用 PID 後再雙擊本檔。
pause
exit /b 1

:ready
start "" "%EDITOR_URL%"
echo  已開啟瀏覽器。
echo  正確網址：%EDITOR_URL%
echo  （不是 tools/html_editor.html；那是輕量草稿編輯器。）
echo.

:done
pause
exit /b 0

:probe_editor
%PY% -c "import urllib.request; r=urllib.request.urlopen('%EDITOR_URL%', timeout=2); b=r.read(4000); raise SystemExit(0 if (getattr(r,'status',200)==200 and (b'Site Editor' in b or b'se-app' in b or b'se-top' in b)) else 1)" >nul 2>&1
exit /b %ERRORLEVEL%

:kill_port
powershell -NoProfile -ExecutionPolicy Bypass -Command "Get-NetTCPConnection -LocalPort %PORT% -State Listen -ErrorAction SilentlyContinue | ForEach-Object { Stop-Process -Id $_.OwningProcess -Force -ErrorAction SilentlyContinue }" >nul 2>&1
REM 相容舊環境：再用 netstat 掃一次
for /f "tokens=5" %%P in ('netstat -ano ^| findstr ":%PORT% " ^| findstr LISTENING') do (
  taskkill /F /PID %%P >nul 2>&1
)
exit /b 0
