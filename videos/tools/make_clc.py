"""Generate the 40 Circuit Lab Challenge Shorts (videos/clc-NN-slug/) and the problem set.

Each problem is revised from a 2025-26 Division B invitational problem (new numbers / twist),
re-solved here: every number shown in an answer is checked by an assert before anything is written.

usage: make_clc.py [--problems-md out.md]
"""
import json, math, pathlib, argparse

k = 8.99e9
ROOT = pathlib.Path(__file__).resolve().parent.parent
PAUSE = "Pause the video and try it yourself!"
CTA = "Want more Circuit Lab practice? The link is in the description!"

def close(a, b, rel=0.006):
    assert abs(a - b) <= rel * max(abs(a), abs(b), 1e-30), (a, b)
    return True
par = lambda *r: 1 / sum(1 / x for x in r)

# ---------- diagram helpers ----------
def W(*pts): return {"k": "wire", "pts": [list(p) for p in pts]}
def R(id, a, b, label, off=None, kind="R", **kw):
    d = {"k": kind, "id": id, "a": list(a), "b": list(b), "label": label}
    if off: d["labelOff"] = off
    d.update(kw); return d
def BAT(a, b, label, off=(-40, 0)): return {"k": "bat", "a": list(a), "b": list(b), "label": label, "labelOff": list(off)}
def DOT(*ps): return [{"k": "dot", "at": list(p)} for p in ps]
def LAB(x, y, s, size=30, color=None, align="center"):
    d = {"k": "label", "at": [x, y], "s": s, "size": size, "align": align}
    if color: d["color"] = color
    return d
def Q(x, y, sign, label, id=None):
    d = {"k": "q", "at": [x, y], "sign": sign, "label": label}
    if id: d["id"] = id
    return d
def axis(x0, x1, y, ticks):  # number line for point-charge problems
    parts = [{"k": "arrow", "a": [x0, y], "b": [x1, y], "color": "#9a94ab"}]
    for x, s in ticks: parts += [W((x, y - 10), (x, y + 10)), LAB(x, y - 72, s, 26)]
    return parts

def series_loop(bat, comps, w=640, h=300):
    """battery on the left edge, components spread along top/right/bottom"""
    return {"w": w, "h": h, "parts": [W((60, h - 40), (60, 40), (w - 60, 40), (w - 60, h - 40), (60, h - 40)),
                                      BAT((60, 90), (60, h - 90), bat)] + comps}

P = []
def prob(**d): P.append(d); return d

# ============ 1. Coulomb tug of war (Brown P1 Q5) ============
F1, F2 = k * 3 * 2 / 2**2, k * 4 * 2 / 4**2
close(F1 - F2, 8.99e9)
prob(slug="coulomb-tug-of-war", title="Tug of War on a Charge", topic="Coulomb's law: superposition", src="Brown Invitational, Part 1 Q5",
  text=["+3 C at x = 0, −2 C at x = 2 m, +4 C at x = 6 m.", "Find the net force on the −2 C charge."],
  plan="force from each charge → add with directions",
  diagram={"w": 760, "h": 240, "parts": axis(40, 730, 150, [(80, "0"), (300, "2 m"), (520, "4 m"), (740 - 30, "6 m")]) +
           [Q(80, 150, "+", "+3 C"), Q(300, 150, "-", "−2 C", "q2"), Q(710, 150, "+", "+4 C")]},
  lines=[("hook", "Three charges sit on a line. Plus three coulombs at zero, minus two coulombs at two meters, and plus four coulombs at six meters. What is the net force on the minus two coulomb charge?"),
         ("plan", "Here's the plan. Find the force from each charge, then add them with directions."),
         ("s1", "The plus three pulls it left. k times three times two, over two squared. That's one and a half k."),
         ("s2", "The plus four pulls it right. k times four times two, over four squared. That's half a k."),
         ("s3", "Left wins. One and a half k minus half a k leaves one k.")],
  steps=[dict(at="s1", eq="F₁ = k·3·2 / 2² = 1.5k  (left)", hi=["q2"]),
         dict(at="s2", eq="F₂ = k·4·2 / 4² = 0.5k  (right)"),
         dict(at="s3", eq="F = 1.5k − 0.5k = 1.0k  (left)")],
  answer="F ≈ 9.0 × 10⁹ N, left", answer_say="About nine times ten to the ninth newtons, pointing left. Huge, because coulombs are giant charges!",
  check="1 k = 8.99 × 10⁹ N·m²/C² × 1 C²/m²", check_say=None)

# ============ 2. Dropping resistor (Brown P2 Q3) ============
I = 4 / 8; Rd = (12 - 4) / I; close(Rd, 16); close((12 - 4) * I, 4)
prob(slug="dropping-resistor", title="Run a 4 V Bulb on 12 V", topic="Series dropping resistor", src="Brown Invitational, Part 2 Q3",
  text=["A bulb is rated 4 V and has 8 Ω resistance.", "You only have a 12 V battery.", "What series resistor makes it glow normally, and how much power does that resistor waste?"],
  plan="bulb current → leftover voltage → R = V ÷ I",
  diagram=series_loop("12 V", [R("bulb", (200, 40), (420, 40), "bulb 8 Ω", kind="bulb"), R("Rs", (580, 60), (580, 240), "R = ?", (40, 0))]),
  lines=[("hook", "A bulb is rated for four volts and has eight ohms of resistance. But you only have a twelve volt battery. What series resistor lets it glow normally?"),
         ("plan", "Plan: find the bulb's current, find the leftover voltage, then use Ohm's law."),
         ("s1", "At four volts, the bulb's current is four divided by eight. That's half an amp."),
         ("s2", "The resistor must take the rest. Twelve minus four is eight volts."),
         ("s3", "It carries the same half amp in series. Eight volts divided by half an amp is sixteen ohms.")],
  steps=[dict(at="s1", eq="I = 4 V ÷ 8 Ω = 0.5 A", hi=["bulb"], notes=[[300, 110, "0.5 A"]]),
         dict(at="s2", eq="V_R = 12 − 4 = 8 V", hi=["Rs"]),
         dict(at="s3", eq="R = 8 V ÷ 0.5 A = 16 Ω", hi=["Rs"])],
  answer="R = 16 Ω", answer_say="Sixteen ohms!",
  check="It wastes P = 8 V × 0.5 A = 4 W", check_say="Bonus: that resistor turns eight times half, four watts, into heat.")

# ============ 3. Series vs parallel power (Brown P2 Q5) ============
close((6 + 3) / par(6, 3), 4.5)
prob(slug="series-vs-parallel-power", title="Series or Parallel: Which Burns More?", topic="Power, series vs parallel", src="Brown Invitational, Part 2 Q5",
  text=["A 6 Ω and a 3 Ω resistor go on the same battery,", "first in series, then in parallel.", "How many times more power does the battery deliver in parallel?"],
  plan="find both R_eq → P = V²/R → divide",
  diagram=None,
  lines=[("hook", "A six ohm and a three ohm resistor go on the same battery. First in series, then in parallel. How many times more power does the battery give in parallel?"),
         ("plan", "Plan: find both equivalent resistances. Then use power equals V squared over R."),
         ("s1", "In series, just add. Six plus three is nine ohms."),
         ("s2", "In parallel, product over sum. Six times three is eighteen, over nine. That's two ohms."),
         ("s3", "Same voltage, so power goes like one over R. Nine divided by two.")],
  steps=[dict(at="s1", eq="Series: 6 + 3 = 9 Ω"),
         dict(at="s2", eq="Parallel: (6 × 3) ÷ (6 + 3) = 2 Ω"),
         dict(at="s3", eq="P ∝ 1/R  →  ratio = 9 ÷ 2")],
  answer="4.5 × more power", answer_say="Four and a half times more power in parallel!",
  check="Lower resistance → more current → more power", check_say="Lower resistance means more current, and more power.")

# ============ 4. Which resistor burned out (Brown P2 Q6) ============
I0 = 12 / (6 + par(6, 6)); I1 = 12 / 12; close(I0, 4 / 3); close(I1, 1)
prob(slug="which-resistor-burned-out", title="Which Resistor Burned Out?", topic="Fault reasoning", src="Brown Invitational, Part 2 Q6",
  text=["12 V battery. R1 = 6 Ω in series with R2 ∥ R3 (6 Ω each).", "One resistor burns out (opens).", "The battery current drops from 1.33 A to 1.00 A. Which one?"],
  plan="test each open resistor → compare currents",
  diagram={"w": 680, "h": 320, "parts": [W((60, 280), (60, 40), (160, 40)), R("R1", (160, 40), (340, 40), "R1 6 Ω"),
           W((340, 40), (600, 40)), R("R2", (440, 40), (440, 280), "R2 6 Ω", (40, 0)), R("R3", (600, 40), (600, 280), "R3 6 Ω", (40, 0)),
           W((600, 280), (60, 280)), BAT((60, 100), (60, 220), "12 V")] + DOT((440, 40), (440, 280))},
  lines=[("hook", "A twelve volt battery runs R one, six ohms, in series with R two and R three in parallel, six ohms each. One resistor burns out, and the current drops from one point three three amps to exactly one amp. Which one burned out?"),
         ("plan", "Plan: imagine each resistor opening, and find the new current."),
         ("s1", "Normal: six plus three is nine ohms. Twelve over nine is one point three three amps. Matches."),
         ("s2", "If R one opens, nothing can flow. Zero amps. Not it."),
         ("s3", "If R two opens, current goes through R one and R three. Twelve ohms. Twelve volts over twelve ohms is one amp!"),
         ("s4", "And R three opening looks exactly the same, by symmetry.")],
  steps=[dict(at="s1", eq="Normal: 6 + 3 = 9 Ω → I = 1.33 A"),
         dict(at="s2", eq="R1 open → I = 0 A  ✗", hi=["R1"]),
         dict(at="s3", eq="R2 open → 6 + 6 = 12 Ω → I = 1 A  ✓", hi=["R2"]),
         dict(at="s4", eq="R3 open → same, 1 A  ✓", hi=["R3"])],
  answer="R2 or R3", answer_say="It was R two or R three, one of the parallel pair. From the battery current alone, you can't tell which!",
  check="Next test: check which one is still warm or measure each", check_say=None)

# ============ 5. Moving charges near a wire (USC MC 3) ============
close((1 / 2) * 3, 1.5)
prob(slug="charges-near-a-wire", title="Force on Moving Charges Near a Wire", topic="Magnetic force, wire field", src="USC Invitational, MC 3",
  text=["A long wire carries current I in +z.", "An electron at distance d moving at v in −z feels force F.", "Find the force on a proton at 2d moving at 3v in −z."],
  plan="B ∝ 1/r, F = qvB, then the sign of q",
  diagram=None,
  lines=[("hook", "A long wire carries current upward. An electron at distance d, moving down at speed v, feels a force F. Now a proton sits at two d, moving down at three v. What force does it feel?"),
         ("plan", "Plan: the wire's field drops like one over distance. The force is charge times speed times field. Then check the sign."),
         ("s1", "At twice the distance, the field is half as strong."),
         ("s2", "The speed is three times bigger. Half times three is one and a half."),
         ("s3", "The proton moves the same way as the electron, but its charge is opposite. So the force flips direction.")],
  steps=[dict(at="s1", eq="r = 2d  →  B → B/2"),
         dict(at="s2", eq="F ∝ v·B:  3 × ½ = 1.5"),
         dict(at="s3", eq="+e instead of −e  →  opposite direction")],
  answer="1.5 F, opposite direction", answer_say="One and a half F, pointing the opposite way from the electron's force.",
  check="A neutron would feel zero: no charge", check_say="And a neutron? Zero force. No charge, no magnetic force.")

