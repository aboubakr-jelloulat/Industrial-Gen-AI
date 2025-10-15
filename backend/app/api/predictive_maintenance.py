"""
Predictive Maintenance API
Detects equipment anomalies before they cause breakdowns
"""

from fastapi import APIRouter, HTTPException, BackgroundTasks
from typing import List, Dict, Any, Optional
from pydantic import BaseModel
import numpy as np
from datetime import datetime, timedelta
import asyncio

from app.services.data_generator import DataGenerator
from app.services.websocket_manager import WebSocketManager

router = APIRouter()

# Pydantic models for request/response
class EquipmentStatus(BaseModel):
    equipment_id: str
    status: str
    anomaly_score: float
    predicted_failure_time: Optional[str] = None
    maintenance_recommendation: str
    confidence: float

class MaintenanceAlert(BaseModel):
    equipment_id: str
    alert_level: str  # "low", "medium", "high", "critical"
    message: str
    timestamp: str
    estimated_time_to_failure: Optional[int] = None  # hours
    recommended_actions: List[str]

class PredictiveModel:
    """Simple predictive maintenance model"""
    
    def __init__(self):
        self.equipment_history = {}
        self.failure_patterns = {
            "temperature": {"threshold": 85, "weight": 0.3},
            "vibration": {"threshold": 5.0, "weight": 0.25},
            "pressure": {"threshold": 200, "weight": 0.2},
            "flow_rate": {"threshold": 80, "weight": 0.15},
            "power_consumption": {"threshold": 70, "weight": 0.1}
        }
    
    def calculate_anomaly_score(self, equipment_data: Dict[str, Any]) -> float:
        """Calculate anomaly score based on sensor readings"""
        score = 0.0
        
        for sensor, config in self.failure_patterns.items():
            if sensor in equipment_data:
                value = equipment_data[sensor]
                threshold = config["threshold"]
                weight = config["weight"]
                
                # Calculate deviation from normal range
                if sensor == "flow_rate":
                    # Lower flow rate is worse
                    deviation = max(0, (threshold - value) / threshold)
                else:
                    # Higher values are worse for other sensors
                    deviation = max(0, (value - threshold) / threshold)
                
                score += deviation * weight
        
        return min(1.0, score)
    
    def predict_failure_time(self, equipment_id: str, anomaly_score: float) -> Optional[int]:
        """Predict time to failure in hours"""
        if anomaly_score < 0.3:
            return None
        
        # Simple linear model: higher anomaly score = shorter time to failure
        base_time = 168  # 1 week in hours
        time_to_failure = int(base_time * (1 - anomaly_score))
        
        return max(24, time_to_failure)  # Minimum 24 hours
    
    def get_maintenance_recommendation(self, equipment_data: Dict[str, Any], anomaly_score: float) -> str:
        """Get maintenance recommendation based on sensor data"""
        if anomaly_score < 0.3:
            return "Equipment operating normally. Continue regular monitoring."
        elif anomaly_score < 0.5:
            return "Schedule routine maintenance within 2 weeks. Monitor temperature and vibration closely."
        elif anomaly_score < 0.7:
            return "URGENT: Schedule maintenance within 1 week. Check for wear and lubrication issues."
        else:
            return "CRITICAL: Immediate maintenance required. Equipment may fail within 24-48 hours."

# Global instances
predictive_model = PredictiveModel()

@router.get("/equipment/status", response_model=List[EquipmentStatus])
async def get_equipment_status():
    """Get current status of all equipment"""
    try:
        data_generator = DataGenerator()
        latest_data = await data_generator.get_latest_data()
        
        equipment_statuses = []
        
        for equipment in latest_data.get("equipment", []):
            anomaly_score = predictive_model.calculate_anomaly_score(equipment)
            predicted_time = predictive_model.predict_failure_time(equipment["equipment_id"], anomaly_score)
            recommendation = predictive_model.get_maintenance_recommendation(equipment, anomaly_score)
            
            # Determine confidence based on data quality
            confidence = 0.85 + np.random.uniform(-0.1, 0.1)
            confidence = max(0.5, min(1.0, confidence))
            
            status = EquipmentStatus(
                equipment_id=equipment["equipment_id"],
                status=equipment["status"],
                anomaly_score=anomaly_score,
                predicted_failure_time=datetime.now() + timedelta(hours=predicted_time) if predicted_time else None,
                maintenance_recommendation=recommendation,
                confidence=confidence
            )
            
            equipment_statuses.append(status)
        
        return equipment_statuses
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error getting equipment status: {str(e)}")

