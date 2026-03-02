import json
import os

from app.core.llm import generate_response
from app.memory.conversation import ConversationMemory


# --------------------------------------------------
# Load Prompts & FAQ
# --------------------------------------------------

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))

SYSTEM_PROMPT_PATH = os.path.join(BASE_DIR, "prompts", "system_prompt.txt")
ESCALATION_PROMPT_PATH = os.path.join(BASE_DIR, "prompts", "escalation_prompt.txt")
FAQ_PATH = os.path.join(BASE_DIR, "prompts", "faq.json")


def load_text(path):
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


def load_faq():
    with open(FAQ_PATH, "r", encoding="utf-8") as f:
        return json.load(f)


SYSTEM_PROMPT = load_text(SYSTEM_PROMPT_PATH)
ESCALATION_PROMPT = load_text(ESCALATION_PROMPT_PATH)
FAQ_DATA = load_faq()


# --------------------------------------------------
# Escalation Detection
# --------------------------------------------------

ESCALATION_KEYWORDS = [
    "speak to a human",
    "human representative",
    "real person",
    "manager",
    "supervisor",
    "transfer me",
    "escalate this",
    "complaint",
    "legal action",
    "lawyer"
]


def check_escalation(user_text: str) -> bool:
    text = user_text.lower()

    for phrase in ESCALATION_KEYWORDS:
        if phrase in text:
            return True

    return False


# --------------------------------------------------
# Inject FAQ Context
# --------------------------------------------------

def build_faq_context() -> str:
    context = "Here are some known FAQs:\n"
    for item in FAQ_DATA:
        context += f"Q: {item['question']}\nA: {item['answer']}\n\n"
    return context


# --------------------------------------------------
# Main Agent Handler
# --------------------------------------------------

class CustomerSupportAgent:
    def __init__(self):
        faq_context = build_faq_context()
        full_system_prompt = SYSTEM_PROMPT + "\n\n" + faq_context
        self.memory = ConversationMemory(full_system_prompt)

    def handle_user_input(self, user_text: str):
        # Add user message
        self.memory.add_user_message(user_text)

        # Check escalation BEFORE calling LLM
        escalate = check_escalation(user_text)

        if escalate:
            return {
                "response_text": ESCALATION_PROMPT,
                "escalate": True
            }

        # Generate AI response
        messages = self.memory.get_messages()
        response = generate_response(messages)

        # Store assistant response
        self.memory.add_assistant_message(response)

        return {
            "response_text": response,
            "escalate": False
        }