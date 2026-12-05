"""Lay narration clips on one track, add sound effects, and write timeline.json.

usage: timeline.py <video_dir>
Reads script.json (+ optional per-line "after" pause seconds) and audio/<id>.wav.
Writes audio/narration.wav, audio/sfx.wav and timeline.json with absolute
line starts and Whisper word times, for the animation to sync to.
"""
import json, sys, pathlib, numpy as np, soundfile as sf, whisper

vd = pathlib.Path(sys.argv[1]); SR = 24000
spec = json.loads((vd / "script.json").read_text())
lead, gap, tail = spec.get("lead", 0.6), spec.get("gap", 0.45), spec.get("tail", 1.6)
asr = whisper.load_model("small")
t, lines, clips = lead, [], []
for ln in spec["lines"]:
    p = vd / "audio" / f'{ln["id"]}.wav'
    a, sr = sf.read(p); assert sr == SR, sr
    # trim leading/trailing near-silence so gaps are consistent
    env = np.abs(a) > 0.01
    i0, i1 = np.argmax(env), len(a) - np.argmax(env[::-1])
    a = a[max(0, i0 - 600): min(len(a), i1 + 1200)]
    sf.write(str(vd / "audio" / f'.{ln["id"]}.trim.wav'), a, SR)
    r = asr.transcribe(str(vd / "audio" / f'.{ln["id"]}.trim.wav'), language="en",
                       fp16=False, word_timestamps=True)
    words = [{"w": w["word"].strip(), "t": round(t + w["start"], 3), "e": round(t + w["end"], 3)}
             for s in r["segments"] for w in s["words"]]
    dur = len(a) / SR
    lines.append({"id": ln["id"], "text": ln["text"], "start": round(t, 3),
                  "end": round(t + dur, 3), "words": words})
    clips.append((t, a))
    t += dur + ln.get("after", gap)
total = t + tail - gap
track = np.zeros(int(total * SR) + 1)
for s, a in clips:
    i = int(s * SR); track[i:i + len(a)] += a
track *= 0.89 / max(1e-6, np.abs(track).max())
sf.write(str(vd / "audio" / "narration.wav"), track, SR)
for f in (vd / "audio").glob(".*.trim.wav"): f.unlink()
tl = json.dumps({"duration": round(total, 3), "lines": lines}, indent=1)
(vd / "timeline.json").write_text(tl)
(vd / "timeline.js").write_text("window.TIMELINE = " + tl + ";\n")  # loads from file:// too
print("duration", round(total, 2))
for l in lines: print(f'{l["id"]:8s} {l["start"]:6.2f} {l["end"]:6.2f}  {len(l["words"])} words')
