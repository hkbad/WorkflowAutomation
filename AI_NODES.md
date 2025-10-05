# AI Agent Nodes Documentation

The AI Workflow Automation Platform includes built-in AI agent nodes that can interact with various language models.

## Available AI Nodes

### 1. AI Chat Node (`ai_chat`)

Generates conversational responses using AI models.

**Configuration:**
```json
{
  "type": "ai_chat",
  "config": {
    "model": "gpt-3.5-turbo",
    "api_key": "YOUR_API_KEY",
    "prompt": "Answer the following question: {question}"
  }
}
```

**Parameters:**
- `model`: The AI model to use (e.g., "gpt-3.5-turbo", "gpt-4", "gemini-pro")
- `api_key`: API key for the selected service
- `prompt`: Template for the prompt, supporting variable substitution

**Input Data:**
Any data that can be used to format the prompt template.

**Output:**
```json
{
  "ai_response": "Generated response from the AI",
  "model_used": "gpt-3.5-turbo"
}
```

### 2. AI Decision Node (`ai_decision`)

Makes binary or probabilistic decisions based on input context.

**Configuration:**
```json
{
  "type": "ai_decision",
  "config": {
    "model": "gpt-3.5-turbo",
    "api_key": "YOUR_API_KEY",
    "prompt": "Should we approve this request: {request}?",
    "decision_type": "boolean"
  }
}
```

**Parameters:**
- `model`: The AI model to use
- `api_key`: API key for the selected service
- `prompt`: Decision context template
- `decision_type`: "boolean" for true/false or "probability" for 0-1 value

**Input Data:**
Context data for the decision.

**Output (Boolean):**
```json
{
  "decision": true,
  "model_used": "gpt-3.5-turbo"
}
```

**Output (Probability):**
```json
{
  "decision": 0.75,
  "model_used": "gpt-3.5-turbo"
}
```

### 3. AI Generator Node (`ai_generator`)

Generates text content, summaries, or creative content.

**Configuration:**
```json
{
  "type": "ai_generator",
  "config": {
    "model": "gpt-3.5-turbo",
    "api_key": "YOUR_API_KEY",
    "prompt": "Summarize the following text: {text}",
    "content_type": "summary"
  }
}
```

**Parameters:**
- `model`: The AI model to use
- `api_key`: API key for the selected service
- `prompt`: Generation prompt template
- `content_type`: Type of content to generate ("text", "summary", "creative")

**Input Data:**
Source data for content generation.

**Output:**
```json
{
  "generated_content": "Generated content based on input",
  "content_type": "summary",
  "model_used": "gpt-3.5-turbo"
}
```

## Supported AI Services

### OpenAI
- Models: gpt-3.5-turbo, gpt-4, gpt-4-turbo
- API Key: Required from OpenAI platform

### Google Gemini
- Models: gemini-pro, gemini-pro-vision
- API Key: Required from Google AI Studio

### Anthropic Claude
- Models: claude-2, claude-instant
- API Key: Required from Anthropic console

## Security Considerations

1. **API Key Management**: Store API keys securely and never commit them to version control
2. **Rate Limiting**: Be aware of service rate limits
3. **Cost Management**: Monitor usage to control costs
4. **Data Privacy**: Understand what data is sent to AI services

## Example Workflows

### Customer Support Automation
```json
{
  "nodes": [
    {
      "id": "1",
      "type": "http_request",
      "config": {
        "url": "https://api.company.com/support-tickets/latest",
        "method": "GET"
      }
    },
    {
      "id": "2",
      "type": "ai_chat",
      "config": {
        "model": "gpt-4",
        "api_key": "OPENAI_API_KEY",
        "prompt": "Generate a helpful response for this support ticket: {ticket_content}"
      }
    },
    {
      "id": "3",
      "type": "smtp_send",
      "config": {
        "to_email": "{customer_email}",
        "subject": "Support Response",
        "body": "{ai_response}"
      }
    }
  ],
  "edges": [
    {"from": "1", "to": "2"},
    {"from": "2", "to": "3"}
  ]
}
```

### Content Moderation
```json
{
  "nodes": [
    {
      "id": "1",
      "type": "http_request",
      "config": {
        "url": "https://api.socialmedia.com/posts/latest",
        "method": "GET"
      }
    },
    {
      "id": "2",
      "type": "ai_decision",
      "config": {
        "model": "gpt-4",
        "api_key": "OPENAI_API_KEY",
        "prompt": "Does this post violate our community guidelines: {post_content}?",
        "decision_type": "boolean"
      }
    },
    {
      "id": "3",
      "type": "http_request",
      "config": {
        "url": "https://api.socialmedia.com/posts/{post_id}/remove",
        "method": "POST"
      }
    }
  ],
  "edges": [
    {"from": "1", "to": "2"},
    {"from": "2", "to": "3"}
  ]
}
```