"""
Intelligent Energy Optimization API
Design AI models to balance and optimize energy use
"""

from fastapi import APIRouter, HTTPException
from typing import List, Dict, Any, Optional
from pydantic import BaseModel
import numpy as np
from datetime import datetime, timedelta
import asyncio

router = APIRouter()

# Pydantic models
class EnergyProfile(BaseModel):
    timestamp: str
    total_consumption: float
    renewable_energy: float
    grid_energy: float
    efficiency: float
    cost: float
    carbon_footprint: float

class OptimizationResult(BaseModel):
    optimization_id: str
    timestamp: str
    current_cost: float
    optimized_cost: float
    savings_percentage: float
    recommendations: List[str]
    implementation_effort: str
    payback_period_months: float

class EnergySource(BaseModel):
    source_id: str
    name: str
    type: str  # "renewable", "grid", "battery", "generator"
    current_output: float
    max_capacity: float
    cost_per_kwh: float
    carbon_intensity: float
    efficiency: float

class LoadProfile(BaseModel):
    equipment_id: str
    name: str
    current_load: float
    priority: str  # "critical", "high", "medium", "low"
    can_shift: bool
    optimal_operating_hours: List[int]

class EnergyOptimizer:
    """AI-powered energy optimization system"""
    
    def __init__(self):
        self.energy_sources = {
            "solar": EnergySource(
                source_id="solar_001",
                name="Solar Panel Array",
                type="renewable",
                current_output=0,
                max_capacity=500,
                cost_per_kwh=0.05,
                carbon_intensity=0.04,
                efficiency=0.22
            ),
            "wind": EnergySource(
                source_id="wind_001",
                name="Wind Turbine",
                type="renewable",
                current_output=0,
                max_capacity=300,
                cost_per_kwh=0.08,
                carbon_intensity=0.02,
                efficiency=0.35
            ),
            "grid": EnergySource(
                source_id="grid_001",
                name="Grid Connection",
                type="grid",
                current_output=0,
                max_capacity=2000,
                cost_per_kwh=0.12,
                carbon_intensity=0.5,
                efficiency=0.95
            ),
            "battery": EnergySource(
                source_id="battery_001",
                name="Battery Storage",
                type="battery",
                current_output=0,
                max_capacity=200,
                cost_per_kwh=0.15,
                carbon_intensity=0.1,
                efficiency=0.85
            )
        }
        
        self.load_profiles = {
            "PUMP_001": LoadProfile(
                equipment_id="PUMP_001",
                name="Main Water Pump",
                current_load=50,
                priority="high",
                can_shift=False,
                optimal_operating_hours=list(range(6, 22))
            ),
            "COMPRESSOR_001": LoadProfile(
                equipment_id="COMPRESSOR_001",
                name="Air Compressor",
                current_load=75,
                priority="medium",
                can_shift=True,
                optimal_operating_hours=list(range(8, 16))
            ),
            "CONVEYOR_001": LoadProfile(
                equipment_id="CONVEYOR_001",
                name="Production Conveyor",
                current_load=30,
                priority="high",
                can_shift=False,
                optimal_operating_hours=list(range(6, 18))
            ),
            "HEAT_EXCHANGER_001": LoadProfile(
                equipment_id="HEAT_EXCHANGER_001",
                name="Process Heat Exchanger",
                current_load=100,
                priority="critical",
                can_shift=False,
                optimal_operating_hours=list(range(0, 24))
            )
        }
    
    def calculate_renewable_output(self, timestamp: datetime) -> Dict[str, float]:
        """Calculate renewable energy output based on time and weather conditions"""
        hour = timestamp.hour
        
        # Solar output (peak at noon)
        solar_output = 0
        if 6 <= hour <= 18:
            solar_output = self.energy_sources["solar"].max_capacity * np.sin(np.pi * (hour - 6) / 12) * np.random.uniform(0.7, 1.0)
        
        # Wind output (more variable)
        wind_output = self.energy_sources["wind"].max_capacity * np.random.uniform(0.2, 0.8)
        
        return {
            "solar": max(0, solar_output),
            "wind": max(0, wind_output)
        }
    
    def optimize_energy_mix(self, demand: float, timestamp: datetime) -> Dict[str, Any]:
        """Optimize energy source mix to minimize cost and carbon footprint"""
        
        # Calculate available renewable energy
        renewable_output = self.calculate_renewable_output(timestamp)
        total_renewable = renewable_output["solar"] + renewable_output["wind"]
        
        # Simple optimization algorithm
        optimized_mix = {}
        remaining_demand = demand
        total_cost = 0
        total_carbon = 0
        
        # Use renewable energy first (cheapest and cleanest)
        renewable_used = min(remaining_demand, total_renewable)
        optimized_mix["renewable"] = renewable_used
        remaining_demand -= renewable_used
        
        # Use battery storage if available and cost-effective
        battery_capacity = self.energy_sources["battery"].max_capacity
        battery_cost = self.energy_sources["battery"].cost_per_kwh
        
        if remaining_demand > 0 and battery_cost < self.energy_sources["grid"].cost_per_kwh:
            battery_used = min(remaining_demand, battery_capacity)
            optimized_mix["battery"] = battery_used
            remaining_demand -= battery_used
        
        # Use grid energy for remaining demand
        if remaining_demand > 0:
            optimized_mix["grid"] = remaining_demand
        
        # Calculate costs and carbon footprint
        for source, amount in optimized_mix.items():
            if source == "renewable":
                # Proportional cost based on solar/wind mix
                solar_ratio = renewable_output["solar"] / total_renewable if total_renewable > 0 else 0
                wind_ratio = renewable_output["wind"] / total_renewable if total_renewable > 0 else 0
                avg_cost = (solar_ratio * self.energy_sources["solar"].cost_per_kwh + 
                           wind_ratio * self.energy_sources["wind"].cost_per_kwh)
                avg_carbon = (solar_ratio * self.energy_sources["solar"].carbon_intensity + 
                             wind_ratio * self.energy_sources["wind"].carbon_intensity)
            else:
                avg_cost = self.energy_sources[source].cost_per_kwh
                avg_carbon = self.energy_sources[source].carbon_intensity
            
            total_cost += amount * avg_cost
            total_carbon += amount * avg_carbon
        
        return {
            "optimized_mix": optimized_mix,
            "total_cost": total_cost,
            "total_carbon": total_carbon,
            "renewable_percentage": (optimized_mix.get("renewable", 0) / demand) * 100 if demand > 0 else 0
        }
    
    def optimize_load_scheduling(self, timestamp: datetime) -> Dict[str, Any]:
        """Optimize load scheduling to reduce peak demand and costs"""
        
        current_hour = timestamp.hour
        optimizations = []
        
        for equipment_id, load_profile in self.load_profiles.items():
            if load_profile.can_shift and current_hour not in load_profile.optimal_operating_hours:
                # Calculate potential savings
                peak_hour_cost = self.energy_sources["grid"].cost_per_kwh * 1.5  # Peak pricing
                off_peak_cost = self.energy_sources["grid"].cost_per_kwh * 0.7  # Off-peak pricing
                
                savings = load_profile.current_load * (peak_hour_cost - off_peak_cost)
                
                optimizations.append({
                    "equipment_id": equipment_id,
                    "current_hour": current_hour,
                    "recommended_hour": min(load_profile.optimal_operating_hours, key=lambda x: abs(x - current_hour)),
                    "potential_savings": savings,
                    "load_amount": load_profile.current_load
                })
        
        return {
            "optimizations": optimizations,
            "total_potential_savings": sum(opt["potential_savings"] for opt in optimizations)
        }

