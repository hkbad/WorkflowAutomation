from pydantic import BaseModel
from typing import List, Dict, Any, Optional
from datetime import datetime

class Node(BaseModel):
    id: str
    type: str
    config: Dict[str, Any]
    position: Optional[Dict[str, float]] = None

class Edge(BaseModel):
    id: str
    source: str
    target: str

class Workflow(BaseModel):
    id: Optional[str] = None
    name: str
    nodes: List[Node]
    edges: List[Edge]
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

class WorkflowExecutionLog(BaseModel):
    id: Optional[str] = None
    workflow_id: str
    node_id: str
    status: str  # success, failed, running
    input_data: Optional[Dict[str, Any]] = None
    output_data: Optional[Dict[str, Any]] = None
    error_message: Optional[str] = None
    started_at: Optional[datetime] = None
    finished_at: Optional[datetime] = None
    duration: Optional[float] = None

class WorkflowImportRequest(BaseModel):
    workflow: Workflow