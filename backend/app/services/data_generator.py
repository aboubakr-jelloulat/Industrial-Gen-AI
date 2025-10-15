"""
Data Generator Service for Industrial AI Training
Simulates real-time industrial data for all hackathon themes
"""

import asyncio
import json
import random
import time
from datetime import datetime, timedelta
from typing import Dict, List, Any, Optional
import numpy as np
from dataclasses import dataclass, asdict

@dataclass
class EquipmentData:
    """Equipment sensor data structure"""
    equipment_id: str
    timestamp: str
    temperature: float
    vibration: float
    pressure: float
    flow_rate: float
    power_consumption: float
    efficiency: float
    anomaly_score: float
    status: str  # "normal", "warning", "critical"

@dataclass
class EnergyData:
    """Energy consumption data structure"""
    timestamp: str
    total_consumption: float
    renewable_energy: float
    grid_energy: float
    efficiency: float
    cost: float
    peak_demand: float

@dataclass
class ProductionData:
    """Production metrics data structure"""
    timestamp: str
    production_rate: float
    quality_score: float
    yield_percentage: float
    waste_percentage: float
    downtime_minutes: int
    target_vs_actual: float

@dataclass
class SafetyData:
    """Safety and HSE data structure"""
    timestamp: str
    incident_count: int
    near_misses: int
    safety_score: float
    training_completion: float
    equipment_safety_status: str

