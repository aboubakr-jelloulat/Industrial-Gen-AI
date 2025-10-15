"""
Industrial Copilot API
LLM-powered dashboard for real-time production insights and KPI visualization
"""

from fastapi import APIRouter, HTTPException, Query
from typing import List, Dict, Any, Optional
from pydantic import BaseModel
import asyncio
import json
from datetime import datetime, timedelta
import numpy as np

router = APIRouter()

# Pydantic models
class KPI(BaseModel):
    name: str
    value: float
    unit: str
    target: Optional[float] = None
    status: str  # "good", "warning", "critical"
    trend: str  # "up", "down", "stable"
    change_percent: float

class DashboardWidget(BaseModel):
    id: str
    title: str
    type: str  # "kpi", "chart", "table", "alert"
    data: Dict[str, Any]
    refresh_interval: int  # seconds

class Insight(BaseModel):
    id: str
    title: str
    description: str
    severity: str  # "info", "warning", "critical"
    category: str
    timestamp: str
    confidence: float
    recommended_action: Optional[str] = None

class CopilotSuggestion(BaseModel):
    suggestion: str
    reasoning: str
    impact: str  # "low", "medium", "high"
    implementation_effort: str  # "easy", "medium", "hard"
    expected_benefit: str

class IndustrialCopilot:
    """Industrial copilot for production insights and recommendations"""
    
    def __init__(self):
        self.insights_history = []
        self.kpi_trends = {}
        self.alert_thresholds = {
            "production_efficiency": {"warning": 0.85, "critical": 0.75},
            "energy_consumption": {"warning": 1100, "critical": 1300},
            "quality_score": {"warning": 0.90, "critical": 0.85},
            "downtime_percentage": {"warning": 5.0, "critical": 10.0}
        }
    
    def calculate_kpis(self, data: Dict[str, Any]) -> List[KPI]:
        """Calculate key performance indicators"""
        kpis = []
        
        # Production Efficiency
        production_data = data.get("production", {})
        efficiency = production_data.get("yield_percentage", 0.92)
        kpis.append(KPI(
            name="Production Efficiency",
            value=efficiency * 100,
            unit="%",
            target=95.0,
            status="good" if efficiency >= 0.95 else ("warning" if efficiency >= 0.85 else "critical"),
            trend="stable",
            change_percent=2.1
        ))
        
        # Energy Consumption
        energy_data = data.get("energy", {})
        consumption = energy_data.get("total_consumption", 1000)
        kpis.append(KPI(
            name="Energy Consumption",
            value=consumption,
            unit="kWh",
            target=950,
            status="good" if consumption <= 950 else ("warning" if consumption <= 1100 else "critical"),
            trend="up" if consumption > 950 else "down",
            change_percent=-1.5
        ))
        
        # Quality Score
        quality = production_data.get("quality_score", 0.95)
        kpis.append(KPI(
            name="Quality Score",
            value=quality * 100,
            unit="%",
            target=98.0,
            status="good" if quality >= 0.98 else ("warning" if quality >= 0.90 else "critical"),
            trend="stable",
            change_percent=0.3
        ))
        
        # Downtime Percentage
        downtime_minutes = production_data.get("downtime_minutes", 15)
        downtime_percent = (downtime_minutes / (24 * 60)) * 100
        kpis.append(KPI(
            name="Downtime",
            value=downtime_percent,
            unit="%",
            target=2.0,
            status="good" if downtime_percent <= 2.0 else ("warning" if downtime_percent <= 5.0 else "critical"),
            trend="down" if downtime_percent < 5.0 else "up",
            change_percent=-15.2
        ))
        
        # Overall Equipment Effectiveness (OEE)
        availability = 1 - (downtime_percent / 100)
        performance = min(1.0, efficiency)
        quality_factor = quality
        oee = availability * performance * quality_factor
        
        kpis.append(KPI(
            name="Overall Equipment Effectiveness",
            value=oee * 100,
            unit="%",
            target=85.0,
            status="good" if oee >= 0.85 else ("warning" if oee >= 0.75 else "critical"),
            trend="up" if oee > 0.80 else "down",
            change_percent=3.2
        ))
        
        return kpis
    
    def generate_insights(self, data: Dict[str, Any]) -> List[Insight]:
        """Generate AI-powered insights from production data"""
        insights = []
        current_time = datetime.now().isoformat()
        
        # Analyze equipment status
        equipment_data = data.get("equipment", [])
        critical_equipment = [eq for eq in equipment_data if eq.get("status") == "critical"]
        warning_equipment = [eq for eq in equipment_data if eq.get("status") == "warning"]
        
        if critical_equipment:
            insights.append(Insight(
                id="eq_critical_001",
                title="Critical Equipment Alert",
                description=f"{len(critical_equipment)} equipment units require immediate attention",
                severity="critical",
                category="Equipment",
                timestamp=current_time,
                confidence=0.95,
                recommended_action="Schedule emergency maintenance and consider production slowdown"
            ))
        
        if warning_equipment:
            insights.append(Insight(
                id="eq_warning_001",
                title="Equipment Warning",
                description=f"{len(warning_equipment)} equipment units showing warning signs",
                severity="warning",
                category="Equipment",
                timestamp=current_time,
                confidence=0.80,
                recommended_action="Schedule preventive maintenance within 48 hours"
            ))
        
        # Analyze energy consumption
        energy_data = data.get("energy", {})
        consumption = energy_data.get("total_consumption", 1000)
        efficiency = energy_data.get("efficiency", 0.85)
        
        if consumption > 1100:
            insights.append(Insight(
                id="energy_high_001",
                title="High Energy Consumption",
                description=f"Energy consumption ({consumption:.0f} kWh) is above optimal levels",
                severity="warning",
                category="Energy",
                timestamp=current_time,
                confidence=0.85,
                recommended_action="Review process parameters and consider energy optimization measures"
            ))
        
        # Analyze production trends
        production_data = data.get("production", {})
        yield_percent = production_data.get("yield_percentage", 0.92)
        
        if yield_percent < 0.90:
            insights.append(Insight(
                id="prod_yield_001",
                title="Low Production Yield",
                description=f"Production yield ({yield_percent*100:.1f}%) is below target",
                severity="warning",
                category="Production",
                timestamp=current_time,
                confidence=0.90,
                recommended_action="Investigate process parameters and quality control measures"
            ))
        
        # Analyze safety metrics
        safety_data = data.get("safety", {})
        incident_count = safety_data.get("incident_count", 0)
        
        if incident_count > 0:
            insights.append(Insight(
                id="safety_incident_001",
                title="Safety Incident Reported",
                description=f"{incident_count} safety incident(s) reported today",
                severity="critical" if incident_count > 1 else "warning",
                category="Safety",
                timestamp=current_time,
                confidence=1.0,
                recommended_action="Review safety procedures and conduct additional training"
            ))
        
        return insights
    
    def generate_suggestions(self, data: Dict[str, Any]) -> List[CopilotSuggestion]:
        """Generate AI-powered suggestions for improvement"""
        suggestions = []
        
        # Energy optimization suggestion
        energy_data = data.get("energy", {})
        if energy_data.get("total_consumption", 1000) > 1000:
            suggestions.append(CopilotSuggestion(
                suggestion="Implement variable frequency drives for pump systems",
                reasoning="Current energy consumption is above optimal. VFDs can reduce energy usage by 15-20%",
                impact="high",
                implementation_effort="medium",
                expected_benefit="Reduce energy costs by $50,000 annually"
            ))
        
        # Production optimization
        production_data = data.get("production", {})
        if production_data.get("yield_percentage", 0.92) < 0.95:
            suggestions.append(CopilotSuggestion(
                suggestion="Optimize reaction temperature control",
                reasoning="Production yield is below target. Temperature optimization can improve yield by 3-5%",
                impact="medium",
                implementation_effort="easy",
                expected_benefit="Increase production value by $200,000 annually"
            ))
        
        # Maintenance optimization
        equipment_data = data.get("equipment", [])
        warning_count = sum(1 for eq in equipment_data if eq.get("status") == "warning")
        
        if warning_count > 2:
            suggestions.append(CopilotSuggestion(
                suggestion="Implement predictive maintenance scheduling",
                reasoning="Multiple equipment units showing warning signs. Predictive maintenance can prevent failures",
                impact="high",
                implementation_effort="hard",
                expected_benefit="Reduce unplanned downtime by 40%"
            ))
        
        return suggestions

