from fastapi import FastAPI, HTTPException, Request
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
from typing import List, Optional
import os
from dotenv import load_dotenv

from agents import tutor_agent, flashcard_agent
from memory_service import memory_service, Flashcard

# Load environment variables
load_dotenv()

app = FastAPI(title="German Tutor Agent")

# Mount static files
app.mount("/static", StaticFiles(directory="static"), name="static")

class ChatRequest(BaseModel):
    session_id: str
    message: str

class ChatResponse(BaseModel):
    response: str

class FlashcardRequest(BaseModel):
    session_id: str
    topic: str

class FlashcardResultRequest(BaseModel):
    session_id: str
    card_index: int
    mastered: bool

@app.get("/", response_class=HTMLResponse)
async def read_root():
    with open("static/index.html", "r") as f:
        return f.read()

@app.post("/api/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    session = memory_service.get_session(request.session_id)
    
    # Get response from Tutor Agent
    response_text = await tutor_agent.get_response(session.chat_history, request.message)
    
    # Update memory
    memory_service.add_message(request.session_id, "user", request.message)
    memory_service.add_message(request.session_id, "model", response_text)
    
    return ChatResponse(response=response_text)

@app.post("/api/flashcards", response_model=List[Flashcard])
async def generate_flashcards(request: FlashcardRequest):
    cards = await flashcard_agent.generate_flashcards(request.topic)
    memory_service.add_flashcards(request.session_id, cards)
    return cards

@app.get("/api/flashcards/{session_id}", response_model=List[Flashcard])
async def get_flashcards(session_id: str):
    session = memory_service.get_session(session_id)
    return session.flashcards

@app.post("/api/flashcards/result")
async def submit_flashcard_result(request: FlashcardResultRequest):
    memory_service.update_flashcard_mastery(request.session_id, request.card_index, request.mastered)
    return {"status": "success"}

@app.get("/api/progress/{session_id}")
async def get_progress(session_id: str):
    session = memory_service.get_session(session_id)
    return session.progress

if __name__ == "__main__":
    import uvicorn
    port = int(os.getenv("PORT", 8001))
    uvicorn.run(app, host="0.0.0.0", port=port)
