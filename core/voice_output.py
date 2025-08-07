# core/voice_output.py

import pyttsx3
import threading

# Initialize voice engine once
engine = pyttsx3.init()

# Optional: Configure voice, rate, and volume
engine.setProperty('rate', 170)
engine.setProperty('volume', 1.0)
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[0].id)

# Create a lock for thread-safe speaking
speak_lock = threading.Lock()

def speak(text):
    print(f"🗣️ Assistant: {text}")
    with speak_lock:
        engine.say(text)
        engine.runAndWait()
