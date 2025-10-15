# 📚 API Reference

## Industrial AI Training Project API Documentation

This document provides comprehensive API reference for all hackathon training modules.

---

## 🌐 Base URL
```
http://localhost:8000
```

---

## 🔧 1. Predictive Maintenance API

**Base Path:** `/api/predictive-maintenance`

### Get Equipment Status
```http
GET /equipment/status
```
**Response:**
```json
[
  {
    "equipment_id": "PUMP_001",
    "status": "warning",
    "anomaly_score": 0.65,
    "predicted_failure_time": "2025-01-15T10:30:00Z",
    "maintenance_recommendation": "Schedule maintenance within 1 week",
    "confidence": 0.85
  }
]
```

### Get Equipment by ID
```http
GET /equipment/{equipment_id}/status
```

### Get Maintenance Alerts
```http
GET /alerts
```

### Schedule Maintenance
```http
POST /equipment/{equipment_id}/maintenance
```

---

## 🤖 2. Knowledge Management Chatbot API

**Base Path:** `/api/chatbot`

### Chat with Bot
```http
POST /chat
Content-Type: application/json

{
  "message": "How do I maintain a pump?",
  "user_id": "user123"
}
```
**Response:**
```json
{
  "response": "Based on our technical documentation...",
  "confidence": 0.87,
  "sources": ["Equipment Maintenance Manual"],
  "related_topics": ["maintenance", "pump"],
  "timestamp": "2025-01-15T10:30:00Z"
}
```

### Search Documents
```http
POST /search
{
  "query": "pump maintenance",
  "max_results": 5
}
```

---

## 📊 3. Industrial Copilot API

**Base Path:** `/api/copilot`

### Get Dashboard KPIs
```http
GET /dashboard/kpis
```
**Response:**
```json
[
  {
    "name": "Production Efficiency",
    "value": 92.5,
    "unit": "%",
    "target": 95.0,
    "status": "good",
    "trend": "up",
    "change_percent": 2.1
  }
]
```

### Get AI Insights
```http
GET /insights
```

### Get AI Suggestions
```http
GET /suggestions
```

---

## ⚡ 4. Energy Optimization API

**Base Path:** `/api/energy`

### Get Energy Profile
```http
GET /profile
```
**Response:**
```json
{
  "timestamp": "2025-01-15T10:30:00Z",
  "total_consumption": 1000.5,
  "renewable_energy": 300.2,
  "grid_energy": 700.3,
  "efficiency": 0.85,
  "cost": 120.5,
  "carbon_footprint": 45.2
}
```

### Optimize Energy Consumption
```http
POST /optimize
```

### Get Energy Forecast
```http
GET /forecast/{hours}
```

---

## 🏭 5. Production Optimization API

**Base Path:** `/api/production`

### Get Process Parameters
```http
GET /parameters
```

### Optimize Yield
```http
POST /optimize
```

### Get Quality Metrics
```http
GET /quality-metrics
```

### Adjust Parameter
```http
POST /parameters/{parameter_id}/adjust
{
  "new_value": 170.5
}
```

---

## 🚨 6. Crisis Coach API

**Base Path:** `/api/crisis-coach`

### Get Active Emergencies
```http
GET /emergencies/active
```

### Get Emergency Guidance
```http
POST /emergencies/{emergency_type}/guidance
{
  "current_step": 0
}
```

### Get Emergency Procedures
```http
GET /procedures
```

### Get Safety Checklist
```http
GET /safety-checklist/{emergency_type}
```

---

## 🌐 7. Supply Chain API

**Base Path:** `/api/supply-chain`

### Get Supply Chain Nodes
```http
GET /nodes
```

### Optimize Route
```http
POST /optimize/route
{
  "from_node": "supplier_1",
  "to_node": "manufacturing_plant",
  "quantity": 500,
  "product_type": "raw_material"
}
```

### Simulate Scenario
```http
POST /simulate/{scenario_name}
{
  "constraints": {
    "max_cost": 100000,
    "max_time": 72
  }
}
```

---

## 🔧 8. Scaling Detection API

**Base Path:** `/api/scaling`

### Get Scaling Detections
```http
GET /detections
```

### Optimize Cleaning Schedule
```http
POST /cleaning/optimize/{equipment_id}
```

### Schedule Cleaning
```http
POST /cleaning/schedule/{equipment_id}
{
  "cleaning_type": "chemical",
  "scheduled_time": "2025-01-15T14:00:00Z"
}
```

---

## 🔌 WebSocket Endpoint

### Real-time Data Stream
```javascript
const ws = new WebSocket('ws://localhost:8000/ws');

ws.onmessage = function(event) {
  const data = JSON.parse(event.data);
  console.log('Real-time data:', data);
};
```

**Data Format:**
```json
{
  "timestamp": "2025-01-15T10:30:00Z",
  "equipment": [...],
  "energy": {...},
  "production": {...},
  "safety": {...},
  "summary": {
    "total_equipment": 10,
    "critical_equipment": 1,
    "warning_equipment": 2,
    "overall_status": "warning"
  }
}
```

---

## 🚀 Health Check

### System Status
```http
GET /api/health
```
**Response:**
```json
{
  "status": "healthy",
  "timestamp": "2025-01-15T10:30:00Z",
  "active_connections": 5,
  "simulation_running": true
}
```

---

## 📖 API Documentation

Interactive API documentation is available at:
- **Swagger UI:** http://localhost:8000/docs
- **ReDoc:** http://localhost:8000/redoc

---

## 🔑 Authentication

Currently, the API doesn't require authentication for development purposes. In production, implement:
- JWT tokens
- API keys
- OAuth 2.0

---

## 📝 Error Handling

### Standard Error Response
```json
{
  "detail": "Error message description",
  "status_code": 400
}
```

### Common HTTP Status Codes
- `200` - Success
- `400` - Bad Request
- `404` - Not Found
- `500` - Internal Server Error

---

## 🧪 Testing

### Using curl
```bash
# Get equipment status
curl -X GET "http://localhost:8000/api/predictive-maintenance/equipment/status"

# Chat with bot
curl -X POST "http://localhost:8000/api/chatbot/chat" \
  -H "Content-Type: application/json" \
  -d '{"message": "How do I maintain equipment?"}'

# Optimize energy
curl -X POST "http://localhost:8000/api/energy/optimize"
```

### Using Python requests
```python
import requests

# Get dashboard KPIs
response = requests.get('http://localhost:8000/api/copilot/dashboard/kpis')
data = response.json()

# Send chat message
response = requests.post('http://localhost:8000/api/chatbot/chat', 
                        json={'message': 'Hello'})
```

---

## 🔄 Rate Limiting

Current implementation doesn't enforce rate limits. In production, consider:
- 100 requests per minute per IP
- 1000 requests per hour per user
- Burst limits for critical endpoints

---

## 📊 Monitoring

Monitor API performance using:
- Response times
- Error rates
- Active connections
- Resource usage

---

## 🛠️ Development Tips

1. **Use the interactive docs** at `/docs` for testing
2. **Check WebSocket connection** for real-time data
3. **Monitor console logs** for debugging
4. **Use Postman** for API testing
5. **Implement proper error handling** in your frontend

---

**Happy coding! 🚀**
