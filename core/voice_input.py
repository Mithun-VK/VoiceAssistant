import speech_recognition as sr

def listen_command(timeout=5, phrase_time_limit=10):
    recognizer = sr.Recognizer()

    with sr.Microphone() as source:
        print("🎤 Listening...")
        recognizer.adjust_for_ambient_noise(source, duration=1)

        try:
            audio = recognizer.listen(source, timeout=timeout, phrase_time_limit=phrase_time_limit)
        except sr.WaitTimeoutError:
            print("⏰ Listening timed out while waiting for speech.")
            return None

    try:
        command = recognizer.recognize_google(audio)
        print(f"🔈 You said: {command}")
        return command.lower().strip()

    except sr.UnknownValueError:
        print("❌ Could not understand the audio.")
    except sr.RequestError:
        print("❌ API unavailable or network issue.")
    
    return None
