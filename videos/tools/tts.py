"""Narrate a video's script.json in the cloned voice with Chatterbox.

usage: tts.py <video_dir> <reference.wav> [--only id1,id2] [--seed N]
Writes <video_dir>/audio/<id>.wav and <video_dir>/audio/timeline.json.
"""
import json, sys, argparse, pathlib, random
import torch, torchaudio as ta, numpy as np
from chatterbox.tts import ChatterboxTTS

ap = argparse.ArgumentParser()
ap.add_argument("video_dir"); ap.add_argument("ref")
ap.add_argument("--only", default=""); ap.add_argument("--seed", type=int, default=7)
ap.add_argument("--exaggeration", type=float, default=0.6)
ap.add_argument("--cfg", type=float, default=0.5)
a = ap.parse_args()

vd = pathlib.Path(a.video_dir); out = vd / "audio"; out.mkdir(exist_ok=True)
lines = json.loads((vd / "script.json").read_text())["lines"]
only = set(filter(None, a.only.split(",")))
dev = "mps" if torch.backends.mps.is_available() else "cpu"
model = ChatterboxTTS.from_pretrained(device=dev)
for ln in lines:
    if only and ln["id"] not in only: continue
    torch.manual_seed(a.seed); random.seed(a.seed); np.random.seed(a.seed)
    wav = model.generate(ln["text"], audio_prompt_path=a.ref,
                         exaggeration=a.exaggeration, cfg_weight=a.cfg)
    ta.save(str(out / f'{ln["id"]}.wav'), wav, model.sr)
    print(ln["id"], round(wav.shape[-1] / model.sr, 2), "s", flush=True)
    del wav  # free each line's GPU memory: long runs on MPS were filling a 16 GB Mac
    if dev == "mps": torch.mps.empty_cache()
