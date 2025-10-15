@echo off
echo 🚀 Setting up Industrial AI Training Project...

REM Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Python is required but not installed. Please install Python 3.8 or higher.
    pause
    exit /b 1
)

REM Check if Node.js is installed
node --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Node.js is required but not installed. Please install Node.js 16 or higher.
    pause
    exit /b 1
)

echo ✅ Python and Node.js are installed

REM Setup backend
echo 📦 Setting up backend...
cd backend

REM Create virtual environment
echo Creating Python virtual environment...
python -m venv venv

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat

REM Install Python dependencies
echo Installing Python dependencies...
python -m pip install --upgrade pip
pip install -r requirements.txt

echo ✅ Backend setup complete

REM Setup frontend
echo 📦 Setting up frontend...
cd ..\frontend

REM Install Node.js dependencies
echo Installing Node.js dependencies...
npm install

echo ✅ Frontend setup complete

REM Create .env file for backend
echo 📝 Creating environment configuration...
cd ..\backend
echo # Industrial AI Training Project Environment Variables > .env
echo DEBUG=True >> .env
echo SECRET_KEY=your-secret-key-here >> .env
echo DATABASE_URL=sqlite:///./industrial_ai.db >> .env
echo OPENAI_API_KEY=your-openai-api-key-here >> .env
echo WEBSOCKET_URL=ws://localhost:8000/ws >> .env

echo ✅ Environment configuration created

REM Create data directory
echo 📁 Creating data directory...
mkdir data 2>nul
echo Sample data files will be generated here > data\README.md

echo 🎉 Setup complete!
echo.
echo To start the application:
echo 1. Backend: cd backend ^&^& venv\Scripts\activate.bat ^&^& uvicorn app.main:app --reload
echo 2. Frontend: cd frontend ^&^& npm start
echo.
echo The application will be available at:
echo - Frontend: http://localhost:3000
echo - Backend API: http://localhost:8000
echo - API Documentation: http://localhost:8000/docs
echo.
echo Good luck with the hackathon! 🏆
pause
