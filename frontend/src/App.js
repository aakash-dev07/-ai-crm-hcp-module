import React, { useState } from 'react';
import { Provider } from 'react-redux';
import store from './redux/store';
import LogInteractionForm from './components/LogInteractionForm';
import ChatInterface from './components/ChatInterface';
import './App.css';

function App() {
  const [activeTab, setActiveTab] = useState('form');

  return (
    <Provider store={store}>
      <div className="App">
        <header className="app-header">
          <div className="header-content">
            <h1>🏥 AI-First CRM - HCP Module</h1>
            <p className="header-subtitle">Healthcare Professional Relationship Management</p>
          </div>
        </header>

        <div className="container">
          <div className="tab-navigation">
            <button
              className={`tab-btn ${activeTab === 'form' ? 'active' : ''}`}
              onClick={() => setActiveTab('form')}
            >
              📋 Structured Form
            </button>
            <button
              className={`tab-btn ${activeTab === 'chat' ? 'active' : ''}`}
              onClick={() => setActiveTab('chat')}
            >
              💬 Chat Interface
            </button>
          </div>

          <div className="content-area">
            {activeTab === 'form' && <LogInteractionForm />}
            {activeTab === 'chat' && <ChatInterface />}
          </div>

          <div className="tools-info">
            <h3>🛠️ Available LangGraph AI Tools</h3>
            <div className="tools-grid">
              <div className="tool-card">
                <div className="tool-icon">📝</div>
                <h4>Log Interaction</h4>
                <p>Captures interaction data with LLM-powered summarization and entity extraction</p>
              </div>
              <div className="tool-card">
                <div className="tool-icon">✏️</div>
                <h4>Edit Interaction</h4>
                <p>Modify logged interaction records with intelligent field updates</p>
              </div>
              <div className="tool-card">
                <div className="tool-icon">👤</div>
                <h4>Get HCP Profile</h4>
                <p>Retrieve complete HCP profile and interaction history</p>
              </div>
              <div className="tool-card">
                <div className="tool-icon">📅</div>
                <h4>Schedule Follow-up</h4>
                <p>Schedule and track follow-up actions for interactions</p>
              </div>
              <div className="tool-card">
                <div className="tool-icon">📊</div>
                <h4>Analyze Sentiment</h4>
                <p>AI-powered sentiment trend analysis with recommendations</p>
              </div>
            </div>
          </div>
        </div>

        <footer className="app-footer">
          <p>Powered by LangGraph AI Agent | Groq LLM (gemma2-9b-it) | FastAPI Backend</p>
        </footer>
      </div>
    </Provider>
  );
}

export default App;
