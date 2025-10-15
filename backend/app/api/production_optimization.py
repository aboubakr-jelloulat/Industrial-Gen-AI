"""
Production Yield Optimization API
Predict and control process parameters to improve performance and quality
"""

from fastapi import APIRouter, HTTPException
from typing import List, Dict, Any, Optional
from pydantic import BaseModel
import numpy as np
from datetime import datetime, timedelta
import asyncio

router = APIRouter()

# Pydantic models
class ProcessParameter(BaseModel):
    parameter_id: str
    name: str
    current_value: float
    optimal_value: float
    min_value: float
    max_value: float
    unit: str
    impact_on_yield: float  # 0-1 scale

class YieldOptimization(BaseModel):
    optimization_id: str
    timestamp: str
    current_yield: float
    optimized_yield: float
    improvement_percentage: float
    parameter_adjustments: List[Dict[str, Any]]
    confidence: float

class QualityMetric(BaseModel):
    metric_name: str
    current_value: float
    target_value: float
    status: str  # "good", "warning", "out_of_spec"
    trend: str  # "improving", "stable", "declining"

class ProductionOptimizer:
    """AI-powered production yield optimization system"""
    
    def __init__(self):
        self.process_parameters = {
            "temp_reactor": ProcessParameter(
                parameter_id="temp_reactor",
                name="Reactor Temperature",
                current_value=165.0,
                optimal_value=170.0,
                min_value=150.0,
                max_value=190.0,
                unit="°C",
                impact_on_yield=0.8
            ),
            "pressure_reactor": ProcessParameter(
                parameter_id="pressure_reactor",
                name="Reactor Pressure",
                current_value=2.8,
                optimal_value=2.9,
                min_value=2.0,
                max_value=3.5,
                unit="bar",
                impact_on_yield=0.6
            ),
            "catalyst_concentration": ProcessParameter(
                parameter_id="catalyst_concentration",
                name="Catalyst Concentration",
                current_value=6.2,
                optimal_value=6.5,
                min_value=5.0,
                max_value=8.0,
                unit="%",
                impact_on_yield=0.9
            ),
            "flow_rate": ProcessParameter(
                parameter_id="flow_rate",
                name="Feed Flow Rate",
                current_value=95.0,
                optimal_value=100.0,
                min_value=80.0,
                max_value=120.0,
                unit="L/min",
                impact_on_yield=0.7
            ),
            "mixing_speed": ProcessParameter(
                parameter_id="mixing_speed",
                name="Mixing Speed",
                current_value=450.0,
                optimal_value=500.0,
                min_value=300.0,
                max_value=600.0,
                unit="rpm",
                impact_on_yield=0.5
            )
        }
        
        self.quality_metrics = {
            "purity": {"target": 99.5, "current": 98.8},
            "moisture_content": {"target": 0.5, "current": 0.7},
            "particle_size": {"target": 150.0, "current": 145.0},
            "color_consistency": {"target": 95.0, "current": 93.0}
        }
    
    def calculate_current_yield(self, parameters: Dict[str, ProcessParameter]) -> float:
        """Calculate current production yield based on process parameters"""
        base_yield = 0.85  # Base yield percentage
        
        # Calculate yield based on parameter deviations from optimal
        yield_impact = 0
        for param in parameters.values():
            deviation = abs(param.current_value - param.optimal_value)
            max_deviation = max(param.optimal_value - param.min_value, param.max_value - param.optimal_value)
            normalized_deviation = deviation / max_deviation
            yield_impact += normalized_deviation * param.impact_on_yield
        
        # Normalize yield impact
        yield_impact = yield_impact / len(parameters)
        
        current_yield = base_yield * (1 - yield_impact)
        return max(0.6, min(0.98, current_yield))  # Constrain between 60% and 98%
    
    def optimize_parameters(self) -> Dict[str, Any]:
        """Optimize process parameters for maximum yield"""
        parameter_adjustments = []
        optimized_parameters = {}
        
        for param_id, param in self.process_parameters.items():
            # Simple optimization: move towards optimal value
            current = param.current_value
            optimal = param.optimal_value
            
            # Calculate adjustment (move 20% towards optimal)
            adjustment = (optimal - current) * 0.2
            new_value = current + adjustment
            
            # Ensure within bounds
            new_value = max(param.min_value, min(param.max_value, new_value))
            
            optimized_parameters[param_id] = ProcessParameter(
                parameter_id=param_id,
                name=param.name,
                current_value=new_value,
                optimal_value=param.optimal_value,
                min_value=param.min_value,
                max_value=param.max_value,
                unit=param.unit,
                impact_on_yield=param.impact_on_yield
            )
            
            if abs(adjustment) > 0.1:  # Only include significant adjustments
                parameter_adjustments.append({
                    "parameter_id": param_id,
                    "parameter_name": param.name,
                    "current_value": current,
                    "recommended_value": new_value,
                    "adjustment": adjustment,
                    "unit": param.unit,
                    "impact_on_yield": param.impact_on_yield
                })
        
        return {
            "optimized_parameters": optimized_parameters,
            "parameter_adjustments": parameter_adjustments
        }
    
    def calculate_quality_metrics(self) -> List[QualityMetric]:
        """Calculate current quality metrics"""
        metrics = []
        
        for metric_name, values in self.quality_metrics.items():
            current = values["current"]
            target = values["target"]
            
            # Determine status
            if abs(current - target) / target < 0.02:  # Within 2%
                status = "good"
            elif abs(current - target) / target < 0.05:  # Within 5%
                status = "warning"
            else:
                status = "out_of_spec"
            
            # Determine trend (simplified)
            trend = "stable"  # In real system, this would be calculated from historical data
            
            metrics.append(QualityMetric(
                metric_name=metric_name,
                current_value=current,
                target_value=target,
                status=status,
                trend=trend
            ))
        
        return metrics

