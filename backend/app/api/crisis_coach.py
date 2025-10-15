"""
CrisisCoach - HSE AI Assistant API
Build an agent that guides operators during emergencies
"""

from fastapi import APIRouter, HTTPException
from typing import List, Dict, Any, Optional
from pydantic import BaseModel
from datetime import datetime, timedelta
import asyncio
import json

router = APIRouter()

# Pydantic models
class EmergencyAlert(BaseModel):
    alert_id: str
    emergency_type: str
    severity: str  # "low", "medium", "high", "critical"
    location: str
    description: str
    timestamp: str
    status: str  # "active", "resolved", "false_alarm"

class EmergencyProcedure(BaseModel):
    procedure_id: str
    title: str
    steps: List[Dict[str, Any]]
    estimated_duration: str
    required_personnel: List[str]
    safety_requirements: List[str]

class CrisisGuidance(BaseModel):
    guidance_id: str
    emergency_type: str
    current_step: int
    total_steps: int
    current_instruction: str
    next_instruction: str
    safety_warnings: List[str]
    estimated_time_remaining: str
    emergency_contacts: List[Dict[str, str]]

class SafetyChecklist(BaseModel):
    checklist_id: str
    emergency_type: str
    items: List[Dict[str, Any]]
    completion_status: Dict[str, bool]
    timestamp: str

