from dotenv import load_dotenv
import os
import requests
import json

load_dotenv()

api_key = os.getenv("API_KEY")


url = "https://api.groq.com/openai/v1/chat/completions"

headers = {
    "Content-Type": "application/json",
    "Authorization": f"Bearer {api_key}"
}

messages = []

HISTORY_FILE = "history.json"

def load_history():
    if os.path.exists(HISTORY_FILE):
        with open(HISTORY_FILE, "r") as file:
            return json.load(file)
        
    else:
       return []
    
def save_history():
    with open(HISTORY_FILE, "w") as file:
        return json.dump(messages, file)
            
       

messages = load_history()
# Add system prompt if history is empty (fresh session)
if not messages:
    messages.append({
        "role": "system",
        "content": "You are a helpful assistant. Respond in plain text only. No markdown, no bullet points with *, no bold with **, no headers. Just clean readable sentences."
    })


while True:
    user_prompt = input("What's on your mind: ")

    if user_prompt == "quit":
        save_history()
        break

    if user_prompt == "clear":
        messages = []
        os.remove(HISTORY_FILE)
        continue

    messages.append({
        "role": "user",
        "content": user_prompt
    })

    payload = {
        "model": "llama-3.3-70b-versatile",
        "messages": messages
    }

    response = requests.post(url, headers=headers, json=payload)
    data = response.json()

    if response.status_code == 200:
        feedback = data["choices"][0]["message"]["content"]
        messages.append({
            "role": "assistant",
            "content": feedback
        })
        print(f"Assistant: {feedback}")
    else:
        print(data)

