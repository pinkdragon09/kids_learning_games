"""Write <video>/captions.srt from <video>/timeline.json, for uploading with the video.

Cue text is the narration script (numbers as words, the same words the burned-in captions show).
Each line is split into short cues (at most about 7 words, preferring sentence and comma breaks).
Cue times come from the Whisper word times when Whisper heard the same number of words, otherwise
they are spread over the line by character count.
usage: make_srt.py <video dir or prefix> ...   e.g. make_srt.py apx-11 aps- mcx-0
"""
import json, re, sys, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
MAXW = 7

def fmt(t):
    ms = int(round(t * 1000)); h, ms = divmod(ms, 3600000); m, ms = divmod(ms, 60000); s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"

def chunks(words):
    """Split a word list into cues of at most MAXW words, breaking after punctuation when possible."""
    out, cur = [], []
    for i, w in enumerate(words):
        cur.append(i)
        left = len(words) - i - 1
        end_sent, comma = w[-1] in ".!?", w[-1] in ",:;"
        if end_sent and len(cur) >= 2 or comma and len(cur) >= 4 and left >= 2 or len(cur) >= MAXW and left >= 2:
            out.append(cur); cur = []
    if cur:
        if out and len(cur) <= 2 and len(out[-1]) + len(cur) <= MAXW + 2: out[-1] += cur
        else: out.append(cur)
    return out

def cues(line):
    words = line["text"].split()
    heard = line.get("words") or []
    if len(heard) == len(words):
        ts = [(w["t"], w["e"]) for w in heard]
    else:   # spread by character count
        tot = sum(len(w) + 1 for w in words); t = line["start"]; span = line["end"] - line["start"]; ts = []
        for w in words:
            d = span * (len(w) + 1) / tot; ts.append((t, t + d)); t += d
    return [(ts[c[0]][0], ts[c[-1]][1], " ".join(words[k] for k in c)) for c in chunks(words)]

def write(d):
    tl = json.loads((d / "timeline.json").read_text())
    out = []
    for line in tl["lines"]: out += cues(line)
    for k in range(len(out) - 1):   # no overlaps
        if out[k][1] > out[k + 1][0]: out[k] = (out[k][0], out[k + 1][0], out[k][2])
    srt = "\n".join(f"{i}\n{fmt(a)} --> {fmt(b)}\n{t}\n" for i, (a, b, t) in enumerate(out, 1))
    (d / "captions.srt").write_text(srt)
    return len(out)

if __name__ == "__main__":
    for arg in sys.argv[1:]:
        p = pathlib.Path(arg)
        dirs = [p] if (p / "timeline.json").exists() else sorted(x for x in ROOT.glob(arg + "*") if (x / "timeline.json").exists() and (x / "out").exists())
        for d in dirs: print(d.name, write(d), "cues")
