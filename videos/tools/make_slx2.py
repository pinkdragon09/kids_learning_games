"""Circuit Lab topic tutorials, part 2 (slx-10..24), same format as make_slx.py, with the moving-charge parts
(flow, readout) from make_cb.py. Topics were scope-checked against the 2027 Div B rules; all are Regional.

  slx-10 reading circuit diagrams           slx-18 potentiometers and rheostats
  slx-11 conductors, insulators, silicon     slx-19 breadboards (rows, rails, the shorted-resistor mistake)
  slx-12 the electric field                  slx-20 efficiency
  slx-13 unit chains: Q = It, W = QV, P = VI slx-21 switches as logic, the 3-way staircase light, relays
  slx-14 power three ways                    slx-22 from a truth table to a gate circuit
  slx-15 rank the bulbs                      slx-23 house wiring and breakers
  slx-16 the current divider                 slx-24 equivalent-resistance shortcuts
  slx-17 internal resistance

Batteries are drawn + end first (top), so the + plate is at the top and conventional current leaves it.
usage: make_slx2.py   (then: run_clc.py --pre slx 10 24, clcx_chapters.py slx)
"""
from make_hdx import it, check, wire, lab, rect, arrow, circ, INK, MUTED, ACC, GOOD, BAD, SOFT
from make_xpl import PAUSE, write
from make_xpl2 import dot, BLUE, GREY
from make_xpl3 import comp, box2, GREEN_BG, RED_BG, BLUE_BG
from make_slx import gate, lamp, CUR, GLOW, BRIGHT, YEL, ORG
from make_cb import flow, readout, meter

LESSONS = []
def lesson(**d): LESSONS.append(dict(d, pre="slx", event="circuit")); return d
def ok(x, y): check(round(x, 6), round(y, 6))
def tbl(x, y, rows, cw, ch, size=32, show=None): return {"k": "table", "at": [x, y], "rows": rows, "cw": cw, "ch": ch, "head": True, "size": size, **({"show": show} if show is not None else {})}
def H(d, k): d = dict(d); d["hide"] = k; return d
def S(d, k): d = dict(d); d["show"] = k; return d
def sw(a, b, open_=False, **kw): d = comp("sw", a, b, **kw); d["open"] = open_; return d

# =====================================================================
# slx-10  Reading circuit diagrams
# =====================================================================
def sym(meters):
  return {"w": 860, "h": 460, "parts": [
    comp("bat", (50, 100), (170, 100)), lab(110, 175, "battery", 28, INK), lab(110, 40, "+ is the long line", 22, BAD),
    comp("R", (250, 100), (390, 100)), lab(320, 175, "resistor", 28, INK),
    comp("bulb", (470, 100), (590, 100)), lab(530, 175, "bulb", 28, INK),
    sw((680, 100), (800, 100), True), lab(740, 175, "switch (open)", 28, INK),
    ] + ([meter(110, 330, "A"), lab(110, 410, "ammeter", 28, INK), meter(320, 330, "V"), lab(320, 410, "voltmeter", 28, INK),
    {"k": "ground", "at": [530, 290]}, lab(530, 410, "ground", 28, INK)] if meters else [])}
JUNC = {"w": 860, "h": 420, "parts": [
    wire((80, 200), (360, 200)), wire((220, 60), (220, 340)), dot(220, 200, 14), lab(220, 390, "dot: joined", 32, GOOD),
    wire((500, 200), (780, 200)), wire((640, 60), (640, 340)), lab(640, 390, "no dot: not joined", 32, BAD)]}
def sch(main=False, sw_at=None, off_at=None, extra=()):
    """Bulb A on the top wire; B (with a switch unless main) and C in parallel branches."""
    offA = off_at if main else None
    p = [circ(290, 110, 50, fill=GLOW, stroke=False, hide=offA), circ(520, 345, 50, fill=GLOW, stroke=False, hide=off_at),
         circ(720, 290, 50, fill=GLOW, stroke=False, hide=offA), comp("bat", (90, 110), (90, 470), "6 V")]
    if main: p += [wire((90, 110), (120, 110)), sw((120, 110), (200, 110), hide=sw_at), sw((120, 110), (200, 110), True, show=sw_at), wire((200, 110), (240, 110))]
    else: p += [wire((90, 110), (240, 110))]
    p += [comp("bulb", (240, 110), (340, 110)), wire((340, 110), (720, 110), (720, 250)), comp("bulb", (720, 250), (720, 330)), wire((720, 330), (720, 470), (90, 470)),
          wire((520, 110), (520, 170))]
    if main: p.append(wire((520, 170), (520, 250)))
    else: p += [sw((520, 170), (520, 250), hide=sw_at), sw((520, 170), (520, 250), True, show=sw_at)]
    p += [wire((520, 250), (520, 300)), comp("bulb", (520, 300), (520, 390)), wire((520, 390), (520, 470)), dot(520, 110, 12), dot(520, 470, 12),
          lab(290, 60, "A", 36, ACC), lab(470, 345, "B", 36, ACC, "right"), lab(770, 290, "C", 36, ACC, "left"),
          flow([(90, 470), (90, 110), (720, 110), (720, 470), (90, 470)], n=18, v=60, color=BAD, sign="+", r=10, hide=offA),
          flow([(520, 110), (520, 470)], n=5, v=60, color=BAD, sign="+", r=10, hide=off_at)]
    return {"w": 860, "h": 540, "parts": p + list(extra)}
