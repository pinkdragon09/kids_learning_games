"""Generate Anatomy & Physiology problem-solving tutorials apx-11..25 (1920x1080) and their
matching Shorts aps-11..25 (1080x1920), 2027 Div B (Respiratory, Digestive, Immune).

Design: videos/anatomy-2027-plan.md. Facts follow Alice's 2027 sources (1-27 A&P-YR3.pptx,
the two-sided Mouth and Tongue sheet). Level rule from that sheet: ★ topics and all
treatments/prevention are State & National only, so Regional videos leave treatments out.
Drawn by tools/lesson-kit.js (Shorts set LESSON.portrait and LESSON.cover). Every diagram is
drawn here from data; every number is checked below.
usage: make_apx2.py [prefix ...]   e.g. make_apx2.py apx-11 aps-11
"""
import json, re, sys, pathlib, math
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from make_hdx import (lab, rect, arrow, circ, wire, it, check, kw_, INK, MUTED, ACC, GOOD, BAD, SOFT, PAUSE, HEAD)
from levels_2027 import label, check_brackets

ROOT = pathlib.Path(__file__).resolve().parent.parent
CTA = "Now, want the one minute version? Watch the matching Short on our channel, and practice free in Body Lab. The link is in the description!"
CTA_S = "Want the full step by step tutorial? It's on our channel, and Body Lab is linked in the description!"
BL = ("🫁 Practice in Body Lab, a free animated anatomy tutorial (runs in your browser, no sign-up):\n"
      "https://pinkdragon09.github.io/kids_learning_games/science-olympiad/anatomy-and-physiology/\n\n")
VIDS = []
def video(**d): VIDS.append(d); return d

# ---------- parts ----------
BLUE, RED, GOLD, ORNG, GREEN, GREY = "#4a7fe0", "#e05a4f", "#f2b705", "#e0762a", "#2fa36b", "#b9b3c8"
PINK, TISSUE, AIR = "#f3c6cf", "#f7dfe4", "#dfe9fb"
def poly(pts, color, **kw): return kw_({"k": "poly", "pts": [list(p) for p in pts], "color": color}, kw)
def curve(*pts, color=ACC, w=6, dash=None, grow=None, **kw): return kw_({"k": "curve", "pts": [list(p) for p in pts], "color": color, "w": w, "dash": dash, "grow": grow}, kw)
def ell(x, y, rx, ry, stroke=BAD, lw=8, **kw): return kw_({"k": "ellipse", "at": [x, y], "rx": rx, "ry": ry, "stroke": stroke, "lw": lw}, kw)
def table(x, y, cw, ch, rows, size=30, **kw): return kw_({"k": "table", "at": [x, y], "cw": cw, "ch": ch, "rows": rows, "head": True, "size": size}, kw)
def chip(x, y, w, h, text, fill, size=26, tc="#ffffff", **kw): return rect(x - w / 2, y - h / 2, w, h, text, fill, size, tc, stroke=False, r=h / 2, **kw)
def box(x, y, w, h, text, size=26, fill="#ffffff", tc=INK, stroke=MUTED, **kw): return rect(x, y, w, h, text, fill, size, tc, stroke=stroke, r=12, **kw)
def bracket(x, y1, y2, text, color=ACC, side="right", size=26, tick=14, **kw):
    """A vertical bracket from y1 to y2 with a label beside it."""
    d = tick if side == "right" else -tick
    out = [wire((x - d, y1), (x, y1), (x, y2), (x - d, y2), color=color, w=5, **kw)]
    return out + [lab(x + (14 if side == "right" else -14), (y1 + y2) / 2, text, size, color, "left" if side == "right" else "right", **kw)]
def axes(x0, y0, w, h, xt, yt, fx, fy, xlab="", ylab="", size=22):
    out = [wire((x0, y0), (x0 + w, y0), color=INK, w=3), wire((x0, y0), (x0, y0 - h), color=INK, w=3)]
    for v, t in xt: out += [wire((fx(v), y0), (fx(v), y0 + 8), color=INK, w=2), lab(fx(v), y0 + 30, t, size, MUTED)]
    for v, t in yt: out += [wire((x0 - 8, fy(v)), (x0, fy(v)), color=INK, w=2), lab(x0 - 14, fy(v), t, size, MUTED, "right")]
    if xlab: out.append(lab(x0 + w / 2, y0 + 64, xlab, size + 2, INK))
    if ylab: out.append(lab(x0, y0 - h - 28, ylab, size + 2, INK, "left"))
    return out
def chain(x0, y, names, w=200, h=70, gap=50, size=26, shows=None, fill="#ffffff", hl=None, **kw):
    """Boxes left to right joined by arrows. shows[i] = item index for box i (None = always)."""
    out = []
    for i, n in enumerate(names):
        sh = None if shows is None else shows[i]
        x = x0 + i * (w + gap)
        out.append(box(x, y, w, h, n, size, (hl or {}).get(i, fill), show=sh, **kw))
        if i: out.append(arrow((x - gap + 6, y + h / 2), (x - 6, y + h / 2), MUTED, show=sh, head=16))
    return out
def ease(a, b, k): return a + (b - a) * (1 - math.cos(math.pi * k)) / 2
def wave(x0, x1, y, amp, cycles, n_per=16, flat=None):
    """A breathing trace: cycles full breaths between x0 and x1 (inhale = up). flat = (xa, xb) holds still."""
    pts, N = [], max(2, int(cycles * n_per))
    for i in range(N + 1):
        x = x0 + (x1 - x0) * i / N
        if flat and flat[0] <= x <= flat[1]: pts.append((x, y)); continue
        pts.append((x, y - amp * (1 - math.cos(2 * math.pi * cycles * i / N)) / 2))
    return pts

# =====================================================================
# Respiratory 11-15
# =====================================================================

# ---------- 11  lung volume puzzle ----------
V11 = {"TV": 500, "IRV": 3000, "ERV": 1100, "RV": 1200}
IC11, FRC11 = V11["TV"] + V11["IRV"], V11["ERV"] + V11["RV"]
VC11 = V11["IRV"] + V11["TV"] + V11["ERV"]; TLC11 = VC11 + V11["RV"]
check((IC11, FRC11, VC11, TLC11), (3500, 2300, 4600, 5800))
T11 = {"VC": 4800, "TV": 500, "IRV": 3100, "RV": 1200}
ERV11T = T11["VC"] - T11["TV"] - T11["IRV"]; TLC11T = T11["VC"] + T11["RV"]
check((ERV11T, TLC11T), (1200, 6000))
SEG = [("RV", "Residual", GREY), ("ERV", "Exp. reserve", BLUE), ("TV", "Tidal", GREEN), ("IRV", "Insp. reserve", "#f29f3d")]
def stack(x, yb, w, k, vals, shows=None, hidden=(), qshow=None):
    """Stacked lung volumes, bottom-up RV, ERV, TV, IRV. Returns parts and {name: (ytop, ybot)}."""
    out, pos, y = [], {}, yb
    for key, name, col in SEG:
        h = vals[key] * k; sh = (shows or {}).get(key)
        out.append(rect(x, y - h, w, h, None, col, stroke="#ffffff", r=.01, show=sh))
        txt = f"{key} {vals[key]}" if key not in hidden else f"{key} ?"
        out.append(lab(x + w / 2, y - h / 2, txt, 30, "#ffffff", show=sh, hide=qshow if key in hidden else None))
        if key in hidden and qshow is not None: out.append(lab(x + w / 2, y - h / 2, f"{key} {vals[key]}", 30, "#ffffff", show=qshow))
        pos[key] = (y - h, y); y -= h
    return out, pos
def stack11(vals, braces=(), hidden=(), qshow=None, x=100, k=.105, yb=720):
    parts, pos = stack(x, yb, 300, k, vals, hidden=hidden, qshow=qshow)
    span = lambda a, b: (pos[b][0], pos[a][1])          # from the bottom of a to the top of b
    cols = {"IC": 450, "FRC": 450, "VC": 620, "TLC": 780}
    rng = {"IC": ("TV", "IRV"), "FRC": ("RV", "ERV"), "VC": ("ERV", "IRV"), "TLC": ("RV", "IRV")}
    for name, txt, sh in braces:
        y1, y2 = span(*rng[name]); parts += bracket(cols[name], y1 + 4, y2 - 4, f"{name} {txt}", ACC, show=sh)
    return {"w": 900, "h": 770, "parts": [lab(250, yb + 36, "mL of air", 24, MUTED)] + parts}
LEV = lambda v: 700 - v * .105
def spiro11(shows=None, blind=None):
    sh = shows or {}
    rv, frc, top, tlc = V11["RV"], FRC11, FRC11 + V11["TV"], TLC11
    pts, x = [], 70
    def go(v0, v1, dx, n=10):
        nonlocal x
        for i in range(1, n + 1): pts.append((x + dx * i / n, LEV(ease(v0, v1, i / n))))
        x += dx
    pts.append((x, LEV(frc)))
    for _ in range(3): go(frc, top, 32); go(top, frc, 32)
    go(frc, tlc, 90, 14); go(tlc, rv, 130, 16); go(rv, frc, 60); go(frc, top, 32); go(top, frc, 32)
    out = [wire((60, 700), (700, 700), color=INK, w=3), lab(48, 700, "0", 22, MUTED, "right"), lab(60, 740, "time →", 24, MUTED, "left")]
    out += [wire((60, LEV(v)), (700, LEV(v)), color="#d7d1e4", w=2, dash=[8, 10]) for v in (rv, frc, top, tlc)]
    out += [curve(*pts, color=ACC, w=6, grow=True)]
    out += bracket(730, LEV(top), LEV(frc), "TV", GREEN, show=sh.get("TV"))
    out += bracket(730, LEV(tlc), LEV(top), "IRV", "#d98a1f", show=sh.get("IRV"))
    out += bracket(730, LEV(frc), LEV(rv), "ERV", BLUE, show=sh.get("ERV"))
    out += bracket(730, LEV(rv), LEV(0), "RV", MUTED, show=sh.get("RV"))
    if sh.get("RVfill") is not None: out.append(rect(60, LEV(rv), 640, LEV(0) - LEV(rv), "never leaves the lungs", "rgba(185,179,200,.45)", 26, INK, stroke=False, r=.01, show=sh["RVfill"]))
    if blind is not None:
        out.append(rect(60, LEV(rv), 640, LEV(0) - LEV(rv), "spirometer can't see this", "rgba(179,64,46,.18)", 26, BAD, stroke=False, r=.01, show=blind[0]))
        out += [lab(380, 60, "✗ RV   ✗ FRC   ✗ TLC   need another test", 28, BAD, show=blind[1])]
    return {"w": 900, "h": 770, "parts": out}