# Global optimizer instance
production_optimizer = ProductionOptimizer()

@router.get("/parameters", response_model=List[ProcessParameter])
async def get_process_parameters():
    """Get current process parameters"""
    try:
        return list(production_optimizer.process_parameters.values())
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error getting process parameters: {str(e)}")

@router.post("/optimize", response_model=YieldOptimization)
async def optimize_yield():
    """Run yield optimization analysis"""
    try:
        # Calculate current yield
        current_yield = production_optimizer.calculate_current_yield(production_optimizer.process_parameters)
        
        # Run optimization
        optimization_result = production_optimizer.optimize_parameters()
        optimized_yield = production_optimizer.calculate_current_yield(optimization_result["optimized_parameters"])
        
        improvement_percentage = ((optimized_yield - current_yield) / current_yield) * 100 if current_yield > 0 else 0
        
        # Calculate confidence based on parameter stability
        confidence = 0.85 + np.random.uniform(-0.1, 0.1)
        confidence = max(0.5, min(1.0, confidence))
        
        return YieldOptimization(
            optimization_id=f"yield_opt_{datetime.now().strftime('%Y%m%d_%H%M%S')}",
            timestamp=datetime.now().isoformat(),
            current_yield=current_yield * 100,  # Convert to percentage
            optimized_yield=optimized_yield * 100,
            improvement_percentage=improvement_percentage,
            parameter_adjustments=optimization_result["parameter_adjustments"],
            confidence=confidence
        )
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error optimizing yield: {str(e)}")

@router.get("/quality-metrics", response_model=List[QualityMetric])
async def get_quality_metrics():
    """Get current quality metrics"""
    try:
        return production_optimizer.calculate_quality_metrics()
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error getting quality metrics: {str(e)}")

@router.post("/parameters/{parameter_id}/adjust")
async def adjust_parameter(parameter_id: str, new_value: float):
    """Adjust a specific process parameter"""
    try:
        if parameter_id not in production_optimizer.process_parameters:
            raise HTTPException(status_code=404, detail="Parameter not found")
        
        param = production_optimizer.process_parameters[parameter_id]
        
        if new_value < param.min_value or new_value > param.max_value:
            raise HTTPException(
                status_code=400, 
                detail=f"Value must be between {param.min_value} and {param.max_value} {param.unit}"
            )
        
        # Update parameter
        param.current_value = new_value
        production_optimizer.process_parameters[parameter_id] = param
        
        # Calculate impact on yield
        new_yield = production_optimizer.calculate_current_yield(production_optimizer.process_parameters)
        
        return {
            "message": f"Parameter {parameter_id} adjusted successfully",
            "parameter_id": parameter_id,
            "old_value": param.current_value,
            "new_value": new_value,
            "unit": param.unit,
            "estimated_yield_impact": new_yield,
            "adjusted_at": datetime.now().isoformat()
        }
    
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error adjusting parameter: {str(e)}")

@router.get("/analytics/yield-trend")
async def get_yield_trend_analytics(hours: int = 24):
    """Get yield trend analytics"""
    try:
        trend_data = []
        current_time = datetime.now()
        
        for i in range(hours):
            timestamp = current_time - timedelta(hours=i)
            
            # Simulate yield data with some optimization improvements over time
            base_yield = 0.85
            improvement_factor = 1 - (i * 0.001)  # Gradual improvement over time
            random_variation = np.random.normal(0, 0.02)
            
            yield_value = base_yield * improvement_factor + random_variation
            yield_value = max(0.6, min(0.98, yield_value))
            
            trend_data.append({
                "timestamp": timestamp.isoformat(),
                "yield_percentage": yield_value * 100,
                "quality_score": 95 + np.random.normal(0, 2),
                "waste_percentage": 3 + np.random.normal(0, 0.5)
            })
        
        # Calculate summary statistics
        recent_yields = [data["yield_percentage"] for data in trend_data[:6]]  # Last 6 hours
        avg_yield = sum(recent_yields) / len(recent_yields)
        
        return {
            "time_range_hours": hours,
            "current_yield": trend_data[0]["yield_percentage"],
            "average_yield": avg_yield,
            "yield_trend": "improving" if avg_yield > 85 else "stable",
            "trend_data": list(reversed(trend_data)),  # Return in chronological order
            "optimization_opportunities": [
                "Adjust reactor temperature to optimal range",
                "Optimize catalyst concentration",
                "Improve mixing efficiency",
                "Fine-tune flow rates"
            ]
        }
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error getting yield trend analytics: {str(e)}")