# Global optimizer instance
energy_optimizer = EnergyOptimizer()

@router.get("/profile", response_model=EnergyProfile)
async def get_energy_profile():
    """Get current energy consumption profile"""
    try:
        from app.services.data_generator import DataGenerator
        data_generator = DataGenerator()
        latest_data = await data_generator.get_latest_data()
        
        energy_data = latest_data.get("energy", {})
        current_time = datetime.now()
        
        # Calculate renewable output
        renewable_output = energy_optimizer.calculate_renewable_output(current_time)
        total_renewable = renewable_output["solar"] + renewable_output["wind"]
        
        total_consumption = energy_data.get("total_consumption", 1000)
        grid_energy = max(0, total_consumption - total_renewable)
        efficiency = energy_data.get("efficiency", 0.85)
        cost = energy_data.get("cost", 120)
        
        # Calculate carbon footprint
        carbon_footprint = (total_renewable * 0.03 + grid_energy * 0.5)
        
        return EnergyProfile(
            timestamp=current_time.isoformat(),
            total_consumption=total_consumption,
            renewable_energy=total_renewable,
            grid_energy=grid_energy,
            efficiency=efficiency,
            cost=cost,
            carbon_footprint=carbon_footprint
        )
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error getting energy profile: {str(e)}")

@router.post("/optimize", response_model=OptimizationResult)
async def optimize_energy_consumption():
    """Run energy optimization analysis"""
    try:
        from app.services.data_generator import DataGenerator
        data_generator = DataGenerator()
        latest_data = await data_generator.get_latest_data()
        
        energy_data = latest_data.get("energy", {})
        current_demand = energy_data.get("total_consumption", 1000)
        current_cost = energy_data.get("cost", 120)
        current_time = datetime.now()
        
        # Run optimization
        optimization_result = energy_optimizer.optimize_energy_mix(current_demand, current_time)
        load_optimization = energy_optimizer.optimize_load_scheduling(current_time)
        
        optimized_cost = optimization_result["total_cost"] - load_optimization["total_potential_savings"]
        savings_percentage = ((current_cost - optimized_cost) / current_cost) * 100 if current_cost > 0 else 0
        
        # Generate recommendations
        recommendations = []
        
        if optimization_result["renewable_percentage"] < 30:
            recommendations.append("Increase renewable energy capacity to reduce grid dependency")
        
        if load_optimization["total_potential_savings"] > 10:
            recommendations.append("Implement load shifting for non-critical equipment")
        
        if optimization_result["total_carbon"] > current_demand * 0.3:
            recommendations.append("Optimize energy mix to reduce carbon footprint")
        
        # Determine implementation effort
        if len(recommendations) == 0:
            implementation_effort = "none"
            payback_period = 0
        elif len(recommendations) <= 2:
            implementation_effort = "low"
            payback_period = 6
        else:
            implementation_effort = "medium"
            payback_period = 12
        
        return OptimizationResult(
            optimization_id=f"opt_{current_time.strftime('%Y%m%d_%H%M%S')}",
            timestamp=current_time.isoformat(),
            current_cost=current_cost,
            optimized_cost=optimized_cost,
            savings_percentage=savings_percentage,
            recommendations=recommendations,
            implementation_effort=implementation_effort,
            payback_period_months=payback_period
        )
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error optimizing energy consumption: {str(e)}")

