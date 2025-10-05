import React from 'react';

const NodeSidebar = ({ availableNodes, onAddNode }) => {
  const nodeCategories = {
    'Core': ['http_request', 'logger', 'delay'],
    'Communication': ['telegram_send', 'smtp_send', 'whatsapp_send', 'slack_notifier'],
    'AI': ['ai_chat', 'ai_decision', 'ai_generator']
  };

  const onDragStart = (event, nodeType) => {
    event.dataTransfer.setData('application/reactflow', nodeType);
    event.dataTransfer.effectAllowed = 'move';
  };

  return (
    <div className="node-sidebar">
      <h3>Nodes</h3>
      
      {Object.entries(nodeCategories).map(([category, nodes]) => (
        <div key={category} className="node-category">
          <h4>{category}</h4>
          <ul className="node-list">
            {nodes.map((nodeType) => (
              <li 
                key={nodeType} 
                className="node-item"
                draggable
                onDragStart={(event) => onDragStart(event, nodeType)}
              >
                {nodeType.replace('_', ' ')}
              </li>
            ))}
          </ul>
        </div>
      ))}
      
      <div className="node-category">
        <h4>Custom Plugins</h4>
        <ul className="node-list">
          {availableNodes
            .filter(nodeType => !Object.values(nodeCategories).flat().includes(nodeType))
            .map((nodeType) => (
              <li 
                key={nodeType} 
                className="node-item"
                draggable
                onDragStart={(event) => onDragStart(event, nodeType)}
              >
                {nodeType.replace('_', ' ')}
              </li>
            ))}
        </ul>
      </div>
    </div>
  );
};

export default NodeSidebar;