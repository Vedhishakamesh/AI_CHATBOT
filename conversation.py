import os

from dotenv import load_dotenv
from google import genai

load_dotenv()


def create_chat():
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError("GEMINI_API_KEY is not configured")

    client = genai.Client(api_key=api_key)
    return client.chats.create(model="gemini-3.5-flash-lite")


def send_message(chat, message):
    response = chat.send_message(message)
    return response.text


def run_terminal_chat():
    print("CONVERSATION PROGRAM STARTED")

    try:
        chat = create_chat()
    except RuntimeError as error:
        print(error)
        return

    print("\nWelcome to Gemini AI Chatbot!")
    print("Type 'exit' to stop.\n")

    while True:
        question = input("You: ")

        if question.lower() == "exit":
            print("Chatbot: Goodbye!")
            break

        try:
            reply = send_message(chat, question)
        except Exception as error:
            print("Chatbot: Sorry, I could not get a response.")
            print(f"Error: {error}")
            print()
            continue

        print("Chatbot:", reply)
        print()


if __name__ == "__main__":
    run_terminal_chat()
