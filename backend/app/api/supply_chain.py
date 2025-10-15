"""
Generative AI for Supply Chain Synchronization API
Simulate and optimize production and logistics plans in real time
"""

from fastapi import APIRouter, HTTPException
from typing import List, Dict, Any, Optional
from pydantic import BaseModel
import numpy as np
from datetime import datetime, timedelta
import asyncio

router = APIRouter()

# Pydantic models
class SupplyChainNode(BaseModel):
    node_id: str
    name: str
    type: str  # "supplier", "manufacturing", "warehouse", "customer"
    capacity: float
    current_load: float
    location: Dict[str, float]  # lat, lon
    lead_time_hours: int

class SupplyChainFlow(BaseModel):
    flow_id: str
    from_node: str
    to_node: str
    product_type: str
    quantity: float
    cost_per_unit: float
    transport_time_hours: int
    status: str  # "planned", "in_transit", "delivered"

class OptimizationScenario(BaseModel):
    scenario_id: str
    name: str
    description: str
    constraints: Dict[str, Any]
    objectives: List[str]  # ["minimize_cost", "minimize_time", "maximize_reliability"]
    results: Dict[str, Any]

class SupplyChainOptimizer:
    """AI-powered supply chain optimization system"""
    
    def __init__(self):
        self.supply_chain_nodes = {
            "supplier_1": SupplyChainNode(
                node_id="supplier_1",
                name="Raw Material Supplier A",
                type="supplier",
                capacity=1000,
                current_load=750,
                location={"lat": 33.5731, "lon": -7.5898},  # Casablanca
                lead_time_hours=24
            ),
            "supplier_2": SupplyChainNode(
                node_id="supplier_2",
                name="Raw Material Supplier B",
                type="supplier",
                capacity=800,
                current_load=600,
                location={"lat": 34.0209, "lon": -6.8416},  # Rabat
                lead_time_hours=18
            ),
            "manufacturing_plant": SupplyChainNode(
                node_id="manufacturing_plant",
                name="OCP Manufacturing Plant",
                type="manufacturing",
                capacity=2000,
                current_load=1500,
                location={"lat": 33.5731, "lon": -7.5898},  # Casablanca
                lead_time_hours=48
            ),
            "warehouse_1": SupplyChainNode(
                node_id="warehouse_1",
                name="Distribution Center North",
                type="warehouse",
                capacity=500,
                current_load=300,
                location={"lat": 35.7595, "lon": -5.8339},  # Tangier
                lead_time_hours=12
            ),
            "warehouse_2": SupplyChainNode(
                node_id="warehouse_2",
                name="Distribution Center South",
                type="warehouse",
                capacity=600,
                current_load=400,
                location={"lat": 30.4278, "lon": -9.5981},  # Agadir
                lead_time_hours=8
            ),
            "customer_1": SupplyChainNode(
                node_id="customer_1",
                name="European Customer",
                type="customer",
                capacity=200,
                current_load=180,
                location={"lat": 41.9028, "lon": 12.4964},  # Rome
                lead_time_hours=72
            )
        }
        
        self.active_flows = []
        self.optimization_scenarios = {}
    
    def calculate_distance(self, node1: SupplyChainNode, node2: SupplyChainNode) -> float:
        """Calculate distance between two nodes (simplified)"""
        lat1, lon1 = node1.location["lat"], node1.location["lon"]
        lat2, lon2 = node2.location["lat"], node2.location["lon"]
        
        # Simple distance calculation (not accurate for long distances)
        distance = np.sqrt((lat2 - lat1)**2 + (lon2 - lon1)**2) * 111  # Rough km conversion
        return distance
    
    def optimize_route(self, from_node_id: str, to_node_id: str, quantity: float, product_type: str) -> Dict[str, Any]:
        """Optimize route for supply chain flow"""
        from_node = self.supply_chain_nodes[from_node_id]
        to_node = self.supply_chain_nodes[to_node_id]
        
        # Calculate direct route
        direct_distance = self.calculate_distance(from_node, to_node)
        direct_time = direct_distance / 80  # Assume 80 km/h average speed
        direct_cost = quantity * 0.5 * direct_distance  # Cost per unit per km
        
        # Check if capacity is available
        if from_node.current_load + quantity > from_node.capacity:
            return {
                "feasible": False,
                "reason": "Insufficient capacity at source node",
                "alternative_routes": []
            }
        
        if to_node.current_load + quantity > to_node.capacity:
            return {
                "feasible": False,
                "reason": "Insufficient capacity at destination node",
                "alternative_routes": []
            }
        
        # Find alternative routes through intermediate nodes
        alternative_routes = []
        for node_id, node in self.supply_chain_nodes.items():
            if node_id not in [from_node_id, to_node_id] and node.type == "warehouse":
                # Route through intermediate node
                leg1_distance = self.calculate_distance(from_node, node)
                leg2_distance = self.calculate_distance(node, to_node)
                total_distance = leg1_distance + leg2_distance
                total_time = (leg1_distance + leg2_distance) / 80
                total_cost = quantity * 0.5 * total_distance
                
                alternative_routes.append({
                    "route": [from_node_id, node_id, to_node_id],
                    "total_distance": total_distance,
                    "total_time": total_time,
                    "total_cost": total_cost,
                    "intermediate_node": node_id
                })
        
        return {
            "feasible": True,
            "direct_route": {
                "route": [from_node_id, to_node_id],
                "distance": direct_distance,
                "time": direct_time,
                "cost": direct_cost
            },
            "alternative_routes": alternative_routes,
            "recommended_route": min(alternative_routes + [{
                "route": [from_node_id, to_node_id],
                "total_distance": direct_distance,
                "total_time": direct_time,
                "total_cost": direct_cost
            }], key=lambda x: x["total_cost"])
        }
    
    def simulate_scenario(self, scenario_name: str, constraints: Dict[str, Any]) -> OptimizationScenario:
        """Simulate a supply chain optimization scenario"""
        scenario_id = f"scenario_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        
        # Simulate different scenarios
        if scenario_name == "demand_surge":
            results = {
                "total_cost": 150000,
                "total_time": 120,
                "reliability_score": 0.85,
                "recommendations": [
                    "Increase inventory at distribution centers",
                    "Negotiate priority shipping with suppliers",
                    "Activate backup manufacturing capacity"
                ]
            }
        elif scenario_name == "supplier_disruption":
            results = {
                "total_cost": 180000,
                "total_time": 144,
                "reliability_score": 0.75,
                "recommendations": [
                    "Diversify supplier base",
                    "Increase safety stock levels",
                    "Develop alternative supply routes"
                ]
            }
        elif scenario_name == "cost_optimization":
            results = {
                "total_cost": 120000,
                "total_time": 96,
                "reliability_score": 0.90,
                "recommendations": [
                    "Optimize transportation routes",
                    "Consolidate shipments",
                    "Negotiate better rates with carriers"
                ]
            }
        else:
            results = {
                "total_cost": 135000,
                "total_time": 108,
                "reliability_score": 0.88,
                "recommendations": [
                    "Maintain current supply chain configuration",
                    "Monitor performance metrics closely"
                ]
            }
        
        scenario = OptimizationScenario(
            scenario_id=scenario_id,
            name=scenario_name,
            description=f"Supply chain optimization scenario: {scenario_name}",
            constraints=constraints,
            objectives=["minimize_cost", "minimize_time", "maximize_reliability"],
            results=results
        )
        
        self.optimization_scenarios[scenario_id] = scenario
        return scenario

