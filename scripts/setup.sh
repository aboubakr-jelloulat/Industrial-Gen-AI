#!/bin/bash

# Industrial AI Training Project Setup Script
# This script sets up the development environment for the hackathon preparation project

echo "🚀 Setting up Industrial AI Training Project..."

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is required but not installed. Please install Python 3.8 or higher."
    exit 1
fi

# Check if Node.js is installed
if ! command -v node &> /dev/null; then
    echo "❌ Node.js is required but not installed. Please install Node.js 16 or higher."
    exit 1
fi

echo "✅ Python and Node.js are installed"

# Setup backend
echo "📦 Setting up backend..."
cd backend

# Create virtual environment
echo "Creating Python virtual environment..."
python3 -m venv venv

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Install Python dependencies
echo "Installing Python dependencies..."
pip install --upgrade pip
pip install -r requirements.txt

echo "✅ Backend setup complete"

# Setup frontend
echo "📦 Setting up frontend..."
cd ../frontend

# Install Node.js dependencies
echo "Installing Node.js dependencies..."
npm install

echo "✅ Frontend setup complete"

# Create .env file for backend
echo "📝 Creating environment configuration..."
cd ../backend
cat > .env << EOF
# Industrial AI Training Project Environment Variables
DEBUG=True
SECRET_KEY=your-secret-key-here
DATABASE_URL=sqlite:///./industrial_ai.db
OPENAI_API_KEY=your-openai-api-key-here
WEBSOCKET_URL=ws://localhost:8000/ws
EOF

echo "✅ Environment configuration created"

# Create data directory
echo "📁 Creating data directory..."
mkdir -p data
echo "Sample data files will be generated here" > data/README.md

echo "🎉 Setup complete!"
echo ""
echo "To start the application:"
echo "1. Backend: cd backend && source venv/bin/activate && uvicorn app.main:app --reload"
echo "2. Frontend: cd frontend && npm start"
echo ""
echo "The application will be available at:"
echo "- Frontend: http://localhost:3000"
echo "- Backend API: http://localhost:8000"
echo "- API Documentation: http://localhost:8000/docs"
echo ""
echo "Good luck with the hackathon! 🏆"
