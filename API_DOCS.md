# API Documentation

This document describes the REST API endpoints for the AI Workflow Automation Platform.

## Base URL

```
http://localhost:8000
```

## Authentication

Currently, the API does not require authentication. In production, you should implement proper authentication and authorization mechanisms.

## Workflows

### Import Workflow

```
POST /workflows/import
```

Import a new workflow or update an existing one.

**Request Body:**
```json
{
  "workflow": {
    "id": "optional-uuid",
    "name": "Workflow Name",
    "nodes": [
      {
        "id": "node-id",
        "type": "node-type",
        "config": { "key": "value" },
        "position": { "x": 100, "y": 100 }
      }
    ],
    "edges": [
      {
        "id": "edge-id",
        "source": "source-node-id",
        "target": "target-node-id"
      }
    ]
  }
}
```

**Response:**
```json
{
  "message": "Workflow imported successfully",
  "workflow_id": "uuid"
}
```

### List Workflows

```
GET /workflows/list
```

Get a list of all workflows.

**Response:**
```json
[
  {
    "id": "workflow-id",
    "name": "Workflow Name"
  }
]
```

### Get Workflow

```
GET /workflows/{workflow_id}
```

Get details of a specific workflow.

**Response:**
```json
{
  "id": "workflow-id",
  "name": "Workflow Name",
  "nodes": [...],
  "edges": [...],
  "created_at": "timestamp",
  "updated_at": "timestamp"
}
```

### Execute Workflow

```
POST /workflows/execute/{workflow_id}
```

Execute a workflow with optional input data.

**Request Body:**
```json
{
  "input_key": "input_value"
}
```

**Response:**
```json
{
  "message": "Workflow executed successfully",
  "result": { "final_output": "data" },
  "logs": [
    {
      "id": "log-id",
      "workflow_id": "workflow-id",
      "node_id": "node-id",
      "status": "success",
      "input_data": { "key": "value" },
      "output_data": { "key": "value" },
      "error_message": null,
      "started_at": "timestamp",
      "finished_at": "timestamp",
      "duration": 0.123
    }
  ]
}
```

### Get Workflow Logs

```
GET /workflows/logs/{workflow_id}
```

Get execution logs for a specific workflow.

**Response:**
```json
{
  "workflow_id": "workflow-id",
  "logs": [
    {
      "id": "log-id",
      "workflow_id": "workflow-id",
      "node_id": "node-id",
      "status": "success",
      "input_data": { "key": "value" },
      "output_data": { "key": "value" },
      "error_message": null,
      "started_at": "timestamp",
      "finished_at": "timestamp",
      "duration": 0.123
    }
  ]
}
```

## Plugins

### List Plugins

```
GET /plugins/list
```

Get a list of all available plugin types.

**Response:**
```json
{
  "plugins": [
    "http_request",
    "telegram_send",
    "smtp_send",
    "ai_chat",
    "ai_decision",
    "ai_generator"
  ]
}
```

## AI Services

### List AI Models

```
GET /ai/models
```

Get a list of available AI models.

**Response:**
```json
{
  "models": [
    "gpt-3.5-turbo",
    "gpt-4",
    "gemini-pro",
    "claude-2"
  ]
}
```

## Error Responses

All endpoints may return the following error responses:

**404 Not Found:**
```json
{
  "detail": "Resource not found"
}
```

**500 Internal Server Error:**
```json
{
  "detail": "Error message"
}
```

## Example Usage

### Import a Workflow

```bash
curl -X POST http://localhost:8000/workflows/import \
  -H "Content-Type: application/json" \
  -d '{
    "workflow": {
      "name": "Test Workflow",
      "nodes": [
        {
          "id": "1",
          "type": "http_request",
          "config": {
            "url": "https://api.github.com/users/octocat"
          }
        }
      ],
      "edges": []
    }
  }'
```

### Execute a Workflow

```bash
curl -X POST http://localhost:8000/workflows/execute/WORKFLOW_ID \
  -H "Content-Type: application/json" \
  -d '{
    "username": "octocat"
  }'
```

### List Workflows

```bash
curl http://localhost:8000/workflows/list
```