@router.get("/sources", response_model=List[EnergySource])
async def get_energy_sources():
    """Get information about available energy sources"""
    try:
        current_time = datetime.now()
        renewable_output = energy_optimizer.calculate_renewable_output(current_time)
        
        # Update current outputs
        energy_optimizer.energy_sources["solar"].current_output = renewable_output["solar"]
        energy_optimizer.energy_sources["wind"].current_output = renewable_output["wind"]
        
        return list(energy_optimizer.energy_sources.values())
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error getting energy sources: {str(e)}")

@router.get("/loads", response_model=List[LoadProfile])
async def get_load_profiles():
    """Get current load profiles for equipment"""
    try:
        return list(energy_optimizer.load_profiles.values())
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error getting load profiles: {str(e)}")

@router.get("/forecast/{hours}")
async def get_energy_forecast(hours: int = 24):
    """Get energy consumption and optimization forecast"""
    try:
        forecast = []
        current_time = datetime.now()
        
        for i in range(hours):
            forecast_time = current_time + timedelta(hours=i)
            
            # Simulate demand pattern
            hour = forecast_time.hour
            base_demand = 1000 + 200 * np.sin(2 * np.pi * hour / 24)
            demand = base_demand + np.random.normal(0, 50)
            
            # Run optimization for this hour
            optimization = energy_optimizer.optimize_energy_mix(demand, forecast_time)
            renewable_output = energy_optimizer.calculate_renewable_output(forecast_time)
            
            forecast.append({
                "timestamp": forecast_time.isoformat(),
                "predicted_demand": demand,
                "renewable_available": renewable_output["solar"] + renewable_output["wind"],
                "optimized_cost": optimization["total_cost"],
                "carbon_footprint": optimization["total_carbon"],
                "renewable_percentage": optimization["renewable_percentage"]
            })
        
        return {
            "forecast_hours": hours,
            "generated_at": current_time.isoformat(),
            "forecast_data": forecast
        }
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error generating energy forecast: {str(e)}")

