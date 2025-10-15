import React, { useState } from 'react';
import { Card, Input, Button, List, Avatar, Space, Row, Col } from 'antd';
import { RobotOutlined, UserOutlined, SendOutlined } from '@ant-design/icons';

const { TextArea } = Input;

interface ChatMessage {
  id: string;
  message: string;
  isUser: boolean;
  timestamp: string;
  confidence?: number;
  sources?: string[];
}

const Chatbot: React.FC = () => {
  const [messages, setMessages] = useState<ChatMessage[]>([
    {
      id: '1',
      message: 'Hello! I\'m your Industrial AI Assistant. I can help you with equipment maintenance, safety procedures, process optimization, and more. How can I assist you today?',
      isUser: false,
      timestamp: new Date().toISOString(),
    }
  ]);
  const [inputMessage, setInputMessage] = useState('');
  const [loading, setLoading] = useState(false);

  const sendMessage = async () => {
    if (!inputMessage.trim()) return;

    const userMessage: ChatMessage = {
      id: Date.now().toString(),
      message: inputMessage,
      isUser: true,
      timestamp: new Date().toISOString(),
    };

    setMessages(prev => [...prev, userMessage]);
    setInputMessage('');
    setLoading(true);

    try {
      // Mock response for demonstration
      const mockResponse = {
        response: `Based on your question about "${inputMessage}", here's what I found in our technical documentation: Equipment maintenance should be performed regularly according to the manufacturer's specifications. For optimal performance, ensure proper lubrication, monitor vibration levels, and follow safety protocols.`,
        confidence: 0.87,
        sources: ['Equipment Maintenance Manual', 'Safety Procedures Guide'],
        related_topics: ['maintenance', 'safety', 'equipment']
      };

      const botMessage: ChatMessage = {
        id: (Date.now() + 1).toString(),
        message: mockResponse.response,
        isUser: false,
        timestamp: new Date().toISOString(),
        confidence: mockResponse.confidence,
        sources: mockResponse.sources,
      };

      setMessages(prev => [...prev, botMessage]);
    } catch (error) {
      console.error('Error sending message:', error);
      const errorMessage: ChatMessage = {
        id: (Date.now() + 1).toString(),
        message: 'Sorry, I encountered an error. Please try again.',
        isUser: false,
        timestamp: new Date().toISOString(),
      };
      setMessages(prev => [...prev, errorMessage]);
    } finally {
      setLoading(false);
    }
  };

  const handleKeyPress = (e: React.KeyboardEvent) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault();
      sendMessage();
    }
  };

  return (
    <div>
      <div className="industrial-header">
        <h1>🤖 Knowledge Management Chatbot</h1>
        <p>AI assistant for technical documentation and industrial knowledge</p>
      </div>

      <Row gutter={[16, 16]}>
        <Col xs={24} lg={16}>
          <Card 
            title="Chat with AI Assistant" 
            className="industrial-card"
            style={{ height: '600px', display: 'flex', flexDirection: 'column' }}
          >
            <div style={{ 
              flex: 1, 
              overflowY: 'auto', 
              marginBottom: '1rem',
              padding: '1rem',
              background: '#1f1f1f',
              borderRadius: '8px'
            }}>
              <List
                dataSource={messages}
                renderItem={(message) => (
                  <List.Item style={{ border: 'none', padding: '0.5rem 0' }}>
                    <div style={{ 
                      display: 'flex', 
                      flexDirection: 'column',
                      width: '100%'
                    }}>
                      <div style={{ 
                        display: 'flex', 
                        alignItems: 'flex-start',
                        justifyContent: message.isUser ? 'flex-end' : 'flex-start',
                        marginBottom: '0.5rem'
                      }}>
                        <Avatar 
                          icon={message.isUser ? <UserOutlined /> : <RobotOutlined />}
                          style={{ 
                            backgroundColor: message.isUser ? '#1890ff' : '#52c41a',
                            margin: message.isUser ? '0 0 0 0.5rem' : '0 0.5rem 0 0'
                          }}
                        />
                        <div className={`chat-message ${message.isUser ? 'chat-user' : 'chat-bot'}`}>
                          <div>{message.message}</div>
                          {!message.isUser && message.confidence && (
                            <div style={{ 
                              fontSize: '0.8rem', 
                              opacity: 0.7, 
                              marginTop: '0.5rem' 
                            }}>
                              Confidence: {(message.confidence * 100).toFixed(1)}%
                            </div>
                          )}
                        </div>
                      </div>
                      <div style={{ 
                        fontSize: '0.7rem', 
                        opacity: 0.6,
                        textAlign: message.isUser ? 'right' : 'left',
                        marginLeft: message.isUser ? '0' : '2.5rem',
                        marginRight: message.isUser ? '2.5rem' : '0'
                      }}>
                        {new Date(message.timestamp).toLocaleTimeString()}
                      </div>
                    </div>
                  </List.Item>
                )}
              />
            </div>
            
            <div style={{ display: 'flex', gap: '0.5rem' }}>
              <TextArea
                value={inputMessage}
                onChange={(e) => setInputMessage(e.target.value)}
                onKeyPress={handleKeyPress}
                placeholder="Ask me about equipment maintenance, safety procedures, or process optimization..."
                autoSize={{ minRows: 2, maxRows: 4 }}
                style={{ flex: 1 }}
              />
              <Button 
                type="primary" 
                icon={<SendOutlined />}
                onClick={sendMessage}
                loading={loading}
                disabled={!inputMessage.trim()}
              >
                Send
              </Button>
            </div>
          </Card>
        </Col>
        
        <Col xs={24} lg={8}>
          <Card title="📚 Knowledge Base" className="industrial-card">
            <div style={{ marginBottom: '1rem' }}>
              <h4>Available Topics:</h4>
              <Space wrap>
                <Button size="small" type="dashed">Equipment Maintenance</Button>
                <Button size="small" type="dashed">Safety Procedures</Button>
                <Button size="small" type="dashed">Process Optimization</Button>
                <Button size="small" type="dashed">Energy Efficiency</Button>
                <Button size="small" type="dashed">Quality Control</Button>
                <Button size="small" type="dashed">Emergency Response</Button>
              </Space>
            </div>
            
            <div style={{ marginBottom: '1rem' }}>
              <h4>Sample Questions:</h4>
              <ul style={{ paddingLeft: '1.5rem' }}>
                <li>How do I maintain a pump?</li>
                <li>What are the safety procedures for chemical spills?</li>
                <li>How can I optimize energy consumption?</li>
                <li>What is the optimal temperature for the reactor?</li>
              </ul>
            </div>
            
            <div>
              <h4>📊 Usage Statistics:</h4>
              <div style={{ display: 'flex', justifyContent: 'space-between' }}>
                <span>Total Conversations:</span>
                <span>247</span>
              </div>
              <div style={{ display: 'flex', justifyContent: 'space-between' }}>
                <span>Average Confidence:</span>
                <span>87.3%</span>
              </div>
              <div style={{ display: 'flex', justifyContent: 'space-between' }}>
                <span>Response Rate:</span>
                <span>95%</span>
              </div>
            </div>
          </Card>
        </Col>
      </Row>
    </div>
  );
};

export default Chatbot;
