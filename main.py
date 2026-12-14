```python
from google import genai
from google.colab import userdata

api_key = userdata.get("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

chat = client.chats.create(
    model="gemini-3.5-flash-lite"
)

print("Welcome to Gemini AI Chatbot!")
print("Type 'exit' to stop.")

while True:
    question = input("You: ")

    if question.lower() == "exit":
        print("Chatbot: Goodbye!")
        break

    response = chat.send_message(question)

    print("Chatbot:", response.text)
```

