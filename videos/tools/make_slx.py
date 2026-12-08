"""Circuit Lab slide-deck topics the channel was missing (2027 Div B rules 3c i-viii), landscape explainers
in the make_xpl3.py format:

  slx-01 batteries and USB charging time      slx-06 multiplexers and NAND as a universal gate
  slx-02 open and short circuits               slx-07 what sets resistance (rho L / A, temperature)
  slx-03 electrical safety                     slx-08 the people behind the units, part 2
  slx-04 metric prefixes and significant figs  slx-09 energy, kWh and the electric bill
  slx-05 half and full adders

Every number is checked below. All are Regional (levels_2027.py labels slx-* R).
usage: make_slx.py   (then: run_clc.py --pre slx, clcx_chapters.py slx)
"""
import math
from make_hdx import it, check, wire, lab, rect, arrow, circ, INK, MUTED, ACC, GOOD, BAD, SOFT
from make_xpl import EVENTS, PAUSE, write
from make_xpl2 import dot, BLUE, GREY
from make_xpl3 import comp, led, box2, GREEN_BG, RED_BG, BLUE_BG

LESSONS = []
def lesson(**d): LESSONS.append(dict(d, pre="slx", event="circuit")); return d
GLOW, BRIGHT, YEL, ORG = "#ffe680", "#ffc928", "#fdf0b8", "#fbd7a8"
def gate(x, y, ty, **kw): return dict({"k": "gate", "at": [x, y], "type": ty}, **{k: v for k, v in kw.items() if v is not None})
def lamp(x, y, glow=None, show=None, hide=None):
    p = []
    if glow: p.append(circ(x, y, 66 if glow == "bright" else 48, fill=BRIGHT if glow == "bright" else GLOW, stroke=False, show=show, hide=hide))
    return p
CUR = lambda: [("cta", EVENTS["circuit"]["cta_line"])]

# =====================================================================
# slx-01  Batteries: series vs parallel, mAh, USB charging time
# =====================================================================
check(round(3 * 0.9, 1), 2.7); check(4 * 1.5, 6.0); check(4 * 2000, 8000)
check(round(3 * 3.7, 1), 11.1); check(5 * 2, 10); check(round(11.1 / 10, 2), 1.11); check(round(10 * 0.8), 8); check(round(11.1 / 8, 2), 1.39)
check(round(6 * 3.7, 1), 22.2); check(5 * 3, 15); check(round(22.2 / 15, 2), 1.48); check(round(15 * 0.8), 12); check(round(22.2 / 12, 2), 1.85)
CHG = {"w": 860, "h": 420, "parts": [rect(30, 60, 330, 170, "USB charger", SOFT, 36, ACC), lab(195, 290, "5 V · 2 A", 40, INK, show=1),
       arrow((380, 145), (480, 145), MUTED), rect(500, 40, 330, 210, "phone battery", BLUE_BG, 36, ACC), lab(665, 290, "3000 mAh · 3.7 V", 40, INK, show=1)]}
def lemons(show2=None):
    p = [wire((40, 250), (40, 450), (720, 450)), wire((720, 450), (720, 400))] + lamp(720, 340, "on", show=show2)
    for i, x in enumerate((130, 330, 530)):
        sh = None if i == 0 else show2
        p += [circ(x, 250, 80, fill="#f7e26b", text="0.9 V", size=32, show=sh)]
        p += [wire((x + 80, 250), (x + 120, 250), show=sh)] if i < 2 else [wire((x + 80, 250), (720, 250), (720, 280), show=sh)]
    p += [wire((40, 250), (50, 250))] + led(720, 280, 400, "LED", show=show2)
    p += [lab(130, 140, "copper + zinc", 28, MUTED), lab(400, 510, "3 × 0.9 = 2.7 V: enough for a 2 V red LED", 30, GOOD, show=show2)]
    return {"w": 860, "h": 540, "parts": p}
def aa():
    p = [rect(30 + i * 100, 60, 90, 120, "1.5", BLUE_BG, 30, ACC) for i in range(4)] + [lab(225, 225, "series: 6 V · 2000 mAh", 32, ACC, show=1)]
    p += [wire((470, 285), (840, 285), show=0), wire((470, 455), (840, 455), show=0)]
    for i in range(4):
        x = 490 + i * 90
        p += [wire((x + 35, 285), (x + 35, 305), show=0), rect(x, 305, 70, 120, "1.5", BLUE_BG, 26, ACC, show=0), wire((x + 35, 425), (x + 35, 455), show=0)]
    p += [lab(655, 510, "parallel: 1.5 V · 8000 mAh", 32, GOOD, show=1)]
    return {"w": 860, "h": 540, "parts": p}
BAT_WORK = {"w": 860, "h": 480, "parts": [rect(20, 20, 820, 86, "energy: 3 Ah × 3.7 V = 11.1 Wh", SOFT, 34, ACC, show=0),
            rect(20, 126, 820, 86, "charger power: 5 V × 2 A = 10 W", SOFT, 34, ACC, show=1), lab(20, 262, "charging time", 28, MUTED, "left", show=2),
            rect(20, 280, 555, 74, "11.1 ÷ 10 ≈ 1.1 h (ideal)", GREEN_BG, 30, GOOD, show=2), rect(20, 380, 695, 74, "80%: 11.1 ÷ 8 ≈ 1.4 h", ORG, 30, BAD, show=3)]}
BAT_TRY = {"w": 860, "h": 480, "parts": [rect(20, 20, 820, 86, "tablet battery: 6000 mAh · 3.7 V", SOFT, 34, INK), rect(20, 126, 820, 86, "charger: 5 V · 3 A", SOFT, 34, INK),
           rect(20, 250, 820, 86, "6 × 3.7 = 22.2 Wh · 5 × 3 = 15 W", GREEN_BG, 32, GOOD, show=1),
           rect(20, 360, 820, 86, "22.2 ÷ 15 ≈ 1.5 h · at 80%: 22.2 ÷ 12 ≈ 1.9 h", GREEN_BG, 32, GOOD, show=2)]}
