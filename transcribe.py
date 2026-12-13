import sounddevice as sd
from faster_whisper import WhisperModel

SAMPLE_RATE=16000
SECONDS=5

model = WhisperModel("base.en", device="cpu", compute_type="int8")

print("Speak now...")
audio = sd.rec(int(SECONDS*SAMPLE_RATE), samplerate = SAMPLE_RATE, 
               channels=1, dtype="float32")

sd.wait()
segments,_=model.transcribe(audio.flatten(), language="en")
print("You said:", "".join(s.text.strip() for s in segments))