# ============ 6. Floating wire (USC MC 9) ============
Ih = 0.05 * 9.8 / (5e-5 * 2.0); close(Ih, 4900)
prob(slug="floating-wire", title="Make a Wire Float in Earth's Field", topic="Magnetic force on a wire", src="USC Invitational, MC 9",
  text=["A 50 g wire, 2.0 m long, runs east–west.", "Earth's horizontal field is 5 × 10⁻⁵ T.", "What current makes it float? (g = 9.8 m/s²)"],
  plan="magnetic force up = weight down",
  diagram=None,
  lines=[("hook", "A fifty gram wire, two meters long, runs east to west in Earth's magnetic field of five times ten to the minus five tesla. What current would make it float?"),
         ("plan", "Plan: the magnetic force up must equal the weight down."),
         ("s1", "Weight is m g. Point oh five kilograms times nine point eight is point four nine newtons."),
         ("s2", "Magnetic force is I L B. Set I times two times five times ten to the minus five equal to point four nine."),
         ("s3", "Solve for I. Point four nine divided by ten to the minus four.")],
  steps=[dict(at="s1", eq="mg = 0.05 × 9.8 = 0.49 N"),
         dict(at="s2", eq="I·L·B = mg"),
         dict(at="s3", eq="I = 0.49 ÷ (2.0 × 5 × 10⁻⁵)")],
  answer="I = 4900 A", answer_say="Four thousand nine hundred amps! Earth's field is so weak that you'd melt the wire first.",
  check="Real wires would melt long before this", check_say=None)

# ============ 7. Divider power (USC MC 11) ============
I7 = 12 / 6000; P7 = I7**2 * 4000; close(P7, 0.016)
prob(slug="divider-power", title="Power in a Voltage Divider", topic="Series circuit power", src="USC Invitational, MC 11",
  text=["A 12 V source drives 2.0 kΩ and 4.0 kΩ in series.", "How much power does the 4.0 kΩ resistor use?"],
  plan="total R → current → P = I²R",
  diagram=series_loop("12 V", [R("Ra", (200, 40), (420, 40), "2.0 kΩ"), R("Rb", (580, 60), (580, 240), "4.0 kΩ", (40, 0))]),
  lines=[("hook", "A twelve volt source drives a two kilo ohm and a four kilo ohm resistor in series. How much power does the four kilo ohm resistor use?"),
         ("plan", "Plan: total resistance, then current, then power equals I squared R."),
         ("s1", "Total resistance is two plus four, six kilo ohms."),
         ("s2", "Current is twelve volts over six thousand ohms. Two milliamps."),
         ("s3", "Power is two milliamps squared, times four thousand ohms.")],
  steps=[dict(at="s1", eq="R = 2.0 k + 4.0 k = 6.0 kΩ"),
         dict(at="s2", eq="I = 12 V ÷ 6000 Ω = 2 mA", notes=[[310, 100, "2 mA"]]),
         dict(at="s3", eq="P = (0.002)² × 4000", hi=["Rb"])],
  answer="P = 0.016 W = 16 mW", answer_say="Point oh one six watts. That's sixteen milliwatts.",
  check="Check: V = 8 V, P = 8 × 0.002 = 0.016 W ✓", check_say="Check it another way: it gets eight volts, and eight times two milliamps is sixteen milliwatts.")

# ============ 8. Sphere capacitance (USC MC 30) ============
C8 = 4 * math.pi * 8.854e-12 * 2.5 * 0.05; close(C8, 13.9e-12, .005)
prob(slug="sphere-capacitance", title="Capacitance of a Single Sphere", topic="Capacitance", src="USC Invitational, MC 30",
  text=["A metal sphere of radius 5.0 cm sits in oil", "with dielectric constant κ = 2.5.", "Find its capacitance."],
  plan="C = 4πε₀κr",
  diagram=None,
  lines=[("hook", "A metal sphere with a five centimeter radius sits in oil with a dielectric constant of two point five. What is its capacitance?"),
         ("plan", "Plan: an isolated sphere has C equals four pi epsilon naught kappa r."),
         ("s1", "Epsilon naught is eight point eight five times ten to the minus twelve."),
         ("s2", "Multiply four pi, times epsilon naught, times two point five, times point oh five meters.")],
  steps=[dict(at="s1", eq="ε₀ = 8.85 × 10⁻¹² F/m"),
         dict(at="s2", eq="C = 4π × 8.85×10⁻¹² × 2.5 × 0.05")],
  answer="C ≈ 13.9 pF", answer_say="About thirteen point nine picofarads.",
  check="In air (κ = 1) it would be only 5.6 pF", check_say="In air it would be only five point six. The oil multiplies it by two and a half.")

# ============ 9. VCCS acting as a resistor (USC FRQ 33b) ============
Rv = 1 / 5e-3; VB = 3 * Rv / (200 + Rv); close(Rv, 200); close(VB, 1.5)
prob(slug="current-source-as-resistor", title="The Current Source That Acts Like a Resistor", topic="Dependent source", src="USC Invitational, FRQ 33(b)",
  text=["3.0 V feeds node B through 200 Ω.", "From B to ground: a voltage-controlled current source,", "I = k·V_B with k = 5 mS (it senses its own voltage).", "Find V_B."],
  plan="I = kV means R = 1/k → divider",
  diagram={"w": 640, "h": 300, "parts": [W((60, 260), (60, 40), (160, 40)), R("Rt", (160, 40), (400, 40), "200 Ω"),
           W((400, 40), (560, 40), (560, 80)), R("src", (560, 80), (560, 220), "I = k·V_B", (40, 0), kind="fuse"), W((560, 220), (560, 260), (60, 260)),
           BAT((60, 90), (60, 210), "3.0 V"), LAB(470, 20, "B", 34, "#6b3fc4")] + DOT((560, 40))},
  lines=[("hook", "A three volt source feeds node B through two hundred ohms. From B to ground sits a strange current source. It pushes a current equal to k times its own voltage, with k equal to five milli siemens. What is the voltage at B?"),
         ("plan", "Plan: current proportional to voltage is just Ohm's law. So treat it as a resistor."),
         ("s1", "If I equals k times V, then V over I equals one over k. One over five milli siemens is two hundred ohms."),
         ("s2", "Now it's a voltage divider. Two hundred ohms on top, two hundred ohms on the bottom."),
         ("s3", "Equal resistors split the voltage in half.")],
  steps=[dict(at="s1", eq="R = 1/k = 1 ÷ 0.005 = 200 Ω", hi=["src"]),
         dict(at="s2", eq="V_B = 3.0 × 200 ÷ (200 + 200)"),
         dict(at="s3", eq="Equal halves → 1.5 V")],
  answer="V_B = 1.5 V", answer_say="One point five volts!",
  check="Check: I = 0.005 × 1.5 = 7.5 mA both parts ✓", check_say="Check: five milli siemens times one point five volts is seven point five milliamps, the same as the top resistor carries.")

# ============ 10. Ladder (USC FRQ 34) ============
r = 2.0; stages = [r]
for _ in range(3): stages.append(par(r, r + stages[-1]))
close(stages[1], 4 / 3); close(stages[2], 1.25); close(stages[3], 1.2381); close(r * (math.sqrt(5) - 1) / 2, 1.236)
prob(slug="infinite-ladder", title="The Infinite Resistor Ladder", topic="Ladder networks", src="USC Invitational, FRQ 34",
  text=["Every resistor is 2 Ω. Stage 1 is one resistor.", "Each new stage: put the old network in series with 2 Ω,", "then put another 2 Ω across the whole thing.", "What does the infinite ladder approach?"],
  plan="build a few stages → set R_next = R",
  diagram={"w": 820, "h": 300, "parts": [W((60, 60), (700, 60)), W((60, 240), (700, 240)),
           R("a", (120, 60), (120, 240), "2", (34, 0)), R("s1", (180, 60), (300, 60), "2"), R("b", (340, 60), (340, 240), "2", (34, 0)),
           R("s2", (400, 60), (520, 60), "2"), R("c", (560, 60), (560, 240), "2", (34, 0)), LAB(760, 150, "…", 60), LAB(40, 150, "R →", 30)]
           + DOT((120, 60), (120, 240), (340, 60), (340, 240), (560, 60), (560, 240))},
  lines=[("hook", "Every resistor is two ohms. Stage one is a single resistor. Each new stage puts the old network in series with two ohms, then puts another two ohms across it. What does the infinite ladder approach?"),
         ("plan", "Plan: build a few stages to see the pattern. Then use the infinite trick."),
         ("s1", "Stage two: two plus two is four, in parallel with two. That's one point three three ohms."),
         ("s2", "Stage three: two plus one point three three, in parallel with two. One point two five ohms."),
         ("s3", "It's settling down. For an infinite ladder, adding a stage changes nothing. So R equals two in parallel with two plus R."),
         ("s4", "That gives R squared plus two R minus four equals zero. The quadratic formula gives R equals square root of five, minus one.")],
  steps=[dict(at="s1", eq="R₂ = 2 ∥ (2 + 2) = 1.333 Ω"),
         dict(at="s2", eq="R₃ = 2 ∥ (2 + 1.333) = 1.25 Ω"),
         dict(at="s3", eq="R = 2 ∥ (2 + R)"),
         dict(at="s4", eq="R² + 2R − 4 = 0  →  R = √5 − 1")],
  answer="R = √5 − 1 ≈ 1.24 Ω", answer_say="Root five minus one, about one point two four ohms. The golden ratio hides inside!",
  check="Stage 4 is already 1.238 Ω", check_say="Stage four is already one point two three eight. Very close!")

# ============ 11. NOR latch (USC FRQ 36) ============
def nor_latch(seq, q):
    out = []
    for top, bot in seq:
        # top gate: Q = NOR(top, Qbar); bottom gate: Qbar = NOR(bot, Q)
        for _ in range(4):
            qbar = int(not (bot or q)); q = int(not (top or qbar))
        out.append(q)
    return out
assert nor_latch([(0, 1), (0, 0), (1, 0), (0, 0), (0, 1), (0, 0)], 1) == [1, 1, 0, 0, 1, 1]
prob(slug="nor-latch-memory", title="Two NOR Gates That Remember", topic="Logic: SR latch", src="USC Invitational, FRQ 36",
  text=["Two NOR gates are cross-coupled. Free inputs: TOP and BOTTOM.", "Output Q comes from the top gate. Start: both inputs 0, Q = 1.", "Then: BOTTOM→1, BOTTOM→0, TOP→1, TOP→0, BOTTOM→1, BOTTOM→0. Find Q after each."],
  plan="a 1 into a NOR forces 0; 0 0 holds",
  diagram={"w": 640, "h": 340, "parts": [{"k": "gate", "at": [330, 90], "type": "NOR", "id": "g1", "label": "Q"},
           {"k": "gate", "at": [330, 250], "type": "NOR", "id": "g2", "label": "Q̄"},
           W((60, 70), (280, 70)), W((60, 270), (280, 270)), W((390, 90), (560, 90)), W((390, 250), (560, 250)),
           W((470, 90), (470, 140), (220, 200), (220, 230), (280, 230)), W((470, 250), (470, 200), (220, 140), (220, 110), (280, 110)),
           LAB(40, 70, "TOP", 26, None, "right"), LAB(40, 270, "BOTTOM", 26, None, "right"), LAB(600, 90, "Q", 34, "#6b3fc4")]},
  lines=[("hook", "Two NOR gates are wired so each output feeds the other gate. The output Q comes from the top gate, and it starts at one. Now flip the inputs: bottom to one, back to zero, top to one, back to zero, bottom to one, back to zero. What is Q after each step?"),
         ("plan", "Plan: a one into a NOR gate forces its output to zero. Two zeros means it holds what it had."),
         ("s1", "Bottom goes to one. The bottom gate outputs zero, so the top gate sees zero, zero. Q is one."),
         ("s2", "Bottom back to zero. Nothing forces a change. Q holds at one."),
         ("s3", "Top goes to one. That forces Q to zero. Then top back to zero, and Q holds at zero."),
         ("s4", "Bottom to one sets Q to one again. Bottom back to zero, and it holds at one.")],
  steps=[dict(at="s1", eq="BOTTOM = 1  →  Q = 1", hi=["g2"]),
         dict(at="s2", eq="BOTTOM = 0  →  Q = 1 (hold)"),
         dict(at="s3", eq="TOP = 1  →  Q = 0", hi=["g1"]),
         dict(at="s3", frac=.65, eq="TOP = 0  →  Q = 0 (hold)"),
         dict(at="s4", eq="BOTTOM = 1  →  Q = 1", hi=["g2"]),
         dict(at="s4", frac=.65, eq="BOTTOM = 0  →  Q = 1 (hold)")],
  answer="Q: 1, 1, 0, 0, 1, 1", answer_say="One, one, zero, zero, one, one.",
  check="Same inputs (0, 0), different outputs → it's memory!", check_say="Notice: inputs zero zero gave both one and zero. That's memory. This is an S R latch!")

