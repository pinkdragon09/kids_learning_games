"""Circuit Basics: five intuitive concept videos (current, voltage, node voltages, capacitors, RC charging).

Uses lesson-kit.js time-driven parts: flow (moving charge dots), readout (live meters), lcurve (a curve drawn
in real time) and charges (capacitor plates filling). Each starts when an item's narration line starts.
cb-01..03 are Regional; cb-04/05 are General (2027 Div B excludes capacitance), labelled in levels_2027.py.
usage: make_cb.py   (then: run_clc.py --pre cb, clcx_chapters.py cb)
"""
import math
from make_hdx import it, check, wire, lab, rect, arrow, circ, INK, MUTED, ACC, GOOD, BAD, SOFT
from make_xpl import EVENTS, PAUSE, write
from make_xpl2 import dot, BLUE, GREY
from make_xpl3 import comp, box2, GREEN_BG, RED_BG, BLUE_BG

LESSONS = []
def lesson(**d): LESSONS.append(dict(d, pre="cb", event="circuit")); return d
GLOW, YEL = "#ffe680", "#fdf0b8"
def kw(d, **k): d.update({a: b for a, b in k.items() if b is not None}); return d
def flow(pts, n=16, v=60, tau=None, start=None, stop=None, dir=1, color=None, sign=None, r=9, show=None, hide=None, loop=True):
    return kw({"k": "flow", "pts": [list(p) for p in pts], "n": n, "v": v, "loop": loop}, tau=tau, start=start, stop=stop, dir=dir, color=color, sign=sign, r=r, show=show, hide=hide)
def readout(x, y, fmt, a, f=None, tau=None, dur=None, start=None, stop=None, b=None, dec=1, label=None, size=34, show=None, hide=None, color=None):
    return kw({"k": "readout", "at": [x, y], "fmt": fmt, "a": a, "dec": dec}, f=f, tau=tau, dur=dur, start=start, stop=stop, b=b, label=label, size=size, show=show, hide=hide, color=color)
def lcurve(pts, dur, start=None, color=None, show=None):
    return kw({"k": "lcurve", "pts": [list(p) for p in pts], "f": "lin", "dur": dur}, start=start, color=color, show=show)
def charges(x1, x2, y1, y2, n=8, f="up", tau=None, start=None, show=None, hide=None):
    return kw({"k": "charges", "x1": x1, "x2": x2, "y1": y1, "y2": y2, "n": n, "f": f}, tau=tau, start=start, show=show, hide=hide)
def meter(x, y, letter, label=None, show=None): return kw({"k": "meter", "at": [x, y], "letter": letter}, label=label, show=show)
LOOP = [(90, 470), (90, 110), (790, 110), (790, 470), (90, 470)]
def loop_circuit(V="9 V", glow=None, extra=(), fl=None):
    p = [comp("bat", (90, 110), (90, 470), V), wire((90, 110), (380, 110)), wire((480, 110), (790, 110), (790, 470), (90, 470))]
    if glow is not False: p.append(circ(430, 110, 50, fill=GLOW, stroke=False, show=glow))
    p.append(comp("bulb", (380, 110), (480, 110)))
    if fl: p.append(fl)
    return {"w": 860, "h": 560, "parts": p + list(extra)}
CTA = lambda: [("cta", EVENTS["circuit"]["cta_line"])]

# =====================================================================
# cb-01  What is current, really?
# =====================================================================
check(round(1 / 1.602e-19 / 1e18, 2), 6.24); check(2 * 30, 60)
TUBE = [(40, 200), (820, 200)]
COUNT = {"w": 860, "h": 480, "parts": [rect(30, 160, 800, 80, None, "#f3e3cf"), wire((430, 130), (430, 270), w=4, color=BAD, dash=[10, 8]),
         lab(430, 110, "checkpoint", 26, BAD), flow(TUBE, n=14, v=56, loop=True), readout(430, 360, "{} C passed", 30, f="lin", dur=30, dec=0, label="1 A: one coulomb every second"),
         lab(430, 450, "1 C ≈ 6.24 × 10¹⁸ electrons", 32, ACC, show=2)]}
CNT_WORK = {"w": 860, "h": 480, "parts": [rect(30, 60, 800, 80, None, "#f3e3cf"), flow([(40, 100), (820, 100)], n=14, v=112, start=0),
            readout(250, 250, "{} s", 30, f="lin", dur=6, start=0, dec=0, label="time (sped up)"), readout(610, 250, "{} C", 60, f="lin", dur=6, start=0, dec=0, label="charge passed"),
            rect(130, 360, 600, 90, "2 C/s × 30 s = 60 C", GREEN_BG, 40, GOOD, show=1)]}
MARBLES = {"w": 860, "h": 480, "parts": [rect(30, 160, 700, 80, None, "#f3e3cf"), flow([(50, 200), (710, 200)], n=22, v=10, start=0, loop=True, r=13),
           circ(790, 200, 52, fill=GLOW, stroke=False, show=0), comp("bulb", (740, 200), (840, 200)),
           lab(380, 120, "the wire is already full of electrons", 28, MUTED), lab(380, 330, "push one end → the far end moves at once", 30, GOOD, show=1),
           lab(380, 390, "each electron drifts less than 1 mm per second", 28, ACC, show=1)]}
