# Short videos

YouTube Shorts (1080×1920, about 60 seconds), one per game, narrated in Helen's
cloned voice. Longer tutorials are landscape (1920×1080): set `"size": [1920, 1080]`
in `script.json` and `render.py` uses it. The Heredity Challenge Shorts share
`tools/short-kit.js` (captions, strategy checklist, Punnett squares, countdown).

| Video | Folder | Links to |
|---|---|---|
| Punnett Square in 60 Seconds | [`punnett-square`](punnett-square) | Gene Lab |
| AND, OR, NOT: How Computers Decide | [`logic-gates`](logic-gates) | Logic Lab |
| Why Minus a Negative Is a Plus | [`negative-numbers`](negative-numbers) | Algebra Arcade |
| How Thunderstorms Are Born | [`thunderstorms`](thunderstorms) | Storm Spotter Academy |
| How You Breathe | [`breathing`](breathing) | Body Lab |
| Spot the Run-On Sentence | [`run-on-sentences`](run-on-sentences) | Grammar Detective |
| Solve Equations with a Balance Scale | [`balance-equations`](balance-equations) | Algebra Arcade |
| How to Read a Pedigree: X-Linked Dominant (3 min, landscape) | [`pedigree-x-linked`](pedigree-x-linked) | Gene Lab |
| The People Behind the Units (3 min, landscape) | [`electricity-history`](electricity-history) | Circuit Lab |
| Static Electricity and Coulomb's Law (3 min, landscape) | [`coulombs-law`](coulombs-law) | Circuit Lab |
| AC vs DC: Where Power Comes From (3 min, landscape) | [`ac-vs-dc`](ac-vs-dc) | Circuit Lab |
| Series-Parallel Circuits, Step by Step (3 min, landscape) | [`series-parallel-circuits`](series-parallel-circuits) | Circuit Lab |
| Voltage Dividers and the Mystery Resistor (3 min, landscape) | [`voltage-dividers`](voltage-dividers) | Circuit Lab |
| Resistor Color Codes and Building Any Resistance (3 min, landscape) | [`resistor-color-codes`](resistor-color-codes) | Circuit Lab |
| Switches, Relays, Fuses and GFCIs (3 min, landscape) | [`switches-fuses`](switches-fuses) | Circuit Lab |
| Diodes and LEDs, Step by Step (3 min, landscape) | [`diodes-leds`](diodes-leds) | Circuit Lab |
| Boolean Algebra and De Morgan's Law (3 min, landscape) | [`boolean-algebra`](boolean-algebra) | Circuit Lab |
| Kirchhoff's Laws, Step by Step (3 min, landscape) | [`kirchhoffs-laws`](kirchhoffs-laws) | Circuit Lab |
| Heredity Challenge: The Two-Thirds Trap | [`heredity-two-thirds`](heredity-two-thirds) | Gene Lab |
| Heredity Challenge: At Least One? Flip It! | [`heredity-at-least-one`](heredity-at-least-one) | Gene Lab |
| Heredity Challenge: When 3:1 Becomes 2:1 | [`heredity-lethal-allele`](heredity-lethal-allele) | Gene Lab |
| Heredity Challenge: Why Some Labs Are Yellow | [`heredity-epistasis`](heredity-epistasis) | Gene Lab |
| Meteorology: Read a Station Model | [`meteo-station-model`](meteo-station-model) | Storm Spotter Academy |
| Meteorology: How Far Away Is the Lightning? | [`meteo-flash-to-bang`](meteo-flash-to-bang) | Storm Spotter Academy |
| Meteorology: How High Is the Cloud Base? | [`meteo-cloud-base`](meteo-cloud-base) | Storm Spotter Academy |
| Meteorology: The Dangerous Side of a Hurricane | [`meteo-hurricane-side`](meteo-hurricane-side) | Storm Spotter Academy |
| Meteorology: Watch or Warning? | [`meteo-watch-warning`](meteo-watch-warning) | Storm Spotter Academy |

## What each video folder holds

- `script.json`: the narration lines, plus the pauses between them (`lead`,
  `gap`, `tail`, and a per-line `after`)
- `audio/`: one WAV per line in the cloned voice, plus `narration.wav`
- `timeline.json` / `timeline.js`: when each line and word is spoken, used to
  sync the animation
- `animation.html`: the animation. Open it in Chrome and press Play to preview
  it with the narration, or add `?t=12.5` to the address to see one frame.
- `out/<name>.mp4`: the finished video
- `youtube.json`: the title, description, tags and AI-content setting for the upload

## Rebuild

The voice tools live outside this repo, in `../_voice_clone`: a Python 3.11
virtual environment with Chatterbox TTS, Whisper and Playwright, plus the
reference clip `ref/helen_ref.wav`. That clip is 14 seconds cut from Helen's
September 2026 speech recording.

```sh
PY=../_voice_clone/.venv/bin/python
$PY videos/tools/tts.py videos/punnett-square ../_voice_clone/ref/helen_ref.wav   # all lines
$PY videos/tools/tts.py videos/punnett-square ../_voice_clone/ref/helen_ref.wav --only hook --seed 11  # redo one line
$PY videos/tools/check_asr.py videos/punnett-square/audio/*.wav   # confirm every word came out right
$PY videos/tools/timeline.py videos/punnett-square                # build the narration track and word times
$PY videos/tools/render.py videos/punnett-square --stills 5,20,40  # check a few frames
$PY videos/tools/render.py videos/punnett-square                  # final MP4
```

Run these from the repository root.

If a line comes out wrong (for example, Whisper hears a different word), reword
it in `script.json` or try another `--seed`, then rerun `timeline.py` and
`render.py`.

## Uploading

When you upload, turn on YouTube's **Altered or synthetic content** setting,
because the narration is an AI voice clone.
