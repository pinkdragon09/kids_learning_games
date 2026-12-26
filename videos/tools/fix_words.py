"""Re-time lines whose Whisper word list is too short (fewer than 60% of the script's words).
usage: fix_words.py <video_dir>  (after timeline.py; patches timeline.json and timeline.js)"""
import json, sys, pathlib, numpy as np, soundfile as sf, whisper
vd = pathlib.Path(sys.argv[1]); SR = 24000; tl = json.loads((vd / "timeline.json").read_text()); asr = None
for l in tl["lines"]:
    n = len(l["text"].split())
    if len(l["words"]) >= .6 * n: continue
    asr = asr or whisper.load_model("small")
    a, sr = sf.read(vd / "audio" / f'{l["id"]}.wav'); env = np.abs(a) > 0.01; i0, i1 = np.argmax(env), len(a) - np.argmax(env[::-1])
    a = a[max(0, i0 - 600): min(len(a), i1 + 1200)]; pad = np.zeros(int(.5 * SR))
    tmp = vd / "audio" / f'.{l["id"]}.pad.wav'; sf.write(str(tmp), np.concatenate([pad, a, pad]), SR)
    r = asr.transcribe(str(tmp), language="en", fp16=False, word_timestamps=True, beam_size=5, best_of=5, temperature=0); tmp.unlink()
    w = [{"w": x["word"].strip(), "t": round(l["start"] + max(0, x["start"] - .5), 3), "e": round(l["start"] + max(0, x["end"] - .5), 3)} for s in r["segments"] for x in s["words"]]
    print(l["id"], len(l["words"]), "->", len(w), "of", n, "|", " ".join(x["w"] for x in w)); l["words"] = w
s = json.dumps(tl, indent=1); (vd / "timeline.json").write_text(s); (vd / "timeline.js").write_text("window.TIMELINE = " + s + ";\n")
