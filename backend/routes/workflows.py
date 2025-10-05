from fastapi import APIRouter, HTTPException
from typing import List, Dict, Any
from models.workflow import Workflow, WorkflowImportRequest
from engine.executor import WorkflowExecutor
from db import get_db_connection
import uuid
import json

router = APIRouter()

@router.post("/import")
async def import_workflow(request: WorkflowImportRequest):
    """
    Import a workflow from JSON
    """
    workflow = request.workflow
    if not workflow.id:
        workflow.id = str(uuid.uuid4())
    
    # Save to database
    conn = get_db_connection()
    if not conn:
        raise HTTPException(status_code=500, detail="Database connection failed")
    
    try:
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO workflows (id, name, nodes, edges)
            VALUES (%s, %s, %s, %s)
            ON CONFLICT (id) DO UPDATE SET
                name = EXCLUDED.name,
                nodes = EXCLUDED.nodes,
                edges = EXCLUDED.edges,
                updated_at = CURRENT_TIMESTAMP
        """, (
            workflow.id,
            workflow.name,
            json.dumps([node.dict() for node in workflow.nodes]),
            json.dumps([edge.dict() for edge in workflow.edges])
        ))
        conn.commit()
        cursor.close()
        conn.close()
        
        return {"message": "Workflow imported successfully", "workflow_id": workflow.id}
    except Exception as e:
        if conn:
            conn.close()
        # Log the full error for debugging
        import traceback
        error_details = f"Database error: {str(e)}\nTraceback: {traceback.format_exc()}"
        print(error_details)  # Log to console
        raise HTTPException(status_code=500, detail=f"Failed to save workflow: {str(e)}")

@router.post("/execute/{workflow_id}")
async def execute_workflow(workflow_id: str, input_data: Dict[str, Any] = None):
    """
    Execute a workflow by ID
    """
    # Get workflow from database
    conn = get_db_connection()
    if not conn:
        raise HTTPException(status_code=500, detail="Database connection failed")
    
    try:
        cursor = conn.cursor()
        cursor.execute("""
            SELECT id, name, nodes, edges
            FROM workflows
            WHERE id = %s
        """, (workflow_id,))
        
        workflow_data = cursor.fetchone()
        
        if not workflow_data:
            raise HTTPException(status_code=404, detail="Workflow not found")
        
        # Convert to Workflow model
        from models.workflow import Node, Edge, Workflow
        nodes = [Node(**node) for node in workflow_data['nodes']] if workflow_data['nodes'] else []
        edges = [Edge(**edge) for edge in workflow_data['edges']] if workflow_data['edges'] else []
        
        workflow = Workflow(
            id=workflow_data['id'],
            name=workflow_data['name'],
            nodes=nodes,
            edges=edges
        )
        
        cursor.close()
        
        # Execute workflow
        executor = WorkflowExecutor()
        result = executor.execute_workflow(workflow, input_data)
        logs = executor.get_execution_logs()
        
        # Save logs to database
        for log in logs:
            cursor = conn.cursor()
            cursor.execute("""
                INSERT INTO execution_logs 
                (workflow_id, node_id, status, input_data, output_data, error_message, started_at, finished_at, duration)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
            """, (
                workflow_id,
                log.node_id,
                log.status,
                json.dumps(log.input_data) if log.input_data else None,
                json.dumps(log.output_data) if log.output_data else None,
                log.error_message,
                log.started_at,
                log.finished_at,
                log.duration
            ))
        conn.commit()
        conn.close()
        
        return {
            "message": "Workflow executed successfully",
            "result": result,
            "logs": [log.dict() for log in logs]
        }
    except HTTPException:
        raise
    except Exception as e:
        if conn:
            conn.close()
        raise HTTPException(status_code=500, detail=f"Workflow execution failed: {str(e)}")

@router.get("/list")
async def list_workflows():
    """
    List all workflows
    """
    conn = get_db_connection()
    if not conn:
        raise HTTPException(status_code=500, detail="Database connection failed")
    
    try:
        cursor = conn.cursor()
        cursor.execute("SELECT id, name FROM workflows ORDER BY created_at DESC")
        workflows = cursor.fetchall()
        cursor.close()
        conn.close()
        
        return [{"id": wf['id'], "name": wf['name']} for wf in workflows]
    except Exception as e:
        if conn:
            conn.close()
        raise HTTPException(status_code=500, detail=f"Database error: {str(e)}")

@router.get("/logs/{workflow_id}")
async def get_workflow_logs(workflow_id: str):
    """
    Get execution logs for a workflow
    """
    conn = get_db_connection()
    if not conn:
        raise HTTPException(status_code=500, detail="Database connection failed")
    
    try:
        cursor = conn.cursor()
        cursor.execute("""
            SELECT id, workflow_id, node_id, status, input_data, output_data, error_message, started_at, finished_at, duration
            FROM execution_logs
            WHERE workflow_id = %s
            ORDER BY started_at ASC
        """, (workflow_id,))
        
        logs = cursor.fetchall()
        cursor.close()
        conn.close()
        
        return {
            "workflow_id": workflow_id,
            "logs": [dict(log) for log in logs]
        }
    except Exception as e:
        if conn:
            conn.close()
        raise HTTPException(status_code=500, detail=f"Database error: {str(e)}")

@router.get("/{workflow_id}")
async def get_workflow(workflow_id: str):
    """
    Get a specific workflow by ID
    """
    conn = get_db_connection()
    if not conn:
        raise HTTPException(status_code=500, detail="Database connection failed")
    
    try:
        cursor = conn.cursor()
        cursor.execute("""
            SELECT id, name, nodes, edges, created_at, updated_at
            FROM workflows
            WHERE id = %s
        """, (workflow_id,))
        
        workflow = cursor.fetchone()
        cursor.close()
        conn.close()
        
        if not workflow:
            raise HTTPException(status_code=404, detail="Workflow not found")
        
        # Convert to Workflow model
        from models.workflow import Node, Edge
        nodes = [Node(**node) for node in workflow['nodes']] if workflow['nodes'] else []
        edges = [Edge(**edge) for edge in workflow['edges']] if workflow['edges'] else []
        
        return {
            "id": workflow['id'],
            "name": workflow['name'],
            "nodes": nodes,
            "edges": edges,
            "created_at": workflow['created_at'],
            "updated_at": workflow['updated_at']
        }
    except HTTPException:
        raise
    except Exception as e:
        if conn:
            conn.close()
        raise HTTPException(status_code=500, detail=f"Database error: {str(e)}")