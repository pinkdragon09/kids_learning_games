"""Generate ten more landscape step-by-step explainers, drawn by tools/lesson-kit.js:

  apx-01..05  Anatomy & Physiology (respiratory, digestive and immune systems)
  mtx-01..04  Meteorology
  hdx-13      Heredity: chi-square on a dihybrid cross

Same format as make_xpl.py (whose write() they use): the purpose first (THE CHALLENGE or
WHAT WE'LL LEARN), then key ideas, a step-by-step worked solution, common mistakes, a
"your turn" pause that shows only the setup, the answer, and a recap. Every number is checked below.
usage: make_xpl2.py   (then: run_clc.py --pre apx / mtx / hdx, clcx_chapters.py apx / mtx / hdx)
"""
import math
from make_hdx import it, check, wire, lab, rect, arrow, circ, kw_, INK, MUTED, ACC, GOOD, BAD, SOFT
from make_xpl import EVENTS, PAUSE, write

BLUE, GREY, WHITE = "#3b6fd8", "#c9c4d6", "#ffffff"
LESSONS = []
def lesson(**d): LESSONS.append(d); return d
def curve(pts, color=ACC, dash=None, w=7, **kw): return kw_({"k": "curve", "pts": [list(p) for p in pts], "color": color, "dash": dash, "w": w}, kw)
def dot(x, y, r=11, color=INK, **kw): return kw_({"k": "dot", "at": [x, y], "r": r, "color": color}, kw)
def chart(x0, y0, w, h, xmax, ymax, xt, yt, xl, yl, xmin=0, ymin=0):
    """Axes with ticks; returns (P, parts) where P(x, y) maps data to diagram pixels."""
    P = lambda x, y: (round(x0 + w * (x - xmin) / (xmax - xmin), 1), round(y0 + h - h * (y - ymin) / (ymax - ymin), 1))
    p = [wire((x0, y0), (x0, y0 + h), (x0 + w, y0 + h), w=5)]
    p += [lab(P(v, ymin)[0], y0 + h + 30, str(v), 24, MUTED) for v in xt]
    p += [lab(x0 - 14, P(xmin, v)[1], str(v), 24, MUTED, "right") for v in yt]
    p += [lab(x0 + w / 2, y0 + h + 68, xl, 26, INK), lab(x0 - 10, y0 - 26, yl, 26, INK, "left")]
    return P, p
def sample(f, a, b, n=60): return [(a + (b - a) * i / n, f(a + (b - a) * i / n)) for i in range(n + 1)]

# =====================================================================
# apx-01  Reading a spirogram (problem)
# =====================================================================
check(round(2.4 / 4.0, 2), 0.60); check(round(2.2 / 2.5, 2), 0.88)
def spiro_f(fvc, fev1):
    r = 1 - fev1 / fvc
    return lambda t: fvc * (1 - r ** t)
check(round(spiro_f(4.0, 2.4)(1), 3), 2.4); check(round(spiro_f(2.5, 2.2)(1), 3), 2.2); check(round(spiro_f(4.8, 4.0)(1), 3), 4.0)
def spiro_chart():
    return chart(130, 50, 650, 420, 6, 5, [0, 1, 2, 3, 4, 5, 6], [0, 1, 2, 3, 4, 5], "time (seconds)", "volume blown out (L)")
def spiro(fvc, fev1, color=BAD, show_fvc=None, show_fev=None, show_curve=None, extra=()):
    P, p = spiro_chart(); f = spiro_f(fvc, fev1)
    p += [curve([P(t, v) for t, v in sample(f, 0, 6)], color, show=show_curve)]
    x1, y1 = P(1, fev1); x0, yb = P(0, 0); xr, yf = P(6, fvc)
    p += [wire((x1, yb), (x1, y1), w=4, color=MUTED, dash=[10, 8], show=show_fev), dot(x1, y1, 13, ACC, show=show_fev),
          lab(x1 + 22, y1 + 40, f"FEV1 = {fev1} L", 30, ACC, "left", show=show_fev),
          wire((x0, yf), (xr, yf), w=4, color=MUTED, dash=[10, 8], show=show_fvc), lab(xr, yf - 30, f"FVC = {fvc} L", 30, ACC, "right", show=show_fvc)]
    return {"w": 860, "h": 580, "parts": p + list(extra)}
P_, _ = spiro_chart()
THREE = {"w": 860, "h": 580, "parts": spiro_chart()[1] + [curve([P_(t, v) for t, v in sample(spiro_f(4.8, 4.0), 0, 6)], GOOD, show=0)]}
THREE["parts"] += [curve([P_(t, v) for t, v in sample(spiro_f(4.0, 2.4), 0, 6)], BAD, show=2), curve([P_(t, v) for t, v in sample(spiro_f(2.5, 2.2), 0, 6)], BLUE, show=3),
                   lab(770, P_(6, 4.8)[1] - 26, "normal  83%", 26, GOOD, "right", show=0), lab(770, P_(6, 4.0)[1] + 34, "obstructive  60%", 26, BAD, "right", show=2),
                   lab(770, P_(6, 2.5)[1] + 34, "restrictive  88%", 26, BLUE, "right", show=3)]