# Global copilot instance
copilot = IndustrialCopilot()

@router.get("/dashboard/kpis", response_model=List[KPI])
async def get_dashboard_kpis():
    """Get current KPIs for the dashboard"""
    try:
        # Get latest data (in a real system, this would come from data sources)
        from app.services.data_generator import DataGenerator
        data_generator = DataGenerator()
        latest_data = await data_generator.get_latest_data()
        
        kpis = copilot.calculate_kpis(latest_data)
        return kpis
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error getting KPIs: {str(e)}")

@router.get("/dashboard/widgets", response_model=List[DashboardWidget])
async def get_dashboard_widgets():
    """Get dashboard widgets configuration"""
    try:
        widgets = [
            DashboardWidget(
                id="kpi_overview",
                title="Key Performance Indicators",
                type="kpi",
                data={"metrics": ["production_efficiency", "energy_consumption", "quality_score"]},
                refresh_interval=30
            ),
            DashboardWidget(
                id="production_chart",
                title="Production Trends",
                type="chart",
                data={"chart_type": "line", "time_range": "24h"},
                refresh_interval=60
            ),
            DashboardWidget(
                id="equipment_status",
                title="Equipment Status",
                type="table",
                data={"columns": ["equipment_id", "status", "anomaly_score"]},
                refresh_interval=15
            ),
            DashboardWidget(
                id="alerts_panel",
                title="Active Alerts",
                type="alert",
                data={"alert_types": ["critical", "warning"]},
                refresh_interval=10
            )
        ]
        
        return widgets
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error getting dashboard widgets: {str(e)}")

