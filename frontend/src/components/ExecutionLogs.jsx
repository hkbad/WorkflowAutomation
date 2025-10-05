import React from 'react';

const ExecutionLogs = ({ logs }) => {
  return (
    <div className="execution-logs">
      <h3>Execution Logs</h3>
      {logs.length === 0 ? (
        <p className="no-logs">No execution logs yet. Run a workflow to see logs here.</p>
      ) : (
        <div className="logs-container">
          {logs.map((log) => (
            <div key={log.id} className={`log-entry log-${log.status}`}>
              <span className="log-timestamp">{new Date(log.timestamp).toLocaleTimeString()}</span>
              <span className="log-node">{log.node}</span>
              <span className={`log-status log-status-${log.status}`}>{log.status}</span>
            </div>
          ))}
        </div>
      )}
    </div>
  );
};

export default ExecutionLogs;