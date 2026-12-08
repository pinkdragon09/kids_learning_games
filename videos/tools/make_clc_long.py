"""Generate the 12 landscape Circuit Lab Challenge explainers (videos/clcx-NN-slug/).

Each one expands a Circuit Lab Challenge Short (same problem number) into a 3-4 minute
lesson: the idea, a worked solution that redraws the circuit as it simplifies, why it works,
a common mistake, a new "your turn" variant, and a recap. Every number is checked below.
usage: make_clc_long.py
"""
import json, math, pathlib
from make_clc import close, par, k, R, BAT, DOT, Q, axis
import make_clc as _m

def W(*pts, **kw):  # wire, with optional w / color / dash / show
    d = _m.W(*pts); d.update(kw); return d
def LAB(x, y, s, size=30, color=None, align="center", **kw):
    d = _m.LAB(x, y, s, size, color, align); d.update(kw); return d

ROOT = pathlib.Path(__file__).resolve().parent.parent
PAUSE = "Pause the video now and try it yourself!"
CTA = "Want the one minute version? Watch the matching Circuit Lab Challenge Short, and practice with our free games. The links are in the description!"
LESSONS = []
def lesson(**d): LESSONS.append(d); return d
def loop(w, h, bat, parts, top=40, left=60):
    return {"w": w, "h": h, "parts": [W((left, h - 40), (left, top)), W((left, h - 40), (w - 60, h - 40)), BAT((left, 110), (left, h - 110), bat)] + parts}
def it(at, text, kind=None, **kw):
    d = {"at": at, "text": text}
    if kind: d["kind"] = kind
    d.update(kw); return d

# =====================================================================
# 24. Nested network
# =====================================================================
inner = par(12, 12); b3 = 6 + inner; mid = par(12, b3); Req = 2 + mid; I = 12 / Req
close(inner, 6); close(b3, 12); close(mid, 6); close(Req, 8); close(I, 1.5); close(I / 4 * 4, 1.5); close(12 * I * 7200, 129600)
# variant: 24 V
Iv = 24 / 8; close(Iv / 4 * 4, 3); close(24 * Iv, 72)
FULL = {"w": 860, "h": 380, "parts": [W((60, 340), (60, 40), (120, 40)), R("R1", (120, 40), (240, 40), "R1 2 Ω"), W((240, 40), (430, 40)),
        R("R2", (310, 40), (310, 340), "R2 12 Ω", (-40, 0)), R("R3", (430, 40), (580, 40), "R3 6 Ω"), W((580, 40), (790, 40)),
        R("R4", (630, 40), (630, 340), "R4 12 Ω", (-40, 0)), R("R5", (790, 40), (790, 140), "R5 4", (-36, 0)), R("R6", (790, 140), (790, 240), "R6 4", (-36, 0)),
        R("R7", (790, 240), (790, 340), "R7 4", (-36, 0)), W((790, 340), (60, 340)), BAT((60, 120), (60, 260), "12 V")] + DOT((310, 40), (310, 340), (630, 40), (630, 340))}
RED1 = {"w": 760, "h": 380, "parts": [W((60, 340), (60, 40), (120, 40)), R("R1", (120, 40), (240, 40), "R1 2 Ω"), W((240, 40), (430, 40)),
        R("R2", (310, 40), (310, 340), "R2 12 Ω", (-40, 0)), R("R3", (430, 40), (580, 40), "R3 6 Ω"), W((580, 40), (680, 40)),
        R("X", (680, 40), (680, 340), "6 Ω", (-40, 0)), W((680, 340), (60, 340)), BAT((60, 120), (60, 260), "12 V")] + DOT((310, 40), (310, 340))}
RED2 = {"w": 640, "h": 380, "parts": [W((60, 340), (60, 40), (120, 40)), R("R1", (120, 40), (240, 40), "R1 2 Ω"), W((240, 40), (560, 40)),
        R("R2", (360, 40), (360, 340), "R2 12 Ω", (-40, 0)), R("Y", (560, 40), (560, 340), "12 Ω", (-40, 0)), W((560, 340), (60, 340)), BAT((60, 120), (60, 260), "12 V")] + DOT((360, 40), (360, 340))}
RED3 = {"w": 560, "h": 380, "parts": [W((60, 340), (60, 40), (140, 40)), R("R1", (140, 40), (300, 40), "R1 2 Ω"), W((300, 40), (480, 40)),
        R("Z", (480, 40), (480, 340), "6 Ω", (-40, 0)), W((480, 340), (60, 340)), BAT((60, 120), (60, 260), "12 V")]}
