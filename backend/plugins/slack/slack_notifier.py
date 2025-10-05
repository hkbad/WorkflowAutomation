import requests
from engine.base_node import BaseNode
from engine.plugin_registry import PluginRegistry
from typing import Dict, Any

class SlackNotifierNode(BaseNode):
    """
    Node for sending notifications to Slack
    """
    
    def run(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Send a message to Slack
        
        Args:
            input_data: Data containing message content
            
        Returns:
            Response from Slack API
        """
        webhook_url = self.config.get("webhook_url")
        message = self.config.get("message", "")
        channel = self.config.get("channel")
        username = self.config.get("username", "Workflow Bot")
        
        # Format message with input data
        if input_data:
            try:
                message = message.format(**input_data)
            except KeyError as e:
                return {"error": f"Missing key in input data: {e}"}
        
        if not webhook_url:
            return {"error": "Missing Slack webhook URL"}
        
        payload = {
            "text": message,
            "username": username
        }
        
        if channel:
            payload["channel"] = channel
        
        try:
            response = requests.post(webhook_url, json=payload)
            return {
                "status": "success" if response.status_code == 200 else "error",
                "status_code": response.status_code,
                "response": response.text
            }
        except Exception as e:
            return {"error": str(e)}

# Register the plugin
PluginRegistry.register("slack_notifier", SlackNotifierNode)