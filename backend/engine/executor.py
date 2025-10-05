import asyncio
import time
from typing import Dict, Any, List
from models.workflow import Workflow, Node, Edge
from engine.plugin_registry import PluginRegistry
from models.workflow import WorkflowExecutionLog

class WorkflowExecutor:
    """
    Executes workflows by running nodes in the correct order
    """
    
    def __init__(self):
        self.execution_logs: List[WorkflowExecutionLog] = []
    
    def execute_workflow(self, workflow: Workflow, initial_data: Dict[str, Any] = None) -> Dict[str, Any]:
        """
        Execute a workflow synchronously
        
        Args:
            workflow: The workflow to execute
            initial_data: Initial data to pass to the first nodes
            
        Returns:
            Final output data from the workflow
        """
        # Build execution graph
        graph = self._build_execution_graph(workflow.nodes, workflow.edges)
        
        # Track node outputs
        node_outputs = {}
        if initial_data:
            node_outputs['__initial__'] = initial_data
        
        # Execute nodes in topological order
        for node_id in self._topological_sort(graph):
            node = next(n for n in workflow.nodes if n.id == node_id)
            input_data = self._collect_input_data(node, workflow.edges, node_outputs)
            
            # Create execution log
            log = WorkflowExecutionLog(
                workflow_id=workflow.id or "unknown",
                node_id=node.id,
                status="running",
                input_data=input_data,
                started_at=time.time()
            )
            
            try:
                # Execute node
                plugin_class = PluginRegistry.get_plugin(node.type)
                plugin_instance = plugin_class(node.id, node.config)
                output_data = plugin_instance.run(input_data)
                
                # Update log
                log.status = "success"
                log.output_data = output_data
                log.finished_at = time.time()
                log.duration = log.finished_at - log.started_at
                
                # Store output
                node_outputs[node.id] = output_data
                
            except Exception as e:
                # Update log with error
                log.status = "failed"
                log.error_message = str(e)
                log.finished_at = time.time()
                log.duration = log.finished_at - log.started_at
                
                # Store error and stop execution
                node_outputs[node.id] = {"error": str(e)}
                self.execution_logs.append(log)
                raise e
            
            # Add log to execution logs
            self.execution_logs.append(log)
        
        # Return final output (from last node)
        final_node_id = self._get_final_node(workflow.edges, workflow.nodes)
        return node_outputs.get(final_node_id, {})
    
    def _build_execution_graph(self, nodes: List[Node], edges: List[Edge]) -> Dict[str, List[str]]:
        """
        Build adjacency list representation of the workflow graph
        
        Args:
            nodes: List of nodes in the workflow
            edges: List of edges connecting nodes
            
        Returns:
            Adjacency list where keys are node IDs and values are lists of dependent node IDs
        """
        graph = {node.id: [] for node in nodes}
        
        for edge in edges:
            if edge.source in graph:
                graph[edge.source].append(edge.target)
        
        return graph
    
    def _topological_sort(self, graph: Dict[str, List[str]]) -> List[str]:
        """
        Perform topological sort on the workflow graph
        
        Args:
            graph: Adjacency list representation of the workflow
            
        Returns:
            List of node IDs in execution order
        """
        # Calculate in-degrees
        in_degree = {node: 0 for node in graph}
        for node in graph:
            for neighbor in graph[node]:
                in_degree[neighbor] = in_degree.get(neighbor, 0) + 1
        
        # Find nodes with no incoming edges
        queue = [node for node in in_degree if in_degree[node] == 0]
        result = []
        
        while queue:
            node = queue.pop(0)
            result.append(node)
            
            # Reduce in-degree of neighbors
            for neighbor in graph.get(node, []):
                in_degree[neighbor] -= 1
                if in_degree[neighbor] == 0:
                    queue.append(neighbor)
        
        return result
    
    def _collect_input_data(self, node: Node, edges: List[Edge], node_outputs: Dict[str, Any]) -> Dict[str, Any]:
        """
        Collect input data for a node from its predecessors
        
        Args:
            node: The node to collect input for
            edges: All edges in the workflow
            node_outputs: Outputs from previously executed nodes
            
        Returns:
            Combined input data for the node
        """
        input_data = {}
        
        # Find all incoming edges to this node
        incoming_edges = [edge for edge in edges if edge.target == node.id]
        
        # Collect outputs from predecessor nodes
        for edge in incoming_edges:
            if edge.source in node_outputs:
                source_output = node_outputs[edge.source]
                # Merge or append source output to input data
                if isinstance(source_output, dict):
                    input_data.update(source_output)
                else:
                    input_data[f"output_from_{edge.source}"] = source_output
        
        return input_data
    
    def _get_final_node(self, edges: List[Edge], nodes: List[Node]) -> str:
        """
        Determine the final node in the workflow (node with no outgoing edges)
        
        Args:
            edges: List of edges in the workflow
            nodes: List of nodes in the workflow
            
        Returns:
            ID of the final node
        """
        # Find all nodes that are targets of edges (have incoming connections)
        target_nodes = set(edge.target for edge in edges)
        
        # Find all nodes that are sources of edges (have outgoing connections)
        source_nodes = set(edge.source for edge in edges)
        
        # Final nodes are those that are targets but not sources
        final_nodes = target_nodes - source_nodes
        
        # If no final nodes found, return the last node in the list
        if not final_nodes:
            return nodes[-1].id if nodes else ""
        
        # Return the first final node (in case there are multiple)
        return list(final_nodes)[0]
    
    def get_execution_logs(self) -> List[WorkflowExecutionLog]:
        """
        Get execution logs for the last executed workflow
        
        Returns:
            List of execution logs
        """
        return self.execution_logs.copy()