import numpy as np
from app.utils.audio import (
    pcm16_to_mulaw,
    mulaw_to_pcm16,
    resample_audio,
)

# Generate 1 second of fake 8kHz sine wave
sample_rate = 8000
t = np.linspace(0, 1, sample_rate, False)
tone = 0.5 * np.sin(2 * np.pi * 440 * t)

pcm16 = (tone * 32767).astype(np.int16).tobytes()

# Convert PCM → Mulaw → PCM
mulaw = pcm16_to_mulaw(pcm16)
decoded_pcm = mulaw_to_pcm16(mulaw)

# Resample 8kHz → 16kHz
resampled = resample_audio(decoded_pcm)

print("Original PCM length:", len(pcm16))
print("Mulaw length:", len(mulaw))
print("Decoded PCM length:", len(decoded_pcm))
print("Resampled length:", len(resampled))

print("Audio layer test completed successfully.")