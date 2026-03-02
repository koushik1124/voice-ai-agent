import base64
import numpy as np
from scipy.signal import resample

TWILIO_SAMPLE_RATE = 8000
WHISPER_SAMPLE_RATE = 16000
MU = 255


# --------------------------------------------------
# Base64 → raw mulaw
# --------------------------------------------------

def base64_to_mulaw(b64_string: str) -> bytes:
    return base64.b64decode(b64_string)


# --------------------------------------------------
# Mulaw → PCM16 (manual implementation)
# --------------------------------------------------

def mulaw_to_pcm16(mulaw_bytes: bytes) -> bytes:
    mu_law = np.frombuffer(mulaw_bytes, dtype=np.uint8)

    mu_law = mu_law.astype(np.float32)
    mu_law = 2 * (mu_law / 255.0) - 1.0

    magnitude = (1.0 / MU) * ((1 + MU) ** np.abs(mu_law) - 1)
    signal = np.sign(mu_law) * magnitude

    pcm = (signal * 32768.0).astype(np.int16)
    return pcm.tobytes()


# --------------------------------------------------
# PCM16 → Mulaw
# --------------------------------------------------

def pcm16_to_mulaw(pcm_bytes: bytes) -> bytes:
    pcm = np.frombuffer(pcm_bytes, dtype=np.int16).astype(np.float32)
    pcm = pcm / 32768.0

    magnitude = np.log1p(MU * np.abs(pcm)) / np.log1p(MU)
    signal = np.sign(pcm) * magnitude

    mu_law = ((signal + 1) / 2 * 255).astype(np.uint8)
    return mu_law.tobytes()


# --------------------------------------------------
# Resample 8kHz → 16kHz
# --------------------------------------------------

def resample_audio(pcm_bytes: bytes,
                   orig_rate: int = TWILIO_SAMPLE_RATE,
                   target_rate: int = WHISPER_SAMPLE_RATE) -> bytes:

    pcm_np = np.frombuffer(pcm_bytes, dtype=np.int16)

    duration = len(pcm_np) / orig_rate
    target_length = int(duration * target_rate)

    resampled = resample(pcm_np, target_length)
    resampled = np.clip(resampled, -32768, 32767)

    return resampled.astype(np.int16).tobytes()


# --------------------------------------------------
# Full Twilio → Whisper Pipeline
# --------------------------------------------------

def twilio_chunk_to_whisper_audio(b64_chunk: str) -> bytes:
    mulaw = base64_to_mulaw(b64_chunk)
    pcm8k = mulaw_to_pcm16(mulaw)
    pcm16k = resample_audio(pcm8k)
    return pcm16k


# --------------------------------------------------
# Mulaw → Base64
# --------------------------------------------------

def mulaw_to_base64(mulaw_bytes: bytes) -> str:
    return base64.b64encode(mulaw_bytes).decode("utf-8")