import numpy as np
import sounddevice as sd
from scipy.io.wavfile import write
from app.config import SAMPLE_RATE, AUDIO_FILE


class Recorder:
    """Push-to-talk recorder. start() begins capture, stop() saves to WAV."""

    def __init__(self):
        self._stream = None
        self._frames = []

    def start(self):
        self._frames = []

        def callback(indata, frames, time_info, status):
            self._frames.append(indata.copy())

        self._stream = sd.InputStream(
            samplerate=SAMPLE_RATE,
            channels=1,
            dtype="int16",
            callback=callback,
        )
        self._stream.start()

    def stop(self) -> float:
        """Stops recording, saves WAV, returns duration in seconds."""
        if self._stream is None:
            return 0.0

        self._stream.stop()
        self._stream.close()
        self._stream = None

        if not self._frames:
            return 0.0

        audio = np.concatenate(self._frames, axis=0)
        write(AUDIO_FILE, SAMPLE_RATE, audio)
        return len(audio) / SAMPLE_RATE
    
    def cancel(self):
        """Stop recording and discard buffered audio without writing to disk."""
        if self._stream is None:
            return
        self._stream.stop()
        self._stream.close()
        self._stream = None
        self._frames = []