class CrisisCoach:
    """HSE AI Assistant for emergency guidance"""
    
    def __init__(self):
        self.emergency_procedures = {
            "chemical_spill": {
                "title": "Chemical Spill Response",
                "steps": [
                    {
                        "step": 1,
                        "instruction": "Evacuate immediate area and sound alarm",
                        "duration": "2 minutes",
                        "critical": True
                    },
                    {
                        "step": 2,
                        "instruction": "Identify chemical and check MSDS",
                        "duration": "3 minutes",
                        "critical": True
                    },
                    {
                        "step": 3,
                        "instruction": "Don appropriate PPE",
                        "duration": "2 minutes",
                        "critical": True
                    },
                    {
                        "step": 4,
                        "instruction": "Contain spill using absorbent materials",
                        "duration": "10 minutes",
                        "critical": False
                    },
                    {
                        "step": 5,
                        "instruction": "Dispose of contaminated materials",
                        "duration": "15 minutes",
                        "critical": False
                    }
                ],
                "contacts": [
                    {"role": "Emergency Response Team", "phone": "+1-555-911"},
                    {"role": "Safety Manager", "phone": "+1-555-0123"},
                    {"role": "Environmental Team", "phone": "+1-555-0456"}
                ]
            },
            "fire": {
                "title": "Fire Emergency Response",
                "steps": [
                    {
                        "step": 1,
                        "instruction": "Activate fire alarm and evacuate",
                        "duration": "1 minute",
                        "critical": True
                    },
                    {
                        "step": 2,
                        "instruction": "Call fire department (911)",
                        "duration": "2 minutes",
                        "critical": True
                    },
                    {
                        "step": 3,
                        "instruction": "Use appropriate fire extinguisher if safe",
                        "duration": "5 minutes",
                        "critical": False
                    },
                    {
                        "step": 4,
                        "instruction": "Shut down equipment if possible",
                        "duration": "3 minutes",
                        "critical": False
                    },
                    {
                        "step": 5,
                        "instruction": "Account for all personnel",
                        "duration": "5 minutes",
                        "critical": True
                    }
                ],
                "contacts": [
                    {"role": "Fire Department", "phone": "911"},
                    {"role": "Plant Manager", "phone": "+1-555-0789"},
                    {"role": "Safety Coordinator", "phone": "+1-555-0321"}
                ]
            },
            "gas_leak": {
                "title": "Gas Leak Response",
                "steps": [
                    {
                        "step": 1,
                        "instruction": "Evacuate area immediately",
                        "duration": "1 minute",
                        "critical": True
                    },
                    {
                        "step": 2,
                        "instruction": "Shut off gas supply if safe",
                        "duration": "3 minutes",
                        "critical": True
                    },
                    {
                        "step": 3,
                        "instruction": "Ventilate area with explosion-proof fans",
                        "duration": "10 minutes",
                        "critical": False
                    },
                    {
                        "step": 4,
                        "instruction": "Monitor gas levels with detectors",
                        "duration": "15 minutes",
                        "critical": False
                    },
                    {
                        "step": 5,
                        "instruction": "Investigate and repair leak source",
                        "duration": "30 minutes",
                        "critical": False
                    }
                ],
                "contacts": [
                    {"role": "Emergency Response", "phone": "+1-555-911"},
                    {"role": "Gas Company", "phone": "+1-555-0654"},
                    {"role": "Maintenance Team", "phone": "+1-555-0987"}
                ]
            },
            "equipment_failure": {
                "title": "Critical Equipment Failure",
                "steps": [
                    {
                        "step": 1,
                        "instruction": "Stop affected equipment immediately",
                        "duration": "1 minute",
                        "critical": True
                    },
                    {
                        "step": 2,
                        "instruction": "Isolate equipment from process",
                        "duration": "3 minutes",
                        "critical": True
                    },
                    {
                        "step": 3,
                        "instruction": "Notify operations team",
                        "duration": "2 minutes",
                        "critical": True
                    },
                    {
                        "step": 4,
                        "instruction": "Document failure details",
                        "duration": "5 minutes",
                        "critical": False
                    },
                    {
                        "step": 5,
                        "instruction": "Initiate backup systems if available",
                        "duration": "10 minutes",
                        "critical": False
                    }
                ],
                "contacts": [
                    {"role": "Operations Manager", "phone": "+1-555-1111"},
                    {"role": "Maintenance Lead", "phone": "+1-555-2222"},
                    {"role": "Engineering Team", "phone": "+1-555-3333"}
                ]
            }
        }
        
        self.active_emergencies = {}
        self.safety_checklists = {}
    
    def detect_emergency(self, sensor_data: Dict[str, Any]) -> Optional[EmergencyAlert]:
        """Detect potential emergencies from sensor data"""
        alerts = []
        
        # Check for high temperatures (fire risk)
        if sensor_data.get("temperature", 0) > 100:
            alerts.append({
                "type": "fire",
                "severity": "high",
                "description": f"High temperature detected: {sensor_data['temperature']}°C"
            })
        
        # Check for gas leaks (simulated by pressure drop)
        if sensor_data.get("pressure", 0) < 50:
            alerts.append({
                "type": "gas_leak",
                "severity": "critical",
                "description": f"Pressure drop detected: {sensor_data['pressure']} bar"
            })
        
        # Check for equipment failure (vibration)
        if sensor_data.get("vibration", 0) > 10:
            alerts.append({
                "type": "equipment_failure",
                "severity": "high",
                "description": f"Excessive vibration detected: {sensor_data['vibration']} mm/s"
            })
        
        # Check for chemical spill (flow rate anomaly)
        if sensor_data.get("flow_rate", 0) < 20:
            alerts.append({
                "type": "chemical_spill",
                "severity": "medium",
                "description": f"Flow rate anomaly detected: {sensor_data['flow_rate']} L/min"
            })
        
        if alerts:
            # Return the highest severity alert
            severity_order = {"critical": 0, "high": 1, "medium": 2, "low": 3}
            highest_alert = min(alerts, key=lambda x: severity_order.get(x["severity"], 4))
            
            return EmergencyAlert(
                alert_id=f"emergency_{datetime.now().strftime('%Y%m%d_%H%M%S')}",
                emergency_type=highest_alert["type"],
                severity=highest_alert["severity"],
                location="Plant Floor - Area A",
                description=highest_alert["description"],
                timestamp=datetime.now().isoformat(),
                status="active"
            )
        
        return None
    
    def get_emergency_guidance(self, emergency_type: str, current_step: int = 0) -> CrisisGuidance:
        """Get step-by-step guidance for emergency response"""
        if emergency_type not in self.emergency_procedures:
            raise ValueError(f"Unknown emergency type: {emergency_type}")
        
        procedure = self.emergency_procedures[emergency_type]
        steps = procedure["steps"]
        
        if current_step >= len(steps):
            current_step = len(steps) - 1
        
        current_instruction = steps[current_step]["instruction"]
        next_instruction = steps[current_step + 1]["instruction"] if current_step + 1 < len(steps) else "Emergency resolved"
        
        # Calculate estimated time remaining
        remaining_steps = steps[current_step:]
        total_time_minutes = sum(int(step["duration"].split()[0]) for step in remaining_steps)
        estimated_time = f"{total_time_minutes} minutes"
        
        # Generate safety warnings based on emergency type
        safety_warnings = self._get_safety_warnings(emergency_type)
        
        return CrisisGuidance(
            guidance_id=f"guidance_{emergency_type}_{current_step}",
            emergency_type=emergency_type,
            current_step=current_step + 1,
            total_steps=len(steps),
            current_instruction=current_instruction,
            next_instruction=next_instruction,
            safety_warnings=safety_warnings,
            estimated_time_remaining=estimated_time,
            emergency_contacts=procedure["contacts"]
        )
    
    def _get_safety_warnings(self, emergency_type: str) -> List[str]:
        """Get relevant safety warnings for emergency type"""
        warnings = {
            "chemical_spill": [
                "Avoid direct contact with chemical",
                "Use appropriate PPE",
                "Do not create sparks or open flames",
                "Ensure proper ventilation"
            ],
            "fire": [
                "Evacuate immediately if fire spreads",
                "Use appropriate fire extinguisher type",
                "Do not enter if smoke is present",
                "Account for all personnel"
            ],
            "gas_leak": [
                "Do not use electrical equipment",
                "Avoid creating sparks",
                "Use explosion-proof equipment only",
                "Monitor gas levels continuously"
            ],
            "equipment_failure": [
                "Ensure equipment is properly isolated",
                "Follow lockout/tagout procedures",
                "Do not attempt repairs without proper training",
                "Document all actions taken"
            ]
        }
        
        return warnings.get(emergency_type, ["Follow standard safety procedures"])