# Global optimizer instance
supply_chain_optimizer = SupplyChainOptimizer()

@router.get("/nodes", response_model=List[SupplyChainNode])
async def get_supply_chain_nodes():
    """Get all supply chain nodes"""
    try:
        return list(supply_chain_optimizer.supply_chain_nodes.values())
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error getting supply chain nodes: {str(e)}")

@router.get("/flows", response_model=List[SupplyChainFlow])
async def get_active_flows():
    """Get currently active supply chain flows"""
    try:
        # Generate some sample flows
        flows = [
            SupplyChainFlow(
                flow_id="flow_001",
                from_node="supplier_1",
                to_node="manufacturing_plant",
                product_type="raw_material",
                quantity=500,
                cost_per_unit=10.50,
                transport_time_hours=24,
                status="in_transit"
            ),
            SupplyChainFlow(
                flow_id="flow_002",
                from_node="manufacturing_plant",
                to_node="warehouse_1",
                product_type="finished_goods",
                quantity=200,
                cost_per_unit=25.00,
                transport_time_hours=12,
                status="planned"
            ),
            SupplyChainFlow(
                flow_id="flow_003",
                from_node="warehouse_2",
                to_node="customer_1",
                product_type="finished_goods",
                quantity=150,
                cost_per_unit=30.00,
                transport_time_hours=72,
                status="delivered"
            )
        ]
        
        return flows
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error getting active flows: {str(e)}")

