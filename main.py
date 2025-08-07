import argparse
import sys
from PyQt5.QtWidgets import QApplication

from voice_gui import VoiceAssistantGUI

def run_gui():
    app = QApplication(sys.argv)
    gui = VoiceAssistantGUI()
    gui.show()
    sys.exit(app.exec_())

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Run AURA - Voice Assistant")
    parser.add_argument('--gui', action='store_true', help="Launch the GUI version")
    parser.add_argument('--cli', action='store_true', help="Launch the CLI version (coming soon)")

    args = parser.parse_args()

    if args.gui:
        run_gui()
    elif args.cli:
        print("CLI mode is under development.")
    else:
        print("Please use --gui to launch the assistant.")
