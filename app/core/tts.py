import os
import subprocess
import threading
import time

from app.utils.audio import pcm16_to_mulaw, mulaw_to_base64
from app.utils.logger import log_stage


BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
MODEL_PATH = os.path.join(BASE_DIR, "models", "en_US-lessac-low.onnx")


print("Starting persistent Piper process...")

piper_process = subprocess.Popen(
    ["piper", "--model", MODEL_PATH, "--output-raw"],
    stdin=subprocess.PIPE,
    stdout=subprocess.PIPE,
    stderr=subprocess.PIPE,
    bufsize=0
)

print("Piper ready.")


lock = threading.Lock()


def synthesize(text: str) -> str:
    start_time = time.time()

    with lock:
        piper_process.stdin.write(text.encode() + b"\n")
        piper_process.stdin.flush()

        # Read raw PCM (blocking)
        # Piper sends WAV-sized chunks — read available
        pcm_data = piper_process.stdout.read(32000)  # approx chunk size

    mulaw_bytes = pcm16_to_mulaw(pcm_data)
    b64_audio = mulaw_to_base64(mulaw_bytes)

    log_stage("tts_time", time.time() - start_time)

    return b64_audio