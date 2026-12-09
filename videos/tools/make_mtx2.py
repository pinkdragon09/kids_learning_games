"""Generate Meteorology tutorials mtx-09..48 (1920x1080), 2027 Div B "Severe Weather & Storms".

Group A (mtx-09..18): key concepts, all Regional. Group B (mtx-19..28): reading data (Stüve, Skew-T, hodograph,
radar, satellite, maps, models, IDF curves). Drawn by tools/lesson-kit.js. Every diagram is
drawn here from data; every number is checked below (EF and Saffir-Simpson cutoffs, the NWS heat
index regression, blizzard hours, hail table). Historic cases are NOAA/NWS facts restated.
usage: make_mtx2.py [prefix ...]   e.g. make_mtx2.py mtx-09
"""
import json, re, sys, pathlib, math
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from make_hdx import (lab, rect, arrow, circ, wire, it, check, kw_, INK, MUTED, ACC, GOOD, BAD, SOFT, PAUSE, HEAD)
from levels_2027 import label, check_brackets

ROOT = pathlib.Path(__file__).resolve().parent.parent
CTA = "Now, are you ready to practice? Play Storm Spotter Academy, our free weather training game. The link is in the description!"
LINK = ("⛈️ Practice it in Storm Spotter Academy, a free meteorology training game (runs in your browser, no sign-up):\n"
        "https://pinkdragon09.github.io/kids_learning_games/science-olympiad/meteorology/\n\n")
VIDS = []
def video(**d): VIDS.append(d); return d

# ---------- parts ----------
ORNG = "#e0762a"
BLUE, RED, GOLD, CLOUD, CLOUD2, SEA, LAND = "#3b6fd8", "#d9384a", "#f2b705", "#dfe6f3", "#c9d3e6", "#7fb2e5", "#c8b48a"
def poly(pts, color, **kw): return kw_({"k": "poly", "pts": [list(p) for p in pts], "color": color}, kw)
def curve(*pts, color=ACC, w=6, dash=None, grow=None, **kw): return kw_({"k": "curve", "pts": [list(p) for p in pts], "color": color, "w": w, "dash": dash, "grow": grow}, kw)
def ell(x, y, rx, ry, stroke=BAD, lw=8, **kw): return kw_({"k": "ellipse", "at": [x, y], "rx": rx, "ry": ry, "stroke": stroke, "lw": lw}, kw)
def table(x, y, cw, ch, rows, size=30, **kw): return kw_({"k": "table", "at": [x, y], "cw": cw, "ch": ch, "rows": rows, "head": True, "size": size}, kw)
def up(x, y1, y2, **kw): return arrow((x, y1), (x, y2), RED, **kw)
def down(x, y1, y2, **kw): return arrow((x, y1), (x, y2), BLUE, **kw)
def cloud(x, yb, yt, w, anvil=0, fill=CLOUD, **kw):
    """A cumulus tower (rounded box) with an optional anvil spreading downwind (to the right)."""
    out = [rect(x - w / 2, yt, w, yb - yt, None, fill, stroke=False, r=w * .3, **kw)]
    if anvil: out.insert(0, poly([(x - w / 2 - anvil * .5, yt + 30), (x + w / 2 + anvil * 1.6, yt + 30), (x + w / 2 + anvil * 1.4, yt - 20), (x - w / 2 - anvil * .4, yt - 20)], fill, **kw))
    return out
def rain(x1, x2, y1, y2, n=5, **kw): return [wire((x1 + (x2 - x1) * i / max(n - 1, 1), y1), (x1 + (x2 - x1) * i / max(n - 1, 1) - 12, y2), color=BLUE, w=4, dash=[14, 12], **kw) for i in range(n)]
def ground(x1, x2, y, **kw): return wire((x1, y), (x2, y), color=MUTED, w=6, **kw)
def bolt(pts, color=GOLD, **kw): return wire(*pts, color=color, w=9, **kw)

# ================= mtx-09  four kinds of thunderstorm =================
G9 = 640
LIFE9 = {"w": 900, "h": 700, "parts": [ground(30, 870, G9),
    lab(150, 40, "1 · Cumulus", 30, ACC, show=0), *cloud(150, 430, 240, 170, show=0), up(150, 600, 290, show=0), up(100, 600, 360, show=0), up(200, 600, 360, show=0),
    lab(450, 40, "2 · Mature", 30, ACC, show=1), *cloud(450, 430, 130, 200, anvil=60, show=1), up(405, 600, 170, show=1), down(500, 200, 600, show=1), *rain(460, 540, 445, 625, 4, show=1),
    lab(750, 40, "3 · Dissipating", 30, ACC, show=2), *cloud(750, 430, 170, 170, anvil=50, fill=CLOUD2, show=2), down(720, 250, 600, show=2), down(790, 250, 600, show=2), *rain(705, 805, 445, 625, 4, show=2)]}
TYPES9 = {"w": 1500, "h": 480, "parts": [ground(20, 1480, 420),
    lab(220, 25, "A · single cell", 30, ACC, show=0), *cloud(220, 300, 110, 170, anvil=40, show=0), up(190, 400, 150, show=0), down(260, 170, 400, show=0), lab(220, 455, "lives under 1 hour", 26, MUTED, show=0),
    lab(1010, 25, "B · multicell: new cells keep forming", 30, ACC, show=1),
    *cloud(640, 300, 150, 120, fill=CLOUD2, show=1), down(640, 200, 400, show=1),
    *cloud(820, 300, 80, 150, anvil=30, show=1), down(850, 150, 400, show=1), up(790, 400, 120, show=1),
    *cloud(1010, 300, 90, 150, anvil=30, show=1), up(990, 400, 130, show=1), down(1040, 160, 400, show=1),
    *cloud(1200, 300, 190, 120, show=1), up(1200, 400, 230, show=1),
    arrow((1110, 405), (1290, 405), BLUE, show=1), lab(1200, 455, "outflow lifts warm air → new cell", 26, BLUE, show=1), lab(1200, 150, "newest", 26, GOOD, show=2), lab(640, 110, "oldest", 26, MUTED, show=2)]}
SUPER9 = {"w": 900, "h": 700, "parts": [ground(30, 870, 640), *cloud(380, 470, 120, 280, anvil=120),
    up(380, 620, 170), ell(380, 330, 120, 40, ACC, 7, show=0), ell(380, 230, 110, 36, ACC, 7, show=0), lab(555, 300, "rotating", 28, ACC, "left", show=0), lab(555, 345, "updraft", 28, ACC, "left", show=0),
    down(800, 160, 620, show=0), *rain(740, 840, 480, 630, 4, show=0), lab(800, 120, "downdraft", 26, BLUE, show=0), lab(380, 680, "updraft and downdraft stay apart → lives for hours", 26, GOOD, show=0)]}
MCC9 = {"w": 900, "h": 700, "parts": [ell(450, 330, 380, 260, ACC, 6), *[circ(450 + dx, 330 + dy, 46, CLOUD2, stroke=False) for dx, dy in
    [(-220, -60), (-130, 40), (-40, -90), (60, 10), (150, -70), (230, 40), (-60, 120), (110, 130), (-210, 110), (20, -160)]],
    lab(450, 640, "one giant cloud shield · often bigger than a state", 28, ACC, show=0), lab(450, 685, "grows overnight · lasts 6 hours or more · heavy rain", 26, MUTED, show=1)]}
TRY9 = {"w": 900, "h": 650, "parts": [ground(100, 800, 600), *cloud(450, 400, 200, 220), up(400, 580, 250), up(500, 580, 250), up(450, 580, 300), lab(450, 140, "?", 80, BAD),
    lab(450, 640, "updrafts only · no rain yet", 28, MUTED)]}

