import React, { useState, useEffect } from 'react';
import { Layout, Typography, Badge, Button, Tooltip } from 'antd';
import { 
  BellOutlined, 
  WifiOutlined, 
  WifiOutlined as WifiOffOutlined,
  SettingOutlined,
  QuestionCircleOutlined
} from '@ant-design/icons';
import { useWebSocket } from '../hooks/useWebSocket';

const { Header: AntHeader } = Layout;
const { Text, Title } = Typography;

const Header: React.FC = () => {
  const [currentTime, setCurrentTime] = useState(new Date());
  const [isConnected, setIsConnected] = useState(false);
  const [alertCount, setAlertCount] = useState(0);
  
  const { lastMessage, connectionStatus } = useWebSocket('ws://localhost:8000/ws');

  useEffect(() => {
    const timer = setInterval(() => {
      setCurrentTime(new Date());
    }, 1000);

    return () => clearInterval(timer);
  }, []);

  useEffect(() => {
    setIsConnected(connectionStatus === 'Open');
    
    // Simulate alert count based on data
    if (lastMessage) {
      const data = JSON.parse(lastMessage);
      const criticalEquipment = data.summary?.critical_equipment || 0;
      const warningEquipment = data.summary?.warning_equipment || 0;
      setAlertCount(criticalEquipment + warningEquipment);
    }
  }, [connectionStatus, lastMessage]);

  const formatTime = (date: Date) => {
    return date.toLocaleTimeString('en-US', {
      hour12: false,
      hour: '2-digit',
      minute: '2-digit',
      second: '2-digit'
    });
  };

  const formatDate = (date: Date) => {
    return date.toLocaleDateString('en-US', {
      year: 'numeric',
      month: 'short',
      day: 'numeric'
    });
  };

  return (
    <AntHeader style={{ 
      background: '#1f1f1f',
      borderBottom: '1px solid #434343',
      padding: '0 24px',
      display: 'flex',
      alignItems: 'center',
      justifyContent: 'space-between'
    }}>
      <div style={{ display: 'flex', alignItems: 'center' }}>
        <Title level={4} style={{ 
          color: '#d9d9d9',
          margin: 0,
          marginRight: '2rem'
        }}>
          Industrial AI Training Platform
        </Title>
        
        <div style={{ display: 'flex', alignItems: 'center', gap: '1rem' }}>
          <Tooltip title="System Status">
            <div style={{ display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
              {isConnected ? (
                <WifiOutlined style={{ color: '#52c41a' }} />
              ) : (
                <WifiOffOutlined style={{ color: '#ff4d4f' }} />
              )}
              <Text style={{ 
                color: isConnected ? '#52c41a' : '#ff4d4f',
                fontSize: '0.9rem'
              }}>
                {isConnected ? 'Connected' : 'Disconnected'}
              </Text>
            </div>
          </Tooltip>
        </div>
      </div>

      <div style={{ display: 'flex', alignItems: 'center', gap: '1.5rem' }}>
        {/* Time Display */}
        <div style={{ textAlign: 'right' }}>
          <div style={{ 
            color: '#d9d9d9',
            fontSize: '1.1rem',
            fontWeight: 'bold',
            fontFamily: 'monospace'
          }}>
            {formatTime(currentTime)}
          </div>
          <div style={{ 
            color: '#8c8c8c',
            fontSize: '0.9rem'
          }}>
            {formatDate(currentTime)}
          </div>
        </div>

        {/* Alerts */}
        <Badge count={alertCount} size="small">
          <Button 
            type="text" 
            icon={<BellOutlined />}
            style={{ 
              color: '#d9d9d9',
              fontSize: '1.2rem'
            }}
          />
        </Badge>

        {/* Settings */}
        <Button 
          type="text" 
          icon={<SettingOutlined />}
          style={{ 
            color: '#d9d9d9',
            fontSize: '1.2rem'
          }}
        />

        {/* Help */}
        <Button 
          type="text" 
          icon={<QuestionCircleOutlined />}
          style={{ 
            color: '#d9d9d9',
            fontSize: '1.2rem'
          }}
        />
      </div>
    </AntHeader>
  );
};

export default Header;
