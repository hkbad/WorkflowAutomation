import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from engine.base_node import BaseNode
from engine.plugin_registry import PluginRegistry
from typing import Dict, Any

class SMTPSendNode(BaseNode):
    """
    Node for sending emails via SMTP
    """
    
    def run(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Send an email via SMTP
        
        Args:
            input_data: Data containing email content
            
        Returns:
            Status of email sending
        """
        # SMTP configuration
        smtp_server = self.config.get("smtp_server")
        smtp_port = self.config.get("smtp_port", 587)
        username = self.config.get("username")
        password = self.config.get("password")
        
        # Email content
        from_email = self.config.get("from_email", username)
        to_email = self.config.get("to_email")
        subject = self.config.get("subject", "")
        body = self.config.get("body", "")
        
        # Format subject and body with input data
        if input_data:
            try:
                subject = subject.format(**input_data)
                body = body.format(**input_data)
            except KeyError as e:
                return {"error": f"Missing key in input data: {e}"}
        
        if not all([smtp_server, username, password, to_email]):
            return {"error": "Missing required SMTP configuration"}
        
        try:
            # Create message
            message = MIMEMultipart()
            message["From"] = from_email
            message["To"] = to_email
            message["Subject"] = subject
            
            # Add body to email
            message.attach(MIMEText(body, "plain"))
            
            # Create SMTP session
            server = smtplib.SMTP(smtp_server, smtp_port)
            server.starttls()  # Enable TLS encryption
            server.login(username, password)
            
            # Send email
            text = message.as_string()
            server.sendmail(from_email, to_email, text)
            server.quit()
            
            return {"status": "success", "message": "Email sent successfully"}
        except Exception as e:
            return {"error": str(e)}

# Register the plugin
PluginRegistry.register("smtp_send", SMTPSendNode)