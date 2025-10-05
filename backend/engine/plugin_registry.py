from typing import Dict, Type, List
from engine.base_node import BaseNode

class PluginRegistry:
    """
    Registry for all workflow node plugins
    """
    
    _plugins: Dict[str, Type[BaseNode]] = {}
    
    @classmethod
    def register(cls, node_type: str, plugin_class: Type[BaseNode]):
        """
        Register a plugin class for a node type
        
        Args:
            node_type: The type identifier for the node
            plugin_class: The class implementing the node logic
        """
        cls._plugins[node_type] = plugin_class
    
    @classmethod
    def get_plugin(cls, node_type: str) -> Type[BaseNode]:
        """
        Get a registered plugin class by node type
        
        Args:
            node_type: The type identifier for the node
            
        Returns:
            The registered plugin class
            
        Raises:
            ValueError: If no plugin is registered for the node type
        """
        if node_type not in cls._plugins:
            raise ValueError(f"No plugin registered for node type: {node_type}")
        return cls._plugins[node_type]
    
    @classmethod
    def get_available_plugins(cls) -> List[str]:
        """
        Get a list of all registered plugin types
        
        Returns:
            List of registered plugin type names
        """
        return list(cls._plugins.keys())