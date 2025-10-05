import React, { useState, useEffect } from 'react';

const NodeConfigPanel = ({ node, onUpdateConfig, onDeleteNode, onClose }) => {
  const [config, setConfig] = useState(node.data.config || {});
  const [panelState, setPanelState] = useState('normal'); // 'minimized', 'normal', 'maximized'

  useEffect(() => {
    setConfig(node.data.config || {});
  }, [node]);

  const handleConfigChange = (key, value) => {
    const updatedConfig = { ...config, [key]: value };
    setConfig(updatedConfig);
    onUpdateConfig(node.id, updatedConfig);
  };

  const toggleMinimize = () => {
    setPanelState(panelState === 'minimized' ? 'normal' : 'minimized');
  };

  const toggleMaximize = () => {
    setPanelState(panelState === 'maximized' ? 'normal' : 'maximized');
  };

  const renderConfigFields = () => {
    switch (node.data.type) {
      case 'http_request':
        return (
          <>
            <div className="form-group">
              <label>URL</label>
              <input
                type="text"
                value={config.url || ''}
                onChange={(e) => handleConfigChange('url', e.target.value)}
              />
            </div>
            <div className="form-group">
              <label>Method</label>
              <select
                value={config.method || 'GET'}
                onChange={(e) => handleConfigChange('method', e.target.value)}
              >
                <option value="GET">GET</option>
                <option value="POST">POST</option>
                <option value="PUT">PUT</option>
                <option value="DELETE">DELETE</option>
              </select>
            </div>
          </>
        );
      
      case 'telegram_send':
        return (
          <>
            <div className="form-group">
              <label>Bot Token</label>
              <input
                type="password"
                value={config.bot_token || ''}
                onChange={(e) => handleConfigChange('bot_token', e.target.value)}
              />
            </div>
            <div className="form-group">
              <label>Chat ID</label>
              <input
                type="text"
                value={config.chat_id || ''}
                onChange={(e) => handleConfigChange('chat_id', e.target.value)}
              />
            </div>
            <div className="form-group">
              <label>Message</label>
              <textarea
                value={config.message || ''}
                onChange={(e) => handleConfigChange('message', e.target.value)}
              />
            </div>
          </>
        );
      
      case 'smtp_send':
        return (
          <>
            <div className="form-group">
              <label>SMTP Server</label>
              <input
                type="text"
                value={config.smtp_server || ''}
                onChange={(e) => handleConfigChange('smtp_server', e.target.value)}
              />
            </div>
            <div className="form-group">
              <label>Username</label>
              <input
                type="text"
                value={config.username || ''}
                onChange={(e) => handleConfigChange('username', e.target.value)}
              />
            </div>
            <div className="form-group">
              <label>Password</label>
              <input
                type="password"
                value={config.password || ''}
                onChange={(e) => handleConfigChange('password', e.target.value)}
              />
            </div>
            <div className="form-group">
              <label>To Email</label>
              <input
                type="email"
                value={config.to_email || ''}
                onChange={(e) => handleConfigChange('to_email', e.target.value)}
              />
            </div>
            <div className="form-group">
              <label>Subject</label>
              <input
                type="text"
                value={config.subject || ''}
                onChange={(e) => handleConfigChange('subject', e.target.value)}
              />
            </div>
            <div className="form-group">
              <label>Body</label>
              <textarea
                value={config.body || ''}
                onChange={(e) => handleConfigChange('body', e.target.value)}
              />
            </div>
          </>
        );
      
      case 'ai_chat':
        return (
          <>
            <div className="form-group">
              <label>Model</label>
              <select
                value={config.model || 'gpt-3.5-turbo'}
                onChange={(e) => handleConfigChange('model', e.target.value)}
              >
                <option value="gpt-3.5-turbo">GPT-3.5 Turbo</option>
                <option value="gpt-4">GPT-4</option>
                <option value="gemini-pro">Gemini Pro</option>
                <option value="claude-2">Claude 2</option>
              </select>
            </div>
            <div className="form-group">
              <label>API Key</label>
              <input
                type="password"
                value={config.api_key || ''}
                onChange={(e) => handleConfigChange('api_key', e.target.value)}
              />
            </div>
            <div className="form-group">
              <label>Prompt</label>
              <textarea
                value={config.prompt || ''}
                onChange={(e) => handleConfigChange('prompt', e.target.value)}
              />
            </div>
          </>
        );
      
      default:
        return (
          <div className="form-group">
            <label>Configuration (JSON)</label>
            <textarea
              value={JSON.stringify(config, null, 2)}
              onChange={(e) => {
                try {
                  const parsed = JSON.parse(e.target.value);
                  setConfig(parsed);
                  onUpdateConfig(node.id, parsed);
                } catch (err) {
                  // Invalid JSON, do nothing
                }
              }}
              rows={6}
            />
          </div>
        );
    }
  };

  const handleDelete = () => {
    if (window.confirm(`Are you sure you want to delete the ${node.data.label} node?`)) {
      onDeleteNode(node.id);
    }
  };

  // Render different panel states
  if (panelState === 'minimized') {
    return (
      <div className="node-config-panel minimized">
        <div className="panel-header">
          <h3>{node.data.label}</h3>
          <div>
            <button className="panel-btn" onClick={toggleMinimize}>□</button>
            <button className="close-btn" onClick={onClose}>×</button>
          </div>
        </div>
      </div>
    );
  }

  return (
    <div className={`node-config-panel ${panelState}`}>
      <div className="panel-header">
        <h3>{node.data.label} Configuration</h3>
        <div>
          <button className="panel-btn" onClick={toggleMinimize}>_</button>
          <button className="panel-btn" onClick={toggleMaximize}>
            {panelState === 'maximized' ? '❐' : '□'}
          </button>
          <button className="close-btn" onClick={handleDelete} style={{marginRight: '10px'}}>🗑️</button>
          <button className="close-btn" onClick={onClose}>×</button>
        </div>
      </div>
      <div className="panel-content">
        {renderConfigFields()}
      </div>
    </div>
  );
};

export default NodeConfigPanel;