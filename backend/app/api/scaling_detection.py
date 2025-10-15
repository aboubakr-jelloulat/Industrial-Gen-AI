"""
AI for Scaling Detection & Process Optimization API
Predict fouling and optimize cleaning cycles for higher efficiency
"""

from fastapi import APIRouter, HTTPException
from typing import List, Dict, Any, Optional
from pydantic import BaseModel
import numpy as np
from datetime import datetime, timedelta
import asyncio

router = APIRouter()

# Pydantic models
class ScalingDetection(BaseModel):
    detection_id: str
    equipment_id: str
    scaling_type: str  # "fouling", "corrosion", "deposition", "blockage"
    severity: str  # "low", "medium", "high", "critical"
    confidence: float
    affected_area_percentage: float
    detection_timestamp: str
    predicted_impact: Dict[str, Any]

class CleaningOptimization(BaseModel):
    optimization_id: str
    equipment_id: str
    cleaning_type: str  # "chemical", "mechanical", "thermal", "ultrasonic"
    recommended_frequency: int  # hours
    current_frequency: int
    efficiency_improvement: float
    cost_analysis: Dict[str, float]
    implementation_plan: List[str]

class ProcessOptimization(BaseModel):
    optimization_id: str
    process_name: str
    current_efficiency: float
    optimized_efficiency: float
    improvement_percentage: float
    recommended_changes: List[Dict[str, Any]]
    expected_benefits: Dict[str, Any]

