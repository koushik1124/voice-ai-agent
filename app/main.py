# app/main.py

from fastapi import FastAPI
from dotenv import load_dotenv

from app.telephony.twilio_handler import router as twilio_router

# Load environment variables
load_dotenv()

app = FastAPI(
    title="Voice AI Agent",
    description="Real-time AI customer support agent",
    version="1.0.0"
)

# Include Twilio routes
app.include_router(twilio_router)


@app.get("/")
def health_check():
    return {"status": "Voice AI Agent running"}