video(id="mtx-09", slug="four-kinds-of-thunderstorm", level="R", title="Four Kinds of Thunderstorm and Their Life Cycle",
  topic="the thunderstorm life cycle (cumulus, mature, dissipating) and single-cell, multicell, supercell and MCC storms",
  tags=["thunderstorm", "thunderstorm life cycle", "single cell", "multicell", "supercell", "mesoscale convective complex", "MCC", "squall line"],
  lines=[("hook", "One storm rains for half an hour and fades. Another spins for hours and drops giant hail. Why are thunderstorms so different?"),
         ("q", "Here are three storm reports. Storm A lives less than an hour. Storm B is a cluster where new towers keep forming. Storm C rotates."),
         ("q2", "Which kind of thunderstorm is each one?"),
         ("strat1", "Here is our strategy. First learn the life cycle of one storm cell. Then ask how many cells there are, and whether the updraft rotates."),
         ("k1", "Now, key concept one. Every storm cell has three stages. In the cumulus stage, warm air rises. Only updrafts, and no rain yet."),
         ("k2", "Now, key concept two. In the mature stage, rain falls and drags air down. Updrafts and downdrafts sit side by side. It's the strongest stage."),
         ("k3", "Now, key concept three. In the dissipating stage, the downdraft takes over and cuts off the warm air. The storm rains itself out."),
         ("s1", "Now, step one. Storm A. One cell, one life cycle, gone in under an hour. That's a single cell storm."),
         ("s2", "Now, step two. Storm B. Each cell's cold outflow lifts warm air next to it, so new cells keep forming. That's a multicell storm."),
         ("s3", "Each cell lives a short life, but the group lasts for hours. Multicells can form clusters, or long lines called squall lines."),
         ("s4", "Now, step three. Storm C. One huge cell with a rotating updraft is a supercell. Its updraft and downdraft stay apart, so it lasts."),
         ("s5", "And the fourth kind. A mesoscale convective complex, or M C C, is a giant round cluster of storms, often bigger than a whole state."),
         ("s6", "M C Cs usually grow overnight and last six hours or more, bringing heavy rain."),
         ("m1", "A common mistake: thinking a multicell is one big storm. It's many cells, each with its own life cycle, at different stages."),
         ("m2", "Another one: calling every severe storm a supercell. The test is a rotating updraft, called a mesocyclone."),
         ("try", "Your turn. A storm cell has only updrafts, with no rain falling yet. Which stage of the life cycle is it in?"),
         ("pause", PAUSE),
         ("ans1", "Only updrafts and no rain means warm air is still rising and building the cloud."),
         ("ans2", "That's the cumulus stage, the first stage of the life cycle."),
         ("recap", "To recap: cumulus, mature, dissipating. Single cells stand alone, multicells keep making new cells, supercells rotate, and M C Cs are giant clusters."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[it("hook", "Half an hour of rain… or hours of giant hail?", "bullet"),
               it("q", "A: lives under an hour · B: new towers keep popping up · C: rotates", "note"), it("q2", "Which kind of thunderstorm is each?", "bullet")]),
          dict(from_="strat1", section="STRATEGY", items=[it("strat1", "Life cycle first · then count cells · then check for rotation", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", head="One cell's life cycle", diagram=LIFE9, items=[it("k1", "Cumulus: updrafts only, no rain", "bullet"),
               it("k2", "Mature: rain + downdrafts beside updrafts · strongest", "bullet"), it("k3", "Dissipating: downdraft cuts off the warm air", "bullet")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Storms A and B", wide=True, diagram=TYPES9, items=[it("s1", "A: one cell, one life cycle → single cell"),
               it("s2", "B: outflow lifts warm air → new cells → multicell"), it("s3", "Short-lived cells, long-lived group · clusters or squall lines", "good")]),
          dict(from_="s4", section="WORKED SOLUTION", head="Storm C", diagram=SUPER9, items=[it("s4", "C: one huge cell, rotating updraft → supercell", "good")]),
          dict(from_="s5", section="WORKED SOLUTION", head="The fourth kind: MCC", diagram=MCC9, items=[it("s5", "Mesoscale convective complex: giant round cluster"),
               it("s6", "Grows overnight · 6+ hours · heavy rain", "good")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Multicell = one big storm → it's many cells at different stages", "warn"),
               it("m2", "✗ Every severe storm is a supercell → only if the updraft rotates", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=TRY9, items=[it("try", "Updrafts only, no rain yet: which stage?", "bullet"),
               it("ans1", "Warm air still rising, building the cloud"), it("ans2", "Cumulus stage", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Cumulus → mature → dissipating · single · multicell · supercell rotates · MCC is giant", "good")])])

# ================= mtx-10  inside a supercell =================
EF = [("EF0", 65, 85), ("EF1", 86, 110), ("EF2", 111, 135), ("EF3", 136, 165), ("EF4", 166, 200), ("EF5", 201, None)]
def ef(mph): return next(n for n, lo, hi in EF if mph >= lo and (hi is None or mph <= hi))
check(ef(150), "EF3"); check(ef(105), "EF1")
EFT = [["Rating", "3-second gust (mph)"]] + [[n, f"{lo}–{hi}" if hi else f"over {lo - 1}"] for n, lo, hi in EF]
SHEAR10 = {"w": 900, "h": 700, "parts": [ground(40, 860, 640),
    arrow((60, 560), (200, 560), MUTED), arrow((60, 440), (290, 440), MUTED), arrow((60, 320), (380, 320), MUTED), lab(60, 250, "wind grows with height", 26, MUTED, "left"),
    ell(240, 500, 150, 55, ACC, 7, show=0), arrow((300, 455), (360, 470), ACC, show=0), lab(240, 600, "spinning 'log' of air", 26, ACC, show=0),
    up(650, 620, 200, show=1), ell(600, 400, 40, 120, ACC, 7, show=1), ell(700, 400, 40, 120, ACC, 7, show=1), lab(650, 160, "updraft tilts it upright", 26, ACC, show=1),
    lab(650, 680, "→ a rotating updraft: mesocyclone", 26, GOOD, show=1)]}
SC10 = {"w": 900, "h": 700, "parts": [ground(20, 880, 650), *cloud(360, 400, 110, 300, anvil=110),
    up(330, 630, 160), ell(330, 280, 130, 40, ACC, 7, show=0), ell(330, 190, 120, 36, ACC, 7, show=0), lab(560, 230, "mesocyclone", 30, ACC, "left", show=0),
    rect(250, 400, 160, 60, None, CLOUD2, stroke=False, r=20, show=1), lab(120, 470, "wall cloud", 28, ACC, show=1),
    curve((720, 260), (660, 420), (560, 560), (430, 600), color=BLUE, w=10, show=2), arrow((470, 595), (420, 600), BLUE, show=2),     lab(800, 450, "RFD", 32, BLUE, show=2),
    poly([(300, 460), (360, 460), (342, 520), (334, 600), (330, 650), (322, 650), (318, 590), (310, 520)], "#6d6880", show=3), lab(200, 600, "tornado", 30, BAD, show=3)]}
EF10 = {"w": 800, "h": 560, "parts": [table(100, 20, 300, 72, EFT, 32, id="t"), lab(400, 540, "rated from damage · used in the U.S. since Feb 1, 2007", 24, MUTED)]}
TRY10 = {"w": 800, "h": 560, "parts": EF10["parts"]}

video(id="mtx-10", slug="inside-a-supercell", level="R", title="Inside a Supercell: Mesocyclone to Tornado",
  topic="supercell structure (mesocyclone, wall cloud, rear-flank downdraft), how a tornado forms, and the Enhanced Fujita scale",
  tags=["supercell", "mesocyclone", "wall cloud", "rear flank downdraft", "tornado", "EF scale", "Enhanced Fujita scale", "wind shear"],
  lines=[("hook", "Most thunderstorms never make a tornado. So what's special about the ones that do? Let's look inside a supercell."),
         ("q", "Now, a storm chaser photographs a supercell. Can you find the rotating updraft, the lowered cloud beneath it, and the downdraft that wraps around?"),
         ("q2", "Now, the tornado's damage shows winds of about one hundred fifty miles per hour. What is its rating?"),
         ("strat1", "Here is our strategy. Follow the air: up through the rotating updraft, then down the back of the storm. Then read the rating table."),
         ("k1", "Now, key concept one. Wind shear means the wind changes speed or direction with height. It sets the air spinning, like a rolling log."),
         ("k2", "Now, key concept two. A strong updraft tilts that spinning log upright. Now the updraft itself rotates. That's a mesocyclone."),
         ("k3", "Now, key concept three. Since February two thousand seven, the United States rates tornadoes on the Enhanced Fujita, or E F, scale, using damage."),
         ("s1", "Now, step one. The rotating updraft, a few miles wide, is the mesocyclone. On radar, the storm often shows a hook shape."),
         ("s2", "Now, step two. Under the mesocyclone, part of the cloud base hangs lower. That's the wall cloud, where very moist air condenses sooner."),
         ("s3", "Now, step three. Behind it, the rear flank downdraft sinks and wraps around the mesocyclone. It helps tighten the spin near the ground."),
         ("s4", "When that spin stretches and narrows all the way down to the ground, a tornado forms."),
         ("s5", "Now, step four. One hundred fifty miles per hour falls between one hundred thirty six and one hundred sixty five. That's E F three."),
         ("m1", "A common mistake: rating a tornado by how it looks. Size and shape don't decide it. The rating comes from the damage."),
         ("m2", "Another one: using the E F scale for old tornadoes. Tornadoes before two thousand seven keep their original F scale ratings."),
         ("try", "Your turn. A tornado's damage shows winds of about one hundred five miles per hour. What is its E F rating?"),
         ("pause", PAUSE),
         ("ans1", "On the table, E F one covers eighty six to one hundred ten miles per hour. One hundred five fits."),
         ("ans2", "So it's an E F one tornado."),
         ("recap", "To recap: shear makes spin, the updraft tilts it into a mesocyclone, the wall cloud hangs below, the downdraft wraps around, damage sets the rating."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[it("hook", "Most storms never make a tornado. Why do supercells?", "bullet"),
               it("q", "Find: the rotating updraft · the lowered cloud · the wrapping downdraft", "note"), it("q2", "Damage shows ~150 mph winds → rating?", "bullet")]),
          dict(from_="strat1", section="STRATEGY", items=[it("strat1", "Follow the air: up the spinning updraft, down the back · then read the table", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", head="Where the spin comes from", diagram=SHEAR10, items=[it("k1", "Wind shear: wind changes with height → a spinning 'log'", "bullet"),
               it("k2", "Updraft tilts it upright → mesocyclone", "bullet"), it("k3", "U.S. rates tornadoes on the EF scale (since Feb 2007), from damage", "bullet")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Inside the supercell", diagram=SC10, items=[it("s1", "Mesocyclone: the rotating updraft"),
               it("s2", "Wall cloud: lowered cloud base under it"), it("s3", "Rear flank downdraft wraps around"), it("s4", "Spin stretches to the ground → tornado", "good")]),
          dict(from_="s5", section="WORKED SOLUTION", head="Rate it", diagram=EF10, items=[it("s5", "150 mph is in 136–165 → EF3", "answer", hi=["row4"])]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Rating by size or shape → the rating comes from damage", "warn"),
               it("m2", "✗ EF ratings for pre-2007 tornadoes → they keep their F rating", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=TRY10, items=[it("try", "Damage shows ~105 mph winds: EF rating?", "bullet"),
               it("ans1", "EF1 covers 86–110 mph", hi=["row2"]), it("ans2", "EF1", "answer", hi=["row2"])]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Shear → spin · updraft → mesocyclone · wall cloud · RFD wraps · damage → EF", "good")])])

# ================= mtx-11  downbursts =================
check(2.5 < 4, True); check(6 >= 4, True)
DB11 = {"w": 900, "h": 700, "parts": [ground(20, 880, 560), *cloud(450, 250, 60, 320, anvil=60), *rain(380, 520, 265, 470, 5),
    down(450, 260, 520, show=0), arrow((440, 545), (160, 545), BLUE, show=0), arrow((460, 545), (740, 545), BLUE, show=0), lab(450, 620, "rain-cooled air plunges, then spreads out", 26, BLUE, show=0),
    lab(450, 670, "micro: under 4 km across · macro: 4 km or more", 28, ACC, show=1),
    poly([(60, 560), (200, 560), (110, 500)], BLUE, show=2), up(110, 490, 330, show=2), lab(150, 300, "gust front", 28, BAD, show=2)]}
def tree_arrows(cx, cy, mode, r1=40, r2=150, n=12, **kw):
    out = []
    for i in range(n):
        a = i / n * 6.283
        if mode == "out": a1, a2, rr1, rr2 = a, a, r1, r2
        else: a1, a2, rr1, rr2 = a, a + .9, r2, r1   # converging, swirling
        out.append(arrow((cx + rr1 * math.cos(a1), cy + rr1 * math.sin(a1)), (cx + rr2 * math.cos(a2), cy + rr2 * math.sin(a2)), "#5a7d3a", **kw))
    return out
PAT11 = {"w": 1500, "h": 440, "parts": [lab(350, 30, "tornado: swirls inward", 30, MUTED), *tree_arrows(350, 230, "in"),
    lab(1000, 30, "downburst: starburst outward", 30, GOOD), *tree_arrows(1000, 230, "out"),
    rect(560, 180, 200, 100, None, "#fff", stroke=False, show=0), lab(660, 230, "our trees →", 28, ACC, show=0),
    lab(350, 410, "✗", 60, BAD, show=1),
    wire((1280, 120), (1280 + 2.5 * 45, 120), color=GOOD, w=14, show=2), lab(1340, 90, "2.5 km", 26, GOOD, show=2),
    wire((1280, 180), (1280 + 4 * 45, 180), color=MUTED, w=14, dash=[18, 10], show=2), lab(1370, 215, "4 km line", 24, MUTED, show=2)]}
PLANE11 = {"w": 900, "h": 720, "parts": [ground(20, 880, 330), *cloud(450, 90, 10, 200, fill=CLOUD2), down(450, 80, 300), arrow((430, 320), (150, 320), BLUE), arrow((470, 320), (750, 320), BLUE),
    curve((40, 180), (250, 200), (450, 260), (650, 300), (840, 325), color=INK, w=5, dash=[10, 10]), lab(150, 140, "1 headwind", 26, GOOD), lab(600, 150, "2 downdraft", 26, BLUE), lab(760, 250, "3 tailwind", 26, BAD),
    lab(450, 380, "a microburst can push a landing plane down", 26, MUTED),
    *[wire((180 + i * 140, 620 - 50 * (1 - abs(i - 2) / 2)), (320 + i * 140, 620 - 50 * (1 - abs(i - 1.5) / 2)), color=ACC, w=14, show=1) for i in range(4)],
    arrow((180, 680), (720, 680), MUTED, show=1), lab(450, 470, "derecho: a long line of downbursts", 30, ACC, show=1), lab(450, 520, "hundreds of miles of wind damage", 24, MUTED, show=1)]}
TRY11 = {"w": 900, "h": 500, "parts": [wire((150, 200), (150 + 6 * 100, 200), color=ACC, w=20), lab(450, 150, "damage patch: 6 km", 30, ACC),
    wire((150, 320), (150 + 4 * 100, 320), color=MUTED, w=20, dash=[22, 12]), lab(350, 370, "4 km cutoff", 28, MUTED)]}

video(id="mtx-11", slug="microburst-macroburst-derecho", level="R", title="Microburst, Macroburst, Derecho: Falling Wind",
  topic="downbursts, microbursts vs macrobursts, gust fronts, squall lines and derechos, and telling straight-line wind damage from tornado damage",
  tags=["downburst", "microburst", "macroburst", "gust front", "derecho", "squall line", "straight-line winds", "damage survey"],
  lines=[("hook", "After a storm, a whole patch of trees lies flat. Was it a tornado? The answer is written in which way the trees fell."),
         ("q", "A damage survey finds trees blown down in a starburst pattern, all pointing outward, in a patch two and a half kilometers across."),
         ("q2", "Was it a tornado or a downburst? And if it was a downburst, is it a microburst or a macroburst?"),
         ("strat1", "Here is our strategy. Check the pattern first: swirling in, or spreading out. Then compare the size with four kilometers."),
         ("k1", "Now, key concept one. A downburst is a strong downdraft that hits the ground and spreads out. Rain cooled air is heavy, so it plunges."),
         ("k2", "Now, key concept two. A microburst spreads less than four kilometers across and lasts only minutes. A macroburst is four kilometers or wider."),
         ("k3", "Now, key concept three. The leading edge of a storm's cold outflow is a gust front. It can lift warm air into new storms."),
         ("s1", "Now, step one. Read the pattern. Tornado damage swirls in toward a center. Downburst damage points straight outward, like a starburst."),
         ("s2", "Our trees point outward, so this was a downburst, not a tornado. Straight line winds did the damage."),
         ("s3", "Now, step two. Measure. Two and a half kilometers is less than four, so it's a microburst."),
         ("s4", "Microbursts are dangerous for airplanes. A landing plane gets a headwind, then a downdraft, then a tailwind that steals its lift."),
         ("s5", "Now, step three. Zoom out. When a long line of storms sends downbursts racing for hundreds of miles, that's a derecho."),
         ("m1", "A common mistake: calling all wind damage a tornado. Straight line winds can be just as strong. The damage pattern tells them apart."),
         ("m2", "Another one: mixing up the units. Micro means under four kilometers, not under four miles."),
         ("try", "Your turn. A downburst flattens a corn field in a patch six kilometers wide. Microburst or macroburst?"),
         ("pause", PAUSE),
         ("ans1", "Six kilometers is wider than the four kilometer cutoff."),
         ("ans2", "So it's a macroburst."),
         ("recap", "To recap: outward damage means a downburst. Under four kilometers is micro, larger is macro. A long line of downbursts, that's a derecho."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[it("hook", "A patch of flattened trees: tornado or not?", "bullet"),
               it("q", "Trees point outward in a starburst · patch 2.5 km across", "note"), it("q2", "Tornado or downburst? Micro or macro?", "bullet")]),
          dict(from_="strat1", section="STRATEGY", items=[it("strat1", "Pattern first (in or out) · then size vs 4 km", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", head="Downbursts", diagram=DB11, items=[it("k1", "Downburst: downdraft hits the ground and spreads out", "bullet"),
               it("k2", "Microburst under 4 km · macroburst 4 km or more", "bullet"), it("k3", "Gust front: edge of the cold outflow · lifts warm air", "bullet")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Read the damage", wide=True, diagram=PAT11, items=[it("s1", "Tornado swirls in · downburst points out"),
               it("s2", "Ours point out → downburst (straight-line winds)"), it("s3", "2.5 km < 4 km → microburst", "answer")]),
          dict(from_="s4", section="WORKED SOLUTION", head="Why it matters", diagram=PLANE11, items=[it("s4", "Planes: headwind → downdraft → tailwind"),
               it("s5", "Long line of downbursts, hundreds of miles → derecho", "good")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ All wind damage is a tornado → read the pattern", "warn"),
               it("m2", "✗ Under 4 miles → the cutoff is 4 kilometers", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=TRY11, items=[it("try", "Downburst patch 6 km wide: micro or macro?", "bullet"),
               it("ans1", "6 km is wider than the 4 km cutoff"), it("ans2", "Macroburst", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Outward = downburst · under 4 km micro · gust front leads · line of downbursts = derecho", "good")])])

# ================= mtx-12  a hurricane's life story =================
STAGES = [("Tropical depression", 0, 38), ("Tropical storm", 39, 73), ("Hurricane", 74, 110), ("Major hurricane", 111, 200)]
def stage(mph): return next(n for n, lo, hi in STAGES if lo <= mph <= hi)
DAYS12 = [30, 45, 70, 90, 125]
check([stage(v) for v in DAYS12], ["Tropical depression", "Tropical storm", "Tropical storm", "Hurricane", "Major hurricane"])
check((stage(65), stage(115)), ("Tropical storm", "Major hurricane"))
SX12 = lambda v: 60 + v * 9.4    # mph → x
def scale12(show_bands=(None, None, None, None), marks=(), mshow=()):
    cols = ["#cfe3f7", "#9cc7ef", "#f6c48e", "#e57d6a"]
    names = ["depression", "tropical storm\n(named)", "hurricane", "major (Cat 3+)"]
    out = []
    for (n, lo, hi), c, nm, sh in zip(STAGES, cols, names, show_bands):
        x1, x2 = SX12(lo), SX12(min(hi + 1, 145))
        out += [rect(x1, 150, x2 - x1, 90, None, c, stroke=False, r=4, show=sh), lab((x1 + x2) / 2, 120, nm.split("\n")[0], 26, INK, show=sh),
                lab(x1, 270, str(lo), 26, MUTED, show=sh)]
    out.append(lab(SX12(145), 270, "mph", 26, MUTED))
    for (v, txt), sh in zip(marks, mshow):
        out += [arrow((SX12(v), 380), (SX12(v), 250), INK, show=sh), lab(SX12(v), 405, txt, 26, ACC, show=sh)]
    return out
KEY12 = {"w": 1500, "h": 440, "parts": scale12((0, 1, 1, 2))}
WS12 = {"w": 1500, "h": 470, "parts": scale12() +
        [p for v, d, sh in zip(DAYS12, range(1, 6), [0, 1, 1, 2, 2]) for p in [arrow((SX12(v), 365 + 35 * (d % 2)), (SX12(v), 250), INK, show=sh), lab(SX12(v), 395 + 35 * (d % 2), f"day {d}: {v}", 24, ACC, show=sh)]]}
EYE12 = {"w": 900, "h": 700, "parts": [circ(380, 330, 230, "#eef1f8", stroke=False),
    *[curve(*[(380 + (60 + 25 * a) * math.cos(a + k * 2.1), 330 + (60 + 25 * a) * math.sin(a + k * 2.1)) for a in [i * .25 for i in range(26)]], color=CLOUD2, w=26) for k in range(3)],
    circ(380, 330, 70, None, stroke=ACC, lw=28), circ(380, 330, 40, "#fff", stroke=False), lab(380, 330, "eye", 28, INK),
    lab(380, 60, "spiral rain bands", 28, MUTED), lab(380, 610, "eyewall: strongest winds", 28, ACC),
    poly([(700, 650), (770, 650), (870, 450), (820, 440)], CLOUD2, show=1), arrow((690, 400), (870, 400), BAD, "shear", show=1)]}
TRY12 = {"w": 1500, "h": 440, "parts": scale12() + [arrow((SX12(65), 370), (SX12(65), 250), INK), lab(SX12(65), 400, "before: 65", 26, ACC),
        arrow((SX12(115), 370), (SX12(115), 300), INK), lab(SX12(115), 400, "now: 115", 26, ACC)]}

video(id="mtx-12", slug="hurricane-life-story", level="R", title="A Hurricane's Life Story: Invest to Major",
  topic="tropical cyclone stages (invest, depression, tropical storm, hurricane, major hurricane), hurricane structure, and how wind shear and El Niño hold hurricanes back",
  tags=["hurricane", "tropical storm", "tropical depression", "invest", "major hurricane", "Saffir-Simpson", "eyewall", "El Nino", "wind shear"],
  lines=[("hook", "Every hurricane starts as a loose cluster of storms over warm water. How does it grow into a monster? Let's follow one from birth."),
         ("q", "Here are a storm's top winds over five days: thirty, forty five, seventy, ninety, and one hundred twenty five miles per hour."),
         ("q2", "Name its stage on each day. When does it get a name, and when does it become a major hurricane?"),
         ("strat1", "Here is our strategy. Learn the wind cutoffs for each stage. Then sort each day's wind into the right stage."),
         ("k1", "Now, key concept one. A disturbance being watched is called an invest. Once it spins, it's a tropical depression, with winds up to thirty eight."),
         ("k2", "Now, key concept two. At thirty nine miles per hour, it becomes a tropical storm and gets a name. At seventy four, it's a hurricane."),
         ("k3", "Now, key concept three. At one hundred eleven miles per hour, it's a major hurricane. That's category three or higher on the Saffir Simpson scale."),
         ("s1", "Now, step one. Day one, thirty miles per hour. That's under thirty nine, so it's a tropical depression."),
         ("s2", "Now, for step two, take days two and three: forty five and seventy. Both fall in the named tropical storm range."),
         ("s3", "Now, step three. Day four, ninety. That's a hurricane. Day five, one hundred twenty five. That's over one hundred eleven, a major hurricane."),
         ("s4", "A grown hurricane has a calm eye, a ring of the strongest winds called the eyewall, and spiral rain bands curling in."),
         ("s5", "Strong wind shear tilts a hurricane and tears it apart. During El Niño, shear over the Atlantic is stronger, so fewer hurricanes form there."),
         ("m1", "A common mistake: naming the storm too early. A depression gets a number. The name comes at thirty nine miles per hour."),
         ("m2", "Another one: thinking the eye is the worst part. The eye is calm. The strongest winds are in the eyewall around it."),
         ("try", "Your turn. A storm's winds jump from sixty five to one hundred fifteen miles per hour. What stage was it, and what is it now?"),
         ("pause", PAUSE),
         ("ans1", "Sixty five is between thirty nine and seventy three, so it was a tropical storm."),
         ("ans2", "One hundred fifteen is over one hundred eleven, so now it's a major hurricane."),
         ("recap", "To recap: invest, then depression. A name at thirty nine, a hurricane at seventy four, and major at one hundred eleven. Shear holds them back."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[it("hook", "From a cluster of storms to a monster", "bullet"),
               it("q", "Top winds, days 1–5: 30 · 45 · 70 · 90 · 125 mph", "note"), it("q2", "Stage each day? When named? When major?", "bullet")]),
          dict(from_="strat1", section="STRATEGY", items=[it("strat1", "Learn the wind cutoffs · sort each day into a stage", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", head="Wind cutoffs (sustained winds)", wide=True, diagram=KEY12, items=[it("k1", "Invest (being watched) → depression: closed spin, up to 38 mph", "bullet"),
               it("k2", "39 mph: tropical storm, gets a name · 74 mph: hurricane", "bullet"), it("k3", "111 mph: major hurricane (Category 3+, Saffir-Simpson)", "bullet")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Sort each day", wide=True, diagram=WS12, items=[it("s1", "Day 1: 30 → tropical depression"),
               it("s2", "Days 2–3: 45, 70 → tropical storm (named)"), it("s3", "Day 4: 90 → hurricane · day 5: 125 → major", "good")]),
          dict(from_="s4", section="WORKED SOLUTION", head="A grown hurricane", diagram=EYE12, items=[it("s4", "Calm eye · eyewall (strongest winds) · spiral bands"),
               it("s5", "Shear tears storms apart · El Niño → more Atlantic shear → fewer hurricanes", "good")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Naming a depression → the name comes at 39 mph", "warn"),
               it("m2", "✗ The eye is the worst part → the eyewall is", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=TRY12, items=[it("try", "Winds 65 → 115 mph: stage before and now?", "bullet"),
               it("ans1", "65: between 39 and 73 → tropical storm"), it("ans2", "115 ≥ 111 → major hurricane", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Depression · named at 39 · hurricane at 74 · major at 111 · shear and El Niño hold them back", "good")])])

# ================= mtx-13  storm surge =================
def sea13(x0, shelf_len, y_coast=300, w=380, show=None, label_=None):
    out = [poly([(x0, 420), (x0 + w - shelf_len, 420), (x0 + w, y_coast + 20), (x0 + w, 440), (x0, 440)], LAND, show=show),
           poly([(x0, 300), (x0 + w, y_coast - 10), (x0 + w, y_coast + 20), (x0 + w - shelf_len, 420), (x0, 420)], SEA, show=show)]
    if label_: out.append(lab(x0 + w / 2, 470, label_, 26, MUTED, show=show))
    return out
KEY13 = {"w": 900, "h": 640, "parts": [poly([(40, 300), (720, 300), (720, 322), (40, 520)], SEA),
    poly([(40, 520), (720, 322), (860, 250), (860, 560), (40, 560)], LAND),
    poly([(330, 300), (760, 300), (840, 262), (720, 240)], BLUE, show=0), arrow((60, 200), (380, 200), MUTED, show=0), lab(220, 160, "wind pushes water ashore", 26, MUTED, show=0),
    lab(700, 200, "surge", 30, BLUE, show=0), lab(330, 600, "shallow, gentle floor → water piles up", 26, INK, show=1)]}
MAP13 = {"w": 1500, "h": 440, "parts": [poly([(0, 0), (720, 0), (720, 120), (0, 120)], LAND), poly([(0, 120), (720, 120), (720, 440), (0, 440)], SEA),
    lab(140, 60, "Town B", 30, INK), lab(580, 60, "Town A", 30, INK), circ(360, 260, 30, "#fff", stroke=ACC, lw=8), arrow((360, 400), (360, 300), INK), lab(420, 400, "moving north", 24, MUTED, "left"),
    arrow((480, 300), (480, 150), BAD, show=0), lab(560, 230, "onshore", 26, BAD, show=0), arrow((240, 150), (240, 300), MUTED, show=0), lab(150, 230, "offshore", 26, MUTED, show=0),
    table(790, 40, 230, 72, [["Factor", "Town A", "Town B"], ["Wind side", "✓ right", "left"], ["Sea floor", "✓ shallow", "steep"], ["Tide", "✓ high", "low"], ["Angle, size", "same", "same"]], 28, id="t")]}
TRY13 = {"w": 900, "h": 320, "parts": [poly([(20, 60), (420, 60), (420, 90), (20, 260)], SEA), poly([(20, 260), (420, 90), (420, 260)], LAND), lab(220, 300, "Coast X: long, shallow shelf", 26, MUTED),
    poly([(480, 60), (880, 60), (880, 90), (820, 260), (480, 260)], SEA), poly([(820, 260), (880, 90), (880, 260)], LAND), lab(680, 300, "Coast Y: drops off steeply", 26, MUTED)]}

video(id="mtx-13", slug="storm-surge", level="R", title="Why Storm Surge Is a Hurricane's Deadliest Danger",
  topic="what builds a storm surge: onshore wind, low pressure, a shallow continental shelf, landfall angle and size, and the tide (storm tide)",
  tags=["storm surge", "storm tide", "hurricane", "continental shelf", "Hurricane Katrina", "Hurricane Ian", "coastal flooding"],
  lines=[("hook", "In hurricanes, water has taken more lives than wind. That water is the storm surge."),
         ("q", "A hurricane moving north comes ashore between two towns. Town A is right of the eye, on a shallow sea floor, at high tide."),
         ("q2", "Town B is to the left, where the sea floor drops off steeply, at low tide. Which town floods worse?"),
         ("strat1", "Here is our strategy. List what builds a surge. Then check each town against the list."),
         ("k1", "Now, key concept one. Storm surge is ocean water pushed ashore, mostly by wind. Low pressure in the eye lets the sea bulge up."),
         ("k2", "Now, key concept two. Over a shallow, gently sloping sea floor, water can only go up and inland. A steep floor lets it sink back."),
         ("k3", "Now, key concept three. Storm tide is the surge plus the normal tide. The same surge reaches higher at high tide."),
         ("s1", "Now, step one. Wind. North of the equator, hurricane winds spin counterclockwise. For a storm moving north, the right side blows onshore. That's Town A."),
         ("s2", "Now, step two. The sea floor. Town A's shallow shelf makes the surge taller. Town B's steep shelf lets the water drain away."),
         ("s3", "Now, step three. The tide. Town A gets the surge on top of high tide. Town B gets it at low tide."),
         ("s4", "Angle and size are the same for both towns. A large storm, or one hitting the coast head on, pushes more water."),
         ("s5", "So Town A floods worse on every count. On the shallow Mississippi coast, Hurricane Katrina raised the water more than twenty feet."),
         ("m1", "A common mistake: judging surge by category alone. A large, weaker storm over a shallow shelf can push more water than a small, strong one."),
         ("m2", "Another one: thinking low pressure makes most of the surge. The wind does most of the work. Low pressure adds only a small bulge."),
         ("try", "Your turn. One storm, same tide, two coasts. Coast X has a long, shallow shelf. Coast Y drops off steeply. Which surge is taller?"),
         ("pause", PAUSE),
         ("ans1", "On the shallow shelf, the water piles up with nowhere to go. On the steep coast, it can sink back."),
         ("ans2", "So Coast X gets the taller surge."),
         ("recap", "Now, to recap: wind pushes the surge, low pressure adds a bulge, shallow shelves make it taller, and high tide lifts it more."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[it("hook", "Water, not wind, is a hurricane's top killer", "bullet"),
               it("q", "A: right of the eye · shallow floor · high tide", "note"), it("q2", "B: left of the eye · steep floor · low tide → who floods worse?", "bullet")]),
          dict(from_="strat1", section="STRATEGY", items=[it("strat1", "List what builds a surge · check each town", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", head="What builds a surge", diagram=KEY13, items=[it("k1", "Wind pushes water ashore · low pressure adds a small bulge", "bullet"),
               it("k2", "Shallow, gentle sea floor → water piles up", "bullet"), it("k3", "Storm tide = surge + normal tide", "bullet")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Check each town", wide=True, diagram=MAP13, items=[it("s1", "Right side blows onshore → A", hi=["row1"]),
               it("s2", "Shallow shelf → A's surge is taller", hi=["row2"]), it("s3", "High tide → A", hi=["row3"]), it("s4", "Angle and size: same storm, same for both", hi=["row4"])]),
          dict(from_="s5", section="WORKED SOLUTION", items=[it("s5", "Town A floods worse", "answer"),
               it("s5", "Katrina (2005): water rose more than 20 ft on the shallow Mississippi coast (NOAA)", "note")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Surge by category alone → size and shelf matter too", "warn"),
               it("m2", "✗ Low pressure makes most of it → wind does", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=TRY13, items=[it("try", "Same storm and tide: X or Y?", "bullet"),
               it("ans1", "Shallow shelf: water piles up, nowhere to go"), it("ans2", "Coast X", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Wind pushes · pressure bulges · shallow shelf · high tide · right side onshore", "good")])])

# ================= mtx-14  precipitation type =================
TX = lambda c: 450 + c * 32          # °C → x
HY = lambda km: 620 - km * 180       # km → y
def profile14(pts, show_bands=None, warm=None, cold=None):
    out = [wire((TX(-10), HY(0)), (TX(10), HY(0)), color=MUTED, w=4), wire((TX(-10), HY(0)), (TX(-10), HY(3.1)), color=MUTED, w=4),
           wire((TX(0), HY(0)), (TX(0), HY(3.1)), color=BLUE, w=4, dash=[12, 10]), lab(TX(0), HY(3.1) - 25, "0 °C", 26, BLUE),
           *[lab(TX(c), HY(0) + 30, (f"{c:+d}" if c else "0") + (" °C" if c == 10 else ""), 22, MUTED) for c in (-10, -5, 5, 10)], 
           *[lab(TX(-10) - 14, HY(k), f"{k} km", 22, MUTED, "right") for k in (0, 1, 2, 3)]]
    if warm: out.append(rect(TX(-10), HY(warm[1]), TX(10) - TX(-10), HY(warm[0]) - HY(warm[1]), None, "rgba(217,56,74,.13)", stroke=False, r=0, show=show_bands))
    if cold: out.append(rect(TX(-10), HY(cold[1]), TX(10) - TX(-10), HY(cold[0]) - HY(cold[1]), None, "rgba(59,111,216,.15)", stroke=False, r=0, show=show_bands))
    out.append(curve(*[(TX(c), HY(k)) for c, k in pts], color=RED, w=7))
    return out
P14 = [(-2, 0), (0, .3), (3, .8), (0, 1.5), (-8, 3)]
P14T = [(-6, 0), (0, 1.5), (1, 1.65), (0, 1.8), (-9, 3)]
FX = 790
W14 = {"w": 1000, "h": 700, "parts": profile14(P14, warm=(.3, 1.5), cold=(0, .3)) + [
    lab(FX, HY(2.3), "❄", 54, BLUE, show=0), lab(FX + 40, HY(2.3), "snow", 24, MUTED, "left", show=0),
    circ(FX, HY(1), 18, BLUE, stroke=False, show=1), lab(FX + 40, HY(1), "melts", 24, MUTED, "left", show=1),
    circ(FX, HY(.15), 18, "#9cc7ef", stroke=BLUE, lw=4, show=2), lab(FX + 40, HY(.15), "still liquid", 22, MUTED, "left", show=2),
    wire((FX - 70, HY(0) - 6), (FX + 70, HY(0) - 6), color="#9cc7ef", w=14, show=3), lab(FX + 40, HY(0) - 40, "glaze", 24, BLUE, "left", show=3)]}
KEY14 = {"w": 900, "h": 600, "parts": [lab(220, 40, "Bergeron: cold cloud", 26, ACC, show=0), lab(220, 200, "❄", 110, BLUE, show=0),
    *[circ(220 + dx, 200 + dy, 14, "#9cc7ef", stroke=False, show=0) for dx, dy in [(-130, -60), (120, -70), (-140, 80), (130, 70), (0, 130)]],
    *[arrow((220 + dx * .8, 200 + dy * .8), (220 + dx * .45, 200 + dy * .45), MUTED, show=0) for dx, dy in [(-130, -60), (120, -70), (-140, 80), (130, 70)]],
    lab(680, 40, "warm cloud: drops merge", 26, ACC, show=1), circ(640, 150, 30, BLUE, stroke=False, show=1), circ(700, 230, 18, BLUE, stroke=False, show=1), arrow((640, 190), (680, 220), MUTED, show=1),
    circ(680, 330, 40, BLUE, stroke=False, show=1), lab(680, 400, "drops bump and merge", 24, MUTED, show=1),
    rect(60, 460, 190, 70, "snow", "#eef1f8", 26, INK, stroke=False, r=10, show=2), rect(260, 460, 190, 70, "sleet", "#cfe3f7", 26, INK, stroke=False, r=10, show=2),
    rect(460, 460, 190, 70, "freezing rain", "#9cc7ef", 24, INK, stroke=False, r=10, show=2), rect(660, 460, 190, 70, "rain", "#f6c48e", 26, INK, stroke=False, r=10, show=2),
    lab(450, 570, "the layers it falls through decide", 26, ACC, show=2)]}
T14 = {"w": 1000, "h": 700, "parts": profile14(P14T, warm=(1.5, 1.8), cold=(0, 1.5))}

video(id="mtx-14", slug="snow-sleet-freezing-rain", level="R", title="Snow, Sleet, Freezing Rain or Rain? Read the Layers",
  topic="precipitation type from the temperature layers (snow, sleet, freezing rain, rain), the Bergeron process and collision-coalescence",
  tags=["freezing rain", "sleet", "snow", "precipitation type", "Bergeron process", "collision coalescence", "ice storm", "temperature profile"],
  lines=[("hook", "Same storm, same clouds, but one town gets snow, the next gets ice pellets, and the next gets a glaze of ice. Why?"),
         ("q", "A weather balloon finds freezing air at the ground, but only three hundred meters deep. Above that is a warm layer, then freezing air again."),
         ("q2", "Snow is falling from the cloud. What reaches the ground?"),
         ("strat1", "Here is our strategy. Follow one snowflake down. At each layer, ask: does it melt, or does it freeze?"),
         ("k1", "Now, key concept one. Most rain outside the tropics starts as ice. In the Bergeron process, ice crystals grow by stealing vapor from supercooled droplets."),
         ("k2", "Now, key concept two. In warm clouds, drops grow another way. They bump into each other and merge. That's collision and coalescence."),
         ("k3", "Now, key concept three. Whether snow, sleet, freezing rain, or rain reaches you depends on the temperature layers it falls through."),
         ("s1", "Now, step one. The snowflake falls out of the cold cloud. Above the warm layer, it's still snow."),
         ("s2", "Now, step two. The warm layer is above freezing, so the snowflake melts into a raindrop."),
         ("s3", "Now, step three. The cold layer near the ground is only three hundred meters deep. That's too thin for the drop to refreeze."),
         ("s4", "The drop stays liquid, but colder than freezing. That's supercooled. When it hits a road or a tree, it freezes into a glaze."),
         ("s5", "So the answer is freezing rain. Enough of it makes an ice storm."),
         ("m1", "A common mistake: looking only at the ground temperature. Sleet and freezing rain both have freezing air at the ground. The layers above decide."),
         ("m2", "Another one: mixing up sleet and freezing rain. Sleet hits the ground as ice pellets. Freezing rain hits as liquid, then freezes."),
         ("try", "Your turn. This time, the freezing air near the ground is one and a half kilometers deep, under a thin warm layer. What falls?"),
         ("pause", PAUSE),
         ("ans1", "The warm layer melts the snowflake. Then the drop falls through a deep cold layer, with plenty of time to refreeze."),
         ("ans2", "So it lands as ice pellets. We call that sleet."),
         ("recap", "To recap: cold all the way, snow. Warm layer, then deep cold layer, sleet. Warm layer, then thin cold layer, freezing rain. Warm below, rain."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[it("hook", "Snow, ice pellets or a glaze of ice from one storm?", "bullet"),
               it("q", "Freezing at the ground (300 m deep) · warm layer above · freezing again higher", "note"), it("q2", "Snow falls from the cloud: what reaches the ground?", "bullet")]),
          dict(from_="strat1", section="STRATEGY", items=[it("strat1", "Follow one snowflake down: melt or freeze at each layer?", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", head="How precipitation forms", diagram=KEY14, items=[it("k1", "Bergeron: ice crystals grow, supercooled drops shrink", "bullet"),
               it("k2", "Warm clouds: collision–coalescence", "bullet"), it("k3", "The temperature layers decide the type", "bullet")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Follow the snowflake", diagram=W14, items=[it("s1", "In the cold cloud: snow"),
               it("s2", "Warm layer: melts → raindrop"), it("s3", "Cold layer only 300 m: can't refreeze"), it("s4", "Supercooled drop freezes on contact → glaze"),
               it("s5", "Freezing rain", "answer")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Only the ground temperature → read the layers above", "warn"),
               it("m2", "✗ Sleet = freezing rain → sleet lands as pellets, freezing rain as liquid", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=T14, items=[it("try", "Thin warm layer over 1.5 km of cold air: what falls?", "bullet"),
               it("ans1", "Melts aloft, then deep cold layer refreezes it"), it("ans2", "Sleet (ice pellets)", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "All cold: snow · warm then deep cold: sleet · warm then thin cold: freezing rain · warm below: rain", "good")])])

# ================= mtx-15  hail =================
HAIL = [("Pea", "¼ in", 24), ("Quarter", "1 in", 49), ("Golf ball", "1¾ in", 64), ("Tennis ball", "2½ in", 77), ("Baseball", "2¾ in", 81), ("Grapefruit", "4 in", 98)]
def hail_for(mph): return [h for h in HAIL if h[2] <= mph][-1]
check(hail_for(65)[0], "Golf ball"); check(next(h for h in HAIL if h[0] == "Tennis ball")[2], 77)
HT = [["Hail size", "Diameter", "Updraft (mph)"]] + [[a, b, f"about {c}"] for a, b, c in HAIL]
KEY15 = {"w": 900, "h": 700, "parts": [ground(20, 880, 650), *cloud(420, 520, 90, 360, anvil=90), wire((240, 330), (600, 330), color=BLUE, w=4, dash=[12, 10]),
    lab(640, 330, "0 °C", 24, BLUE, "left"), up(420, 630, 140),
    *[circ(300 + 40 * (i % 4), 200 + 35 * (i // 4), 9, "#9cc7ef", stroke=False, show=0) for i in range(8)],     lab(150, 210, "supercooled drops", 24, BLUE, show=0),
    curve((470, 460), (530, 300), (500, 170), (450, 200), (470, 330), (520, 220), color=INK, w=4, dash=[8, 8], show=1), circ(520, 220, 20, "#fff", stroke=INK, lw=4, show=1),
    lab(720, 520, "stronger updraft → bigger hail", 24, ACC, show=1),
    circ(160, 560, 40, "#eef4fb", stroke=INK, lw=5, show=2), lab(160, 625, "1 inch = severe", 26, BAD, show=2)]}
RINGS15 = {"w": 900, "h": 650, "parts": [circ(450, 300, r, f, stroke=INK if r == 230 else False, lw=4, show=1) for r, f in [(230, "#f4f8fd"), (190, "#dde6f2"), (150, "#f4f8fd"), (110, "#dde6f2"), (75, "#f4f8fd")]] + \
    [circ(450, 300, 40, "#b9c1d0", stroke=False, show=0), lab(450, 590, "embryo: graupel", 26, MUTED, show=0),
     lab(780, 140, "clear: froze slowly", 24, MUTED, show=1), lab(780, 460, "milky: froze fast,", 24, MUTED, show=1), lab(780, 490, "trapped bubbles", 24, MUTED, show=1)]}
TAB15 = {"w": 900, "h": 560, "parts": [table(30, 20, 280, 70, HT, 30, id="t"), lab(450, 540, "approximate values · NWS", 22, MUTED)]}

video(id="mtx-15", slug="how-hail-grows", level="R", title="How Hail Grows: Updraft Speed vs Hail Size",
  topic="how hailstones grow by riming in a thunderstorm updraft, clear and milky growth layers, severe hail size, and updraft speed vs hail size",
  tags=["hail", "hailstone", "riming", "graupel", "updraft", "severe hail", "supercooled water", "thunderstorm"],
  lines=[("hook", "Hail falls in summer, when it's warm outside. So how can a ball of ice grow as big as a golf ball?"),
         ("q", "A thunderstorm's updraft blows upward at about sixty five miles per hour. About how big can its hail grow? And is it severe hail?"),
         ("strat1", "Here is our strategy. Learn how a hailstone grows. Then use a table that matches updraft speed to hail size."),
         ("k1", "Now, key concept one. High in a storm, cloud drops stay liquid below freezing. They're supercooled. When they touch ice, they freeze on. That's riming."),
         ("k2", "Now, key concept two. A hailstone keeps growing while the updraft holds it up. Bigger stones are heavier, so they need stronger updrafts."),
         ("k3", "Now, key concept three. In the United States, hail one inch across or larger, about the size of a quarter, counts as severe."),
         ("s1", "Now, step one. Start with a small ball of soft ice, called graupel. The updraft carries it through the supercooled water."),
         ("s2", "Now, step two. Layers form. Where water freezes slowly, the ice is clear. Where it freezes fast and traps air bubbles, the ice is milky."),
         ("s3", "Now, step three. Read the table. Golf ball hail, about one and three quarter inches, needs an updraft of about sixty four miles per hour."),
         ("s4", "Our updraft is about sixty five, so hail could grow to golf ball size. That's bigger than one inch, so it's severe."),
         ("s5", "When the stone gets too heavy, or slips out of the updraft, it falls to the ground."),
         ("m1", "A common mistake: thinking each layer means one trip up and down. The layers show changing growth conditions, not a simple count of trips."),
         ("m2", "Another one: thinking hail needs cold weather at the ground. It grows high in the storm, where it's below freezing even in summer."),
         ("try", "Your turn. A storm drops hail the size of a tennis ball, about two and a half inches across. About how strong was the updraft?"),
         ("pause", PAUSE),
         ("ans1", "On the table, tennis ball hail matches an updraft of about seventy seven miles per hour."),
         ("ans2", "So the updraft was about seventy seven miles per hour, and the hail was severe."),
         ("recap", "To recap: supercooled drops freeze onto ice, the updraft holds the stone up, stronger updrafts make bigger hail, and one inch or more is severe."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[it("hook", "Golf-ball ice on a warm summer day?", "bullet"),
               it("q", "Updraft ~65 mph: how big can the hail grow? Severe?", "bullet")]),
          dict(from_="strat1", section="STRATEGY", items=[it("strat1", "How hail grows · then updraft vs size table", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", head="Growing hail", diagram=KEY15, items=[it("k1", "Supercooled drops freeze onto ice: riming", "bullet"),
               it("k2", "Grows while the updraft holds it · bigger needs stronger", "bullet"), it("k3", "Severe hail: 1 inch (quarter size) or larger", "bullet")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Inside a hailstone", diagram=RINGS15, items=[it("s1", "Embryo: graupel, carried through supercooled water"),
               it("s2", "Clear layers: slow freezing · milky: fast, trapped bubbles")]),
          dict(from_="s3", section="WORKED SOLUTION", head="Updraft vs hail size", diagram=TAB15, items=[it("s3", "Golf ball (1¾ in) needs ~64 mph", hi=["row3"]),
               it("s4", "65 mph → golf ball · over 1 inch → severe", "answer", hi=["row3"]), it("s5", "Too heavy, or out of the updraft → it falls")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ One layer = one trip → layers show changing growth conditions", "warn"),
               it("m2", "✗ Hail needs cold weather → it grows high in the storm", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=TAB15, items=[it("try", "Tennis-ball hail (2½ in): updraft?", "bullet"),
               it("ans1", "Tennis ball row → about 77 mph", hi=["row4"]), it("ans2", "About 77 mph · severe", "answer", hi=["row4"])]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Riming · updraft holds it · stronger updraft, bigger hail · 1 inch+ is severe", "good")])])

# ================= mtx-16  lightning =================
def storm16(extra):
    return {"w": 900, "h": 700, "parts": [ground(20, 880, 650), *cloud(330, 520, 130, 320, anvil=130), *extra]}
CH16 = storm16([lab(330, 190, "+ + + +", 40, BAD, show=0), lab(660, 120, "+ + +", 36, BAD, show=0), lab(330, 340, "− − − − −", 44, BLUE, show=0),
    lab(330, 470, "+", 36, BAD, show=1), lab(170, 470, "small + pocket", 22, BAD, show=1)])
ST16 = storm16([lab(330, 190, "+ + + +", 40, BAD), lab(660, 120, "+ + +", 36, BAD), lab(330, 340, "− − − − −", 44, BLUE), lab(330, 470, "+", 36, BAD),
    bolt([(260, 330), (300, 280), (280, 250), (330, 200)], show=0), lab(140, 260, "intracloud", 24, MUTED, show=0),
    bolt([(330, 360), (300, 450), (330, 520), (290, 600), (310, 650)], show=1), lab(150, 560, "− CG", 30, BLUE, show=1),
    bolt([(720, 140), (770, 300), (740, 420), (800, 540), (780, 650)], color=RED, show=2), lab(850, 240, "+ CG", 30, BAD, show=2),
    *[ell(560, 640, 40 + 30 * i, 25 + 18 * i, MUTED, 3, show=3) for i in range(2)], rect(545, 615, 30, 30, None, INK, stroke=False, r=4, show=3), lab(560, 580, "sensor", 24, MUTED, show=3)])
KEY16 = {"w": 900, "h": 600, "parts": [lab(450, 40, "−10 to −20 °C, with supercooled water", 26, MUTED),
    circ(400, 330, 70, "#b9c1d0", stroke=False), lab(400, 330, "graupel", 24, INK), circ(520, 250, 22, "#e6f0fb", stroke=BLUE, lw=4), lab(600, 250, "ice crystal", 24, MUTED, "left"),
    arrow((520, 220), (520, 90), RED, show=1), lab(560, 110, "+ rides the updraft up", 26, BAD, "left", show=1), lab(400, 450, "− heavier, stays in the middle", 26, BLUE, show=1)]}
TRY16 = storm16([lab(330, 190, "+ + + +", 40, BAD), lab(660, 120, "+ + +", 36, BAD), lab(330, 340, "− − − − −", 44, BLUE), bolt([(720, 140), (770, 300), (740, 420), (800, 540), (780, 650)], color=MUTED),
    lab(840, 400, "?", 60, BAD)])

video(id="mtx-16", slug="lightning-inside-the-cloud", level="R", title="Lightning From the Inside: How Storms Build Charge",
  topic="how thunderstorms build charge (graupel and ice crystal collisions), where the charges sit, intracloud, cloud-to-cloud and cloud-to-ground lightning, positive lightning, detection networks and lightning safety",
  tags=["lightning", "charge separation", "graupel", "positive lightning", "cloud to ground", "intracloud lightning", "lightning detection", "lightning safety"],
  lines=[("hook", "A lightning bolt is hotter than the surface of the sun. But how does a cloud build up that much electric charge?"),
         ("q", "A storm cloud has three charge regions. Where do positive and negative charges collect? And what lightning can strike far from the rain?"),
         ("strat1", "Here is our strategy. Follow the collisions inside the cloud. Then match each charge region to the lightning it makes."),
         ("k1", "Now, key concept one. In the middle of the cloud, soft hail called graupel bumps into tiny ice crystals, with supercooled water around them."),
         ("k2", "Now, key concept two. Each bump moves charge. The light crystals turn positive and ride the updraft to the top. The heavier graupel turns negative."),
         ("k3", "Now, key concept three. Lightning is a giant spark between opposite charges: inside one cloud, from cloud to cloud, or from cloud to ground."),
         ("s1", "Now, step one. The top of the cloud and its anvil collect positive charge. The middle holds the main negative charge."),
         ("s2", "A smaller positive pocket often sits near the cloud base."),
         ("s3", "Now, step two. Most lightning stays inside the cloud. That's intracloud lightning."),
         ("s4", "Now, step three. Most cloud to ground strikes bring negative charge down from the middle of the cloud."),
         ("s5", "A strike from the positive anvil is positive lightning. It's stronger, lasts longer, and can hit miles from the rain. A bolt from the blue."),
         ("s6", "Sensors across the country pick up each strike's radio burst. Comparing the signals pinpoints where it hit, within seconds."),
         ("m1", "A common mistake: waiting for rain before going inside. Lightning can strike miles ahead of a storm. When thunder roars, go indoors."),
         ("m2", "Another one: going back out too soon. The National Weather Service says to wait thirty minutes after the last thunder."),
         ("try", "Your turn. A bolt strikes from the top of the anvil, far from the rain. What charge does it carry, and what type is it?"),
         ("pause", PAUSE),
         ("ans1", "The anvil holds positive charge, carried up by the light ice crystals."),
         ("ans2", "So it's positive cloud to ground lightning, the bolt from the blue."),
         ("recap", "To recap: graupel and ice crystals trade charge. Positive on top, negative in the middle. Most strikes stay inside. When thunder roars, go indoors."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[it("hook", "Hotter than the sun's surface: where does the charge come from?", "bullet"),
               it("q", "Three charge regions: where is + and −? What strikes far from the rain?", "bullet")]),
          dict(from_="strat1", section="STRATEGY", items=[it("strat1", "Follow the collisions · match charge regions to lightning types", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", head="Charging the cloud", diagram=KEY16, items=[it("k1", "Graupel hits ice crystals (with supercooled water)", "bullet"),
               it("k2", "Crystals → + and rise · graupel → − and stays", "bullet"), it("k3", "Lightning: in-cloud · cloud-to-cloud · cloud-to-ground", "bullet")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Where the charge sits", diagram=CH16, items=[it("s1", "Top and anvil: + · middle: main −"),
               it("s2", "Small + pocket near the base")]),
          dict(from_="s3", section="WORKED SOLUTION", head="Kinds of strikes", diagram=ST16, items=[it("s3", "Most lightning: intracloud"),
               it("s4", "Most CG strikes: − from the middle"), it("s5", "+ CG from the anvil: stronger, far from rain", "good"), it("s6", "Sensor networks pinpoint each strike")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Wait for rain → when thunder roars, go indoors", "warn"),
               it("m2", "✗ Back out too soon → wait 30 minutes after the last thunder", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=TRY16, items=[it("try", "Strike from the anvil top, far from rain: charge and type?", "bullet"),
               it("ans1", "Anvil holds + charge"), it("ans2", "Positive cloud-to-ground lightning", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Graupel–ice collisions · + top, − middle · most strikes in-cloud · thunder roars → go indoors", "good")])])

# ================= mtx-17  winter's worst =================
LOG17 = [("12–1 PM", 36, "½"), ("1–2 PM", 37, "⅛"), ("2–3 PM", 41, "⅛"), ("3–4 PM", 39, "⅛"), ("4–5 PM", 33, "⅛")]
VIS = {"½": .5, "⅛": .125, "1": 1.0}
def blizzard_hours(log): return [w >= 35 and VIS[v] < .25 for _, w, v in log]
def longest(run):
    best = cur = 0
    for ok in run: cur = cur + 1 if ok else 0; best = max(best, cur)
    return best
check(blizzard_hours(LOG17), [False, True, True, True, False]); check(longest(blizzard_hours(LOG17)), 3)
LOG17T = [("6–7 AM", 40, "½"), ("7–8 AM", 43, "½"), ("8–9 AM", 44, "½"), ("9–10 AM", 41, "½"), ("10–11 AM", 40, "½")]
check(longest(blizzard_hours(LOG17T)), 0)
def logtab(log, marks=True):
    rows = [["Hour", "Wind (mph)", "Visibility (mi)"]] + [[h, str(w), v] for h, w, v in log]
    out = [table(80, 20, 300, 66, rows, 30, id="t")]
    if marks:
        for i, ok in enumerate(blizzard_hours(log)):
            out.append(lab(1020, 20 + 66 * (i + 1) + 33, "✓" if ok else "✗", 40, GOOD if ok else BAD, show=[0, 1, 1, 1, 2][i]))
    return out
L17 = {"w": 1100, "h": 420, "parts": logtab(LOG17) + [rect(70, 20 + 66 * 2 - 4, 1000, 66 * 3 + 8, None, "rgba(26,127,75,.10)", stroke=False, r=10, show=3)]}
LAKE17 = {"w": 900, "h": 600, "parts": [ell(380, 300, 260, 110, BLUE, 6, show=2), poly([(140, 300), (200, 220), (560, 200), (640, 300), (560, 390), (200, 385)], "#bcd8f2", show=2),
    arrow((60, 300), (700, 300), MUTED, "cold wind", show=2), lab(380, 430, "fetch: path over water", 26, BLUE, show=2),
    *[lab(740 + 40 * (i % 3), 250 + 45 * (i // 3), "❄", 34, BLUE, show=2) for i in range(9)], lab(780, 420, "heavy snow downwind", 24, ACC, show=2),
    lab(450, 540, "ice storm: freezing rain coats everything", 26, MUTED, show=3)]}
T17 = {"w": 1000, "h": 420, "parts": [dict(p, at=[0, 20]) for p in logtab(LOG17T, marks=False)]}

video(id="mtx-17", slug="is-it-a-blizzard", level="R", title="Is It a Blizzard? Winter's Worst Storms",
  topic="the NWS blizzard definition applied to an hourly weather log, plus nor'easters, lake-effect snow and fetch, and ice storms",
  tags=["blizzard", "blizzard definition", "nor'easter", "lake effect snow", "fetch", "ice storm", "winter storm", "Storm of the Century"],
  lines=[("hook", "Not every big snowstorm is a blizzard. A blizzard doesn't even need much new snow. It's all about wind and how far you can see."),
         ("q", "Here is an hourly weather log from a snowstorm. It lists the wind speed and the visibility, how far you can see, for each hour."),
         ("q2", "Did this town have a blizzard?"),
         ("strat1", "Here is our strategy. Check every hour against the two rules. Then look for at least three hours in a row that pass both."),
         ("k1", "Now, key concept one. A blizzard means winds of thirty five miles per hour, with falling or blowing snow cutting visibility under a quarter mile."),
         ("k2", "Now, key concept two. Those conditions must last three hours or more. The temperature and the amount of new snow don't matter."),
         ("k3", "Now, key concept three. Winter's worst storms come in different kinds: nor'easters, lake effect snow, and ice storms."),
         ("s1", "Now, step one. Noon to one. The wind is thirty six, but you can see half a mile. That fails the visibility rule."),
         ("s2", "Now, step two. One to four. Winds of thirty seven, forty one, and thirty nine, with visibility of one eighth mile. All three hours pass."),
         ("s3", "Now, step three. Four to five. Visibility is still low, but the wind drops to thirty three. That hour fails."),
         ("s4", "Three hours in a row pass both rules, from one to four. So yes, it was a blizzard."),
         ("s5", "A nor'easter is a strong storm along the East Coast, with winds from the northeast."),
         ("s5b", "In March of nineteen ninety three, a nor'easter called the Storm of the Century hit the whole East Coast."),
         ("s6", "Lake effect snow forms when cold air crosses a warmer lake. The longer the path over water, called the fetch, the more snow falls downwind."),
         ("s7", "An ice storm brings freezing rain that coats everything. A quarter inch of ice can snap branches and bring down power lines."),
         ("m1", "A common mistake: calling any heavy snowstorm a blizzard. Two feet of snow with calm winds is not a blizzard. Wind and visibility decide."),
         ("m2", "Another one: adding up hours that aren't together. The blizzard conditions must last three hours in a row."),
         ("try", "Your turn. In another log, winds blow forty miles per hour or more for five hours, but you can always see half a mile. Blizzard?"),
         ("pause", PAUSE),
         ("ans1", "The wind passes every hour, but visibility never drops below a quarter mile."),
         ("ans2", "So it's not a blizzard. It's a very windy snowstorm."),
         ("recap", "To recap: a blizzard needs winds of thirty five or more and visibility under a quarter mile, for three hours. Fetch powers lake effect snow."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[it("hook", "Not every big snowstorm is a blizzard", "bullet"),
               it("q", "An hourly log: wind speed and visibility", "note"), it("q2", "Did this town have a blizzard?", "bullet")]),
          dict(from_="strat1", section="STRATEGY", items=[it("strat1", "Check each hour against both rules · look for 3 hours in a row", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", items=[it("k1", "Blizzard: wind 35 mph or more + falling or blowing snow, visibility under ¼ mile", "bullet"),
               it("k2", "… for 3 hours or more · temperature and snow amount don't matter", "bullet"), it("k3", "Also: nor'easters · lake-effect snow · ice storms", "bullet")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Check every hour", wide=True, diagram=L17, items=[it("s1", "12–1: wind OK, visibility ½ mi ✗", hi=["row1"]),
               it("s2", "1–4: 37, 41, 39 mph · ⅛ mi ✓✓✓", hi=["row2", "row3", "row4"]), it("s3", "4–5: wind 33 ✗", hi=["row5"]), it("s4", "3 hours in a row → blizzard", "answer")]),
          dict(from_="s5", section="WORKED SOLUTION", head="Winter's other worst storms", diagram=LAKE17, items=[it("s5", "Nor'easter: East Coast storm, NE winds"), it("s5b", "March 1993: the Storm of the Century"),
               it("s6", "Lake-effect snow: longer fetch → more snow downwind"), it("s7", "Ice storm: ¼ inch of ice snaps branches and power lines")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Any heavy snow is a blizzard → wind and visibility decide", "warn"),
               it("m2", "✗ Adding up scattered hours → 3 hours in a row", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=T17, items=[it("try", "Winds 40+ mph for 5 hours, visibility ½ mile: blizzard?", "bullet"),
               it("ans1", "Wind passes, visibility never under ¼ mile"), it("ans2", "Not a blizzard", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "35+ mph · under ¼ mile · 3 hours · fetch → lake-effect · freezing rain → ice storm", "good")])])

# ================= mtx-18  too hot, too dry, too wet =================
def heat_index(T, R):
    """NWS Rothfusz regression (°F, %RH), valid for these warm, humid cells."""
    return (-42.379 + 2.04901523 * T + 10.14333127 * R - .22475541 * T * R - .00683783 * T * T - .05481717 * R * R
            + .00122874 * T * T * R + .00085282 * T * R * R - .00000199 * T * T * R * R)
TS, RS = [88, 90, 92, 94, 96], [45, 50, 55, 60]
HI = [[round(heat_index(T, R)) for R in RS] for T in TS]
HI[1][0] = 93   # 90 °F / 45%: Rothfusz gives 92.49; the published NWS chart shows 93 (the other 19 cells match the chart)
check(HI[3][2], 106); check(HI[1][3], 100)
def level(h): return "Caution" if h < 90 else "Extreme caution" if h < 103 else "Danger" if h < 125 else "Extreme danger"
check(level(106), "Danger"); check(level(100), "Extreme caution")
CW, CH = 150, 68
def hi_tab(ring=None, show=None):
    rows = [["°F \\ RH"] + [f"{r}%" for r in RS]] + [[f"{T}°F"] + [str(v) for v in row] for T, row in zip(TS, HI)]
    out = [table(60, 20, CW, CH, rows, 30, id="t")]
    if ring: r, c = ring; out.append(ell(60 + CW * (c + 1.5), 20 + CH * (r + 1.5), CW * .45, CH * .48, BAD, 7, show=show))
    out += [rect(60, 470, 190, 56, "Caution 80–90", "#fdf1c7", 20, INK, stroke=False, r=8), rect(255, 470, 190, 56, "Extreme caution", "#f8d08a", 20, INK, stroke=False, r=8),
            rect(450, 470, 190, 56, "Danger 103–124", "#ef8a5b", 20, INK, stroke=False, r=8), rect(645, 470, 190, 56, "Extreme 125+", "#c9384a", 20, "#fff", stroke=False, r=8)]
    return out
W18 = {"w": 900, "h": 560, "parts": hi_tab((3, 2), 1)}
T18 = {"w": 900, "h": 560, "parts": hi_tab((1, 3), 1)}
FL18 = {"w": 900, "h": 500, "parts": [wire((80, 420), (840, 420), color=MUTED, w=4), lab(460, 470, "time after heavy rain →", 26, MUTED),
    rect(80, 120, 120, 60, "flash", RED, 26, "#fff", stroke=False, r=8), lab(220, 150, "hours", 26, RED, "left"),
    rect(80, 220, 560, 60, "river", BLUE, 26, "#fff", stroke=False, r=8), lab(660, 250, "days", 26, BLUE, "left"),
    rect(80, 320, 200, 60, "urban", "#8a8598", 26, "#fff", stroke=False, r=8), lab(300, 350, "pavement can't soak it up", 24, MUTED, "left")]}

video(id="mtx-18", slug="heat-drought-and-floods", level="R", title="Heat Index, Drought and Floods: Too Hot, Too Wet",
  topic="the heat index and its danger levels, heat waves and drought (the Dust Bowl), atmospheric rivers, and flash, river and urban flooding (the Great Flood of 1993)",
  tags=["heat index", "heat wave", "drought", "Dust Bowl", "atmospheric river", "flash flood", "river flooding", "urban flooding"],
  lines=[("hook", "Some of the deadliest weather comes without thunder or wind. Heat waves, droughts, and floods can sneak up quietly."),
         ("q", "On a summer afternoon, it's ninety four degrees Fahrenheit, with fifty five percent relative humidity. How hot does it feel, and how dangerous is it?"),
         ("strat1", "Here is our strategy. On a heat index chart, find where the temperature row meets the humidity column. Then match it to a danger level."),
         ("k1", "Now, key concept one. Your body cools off by sweating. Humid air slows that, so you feel hotter. The heat index measures that."),
         ("k2", "Now, key concept two. A heat wave is a stretch of unusually hot days. A drought is a long stretch with too little rain."),
         ("k3", "Now, key concept three. Flash floods rise within hours. River floods build over days. Urban floods happen where pavement can't soak up rain."),
         ("s1", "Now, step one. Find the ninety four degree row on the chart."),
         ("s2", "Now, step two. Slide across to fifty five percent humidity. The chart reads about one hundred six degrees."),
         ("s3", "Now, step three. One hundred six is in the danger range, from one hundred three to one hundred twenty four. Heat exhaustion is likely."),
         ("s4", "Now, drought and heat feed each other. Dry soil can't cool the air, so heat builds. The nineteen thirties Dust Bowl is an example."),
         ("s5", "Too wet is the opposite problem. An atmospheric river is a long, narrow band of water vapor in the sky. It can rain for days."),
         ("s6", "In the Great Flood of nineteen ninety three, heavy rain kept the Mississippi and Missouri rivers flooded for months."),
         ("m1", "A common mistake: reading the heat index as the air temperature. It's how hot it feels in shade. Full sun can feel even hotter."),
         ("m2", "Another one: thinking a flash flood needs rain right where you are. Heavy rain upstream can send a flash flood down a dry stream bed."),
         ("try", "Now, your turn. It's ninety degrees Fahrenheit with sixty percent humidity. What's the heat index, and which danger level is it?"),
         ("pause", PAUSE),
         ("ans1", "On the chart, ninety degrees and sixty percent humidity meet at about one hundred degrees."),
         ("ans2", "One hundred is in the extreme caution range, from ninety to one hundred three."),
         ("recap", "To recap: humidity makes heat feel hotter, drought and heat feed each other, atmospheric rivers bring floods, and flash floods rise within hours."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[it("hook", "Heat, drought and floods: deadly and quiet", "bullet"),
               it("q", "94 °F with 55% humidity: how hot does it feel? How dangerous?", "bullet")]),
          dict(from_="strat1", section="STRATEGY", items=[it("strat1", "Row meets column on the heat index chart · then match a danger level", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", head="Too hot, too dry, too wet", diagram=FL18, items=[it("k1", "Humid air slows sweating → heat index ('feels like')", "bullet"),
               it("k2", "Heat wave: unusually hot days · drought: too little rain for a long time", "bullet"), it("k3", "Floods: flash (hours) · river (days) · urban (pavement)", "bullet")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Heat index (°F), NWS formula", diagram=W18, items=[it("s1", "Find the 94 °F row", hi=["row4"]),
               it("s2", "Across to 55% → about 106 °F", hi=["row4"]), it("s3", "106 is in 103–124 → Danger", "answer")]),
          dict(from_="s4", section="WORKED SOLUTION", items=[it("s4", "Dry soil can't cool the air → heat builds (1930s Dust Bowl)", "bullet"),
               it("s5", "Atmospheric river: a long, narrow band of water vapor → days of rain", "bullet"),
               it("s6", "Great Flood of 1993: Mississippi and Missouri rivers flooded for months", "bullet")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Heat index = air temperature → it's how hot it feels, in the shade", "warn"),
               it("m2", "✗ Flash floods need rain where you are → upstream rain counts", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=T18, items=[it("try", "90 °F with 60% humidity: heat index and level?", "bullet"),
               it("ans1", "Row 90 °F, column 60% → about 100 °F", hi=["row2"]), it("ans2", "Extreme caution", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Humidity → feels hotter · drought feeds heat · atmospheric rivers flood · flash floods rise in hours", "good")])])

# ================= GROUP B: data-reading skills (mtx-19..28) =================
import random
# ---------- thermodynamics (Bolton es, pseudo-adiabatic lapse) ----------
KAP, RD, CPD, LV, EPS = 0.2857, 287.04, 1005.7, 2.501e6, 0.622
def es(T): return 6.112 * math.exp(17.67 * T / (T + 243.5))
def wsat(T, p): return EPS * es(T) / (p - es(T))
def td_of(w, p):
    e = w * p / (EPS + w); a = math.log(e / 6.112); return 243.5 * a / (17.67 - a)
def dry_T(T0, p0, p): return (T0 + 273.15) * (p / p0) ** KAP - 273.15
def lcl(T, Td, p0=1000.0):
    w, p = wsat(Td, p0), p0
    while dry_T(T, p0, p) > td_of(w, p): p -= .25
    return p, dry_T(T, p0, p)
def moist_path(T, p, pend, dp=.5):
    out = [(p, T)]
    while p > pend:
        Tk, ws = T + 273.15, wsat(T, p)
        T -= (RD * Tk + LV * ws) / (p * (CPD + LV ** 2 * ws * EPS / (RD * Tk ** 2))) * dp; p -= dp; out.append((p, T))
    return out
def parcel(T, Td, ptop, p0=1000.0):
    pl, Tl = lcl(T, Td, p0)
    dry = [(p, dry_T(T, p0, p)) for p in frange(p0, pl, -5)] + [(pl, Tl)]
    return pl, Tl, dry + moist_path(Tl, pl, ptop)[1:]
def frange(a, b, s):
    out, x = [], a
    while (x > b if s < 0 else x < b): out.append(x); x += s
    return out
def interp_env(env, p):
    """Environment temperature at p, linear in ln p."""
    for (p1, t1), (p2, t2) in zip(env, env[1:]):
        if p1 >= p >= p2: f = math.log(p1 / p) / math.log(p1 / p2); return t1 + f * (t2 - t1)
    raise ValueError(p)
def at_p(path, p): return min(path, key=lambda q: abs(q[0] - p))[1]

class Thermo:
    """Pixel transform for a Stüve (x = T, y linear in p^κ) or a Skew-T (y = ln p, isotherms tilted 45°)."""
    def __init__(s, kind, x0, y0, w, h, Tmin, Tmax, ptop):
        s.kind, s.x0, s.y0, s.w, s.h, s.Tmin, s.Tmax, s.ptop = kind, x0, y0, w, h, Tmin, Tmax, ptop
    def fy(s, p):
        f = (1000 ** KAP - p ** KAP) / (1000 ** KAP - s.ptop ** KAP) if s.kind == "stuve" else math.log(1000 / p) / math.log(1000 / s.ptop)
        return s.y0 + s.h - f * s.h
    def xy(s, T, p):
        y = s.fy(p); x = s.x0 + (T - s.Tmin) / (s.Tmax - s.Tmin) * s.w
        if s.kind == "skewt": x += (s.y0 + s.h - y)
        return (round(x, 1), round(y, 1))
    def inside(s, pt): return s.x0 - .5 <= pt[0] <= s.x0 + s.w + .5 and s.y0 - .5 <= pt[1] <= s.y0 + s.h + .5
    def line(s, pts_tp, color, w=3, dash=None, **kw):
        """Clip a (T, p) polyline to the frame; one curve part per visible run."""
        out, run = [], []
        for T, p in pts_tp:
            q = s.xy(T, p)
            if s.inside(q): run.append(q)
            elif run:
                if len(run) > 1: out.append(curve(*run, color=color, w=w, dash=dash, **kw))
                run = []
        if len(run) > 1: out.append(curve(*run, color=color, w=w, dash=dash, **kw))
        return out
    def grid(s, show_lines=("iso", "dry", "moist", "mix"), labels=True):
        P = [1000, 900, 800, 700, 600, 500, 400, 300, 200] if s.kind == "skewt" else [1000, 900, 800, 700, 600, 500, 400]
        P = [p for p in P if p >= s.ptop]
        out = [rect(s.x0, s.y0, s.w, s.h, None, "#ffffff", stroke=MUTED)]
        for p in P:
            out.append(wire((s.x0, s.fy(p)), (s.x0 + s.w, s.fy(p)), color="#c9c3d8", w=2))
            if labels: out.append(lab(s.x0 - 12, s.fy(p), str(p), 20, MUTED, "right"))
        lo, hi = (-120, 50) if s.kind == "skewt" else (s.Tmin, s.Tmax)
        for T in range(int(lo) // 10 * 10, int(hi) + 1, 10):
            out += s.line([(T, p) for p in frange(1000, s.ptop - 1, -10)] + [(T, s.ptop)], "#8a8598" if s.kind == "skewt" else "#d6d0e4", 3 if s.kind == "skewt" else 2)
            x, y = s.xy(T, 1000)
            if labels and s.x0 <= x <= s.x0 + s.w: out.append(lab(x, s.y0 + s.h + 22, str(T), 20, MUTED))
        pp = frange(1000, s.ptop - 1, -10)
        if "dry" in show_lines:
            for th in range(250, 400, 10): out += s.line([(dry_T(th - 273.15, 1000, p), p) for p in pp], ORNG, 2)
        if "moist" in show_lines:
            for T0 in range(-10, 41, 5 if s.kind == "skewt" else 10): out += s.line([(t, p) for p, t in moist_path(T0, 1000, s.ptop, 5)], GOOD, 2, [10, 8])
        if "mix" in show_lines:
            for w in (2, 4, 8, 12, 16, 20):
                out += s.line([(td_of(w / 1000, p), p) for p in frange(1000, 599, -10)], ACC, 2, [3, 7])
        if labels: out.append(lab(s.x0 + s.w / 2, s.y0 + s.h + 52, "temperature (°C) · pressure (hPa)", 20, MUTED))
        return out

# ---------- mtx-19  read a Stüve diagram ----------
ENV19 = [(1000, 26), (900, 17), (850, 13), (800, 9), (700, 1), (600, -8), (500, -18), (400, -31)]
PL19, TL19, PAR19 = parcel(26, 14, 400)
PL19T, TL19T, _ = parcel(20, 16, 400)
check(round(PL19, -1), 840.0); check(round(PL19T, -1), 940.0)
P500 = at_p(PAR19, 500); check(round(P500), -12); check(P500 > interp_env(ENV19, 500), True)
TH19 = Thermo("stuve", 90, 20, 760, 600, -40, 40, 400)
W19 = lambda w_: [(td_of(w_, p), p) for p in frange(1000, 599, -5)]
def stuve19(stage):
    t = TH19; out = t.grid(labels=True)
    out += t.line([(T, p) for p, T in ENV19], RED, 6)
    dry = [(dry_T(26, 1000, p), p) for p in frange(1000, PL19 - 1, -5)]
    out += t.line(dry, INK, 7, show=stage[0]); out += t.line(W19(wsat(14, 1000))[: int((1000 - PL19) / 5) + 1], BLUE, 7, show=stage[1])
    out += [circ(*t.xy(TL19, PL19), 14, GOLD, stroke=INK, lw=4, show=stage[2]), lab(t.xy(TL19, PL19)[0] + 30, t.xy(TL19, PL19)[1] - 30, f"cloud base ≈ {round(PL19, -1):.0f} hPa", 24, INK, "left", show=stage[2])]
    out += t.line([(T, p) for p, T in PAR19 if p <= PL19], INK, 7, [14, 8], show=stage[3])
    out += [circ(*t.xy(P500, 500), 12, INK, stroke=False, show=stage[4]), lab(t.xy(P500, 500)[0] + 24, t.xy(P500, 500)[1] - 26, f"parcel {P500:.0f} °C", 24, INK, "left", show=stage[4]),
            lab(t.xy(-18, 500)[0] - 20, t.xy(-18, 500)[1] + 34, "air −18 °C", 24, RED, "right", show=stage[4])]
    return out
KEY19 = {"w": 900, "h": 700, "parts": TH19.grid() + [
    rect(560, 40, 290, 170, None, "#ffffffee", stroke=MUTED), wire((580, 75), (640, 75), color=ORNG, w=4), lab(655, 75, "dry adiabat", 22, INK, "left"),
    wire((580, 115), (640, 115), color=GOOD, w=4, dash=[10, 8]), lab(655, 115, "moist adiabat", 22, INK, "left"),
    wire((580, 155), (640, 155), color=ACC, w=4, dash=[3, 7]), lab(655, 155, "mixing ratio", 22, INK, "left"), lab(705, 190, "isotherms ⟂ · isobars —", 20, MUTED)]}
W19S = {"w": 900, "h": 700, "parts": stuve19((0, 1, 2, 3, 4))}
def stuve19t():
    t = TH19; out = t.grid()
    out += t.line([(dry_T(20, 1000, p), p) for p in frange(1000, PL19T - 1, -5)], INK, 7, show=1) + t.line(W19(wsat(16, 1000))[: int((1000 - PL19T) / 5) + 1], BLUE, 7, show=1)
    out += [circ(*t.xy(20, 1000), 12, INK, stroke=False), lab(t.xy(20, 1000)[0] + 18, t.xy(20, 1000)[1] - 26, "T 20", 22, INK, "left"),
            circ(*t.xy(16, 1000), 12, BLUE, stroke=False), lab(t.xy(16, 1000)[0] - 18, t.xy(16, 1000)[1] - 26, "Td 16", 22, BLUE, "right"),
            circ(*t.xy(TL19T, PL19T), 14, GOLD, stroke=INK, lw=4, show=2), lab(t.xy(TL19T, PL19T)[0] + 30, t.xy(TL19T, PL19T)[1] - 30, f"≈ {round(PL19T, -1):.0f} hPa", 24, INK, "left", show=2)]
    return out
TRY19 = {"w": 900, "h": 700, "parts": stuve19t()}

def words_hpa(p):
    n = int(round(p, -1)); h, r = divmod(n, 100)
    ones = ["", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine"]
    tens = {0: "", 10: "ten", 20: "twenty", 30: "thirty", 40: "forty", 50: "fifty", 60: "sixty", 70: "seventy", 80: "eighty", 90: "ninety"}
    return f"{ones[h]} hundred" + (f" {tens[r]}" if r else "")
check(words_hpa(PL19), "eight hundred forty"); check(words_hpa(PL19T), "nine hundred forty")

video(id="mtx-19", slug="read-a-stuve-diagram", level="R", title="Read a Stüve Diagram: Lift a Parcel, Find the Cloud",
  topic="reading a Stüve diagram (isotherms, isobars, dry and moist adiabats, mixing-ratio lines), lifting a parcel to find the cloud base, and judging stability",
  tags=["Stuve diagram", "thermodynamic diagram", "dry adiabat", "moist adiabat", "mixing ratio", "cloud base", "atmospheric stability", "sounding"],
  lines=[("hook", "Now, meteorologists draw the whole sky on one chart. It looks like a tangle of lines, but every line tells you something."),
         ("q", "Now, here's the problem. At the ground, the temperature is twenty six degrees Celsius, and the dew point is fourteen."),
         ("q2", "Lift that air. At what pressure does a cloud form? And once it's a cloud, does it keep rising?"),
         ("strat1", "Now, here is our strategy. Learn the four kinds of lines. Then lift the air along the right lines until two paths meet."),
         ("k1", "Now, key concept one. On a Stüve diagram, pressure runs up the side and drops as you go higher. Temperature runs across the bottom."),
         ("k2", "Now, key concept two. Dry adiabats show how clear air cools as it rises. Moist adiabats show how cloudy air cools, more slowly."),
         ("k3", "Now, key concept three. Mixing ratio lines show how much water vapor the air holds. Rising air keeps its mixing ratio until a cloud forms."),
         ("s1", "Now, step one. Start at the temperature, twenty six degrees, and follow the dry adiabat upward."),
         ("s2", "Now, step two. Start at the dew point, fourteen degrees, and follow the mixing ratio line upward."),
         ("s3", f"Now, step three. The two paths meet near {words_hpa(PL19)} hectopascals. There, the air saturates. That's the cloud base."),
         ("s4", "Now, step four. Above the cloud base, the parcel follows a moist adiabat, cooling more slowly."),
         ("s5", "At five hundred hectopascals, the parcel is about minus twelve degrees. The air around it is minus eighteen. The warmer parcel keeps rising."),
         ("s6", "Air that keeps rising on its own is unstable. Expect tall clouds, and maybe thunderstorms."),
         ("m1", "A common mistake: following the dry adiabat up from the dew point. The dew point always follows the mixing ratio line."),
         ("m2", "Another one: using the dry adiabat inside the cloud. Once the air is saturated, switch to the moist adiabat."),
         ("try", "Now, your turn. The temperature is twenty degrees, and the dew point is sixteen. At about what pressure is the cloud base?"),
         ("pause", PAUSE),
         ("ans1", "Follow the dry adiabat up from twenty, and the mixing ratio line up from sixteen. They meet quickly."),
         ("ans2", f"So the cloud base is near {words_hpa(PL19T)} hectopascals, much lower, because the air is so humid."),
         ("recap", "Now, to recap: temperature follows the dry adiabat, dew point follows the mixing ratio line, they meet at cloud base, then go moist."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[it("hook", "One chart, the whole sky", "bullet"),
               it("q", "Ground: temperature 26 °C · dew point 14 °C", "note"), it("q2", "Where does a cloud form? Does it keep rising?", "bullet")]),
          dict(from_="strat1", section="STRATEGY", items=[it("strat1", "Learn the lines · lift the air until two paths meet", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", head="The lines on a Stüve diagram", diagram=KEY19, items=[it("k1", "Pressure up the side (lower = higher up) · temperature across", "bullet"),
               it("k2", "Dry adiabat: clear air · moist adiabat: cloudy air, cools slower", "bullet"), it("k3", "Mixing ratio: water vapor, kept until saturation", "bullet")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Lift the parcel", diagram=W19S, items=[it("s1", "Temperature 26 → up the dry adiabat"),
               it("s2", "Dew point 14 → up the mixing ratio line"), it("s3", f"They meet ≈ {round(PL19, -1):.0f} hPa: cloud base", "good"),
               it("s4", "Above it: moist adiabat"), it("s5", f"500 hPa: parcel {P500:.0f} °C vs air −18 °C → warmer → unstable", "answer")]),
          dict(from_="s6", section="WORKED SOLUTION", items=[it("s6", "Unstable: tall clouds, maybe thunderstorms", "good")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Dry adiabat from the dew point → dew point follows the mixing ratio line", "warn"),
               it("m2", "✗ Dry adiabat inside the cloud → switch to the moist adiabat", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=TRY19, items=[it("try", "T 20 °C, Td 16 °C: cloud base?", "bullet"),
               it("ans1", "Dry adiabat from 20 · mixing ratio from 16"), it("ans2", f"≈ {round(PL19T, -1):.0f} hPa", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "T → dry adiabat · Td → mixing ratio · meet = cloud base · then moist adiabat", "good")])])

# ---------- mtx-20  LCL, cap and CAPE on a Skew-T ----------
ENV20 = [(1000, 32), (950, 27), (900, 22.5), (850, 18.5), (825, 20), (800, 19), (750, 15), (700, 10), (600, 0), (500, -9), (400, -21), (300, -37), (250, -46), (200, -54), (150, -56), (140, -56)]
PL20, TL20, PAR20 = parcel(32, 22, 150)
diff20 = [(p, T - interp_env(ENV20, p)) for p, T in PAR20 if p <= PL20]
LFC20 = next(p for (p, d), (p2, d2) in zip(diff20, diff20[1:]) if p < 800 and d < 0 <= d2)
EL20 = next(p for (p, d), (p2, d2) in zip(diff20, diff20[1:]) if p < LFC20 and d > 0 >= d2)
CAPE20 = sum(RD * (T - interp_env(ENV20, p)) * math.log(p / p2) for (p, T), (p2, _) in zip(PAR20, PAR20[1:]) if LFC20 >= p >= EL20)
check(round(PL20, -1), 870.0); check(round(LFC20, -1), 740.0); check(3000 < CAPE20 < 3500, True)   # LCL 865, LFC 743, EL 182 hPa, CAPE ≈ 3,300 J/kg
TH20 = Thermo("skewt", 70, 20, 780, 620, -20, 40, 150)
def skew20(stage, extra=()):
    t = TH20; out = t.grid(show_lines=("iso", "dry", "moist"))
    env = [(T, p) for p, T in ENV20]
    cape_pts = [t.xy(T, p) for p, T in PAR20 if LFC20 >= p >= EL20] + [t.xy(interp_env(ENV20, p), p) for p in frange(EL20, LFC20 + 1, 5)]
    cin_pts = [t.xy(T, p) for p, T in PAR20 if PL20 >= p >= LFC20] + [t.xy(interp_env(ENV20, p), p) for p in frange(LFC20, PL20 + 1, 5)]
    out += [poly(cape_pts, "rgba(217,56,74,.28)", show=stage[3]), poly(cin_pts, "rgba(59,111,216,.30)", show=stage[2])]
    out += t.line(env, RED, 6) + t.line([(td, p) for p, td in [(1000, 22), (900, 16), (850, 13), (800, 3), (700, -6), (500, -30), (300, -55)]], GOOD, 5)
    out += t.line([(T, p) for p, T in PAR20], INK, 6, [14, 8], show=stage[0])
    out += [circ(*t.xy(TL20, PL20), 13, GOLD, stroke=INK, lw=4, show=stage[0]), lab(t.xy(TL20, PL20)[0] - 26, t.xy(TL20, PL20)[1] + 6, "LCL", 26, INK, "right", show=stage[0]),
            lab(t.xy(20, 825)[0] + 26, t.xy(20, 825)[1], "cap", 28, BLUE, "left", show=stage[1]),
            circ(*t.xy(at_p(PAR20, LFC20), LFC20), 11, INK, stroke=False, show=stage[2]), lab(t.xy(at_p(PAR20, LFC20), LFC20)[0] + 24, t.xy(at_p(PAR20, LFC20), LFC20)[1] - 14, "LFC", 26, INK, "left", show=stage[2]),
            lab(t.xy(at_p(PAR20, 400), 400)[0] + 10, t.xy(at_p(PAR20, 400), 400)[1] + 60, "CAPE", 34, RED, "left", show=stage[3]),
            circ(*t.xy(at_p(PAR20, EL20), EL20), 11, INK, stroke=False, show=stage[3]), lab(t.xy(at_p(PAR20, EL20), EL20)[0] + 24, t.xy(at_p(PAR20, EL20), EL20)[1], "EL", 26, INK, "left", show=stage[3])]
    return out + list(extra)
KEY20 = {"w": 900, "h": 720, "parts": TH20.grid(show_lines=("iso", "dry", "moist")) + TH20.line([(0, p) for p in frange(1000, 149, -10)] + [(0, 150)], ACC, 8, show=0) + [lab(TH20.xy(0, 700)[0] + 18, TH20.xy(0, 700)[1], "0 °C isotherm", 26, ACC, "left", show=0), lab(300, 80, "isotherms tilt → skewed", 26, ACC, show=0)]}
W20 = {"w": 900, "h": 720, "parts": skew20((0, 1, 2, 4))}
TRY20 = {"w": 900, "h": 720, "parts": skew20((None, None, None, None))[:0] + TH20.grid(show_lines=("iso", "dry", "moist")) +
         [poly([TH20.xy(T, p) for p, T in PAR20 if LFC20 >= p >= EL20] + [TH20.xy(interp_env(ENV20, p), p) for p in frange(EL20, LFC20 + 1, 5)], "rgba(107,63,196,.20)", show=1),
          poly([TH20.xy(T, p) for p, T in PAR20 if PL20 >= p >= LFC20] + [TH20.xy(interp_env(ENV20, p), p) for p in frange(LFC20, PL20 + 1, 5)], "rgba(107,63,196,.20)", show=1)] +
         TH20.line([(T, p) for p, T in ENV20], RED, 6) + TH20.line([(T, p) for p, T in PAR20], INK, 6, [14, 8]) +
         [lab(TH20.xy(at_p(PAR20, 790), 790)[0] - 60, TH20.xy(at_p(PAR20, 790), 790)[1], "A", 40, ACC, "right"), lab(TH20.xy(at_p(PAR20, 400), 400)[0] + 10, TH20.xy(at_p(PAR20, 400), 400)[1] + 60, "B", 40, ACC, "left")]}
CAPE_W = "more than three thousand"

video(id="mtx-20", slug="lcl-and-cape-on-a-skew-t", level="S", title="LCL, Cap and CAPE on a Skew-T Diagram",
  topic="reading a Skew-T sounding: the lifting condensation level (LCL), the cap and convective inhibition, the level of free convection, CAPE and the equilibrium level",
  tags=["Skew-T", "CAPE", "LCL", "lifting condensation level", "convective inhibition", "cap", "level of free convection", "sounding"],
  lines=[("hook", "Now, why do some hot, humid days explode with storms while others stay quiet? The answer hides on a Skew T diagram."),
         ("q", "Now, here's a morning sounding. At the ground, it's thirty two degrees Celsius, with a dew point of twenty two."),
         ("q2", "Find the lifting condensation level and the cap. Then measure the CAPE. Could storms be strong?"),
         ("strat1", "Here is our strategy. Lift a parcel and draw its path. Then compare it with the air around it, layer by layer."),
         ("k1", "Now, key concept one. On a Skew T, the temperature lines tilt up to the right. That's why it's called skewed."),
         ("k2", "Now, key concept two. The lifting condensation level, or L C L, is where a rising parcel first saturates. It marks the cloud base."),
         ("k3", "Now, key concept three. CAPE is the energy a parcel gains while it's warmer than the air around it. It's the area between the lines."),
         ("s1", f"Now, step one. Lift the temperature along the dry adiabat, and the dew point along the mixing ratio. They meet near {words_hpa(PL20)} hectopascals."),
         ("s2", "Now, step two. Above that, follow the moist adiabat. Just above it, the air warms with height. That warm layer is the cap."),
         ("s3", "Below the cap, the parcel is colder than the air around it. That's inhibition. Something has to push the air through."),
         ("s4", "Now, step three. Above the cap, the parcel turns warmer. That's the level of free convection. From here, it rises on its own."),
         ("s5", f"Now, step four. Shade between the parcel and the air, up to where they cross. That's the CAPE: {CAPE_W} joules per kilogram."),
         ("s6", "That's a lot of energy. If a front or a dryline breaks the cap, storms can explode upward."),
         ("m1", "A common mistake: shading the area below the cap as CAPE. There, the parcel is colder. That area is inhibition."),
         ("m2", "Another one: thinking a large CAPE value always means storms. A strong cap can hold everything down all day."),
         ("try", "Now, your turn. In area A, the parcel is colder than the air. In area B, it's warmer. Which area is the CAPE?"),
         ("pause", PAUSE),
         ("ans1", "Now, CAPE is where the parcel is warmer than the air around it, so it gains energy and speeds up."),
         ("ans2", "That's area B. Area A is the inhibition."),
         ("recap", "Now, to recap: the L C L is the cloud base, the cap holds storms back, and CAPE is the warm area above it."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[it("hook", "Hot and humid: explosive storms, or nothing?", "bullet"),
               it("q", "Ground: 32 °C · dew point 22 °C", "note"), it("q2", "Find the LCL, the cap and the CAPE", "bullet")]),
          dict(from_="strat1", section="STRATEGY", items=[it("strat1", "Lift a parcel · compare it with the air, layer by layer", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", head="A Skew-T diagram", diagram=KEY20, items=[it("k1", "Isotherms tilt up to the right: skewed", "bullet"),
               it("k2", "LCL: where a lifted parcel saturates = cloud base", "bullet"), it("k3", "CAPE: area where the parcel is warmer than the air", "bullet")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Lift the parcel", diagram=W20, items=[it("s1", f"LCL ≈ {round(PL20, -1):.0f} hPa"),
               it("s2", "Above it: moist adiabat · the air warms with height: the cap"), it("s3", "Below the cap the parcel is colder: inhibition"),
               it("s4", f"Level of free convection ≈ {round(LFC20, -1):.0f} hPa"), it("s5", f"CAPE ≈ {round(CAPE20, -2):,.0f} J/kg", "answer")]),
          dict(from_="s6", section="WORKED SOLUTION", items=[it("s6", "Lots of energy: break the cap → storms explode upward", "good")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Area below the cap is CAPE → that's inhibition", "warn"),
               it("m2", "✗ Big CAPE always means storms → a strong cap can stop them", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=TRY20, items=[it("try", "A: parcel colder · B: parcel warmer · which is CAPE?", "bullet"),
               it("ans1", "CAPE: parcel warmer → gains energy"), it("ans2", "Area B (A is inhibition)", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "LCL = cloud base · cap holds storms back · LFC · CAPE = warm area above", "good")])])

# ---------- mtx-21  read a hodograph ----------
def uv(frm, spd):
    a = math.radians(frm); return (-spd * math.sin(a), -spd * math.cos(a))
HC, HS = (420, 380), 5.5   # centre, px per knot
def hp(frm, spd): u, v = uv(frm, spd); return (HC[0] + u * HS, HC[1] - v * HS)
W21 = [(135, 10, "sfc"), (180, 20, "1 km"), (225, 35, "3 km"), (270, 50, "6 km")]
def hodo(winds, shows, line_show=None, rings=(10, 20, 30, 40, 50, 60)):
    out = [*[circ(HC[0], HC[1], r * HS, None, stroke="#d6d0e4", lw=2) for r in rings],
           wire((HC[0] - 65 * HS, HC[1]), (HC[0] + 65 * HS, HC[1]), color="#c9c3d8", w=2), wire((HC[0], HC[1] - 65 * HS), (HC[0], HC[1] + 65 * HS), color="#c9c3d8", w=2),
           *[lab(HC[0] + r * HS + 4, HC[1] + 18, f"{r}", 18, MUTED, "left") for r in rings[1::2]], lab(HC[0] + 64 * HS, HC[1] - 22, "kt", 18, MUTED, "right"),
           lab(HC[0], HC[1] - 63 * HS - 14, "N", 22, MUTED), lab(HC[0] + 63 * HS + 14, HC[1], "E", 22, MUTED)]
    pts = [hp(f, s) for f, s, _ in winds]
    out += [curve(*pts, color=ACC, w=7, grow=True, show=line_show)] if line_show is not None else []
    for (f, s, name), q, sh in zip(winds, pts, shows):
        out += [arrow(HC, q, MUTED, show=sh), circ(*q, 12, ACC, stroke=False, show=sh), lab(q[0] + 18, q[1] - 22, name, 22, INK, "left", show=sh)]
    return out
check([tuple(round(x) for x in uv(f, s)) for f, s, _ in W21], [(-7, 7), (0, 20), (25, 25), (50, 0)])
KEY21 = {"w": 900, "h": 760, "parts": hodo([(270, 30, "")], [0]) + [lab(HC[0] + 15 * HS, HC[1] - 60, "30 kt toward the east", 24, ACC, show=0)]}
WS21 = {"w": 900, "h": 760, "parts": hodo(W21, [0, 1, 1, 1], line_show=2) + [lab(700, 640, "curves clockwise ↻", 26, GOOD, show=3)]}
T21 = [(270, 10, "sfc"), (270, 20, "1 km"), (270, 30, "3 km"), (270, 40, "6 km")]
TRY21 = {"w": 900, "h": 760, "parts": hodo([], [])}

video(id="mtx-21", slug="read-a-hodograph", level="R", title="Read a Hodograph: Speed Shear vs Direction Shear",
  topic="plotting and reading a hodograph: wind points by height, speed shear vs directional shear, straight vs curved hodographs and supercells",
  tags=["hodograph", "wind shear", "speed shear", "directional shear", "veering winds", "supercell", "wind profile", "severe weather forecasting"],
  lines=[("hook", "Now, wind that changes with height can turn an ordinary storm into a spinning supercell. A hodograph shows that change in one picture."),
         ("q", "Now, here are four winds. At the surface, from the southeast at ten knots. At one kilometer, from the south at twenty."),
         ("q2", "At three kilometers, from the southwest at thirty five. At six kilometers, from the west at fifty. Plot them and read the shear."),
         ("strat1", "Here is our strategy. Plot each wind as a point. Connect the points in order of height, and read the shape."),
         ("k1", "Now, key concept one. Each point is one wind. Its distance from the center is the speed. It sits toward where the wind is blowing."),
         ("k2", "Now, key concept two. Speed shear means the wind gets faster with height. That makes the line longer."),
         ("k3", "Now, key concept three. Directional shear means the wind turns with height. That makes the line curve."),
         ("s1", "Now, step one. The surface wind blows from the southeast, so plot its point ten knots toward the northwest."),
         ("s2", "Now, step two. Plot the others the same way: south at twenty, southwest at thirty five, and west at fifty."),
         ("s3", "Now, step three. Connect the points in order. The line keeps getting longer, so there's speed shear."),
         ("s4", "And it bends clockwise as it goes up, so there's directional shear too. The wind turns, or veers, with height."),
         ("s5", "A long, curved hodograph like this favors supercells, with rotating updrafts."),
         ("m1", "A common mistake: plotting the point toward where the wind comes from. Plot it toward where the wind is going."),
         ("m2", "Another one: thinking a straight line means no shear. A long, straight line still has strong speed shear."),
         ("try", "Now, your turn. At every height, the wind blows from the west, at ten, twenty, thirty, and forty knots. What kind of shear is it?"),
         ("pause", PAUSE),
         ("ans1", "All the points lie on one straight line, getting longer. The direction never changes."),
         ("ans2", "So it's speed shear only, with no directional shear."),
         ("recap", "Now, to recap: each point is a wind, a longer line means speed shear, a curved line means directional shear, and long curves favor supercells."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[it("hook", "How wind changes with height, in one picture", "bullet"),
               it("q", "sfc: SE 10 kt · 1 km: S 20 kt", "note"), it("q2", "3 km: SW 35 kt · 6 km: W 50 kt → plot and read the shear", "note")]),
          dict(from_="strat1", section="STRATEGY", items=[it("strat1", "Plot each wind · connect by height · read the shape", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", head="Reading a hodograph", diagram=KEY21, items=[it("k1", "Point = wind · distance = speed · placed toward where it blows", "bullet"),
               it("k2", "Speed shear: faster with height → longer line", "bullet"), it("k3", "Directional shear: turns with height → curved line", "bullet")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Plot and connect", diagram=WS21, items=[it("s1", "From SE at 10 → point 10 kt toward NW"),
               it("s2", "S 20 · SW 35 · W 50"), it("s3", "Line keeps lengthening → speed shear"), it("s4", "Bends clockwise (veers) → directional shear", "good")]),
          dict(from_="s5", section="WORKED SOLUTION", items=[it("s5", "Long + curved → favors supercells", "answer")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Plotting toward where the wind comes from → toward where it goes", "warn"),
               it("m2", "✗ Straight line = no shear → it can still be strong speed shear", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=TRY21, items=[it("try", "All from the west: 10, 20, 30, 40 kt · what shear?", "bullet"),
               it("ans1", "One straight line, getting longer"), it("ans2", "Speed shear only", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Point = wind · longer = speed shear · curved = directional shear · long + curved → supercells", "good")])])
TRY21["parts"] += [p for k, (f, s_, n) in enumerate(T21) for p in [circ(*hp(f, s_), 12, ACC, stroke=False), *([lab(hp(f, s_)[0], hp(f, s_)[1] - 30, n, 22, INK)] if k in (0, 3) else [])]] + [curve(*[hp(f, s_) for f, s_, _ in T21], color=ACC, w=7, show=1)]

# ---------- radar grids ----------
def cells(x0, y0, nx, ny, cs, val, cmap, **kw):
    out = []
    for j in range(ny):
        for i in range(nx):
            c = cmap(val(i + .5, j + .5))
            if c: out.append(rect(x0 + i * cs, y0 + j * cs, cs + .6, cs + .6, None, c, stroke=False, r=.01, **kw))
    return out
VCOL = [(-50, "#0b7a1f"), (-35, "#22a83a"), (-20, "#6fd17a"), (-6, "#b9e6bf"), (6, "#d9d6df"), (20, "#f3b2b2"), (35, "#e86a6a"), (50, "#c92a2a"), (999, "#8a0f0f")]
def vcolor(v):
    if v is None: return None
    return next(c for lim, c in VCOL if v < lim)
def vortex(i, j, cx, cy, sense=1, R=2.6, vmax=58, mean=4):
    dx, dy = i - cx, cy - j                  # east, north (cells)
    if (dx / 9) ** 2 + (dy / 7) ** 2 > 1: return None
    r = math.hypot(dx, dy) or 1e-6
    vt = vmax * (r / R if r < R else (R / r) ** .8)
    return mean + sense * vt * dx / r          # northward (radial, away from a radar to the south) component
def vel_panel(x0, y0, sense, **kw):
    return cells(x0, y0, 22, 16, 30, lambda i, j: vortex(i, j, 11, 8, sense), vcolor, **kw)
def legend_v(x, y):
    return [rect(x + k * 44, y, 44, 26, None, c, stroke=False, r=.01) for k, (_, c) in enumerate(VCOL)] + [lab(x, y + 46, "toward radar", 20, GOOD, "left"), lab(x + 9 * 44, y + 46, "away", 20, RED, "right")]
def radar_mark(x, y): return [circ(x, y, 14, INK, stroke=False), lab(x, y + 34, "radar", 22, INK), arrow((x, y - 20), (x, y - 110), MUTED), lab(x + 14, y - 80, "looking out", 20, MUTED, "left")]
V22 = {"w": 900, "h": 760, "parts": vel_panel(120, 20, 1) + legend_v(252, 520) + radar_mark(450, 700) +
       [ell(450, 275, 105, 70, INK, 5, show=0), arrow((390, 340), (390, 210), GOOD, show=2), arrow((510, 210), (510, 340), RED, show=2), ell(450, 275, 140, 100, ACC, 4, show=2)]}
for p in V22["parts"]:
    if p.get("k") == "arrow" and p["a"] == [390, 340]: p.update(a=[390, 210], b=[390, 340])   # left side: air comes toward the radar (south)
    if p.get("k") == "arrow" and p["a"] == [510, 210]: p.update(a=[510, 340], b=[510, 210])   # right side: air goes away (north)
check(vortex(9, 8, 11, 8) < 0 < vortex(13, 8, 11, 8), True)   # cyclonic: inbound (green) west, outbound (red) east
TRY22 = {"w": 900, "h": 760, "parts": vel_panel(120, 20, -1) + legend_v(252, 520) + radar_mark(450, 700)}
check(vortex(9, 8, 11, 8, -1) > 0 > vortex(13, 8, 11, 8, -1), True)
KEY22 = {"w": 900, "h": 600, "parts": legend_v(252, 60) + radar_mark(450, 540) + [
    arrow((450, 420), (450, 220), RED, show=0), lab(470, 300, "away: red", 24, RED, "left", show=0), arrow((300, 220), (300, 420), GOOD, show=0), lab(280, 300, "toward: green", 24, GOOD, "right", show=0),
    arrow((600, 200), (760, 200), MUTED, show=1), lab(680, 160, "across the beam: gray", 22, MUTED, show=1)]}

video(id="mtx-22", slug="doppler-velocity-couplet", level="R", title="Doppler Velocity: Find the Rotation Couplet",
  topic="reading Doppler radar base velocity: inbound and outbound colors, velocity couplets, which way a couplet spins, tornado vortex signatures and storm-relative velocity",
  tags=["Doppler radar", "radar velocity", "velocity couplet", "inbound outbound", "tornado vortex signature", "storm relative velocity", "mesocyclone", "rotation"],
  lines=[("hook", "Now, Doppler radar can't see wind directly. It only measures whether things move toward it or away. That's enough to find a tornado."),
         ("q", "Now, on this velocity image, the radar is to the south. A patch of bright green sits right next to a patch of bright red."),
         ("q2", "What does that mean, and which way is the air spinning?"),
         ("strat1", "Here is our strategy. Decode the colors. Then imagine standing at the radar, looking out at the storm."),
         ("k1", "Now, key concept one. Green means inbound, moving toward the radar. Red means outbound, moving away. Brighter colors mean faster."),
         ("k2", "Now, key concept two. Radar only sees the part of the wind along its beam. Wind blowing across the beam shows up gray."),
         ("k3", "Now, key concept three. Storm relative velocity subtracts the storm's own motion, so the spin stands out more clearly."),
         ("s1", "Now, step one. Strong inbound right next to strong outbound is called a velocity couplet. It means rotation."),
         ("s2", "Now, step two. Look out from the radar. Green is on the left, and red is on the right."),
         ("s3", "On the left, air comes toward you. On the right, it moves away. That's counterclockwise, the way most tornadic storms spin."),
         ("s4", "Now, step three. When a couplet is very strong and very tight, forecasters call it a tornado vortex signature."),
         ("m1", "A common mistake: thinking red means danger and green means calm. On a velocity image, colors show direction, not danger."),
         ("m2", "Another one: forgetting where the radar is. Left and right only make sense when you look out from the radar."),
         ("try", "Now, your turn. Looking out from the radar, this couplet has red on the left and green on the right. Which way is it spinning?"),
         ("pause", PAUSE),
         ("ans1", "On the left, air moves away. On the right, air comes toward you."),
         ("ans2", "So it's spinning clockwise."),
         ("recap", "Now, to recap: green is inbound, red is outbound, and a tight couplet means rotation. Green left and red right, looking out, means counterclockwise."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[it("hook", "Radar sees only toward or away, and that's enough", "bullet"),
               it("q", "Radar to the south · bright green right next to bright red", "note"), it("q2", "What does it mean? Which way does the air spin?", "bullet")]),
          dict(from_="strat1", section="STRATEGY", items=[it("strat1", "Decode the colors · look out from the radar", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", head="Reading velocity colors", diagram=KEY22, items=[it("k1", "Green: toward the radar · red: away · brighter = faster", "bullet"),
               it("k2", "Only motion along the beam · across the beam looks gray", "bullet"), it("k3", "Storm-relative velocity removes the storm's motion", "bullet")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Find the couplet", diagram=V22, items=[it("s1", "Strong in + strong out side by side: couplet = rotation"),
               it("s2", "Looking out: green left, red right"), it("s3", "Left comes toward you, right goes away → counterclockwise", "answer"),
               it("s4", "Very strong and tight: tornado vortex signature (TVS)", "good")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Red = danger, green = calm → colors show direction", "warn"),
               it("m2", "✗ Forgetting where the radar is → look out from it", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=TRY22, items=[it("try", "Looking out: red left, green right · which way?", "bullet"),
               it("ans1", "Left goes away · right comes toward you"), it("ans2", "Clockwise", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Green in · red out · tight couplet = rotation · green left, red right = counterclockwise", "good")])])

# ---------- mtx-23  hook, bow, debris ball ----------
ZCOL = [(18, None), (25, "#7dd17f"), (35, "#2a9a3d"), (45, "#f2d232"), (50, "#f29a32"), (58, "#d9384a"), (999, "#a42fbf")]
def zcolor(z): return None if z is None else next(c for lim, c in ZCOL if z < lim)
def blob(i, j, cx, cy, rx, ry, peak): d = ((i - cx) / rx) ** 2 + ((j - cy) / ry) ** 2; return peak * (1 - d) if d < 1 else 0
def hook_z(i, j, ball=False):
    z = max(blob(i, j, 11, 7, 7, 5, 62), blob(i, j, 15, 6, 4, 3, 50))
    for t in range(0, 9):
        a = math.radians(200 + t * 18); cx, cy = 9 + 3.6 * math.cos(a), 11 + 3.6 * math.sin(a) * -1
        z = max(z, blob(i, j, cx, cy, 1.5, 1.5, 44 - t * .6))
    if ball: z = max(z, blob(i, j, 9 + 3.6 * math.cos(math.radians(344)), 11 - 3.6 * math.sin(math.radians(344)), 1.3, 1.3, 60))
    return z or None
BALL = (9 + 3.6 * math.cos(math.radians(344)), 11 - 3.6 * math.sin(math.radians(344)))
def bow_z(i, j):
    z = 0
    for t in range(-8, 9):
        cx, cy = 10 + t * .9, 8 - 4.5 * math.cos(t / 8 * 1.4)
        z = max(z, blob(i, j, cx + 1.2, cy - .2, 1.3, 1.6, 60 - abs(t) * 1.5), blob(i, j, cx - .6, cy + .6, 2.4, 2.2, 38))
    return z or None
def cc_val(i, j):
    z = hook_z(i, j, True)
    if z is None: return None
    return .6 if math.hypot(i - BALL[0], j - BALL[1]) < 1.4 else .98
CCOL = [(.8, "#3b6fd8"), (.9, "#f2d232"), (.96, "#e8a0c8"), (9, "#f6d8e8")]
def ccolor(v): return None if v is None else next(c for lim, c in CCOL if v < lim)
CS = 17
def panel(x, y, title, fn, cmap, show=None):
    return [rect(x, y, 20 * CS, 16 * CS, None, "#1d1a2b", stroke=False, r=6, show=show)] + cells(x, y, 20, 16, CS, fn, cmap, show=show) + [lab(x + 10 * CS, y - 24, title, 26, ACC, show=show)]
R23 = {"w": 1500, "h": 380, "parts": panel(40, 50, "A", lambda i, j: hook_z(i, j), zcolor, 0) + panel(520, 50, "B", bow_z, zcolor, 1) + panel(1000, 50, "C", lambda i, j: hook_z(i, j, True), zcolor, 2) +
       [ell(40 + 9 * CS, 50 + 11 * CS, 4.6 * CS, 4.4 * CS, "#ffffff", 5, show=0), lab(40 + 10 * CS, 360, "hook echo", 24, INK, show=0),
        arrow((520 + 10 * CS, 50 + 13 * CS), (520 + 10 * CS, 50 + 5 * CS), "#ffffff", show=1), lab(520 + 10 * CS, 360, "bow echo", 24, INK, show=1),
        ell(1000 + BALL[0] * CS, 50 + BALL[1] * CS, 1.9 * CS, 1.9 * CS, "#ffffff", 5, show=2), lab(1000 + 10 * CS, 360, "debris ball", 24, INK, show=2)]}
CC23 = {"w": 900, "h": 420, "parts": panel(40, 50, "reflectivity", lambda i, j: hook_z(i, j, True), zcolor) + panel(500, 50, "correlation coefficient", cc_val, ccolor) +
        [ell(500 + BALL[0] * CS, 50 + BALL[1] * CS, 1.9 * CS, 1.9 * CS, "#ffffff", 5, show=0), lab(670, 380, "rain ≈ 0.98 · debris ≈ 0.6", 22, INK, show=0)]}
check(cc_val(*BALL) < .8 < cc_val(13, 6), True)
KEY23 = {"w": 900, "h": 420, "parts": [rect(60 + k * 110, 80, 110, 50, None, c, stroke=False, r=.01) for k, (_, c) in enumerate(ZCOL[1:])] +
         [lab(60 + k * 110 + 55, 160, s, 20, MUTED) for k, s in enumerate(["18", "25", "35", "45", "50", "58+"])] + [lab(390, 40, "reflectivity (dBZ): light rain → hail", 24, INK),
         *panel(160, 210, "", lambda i, j: hook_z(i, j), zcolor, 1)[:0]]}
KEY23["parts"] += [p for p in panel(250, 200, "", lambda i, j: hook_z(i, j), zcolor, 1) if p["k"] != "label"]
for p in KEY23["parts"]:
    if p["k"] == "rect" and p.get("show") == 1: p["at"] = [p["at"][0], p["at"][1]]
KEY23 = {"w": 900, "h": 500, "parts": KEY23["parts"]}
TRY23 = {"w": 700, "h": 360, "parts": panel(180, 40, "", bow_z, zcolor)}

video(id="mtx-23", slug="hook-bow-debris-ball", level="R", title="Hook Echo, Bow Echo, Debris Ball: Read the Radar",
  topic="reading radar reflectivity shapes (hook echo, bow echo, debris ball) and using correlation coefficient to confirm a tornado on the ground",
  tags=["hook echo", "bow echo", "debris ball", "correlation coefficient", "radar reflectivity", "tornado debris signature", "supercell", "straight-line winds"],
  lines=[("hook", "Now, radar images can look like random blobs of color. But some shapes are warning signs that forecasters spot in seconds."),
         ("q", "Now, three radar images. A has a hook. B is a line bent like a bow. C has a round blob at a hook's tip."),
         ("q2", "Which danger does each one warn about? And which one shows a tornado already on the ground?"),
         ("strat1", "Here is our strategy. Match each shape to the storm that makes it. Then check one more radar product for debris."),
         ("k1", "Now, key concept one. Reflectivity shows how much of the radar beam bounces back. Heavy rain and hail look red and purple."),
         ("k2", "Now, key concept two. A hook echo forms when rain wraps around a supercell's rotating updraft."),
         ("k3", "Now, key concept three. Correlation coefficient measures how alike the targets are. Raindrops score near one. Mixed debris scores much lower."),
         ("s1", "Now, step one. Image A, the hook echo, marks a rotating supercell. Tornadoes often form near the hook."),
         ("s2", "Now, step two. Image B, the bow echo. Air rushing in from behind pushes the middle forward. It warns of damaging straight line winds."),
         ("s3", "Now, step three. Image C. The round blob at the hook's tip is a debris ball: leaves, wood, and dirt lifted by a tornado."),
         ("s4", "Check the correlation coefficient there. It drops far below one, because debris comes in every shape. So a tornado is on the ground."),
         ("m1", "A common mistake: thinking a hook proves a tornado. A hook means rotation. Debris, or a spotter, confirms the tornado."),
         ("m2", "Another one: reading low correlation coefficient as heavy rain. Heavy rain still scores high. Low values mean mixed shapes, like debris."),
         ("try", "Now, your turn. A line of storms bulges forward in the middle, like a bow. What is the main danger?"),
         ("pause", PAUSE),
         ("ans1", "Air rushing down from behind pushes the middle of the line forward."),
         ("ans2", "So the main danger is damaging straight line winds."),
         ("recap", "Now, to recap: a hook means rotation, a bow means straight line winds, and a debris ball with low correlation coefficient means a tornado."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[it("hook", "Shapes on radar that are warning signs", "bullet"),
               it("q", "A: a hook · B: a bow · C: a round blob at a hook's tip", "note"), it("q2", "What danger? Which shows a tornado on the ground?", "bullet")]),
          dict(from_="strat1", section="STRATEGY", items=[it("strat1", "Match shape → storm · then check for debris", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", head="Two radar products", diagram=KEY23, items=[it("k1", "Reflectivity: heavy rain and hail look red and purple", "bullet"),
               it("k2", "Hook echo: rain wrapped around a rotating updraft", "bullet"), it("k3", "Correlation coefficient: rain ≈ 1 · mixed debris much lower", "bullet")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Read each image", wide=True, diagram=R23, items=[it("s1", "A: hook echo → rotating supercell"),
               it("s2", "B: bow echo → damaging straight-line winds"), it("s3", "C: debris ball at the hook's tip")]),
          dict(from_="s4", section="WORKED SOLUTION", head="Confirm with correlation coefficient", wide=True, diagram=CC23, items=[it("s4", "CC drops far below 1 → debris → tornado on the ground", "answer")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ A hook proves a tornado → it shows rotation", "warn"),
               it("m2", "✗ Low CC = heavy rain → rain scores high; debris scores low", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=TRY23, items=[it("try", "A line bulging forward like a bow: main danger?", "bullet"),
               it("ans1", "Air from behind pushes the middle forward"), it("ans2", "Damaging straight-line winds", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Hook = rotation · bow = straight-line winds · debris ball + low CC = tornado down", "good")])])

# ---------- mtx-24  visible, infrared, water vapor ----------
STORMS24 = [(6, 9, 3.2, -62), (12, 7, 4.2, -72), (17, 10, 3.0, -58)]
def top_T(i, j):
    t = 22.0
    for cx, cy, r, tmin in STORMS24:
        d = math.hypot((i - cx) / 1.3, j - cy) / r
        if d < 1: t = min(t, tmin + (22 - tmin) * d ** 3)
    if math.hypot(i - 12.4, j - 6.6) < .9: t = -82
    return t
def ircolor(t):
    if t > 0: return "#4a4a52"
    if t > -30: return "#9a9aa6"
    if t > -45: return "#d8d8e0"
    if t > -55: return "#7fb2e5"
    if t > -65: return "#3b6fd8"
    if t > -75: return "#d9384a"
    return "#111111"
def wv(i, j):
    m = .55 + .35 * math.exp(-((j - 8) / 5) ** 2)
    for cx, cy, r, _ in STORMS24:
        if math.hypot(i - cx, j - cy) < r: m = .95
    if abs(j - (14 - .6 * i)) < 1.2 and i < 10: m = .15
    return m
def wvcolor(m):
    g = int(40 + 200 * m); return f"#{g:02x}{g:02x}{min(255, g + 16):02x}"
check(top_T(12.4, 6.6) < top_T(12, 8.5) < -55, True)
SAT24 = {"w": 1500, "h": 380, "parts": [*panel(40, 50, "visible (3 AM)", lambda i, j: 0, lambda v: "#0c0c10", 0), lab(40 + 10 * CS, 50 + 8 * CS, "dark: no sunlight", 24, "#8a8598", show=0),
         *panel(520, 50, "enhanced infrared", top_T, ircolor, 1), ell(520 + 12.4 * CS, 50 + 6.6 * CS, 1.6 * CS, 1.6 * CS, "#ffffff", 5, show=2),
         lab(520 + 10 * CS, 360, "coldest = tallest", 24, INK, show=1), *panel(1000, 50, "water vapor", wv, wvcolor, 3), lab(1000 + 10 * CS, 360, "dark = dry air aloft", 24, INK, show=3)]}
KEY24 = {"w": 900, "h": 420, "parts": [*[rect(80 + k * 110, 120, 110, 50, None, c, stroke=False, r=.01) for k, c in enumerate(["#4a4a52", "#9a9aa6", "#d8d8e0", "#7fb2e5", "#3b6fd8", "#d9384a", "#111111"])],
         *[lab(80 + k * 110 + 55, 200, s, 20, MUTED) for k, s in enumerate(["warm", "", "−30", "−45", "−55", "−65", "−75 °C"])], lab(465, 70, "infrared: colder tops are higher", 26, INK, show=1),
         lab(465, 290, "visible: reflected sunlight · daytime only", 24, MUTED, show=0), lab(465, 340, "water vapor: moisture high in the sky", 24, MUTED, show=2)]}
TRY24 = {"w": 700, "h": 360, "parts": panel(180, 40, "water vapor", wv, wvcolor) + [ell(180 + 5 * CS, 40 + 11 * CS, 5.5 * CS, 2.2 * CS, RED, 5, show=1)]}

video(id="mtx-24", slug="visible-infrared-water-vapor", level="R", title="Visible, Infrared or Water Vapor Satellite?",
  topic="what visible, infrared and water vapor satellite images show, which works at night, overshooting tops, and dry slots",
  tags=["weather satellite", "visible satellite", "infrared satellite", "water vapor imagery", "overshooting top", "GOES", "cloud top temperature", "dry slot"],
  lines=[("hook", "Now, weather satellites watch storms all day and all night. But each kind of image shows something different."),
         ("q", "Now, it's three in the morning, and storms are firing over the Plains. Which satellite image shows them: visible, infrared, or water vapor?"),
         ("q2", "And how can you spot the strongest storm?"),
         ("strat1", "Here is our strategy. Ask what each image measures. Then ask which one works in the dark."),
         ("k1", "Now, key concept one. Visible images show sunlight bouncing off clouds. Thick clouds look bright. At night, visible images go dark."),
         ("k2", "Now, key concept two. Infrared images measure temperature. Cold cloud tops are high, so they mark the tallest storms. It works day and night."),
         ("k3", "Now, key concept three. Water vapor images show moisture high in the sky. Dark areas are dry air, and bright areas are moist."),
         ("s1", "Now, step one. At three in the morning, there's no sunlight, so the visible image is dark."),
         ("s2", "Now, step two. The infrared image still works. The coldest cloud tops, shown in the brightest colors, are the tallest storms."),
         ("s3", "Now, step three. A small spot even colder than the anvil around it is an overshooting top. A very strong updraft punched through."),
         ("s4", "The water vapor image works at night too. It shows a dry band wrapping in, but not the storm tops as sharply."),
         ("s5", "So the answer is infrared. In daytime, the visible image adds detail, like the texture of a hurricane's eye."),
         ("m1", "A common mistake: thinking bright colors on infrared mean warm. On infrared, the bright colors show cold, high cloud tops."),
         ("m2", "Another one: reading water vapor as rain. It shows moisture high in the air, not rain at the ground."),
         ("try", "Now, your turn. On a water vapor image, a long dark band curls into a storm. What does the dark band show?"),
         ("pause", PAUSE),
         ("ans1", "Dark on a water vapor image means little moisture high in the sky."),
         ("ans2", "So the band is dry air, wrapping into the storm."),
         ("recap", "Now, to recap: visible needs sunlight, infrared shows cold, high tops day and night, and water vapor shows moist and dry air aloft."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[it("hook", "Three kinds of satellite image", "bullet"),
               it("q", "3 AM, storms over the Plains: visible, infrared or water vapor?", "note"), it("q2", "How do you spot the strongest storm?", "bullet")]),
          dict(from_="strat1", section="STRATEGY", items=[it("strat1", "What does each measure? Which works in the dark?", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", head="Three channels", diagram=KEY24, items=[it("k1", "Visible: reflected sunlight · dark at night", "bullet"),
               it("k2", "Infrared: temperature · cold tops = tall storms · day and night", "bullet"), it("k3", "Water vapor: moisture aloft · dark = dry", "bullet")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Same storms, three images", wide=True, diagram=SAT24, items=[it("s1", "Visible at 3 AM: dark"),
               it("s2", "Infrared: coldest tops = tallest storms"), it("s3", "Colder spot inside the anvil: overshooting top"), it("s4", "Water vapor: shows a dry band, not sharp tops")]),
          dict(from_="s5", section="WORKED SOLUTION", items=[it("s5", "Infrared", "answer"), it("s5", "Daytime visible adds texture, like a hurricane's eye", "note")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Bright infrared = warm → it means cold, high tops", "warn"),
               it("m2", "✗ Water vapor = rain → it shows moisture aloft", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=TRY24, items=[it("try", "Long dark band curling into a storm: what is it?", "bullet"),
               it("ans1", "Dark = little moisture aloft"), it("ans2", "Dry air wrapping in", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Visible: sunlight · infrared: cold tops, day and night · water vapor: moisture aloft", "good")])])

# ---------- mtx-25  where will storms fire? ----------
def along(pts, step):
    """Points every `step` px along a polyline, with the unit direction there."""
    out, carry = [], step / 2
    for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
        L = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / L, (y2 - y1) / L; d = carry
        while d < L: out.append((x1 + ux * d, y1 + uy * d, ux, uy)); d += step
        carry = d - L
    return out
def cold_front(pts, side=1, **kw):
    out = [curve(*pts, color=BLUE, w=6, **kw)]
    for x, y, ux, uy in along(pts, 70):
        nx, ny = -uy * side, ux * side
        out.append(poly([(x - ux * 16, y - uy * 16), (x + ux * 16, y + uy * 16), (x + nx * 24, y + ny * 24)], BLUE, **kw))
    return out
def warm_front(pts, side=1, **kw):
    out = [curve(*pts, color=RED, w=6, **kw)]
    for x, y, ux, uy in along(pts, 70):
        nx, ny = -uy * side, ux * side
        out.append(poly([(x + ux * 16 * math.cos(a) + nx * 16 * math.sin(a), y + uy * 16 * math.cos(a) + ny * 16 * math.sin(a)) for a in [k * math.pi / 8 for k in range(9)]], RED, **kw))
    return out
def dryline(pts, **kw): return [curve(*pts, color="#a0702a", w=6, dash=[4, 10], **kw)] + [circ(x - uy * 10, y + ux * 10, 7, None, stroke="#a0702a", lw=4, **kw) for x, y, ux, uy in along(pts, 60)]
L25 = (420, 230)
MAP25 = {"w": 900, "h": 700, "parts": [rect(0, 0, 900, 700, None, "#f3f6ee", stroke=False),
    *[ell(L25[0] + 30, L25[1] + 30, 120 + 90 * k, 80 + 70 * k, "#c9c3d8", 3) for k in range(4)],
    *cold_front([L25, (300, 400), (200, 560), (140, 690)], side=-1), *warm_front([L25, (600, 270), (860, 300)], side=-1),
    *dryline([(400, 300), (395, 480), (380, 690)]), lab(330, 640, "dryline", 22, "#a0702a", "right"),
    *[p for name, x, y, sh in [("A", 120, 420, 0), ("C", 640, 140, 1), ("D", 300, 560, 2), ("B", 490, 400, 3)] for p in
      [circ(x, y, 26, "#ffffff", stroke=INK, lw=4), lab(x, y, name, 28, INK), ell(x, y, 40, 40, GOOD if name == "B" else BAD, 5, show=sh)]],
    lab(640, 520, "warm sector", 26, ORNG), lab(640, 555, "warm, humid", 22, MUTED), circ(L25[0], L25[1] - 62, 34, "#ffffff", stroke=False), lab(L25[0], L25[1] - 62, "L", 60, RED)]}
TRY25 = {"w": 900, "h": 600, "parts": [rect(0, 0, 900, 600, None, "#f3f6ee", stroke=False),
    *[curve((60, 80 + 70 * k), (450, 60 + (70 if k < 3 else 30) * k + (0 if k < 3 else 140)), (840, 80 + 70 * k), color="#8a8598", w=3) for k in range(5)],
    *[p for name, x, y in [("X", 200, 470), ("Y", 450, 140), ("Z", 700, 470)] for p in [circ(x, y, 26, "#ffffff", stroke=INK, lw=4), lab(x, y, name, 28, INK)]]]}
def gap25(x): return 22 + 48 * min(1, abs(x - 450) / 300)
TRY25 = {"w": 900, "h": 600, "parts": [rect(0, 0, 900, 600, None, "#f3f6ee", stroke=False)] +
         [curve(*[(x, 290 + (k - 3.5) * gap25(x)) for x in range(40, 861, 20)], color="#8a8598", w=3) for k in range(8)] +
         [p for name, x, y in [("X", 130, 290 + .5 * 70 - 35), ("Y", 450, 290), ("Z", 770, 290)] for p in [circ(x, y, 24, "#ffffff", stroke=INK, lw=4), lab(x, y, name, 26, INK)]] +
         [lab(450, 570, "gray lines: isobars", 22, MUTED)]}

video(id="mtx-25", slug="where-will-storms-fire", level="R", title="Where Will Storms Fire? Read the Surface Map",
  topic="reading a surface map to find where severe storms will form: low pressure, warm and cold fronts, the warm sector, the dryline, and tight isobars",
  tags=["surface map", "weather fronts", "cold front", "warm front", "dryline", "warm sector", "isobars", "severe weather forecasting"],
  lines=[("hook", "Now, storm chasers study a surface map every morning. A few lines on that map tell them where storms will fire."),
         ("q", "Now, this map shows a low, a warm front, a cold front, and a dryline. Four towns are marked A, B, C, and D."),
         ("q2", "Which town is most likely to see severe storms this afternoon?"),
         ("strat1", "Here is our strategy. Find the warm, humid air. Then find something that lifts it."),
         ("k1", "Now, key concept one. Fronts and drylines are boundaries between air masses. They lift warm air, and that starts storms."),
         ("k2", "Now, key concept two. The warm sector, between the warm front and the cold front, holds the warm, humid air that feeds storms."),
         ("k3", "Now, key concept three. Isobars are lines of equal pressure. Where they're packed tightly, the wind is strongest."),
         ("s1", "Now, step one. Town A is behind the cold front, in cooler, drier air. Storms are unlikely."),
         ("s2", "Now, step two. Town C is north of the warm front. Cool air near the ground keeps it stable."),
         ("s3", "Now, step three. Town D is west of the dryline, in hot, dry air. There's not enough moisture to build storms."),
         ("s4", "Now, step four. Town B is in the warm sector, just east of the dryline. It has warm, humid air, plus lift."),
         ("s5", "So town B is the most likely place for severe storms."),
         ("m1", "A common mistake: picking the town closest to the low. The low isn't the trigger. Look for warm, humid air with lift."),
         ("m2", "Another one: forgetting the dryline. On the Plains, it's one of the most common places for storms to fire."),
         ("try", "Now, your turn. Towns X, Y, and Z share one air mass. The isobars are packed tightest at Y. Where is the wind strongest?"),
         ("pause", PAUSE),
         ("ans1", "Now, tightly packed isobars mean the pressure changes quickly over a short distance."),
         ("ans2", "So the wind is strongest at Y."),
         ("recap", "Now, to recap: find the warm sector, find a boundary that lifts the air, and remember that tight isobars mean strong wind."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[it("hook", "A few lines tell chasers where storms will fire", "bullet"),
               it("q", "A low · warm front · cold front · dryline · towns A, B, C, D", "note"), it("q2", "Where are severe storms most likely?", "bullet")]),
          dict(from_="strat1", section="STRATEGY", items=[it("strat1", "Find warm, humid air · then find lift", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", items=[it("k1", "Fronts and drylines: boundaries that lift warm air", "bullet"),
               it("k2", "Warm sector: between the fronts · warm and humid", "bullet"), it("k3", "Isobars: equal pressure · packed tight = strong wind", "bullet")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Check each town", diagram=MAP25, items=[it("s1", "A: behind the cold front · cool, dry ✗"),
               it("s2", "C: north of the warm front · stable ✗"), it("s3", "D: west of the dryline · too dry ✗"), it("s4", "B: warm sector, east of the dryline · humid + lift ✓"),
               it("s5", "Town B", "answer")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Closest to the low → look for humid air + lift", "warn"),
               it("m2", "✗ Forgetting the dryline → a top trigger on the Plains", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=TRY25, items=[it("try", "Isobars tightest at Y · where is the wind strongest?", "bullet"),
               it("ans1", "Tight isobars: pressure changes fast"), it("ans2", "At Y", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Warm sector · a lifting boundary · tight isobars = strong wind", "good")])])

# ---------- mtx-26  who measured that? ----------
def card(x, y, title, icon, show=None):
    return [rect(x, y, 380, 250, None, "#ffffff", stroke=MUTED, show=show), *icon(x + 190, y + 110, show), lab(x + 190, y + 220, title, 28, ACC, show=show)]
def i_balloon(x, y, sh): return [circ(x, y - 50, 40, "#f6f5fb", stroke=INK, lw=4, show=sh), wire((x, y - 10), (x, y + 50), color=INK, w=3, show=sh), rect(x - 16, y + 50, 32, 26, None, ORNG, stroke=False, r=4, show=sh)]
def i_buoy(x, y, sh): return [wire((x - 120, y + 50), (x + 120, y + 50), color=BLUE, w=6, show=sh), poly([(x - 40, y + 50), (x + 40, y + 50), (x + 26, y + 10), (x - 26, y + 10)], ORNG, show=sh), wire((x, y + 10), (x, y - 60), color=INK, w=5, show=sh)]
def i_plane(x, y, sh): return [poly([(x - 110, y), (x + 100, y - 8), (x + 120, y), (x + 100, y + 8)], INK, show=sh), poly([(x - 10, y), (x + 30, y), (x - 40, y - 70), (x - 60, y - 70)], INK, show=sh),
                               poly([(x - 10, y), (x + 30, y), (x - 40, y + 70), (x - 60, y + 70)], INK, show=sh), wire((x + 30, y + 30), (x + 30, y + 80), color=BLUE, w=3, dash=[6, 6], show=sh)]
def i_asos(x, y, sh): return [wire((x, y + 70), (x, y - 60), color=INK, w=6, show=sh), wire((x - 60, y - 50), (x + 60, y - 50), color=INK, w=4, show=sh),
                              *[circ(x + dx, y - 50, 12, None, stroke=INK, lw=4, show=sh) for dx in (-60, 60)], rect(x + 20, y, 60, 40, None, "#ffffff", stroke=INK, show=sh)]
CARDS26 = {"w": 820, "h": 560, "parts": card(10, 10, "radiosonde", i_balloon, 0) + card(420, 10, "buoy", i_buoy, 1) + card(10, 290, "aircraft · dropsonde", i_plane, 2) + card(420, 290, "ASOS", i_asos, 3)}
NET26 = {"w": 900, "h": 560, "parts": [rect(20, 20, 860, 520, None, "#f3f6ee", stroke=MUTED),
    *[p for x, y in [(160, 140), (700, 180), (420, 420)] for p in [circ(x, y, 18, ACC, stroke=False), lab(x, y - 34, "airport", 18, ACC)]],
    *[circ(80 + 75 * (k % 11), 60 + 80 * (k // 11) + (k % 2) * 20, 7, GOOD, stroke=False, show=1) for k in range(66)],
    lab(40, 520, "purple: ASOS at airports", 22, ACC, "left"), lab(860, 520, "green: mesonet stations", 22, GOOD, "right", show=1)]}

video(id="mtx-26", slug="who-measured-that", level="R", title="Who Measured That? Weather Observing Tools",
  topic="matching weather data to the instruments that collect it: radiosondes, ASOS, mesonets, buoys and aircraft (Hurricane Hunters and dropsondes)",
  tags=["radiosonde", "weather balloon", "ASOS", "mesonet", "weather buoy", "Hurricane Hunters", "dropsonde", "weather observations"],
  lines=[("hook", "Now, every weather map is built from millions of measurements. Who, or what, collects all that data?"),
         ("q", "Now, match four measurements to the tools that made them. First, winds measured all the way up to about twenty miles high."),
         ("q2", "Second, wave heights far out at sea. Third, the pressure inside a hurricane's eye. And fourth, one minute temperature readings at an airport."),
         ("strat1", "Here is our strategy. Ask where each measurement was taken: high in the air, at sea, inside a storm, or at the ground."),
         ("k1", "Now, key concept one. A radiosonde is a small instrument carried up by a weather balloon. It measures temperature, humidity, and wind as it climbs."),
         ("k2", "Now, key concept two. The Automated Surface Observing System, or A S O S, sits mostly at airports. Mesonets add many more stations in between."),
         ("k3", "Now, key concept three. Buoys measure the ocean and the air at sea. Aircraft, like the Hurricane Hunters, fly right into storms."),
         ("s1", "Now, step one. Winds up to twenty miles high. A balloon climbs that high and reports the whole way. That's a radiosonde."),
         ("s2", "Now, step two. Wave heights at sea come from a buoy, floating far from shore."),
         ("s3", "Now, step three. Pressure in a hurricane's eye. Hurricane Hunter aircraft drop instruments, called dropsondes, right through the storm."),
         ("s4", "Now, step four. One minute readings at an airport come from A S O S."),
         ("s5", "Radiosondes are launched twice a day, at the same times all around the world, so forecasters can compare them."),
         ("m1", "A common mistake: thinking satellites measure everything. They watch from far above. Balloons, buoys, and stations measure the air directly."),
         ("m2", "Another one: mixing up A S O S and mesonets. A S O S stations are mostly at airports. Mesonets fill in the gaps."),
         ("try", "Now, your turn. A forecaster wants temperatures every few miles across a state, to catch a narrow dryline. Which network fits best?"),
         ("pause", PAUSE),
         ("ans1", "Airports are too far apart to catch a narrow boundary."),
         ("ans2", "A mesonet, with its many closely spaced stations, is the right tool."),
         ("recap", "Now, to recap: radiosondes for the upper air, A S O S at airports, mesonets in between, buoys at sea, and aircraft inside storms."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[it("hook", "Who collects all that weather data?", "bullet"),
               it("q", "1 · winds up to ~20 miles high", "note"), it("q2", "2 · waves at sea · 3 · pressure in a hurricane's eye · 4 · 1-minute airport temps", "note")]),
          dict(from_="strat1", section="STRATEGY", items=[it("strat1", "Where was it measured? Air · sea · storm · ground", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", items=[it("k1", "Radiosonde: balloon-borne · temperature, humidity, wind on the way up", "bullet"),
               it("k2", "ASOS: mostly at airports · mesonets fill in between", "bullet"), it("k3", "Buoys at sea · aircraft (Hurricane Hunters) inside storms", "bullet")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Match each one", diagram=CARDS26, items=[it("s1", "Winds up to ~20 miles → radiosonde"),
               it("s2", "Waves at sea → buoy"), it("s3", "Pressure in the eye → aircraft dropsonde"), it("s4", "1-minute airport readings → ASOS"),
               it("s5", "Radiosondes: twice a day, same times worldwide", "good")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Satellites measure everything → direct measurements matter", "warn"),
               it("m2", "✗ ASOS = mesonet → ASOS at airports, mesonets fill gaps", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=NET26, items=[it("try", "Temperatures every few miles to catch a dryline: which network?", "bullet"),
               it("ans1", "Airports are too far apart"), it("ans2", "A mesonet", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Radiosondes aloft · ASOS at airports · mesonets between · buoys at sea · aircraft in storms", "good")])])

# ---------- mtx-27  model forecasts ----------
def tracks(seed, spread, n=14, x0=120, y0=560, steps=12):
    rnd = random.Random(seed); out = []
    for k in range(n):
        x, y, hdg, turn = x0, y0, math.radians(-60), rnd.gauss(0, spread)
        pts = [(x, y)]
        for s in range(steps):
            hdg += .06 + turn * s / steps; x += 38 * math.cos(hdg); y += 38 * math.sin(hdg); pts.append((round(x), round(y)))
        out.append(curve(*pts, color=ACC if k else INK, w=4 if k else 6))
    return out
SP27 = {"w": 1500, "h": 420, "parts": [rect(20, 20, 700, 380, None, "#eaf2fb", stroke=MUTED), lab(370, 50, "A", 34, INK), *[dict(p, pts=[[x - 40, y * .62 + 40] for x, y in p["pts"]]) for p in tracks(3, .03)],
    rect(780, 20, 700, 380, None, "#eaf2fb", stroke=MUTED, show=1), lab(1130, 50, "B", 34, INK, show=1), *[dict(p, pts=[[x + 720, y * .62 + 40] for x, y in p["pts"]], show=1) for p in tracks(3, .16)]]}
def cone(cx=(80, 600), heading=(1, -.55), n=6, step=120):
    pts = [(cx[0] + heading[0] * step * k + 8 * k * k, cx[1] + heading[1] * step * k - 6 * k * k) for k in range(n)]
    L, R = [], []
    for k, (x, y) in enumerate(pts):
        w = 10 + 26 * k
        L.append((x - w * .5, y - w)); R.append((x + w * .5, y + w))
    return pts, L, R
CP, CL, CR = cone()
CONE27 = {"w": 900, "h": 680, "parts": [rect(0, 0, 900, 680, None, "#eaf2fb", stroke=False), poly([(560, 0), (900, 0), (900, 680), (700, 680), (640, 420)], "#e3ddc8"),
    poly(CL + CR[::-1], "rgba(255,255,255,.75)"), curve(*CL, color=MUTED, w=3), curve(*CR, color=MUTED, w=3), curve(*CP, color=INK, w=4, dash=[10, 8]),
    *[circ(x, y, 12, RED, stroke=False) for x, y in CP], lab(CP[-1][0] - 10, CP[-1][1] - 40, "day 5", 22, INK),
    lab(220, 640, "the center's likely path", 24, INK, show=1), lab(700, 560, "wind, rain and surge reach outside", 22, BAD, show=1)]}
TRY27 = {"w": 900, "h": 680, "parts": [p for p in CONE27["parts"] if "show" not in p] + [circ(CP[3][0] + 120, CP[3][1] + 170, 18, "#ffffff", stroke=INK, lw=5), lab(CP[3][0] + 120, CP[3][1] + 215, "town", 24, INK)]}

video(id="mtx-27", slug="reading-model-forecasts", level="R", title="Reading Model Forecasts: Spaghetti Plots and the Cone",
  topic="computer model forecasts: single runs vs ensembles, spaghetti plots and spread, and what the hurricane forecast cone does and does not show",
  tags=["weather model", "ensemble forecast", "spaghetti plot", "hurricane cone", "cone of uncertainty", "forecast uncertainty", "hurricane track", "NHC"],
  lines=[("hook", "Now, every forecast starts with a computer model. But two models, or even two runs of one model, can disagree. How do you read that?"),
         ("q", "Now, here are two spaghetti plots for a storm's track. In plot A, the lines stay close together. In plot B, they spread far apart."),
         ("q2", "Which forecast is more confident? And what does the hurricane cone really show?"),
         ("strat1", "Here is our strategy. Learn what an ensemble is. Then read how far apart its lines spread."),
         ("k1", "Now, key concept one. A single model run gives one answer. But small errors in the starting data can grow into big forecast errors."),
         ("k2", "Now, key concept two. An ensemble runs a model many times, each with slightly different starting data. Each line is one possible future."),
         ("k3", "Now, key concept three. The hurricane cone shows where the storm's center will probably go. It's built from past forecast errors."),
         ("s1", "Now, step one. In plot A, the lines stay close. The members agree, so the forecast is more confident."),
         ("s2", "Now, step two. In plot B, the lines fan out. The members disagree, so the forecast is uncertain."),
         ("s3", "Now, step three. The cone. It grows wider with time, because forecasts get less certain further ahead."),
         ("s4", "The center stays inside the cone about two thirds of the time. And the cone shows only the center, not the size of the storm."),
         ("m1", "A common mistake: thinking you're safe outside the cone. Wind, rain, and surge can reach far beyond it."),
         ("m2", "Another one: trusting one model run, or one line in the spaghetti. Look at the whole group."),
         ("try", "Now, your turn. A town sits just outside the cone, about a hundred miles from the center line. Is it safe from the hurricane?"),
         ("pause", PAUSE),
         ("ans1", "The cone shows only the likely path of the center. The storm's wind and rain stretch far beyond it."),
         ("ans2", "So no, the town is not safe. It should still prepare."),
         ("recap", "Now, to recap: ensembles run a model many times, tight spaghetti means confidence, wide means doubt, and the cone shows only the center's likely path."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[it("hook", "Models can disagree: how do you read that?", "bullet"),
               it("q", "Plot A: lines close · plot B: lines spread far apart", "note"), it("q2", "Which is more confident? What does the cone show?", "bullet")]),
          dict(from_="strat1", section="STRATEGY", items=[it("strat1", "What is an ensemble? · read the spread", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", items=[it("k1", "One run: one answer · small starting errors grow", "bullet"),
               it("k2", "Ensemble: many runs, slightly different starts · each line = a possible future", "bullet"),
               it("k3", "Hurricane cone: the center's likely path, from past errors", "bullet")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Read the spaghetti", wide=True, diagram=SP27, items=[it("s1", "A: lines agree → more confident", "good"),
               it("s2", "B: lines fan out → uncertain")]),
          dict(from_="s3", section="WORKED SOLUTION", head="Read the cone", diagram=CONE27, items=[it("s3", "Wider with time: less certain further ahead"),
               it("s4", "Center inside ~⅔ of the time · shows the center only", "good")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Outside the cone = safe → impacts reach far beyond", "warn"),
               it("m2", "✗ Trusting one run or one line → read the whole group", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=TRY27, items=[it("try", "Town just outside the cone: safe?", "bullet"),
               it("ans1", "The cone is the center's path only"), it("ans2", "Not safe: prepare", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Ensembles · tight = confident · wide = doubt · cone = center's path only", "good")])])

# ---------- mtx-28  IDF curves and return periods ----------
IDF_K = {2: 1.3, 10: 2.0, 25: 2.4, 100: 3.0}           # intensity (in/h) at 1 hour
def idf(T, D): return IDF_K[T] * 1.25 ** .8 / (D + .25) ** .8   # i(D) = K/(D+0.25)^0.8, D in hours
check(round(idf(10, .5), 1), 3.0); check(round(idf(100, 1), 1), 3.0); check(round(idf(25, 1), 1), 2.4)
LX = lambda D: 100 + (math.log10(D * 60) - 1) / (math.log10(360) - 1) * 700      # 10 min .. 6 h
LY = lambda i: 600 - (math.log10(i) - math.log10(.3)) / (math.log10(10) - math.log10(.3)) * 560
def idf_chart(point=None, pshow=None, curve_hi=None):
    out = [rect(100, 40, 700, 560, None, "#ffffff", stroke=MUTED)]
    for D, t in [(1 / 6, "10 min"), (.5, "30 min"), (1, "1 h"), (2, "2 h"), (6, "6 h")]:
        out += [wire((LX(D), 40), (LX(D), 600), color="#e2ddec", w=2), lab(LX(D), 625, t, 20, MUTED)]
    for i in (.5, 1, 2, 3, 5, 10):
        out += [wire((100, LY(i)), (800, LY(i)), color="#e2ddec", w=2), lab(88, LY(i), f"{i:g}", 20, MUTED, "right")]
    cols = {2: "#9cc7ef", 10: BLUE, 25: ORNG, 100: RED}
    for T in IDF_K:
        pts = [(LX(D), LY(idf(T, D))) for D in [10 ** (math.log10(1 / 6) + k * (math.log10(36)) / 40) for k in range(41)]]
        out += [curve(*pts, color=cols[T], w=5)] + ([curve(*pts, color=cols[T], w=10, show=pshow)] if T == curve_hi else []) + [lab(808, pts[-1][1], f"{T}-yr", 22, cols[T], "left")]
    out += [lab(450, 660, "duration", 22, MUTED), lab(40, 320, "in/h", 22, MUTED)]
    if point: out += [circ(LX(point[0]), LY(point[1]), 16, GOLD, stroke=INK, lw=5, show=pshow)]
    return out
W28 = {"w": 900, "h": 680, "parts": idf_chart((.5, 3.0), 1, 10) + [wire((LX(.5), 600), (LX(.5), LY(3.0)), color=INK, w=3, dash=[8, 8], show=1), wire((100, LY(3.0)), (LX(.5), LY(3.0)), color=INK, w=3, dash=[8, 8], show=1)]}
KEY28 = {"w": 900, "h": 680, "parts": idf_chart()}
TRY28 = {"w": 900, "h": 680, "parts": idf_chart((1, 3.0), 1, 100)}

video(id="mtx-28", slug="100-year-storm-idf-curves", level="S", title="The 100-Year Storm: Read an IDF Curve",
  topic="reading intensity-duration-frequency (IDF) curves, turning rainfall into intensity, return periods and the yearly chance of a storm",
  tags=["IDF curve", "intensity duration frequency", "return period", "100-year storm", "rainfall intensity", "flood risk", "recurrence interval", "hydrology"],
  lines=[("hook", "Now, a town has a hundred year storm, and then another just three years later. Is that impossible? Not at all."),
         ("q", "Now, a storm drops one and a half inches of rain in thirty minutes. Use the I D F chart. What is its return period?"),
         ("q2", "And what's the chance of a storm that big in any one year?"),
         ("strat1", "Here is our strategy. Turn the rain into an intensity, in inches per hour. Then find where that point lands on the chart."),
         ("k1", "Now, key concept one. I D F stands for intensity, duration, and frequency. Each curve shows how hard it rains for one return period."),
         ("k2", "Now, key concept two. A short burst can rain harder than a long storm. So the curves slope down as the duration gets longer."),
         ("k3", "Now, key concept three. A ten year return period means a one in ten chance each year. A hundred year storm: one percent."),
         ("s1", "Now, step one. One and a half inches in half an hour is three inches per hour."),
         ("s2", "Now, step two. Find thirty minutes along the bottom, and three inches per hour up the side."),
         ("s3", "Now, step three. The point lands on the ten year curve. So it's a ten year storm."),
         ("s4", "Now, step four. A ten year storm has a one in ten chance, or ten percent, in any given year."),
         ("m1", "A common mistake: thinking a hundred year storm comes once a century. It's a one percent chance every year, even two years in a row."),
         ("m2", "Another one: reading total rain on the side axis. The chart uses intensity, in inches per hour."),
         ("try", "Now, your turn. Three inches of rain fall in one hour. What is the return period, and the chance in any year?"),
         ("pause", PAUSE),
         ("ans1", "Three inches in one hour is three inches per hour. At one hour, that point sits on the hundred year curve."),
         ("ans2", "So it's a hundred year storm, with a one percent chance in any year."),
         ("recap", "Now, to recap: turn rain into intensity, find the point on the chart, read its curve. Yearly chance is one over the return period."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[it("hook", "Two \"100-year\" storms three years apart?", "bullet"),
               it("q", "1.5 inches of rain in 30 minutes · return period?", "note"), it("q2", "Chance in any one year?", "bullet")]),
          dict(from_="strat1", section="STRATEGY", items=[it("strat1", "Rain → intensity (in/h) · find the point on the chart", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", head="An IDF chart (example city)", diagram=KEY28, items=[it("k1", "Intensity · duration · frequency: one curve per return period", "bullet"),
               it("k2", "Short bursts rain harder → curves slope down", "bullet"), it("k3", "T-year storm: 1-in-T chance each year · 100-yr = 1%", "bullet")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Read the chart", diagram=W28, items=[it("s1", "1.5 in ÷ 0.5 h = 3 in/h"),
               it("s2", "30 min across · 3 in/h up"), it("s3", "Lands on the 10-year curve"), it("s4", "10-year storm · 1 in 10 = 10% each year", "answer")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ 100-year = once a century → 1% every year", "warn"),
               it("m2", "✗ Total rain on the side axis → it's intensity, in/h", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=TRY28, items=[it("try", "3 inches in 1 hour: return period? yearly chance?", "bullet"),
               it("ans1", "3 in/h at 1 h → on the 100-year curve"), it("ans2", "100-year storm · 1% each year", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Rain → intensity · find the point · read the curve · chance = 1 ÷ return period", "good")])])


# ================= GROUP C: hard problems (mtx-29..38) =================
def bracket(x, y1, y2, text, color=ACC, side="left", **kw):
    return [wire((x, y1), (x, y2), color=color, w=5, **kw), wire((x - 12, y1), (x + 12, y1), color=color, w=5, **kw), wire((x - 12, y2), (x + 12, y2), color=color, w=5, **kw),
            lab(x + (-18 if side == "right" else 18), (y1 + y2) / 2, text, 26, color, side, **kw)]

# ---------- mtx-29  chinook round trip ----------
def chinook(T0, Td0, top=3.0):
    lcl_km = (T0 - Td0) * .125
    T_lcl = T0 - 10 * lcl_km
    T_top = T_lcl - 6 * (top - lcl_km)
    T_lee = T_top + 10 * top
    return lcl_km, T_lcl, T_top, T_lee
check(chinook(20, 12), (1.0, 10.0, -2.0, 28.0)); check(chinook(18, 10), (1.0, 8.0, -4.0, 26.0))
MX = lambda km_x: 60 + km_x * 26          # horizontal km → px (0..30)
MY = lambda km: 600 - km * 160            # height km → px
MOUNT = [(0, 0), (6, .2), (12, 1.6), (15, 3.0), (18, 1.6), (24, .2), (30, 0)]
def mountain29(T0, Td0, shows, try_=False):
    lk, tl, tt, tle = chinook(T0, Td0)
    out = [poly([(MX(x), MY(h)) for x, h in MOUNT] + [(MX(30), MY(-.15)), (MX(0), MY(-.15))], "#cdbf9e"),
           wire((MX(0), MY(lk)), (MX(30), MY(lk)), color="#c9c3d8", w=2, dash=[8, 8]), lab(MX(30) + 10, MY(lk), f"{lk:g} km", 20, MUTED, "left"),
           wire((MX(0), MY(3)), (MX(30), MY(3)), color="#c9c3d8", w=2, dash=[8, 8]), lab(MX(30) + 10, MY(3), "3 km", 20, MUTED, "left"),
           lab(MX(1), MY(0) + 40, "windward town", 22, INK), lab(MX(29), MY(0) + 40, "lee town", 22, INK),
           lab(MX(0.5), MY(0) - 70, f"{T0} °C · Td {Td0}", 24, INK, "left")]
    s1, s2, s3 = shows
    out += [arrow((MX(3), MY(.1)), (MX(10.5), MY(lk)), RED, show=s1), lab(MX(10.5) - 40, MY(lk) - 10, f"{tl:g} °C", 26, RED, "right", show=s1)]
    out += cloud(MX(12.5), MY(lk), MY(2.9), 130, fill=CLOUD, show=s2) + rain(MX(10), MX(13.5), MY(lk) + 10, MY(1.0) + 60, 4, show=s2)
    out += [arrow((MX(11), MY(lk + .1)), (MX(14.6), MY(3.05)), GOOD, show=s2), lab(MX(15), MY(3) - 32, f"{tt:g} °C", 26, GOOD, show=s2),
            arrow((MX(15.4), MY(3.05)), (MX(27), MY(.1)), ORNG, show=s3), lab(MX(29.5), MY(0) - 70, f"{tle:g} °C", 30, ORNG, "right", show=s3)]
    return out
W29 = {"w": 900, "h": 680, "parts": mountain29(20, 12, (0, 1, 3))}
TRY29 = {"w": 900, "h": 680, "parts": [p_ for p_ in mountain29(18, 10, (-1, -1, 1)) if p_.get("show") != -1]}
KEY29 = {"w": 900, "h": 420, "parts": [table(60, 20, 260, 80, [["Air", "Cools or warms", "per km"], ["Clear (dry)", "10 °C", "rising or sinking"], ["Cloudy (moist)", "about 6 °C", "rising"]], 30),
         lab(450, 330, "cloud base height ≈ 125 m × (T − Td)", 28, ACC, show=2)]}

video(id="mtx-29", slug="chinook-round-trip", level="R", title="The Chinook Effect: Why Air Warms Down the Mountain",
  topic="following an air parcel over a mountain: dry and moist adiabatic lapse rates, cloud base from the dew point spread, and why the lee side ends warmer and drier (chinook and foehn winds)",
  tags=["chinook wind", "foehn", "adiabatic lapse rate", "rain shadow", "orographic lift", "dew point", "cloud base", "mountain weather"],
  lines=[("hook", "Now, in winter, a warm wind can rush down a mountain and melt deep snow quickly. Where does that warmth come from?"),
         ("q", "Now, here's the problem. Air at a windward town is twenty degrees Celsius, dew point twelve. Wind pushes it over a three kilometer ridge."),
         ("q2", "What is its temperature when it sinks back down to a lee town at the same height?"),
         ("strat1", "Here is our strategy. Follow the air in three legs: up in clear air, up in cloud, then down in clear air."),
         ("k1", "Now, key concept one. Clear air rising or sinking changes ten degrees for every kilometer. That's the dry rate."),
         ("k2", "Now, key concept two. Inside a cloud, condensation releases heat. So rising cloudy air cools only about six degrees per kilometer."),
         ("k3", "Now, key concept three. To find the cloud base, multiply the gap between temperature and dew point by one hundred twenty five meters."),
         ("s1", "Now, step one. The gap is eight degrees, so the cloud base is one kilometer up. Rising there dry, the air cools to ten degrees."),
         ("s2", "Now, step two. From one to three kilometers, it's cloudy. Two kilometers times six is twelve degrees. The air reaches minus two at the top."),
         ("s3", "Rain falls out on the windward side, so the air has lost moisture."),
         ("s4", "Now, step three. Sinking three kilometers in clear air, it warms ten degrees per kilometer. That's thirty degrees, so it reaches twenty eight."),
         ("s5", "So the air ends eight degrees warmer than it started, and much drier. That's a chinook."),
         ("m1", "A common mistake: using the moist rate on the way down. The rain is gone, so sinking air warms at the dry rate."),
         ("m2", "Another one: using the dry rate inside the cloud. Cloudy air cools more slowly, because condensation adds heat."),
         ("try", "Now, your turn. Same ridge. The air starts at eighteen degrees, with a dew point of ten. What is it at the lee town?"),
         ("pause", PAUSE),
         ("ans1", "Cloud base at one kilometer, at eight degrees. Up two more kilometers moist, it's minus four. Then down three kilometers dry."),
         ("ans2", "So it reaches twenty six degrees, again eight degrees warmer."),
         ("recap", "Now, to recap: rise dry to the cloud base, rise moist to the top, sink dry to the bottom. The lee ends warmer and drier."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[it("hook", "A warm wind that melts snow in a day", "bullet"),
               it("q", "Windward town: 20 °C, dew point 12 °C · ridge 3 km", "note"), it("q2", "Temperature back down at the lee town?", "bullet")]),
          dict(from_="strat1", section="STRATEGY", items=[it("strat1", "Three legs: up clear · up cloudy · down clear", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", head="Two cooling rates", diagram=KEY29, items=[it("k1", "Clear air: 10 °C per km, up or down", "bullet"),
               it("k2", "Cloudy rising air: about 6 °C per km (condensation heats)", "bullet"), it("k3", "Cloud base ≈ 125 m × (T − Td)", "bullet")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Follow the air", diagram=W29, items=[it("s1", "Gap 8 → base 1 km · 20 − 10 = 10 °C"),
               it("s2", "1 → 3 km cloudy: 2 × 6 = 12 → −2 °C"), it("s3", "Rain falls out windward"), it("s4", "Down 3 km dry: −2 + 30 = 28 °C"),
               it("s5", "28 °C: 8° warmer and drier · a chinook", "answer")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Moist rate on the way down → sinking air uses the dry rate", "warn"),
               it("m2", "✗ Dry rate inside the cloud → cloudy air cools slower", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=TRY29, items=[it("try", "Same ridge · 18 °C, dew point 10 °C · lee town?", "bullet"),
               it("ans1", "Base 1 km at 8 · top −4 · down 3 km dry"), it("ans2", "26 °C", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Up dry → up moist → down dry · lee side warmer and drier", "good")])])

# ---------- mtx-30  find the lightning strike ----------
GX = lambda km: 120 + km * 14
GY = lambda km: 560 - km * 14
def ray(x0, y0, brg, L=60): a = math.radians(brg); return (x0 + L * math.sin(a), y0 + L * math.cos(a))
def cross(p1, b1, p2, b2):
    (x1, y1), (x2, y2) = p1, p2; a1, a2 = math.radians(b1), math.radians(b2)
    d1, d2 = (math.sin(a1), math.cos(a1)), (math.sin(a2), math.cos(a2))
    det = d1[0] * -d2[1] - d1[1] * -d2[0]; t = ((x2 - x1) * -d2[1] - (y2 - y1) * -d2[0]) / det
    return (round(x1 + t * d1[0], 3), round(y1 + t * d1[1], 3))
SA, SB = (0, 0), (40, 0)
STRIKE = cross(SA, 45, SB, 315)
check(STRIKE, (20.0, 20.0)); check(round(math.hypot(*STRIKE)), 28)
def grid30(shows):
    out = [rect(GX(-5), GY(35), 50 * 14, 40 * 14, None, "#f3f6ee", stroke=MUTED)]
    out += [wire((GX(k), GY(-5)), (GX(k), GY(35)), color="#dcd6e6", w=2) for k in range(0, 46, 10)]
    out += [wire((GX(-5), GY(k)), (GX(45), GY(k)), color="#dcd6e6", w=2) for k in range(0, 36, 10)]
    out += [lab(GX(k), GY(-5) + 24, f"{k}", 18, MUTED) for k in range(0, 41, 10)] + [lab(GX(20), GY(-5) + 52, "km east of sensor A", 20, MUTED)]
    out += [lab(GX(42), GY(33), "N ↑", 24, MUTED)]
    for name, (x, y) in (("A", SA), ("B", SB)):
        out += [rect(GX(x) - 16, GY(y) - 16, 32, 32, None, ACC, stroke=False, r=6), lab(GX(x), GY(y) + 38, f"sensor {name}", 22, ACC)]
    s1, s2, s3 = shows
    for (x, y), b, sh in ((SA, 45, s1), (SB, 315, s2)):
        ex, ey = ray(x, y, b, 40)
        out += [wire((GX(x), GY(y)), (GX(ex), GY(ey)), color=BLUE, w=5, dash=[12, 8], show=sh)]
    out += [lab(GX(6), GY(10), "45°", 24, BLUE, show=s1), lab(GX(34), GY(10), "315°", 24, BLUE, show=s2),
            lab(GX(STRIKE[0]), GY(STRIKE[1]) - 2, "⚡", 54, GOLD, show=s3), ell(GX(STRIKE[0]), GY(STRIKE[1]), 34, 34, BAD, 5, show=s3)]
    return out
W30 = {"w": 900, "h": 680, "parts": grid30((0, 1, 2))}
KEY30 = {"w": 900, "h": 420, "parts": [circ(450, 220, 150, None, stroke="#c9c3d8", lw=3), *[p for b, t in ((0, "N 0°"), (90, "E 90°"), (180, "S 180°"), (270, "W 270°"))
         for p in [arrow((450, 220), (450 + 150 * math.sin(math.radians(b)), 220 - 150 * math.cos(math.radians(b))), MUTED), lab(450 + 190 * math.sin(math.radians(b)), 220 - 185 * math.cos(math.radians(b)), t, 22, INK)]],
         arrow((450, 220), (450 + 150 * math.sin(math.radians(45)), 220 - 150 * math.cos(math.radians(45))), BLUE, show=0), lab(600, 100, "45° = northeast", 24, BLUE, "left", show=0)]}
TRY30 = {"w": 900, "h": 420, "parts": [lab(160, 140, "⚡", 90, GOLD), lab(160, 260, "flash", 26, INK), arrow((260, 200), (620, 200), MUTED, "count the seconds…"),
         lab(720, 200, "BOOM", 40, ACC), lab(450, 330, "15 seconds", 34, INK), lab(450, 380, "→ 5 km away", 34, GOOD, show=1)]}
check(15 / 3, 5.0)

video(id="mtx-30", slug="find-the-lightning-strike", level="R", title="Find the Lightning Strike: Bearings and Flash-to-Bang",
  topic="locating a lightning strike by crossing compass bearings from two sensors, and estimating distance from the time between flash and thunder",
  tags=["lightning detection", "triangulation", "compass bearing", "flash to bang", "thunder", "lightning safety", "lightning location", "sound speed"],
  lines=[("hook", "Now, lightning detectors can pinpoint a strike miles away within a fraction of a second. How do they know where it hit?"),
         ("q", "Now, here's the problem. Sensor A sees a strike at bearing forty five degrees. Sensor B, forty kilometers east, sees it at three hundred fifteen."),
         ("q2", "Where did the lightning strike?"),
         ("strat1", "Here is our strategy. Draw a line from each sensor in the direction it reports. The strike is where the lines cross."),
         ("k1", "Now, key concept one. A bearing is a compass direction, measured clockwise from north. Ninety is east, one eighty is south."),
         ("k2", "Now, key concept two. One sensor gives only a direction. Two sensors, far apart, give two lines that cross at one point."),
         ("k3", "Now, key concept three. Light arrives almost instantly. Sound travels about one kilometer every three seconds."),
         ("s1", "Now, step one. From sensor A, forty five degrees points northeast. Draw that line."),
         ("s2", "Now, step two. From sensor B, three hundred fifteen degrees points northwest. Draw that line."),
         ("s3", "Now, step three. The lines cross twenty kilometers east and twenty kilometers north of sensor A. That's the strike."),
         ("s4", "It's about twenty eight kilometers from each sensor, halfway between them."),
         ("m1", "A common mistake: measuring bearings counterclockwise, or from east. Bearings start at north and go clockwise."),
         ("m2", "Another one: thinking you're safe because thunder sounds far away. If you can hear thunder, lightning can reach you."),
         ("try", "Now, your turn. You see a flash, then count fifteen seconds before the thunder. How far away was the strike?"),
         ("pause", PAUSE),
         ("ans1", "Sound travels about one kilometer every three seconds. Fifteen divided by three is five."),
         ("ans2", "So the strike was about five kilometers away. Head indoors."),
         ("recap", "Now, to recap: bearings start at north and go clockwise, two lines cross at the strike, and every three seconds of delay is one kilometer."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[it("hook", "Detectors pinpoint strikes in a fraction of a second", "bullet"),
               it("q", "Sensor A: bearing 45° · sensor B (40 km east): 315°", "note"), it("q2", "Where did it strike?", "bullet")]),
          dict(from_="strat1", section="STRATEGY", items=[it("strat1", "A line from each sensor · the crossing is the strike", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", head="Bearings", diagram=KEY30, items=[it("k1", "Bearing: clockwise from north · 90° east, 180° south", "bullet"),
               it("k2", "Two sensors → two lines → one crossing", "bullet"), it("k3", "Sound: about 1 km every 3 seconds", "bullet")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Cross the bearings", diagram=W30, items=[it("s1", "A: 45° = northeast"), it("s2", "B: 315° = northwest"),
               it("s3", "Cross at 20 km east, 20 km north of A", "answer"), it("s4", "≈ 28 km from each sensor", "good")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Bearings from east or counterclockwise → from north, clockwise", "warn"),
               it("m2", "✗ Distant thunder is safe → if you hear it, it can reach you", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=TRY30, items=[it("try", "Flash, then thunder 15 seconds later: how far?", "bullet"),
               it("ans1", "15 ÷ 3 = 5"), it("ans2", "About 5 km · go indoors", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Bearings: from north, clockwise · lines cross at the strike · 3 s ≈ 1 km", "good")])])

# ---------- mtx-31  which sounding makes a supercell? ----------
PL31, TL31, PAR31 = parcel(30, 21, 150)
ENV31B = [(1000, 30), (950, 26), (900, 22), (850, 18), (825, 19), (800, 17.5), (750, 13.5), (700, 8.5), (600, -1.5), (500, -11), (400, -24), (300, -40), (250, -49), (200, -55), (150, -57), (140, -57)]
ENV31A = [(1000, 30), (950, 26.5), (900, 23.5), (850, 25), (825, 25.5), (800, 23), (750, 17.5), (700, 11), (600, 0), (500, -10), (400, -23), (300, -40), (250, -49), (200, -55), (150, -57), (140, -57)]
def cape_cin(env):
    cape = cin = 0; free = False
    for (p, T), (p2, _) in zip(PAR31, PAR31[1:]):
        d = T - interp_env(env, p); a = RD * d * math.log(p / p2)
        if d > 0: cape += a; free = True
        elif not free: cin += a
    return cape, cin
CA, CI_A = cape_cin(ENV31A); CB, CI_B = cape_cin(ENV31B)
check(round(CA, -3), 3000.0); check(round(CB, -3), 3000.0); check(CI_A < -300 and -120 < CI_B < -20, True)
SH31 = {"A": 55, "B": 15, "C": 50}
def mini_skew(x0, env, name, shear, show_mark=None, mark=None):
    t = Thermo("skewt", x0, 60, 400, 300, -20, 40, 150)
    out = [rect(x0, 60, 400, 300, None, "#ffffff", stroke=MUTED)] + t.line([(T, p) for T in range(-110, 50, 10) for p in (0,)][:0], MUTED)
    for T in range(-120, 50, 10): out += t.line([(T, p) for p in frange(1000, 149, -25)] + [(T, 150)], "#d6d0e4", 2)
    out += t.line([(T, p) for p, T in env], RED, 5) + t.line([(T, p) for p, T in PAR31], INK, 5, [12, 8])
    out += [lab(x0 + 200, 22, name, 36, ACC), arrow((x0 + 200 - shear * 3, 410), (x0 + 200 + shear * 3, 410), BLUE), lab(x0 + 200, 446, f"shear {shear} kt", 24, BLUE)]
    if mark: out += [ell(x0 + 200, 210, 225, 168, GOOD, 7, show=show_mark)]
    return out
SKEW31 = {"w": 1500, "h": 480, "parts": mini_skew(40, ENV31A, "A", 55) + mini_skew(550, ENV31B, "B", 15) + mini_skew(1060, ENV31B, "C", 50, 3, True)}
TAB31 = [["Sounding", "CAPE (J/kg)", "Cap", "Shear (kt)"], ["A", "≈ 3,000", "strong", "55"], ["B", "≈ 3,000", "weak", "15"], ["C", "≈ 3,000", "weak", "50"]]
T31 = {"w": 1500, "h": 330, "parts": [table(150, 10, 300, 76, TAB31, 32)]}
TRY31 = {"w": 900, "h": 300, "parts": [table(30, 20, 210, 80, [["Sounding", "CAPE", "Cap", "Shear"], ["D", "≈ 2,000", "none", "10 kt"]], 30)]}
KEY31 = {"w": 900, "h": 420, "parts": [table(60, 20, 390, 80, [["Ingredient", "Supercell needs"], ["CAPE", "plenty, ≈ 1,000 J/kg +"], ["Cap", "weak enough to break"], ["Shear (0–6 km)", "≈ 40 kt or more"]], 30)]}

video(id="mtx-31", slug="which-sounding-makes-a-supercell", level="S", title="Which Sounding Makes a Supercell?",
  topic="comparing three soundings on CAPE, the cap (convective inhibition) and deep-layer wind shear to decide which one supports supercell thunderstorms",
  tags=["supercell", "sounding", "Skew-T", "CAPE", "convective inhibition", "wind shear", "severe weather forecasting", "storm ingredients"],
  lines=[("hook", "Now, forecasters can look at three morning soundings and say which town might see a supercell by sunset. Let's learn how."),
         ("q", "Now, here are three soundings, A, B, and C. All three have about three thousand joules per kilogram of CAPE."),
         ("q2", "A has a strong cap and strong shear. B, a weak cap and weak shear. C, a weak cap and strong shear. Which makes supercells?"),
         ("strat1", "Here is our strategy. Check three ingredients, one at a time. A supercell needs all three."),
         ("k1", "Now, key concept one is fuel, called Cape. Supercells usually need at least about a thousand joules per kilogram."),
         ("k2", "Now, key concept two. The cap is a warm layer that blocks rising air. A weak cap can break. A strong one may hold."),
         ("k3", "Now, key concept three is shear. That's the change in wind from the ground to six kilometers. Supercells need about forty knots or more."),
         ("s1", "Now, step one. Fuel: all three have plenty of CAPE. No sounding is ruled out yet."),
         ("s2", "Now, step two. The cap: sounding A has a strong warm layer. Storms may never get started there, so A is out."),
         ("s3", "Now, step three. Shear: B has only fifteen knots. Storms would form, but rain out quickly. So B gives ordinary storms."),
         ("s4", "Sounding C has fuel, a cap that can break, and fifty knots of shear. All three ingredients are there."),
         ("s5", "So sounding C is the supercell sounding."),
         ("m1", "A common mistake: picking the sounding with the strongest shear. Without breaking the cap, there may be no storm at all."),
         ("m2", "Another one: thinking big CAPE alone means supercells. Without shear, storms stay short lived."),
         ("try", "Now, your turn. Sounding D has about two thousand joules of fuel, no cap, and only ten knots of shear. Will it make supercells?"),
         ("pause", PAUSE),
         ("ans1", "Fuel and no cap mean storms can form easily. But ten knots of shear is far too weak."),
         ("ans2", "So no supercells. Expect short lived, pop up storms instead."),
         ("recap", "Now, to recap: check the fuel, check the cap, check the shear. Supercells need plenty of fuel, a cap that can break, and strong shear."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[it("hook", "Three soundings · which town gets a supercell?", "bullet"),
               it("q", "A, B, C: all ≈ 3,000 J/kg of CAPE", "note"), it("q2", "A: strong cap, strong shear · B: weak, weak · C: weak cap, strong shear", "note")]),
          dict(from_="strat1", section="STRATEGY", items=[it("strat1", "Check three ingredients · a supercell needs all three", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", head="Supercell ingredients", diagram=KEY31, items=[it("k1", "CAPE = fuel · ≈ 1,000 J/kg or more", "bullet"),
               it("k2", "Cap: warm layer · weak breaks, strong holds", "bullet"), it("k3", "Shear, ground → 6 km: ≈ 40 kt or more", "bullet")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Compare the soundings", wide=True, diagram=SKEW31, items=[it("s1", "Fuel: all have plenty"),
               it("s2", "A: strong cap → may never start ✗"), it("s3", "B: 15 kt shear → ordinary storms ✗"), it("s4", "C: fuel + breakable cap + 50 kt ✓", "good")]),
          dict(from_="s5", section="WORKED SOLUTION", head="The data", wide=True, diagram=T31, items=[it("s5", "Sounding C", "answer", hi=["row3"])]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Strongest shear wins → a strong cap can stop everything", "warn"),
               it("m2", "✗ Big CAPE alone → no shear, short-lived storms", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=TRY31, items=[it("try", "D: ≈ 2,000 J/kg · no cap · 10 kt shear · supercells?", "bullet"),
               it("ans1", "Storms form easily · shear far too weak"), it("ans2", "No · short-lived pop-up storms", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Fuel · cap · shear · supercells need all three", "good")])])

# ---------- mtx-32  hodograph + CAPE → storm type ----------
def shear(winds):
    (f0, s0), (f1, s1) = winds[0], winds[-1]; u0, v0 = uv(f0, s0); u1, v1 = uv(f1, s1); return math.hypot(u1 - u0, v1 - v0)
HX = [(180, 5), (200, 8), (210, 11), (220, 14)]
HY = [(170, 10), (205, 16), (225, 24), (235, 32)]
HZ = [(135, 15), (180, 30), (225, 45), (270, 60)]
HT = [(270, 10), (270, 25), (270, 45), (270, 60)]
SHX, SHY, SHZ, SHT = (round(shear(h)) for h in (HX, HY, HZ, HT))
check((SHX < 20, 20 <= SHY < 40, SHZ >= 40, SHT >= 40), (True, True, True, True))
NUMW = {n: w for n, w in zip(range(5, 41), "five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen twenty".split() + [f"twenty {o}" if o else "twenty" for o in ["one","two","three","four","five","six","seven","eight","nine"]] + ["thirty"] + [f"thirty {o}" for o in ["one","two","three","four","five","six","seven","eight","nine"]] + ["forty"])}
def mode(sh): return "single-cell" if sh < 20 else "multicell" if sh < 40 else "supercell"
def hodo_mini(cx, cy, k, winds, name, sh, show_mode=None):
    out = [*[circ(cx, cy, r * k, None, stroke="#d6d0e4", lw=2) for r in (20, 40, 60)], wire((cx - 66 * k, cy), (cx + 66 * k, cy), color="#c9c3d8", w=2),
           wire((cx, cy - 66 * k), (cx, cy + 66 * k), color="#c9c3d8", w=2), lab(cx + 60 * k + 6, cy + 16, "60", 16, MUTED, "left")]
    pts = [(cx + uv(f, s)[0] * k, cy - uv(f, s)[1] * k) for f, s in winds]
    out += [curve(*pts, color=ACC, w=6), *[circ(*q, 8, ACC, stroke=False) for q in pts], lab(pts[0][0] - 8, pts[0][1] + 24, "sfc", 18, INK), lab(pts[-1][0] + 4, pts[-1][1] - 22, "6 km", 18, INK)]
    out += [lab(cx, cy - 66 * k - 34, name, 34, ACC), lab(cx, cy + 66 * k + 30, f"shear ≈ {sh} kt", 24, BLUE), lab(cx, cy + 66 * k + 64, mode(sh), 26, GOOD, show=show_mode)]
    return out
H32 = {"w": 1500, "h": 520, "parts": hodo_mini(260, 235, 3.0, HX, "X", SHX, 0) + hodo_mini(750, 235, 3.0, HY, "Y", SHY, 1) + hodo_mini(1240, 235, 3.0, HZ, "Z", SHZ, 2)}
TRY32 = {"w": 900, "h": 640, "parts": hodo_mini(450, 300, 3.6, HT, "", SHT, 1)}
KEY32 = {"w": 900, "h": 420, "parts": [table(70, 20, 380, 80, [["Shear, 0–6 km", "Likely storm type"], ["under ≈ 20 kt", "single-cell (pulse)"], ["≈ 20–40 kt", "multicell, lines"], ["≈ 40 kt +", "supercell"]], 30)]}

video(id="mtx-32", slug="hodograph-plus-cape-storm-type", level="S", title="Hodograph Plus CAPE: Predict the Storm Type",
  topic="using CAPE and deep-layer shear read from a hodograph to predict single-cell, multicell or supercell storms, including splitting supercells from straight hodographs",
  tags=["hodograph", "storm mode", "supercell", "multicell", "bulk shear", "CAPE", "splitting supercell", "severe weather forecasting"],
  lines=[("hook", "Now, the same fuel can build three very different storms. The wind's shape with height decides which one you get."),
         ("q", "Now, three towns, X, Y, and Z, all have about two thousand five hundred joules of CAPE. Each has a different hodograph."),
         ("q2", "Predict the storm type in each town: single cell, multicell, or supercell."),
         ("strat1", "Here is our strategy. With plenty of fuel, measure the shear from the surface to six kilometers. Then match it to a storm type."),
         ("k1", "Now, key concept one. Bulk shear is the straight line distance on the hodograph from the surface wind to the six kilometer wind."),
         ("k2", "Now, key concept two. Weak shear makes single cells, which rain on their own updrafts and fade within an hour."),
         ("k3", "Now, key concept three. Moderate shear organizes multicells and lines. Strong shear, about forty knots or more, supports supercells."),
         ("s1", f"Now, step one. Town X: the hodograph is short. The shear is only about {NUMW[SHX]} knots. Expect single cell storms."),
         ("s2", f"Now, step two. In town Y, the shear is about {NUMW[SHY]} knots. Expect multicells, with new cells growing along the gust front."),
         ("s3", "Now, step three. Town Z: a long, curved hodograph, with more than sixty knots of shear. Expect supercells."),
         ("s4", "The curve matters too. A hodograph that bends clockwise helps the storm's right side rotate and keep going."),
         ("m1", "A common mistake: reading only the top wind speed. Measure the distance between the surface and six kilometer points."),
         ("m2", "Another one: forgetting the fuel. Even strong shear can't build a storm without enough rising energy."),
         ("try", "Now, your turn. Plenty of fuel, and a long, perfectly straight hodograph, with fifty knots of shear. What storms should you expect?"),
         ("pause", PAUSE),
         ("ans1", "Fifty knots is plenty for supercells. A straight hodograph doesn't favor one side over the other."),
         ("ans2", "So expect supercells that split into pairs, one turning right and one turning left."),
         ("recap", "Now, to recap: with enough CAPE, weak shear means single cells, moderate means multicells, strong means supercells. Curves favor right movers."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[it("hook", "Same fuel, three kinds of storm", "bullet"),
               it("q", "Towns X, Y, Z · all ≈ 2,500 J/kg CAPE", "note"), it("q2", "Single-cell, multicell or supercell?", "bullet")]),
          dict(from_="strat1", section="STRATEGY", items=[it("strat1", "Measure surface → 6 km shear · match a storm type", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", head="Shear and storm type", diagram=KEY32, items=[it("k1", "Bulk shear: straight distance, surface point → 6 km point", "bullet"),
               it("k2", "Weak: single cells, fade within an hour", "bullet"), it("k3", "Moderate: multicells · ≈ 40 kt +: supercells", "bullet")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Read each hodograph", wide=True, diagram=H32, items=[it("s1", f"X: ≈ {SHX} kt → single-cell"),
               it("s2", f"Y: ≈ {SHY} kt → multicell"), it("s3", f"Z: ≈ {SHZ} kt, curved → supercell", "answer"), it("s4", "Clockwise curve → right-moving supercell", "good")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Top wind speed only → measure surface-to-6 km distance", "warn"),
               it("m2", "✗ Forgetting CAPE → no fuel, no storm", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=TRY32, items=[it("try", "Plenty of CAPE · long, straight · 50 kt: what storms?", "bullet"),
               it("ans1", "Enough for supercells · no side favored"), it("ans2", "Splitting supercells: right and left movers", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Weak → single · moderate → multicell · strong → supercell · curve → right mover", "good")])])

# ---------- mtx-33  rotational velocity ----------
def vortex2(i, j, cx, cy, R, vmax, mean, ax=10, ay=7):
    dx, dy = i - cx, cy - j
    if (dx / ax) ** 2 + (dy / ay) ** 2 > 1: return None
    r = math.hypot(dx, dy) or 1e-6; vt = vmax * (r / R if r < R else (R / r) ** .8)
    return mean + vt * dx / r
def couplet(x0, y0, R, vmax, mean, vin, vout, miles, title, cs=24):
    out = [rect(x0, y0, 22 * cs, 16 * cs, None, "#f7f6fa", stroke=MUTED, r=6)] + cells(x0, y0, 22, 16, cs, lambda i, j: vortex2(i, j, 11, 8, R, vmax, mean), vcolor)
    xl, xr = x0 + (11 - R) * cs, x0 + (11 + R) * cs; y = y0 + 8 * cs
    out += [lab(x0 - 10, y, f"{vin} kt", 26, GOOD, "right"), lab(x0 + 22 * cs + 10, y, f"+{vout} kt", 26, RED, "left"), wire((xl, y + 34), (xr, y + 34), color=INK, w=4),
            lab((xl + xr) / 2, y + 60, miles, 22, INK), lab(x0 + 11 * cs, y0 - 26, title, 28, ACC)]
    return out
check([round(vortex2(11 + d, 8, 11, 8, 2.6, 50, m_)) for m_ in (5, -10) for d in (-2.6, 2.6)], [-45, 55, -60, 40]); check([round(vortex2(11 + d, 8, 11, 8, 6.5, 25, -5)) for d in (-6.5, 6.5)], [-30, 20])
VR1, VR2 = (abs(-45) + 55) / 2, (abs(-30) + 20) / 2
check((VR1, VR2, (abs(-60) + 40) / 2), (50.0, 25.0, 50.0))
C33 = {"w": 1500, "h": 520, "parts": couplet(90, 60, 2.6, 50, 5, -45, 55, "≈ 1 mile apart", "Couplet 1") + couplet(910, 60, 6.5, 25, -5, -30, 20, "≈ 3 miles apart", "Couplet 2") +
       [lab(354, 500, "Vrot = 50 kt · tight", 28, GOOD, show=2), lab(1174, 500, "Vrot = 25 kt · broad", 28, MUTED, show=3)] + legend_v(570, 470)[:0]}
TRY33 = {"w": 900, "h": 520, "parts": couplet(186, 60, 2.6, 50, -10, -60, 40, "≈ 1 mile apart", "")}
KEY33 = {"w": 900, "h": 420, "parts": [lab(450, 120, "Vrot = ( |inbound| + |outbound| ) ÷ 2", 34, ACC), lab(450, 220, "ignore the signs · add the speeds · halve", 26, INK, show=1),
         lab(450, 320, "tight (≈ 1–2 miles) + ≈ 50 kt → strong tornado risk", 26, BAD, show=2)]}

video(id="mtx-33", slug="rotational-velocity-tornado", level="R", title="Is It a Tornado? Rotational Velocity on Radar",
  topic="computing rotational velocity from a Doppler velocity couplet, comparing tight and broad couplets, and judging tornado risk",
  tags=["rotational velocity", "Doppler radar", "velocity couplet", "tornado warning", "mesocyclone", "inbound outbound", "radar meteorology", "severe weather"],
  lines=[("hook", "Now, radar forecasters must decide in seconds whether a spin is strong enough for a tornado warning. One number helps a lot."),
         ("q", "Now, here are two couplets. Couplet one: inbound forty five knots, outbound fifty five, about one mile apart."),
         ("q2", "Couplet two: inbound thirty knots, outbound twenty, about three miles apart. Which is the bigger tornado threat?"),
         ("strat1", "Here is our strategy. Compute the rotational velocity of each couplet. Then check how tight it is."),
         ("k1", "Now, key concept one. Rotational velocity is the average spin speed. Add the inbound and outbound speeds, ignoring signs, then divide by two."),
         ("k2", "Now, key concept two. Ignoring signs matters. Inbound speeds are negative on radar, but they still count as spin."),
         ("k3", "Now, key concept three. Strong spin packed into a small space is most dangerous. Around fifty knots, tight together, is a serious warning sign."),
         ("s1", "Now, step one. Couplet one: forty five plus fifty five is one hundred. Divide by two. Fifty knots."),
         ("s2", "Now, step two. Couplet two: thirty plus twenty is fifty. Divide by two. Twenty five knots."),
         ("s3", "Now, step three. Couplet one is twice as strong, and packed into about one mile. Couplet two is weaker, and spread over three."),
         ("s4", "So couplet one is the bigger tornado threat. Forecasters would likely warn on it."),
         ("m1", "A common mistake: adding the signed values. Minus forty five plus fifty five is only ten. That hides the spin."),
         ("m2", "Another one: forgetting to divide by two. The sum is the total shear, not the spin speed."),
         ("try", "Now, your turn. A tight couplet shows sixty knots inbound and forty knots outbound. What is the rotational velocity?"),
         ("pause", PAUSE),
         ("ans1", "Sixty plus forty is one hundred. Divide by two."),
         ("ans2", "That's fifty knots, in a tight couplet. A strong tornado warning sign."),
         ("recap", "Now, to recap: add inbound and outbound speeds, ignoring the minus signs, divide by two, and remember that a tight, strong couplet is most dangerous."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[it("hook", "Is the spin strong enough for a warning?", "bullet"),
               it("q", "Couplet 1: in 45 kt, out 55 kt, ≈ 1 mile apart", "note"), it("q2", "Couplet 2: in 30 kt, out 20 kt, ≈ 3 miles apart · bigger threat?", "note")]),
          dict(from_="strat1", section="STRATEGY", items=[it("strat1", "Rotational velocity of each · then check tightness", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", head="Rotational velocity", diagram=KEY33, items=[it("k1", "Vrot = (|in| + |out|) ÷ 2", "bullet"),
               it("k2", "Ignore the signs: inbound still counts", "bullet"), it("k3", "Strong + tight (≈ 50 kt, ≈ 1–2 mi) = serious sign", "bullet")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Compute and compare", wide=True, diagram=C33, items=[it("s1", "1: (45 + 55) ÷ 2 = 50 kt"),
               it("s2", "2: (30 + 20) ÷ 2 = 25 kt"), it("s3", "1 is twice as strong and tighter"), it("s4", "Couplet 1", "answer")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ −45 + 55 = 10 → drop the signs", "warn"),
               it("m2", "✗ Forgetting ÷ 2 → the sum is total shear", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=TRY33, items=[it("try", "Tight couplet: 60 kt in, 40 kt out · Vrot?", "bullet"),
               it("ans1", "(60 + 40) ÷ 2"), it("ans2", "50 kt · strong tornado sign", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Add speeds without signs · ÷ 2 · tight + strong = most dangerous", "good")])])

# ---------- mtx-34  storm surge depth ----------
FY = lambda ft: 560 - ft * 28
FX = lambda x: x
GROUND34 = [(80, 0), (300, 3), (420, 5), (640, 8), (860, 11)]
def surge34(house_ft, house_x, surge, tide, shows, label_house):
    s1, s2, s3 = shows
    out = [poly([(FX(x), FY(h)) for x, h in GROUND34] + [(860, FY(-2)), (80, FY(-2))], "#cdbf9e"),
           poly([(20, FY(0)), (80, FY(0)), (80, FY(-2)), (20, FY(-2))], "#9cc7ef"), lab(50, FY(0) - 22, "sea", 20, BLUE),
           *[p for ft in (0, 5, 10, 15) for p in [wire((14, FY(ft)), (24, FY(ft)), color=MUTED, w=3), lab(8, FY(ft), f"{ft}", 18, MUTED, "right")]], lab(30, FY(17), "ft", 18, MUTED),
           rect(house_x - 40, FY(house_ft) - 60, 80, 60, None, "#ffffff", stroke=INK), poly([(house_x - 50, FY(house_ft) - 60), (house_x + 50, FY(house_ft) - 60), (house_x, FY(house_ft) - 100)], INK),
           lab(house_x, FY(house_ft) + 26, label_house, 20, INK)]
    out += [wire((20, FY(tide)), (860, FY(tide)), color=BLUE, w=4, dash=[10, 8], show=s1), lab(860, FY(tide) - 18, f"tide +{tide} ft" if tide else "low tide: +0", 20, BLUE, "right", show=s1)]
    lvl = surge + tide
    clip = next(x for (x1, h1), (x2, h2) in zip(GROUND34, GROUND34[1:]) for x in [x1 + (lvl - h1) / (h2 - h1) * (x2 - x1)] if h1 <= lvl <= h2) if lvl <= 11 else 860
    out += [poly([(20, FY(lvl)), (clip, FY(lvl))] + [(FX(x), FY(h)) for x, h in reversed(GROUND34) if x <= clip] + [(80, FY(0)), (20, FY(0))], "rgba(59,111,216,.30)", show=s2),
            lab(200, FY(lvl) - 20, f"storm tide {lvl} ft", 24, BLUE, show=s2)]
    out += bracket(house_x + 70, FY(lvl), FY(house_ft), f"{lvl - house_ft} ft deep", BAD, show=s3)
    return out
check(12 + 2 - 5, 9); check(12 + 0 - 8, 4)
W34 = {"w": 900, "h": 640, "parts": surge34(5, 420, 12, 2, (0, 1, 2), "ground 5 ft")}
TRY34 = {"w": 900, "h": 640, "parts": surge34(8, 640, 12, 0, (None, 1, 1), "ground 8 ft")}
MAP34 = {"w": 900, "h": 600, "parts": [poly([(0, 0), (900, 0), (900, 300), (0, 300)], "#e8efe0"), poly([(0, 300), (900, 300), (900, 600), (0, 600)], "#cfe3f7"),
         lab(450, 140, "land", 24, MUTED), lab(450, 560, "Gulf", 24, BLUE), *[circ(450, 400, r, None, stroke=MUTED, lw=3) for r in (60, 120)], circ(450, 400, 22, RED, stroke=False), lab(450, 495, "hurricane", 22, RED),
         arrow((450, 330), (450, 230), INK), lab(466, 205, "moving north", 22, INK, "left"), arrow((570, 470), (590, 330), RED, show=0), arrow((330, 330), (310, 470), BLUE, show=0),
         lab(650, 260, "east town", 24, INK), lab(250, 260, "west town", 24, INK), lab(700, 420, "onshore → surge piles up", 22, RED, show=0), lab(200, 420, "offshore", 22, BLUE, show=0),
         ell(650, 260, 90, 34, GOOD, 5, show=1)]}
MAP34K = {"w": 900, "h": 600, "parts": [dict(p_, show=2) if p_.get("show") == 0 else p_ for p_ in MAP34["parts"] if p_.get("show") != 1]}
MAP34S = {"w": 900, "h": 600, "parts": [dict(p_, show=None) if p_.get("show") in (0, 1) else p_ for p_ in MAP34["parts"]]}

video(id="mtx-34", slug="how-deep-will-the-surge-be", level="R", title="How Deep Will the Storm Surge Be?",
  topic="adding storm surge and tide to get the storm tide, subtracting ground elevation to get water depth, and why the right side of a landfalling hurricane floods most",
  tags=["storm surge", "storm tide", "hurricane flooding", "ground elevation", "high tide", "landfall", "coastal flooding", "hurricane safety"],
  lines=[("hook", "Now, storm surge causes much of the loss of life in hurricanes. So how deep will the water be at your house?"),
         ("q", "Now, here's the problem. A hurricane pushes a twelve foot surge, and it arrives at high tide, which adds two feet."),
         ("q2", "A house sits on ground five feet above normal sea level. How deep is the water at the house?"),
         ("strat1", "Here is our strategy. Add the surge and the tide to get the storm tide. Then subtract the ground height."),
         ("k1", "Now, key concept one. Storm surge is the extra water pushed ashore by the storm's winds."),
         ("k2", "Now, key concept two. The storm tide is the surge plus the normal tide. A high tide makes the flooding worse."),
         ("k3", "Now, key concept three. For a storm moving north, the right side usually floods most. Its winds blow toward shore."),
         ("s1", "Now, step one. High tide adds two feet."),
         ("s2", "Now, step two. Twelve feet of surge plus two feet of tide is a fourteen foot storm tide."),
         ("s3", "Now, step three. The ground is at five feet. Fourteen minus five is nine. The water is nine feet deep at the house."),
         ("s4", "That's deep enough to cover the first floor. Waves on top would add even more."),
         ("s5", "Now, which side floods most? On the storm's east side, winds blow onshore. So the east town floods worse."),
         ("m1", "A common mistake: forgetting the tide. The same surge at high tide reaches higher than at low tide."),
         ("m2", "Another one: using the surge height as the water depth. Subtract the ground height first."),
         ("try", "Now, your turn. The same twelve foot surge hits at low tide, adding nothing. This house sits eight feet up. How deep is the water?"),
         ("pause", PAUSE),
         ("ans1", "The storm tide is twelve feet. Twelve minus eight is four."),
         ("ans2", "So the water is about four feet deep."),
         ("recap", "Now, to recap: surge plus tide is the storm tide, subtract the ground height for the depth, and the right side floods most."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[it("hook", "How deep will the water be at your house?", "bullet"),
               it("q", "Surge 12 ft · arrives at high tide (+2 ft)", "note"), it("q2", "House ground: 5 ft above sea level · water depth?", "bullet")]),
          dict(from_="strat1", section="STRATEGY", items=[it("strat1", "Surge + tide = storm tide · minus ground height", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", head="Which side floods most?", diagram=MAP34K, items=[it("k1", "Storm surge: water pushed ashore by wind", "bullet"),
               it("k2", "Storm tide = surge + tide", "bullet"), it("k3", "Moving north: right (east) side blows onshore", "bullet")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Stack the water", diagram=W34, items=[it("s1", "High tide: +2 ft"), it("s2", "12 + 2 = 14 ft storm tide"),
               it("s3", "14 − 5 = 9 ft deep", "answer"), it("s4", "Covers a first floor · waves add more", "good")]),
          dict(from_="s5", section="WORKED SOLUTION", head="Which side?", diagram=MAP34S, items=[it("s5", "East side blows onshore → east town floods worse", "answer")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Forgetting the tide → high tide reaches higher", "warn"),
               it("m2", "✗ Surge = depth → subtract the ground height", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=TRY34, items=[it("try", "12 ft surge at low tide · ground 8 ft · depth?", "bullet"),
               it("ans1", "Storm tide 12 · 12 − 8 = 4"), it("ans2", "About 4 ft", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Surge + tide = storm tide · minus ground = depth · right side floods most", "good")])])

# ---------- mtx-35  hurricane report card ----------
SS = [("TS", 39, 73), ("Cat 1", 74, 95), ("Cat 2", 96, 110), ("Cat 3", 111, 129), ("Cat 4", 130, 156), ("Cat 5", 157, 999)]
def cat(mph): return next(n for n, lo, hi in SS if lo <= mph <= hi)
RI_MPH = 35
DAYS35 = [("Mon", 45, 1002), ("Tue", 70, 990), ("Wed", 105, 968), ("Thu", 140, 942), ("Fri · landfall", 125, 950)]
CATS35 = [cat(w) for _, w, _ in DAYS35]
RI35 = [False] + [b - a >= RI_MPH for (_, a, _), (_, b, _) in zip(DAYS35, DAYS35[1:])]
check(CATS35, ["TS", "TS", "Cat 2", "Cat 4", "Cat 3"]); check(RI35, [False, False, True, True, False])
def card35(days, cats=None, ri=None, shows=(None,) * 5, ri_show=None):
    rows = [["Day", "Wind (mph)", "Pressure (mb)"]] + [[d, str(w), str(p)] for d, w, p in days]
    out = [table(20, 20, 250, 70, rows, 28)]
    if cats:
        out += [lab(870, 20 + 70 * (i + 1) + 35, c, 28, ACC, show=shows[i]) for i, c in enumerate(cats)]
        out += [lab(870, 20 + 35, "Category", 26, ACC, show=shows[0])]
    if ri:
        out += [lab(960, 20 + 70 * (i + 1) + 35, "RI ⚠", 26, BAD, "left", show=ri_show) for i, r in enumerate(ri) if r]
    return out
SAFF = [["Category", "Wind (mph)"], ["Tropical storm", "39–73"], ["1", "74–95"], ["2", "96–110"], ["3 (major)", "111–129"], ["4", "130–156"], ["5", "157 +"]]
KEY35 = {"w": 900, "h": 560, "parts": [table(120, 10, 330, 70, SAFF, 28)]}
W35 = {"w": 1160, "h": 460, "parts": card35(DAYS35, CATS35, RI35, (0, 0, 0, 0, 0), 1)}
TDAYS = [("Sat", 85, 975), ("Sun", 115, 955)]
check(115 - 85 >= RI_MPH, False); check((cat(85), cat(115)), ("Cat 1", "Cat 3"))
TRY35 = {"w": 1160, "h": 260, "parts": card35(TDAYS, [cat(w) for _, w, _ in TDAYS], None, (1, 1)) + [lab(960, 160, "+30: not RI", 26, MUTED, "left", show=2)]}

video(id="mtx-35", slug="hurricane-report-card", level="R", title="A Hurricane's Report Card: Categories and Rapid Growth",
  topic="reading a day-by-day hurricane wind and pressure table: Saffir-Simpson category each day, rapid intensification, peak and landfall category",
  tags=["Saffir-Simpson scale", "hurricane category", "rapid intensification", "central pressure", "hurricane landfall", "major hurricane", "tropical storm", "hurricane forecasting"],
  lines=[("hook", "Now, some hurricanes grow from a weak storm to a monster in just two days. A simple table can show exactly when that happens."),
         ("q", "Now, here's a report card for one storm. Each day lists its top winds and its central pressure, from Monday to landfall on Friday."),
         ("q2", "Find its category each day, the days it rapidly intensified, and its category at landfall."),
         ("strat1", "Here is our strategy. Match each wind speed to the Saffir Simpson scale. Then check each day's change."),
         ("k1", "Now, key concept one. The Saffir Simpson scale rates hurricanes from category one to five, using sustained wind speed. Three and up is major."),
         ("k2", "Now, key concept two. Rapid intensification means winds jump at least thirty five miles per hour in one day."),
         ("k3", "Now, key concept three. As a hurricane strengthens, its central pressure usually drops."),
         ("s1", "Now, step one. Monday at forty five, and Tuesday at seventy, are tropical storms. Wednesday at one hundred five is category two."),
         ("s2", "Thursday at one hundred forty is category four. Friday at one hundred twenty five is category three."),
         ("s3", "Now, step two. Check the jumps. Tuesday to Wednesday is thirty five. Wednesday to Thursday is thirty five again. Both are rapid intensification."),
         ("s4", "Now, step three. The pressure fell from one thousand two millibars to nine hundred forty two as it strengthened."),
         ("s5", "So the storm made landfall as a major category three hurricane, after peaking at category four."),
         ("m1", "A common mistake: using the peak to describe landfall. This storm weakened a little before it reached the coast."),
         ("m2", "Another one: calling any big jump rapid. The change must be at least thirty five miles per hour within one day."),
         ("try", "Now, your turn. A storm goes from eighty five miles per hour on Saturday to one hundred fifteen on Sunday. Categories? Rapid intensification?"),
         ("pause", PAUSE),
         ("ans1", "Eighty five is category one. One hundred fifteen is category three, a major hurricane."),
         ("ans2", "But the jump is thirty, short of thirty five. So it's not rapid intensification."),
         ("recap", "Now, to recap: match each day's wind speed to the scale, mark jumps of thirty five or more, and use the landfall day for landfall."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[it("hook", "From weak storm to monster in two days", "bullet"),
               it("q", "Daily winds and pressure, Monday → landfall Friday", "note"), it("q2", "Category each day · rapid growth · landfall?", "bullet")]),
          dict(from_="strat1", section="STRATEGY", items=[it("strat1", "Match winds to the scale · check each day's change", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", head="Saffir-Simpson scale", diagram=KEY35, items=[it("k1", "Categories 1–5 by sustained wind · 3+ is major", "bullet"),
               it("k2", "Rapid intensification: +35 mph or more in a day", "bullet"), it("k3", "Stronger storm → lower central pressure", "bullet")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Grade each day", wide=True, diagram=W35, items=[it("s1", "Mon 45, Tue 70: TS · Wed 105: Cat 2"),
               it("s2", "Thu 140: Cat 4 · Fri 125: Cat 3"), it("s3", "+35 and +35: rapid intensification twice", hi=["row3", "row4"]),
               it("s4", "Pressure 1002 → 942 mb"), it("s5", "Landfall: major Cat 3 (peak Cat 4)", "answer", hi=["row5"])]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Peak = landfall → use the landfall day", "warn"),
               it("m2", "✗ Any big jump is RI → needs +35 mph in a day", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=TRY35, items=[it("try", "Sat 85 mph → Sun 115 mph: categories? RI?", "bullet"),
               it("ans1", "Cat 1 → Cat 3 (major)"), it("ans2", "+30 < 35: not rapid intensification", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Scale each day · flag +35 mph jumps · landfall day = landfall category", "good")])])

# ---------- mtx-36  two 100-year floods ----------
def p_any(T, n): return 1 - (1 - 1 / T) ** n
check(round(100 * p_any(100, 30)), 26); check(round(100 * p_any(100, 100)), 63); check(round(100 * p_any(10, 5)), 41); check(round(.99 ** 30, 2), .74)
PX = lambda n: 100 + n * 7
PY = lambda p: 560 - p * 500
def pchart(T, mark_n=None, mshow=None, extra_T=None):
    out = [rect(100, 60, 700, 500, None, "#ffffff", stroke=MUTED)]
    out += [p for v in (0, .25, .5, .75, 1) for p in [wire((100, PY(v)), (800, PY(v)), color="#e2ddec", w=2), lab(88, PY(v), f"{round(v * 100)}%", 18, MUTED, "right")]]
    out += [p for n in (0, 25, 50, 75, 100) for p in [lab(PX(n), 590, f"{n}", 18, MUTED)]] + [lab(450, 620, "years", 22, MUTED), lab(450, 34, "chance of at least one flood", 24, INK)]
    for TT, col in ((T, BLUE),) + (((extra_T, ORNG),) if extra_T else ()):
        out += [curve(*[(PX(n), PY(p_any(TT, n))) for n in range(0, 101, 2)], color=col, w=6), lab(PX(100) + 8, PY(p_any(TT, 100)), f"{TT}-yr", 20, col, "left")]
    if mark_n:
        p = p_any(T, mark_n)
        out += [wire((PX(mark_n), 560), (PX(mark_n), PY(p)), color=INK, w=3, dash=[8, 8], show=mshow), wire((100, PY(p)), (PX(mark_n), PY(p)), color=INK, w=3, dash=[8, 8], show=mshow),
                circ(PX(mark_n), PY(p), 13, GOLD, stroke=INK, lw=4, show=mshow), lab(PX(mark_n) + 22, PY(p) + 26, f"{round(p * 100)}%", 26, INK, "left", show=mshow)]
    return out
W36 = {"w": 900, "h": 640, "parts": pchart(100, 30, 2) + [circ(PX(100), PY(p_any(100, 100)), 11, BAD, stroke=False, show=3), lab(PX(100) - 14, PY(p_any(100, 100)) - 28, "63%", 22, BAD, "right", show=3)]}
TRY36 = {"w": 900, "h": 640, "parts": pchart(10)}
TRY36["parts"] += [circ(PX(5), PY(p_any(10, 5)), 12, GOLD, stroke=INK, lw=4, show=2), lab(PX(5) + 18, PY(p_any(10, 5)) + 6, "41%", 26, INK, "left", show=2)]
KEY36 = {"w": 900, "h": 420, "parts": [lab(450, 90, "chance of none in one year = 1 − 1/T", 30, INK), lab(450, 180, "none in n years = (1 − 1/T)ⁿ", 30, INK, show=1),
         lab(450, 270, "at least one = 1 − (1 − 1/T)ⁿ", 34, ACC, show=2)]}

video(id="mtx-36", slug="two-100-year-floods-odds", level="S", title="Two 100-Year Floods? The Odds Over Many Years",
  topic="the probability of at least one T-year flood in n years, 1 − (1 − 1/T)^n, with a 30-year mortgage example and why a 100-year flood is not guaranteed in a century",
  tags=["100-year flood", "return period", "flood probability", "exceedance probability", "flood risk", "floodplain", "hydrology", "probability"],
  lines=[("hook", "Now, a family buys a house in a hundred year floodplain, with a thirty year mortgage. Should they worry? Let's find the real odds."),
         ("q", "Now, here's the problem. A hundred year flood has a one percent chance each year."),
         ("q2", "What is the chance of at least one flood that big during a thirty year mortgage?"),
         ("strat1", "Here is our strategy. First find the chance of no flood at all. Then subtract that from one."),
         ("k1", "Now, key concept one. If the chance of a flood in one year is one percent, the chance of no flood is ninety nine percent."),
         ("k2", "Now, key concept two. Years are independent. So the chance of no flood for many years is ninety nine percent, multiplied again and again."),
         ("k3", "Now, key concept three. The chance of at least one flood is one, minus the chance of none."),
         ("s1", "Now, step one. No flood in one year: zero point nine nine."),
         ("s2", "Now, step two. No flood in thirty years: zero point nine nine, raised to the thirtieth power. That's about zero point seven four."),
         ("s3", "Now, step three. At least one flood: one minus zero point seven four is zero point two six. That's about one in four."),
         ("s4", "Even over a full century, the chance is only about sixty three percent. A hundred year flood is never guaranteed."),
         ("m1", "A common mistake: multiplying one percent by thirty, to get thirty percent. That overcounts years with more than one flood."),
         ("m2", "Another one: thinking a second hundred year flood can't come soon after the first. Each year is a fresh one percent chance."),
         ("try", "Now, your turn. A ten year flood has a ten percent chance each year. What is the chance of at least one in five years?"),
         ("pause", PAUSE),
         ("ans1", "No flood each year is zero point nine. Over five years, that's about zero point five nine."),
         ("ans2", "So the chance of at least one is about forty one percent."),
         ("recap", "Now, to recap: find the yearly chance of none, raise it to the number of years, and subtract from one."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[it("hook", "100-year floodplain · 30-year mortgage · worry?", "bullet"),
               it("q", "100-year flood: 1% chance each year", "note"), it("q2", "Chance of at least one in 30 years?", "bullet")]),
          dict(from_="strat1", section="STRATEGY", items=[it("strat1", "Chance of none · then 1 minus that", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", head="The formula", diagram=KEY36, items=[it("k1", "1% flood → 99% no flood each year", "bullet"),
               it("k2", "Independent years: multiply 0.99 again and again", "bullet"), it("k3", "At least one = 1 − chance of none", "bullet")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Work out the odds", diagram=W36, items=[it("s1", "None in 1 year: 0.99"), it("s2", "None in 30 years: 0.99³⁰ ≈ 0.74"),
               it("s3", "At least one: 1 − 0.74 = 0.26 ≈ 26%", "answer"), it("s4", "100 years: ≈ 63%, not 100%", "good")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ 30 × 1% = 30% → use 1 − 0.99³⁰", "warn"),
               it("m2", "✗ Two can't come close together → each year is a fresh 1%", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=TRY36, items=[it("try", "10-year flood (10% a year): at least one in 5 years?", "bullet"),
               it("ans1", "0.9⁵ ≈ 0.59"), it("ans2", "1 − 0.59 ≈ 41%", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Chance of none per year → power of n years → 1 minus", "good")])])

# ---------- mtx-37  snow on the roof ----------
WATER = 62.4
def load(depth_in, frac): return depth_in / 12 * frac * WATER
check(round(load(30, .20), 1), 31.2); check(round(load(18, .10), 1), 9.4)
def roof37(depth_in, frac_txt, shows, rated=30):
    s1, s2, s3 = shows
    h = depth_in * 5
    out = [rect(150, 420, 600, 160, None, "#ffffff", stroke=INK), poly([(110, 420), (790, 420), (450, 300)], "#9a8f7c"),
           poly([(110, 420), (450, 300), (790, 420), (790 - 0, 420 - h * .5), (450, 300 - h), (110, 420 - h * .5)], "#f6f8fc"),
           lab(450, 300 - h - 30, f"{depth_in} in of snow · {frac_txt}", 26, INK), lab(450, 520, f"roof rated {rated} lb/ft²", 26, MUTED)]
    return out
W37 = {"w": 900, "h": 640, "parts": roof37(30, "20% water", (0, 1, 2)) + [lab(450, 610, "≈ 31 lb/ft² · over the limit", 30, BAD, show=3)]}
TRY37 = {"w": 900, "h": 640, "parts": roof37(18, "10% water", (None,) * 3) + [lab(450, 610, "≈ 9 lb/ft² · safe", 30, GOOD, show=2)]}
KEY37 = {"w": 900, "h": 420, "parts": [table(70, 20, 380, 76, [["Snow", "Water content"], ["Fluffy, fresh", "≈ 10%"], ["Wet, heavy", "≈ 20–30%"], ["Water", "62.4 lb per ft³"]], 30)]}

video(id="mtx-37", slug="snow-on-the-roof", level="R", title="Snow on the Roof: Will It Hold?",
  topic="estimating snow load from depth and water content, comparing it with a roof's rated load, and how freezing rain ice builds up during ice storms",
  tags=["snow load", "snow density", "water content", "roof collapse", "winter storm", "ice storm", "freezing rain", "snow water equivalent"],
  lines=[("hook", "Now, every winter, heavy snow collapses some roofs. Engineers and forecasters can estimate the danger with a little math."),
         ("q", "Now, here's the problem. Thirty inches of wet, heavy snow covers a roof. The snow is twenty percent water."),
         ("q2", "The roof is rated for thirty pounds per square foot. Will it hold?"),
         ("strat1", "Here is our strategy. Find how much water the snow holds. Then weigh that water."),
         ("k1", "Now, key concept one. Fresh, fluffy snow is only about ten percent water. Wet, heavy snow can be twenty to thirty percent."),
         ("k2", "Now, key concept two. A foot of water over one square foot weighs about sixty two pounds."),
         ("k3", "Now, key concept three. Freezing rain coats everything in ice. A quarter inch can bring an ice storm warning in many areas."),
         ("s1", "Now, step one. Thirty inches is two and a half feet of snow."),
         ("s2", "Now, step two. Twenty percent of two and a half feet is half a foot of water."),
         ("s3", "Now, step three. Half a foot of water weighs about thirty one pounds per square foot."),
         ("s4", "That's more than the roof's thirty pound rating. The roof is at risk. The snow should be cleared safely."),
         ("m1", "A common mistake: judging by depth alone. Thirty inches of fluffy snow weighs far less than thirty inches of wet snow."),
         ("m2", "Another one: forgetting that rain on top makes it worse. Snow soaks up rain like a sponge, adding weight."),
         ("try", "Now, your turn. Eighteen inches of fresh, fluffy snow, ten percent water, covers the same roof. Will it hold?"),
         ("pause", PAUSE),
         ("ans1", "Eighteen inches is a foot and a half. Ten percent of that is about point one five feet of water."),
         ("ans2", "That's only about nine pounds per square foot. The roof holds easily."),
         ("recap", "Now, to recap: convert depth to feet, multiply by the water fraction, then multiply by sixty two pounds. Compare with the roof rating."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[it("hook", "Heavy snow can collapse roofs", "bullet"),
               it("q", "30 in of wet snow · 20% water", "note"), it("q2", "Roof rated 30 lb/ft² · will it hold?", "bullet")]),
          dict(from_="strat1", section="STRATEGY", items=[it("strat1", "How much water? · then weigh it", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", head="Snow and water", diagram=KEY37, items=[it("k1", "Fluffy ≈ 10% water · wet ≈ 20–30%", "bullet"),
               it("k2", "1 ft of water over 1 ft² ≈ 62 lb", "bullet"), it("k3", "Freezing rain: ¼ in of ice can mean an ice storm warning", "bullet")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Weigh the snow", diagram=W37, items=[it("s1", "30 in = 2.5 ft"), it("s2", "20% of 2.5 ft = 0.5 ft of water"),
               it("s3", "0.5 × 62.4 ≈ 31 lb/ft²"), it("s4", "31 > 30 → at risk · clear it safely", "answer")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Depth alone → water content matters", "warn"),
               it("m2", "✗ Ignoring rain on top → snow soaks it up", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=TRY37, items=[it("try", "18 in fluffy snow, 10% water: will it hold?", "bullet"),
               it("ans1", "1.5 ft × 10% = 0.15 ft of water"), it("ans2", "≈ 9 lb/ft² · holds easily", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Depth in feet × water fraction × 62.4 · compare with the rating", "good")])])

# ---------- mtx-38  rate the tornado ----------
SURVEY = [(1.5, 95), (6, 130), (11, 170), (16, 120)]
check(ef(max(w for _, w in SURVEY)), "EF4"); check(ef(max(80, 105, 112)), "EF2")
PXm = lambda mi: 80 + mi * 42
def path38(points, shows, rate_show=None, width_label=True):
    out = [rect(40, 140, 820, 220, None, "#eef3e6", stroke=False, r=12), poly([(PXm(0), 255), (PXm(6), 225), (PXm(11), 215), (PXm(16), 230), (PXm(18), 252), (PXm(16), 270), (PXm(11), 290), (PXm(6), 280)], "rgba(160,112,42,.35)")]
    for (mi, w), sh in zip(points, shows):
        out += [circ(PXm(mi), 252, 14, ACC, stroke="#ffffff", lw=3), lab(PXm(mi), 200, f"{w} mph", 24, INK, show=sh)]
    out += [wire((PXm(0), 380), (PXm(18), 380), color=INK, w=4), lab(PXm(9), 410, "18 miles long", 24, INK)]
    if width_label: out += [lab(PXm(11) + 26, 330, "widest ≈ ½ mile", 22, MUTED, "left")]
    return out
W38 = {"w": 900, "h": 460, "parts": path38(SURVEY, (0, 0, 0, 0)) + [ell(PXm(11), 230, 70, 60, BAD, 6, show=1)]}
TRY38 = {"w": 900, "h": 460, "parts": path38([(3, 80), (9, 105), (14, 112)], (None,) * 3, width_label=False)[:-2] + [ell(PXm(14), 230, 70, 60, BAD, 6, show=1)]}

video(id="mtx-38", slug="rate-the-tornado-damage-survey", level="R", title="Rate the Tornado: EF Scale From a Damage Survey",
  topic="how National Weather Service damage surveys rate a tornado on the Enhanced Fujita scale from the worst damage found, and how path length and width are reported",
  tags=["Enhanced Fujita scale", "EF scale", "damage survey", "tornado rating", "tornado path", "National Weather Service", "tornado damage", "severe weather"],
  lines=[("hook", "Now, on April twenty seventh, two thousand eleven, over two hundred tornadoes touched down in one day, most across the South. How were they rated?"),
         ("q", "Now, a survey team walks a tornado's path. Four spots suggest winds of ninety five, one hundred thirty, one hundred seventy, and one hundred twenty."),
         ("q2", "What EF rating does the tornado get?"),
         ("strat1", "Here is our strategy. Find the strongest wind estimate along the whole path. Then look it up on the EF scale."),
         ("k1", "Now, key concept one. Tornadoes get their rating after they pass, from a damage survey. Each damaged structure suggests a wind speed."),
         ("k2", "Now, key concept two. The whole tornado gets the rating of its worst damage, not its average damage."),
         ("k3", "Now, key concept three. The survey also records the path length, and the widest point of the damage."),
         ("s1", "Now, step one. List the estimates: ninety five, one hundred thirty, one hundred seventy, and one hundred twenty miles per hour."),
         ("s2", "Now, step two. The strongest is one hundred seventy, near the middle of the path."),
         ("s3", "Now, step three. One hundred seventy falls between one hundred sixty six and two hundred. That's EF four."),
         ("s4", "Now, the tornado is rated EF four. Its path was eighteen miles long, and about half a mile wide at its widest."),
         ("m1", "A common mistake: averaging the estimates. The average here is about one hundred twenty nine, which would wrongly say EF two."),
         ("m2", "Another one: rating by the tornado's size. A wide tornado isn't always strong. Only damage sets the rating."),
         ("try", "Now, your turn. A survey finds estimates of eighty, one hundred five, and one hundred twelve miles per hour. What's the rating?"),
         ("pause", PAUSE),
         ("ans1", "The strongest estimate is one hundred twelve. EF two runs from one hundred eleven to one hundred thirty five."),
         ("ans2", "So the tornado is rated EF two, just barely."),
         ("recap", "Now, to recap: survey the damage, take the strongest estimate, and look it up on the EF scale. The worst damage sets the rating."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[it("hook", "April 27, 2011: 200+ tornadoes in one day, most in the South", "bullet"),
               it("q", "Survey estimates: 95, 130, 170, 120 mph", "note"), it("q2", "What EF rating?", "bullet")]),
          dict(from_="strat1", section="STRATEGY", items=[it("strat1", "Strongest estimate · look it up", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", head="Enhanced Fujita scale", diagram=EF10, items=[it("k1", "Rated after, from damage · each structure → a wind estimate", "bullet"),
               it("k2", "Rating = worst damage, not average", "bullet"), it("k3", "Survey records path length and widest point", "bullet")]),
          dict(from_="s1", section="WORKED SOLUTION", head="The damage survey", diagram=W38, items=[it("s1", "Estimates: 95, 130, 170, 120 mph"), it("s2", "Strongest: 170 mph")]),
          dict(from_="s3", section="WORKED SOLUTION", head="Look it up", diagram=EF10, items=[it("s3", "170 is in 166–200 → EF4", hi=["row5"]),
               it("s4", "EF4 · 18 miles long · ≈ ½ mile wide", "answer", hi=["row5"])]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Averaging (≈ 129 → EF2) → use the strongest", "warn"),
               it("m2", "✗ Rating by size → only damage sets it", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=TRY38, items=[it("try", "Estimates 80, 105, 112 mph: rating?", "bullet"),
               it("ans1", "Strongest 112 · EF2 is 111–135"), it("ans2", "EF2, just barely", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Survey · strongest estimate · EF scale · worst damage sets the rating", "good")])])
check(round(sum(w for _, w in SURVEY) / 4), 129)

# ================= GROUP D: more problem solving (mtx-39..48) =================
def axes(x0, y0, w, h, xt, yt, fx, fy, xlab="", ylab="", size=20):
    """Plain axes: x0,y0 = bottom-left. xt/yt = [(value, text)]; fx/fy map value → px."""
    out = [wire((x0, y0), (x0 + w, y0), color=INK, w=3), wire((x0, y0), (x0, y0 - h), color=INK, w=3)]
    for v, t in xt: out += [wire((fx(v), y0), (fx(v), y0 + 8), color=INK, w=2), lab(fx(v), y0 + 30, t, size, MUTED)]
    for v, t in yt: out += [wire((x0 - 8, fy(v)), (x0, fy(v)), color=INK, w=2), lab(x0 - 14, fy(v), t, size, MUTED, "right")]
    if xlab: out.append(lab(x0 + w / 2, y0 + 62, xlab, size + 2, INK))
    if ylab: out.append(lab(x0, y0 - h - 26, ylab, size + 2, INK, "left"))
    return out
def tokens(x0, y0, toks, size=26, gap=12, wmax=860, rowh=60, colors=None, shows=None):
    """METAR groups as boxes, wrapped into rows. Returns (parts, centers)."""
    out, cen, x, y = [], [], x0, y0
    for k, t in enumerate(toks):
        w = len(t) * size * .74 + 24
        if x + w > x0 + wmax: x, y = x0, y + rowh
        c = (colors or {}).get(k, "#ffffff"); sh = (shows or {}).get(k)
        out.append(rect(x, y, w, 48, t, "#ffffff", size, INK, stroke=MUTED, r=6))
        if sh is not None: out.append(rect(x, y, w, 48, t, c, size, INK, stroke=INK, r=6, show=sh))
        cen.append((x + w / 2, y + 24)); x += w + gap
    return out, cen

# ---------- mtx-39  is it severe? decode a METAR ----------
KT_MPH = 1.15078
SEV_KT, SEV_HAIL = 50, 1.0
check(round(SEV_KT * KT_MPH), 58)
M39 = ["METAR", "KZZA", "152153Z", "27038G62KT", "1SM", "+TSRAGR", "BKN015CB", "24/19", "A2981", "RMK", "PK WND 27064/2147", "PRESRR", "GR 1 1/4"]
M39T = ["METAR", "KZZA", "160022Z", "22032G48KT", "3SM", "TSRAGR", "BKN030CB", "26/21", "A2990", "RMK", "PK WND 22049/0011", "GR 3/4"]
def metar_wind(g): d, s, gu = int(g[:3]), int(g[3:5]), int(g[6:8]); return d, s, gu
check(metar_wind(M39[3]), (270, 38, 62)); check(metar_wind(M39T[3]), (220, 32, 48))
PK39, HAIL39, PK39T, HAIL39T = 64, 1.25, 49, .75
check(int(M39[10].split()[2][3:5]), PK39); check(int(M39T[10].split()[2][3:5]), PK39T)
check((PK39 >= SEV_KT, HAIL39 >= SEV_HAIL, PK39T >= SEV_KT, HAIL39T >= SEV_HAIL), (True, True, False, False))
_t39, _c39 = tokens(20, 20, M39, colors={3: "#fde7b0", 5: "#fde7b0", 10: "#f8c9c9", 11: "#f8c9c9", 12: "#f8c9c9"}, shows={3: 0, 5: 1, 10: 2, 11: 2, 12: 2})
W39 = {"w": 900, "h": 640, "parts": _t39 + [
    lab(450, 270, "wind 270° (west) · 38 kt · gusts 62 kt", 28, INK, show=0),
    lab(450, 320, "+ heavy · TS thunderstorm · RA rain · GR hail", 28, INK, show=1),
    lab(450, 370, "peak wind 64 kt at 21:47 · pressure rising rapidly · hail 1¼ in", 26, INK, show=2),
    lab(450, 450, "64 kt ≥ 50 kt  ✓      1¼ in ≥ 1 in  ✓", 34, BAD, show=4),
    lab(450, 510, "SEVERE", 44, BAD, show=4)]}
_t39t, _ = tokens(20, 20, M39T, colors={10: "#d6eedb", 11: "#d6eedb"}, shows={10: 1, 11: 1})
TRY39 = {"w": 900, "h": 520, "parts": _t39t + [lab(450, 300, "49 kt < 50 kt · ¾ in < 1 in", 34, GOOD, show=1), lab(450, 370, "not severe", 40, GOOD, show=2)]}
KEY39 = {"w": 900, "h": 560, "parts": [table(60, 10, 380, 60, [["Code", "Meaning"], ["G", "gust"], ["+  /  −", "heavy  /  light"], ["TS · RA · GR", "thunderstorm · rain · hail"], ["RMK", "remarks follow"], ["PK WND", "peak wind"], ["PRESRR", "pressure rising rapidly"]], 26),
    lab(450, 500, "Severe: gust ≥ 50 kt (58 mph) · hail ≥ 1 in · tornado", 28, BAD, show=2)]}

video(id="mtx-39", slug="decode-a-metar-is-it-severe", level="R", title="Is It Severe? Decode a Thunderstorm METAR",
  topic="decoding an airport METAR weather report group by group (wind and gusts, present weather codes, remarks such as peak wind and hail size) and testing it against the National Weather Service severe thunderstorm criteria",
  tags=["METAR", "weather observation", "severe thunderstorm", "peak wind", "hail size", "aviation weather", "decoding weather reports", "NWS severe criteria"],
  lines=[("hook", "Now, airports report the weather in a short code called a METAR. Can you tell from one report if a storm was severe?"),
         ("q", "Now, here's the problem. A weather station sends this report as a thunderstorm passes over. Decode it group by group."),
         ("q2", "Then decide: does this storm meet the National Weather Service severe criteria?"),
         ("strat1", "Here is our strategy. Read the report from left to right. Then compare the strongest wind and the hail size with the severe criteria."),
         ("k1", "Now, key concept one. A METAR always runs in the same order: station, time, wind, visibility, weather, clouds, temperature, and pressure."),
         ("k2", "Now, key concept two. G means gust, plus means heavy, T S means thunderstorm, and G R means hail. Remarks come last."),
         ("k3", "Now, key concept three. A storm is severe with a gust of fifty knots or more, hail an inch or larger, or a tornado."),
         ("s1", "Now, step one. The wind is from two hundred seventy degrees, the west, at thirty eight knots, gusting to sixty two."),
         ("s2", "Now, step two. Plus, T S, R A, G R means a heavy thunderstorm with rain and hail."),
         ("s3", "Now, step three. The remarks show a peak wind of sixty four knots, pressure rising rapidly, and hail one and a quarter inches."),
         ("s4", "Now, a sharp pressure jump like that means the gust front's cold, heavy air just arrived."),
         ("s5", "Now, the test. Sixty four knots beats fifty, and the hail beats one inch. The storm is severe, on two counts."),
         ("m1", "A common mistake: comparing miles per hour with knots. Fifty knots is about fifty eight miles per hour."),
         ("m2", "Another one: skipping the remarks. The peak wind and the hail size often hide at the very end."),
         ("try", "Now, your turn. A second report shows gusts to forty eight knots, a peak wind of forty nine, and three quarter inch hail. Severe?"),
         ("pause", PAUSE),
         ("ans1", "Forty nine knots is just under fifty. Three quarter inch hail is just under one inch."),
         ("ans2", "So it's close, but it's not severe. No severe criterion is met."),
         ("recap", "Now, to recap: decode the report in order, read the remarks, then compare the strongest wind and largest hail with the severe criteria."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[it("hook", "One airport report: was the storm severe?", "bullet"),
               it("q", "Decode a thunderstorm METAR, group by group", "note"), it("q2", "Does it meet the NWS severe criteria?", "bullet")]),
          dict(from_="strat1", section="STRATEGY", items=[it("strat1", "Decode left to right · compare wind and hail with the criteria", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", head="Reading a METAR", diagram=KEY39, items=[it("k1", "Order: station · time · wind · visibility · weather · clouds · temp · pressure", "bullet"),
               it("k2", "G gust · + heavy · TS thunderstorm · GR hail · RMK remarks", "bullet"), it("k3", "Severe: gust ≥ 50 kt · hail ≥ 1 in · tornado", "bullet")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Decode the report", diagram=W39, items=[it("s1", "27038G62KT → west at 38 kt, gusts 62"), it("s2", "+TSRAGR → heavy thunderstorm, rain, hail"),
               it("s3", "Remarks: peak wind 64 kt · hail 1¼ in"), it("s4", "PRESRR → the gust front arrived"), it("s5", "64 ≥ 50 and 1¼ ≥ 1 → severe", "answer")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Mixing knots and mph → 50 kt ≈ 58 mph", "warn"),
               it("m2", "✗ Skipping the remarks → peak wind and hail size hide there", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=TRY39, items=[it("try", "Gusts 48 kt · peak 49 kt · hail ¾ in: severe?", "bullet"),
               it("ans1", "49 < 50 kt · ¾ < 1 in"), it("ans2", "Close, but not severe", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Decode in order · read the remarks · test wind and hail", "good")])])

# ---------- mtx-40  storm-relative velocity ----------
MOT40, MOT40T = 30, -20
V40 = (MOT40 - 25, MOT40 + 25); V40T = (MOT40T - 25, MOT40T + 25)
check(V40, (5, 55)); check(tuple(v - MOT40 for v in V40), (-25, 25))
check(V40T, (-45, 5)); check(tuple(v - MOT40T for v in V40T), (-25, 25))
check([round(vortex2(11 + d, 8, 11, 8, 2.6, 25, MOT40)) for d in (-2.6, 2.6)], [5, 55])
def vpanel(x0, y0, mean, cs=24, **kw):
    return [rect(x0, y0, 22 * cs, 16 * cs, None, "#f7f6fa", stroke=MUTED, r=6, **kw)] + cells(x0, y0, 22, 16, cs, lambda i, j: vortex2(i, j, 11, 8, 2.6, 25, mean), vcolor, **kw)
def gate_marks(x0, y0, vals, color_l, color_r, cs=24, dy=0, **kw):
    xl, xr, y = x0 + (11 - 2.6) * cs, x0 + (11 + 2.6) * cs, y0 + 8 * cs
    f = lambda v: f"{v:+d} kt" if v else "0 kt"
    return [circ(xl, y, 9, INK, stroke=False, **kw), circ(xr, y, 9, INK, stroke=False, **kw),
            lab(xl - 20, y0 + 16 * cs + 34, f(vals[0]), 32, color_l, "right", **kw), lab(xr + 20, y0 + 16 * cs + 34, f(vals[1]), 32, color_r, "left", **kw),
            wire((xl, y + 12), (xl - 12, y0 + 16 * cs + 14), color=INK, w=2, **kw), wire((xr, y + 12), (xr + 12, y0 + 16 * cs + 14), color=INK, w=2, **kw)]
W40 = {"w": 1500, "h": 560, "parts": vpanel(90, 60, MOT40) + gate_marks(90, 60, V40, RED, RED) + [lab(354, 34, "Base velocity", 28, INK), lab(354, 520, "storm moves away at 30 kt", 24, MUTED)] +
       vpanel(910, 60, 0, show=1) + [lab(1174, 34, "Storm-relative (− 30 kt)", 28, ACC, show=0)] +
       gate_marks(910, 60, (-25, 25), GOOD, RED, show=1)[::2] + gate_marks(910, 60, (-25, 25), GOOD, RED, show=2)[1::2] + [ell(1174, 252, 120, 90, INK, 5, show=3), lab(1174, 520, "couplet: 25 kt in, 25 kt out", 26, INK, show=3)]}
TRY40 = {"w": 900, "h": 520, "parts": vpanel(186, 40, MOT40T) + gate_marks(186, 40, V40T, GOOD, RED) + [lab(450, 500, "storm moves toward the radar at 20 kt", 26, MUTED),
         lab(450, 20, "storm-relative: −25 kt and +25 kt → couplet", 26, ACC, show=2)]}
KEY40 = {"w": 900, "h": 460, "parts": [circ(450, 380, 14, INK, stroke=False), lab(450, 420, "radar", 22, INK), arrow((520, 300), (720, 120), RED), lab(720, 100, "away: + (red)", 26, RED),
         arrow((180, 120), (380, 300), GOOD, show=1), lab(180, 100, "toward: − (green)", 26, GOOD, show=1), lab(450, 40, "SRV = base velocity − storm motion", 30, ACC, show=2)]}

video(id="mtx-40", slug="storm-relative-velocity", level="R", title="Storm-Relative Velocity: Unmask the Hidden Spin",
  topic="why base velocity can hide a rotating storm, and how subtracting the storm's motion along the radar beam (storm-relative velocity) reveals the inbound-outbound couplet",
  tags=["storm relative velocity", "Doppler radar", "velocity couplet", "mesocyclone", "radar meteorology", "base velocity", "tornado warning", "storm motion"],
  lines=[("hook", "Now, this storm is rotating, but the radar's velocity picture is almost all one color. Where did the spin go?"),
         ("q", "Now, here's the problem. The storm moves away from the radar at thirty knots. Two neighboring gates read five and fifty five knots away."),
         ("q2", "Remove the storm's own motion. Is a rotation couplet hiding here?"),
         ("strat1", "Here is our strategy. Subtract the storm's motion from every gate. What's left is the wind relative to the storm."),
         ("k1", "Now, key concept one. Base velocity shows wind toward or away from the radar, including the storm's own movement."),
         ("k2", "Now, key concept two. Away from the radar counts as positive, shown in red. Toward the radar counts as negative, shown in green."),
         ("k3", "Now, key concept three. Storm relative velocity is the base velocity minus the storm's motion along the same beam."),
         ("s1", "Now, step one. The storm moves away at thirty knots, so its motion counts as plus thirty."),
         ("s2", "Now, step two. Five minus thirty is minus twenty five. That gate is really inbound."),
         ("s3", "Now, step three. Fifty five minus thirty is plus twenty five. That gate stays outbound."),
         ("s4", "Side by side, twenty five knots toward and twenty five knots away. That's a rotation couplet."),
         ("m1", "A common mistake: adding the storm's motion instead of subtracting it. That makes the colors even more lopsided."),
         ("m2", "Another one: forgetting the sign. A storm moving toward the radar has a negative motion."),
         ("try", "Now, your turn. A storm moves toward the radar at twenty knots. Two gates read forty five inbound and five outbound. Find storm relative values."),
         ("pause", PAUSE),
         ("ans1", "The storm's motion is minus twenty, so subtracting it adds twenty. Minus forty five becomes minus twenty five."),
         ("ans2", "And five becomes twenty five. It's a couplet: twenty five knots in, twenty five knots out."),
         ("recap", "Now, to recap: give the storm's motion a sign, subtract it from each gate, and look for strong inbound beside strong outbound."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[it("hook", "A rotating storm that looks all one color", "bullet"),
               it("q", "Storm moves away at 30 kt · gates read +5 and +55 kt", "note"), it("q2", "Is a couplet hiding?", "bullet")]),
          dict(from_="strat1", section="STRATEGY", items=[it("strat1", "Subtract the storm's motion from every gate", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", head="Signs and motion", diagram=KEY40, items=[it("k1", "Base velocity includes the storm's motion", "bullet"),
               it("k2", "Away = + (red) · toward = − (green)", "bullet"), it("k3", "Storm-relative = base − storm motion", "bullet")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Remove the motion", diagram=W40, items=[it("s1", "Storm motion = +30 kt"), it("s2", "5 − 30 = −25 kt (inbound)"),
               it("s3", "55 − 30 = +25 kt (outbound)"), it("s4", "−25 beside +25 → rotation couplet", "answer")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Adding the motion → subtract it", "warn"),
               it("m2", "✗ Dropping the sign → toward the radar is negative", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=TRY40, items=[it("try", "Motion 20 kt toward · gates −45 and +5 kt", "bullet"),
               it("ans1", "−45 − (−20) = −25 kt"), it("ans2", "5 − (−20) = +25 kt → couplet", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Sign the motion · subtract it · find inbound beside outbound", "good")])])

# ---------- mtx-41  radar beam height ----------
RE_KM, KE, MI_KM, FT_KM = 6371.0, 4 / 3, 1.609344, 3280.84
def beam_ft(mi, elev=.5):
    r = mi * MI_KM; R = KE * RE_KM; th = math.radians(elev)
    return (math.sqrt(r * r + R * R + 2 * r * R * math.sin(th)) - R) * FT_KM
def r100(x): return int(round(x / 100) * 100)
check([r100(beam_ft(m)) for m in (20, 100, 80)], [1100, 9600, 6900])
def tilt_curve_ft(mi): r = mi * MI_KM; return r * math.sin(math.radians(.5)) * FT_KM, r * r / (2 * KE * RE_KM) * FT_KM
_t, _c = tilt_curve_ft(100); check(_c > _t, True)
ROT_FT = 5000
BX = lambda mi: 110 + mi * 6.4
BY = lambda ft: 560 - ft * .042
def beam41(marks, shows):
    out = [poly([(BX(0), BY(0)), (BX(120), BY(0)), (BX(120), BY(ROT_FT)), (BX(0), BY(ROT_FT))], "rgba(217,56,74,.10)"),
           lab(BX(118), BY(700), "low-level rotation: below 5,000 ft", 22, RED, "right")]
    out += axes(BX(0), BY(0), BX(120) - BX(0), BY(0) - BY(12000), [(m, f"{m}") for m in range(0, 121, 20)], [(f, f"{f // 1000}k") for f in range(0, 12001, 2000)], BX, BY, "distance from radar (miles)", "beam center (ft)")
    out.append(curve(*[(BX(m), BY(beam_ft(m))) for m in range(0, 121, 2)], color=ACC, w=6))
    for m, sh in zip(marks, shows):
        h = beam_ft(m); col = GOOD if h < ROT_FT else BAD
        out += [wire((BX(m), BY(0)), (BX(m), BY(h)), color=col, w=3, dash=[8, 6], show=sh), circ(BX(m), BY(h), 11, col, stroke=False, show=sh),
                lab(BX(m) + (22 if m < 90 else -16), BY(h) + (22 if m < 90 else -24), f"≈ {r100(h):,} ft", 24, col, "left" if m < 90 else "right", show=sh)]
    return out
W41 = {"w": 900, "h": 660, "parts": beam41((20, 100), (0, 2))}
TRY41 = {"w": 900, "h": 660, "parts": beam41((80,), (1,))}
_E41 = lambda a: (80 + 1200 * math.sin(a), 1500 - 1200 * math.cos(a))       # radar sits on top of the curve
_R41, _TL41 = _E41(0), .03                                                   # beam tilt (exaggerated for the picture)
_BY41 = lambda x: _R41[1] - (x - _R41[0]) * math.tan(_TL41)
_G41 = _E41(.5)
KEY41 = {"w": 900, "h": 460, "parts": [curve(*[_E41(a / 100) for a in range(-6, 63, 2)], color="#8fae6b", w=8), circ(*_R41, 12, INK, stroke=False), lab(_R41[0], _R41[1] + 36, "radar", 22, INK),
         arrow(_R41, (860, _BY41(860)), ACC), lab(640, _BY41(640) - 30, "beam: nearly straight", 26, ACC),
         wire((_G41[0], _G41[1] - 8), (_G41[0], _BY41(_G41[0]) + 8), color=RED, w=3, dash=[8, 6], show=0),
         lab(_G41[0] - 14, (_G41[1] + _BY41(_G41[0])) / 2, "gap grows", 24, RED, "right", show=0), lab(220, 410, "the ground drops away", 26, MUTED, show=0),
         lab(450, 60, "model: earth 4/3 its real size", 26, INK, show=1)]}

video(id="mtx-41", slug="radar-beam-height", level="R", title="Radar Beam Height: Why Far Tornadoes Get Missed",
  topic="how the height of a radar beam grows with distance because of the beam's tilt and the earth's curvature (standard four-thirds earth model), and why low-level rotation far from a radar can be overshot",
  tags=["radar beam height", "Doppler radar", "NEXRAD", "earth curvature", "mesocyclone", "tornado detection", "radar limitations", "storm spotters"],
  lines=[("hook", "Now, a tornado can spin right beneath a radar beam and never show up. How can a radar miss it?"),
         ("q", "Now, here's the problem. A radar scans at its lowest tilt, half a degree. One storm is twenty miles away, another one hundred miles."),
         ("q2", "Each storm has rotation below five thousand feet. Can the beam see it at each distance?"),
         ("strat1", "Here is our strategy. Find the beam's height at each distance. Then compare it with the height of the rotation."),
         ("k1", "Now, key concept one. The radar beam travels nearly straight, but the earth curves away beneath it. So the beam gets higher with distance."),
         ("k2", "Now, key concept two. Air bends the beam slightly downward. Forecasters model this with an earth four thirds its real size."),
         ("k3", "Now, key concept three. Even a tiny half degree tilt adds height. The beam climbs from both the tilt and the curve."),
         ("s1", "Now, step one. At twenty miles, the beam's center is only about eleven hundred feet up."),
         ("s2", "That's well below five thousand feet. The radar sees the rotation."),
         ("s3", "Now, step two. At one hundred miles, the beam's center is nearly ten thousand feet up."),
         ("s4", "That's far above the rotation. The beam overshoots it, and the radar misses the low spin."),
         ("m1", "A common mistake: ignoring the earth's curve. At long range, the curve adds even more height than the tilt."),
         ("m2", "Another one: thinking radar sees everything. Far from the radar, storm spotters on the ground fill the gap."),
         ("try", "Now, your turn. A third storm is eighty miles away, with rotation below five thousand feet. Can the radar see it?"),
         ("pause", PAUSE),
         ("ans1", "At eighty miles, the beam's center is about seven thousand feet up."),
         ("ans2", "That's above the rotation, so the radar likely misses it. Reports from storm spotters really matter here."),
         ("recap", "Now, to recap: beam height grows with distance, from both tilt and curvature. Far from the radar, low rotation hides beneath the beam."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[it("hook", "How can a radar miss a tornado?", "bullet"),
               it("q", "0.5° beam · storms at 20 and 100 miles", "note"), it("q2", "Rotation below 5,000 ft: seen or missed?", "bullet")]),
          dict(from_="strat1", section="STRATEGY", items=[it("strat1", "Beam height at each distance · compare with 5,000 ft", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", head="Why the beam climbs", diagram=KEY41, items=[it("k1", "Beam goes straight · the earth curves away", "bullet"),
               it("k2", "Standard model: earth 4/3 its real size", "bullet"), it("k3", "Height comes from tilt + curvature", "bullet")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Beam height vs distance", diagram=W41, items=[it("s1", "20 mi → ≈ 1,100 ft"), it("s2", "Below 5,000 ft → seen", "good"),
               it("s3", "100 mi → ≈ 9,600 ft"), it("s4", "Above the rotation → missed", "answer")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Ignoring curvature → at 100 mi it adds more than the tilt", "warn"),
               it("m2", "✗ Radar sees everything → spotters fill the gaps", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=TRY41, items=[it("try", "Storm at 80 miles · rotation below 5,000 ft", "bullet"),
               it("ans1", "80 mi → ≈ 6,900 ft"), it("ans2", "Above the rotation → likely missed", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Beam rises with distance · low rotation far away hides below it", "good")])])

# ---------- mtx-42  arrival and lead time ----------
def arrive(dist, mph, start_min=0): return start_min + dist / mph * 60
T0_42, WARN42 = 15 * 60, 15 * 60 + 15
def hm(m): m = round(m); h = m // 60; return f"{(h - 1) % 12 + 1}:{m % 60:02d}"
check([hm(arrive(30, 40, T0_42)), hm(arrive(70, 40, T0_42)), hm(arrive(30, 60, T0_42))], ["3:45", "4:45", "3:30"])
check([round(arrive(d, s, T0_42) - WARN42) for d, s in ((30, 40), (70, 40), (30, 60))], [30, 90, 15])
SX42 = lambda mi: 90 + mi * 10
def map42(shows, gust=False):
    out = [rect(40, 60, 820, 420, None, "#eef3e6", stroke=False, r=12), wire((SX42(0), 90), (SX42(0) - 20, 250), (SX42(0), 450), color=RED, w=12),
           lab(SX42(0), 490, "squall line at 3:00", 24, RED), arrow((SX42(0) + 40, 270), (SX42(0) + 130, 270), RED, "40 mph")]
    for name, d, sh in (("Town A", 30, shows[0]), ("Town B", 70, shows[1])):
        out += [circ(SX42(d), 270, 16, ACC, stroke="#ffffff", lw=3), lab(SX42(d), 230, name, 26, INK), lab(SX42(d), 320, f"{d} mi", 22, MUTED)]
        if sh is not None: out.append(lab(SX42(d), 370, f"arrives {hm(arrive(d, 40, T0_42))}", 24, BAD, show=sh))
    out.append(lab(450, 30, "warning issued at 3:15", 26, INK))
    return out
W42 = {"w": 900, "h": 520, "parts": map42((1, 3))}
TRY42 = {"w": 900, "h": 520, "parts": [p_ for p_ in map42((None, None)) if p_.get("label") != "40 mph"] +
         [arrow((SX42(0) + 50, 400), (SX42(0) + 200, 400), ORNG, "gust front 60 mph"), lab(SX42(30), 430, "arrives 3:30", 24, BAD, show=1)]}
KEY42 = {"w": 900, "h": 400, "parts": [lab(450, 80, "time = distance ÷ speed", 40, ACC), lab(450, 190, "lead time = arrival − warning", 36, INK, show=1),
         lab(450, 300, "gust fronts can race ahead of the rain", 28, ORNG, show=2)]}

video(id="mtx-42", slug="storm-arrival-and-lead-time", level="R", title="When Will the Storm Hit? Arrival and Lead Time",
  topic="computing when a moving squall line and its gust front reach towns from distance and speed, and the warning lead time each town gets",
  tags=["squall line", "storm motion", "warning lead time", "severe thunderstorm warning", "gust front", "storm arrival time", "distance speed time", "severe weather safety"],
  lines=[("hook", "Now, a squall line is racing east. How much warning will two towns get before it hits?"),
         ("q", "Now, here's the problem. At three o'clock, the line is thirty miles west of Town A, and seventy miles west of Town B."),
         ("q2", "It moves east at forty miles per hour. A warning goes out at three fifteen. Find each arrival time and lead time."),
         ("strat1", "Here is our strategy. Divide distance by speed to get travel time. Then subtract the warning time from the arrival time."),
         ("k1", "Now, key concept one. Travel time equals distance divided by speed. Forty miles per hour covers forty miles every hour."),
         ("k2", "Now, key concept two. Lead time is the time between the warning and the storm's arrival."),
         ("k3", "Now, key concept three. Gust fronts often race ahead of the storm, so damaging winds can arrive early."),
         ("s1", "Now, step one. Town A: thirty miles at forty miles per hour is three quarters of an hour. That's forty five minutes."),
         ("s2", "So the line reaches Town A at three forty five. The lead time is thirty minutes."),
         ("s3", "Now, step two. Town B: seventy miles at forty miles per hour is one and three quarter hours."),
         ("s4", "So it reaches Town B at four forty five. The lead time is a full ninety minutes."),
         ("m1", "A common mistake: dividing speed by distance. Always divide distance by speed to get hours."),
         ("m2", "Another one: converting hours wrong. Three quarters of an hour is forty five minutes, not seventy five."),
         ("try", "Now, your turn. A gust front races ahead at sixty miles per hour. When does it reach Town A, and what's the lead time?"),
         ("pause", PAUSE),
         ("ans1", "Thirty miles at sixty miles per hour is half an hour. It arrives at three thirty."),
         ("ans2", "So the lead time is only fifteen minutes, half of what the line itself gives."),
         ("recap", "Now, to recap: divide distance by speed, add that to the start time, then subtract the warning time to get lead time."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[it("hook", "A squall line racing toward two towns", "bullet"),
               it("q", "3:00 · Town A 30 mi · Town B 70 mi · moving 40 mph", "note"), it("q2", "Warning at 3:15 · arrival and lead time?", "bullet")]),
          dict(from_="strat1", section="STRATEGY", items=[it("strat1", "time = distance ÷ speed · lead = arrival − warning", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", head="Timing a storm", diagram=KEY42, items=[it("k1", "time = distance ÷ speed", "bullet"),
               it("k2", "Lead time: warning → arrival", "bullet"), it("k3", "Gust fronts can arrive first", "bullet")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Two towns", diagram=W42, items=[it("s1", "A: 30 ÷ 40 = ¾ h = 45 min"), it("s2", "A: arrives 3:45 · lead 30 min", "good"),
               it("s3", "B: 70 ÷ 40 = 1¾ h"), it("s4", "B: arrives 4:45 · lead 90 min", "answer")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ speed ÷ distance → distance ÷ speed", "warn"),
               it("m2", "✗ ¾ h = 75 min → it's 45 min", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=TRY42, items=[it("try", "Gust front at 60 mph: Town A arrival and lead?", "bullet"),
               it("ans1", "30 ÷ 60 = ½ h → 3:30"), it("ans2", "Lead time 15 min", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "distance ÷ speed · add to start · subtract the warning", "good")])])

# ---------- mtx-43  lake-effect snow ----------
LAKE_T, T850, LE_MIN = 8, -12, 13
check((LAKE_T - T850, LAKE_T - T850 >= LE_MIN), (20, True))
LAKE_LEN, LAKE_WID = 180, 50
LX43 = lambda mi: 90 + mi * 4
LY43 = lambda mi: 250 + mi * 4
def lake43(wind, shows):
    pts = [(LX43(180 / 2 + 90 * math.cos(a / 30 * math.pi)), LY43(25 * math.sin(a / 30 * math.pi))) for a in range(60)]
    out = [rect(20, 40, 860, 520, None, "#eef3e6", stroke=False, r=12), poly(pts, SEA), lab(LX43(90), LY43(0), "Long Lake · 8 °C", 26, "#ffffff"),
           lab(LX43(90), LY43(-36) - 40, "North Town", 24, INK), circ(LX43(90), LY43(-30) - 10, 12, ACC, stroke="#ffffff", lw=3),
           lab(LX43(90), LY43(36) + 50, "South Town", 24, INK), circ(LX43(90), LY43(30) + 10, 12, ACC, stroke="#ffffff", lw=3),
           lab(LX43(190) - 10, LY43(0) - 40, "East Town", 24, INK, "right"), circ(LX43(186), LY43(0), 12, ACC, stroke="#ffffff", lw=3)]
    if wind == "W":
        out += [arrow((LX43(-10), LY43(0)), (LX43(20), LY43(0)), INK, "west wind"), wire((LX43(5), LY43(0) + 70), (LX43(175), LY43(0) + 70), color=ACC, w=4, show=shows[0]),
                lab(LX43(90), LY43(0) + 96, "fetch ≈ 180 miles", 24, ACC, show=shows[0]),
                poly([(LX43(140), LY43(-8)), (LX43(196), LY43(-12)), (LX43(196), LY43(12)), (LX43(140), LY43(8))], "rgba(59,111,216,.35)", show=shows[1]),
                lab(LX43(190) - 10, LY43(0) + 40, "heavy snow", 24, BLUE, "right", show=shows[1])]
    else:
        out += [arrow((LX43(20), LY43(-60)), (LX43(20), LY43(-30)), INK, "north wind"), wire((LX43(40), LY43(-25)), (LX43(40), LY43(25)), color=ACC, w=4, show=shows[0]),
                lab(LX43(40) - 12, LY43(0), "≈ 50 mi", 22, ACC, "right", show=shows[0]),
                poly([(LX43(30), LY43(20)), (LX43(150), LY43(20)), (LX43(150), LY43(42)), (LX43(30), LY43(42))], "rgba(59,111,216,.22)", show=shows[1])]
    out.append(lab(450, 530, "air at 850 hPa (≈ 1,500 m): −12 °C", 24, INK))
    return out
W43 = {"w": 900, "h": 600, "parts": lake43("W", (1, 2))}
TRY43 = {"w": 900, "h": 600, "parts": lake43("N", (1, 2))}
KEY43 = {"w": 900, "h": 420, "parts": [lab(450, 70, "lake − air at 850 hPa ≥ ≈ 13 °C", 34, ACC), lab(450, 170, "fetch: distance the wind crosses water", 30, INK, show=1),
         lab(450, 260, "longer fetch → more heat and moisture", 28, MUTED, show=1), lab(450, 350, "snow falls where the air leaves the lake", 30, BLUE, show=2)]}

video(id="mtx-43", slug="lake-effect-snow-which-town", level="R", title="Lake-Effect Snow: Which Town Gets Buried?",
  topic="deciding where lake-effect snow falls from the lake-to-850 hPa temperature difference, the wind direction, and the fetch across the water",
  tags=["lake effect snow", "fetch", "850 mb temperature", "snow bands", "Great Lakes weather", "winter weather", "snowsquall", "downwind shore"],
  lines=[("hook", "Now, some towns near the Great Lakes get feet of snow from one cold wind, while towns nearby get almost none. Why?"),
         ("q", "Now, here's the problem. A long lake runs west to east. The water is eight degrees Celsius. Air fifteen hundred meters up is minus twelve."),
         ("q2", "A cold wind blows from the west. Which town gets buried: the north, the south, or the east town?"),
         ("strat1", "Here is our strategy. Check if the air is cold enough over the lake. Then follow the wind across the water."),
         ("k1", "Now, key concept one. Lake effect snow needs a big temperature difference, about thirteen degrees or more, between the lake and the air aloft."),
         ("k2", "Now, key concept two. Fetch is the distance the wind travels over water. A longer fetch picks up more heat and moisture."),
         ("k3", "Now, key concept three. The snow falls downwind, on the shore where the air leaves the lake."),
         ("s1", "Now, step one. From eight degrees down to minus twelve is a twenty degree difference. That's well over thirteen, so lake effect snow is likely."),
         ("s2", "Now, step two. A west wind crosses the lake's full length, about one hundred eighty miles. That's a long fetch."),
         ("s3", "Now, step three. The air leaves the lake at its east end. So the east town gets buried."),
         ("s4", "The north and south towns sit beside the band, so they see little snow."),
         ("m1", "A common mistake: picking the upwind shore. Snow falls where the air leaves the lake, not where it arrives."),
         ("m2", "Another one: ignoring fetch. A short trip across the water makes weaker snow bands."),
         ("try", "Now, your turn. Same temperatures, but the wind now blows from the north, straight across the lake's fifty mile width. What happens?"),
         ("pause", PAUSE),
         ("ans1", "Now the south shore is downwind, so the south town gets the snow."),
         ("ans2", "But the fetch is only fifty miles, so the bands are weaker, with less snow than the east town got."),
         ("recap", "Now, to recap: check the temperature difference, follow the wind to the downwind shore, and remember that a longer fetch means heavier snow."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[it("hook", "Feet of snow in one town, none next door", "bullet"),
               it("q", "Lake 8 °C · air at 850 hPa −12 °C", "note"), it("q2", "West wind: which town is buried?", "bullet")]),
          dict(from_="strat1", section="STRATEGY", items=[it("strat1", "Cold enough? · then follow the wind", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", head="Lake-effect ingredients", diagram=KEY43, items=[it("k1", "Lake − air aloft ≥ ≈ 13 °C", "bullet"),
               it("k2", "Longer fetch → more heat and moisture", "bullet"), it("k3", "Snow falls on the downwind shore", "bullet")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Follow the wind", diagram=W43, items=[it("s1", "8 − (−12) = 20 °C ≥ 13 → likely"), it("s2", "West wind: fetch ≈ 180 miles"),
               it("s3", "Air leaves at the east end → East Town buried", "answer"), it("s4", "North and South Towns: little snow")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Upwind shore → snow falls downwind", "warn"),
               it("m2", "✗ Ignoring fetch → short fetch, weaker bands", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=TRY43, items=[it("try", "North wind · fetch ≈ 50 miles: what happens?", "bullet"),
               it("ans1", "South shore is downwind → South Town"), it("ans2", "Shorter fetch → weaker bands, less snow", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "ΔT ≥ 13 °C · downwind shore · longer fetch = heavier snow", "good")])])

# ---------- mtx-44  severe hail sizing ----------
HAIL = [("Pea", .25, "¼"), ("Penny", .75, "¾"), ("Nickel", .875, "⅞"), ("Quarter", 1.0, "1"), ("Half dollar", 1.25, "1¼"), ("Ping pong ball", 1.5, "1½"), ("Golf ball", 1.75, "1¾"), ("Baseball", 2.75, "2¾")]
HZ = {n: s for n, s, _ in HAIL}
SEV_MPH = 58
REP44 = [("hail", "Pea"), ("hail", "Penny"), ("hail", "Quarter"), ("hail", "Golf ball"), ("wind", 55), ("wind", 60)]
REP44T = [("hail", "Nickel"), ("hail", "Half dollar"), ("hail", "Ping pong ball"), ("wind", 58)]
def severe(r): return HZ[r[1]] >= SEV_HAIL if r[0] == "hail" else r[1] >= SEV_MPH
check([severe(r) for r in REP44], [False, False, True, True, False, True]); check([severe(r) for r in REP44T], [False, True, True, True])
HTAB = [["Hail looks like", "Size (in)"]] + [[n, t] for n, _, t in HAIL]
KEY44 = {"w": 900, "h": 640, "parts": [table(120, 10, 330, 62, HTAB, 28), lab(450, 610, "severe: hail ≥ 1 in · gust ≥ 58 mph · any tornado", 26, BAD, show=1)]}
def rep_rows(reps, shows, x0=60, y0=30):
    out = []
    for k, (r, sh) in enumerate(zip(reps, shows)):
        y = y0 + k * 86; txt = f"{r[1]} hail" if r[0] == "hail" else f"{r[1]} mph gust"
        out += [rect(x0, y, 500, 66, txt, "#ffffff", 30, INK, stroke=MUTED, r=8)]
        if sh is not None:
            ok = severe(r); det = f"{[t for n, _, t in HAIL if n == r[1]][0]} in" if r[0] == "hail" else f"{r[1]} mph"
            out += [lab(x0 + 530, y + 33, f"{det}  {'✓ severe' if ok else '✗ no'}", 30, BAD if ok else MUTED, "left", show=sh)]
    return out
W44 = {"w": 900, "h": 560, "parts": rep_rows(REP44, (0, 0, 1, 1, 2, 2))}
TRY44 = {"w": 900, "h": 400, "parts": rep_rows(REP44T, (1, 1, 1, 2))}

video(id="mtx-44", slug="severe-hail-size-reports", level="R", title="Is That Hail Severe? Sizing Storm Reports",
  topic="converting spotter hail reports from everyday objects (pea, penny, quarter, golf ball) into inches and deciding which hail and wind reports meet the National Weather Service severe criteria",
  tags=["hail size", "severe hail", "storm reports", "storm spotter", "severe thunderstorm criteria", "hail chart", "wind gust", "National Weather Service"],
  lines=[("hook", "Now, spotters report hail by comparing it to everyday objects. Which reports make a storm severe?"),
         ("q", "Now, here's the problem. Six reports come in. Four report hail: pea, penny, quarter, and golf ball size."),
         ("q2", "Two report winds: a fifty five mile per hour gust and a sixty mile per hour gust. Which reports are severe?"),
         ("strat1", "Here is our strategy. Turn each hail object into inches, using a size chart. Then compare every report with the severe criteria."),
         ("k1", "Now, key concept one. Spotters compare hail to objects. A pea is a quarter inch. A quarter coin is a full inch."),
         ("k2", "Now, key concept two. Severe hail is one inch or larger. A severe gust is fifty eight miles per hour or more."),
         ("k3", "Now, key concept three. Just one severe report is enough. A tornado also makes any storm severe."),
         ("s1", "Now, step one. Pea hail is a quarter inch, and penny hail is three quarters. Both are too small."),
         ("s2", "Now, step two. Quarter hail is exactly one inch, so it counts. Golf ball hail, at one and three quarters, counts too."),
         ("s3", "Now, step three. Fifty five miles per hour is below fifty eight. Sixty is above it, so that gust counts."),
         ("s4", "So three of the six reports are severe: quarter hail, golf ball hail, and the sixty mile per hour gust."),
         ("m1", "A common mistake: using the old rule. Before twenty ten, penny size hail counted. Now the rule is one inch."),
         ("m2", "Another one: mixing up a quarter inch and a quarter coin. Pea hail is a quarter inch. Quarter hail is one inch."),
         ("try", "Now, your turn. Reports: nickel hail, half dollar hail, ping pong ball hail, and a fifty eight mile per hour gust. Which are severe?"),
         ("pause", PAUSE),
         ("ans1", "Nickel hail is seven eighths of an inch, too small. Half dollar is one and a quarter. Ping pong is one and a half."),
         ("ans2", "Fifty eight miles per hour meets the rule exactly. So three of the four reports are severe."),
         ("recap", "Now, to recap: convert objects to inches, then check hail against one inch and gusts against fifty eight miles per hour."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[it("hook", "Hail reported as everyday objects", "bullet"),
               it("q", "Hail: pea · penny · quarter · golf ball", "note"), it("q2", "Gusts: 55 mph · 60 mph · which are severe?", "bullet")]),
          dict(from_="strat1", section="STRATEGY", items=[it("strat1", "Objects → inches · compare with the criteria", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", head="Hail size chart", diagram=KEY44, items=[it("k1", "Pea ¼ in · quarter coin 1 in", "bullet"),
               it("k2", "Severe: hail ≥ 1 in · gust ≥ 58 mph", "bullet"), it("k3", "One severe report is enough · tornado = severe", "bullet")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Check each report", diagram=W44, items=[it("s1", "Pea ¼ · penny ¾ → too small"), it("s2", "Quarter 1 · golf ball 1¾ → severe"),
               it("s3", "55 mph no · 60 mph yes"), it("s4", "3 of 6 severe", "answer")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Old ¾ in rule → 1 in since 2010", "warn"),
               it("m2", "✗ Quarter inch ≠ quarter coin (1 in)", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=TRY44, items=[it("try", "Nickel · half dollar · ping pong · 58 mph gust", "bullet"),
               it("ans1", "Nickel ⅞ no · half dollar 1¼ · ping pong 1½ yes"), it("ans2", "58 mph meets it · 3 of 4 severe", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Objects → inches · hail ≥ 1 in · gust ≥ 58 mph", "good")])])

# ---------- mtx-45  hurricane track math ----------
MI_DEG = 69
def track(lat1, lat2, hrs, coast):
    d = (lat2 - lat1) * MI_DEG; v = d / hrs; rem = (coast - lat2) * MI_DEG
    return round(d, 1), round(v, 2), round(rem, 1), round(rem / v, 2)
check(track(24.0, 25.5, 6, 28.5), (103.5, 17.25, 207.0, 12.0))
check(track(20.0, 20.8, 6, 23.2), (55.2, 9.2, 165.6, 18.0))
check(round(math.cos(math.radians(45)) * MI_DEG), 49)
LY45 = lambda lat: 560 - (lat - 23) * 80
def grid45(fixes, coast, labels, shows, land_show, lat0=23, lat1=29.5):
    ly = lambda lat: 560 - (lat - lat0) * 500 / (lat1 - lat0)
    out = [rect(150, ly(lat1), 600, ly(lat0) - ly(lat1), None, "#eaf2fb", stroke=False, r=.01), poly([(150, ly(lat1)), (750, ly(lat1)), (750, ly(coast)), (150, ly(coast))], "#e8efe0"),
           wire((150, ly(coast)), (750, ly(coast)), color="#8a6f3d", w=5), lab(760, ly(coast), f"coast {coast}°N", 22, "#8a6f3d", "left")]
    for la in range(math.ceil(lat0), int(lat1) + 1):
        out += [wire((150, ly(la)), (750, ly(la)), color="#c9c3d8", w=1.5, dash=[6, 6]), lab(140, ly(la), f"{la}°N", 20, MUTED, "right")]
    for (la, t), sh in zip(fixes, labels):
        out += [circ(450, ly(la), 14, RED, stroke="#ffffff", lw=3), lab(475, ly(la), f"{la:.1f}°N · {t}", 24, INK, "left")]
    out += [arrow((450, ly(fixes[0][0]) - 16), (450, ly(fixes[1][0]) + 16), RED, show=shows[0]),
            wire((450, ly(fixes[1][0]) - 16), (450, ly(coast) + 6), color=RED, w=4, dash=[10, 8], show=shows[1]), circ(450, ly(coast), 12, BAD, stroke=False, show=land_show)]
    return out
W45 = {"w": 900, "h": 600, "parts": grid45([(24.0, "noon"), (25.5, "6 PM")], 28.5, (0, 0), (0, 2), 3) + [lab(470, 120, "landfall ≈ 6 AM", 26, BAD, "left", show=3)]}
TRY45 = {"w": 900, "h": 600, "parts": grid45([(20.0, "midnight"), (20.8, "6 AM")], 23.2, (0, 0), (None, None), 2, 19.5, 24) + [lab(470, 90, "landfall ≈ midnight", 26, BAD, "left", show=2)]}
KEY45 = {"w": 900, "h": 400, "parts": [lab(450, 80, "1° of latitude ≈ 69 miles", 40, ACC), lab(450, 180, "speed = distance ÷ hours between fixes", 32, INK, show=1),
         lab(450, 280, "latitude up = moving north", 30, MUTED, show=2)]}

video(id="mtx-45", slug="hurricane-track-math", level="R", title="Hurricane Track Math: Speed and Landfall Time",
  topic="using six-hourly hurricane center fixes in latitude to find forward speed and direction (one degree of latitude is about 69 miles) and estimate the landfall time",
  tags=["hurricane track", "forward speed", "latitude", "landfall", "hurricane forecasting", "best track", "tropical cyclone", "storm motion"],
  lines=[("hook", "Now, forecasters fix a hurricane's position every six hours. With just two fixes, you can estimate when it will make landfall."),
         ("q", "Now, here's the problem. At noon, the center is at twenty four point zero north. At six PM, it's at twenty five point five north."),
         ("q2", "The longitude stays the same. The coast lies at twenty eight point five north. Find the speed, direction, and landfall time."),
         ("strat1", "Here is our strategy. Turn the change in latitude into miles. Divide by six hours. Then use that speed to reach the coast."),
         ("k1", "Now, key concept one. One degree of latitude is about sixty nine miles, anywhere on Earth."),
         ("k2", "Now, key concept two. Forward speed is the distance moved, divided by the time between fixes. Fixes are often six hours apart."),
         ("k3", "Now, key concept three. Latitude going up means moving north. Longitude staying the same means no east or west motion."),
         ("s1", "Now, step one. Twenty five point five minus twenty four is one point five degrees, straight north."),
         ("s2", "Now, step two. One point five times sixty nine is about one hundred four miles in six hours. That's about seventeen miles per hour."),
         ("s3", "Now, step three. The coast is three more degrees north. That's about two hundred seven miles."),
         ("s4", "Two hundred seven miles at about seventeen miles per hour takes about twelve hours. Landfall comes around six AM."),
         ("m1", "A common mistake: forgetting the time between fixes. One hundred four miles is per six hours, not per hour."),
         ("m2", "Another one: using sixty nine miles for longitude. Degrees of longitude shrink as you go toward the poles."),
         ("try", "Now, your turn. At midnight, it's at twenty point zero north. At six AM, twenty point eight. The coast is at twenty three point two."),
         ("pause", PAUSE),
         ("ans1", "Point eight degrees is about fifty five miles in six hours. That's about nine miles per hour."),
         ("ans2", "Two point four more degrees is about one hundred sixty six miles. That takes about eighteen hours, so landfall comes near midnight."),
         ("recap", "Now, to recap: degrees times sixty nine gives miles. Divide by the hours between fixes. Then divide the distance left by that speed."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[it("hook", "Two fixes → a landfall estimate", "bullet"),
               it("q", "Noon 24.0°N · 6 PM 25.5°N · same longitude", "note"), it("q2", "Coast 28.5°N · speed, direction, landfall?", "bullet")]),
          dict(from_="strat1", section="STRATEGY", items=[it("strat1", "Degrees → miles · ÷ 6 h · distance left ÷ speed", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", head="Track math", diagram=KEY45, items=[it("k1", "1° latitude ≈ 69 miles", "bullet"),
               it("k2", "speed = distance ÷ time between fixes", "bullet"), it("k3", "Latitude up = north", "bullet")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Speed, then landfall", diagram=W45, items=[it("s1", "25.5 − 24.0 = 1.5° north"), it("s2", "1.5 × 69 ≈ 104 mi in 6 h ≈ 17 mph"),
               it("s3", "3.0° to the coast ≈ 207 mi"), it("s4", "207 ÷ 17.25 ≈ 12 h → landfall ≈ 6 AM", "answer")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ 104 mph → it's 104 miles per 6 hours", "warn"),
               it("m2", "✗ 69 miles for longitude → it shrinks toward the poles", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=TRY45, items=[it("try", "Midnight 20.0°N · 6 AM 20.8°N · coast 23.2°N", "bullet"),
               it("ans1", "0.8 × 69 ≈ 55 mi ÷ 6 h ≈ 9 mph"), it("ans2", "2.4° ≈ 166 mi → ≈ 18 h → near midnight", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Degrees × 69 · ÷ hours · distance left ÷ speed", "good")])])

# ---------- mtx-46  station model pressure and gradient ----------
def decode_p(code): n = int(code); return (900 if n >= 500 else 1000) + n / 10
check([decode_p(c) for c in ("228", "172", "056", "962", "132", "985", "004", "899")], [1022.8, 1017.2, 1005.6, 996.2, 1013.2, 998.5, 1000.4, 989.9])
ST46 = [("Inland", "228"), ("Hills", "172"), ("Coast", "056"), ("Buoy", "962")]
P46 = [decode_p(c) for _, c in ST46]
D46 = [round(a - b, 1) for a, b in zip(P46, P46[1:])]
check(D46, [5.6, 11.6, 9.4]); check(D46.index(max(D46)), 1)
def station(x, y, name, code, dec=None, dshow=None):
    out = [circ(x, y, 22, "#ffffff", stroke=INK, lw=4), lab(x, y - 50, code, 32, INK), lab(x, y + 48, name, 24, MUTED)]
    if dec: out.append(lab(x, y + 88, f"{dec:.1f} mb", 26, ACC, show=dshow))
    return out
SX46 = lambda k: 110 + k * 220
W46 = {"w": 900, "h": 600, "parts": [rect(20, 40, 640, 480, None, "#e8efe0", stroke=False, r=12), rect(660, 40, 220, 480, None, "#cfe3f7", stroke=False, r=12),
       lab(770, 80, "nor'easter offshore", 22, BLUE), lab(340, 560, "stations 100 miles apart", 24, MUTED)] +
       sum([station(SX46(k), 200, n, c, p, 0 if k < 2 else 1) for k, ((n, c), p) in enumerate(zip(ST46, P46))], []) +
       sum([[lab((SX46(k) + SX46(k + 1)) / 2, 380, f"−{d}", 30, BAD if k == 1 else INK, show=2)] for k, d in enumerate(D46)], []) +
       [wire((SX46(1) + 30, 420), (SX46(2) - 30, 420), color=BAD, w=6, show=3), lab((SX46(1) + SX46(2)) / 2, 460, "tightest · strongest wind", 26, BAD, show=3)]}
TRY46 = {"w": 900, "h": 420, "parts": station(260, 200, "Station E", "004", 1000.4, 1) + station(600, 200, "Station F", "899", 989.9, 2)}
KEY46 = {"w": 900, "h": 420, "parts": [table(110, 10, 230, 70, [["Code", "Rule", "Pressure"], ["132", "starts < 5 → 10__", "1013.2 mb"], ["985", "starts ≥ 5 → 9__", "998.5 mb"]], 28),
         lab(450, 300, "bigger change over the same distance → stronger wind", 28, BAD, show=2)]}

video(id="mtx-46", slug="station-model-pressure-gradient", level="R", title="Decode Station Pressures: Where Is the Wind Strongest?",
  topic="decoding three-digit sea level pressure codes from station models (adding 9 or 10 and the decimal) and finding the tightest pressure gradient and strongest winds around a nor'easter",
  tags=["station model", "sea level pressure", "pressure gradient", "nor'easter", "weather map", "millibars", "isobars", "surface observations"],
  lines=[("hook", "Now, a nor'easter is spinning off the coast. Station reports can show exactly where the wind will howl."),
         ("q", "Now, here's the problem. Four stations, one hundred miles apart, report pressures: two two eight, one seven two, zero five six, and nine six two."),
         ("q2", "Decode each pressure. Where is the pressure gradient tightest, with the strongest winds?"),
         ("strat1", "Here is our strategy. Decode each three digit code into millibars. Then find the biggest change between neighbors."),
         ("k1", "Now, key concept one. Station models drop the leading nine or ten, and the decimal point, from the sea level pressure."),
         ("k2", "Now, key concept two. If the code starts with five or more, put nine in front. Otherwise, put ten. Then add the decimal."),
         ("k3", "Now, key concept three. A bigger pressure change over the same distance means a tighter gradient and stronger wind."),
         ("s1", "Now, step one. Two two eight is ten twenty two point eight. One seven two is ten seventeen point two."),
         ("s2", "Zero five six is ten oh five point six. Nine six two starts with nine, so it's nine ninety six point two."),
         ("s3", "Now, step two. The changes are five point six, eleven point six, and nine point four millibars."),
         ("s4", "The biggest drop, eleven point six, is between the hills and the coast. That's where the winds are strongest."),
         ("m1", "A common mistake: putting ten in front of nine six two. One thousand ninety six millibars would be a record high, not a nor'easter."),
         ("m2", "Another one: forgetting the decimal. Two two eight means ten twenty two point eight, not twelve twenty eight."),
         ("try", "Now, your turn. Decode two more codes: zero zero four, and eight nine nine."),
         ("pause", PAUSE),
         ("ans1", "Zero zero four starts below five, so put ten in front. That's one thousand point four millibars."),
         ("ans2", "Eight nine nine starts above five, so put nine in front. That's nine eighty nine point nine millibars."),
         ("recap", "Now, to recap: add nine or ten in front, place the decimal, then find the biggest change between stations for the strongest winds."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[it("hook", "Where will the nor'easter's wind howl?", "bullet"),
               it("q", "Codes 228 · 172 · 056 · 962 · 100 mi apart", "note"), it("q2", "Decode · find the tightest gradient", "bullet")]),
          dict(from_="strat1", section="STRATEGY", items=[it("strat1", "Decode to mb · biggest change between neighbors", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", head="Coded pressure", diagram=KEY46, items=[it("k1", "Code drops the leading 9 or 10 and the decimal", "bullet"),
               it("k2", "Starts ≥ 5 → 9__ · otherwise → 10__", "bullet"), it("k3", "Bigger change per distance → stronger wind", "bullet")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Decode and compare", diagram=W46, items=[it("s1", "228 → 1022.8 · 172 → 1017.2"), it("s2", "056 → 1005.6 · 962 → 996.2"),
               it("s3", "Changes: 5.6 · 11.6 · 9.4 mb"), it("s4", "Hills → coast: tightest, strongest wind", "answer")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ 962 → 1096.2 → it's 996.2", "warn"),
               it("m2", "✗ Forgetting the decimal → 228 is 1022.8", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=TRY46, items=[it("try", "Decode 004 and 899", "bullet"),
               it("ans1", "004 → 1000.4 mb"), it("ans2", "899 → 989.9 mb", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "9 or 10 in front · decimal · biggest change = strongest wind", "good")])])

# ---------- mtx-47  historic hurricanes compared ----------
# Figures from NHC Tropical Cyclone Reports (checked Dec 2026):
#  Andrew (1992, 2005 addendum): FL landfall 24 Aug 0905 UTC, 145 kt, 922 mb, Cat 5; peak storm tide 16.9 ft (Biscayne Bay, MSL).
#  Katrina (2005): Buras LA 29 Aug 1110 UTC, 110 kt, 920 mb, Cat 3; surge high-water mark 27.8 ft at Pass Christian MS.
#  Sandy (2012): post-tropical landfall near Brigantine NJ, 70 kt, 945 mb; surge 12.65 ft at Kings Point NY;
#    tropical-storm-force wind diameter about 870 n mi; effects enhanced by the fall full-moon tides.
H47 = [("Andrew", 1992, "Cat 5 · S. Florida", 145, 922, 16.9, "storm tide"), ("Katrina", 2005, "Cat 3 · Louisiana", 110, 920, 27.8, "surge (MS)"),
       ("Sandy", 2012, "post-tropical · N.J.", 70, 945, 12.65, "surge (N.Y.)")]
def mph5(kt): return int(round(kt * KT_MPH / 5) * 5)
check([mph5(k) for _, _, _, k, _, _, _ in H47], [165, 125, 80]); check([round(s) for *_, s, _ in H47], [17, 28, 13])
check(round(870 * KT_MPH, -2), 1000.0)
check([n for n, *_ in sorted(H47, key=lambda h: h[4])], ["Katrina", "Andrew", "Sandy"])
T47 = [["Storm", "Landfall", "Wind", "Pressure", "Peak water"]] + [[f"{n} {y}", l, f"{mph5(k)} mph", f"{p} mb", f"≈ {round(s)} ft"] for n, y, l, k, p, s, _ in H47]
T47[1][1], T47[2][1], T47[3][1] = "Cat 5 · Fla.", "Cat 3 · La.", "post-trop. · N.J."
def tab47(**kw): return table(10, 20, 176, 72, T47, 22, **kw)
W47 = {"w": 900, "h": 560, "parts": [tab47(), lab(450, 340, "Andrew: storm tide · Katrina, Sandy: surge · NHC reports", 20, MUTED),
       lab(450, 410, "Sandy's gale-force winds ≈ 1,000 miles across", 30, BAD, show=3), lab(450, 470, "+ full-moon high tides · crowded coast", 28, BAD, show=4)]}
TRY47 = {"w": 900, "h": 560, "parts": [tab47(), lab(450, 400, "lowest → highest: Katrina 920 · Andrew 922 · Sandy 945", 28, ACC, show=1)]}
KEY47 = {"w": 900, "h": 400, "parts": [lab(450, 70, "category = peak wind only", 36, ACC), lab(450, 170, "surge also depends on size, fetch, and tide", 30, INK, show=1),
         lab(450, 270, "lower pressure ≠ always stronger winds", 30, MUTED, show=0)]}

video(id="mtx-47", slug="andrew-katrina-sandy-compared", level="R", title="Andrew, Katrina, Sandy: Why Size Mattered",
  topic="comparing Hurricanes Andrew (1992), Katrina (2005) and Sandy (2012) using landfall wind, central pressure and peak storm surge from the National Hurricane Center's Tropical Cyclone Reports, and why Sandy's huge wind field made its surge so damaging",
  tags=["Hurricane Andrew", "Hurricane Katrina", "Hurricane Sandy", "storm surge", "hurricane size", "central pressure", "Saffir-Simpson scale", "historic hurricanes"],
  lines=[("hook", "Now, three famous storms: Andrew, Katrina, and Sandy. The weakest winds didn't mean the smallest disaster."),
         ("q", "Now, here's the problem. This table lists each storm's landfall winds, central pressure, and peak water rise, from Hurricane Center reports."),
         ("q2", "Sandy's winds were the weakest. Why was its storm surge still so damaging?"),
         ("strat1", "Here is our strategy. Compare the columns. Then look for what the wind speed column doesn't show."),
         ("k1", "Now, key concept one. Lower central pressure usually means a stronger storm, but not always the strongest winds at landfall."),
         ("k2", "Now, key concept two. Surge depends on more than wind speed: the storm's size, how far wind blows over water, and the tide."),
         ("k3", "Now, key concept three. The category measures only peak wind. It says nothing about how big the storm is."),
         ("s1", "Now, step one. Andrew had the strongest winds, about one hundred sixty five miles per hour, and a storm tide near seventeen feet."),
         ("s2", "Katrina hit Louisiana as a category three, but with the lowest pressure. Its surge reached about twenty eight feet in Mississippi."),
         ("s3", "Sandy had only about eighty mile per hour winds, yet its surge reached about thirteen feet in New York."),
         ("s4", "Now, step two. Sandy's gale force winds spread about a thousand miles across. That huge wind field pushed water over a vast area."),
         ("s5", "It also arrived during full moon high tides, and struck a crowded coast. Size and timing mattered more than wind speed."),
         ("m1", "A common mistake: judging a storm by category alone. Sandy was no longer officially a hurricane at landfall, yet it was devastating."),
         ("m2", "Another one: thinking the lowest pressure means the strongest winds. Katrina had lower pressure than Andrew, but weaker winds."),
         ("try", "Now, your turn. Rank the three storms by central pressure, from lowest to highest."),
         ("pause", PAUSE),
         ("ans1", "Katrina was lowest, at nine hundred twenty millibars. Andrew was next, at nine hundred twenty two."),
         ("ans2", "Sandy was highest, at nine hundred forty five millibars."),
         ("recap", "Now, to recap: wind sets the category, but size, fetch, and tide drive the surge. Read every column before judging a storm."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[it("hook", "Andrew · Katrina · Sandy", "bullet"),
               it("q", "Landfall wind · pressure · peak water (NHC reports)", "note"), it("q2", "Weakest winds, yet a damaging surge: why?", "bullet")]),
          dict(from_="strat1", section="STRATEGY", items=[it("strat1", "Compare columns · find what wind speed misses", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", head="What drives surge", diagram=KEY47, items=[it("k1", "Lower pressure ≠ always the strongest winds", "bullet"),
               it("k2", "Surge: size · fetch · tide, not just wind", "bullet"), it("k3", "Category = peak wind only", "bullet")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Read the table", diagram=W47, items=[it("s1", "Andrew: 165 mph · ≈ 17 ft"), it("s2", "Katrina: Cat 3 · 920 mb · ≈ 28 ft"),
               it("s3", "Sandy: 80 mph · ≈ 13 ft"), it("s4", "Sandy: winds ≈ 1,000 miles across"), it("s5", "Size + tides + crowded coast", "answer")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Category alone → Sandy was no longer officially a hurricane", "warn"),
               it("m2", "✗ Lowest pressure = strongest wind → Katrina vs Andrew", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=TRY47, items=[it("try", "Rank by central pressure, lowest first", "bullet"),
               it("ans1", "Katrina 920 · Andrew 922"), it("ans2", "Sandy 945", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Wind sets the category · size, fetch, tide drive surge", "good")])])

# ---------- mtx-48  river hydrograph ----------
def gam(s, tp, k): return 0.0 if s <= 0 else (s / tp) ** k * math.exp(k * (1 - s / tp))
def hydro(t0, tp, k, base, A): return lambda t: base + A * gam(t - t0, tp, k)
def crossings(f, fs, t_end=72):
    ts = [i / 100 for i in range(int(t_end * 100))]; v = [f(t) for t in ts]
    up = next(t for t, x in zip(ts, v) if x >= fs); dn = next(t for t, x in zip(ts, v) if t > up and x < fs); return up, dn
RURAL, URBAN, TRYH = hydro(6, 24, 7.8, 8, 14), hydro(6, 4, 2, 8, 11), hydro(3, 12, 2.6, 7, 11)
FS48, FS48T = 16, 15
_ru, _rd = crossings(RURAL, FS48); _uu, _ud = crossings(URBAN, FS48); _tu, _td = crossings(TRYH, FS48T)
check((round(_ru), round(_rd), round(_rd - _ru)), (22, 40, 18)); check((round(RURAL(30)), 30 - 6), (22, 24))
check((round(URBAN(10)), 10 - 6, round(_ud - _uu)), (19, 4, 5)); check((round(_tu), round(_td), round(TRYH(15)), 15 - 3), (10, 22, 18, 12))
HX48 = lambda h: 110 + h * 13.5
HY48 = lambda ft: 540 - ft * 18
def hyd48(curves, fs, marks, rain_h, tmax=54):
    out = axes(HX48(0), HY48(0), HX48(tmax) - HX48(0), HY48(0) - HY48(24), [(h, f"{h}") for h in range(0, tmax + 1, 6)], [(f, f"{f}") for f in range(0, 25, 4)], HX48, HY48, "hours", "river stage (ft)")
    out += [rect(HX48(rain_h - 1.5), HY48(24), HX48(3) - HX48(0), 40, None, BLUE, stroke=False, r=.01), lab(HX48(rain_h) + 30, HY48(24) + 20, "rain peak", 20, BLUE, "left"),
            wire((HX48(0), HY48(fs)), (HX48(tmax), HY48(fs)), color=BAD, w=3, dash=[10, 8]), lab(HX48(tmax), HY48(fs) - 16, f"flood stage {fs} ft", 20, BAD, "right")]
    for f, col, name, sh in curves:
        out.append(curve(*[(HX48(t / 2), HY48(f(t / 2))) for t in range(0, tmax * 2 + 1)], color=col, w=6, show=sh))
        if name: out.append(lab(HX48(tmax) - 4, HY48(f(tmax)) - 18, name, 22, col, "right", show=sh))
    return out + marks
W48 = {"w": 900, "h": 640, "parts": hyd48([(RURAL, ACC, "rural river", None), (URBAN, ORNG, "", 4)], FS48,
       [circ(HX48(30), HY48(22), 10, ACC, stroke=False, show=0), lab(HX48(30), HY48(22) - 26, "crest 22 ft · hour 30", 22, ACC, show=0),
        wire((HX48(6), HY48(3)), (HX48(30), HY48(3)), color=INK, w=3, show=1), lab(HX48(18), HY48(3) - 18, "lag 24 h", 22, INK, show=1),
        wire((HX48(30), HY48(3)), (HX48(30), HY48(22)), color=INK, w=2, dash=[6, 6], show=1), wire((HX48(6), HY48(3)), (HX48(6), HY48(23)), color=INK, w=2, dash=[6, 6], show=1),
        circ(HX48(22), HY48(16), 9, BAD, stroke=False, show=2), circ(HX48(40), HY48(16), 9, BAD, stroke=False, show=2), lab(HX48(36), HY48(16) + 30, "18 h above", 22, BAD, show=3),
        lab(HX48(53), HY48(5.5), "urban: fast up, fast down", 22, ORNG, "right", show=4)], 6)}
TRY48 = {"w": 900, "h": 640, "parts": hyd48([(TRYH, ACC, "", None)], FS48T, [lab(HX48(15), HY48(18) - 24, "crest", 22, ACC),
         wire((HX48(3), HY48(3)), (HX48(15), HY48(3)), color=INK, w=3, show=1), lab(HX48(9), HY48(3) - 16, "lag 12 h", 22, INK, show=1),
         wire((HX48(15), HY48(3)), (HX48(15), HY48(18)), color=INK, w=2, dash=[6, 6], show=1), wire((HX48(3), HY48(3)), (HX48(3), HY48(23)), color=INK, w=2, dash=[6, 6], show=1),
         circ(HX48(10), HY48(15), 9, BAD, stroke=False, show=2), circ(HX48(22), HY48(15), 9, BAD, stroke=False, show=2), lab(HX48(16), HY48(15) + 30, "≈ 12 h above", 22, BAD, show=2)], 3, 48)}
KEY48 = {"w": 900, "h": 420, "parts": [lab(450, 70, "stage = river height · crest = highest point", 30, ACC), lab(450, 170, "lag time = rain peak → crest", 32, INK, show=1),
         lab(450, 270, "urban: flashy · rural: slow and long", 30, ORNG, show=2)]}

video(id="mtx-48", slug="read-a-river-hydrograph", level="R", title="Read a River Hydrograph: Lag Time and Flood Hours",
  topic="reading a river hydrograph to find the crest, the lag time after peak rainfall, and the hours above flood stage, and why urban streams rise and fall faster than rural rivers (as in the Midwest's Great Flood of 1993)",
  tags=["hydrograph", "river flooding", "flood stage", "lag time", "river crest", "urban flooding", "Great Flood of 1993", "flash flood"],
  lines=[("hook", "Now, in the summer of nineteen ninety three, Midwest rivers stayed above flood stage for weeks. A hydrograph shows how a flood rises and falls."),
         ("q", "Now, here's the problem. Heavy rain peaks at hour six. A rural river's height is graphed for two days. Flood stage is sixteen feet."),
         ("q2", "Find the lag time, the peak height, and how many hours the river stays above flood stage."),
         ("strat1", "Here is our strategy. Read the crest from the graph. Then find where the curve crosses the flood line going up and coming down."),
         ("k1", "Now, key concept one. A hydrograph plots river height, called stage, over time. The highest point is the crest."),
         ("k2", "Now, key concept two. Lag time is the gap between the rain's peak and the river's crest."),
         ("k3", "Now, key concept three. Pavement sends water to streams fast. Urban streams rise and fall quickly. Rural rivers respond slowly."),
         ("s1", "Now, step one. The river crests at hour thirty, at twenty two feet."),
         ("s2", "Now, step two. Thirty minus six gives a lag time of twenty four hours."),
         ("s3", "Now, step three. The curve crosses sixteen feet at hour twenty two going up, and at hour forty coming down."),
         ("s4", "So the river stays above flood stage for about eighteen hours."),
         ("s5", "Compare an urban stream. It crests just four hours after the rain, but stays above flood stage only about five hours."),
         ("m1", "A common mistake: measuring lag from when the rain starts. Lag runs from the rain's peak to the river's crest."),
         ("m2", "Another one: reading the crest time as the flood's length. Duration runs between the two flood stage crossings."),
         ("try", "Now, your turn. Rain peaks at hour three. This river crests at hour fifteen, above a fifteen foot flood stage. Find the lag and duration."),
         ("pause", PAUSE),
         ("ans1", "Fifteen minus three gives a lag time of twelve hours."),
         ("ans2", "The curve stays above fifteen feet from about hour ten to hour twenty two. That's about twelve hours."),
         ("recap", "Now, to recap: find the crest, measure lag from the rain's peak, and time the flood between the two flood stage crossings."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[it("hook", "1993: Midwest rivers flooded for weeks", "bullet"),
               it("q", "Rain peaks at hour 6 · flood stage 16 ft", "note"), it("q2", "Lag time · peak · hours above flood stage?", "bullet")]),
          dict(from_="strat1", section="STRATEGY", items=[it("strat1", "Read the crest · find both flood-line crossings", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", head="Reading a hydrograph", diagram=KEY48, items=[it("k1", "Stage = river height · crest = highest", "bullet"),
               it("k2", "Lag = rain peak → crest", "bullet"), it("k3", "Urban: flashy · rural: slow", "bullet")]),
          dict(from_="s1", section="WORKED SOLUTION", head="The rural river", diagram=W48, items=[it("s1", "Crest: 22 ft at hour 30"), it("s2", "Lag: 30 − 6 = 24 h"),
               it("s3", "Crosses 16 ft at hours 22 and 40"), it("s4", "≈ 18 hours above flood stage", "answer"), it("s5", "Urban: lag ≈ 4 h · above ≈ 5 h")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Lag from rain start → from rain peak", "warn"),
               it("m2", "✗ Crest time as duration → use the two crossings", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=TRY48, items=[it("try", "Rain peak hour 3 · crest hour 15 · flood stage 15 ft", "bullet"),
               it("ans1", "Lag: 15 − 3 = 12 h"), it("ans2", "Above from hour 10 to 22 ≈ 12 h", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Crest · lag from rain peak · time between crossings", "good")])])

# ---------- writer ----------
def lint(V):
    for i, s in V["lines"]:
        n = len(s.split()); assert n <= 25, (V["id"], i, n, s)
        assert not re.search(r"[0-9%=×÷/<>+]", s), (V["id"], i, s)
    assert len(V["title"]) <= (58 if V["level"] == "R" else 50), (V["id"], len(V["title"]))   # room left by the level suffix
def write(V):
    lint(V)
    d = ROOT / f"{V['id']}-{V['slug']}"; d.mkdir(exist_ok=True)
    ids = [i for i, _ in V["lines"]]; assert len(ids) == len(set(ids)), ids
    lines = [{"id": i, "text": s} | ({"after": 5.0} if i == "pause" else {}) for i, s in V["lines"]]
    (d / "script.json").write_text(json.dumps({"title": V["title"], "size": [1920, 1080], "lead": 0.6, "gap": 0.5, "tail": 2.5, "lines": lines}, ensure_ascii=False, indent=1))
    scenes = []
    for s in V["scenes"]:
        s = dict(s); s["from"] = s.pop("from_"); assert s["from"] in ids, s["from"]
        for x in s.get("items", []): assert x["at"] in ids, (V["id"], x["at"])
        if "diagram" in s:
            for p in s["diagram"]["parts"]:
                for key in ("show", "hide"):
                    if p.get(key) is not None: assert p[key] < len(s["items"]), (V["id"], s["from"], key, p[key])
        scenes.append(s)
    les = {"title": V["title"], "tag": "METEOROLOGY  ·  STEP BY STEP",
           "cta": {"top": "Practice more Meteorology", "big": "STORM SPOTTER ACADEMY", "sub": "Free weather training game · no sign-up"}, "scenes": scenes}
    (d / "lesson.js").write_text("window.LESSON = " + json.dumps(les, ensure_ascii=False, indent=1, default=float) + ";\n")
    (d / "animation.html").write_text(HEAD.format(title=V["title"]))
    desc = (f"Science Olympiad, Division B, Meteorology · {V['topic']}.\n\n"
            "CHAPTERS (filled in after rendering)\n\n"
            "The challenge, the overall strategy, the key concepts, an animated worked solution, common mistakes, and a new problem to try yourself.\n\n" + LINK +
            "Original practice problem. Not affiliated with or endorsed by Science Olympiad, Inc.\n\n"
            "Narration is an AI voice clone of Helen's own voice.\n\n#Meteorology #Weather #ScienceOlympiad #EarthScience")
    tags = V["tags"] + ["meteorology", "weather", "severe weather", "Science Olympiad", "Division B", "Storm Spotter Academy"]
    y = label(d.name, {"title": f"{V['title']} | Science Olympiad Div B Meteorology", "description": desc, "tags": tags, "categoryId": "27", "containsSyntheticMedia": True})
    assert "SciOly 2027" in y["title"] and "…" not in y["title"], y["title"]; check_brackets(y)
    (d / "youtube.json").write_text(json.dumps(y, ensure_ascii=False, indent=2) + "\n")
    return d

if __name__ == "__main__":
    want = sys.argv[1:]
    for V in VIDS:
        if want and not any(V["id"].startswith(w) for w in want): continue
        d = write(V); print(d.name, len(V["lines"]), "lines", sum(len(t.split()) for _, t in V["lines"]), "words")
