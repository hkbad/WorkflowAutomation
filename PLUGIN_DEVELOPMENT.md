# Plugin Development Guide

This guide explains how to create custom plugins for the AI Workflow Automation Platform.

## Plugin Structure

Plugins are Python modules that extend the [BaseNode](file:///C:/Balaji_Associates/backend/engine/base_node.py#L5-L15) class and register themselves with the [PluginRegistry](file:///C:/Balaji_Associates/backend/engine/plugin_registry.py#L4-L36).

### Directory Structure

```
backend/
└── plugins/
    └── your_plugin_name/
        └── your_plugin_name.py
```

## Creating a Custom Plugin

### 1. Create Plugin Directory

Create a new directory in the `backend/plugins/` folder with your plugin name:

```bash
mkdir backend/plugins/my_custom_plugin
```

### 2. Implement the Plugin

Create a Python file in your plugin directory (e.g., `my_custom_plugin.py`):

```python
from engine.base_node import BaseNode
from engine.plugin_registry import PluginRegistry
from typing import Dict, Any

class MyCustomNode(BaseNode):
    """
    Description of what your plugin does
    """
    
    def run(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Execute the plugin logic
        
        Args:
            input_data: Data passed from previous nodes
            
        Returns:
            Output data to pass to next nodes
        """
        # Your plugin logic here
        result = {
            "message": "Hello from custom plugin",
            "input_received": input_data
        }
        
        return result

# Register the plugin
PluginRegistry.register("my_custom_plugin", MyCustomNode)
```

### 3. Plugin Registration

The plugin automatically registers itself when the application starts by calling:

```python
PluginRegistry.register("node_type_identifier", YourPluginClass)
```

The first parameter is the unique identifier for your node type, which will be used in workflows.

## BaseNode Class

All plugins must extend the [BaseNode](file:///C:/Balaji_Associates/backend/engine/base_node.py#L5-L15) class and implement the `run` method:

```python
class BaseNode(ABC):
    def __init__(self, node_id: str, config: Dict[str, Any]):
        self.node_id = node_id
        self.config = config
    
    @abstractmethod
    def run(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        pass
```

### Constructor Parameters

- `node_id`: Unique identifier for this node instance
- `config`: Configuration data for the node from the workflow definition

### Run Method

The `run` method is called when the workflow executes this node. It receives:
- `input_data`: Data from previous nodes in the workflow
- Returns: Output data to pass to subsequent nodes

## Configuration

Plugins can access their configuration through `self.config`. The configuration is defined in the workflow JSON:

```json
{
  "id": "unique_node_id",
  "type": "your_plugin_type",
  "config": {
    "param1": "value1",
    "param2": "value2"
  }
}
```

Access configuration in your plugin:

```python
def run(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
    param1 = self.config.get("param1")
    param2 = self.config.get("param2")
    # Use parameters in your logic
```

## Example Plugins

### HTTP Request Plugin

```python
import requests
from engine.base_node import BaseNode
from engine.plugin_registry import PluginRegistry

class HTTPRequestNode(BaseNode):
    def run(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        url = self.config.get("url")
        method = self.config.get("method", "GET")
        
        response = requests.request(method, url)
        return {
            "status_code": response.status_code,
            "data": response.json()
        }

PluginRegistry.register("http_request", HTTPRequestNode)
```

### AI Chat Plugin

```python
from engine.base_node import BaseNode
from engine.plugin_registry import PluginRegistry

class AIChatNode(BaseNode):
    def run(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        model = self.config.get("model", "gpt-3.5-turbo")
        api_key = self.config.get("api_key")
        prompt = self.config.get("prompt", "")
        
        # Format prompt with input data
        if input_data:
            prompt = prompt.format(**input_data)
        
        # In a real implementation, call the AI service
        # This is a simulation
        response = f"AI response to: {prompt}"
        
        return {
            "ai_response": response
        }

PluginRegistry.register("ai_chat", AIChatNode)
```

## Best Practices

1. **Error Handling**: Always handle exceptions gracefully
2. **Configuration Validation**: Validate required configuration parameters
3. **Documentation**: Document your plugin's purpose and configuration options
4. **Testing**: Test your plugin with various input scenarios
5. **Security**: Never log sensitive information like API keys

## Testing Your Plugin

1. Add your plugin to the `backend/plugins/` directory
2. Restart the backend service
3. Check that your plugin appears in the `/plugins/list` endpoint
4. Create a test workflow that uses your plugin
5. Execute the workflow to verify functionality

## Plugin Distribution

To share your plugin:
1. Package your plugin code
2. Document configuration requirements
3. Share with other users who can add it to their `plugins` directory