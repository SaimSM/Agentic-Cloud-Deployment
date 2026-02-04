from fastapi import FastAPI
from .api import chat
from .mcp_server import app as mcp_app # Import the FastAPI app from mcp_server

app = FastAPI(
    title="Advanced Cloud Deployment Backend",
    description="Backend for AI-powered Todo Chatbot with Event-Driven Architecture",
    version="0.0.1",
)

app.include_router(chat.router)
app.mount("/mcp", mcp_app) # Mount the MCP server at /mcp path

@app.get("/")
async def read_root():
    return {"message": "Welcome to the Advanced Cloud Deployment Backend!"}

@app.on_event("startup")
async def startup_event():
    # Placeholder for database initialization or other startup logic
    print("Backend application startup complete.")

@app.on_event("shutdown")
async def shutdown_event():
    # Placeholder for cleanup logic
    print("Backend application shutdown complete.")