@router.post("/optimize/route")
async def optimize_supply_route(
    from_node: str,
    to_node: str,
    quantity: float,
    product_type: str
):
    """Optimize route for supply chain flow"""
    try:
        if from_node not in supply_chain_optimizer.supply_chain_nodes:
            raise HTTPException(status_code=404, detail="Source node not found")
        
        if to_node not in supply_chain_optimizer.supply_chain_nodes:
            raise HTTPException(status_code=404, detail="Destination node not found")
        
        optimization_result = supply_chain_optimizer.optimize_route(from_node, to_node, quantity, product_type)
        
        return {
            "optimization_result": optimization_result,
            "optimized_at": datetime.now().isoformat(),
            "request_details": {
                "from_node": from_node,
                "to_node": to_node,
                "quantity": quantity,
                "product_type": product_type
            }
        }
    
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error optimizing route: {str(e)}")

@router.post("/simulate/{scenario_name}", response_model=OptimizationScenario)
async def simulate_scenario(scenario_name: str, constraints: Dict[str, Any] = {}):
    """Simulate a supply chain optimization scenario"""
    try:
        scenario = supply_chain_optimizer.simulate_scenario(scenario_name, constraints)
        return scenario
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error simulating scenario: {str(e)}")

@router.get("/scenarios", response_model=List[OptimizationScenario])
async def get_optimization_scenarios():
    """Get all optimization scenarios"""
    try:
        return list(supply_chain_optimizer.optimization_scenarios.values())
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error getting optimization scenarios: {str(e)}")

@router.get("/analytics/performance")
async def get_supply_chain_performance():
    """Get supply chain performance analytics"""
    try:
        # Calculate performance metrics
        total_nodes = len(supply_chain_optimizer.supply_chain_nodes)
        total_capacity = sum(node.capacity for node in supply_chain_optimizer.supply_chain_nodes.values())
        total_load = sum(node.current_load for node in supply_chain_optimizer.supply_chain_nodes.values())
        utilization_rate = (total_load / total_capacity) * 100 if total_capacity > 0 else 0
        
        # Calculate average lead times by node type
        lead_times_by_type = {}
        for node in supply_chain_optimizer.supply_chain_nodes.values():
            if node.type not in lead_times_by_type:
                lead_times_by_type[node.type] = []
            lead_times_by_type[node.type].append(node.lead_time_hours)
        
        avg_lead_times = {
            node_type: sum(times) / len(times) 
            for node_type, times in lead_times_by_type.items()
        }
        
        return {
            "analysis_timestamp": datetime.now().isoformat(),
            "performance_metrics": {
                "total_nodes": total_nodes,
                "total_capacity": total_capacity,
                "total_load": total_load,
                "utilization_rate": round(utilization_rate, 2),
                "avg_lead_times_by_type": avg_lead_times
            },
            "efficiency_indicators": {
                "on_time_delivery": 0.92,
                "cost_efficiency": 0.88,
                "inventory_turnover": 6.5,
                "supplier_reliability": 0.95
            },
            "optimization_opportunities": [
                "Reduce transportation costs through route optimization",
                "Improve inventory management at distribution centers",
                "Enhance supplier collaboration and visibility",
                "Implement predictive analytics for demand forecasting"
            ]
        }
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error getting performance analytics: {str(e)}")