# ============ 12. Solenoid cancel (USC FRQ 37b) ============
# big: B_end = mu N I / (2L); small: mu N Is / (L/50) -> Is = I/100
close((1 / 2) / 50, 1 / 100)
prob(slug="solenoid-cancel", title="Cancel a Solenoid's Field", topic="Solenoid fields", src="USC Invitational, FRQ 37(b)",
  text=["A long solenoid: N turns, length L, current I.", "At its end face, the field is half the center field.", "A tiny solenoid (same N, length L/50) sits at that face.", "What current gives zero net field at its center?"],
  plan="B = μ₀NI/L, end = half → set equal",
  diagram=None,
  lines=[("hook", "A long solenoid has N turns, length L, and current I. At its end, the field is half the center field. A tiny solenoid with the same N turns but only one fiftieth the length sits right at that end. What current in it makes the net field zero?"),
         ("plan", "Plan: a solenoid's field is mu naught N I over L. Make the tiny one's field cancel the big one's end field."),
         ("s1", "The big solenoid's end field is half of mu naught N I over L."),
         ("s2", "The tiny solenoid's field is mu naught N times its current, over L over fifty. That's fifty times bigger per amp."),
         ("s3", "Set fifty times its current equal to one half I. Run it in the opposite direction.")],
  steps=[dict(at="s1", eq="B_end = ½ · μ₀NI / L"),
         dict(at="s2", eq="B_small = μ₀N·I_s / (L/50) = 50·μ₀N·I_s / L"),
         dict(at="s3", eq="50·I_s = ½·I  →  I_s = I/100")],
  answer="I_s = I / 100, opposite way", answer_say="One hundredth of I, flowing the opposite direction.",
  check="Short solenoid, same turns → much stronger per amp", check_say=None)

# ============ 13. Ring of charge (Arch 48) ============
E13 = k * 40e-6 * 0.04 / (0.04**2 + 0.03**2)**1.5; F13 = -500e-9 * E13; a13 = F13 / 0.5
close(E13, 1.1507e8, .002); close(a13, -115.1, .003)
prob(slug="ring-of-charge", title="Released Near a Ring of Charge", topic="Field of a charged ring", src="Archimedean Invitational, Q48",
  text=["A ring of radius 3 cm carries +40 µC.", "A −500 nC, 0.5 kg charge sits on the axis 4 cm from the center.", "Find its acceleration when released (away from the ring = +)."],
  plan="E = kQz / (z² + R²)^(3/2) → F = qE → a = F/m",
  diagram=None,
  lines=[("hook", "A ring of radius three centimeters carries plus forty micro coulombs. A minus five hundred nano coulomb charge, with a mass of half a kilogram, sits on the ring's axis four centimeters from the center. What is its acceleration when released?"),
         ("plan", "Plan: use the ring's field on its axis. Then F equals q E, and a equals F over m."),
         ("s1", "Z squared plus R squared is point oh five meters, squared. A three, four, five triangle!"),
         ("s2", "E equals k times forty micro coulombs times point oh four, over point oh five cubed. About one point one five times ten to the eight newtons per coulomb."),
         ("s3", "The force is minus five hundred nano coulombs times that field. About minus fifty seven newtons, pulling toward the ring."),
         ("s4", "Divide by half a kilogram.")],
  steps=[dict(at="s1", eq="√(z² + R²) = √(4² + 3²) cm = 5 cm"),
         dict(at="s2", eq="E = k·40µC·0.04 / 0.05³ ≈ 1.15 × 10⁸ N/C"),
         dict(at="s3", eq="F = (−500 nC)·E ≈ −57.5 N"),
         dict(at="s4", eq="a = −57.5 ÷ 0.5")],
  answer="a ≈ −115 m/s² (toward ring)", answer_say="About minus one hundred fifteen meters per second squared, toward the ring.",
  check="Negative charge is attracted to the positive ring ✓", check_say=None)

# ============ 14. Rod of charge (Arch 49) ============
F14 = k * 10e-3 * 1e-9 / (0.05 * 0.55); close(F14, 3.269, .002)
prob(slug="charged-rod", title="Force From a Charged Rod", topic="Field of a charged rod", src="Archimedean Invitational, Q49",
  text=["A 50 cm rod carries 10 mC spread evenly.", "A +1.0 nC charge sits on the rod's axis, 5 cm past one end.", "Find the force on it."],
  plan="F = kQq / [d(d + L)]",
  diagram=None,
  lines=[("hook", "A fifty centimeter rod carries ten milli coulombs spread evenly along it. A one nano coulomb charge sits on the rod's axis, five centimeters past one end. What force does it feel?"),
         ("plan", "Plan: for a point on the axis of a uniform rod, F equals k Q q over d times d plus L."),
         ("s1", "Here d is point oh five meters and L is point five. So d plus L is point five five."),
         ("s2", "k times ten milli coulombs times one nano coulomb is about point oh nine."),
         ("s3", "Divide by point oh five times point five five.")],
  steps=[dict(at="s1", eq="d = 0.05 m,  d + L = 0.55 m"),
         dict(at="s2", eq="kQq = 8.99×10⁹ × 0.01 × 10⁻⁹ ≈ 0.0899"),
         dict(at="s3", eq="F = 0.0899 ÷ (0.05 × 0.55)")],
  answer="F ≈ 3.27 N, away from rod", answer_say="About three point two seven newtons, pushing away from the rod.",
  check="Far away (d ≫ L) it becomes kQq/d², a point charge", check_say="Tip: from far away, d plus L is about d, and it becomes a point charge.")

# ============ 15. RC current (Arch 50) ============
I15 = 12 / 2 * math.exp(-4 / 8); close(I15, 3.639, .002)
prob(slug="rc-charging-current", title="Current in a Charging Capacitor", topic="RC circuits", src="Archimedean Invitational, Q50",
  text=["A 12 V battery charges an empty 4 F capacitor", "through a 2 Ω resistor.", "What is the current at t = 4 s?"],
  plan="τ = RC → I = (V/R)·e^(−t/τ)",
  diagram=series_loop("12 V", [R("Rr", (200, 40), (420, 40), "2 Ω"), R("Cc", (580, 60), (580, 240), "4 F", (40, 0), kind="C")]),
  lines=[("hook", "A twelve volt battery charges an empty four farad capacitor through a two ohm resistor. What is the current after four seconds?"),
         ("plan", "Plan: find the time constant. Then the current decays like e to the minus t over tau."),
         ("s1", "The time constant is R times C. Two times four is eight seconds."),
         ("s2", "At the start, the empty capacitor acts like a wire. Twelve over two is six amps."),
         ("s3", "After four seconds, multiply by e to the minus four over eight. That's about point six one.")],
  steps=[dict(at="s1", eq="τ = RC = 2 × 4 = 8 s"),
         dict(at="s2", eq="I₀ = 12 V ÷ 2 Ω = 6 A", hi=["Rr"]),
         dict(at="s3", eq="I = 6 · e^(−4/8) = 6 × 0.607")],
  answer="I ≈ 3.64 A", answer_say="About three point six four amps.",
  check="After one τ (8 s) it would be 37% of 6 A", check_say="After one full time constant, it would be thirty seven percent, about two point two amps.")

# ============ 16. Heater resistance from heating (Arch 99) ============
Qh = 200 * 0.90 * 50; Ee = Qh / 0.8; Ph = Ee / 1200; Rh = 120**2 / Ph
close(Qh, 9000); close(Ph, 9.375); close(Rh, 1536)
prob(slug="heater-resistance", title="Find the Heater's Resistance", topic="Joule heating and efficiency", src="Archimedean Invitational, Q99",
  text=["A 120 V heater is 80% efficient.", "In 20 minutes it heats 200 g of aluminum (c = 0.90 J/g·°C)", "from 20 °C to 70 °C. Find its resistance."],
  plan="heat → electrical energy → power → R = V²/P",
  diagram=None,
  lines=[("hook", "A one hundred twenty volt heater is eighty percent efficient. In twenty minutes, it heats two hundred grams of aluminum from twenty to seventy degrees Celsius. What is the heater's resistance?"),
         ("plan", "Plan: heat absorbed, then electrical energy, then power, then resistance."),
         ("s1", "Heat is m c delta T. Two hundred times point nine times fifty is nine thousand joules."),
         ("s2", "Only eighty percent becomes heat. So the electrical energy is nine thousand over point eight, eleven thousand two hundred fifty joules."),
         ("s3", "Twenty minutes is twelve hundred seconds. Power is about nine point three eight watts."),
         ("s4", "R equals V squared over P. One hundred twenty squared over nine point three seven five.")],
  steps=[dict(at="s1", eq="Q = 200 × 0.90 × 50 = 9000 J"),
         dict(at="s2", eq="E = 9000 ÷ 0.80 = 11 250 J"),
         dict(at="s3", eq="P = 11 250 ÷ 1200 s = 9.375 W"),
         dict(at="s4", eq="R = 120² ÷ 9.375")],
  answer="R = 1536 Ω", answer_say="One thousand five hundred thirty six ohms.",
  check="High resistance → low power → slow heating", check_say=None)

# ============ 17. Heater + expansion (Arch 104) ============
dT = 0.009 / (3 * 12e-6); m17 = 10 * 7.85; Q17 = m17 * 0.47 * dT; P17 = 0.75 * 20**2 / 4; t17 = Q17 / P17
close(dT, 250); close(Q17, 9223.75); close(P17, 75); close(t17, 123.0, .003)
prob(slug="heater-expansion", title="Heat Steel Until It Grows", topic="Heating + thermal expansion", src="Archimedean Invitational, Q104",
  text=["A 10 cm³ steel cube (7.85 g/cm³, c = 0.47 J/g·°C, α = 12 × 10⁻⁶ /°C)", "is heated by a 20 V, 4 Ω heater that is 75% efficient.", "How long until its volume grows by 0.9%?"],
  plan="ΔV/V = 3αΔT → heat → power → time",
  diagram=None,
  lines=[("hook", "A ten cubic centimeter steel cube is heated by a twenty volt, four ohm heater that is seventy five percent efficient. How long until the cube's volume grows by zero point nine percent?"),
         ("plan", "Plan: find the temperature rise from the expansion. Then the heat, the power, and the time."),
         ("s1", "Volume grows three alpha delta T. Point oh oh nine over three times twelve millionths gives two hundred fifty degrees."),
         ("s2", "The mass is ten times seven point eight five, seventy eight and a half grams. Heat is seventy eight point five times point four seven times two fifty. About nine thousand two hundred joules."),
         ("s3", "Heater power is V squared over R, one hundred watts. Seventy five percent useful makes seventy five watts."),
         ("s4", "Time is heat over power.")],
  steps=[dict(at="s1", eq="ΔT = 0.009 ÷ (3 × 12×10⁻⁶) = 250 °C"),
         dict(at="s2", eq="Q = 78.5 g × 0.47 × 250 ≈ 9224 J"),
         dict(at="s3", eq="P = 0.75 × 20² ÷ 4 = 75 W"),
         dict(at="s4", eq="t = 9224 ÷ 75")],
  answer="t ≈ 123 s", answer_say="About one hundred twenty three seconds, just over two minutes.",
  check="Volume expansion uses 3α (three directions)", check_say="Remember: volume uses three alpha, because it grows in three directions.")

