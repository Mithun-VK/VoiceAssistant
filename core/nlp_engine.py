import spacy

nlp = spacy.load("en_core_web_sm")

INTENT_KEYWORDS = {
    "web_search": ["search", "google", "look up"],
    "open_app": ["open", "start"],
    "play_media": ["play", "listen to"],
}

def process_command(text):
    doc = nlp(text.lower())
    intent = "unknown"
    for token in doc:
        for key, keywords in INTENT_KEYWORDS.items():
            if token.lemma_ in keywords:
                intent = key
                break
    return {"intent": intent, "raw_text": text.strip()}