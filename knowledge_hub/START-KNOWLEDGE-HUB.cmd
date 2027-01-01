@echo off
cd /d "%~dp0"
echo Starting Knowledge Hub Local Search Console on http://127.0.0.1:8787 ...
start "" "http://127.0.0.1:8787/"
python server.py --host 127.0.0.1 --port 8787
pause
