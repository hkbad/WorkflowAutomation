from engine.base_node import BaseNode
from engine.plugin_registry import PluginRegistry
from typing import Dict, Any
import logging

class LoggerNode(BaseNode):
    """
    Node for logging data
    """
    
    def __init__(self, node_id: str, config: Dict[str, Any]):
        super().__init__(node_id, config)
        self.logger = logging.getLogger(f"workflow.node.{node_id}")
        if not self.logger.handlers:
            handler = logging.StreamHandler()
            formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
            handler.setFormatter(formatter)
            self.logger.addHandler(handler)
            self.logger.setLevel(logging.INFO)
    
    def run(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Log the input data
        
        Args:
            input_data: Data to log
            
        Returns:
            The same input data
        """
        level = self.config.get("level", "info").lower()
        message = self.config.get("message", "")
        
        # Format message with input data
        if input_data:
            try:
                message = message.format(**input_data)
            except KeyError as e:
                message = f"Logger Node Error: Missing key in input data: {e}"
        
        # Log the message
        if level == "debug":
            self.logger.debug(message)
        elif level == "warning":
            self.logger.warning(message)
        elif level == "error":
            self.logger.error(message)
        else:
            self.logger.info(message)
        
        # Return the input data unchanged
        return input_data

# Register the plugin
PluginRegistry.register("logger", LoggerNode)