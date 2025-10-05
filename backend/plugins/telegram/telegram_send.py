import requests
from engine.base_node import BaseNode
from engine.plugin_registry import PluginRegistry
from typing import Dict, Any

class TelegramSendNode(BaseNode):
    """
    Node for sending messages via Telegram
    """
    
    def run(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Send a message via Telegram
        
        Args:
            input_data: Data containing message content
            
        Returns:
            Response from Telegram API
        """
        bot_token = self.config.get("bot_token")
        chat_id = self.config.get("chat_id")
        message = self.config.get("message", "")
        
        # Format message with input data
        if input_data:
            try:
                message = message.format(**input_data)
            except KeyError as e:
                return {"error": f"Missing key in input data: {e}"}
        
        if not bot_token or not chat_id:
            return {"error": "Missing bot_token or chat_id in config"}
        
        url = f"https://api.telegram.org/bot{bot_token}/sendMessage"
        data = {
            "chat_id": chat_id,
            "text": message
        }
        
        try:
            response = requests.post(url, json=data)
            return response.json()
        except Exception as e:
            return {"error": str(e)}

# Register the plugin
PluginRegistry.register("telegram_send", TelegramSendNode)