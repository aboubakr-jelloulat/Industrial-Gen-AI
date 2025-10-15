"""
WebSocket Manager for Real-time Industrial Data
Handles WebSocket connections and real-time data broadcasting
"""

from fastapi import WebSocket
from typing import List, Dict, Any
import json
import asyncio
import logging

logger = logging.getLogger(__name__)

class WebSocketManager:
    """Manages WebSocket connections for real-time data streaming"""
    
    def __init__(self):
        self.active_connections: List[WebSocket] = []
        self.subscribers: Dict[str, List[WebSocket]] = {}
    
    async def connect(self, websocket: WebSocket):
        """Accept a new WebSocket connection"""
        await websocket.accept()
        self.active_connections.append(websocket)
        logger.info(f"New WebSocket connection established. Total connections: {len(self.active_connections)}")
    
    def disconnect(self, websocket: WebSocket):
        """Remove a WebSocket connection"""
        if websocket in self.active_connections:
            self.active_connections.remove(websocket)
        
        # Remove from all subscription lists
        for topic, connections in self.subscribers.items():
            if websocket in connections:
                connections.remove(websocket)
        
        logger.info(f"WebSocket connection closed. Total connections: {len(self.active_connections)}")
    
    async def send_personal_message(self, message: str, websocket: WebSocket):
        """Send a message to a specific WebSocket connection"""
        try:
            await websocket.send_text(message)
        except Exception as e:
            logger.error(f"Error sending personal message: {e}")
            self.disconnect(websocket)
    
    async def send_data(self, data: Dict[str, Any]):
        """Broadcast data to all connected clients"""
        if not self.active_connections:
            return
        
        message = json.dumps(data)
        disconnected_connections = []
        
        for connection in self.active_connections:
            try:
                await connection.send_text(message)
            except Exception as e:
                logger.error(f"Error sending data to connection: {e}")
                disconnected_connections.append(connection)
        
        # Remove disconnected connections
        for connection in disconnected_connections:
            self.disconnect(connection)
    
    async def subscribe_to_topic(self, websocket: WebSocket, topic: str):
        """Subscribe a WebSocket connection to a specific topic"""
        if topic not in self.subscribers:
            self.subscribers[topic] = []
        
        if websocket not in self.subscribers[topic]:
            self.subscribers[topic].append(websocket)
            logger.info(f"WebSocket subscribed to topic: {topic}")
    
    async def unsubscribe_from_topic(self, websocket: WebSocket, topic: str):
        """Unsubscribe a WebSocket connection from a specific topic"""
        if topic in self.subscribers and websocket in self.subscribers[topic]:
            self.subscribers[topic].remove(websocket)
            logger.info(f"WebSocket unsubscribed from topic: {topic}")
    
    async def broadcast_to_topic(self, topic: str, data: Dict[str, Any]):
        """Broadcast data to all subscribers of a specific topic"""
        if topic not in self.subscribers or not self.subscribers[topic]:
            return
        
        message = json.dumps(data)
        disconnected_connections = []
        
        for connection in self.subscribers[topic]:
            try:
                await connection.send_text(message)
            except Exception as e:
                logger.error(f"Error broadcasting to topic {topic}: {e}")
                disconnected_connections.append(connection)
        
        # Remove disconnected connections
        for connection in disconnected_connections:
            self.disconnect(connection)
    
    def get_connection_count(self) -> int:
        """Get the number of active connections"""
        return len(self.active_connections)
    
    def get_subscriber_count(self, topic: str) -> int:
        """Get the number of subscribers for a specific topic"""
        return len(self.subscribers.get(topic, []))
    
    async def send_alert(self, alert_data: Dict[str, Any]):
        """Send an alert to all connected clients"""
        alert_message = {
            "type": "alert",
            "timestamp": alert_data.get("timestamp"),
            "severity": alert_data.get("severity", "info"),
            "message": alert_data.get("message"),
            "equipment_id": alert_data.get("equipment_id"),
            "data": alert_data
        }
        
        await self.send_data(alert_message)
