import React from 'react';

interface ChatMessageProps {
  message: string;
  isUser: boolean;
  timestamp: Date;
  sources?: Array<{
    content: string;
    page: number;
  }>;
}

const ChatMessage: React.FC<ChatMessageProps> = ({ message, isUser, timestamp, sources }) => {
  const formatTime = (date: Date) => {
    return date.toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });
  };

  return (
    <div className={`chat-message ${isUser ? 'user-message' : 'bot-message'}`}>
      <div className="message-content">
        <div className="message-avatar">
          {isUser ? '👤' : '🤖'}
        </div>
        <div className="message-body">
          <div className="message-text">{message}</div>
          {sources && sources.length > 0 && (
            <div className="message-sources">
              <p className="sources-title">Sources:</p>
              {sources.map((source, index) => (
                <div key={index} className="source-item">
                  <p className="source-content">{source.content}</p>
                  <p className="source-page">Page {source.page}</p>
                </div>
              ))}
            </div>
          )}
          <div className="message-time">{formatTime(timestamp)}</div>
        </div>
      </div>
    </div>
  );
};

export default ChatMessage;
