"""Render a video like render.py, but in parallel parts (about a minute for a two-minute video). Same output.

usage: render_fast.py <video_dir> [--fps 30] [--parts 4]
The drawing must be a pure function of t, with fixed random seeds, or the picture jumps where the parts join.
"""
import sys, base64, json, pathlib, subprocess, tempfile
from playwright.sync_api import sync_playwright

def segment(vd, o, a, b, fps, w, h):
    with sync_playwright() as p:
        br = p.chromium.launch(); pg = br.new_page(viewport=dict(width=w, height=h))
        pg.goto((pathlib.Path(vd) / "animation.html").as_uri() + "?render"); pg.evaluate("document.fonts.ready")
        ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "image2pipe", "-framerate", str(fps), "-c:v", "mjpeg", "-i", "-", "-c:v", "libx264",
                               "-threads", "2", "-pix_fmt", "yuv420p", "-crf", "18", "-preset", "medium", o], stdin=subprocess.PIPE)
        for i in range(a, b): ff.stdin.write(base64.b64decode(pg.evaluate(f"renderAt({i / fps}), frameJPEG(.93)").split(",", 1)[1]))
        ff.stdin.close(); br.close()
        if ff.wait(): raise SystemExit("ffmpeg failed")

if sys.argv[1] == "--segment":
    segment(sys.argv[2], sys.argv[3], *map(int, sys.argv[4:])); raise SystemExit
import argparse, numpy as np, soundfile as sf
from concurrent.futures import ThreadPoolExecutor

ap = argparse.ArgumentParser()
ap.add_argument("video_dir"); ap.add_argument("--fps", type=int, default=30)
ap.add_argument("--parts", type=int, default=4)
a = ap.parse_args()
vd = pathlib.Path(a.video_dir).resolve(); out = vd / "out"; out.mkdir(exist_ok=True)
tl = json.loads((vd / "timeline.json").read_text()); dur = tl["duration"]
VW, VH = json.loads((vd / "script.json").read_text()).get("size", [1080, 1920])  # landscape videos set [1920, 1080]

def sfx_track(events, n, sr=24000):
    tr = np.zeros(n)
    def env(d, k=18): x = np.arange(int(d * sr)) / sr; return x, np.exp(-k * x)
    def put(t, s):
        i = int(t * sr); tr[i:i + len(s)] += s[: max(0, n - i)]
    rng = np.random.default_rng(1)
    for e in events:
        t, k = e["t"], e["kind"]
        if k == "pop":
            x, v = env(.12, 30); f = 500 + 900 * x / x[-1]; put(t, .35 * np.sin(2 * np.pi * np.cumsum(f) / sr) * v)
        elif k == "click":
            x, v = env(.03, 160); put(t, .4 * rng.standard_normal(len(x)) * v)
        elif k == "buzz":
            x, v = env(.35, 6); put(t, .12 * np.sign(np.sin(2 * np.pi * 130 * x)) * v)
        elif k in ("thunder", "thunderSoft"):
            x, v = env(2.2, 2.2); w = rng.standard_normal(len(x))
            for _ in range(3): w = np.convolve(w, np.ones(60) / 60, "same")
            crack = np.exp(-40 * x) * rng.standard_normal(len(x)) * .3
            put(t, (1.0 if k == "thunder" else .45) * (w * 9 + crack) * v)
        elif k == "breath":
            x, _ = env(1.2); w = rng.standard_normal(len(x)); w = np.convolve(w, np.ones(12) / 12, "same")
            put(t - .1, .35 * w * np.sin(np.pi * x / x[-1]) ** 2)
        elif k == "stamp":
            x, v = env(.25, 22); put(t, (.5 * np.sin(2 * np.pi * 90 * x) + .25 * rng.standard_normal(len(x)) * np.exp(-60 * x)) * v)
        elif k == "rain":
            d = 16; x = np.arange(int(d * sr)) / sr; w = rng.standard_normal(len(x))
            w = w - np.convolve(w, np.ones(8) / 8, "same")  # keep the hiss
            put(t, .05 * w * np.minimum(1, x / 1.5) * np.minimum(1, (d - x) / 3))
        elif k == "beep":  # a multimeter's continuity tone
            x = np.arange(int(.45 * sr)) / sr; put(t, .1 * np.sin(2 * np.pi * 2400 * x) * np.minimum(1, (.45 - x) / .03))
        elif k == "tick":
            x, v = env(.05, 80); put(t, .35 * np.sin(2 * np.pi * 1600 * x) * v)
        elif k == "boing":
            x, v = env(.35, 8); f = 220 + 120 * np.sin(2 * np.pi * 9 * x); put(t, .25 * np.sin(2 * np.pi * np.cumsum(f) / sr) * v)
        elif k == "whoosh":
            x, _ = env(.3); w = rng.standard_normal(len(x)); w = np.convolve(w, np.ones(24) / 24, "same")
            put(t - .1, .5 * w * np.sin(np.pi * x / x[-1]))
        elif k in ("chime", "ding", "sparkle"):
            notes = {"chime": [784, 1047, 1319], "ding": [1047, 1568], "sparkle": [1568, 1976, 2349, 2637]}[k]
            for j, f in enumerate(notes):
                x, v = env(.7, 5); put(t + j * .07, .14 * np.sin(2 * np.pi * f * x) * v)
    return tr

with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": VW, "height": VH})
    pg.goto((vd / "animation.html").as_uri() + "?render"); sfx = pg.evaluate("window.SFX"); b.close()
n = int(dur * a.fps); cuts = [n * k // a.parts for k in range(a.parts + 1)]
with tempfile.TemporaryDirectory() as td:
    td = pathlib.Path(td); silent = td / "silent.mp4"
    def part(k): subprocess.run([sys.executable, __file__, "--segment", str(vd), str(td / f"{k}.mp4"), *map(str, (cuts[k], cuts[k + 1], a.fps, VW, VH))], check=True)
    with ThreadPoolExecutor(a.parts) as ex: list(ex.map(part, range(a.parts)))
    (td / "list.txt").write_text("".join(f"file '{td / f'{k}.mp4'}'\n" for k in range(a.parts)))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(td / "list.txt"), "-c", "copy", str(silent)], check=True)
    voice, sr = sf.read(vd / "audio" / "narration.wav")
    mix = voice + sfx_track(sfx, len(voice), sr)
    mix *= 0.95 / max(1e-6, np.abs(mix).max())
    sf.write(out / "mix.wav", mix, sr)
    final = out / f"{vd.name}.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(silent), "-i", str(out / "mix.wav"),
                    "-af", "loudnorm=I=-14:TP=-1.5", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
                    "-ar", "48000", "-shortest", str(final)], check=True)
    print("wrote", final)
