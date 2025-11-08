import datetime
import os

def log_event(message: str):
    """Simple logger that appends events with timestamps."""
    log_dir = "logs"
    os.makedirs(log_dir, exist_ok=True)
    log_path = os.path.join(log_dir, "events.log")

    with open(log_path, "a", encoding="utf-8") as f:
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        f.write(f"[{timestamp}] {message}\n")

    print(f"[LOG] {message}")  # Also print to console for quick debugging
