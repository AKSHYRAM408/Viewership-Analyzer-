@echo off
echo Starting Sports Viewership Intelligence System...
start cmd /k ".\venv\Scripts\python.exe -m uvicorn api.main:app --host 127.0.0.1 --port 8000"
timeout /t 5
start frontend\index.html
echo System started. Use the dashboard in your browser.
