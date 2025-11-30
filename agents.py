import os
import google.generativeai as genai
from typing import List, Dict
import json
from memory_service import Flashcard

# Configure API key
# In a real scenario, ensure this is set in the environment
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
if GOOGLE_API_KEY:
    genai.configure(api_key=GOOGLE_API_KEY)

class TutorAgent:
    def __init__(self):
        self.model = genai.GenerativeModel('gemini-2.5-flash-preview-09-2025')
        self.system_prompt = """You are a friendly and helpful German Language Tutor. 
        Your goal is to help the user learn German.
        - Correct their grammar if they make mistakes, but be encouraging.
        - Explain concepts simply.
        - If asked for a translation, provide it with context.
        - Keep responses concise and conversational.
        - If the user asks for a quiz or practice, suggest a topic.
        """

    async def get_response(self, history: List[Dict[str, str]], user_message: str) -> str:
        if not GOOGLE_API_KEY:
            return "Error: GOOGLE_API_KEY not found. Please set it in your environment."

        # Construct chat history for Gemini
        chat = self.model.start_chat(history=[
            {"role": "user" if msg["role"] == "user" else "model", "parts": [msg["content"]]}
            for msg in history
        ])
        
        # Send message with system prompt context (prepend to user message or use system instruction if supported)
        # For simplicity, we'll prepend the system prompt to the first message or just keep it in mind.
        # Better approach: Prepend system prompt to the current message if it's the start, 
        # but since we have history, we can just send the user message and rely on the persona.
        # To enforce persona, we can prepend it to the very first message in history or the current one if history is empty.
        
        full_prompt = user_message
        if not history:
             full_prompt = f"{self.system_prompt}\n\nUser: {user_message}"

        response = chat.send_message(full_prompt)
        return response.text

class FlashcardAgent:
    def __init__(self):
        self.model = genai.GenerativeModel('gemini-2.5-flash-preview-09-2025', generation_config={"response_mime_type": "application/json"})
        self.system_prompt = """You are a Flashcard Generator for German learning.
        Generate 5 flashcards based on the user's request (topic or level).
        Return a JSON array of objects with 'front' (German word/phrase), 'back' (English translation), and 'topic'.
        Example:
        [
            {"front": "Der Hund", "back": "The dog", "topic": "Animals"},
            {"front": "Guten Morgen", "back": "Good morning", "topic": "Greetings"}
        ]
        """

    async def generate_flashcards(self, topic: str) -> List[Flashcard]:
        if not GOOGLE_API_KEY:
            # Return dummy data if no key
            return [
                Flashcard(front="No API Key", back="Please set GOOGLE_API_KEY", topic="System"),
            ]

        prompt = f"{self.system_prompt}\n\nGenerate 5 flashcards for the topic: {topic}"
        response = self.model.generate_content(prompt)
        
        try:
            cards_data = json.loads(response.text)
            return [Flashcard(**card) for card in cards_data]
        except Exception as e:
            print(f"Error parsing flashcards: {e}")
            return []

# Global instances
tutor_agent = TutorAgent()
flashcard_agent = FlashcardAgent()
