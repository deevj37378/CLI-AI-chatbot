# CLI AI Chatbot

An interactive AI assistant that runs in your terminal. Powered by Groq's LLaMA 3.3 70B model. Remembers your conversation history across sessions.

## Prerequisites
- Python 3.8+
- A Groq API key (free at console.groq.com)

## Setup

1. Clone the repository
   git clone https://github.com/yourusername/CLI-chatbot.git
   cd CLI-chatbot

2. Create and activate a virtual environment
   python -m venv .venv
   .venv\Scripts\activate  # Windows
   source .venv/bin/activate  # Mac/Linux

3. Install dependencies
   pip install -r requirements.txt

4. Create a .env file in the project root
   API_KEY=your_groq_api_key_here

5. Run the chatbot
   python CLI.py

## Commands
- Type anything to chat
- `clear` — clears conversation history
- `quit` — saves history and exits

## Notes
- Conversation history is saved to history.json automatically on exit
- History persists across sessions