video(id="apx-11", slug="lung-volume-puzzle", level="R", title="Lung Volume Puzzle: Find FRC, VC and TLC", short_id="aps-11",
  topic="lung volumes and capacities (TV, IRV, ERV, RV, IC, FRC, VC, TLC) and what a spirometer can't measure",
  tags=["lung volumes", "lung capacities", "vital capacity", "total lung capacity", "functional residual capacity", "residual volume", "tidal volume", "spirometer", "respiratory system"],
  lines=[("hook", "Your lungs never empty completely. So how much air can they really hold? Let's solve a lung volume puzzle."),
         ("q", "A spirometer test shows a tidal volume of five hundred milliliters, an inspiratory reserve of three thousand, and an expiratory reserve of eleven hundred."),
         ("q2", "The residual volume is twelve hundred. Find the functional residual capacity, the vital capacity, and the total lung capacity."),
         ("strat", "Here is our strategy. Volumes are single slices of a breath. Capacities are sums of two or more volumes. So we just add slices."),
         ("k1", "Now, key concept one. Tidal volume is one quiet breath. The reserves are the extra air you can force in, or force out."),
         ("k2", "Now, key concept two. Residual volume is the air that stays in your lungs, even after you blow out as hard as you can."),
         ("k3", "Now, key concept three. Each capacity is a sum. Inspiratory capacity is tidal volume plus inspiratory reserve."),
         ("s1", "Now, step one. Stack the four volumes. Residual on the bottom, then expiratory reserve, tidal volume, and inspiratory reserve on top."),
         ("s2", "Now, step two. Inspiratory capacity is five hundred plus three thousand. That's thirty five hundred milliliters."),
         ("s3", "Now, step three. Functional residual capacity is the air left after a quiet breath out. Eleven hundred plus twelve hundred is twenty three hundred."),
         ("s4", "Now, step four. Vital capacity is all the air you can move. Three thousand plus five hundred plus eleven hundred is forty six hundred."),
         ("s5", "Now, step five. Total lung capacity adds the residual volume. Forty six hundred plus twelve hundred is fifty eight hundred milliliters."),
         ("s6", "Here's the twist. A spirometer only measures air that moves in and out. It can't see the residual volume."),
         ("s7", "So functional residual capacity and total lung capacity both need a different test, because they include residual volume."),
         ("m1", "A common mistake: adding residual volume into vital capacity. Vital capacity is only the air you can actually move."),
         ("m2", "Another one: mixing up volumes and capacities. A volume is one slice. A capacity is always a sum of slices."),
         ("try", "Now, your turn. Vital capacity is forty eight hundred, tidal volume five hundred, and inspiratory reserve thirty one hundred. Find the expiratory reserve."),
         ("try2", "Then, with a residual volume of twelve hundred, find the total lung capacity."),
         ("pause", PAUSE),
         ("ans1", "Now, the expiratory reserve is forty eight hundred, minus five hundred, minus thirty one hundred. That's twelve hundred milliliters."),
         ("ans2", "And the total lung capacity is forty eight hundred plus twelve hundred, which is six thousand milliliters."),
         ("recap", "To recap: stack the four volumes, then add slices. Capacities that include residual volume can't come from a spirometer alone."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", diagram=stack11(V11), items=[it("hook", "How much air can lungs really hold?", "bullet"),
               it("q", "TV 500 · IRV 3000 · ERV 1100 mL", "note"), it("q2", "RV 1200 → find FRC, VC and TLC", "bullet")]),
          dict(from_="strat", section="STRATEGY", items=[it("strat", "Volumes are slices · capacities are sums of slices · just add", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", head="Read a spirogram", diagram=spiro11({"TV": 0, "IRV": 0, "ERV": 0, "RV": 1, "RVfill": 1}),
               items=[it("k1", "TV = one quiet breath · IRV/ERV = extra in/out", "bullet"), it("k2", "RV = air that never leaves", "bullet"),
                      it("k3", "Capacity = sum, e.g. IC = TV + IRV", "bullet")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Add the slices", diagram=stack11(V11, [("IC", IC11, 1), ("FRC", FRC11, 2), ("VC", VC11, 3), ("TLC", TLC11, 4)]),
               items=[it("s1", "Stack RV · ERV · TV · IRV"), it("s2", "IC = 500 + 3000 = 3500 mL"), it("s3", "FRC = 1100 + 1200 = 2300 mL"),
                      it("s4", "VC = 3000 + 500 + 1100 = 4600 mL"), it("s5", "TLC = 4600 + 1200 = 5800 mL", "good")]),
          dict(from_="s6", section="WORKED SOLUTION", head="The spirometer's blind spot", diagram=spiro11({"TV": None, "IRV": None, "ERV": None, "RV": None}, blind=(0, 1)),
               items=[it("s6", "Spirometer measures only moving air", "bullet"), it("s7", "FRC and TLC include RV → need another test", "warn")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ VC includes RV → no, only air you can move", "warn"),
               it("m2", "✗ Volume = capacity → a capacity is a sum of volumes", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=stack11({"RV": 1200, "ERV": ERV11T, "TV": 500, "IRV": 3100}, [("TLC", TLC11T, 3)], hidden=("ERV",), qshow=2),
               items=[it("try", "VC 4800 · TV 500 · IRV 3100 → ERV?", "bullet"), it("try2", "RV 1200 → TLC?", "bullet"),
                      it("ans1", "ERV = 4800 − 500 − 3100 = 1200 mL"), it("ans2", "TLC = 4800 + 1200 = 6000 mL", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Stack volumes · add slices · RV, FRC, TLC need more than a spirometer", "good")])])

video(id="aps-11", slug="lung-volume-puzzle", level="R", short=True, pair="apx-11", title="Lung Volume Puzzle",
  topic="vital capacity and total lung capacity from four lung volumes",
  blurb="TV 500 mL, IRV 3000 mL, ERV 1100 mL, RV 1200 mL. Find VC and TLC.\nVC = IRV + TV + ERV = 4600 mL. TLC = VC + RV = 5800 mL.\nA spirometer can't measure RV, so it can't give TLC.\n\n",
  tags=["lung volumes", "vital capacity", "total lung capacity", "residual volume", "spirometer"],
  lines=[("hook", "Tidal volume five hundred, inspiratory reserve three thousand, expiratory reserve eleven hundred, residual twelve hundred. Find the vital capacity and total lung capacity."),
         ("plan", "Plan: stack the four volumes, then add slices."),
         ("s1", "Vital capacity is all the air you can move. Inspiratory reserve, tidal volume, and expiratory reserve."),
         ("s2", "So, three thousand plus five hundred plus eleven hundred."),
         ("s3", "Total lung capacity also adds the air that never leaves, the residual volume."),
         ("s4", "And a spirometer can't measure residual volume, because that air never moves."),
         ("pause", "Pause now! What are the vital capacity and the total lung capacity?"),
         ("answer", "Now, the vital capacity is forty six hundred milliliters. Add twelve hundred, and the total lung capacity is fifty eight hundred."),
         ("cta", CTA_S)],
  scenes=[dict(from_="hook", section="CAN YOU SOLVE IT?", diagram=stack11(V11), items=[it("hook", "TV 500 · IRV 3000 · ERV 1100 · RV 1200 mL", "bullet"), it("plan", "Stack the volumes, add slices", "good")]),
          dict(from_="s1", section="ADD THE SLICES", diagram=stack11(V11), items=[it("s1", "VC = IRV + TV + ERV"), it("s2", "3000 + 500 + 1100 = ?")]),
          dict(from_="s3", section="ADD THE SLICES", pause=True, diagram=stack11(V11, [("VC", VC11, 3), ("TLC", TLC11, 3)]),
               items=[it("s3", "TLC = VC + RV"), it("s4", "Spirometer can't see RV", "warn"), it("pause", "Pause: VC and TLC?", "bullet"), it("answer", "VC 4600 mL · TLC 5800 mL", "answer")])])

# ---------- 12  where did the peanut go? ----------
ROUTE12 = ["Nose", "Pharynx", "Larynx", "Trachea", "Bronchi", "Bronchioles", "Alveoli"]
SHUF12 = ["Bronchioles", "Larynx", "Alveoli", "Trachea", "Pharynx", "Bronchi"]
check(sorted(SHUF12 + ["Nose"]), sorted(ROUTE12))
CAR = (450, 330); RB, LB = (345, 470), (650, 420)          # carina, ends of the right (viewer's left) and left main bronchi
ang = lambda p: math.degrees(math.atan2(abs(p[0] - CAR[0]), p[1] - CAR[1]))   # angle from vertical
blen = lambda p: math.hypot(p[0] - CAR[0], p[1] - CAR[1])
assert ang(RB) < ang(LB) and blen(RB) < blen(LB), (ang(RB), ang(LB))           # right: steeper and shorter
RLUNG = [(400, 200), (330, 170), (230, 210), (160, 330), (130, 480), (120, 640), (210, 700), (330, 690), (410, 660), (420, 420)]
LLUNG = [(500, 200), (570, 170), (670, 210), (740, 330), (770, 480), (780, 640), (690, 700), (590, 690), (560, 640), (600, 600), (590, 540), (520, 520), (500, 420)]
def airway12(peanut=None, notes=None, lobes=None, heart=True, q=None, sides=None):
    out = [poly(RLUNG, TISSUE), poly(LLUNG, TISSUE)]
    if heart: out += [circ(545, 600, 80, "rgba(224,90,79,.85)", stroke=False), lab(545, 600, "heart", 26, "#ffffff")]
    out += [wire((450, 90), CAR, color="#cbbfe0", w=54), *[wire((426, y), (474, y), color="#ffffff", w=5) for y in range(110, 320, 34)],
            wire(CAR, RB, color="#cbbfe0", w=46), wire(CAR, LB, color="#cbbfe0", w=34),
            wire(RB, (300, 560), color="#cbbfe0", w=20), wire(RB, (250, 430), color="#cbbfe0", w=20), wire(LB, (700, 500), color="#cbbfe0", w=16), wire(LB, (690, 340), color="#cbbfe0", w=16),
            lab(450, 50, "trachea", 26, INK), lab(450, 750, "(diagram faces you)", 22, MUTED)]
    if sides != "x": out += [lab(160, 120, "patient's RIGHT", 28, ACC, show=sides), lab(740, 120, "patient's LEFT", 28, ACC, show=sides)]
    if notes is not None:
        a, b = notes
        if a != 9: out += [lab(250, 300, "wider · shorter", 26, GOOD, show=a), lab(250, 336, "more vertical", 26, GOOD, show=a)]
        if b != 9: out += [lab(660, 300, "narrower · longer", 26, MUTED, show=b), lab(660, 336, "angles past heart", 26, MUTED, show=b)]
    if peanut is not None: out += [ell(RB[0] - 6, RB[1] - 6, 18, 13, "#8a5a2b", 14, show=peanut), lab(RB[0] - 110, RB[1] + 30, "peanut!", 28, "#8a5a2b", show=peanut)]
    if lobes is not None:
        out += [curve((150, 420), (260, 460), (415, 380), color=INK, w=4, show=lobes), curve((140, 560), (260, 560), (410, 540), color=INK, w=4, show=lobes),
                curve((510, 290), (640, 420), (770, 520), color=INK, w=4, show=lobes + 1),
                lab(280, 280, "upper", 24, INK, show=lobes), lab(270, 505, "middle", 24, INK, show=lobes), lab(270, 630, "lower", 24, INK, show=lobes),
                lab(650, 300, "upper", 24, INK, show=lobes + 1), lab(700, 600, "lower", 24, INK, show=lobes + 1)]
    if q: out += [lab(450, 420, q, 60, BAD)]
    return {"w": 900, "h": 770, "parts": out}
ROUTE12D = {"w": 1700, "h": 300, "parts": [lab(850, 40, "inhaled air, from big tubes to tiny sacs", 32, MUTED),
    *chain(0, 110, ROUTE12, 200, 80, 50, 32, shows=[0, 0, 0, 0, 1, 1, 1], hl={6: "#e1f3e8"}),
    lab(100, 240, "warms, filters", 28, MUTED, show=0), lab(350, 240, "throat", 28, MUTED, show=0), lab(600, 240, "voice box", 28, MUTED, show=0), lab(850, 240, "cartilage rings", 28, MUTED, show=0),
    lab(1600, 240, "gas exchange", 28, GOOD, show=1)]}

video(id="apx-12", slug="where-did-the-peanut-go", level="R", title="Where Did the Peanut Go? Follow the Airway", short_id="aps-12",
  topic="the airway route from nose to alveoli, and why inhaled objects usually lodge in the right main bronchus",
  tags=["airway", "respiratory tract", "trachea", "bronchi", "right main bronchus", "alveoli", "larynx", "lung lobes", "respiratory system"],
  lines=[("hook", "A kid inhales a peanut. It slips past the voice box and gets stuck. Which lung do doctors check first, and why?"),
         ("q", "First, put these in order, starting from the nose: bronchioles, larynx, alveoli, trachea, pharynx, bronchi. Then predict where the peanut lodges."),
         ("strat", "Here is our strategy. Follow the air from big tubes to tiny ones. Then compare the shapes of the two main bronchi."),
         ("k1", "Now, key concept one. The nose warms, moistens and filters the air. The pharynx is the throat, shared by food and air."),
         ("k2", "Now, key concept two. The larynx is the voice box. The epiglottis guards it when you swallow. Cartilage rings hold the trachea open."),
         ("k3", "Now, key concept three. The trachea splits into two main bronchi, then smaller bronchioles, ending in tiny air sacs called alveoli."),
         ("s1", "Now, step one. Nose, then pharynx, then larynx, then trachea."),
         ("s2", "Now, step two. Trachea, then bronchi, then bronchioles, and finally the alveoli, where gas exchange happens."),
         ("s3", "Now, step three. Compare the main bronchi. The right one is wider, shorter, and more vertical, almost straight down."),
         ("s4", "The left one is narrower and longer, and it angles off more sharply, to pass the heart."),
         ("s5", "Now, step four. A falling object takes the widest, straightest path. So the peanut usually lodges in the right main bronchus."),
         ("s6", "Careful with directions. On a diagram facing you, the patient's right side is on your left."),
         ("m1", "A common mistake: putting the larynx after the trachea. The voice box sits on top of the trachea."),
         ("m2", "Another one: reading a facing diagram as if it were you. Always use the patient's right and left."),
         ("try", "Your turn. Which lung has three lobes? And why does the other lung have only two?"),
         ("pause", PAUSE),
         ("ans1", "The right lung has three lobes, the upper, middle and lower lobes."),
         ("ans2", "The left lung has only two lobes, because the heart takes up room on the left side."),
         ("recap", "To recap: nose, pharynx, larynx, trachea, bronchi, bronchioles, alveoli. The right bronchus is wider and straighter, so objects fall in there."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", diagram=airway12(q="?"), items=[it("hook", "An inhaled peanut: which lung?", "bullet"),
               it("q", "Order from the nose: bronchioles · larynx · alveoli · trachea · pharynx · bronchi", "note")]),
          dict(from_="strat", section="STRATEGY", items=[it("strat", "Big tubes → tiny ones · then compare the two main bronchi", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", head="The air's route", wide=True, diagram=ROUTE12D, items=[it("k1", "Nose warms, moistens, filters · pharynx = throat", "bullet"),
               it("k2", "Larynx = voice box · epiglottis guards it · rings hold the trachea open", "bullet"), it("k3", "Trachea → bronchi → bronchioles → alveoli", "bullet")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Put the route in order", wide=True, diagram=ROUTE12D, items=[it("s1", "Nose → pharynx → larynx → trachea"),
               it("s2", "→ bronchi → bronchioles → alveoli", "good")]),
          dict(from_="s3", section="WORKED SOLUTION", head="Compare the main bronchi", diagram=airway12(peanut=2, notes=(0, 1)), items=[it("s3", "Right: wider, shorter, more vertical"),
               it("s4", "Left: narrower, longer, angles past the heart"), it("s5", "Peanut → right main bronchus", "good"), it("s6", "Facing diagram: patient's right is on YOUR left", "warn")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Trachea before larynx → the larynx sits on top", "warn"),
               it("m2", "✗ Using your own right and left → use the patient's", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=airway12(lobes=1),
               items=[it("try", "Which lung has 3 lobes? Why only 2 on the other side?", "bullet"),
                      it("ans1", "Right lung: upper, middle, lower"), it("ans2", "Left lung: 2 lobes, the heart takes the room", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Nose → pharynx → larynx → trachea → bronchi → bronchioles → alveoli · right bronchus catches objects", "good")])])

video(id="aps-12", slug="where-did-the-peanut-go", level="R", short=True, pair="apx-12", title="Where Did the Peanut Go?",
  topic="why inhaled objects usually lodge in the right main bronchus",
  blurb="A child inhales a peanut. Which main bronchus does it usually lodge in?\nRoute: nose → pharynx → larynx → trachea → bronchi.\nThe right main bronchus is wider, shorter and more vertical, so objects usually fall into it.\n\n",
  tags=["airway", "right main bronchus", "trachea", "bronchi", "inhaled object"],
  lines=[("hook", "A kid inhales a peanut. Which main bronchus does it usually fall into, the right or the left?"),
         ("plan", "Plan: follow the airway, then compare the two bronchi."),
         ("s1", "Air goes nose, pharynx, larynx, trachea. Then the trachea splits into two main bronchi."),
         ("s2", "One bronchus is wider and shorter."),
         ("s3", "And it's more vertical, almost straight down."),
         ("s4", "The other one angles away, to make room for the heart."),
         ("pause", "Pause now! Which side is the wide one, right or left?"),
         ("answer", "The right main bronchus! It's the widest, straightest path down."),
         ("cta", CTA_S)],
  scenes=[dict(from_="hook", section="CAN YOU SOLVE IT?", diagram=airway12(q="?"), items=[it("hook", "Inhaled peanut: right or left bronchus?", "bullet"), it("plan", "Follow the airway · compare the bronchi", "good")]),
          dict(from_="s1", section="COMPARE THE BRONCHI", diagram=airway12(notes=(1, 9), sides="x"), items=[it("s1", "Nose → pharynx → larynx → trachea → bronchi"), it("s2", "One: wider, shorter")]),
          dict(from_="s3", section="COMPARE THE BRONCHI", pause=True, diagram=airway12(peanut=3, notes=(None, 1), sides=3),
               items=[it("s3", "Same one: more vertical"), it("s4", "The other angles past the heart"), it("pause", "Pause: which side, right or left?", "bullet"), it("answer", "Right main bronchus!", "answer")])])

# ---------- 13  breathing pattern detective ----------
P13 = [("A", "resting", 12, "normal", "normal", "Eupnea"), ("B", "resting", 30, "shallow", "normal", "Tachypnea"),
       ("C", "running", 24, "deep", "normal", "Hyperpnea"), ("D", "sitting", 28, "deep", "low", "Hyperventilation"), ("E", "asleep", 0, "none", "—", "Apnea")]
DEPTH = {"shallow": 16, "normal": 30, "deep": 52, "none": 30}
def pattern13(rate, depth, co2, demand_high):
    if rate == 0: return "Apnea"
    if co2 == "low": return "Hyperventilation"
    if depth == "deep" and demand_high: return "Hyperpnea"
    if rate > 20: return "Tachypnea"
    return "Eupnea"
for L_, act, r, d, c, ans in P13: check(pattern13(r, d, c, act == "running"), ans)
check(pattern13(26, "deep", "low", False), "Hyperventilation")                   # your turn: nervous student
def traces13(shows=None, rows=P13, try_=None, always=()):
    out = [lab(290, 24, "breathing trace · 30 s", 24, MUTED), lab(570, 24, "CO₂", 24, MUTED), lab(770, 24, "pattern", 24, MUTED)]
    for i, (L_, act, r, d, c, ans) in enumerate(rows):
        y = 120 + i * 140
        out += [circ(44, y - 14, 30, SOFT, L_, stroke=False), lab(44, y + 36, act, 20, MUTED)]
        if r == 0: pts = wave(100, 480, y + 10, DEPTH[d], 4, flat=(150, 400))
        else: pts = wave(100, 480, y + 10, DEPTH[d], r / 2)
        out.append(curve(*pts, color=BLUE, w=4))
        cc = {"normal": GOOD, "low": BAD}.get(c, GREY)
        out.append(chip(570, y - 10, 120, 46, c, cc, 24))
        sh = None if shows is None else shows[i]
        if i in always or (sh is not None and sh != "x"): out.append(chip(770, y - 10, 250, 50, ans, ACC, 24, show=None if i in always else sh))
        elif shows is None: out.append(chip(770, y - 10, 250, 50, "?", GREY, 26))
    if try_ is not None: out.append(chip(770, 120 - 10, 250, 50, "Hyperventilation", ACC, 24, show=try_))
    return {"w": 900, "h": max(400, 60 + 140 * len(rows)), "parts": out}
TRY13 = [("?", "test day", 26, "deep", "low", "Hyperventilation")]

video(id="apx-13", slug="breathing-pattern-detective", level="R", title="Breathing Pattern Detective", short_id="aps-13",
  topic="breathing patterns: eupnea, tachypnea, hyperpnea, hyperventilation and apnea",
  tags=["breathing patterns", "eupnea", "tachypnea", "hyperpnea", "hyperventilation", "apnea", "carbon dioxide", "respiratory system"],
  lines=[("hook", "Five patients are breathing in five different ways. Can you name each pattern, using just a few clues?"),
         ("q", "For each patient you get the breathing rate, the depth, the activity, and the blood carbon dioxide. Name all five patterns."),
         ("strat", "Here is our strategy. Check the rate and depth first. Then compare the carbon dioxide level with what the body needs."),
         ("k1", "Now, key concept one. Eupnea is normal, quiet breathing. Tachypnea means fast breathing. Apnea means breathing stops for a while."),
         ("k2", "Now, key concept two. Hyperpnea is deeper breathing that matches a higher demand, like exercise. Carbon dioxide stays normal."),
         ("k3", "Now, key concept three. Hyperventilation is breathing more than the body needs. It blows off carbon dioxide, so the level drops."),
         ("s1", "Now, step one. Patient A rests, breathing about twelve times a minute, with normal depth and normal carbon dioxide. That's eupnea."),
         ("s2", "Now, step two. Patient B breathes fast and shallow, with normal carbon dioxide. Fast is the key clue. That's tachypnea."),
         ("s3", "Now, step three. Patient C is running and breathing deeply. Carbon dioxide is normal, because breathing matches demand. That's hyperpnea."),
         ("s4", "Now, step four. Patient D sits still, but breathes fast and deep. Carbon dioxide is low, so breathing exceeds demand. That's hyperventilation."),
         ("s5", "Now, step five. Patient E stops breathing for fifteen seconds during sleep. That's apnea."),
         ("s6", "Notice the trick. Patients C and D both breathe hard. Only the carbon dioxide level tells them apart."),
         ("m1", "A common mistake: calling exercise breathing hyperventilation. If carbon dioxide stays normal, it's hyperpnea."),
         ("m2", "Another one: judging by the rate alone. Always ask whether the breathing matches the body's demand."),
         ("try", "Your turn. A nervous student breathes fast before a test, with tingling fingers and low carbon dioxide. Which pattern is it?"),
         ("pause", PAUSE),
         ("ans1", "The student is sitting still, so demand is low. Yet carbon dioxide is low, so breathing is more than the body needs."),
         ("ans2", "That's hyperventilation."),
         ("recap", "To recap: rate and depth first, then carbon dioxide against demand. Matching demand is hyperpnea. Exceeding demand is hyperventilation."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", diagram=traces13(), items=[it("hook", "Five patients, five breathing patterns", "bullet"),
               it("q", "Clues: rate · depth · activity · blood CO₂", "note")]),
          dict(from_="strat", section="STRATEGY", items=[it("strat", "Rate and depth first · then CO₂ compared with demand", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", items=[it("k1", "Eupnea = normal · tachypnea = fast · apnea = stops", "bullet"),
               it("k2", "Hyperpnea = deeper to MATCH demand · CO₂ normal", "bullet"), it("k3", "Hyperventilation = MORE than demand · CO₂ low", "bullet")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Name each pattern", diagram=traces13(shows=[0, 1, 2, 3, 4]),
               items=[it("s1", "A: rest, 12/min, CO₂ normal → eupnea"), it("s2", "B: fast and shallow → tachypnea"), it("s3", "C: running, deep, CO₂ normal → hyperpnea"),
                      it("s4", "D: sitting, deep, CO₂ low → hyperventilation"), it("s5", "E: stops 15 s → apnea"), it("s6", "C vs D: only CO₂ tells them apart", "good")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Exercise = hyperventilation → CO₂ normal means hyperpnea", "warn"),
               it("m2", "✗ Rate alone → ask: does breathing match demand?", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=traces13(shows=[None], rows=TRY13, try_=2),
               items=[it("try", "Nervous student: fast, tingling fingers, CO₂ low", "bullet"), it("ans1", "Low demand, low CO₂ → more than needed"), it("ans2", "Hyperventilation", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Rate and depth · then CO₂ vs demand · match = hyperpnea · exceed = hyperventilation", "good")])])

CD13 = [("C", "running", 24, "deep", "normal", "Hyperpnea"), ("D", "sitting", 28, "deep", "low", "Hyperventilation")]
video(id="aps-13", slug="hyperpnea-or-hyperventilation", level="R", short=True, pair="apx-13", title="Breathing Pattern Detective",
  topic="hyperpnea versus hyperventilation: carbon dioxide compared with demand",
  blurb="Two people breathe fast and deep. One is running, one is sitting still.\nRunner: CO₂ normal, breathing matches demand → hyperpnea.\nSitter: CO₂ low, breathing exceeds demand → hyperventilation.\n\n",
  tags=["hyperpnea", "hyperventilation", "breathing patterns", "carbon dioxide"],
  lines=[("hook", "Two people breathe fast and deep. One is running. One is sitting still. Same breathing, but different names. Why?"),
         ("plan", "Plan: compare the carbon dioxide level with what the body needs."),
         ("s1", "The runner's muscles make lots of carbon dioxide. Deep breathing just keeps up, so carbon dioxide stays normal."),
         ("s2", "Breathing that matches demand is called hyperpnea."),
         ("s3", "The sitter needs very little air, but breathes hard anyway."),
         ("s4", "That blows off carbon dioxide, so the level drops."),
         ("pause", "Pause now! What is the sitter's breathing pattern called?"),
         ("answer", "It's hyperventilation! Breathing more than the body needs, so carbon dioxide drops."),
         ("cta", CTA_S)],
  scenes=[dict(from_="hook", section="CAN YOU SOLVE IT?", diagram=traces13(shows=[None, None], rows=CD13), items=[it("hook", "Fast, deep breathing: running vs sitting", "bullet"), it("plan", "Compare CO₂ with demand", "good")]),
          dict(from_="s1", section="CO₂ VS DEMAND", diagram=traces13(shows=[1, "x"], rows=CD13), items=[it("s1", "Runner: CO₂ normal"), it("s2", "Matches demand → hyperpnea")]),
          dict(from_="s3", section="CO₂ VS DEMAND", pause=True, diagram=traces13(shows=[None, 3], rows=CD13, always=(0,)),
               items=[it("s3", "Sitter: little demand, hard breathing"), it("s4", "CO₂ drops"), it("pause", "Pause: the sitter's pattern?", "bullet"), it("answer", "Hyperventilation!", "answer")])])

# ---------- 14  climb a mountain ----------
O2 = .21
P_SEA, P_HIGH = 760, 380
PO2_SEA, PO2_HIGH = O2 * P_SEA, O2 * P_HIGH
check((round(PO2_SEA, -1), round(PO2_HIGH, -1)), (160, 80)); check(PO2_HIGH / PO2_SEA, .5)
RESP14 = [("Breathing", "faster, deeper", "minutes"), ("Blood pH", "turns alkaline", "minutes to hours"), ("Kidneys", "excrete bicarbonate", "days"), ("EPO", "more red blood cells", "weeks")]
TRY14 = ["More red blood cells", "Kidneys excrete bicarbonate", "Faster breathing", "Blood turns alkaline"]
ORDER14 = [2, 3, 1, 0]
check([TRY14[i] for i in ORDER14], ["Faster breathing", "Blood turns alkaline", "Kidneys excrete bicarbonate", "More red blood cells"])
def columns14(o2=(None, None), show_high=None, with_o2=True):
    """Air columns ∝ total pressure; the red slice is the 21% oxygen share (its height ∝ P O₂)."""
    k = .75; yb = 700
    out = [wire((60, yb), (840, yb), color=INK, w=3)]
    for (x, P, name, sh), osh in zip(((180, P_SEA, "sea level", None), (580, P_HIGH, "high mountain", show_high)), o2):
        h = P * k
        if sh == "x": continue
        out += [rect(x, yb - h, 220, h, None, AIR, stroke=BLUE, r=.01, show=sh), lab(x + 110, yb - h - 30, f"total {P} mmHg", 28, INK, show=sh), lab(x + 110, yb + 34, name, 28, MUTED, show=sh)]
        if not with_o2 or osh == "x": continue
        o = O2 * P * k
        out += [rect(x, yb - o, 220, o, f"O₂ ≈ {round(O2 * P, -1):.0f}", "#e86a6a", 28, "#ffffff", stroke=False, r=.01, show=osh),
                lab(x + 110, yb - o - 24, "21%", 24, BAD, show=osh)]
    return {"w": 900, "h": 770, "parts": out}
def timeline14(shows):
    out = [arrow((40, 360), (1660, 360), INK, w=4)]
    for i, (head, txt, when) in enumerate(RESP14):
        x = 200 + i * 420
        if shows[i] == "x": continue
        out += [circ(x, 360, 16, ACC, stroke=False, show=shows[i]), lab(x, 408, when, 30, ACC, show=shows[i]), box(x - 170, 150, 340, 80, head, 32, show=shows[i]),
                lab(x, 270, txt, 30, INK, show=shows[i])]
        if i: out.append(arrow((x - 420 + 176, 190), (x - 176, 190), MUTED, show=shows[i]))
    out += [box(30, 10, 340, 70, "Low P O₂ up high", 30, "#fbe5e1", BAD, BAD), arrow((200, 80), (200, 144), BAD)]
    return {"w": 1700, "h": 440, "parts": out}
def try14(show_ans=None):
    out = []
    for i, t in enumerate(TRY14):
        y = 80 + i * 150
        out += [circ(70, y + 45, 34, SOFT, "ABCD"[i], stroke=False), box(120, y, 480, 90, t, 28)]
    if show_ans is not None:
        for rank, i in enumerate(ORDER14):
            out.append(chip(740, 80 + i * 150 + 45, 250, 60, ["1 · minutes", "2 · soon after", "3 · days", "4 · weeks"][rank], ACC, 26, show=show_ans if rank < 2 else show_ans + 1))
    return {"w": 900, "h": 700, "parts": out}

video(id="apx-14", slug="climb-a-mountain-thin-air", level="R", title="Climb a Mountain: Why Thin Air Makes You Pant", short_id="aps-14",
  topic="partial pressure of oxygen at altitude and the body's responses, from faster breathing to more red blood cells",
  tags=["altitude", "partial pressure", "PO2", "acclimatization", "respiratory alkalosis", "EPO", "red blood cells", "respiratory system"],
  lines=[("hook", "On a high mountain, you pant even when walking slowly. But the air is still twenty one percent oxygen. So what changed?"),
         ("q", "Here's the problem. Air pressure is seven hundred sixty millimeters of mercury at sea level, and half that high up. Find each oxygen pressure."),
         ("q2", "Then explain how the body responds, over minutes, days and weeks."),
         ("strat", "Here is our strategy. Oxygen pressure is the oxygen fraction times the total pressure. Then follow the body's chain of responses."),
         ("k1", "Now, key concept one. Oxygen is about twenty one percent of the air at every altitude. What drops is the total air pressure."),
         ("k2", "Now, key concept two. The partial pressure of oxygen, P O two, is what pushes oxygen from your lungs into your blood."),
         ("k3", "Now, key concept three. Breathing harder blows off carbon dioxide. Less carbon dioxide makes the blood more alkaline."),
         ("s1", "Now, step one. At sea level, point two one times seven hundred and sixty is about one hundred sixty millimeters of mercury."),
         ("s2", "Now, step two. High up, point two one times three hundred eighty is about eighty. The P O two is cut in half."),
         ("s3", "Now, step three. Within minutes, the low P O two makes you breathe faster and deeper."),
         ("s4", "Now, step four. The extra breathing blows off carbon dioxide, and the blood turns slightly alkaline. That's called respiratory alkalosis."),
         ("s5", "Now, step five. Over a few days, the kidneys excrete bicarbonate, bringing the blood pH back toward normal."),
         ("s6", "Now, step six. The kidneys also release a hormone called E P O. Over weeks, it raises the red blood cell count."),
         ("s7", "More red blood cells carry more oxygen. That's why climbers spend weeks getting used to the altitude."),
         ("m1", "A common mistake: saying mountain air has a smaller oxygen percent. The percent is the same. The pressure is lower."),
         ("m2", "Another one: mixing up the timing. Breathing changes take minutes, the kidneys take days, and new red blood cells take weeks."),
         ("try", "Now, your turn. Put these in order, from minutes to weeks. More red blood cells. Kidneys excrete bicarbonate. Faster breathing. Blood turns alkaline."),
         ("pause", PAUSE),
         ("ans1", "First comes faster breathing, within minutes. That quickly makes the blood alkaline."),
         ("ans2", "Next, the kidneys excrete bicarbonate over days. Last come more red blood cells, over weeks."),
         ("recap", "Now, to recap. The oxygen percent stays the same, but pressure and P O two fall. Breathe more, alkalosis, kidneys adjust, more red cells."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", diagram=columns14(with_o2=False), items=[it("hook", "Still 21% oxygen up high… so why pant?", "bullet"),
               it("q", "760 mmHg at sea level · about half up high → P O₂ at each?", "note"), it("q2", "How does the body respond?", "bullet")]),
          dict(from_="strat", section="STRATEGY", items=[it("strat", "P O₂ = 0.21 × total pressure · then follow the chain", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", items=[it("k1", "O₂ is 21% at every altitude · total pressure drops", "bullet"),
               it("k2", "P O₂ pushes O₂ from lungs into blood", "bullet"), it("k3", "Breathe harder → CO₂ falls → blood more alkaline", "bullet")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Oxygen pressure", diagram=columns14(o2=(0, 1), show_high=1),
               items=[it("s1", "Sea level: 0.21 × 760 ≈ 160 mmHg"), it("s2", "High up: 0.21 × 380 ≈ 80 mmHg → halved", "good")]),
          dict(from_="s3", section="WORKED SOLUTION", head="The body's chain of responses", wide=True, diagram=timeline14([0, 1, "x", "x"]),
               items=[it("s3", "Minutes: faster, deeper breathing"), it("s4", "CO₂ falls → respiratory alkalosis")]),
          dict(from_="s5", section="WORKED SOLUTION", head="The body's chain of responses", wide=True, diagram=timeline14([None, None, 0, 1]),
               items=[it("s5", "Days: kidneys excrete bicarbonate"), it("s6", "Weeks: EPO → more red blood cells"), it("s7", "More red cells carry more O₂", "good")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Less oxygen percent up high → same 21%, lower pressure", "warn"),
               it("m2", "✗ Mixed-up timing → minutes · days · weeks", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=try14(show_ans=1),
               items=[it("try", "Order these from minutes to weeks", "bullet"), it("ans1", "1 faster breathing → 2 blood alkaline"),
                      it("ans2", "3 kidneys excrete bicarbonate → 4 more red cells", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Same 21%, lower pressure → low P O₂ → breathe more → alkalosis → kidneys → more red cells", "good")])])

video(id="aps-14", slug="climb-a-mountain-thin-air", level="R", short=True, pair="apx-14", title="Climb a Mountain: Thin Air",
  topic="partial pressure of oxygen at sea level and high altitude",
  blurb="Air is 21% oxygen at every altitude. Total pressure: 760 mmHg at sea level, about 380 mmHg high up.\nP O₂ = 0.21 × 760 ≈ 160 mmHg. High up: 0.21 × 380 ≈ 80 mmHg, half as much.\n\n",
  tags=["altitude", "partial pressure", "PO2", "oxygen"],
  lines=[("hook", "The air is twenty one percent oxygen, at sea level and on a high mountain. So why do climbers pant?"),
         ("plan", "Plan: oxygen pressure is the oxygen fraction times the total air pressure."),
         ("s1", "At sea level, the total pressure is seven hundred sixty millimeters of mercury."),
         ("s2", "Point two one times seven hundred and sixty is about one hundred sixty."),
         ("s3", "High up, the total pressure is only about three hundred eighty."),
         ("s4", "Same twenty one percent, but half the total pressure."),
         ("pause", "Pause now! What's the oxygen pressure high up?"),
         ("answer", "Now, the oxygen pressure is about eighty millimeters of mercury, half of sea level! Less pressure pushes less oxygen in."),
         ("cta", CTA_S)],
  scenes=[dict(from_="hook", section="CAN YOU SOLVE IT?", diagram=columns14(with_o2=False), items=[it("hook", "Still 21% oxygen up high… so why pant?", "bullet"), it("plan", "P O₂ = 0.21 × total pressure", "good")]),
          dict(from_="s1", section="OXYGEN PRESSURE", diagram=columns14(o2=(1, "x"), show_high="x"), items=[it("s1", "Sea level: 760 mmHg"), it("s2", "0.21 × 760 ≈ 160 mmHg")]),
          dict(from_="s3", section="OXYGEN PRESSURE", pause=True, diagram=columns14(o2=(None, 3), show_high=0),
               items=[it("s3", "High up: about 380 mmHg"), it("s4", "Same 21%, half the pressure"), it("pause", "Pause: P O₂ up high?", "bullet"), it("answer", "About 80 mmHg, half!", "answer")])])

# ---------- 15  the breath-hold trap (S) ----------
CO2_ALARM, O2_FAINT, RATE_CO2, RATE_O2 = 50, 40, .15, .45     # simple teaching model, mmHg and mmHg/s
def bh(co2_0, o2_0):
    t_alarm = (CO2_ALARM - co2_0) / RATE_CO2; t_faint = (o2_0 - O2_FAINT) / RATE_O2
    return t_alarm, t_faint
TA_N, TF_N = bh(40, 100); TA_H, TF_H = bh(25, 105)
assert TA_N < TF_N and TF_H < TA_H, (TA_N, TF_N, TA_H, TF_H)          # normal: urge first · after hyperventilating: oxygen runs out first
check((round(TA_N), round(TA_H), round(TF_H)), (67, 167, 144))
BX = lambda t: 120 + t * 3.0; BY = lambda p: 640 - p * 5
def bh15(stage_h=None, show_n=None):
    """stage_h = (dashed CO₂, dashed O₂, blackout mark) item indices for the hyperventilation case."""
    out = axes(120, 640, 720, 560, [(0, "0"), (60, "60"), (120, "120"), (180, "180"), (240, "240")], [(25, "25"), (50, "50"), (75, "75"), (100, "100")], BX, BY,
               "seconds of breath hold", "mmHg  (simple model)")
    out += [wire((120, BY(CO2_ALARM)), (840, BY(CO2_ALARM)), color=RED, w=3, dash=[10, 8]), lab(838, BY(CO2_ALARM) - 20, "CO₂ alarm: urge to breathe", 22, RED, "right"),
            wire((120, BY(O2_FAINT)), (840, BY(O2_FAINT)), color=BLUE, w=3, dash=[10, 8]), lab(838, BY(O2_FAINT) + 24, "O₂ too low: blackout", 22, BLUE, "right")]
    out += [curve((BX(0), BY(40)), (BX(TA_N), BY(CO2_ALARM)), color=RED, w=6, show=show_n), curve((BX(0), BY(100)), (BX(TA_N), BY(100 - RATE_O2 * TA_N)), color=BLUE, w=6, show=show_n),
            circ(BX(TA_N), BY(CO2_ALARM), 12, RED, stroke=False, show=show_n), lab(BX(TA_N), BY(CO2_ALARM) - 40, "urge! breathe", 24, RED, show=show_n),
            lab(BX(0) + 10, BY(40) + 24, "CO₂", 24, RED, "left", show=show_n), lab(BX(0) + 10, BY(100) - 24, "O₂", 24, BLUE, "left", show=show_n)]
    if stage_h is not None:
        a, b, c = stage_h
        out += [curve((BX(0), BY(25)), (BX(TF_H), BY(25 + RATE_CO2 * TF_H)), color=RED, w=6, dash=[14, 10], show=a),
                curve((BX(0), BY(105)), (BX(TF_H), BY(O2_FAINT)), color=BLUE, w=6, dash=[14, 10], show=b),
                circ(BX(TF_H), BY(O2_FAINT), 14, BLUE, stroke=False, show=c), lab(BX(TF_H), BY(O2_FAINT) + 66, "blackout first!", 28, BAD, show=c),
                lab(BX(0) + 10, BY(25) + 24, "after hyperventilating (dashed)", 22, MUTED, "left", show=a)]
    return {"w": 900, "h": 770, "parts": out}
CHAIN15 = {"w": 1700, "h": 300, "parts": chain(0, 100, ["Hold breath", "CO₂ rises", "CSF pH falls", "Medulla sensors", "Urge to breathe"], 290, 90, 60, 30, shows=[0, 0, 1, 2, 2], hl={4: "#fbe5e1"}) +
    [lab(1100, 240, "central chemoreceptors", 24, MUTED, show=2), lab(500, 240, "CO₂ + water → acid", 24, MUTED, show=1)]}

video(id="apx-15", slug="breath-hold-trap", level="S", title="The Breath-Hold Trap: CO₂, Not O₂, Makes You Breathe", short_id="aps-15",
  topic="the chemical control of breathing (medulla, pons, central chemoreceptors) and why hyperventilating before a breath hold is dangerous",
  tags=["control of breathing", "carbon dioxide", "chemoreceptors", "medulla", "pons", "breath hold", "shallow water blackout", "hyperventilation", "respiratory system"],
  lines=[("hook", "Hold your breath. The urge to breathe gets stronger and stronger. But is it really low oxygen that you're feeling?"),
         ("q", "Which signal drives your urge to breathe? And why is it dangerous for a swimmer to hyperventilate before an underwater breath hold?"),
         ("strat", "Here is our strategy. Follow the carbon dioxide from the blood to the brain. Then see what hyperventilating does to it."),
         ("k1", "Now, key concept one. The medulla sets the basic breathing rhythm. The pons fine tunes it."),
         ("k2", "Now, key concept two. Carbon dioxide crosses into the fluid around the brain and forms acid, so the pH falls."),
         ("k3", "Now, key concept three. Central chemoreceptors in the medulla sense that pH drop and speed up breathing. Low oxygen is a weaker signal."),
         ("s1", "Now, step one. During a breath hold, your cells keep making carbon dioxide. It builds up in the blood."),
         ("s2", "Now, step two. The extra carbon dioxide lowers the pH of the fluid around the brain."),
         ("s3", "Now, step three. The chemoreceptors fire, and the urge to breathe becomes hard to ignore. Carbon dioxide is the alarm."),
         ("s4", "Now, step four. A swimmer who hyperventilates first blows off carbon dioxide. The alarm now starts from a much lower level."),
         ("s5", "So carbon dioxide takes much longer to reach the alarm point."),
         ("s6", "But oxygen can run too low before the urge arrives. So the swimmer can black out underwater, with no warning."),
         ("s7", "That's called shallow water blackout. So never hyperventilate before swimming underwater."),
         ("m1", "A common mistake: thinking low oxygen is the main trigger. In healthy people, rising carbon dioxide is the strongest signal."),
         ("m2", "Another one: thinking hyperventilating stores extra oxygen. Your blood is already nearly full of oxygen. It mostly removes carbon dioxide."),
         ("try", "Now, your turn. Which drives breathing more strongly, low oxygen or high carbon dioxide? And what happens to blood pH during a breath hold?"),
         ("pause", PAUSE),
         ("ans1", "High carbon dioxide is the stronger driver of breathing."),
         ("ans2", "During a breath hold, carbon dioxide builds up and forms acid, so the blood pH falls."),
         ("recap", "To recap: carbon dioxide rises, pH falls, and the medulla speeds up breathing. Hyperventilating hides the alarm, so oxygen can run out first."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", diagram=bh15(), items=[it("hook", "Hold your breath: is it low O₂ you feel?", "bullet"),
               it("q", "What drives the urge to breathe? Why is hyperventilating before a dive dangerous?", "note")]),
          dict(from_="strat", section="STRATEGY", items=[it("strat", "Follow CO₂ from blood to brain · then see what hyperventilating does", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", items=[it("k1", "Medulla sets the rhythm · pons fine-tunes it", "bullet"),
               it("k2", "CO₂ → acid in the fluid around the brain → pH falls", "bullet"), it("k3", "Central chemoreceptors sense it · low O₂ is a weaker signal", "bullet")]),
          dict(from_="s1", section="WORKED SOLUTION", head="CO₂ is the alarm", wide=True, diagram=CHAIN15,
               items=[it("s1", "Breath hold: CO₂ builds up"), it("s2", "pH of the fluid around the brain falls"), it("s3", "Chemoreceptors fire → urge to breathe", "good")]),
          dict(from_="s4", section="WORKED SOLUTION", head="Why hyperventilating is a trap", diagram=bh15(stage_h=(0, 1, 2)),
               items=[it("s4", "Hyperventilate → CO₂ starts low"), it("s5", "Alarm comes later · O₂ keeps falling"), it("s6", "O₂ runs out first → blackout", "warn"),
                      it("s7", "Shallow water blackout · never hyperventilate first", "good")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Low O₂ is the main trigger → rising CO₂ is", "warn"),
               it("m2", "✗ Hyperventilating stores O₂ → it mostly removes CO₂", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, items=[it("try", "Low O₂ or high CO₂: which drives breathing more? Blood pH during a breath hold?", "bullet"),
               it("ans1", "High CO₂ is the stronger driver"), it("ans2", "CO₂ builds up → acid → pH falls", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "CO₂ up → pH down → medulla speeds breathing · hyperventilating hides the alarm", "good")])])

video(id="aps-15", slug="breath-hold-trap", level="S", short=True, pair="apx-15", title="The Breath-Hold Trap",
  topic="why hyperventilating before an underwater breath hold is dangerous",
  blurb="Rising CO₂, not falling O₂, is the main trigger for the urge to breathe: CO₂ → acid → pH falls → central chemoreceptors in the medulla.\nHyperventilating first lowers CO₂, so the urge comes late while O₂ keeps falling: shallow water blackout.\n\n",
  tags=["breath hold", "shallow water blackout", "carbon dioxide", "chemoreceptors", "control of breathing"],
  lines=[("hook", "A swimmer breathes fast and deep before an underwater swim, to hold their breath longer. Why is that dangerous?"),
         ("plan", "Plan: find what really triggers the urge to breathe."),
         ("s1", "During a breath hold, carbon dioxide builds up, and the fluid around the brain turns more acidic."),
         ("s2", "Sensors in the medulla detect it. That's the urge to breathe."),
         ("s3", "Hyperventilating first blows off carbon dioxide, so the alarm comes much later."),
         ("s4", "But oxygen keeps falling the whole time."),
         ("pause", "Pause now! What can happen before the urge to breathe arrives?"),
         ("answer", "Oxygen can run out first, and the swimmer blacks out underwater, with no warning!"),
         ("cta", CTA_S)],
  scenes=[dict(from_="hook", section="CAN YOU SOLVE IT?", diagram=bh15(), items=[it("hook", "Hyperventilate before a dive: why dangerous?", "bullet"), it("plan", "What triggers the urge to breathe?", "good")]),
          dict(from_="s1", section="CO₂ IS THE ALARM", diagram=bh15(), items=[it("s1", "Breath hold: CO₂ up, brain fluid acidic"), it("s2", "Medulla sensors → urge to breathe")]),
          dict(from_="s3", section="THE TRAP", pause=True, diagram=bh15(stage_h=(0, 3, 3)),
               items=[it("s3", "Hyperventilate → alarm comes later"), it("s4", "O₂ keeps falling"), it("pause", "Pause: what happens first?", "bullet"), it("answer", "Blackout, no warning!", "answer")])])

# =====================================================================
# Digestive 16-20
# =====================================================================

# ---------- 16  count the teeth ----------
TOOTH = {"I": ("incisor", 16, BLUE), "C": ("canine", 18, RED), "P": ("premolar", 20, GREEN), "M": ("molar", 26, "#f29f3d")}
ADULT_Q, CHILD_Q = "IICPPMMM", "IICMM"                    # one quarter, from the middle front to the back
WIS_Q = ADULT_Q[:-1]                                     # wisdom tooth = last molar
check((len(ADULT_Q), 4 * len(ADULT_Q)), (8, 32)); check({t: 4 * ADULT_Q.count(t) for t in "ICPM"}, {"I": 8, "C": 4, "P": 8, "M": 12})
check((4 * len(WIS_Q), 4 * len(CHILD_Q)), (28, 20)); assert "P" not in CHILD_Q
def arch_pts(cx, cy, rx, ry, quad, side, upper):
    """Tooth centres along a quarter ellipse, from the front middle (θ = 90°) toward the back."""
    out, th, prev = [], math.pi / 2, 0
    for k, t in enumerate(quad):
        r = TOOTH[t][1]; need = (prev + r + 5) if k else r + 3; s = 0
        while s < need:
            x0, y0 = rx * math.cos(th), ry * math.sin(th); th -= .002; s += math.hypot(rx * math.cos(th) - x0, ry * math.sin(th) - y0)
        x, y = cx + side * rx * math.cos(th), cy + (-1 if upper else 1) * ry * math.sin(th)
        out.append((x, y, t)); prev = r
    return out
def mouth16(quad=ADULT_Q, shows=None, hl=None, count=None, legend=True, lose=None, q=None):
    """Upper and lower arches as seen facing the patient (the patient's right is on your left)."""
    sh = shows or {}
    out = [wire((450, 70), (450, 700), color="#d7d1e4", w=3, dash=[10, 10]), wire((90, 385), (810, 385), color="#d7d1e4", w=3, dash=[10, 10]),
           lab(170, 40, "patient's RIGHT", 26, ACC), lab(730, 40, "patient's LEFT", 26, ACC)]
    if hl is not None: out.append(rect(452, 70, 358, 313, None, "rgba(242,183,5,.18)", stroke=False, r=.01, show=hl))
    for upper, cy in ((True, 360), (False, 410)):
        for side in (-1, 1):
            for x, y, t in arch_pts(450, cy, 300, 270, quad, side, upper):
                out.append(circ(x, y, TOOTH[t][1], TOOTH[t][2], t, stroke="#ffffff", lw=3, size=20, tc="#ffffff", show=sh.get(t)))
    if lose is not None:
        for upper, cy in ((True, 360), (False, 410)):
            for side in (-1, 1):
                x, y, t = arch_pts(450, cy, 300, 270, quad, side, upper)[-1]
                out += [wire((x - 22, y - 22), (x + 22, y + 22), color=BAD, w=7, show=lose), wire((x - 22, y + 22), (x + 22, y - 22), color=BAD, w=7, show=lose)]
    if legend:
        out += [circ(140 + i * 210, 745, 14, TOOTH[t][2], stroke=False, show=sh.get(t)) for i, t in enumerate("ICPM")]
        out += [lab(162 + i * 210, 745, TOOTH[t][0] + "s", 24, INK, "left", show=sh.get(t)) for i, t in enumerate("ICPM")]
    if count: out += [chip(600, 240, 280, 60, count[0], ACC, 30, show=count[1])]
    if q: out.append(lab(450, 385, q, 64, BAD))
    return {"w": 900, "h": 780, "parts": out}
JOBS16 = {"w": 1700, "h": 300, "parts": [*[x for i, (t, job, sh) in enumerate([("I", "cut", 0), ("C", "tear", 1), ("P", "grind", 2), ("M", "grind", 2)])
    for x in (circ(200 + i * 430, 120, 60, TOOTH[t][2], t, stroke=False, size=44, tc="#ffffff", show=sh), lab(200 + i * 430, 220, TOOTH[t][0] + "s", 34, INK, show=sh),
              lab(200 + i * 430, 270, job, 34, TOOTH[t][2], show=sh))]]}

video(id="apx-16", slug="count-the-teeth", level="R", title="Count the Teeth: Adult vs Child", short_id="aps-16",
  topic="the adult dental formula (incisors, canines, premolars, molars), what each tooth type does, and a child's set",
  tags=["teeth", "dental formula", "incisors", "canines", "premolars", "molars", "baby teeth", "mouth", "digestive system"],
  lines=[("hook", "How many teeth does an adult have? And why does a young child have fewer? Let's count them the smart way."),
         ("q", "Find how many of each tooth type are in a full adult set, the total number of teeth, and what each type does."),
         ("strat", "Here is our strategy. Count one quarter of the mouth, from the middle front to the back. Then multiply by four."),
         ("k1", "Now, key concept one. The mouth has four quarters. Upper right, upper left, lower right and lower left. Each quarter is a mirror image."),
         ("k2", "Now, key concept two. There are four tooth types. Incisors, canines, premolars, and molars, from front to back."),
         ("k3", "Now, key concept three. Shape matches the job. Sharp incisors cut. Pointed canines tear. Broad premolars and molars grind."),
         ("s1", "Now, step one. Start at the middle front of one quarter. Two incisors, then one canine."),
         ("s2", "Now, step two. Then two premolars, and three molars at the back. Two plus one plus two plus three is eight."),
         ("s3", "Now, step three. Multiply by four quarters. Eight times four is thirty two teeth."),
         ("s4", "Now, step four. By type, that's eight incisors, four canines, eight premolars, and twelve molars. Together, thirty two."),
         ("s5", "Premolars are also called bicuspids. And the last molar in each quarter is the wisdom tooth."),
         ("m1", "A common mistake: counting the whole mouth one tooth at a time. Counting one quarter and multiplying is faster and safer."),
         ("m2", "Another one: mixing up the jobs. Canines tear, but premolars and molars grind."),
         ("try", "Now, your turn. An adult has all four wisdom teeth removed. How many teeth are left?"),
         ("try2", "And a young child's set has no premolars, and only two molars in each quarter. How many teeth is that?"),
         ("pause", PAUSE),
         ("ans1", "Removing one wisdom tooth from each quarter leaves seven per quarter. Seven times four is twenty eight."),
         ("ans2", "A child has two incisors, one canine, and two molars per quarter. Five times four is twenty."),
         ("recap", "Now, to recap. Count one quarter. Two, one, two, three, then times four. Incisors cut, canines tear, premolars and molars grind."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", diagram=mouth16(q="?"), items=[it("hook", "Adult vs child: how many teeth?", "bullet"),
               it("q", "Count each type · the total · what each type does", "note")]),
          dict(from_="strat", section="STRATEGY", items=[it("strat", "Count one quarter, front to back · then × 4", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", head="Four types, four jobs", wide=True, diagram=JOBS16, items=[it("k1", "Four quarters, each a mirror image", "bullet"),
               it("k2", "Incisors · canines · premolars · molars, front to back", "bullet"), it("k3", "Incisors cut · canines tear · premolars and molars grind", "bullet")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Count one quarter", diagram=mouth16(hl=0, shows={"I": 0, "C": 0, "P": 1, "M": 1}, count=("8 per quarter", 1)),
               items=[it("s1", "2 incisors + 1 canine"), it("s2", "+ 2 premolars + 3 molars = 8"), it("s3", "8 × 4 = 32 teeth", "good")]),
          dict(from_="s4", section="WORKED SOLUTION", head="By type", items=[it("s4", "8 incisors · 4 canines · 8 premolars · 12 molars = 32"),
               it("s5", "Premolars = bicuspids · last molar = wisdom tooth", "good")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Count all 32 one by one → count a quarter, × 4", "warn"),
               it("m2", "✗ Canines grind → canines tear, premolars and molars grind", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=mouth16(lose=2, legend=False),
               items=[it("try", "All 4 wisdom teeth removed → how many left?", "bullet"), it("try2", "Child: no premolars, 2 molars per quarter → ?", "bullet"),
                      it("ans1", "7 per quarter × 4 = 28"), it("ans2", "Child: 2 + 1 + 2 = 5, × 4 = 20", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "One quarter: 2 · 1 · 2 · 3 → × 4 = 32 · cut, tear, grind", "good")])])

video(id="aps-16", slug="count-the-teeth", level="R", short=True, pair="apx-16", title="Count the Teeth in Seconds",
  topic="counting a full adult set of teeth, one quarter at a time",
  blurb="One quarter of the mouth, from the front: 2 incisors, 1 canine, 2 premolars, 3 molars = 8.\n8 × 4 quarters = 32 teeth (8 incisors, 4 canines, 8 premolars, 12 molars).\n\n",
  tags=["teeth", "dental formula", "incisors", "molars", "mouth"],
  lines=[("hook", "An adult has a full set of teeth. How many is that? You can count them in seconds with one trick."),
         ("plan", "Plan: count one quarter of the mouth, then multiply by four."),
         ("s1", "One quarter, starting at the front. Two incisors and one canine."),
         ("s2", "Then two premolars and three molars."),
         ("s3", "Two plus one plus two plus three is eight per quarter."),
         ("s4", "And there are four quarters in the mouth."),
         ("pause", "Pause now! How many teeth are in a full adult set?"),
         ("answer", "Eight times four is thirty two teeth!"),
         ("cta", CTA_S)],
  scenes=[dict(from_="hook", section="CAN YOU SOLVE IT?", diagram=mouth16(q="?"), items=[it("hook", "A full adult set: how many teeth?", "bullet"), it("plan", "Count one quarter · × 4", "good")]),
          dict(from_="s1", section="ONE QUARTER", diagram=mouth16(hl=0, shows={"I": 0, "C": 0, "P": 1, "M": 1}), items=[it("s1", "2 incisors + 1 canine"), it("s2", "+ 2 premolars + 3 molars")]),
          dict(from_="s3", section="TIMES FOUR", pause=True, diagram=mouth16(hl=None, count=("8 per quarter", 0)),
               items=[it("s3", "2 + 1 + 2 + 3 = 8 per quarter"), it("s4", "4 quarters"), it("pause", "Pause: how many in all?", "bullet"), it("answer", "8 × 4 = 32 teeth!", "answer")])])

# ---------- 17  why villi matter ----------
FOLD, VILLI, MICRO = 3, 10, 20
BOOST = FOLD * VILLI * MICRO; check(BOOST, 600); check(FOLD + VILLI + MICRO, 33)
FLAT = FOLD * MICRO; check((FLAT, BOOST // FLAT), (60, 10))
LY17 = lambda v: 640 - math.log10(v) / 3 * 540
def bars17(steps, shows, flat=False, note=None):
    """Log-scale bars: surface area relative to a smooth tube."""
    out = axes(90, 640, 780, 560, [], [(1, "×1"), (10, "×10"), (100, "×100"), (1000, "×1000")], lambda v: 0, LY17, "", "surface area (log scale)")
    for i, (name, v, mult) in enumerate(steps):
        x = 150 + i * 190; sh = shows[i]
        if sh == "x": continue
        out += [rect(x, LY17(v), 130, 640 - LY17(v) if v > 1 else 6, None, ACC if not flat or name != "+ microvilli" else BAD, stroke=False, r=.01, show=sh),
                lab(x + 65, LY17(v) - 26, f"×{v}", 30, INK, show=sh), lab(x + 65, 676, name, 24, MUTED, show=sh)]
        if mult: out.append(lab(x - 30, LY17(v) + 40, mult, 26, GOOD, show=sh))
    if note: out.append(chip(640, 110, 300, 60, note[0], BAD, 28, show=note[1]))
    return {"w": 900, "h": 720, "parts": out}
STEPS17 = [("smooth tube", 1, None), ("+ folds", 3, "×3"), ("+ villi", 30, "×10"), ("+ microvilli", 600, "×20")]
def sketch17(shows):
    a, b, c = shows
    fold = [(40 + i * 8, 300 - 70 * math.sin(i / 34 * 3 * math.pi) ** 2) for i in range(35)]
    out = [curve(*fold, color=ACC, w=10, show=a), lab(180, 360, "circular folds", 30, INK, show=a), lab(180, 400, "× 3", 30, GOOD, show=a)]
    out += [poly([(520, 330), (520, 150), (540, 110), (580, 100), (620, 110), (640, 150), (640, 330)], TISSUE, show=b),
            curve((550, 320), (550, 150), (580, 125), (610, 150), (610, 320), color=RED, w=5, show=b), wire((580, 320), (580, 160), color="#f2d27a", w=8, show=b),
            lab(580, 360, "one villus", 30, INK, show=b), lab(580, 400, "× 10", 30, GOOD, show=b), lab(690, 140, "capillaries", 22, RED, "left", show=b), lab(690, 200, "lacteal", 22, "#c99a2e", "left", show=b)]
    out += [rect(330, 520, 240, 170, "one cell", "#fff4f6", 28, INK, stroke=MUTED, r=14, show=c), *[wire((345 + k * 15, 520), (345 + k * 15, 490), color=ACC, w=5, show=c) for k in range(15)],
            lab(450, 466, "microvilli (brush border)", 26, ACC, show=c), lab(450, 730, "× 20", 30, GOOD, show=c)]
    return {"w": 900, "h": 760, "parts": out}

video(id="apx-17", slug="why-villi-matter", level="R", title="Why Villi Matter: Multiply the Surface", short_id="aps-17",
  topic="how circular folds, villi and microvilli multiply the small intestine's absorbing surface (×3, ×10, ×20 = ×600)",
  tags=["villi", "microvilli", "small intestine", "surface area", "absorption", "brush border", "circular folds", "digestive system"],
  lines=[("hook", "Your small intestine is only a few centimeters wide. So how can it absorb almost all of your food? The secret is surface area."),
         ("q", "Start with a smooth tube. Folds triple its inner surface, villi multiply it by ten, and microvilli by twenty. What's the total boost?"),
         ("strat", "Here is our strategy. Each layer of folding multiplies the area. So we multiply the factors, instead of adding them."),
         ("k1", "Now, key concept one. Circular folds are big ridges in the wall of the small intestine."),
         ("k2", "Now, key concept two. Villi are tiny finger shaped bumps covering the folds. Each villus has blood capillaries and a lacteal inside."),
         ("k3", "Now, key concept three. Microvilli are even tinier bumps on each lining cell, called the brush border. Its enzymes finish digestion."),
         ("s1", "Now, step one. Start with a smooth tube, with a surface area of one."),
         ("s2", "Now, step two. Circular folds multiply it by three. One times three is three."),
         ("s3", "Now, step three. Villi multiply it by ten. Three times ten is thirty."),
         ("s4", "Now, step four. Microvilli multiply it by twenty. Thirty times twenty is six hundred."),
         ("s5", "So the folding makes the surface about six hundred times bigger than a smooth tube. That's a huge boost for absorption."),
         ("s6", "Sources give different numbers for the actual area, so remember the multipliers instead."),
         ("m1", "A common mistake: adding the factors. Three plus ten plus twenty is only thirty three. Folding multiplies, so it's six hundred."),
         ("m2", "Another one: confusing villi and microvilli. Each villus is made of many cells. Microvilli are on a single cell."),
         ("try", "Now, your turn. Suppose damage flattens the villi, but the folds and microvilli remain. What's the new boost, and how much area is lost?"),
         ("pause", PAUSE),
         ("ans1", "Without villi, the boost is three times twenty, which is sixty, instead of six hundred."),
         ("ans2", "That's only one tenth of the area. So absorption drops a lot, and many nutrients pass through unabsorbed."),
         ("recap", "Now, to recap. Folds times three, villi times ten, microvilli times twenty. Multiply to get six hundred. Lose a layer, lose its factor."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", diagram=sketch17((None, None, None)),
               items=[it("hook", "A narrow tube that absorbs almost everything?", "bullet"), it("q", "Folds × 3 · villi × 10 · microvilli × 20 → total boost?", "note")]),
          dict(from_="strat", section="STRATEGY", items=[it("strat", "Each layer multiplies · multiply the factors, don't add", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", head="Three levels of folding", diagram=sketch17((0, 1, 2)),
               items=[it("k1", "Circular folds: big ridges", "bullet"), it("k2", "Villi: fingers with capillaries and a lacteal", "bullet"),
                      it("k3", "Microvilli: brush border on each cell", "bullet")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Multiply the surface", diagram=bars17(STEPS17, [0, 1, 2, 3]),
               items=[it("s1", "Smooth tube: × 1"), it("s2", "Folds: 1 × 3 = 3"), it("s3", "Villi: 3 × 10 = 30"), it("s4", "Microvilli: 30 × 20 = 600", "good")]),
          dict(from_="s5", section="WORKED SOLUTION", head="What it means", items=[it("s5", "About 600 × the surface of a smooth tube", "good"),
               it("s6", "Remember the multipliers · area figures vary by source", "note")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ 3 + 10 + 20 = 33 → multiply: 600", "warn"),
               it("m2", "✗ Villi = microvilli → villus is many cells, microvilli on one cell", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=bars17([("smooth tube", 1, None), ("+ folds", 3, "×3"), ("+ microvilli", FLAT, "×20")], [None, None, 1], note=("only 1/10 of 600", 2)),
               items=[it("try", "Villi flattened · folds and microvilli stay → boost? area lost?", "bullet"),
                      it("ans1", "3 × 20 = 60, not 600"), it("ans2", "Only 1/10 of the area → poor absorption", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "× 3 × 10 × 20 = × 600 · lose a layer, lose its factor", "good")])])

video(id="aps-17", slug="why-villi-matter", level="R", short=True, pair="apx-17", title="Why Villi Matter",
  topic="how folds, villi and microvilli multiply the small intestine's surface",
  blurb="Circular folds ×3, villi ×10, microvilli ×20.\nThe factors multiply: 3 × 10 × 20 = 600 times the surface of a smooth tube.\n\n",
  tags=["villi", "microvilli", "small intestine", "surface area", "absorption"],
  lines=[("hook", "Folds triple the inner surface of your small intestine. Villi multiply it by ten, and microvilli by twenty. What's the total boost?"),
         ("plan", "Plan: each layer multiplies the area, so multiply the factors."),
         ("s1", "Start with a smooth tube, an area of one."),
         ("s2", "Folds: one times three is three."),
         ("s3", "Villi: three times ten is thirty."),
         ("s4", "Then microvilli multiply that by twenty."),
         ("pause", "Pause now! What's the total boost?"),
         ("answer", "Thirty times twenty is six hundred! About six hundred times more surface for absorbing food."),
         ("cta", CTA_S)],
  scenes=[dict(from_="hook", section="CAN YOU SOLVE IT?", diagram=sketch17((None, None, None)), items=[it("hook", "Folds × 3 · villi × 10 · microvilli × 20", "bullet"), it("plan", "Multiply the factors", "good")]),
          dict(from_="s1", section="MULTIPLY", diagram=bars17(STEPS17, [0, 1, "x", "x"]), items=[it("s1", "Smooth tube: × 1"), it("s2", "Folds: × 3")]),
          dict(from_="s3", section="MULTIPLY", pause=True, diagram=bars17(STEPS17, [None, None, 0, 3]),
               items=[it("s3", "Villi: 3 × 10 = 30"), it("s4", "Microvilli: × 20"), it("pause", "Pause: total boost?", "bullet"), it("answer", "× 600!", "answer")])])

# ---------- 18  name that lining ----------
LINING = [("A", "layers of flat cells", "Esophagus", "resists scraping"), ("B", "pits into glands", "Stomach", "secretes"),
          ("C", "villi + microvilli", "Small intestine", "absorbs food"), ("D", "crypts, goblet cells, no villi", "Colon", "absorbs water")]
def organ_for(clue):
    return {"layers": "Esophagus", "pits": "Stomach", "villi": "Small intestine", "crypts": "Colon"}[clue.split()[0].strip(",")]
for L_, clue, org, job in LINING: check(organ_for(clue), org)
WALL = ["Mucosa", "Submucosa", "Muscularis", "Serosa"]
def tile(x, y, kind, w=380, h=250):
    """A schematic microscope view of one lining (lumen at the top)."""
    out = [rect(x, y, w, h, None, "#fbf3f5", stroke=MUTED, r=16)]
    top = y + 70
    if kind == "squamous":
        for r in range(5):
            for c in range(7):
                hh = 12 + r * 5; out.append(rect(x + 18 + c * 50 + (r % 2) * 22, top + r * 30 - hh / 2, 44 - (4 - r) * 3, hh, None, "#e8a9b8", stroke=False, r=6))
    if kind == "pits":
        pts = [(x + 10, top)]
        for k in range(4):
            px = x + 50 + k * 90; pts += [(px - 18, top), (px - 10, top + 120), (px + 10, top + 120), (px + 18, top)]
        pts += [(x + w - 10, top), (x + w - 10, y + h - 10), (x + 10, y + h - 10)]
        out.append(poly(pts, "#e8a9b8"))
    if kind in ("villi", "brush"):
        out.append(rect(x + 10, top + 100, w - 20, h - 180, None, "#e8a9b8", stroke=False, r=.01))
        for k in range(5):
            px = x + 40 + k * 75
            out.append(poly([(px - 22, top + 104), (px - 22, top + 10), (px - 12, top - 14), (px + 12, top - 14), (px + 22, top + 10), (px + 22, top + 104)], "#e8a9b8"))
            if kind == "brush": out += [wire((px - 20 + j * 8, top - 16), (px - 20 + j * 8, top - 30), color=ACC, w=3) for j in range(6)]
    if kind == "crypts":
        out.append(rect(x + 10, top, w - 20, h - 80, None, "#e8a9b8", stroke=False, r=.01))
        for k in range(5):
            px = x + 45 + k * 72
            out += [rect(px - 12, top, 24, 130, None, "#fbf3f5", stroke=False, r=8)] + [circ(px + (13 if j % 2 else -13), top + 25 + j * 26, 9, "#ffffff", stroke=ACC, lw=3) for j in range(4)]
    return out
TILEPOS = [(40, 40), (480, 40), (40, 400), (480, 400)]
KINDS = ["squamous", "pits", "villi", "crypts"]
def slides18(shows=None, qs=False):
    out = []
    for (x, y), k, (L_, clue, org, job) in zip(TILEPOS, KINDS, LINING):
        out += tile(x, y, k) + [circ(x + 30, y + 30, 24, ACC, L_, stroke=False, size=26, tc="#ffffff"), lab(x + 190, y + 285, clue, 24, MUTED)]
        if shows is not None and shows.get(L_) is not None: out.append(chip(x + 190, y + 225, 300, 54, org, GOOD, 28, show=shows[L_]))
        elif qs: out.append(chip(x + 190, y + 225, 120, 54, "?", GREY, 30))
    return {"w": 900, "h": 720, "parts": out}
def wall18(shows=(0, 0, 0, 0), hl=None):
    cols = ["#e8a9b8", "#f6e3c8", "#e07a6a", "#d9d6df"]
    out = [lab(450, 40, "lumen (inside the tube)", 28, MUTED), arrow((450, 60), (450, 100), MUTED)]
    for i, (n, c) in enumerate(zip(WALL, cols)):
        y = 110 + i * 140
        out += [rect(120, y, 660, 130, n, c, 34, INK, stroke=False, r=.01, show=shows[i])]
    if hl is not None: out.append(rect(110, 100, 680, 150, None, "rgba(0,0,0,0)", stroke=GOLD, r=10, show=hl))
    out += [lab(450, 700, "outside", 28, MUTED)]
    return {"w": 900, "h": 720, "parts": out}
def try18(ans):
    out = tile(260, 60, "brush") + [lab(450, 360, "finger-shaped projections · fuzzy edge", 26, MUTED), circ(290, 90, 24, ACC, "?", stroke=False, size=26, tc="#ffffff"),
           chip(450, 440, 320, 56, "Small intestine", GOOD, 28, show=ans), chip(450, 530, 320, 56, "Mucosa layer", ACC, 28, show=ans + 1)]
    return {"w": 900, "h": 620, "parts": out}

video(id="apx-18", slug="name-that-lining", level="R", title="Name That Lining: Four Microscope Slides", short_id="aps-18",
  topic="matching gut linings to organs (esophagus, stomach, small intestine, colon) and the four layers of the gut wall",
  tags=["histology", "gut wall", "mucosa", "esophagus", "stomach", "small intestine", "colon", "villi", "goblet cells", "digestive system"],
  lines=[("hook", "Four microscope slides came from four parts of the digestive tract, and the labels fell off! Can you match each lining to its organ?"),
         ("q", "Slide A has many layers of flat cells. B has pits. C has finger shaped villi. D has deep crypts of mucus cells, no villi."),
         ("strat", "Here is our strategy. Ask what each organ's lining must do. Then match the structure to the job."),
         ("k1", "Now, key concept one. The gut wall has four layers. From the inside out, the mucosa, submucosa, muscularis, and serosa."),
         ("k2", "Now, key concept two. The mucosa is the lining. It changes from organ to organ, because each organ has a different job."),
         ("k3", "Now, key concept three. Protect, secrete, absorb food, or absorb water. Each job needs a different kind of lining."),
         ("s1", "Now, step one. Slide A has many layers of flat cells. This stratified lining resists scraping from swallowed food. It's the esophagus."),
         ("s2", "Now, step two. Slide B has pits that open into glands. Gastric pits mean the stomach."),
         ("s3", "Now, step three. Slide C has villi, with microvilli on its cells. They boost the surface for absorbing food. That's the small intestine."),
         ("s4", "Now, step four. Slide D has crypts packed with mucus making goblet cells, and no villi. That's the colon, which absorbs water."),
         ("s5", "The mucus helps drying waste slide along. And with no villi, the colon isn't built for absorbing most nutrients."),
         ("m1", "A common mistake: thinking the colon has villi. Villi belong to the small intestine. The colon has crypts only."),
         ("m2", "Another one: thinking the stomach absorbs most food. It absorbs very little, mainly some water, alcohol, and a few drugs."),
         ("try", "Now, your turn. A new slide shows finger shaped projections, and cells with a fuzzy brush border. Which organ is it, and which wall layer?"),
         ("pause", PAUSE),
         ("ans1", "Finger shaped projections are villi, and the fuzzy brush border is microvilli. That's the small intestine."),
         ("ans2", "Villi are part of the lining, so this is the mucosa, the innermost layer."),
         ("recap", "Now, to recap. Layered flat cells, esophagus. Pits, stomach. Villi, small intestine. Crypts without villi, colon."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", diagram=slides18(qs=True), items=[it("hook", "Four slides, four organs: match them", "bullet"),
               it("q", "A flat layers · B pits · C villi · D crypts, no villi", "note")]),
          dict(from_="strat", section="STRATEGY", items=[it("strat", "What must the lining do? Match structure to job", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", head="The gut wall, inside out", diagram=wall18((0, 0, 0, 0), hl=1),
               items=[it("k1", "Mucosa · submucosa · muscularis · serosa", "bullet"), it("k2", "The mucosa (lining) changes with the job", "bullet"),
                      it("k3", "Protect · secrete · absorb food · absorb water", "bullet")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Match each slide", diagram=slides18({"A": 0, "B": 1, "C": 2, "D": 3}),
               items=[it("s1", "A: stratified, resists scraping → esophagus"), it("s2", "B: gastric pits → stomach"), it("s3", "C: villi + microvilli → small intestine"),
                      it("s4", "D: crypts + goblet cells, no villi → colon"), it("s5", "Mucus helps waste slide · colon absorbs water", "good")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Colon has villi → crypts only", "warn"),
               it("m2", "✗ Stomach absorbs most food → very little: some water, alcohol, drugs", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=try18(1),
               items=[it("try", "Fingers + fuzzy brush border → organ? layer?", "bullet"), it("ans1", "Villi + microvilli → small intestine"),
                      it("ans2", "Villi are lining → mucosa", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Flat layers → esophagus · pits → stomach · villi → small intestine · crypts → colon", "good")])])

LIN2 = {"w": 900, "h": 720, "parts": slides18(qs=False)["parts"]}
video(id="aps-18", slug="name-that-lining", level="R", short=True, pair="apx-18", title="Name That Lining",
  topic="matching a gut lining to its organ: crypts with goblet cells and no villi",
  blurb="Layers of flat cells = esophagus. Gastric pits = stomach. Villi and microvilli = small intestine.\nCrypts full of goblet cells and no villi = colon, which absorbs water.\n\n",
  tags=["histology", "colon", "goblet cells", "villi", "gut lining"],
  lines=[("hook", "A microscope slide shows deep crypts full of mucus cells, but no villi. Which part of the gut is it from?"),
         ("plan", "Plan: match each lining's shape to its job."),
         ("s1", "Many layers of flat cells resist scraping. That's the esophagus."),
         ("s2", "Pits opening into glands mean the stomach."),
         ("s3", "Villi, for absorbing food, mean the small intestine."),
         ("s4", "But slide D has crypts with mucus cells, and no villi."),
         ("pause", "Pause now! Which organ is it?"),
         ("answer", "The colon! It absorbs water, and its mucus helps waste move along."),
         ("cta", CTA_S)],
  scenes=[dict(from_="hook", section="CAN YOU SOLVE IT?", diagram=slides18(qs=True), items=[it("hook", "Crypts + mucus cells, no villi: which organ?", "bullet"), it("plan", "Match the shape to the job", "good")]),
          dict(from_="s1", section="MATCH THE LINING", diagram=slides18({"A": 0, "B": 1}), items=[it("s1", "A: flat layers → esophagus"), it("s2", "B: pits → stomach")]),
          dict(from_="s3", section="MATCH THE LINING", pause=True, diagram=slides18({"A": None, "B": None, "C": 0, "D": 3}),
               items=[it("s3", "C: villi → small intestine"), it("s4", "D: crypts, goblet cells, no villi"), it("pause", "Pause: which organ is D?", "bullet"), it("answer", "Colon!", "answer")])])

# ---------- 19  belly map ----------
def facing(side): return {"right": "your left", "left": "your right"}[side]     # a diagram that faces you is a mirror
check((facing("right"), facing("left")), ("your left", "your right"))
TORSO = [(170, 80), (730, 80), (760, 300), (740, 720), (160, 720), (140, 300)]
NAVEL = (450, 400)
COLON = {"asc": [(290, 600), (270, 470), (265, 330), (275, 250)], "tr": [(275, 250), (380, 275), (520, 270), (630, 230)],
         "desc": [(630, 230), (645, 360), (650, 520), (640, 600)], "sig": [(640, 600), (600, 650), (520, 630), (470, 660), (455, 700)]}
def belly19(shows=None, pain=None, q=None, labels=True, dot=None, dot_ans=None):
    sh = shows or {}
    out = [poly(TORSO, "#fbefe9"), wire((450, 90), (450, 710), color="#cfc6dd", w=3, dash=[10, 10]), wire((150, 400), (750, 400), color="#cfc6dd", w=3, dash=[10, 10]),
           circ(*NAVEL, 10, "#c48a6a", stroke=False), lab(160, 40, "patient's RIGHT", 28, ACC), lab(740, 40, "patient's LEFT", 28, ACC),
           poly([(160, 130), (420, 120), (400, 200), (300, 235), (170, 230)], "#c9876f"), lab(260, 170, "liver", 24, "#ffffff"),
           poly([(640, 140), (720, 150), (720, 210), (660, 200)], "#a9729c"), lab(690, 120, "spleen", 22, "#8a4f7c")]
    if labels:
        for name, txt in (("RUQ", (385, 372)), ("LUQ", (515, 372)), ("RLQ", (385, 430)), ("LLQ", (515, 430))):
            out.append(lab(*txt, name, 24, MUTED, show=sh.get("quad")))
    col = "#e8b27a"
    out += [circ(295, 610, 30, col, stroke=False, show=sh.get("cec")), wire((300, 630), (320, 680), color="#d98f4e", w=12, show=sh.get("cec")),
            lab(222, 612, "cecum", 22, INK, "right", show=sh.get("cec")), lab(330, 700, "appendix", 22, INK, "left", show=sh.get("cec"))]
    for key, nm, pos in (("asc", "ascending", (230, 440)), ("tr", "transverse", (450, 300)), ("desc", "descending", (690, 440)), ("sig", "sigmoid", (560, 690))):
        out += [curve(*COLON[key], color=col, w=30, grow=True, show=sh.get(key)), lab(*pos, nm, 22, INK, "right" if key == "asc" else "left" if key == "desc" else "center", show=sh.get(key))]
    out += [lab(250, 252, "hepatic flexure", 20, MUTED, "right", show=sh.get("asc")), lab(650, 212, "splenic flexure", 20, MUTED, "left", show=sh.get("tr")),
            circ(455, 705, 14, "#d98f4e", stroke=False, show=sh.get("sig")), lab(480, 735, "rectum", 22, INK, "left", show=sh.get("sig"))]
    if pain is not None:
        out += [circ(*NAVEL, 40, "rgba(224,90,79,.35)", stroke=False, show=pain[0]), arrow((430, 430), (320, 590), RED, show=pain[1]), ell(300, 620, 80, 70, RED, 7, show=pain[1])]
    if dot is not None: out += [circ(270, 640, 26, RED, stroke=False), lab(270, 595, "pain here?", 26, RED)]
    if dot_ans is not None: out += [chip(450, 540, 420, 60, "patient's RIGHT lower", GOOD, 28, show=dot_ans)]
    if q: out.append(lab(450, 520, q, 64, BAD))
    return {"w": 900, "h": 760, "parts": out}

video(id="apx-19", slug="belly-map-appendicitis", level="R", title="Belly Map: Where Does Appendicitis Hurt?", short_id="aps-19",
  topic="abdominal quadrants, the route of the colon (cecum to rectum), reading a diagram that faces you, and where appendicitis pain settles",
  tags=["abdominal quadrants", "colon", "large intestine", "appendix", "appendicitis", "hepatic flexure", "splenic flexure", "anatomical position", "digestive system"],
  lines=[("hook", "Appendicitis pain often starts near the belly button, then moves. Where does it end up? First, you need to read the belly map correctly."),
         ("q", "On a diagram of a patient facing you, trace the colon from the cecum to the rectum. Then find where appendicitis pain settles."),
         ("strat", "Here is our strategy. Switch to the patient's point of view. Then follow the colon around the belly, like a frame."),
         ("k1", "Now, key concept one. A diagram that faces you is like a mirror. The patient's right side is on your left."),
         ("k2", "Now, key concept two. Two lines through the navel split the belly into four quadrants. Upper right, upper left, lower right, and lower left."),
         ("k3", "Now, key concept three. The small intestine joins the large intestine at the cecum. The appendix hangs from the cecum."),
         ("s1", "Now, step one. The cecum sits in the patient's right lower quadrant. On the diagram, that's your lower left."),
         ("s2", "Now, step two. The ascending colon climbs up the patient's right side, to the hepatic flexure, under the liver."),
         ("s3", "Now, step three. The transverse colon crosses the belly, to the splenic flexure, near the spleen on the patient's left."),
         ("s4", "Now, step four. The descending colon runs down the patient's left side. Then the S shaped sigmoid colon leads to the rectum."),
         ("s5", "Now, step five. Appendicitis pain often starts near the navel. Then it moves to the right lower quadrant, over the appendix."),
         ("s6", "On the facing diagram, that's your lower left corner. Always say it from the patient's side: the right lower quadrant."),
         ("m1", "A common mistake: drawing the ascending colon on your right. It's on the patient's right, which is your left."),
         ("m2", "Another one: mixing up the flexures. Hepatic means liver, on the right. Splenic means spleen, on the left."),
         ("try", "Now, your turn. On a facing diagram, a patient's pain is in your lower left corner. Which quadrant is that for the patient?"),
         ("pause", PAUSE),
         ("ans1", "Your left is the patient's right. So your lower left corner is the patient's lower right."),
         ("ans2", "It's the right lower quadrant, where appendicitis pain often settles."),
         ("recap", "Now, to recap. Use the patient's view. Cecum, ascending colon, hepatic flexure, transverse, splenic flexure, descending, sigmoid, rectum."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", diagram=belly19(shows={"quad": None, "cec": "x", "asc": "x", "tr": "x", "desc": "x", "sig": "x"}, q="?", labels=False),
               items=[it("hook", "Appendicitis pain moves… where to?", "bullet"), it("q", "Trace the colon, cecum to rectum · find the pain", "note")]),
          dict(from_="strat", section="STRATEGY", items=[it("strat", "Use the patient's view · follow the colon around the belly", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", head="Read a facing diagram", diagram=belly19(shows={"quad": 1, "cec": 2, "asc": "x", "tr": "x", "desc": "x", "sig": "x"}),
               items=[it("k1", "Facing you: patient's right = your left", "bullet"), it("k2", "Two lines through the navel → 4 quadrants", "bullet"),
                      it("k3", "Small intestine → cecum · appendix hangs from it", "bullet")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Trace the colon", diagram=belly19(shows={"cec": 0, "asc": 1, "tr": 2, "desc": 3, "sig": 3}),
               items=[it("s1", "Cecum: patient's right lower = your lower left"), it("s2", "Ascending → hepatic flexure (liver)"),
                      it("s3", "Transverse → splenic flexure (spleen)"), it("s4", "Descending → sigmoid → rectum")]),
          dict(from_="s5", section="WORKED SOLUTION", head="Where appendicitis pain settles", diagram=belly19(pain=(0, 0), shows={"asc": "x", "tr": "x", "desc": "x", "sig": "x"}),
               items=[it("s5", "Starts near the navel → moves to the right lower quadrant"), it("s6", "Your lower left = patient's right lower", "good")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Ascending colon on your right → it's on the patient's right", "warn"),
               it("m2", "✗ Flexures swapped → hepatic = liver (right) · splenic = spleen (left)", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=belly19(shows={"cec": "x", "asc": "x", "tr": "x", "desc": "x", "sig": "x"}, labels=False, dot=True, dot_ans=2),
               items=[it("try", "Pain at YOUR lower left → patient's quadrant?", "bullet"), it("ans1", "Your left = patient's right"), it("ans2", "Right lower quadrant", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Patient's view · cecum → ascending → hepatic flexure → transverse → splenic flexure → descending → sigmoid → rectum", "good")])])

video(id="aps-19", slug="belly-map-appendicitis", level="R", short=True, pair="apx-19", title="Belly Map: Appendicitis",
  topic="finding the right lower quadrant on a diagram that faces you",
  blurb="On a diagram facing you, the patient's right is on your left.\nThe appendix hangs from the cecum in the patient's right lower quadrant, so appendicitis pain (often starting near the navel) settles in YOUR lower left corner of the diagram.\n\n",
  tags=["abdominal quadrants", "appendix", "appendicitis", "anatomical position"],
  lines=[("hook", "A diagram shows a patient facing you. Appendicitis pain settles over the appendix. Which corner of the diagram do you point to?"),
         ("plan", "Plan: switch to the patient's point of view."),
         ("s1", "Facing you, the patient's right side is on your left."),
         ("s2", "The appendix hangs from the cecum, in the patient's right lower quadrant."),
         ("s3", "The pain of appendicitis often starts near the navel, then moves there."),
         ("s4", "So find the patient's right side, then go low."),
         ("pause", "Pause now! Which corner of the diagram is it?"),
         ("answer", "Your lower left corner! That's the patient's right lower quadrant."),
         ("cta", CTA_S)],
  scenes=[dict(from_="hook", section="CAN YOU SOLVE IT?", diagram=belly19(shows={"cec": "x", "asc": "x", "tr": "x", "desc": "x", "sig": "x"}, labels=False, q="?"),
               items=[it("hook", "Appendicitis: which corner of the diagram?", "bullet"), it("plan", "Use the patient's point of view", "good")]),
          dict(from_="s1", section="PATIENT'S VIEW", diagram=belly19(shows={"cec": "x", "asc": "x", "tr": "x", "desc": "x", "sig": "x", "quad": 0}),
               items=[it("s1", "Facing you: patient's right = your left"), it("s2", "Appendix hangs from the cecum")]),
          dict(from_="s3", section="PATIENT'S VIEW", pause=True, diagram=belly19(shows={"cec": 3, "asc": "x", "tr": "x", "desc": "x", "sig": "x"}, pain=(0, 3)),
               items=[it("s3", "Pain starts at the navel, then moves"), it("s4", "Patient's right, then low"), it("pause", "Pause: which corner?", "bullet"), it("answer", "Your lower left = patient's RLQ!", "answer")])])

# ---------- 20  secretin and CCK (S) ----------
SIGNALS20 = {"acid": ("Secretin", "pancreas → bicarbonate"), "fat or protein": ("CCK", "pancreas → enzymes · gallbladder contracts")}
def hormone(sig): return SIGNALS20[sig][0]
check((hormone("acid"), hormone("fat or protein")), ("Secretin", "CCK"))
BILE20 = ["Hepatic ducts", "Common hepatic duct", "+ cystic duct", "Common bile duct", "Duodenum"]
def switch20(shows):
    a, b, c, d = shows
    out = [box(200, 20, 500, 80, "Chyme enters the duodenum", 30, "#fff4d6", INK, GOLD)]
    for x, sig, hor, eff, (s1, s2) in ((30, "Acid", "Secretin", ["Pancreas: bicarbonate"], (a, b)), (460, "Fat + protein", "CCK", ["Pancreas: enzymes", "Gallbladder: squeezes bile"], (c, d))):
        out += [arrow((450, 100), (x + 205, 160), MUTED, show=s1), box(x, 165, 410, 80, sig, 30, show=s1), arrow((x + 205, 245), (x + 205, 300), MUTED, show=s1),
                chip(x + 205, 340, 260, 70, hor, ACC, 34, show=s1), arrow((x + 205, 375), (x + 205, 440), MUTED, show=s2)]
        out += [box(x, 445 + i * 95, 410, 80, e, 26, "#e1f3e8", INK, GOOD, show=s2) for i, e in enumerate(eff)]
    out += [lab(235, 560, "neutralizes the acid", 26, GOOD, show=b), lab(665, 655, "digest fat and protein", 26, GOOD, show=d)]
    return {"w": 900, "h": 690, "parts": out}
def bile20(shows=(None, None, None), gb=True, trickle=None, q=None):
    a, b, c = shows
    out = [poly([(120, 60), (520, 60), (500, 170), (380, 220), (140, 200)], "#c9876f"), lab(320, 120, "liver", 30, "#ffffff"),
           wire((230, 190), (330, 280), color="#3a9a5b", w=12, show=a), wire((430, 190), (330, 280), color="#3a9a5b", w=12, show=a), lab(200, 240, "hepatic ducts", 24, INK, "right", show=a),
           wire((330, 280), (330, 420), color="#3a9a5b", w=14, show=a), lab(310, 350, "common hepatic duct", 24, INK, "right", show=a)]
    if gb:
        out += [ell(600, 330, 70, 110, "#3a9a5b", 10), circ(600, 330, 60, "rgba(58,154,91,.35)", stroke=False), lab(600, 470, "gallbladder", 26, INK),
                curve((560, 400), (450, 430), (330, 420), color="#3a9a5b", w=12, show=b), lab(450, 392, "cystic duct", 24, INK, show=b)]
    else:
        out += [ell(600, 330, 70, 110, GREY, 6), wire((540, 240), (660, 420), color=BAD, w=10), wire((660, 240), (540, 420), color=BAD, w=10), lab(600, 470, "gallbladder removed", 26, BAD)]
    out += [wire((330, 420), (330, 600), color="#3a9a5b", w=16, show=c), lab(350, 520, "common bile duct", 24, INK, "left", show=c),
            rect(150, 600, 520, 90, "duodenum", "#f7dfe4", 30, INK, stroke=MUTED, r=40, show=c)]
    if trickle is not None:
        out += [*[circ(330, 440 + k * 36, 8, "#3a9a5b", stroke=False, show=trickle) for k in range(4)], lab(380, 560, "trickles in all the time", 26, GOOD, "left", show=trickle)]
    if q: out.append(lab(600, 600, q, 60, BAD))
    return {"w": 900, "h": 720, "parts": out}

video(id="apx-20", slug="duodenum-switchboard-secretin-cck", level="S", title="The Duodenum's Switchboard: Secretin and CCK", short_id="aps-20",
  topic="the duodenal hormones secretin and CCK, what they trigger, and the route of bile from liver to duodenum",
  tags=["secretin", "CCK", "cholecystokinin", "duodenum", "pancreas", "bile", "gallbladder", "common bile duct", "digestive hormones", "digestive system"],
  lines=[("hook", "Your duodenum works like a switchboard. When food arrives, it sends hormone messages that call for exactly the right help."),
         ("q", "Acidic chyme arrives from the stomach, full of fat and protein. Which hormones are released, and what does each one trigger?"),
         ("strat", "Here is our strategy. Match each signal in the food to its hormone. Then follow each hormone to its target."),
         ("k1", "Now, key concept one. The duodenum is the first part of the small intestine. Its wall releases hormones into the blood."),
         ("k2", "Now, key concept two. The liver makes bile, and the gallbladder stores and concentrates it. Bile salts break fat into small droplets."),
         ("k3", "Now, key concept three. The pancreas sends digestive enzymes and bicarbonate into the duodenum."),
         ("s1", "Now, step one. Acid from the stomach triggers a hormone called secretin."),
         ("s2", "Now, step two. Secretin tells the pancreas to release bicarbonate, which neutralizes the acid."),
         ("s3", "Now, step three. Fat and protein trigger a second hormone, C C K."),
         ("s4", "Now, step four. C C K tells the pancreas to release enzymes, and makes the gallbladder contract and squeeze out bile."),
         ("s5", "Now, step five. Follow the bile. The hepatic ducts join into the common hepatic duct, which meets the cystic duct from the gallbladder."),
         ("s6", "Together they form the common bile duct, which empties into the duodenum."),
         ("m1", "A common mistake: swapping the hormones. Secretin answers acid with bicarbonate. C C K answers fat and protein with enzymes and bile."),
         ("m2", "Another one: thinking the gallbladder makes bile. The liver makes it. The gallbladder only stores and concentrates it."),
         ("try", "Now, your turn. A person has had their gallbladder removed. Do they still make bile? And why are big, fatty meals harder to digest?"),
         ("pause", PAUSE),
         ("ans1", "Yes. The liver still makes bile. But with no gallbladder to store it, bile trickles into the duodenum all the time."),
         ("ans2", "So there's no big squeeze of bile when a fatty meal arrives. Large amounts of fat are harder to digest."),
         ("recap", "Now, to recap. Acid, secretin, bicarbonate. Fat and protein, C C K, enzymes and bile. The liver makes bile, and the gallbladder stores it."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", diagram={"w": 900, "h": 690, "parts": switch20((0, 0, 0, 0))["parts"][:1] + [lab(450, 330, "?", 120, BAD)]},
               items=[it("hook", "The duodenum calls for help with hormones", "bullet"), it("q", "Acidic, fatty, protein-rich chyme → which hormones? what do they do?", "note")]),
          dict(from_="strat", section="STRATEGY", items=[it("strat", "Signal → hormone → target", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", items=[it("k1", "Duodenum: first part of the small intestine · releases hormones", "bullet"),
               it("k2", "Liver makes bile · gallbladder stores and concentrates it", "bullet"), it("k3", "Pancreas: enzymes + bicarbonate", "bullet")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Signal → hormone → target", diagram=switch20((0, 1, 2, 3)),
               items=[it("s1", "Acid → secretin"), it("s2", "Secretin → pancreatic bicarbonate"), it("s3", "Fat + protein → CCK (cholecystokinin)"),
                      it("s4", "CCK → pancreatic enzymes + gallbladder contracts", "good")]),
          dict(from_="s5", section="WORKED SOLUTION", head="Follow the bile", diagram=bile20((0, 0, 1)),
               items=[it("s5", "Hepatic ducts → common hepatic duct + cystic duct"), it("s6", "→ common bile duct → duodenum", "good")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Swapped hormones → secretin: bicarbonate · CCK: enzymes + bile", "warn"),
               it("m2", "✗ Gallbladder makes bile → the liver makes it", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=bile20(gb=False, trickle=1),
               items=[it("try", "Gallbladder removed: still make bile? Why are big fatty meals harder?", "bullet"),
                      it("ans1", "Yes: the liver makes it · it trickles in all the time"), it("ans2", "No big squeeze for a fatty meal → harder to digest", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Acid → secretin → bicarbonate · fat/protein → CCK → enzymes + bile", "good")])])

video(id="aps-20", slug="secretin-or-cck", level="S", short=True, pair="apx-20", title="Secretin or CCK?",
  topic="which duodenal hormone brings bile",
  blurb="Acid in the duodenum → secretin → pancreatic bicarbonate.\nFat and protein → CCK → pancreatic enzymes and gallbladder contraction, which pushes bile into the duodenum.\n\n",
  tags=["secretin", "CCK", "bile", "gallbladder", "duodenum"],
  lines=[("hook", "Acidic, fatty food enters the duodenum. Two hormones go out. Which one calls for bile?"),
         ("plan", "Plan: match each food signal to its hormone."),
         ("s1", "Acid triggers secretin."),
         ("s2", "Secretin tells the pancreas to send bicarbonate, to neutralize the acid."),
         ("s3", "Fat and protein trigger C C K."),
         ("s4", "C C K also calls for pancreatic enzymes."),
         ("pause", "Pause now! Which hormone brings the bile?"),
         ("answer", "C C K! It makes the gallbladder contract, and push bile into the duodenum."),
         ("cta", CTA_S)],
  scenes=[dict(from_="hook", section="CAN YOU SOLVE IT?", diagram={"w": 900, "h": 690, "parts": switch20((0, 0, 0, 0))["parts"][:1] + [lab(450, 330, "?", 120, BAD)]},
               items=[it("hook", "Acidic, fatty food: which hormone calls for bile?", "bullet"), it("plan", "Match signal → hormone", "good")]),
          dict(from_="s1", section="SIGNAL → HORMONE", diagram=switch20((0, 1, "x", "x")), items=[it("s1", "Acid → secretin"), it("s2", "Secretin → bicarbonate")]),
          dict(from_="s3", section="SIGNAL → HORMONE", pause=True, diagram=switch20((None, None, 0, 3)),
               items=[it("s3", "Fat + protein → CCK"), it("s4", "CCK → pancreatic enzymes"), it("pause", "Pause: which brings bile?", "bullet"), it("answer", "CCK: gallbladder squeezes!", "answer")])])

# =====================================================================
# Immune 21-25
# =====================================================================

# ---------- 21  antibody detective ----------
CARDS21 = [("Made first · activates complement", "IgM"), ("Crosses the placenta · most in blood", "IgG"), ("In milk, tears, saliva, mucus", "IgA"),
           ("Arms mast cells · allergy, worms", "IgE"), ("Receptor on new B cells, with IgM", "IgD")]
SIG21 = {"IgM": "first", "IgG": "placenta", "IgA": "milk", "IgE": "mast", "IgD": "receptor"}
for clue, ig in CARDS21: assert SIG21[ig] in clue.lower().replace("made first", "first"), (clue, ig)
check(sorted(ig for _, ig in CARDS21), ["IgA", "IgD", "IgE", "IgG", "IgM"])
def rot(p, a, c=(0, 0)):
    a = math.radians(a); x, y = p
    return (c[0] + x * math.cos(a) - y * math.sin(a), c[1] + x * math.sin(a) + y * math.cos(a))
def yab(x, y, s=1.0, ang=0, color=ACC, **kw):
    """A Y-shaped antibody: the fork at (x, y), the stem pointing down when ang = 0."""
    st, al, ar = (rot((0, 46 * s), ang)), rot((-30 * s, -36 * s), ang), rot((30 * s, -36 * s), ang)
    f = lambda p: (x + p[0], y + p[1])
    return [wire(f(st), (x, y), color=color, w=9, **kw), wire(f(al), (x, y), f(ar), color=color, w=9, **kw)]
def shapes21(shows=(None, None, None)):
    a, b, c = shows
    out = [*yab(150, 330, 1.6, show=a), lab(150, 470, "IgG · one Y", 30, INK, show=a), lab(150, 510, "(also IgD, IgE)", 24, MUTED, show=a)]
    out += [*yab(450, 260, 1.3, 0, BLUE, show=b), *yab(450, 400, 1.3, 180, BLUE, show=b), lab(450, 510, "IgA · often a pair", 30, INK, show=b)]
    out += [x for k in range(5) for x in yab(*rot((0, -86), k * 72, (750, 330)), 1.0, k * 72 + 180, RED, show=c)] + [lab(750, 510, "IgM · five Ys", 30, INK, show=c)]
    return {"w": 900, "h": 580, "parts": out}
def cards21(shows=None, qs=True):
    out = []
    for i, (clue, ig) in enumerate(CARDS21):
        y = 20 + i * 140
        out += [rect(10, y, 700, 110, None, "#ffffff", stroke=MUTED, r=16), circ(56, y + 55, 28, SOFT, str(i + 1), stroke=False, size=28, tc=ACC),
                lab(100, y + 55, clue, 25, INK, "left")]
        sh = None if shows is None else shows[i]
        if shows is not None and sh != "x": out.append(chip(805, y + 55, 170, 64, ig, ACC, 34, show=sh))
        elif qs: out.append(chip(805, y + 55, 120, 64, "?", GREY, 34))
    return {"w": 900, "h": 720, "parts": out}
def baby21(shows=(None, None)):
    a, b = shows
    out = [circ(250, 300, 150, "#fbe5e1", stroke=RED, lw=5), lab(250, 120, "before birth", 30, INK), circ(250, 330, 60, "#ffffff", "baby", stroke=MUTED, lw=4, size=26),
           lab(250, 500, "placenta", 26, MUTED), *yab(200, 220, .8, show=a), *yab(300, 220, .8, show=a), chip(250, 560, 160, 60, "IgG", ACC, 32, show=a),
           rect(560, 230, 240, 170, None, "#ffffff", stroke=MUTED, r=40), lab(680, 205, "breast milk", 28, MUTED), lab(680, 120, "after birth", 30, INK),
           *yab(630, 300, .7, 0, BLUE, show=b), *yab(630, 380, .7, 180, BLUE, show=b), *yab(730, 300, .7, 0, BLUE, show=b), *yab(730, 380, .7, 180, BLUE, show=b),
           chip(680, 560, 160, 60, "IgA", BLUE, 32, show=b)]
    return {"w": 900, "h": 640, "parts": out}

video(id="apx-21", slug="antibody-detective", level="R", title="Antibody Detective: Which Ig Is It?", short_id="aps-21",
  topic="the five antibody classes (IgG, IgA, IgM, IgD, IgE) and the signature clue for each",
  tags=["antibodies", "immunoglobulins", "IgG", "IgA", "IgM", "IgD", "IgE", "placenta", "breast milk", "immune system"],
  lines=[("hook", "Five antibody classes, and five clue cards. Can you match each clue to the right antibody class?"),
         ("q", "Card one is made first. Card two crosses the placenta. Card three is in milk. Card four arms mast cells. Card five is a receptor."),
         ("strat", "Here is our strategy. Learn one signature fact for each class. Then look for that fact in each clue."),
         ("k1", "Now, key concept one. Antibodies, also called immunoglobulins, are Y shaped proteins made by plasma cells. Each binds a specific antigen."),
         ("k2", "Now, key concept two. There are five classes. Their names are I g, plus a letter. G, A, M, D, or E."),
         ("k3", "Now, key concept three. Shapes differ. I g G is a single Y. I g A often comes in pairs. I g M joins five."),
         ("s1", "Now, step one. Card one, made first, and activates complement. That's I g M, the first responder in a new infection."),
         ("s2", "Now, step two. Card two, crosses the placenta. Only I g G can do that. It's also the most common antibody in blood."),
         ("s3", "Now, step three. Card three, found in milk, tears, saliva and mucus. That's I g A, guarding the body's linings."),
         ("s4", "Now, step four. Card four, arms mast cells. That's I g E, behind allergies, and the defense against parasitic worms."),
         ("s5", "Now, step five. Card five, a receptor on new B cells, alongside I g M. That's I g D."),
         ("s6", "A memory trick. M is made first. G goes to the growing baby. A guards the linings. And E means allergy."),
         ("m1", "A common mistake: saying I g A crosses the placenta. I g A reaches the baby in breast milk. Only I g G crosses."),
         ("m2", "Another one: thinking I g G comes first. In a new infection, I g M comes first, and then I g G takes over."),
         ("try", "Now, your turn. A newborn baby is protected by its mother's antibodies. Which class came across the placenta, and which comes in breast milk?"),
         ("pause", PAUSE),
         ("ans1", "Before birth, I g G crossed the placenta. It's the only class that can."),
         ("ans2", "After birth, breast milk delivers I g A, which protects the baby's gut."),
         ("recap", "Now, to recap. M comes first, G crosses the placenta, A is in milk and mucus, E arms mast cells, D is a receptor."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", diagram=cards21(), items=[it("hook", "Five clue cards → IgG, IgA, IgM, IgD or IgE?", "bullet"),
               it("q", "Made first · crosses placenta · milk and mucus · arms mast cells · B-cell receptor", "note")]),
          dict(from_="strat", section="STRATEGY", items=[it("strat", "One signature fact per class · find it in the clue", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", head="Five classes, three shapes", diagram=shapes21((0, 2, 2)),
               items=[it("k1", "Y-shaped proteins from plasma cells · bind one antigen", "bullet"), it("k2", "Five classes: Ig + G, A, M, D, E", "bullet"),
                      it("k3", "IgG one Y · IgA often a pair · IgM five Ys", "bullet")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Crack each clue", diagram=cards21([0, 1, 2, 3, 4]),
               items=[it("s1", "Made first, complement → IgM"), it("s2", "Crosses the placenta → IgG"), it("s3", "Milk, tears, mucus → IgA"),
                      it("s4", "Arms mast cells → IgE"), it("s5", "B-cell receptor → IgD"), it("s6", "M first · G to the growing baby · A linings · E allergy", "good")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ IgA crosses the placenta → only IgG does", "warn"),
               it("m2", "✗ IgG comes first → IgM first, then IgG", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=baby21((1, 2)),
               items=[it("try", "Newborn: which class crossed the placenta? Which comes in milk?", "bullet"), it("ans1", "Before birth: IgG crosses the placenta"),
                      it("ans2", "After birth: IgA in breast milk", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "M first · G placenta · A milk and mucus · E mast cells · D B-cell receptor", "good")])])

video(id="aps-21", slug="which-antibody-crosses-the-placenta", level="R", short=True, pair="apx-21", title="Which Antibody Crosses the Placenta?",
  topic="the antibody class that crosses the placenta",
  blurb="IgM is made first. IgA guards mucus and is in breast milk. IgE arms mast cells.\nIgG, the most common antibody in blood, is the only class that crosses the placenta.\n\n",
  tags=["antibodies", "IgG", "placenta", "passive immunity", "immunoglobulins"],
  lines=[("hook", "A baby is born already protected by antibodies from mom. Which antibody class crossed the placenta?"),
         ("plan", "Plan: match the clue to each class's signature job."),
         ("s1", "First, I g M. It's made first, in a new infection."),
         ("s2", "Next, I g A. It guards mucus, and comes in breast milk."),
         ("s3", "Then, I g E. It arms mast cells in allergies."),
         ("s4", "And one class makes up most of the antibody in your blood."),
         ("pause", "Pause now! Which class crosses the placenta?"),
         ("answer", "I g G! It's the only antibody class that crosses the placenta."),
         ("cta", CTA_S)],
  scenes=[dict(from_="hook", section="CAN YOU SOLVE IT?", diagram={"w": 900, "h": 640, "parts": [p for p in baby21()["parts"] if p.get("text") not in ("IgG", "IgA")]},
               items=[it("hook", "Mom's antibodies cross the placenta: which class?", "bullet"), it("plan", "Match each class's signature job", "good")]),
          dict(from_="s1", section="SIGNATURE JOBS", diagram=cards21([0, "x", 1, 2, "x"]), items=[it("s1", "IgM: made first"), it("s2", "IgA: mucus, breast milk"), it("s3", "IgE: arms mast cells")]),
          dict(from_="s4", section="SIGNATURE JOBS", pause=True, diagram=cards21([None, 2, None, None, "x"]),
               items=[it("s4", "Most of the antibody in blood…"), it("pause", "Pause: which crosses the placenta?", "bullet"), it("answer", "IgG!", "answer")])])

# ---------- 22  active or passive ----------
IMM22 = [("Catching chickenpox", "natural", "active"), ("A vaccine", "artificial", "active"), ("Antibodies from mom (placenta, milk)", "natural", "passive"),
         ("Shot of immune globulin", "artificial", "passive")]
def kind22(own, shot): return ("artificial" if shot else "natural", "active" if own else "passive")
check([kind22(*x) for x in [(True, False), (True, True), (False, False), (False, True)]], [(n, a) for _, n, a in IMM22])
HALF = 21                                                     # IgG half-life ≈ 3 weeks
DX = lambda d: 120 + d * 7.6; DY = lambda v: 560 - v * 420
def act(d): return 0 if d < 7 else min(1, (d - 7) / 14) ** 1.5
def pas(d): return .5 ** (d / HALF)
check(round(pas(90), 2), .05)
def levels22(shows=(None, None)):
    a, b = shows
    out = axes(120, 560, 700, 460, [(0, "0"), (30, "30"), (60, "60"), (90, "90")], [], DX, DY, "days after", "antibody level")
    out += [curve(*[(DX(d), DY(act(d))) for d in range(0, 91, 2)], color=GOOD, w=7, show=a), lab(DX(60), DY(1) - 30, "active: slow start, lasts (memory)", 26, GOOD, show=a),
            curve(*[(DX(d), DY(pas(d))) for d in range(0, 91, 2)], color=BLUE, w=7, dash=[14, 10], show=b), lab(DX(40), DY(pas(40)) + 40, "passive: instant, fades", 26, BLUE, "left", show=b)]
    return {"w": 900, "h": 660, "parts": out}
GRIDTXT22 = {"Catching chickenpox": ("Catching", "chickenpox"), "A vaccine": ("A vaccine", ""), "Antibodies from mom (placenta, milk)": ("Antibodies from mom", "placenta or milk"),
             "Shot of immune globulin": ("Immune globulin", "shot of antibodies")}
def grid22(shows=None, items=IMM22, q=None):
    out = [lab(380, 40, "Natural", 32, ACC), lab(700, 40, "Artificial (a shot)", 32, ACC), lab(90, 200, "Active", 32, GOOD), lab(90, 480, "Passive", 32, BLUE),
           lab(90, 236, "own antibodies", 22, MUTED), lab(90, 516, "borrowed", 22, MUTED)]
    pos = {("natural", "active"): (220, 80), ("artificial", "active"): (540, 80), ("natural", "passive"): (220, 360), ("artificial", "passive"): (540, 360)}
    for (k, (x, y)) in pos.items(): out.append(rect(x, y, 300, 260, None, "#ffffff", stroke=MUTED, r=18))
    for i, (name, n, a) in enumerate(items):
        x, y = pos[(n, a)]; sh = None if shows is None else shows[i]
        if sh == "x": continue
        l1, l2 = GRIDTXT22[name]; out.append(lab(x + 150, y + 110, l1, 28, INK, show=sh))
        if l2: out.append(lab(x + 150, y + 150, l2, 24, MUTED, show=sh))
    if q: out.append(lab(*q))
    return {"w": 900, "h": 660, "parts": out}

video(id="apx-22", slug="active-or-passive-immunity", level="R", title="Active or Passive? Four Ways to Be Immune", short_id="aps-22",
  topic="natural and artificial, active and passive immunity, and why only active immunity makes memory",
  tags=["active immunity", "passive immunity", "natural immunity", "artificial immunity", "vaccine", "memory cells", "immune globulin", "antibodies", "immune system"],
  lines=[("hook", "Catching chickenpox, getting a vaccine, and drinking breast milk all give immunity. But they're not the same kind. Can you sort them?"),
         ("q", "Classify four cases: catching chickenpox, a vaccine, antibodies passing to a baby from mom, and a shot of ready made antibodies."),
         ("strat", "Here is our strategy. Ask two questions. Did your own body make the antibodies? And did it happen naturally, or from a shot?"),
         ("k1", "Now, key concept one. Active immunity means your own immune system makes antibodies and memory cells. It takes time, but it lasts."),
         ("k2", "Now, key concept two. Passive immunity means you receive ready made antibodies. They work right away, but fade within weeks to months."),
         ("k3", "Now, key concept three. Natural means it happens in everyday life. Artificial means it comes from a medical shot."),
         ("s1", "Now, step one. Catching chickenpox. Your body makes its own antibodies, after a real infection. That's natural active immunity."),
         ("s2", "Now, step two. A vaccine. Your body makes its own antibodies, but the trigger came from a shot. That's artificial active immunity."),
         ("s3", "Now, step three. Antibodies crossing the placenta, or arriving in breast milk. Ready made, from mom. That's natural passive immunity."),
         ("s4", "Now, step four. A shot of ready made antibodies, called immune globulin. That's artificial passive immunity."),
         ("s5", "Only the two active kinds make memory cells. That's why they last, and why a repeat exposure gets a faster, bigger response."),
         ("m1", "A common mistake: calling a vaccine passive, because it's a shot. A vaccine makes your own body respond, so it's active."),
         ("m2", "Another one: thinking passive immunity lasts. Borrowed antibodies break down, and no memory cells are made."),
         ("try", "Now, your turn. A person gets a shot of immune globulin. Which kind of immunity is that? Is it fast? Does it last?"),
         ("pause", PAUSE),
         ("ans1", "Ready made antibodies from a shot is artificial passive immunity."),
         ("ans2", "It works fast, right away. But it doesn't last, because no memory cells are made."),
         ("recap", "Now, to recap. Own antibodies means active, borrowed means passive. Everyday life is natural, a shot is artificial. Only active makes memory."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", diagram=grid22(shows=["x"] * 4, q=(530, 340, "?", 110, BAD)), items=[it("hook", "Chickenpox, vaccine, breast milk: same kind of immunity?", "bullet"),
               it("q", "Sort 4 cases: chickenpox · vaccine · antibodies from mom · ready-made antibody shot", "note")]),
          dict(from_="strat", section="STRATEGY", items=[it("strat", "Own antibodies? Natural or a shot?", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", head="Active vs passive", diagram=levels22((0, 1)),
               items=[it("k1", "Active: your body makes antibodies + memory · slow, lasts", "bullet"), it("k2", "Passive: ready-made antibodies · fast, fades", "bullet"),
                      it("k3", "Natural = everyday life · artificial = a medical shot", "bullet")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Sort the four cases", diagram=grid22([0, 1, 2, 3]),
               items=[it("s1", "Chickenpox → natural active"), it("s2", "Vaccine → artificial active"), it("s3", "Placenta or milk → natural passive"),
                      it("s4", "Immune globulin shot → artificial passive"), it("s5", "Only active makes memory → lasts", "good")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ A vaccine is passive (it's a shot) → it's active", "warn"),
               it("m2", "✗ Passive lasts → borrowed antibodies fade, no memory", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=levels22((None, 2)),
               items=[it("try", "Immune globulin shot: which kind? fast? lasts?", "bullet"), it("ans1", "Artificial passive"), it("ans2", "Fast · doesn't last (no memory)", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Own = active · borrowed = passive · everyday = natural · shot = artificial · only active → memory", "good")])])

video(id="aps-22", slug="active-or-passive-immunity", level="R", short=True, pair="apx-22", title="Active or Passive Immunity?",
  topic="why a vaccine gives active immunity and a ready-made antibody shot gives passive immunity",
  blurb="A vaccine makes your own body produce antibodies and memory cells: artificial ACTIVE immunity, slow but lasting.\nA shot of ready-made antibodies (immune globulin): artificial PASSIVE immunity, immediate but it fades.\n\n",
  tags=["active immunity", "passive immunity", "vaccine", "memory cells", "immune globulin"],
  lines=[("hook", "A vaccine is a shot. A shot of ready made antibodies is also a shot. So why is one active, and the other passive?"),
         ("plan", "Plan: ask who made the antibodies."),
         ("s1", "A vaccine trains your own immune system."),
         ("s2", "Your body makes its own antibodies, and memory cells."),
         ("s3", "A shot of ready made antibodies just borrows someone else's."),
         ("s4", "They work right away, but no memory is made."),
         ("pause", "Pause now! Which one is active, and which one lasts longer?"),
         ("answer", "The vaccine is active, and it lasts, thanks to memory cells. Borrowed antibodies are passive, and they fade."),
         ("cta", CTA_S)],
  scenes=[dict(from_="hook", section="CAN YOU SOLVE IT?", diagram={"w": 900, "h": 660, "parts": levels22()["parts"][:-4] + [lab(470, 330, "?", 110, BAD)]},
               items=[it("hook", "Vaccine vs antibody shot: active or passive?", "bullet"), it("plan", "Who made the antibodies?", "good")]),
          dict(from_="s1", section="WHO MADE THEM?", diagram=levels22((1, "x")),
               items=[it("s1", "Vaccine: trains your own immune system"), it("s2", "Own antibodies + memory cells")]),
          dict(from_="s3", section="WHO MADE THEM?", pause=True, diagram={"w": 900, "h": 660, "parts": levels22()["parts"][:-4] + levels22((3, 1))["parts"][-4:]},
               items=[it("s3", "Antibody shot: borrowed"), it("s4", "Works now · no memory"), it("pause", "Pause: which is active? which lasts?", "bullet"),
                      it("answer", "Vaccine: active, lasts · shot: passive, fades", "answer")])])

# ---------- 23  hypersensitivity types ----------
HYP23 = [("I", "IgE + mast cells", "minutes", "Peanut hives"), ("II", "antibodies on cells", "varies", "Myasthenia gravis"),
         ("III", "immune complexes", "days–weeks", "Serum sickness"), ("IV", "T cells", "48–72 h", "Poison ivy")]
def hyp_type(culprit, delay_h):
    if culprit == "T cells": return "IV"
    if culprit == "IgE": return "I"
    return {"receptor": "II", "complex": "III"}[culprit]
check([hyp_type(*c) for c in [("IgE", .1), ("receptor", 24), ("complex", 200), ("T cells", 60)]], ["I", "II", "III", "IV"])
check(hyp_type("T cells", 48), "IV")                                   # nickel earring rash two days later
CW23 = [100, 300, 180, 290]
def tab23(rows_show=(None,) * 4, ex_show=None, hl=None):
    xs = [20]; [xs.append(xs[-1] + w) for w in CW23]
    out = [rect(xs[j], 20, CW23[j], 70, h, SOFT, 26, ACC, stroke=False, r=.01) for j, h in enumerate(["Type", "Culprit", "Timing", "Example"])]
    for i, (t, cul, tim, ex) in enumerate(HYP23):
        y = 100 + i * 150; sh = rows_show[i]
        out += [rect(xs[0], y, CW23[0], 140, t, ACC, 40, "#ffffff", stroke=False, r=12, show=sh), rect(xs[1], y, CW23[1], 140, None, "#ffffff", stroke="#ddd6ea", r=.01, show=sh),
                lab(xs[1] + 150, y + 70, cul, 26, INK, show=sh), rect(xs[2], y, CW23[2], 140, tim, "#ffffff", 26, INK, stroke="#ddd6ea", r=.01, show=sh),
                rect(xs[3], y, CW23[3], 140, None, "#ffffff", stroke="#ddd6ea", r=.01, show=sh)]
        if ex_show is not None and ex_show[i] != "x": out.append(chip(xs[3] + 145, y + 70, 270, 60, ex, GOOD, 24, show=ex_show[i]))
    return {"w": 900, "h": 720, "parts": out}
def clock23(mark=None, ans=None, case="nickel earring", at=2):
    ticks = ["minutes", "hours", "1 day", "2 days", "3 days"]
    out = [arrow((40, 300), (860, 300), INK, w=4)] + [x for i, t in enumerate(ticks) for x in (wire((100 + i * 180, 288), (100 + i * 180, 312), color=INK, w=3), lab(100 + i * 180, 345, t, 26, MUTED))]
    out += [chip(100, 220, 200, 56, "Type I", "#b9b3c8", 26)]
    if ans is not None: out.append(chip(640, 220, 240, 56, "Type IV: 48–72 h", "#b9b3c8", 24, show=ans))
    out += [circ(100 + (at + 1) * 180, 300, 18, RED, stroke=False, show=mark), lab(100 + (at + 1) * 180, 420, f"{case} rash", 28, RED, show=mark)]
    if ans is not None: out.append(chip(460, 520, 300, 70, "Type IV · T cells", GOOD, 32, show=ans))
    return {"w": 900, "h": 620, "parts": out}

video(id="apx-23", slug="hypersensitivity-type-1-2-3-4", level="R", title="Hypersensitivity: Type I, II, III or IV?", short_id="aps-23",
  topic="classifying the four types of hypersensitivity by timing and by what does the damage",
  tags=["hypersensitivity", "allergy", "type I hypersensitivity", "IgE", "mast cells", "immune complexes", "myasthenia gravis", "serum sickness", "contact dermatitis", "immune system"],
  lines=[("hook", "Hives in minutes. A rash two days later. Joint pain from clumps of antibodies. All are hypersensitivity. But which type is which?"),
         ("q", "Classify four cases: peanut hives within minutes, myasthenia gravis, serum sickness, and a poison ivy rash that appears two days later."),
         ("strat", "Here is our strategy. First check the timing. Then ask what does the damage: I g E, antibodies on cells, antibody clumps, or T cells."),
         ("k1", "Now, key concept one. Type one is immediate. I g E coats mast cells. On a repeat exposure, they release histamine."),
         ("k2", "Now, key concept two. In type two, antibodies bind the body's own cells or receptors. In type three, antibodies form clumps called immune complexes."),
         ("k3", "Now, key concept three. Type four is delayed. T cells, not antibodies, cause the damage, usually two to three days later."),
         ("s1", "Now, step one. Peanut hives within minutes. Fast, with histamine from mast cells. That's type one."),
         ("s2", "Now, step two. Myasthenia gravis. Antibodies block the receptors muscles use to receive nerve signals. That's type two."),
         ("s3", "So muscles weaken with use, because the nerve signals can't get through."),
         ("s4", "Now, step three. Serum sickness. Antibody clumps lodge in vessels and joints, causing fever, rash and joint pain. That's type three."),
         ("s5", "Now, step four. Poison ivy. The rash appears two to three days after contact, driven by T cells. That's type four."),
         ("s6", "A memory trick is the word ACID. Allergic is one, cytotoxic is two, immune complex is three, and delayed is four."),
         ("m1", "A common mistake: calling every rash a type one allergy. If it appears days later, from T cells, it's type four."),
         ("m2", "Another one: mixing up types two and three. Type two antibodies stick to cells. Type three antibodies form floating clumps."),
         ("try", "Now, your turn. A student gets an itchy rash under a nickel earring, two days after putting it on. Which type of hypersensitivity is it?"),
         ("pause", PAUSE),
         ("ans1", "The rash is delayed by two days, and it's a contact rash. T cells cause it, not antibodies."),
         ("ans2", "So it's type four, delayed hypersensitivity, just like poison ivy."),
         ("recap", "Now, to recap. Type one, I g E and mast cells, in minutes. Two, antibodies on cells. Three, immune complexes. Four, T cells, days later."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", diagram=tab23(), items=[it("hook", "Four reactions, four types?", "bullet"),
               it("q", "Peanut hives · myasthenia gravis · serum sickness · poison ivy (2 days later)", "note")]),
          dict(from_="strat", section="STRATEGY", items=[it("strat", "Timing first · then the culprit: IgE, antibodies on cells, clumps, or T cells", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", head="Four mechanisms", diagram=tab23((0, 1, 1, 2)),
               items=[it("k1", "I: IgE on mast cells → histamine, minutes", "bullet"), it("k2", "II: antibodies on cells · III: immune complexes", "bullet"),
                      it("k3", "IV: T cells, delayed 2–3 days", "bullet")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Classify each case", diagram=tab23(ex_show=[0, 1, 3, 4]),
               items=[it("s1", "Peanut hives in minutes → I"), it("s2", "Myasthenia gravis: antibodies block receptors → II"), it("s3", "Muscles weaken with use"),
                      it("s4", "Serum sickness: clumps → III"), it("s5", "Poison ivy, days later, T cells → IV"), it("s6", "ACID: Allergic · Cytotoxic · Immune complex · Delayed", "good")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Every rash is type I → days later + T cells = IV", "warn"),
               it("m2", "✗ II vs III → II sticks to cells · III floating clumps", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=clock23(mark=None, ans=2),
               items=[it("try", "Nickel earring rash, 2 days later → which type?", "bullet"), it("ans1", "Delayed · T cells, not antibodies"), it("ans2", "Type IV", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "I IgE minutes · II antibodies on cells · III complexes · IV T cells, days", "good")])])

video(id="aps-23", slug="poison-ivy-which-hypersensitivity", level="R", short=True, pair="apx-23", title="Poison Ivy: Which Hypersensitivity?",
  topic="why a poison ivy rash is type IV (delayed) hypersensitivity",
  blurb="Type I: IgE and mast cells, minutes. Types II and III: antibodies on cells or immune complexes.\nType IV: T cells, 48–72 hours later. A poison ivy rash two days after contact is type IV.\n\n",
  tags=["hypersensitivity", "poison ivy", "contact dermatitis", "T cells", "type IV"],
  lines=[("hook", "Picture this. Poison ivy touches your skin. Two days later, an itchy rash appears. Which type of hypersensitivity is it?"),
         ("plan", "Plan: check the timing, then the culprit."),
         ("s1", "Type one is allergy, in minutes, from I g E and mast cells."),
         ("s2", "Then, types two and three are antibody attacks, on cells, or as clumps."),
         ("s3", "And type four is delayed. T cells take days to arrive."),
         ("s4", "This rash showed up two days later, and no antibodies were needed."),
         ("pause", "Pause now! Which type is it?"),
         ("answer", "Type four, delayed hypersensitivity! T cells cause the poison ivy rash."),
         ("cta", CTA_S)],
  scenes=[dict(from_="hook", section="CAN YOU SOLVE IT?", diagram=clock23(mark=None, case="poison ivy"), items=[it("hook", "Poison ivy rash 2 days later: which type?", "bullet"), it("plan", "Timing, then the culprit", "good")]),
          dict(from_="s1", section="FOUR TYPES", diagram=tab23((0, 1, 1, 2)), items=[it("s1", "I: IgE, mast cells, minutes"), it("s2", "II, III: antibodies"), it("s3", "IV: T cells, days")]),
          dict(from_="s4", section="MATCH THE TIMING", pause=True, diagram=clock23(mark=None, ans=2, case="poison ivy"),
               items=[it("s4", "Rash 2 days later, no antibodies"), it("pause", "Pause: which type?", "bullet"), it("answer", "Type IV, delayed!", "answer")])])

# ---------- 24  HIV and the CD4 countdown ----------
AIDS = 200
def years_to(c0, loss): return (c0 - AIDS) / loss
check((years_to(900, 50), years_to(650, 75)), (14, 6)); check(900 / 50, 18)
CX = lambda y: 120 + y * 44; CY = lambda c: 620 - c * .52
def cd4chart(c0, loss, shows=(None, None, None), tmax=16):
    a, b, c = shows; t_hit = years_to(c0, loss)
    out = axes(120, 620, 720, 540, [(y, str(y)) for y in range(0, tmax + 1, 2)], [(0, "0"), (200, "200"), (500, "500"), (1000, "1000")], CX, CY, "years (simple model)", "CD4 cells per mm³")
    out += [rect(120, CY(AIDS), 720, CY(0) - CY(AIDS), "AIDS: under 200", "rgba(224,90,79,.16)", 26, BAD, stroke=False, r=.01),
            curve((CX(0), CY(c0)), (CX(tmax), CY(max(0, c0 - loss * tmax))), color=ACC, w=7), circ(CX(0), CY(c0), 10, ACC, stroke=False), lab(CX(0) + 20, CY(c0) - 26, f"start {c0}", 26, ACC, "left"),
            lab(CX(t_hit * .3) + 20, CY(c0 - loss * t_hit * .3) - 10, f"−{loss} per year", 26, ACC, "left")]
    out += [wire((CX(0), CY(c0)), (CX(t_hit) + 50, CY(c0)), color=GOOD, w=3, dash=[8, 8], show=a)] + bracket(CX(t_hit) + 50, CY(c0), CY(AIDS), f"drop {c0 - AIDS}", GOOD, show=a)
    out += [wire((CX(t_hit), CY(AIDS)), (CX(t_hit), 620), color=BAD, w=4, dash=[8, 8], show=b), circ(CX(t_hit), CY(AIDS), 14, BAD, stroke=False, show=b),
            chip(CX(t_hit), CY(AIDS) - 70, 200, 56, f"{t_hit:g} years", BAD, 28, show=b)]
    return {"w": 900, "h": 720, "parts": out}
HUB24 = {"w": 900, "h": 640, "parts": [circ(450, 300, 110, "#e1f3e8", "CD4 helper T", stroke=GOOD, lw=6, size=28),
    arrow((350, 230), (180, 130), GOOD, show=0), box(40, 60, 260, 70, "B cells → antibodies", 24, show=0), arrow((550, 230), (720, 130), GOOD, show=0), box(600, 60, 260, 70, "killer T cells", 26, show=0),
    circ(700, 470, 50, "#fbe5e1", "HIV", stroke=RED, lw=5, size=28, show=1), *[wire((700 + 50 * math.cos(k), 470 + 50 * math.sin(k)), (700 + 68 * math.cos(k), 470 + 68 * math.sin(k)), color=RED, w=5, show=1) for k in [i * math.pi / 4 for i in range(8)]],
    arrow((650, 440), (560, 370), RED, show=1), lab(700, 560, "infects and destroys CD4 cells", 24, RED, show=1),
    chip(250, 520, 340, 64, "AIDS: CD4 under 200", BAD, 28, show=2), lab(250, 590, "or an AIDS-defining illness", 24, BAD, show=2)]}

video(id="apx-24", slug="hiv-cd4-countdown", level="R", title="HIV and the CD4 Countdown", short_id="aps-24",
  topic="how HIV destroys CD4 helper T cells, the CD4 under 200 definition of AIDS, and a simple countdown model",
  tags=["HIV", "AIDS", "CD4", "helper T cells", "opportunistic infections", "immunodeficiency", "immune system"],
  lines=[("hook", "H I V slowly destroys the cells that run your immune system. Can we predict when the infection becomes AIDS? Let's count down."),
         ("q", "A model patient starts with nine hundred C D four cells per cubic millimeter, and loses fifty each year. When will it reach two hundred?"),
         ("strat", "Here is our strategy. Find how many cells must be lost to reach the AIDS line. Then divide by the loss per year."),
         ("k1", "Now, key concept one. C D four helper T cells coordinate the immune system. They activate B cells and killer T cells."),
         ("k2", "Now, key concept two. H I V infects and destroys C D four helper T cells. It also infects macrophages and dendritic cells."),
         ("k3", "Now, key concept three. AIDS is defined as a C D four count under two hundred, or having an AIDS defining illness."),
         ("s1", "Now, step one. From nine hundred down to two hundred is a drop of seven hundred cells."),
         ("s2", "Now, step two. At fifty cells a year, seven hundred divided by fifty is fourteen years."),
         ("s3", "So in this simple model, the count crosses the AIDS line after fourteen years."),
         ("s4", "Now, step three. Why do new infections appear? With few helper T cells, B cells and killer T cells aren't activated well."),
         ("s5", "So germs that a healthy immune system easily controls can cause serious illness. These are called opportunistic infections."),
         ("s6", "Real patients vary a lot. The straight line is just a model, to practice the reasoning."),
         ("m1", "A common mistake: dividing nine hundred by fifty. Count only the drop down to two hundred, not all the way to zero."),
         ("m2", "Another one: thinking H I V and AIDS mean the same thing. H I V is the virus. AIDS is the late stage."),
         ("try", "Now, your turn. A model patient starts at six hundred fifty C D four cells, losing seventy five yearly. How many years to two hundred?"),
         ("pause", PAUSE),
         ("ans1", "From six hundred fifty down to two hundred is a drop of four hundred fifty."),
         ("ans2", "Four hundred fifty divided by seventy five is six years."),
         ("recap", "Now, to recap. H I V destroys C D four helper cells. AIDS means under two hundred. Divide the drop by the yearly loss."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", diagram=cd4chart(900, 50, ("x", "x", "x")), items=[it("hook", "When does HIV infection become AIDS?", "bullet"),
               it("q", "Start 900 CD4/mm³ · lose 50 per year → when 200?", "note")]),
          dict(from_="strat", section="STRATEGY", items=[it("strat", "Drop to the AIDS line ÷ loss per year", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", head="The immune system's coordinator", diagram=HUB24,
               items=[it("k1", "CD4 helper T cells activate B cells and killer T cells", "bullet"), it("k2", "HIV infects and destroys CD4 cells (and macrophages, dendritic cells)", "bullet"),
                      it("k3", "AIDS = CD4 under 200 or a defining illness", "bullet")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Count down to 200", diagram=cd4chart(900, 50, (0, 1, None)),
               items=[it("s1", "900 − 200 = 700 cells"), it("s2", "700 ÷ 50 = 14 years"), it("s3", "Crosses the AIDS line at 14 years (model)", "good")]),
          dict(from_="s4", section="WORKED SOLUTION", head="Why infections appear", items=[it("s4", "Few helper T cells → B cells and killer T cells poorly activated"),
               it("s5", "Easily controlled germs cause serious illness → opportunistic infections", "good"), it("s6", "Real patients vary · the line is a model", "note")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ 900 ÷ 50 → count only the drop to 200", "warn"),
               it("m2", "✗ HIV = AIDS → HIV is the virus, AIDS the late stage", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=cd4chart(650, 75, (1, 2, None), tmax=8),
               items=[it("try", "Start 650 · lose 75 per year → years to 200?", "bullet"), it("ans1", "650 − 200 = 450"), it("ans2", "450 ÷ 75 = 6 years", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "HIV destroys CD4 cells · AIDS under 200 · years = drop ÷ yearly loss", "good")])])

video(id="aps-24", slug="hiv-cd4-countdown", level="R", short=True, pair="apx-24", title="HIV and the CD4 Countdown",
  topic="a simple CD4 countdown to the AIDS line",
  blurb="Model: CD4 starts at 900 per mm³ and falls 50 per year. AIDS line: under 200.\nDrop = 900 − 200 = 700. 700 ÷ 50 = 14 years. (Real patients vary; this is a practice model.)\n\n",
  tags=["HIV", "AIDS", "CD4", "helper T cells"],
  lines=[("hook", "A model H I V patient has nine hundred C D four cells, and loses fifty a year. When will it reach two hundred?"),
         ("plan", "Plan: find the drop, then divide by the yearly loss."),
         ("s1", "AIDS means a C D four count under two hundred."),
         ("s2", "From nine hundred down to two hundred is a drop of seven hundred."),
         ("s3", "The patient loses fifty cells each year."),
         ("s4", "Careful: don't divide nine hundred. Divide only the drop."),
         ("pause", "Pause now! How many years?"),
         ("answer", "Seven hundred divided by fifty is fourteen years!"),
         ("cta", CTA_S)],
  scenes=[dict(from_="hook", section="CAN YOU SOLVE IT?", diagram=cd4chart(900, 50, ("x", "x", "x")), items=[it("hook", "900 CD4 · −50 per year → when 200?", "bullet"), it("plan", "Drop ÷ yearly loss", "good")]),
          dict(from_="s1", section="COUNT DOWN", diagram=cd4chart(900, 50, (1, "x", "x")), items=[it("s1", "AIDS: under 200"), it("s2", "Drop: 900 − 200 = 700")]),
          dict(from_="s3", section="COUNT DOWN", pause=True, diagram=cd4chart(900, 50, (None, 3, None)),
               items=[it("s3", "Loss: 50 per year"), it("s4", "Divide the drop, not 900!", "warn"), it("pause", "Pause: how many years?", "bullet"), it("answer", "700 ÷ 50 = 14 years", "answer")])])

# ---------- 25  transplant match (S) ----------
GRAFT25 = [("Autograft", "self", 0), ("Isograft", "identical twin", 0), ("Allograft", "another person", 1), ("Xenograft", "another species", 2)]
def graft(donor): return {"self": "Autograft", "identical twin": "Isograft", "another person": "Allograft", "another species": "Xenograft"}[donor]
for g, d, _ in GRAFT25: check(graft(d), g)
check(graft("another species"), "Xenograft")                         # pig heart valve
REJ25 = [("Hyperacute", "preformed antibodies", (0, 1)), ("Acute", "T cells", (2, 3)), ("Chronic", "vessels narrow, scar", (4, 5))]
TICKS25 = ["minutes", "hours", "days", "weeks", "months", "years"]
def rejection(when): return next(n for n, _, (a, b) in REJ25 if TICKS25.index(when) in (a, b))
check((rejection("minutes"), rejection("weeks"), rejection("years")), ("Hyperacute", "Acute", "Chronic"))
def spectrum25(shows=(None,) * 4, risk=None, q=None):
    out = [arrow((40, 120), (860, 120), MUTED, w=5), lab(60, 80, "more like you", 26, MUTED, "left"), lab(840, 80, "less like you", 26, MUTED, "right")]
    for i, (g, d, r) in enumerate(GRAFT25):
        x = 115 + i * 223
        out += [chip(x, 220, 200, 64, g, [GOOD, GOOD, GOLD, BAD][i], 28, show=shows[i]), lab(x, 290, d, 23, INK, show=shows[i])]
    if risk is not None:
        out += [rect(40 + k * 205, 380, 205, 50, None, c, stroke=False, r=.01, show=risk) for k, c in enumerate(["#cfeedd", "#cfeedd", "#fbe7b0", "#f6c2b9"])]
        out += [lab(450, 470, "rejection risk grows as the donor gets less like you", 28, INK, show=risk)]
    if q: out.append(lab(450, 230, q, 90, BAD))
    return {"w": 900, "h": 520, "parts": out}
def clock25(shows=(None, None, None), mark=None, ans=None):
    out = [arrow((30, 260), (870, 260), INK, w=4)] + [x for i, t in enumerate(TICKS25) for x in (wire((90 + i * 144, 248), (90 + i * 144, 272), color=INK, w=3), lab(90 + i * 144, 300, t, 26, MUTED))]
    cols = [RED, GOLD, ACC]
    for (n, why, (a, b)), c, sh in zip(REJ25, cols, shows):
        x1, x2 = 90 + a * 144 - 50, 90 + b * 144 + 50
        out += [rect(x1, 150, x2 - x1, 70, n, c, 30, "#ffffff", stroke=False, r=20, show=sh), lab((x1 + x2) / 2, 360, why, 24, INK, show=sh)]
    if mark is not None: out += [circ(90, 260, 18, RED, stroke=False), lab(90, 420, "kidney fails", 26, RED), lab(90, 452, "in minutes", 26, RED)]
    if ans is not None: out.append(chip(450, 450, 320, 64, "Hyperacute", RED, 32, show=ans))
    return {"w": 900, "h": 520, "parts": out}

video(id="apx-25", slug="transplant-match-graft-rejection", level="S", title="Transplant Match: Graft Types and Rejection", short_id="aps-25",
  topic="autograft, isograft, allograft and xenograft, hyperacute, acute and chronic rejection, and how rejection is prevented",
  tags=["transplant", "graft rejection", "autograft", "isograft", "allograft", "xenograft", "hyperacute rejection", "HLA", "immunosuppression", "immune system"],
  lines=[("hook", "A transplant can save a life. But the immune system may attack the new organ. Who's the safest donor, and how fast can rejection strike?"),
         ("q", "Classify four grafts: your own skin, an identical twin's kidney, a stranger's kidney, and a pig heart valve. Then match three rejection timelines."),
         ("strat", "Here is our strategy. Compare the donor's genes with the patient's. The more different the donor, the bigger the rejection risk."),
         ("k1", "Now, key concept one. Your immune system recognizes self by marker proteins on your cells, called H L A. Foreign markers trigger an attack."),
         ("k2", "Now, key concept two. Blood type antigens matter too. Antibodies against the wrong A B O type can attack an organ right away."),
         ("k3", "Now, key concept three. Rejection can be fast or slow, depending on whether antibodies, T cells, or slow scarring cause it."),
         ("s1", "Now, step one. Your own skin, moved to a new spot, is an autograft. It's self, so there's no rejection."),
         ("s2", "Now, step two. A kidney from an identical twin is an isograft. The genes match, so rejection is very unlikely."),
         ("s3", "Now, step three. A kidney from a different person is an allograft. Same species, but different markers, so rejection is a risk."),
         ("s4", "Now, step four. A pig heart valve is a xenograft, from another species."),
         ("s5", "Now, step five. Hyperacute rejection strikes within minutes to hours, from antibodies the patient already had."),
         ("s6", "Acute rejection comes over days to weeks, driven by T cells and antibodies."),
         ("s7", "And chronic rejection slowly narrows the vessels and scars the organ, over months to years."),
         ("s8", "To prevent rejection, doctors match blood type and H L A, run a crossmatch test, and then give immune suppressing drugs."),
         ("m1", "A common mistake: calling an identical twin's organ an allograft. Identical twins share genes, so it's an isograft."),
         ("m2", "Another one: mixing up the fast types. Hyperacute means antibodies already there, in minutes to hours. Acute takes days to weeks."),
         ("try", "Now, your turn. A patient gets a heart valve from a pig. Which graft type? And a kidney fails minutes after surgery. Which rejection type?"),
         ("pause", PAUSE),
         ("ans1", "A pig valve comes from another species, so it's a xenograft."),
         ("ans2", "Failure within minutes means antibodies were already waiting. That's hyperacute rejection."),
         ("recap", "Now, to recap. Auto, iso, allo, xeno, from self to another species. Hyperacute takes minutes, acute takes weeks, chronic takes years."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", diagram=spectrum25(("x",) * 4, q="?"), items=[it("hook", "Safest donor? How fast can rejection strike?", "bullet"),
               it("q", "Own skin · identical twin's kidney · stranger's kidney · pig valve", "note")]),
          dict(from_="strat", section="STRATEGY", items=[it("strat", "Compare donor and patient · more different → more risk", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", items=[it("k1", "HLA markers say 'self' · foreign markers trigger attack", "bullet"),
               it("k2", "ABO blood type antigens: wrong type → fast attack", "bullet"), it("k3", "Antibodies, T cells or scarring → fast or slow", "bullet")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Four kinds of graft", diagram=spectrum25((0, 1, 2, 3), risk=3),
               items=[it("s1", "Own skin → autograft, no rejection"), it("s2", "Identical twin → isograft, very unlikely"), it("s3", "Another person → allograft, risk"),
                      it("s4", "Pig valve → xenograft", "good")]),
          dict(from_="s5", section="WORKED SOLUTION", head="The rejection clock", diagram=clock25((0, 1, 2)),
               items=[it("s5", "Hyperacute: preformed antibodies, minutes–hours"), it("s6", "Acute: T cells + antibodies, days–weeks"),
                      it("s7", "Chronic: narrowed vessels, scarring, months–years"), it("s8", "Prevent: match ABO and HLA · crossmatch · immunosuppressants", "good")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Identical twin = allograft → isograft", "warn"),
               it("m2", "✗ Hyperacute vs acute → minutes–hours vs days–weeks", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=spectrum25(("x", "x", "x", 1), q=None),
               items=[it("try", "Pig heart valve → graft type? Kidney fails in minutes → rejection type?", "bullet"), it("ans1", "Another species → xenograft"),
                      it("ans2", "Minutes, preformed antibodies → hyperacute", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Auto · iso · allo · xeno · hyperacute minutes · acute weeks · chronic years", "good")])])

video(id="aps-25", slug="transplant-rejection-clock", level="S", short=True, pair="apx-25", title="Transplant Rejection Clock",
  topic="matching the speed of transplant rejection to its cause",
  blurb="Chronic rejection: narrowed vessels and scarring, months to years. Acute: T cells and antibodies, days to weeks.\nHyperacute: antibodies the patient already had, minutes to hours. A kidney that fails within minutes = hyperacute rejection.\n\n",
  tags=["transplant", "hyperacute rejection", "graft rejection", "antibodies"],
  lines=[("hook", "A transplanted kidney fails within minutes of surgery. Which kind of rejection is that?"),
         ("plan", "Plan: match the speed of rejection to its cause."),
         ("s1", "Chronic rejection is slow. Vessels narrow and scar, over months to years."),
         ("s2", "Acute rejection takes days to weeks, as T cells attack."),
         ("s3", "The fastest kind needs no time to build up a response."),
         ("s4", "Antibodies the patient already had attack right away."),
         ("pause", "Pause now! What is this rejection called?"),
         ("answer", "Hyperacute rejection! It strikes within minutes to hours."),
         ("cta", CTA_S)],
  scenes=[dict(from_="hook", section="CAN YOU SOLVE IT?", diagram=clock25(("x", "x", "x"), mark=True), items=[it("hook", "Kidney fails within minutes: which rejection?", "bullet"), it("plan", "Match speed to cause", "good")]),
          dict(from_="s1", section="THE REJECTION CLOCK", diagram=clock25(("x", 1, 0), mark=True), items=[it("s1", "Chronic: months–years"), it("s2", "Acute: days–weeks, T cells")]),
          dict(from_="s3", section="THE REJECTION CLOCK", pause=True, diagram=clock25((3, None, None), mark=True, ans=3),
               items=[it("s3", "Fastest: no build-up needed"), it("s4", "Antibodies already there", "warn"), it("pause", "Pause: what's it called?", "bullet"), it("answer", "Hyperacute!", "answer")])])

# ---------- writer ----------
HEAD_P = HEAD.replace("aspect-ratio: 16 / 9", "aspect-ratio: 9 / 16").replace('width="1920" height="1080"', 'width="1080" height="1920"') \
    .replace("canvas {{ width: 100vw; max-height: 100vh;", "canvas {{ height: 100vh; max-width: 100vw;").replace("body.render canvas {{ width: 1920px; max-height: none; }}", "body.render canvas {{ width: 1080px; height: auto; max-width: none; }}")
assert "1080px" in HEAD_P and "9 / 16" in HEAD_P
BYID = lambda i: next(x for x in VIDS if x["id"] == i)
def lint(V):
    for i, s in V["lines"]:
        n = len(s.split()); assert n <= 25, (V["id"], i, n, s)
        assert not re.search(r"[0-9%=×÷/<>+&]", s), (V["id"], i, s)
    room = (63 if V["level"] == "R" else 54) - (8 if V.get("short") else 0)   # room left by the level suffix (and #Shorts)
    assert len(V["title"]) <= room, (V["id"], len(V["title"]), room)
    ids = [i for i, _ in V["lines"]]
    if V.get("short"): assert ids[-3:] == ["pause", "answer", "cta"] and ids[:2] == ["hook", "plan"], ids
    else: assert ids.index("try") < ids.index("pause") < ids.index("ans1") and ids[-2:] == ["recap", "cta"], ids
def write(V):
    lint(V); short = V.get("short")
    d = ROOT / f"{V['id']}-{V['slug']}"; d.mkdir(exist_ok=True)
    ids = [i for i, _ in V["lines"]]; assert len(ids) == len(set(ids)), ids
    after = 4.0 if short else 5.0
    lines = [{"id": i, "text": s} | ({"after": after} if i == "pause" else {}) for i, s in V["lines"]]
    size = [1080, 1920] if short else [1920, 1080]
    (d / "script.json").write_text(json.dumps({"title": V["title"], "size": size, "lead": 0.6, "gap": 0.45 if short else 0.5, "tail": 2.0 if short else 2.5, "lines": lines}, ensure_ascii=False, indent=1))
    scenes = []
    for s in V["scenes"]:
        s = dict(s); s["from"] = s.pop("from_"); assert s["from"] in ids, s["from"]
        for x in s.get("items", []): assert x["at"] in ids, (V["id"], x["at"])
        if "diagram" in s:
            s["diagram"] = {**s["diagram"], "parts": [p for p in s["diagram"]["parts"] if p.get("show") != "x"]}   # "x" = never shown in this scene
            for p in s["diagram"]["parts"]:
                for key in ("show", "hide"):
                    if p.get(key) is not None: assert p[key] < len(s["items"]), (V["id"], s["from"], key, p[key])
        scenes.append(s)
    n = int(V["id"][4:])
    if short:
        tut = BYID(V["pair"])
        les = {"title": V["title"], "tag": "BODY LAB  ·  ANATOMY", "portrait": True, "cover": True,
               "cta": {"top": "Practice more Anatomy", "big": "BODY LAB", "sub": "Free animated anatomy tutorial · no sign-up"}, "scenes": scenes}
        title = f"{V['title']} | Science Olympiad Anatomy #Shorts"
        desc = (f"Science Olympiad, Division B, Anatomy & Physiology · {V['topic']}.\n\n" + V["blurb"] +
                f"Full step-by-step tutorial on the channel: \"{tut['title']}\"\n\n" + BL +
                "Original practice problem. Not affiliated with or endorsed by Science Olympiad, Inc.\n\n"
                "Narration is an AI voice clone of Helen's own voice.\n\n#Anatomy #Physiology #ScienceOlympiad #Shorts")
        tags = V["tags"] + ["anatomy", "physiology", "Science Olympiad", "Body Lab", "Shorts"]
    else:
        sh = BYID(V["short_id"])
        les = {"title": V["title"], "tag": f"ANATOMY & PHYSIOLOGY  ·  PROBLEM {n}", "cover": True,
               "cta": {"top": "Watch the one-minute Short · practice free", "big": "BODY LAB", "sub": "Free animated anatomy tutorial · no sign-up"}, "scenes": scenes}
        title = f"{V['title']} | Science Olympiad Div B Anatomy"
        desc = (f"Science Olympiad, Division B, Anatomy & Physiology · {V['topic']}.\n\n"
                "CHAPTERS (filled in after rendering)\n\n"
                "The challenge, the overall strategy, the key concepts, an animated worked solution, common mistakes, and a new problem to try yourself.\n\n"
                f"⚡ The one-minute Short of this problem: \"{sh['title']}\"\n\n" + BL +
                "Original practice problem. Not affiliated with or endorsed by Science Olympiad, Inc.\n\n"
                "Narration is an AI voice clone of Helen's own voice.\n\n#Anatomy #Physiology #ScienceOlympiad #Biology")
        tags = V["tags"] + ["anatomy", "physiology", "Science Olympiad", "Division B", "step by step", "Body Lab"]
    (d / "lesson.js").write_text("window.LESSON = " + json.dumps(les, ensure_ascii=False, indent=1, default=float) + ";\n")
    (d / "animation.html").write_text((HEAD_P if short else HEAD).format(title=V["title"]))
    y = label(d.name, {"title": title, "description": desc, "tags": tags, "categoryId": "27", "containsSyntheticMedia": True})
    assert "SciOly 2027" in y["title"] and "…" not in y["title"] and len(y["title"]) <= 100, y["title"]; check_brackets(y)
    assert "Anatomy & Physiology" in y["description"].split("\n")[0] and "Narration is an AI voice clone of Helen's own voice." in y["description"]
    (d / "youtube.json").write_text(json.dumps(y, ensure_ascii=False, indent=2) + "\n")
    return d

if __name__ == "__main__":
    want = sys.argv[1:]
    for V in VIDS:
        if want and not any(V["id"].startswith(w) for w in want): continue
        d = write(V); print(d.name, len(V["lines"]), "lines", sum(len(t.split()) for _, t in V["lines"]), "words")
