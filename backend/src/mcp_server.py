from fastapi import FastAPI, Depends, HTTPException
from sqlmodel import Session
from typing import Dict, Any

from .database import get_session
from .mcp_tools import task_tools

app = FastAPI()

# A simple in-memory store for demonstrations. In a real scenario, this would be a more robust
# agent orchestration layer that manages tool registration and invocation dynamically.
MCP_TOOLS = {
    "add_task": task_tools.add_task,
    "list_tasks": task_tools.list_tasks,
    "update_task": task_tools.update_task_mcp, # Renamed to avoid clash with Pydantic update_task
    "complete_task": task_tools.complete_task,
    "delete_task": task_tools.delete_task,
}

@app.post("/mcp/invoke/{tool_name}")
async def invoke_mcp_tool(
    tool_name: str,
    payload: Dict[str, Any],
    session: Session = Depends(get_session)
):
    """
    Generic endpoint to invoke an MCP tool.
    """
    tool_function = MCP_TOOLS.get(tool_name)
    if not tool_function:
        raise HTTPException(status_code=404, detail=f"Tool '{tool_name}' not found.")
    
    try:
        # Assuming payload keys match tool function arguments
        result = await tool_function(session=session, **payload) # AWAIT the async tool function
        return {"tool_name": tool_name, "status": "success", "result": result}
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error invoking tool: {e}")

# This will be the main application entry point that runs the FastAPI app
# if __name__ == "__main__":
#     import uvicorn
#     uvicorn.run(app, host="0.0.0.0", port=8001)