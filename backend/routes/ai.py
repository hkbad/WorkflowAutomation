from fastapi import APIRouter

router = APIRouter()

@router.get("/models")
async def list_ai_models():
    """
    List available AI models
    """
    # This would integrate with actual AI services in a full implementation
    models = [
        "gpt-3.5-turbo",
        "gpt-4",
        "gemini-pro",
        "claude-2"
    ]
    return {"models": models}