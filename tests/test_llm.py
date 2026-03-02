import os
from app.core.llm import generate_response

os.environ["GROQ_API_KEY"] = "your_key_here"

messages = [
    {
        "role": "system",
        "content": "You are a polite customer support assistant. Keep answers short."
    },
    {
        "role": "user",
        "content": "What is your refund policy?"
    }
]

response = generate_response(messages)

print("LLM Response:", response)