# ============ 18. Opposite-polarity capacitors (Arch 107) ============
close((6 * 10 - 4 * 5) / 10, 4)
prob(slug="flipped-capacitors", title="Joining Capacitors the Wrong Way Round", topic="Capacitor charge sharing", src="Archimedean Invitational, Q107",
  text=["C1 = 6 µF is charged to 10 V; C2 = 4 µF to 5 V.", "They are disconnected, then joined + to − (opposite polarity).", "What is the final voltage?"],
  plan="charges → subtract (opposite) → V = Q/C_total",
  diagram=None,
  lines=[("hook", "A six micro farad capacitor is charged to ten volts. A four micro farad capacitor is charged to five volts. Then they're joined backwards, positive plate to negative plate. What is the final voltage?"),
         ("plan", "Plan: find each charge. Opposite polarity means the charges cancel. Then V equals Q over C."),
         ("s1", "Q one is six times ten, sixty micro coulombs. Q two is four times five, twenty micro coulombs."),
         ("s2", "Joined backwards, they cancel. Sixty minus twenty leaves forty micro coulombs."),
         ("s3", "Now they're in parallel. Total capacitance is ten micro farads. Forty over ten.")],
  steps=[dict(at="s1", eq="Q₁ = 6 × 10 = 60 µC,  Q₂ = 4 × 5 = 20 µC"),
         dict(at="s2", eq="Q = 60 − 20 = 40 µC"),
         dict(at="s3", eq="V = 40 µC ÷ (6 + 4) µF")],
  answer="V = 4 V", answer_say="Four volts.",
  check="Joined the same way: (60 + 20) ÷ 10 = 8 V", check_say="If you joined them the normal way, you'd get eighty over ten, eight volts.")

# ============ 19. Partial dielectric (Arch 108) ============
close(12 * 6 / (4 + 2 / 4), 16)
prob(slug="partial-dielectric", title="A Capacitor Half Full of Plastic", topic="Dielectrics", src="Archimedean Invitational, Q108",
  text=["A parallel-plate capacitor has a 6 mm gap and C = 12 µF in air.", "A 2 mm slab with κ = 4 is slid in (4 mm of air remain).", "Find the new capacitance."],
  plan="layers in series → effective gap",
  diagram=None,
  lines=[("hook", "A parallel plate capacitor has a six millimeter gap and twelve micro farads in air. A two millimeter plastic slab with a dielectric constant of four slides in, leaving four millimeters of air. What's the new capacitance?"),
         ("plan", "Plan: the two layers act like capacitors in series. A slab of thickness t acts like air of thickness t over kappa."),
         ("s1", "The slab acts like two over four, half a millimeter of air."),
         ("s2", "Effective gap: four plus a half is four and a half millimeters."),
         ("s3", "Capacitance goes like one over the gap. Twelve times six over four point five.")],
  steps=[dict(at="s1", eq="slab: 2 mm ÷ 4 = 0.5 mm of 'air'"),
         dict(at="s2", eq="d_eff = 4 + 0.5 = 4.5 mm"),
         dict(at="s3", eq="C = 12 µF × 6 ÷ 4.5")],
  answer="C = 16 µF", answer_say="Sixteen micro farads.",
  check="Filling the whole gap would give 4 × 12 = 48 µF", check_say="Fill the whole gap and you'd get four times, forty eight micro farads.")

# ============ 20. Tetrahedron of resistors (Arch 110) ============
RAB = 12 / 2; IBC = 12 / 12; close(24 / RAB, 4); close(IBC, 1)
prob(slug="resistor-tetrahedron", title="A Pyramid of Resistors", topic="Symmetry in networks", src="Archimedean Invitational, Q110",
  text=["Four nodes A, B, C, D; a 12 Ω resistor on every one of the 6 edges.", "24 V is applied between A and B.", "Find R_AB and the current in edge BC."],
  plan="symmetry: C and D at the same voltage → CD carries 0",
  diagram={"w": 600, "h": 420, "parts": [R("AB", (100, 360), (500, 360), "12 Ω", (0, 40)), R("AC", (100, 360), (300, 60), "", None),
           R("BC", (500, 360), (300, 60), "", None), R("AD", (100, 360), (300, 240), "", None), R("BD", (500, 360), (300, 240), "", None),
           R("CD", (300, 60), (300, 240), "", None), LAB(70, 390, "A", 40, "#6b3fc4"), LAB(530, 390, "B", 40, "#6b3fc4"),
           LAB(300, 22, "C", 40, "#6b3fc4"), LAB(340, 268, "D", 40, "#6b3fc4")] + DOT((100, 360), (500, 360), (300, 60), (300, 240))},
  lines=[("hook", "Four points, A, B, C, and D, are joined by six twelve ohm resistors, one on every edge of a pyramid. Twenty four volts goes between A and B. Find the resistance between A and B, and the current in edge B C."),
         ("plan", "Plan: use symmetry. C and D sit at the same voltage, so resistor C D carries no current."),
         ("s1", "Remove C D. Now there are three paths from A to B: straight, through C, and through D."),
         ("s2", "Paths: twelve ohms, twenty four ohms, and twenty four ohms. In parallel, that's six ohms."),
         ("s3", "Path A C B gets twenty four volts across twenty four ohms. One amp flows through it, including edge B C.")],
  steps=[dict(at="s1", eq="V_C = V_D  →  I_CD = 0", hi=["CD"]),
         dict(at="s2", eq="R_AB = 12 ∥ 24 ∥ 24 = 6 Ω", hi=["AB"]),
         dict(at="s3", eq="I_BC = 24 V ÷ (12 + 12) Ω = 1 A", hi=["AC", "BC"])],
  answer="R_AB = 6 Ω,  I_BC = 1 A", answer_say="Six ohms between A and B, and one amp in edge B C.",
  check="Total: 24 V ÷ 6 Ω = 4 A = 2 + 1 + 1 ✓", check_say="Check: total current is four amps. Two straight across, plus one plus one. It adds up!")

# ============ 21. Minimum resistance (Berk MC 27) ============
close(par(2, 3, 4), 12 / 13)
prob(slug="smallest-resistance", title="Make the Smallest Resistance", topic="Equivalent resistance", src="Berkeley Invitational, MC 27",
  text=["You have resistors of 2, 3, 4, 6 and 12 Ω.", "Using exactly three of them, what is the smallest", "equivalent resistance you can make?"],
  plan="parallel shrinks R → pick the three smallest",
  diagram=None,
  lines=[("hook", "You have resistors of two, three, four, six, and twelve ohms. Using exactly three of them, what's the smallest resistance you can make?"),
         ("plan", "Plan: parallel always makes resistance smaller than the smallest one. So put the three smallest in parallel."),
         ("s1", "Pick two, three, and four ohms."),
         ("s2", "Add the reciprocals. One half, plus one third, plus one quarter is thirteen twelfths."),
         ("s3", "Flip it over. Twelve thirteenths of an ohm.")],
  steps=[dict(at="s1", eq="Pick 2, 3, 4 Ω, all in parallel"),
         dict(at="s2", eq="1/R = ½ + ⅓ + ¼ = 13/12"),
         dict(at="s3", eq="R = 12/13 Ω")],
  answer="R = 12/13 ≈ 0.92 Ω", answer_say="Twelve thirteenths, about point nine two ohms.",
  check="Largest? All series: 4 + 6 + 12 = 22 Ω", check_say="And the largest? Put the three biggest in series. Twenty two ohms.")

# ============ 22. Capacitor design (Berk MC 29) ============
close(par(2, 6) + 1 + 3, 5.5)
prob(slug="capacitor-puzzle", title="Build Exactly 5.5 F", topic="Capacitor combinations", src="Berkeley Invitational, MC 29",
  text=["You have capacitors of 1, 2, 3, 4 and 6 F.", "Using exactly four, build exactly 5.5 F.", "How must they be connected?"],
  plan="parallel adds; series pair makes a fraction",
  diagram=None,
  lines=[("hook", "You have capacitors of one, two, three, four, and six farads. Use exactly four of them to make exactly five and a half farads. How?"),
         ("plan", "Plan: capacitors in parallel just add. A pair in series makes a fraction. So we need one series pair."),
         ("s1", "First, put two and six in series. Product over sum gives twelve over eight. That is one and a half farads."),
         ("s2", "We need four more. One plus three is four, in parallel!"),
         ("s3", "One and a half, plus one, plus three, is five and a half.")],
  steps=[dict(at="s1", eq="2 F series 6 F = 12 ÷ 8 = 1.5 F"),
         dict(at="s2", eq="need 5.5 − 1.5 = 4 F = 1 F + 3 F"),
         dict(at="s3", eq="1.5 + 1 + 3 = 5.5 F  ✓")],
  answer="(2 F series 6 F) ∥ 1 F ∥ 3 F", answer_say="Two and six in series, then that pair in parallel with one and three.",
  check="Capacitors combine the opposite way from resistors", check_say="Remember: capacitors combine the opposite way from resistors.")

# ============ 23. Series-parallel full analysis (Berk Sec2 Q1) ============
Req23 = 4 + par(6, 12); I23 = 12 / Req23; I3 = I23 * 6 / 18
close(Req23, 8); close(I23, 1.5); close(I3, .5); close(I3**2 * 6, 1.5); close(12 - I23 * 4, 6)
prob(slug="series-parallel-node-voltages", title="Every Current, Every Voltage", topic="Series-parallel analysis", src="Berkeley Invitational, Section 2 Q1",
  text=["12 V battery. R1 = 4 Ω in series with R2 = 6 Ω,", "and R2 is in parallel with R3 + R4 (6 Ω each, in series).", "Find R_eq, the current through R3, and the voltage at point 1 (after R1)."],
  plan="combine → total current → current divider",
  diagram={"w": 700, "h": 340, "parts": [W((60, 300), (60, 40), (140, 40)), R("R1", (140, 40), (300, 40), "R1 4 Ω"), W((300, 40), (620, 40)),
           R("R2", (420, 40), (420, 300), "R2 6 Ω", (-40, 0)), R("R3", (620, 40), (620, 170), "R3 6 Ω", (40, 0)), R("R4", (620, 170), (620, 300), "R4 6 Ω", (40, 0)),
           W((620, 300), (60, 300)), BAT((60, 100), (60, 240), "12 V"), LAB(360, 76, "1", 32, "#6b3fc4")] + DOT((420, 40), (420, 300))},
  lines=[("hook", "A twelve volt battery drives R one, four ohms, in series with a parallel section. R two, six ohms, sits in parallel with R three plus R four, six ohms each. Find the total resistance, the current through R three, and the voltage at point one."),
         ("plan", "Plan: combine from the inside out. Find the total current, then split it."),
         ("s1", "R three plus R four is twelve ohms. Twelve in parallel with six is four ohms."),
         ("s2", "Add R one. Four plus four is eight ohms. The total current is twelve over eight, one and a half amps."),
         ("s3", "Split it. The twelve ohm branch gets six over eighteen of the current. That's half an amp through R three."),
         ("s4", "R one drops one and a half times four, six volts. So point one sits at twelve minus six, six volts.")],
  steps=[dict(at="s1", eq="R3 + R4 = 12 Ω;  6 ∥ 12 = 4 Ω", hi=["R2", "R3", "R4"]),
         dict(at="s2", eq="R_eq = 4 + 4 = 8 Ω,  I = 12 ÷ 8 = 1.5 A", notes=[[220, 100, "1.5 A"]]),
         dict(at="s3", eq="I₃ = 1.5 × 6 ÷ (6 + 12) = 0.5 A", hi=["R3"], notes=[[540, 110, "0.5 A"]]),
         dict(at="s4", eq="V₁ = 12 − 1.5 × 4 = 6 V", hi=["R1"])],
  answer="8 Ω,  0.5 A,  6 V", answer_say="Eight ohms total, half an amp through R three, and six volts at point one.",
  check="R2 gets 1.0 A: 1.0 + 0.5 = 1.5 A ✓", check_say="Check: R two carries one amp. One plus a half is one and a half. It adds up!")

