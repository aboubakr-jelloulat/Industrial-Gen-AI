import React from 'react';
import { BrowserRouter as Router, Routes, Route, Navigate } from 'react-router-dom';
import { ConfigProvider, theme } from 'antd';
import { Layout } from 'antd';
import Sidebar from './components/Sidebar';
import Header from './components/Header';
import Dashboard from './pages/Dashboard';
import PredictiveMaintenance from './pages/PredictiveMaintenance';
import Chatbot from './pages/Chatbot';
import IndustrialCopilot from './pages/IndustrialCopilot';
import EnergyOptimization from './pages/EnergyOptimization';
import ProductionOptimization from './pages/ProductionOptimization';
import CrisisCoach from './pages/CrisisCoach';
import SupplyChain from './pages/SupplyChain';
import ScalingDetection from './pages/ScalingDetection';
import './App.css';

const { Content } = Layout;

const App: React.FC = () => {
  return (
    <ConfigProvider
      theme={{
        algorithm: theme.darkAlgorithm,
        token: {
          colorPrimary: '#1890ff',
          colorBgContainer: '#1f1f1f',
          colorBgElevated: '#262626',
        },
      }}
    >
      <Router>
        <Layout style={{ minHeight: '100vh' }}>
          <Sidebar />
          <Layout>
            <Header />
            <Content style={{ margin: '24px 16px', padding: 24, background: '#141414', borderRadius: 8 }}>
              <Routes>
                <Route path="/" element={<Navigate to="/dashboard" replace />} />
                <Route path="/dashboard" element={<Dashboard />} />
                <Route path="/predictive-maintenance" element={<PredictiveMaintenance />} />
                <Route path="/chatbot" element={<Chatbot />} />
                <Route path="/copilot" element={<IndustrialCopilot />} />
                <Route path="/energy-optimization" element={<EnergyOptimization />} />
                <Route path="/production-optimization" element={<ProductionOptimization />} />
                <Route path="/crisis-coach" element={<CrisisCoach />} />
                <Route path="/supply-chain" element={<SupplyChain />} />
                <Route path="/scaling-detection" element={<ScalingDetection />} />
              </Routes>
            </Content>
          </Layout>
        </Layout>
      </Router>
    </ConfigProvider>
  );
};

export default App;