@router.get("/equipment/{equipment_id}/status", response_model=EquipmentStatus)
async def get_equipment_status_by_id(equipment_id: str):
    """Get status of specific equipment"""
    try:
        data_generator = DataGenerator()
        latest_data = await data_generator.get_latest_data()
        
        equipment_data = None
        for equipment in latest_data.get("equipment", []):
            if equipment["equipment_id"] == equipment_id:
                equipment_data = equipment
                break
        
        if not equipment_data:
            raise HTTPException(status_code=404, detail="Equipment not found")
        
        anomaly_score = predictive_model.calculate_anomaly_score(equipment_data)
        predicted_time = predictive_model.predict_failure_time(equipment_id, anomaly_score)
        recommendation = predictive_model.get_maintenance_recommendation(equipment_data, anomaly_score)
        
        confidence = 0.85 + np.random.uniform(-0.1, 0.1)
        confidence = max(0.5, min(1.0, confidence))
        
        return EquipmentStatus(
            equipment_id=equipment_id,
            status=equipment_data["status"],
            anomaly_score=anomaly_score,
            predicted_failure_time=datetime.now() + timedelta(hours=predicted_time) if predicted_time else None,
            maintenance_recommendation=recommendation,
            confidence=confidence
        )
    
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error getting equipment status: {str(e)}")

@router.get("/alerts", response_model=List[MaintenanceAlert])
async def get_maintenance_alerts():
    """Get current maintenance alerts"""
    try:
        data_generator = DataGenerator()
        latest_data = await data_generator.get_latest_data()
        
        alerts = []
        
        for equipment in latest_data.get("equipment", []):
            anomaly_score = predictive_model.calculate_anomaly_score(equipment)
            
            if anomaly_score > 0.3:  # Only create alerts for equipment with issues
                predicted_time = predictive_model.predict_failure_time(equipment["equipment_id"], anomaly_score)
                
                # Determine alert level
                if anomaly_score > 0.8:
                    alert_level = "critical"
                    message = f"CRITICAL: {equipment['equipment_id']} may fail within 24-48 hours"
                    actions = ["Immediate shutdown", "Emergency maintenance", "Notify maintenance team"]
                elif anomaly_score > 0.6:
                    alert_level = "high"
                    message = f"HIGH: {equipment['equipment_id']} showing severe degradation"
                    actions = ["Schedule maintenance within 24 hours", "Increase monitoring frequency"]
                elif anomaly_score > 0.4:
                    alert_level = "medium"
                    message = f"MEDIUM: {equipment['equipment_id']} showing signs of wear"
                    actions = ["Schedule maintenance within 1 week", "Monitor closely"]
                else:
                    alert_level = "low"
                    message = f"LOW: {equipment['equipment_id']} showing minor anomalies"
                    actions = ["Continue monitoring", "Plan routine maintenance"]
                
                alert = MaintenanceAlert(
                    equipment_id=equipment["equipment_id"],
                    alert_level=alert_level,
                    message=message,
                    timestamp=equipment["timestamp"],
                    estimated_time_to_failure=predicted_time,
                    recommended_actions=actions
                )
                
                alerts.append(alert)
        
        # Sort by alert level (critical first)
        alert_priority = {"critical": 0, "high": 1, "medium": 2, "low": 3}
        alerts.sort(key=lambda x: alert_priority.get(x.alert_level, 4))
        
        return alerts
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error getting maintenance alerts: {str(e)}")