lesson(n=24, slug="nested-network", title="Peel a Nested Network, Layer by Layer", topic="Nested series-parallel networks, power and energy",
  lines=[("hook", "This circuit looks scary. Resistors inside resistors inside resistors. But there's a simple way to peel it like an onion. Let's find the total resistance, the voltage across R six, and the energy it uses in two hours."),
         ("idea1", "First, the two rules. Resistors in series, one after another, simply add."),
         ("idea2", "Resistors in parallel, side by side, share the same voltage. Two equal resistors in parallel make half of one."),
         ("idea3", "The trick for nested circuits: always start from the part farthest from the battery, and work your way back."),
         ("q", "Here's our circuit. A twelve volt battery. R one is two ohms. Then R two, twelve ohms, sits across a branch with R three, six ohms, and R four, twelve ohms, which has three four ohm resistors across it."),
         ("plan", "The plan: shrink the network from the inside out, find the battery current, then split it back down to R six."),
         ("s1", "Start at the far right. R five, R six, and R seven are in series. Four plus four plus four is twelve ohms."),
         ("s2", "Now that twelve ohm group sits in parallel with R four, also twelve. Equal resistors in parallel make half. Six ohms."),
         ("s3", "Redraw. Now R three, six ohms, is in series with that six ohm block. Six plus six is twelve ohms."),
         ("s4", "Redraw again. R two, twelve ohms, is in parallel with this twelve ohm branch. Half again. Six ohms."),
         ("s5", "Finally, R one adds in series. Two plus six. The whole network is just eight ohms!"),
         ("s6", "Now go back out. The battery current is twelve volts over eight ohms. One and a half amps."),
         ("s7", "At the first split, two equal twelve ohm paths. Each gets half, point seven five amps."),
         ("s8", "At the next split, twelve ohms against twelve ohms again. Half again. Point three seven five amps flows through R five, six and seven."),
         ("s9", "R six drops point three seven five amps times four ohms. One and a half volts."),
         ("s10", "Energy. The battery delivers twelve volts times one and a half amps, eighteen watts. Two hours is seven thousand two hundred seconds. Eighteen times seven thousand two hundred is one hundred twenty nine thousand six hundred joules."),
         ("why1", "Why does this work? Every time we combine two resistors, the rest of the circuit can't tell the difference. Same voltage, same current."),
         ("why2", "So we can swap a whole block for one resistor, solve the easy circuit, then unpack it again."),
         ("m1", "A common mistake: energy is power times time. Not voltage times time. Volts times seconds is not joules!"),
         ("m2", "Another one: forgetting that R four and the three in series are side by side. Always check where each resistor connects."),
         ("try", "Your turn. Same circuit, but now a twenty four volt battery. What's the voltage across R six, and the total power?"),
         ("pause", PAUSE),
         ("ans1", "The resistance doesn't change, so double the voltage doubles every current. Three amps from the battery."),
         ("ans2", "R six gets three volts. And the power is twenty four times three, seventy two watts. Four times as much!"),
         ("recap", "To recap: peel from the inside out, solve the easy circuit, then unpack it to find each current."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="CHALLENGE 24", diagram=FULL, items=[it("hook", "Find R_eq, V across R6, and the energy in 2 hours", "bullet")]),
          dict(from_="idea1", section="THE IDEA", items=[it("idea1", "Series: R = R₁ + R₂ + …", "bullet"), it("idea2", "Parallel: same voltage; two equal R → R/2", "bullet"),
               it("idea3", "Nested circuits: start FARTHEST from the battery", "good")]),
          dict(from_="q", section="WORKED SOLUTION", head="The circuit", diagram=FULL, items=[it("q", "12 V, R1 = 2, R2 = 12, R3 = 6, R4 = 12, R5–R7 = 4 Ω", "note"),
               it("plan", "Plan: shrink inside → out, then split back down", "good"),
               it("s1", "R5 + R6 + R7 = 4 + 4 + 4 = 12 Ω", hi=["R5", "R6", "R7"]), it("s2", "R4 || 12 = 12 || 12 = 6 Ω", hi=["R4", "R5", "R6", "R7"])]),
          dict(from_="s3", section="WORKED SOLUTION", head="Redraw and keep shrinking", diagram=RED1, items=[it("s3", "R3 + 6 = 6 + 6 = 12 Ω", hi=["R3", "X"])]),
          dict(from_="s4", section="WORKED SOLUTION", head="Redraw again", diagram=RED2, items=[it("s4", "R2 || 12 = 12 || 12 = 6 Ω", hi=["R2", "Y"])]),
          dict(from_="s5", section="WORKED SOLUTION", head="One last series add", diagram=RED3, items=[it("s5", "R_eq = 2 + 6 = 8 Ω", hi=["R1", "Z"]),
               it("s6", "I = 12 V ÷ 8 Ω = 1.5 A", notes=[[220, 100, "1.5 A"]])]),
          dict(from_="s7", section="WORKED SOLUTION", head="Now split the current back down", diagram=FULL, items=[it("s7", "Split 1: 12 Ω vs 12 Ω → 0.75 A each", hi=["R2", "R3"], notes=[[370, 200, "0.75 A"], [505, 90, "0.75 A"]]),
               it("s8", "Split 2: 12 Ω vs 12 Ω → 0.375 A each", hi=["R4", "R5", "R6", "R7"], notes=[[700, 200, "0.375 A"]]),
               it("s9", "V₆ = 0.375 A × 4 Ω = 1.5 V", hi=["R6"]),
               it("s10", "E = 12 V × 1.5 A × 7200 s = 129 600 J ≈ 130 kJ")]),
          dict(from_="why1", section="WHY IT WORKS", items=[it("why1", "A combined block gives the SAME voltage and current to the rest of the circuit", "bullet"),
               it("why2", "So: swap blocks → solve the easy circuit → unpack", "good")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ E = V × t   ✓ E = P × t = V × I × t", "warn"), it("m2", "✗ Mixing up series and parallel: trace where each end connects", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, items=[it("try", "Same circuit, 24 V battery. V across R6? Total power?", "bullet"),
               it("ans1", "R_eq still 8 Ω → I = 24 ÷ 8 = 3 A"), it("ans2", "V₆ = 3 V,  P = 24 × 3 = 72 W", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Peel inside → out · solve the easy circuit · unpack to find each current", "good")]),
          dict(from_="cta", items=[])])

# =====================================================================
# 11. NOR latch
# =====================================================================
from make_clc import nor_latch
assert nor_latch([(0, 1), (0, 0), (1, 0), (0, 0), (0, 1), (0, 0)], 1) == [1, 1, 0, 0, 1, 1]
assert nor_latch([(1, 0), (0, 0), (0, 1), (0, 0), (1, 0)], 0) == [0, 0, 1, 1, 0]
NORT = {"w": 520, "h": 330, "parts": [{"k": "table", "at": [20, 10], "cw": 160, "ch": 62, "head": True, "size": 36,
        "rows": [["A", "B", "NOR"], [0, 0, 1], [0, 1, 0], [1, 0, 0], [1, 1, 0]]}]}
LATCH = {"w": 700, "h": 360, "parts": [{"k": "gate", "at": [360, 90], "type": "NOR", "id": "g1"}, {"k": "gate", "at": [360, 270], "type": "NOR", "id": "g2"},
         W((70, 70), (310, 70)), W((70, 290), (310, 290)), W((420, 90), (600, 90)), W((420, 270), (600, 270)),
         W((500, 90), (500, 145), (250, 215), (250, 250), (310, 250)), W((500, 270), (500, 215), (250, 145), (250, 110), (310, 110)),
         LAB(56, 70, "TOP", 28, None, "right"), LAB(56, 290, "BOTTOM", 28, None, "right"), LAB(640, 90, "Q", 38, "#6b3fc4"), LAB(640, 270, "Q̄", 38, "#6b3fc4"),
         LAB(560, 20, "feedback", 26, "#e0762a")] + DOT((500, 90), (500, 270))}
SEQ = {"w": 760, "h": 470, "parts": [{"k": "table", "at": [20, 10], "cw": 180, "ch": 64, "head": True, "size": 34,
       "rows": [["step", "TOP", "BOTTOM", "Q"], ["start", 0, 0, 1], ["1", 0, 1, 1], ["2", 0, 0, 1], ["3", 1, 0, 0], ["4", 0, 0, 0], ["5", 0, 1, 1], ["6", 0, 0, 1]]}]}
lesson(n=11, slug="nor-latch", title="Two NOR Gates That Remember: The SR Latch", topic="Logic: the SR latch (memory)",
  lines=[("hook", "Can two logic gates remember something? Wire two NOR gates into each other, and they can. This is how a computer stores a single bit!"),
         ("idea1", "First, the NOR gate. It means not OR. The output is one only when both inputs are zero."),
         ("idea2", "So here's the key fact. If any input is one, a NOR gate's output is forced to zero, no matter what."),
         ("idea3", "And when both inputs are zero, the output just depends on the other wire. That's where memory hides."),
         ("q", "Here's the latch. Each gate's output feeds back into the other gate. The output Q comes from the top gate. We start with both inputs at zero and Q equal to one."),
         ("plan", "The plan: at each step, find which gate is forced by a one. Then follow the feedback to the other gate."),
         ("s1", "Step one. Bottom goes to one. The bottom gate is forced to zero. Now the top gate sees zero and zero, so Q is one."),
         ("s2", "Now for step two. Bottom goes back to zero. Nothing is forced. The top gate still sees zero and zero, so Q stays one. It remembers!"),
         ("s3", "Step three. Top goes to one. Now the top gate is forced to zero. Q is zero. The bottom gate sees zero and zero, so Q bar becomes one."),
         ("s4", "Step four. Top goes back to zero. The top gate sees zero and Q bar, which is one. So Q stays zero. It remembers again."),
         ("s5", "Step five. Bottom goes to one. Q bar is forced to zero, and Q flips back to one."),
         ("s6", "Step six. Bottom back to zero. Q holds at one."),
         ("res", "So Q goes one, one, zero, zero, one, one."),
         ("why1", "Why does it remember? Look at steps two and four. Same inputs, zero and zero, but different outputs!"),
         ("why2", "The feedback loop keeps whatever value was last set. Bottom acts like set, which makes Q one. Top acts like reset, which makes Q zero."),
         ("m1", "A common mistake: treating it like a normal gate and reading only the current inputs. You must know the previous state."),
         ("m2", "And never set both inputs to one. Then both outputs are forced to zero, and Q and Q bar are no longer opposites."),
         ("try", "Your turn. Start with Q equal to zero. Then top goes to one, top back to zero, bottom to one, bottom back to zero, and top to one. What is Q after each step?"),
         ("pause", PAUSE),
         ("ans1", "Top to one forces Q to zero. Then it holds at zero."),
         ("ans2", "Bottom to one sets Q to one, and it holds at one. Then top to one resets it to zero."),
         ("ans3", "So the answer is zero, zero, one, one, zero."),
         ("recap", "To recap: a one into a NOR forces zero. Zero, zero means hold. And two cross coupled NOR gates make a one bit memory."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="CHALLENGE 11", diagram=LATCH, items=[it("hook", "Two NOR gates → a 1-bit memory", "bullet")]),
          dict(from_="idea1", section="THE IDEA", head="The NOR gate", diagram=NORT, items=[it("idea1", "NOR = NOT OR: output 1 only when both inputs are 0", hi=["row1"]),
               it("idea2", "Any input 1 → output forced to 0", "good", hi=["row2", "row3", "row4"]), it("idea3", "Both inputs 0 → output depends on the other wire", "bullet", hi=["row1"])]),
          dict(from_="q", section="WORKED SOLUTION", head="The latch", diagram=LATCH, items=[it("q", "Start: TOP = 0, BOTTOM = 0, Q = 1", "note"),
               it("plan", "Plan: find the gate forced by a 1, then follow the feedback", "good")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Step by step", diagram=SEQ, items=[
               it("s1", "BOTTOM = 1 → Q̄ = 0 → Q = 1", hi=["row2"]), it("s2", "BOTTOM = 0 → hold: Q = 1", hi=["row3"]),
               it("s3", "TOP = 1 → Q = 0, Q̄ = 1", hi=["row4"]), it("s4", "TOP = 0 → hold: Q = 0", hi=["row5"]),
               it("s5", "BOTTOM = 1 → Q = 1", hi=["row6"]), it("s6", "BOTTOM = 0 → hold: Q = 1", hi=["row7"]),
               it("res", "Q: 1, 1, 0, 0, 1, 1", "answer")]),
          dict(from_="why1", section="WHY IT WORKS", diagram=SEQ, items=[it("why1", "Steps 2 and 4: same inputs (0, 0), different Q → memory!", "good", hi=["row3", "row5"]),
               it("why2", "BOTTOM = SET (Q → 1),  TOP = RESET (Q → 0)", "bullet")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Reading only the current inputs: you need the previous state", "warn"),
               it("m2", "✗ Both inputs 1: Q = Q̄ = 0, not opposites (forbidden)", "warn")]),
          dict(from_="try", section="YOUR TURN", diagram=LATCH, pause=True, items=[it("try", "Start Q = 0. TOP→1, TOP→0, BOTTOM→1, BOTTOM→0, TOP→1", "bullet"),
               it("ans1", "TOP = 1 → Q = 0; TOP = 0 → hold 0"), it("ans2", "BOTTOM = 1 → Q = 1; hold 1; TOP = 1 → Q = 0"), it("ans3", "Q: 0, 0, 1, 1, 0", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "A 1 into a NOR forces 0 · (0, 0) holds · cross-coupled NORs = 1-bit memory", "good")]),
          dict(from_="cta", items=[])])

# =====================================================================
# 10. Infinite ladder
# =====================================================================
Rinf = math.sqrt(5) - 1; close(Rinf, 1.236); close(Rinf ** 2 + 2 * Rinf - 4 + 4, 4)
close(par(2, 2 + Rinf), Rinf); close(Rinf / 2, 1 / ((1 + math.sqrt(5)) / 2)); close(6 * Rinf / 2, 3.708)
ST = [2.0]
for _ in range(3): ST.append(par(2, 2 + ST[-1]))
LAD = {"w": 900, "h": 320, "parts": [W((80, 60), (760, 60)), W((80, 260), (760, 260)),
       R("a", (140, 60), (140, 260), "2", (32, 0)), R("s1", (200, 60), (320, 60), "2"), R("b", (360, 60), (360, 260), "2", (32, 0), show=0),
       R("s2", (420, 60), (540, 60), "2", show=1), R("c", (580, 60), (580, 260), "2", (32, 0), show=1), LAB(820, 160, "…", 70), LAB(56, 160, "R →", 30)]
       + DOT((140, 60), (140, 260), (360, 60), (360, 260), (580, 60), (580, 260))}
TRICK = {"w": 700, "h": 320, "parts": [W((80, 60), (560, 60)), W((80, 260), (560, 260)), R("a", (180, 60), (180, 260), "2 Ω", (40, 0)),
         R("s", (260, 60), (420, 60), "2 Ω"), {"k": "rect", "id": "box", "at": [480, 90], "w": 160, "h": 140, "fill": "#ece4fb", "text": "R", "size": 60},
         W((560, 60), (560, 90)), W((560, 230), (560, 260)), LAB(40, 160, "R →", 32)] + DOT((180, 60), (180, 260))}
lesson(n=10, slug="infinite-ladder", title="The Infinite Resistor Ladder (and the Golden Ratio)", topic="Infinite ladder networks",
  lines=[("hook", "What happens if a resistor ladder goes on forever? You might think the resistance becomes infinite. But it doesn't! It settles on a number, and the golden ratio hides inside."),
         ("idea1", "Each stage puts the old network in series with two ohms, then another two ohms across the whole thing."),
         ("idea2", "Adding a resistor in parallel always makes the total smaller. So each new stage pulls the resistance down."),
         ("s1", "Stage one is a single two ohm resistor. Two ohms."),
         ("s2", "Stage two: two plus two is four, in parallel with two. Eight over six, one point three three ohms."),
         ("s3", "Stage three: two plus one point three three, in parallel with two. One point two five ohms."),
         ("s4", "Stage four: one point two three eight ohms. The changes are getting tiny. It's settling down!"),
         ("t1", "Now the clever trick. If the ladder is infinite, adding one more stage at the front changes nothing. The rest of the ladder still looks the same."),
         ("t2", "So call the whole ladder R. One stage in front of it must still equal R. R equals two ohms in parallel with two plus R."),
         ("t3", "Write that out. R equals two times two plus R, over four plus R."),
         ("t4", "Multiply both sides by four plus R. R squared plus four R equals four plus two R."),
         ("t5", "Move everything to one side. R squared plus two R minus four equals zero."),
         ("t6", "The quadratic formula gives R equals minus one, plus or minus the square root of five."),
         ("t7", "Resistance can't be negative, so take the plus sign. R equals root five minus one. About one point two three six ohms."),
         ("why1", "Why the golden ratio? Divide by two. Root five minus one, over two, is point six one eight. That's one over the golden ratio!"),
         ("why2", "And notice our stages: two, one point three three, one point two five, one point two three eight. They close in on one point two three six."),
         ("m1", "A common mistake: thinking infinitely many resistors means infinite resistance. Parallel paths keep the total small."),
         ("m2", "Another one: keeping the negative root. Always check that your answer makes physical sense."),
         ("try", "Your turn. Build the same infinite ladder, but every resistor is six ohms. What does it approach?"),
         ("pause", PAUSE),
         ("ans1", "Every resistance triples, so the answer triples too. Three times root five minus one."),
         ("ans2", "That's about three point seven one ohms."),
         ("recap", "To recap: for an infinite pattern, adding one more piece changes nothing. Write that as an equation, and solve it."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="CHALLENGE 10", diagram=LAD, items=[it("hook", "Infinite ladder of 2 Ω resistors: what is R?", "bullet")]),
          dict(from_="idea1", section="THE IDEA", diagram=LAD, items=[it("idea1", "Each stage: series 2 Ω, then 2 Ω across", "bullet"), it("idea2", "A parallel resistor always LOWERS the total", "good")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Build it stage by stage", diagram=LAD, items=[it("s1", "R₁ = 2 Ω", hi=["a"]),
               it("s2", "R₂ = 2 || (2 + 2) = 8/6 ≈ 1.333 Ω", hi=["s1", "b"]), it("s3", "R₃ = 2 || (2 + 1.333) = 1.25 Ω", hi=["s2", "c"]),
               it("s4", "R₄ ≈ 1.238 Ω  … settling down", "good")]),
          dict(from_="t1", section="WORKED SOLUTION", head="The infinite trick", diagram=TRICK, items=[it("t1", "One more stage in front changes nothing", "bullet", hi=["box"]),
               it("t2", "R = 2 || (2 + R)", hi=["a", "s", "box"]), it("t3", "R = 2(2 + R) / (4 + R)"), it("t4", "R² + 4R = 4 + 2R"),
               it("t5", "R² + 2R − 4 = 0"), it("t6", "R = −1 ± √5"), it("t7", "R = √5 − 1 ≈ 1.236 Ω", "answer")]),
          dict(from_="why1", section="WHY IT WORKS", items=[it("why1", "R / 2 = (√5 − 1)/2 = 0.618 = 1/φ  (golden ratio φ = 1.618)", "good"),
               it("why2", "Stages: 2 → 1.333 → 1.25 → 1.238 → … → 1.236", "bullet")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Infinite resistors ≠ infinite resistance", "warn"), it("m2", "✗ Keeping the negative root (−1 − √5 < 0)", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, items=[it("try", "Same ladder, every resistor 6 Ω. What does R approach?", "bullet"),
               it("ans1", "All resistances × 3 → R × 3"), it("ans2", "R = 3(√5 − 1) ≈ 3.71 Ω", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Infinite pattern: one more piece changes nothing → write the equation → solve", "good")]),
          dict(from_="cta", items=[])])

# =====================================================================
# 20. Resistor pyramid
# =====================================================================
close(par(12, 24, 24), 6); close(24 / 6, 4); close(par(10, 20, 20), 5); close(30 / 20, 1.5); close(30 / 10 + 2 * 1.5, 6)
PYR = {"w": 640, "h": 600, "parts": [R("AC", (100, 280), (320, 60), "", None), R("BC", (540, 280), (320, 60), "", None), R("AD", (100, 280), (320, 500), "", None),
       R("BD", (540, 280), (320, 500), "", None), R("CD", (320, 60), (320, 500), "", (36, 0)), W((100, 280), (100, 570), (220, 570)), R("AB", (220, 570), (420, 570), "12 Ω", [0, 48]),
       W((420, 570), (540, 570), (540, 280)), LAB(62, 280, "A", 44, "#6b3fc4"), LAB(580, 280, "B", 44, "#6b3fc4"), LAB(320, 18, "C", 44, "#6b3fc4"), LAB(372, 486, "D", 44, "#6b3fc4"),
       LAB(560, 90, "12 Ω on every edge", 28)] + DOT((100, 280), (540, 280), (320, 60), (320, 500))}
FLAT = {"w": 760, "h": 420, "parts": [W((80, 60), (80, 360)), W((680, 60), (680, 360)), R("p1", (80, 60), (680, 60), "12 Ω  (A→B)"),
        R("p2a", (80, 210), (380, 210), "12"), R("p2b", (380, 210), (680, 210), "12"), R("p3a", (80, 360), (380, 360), "12"), R("p3b", (380, 360), (680, 360), "12"),
        LAB(380, 250, "C", 34, "#6b3fc4"), LAB(380, 400, "D", 34, "#6b3fc4"), LAB(40, 210, "A", 40, "#6b3fc4"), LAB(720, 210, "B", 40, "#6b3fc4")] + DOT((380, 210), (380, 360), (80, 210), (680, 210))}
lesson(n=20, slug="resistor-pyramid", title="A Pyramid of Resistors: Solve It With Symmetry", topic="Symmetry in resistor networks",
  lines=[("hook", "Six resistors on the edges of a pyramid. Every point connects to every other point. No series, no parallel anywhere! So how do we solve it? With symmetry."),
         ("idea1", "Here's the big idea. If two points look exactly the same from the battery's point of view, they must be at the same voltage."),
         ("idea2", "And a resistor between two points at the same voltage carries no current. You can delete it!"),
         ("q", "Our pyramid has four corners, A, B, C, and D, with a twelve ohm resistor on every edge. Twenty four volts goes across A and B. Find the resistance from A to B, and the current in edge B C."),
         ("plan", "The plan: spot the symmetry, delete the useless resistor, then the circuit becomes simple."),
         ("s1", "Look at C and D. Each one connects to A with twelve ohms, and to B with twelve ohms. They're mirror images!"),
         ("s2", "So C and D sit at the same voltage. Exactly halfway, twelve volts. Resistor C D has zero volts across it, so zero current. Delete it."),
         ("s3", "Now flatten it out. There are three paths from A to B. The direct one, twelve ohms. Through C, twelve plus twelve, twenty four ohms. And through D, also twenty four ohms."),
         ("s4", "Three paths in parallel. One over twelve, plus one over twenty four, plus one over twenty four. That's four over twenty four, one sixth. So R A B is six ohms."),
         ("s5", "Currents. Twenty four volts across the direct path gives two amps."),
         ("s6", "Through C: twenty four volts across twenty four ohms. One amp. That's the current in edge B C."),
         ("s7", "Check: two plus one plus one is four amps. And twenty four volts over six ohms is four amps. It matches!"),
         ("why1", "Why can we delete C D? Current only flows when there's a voltage difference. Same voltage at both ends means nothing flows, so removing it changes nothing."),
         ("why2", "Symmetry turned an impossible looking network into three simple parallel paths."),
         ("m1", "A common mistake: trying to find series or parallel pairs in the original shape. There aren't any! Look for symmetry first."),
         ("m2", "Another one: forgetting that the direct path from A to B is also a path."),
         ("try", "Your turn. The same pyramid with ten ohm resistors, and thirty volts across A and B. Find R A B, and the current in edge A C."),
         ("pause", PAUSE),
         ("ans1", "The paths are ten, twenty, and twenty ohms. In parallel, that's five ohms."),
         ("ans2", "The edge from A to C is on a twenty ohm path. Thirty over twenty is one and a half amps."),
         ("recap", "To recap: look for points that are mirror images. Same voltage means no current, so delete that resistor and simplify."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="CHALLENGE 20", diagram=PYR, items=[it("hook", "No series, no parallel… use SYMMETRY", "bullet")]),
          dict(from_="idea1", section="THE IDEA", items=[it("idea1", "Mirror-image points → same voltage", "bullet"), it("idea2", "Same voltage at both ends → no current → delete the resistor", "good")]),
          dict(from_="q", section="WORKED SOLUTION", head="Find R_AB and I_BC (24 V across A–B)", diagram=PYR, items=[it("plan", "Plan: spot symmetry → delete → simplify", "good"),
               it("s1", "C and D are mirror images (12 Ω to A, 12 Ω to B)", hi=["AC", "BC", "AD", "BD"]),
               it("s2", "V_C = V_D = 12 V → I_CD = 0, delete CD", hi=["CD"])]),
          dict(from_="s3", section="WORKED SOLUTION", head="Flatten it: three paths", diagram=FLAT, items=[it("s3", "Paths: 12 Ω, 24 Ω (via C), 24 Ω (via D)", hi=["p1"]),
               it("s4", "1/R = 1/12 + 1/24 + 1/24 = 1/6 → R_AB = 6 Ω"), it("s5", "Direct: 24 V ÷ 12 Ω = 2 A", hi=["p1"], notes=[[380, 110, "2 A"]]),
               it("s6", "Via C: 24 V ÷ 24 Ω = 1 A = I_BC", hi=["p2a", "p2b"], notes=[[230, 260, "1 A"]]), it("s7", "Check: 2 + 1 + 1 = 4 A = 24 ÷ 6 ✓", "good")]),
          dict(from_="why1", section="WHY IT WORKS", items=[it("why1", "Current needs a voltage DIFFERENCE: 0 V across CD → 0 A", "bullet"), it("why2", "Symmetry → three simple parallel paths", "good")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Hunting for series/parallel pairs in the pyramid: there are none", "warn"), it("m2", "✗ Forgetting the direct A–B path", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, items=[it("try", "10 Ω edges, 30 V across A–B. R_AB? I_AC?", "bullet"),
               it("ans1", "10 || 20 || 20 = 5 Ω"), it("ans2", "R_AB = 5 Ω,  I_AC = 30 ÷ 20 = 1.5 A", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Mirror-image points · same voltage · no current · delete and simplify", "good")]),
          dict(from_="cta", items=[])])

# =====================================================================
# 23. Every current, every voltage
# =====================================================================
close(4 + par(6, 12), 8); close(12 / 8 * 6 / 18, .5); close(12 - 1.5 * 4, 6); close(.5 * 6, 3); close(12 - 6 - 3 - 3, 0); close(1.0 + .5, 1.5)
close(2 + par(6, 12), 6); close(18 / 6, 3); close(18 - 3 * 2, 12); close(12 / 12, 1); close(1 * 6, 6)
SP = {"w": 760, "h": 380, "parts": [W((60, 340), (60, 40), (140, 40)), R("R1", (140, 40), (300, 40), "R1 4 Ω"), W((300, 40), (660, 40)),
      R("R2", (440, 40), (440, 340), "R2 6 Ω", (-46, 0)), R("R3", (660, 40), (660, 190), "R3 6 Ω", (-46, 0)), R("R4", (660, 190), (660, 340), "R4 6 Ω", (-46, 0)),
      W((660, 340), (60, 340)), BAT((60, 110), (60, 270), "12 V"), LAB(370, 12, "point 1", 28, "#6b3fc4"), LAB(720, 190, "point 2", 28, "#6b3fc4", "left"),
      {"k": "dot", "at": [370, 40], "color": "#6b3fc4"}, {"k": "dot", "at": [660, 190], "color": "#6b3fc4"}] + DOT((440, 40), (440, 340))}
lesson(n=23, slug="every-current-every-voltage", title="Every Current, Every Voltage: A Full Circuit Analysis", topic="Series-parallel analysis with node voltages",
  lines=[("hook", "Competition problems love asking for everything at once. Total resistance, every current, every voltage. Here's a calm, step by step method that never gets lost."),
         ("idea1", "Three tools are all you need. Ohm's law, V equals I R. Series resistors add. And parallel branches share the same voltage."),
         ("idea2", "Plus a fourth tool for checking. Kirchhoff's laws. Current in equals current out, and voltages around a loop add to zero."),
         ("q", "Here's the circuit. A twelve volt battery, R one, four ohms. Then R two, six ohms, in parallel with R three plus R four, six ohms each. Find the total resistance, every current, and the voltage at points one and two."),
         ("plan", "The plan: combine to find the total current. Then walk around the circuit, finding each voltage."),
         ("s1", "R three plus R four is twelve ohms. Twelve in parallel with R two's six. Product over sum, seventy two over eighteen, four ohms."),
         ("s2", "Add R one in series. Four plus four is eight ohms total."),
         ("s3", "Total current: twelve volts over eight ohms. One and a half amps, through the battery and R one."),
         ("s4", "R one drops one and a half times four, six volts. So point one sits at twelve minus six, six volts."),
         ("s5", "Both parallel branches get those six volts. R two: six volts over six ohms, one amp."),
         ("s6", "The other branch: six volts over twelve ohms, half an amp through R three and R four."),
         ("s7", "R four drops half an amp times six ohms, three volts. So point two is at three volts."),
         ("c1", "Now check with Kirchhoff. At point one, one and a half amps come in, and one plus a half go out. Balanced!"),
         ("c2", "Around the outer loop: plus twelve, minus six, minus three, minus three. Zero! Every number checks out."),
         ("why1", "Why work with voltages? Once you know the voltage at each point, every current is just Ohm's law on one resistor."),
         ("m1", "A common mistake: using the battery voltage across a parallel branch. The branch only gets what's left after R one."),
         ("m2", "Another one: splitting current equally between unequal branches. More current takes the easier path."),
         ("try", "Your turn. Same circuit, but R one is two ohms and the battery is eighteen volts. Find the total current, the current through R three, and the voltage at point one."),
         ("pause", PAUSE),
         ("ans1", "Total resistance is two plus four, six ohms. Eighteen over six is three amps."),
         ("ans2", "R one drops six volts, so point one is at twelve volts. And R three gets twelve over twelve, one amp."),
         ("recap", "To recap: combine to find the total current, find the voltage at each point, use Ohm's law on each resistor, and check with Kirchhoff."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="CHALLENGE 23", diagram=SP, items=[it("hook", "Find EVERYTHING: R_eq, every current, every voltage", "bullet")]),
          dict(from_="idea1", section="THE IDEA", items=[it("idea1", "Tools: V = IR · series adds · parallel shares voltage", "bullet"), it("idea2", "Check: KCL (in = out) · KVL (loop sums to 0)", "good")]),
          dict(from_="q", section="WORKED SOLUTION", diagram=SP, items=[it("plan", "Plan: total current → voltage at each point", "good"),
               it("s1", "R3 + R4 = 12 Ω;  6 || 12 = 72/18 = 4 Ω", hi=["R2", "R3", "R4"]), it("s2", "R_eq = 4 + 4 = 8 Ω"),
               it("s3", "I = 12 ÷ 8 = 1.5 A", hi=["R1"], notes=[[220, 100, "1.5 A"]]), it("s4", "V_R1 = 1.5 × 4 = 6 V → point 1 = 6 V", hi=["R1"]),
               it("s5", "I₂ = 6 V ÷ 6 Ω = 1 A", hi=["R2"], notes=[[520, 190, "1 A"]]), it("s6", "I₃ = I₄ = 6 V ÷ 12 Ω = 0.5 A", hi=["R3", "R4"], notes=[[580, 110, "0.5 A"]]),
               it("s7", "V_R4 = 0.5 × 6 = 3 V → point 2 = 3 V", hi=["R4"])]),
          dict(from_="c1", section="CHECK WITH KIRCHHOFF", diagram=SP, items=[it("c1", "KCL at point 1: 1.5 A in = 1 A + 0.5 A out ✓", "good"),
               it("c2", "KVL: +12 − 6 − 3 − 3 = 0 ✓", "good")]),
          dict(from_="why1", section="WHY IT WORKS", items=[it("why1", "Know each point's voltage → each current is Ohm's law on ONE resistor", "good")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Putting the full 12 V across the parallel part (it only gets 6 V)", "warn"), it("m2", "✗ Splitting current equally between unequal branches", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, items=[it("try", "R1 = 2 Ω, battery 18 V. Total I? I through R3? Point 1?", "bullet"),
               it("ans1", "R_eq = 2 + 4 = 6 Ω → I = 3 A"), it("ans2", "Point 1 = 18 − 6 = 12 V,  I₃ = 12 ÷ 12 = 1 A", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Total current → point voltages → Ohm's law per resistor → check with Kirchhoff", "good")]),
          dict(from_="cta", items=[])])

# =====================================================================
# 42. Charge, then share
# =====================================================================
Cs = par(2, 4); Qc = Cs * 12; close(Qc, 16); close(Qc / 2, 8); close(Qc / 4, 4); close(.5 * Qc * 12, 96); close(Qc * 12, 192)
close(16 / 8, 2); close(.5 * 4 * 16 - .5 * 8 * 4, 16)
Cv = par(3, 6); Qv = Cv * 12; close(Qv, 24); close(24 / 8, 3); close(.5 * 6 * 16 - .5 * 8 * 9, 12)
CAPS = {"w": 700, "h": 360, "parts": [W((60, 320), (60, 40), (200, 40)), R("C1", (200, 40), (400, 40), "C1 2 µF", kind="C"), W((400, 40), (580, 40), (580, 100)),
        R("C2", (580, 100), (580, 260), "C2 4 µF", (-50, 0), kind="C"), W((580, 260), (580, 320), (60, 320)), BAT((60, 110), (60, 250), "12 V")]}
SHARE = {"w": 700, "h": 360, "parts": [W((160, 60), (540, 60)), W((160, 300), (540, 300)), R("C2", (160, 60), (160, 300), "C2 4 µF", (-50, 0), kind="C"),
         R("C3", (540, 60), (540, 300), "C3 4 µF", (50, 0), kind="C"), {"k": "arrow", "a": [260, 120], "b": [440, 120], "color": "#e0762a", "label": "charge flows", "show": 0}]}
lesson(n=42, slug="charge-then-share", title="Charge Two Capacitors, Then Share: Where Does the Energy Go?", topic="Capacitors in series, charge sharing and energy",
  lines=[("hook", "Charge up two capacitors, then let one share its charge with an empty one. The charge is all still there. But some energy vanishes! Where does it go?"),
         ("idea1", "First, capacitors in series. The same charge sits on each one, because the plates in the middle are isolated. Whatever leaves one plate must land on the next."),
         ("idea2", "So series capacitors share charge, and split the voltage. The smaller capacitor gets the bigger voltage."),
         ("idea3", "And the energy stored in a capacitor is one half C V squared."),
         ("q", "Our problem. A twelve volt battery charges a two micro farad and a four micro farad capacitor in series. Then the four micro farad one is removed and connected to an empty four micro farad capacitor."),
         ("plan", "The plan: find the series charge and voltages. Then use charge conservation for the sharing."),
         ("s1", "Series capacitance is product over sum. Two times four is eight, over six. Four thirds of a micro farad."),
         ("s2", "The charge: four thirds times twelve volts. Sixteen micro coulombs on each capacitor."),
         ("s3", "Voltages. C one gets sixteen over two, eight volts. C two gets sixteen over four, four volts. Eight plus four is twelve. Good."),
         ("s4", "Now the sharing. C two's sixteen micro coulombs spread over both capacitors, eight micro farads in total."),
         ("s5", "Sixteen over eight is two volts across each one."),
         ("s6", "Energy before: one half times four micro farads times four volts squared. Thirty two micro joules."),
         ("s7", "Energy after: one half times eight micro farads times two volts squared. Only sixteen micro joules!"),
         ("why1", "So where did sixteen micro joules go? When the capacitors connect, a burst of current rushes through the wires."),
         ("why2", "The wires' resistance turns that energy into heat, and a tiny bit into radio waves. Charge is conserved. Energy in the capacitors is not."),
         ("why3", "Here's the surprise. Even with nearly zero resistance, exactly half the energy is lost when one capacitor shares with an equal empty one."),
         ("m1", "A common mistake: assuming energy is conserved when capacitors share. Use charge conservation instead."),
         ("m2", "Another one: giving series capacitors equal voltages. They have equal charges, not equal voltages."),
         ("try", "Your turn. Twelve volts charges three micro farads and six micro farads in series. Then the six micro farad one shares with an empty two micro farad capacitor. Find the shared voltage and the energy lost."),
         ("pause", PAUSE),
         ("ans1", "Series capacitance is two micro farads, so the charge is twenty four micro coulombs. The six micro farad one has four volts."),
         ("ans2", "Twenty four micro coulombs spread over eight micro farads gives three volts. The energy drops from forty eight to thirty six micro joules. So twelve micro joules are lost."),
         ("recap", "To recap: series capacitors have equal charge. When capacitors share, charge is conserved, but energy is lost as heat."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="CHALLENGE 42", diagram=CAPS, items=[it("hook", "Charge is conserved… but energy disappears. Where?", "bullet")]),
          dict(from_="idea1", section="THE IDEA", diagram=CAPS, items=[it("idea1", "Series: same charge Q on every capacitor", "bullet", hi=["C1", "C2"]),
               it("idea2", "Voltage splits: smaller C → bigger V", "bullet"), it("idea3", "Energy U = ½ C V²", "good")]),
          dict(from_="q", section="WORKED SOLUTION", head="Part 1: charging", diagram=CAPS, items=[it("plan", "Plan: series Q and V → charge conservation", "good"),
               it("s1", "C_s = (2 × 4) ÷ (2 + 4) = 4/3 µF"), it("s2", "Q = 4/3 µF × 12 V = 16 µC", hi=["C1", "C2"]),
               it("s3", "V₁ = 16 ÷ 2 = 8 V,  V₂ = 16 ÷ 4 = 4 V  (8 + 4 = 12 ✓)", hi=["C1"])]),
          dict(from_="s4", section="WORKED SOLUTION", head="Part 2: sharing", diagram=SHARE, items=[it("s4", "Q stays 16 µC, spread over 4 + 4 = 8 µF", hi=["C2", "C3"]),
               it("s5", "V = 16 µC ÷ 8 µF = 2 V"), it("s6", "U before = ½ × 4 µF × 4² = 32 µJ"), it("s7", "U after = ½ × 8 µF × 2² = 16 µJ  → 16 µJ lost!", "answer")]),
          dict(from_="why1", section="WHY IT WORKS", items=[it("why1", "Connecting them → a burst of current through the wires", "bullet"),
               it("why2", "Wire resistance → heat (+ a little radio wave). Charge conserved, energy not.", "bullet"),
               it("why3", "Equal empty capacitor → exactly HALF the energy lost, whatever R is", "good")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Conserving energy when capacitors share → use charge", "warn"), it("m2", "✗ Equal voltages in series → equal CHARGES", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, items=[it("try", "12 V charges 3 µF + 6 µF in series; the 6 µF then shares with an empty 2 µF", "bullet"),
               it("ans1", "C_s = 2 µF → Q = 24 µC; the 6 µF has 4 V"), it("ans2", "V = 24 ÷ 8 = 3 V;  48 µJ → 36 µJ, 12 µJ lost", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Series: equal Q · sharing: Q conserved, energy lost as heat", "good")]),
          dict(from_="cta", items=[])])

# =====================================================================
# 13. Ring of charge
# =====================================================================
E13 = k * 40e-6 * .04 / .05**3; close(E13, 1.151e8, .002); close(-500e-9 * E13 / .5, -115.1, .003)
Ev = k * 30e-6 * .03 / .05**3; close(Ev, 6.473e7, .002); close(200e-9 * Ev, 12.95, .003); close(200e-9 * Ev / .1, 129.5, .003)
RING = {"w": 820, "h": 440, "parts": [{"k": "ellipse", "at": [200, 220], "rx": 46, "ry": 170, "stroke": "#b3402e", "lw": 12},
        {"k": "arrow", "a": [40, 220], "b": [790, 220], "color": "#9a94ab"}, LAB(200, 420, "ring, R = 3 cm, +40 µC", 28, "#b3402e"),
        Q(600, 220, "-", "−500 nC", "q"), W((200, 220), (200, 50), w=3, color="#9a94ab", dash=[10, 10]), LAB(220, 130, "R", 30, None, "left"), LAB(400, 260, "z = 4 cm", 28),
        W((200, 50), (600, 220), w=3, color="#6b3fc4", dash=[12, 10], show=1), LAB(420, 110, "5 cm", 30, "#6b3fc4", show=1),
        {"k": "arrow", "a": [600, 220], "b": [720, 170], "color": "#e0762a", "show": 0, "w": 4}, {"k": "arrow", "a": [600, 220], "b": [720, 270], "color": "#e0762a", "show": 0, "w": 4}]}
lesson(n=13, slug="ring-of-charge", title="The Electric Field of a Ring of Charge", topic="Field of a charged ring",
  lines=[("hook", "A ring of positive charge, and a negative charge sitting on its axis. Let go, and what happens? Let's find the force, using one beautiful symmetry trick."),
         ("idea1", "Every little piece of the ring pulls on the charge. Each pull points along a different slanted line."),
         ("idea2", "But for every piece on top, there's a matching piece on the bottom. Their sideways pulls cancel! Only the part along the axis survives."),
         ("idea3", "That gives the ring formula. E equals k Q z, over z squared plus R squared, to the three halves power."),
         ("idea4", "Sanity checks. At the center, z is zero, so the field is zero. And far away, it becomes k Q over z squared, just like a point charge."),
         ("q", "Our ring has radius three centimeters and charge plus forty micro coulombs. A minus five hundred nano coulomb charge, mass half a kilogram, sits four centimeters away on the axis."),
         ("plan", "The plan: find the field with the ring formula, then F equals q E, then a equals F over m."),
         ("s1", "First, z squared plus R squared. Four squared plus three squared is twenty five. The square root is five centimeters. A three four five triangle!"),
         ("s2", "So the bottom is point oh five meters, cubed. That's one point two five times ten to the minus four."),
         ("s3", "The top: k times forty micro coulombs times point oh four meters. About fourteen thousand four hundred."),
         ("s4", "Divide. E is about one point one five times ten to the eight newtons per coulomb, pointing away from the ring."),
         ("s5", "Force: q E. Minus five hundred nano coulombs times that field is about minus fifty seven and a half newtons. Negative means toward the ring."),
         ("s6", "Acceleration: minus fifty seven and a half over half a kilogram. About minus one hundred fifteen meters per second squared."),
         ("why1", "Why toward the ring? The ring is positive and our charge is negative, so it's attracted."),
         ("why2", "It will speed up through the center, slow down on the other side, and swing back. It oscillates, like a pendulum!"),
         ("m1", "A common mistake: using k Q over z squared. That only works far away. Up close, use the full ring formula."),
         ("m2", "Another one: forgetting the sign. A negative charge feels a force opposite to the field."),
         ("try", "Your turn. A ring of radius four centimeters carries plus thirty micro coulombs. A plus two hundred nano coulomb charge with mass point one kilograms sits three centimeters out on the axis. Find its acceleration."),
         ("pause", PAUSE),
         ("ans1", "Another three four five triangle! E equals k, times thirty micro coulombs, times point oh three, over point oh five cubed. About six point five times ten to the seven."),
         ("ans2", "The force is about thirteen newtons, away from the ring. Divide by point one kilograms. About one hundred thirty meters per second squared, pushed away."),
         ("recap", "To recap: symmetry cancels the sideways pulls. Use the ring formula, then F equals q E, and watch the sign."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="CHALLENGE 13", diagram=RING, items=[it("hook", "Ring of +charge, a −charge on the axis: find its acceleration", "bullet")]),
          dict(from_="idea1", section="THE IDEA", diagram=RING, items=[it("idea1", "Each piece pulls along a slanted line", "bullet"), it("idea2", "Top and bottom pieces: sideways pulls CANCEL", "good"),
               it("idea3", "E = kQz / (z² + R²)^(3/2)"), it("idea4", "z = 0 → E = 0;  z ≫ R → kQ/z² ✓", "bullet")]),
          dict(from_="q", section="WORKED SOLUTION", diagram=RING, items=[it("plan", "Plan: ring formula → F = qE → a = F/m", "good"),
               it("s1", "√(z² + R²) = √(4² + 3²) = 5 cm"), it("s2", "(0.05 m)³ = 1.25 × 10⁻⁴ m³"), it("s3", "kQz = 8.99×10⁹ × 40×10⁻⁶ × 0.04 ≈ 14 400"),
               it("s4", "E ≈ 1.15 × 10⁸ N/C (away from ring)"), it("s5", "F = qE ≈ −57.5 N (toward ring)", hi=["q"]), it("s6", "a = −57.5 ÷ 0.5 ≈ −115 m/s²", "answer")]),
          dict(from_="why1", section="WHY IT WORKS", items=[it("why1", "+ring, −charge → attraction toward the ring", "bullet"), it("why2", "It passes through the center and swings back: it oscillates", "good")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Using kQ/z² up close (only valid when z ≫ R)", "warn"), it("m2", "✗ Ignoring the sign: −q feels force opposite to E", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, items=[it("try", "Ring R = 4 cm, +30 µC; +200 nC, 0.1 kg at z = 3 cm. Acceleration?", "bullet"),
               it("ans1", "E = k·30µC·0.03 / 0.05³ ≈ 6.5 × 10⁷ N/C"), it("ans2", "F ≈ 13 N → a ≈ 130 m/s², away from ring", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Symmetry cancels sideways pulls · ring formula · F = qE · watch the sign", "good")]),
          dict(from_="cta", items=[])])

# =====================================================================
# 17. Heater + expansion
# =====================================================================
dT = .009 / (3 * 12e-6); close(dT, 250); Qh = 78.5 * .47 * 250; close(Qh, 9223.75); close(.75 * 400 / 4, 75); close(Qh / 75, 123, .003)
dTv = .0036 / (3 * 12e-6); close(dTv, 100); Qv2 = 157 * .47 * 100; close(Qv2, 7379); close(.8 * 144 / 2, 57.6); close(Qv2 / 57.6, 128.1, .003)
lesson(n=17, slug="heater-expansion", title="Heat Steel Until It Grows: Chaining Three Formulas", topic="Joule heating, specific heat and thermal expansion",
  lines=[("hook", "How long would a small heater take to make a steel cube grow by almost one percent? This problem chains three formulas together. Let's link them one at a time."),
         ("idea1", "Link one: expansion. A length grows by alpha times delta T. A volume grows in three directions, so by three alpha delta T."),
         ("idea2", "Link two: heat. Q equals m c delta T. Mass, times specific heat, times the temperature change."),
         ("idea3", "Link three: electrical power. P equals V squared over R. And efficiency tells us how much of it actually heats the steel."),
         ("q", "Our cube is ten cubic centimeters of steel. Density seven point eight five grams per cubic centimeter, specific heat point four seven, alpha twelve times ten to the minus six. A twenty volt, four ohm heater, seventy five percent efficient. How long until the volume grows by zero point nine percent?"),
         ("plan", "The plan: expansion gives the temperature rise. That gives the heat. Power gives the time."),
         ("s1", "Expansion. Point oh oh nine equals three times twelve millionths times delta T. Delta T is two hundred fifty degrees."),
         ("s2", "Mass. Ten cubic centimeters times seven point eight five. Seventy eight and a half grams."),
         ("s3", "Heat. Seventy eight point five times point four seven times two fifty. About nine thousand two hundred twenty four joules."),
         ("s4", "Power. Twenty squared over four is one hundred watts. Seventy five percent useful makes seventy five watts."),
         ("s5", "Time. Nine thousand two twenty four joules over seventy five watts. About one hundred twenty three seconds."),
         ("why1", "Why three alpha? Each side grows by a factor of one plus alpha delta T. The volume is that factor cubed, which is about one plus three alpha delta T."),
         ("why2", "And efficiency just means some of the heater's energy leaks into the air instead of the steel."),
         ("m1", "A common mistake: using alpha instead of three alpha for volume. Your temperature would be three times too big."),
         ("m2", "Another one: forgetting efficiency, or multiplying by it in the wrong place. Useful power is smaller than total power."),
         ("try", "Your turn. A twenty cubic centimeter steel cube, a twelve volt, two ohm heater at eighty percent efficiency. How long until its volume grows by zero point three six percent?"),
         ("pause", PAUSE),
         ("ans1", "The temperature rise is point oh oh three six, divided by thirty six millionths. That is one hundred degrees. The mass is one hundred fifty seven grams, so the heat is about seven thousand three hundred eighty joules."),
         ("ans2", "Useful power: seventy two watts times point eight, fifty seven point six watts. Time is about one hundred twenty eight seconds."),
         ("recap", "To recap: chain the links. Expansion gives temperature, temperature gives heat, and power gives time."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="CHALLENGE 17", items=[it("hook", "Expansion → heat → power → time", "good")]),
          dict(from_="idea1", section="THE IDEA", head="Three links", items=[it("idea1", "Expansion: ΔL/L = αΔT,   ΔV/V = 3αΔT"), it("idea2", "Heat: Q = m c ΔT"), it("idea3", "Power: P = V²/R,  useful P = efficiency × P")]),
          dict(from_="q", section="WORKED SOLUTION", items=[it("q", "10 cm³ steel (7.85 g/cm³, c = 0.47, α = 12×10⁻⁶) · 20 V, 4 Ω, 75% · grow 0.9%", "note"),
               it("plan", "Plan: ΔT → Q → t", "good"), it("s1", "ΔT = 0.009 ÷ (3 × 12×10⁻⁶) = 250 °C"), it("s2", "m = 10 × 7.85 = 78.5 g"),
               it("s3", "Q = 78.5 × 0.47 × 250 ≈ 9224 J"), it("s4", "P = 0.75 × 20² ÷ 4 = 75 W"), it("s5", "t = 9224 ÷ 75 ≈ 123 s", "answer")]),
          dict(from_="why1", section="WHY IT WORKS", items=[it("why1", "(1 + αΔT)³ ≈ 1 + 3αΔT  (α is tiny)", "bullet"), it("why2", "Efficiency: the rest of the energy leaks into the air", "bullet")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ α instead of 3α for volume → ΔT three times too big", "warn"), it("m2", "✗ Forgetting efficiency (useful P < total P)", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, items=[it("try", "20 cm³ steel, 12 V, 2 Ω heater, 80%. Grow 0.36%. Time?", "bullet"),
               it("ans1", "ΔT = 100 °C,  m = 157 g,  Q ≈ 7380 J"), it("ans2", "P = 0.8 × 72 = 57.6 W → t ≈ 128 s", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Expansion → temperature → heat → time", "good")]),
          dict(from_="cta", items=[])])

# =====================================================================
# 31. RC detective
# =====================================================================
close(10 / math.e**2, 1.353, .002); close(3 / 1000, 3e-3); close(9 / math.e**2, 1.218, .002); close(5 / 2000, 2.5e-3); close(9 - 9 / math.e**2, 7.78, .002)
curve = [[80 + 100 * x, 320 - 260 * math.exp(-x / 3)] for x in [i * .25 for i in range(29)]]
GRAPH = {"w": 820, "h": 400, "parts": [{"k": "arrow", "a": [80, 340], "b": [800, 340], "color": "#5f5a70"}, {"k": "arrow", "a": [80, 340], "b": [80, 30], "color": "#5f5a70"},
         {"k": "curve", "pts": curve}, LAB(780, 380, "t (s)", 26), LAB(110, 22, "V_R", 26, None, "left"), LAB(64, 60, "10", 26, None, "right"),
         W((380, 340), (380, 320 - 260 / math.e), w=3, color="#e0762a", dash=[8, 8], show=1), LAB(380, 366, "3 s (τ)", 26, "#e0762a", show=1),
         LAB(400, 320 - 260 / math.e - 24, "3.7 V (37%)", 26, "#e0762a", "left", show=1),
         W((680, 340), (680, 320 - 260 / math.e**2), w=3, color="#1a7f4b", dash=[8, 8], show=2), LAB(680, 366, "6 s (2τ)", 26, "#1a7f4b", show=2),
         LAB(700, 320 - 260 / math.e**2 - 24, "1.35 V", 26, "#1a7f4b", "left", show=2)]}
lesson(n=31, slug="rc-detective", title="RC Detective: Read the Decay Curve", topic="RC transients and the time constant",
  lines=[("hook", "There's a mystery part hidden in a box. All you can see is a resistor's voltage, fading away over time. Can you figure out what's inside, and how big it is?"),
         ("idea1", "When a capacitor charges through a resistor, the current starts big and fades away. An empty capacitor acts like a wire at first, then fills up and blocks current."),
         ("idea2", "The fading follows a special curve, e to the minus t over tau. Tau is the time constant, R times C."),
         ("idea3", "After one tau, thirty seven percent is left. After two tau, about thirteen and a half percent."),
         ("q", "A battery, a one kilo ohm resistor, and a mystery part are in series. The resistor's voltage starts at ten volts. After six seconds it reads one point three five volts."),
         ("plan", "The plan: identify the part from the curve's shape. Then compare the numbers to e."),
         ("s1", "The current starts big and fades. That's a capacitor charging. An inductor would do the opposite: its current would start small and grow."),
         ("s2", "At the very start, the empty capacitor acts like a wire. So the resistor gets the whole battery. The battery is ten volts."),
         ("s3", "Now the ratio. Ten divided by one point three five is about seven point four. And e squared is seven point four. So six seconds is two time constants."),
         ("s4", "Tau is three seconds."),
         ("s5", "Tau equals R times C. So C is three seconds over one thousand ohms. Three milli farads."),
         ("why1", "So why does e show up here? The current is proportional to how much charge is still missing. A rate proportional to the amount left always gives an exponential."),
         ("why2", "Here's a handy trick. Ratios of seven point four mean two tau. Ratios of two point seven mean one tau."),
         ("m1", "A common mistake: confusing the resistor's voltage with the capacitor's. They add up to the battery voltage. The capacitor's voltage rises while the resistor's falls."),
         ("m2", "Another one: thinking the capacitor is full after one tau. It's only sixty three percent charged. It takes about five tau to be nearly full."),
         ("try", "Your turn. A two kilo ohm resistor's voltage starts at nine volts, and after ten seconds it reads one point two two volts. Find tau, the capacitance, and the capacitor's voltage at that moment."),
         ("pause", PAUSE),
         ("ans1", "Nine over one point two two is about seven point four, e squared again. So ten seconds is two tau, and tau is five seconds."),
         ("ans2", "C is five over two thousand, two point five milli farads. And the capacitor has nine minus one point two two, about seven point eight volts."),
         ("recap", "To recap: a fading current means a capacitor charging. Compare the ratio to e, find tau, then C equals tau over R."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="CHALLENGE 31", diagram=GRAPH, items=[it("hook", "What's in the box? How big is it?", "bullet")]),
          dict(from_="idea1", section="THE IDEA", diagram=GRAPH, items=[it("idea1", "Charging capacitor: current starts big, fades away", "bullet"),
               it("idea2", "V_R = V₀ · e^(−t/τ),   τ = RC"), it("idea3", "After τ: 37% left · after 2τ: 13.5% left", "good")]),
          dict(from_="q", section="WORKED SOLUTION", diagram=GRAPH, items=[it("q", "1.0 kΩ resistor: V_R = 10 V → 1.35 V at t = 6 s", "note"),
               it("s1", "Fading current → a CAPACITOR (an inductor would grow)"), it("s2", "At t = 0, capacitor = wire → battery = 10 V"),
               it("s3", "10 ÷ 1.35 ≈ 7.39 = e² → 6 s = 2τ"), it("s4", "τ = 3 s"), it("s5", "C = τ/R = 3 ÷ 1000 = 3 mF", "answer")]),
          dict(from_="why1", section="WHY IT WORKS", items=[it("why1", "Rate ∝ amount left → exponential decay", "bullet"), it("why2", "Ratio 2.7 → 1τ ·  ratio 7.4 → 2τ", "good")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Mixing V_R and V_C (they add to the battery voltage)", "warn"), it("m2", "✗ \"Full after 1τ\": only 63% → ~5τ to be nearly full", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, items=[it("try", "2 kΩ: V_R = 9 V → 1.22 V at 10 s. τ? C? V_C then?", "bullet"),
               it("ans1", "9 ÷ 1.22 ≈ 7.4 = e² → 2τ = 10 s → τ = 5 s"), it("ans2", "C = 5 ÷ 2000 = 2.5 mF,  V_C ≈ 7.8 V", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Fading current → capacitor · compare to e · τ → C = τ/R", "good")]),
          dict(from_="cta", items=[])])

# =====================================================================
# 36. Equator loop
# =====================================================================
def earth(current):
    parts = [{"k": "circle", "at": [380, 260], "r": 210, "fill": "#d9ecf7", "stroke": "#3b6fd8"},
         {"k": "ellipse", "at": [380, 260], "rx": 210, "ry": 46, "stroke": "#e0762a", "lw": 8}, LAB(380, 30, "geographic N", 30, "#1d1a2b"), LAB(380, 500, "geographic S", 30, "#1d1a2b"),
         {"k": "arrow", "a": [380, 110], "b": [380, 410], "color": "#b3402e", "w": 8, "head": 30}, LAB(395, 150, "Earth's B", 28, "#b3402e", "left"),
         LAB(150, 320, "equator loop", 26, "#e0762a", "right")]
    if current is not None:
        parts += [{"k": "arrow", "a": [560, 290], "b": [400, 305], "color": "#e0762a", "w": 7, "show": current},
                  LAB(560, 380, "current → WEST", 30, "#e0762a", show=current)]
    return {"w": 760, "h": 520, "parts": parts}
EARTH = earth(None)
lesson(n=36, slug="equator-loop", title="A Current Loop Around the Equator: Earth's Hidden Magnet", topic="Earth's magnetic field and current loops",
  lines=[("hook", "Imagine wrapping a giant wire around Earth's equator. Which way should the current flow to make Earth's magnetic field stronger? To answer, we first need a surprising fact about Earth's magnet."),
         ("idea1", "A compass needle's north end points north. But opposite poles attract! So near the North Pole, Earth must have a magnetic south pole."),
         ("idea2", "Outside a magnet, field lines go from its north pole to its south pole. For Earth, that's from geographic south up to geographic north."),
         ("idea3", "Inside the magnet, the lines come back the other way. So at Earth's center, the field points toward geographic south."),
         ("rh1", "Now the right hand rule for a loop. Curl your fingers in the direction of the current. Your thumb points along the field in the middle of the loop."),
         ("q", "Our question: which way should the equator current flow to double Earth's field at the center?"),
         ("plan", "The plan: find Earth's field direction at the center, then pick the current that adds to it."),
         ("s1", "Earth's field at the center points south."),
         ("s2", "So the loop's field must also point south. Point your right thumb toward the South Pole."),
         ("s3", "Now look down from above the North Pole. Your fingers curl clockwise."),
         ("s4", "Earth spins counterclockwise seen from above the North Pole, which is eastward. So clockwise means the current flows west!"),
         ("why1", "Why does the direction matter so much? The loop's field and Earth's field add like arrows. Same direction, they add. Opposite, they cancel."),
         ("why2", "Fun fact: Earth's field is made by electric currents in its liquid iron core. Real currents, flowing in loops!"),
         ("m1", "A common mistake: thinking Earth's North Pole is a magnetic north pole. It's actually a magnetic south pole. That's why compass norths point to it."),
         ("m2", "Another one: using the field direction outside Earth. At the center, inside the magnet, it points the opposite way."),
         ("try", "Your turn. If the current flows east instead, does the loop strengthen or weaken Earth's field at the center? And which way does its field point?"),
         ("pause", PAUSE),
         ("ans1", "East is counterclockwise from above the North Pole. Your thumb points north."),
         ("ans2", "That's opposite to Earth's field, so it weakens it. With the right current, it could cancel it completely."),
         ("recap", "To recap: Earth's North Pole is a magnetic south pole. At the center, the field points south. Use the right hand rule, and westward current adds to it."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="CHALLENGE 36", diagram=EARTH, items=[it("hook", "Which way should the current flow to DOUBLE Earth's field at the center?", "bullet")]),
          dict(from_="idea1", section="THE IDEA", head="Earth's hidden magnet", diagram=EARTH, items=[it("idea1", "Compass N points north → Earth's North Pole is a magnetic SOUTH pole", "bullet"),
               it("idea2", "Outside: field goes geographic S → N", "bullet"), it("idea3", "Inside / at the center: field points SOUTH", "good")]),
          dict(from_="rh1", section="THE IDEA", head="Right-hand rule for a loop", diagram=EARTH, items=[it("rh1", "Fingers curl with the current → thumb = field at the center", "good")]),
          dict(from_="q", section="WORKED SOLUTION", diagram=earth(4), items=[it("plan", "Plan: Earth's B at the center → current that adds to it", "good"),
               it("s1", "Earth's B at the center: toward geographic SOUTH"), it("s2", "Loop's B must point south too → thumb south"),
               it("s3", "From above the North Pole: fingers curl CLOCKWISE"), it("s4", "Clockwise from above N = WESTWARD current", "answer")]),
          dict(from_="why1", section="WHY IT WORKS", items=[it("why1", "Fields add like arrows: same direction adds, opposite cancels", "bullet"), it("why2", "Earth's field comes from currents in its liquid iron core", "good")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ \"The North Pole is a magnetic north pole\": it's a magnetic SOUTH pole", "warn"), it("m2", "✗ Using the outside field direction at the center", "warn")]),
          dict(from_="try", section="YOUR TURN", diagram=EARTH, pause=True, items=[it("try", "Current flows EAST. Strengthen or weaken? Which way does its B point?", "bullet"),
               it("ans1", "East = counterclockwise from above N → thumb NORTH"), it("ans2", "Opposite to Earth's field → it WEAKENS it", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "N Pole = magnetic S · center field points S · right-hand rule → west adds", "good")]),
          dict(from_="cta", items=[])])

# =====================================================================
# 12. Solenoid cancel
# =====================================================================
close(.5 / 50, 1 / 100); close(.5 / 80, 1 / 160)
SOL = {"w": 860, "h": 360, "parts": [{"k": "coil", "a": [80, 180], "b": [620, 180], "n": 14, "color": "#e0762a"},
       {"k": "rect", "at": [70, 120], "w": 560, "h": 120, "fill": "rgba(236,228,251,.0)", "stroke": "#9a94ab"},
       {"k": "arrow", "a": [160, 180], "b": [560, 180], "color": "#b3402e", "w": 6, "label": "B = μ₀NI/L", "ly": -90, "show": 0},
       LAB(340, 290, "big solenoid: N turns, length L", 26), {"k": "coil", "a": [640, 180], "b": [700, 180], "n": 3, "color": "#3b6fd8", "show": 2},
       LAB(670, 100, "tiny: L/50", 26, "#3b6fd8", show=2), {"k": "arrow", "a": [760, 180], "b": [660, 180], "color": "#3b6fd8", "w": 6, "show": 3}]}
lesson(n=12, slug="solenoid-cancel", title="Cancel a Solenoid's Field With a Tiny Solenoid", topic="Solenoid fields and turns per length",
  lines=[("hook", "A long coil makes a magnetic field. Can a tiny coil, with the same number of turns, cancel it? Yes, and with a surprisingly small current. Let's see why."),
         ("idea1", "Inside a long solenoid, the field is mu naught, times N over L, times I. What matters is turns per length, N over L."),
         ("idea2", "So squeezing the same turns into a shorter coil makes a much stronger field for the same current."),
         ("idea3", "At the very end of a long solenoid, the field is only half as strong as in the middle."),
         ("idea4", "Why half? Imagine two long solenoids joined end to end. Together they make one longer solenoid, with the full field at the joint. Each half supplies half of it!"),
         ("q", "The problem. A big solenoid has N turns, length L, and current I. A tiny solenoid with the same N turns, but only one fiftieth the length, sits right at its end. What current in it makes the net field zero at its center?"),
         ("plan", "The plan: write both fields, set them equal, and run the tiny one backwards."),
         ("s1", "The big solenoid's field at its end is half of mu naught N I over L."),
         ("s2", "The tiny solenoid is fifty times shorter. Its field is mu naught N I s over L over fifty. That's fifty times stronger for each amp."),
         ("s3", "Set them equal. Fifty times I s equals one half I."),
         ("s4", "So I s is I over one hundred, flowing in the opposite direction."),
         ("why1", "Why so little current? The tiny coil packs its turns fifty times more tightly. And it only has to cancel half the field."),
         ("why2", "Fifty times stronger, and half the job. That's a factor of one hundred."),
         ("m1", "A common mistake: using the center field at the end. At the end of a long solenoid, it's only half."),
         ("m2", "Another one: forgetting the direction. To cancel, the tiny coil's current must circulate the opposite way."),
         ("try", "Your turn. The tiny solenoid now has twice as many turns, two N, and is one fortieth of the length. What current cancels the field?"),
         ("pause", PAUSE),
         ("ans1", "Its turns per length are two N over L over forty, eighty N over L. Eighty times stronger per amp."),
         ("ans2", "Eighty times I s equals one half I. So I s is I over one hundred sixty, in the opposite direction."),
         ("recap", "To recap: the field depends on turns per length. The end of a long solenoid has half the field. Set the fields equal and opposite."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="CHALLENGE 12", diagram=SOL, items=[it("hook", "Cancel a big solenoid's field with a tiny one", "bullet")]),
          dict(from_="idea1", section="THE IDEA", diagram=SOL, items=[it("idea1", "B = μ₀ (N/L) I: turns per LENGTH matters"), it("idea2", "Same turns, shorter coil → much stronger field", "bullet"),
               it("idea3", "At the END of a long solenoid: B = ½ × center", "good"), it("idea4", "Two half-solenoids joined = one full → each gives half", "bullet")]),
          dict(from_="q", section="WORKED SOLUTION", diagram=SOL, items=[it("plan", "Plan: both fields → set equal → reverse the tiny one", "good"),
               it("s1", "B_end = ½ μ₀NI / L"), it("s2", "B_tiny = μ₀N·I_s / (L/50) = 50 μ₀N·I_s / L"), it("s3", "50 I_s = ½ I"), it("s4", "I_s = I / 100, opposite direction", "answer")]),
          dict(from_="why1", section="WHY IT WORKS", items=[it("why1", "Turns packed 50× tighter → 50× the field per amp", "bullet"), it("why2", "50× stronger × only half the job → factor 100", "good")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Using the center field at the end (it's half)", "warn"), it("m2", "✗ Same direction: to cancel, reverse the current", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, items=[it("try", "Tiny coil: 2N turns, length L/40. Current to cancel?", "bullet"),
               it("ans1", "Turns per length: 2N ÷ (L/40) = 80 N/L → 80× per amp"), it("ans2", "80 I_s = ½ I → I_s = I / 160, opposite", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "B ∝ turns per length · end field = ½ · equal and opposite", "good")]),
          dict(from_="cta", items=[])])

# =====================================================================
# 25. Field between two charges
# =====================================================================
close(3 / 16 - 12 / 16, -9 / 16); close(-(3 / 16 + 12 / 16), -15 / 16); close(4 / 4 - 1 / 4, .75); close(.75 * k, 6.74e9, .003)
x0 = 2 / 3; close(4 / (x0 + 2)**2, 1 / (2 - x0)**2)
FIELD = {"w": 900, "h": 340, "parts": axis(30, 880, 200, [(100, "−3"), (400, "0"), (500, "1"), (700, "+3")]) +
         [Q(100, 200, "+", "+3 C", "qL"), Q(700, 200, "+", "+3 C", "qR"), {"k": "dot", "at": [500, 200], "r": 12, "color": "#6b3fc4"},
          {"k": "arrow", "a": [500, 95], "b": [560, 95], "color": "#b3402e", "w": 8, "label": "3k/16", "show": 0},
          {"k": "arrow", "a": [500, 30], "b": [260, 30], "color": "#3b6fd8", "w": 8, "label": "12k/16", "show": 1},
          {"k": "arrow", "a": [500, 280], "b": [320, 280], "color": "#1a7f4b", "w": 10, "label": "net 9k/16", "ly": 36, "show": 2}]}
FLIP = {"w": 900, "h": 340, "parts": axis(30, 880, 200, [(100, "−3"), (400, "0"), (500, "1"), (700, "+3")]) +
        [Q(100, 200, "-", "−3 C", "qL"), Q(700, 200, "+", "+3 C", "qR"), {"k": "dot", "at": [500, 200], "r": 12, "color": "#6b3fc4"},
         {"k": "arrow", "a": [500, 95], "b": [440, 95], "color": "#b3402e", "w": 8, "label": "3k/16", "show": 0},
         {"k": "arrow", "a": [500, 30], "b": [260, 30], "color": "#3b6fd8", "w": 8, "label": "12k/16"},
         {"k": "arrow", "a": [500, 280], "b": [200, 280], "color": "#1a7f4b", "w": 10, "label": "net 15k/16", "ly": 36, "show": 1}]}
lesson(n=25, slug="field-between-charges", title="Electric Fields as Arrows: Two Charges, Then Flip One", topic="Electric field superposition",
  lines=[("hook", "Let's look at two charges, with a point in between them. What's the electric field there? Draw each field as an arrow, add the arrows, and the answer appears. Then we'll flip one charge and watch what changes."),
         ("idea1", "The field from a point charge is k q over r squared. It points away from a positive charge, and toward a negative one."),
         ("idea2", "With several charges, find each field separately, then add them like arrows. That's called superposition."),
         ("q", "Plus three coulombs sits at minus three meters, and another plus three coulombs at plus three meters. Find the field at x equals one meter."),
         ("plan", "The plan: each charge's distance, each field's size and direction, then add."),
         ("s1", "Start with the left charge. It is four meters away. Its field is k times three over sixteen, pointing away from it, to the right."),
         ("s2", "The right charge is only two meters away. k times three over four, which is twelve k over sixteen, pointing left."),
         ("s3", "Add the arrows. Twelve sixteenths left, minus three sixteenths right. Nine k over sixteen, pointing left."),
         ("f1", "Now flip the left charge to minus three coulombs. Its field now points toward it, to the left. Same size, three k over sixteen."),
         ("f2", "Now both arrows point left! Three sixteenths plus twelve sixteenths. Fifteen k over sixteen, pointing left. Bigger than before."),
         ("why1", "Why did it grow? Flipping a charge flips its arrow. Before, the arrows fought each other. Now they team up."),
         ("why2", "With two equal positive charges, the field is exactly zero at the midpoint, where the arrows perfectly cancel."),
         ("m1", "A common mistake: adding sizes without directions. Fields are arrows, so opposite arrows subtract."),
         ("m2", "Another one: forgetting to square the distance. Twice as far means one quarter of the field."),
         ("try", "Your turn. Plus four coulombs at minus two meters, and plus one coulomb at plus two meters. Find the field at the origin. Bonus: where between them is the field zero?"),
         ("pause", PAUSE),
         ("ans1", "At the origin: four k over four, which is k, to the right. Minus one quarter k to the left. Net, three quarters k, to the right."),
         ("ans2", "Zero field where four over x plus two squared equals one over two minus x squared. That's x equals two thirds of a meter, closer to the smaller charge."),
         ("recap", "To recap: each charge gives an arrow, k q over r squared. Point it away from positive, toward negative. Then add the arrows."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="CHALLENGE 25", diagram=FIELD, wide=True, items=[it("hook", "Field at x = 1 m: draw arrows, add them", "bullet")]),
          dict(from_="idea1", section="THE IDEA", items=[it("idea1", "E = kq / r²: away from +, toward −", "bullet"), it("idea2", "Many charges: add the arrows (superposition)", "good")]),
          dict(from_="q", section="WORKED SOLUTION", diagram=FIELD, wide=True, items=[it("plan", "Plan: distance → size and direction → add", "good"),
               it("s1", "Left: r = 4 m → 3k/16, to the right", hi=["qL"]), it("s2", "Right: r = 2 m → 12k/16, to the left", hi=["qR"]),
               it("s3", "Net: 12k/16 − 3k/16 = 9k/16, left (≈ 5.1 × 10⁹ N/C)", "answer")]),
          dict(from_="f1", section="WORKED SOLUTION", head="Flip the left charge", diagram=FLIP, wide=True, items=[it("f1", "−3 C: field points TOWARD it → 3k/16, left", hi=["qL"]),
               it("f2", "Net: 3k/16 + 12k/16 = 15k/16, left (≈ 8.4 × 10⁹ N/C)", "answer")]),
          dict(from_="why1", section="WHY IT WORKS", items=[it("why1", "Flip a charge → flip its arrow: fighting → teaming up", "bullet"), it("why2", "Two equal + charges: E = 0 exactly at the midpoint", "good")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Adding sizes without directions", "warn"), it("m2", "✗ Forgetting r²: twice as far → ¼ the field", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, items=[it("try", "+4 C at x = −2 m, +1 C at x = +2 m. E at the origin? Where is E = 0?", "bullet"),
               it("ans1", "E(0) = k − k/4 = 0.75k, to the right"), it("ans2", "E = 0 at x = 2/3 m (closer to the smaller charge)", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Each charge → an arrow kq/r² · away from +, toward − · add the arrows", "good")]),
          dict(from_="cta", items=[])])

assert len(LESSONS) == 12, len(LESSONS)

# =====================================================================
# Six more explainers (added for the densest Shorts): 4, 6, 9, 14, 22, 35
# Same order as the Heredity explainers: challenge, strategy, key concepts, worked solution.
# =====================================================================
GOOD_, BAD_, ACC_, MUT_, ELEC_, BLUE_ = "#1a7f4b", "#b3402e", "#6b3fc4", "#5f5a70", "#e0762a", "#3b6fd8"
def ARR(a, b, color=MUT_, label=None, **kw):
    d = {"k": "arrow", "a": list(a), "b": list(b), "color": color}
    if label: d["label"] = label
    d.update(kw); return d
def RCT(x, y, w, h, text=None, fill=None, size=30, tc=None, **kw):
    d = {"k": "rect", "at": [x, y], "w": w, "h": h}
    for key, v in (("text", text), ("fill", fill), ("size", size), ("tc", tc)):
        if v is not None: d[key] = v
    d.update(kw); return d
def SH(p, k): p = dict(p); p["show"] = k; return p

# ---------- 4. Which resistor burned out ----------
def I4(r1, r2, r3):
    p = 0 if (r2 == 0 or r3 == 0) else (r2 if r3 is None else r3 if r2 is None else par(r2, r3))
    if r1 is None or (r2 is None and r3 is None): return 0.0
    return 12 / (r1 + p)
close(I4(6, 6, 6), 4 / 3); assert I4(None, 6, 6) == 0; close(I4(6, None, 6), 1.0); close(I4(6, 6, None), 1.0)
close(I4(0, 6, 6), 4.0); close(I4(6, 0, 6), 2.0); close(I4(6, 6, 0), 2.0)
FULL4 = {"w": 680, "h": 320, "parts": [W((60, 280), (60, 40), (160, 40)), R("R1", (160, 40), (340, 40), "R1 6 Ω"),
         W((340, 40), (600, 40)), R("R2", (440, 40), (440, 280), "R2 6 Ω", (40, 0)), R("R3", (600, 40), (600, 280), "R3 6 Ω", (40, 0)),
         W((600, 280), (60, 280)), BAT((60, 100), (60, 220), "12 V")] + DOT((440, 40), (440, 280))}
lesson(n=4, slug="which-resistor-burned-out", title="Which Resistor Burned Out? Test Every Suspect", topic="Troubleshooting a series-parallel circuit with Ohm's law",
  lines=[("hook", "One resistor in this circuit just burned out. The battery current dropped from one point three three amps to exactly one amp. Can you figure out which resistor it was, without opening the box?"),
         ("q", "Here's the circuit. A twelve volt battery runs R one, six ohms, in series with R two and R three. Those two sit in parallel, and each is six ohms."),
         ("strat1", "Here is our strategy. We test every suspect. Imagine each resistor burning out, one at a time, and find the new battery current."),
         ("strat2", "Then we compare each result with the clue, one amp. Whichever one matches is our answer."),
         ("k1", "Here's key concept one. A burned out resistor becomes an open circuit. It acts like a broken wire, and no current can pass through it."),
         ("k2", "Here's key concept two. Series resistors add. And two equal resistors in parallel make half of one."),
         ("k3", "And key concept three. Ohm's law. The current equals the voltage divided by the total resistance."),
         ("s1", "Let's start with step one, the normal circuit. R two and R three in parallel make three ohms. Add R one, and the total is nine ohms."),
         ("s2", "Twelve volts over nine ohms is one point three three amps. That matches the starting current, so we understand the circuit."),
         ("s3", "Now for step two. Suppose R one burns out. It is in series with everything, so the whole loop breaks. Zero amps. That's not our clue."),
         ("s4", "Now for step three. Suppose R two burns out. The current can still flow through R one and R three. Six plus six is twelve ohms."),
         ("s5", "Twelve volts over twelve ohms is exactly one amp. That matches!"),
         ("s6", "Now for step four. If R three burns out instead, the circuit looks exactly the same, by symmetry. Also one amp."),
         ("s7", "So the burned out resistor was R two or R three. With only the battery current, we can't tell which one."),
         ("why", "Why can't we tell? R two and R three are identical, and they connect to the same two points. To the battery, losing either one looks exactly the same."),
         ("m1", "A common mistake: thinking an open resistor has zero resistance. It's the opposite. An open circuit has infinite resistance, so its branch carries no current."),
         ("m2", "Another one: thinking that losing a branch lets more current flow. Losing a parallel branch makes the total resistance bigger, so the current goes down."),
         ("try", "Now it's your turn. Same circuit. This time a resistor short circuits, so it acts like a plain wire, and the current jumps to two amps. Which resistor shorted?"),
         ("pause", PAUSE),
         ("ans1", "If R one shorts, only the three ohm pair is left. Twelve over three is four amps. Not it."),
         ("ans2", "If R two or R three shorts, it shorts out the whole parallel pair. Only R one is left, six ohms. Twelve over six is two amps. So it was R two or R three."),
         ("recap", "To recap: when a part fails, test each suspect. Open means infinite resistance, and short means zero. Then compare the new current with the clue."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", diagram=FULL4, items=[it("hook", "One resistor burned out: 1.33 A → 1.00 A. Which one?", "bullet"),
               it("q", "12 V · R1 = 6 Ω · R2 ∥ R3, 6 Ω each", "note")]),
          dict(from_="strat1", section="STRATEGY", items=[it("strat1", "Test every suspect: open each resistor in turn", "good"),
               it("strat2", "Compare each new current with the clue: 1 A", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", items=[it("k1", "Burned out = open circuit: no current through it", "bullet"),
               it("k2", "Series: add · two equal in parallel: half", "bullet"), it("k3", "Ohm's law: I = V ÷ R_total", "bullet")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Test each suspect", diagram=FULL4, items=[
               it("s1", "Normal: 6 ∥ 6 = 3 Ω → 6 + 3 = 9 Ω", hi=["R2", "R3"]), it("s2", "I = 12 ÷ 9 = 1.33 A ✓ (the start)"),
               it("s3", "R1 open → loop broken → 0 A ✗", hi=["R1"], notes=[[250, 110, "OPEN", BAD_]]),
               it("s4", "R2 open → R1 + R3 = 12 Ω", hi=["R2"], notes=[[360, 160, "OPEN", BAD_]]), it("s5", "I = 12 ÷ 12 = 1 A ✓"),
               it("s6", "R3 open → same by symmetry → 1 A ✓", hi=["R3"]), it("s7", "R2 or R3 (can't tell which)", "answer")]),
          dict(from_="why", section="WHY IT WORKS", diagram=FULL4, items=[it("why", "R2 and R3 are identical and join the same two points: the battery can't tell them apart", "good", hi=["R2", "R3"])]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Open = 0 Ω   ✓ Open = ∞ Ω (no current)", "warn"),
               it("m2", "✗ Lose a branch → more current   ✓ R_total up → I down", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=FULL4, items=[it("try", "A resistor SHORTS (acts like a wire). The current jumps to 2 A. Which one?", "bullet"),
               it("ans1", "R1 shorted → 3 Ω → 4 A ✗"), it("ans2", "R2 or R3 shorted → 6 Ω → 2 A", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Test each suspect · open = ∞ Ω, short = 0 Ω · compare with the clue", "good")]),
          dict(from_="cta", items=[])])

# ---------- 6. Floating wire ----------
m6, L6, B6, g = 0.05, 2.0, 5e-5, 9.8
I6 = m6 * g / (L6 * B6); close(I6, 4900); close(m6 * g, 0.49); close(L6 * B6, 1e-4)
close(0.02 * g / (0.5 * 0.2), 1.96)
assert [1, 0, 0][1] * 0 == 0  # east x north = up: (1,0,0) x (0,1,0) = (0,0,1)
def wire6(arrows):
    p = [RCT(100, 268, 660, 24, None, "#c9822b", stroke=False, id="wire"), LAB(70, 280, "W", 34, MUT_), LAB(800, 280, "E", 34, MUT_)]
    p += [LAB(x, y, "⊗", 44, BLUE_) for x in (180, 330, 530, 680) for y in (110, 450)] + [LAB(430, 520, "B = 5 × 10⁻⁵ T, pointing north (into the screen)", 26, BLUE_)]
    for a in arrows: p.append(a)
    return {"w": 860, "h": 560, "parts": p}
UP6 = ARR((430, 255), (430, 70), GOOD_, "F = I L B", lx=110, ly=0, w=8)
DN6 = ARR((430, 305), (430, 470), BAD_, "mg = 0.49 N", lx=110, ly=0, w=8)
CUR6 = ARR((200, 235), (640, 235), ELEC_, "I", ly=-28, w=6)
lesson(n=6, slug="floating-wire", title="Make a Wire Float in Earth's Magnetic Field", topic="Magnetic force on a current-carrying wire, F = ILB",
  lines=[("hook", "Here's a fun question. Could you make a wire float in the air, using nothing but Earth's own magnetic field? Let's find out how much current that would take."),
         ("q", "A fifty gram wire, two meters long, runs east to west. Earth's magnetic field here is five times ten to the minus five tesla, pointing north. What current makes the wire float?"),
         ("strat1", "Here is our strategy. Draw the forces on the wire. For it to float, the magnetic force up must exactly balance the weight down."),
         ("k1", "Here's key concept one. Weight is mass times g, where g is nine point eight meters per second squared. The mass must be in kilograms."),
         ("k2", "Here's key concept two. A current in a magnetic field feels a force. F equals I L B, when the wire crosses the field at a right angle."),
         ("k3", "And key concept three, the right hand rule. Point your fingers along the current, curl them toward the field, and your thumb shows the force."),
         ("s1", "Let's start with step one, the weight. Fifty grams is point oh five kilograms. Times nine point eight is point four nine newtons, pulling down."),
         ("s2", "Now for step two. Set the magnetic force equal to the weight. I times L times B equals point four nine newtons."),
         ("s3", "Now for step three. Solve for I. L times B is two times five times ten to the minus five, which is ten to the minus four."),
         ("s4", "Point four nine divided by ten to the minus four is four thousand nine hundred amps!"),
         ("s5", "Now for step four, the direction. The field points north. For the force to point up, the current must flow east."),
         ("why1", "Why is the current so huge? Earth's field is about a hundred times weaker than a fridge magnet. A weak field needs an enormous current."),
         ("why2", "In real life, a wire carrying four thousand nine hundred amps would melt long before it floated."),
         ("m1", "A common mistake: using fifty grams instead of point oh five kilograms. That makes the answer a thousand times too big."),
         ("m2", "Another one: thinking a wire running north to south could float too. A wire parallel to the field feels no magnetic force at all."),
         ("try", "Now it's your turn. A twenty gram wire, half a meter long, sits in a lab magnet's field of point two tesla. What current makes it float?"),
         ("pause", PAUSE),
         ("ans1", "The weight is point oh two times nine point eight, which is point one nine six newtons. L times B is point five times point two, which is point one."),
         ("ans2", "So the current is point one nine six over point one. About two amps. A strong magnet makes it easy!"),
         ("recap", "To recap: to make a wire float, set I L B equal to m g. Convert grams to kilograms, and use the right hand rule for the direction."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", diagram=wire6([]), items=[it("hook", "Float a wire using only Earth's magnetic field?", "bullet"),
               it("q", "50 g, 2.0 m, east–west · B = 5 × 10⁻⁵ T north · current?", "note")]),
          dict(from_="strat1", section="STRATEGY", diagram=wire6([SH(UP6, 0), SH(DN6, 0)]), items=[it("strat1", "Draw the forces: magnetic force UP = weight DOWN", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", items=[it("k1", "Weight = m g (m in kg, g = 9.8 m/s²)", "bullet"),
               it("k2", "Force on a current: F = I L B (wire ⟂ field)", "bullet"), it("k3", "Right-hand rule: fingers → I, curl → B, thumb → F", "bullet")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Balance the forces", diagram=wire6([SH(DN6, 0), SH(UP6, 1), SH(CUR6, 4)]), items=[
               it("s1", "mg = 0.05 kg × 9.8 = 0.49 N", hi=["wire"]), it("s2", "I L B = mg = 0.49 N"),
               it("s3", "L B = 2.0 × 5 × 10⁻⁵ = 1 × 10⁻⁴"), it("s4", "I = 0.49 ÷ 10⁻⁴ = 4900 A", "answer"),
               it("s5", "East × north = up → current flows EAST")]),
          dict(from_="why1", section="WHY IT MATTERS", items=[it("why1", "Earth's field ≈ 1/100 of a fridge magnet → enormous current", "bullet"),
               it("why2", "A real wire would melt long before it floated", "good")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ m = 50   ✓ m = 0.05 kg", "warn"), it("m2", "✗ Wire along the field   ✓ It must cross the field", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, items=[it("try", "20 g wire, 0.5 m long, B = 0.2 T. Current to float?", "bullet"),
               it("ans1", "mg = 0.196 N · L B = 0.1"), it("ans2", "I = 0.196 ÷ 0.1 ≈ 2 A", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "I L B = m g · grams → kg · right-hand rule for direction", "good")]),
          dict(from_="cta", items=[])])

# ---------- 9. Current source as resistor ----------
k9 = 0.005; Rs = 1 / k9; close(Rs, 200); VB = 3 * Rs / (200 + Rs); close(VB, 1.5); close(k9 * VB, 0.0075); close((3 - VB) / 200, 0.0075)
k9b = 0.010; Rb = 1 / k9b; close(Rb, 100); VBb = 3 * Rb / (200 + Rb); close(VBb, 1.0); close(k9b * VBb, (3 - VBb) / 200)
SRC9 = {"w": 640, "h": 300, "parts": [W((60, 260), (60, 40), (160, 40)), R("Rt", (160, 40), (400, 40), "200 Ω"),
        W((400, 40), (560, 40), (560, 80)), R("src", (560, 80), (560, 220), "I = k·V_B", (40, 0), kind="fuse"), W((560, 220), (560, 260), (60, 260)),
        BAT((60, 90), (60, 210), "3.0 V"), LAB(470, 18, "B", 34, ACC_)] + DOT((560, 40))}
DIV9 = {"w": 640, "h": 300, "parts": [W((60, 260), (60, 40), (160, 40)), R("Rt", (160, 40), (400, 40), "200 Ω"),
        W((400, 40), (560, 40), (560, 80)), R("Rb", (560, 80), (560, 220), "1/k = 200 Ω", (40, 0)), W((560, 220), (560, 260), (60, 260)),
        BAT((60, 90), (60, 210), "3.0 V"), LAB(470, 18, "B", 34, ACC_)] + DOT((560, 40))}
lesson(n=9, slug="current-source-as-resistor", title="The Current Source That Is Secretly a Resistor", topic="Dependent current sources, conductance and voltage dividers",
  lines=[("hook", "This circuit has a strange part: a current source that watches its own voltage. Can we find the voltage at node B? There's a neat trick that turns it into something familiar."),
         ("q", "A three volt source feeds node B through two hundred ohms. From B to ground, a current source pushes a current of k times its own voltage, with k equal to five milli siemens."),
         ("strat1", "Here is our strategy. Notice that current proportional to voltage is exactly what a resistor does. So we replace the strange source with an equal resistor, and solve a simple voltage divider."),
         ("k1", "Here's key concept one. Ohm's law says V equals I R. So for a resistor, the current is proportional to the voltage. I equals V over R."),
         ("k2", "Here's key concept two. The siemens is the unit of conductance, one over ohms. Five milli siemens means five thousandths of an amp for every volt."),
         ("k3", "And key concept three, the voltage divider. Two resistors in series share the voltage in proportion to their resistance."),
         ("s1", "Let's start with step one. The source pushes I equals k V. Compare that with I equals V over R. So R equals one over k."),
         ("s2", "One over point oh oh five siemens is two hundred ohms. The strange source acts just like a two hundred ohm resistor."),
         ("s3", "Now for step two. Redraw it. Two hundred ohms on top, and two hundred ohms on the bottom, across three volts."),
         ("s4", "Equal resistors split the voltage equally. So node B sits at one point five volts."),
         ("s5", "Now for step three, the check. The source pushes five milli siemens times one point five volts, which is seven point five milliamps."),
         ("s6", "And the top resistor carries one point five volts over two hundred ohms, also seven point five milliamps. So the two currents match!"),
         ("why", "Why does the trick work? The rest of the circuit only cares how current relates to voltage. Any part where I is proportional to V behaves exactly like a resistor."),
         ("m1", "A common mistake: treating it as a fixed current source. Its current isn't fixed. It changes with the voltage at B."),
         ("m2", "Another one: using k directly as a resistance. Five milli siemens is not five ohms. Take one over k."),
         ("try", "Now it's your turn. Same circuit, but k is ten milli siemens. What is the voltage at node B?"),
         ("pause", PAUSE),
         ("ans1", "One over point oh one is one hundred ohms. Now it's two hundred ohms on top and one hundred on the bottom."),
         ("ans2", "The bottom gets one third of three volts, so node B is at one volt. Check: ten milli siemens times one volt is ten milliamps, and two volts over two hundred ohms is ten milliamps too."),
         ("recap", "To recap: when a current is proportional to a voltage, it's a resistor in disguise. R equals one over k. Then solve the easy circuit, and check the currents."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", diagram=SRC9, items=[it("hook", "A current source that watches its own voltage. Find V_B.", "bullet"),
               it("q", "3.0 V → 200 Ω → B · source: I = k·V_B, k = 5 mS", "note", hi=["src"])]),
          dict(from_="strat1", section="STRATEGY", items=[it("strat1", "I ∝ V is what a resistor does → swap in a resistor → voltage divider", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", items=[it("k1", "Ohm's law: I = V ÷ R (current ∝ voltage)", "bullet"),
               it("k2", "Siemens (S) = 1/Ω · 5 mS = 0.005 A per volt", "bullet"), it("k3", "Divider: series resistors share V in proportion to R", "bullet")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Unmask the resistor", diagram=SRC9, items=[it("s1", "I = kV  and  I = V/R  →  R = 1/k", hi=["src"]),
               it("s2", "R = 1 ÷ 0.005 = 200 Ω", "answer")]),
          dict(from_="s3", section="WORKED SOLUTION", head="Now it's a voltage divider", diagram=DIV9, items=[it("s3", "200 Ω on top, 200 Ω on the bottom", hi=["Rt", "Rb"]),
               it("s4", "V_B = 3.0 × 200 ÷ 400 = 1.5 V", "answer"), it("s5", "Source: 0.005 × 1.5 = 7.5 mA", hi=["Rb"]),
               it("s6", "Top: 1.5 V ÷ 200 Ω = 7.5 mA ✓", hi=["Rt"])]),
          dict(from_="why", section="WHY IT WORKS", items=[it("why", "The circuit only 'sees' how I relates to V: I ∝ V behaves exactly like a resistor", "good")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Fixed current   ✓ The current changes with V_B", "warn"), it("m2", "✗ R = 5 Ω   ✓ R = 1/k = 200 Ω", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, items=[it("try", "Same circuit, k = 10 mS. Find V_B.", "bullet"),
               it("ans1", "R = 1 ÷ 0.01 = 100 Ω → 200 Ω on top, 100 Ω below"), it("ans2", "V_B = 3 × 100 ÷ 300 = 1.0 V ✓ (10 mA both)", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "I ∝ V → resistor in disguise · R = 1/k · solve, then check the currents", "good")]),
          dict(from_="cta", items=[])])

# ---------- 14. Charged rod ----------
Q14, q14, L14, d14 = 0.01, 1e-9, 0.5, 0.05
kQq = k * Q14 * q14; close(kQq, 0.0899); F14 = kQq / (d14 * (d14 + L14)); close(F14, 3.27, .003); close(d14 * (d14 + L14), 0.0275)
close(math.sqrt(0.0275), 0.166, .005); close(kQq / 0.3 ** 2, 1.0, .002)
F14b = kQq / (0.5 * 1.0); close(F14b, 0.18, .002); close(F14 / F14b, 18.2, .003)
# numeric check of the formula: add up 20000 small pieces
n_ = 20000; close(sum(k * (Q14 / n_) * q14 / (d14 + (i + .5) * L14 / n_) ** 2 for i in range(n_)), F14, .001)
def rod14(far=False, pieces=False):
    x0, x1 = (60, 560) if not far else (60, 360)
    qx = x1 + (50 if not far else 300)
    p = [RCT(x0, 180, x1 - x0, 44, None, "#fde3df", stroke="#b3402e", id="rod")] + [LAB(x0 + 25 + i * (x1 - x0 - 50) / 9, 202, "+", 30, BAD_) for i in range(10)]
    p += [Q(qx, 202, "+", "1 nC", "q"), ARR((qx + 50, 202), (qx + 150, 202), GOOD_, "F", w=7)]
    p += [ARR((x0, 300), (x1, 300), MUT_, "L = 0.5 m" if not far else "L = 0.5 m", ly=34, head=16), ARR((x1, 300), (x0, 300), MUT_, None, head=16),
          ARR((x1, 120), (qx, 120), MUT_, "d = 5 cm" if not far else "d = 50 cm", ly=-30, head=14), LAB((x0 + x1) / 2, 140, "Q = 10 mC", 30, BAD_)]
    if pieces:
        p += [ARR((x1 - 30, 360), (qx - 10, 360), BAD_, "near piece: strong", show=1, w=8, ly=-26), ARR((x0 + 30, 420), (qx - 10, 420), "#e8a39a", "far piece: weak", show=1, w=4, ly=30)]
    return {"w": 860, "h": 470, "parts": p}
lesson(n=14, slug="charged-rod", title="The Force From a Charged Rod: Add Up the Pieces", topic="Coulomb's law for a uniformly charged rod",
  lines=[("hook", "A charged rod pushes on a tiny charge sitting just past its end. The rod's charge is spread out, so we can't just use the point charge formula. Or can we? Let's find the force."),
         ("q", "Here is the setup. The rod is fifty centimeters long and carries ten milli coulombs, spread evenly. A one nano coulomb charge sits on the rod's axis, five centimeters past one end."),
         ("strat1", "Here is our strategy. Chop the rod into tiny pieces. Each piece pushes like a point charge. Adding up all the pushes gives a neat formula, and then we plug in the numbers."),
         ("k1", "Here's key concept one, Coulomb's law. Any two point charges push with a force of k Q q over r squared, where k is about nine times ten to the ninth."),
         ("k2", "Now for key concept two. Close pieces of the rod push much harder than far pieces, because the force drops with the distance squared."),
         ("k3", "And key concept three. Adding up every piece gives F equals k Q q, over d times d plus L. Here d is the distance to the near end, and d plus L is the distance to the far end."),
         ("s1", "Let's start with step one, the units. d is five centimeters, point oh five meters. L is point five meters. So d plus L is point five five meters."),
         ("s2", "Now for step two, the top. k times ten milli coulombs times one nano coulomb. That's about point oh nine. To be more exact, it's point oh eight nine nine."),
         ("s3", "Now for step three, the bottom. Point oh five times point five five is point oh two seven five."),
         ("s4", "Divide. Point oh eight nine nine over point oh two seven five is about three point two seven newtons."),
         ("s5", "Both charges are positive, so the force pushes the small charge away from the rod."),
         ("why1", "Does the formula make sense? From very far away, d plus L is almost the same as d. Then we get k Q q over d squared, just like a point charge. It passes the test!"),
         ("why2", "Also, the rod acts as if all its charge sat about sixteen centimeters away. That's between the near end and the far end, just as it should be."),
         ("m1", "A common mistake: using the distance to the middle of the rod. That gives about one newton, much too small, because the near pieces push much harder."),
         ("m2", "Another one: forgetting to convert. Milli means ten to the minus three, and nano means ten to the minus nine."),
         ("try", "Now it's your turn. Move the small charge farther away, so it sits fifty centimeters past the end. What's the force now?"),
         ("pause", PAUSE),
         ("ans1", "Now d is point five, and d plus L is one meter. The bottom is point five times one, which is point five."),
         ("ans2", "Point oh eight nine nine over point five is about point one eight newtons. Ten times farther, but about eighteen times weaker."),
         ("recap", "To recap: on the axis of a uniform rod, F equals k Q q over d times d plus L. Convert the units first, and check the far away limit."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", diagram=rod14(), items=[it("hook", "A charged rod pushes a small charge past its end. Force?", "bullet"),
               it("q", "L = 50 cm, Q = 10 mC · q = 1 nC, 5 cm past the end", "note")]),
          dict(from_="strat1", section="STRATEGY", items=[it("strat1", "Chop the rod into pieces → each acts like a point charge → add them up", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", diagram=rod14(pieces=True), items=[it("k1", "Coulomb: F = kQq / r², k ≈ 9 × 10⁹", "bullet"),
               it("k2", "Near pieces push much harder (1/r²)", "bullet"), it("k3", "Sum of all pieces: F = kQq / [d (d + L)]", "good")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Plug in, carefully", diagram=rod14(), items=[it("s1", "d = 0.05 m, L = 0.5 m → d + L = 0.55 m"),
               it("s2", "kQq = 8.99×10⁹ × 10⁻² × 10⁻⁹ = 0.0899"), it("s3", "d (d + L) = 0.05 × 0.55 = 0.0275"),
               it("s4", "F = 0.0899 ÷ 0.0275 ≈ 3.27 N", "answer"), it("s5", "Both positive → pushes AWAY from the rod", hi=["q"])]),
          dict(from_="why1", section="WHY IT WORKS", items=[it("why1", "Far away: d + L ≈ d → F ≈ kQq/d², a point charge ✓", "good"),
               it("why2", "Acts like all the charge sits √0.0275 ≈ 16.6 cm away", "bullet")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ r = distance to the middle (0.3 m) → ≈ 1 N, too small", "warn"),
               it("m2", "✗ Forgetting units: milli = 10⁻³, nano = 10⁻⁹", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=rod14(far=True), items=[it("try", "Same rod. The charge sits 50 cm past the end. Force?", "bullet"),
               it("ans1", "d = 0.5, d + L = 1.0 → d (d + L) = 0.5"), it("ans2", "F = 0.0899 ÷ 0.5 ≈ 0.18 N", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "F = kQq / [d (d + L)] · convert units first · check the far-away limit", "good")]),
          dict(from_="cta", items=[])])

# ---------- 22. Capacitor puzzle ----------
import itertools as _it
caps = [1, 2, 3, 4, 6]; sp = lambda a, b: a * b / (a + b)
sols = [(a, b, c, d) for a, b in _it.combinations(caps, 2) for c, d in _it.combinations([x for x in caps if x not in (a, b)], 2) if abs(sp(a, b) + c + d - 5.5) < 1e-9]
assert sols == [(2, 6, 1, 3)], sols
sols3 = [(a, b, c) for a, b in _it.combinations(caps, 2) for c in caps if c not in (a, b) and abs(sp(a, b) + c - 4.5) < 1e-9]
assert sols3 == [(2, 6, 3)], sols3
close(sp(3, 6), 2); close(sp(4, 6), 2.4)
TRAY22 = {"w": 860, "h": 300, "parts": [RCT(40 + i * 160, 100, 140, 100, f"{c} F", "#ffffff", 40, ACC_, id=f"c{c}") for i, c in enumerate(caps)]}
NET22 = {"w": 760, "h": 520, "parts": [W((100, 60), (680, 60)), W((100, 460), (680, 460)), LAB(60, 60, "A", 34, ACC_), LAB(60, 460, "B", 34, ACC_),
         R("C2", (200, 60), (200, 260), "2 F", (-50, 0), kind="C"), R("C6", (200, 260), (200, 460), "6 F", (-50, 0), kind="C"),
         {**R("C1", (440, 60), (440, 460), "1 F", (50, 0), kind="C"), "show": 2}, {**R("C3", (620, 60), (620, 460), "3 F", (50, 0), kind="C"), "show": 2},
         LAB(200, 500, "series pair: 1.5 F", 26, GOOD_)] + DOT((200, 60), (200, 460))}
NET22["parts"] = [p if p.get("k") != "label" or p.get("s") != "series pair: 1.5 F" else {**p, "show": 1} for p in NET22["parts"]]
NET22b = {"w": 760, "h": 520, "parts": [p for p in NET22["parts"] if p.get("id") != "C1"]}
NET22b["parts"] = [({**p, "show": 1} if p.get("id") == "C3" else p) for p in NET22b["parts"]]
lesson(n=22, slug="capacitor-puzzle", title="Build Exactly 5.5 Farads: A Capacitor Puzzle", topic="Capacitors in series and parallel",
  lines=[("hook", "Here's a puzzle. You have five capacitors: one, two, three, four, and six farads. Using exactly four of them, can you build exactly five and a half farads?"),
         ("strat1", "Here is our strategy. Parallel capacitors only make whole numbers here. So the half must come from a pair in series. We'll find the right pair, then fill in the rest with parallel capacitors."),
         ("k1", "Here's key concept one. Capacitors in parallel simply add. One farad and three farads side by side make four farads."),
         ("k2", "Here's key concept two. Capacitors in series combine like resistors in parallel. For two of them, it's the product over the sum."),
         ("k3", "And key concept three. A series pair is always smaller than the smaller capacitor. So series makes small fractions."),
         ("s1", "Let's start with step one. With only whole numbers, we need a series pair to make the half. Then the other two go in parallel with it."),
         ("s2", "Now for step two, try the pairs. Two and six in series: two times six is twelve, over two plus six, which is eight. That's one and a half farads!"),
         ("s3", "Now for step three. We need five and a half, minus one and a half. That's four more farads, from two of the leftovers: one, three, and four."),
         ("s4", "One plus three is exactly four. Put them in parallel with the pair."),
         ("s5", "Check. One and a half, plus one, plus three, equals five and a half farads. And we used exactly four capacitors!"),
         ("why", "Why not another pair? Three and six in series make two farads, and four and six make two point four. With the leftover capacitors, no other pair lands on exactly five and a half."),
         ("m1", "A common mistake: combining capacitors like resistors. For capacitors, parallel adds, and series makes them smaller. It's the opposite of resistors."),
         ("m2", "Another one: adding in series. Two and six in series is not eight farads. It's one and a half."),
         ("try", "Now it's your turn to try one. Using exactly three of the same capacitors, can you build exactly four and a half farads?"),
         ("pause", PAUSE),
         ("ans1", "We need a half again, so we need a series pair. Two and six in series give one and a half farads."),
         ("ans2", "One and a half plus three is four and a half. So, two and six in series, in parallel with three."),
         ("recap", "To recap: for capacitors, parallel adds. And two capacitors in series give product over sum. Look at the fraction to find which pair must be in series."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", diagram=TRAY22, wide=True, items=[it("hook", "Use exactly FOUR of these to build exactly 5.5 F", "bullet")]),
          dict(from_="strat1", section="STRATEGY", items=[it("strat1", "The ½ must come from a SERIES pair · the rest go in parallel", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", items=[it("k1", "Parallel: C = C₁ + C₂ (just add)", "bullet"),
               it("k2", "Series pair: C = C₁C₂ ÷ (C₁ + C₂)", "bullet"), it("k3", "A series pair is smaller than either one", "bullet")]),
          dict(from_="s1", section="WORKED SOLUTION", head="One series pair + two in parallel", diagram=NET22, items=[it("s1", "Whole numbers can't make ½ → need a series pair"),
               it("s2", "2 F series 6 F = 12 ÷ 8 = 1.5 F", hi=["C2", "C6"]), it("s3", "Still need 5.5 − 1.5 = 4 F from {1, 3, 4}"),
               it("s4", "1 F + 3 F = 4 F, in parallel", hi=["C1", "C3"]), it("s5", "1.5 + 1 + 3 = 5.5 F ✓", "answer")]),
          dict(from_="why", section="WHY IT WORKS", items=[it("why", "Other pairs: 3 & 6 → 2 F, 4 & 6 → 2.4 F … none of them reaches exactly 5.5", "bullet")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Capacitors combine like resistors   ✓ the OPPOSITE way", "warn"), it("m2", "✗ 2 F series 6 F = 8 F   ✓ 1.5 F", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, items=[it("try", "Use exactly THREE of the same capacitors to build 4.5 F", "bullet"),
               it("ans1", "Need ½ → series pair: 2 F & 6 F → 1.5 F"), it("ans2", "(2 F series 6 F) ∥ 3 F = 4.5 F", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Parallel adds · series pair = product ÷ sum · fractions point to the series pair", "good")]),
          dict(from_="cta", items=[])])

# ---------- 35. Hall effect ----------
E35, B35 = 2e-8, 1e-4; v35 = E35 / B35; close(v35, 2e-4); close(6e-4 / 2.0, 3e-4)
def hall35(plate_move=None, pileup=None):
    p = [RCT(120, 110, 620, 300, None, "#eef0f6", stroke="#9a94ab", id="plate")]
    p += [LAB(x, y, "×", 34, BLUE_) for x in (200, 340, 480, 620) for y in (155, 365)] + [LAB(430, 88, "B into the screen", 26, BLUE_)]
    p += [ARR((180, 450), (680, 450), ELEC_, "current I", ly=30, w=5, head=16)]
    p += [{"k": "q", "at": [560, 260], "sign": "-", "r": 26, "label": None, "id": "e"}, ARR((520, 260), (380, 260), BLUE_, "electrons drift", ly=-36, w=6)]
    if pileup is not None:
        p += [LAB(170 + i * 85, 130, "−", 40, BLUE_, show=pileup) for i in range(7)] + [LAB(170 + i * 85, 392, "+", 40, BAD_, show=pileup) for i in range(7)]
        p += [ARR((780, 380), (780, 140), GOOD_, "E_H", lx=40, ly=0, w=7, show=pileup)]
    if plate_move is not None:
        p += [ARR((300, 30), (560, 30), GOOD_, "move the plate at v", ly=-22, w=9, show=plate_move)]
    return {"w": 860, "h": 500, "parts": p}
lesson(n=35, slug="hall-effect-speed", title="Make the Hall Voltage Vanish: How Fast Must It Move?", topic="The Hall effect, drift speed and E = vB",
  lines=[("hook", "When current flows through a metal plate in a magnetic field, a tiny voltage appears across it. That's the Hall effect. Could we make that voltage vanish, just by moving the whole circuit? Let's find out how fast."),
         ("q", "The plate sits in a magnetic field of one times ten to the minus four tesla. Its Hall field is two times ten to the minus eight newtons per coulomb. How fast must the circuit move so the Hall voltage reads zero?"),
         ("strat1", "Here is our strategy. First, understand where the Hall field comes from. Then find how fast the charges move, and figure out how to make that speed zero."),
         ("k1", "Here's key concept one. A charge moving through a magnetic field feels a sideways force, q v B."),
         ("k2", "Here's key concept two. That force pushes the electrons to one edge of the plate. They pile up, and create an electric field across the plate. That's the Hall field."),
         ("k3", "And key concept three. The pile up stops growing when the electric force balances the magnetic force. q E equals q v B, so E equals v B."),
         ("s1", "Let's start with step one. Solve for the drift speed. v equals E over B."),
         ("s2", "Now for step two, plug in. Two times ten to the minus eight, divided by one times ten to the minus four, is two times ten to the minus four meters per second."),
         ("s3", "Now for step three. The magnetic force depends on how the charges move through the field. If we slide the whole plate the other way at that same speed, the electrons stand still in the field."),
         ("s4", "No motion, no magnetic force, and no Hall voltage. So the circuit must move at two times ten to the minus four meters per second, opposite to the electrons' drift."),
         ("s5", "That's just point two millimeters per second. Slower than a snail!"),
         ("why", "Why so slow? A metal has an enormous number of free electrons. So even a big current only needs each electron to drift very slowly."),
         ("m1", "A common mistake: dividing B by E, instead of E by B. Check the units. Newtons per coulomb, divided by tesla, gives meters per second."),
         ("m2", "Another one: moving the plate the same way the electrons drift. That doubles their speed, and doubles the Hall voltage."),
         ("try", "Now it's your turn. A different plate sits in a two tesla field, with a Hall field of six times ten to the minus four newtons per coulomb. How fast should it move?"),
         ("pause", PAUSE),
         ("ans1", "v equals E over B. Six times ten to the minus four, divided by two."),
         ("ans2", "That's three times ten to the minus four meters per second, or point three millimeters per second, opposite to the drift."),
         ("recap", "To recap: in the Hall effect, E equals v B. The electrons drift at E over B, and moving the plate the other way at that speed cancels the Hall voltage."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", diagram=hall35(), items=[it("hook", "Make the Hall voltage vanish by moving the circuit. How fast?", "bullet"),
               it("q", "B = 1.0 × 10⁻⁴ T · E_H = 2.0 × 10⁻⁸ N/C", "note")]),
          dict(from_="strat1", section="STRATEGY", items=[it("strat1", "Where does E_H come from? → drift speed → make that speed zero", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", diagram=hall35(pileup=1), items=[it("k1", "Moving charge in B: sideways force F = qvB", "bullet", hi=["e"]),
               it("k2", "Electrons pile up on one edge → Hall field E_H", "bullet"), it("k3", "Balance: qE = qvB  →  E = vB", "good")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Stop the drift", diagram=hall35(plate_move=2, pileup=-1), items=[it("s1", "v = E ÷ B"),
               it("s2", "v = 2.0×10⁻⁸ ÷ 1.0×10⁻⁴ = 2.0 × 10⁻⁴ m/s"), it("s3", "Move the plate the other way at v → electrons stand still", hi=["plate"]),
               it("s4", "No motion → no force → no Hall voltage", "answer"), it("s5", "= 0.2 mm/s · slower than a snail 🐌")]),
          dict(from_="why", section="WHY IT MATTERS", items=[it("why", "Metals have HUGE numbers of free electrons → each one drifts very slowly", "good")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ v = B/E   ✓ v = E/B   (N/C ÷ T = m/s)", "warn"), it("m2", "✗ Move WITH the drift → doubles the Hall voltage", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, items=[it("try", "B = 2.0 T, E_H = 6.0 × 10⁻⁴ N/C. How fast?", "bullet"),
               it("ans1", "v = E ÷ B = 6.0×10⁻⁴ ÷ 2.0"), it("ans2", "v = 3.0 × 10⁻⁴ m/s = 0.3 mm/s", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "E = vB · drift speed = E/B · move the other way to cancel", "good")]),
          dict(from_="cta", items=[])])



import re as _re
def split_long(lines, limit=25):
    """Split narration lines over `limit` words at sentence (then comma) boundaries: id, id_2, id_3 ..."""
    out = []
    for i, t in lines:
        if len(t.split()) <= limit or i in ("pause", "cta"): out.append((i, t)); continue
        parts = _re.split(r"(?<=[.!?])\s+", t)
        if any(len(p.split()) > limit for p in parts):
            parts = [q for p in parts for q in (_re.split(r"(?<=,)\s+", p) if len(p.split()) > limit else [p])]
        chunks, cur = [], ""
        for p in parts:
            if cur and len((cur + " " + p).split()) > limit: chunks.append(cur); cur = p
            else: cur = (cur + " " + p).strip()
        chunks.append(cur)
        chunks = [c[:-1] + "." if c.endswith(",") else c for c in chunks]
        out += [(i if k == 0 else f"{i}_{k + 1}", c) for k, c in enumerate(chunks)]
    return out

NEW_SPLIT = {4, 6, 9, 14, 22, 35}  # lessons added after the first twelve: long lines split for the voice
HEAD = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{title} · Circuit Lab Challenge explainer</title>
<meta name="viewport" content="width=device-width, initial-scale=1">
<style>
  html, body {{ margin: 0; height: 100%; background: #15131c; }}
  body {{ display: grid; place-items: center; font-family: system-ui, sans-serif; }}
  canvas {{ width: 100vw; max-height: 100vh; aspect-ratio: 16 / 9; display: block; object-fit: contain; }}
  #play {{ position: fixed; inset: 0; margin: auto; width: 200px; height: 200px; border-radius: 50%; border: 0; background: #6b3fc4; color: #fff; font-size: 32px; font-weight: 800; cursor: pointer; box-shadow: 0 12px 40px rgba(0,0,0,.4); }}
  body.render #play, body.playing #play {{ display: none; }}
  body.render {{ display: block; background: #fff; }}
  body.render canvas {{ width: 1920px; max-height: none; }}
</style>
</head>
<body>
<canvas id="c" width="1920" height="1080"></canvas>
<button id="play" type="button">▶ Play</button>
<audio id="voice" src="audio/narration.wav" preload="auto"></audio>
<script src="timeline.js"></script>
<script src="lesson.js"></script>
<script src="../tools/lesson-kit.js"></script>
</body>
</html>
"""

def write(L):
    short = next(p for p in pathlib.Path(ROOT).glob(f"clc-{L['n']:02d}-*"))
    d = ROOT / f"clcx-{L['n']:02d}-{L['slug']}"; d.mkdir(exist_ok=True)
    if L["n"] in NEW_SPLIT: L = dict(L, lines=split_long(L["lines"]))
    ids = [i for i, _ in L["lines"]]; assert len(ids) == len(set(ids)), ids
    lines = [{"id": i, "text": s} | ({"after": 5.0} if i == "pause" else {}) for i, s in L["lines"]]
    (d / "script.json").write_text(json.dumps({"title": L["title"], "size": [1920, 1080], "lead": 0.6, "gap": 0.5, "tail": 2.5, "lines": lines}, ensure_ascii=False, indent=1))
    scenes = []
    for s in L["scenes"]:
        s = dict(s); s["from"] = s.pop("from_")
        for x in s.get("items", []): assert x["at"] in ids, (L["slug"], x["at"])
        assert s["from"] in ids, s["from"]
        for x in s.get("items", []):
            x["text"] = x["text"].replace("∥", "||")
        scenes.append(s)
    tag = f"CIRCUIT LAB  ·  CHALLENGE {L['n']}  ·  STEP BY STEP"
    (d / "lesson.js").write_text("window.LESSON = " + json.dumps({"title": L["title"], "tag": tag, "scenes": scenes}, ensure_ascii=False, indent=1) + ";\n")
    (d / "animation.html").write_text(HEAD.format(title=L["title"]))
    sy = json.loads((short / "youtube.json").read_text())
    title = f"{L['title']} | Science Olympiad Div B Circuit Lab"
    if len(title) > 100: title = f"{L['title']} | SciOly Div B Circuit Lab"
    if len(title) > 100: title = L["title"][:100]
    chap = []
    desc = (f"Science Olympiad, Division B, Circuit Lab · Challenge {L['n']}, explained step by step: {L['topic']}.\n\n"
            "CHAPTERS (filled in after rendering)\n\n"
            f"The idea, a worked solution, why it works, a common mistake, and a new problem to try yourself.\n\n"
            f"⚡ The one-minute Short of this problem: Circuit Lab Challenge {L['n']}, \"{json.loads((short / 'script.json').read_text())['title']}\"\n\n"
            "🎮 Practice free with interactive games (no sign-up):\nhttps://pinkdragon09.github.io/kids_learning_games/\n\n"
            "Original practice problem, revised from a 2025–26 invitational question. Not affiliated with or endorsed by Science Olympiad, Inc.\n\n"
            "Narration is an AI voice clone of Helen's own voice.\n\n#CircuitLab #ScienceOlympiad #Physics #Electricity")
    (d / "youtube.json").write_text(json.dumps({"title": title, "description": desc, "tags": sy["tags"] + ["step by step", "explained"],
        "categoryId": "27", "containsSyntheticMedia": True}, ensure_ascii=False, indent=2) + "\n")
    return d

if __name__ == "__main__":
    for L in LESSONS: print(write(L).name, len(L["lines"]), "lines")
