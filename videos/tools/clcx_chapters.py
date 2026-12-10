"""Fill the CHAPTERS block of each clcx-* youtube.json from its timeline (run after rendering).

Chapters start at the first scene of each section; YouTube needs the first at 0:00, at least three,
and each at least 10 s long, so shorter ones are merged into the one before.
usage: clcx_chapters.py [prefix]   (default clcx; e.g. hdx)
"""
import json, pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent)); from levels_2027 import label
PRE = sys.argv[1] if len(sys.argv) > 1 else "clcx"
V = pathlib.Path(__file__).resolve().parent.parent
NAMES = {"THE IDEA": "The big idea", "WORKED SOLUTION": "Worked solution", "CHECK WITH KIRCHHOFF": "Check with Kirchhoff",
         "WHY IT WORKS": "Why it works", "WHY IT MATTERS": "Why it matters", "STRATEGY": "Strategy", "KEY CONCEPTS": "Key concepts", "COMMON MISTAKE": "Common mistakes", "KEY IDEAS": "Key ideas", "KEY IDEA": "Key idea", "STEP BY STEP": "Step by step", "WORKED EXAMPLE": "Worked example", "YOUR TURN": "Your turn (pause and try)", "RECAP": "Recap"}
for d in sorted(V.glob(f"{PRE}-[0-9][0-9]-*")):
    tlp = d / "timeline.json"
    if not tlp.exists(): continue
    tl = json.loads(tlp.read_text()); L = {l["id"]: l for l in tl["lines"]}
    scenes = json.loads((d / "lesson.js").read_text().split("=", 1)[1].strip().rstrip(";"))["scenes"]
    ch = [(0.0, {"WHAT WE'LL LEARN": "What we'll learn"}.get(scenes[0].get("section"), "The challenge"))]
    for s in scenes:
        name = NAMES.get(s.get("section"))
        if name and name != ch[-1][1] and all(name != c[1] for c in ch):
            ch.append((max(0.0, L[s["from"]]["start"] - .3), name))
    out = []
    for i, (t, n) in enumerate(ch):
        nxt = ch[i + 1][0] if i + 1 < len(ch) else tl["duration"]
        if out and t - out[-1][0] < 10: continue
        if nxt - t < 10 and i + 1 < len(ch) and out: continue
        out.append((t, n))
    fmt = lambda t: f"{int(t) // 60}:{int(t) % 60:02d}"
    block = "CHAPTERS\n" + "\n".join(f"{fmt(t)} {n}" for t, n in out)
    yp = d / "youtube.json"; y = json.loads(yp.read_text())
    y["description"] = re.sub(r"CHAPTERS[^\n]*(\n\d+:\d\d [^\n]*)*", block, y["description"], count=1)
    y = label(d.name, y)   # keep the SciOly 2027 level label after regeneration
    yp.write_text(json.dumps(y, ensure_ascii=False, indent=2) + "\n")
    print(d.name, fmt(tl["duration"]), len(out), "chapters")
