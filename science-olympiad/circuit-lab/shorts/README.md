# Circuit Lab Shorts

Short vertical videos (1080×1920, 30 fps, 30–45 seconds), one idea each, with
on-screen captions and no narration. They fit YouTube Shorts, Instagram Reels
and TikTok, or a team chat.

The linked videos are the narrated v2 versions (`circuit-lab-*-v2.mp4`, 45–65 seconds,
in Helen's cloned voice), built in `videos/circuit-lab-*-v2/`. The original
captioned versions without sound (`circuit-lab-*.mp4`) are kept beside them.

| # | Short | Covers |
|---|---|---|
| 1 | [Ohm's law](video/circuit-lab-ohm-v2.mp4) | V = I × R, the triangle trick, a worked example, doubling R |
| 2 | [Series vs parallel](video/circuit-lab-series-v2.mp4) | Adding resistors in series, 1/R in parallel, branch currents, the product-over-sum shortcut |
| 3 | [Electric power](video/circuit-lab-power-v2.mp4) | P = IV = I²R = V²/R, a worked example, energy = power × time |
| 4 | [Logic gates](video/circuit-lab-gates-v2.mp4) | AND, OR, NOT and NAND truth tables |
| 5 | [Binary](video/circuit-lab-binary-v2.mp4) | Place values, reading 1101, adding 5 + 3 with carries |

**Watch online:** [Circuit Lab Shorts](https://pinkdragon09.github.io/kids_learning_games/science-olympiad/circuit-lab/shorts/).

## Making or editing a short

- `shorts.html` holds every short. Each short is a list of scenes, and each
  scene has a length `d` in seconds and a `draw(p, t)` function, where `p` is
  progress from 0 to 1 and `t` is seconds into the scene. Every frame is drawn
  from the time alone, so frames are exact and repeatable.
- To preview, open `shorts.html` in Chrome; it plays in real time and has a
  picker. Add `?id=ohm&t=12` to the URL to freeze on one frame.
- To render, run `node render.mjs` (all shorts) or `node render.mjs ohm gates`.
  It needs Google Chrome, ffmpeg and Node 22 or newer. Videos go to `video/`.
  Add `PREVIEW=1` to also save a still every 2 seconds in `video/preview/`.

All content is original practice material.