# ============ 24. Nested ladder + energy (Berk Sec2 Q2) ============
inner = par(12, 12); b3 = 6 + inner; mid = par(12, b3); Req24 = 2 + mid; I24 = 12 / Req24
close(inner, 6); close(b3, 12); close(mid, 6); close(Req24, 8); close(I24, 1.5)
I3b = I24 / 2; I6 = I3b / 2; close(I6 * 4, 1.5); close(12 * I24 * 7200, 129600)
prob(slug="nested-network-energy", title="A Nested Network and Its Energy Bill", topic="Nested series-parallel, energy", src="Berkeley Invitational, Section 2 Q2",
  text=["12 V battery. R1 = 2 Ω in series with: R2 = 12 Ω in parallel with", "[R3 = 6 Ω + (R4 = 12 Ω ∥ (R5 + R6 + R7, 4 Ω each))].", "Find R_eq, the voltage across R6, and the energy used in 2 hours."],
  plan="innermost first → total current → divide twice",
  diagram={"w": 820, "h": 360, "parts": [W((60, 320), (60, 40), (120, 40)), R("R1", (120, 40), (240, 40), "R1 2"), W((240, 40), (420, 40)),
           R("R2", (300, 40), (300, 320), "R2 12", (-34, 0)), R("R3", (420, 40), (560, 40), "R3 6"), W((560, 40), (760, 40)),
           R("R4", (600, 40), (600, 320), "R4 12", (-36, 0)), R("R5", (760, 40), (760, 130), "4", (-34, 0)), R("R6", (760, 130), (760, 230), "R6 4", (-34, 0)),
           R("R7", (760, 230), (760, 320), "4", (-34, 0)), W((760, 320), (60, 320)), BAT((60, 110), (60, 250), "12 V")]
           + DOT((300, 40), (300, 320), (600, 40), (600, 320))},
  lines=[("hook", "A twelve volt battery drives a nested network. R one, two ohms, leads to R two, twelve ohms, in parallel with R three, six ohms, plus R four, twelve ohms, which is in parallel with three four ohm resistors in series. Find the total resistance, the voltage across R six, and the energy used in two hours."),
         ("plan", "Plan: start from the innermost part and work outward."),
         ("s1", "R five, six, and seven add to twelve. Twelve in parallel with R four's twelve is six ohms."),
         ("s2", "Add R three. Six plus six is twelve. That's in parallel with R two's twelve, six ohms. Plus R one makes eight ohms."),
         ("s3", "Total current: twelve over eight, one and a half amps. Equal twelves split it in half, then in half again. R six gets point three seven five amps."),
         ("s4", "R six drops point three seven five times four, one and a half volts. Energy: twelve volts times one and a half amps is eighteen watts. Times seven thousand two hundred seconds.")],
  steps=[dict(at="s1", eq="R5+R6+R7 = 12;  12 ∥ 12 = 6 Ω", hi=["R4", "R5", "R6", "R7"]),
         dict(at="s2", eq="6 + 6 = 12;  12 ∥ 12 = 6;  R_eq = 2 + 6 = 8 Ω"),
         dict(at="s3", eq="I = 1.5 A → 0.75 A → I₆ = 0.375 A", hi=["R6"]),
         dict(at="s4", eq="V₆ = 0.375 × 4 = 1.5 V;  E = 18 W × 7200 s")],
  answer="8 Ω,  1.5 V,  129.6 kJ", answer_say="Eight ohms, one and a half volts across R six, and one hundred twenty nine point six kilo joules.",
  check="Equal parallel branches split current in half", check_say=None)

# ============ 25. Field superposition (Berk Sec3) ============
E1 = k * 3 / 4**2 - k * 3 / 2**2; E2 = -k * 3 / 4**2 - k * 3 / 2**2
close(E1, -9 * k / 16); close(E2, -15 * k / 16)
prob(slug="field-between-charges", title="The Field Between Two Charges", topic="Electric field superposition", src="Berkeley Invitational, Section 3",
  text=["+3 C at x = −3 m and +3 C at x = +3 m.", "Find the electric field at x = 1 m.", "Then flip the left charge to −3 C. Find it again."],
  plan="E = kq/r² from each → add with directions",
  diagram={"w": 760, "h": 240, "parts": axis(30, 740, 150, [(80, "−3"), (380 - 2, "0"), (480, "1"), (680, "+3")]) +
           [Q(80, 150, "+", "+3 C", "qL"), Q(680, 150, "+", "+3 C", "qR"), {"k": "dot", "at": [480, 150]}]},
  lines=[("hook", "Plus three coulombs sits at minus three meters, and another plus three coulombs at plus three meters. What's the electric field at x equals one? Then flip the left charge to negative. What is it now?"),
         ("plan", "Plan: find each charge's field, k q over r squared, and add them with directions."),
         ("s1", "The left charge is four meters away. Its field points away from it, to the right. Three k over sixteen."),
         ("s2", "The right charge is two meters away. Its field points left. Three k over four, which is twelve k over sixteen."),
         ("s3", "Left wins. Net field is nine k over sixteen, pointing left."),
         ("s4", "Now flip the left charge. Its field points toward it, to the left. Both point left! Three k over sixteen plus twelve k over sixteen.")],
  steps=[dict(at="s1", eq="E_L = k·3/4² = 3k/16  (→)", hi=["qL"]),
         dict(at="s2", eq="E_R = k·3/2² = 12k/16  (←)", hi=["qR"]),
         dict(at="s3", eq="E = 12k/16 − 3k/16 = 9k/16  (←)"),
         dict(at="s4", eq="Flipped: 3k/16 + 12k/16 = 15k/16  (←)", hi=["qL"])],
  answer="9k/16 ←, then 15k/16 ←", answer_say="Nine k over sixteen, then fifteen k over sixteen. Both pointing left. About five and eight times ten to the ninth newtons per coulomb.",
  check="9k/16 ≈ 5.1 × 10⁹ N/C,  15k/16 ≈ 8.4 × 10⁹ N/C", check_say=None)

# ============ 26. Energy (MV 1) ============
close(9**2 / 30 * 20, 54)
prob(slug="battery-work", title="How Much Work Does the Battery Do?", topic="Electrical energy", src="Monta Vista Invitational, Q1",
  text=["A 9 V battery is connected to a 30 Ω resistor for 20 s.", "How much work does the battery do?"],
  plan="P = V²/R → W = P·t",
  diagram=series_loop("9 V", [R("Rw", (240, 40), (460, 40), "30 Ω")]),
  lines=[("hook", "A nine volt battery is connected to a thirty ohm resistor for twenty seconds. How much work does the battery do?"),
         ("plan", "Plan: find the power, then multiply by the time."),
         ("s1", "Power is V squared over R. Eighty one over thirty is two point seven watts."),
         ("s2", "Work is power times time. Two point seven times twenty.")],
  steps=[dict(at="s1", eq="P = 9² ÷ 30 = 2.7 W", hi=["Rw"]),
         dict(at="s2", eq="W = 2.7 W × 20 s")],
  answer="W = 54 J", answer_say="The battery does fifty four joules of work.",
  check="Or: I = 0.3 A, W = V·I·t = 9 × 0.3 × 20 ✓", check_say="Check: the current is point three amps. Nine times point three times twenty, fifty four again.")

# ============ 27. Tetrahedron potential energy (MV 2) ============
U27 = 6 * k * (2e-6)**2 / 0.10; close(U27, 2.158, .002)
prob(slug="charge-pyramid-energy", title="Energy Stored in a Pyramid of Charges", topic="Electric potential energy", src="Monta Vista Invitational, Q2",
  text=["Four +2.0 µC charges sit at the corners of a", "regular tetrahedron with 10 cm edges.", "Find the system's electric potential energy."],
  plan="count pairs → U = Σ kq²/r",
  diagram=None,
  lines=[("hook", "Four charges, each plus two micro coulombs, sit at the corners of a pyramid with all edges ten centimeters. How much electric potential energy does the system store?"),
         ("plan", "Plan: add k q one q two over r for every pair."),
         ("s1", "Four charges make six pairs. And every pair is ten centimeters apart."),
         ("s2", "One pair: k times two micro coulombs squared, over point one. About point three six joules."),
         ("s3", "Six pairs. Six times point three six.")],
  steps=[dict(at="s1", eq="pairs = 4·3/2 = 6, all r = 0.10 m"),
         dict(at="s2", eq="kq²/r = 8.99×10⁹ × (2×10⁻⁶)² ÷ 0.1 ≈ 0.36 J"),
         dict(at="s3", eq="U = 6 × 0.36")],
  answer="U ≈ 2.16 J", answer_say="About two point one six joules.",
  check="Positive U: you did work to push them together", check_say="Positive, because you had to push like charges together.")

# ============ 28. Sharing between spheres (MV 4) ============
close(16 * 9 / 12, 12)
prob(slug="sharing-charge-spheres", title="Two Spheres Share Their Charge", topic="Charge sharing", src="Monta Vista Invitational, Q4",
  text=["A 3 cm sphere holds 10 µC; a 9 cm sphere holds 6 µC.", "They are joined by a long thin wire.", "How much charge ends up on each?"],
  plan="same potential → Q ∝ r",
  diagram=None,
  lines=[("hook", "A three centimeter sphere holds ten micro coulombs. A nine centimeter sphere holds six. A long wire joins them. How much charge ends up on each?"),
         ("plan", "Plan: charge flows until both are at the same voltage. For spheres, that means charge proportional to radius."),
         ("s1", "Total charge is conserved. Ten plus six is sixteen micro coulombs."),
         ("s2", "The radii are three and nine, a one to three ratio. So split sixteen into four parts."),
         ("s3", "The small sphere gets one part, four. The big one gets three parts, twelve.")],
  steps=[dict(at="s1", eq="Q_total = 10 + 6 = 16 µC"),
         dict(at="s2", eq="kQ₁/r₁ = kQ₂/r₂  →  Q₁ : Q₂ = 3 : 9 = 1 : 3"),
         dict(at="s3", eq="Q₁ = 16 × ¼,  Q₂ = 16 × ¾")],
  answer="4 µC (small), 12 µC (big)", answer_say="Four micro coulombs on the small one, twelve on the big one.",
  check="Bigger sphere → holds more charge at the same voltage", check_say=None)

