import React from 'react';
import { Card, Row, Col, Progress, Statistic } from 'antd';
import { ThunderboltOutlined } from '@ant-design/icons';

const EnergyOptimization: React.FC = () => {
  return (
    <div>
      <div className="industrial-header">
        <h1>⚡ Energy Optimization</h1>
        <p>AI-powered energy management and optimization</p>
      </div>
      
      <Row gutter={[16, 16]}>
        <Col xs={24} sm={12} md={6}>
          <Card>
            <Statistic
              title="Current Consumption"
              value={1000}
              suffix="kWh"
              prefix={<ThunderboltOutlined />}
              valueStyle={{ color: '#faad14' }}
            />
          </Card>
        </Col>
        <Col xs={24} sm={12} md={6}>
          <Card>
            <Statistic
              title="Renewable Energy"
              value={300}
              suffix="kWh"
              valueStyle={{ color: '#52c41a' }}
            />
          </Card>
        </Col>
      </Row>
      
      <Card title="Energy Mix Optimization" className="industrial-card">
        <div style={{ marginBottom: '1rem' }}>
          <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: '0.5rem' }}>
            <span>Solar Energy</span>
            <span>25%</span>
          </div>
          <Progress percent={25} strokeColor="#ffc53d" />
        </div>
        <div style={{ marginBottom: '1rem' }}>
          <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: '0.5rem' }}>
            <span>Wind Energy</span>
            <span>15%</span>
          </div>
          <Progress percent={15} strokeColor="#52c41a" />
        </div>
        <div>
          <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: '0.5rem' }}>
            <span>Grid Energy</span>
            <span>60%</span>
          </div>
          <Progress percent={60} strokeColor="#1890ff" />
        </div>
      </Card>
    </div>
  );
};

export default EnergyOptimization;
