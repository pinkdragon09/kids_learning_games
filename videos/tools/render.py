"""Render a video's animation.html to MP4 with narration and sound effects.

usage: render.py <video_dir> [--fps 30] [--stills 1.5,10,30]  (stills: PNGs only, for checking)
Output: <video_dir>/out/<dir name>.mp4
"""
import argparse, base64, json, pathlib, subprocess, numpy as np, soundfile as sf
from playwright.sync_api import sync_playwright

ap = argparse.ArgumentParser()
ap.add_argument("video_dir"); ap.add_argument("--fps", type=int, default=30)
ap.add_argument("--stills", default="")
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
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": VW, "height": VH})
    pg.goto((vd / "animation.html").as_uri() + "?render")
    pg.evaluate("document.fonts.ready")
    if a.stills:
        for t in a.stills.split(","):
            pg.evaluate(f"renderAt({float(t)})")
            pg.locator("canvas").screenshot(path=str(out / f"still_{float(t):05.1f}.png"))
        b.close(); raise SystemExit
    sfx = pg.evaluate("window.SFX")
    silent = out / "video_only.mp4"
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "image2pipe", "-framerate", str(a.fps),
                           "-c:v", "mjpeg", "-i", "-", "-c:v", "libx264", "-pix_fmt", "yuv420p",
                           "-crf", "18", "-preset", "medium", str(silent)], stdin=subprocess.PIPE)
    n = int(dur * a.fps)
    for i in range(n):
        url = pg.evaluate(f"renderAt({i / a.fps}), frameJPEG(.93)")
        ff.stdin.write(base64.b64decode(url.split(",", 1)[1]))
        if i % 150 == 0: print(f"frame {i}/{n}", flush=True)
    ff.stdin.close(); ff.wait(); b.close()

voice, sr = sf.read(vd / "audio" / "narration.wav")
mix = voice + sfx_track(sfx, len(voice), sr)
mix *= 0.95 / max(1e-6, np.abs(mix).max())
sf.write(out / "mix.wav", mix, sr)
final = out / f"{vd.name}.mp4"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(silent), "-i", str(out / "mix.wav"),
                "-af", "loudnorm=I=-14:TP=-1.5", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
                "-ar", "48000", "-shortest", str(final)], check=True)
print("wrote", final)
