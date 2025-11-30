# Capstone Project Submission Writeup

### Problem Statement
Learning a new language is often a lonely and rigid process. Traditional apps use static drills that don't adapt to the learner's specific needs, while hiring a human tutor is expensive. Self-learners struggle with a lack of conversational practice and immediate feedback on grammar, leading to plateauing progress and loss of motivation. I wanted to solve the problem of "passive learning" by creating an intelligent companion that makes German practice active, personalized, and accessible.

### Why Agents?
Agents are the perfect solution because language learning requires **dynamic adaptation**, not just pattern matching.
1.  **Contextual Understanding**: An agent can remember past conversations and mistakes (Memory), unlike simple chatbots.
2.  **Role-Playing**: The agent can switch between being a strict grammar teacher and a casual conversation partner.
3.  **Tool Use**: The agent can actively generate study materials (Flashcards) on the fly based on the conversation, acting as a multi-functional concierge rather than a single-purpose tool.

### What you created (Architecture)
I built a **Multi-Agent System** orchestrated by a **FastAPI** backend.
-   **Frontend**: A premium, responsive web interface (HTML/CSS/JS) that handles chat and flashcard interactions.
-   **Backend**: Python FastAPI server that manages sessions and routes requests.
-   **The Agents**:
    -   **Tutor Agent**: Powered by **Gemini 2.5**, it handles natural language understanding, grammar correction, and persona management.
    -   **Flashcard Agent**: A specialized agent that generates structured JSON data for study sets based on topics.
-   **Memory Service**: A custom `InMemorySessionService` that persists user progress (streaks, mastery) and chat history to `user_data.json`, giving the agents long-term memory.

### Demo
*(Please insert your YouTube video link here)*
The solution features a dual-interface:
1.  **Chat Tab**: Real-time conversation where the agent corrects mistakes (e.g., "Der Hund" vs "Das Hund").
2.  **Flashcards Tab**: Users request a topic (e.g., "Coffee Shop"), and the Flashcard Agent instantly generates a deck.
3.  **Dashboard**: A sidebar tracking daily streaks and cards mastered, gamifying the experience.

### The Build
I used a modern, lightweight stack to build this agent:
-   **Model**: Google's **Gemini 2.5 Flash** (via `google-generativeai` SDK) for high-speed, low-latency responses.
-   **Backend**: **FastAPI** for high-performance async API endpoints.
-   **Frontend**: Vanilla **JavaScript/CSS** with Glassmorphism design for a premium feel without heavy framework overhead.
-   **Deployment**: Dockerized the application and deployed it to **Google Cloud Run** for serverless scalability.
-   **Tools**: Git for version control, VS Code for development.

### If I had more time
1.  **Voice Mode**: Implement Audio-to-Audio capabilities so users can speak to the agent for pronunciation practice.
2.  **Spaced Repetition**: Replace the simple "Mastered" logic with a true Spaced Repetition System (SRS) algorithm (like Anki).
3.  **Multi-Language Support**: Abstract the prompts to support Spanish, French, etc.
4.  **RAG Integration**: Connect the agent to a vector database of German grammar textbooks for more authoritative explanations.
