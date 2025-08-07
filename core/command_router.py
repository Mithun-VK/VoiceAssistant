import os
import subprocess
import webbrowser

def handle_intent(intent: str, command: str) -> str:
    if intent == "web_search":
        query = command.replace("search", "").strip()
        webbrowser.open(f"https://www.duckduckgo.com/?q={query}")
        return f"🔎 Searching: {query}"

    elif intent == "shutdown":
        os.system("shutdown /s /t 1")
        return "⚠️ Shutting down system."

    elif intent == "restart":
        os.system("shutdown /r /t 1")
        return "🔄 Restarting system."

    elif intent == "open_app":
        app_name = extract_app_name(command)
        subprocess.Popen(app_name)
        return f"🚀 Opening {app_name}"

    elif intent == "close_app":
        app_name = extract_app_name(command)
        os.system(f"taskkill /f /im {app_name}")
        return f"🛑 Closed {app_name}"

    elif intent == "exit":
        return "👋 Exiting. Goodbye!"

    return "🤖 I didn’t understand the command."

def extract_app_name(command: str) -> str:
    # Very basic - extract last word
    words = command.split()
    return words[-1] + ".exe"
