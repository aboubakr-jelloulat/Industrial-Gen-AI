import React from 'react';
import { Card, Row, Col, Statistic, Table, Tag } from 'antd';
import { GlobalOutlined } from '@ant-design/icons';

const SupplyChain: React.FC = () => {
  const columns = [
    {
      title: 'Node',
      dataIndex: 'node',
      key: 'node',
    },
    {
      title: 'Type',
      dataIndex: 'type',
      key: 'type',
      render: (type: string) => <Tag color="blue">{type}</Tag>,
    },
    {
      title: 'Capacity',
      dataIndex: 'capacity',
      key: 'capacity',
    },
    {
      title: 'Current Load',
      dataIndex: 'load',
      key: 'load',
    },
  ];

  const data = [
    {
      key: '1',
      node: 'Supplier A',
      type: 'Supplier',
      capacity: '1000',
      load: '750',
    },
    {
      key: '2',
      node: 'Manufacturing Plant',
      type: 'Manufacturing',
      capacity: '2000',
      load: '1500',
    },
    {
      key: '3',
      node: 'Distribution Center',
      type: 'Warehouse',
      capacity: '500',
      load: '300',
    },
  ];

  return (
    <div>
      <div className="industrial-header">
        <h1>🌐 Supply Chain Optimization</h1>
        <p>AI-powered supply chain synchronization and logistics optimization</p>
      </div>
      
      <Row gutter={[16, 16]} style={{ marginBottom: '2rem' }}>
        <Col xs={24} sm={8}>
          <Card>
            <Statistic
              title="Total Nodes"
              value={6}
              prefix={<GlobalOutlined />}
              valueStyle={{ color: '#1890ff' }}
            />
          </Card>
        </Col>
        <Col xs={24} sm={8}>
          <Card>
            <Statistic
              title="Active Flows"
              value={12}
              valueStyle={{ color: '#52c41a' }}
            />
          </Card>
        </Col>
        <Col xs={24} sm={8}>
          <Card>
            <Statistic
              title="Optimization Score"
              value={87}
              suffix="%"
              valueStyle={{ color: '#faad14' }}
            />
          </Card>
        </Col>
      </Row>
      
      <Card title="Supply Chain Nodes" className="industrial-card">
        <Table columns={columns} dataSource={data} pagination={false} />
      </Card>
    </div>
  );
};

export default SupplyChain;
