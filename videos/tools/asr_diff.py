"""Whisper every line of the given videos and print only lines whose transcript differs from the script.
usage: asr_diff.py <video_dir>... [--model small] [--only id1,id2]"""
import sys, json, re, pathlib, difflib, argparse, whisper

ap = argparse.ArgumentParser(); ap.add_argument("dirs", nargs="+"); ap.add_argument("--model", default="small"); ap.add_argument("--only", default="")
a = ap.parse_args(); only = set(filter(None, a.only.split(",")))

ONES = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split()
TENS = "_ _ twenty thirty forty fifty sixty seventy eighty ninety".split()
def say(n):
    n = int(n)
    if n < 20: return ONES[n]
    if n < 100: return TENS[n // 10] + ("" if n % 10 == 0 else " " + ONES[n % 10])
    if n < 1000: return ONES[n // 100] + " hundred" + ("" if n % 100 == 0 else " " + say(n % 100))
    if n < 1000000: return say(n // 1000) + " thousand" + ("" if n % 1000 == 0 else " " + say(n % 1000))
    return str(n)
def norm(s):
    s = s.lower().replace("%", " percent").replace("-", " ")
    s = re.sub(r"(\d),(\d)", r"\1\2", s)
    s = re.sub(r"\d+\.\d+", lambda m: " point ".join(say(x) for x in m.group().split(".")), s)
    s = re.sub(r"\d+", lambda m: " " + say(m.group()) + " ", s)
    s = re.sub(r"[^a-z' ]", " ", s).replace(" and ", " ").replace(" a ", " ")
    return s.split()

m = whisper.load_model(a.model)
for d in map(pathlib.Path, a.dirs):
    lines = json.loads((d / "script.json").read_text())["lines"]; bad = 0
    for ln in lines:
        if only and ln["id"] not in only: continue
        heard = m.transcribe(str(d / "audio" / f'{ln["id"]}.wav'), language="en", fp16=False)["text"].strip()
        r = difflib.SequenceMatcher(None, norm(ln["text"]), norm(heard)).ratio()
        if r < 0.97:
            bad += 1; print(f"{d.name}/{ln['id']} ({r:.2f})\n  S: {ln['text']}\n  H: {heard}", flush=True)
    print(f"== {d.name}: {bad} of {len(lines)} lines differ", flush=True)
