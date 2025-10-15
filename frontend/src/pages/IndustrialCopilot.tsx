import React from 'react';
import { Card, Row, Col, Statistic, Alert } from 'antd';
import { BarChartOutlined } from '@ant-design/icons';

const IndustrialCopilot: React.FC = () => {
  return (
    <div>
      <div className="industrial-header">
        <h1>📊 Industrial Copilot</h1>
        <p>AI-powered insights and recommendations for industrial operations</p>
      </div>
      
      <Row gutter={[16, 16]}>
        <Col xs={24} sm={12} md={6}>
          <Card>
            <Statistic
              title="AI Insights Generated"
              value={42}
              prefix={<BarChartOutlined />}
              valueStyle={{ color: '#1890ff' }}
            />
          </Card>
        </Col>
        <Col xs={24} sm={12} md={6}>
          <Card>
            <Statistic
              title="Optimization Suggestions"
              value={8}
              valueStyle={{ color: '#52c41a' }}
            />
          </Card>
        </Col>
      </Row>
      
      <Card title="AI Recommendations" className="industrial-card">
        <Alert
          message="Energy Optimization Opportunity"
          description="Implement variable frequency drives for pump systems to reduce energy usage by 15-20%"
          type="info"
          showIcon
          style={{ marginBottom: '1rem' }}
        />
        <Alert
          message="Production Yield Improvement"
          description="Optimize reaction temperature control to improve yield by 3-5%"
          type="success"
          showIcon
        />
      </Card>
    </div>
  );
};

export default IndustrialCopilot;