TWO_WAYS = loop_circuit(fl=flow(LOOP, n=14, v=40, dir=-1, start=0, color=BLUE, sign="−", r=13), extra=[
           flow(LOOP, n=10, v=40, dir=1, start=1, color=BAD, sign="+", r=13, show=1),
           lab(430, 250, "electrons: − to +", 32, BLUE, show=0), lab(430, 310, "conventional current: + to −", 32, BAD, show=1)])
AMM = {"w": 860, "h": 560, "parts": [comp("bat", (90, 110), (90, 470), "9 V"), wire((90, 110), (380, 110)),
       circ(430, 110, 50, fill=GLOW, stroke=False), comp("bulb", (380, 110), (480, 110)), wire((480, 110), (790, 110), (790, 230)), wire((790, 330), (790, 470), (90, 470)),
       meter(790, 280, "A", show=None), flow(LOOP, n=16, v=60), readout(640, 280, "{} A", 0.5, dec=2, label="ammeter", size=30, show=0),
       lab(430, 400, "in series: all the charge goes through it", 28, GOOD, show=0)]}
AMM_TRY = {"w": 860, "h": 560, "parts": [comp("bat", (90, 110), (90, 470), "9 V"), wire((90, 110), (170, 110)), comp("R", (170, 110), (330, 110), "R₁"),
           wire((330, 110), (380, 110)), comp("R", (380, 110), (540, 110), "R₂"), wire((540, 110), (790, 110), (790, 230)), wire((790, 330), (790, 470), (510, 470)),
           wire((410, 470), (90, 470)), meter(790, 280, "A"), meter(460, 470, "A"), flow(LOOP, n=16, v=60),
           readout(650, 280, "0.30 A", 0, size=30), readout(460, 380, "? A", 0, size=30, hide=1), readout(460, 380, "0.30 A", 0, size=30, show=1),
           lab(430, 545, "same current everywhere in a series loop", 30, GOOD, show=2)]}
