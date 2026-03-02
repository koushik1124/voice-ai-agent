import time

CALL_LOG = {}

def log_stage(stage_name: str, duration: float):
    CALL_LOG[stage_name] = round(duration, 3)
    print(f"[LATENCY] {stage_name}: {duration:.3f}s")

def reset_log():
    global CALL_LOG
    CALL_LOG = {}

def get_log():
    return CALL_LOG