# Global crisis coach instance
crisis_coach = CrisisCoach()

@router.get("/emergencies/active", response_model=List[EmergencyAlert])
async def get_active_emergencies():
    """Get currently active emergency alerts"""
    try:
        from app.services.data_generator import DataGenerator
        data_generator = DataGenerator()
        latest_data = await data_generator.get_latest_data()
        
        active_emergencies = []
        
        # Check equipment for emergency conditions
        equipment_data = latest_data.get("equipment", [])
        for equipment in equipment_data:
            emergency = crisis_coach.detect_emergency(equipment)
            if emergency:
                active_emergencies.append(emergency)
        
        return active_emergencies
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error getting active emergencies: {str(e)}")

@router.post("/emergencies/{emergency_type}/guidance", response_model=CrisisGuidance)
async def get_emergency_guidance(emergency_type: str, current_step: int = 0):
    """Get step-by-step guidance for emergency response"""
    try:
        guidance = crisis_coach.get_emergency_guidance(emergency_type, current_step)
        return guidance
    
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error getting emergency guidance: {str(e)}")

@router.get("/procedures", response_model=List[EmergencyProcedure])
async def get_emergency_procedures():
    """Get all available emergency procedures"""
    try:
        procedures = []
        for proc_type, proc_data in crisis_coach.emergency_procedures.items():
            procedure = EmergencyProcedure(
                procedure_id=proc_type,
                title=proc_data["title"],
                steps=proc_data["steps"],
                estimated_duration=f"{sum(int(step['duration'].split()[0]) for step in proc_data['steps'])} minutes",
                required_personnel=["Emergency Response Team", "Safety Coordinator", "Operations Manager"],
                safety_requirements=crisis_coach._get_safety_warnings(proc_type)
            )
            procedures.append(procedure)
        
        return procedures
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error getting emergency procedures: {str(e)}")

@router.get("/procedures/{procedure_id}", response_model=EmergencyProcedure)
async def get_emergency_procedure(procedure_id: str):
    """Get specific emergency procedure"""
    try:
        if procedure_id not in crisis_coach.emergency_procedures:
            raise HTTPException(status_code=404, detail="Procedure not found")
        
        proc_data = crisis_coach.emergency_procedures[procedure_id]
        
        return EmergencyProcedure(
            procedure_id=procedure_id,
            title=proc_data["title"],
            steps=proc_data["steps"],
            estimated_duration=f"{sum(int(step['duration'].split()[0]) for step in proc_data['steps'])} minutes",
            required_personnel=["Emergency Response Team", "Safety Coordinator", "Operations Manager"],
            safety_requirements=crisis_coach._get_safety_warnings(procedure_id)
        )
    
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error getting emergency procedure: {str(e)}")

@router.post("/emergencies/{emergency_id}/resolve")
async def resolve_emergency(emergency_id: str):
    """Mark an emergency as resolved"""
    try:
        # In a real system, this would update the database
        return {
            "message": f"Emergency {emergency_id} marked as resolved",
            "resolved_at": datetime.now().isoformat(),
            "resolution_notes": "Emergency response completed successfully"
        }
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error resolving emergency: {str(e)}")

@router.post("/emergencies/{emergency_id}/escalate")
async def escalate_emergency(emergency_id: str, escalation_reason: str):
    """Escalate an emergency to higher authority"""
    try:
        return {
            "message": f"Emergency {emergency_id} escalated",
            "escalated_at": datetime.now().isoformat(),
            "escalation_reason": escalation_reason,
            "notified_authorities": [
                "Plant Manager",
                "Safety Director",
                "Emergency Response Coordinator"
            ]
        }
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error escalating emergency: {str(e)}")