# ============ 29. Velocity selector (MV 16) ============
close(4e5 * 0.05, 2e4)
prob(slug="velocity-selector", title="Make an Electron Fly Straight", topic="Velocity selector", src="Monta Vista Invitational, Q16",
  text=["An electron moves east at 4.0 × 10⁵ m/s through", "a 0.05 T magnetic field pointing north.", "What electric field lets it go straight?"],
  plan="qvB = qE; right-hand rule, then flip for −e",
  diagram=None,
  lines=[("hook", "An electron moves east at four times ten to the fifth meters per second, through a point oh five tesla magnetic field pointing north. What electric field lets it fly straight?"),
         ("plan", "Plan: the electric force must cancel the magnetic force. Size, then direction."),
         ("s1", "Equal forces: q E equals q v B. So E equals v B. Four times ten to the fifth times point oh five."),
         ("s2", "Direction. Velocity east, crossed with field north, points up. But the electron is negative, so the magnetic force points down."),
         ("s3", "The electric force must point up. For a negative electron, that means the electric field points down.")],
  steps=[dict(at="s1", eq="E = vB = 4.0×10⁵ × 0.05 = 2.0 × 10⁴ N/C"),
         dict(at="s2", eq="v × B = east × north = up;  −e → F_B down"),
         dict(at="s3", eq="need F_E up  →  E points down")],
  answer="E = 2.0 × 10⁴ N/C, down", answer_say="Two times ten to the fourth newtons per coulomb, pointing down.",
  check="Only speed E/B goes straight: it 'selects' a velocity", check_say="Only electrons at exactly E over B go straight. That's why it's called a velocity selector.")

# ============ 30. Wheatstone bridge (MV 45) ============
close(330 * 400 / 220, 600)
prob(slug="wheatstone-bridge", title="Balance the Bridge, Find the Mystery Resistor", topic="Wheatstone bridge", src="Monta Vista Invitational, Q45",
  text=["Left arm: 220 Ω on top, adjustable R2 below.", "Right arm: 330 Ω on top, unknown Rx below.", "The meter between the middles reads 0 V when R2 = 400 Ω. Find Rx."],
  plan="balanced → ratios match",
  diagram={"w": 640, "h": 380, "parts": [W((60, 340), (60, 40), (580, 40)), W((60, 340), (580, 340)), BAT((60, 120), (60, 260), "9 V"),
           R("Ra", (200, 40), (200, 190), "220 Ω", (-44, 0)), R("R2", (200, 190), (200, 340), "R2", (-44, 0)),
           R("Rc", (480, 40), (480, 190), "330 Ω", (44, 0)), R("Rx", (480, 190), (480, 340), "Rx", (44, 0)),
           W((200, 190), (304, 190)), W((376, 190), (480, 190)), {"k": "meter", "at": [340, 190], "letter": "V", "id": "Vm", "label": "0 V"}]
           + DOT((200, 40), (480, 40), (200, 340), (480, 340), (200, 190), (480, 190))},
  lines=[("hook", "A Wheatstone bridge. The left arm has two hundred twenty ohms on top and an adjustable R two below. The right arm has three hundred thirty ohms on top and a mystery resistor below. The meter reads zero when R two is four hundred ohms. What is the mystery resistor?"),
         ("plan", "Plan: zero volts means the bridge is balanced. Then the two arms have the same ratio."),
         ("s1", "Both middle points sit at the same voltage. So top over bottom must match on each side."),
         ("s2", "Two hundred twenty over four hundred equals three hundred thirty over R x."),
         ("s3", "Cross multiply. R x equals three thirty times four hundred, over two twenty.")],
  steps=[dict(at="s1", eq="0 V → balanced", hi=["Vm"]),
         dict(at="s2", eq="220 / 400 = 330 / Rx", hi=["Ra", "R2", "Rc", "Rx"]),
         dict(at="s3", eq="Rx = 330 × 400 ÷ 220")],
  answer="Rx = 600 Ω", answer_say="Six hundred ohms.",
  check="The battery voltage doesn't matter when balanced!", check_say="Notice: the battery voltage never mattered!")

# ============ 31. RC detective (MV 46) ============
close(10 / math.e**2, 1.353, .002); close(3e-3 * 1000, 3)
prob(slug="rc-detective", title="Detective: What's in the Box?", topic="RC transients", src="Monta Vista Invitational, Q46",
  text=["A battery, a 1.0 kΩ resistor and a mystery part are in series.", "The resistor's voltage starts at 10 V and decays;", "at t = 6.0 s it reads 1.35 V. Identify the part, the battery and τ."],
  plan="decay → capacitor; 1.35 = 10/e² → 2τ = 6 s",
  diagram=series_loop("?", [R("Rk", (200, 40), (420, 40), "1.0 kΩ"), R("box", (580, 60), (580, 240), "?", (40, 0), kind="fuse")]),
  lines=[("hook", "A battery, a one kilo ohm resistor, and a mystery part are in series. The resistor's voltage starts at ten volts, then decays. After six seconds it reads one point three five volts. What's the part, the battery voltage, and the time constant?"),
         ("plan", "Plan: a decaying current means a capacitor is charging. Then compare to e."),
         ("s1", "Current that starts big and fades away is a capacitor filling up. At the start it acts like a wire, so the battery is ten volts."),
         ("s2", "Ten divided by one point three five is seven point four. And e squared is seven point four! So six seconds is two time constants."),
         ("s3", "Tau is three seconds. And tau equals R C, so C is three seconds over one thousand ohms.")],
  steps=[dict(at="s1", eq="decaying I → capacitor;  V_battery = 10 V", hi=["box"]),
         dict(at="s2", eq="10 ÷ 1.35 ≈ 7.39 = e²  →  t = 2τ"),
         dict(at="s3", eq="τ = 3.0 s;  C = τ/R = 3 ÷ 1000")],
  answer="Capacitor, 10 V, τ = 3 s (C = 3 mF)", answer_say="A capacitor. Ten volt battery. Time constant three seconds, so three milli farads.",
  check="After τ: 37%; after 2τ: 13.5%", check_say="Remember: after one tau, thirty seven percent is left. After two, thirteen and a half.")

# ============ 32. Parallel branches (Milpitas) ============
Req32 = par(2, 3); close(Req32, 1.2); close(6 / Req32, 5); close(9 / Req32, 7.5)
prob(slug="parallel-branches", title="Two Branches, Two Currents", topic="Parallel circuits", src="Milpitas Invitational, Part III",
  text=["A 6 V battery. R1 = 2 Ω directly across it,", "in parallel with R2 = 1 Ω + R3 = 2 Ω in series.", "Find R_eq, every branch current and the total current."],
  plan="each branch sees the full 6 V",
  diagram={"w": 640, "h": 320, "parts": [W((60, 280), (60, 40), (580, 40)), W((60, 280), (580, 280)), BAT((60, 100), (60, 220), "6 V"),
           R("R1", (300, 40), (300, 280), "R1 2 Ω", (44, 0)), R("R2", (580, 40), (580, 160), "R2 1 Ω", (-44, 0)), R("R3", (580, 160), (580, 280), "R3 2 Ω", (-44, 0))]
           + DOT((300, 40), (300, 280))},
  lines=[("hook", "A six volt battery has R one, two ohms, directly across it. In parallel is a branch with R two, one ohm, and R three, two ohms, in series. Find the total resistance and every current."),
         ("plan", "Plan: each parallel branch gets the full six volts."),
         ("s1", "Branch one: six volts over two ohms, three amps."),
         ("s2", "Branch two: one plus two is three ohms. Six over three, two amps through both R two and R three."),
         ("s3", "Total current: three plus two is five amps. So the total resistance is six over five, one point two ohms.")],
  steps=[dict(at="s1", eq="I₁ = 6 V ÷ 2 Ω = 3 A", hi=["R1"], notes=[[380, 120, "3 A"]]),
         dict(at="s2", eq="I₂₃ = 6 V ÷ (1 + 2) Ω = 2 A", hi=["R2", "R3"], notes=[[500, 100, "2 A"]]),
         dict(at="s3", eq="I = 3 + 2 = 5 A;  R_eq = 6 ÷ 5 = 1.2 Ω")],
  answer="1.2 Ω;  3 A + 2 A = 5 A", answer_say="One point two ohms. Three amps plus two amps, five amps total.",
  check="Check: 2 ∥ 3 = 6/5 = 1.2 Ω ✓", check_say="Check with product over sum: two times three over five, one point two. It matches!")

# ============ 33. Zero-field point (Milpitas VI Q7) ============
x = 0.6; close(9 / x**2, 4 / (1 - x)**2); close(k * (9e-6 / .6 + 4e-6 / .4), 2.2475e5, .002)
prob(slug="zero-field-point", title="Where Is the Field Zero?", topic="Field and potential", src="Milpitas Invitational, Part VI Q7",
  text=["+9.0 µC at x = 0 and +4.0 µC at x = 1.00 m.", "Where between them is the electric field zero?", "What is the potential there?"],
  plan="equal fields → square roots → V = Σ kq/r",
  diagram={"w": 760, "h": 240, "parts": axis(40, 740, 150, [(100, "0"), (460, "0.6"), (700, "1.00 m")]) +
           [Q(100, 150, "+", "+9 µC"), Q(700, 150, "+", "+4 µC"), {"k": "dot", "at": [460, 150]}]},
  lines=[("hook", "Plus nine micro coulombs sits at zero, and plus four micro coulombs at one meter. Where between them is the electric field zero? And what's the voltage there?"),
         ("plan", "Plan: set the two fields equal. Square roots make it easy."),
         ("s1", "k times nine over x squared equals k times four over one minus x squared."),
         ("s2", "Take square roots. Three over x equals two over one minus x. So three minus three x equals two x, and x is point six meters."),
         ("s3", "Voltage doesn't cancel, it adds. k times nine micro over point six, plus k times four micro over point four.")],
  steps=[dict(at="s1", eq="9/x² = 4/(1 − x)²"),
         dict(at="s2", eq="3/x = 2/(1 − x)  →  x = 0.6 m"),
         dict(at="s3", eq="V = k(9µ/0.6 + 4µ/0.4) = k × 25 × 10⁻⁶")],
  answer="x = 0.6 m,  V ≈ 2.2 × 10⁵ V", answer_say="Zero field at point six meters. But the voltage there is about two point two times ten to the fifth volts.",
  check="Zero field ≠ zero voltage!", check_say="Zero field does not mean zero voltage!")

# ============ 34. Three-charge energy (TAMU 38) ============
U34 = k * (1.602e-19)**2 * (1 / 1e-9 + 1 / 1e-9 + 1 / 2e-9); close(U34, 5.77e-19, .003)
prob(slug="three-protons-energy", title="Three Protons in a Row", topic="Potential energy of charges", src="Texas A&M Invitational, Q38",
  text=["Three protons sit in a line, 1.0 nm apart (ends 2.0 nm apart).", "Find the total electric potential energy.", "(e = 1.60 × 10⁻¹⁹ C)"],
  plan="three pairs → U = ke² Σ 1/r",
  diagram=None,
  lines=[("hook", "Three protons sit in a line, one nanometer apart, so the end ones are two nanometers apart. What's the total electric potential energy?"),
         ("plan", "Plan: add k e squared over r for every pair."),
         ("s1", "Three pairs: one nanometer, one nanometer, and two nanometers."),
         ("s2", "Add one over r. One plus one plus one half, times ten to the ninth. Two and a half times ten to the ninth."),
         ("s3", "k e squared is about two point three times ten to the minus twenty eight. Multiply.")],
  steps=[dict(at="s1", eq="pairs: 1.0 nm, 1.0 nm, 2.0 nm"),
         dict(at="s2", eq="Σ 1/r = (1 + 1 + 0.5) × 10⁹ = 2.5 × 10⁹ /m"),
         dict(at="s3", eq="U = ke² × Σ1/r = 2.31×10⁻²⁸ × 2.5×10⁹")],
  answer="U ≈ 5.8 × 10⁻¹⁹ J", answer_say="About five point eight times ten to the minus nineteen joules. That's three point six electron volts.",
  check="≈ 3.6 eV", check_say=None)

