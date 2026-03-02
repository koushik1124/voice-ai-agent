from fastapi import APIRouter, Request
from fastapi.responses import Response
from twilio.twiml.voice_response import VoiceResponse

from app.agents.customer_support import CustomerSupportAgent

router = APIRouter()

agent = CustomerSupportAgent()


@router.post("/voice")
async def voice_webhook(request: Request):
    form_data = await request.form()
    user_input = form_data.get("SpeechResult", "")

    response = VoiceResponse()

    if not user_input:
        response.say("Hello. How can I help you today?")
        response.gather(input="speech", action="/voice", method="POST")
        return Response(content=str(response), media_type="application/xml")

    result = agent.handle_user_input(user_input)

    if result["escalate"]:
        response.say(result["response_text"])
        response.dial("+91XXXXXXXXXX")  # your human agent number
    else:
        response.say(result["response_text"])
        response.gather(input="speech", action="/voice", method="POST")

    return Response(content=str(response), media_type="application/xml")