from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routes import workflows, plugins, ai
from load_plugins import load_all_plugins
from db import init_db

app = FastAPI(title="AI Workflow Automation Platform")

# Initialize database
init_db()

# Load all plugins on startup
load_all_plugins()

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(workflows.router, prefix="/workflows", tags=["workflows"])
app.include_router(plugins.router, prefix="/plugins", tags=["plugins"])
app.include_router(ai.router, prefix="/ai", tags=["ai"])

@app.get("/")
async def root():
    return {"message": "AI Workflow Automation Platform API"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)