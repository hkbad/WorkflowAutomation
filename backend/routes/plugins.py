from fastapi import APIRouter
from engine.plugin_registry import PluginRegistry

router = APIRouter()

@router.get("/list")
async def list_plugins():
    """
    List all available plugins
    """
    plugins = PluginRegistry.get_available_plugins()
    return {"plugins": plugins}