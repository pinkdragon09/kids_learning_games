"""Transcribe narration wavs with Whisper to catch TTS mistakes. usage: check_asr.py <wav>..."""
import sys, whisper
m = whisper.load_model("small")
for p in sys.argv[1:]:
    r = m.transcribe(p, language="en", fp16=False)
    print(p.rsplit("/",1)[-1], "|", r["text"].strip(), flush=True)
