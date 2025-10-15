@echo off
echo 🚀 Starting Industrial AI Training Project...

REM Check if backend is already running
netstat -an | find "8000" >nul
if %errorlevel% equ 0 (
    echo ❌ Port 8000 is already in use. Please stop the service using this port.
    pause
    exit /b 1
)

REM Check if frontend is already running
netstat -an | find "3000" >nul
if %errorlevel% equ 0 (
    echo ❌ Port 3000 is already in use. Please stop the service using this port.
    pause
    exit /b 1
)

echo ✅ Ports 8000 and 3000 are available

REM Start backend
echo 🔧 Starting backend server...
cd backend

REM Check if virtual environment exists
if not exist "venv" (
    echo ❌ Virtual environment not found. Please run setup.bat first
    pause
    exit /b 1
)

REM Activate virtual environment
call venv\Scripts\activate.bat

REM Start backend in new window
echo Starting FastAPI server on http://localhost:8000
start "Backend Server" cmd /k "uvicorn app.main:app --reload --host 0.0.0.0 --port 8000"

REM Wait a moment for backend to start
timeout /t 5 /nobreak >nul

REM Start frontend
echo 🎨 Starting frontend server...
cd ..\frontend

REM Check if node_modules exists
if not exist "node_modules" (
    echo ❌ Node modules not found. Please run setup.bat first
    pause
    exit /b 1
)

REM Start frontend in new window
echo Starting React development server on http://localhost:3000
start "Frontend Server" cmd /k "npm start"

echo.
echo 🎉 Industrial AI Training Project is starting!
echo.
echo Services:
echo - Backend API: http://localhost:8000
echo - Frontend UI: http://localhost:3000
echo - API Docs: http://localhost:8000/docs
echo.
echo Two new command windows have opened for the backend and frontend servers.
echo Close those windows to stop the services.
echo.
echo Good luck with the hackathon! 🏆
pause
