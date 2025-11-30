# German Tutor Agent - Capstone Project

## 🎯 Problem Statement
Learning a new language like German can be daunting. Students often struggle with:
-   **Lack of conversational practice**: Textbooks don't talk back.
-   **Boring vocabulary drills**: Static lists are hard to memorize.
-   **Inconsistent progress**: It's easy to lose motivation without tracking.

## 💡 Solution: German Tutor AI
This project is an AI-powered "Concierge Agent" for language learners. It provides:
1.  **Personalized Tutor**: An intelligent agent (powered by Gemini 2.5) that corrects grammar and holds conversations.
2.  **Dynamic Flashcards**: An agent that generates custom study materials on demand.
3.  **Gamified Progress**: Tracks daily streaks and mastery to keep learners engaged.

## 🏗️ Architecture
The application is built using a **Multi-Agent System**:
-   **Frontend**: HTML5, CSS3 (Glassmorphism design), Vanilla JavaScript.
-   **Backend**: Python FastAPI.
-   **Agents**:
    -   `TutorAgent`: Handles conversational logic using `gemini-2.5-flash-preview-09-2025`.
    -   `FlashcardAgent`: Generates structured JSON data for flashcards.
-   **Memory**: `InMemorySessionService` with JSON persistence for tracking sessions and progress.

## 🚀 How to Run

### Prerequisites
-   Python 3.8+
-   Google Gemini API Key

### Installation
1.  Clone the repository.
2.  Install dependencies:
    ```bash
    pip install -r requirements.txt
    ```

### Running the App
1.  Set your API key:
    -   **Windows (PowerShell)**: `$env:GOOGLE_API_KEY='your_key'`
    -   **Mac/Linux**: `export GOOGLE_API_KEY='your_key'`
2.  Start the server:
    ```bash
    python main.py
    ```
3.  Open your browser at `http://localhost:8001`.

# German Tutor Agent - Capstone Project

## 🎯 Problem Statement
Learning a new language like German can be daunting. Students often struggle with:
-   **Lack of conversational practice**: Textbooks don't talk back.
-   **Boring vocabulary drills**: Static lists are hard to memorize.
-   **Inconsistent progress**: It's easy to lose motivation without tracking.

## 💡 Solution: German Tutor AI
This project is an AI-powered "Concierge Agent" for language learners. It provides:
1.  **Personalized Tutor**: An intelligent agent (powered by Gemini 2.5) that corrects grammar and holds conversations.
2.  **Dynamic Flashcards**: An agent that generates custom study materials on demand.
3.  **Gamified Progress**: Tracks daily streaks and mastery to keep learners engaged.

## 🏗️ Architecture
The application is built using a **Multi-Agent System**:
-   **Frontend**: HTML5, CSS3 (Glassmorphism design), Vanilla JavaScript.
-   **Backend**: Python FastAPI.
-   **Agents**:
    -   `TutorAgent`: Handles conversational logic using `gemini-2.5-flash-preview-09-2025`.
    -   `FlashcardAgent`: Generates structured JSON data for flashcards.
-   **Memory**: `InMemorySessionService` with JSON persistence for tracking sessions and progress.

## 🚀 How to Run

### Prerequisites
-   Python 3.8+
-   Google Gemini API Key

### Installation
1.  Clone the repository.
2.  Install dependencies:
    ```bash
    pip install -r requirements.txt
    ```

### Running the App
1.  Set your API key:
    -   **Windows (PowerShell)**: `$env:GOOGLE_API_KEY='your_key'`
    -   **Mac/Linux**: `export GOOGLE_API_KEY='your_key'`
2.  Start the server:
    ```bash
    python main.py
    ```
3.  Open your browser at `http://localhost:8001`.

## 🤖 Key Concepts Applied
1.  **Multi-Agent System**: Separate agents for tutoring and content generation.
2.  **Tools & MCP**: Integration with Google's Generative AI tools.
3.  **Sessions & Memory**: Persistent tracking of user state and learning progress.

## 📸 Screenshots
![alt text](assets/image.png)

![alt text](assets/image-1.png)

![alt text](assets/image-2.png)

![alt text](assets/image-3.png)