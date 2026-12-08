"""Generate the third set of landscape step-by-step explainers (same format as make_xpl2.py):

  apx-06..10  Anatomy & Physiology: cardiac output, blood pressure, the nephron,
              the action potential, glucose feedback
  mtx-05..08  Meteorology: relative humidity, weather fronts, stability, Coriolis winds
  xpl-07..10  Two-step equations (Algebra Arcade); Thevenin, capacitors, the LED resistor (Circuit Lab)
  hdx-14..15  Heredity: Hardy-Weinberg carriers, a three-gene linkage map

Each states its purpose first (THE CHALLENGE or WHAT WE'LL LEARN), then key ideas, a step-by-step
worked solution, common mistakes, a "your turn" pause that shows only the setup, the answer, and a recap.
Every number is checked below.
usage: make_xpl3.py [apx|mtx|xpl|hdx ...]   (then: run_clc.py --pre <prefix>, clcx_chapters.py <prefix>)
"""
import math
from make_hdx import it, check, wire, lab, rect, arrow, circ, kw_, INK, MUTED, ACC, GOOD, BAD, SOFT
from make_xpl import EVENTS, PAUSE, write
from make_xpl2 import curve, dot, chart, sample, BLUE, GREY, WHITE

LESSONS = []
def lesson(**d): LESSONS.append(d); return d
GREEN_BG, RED_BG, BLUE_BG = "#bfe5c9", "#f6d3cc", "#d4e1fa"
def clamp(x): return max(0.0, min(1.0, x))
def ss(a, b, t): x = clamp((t - a) / (b - a)); return x * x * (3 - 2 * x)

# =====================================================================
# apx-06  Cardiac output (problem)
# =====================================================================
check(120 - 50, 70); check(70 * 70, 4900); check(50 * 100, 5000)
def co_boxes(a, b, out, show_out=None, show=None):
    return [rect(10, 30, 250, 120, a, SOFT, 28, ACC, show=show), lab(285, 92, "×", 50, INK, show=show),
            rect(310, 30, 250, 120, b, SOFT, 28, ACC, show=show), lab(585, 92, "=", 50, INK, show=show),
            rect(610, 30, 245, 120, out, GREEN_BG, 28, GOOD, show=show_out)]
def ventricle(show=None, show_sv=None):
    k = 2.6; top, bot = 210, 210 + 120 * k; mid = bot - 50 * k
    return [lab(150, top - 24, "one ventricle", 26, MUTED, show=show),
            rect(70, top, 160, mid - top, "70 mL out", GREEN_BG, 28, GOOD, show=show), rect(70, mid, 160, bot - mid, "50 mL left", GREY, 28, INK, show=show),
            lab(260, top + 12, "full: 120 mL", 30, INK, "left", show=show), lab(260, mid + 10, "left after the beat: 50 mL", 30, INK, "left", show=show),
            lab(260, (top + mid) / 2 + 12, "stroke volume = 120 − 50 = 70 mL", 30, GOOD, "left", show=show_sv)]
CO_WORK = {"w": 860, "h": 560, "parts": ventricle(show=0, show_sv=1) + co_boxes("70 beats/min", "70 mL/beat", "4900 mL/min", show_out=3, show=2)}
CO_KEY = {"w": 860, "h": 560, "parts": ventricle(show=1, show_sv=1) + co_boxes("heart rate", "stroke volume", "cardiac output", show=2)}
CO_TRY = {"w": 860, "h": 440, "parts": co_boxes("50 beats/min", "100 mL/beat", "5.0 L/min", show_out=1) +
          [lab(430, 230, "rest, typical heart: 70 × 70 = 4.9 L/min", 30, MUTED), lab(430, 300, "athlete: fewer beats, more per beat", 32, GOOD, show=2)]}
