

import React, { useState, useRef, useEffect } from 'react';
import { useDispatch, useSelector } from 'react-redux';
import { sendChatMessage, addUserMessage, clearChat } from '../redux/chatSlice';
import './ChatInterface.css';

const ChatInterface = () => {
  const dispatch = useDispatch();
  const { messages, loading } = useSelector(state => state.chat);
  const [input, setInput] = useState('');
  const messagesEndRef = useRef(null);
  const chatContainerRef = useRef(null);

  const scrollToBottom = () => {
    if (chatContainerRef.current) {
      chatContainerRef.current.scrollTo({
        top: chatContainerRef.current.scrollHeight,
        behavior: 'smooth'
      });
    }
  };

  useEffect(() => {
    scrollToBottom();
  }, [messages, loading]);

  const handleSubmit = async (e) => {
    if (e) e.preventDefault();
    if (!input.trim()) return;

    dispatch(addUserMessage(input));
    const currentInput = input;
    setInput('');
    
    try {
      await dispatch(sendChatMessage(currentInput)).unwrap();
    } catch (error) {
      console.error('Chat error:', error);
    }
  };

  const handleClear = () => {
    dispatch(clearChat());
  };

  const suggestedPrompts = [
    "Log interaction with Dr. Smith about Product X",
    "Get profile of Dr. Johnson",
    "Analyze sentiment trends for Dr. Williams",
    "Schedule follow-up for interaction #123",
    "Edit interaction #456 to add new outcomes",
  ];

  return (
    <div className="chat-interface">
      <div className="chat-header">
        <h2>🤖 AI Assistant</h2>
        <p className="chat-subtitle">Log interactions via chat</p>
        <button onClick={handleClear} className="clear-btn">Clear Chat</button>
      </div>

      <div className="chat-messages" ref={chatContainerRef}>
        {messages.length === 0 && (
          <div className="welcome-message">
            <h3>Welcome! How can I help you today?</h3>
            <p>Try these suggestions:</p>
            <div className="suggested-prompts">
              {suggestedPrompts.map((prompt, idx) => (
                <button
                  key={idx}
                  className="prompt-btn"
                  onClick={() => setInput(prompt)}
                >
                  {prompt}
                </button>
              ))}
            </div>
          </div>
        )}

        {messages.map((msg, idx) => (
          <div key={idx} className={`message ${msg.type}`}>
            <div className="message-avatar">
              {msg.type === 'user' ? '👤' : '🤖'}
            </div>
            <div className="message-content">
              <div className="message-text">{msg.content}</div>
              <div className="message-time">
                {new Date(msg.timestamp).toLocaleTimeString()}
              </div>
            </div>
          </div>
        ))}

        {loading && (
          <div className="message assistant">
            <div className="message-avatar">🤖</div>
            <div className="message-content">
              <div className="typing-indicator">
                <span></span>
                <span></span>
                <span></span>
              </div>
            </div>
          </div>
        )}

        <div ref={messagesEndRef} style={{ float: "left", clear: "both" }} />
      </div>

      <form onSubmit={handleSubmit} className="chat-input-form">
        <input
          type="text"
          value={input}
          onChange={(e) => setInput(e.target.value)}
          placeholder="Describe interaction... (e.g., 'Met Dr. Smith...')"
          disabled={loading}
          className="chat-input"
        />
        <button type="submit" disabled={loading || !input.trim()} className="send-btn">
          ➤ Log
        </button>
      </form>

      <div className="chat-footer">
        <p className="info-text">
          💡 Tip: The AI can log interactions, edit records, get HCP profiles, schedule follow-ups, and analyze sentiment trends.
        </p>
      </div>
    </div>
  );
};

export default ChatInterface;