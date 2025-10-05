from abc import ABC, abstractmethod
from typing import Dict, Any

class BaseNode(ABC):
    """
    Abstract base class for all workflow nodes
    """
    
    def __init__(self, node_id: str, config: Dict[str, Any]):
        self.node_id = node_id
        self.config = config
    
    @abstractmethod
    def run(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Execute the node logic
        
        Args:
            input_data: Data passed from previous nodes
            
        Returns:
            Output data from this node
        """
        pass