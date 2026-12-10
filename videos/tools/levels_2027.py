"""SciOly 2027 Div B level labels for youtube.json (Regional / State & National / General).

Uploaded videos: levels come from youtube_level_labels_2027.json (applied on YouTube by hand).
Not yet uploaded: levels listed in EXTRA. label() is idempotent; youtube_upload.py calls it,
so regenerating a video's youtube.json can't drop its label.
usage: levels_2027.py [dir ...]   (no args: relabel every listed dir in place)
"""
import json, pathlib, re, sys
V = pathlib.Path(__file__).resolve().parent.parent
MAP = {e["dir"]: e["level"] for e in json.loads((V / "tools/youtube_level_labels_2027.json").read_text())}
EXTRA = {**{d: "R" for d in ["apx-01-spirogram", "apx-02-ventilation", "apx-03-oxygen-curve", "apx-04-digestive-enzymes",
             "apx-05-immune-response", "hdx-01-dihybrid-split", "hdx-05-x-linked-colorblind", "hdx-06-pedigree-detective",
             "hdx-07-dna-to-protein", "hdx-08-classify-mutations", "hdx-09-pcr-doubling", "hdx-11-nondisjunction",
             "hdx-14-hardy-weinberg", "mtx-02-metar", "mtx-03-weather-radar", "mtx-04-hurricane-right-side",
             "mtx-06-weather-fronts", "mtx-07-stability", "xpl-10-led-resistor"]},
         **{d: "S" for d in ["hdx-02-abo-blood-type", "hdx-03-mouse-epistasis", "hdx-04-complementation-test",
             "hdx-10-sanger-gel", "hdx-12-lac-operon-mutants", "mtx-01-cloud-base", "hdx-15-linkage-map"]},
         **{d: "G" for d in ["clc-31-rc-detective", "hdx-13-chi-square", "apx-06-cardiac-output",
             "apx-07-blood-pressure", "apx-08-nephron", "apx-09-action-potential", "apx-10-glucose-feedback",
             "mtx-05-relative-humidity", "mtx-08-coriolis-winds", "xpl-08-thevenin-equivalent", "xpl-09-capacitors-series-parallel"]}}
LEVELS = {**EXTRA, **MAP}
PREFIX_LEVELS = {"hdx-16": "R", "hdx-17": "R", "hdx-18": "R", "hdx-19": "R", "hdx-20": "R", "hdx-21": "R", "hdx-22": "R", "hdx-23": "R", "hdx-26": "R", "hdx-24": "S", "hdx-25": "S", "hds-01": "R", "hds-02": "R", "hds-03": "R", "hds-04": "R", "hds-05": "R", "hds-06": "R", "hds-07": "R", "hds-08": "R", "hds-11": "R", "hds-09": "S", "hds-10": "S",
                 "slx-": "R", "cb-01": "R", "cb-02": "R", "cb-03": "R", "cb-04": "G", "cb-05": "G",
                 "lab-02": "R", "lab-03": "R", "lab-04": "G", "lab-05": "R", "lab-06": "R",
                 **{f"mtx-{n:02d}": "R" for n in range(9, 49)}, "mtx-20": "S", "mtx-28": "S", "mtx-31": "S", "mtx-32": "S", "mtx-36": "S",
                 **{f"{p}-{n}": "R" for p in ("apx", "aps") for n in range(11, 26)}, **{f"{p}-{n}": "S" for p in ("apx", "aps") for n in (15, 20, 25)}}   # lab: hands-on labs (04 soldering: General)   # slx: slide-deck topics; cb: Circuit Basics (04-05 capacitors: General)
EVENTS = [("Circuit Lab", "Circuit Lab", "Circuit Lab"), ("Heredity", "Heredity", "Heredity"),
          ("Meteorology", "Meteorology", "Meteorology"), ("Anatomy", "Anatomy & Physiology", "Anatomy")]
HEAD = {"R": "Level: REGIONAL (required at Regional, State and National tournaments).",
        "S": "Level: STATE & NATIONAL only (not tested at Regional tournaments)."}
SUF = {"R": ": Regional", "S": ": State & National"}
GSUF = " | General Science, beyond SciOly Div B"

def event(first, title):
    for key, full, short in EVENTS:
        if key in first or key in title or (key == "Anatomy" and "A&P" in title): return full, short
    raise ValueError("no event: " + title)

def check_brackets(y):
    """YouTube refuses to save a title or description containing < or >."""
    bad = [f"{k}: {ln.strip()}" for k in ("title", "description") for ln in y[k].split("\n") if "<" in ln or ">" in ln]
    if bad: raise SystemExit("YouTube rejects < and > in metadata; fix youtube.json:\n  " + "\n  ".join(bad))

def label(dname, y):
    lv = LEVELS.get(dname) or next((v for k, v in PREFIX_LEVELS.items() if dname.startswith(k)), None)
    if not lv: return y
    t, desc = y["title"], y["description"]
    if "SciOly 2027" in t or GSUF in t: return y              # already labelled
    first, _, rest = desc.partition("\n")
    full, short = event(first, t)
    shorts = "#Shorts" in t
    base = re.sub(r"\s*#Shorts\s*$", "", t)
    base = re.split(r" \| (?:Science Olympiad|SciOly)", base)[0].rstrip()
    suf = GSUF if lv == "G" else f" | SciOly 2027 Div B {short}{SUF[lv]}"
    tail = " #Shorts" if shorts else ""
    room = 100 - len(suf) - len(tail)
    if len(base) > room: base = base[:room - 1].rstrip(" ,:;-") + "…"
    if lv == "G":
        head = f"General science education (enrichment). This topic is BEYOND the 2027 Science Olympiad Division B {full} rules, so it is not required for Div B (Regional, State or National)."
    else:
        head = f"Science Olympiad 2027 Division B, {full}. {HEAD[lv]}"
    if " · " in first and first.startswith("Science Olympiad"):
        sub = first.split(" · ", 1)[1]; sub = sub[:1].upper() + sub[1:]
        desc = head + "\n" + sub + "\n" + rest
    else:
        desc = head + "\n\n" + desc
    return {**y, "title": base + suf + tail, "description": desc}

if __name__ == "__main__":
    for d in sys.argv[1:] or sorted(EXTRA):
        p = V / d / "youtube.json"
        if not p.exists(): continue
        y = json.loads(p.read_text()); n = label(d, y)
        check_brackets(n)
        if n != y: p.write_text(json.dumps(n, ensure_ascii=False, indent=2) + "\n"); print(LEVELS[d], d, "|", n["title"])
