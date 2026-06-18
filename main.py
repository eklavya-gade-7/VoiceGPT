import os
import wave
from contextlib import contextmanager
from pydub import AudioSegment
import pyaudio

FRAMES_PER_BUFFER = 3200
FORMAT = pyaudio.paInt16
CHANNELS = 1
FRAME_RATE = 16000
SECONDS = 5
OUTPUT_FILE = "output.wav"


@contextmanager
def suppress_c_stderr():
    """Temporarily silence the ALSA/JACK messages that PyAudio's C backend
    prints straight to file descriptor 2, bypassing Python's sys.stderr."""
    devnull = os.open(os.devnull, os.O_WRONLY)
    saved_stderr = os.dup(2)
    try:
        os.dup2(devnull, 2)
        yield
    finally:
        os.dup2(saved_stderr, 2)
        os.close(devnull)
        os.close(saved_stderr)


# Opening PyAudio enumerates every audio device, which is what triggers the
# ALSA/JACK chatter, so do it with the C-level stderr muted.
with suppress_c_stderr():
    p = pyaudio.PyAudio()
    stream = p.open(
        rate=FRAME_RATE,
        channels=CHANNELS,
        format=FORMAT,
        input=True,
        frames_per_buffer=FRAMES_PER_BUFFER,
    )

sample_width = p.get_sample_size(FORMAT)

print("Start Recording")

frames = []
try:
    for _ in range(int(FRAME_RATE * SECONDS / FRAMES_PER_BUFFER)):

        data = stream.read(FRAMES_PER_BUFFER, exception_on_overflow=False)
        frames.append(data)
finally:
    stream.stop_stream()
    stream.close()
    p.terminate()

print("Finished Recording")

with wave.open(OUTPUT_FILE, "wb") as obj:
    obj.setnchannels(CHANNELS)
    obj.setsampwidth(sample_width)
    obj.setframerate(FRAME_RATE)
    obj.writeframes(b"".join(frames))

print(f"Saved {SECONDS}s of audio to {OUTPUT_FILE}")
