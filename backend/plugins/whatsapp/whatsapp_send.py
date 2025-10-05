import requests
from engine.base_node import BaseNode
from engine.plugin_registry import PluginRegistry
from typing import Dict, Any

class WhatsAppSendNode(BaseNode):
    """
    Node for sending messages via WhatsApp Cloud API
    """
    
    def run(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Send a message via WhatsApp Cloud API
        
        Args:
            input_data: Data containing message content
            
        Returns:
            Response from WhatsApp API
        """
        access_token = self.config.get("access_token")
        phone_number_id = self.config.get("phone_number_id")
        to_phone = self.config.get("to_phone")
        message = self.config.get("message", "")
        
        # Format message with input data
        if input_data:
            try:
                message = message.format(**input_data)
            except KeyError as e:
                return {"error": f"Missing key in input data: {e}"}
        
        if not all([access_token, phone_number_id, to_phone]):
            return {"error": "Missing required WhatsApp configuration"}
        
        url = f"https://graph.facebook.com/v17.0/{phone_number_id}/messages"
        headers = {
            "Authorization": f"Bearer {access_token}",
            "Content-Type": "application/json"
        }
        
        data = {
            "messaging_product": "whatsapp",
            "to": to_phone,
            "type": "text",
            "text": {
                "body": message
            }
        }
        
        try:
            response = requests.post(url, headers=headers, json=data)
            return response.json()
        except Exception as e:
            return {"error": str(e)}

# Register the plugin
PluginRegistry.register("whatsapp_send", WhatsAppSendNode)