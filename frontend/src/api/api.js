import axios from 'axios';

// Create an axios instance with default configuration
const apiClient = axios.create({
  baseURL: 'http://localhost:8000',
  timeout: 10000,
});

// Add a response interceptor to handle network errors
apiClient.interceptors.response.use(
  response => response,
  error => {
    if (!error.response) {
      // Network error
      console.error('Network error: Unable to connect to backend API');
      alert('Unable to connect to backend API. Please ensure the backend server is running.');
    }
    return Promise.reject(error);
  }
);

// Workflow API functions
export const workflowApi = {
  // Import a workflow
  importWorkflow: (workflowData) => {
    return apiClient.post('/workflows/import', { workflow: workflowData });
  },
  
  // Execute a workflow
  executeWorkflow: (workflowId, inputData = {}) => {
    return apiClient.post(`/workflows/execute/${workflowId}`, inputData);
  },
  
  // List all workflows
  listWorkflows: () => {
    return apiClient.get('/workflows/list');
  },
  
  // Get a specific workflow
  getWorkflow: (workflowId) => {
    return apiClient.get(`/workflows/${workflowId}`);
  },
  
  // Get workflow logs
  getWorkflowLogs: (workflowId) => {
    return apiClient.get(`/workflows/logs/${workflowId}`);
  }
};

// Plugin API functions
export const pluginApi = {
  // List all available plugins
  listPlugins: () => {
    return apiClient.get('/plugins/list');
  }
};

// AI API functions
export const aiApi = {
  // List available AI models
  listModels: () => {
    return apiClient.get('/ai/models');
  }
};

// Test backend connection
export const testBackendConnection = async () => {
  try {
    const response = await apiClient.get('/');
    return response.data;
  } catch (error) {
    throw error;
  }
};

export default apiClient;