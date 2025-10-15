import React from 'react';
import { Card, Row, Col, Alert, Button, List } from 'antd';
import { SafetyOutlined } from '@ant-design/icons';

const CrisisCoach: React.FC = () => {
  return (
    <div>
      <div className="industrial-header">
        <h1>🚨 Crisis Coach - HSE AI Assistant</h1>
        <p>Emergency guidance and safety procedures for industrial operations</p>
      </div>
      
      <Alert
        message="No Active Emergencies"
        description="All systems are operating normally. Safety protocols are active."
        type="success"
        showIcon
        style={{ marginBottom: '2rem' }}
      />
      
      <Row gutter={[16, 16]}>
        <Col xs={24} lg={12}>
          <Card title="Emergency Procedures" className="industrial-card">
            <List
              dataSource={[
                'Chemical Spill Response',
                'Fire Emergency Response',
                'Gas Leak Response',
                'Equipment Failure Response'
              ]}
              renderItem={(item) => (
                <List.Item>
                  <Button type="text" icon={<SafetyOutlined />}>
                    {item}
                  </Button>
                </List.Item>
              )}
            />
          </Card>
        </Col>
        <Col xs={24} lg={12}>
          <Card title="Safety Metrics" className="industrial-card">
            <Row gutter={[16, 16]}>
              <Col span={12}>
                <div style={{ textAlign: 'center' }}>
                  <div style={{ fontSize: '2rem', color: '#52c41a', fontWeight: 'bold' }}>0</div>
                  <div>Active Incidents</div>
                </div>
              </Col>
              <Col span={12}>
                <div style={{ textAlign: 'center' }}>
                  <div style={{ fontSize: '2rem', color: '#1890ff', fontWeight: 'bold' }}>98%</div>
                  <div>Safety Score</div>
                </div>
              </Col>
            </Row>
          </Card>
        </Col>
      </Row>
    </div>
  );
};

export default CrisisCoach;
