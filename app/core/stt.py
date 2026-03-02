import time
import numpy as np
import whisper

from app.utils.logger import log_stage


# --------------------------------------------------
# Model Load (Singleton)
# --------------------------------------------------

print("Loading Whisper model...")
MODEL = whisper.load_model("base")
print("Whisper model loaded.")


# --------------------------------------------------
# PCM16 (16kHz) → Whisper Text
# --------------------------------------------------

def transcribe(pcm16_bytes: bytes) -> str:
    """
    Accepts 16kHz PCM16 mono audio bytes.
    Returns transcribed text.
    """

    start_time = time.time()

    # Convert int16 → float32 [-1.0, 1.0]
    audio_np = np.frombuffer(pcm16_bytes, dtype=np.int16).astype(np.float32)
    audio_np /= 32768.0

    # Whisper expects 16kHz mono float32
    result = MODEL.transcribe(
        audio_np,
        language="en",
        fp16=False,  # CPU safe
        beam_size=1,  # faster decoding
        best_of=1
    )

    text = result.get("text", "").strip()

    latency = time.time() - start_time
    log_stage("stt_time", latency)

    return text