@router.get("/safety-checklist/{emergency_type}", response_model=SafetyChecklist)
async def get_safety_checklist(emergency_type: str):
    """Get safety checklist for emergency type"""
    try:
        if emergency_type not in crisis_coach.emergency_procedures:
            raise HTTPException(status_code=404, detail="Emergency type not found")
        
        procedure = crisis_coach.emergency_procedures[emergency_type]
        checklist_items = []
        
        for step in procedure["steps"]:
            checklist_items.append({
                "item_id": f"step_{step['step']}",
                "description": step["instruction"],
                "critical": step["critical"],
                "estimated_time": step["duration"]
            })
        
        return SafetyChecklist(
            checklist_id=f"checklist_{emergency_type}_{datetime.now().strftime('%Y%m%d_%H%M%S')}",
            emergency_type=emergency_type,
            items=checklist_items,
            completion_status={item["item_id"]: False for item in checklist_items},
            timestamp=datetime.now().isoformat()
        )
    
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error getting safety checklist: {str(e)}")

@router.post("/safety-checklist/{checklist_id}/complete-item")
async def complete_checklist_item(checklist_id: str, item_id: str):
    """Mark a checklist item as completed"""
    try:
        # In a real system, this would update the database
        return {
            "message": f"Checklist item {item_id} completed",
            "checklist_id": checklist_id,
            "item_id": item_id,
            "completed_at": datetime.now().isoformat()
        }
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error completing checklist item: {str(e)}")

@router.get("/analytics/emergency-history")
async def get_emergency_history(days: int = 30):
    """Get emergency history and analytics"""
    try:
        # Generate synthetic historical data
        history = []
        current_time = datetime.now()
        
        for i in range(days):
            date = current_time - timedelta(days=i)
            
            # Simulate emergency occurrences
            emergencies_today = []
            if i % 7 == 0:  # Weekly equipment failure
                emergencies_today.append({
                    "type": "equipment_failure",
                    "severity": "medium",
                    "resolved_in_minutes": 45
                })
            
            if i % 14 == 0:  # Bi-weekly minor incident
                emergencies_today.append({
                    "type": "chemical_spill",
                    "severity": "low",
                    "resolved_in_minutes": 20
                })
            
            history.append({
                "date": date.isoformat(),
                "emergencies": emergencies_today,
                "total_emergencies": len(emergencies_today),
                "avg_resolution_time": sum(e["resolved_in_minutes"] for e in emergencies_today) / len(emergencies_today) if emergencies_today else 0
            })
        
        return {
            "analysis_period_days": days,
            "total_emergencies": sum(day["total_emergencies"] for day in history),
            "avg_emergencies_per_day": sum(day["total_emergencies"] for day in history) / days,
            "most_common_emergency_type": "equipment_failure",
            "avg_resolution_time_minutes": 32.5,
            "emergency_history": history
        }
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error getting emergency history: {str(e)}")

@router.get("/training/recommendations")
async def get_training_recommendations():
    """Get HSE training recommendations"""
    try:
        return {
            "recommended_trainings": [
                {
                    "training_type": "Emergency Response",
                    "priority": "high",
                    "description": "Basic emergency response procedures",
                    "duration": "4 hours",
                    "next_scheduled": (datetime.now() + timedelta(days=7)).isoformat()
                },
                {
                    "training_type": "Chemical Safety",
                    "priority": "medium",
                    "description": "Chemical handling and spill response",
                    "duration": "2 hours",
                    "next_scheduled": (datetime.now() + timedelta(days=14)).isoformat()
                },
                {
                    "training_type": "Fire Safety",
                    "priority": "high",
                    "description": "Fire prevention and suppression",
                    "duration": "3 hours",
                    "next_scheduled": (datetime.now() + timedelta(days=21)).isoformat()
                }
            ],
            "completion_rates": {
                "emergency_response": 0.85,
                "chemical_safety": 0.92,
                "fire_safety": 0.78
            },
            "certification_expiry": {
                "emergency_response": (datetime.now() + timedelta(days=90)).isoformat(),
                "chemical_safety": (datetime.now() + timedelta(days=120)).isoformat(),
                "fire_safety": (datetime.now() + timedelta(days=60)).isoformat()
            }
        }
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error getting training recommendations: {str(e)}")