lesson(n=1, slug="what-is-current", kind="concept", screen="What Is Current, Really?",
  title="What Is Electric Current, Really? Charge per Second, Explained", topic="electric current, coulombs, amps, drift speed, conventional current and ammeters",
  tags=["electric current", "amps", "coulombs", "electrons", "drift velocity", "conventional current", "ammeter", "circuit basics"],
  lines=[("hook", "Flip a switch, and the light comes on instantly. But the electrons in the wire barely move. So what is current, really?"),
         ("q", "Here's what we'll learn. What current measures, how big an amp is, why lights turn on instantly, and how to measure current."),
         ("k1", "Here's key idea one. Current is how much electric charge flows past a point each second. Picture a checkpoint on the wire, counting charges."),
         ("k2", "Charge is measured in coulombs. One amp means one coulomb passes the checkpoint every second."),
         ("k3", "And a coulomb is a lot of electrons, about six point two four billion billion of them."),
         ("s1", "Let's try an example. A current of two amps flows for thirty seconds. How much charge passes?"),
         ("s2", "Two coulombs every second, for thirty seconds, is sixty coulombs. Charge equals current times time."),
         ("why1", "So why does a light come on instantly? The wire is already packed with electrons, like a tube full of marbles."),
         ("why2", "Push one marble in, and one pops out the far end right away. Each electron drifts less than a millimeter per second, but the push travels fast."),
         ("c1", "Here's key idea two. Electrons are negative, so they flow from the minus side of the battery, around to the plus side."),
         ("c2", "But by an old tradition, we draw conventional current going the other way, from plus to minus. Circuit diagrams use conventional current."),
         ("am1", "Here's key idea three. To measure current, put an ammeter in series, right in the path. Every charge has to pass through it to be counted."),
         ("m1", "A common mistake: connecting an ammeter across a part, in parallel. It has almost no resistance, so it acts like a short circuit."),
         ("try", "Now it's your turn. Two resistors are in series with a battery. One ammeter reads zero point three amps. What does a second ammeter in the same loop read?"),
         ("pause", PAUSE),
         ("ans1", "It also reads zero point three amps. In a series loop, there's only one path, so the same current flows everywhere."),
         ("ans2", "Charge can't pile up or vanish along the way. Whatever goes in one end comes out the other."),
         ("recap", "To recap: current is charge per second. One amp is one coulomb per second. Electrons drift slowly, but the push is instant. Ammeters go in series.")] + CTA(),
  scenes=[dict(from_="hook", section="WHAT WE'LL LEARN", diagram=loop_circuit(fl=flow(LOOP, n=16, v=50)), items=[it("hook", "Light on instantly · electrons barely move?", "bullet"),
               it("q", "What current is · how big an amp is · how to measure it", "note")]),
          dict(from_="k1", section="KEY IDEAS", head="Charge per second", diagram=COUNT, items=[it("k1", "Current = charge past a point each second", "bullet"),
               it("k2", "1 A = 1 coulomb per second", "eq"), it("k3", "1 C ≈ 6.24 × 10¹⁸ electrons", "good")]),
          dict(from_="s1", section="WORKED EXAMPLE", head="Q = I × t", diagram=CNT_WORK, items=[it("s1", "2 A for 30 s → charge?", "bullet"),
               it("s2", "Q = I × t = 2 × 30 = 60 C", "answer")]),
          dict(from_="why1", section="WHY IT WORKS", head="A tube full of marbles", diagram=MARBLES, items=[it("why1", "The wire is already full of electrons", "bullet"),
               it("why2", "The push travels fast · each electron drifts < 1 mm/s", "good")]),
          dict(from_="c1", section="KEY IDEAS", head="Which way does it flow?", diagram=TWO_WAYS, items=[it("c1", "Electrons: − to + (around the loop)", "bullet"),
               it("c2", "Conventional current: + to − (used on diagrams)", "good")]),
          dict(from_="am1", section="KEY IDEAS", head="Measuring current", diagram=AMM, items=[it("am1", "Ammeter goes IN SERIES: every charge passes through", "good")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Ammeter across a part   ✓ in series (across = a short circuit)", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=AMM_TRY, items=[it("try", "Series loop · one ammeter reads 0.30 A → the other?", "bullet"),
               it("ans1", "Also 0.30 A: one path, same current", "answer"), it("ans2", "Charge can't pile up or vanish", "good")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Current = charge per second · 1 A = 1 C/s · slow drift, instant push · ammeters in series", "good")])])

# =====================================================================
# cb-02  What is voltage? Energy per charge
# =====================================================================
check(9 * 2, 18); check(3 + 6, 9)
def hy(v): return 470 - v * 38
HILL = [(150, hy(0)), (150, hy(9)), (300, hy(9)), (700, hy(0)), (150, hy(0))]
def hill(extra=(), path=HILL, start=None, show_axis=None):
    p = [wire(*path[:-1], w=10, color=GREY), wire(path[-2], path[-1], w=10, color=GREY), lab(120, hy(9) + 10, "9 V", 32, ACC, "right"), lab(120, hy(0) + 10, "0 V", 32, ACC, "right"),
         lab(170, hy(4.5) - 20, "battery", 26, BAD, "left"), flow(path, n=12, v=70, start=start, color=BAD, sign="+", r=14)]
    return {"w": 860, "h": 540, "parts": p + list(extra)}
HILL1 = hill(extra=[lab(170, hy(4.5) + 14, "lifts charges up", 26, BAD, "left"), lab(470, hy(6.5), "resistor: slide down", 28, ACC, "left", show=1),
         lab(430, 520, "each coulomb gains 9 J up and spends 9 J down", 28, GOOD, show=2)])
HILL_WORK = hill(extra=[readout(560, 120, "{} J", 18, f="lin", dur=6, start=0, dec=0, label="energy delivered by 2 C"),
             rect(330, 380, 440, 80, "9 J/C × 2 C = 18 J", GREEN_BG, 36, GOOD, show=1)])
STEPS = [(150, hy(0)), (150, hy(9)), (280, hy(9)), (400, hy(6)), (520, hy(6)), (700, hy(0)), (150, hy(0))]
HILL2 = hill(path=STEPS, extra=[lab(380, hy(8), "R₁: drop 3 V", 28, ACC, "left", show=0), lab(620, hy(4), "R₂: drop 6 V", 28, ACC, "left", show=0),
          lab(430, 520, "3 V + 6 V = 9 V: the drops add up to the rise", 30, GOOD, show=1)])
def vm_circuit(across_wire=False, reading="9.0 V", rshow=None, extra=()):
    p = [comp("bat", (90, 110), (90, 470), "9 V"), wire((90, 110), (300, 110)), comp("R", (300, 110), (560, 110), "R"), wire((560, 110), (790, 110), (790, 470), (90, 470)),
         flow(LOOP, n=14, v=50)]
    if across_wire: p += [wire((560, 470), (560, 330)), wire((760, 470), (760, 330)), meter(660, 290, "V"), wire((560, 330), (624, 300)), wire((760, 330), (696, 300))]
    else: p += [wire((300, 110), (300, 260)), wire((560, 110), (560, 260)), meter(430, 300, "V"), wire((300, 260), (394, 290)), wire((560, 260), (466, 290))]
    p += [dot(300, 110) if not across_wire else dot(560, 470), dot(560, 110) if not across_wire else dot(760, 470)]
    p += [readout(660 if across_wire else 430, 400 if across_wire else 400, reading, 0, size=34, show=rshow)]
    return {"w": 860, "h": 560, "parts": p + list(extra)}
lesson(n=2, slug="what-is-voltage", kind="concept", screen="What Is Voltage? Energy per Charge",
  title="What Is Voltage? Energy per Charge, Explained With a Lift and a Slide", topic="voltage as energy per coulomb, joules, voltmeters and voltage drops around a loop",
  tags=["voltage", "volts", "energy per charge", "joules", "voltmeter", "potential difference", "voltage drop", "circuit basics"],
  lines=[("hook", "A nine volt battery, a one point five volt cell. Everyone knows the numbers. But what is a volt, actually measuring?"),
         ("q", "Here's what we'll learn. What voltage means, how much energy a battery gives charges, and how to measure voltage."),
         ("k1", "Here's key idea one. Think of the battery as a lift. It raises each charge up to a higher energy level."),
         ("k2", "Then the charges slide back down through the resistors, giving up that energy as heat and light."),
         ("k3", "Voltage is the energy each coulomb gains or loses. One volt means one joule per coulomb. So a nine volt battery gives each coulomb nine joules."),
         ("s1", "Let's try an example. A nine volt battery moves two coulombs of charge around a circuit. How much energy does it deliver?"),
         ("s2", "Nine joules per coulomb, times two coulombs, is eighteen joules. Energy equals voltage times charge."),
         ("d1", "Here's key idea two. With two resistors, the charges slide down in two steps. Say three volts across the first, and six across the second."),
         ("d2", "The drops always add up to the battery's rise. Every charge that rides up nine volts must come all the way back down."),
         ("v1", "Here's key idea three. A voltmeter measures the difference between two points. So it connects across a part, in parallel, one lead on each side."),
         ("m1", "A common mistake: putting a voltmeter in series. It has a huge resistance, so it blocks the current, and the circuit stops working."),
         ("try", "Now it's your turn. In a working circuit, you touch the voltmeter leads to two ends of a plain connecting wire. What does it read?"),
         ("pause", PAUSE),
         ("ans1", "It reads zero volts. Both ends of the wire are at the same level, so there's no difference to measure."),
         ("ans2", "The energy is used up in the resistors and the bulb, not in the wires."),
         ("recap", "To recap: voltage is energy per coulomb. The battery lifts charges, and the resistors let them slide down. Drops add up to the rise. Voltmeters go across.")] + CTA(),
  scenes=[dict(from_="hook", section="WHAT WE'LL LEARN", diagram=hill(), items=[it("hook", "9 V · 1.5 V: but what is a volt?", "bullet"),
               it("q", "What voltage means · energy · measuring it", "note")]),
          dict(from_="k1", section="KEY IDEAS", head="A lift and a slide", diagram=HILL1, items=[it("k1", "Battery = a lift: raises each charge's energy", "bullet"),
               it("k2", "Resistors = slides: charges give the energy away", "bullet"), it("k3", "1 V = 1 joule per coulomb", "good")]),
          dict(from_="s1", section="WORKED EXAMPLE", head="E = V × Q", diagram=HILL_WORK, items=[it("s1", "9 V battery moves 2 C → energy?", "bullet"),
               it("s2", "E = V × Q = 9 × 2 = 18 J", "answer")]),
          dict(from_="d1", section="KEY IDEAS", head="Drops add up to the rise", diagram=HILL2, items=[it("d1", "Two resistors: drop 3 V, then 6 V", "bullet"),
               it("d2", "3 + 6 = 9 V: drops = the battery's rise", "good")]),
          dict(from_="v1", section="KEY IDEAS", head="Measuring voltage", diagram=vm_circuit(), items=[it("v1", "Voltmeter goes ACROSS (in parallel): a difference between two points", "good")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Voltmeter in series   ✓ across the part (in series it blocks the current)", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=vm_circuit(True, "? V", extra=[readout(660, 400, "0.0 V", 0, size=34, show=1)], rshow=None) | {}, items=[
               it("try", "Voltmeter across a plain wire → reading?", "bullet"),
               it("ans1", "0 V: both ends at the same level", "answer"), it("ans2", "Energy is used in the parts, not the wires", "good")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Voltage = energy per coulomb · lift up, slide down · drops add to the rise · voltmeters across", "good")])])
# hide the "? V" readout when the answer appears
LESSONS[-1]["scenes"][6]["diagram"]["parts"][-2]["hide"] = 1

# =====================================================================
# cb-03  Ground and node voltages
# =====================================================================
check(12 / (2 + 4 + 6), 1); check([12 - 0, 12 - 2, 12 - 6, 12 - 12], [12, 10, 6, 0]); check([v - 10 for v in (12, 10, 6, 0)], [2, 0, -4, -10])
NODES_Y = [100, 200, 330, 480]
def schem(labels, gnd_at=3, show_lbl=None, extra=()):
    p = [comp("bat", (80, 100), (80, 480), "12 V"), wire((80, 100), (330, 100)), comp("R", (330, 100), (330, 200), "2 Ω"), comp("R", (330, 200), (330, 330), "4 Ω"),
         comp("R", (330, 330), (330, 480), "6 Ω"), wire((330, 480), (80, 480)), flow([(80, 480), (80, 100), (330, 100), (330, 480), (80, 480)], n=10, v=45, color=BAD, sign="+", r=12)]
    gy = NODES_Y[gnd_at]; p += [{"k": "ground", "at": [200, gy]}] if gnd_at == 3 else [wire((330, gy), (440, gy)), {"k": "ground", "at": [440, gy]}]
    for y, s, dy in zip(NODES_Y, labels, (34, 10, 10, -22)): p += [dot(330, y, 11), lab(305, y + dy, s, 30, GOOD, "right", show=show_lbl)]
    return p + list(extra)
def stairs(vals, zero, show=None, drops=None, show_d=None):
    x0 = 480; ys = lambda v: 470 - (v - zero) * 30 - (0 if zero == 0 else 0)
    p = [wire((x0, 60), (x0, 500), w=3, color=MUTED, show=show)]
    base = lambda v: 470 - (v - min(vals)) * 30
    for i, v in enumerate(vals):
        y = base(v); p += [wire((x0 + i * 85, y), (x0 + i * 85 + 85, y), w=8, color=ACC, show=show), lab(x0 + i * 85 + 42, y - 14, f"{v} V", 26, ACC, show=show)]
        if i: p.append(wire((x0 + i * 85, base(vals[i - 1])), (x0 + i * 85, y), w=4, color=BAD, dash=[8, 6], show=show))
    if drops:
        for i, d in enumerate(drops): p.append(lab(x0 + (i + 1) * 85 - 6, (base(vals[i]) + base(vals[i + 1])) / 2 + 8, f"−{d} V", 24, BAD, "right", show=show_d))
    p.append(lab(x0 + 170, 525, "voltage map", 26, MUTED, show=show))
    return p
NODE1 = {"w": 860, "h": 560, "parts": schem(["12 V", "10 V", "6 V", "0 V"], show_lbl=1) + stairs([12, 10, 6, 0], 0, show=2, drops=[2, 4, 6], show_d=3)}
NODE2 = {"w": 860, "h": 560, "parts": schem(["+2 V", "0 V", "−4 V", "−10 V"], gnd_at=1, show_lbl=None) + stairs([2, 0, -4, -10], 0, drops=[2, 4, 6], show_d=1)}
NODE_TRY = {"w": 860, "h": 560, "parts": schem(["12 V", "10 V", "6 V", "0 V"]) + [meter(600, 330, "V"), wire((330, 200), (600, 200), (600, 294)), wire((330, 480), (600, 480), (600, 366)),
            readout(740, 330, "? V", 0, size=34, hide=1), readout(740, 330, "10 V", 0, size=34, show=1)]}
lesson(n=3, slug="ground-node-voltages", kind="concept", screen="Ground and Node Voltages",
  title="Ground and Node Voltages: Draw a Voltage Map of Your Circuit", topic="choosing ground, node voltages, voltage drops in series and why only differences matter",
  tags=["node voltage", "ground", "reference node", "voltage drop", "series circuit", "potential", "voltmeter", "circuit basics"],
  lines=[("hook", "A voltmeter never measures the voltage at one point. It always compares two points. So how can we label every point in a circuit with a voltage?"),
         ("q", "Here's what we'll learn. How to pick a ground, how to find the voltage at every node, and why only differences really matter."),
         ("k1", "Here's key idea one. Pick one point and call it ground. It's our zero, like sea level on a map."),
         ("k2", "Then every other point has a height, called its node voltage. A voltmeter reading is the difference between two heights."),
         ("s1", "Let's try an example. A twelve volt battery drives two, four, and six ohm resistors in series. That's twelve ohms in total."),
         ("s2", "So the current is twelve volts over twelve ohms, which is one amp, the same through every resistor."),
         ("s3", "Ground the bottom. The top is twelve volts. Each resistor drops current times resistance. So the nodes are twelve, ten, six, and zero volts."),
         ("s4", "Draw it as a staircase. The drops are two, four, and six volts, and they add up to the battery's twelve."),
         ("g1", "Here's key idea two. Now move ground to the second node. The labels change to plus two, zero, minus four, and minus ten volts."),
         ("g2", "But every difference stays the same. The staircase just slid down. Ground is only a reference, like choosing where to measure height from."),
         ("m1", "A common mistake: thinking a negative node voltage means something is broken. It only means that point is below the ground you chose."),
         ("try", "Now it's your turn. With ground at the bottom, a voltmeter connects between the ten volt node and the zero volt node. What does it read?"),
         ("pause", PAUSE),
         ("ans1", "It reads ten volts, the difference between the two heights. That's the drop across the four ohm and six ohm resistors together."),
         ("ans2", "Four plus six is ten volts. The voltage map and the drops agree."),
         ("recap", "To recap: pick a ground as zero. Each node has a voltage, like a height. Readings are differences, and moving ground doesn't change them.")] + CTA(),
  scenes=[dict(from_="hook", section="WHAT WE'LL LEARN", diagram={"w": 860, "h": 560, "parts": schem(["", "", "", ""])}, items=[
               it("hook", "A voltmeter always compares two points", "bullet"), it("q", "Ground · node voltages · differences", "note")]),
          dict(from_="k1", section="KEY IDEAS", diagram={"w": 860, "h": 560, "parts": schem(["", "", "", "0 V"]) + [lab(600, 470, "ground = 0 V (sea level)", 30, GOOD, show=0)]},
               items=[it("k1", "Ground = the zero you choose", "bullet"), it("k2", "Node voltage = height · a reading = a difference", "good")]),
          dict(from_="s1", section="WORKED EXAMPLE", head="A voltage map", diagram=NODE1, items=[it("s1", "12 V · 2 Ω + 4 Ω + 6 Ω = 12 Ω", "eq"),
               it("s2", "I = 12 ÷ 12 = 1 A everywhere", "eq"), it("s3", "Nodes: 12, 10, 6, 0 V", "eq"), it("s4", "Drops 2 + 4 + 6 = 12 V", "answer")]),
          dict(from_="g1", section="KEY IDEAS", head="Move the ground", diagram=NODE2, items=[it("g1", "Ground at node 2: +2, 0, −4, −10 V", "bullet"),
               it("g2", "Differences unchanged: the staircase just slides", "good")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Negative node = broken   ✓ just below your chosen ground", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=NODE_TRY, items=[it("try", "Voltmeter between the 10 V node and 0 V → reading?", "bullet"),
               it("ans1", "10 V: the difference in heights", "answer"), it("ans2", "4 V + 6 V = 10 V across both resistors", "good")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Ground = 0 · node voltage = height · readings are differences · moving ground changes nothing real", "good")])])

# =====================================================================
# cb-04  What is a capacitor? (General: beyond 2027 Div B)
# =====================================================================
check(round(100e-6 * 9 * 1e6), 900); check(round(0.5 * 100e-6 * 81 * 1e3, 2), 4.05); check(round(0.5 * 100e-6 * 18 ** 2 / (0.5 * 100e-6 * 81)), 4)
TAU_V = 1.6   # video seconds per charging time constant
def cap_circuit(start=None, label_q=True, extra=(), V=9):
    p = [comp("bat", (90, 110), (90, 470), f"{V} V"), wire((90, 110), (430, 110), (430, 200)), wire((90, 470), (430, 470), (430, 360)),
         wire((370, 200), (490, 200), w=12, color=INK), wire((370, 360), (490, 360), w=12, color=INK), lab(560, 285, "gap", 26, MUTED, "left"),
         flow([(110, 110), (430, 110), (430, 196)], n=8, v=150, tau=TAU_V, start=start, dir=-1, color=BLUE, sign="−", r=12, loop=False),
         flow([(110, 470), (430, 470), (430, 364)], n=8, v=150, tau=TAU_V, start=start, dir=1, color=BLUE, sign="−", r=12, loop=False)]
    p += [plate_signs(start)]
    if label_q: p.append(readout(700, 160, "Q = {} µC", 900, f="up", tau=TAU_V, start=start, dec=0, label="charge stored", size=30))
    p.append(readout(700, 400, "V = {} V", V, f="up", tau=TAU_V, start=start, dec=1, label="capacitor voltage", size=30))
    return {"w": 860, "h": 560, "parts": p + list(extra)}
def plate_signs(start):  # + along the top plate, − along the bottom plate (horizontal plates)
    return {"k": "hcharges", "x1": 380, "x2": 480, "yt": 226, "yb": 334, "n": 6, "f": "up", "tau": TAU_V, **({"start": start} if start is not None else {})}
CAP_USES = {"w": 860, "h": 420, "parts": box2(10, 30, 270, 220, "camera flash", "dumps energy fast", YEL, INK, show=0, size=26) +
            box2(295, 30, 270, 220, "power supplies", "smooth out bumps", BLUE_BG, ACC, show=0, size=26) +
            box2(580, 30, 270, 220, "keyboard keys", "press → C changes", GREEN_BG, GOOD, show=0, size=26) +
            [lab(430, 330, "once full, it blocks steady DC: the current stops", 30, BAD, show=1)]}
CAP_WORK = {"w": 860, "h": 420, "parts": [rect(20, 20, 820, 90, "Q = C × V = 100 µF × 9 V = 900 µC", GREEN_BG, 34, GOOD, show=0),
            rect(20, 150, 820, 90, "E = ½ C V² = ½ × 100 µF × 81", SOFT, 34, ACC, show=1), rect(20, 280, 820, 90, "E ≈ 4.05 mJ", GREEN_BG, 38, GOOD, show=2)]}
CAP_TRY = {"w": 860, "h": 420, "parts": [rect(20, 20, 820, 90, "100 µF: 9 V → 18 V", SOFT, 36, INK),
           rect(20, 150, 820, 90, "Q = C V → doubles (1800 µC)", GREEN_BG, 34, GOOD, show=1), rect(20, 280, 820, 90, "E = ½ C V² → × 4 (16.2 mJ)", GREEN_BG, 34, GOOD, show=2)]}
check(round(0.5 * 100e-6 * 18 ** 2 * 1e3, 1), 16.2)
lesson(n=4, slug="what-is-a-capacitor", kind="concept", screen="What Is a Capacitor?",
  title="What Is a Capacitor? Two Plates, a Gap, and Stored Charge, Explained", topic="capacitors, charge on the plates, Q equals CV, farads and stored energy",
  tags=["capacitor", "capacitance", "farad", "microfarad", "stored energy", "Q = CV", "charging", "circuit basics"],
  lines=[("hook", "A camera flash charges up, then releases a burst of light. The part that stores that energy is a capacitor. So what's inside?"),
         ("q", "Here's what we'll learn. How a capacitor stores charge, what a farad is, and how much energy it holds."),
         ("k1", "Here's key idea one. A capacitor is two metal plates with a gap between them. No charge ever crosses the gap."),
         ("k2", "Connect a battery. It pulls electrons off one plate and pushes them onto the other. One plate turns positive, the other negative."),
         ("k3", "As charge piles up, the plates push back harder, like a balloon getting tighter. When the plates match the battery's voltage, the flow stops."),
         ("k4", "Here's key idea two. The charge stored is capacitance times voltage. Q equals C V. A farad is huge, so real capacitors use microfarads or picofarads."),
         ("s1", "Let's try an example. A one hundred microfarad capacitor is charged to nine volts. The charge is one hundred times nine, which is nine hundred microcoulombs."),
         ("s2", "The energy stored is one half C V squared. That's one half, times one hundred microfarads, times eighty one."),
         ("s3", "That's about four point zero five millijoules. Small, but it can be released in a flash."),
         ("u1", "Capacitors are everywhere. They power camera flashes, smooth out bumpy power supplies, and even sense key presses in keyboards."),
         ("u2", "And once a capacitor is full, steady D C can't get through it. The gap blocks the current."),
         ("m1", "A common mistake: thinking charge flows through the gap. It doesn't. Charge just moves onto one plate and off the other."),
         ("try", "Now it's your turn. You double the voltage on the same capacitor, from nine to eighteen volts. What happens to the charge? And to the energy?"),
         ("pause", PAUSE),
         ("ans1", "The charge doubles, because Q equals C V. It becomes eighteen hundred microcoulombs."),
         ("ans2", "But the energy goes up four times, because it depends on V squared. Two squared is four."),
         ("recap", "To recap: two plates and a gap. Charge moves onto one plate and off the other. Q equals C V, and the energy is one half C V squared.")] + CTA(),
  scenes=[dict(from_="hook", section="WHAT WE'LL LEARN", diagram=cap_circuit(), items=[it("hook", "A camera flash stores energy in a capacitor", "bullet"),
               it("q", "How it stores charge · farads · energy", "note")]),
          dict(from_="k1", section="KEY IDEAS", head="Plates fill up", diagram=cap_circuit(start=1), items=[it("k1", "Two plates, a gap · no charge crosses", "bullet"),
               it("k2", "Battery moves electrons from one plate to the other", "bullet"), it("k3", "Plates push back → flow slows → stops when full", "good")]),
          dict(from_="k4", section="KEY IDEAS", head="Q = C × V", diagram={"w": 860, "h": 360, "parts": [rect(20, 40, 820, 110, "Q = C × V", SOFT, 56, ACC),
               lab(430, 240, "1 F is huge: real capacitors are µF (10⁻⁶) or pF (10⁻¹²)", 30, MUTED)]}, items=[it("k4", "Charge = capacitance × voltage · µF, pF", "good")]),
          dict(from_="s1", section="WORKED EXAMPLE", head="100 µF at 9 V", diagram=CAP_WORK, items=[it("s1", "Q = 100 µF × 9 V = 900 µC", "eq"),
               it("s2", "E = ½ C V² = ½ × 100 µF × 81", "eq"), it("s3", "E ≈ 4.05 mJ", "answer")]),
          dict(from_="u1", section="WHY IT MATTERS", diagram=CAP_USES, items=[it("u1", "Flashes · smoothing power · keyboard keys", "bullet"),
               it("u2", "Full → blocks steady DC", "good")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Charge flows across the gap   ✓ onto one plate, off the other", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=CAP_TRY, items=[it("try", "Same capacitor, 9 V → 18 V: charge? energy?", "bullet"),
               it("ans1", "Q doubles: 1800 µC", "eq"), it("ans2", "E × 4 (V squared)", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Plates + gap · Q = C V · E = ½ C V² · full → blocks DC", "good")])])

# =====================================================================
# cb-05  Charging a capacitor: why the current fades (General)
# =====================================================================
check(10e3 * 100e-6, 1.0); check(round(9 / 10e3 * 1e3, 1), 0.9); check(round(9 * (1 - math.exp(-1)), 2), 5.69)
check(round(100 * (1 - math.exp(-1))), 63); check(round(100 * (1 - math.exp(-5)), 1), 99.3)
TV = 2.0   # video seconds per time constant
def mini_chart(x0, y0, w, h, title, col, rising, start, show=None):
    pts = [(x0 + w * i / 60, y0 + h - h * ((1 - math.exp(-5 * i / 60)) if rising else math.exp(-5 * i / 60))) for i in range(61)]
    p = [wire((x0, y0), (x0, y0 + h), (x0 + w, y0 + h), w=3, color=MUTED, show=show), lab(x0 + w / 2, y0 - 16, title, 26, col, show=show),
         lcurve(pts, 5 * TV, start=start, color=col, show=show)]
    for k in (1, 5): p += [wire((x0 + w * k / 5, y0 + h), (x0 + w * k / 5, y0 + h + 10), w=3, color=MUTED, show=show), lab(x0 + w * k / 5, y0 + h + 34, f"{k}τ", 22, MUTED, show=show)]
    return p
def rc(start=None, discharge=False, charts=True, extra=()):
    f = "down" if discharge else "up"
    p = [wire((60, 60), (60, 320)) if discharge else comp("bat", (60, 60), (60, 320), "9 V"), wire((60, 60), (160, 60)), comp("R", (160, 60), (360, 60), "10 kΩ"),
         wire((360, 60), (460, 60), (460, 125)), wire((410, 125), (510, 125), w=10, color=INK), wire((410, 225), (510, 225), w=10, color=INK), wire((460, 225), (460, 320), (60, 320)),
         flow([(80, 60), (460, 60), (460, 121)], n=9, v=120, tau=TV, start=start, dir=-1 if discharge else 1, color=BAD, sign="+", r=11, loop=False),
         {"k": "hcharges", "x1": 420, "x2": 500, "yt": 150, "yb": 200, "n": 5, "f": f, "tau": TV, **({"start": start} if start is not None else {})},
         readout(680, 80, "V = {} V", 9, f=f, tau=TV, start=start, dec=1, label="capacitor voltage", size=28),
         readout(680, 220, "I = {} mA", 0.9, f="down", tau=TV, start=start, dec=2, label="current", size=28)]
    if charts: p += mini_chart(60, 400, 340, 130, "V rises" if not discharge else "V falls", ACC, not discharge, start) + mini_chart(480, 400, 340, 130, "I fades", BAD, False, start)
    return {"w": 860, "h": 590, "parts": p + list(extra)}
RC_WORK = {"w": 860, "h": 470, "parts": [rect(20, 20, 820, 90, "τ = R C = 10 kΩ × 100 µF = 1 s", SOFT, 34, ACC, show=0),
           rect(20, 140, 820, 90, "start: I = 9 V ÷ 10 kΩ = 0.9 mA", GREEN_BG, 34, GOOD, show=1),
           rect(20, 260, 820, 90, "after 1 s (1τ): 63% of 9 V ≈ 5.7 V", GREEN_BG, 34, GOOD, show=2),
           rect(20, 380, 820, 70, "after 5 s (5τ): ≈ 99%, practically full", SOFT, 30, ACC, show=3)]}
RC_TRY = {"w": 860, "h": 420, "parts": [rect(20, 20, 820, 90, "R: 10 kΩ → 20 kΩ · same C", SOFT, 36, INK),
          rect(20, 150, 820, 90, "τ = R C → 2 s", GREEN_BG, 34, GOOD, show=1), rect(20, 280, 820, 90, "charge time doubles (5τ = 10 s)", GREEN_BG, 34, GOOD, show=2)]}
check(20e3 * 100e-6, 2.0)
lesson(n=5, slug="charging-a-capacitor", kind="concept", screen="Charging a Capacitor",
  title="Charging a Capacitor: Why the Current Fades, and the RC Time Constant", topic="RC charging, current fading, the time constant tau equals RC, 63 percent and discharging",
  tags=["RC circuit", "time constant", "capacitor charging", "tau = RC", "capacitor discharge", "exponential", "63 percent", "circuit basics"],
  lines=[("hook", "Connect a capacitor to a battery through a resistor. At first the current rushes in. Then it slows, and slows, and fades away. Why?"),
         ("q", "Here's what we'll learn. Why the current fades, what the time constant means, and how long a capacitor takes to charge."),
         ("k1", "Here's key idea one. At the start, the capacitor is empty. It doesn't push back at all, so it acts like a plain wire."),
         ("k2", "So the first current is just the battery voltage over the resistor. As charge builds up, the capacitor pushes back, and the current shrinks."),
         ("k3", "Watch the meters. The capacitor's voltage climbs fast, then levels off. The current starts big, then fades toward zero."),
         ("k4", "Here's key idea two. The time constant, tau, equals R times C. After one tau, the capacitor is about sixty three percent full."),
         ("k5", "After five tau, it's about ninety nine percent full. That's practically done."),
         ("s1", "Let's try an example. Ten kilohms and one hundred microfarads give a time constant of one second."),
         ("s2", "With a nine volt supply, the starting current is nine volts over ten kilohms, which is zero point nine milliamps."),
         ("s3", "After one second, the capacitor reaches about sixty three percent of nine volts. That's about five point seven volts."),
         ("s4", "And after five seconds, it's practically full."),
         ("d1", "Now for discharging, the mirror image. Connect the full capacitor across the resistor. The voltage falls fast, then slowly, with the same time constant."),
         ("m1", "A common mistake: thinking the capacitor fills at a steady rate. It fills fastest at the start, then slower and slower."),
         ("try", "Now it's your turn. You double the resistance, keeping the same capacitor. What happens to the charging time?"),
         ("pause", PAUSE),
         ("ans1", "The time constant is R times C, so doubling R doubles tau, to two seconds."),
         ("ans2", "So the charging time doubles too. More resistance means a slower trickle of charge."),
         ("recap", "To recap: an empty capacitor acts like a wire, so the current starts big and fades. Tau equals R C. One tau is sixty three percent, five tau is full.")] + CTA(),
  scenes=[dict(from_="hook", section="WHAT WE'LL LEARN", diagram=rc(start=0, charts=False), items=[it("hook", "The current rushes in, then fades. Why?", "bullet"),
               it("q", "Why it fades · the time constant · how long", "note")]),
          dict(from_="k1", section="KEY IDEAS", head="Watch it charge", diagram=rc(start=2), items=[it("k1", "Empty capacitor = a plain wire", "bullet"),
               it("k2", "Start: I = V ÷ R · then it pushes back", "bullet"), it("k3", "V climbs and levels off · I fades to zero", "good")]),
          dict(from_="k4", section="KEY IDEAS", head="The time constant", diagram=rc(start=0, extra=[lab(680, 320, "1τ → 63% · 5τ → 99%", 28, GOOD, show=1)]), items=[
               it("k4", "τ = R × C · after 1τ: about 63% full", "eq"), it("k5", "After 5τ: about 99%, practically full", "good")]),
          dict(from_="s1", section="WORKED EXAMPLE", head="10 kΩ, 100 µF, 9 V", diagram=RC_WORK, items=[it("s1", "τ = 10 kΩ × 100 µF = 1 s", "eq"),
               it("s2", "I₀ = 9 V ÷ 10 kΩ = 0.9 mA", "eq"), it("s3", "After 1 s: ≈ 5.7 V", "answer"), it("s4", "After 5 s: practically full", "good")]),
          dict(from_="d1", section="KEY IDEAS", head="Discharging: the mirror image", diagram=rc(start=0, discharge=True), items=[
               it("d1", "Discharge: V falls fast, then slowly · same τ", "good")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Fills at a steady rate   ✓ fastest at first, then slower", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=RC_TRY, items=[it("try", "Double R, same C → charging time?", "bullet"),
               it("ans1", "τ = R C doubles → 2 s", "eq"), it("ans2", "Charging time doubles", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Empty = a wire · current fades · τ = R C · 1τ ≈ 63% · 5τ ≈ full", "good")])])

if __name__ == "__main__":
    for L in LESSONS:
        d = write(L)
        print(d.name, len(L["lines"]), "lines", sum(len(t.split()) for _, t in L["lines"]), "words")
