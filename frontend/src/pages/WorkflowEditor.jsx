import React, { useState, useEffect, useCallback, useRef } from 'react';
import { useParams } from 'react-router-dom';
import ReactFlow, {
  MiniMap,
  Controls,
  Background,
  useNodesState,
  useEdgesState,
  addEdge,
  MarkerType
} from 'reactflow';
import 'reactflow/dist/style.css';
import NodeSidebar from '../components/NodeSidebar';
import NodeConfigPanel from '../components/NodeConfigPanel';
import ExecutionLogs from '../components/ExecutionLogs';
import { workflowApi, pluginApi, testBackendConnection } from '../api/api';
import '../styles/WorkflowEditor.css';

const nodeTypes = {};

const WorkflowEditor = () => {
  const { id } = useParams();
  const [nodes, setNodes, onNodesChange] = useNodesState([]);
  const [edges, setEdges, onEdgesChange] = useNodesState([]);
  const [availableNodes, setAvailableNodes] = useState([]);
  const [selectedNode, setSelectedNode] = useState(null);
  const [workflowName, setWorkflowName] = useState('Untitled Workflow');
  const [executionLogs, setExecutionLogs] = useState([]);
  const [isExecuting, setIsExecuting] = useState(false);
  const reactFlowWrapper = useRef(null);
  const [reactFlowInstance, setReactFlowInstance] = useState(null);

  // Test backend connection and fetch available node types
  useEffect(() => {
    const initializeEditor = async () => {
      try {
        // Test backend connection
        await testBackendConnection();
        console.log('Backend connection successful');
      } catch (error) {
        console.error('Backend connection failed:', error);
        alert('Unable to connect to backend API. Please ensure the backend server is running.');
      }
      
      // Fetch available node types
      fetchAvailableNodes();
      
      // If an ID is provided, load the existing workflow
      if (id) {
        loadWorkflow(id);
      }
    };
    
    initializeEditor();
  }, [id]); // Added id as dependency

  const loadWorkflow = async (workflowId) => {
    try {
      const response = await workflowApi.getWorkflow(workflowId);
      const workflow = response.data;
      
      // Set workflow name
      setWorkflowName(workflow.name);
      
      // Convert workflow nodes to React Flow nodes
      const flowNodes = workflow.nodes.map(node => ({
        id: node.id,
        type: 'default',
        position: node.position || { x: Math.random() * 500, y: Math.random() * 500 },
        data: {
          label: node.type,
          type: node.type,
          config: node.config || {}
        }
      }));
      
      // Convert workflow edges to React Flow edges
      const flowEdges = workflow.edges.map(edge => ({
        id: edge.id,
        source: edge.source,
        target: edge.target,
        markerEnd: { type: MarkerType.ArrowClosed }
      }));
      
      // Update state with loaded workflow data
      setNodes(flowNodes);
      setEdges(flowEdges);
      
      console.log('Workflow loaded successfully');
    } catch (err) {
      console.error('Error loading workflow:', err);
      alert('Failed to load workflow. Creating a new workflow instead.');
    }
  };

  const fetchAvailableNodes = async () => {
    try {
      const response = await pluginApi.listPlugins();
      setAvailableNodes(response.data.plugins);
    } catch (err) {
      console.error('Error fetching plugins:', err);
    }
  };

  const onConnect = useCallback(
    (params) => setEdges((eds) => addEdge({
      ...params,
      markerEnd: { type: MarkerType.ArrowClosed },
    }, eds)),
    [setEdges]
  );

  const addNode = (nodeType, position = { x: Math.random() * 500, y: Math.random() * 500 }) => {
    const newNode = {
      id: `${nodeType}-${Date.now()}`,
      type: 'default',
      position: position,
      data: { 
        label: nodeType,
        type: nodeType,
        config: {}
      },
    };
    setNodes((nds) => nds.concat(newNode));
  };

  const onNodeClick = (event, node) => {
    setSelectedNode(node);
  };

  const onNodeContextMenu = (event, node) => {
    event.preventDefault();
    if (window.confirm(`Are you sure you want to delete the ${node.data.label} node?`)) {
      deleteNode(node.id);
    }
  };

  const deleteNode = (nodeId) => {
    // Remove the node
    setNodes((nds) => nds.filter((node) => node.id !== nodeId));
    // Remove any edges connected to this node
    setEdges((eds) => eds.filter((edge) => edge.source !== nodeId && edge.target !== nodeId));
    // Clear selection if the deleted node was selected
    if (selectedNode && selectedNode.id === nodeId) {
      setSelectedNode(null);
    }
  };

  const updateNodeConfig = (nodeId, config) => {
    setNodes((nds) =>
      nds.map((node) => {
        if (node.id === nodeId) {
          return {
            ...node,
            data: {
              ...node.data,
              config: { ...node.data.config, ...config }
            }
          };
        }
        return node;
      })
    );
    
    // Update selected node if it's the one being updated
    if (selectedNode && selectedNode.id === nodeId) {
      setSelectedNode({
        ...selectedNode,
        data: {
          ...selectedNode.data,
          config: { ...selectedNode.data.config, ...config }
        }
      });
    }
  };

  const onDragOver = useCallback((event) => {
    event.preventDefault();
    event.dataTransfer.dropEffect = 'move';
  }, []);

  const onDrop = useCallback(
    (event) => {
      event.preventDefault();

      const type = event.dataTransfer.getData('application/reactflow');

      // Check if the dropped element is valid
      if (typeof type === 'undefined' || !type) {
        return;
      }

      // Get the position where the node was dropped
      const position = reactFlowInstance.project({
        x: event.clientX,
        y: event.clientY - 40, // Adjust for header height
      });
      
      addNode(type, position);
    },
    [reactFlowInstance]
  );

  const saveWorkflow = async () => {
    try {
      const workflowData = {
        // Include the workflow ID if we're editing an existing workflow
        ...(id && { id: id }),
        name: workflowName,
        nodes: nodes.map(node => ({
          id: node.id,
          type: node.data.type,
          config: node.data.config,
          position: node.position
        })),
        edges: edges.map(edge => ({
          id: edge.id,
          source: edge.source,
          target: edge.target
        }))
      };

      const response = await workflowApi.importWorkflow(workflowData);
      alert(`Workflow saved with ID: ${response.data.workflow_id}`);
    } catch (err) {
      console.error('Error saving workflow:', err);
      let errorMessage = 'Failed to save workflow';
      if (err.response && err.response.data && err.response.data.detail) {
        errorMessage += `: ${err.response.data.detail}`;
      } else if (err.message) {
        errorMessage += `: ${err.message}`;
      }
      alert(errorMessage);
    }
  };

  const executeWorkflow = async () => {
    // In a real implementation, you would get the workflow ID after saving
    // For now, we'll just simulate execution
    setIsExecuting(true);
    
    // Simulate API call
    setTimeout(() => {
      setExecutionLogs([
        { id: 1, node: 'http_request_1', status: 'success', timestamp: new Date().toISOString() },
        { id: 2, node: 'telegram_send_1', status: 'success', timestamp: new Date().toISOString() }
      ]);
      setIsExecuting(false);
    }, 1500);
  };

  const exportWorkflow = () => {
    const workflowData = {
      name: workflowName,
      nodes: nodes.map(node => ({
        id: node.id,
        type: node.data.type,
        config: node.data.config,
        position: node.position
      })),
      edges: edges.map(edge => ({
        id: edge.id,
        source: edge.source,
        target: edge.target
      }))
    };
    
    const dataStr = JSON.stringify(workflowData, null, 2);
    const dataUri = 'data:application/json;charset=utf-8,'+ encodeURIComponent(dataStr);
    
    const exportFileDefaultName = `${workflowName.replace(/\s+/g, '_')}.json`;
    
    const linkElement = document.createElement('a');
    linkElement.setAttribute('href', dataUri);
    linkElement.setAttribute('download', exportFileDefaultName);
    linkElement.click();
  };

  return (
    <div className="workflow-editor">
      <div className="editor-header">
        <input
          type="text"
          value={workflowName}
          onChange={(e) => setWorkflowName(e.target.value)}
          className="workflow-name-input"
        />
        <div className="editor-actions">
          <button className="btn btn-secondary" onClick={saveWorkflow}>Save</button>
          <button className="btn btn-primary" onClick={executeWorkflow} disabled={isExecuting}>
            {isExecuting ? 'Executing...' : 'Run'}
          </button>
          <button className="btn btn-secondary" onClick={exportWorkflow}>Export JSON</button>
        </div>
      </div>
      
      <div className="editor-container" ref={reactFlowWrapper}>
        <NodeSidebar 
          availableNodes={availableNodes} 
          onAddNode={addNode} 
        />
        
        <div className="canvas-container">
          <ReactFlow
            nodes={nodes}
            edges={edges}
            onNodesChange={onNodesChange}
            onEdgesChange={onEdgesChange}
            onConnect={onConnect}
            onNodeClick={onNodeClick}
            onNodeContextMenu={onNodeContextMenu}
            onInit={setReactFlowInstance}
            onDrop={onDrop}
            onDragOver={onDragOver}
            fitView
            style={{ width: '100%', height: '100%', position: 'absolute', top: 0, left: 0 }}
          >
            <Controls />
            <MiniMap 
              nodeColor={(node) => {
                return '#3498db'; // Blue color for nodes
              }}
              maskColor="rgba(255, 255, 255, 0.7)" // Semi-transparent white mask
              zoomable
              pannable
            />
            <Background variant="dots" gap={12} size={1} />
          </ReactFlow>
        </div>
        
        {selectedNode && (
          <NodeConfigPanel
            node={selectedNode}
            onUpdateConfig={updateNodeConfig}
            onDeleteNode={deleteNode}
            onClose={() => setSelectedNode(null)}
          />
        )}
      </div>
      
      <ExecutionLogs logs={executionLogs} />
    </div>
  );
};

export default WorkflowEditor;