lesson(n=1, slug="batteries-charging", kind="problem", screen="Batteries, Step by Step",
  title="Batteries, Step by Step: Series vs Parallel Cells, mAh, and USB Charging Time", topic="cells in series and parallel, capacity in milliamp hours, watt hours and USB charging time",
  tags=["batteries", "cells in series", "cells in parallel", "mAh", "watt hours", "USB charger", "charging time", "lemon battery"],
  lines=[("hook", "A phone charger label says five volts, two amps. Your phone's battery says three thousand milliamp hours. How long will it take to charge?"),
         ("q", "The battery holds three thousand milliamp hours at three point seven volts. The charger gives five volts at two amps. About how long does charging take?"),
         ("strat1", "Here is our strategy. Turn the battery into energy, in watt hours. Turn the charger into power, in watts. Then divide, and allow for losses."),
         ("k1", "Here's key concept one. A cell is two different metals in an electrolyte. A lemon with copper and zinc strips makes about zero point nine volts."),
         ("k2", "Cells in series add their voltages. Three lemons make about two point seven volts. That's enough to light a red LED, which needs about two."),
         ("k3", "Here's key concept two. Cells in parallel keep the same voltage, but add their capacity. Capacity says how long a battery lasts, and we measure it in milliamp hours."),
         ("k4", "Take four double A cells, each one point five volts and two thousand milliamp hours. In series, six volts. In parallel, eight thousand milliamp hours."),
         ("s1", "Let's start with step one. Three thousand milliamp hours is three amp hours. Times three point seven volts, that's eleven point one watt hours of energy."),
         ("s2", "Now for step two. The charger's power is volts times amps. Five times two is ten watts."),
         ("s3", "Now for step three. Eleven point one watt hours, divided by ten watts, is about one point one hours. That's with a perfect charger."),
         ("s4", "Real charging wastes some energy as heat. At eighty percent, only eight watts reach the battery. Eleven point one over eight is about one point four hours."),
         ("why", "Why does this work? Watt hours measure energy, and watts measure how fast it flows. Energy divided by rate gives time, like miles divided by speed."),
         ("m1", "A common mistake: dividing milliamp hours by the charger's amps. The battery and charger use different voltages, so compare energy instead."),
         ("m2", "Another one: thinking parallel cells raise the voltage. Parallel adds capacity. Only series adds voltage."),
         ("try", "Now it's your turn. A tablet battery holds six thousand milliamp hours at three point seven volts. The charger gives five volts at three amps. About how long?"),
         ("pause", PAUSE),
         ("ans1", "Six amp hours times three point seven is twenty two point two watt hours. The charger gives five times three, which is fifteen watts."),
         ("ans2", "Twenty two point two over fifteen is about one and a half hours. At eighty percent, that's twelve watts, so about one point nine hours."),
         ("recap", "To recap: series adds volts, and parallel adds capacity. Energy is amp hours times volts. Divide by the charger's watts, then allow for losses.")] + CUR(),
  scenes=[dict(from_="hook", section="THE CHALLENGE", diagram=CHG, items=[it("hook", "Charger 5 V 2 A · battery 3000 mAh → how long?", "bullet"),
               it("q", "3000 mAh at 3.7 V · charger 5 V, 2 A → charging time?", "note")]),
          dict(from_="strat1", section="STRATEGY", items=[it("strat1", "Battery → energy (Wh) · charger → power (W) · energy ÷ power · allow for losses", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", head="Cells in series", diagram=lemons(show2=1), items=[it("k1", "Cell = two metals + electrolyte · lemon ≈ 0.9 V", "bullet"),
               it("k2", "Series: voltages add · 3 lemons ≈ 2.7 V", "good")]),
          dict(from_="k3", section="KEY CONCEPTS", head="Series vs parallel", diagram=aa(), items=[it("k3", "Parallel: same voltage, capacities add", "bullet"),
               it("k4", "4 × AA (1.5 V, 2000 mAh): series 6 V · parallel 8000 mAh", "good")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Energy ÷ power", diagram=BAT_WORK, items=[
               it("s1", "3000 mAh = 3 Ah → 3 Ah × 3.7 V = 11.1 Wh", "eq"), it("s2", "5 V × 2 A = 10 W", "eq"),
               it("s3", "11.1 Wh ÷ 10 W ≈ 1.1 h (ideal)", "eq"), it("s4", "80% efficient → 8 W → ≈ 1.4 h", "answer")]),
          dict(from_="why", section="WHY IT WORKS", items=[it("why", "Energy ÷ rate = time · like miles ÷ miles per hour", "good")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ 3000 mAh ÷ 2 A   ✓ compare energy: Wh ÷ W", "warn"),
               it("m2", "✗ Parallel adds volts   ✓ parallel adds capacity, series adds volts", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=BAT_TRY, items=[it("try", "6000 mAh at 3.7 V · charger 5 V, 3 A → about how long?", "bullet"),
               it("ans1", "22.2 Wh · 15 W", "eq"), it("ans2", "≈ 1.5 h ideal · ≈ 1.9 h at 80%", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Series adds V · parallel adds mAh · Wh = Ah × V · time = Wh ÷ W, then allow for losses", "good")])])

# =====================================================================
# slx-02  Open and short circuits
# =====================================================================
check(6 / 3, 2); check(6 / 2, 3); check((3 / 2) ** 2, 2.25); check(12 / 4, 3); check(12 / 3, 4); check(round((4 / 3) ** 2, 2), 1.78)
def ser(states, V, vl=(), extra=(), pre=()):
    n = len(states); xs = [180 + i * (560 / (n - 1)) for i in range(n)] if n > 1 else [430]; h = 45 if n > 3 else 60
    p = [comp("bat", (90, 470), (90, 110), f"{V} V"), wire((90, 110), (xs[0] - h, 110)), wire((xs[-1] + h, 110), (790, 110), (790, 470), (90, 470))] + list(pre)
    for i in range(n - 1): p.append(wire((xs[i] + h, 110), (xs[i + 1] - h, 110)))
    for x, st in zip(xs, states):
        if st == "open":
            p += [wire((x - h, 110), (x - 24, 110)), wire((x + 24, 110), (x + h, 110)), dot(x - 24, 110, 9, INK), dot(x + 24, 110, 9, INK), lab(x, 62, "open", 28, BAD)]
        else:
            if st in ("on", "bright"): p += lamp(x, 110, st)
            p.append(comp("bulb", (x - h, 110), (x + h, 110)))
            if st == "short": p += [wire((x - h, 110), (x - h, 40), (x + h, 40), (x + h, 110), color=BAD), lab(x, 26, "short", 26, BAD)]
    for i, s, col, sh in vl: p.append(lab(xs[i], 205, s, 34, col, show=sh))
    return {"w": 860, "h": 560, "parts": p + list(extra)}
def par(states, blown=None):
    xs = (360, 530, 700)
    p = [comp("bat", (90, 470), (90, 110), "6 V"), wire((90, 110), (150, 110)), comp("fuse", (150, 110), (270, 110), "fuse"), wire((270, 110), (700, 110)), wire((700, 470), (90, 470))]
    for x, st in zip(xs, states):
        if st == "open":
            p += [wire((x, 110), (x, 262)), wire((x, 318), (x, 470)), dot(x, 262, 9, INK), dot(x, 318, 9, INK), lab(x + 40, 300, "open", 28, BAD, "left")]
        elif st == "short":
            p += [comp("bulb", (x, 110), (x, 470)), wire((x, 160), (x + 70, 160), (x + 70, 420), (x, 420), color=BAD), lab(x + 80, 300, "short", 28, BAD, "left")]
        else: p += lamp(x, 290, st, hide=blown if st else None) + [comp("bulb", (x, 110), (x, 470))]
    if blown is not None: p += [lab(210, 175, "blown!", 32, BAD, show=blown), lab(430, 530, "huge current → fuse blows → all out", 30, BAD, show=blown)]
    return {"w": 860, "h": 560, "parts": p}
lesson(n=2, slug="open-short-circuits", kind="problem", screen="Open and Short Circuits, Step by Step",
  title="Open and Short Circuits, Step by Step: Troubleshooting Bulbs With a Voltmeter", topic="open circuits, short circuits, series and parallel faults, and voltmeter readings",
  tags=["open circuit", "short circuit", "troubleshooting", "voltmeter", "series circuit", "parallel circuit", "fuse", "bulb brightness"],
  lines=[("hook", "One bulb in a string of lights goes dark. Did it break open, or short out? A voltmeter can tell you, and the other bulbs give clues."),
         ("q", "Three identical bulbs are in series on a six volt battery. One bulb fails. What happens to the others if it opens? What if it shorts?"),
         ("strat1", "Here is our strategy. Replace the broken bulb with what it acts like. An open is a gap. A short is a plain wire. Then redo the voltages."),
         ("k1", "Here's key concept one. An open circuit is a break. No current can flow through it, like a bridge with a missing piece."),
         ("k2", "Here's key concept two. A short circuit is a path with almost no resistance. Current rushes through it and skips the part it goes around."),
         ("k3", "And key concept three. In series, identical bulbs share the battery's voltage. Three bulbs on six volts get two volts each."),
         ("s1", "Let's start with step one, the open bulb. The gap stops all current, so every bulb goes out."),
         ("s2", "A voltmeter across the open bulb reads the full six volts. Across each good bulb it reads zero, because no current flows through them."),
         ("s3", "Now for step two, the shorted bulb. It acts like a wire. The two good bulbs now share six volts, so each gets three volts."),
         ("s4", "Power grows with voltage squared. Three over two, squared, is two point two five. So each bulb glows about two and a quarter times as bright!"),
         ("s5", "Now for step three, the same bulbs in parallel. If one bulb opens, the others still get the full six volts. Nothing changes for them."),
         ("s6", "But if a parallel bulb shorts, the battery is connected straight across a wire. A huge current flows, the fuse blows, and everything goes out."),
         ("why", "Why does this work? The whole push of the battery lands across a gap, so an open gets all the voltage. A wire has no resistance, so a short gets none."),
         ("m1", "A common mistake: expecting zero volts across an open. The voltmeter reads the full battery voltage there. Zero is across the good bulbs."),
         ("m2", "Another one: thinking a series short is harmless. The remaining bulbs get more voltage, and they can overheat."),
         ("try", "Now it's your turn. Four identical bulbs are in series on twelve volts. One bulb shorts. What voltage does each remaining bulb get? Brighter or dimmer?"),
         ("pause", PAUSE),
         ("ans1", "Three bulbs now share twelve volts, so each gets four volts, up from three."),
         ("ans2", "Four over three, squared, is about one point eight. So each one glows about one point eight times as bright."),
         ("recap", "To recap: an open is a gap that takes all the voltage. A short is a wire that takes none. Redo the voltages, then compare brightness.")] + CUR(),
  scenes=[dict(from_="hook", section="THE CHALLENGE", diagram=ser(["on"] * 3, 6), items=[it("hook", "One bulb goes dark: open or short?", "bullet"),
               it("q", "3 identical bulbs in series on 6 V · one opens? one shorts?", "note")]),
          dict(from_="strat1", section="STRATEGY", items=[it("strat1", "Open = gap · short = plain wire · redo the voltages", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", diagram=ser(["on"] * 3, 6, vl=[(i, "2 V", ACC, 2) for i in range(3)]), items=[
               it("k1", "Open: a break, no current", "bullet"), it("k2", "Short: almost zero resistance, current skips the part", "bullet"),
               it("k3", "Series: 6 V ÷ 3 = 2 V each", "eq")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Series: one opens", diagram=ser(["off", "open", "off"], 6, vl=[(0, "0 V", MUTED, 1), (1, "6 V", BAD, 1), (2, "0 V", MUTED, 1)]),
               items=[it("s1", "No current → all bulbs out", "eq"), it("s2", "Voltmeter: 6 V across the gap, 0 V across good bulbs", "answer")]),
          dict(from_="s3", section="WORKED SOLUTION", head="Series: one shorts", diagram=ser(["bright", "short", "bright"], 6, vl=[(0, "3 V", GOOD, None), (1, "0 V", MUTED, None), (2, "3 V", GOOD, None)],
               extra=[lab(430, 330, "(3 ÷ 2)² = 2.25 × as bright", 36, GOOD, show=1)]), items=[it("s3", "Two bulbs share 6 V → 3 V each", "eq"),
               it("s4", "P ∝ V² → (3 ÷ 2)² = 2.25 × as bright", "answer")]),
          dict(from_="s5", section="WORKED SOLUTION", head="Parallel: one opens", diagram=par(["open", "on", "on"]), items=[it("s5", "Others still get 6 V → no change", "answer")]),
          dict(from_="s6", section="WORKED SOLUTION", head="Parallel: one shorts", diagram=par([None, "short", None], blown=0), items=[it("s6", "Short across the battery → fuse blows → all out", "warn")]),
          dict(from_="why", section="WHY IT WORKS", items=[it("why", "Open: the whole push lands across the gap · short: a wire gets 0 V", "good")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ 0 V across an open   ✓ full battery voltage across the gap", "warn"),
               it("m2", "✗ A series short is harmless   ✓ the others get more voltage", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=ser(["on", "short", "on", "on"], 12, vl=[(i, "4 V", GOOD, 1) for i in (0, 2, 3)],
               pre=[circ(180 + i * 560 / 3, 110, 62, fill=BRIGHT, stroke=False, show=2) for i in (0, 2, 3)]),
               items=[it("try", "4 identical bulbs in series on 12 V · one shorts → volts each? brighter or dimmer?", "bullet"),
               it("ans1", "3 bulbs share 12 V → 4 V each (was 3 V)", "eq"), it("ans2", "(4 ÷ 3)² ≈ 1.8 × as bright", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Open = gap, gets all the voltage · short = wire, gets none · redo the voltages", "good")])])

# =====================================================================
# slx-03  Electrical safety: current, not voltage
# =====================================================================
check(round(120 / 100000 * 1000, 2), 1.2); check(round(120 / 1000 * 1000), 120); check(round(9 / 100000 * 1000, 2), 0.09); check(round(120 / 10000 * 1000), 12)
def ly(mA): return 500 - 92 * (math.log10(mA) + 2)
def ladder(marks=(), red_show=None, extra=()):
    z = [(0.01, 1, GREEN_BG, "barely felt", None), (1, 10, YEL, "you feel it · it hurts", None), (10, 100, ORG, "muscles lock: can't let go", None),
         (100, 1000, RED_BG, "heart can stop", red_show)]
    p = []
    for a, b, col, txt, sh in z: p.append(rect(130, ly(b), 360, ly(a) - ly(b), txt, col, 26, INK, stroke=False, show=sh))
    for v, s in ((1, "1 mA"), (10, "10 mA"), (100, "100 mA")): p.append(lab(118, ly(v) + 10, s, 28, INK, "right"))
    for v, s, col, sh in marks:
        p += [arrow((620, ly(v)), (502, ly(v)), col, show=sh, head=18), lab(630, ly(v) + 10, s, 28, col, "left", show=sh)]
    return {"w": 860, "h": 540, "parts": p + list(extra)}
SAFE_BOXES = {"w": 860, "h": 520, "parts": box2(10, 20, 410, 220, "GFCI outlet", "trips at ≈ 5 mA", GREEN_BG, GOOD, show=0, size=28) +
              box2(440, 20, 410, 220, "defibrillator", "car = Faraday cage", BLUE_BG, ACC, show=1, size=28) +
              box2(10, 270, 410, 220, "arc flash", "current jumps through air", RED_BG, BAD, show=2, size=28) +
              box2(440, 270, 410, 220, "static sparks", "gas fumes · computer chips", YEL, INK, show=3, size=28)}
STATIC = {"w": 860, "h": 420, "parts": [{"k": "table", "at": [10, 20], "cw": 280, "ch": 90, "head": True, "size": 30, "rows": [
          ["", "static spark", "wall outlet"], ["voltage", "≈ 10,000 V", "120 V"], ["lasts", "≈ 1 µs", "while you touch"], ["harm", "tiny", "can kill"]]}]}
lesson(n=3, slug="electrical-safety", kind="concept", screen="Electrical Safety, Step by Step",
  title="Electrical Safety, Step by Step: Why Current, Not Voltage, Is What Hurts You", topic="current thresholds, body resistance, Ohm's law, AC versus DC shocks, GFCI outlets and static",
  tags=["electrical safety", "electric shock", "body resistance", "GFCI", "Ohm's law", "static electricity", "arc flash", "Faraday cage"],
  lines=[("hook", "A nine volt battery on your tongue just tingles. A wall outlet can kill. A static spark is thousands of volts, but harmless. What's going on?"),
         ("q", "Here's what we'll learn. Why is current, not voltage, what hurts you? And how much current can a wall outlet push through your body?"),
         ("strat1", "Here is our plan. Learn the danger levels for current. Then use Ohm's law with your body's resistance to find the current."),
         ("k1", "Here's key concept one. Current through your body does the harm. At about one milliamp, you feel it. At about ten, your muscles lock and you can't let go."),
         ("k2", "At about one hundred milliamps through the chest, the heart can lose its rhythm and stop pumping. That's called fibrillation."),
         ("k3", "Here's key concept two. Your body has resistance. Dry skin is about one hundred thousand ohms. Wet skin can drop to about one thousand ohms."),
         ("s1", "Let's start with step one, dry hands on a one hundred twenty volt outlet. Current is voltage divided by resistance."),
         ("s2", "One hundred twenty over one hundred thousand is zero point zero zero one two amps. That's one point two milliamps, a painful tingle."),
         ("s3", "Now for step two, wet hands. One hundred twenty over one thousand is zero point one two amps. That's one hundred twenty milliamps, enough to stop a heart!"),
         ("s4", "Now for step three, a nine volt battery on dry skin. Nine over one hundred thousand is about zero point zero nine milliamps. You barely notice it."),
         ("why", "Why is a static spark safe? It's thousands of volts, but the charge is tiny, and it lasts about a millionth of a second."),
         ("why2", "Wall power is A C. It flips sixty times a second, which can lock your muscles and upset the heart. D C tends to give one hard jolt instead."),
         ("safe1", "Safety devices help. A G F C I outlet compares the current going out with the current coming back. If they differ by about five milliamps, it cuts the power."),
         ("safe2", "A defibrillator uses a big, controlled shock to reset a quivering heart. And in a lightning storm, a car's metal body steers the current around you."),
         ("safe3", "Watch out for an arc flash, when current jumps through the air as a blast of hot plasma. It can burn you without any touch."),
         ("safe4", "Even static matters. A spark can ignite gas fumes at a pump, and it can destroy computer chips. That's why technicians wear grounding straps."),
         ("m1", "A common mistake: thinking high voltage alone is deadly. What matters is the current, and that depends on resistance and time."),
         ("m2", "Another one: thinking low voltage is always safe. A wet hand or a cut lowers your resistance, so even a modest voltage can push a dangerous current."),
         ("try", "Now it's your turn. Someone touches a one hundred twenty volt wire with sweaty hands, about ten thousand ohms. How much current flows? How dangerous is it?"),
         ("pause", PAUSE),
         ("ans1", "One hundred twenty over ten thousand is zero point zero one two amps, or twelve milliamps."),
         ("ans2", "That's past the can't let go level. Luckily, a G F C I outlet would trip at about five milliamps and cut the power."),
         ("recap", "To recap: current does the harm. Ten milliamps locks your muscles, and a hundred can stop the heart. Wet skin lowers resistance, so the current rises.")] + CUR(),
  scenes=[dict(from_="hook", section="WHAT WE'LL LEARN", items=[it("hook", "9 V tingles · a wall outlet can kill · a static spark is harmless?", "bullet"),
               it("q", "Why current, not voltage? How much current from an outlet?", "note")]),
          dict(from_="strat1", section="STRATEGY", items=[it("strat1", "Danger levels for current → Ohm's law with body resistance", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", head="Current does the harm", diagram=ladder(red_show=1), items=[
               it("k1", "≈ 1 mA: you feel it · ≈ 10 mA: can't let go", "bullet"), it("k2", "≈ 100 mA through the chest: heart can stop (fibrillation)", "warn")]),
          dict(from_="k3", section="KEY CONCEPTS", head="Your body's resistance", diagram={"w": 860, "h": 360, "parts": [
               rect(20, 60, 390, 200, "dry skin ≈ 100,000 Ω", GREEN_BG, 32, GOOD), rect(450, 60, 390, 200, "wet skin ≈ 1,000 Ω", RED_BG, 32, BAD)]},
               items=[it("k3", "Dry ≈ 100,000 Ω · wet ≈ 1,000 Ω", "bullet")]),
          dict(from_="s1", section="WORKED SOLUTION", head="I = V ÷ R", diagram=ladder(marks=[(1.2, "dry: 1.2 mA", ACC, 1), (120, "wet: 120 mA", BAD, 2),
               (0.09, "9 V: 0.09 mA", GOOD, 3)]), items=[it("s1", "I = V ÷ R", "eq"), it("s2", "120 ÷ 100,000 = 0.0012 A = 1.2 mA", "eq"),
               it("s3", "120 ÷ 1,000 = 0.12 A = 120 mA!", "warn"), it("s4", "9 ÷ 100,000 ≈ 0.09 mA", "eq")]),
          dict(from_="why", section="WHY IT WORKS", diagram=STATIC, items=[it("why", "Static: huge voltage, tiny charge, ≈ a millionth of a second", "good"),
               it("why2", "AC (60 Hz): muscle lock, heart rhythm · DC: one jolt", "bullet")]),
          dict(from_="safe1", section="WHY IT MATTERS", diagram=SAFE_BOXES, items=[it("safe1", "GFCI: out ≠ back by ≈ 5 mA → power off", "good"),
               it("safe2", "Defibrillator resets the heart · car body carries lightning around you"), it("safe3", "Arc flash: burns without touching", "warn"),
               it("safe4", "Static: sparks at gas pumps, damaged chips → grounding straps")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ High voltage alone is deadly   ✓ current (and time) does the harm", "warn"),
               it("m2", "✗ Low voltage is always safe   ✓ wet skin → low R → more current", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=ladder(marks=[(12, "12 mA", BAD, 1), (5, "GFCI: 5 mA", GOOD, 2)]), items=[
               it("try", "120 V · sweaty hands ≈ 10,000 Ω → current? how dangerous?", "bullet"),
               it("ans1", "120 ÷ 10,000 = 0.012 A = 12 mA", "eq"), it("ans2", "Past can't let go · a GFCI trips at ≈ 5 mA", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Current does the harm · 10 mA locks muscles · 100 mA can stop the heart · wet skin → more current", "good")])])

# =====================================================================
# slx-04  Metric prefixes and significant figures
# =====================================================================
check(4.7 * 1000, 4700.0); check(20 / 1000, 0.02); check(round(2.2e6), 2200000); check(round(9.0 / 470, 6), 0.019149); check(round(9.0 / 470, 3), 0.019)
check(round(0.019 * 1000), 19); check(round(0.0035 * 1000, 1), 3.5)
PREFIX_ROWS = [["prefix", "symbol", "times the unit"], ["mega", "M", "1,000,000"], ["kilo", "k", "1,000"], ["(none)", "", "1"],
               ["milli", "m", "0.001"], ["micro", "µ", "0.000 001"], ["nano", "n", "0.000 000 001"]]
PREFIX = {"w": 860, "h": 520, "parts": [{"k": "table", "at": [20, 20], "cw": 270, "ch": 68, "head": True, "size": 32, "rows": PREFIX_ROWS},
          lab(430, 510, "each step: × 1000", 28, MUTED, show=1)]}
def digits(s, sig, y=120, cw=86, show_sig=None, show_cut=None, cut=(), extra=()):
    x0 = 430 - len(s) * cw / 2; p = []
    for i, ch in enumerate(s):
        x = x0 + i * cw
        p.append(rect(x, y, cw - 10, 120, ch, "#ffffff", 50, INK))
        if i in sig: p.append(rect(x, y, cw - 10, 120, ch, GREEN_BG, 50, GOOD, show=show_sig))
        if i in cut: p.append(rect(x, y, cw - 10, 120, ch, GREY, 50, MUTED, show=show_cut))
    return {"w": 860, "h": 520, "parts": p + list(extra)}
SIG_KEY = digits("0.019", sig=(3, 4), show_sig=0, extra=[lab(430, 300, "leading zeros don't count → 2 significant figures", 30, GOOD, show=0),
          lab(430, 380, "× or ÷: keep the fewest sig figs · 9.0 has 2", 30, ACC, show=1)])
SIG_WORK = digits("0.019148…", sig=(3, 4), cut=(5, 6, 7, 8), show_sig=1, show_cut=1, extra=[lab(430, 70, "9.0 V ÷ 470 Ω =", 36, INK),
           rect(180, 320, 500, 100, "0.019 A = 19 mA", GREEN_BG, 44, GOOD, show=2)])
SIG_TRY = digits("0.0035", sig=(4, 5), show_sig=2, extra=[lab(430, 70, "0.0035 A = ? mA", 36, INK), rect(230, 320, 400, 100, "3.5 mA", GREEN_BG, 44, GOOD, show=1),
          lab(430, 470, "2 significant figures", 32, GOOD, show=2)])
lesson(n=4, slug="prefixes-sig-figs", kind="problem", screen="Metric Prefixes and Sig Figs, Step by Step",
  title="Metric Prefixes and Significant Figures for Circuit Lab, Step by Step", topic="metric prefixes from mega to nano, unit conversions and significant figures",
  tags=["metric prefixes", "significant figures", "sig figs", "milliamps", "kilohms", "unit conversion", "Ohm's law", "scientific notation"],
  lines=[("hook", "An answer of zero point zero one nine one four eight amps can lose points. Why? Too many digits, and no prefix. Let's fix both."),
         ("q", "A nine point zero volt battery drives a four hundred seventy ohm resistor. Find the current, with a metric prefix and the right significant figures."),
         ("strat1", "Here is our strategy. Use Ohm's law. Round to the fewest significant figures in the data. Then pick a prefix that makes the number friendly."),
         ("k1", "Here's key concept one. Metric prefixes step by a thousand. Mega means a million times, and kilo a thousand times. Milli means one thousandth part, micro one millionth part, and nano one billionth part."),
         ("k2", "To convert, move the decimal three places per step. Four point seven kilohms is four thousand seven hundred ohms. Twenty milliamps is zero point zero two amps."),
         ("k2b", "And two point two megohms is two million two hundred thousand ohms."),
         ("k3", "Here's key concept two. Significant figures show how precise a number is. Leading zeros don't count. Zero point zero one nine has two significant figures."),
         ("k4", "When you multiply or divide, keep as many significant figures as the least precise number. Nine point zero has two."),
         ("s1", "Let's start with step one. Nine point zero divided by four hundred seventy is zero point zero one nine one four eight, and more digits."),
         ("s2", "Now for step two. Nine point zero has two significant figures, so round to two. That's zero point zero one nine amps."),
         ("s3", "Now for step three. Move the decimal three places to get milliamps. Zero point zero one nine amps is nineteen milliamps."),
         ("why", "Why does this work? An answer can't be more precise than the measurements it came from. Extra digits pretend you know more than you do."),
         ("m1", "A common mistake: moving the decimal the wrong way. Going to a smaller unit, like amps to milliamps, the number gets bigger."),
         ("m2", "Another one: counting leading zeros as significant. In zero point zero one nine, only the one and the nine count."),
         ("try", "Now it's your turn. Convert zero point zero zero three five amps to milliamps. How many significant figures does it have?"),
         ("pause", PAUSE),
         ("ans1", "Move the decimal three places to the right. Zero point zero zero three five amps is three point five milliamps."),
         ("ans2", "Only the three and the five count, so it has two significant figures. Three point five milliamps keeps both."),
         ("recap", "To recap: prefixes step by a thousand. A smaller unit means a bigger number. Round to the fewest significant figures, then choose a friendly prefix.")] + CUR(),
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[it("hook", "0.019148 A loses points: too many digits, no prefix", "bullet"),
               it("q", "9.0 V across 470 Ω → current, with a prefix and correct sig figs", "note")]),
          dict(from_="strat1", section="STRATEGY", items=[it("strat1", "Ohm's law → round to the fewest sig figs → friendly prefix", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", head="Prefixes", diagram=PREFIX, items=[it("k1", "Mega · kilo · milli · micro · nano", "bullet", hi=["row1", "row2", "row4", "row5", "row6"]),
               it("k2", "4.7 kΩ = 4700 Ω · 20 mA = 0.020 A", "eq", hi=["row2", "row4"]), it("k2b", "2.2 MΩ = 2,200,000 Ω", "eq", hi=["row1"])]),
          dict(from_="k3", section="KEY CONCEPTS", head="Significant figures", diagram=SIG_KEY, items=[it("k3", "Leading zeros don't count · 0.019 → 2 sig figs", "bullet"),
               it("k4", "× or ÷ → fewest sig figs in the data", "good")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Ohm's law, then tidy up", diagram=SIG_WORK, items=[it("s1", "9.0 ÷ 470 = 0.019148… A", "eq"),
               it("s2", "9.0 has 2 sig figs → 0.019 A", "eq"), it("s3", "0.019 A = 19 mA", "answer")]),
          dict(from_="why", section="WHY IT WORKS", items=[it("why", "Answers can't be more precise than the measurements", "good")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ 0.019 A = 0.000019 mA   ✓ smaller unit → bigger number: 19 mA", "warn"),
               it("m2", "✗ 0.019 has 4 sig figs   ✓ leading zeros don't count: 2", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=SIG_TRY, items=[it("try", "0.0035 A → mA? how many sig figs?", "bullet"),
               it("ans1", "Decimal 3 places right → 3.5 mA", "eq"), it("ans2", "2 sig figs (the 3 and the 5)", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Prefixes step by 1000 · smaller unit → bigger number · fewest sig figs → friendly prefix", "good")])])

# =====================================================================
# slx-05  Half and full adders
# =====================================================================
def fa(a, b, c): s = a + b + c; return s % 2, s // 2
check(fa(1, 1, 0), (0, 1)); check(fa(1, 0, 1), (0, 1)); check(0b11 + 0b01, 0b100)
check(fa(0, 1, 0), (1, 0)); check(fa(1, 1, 0), (0, 1)); check(0b10 + 0b11, 0b101)
for a in (0, 1):
    for b in (0, 1):
        for c in (0, 1): check(fa(a, b, c), ((a ^ b) ^ c, (a & b) | (c & (a ^ b))))
ADD_TT = {"w": 860, "h": 460, "parts": [{"k": "table", "at": [130, 30], "cw": 150, "ch": 76, "head": True, "size": 38,
          "rows": [["A", "B", "Carry", "Sum"], [0, 0, 0, 0], [0, 1, 0, 1], [1, 0, 0, 1], [1, 1, 1, 0]]}]}
def half_adder(vals=None):
    p = [lab(70, 135, "A", 40, ACC, "right"), lab(70, 405, "B", 40, ACC, "right"), wire((90, 125), (392, 125)), wire((250, 125), (250, 345), (400, 345)),
         wire((90, 395), (400, 395)), wire((310, 395), (310, 175), (392, 175)), dot(250, 125), dot(310, 395),
         gate(450, 150, "XOR", id="gx"), gate(450, 370, "AND", id="ga"), wire((500, 150), (660, 150)), wire((495, 370), (660, 370)),
         lab(680, 160, "Sum", 36, GOOD, "left"), lab(680, 380, "Carry", 36, GOOD, "left"),
         lab(450, 240, "Sum = A XOR B", 30, GOOD, show=0), lab(450, 470, "Carry = A AND B", 30, GOOD, show=1)]
    return {"w": 860, "h": 500, "parts": p}
FULL = {"w": 860, "h": 540, "parts": [rect(300, 60, 260, 260, "full adder", SOFT, 36, ACC),
        arrow((150, 120), (300, 120), MUTED), arrow((150, 190), (300, 190), MUTED), arrow((150, 260), (300, 260), BAD, show=0),
        lab(140, 130, "A", 34, ACC, "right"), lab(140, 200, "B", 34, ACC, "right"), lab(140, 270, "Carry in", 30, BAD, "right", show=0),
        arrow((560, 140), (700, 140), GOOD), arrow((560, 240), (700, 240), GOOD), lab(712, 150, "Sum", 34, GOOD, "left"), lab(712, 250, "Carry out", 30, GOOD, "left"),
        lab(430, 400, "Sum = A ⊕ B ⊕ Cin  (odd number of 1s)", 30, GOOD, show=1), lab(430, 470, "Cout = AB + Cin(A ⊕ B)  (two or more 1s)", 30, GOOD, show=2)]}
def chain(a1, b1, a0, b0, r0, r1, tot, sh0, sh1, sht):
    (s0, c0), (s1, c1) = fa(a0, b0, 0), fa(a1, b1, fa(a0, b0, 0)[1])
    p = [rect(130, 190, 220, 150, "full adder", SOFT, 30, ACC), rect(520, 190, 220, 150, "full adder", SOFT, 30, ACC),
         lab(240, 120, f"A₁ = {a1}   B₁ = {b1}", 30, INK), lab(630, 120, f"A₀ = {a0}   B₀ = {b0}", 30, INK),
         arrow((240, 135), (240, 188), MUTED), arrow((630, 135), (630, 188), MUTED), lab(780, 275, "Cin = 0", 26, MUTED, "left"),
         arrow((520, 265), (352, 265), BAD, label=f"carry {c0}", show=sh0), arrow((630, 342), (630, 400), GOOD, show=sh0), lab(630, 440, f"Sum₀ = {s0}", 34, GOOD, show=sh0),
         arrow((240, 342), (240, 400), GOOD, show=sh1), lab(240, 440, f"Sum₁ = {s1}", 34, GOOD, show=sh1),
         arrow((130, 265), (40, 265), BAD, show=sh1), lab(30, 315, f"Cout = {c1}", 28, BAD, "left", show=sh1),
         rect(180, 470, 500, 70, tot, GREEN_BG, 36, GOOD, show=sht)]
    check((s0, s1, c1), (r0[0], r1[0], r1[1]))
    return {"w": 860, "h": 560, "parts": p}
lesson(n=5, slug="half-full-adders", kind="problem", screen="Half and Full Adders, Step by Step",
  title="Half Adders and Full Adders, Step by Step: Adding Binary With Logic Gates", topic="binary addition, half adders, full adders and chaining carries",
  tags=["half adder", "full adder", "binary addition", "XOR gate", "AND gate", "logic gates", "digital logic", "carry"],
  lines=[("hook", "Every computer adds numbers with tiny circuits called adders. With just two kinds of logic gates, you can add binary digits. Let's build one!"),
         ("q", "Here's our challenge. Build a circuit that adds two bits. Then chain adders together to add one one plus zero one in binary."),
         ("strat1", "Here is our strategy. Write the truth table for adding two bits. Match each output column to a gate. Then pass the carry along."),
         ("k1", "Here's key concept one. In binary, zero plus one is one. But one plus one is one zero, which means two. Write zero, carry one."),
         ("k2", "Here's key concept two. The sum bit is one when exactly one input is one. That's the X O R gate, exclusive or."),
         ("k3", "And the carry bit is one only when both inputs are one. That's an and gate. Together, they make a half adder."),
         ("s1", "Let's start with step one. A half adder can't take a carry from the column before. A full adder has a third input, called carry in."),
         ("s2", "Now for step two. The full adder's sum bit is one when an odd number of its three inputs are one."),
         ("s3", "Its carry out is one when two or more of its inputs are one."),
         ("s4", "Now for step three. Add one one plus zero one. In the right column, one plus one is zero, carry one."),
         ("s5", "In the left column, one plus zero plus the carried one is zero again, carry one. That last carry becomes a new bit."),
         ("s6", "So one one plus zero one is one zero zero. That's three plus one equals four!"),
         ("why", "Why does this work? It's just like adding by hand in base ten. Each column adds its digits, plus the carry from the right."),
         ("m1", "A common mistake: using an or gate for the sum. One or one gives one, but the sum bit for one plus one must be zero."),
         ("m2", "Another one: forgetting the final carry. Adding two numbers with two bits each can give a three bit answer."),
         ("try", "Now it's your turn. Use two full adders to add one zero plus one one. What are the sum bits, and the final carry?"),
         ("pause", PAUSE),
         ("ans1", "Right column: zero plus one is one, with no carry. Left column: one plus one is zero, carry one."),
         ("ans2", "So the answer is one zero one. That's two plus three, which is five!"),
         ("recap", "To recap: the sum is X O R, and the carry is and. A full adder also takes a carry in. Chain them, passing each carry to the left.")] + CUR(),
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[it("hook", "Computers add with circuits called adders", "bullet"),
               it("q", "Add two bits with gates · then 11 + 01 in binary", "note")]),
          dict(from_="strat1", section="STRATEGY", items=[it("strat1", "Truth table → a gate for each output → pass the carry left", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", head="Adding two bits", diagram=ADD_TT, items=[it("k1", "1 + 1 = 10₂ (two): write 0, carry 1", "eq", hi=["row4"])]),
          dict(from_="k2", section="KEY CONCEPTS", head="The half adder", diagram=half_adder(), items=[it("k2", "Sum = 1 when exactly one input is 1 → XOR", "bullet", hi=["gx"]),
               it("k3", "Carry = 1 when both are 1 → AND", "good", hi=["ga"])]),
          dict(from_="s1", section="WORKED SOLUTION", head="The full adder", diagram=FULL, items=[it("s1", "Full adder: A, B and carry in", "bullet"),
               it("s2", "Sum = 1 for an odd number of 1s", "eq"), it("s3", "Carry out = 1 for two or more 1s", "eq")]),
          dict(from_="s4", section="WORKED SOLUTION", head="11 + 01", diagram=chain(1, 0, 1, 1, (0, 1), (0, 1), "11 + 01 = 100₂  (3 + 1 = 4)", 0, 1, 2), items=[
               it("s4", "Right: 1 + 1 = 0, carry 1", "eq"), it("s5", "Left: 1 + 0 + 1 = 0, carry 1", "eq"), it("s6", "11 + 01 = 100 (3 + 1 = 4)", "answer")]),
          dict(from_="why", section="WHY IT WORKS", items=[it("why", "Same as column addition in base ten: digits + carry from the right", "good")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Sum = A OR B   ✓ Sum = A XOR B (1 + 1 → 0)", "warn"),
               it("m2", "✗ Drop the last carry   ✓ 2 bits + 2 bits can give 3 bits", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=chain(1, 1, 0, 1, (1, 0), (0, 1), "10 + 11 = 101₂  (2 + 3 = 5)", 1, 2, 2), items=[
               it("try", "Two full adders: 10 + 11 → sum bits? final carry?", "bullet"),
               it("ans1", "Right: 0 + 1 = 1 · Left: 1 + 1 = 0, carry 1", "eq"), it("ans2", "10 + 11 = 101 (2 + 3 = 5)", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Sum = XOR · carry = AND · full adder adds carry in · chain carries left", "good")])])

# =====================================================================
# slx-06  NAND is universal; the multiplexer
# =====================================================================
nand = lambda a, b: 1 - (a & b)
for a in (0, 1):
    check(nand(a, a), 1 - a)
    for b in (0, 1): check(nand(nand(a, b), nand(a, b)), a & b); check(nand(nand(a, a), nand(b, b)), a | b)
mux = lambda s, a, b: ((1 - s) & a) | (s & b)
check([mux(0, a, b) for a in (0, 1) for b in (0, 1)], [0, 0, 1, 1]); check([mux(1, a, b) for a in (0, 1) for b in (0, 1)], [0, 1, 0, 1]); check(mux(1, 0, 1), 1)
def nandg(x, y, tied=False, inp=None, out=None, show=None):
    p = [gate(x, y, "NAND", show=show), wire((x + 65, y), (x + 120, y), show=show)]
    if tied: p += [wire((x - 120, y), (x - 80, y), show=show), wire((x - 80, y - 22), (x - 80, y + 22), show=show),
                   wire((x - 80, y - 22), (x - 50, y - 22), show=show), wire((x - 80, y + 22), (x - 50, y + 22), show=show)]
    if inp: p.append(lab(x - 128, y + 10, inp, 30, ACC, "right", show=show))
    if out: p.append(lab(x + 130, y + 10, out, 30, GOOD, "left", show=show))
    return p
UNIV = {"w": 860, "h": 540, "parts": nandg(240, 60, True, "A", "NOT A", show=0) +
        [gate(240, 180, "NAND", show=1), wire((130, 158), (190, 158), show=1), wire((130, 202), (190, 202), show=1),
         lab(120, 168, "A", 30, ACC, "right", show=1), lab(120, 212, "B", 30, ACC, "right", show=1)] +
        nandg(500, 180, True, show=1) + [wire((305, 180), (380, 180), show=1), lab(630, 190, "A AND B", 30, GOOD, "left", show=1),
        lab(430, 285, "A OR B = NOT( NOT A AND NOT B )", 30, ACC, show=2)] +
        nandg(240, 360, True, "A", show=3) + nandg(240, 480, True, "B", show=3) + [gate(560, 420, "NAND", show=3),
        wire((360, 360), (450, 360), (450, 398), (510, 398), show=3), wire((360, 480), (450, 480), (450, 442), (510, 442), show=3),
        wire((625, 420), (690, 420), show=3), lab(700, 430, "A OR B", 30, GOOD, "left", show=3)]}
def muxd(sel=(None, None), hide_a=None, vals=None, extra=()):
    p = [wire((60, 140), (420, 140), (560, 280), (800, 280), w=16, color=GREEN_BG, show=sel[0], hide=hide_a)] if sel[0] is not None else []
    p += [wire((60, 420), (420, 420), (560, 280), (800, 280), w=16, color=GREEN_BG, show=sel[1])] if sel[1] is not None else []
    p += [wire((60, 140), (420, 140), (560, 280)), wire((60, 420), (420, 420), (560, 280)), wire((560, 280), (800, 280)),
          lab(50, 150, "A", 40, ACC, "right"), lab(50, 430, "B", 40, ACC, "right"), lab(812, 290, "Y", 40, ACC, "left"),
          circ(560, 280, 26, fill="#ffffff"), arrow((560, 500), (560, 312), MUTED), lab(560, 540, "select S", 30, MUTED)]
    return {"w": 860, "h": 570, "parts": p + list(extra)}
MUX = muxd(sel=(0, 1), hide_a=1, extra=[lab(250, 90, "S = 0 → Y = A", 34, GOOD, show=0, hide=1), lab(250, 480, "S = 1 → Y = B", 34, GOOD, show=1)])
MUX_TRY = muxd(sel=(None, 2), extra=[lab(150, 110, "0", 34, INK), lab(150, 390, "1", 34, INK), lab(600, 430, "S = 1", 34, INK, "left"),
          lab(700, 230, "Y = B = 1", 34, GOOD, show=2), rect(40, 245, 300, 70, "OR = 3 NANDs", GREEN_BG, 32, GOOD, show=1)])
lesson(n=6, slug="nand-multiplexer", kind="problem", screen="NAND and Multiplexers, Step by Step",
  title="Build Anything From NAND: Universal Gates and Multiplexers, Step by Step", topic="NAND and NOR as universal gates, De Morgan's law and the 2-to-1 multiplexer",
  tags=["NAND gate", "universal gate", "NOR gate", "multiplexer", "MUX", "De Morgan's law", "logic gates", "digital logic"],
  lines=[("hook", "With enough of just one kind of gate, the NAND gate, you can build any digital circuit at all. Let's see how."),
         ("q", "Here's our challenge. Build NOT, and, and or using only NAND gates. Then see how a multiplexer chooses between two inputs."),
         ("strat1", "Here is our strategy. First make NOT from one NAND. Then flip a NAND back into and. Then use De Morgan's law to get or."),
         ("k1", "Here's key concept one. NAND means not and. Its output is zero only when both inputs are one. Otherwise, it's one."),
         ("k2", "Here's key concept two. A gate is universal if it can build every other gate. NAND alone is universal, and so is NOR."),
         ("s1", "Let's start with step one. Tie both NAND inputs together. One in gives zero out, and zero in gives one out. That's a NOT gate."),
         ("s2", "Now for step two. Put a NOT after a NAND, and the two nots cancel. That's an and gate, built from two NANDs."),
         ("s3", "Now for step three, the or gate. De Morgan's law says A or B is the same as not, not A and not B."),
         ("s4", "So invert A and invert B with two NANDs. Then feed both into a third NAND. That's or, from three NAND gates."),
         ("k3", "Now the multiplexer. Think of a railroad switch. A select input, S, decides which track, A or B, reaches the output."),
         ("s5", "When S is zero, the output Y equals A. When S is one, Y equals B. It's like a remote control for which signal gets through."),
         ("why", "Why does NAND work for everything? Every logic function can be written with and, or, and not. And NAND can make all three."),
         ("m1", "A common mistake: thinking two NANDs make an or gate. You have to invert both inputs first, so it takes three."),
         ("m2", "Another one: mixing up the select line. In our multiplexer, S equal to zero picks A, not B."),
         ("try", "Now it's your turn. How many NAND gates make an or gate? And for our multiplexer, with S equal to one, A zero, and B one, what's Y?"),
         ("pause", PAUSE),
         ("ans1", "It takes three NANDs. Two invert the inputs, and the third one combines them."),
         ("ans2", "With S equal to one, the multiplexer passes B. B is one, so Y is one."),
         ("recap", "To recap: NAND is universal. One makes NOT, two make and, three make or. A multiplexer uses its select input to pick which signal gets through.")] + CUR(),
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[it("hook", "One kind of gate can build any circuit", "bullet"),
               it("q", "NOT, AND, OR from only NANDs · then the multiplexer", "note")]),
          dict(from_="strat1", section="STRATEGY", items=[it("strat1", "NOT (1 NAND) → AND (2) → OR via De Morgan (3)", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", diagram={"w": 860, "h": 470, "parts": [gate(430, 90, "NAND"), wire((330, 68), (380, 68)), wire((330, 112), (380, 112)),
               wire((495, 90), (600, 90)), {"k": "table", "at": [175, 190], "cw": 170, "ch": 54, "head": True, "size": 32,
               "rows": [["A", "B", "NAND"], [0, 0, 1], [0, 1, 1], [1, 0, 1], [1, 1, 0]]}]}, items=[
               it("k1", "NAND = NOT AND: 0 only when both inputs are 1", "bullet", hi=["row4"]), it("k2", "Universal: builds every gate · NAND and NOR both are", "good")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Only NANDs", diagram=UNIV, items=[it("s1", "NOT = NAND with tied inputs (1 gate)", "eq"),
               it("s2", "AND = NAND → NOT (2 gates)", "eq"), it("s3", "De Morgan: A OR B = NOT(NOT A AND NOT B)", "eq"),
               it("s4", "OR = invert A, invert B → NAND (3 gates)", "answer")]),
          dict(from_="k3", section="WORKED SOLUTION", head="The 2-to-1 multiplexer", diagram=MUX, items=[it("k3", "A railroad switch: S picks the track", "bullet"),
               it("s5", "S = 0 → Y = A · S = 1 → Y = B · Y = (NOT S · A) + (S · B)", "answer")]),
          dict(from_="why", section="WHY IT WORKS", items=[it("why", "Any logic = AND, OR, NOT · NAND makes all three", "good")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ OR = 2 NANDs   ✓ invert both inputs first: 3 NANDs", "warn"),
               it("m2", "✗ S = 0 picks B   ✓ S = 0 picks A", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=MUX_TRY, items=[it("try", "How many NANDs make OR? · MUX with S = 1, A = 0, B = 1 → Y?", "bullet"),
               it("ans1", "3 NANDs", "eq"), it("ans2", "S = 1 passes B → Y = 1", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "NAND is universal: NOT 1 · AND 2 · OR 3 · MUX: select picks the input", "good")])])

# =====================================================================
# slx-07  What sets resistance
# =====================================================================
check(round(1.7e-8 * 10 / 1e-6, 2), 0.17); check(round(1.1e-6 * 10 / 1e-6, 1), 11.0); check(round(1.1e-6 / 1.7e-8), 65); check(2 * 2 / 4, 1.0)
CU = "#e7a86b"
def electrons(show_arrows=None):
    p = [rect(60, 90, 740, 110, None, CU), lab(430, 70, "metal: free electrons", 28, MUTED)]
    p += [circ(100 + i * 70, 145 + (18 if i % 2 else -18), 12, fill=BLUE, stroke=False) for i in range(10)]
    p += [rect(60, 260, 740, 110, "rubber: electrons held tight → insulator", GREY, 28, INK, show=show_arrows)]
    return {"w": 860, "h": 400, "parts": p}
WIRES = {"w": 860, "h": 560, "parts": [rect(40, 40, 300, 50, None, CU), lab(360, 74, "R", 34, INK, "left"),
         rect(40, 140, 600, 50, None, CU, show=0), lab(660, 174, "2 × length → 2R", 32, BAD, "left", show=0),
         rect(40, 250, 300, 100, None, CU, show=1), lab(360, 310, "2 × diameter → 4 × area → R ÷ 4", 30, GOOD, "left", show=1),
         circ(480, 440, 24, fill=CU, show=1), circ(640, 440, 48, fill=CU, show=1), lab(480, 520, "area A", 26, MUTED, show=1), lab(640, 520, "4A", 26, MUTED, show=1),]
         + box2(20, 390, 380, 140, "copper ρ ≈ 1.7 × 10⁻⁸", "nichrome ρ ≈ 1.1 × 10⁻⁶ Ω·m", "#ffffff", ACC, show=2, size=26)}
RHO_WORK = {"w": 860, "h": 560, "parts": [rect(20, 10, 820, 80, "R = ρ × L ÷ A", SOFT, 40, ACC),
            rect(20, 105, 820, 80, "A = 1 mm² = 1 × 10⁻⁶ m²", "#ffffff", 32, INK, show=0),
            rect(20, 200, 820, 80, "copper: ρ ≈ 1.7 × 10⁻⁸ Ω·m", "#ffffff", 32, INK, show=1),
            rect(20, 295, 820, 80, "1.7 × 10⁻⁸ × 10 ÷ 10⁻⁶ = 0.17 Ω", GREEN_BG, 32, GOOD, show=2),
            rect(20, 390, 820, 80, "nichrome: 1.1 × 10⁻⁶ × 10 ÷ 10⁻⁶ = 11 Ω", RED_BG, 30, BAD, show=3),
            lab(430, 525, "toaster: the heat is made in the nichrome, not the copper", 28, BAD, show=4)]}
TEMP = {"w": 860, "h": 420, "parts": [comp("bulb", (110, 200), (310, 200)), lab(210, 310, "cold: low R", 32, INK)] +
        lamp(650, 200, "bright", show=0) + [comp("bulb", (550, 200), (750, 200)), lab(650, 310, "glowing: > 10 × R", 32, BAD, show=0)]}
WIRE_TRY = {"w": 860, "h": 480, "parts": [rect(40, 40, 300, 50, None, CU), lab(360, 74, "2 Ω", 34, INK, "left"),
            rect(40, 150, 600, 100, None, CU), lab(660, 210, "R = ?", 34, INK, "left"),
            lab(430, 330, "2 × length → 4 Ω", 32, BAD, show=1), lab(430, 380, "2 × diameter → 4 × area → ÷ 4", 32, GOOD, show=1),
            rect(230, 410, 400, 64, "R = 1 Ω", GREEN_BG, 36, GOOD, show=2)]}
lesson(n=7, slug="what-sets-resistance", kind="problem", screen="What Sets Resistance? Step by Step",
  title="What Sets Resistance? Length, Thickness, Material and Temperature, Step by Step", topic="conductors and insulators, resistivity, R equals rho L over A, and temperature",
  tags=["resistance", "resistivity", "conductors", "insulators", "wire gauge", "nichrome", "temperature"],
  lines=[("hook", "Why are toaster wires made of nichrome, while the wires in your walls are thick copper? It all comes down to what sets a wire's resistance."),
         ("q", "Find the resistance of a ten meter copper wire, one square millimeter thick. Then compare a nichrome wire of the same size."),
         ("strat1", "Here is our strategy. Resistance is resistivity times length, divided by area. Convert the area to square meters first."),
         ("k1", "Here's key concept one. Metals conduct because some of their electrons are free to drift. In insulators like rubber, electrons are held tight."),
         ("k3", "Here's key concept two. A longer wire has more resistance. Double the length, and you double the resistance."),
         ("k4", "A thicker wire has less resistance. Double the diameter, and the area grows four times, so the resistance drops to a quarter."),
         ("k5", "And the material matters. Its resistivity, written with the Greek letter rho, says how strongly it resists current."),
         ("s1", "Let's start with step one. One square millimeter is one millionth of a square meter."),
         ("s2", "Now for step two. Copper's resistivity is about one point seven times ten to the minus eight ohm meters."),
         ("s3", "Multiply by ten meters, and divide by one millionth of a square meter. The copper wire is only about zero point one seven ohms."),
         ("s4", "Now for step three. Nichrome's resistivity is about sixty five times bigger. The same size wire is about eleven ohms."),
         ("s5", "That's why toasters use nichrome. Its high resistance means the heat is made in the element, not in the copper wires feeding it."),
         ("why", "Temperature matters too. In hot metal, the atoms jiggle more and get in the electrons' way. A glowing bulb filament has over ten times its cold resistance."),
         ("m1", "A common mistake: converting square millimeters wrong. One square millimeter is ten to the minus six square meters, not ten to the minus three."),
         ("m2", "Another one: thinking twice the diameter halves the resistance. Area goes with the diameter squared, so it drops to a quarter."),
         ("try", "Now it's your turn. A wire has two ohms of resistance. A new wire of the same metal is twice as long, and twice the diameter. What's its resistance?"),
         ("pause", PAUSE),
         ("ans1", "Twice the length doubles it, to four ohms. Twice the diameter means four times the area, so divide by four."),
         ("ans2", "Four divided by four is one ohm."),
         ("recap", "To recap: resistance is resistivity times length over area. Longer means more, thicker means less, and hot metal resists more.")] + CUR(),
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[it("hook", "Toasters: nichrome · house wiring: thick copper. Why?", "bullet"),
               it("q", "10 m, 1 mm² copper wire → R? same size nichrome → R?", "note")]),
          dict(from_="strat1", section="STRATEGY", items=[it("strat1", "R = ρL ÷ A · convert mm² to m² first", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", head="Conductors", diagram=electrons(show_arrows=0), items=[it("k1", "Metals: free electrons · insulators hold them tight", "bullet")]),
          dict(from_="k3", section="KEY CONCEPTS", head="R = ρL ÷ A", diagram=WIRES, items=[it("k3", "2 × length → 2 × R", "eq"),
               it("k4", "2 × diameter → 4 × area → R ÷ 4", "eq"), it("k5", "Material: resistivity ρ (rho)", "good")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Copper vs nichrome", diagram=RHO_WORK, items=[it("s1", "1 mm² = 10⁻⁶ m²", "eq"),
               it("s2", "ρ(copper) ≈ 1.7 × 10⁻⁸ Ω·m", "eq"), it("s3", "Copper: ≈ 0.17 Ω", "answer"), it("s4", "Nichrome: ≈ 11 Ω (≈ 65 × more)", "answer"),
               it("s5", "Heat is made in the nichrome element", "good")]),
          dict(from_="why", section="WHY IT WORKS", diagram=TEMP, items=[it("why", "Hot metal: atoms jiggle → more R · glowing filament > 10 × cold R", "good")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ 1 mm² = 10⁻³ m²   ✓ 1 mm² = 10⁻⁶ m²", "warn"),
               it("m2", "✗ 2 × diameter → R ÷ 2   ✓ area × 4 → R ÷ 4", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=WIRE_TRY, items=[it("try", "2 Ω wire · same metal, 2 × longer, 2 × diameter → R?", "bullet"),
               it("ans1", "2 × length → 4 Ω · 4 × area → ÷ 4", "eq"), it("ans2", "R = 1 Ω", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "R = ρL ÷ A · longer → more · thicker → less · hotter metal → more", "good")])])

# =====================================================================
# slx-08  The people behind the units, part 2
# =====================================================================
YRS = {"faraday": 1831, "boole": 1847, "laws": 1854, "hertz": 1887, "fair": 1893, "niagara": 1896, "shannon": 1937}
check(YRS["fair"] - YRS["faraday"], 62)
def yx(yr): return 60 + (yr - 1820) * 760 / 120
def yx2(yr): return 60 + (yr - 1880) * 760 / 20
def ev(yr, y, txt, sh, align="center", col=ACC, f=yx):
    x = f(yr); return [wire((x, 300), (x, y + 12), w=3, color=GREY, show=sh), dot(x, 300, 12, col, show=sh), lab(x, y, txt, 26, col, align, show=sh)]
def timeline(evs, extra=(), f=yx, ticks=(1820, 1860, 1900, 1940)):
    p = [arrow((30, 300), (850, 300), INK)] + [lab(f(y), 345, str(y), 26, MUTED) for y in ticks]
    for e in evs: p += ev(*e, f=f)
    return {"w": 860, "h": 520, "parts": p + list(extra)}
EARLY = [(1831, 220, "1831 Faraday: induction", None), (1847, 400, "1847 Boole: logic as algebra", None, "left"), (1854, 140, "1854 Laws of Thought", None, "left"),
         (1937, 220, "1937 Shannon: switch circuits", None, "right")]
def shw(evs, shows): return [e[:3] + (s,) + e[4:] for e, s in zip(evs, shows)]
LATE = [(1887, 110, "≈1887 Hertz: radio waves", 0, "center", BAD), (1893, 410, "1893 World's Fair lit by AC", 3, "center", BAD),
        (1896, 470, "1896 Niagara → Buffalo", 4, "center", BAD)]
TL1 = timeline(shw(EARLY, [0, 1, 1, 2]))
TL2 = timeline(LATE, f=yx2, ticks=(1880, 1890, 1900), extra=[lab(430, 165, "hertz = cycles per second · US outlets: 60 Hz", 26, BAD, show=1),
       rect(yx2(1886), 245, yx2(1896) - yx2(1886), 30, None, ORG, show=2), lab(430, 225, "current wars: Edison DC vs Tesla & Westinghouse AC", 26, INK, show=2)])
NAMES_ = ["Faraday", "Boole", "Hertz", "Westinghouse"]; CHOICES = ["AC power", "induction", "unit of frequency", "logic algebra"]
MATCH = {"w": 860, "h": 500, "parts": [rect(20, 30 + i * 115, 280, 80, n, SOFT, 32, ACC) for i, n in enumerate(NAMES_)] +
         [rect(540, 30 + i * 115, 300, 80, c, "#ffffff", 30, INK) for i, c in enumerate(CHOICES)] +
         [arrow((300, 70 + a * 115), (538, 70 + b * 115), GOOD, show=s) for a, b, s in ((0, 1, 1), (1, 3, 1), (2, 2, 2), (3, 0, 2))]}
lesson(n=8, slug="people-behind-units-2", kind="concept", screen="The People Behind the Units, Part 2",
  title="The People Behind the Units, Part 2: Faraday, Boole, Hertz, Tesla and Edison", topic="Faraday and induction, Boole and Shannon, Hertz and radio waves, and the current wars",
  tags=["history of electricity", "Michael Faraday", "George Boole", "Heinrich Hertz", "Nikola Tesla", "Thomas Edison", "current wars", "Claude Shannon"],
  lines=[("hook", "Volts, amps and ohms honor early scientists. But Circuit Lab also names Hertz and Boole. Let's meet the people who shaped electricity next."),
         ("q", "Here's what we'll learn. Who discovered induction, turned logic into algebra, proved radio waves are real, and fought the current wars?"),
         ("strat1", "Here is our plan. We'll walk along a timeline, then match each name to a discovery or a unit."),
         ("s1", "In eighteen thirty one, Michael Faraday moved a magnet through a coil of wire, and a current flowed. That's induction, the idea behind every generator."),
         ("s2", "George Boole wrote about logic as algebra in eighteen forty seven, and in The Laws of Thought in eighteen fifty four. True and false became one and zero."),
         ("s3", "In nineteen thirty seven, Claude Shannon showed that Boole's algebra describes switch circuits. That idea led to digital computers."),
         ("s4", "Around eighteen eighty seven, Heinrich Hertz made sparks that sent invisible waves across his lab. He proved electromagnetic waves are real."),
         ("s5", "The unit of frequency, the hertz, is named for him. One hertz is one cycle per second. Wall power in the United States is sixty hertz."),
         ("s6", "In the late eighteen hundreds came the current wars. Thomas Edison pushed direct current. Nikola Tesla and George Westinghouse pushed alternating current."),
         ("s7", "Alternating current won, because transformers can raise its voltage for long power lines. Westinghouse lit the Chicago World's Fair in eighteen ninety three."),
         ("s8", "And in eighteen ninety six, A C power from Niagara Falls reached the city of Buffalo, more than twenty miles away."),
         ("why", "Why does this matter? Generators, logic gates, radio, and the power grid all trace back to these people."),
         ("m1", "A common mistake: crediting Edison with A C. Edison championed D C. Tesla and Westinghouse championed A C."),
         ("m2", "Another one: thinking Boole built computers. He invented the algebra. Shannon connected it to circuits almost a century later."),
         ("try", "Now it's your turn. Match each name: Faraday, Boole, Hertz, and Westinghouse. The choices are A C power, induction, the unit of frequency, and logic algebra."),
         ("pause", PAUSE),
         ("ans1", "Faraday discovered induction. Boole invented logic algebra."),
         ("ans2", "Hertz gave his name to the unit of frequency. And Westinghouse championed A C power."),
         ("recap", "To recap: Faraday, induction. Boole and Shannon, logic. Hertz, radio waves and frequency. Edison, D C. Tesla and Westinghouse, A C.")] + CUR(),
  scenes=[dict(from_="hook", section="WHAT WE'LL LEARN", items=[it("hook", "The rules also name Hertz and Boole", "bullet"),
               it("q", "Induction · logic algebra · radio waves · the current wars", "note")]),
          dict(from_="strat1", section="STRATEGY", items=[it("strat1", "Walk the timeline → match names to discoveries", "good")]),
          dict(from_="s1", section="STEP BY STEP", head="Induction and logic", diagram=TL1, items=[it("s1", "1831 Faraday: magnet + coil → current (generators)", "bullet"),
               it("s2", "1847, 1854 Boole: true/false → 1/0", "bullet"), it("s3", "1937 Shannon: Boolean algebra = switch circuits", "good")]),
          dict(from_="s4", section="STEP BY STEP", head="Waves and the current wars", diagram=TL2, items=[it("s4", "≈1887 Hertz proves electromagnetic waves", "bullet"),
               it("s5", "1 Hz = 1 cycle per second · US outlets: 60 Hz", "eq"), it("s6", "Current wars: Edison DC vs Tesla & Westinghouse AC", "bullet"),
               it("s7", "AC wins (transformers) · 1893 World's Fair", "good"), it("s8", "1896 Niagara Falls → Buffalo", "good")]),
          dict(from_="why", section="WHY IT MATTERS", items=[it("why", "Generators · logic gates · radio · the power grid", "good")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Edison: AC   ✓ Edison: DC · Tesla & Westinghouse: AC", "warn"),
               it("m2", "✗ Boole built computers   ✓ Boole: algebra · Shannon: circuits", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=MATCH, items=[it("try", "Match: Faraday, Boole, Hertz, Westinghouse", "bullet"),
               it("ans1", "Faraday → induction · Boole → logic algebra", "eq"), it("ans2", "Hertz → frequency · Westinghouse → AC power", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Faraday: induction · Boole & Shannon: logic · Hertz: waves, Hz · Edison: DC · Tesla & Westinghouse: AC", "good")])])

# =====================================================================
# slx-09  Electrical energy and the electric bill
# =====================================================================
check(1000 * 3600, 3600000); check(1500 / 1000 * 4, 6.0); check(round(6 * 0.15, 2), 0.9)
check(60 * 5 * 30 / 1000, 9.0); check(round(9 * 0.15, 2), 1.35); check(10 * 5 * 30 / 1000, 1.5); check(round(1.5 * 0.15, 3), 0.225)
def row3(y, a, b, c, sh_all=None, sh_c=None):
    return [rect(10, y, 240, 110, a, SOFT, 32, ACC, show=sh_all), lab(280, y + 64, "×", 50, INK, show=sh_all), rect(310, y, 240, 110, b, SOFT, 32, ACC, show=sh_all),
            lab(580, y + 64, "=", 50, INK, show=sh_all), rect(610, y, 240, 110, c, GREEN_BG, 32, GOOD, show=sh_c)]
KWH_KEY = {"w": 860, "h": 420, "parts": [rect(10, 20, 840, 90, "1 W = 1 joule every second", SOFT, 34, ACC, show=0),
           rect(10, 150, 840, 90, "1 kWh = 1000 W for 1 hour", SOFT, 34, ACC, show=1),
           rect(10, 280, 840, 90, "1000 J/s × 3600 s = 3,600,000 J", GREEN_BG, 34, GOOD, show=2)]}
BILL_WORK = {"w": 860, "h": 400, "parts": [lab(430, 40, "1500 W = 1.5 kW", 36, ACC, show=0)] + row3(80, "1.5 kW", "4 h", "6 kWh", sh_all=1, sh_c=1) +
             row3(240, "6 kWh", "$0.15/kWh", "$0.90", sh_all=2, sh_c=2)}
BILL_TRY = {"w": 860, "h": 460, "parts": [lab(430, 40, "5 h a day × 30 days = 150 h", 34, INK, show=1),
            rect(10, 90, 720, 110, "60 W bulb: 9 kWh · $1.35", RED_BG, 32, BAD, show=1), rect(10, 240, 120, 110, None, GREEN_BG, show=2),
            lab(150, 305, "10 W LED: 1.5 kWh · ≈ $0.23", 32, GOOD, "left", show=2), lab(430, 420, "same light, about 1/6 the cost", 32, GOOD, show=2)]}
lesson(n=9, slug="energy-electric-bill", kind="problem", screen="Energy and Your Electric Bill, Step by Step",
  title="Electrical Energy and Your Electric Bill, Step by Step: Joules, Watt Hours and kWh", topic="power, energy, joules, kilowatt hours and the cost of electricity",
  tags=["electrical energy", "kilowatt hour", "kWh", "electric bill", "power", "watts", "joules", "LED vs incandescent"],
  lines=[("hook", "Your electric bill doesn't charge for watts or volts. It charges for kilowatt hours. Let's see what that means, and what a space heater costs."),
         ("q", "A fifteen hundred watt space heater runs for four hours. Electricity costs fifteen cents per kilowatt hour. How much energy is used, and what does it cost?"),
         ("strat1", "Here is our strategy. Energy is power times time. Convert watts to kilowatts, multiply by hours, then multiply by the price."),
         ("k1", "Here's key concept one. Power is how fast energy is used. One watt is one joule every second."),
         ("k2", "Here's key concept two. Energy is power times time. One kilowatt hour is one thousand watts, used for one hour."),
         ("k3", "That's one thousand joules a second, for three thousand six hundred seconds. So one kilowatt hour is three point six million joules."),
         ("s1", "Let's start with step one. Fifteen hundred watts is one point five kilowatts."),
         ("s2", "Now for step two. One point five kilowatts, times four hours, is six kilowatt hours."),
         ("s3", "Now for step three. Six kilowatt hours, at fifteen cents each, is ninety cents."),
         ("why", "Why does this work? The meter adds up power over time, the way a water meter adds up flow. You pay for the total, not the rate."),
         ("m1", "A common mistake: forgetting to convert. Fifteen hundred watts times four hours is six thousand watt hours. That's six kilowatt hours, not six thousand."),
         ("m2", "Another one: mixing up power and energy. A powerful device used briefly can cost less than a small one left on all month."),
         ("try", "Now it's your turn. A sixty watt bulb and a ten watt LED each run five hours a day for thirty days. Find each one's energy and cost, at fifteen cents."),
         ("pause", PAUSE),
         ("ans1", "That's one hundred fifty hours. The old bulb: sixty watts times one hundred fifty hours is nine kilowatt hours. That costs one dollar thirty five."),
         ("ans2", "The LED: ten watts times one hundred fifty hours is one point five kilowatt hours, about twenty three cents. Same light, about one sixth the cost!"),
         ("recap", "To recap: energy is power times time. Use kilowatts and hours to get kilowatt hours. Then multiply by the price per kilowatt hour.")] + CUR(),
  scenes=[dict(from_="hook", section="THE CHALLENGE", diagram={"w": 860, "h": 360, "parts": [rect(30, 60, 360, 200, "heater: 1500 W", RED_BG, 34, BAD),
               rect(470, 60, 360, 200, "runs 4 hours", SOFT, 34, ACC), lab(430, 330, "15¢ per kWh → cost?", 36, INK, show=1)]},
               items=[it("hook", "The bill charges for kilowatt hours", "bullet"), it("q", "1500 W heater · 4 h · $0.15 per kWh → energy? cost?", "note")]),
          dict(from_="strat1", section="STRATEGY", items=[it("strat1", "Energy = power × time → kW × h = kWh → × price", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", diagram=KWH_KEY, items=[it("k1", "Power: 1 W = 1 J per second", "bullet"),
               it("k2", "Energy = power × time · 1 kWh = 1000 W for 1 h", "eq"), it("k3", "1 kWh = 3.6 million J", "good")]),
          dict(from_="s1", section="WORKED SOLUTION", head="kW × h × price", diagram=BILL_WORK, items=[it("s1", "1500 W = 1.5 kW", "eq"),
               it("s2", "1.5 kW × 4 h = 6 kWh", "eq"), it("s3", "6 kWh × $0.15 = $0.90", "answer")]),
          dict(from_="why", section="WHY IT WORKS", items=[it("why", "The meter adds up power × time · you pay for the total", "good")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ 1500 × 4 = 6000 kWh   ✓ 6000 Wh = 6 kWh", "warn"),
               it("m2", "✗ Power = energy   ✓ energy = power × time", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=BILL_TRY, items=[it("try", "60 W bulb vs 10 W LED · 5 h/day · 30 days · $0.15/kWh", "bullet"),
               it("ans1", "150 h · 60 W → 9 kWh → $1.35", "eq"), it("ans2", "10 W → 1.5 kWh → ≈ $0.23", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Energy = power × time (kW × h = kWh) · cost = kWh × price", "good")])])

if __name__ == "__main__":
    for L in LESSONS:
        d = write(L)
        print(d.name, len(L["lines"]), "lines", sum(len(t.split()) for _, t in L["lines"]), "words")