class DataGenerator:
    """Generates realistic industrial data for training purposes"""
    
    def __init__(self):
        self.is_running = False
        self.start_time = datetime.now()
        self.equipment_list = [
            "PUMP_001", "PUMP_002", "COMPRESSOR_001", "COMPRESSOR_002",
            "CONVEYOR_001", "CONVEYOR_002", "REACTOR_001", "REACTOR_002",
            "HEAT_EXCHANGER_001", "HEAT_EXCHANGER_002"
        ]
        self.equipment_health = {eq: 1.0 for eq in self.equipment_list}
        self.anomaly_threshold = 0.7
        
    async def start_simulation(self):
        """Start the data simulation"""
        self.is_running = True
        self.start_time = datetime.now()
        print("🔄 Starting industrial data simulation...")
    
    async def stop_simulation(self):
        """Stop the data simulation"""
        self.is_running = False
        print("⏹️ Stopping industrial data simulation...")
    
    def reset_data(self):
        """Reset simulation data"""
        self.equipment_health = {eq: 1.0 for eq in self.equipment_list}
        self.start_time = datetime.now()
        print("🔄 Simulation data reset")
    
    def get_current_timestamp(self) -> str:
        """Get current timestamp in ISO format"""
        return datetime.now().isoformat()
    
    def generate_equipment_data(self, equipment_id: str) -> EquipmentData:
        """Generate realistic equipment sensor data"""
        current_time = datetime.now()
        
        # Simulate equipment degradation over time
        runtime_hours = (current_time - self.start_time).total_seconds() / 3600
        degradation_factor = min(0.3, runtime_hours * 0.01)  # Gradual degradation
        
        # Base values with some degradation
        base_temp = 75 + random.uniform(-5, 5) + degradation_factor * 20
        base_vibration = 2.5 + random.uniform(-0.5, 0.5) + degradation_factor * 5
        base_pressure = 150 + random.uniform(-10, 10) + degradation_factor * 30
        base_flow = 100 + random.uniform(-10, 10) - degradation_factor * 20
        base_power = 50 + random.uniform(-5, 5) + degradation_factor * 15
        
        # Calculate efficiency (decreases over time)
        efficiency = max(0.6, 1.0 - degradation_factor)
        
        # Calculate anomaly score
        anomaly_score = min(1.0, degradation_factor * 2 + random.uniform(0, 0.3))
        
        # Determine status
        if anomaly_score > self.anomaly_threshold:
            status = "critical"
        elif anomaly_score > 0.5:
            status = "warning"
        else:
            status = "normal"
        
        return EquipmentData(
            equipment_id=equipment_id,
            timestamp=current_time.isoformat(),
            temperature=round(base_temp, 2),
            vibration=round(base_vibration, 3),
            pressure=round(base_pressure, 2),
            flow_rate=round(base_flow, 2),
            power_consumption=round(base_power, 2),
            efficiency=round(efficiency, 3),
            anomaly_score=round(anomaly_score, 3),
            status=status
        )
    
    def generate_energy_data(self) -> EnergyData:
        """Generate energy consumption data"""
        current_time = datetime.now()
        
        # Simulate daily energy patterns
        hour = current_time.hour
        base_consumption = 1000 + 200 * np.sin(2 * np.pi * hour / 24)
        renewable_ratio = max(0.1, 0.3 + 0.2 * np.sin(2 * np.pi * hour / 24))
        
        total_consumption = base_consumption + random.uniform(-100, 100)
        renewable_energy = total_consumption * renewable_ratio
        grid_energy = total_consumption - renewable_energy
        efficiency = min(1.0, 0.85 + random.uniform(-0.1, 0.1))
        cost = grid_energy * 0.12 + renewable_energy * 0.05  # $/kWh rates
        peak_demand = total_consumption * (1 + random.uniform(0, 0.3))
        
        return EnergyData(
            timestamp=current_time.isoformat(),
            total_consumption=round(total_consumption, 2),
            renewable_energy=round(renewable_energy, 2),
            grid_energy=round(grid_energy, 2),
            efficiency=round(efficiency, 3),
            cost=round(cost, 2),
            peak_demand=round(peak_demand, 2)
        )
    
    def generate_production_data(self) -> ProductionData:
        """Generate production metrics data"""
        current_time = datetime.now()
        
        # Simulate production variations
        production_rate = 100 + random.uniform(-15, 15)
        quality_score = max(0.7, 0.95 + random.uniform(-0.1, 0.05))
        yield_percentage = max(0.8, 0.92 + random.uniform(-0.05, 0.03))
        waste_percentage = max(0.01, 0.03 + random.uniform(-0.01, 0.02))
        downtime_minutes = random.randint(0, 30)
        target_vs_actual = max(0.85, 1.0 + random.uniform(-0.1, 0.05))
        
        return ProductionData(
            timestamp=current_time.isoformat(),
            production_rate=round(production_rate, 2),
            quality_score=round(quality_score, 3),
            yield_percentage=round(yield_percentage, 3),
            waste_percentage=round(waste_percentage, 3),
            downtime_minutes=downtime_minutes,
            target_vs_actual=round(target_vs_actual, 3)
        )
    
    def generate_safety_data(self) -> SafetyData:
        """Generate safety and HSE data"""
        current_time = datetime.now()
        
        # Simulate safety metrics
        incident_count = random.randint(0, 2) if random.random() < 0.1 else 0
        near_misses = random.randint(0, 5)
        safety_score = max(0.7, 0.95 + random.uniform(-0.1, 0.05))
        training_completion = min(1.0, 0.85 + random.uniform(0, 0.1))
        equipment_safety_status = random.choice(["safe", "safe", "safe", "warning", "critical"])
        
        return SafetyData(
            timestamp=current_time.isoformat(),
            incident_count=incident_count,
            near_misses=near_misses,
            safety_score=round(safety_score, 3),
            training_completion=round(training_completion, 3),
            equipment_safety_status=equipment_safety_status
        )
    
    async def get_latest_data(self) -> Dict[str, Any]:
        """Get the latest comprehensive data set"""
        if not self.is_running:
            return {"status": "stopped"}
        
        # Generate all types of data
        equipment_data = [self.generate_equipment_data(eq) for eq in self.equipment_list]
        energy_data = self.generate_energy_data()
        production_data = self.generate_production_data()
        safety_data = self.generate_safety_data()
        
        # Calculate summary statistics
        critical_equipment = sum(1 for eq in equipment_data if eq.status == "critical")
        warning_equipment = sum(1 for eq in equipment_data if eq.status == "warning")
        avg_efficiency = sum(eq.efficiency for eq in equipment_data) / len(equipment_data)
        
        return {
            "timestamp": self.get_current_timestamp(),
            "equipment": [asdict(eq) for eq in equipment_data],
            "energy": asdict(energy_data),
            "production": asdict(production_data),
            "safety": asdict(safety_data),
            "summary": {
                "total_equipment": len(equipment_data),
                "critical_equipment": critical_equipment,
                "warning_equipment": warning_equipment,
                "avg_efficiency": round(avg_efficiency, 3),
                "overall_status": "critical" if critical_equipment > 0 else ("warning" if warning_equipment > 2 else "normal")
            }
        }
    
    def get_historical_data(self, hours: int = 24) -> List[Dict[str, Any]]:
        """Get historical data for the specified number of hours"""
        historical_data = []
        current_time = datetime.now()
        
        for i in range(hours * 60):  # Every minute for the specified hours
            timestamp = current_time - timedelta(minutes=i)
            # Simulate historical data generation
            data_point = {
                "timestamp": timestamp.isoformat(),
                "energy_consumption": 1000 + random.uniform(-200, 200),
                "production_rate": 100 + random.uniform(-20, 20),
                "equipment_failures": random.randint(0, 3),
                "safety_incidents": random.randint(0, 1)
            }
            historical_data.append(data_point)
        
        return list(reversed(historical_data))  # Return in chronological order
