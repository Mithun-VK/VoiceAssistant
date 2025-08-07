import os
import json
import subprocess
from core.voice_output import speak

# Load app paths dynamically from config
with open("config/app_paths.json", "r") as f:
    APP_PATHS = json.load(f)

def handle_system_command(command):
    command = command.lower()

    if "shutdown" in command:
        speak("Shutting down the system.")
        os.system("shutdown /s /t 1")

    elif "restart" in command:
        speak("Restarting the system.")
        os.system("shutdown /r /t 1")

    elif "open" in command:
        found = False
        for app_name in APP_PATHS:
            if app_name in command:
                path = APP_PATHS[app_name]
                speak(f"Opening {app_name}.")
                os.startfile(path)
                found = True
                break
        if not found:
            speak("I can't open that application yet.")

    elif "close" in command:
        if "notepad" in command:
            speak("Closing Notepad.")
            os.system("taskkill /f /im notepad.exe")
        else:
            speak("I can't close that application yet.")

    else:
        speak("System command not recognized.")
