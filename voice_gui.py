import sys
import threading
import webbrowser
import speech_recognition as sr
import pyttsx3
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QLabel, QGraphicsDropShadowEffect
from PyQt5.QtCore import Qt, QTimer
from PyQt5.QtGui import QFont, QPalette, QColor

from core.nlp_engine import process_command
from core.intent_handlers import handle_intent


class VoiceAssistantGUI(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("🧠 AURA - Voice Assistant")
        self.setGeometry(100, 100, 600, 200)
        self.init_ui()
        self.setStyleSheet(self.neon_style())

        self.engine = pyttsx3.init()
        self.recognizer = sr.Recognizer()
        self.running = True

        threading.Thread(target=self.listen_loop, daemon=True).start()

    def init_ui(self):
        layout = QVBoxLayout()
        self.label = QLabel("🎤 Initializing AURA...", self)
        self.label.setAlignment(Qt.AlignCenter)

        # Apply futuristic font and glowing effect
        self.label.setFont(QFont("Consolas", 16, QFont.Bold))

        glow = QGraphicsDropShadowEffect()
        glow.setBlurRadius(40)
        glow.setColor(QColor(0, 255, 255))  # Neon blue
        glow.setOffset(0)
        self.label.setGraphicsEffect(glow)

        layout.addWidget(self.label)
        self.setLayout(layout)

    def neon_style(self):
        return """
        QWidget {
            background-color: #0d0d0d;
        }
        QLabel {
            color: #00f7ff;
            border: 2px solid #00f7ff;
            border-radius: 15px;
            padding: 20px;
            background-color: #1a1a1a;
        }
        """

    def listen_loop(self):
        with sr.Microphone() as source:
            self.recognizer.adjust_for_ambient_noise(source)
            while self.running:
                try:
                    audio = self.recognizer.listen(source)
                    query = self.recognizer.recognize_google(audio)
                    self.label.setText(f"👤 You: {query}")

                    parsed = process_command(query)
                    self.respond(parsed)

                except sr.UnknownValueError:
                    self.label.setText("❌ Could not understand audio")
                except Exception as e:
                    self.label.setText(f"⚠️ Error: {e}")

    def respond(self, parsed):
        response = handle_intent(parsed)
        self.label.setText(f"🤖 AURA: {response}")
        self.engine.say(response)
        self.engine.runAndWait()

    def run(self):
        self.show()
        sys.exit(QApplication(sys.argv).exec_())


if __name__ == "__main__":
    app = QApplication(sys.argv)
    aura = VoiceAssistantGUI()
    aura.run()
