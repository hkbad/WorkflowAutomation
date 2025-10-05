import React, { useState, useEffect } from 'react';
import { workflowApi } from '../api/api';
import { Link } from 'react-router-dom';

const WorkflowList = () => {
  const [workflows, setWorkflows] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  // Set the component to take full height
  useEffect(() => {
    const element = document.querySelector('.workflow-list');
    if (element) {
      element.style.height = '100%';
    }
  }, []);

  useEffect(() => {
    fetchWorkflows();
  }, []);

  const fetchWorkflows = async () => {
    try {
      setLoading(true);
      const response = await workflowApi.listWorkflows();
      setWorkflows(response.data);
      setError(null);
    } catch (err) {
      setError('Failed to fetch workflows');
      console.error('Error fetching workflows:', err);
    } finally {
      setLoading(false);
    }
  };

  if (loading) {
    return <div className="workflow-list">Loading workflows...</div>;
  }

  if (error) {
    return <div className="workflow-list error">{error}</div>;
  }

  return (
    <div className="workflow-list">
      <div className="header">
        <h1>Workflows</h1>
        <Link to="/editor" className="btn btn-primary">Create New Workflow</Link>
      </div>
      
      {workflows.length === 0 ? (
        <div className="empty-state">
          <p>No workflows found. Create your first workflow!</p>
          <Link to="/editor" className="btn btn-secondary">Create Workflow</Link>
        </div>
      ) : (
        <div className="workflow-grid">
          {workflows.map((workflow) => (
            <div key={workflow.id} className="workflow-card">
              <h3>{workflow.name}</h3>
              <div className="workflow-actions">
                <Link to={`/editor/${workflow.id}`} className="btn btn-secondary">Edit</Link>
                <button className="btn btn-primary">Execute</button>
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  );
};

export default WorkflowList;