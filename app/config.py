import os
from dotenv import load_dotenv
from pynput import keyboard

load_dotenv()

# ── API ───────────────────────────────────────────────────────────────────────
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
GEMINI_MODEL = "gemini-3-flash-preview"

# ── Hotkey ────────────────────────────────────────────────────────────────────
# Use virtual key codes — they're stable regardless of modifiers
# Common VKs: L=76, K=75, J=74, Space=32
# Full list: https://learn.microsoft.com/en-us/windows/win32/inputdev/virtual-key-codes
HOTKEY_MAIN_VK = 76   # 'L' key

# Accept left OR right variant of each modifier
HOTKEY_MODIFIER_GROUPS = [
    {keyboard.Key.ctrl_l, keyboard.Key.ctrl_r, keyboard.Key.ctrl},
    {keyboard.Key.shift_l, keyboard.Key.shift_r, keyboard.Key.shift},
]

# ── Cancel hotkey ─────────────────────────────────────────────────────────────
# Use a pynput Key enum directly — works for any special key.
# Easy alternatives: Key.esc, Key.f12, Key.delete, Key.home, Key.page_down
CANCEL_HOTKEY_KEY = keyboard.Key.end
# ── Audio ─────────────────────────────────────────────────────────────────────
SAMPLE_RATE = 16000
AUDIO_FILE = "temp_recording.wav"
MIN_RECORDING_SEC = 0.4   # Ignore accidental taps shorter than this

# ── Prompt enhancement instruction ────────────────────────────────────────────
SYSTEM_PROMPT = (
    "You are a prompt polisher. The user dictated a prompt via voice. "
    "Your job: fix grammar, punctuation, and sentence structure ONLY. "
    "DO NOT expand, add context, change meaning, or add new information. "
    "Keep the user's intent and length roughly the same. "
    "Return ONLY the polished prompt — no preamble, no explanation, no quotes."
)

# ── Popup ─────────────────────────────────────────────────────────────────────
POPUP_DURATION_MS = 2000   # How long popup stays visible
POPUP_FADE_MS = 400        # Fade-out duration