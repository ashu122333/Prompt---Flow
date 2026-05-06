import math
from PyQt5 import QtWidgets, QtCore, QtGui


# ── Colors (tweak freely) ────────────────────────────────────────────────────
BG_COLOR = QtGui.QColor(20, 20, 20, 230)         # Dark background
BORDER_COLOR = QtGui.QColor(74, 222, 128, 180)   # Green border
MIC_COLOR = QtGui.QColor(74, 222, 128)           # Mic body
DOT_COLOR_RGB = (239, 68, 68)                    # Red recording dot

SIZE = 50                # Widget width/height in pixels
CURSOR_OFFSET = (18, 18) # Offset from cursor (x, y)


class RecordingIndicator(QtWidgets.QWidget):
    """A small frameless widget that follows the cursor with a pulsing mic icon."""

    def __init__(self):
        super().__init__()

        # Frameless, always-on-top, no taskbar entry, no focus stealing
        self.setWindowFlags(
            QtCore.Qt.FramelessWindowHint
            | QtCore.Qt.WindowStaysOnTopHint
            | QtCore.Qt.Tool
            | QtCore.Qt.WindowDoesNotAcceptFocus
        )
        self.setAttribute(QtCore.Qt.WA_TranslucentBackground)
        self.setAttribute(QtCore.Qt.WA_ShowWithoutActivating)
        self.setAttribute(QtCore.Qt.WA_TransparentForMouseEvents)  # Click-through

        self.setFixedSize(SIZE, SIZE)

        # Pulse state (sine wave for smooth in-out)
        self._phase = 0.0

        # Timers — created but not started until show()
        self._follow_timer = QtCore.QTimer(self)
        self._follow_timer.timeout.connect(self._follow_cursor)

        self._pulse_timer = QtCore.QTimer(self)
        self._pulse_timer.timeout.connect(self._update_pulse)

    # ── Lifecycle ────────────────────────────────────────────────────────────
    def showEvent(self, event):
        self._follow_timer.start(16)   # ~60fps cursor tracking
        self._pulse_timer.start(30)    # ~33fps pulse animation
        super().showEvent(event)

    def hideEvent(self, event):
        self._follow_timer.stop()
        self._pulse_timer.stop()
        super().hideEvent(event)

    # ── Cursor following ─────────────────────────────────────────────────────
    def _follow_cursor(self):
        pos = QtGui.QCursor.pos()
        self.move(pos.x() + CURSOR_OFFSET[0], pos.y() + CURSOR_OFFSET[1])

    # ── Pulse animation ──────────────────────────────────────────────────────
    def _update_pulse(self):
        self._phase += 0.15
        self.update()  # Triggers paintEvent

    # ── Drawing ──────────────────────────────────────────────────────────────
    def paintEvent(self, event):
        # Pulse value: 0.0 → 1.0 → 0.0 (smooth)
        pulse = (math.sin(self._phase) + 1) / 2

        p = QtGui.QPainter(self)
        p.setRenderHint(QtGui.QPainter.Antialiasing)

        # Background circle
        p.setBrush(BG_COLOR)
        p.setPen(QtGui.QPen(BORDER_COLOR, 1))
        p.drawEllipse(2, 2, SIZE - 4, SIZE - 4)

        # Mic body (rounded rect)
        p.setBrush(MIC_COLOR)
        p.setPen(QtCore.Qt.NoPen)
        mic_x, mic_y, mic_w, mic_h = 21, 14, 8, 16
        p.drawRoundedRect(mic_x, mic_y, mic_w, mic_h, 4, 4)

        # Mic stand (U-shape under the body)
        p.setPen(QtGui.QPen(MIC_COLOR, 2, QtCore.Qt.SolidLine, QtCore.Qt.RoundCap))
        p.drawArc(17, 24, 16, 14, 180 * 16, 180 * 16)  # Half-circle
        p.drawLine(25, 38, 25, 42)                      # Stand neck
        p.drawLine(20, 42, 30, 42)                      # Stand base

        # Pulsing red recording dot (top-right corner)
        radius = 4 + (pulse * 2.5)
        alpha = int(180 + (pulse * 75))
        r, g, b = DOT_COLOR_RGB
        p.setBrush(QtGui.QColor(r, g, b, alpha))
        p.setPen(QtCore.Qt.NoPen)
        p.drawEllipse(QtCore.QPointF(36, 14), radius, radius)

        p.end()