lesson(n=10, slug="reading-circuit-diagrams", kind="concept", screen="Reading Circuit Diagrams",
  title="How to Read a Circuit Diagram: Symbols, Dots & Tracing", topic="schematic symbols, junction dots, and tracing which bulbs stay lit when a switch opens",
  tags=["circuit diagram", "schematic symbols", "circuit symbols", "reading schematics", "switch", "parallel circuit", "junction", "circuit basics"],
  lines=[("hook", "Every circuit diagram is a map. Once you can read the symbols, you can trace exactly where the current goes."),
         ("q", "Here's what we'll learn. The common symbols, how to tell joined wires from crossing wires, and how to trace a path."),
         ("k1", "Here's key idea one. A battery is a long line and a short line. The long line is the positive side."),
         ("k2", "A zigzag is a resistor. A circle with a cross is a bulb. A gap with a tilted line is an open switch."),
         ("k3", "Meters are circles with a letter. A means ammeter, and V means voltmeter. Ground looks like three shrinking lines."),
         ("k4", "Here's key idea two. Where wires join, we draw a dot. Wires that cross without a dot are not connected."),
         ("s1", "Let's try an example. Bulb A is in the main line. Bulbs B and C are in parallel branches. A switch sits in B's branch."),
         ("s2", "Trace the path from the plus side. Current flows through A, then splits between the two branches, and comes back together."),
         ("s3", "Now open the switch. B's branch is broken, so B goes out. But A and C are still on a closed loop, so they stay lit."),
         ("why", "Why does this work? Current needs a complete loop. Any bulb on a loop that's still closed stays on."),
         ("m1", "A common mistake: thinking crossing wires are connected. Without a dot, they just pass over each other, like a bridge over a road."),
         ("try", "Now it's your turn. Move the switch into the main line, right next to the battery. Open it. Which bulbs stay lit?"),
         ("pause", PAUSE),
         ("ans1", "None of them. The main line carries all the current, so opening it breaks every loop."),
         ("ans2", "A switch in the main line controls everything. A switch in a branch controls only that branch."),
         ("recap", "To recap: learn the symbols, look for dots at junctions, and trace loops from plus to minus. A bulb is lit only on a closed loop.")] + CUR(),
  scenes=[dict(from_="hook", section="WHAT WE'LL LEARN", diagram=sch(), items=[it("hook", "A circuit diagram is a map of the current", "bullet"),
               it("q", "Symbols · junction dots · tracing a path", "note")]),
          dict(from_="k1", section="KEY IDEAS", head="The symbols", diagram=sym(False), items=[it("k1", "Battery: long line = +", "bullet"),
               it("k2", "Resistor · bulb · switch · ammeter A · voltmeter V · ground", "bullet")]),
          dict(from_="k3", section="KEY IDEAS", head="Meters and ground", diagram=sym(True), items=[it("k3", "Meters: a circle with a letter", "bullet"),
               it("k4", "Dot = joined · no dot = not joined", "good")]),
          dict(from_="s1", section="WORKED EXAMPLE", head="Open the branch switch", diagram=sch(sw_at=2, off_at=2), items=[
               it("s1", "A in the main line · B and C in branches", "bullet"), it("s2", "Trace: + → A → split → rejoin → −", "bullet"),
               it("s3", "Open B's switch → B off · A and C stay lit", "answer")]),
          dict(from_="why", section="WHY IT WORKS", items=[it("why", "A bulb lights only on a complete, closed loop", "good")]),
          dict(from_="m1", section="COMMON MISTAKE", diagram=JUNC, items=[it("m1", "✗ Crossing wires are joined   ✓ only with a dot", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=sch(main=True, sw_at=1, off_at=1), items=[
               it("try", "Switch in the main line, opened → which bulbs stay lit?", "bullet"),
               it("ans1", "None: every loop is broken", "answer"), it("ans2", "Main switch controls all · branch switch controls its branch", "good")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Learn the symbols · dot = joined · a bulb lights only on a closed loop", "good")])])

# =====================================================================
# slx-11  Conductors, insulators, and silicon
# =====================================================================
def atoms(free, show=None):
    p = [rect(60, 60, 740, 260, None, "#f3e3cf" if free else "#e6eef9", show=show)]
    for r in range(3):
        for c in range(7): p.append(circ(130 + c * 100, 110 + r * 80, 22, fill="#c9b8e8", stroke=False, show=show))
    if free:
        for y in (150, 230): p.append(flow([(70, y), (790, y)], n=9, v=70, color=BLUE, sign="−", r=11, show=show))
    else:
        for r in range(3):
            for c in range(7): p.append(dot(130 + c * 100 + 30, 110 + r * 80 - 18, 9, BLUE, show=show))
    p.append(lab(430, 365, "metal: free electrons drift" if free else "insulator: electrons held tight", 32, GOOD if free else BAD, show=show))
    return p
def tester(name, fill, lit, show=None, glow="on"):
    p = []
    if lit: p.append(circ(350, 110, 66 if glow == "bright" else 46, fill=BRIGHT if glow == "bright" else GLOW, stroke=False, show=show))
    p += [comp("bat", (90, 110), (90, 470), "3 V"), wire((90, 110), (300, 110)), comp("bulb", (300, 110), (400, 110)), wire((400, 110), (600, 110), (600, 215)),
          wire((90, 470), (600, 470), (600, 385)), dot(600, 215, 10, INK), dot(600, 385, 10, INK), rect(500, 220, 200, 160, name, fill, 30, INK, show=show)]
    if lit: p.append(flow([(90, 470), (90, 110), (600, 110), (600, 470), (90, 470)], n=14, v=50 if glow == "bright" else 25, color=BAD, sign="+", r=10, show=show))
    return p
TEST = {"w": 860, "h": 540, "parts": tester("copper key", "#f2c08a", True, glow="bright") + [lab(430, 520, "bright: a good conductor", 30, GOOD)]}
RESULTS = {"w": 860, "h": 470, "parts": [rect(20, 20, 820, 80, "copper key · aluminum foil: BRIGHT", GREEN_BG, 32, GOOD, show=0),
           rect(20, 130, 820, 80, "pencil graphite: DIM", YEL, 32, INK, show=1), rect(20, 240, 820, 80, "rubber eraser · glass: OFF", RED_BG, 32, BAD, show=1),
           lab(430, 400, "conductors · in between · insulators", 30, MUTED, show=1)]}
COND_TRY = {"w": 860, "h": 470, "parts": [rect(20, 20, 400, 90, "salt water", SOFT, 32, INK), rect(440, 20, 400, 90, "steel nail", SOFT, 32, INK),
            rect(20, 140, 400, 90, "dry wood", SOFT, 32, INK), rect(440, 140, 400, 90, "plastic ruler", SOFT, 32, INK),
            rect(20, 280, 820, 80, "lights: steel nail (bright), salt water (dim)", GREEN_BG, 30, GOOD, show=1),
            rect(20, 380, 820, 80, "stays dark: dry wood, plastic ruler", RED_BG, 30, BAD, show=2)]}
lesson(n=11, slug="conductors-insulators", kind="concept", screen="Conductors and Insulators",
  title="Conductors vs Insulators: Why Wires Are Copper in Plastic", topic="conductors, insulators, free electrons, a continuity tester, and where silicon fits",
  tags=["conductors", "insulators", "free electrons", "semiconductor", "silicon", "continuity tester", "copper wire", "circuit basics"],
  lines=[("hook", "Why are wires made of copper, wrapped in plastic? Because copper lets charge flow easily, and plastic almost stops it."),
         ("q", "Here's what we'll learn. What makes a conductor, what makes an insulator, and how to test any material with a battery and a bulb."),
         ("k1", "Here's key idea one. In a metal, some electrons aren't tied to any one atom. These free electrons can drift through the whole metal."),
         ("k2", "Push them with a battery, and they flow. That's why metals like copper, silver, and aluminum are good conductors."),
         ("k3", "Here's key idea two. In an insulator, like rubber, glass, or plastic, every electron is held tightly. Almost no charge can move."),
         ("k4", "Silicon is in between. It's the material that diodes and LEDs are made from."),
         ("s1", "Let's try an example. A tester has a battery, a bulb, and two metal clips. Touch the clips to a material and watch the bulb."),
         ("s2", "A copper key and aluminum foil light the bulb brightly. They are good conductors."),
         ("s3", "Pencil graphite lights it dimly. It conducts, but with more resistance. A rubber eraser and glass don't light it at all."),
         ("why", "Why it matters: a wire needs a conductor inside and an insulator outside. The copper carries the current, and the plastic keeps it off your hands."),
         ("m1", "A common mistake: thinking all water is a good conductor. Pure water conducts very poorly. The dissolved salts are what carry the charge."),
         ("try", "Now it's your turn. Which of these light the tester bulb? Salt water, a steel nail, dry wood, and a plastic ruler."),
         ("pause", PAUSE),
         ("ans1", "The steel nail lights it brightly, because steel is a metal. Salt water lights it dimly, because its dissolved salts carry charge."),
         ("ans2", "Dry wood and the plastic ruler are insulators, so the bulb stays dark."),
         ("recap", "To recap: conductors have charges that are free to move. Insulators hold their electrons tight. Silicon sits in between.")] + CUR(),
  scenes=[dict(from_="hook", section="WHAT WE'LL LEARN", diagram=TEST, items=[it("hook", "Copper inside · plastic outside. Why?", "bullet"),
               it("q", "Conductors · insulators · testing materials", "note")]),
          dict(from_="k1", section="KEY IDEAS", head="Free electrons", diagram={"w": 860, "h": 400, "parts": atoms(True)}, items=[
               it("k1", "Metals have free electrons", "bullet"), it("k2", "A battery pushes them → current flows", "good")]),
          dict(from_="k3", section="KEY IDEAS", head="Held tight", diagram={"w": 860, "h": 400, "parts": atoms(False)}, items=[
               it("k3", "Insulators: rubber, glass, plastic · electrons held tight", "bullet"), it("k4", "Silicon: in between · diodes and LEDs", "note")]),
          dict(from_="s1", section="WORKED EXAMPLE", head="The tester", diagram=RESULTS, items=[it("s1", "Battery + bulb + two clips", "bullet"),
               it("s2", "Copper, aluminum → bright", "good"), it("s3", "Graphite → dim · rubber, glass → off", "answer")]),
          dict(from_="why", section="WHY IT MATTERS", items=[it("why", "Wire = copper conductor inside + plastic insulator outside", "good")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ All water conducts well   ✓ pure water barely · the salts carry charge", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=COND_TRY, items=[it("try", "Salt water · steel nail · dry wood · plastic ruler → which light it?", "bullet"),
               it("ans1", "Steel nail (bright) · salt water (dim)", "answer"), it("ans2", "Dry wood, plastic: insulators", "good")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Conductors: free charges · insulators: held tight · silicon: in between", "good")])])

# =====================================================================
# slx-12  The electric field
# =====================================================================
ok(0.006 / 2e-6, 3000); ok(4e-6 * 5000, 0.02)
import math
def radial(x, y, inward=False, r1=70, r2=230, n=8, show=None):
    p = []
    for i in range(n):
        a = 2 * math.pi * i / n; c, s = math.cos(a), math.sin(a)
        A, B = (x + c * r1, y + s * r1), (x + c * r2, y + s * r2)
        p.append(arrow(B if inward else A, A if inward else B, ACC, show=show))
    return p
FIELD_P = {"w": 860, "h": 540, "parts": radial(230, 260, r2=190) + [{"k": "q", "at": [230, 260], "sign": "+", "r": 46},
           lab(230, 510, "away from +", 30, ACC, show=0)] + radial(660, 260, True, 60, 170, show=1) +
           [{"k": "q", "at": [660, 260], "sign": "-", "r": 40, "show": 1}, lab(660, 510, "toward −", 30, ACC, show=1)]}
STRONG = {"w": 860, "h": 540, "parts": radial(280, 270, n=12, r2=240) + [{"k": "q", "at": [280, 270], "sign": "+", "r": 46},
          lab(560, 220, "near: lines crowded → strong", 28, GOOD, "left"), lab(560, 320, "far: lines spread → weak", 28, BAD, "left")]}
def test_charge(show_neg=None, F="0.006 N"):
    return {"w": 860, "h": 480, "parts": radial(200, 240, r2=190) + [{"k": "q", "at": [200, 240], "sign": "+", "r": 46},
            {"k": "q", "at": [560, 240], "sign": "+", "r": 26, "label": "2 µC"}, arrow((590, 240), (780, 240), GOOD, label=F),
            {"k": "q", "at": [560, 400], "sign": "-", "r": 26, "show": show_neg}, arrow((530, 400), (380, 400), BAD, show=show_neg),
            lab(470, 450, "negative: pushed the other way", 24, BAD, show=show_neg)]}
lesson(n=12, slug="electric-field", kind="concept", screen="The Electric Field",
  title="The Electric Field: Field Lines and E = F/q, Step by Step", topic="electric fields, field lines, field strength as force per coulomb, and the force on negative charges",
  tags=["electric field", "field lines", "E = F/q", "newtons per coulomb", "electric force", "test charge", "electrostatics", "Coulomb"],
  lines=[("hook", "Two charges push or pull without touching. How does one charge know the other is there? It feels the electric field."),
         ("q", "Here's what we'll learn. What an electric field is, how to draw field lines, and how to find the field's strength."),
         ("k1", "Here's key idea one. Every charge fills the space around it with an electric field. Another charge placed there feels a force."),
         ("k2", "We draw field lines to show it. They point away from positive charges, and toward negative charges."),
         ("k3", "Where the lines are crowded, the field is strong. Farther away, they spread out, and the field gets weaker."),
         ("k4", "Here's key idea two. Field strength is the force on each coulomb of charge. E equals F divided by q, in newtons per coulomb."),
         ("s1", "Let's try an example. A small test charge of two microcoulombs feels a force of zero point zero zero six newtons."),
         ("s2", "Divide the force by the charge. Zero point zero zero six, over two millionths, is three thousand newtons per coulomb."),
         ("s3", "The field points the same way as the force on a positive charge. A negative charge is pushed the opposite way."),
         ("why", "Why does this work? The field tells you the force on each coulomb. Multiply by any charge, and you get the force on that charge."),
         ("m1", "A common mistake: thinking the field depends on the test charge. Double the test charge, and the force doubles, but the field stays the same."),
         ("try", "Now it's your turn. A field is five thousand newtons per coulomb. What force acts on a four microcoulomb charge?"),
         ("pause", PAUSE),
         ("ans1", "The force is the charge times the field. Four millionths times five thousand is zero point zero two newtons."),
         ("ans2", "If the charge were negative, the force would be the same size, but pointing opposite to the field."),
         ("recap", "To recap: field lines point away from positive and toward negative. Crowded lines mean a strong field. E equals F over q.")] + CUR(),
  scenes=[dict(from_="hook", section="WHAT WE'LL LEARN", diagram=FIELD_P, items=[it("hook", "Charges push and pull without touching", "bullet"),
               it("q", "Fields · field lines · field strength", "note")]),
          dict(from_="k1", section="KEY IDEAS", head="Field lines", diagram=FIELD_P, items=[it("k1", "A charge fills space with a field", "bullet"),
               it("k2", "Lines point away from + and toward −", "good")]),
          dict(from_="k3", section="KEY IDEAS", head="Strong and weak", diagram=STRONG, items=[it("k3", "Crowded lines = strong field", "bullet"),
               it("k4", "E = F ÷ q (newtons per coulomb)", "eq")]),
          dict(from_="s1", section="WORKED EXAMPLE", head="E = F ÷ q", diagram=test_charge(show_neg=2), items=[it("s1", "q = 2 µC · F = 0.006 N", "bullet"),
               it("s2", "E = 0.006 ÷ 0.000002 = 3000 N/C", "answer"), it("s3", "Negative charge: force opposite the field", "good")]),
          dict(from_="why", section="WHY IT WORKS", items=[it("why", "Field = force per coulomb · F = q × E for any charge", "good")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Bigger test charge → bigger field   ✓ bigger force, same field", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, items=[it("try", "E = 5000 N/C · q = 4 µC → force?", "bullet"),
               it("ans1", "F = q × E = 0.000004 × 5000 = 0.02 N", "answer"), it("ans2", "Negative charge: same size, opposite direction", "good")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Lines: away from +, toward − · crowded = strong · E = F ÷ q", "good")])])

# =====================================================================
# slx-13  Unit chains: Q = I t, W = Q V, P = V I
# =====================================================================
ok(5 * 600, 3000); ok(3000 * 12, 36000); ok(12 * 5, 60); ok(60 * 600, 36000)
ok(0.2 * 300, 60); ok(60 * 9, 540); ok(9 * 0.2, 1.8); ok(1.8 * 300, 540)
HEAD = {"w": 860, "h": 560, "parts": [circ(430, 110, 54, fill=BRIGHT, stroke=False), comp("bat", (90, 110), (90, 470), "12 V"), wire((90, 110), (380, 110)),
        comp("bulb", (380, 110), (480, 110)), wire((480, 110), (790, 110), (790, 470), (90, 470)),
        flow([(90, 470), (90, 110), (790, 110), (790, 470), (90, 470)], n=18, v=70, color=BAD, sign="+", r=10),
        readout(250, 300, "{} A", 5, dec=1, label="current", size=30), readout(610, 300, "{} s", 600, f="lin", dur=8, dec=0, label="time (sped up)", size=30),
        readout(430, 410, "{} C", 3000, f="lin", dur=8, dec=0, label="charge passed", size=34)]}
CHAIN = {"w": 860, "h": 470, "parts": [rect(20, 20, 820, 90, "Q = I × t   (coulombs)", SOFT, 36, ACC, show=0),
         rect(20, 140, 820, 90, "W = Q × V   (joules)", SOFT, 36, ACC, show=1), rect(20, 260, 820, 90, "P = V × I   (watts)", SOFT, 36, ACC, show=2),
         lab(430, 410, "a volt is a joule per coulomb · a watt is a joule per second", 26, MUTED, show=2)]}
CH_WORK = {"w": 860, "h": 480, "parts": [rect(20, 20, 820, 86, "10 min = 600 s · Q = 5 × 600 = 3000 C", SOFT, 32, ACC, show=0),
           rect(20, 130, 820, 86, "W = 3000 × 12 = 36,000 J", SOFT, 32, ACC, show=1), rect(20, 240, 820, 86, "P = 12 × 5 = 60 W", SOFT, 32, ACC, show=2),
           rect(20, 360, 820, 86, "check: 60 W × 600 s = 36,000 J ✓", GREEN_BG, 32, GOOD, show=3)]}
CH_TRY = {"w": 860, "h": 480, "parts": [rect(20, 20, 820, 86, "9 V · 0.2 A · 5 min", SOFT, 34, INK),
          rect(20, 140, 820, 86, "300 s · Q = 60 C · W = 540 J", GREEN_BG, 32, GOOD, show=1), rect(20, 260, 820, 86, "P = 1.8 W · 1.8 × 300 = 540 J ✓", GREEN_BG, 32, GOOD, show=2)]}
lesson(n=13, slug="unit-chains", kind="problem", screen="Charge, Energy and Power in One Chain",
  title="Q = It, W = QV, P = VI: Charge, Energy & Power Chained", topic="linking current, charge, voltage, energy and power in one chained problem",
  tags=["charge", "Q = It", "W = QV", "P = VI", "joules", "coulombs", "watts", "unit conversion"],
  lines=[("hook", "Current, charge, voltage, energy, power. Five quantities, and they all link together. Learn the links, and big problems become easy chains."),
         ("q", "Here's our challenge. A twelve volt car headlight draws five amps for ten minutes. Find the charge, the energy, and the power."),
         ("strat1", "Here is our strategy. Change the time to seconds. Then use three links: charge, then energy, then power."),
         ("k1", "Here's key concept one. Current is charge per second. So charge equals current times time, in coulombs."),
         ("k2", "Here's key concept two. Voltage is energy per coulomb. So energy equals charge times voltage, in joules."),
         ("k3", "Here's key concept three. Power is energy per second. So power equals voltage times current, in watts."),
         ("s1", "Let's start with step one. Ten minutes is six hundred seconds. Five amps times six hundred seconds is three thousand coulombs."),
         ("s2", "Now for step two. Three thousand coulombs, times twelve volts, is thirty six thousand joules of energy."),
         ("s3", "Now for step three. Twelve volts times five amps is sixty watts."),
         ("s4", "Check it. Sixty watts for six hundred seconds is thirty six thousand joules. The chain agrees with itself!"),
         ("why", "Why does this work? Every unit is built from the others. A volt is a joule per coulomb, and a watt is a joule per second."),
         ("m1", "A common mistake: using minutes instead of seconds. Amps are coulombs per second, so time must be in seconds."),
         ("try", "Now it's your turn. A nine volt toy draws zero point two amps for five minutes. Find the charge, the energy, and the power."),
         ("pause", PAUSE),
         ("ans1", "Five minutes is three hundred seconds. Zero point two times three hundred is sixty coulombs. Sixty times nine is five hundred forty joules."),
         ("ans2", "The power is nine times zero point two, which is one point eight watts. And one point eight times three hundred is five hundred forty. It checks!"),
         ("recap", "To recap: charge is current times time. Energy is charge times voltage. Power is voltage times current. Always use seconds.")] + CUR(),
  scenes=[dict(from_="hook", section="THE CHALLENGE", diagram=HEAD, items=[it("hook", "Current · charge · voltage · energy · power: all linked", "bullet"),
               it("q", "12 V headlight · 5 A · 10 min → charge, energy, power?", "note")]),
          dict(from_="strat1", section="STRATEGY", items=[it("strat1", "Minutes → seconds · then charge → energy → power", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", head="Three links", diagram=CHAIN, items=[it("k1", "Q = I × t", "eq"), it("k2", "W = Q × V", "eq"), it("k3", "P = V × I", "eq")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Follow the chain", diagram=CH_WORK, items=[it("s1", "Q = 5 A × 600 s = 3000 C", "eq"),
               it("s2", "W = 3000 C × 12 V = 36,000 J", "eq"), it("s3", "P = 12 V × 5 A = 60 W", "eq"), it("s4", "Check: 60 × 600 = 36,000 J", "answer")]),
          dict(from_="why", section="WHY IT WORKS", items=[it("why", "1 V = 1 J per C · 1 W = 1 J per s", "good")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ 5 A × 10 min   ✓ 5 A × 600 s", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=CH_TRY, items=[it("try", "9 V toy · 0.2 A · 5 min → Q, W, P?", "bullet"),
               it("ans1", "Q = 60 C · W = 540 J", "eq"), it("ans2", "P = 1.8 W · check 540 J", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Q = I t · W = Q V · P = V I · always seconds", "good")])])

# =====================================================================
# slx-14  Power three ways
# =====================================================================
ok(12 / 6, 2); ok(12 * 2, 24); ok(2 ** 2 * 6, 24); ok(12 ** 2 / 6, 24); ok(3 ** 2 * 4, 36); ok(120 ** 2 / 240, 60)
HEATER = {"w": 860, "h": 560, "parts": [comp("bat", (90, 110), (90, 470), "12 V"), wire((90, 110), (300, 110)), comp("R", (300, 110), (560, 110), "6 Ω heater"),
          wire((560, 110), (790, 110), (790, 470), (90, 470)), flow([(90, 470), (90, 110), (790, 110), (790, 470), (90, 470)], n=18, v=60, color=BAD, sign="+", r=10),
          readout(430, 300, "{} A", 2, dec=1, label="current", size=34, show=0), readout(430, 420, "{} W", 24, dec=0, label="power", size=34, color="#ffb3a0", show=1)]}
TRIANGLE = {"w": 860, "h": 470, "parts": [lab(20, 40, "you know …", 28, MUTED, "left"),
            *box2(20, 70, 260, 170, "V and I", "P = V × I", SOFT, ACC, show=0, size=32), *box2(300, 70, 260, 170, "I and R", "P = I² × R", GREEN_BG, GOOD, show=1, size=32),
            *box2(580, 70, 260, 170, "V and R", "P = V² ÷ R", BLUE_BG, ACC, show=2, size=32),
            lab(430, 330, "Ohm's law (V = I × R) turns one into the others", 28, MUTED, show=2)]}
PW_WORK = {"w": 860, "h": 480, "parts": [rect(20, 20, 820, 86, "I = 12 ÷ 6 = 2 A", SOFT, 34, ACC, show=0),
           rect(20, 130, 820, 86, "V × I = 12 × 2 = 24 W", GREEN_BG, 34, GOOD, show=1), rect(20, 240, 820, 86, "I² × R = 4 × 6 = 24 W", GREEN_BG, 34, GOOD, show=2),
           rect(20, 350, 820, 86, "V² ÷ R = 144 ÷ 6 = 24 W", GREEN_BG, 34, GOOD, show=3)]}
PW_TRY = {"w": 860, "h": 420, "parts": [rect(20, 20, 400, 110, "3 A · 4 Ω", SOFT, 36, INK), rect(440, 20, 400, 110, "120 V · 240 Ω", SOFT, 36, INK),
          rect(20, 170, 820, 90, "I² × R = 9 × 4 = 36 W", GREEN_BG, 32, GOOD, show=1), rect(20, 290, 820, 90, "V² ÷ R = 14,400 ÷ 240 = 60 W", GREEN_BG, 32, GOOD, show=2)]}
lesson(n=14, slug="power-three-ways", kind="problem", screen="Power Three Ways",
  title="Electric Power Three Ways: P = VI, I²R or V²/R?", topic="three forms of the power formula and choosing the one that fits what you know",
  tags=["electric power", "P = VI", "I squared R", "V squared over R", "watts", "Ohm's law", "heater", "power formula"],
  lines=[("hook", "There are three formulas for electric power. Pick the right one, and the problem takes one step instead of three."),
         ("q", "Here's our challenge. A six ohm heater runs on twelve volts. Find its power three different ways, and see that they agree."),
         ("strat1", "Here is our strategy. Find the current with Ohm's law. Then try all three power formulas."),
         ("k1", "Here's key concept one. Power is voltage times current. That's the basic formula."),
         ("k2", "Here's key concept two. Ohm's law says voltage is current times resistance. Swap that in, and power becomes current squared times resistance."),
         ("k3", "Or swap in current equals voltage over resistance. Then power becomes voltage squared over resistance."),
         ("s1", "Let's start with step one. Twelve volts over six ohms is two amps."),
         ("s2", "Now for step two. Volts times amps. Twelve times two is twenty four watts."),
         ("s3", "Current squared times resistance. Two squared is four, and four times six is twenty four watts."),
         ("s4", "Voltage squared over resistance. One hundred forty four over six is twenty four watts. All three agree!"),
         ("why", "Why does this work? They're really the same formula, written with different pieces. Use the one that matches what you already know."),
         ("m1", "A common mistake: forgetting to square. Current squared times resistance means multiply the current by itself first."),
         ("try", "Now it's your turn. Three amps flow through a four ohm resistor. And one hundred twenty volts sits across two hundred forty ohms. Find each power."),
         ("pause", PAUSE),
         ("ans1", "You know current and resistance, so use current squared times resistance. Three squared is nine, times four is thirty six watts."),
         ("ans2", "You know voltage and resistance, so use voltage squared over resistance. Fourteen thousand four hundred over two hundred forty is sixty watts."),
         ("recap", "To recap: power is V times I, or I squared R, or V squared over R. Pick the one that uses what you know.")] + CUR(),
  scenes=[dict(from_="hook", section="THE CHALLENGE", diagram=HEATER, items=[it("hook", "Three power formulas: pick the right one", "bullet"),
               it("q", "6 Ω heater on 12 V → power, three ways", "note")]),
          dict(from_="strat1", section="STRATEGY", items=[it("strat1", "Ohm's law for I · then try all three formulas", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", head="Which formula?", diagram=TRIANGLE, items=[it("k1", "P = V × I", "eq"),
               it("k2", "V = I R → P = I² × R", "eq"), it("k3", "I = V ÷ R → P = V² ÷ R", "eq")]),
          dict(from_="s1", section="WORKED SOLUTION", head="All three agree", diagram=PW_WORK, items=[it("s1", "I = 12 ÷ 6 = 2 A", "eq"),
               it("s2", "V × I = 24 W", "eq"), it("s3", "I² R = 24 W", "eq"), it("s4", "V² ÷ R = 24 W ✓", "answer")]),
          dict(from_="why", section="WHY IT WORKS", items=[it("why", "One formula, three disguises · use what you know", "good")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ I × R = 2 × 6 = 12 W   ✓ I² × R = 4 × 6 = 24 W", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=PW_TRY, items=[it("try", "3 A through 4 Ω · 120 V across 240 Ω → power?", "bullet"),
               it("ans1", "36 W (I² R)", "eq"), it("ans2", "60 W (V² ÷ R)", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "P = V I = I² R = V² ÷ R · use what you know", "good")])])

# =====================================================================
# slx-15  Rank the bulbs
# =====================================================================
R = 3; Rt = R + R / 2; I = 6 / Rt; ok(I * R, 4); ok(I / 2 * R, 2); ok((4 ** 2 / R) / (2 ** 2 / R), 4); ok(6 / 2, 3)
def rank(removed_at=None, extra=()):
    """A on the top wire; B and C in parallel on the right. C removed (and A dims, B brightens) at removed_at."""
    p = [circ(300, 110, 66, fill=BRIGHT, stroke=False, hide=removed_at), circ(300, 110, 48, fill=GLOW, stroke=False, show=removed_at),
         circ(560, 290, 40, fill=GLOW, stroke=False, hide=removed_at), circ(560, 290, 48, fill=GLOW, stroke=False, show=removed_at),
         circ(760, 290, 40, fill=GLOW, stroke=False, hide=removed_at),
         comp("bat", (90, 110), (90, 470), "6 V"), wire((90, 110), (250, 110)), comp("bulb", (250, 110), (350, 110)), wire((350, 110), (760, 110), (760, 240)),
         wire((560, 110), (560, 240)), comp("bulb", (560, 240), (560, 340)), wire((560, 340), (560, 470)),
         comp("bulb", (760, 240), (760, 340), hide=removed_at), wire((760, 340), (760, 470), (90, 470)), dot(560, 110, 12), dot(560, 470, 12),
         lab(300, 50, "A", 36, ACC), lab(510, 290, "B", 36, ACC, "right"), lab(810, 290, "C", 36, ACC, "left", hide=removed_at),
         *([lab(810, 290, "removed", 26, BAD, "left", show=removed_at)] if removed_at is not None else []),
         flow([(90, 470), (90, 110), (560, 110), (560, 470), (90, 470)], n=14, v=70, color=BAD, sign="+", r=10, hide=removed_at),
         flow([(560, 110), (760, 110), (760, 470), (560, 470)], n=6, v=35, color=BAD, sign="+", r=10, hide=removed_at),
         flow([(90, 470), (90, 110), (560, 110), (560, 470), (90, 470)], n=14, v=50, color=BAD, sign="+", r=10, show=removed_at)]
    return {"w": 860, "h": 540, "parts": p + list(extra)}
def rank_try(show=None):
    p = [circ(560, 290, 66, fill=BRIGHT, stroke=False, show=show), circ(760, 200, 40, fill=GLOW, stroke=False, show=show), circ(760, 380, 40, fill=GLOW, stroke=False, show=show),
         comp("bat", (90, 110), (90, 470), "6 V"), wire((90, 110), (760, 110), (760, 150)), wire((560, 110), (560, 240)), comp("bulb", (560, 240), (560, 340)),
         wire((560, 340), (560, 470)), comp("bulb", (760, 150), (760, 250)), wire((760, 250), (760, 330)), comp("bulb", (760, 330), (760, 430)), wire((760, 430), (760, 470), (90, 470)),
         dot(560, 110, 12), dot(560, 470, 12), lab(510, 290, "A", 36, ACC, "right"), lab(810, 200, "B", 36, ACC, "left"), lab(810, 380, "C", 36, ACC, "left"),
         lab(560, 520, "A: 6 V", 28, GOOD, show=show), lab(760, 520, "B, C: 3 V each", 28, GOOD, show=show)]
    return {"w": 860, "h": 540, "parts": p}
lesson(n=15, slug="rank-the-bulbs", kind="problem", screen="Rank the Bulbs",
  title="Rank the Bulbs: Which Glows Brightest? Follow the Current", topic="ranking identical bulbs in series and parallel by brightness, and removing a bulb",
  tags=["bulb brightness", "rank the bulbs", "series and parallel", "power", "current", "identical bulbs", "circuit puzzle", "voltage"],
  lines=[("hook", "Three identical bulbs, one battery. Which bulb glows brightest? You can rank them by following the current."),
         ("q", "Bulb A is in series with bulbs B and C, which are in parallel. Rank their brightness. Then, what happens when C is removed?"),
         ("strat1", "Here is our strategy. Brightness depends on power. Follow the current. All of it goes through A, then it splits between B and C."),
         ("k1", "Here's key concept one. Identical bulbs with the same current, or the same voltage, glow equally bright."),
         ("k2", "Here's key concept two. Power grows with the square of the current. Double the current, and the bulb uses four times the power."),
         ("s1", "Let's start with step one. All the current flows through A. At the junction, it splits evenly, so B and C each get half."),
         ("s2", "So A has twice the current of B, and four times the power. A is brightest. B and C tie."),
         ("s3", "With a six volt battery, A gets four volts, and B and C get two volts each."),
         ("s4", "Now for step two. Remove C. Now A and B are simply in series, so they share six volts evenly, three volts each."),
         ("s5", "A drops from four volts to three, so it dims. B rises from two volts to three, so it gets brighter."),
         ("why", "Why does this work? Removing C raises the total resistance. Less current flows through A, so more of the voltage is left for B."),
         ("m1", "A common mistake: thinking the bulb closest to the battery is always brightest. Position doesn't matter. Only the current through it does."),
         ("try", "Now it's your turn. Bulb A is in parallel with bulbs B and C, which are in series. Rank the three bulbs."),
         ("pause", PAUSE),
         ("ans1", "A gets the full six volts by itself. B and C share six volts, so each gets three."),
         ("ans2", "A has twice the voltage, so four times the power. A is brightest, and B and C tie."),
         ("recap", "To recap: follow the current. Power goes with the square of current or voltage. Removing a parallel bulb changes everyone else.")] + CUR(),
  scenes=[dict(from_="hook", section="THE CHALLENGE", diagram=rank(), items=[it("hook", "Three identical bulbs: which is brightest?", "bullet"),
               it("q", "A in series with B || C · rank them · then remove C", "note")]),
          dict(from_="strat1", section="STRATEGY", items=[it("strat1", "Brightness = power · follow the current", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", items=[it("k1", "Same current (or voltage) → same brightness", "bullet"),
               it("k2", "Power grows with current² · double I → 4× power", "good")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Rank, then remove C", diagram=rank(removed_at=3, extra=[
               lab(300, 200, "4 V", 30, GOOD, show=2, hide=3), lab(600, 420, "2 V", 30, GOOD, "left", show=2, hide=3), lab(300, 200, "3 V", 30, BAD, show=4), lab(600, 420, "3 V", 30, BAD, "left", show=4)]), items=[
               it("s1", "All current through A · B and C split it", "bullet"), it("s2", "A: 2× current, 4× power → A > B = C", "answer"),
               it("s3", "A: 4 V · B, C: 2 V each", "eq"), it("s4", "Remove C → A and B in series: 3 V each", "eq"), it("s5", "A dims (4 → 3 V) · B brightens (2 → 3 V)", "good")]),
          dict(from_="why", section="WHY IT WORKS", items=[it("why", "Remove C → more resistance → less current through A → more voltage for B", "good")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Closest to the battery = brightest   ✓ only the current matters", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=rank_try(show=1), items=[it("try", "A in parallel with (B and C in series) → rank", "bullet"),
               it("ans1", "A: 6 V · B, C: 3 V each", "eq"), it("ans2", "A brightest (4× power) · B = C", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Follow the current · power grows with I² or V² · removing a bulb changes the rest", "good")])])

# =====================================================================
# slx-16  The current divider
# =====================================================================
ok(12 / 3, 4); ok(12 / 6, 2); ok(6 * 6 / 9, 4); ok(9 * 4 / 6, 6); ok(9 * 2 / 6, 3); ok(6 * 2, 12); ok(3 * 4, 12)
def divider2(R1, R2, I1, I2, V="12 V", show_i=None, extra=()):
    p = [comp("bat", (90, 110), (90, 470), V), wire((90, 110), (720, 110)), wire((90, 470), (720, 470)),
         comp("R", (420, 110), (420, 470), f"{R1} Ω"), comp("R", (720, 110), (720, 470), f"{R2} Ω"), dot(420, 110, 12), dot(420, 470, 12),
         flow([(90, 470), (90, 110), (420, 110)], n=8, v=25 * (I1 + I2) / 2, color=BAD, sign="+", r=10, loop=False),
         flow([(420, 110), (420, 470)], n=7, v=25 * I1, color=BAD, sign="+", r=10, loop=False),
         flow([(420, 110), (720, 110), (720, 470), (420, 470)], n=12, v=25 * I2, color=BAD, sign="+", r=10, loop=False),
         flow([(420, 470), (90, 470)], n=6, v=25 * (I1 + I2) / 2, color=BAD, sign="+", r=10, loop=False),
         readout(530, 380, f"{I1:g} A", 0, size=32, show=show_i[0] if show_i else None), readout(830, 380, f"{I2:g} A", 0, size=32, show=show_i[1] if show_i else None)]
    return {"w": 900, "h": 540, "parts": p + list(extra)}
lesson(n=16, slug="current-divider", kind="problem", screen="How Current Splits",
  title="How Current Splits in Parallel: The Current Divider", topic="current dividing between parallel branches, the smaller resistor taking more current, and a shortcut",
  tags=["current divider", "parallel circuit", "branch current", "Ohm's law", "Kirchhoff's current law", "parallel resistors", "current split", "circuit basics"],
  lines=[("hook", "When current reaches a fork, how does it split? Not evenly. More current takes the easier path, but some still takes the harder one."),
         ("q", "Here's our challenge. A three ohm and a six ohm resistor are in parallel, across twelve volts. How much current flows through each?"),
         ("strat1", "Here is our strategy. Parallel branches share the same voltage. Use Ohm's law on each branch, then add the branch currents."),
         ("k1", "Here's key concept one. Every branch in parallel gets the full voltage. Here, both resistors have twelve volts across them."),
         ("k2", "Here's key concept two. The smaller resistance gets the bigger current. Half the resistance means twice the current."),
         ("s1", "Let's start with step one. Twelve volts over three ohms is four amps."),
         ("s2", "Now for step two. Twelve volts over six ohms is two amps. The three ohm branch carries twice as much."),
         ("s3", "Now for step three. The total current is four plus two, which is six amps. Six amps in, six amps out."),
         ("s4", "Here's a shortcut for two branches. Each gets the total current, times the other branch's resistance, over the sum. Six times six over nine is four."),
         ("why", "Why does this work? Both branches get the same push. The easier path lets charge through faster, like a wider door in a busy hallway."),
         ("m1", "A common mistake: giving the bigger current to the bigger resistor. It's the reverse. Bigger resistance means smaller current."),
         ("try", "Now it's your turn. Nine amps flow into a two ohm and a four ohm resistor in parallel. How does the current split?"),
         ("pause", PAUSE),
         ("ans1", "The two ohm branch gets nine times four over six, which is six amps. The four ohm branch gets three amps."),
         ("ans2", "Check it with voltage. Six times two is twelve volts, and three times four is twelve volts. They match!"),
         ("recap", "To recap: parallel branches share the voltage. Current splits opposite to resistance. The branch currents add up to the total.")] + CUR(),
  scenes=[dict(from_="hook", section="THE CHALLENGE", diagram=divider2(3, 6, 4, 2), items=[it("hook", "At a fork, current splits unevenly", "bullet"),
               it("q", "3 Ω || 6 Ω on 12 V → current in each?", "note")]),
          dict(from_="strat1", section="STRATEGY", items=[it("strat1", "Same voltage on each branch · Ohm's law · add the currents", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", items=[it("k1", "Parallel: every branch gets the full voltage", "bullet"),
               it("k2", "Smaller R → bigger current", "good")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Split the current", diagram=divider2(3, 6, 4, 2, show_i=(0, 1)), items=[
               it("s1", "12 ÷ 3 = 4 A", "eq"), it("s2", "12 ÷ 6 = 2 A", "eq"), it("s3", "Total: 4 + 2 = 6 A", "answer"), it("s4", "Shortcut: 6 × 6 ÷ 9 = 4 A", "good")]),
          dict(from_="why", section="WHY IT WORKS", items=[it("why", "Same push on both · the easier path passes more charge", "good")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Bigger R gets more current   ✓ bigger R gets less", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=divider2(2, 4, 6, 3, V="12 V", show_i=(1, 1)), items=[
               it("try", "9 A into 2 Ω || 4 Ω → split?", "bullet"), it("ans1", "2 Ω: 6 A · 4 Ω: 3 A", "answer"), it("ans2", "Check: 6 × 2 = 12 V = 3 × 4", "good")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Same voltage · current splits opposite to R · branches add to the total", "good")])])

# =====================================================================
# slx-17  Internal resistance
# =====================================================================
ok(9 / (8 + 1), 1); ok(9 - 1 * 1, 8); ok(9 / 1, 9); ok(1.5 / (2.5 + 0.5), 0.5); ok(0.5 * 2.5, 1.25); ok(1.5 - 1.25, 0.25)
def realbat(E, r, RL, I, Vt, show_short=None, extra=()):
    p = [rect(40, 80, 250, 420, None, "#eef0f7"), lab(165, 60, "real battery", 28, MUTED),
         comp("bat", (120, 140), (120, 300), f"{E} V"), comp("R", (120, 300), (120, 460), f"r = {r} Ω"),
         wire((120, 140), (120, 110), (430, 110)), comp("R", (430, 110), (700, 110), f"{RL} Ω load", hide=show_short), wire((430, 110), (700, 110), color=BAD, show=show_short),
         wire((700, 110), (790, 110), (790, 470), (120, 470), (120, 460)), dot(290, 110, 10), dot(290, 470, 10),
         flow([(120, 470), (120, 110), (790, 110), (790, 470), (120, 470)], n=18, v=50, color=BAD, sign="+", r=10, hide=show_short),
         flow([(120, 470), (120, 110), (790, 110), (790, 470), (120, 470)], n=18, v=200, color=BAD, sign="+", r=10, show=show_short)]
    return {"w": 860, "h": 540, "parts": p + list(extra)}
IR = realbat(9, 1, 8, 1, 8, show_short=3, extra=[readout(550, 300, "1.0 A", 0, size=32, show=0, hide=3), readout(550, 400, "terminal: 8.0 V", 0, size=30, show=2, hide=3),
     readout(550, 300, "9.0 A: hot!", 0, size=32, color="#ffb3a0", show=3)])
IR_TRY = realbat(1.5, 0.5, 2.5, 0.5, 1.25, extra=[readout(550, 300, "0.50 A", 0, size=32, show=1), readout(550, 400, "terminal: 1.25 V", 0, size=30, show=2)])
lesson(n=17, slug="internal-resistance", kind="problem", screen="Internal Resistance",
  title="Why Battery Voltage Drops Under Load: Internal Resistance", topic="EMF, internal resistance, terminal voltage, and why a loaded battery reads less than its label",
  tags=["internal resistance", "EMF", "terminal voltage", "battery", "short circuit", "series circuit", "voltage drop", "car battery"],
  lines=[("hook", "Start a car with the headlights on, and the lights dim for a moment. The battery's voltage drops. Why?"),
         ("q", "Here's our challenge. A nine volt battery has one ohm of resistance inside. It powers an eight ohm load. Find the current, and the voltage the load gets."),
         ("strat1", "Here is our strategy. Treat the battery as a perfect source, plus a small hidden resistor inside. Then it's just a series circuit."),
         ("k1", "Here's key concept one. Every real battery has a little resistance inside, from its chemicals and metal parts. We call it internal resistance."),
         ("k2", "Here's key concept two. The full voltage the chemicals make is called the E M F. Some of it is used up inside, before it reaches the outside."),
         ("k3", "So the voltage at the battery's terminals is the E M F, minus the current times the internal resistance."),
         ("s1", "Let's start with step one. The total resistance is eight plus one, which is nine ohms. Nine volts over nine ohms is one amp."),
         ("s2", "Now for step two. Inside the battery, one amp times one ohm uses up one volt."),
         ("s3", "So the load gets nine minus one, which is eight volts. Check it. One amp times eight ohms is eight volts."),
         ("s4", "Now short the battery with a plain wire. Only the inside resistance limits the current. Nine over one is nine amps, and the battery gets hot!"),
         ("why", "Why does this work? The more current you draw, the more voltage is used up inside. That's why a starter motor's huge current dims the headlights."),
         ("why2", "It's also why a battery powering something reads less than its label. You can even find the inside resistance from two voltmeter readings."),
         ("m1", "A common mistake: thinking a battery always gives its labeled voltage. It only does that when almost no current flows."),
         ("try", "Now it's your turn. A one point five volt cell has half an ohm inside. It powers a two point five ohm bulb. Find the current and the terminal voltage."),
         ("pause", PAUSE),
         ("ans1", "The total is three ohms. One point five over three is zero point five amps."),
         ("ans2", "The bulb gets zero point five times two point five, which is one point two five volts. A quarter of a volt is used up inside."),
         ("recap", "To recap: a real battery is a perfect source, plus a small inside resistor. More current means more voltage lost, and a lower terminal voltage.")] + CUR(),
  scenes=[dict(from_="hook", section="THE CHALLENGE", diagram=realbat(9, 1, 8, 1, 8), items=[it("hook", "Car starts → headlights dim. Why?", "bullet"),
               it("q", "9 V, r = 1 Ω, 8 Ω load → current? load voltage?", "note")]),
          dict(from_="strat1", section="STRATEGY", items=[it("strat1", "Battery = perfect source + small inside resistor · then series", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", items=[it("k1", "Every real battery has internal resistance r", "bullet"),
               it("k2", "EMF = the voltage the chemicals make", "bullet"), it("k3", "Terminal voltage = EMF − I × r", "eq")]),
          dict(from_="s1", section="WORKED SOLUTION", head="A two-resistor series circuit", diagram=IR, items=[it("s1", "9 V ÷ (8 + 1) Ω = 1 A", "eq"),
               it("s2", "Inside: 1 A × 1 Ω = 1 V lost", "eq"), it("s3", "Load: 9 − 1 = 8 V ✓", "answer"), it("s4", "Short: 9 ÷ 1 = 9 A → hot!", "warn")]),
          dict(from_="why", section="WHY IT WORKS", items=[it("why", "More current → more voltage lost inside", "good"),
               it("why2", "Loaded battery reads below its label", "note")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Always the label voltage   ✓ only with almost no current", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=IR_TRY, items=[it("try", "1.5 V, r = 0.5 Ω, 2.5 Ω bulb → I? terminal V?", "bullet"),
               it("ans1", "1.5 ÷ 3 = 0.5 A", "eq"), it("ans2", "0.5 × 2.5 = 1.25 V", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Real battery = source + inside r · terminal V = EMF − I r", "good")])])

# =====================================================================
# slx-18  Potentiometers and rheostats
# =====================================================================
ok(0.3 * 9, 2.7); ok(0.75 * 9, 6.75); ok(12 / 6, 2); ok(2 ** 2 * 6, 24); ok(12 / 12, 1); ok(1 ** 2 * 6, 6)
def pot(frac_show, extra=()):
    p = [comp("bat", (90, 110), (90, 470), "9 V"), wire((90, 110), (400, 110), (400, 140)), wire((90, 470), (400, 470), (400, 440)),
         rect(370, 140, 60, 300, None, "#f3dfb6"), lab(470, 120, "10 kΩ", 28, MUTED, "left")]
    for f, sh, hd in frac_show:
        y = 440 - 300 * f
        p += [arrow((560, y), (440, y), ACC, show=sh, hide=hd), wire((560, y), (650, y), show=sh, hide=hd), dot(650, y, 11, show=sh, hide=hd),
              lab(470, y - 26, f"wiper at {int(f * 100)}%", 24, ACC, "left", show=sh, hide=hd)]
    p += [wire((400, 470), (650, 470)), dot(650, 470, 11), lab(670, 480, "0 V", 26, MUTED, "left")]
    return {"w": 860, "h": 540, "parts": p + list(extra)}
POT = pot([(0.3, None, 2), (0.6, 2, None)], extra=[readout(770, 300, "out: 2.7 V", 0, size=30, hide=2), readout(770, 300, "out: 5.4 V", 0, size=30, show=2)])
ok(0.6 * 9, 5.4)
def rheo(show_6=None):
    if show_6 is None:
        return {"w": 860, "h": 540, "parts": [circ(560, 110, 66, fill=BRIGHT, stroke=False), comp("bat", (90, 110), (90, 470), "12 V"), wire((90, 110), (180, 110)),
                comp("R", (180, 110), (380, 110), "rheostat"), arrow((330, 40), (250, 100), ACC), wire((380, 110), (510, 110)), comp("bulb", (510, 110), (610, 110)),
                wire((610, 110), (790, 110), (790, 470), (90, 470)), lab(560, 190, "6 Ω bulb", 26, MUTED),
                flow([(90, 470), (90, 110), (790, 110), (790, 470), (90, 470)], n=18, v=80, color=BAD, sign="+", r=10)]}
    return {"w": 860, "h": 540, "parts": [circ(560, 110, 66, fill=BRIGHT, stroke=False, hide=show_6), circ(560, 110, 40, fill=GLOW, stroke=False, show=show_6),
            comp("bat", (90, 110), (90, 470), "12 V"), wire((90, 110), (180, 110)), comp("R", (180, 110), (380, 110), "rheostat"), arrow((330, 40), (250, 100), ACC),
            wire((380, 110), (510, 110)), comp("bulb", (510, 110), (610, 110)), wire((610, 110), (790, 110), (790, 470), (90, 470)), lab(560, 190, "6 Ω bulb", 26, MUTED),
            flow([(90, 470), (90, 110), (790, 110), (790, 470), (90, 470)], n=18, v=80, color=BAD, sign="+", r=10, hide=show_6),
            flow([(90, 470), (90, 110), (790, 110), (790, 470), (90, 470)], n=18, v=40, color=BAD, sign="+", r=10, show=show_6),
            readout(450, 320, "rheostat 0 Ω: 2 A · 24 W", 0, size=30, hide=show_6), readout(450, 320, "rheostat 6 Ω: 1 A · 6 W", 0, size=30, show=show_6)]}
lesson(n=18, slug="potentiometers-rheostats", kind="concept", screen="Potentiometers and Rheostats",
  title="Potentiometers & Rheostats: How a Knob Controls Voltage", topic="potentiometers as adjustable voltage dividers and rheostats as variable resistors in a dimmer",
  tags=["potentiometer", "rheostat", "variable resistor", "voltage divider", "dimmer", "wiper", "volume knob", "circuit basics"],
  lines=[("hook", "Turn a volume knob, or slide a dimmer, and something changes smoothly. Inside is a resistor with a sliding contact."),
         ("q", "Here's what we'll learn. How a potentiometer gives any voltage you like, and how a rheostat dims a bulb."),
         ("k1", "Here's key idea one. A potentiometer is a long resistor with a slider, called the wiper, that can touch it anywhere along its length."),
         ("k2", "Put the battery across the two ends. The wiper picks off part of the voltage. It's a voltage divider you can adjust."),
         ("k3", "Here's key idea two. Use just one end and the wiper, and you get a rheostat. It's a variable resistor, in series with a load."),
         ("s1", "Let's try an example. Nine volts sits across a ten kilohm potentiometer. The wiper is thirty percent of the way up from the bottom."),
         ("s2", "The output is thirty percent of nine volts. That's two point seven volts."),
         ("s3", "Slide the wiper up to sixty percent, and the output rises to five point four volts."),
         ("d1", "Now a dimmer. A six ohm bulb is on twelve volts, with a rheostat in series. At zero ohms, two amps flow, and the bulb uses twenty four watts."),
         ("d2", "Turn the rheostat to six ohms. Now twelve ohms in total gives one amp, and the bulb uses only six watts. That's a quarter of the power."),
         ("why", "Why it matters: radio knobs, game controllers, and light dimmers all use this idea. They turn a position into a voltage."),
         ("m1", "A common mistake: thinking half the current means half the power. Power depends on current squared, so half the current gives a quarter of the power."),
         ("try", "Now it's your turn. The wiper on the nine volt potentiometer moves to seventy five percent. What is the output voltage?"),
         ("pause", PAUSE),
         ("ans1", "Seventy five percent of nine volts is six point seven five volts."),
         ("ans2", "At the very top, you'd get the full nine volts. At the very bottom, zero."),
         ("recap", "To recap: a potentiometer is an adjustable voltage divider. A rheostat is an adjustable resistor. Both turn a position into a change in the circuit.")] + CUR(),
  scenes=[dict(from_="hook", section="WHAT WE'LL LEARN", diagram=rheo(), items=[it("hook", "Knobs and sliders: a resistor with a sliding contact", "bullet"),
               it("q", "Potentiometers · rheostats · dimmers", "note")]),
          dict(from_="k1", section="KEY IDEAS", head="Potentiometer", diagram=pot([(0.3, None, None)]), items=[it("k1", "Long resistor + sliding wiper", "bullet"),
               it("k2", "Battery across the ends → an adjustable divider", "good"), it("k3", "One end + wiper = rheostat (variable resistor)", "note")]),
          dict(from_="s1", section="WORKED EXAMPLE", head="Pick off a voltage", diagram=POT, items=[it("s1", "9 V across 10 kΩ · wiper at 30%", "bullet"),
               it("s2", "30% × 9 V = 2.7 V", "answer"), it("s3", "60% → 5.4 V", "eq")]),
          dict(from_="d1", section="WORKED EXAMPLE", head="A dimmer", diagram=rheo(show_6=1), items=[it("d1", "0 Ω: 12 ÷ 6 = 2 A · 24 W", "eq"),
               it("d2", "6 Ω: 12 ÷ 12 = 1 A · 6 W (a quarter)", "answer")]),
          dict(from_="why", section="WHY IT MATTERS", items=[it("why", "Knobs, controllers, dimmers: position → voltage", "good")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Half the current = half the power   ✓ a quarter (I²)", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=pot([(0.75, None, None)], extra=[readout(770, 300, "out: ? V", 0, size=30, hide=1), readout(770, 300, "out: 6.75 V", 0, size=30, show=1)]),
               items=[it("try", "Wiper at 75% of 9 V → output?", "bullet"), it("ans1", "0.75 × 9 = 6.75 V", "answer"), it("ans2", "Top: 9 V · bottom: 0 V", "good")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Potentiometer = adjustable divider · rheostat = adjustable resistor", "good")])])

# =====================================================================
# slx-19  Breadboards
# =====================================================================
RX = lambda i: 160 + 52 * (i - 1)          # x of breadboard row (column) i
TOP_Y, BOT_Y = (170, 195, 220, 245, 270), (330, 355, 380, 405, 430)
def board(hi_rows=(), hi_show=None, rails=True, nums=True):
    p = [rect(110, 40, 740, 470, None, "#f7f4ec"), rect(110, 290, 740, 20, None, "#e2dccb")]
    if rails: p += [wire((130, 75), (830, 75), w=4, color=BAD), wire((130, 485), (830, 485), w=4, color=BLUE), lab(842, 75, "+", 30, BAD, "left"), lab(842, 485, "−", 30, BLUE, "left")]
    for i in range(1, 14):
        for y in TOP_Y + BOT_Y: p.append(dot(RX(i), y, 6, GREY))
        if nums: p.append(lab(RX(i), 145, str(i), 20, MUTED))
    for x in range(140, 830, 26): p += [dot(x, 95, 5, GREY), dot(x, 465, 5, GREY)]
    for i in hi_rows: p.append(rect(RX(i) - 14, 158, 28, 124, None, "#bfe3c9", show=hi_show))
    return p
def hled(x1, x2, y, show=None):
    m = (x1 + x2) / 2
    return [wire((x1, y), (m - 20, y), show=show), wire((m + 20, y), (x2, y), show=show),
            {"k": "poly", "pts": [[m - 20, y - 22], [m - 20, y + 22], [m + 18, y]], "color": BAD, **({"show": show} if show is not None else {})},
            wire((m + 20, y - 22), (m + 20, y + 22), w=6, color=INK, show=show)]
def bb_bat(): return [comp("bat", (50, 75), (50, 485), "9 V"), wire((50, 75), (130, 75)), wire((50, 485), (130, 485))]
def bb_led(r_row=1, leg=(1, 4), finish=True, lit_at=None, extra=()):
    p = board() + bb_bat()
    if lit_at is not None: p.append(circ((RX(leg[0]) + RX(leg[1])) / 2, 245, 44, fill="#ffb3a0", stroke=False, show=lit_at))
    p += [comp("R", (RX(r_row), 75), (RX(r_row), 220), "")] + hled(RX(leg[0]), RX(leg[1]), 245)
    if finish: p.append(wire((RX(leg[1]), 245), (RX(leg[1]) + 26, 245), (RX(leg[1]) + 26, 485), color=GOOD, show=lit_at if lit_at is not None else None))
    if lit_at is not None:
        m = (RX(leg[0]) + RX(leg[1])) / 2
        p += [flow([(50, 485), (50, 75), (RX(r_row), 75), (RX(r_row), 245), (RX(leg[1]) + 26, 245), (RX(leg[1]) + 26, 485), (50, 485)], n=16, v=60, color=BAD, sign="+", r=9, show=lit_at)]
    return {"w": 880, "h": 520, "parts": p + list(extra)}
BB_RAILS = {"w": 880, "h": 520, "parts": board(hi_rows=(3,), hi_show=0) + [lab(RX(3) + 30, 225, "one row: 5 holes joined", 26, GOOD, "left", show=0),
            lab(480, 300, "center gap: not joined across", 24, BAD, show=1),
            rect(120, 62, 720, 26, None, "#f6c1b6", show=2), rect(120, 472, 720, 26, None, "#bcd0f3", show=2)]}
BB_SHORT = {"w": 880, "h": 520, "parts": board(hi_rows=(6,)) + [comp("R", (RX(6), 170), (RX(6), 270), ""), lab(RX(6) + 40, 225, "both legs in row 6: shorted!", 28, BAD, "left")]}
BB_MEAS = bb_led(lit_at=None, extra=[meter(700, 400, "V"), wire((682, 372), (RX(1), 200), color=BAD), wire((718, 372), (RX(1), 120), color=INK),
          lab(700, 470, "probes on the two ends", 24, ACC)])
BB_TRY = {"w": 880, "h": 520, "parts": board() + bb_bat() + [comp("R", (RX(8), 75), (RX(8), 195), "", hide=2), comp("R", (RX(7), 75), (RX(7), 195), "", show=2)] +
          hled(RX(7), RX(9), 245) + [lab(RX(8), 300, "row 8", 22, BAD, hide=2), wire((RX(9), 245), (RX(9) + 26, 245), (RX(9) + 26, 485), color=GOOD, show=2)]}
lesson(n=19, slug="breadboards", kind="concept", screen="How a Breadboard Works",
  title="How a Breadboard Works: Rows, Rails & the Shorting Mistake", topic="breadboard rows and rails, the center gap, building an LED circuit, and where the meter probes go",
  tags=["breadboard", "how to use a breadboard", "LED circuit", "power rail", "short circuit", "multimeter", "electronics for kids", "circuit basics"],
  lines=[("hook", "Real circuits are often built on a breadboard, a board full of little holes. No soldering needed. But you have to know which holes are connected."),
         ("q", "Here's what we'll learn. How a breadboard's holes connect, the most common mistake, and how to build and measure an LED circuit."),
         ("k1", "Here's key idea one. Each short row of five holes has a metal strip inside. Anything plugged into the same row is connected."),
         ("k2", "The gap down the middle splits every row in half. Holes on one side of the gap aren't joined to the other side."),
         ("k3", "Here's key idea two. The long rails along the edges run the whole length. Use the red one for plus, and the blue one for minus."),
         ("s1", "Let's try an example. Build a battery, a resistor, and an LED in series. First, connect the battery to the two rails."),
         ("s2", "Plug the resistor from the plus rail into row one. Then put the LED's long leg in row one, and its short leg in row four."),
         ("s3", "Finally, run a wire from row four to the minus rail. Now the current has one complete loop, and the LED lights."),
         ("s4", "To measure a voltage, touch the meter's two probes to the two ends of a part. To measure current, the meter must become part of the loop."),
         ("why", "Why does this work? Each row acts like a junction. Parts in the same row are joined, just like a dot on a circuit diagram."),
         ("m1", "A common mistake: plugging both legs of a resistor into the same row. The strip joins them, so the resistor is shorted and does nothing."),
         ("try", "Now it's your turn. An LED's legs are in rows seven and nine. The resistor runs from the plus rail to row eight. Nothing lights. What's wrong?"),
         ("pause", PAUSE),
         ("ans1", "The resistor and the LED don't share a row. The resistor ends in row eight, but the LED's legs are in rows seven and nine."),
         ("ans2", "Move the resistor's end into row seven, with the LED's long leg. Then add a wire from row nine to the minus rail."),
         ("recap", "To recap: each row of five is joined, the center gap splits them, and the rails run the length. Never put both legs of a part in one row.")] + CUR(),
  scenes=[dict(from_="hook", section="WHAT WE'LL LEARN", diagram=bb_led(lit_at=0), items=[it("hook", "A breadboard: build circuits without soldering", "bullet"),
               it("q", "Rows · rails · the shorted-resistor mistake · measuring", "note")]),
          dict(from_="k1", section="KEY IDEAS", head="What's connected", diagram=BB_RAILS, items=[it("k1", "A row of 5 holes = one connection", "bullet"),
               it("k2", "The center gap splits each row", "bullet"), it("k3", "Rails: red +, blue −, whole length", "good")]),
          dict(from_="s1", section="WORKED EXAMPLE", head="Build an LED circuit", diagram=bb_led(lit_at=2), items=[it("s1", "Battery → the two rails", "bullet"),
               it("s2", "Resistor: + rail → row 1 · LED: long leg row 1, short leg row 4", "bullet"), it("s3", "Wire: row 4 → − rail · the LED lights!", "answer")]),
          dict(from_="s4", section="WORKED EXAMPLE", head="Measure it", diagram=BB_MEAS, items=[it("s4", "Voltage: probes across the part · current: meter in the loop", "good")]),
          dict(from_="why", section="WHY IT WORKS", items=[it("why", "A row = a junction dot on the diagram", "good")]),
          dict(from_="m1", section="COMMON MISTAKE", diagram=BB_SHORT, items=[it("m1", "✗ Both legs in one row   ✓ legs in different rows", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=BB_TRY, items=[it("try", "LED in rows 7 and 9 · resistor to row 8 → why dark?", "bullet"),
               it("ans1", "No shared row: 8 isn't 7 or 9", "answer"), it("ans2", "Resistor → row 7 · wire row 9 → − rail", "good")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Rows of 5 joined · gap splits · rails run the length · never both legs in one row", "good")])])

# =====================================================================
# slx-20  Efficiency
# =====================================================================
ok(12 * 2, 24); ok(18 / 24, 0.75); ok(24 - 18, 6); ok(1700 / 2000, 0.85); ok(2000 - 1700, 300)
def sankey(total, useful, label_u, label_w, show_u=None, show_w=None, unit="W"):
    W = 760; wu = W * useful / total
    return [rect(50, 60, W, 90, f"in: {total} {unit}", SOFT, 34, ACC), rect(50, 210, wu, 90, f"{label_u}: {useful} {unit}", GREEN_BG, 30, GOOD, show=show_u),
            rect(50 + wu, 210, W - wu, 90, f"{total - useful} {unit}", RED_BG, 28, BAD, show=show_w), lab(50 + wu + (W - wu) / 2, 330, label_w, 26, BAD, show=show_w)]
EFF = {"w": 860, "h": 420, "parts": sankey(24, 18, "motion", "heat", show_u=1, show_w=2) + [lab(430, 390, "18 ÷ 24 = 75%", 40, GOOD, show=1)]}
EFF_TRY = {"w": 860, "h": 420, "parts": sankey(2000, 1700, "water", "lost", show_u=1, show_w=2) + [lab(430, 390, "1700 ÷ 2000 = 85%", 40, GOOD, show=1)]}
BULB_EFF = {"w": 860, "h": 420, "parts": [lab(50, 40, "old-style bulb: ≈ 5% light", 30, INK, "left"), rect(50, 60, 38, 90, None, "#ffe680"), rect(88, 60, 722, 90, "≈ 95% heat", RED_BG, 30, BAD),
            lab(50, 220, "LED: far less heat", 30, INK, "left"), rect(50, 240, 190, 90, "light", "#ffe680", 28, INK), rect(240, 240, 570, 90, "heat", GREEN_BG, 28, GOOD),
            lab(430, 380, "same light, less power → lower bills", 28, GOOD)]}
lesson(n=20, slug="efficiency", kind="problem", screen="Efficiency",
  title="Efficiency, Step by Step: Where Does Wasted Energy Go?", topic="energy conversion, efficiency as useful output over input, and wasted heat",
  tags=["efficiency", "energy conversion", "wasted energy", "heat", "motor", "power", "percent", "LED"],
  lines=[("hook", "No machine is perfect. Some of the energy always slips away, usually as heat. Efficiency tells us how much is actually useful."),
         ("q", "Here's our challenge. A toy motor runs on twelve volts and two amps. It delivers eighteen watts of motion. How efficient is it?"),
         ("strat1", "Here is our strategy. Find the input power. Then divide the useful output by the input, and turn it into a percent."),
         ("k1", "Here's key concept one. Energy is never destroyed. It changes form. Electric energy can become motion, light, sound, or heat."),
         ("k2", "Here's key concept two. Efficiency is useful output divided by total input. A hundred percent would mean nothing is wasted."),
         ("s1", "Let's start with step one. The input power is twelve volts times two amps, which is twenty four watts."),
         ("s2", "Now for step two. Eighteen useful watts, over twenty four watts in, is zero point seven five, or seventy five percent."),
         ("s3", "Now for step three. The other six watts become heat. That's why motors get warm."),
         ("why", "Why it matters: an old style bulb turns only about five percent of its energy into light. The rest is heat. LEDs waste far less, so they save money."),
         ("m1", "A common mistake: thinking efficiency can be more than one hundred percent. You can never get out more energy than you put in."),
         ("try", "Now it's your turn. An electric kettle uses two thousand watts. Seventeen hundred watts go into heating the water. Find its efficiency, and the power lost."),
         ("pause", PAUSE),
         ("ans1", "Seventeen hundred over two thousand is zero point eight five, or eighty five percent."),
         ("ans2", "The other three hundred watts escape, mostly heating the kettle and the air around it."),
         ("recap", "To recap: efficiency is useful output over input. Energy is never lost, only turned into forms we don't want, usually heat.")] + CUR(),
  scenes=[dict(from_="hook", section="THE CHALLENGE", diagram={"w": 860, "h": 420, "parts": sankey(24, 18, "motion", "heat")[:1]}, items=[it("hook", "Some energy always slips away as heat", "bullet"),
               it("q", "Motor: 12 V, 2 A in · 18 W of motion out → efficiency?", "note")]),
          dict(from_="strat1", section="STRATEGY", items=[it("strat1", "Input power · useful ÷ input · × 100%", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", items=[it("k1", "Energy changes form: motion, light, sound, heat", "bullet"),
               it("k2", "Efficiency = useful output ÷ total input", "eq")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Where the energy goes", diagram=EFF, items=[it("s1", "In: 12 V × 2 A = 24 W", "eq"),
               it("s2", "18 ÷ 24 = 0.75 = 75%", "answer"), it("s3", "Other 6 W → heat", "good")]),
          dict(from_="why", section="WHY IT MATTERS", diagram=BULB_EFF, items=[it("why", "Old bulb: ≈ 5% light · LEDs waste far less", "good")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Over 100%   ✓ never more out than in", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=EFF_TRY, items=[it("try", "Kettle: 2000 W in · 1700 W to the water → efficiency? loss?", "bullet"),
               it("ans1", "1700 ÷ 2000 = 85%", "answer"), it("ans2", "300 W lost as heat around it", "good")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Efficiency = useful ÷ input · the rest becomes unwanted heat", "good")])])

# =====================================================================
# slx-21  Switches as logic, the 3-way staircase light, relays
# =====================================================================
def swx(a, b, at):
    return [sw(a, b, True)] if at is None else [sw(a, b, True, hide=at), sw(a, b, show=at)]
def two_sw(par=False, sa=None, sb=None, lit=None):
    p = [circ(720, 290, 50, fill=GLOW, stroke=False, show=lit), comp("bat", (90, 110), (90, 470), "6 V")]
    if par:
        p += [wire((90, 110), (300, 110), (300, 150)), wire((300, 150), (220, 150), (220, 200)), wire((300, 150), (380, 150), (380, 200)),
              *swx((220, 200), (220, 290), sa), *swx((380, 200), (380, 290), sb),
              wire((220, 290), (220, 340), (380, 340), (380, 290)), wire((300, 340), (300, 380), (500, 380), (500, 110), (720, 110), (720, 240)),
              lab(170, 245, "A", 32, ACC, "right"), lab(430, 245, "B", 32, ACC, "left")]
    else:
        p += [wire((90, 110), (180, 110)), *swx((180, 110), (280, 110), sa), wire((280, 110), (360, 110)),
              *swx((360, 110), (460, 110), sb), wire((460, 110), (720, 110), (720, 240)),
              lab(230, 60, "A", 32, ACC), lab(410, 60, "B", 32, ACC)]
    p += [comp("bulb", (720, 240), (720, 340)), wire((720, 340), (720, 470), (90, 470))]
    return p
AND_T = [["A", "B", "light"], [0, 0, 0], [0, 1, 0], [1, 0, 0], [1, 1, 1]]
OR_T = [["A", "B", "light"], [0, 0, 0], [0, 1, 1], [1, 0, 1], [1, 1, 1]]
def stair(a_up, b_up, lit, show=None, hide=None, labels=True):
    """Two SPDT switches with two traveler wires. Commons at (220,300) and (640,300); contacts at y 220 / 380."""
    kw = {"show": show, "hide": hide}
    p = [circ(430, 480, 46, fill=GLOW, stroke=False, **kw)] if lit else []
    p += [line_ for line_ in (wire((220, 300), (300, 220 if a_up else 380), **kw), wire((640, 300), (560, 220 if b_up else 380), **kw))]
    return p
def staircase(states):
    """states: list of (a_up, b_up, show, hide)."""
    p = [comp("bat", (90, 300), (90, 480), "6 V"), wire((90, 300), (220, 300)), wire((90, 480), (380, 480)), comp("bulb", (380, 480), (480, 480)),
         wire((480, 480), (780, 480), (780, 300), (640, 300)), wire((300, 220), (560, 220)), wire((300, 380), (560, 380)),
         dot(220, 300, 10), dot(300, 220, 9), dot(300, 380, 9), dot(640, 300, 10), dot(560, 220, 9), dot(560, 380, 9),
         lab(170, 170, "switch 1", 26, ACC), lab(690, 170, "switch 2", 26, ACC), lab(430, 300, "two traveler wires", 24, MUTED)]
    for a_up, b_up, sh, hd in states: p += stair(a_up, b_up, a_up == b_up, show=sh, hide=hd)
    return {"w": 860, "h": 540, "parts": p}
RELAY = {"w": 860, "h": 420, "parts": [rect(40, 60, 330, 300, None, BLUE_BG), lab(205, 90, "small current", 28, ACC), lab(205, 210, "coil", 30, ACC),
         rect(490, 60, 330, 300, None, ORG), lab(655, 90, "big current", 28, BAD), sw((590, 230), (720, 230), True, hide=1), sw((590, 230), (720, 230), show=1),
         arrow((370, 210), (580, 230), MUTED, show=1), lab(430, 395, "a relay: a small current flips a big switch", 28, GOOD, show=1)]}
lesson(n=21, slug="switches-as-logic", kind="problem", screen="Switches as Logic",
  title="Switches as Logic: AND, OR and the Staircase Light", topic="switches in series as AND, in parallel as OR, the 3-way staircase light with two SPDT switches, and relays",
  tags=["switch logic", "3-way switch", "SPDT switch", "staircase light", "AND gate", "OR gate", "relay", "truth table"],
  lines=[("hook", "Long before computer chips, people built logic out of plain switches. Two switches can make an AND gate, an OR gate, and even a light you control from two places."),
         ("q", "Here's our challenge. A staircase light has a switch at the bottom and a switch at the top. Either one can turn it on or off. How are they wired?"),
         ("strat1", "Here is our strategy. Try two switches in series, then in parallel. Write a truth table for each, and see if either one works."),
         ("k1", "Here's key concept one. Two switches in series make an AND gate. The bulb lights only if switch A and switch B are both closed."),
         ("k2", "Here's key concept two. Two switches in parallel make an OR gate. Closing either one, or both, lights the bulb."),
         ("s1", "Let's start with step one, series. If one switch is open, the other switch can't turn the light on. That fails."),
         ("s2", "Now parallel. If one switch is closed, the light stays on, no matter what the other one does. That fails too."),
         ("s3", "Now for step three. Use two way switches, called S P D T switches. Each one connects its middle terminal to either of two wires."),
         ("s4", "Run two wires between them, called travelers. When both switches choose the same wire, the loop is complete, and the light is on."),
         ("s5", "Flip either switch, and they no longer match, so the light changes. Each flip toggles the light, from either end!"),
         ("why", "Why does this work? The light is on when the switches match, and off when they differ. That's the opposite of an X O R gate."),
         ("relay", "Switches can also be flipped by electricity. In a relay, a small current through a coil makes a magnet that closes a big switch."),
         ("m1", "A common mistake: thinking parallel switches make an AND gate. Parallel gives more paths, so it's OR. Series needs every switch, so it's AND."),
         ("try", "Now it's your turn. A machine runs only when both safety buttons are pressed. Should the buttons be in series or parallel? Which gate is that?"),
         ("pause", PAUSE),
         ("ans1", "In series. The current must pass through both buttons, so both must be pressed."),
         ("ans2", "That's an AND gate. It keeps both of the worker's hands safely on the buttons."),
         ("recap", "To recap: series switches make AND, and parallel switches make OR. Two S P D T switches with two travelers control a light from two places.")] + CUR(),
  scenes=[dict(from_="hook", section="THE CHALLENGE", diagram=staircase([(True, True, None, 1), (True, False, 1, None)]), items=[
               it("hook", "Plain switches can do logic", "bullet"), it("q", "A light switched from the bottom AND the top of the stairs?", "note")]),
          dict(from_="strat1", section="STRATEGY", items=[it("strat1", "Try series, then parallel · truth table for each", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", head="Series = AND", diagram={"w": 860, "h": 540, "parts": two_sw(sa=0, sb=0, lit=0) +
               [tbl(280, 250, AND_T, 80, 36, 24)]}, items=[it("k1", "Series: both closed → light (AND)", "bullet"), it("s1", "One open → the other can't help", "warn")]),
          dict(from_="k2", section="KEY CONCEPTS", head="Parallel = OR", diagram={"w": 860, "h": 540, "parts": two_sw(par=True, sa=0, lit=0) +
               [tbl(526, 122, OR_T, 52, 30, 20)]}, items=[it("k2", "Parallel: either closed → light (OR)", "bullet"), it("s2", "One closed → the other can't turn it off", "warn")]),
          dict(from_="s3", section="WORKED SOLUTION", head="The 3-way staircase light", diagram=staircase([(True, True, None, 2), (True, False, 2, None)]), items=[
               it("s3", "Two SPDT switches: middle → either wire", "bullet"), it("s4", "Two traveler wires · same wire → light on", "bullet"),
               it("s5", "Flip either switch → the light toggles", "answer")]),
          dict(from_="why", section="WHY IT WORKS", diagram=RELAY, items=[it("why", "On when they match · off when they differ", "good"),
               it("relay", "Relay: a small current flips a big switch", "note")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Parallel = AND   ✓ parallel = OR · series = AND", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, items=[it("try", "Machine runs only if both safety buttons are pressed → series or parallel?", "bullet"),
               it("ans1", "Series: current must pass through both", "answer"), it("ans2", "That's AND: both hands on the buttons", "good")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Series = AND · parallel = OR · two SPDT switches + two travelers = a staircase light", "good")])])

# =====================================================================
# slx-22  From a truth table to a gate circuit
# =====================================================================
rows = [(d, a, p, int((d and a) or p)) for d in (0, 1) for a in (0, 1) for p in (0, 1)]; check(sum(r[3] for r in rows), 5)
maj = [(a, b, c, int(a + b + c >= 2)) for a in (0, 1) for b in (0, 1) for c in (0, 1)]; check(sum(r[3] for r in maj), 4)
ALARM_T = [["D", "A", "P", "Y"]] + [list(r) for r in rows]
ALARM = {"w": 860, "h": 470, "parts": [lab(60, 130, "D", 36, ACC, "right"), lab(60, 230, "A", 36, ACC, "right"), lab(60, 380, "P", 36, ACC, "right"),
         wire((80, 125), (342, 125)), wire((80, 225), (190, 225), (190, 175), (342, 175)), gate(400, 150, "AND", id="g1", show=0),
         wire((445, 150), (560, 150), (560, 225), (592, 225), show=0), wire((80, 375), (560, 375), (560, 275), (592, 275), show=1),
         gate(650, 250, "OR", id="g2", show=1), wire((700, 250), (790, 250), show=1), lab(800, 260, "Y", 36, GOOD, "left", show=1),
         lab(400, 60, "door AND armed", 26, MUTED, show=0), lab(650, 340, "… OR panic", 26, MUTED, show=1)]}
TT = {"w": 860, "h": 520, "parts": [tbl(130, 10, ALARM_T, 150, 54, 28)]}
lesson(n=22, slug="truth-table-to-circuit", kind="problem", screen="Design a Logic Circuit",
  title="Design a Logic Circuit From Words: Truth Table to Gates", topic="turning a rule in words into a Boolean expression, a truth table, and a gate circuit",
  tags=["logic circuit design", "truth table", "Boolean expression", "AND gate", "OR gate", "alarm circuit", "majority vote", "digital logic"],
  lines=[("hook", "Engineers don't guess at logic circuits. They start with a rule in words, turn it into a truth table, and then build it from gates."),
         ("q", "Here's our challenge. An alarm should sound if the door opens while the system is armed, or any time the panic button is pressed. Design it."),
         ("strat1", "Here is our strategy. Name the inputs. Write the rule with and, or, and not. Check it with a truth table. Then draw the gates."),
         ("k1", "Here's key concept one. Each input is a one or a zero. D means the door is open, A means armed, and P is the panic button. Y is the alarm."),
         ("k2", "Here's key concept two. The word and becomes an and gate. The word or becomes an or gate. Listen for them in the rule."),
         ("s1", "Let's start with step one. Door open and armed is D and A. Add the panic button, and Y equals D and A, or P."),
         ("s2", "Now for step two. Three inputs make eight rows. The alarm is on in every row where P is one. That's four rows."),
         ("s3", "It's also on when D and A are both one, and P is zero. That's one more row, so five rows in all."),
         ("s4", "Now for step three. Feed D and A into an and gate. Feed its output, and P, into an or gate. That's the whole alarm!"),
         ("why", "Why does this work? The words of the rule map straight onto gates. The truth table checks that every situation does what we want."),
         ("m1", "A common mistake: forgetting the rows where the panic button is pressed alone. Check every row, not just the ones you expect."),
         ("try", "Now it's your turn. Three judges vote yes or no. A light turns on when at least two say yes. How many rows of the truth table light it?"),
         ("pause", PAUSE),
         ("ans1", "Four rows. Any two yes votes, which can happen three ways, plus all three yes votes."),
         ("ans2", "The expression is A and B, or B and C, or A and C. That's three and gates feeding into or gates."),
         ("recap", "To recap: turn the words into an expression, check it with a truth table, then build it from gates. The word and means an and gate.")] + CUR(),
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[it("hook", "Rule in words → truth table → gates", "bullet"),
               it("q", "Alarm: door open while armed, OR panic button", "note")]),
          dict(from_="strat1", section="STRATEGY", items=[it("strat1", "Name inputs · write the rule · truth table · draw gates", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", items=[it("k1", "D = door open · A = armed · P = panic · Y = alarm", "bullet"),
               it("k2", "“and” → AND gate · “or” → OR gate", "good")]),
          dict(from_="s1", section="WORKED SOLUTION", head="The truth table", diagram=TT, items=[it("s1", "Y = (D AND A) OR P", "eq"),
               it("s2", "P = 1 → alarm (4 rows)", "bullet", hi=["row2", "row4", "row6", "row8"]), it("s3", "D = A = 1, P = 0 → alarm · 5 rows in all", "answer", hi=["row7"])]),
          dict(from_="s4", section="WORKED SOLUTION", head="The gates", diagram=ALARM, items=[it("s4", "D, A → AND · then with P → OR → Y", "answer"),
               it("why", "Words map straight onto gates", "good")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Only check the expected rows   ✓ check every row", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram={"w": 860, "h": 520, "parts": [H(tbl(170, 10, [["A", "B", "C", "Y"]] + [[a, b, c, "?"] for a, b, c, _ in maj], 130, 54, 28), 1), tbl(170, 10, [["A", "B", "C", "Y"]] + [list(r) for r in maj], 130, 54, 28, show=1)]},
               items=[it("try", "Majority of three judges → how many rows light it?", "bullet"),
                      it("ans1", "4 rows", "answer", hi=["row4", "row6", "row7", "row8"]), it("ans2", "Y = AB + BC + AC", "eq")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Words → expression → truth table → gates", "good")])])

# =====================================================================
# slx-23  House wiring and breakers
# =====================================================================
ok(1500 / 120, 12.5); ok(2 * 12.5, 25); ok((1000 + 800) / 120, 15)
def house(n_on=1, show2=None, total=None):
    p = [rect(30, 60, 150, 410, None, "#e9e4f5"), lab(105, 90, "panel", 26, ACC), rect(70, 170, 70, 110, "15 A", SOFT, 24, INK),
         wire((140, 200), (820, 200), color=BAD), wire((140, 400), (820, 400), color=BLUE), lab(830, 200, "hot", 24, BAD, "left"), lab(830, 400, "neutral", 24, BLUE, "left")]
    for i, (x, name, sh) in enumerate(((300, "heater 1", None), (520, "heater 2", show2), (700, "lamp off", None))):
        p += [wire((x, 200), (x, 250), show=sh), rect(x - 70, 250, 140, 100, name, ORG if "heater" in name else SOFT, 24, INK, show=sh), wire((x, 350), (x, 400), show=sh)]
    p += [flow([(140, 200), (300, 200), (300, 400), (140, 400)], n=8, v=70, color=BAD, sign="+", r=9, loop=False)]
    if show2 is not None: p.append(flow([(140, 200), (520, 200), (520, 400), (140, 400)], n=12, v=70, color=BAD, sign="+", r=9, loop=False, show=show2))
    if total: p += [readout(430, 470, total[0], 0, size=30, hide=total[2]), readout(430, 470, total[1], 0, size=30, color="#ffb3a0", show=total[2])]
    return {"w": 880, "h": 520, "parts": p}
PLUG = {"w": 860, "h": 420, "parts": [rect(280, 40, 300, 300, None, "#f4f1ea"), rect(350, 100, 22, 80, None, INK), rect(488, 100, 22, 80, None, INK),
        circ(430, 260, 24, fill=INK), lab(250, 140, "hot (brings current)", 26, BAD, "right"), lab(610, 140, "neutral (returns it)", 26, BLUE, "left"),
        lab(610, 260, "ground (safety)", 26, GOOD, "left", show=2)]}
lesson(n=23, slug="house-wiring", kind="concept", screen="How a House Is Wired",
  title="How a House Is Wired: Hot, Neutral, Ground & Breakers", topic="household wiring in parallel, hot, neutral and ground wires, and breaker current limits",
  tags=["house wiring", "circuit breaker", "parallel circuit", "hot neutral ground", "120 volts", "electrical safety", "outlet", "amps"],
  lines=[("hook", "Plug in two space heaters on the same circuit, and click! The power goes out. What happened inside the walls?"),
         ("q", "Here's what we'll learn. How a house is wired, what the three wires in a plug do, and how to tell when a breaker will trip."),
         ("k1", "Here's key idea one. Everything in a house is wired in parallel. Each outlet gets the full one hundred twenty volts, and works on its own."),
         ("k2", "Here's key idea two. A plug has three prongs. The hot wire brings the current. The neutral wire carries it back."),
         ("k3", "The round ground prong is a safety path. If a hot wire touches a metal case, the current flows to ground, instead of through you."),
         ("k4", "Here's key idea three. Every circuit has a breaker. If too much current flows, the wires could overheat, so the breaker cuts the power."),
         ("s1", "Let's try an example. A fifteen amp circuit runs at one hundred twenty volts. You plug in two fifteen hundred watt heaters."),
         ("s2", "Each heater draws fifteen hundred over one hundred twenty, which is twelve and a half amps."),
         ("s3", "In parallel, the currents add. Twelve and a half plus twelve and a half is twenty five amps. That's more than fifteen, so the breaker trips."),
         ("why", "Why it matters: more devices in parallel means more total current in the wires. Breakers stop the wires from getting dangerously hot."),
         ("m1", "A common mistake: thinking more devices in parallel means less current, like in series. In parallel, every device adds its own current."),
         ("try", "Now it's your turn. A one thousand watt microwave and an eight hundred watt toaster share a twenty amp circuit. Will the breaker trip?"),
         ("pause", PAUSE),
         ("ans1", "Together they use eighteen hundred watts. Eighteen hundred over one hundred twenty is fifteen amps."),
         ("ans2", "Fifteen amps is less than twenty, so the breaker holds. Both can run at once."),
         ("recap", "To recap: houses are wired in parallel. Hot brings the current, neutral returns it, and ground keeps you safe. Currents add, and breakers set the limit.")] + CUR(),
  scenes=[dict(from_="hook", section="WHAT WE'LL LEARN", diagram=house(), items=[it("hook", "Two heaters on one circuit → click! Why?", "bullet"),
               it("q", "Parallel wiring · hot, neutral, ground · breakers", "note")]),
          dict(from_="k1", section="KEY IDEAS", head="Hot, neutral, ground", diagram=PLUG, items=[it("k1", "Outlets in parallel: each gets 120 V", "bullet"),
               it("k2", "Hot brings current · neutral returns it", "bullet"), it("k3", "Ground: a safety path", "good")]),
          dict(from_="k4", section="KEY IDEAS", items=[it("k4", "Breaker: cuts power when the current is too high", "good")]),
          dict(from_="s1", section="WORKED EXAMPLE", head="Will it trip?", diagram=house(show2=2, total=("12.5 A", "25 A > 15 A: trips!", 2)), items=[
               it("s1", "15 A circuit · 120 V · two 1500 W heaters", "bullet"), it("s2", "1500 ÷ 120 = 12.5 A each", "eq"), it("s3", "12.5 + 12.5 = 25 A > 15 A → trips", "answer")]),
          dict(from_="why", section="WHY IT MATTERS", items=[it("why", "More devices → more current · breakers stop overheating", "good")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ More devices → less current   ✓ in parallel, currents add", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, items=[it("try", "1000 W microwave + 800 W toaster on a 20 A circuit → trip?", "bullet"),
               it("ans1", "1800 ÷ 120 = 15 A", "eq"), it("ans2", "15 A < 20 A → holds", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Parallel · hot, neutral, ground · currents add · breakers set the limit", "good")])])

# =====================================================================
# slx-24  Equivalent-resistance shortcuts
# =====================================================================
ok(12 / 4, 3); ok(12 * 4 / (12 + 4), 3); ok(1 / (1 / 6 + 1 / 3 + 1 / 2), 1); ok(100 + 100 * 100 / 200, 150)
def ladder(vals, show_last=None):
    n = len(vals); xs = [260 + i * (480 / max(n - 1, 1)) for i in range(n)]
    p = [comp("bat", (90, 110), (90, 470), "V"), wire((90, 110), (xs[-1], 110)), wire((90, 470), (xs[-1], 470))]
    for i, (x, v) in enumerate(zip(xs, vals)):
        sh = show_last if i == n - 1 else None
        p += [comp("R", (x, 110), (x, 470), f"{v} Ω", show=sh), flow([(x, 110), (x, 470)], n=6, v=50, color=BAD, sign="+", r=9, loop=False, show=sh)]
        if i < n - 1: p += [dot(x, 110, 11), dot(x, 470, 11)]
    return {"w": 860, "h": 540, "parts": p}
BUILD = {"w": 860, "h": 420, "parts": [H(comp("R", (110, 210), (290, 210), "100 Ω"), 1), H(comp("R", (330, 210), (510, 210), "100 Ω"), 1), H(comp("R", (550, 210), (730, 210), "100 Ω"), 1),
         lab(430, 360, "target: 150 Ω ?", 34, ACC, hide=1),
         S(wire((440, 210), (440, 110), (520, 110)), 1), S(wire((440, 210), (440, 310), (520, 310)), 1), S(comp("R", (520, 110), (720, 110), "100 Ω"), 1), S(comp("R", (520, 310), (720, 310), "100 Ω"), 1),
         S(wire((720, 110), (780, 110), (780, 310), (720, 310)), 1), S(wire((780, 210), (830, 210)), 1), S(dot(440, 210, 11), 1), S(dot(780, 210, 11), 1), lab(610, 400, "100 || 100 = 50 Ω", 30, ACC, show=1, hide=2),
         S(wire((60, 210), (160, 210)), 2), S(comp("R", (160, 210), (360, 210), "100 Ω"), 2), S(wire((360, 210), (440, 210)), 2),
         lab(430, 400, "100 + (100 || 100) = 100 + 50 = 150 Ω", 32, GOOD, show=2)]}
lesson(n=24, slug="resistance-shortcuts", kind="problem", screen="Parallel Resistance Shortcuts",
  title="Parallel Resistance Shortcuts: Equal R, Product Over Sum", topic="shortcuts for equivalent resistance: identical resistors, product over sum, sanity checks, and building a target value",
  tags=["equivalent resistance", "parallel resistors", "product over sum", "resistor shortcuts", "series and parallel", "build a resistance", "Ohm", "circuit basics"],
  lines=[("hook", "On a timed test, every second counts. These shortcuts let you find parallel resistance in your head, and catch mistakes instantly."),
         ("q", "Here's our challenge. Find the total resistance of four twelve ohm resistors in parallel. Then a twelve ohm and a four ohm in parallel."),
         ("strat1", "Here is our strategy. Use three shortcuts: one for equal resistors, one for any two resistors, and a quick sanity check."),
         ("k1", "Here's key concept one. Adding a resistor in parallel adds another path. More paths make it easier for current, so the total resistance drops."),
         ("k2", "So a parallel total is always smaller than the smallest resistor. And a series total is always bigger than the biggest one."),
         ("s1", "Let's start with step one. For identical resistors in parallel, divide one resistor by how many there are. Twelve over four is three ohms."),
         ("s2", "Now for step two. For two resistors in parallel, multiply them, then divide by their sum. Twelve times four is forty eight."),
         ("s3", "Twelve plus four is sixteen. Forty eight over sixteen is three ohms."),
         ("s4", "Sanity check. Three ohms is less than four, the smallest resistor. That passes."),
         ("s5", "For three resistors, like six, three, and two ohms, think in sixths. One sixth, plus two sixths, plus three sixths, is one. So the total is one ohm."),
         ("why", "Why does this work? In parallel, the paths add up, like extra lanes on a highway. Product over sum is that rule, worked out for two resistors."),
         ("m1", "A common mistake: adding parallel resistors like series ones. Twelve and four in parallel is not sixteen. It has to be less than four."),
         ("try", "Now it's your turn. You have three one hundred ohm resistors. Use all three to build exactly one hundred fifty ohms."),
         ("pause", PAUSE),
         ("ans1", "Put two of them in parallel. Two equal resistors in parallel give half, which is fifty ohms."),
         ("ans2", "Then add the third one in series. One hundred plus fifty is one hundred fifty ohms."),
         ("recap", "To recap: identical resistors, divide by how many. Two resistors, product over sum. And parallel is always less than the smallest.")] + CUR(),
  scenes=[dict(from_="hook", section="THE CHALLENGE", diagram=ladder([12, 12, 12, 12]), items=[it("hook", "Shortcuts for parallel resistance", "bullet"),
               it("q", "Four 12 Ω in parallel · then 12 Ω || 4 Ω", "note")]),
          dict(from_="strat1", section="STRATEGY", items=[it("strat1", "Equal resistors · product over sum · sanity check", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", head="More paths, less resistance", diagram=ladder([12, 12, 12, 12], show_last=0), items=[
               it("k1", "Another parallel path → less total resistance", "bullet"), it("k2", "Parallel < smallest · series > biggest", "good")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Three shortcuts", items=[it("s1", "Equal: 12 ÷ 4 = 3 Ω", "eq"), it("s2", "Two: (12 × 4) ÷ (12 + 4)", "eq"),
               it("s3", "= 48 ÷ 16 = 3 Ω", "answer"), it("s4", "Check: 3 < 4 ✓", "good"), it("s5", "6 || 3 || 2: 1/6 + 2/6 + 3/6 = 1 → 1 Ω", "eq")]),
          dict(from_="why", section="WHY IT WORKS", items=[it("why", "Parallel paths add like extra highway lanes", "good")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ 12 || 4 = 16 Ω   ✓ less than 4 Ω (it's 3 Ω)", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=BUILD, items=[it("try", "Three 100 Ω resistors → build exactly 150 Ω", "bullet"),
               it("ans1", "Two in parallel → 50 Ω", "eq"), it("ans2", "+ 100 Ω in series → 150 Ω", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Equal: ÷ n · two: product ÷ sum · parallel < smallest", "good")])])

if __name__ == "__main__":
    for L in LESSONS:
        d = write(L)
        print(d.name, len(L["lines"]), "lines", sum(len(t.split()) for _, t in L["lines"]), "words")
