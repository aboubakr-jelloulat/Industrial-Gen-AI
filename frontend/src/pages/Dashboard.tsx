import React, { useState, useEffect } from 'react';
import { Row, Col, Card, Statistic, Progress, Alert, Table, Tag } from 'antd';
import { 
  ThunderboltOutlined, 
  ToolOutlined, 
  SafetyOutlined, 
  BarChartOutlined
} from '@ant-design/icons';
import { Line, Bar } from 'react-chartjs-2';
import {
  Chart as ChartJS,
  CategoryScale,
  LinearScale,
  PointElement,
  LineElement,
  BarElement,
  Title,
  Tooltip,
  Legend,
} from 'chart.js';
import { useWebSocket } from '../hooks/useWebSocket';
import axios from 'axios';

ChartJS.register(
  CategoryScale,
  LinearScale,
  PointElement,
  LineElement,
  BarElement,
  Title,
  Tooltip,
  Legend
);

interface DashboardData {
  summary: {
    total_equipment: number;
    critical_equipment: number;
    warning_equipment: number;
    avg_efficiency: number;
    overall_status: string;
  };
  equipment: Array<{
    equipment_id: string;
    status: string;
    efficiency: number;
    anomaly_score: number;
  }>;
  energy: {
    total_consumption: number;
    efficiency: number;
    cost: number;
  };
  production: {
    production_rate: number;
    quality_score: number;
    yield_percentage: number;
  };
  safety: {
    incident_count: number;
    safety_score: number;
  };
}