# ============ 35. Hall effect (TAMU 40) ============
close(2.0e-8 / 1.0e-4, 2e-4)
prob(slug="hall-effect-speed", title="Cancel the Hall Voltage by Moving", topic="Hall effect", src="Texas A&M Invitational, Q40",
  text=["A current-carrying plate sits in B = 1.0 × 10⁻⁴ T.", "Its Hall field is 2.0 × 10⁻⁸ N/C.", "How fast must the whole circuit move so the Hall voltage reads zero?"],
  plan="E = vB → v = E/B",
  diagram=None,
  lines=[("hook", "A current carrying plate sits in a magnetic field of one times ten to the minus four tesla. Its Hall field is two times ten to the minus eight newtons per coulomb. How fast must the whole circuit move so the Hall voltage reads zero?"),
         ("plan", "Plan: the Hall field balances a magnetic force, E equals v B. Moving the circuit can cancel that motion."),
         ("s1", "The charges drift with speed E over B. Moving the plate the opposite way at that speed makes them stand still in the field."),
         ("s2", "Two times ten to the minus eight, over one times ten to the minus four.")],
  steps=[dict(at="s1", eq="E_H = v_d · B  →  v = E/B"),
         dict(at="s2", eq="v = 2.0×10⁻⁸ ÷ 1.0×10⁻⁴")],
  answer="v = 2.0 × 10⁻⁴ m/s = 0.2 mm/s", answer_say="Two times ten to the minus four meters per second. Just point two millimeters per second!",
  check="Electrons drift really slowly in metals", check_say="Electrons in metals drift incredibly slowly.")

# ============ 36. Earth loop (TAMU 19) ============
prob(slug="earth-current-loop", title="A Current Loop Around the Equator", topic="Magnetic fields of loops", src="Texas A&M Invitational, Q19",
  text=["A huge wire loop runs around Earth's equator.", "Which way must the current flow to DOUBLE", "Earth's magnetic field at Earth's center?"],
  plan="Earth's dipole points south → right-hand rule",
  diagram=None,
  lines=[("hook", "Imagine a giant wire loop around Earth's equator. Which way should the current flow to double Earth's magnetic field at the center of the Earth?"),
         ("plan", "Plan: find which way Earth's field points at its center, then use the right hand rule for a loop."),
         ("s1", "A compass's north end points north, so Earth's geographic north is a magnetic south pole. Inside Earth, the field points from geographic north to south."),
         ("s2", "To add to it, the loop's field must point south too. Curl your right hand fingers with the current, thumb pointing south."),
         ("s3", "Looking down from the North Pole, that's clockwise. The current flows west.")],
  steps=[dict(at="s1", eq="Inside Earth: B points toward geographic south"),
         dict(at="s2", eq="loop's B must point south too"),
         dict(at="s3", eq="right hand: thumb south → clockwise from above N")],
  answer="Westward current", answer_say="The current flows west!",
  check="To cancel Earth's field instead: flow east", check_say="And to cancel the field, flow east instead.")

# ============ 37. Transformer step-up (TAMU 17, corrected) ============
close(240 * 10 / 6000, 0.4); close(6000 / 240, 25)
prob(slug="step-up-transformer", title="Step Up the Voltage, Step Down the Current", topic="Transformers", src="Texas A&M Invitational, Q17 (corrected)",
  text=["An ideal transformer steps 240 V at 10 A", "up to 6000 V.", "Find the turns ratio and the output current."],
  plan="V ratio = turns ratio; power in = power out",
  diagram={"w": 620, "h": 300, "parts": [{"k": "coil", "a": [230, 60], "b": [230, 240], "n": 5, "flip": True, "label": "N₁", "labelOff": [-60, 0]},
           {"k": "core", "a": [290, 40], "b": [290, 260]}, {"k": "core", "a": [330, 40], "b": [330, 260]},
           {"k": "coil", "a": [390, 60], "b": [390, 240], "n": 9, "label": "N₂", "labelOff": [60, 0]},
           LAB(230, 285, "240 V", 32, "#6b3fc4"), LAB(390, 285, "6000 V", 32, "#6b3fc4")]},
  lines=[("hook", "An ideal transformer takes two hundred forty volts at ten amps and steps it up to six thousand volts. What's the turns ratio, and the output current?"),
         ("plan", "Plan: voltage scales with turns. And an ideal transformer keeps power the same."),
         ("s1", "Six thousand over two forty is twenty five. So the secondary has twenty five times more turns."),
         ("s2", "Power in: two hundred forty volts times ten amps is two thousand four hundred watts."),
         ("s3", "The same power comes out. Two thousand four hundred over six thousand.")],
  steps=[dict(at="s1", eq="N₂/N₁ = 6000 ÷ 240 = 25"),
         dict(at="s2", eq="P = 240 V × 10 A = 2400 W"),
         dict(at="s3", eq="I₂ = 2400 W ÷ 6000 V")],
  answer="1 : 25,  I₂ = 0.4 A", answer_say="One to twenty five, and point four amps out.",
  check="Voltage ×25 → current ÷25: 10 ÷ 25 = 0.4 ✓", check_say="Voltage up twenty five times, current down twenty five times. Ten over twenty five is point four.")

# ============ 38. Build 100 ohms (NCSU lab) ============
close(par(300, 300, 300), 100)
prob(slug="build-100-ohms", title="Build Exactly 100 Ω Using Every Resistor", topic="Network design", src="NC State Invitational, lab task",
  text=["Using ALL of: two 100 Ω, two 200 Ω and one 300 Ω,", "build a network of exactly 100 Ω."],
  plan="make equal branches, then parallel them",
  diagram={"w": 640, "h": 340, "parts": [W((80, 40), (560, 40)), W((80, 300), (560, 300)),
           R("a1", (160, 40), (160, 170), "100", (40, 0)), R("a2", (160, 170), (160, 300), "200", (40, 0)),
           R("b1", (320, 40), (320, 170), "100", (40, 0)), R("b2", (320, 170), (320, 300), "200", (40, 0)),
           R("c", (480, 40), (480, 300), "300", (40, 0)), LAB(60, 40, "A", 34, "#6b3fc4", "right"), LAB(60, 300, "B", 34, "#6b3fc4", "right")]
           + DOT((160, 40), (320, 40), (160, 300), (320, 300))},
  lines=[("hook", "You must use all five: two one hundred ohm resistors, two two hundred ohm resistors, and one three hundred ohm resistor. Build exactly one hundred ohms."),
         ("plan", "Plan: three equal branches in parallel divide the resistance by three. So aim for three branches of three hundred ohms."),
         ("s1", "Branch one: one hundred plus two hundred is three hundred ohms."),
         ("s2", "Branch two: the other hundred plus the other two hundred. Three hundred again."),
         ("s3", "Branch three: the three hundred ohm resistor alone. Three equal branches in parallel: three hundred over three.")],
  steps=[dict(at="s1", eq="100 + 200 = 300 Ω", hi=["a1", "a2"]),
         dict(at="s2", eq="100 + 200 = 300 Ω", hi=["b1", "b2"]),
         dict(at="s3", eq="300 ∥ 300 ∥ 300 = 300 ÷ 3", hi=["c"])],
  answer="R = 100 Ω ✓", answer_say="Exactly one hundred ohms!",
  check="n equal branches in parallel → R ÷ n", check_say="Remember: n equal branches in parallel divide the resistance by n.")

# ============ 39. Power plant transformer (NCSU 10) ============
close(240 / 20, 12); close(100e6 / 240e3, 416.7, .002); close(100e6 / 20e3, 5000)
prob(slug="power-plant-transformer", title="From Power Plant to Power Line", topic="Transformers and transmission", src="NC State Invitational, Q10",
  text=["A 100 MW power plant generates at 20 kV.", "A transformer raises it to 240 kV for the line.", "Find the turns ratio and the current before and after."],
  plan="turns ratio = voltage ratio; I = P/V",
  diagram=None,
  lines=[("hook", "A one hundred megawatt power plant generates at twenty kilovolts. A transformer raises it to two hundred forty kilovolts for the power line. What's the turns ratio, and the current before and after?"),
         ("plan", "Plan: the turns ratio matches the voltage ratio. Current is power over voltage."),
         ("s1", "Two hundred forty over twenty is twelve. A one to twelve step up."),
         ("s2", "Before: one hundred million watts over twenty thousand volts. Five thousand amps."),
         ("s3", "After: one hundred million over two hundred forty thousand. About four hundred seventeen amps.")],
  steps=[dict(at="s1", eq="N₁ : N₂ = 20 : 240 = 1 : 12"),
         dict(at="s2", eq="I₁ = 100 MW ÷ 20 kV = 5000 A"),
         dict(at="s3", eq="I₂ = 100 MW ÷ 240 kV ≈ 417 A")],
  answer="1 : 12;  5000 A → 417 A", answer_say="One to twelve. Five thousand amps becomes about four hundred seventeen amps.",
  check="12× less current → 144× less I²R heat in the line", check_say="Twelve times less current means a hundred forty four times less heat lost in the wires!")

# ============ 40. Heater on half voltage (NCSU 11, corrected) ============
Rh40 = 120**2 / 1500; close(Rh40, 9.6); close(60**2 / Rh40, 375)
prob(slug="half-voltage-heater", title="Half the Voltage, How Much Power?", topic="Power scaling", src="NC State Invitational, Q11 (corrected)",
  text=["A heater is rated 1500 W at 120 V.", "It is plugged into 60 V instead.", "Assuming its resistance stays the same, what power does it use?"],
  plan="rated values → R → P = V²/R",
  diagram=None,
  lines=[("hook", "A heater is rated fifteen hundred watts at one hundred twenty volts. You plug it into sixty volts instead. If its resistance stays the same, what power does it use?"),
         ("plan", "Plan: the resistance is fixed. Find it from the rating, then use the new voltage."),
         ("s1", "R equals V squared over P. One hundred twenty squared is fourteen thousand four hundred, over fifteen hundred. Nine point six ohms."),
         ("s2", "New power: sixty squared over nine point six. Three thousand six hundred over nine point six.")],
  steps=[dict(at="s1", eq="R = 120² ÷ 1500 = 9.6 Ω"),
         dict(at="s2", eq="P = 60² ÷ 9.6")],
  answer="P = 375 W", answer_say="Three hundred seventy five watts. Not half, but one quarter!",
  check="Half the voltage → ¼ the power (P ∝ V²)", check_say="Half the voltage gives one quarter of the power, because power goes like V squared.")

