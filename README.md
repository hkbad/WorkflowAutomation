# AI Workflow Automation Platform

A full-stack workflow automation platform similar to n8n, built with FastAPI (Python), React, PostgreSQL, and Docker.

## Features

- Visual workflow builder with drag-and-drop interface
- JSON-based workflow import/export
- Modular plugin architecture
- AI agent nodes (Chat, Decision, Generator)
- REST API for workflow management
- Dockerized deployment

## Tech Stack

- **Backend**: FastAPI (Python)
- **Frontend**: React + React Flow
- **Database**: PostgreSQL
- **Queue**: Celery + Redis (optional)
- **Deployment**: Docker Compose

## Project Structure

```
.
├── backend/
│   ├── main.py
│   ├── models/
│   ├── routes/
│   ├── engine/
│   └── plugins/
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   ├── pages/
│   │   └── api/
│   └── App.jsx
└── docker-compose.yml
```

## Getting Started

### Prerequisites

- Docker and Docker Compose
- Node.js (for local development)
- Python 3.8+ (for local development)

### Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd ai-workflow-automation
```

2. Start the services using Docker Compose:
```bash
docker-compose up -d
```

3. Access the application:
- Frontend: http://localhost:3000
- Backend API: http://localhost:8000

### Local Development

#### Backend

1. Navigate to the backend directory:
```bash
cd backend
```

2. Create a virtual environment and install dependencies:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

3. Run the FastAPI server:
```bash
uvicorn main:app --reload
```

#### Frontend

1. Navigate to the frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Start the development server:
```bash
npm run dev
```

## API Endpoints

### Workflow Management

- `POST /workflows/import` - Import a workflow from JSON
- `POST /workflows/execute/{id}` - Execute a workflow by ID
- `GET /workflows/list` - List all workflows
- `GET /workflows/logs/{id}` - Get execution logs for a workflow

### Plugin Management

- `GET /plugins/list` - List all available plugins

### AI Services

- `GET /ai/models` - List available AI models

## Plugin Development

To create a new plugin:

1. Create a new directory in `backend/plugins/`
2. Create a Python file with your plugin implementation
3. Extend the `BaseNode` class
4. Register your plugin with `PluginRegistry.register()`

Example plugin structure:

```python
from engine.base_node import BaseNode
from engine.plugin_registry import PluginRegistry

class MyCustomNode(BaseNode):
    def run(self, input_data):
        # Your plugin logic here
        return {"result": "success"}

# Register the plugin
PluginRegistry.register("my_custom_node", MyCustomNode)
```

## AI Agent Nodes

The platform includes built-in AI agent nodes:

- **AIChatNode**: Generates chat responses
- **AIDecisionNode**: Returns True/False or probability
- **AIGeneratorNode**: Creates text, content, or summary

## Contributing

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Create a pull request

## License

This project is licensed under the MIT License.