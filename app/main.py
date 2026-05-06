import sys
import threading
import traceback

import pyperclip
from PIL import Image
from PyQt5 import QtWidgets, QtCore
from pynput import keyboard
import pystray

from app.config import (
    HOTKEY_MODIFIER_GROUPS, HOTKEY_MAIN_VK,
    CANCEL_HOTKEY_KEY, MIN_RECORDING_SEC
)
from app.recorder import Recorder
from app.gemini_client import polish_voice_prompt
from app.popup import show_popup
from app.recording_indicator import RecordingIndicator


# ── Qt signal bridge: workers → GUI thread ────────────────────────────────────
class PopupSignal(QtCore.QObject):
    show = QtCore.pyqtSignal(str)

class IndicatorSignal(QtCore.QObject):
    show = QtCore.pyqtSignal()
    hide = QtCore.pyqtSignal()



class VoicePromptApp:
    def __init__(self):
        self.recorder = Recorder()
        self.is_recording = False
        self.pressed_keys = set()
        self._hotkey_was_active = False  # For toggle edge detection
        self._cancel_was_active = False

        # Qt app — required for popup + indicator
        self.qt_app = QtWidgets.QApplication(sys.argv)
        self.qt_app.setQuitOnLastWindowClosed(False)

        # Popup signal (existing)
        self.popup_signal = PopupSignal()
        self.popup_signal.show.connect(show_popup)

        # Indicator signal (new)
        self.indicator = RecordingIndicator()
        self.indicator_signal = IndicatorSignal()
        self.indicator_signal.show.connect(self.indicator.show)
        self.indicator_signal.hide.connect(self.indicator.hide)

        # System tray
        self.tray_icon = self._build_tray()

        # Global hotkey listener
        self.listener = keyboard.Listener(
            on_press=self._on_press,
            on_release=self._on_release,
        )

    # ── Tray ──────────────────────────────────────────────────────────────────
    def _build_tray(self):
        image = Image.open("assets/icon.png")
        menu = pystray.Menu(
            pystray.MenuItem("Voice Prompt", None, enabled=False),
            pystray.MenuItem("  Toggle: Ctrl+Shift+L", None, enabled=False),
            pystray.MenuItem("  Cancel: END", None, enabled=False),
            pystray.Menu.SEPARATOR,
            pystray.MenuItem("Quit", self._quit),
        )
        return pystray.Icon("voice-prompt", image, "Voice Prompt", menu)

    def _quit(self, icon, item):
        icon.stop()
        self.listener.stop()
        QtCore.QTimer.singleShot(0, self.qt_app.quit)

    # ── Hotkey handling (TOGGLE mode) ─────────────────────────────────────────
    def _hotkey_active(self) -> bool:
        for mod_group in HOTKEY_MODIFIER_GROUPS:
            if not (mod_group & self.pressed_keys):
                return False
        for k in self.pressed_keys:
            if getattr(k, 'vk', None) == HOTKEY_MAIN_VK:
                return True
        return False
    
    def _cancel_hotkey_active(self) -> bool:
        """True if the cancel key is pressed."""
        return CANCEL_HOTKEY_KEY in self.pressed_keys

    def _on_press(self, key):
        self.pressed_keys.add(key)

        # Toggle hotkey (Ctrl+Shift+L)
        is_toggle_active = self._hotkey_active()
        if is_toggle_active and not self._hotkey_was_active:
            self._toggle_recording()
        self._hotkey_was_active = is_toggle_active

        # Cancel hotkey (Ctrl+Shift+M) — only fires while recording
        is_cancel_active = self._cancel_hotkey_active()
        if is_cancel_active and not self._cancel_was_active and self.is_recording:
            self._cancel_recording()
        self._cancel_was_active = is_cancel_active

    def _on_release(self, key):
        self.pressed_keys.discard(key)
        self._hotkey_was_active = self._hotkey_active()
        self._cancel_was_active = self._cancel_hotkey_active()

    # ── Recording toggle ──────────────────────────────────────────────────────
    def _toggle_recording(self):
        if not self.is_recording:
            # ── START ──────────────────────────────────────────────────
            try:
                self.recorder.start()
                self.is_recording = True
                self.indicator_signal.show.emit()
                print("[INFO] Recording started")
            except Exception as e:
                self.is_recording = False
                self._notify(f"❌ Mic error: {e}")
        else:
            # ── STOP ───────────────────────────────────────────────────
            self.is_recording = False
            self.indicator_signal.hide.emit()
            print("[INFO] Recording stopped — processing...")
            threading.Thread(target=self._process, daemon=True).start()

    def _cancel_recording(self):
        """Stop recording immediately and discard the audio."""
        if not self.is_recording:
            return
        self.is_recording = False
        self.indicator_signal.hide.emit()
        self.recorder.cancel()
        print("[INFO] Recording cancelled")
        self._notify("❌ Cancelled")        

    # ── Pipeline: stop recording → Gemini → clipboard → popup ─────────────────
    def _process(self):
        try:
            duration = self.recorder.stop()
            if duration < MIN_RECORDING_SEC:
                self._notify("⚠ Too short")
                return

            self._notify("⚙ Polishing...")
            polished = polish_voice_prompt()
            pyperclip.copy(polished)

            preview = polished if len(polished) <= 80 else polished[:77] + "..."
            self._notify(f"✅ Copied!\n{preview}")
        except Exception:
            traceback.print_exc()
            self._notify("❌ Error — check console")

    def _notify(self, msg: str):
        self.popup_signal.show.emit(msg)

    # ── Run ───────────────────────────────────────────────────────────────────
    def run(self):
        threading.Thread(target=self.tray_icon.run, daemon=True).start()
        self.listener.start()
        self.qt_app.exec_()


if __name__ == "__main__":
    VoicePromptApp().run()