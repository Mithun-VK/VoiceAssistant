import os
import webbrowser

def handle_intent(parsed):
    intent = parsed.get("intent")
    query = parsed.get("raw_text")

    if intent == "web_search":
        search_query = query.replace("search", "").replace("google", "").strip()
        webbrowser.open(f"https://www.google.com/search?q={search_query}")
        return f"Searching for '{search_query}'"

    elif intent == "open_app":
        if "notepad" in query:
            os.system("notepad")
            return "Opening Notepad"
        elif "youtube" in query:
            webbrowser.open("https://www.youtube.com")
            return "Opening YouTube"
        return "App not recognized"

    elif intent == "play_media":
        song = query.replace("play", "").strip()
        webbrowser.open(f"https://www.youtube.com/results?search_query={song}")
        return f"Playing {song} on YouTube"

    return "I'm not sure how to handle that yet."
