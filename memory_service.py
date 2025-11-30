import json
import os
from typing import Dict, List, Optional
from datetime import datetime, date
from pydantic import BaseModel

class Flashcard(BaseModel):
    front: str
    back: str
    topic: str
    mastered: bool = False

class UserProgress(BaseModel):
    streak: int = 0
    last_active_date: str = "" # YYYY-MM-DD
    flashcards_mastered: int = 0
    total_flashcards_seen: int = 0

class SessionData(BaseModel):
    chat_history: List[Dict[str, str]] = []
    progress: UserProgress = UserProgress()
    flashcards: List[Flashcard] = []

class InMemorySessionService:
    def __init__(self):
        self.sessions: Dict[str, SessionData] = {}
        # In a real app, we would load from a database here.
        # For this capstone, we can optionally load from a JSON file for persistence across restarts.
        self.storage_file = "user_data.json"
        self.load_data()

    def get_session(self, session_id: str) -> SessionData:
        if session_id not in self.sessions:
            self.sessions[session_id] = SessionData()
        return self.sessions[session_id]

    def add_message(self, session_id: str, role: str, content: str):
        session = self.get_session(session_id)
        session.chat_history.append({"role": role, "content": content})
        self.update_activity(session_id)
        self.save_data()

    def update_activity(self, session_id: str):
        session = self.get_session(session_id)
        today = date.today().isoformat()
        
        if session.progress.last_active_date != today:
            # Check if it was yesterday to increment streak
            if session.progress.last_active_date:
                last_date = date.fromisoformat(session.progress.last_active_date)
                delta = (date.today() - last_date).days
                if delta == 1:
                    session.progress.streak += 1
                elif delta > 1:
                    session.progress.streak = 1 # Reset streak if missed a day
                else:
                    pass # Same day, do nothing
            else:
                session.progress.streak = 1 # First day
            
            session.progress.last_active_date = today
            self.save_data()

    def add_flashcards(self, session_id: str, cards: List[Flashcard]):
        session = self.get_session(session_id)
        session.flashcards.extend(cards)
        self.save_data()

    def update_flashcard_mastery(self, session_id: str, card_index: int, mastered: bool):
        session = self.get_session(session_id)
        if 0 <= card_index < len(session.flashcards):
            card = session.flashcards[card_index]
            if not card.mastered and mastered:
                session.progress.flashcards_mastered += 1
            elif card.mastered and not mastered:
                session.progress.flashcards_mastered -= 1
            
            card.mastered = mastered
            session.progress.total_flashcards_seen = len(session.flashcards)
            self.save_data()

    def save_data(self):
        data = {sid: session.dict() for sid, session in self.sessions.items()}
        with open(self.storage_file, "w") as f:
            json.dump(data, f, indent=2)

    def load_data(self):
        if os.path.exists(self.storage_file):
            try:
                with open(self.storage_file, "r") as f:
                    data = json.load(f)
                    for sid, sdata in data.items():
                        self.sessions[sid] = SessionData(**sdata)
            except Exception as e:
                print(f"Error loading data: {e}")

# Global instance
memory_service = InMemorySessionService()