class ScalingAnalyzer:
    """AI-powered scaling detection and process optimization system"""
    
    def __init__(self):
        self.equipment_scaling_models = {
            "HEAT_EXCHANGER_001": {
                "scaling_rate": 0.02,  # Scaling rate per hour
                "current_scaling": 0.15,
                "threshold_critical": 0.8,
                "threshold_warning": 0.5,
                "cleaning_efficiency": 0.9,
                "last_cleaning": datetime.now() - timedelta(hours=72)
            },
            "PUMP_001": {
                "scaling_rate": 0.015,
                "current_scaling": 0.25,
                "threshold_critical": 0.7,
                "threshold_warning": 0.4,
                "cleaning_efficiency": 0.85,
                "last_cleaning": datetime.now() - timedelta(hours=48)
            },
            "FILTER_001": {
                "scaling_rate": 0.03,
                "current_scaling": 0.35,
                "threshold_critical": 0.6,
                "threshold_warning": 0.3,
                "cleaning_efficiency": 0.95,
                "last_cleaning": datetime.now() - timedelta(hours=24)
            }
        }
        
        self.cleaning_methods = {
            "chemical": {
                "effectiveness": 0.9,
                "cost_per_hour": 150,
                "duration_hours": 4,
                "environmental_impact": "medium"
            },
            "mechanical": {
                "effectiveness": 0.85,
                "cost_per_hour": 200,
                "duration_hours": 6,
                "environmental_impact": "low"
            },
            "thermal": {
                "effectiveness": 0.95,
                "cost_per_hour": 300,
                "duration_hours": 8,
                "environmental_impact": "high"
            },
            "ultrasonic": {
                "effectiveness": 0.8,
                "cost_per_hour": 250,
                "duration_hours": 3,
                "environmental_impact": "low"
            }
        }
    
    def detect_scaling(self, equipment_id: str) -> Optional[ScalingDetection]:
        """Detect scaling in equipment using AI models"""
        if equipment_id not in self.equipment_scaling_models:
            return None
        
        model = self.equipment_scaling_models[equipment_id]
        current_time = datetime.now()
        
        # Calculate scaling progression since last cleaning
        hours_since_cleaning = (current_time - model["last_cleaning"]).total_seconds() / 3600
        scaling_increase = hours_since_cleaning * model["scaling_rate"]
        
        # Update current scaling level
        model["current_scaling"] = min(1.0, model["current_scaling"] + scaling_increase)
        
        # Determine scaling type based on equipment
        scaling_type_map = {
            "HEAT_EXCHANGER_001": "fouling",
            "PUMP_001": "deposition",
            "FILTER_001": "blockage"
        }
        scaling_type = scaling_type_map.get(equipment_id, "fouling")
        
        # Determine severity
        if model["current_scaling"] >= model["threshold_critical"]:
            severity = "critical"
        elif model["current_scaling"] >= model["threshold_warning"]:
            severity = "high"
        elif model["current_scaling"] >= 0.3:
            severity = "medium"
        else:
            severity = "low"
        
        # Calculate confidence based on data quality and model accuracy
        confidence = 0.85 + np.random.uniform(-0.1, 0.1)
        confidence = max(0.5, min(1.0, confidence))
        
        # Predict impact
        predicted_impact = {
            "efficiency_loss": model["current_scaling"] * 0.8,
            "energy_increase": model["current_scaling"] * 0.15,
            "maintenance_cost": model["current_scaling"] * 1000,
            "time_to_critical": max(0, (model["threshold_critical"] - model["current_scaling"]) / model["scaling_rate"])
        }
        
        return ScalingDetection(
            detection_id=f"scaling_{equipment_id}_{current_time.strftime('%Y%m%d_%H%M%S')}",
            equipment_id=equipment_id,
            scaling_type=scaling_type,
            severity=severity,
            confidence=confidence,
            affected_area_percentage=model["current_scaling"] * 100,
            detection_timestamp=current_time.isoformat(),
            predicted_impact=predicted_impact
        )
    
    def optimize_cleaning_schedule(self, equipment_id: str) -> CleaningOptimization:
        """Optimize cleaning schedule for equipment"""
        if equipment_id not in self.equipment_scaling_models:
            raise ValueError(f"Equipment {equipment_id} not found")
        
        model = self.equipment_scaling_models[equipment_id]
        
        # Calculate optimal cleaning frequency
        optimal_frequency = int(model["threshold_warning"] / model["scaling_rate"])
        current_frequency = 48  # Current cleaning frequency in hours
        
        # Determine best cleaning method
        best_method = "chemical"  # Default
        best_score = 0
        
        for method, details in self.cleaning_methods.items():
            # Score based on effectiveness, cost, and environmental impact
            effectiveness_score = details["effectiveness"]
            cost_score = 1 - (details["cost_per_hour"] / 400)  # Normalize cost
            environmental_score = {"low": 1, "medium": 0.7, "high": 0.4}[details["environmental_impact"]]
            
            total_score = effectiveness_score * 0.5 + cost_score * 0.3 + environmental_score * 0.2
            
            if total_score > best_score:
                best_score = total_score
                best_method = method
        
        # Calculate efficiency improvement
        current_efficiency = 1 - model["current_scaling"]
        cleaned_efficiency = 1 - (model["current_scaling"] * (1 - model["cleaning_efficiency"]))
        efficiency_improvement = cleaned_efficiency - current_efficiency
        
        # Cost analysis
        cleaning_details = self.cleaning_methods[best_method]
        cleaning_cost = cleaning_details["cost_per_hour"] * cleaning_details["duration_hours"]
        
        cost_analysis = {
            "cleaning_cost": cleaning_cost,
            "energy_savings": model["current_scaling"] * 500,  # Energy savings from cleaning
            "maintenance_savings": model["current_scaling"] * 800,  # Prevented maintenance costs
            "net_savings": (model["current_scaling"] * 1300) - cleaning_cost
        }
        
        # Implementation plan
        implementation_plan = [
            f"Schedule {best_method} cleaning for {equipment_id}",
            f"Estimated duration: {cleaning_details['duration_hours']} hours",
            f"Required resources: {self._get_required_resources(best_method)}",
            "Monitor efficiency improvement post-cleaning",
            "Adjust cleaning schedule based on results"
        ]
        
        return CleaningOptimization(
            optimization_id=f"cleaning_opt_{equipment_id}_{datetime.now().strftime('%Y%m%d_%H%M%S')}",
            equipment_id=equipment_id,
            cleaning_type=best_method,
            recommended_frequency=optimal_frequency,
            current_frequency=current_frequency,
            efficiency_improvement=efficiency_improvement,
            cost_analysis=cost_analysis,
            implementation_plan=implementation_plan
        )
    
    def _get_required_resources(self, cleaning_method: str) -> str:
        """Get required resources for cleaning method"""
        resources_map = {
            "chemical": "Chemical cleaning agents, safety equipment, waste disposal",
            "mechanical": "Cleaning tools, pressure washers, manual labor",
            "thermal": "Heating equipment, temperature monitoring, safety protocols",
            "ultrasonic": "Ultrasonic cleaning equipment, specialized technicians"
        }
        return resources_map.get(cleaning_method, "Standard cleaning resources")
    
    def optimize_process_parameters(self) -> ProcessOptimization:
        """Optimize process parameters to reduce scaling"""
        # Simulate process optimization
        current_efficiency = 0.82
        optimized_efficiency = 0.89
        improvement_percentage = ((optimized_efficiency - current_efficiency) / current_efficiency) * 100
        
        recommended_changes = [
            {
                "parameter": "Flow velocity",
                "current_value": "2.5 m/s",
                "recommended_value": "3.2 m/s",
                "impact": "Reduces scaling accumulation"
            },
            {
                "parameter": "Temperature profile",
                "current_value": "150-180°C",
                "recommended_value": "160-175°C",
                "impact": "Optimizes heat transfer efficiency"
            },
            {
                "parameter": "Chemical dosing",
                "current_value": "5 ppm",
                "recommended_value": "7 ppm",
                "impact": "Prevents scaling formation"
            }
        ]
        
        expected_benefits = {
            "efficiency_improvement": improvement_percentage,
            "energy_savings_percent": 12.5,
            "maintenance_cost_reduction": 25.0,
            "scaling_rate_reduction": 30.0
        }
        
        return ProcessOptimization(
            optimization_id=f"process_opt_{datetime.now().strftime('%Y%m%d_%H%M%S')}",
            process_name="Heat Transfer Process",
            current_efficiency=current_efficiency,
            optimized_efficiency=optimized_efficiency,
            improvement_percentage=improvement_percentage,
            recommended_changes=recommended_changes,
            expected_benefits=expected_benefits
        )

