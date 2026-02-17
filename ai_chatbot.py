# ai_chatbot.py

import os
import requests
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Get API key
API_KEY = os.getenv("GEMINI_API_KEY")
if not API_KEY:
    raise ValueError("No API key found. Please set GEMINI_API_KEY in .env file.")

# API endpoint for Gemini 1.5 Flash (free tier)
url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent?key={API_KEY}"

def get_gemini_response(prompt):
    """Send prompt to Gemini and return the response text."""
    headers = {
        "Content-Type": "application/json"
    }
    data = {
        "contents": [
            {
                "parts": [
                    {"text": prompt}
                ]
            }
        ]
    }

    try:
        response = requests.post(url, headers=headers, json=data)
        response.raise_for_status()  # Raise an error for bad status codes
        result = response.json()
        # Extract the text from the response
        return result["candidates"][0]["content"]["parts"][0]["text"]
    except Exception as e:
        return f"Sorry, I encountered an error: {e}"

def main():
    print("AI Chatbot: Hello! I'm powered by Google Gemini. Type 'quit' to exit.")
    while True:
        user_input = input("You: ")
        if user_input.lower() in ["quit", "exit", "bye"]:
            print("AI Chatbot: Goodbye!")
            break
        response = get_gemini_response(user_input)
        print(f"AI Chatbot: {response}")

if __name__ == "__main__":
    main()