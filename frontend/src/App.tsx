import React, { useState, useEffect, useRef } from 'react';
import axios from 'axios';
import FileUpload from './components/FileUpload';
import ChatMessage from './components/ChatMessage';
import ChatInput from './components/ChatInput';
import './App.css';

interface Message {
  id: string;
  text: string;
  isUser: boolean;
  timestamp: Date;
  sources?: Array<{
    content: string;
    page: number;
  }>;
}

function App() {
  const [messages, setMessages] = useState<Message[]>([]);
  const [documentUploaded, setDocumentUploaded] = useState(false);
  const [documentName, setDocumentName] = useState<string>('');
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string>('');
  const messagesEndRef = useRef<HTMLDivElement>(null);

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  };

  useEffect(() => {
    scrollToBottom();
  }, [messages]);

  const checkServerStatus = async () => {
    try {
      const response = await axios.get('http://localhost:8000/health');
      setDocumentUploaded((response.data as any).document_loaded);
    } catch (error) {
      console.error('Server not available');
    }
  };

  useEffect(() => {
    checkServerStatus();
  }, []);

  const handleUploadSuccess = (filename: string) => {
    setDocumentUploaded(true);
    setDocumentName(filename);
    setError('');
    setMessages([]);
  };

  const handleUploadError = (errorMessage: string) => {
    setError(errorMessage);
  };

  const handleSendMessage = async (message: string) => {
    const userMessage: Message = {
      id: Date.now().toString(),
      text: message,
      isUser: true,
      timestamp: new Date(),
    };

    setMessages(prev => [...prev, userMessage]);
    setLoading(true);
    setError('');

    try {
      const response = await axios.post('http://localhost:8000/chat', {
        question: message,
      });

      const botMessage: Message = {
        id: (Date.now() + 1).toString(),
        text: (response.data as any).answer,
        isUser: false,
        timestamp: new Date(),
        sources: (response.data as any).source_documents,
      };

      setMessages(prev => [...prev, botMessage]);
    } catch (error: any) {
      const errorMessage: Message = {
        id: (Date.now() + 1).toString(),
        text: 'Sorry, I encountered an error while processing your question. Please try again.',
        isUser: false,
        timestamp: new Date(),
      };
      setMessages(prev => [...prev, errorMessage]);
      setError(error.response?.data?.detail || 'Failed to get response');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="App">
      <div className="app-container">
        <header className="app-header">
          <h1>📚 AI Document Chatbot</h1>
          {documentName && (
            <div className="document-info">
              <span className="document-name">📄 {documentName}</span>
            </div>
          )}
        </header>

        {!documentUploaded ? (
          <div className="upload-section">
            <div className="upload-container">
              <h2>Upload a PDF Document</h2>
              <p>Upload a PDF file to start chatting with your document using AI</p>
              <FileUpload
                onUploadSuccess={handleUploadSuccess}
                onUploadError={handleUploadError}
              />
              {error && <div className="error-message">{error}</div>}
            </div>
          </div>
        ) : (
          <div className="chat-section">
            <div className="chat-container">
              <div className="messages-container">
                {messages.length === 0 ? (
                  <div className="welcome-message">
                    <h3>👋 Welcome!</h3>
                    <p>Ask any questions about your document, and I'll help you find the answers.</p>
                  </div>
                ) : (
                  messages.map((message) => (
                    <ChatMessage
                      key={message.id}
                      message={message.text}
                      isUser={message.isUser}
                      timestamp={message.timestamp}
                      sources={message.sources}
                    />
                  ))
                )}
                {loading && (
                  <div className="chat-message bot-message">
                    <div className="message-content">
                      <div className="message-avatar">🤖</div>
                      <div className="message-body">
                        <div className="typing-indicator">
                          <span></span>
                          <span></span>
                          <span></span>
                        </div>
                      </div>
                    </div>
                  </div>
                )}
                <div ref={messagesEndRef} />
              </div>
              <ChatInput onSendMessage={handleSendMessage} disabled={loading} />
              {error && <div className="error-message chat-error">{error}</div>}
            </div>
          </div>
        )}
      </div>
    </div>
  );
}

export default App;
