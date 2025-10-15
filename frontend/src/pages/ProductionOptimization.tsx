import React from 'react';
import { Card, Row, Col, Statistic, Button } from 'antd';
import { LineChartOutlined } from '@ant-design/icons';

const ProductionOptimization: React.FC = () => {
  return (
    <div>
      <div className="industrial-header">
        <h1>📈 Production Optimization</h1>
        <p>AI-powered production yield optimization and process control</p>
      </div>
      
      <Row gutter={[16, 16]}>
        <Col xs={24} sm={12} md={6}>
          <Card>
            <Statistic
              title="Current Yield"
              value={92.5}
              suffix="%"
              prefix={<LineChartOutlined />}
              valueStyle={{ color: '#1890ff' }}
            />
          </Card>
        </Col>
        <Col xs={24} sm={12} md={6}>
          <Card>
            <Statistic
              title="Target Yield"
              value={95.0}
              suffix="%"
              valueStyle={{ color: '#52c41a' }}
            />
          </Card>
        </Col>
      </Row>
      
      <Card title="Process Parameters" className="industrial-card">
        <Row gutter={[16, 16]}>
          <Col xs={24} sm={12}>
            <div style={{ marginBottom: '1rem' }}>
              <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: '0.5rem' }}>
                <span>Reactor Temperature</span>
                <span>165°C → 170°C</span>
              </div>
              <Button type="primary" size="small">Optimize</Button>
            </div>
          </Col>
          <Col xs={24} sm={12}>
            <div style={{ marginBottom: '1rem' }}>
              <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: '0.5rem' }}>
                <span>Catalyst Concentration</span>
                <span>6.2% → 6.5%</span>
              </div>
              <Button type="primary" size="small">Optimize</Button>
            </div>
          </Col>
        </Row>
      </Card>
    </div>
  );
};

export default ProductionOptimization;