@router.get("/analytics/efficiency")
async def get_efficiency_analytics():
    """Get energy efficiency analytics"""
    try:
        from app.services.data_generator import DataGenerator
        data_generator = DataGenerator()
        latest_data = await data_generator.get_latest_data()
        
        energy_data = latest_data.get("energy", {})
        
        # Calculate efficiency metrics
        current_efficiency = energy_data.get("efficiency", 0.85)
        
        # Simulate historical efficiency data
        historical_efficiency = []
        for i in range(24):
            historical_efficiency.append({
                "hour": i,
                "efficiency": current_efficiency + np.random.normal(0, 0.05)
            })
        
        return {
            "current_efficiency": current_efficiency,
            "target_efficiency": 0.90,
            "efficiency_trend": "improving",
            "historical_data": historical_efficiency,
            "efficiency_grade": "B+" if current_efficiency >= 0.85 else "C",
            "improvement_opportunities": [
                "Optimize heat exchanger networks",
                "Implement variable frequency drives",
                "Improve insulation on process equipment",
                "Use waste heat recovery systems"
            ]
        }
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error getting efficiency analytics: {str(e)}")

@router.post("/loads/{equipment_id}/schedule")
async def schedule_load_optimization(equipment_id: str, target_hour: int):
    """Schedule load optimization for specific equipment"""
    try:
        if equipment_id not in energy_optimizer.load_profiles:
            raise HTTPException(status_code=404, detail="Equipment not found")
        
        load_profile = energy_optimizer.load_profiles[equipment_id]
        
        if not load_profile.can_shift:
            raise HTTPException(status_code=400, detail="Equipment cannot be scheduled for load shifting")
        
        if target_hour < 0 or target_hour > 23:
            raise HTTPException(status_code=400, detail="Target hour must be between 0 and 23")
        
        # Calculate potential savings
        current_hour = datetime.now().hour
        peak_hour_cost = energy_optimizer.energy_sources["grid"].cost_per_kwh * 1.5
        target_hour_cost = energy_optimizer.energy_sources["grid"].cost_per_kwh * (1.5 if 17 <= target_hour <= 19 else 0.7)
        
        savings = load_profile.current_load * (peak_hour_cost - target_hour_cost)
        
        return {
            "message": f"Load optimization scheduled for {equipment_id}",
            "equipment_id": equipment_id,
            "current_hour": current_hour,
            "target_hour": target_hour,
            "estimated_savings": savings,
            "scheduled_at": datetime.now().isoformat()
        }
    
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error scheduling load optimization: {str(e)}")

@router.get("/reports/carbon-footprint")
async def get_carbon_footprint_report():
    """Get carbon footprint analysis report"""
    try:
        from app.services.data_generator import DataGenerator
        data_generator = DataGenerator()
        latest_data = await data_generator.get_latest_data()
        
        energy_data = latest_data.get("energy", {})
        current_time = datetime.now()
        
        # Calculate current carbon footprint
        total_consumption = energy_data.get("total_consumption", 1000)
        renewable_output = energy_optimizer.calculate_renewable_output(current_time)
        total_renewable = renewable_output["solar"] + renewable_output["wind"]
        grid_energy = max(0, total_consumption - total_renewable)
        
        current_carbon = total_renewable * 0.03 + grid_energy * 0.5
        
        # Calculate optimized carbon footprint
        optimization = energy_optimizer.optimize_energy_mix(total_consumption, current_time)
        optimized_carbon = optimization["total_carbon"]
        
        carbon_reduction = current_carbon - optimized_carbon
        reduction_percentage = (carbon_reduction / current_carbon) * 100 if current_carbon > 0 else 0
        
        return {
            "report_date": current_time.isoformat(),
            "current_carbon_footprint": current_carbon,
            "optimized_carbon_footprint": optimized_carbon,
            "carbon_reduction": carbon_reduction,
            "reduction_percentage": reduction_percentage,
            "renewable_percentage": (total_renewable / total_consumption) * 100 if total_consumption > 0 else 0,
            "target_carbon_intensity": 0.2,  # kg CO2/kWh
            "current_carbon_intensity": current_carbon / total_consumption if total_consumption > 0 else 0,
            "environmental_impact": {
                "trees_equivalent": carbon_reduction * 0.02,  # Approximate trees needed to offset
                "cars_equivalent": carbon_reduction * 0.001   # Equivalent cars off the road
            }
        }
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error generating carbon footprint report: {str(e)}")
