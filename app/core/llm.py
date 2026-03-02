import os
import time
from groq import Groq
from dotenv import load_dotenv

from app.utils.logger import log_stage

load_dotenv()

# --------------------------------------------------
# Client Initialization
# --------------------------------------------------

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

if not GROQ_API_KEY:
    raise ValueError("GROQ_API_KEY not set in environment")

client = Groq(api_key=GROQ_API_KEY)


MODEL_NAME = "llama-3.3-70b-versatile" # smaller, faster, cheaper than 70b-chat, and still very capable. Perfect for customer support.


# --------------------------------------------------
# Generate Response
# --------------------------------------------------

def generate_response(messages: list[dict]) -> str:
    """
    messages format:
    [
        {"role": "system", "content": "..."},
        {"role": "user", "content": "..."},
        {"role": "assistant", "content": "..."}
    ]
    """

    start_time = time.time()

    completion = client.chat.completions.create(
        model=MODEL_NAME,
        messages=messages,
        temperature=0.2,     # deterministic support tone
        max_tokens=200,
        top_p=1,
    )

    text = completion.choices[0].message.content.strip()

    latency = time.time() - start_time
    log_stage("llm_time", latency)

    return text