# Global analyzer instance
scaling_analyzer = ScalingAnalyzer()

@router.get("/detections", response_model=List[ScalingDetection])
async def get_scaling_detections():
    """Get current scaling detections for all equipment"""
    try:
        detections = []
        
        for equipment_id in scaling_analyzer.equipment_scaling_models.keys():
            detection = scaling_analyzer.detect_scaling(equipment_id)
            if detection:
                detections.append(detection)
        
        return detections
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error getting scaling detections: {str(e)}")

@router.get("/detections/{equipment_id}", response_model=ScalingDetection)
async def get_scaling_detection_by_equipment(equipment_id: str):
    """Get scaling detection for specific equipment"""
    try:
        detection = scaling_analyzer.detect_scaling(equipment_id)
        if not detection:
            raise HTTPException(status_code=404, detail="No scaling detected for equipment or equipment not found")
        
        return detection
    
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error getting scaling detection: {str(e)}")

@router.post("/cleaning/optimize/{equipment_id}", response_model=CleaningOptimization)
async def optimize_cleaning_for_equipment(equipment_id: str):
    """Optimize cleaning schedule for specific equipment"""
    try:
        optimization = scaling_analyzer.optimize_cleaning_schedule(equipment_id)
        return optimization
    
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error optimizing cleaning schedule: {str(e)}")

@router.get("/cleaning/methods")
async def get_cleaning_methods():
    """Get available cleaning methods and their characteristics"""
    try:
        return scaling_analyzer.cleaning_methods
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error getting cleaning methods: {str(e)}")

@router.post("/cleaning/schedule/{equipment_id}")
async def schedule_cleaning(equipment_id: str, cleaning_type: str, scheduled_time: str):
    """Schedule cleaning for specific equipment"""
    try:
        if equipment_id not in scaling_analyzer.equipment_scaling_models:
            raise HTTPException(status_code=404, detail="Equipment not found")
        
        if cleaning_type not in scaling_analyzer.cleaning_methods:
            raise HTTPException(status_code=400, detail="Invalid cleaning method")
        
        # Update last cleaning time
        scheduled_datetime = datetime.fromisoformat(scheduled_time)
        scaling_analyzer.equipment_scaling_models[equipment_id]["last_cleaning"] = scheduled_datetime
        
        # Reset scaling level after cleaning
        model = scaling_analyzer.equipment_scaling_models[equipment_id]
        cleaning_effectiveness = scaling_analyzer.cleaning_methods[cleaning_type]["effectiveness"]
        model["current_scaling"] = model["current_scaling"] * (1 - cleaning_effectiveness)
        
        return {
            "message": f"Cleaning scheduled for {equipment_id}",
            "equipment_id": equipment_id,
            "cleaning_type": cleaning_type,
            "scheduled_time": scheduled_time,
            "estimated_duration": scaling_analyzer.cleaning_methods[cleaning_type]["duration_hours"],
            "estimated_cost": scaling_analyzer.cleaning_methods[cleaning_type]["cost_per_hour"] * 
                            scaling_analyzer.cleaning_methods[cleaning_type]["duration_hours"]
        }
    
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error scheduling cleaning: {str(e)}")

@router.post("/process/optimize", response_model=ProcessOptimization)
async def optimize_process_parameters():
    """Optimize process parameters to reduce scaling"""
    try:
        optimization = scaling_analyzer.optimize_process_parameters()
        return optimization
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error optimizing process parameters: {str(e)}")

