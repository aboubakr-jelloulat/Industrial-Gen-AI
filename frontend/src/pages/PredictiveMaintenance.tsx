import React, { useState, useEffect } from 'react';
import { Card, Table, Tag, Progress, Button, Space, Alert, Statistic, Row, Col } from 'antd';
import { WarningOutlined, CheckCircleOutlined } from '@ant-design/icons';
import axios from 'axios';

interface EquipmentStatus {
  equipment_id: string;
  status: string;
  anomaly_score: number;
  predicted_failure_time?: string;
  maintenance_recommendation: string;
  confidence: number;
}

const PredictiveMaintenance: React.FC = () => {
  const [equipmentStatus, setEquipmentStatus] = useState<EquipmentStatus[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchEquipmentStatus();
  }, []);

  const fetchEquipmentStatus = async () => {
    try {
      // Mock data for demonstration
      const mockData: EquipmentStatus[] = [
        {
          equipment_id: 'PUMP_001',
          status: 'warning',
          anomaly_score: 0.65,
          predicted_failure_time: new Date(Date.now() + 72 * 60 * 60 * 1000).toISOString(),
          maintenance_recommendation: 'Schedule maintenance within 1 week. Check for wear and lubrication issues.',
          confidence: 0.85
        },
        {
          equipment_id: 'COMPRESSOR_001',
          status: 'critical',
          anomaly_score: 0.82,
          predicted_failure_time: new Date(Date.now() + 24 * 60 * 60 * 1000).toISOString(),
          maintenance_recommendation: 'URGENT: Immediate maintenance required. Equipment may fail within 24-48 hours.',
          confidence: 0.92
        },
        {
          equipment_id: 'HEAT_EXCHANGER_001',
          status: 'normal',
          anomaly_score: 0.25,
          maintenance_recommendation: 'Equipment operating normally. Continue regular monitoring.',
          confidence: 0.88
        }
      ];
      setEquipmentStatus(mockData);
    } catch (error) {
      console.error('Error fetching equipment status:', error);
    } finally {
      setLoading(false);
    }
  };

  const getStatusColor = (status: string) => {
    switch (status) {
      case 'critical': return 'red';
      case 'warning': return 'orange';
      case 'normal': return 'green';
      default: return 'blue';
    }
  };

  const columns = [
    {
      title: 'Equipment ID',
      dataIndex: 'equipment_id',
      key: 'equipment_id',
    },
    {
      title: 'Status',
      dataIndex: 'status',
      key: 'status',
      render: (status: string) => (
        <Tag color={getStatusColor(status)} style={{ textTransform: 'uppercase' }}>
          {status}
        </Tag>
      ),
    },
    {
      title: 'Anomaly Score',
      dataIndex: 'anomaly_score',
      key: 'anomaly_score',
      render: (score: number) => (
        <Progress
          percent={score * 100}
          size="small"
          strokeColor={score > 0.7 ? '#ff4d4f' : score > 0.4 ? '#faad14' : '#52c41a'}
        />
      ),
    },
    {
      title: 'Confidence',
      dataIndex: 'confidence',
      key: 'confidence',
      render: (confidence: number) => `${(confidence * 100).toFixed(1)}%`,
    },
    {
      title: 'Actions',
      key: 'actions',
      render: (record: EquipmentStatus) => (
        <Space>
          <Button type="primary" size="small">
            Schedule Maintenance
          </Button>
          <Button size="small">
            View Details
          </Button>
        </Space>
      ),
    },
  ];

  const criticalCount = equipmentStatus.filter(eq => eq.status === 'critical').length;
  const warningCount = equipmentStatus.filter(eq => eq.status === 'warning').length;

  return (
    <div>
      <div className="industrial-header">
        <h1>🔧 Predictive Maintenance</h1>
        <p>AI-powered equipment monitoring and failure prediction</p>
      </div>

      {criticalCount > 0 && (
        <Alert
          message={`${criticalCount} equipment units require immediate attention`}
          type="error"
          showIcon
          style={{ marginBottom: '1rem' }}
        />
      )}

      <Row gutter={[16, 16]} style={{ marginBottom: '2rem' }}>
        <Col xs={24} sm={8}>
          <Card>
            <Statistic
              title="Critical Equipment"
              value={criticalCount}
              prefix={<WarningOutlined />}
              valueStyle={{ color: '#ff4d4f' }}
            />
          </Card>
        </Col>
        <Col xs={24} sm={8}>
          <Card>
            <Statistic
              title="Warning Equipment"
              value={warningCount}
              prefix={<WarningOutlined />}
              valueStyle={{ color: '#faad14' }}
            />
          </Card>
        </Col>
        <Col xs={24} sm={8}>
          <Card>
            <Statistic
              title="Normal Equipment"
              value={equipmentStatus.length - criticalCount - warningCount}
              prefix={<CheckCircleOutlined />}
              valueStyle={{ color: '#52c41a' }}
            />
          </Card>
        </Col>
      </Row>

      <Card title="Equipment Status Overview" className="industrial-card">
        <Table
          columns={columns}
          dataSource={equipmentStatus}
          loading={loading}
          rowKey="equipment_id"
          expandable={{
            expandedRowRender: (record) => (
              <div style={{ margin: 0 }}>
                <p><strong>Maintenance Recommendation:</strong> {record.maintenance_recommendation}</p>
                {record.predicted_failure_time && (
                  <p><strong>Predicted Failure Time:</strong> {new Date(record.predicted_failure_time).toLocaleString()}</p>
                )}
              </div>
            ),
          }}
        />
      </Card>
    </div>
  );
};

export default PredictiveMaintenance;
