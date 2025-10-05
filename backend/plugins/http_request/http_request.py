import requests
from engine.base_node import BaseNode
from engine.plugin_registry import PluginRegistry
from typing import Dict, Any

class HTTPRequestNode(BaseNode):
    """
    Node for making HTTP requests
    """
    
    def run(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Execute an HTTP request
        
        Args:
            input_data: Data containing request parameters
            
        Returns:
            Response from the HTTP request
        """
        url = self.config.get("url")
        method = self.config.get("method", "GET").upper()
        headers = self.config.get("headers", {})
        body = self.config.get("body", {})
        
        # Merge input data with body
        if input_data:
            body.update(input_data)
        
        try:
            response = requests.request(method, url, headers=headers, json=body)
            return {
                "status_code": response.status_code,
                "headers": dict(response.headers),
                "data": response.json() if response.headers.get('content-type', '').startswith('application/json') else response.text
            }
        except Exception as e:
            return {
                "error": str(e)
            }

# Register the plugin
PluginRegistry.register("http_request", HTTPRequestNode)