lesson(pre="apx", n=6, slug="cardiac-output", event="anatomy", kind="problem", screen="Cardiac Output, Step by Step",
  title="Cardiac Output, Step by Step: Heart Rate × Stroke Volume", topic="stroke volume, heart rate and cardiac output",
  tags=["cardiac output", "stroke volume", "heart rate", "cardiovascular system", "heart", "anatomy and physiology"],
  lines=[("hook", "Your heart beats about seventy times a minute, every minute of your life. How much blood does it actually pump? Let's find out with one simple formula."),
         ("q", "Here is the setup. The heart's ventricle fills to one hundred twenty milliliters, and fifty milliliters are left after each beat. The heart beats seventy times a minute. What is the cardiac output?"),
         ("strat1", "Here is our strategy. First, find how much blood leaves with each beat. Then multiply by the number of beats per minute."),
         ("k1", "Here's key concept one. Stroke volume is the blood pumped out by one ventricle in one beat."),
         ("k2", "Here's key concept two. The ventricle never empties completely. Stroke volume is the full volume, minus the volume left after it squeezes."),
         ("k3", "And key concept three. Cardiac output is the blood pumped per minute. It equals heart rate times stroke volume."),
         ("s1", "Let's start with step one. The ventricle fills to one hundred twenty milliliters. After the beat, fifty milliliters are left."),
         ("s2", "So the stroke volume is one twenty minus fifty, which is seventy milliliters per beat."),
         ("s3", "Now for step two. Seventy beats per minute, times seventy milliliters per beat, is four thousand nine hundred milliliters per minute."),
         ("s4", "That's about four point nine liters per minute. An adult has about five liters of blood, so it goes all the way around about once a minute!"),
         ("why", "Why does this work? Every beat sends out one stroke volume. Count the beats in a minute, and you've counted all the blood."),
         ("m1", "A common mistake: forgetting the units. Milliliters per beat, times beats per minute, gives milliliters per minute. Divide by one thousand to get liters."),
         ("m2", "Another one: using the full volume as the stroke volume. Always subtract the blood that's left behind."),
         ("try", "Now it's your turn. A trained athlete has a resting heart rate of only fifty beats per minute. Their stroke volume is one hundred milliliters. Find the cardiac output."),
         ("pause", PAUSE),
         ("ans1", "Fifty times one hundred is five thousand milliliters per minute, or five point zero liters."),
         ("ans2", "That's about the same as the typical heart, with fewer beats. A trained heart pumps more per beat, so it can beat more slowly."),
         ("recap", "To recap: stroke volume is the full volume minus what's left. Cardiac output is heart rate times stroke volume. Divide by one thousand for liters."),
         ("cta", EVENTS["anatomy"]["cta_line"])],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[it("hook", "About 70 beats a minute. How much blood per minute?", "bullet"),
               it("q", "Full 120 mL · 50 mL left after each beat · 70 beats/min → cardiac output?", "note")]),
          dict(from_="strat1", section="STRATEGY", items=[it("strat1", "Blood per beat → × beats per minute", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", diagram=CO_KEY, items=[it("k1", "Stroke volume = blood out of one ventricle per beat", "bullet"),
               it("k2", "Stroke volume = full volume − volume left", "eq"), it("k3", "Cardiac output = heart rate × stroke volume", "good")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Per beat, then per minute", diagram=CO_WORK, items=[
               it("s1", "Full 120 mL · left 50 mL"), it("s2", "Stroke volume = 120 − 50 = 70 mL", "eq"),
               it("s3", "70 beats/min × 70 mL = 4900 mL/min", "eq"), it("s4", "≈ 4.9 L/min: all your blood, about once a minute", "answer")]),
          dict(from_="why", section="WHY IT WORKS", items=[it("why", "Each beat sends out one stroke volume · count the beats in a minute", "good")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ 4900 L/min   ✓ 4900 mL/min = 4.9 L/min", "warn"),
               it("m2", "✗ Stroke volume = 120 mL   ✓ 120 − 50 = 70 mL", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=CO_TRY, items=[it("try", "Athlete: 50 beats/min, stroke volume 100 mL. Cardiac output?", "bullet"),
               it("ans1", "50 × 100 = 5000 mL/min = 5.0 L/min", "answer"), it("ans2", "Same output, fewer beats: a trained heart pumps more per beat", "good")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Stroke volume = full − left · cardiac output = rate × stroke volume · ÷ 1000 for liters", "good")])])

# =====================================================================
# apx-07  Reading blood pressure (problem)
# =====================================================================
check(120 - 80, 40); check(round(80 + 40 / 3, 1), 93.3); check(130 - 85, 45); check(85 + 45 // 3, 100); check(45 % 3, 0)
def bp_wave(sys_, dia):
    def f(t):
        ph = (t % 0.8) / 0.8
        return dia + (sys_ - dia) * (math.sin(math.pi / 2 * ph / 0.15) if ph < 0.15 else ((1 - ph) / 0.85) ** 1.6)
    return f
def bp_chart(sys_, dia, labels=True, pp=True, show_pp=None, show_map=None, mapv=None, map_txt=""):
    P, p = chart(130, 40, 560, 420, 2.6, 140, [0, 0.8, 1.6, 2.4], [60, 80, 100, 120, 140], "time (seconds)", "pressure (mmHg)", ymin=60)
    p.append(curve([P(t, v) for t, v in sample(bp_wave(sys_, dia), 0, 2.4, 240)], BAD, w=6))
    pk = P(0.8 + 0.12, sys_); tr = P(1.6 - 0.001, dia)
    if labels:
        p += [lab(pk[0], pk[1] - 22, f"systolic {sys_}", 28, BAD), lab(tr[0] - 6, tr[1] + 34, f"diastolic {dia}", 28, BLUE, "right")]
    if pp:
        p += [arrow(P(2.5, dia), P(2.5, sys_), ACC, show=show_pp), arrow(P(2.5, sys_), P(2.5, dia), ACC, show=show_pp),
              lab(712, P(0, (sys_ + dia) / 2 + 7)[1], f"PP {sys_ - dia}", 28, ACC, "left", show=show_pp)]
    if mapv is not None:
        p += [wire(P(0, mapv), P(2.6, mapv), w=4, color=GOOD, dash=[12, 8], show=show_map),
              lab(712, P(0, mapv)[1] + 26, map_txt, 28, GOOD, "left", show=show_map)]
    return {"w": 860, "h": 560, "parts": p}
BP_KEY = bp_chart(120, 80, show_pp=2, show_map=3, mapv=80 + 40 / 3, map_txt="MAP 93")
BP_WORK = bp_chart(120, 80, show_pp=1, show_map=3, mapv=80 + 40 / 3, map_txt="MAP 93")
BP_TRY = bp_chart(130, 85, show_pp=1, show_map=2, mapv=100, map_txt="MAP 100")
lesson(pre="apx", n=7, slug="blood-pressure", event="anatomy", kind="problem", screen="Reading Blood Pressure, Step by Step",
  title="Reading Blood Pressure, Step by Step: Systolic, Diastolic, Pulse Pressure and MAP", topic="systolic and diastolic pressure, pulse pressure and mean arterial pressure",
  tags=["blood pressure", "systolic", "diastolic", "pulse pressure", "mean arterial pressure", "MAP", "cardiovascular system", "anatomy and physiology"],
  lines=[("hook", "A nurse reads your blood pressure as one twenty over eighty. What do those two numbers mean, and what else can we figure out from them?"),
         ("q", "For a reading of one twenty over eighty, find the pulse pressure and the mean arterial pressure."),
         ("strat1", "Here is our strategy. Name the two numbers. Subtract them to get the pulse pressure. Then use it to find the average pressure."),
         ("k1", "Here's key concept one. The top number is the highest pressure, when the heart squeezes. It's called the systolic pressure."),
         ("k2", "Here's key concept two. The bottom number is the lowest pressure, when the heart relaxes and refills. It's called the diastolic pressure."),
         ("k3", "Here's key concept three. Pulse pressure is the difference between the two. It's the bump you feel as your pulse."),
         ("k4", "And key concept four. Mean arterial pressure is the average push on your organs. It's the bottom number, plus one third of the pulse pressure."),
         ("s1", "Let's start with step one. The top number, one twenty, is systolic. The bottom number, eighty, is diastolic. Both are in millimeters of mercury."),
         ("s2", "Now for step two. One twenty minus eighty is forty. That's the pulse pressure."),
         ("s3", "Now for step three. Divide forty by three. That's about thirteen point three."),
         ("s4", "Eighty plus thirteen point three is about ninety three. So the mean arterial pressure is about ninety three millimeters of mercury."),
         ("why", "Why not just take the halfway point, one hundred? In each beat, the heart spends about two thirds of the time relaxing. So the average sits closer to the bottom number."),
         ("m1", "A common mistake: adding one third of the pulse pressure to the top number. Always start from the bottom number."),
         ("m2", "Another one: mixing up the two numbers. The systolic pressure is always the bigger one, when the heart squeezes."),
         ("try", "Now it's your turn. A reading is one thirty over eighty five. Find the pulse pressure and the mean arterial pressure."),
         ("pause", PAUSE),
         ("ans1", "The pulse pressure is one thirty minus eighty five, which is forty five."),
         ("ans2", "One third of forty five is fifteen. Eighty five plus fifteen is one hundred. So the mean arterial pressure is one hundred millimeters of mercury."),
         ("recap", "To recap: the reading is systolic over diastolic. Pulse pressure is the difference. Mean arterial pressure is the bottom number plus one third of the pulse pressure."),
         ("cta", EVENTS["anatomy"]["cta_line"])],
  scenes=[dict(from_="hook", section="THE CHALLENGE", diagram=bp_chart(120, 80, labels=False, pp=False), items=[it("hook", "120 over 80: what do the numbers mean?", "bullet"),
               it("q", "Find the pulse pressure and the mean arterial pressure", "note")]),
          dict(from_="strat1", section="STRATEGY", items=[it("strat1", "Name the numbers → subtract → bottom + ⅓ of the difference", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", diagram=BP_KEY, items=[it("k1", "Systolic (top): highest, heart squeezing", "bullet"),
               it("k2", "Diastolic (bottom): lowest, heart refilling", "bullet"), it("k3", "Pulse pressure = systolic − diastolic", "eq"),
               it("k4", "Mean arterial pressure = diastolic + ⅓ × pulse pressure", "good")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Subtract, then a third", diagram=BP_WORK, items=[
               it("s1", "120 = systolic · 80 = diastolic (mmHg)"), it("s2", "Pulse pressure = 120 − 80 = 40", "eq"),
               it("s3", "⅓ × 40 ≈ 13.3", "eq"), it("s4", "MAP = 80 + 13.3 ≈ 93 mmHg", "answer")]),
          dict(from_="why", section="WHY IT WORKS", items=[it("why", "The heart relaxes about ⅔ of each beat → the average sits nearer the bottom number", "good")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ 120 + ⅓ × 40   ✓ 80 + ⅓ × 40", "warn"),
               it("m2", "✗ Diastolic on top   ✓ systolic is always the bigger number", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=BP_TRY, items=[it("try", "130 over 85: pulse pressure and mean arterial pressure?", "bullet"),
               it("ans1", "Pulse pressure = 130 − 85 = 45", "eq"), it("ans2", "MAP = 85 + ⅓ × 45 = 85 + 15 = 100 mmHg", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Systolic / diastolic · pulse pressure = difference · MAP = diastolic + ⅓ pulse pressure", "good")])])

# =====================================================================
# apx-08  Tracing the nephron (concept)
# =====================================================================
check(round(125 * 60 * 24 / 1000), 180)          # a filtration rate of about 125 mL/min ≈ 180 L/day
def wavy(x0, x1, y, amp=14, n=4, steps=40):
    return [(x0 + (x1 - x0) * i / steps, y + amp * math.sin(2 * math.pi * n * i / steps)) for i in range(steps + 1)]
def nephron(shows=(None,) * 5):
    s1, s2, s3, s4, s5 = shows
    p = [circ(115, 120, 58, RED_BG, None, id="glom"), circ(115, 120, 74, None, None),
         curve(wavy(189, 330, 120), ACC), curve([(330, 120), (370, 150), (370, 470)], ACC), curve([(370, 470), (375, 500), (405, 510), (435, 500), (440, 470)], ACC),
         curve([(440, 470), (440, 210)], ACC), curve(wavy(440, 690, 200, 12, 4), ACC), curve([(690, 200), (720, 200)], ACC),
         curve([(720, 40), (720, 520)], BLUE, w=10), arrow((720, 520), (720, 552), BLUE),
         lab(115, 226, "glomerulus", 28, BAD, show=s1), lab(300, 74, "proximal tubule", 28, ACC, show=s2),
         lab(405, 552, "loop of Henle", 28, ACC, show=s3), lab(565, 160, "distal tubule", 28, ACC, show=s4),
         lab(700, 300, "collecting", 28, BLUE, "right", show=s5), lab(700, 334, "duct → urine", 28, BLUE, "right", show=s5)]
    return {"w": 860, "h": 580, "parts": p}
NEPH_TRY = {"w": 860, "h": 420, "parts": [{"k": "table", "at": [10, 20], "cw": 200, "ch": 80, "head": True, "size": 30,
             "rows": [["substance", "in filtrate?", "in urine?"], ["X", "yes", "none"], ["Y", "none", "lots"]]},
            lab(735, 148, "filtered, then", 26, GOOD, show=1), lab(735, 178, "reabsorbed", 26, GOOD, show=1),
            lab(735, 230, "secreted", 30, BAD, show=2),
            lab(430, 360, "urine = filtered − reabsorbed + secreted", 32, ACC)]}
lesson(pre="apx", n=8, slug="nephron", event="anatomy", kind="concept", screen="Tracing the Nephron, Step by Step",
  title="How the Nephron Makes Urine, Step by Step: Filtration, Reabsorption and Secretion", topic="the nephron: filtration, reabsorption and secretion",
  tags=["nephron", "kidney", "glomerulus", "loop of Henle", "filtration", "reabsorption", "secretion", "ADH", "excretory system", "anatomy and physiology"],
  lines=[("hook", "Every day, your kidneys filter about one hundred eighty liters of fluid. But you only make about one and a half liters of urine. Where does the rest go?"),
         ("goal", "By the end, you'll be able to trace fluid through a nephron, and tell whether a substance was filtered, reabsorbed, or secreted."),
         ("k1", "Here's key idea one. A nephron is a tiny tube that makes urine. Each kidney has about a million of them."),
         ("k2", "Here's key idea two. Three things happen. Filtration pushes fluid out of the blood. Reabsorption takes useful things back. Secretion adds extra wastes into the tube."),
         ("k3", "And key idea three. What ends up in the urine is what was filtered, minus what was reabsorbed, plus what was secreted."),
         ("s1", "Let's start with stop one, a ball of capillaries called the glomerulus. Blood pressure pushes water, salts, glucose, and urea into the tube."),
         ("s1b", "Blood cells and big proteins are too large, so they stay in the blood."),
         ("s2", "Now for stop two, the proximal tubule. It takes back all the glucose and amino acids, and about two thirds of the water and salt."),
         ("s3", "Now for stop three, the loop of Henle. Water leaves on the way down. Salt is pumped out on the way up. This makes the deep kidney very salty."),
         ("s4", "Now for stop four, the distal tubule. It fine tunes the salt, and secretes extra potassium and acid into the tube."),
         ("s5", "And stop five, the collecting duct. A hormone called A D H opens water channels here. More A D H means more water goes back, and darker urine."),
         ("why", "Why filter so much, then take most of it back? It clears wastes from the blood quickly. The body just reclaims what it wants to keep."),
         ("m1", "A common mistake: thinking glucose in the urine is normal. Healthy kidneys take back all of it. Glucose in the urine is a sign of diabetes."),
         ("m2", "Another one: mixing up secretion and reabsorption. Secretion moves things into the tube. Reabsorption moves things back into the blood."),
         ("try", "Now it's your turn. Substance X is in the filtrate, but none is in the urine. Substance Y is not in the filtrate at all, but there's lots of it in the urine. What happened to each?"),
         ("pause", PAUSE),
         ("ans1", "Let's start with X. It was filtered, then completely reabsorbed, just like glucose."),
         ("ans2", "Now for Y. It never got through the glomerulus. So it must have been secreted, moved from the blood into the tubule."),
         ("recap", "To recap: filtration at the glomerulus, most reabsorption in the proximal tubule, water and salt in the loop of Henle, then fine tuning before the urine leaves."),
         ("cta", EVENTS["anatomy"]["cta_line"])],
  scenes=[dict(from_="hook", section="WHAT WE'LL LEARN", items=[it("hook", "180 L filtered a day → only about 1.5 L of urine", "bullet"),
               it("goal", "Trace the nephron · filtered, reabsorbed or secreted?", "good")]),
          dict(from_="k1", section="KEY IDEAS", items=[it("k1", "Nephron: a tiny tube that makes urine (about a million per kidney)", "bullet"),
               it("k2", "Filtration: blood → tube · reabsorption: tube → blood · secretion: blood → tube", "bullet"),
               it("k3", "Urine = filtered − reabsorbed + secreted", "eq")]),
          dict(from_="s1", section="STEP BY STEP", head="Follow the filtrate", diagram=nephron((0, 2, 3, 4, 5)), items=[
               it("s1", "Glomerulus: water, salts, glucose, urea filtered"), it("s1b", "Blood cells, big proteins stay in the blood", "note"),
               it("s2", "Proximal tubule: ALL glucose back, ⅔ of water and salt"), it("s3", "Loop of Henle: water out going down, salt out going up"),
               it("s4", "Distal tubule: fine-tune salt · secrete K⁺ and acid"), it("s5", "Collecting duct: ADH → more water back", "good")]),
          dict(from_="why", section="WHY IT WORKS", items=[it("why", "Filter a lot fast, then reclaim what the body wants to keep", "good")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Glucose in urine is normal   ✓ it's all reabsorbed (sign of diabetes)", "warn"),
               it("m2", "✗ Secretion = reabsorption   ✓ secretion INTO the tube, reabsorption OUT", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=NEPH_TRY, items=[it("try", "X: in filtrate, none in urine. Y: none filtered, lots in urine. What happened?", "bullet"),
               it("ans1", "X: filtered, then completely reabsorbed (like glucose)", "answer"), it("ans2", "Y: not filtered → it must be SECRETED", "answer")]),
          dict(from_="recap", section="RECAP", diagram=nephron((None,) * 5), items=[it("recap", "Glomerulus filters · proximal reabsorbs most · loop: water and salt · distal + collecting duct fine-tune", "good")])])

# =====================================================================
# apx-09  The action potential (concept)
# =====================================================================
def ap(t, t0=1.0):
    t -= t0
    if t < 0: return -70.0
    if t < 0.6: return -70 + 15 * ss(0, 0.6, t)
    if t < 1.1: return -55 + 85 * ss(0.6, 1.1, t)
    if t < 2.0: return 30 - 110 * ss(1.1, 2.0, t)
    return -80 + 10 * ss(2.0, 3.5, t)
check(ap(1.0), -70.0); check(round(ap(1.6)), -55); check(round(ap(2.1)), 30); check(round(ap(3.0)), -80); check(round(ap(4.5)), -70)
def ap_chart(t0=1.0, marks=(), extra=()):
    P, p = chart(150, 40, 620, 440, 6, 40, [0, 1, 2, 3, 4, 5, 6], [-80, -40, 0, 40], "time (milliseconds)", "voltage (mV)", ymin=-90)
    p += [wire(P(0, -70), P(6, -70), w=3, color=MUTED, dash=[10, 8]), lab(P(6, 0)[0], P(0, -70)[1] + 30, "rest −70", 24, MUTED, "right"),
          wire(P(0, -55), P(6, -55), w=3, color=BAD, dash=[4, 8]), lab(P(6, 0)[0], P(0, -55)[1] - 12, "threshold −55", 24, BAD, "right")]
    p.append(curve([P(t, ap(t, t0)) for t, _ in sample(lambda t: 0, 0, 6, 240)], ACC, w=6))
    for t, s, dx, dy, sh in marks:
        x, y = P(t, ap(t, t0)); p += [dot(x, y, 10, INK, show=sh), lab(x + dx, y + dy, s, 32, INK, show=sh)]
    return {"w": 860, "h": 580, "parts": p + list(extra)}
AP_WORK = ap_chart(marks=[(1.3, "1", -26, -14, 0), (1.85, "2", -30, 10, 1), (2.55, "3", 30, 10, 2), (3.0, "4", 0, 44, 3), (4.4, "5", 0, -22, 4)])
check(round(ap(1.85)), -12); check(round(ap(2.55)), -25)
TRY_T0 = 0.6
TRY_PTS = [(1.45, "A", -32, 10), (2.15, "B", 32, 10), (2.6, "C", 0, 44), (5.2, "D", 0, -22)]
assert ap(1.45, TRY_T0) > -55 and ap(1.4, TRY_T0) < ap(1.5, TRY_T0)                       # A: rising, above threshold
assert ap(2.1, TRY_T0) > ap(2.2, TRY_T0) and ap(2.15, TRY_T0) > -70                         # B: falling
assert ap(2.6, TRY_T0) < -75; check(ap(5.2, TRY_T0), -70.0)                                 # C: undershoot · D: rest
AP_TRY = ap_chart(TRY_T0, marks=[(t, s, dx, dy, None) for t, s, dx, dy in TRY_PTS])
lesson(pre="apx", n=9, slug="action-potential", event="anatomy", kind="concept", screen="The Action Potential, Step by Step",
  title="The Action Potential, Step by Step: Threshold, Sodium In, Potassium Out", topic="resting potential, threshold, depolarization, repolarization and the refractory period",
  tags=["action potential", "neuron", "resting potential", "depolarization", "repolarization", "hyperpolarization", "refractory period", "nervous system", "anatomy and physiology"],
  lines=[("hook", "Every thought you have, and every move you make, runs on tiny electrical spikes in your neurons. Let's read one, step by step."),
         ("goal", "By the end, you'll be able to name each phase of an action potential on a voltage trace, and say which ions are moving."),
         ("k1", "Here's key idea one. At rest, the inside of a neuron is negative, about minus seventy millivolts. That's the resting potential."),
         ("k2", "Here's key idea two. Sodium is mostly outside the cell, and potassium is mostly inside. When their channels open, each one rushes across."),
         ("k3", "And key idea three. A neuron fires only if it reaches threshold, about minus fifty five millivolts. It's all or nothing. Every spike is the same size."),
         ("s1", "Let's start with step one. A stimulus nudges the voltage up from minus seventy, toward threshold."),
         ("s2", "Now for step two, depolarization. At threshold, sodium channels fly open. Sodium rushes in, and the voltage shoots up to about plus thirty."),
         ("s3", "Now for step three, repolarization. Sodium channels close, and potassium channels open. Potassium flows out, and the voltage falls."),
         ("s4", "Step four, hyperpolarization. The potassium channels close slowly, so the voltage dips below rest, to about minus eighty."),
         ("s5", "And step five. The sodium potassium pump and leak channels bring it back to minus seventy, ready to fire again."),
         ("s6", "During the spike, the neuron can't fire again at all. That's the absolute refractory period. During the dip, it needs a bigger push. That's the relative refractory period."),
         ("why", "Why does this matter? The refractory period keeps the signal moving one way, down the axon. It also limits how fast a neuron can fire."),
         ("m1", "A common mistake: thinking sodium flows out during repolarization. Sodium comes in on the way up. Potassium goes out on the way down."),
         ("m2", "Another one: thinking a stronger stimulus makes a bigger spike. Every spike is the same height. A stronger stimulus makes spikes come more often."),
         ("try", "Now it's your turn. Here's a new trace, with four points marked by letters. Name the phase at each point."),
         ("pause", PAUSE),
         ("ans1", "Point A is on the way up. That's depolarization, with sodium rushing in. Point B is on the way down. That's repolarization, with potassium flowing out."),
         ("ans2", "Point C dips below rest. That's hyperpolarization. And point D is back at rest, at minus seventy millivolts."),
         ("recap", "To recap: rest at minus seventy, threshold at minus fifty five, sodium in on the way up, potassium out on the way down, then a dip, and back to rest."),
         ("cta", EVENTS["anatomy"]["cta_line"])],
  scenes=[dict(from_="hook", section="WHAT WE'LL LEARN", diagram=ap_chart(), items=[it("hook", "Neurons talk with tiny electrical spikes", "bullet"),
               it("goal", "Name each phase · which ions move", "good")]),
          dict(from_="k1", section="KEY IDEAS", items=[it("k1", "Resting potential: inside ≈ −70 mV", "bullet"),
               it("k2", "Na⁺ mostly outside · K⁺ mostly inside", "bullet"), it("k3", "Threshold ≈ −55 mV · all or nothing", "good")]),
          dict(from_="s1", section="STEP BY STEP", head="Read the trace", diagram=AP_WORK, items=[
               it("s1", "Stimulus: −70 → threshold"), it("s2", "Depolarization: Na⁺ IN → +30 mV"), it("s3", "Repolarization: K⁺ OUT → falls"),
               it("s4", "Hyperpolarization: dips to −80"), it("s5", "Pump + leak channels → back to −70"),
               it("s6", "Spike: absolute refractory · dip: relative refractory", "note")]),
          dict(from_="why", section="WHY IT MATTERS", items=[it("why", "Refractory period → one-way signal, and a top speed for firing", "good")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Na⁺ flows out on the way down   ✓ Na⁺ in going up, K⁺ out going down", "warn"),
               it("m2", "✗ Stronger stimulus → bigger spike   ✓ same height, more often", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=AP_TRY, items=[it("try", "Name the phase at A, B, C and D", "bullet"),
               it("ans1", "A: depolarization (Na⁺ in) · B: repolarization (K⁺ out)", "answer"), it("ans2", "C: hyperpolarization · D: resting potential", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "−70 rest → −55 threshold → Na⁺ in, up → K⁺ out, down → dip → rest", "good")])])

# =====================================================================
# apx-10  Blood glucose feedback (concept)
# =====================================================================
def norm_g(t): return 90.0 if t < 0.5 else 90 + 70 * ((t - 0.5) / 0.75) * math.exp(1 - (t - 0.5) / 0.75)
def t1_g(t): return 90.0 if t < 0.5 else 90 + 170 * (1 - math.exp(-(t - 0.5) / 0.8))
check(round(norm_g(1.25)), 160); assert norm_g(4) < 100 and t1_g(4) > 240
def box2(x, y, w, h, l1, l2, fill, col, show=None, size=26):
    return [rect(x, y, w, h, None, fill, show=show), lab(x + w / 2, y + h / 2 - 6, l1, size, col, show=show), lab(x + w / 2, y + h / 2 + size + 2, l2, size, col, show=show)]
def loop(shows=(None,) * 5):
    a, b, c, d, e = shows
    return {"w": 860, "h": 560, "parts": [
        *box2(290, 220, 280, 110, "normal", "blood sugar", GREEN_BG, GOOD, size=28),
        rect(290, 20, 280, 90, "blood sugar HIGH", RED_BG, 28, BAD, show=a), arrow((430, 218), (430, 114), BAD, show=a), lab(445, 172, "meal", 24, MUTED, "left", show=a),
        *box2(600, 20, 250, 90, "β cells", "release insulin", SOFT, ACC, show=b), arrow((572, 65), (598, 65), ACC, show=b),
        *box2(600, 220, 250, 110, "cells take in", "glucose", SOFT, ACC, show=c), arrow((725, 112), (725, 218), ACC, show=c), arrow((598, 275), (574, 275), GOOD, show=c),
        rect(290, 440, 280, 90, "blood sugar LOW", BLUE_BG, 28, BLUE, show=d), arrow((430, 332), (430, 436), BLUE, show=d), lab(445, 390, "fasting", 24, MUTED, "left", show=d),
        *box2(10, 440, 250, 90, "α cells", "release glucagon", SOFT, ACC, show=d), arrow((288, 485), (262, 485), ACC, show=d),
        *box2(10, 220, 250, 110, "liver releases", "glucose", SOFT, ACC, show=e), arrow((135, 438), (135, 332), ACC, show=e), arrow((262, 275), (288, 275), GOOD, show=e)]}
DIAB = {"w": 860, "h": 420, "parts": [{"k": "table", "at": [0, 30], "cw": 286, "ch": 80, "head": True, "size": 26,
         "rows": [["", "type 1", "type 2"], ["insulin made?", "no: β cells destroyed", "yes"], ["cells respond?", "yes", "poorly (resistance)"],
                  ["managed with", "insulin", "diet, exercise, medicine"]]}]}
def glucose_try():
    P, p = chart(140, 40, 640, 420, 4, 300, [0, 1, 2, 3, 4], [50, 100, 150, 200, 250, 300], "hours after the meal", "blood glucose (mg/dL)", ymin=50)
    p += [curve([P(t, norm_g(t)) for t, _ in sample(lambda t: 0, 0, 4, 120)], GOOD), lab(P(4, 0)[0], P(0, norm_g(4))[1] - 40, "typical", 26, GOOD, "right"),
          curve([P(t, t1_g(t)) for t, _ in sample(lambda t: 0, 0, 4, 120)], BAD, show=1), lab(P(4, 0)[0], P(0, 280)[1], "type 1, no insulin", 26, BAD, "right", show=1),
          arrow(P(0.5, 230), P(0.5, 100), MUTED), lab(P(0.5, 0)[0], P(0, 245)[1], "meal", 26, MUTED)]
    return {"w": 860, "h": 580, "parts": p}
lesson(pre="apx", n=10, slug="glucose-feedback", event="anatomy", kind="concept", screen="Blood Sugar Feedback, Step by Step",
  title="Insulin and Glucagon, Step by Step: Blood Sugar Feedback and Type 1 vs Type 2 Diabetes", topic="insulin, glucagon, negative feedback and diabetes",
  tags=["insulin", "glucagon", "blood glucose", "negative feedback", "homeostasis", "diabetes", "pancreas", "endocrine system", "anatomy and physiology"],
  lines=[("hook", "You eat a big bowl of pasta, and sugar floods your blood. The next morning, you skip breakfast. Yet your blood sugar stays in a narrow range. How?"),
         ("goal", "By the end, you'll be able to trace the insulin and glucagon feedback loop, and explain the difference between type one and type two diabetes."),
         ("k1", "Here's key idea one. Homeostasis means keeping the inside of the body steady. Before eating, blood glucose stays around seventy to one hundred milligrams per deciliter."),
         ("k2", "Here's key idea two. In negative feedback, the body's response pushes a change back the other way, like a thermostat."),
         ("k3", "And key idea three. The pancreas holds the controls. Beta cells make insulin, which lowers blood sugar. Alpha cells make glucagon, which raises it."),
         ("s1", "Let's start with scenario one, after a meal. Glucose from the food enters the blood, and blood sugar rises."),
         ("s2", "Beta cells in the pancreas sense the rise, and release insulin."),
         ("s3", "Insulin tells muscle and fat cells to take in glucose, and tells the liver to store it as glycogen. Blood sugar falls back to normal."),
         ("s4", "Now for scenario two, skipping breakfast. Blood sugar slowly falls. Alpha cells sense the drop, and release glucagon."),
         ("s5", "Glucagon tells the liver to break glycogen back into glucose, and release it. Blood sugar rises back to normal."),
         ("s6", "Now, diabetes. In type one diabetes, the immune system destroys the beta cells, so no insulin is made. People need insulin shots or a pump."),
         ("s7", "In type two diabetes, insulin is still made, but cells stop responding to it well. That's called insulin resistance. It's often managed with diet, exercise, and medicine."),
         ("why", "Why use two hormones? With one to push down and one to push up, the body can correct a change in either direction."),
         ("m1", "A common mistake: mixing up glucagon and glycogen. Glucagon is the hormone. Glycogen is the stored form of glucose, in the liver and muscles."),
         ("m2", "Another one: thinking type two means no insulin at all. In type two, the body usually makes insulin, but the cells don't respond well."),
         ("try", "Now it's your turn. A person with type one diabetes eats a meal, and forgets their insulin. What happens to their blood sugar, and why?"),
         ("pause", PAUSE),
         ("ans1", "Their blood sugar rises, and stays high. Their beta cells can't make insulin, so the loop never kicks in."),
         ("ans2", "Without insulin, muscle and fat cells can't take in much glucose, so it builds up in the blood. That's why they need insulin with meals."),
         ("recap", "To recap: when sugar is high, beta cells release insulin, and cells take in glucose. When sugar is low, alpha cells release glucagon, and the liver releases glucose."),
         ("cta", EVENTS["anatomy"]["cta_line"])],
  scenes=[dict(from_="hook", section="WHAT WE'LL LEARN", items=[it("hook", "Big meal, skipped breakfast · blood sugar stays steady. How?", "bullet"),
               it("goal", "The insulin–glucagon loop · type 1 vs type 2 diabetes", "good")]),
          dict(from_="k1", section="KEY IDEAS", items=[it("k1", "Homeostasis: fasting glucose ≈ 70 to 100 mg/dL", "bullet"),
               it("k2", "Negative feedback: the response reverses the change", "bullet"), it("k3", "Pancreas: β cells → insulin ↓ · α cells → glucagon ↑", "good")]),
          dict(from_="s1", section="STEP BY STEP", head="The feedback loop", diagram=loop((0, 1, 2, 3, 4)), items=[
               it("s1", "After a meal: blood sugar rises"), it("s2", "β cells release insulin"), it("s3", "Cells take in glucose · liver stores glycogen → back to normal", "good"),
               it("s4", "Fasting: sugar falls → α cells release glucagon"), it("s5", "Liver breaks glycogen → glucose → back to normal", "good")]),
          dict(from_="s6", section="STEP BY STEP", head="When the loop breaks", diagram=DIAB, items=[
               it("s6", "Type 1: β cells destroyed → no insulin → insulin shots or pump", "bullet"),
               it("s7", "Type 2: insulin made, cells resist it → diet, exercise, medicine", "bullet")]),
          dict(from_="why", section="WHY IT WORKS", items=[it("why", "One hormone pushes down, one pushes up → corrects either direction", "good")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Glucagon = glycogen   ✓ glucagon: hormone · glycogen: stored glucose", "warn"),
               it("m2", "✗ Type 2 = no insulin   ✓ insulin is made, cells don't respond", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=glucose_try(), items=[it("try", "Type 1, meal, no insulin: what happens to blood sugar? Why?", "bullet"),
               it("ans1", "Rises and STAYS high: no β cells → no insulin", "answer"), it("ans2", "Cells can't take in glucose → it builds up in the blood", "good")]),
          dict(from_="recap", section="RECAP", diagram=loop(), items=[it("recap", "High → β cells → insulin → cells take in glucose · low → α cells → glucagon → liver releases", "good")])])

# =====================================================================
# mtx-05  Relative humidity and dew point (problem)
# =====================================================================
def sat(T):                                               # saturation mixing ratio, g/kg at 1000 mb (Magnus formula)
    e = 6.112 * math.exp(17.67 * T / (T + 243.5)); return 622 * e / (1000 - e)
CAP = {5: 5.5, 10: 7.7, 15: 10.8, 20: 14.9, 25: 20.3, 30: 27.6}
for T, w in CAP.items(): assert abs(sat(T) - w) < 0.06, (T, sat(T))
check(round(100 * CAP[15] / CAP[30]), 39); check(round(100 * CAP[10] / CAP[25]), 38)
assert 1.8 < CAP[20] / CAP[10] < 2 and 1.8 < CAP[30] / CAP[20] < 2           # "almost doubles every ten degrees"
SAT_TABLE = {"k": "table", "at": [0, 10], "cw": 215, "ch": 62, "head": True, "size": 26,
             "rows": [["°C", "holds (g/kg)"], *[[str(T), str(w)] for T, w in CAP.items()]]}
def cups(pairs, shows=(None,) * 4, x0=470, base=520, k=13):
    """For each (label, T, Td): a box for what the air could hold, filled with what it has."""
    p = []
    for i, (name, T, Td) in enumerate(pairs):
        x = x0 + i * 200; cap, have = CAP[T] * k, CAP[Td] * k; sh_box, sh_pct = shows[2 * i], shows[2 * i + 1]
        p += [rect(x, base - cap, 150, cap, None, WHITE, show=sh_box), rect(x + 6, base - have, 138, have - 6, None, BLUE_BG, stroke=False, show=sh_box),
              lab(x + 75, base + 34, name, 26, INK, show=sh_box), lab(x + 75, base + 64, f"{T} °C", 26, BAD, show=sh_box),
              lab(x + 75, base - cap - 18, f"{round(100 * CAP[Td] / CAP[T])}%", 34, ACC, show=sh_pct)]
    return p
RH_WORK = {"w": 860, "h": 600, "parts": [SAT_TABLE] + cups([("6 am", 15, 15), ("3 pm", 30, 15)], (0, 1, 2, 4))}
RH_TRY = {"w": 860, "h": 600, "parts": [SAT_TABLE] + cups([("7 am", 10, 10), ("3 pm", 25, 10)], (None, 1, None, 2))}
lesson(pre="mtx", n=5, slug="relative-humidity", event="meteo", kind="problem", screen="Relative Humidity, Step by Step",
  title="Relative Humidity vs Dew Point, Step by Step: Why Afternoons Feel Drier", topic="dew point, saturation and relative humidity",
  tags=["relative humidity", "dew point", "saturation", "water vapor", "mixing ratio", "fog", "meteorology"],
  lines=[("hook", "On a summer morning, the air feels damp and foggy. By the afternoon, it feels dry. But the amount of water in the air hardly changed. What's going on?"),
         ("q", "At dawn, the temperature and the dew point are both fifteen degrees Celsius. By three in the afternoon, it's thirty degrees, but the dew point is still fifteen. Find the relative humidity at each time."),
         ("strat1", "Here is our strategy. Use the dew point to find how much water vapor is in the air. Use the temperature to find how much it could hold. Then divide."),
         ("k1", "Here's key concept one. Warm air can hold much more water vapor than cold air. The amount almost doubles for every ten degrees."),
         ("k2", "Here's key concept two. The dew point is the temperature the air must cool to, to become saturated. It tells you how much water vapor is really there."),
         ("k3", "And key concept three. Relative humidity compares the two. It's the water vapor the air has, divided by the most it could hold, times one hundred."),
         ("s1", "Let's start with step one. From the table, air at fifteen degrees can hold about ten point eight grams of water vapor per kilogram."),
         ("s2", "At dawn, the dew point equals the temperature. The air has ten point eight, out of a possible ten point eight. That's one hundred percent. Hello, fog!"),
         ("s3", "Now for step two, the afternoon. The dew point is still fifteen, so the air still has about ten point eight grams."),
         ("s4", "But at thirty degrees, the air could hold about twenty seven point six grams."),
         ("s5", "Ten point eight over twenty seven point six is about zero point three nine. So the relative humidity has dropped to about thirty nine percent."),
         ("why", "Why does this happen? The sun warms the air, which raises how much it could hold. The water in it stays the same, so the percentage falls."),
         ("m1", "A common mistake: thinking high relative humidity always means lots of water. Cold air at one hundred percent can hold less water than hot air at forty percent."),
         ("m2", "Another one: dividing the wrong way. The dew point gives the water you have, on top. The temperature gives the most you could hold, on the bottom."),
         ("try", "Now it's your turn. The dew point stays at ten degrees all day. At seven in the morning, it's ten degrees. At three in the afternoon, it's twenty five. Find the relative humidity at each time."),
         ("pause", PAUSE),
         ("ans1", "At seven, the temperature equals the dew point, so the relative humidity is one hundred percent."),
         ("ans2", "At three, it's seven point seven over twenty point three, which is about thirty eight percent. Same water, much lower humidity."),
         ("recap", "To recap: the dew point tells you the water the air has. The temperature tells you the most it could hold. Divide them to get the relative humidity."),
         ("cta", EVENTS["meteo"]["cta_line"])],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[it("hook", "Damp, foggy morning · dry afternoon · same water in the air?", "bullet"),
               it("q", "Dawn: T = 15 °C, dew point 15 °C · 3 pm: T = 30 °C, dew point 15 °C → relative humidity?", "note")]),
          dict(from_="strat1", section="STRATEGY", items=[it("strat1", "Dew point → water it HAS · temperature → most it COULD hold · divide", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", diagram={"w": 860, "h": 600, "parts": [SAT_TABLE]}, items=[it("k1", "Warm air holds more: almost ×2 every 10 °C", "bullet"),
               it("k2", "Dew point = the water vapor actually there", "bullet"), it("k3", "RH = has ÷ could hold × 100", "eq")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Has ÷ could hold", diagram=RH_WORK, items=[
               it("s1", "15 °C air can hold ≈ 10.8 g/kg"), it("s2", "Dawn: 10.8 ÷ 10.8 = 100% (fog!)", "eq"),
               it("s3", "3 pm: dew point still 15 → has ≈ 10.8 g/kg"), it("s4", "30 °C air could hold ≈ 27.6 g/kg"),
               it("s5", "10.8 ÷ 27.6 ≈ 0.39 → RH ≈ 39%", "answer")]),
          dict(from_="why", section="WHY IT WORKS", items=[it("why", "Warming raises what the air COULD hold · the water stays the same → RH falls", "good")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ High RH = lots of water   ✓ cold air at 100% can hold less than hot air at 40%", "warn"),
               it("m2", "✗ Temperature on top   ✓ dew point's water ÷ temperature's capacity", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=RH_TRY, items=[it("try", "Dew point 10 °C all day · 7 am: 10 °C · 3 pm: 25 °C → RH each time?", "bullet"),
               it("ans1", "7 am: T = dew point → 100%", "eq"), it("ans2", "3 pm: 7.7 ÷ 20.3 ≈ 38%", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Dew point → water it has · temperature → most it could hold · RH = has ÷ could hold", "good")])])

# =====================================================================
# mtx-06  Weather fronts (concept)
# =====================================================================
COLD, WARM, OCC = "#2f6fd6", "#d0453a", "#7b3fb8"
def tri(x, y, col, up=True, s=20):
    d = -1 if up else 1; return {"k": "poly", "pts": [[x - s, y], [x + s, y], [x, y + d * 1.5 * s]], "color": col}
def half(x, y, col, up=True, r=18):
    a0 = math.pi if up else 0
    return {"k": "poly", "pts": [[round(x + r * math.cos(a0 + math.pi * i / 16), 1), round(y + r * math.sin(a0 + math.pi * i / 16), 1)] for i in range(17)], "color": col}
def front(kind, y, x0=40, x1=560, show=None):
    xs = [x0 + 40 + 80 * i for i in range(int((x1 - x0) / 80))]
    if kind == "stationary":
        p = [curve([(x0 + 80 * i, y), (x0 + 80 * (i + 1), y)], COLD if i % 2 == 0 else WARM, w=8) for i in range(int((x1 - x0) / 80))]
        p += [tri(x, y, COLD) if i % 2 == 0 else half(x, y, WARM, up=False) for i, x in enumerate(xs)]
    else:
        col = {"cold": COLD, "warm": WARM, "occluded": OCC}[kind]
        p = [curve([(x0, y), (x1, y)], col, w=8)]
        p += [tri(x, y, col) if kind == "cold" or (kind == "occluded" and i % 2 == 0) else half(x, y, col) for i, x in enumerate(xs)]
    for q in p: q["show"] = show
    return p
def fronts(shows=(None,) * 4, rows=range(4)):
    p = []
    for i, (kind, col) in enumerate([("cold", COLD), ("warm", WARM), ("stationary", INK), ("occluded", OCC)]):
        if i not in rows: continue
        y = 90 + 130 * i; p += front(kind, y, show=shows[i]); p.append(lab(590, y + 10, f"{kind} front", 32, col, "left", show=shows[i]))
    p += [arrow((820, 560), (820, 480), MUTED), lab(820, 590, "moving", 24, MUTED)]
    return {"w": 860, "h": 600, "parts": p}
FRONT_TRY = {"w": 860, "h": 470, "parts": [{"k": "table", "at": [0, 20], "cw": 286, "ch": 86, "head": True, "size": 24,
              "rows": [["", "station 1", "station 2"], ["before", "warm, humid, S winds", "high clouds thicken"],
                       ["passing", "storms, wind → NW", "long, steady rain"], ["after", "10 °C colder", "warmer"]]},
             lab(429, 420, "cold front", 34, COLD, show=1), lab(715, 420, "warm front", 34, WARM, show=2)]}
lesson(pre="mtx", n=6, slug="weather-fronts", event="meteo", kind="concept", screen="Weather Fronts, Step by Step",
  title="Weather Fronts, Step by Step: Cold, Warm, Stationary and Occluded", topic="air masses, front symbols, front clouds and wind shifts",
  tags=["weather fronts", "cold front", "warm front", "stationary front", "occluded front", "air mass", "weather map", "meteorology"],
  lines=[("hook", "On a weather map, colored lines with triangles and bumps mark where air masses meet. Each one brings its own kind of weather."),
         ("goal", "By the end, you'll be able to read the four front symbols, and name a front from what a weather station sees as it passes."),
         ("k1", "Here's key idea one. An air mass is a huge body of air with about the same temperature and humidity. A front is the boundary between two air masses."),
         ("k2", "Here's key idea two. The triangles or half circles point the way the front is moving."),
         ("s1", "Let's start with the cold front, a blue line with triangles. Cold air pushes under warm air, and shoves it up steeply."),
         ("s1b", "That builds tall thunderstorm clouds, and a short burst of heavy rain. Afterward, it turns cooler and drier, and the pressure rises."),
         ("s2", "Next, the warm front, a red line with half circles. Warm air slides gently up over cold air, along a long, shallow slope."),
         ("s2b", "So the clouds arrive in order. First wispy cirrus, then thicker sheets, then low gray clouds with long, steady rain. Afterward, it turns warmer."),
         ("s3", "A stationary front alternates blue triangles and red half circles, on opposite sides. Neither air mass is winning, so the weather can stall for days."),
         ("s4", "And an occluded front is purple, with triangles and half circles on the same side. It forms when a fast cold front catches up to a warm front."),
         ("s5", "Watch the wind, too. In the Northern Hemisphere, winds usually blow from the south ahead of a cold front, then shift to the northwest after it passes."),
         ("why", "Why the difference? A cold front's steep slope lifts air fast, making storms. A warm front's gentle slope lifts air slowly, making wide, layered clouds."),
         ("m1", "A common mistake: thinking the symbols point toward the cold air. They point in the direction the front is moving."),
         ("m2", "Another one: mixing up stationary and occluded. Stationary has symbols on opposite sides. Occluded has both on the same side, and it's purple."),
         ("try", "It's your turn now. Look at what two weather stations saw. Read each column, from before to after, and name the front that passed."),
         ("pause", PAUSE),
         ("ans1", "Station one saw a cold front. Storms, a wind shift to the northwest, and a sudden temperature drop are its signature."),
         ("ans2", "Station two saw a warm front. Thickening high clouds, then long, steady rain, then warmer air."),
         ("recap", "To recap: cold fronts are blue triangles with short, strong storms. Warm fronts are red half circles with steady rain. Stationary alternates, and occluded is purple."),
         ("cta", EVENTS["meteo"]["cta_line"])],
  scenes=[dict(from_="hook", section="WHAT WE'LL LEARN", diagram=fronts(), items=[it("hook", "Lines with triangles and bumps: where air masses meet", "bullet"),
               it("goal", "Read the four symbols · name a front from a station's weather", "good")]),
          dict(from_="k1", section="KEY IDEAS", items=[it("k1", "Air mass: same temperature and humidity · front: the boundary", "bullet"),
               it("k2", "Triangles and half circles point the way the front MOVES", "good")]),
          dict(from_="s1", section="STEP BY STEP", head="Cold and warm fronts", diagram=fronts((0, 2, None, None), rows=(0, 1)), items=[
               it("s1", "Cold front: blue triangles · cold air shoves warm air up steeply"), it("s1b", "Thunderstorms, short heavy rain → cooler, drier, pressure rises", "note"),
               it("s2", "Warm front: red half circles · warm air slides up a gentle slope"), it("s2b", "Cirrus → thicker sheets → steady rain → warmer", "note")]),
          dict(from_="s3", section="STEP BY STEP", head="Stationary and occluded", diagram=fronts((None, None, 0, 1)), items=[
               it("s3", "Stationary: alternating, opposite sides · weather stalls"), it("s4", "Occluded: purple, same side · cold front catches the warm front"),
               it("s5", "Cold front wind shift: S ahead → NW behind (N. Hemisphere)", "good")]),
          dict(from_="why", section="WHY IT WORKS", items=[it("why", "Steep cold front → fast lift → storms · gentle warm front → slow lift → layered clouds", "good")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Symbols point at the cold air   ✓ they point the way the front moves", "warn"),
               it("m2", "✗ Stationary = occluded   ✓ opposite sides vs same side (purple)", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=FRONT_TRY, items=[it("try", "Read each station's weather. Which front passed?", "bullet"),
               it("ans1", "Station 1: COLD front (storms, NW wind, temperature drop)", "answer"), it("ans2", "Station 2: WARM front (thickening clouds, steady rain, warmer)", "answer")]),
          dict(from_="recap", section="RECAP", diagram=fronts(), items=[it("recap", "Cold: blue ▲, short storms · warm: red ●, steady rain · stationary alternates · occluded purple", "good")])])

# =====================================================================
# mtx-07  Lapse rates and stability (problem)
# =====================================================================
check(round(20 - 6.5 * 1, 1), 13.5); check(20 - 10 * 1, 10); check(30 - 12 * 1, 18); check(30 - 10 * 1, 20)
def stab(T0, env, show_env=None, show_par=None, show_cmp=None):
    P, p = chart(130, 110, 650, 380, 35, 2, [0, 5, 10, 15, 20, 25, 30, 35], [0, 1, 2], "temperature (°C)", "height (km)")
    Te, Tp = T0 - env, T0 - 10
    p += [dot(*P(T0, 0), 14, INK), lab(P(T0, 0)[0] + 20, P(T0, 0)[1] - 18, f"{T0} °C", 26, INK, "left"),
          curve([P(T0, 0), P(T0 - 2 * env, 2)], INK, w=6, show=show_env), curve([(560, 30), (620, 30)], INK, w=6, show=show_env), lab(632, 39, "air around", 26, INK, "left", show=show_env),
          curve([P(T0, 0), P(T0 - 20, 2)], ACC, [12, 10], w=6, show=show_par), curve([(560, 72), (620, 72)], ACC, [12, 10], w=6, show=show_par), lab(632, 81, "parcel", 26, ACC, "left", show=show_par),
          wire(P(0, 1), P(35, 1), w=3, color=GREY, dash=[6, 8])]
    left_par = Tp < Te
    R_, L_ = (Te, Tp) if left_par else (Tp, Te)
    cR, cL = (INK, ACC) if left_par else (ACC, INK); sR, sL = (show_env, show_par) if left_par else (show_par, show_env)
    p += [dot(*P(Te, 1), 12, INK, show=show_env), dot(*P(Tp, 1), 12, ACC, show=show_par),
          lab(P(R_, 1)[0] + 20, P(0, 1)[1] - 14, f"{R_:g}", 30, cR, "left", show=sR), lab(P(L_, 1)[0] - 20, P(0, 1)[1] + 38, f"{L_:g}", 30, cL, "right", show=sL)]
    return {"w": 860, "h": 580, "parts": p}
lesson(pre="mtx", n=7, slug="stability", event="meteo", kind="problem", screen="Stable or Unstable Air, Step by Step",
  title="Stable or Unstable Air? Lift a Parcel and Compare Lapse Rates, Step by Step", topic="air parcels, the dry adiabatic lapse rate, environmental lapse rates and stability",
  tags=["atmospheric stability", "lapse rate", "dry adiabatic lapse rate", "environmental lapse rate", "air parcel", "thunderstorms", "meteorology"],
  lines=[("hook", "Some days, puffy clouds grow into towering thunderstorms. Other days, the sky stays flat and calm. The difference is called stability, and we can test it with a bubble of air."),
         ("q", "A weather balloon measures the air. The surface is twenty degrees Celsius, and the air cools six point five degrees for every kilometer up. Is the air stable or unstable?"),
         ("strat1", "Here is our strategy. Lift an imaginary bubble of air one kilometer. Find its temperature, and compare it with the air around it."),
         ("k1", "Here's key concept one. A bubble of rising air is called a parcel. As it rises, the pressure drops, so it expands and cools."),
         ("k2", "Here's key concept two. A dry parcel cools at about ten degrees per kilometer. That's called the dry adiabatic lapse rate."),
         ("k3", "Here's key concept three. The air around the parcel has its own cooling rate. A weather balloon measures it."),
         ("k4", "And key concept four. A parcel colder than the air around it is denser, so it sinks back. That's stable. A warmer parcel keeps rising. That's unstable."),
         ("s1", "Let's start with step one. Lift the parcel one kilometer. It cools ten degrees, from twenty down to ten degrees Celsius."),
         ("s2", "Now for step two. The air around it cools six point five degrees per kilometer. At one kilometer, it's twenty minus six point five, which is thirteen point five."),
         ("s3", "Now for step three, compare. The parcel is ten degrees, but the air around it is thirteen point five. The parcel is colder and heavier."),
         ("s4", "So it sinks back down. The air is stable. Clouds stay flat, and the sky stays calm."),
         ("why", "Why does this work? Think of a hot air balloon. Warmer than the air around it, it floats up. Colder, it sinks."),
         ("m1", "A common mistake: comparing the parcel with its own starting temperature. Always compare it with the air around it, at the same height."),
         ("m2", "Another one: thinking a rising parcel warms up. Rising air always cools. The question is whether it cools faster or slower than the air around it."),
         ("try", "Now it's your turn. On a hot afternoon, the surface is thirty degrees, and the air cools twelve degrees per kilometer. Lift a dry parcel one kilometer. Stable, or unstable?"),
         ("pause", PAUSE),
         ("ans1", "The parcel cools ten degrees, to twenty. The air around it cools twelve degrees, to eighteen."),
         ("ans2", "The parcel is two degrees warmer than the air around it, so it keeps rising. The air is unstable. Watch for growing clouds!"),
         ("recap", "To recap: lift the parcel at ten degrees per kilometer, and compare it with the air around it at the same height. Colder sinks, so it's stable. Warmer rises, so it's unstable."),
         ("cta", EVENTS["meteo"]["cta_line"])],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[it("hook", "Towering storms one day, flat calm the next: stability", "bullet"),
               it("q", "Surface 20 °C · the air cools 6.5 °C per km → stable or unstable?", "note")]),
          dict(from_="strat1", section="STRATEGY", items=[it("strat1", "Lift a parcel 1 km → its temperature vs the air around it", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", items=[it("k1", "Parcel: a bubble of air · rises → expands → cools", "bullet"),
               it("k2", "Dry parcel cools ≈ 10 °C per km (dry adiabatic lapse rate)", "bullet"), it("k3", "The air around it: its own rate, from a weather balloon", "bullet"),
               it("k4", "Parcel colder → sinks: STABLE · warmer → rises: UNSTABLE", "good")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Lift, then compare", diagram=stab(20, 6.5, show_env=1, show_par=0, show_cmp=2), items=[
               it("s1", "Parcel: 20 − 10 = 10 °C at 1 km", "eq"), it("s2", "Air around: 20 − 6.5 = 13.5 °C at 1 km", "eq"),
               it("s3", "10 < 13.5 → parcel colder, heavier"), it("s4", "It sinks back → STABLE (flat clouds, calm)", "answer")]),
          dict(from_="why", section="WHY IT WORKS", items=[it("why", "Like a hot air balloon: warmer than around it floats, colder sinks", "good")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Compare with its starting temperature   ✓ compare with the air around it, same height", "warn"),
               it("m2", "✗ A rising parcel warms   ✓ it always cools: faster or slower than its surroundings?", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=stab(30, 12, show_env=1, show_par=1, show_cmp=2), items=[
               it("try", "Surface 30 °C · the air cools 12 °C per km · lift a dry parcel 1 km", "bullet"),
               it("ans1", "Parcel 30 − 10 = 20 °C · air around 30 − 12 = 18 °C", "eq"), it("ans2", "Parcel warmer → keeps rising → UNSTABLE", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Parcel cools 10 °C/km · compare at the same height · colder: stable · warmer: unstable", "good")])])

# =====================================================================
# mtx-08  Coriolis, friction and Buys Ballot's law (concept)
# =====================================================================
def geo(show_path=None, show_bal=None, show_sfc=None):
    p = []
    for y, mb in [(110, 996), (230, 1000), (350, 1004), (470, 1008)]:
        p += [wire((20, y), (780, y), w=3, color=GREY), lab(24, y - 10, f"{mb} mb", 22, MUTED, "left")]
    p += [lab(400, 50, "LOW", 36, BAD), lab(400, 550, "HIGH", 36, BLUE)]
    path = [(x, 190 + 230 * math.exp(-(x - 100) / 110)) for x in range(100, 661, 20)]
    p += [curve(path, ACC, w=6, show=show_path), arrow(path[-1], (700, 190), ACC, show=show_path),
          arrow((700, 190), (700, 110), BAD, show=show_bal), lab(715, 140, "pressure", 24, BAD, "left", show=show_bal),
          arrow((700, 190), (700, 270), BLUE, show=show_bal), lab(715, 260, "Coriolis", 24, BLUE, "left", show=show_bal),
          arrow((140, 450), (420, 290), GOOD, show=show_sfc), lab(440, 300, "surface wind", 26, GOOD, "left", show=show_sfc),
          lab(440, 330, "crosses toward the low", 24, GOOD, "left", show=show_sfc)]
    return {"w": 860, "h": 580, "parts": p}
check(round(math.degrees(math.atan2(450 - 290, 420 - 140))), 30)
def spin(cx, cy, ccw, inward, col, label, show=None):
    p = [circ(cx, cy, 44, WHITE, label, size=40, tc=col, show=show)]
    for k in range(4):
        th = k * math.pi / 2; pts = []
        for i in range(13):
            t = i / 12; a = th + (-1 if ccw else 1) * 1.3 * t; r = (190 - 100 * t) if inward else (90 + 100 * t)
            pts.append((round(cx + r * math.cos(a), 1), round(cy + r * math.sin(a), 1)))
        p += [curve(pts[:-1], col, w=5, show=show), arrow(pts[-3], pts[-1], col, show=show)]
    return p
SPIN = {"w": 860, "h": 560, "parts": spin(215, 270, True, True, BAD, "L", show=0) + spin(645, 270, False, False, BLUE, "H", show=0) +
        [lab(215, 520, "low: in, counterclockwise", 26, BAD, show=0), lab(645, 520, "high: out, clockwise", 26, BLUE, show=0), lab(430, 40, "Northern Hemisphere", 28, INK)]}
def buys(show_low=None, show_s=None):
    return {"w": 860, "h": 580, "parts": [lab(780, 50, "N ↑", 30, MUTED),
            arrow((60, 300), (330, 300), BLUE), lab(195, 270, "wind from the west", 26, BLUE),
            circ(400, 300, 34, SOFT, "you", size=22, tc=INK), arrow((440, 300), (560, 300), MUTED), lab(575, 308, "you face east", 26, MUTED, "left"),
            wire((400, 262), (400, 150), w=4, color=BAD, dash=[10, 8], show=show_low), lab(400, 120, "LOW (on your left)", 34, BAD, show=show_low),
            lab(400, 470, "Southern Hemisphere: flipped,", 26, INK, show=show_s), lab(400, 506, "low on your right (to the south)", 26, INK, show=show_s)]}
lesson(pre="mtx", n=8, slug="coriolis-winds", event="meteo", kind="concept", screen="Why Winds Curve, Step by Step",
  title="Why Winds Curve: Pressure, Coriolis, Friction and Buys Ballot's Law, Step by Step", topic="the pressure gradient force, the Coriolis effect, friction and Buys Ballot's law",
  tags=["Coriolis effect", "pressure gradient force", "geostrophic wind", "isobars", "Buys Ballot's law", "low pressure", "friction", "meteorology"],
  lines=[("hook", "Air flows from high pressure toward low pressure. So why doesn't the wind blow straight into a storm? Instead, it spins around it."),
         ("goal", "By the end, you'll know why winds blow along the isobars, why lows spin counterclockwise in the north, and how to find the low with your back to the wind."),
         ("k1", "Here's key idea one. Isobars are lines of equal pressure. A force pushes air from high pressure toward low pressure, straight across the isobars."),
         ("k2", "Here's key idea two. Earth spins under the moving air. In the Northern Hemisphere, moving air curves to the right. That's called the Coriolis effect."),
         ("k3", "And key idea three. Near the ground, friction slows the wind. Slower wind gets turned less."),
         ("s1", "Let's start high above the ground. Air starts moving toward the low, and the Coriolis effect turns it to the right."),
         ("s2", "It keeps turning until the two forces balance. Then the wind blows parallel to the isobars. That's called the geostrophic wind."),
         ("s3", "Now come down to the surface. Friction slows the wind, so the turning gets weaker. The wind crosses the isobars a little, toward the low."),
         ("s4", "Around a low in the Northern Hemisphere, that makes winds spiral in, counterclockwise. Around a high, they spiral out, clockwise."),
         ("s5", "In the Southern Hemisphere, everything flips. Lows spin clockwise."),
         ("s6", "This gives a handy rule, called Buys Ballot's law. In the Northern Hemisphere, stand with your back to the wind. Low pressure is on your left."),
         ("why", "Why doesn't air just rush into the low? The Coriolis effect keeps turning it sideways, so it circles the low instead of filling it quickly."),
         ("m1", "A common mistake: thinking the Coriolis effect makes the wind faster. It only changes the wind's direction, never its speed."),
         ("m2", "Another one: thinking sinks drain the other way because of the Coriolis effect. A sink is far too small. It matters for big systems, like storms."),
         ("try", "Now it's your turn. You're in the Northern Hemisphere, and the wind is blowing from the west. Which way is the low pressure?"),
         ("pause", PAUSE),
         ("ans1", "Stand with your back to the wind. Wind from the west means you face east. Low pressure is on your left, so it's to the north."),
         ("ans2", "Bonus: in the Southern Hemisphere, the rule flips. The low would be on your right, to the south."),
         ("recap", "To recap: pressure pushes air toward the low, Coriolis turns it right in the north, and friction lets it cross toward the low. Back to the wind, low on the left."),
         ("cta", EVENTS["meteo"]["cta_line"])],
  scenes=[dict(from_="hook", section="WHAT WE'LL LEARN", items=[it("hook", "Air goes from high to low pressure… so why does it spin around storms?", "bullet"),
               it("goal", "Winds along isobars · lows spin counterclockwise (north) · back to the wind", "good")]),
          dict(from_="k1", section="KEY IDEAS", items=[it("k1", "Isobars: equal pressure · pressure force: high → low, across them", "bullet"),
               it("k2", "Coriolis: moving air turns RIGHT (Northern Hemisphere)", "bullet"), it("k3", "Friction near the ground: slower wind, less turning", "good")]),
          dict(from_="s1", section="STEP BY STEP", head="From aloft to the ground", diagram=geo(show_path=0, show_bal=1, show_sfc=2), items=[
               it("s1", "Aloft: air heads for the low, Coriolis turns it right"), it("s2", "Forces balance → wind parallel to isobars (geostrophic)", "good"),
               it("s3", "Surface: friction → wind crosses toward the low")]),
          dict(from_="s4", section="STEP BY STEP", head="Spin and the rule", diagram=SPIN, items=[
               it("s4", "North: lows spiral in counterclockwise, highs out clockwise"), it("s5", "South: everything flips"),
               it("s6", "Buys Ballot's law: back to the wind → low on your LEFT (north)", "good")]),
          dict(from_="why", section="WHY IT WORKS", items=[it("why", "Coriolis keeps turning the air sideways → it circles the low instead of filling it", "good")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Coriolis speeds up the wind   ✓ it only turns it", "warn"),
               it("m2", "✗ Sinks drain backward down south   ✓ far too small: Coriolis is for storms", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=buys(show_low=1, show_s=2), items=[it("try", "Northern Hemisphere · wind from the west · where is the low?", "bullet"),
               it("ans1", "Back to the wind → face east → low on your left: NORTH", "answer"), it("ans2", "Southern Hemisphere: flipped → low to the south", "good")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Pressure → toward the low · Coriolis → turns right (N) · friction → crosses in · back to wind, low on left", "good")])])

# =====================================================================
# xpl-07  Two-step equations on a balance scale (problem, Algebra Arcade)
# =====================================================================
check((20 - 5) // 3, 5); check(3 * 5 + 5, 20); check((21 + 7) // 4, 7); check(4 * 7 - 7, 21)
def scale(states, notes=()):
    """states: (left, right, show, hide) text pairs drawn in the same two pans; notes: (text, show, hide)."""
    p = [tri(430, 470, MUTED, up=True, s=46), wire((110, 400), (750, 400), w=10, color=INK),
         wire((210, 400), (210, 330), w=5, color=MUTED), wire((650, 400), (650, 330), w=5, color=MUTED)]
    for l, r, sh, hd in states:
        p += [rect(60, 220, 300, 110, l, SOFT, 50, ACC, show=sh, hide=hd), rect(500, 220, 300, 110, r, SOFT, 50, ACC, show=sh, hide=hd)]
    for txt, sh, hd in notes:
        p += [lab(210, 190, txt, 36, BAD, show=sh, hide=hd), lab(650, 190, txt, 36, BAD, show=sh, hide=hd)]
    return {"w": 860, "h": 560, "parts": p}
EQ_WORK = scale([("3x + 5", "20", None, 0), ("3x", "15", 0, 1), ("x", "5", 1, None)], [("− 5", 0, 1), ("÷ 3", 1, None)])
EQ_TRY = scale([("4x − 7", "21", None, 1), ("4x", "28", 1, 2), ("x", "7", 2, None)], [("+ 7", 1, 2), ("÷ 4", 2, None)])
lesson(pre="xpl", n=7, slug="two-step-equations", event="algebra", kind="problem", screen="Two-Step Equations, Step by Step",
  title="How to Solve Two-Step Equations, Step by Step: Keep the Scale Balanced", topic="solving two-step equations with inverse operations",
  tags=["two-step equations", "solving equations", "inverse operations", "balance scale", "pre-algebra", "algebra"],
  lines=[("hook", "An equation is like a balance scale. Both sides weigh the same. To find the mystery number, we keep the scale balanced while we unwrap it."),
         ("q", "Solve three x plus five equals twenty."),
         ("strat1", "Here is our strategy. Undo the steps in reverse order. First undo the adding. Then undo the multiplying."),
         ("k1", "Here's key concept one. Whatever you do to one side, do the same thing to the other side. Then the scale stays balanced."),
         ("k2", "Here's key concept two. Each operation has an opposite. Subtracting undoes adding, and dividing undoes multiplying."),
         ("k3", "And key concept three. Three x means three times x. To build the left side, x was multiplied by three, then five was added. So undo the adding first."),
         ("s1", "Let's start with step one. Take five away from both sides. Twenty minus five is fifteen. Now three x equals fifteen."),
         ("s2", "Now for step two. Three x means three groups of x. Divide both sides by three. Fifteen divided by three is five."),
         ("s3", "So x equals five."),
         ("s4", "Now check it. Three times five is fifteen, plus five is twenty. It works!"),
         ("why", "Why reverse order? It's like getting dressed. You put on socks, then shoes. To undress, you take off the shoes first."),
         ("m1", "A common mistake: changing only one side. If you take five off the left, you must take five off the right too, or the scale tips."),
         ("m2", "Another one: subtracting when the equation has a minus sign. To undo minus seven, you add seven."),
         ("try", "Now it's your turn. Solve four x minus seven equals twenty one."),
         ("pause", PAUSE),
         ("ans1", "First, undo the minus seven. Add seven to both sides. Twenty one plus seven is twenty eight, so four x equals twenty eight."),
         ("ans2", "Then divide both sides by four. Twenty eight divided by four is seven. So x equals seven. Check: four times seven is twenty eight, minus seven is twenty one."),
         ("recap", "To recap: do the same thing to both sides. Undo adding or subtracting first. Then undo multiplying. And always check your answer."),
         ("cta", EVENTS["algebra"]["cta_line"])],
  scenes=[dict(from_="hook", section="THE CHALLENGE", diagram=scale([("3x + 5", "20", None, None)]), items=[it("hook", "An equation is a balance scale", "bullet"),
               it("q", "Solve 3x + 5 = 20", "note")]),
          dict(from_="strat1", section="STRATEGY", items=[it("strat1", "Undo in reverse: adding first, then multiplying", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", items=[it("k1", "Same thing to BOTH sides → still balanced", "bullet"),
               it("k2", "Opposites: − undoes +, ÷ undoes ×", "bullet"), it("k3", "3x + 5: × 3 then + 5 → undo + 5 first", "good")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Unwrap x", diagram=EQ_WORK, items=[
               it("s1", "3x + 5 − 5 = 20 − 5 → 3x = 15", "eq"), it("s2", "3x ÷ 3 = 15 ÷ 3", "eq"), it("s3", "x = 5", "answer"),
               it("s4", "Check: 3 × 5 + 5 = 20 ✓", "good")]),
          dict(from_="why", section="WHY IT WORKS", items=[it("why", "Socks on, then shoes · shoes off first: undo in reverse order", "good")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Subtract 5 on one side only   ✓ both sides, every time", "warn"),
               it("m2", "✗ Undo − 7 by subtracting   ✓ add 7", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=EQ_TRY, items=[it("try", "Solve 4x − 7 = 21", "bullet"),
               it("ans1", "+ 7 to both sides → 4x = 28", "eq"), it("ans2", "÷ 4 → x = 7 · check: 4 × 7 − 7 = 21 ✓", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Same to both sides · undo + or − first · then × or ÷ · check", "good")])])

# =====================================================================
# xpl-08  Thevenin equivalent of a divider (problem, Circuit Lab)
# =====================================================================
def par(a, b): return a * b / (a + b)
check(12 * 12 / (4 + 12), 9.0); check(par(4, 12), 3.0); check(9 / (3 + 6), 1.0)
check(12 / (4 + par(12, 6)) * par(12, 6) / 6, 1.0)                 # the full circuit agrees: 1 A
check(20 * 10 / 20, 10.0); check(par(10, 10), 5.0); check(10 / (5 + 5), 1.0); check(20 / (10 + par(10, 5)) * par(10, 5) / 5, 1.0)
def comp(k, a, b, label=None, **kw): return kw_({"k": k, "a": list(a), "b": list(b), "label": label}, kw)
def divider(V, R1, R2, RL, load_show=None, load_hide=None, short_show=None, extra=()):
    p = [comp("R", (90, 110), (400, 110), f"{R1} Ω"), comp("R", (400, 110), (400, 470), f"{R2} Ω"), wire((400, 470), (90, 470)),
         comp("bat", (90, 470), (90, 110), f"{V} V", hide=short_show), wire((90, 470), (90, 110), color=GOOD, show=short_show),
         wire((400, 110), (560, 110)), wire((400, 470), (560, 470)), dot(560, 110, 12), dot(560, 470, 12)]
    if RL:
        p += [wire((560, 110), (730, 110), show=load_show, hide=load_hide), comp("R", (730, 110), (730, 470), f"{RL} Ω load", show=load_show, hide=load_hide),
              wire((730, 470), (560, 470), show=load_show, hide=load_hide)]
    return {"w": 860, "h": 580, "parts": p + list(extra)}
THEV_KEY = {"w": 860, "h": 580, "parts": [comp("bat", (120, 470), (120, 110), "V_th"), comp("R", (120, 110), (480, 110), "R_th"),
            wire((120, 470), (480, 470)), dot(480, 110, 12), dot(480, 470, 12),
            wire((480, 110), (680, 110), show=2), comp("R", (680, 110), (680, 470), "load", show=2), wire((680, 470), (480, 470), show=2),
            lab(300, 550, "any battery + resistor circuit, seen from two terminals", 26, MUTED)]}
THEV_WORK = divider(12, 4, 12, 6, load_hide=0, short_show=1, extra=[lab(600, 300, "V_th = 9 V", 34, GOOD, "left", show=0, hide=1),
            lab(600, 300, "R_th = 3 Ω", 34, GOOD, "left", show=2)])
THEV_EQ = {"w": 860, "h": 580, "parts": [comp("bat", (120, 470), (120, 110), "9 V"), comp("R", (120, 110), (480, 110), "3 Ω"),
           wire((480, 110), (680, 110)), comp("R", (680, 110), (680, 470), "6 Ω load"), wire((680, 470), (120, 470)),
           arrow((560, 150), (640, 150), BAD, show=0), lab(600, 200, "I = 1 A", 36, BAD, show=0)]}
THEV_TRY = divider(20, 10, 10, 5, extra=[lab(600, 520, "V_th = 10 V · R_th = 5 Ω", 30, GOOD, show=1), lab(600, 560, "I = 10 ÷ 10 = 1 A", 30, BAD, show=2)])
lesson(pre="xpl", n=8, slug="thevenin-equivalent", event="circuit", kind="problem", screen="Thevenin Equivalent, Step by Step",
  title="Thevenin Equivalent, Step by Step: Shrink a Circuit to One Battery and One Resistor", topic="Thevenin voltage, Thevenin resistance and the load current",
  tags=["Thevenin equivalent", "Thevenin theorem", "voltage divider", "load current", "Ohm's law", "circuits", "electronics"],
  lines=[("hook", "A battery and two resistors feed a load. Change the load, and you'd have to solve the whole circuit again, every time. Unless you shrink it first."),
         ("q", "A twelve volt battery feeds a four ohm resistor, then a twelve ohm resistor back to the battery. A six ohm load connects across the twelve ohm resistor. Find the load current."),
         ("strat1", "Here is our strategy. Remove the load. Replace everything else with one battery and one resistor. Then put the load back, and use Ohm's law."),
         ("k1", "Here's key concept one. Any circuit of batteries and resistors, seen from two terminals, acts like one battery in series with one resistor. That's called a Thevenin equivalent."),
         ("k2", "Here's key concept two. The Thevenin voltage is the voltage across the terminals, with no load attached."),
         ("k3", "And key concept three. The Thevenin resistance is what you'd measure between the terminals, with the battery replaced by a plain wire."),
         ("s1", "Let's start with step one. Remove the load. Now it's a voltage divider. Twelve volts, times twelve over sixteen, is nine volts. That's the Thevenin voltage."),
         ("s2", "Now for step two. Replace the battery with a wire. Seen from the terminals, the four ohm and twelve ohm resistors are now in parallel."),
         ("s3", "Four times twelve, over four plus twelve, is forty eight over sixteen. That's three ohms, the Thevenin resistance."),
         ("s4", "Now for step three. Put the six ohm load back. Nine volts, over three plus six ohms, is one amp."),
         ("why", "Why bother? Now you can try any load in one step. A three ohm load gets nine over six, which is one and a half amps. No need to redo the whole circuit."),
         ("m1", "A common mistake: leaving the battery in when you find the resistance. Replace the battery with a wire first."),
         ("m2", "Another one: including the load in the Thevenin resistance. Take the load out first, and put it back at the very end."),
         ("try", "Now it's your turn. A twenty volt battery feeds a ten ohm resistor, then another ten ohm resistor. A five ohm load connects across the second resistor. Find the load current."),
         ("pause", PAUSE),
         ("ans1", "With no load, the divider splits twenty volts in half, so the Thevenin voltage is ten volts. Ten in parallel with ten is five ohms."),
         ("ans2", "So the load current is ten volts, over five plus five ohms. That's one amp."),
         ("recap", "To recap: remove the load, and find the voltage across the terminals. Then replace the battery with a wire, and find the resistance. Then put the load back."),
         ("cta", EVENTS["circuit"]["cta_line"])],
  scenes=[dict(from_="hook", section="THE CHALLENGE", diagram=divider(12, 4, 12, 6), items=[it("hook", "Every new load means solving the whole circuit again… unless you shrink it", "bullet"),
               it("q", "12 V · 4 Ω then 12 Ω · 6 Ω load across the 12 Ω → load current?", "note")]),
          dict(from_="strat1", section="STRATEGY", items=[it("strat1", "Remove the load → one battery + one resistor → put the load back → Ohm's law", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", diagram=THEV_KEY, items=[it("k1", "Any battery-resistor circuit ≈ V_th in series with R_th", "bullet"),
               it("k2", "V_th = terminal voltage with NO load", "bullet"), it("k3", "R_th = resistance between terminals, battery → wire", "good")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Shrink it", diagram=THEV_WORK, items=[
               it("s1", "No load: V_th = 12 × 12 ÷ (4 + 12) = 9 V", "eq"), it("s2", "Battery → wire: 4 Ω and 12 Ω in parallel"),
               it("s3", "R_th = 4 × 12 ÷ (4 + 12) = 3 Ω", "eq")]),
          dict(from_="s4", section="WORKED SOLUTION", head="Put the load back", diagram=THEV_EQ, items=[it("s4", "I = 9 V ÷ (3 + 6) Ω = 1 A", "answer")]),
          dict(from_="why", section="WHY IT WORKS", items=[it("why", "Any new load in one step: 3 Ω → 9 ÷ (3 + 3) = 1.5 A", "good")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Keep the battery when finding R_th   ✓ replace it with a wire", "warn"),
               it("m2", "✗ Include the load in R_th   ✓ load out first, back in at the end", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=THEV_TRY, items=[it("try", "20 V · 10 Ω then 10 Ω · 5 Ω load → load current?", "bullet"),
               it("ans1", "V_th = 10 V · R_th = 10 ∥ 10 = 5 Ω", "eq"), it("ans2", "I = 10 ÷ (5 + 5) = 1 A", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "No load → V_th · battery → wire → R_th · I = V_th ÷ (R_th + load)", "good")])])

# =====================================================================
# xpl-09  Capacitors in series and parallel (problem, Circuit Lab)
# =====================================================================
check(par(6, 3), 2.0); check(par(6, 3) + 4, 6.0); check(par(4, 12), 3.0); check(par(4, 12) + 5, 8.0)
def caps(a, b, c, top_show=None, total=None, total_show=None, pair=None, pair_show=None):
    p = [wire((20, 290), (70, 290)), wire((790, 290), (840, 290)), dot(20, 290, 12), dot(840, 290, 12),
         wire((70, 290), (70, 150), (190, 150)), comp("C", (190, 150), (310, 150), f"{a} μF"), wire((310, 150), (490, 150)),
         comp("C", (490, 150), (610, 150), f"{b} μF"), wire((610, 150), (790, 150), (790, 290)),
         wire((70, 290), (70, 430), (370, 430)), comp("C", (370, 430), (490, 430), f"{c} μF"), wire((490, 430), (790, 430), (790, 290))]
    if pair: p += [rect(150, 70, 500, 130, None, "rgba(0,0,0,0)", stroke=GOOD, show=pair_show), lab(400, 240, pair, 32, GOOD, show=pair_show)]
    if total: p.append(lab(430, 540, total, 38, BAD, show=total_show))
    return {"w": 860, "h": 580, "parts": p}
CAP_KEY = {"w": 860, "h": 560, "parts": [lab(215, 40, "parallel: ADD", 32, GOOD), wire((80, 120), (80, 400)), wire((350, 120), (350, 400)),
           comp("C", (80, 170), (350, 170), "C₁"), comp("C", (80, 330), (350, 330), "C₂"), lab(215, 470, "C = C₁ + C₂", 34, GOOD),
           lab(645, 40, "series: product ÷ sum", 32, BAD, show=1), comp("C", (480, 250), (640, 250), "C₁", show=1), comp("C", (640, 250), (800, 250), "C₂", show=1),
           lab(645, 470, "C = C₁C₂ ÷ (C₁ + C₂)", 34, BAD, show=1)]}
lesson(pre="xpl", n=9, slug="capacitors-series-parallel", event="circuit", kind="problem", screen="Capacitors in Series and Parallel, Step by Step",
  title="Capacitors in Series and Parallel, Step by Step: The Reverse of Resistors", topic="combining capacitors in series and in parallel",
  tags=["capacitors", "series", "parallel", "capacitance", "microfarad", "circuits", "electronics"],
  lines=[("hook", "For resistors, series adds, and parallel gets smaller. Capacitors do the exact opposite. Let's see why, and use it to solve a circuit."),
         ("q", "A six microfarad and a three microfarad capacitor are in series. That pair is in parallel with a four microfarad capacitor. Find the total capacitance."),
         ("strat1", "Here is our strategy. Simplify from the inside out. Combine the series pair first. Then add the parallel branch."),
         ("k1", "Here's key concept one. Capacitors in parallel simply add. It's like making the plates bigger, so together they store more charge."),
         ("k2", "Here's key concept two. Capacitors in series combine like resistors in parallel. For two of them, it's product over sum."),
         ("k3", "And key concept three. A series combination is always smaller than its smallest capacitor."),
         ("s1", "Let's start with step one, the series pair. Six times three is eighteen. Six plus three is nine. Eighteen over nine is two microfarads."),
         ("s2", "Check: two is smaller than three, the smallest one. Good."),
         ("s3", "Now for step two. The two microfarad pair is in parallel with four microfarads. Parallel adds, so two plus four is six microfarads."),
         ("why", "Why the reverse? In parallel, the plates act like one bigger plate, so capacitance adds. In series, it's like the plates are farther apart, so capacitance drops."),
         ("m1", "A common mistake: using the resistor rules. For capacitors, parallel adds, and series uses product over sum."),
         ("m2", "Another one: skipping the check. A series pair must be smaller than its smallest capacitor. A parallel group must be bigger than its largest."),
         ("try", "Now it's your turn. A four microfarad and a twelve microfarad capacitor are in series. That pair is in parallel with a five microfarad capacitor. Find the total."),
         ("pause", PAUSE),
         ("ans1", "The series pair is four times twelve, over four plus twelve. That's forty eight over sixteen, which is three microfarads."),
         ("ans2", "Then add the parallel five. Three plus five is eight microfarads."),
         ("recap", "To recap: capacitors in parallel add. Capacitors in series use product over sum, and come out smaller than the smallest. Simplify from the inside out."),
         ("cta", EVENTS["circuit"]["cta_line"])],
  scenes=[dict(from_="hook", section="THE CHALLENGE", diagram=caps(6, 3, 4), items=[it("hook", "Capacitors: the reverse of resistors", "bullet"),
               it("q", "6 μF and 3 μF in series, in parallel with 4 μF → total?", "note")]),
          dict(from_="strat1", section="STRATEGY", items=[it("strat1", "Inside out: series pair first → then the parallel branch", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", diagram=CAP_KEY, items=[it("k1", "Parallel: C = C₁ + C₂ (bigger plates)", "bullet"),
               it("k2", "Series: C = C₁C₂ ÷ (C₁ + C₂)", "eq"), it("k3", "Series total < the smallest capacitor", "good")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Inside out", diagram=caps(6, 3, 4, pair="pair = 2 μF", pair_show=0, total="total = 2 + 4 = 6 μF", total_show=2), items=[
               it("s1", "Series: 6 × 3 ÷ (6 + 3) = 18 ÷ 9 = 2 μF", "eq"), it("s2", "Check: 2 < 3 ✓", "good"),
               it("s3", "Parallel: 2 + 4 = 6 μF", "answer")]),
          dict(from_="why", section="WHY IT WORKS", items=[it("why", "Parallel = bigger plates → adds · series = plates farther apart → smaller", "good")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Resistor rules   ✓ capacitors: parallel adds, series is product ÷ sum", "warn"),
               it("m2", "✗ Skip the check   ✓ series < smallest · parallel > largest", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=caps(4, 12, 5, pair="pair = 3 μF", pair_show=1, total="total = 3 + 5 = 8 μF", total_show=2), items=[
               it("try", "4 μF and 12 μF in series, in parallel with 5 μF → total?", "bullet"),
               it("ans1", "Series: 4 × 12 ÷ 16 = 3 μF", "eq"), it("ans2", "Parallel: 3 + 5 = 8 μF", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Parallel adds · series: product ÷ sum (smaller than the smallest) · inside out", "good")])])

# =====================================================================
# xpl-10  The LED current-limiting resistor (problem, Circuit Lab)
# =====================================================================
E12 = [10, 12, 15, 18, 22, 27, 33, 39, 47, 56, 68, 82]
def up_e12(r):
    for dec in (1, 10, 100, 1000):
        for v in E12:
            if v * dec >= r: return v * dec
check(round((9 - 2) / 0.020), 350); check(up_e12(350), 390); check(round((9 - 2) / 390 * 1000), 18)
check(round((5 - 2) / 0.015), 200); check(up_e12(200), 220); assert (5 - 2) / 220 < 0.015
BANDS = {"black": ("#222222", 0), "brown": ("#8b5a2b", 1), "red": ("#d63a2f", 2), "orange": ("#f08a24", 3), "white": ("#ffffff", 9)}
check([BANDS[c][1] for c in ("orange", "white")], [3, 9]); check([BANDS[c][1] for c in ("red", "red")], [2, 2])
def led(x, y1, y2, label, show=None):
    ym = (y1 + y2) / 2
    return [wire((x, y1), (x, ym - 24), show=show), wire((x, ym + 24), (x, y2), show=show),
            {"k": "poly", "pts": [[x - 28, ym - 24], [x + 28, ym - 24], [x, ym + 22]], "color": BAD, "show": show},
            wire((x - 28, ym + 24), (x + 28, ym + 24), w=7, color=INK, show=show),
            arrow((x + 34, ym - 6), (x + 66, ym - 34), BAD, show=show, head=14), arrow((x + 40, ym + 14), (x + 72, ym - 14), BAD, show=show, head=14),
            lab(x + 84, ym + 10, label, 28, BAD, "left", show=show)]
def led_circuit(V, VL, R="R = ?", extra=()):
    return {"w": 860, "h": 580, "parts": [comp("bat", (100, 470), (100, 110), f"{V} V"), comp("R", (100, 110), (520, 110), R), wire((520, 110), (560, 110))] +
            led(560, 110, 470, f"LED {VL} V") + [wire((560, 470), (100, 470))] + list(extra)}
def bands(colors, digits, show=None, y=40):
    p = [wire((120, y + 60), (220, y + 60), show=show), wire((640, y + 60), (740, y + 60), show=show), rect(220, y, 420, 120, None, "#f3dfb6", show=show)]
    for i, (c, d) in enumerate(zip(colors, digits)):
        x = 280 + i * 90; p += [rect(x, y, 50, 120, None, BANDS[c][0], show=show), lab(x + 25, y + 160, d, 30, INK, show=show)]
    p.append(rect(560, y, 30, 120, None, "#c9a227", stroke=False, show=show))
    return p
LED_WORK = led_circuit(9, 2, extra=[lab(340, 200, "9 − 2 = 7 V across R", 30, GOOD, show=0), lab(340, 400, "7 ÷ 0.020 = 350 Ω", 32, ACC, show=1)])
LED_PICK = {"w": 860, "h": 420, "parts": [lab(430, 30, "standard values: … 270 · 330 · 390 · 470 …", 30, MUTED)] +
            [lab(430, 90, "350 Ω → round UP → 390 Ω", 36, GOOD, show=0)] + bands(["orange", "white", "brown"], ["3", "9", "× 10"], show=1, y=150)}
LED_TRY = led_circuit(5, 2, extra=[lab(340, 200, "3 V ÷ 0.015 A = 200 Ω", 30, GOOD, show=1), lab(340, 400, "→ 220 Ω: red, red, brown", 30, ACC, show=2)])
lesson(pre="xpl", n=10, slug="led-resistor", event="circuit", kind="problem", screen="Choosing an LED Resistor, Step by Step",
  title="How to Choose an LED Resistor, Step by Step: Ohm's Law and the Color Code", topic="LED forward voltage, the current-limiting resistor, standard values and the color code",
  tags=["LED resistor", "current limiting resistor", "Ohm's law", "LED", "resistor color code", "circuits", "electronics"],
  lines=[("hook", "Connect an LED straight to a nine volt battery, and it can burn out in a flash. A single resistor saves it. But which resistor?"),
         ("q", "A nine volt battery powers a red LED. The LED needs about two volts, and twenty milliamps. Which resistor should we use?"),
         ("strat1", "Here is our strategy. Find the voltage the resistor must take. Divide by the current, using Ohm's law. Then pick a real resistor, and read its color code."),
         ("k1", "Here's key concept one. When an LED is on, the voltage across it stays nearly fixed. For a red LED, that's about two volts."),
         ("k2", "Here's key concept two. In a series loop, the voltages add up to the battery voltage. So the resistor takes whatever the LED doesn't."),
         ("k3", "And key concept three. Resistors come in standard values, like three thirty and three ninety ohms. Round up, so the current stays safe."),
         ("s1", "Let's start with step one. Nine volts minus two volts leaves seven volts across the resistor."),
         ("s2", "Now for step two. Twenty milliamps is zero point zero two amps. Seven divided by zero point zero two is three hundred fifty ohms."),
         ("s3", "Now for step three. Three fifty isn't a standard value, so round up to three ninety ohms. The current is about eighteen milliamps, just under the limit."),
         ("s4", "The color code for three ninety is orange, white, brown. Orange is three, white is nine, and brown means add one zero."),
         ("why", "Why does an LED need help? A tiny bit more voltage makes its current shoot up. The resistor sets the current, and keeps it steady."),
         ("m1", "A common mistake: dividing the full battery voltage by the current. Subtract the LED voltage first."),
         ("m2", "Another one: forgetting to change milliamps to amps. Twenty milliamps is zero point zero two amps, not twenty."),
         ("try", "Now it's your turn. A five volt supply powers an LED that needs two volts and fifteen milliamps. Find the resistor, round up to a standard value, and name its colors."),
         ("pause", PAUSE),
         ("ans1", "Five minus two is three volts. Three divided by zero point zero one five is two hundred ohms."),
         ("ans2", "Round up to two twenty ohms. That's red, red, brown."),
         ("recap", "To recap: the resistor takes the supply voltage minus the LED voltage. Divide by the current in amps. Then round up to a standard value."),
         ("cta", EVENTS["circuit"]["cta_line"])],
  scenes=[dict(from_="hook", section="THE CHALLENGE", diagram=led_circuit(9, 2), items=[it("hook", "LED straight on 9 V → burns out · one resistor saves it", "bullet"),
               it("q", "9 V battery · red LED: 2 V, 20 mA → which resistor?", "note")]),
          dict(from_="strat1", section="STRATEGY", items=[it("strat1", "Voltage across R → ÷ current → standard value → color code", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", items=[it("k1", "LED on: voltage nearly fixed (red ≈ 2 V)", "bullet"),
               it("k2", "Series loop: V_R = V_battery − V_LED", "eq"), it("k3", "Standard values (… 330, 390 …) → round UP", "good")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Ohm's law", diagram=LED_WORK, items=[
               it("s1", "V_R = 9 − 2 = 7 V", "eq"), it("s2", "R = 7 V ÷ 0.020 A = 350 Ω", "eq")]),
          dict(from_="s3", section="WORKED SOLUTION", head="Pick a real resistor", diagram=LED_PICK, items=[
               it("s3", "Round up: 390 Ω → I ≈ 18 mA (safe)", "answer"), it("s4", "Orange 3 · white 9 · brown × 10 = 390 Ω", "good")]),
          dict(from_="why", section="WHY IT WORKS", items=[it("why", "A little more voltage → LED current shoots up · R keeps it steady", "good")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ 9 V ÷ 0.02 A   ✓ (9 − 2) V ÷ 0.02 A", "warn"),
               it("m2", "✗ 7 ÷ 20   ✓ 20 mA = 0.020 A", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=LED_TRY, items=[it("try", "5 V supply · LED 2 V, 15 mA → resistor? standard value? colors?", "bullet"),
               it("ans1", "(5 − 2) ÷ 0.015 = 200 Ω", "eq"), it("ans2", "Round up → 220 Ω: red, red, brown", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "R = (V_supply − V_LED) ÷ I (in amps) · round up to a standard value", "good")])])

# =====================================================================
# hdx-14  Hardy-Weinberg carriers (problem)
# =====================================================================
q1 = math.sqrt(1 / 10000); check(round(q1, 4), 0.01); check(round(2 * (1 - q1) * q1, 4), 0.0198); check(round(1 / (2 * (1 - q1) * q1)), 51)
check(round(2 * (1 - q1) * q1 / (q1 * q1)), 198)
q2 = math.sqrt(1 / 400); check(round(q2, 4), 0.05); check(round(2 * (1 - q2) * q2, 4), 0.095)
def hw(p_txt, q_txt, cells, shows=(None,) * 4, extra=()):
    """A p/q square: the p rows and columns are drawn big, the q ones small (not to scale)."""
    x0, y0, P, Q = 200, 90, 330, 110
    p = [lab(x0 + P / 2, y0 - 22, p_txt, 32, ACC), lab(x0 + P + Q / 2, y0 - 22, q_txt, 32, BAD),
         lab(x0 - 20, y0 + P / 2 + 10, p_txt, 32, ACC, "right"), lab(x0 - 20, y0 + P + Q / 2 + 10, q_txt, 32, BAD, "right")]
    boxes = [(x0, y0, P, P, SOFT), (x0 + P, y0, Q, P, "#fde9c8"), (x0, y0 + P, P, Q, "#fde9c8"), (x0 + P, y0 + P, Q, Q, RED_BG)]
    for (x, y, w, h, f), (txt, sz), sh in zip(boxes, cells, shows):
        p.append(rect(x, y, w, h, txt, f, sz, INK, show=sh))
    return {"w": 860, "h": 580, "parts": p + list(extra)}
HW_KEY = hw("p", "q", [("p²", 44), ("pq", 30), ("pq", 30), ("q²", 30)], extra=[lab(430, 570, "p² + 2pq + q² = 1", 34, ACC)])
HW_WORK = hw("p = 0.99", "q = 0.01", [("p² ≈ 0.98", 34), ("pq", 26), ("pq", 26), ("", 26)], shows=(2, 3, 3, None),
             extra=[lab(x, y, s, sz, col, show=sh) for x, y, s, sz, col, sh in
                    [(585, 475, "q²", 26, BAD, None), (430, 560, "carriers = 2pq ≈ 0.0198 ≈ 1 in 50", 32, GOOD, 3)]])
HW_TRY = hw("p = 0.95", "q = 0.05", [("", 30), ("pq", 26), ("pq", 26), ("", 26)], shows=(None, 1, 1, None),
            extra=[lab(585, 475, "q²", 26, BAD), lab(430, 560, "2pq = 0.095 ≈ 9.5%", 32, GOOD, show=1)])
lesson(pre="hdx", n=14, slug="hardy-weinberg", event="heredity", kind="problem", screen="Hardy-Weinberg Carriers, Step by Step",
  title="Hardy-Weinberg, Step by Step: How Many People Carry a Rare Allele?", topic="allele frequencies, p squared plus 2pq plus q squared, and carrier frequency",
  tags=["Hardy-Weinberg", "allele frequency", "carrier frequency", "population genetics", "recessive allele", "p2 + 2pq + q2", "genetics"],
  lines=[("hook", "A rare recessive disorder affects one person in ten thousand. How many people carry the allele without knowing it? The answer is surprising."),
         ("q", "One in ten thousand people has a recessive disorder. Assuming Hardy Weinberg equilibrium, what fraction of people are carriers?"),
         ("strat1", "Here is our strategy. The affected fraction is q squared. Take its square root to get q. Then find p, and then two p q, the carriers."),
         ("k1", "Here's key concept one. For a gene with two alleles, p is how common the dominant allele is, and q is how common the recessive allele is. p plus q equals one."),
         ("k2", "Here's key concept two. In Hardy Weinberg equilibrium, the genotypes come out as p squared, two p q, and q squared. Together they add up to one."),
         ("k3", "And key concept three. Only people with two recessive alleles show a recessive trait. So the affected fraction is q squared."),
         ("s1", "Let's start with step one. q squared is one over ten thousand, or zero point zero zero zero one."),
         ("s2", "Now for step two. The square root of zero point zero zero zero one is zero point zero one. That's q."),
         ("s3", "Now for step three. p is one minus q, which is zero point nine nine."),
         ("s4", "Now for step four. Two p q is two, times zero point nine nine, times zero point zero one. That's about zero point zero two, or two percent."),
         ("s5", "That means about one person in fifty is a carrier. That's about two hundred times more carriers than affected people!"),
         ("why", "Why so many carriers? When an allele is rare, almost every copy is hiding in a carrier, paired with a dominant allele."),
         ("m1", "A common mistake: using the affected fraction as q. It's q squared, so take the square root first."),
         ("m2", "Another one: forgetting the two in two p q. A carrier can get the recessive allele from either parent."),
         ("try", "Now it's your turn. One in four hundred people has a recessive trait. What fraction of people are carriers?"),
         ("pause", PAUSE),
         ("ans1", "q squared is one over four hundred, so q is one over twenty, or zero point zero five. Then p is zero point nine five."),
         ("ans2", "Now the carriers. Two, times zero point nine five, times zero point zero five. That's zero point zero nine five, or about nine and a half percent."),
         ("recap", "To recap: the affected fraction is q squared. Take the square root for q. Then p is one minus q, and the carriers are two p q."),
         ("cta", EVENTS["heredity"]["cta_line"])],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[it("hook", "1 in 10,000 affected · how many hidden carriers?", "bullet"),
               it("q", "Recessive disorder, 1 in 10,000 · Hardy-Weinberg → carrier fraction?", "note")]),
          dict(from_="strat1", section="STRATEGY", items=[it("strat1", "Affected = q² → √ → q → p = 1 − q → carriers = 2pq", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", diagram=HW_KEY, items=[it("k1", "p = dominant allele · q = recessive allele · p + q = 1", "bullet"),
               it("k2", "Genotypes: p² + 2pq + q² = 1", "eq"), it("k3", "Affected (recessive trait) = q²", "good")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Square root first", diagram=HW_WORK, items=[
               it("s1", "q² = 1 ÷ 10,000 = 0.0001", "eq"), it("s2", "q = √0.0001 = 0.01", "eq"), it("s3", "p = 1 − 0.01 = 0.99", "eq"),
               it("s4", "2pq = 2 × 0.99 × 0.01 ≈ 0.0198 ≈ 2%", "eq"), it("s5", "≈ 1 in 50 are carriers (≈ 200 × the affected)", "answer")]),
          dict(from_="why", section="WHY IT WORKS", items=[it("why", "A rare allele hides almost entirely in carriers", "good")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ q = 0.0001   ✓ q² = 0.0001 → q = 0.01", "warn"),
               it("m2", "✗ Carriers = pq   ✓ 2pq (either parent)", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=HW_TRY, items=[it("try", "1 in 400 has a recessive trait → carrier fraction?", "bullet"),
               it("ans1", "q = √(1/400) = 0.05 · p = 0.95", "eq"), it("ans2", "2pq = 2 × 0.95 × 0.05 = 0.095 ≈ 9.5%", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Affected = q² → q = √ → p = 1 − q → carriers = 2pq", "good")])])

# =====================================================================
# hdx-15  Linked genes break Mendel's law (problem; State & National)
# =====================================================================
check(420 + 400 + 90 + 90, 1000); check(round(100 * (90 + 90) / 1000), 18)
check(92 + 88 + 11 + 9, 200); check(round(100 * (11 + 9) / 200), 10)
def chrom(x, y, l, r, cl, cr, show=None, w=300):
    return [rect(x, y - 22, w, 44, None, "#e9e3f7", show=show), wire((x + 40, y - 22), (x + 40, y + 22), w=8, color=cl, show=show),
            wire((x + w - 40, y - 22), (x + w - 40, y + 22), w=8, color=cr, show=show),
            lab(x + 40, y - 40, l, 48, cl, show=show), lab(x + w - 40, y - 40, r, 48, cr, show=show)]
LINK_KEY = {"w": 860, "h": 520, "parts": chrom(30, 170, "G", "N", ACC, ACC) + chrom(30, 350, "g", "n", BAD, BAD) +
            [lab(180, 450, "parent's two chromosomes", 26, MUTED), arrow((350, 260), (500, 260), MUTED, show=2), lab(425, 235, "crossover", 28, MUTED, show=2)] +
            chrom(530, 170, "G", "n", ACC, BAD, show=2) + chrom(530, 350, "g", "N", BAD, ACC, show=2) + [lab(680, 450, "recombinant chromosomes", 26, MUTED, show=2)]}
def bars(data, total, show_exp=None, extra=()):
    x0, y0, H = 90, 440, 330; mx = max(v for _, v, _ in data)
    p = [wire((x0 - 20, y0), (x0 + 4 * 175, y0), w=3, color=INK)]
    for i, (name, v, col) in enumerate(data):
        h = H * v / mx; x = x0 + i * 175
        p += [rect(x, y0 - h, 120, h, None, col), lab(x + 60, y0 - h - 12, str(v), 30, INK), lab(x + 60, y0 + 38, name, 24, INK)]
    ye = y0 - H * total / 4 / mx
    if show_exp is not False:
        p += [wire((x0 - 20, ye), (x0 + 4 * 175 - 40, ye), w=3, color=GOOD, show=show_exp), lab(x0 + 4 * 175 - 30, ye + 8, f"{total // 4} each", 26, GOOD, "left", show=show_exp)]
    return {"w": 860, "h": 520, "parts": p + list(extra)}
FLY = [("gray, normal", 420, SOFT), ("black, short", 400, SOFT), ("black, normal", 90, RED_BG), ("gray, short", 90, RED_BG)]
LINK_HOOK = bars(FLY, 1000, show_exp=False)
LINK_WORK = bars(FLY, 1000, show_exp=0, extra=[lab(430, 30, "recombinants: 90 + 90 = 180 of 1000 = 18%", 30, BAD, show=2)])
TOM = [("tall, red", 92, SOFT), ("short, yellow", 88, SOFT), ("tall, yellow", 11, RED_BG), ("short, red", 9, RED_BG)]
LINK_TRY = bars(TOM, 200, show_exp=False, extra=[lab(430, 30, "11 + 9 = 20 of 200 = 10% → linked, 10 map units", 28, BAD, show=1)])
lesson(pre="hdx", n=15, slug="linkage-map", event="heredity", kind="problem", screen="Linked Genes, Step by Step",
  title="Linked Genes, Step by Step: When Mendel's Law Breaks, and Recombination Frequency", topic="linked genes, test crosses, crossing over and recombination frequency",
  tags=["linked genes", "gene linkage", "recombination frequency", "crossing over", "test cross", "independent assortment", "map units", "genetics"],
  lines=[("hook", "Mendel said two genes are inherited independently, so a test cross gives four kinds of offspring in equal numbers. But sometimes the numbers come out very lopsided!"),
         ("q", "Fruit flies heterozygous for gray body and normal wings are test crossed. Of a thousand offspring, four hundred twenty are gray and normal, and four hundred are black and short winged."),
         ("q2", "Ninety are black and normal, and ninety are gray and short winged. Are the genes linked? What's the recombination frequency?"),
         ("strat1", "Here is our strategy. Compare the counts to Mendel's prediction. Find the two rare classes. Those are the recombinants. Then turn them into a percentage."),
         ("k1", "Here's key concept one. If two genes are on different chromosomes, a test cross gives four classes, about one quarter each."),
         ("k2", "Here's key concept two. Genes close together on the same chromosome are linked. They tend to be inherited together, so the parental combinations show up most."),
         ("k3", "And key concept three. Crossing over can swap pieces between the two chromosomes. That makes new, recombinant combinations, which show up less often."),
         ("s1", "Let's start with step one. If the genes sorted independently, we'd expect about two hundred fifty of each class. These counts are far from that."),
         ("s2", "Now for step two. The two big classes, gray normal and black short, are the parental types. The two small classes are the recombinants."),
         ("s3", "Now for step three. Ninety plus ninety is one hundred eighty recombinants, out of one thousand. That's eighteen percent."),
         ("s4", "So the genes are linked, with a recombination frequency of eighteen percent. That's eighteen map units apart."),
         ("why", "Why does this work? A crossover between two genes happens only some of the time. The closer the genes, the rarer the crossover, and the fewer recombinants."),
         ("m1", "A common mistake: calling the two biggest classes recombinant. The parental types are always the most common ones."),
         ("m2", "Another one: expecting linked genes to give zero recombinants. Crossing over still splits them sometimes. Recombination is always under fifty percent."),
         ("try", "Now it's your turn. A test cross gives ninety two tall red, eighty eight short yellow, eleven tall yellow, and nine short red. Linked or not?"),
         ("try2", "And what's the recombination frequency?"),
         ("pause", PAUSE),
         ("ans1", "Independent genes would give about fifty of each. Here, tall yellow and short red are rare. They're the recombinants."),
         ("ans2", "Eleven plus nine is twenty, out of two hundred. That's ten percent. The genes are linked, about ten map units apart."),
         ("recap", "To recap: lopsided test cross counts mean linked genes. The rare classes are recombinants. Divide them by the total for the recombination frequency."),
         ("cta", EVENTS["heredity"]["cta_line"])],
  scenes=[dict(from_="hook", section="THE CHALLENGE", diagram=LINK_HOOK, items=[it("hook", "Mendel: test cross → 4 classes, equal numbers", "bullet"),
               it("q", "1000 flies · are the genes linked? recombination frequency?", "note")]),
          dict(from_="strat1", section="STRATEGY", items=[it("strat1", "Compare to 1:1:1:1 → rare classes = recombinants → % of total", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", diagram=LINK_KEY, items=[it("k1", "Different chromosomes → 4 classes, ¼ each", "bullet"),
               it("k2", "Linked → parental combinations most common", "eq"), it("k3", "Crossing over → recombinants (less common)", "good")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Find the recombinants", diagram=LINK_WORK, items=[
               it("s1", "Independent → about 250 each · not even close", "eq"), it("s2", "Big classes = parental · small classes = recombinant", "eq"),
               it("s3", "(90 + 90) ÷ 1000 = 18%", "eq"), it("s4", "Linked · 18% recombination = 18 map units", "answer")]),
          dict(from_="why", section="WHY IT WORKS", items=[it("why", "Closer genes → rarer crossover between them → fewer recombinants", "good")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Biggest classes = recombinant   ✓ biggest = parental", "warn"),
               it("m2", "✗ Linked → 0 recombinants   ✓ some, always under 50%", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=LINK_TRY, items=[it("try", "92 tall red · 88 short yellow · 11 tall yellow · 9 short red → linked? frequency?", "bullet"),
               it("ans1", "Rare: tall yellow, short red → recombinants", "eq"), it("ans2", "20 ÷ 200 = 10% → linked, 10 map units", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Lopsided counts → linked · rare classes = recombinants · ÷ total = frequency", "good")])])

if __name__ == "__main__":
    import sys
    for L in LESSONS:
        if sys.argv[1:] and L["pre"] not in sys.argv[1:]: continue    # e.g. make_xpl3.py mtx
        d = write(L)
        print(d.name, len(L["lines"]), "lines", sum(len(t.split()) for _, t in L["lines"]), "words")
