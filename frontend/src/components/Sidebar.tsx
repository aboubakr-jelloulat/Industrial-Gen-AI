import React from 'react';
import { Layout, Menu } from 'antd';
import { 
  DashboardOutlined,
  ToolOutlined,
  RobotOutlined,
  ThunderboltOutlined,
  BarChartOutlined,
  SafetyOutlined,
  GlobalOutlined,
  LineChartOutlined,
  SettingOutlined
} from '@ant-design/icons';
import { useNavigate, useLocation } from 'react-router-dom';

const { Sider } = Layout;

const Sidebar: React.FC = () => {
  const navigate = useNavigate();
  const location = useLocation();

  const menuItems = [
    {
      key: '/dashboard',
      icon: <DashboardOutlined />,
      label: 'Dashboard',
      description: 'Overview & KPIs'
    },
    {
      key: '/predictive-maintenance',
      icon: <ToolOutlined />,
      label: 'Predictive Maintenance',
      description: 'Equipment Monitoring'
    },
    {
      key: '/chatbot',
      icon: <RobotOutlined />,
      label: 'Knowledge Bot',
      description: 'AI Assistant'
    },
    {
      key: '/copilot',
      icon: <BarChartOutlined />,
      label: 'Industrial Copilot',
      description: 'AI Insights'
    },
    {
      key: '/energy-optimization',
      icon: <ThunderboltOutlined />,
      label: 'Energy Optimization',
      description: 'Smart Grid'
    },
    {
      key: '/production-optimization',
      icon: <LineChartOutlined />,
      label: 'Production Optimization',
      description: 'Yield Improvement'
    },
    {
      key: '/crisis-coach',
      icon: <SafetyOutlined />,
      label: 'Crisis Coach',
      description: 'Emergency Response'
    },
    {
      key: '/supply-chain',
      icon: <GlobalOutlined />,
      label: 'Supply Chain',
      description: 'Logistics AI'
    },
    {
      key: '/scaling-detection',
      icon: <SettingOutlined />,
      label: 'Scaling Detection',
      description: 'Process Optimization'
    }
  ];

  const handleMenuClick = ({ key }: { key: string }) => {
    navigate(key);
  };

  return (
    <Sider 
      width={280} 
      style={{ 
        background: '#141414',
        borderRight: '1px solid #434343'
      }}
    >
      <div style={{ 
        padding: '1rem',
        borderBottom: '1px solid #434343',
        marginBottom: '1rem'
      }}>
        <h2 style={{ 
          color: '#1890ff',
          margin: 0,
          fontSize: '1.2rem',
          fontWeight: 'bold'
        }}>
          🚀 Industrial AI Training
        </h2>
        <p style={{ 
          color: '#8c8c8c',
          margin: '0.5rem 0 0 0',
          fontSize: '0.8rem'
        }}>
          Hackathon Preparation
        </p>
      </div>
      
      <Menu
        mode="inline"
        selectedKeys={[location.pathname]}
        style={{ 
          background: '#141414',
          border: 'none'
        }}
        onClick={handleMenuClick}
      >
        {menuItems.map((item) => (
          <Menu.Item 
            key={item.key}
            style={{
              margin: '0.25rem 0',
              borderRadius: '6px',
              height: 'auto',
              lineHeight: 'normal',
              padding: '0.75rem 1rem'
            }}
          >
            <div style={{ display: 'flex', alignItems: 'center' }}>
              <span style={{ 
                marginRight: '0.75rem',
                fontSize: '1.2rem',
                color: location.pathname === item.key ? '#1890ff' : '#8c8c8c'
              }}>
                {item.icon}
              </span>
              <div>
                <div style={{ 
                  color: location.pathname === item.key ? '#1890ff' : '#d9d9d9',
                  fontWeight: location.pathname === item.key ? 'bold' : 'normal'
                }}>
                  {item.label}
                </div>
                <div style={{ 
                  fontSize: '0.75rem',
                  color: '#8c8c8c',
                  marginTop: '0.25rem'
                }}>
                  {item.description}
                </div>
              </div>
            </div>
          </Menu.Item>
        ))}
      </Menu>
      
      <div style={{ 
        position: 'absolute',
        bottom: '1rem',
        left: '1rem',
        right: '1rem',
        padding: '1rem',
        background: '#1f1f1f',
        border: '1px solid #434343',
        borderRadius: '8px'
      }}>
        <div style={{ 
          color: '#8c8c8c',
          fontSize: '0.8rem',
          textAlign: 'center'
        }}>
          <div style={{ marginBottom: '0.5rem' }}>
            🏆 Hackathon: Industrial & Gen AI
          </div>
          <div>
            1337 Campus - UM6P Rabat
          </div>
          <div style={{ marginTop: '0.5rem', color: '#1890ff' }}>
            October 27-30, 2025
          </div>
        </div>
      </div>
    </Sider>
  );
};

export default Sidebar;
