from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
from eliza_engine import ElizaWebsiteEngine

app = FastAPI()
engine = ElizaWebsiteEngine()

class UserInput(BaseModel):
    text: str

# 1. THE STARTING POINT: This makes the user land on the Portal
@app.get("/")
async def get_portal():
    return FileResponse('static/portal.html')

# 2. THE CHAT MODULE: Only accessible via the menu link
@app.get("/chat-page")
async def get_chat():
    return FileResponse('static/index.html')

# API Logic
@app.post("/chat")
async def chat(input_data: UserInput):
    reply = engine.get_eliza_response(input_data.text)
    return {"reply": reply, "phase": engine.phase, "terminated": engine.is_terminated}

@app.post("/reset")
async def reset():
    engine.reset()
    return {"status": "reset"}

# The Mount (Keep at the bottom)
app.mount("/static", StaticFiles(directory="static"), name="static")