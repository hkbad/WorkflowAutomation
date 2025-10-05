import React from 'react';
import WorkflowEditor from './pages/WorkflowEditor';
import WorkflowList from './pages/WorkflowList';
import { BrowserRouter as Router, Routes, Route, Link } from 'react-router-dom';
import './styles/App.css';

function App() {
  return (
    <Router>
      <div className="app">
        <nav className="navbar">
          <div className="nav-brand">
            <Link to="/">AI Workflow Automation</Link>
          </div>
          <ul className="nav-links">
            <li><Link to="/">Workflows</Link></li>
            <li><Link to="/editor">Editor</Link></li>
          </ul>
        </nav>
        
        <div className="main-content">
          <Routes>
            <Route path="/" element={<WorkflowList />} />
            <Route path="/editor" element={<WorkflowEditor />} />
            <Route path="/editor/:id" element={<WorkflowEditor />} />
          </Routes>
        </div>
      </div>
    </Router>
  );
}

export default App;