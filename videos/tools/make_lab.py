"""Write the Circuit Lab hands-on lab videos lab-02..06: script.json, youtube.json and animation.html.

The pictures live in each video's hand-written lab.js, drawn with tools/hands-kit.js (digital hands, breadboard,
multimeter, parts). This script only writes the words, the YouTube text and the page that loads the two scripts.
usage: make_lab.py              write the files (keeps timeline.json and audio)
       make_lab.py --chapters   after rendering: fill each CHAPTERS block from timeline.json and re-apply the level label
"""
import json, pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent)); from levels_2027 import label, check_brackets
V = pathlib.Path(__file__).resolve().parent.parent

CTA = "Practice more circuits for free with the link below. See you next time!"
PAUSE = "Pause the video now and try it yourself!"
MIST = "Before we finish, watch out for two common mistakes."

VIDEOS = {
"lab-02-breadboard-hands-on": dict(
  title="Breadboard Hands-On: Your First LED Build, Step by Step",
  first="Science Olympiad Circuit Lab · hands-on lab 2: building your first circuit on a breadboard, one action at a time.",
  tags=["breadboard", "how to use a breadboard", "LED circuit", "jumper wires", "Circuit Lab", "Science Olympiad", "electronics for kids", "hands-on"],
  chapters=[("hook", "Our kit and the safety habit"), ("bend1", "Bend and trim the resistor"), ("push1", "Push parts in firmly"),
            ("led1", "Add the LED"), ("jump1", "Jumper wires: red and black"), ("check1", "Trace the loop"), ("power1", "Power up"),
            ("try", "Your turn (pause and try)"), ("mistakes", "Common mistakes"), ("recap", "Recap")],
  facts="""🔋 Build with the power OFF. The battery goes in last.
🦵 Bend the resistor's legs close to the body so they land four rows apart; trim very long legs, holding the end.
👇 Push parts straight down until they sit close to the board. A half-in leg may not touch the metal strip.
💡 The LED's long leg is plus. It shares a row with the resistor's end.
🔴⚫ Red jumpers for plus, black jumpers for minus.
☝️ Before power, trace the loop: + rail → red wire → resistor → LED → black wire → − rail. No part has both legs in one row.

Your turn: the LED's short leg is in row 8 but the black jumper starts in row 9, so the loop has a gap. Move the jumper into row 8.""",
  lines=[
    ("hook", "You know how a breadboard works. Now let's build on one, with our own hands, one step at a time."),
    ("kit", "Here's our kit. A breadboard, a nine volt battery with a snap, a resistor, a red LED, and two jumper wires."),
    ("rule", "First, a safety habit. The battery goes in last. We always build with the power off."),
    ("recall", "A quick reminder. The five holes in each numbered row are joined inside. The rails run along the edges."),
    ("bend1", "Step one. Bend the resistor's legs. Hold the body, and fold each leg straight down."),
    ("bend2", "Bend each leg close to the body, so the legs land four rows apart."),
    ("trim", "Very long legs can flop over and touch other parts. Trim them shorter with cutters, and hold the end so it doesn't fly."),
    ("push1", "Step two. Line the legs up over row three and row seven. Then push straight down, firmly."),
    ("push2", "Push until the body sits close to the board. A leg that's only half in may not touch the metal inside."),
    ("led1", "Step three. Find the LED's long leg. The long leg is the plus side."),
    ("led2", "Put the long leg in row seven, the same row as the resistor's end. Put the short leg in row eight."),
    ("jump1", "Step four. Jumper wires. Here's a good habit. Red wires for plus, and black wires for minus."),
    ("jump2", "Run a red jumper from the plus rail to row three."),
    ("jump3", "Then run a black jumper from row eight to the minus rail."),
    ("check1", "Step five. Before any power, trace the loop with your finger."),
    ("check2", "Plus rail, red wire, resistor, LED, black wire, minus rail. Each part shares a row with the next one."),
    ("check3", "Also make sure no part has both legs in the same row."),
    ("power1", "Step six. Now connect the battery. The red snap wire goes to the plus rail. The black one goes to the minus rail."),
    ("power2", "The LED lights up! If it doesn't, unplug the battery first, and then look again."),
    ("try", "Your turn! The LED's short leg is in row eight, but the black jumper starts in row nine. Will the LED light?"),
    ("pause", PAUSE),
    ("ans1", "No, it won't. Row eight and row nine aren't joined, so the loop has a gap."),
    ("ans2", "Move the black jumper into row eight, and the LED lights."),
    ("mistakes", MIST),
    ("m1", "The first mistake is a leg that's only half pushed in. The part looks fine, but it isn't connected."),
    ("m2", "The second mistake is a wire in the wrong rail. Plus and minus get mixed up, and the LED stays dark."),
    ("recap", "To recap: build with the power off, push parts in firmly, and use red for plus and black for minus."),
    ("recap2", "Trace the loop row by row, and connect the battery last."),
    ("cta", CTA)]),

"lab-03-multimeter-2": dict(
  title="Multimeter Part 2: Continuity Beep, Diode Test & the Fuse",
  first="Science Olympiad Circuit Lab · hands-on lab 3: three more multimeter tools, the continuity beep, the diode test and the fuse.",
  tags=["multimeter", "continuity test", "diode test", "multimeter fuse", "test an LED", "Circuit Lab", "Science Olympiad", "electronics for kids"],
  chapters=[("hook", "Three more tools"), ("c1", "Continuity beep"), ("d1", "Diode test"), ("f1", "The fuse"),
            ("try", "Your turn (pause and try)"), ("mistakes", "Common mistakes"), ("recap", "Recap")],
  facts="""🔊 Continuity (beep): power OFF first. Probes together → beep. A good wire beeps; a broken one shows OL. Two holes in the same breadboard row beep; different rows don't.
🔺 Diode test: red probe on the long leg, black on the short leg. The LED glows faintly and a red LED reads about 1.8 V. Blue and white LEDs read about 3 V: that's normal. Swapped probes read OL.
🧯 The fuse: the red lead in the mA jack + probes across a battery = a blown fuse. Symptom: the meter turns on but current always reads 0. Move the red lead back to VΩ every time.

Your turn: red probe on leg A reads 1.8 V, on leg B reads OL, so leg A is plus.""",
  lines=[
    ("hook", "In part one, we measured volts, ohms, and amps. Today, three more tools hiding on the same dial."),
    ("plan", "The continuity beep, the diode test, and the fuse inside the meter."),
    ("c1", "Let's start with continuity. Turn the dial to the beep symbol. The red lead stays in the V and ohm jack."),
    ("c2", "First, the power must be off. Unplug the battery before you test for continuity."),
    ("c3", "Touch the two probes together. Beep! That's the sound of a good connection."),
    ("c4", "Now let's test a jumper wire. Touch one probe to each end."),
    ("c5", "Beep! This wire is good."),
    ("c6", "Try the next wire. No beep, and the display shows O L. This wire is broken inside, so throw it away."),
    ("c7", "You can test a breadboard row the same way. Two holes in the same row beep. Holes in different rows don't."),
    ("d1", "Next, the diode test. Turn the dial to the diode symbol, a triangle pointing at a bar."),
    ("d2", "An LED is a diode. A diode lets current through in only one direction."),
    ("d3", "Touch the red probe to the long leg, and the black probe to the short leg."),
    ("d4", "The LED glows a tiny bit, and the display reads about one point eight volts for a red LED."),
    ("d5", "Other colors read higher. Blue and white LEDs read about three volts. That's normal, not broken."),
    ("d6", "Now swap the probes. The display shows O L. No current flows backward through an LED."),
    ("d7", "So the diode test finds the legs. When it glows, the red probe is on the plus leg."),
    ("f1", "Finally, the fuse. To measure current, the red lead goes in the milliamps jack, and the meter goes in series."),
    ("f2", "Inside, a tiny fuse protects the meter. Too much current melts its thin wire, and the circuit opens."),
    ("f3", "The easiest way to blow it is touching the probes across a battery while the red lead is in the milliamps jack."),
    ("f4", "Nothing slows the current down. It rushes through the meter, and pop! The fuse melts."),
    ("f5", "A blown fuse is sneaky. The meter still turns on, but the current always reads zero."),
    ("f6", "So when you finish measuring current, move the red lead back to the V and ohm jack. Every time."),
    ("try", "Your turn! An LED's legs were cut to the same length."),
    ("try_2", "With the red probe on leg A, the meter reads one point eight volts. With the red probe on leg B, it reads O L."),
    ("try_3", "Which leg is plus?"),
    ("pause", PAUSE),
    ("ans1", "Leg A is plus. The meter reads a voltage only when the red probe is on the plus leg."),
    ("ans2", "Mark leg A with a little bend, so you remember which way it goes in."),
    ("mistakes", MIST),
    ("m1", "The first mistake is testing continuity with the battery still connected. Always unplug the power first."),
    ("m2", "The second mistake is leaving the red lead in the milliamps jack. That's how fuses get blown."),
    ("recap", "To recap: a beep means connected, and O L means not connected."),
    ("recap2", "The diode test lights an LED and finds its plus leg. And after measuring current, move the red lead back."),
    ("cta", CTA)]),

"lab-04-soldering-basics": dict(
  title="Soldering for Kids: Safety First, Then the Shiny Volcano",
  first="Science Olympiad Circuit Lab · hands-on lab 4: soldering basics for home projects (Circuit Lab itself never uses soldering).",
  tags=["soldering", "how to solder", "soldering for kids", "soldering safety", "cold solder joint", "electronics projects", "electronics for kids"],
  chapters=[("hook", "Soldering and the Circuit Lab rule"), ("safe0", "Six safety rules"), ("kit", "The kit"), ("tin1", "Step by step"),
            ("try", "Your turn (pause and try)"), ("mistakes", "Common mistakes"), ("recap", "Recap")],
  facts="""⚠️ Science Olympiad Circuit Lab never uses soldering; the rules don't allow it. This video is for building projects at home.
🦺 Six rules: an adult with you · safety glasses · the tip is about 350 °C, hold only the handle · the iron goes back in its stand every time · lead-free solder and a fan or open window · wash your hands.
🔥 Steps: tin the tip → push the leg through and bend it → heat the pad AND the leg together → feed solder into the joint, not onto the iron → pull the solder away, then the iron, back in the stand → trim the leg.
🌋 A good joint is shiny and smooth, like a little volcano. A dull, lumpy ball is a cold joint: reheat it and add a little fresh solder.""",
  lines=[
    ("hook", "Soldering joins wires and parts with melted metal. It's how real gadgets are built."),
    ("rule", "First, an important note. Science Olympiad Circuit Lab never uses soldering. The rules don't allow it. This video is for building projects at home."),
    ("safe0", "Soldering is hot work, so safety comes first. Here are six rules."),
    ("s1", "One. Always have an adult with you."),
    ("s2", "Two. Wear safety glasses. Hot solder can spit."),
    ("s3", "Three. The tip is about three hundred fifty degrees Celsius. Never touch it, and hold the iron only by its handle."),
    ("s4", "Four. When you're not using the iron, put it back in its stand. Every single time."),
    ("s5", "Five. Use lead free solder, and use a fan or an open window to carry the smoke away."),
    ("s6", "Six. Wash your hands when you're done."),
    ("kit", "Here's the kit. A soldering iron in its stand, a damp sponge, solder wire, and a circuit board with copper pads."),
    ("tin1", "Step one. Tin the tip. Wipe it on the damp sponge, then melt a little solder onto it."),
    ("tin2", "A shiny tip carries heat much better."),
    ("place", "Step two. Push the part's leg through the hole, and bend it a little so it can't fall out."),
    ("heat", "Step three. Touch the iron to the pad and the leg together. Count to two while they heat up."),
    ("feed", "Step four. Feed the solder into the joint, on the side away from the iron. Not onto the iron."),
    ("flow", "The hot pad and leg melt the solder, and it flows all around them."),
    ("remove", "Step five. Pull the solder away first. Then lift the iron away, and put it back in its stand."),
    ("shiny", "A good joint is shiny and smooth, shaped like a little volcano around the leg."),
    ("trim", "Step six. Trim the extra leg just above the joint, and hold the end so it doesn't fly."),
    ("try", "Your turn! Look at these two joints. One is shiny and shaped like a cone."),
    ("try_2", "One is dull and lumpy, like a ball. Which one is good?"),
    ("pause", PAUSE),
    ("ans1", "The shiny volcano is good. The dull, lumpy ball is called a cold joint."),
    ("ans2", "A cold joint happens when the pad wasn't hot enough. Reheat it, and add a little fresh solder."),
    ("mistakes", MIST),
    ("m1", "The first mistake is melting solder on the iron and dripping it onto the joint. Heat the joint, and let the joint melt the solder."),
    ("m2", "The second mistake is setting the iron down on the table. Always put it back in its stand."),
    ("recap", "To recap: an adult, safety glasses, and the iron in its stand. Heat the pad and the leg, then feed in the solder."),
    ("recap2", "Look for a shiny volcano. And remember, there's no soldering at Circuit Lab competitions."),
    ("cta", CTA)]),

"lab-05-parts-kit": dict(
  title="Know Your Circuit Parts: Looks, Symbols & Which Way In",
  first="Science Olympiad Circuit Lab · hands-on lab 5: the parts in a Circuit Lab kit, what each looks like, its symbol, and which way it goes in.",
  tags=["electronic components", "circuit symbols", "LED", "resistor", "SPDT switch", "potentiometer", "relay", "fuse", "Circuit Lab", "Science Olympiad"],
  chapters=[("hook", "The parts box"), ("r1", "Resistor and LED"), ("b1", "Batteries, jumpers and clips"), ("s1", "Switches"),
            ("p1", "Potentiometer, fuse and relay"), ("try", "Your turn (pause and try)"), ("recap", "Recap")],
  facts="""Resistor: tan body, colored stripes, zigzag symbol, either way in.
LED: long leg plus, flat rim on the minus side, triangle-into-a-bar symbol with light arrows. It must go in the right way.
Battery: red wire plus, black wire minus; in the symbol the long line is plus.
Push button: connects only while pressed. SPST: two legs, open or closed. SPDT: three legs, the middle leg connects to one side or the other.
Potentiometer: three pins; the outer two are the ends, the middle is the wiper.
Fuse: a thin wire that melts if the current is too big; either way in.
Relay: a coil plus a switch; a small current in the coil flips a switch for a bigger circuit.""",
  lines=[
    ("hook", "A Circuit Lab station comes with a box of parts. Let's learn what each one looks like, its symbol, and which way it goes in."),
    ("r1", "This is a resistor. It has a tan body with colored stripes. The stripes tell its resistance."),
    ("r2", "Its symbol is a zigzag. A resistor has no plus or minus side, so it can go in either way."),
    ("l1", "This is an LED, a light emitting diode."),
    ("l2", "The long leg is plus. A flat spot on the rim marks the minus leg."),
    ("l3", "Its symbol is a triangle pointing into a bar, with two little arrows for light."),
    ("l3_2", "An LED must go in the right way, or it won't light."),
    ("b1", "This is a battery. A nine volt battery uses a snap. AA batteries sit in a holder."),
    ("b2", "The red wire is plus, and the black wire is minus. In the symbol, the long line is plus."),
    ("w1", "Jumper wires connect holes on a breadboard. Alligator clips grab onto a part's legs."),
    ("s1", "Now the switches. A push button connects only while you press it."),
    ("s2", "A simple on off switch, called S P S T, has two legs. It's either open or closed."),
    ("s3", "An S P D T switch has three legs. The middle leg connects to one side or the other."),
    ("p1", "A potentiometer also has three pins. The two outer pins are the ends of the resistor."),
    ("p2", "The middle pin is the wiper. It slides along the resistor when you turn the knob."),
    ("f1", "This is a fuse. A thin wire inside melts if the current gets too big, and the circuit opens."),
    ("f2", "Its symbol is a small box with a line through it. A fuse can go in either way."),
    ("y1", "Finally, a relay. Inside, there's a coil and a switch."),
    ("y2", "A small current in the coil makes a magnet, and the magnet flips the switch. So a small circuit can control a bigger one."),
    ("y3", "Two pins go to the coil. The other pins are the switch."),
    ("try", "Your turn! Which of these parts must go in the right way around? The resistor, the LED, or the fuse?"),
    ("pause", PAUSE),
    ("ans1", "Only the LED. It's a diode, so current flows through it only one way."),
    ("ans2", "Resistors and fuses work either way around."),
    ("recap", "To recap: learn each part's look and its symbol. LEDs and batteries have a plus side. Resistors and fuses don't."),
    ("recap2", "And three legs means a choice: the middle leg of an S P D T switch, or the wiper of a potentiometer."),
    ("cta", CTA)]),

"lab-06-safe-habits-troubleshooting": dict(
  title="Why Won't My LED Light? Safe Lab Habits & Troubleshooting",
  first="Science Olympiad Circuit Lab · hands-on lab 6: safe lab habits, and a step-by-step order for finding what's wrong with a circuit.",
  tags=["troubleshooting circuits", "LED not lighting", "electronics safety", "breadboard", "multimeter", "Circuit Lab", "Science Olympiad", "electronics for kids"],
  chapters=[("hook", "Four safe lab habits"), ("t0", "The troubleshooting order"), ("ex1", "Worked example"),
            ("try", "Your turn (pause and try)"), ("mistakes", "Common mistakes"), ("recap", "Recap")],
  facts="""🦺 Safe habits: power off while you wire, battery last · look for shorts (a wire straight from + to −) · a finger near (not on) the parts: warm or smelly, unplug right away · batteries only, never a wall outlet.
🔎 When nothing lights, check in this order:
1. the battery (DC volts: a 9 V battery reads close to 9 V)
2. the LED's direction (long leg on the plus side)
3. the rows (each part shares a row with the next)
4. loose wires (press each jumper in firmly)
5. the meter (battery unplugged, continuity beep on each wire and row)

Your turn: battery fine, rows right, but the LED's short leg is on the plus side, so it's in backward. Turn it around.""",
  lines=[
    ("hook", "Your circuit is built, but nothing lights up. Don't panic! Today, safe habits, and how to find the problem."),
    ("h0", "First, four safe lab habits."),
    ("h1", "One. Keep the power off while you wire. Connect the battery last."),
    ("h2", "Two. Before you connect the battery, look for shorts."),
    ("h2b", "A short is a wire that goes straight from plus to minus, with no part in between."),
    ("h3", "Three. After you power up, hold a finger near the parts, but not on them."),
    ("h3b", "If anything feels warm or smells funny, unplug the battery right away."),
    ("h4", "Four. Use only batteries. Never plug your project into a wall outlet."),
    ("t0", "Now, troubleshooting. When nothing works, check in this order."),
    ("t1", "Check one, the battery. Set your meter to DC volts, and measure it. A nine volt battery should read close to nine volts."),
    ("t2", "Check two, the LED's direction. Is the long leg on the plus side? If not, turn it around."),
    ("t3", "Check three, the rows. Does every part share a row with the next part? Trace the loop with your finger."),
    ("t4", "Check four, loose wires. Press each jumper in firmly. A wire that's only half in isn't connected."),
    ("t5", "Check five, the meter. Unplug the battery, then use the continuity beep to test each wire and row."),
    ("ex1", "Let's try it. This LED circuit is dark."),
    ("ex2", "The battery reads nine point three volts. That's fine."),
    ("ex3", "The LED's long leg is on the plus side. That's fine too."),
    ("ex4", "Now the rows. The resistor ends in row six, but the LED starts in row seven. Found it!"),
    ("ex5", "Unplug the battery. Move the resistor's leg into row seven, plug the battery back in, and the LED lights up."),
    ("try", "Your turn! An LED circuit is dark. The battery reads nine volts, and the rows are right."),
    ("try_2", "But the LED still won't light. Look closely at the board. What's wrong?"),
    ("pause", PAUSE),
    ("ans1", "The LED is in backward. Its short leg is on the plus side, and it only lets current through one way."),
    ("ans2", "Turn it around, so the long leg is on the plus side, and it lights."),
    ("mistakes", MIST),
    ("m1", "The first mistake is changing wires with the battery still connected. Unplug it first."),
    ("m2", "The second mistake is checking things at random. Follow the same order every time, so you don't miss anything."),
    ("recap", "To recap: keep the power off while wiring, look for shorts, and check for warm parts."),
    ("recap2", "If it doesn't work, check the battery, the LED, the rows, the loose wires, and then use the meter."),
    ("cta", CTA)]),
}

