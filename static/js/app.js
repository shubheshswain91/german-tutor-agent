// State
let sessionId = "user_session_" + Math.random().toString(36).substr(2, 9);
let currentFlashcards = [];
let currentCardIndex = 0;

// Initialization
document.addEventListener('DOMContentLoaded', () => {
    updateProgress();
});

// Navigation
function switchView(viewName) {
    // Update nav items
    document.querySelectorAll('.nav-item').forEach(item => {
        item.classList.remove('active');
        if (item.innerText.toLowerCase().includes(viewName)) {
            item.classList.add('active');
        }
    });

    // Update views
    document.querySelectorAll('.view-section').forEach(section => {
        section.classList.remove('active');
    });
    document.getElementById(`${viewName}-view`).classList.add('active');
}

// Chat Logic
async function sendMessage() {
    const input = document.getElementById('chat-input');
    const message = input.value.trim();
    if (!message) return;

    // Add user message
    addMessage(message, 'user');
    input.value = '';

    try {
        const response = await fetch('/api/chat', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ session_id: sessionId, message: message })
        });
        const data = await response.json();
        addMessage(data.response, 'model');
        updateProgress();
    } catch (error) {
        console.error('Error:', error);
        addMessage("Sorry, I encountered an error.", 'model');
    }
}

function addMessage(text, role) {
    const container = document.getElementById('chat-messages');
    const div = document.createElement('div');
    div.className = `message ${role}`;
    // Simple markdown parsing for bold text
    div.innerHTML = text.replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>').replace(/\n/g, '<br>');
    container.appendChild(div);
    container.scrollTop = container.scrollHeight;
}

function handleEnter(event) {
    if (event.key === 'Enter') {
        sendMessage();
    }
}

// Flashcard Logic
async function generateFlashcards() {
    const topic = document.getElementById('topic-input').value.trim() || "General";
    
    try {
        const response = await fetch('/api/flashcards', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ session_id: sessionId, topic: topic })
        });
        currentFlashcards = await response.json();
        currentCardIndex = 0;
        
        if (currentFlashcards.length > 0) {
            showCard(0);
            document.getElementById('card-actions').style.display = 'flex';
        }
    } catch (error) {
        console.error('Error generating cards:', error);
    }
}

function showCard(index) {
    if (index >= currentFlashcards.length) {
        // Finished set
        document.querySelector('.card-front .card-text').innerText = "Set Complete!";
        document.querySelector('.card-front .card-subtext').innerText = "Generate more to continue";
        document.querySelector('.card-back .card-text').innerText = "";
        document.getElementById('card-actions').style.display = 'none';
        return;
    }

    const card = currentFlashcards[index];
    const cardEl = document.getElementById('current-card');
    
    // Reset flip
    cardEl.classList.remove('is-flipped');
    
    // Update content with small delay to allow flip reset if needed
    setTimeout(() => {
        document.querySelector('.card-front .card-text').innerText = card.front;
        document.querySelector('.card-front .card-subtext').innerText = card.topic;
        document.querySelector('.card-back .card-text').innerText = card.back;
        document.querySelector('.card-back .card-subtext').innerText = "English";
        document.getElementById('card-counter').innerText = `Card ${index + 1} of ${currentFlashcards.length}`;
    }, 200);
}

function flipCard() {
    document.getElementById('current-card').classList.toggle('is-flipped');
}

async function markCard(mastered) {
    try {
        await fetch('/api/flashcards/result', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ 
                session_id: sessionId, 
                card_index: currentCardIndex, 
                mastered: mastered 
            })
        });
        
        updateProgress();
        currentCardIndex++;
        showCard(currentCardIndex);
    } catch (error) {
        console.error('Error submitting result:', error);
    }
}

// Progress
async function updateProgress() {
    try {
        const response = await fetch(`/api/progress/${sessionId}`);
        const data = await response.json();
        document.getElementById('streak-display').innerText = `${data.streak} Days`;
        document.getElementById('mastered-display').innerText = `${data.flashcards_mastered} Cards`;
    } catch (error) {
        console.error('Error fetching progress:', error);
    }
}
