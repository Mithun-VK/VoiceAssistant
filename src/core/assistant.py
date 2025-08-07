import time

def run_assistant(callback):
    # Simulated assistant behavior
    messages = [
        "Systems Online.",
        "Scanning environment...",
        "Voice channel active.",
        "Ready for command input."
    ]

    for msg in messages:
        callback(msg)
        time.sleep(2)