@router.get("/insights", response_model=List[Insight])
async def get_ai_insights():
    """Get AI-generated insights"""
    try:
        from app.services.data_generator import DataGenerator
        data_generator = DataGenerator()
        latest_data = await data_generator.get_latest_data()
        
        insights = copilot.generate_insights(latest_data)
        return insights
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error getting insights: {str(e)}")

@router.get("/suggestions", response_model=List[CopilotSuggestion])
async def get_ai_suggestions():
    """Get AI-powered improvement suggestions"""
    try:
        from app.services.data_generator import DataGenerator
        data_generator = DataGenerator()
        latest_data = await data_generator.get_latest_data()
        
        suggestions = copilot.generate_suggestions(latest_data)
        return suggestions
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error getting suggestions: {str(e)}")

@router.get("/analytics/trends")
async def get_analytics_trends(hours: int = 24):
    """Get analytics trends for the specified time period"""
    try:
        # Generate synthetic trend data
        trends = {}
        current_time = datetime.now()
        
        for i in range(hours):
            timestamp = current_time - timedelta(hours=i)
            
            # Simulate realistic trends
            production_trend = 92 + np.sin(2 * np.pi * i / 24) * 3 + np.random.normal(0, 1)
            energy_trend = 1000 + np.sin(2 * np.pi * i / 24) * 100 + np.random.normal(0, 20)
            quality_trend = 95 + np.random.normal(0, 1)
            
            trends[timestamp.isoformat()] = {
                "production_efficiency": max(0, min(100, production_trend)),
                "energy_consumption": max(0, energy_trend),
                "quality_score": max(0, min(100, quality_trend))
            }
        
        return {
            "time_range": f"{hours} hours",
            "trends": trends,
            "summary": {
                "avg_production_efficiency": 92.5,
                "avg_energy_consumption": 1000,
                "avg_quality_score": 95.2,
                "trend_direction": "stable"
            }
        }
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error getting analytics trends: {str(e)}")

@router.post("/insights/{insight_id}/acknowledge")
async def acknowledge_insight(insight_id: str):
    """Acknowledge an insight"""
    try:
        # In a real system, this would update the database
        return {
            "message": f"Insight {insight_id} acknowledged",
            "timestamp": datetime.now().isoformat()
        }
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error acknowledging insight: {str(e)}")

@router.post("/suggestions/{suggestion_id}/implement")
async def implement_suggestion(suggestion_id: str):
    """Mark a suggestion as implemented"""
    try:
        # In a real system, this would update the database and trigger workflows
        return {
            "message": f"Suggestion {suggestion_id} marked for implementation",
            "timestamp": datetime.now().isoformat(),
            "estimated_completion": (datetime.now() + timedelta(days=30)).isoformat()
        }
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error implementing suggestion: {str(e)}")

@router.get("/reports/daily")
async def get_daily_report():
    """Get daily production report"""
    try:
        from app.services.data_generator import DataGenerator
        data_generator = DataGenerator()
        latest_data = await data_generator.get_latest_data()
        
        kpis = copilot.calculate_kpis(latest_data)
        insights = copilot.generate_insights(latest_data)
        
        # Calculate summary metrics
        total_production = latest_data.get("production", {}).get("production_rate", 100) * 24
        energy_cost = latest_data.get("energy", {}).get("cost", 120)
        quality_rate = latest_data.get("production", {}).get("quality_score", 0.95)
        
        return {
            "report_date": datetime.now().isoformat(),
            "summary": {
                "total_production": total_production,
                "energy_cost": energy_cost,
                "quality_rate": quality_rate,
                "downtime_minutes": latest_data.get("production", {}).get("downtime_minutes", 15)
            },
            "kpis": kpis,
            "insights": insights,
            "recommendations": [
                "Monitor equipment vibration levels closely",
                "Schedule preventive maintenance for warning equipment",
                "Review energy consumption patterns"
            ]
        }
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error generating daily report: {str(e)}")

@router.get("/alerts/active")
async def get_active_alerts():
    """Get currently active alerts"""
    try:
        from app.services.data_generator import DataGenerator
        data_generator = DataGenerator()
        latest_data = await data_generator.get_latest_data()
        
        alerts = []
        
        # Check for various alert conditions
        equipment_data = latest_data.get("equipment", [])
        for equipment in equipment_data:
            if equipment.get("status") == "critical":
                alerts.append({
                    "id": f"alert_{equipment['equipment_id']}_critical",
                    "type": "equipment_critical",
                    "severity": "critical",
                    "message": f"{equipment['equipment_id']} requires immediate attention",
                    "timestamp": equipment["timestamp"],
                    "equipment_id": equipment["equipment_id"]
                })
        
        # Energy alerts
        energy_data = latest_data.get("energy", {})
        if energy_data.get("total_consumption", 1000) > 1200:
            alerts.append({
                "id": "alert_energy_high",
                "type": "energy_consumption",
                "severity": "warning",
                "message": "Energy consumption above normal levels",
                "timestamp": energy_data["timestamp"]
            })
        
        return alerts
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error getting active alerts: {str(e)}")