TAIL = """
Use batteries only. Never practice on wall outlets.

🎮 Practice free with interactive games (no sign-up):
https://pinkdragon09.github.io/kids_learning_games/

Original practice material. Not affiliated with or endorsed by Science Olympiad, Inc.

Narration is an AI voice clone of Helen's own voice.

#CircuitLab #ScienceOlympiad #Electronics #HandsOn #Physics"""

HTML = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{title} · animation</title>
<meta name="viewport" content="width=device-width, initial-scale=1">
<style>
  html, body {{ margin: 0; height: 100%; background: #10241f; }}
  body {{ display: grid; place-items: center; font-family: system-ui, sans-serif; }}
  canvas {{ width: 100vw; max-height: 100vh; aspect-ratio: 16 / 9; display: block; object-fit: contain; }}
  #play {{ position: fixed; inset: 0; margin: auto; width: 200px; height: 200px; border-radius: 50%;
          border: 0; background: #176851; color: #fff; font-size: 32px; font-weight: 800; cursor: pointer;
          box-shadow: 0 12px 40px rgba(0,0,0,.4); }}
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
<script src="../tools/hands-kit.js"></script>
<script src="lab.js"></script>
</body>
</html>
"""

def chapters_block(name, v):
    tl = V / name / "timeline.json"
    if not tl.exists(): return "CHAPTERS\n" + "\n".join(f"0:00 {c}" for _, c in v["chapters"][:1])
    L = {l["id"]: l["start"] for l in json.loads(tl.read_text())["lines"]}
    fmt = lambda t: f"{int(t) // 60}:{int(t) % 60:02d}"
    out = []
    for i, (lid, c) in enumerate(v["chapters"]):
        t = 0.0 if i == 0 else max(0.0, L[lid] - .3)
        if out and t - out[-1][0] < 10: continue
        out.append((t, c))
    return "CHAPTERS\n" + "\n".join(f"{fmt(t)} {c}" for t, c in out)

for name, v in VIDEOS.items():
    d = V / name; d.mkdir(exist_ok=True)
    words = sum(len(t.split()) for _, t in v["lines"])
    if "--chapters" not in sys.argv:
        (d / "script.json").write_text(json.dumps({"title": v["title"], "size": [1920, 1080], "lead": .6, "gap": .9, "tail": 3.0,
            "lines": [{"id": i, "text": t} for i, t in v["lines"]]}, ensure_ascii=False, indent=1) + "\n")
        (d / "animation.html").write_text(HTML.format(title=v["title"]))
    desc = v["first"] + "\n\n" + chapters_block(name, v) + "\n\n" + v["facts"] + "\n" + TAIL
    y = {"title": v["title"], "description": desc, "tags": v["tags"], "categoryId": "27", "containsSyntheticMedia": True}
    y = label(name, y); check_brackets(y)
    (d / "youtube.json").write_text(json.dumps(y, ensure_ascii=False, indent=2) + "\n")
    print(name, words, "words |", y["title"])
