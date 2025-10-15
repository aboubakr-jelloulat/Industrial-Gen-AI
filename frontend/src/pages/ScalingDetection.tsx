import React from 'react';
import { Card, Row, Col, Statistic, Progress, Button } from 'antd';
import { SettingOutlined } from '@ant-design/icons';

const ScalingDetection: React.FC = () => {
  return (
    <div>
      <div className="industrial-header">
        <h1>🔧 Scaling Detection & Process Optimization</h1>
        <p>AI-powered fouling prediction and cleaning cycle optimization</p>
      </div>
      
      <Row gutter={[16, 16]} style={{ marginBottom: '2rem' }}>
        <Col xs={24} sm={8}>
          <Card>
            <Statistic
              title="Equipment Monitored"
              value={8}
              prefix={<SettingOutlined />}
              valueStyle={{ color: '#1890ff' }}
            />
          </Card>
        </Col>
        <Col xs={24} sm={8}>
          <Card>
            <Statistic
              title="Scaling Detected"
              value={2}
              valueStyle={{ color: '#faad14' }}
            />
          </Card>
        </Col>
        <Col xs={24} sm={8}>
          <Card>
            <Statistic
              title="Cleaning Efficiency"
              value={92}
              suffix="%"
              valueStyle={{ color: '#52c41a' }}
            />
          </Card>
        </Col>
      </Row>
      
      <Row gutter={[16, 16]}>
        <Col xs={24} lg={12}>
          <Card title="Equipment Scaling Status" className="industrial-card">
            <div style={{ marginBottom: '1rem' }}>
              <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: '0.5rem' }}>
                <span>HEAT_EXCHANGER_001</span>
                <span>15%</span>
              </div>
              <Progress percent={15} strokeColor="#52c41a" />
            </div>
            <div style={{ marginBottom: '1rem' }}>
              <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: '0.5rem' }}>
                <span>PUMP_001</span>
                <span>25%</span>
              </div>
              <Progress percent={25} strokeColor="#faad14" />
            </div>
            <div>
              <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: '0.5rem' }}>
                <span>FILTER_001</span>
                <span>35%</span>
              </div>
              <Progress percent={35} strokeColor="#ff4d4f" />
            </div>
          </Card>
        </Col>
        <Col xs={24} lg={12}>
          <Card title="Cleaning Optimization" className="industrial-card">
            <div style={{ marginBottom: '1rem' }}>
              <h4>Recommended Actions:</h4>
              <ul>
                <li>Schedule chemical cleaning for FILTER_001</li>
                <li>Monitor PUMP_001 scaling progression</li>
                <li>Optimize process parameters to reduce scaling rate</li>
              </ul>
            </div>
            <Button type="primary" block>
              Schedule Cleaning Optimization
            </Button>
          </Card>
        </Col>
      </Row>
    </div>
  );
};

export default ScalingDetection;
