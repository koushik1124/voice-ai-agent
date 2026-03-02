from app.core.tts import synthesize

audio_b64 = synthesize("Hello, this is a test of the voice AI agent.")

print("Generated base64 length:", len(audio_b64))