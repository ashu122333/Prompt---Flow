import sys
import os

# Make sure Python can find the app module when launched from anywhere
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app.main import VoicePromptApp

VoicePromptApp().run()