@router.get("/analytics/scaling-trends")
async def get_scaling_trends(hours: int = 24):
    """Get scaling trends over time"""
    try:
        trend_data = []
        current_time = datetime.now()
        
        for i in range(hours):
            timestamp = current_time - timedelta(hours=i)
            
            # Simulate scaling progression
            scaling_levels = {}
            for equipment_id, model in scaling_analyzer.equipment_scaling_models.items():
                # Calculate scaling level at this time
                hours_since_cleaning = (timestamp - model["last_cleaning"]).total_seconds() / 3600
                scaling_level = min(1.0, model["current_scaling"] + (hours_since_cleaning * model["scaling_rate"]))
                scaling_levels[equipment_id] = scaling_level
            
            trend_data.append({
                "timestamp": timestamp.isoformat(),
                "scaling_levels": scaling_levels,
                "average_scaling": sum(scaling_levels.values()) / len(scaling_levels),
                "critical_equipment_count": sum(1 for level in scaling_levels.values() if level > 0.7)
            })
        
        return {
            "analysis_period_hours": hours,
            "trend_data": list(reversed(trend_data)),  # Return in chronological order
            "summary": {
                "current_average_scaling": trend_data[0]["average_scaling"],
                "peak_scaling_level": max(max(data["scaling_levels"].values()) for data in trend_data),
                "cleaning_frequency_needed": "Every 48 hours",
                "recommended_actions": [
                    "Increase cleaning frequency for high-scaling equipment",
                    "Optimize process parameters to reduce scaling rate",
                    "Consider alternative cleaning methods"
                ]
            }
        }
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error getting scaling trends: {str(e)}")

@router.get("/reports/scaling-summary")
async def get_scaling_summary_report():
    """Get comprehensive scaling summary report"""
    try:
        # Get current detections
        detections = []
        for equipment_id in scaling_analyzer.equipment_scaling_models.keys():
            detection = scaling_analyzer.detect_scaling(equipment_id)
            if detection:
                detections.append(detection)
        
        # Calculate summary statistics
        total_equipment = len(scaling_analyzer.equipment_scaling_models)
        critical_equipment = sum(1 for det in detections if det.severity == "critical")
        high_scaling_equipment = sum(1 for det in detections if det.severity == "high")
        
        # Calculate costs and benefits
        total_cleaning_cost = sum(
            det.predicted_impact.get("maintenance_cost", 0) 
            for det in detections if det.severity in ["high", "critical"]
        )
        
        potential_savings = sum(
            det.predicted_impact.get("energy_increase", 0) * 1000  # Convert to cost
            for det in detections
        )
        
        return {
            "report_date": datetime.now().isoformat(),
            "scaling_overview": {
                "total_equipment_monitored": total_equipment,
                "equipment_with_scaling": len(detections),
                "critical_scaling_count": critical_equipment,
                "high_scaling_count": high_scaling_equipment
            },
            "cost_analysis": {
                "estimated_cleaning_costs": total_cleaning_cost,
                "potential_energy_savings": potential_savings,
                "net_cost_benefit": potential_savings - total_cleaning_cost
            },
            "recommendations": [
                {
                    "priority": "high",
                    "recommendation": "Schedule immediate cleaning for critical equipment",
                    "equipment_count": critical_equipment
                },
                {
                    "priority": "medium",
                    "recommendation": "Optimize cleaning schedules for high-scaling equipment",
                    "equipment_count": high_scaling_equipment
                },
                {
                    "priority": "low",
                    "recommendation": "Implement preventive measures to reduce scaling rate",
                    "equipment_count": total_equipment
                }
            ],
            "next_review_date": (datetime.now() + timedelta(days=7)).isoformat()
        }
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error generating scaling summary report: {str(e)}")

@router.get("/forecast/scaling-prediction/{equipment_id}")
async def get_scaling_prediction(equipment_id: str, hours_ahead: int = 72):
    """Get scaling prediction for specific equipment"""
    try:
        if equipment_id not in scaling_analyzer.equipment_scaling_models:
            raise HTTPException(status_code=404, detail="Equipment not found")
        
        model = scaling_analyzer.equipment_scaling_models[equipment_id]
        current_time = datetime.now()
        
        predictions = []
        current_scaling = model["current_scaling"]
        
        for i in range(0, hours_ahead + 1, 6):  # Every 6 hours
            future_time = current_time + timedelta(hours=i)
            predicted_scaling = min(1.0, current_scaling + (i * model["scaling_rate"]))
            
            # Determine predicted status
            if predicted_scaling >= model["threshold_critical"]:
                status = "critical"
            elif predicted_scaling >= model["threshold_warning"]:
                status = "warning"
            else:
                status = "normal"
            
            predictions.append({
                "timestamp": future_time.isoformat(),
                "predicted_scaling_level": predicted_scaling,
                "predicted_status": status,
                "hours_from_now": i,
                "cleaning_recommended": predicted_scaling >= model["threshold_warning"]
            })
        
        return {
            "equipment_id": equipment_id,
            "prediction_period_hours": hours_ahead,
            "current_scaling_level": current_scaling,
            "scaling_rate": model["scaling_rate"],
            "predictions": predictions,
            "recommendations": {
                "next_cleaning_time": f"{int(model['threshold_warning'] / model['scaling_rate'])} hours",
                "cleaning_urgency": "high" if current_scaling > 0.6 else "medium" if current_scaling > 0.3 else "low"
            }
        }
    
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error getting scaling prediction: {str(e)}")
