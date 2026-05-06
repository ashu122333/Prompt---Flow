from PyQt5 import QtWidgets, QtCore, QtGui
from app.config import POPUP_DURATION_MS, POPUP_FADE_MS


class CursorPopup(QtWidgets.QWidget):
    def __init__(self, message: str):
        super().__init__()
        self.setWindowFlags(
            QtCore.Qt.FramelessWindowHint
            | QtCore.Qt.WindowStaysOnTopHint
            | QtCore.Qt.Tool                # No taskbar entry
            | QtCore.Qt.WindowDoesNotAcceptFocus
        )
        self.setAttribute(QtCore.Qt.WA_TranslucentBackground)
        self.setAttribute(QtCore.Qt.WA_ShowWithoutActivating)

        # ── Layout & styling ───────────────────────────────────────────
        label = QtWidgets.QLabel(message)
        label.setStyleSheet("""
            QLabel {
                background-color: rgba(30, 30, 30, 230);
                color: #4ade80;
                font-family: 'Segoe UI', sans-serif;
                font-size: 13px;
                font-weight: 500;
                padding: 10px 16px;
                border-radius: 10px;
                border: 1px solid rgba(74, 222, 128, 0.3);
            }
        """)

        layout = QtWidgets.QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.addWidget(label)

        # ── Position near cursor ───────────────────────────────────────
        cursor_pos = QtGui.QCursor.pos()
        self.adjustSize()
        # Offset so popup doesn't overlap cursor
        self.move(cursor_pos.x() + 15, cursor_pos.y() + 15)

        # ── Fade-out animation ─────────────────────────────────────────
        self._effect = QtWidgets.QGraphicsOpacityEffect(self)
        self.setGraphicsEffect(self._effect)
        self._effect.setOpacity(1.0)

        self._anim = QtCore.QPropertyAnimation(self._effect, b"opacity")
        self._anim.setDuration(POPUP_FADE_MS)
        self._anim.setStartValue(1.0)
        self._anim.setEndValue(0.0)
        self._anim.finished.connect(self.close)

        # Start fade-out after duration
        QtCore.QTimer.singleShot(POPUP_DURATION_MS, self._anim.start)


def show_popup(message: str):
    """Shows a floating popup near the cursor. Must be called from Qt thread."""
    popup = CursorPopup(message)
    popup.show()
    # Keep a reference so it isn't garbage collected
    show_popup._active = popup