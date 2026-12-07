"""Narrate, time, check and render the Circuit Lab Challenge Shorts, strictly one at a time.

usage: run_clc.py [first_n] [last_n]   (skips any video whose out/<name>.mp4 already exists)
TTS runs in batches of at most 10 lines per process (long runs were killed for memory),
and the shared 'pause' / 'cta' lines are recorded once and copied.
"""
import json, pathlib, shutil, subprocess, sys
V = pathlib.Path(__file__).resolve().parent.parent
PY = str(V.parent.parent / "_voice_clone/.venv/bin/python"); REF = str(V.parent.parent / "_voice_clone/ref/helen_ref.wav")
SHARED = V / "tools/clc-shared-audio"; SHARED.mkdir(exist_ok=True)
lo, hi = (int(sys.argv[1]), int(sys.argv[2])) if len(sys.argv) > 2 else (1, 99)
run = lambda *a: subprocess.run([PY, *map(str, a)], check=True)
for d in sorted(V.glob("clc-[0-9][0-9]-*")):
    n = int(d.name[4:6])
    if not lo <= n <= hi or (d / "out" / f"{d.name}.mp4").exists(): continue
    print(f"=== {d.name}", flush=True)
    (d / "audio").mkdir(exist_ok=True)
    ids = [l["id"] for l in json.loads((d / "script.json").read_text())["lines"]]
    for s in ("pause", "cta"):
        if (SHARED / f"{s}.wav").exists() and not (d / "audio" / f"{s}.wav").exists():
            shutil.copy(SHARED / f"{s}.wav", d / "audio" / f"{s}.wav")
    todo = [i for i in ids if not (d / "audio" / f"{i}.wav").exists()]
    for k in range(0, len(todo), 10):
        run(V / "tools/tts.py", d, REF, "--only", ",".join(todo[k:k + 10]))
    for s in ("pause", "cta"):
        if not (SHARED / f"{s}.wav").exists(): shutil.copy(d / "audio" / f"{s}.wav", SHARED / f"{s}.wav")
    run(V / "tools/timeline.py", d)
    with open(V / "tools/clc-asr.log", "a") as log:
        subprocess.run([PY, str(V / "tools/asr_diff.py"), str(d)], stdout=log, stderr=subprocess.DEVNULL)
    run(V / "tools/render.py", d)
    print(f"done {d.name}", flush=True)