TRY1 = spiro(2.5, 2.2, BLUE)
TRY1["parts"] += [wire(P_(0, 4.0), P_(6, 4.0), w=4, color=GOOD, dash=[4, 10]), lab(P_(6, 4.0)[0], P_(6, 4.0)[1] - 28, "expected FVC ≈ 4 L", 26, GOOD, "right")]
lesson(pre="apx", n=1, slug="spirogram", event="anatomy", kind="problem", screen="Reading a Spirogram, Step by Step",
  title="Reading a Spirogram: Obstructive or Restrictive? FEV1/FVC, Step by Step", topic="spirometry, FVC, FEV1 and the FEV1/FVC ratio",
  tags=["spirometry", "spirogram", "FEV1", "FVC", "asthma", "COPD", "obstructive", "restrictive", "respiratory system", "lung function"],
  lines=[("hook", "A patient blows out as hard and as fast as they can into a machine called a spirometer. From one curve, can we tell what kind of lung problem they have?"),
         ("q", "They blow out four point zero liters in total. In the first second, they blow out two point four liters. Is this normal, obstructive, or restrictive?"),
         ("strat1", "Here is our strategy. Find the two key numbers on the curve. Divide them to get a ratio. Then use the ratio, and the size, to decide."),
         ("k1", "Here's key concept one. F V C, the forced vital capacity, is all the air you can blow out after the deepest breath you can take."),
         ("k2", "Here's key concept two. F E V one is the air you blow out in just the first second. Healthy lungs push out most of their air in that second."),
         ("k3", "Here's key concept three. In obstructive disease, like asthma or C O P D, the airways are narrow. Air comes out slowly, so the ratio drops below about seventy percent."),
         ("k4", "And key concept four. In restrictive disease, like scarred lungs, the lungs can't expand fully. The total is small, but the air still comes out fast."),
         ("s1", "Let's start with step one, read the curve. It levels off at four point zero liters. That's the F V C."),
         ("s2", "Now for step two. At one second, the curve is at two point four liters. That's the F E V one."),
         ("s3", "Now for step three, divide. Two point four over four point zero is zero point six, or sixty percent."),
         ("s4", "Sixty percent is below seventy percent. Air is coming out too slowly, so this pattern is obstructive, like asthma or C O P D."),
         ("why", "Why does the ratio work? Narrow airways slow the air down, so less comes out in the first second. Stiff lungs hold less air, but what they hold rushes out."),
         ("m1", "A common mistake: dividing the wrong way. The ratio is always the first second over the total, so it's less than one."),
         ("m2", "Another one: calling every small total restrictive. Check the ratio first. A low ratio means obstructive, even if the total is small too."),
         ("try", "Now it's your turn. This patient should have an F V C of about four liters. They blow out two point five liters total, and two point two in the first second. Which pattern is it?"),
         ("pause", PAUSE),
         ("ans1", "Two point two over two point five is zero point eight eight, or eighty eight percent. The ratio is normal, so the airways aren't blocked."),
         ("ans2", "But look at the total. Two point five liters is much smaller than expected. Small lungs with a normal ratio means restrictive."),
         ("recap", "To recap: find F V C and F E V one, then divide. Below seventy percent means obstructive. A normal ratio with a small total means restrictive."),
         ("cta", EVENTS["anatomy"]["cta_line"])],
  scenes=[dict(from_="hook", section="THE CHALLENGE", diagram=spiro(4.0, 2.4), items=[it("hook", "One breath out, one curve. What kind of lung problem?", "bullet"),
               it("q", "Total 4.0 L · first second 2.4 L · normal, obstructive or restrictive?", "note")]),
          dict(from_="strat1", section="STRATEGY", items=[it("strat1", "Read FVC and FEV1 → divide → use the ratio AND the size to decide", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", diagram=THREE, items=[it("k1", "FVC = ALL the air out after the deepest breath", "bullet"),
               it("k2", "FEV1 = the air out in the FIRST SECOND", "bullet"), it("k3", "Obstructive (asthma, COPD): narrow airways → ratio < 70%", "bullet"),
               it("k4", "Restrictive (stiff lungs): small total, ratio normal", "bullet")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Read, divide, decide", diagram=spiro(4.0, 2.4, show_fvc=0, show_fev=1), items=[
               it("s1", "Curve levels off → FVC = 4.0 L"), it("s2", "At 1 second → FEV1 = 2.4 L"), it("s3", "2.4 ÷ 4.0 = 0.60 = 60%", "eq"),
               it("s4", "60% < 70% → OBSTRUCTIVE (asthma, COPD)", "answer")]),
          dict(from_="why", section="WHY IT WORKS", items=[it("why", "Narrow airways → slow air → less in the first second · stiff lungs → less air, still fast", "good")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ FVC ÷ FEV1   ✓ FEV1 ÷ FVC (always less than 1)", "warn"),
               it("m2", "✗ Small total = restrictive   ✓ check the ratio first", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=TRY1, items=[it("try", "Expected FVC ≈ 4 L. Total 2.5 L, first second 2.2 L. Which pattern?", "bullet"),
               it("ans1", "2.2 ÷ 2.5 = 0.88 = 88% → ratio normal", "eq"), it("ans2", "Small total + normal ratio → RESTRICTIVE", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "FEV1 ÷ FVC · < 70% → obstructive · normal ratio + small total → restrictive", "good")])])

# =====================================================================
# apx-02  Minute vs alveolar ventilation (problem)
# =====================================================================
check(500 * 12, 6000); check((500 - 150) * 12, 4200); check(250 * 24, 6000); check((250 - 150) * 24, 2400)
def breath_bar(y, tv, dead=150, scale=1.6, x=30, show_dead=None, show_fresh=None, label=None):
    p = [rect(x, y, dead * scale, 90, "dead 150", GREY, 26, INK, show=show_dead),
         rect(x + dead * scale, y, (tv - dead) * scale, 90, f"fresh {tv - dead}", "#bfe5c9", 26, GOOD, show=show_fresh)]
    if label: p.insert(0, lab(x, y - 26, label, 28, INK, "left"))
    return p
AIRWAY = {"w": 860, "h": 600, "parts": [rect(380, 30, 100, 280, None, GREY, stroke=False), wire((430, 310), (250, 420)), wire((430, 310), (610, 420)),
          wire((250, 420), (170, 490)), wire((250, 420), (310, 500)), wire((610, 420), (550, 500)), wire((610, 420), (690, 490)),
          lab(500, 120, "nose, trachea, bronchi", 28, MUTED, "left"), lab(500, 165, "= dead space (150 mL)", 28, MUTED, "left", show=1)] +
         [circ(x, y, 34, "#bfe5c9", show=2) for x, y in [(170, 490), (310, 500), (550, 500), (690, 490)]] +
         [lab(430, 575, "alveoli: gas exchange happens here", 28, GOOD, show=2)]}
VENT = {"w": 860, "h": 560, "parts": breath_bar(70, 500, label="one breath = 500 mL", show_fresh=1) +
        [lab(430, 230, "500 × 12 = 6000 mL/min", 40, ACC, show=0), lab(430, 330, "500 − 150 = 350 mL fresh", 40, GOOD, show=1),
         lab(430, 430, "350 × 12 = 4200 mL/min", 44, GOOD, show=2)]}
VENT_TRY = {"w": 860, "h": 560, "parts": breath_bar(70, 500, label="person 1: 500 mL × 12") + breath_bar(260, 250, label="person 2: 250 mL × 24", show_fresh=1) +
            [lab(430, 420, "250 × 24 = 6000 mL/min", 40, ACC, show=1), lab(430, 500, "100 × 24 = 2400 mL/min", 44, BAD, show=2)]}
lesson(pre="apx", n=2, slug="ventilation", event="anatomy", kind="problem", screen="Minute vs Alveolar Ventilation",
  title="Minute vs Alveolar Ventilation: Why Fast, Shallow Breathing Wastes Air", topic="tidal volume, dead space, minute ventilation and alveolar ventilation",
  tags=["minute ventilation", "alveolar ventilation", "dead space", "tidal volume", "breathing rate", "respiratory system", "lungs"],
  lines=[("hook", "Two people each move six liters of air every minute. But one of them gets much less fresh air to their alveoli. How can that be?"),
         ("q", "Person one breathes five hundred milliliters per breath, twelve times a minute. Their dead space is one hundred fifty milliliters. How much air reaches the alveoli each minute?"),
         ("strat1", "Here is our strategy. First, find the total air per minute. Then remove the dead space from every breath, and multiply again."),
         ("k1", "Here's key concept one. Tidal volume is the air in one normal breath. Minute ventilation is tidal volume times breaths per minute."),
         ("k2", "Here's key concept two. Dead space is the air that fills your nose, trachea, and bronchi. It never reaches the alveoli."),
         ("k3", "And key concept three. Gas exchange happens only in the alveoli. Alveolar ventilation is tidal volume minus dead space, times the breathing rate."),
         ("s1", "Let's start with step one, minute ventilation. Five hundred milliliters times twelve breaths is six thousand milliliters per minute. That's six liters."),
         ("s2", "Now for step two. Each breath, the first one hundred fifty milliliters stays in the dead space. Five hundred minus one fifty is three hundred fifty milliliters."),
         ("s3", "Now for step three. Three hundred fifty times twelve is four thousand two hundred milliliters per minute. That's the alveolar ventilation."),
         ("why", "Why does this matter? Dead space is the same size every breath. So the smaller each breath is, the bigger the fraction that's wasted."),
         ("m1", "A common mistake: subtracting the dead space only once, from the minute total. Dead space is wasted on every single breath."),
         ("m2", "Another one: thinking faster breathing always means more oxygen. Fast, shallow breaths can move lots of air, but deliver little to the alveoli."),
         ("try", "Now it's your turn. Person two breathes only two hundred fifty milliliters per breath, but twenty four times a minute. Same dead space. Find both ventilations."),
         ("pause", PAUSE),
         ("ans1", "Minute ventilation is two fifty times twenty four, which is six thousand milliliters. Exactly the same as person one!"),
         ("ans2", "But only one hundred milliliters per breath reaches the alveoli. One hundred times twenty four is just two thousand four hundred milliliters per minute."),
         ("recap", "To recap: minute ventilation is tidal volume times rate. Alveolar ventilation subtracts the dead space from every breath first. Deep, slow breaths waste less."),
         ("cta", EVENTS["anatomy"]["cta_line"])],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[it("hook", "Same 6 L of air per minute, but less fresh air to the alveoli. How?", "bullet"),
               it("q", "500 mL per breath · 12 breaths/min · dead space 150 mL → air to the alveoli?", "note")]),
          dict(from_="strat1", section="STRATEGY", items=[it("strat1", "Total per minute → subtract dead space from EACH breath → multiply again", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", diagram=AIRWAY, items=[it("k1", "Minute ventilation = tidal volume × rate", "bullet"),
               it("k2", "Dead space: nose, trachea, bronchi · never reaches the alveoli", "bullet"),
               it("k3", "Alveolar ventilation = (tidal volume − dead space) × rate", "good")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Total, then fresh air only", diagram=VENT, items=[it("s1", "500 mL × 12 = 6000 mL/min (6 L)", "eq"),
               it("s2", "Each breath: 500 − 150 = 350 mL fresh", "eq"), it("s3", "350 × 12 = 4200 mL/min to the alveoli", "answer")]),
          dict(from_="why", section="WHY IT MATTERS", items=[it("why", "Dead space is the same every breath → smaller breaths waste a bigger fraction", "good")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Subtract 150 once per minute   ✓ subtract it from EVERY breath", "warn"),
               it("m2", "✗ Faster breathing = more oxygen   ✓ shallow breaths are mostly dead space", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=VENT_TRY, items=[it("try", "250 mL × 24 breaths/min, same dead space. Both ventilations?", "bullet"),
               it("ans1", "Minute: 250 × 24 = 6000 mL/min (same!)", "eq"), it("ans2", "Alveolar: (250 − 150) × 24 = 2400 mL/min", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Minute = TV × rate · alveolar = (TV − dead space) × rate · deep, slow breaths waste less", "good")])])

# =====================================================================
# apx-03  The oxygen dissociation curve (concept)
# =====================================================================
hill = lambda P50, n=2.8: (lambda p: 100 * p ** n / (p ** n + P50 ** n) if p > 0 else 0)
NORM, RIGHT, LEFT = hill(26.8), hill(34), hill(19)
check(round(NORM(100)), 98); check(round(NORM(40)), 75); check(round(NORM(100)) - round(NORM(40)), 23)
assert RIGHT(40) < NORM(40) < LEFT(40)                     # right shift unloads more at muscle pressure
def o2(curves=((NORM, ACC, None, None),), marks=None, extra=()):
    P, p = chart(130, 40, 650, 440, 120, 100, [0, 20, 40, 60, 80, 100, 120], [0, 25, 50, 75, 100], "oxygen pressure (mmHg)", "% saturation")
    for f, col, dash, sh in curves: p.append(curve([P(x, y) for x, y in sample(f, 0, 120, 80)], col, dash, show=sh))
    for pr, sat, sh, txt in (marks or []):
        x, y = P(pr, sat); x0, yb = P(0, 0)
        p += [wire((x, yb), (x, y), (x0, y), w=4, color=MUTED, dash=[10, 8], show=sh), dot(x, y, 13, BAD, show=sh), lab(x + 18, y + 36, txt, 28, BAD, "left", show=sh)]
    return {"w": 860, "h": 580, "parts": p + list(extra)}
P3, _ = chart(130, 40, 650, 440, 120, 100, [], [], "", "")
SHIFT = o2(curves=((NORM, ACC, None, None), (RIGHT, BAD, [16, 10], 0), (LEFT, BLUE, [16, 10], 3)),
           extra=[lab(P3(62, 40)[0], P3(62, 40)[1], "red: right shift", 28, BAD, "left", show=0), lab(P3(62, 26)[0], P3(62, 26)[1], "blue: left shift (fetal)", 28, BLUE, "left", show=3)])
lesson(pre="apx", n=3, slug="oxygen-curve", event="anatomy", kind="concept", screen="The Oxygen Curve, Step by Step",
  title="The Oxygen Dissociation Curve, Step by Step: Shifts, CADET and the Bohr Effect", topic="hemoglobin, the oxygen dissociation curve, right and left shifts and the Bohr effect",
  tags=["oxygen dissociation curve", "hemoglobin", "Bohr effect", "CADET", "right shift", "fetal hemoglobin", "respiratory system", "oxygen saturation"],
  lines=[("hook", "Your blood picks up oxygen in the lungs, then lets it go in your muscles. How does hemoglobin know where to let go? In this video, we'll read the oxygen dissociation curve."),
         ("goal", "By the end, you'll know how to read the curve, how much oxygen gets unloaded, and which way the curve shifts, and why."),
         ("k1", "Here's key idea one. Hemoglobin is the protein in red blood cells that carries oxygen. Each hemoglobin can carry up to four oxygen molecules."),
         ("k2", "Here's key idea two. Oxygen pressure tells how much oxygen is around. In the lungs, it's about one hundred millimeters of mercury. In resting muscle, it's about forty."),
         ("k3", "And key idea three. Saturation is the percent of hemoglobin's seats that are filled with oxygen."),
         ("s1", "Let's start with step one, read the curve. Find one hundred on the bottom axis, go up to the curve, then across. About ninety eight percent saturated."),
         ("s2", "Now for step two. Find forty, for resting muscle. The curve is at about seventy five percent."),
         ("s3", "Now for step three, subtract. Ninety eight minus seventy five is about twenty three percent. That's how much oxygen gets dropped off in the muscle."),
         ("s4", "Now for step four, shifts. Some conditions push the curve to the right. Then hemoglobin holds oxygen less tightly, and unloads more."),
         ("s5", "Remember the word CADET, face right. C O two, Acid, two three B P G, Exercise, and Temperature. More of any of these shifts the curve right."),
         ("s6", "This is called the Bohr effect. Busy muscles make carbon dioxide, acid, and heat. So they automatically get extra oxygen."),
         ("s7", "A left shift does the opposite. Hemoglobin grabs oxygen more tightly. Fetal hemoglobin is shifted left, so a baby can pull oxygen from its mother's blood."),
         ("why", "Why is the curve S shaped? When one oxygen binds, hemoglobin changes shape, and the next oxygen binds more easily. So a small pressure drop in the steep middle releases lots of oxygen."),
         ("m1", "A common mistake: thinking a right shift means less oxygen for the tissues. It's the opposite. Hemoglobin lets go more easily, so the tissues get more."),
         ("m2", "Another one: reading the axes backwards. Oxygen pressure goes on the bottom axis. Saturation goes up the side."),
         ("try", "Now it's your turn. A patient has a high fever. Which way does the curve shift? And do their muscles get more oxygen, or less?"),
         ("pause", PAUSE),
         ("ans1", "Fever means a higher temperature. That's the T in CADET, so the curve shifts to the right."),
         ("ans2", "Hemoglobin lets go of oxygen more easily, so the muscles get more oxygen."),
         ("recap", "To recap: pressure on the bottom, saturation up the side. CADET shifts the curve right, and right means more unloading. Fetal hemoglobin shifts left."),
         ("cta", EVENTS["anatomy"]["cta_line"])],
  scenes=[dict(from_="hook", section="WHAT WE'LL LEARN", diagram=o2(), items=[it("hook", "Load oxygen in the lungs, unload it in the muscles. How?", "bullet"),
               it("goal", "Read the curve · how much is unloaded · which way it shifts, and why", "good")]),
          dict(from_="k1", section="KEY IDEAS", items=[it("k1", "Hemoglobin carries oxygen: up to 4 O₂ each", "bullet"),
               it("k2", "Oxygen pressure: lungs ≈ 100 mmHg · resting muscle ≈ 40 mmHg", "bullet"), it("k3", "Saturation = % of hemoglobin's seats filled", "good")]),
          dict(from_="s1", section="STEP BY STEP", head="Read the curve", diagram=o2(marks=[(100, NORM(100), 0, "lungs 98%"), (40, NORM(40), 1, "muscle 75%")]), items=[
               it("s1", "100 mmHg (lungs) → about 98%"), it("s2", "40 mmHg (resting muscle) → about 75%"), it("s3", "98 − 75 ≈ 23% unloaded in the muscle", "answer")]),
          dict(from_="s4", section="STEP BY STEP", head="Shift the curve", diagram=SHIFT, items=[it("s4", "Right shift → holds O₂ less tightly → unloads MORE"),
               it("s5", "CADET, face right: CO₂ · Acid · 2,3-BPG · Exercise · Temperature", "good"),
               it("s6", "Bohr effect: busy muscles make CO₂, acid and heat → more O₂", "note"),
               it("s7", "Left shift → grabs O₂ tightly · fetal hemoglobin", "bullet")]),
          dict(from_="why", section="WHY IT WORKS", items=[it("why", "One O₂ binds → shape change → the next binds more easily → S-shaped curve", "good")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Right shift = less O₂ for tissues   ✓ right = MORE unloading", "warn"),
               it("m2", "✗ Axes swapped   ✓ pressure on the bottom, saturation up the side", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=o2(curves=((NORM, ACC, None, None), (RIGHT, BAD, [16, 10], 1))), items=[
               it("try", "High fever. Which way does the curve shift? More or less O₂ for muscles?", "bullet"),
               it("ans1", "Higher Temperature = the T in CADET → shifts RIGHT"), it("ans2", "Lets go more easily → muscles get MORE oxygen", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Pressure → saturation · CADET shifts right = more unloading · fetal shifts left", "good")])])

# =====================================================================
# apx-04  Digestive enzymes road trip (concept)
# =====================================================================
STOPS = ["Mouth", "Stomach", "Small intestine"]
def road(enz_show=(None,) * 6):
    """The three stops stacked top to bottom; each stop's enzymes appear to its right."""
    ys = [20, 200, 380]; p = []
    for i, name in enumerate(STOPS):
        p.append(rect(10, ys[i], 270, 130, name, SOFT, 34 if i < 2 else 30, ACC, id=f"stop{i}"))
        if i < 2: p.append(arrow((145, ys[i] + 136), (145, ys[i + 1] - 6), MUTED))
    E_ = [(0, 0, "salivary amylase: starch → sugars", GOOD), (1, 0, "pepsin: protein → peptides", GOOD), (1, 1, "pH 2 (very acidic)", BAD),
          (2, 0, "amylase: starch → sugars", GOOD), (2, 1, "trypsin: protein → peptides", GOOD), (2, 2, "bile + lipase: fat → fatty acids", GOOD)]
    for k, (stop, row, s, col) in enumerate(E_):
        y = ys[stop] + (65 if stop < 2 and row == 0 and stop != 1 else 0) + (35 + row * 45 if stop >= 1 else 0)
        p.append(lab(310, y, s, 28, col, "left", show=enz_show[k]))
    return {"w": 860, "h": 530, "parts": p}
ENZ_TABLE = {"w": 860, "h": 400, "parts": [{"k": "table", "at": [10, 20], "cw": 210, "ch": 70, "head": True, "size": 28,
             "rows": [["enzyme", "where", "food", "becomes"], ["amylase", "mouth, SI", "starch", "sugars"], ["pepsin", "stomach", "protein", "peptides"],
                      ["trypsin", "small int.", "protein", "peptides"], ["lipase", "small int.", "fat", "fatty acids"]]}]}
MEAL = {"w": 860, "h": 420, "parts": [rect(40, 40, 240, 110, "bread", "#f6e2b3", 36, INK), rect(310, 40, 240, 110, "egg", WHITE, 36, INK), rect(580, 40, 240, 110, "butter", "#fbefb0", 36, INK),
        lab(160, 200, "starch", 28, MUTED), lab(430, 200, "protein", 28, MUTED), lab(700, 200, "fat", 28, MUTED),
        lab(160, 280, "mouth", 34, GOOD, show=1), lab(160, 330, "salivary amylase", 24, GOOD, show=1),
        lab(430, 280, "stomach", 34, GOOD, show=2), lab(430, 330, "pepsin", 24, GOOD, show=2),
        lab(700, 280, "small intestine", 30, GOOD, show=2), lab(700, 330, "lipase + bile", 24, GOOD, show=2)]}
lesson(pre="apx", n=4, slug="digestive-enzymes", event="anatomy", kind="concept", screen="Digestive Enzymes, Step by Step",
  title="Digestive Enzymes, Step by Step: Follow a Meal From Mouth to Small Intestine", topic="digestive enzymes, their substrates, products and where they work",
  tags=["digestive enzymes", "amylase", "pepsin", "trypsin", "lipase", "bile", "digestive system", "enzymes"],
  lines=[("hook", "Here's a puzzle. A sandwich is made of starch, protein, and fat. Your body can't absorb any of them whole. In this video, we'll follow a meal on a road trip, and meet the enzymes at each stop."),
         ("goal", "By the end, you'll know which enzyme breaks down which food, where it works, and what it makes."),
         ("k1", "Here's key idea one. Enzymes are proteins that speed up chemical reactions. Digestive enzymes cut big food molecules into small pieces."),
         ("k2", "Here's key idea two. Each enzyme fits one kind of food, called its substrate. The pieces it makes are called products."),
         ("k3", "And key idea three. Enzymes are picky about their surroundings. Each one works best at a certain p H."),
         ("s1", "Let's start with stop one, the mouth. Salivary amylase starts breaking starch into sugars. Chew a cracker long enough, and it starts to taste sweet!"),
         ("s2", "Now for stop two, the stomach. Pepsin starts cutting proteins into short chains, called peptides."),
         ("s3", "In the stomach, the acid makes it very acidic, about p H two. Pepsin works best there. But the acid stops salivary amylase, so starch digestion pauses."),
         ("s4", "Now for stop three, the small intestine. The pancreas sends in a mix of enzymes. Pancreatic amylase finishes the starch."),
         ("s5", "Trypsin keeps cutting proteins into peptides."),
         ("s6", "And lipase breaks fats into fatty acids and glycerol. But first, bile from the liver breaks big fat drops into tiny droplets, so lipase can reach more fat."),
         ("s7", "Finally, enzymes on the intestine wall finish the job, and the small pieces are absorbed into the blood."),
         ("why", "Why so many stops? Each enzyme needs its own conditions. Pepsin needs acid, but the enzymes from the pancreas need a neutral setting. So digestion happens in stages."),
         ("m1", "A common mistake: calling bile an enzyme. Bile doesn't break any chemical bonds. It just breaks fat into smaller droplets, like dish soap on grease."),
         ("m2", "Another one: thinking protein digestion starts in the mouth. It starts in the stomach, with pepsin."),
         ("try", "Now it's your turn. A meal has bread, a boiled egg, and butter. Where is each one digested, and by which enzyme?"),
         ("pause", PAUSE),
         ("ans1", "Bread is mostly starch. It starts in the mouth, with salivary amylase."),
         ("ans2", "The egg is mostly protein. It starts in the stomach, with pepsin. The butter is fat. Most of it is digested in the small intestine, with lipase and bile."),
         ("recap", "To recap: amylase starts starch in the mouth, pepsin starts protein in the stomach, and lipase digests fat in the small intestine, helped by bile."),
         ("cta", EVENTS["anatomy"]["cta_line"])],
  scenes=[dict(from_="hook", section="WHAT WE'LL LEARN", items=[it("hook", "Starch, protein and fat are too big to absorb", "bullet"),
               it("goal", "Which enzyme · which food · where · what it makes", "good")]),
          dict(from_="k1", section="KEY IDEAS", items=[it("k1", "Enzymes speed up reactions: cut big molecules into small pieces", "bullet"),
               it("k2", "Substrate (the food it fits) → products (the pieces)", "bullet"), it("k3", "Each enzyme has a best pH", "good")]),
          dict(from_="s1", section="STEP BY STEP", head="The road trip", diagram=road(enz_show=(0, 1, 2, 3, 4, 5)), items=[
               it("s1", "Mouth: salivary amylase, starch → sugars", hi=["stop0"]), it("s2", "Stomach: pepsin, protein → peptides", hi=["stop1"]),
               it("s3", "pH 2: pepsin's favorite · amylase stops", "note"), it("s4", "Small intestine: pancreatic amylase finishes starch", hi=["stop2"]),
               it("s5", "Trypsin: protein → peptides"), it("s6", "Bile breaks up fat → lipase: fat → fatty acids + glycerol")]),
          dict(from_="s7", section="STEP BY STEP", head="Who does what", diagram=ENZ_TABLE, items=[it("s7", "Enzymes on the intestine wall finish · pieces absorbed into the blood", "good")]),
          dict(from_="why", section="WHY IT WORKS", items=[it("why", "Each enzyme needs its own conditions: pepsin acid, pancreatic enzymes neutral", "good")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Bile is an enzyme   ✓ bile only breaks fat into droplets", "warn"),
               it("m2", "✗ Protein digestion starts in the mouth   ✓ it starts in the stomach", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=MEAL, items=[it("try", "Bread, egg, butter: where, and by which enzyme?", "bullet"),
               it("ans1", "Bread (starch) → mouth, salivary amylase", "answer"), it("ans2", "Egg → stomach, pepsin · butter → small intestine, lipase + bile", "answer")]),
          dict(from_="recap", section="RECAP", diagram=ENZ_TABLE, items=[it("recap", "Starch: mouth · protein: stomach · fat: small intestine with bile", "good")])])

# =====================================================================
# apx-05  Primary vs secondary immune response (concept)
# =====================================================================
def bump(t0, tp, A, k):
    return lambda t: 0 if t <= t0 else A * ((t - t0) / tp) ** k * math.exp(k * (1 - (t - t0) / tp))
PRIM, SEC = bump(4, 8, 15, 3), bump(31, 6, 90, 1.5)
TOTAL = lambda t: 2 + PRIM(t) + SEC(t)
check(max(range(0, 30), key=PRIM), 12); check(max(range(30, 61), key=SEC), 37)
assert SEC(37) / PRIM(12) >= 5
def immune(extra=(), show_sec=None):
    P, p = chart(120, 40, 660, 420, 60, 100, [0, 10, 20, 30, 40, 50, 60], [], "days", "antibody level")
    p += [curve([P(t, 2 + PRIM(t)) for t, _ in sample(lambda t: 0, 0, 30, 60)], ACC),
          curve([P(t, TOTAL(t)) for t, _ in sample(lambda t: 0, 30, 60, 60)], BAD, show=show_sec)]
    return P, {"w": 860, "h": 580, "parts": p + list(extra)}
P5, _ = immune()
def ltag(x, y, s, col, sh=None): return lab(P5(x, y)[0], P5(x, y)[1], s, 26, col, "left", show=sh)
IMM = immune(show_sec=3, extra=[
    arrow((P5(0.5, 40)[0], P5(0.5, 40)[1]), (P5(0.5, 4)[0], P5(0.5, 4)[1]), MUTED, show=0), ltag(1.5, 44, "exposure 1", MUTED, 0),
    ltag(1.5, 9, "lag", MUTED, 1), ltag(13, 24, "peak ≈ day 12 · IgM", ACC, 2),
    arrow((P5(30, 58)[0], P5(30, 58)[1]), (P5(30, 6)[0], P5(30, 6)[1]), MUTED, show=3), lab(P5(29, 62)[0], P5(29, 62)[1], "exposure 2", 26, MUTED, "right", show=3),
    ltag(41, 86, "faster · bigger · IgG", BAD, 4)])[1]
def booster():
    P, p = chart(120, 40, 660, 420, 30, 100, [0, 5, 10, 15, 20, 25, 30], [], "days after the shot", "antibody level")
    A, B = bump(4, 8, 15, 3), bump(1, 6, 85, 1.5)
    p += [curve([P(t, 2 + A(t)) for t, _ in sample(lambda t: 0, 0, 30, 60)], ACC), curve([P(t, 2 + B(t)) for t, _ in sample(lambda t: 0, 0, 30, 60)], BAD, id="B"),
          lab(P(13, 25)[0], P(13, 25)[1], "A", 40, ACC), lab(P(7, 95)[0] + 40, P(7, 95)[1], "B", 40, BAD)]
    return {"w": 860, "h": 580, "parts": p}
lesson(pre="apx", n=5, slug="immune-response", event="anatomy", kind="concept", screen="Primary vs Secondary Immune Response",
  title="Primary vs Secondary Immune Response, Step by Step: How Vaccines and Boosters Work", topic="the primary and secondary antibody responses, memory cells and vaccines",
  tags=["immune response", "primary response", "secondary response", "antibodies", "memory cells", "vaccines", "booster", "IgM", "IgG", "immune system"],
  lines=[("hook", "Why do most people get chickenpox only once? And why do some vaccines need a booster shot? The answer is in one graph. In this video, we'll learn to read it."),
         ("goal", "By the end, you'll be able to compare the primary and secondary immune responses, and spot which is which on a graph."),
         ("k1", "Here's key idea one. Antibodies are Y shaped proteins made by B cells. They stick to one specific germ, and mark it for destruction."),
         ("k2", "Here's key idea two. The first time you meet a germ, the B cells that match it are rare. They need time to multiply."),
         ("k3", "And key idea three. After an infection, some of those B cells become memory cells. They stay in your body for years, ready to respond fast."),
         ("s1", "Let's read the graph. Time is on the bottom, in days. Antibody level is up the side. The first arrow is the first exposure."),
         ("s2", "Here's step one, the primary response. For several days, almost nothing happens. That's the lag."),
         ("s3", "Then antibodies rise, and peak around day ten to fourteen. Most of the early antibodies are a type called I g M."),
         ("s4", "Now for step two, the secondary response. At day thirty, the same germ shows up again. This time, antibodies rise in just one to three days."),
         ("s5", "The peak is much higher, often ten to a hundred times higher. Most of the antibodies are I g G, and they last much longer."),
         ("s6", "Now for step three, compare. The secondary response is faster, bigger, and lasts longer. That's thanks to the memory cells."),
         ("why", "Why does this matter? A vaccine gives you the first exposure safely, without the illness. A booster triggers the strong secondary response, and builds even more memory."),
         ("m1", "A common mistake: thinking the secondary response has no lag at all. There's still a short lag, just one to three days instead of a week or more."),
         ("m2", "Another one: mixing up the antibody types. I g M comes first in the primary response. I g G is the main type in the secondary response."),
         ("try", "Now it's your turn. This graph shows two curves, A and B, each after a shot. Which curve shows the booster? And how can you tell?"),
         ("pause", PAUSE),
         ("ans1", "Curve B is the booster. It starts rising within a couple of days, and climbs much higher than curve A."),
         ("ans2", "That's the secondary response. Memory cells from the first shot were ready to go."),
         ("recap", "To recap: the primary response is slow and small, mostly I g M. The secondary response is fast, big, and long lasting, mostly I g G, thanks to memory cells."),
         ("cta", EVENTS["anatomy"]["cta_line"])],
  scenes=[dict(from_="hook", section="WHAT WE'LL LEARN", items=[it("hook", "Chickenpox only once? Why boosters?", "bullet"),
               it("goal", "Primary vs secondary response · read the graph · spot which is which", "good")]),
          dict(from_="k1", section="KEY IDEAS", items=[it("k1", "Antibodies: Y-shaped proteins from B cells, stick to one germ", "bullet"),
               it("k2", "First meeting: matching B cells are rare → slow", "bullet"), it("k3", "Memory cells stay for years → fast next time", "good")]),
          dict(from_="s1", section="STEP BY STEP", head="Read the antibody graph", diagram=IMM, items=[it("s1", "Days on the bottom · antibody level up the side"),
               it("s2", "Primary: a lag of several days"), it("s3", "Peak ≈ day 10–14 · mostly IgM early"),
               it("s4", "Secondary: rises in 1–3 days"), it("s5", "10–100× higher · mostly IgG · lasts longer", "answer"),
               it("s6", "Faster, bigger, longer → memory cells", "good")]),
          dict(from_="why", section="WHY IT MATTERS", items=[it("why", "Vaccine = a safe first exposure · booster = the strong secondary response", "good")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ No lag at all   ✓ a short lag: 1–3 days", "warn"),
               it("m2", "✗ IgG comes first   ✓ IgM first (primary), IgG in the secondary", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=booster(), items=[it("try", "Two curves after a shot. Which is the booster? How can you tell?", "bullet"),
               it("ans1", "B: rises within days, climbs much higher", "answer", hi=["B"]), it("ans2", "= the secondary response (memory cells)", "good")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Primary: slow, small, IgM · secondary: fast, big, long-lasting, IgG · memory cells", "good")])])

# =====================================================================
# mtx-01  Cloud base and lapse rates (problem)
# =====================================================================
DRY, DEW = 10, 2                                          # °C per km for the parcel and its dew point
check(1000 / (DRY - DEW), 125); check((30 - 18) * 125, 1500); check(30 - DRY * 1.5, 15); check(18 - DEW * 1.5, 15)
check((25 - 17) * 125, 1000); check(25 - DRY * 1.0, 15); check(17 - DEW * 1.0, 15)
def lapse(T, Td, show_T=None, show_Td=None, show_base=None, show_gap=None, extra=()):
    P, p = chart(130, 40, 650, 440, 35, 2500, [0, 5, 10, 15, 20, 25, 30, 35], [0, 500, 1000, 1500, 2000, 2500], "temperature (°C)", "height (m)")
    zb = (T - Td) * 125; Tb = T - DRY * zb / 1000
    p += [dot(*P(T, 0), 14, BAD), dot(*P(Td, 0), 14, GOOD), lab(P(T, 0)[0], P(T, 0)[1] - 30, f"T {T}", 26, BAD), lab(P(Td, 0)[0], P(Td, 0)[1] - 30, f"Td {Td}", 26, GOOD),
          arrow(P(Td, 120), P(T, 120), MUTED, show=show_gap), arrow(P(T, 120), P(Td, 120), MUTED, show=show_gap),
          curve([P(T, 0), P(Tb, zb)], BAD, show=show_T), curve([P(Tb, zb), P(Tb - 6 * (2500 - zb) / 1000, 2500)], BAD, [12, 10], show=show_T),
          curve([P(Td, 0), P(Tb, zb)], GOOD, [12, 10], show=show_Td),
          wire(P(0, zb), P(35, zb), w=4, color=MUTED, dash=[8, 8], show=show_base), lab(P(35, zb)[0], P(35, zb)[1] - 24, f"cloud base {zb:.0f} m", 28, ACC, "right", show=show_base)]
    p += [circ(P(Tb, zb)[0] + dx, P(Tb, zb)[1] - 40 + dy, r, WHITE, stroke=GREY, show=show_Td) for dx, dy, r in [(-40, 0, 36), (0, -18, 44), (44, 0, 36)]]
    return {"w": 860, "h": 580, "parts": p + list(extra)}
lesson(pre="mtx", n=1, slug="cloud-base", event="meteo", kind="problem", screen="Cloud Base and Lapse Rates, Step by Step",
  title="How High Is the Cloud Base? Dew Point and Lapse Rates, Step by Step", topic="dew point, the dry adiabatic lapse rate and the cloud base",
  tags=["cloud base", "lapse rate", "dry adiabatic lapse rate", "dew point", "cumulus clouds", "lifting condensation level", "meteorology"],
  lines=[("hook", "On a warm afternoon, puffy clouds all start at the same height, with flat bottoms. Can we predict that height from just two numbers?"),
         ("q", "The surface temperature is thirty degrees Celsius, and the dew point is eighteen. How high is the cloud base? And what's the temperature there?"),
         ("strat1", "Here is our strategy. Find the gap between temperature and dew point. Turn the gap into a height. Then cool the air on its way up."),
         ("k1", "Here's key concept one. The dew point is the temperature where air becomes saturated. Cool a rising parcel of air to its dew point, and a cloud forms."),
         ("k2", "Here's key concept two. Rising air expands and cools. Dry air cools about ten degrees Celsius for every kilometer. That's the dry adiabatic lapse rate."),
         ("k3", "And key concept three. The parcel's dew point drops too, but only about two degrees per kilometer. So the gap closes by about eight degrees per kilometer."),
         ("k4", "One thousand meters divided by eight is one hundred twenty five. So each degree of gap means about one hundred twenty five meters."),
         ("s1", "Let's start with step one, find the gap. Thirty minus eighteen is twelve degrees."),
         ("s2", "Now for step two. Twelve times one hundred twenty five is one thousand five hundred meters. That's the cloud base."),
         ("s3", "Now for step three. The air rose one point five kilometers, cooling ten degrees per kilometer. That's fifteen degrees cooler."),
         ("s4", "Thirty minus fifteen is fifteen degrees Celsius at the cloud base."),
         ("s5", "Let's check. The dew point dropped two degrees per kilometer, so eighteen minus three is fifteen. Temperature equals dew point. A cloud forms!"),
         ("why", "Why the flat bottoms? Air rising from the same ground reaches its dew point at the same height. Above that, it cools more slowly, because condensation releases heat."),
         ("m1", "A common mistake: using ten degrees per kilometer inside the cloud. Saturated air cools more slowly, about six degrees per kilometer."),
         ("m2", "Another one: multiplying the temperature, or the dew point, by one twenty five. Always subtract first, and multiply the gap."),
         ("try", "Now it's your turn. The temperature is twenty five degrees, and the dew point is seventeen. How high is the cloud base, and how warm is it there?"),
         ("pause", PAUSE),
         ("ans1", "The gap is eight degrees. Eight times one hundred twenty five is one thousand meters."),
         ("ans2", "Rising one kilometer cools the air ten degrees. Twenty five minus ten is fifteen degrees Celsius at the cloud base."),
         ("recap", "To recap: the gap times one hundred twenty five meters gives the cloud base. Then cool the air ten degrees per kilometer to find its temperature."),
         ("cta", EVENTS["meteo"]["cta_line"])],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[it("hook", "Flat-bottomed clouds, all at one height. Can we predict it?", "bullet"),
               it("q", "T = 30 °C · dew point = 18 °C → cloud base height? temperature there?", "note")]),
          dict(from_="strat1", section="STRATEGY", items=[it("strat1", "Gap (T − dew point) → height → cool the air on the way up", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", items=[it("k1", "Cool rising air to its dew point → a cloud forms", "bullet"),
               it("k2", "Dry rising air cools ≈ 10 °C per km", "bullet"), it("k3", "Its dew point drops ≈ 2 °C per km → gap closes 8 °C per km", "bullet"),
               it("k4", "1000 m ÷ 8 = 125 m per degree of gap", "eq")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Gap → height → temperature", diagram=lapse(30, 18, show_gap=0, show_base=1, show_T=2, show_Td=4), items=[
               it("s1", "Gap: 30 − 18 = 12 °C", "eq"), it("s2", "12 × 125 = 1500 m = cloud base", "answer"), it("s3", "Rose 1.5 km × 10 °C/km = 15 °C cooler", "eq"),
               it("s4", "30 − 15 = 15 °C at the cloud base", "answer"), it("s5", "Check: dew point 18 − 3 = 15 °C ✓ T = Td", "good")]),
          dict(from_="why", section="WHY IT WORKS", items=[it("why", "Same ground → same condensation height · above it, condensation heat slows cooling", "good")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ 10 °C/km inside the cloud   ✓ ≈ 6 °C/km once saturated", "warn"),
               it("m2", "✗ Multiply T or Td by 125   ✓ multiply the GAP", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=lapse(25, 17, show_base=1, show_T=2, show_Td=2), items=[it("try", "T = 25 °C · dew point = 17 °C. Cloud base? Temperature there?", "bullet"),
               it("ans1", "Gap 8 × 125 = 1000 m", "answer"), it("ans2", "1 km × 10 °C → 25 − 10 = 15 °C", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Gap × 125 m = cloud base · cool 10 °C per km on the way up", "good")])])

# =====================================================================
# mtx-02  Decoding a METAR (concept)
# =====================================================================
def metar_tiles(groups, y0=30, size=44, show_dec=None, decoded=None):
    """Groups as tiles in up to two rows; decoded labels under the tiles appear with show indices."""
    w = [len(g) * 36 + 44 for g in groups]
    rows, cur = [], []
    for i, g in enumerate(groups):
        if cur and sum(w[j] + 18 for j in cur) + w[i] > 840: rows.append(cur); cur = []
        cur.append(i)
    rows.append(cur); p = []
    for r, idx in enumerate(rows):
        x = (860 - (sum(w[j] for j in idx) + 18 * (len(idx) - 1))) / 2
        for j in idx:
            y = y0 + r * 120
            p.append(rect(x, y, w[j], 92, groups[j], SOFT, size, ACC, id=f"g{j}"))
            if decoded and decoded[j]: p.append(lab(x + w[j] / 2, y + 112, decoded[j][0], 22, GOOD, show=decoded[j][1]))
            x += w[j] + 18
    return p
M1 = "KXYZ 121853Z 31015G25KT 10SM BKN035 M02/M08 A3012".split()
M2 = "KXYZ 151751Z 18008KT 3SM RA OVC012 12/11 A2985".split()
check(int(M1[4][3:]) * 100, 3500); check(int(M1[6][1:]) / 100, 30.12); check(int(M2[5][3:]) * 100, 1200); check(int(M2[7][1:]) / 100, 29.85)
check((int(M1[2][:3]), int(M1[2][3:5]), int(M1[2][6:8])), (310, 15, 25)); check((int(M2[2][:3]), int(M2[2][3:5])), (180, 8))
DEC1a = [("station (USA)", 0), ("day 12, 18:53 UTC", 1), ("from 310° at 15 kt", 2), None, None, None, None]
DEC1a[2] = ("from 310°, 15 kt, gusts 25", 2)
DEC1b = [None, None, None, ("10 miles", 0), ("broken, 3500 ft", 1), ("−2 °C / dew pt −8 °C", 2), ("30.12 inHg", 3)]
COVER = {"w": 860, "h": 400, "parts": [{"k": "table", "at": [130, 30], "cw": 300, "ch": 76, "head": True, "size": 34,
          "rows": [["code", "sky covered"], ["FEW", "1–2 eighths"], ["SCT", "3–4 eighths"], ["BKN", "5–7 eighths"], ["OVC", "all 8 eighths"]]}]}
DEC2 = [None, None, ("from 180° (south), 8 kt", 1), ("3 miles", 1), ("rain", 1), ("overcast, 1200 ft", 2), ("12 °C / dew pt 11 °C", 2), None]
lesson(pre="mtx", n=2, slug="metar", event="meteo", kind="concept", screen="Decoding a METAR, Step by Step",
  title="How to Decode a METAR Weather Report, Step by Step", topic="reading METAR aviation weather reports group by group",
  tags=["METAR", "aviation weather", "weather report", "wind", "visibility", "cloud cover", "altimeter", "dew point"],
  lines=[("hook", "Pilots get weather reports that look like a secret code. They're called METARs. In this video, we'll crack the code, one group at a time."),
         ("goal", "By the end, you'll be able to read the station, the time, the wind, the visibility, the clouds, the temperature, and the pressure."),
         ("k1", "Here's key idea one. A METAR is a routine weather report from an airport, usually sent every hour. Each group of letters and numbers is one piece of weather."),
         ("k2", "Here's key idea two. The groups always come in the same order. So once you know the order, you know what each group means."),
         ("k3", "And key idea three, cloud cover. F E W means a few clouds. S C T is scattered. B K N is broken. And O V C is overcast."),
         ("s1", "Let's start with the first group, K X Y Z. That's the station code. A K at the start means a station in the lower forty eight states."),
         ("s2", "Next comes one two one eight five three Z. It's the twelfth day of the month, at eighteen fifty three, in universal time."),
         ("s3", "Now the wind. Three one zero, one five, G two five, K T. The wind blows from three hundred ten degrees, at fifteen knots. G means gusts, up to twenty five knots."),
         ("s4", "Next, ten S M. The visibility is ten statute miles."),
         ("s5", "Now the clouds. B K N, zero three five. Broken clouds. Add two zeros to get the height: thirty five hundred feet."),
         ("s6", "Next, M zero two, slash, M zero eight. M means minus. The temperature is minus two degrees Celsius, and the dew point is minus eight."),
         ("s7", "And finally, A three zero one two. That's the altimeter setting, thirty point one two inches of mercury."),
         ("why", "Why use a code? Airports send thousands of reports every hour. A short, fixed format lets pilots and computers read them quickly, in any language."),
         ("m1", "A common mistake: thinking the wind direction is where the wind goes. Just like on a weather map, it's where the wind comes from."),
         ("m2", "Another one: forgetting the two zeros on cloud heights. Zero three five means thirty five hundred feet, not thirty five."),
         ("try", "Now it's your turn. Here's a new report. Decode the wind, the visibility, the weather, the clouds, and the temperature."),
         ("pause", PAUSE),
         ("ans1", "One eight zero, zero eight, K T means wind from the south, one hundred eighty degrees, at eight knots. Three miles visibility, and R A means rain."),
         ("ans2", "The clouds are O V C, zero one two. That's overcast at twelve hundred feet. Twelve slash eleven means twelve degrees, with a dew point of eleven. The air is nearly saturated."),
         ("recap", "To recap: station, time, wind, visibility, weather, clouds, temperature and dew point, then pressure. Always in that order."),
         ("cta", EVENTS["meteo"]["cta_line"])],
  scenes=[dict(from_="hook", section="WHAT WE'LL LEARN", diagram={"w": 860, "h": 420, "parts": metar_tiles(M1)}, wide=True, items=[it("hook", "A weather report in code: the METAR", "bullet"),
               it("goal", "Station · time · wind · visibility · clouds · temperature · pressure", "good")]),
          dict(from_="k1", section="KEY IDEAS", items=[it("k1", "Routine airport weather report, usually every hour", "bullet"),
               it("k2", "Groups always come in the SAME order", "bullet")]),
          dict(from_="k3", section="KEY IDEAS", head="Cloud cover codes", diagram=COVER, items=[it("k3", "FEW · SCT (scattered) · BKN (broken) · OVC (overcast)", "good")]),
          dict(from_="s1", section="STEP BY STEP", head="Station, time, wind", diagram={"w": 860, "h": 420, "parts": metar_tiles(M1)}, wide=True, items=[
               it("s1", "KXYZ = station · K = lower 48 states", hi=["g0"]), it("s2", "12th day, 18:53 universal time (Z)", hi=["g1"]),
               it("s3", "Wind FROM 310° at 15 knots, gusts (G) to 25", hi=["g2"])]),
          dict(from_="s4", section="STEP BY STEP", head="Visibility, clouds, temperature, pressure", diagram={"w": 860, "h": 420, "parts": metar_tiles(M1)}, wide=True, items=[
               it("s4", "10SM = 10 statute miles", hi=["g3"]), it("s5", "BKN035 = broken at 3500 ft", hi=["g4"]),
               it("s6", "M = minus → −2 °C, dew point −8 °C", hi=["g5"]), it("s7", "A3012 = 30.12 inches of mercury", hi=["g6"])]),
          dict(from_="why", section="WHY IT MATTERS", items=[it("why", "Short, fixed order → fast to read for pilots and computers, in any language", "good")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Wind direction = where it goes   ✓ where it comes FROM", "warn"),
               it("m2", "✗ BKN035 = 35 ft   ✓ add two zeros: 3500 ft", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram={"w": 860, "h": 420, "parts": metar_tiles(M2)}, wide=True, pauseAt=[1650, 300], items=[
               it("try", "Decode the wind, visibility, weather, clouds and temperature", "bullet"),
               it("ans1", "From the south (180°) at 8 kt · 3 miles · RA = rain"), it("ans2", "Overcast at 1200 ft · 12 °C, dew point 11 °C (nearly saturated)", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Station · time · wind · visibility · weather · clouds · T/dew point · pressure", "good")])])

# =====================================================================
# mtx-03  Reading weather radar (concept)
# =====================================================================
DBZ = [("#3aa655", "20–30 light rain"), ("#f2c94c", "40 heavier rain"), ("#e0762a", "45 heavy"), ("#c0392b", "50+ very heavy"), ("#d16bd6", "65+ often hail")]
def refl(show_hook=None, show_scale=None):
    p = [circ(330, 300, 200, "#3aa655", stroke=False), circ(350, 280, 140, "#f2c94c", stroke=False), circ(370, 265, 90, "#e0762a", stroke=False),
         circ(385, 255, 55, "#c0392b", stroke=False), circ(392, 250, 24, "#d16bd6", stroke=False, show=show_scale),
         curve([(220, 420), (180, 470), (200, 520), (260, 520), (280, 480)], "#f2c94c", w=34, show=show_hook),
         lab(330, 560, "hook echo", 30, BAD, show=show_hook), dot(60, 540, 14, INK), lab(85, 545, "radar", 24, INK, "left")]
    p += [rect(640, 60 + i * 80, 50, 60, None, c, stroke=False) for i, (c, _) in enumerate(DBZ[::-1])]
    p += [lab(700, 90 + i * 80, s, 22, INK, "left") for i, (_, s) in enumerate(DBZ[::-1])]
    return {"w": 880, "h": 600, "parts": p}
def vel_panel(x, y, kind, s=260, label=None, **kw):
    p = [rect(x, y, s, s, None, "#e8e6ef", stroke=False)]
    if kind == "green": p[0] = rect(x, y, s, s, None, "#7fd18b", stroke=False)
    if kind == "split": p += [rect(x, y, s / 2, s, None, "#7fd18b", stroke=False), rect(x + s / 2, y, s / 2, s, None, "#f08a7e", stroke=False)]
    if kind == "couplet": p += [circ(x + s * .42, y + s * .35, 34, "#2fa34a", stroke=False), circ(x + s * .64, y + s * .35, 34, "#d9332a", stroke=False)]
    rx, ry = (x + s / 2, y + s / 2) if kind == "split" else (x + s / 2, y + s - 26)
    p += [dot(rx, ry, 12, INK)]
    if label: p.append(lab(x + s / 2, y + s + 40, label, 38, ACC, **kw))
    return p
VEL = {"w": 860, "h": 560, "parts": vel_panel(80, 60, "couplet", s=420) + [lab(290, 520, "radar", 24, INK),
       lab(560, 120, "green = toward the radar", 28, "#2fa34a", "left", show=0), lab(560, 175, "red = away (red runs away)", 28, "#d9332a", "left", show=0),
       lab(560, 260, "tight green + red", 28, INK, "left", show=1), lab(560, 305, "= spinning air", 28, INK, "left", show=1),
       arrow((246, 175), (246, 250), "#2fa34a", show=1), arrow((340, 250), (340, 175), "#d9332a", show=1)]}
THREE_P = {"w": 900, "h": 360, "parts": vel_panel(20, 20, "green", label="A") + vel_panel(320, 20, "split", label="B") + vel_panel(620, 20, "couplet", label="C", id="C")}
lesson(pre="mtx", n=3, slug="weather-radar", event="meteo", kind="concept", screen="Reading Weather Radar, Step by Step",
  title="How to Read Weather Radar, Step by Step: Reflectivity, Velocity and Hook Echoes", topic="radar reflectivity, Doppler velocity, hook echoes and rotation couplets",
  tags=["weather radar", "Doppler radar", "reflectivity", "dBZ", "radar velocity", "hook echo", "velocity couplet", "supercell", "tornado warning"],
  lines=[("hook", "Weather radar can spot a tornado forming before anyone sees it. In this video, we'll learn to read the two main radar images, and find the signs of rotation."),
         ("goal", "By the end, you'll know what reflectivity and velocity show, what the colors mean, and how to spot a hook echo and a velocity couplet."),
         ("k1", "Here's key idea one. A radar sends out pulses of radio waves. Raindrops and hail bounce some of the waves back to the radar."),
         ("k2", "Here's key idea two. Reflectivity measures how much energy comes back, in units called d B Z. Bigger drops, and hail, send back more."),
         ("k3", "And key idea three. Velocity uses the Doppler effect. It shows whether the drops are moving toward the radar, or away from it."),
         ("s1", "Let's start with step one, reflectivity. Greens are light rain, around twenty to thirty d B Z. Yellow and orange are heavier rain, around forty."),
         ("s2", "Reds are very heavy rain, fifty and above. Pinks and purples, above sixty five, often mean hail."),
         ("s3", "Now for step two, the hook echo. In a rotating storm called a supercell, rain can wrap around the spinning updraft. On radar, it looks like a hook."),
         ("s4", "Now for step three, velocity. Green means moving toward the radar. Red means moving away. A handy way to remember: red runs away."),
         ("s5", "Now for step four, the couplet. Look for bright green right next to bright red, in a small area. Air on one side comes toward the radar, and on the other side goes away."),
         ("s6", "That means the air is spinning. A strong, tight couplet near a hook echo can lead to a tornado warning, even before a tornado is seen."),
         ("why", "Why use both images? Reflectivity shows where the rain and hail are. Velocity shows how the air moves. Together, they reveal storms that are starting to rotate."),
         ("m1", "A common mistake: thinking red on the velocity image means heavy rain. On the velocity image, colors show motion, not rain."),
         ("m2", "Another one: calling any red and green a couplet. When wind blows straight past the radar, half the screen is green, and half is red. That's just normal wind."),
         ("try", "Now it's your turn. Here are three velocity images, A, B, and C. The radar is the black dot. Which one shows rotation?"),
         ("pause", PAUSE),
         ("ans1", "Image A is all green, so the air is moving toward the radar. Image B splits in half right through the radar. That's just wind blowing past."),
         ("ans2", "Image C has a small, tight patch of green right next to red, off to the side of the radar. That's a rotation couplet."),
         ("recap", "To recap: reflectivity shows rain and hail, and velocity shows motion. Green is toward, red is away. A tight couplet near a hook echo means rotation."),
         ("cta", EVENTS["meteo"]["cta_line"])],
  scenes=[dict(from_="hook", section="WHAT WE'LL LEARN", items=[it("hook", "Radar can spot rotation before anyone sees a tornado", "bullet"),
               it("goal", "Reflectivity · velocity · colors · hook echo · couplet", "good")]),
          dict(from_="k1", section="KEY IDEAS", items=[it("k1", "Radar pulses bounce off raindrops and hail", "bullet"),
               it("k2", "Reflectivity (dBZ) = how much comes back", "bullet"), it("k3", "Velocity (Doppler) = toward or away from the radar", "bullet")]),
          dict(from_="s1", section="STEP BY STEP", head="Reflectivity", diagram=refl(show_scale=1, show_hook=2), items=[
               it("s1", "Green 20–30 dBZ light · yellow/orange ≈ 40 heavier"), it("s2", "Red 50+ very heavy · pink/purple 65+ often hail"),
               it("s3", "Hook echo: rain wrapping around a spinning updraft", "answer")]),
          dict(from_="s4", section="STEP BY STEP", head="Velocity", diagram=VEL, items=[it("s4", "Green = toward · red = away (red runs away)"),
               it("s5", "Tight green next to red = a couplet"), it("s6", "Spinning air → can lead to a tornado warning", "answer")]),
          dict(from_="why", section="WHY IT MATTERS", items=[it("why", "Reflectivity: where the rain and hail are · velocity: how the air moves", "good")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Red velocity = heavy rain   ✓ velocity colors show MOTION", "warn"),
               it("m2", "✗ Any red + green = couplet   ✓ half and half through the radar is just wind", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=THREE_P, wide=True, pauseAt=[1650, 300], items=[it("try", "Three velocity images. Which shows rotation?", "bullet"),
               it("ans1", "A: all toward · B: split through the radar = just wind"), it("ans2", "C: tight green + red, far from the radar dot = rotation", "answer", hi=["C"])]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Reflectivity = rain/hail · velocity = motion · tight couplet + hook = rotation", "good")])])

# =====================================================================
# mtx-04  The dangerous right side of a hurricane (problem)
# =====================================================================
def cat(v): return 5 if v >= 157 else 4 if v >= 130 else 3 if v >= 111 else 2 if v >= 96 else 1 if v >= 74 else 0
check((100 + 20, cat(120)), (120, 3)); check((100 - 20, cat(80)), (80, 1)); check(cat(100), 2)
check((90 + 15, cat(105)), (105, 2)); check((90 - 15, cat(75)), (75, 1))
def ccw(c, r):
    """Counterclockwise wind arrows (seen from above, north up) at E, N, W, S."""
    (x, y) = c
    return [((x + r, y + 50), (x + r, y - 50)), ((x + 50, y - r), (x - 50, y - r)), ((x - r, y - 50), (x - r, y + 50)), ((x - 50, y + r), (x + 50, y + r))]
def storm(move, labels, show_arrows=None, show_vals=(None, None), extra=()):
    c = (360, 300); r = 180
    p = [circ(c[0], c[1], r, "#eef2fb", stroke=GREY), circ(c[0], c[1], 26, WHITE, stroke=INK), lab(c[0], c[1] + 4, "eye", 20, MUTED)]
    p += [arrow(a, b, BLUE, show=show_arrows) for a, b in ccw(c, r)]
    mx, my = {"N": (0, -1), "W": (-1, 0)}[move]
    p += [arrow((c[0] + mx * 40, c[1] + my * 40), (c[0] + mx * 150, c[1] + my * 150), INK, head=34), lab(780, 40, "N ↑", 30, MUTED)]
    for (x, y, s, col), sh in zip(labels, show_vals): p.append(lab(x, y, s, 34, col, show=sh))
    return {"w": 860, "h": 600, "parts": p + list(extra)}
HUR = storm("N", [(445, 350, "120 mph", BAD), (275, 350, "80 mph", GOOD)], show_arrows=1, show_vals=(2, 3),
            extra=[lab(560, 560, "right side (east)", 28, BAD, show=0), lab(160, 560, "left side (west)", 28, GOOD, show=0)])
HUR_TRY = storm("W", [(360, 215, "105 mph", BAD), (360, 400, "75 mph", GOOD)], show_arrows=0, show_vals=(1, 2))
lesson(pre="mtx", n=4, slug="hurricane-right-side", event="meteo", kind="problem", screen="The Hurricane's Dangerous Side, Step by Step",
  title="Why the Right Side of a Hurricane Is Worse: Add the Forward Speed, Step by Step", topic="hurricane winds, forward motion, the right-front quadrant and the Saffir-Simpson scale",
  tags=["hurricane", "right front quadrant", "Saffir-Simpson scale", "storm surge", "tropical cyclone", "counterclockwise", "wind speed"],
  lines=[("hook", "A hurricane's winds can be much stronger on one side than the other. Which side is worse, and by how much? Let's work it out."),
         ("q", "A hurricane's winds spin at one hundred miles per hour around its eye. The whole storm moves north at twenty miles per hour. How strong are the winds on its east and west sides?"),
         ("strat1", "Here is our strategy. Find which way the wind blows on each side. Where it blows the way the storm moves, add the speeds. Where it blows against, subtract."),
         ("k1", "Here's key concept one. In the Northern Hemisphere, hurricane winds spin counterclockwise, seen from above."),
         ("k2", "Here's key concept two. The storm's forward motion adds to the wind on one side, and subtracts on the other. The ground feels the total."),
         ("k3", "And key concept three, the Saffir Simpson scale. Category one starts at seventy four miles per hour, category two at ninety six, and category three at one hundred eleven."),
         ("s1", "Let's start with step one. The storm moves north. Facing north, the east side is on the right, and the west side is on the left."),
         ("s2", "Now for step two. Counterclockwise winds blow north on the east side, the same way the storm moves. On the west side, they blow south, against it."),
         ("s3", "Now for step three. East side: one hundred plus twenty is one hundred twenty miles per hour. That's a category three!"),
         ("s4", "West side: one hundred minus twenty is eighty miles per hour. That's only a category one."),
         ("s5", "So the right side, compared with the storm's motion, is forty miles per hour stronger. The storm surge is usually worst there too, especially in the right front."),
         ("why", "Why does this matter? People on the right side of the track get stronger winds and a bigger storm surge. Real storms are messier, but this simple model shows the main idea."),
         ("m1", "A common mistake: thinking right always means east. Right is relative to the direction the storm moves. For a storm moving west, the right side is the north side."),
         ("m2", "Another one: forgetting the hemisphere. In the Southern Hemisphere, storms spin clockwise, so the left side is the stronger one."),
         ("try", "Now it's your turn. A hurricane's winds spin at ninety miles per hour, and it moves west at fifteen. Which side is stronger, and what are the wind speeds on each side?"),
         ("pause", PAUSE),
         ("ans1", "Facing west, the right side is the north side. There, the winds blow west, with the storm. Ninety plus fifteen is one hundred five, a category two."),
         ("ans2", "On the south side, ninety minus fifteen is seventy five miles per hour, a category one."),
         ("recap", "To recap: face the way the storm moves. In the Northern Hemisphere, add the forward speed on the right side, and subtract it on the left."),
         ("cta", EVENTS["meteo"]["cta_line"])],
  scenes=[dict(from_="hook", section="THE CHALLENGE", diagram=storm("N", []), items=[it("hook", "Which side of a hurricane is worse, and by how much?", "bullet"),
               it("q", "Winds spin at 100 mph · storm moves north at 20 mph → east side? west side?", "note")]),
          dict(from_="strat1", section="STRATEGY", items=[it("strat1", "Wind WITH the motion → add · AGAINST the motion → subtract", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", items=[it("k1", "Northern Hemisphere: counterclockwise from above", "bullet"),
               it("k2", "Forward speed adds on one side, subtracts on the other", "bullet"),
               it("k3", "Saffir-Simpson: Cat 1 ≥ 74 · Cat 2 ≥ 96 · Cat 3 ≥ 111 mph", "note")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Face the way it moves", diagram=HUR, items=[it("s1", "Moving north → right = east, left = west"),
               it("s2", "East: wind blows north (with) · west: south (against)"), it("s3", "East: 100 + 20 = 120 mph → Category 3", "answer"),
               it("s4", "West: 100 − 20 = 80 mph → Category 1", "answer"), it("s5", "Right side 40 mph stronger · worst surge in the right front", "good")]),
          dict(from_="why", section="WHY IT MATTERS", items=[it("why", "Right of the track: stronger winds + bigger surge (simple model, main idea)", "good")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Right = east   ✓ right of the DIRECTION OF MOTION", "warn"),
               it("m2", "✗ Same in both hemispheres   ✓ Southern: clockwise, left side stronger", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=HUR_TRY, items=[it("try", "Winds 90 mph, moving WEST at 15 mph. Stronger side? Speeds?", "bullet"),
               it("ans1", "Right = north: 90 + 15 = 105 mph → Cat 2", "answer"), it("ans2", "South: 90 − 15 = 75 mph → Cat 1", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Face the motion · Northern Hemisphere: add on the right, subtract on the left", "good")])])

# =====================================================================
# hdx-13  Chi-square on a dihybrid cross (problem)
# =====================================================================
from fractions import Fraction as F
OBS = [96, 28, 30, 6]; EXP = [160 * F(k, 16) for k in (9, 3, 3, 1)]; check(EXP, [90, 30, 30, 10])
TERMS = [F((o - e) ** 2) / e for o, e in zip(OBS, EXP)]; check([round(float(t), 2) for t in TERMS], [0.4, 0.13, 0.0, 1.6])
check(round(float(sum(TERMS)), 2), 2.13); assert sum(TERMS) < 7.815
T2 = [F((84 - 75) ** 2, 75), F((16 - 25) ** 2, 25)]; check([float(t) for t in T2], [1.08, 3.24]); check(float(sum(T2)), 4.32); assert sum(T2) > 3.841
def chi_table(rows, show_e=None, show_t=(), show_sum=None, total=None, groups_w=290):
    xs = [20 + groups_w / 2, 20 + groups_w + 90, 20 + groups_w + 270, 20 + groups_w + 460]
    p = [rect(10, 20, 840, 66, None, SOFT, stroke=False)] + [lab(x, 54, h, 30, ACC) for x, h in zip(xs, ["group", "O", "E", "(O − E)² / E"])]
    for i, (g, o, e, t) in enumerate(rows):
        y = 125 + i * 72
        p += [lab(xs[0], y, g, 28, INK), lab(xs[1], y, str(o), 32, INK), lab(xs[2], y, str(e), 32, ACC, show=show_e),
              lab(xs[3], y, t, 32, BAD, show=show_t[i] if i < len(show_t) else None, id=f"r{i}"), wire((10, y + 36), (850, y + 36), w=2, color="#ddd6ea")]
    if total: p.append(lab(xs[3], 125 + len(rows) * 72 + 14, total, 38, GOOD, show=show_sum))
    return {"w": 860, "h": 160 + len(rows) * 72 + 60, "parts": p}
CHI = chi_table([("round yellow", 96, 90, "36 / 90 = 0.40"), ("round green", 28, 30, "4 / 30 ≈ 0.13"), ("wrinkled yellow", 30, 30, "0 / 30 = 0"),
                 ("wrinkled green", 6, 10, "16 / 10 = 1.60")], show_e=0, show_t=(1, 2, 3, 3), show_sum=4, total="χ² ≈ 2.13")
CHI_TRY = chi_table([("tall", 84, 75, "81 / 75 = 1.08"), ("short", 16, 25, "81 / 25 = 3.24")], show_e=1, show_t=(1, 1), show_sum=2, total="χ² = 4.32")
lesson(pre="hdx", n=13, slug="chi-square", event="heredity", kind="problem", screen="Chi-Square on a Cross, Step by Step",
  title="Chi-Square on a Dihybrid Cross: Do the Data Fit 9:3:3:1? Step by Step", topic="the chi-square goodness-of-fit test on genetic crosses",
  tags=["chi-square", "chi square test", "goodness of fit", "dihybrid cross", "9:3:3:1", "degrees of freedom", "critical value", "statistics"],
  lines=[("hook", "You cross two pea plants and count one hundred sixty babies. The numbers aren't exactly nine to three to three to one. Is that just chance, or is the hypothesis wrong?"),
         ("q", "You counted ninety six round yellow, twenty eight round green, thirty wrinkled yellow, and six wrinkled green. Do these data fit a nine, three, three, one ratio?"),
         ("strat1", "Here is our strategy. Find the expected counts. Compare each count with its expected value, using the kai square formula. Then check the critical value."),
         ("k1", "Here's key concept one. Real counts are never perfect. Flip a coin a hundred times, and you rarely get exactly fifty heads."),
         ("k2", "Here's key concept two. For each group, take observed minus expected, square it, and divide by expected. Add them all up. That's chi square."),
         ("k3", "And key concept three. Degrees of freedom are the number of groups minus one. Here, four groups give three degrees of freedom."),
         ("k4", "If chi square is below the critical value, the differences could just be chance. At the five percent level, with three degrees of freedom, the critical value is seven point eight one five."),
         ("s1", "Let's start with step one, the expected counts. Nine sixteenths of one sixty is ninety. Three sixteenths is thirty, twice. And one sixteenth is ten."),
         ("s2", "Now for step two. Round yellow: ninety six minus ninety is six. Six squared is thirty six. Thirty six over ninety is zero point four."),
         ("s3", "Round green: twenty eight minus thirty is minus two. Squared, that's four. Four over thirty is about zero point one three."),
         ("s4", "Wrinkled yellow is exactly thirty, so it adds zero. Wrinkled green: six minus ten is minus four. Sixteen over ten is one point six."),
         ("s5", "Now for step three, add them up. Zero point four, plus zero point one three, plus zero, plus one point six, is about two point one three."),
         ("s6", "Two point one three is less than seven point eight one five. So the differences are small enough to be chance. The data fit nine three three one."),
         ("why", "Why divide by the expected count? Being off by four matters more when you expected ten than when you expected ninety. Dividing scales each difference to its group."),
         ("m1", "A common mistake: using percentages instead of actual counts. Kai square only works with the real numbers you counted."),
         ("m2", "Another one: forgetting to square. Without squaring, the pluses and minuses would cancel out."),
         ("try", "Now it's your turn. A cross gives one hundred babies: eighty four tall, and sixteen short. Do they fit three to one? For one degree of freedom, the critical value is three point eight four one."),
         ("pause", PAUSE),
         ("ans1", "Expected is seventy five tall and twenty five short. Nine squared over seventy five is one point zero eight. Nine squared over twenty five is three point two four."),
         ("ans2", "The total is four point three two. That's more than three point eight four one, so we reject the three to one hypothesis. Something else is going on."),
         ("recap", "To recap: find the expected counts, then add up observed minus expected, squared, over expected. Compare with the critical value for groups minus one degrees of freedom."),
         ("cta", EVENTS["heredity"]["cta_line"])],
  scenes=[dict(from_="hook", section="THE CHALLENGE", diagram=chi_table([(g, o, "", "") for g, o in zip(["round yellow", "round green", "wrinkled yellow", "wrinkled green"], OBS)]), items=[
               it("hook", "160 babies, not exactly 9:3:3:1. Chance, or a wrong hypothesis?", "bullet"),
               it("q", "Observed: 96 · 28 · 30 · 6 → fit 9:3:3:1?", "note")]),
          dict(from_="strat1", section="STRATEGY", items=[it("strat1", "Expected counts → χ² = Σ (O − E)² / E → compare with the critical value", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", items=[it("k1", "Real counts are never perfect (100 flips ≠ exactly 50 heads)", "bullet"),
               it("k2", "χ² = Σ (observed − expected)² / expected", "eq"), it("k3", "Degrees of freedom = groups − 1 = 3", "bullet"),
               it("k4", "χ² < critical value (7.815 at p = 0.05) → could be chance", "good")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Expected, then each term, then add", diagram=CHI, items=[
               it("s1", "Expected: 9/16, 3/16, 3/16, 1/16 of 160 → 90, 30, 30, 10", "eq"), it("s2", "(96 − 90)² / 90 = 0.40", hi=["r0"]),
               it("s3", "(28 − 30)² / 30 ≈ 0.13", hi=["r1"]), it("s4", "0 + (6 − 10)² / 10 = 1.60", hi=["r2", "r3"]),
               it("s5", "χ² ≈ 0.40 + 0.13 + 0 + 1.60 = 2.13", "eq"), it("s6", "2.13 < 7.815 → the data FIT 9:3:3:1", "answer")]),
          dict(from_="why", section="WHY IT WORKS", items=[it("why", "Off by 4 matters more out of 10 than out of 90 → divide by expected", "good")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Use percentages   ✓ use the actual counts", "warn"),
               it("m2", "✗ Skip the square   ✓ square, or + and − cancel", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=CHI_TRY, items=[it("try", "84 tall, 16 short. Fit 3:1? Critical value (1 df) = 3.841", "bullet"),
               it("ans1", "Expected 75 and 25 → 1.08 + 3.24", "eq"), it("ans2", "χ² = 4.32 > 3.841 → REJECT 3:1", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Expected → Σ (O − E)² / E → compare with the critical value (df = groups − 1)", "good")])])

if __name__ == "__main__":
    for L in LESSONS:
        d = write(L)
        print(d.name, len(L["lines"]), "lines", sum(len(t.split()) for _, t in L["lines"]), "words")
