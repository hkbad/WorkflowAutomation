import os
import importlib.util
from pathlib import Path

def load_all_plugins():
    """
    Automatically load all plugins from the plugins directory
    """
    plugins_dir = Path(__file__).parent / "plugins"
    
    if not plugins_dir.exists():
        print("Plugins directory not found")
        return
    
    # Walk through all subdirectories in the plugins directory
    for plugin_dir in plugins_dir.iterdir():
        if plugin_dir.is_dir():
            # Look for Python files in each plugin directory
            for plugin_file in plugin_dir.glob("*.py"):
                if plugin_file.name != "__init__.py":
                    try:
                        # Import the plugin module
                        spec = importlib.util.spec_from_file_location(plugin_file.stem, plugin_file)
                        module = importlib.util.module_from_spec(spec)
                        spec.loader.exec_module(module)
                        print(f"Loaded plugin: {plugin_dir.name}.{plugin_file.stem}")
                    except Exception as e:
                        print(f"Failed to load plugin {plugin_file}: {e}")

if __name__ == "__main__":
    load_all_plugins()