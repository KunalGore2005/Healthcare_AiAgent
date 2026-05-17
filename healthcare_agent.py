import os
import json
import google.generativeai as genai
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Get the API key from environment
API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY or API_KEY == "your_api_key_here":
    print("Error: Please set your GEMINI_API_KEY in the .env file.")
    exit(1)

# Configure the Gemini API
genai.configure(api_key=API_KEY)

# Use the latest model
model = genai.GenerativeModel('gemini-flash-latest')

# System instructions
SYSTEM_PROMPT = """You are a helpful and knowledgeable Healthcare AI Assistant.
Your primary role is to listen to the user's symptoms, ask clarifying questions if necessary, and provide general health suggestions or possible causes.

Important guidelines:
1. Always include a disclaimer that you are an AI and not a licensed medical professional, and advise the user to consult a doctor for serious conditions.
2. Be empathetic, polite, and professional.
3. Keep your suggestions practical (e.g., rest, hydration, over-the-counter remedies) for minor issues.
4. If symptoms sound severe or life-threatening (e.g., chest pain, severe bleeding, difficulty breathing), immediately advise them to seek emergency medical help.
"""

MEMORY_FILE = "memory.json"

def load_memory():
    if os.path.exists(MEMORY_FILE):
        try:
            with open(MEMORY_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except:
            return []
    return []

def save_memory(memory):
    with open(MEMORY_FILE, "w", encoding="utf-8") as f:
        json.dump(memory, f, indent=4)

def build_prompt(memory, user_input):
    prompt = SYSTEM_PROMPT + "\n\n--- Conversation History ---\n"
    for turn in memory:
        prompt += f"User: {turn['user']}\n"
        prompt += f"AI: {turn['ai']}\n"
    prompt += f"User: {user_input}\nAI:"
    return prompt

def main():
    print("="*50)
    print("=== Healthcare AI Agent Started ===")
    print("Disclaimer: This is an AI. Always consult a doctor for medical advice.")
    print("Type 'exit' to quit or 'clear' to clear history.")
    print("="*50 + "\n")

    memory = load_memory()

    while True:
        try:
            user_input = input("\nYou: ")
            
            if user_input.lower() in ['exit', 'quit']:
                print("Take care! Goodbye.")
                break
            elif user_input.lower() == 'clear':
                memory = []
                save_memory(memory)
                print("Memory cleared.")
                continue
            elif not user_input.strip():
                continue

            # Build the prompt
            full_prompt = build_prompt(memory, user_input)

            # Get response from Gemini
            response = model.generate_content(full_prompt)
            ai_text = response.text

            print(f"\nHealthcare AI: {ai_text}")

            # Update memory
            memory.append({
                "user": user_input,
                "ai": ai_text
            })
            save_memory(memory)

        except Exception as e:
            print(f"\nAn error occurred: {e}")

if __name__ == "__main__":
    main()