@router.get("/forecast/demand/{days}")
async def get_demand_forecast(days: int = 30):
    """Get demand forecast for supply chain planning"""
    try:
        forecast_data = []
        current_date = datetime.now()
        
        for i in range(days):
            forecast_date = current_date + timedelta(days=i)
            
            # Simulate demand patterns
            base_demand = 100
            seasonal_factor = 1 + 0.2 * np.sin(2 * np.pi * i / 365)  # Seasonal variation
            trend_factor = 1 + (i * 0.001)  # Slight upward trend
            random_factor = np.random.normal(1, 0.1)  # Random variation
            
            forecasted_demand = base_demand * seasonal_factor * trend_factor * random_factor
            forecasted_demand = max(50, min(200, forecasted_demand))  # Constrain between 50-200
            
            forecast_data.append({
                "date": forecast_date.isoformat(),
                "forecasted_demand": round(forecasted_demand, 1),
                "confidence_interval_lower": round(forecasted_demand * 0.9, 1),
                "confidence_interval_upper": round(forecasted_demand * 1.1, 1),
                "demand_type": "finished_goods"
            })
        
        return {
            "forecast_period_days": days,
            "generated_at": current_date.isoformat(),
            "forecast_data": forecast_data,
            "summary": {
                "avg_daily_demand": round(sum(d["forecasted_demand"] for d in forecast_data) / days, 1),
                "peak_demand": max(d["forecasted_demand"] for d in forecast_data),
                "min_demand": min(d["forecasted_demand"] for d in forecast_data),
                "demand_volatility": 0.15  # 15% coefficient of variation
            }
        }
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error generating demand forecast: {str(e)}")

@router.post("/flows/create")
async def create_supply_flow(flow_data: Dict[str, Any]):
    """Create a new supply chain flow"""
    try:
        flow_id = f"flow_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        
        new_flow = SupplyChainFlow(
            flow_id=flow_id,
            from_node=flow_data["from_node"],
            to_node=flow_data["to_node"],
            product_type=flow_data["product_type"],
            quantity=flow_data["quantity"],
            cost_per_unit=flow_data.get("cost_per_unit", 0),
            transport_time_hours=flow_data.get("transport_time_hours", 24),
            status="planned"
        )
        
        supply_chain_optimizer.active_flows.append(new_flow)
        
        return {
            "message": "Supply chain flow created successfully",
            "flow_id": flow_id,
            "flow_details": new_flow,
            "created_at": datetime.now().isoformat()
        }
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error creating supply flow: {str(e)}")

@router.get("/reports/supply-chain-summary")
async def get_supply_chain_summary():
    """Get comprehensive supply chain summary report"""
    try:
        # Calculate key metrics
        total_nodes = len(supply_chain_optimizer.supply_chain_nodes)
        total_capacity = sum(node.capacity for node in supply_chain_optimizer.supply_chain_nodes.values())
        total_load = sum(node.current_load for node in supply_chain_optimizer.supply_chain_nodes.values())
        
        # Calculate costs
        total_transport_cost = sum(
            flow.quantity * flow.cost_per_unit 
            for flow in supply_chain_optimizer.active_flows 
            if flow.status == "in_transit"
        )
        
        # Calculate performance indicators
        on_time_delivery_rate = 0.92
        inventory_turnover = 6.5
        supplier_reliability = 0.95
        
        return {
            "report_date": datetime.now().isoformat(),
            "supply_chain_overview": {
                "total_nodes": total_nodes,
                "total_capacity": total_capacity,
                "current_utilization": round((total_load / total_capacity) * 100, 2),
                "active_flows": len(supply_chain_optimizer.active_flows)
            },
            "performance_metrics": {
                "on_time_delivery_rate": on_time_delivery_rate,
                "inventory_turnover": inventory_turnover,
                "supplier_reliability": supplier_reliability,
                "total_transport_cost": total_transport_cost
            },
            "optimization_recommendations": [
                {
                    "recommendation": "Implement dynamic routing optimization",
                    "potential_savings": "$50,000 annually",
                    "implementation_effort": "medium"
                },
                {
                    "recommendation": "Enhance demand forecasting accuracy",
                    "potential_savings": "$30,000 annually",
                    "implementation_effort": "low"
                },
                {
                    "recommendation": "Optimize inventory levels at distribution centers",
                    "potential_savings": "$75,000 annually",
                    "implementation_effort": "high"
                }
            ],
            "risk_assessment": {
                "supplier_concentration_risk": "medium",
                "transportation_risk": "low",
                "demand_volatility_risk": "medium",
                "overall_risk_level": "medium"
            }
        }
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error generating supply chain summary: {str(e)}")