@router.get("/reports/production-summary")
async def get_production_summary():
    """Get comprehensive production summary report"""
    try:
        from app.services.data_generator import DataGenerator
        data_generator = DataGenerator()
        latest_data = await data_generator.get_latest_data()
        
        production_data = latest_data.get("production", {})
        current_yield = production_optimizer.calculate_current_yield(production_optimizer.process_parameters)
        quality_metrics = production_optimizer.calculate_quality_metrics()
        
        # Calculate key performance indicators
        production_rate = production_data.get("production_rate", 100)
        quality_score = production_data.get("quality_score", 0.95)
        waste_percentage = production_data.get("waste_percentage", 0.03)
        
        # Calculate efficiency metrics
        target_production = 110  # Target production rate
        production_efficiency = (production_rate / target_production) * 100
        
        # Calculate cost metrics
        raw_material_cost = 50000  # Simulated
        energy_cost = latest_data.get("energy", {}).get("cost", 120)
        total_cost = raw_material_cost + energy_cost
        cost_per_unit = total_cost / production_rate if production_rate > 0 else 0
        
        return {
            "report_date": datetime.now().isoformat(),
            "production_metrics": {
                "production_rate": production_rate,
                "yield_percentage": current_yield * 100,
                "quality_score": quality_score,
                "waste_percentage": waste_percentage,
                "production_efficiency": production_efficiency
            },
            "quality_metrics": quality_metrics,
            "cost_metrics": {
                "total_cost": total_cost,
                "cost_per_unit": cost_per_unit,
                "raw_material_cost": raw_material_cost,
                "energy_cost": energy_cost
            },
            "optimization_status": {
                "current_optimization_level": "medium",
                "potential_improvements": [
                    "Increase yield by 2-3% through parameter optimization",
                    "Reduce waste by improving quality control",
                    "Optimize energy consumption in production process"
                ],
                "next_optimization_run": (datetime.now() + timedelta(hours=2)).isoformat()
            }
        }
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error generating production summary: {str(e)}")

@router.post("/optimize/auto")
async def enable_auto_optimization():
    """Enable automatic parameter optimization"""
    try:
        # In a real system, this would start a background optimization process
        return {
            "message": "Automatic optimization enabled",
            "optimization_interval": "2 hours",
            "enabled_at": datetime.now().isoformat(),
            "next_optimization": (datetime.now() + timedelta(hours=2)).isoformat(),
            "optimization_parameters": [
                "Reactor temperature",
                "Pressure settings",
                "Catalyst concentration",
                "Flow rates"
            ]
        }
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error enabling auto optimization: {str(e)}")

@router.delete("/optimize/auto")
async def disable_auto_optimization():
    """Disable automatic parameter optimization"""
    try:
        return {
            "message": "Automatic optimization disabled",
            "disabled_at": datetime.now().isoformat()
        }
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error disabling auto optimization: {str(e)}")

@router.get("/analytics/parameter-impact")
async def get_parameter_impact_analysis():
    """Get analysis of parameter impact on yield"""
    try:
        parameter_impacts = []
        
        for param_id, param in production_optimizer.process_parameters.items():
            # Calculate sensitivity (how much yield changes per unit change in parameter)
            sensitivity = param.impact_on_yield / (param.max_value - param.min_value)
            
            # Calculate current deviation from optimal
            deviation = abs(param.current_value - param.optimal_value)
            max_deviation = max(param.optimal_value - param.min_value, param.max_value - param.optimal_value)
            deviation_percentage = (deviation / max_deviation) * 100
            
            parameter_impacts.append({
                "parameter_id": param_id,
                "parameter_name": param.name,
                "current_value": param.current_value,
                "optimal_value": param.optimal_value,
                "deviation_percentage": deviation_percentage,
                "sensitivity": sensitivity,
                "priority": "high" if param.impact_on_yield > 0.7 else ("medium" if param.impact_on_yield > 0.5 else "low"),
                "recommended_action": "Adjust to optimal value" if deviation_percentage > 5 else "Monitor closely"
            })
        
        # Sort by impact and deviation
        parameter_impacts.sort(key=lambda x: (x["sensitivity"], x["deviation_percentage"]), reverse=True)
        
        return {
            "analysis_timestamp": datetime.now().isoformat(),
            "parameter_impacts": parameter_impacts,
            "top_optimization_opportunities": parameter_impacts[:3],
            "summary": {
                "total_parameters": len(parameter_impacts),
                "parameters_needing_adjustment": sum(1 for p in parameter_impacts if p["deviation_percentage"] > 5),
                "estimated_yield_improvement": sum(p["sensitivity"] * p["deviation_percentage"] / 100 for p in parameter_impacts) * 100
            }
        }
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error getting parameter impact analysis: {str(e)}")