# ============ 41. VCCS output (USC FRQ 33a) ============
close(3 * 2, 6); close(-6 * 10, -60)
prob(slug="current-source-node-voltage", title="A Current Source Pushing Uphill", topic="Dependent source", src="USC Invitational, FRQ 33(a)",
  text=["A voltage-controlled current source has k = 3 S.", "A 2 V battery sits across its control terminals.", "Its current flows from ground UP through a 10 Ω resistor into node A. Find V_A."],
  plan="I = k·V_control → V = IR, watch the direction",
  diagram={"w": 600, "h": 320, "parts": [R("R10", (300, 280), (300, 60), "10 Ω", (-50, 0)), {"k": "ground", "at": [300, 280]},
           {"k": "arrow", "a": [400, 230], "b": [400, 110], "label": "I", "lx": 30, "ly": 0, "color": "#e0762a"},
           LAB(300, 30, "A", 36, "#6b3fc4"), {"k": "dot", "at": [300, 60]}]},
  lines=[("hook", "A voltage controlled current source has a gain of three siemens. A two volt battery sits across its control terminals. Its current flows from ground, up through a ten ohm resistor, into node A. What's the voltage at A?"),
         ("plan", "Plan: find the current from the control voltage. Then use Ohm's law, and watch the direction."),
         ("s1", "The current is k times the control voltage. Three times two is six amps."),
         ("s2", "The resistor drops six amps times ten ohms, sixty volts."),
         ("s3", "Current flows from high voltage to low. It flows from ground toward A, so A is sixty volts below ground.")],
  steps=[dict(at="s1", eq="I = k·V = 3 S × 2 V = 6 A"),
         dict(at="s2", eq="V_R = 6 A × 10 Ω = 60 V", hi=["R10"]),
         dict(at="s3", eq="current flows ground → A, so A is lower")],
  answer="V_A = −60 V", answer_say="Minus sixty volts!",
  check="Current always flows from higher to lower voltage through a resistor", check_say=None)

# ============ 42. Charge, then share (MV 49) ============
Ceq = par(2, 4); Q42 = Ceq * 12; close(Q42, 16); close(Q42 / 2, 8); close(16 / 8, 2)
Ub = .5 * 4e-6 * 4**2; Ua = .5 * 8e-6 * 2**2; close(Ub - Ua, 16e-6)
prob(slug="charge-then-share", title="Charge Two Capacitors, Then Share", topic="Capacitors in series, charge sharing", src="Monta Vista Invitational, Q49",
  text=["A 12 V battery charges C1 = 2 µF and C2 = 4 µF in series.", "Then C2 alone is connected to an empty C3 = 4 µF.", "Find the charge and V1 first, then the shared voltage and the energy lost."],
  plan="series: same Q → then Q is conserved when shared",
  diagram=series_loop("12 V", [R("C1", (200, 40), (420, 40), "C1 2 µF", kind="C"), R("C2", (580, 60), (580, 240), "C2 4 µF", (-44, 0), kind="C")]),
  lines=[("hook", "A twelve volt battery charges a two micro farad and a four micro farad capacitor in series. Then the four micro farad one is removed and connected to an empty four micro farad capacitor. Find the charge, the voltage on the first capacitor, and what happens when they share."),
         ("plan", "Plan: in series, both get the same charge. When sharing, charge is conserved."),
         ("s1", "Series capacitance: two times four over six, four thirds of a micro farad. Times twelve volts is sixteen micro coulombs on each."),
         ("s2", "C one's voltage: sixteen over two, eight volts. C two gets the other four volts."),
         ("s3", "C two's sixteen micro coulombs spreads over eight micro farads. Sixteen over eight is two volts."),
         ("s4", "Energy before: half times four micro times four squared, thirty two micro joules. After: half times eight micro times two squared, sixteen.")],
  steps=[dict(at="s1", eq="C_s = (2 × 4) ÷ 6 = 4/3 µF;  Q = 4/3 × 12 = 16 µC", hi=["C1", "C2"]),
         dict(at="s2", eq="V₁ = 16 ÷ 2 = 8 V;  V₂ = 16 ÷ 4 = 4 V", hi=["C1"]),
         dict(at="s3", eq="share: V = 16 µC ÷ (4 + 4) µF = 2 V"),
         dict(at="s4", eq="U: 32 µJ → 16 µJ")],
  answer="16 µC, 8 V;  then 2 V, 16 µJ lost", answer_say="Sixteen micro coulombs and eight volts. Then two volts when shared, and sixteen micro joules lost.",
  check="Sharing between capacitors always loses energy as heat", check_say="Charge is conserved, but energy isn't. Half of it turned into heat in the wires!")

# ============ 43. Field from force (Milpitas VI Q4) ============
close(8e-6 / 2e-6, 4); close(5e-6 * 4, 20e-6)
prob(slug="field-from-force", title="Find the Field From the Force", topic="Electric field direction", src="Milpitas Invitational, Part VI Q4",
  text=["A −2.0 µC test charge feels 8.0 × 10⁻⁶ N in the +x direction.", "Find the electric field there.", "Then what force would a +5.0 µC charge feel at the same spot?"],
  plan="E = F/q, negative q flips direction",
  diagram=None,
  lines=[("hook", "A minus two micro coulomb charge feels a force of eight micro newtons pointing in the plus x direction. What's the electric field there? And what force would a plus five micro coulomb charge feel in the same spot?"),
         ("plan", "Plan: E equals F over q. A negative charge feels force opposite to the field."),
         ("s1", "The size is eight micro newtons over two micro coulombs. Four newtons per coulomb."),
         ("s2", "The charge is negative, so the field points opposite the force. Minus x."),
         ("s3", "Now plus five micro coulombs. Force is five times four, twenty micro newtons, along the field. Minus x.")],
  steps=[dict(at="s1", eq="|E| = 8.0 µN ÷ 2.0 µC = 4 N/C"),
         dict(at="s2", eq="q < 0  →  E opposite F  →  −x"),
         dict(at="s3", eq="F = 5.0 µC × 4 N/C = 20 µN  (−x)")],
  answer="E = 4 N/C (−x);  F = 20 µN (−x)", answer_say="Four newtons per coulomb in the minus x direction. And twenty micro newtons, also minus x.",
  check="The field belongs to the place, not the test charge", check_say="The field is a property of the place, not of the test charge.")

# ============ 44. Electrons in a wire (NCSU 24) ============
prob(slug="electron-right-hand-rule", title="Right-Hand Rule With Electrons", topic="Magnetic field of a wire", src="NC State Invitational, Q24",
  text=["Electrons flow UP a vertical wire.", "Looking down from above, does the magnetic field circle", "clockwise or counterclockwise? Where does a compass just east of the wire point?"],
  plan="electrons up = conventional current down → right hand",
  diagram=None,
  lines=[("hook", "Electrons flow up a vertical wire. Looking down from above, does the magnetic field circle clockwise or counterclockwise? And which way does a compass just east of the wire point?"),
         ("plan", "Plan: convert electrons to conventional current, then use the right hand rule."),
         ("s1", "Conventional current flows opposite to electrons. So the current flows down."),
         ("s2", "Point your right thumb down. Your fingers curl clockwise, seen from above."),
         ("s3", "Clockwise from above, the field just east of the wire points south. The compass needle points south.")],
  steps=[dict(at="s1", eq="electrons ↑  →  current I ↓"),
         dict(at="s2", eq="thumb ↓  →  fingers clockwise (from above)"),
         dict(at="s3", eq="east side of a clockwise circle → B points south")],
  answer="Clockwise; compass points south", answer_say="Clockwise from above, and the compass points south.",
  check="Electrons: use your LEFT hand, or flip the current first", check_say="Tip: for electrons, flip the direction first. Or use your left hand!")

assert len(P) == 44, len(P)
for p in P:  # the canvas font has no ∥ glyph
    for s in p["steps"]: s["eq"] = s["eq"].replace("∥", "||")
    p["answer"] = p["answer"].replace("∥", "||")
    p["text"] = [x.replace("∥", "||") for x in p["text"]]

# ---------- writers ----------
HTML = (ROOT / "heredity-two-thirds/animation.html").read_text()
head = HTML[:HTML.index('<script src="timeline.js"></script>')]
head = head.replace("The Two-Thirds Trap · animation", "{title} · Circuit Lab Challenge")

def write_video(n, p):
    d = ROOT / f"clc-{n:02d}-{p['slug']}"; d.mkdir(exist_ok=True)
    lines = [{"id": i, "text": s} for i, s in p["lines"]]
    lines.insert(len(lines), {"id": "pause", "text": PAUSE, "after": 4.0})
    lines.append({"id": "answer", "text": p["answer_say"], "after": 0.6})
    if p.get("check_say"): lines.append({"id": "check", "text": p["check_say"]})
    lines.append({"id": "cta", "text": CTA})
    (d / "script.json").write_text(json.dumps({"title": p["title"], "lead": 0.6, "gap": 0.5, "tail": 2.0, "lines": lines}, ensure_ascii=False, indent=1))
    pj = {k2: p[k2] for k2 in ("title", "text", "plan", "diagram", "steps", "answer")}
    pj["tag"] = f"CIRCUIT LAB  ·  CHALLENGE {n}"
    if p.get("check_say"): pj["check"] = p["check"]
    (d / "problem.js").write_text("window.PROBLEM = " + json.dumps(pj, ensure_ascii=False, indent=1) + ";\n")
    (d / "animation.html").write_text(head.replace("{title}", p["title"]) +
        '<script src="timeline.js"></script>\n<script src="problem.js"></script>\n<script src="../tools/short-kit.js"></script>\n'
        '<script src="../tools/circuit-challenge.js"></script>\n</body>\n</html>\n')
    steps_txt = "\n".join(f"{i + 1}. {s['eq']}" for i, s in enumerate(p["steps"]))
    desc = (f"Science Olympiad, Division B, Circuit Lab · Challenge {n}: {p['topic']}\n\n" + " ".join(p["text"]) +
            f"\n\nStep by step:\n{steps_txt}\n\nAnswer: {p['answer']}\n" + (f"{p['check']}\n" if p.get("check") else "") +
            "\n🎮 Practice free with interactive games (no sign-up):\nhttps://pinkdragon09.github.io/kids_learning_games/\n\n"
            "🔌 Logic Lab, the Circuit Lab digital logic tutorial:\nhttps://pinkdragon09.github.io/kids_learning_games/science-olympiad/circuit-lab/logic-lab.html\n\n"
            "Original practice problem, revised from a 2025–26 invitational question. Not affiliated with or endorsed by Science Olympiad, Inc.\n\n"
            "Narration is an AI voice clone of Helen's own voice.\n\n#CircuitLab #ScienceOlympiad #Physics #Shorts")
    title = f"{p['title']} ⚡ | Science Olympiad Div B Circuit Lab Challenge {n} #Shorts"
    if len(title) > 100: title = f"{p['title']} ⚡ | SciOly Div B Circuit Lab #{n} #Shorts"
    assert len(title) <= 100, title
    (d / "youtube.json").write_text(json.dumps({"title": title, "description": desc,
        "tags": ["Circuit Lab", "Science Olympiad", "Division B", p["topic"], "physics", "electricity", "practice problem"],
        "categoryId": "27", "containsSyntheticMedia": True}, ensure_ascii=False, indent=2) + "\n")
    return d

def problems_md():
    out = ["# Circuit Lab Challenge: 40 Hard Practice Problems (Division B)", "",
           "Each problem is revised from a 2025–26 invitational problem (new numbers or a new twist) and re-solved; every answer is checked numerically in `videos/tools/make_clc.py`.", ""]
    for n, p in enumerate(P, 1):
        out += [f"## {n}. {p['title']}", f"*{p['topic']}. Revised from: {p['src']}*", "", " ".join(p["text"]), ""]
    out += ["---", "", "# Answer Key with Solutions", ""]
    for n, p in enumerate(P, 1):
        out += [f"**{n}. {p['title']}**: **{p['answer']}**", ""] + [f"{i + 1}. {s['eq']}" for i, s in enumerate(p["steps"])]
        if p.get("check"): out += ["", f"*{p['check']}*"]
        out += [""]
    return "\n".join(out)

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--problems-md"); a = ap.parse_args()
    for n, p in enumerate(P, 1): print(write_video(n, p).name)
    if a.problems_md: pathlib.Path(a.problems_md).write_text(problems_md()); print("wrote", a.problems_md)
