# modules/web_search.py

import webbrowser
import wikipedia
from core.voice_output import speak
from urllib.parse import quote

def handle_web_search(command):
    command = command.lower().strip()

    def extract_query(phrase_list):
        for phrase in phrase_list:
            if phrase in command:
                return command.replace(phrase, "").strip()
        return ""

    # 📘 Wikipedia
    if any(kw in command for kw in ["search wikipedia for", "tell me about"]):
        query = extract_query(["search wikipedia for", "tell me about"])
        if not query:
            speak("What topic should I search on Wikipedia?")
            return
        speak(f"Searching Wikipedia for {query}")
        try:
            summary = wikipedia.summary(query, sentences=2)
            speak(summary)
        except Exception:
            speak("Sorry, I couldn't find detailed information on that. Let me try Google instead.")
            webbrowser.open(f"https://www.google.com/search?q={quote(query)}")

    # 🔍 Google Search
    elif "google" in command or "search for" in command:
        query = extract_query(["search for", "google", "search google for"])
        if not query:
            speak("What should I search for?")
            return
        speak(f"Searching Google for {query}")
        webbrowser.open(f"https://www.google.com/search?q={quote(query)}")

    # 📺 YouTube Play
    elif "youtube" in command or "play" in command:
        query = extract_query([
            "search youtube for", "play youtube video on",
            "play on youtube", "play in youtube", "play"
        ])
        if not query:
            speak("What should I play on YouTube?")
            return
        speak(f"Playing {query} on YouTube")
        webbrowser.open(f"https://www.youtube.com/results?search_query={quote(query)}")

    else:
        speak("I didn't catch what to search for. Please try again.")
