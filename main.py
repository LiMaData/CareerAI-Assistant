import os
from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
from dotenv import load_dotenv

load_dotenv(override=True)

from brain import ai

app = FastAPI()

# Mount frontend files
app.mount("/frontend", StaticFiles(directory="frontend"), name="frontend")

class ChatRequest(BaseModel):
    message: str
    history: list = []

@app.get("/")
async def read_index():
    return FileResponse('frontend/index.html')

@app.post("/api/chat")
async def chat_endpoint(request: ChatRequest):
    try:
        reply = ai.chat(request.message, request.history)
        return {"reply": reply}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    host = os.getenv("HOST", "0.0.0.0")
    port = int(os.getenv("PORT", 8000))
    uvicorn.run(app, host=host, port=port)
