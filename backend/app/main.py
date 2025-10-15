"""
Industrial AI Training Project - Main FastAPI Application
"""

from fastapi import FastAPI, HTTPException, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from contextlib import asynccontextmanager
import asyncio
import json
from typing import List, Dict, Any
import uvicorn

from app.api import (
    predictive_maintenance,
    chatbot,
    industrial_copilot,
    energy_optimization,
    production_optimization,
    crisis_coach,
    supply_chain,
    scaling_detection
)
from app.services.data_generator import DataGenerator
from app.services.websocket_manager import WebSocketManager

# Global data generator for real-time simulation
data_generator = DataGenerator()
websocket_manager = WebSocketManager()

@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan manager"""
    # Startup
    print("🚀 Starting Industrial AI Training Server...")
    
    # Start background tasks
    asyncio.create_task(data_generator.start_simulation())
    
    yield
    
    # Shutdown
    print("🛑 Shutting down Industrial AI Training Server...")
    await data_generator.stop_simulation()

# Create FastAPI app
app = FastAPI(
    title="Industrial AI Training API",
    description="Comprehensive AI solutions for industrial challenges - Hackathon Preparation",
    version="1.0.0",
    lifespan=lifespan
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include API routers
app.include_router(predictive_maintenance.router, prefix="/api/predictive-maintenance", tags=["Predictive Maintenance"])
app.include_router(chatbot.router, prefix="/api/chatbot", tags=["Knowledge Management Chatbot"])
app.include_router(industrial_copilot.router, prefix="/api/copilot", tags=["Industrial Copilot"])
app.include_router(energy_optimization.router, prefix="/api/energy", tags=["Energy Optimization"])
app.include_router(production_optimization.router, prefix="/api/production", tags=["Production Optimization"])
app.include_router(crisis_coach.router, prefix="/api/crisis-coach", tags=["Crisis Coach"])
app.include_router(supply_chain.router, prefix="/api/supply-chain", tags=["Supply Chain"])
app.include_router(scaling_detection.router, prefix="/api/scaling", tags=["Scaling Detection"])

@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "Industrial AI Training API",
        "version": "1.0.0",
        "status": "running",
        "hackathon": "Industrial & Gen AI - 1337 Campus",
        "endpoints": {
            "predictive_maintenance": "/api/predictive-maintenance",
            "chatbot": "/api/chatbot",
            "copilot": "/api/copilot",
            "energy_optimization": "/api/energy",
            "production_optimization": "/api/production",
            "crisis_coach": "/api/crisis-coach",
            "supply_chain": "/api/supply-chain",
            "scaling_detection": "/api/scaling",
            "websocket": "/ws",
            "docs": "/docs"
        }
    }

@app.get("/api/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "timestamp": data_generator.get_current_timestamp(),
        "active_connections": len(websocket_manager.active_connections),
        "simulation_running": data_generator.is_running
    }

@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    """WebSocket endpoint for real-time data"""
    await websocket_manager.connect(websocket)
    try:
        while True:
            # Send real-time data
            data = await data_generator.get_latest_data()
            await websocket_manager.send_data(data)
            await asyncio.sleep(1)  # Send data every second
    except WebSocketDisconnect:
        websocket_manager.disconnect(websocket)

@app.get("/api/simulation/start")
async def start_simulation():
    """Start data simulation"""
    await data_generator.start_simulation()
    return {"message": "Simulation started", "status": "running"}

@app.get("/api/simulation/stop")
async def stop_simulation():
    """Stop data simulation"""
    await data_generator.stop_simulation()
    return {"message": "Simulation stopped", "status": "stopped"}

@app.get("/api/simulation/reset")
async def reset_simulation():
    """Reset simulation data"""
    data_generator.reset_data()
    return {"message": "Simulation data reset"}

if __name__ == "__main__":
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )
