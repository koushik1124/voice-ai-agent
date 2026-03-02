import librosa
import numpy as np
from app.core.stt import transcribe

# 1. Load the file and force it to 16kHz and Mono automatically
# librosa handles the math of resampling for you.
audio, sr = librosa.load("tests/assets/sample.wav", sr=16000, mono=True)

print(f"Loaded audio at {sr}Hz, Mono")

# 2. Convert float32 (librosa default) to PCM16
pcm16 = (audio * 32767).astype(np.int16).tobytes()

# 3. Transcribe
print("Transcribing...")
text = transcribe(pcm16)

print("-" * 20)
print("Transcription:", text)
print("-" * 20)