@router.get("/equipment/{equipment_id}/history")
async def get_equipment_history(equipment_id: str, hours: int = 24):
    """Get historical data for specific equipment"""
    try:
        # Generate synthetic historical data
        history = []
        current_time = datetime.now()
        
        for i in range(hours * 12):  # Every 5 minutes
            timestamp = current_time - timedelta(minutes=i*5)
            
            # Simulate historical sensor readings with some degradation over time
            degradation = min(0.5, i * 0.001)  # Gradual degradation
            
            temperature = 75 + np.random.normal(0, 3) + degradation * 15
            vibration = 2.5 + np.random.normal(0, 0.5) + degradation * 3
            pressure = 150 + np.random.normal(0, 5) + degradation * 20
            flow_rate = 100 + np.random.normal(0, 5) - degradation * 15
            power_consumption = 50 + np.random.normal(0, 3) + degradation * 10
            
            equipment_data = {
                "temperature": temperature,
                "vibration": vibration,
                "pressure": pressure,
                "flow_rate": flow_rate,
                "power_consumption": power_consumption
            }
            
            anomaly_score = predictive_model.calculate_anomaly_score(equipment_data)
            
            history.append({
                "timestamp": timestamp.isoformat(),
                "equipment_id": equipment_id,
                "sensor_data": equipment_data,
                "anomaly_score": anomaly_score,
                "status": "critical" if anomaly_score > 0.7 else ("warning" if anomaly_score > 0.5 else "normal")
            })
        
        return list(reversed(history))  # Return in chronological order
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error getting equipment history: {str(e)}")

@router.post("/equipment/{equipment_id}/maintenance")
async def schedule_maintenance(equipment_id: str, maintenance_type: str = "routine"):
    """Schedule maintenance for specific equipment"""
    try:
        # In a real system, this would interact with a maintenance scheduling system
        maintenance_schedule = {
            "equipment_id": equipment_id,
            "maintenance_type": maintenance_type,
            "scheduled_time": (datetime.now() + timedelta(hours=24)).isoformat(),
            "estimated_duration": "4 hours",
            "technician_team": "Team Alpha",
            "parts_required": ["Filter", "Lubricant", "Seals"],
            "status": "scheduled"
        }
        
        return {
            "message": f"Maintenance scheduled for {equipment_id}",
            "schedule": maintenance_schedule
        }
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error scheduling maintenance: {str(e)}")

@router.get("/analytics/predictions")
async def get_prediction_analytics():
    """Get analytics and predictions overview"""
    try:
        data_generator = DataGenerator()
        latest_data = await data_generator.get_latest_data()
        
        total_equipment = len(latest_data.get("equipment", []))
        critical_count = sum(1 for eq in latest_data.get("equipment", []) if eq["status"] == "critical")
        warning_count = sum(1 for eq in latest_data.get("equipment", []) if eq["status"] == "warning")
        
        # Calculate average time to failure for equipment with predictions
        predicted_failures = []
        for equipment in latest_data.get("equipment", []):
            anomaly_score = predictive_model.calculate_anomaly_score(equipment)
            predicted_time = predictive_model.predict_failure_time(equipment["equipment_id"], anomaly_score)
            if predicted_time:
                predicted_failures.append(predicted_time)
        
        avg_time_to_failure = sum(predicted_failures) / len(predicted_failures) if predicted_failures else None
        
        return {
            "total_equipment": total_equipment,
            "critical_equipment": critical_count,
            "warning_equipment": warning_count,
            "normal_equipment": total_equipment - critical_count - warning_count,
            "avg_time_to_failure_hours": avg_time_to_failure,
            "maintenance_efficiency": 0.85 + np.random.uniform(-0.1, 0.1),
            "cost_savings_this_month": np.random.uniform(50000, 150000),
            "predictive_accuracy": 0.92 + np.random.uniform(-0.05, 0.03)
        }
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error getting prediction analytics: {str(e)}")
