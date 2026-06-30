import uvicorn
from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
import actions
from assistant import NovaAssistant
import os

app = FastAPI(title="Nova AI Personal Assistant Dashboard", version="1.0.0")
assistant = NovaAssistant()

class CommandRequest(BaseModel):
    command: str

@app.post("/api/command")
async def execute_command(req: CommandRequest):
    """Executes a text command through the assistant engine and returns the response."""
    try:
        response = assistant.process_command(req.command)
        return {"response": response}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/stats")
async def get_stats():
    """Fetches current system CPU, memory, and disk usage statistics."""
    try:
        stats = actions.get_system_stats()
        return stats
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# Ensure static files directory exists
os.makedirs("static", exist_ok=True)

# Mount the static files (HTML, CSS, JS) at the root level
app.mount("/", StaticFiles(directory="static", html=True), name="static")

if __name__ == "__main__":
    print("Starting Nova Assistant Server...")
    print("Open http://localhost:8000 in your browser to access the dashboard.")
    uvicorn.run("app:app", host="127.0.0.1", port=8000, reload=True)