const Dashboard: React.FC = () => {
  const [dashboardData, setDashboardData] = useState<DashboardData | null>(null);
  const [loading, setLoading] = useState(true);
  const { lastMessage } = useWebSocket('ws://localhost:8000/ws');

  useEffect(() => {
    fetchDashboardData();
  }, []);

  useEffect(() => {
    if (lastMessage) {
      try {
        const data = JSON.parse(lastMessage);
        setDashboardData(data);
      } catch (error) {
        console.error('Error parsing WebSocket message:', error);
      }
    }
  }, [lastMessage]);

  const fetchDashboardData = async () => {
    try {
      const response = await axios.get('http://localhost:8000/api/copilot/dashboard/kpis');
      // Simulate dashboard data structure
      const mockData: DashboardData = {
        summary: {
          total_equipment: 10,
          critical_equipment: 1,
          warning_equipment: 2,
          avg_efficiency: 0.85,
          overall_status: 'warning'
        },
        equipment: [],
        energy: {
          total_consumption: 1000,
          efficiency: 0.85,
          cost: 120
        },
        production: {
          production_rate: 100,
          quality_score: 0.95,
          yield_percentage: 0.92
        },
        safety: {
          incident_count: 0,
          safety_score: 0.98
        }
      };
      setDashboardData(mockData);
    } catch (error) {
      console.error('Error fetching dashboard data:', error);
    } finally {
      setLoading(false);
    }
  };

  const getStatusColor = (status: string) => {
    switch (status) {
      case 'critical': return '#ff4d4f';
      case 'warning': return '#faad14';
      case 'normal': return '#52c41a';
      default: return '#1890ff';
    }
  };

  const getStatusTag = (status: string) => {
    const color = getStatusColor(status);
    return <Tag color={color} style={{ textTransform: 'uppercase' }}>{status}</Tag>;
  };

  const equipmentColumns = [
    {
      title: 'Equipment ID',
      dataIndex: 'equipment_id',
      key: 'equipment_id',
    },
    {
      title: 'Status',
      dataIndex: 'status',
      key: 'status',
      render: (status: string) => getStatusTag(status),
    },
    {
      title: 'Efficiency',
      dataIndex: 'efficiency',
      key: 'efficiency',
      render: (efficiency: number) => (
        <Progress 
          percent={efficiency * 100} 
          size="small" 
          strokeColor={efficiency > 0.8 ? '#52c41a' : efficiency > 0.6 ? '#faad14' : '#ff4d4f'}
        />
      ),
    },
    {
      title: 'Anomaly Score',
      dataIndex: 'anomaly_score',
      key: 'anomaly_score',
      render: (score: number) => (
        <span style={{ 
          color: score > 0.7 ? '#ff4d4f' : score > 0.4 ? '#faad14' : '#52c41a' 
        }}>
          {(score * 100).toFixed(1)}%
        </span>
      ),
    },
  ];

  const chartData = {
    labels: ['00:00', '04:00', '08:00', '12:00', '16:00', '20:00'],
    datasets: [
      {
        label: 'Energy Consumption (kWh)',
        data: [800, 900, 1100, 1200, 1000, 850],
        borderColor: '#1890ff',
        backgroundColor: 'rgba(24, 144, 255, 0.1)',
        tension: 0.4,
      },
      {
        label: 'Production Rate (%)',
        data: [85, 90, 95, 92, 88, 85],
        borderColor: '#52c41a',
        backgroundColor: 'rgba(82, 196, 26, 0.1)',
        tension: 0.4,
      },
    ],
  };

  const chartOptions = {
    responsive: true,
    plugins: {
      legend: {
        position: 'top' as const,
        labels: {
          color: '#d9d9d9',
        },
      },
    },
    scales: {
      x: {
        ticks: {
          color: '#8c8c8c',
        },
        grid: {
          color: '#434343',
        },
      },
      y: {
        ticks: {
          color: '#8c8c8c',
        },
        grid: {
          color: '#434343',
        },
      },
    },
  };

  if (loading) {
    return <div className="loading-spinner">Loading dashboard...</div>;
  }

  return (
    <div>
      <div className="industrial-header">
        <h1>🏭 Industrial AI Dashboard</h1>
        <p>Real-time monitoring and insights for industrial operations</p>
      </div>

      {dashboardData?.summary.overall_status === 'critical' && (
        <Alert
          message="Critical Alert"
          description="Multiple equipment units require immediate attention"
          type="error"
          showIcon
          style={{ marginBottom: '1rem' }}
        />
      )}

      <Row gutter={[16, 16]} style={{ marginBottom: '2rem' }}>
        <Col xs={24} sm={12} md={6}>
          <Card className="kpi-card">
            <Statistic
              title="Total Equipment"
              value={dashboardData?.summary.total_equipment || 0}
              prefix={<ToolOutlined />}
              valueStyle={{ color: '#1890ff' }}
            />
          </Card>
        </Col>
        <Col xs={24} sm={12} md={6}>
          <Card className="kpi-card">
            <Statistic
              title="Energy Efficiency"
              value={dashboardData?.energy.efficiency || 0}
              suffix="%"
              prefix={<ThunderboltOutlined />}
              valueStyle={{ color: '#52c41a' }}
              precision={1}
            />
          </Card>
        </Col>
        <Col xs={24} sm={12} md={6}>
          <Card className="kpi-card">
            <Statistic
              title="Production Yield"
              value={dashboardData?.production.yield_percentage || 0}
              suffix="%"
              prefix={<BarChartOutlined />}
              valueStyle={{ color: '#52c41a' }}
              precision={1}
            />
          </Card>
        </Col>
        <Col xs={24} sm={12} md={6}>
          <Card className="kpi-card">
            <Statistic
              title="Safety Score"
              value={dashboardData?.safety.safety_score || 0}
              suffix="%"
              prefix={<SafetyOutlined />}
              valueStyle={{ color: '#52c41a' }}
              precision={1}
            />
          </Card>
        </Col>
      </Row>

      <Row gutter={[16, 16]} style={{ marginBottom: '2rem' }}>
        <Col xs={24} lg={12}>
          <Card title="📊 Performance Trends" className="chart-container">
            <Line data={chartData} options={chartOptions} />
          </Card>
        </Col>
        <Col xs={24} lg={12}>
          <Card title="⚡ Energy Consumption" className="chart-container">
            <Bar data={{
              labels: ['Solar', 'Wind', 'Grid', 'Battery'],
              datasets: [{
                label: 'Energy Sources (kWh)',
                data: [200, 150, 500, 50],
                backgroundColor: ['#ffc53d', '#52c41a', '#1890ff', '#722ed1'],
              }],
            }} options={chartOptions} />
          </Card>
        </Col>
      </Row>

      <Row gutter={[16, 16]}>
        <Col xs={24} lg={16}>
          <Card title="🔧 Equipment Status" className="industrial-card">
            <Table
              columns={equipmentColumns}
              dataSource={dashboardData?.equipment || []}
              pagination={false}
              size="small"
              rowKey="equipment_id"
            />
          </Card>
        </Col>
        <Col xs={24} lg={8}>
          <Card title="📈 Key Metrics" className="industrial-card">
            <div style={{ marginBottom: '1rem' }}>
              <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: '0.5rem' }}>
                <span>Critical Equipment</span>
                <span className="status-critical">{dashboardData?.summary.critical_equipment || 0}</span>
              </div>
              <Progress 
                percent={(dashboardData?.summary.critical_equipment || 0) * 10} 
                strokeColor="#ff4d4f"
                showInfo={false}
              />
            </div>
            
            <div style={{ marginBottom: '1rem' }}>
              <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: '0.5rem' }}>
                <span>Warning Equipment</span>
                <span className="status-warning">{dashboardData?.summary.warning_equipment || 0}</span>
              </div>
              <Progress 
                percent={(dashboardData?.summary.warning_equipment || 0) * 10} 
                strokeColor="#faad14"
                showInfo={false}
              />
            </div>
            
            <div style={{ marginBottom: '1rem' }}>
              <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: '0.5rem' }}>
                <span>Energy Cost (Today)</span>
                <span className="status-normal">${dashboardData?.energy.cost || 0}</span>
              </div>
            </div>
            
            <div>
              <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: '0.5rem' }}>
                <span>Quality Score</span>
                <span className="status-good">{(dashboardData?.production.quality_score || 0) * 100}%</span>
              </div>
              <Progress 
                percent={(dashboardData?.production.quality_score || 0) * 100} 
                strokeColor="#52c41a"
                showInfo={false}
              />
            </div>
          </Card>
        </Col>
      </Row>
    </div>
  );
};

export default Dashboard;
