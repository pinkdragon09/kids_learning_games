"""Generate the Math Basics Shorts bms-NN (1080x1920, under 60 s): one big math idea per Short,
for ages 8 to 12, starting from intuition. Plan: videos/bms-plan.md. All content is original.
Drawn by tools/lesson-kit.js (LESSON.portrait, LESSON.cover shows the first scene at t = 0).
usage: make_bms.py [prefix ...] [--force]     e.g. make_bms.py bms-01 bms-02
"""
import json, re, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from make_hdx import lab, rect, arrow, circ, it, check, kw_, INK, MUTED, ACC, GOOD, BAD
from make_mcx import HEAD_P, curve
from levels_2027 import check_brackets

ROOT = pathlib.Path(__file__).resolve().parent.parent
CTA = "Want more? Practice free in Algebra Arcade. The link is in the description!"
AA = ("➕ More free practice: Algebra Arcade (runs in your browser, no sign-up):\n"
      "https://pinkdragon09.github.io/kids_learning_games/math/algebra-arcade/\n\n")
HELEN = "Narration is an AI voice clone of Helen's own voice."
ORIG = "Original lesson made for this channel."
SUF = " | Math Basics #Shorts"
BLUE, RED, GOLD, GREY, CHOC = "#4a7fe0", "#e05a4f", "#f2b705", "#b9b3c8", "#8a5a3c"
VIDS = []
def video(**d): VIDS.append(d); return d
def xout(x, y, s=60, **kw): return kw_({"k": "xout", "at": [x, y], "s": s}, kw)
W, H = 900, 640

def numline(lo, hi, y=330, x0=70, x1=830, show=None, hi_zero=True, size=30):
    u = (x1 - x0) / (hi - lo); X = lambda v: x0 + (v - lo) * u
    parts = [curve([x0 - 30, y], [x1 + 30, y], color=INK, w=5, show=show)]
    for v in range(lo, hi + 1):
        col = ACC if v == 0 and hi_zero else (RED if v < 0 else BLUE)
        parts += [curve([X(v), y - 14], [X(v), y + 14], color=INK, w=4, show=show), lab(X(v), y + 50, ("−" if v < 0 else "") + str(abs(v)), size, col, show=show)]
    return parts, X

# ---------------------------------------------------------------- 01 zero
check(305 // 10 % 10, 0); check(700 * 0 + 4, 4)
def plate(show_x):
    out = [circ(450, 230, 190, "#fff7e6", stroke=GREY)]
    for i, x in enumerate((340, 450, 560)):
        out += [circ(x, 230, 50, CHOC), circ(x - 15, 215, 8, "#5a3420"), circ(x + 18, 245, 7, "#5a3420"), xout(x, 230, 70, show=show_x)]
    return out + [lab(450, 500, "3 − 3 = 0", 64, ACC, show=show_x), lab(450, 580, "nothing there", 36, MUTED, show=show_x)]
def cols(heads, digits, x0=120, w=220, y=150, hi=None, show=None):
    out = []
    for i, (h, d) in enumerate(zip(heads, digits)):
        x = x0 + i * w
        out += [rect(x, y, w - 20, 70, h, "#ece4fb", 28, ACC, stroke=False, r=12, show=show),
                rect(x, y + 90, w - 20, 160, d, "#fff3c4" if hi == i else "#ffffff", 110, INK, stroke=GREY, r=16, show=show)]
    return out
video(id="bms-01", slug="what-is-zero", title="What Is Zero?", tag="ZERO",
  topic="what zero really means: nothing there, and a placeholder",
  blurb="Zero has two jobs. It means nothing is there (eat all 3 cookies and 0 are left), and it holds a place: in 305 the 0 says there are no tens. Take it out and you get 35, a different number.\nAdding 0 changes nothing. Multiplying by 0 always gives 0.\n\n",
  tags=["zero", "place value", "number sense", "math basics", "math for kids", "elementary math"],
  lines=[("hook", "What is zero? It looks like nothing, but it has two big jobs."),
         ("s1", "Job one: zero means nothing there. Eat all three cookies, and you have zero left."),
         ("s2", "Job two: zero holds a place. In three hundred five, the zero says there are no tens."),
         ("s3", "Take it out, and you get thirty five. A totally different number!"),
         ("s4", "Now, add zero, and nothing changes. Multiply by zero, and you always get zero."),
         ("pause", "Your turn! What is seven hundred times zero, plus four?"),
         ("answer", "It's four! Seven hundred times zero is zero. Then add four."),
         ("recap", "Zero means nothing there, and it holds a place. Small number, big job!"),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="BIG IDEA", diagram={"w": W, "h": H, "parts": plate(1)},
               items=[it("hook", "Zero has two jobs", "bullet"), it("s1", "Job 1: nothing there", "good")]),
          dict(from_="s2", section="ZERO HOLDS A PLACE", diagram={"w": W, "h": H, "parts": cols(["hundreds", "tens", "ones"], ["3", "0", "5"], hi=1) + [
                   lab(450, 480, "305", 72, INK), lab(450, 570, "without the 0: 35  ✗", 48, BAD, show=1)]},
               items=[it("s2", "Job 2: in 305, the 0 means no tens", "good"), it("s3", "Remove it: 35, a different number!", "warn"), it("s4", "7 + 0 = 7  ·  7 × 0 = 0")]),
          dict(from_="pause", section="YOUR TURN", pause=True, diagram={"w": W, "h": H, "parts": [
                   lab(450, 200, "700 × 0 + 4 = ?", 80, INK), lab(450, 360, "= 0 + 4", 70, MUTED, show=1), lab(450, 500, "= 4", 96, GOOD, show=1)]},
               items=[it("pause", "700 × 0 + 4 = ?", "bullet"), it("answer", "4!", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Zero: nothing there, and a placeholder", "good"), it("recap", "Small number, big job!", "note")])])

# ---------------------------------------------------------------- 02 the negative sign
check(2 - 5, -3)
nl02, X02 = numline(-6, 6)
nl02c, X02c = numline(-6, 6)
def thermo(show_lo):
    out = [rect(140, 40, 90, 520, None, "#ffffff", stroke=GREY, r=45), circ(185, 580, 70, RED)]
    for v, y in ((10, 120), (0, 300), (-10, 480)):
        out += [curve([230, y], [270, y], color=INK, w=4), lab(290, y + 2, ("−" if v < 0 else "") + f"{abs(v)}°", 40, BLUE if v > 0 else (ACC if v == 0 else RED), "left")]
    out += [rect(160, 300, 50, 280, None, RED, stroke=False, r=20, hide=0), rect(160, 480, 50, 100, None, RED, stroke=False, r=20, show=0)]
    out += [lab(650, 200, "10 below zero", 44, INK), lab(650, 280, "= −10°", 64, RED), lab(650, 430, "−10  is less than  −2", 40, BAD, show=1), lab(650, 500, "(farther left)", 32, MUTED, show=1)]
    return out
video(id="bms-02", slug="what-is-the-negative-sign", title="What Does a Negative Sign Mean?", tag="NEGATIVE NUMBERS",
  topic="what the negative sign means, on a number line and a thermometer",
  blurb="On a number line, 0 sits in the middle. Positive numbers go right, negative numbers go left, below zero. −5 means five steps left of 0.\nTen below zero on a thermometer is −10°. And −10 is less than −2, because it is farther left.\nTry it: start at 2 and go 5 steps left. You land on −3.\n\n",
  tags=["negative numbers", "number line", "integers", "math basics", "math for kids", "elementary math"],
  lines=[("hook", "What does the little dash in negative five really mean? Picture a number line."),
         ("s1", "Zero sits in the middle. Positive numbers go right. Negative numbers go left, below zero."),
         ("s2", "So negative five means five steps to the left of zero."),
         ("s3", "Now, think of a thermometer. Ten below zero is negative ten degrees. Brr!"),
         ("m1", "Careful: negative ten is less than negative two. It's farther left, and colder."),
         ("pause", "Your turn! Start at two and go five steps left. Where do you land?"),
         ("answer", "Negative three! Two steps reach zero, then three more steps past it."),
         ("recap", "The negative sign means below zero, on the left side of the number line."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="BIG IDEA", diagram={"w": W, "h": H, "parts": nl02 + [
                   lab(X02(-3), 200, "← negative", 40, RED, show=1), lab(X02(3), 200, "positive →", 40, BLUE, show=1),
                   arrow([X02(0), 450], [X02(-5), 450], RED, show=2), circ(X02(-5), 330, 20, RED, show=2), lab(X02(-2.5), 530, "5 steps left", 40, RED, show=2)]},
               items=[it("hook", "What does − mean in −5?", "bullet"), it("s1", "Left of 0: negative · Right: positive"), it("s2", "−5 = five steps left of 0", "good")]),
          dict(from_="s3", section="REAL LIFE", diagram={"w": W, "h": H, "parts": thermo(0)},
               items=[it("s3", "10 below zero = −10°"), it("m1", "−10 is less than −2!", "warn")]),
          dict(from_="pause", section="YOUR TURN", pause=True, diagram={"w": W, "h": H, "parts": nl02c + [
                   circ(X02c(2), 330, 20, BLUE), lab(X02c(2), 230, "start", 36, BLUE),
                   arrow([X02c(2), 450], [X02c(-3), 450], RED, show=1), circ(X02c(-3), 330, 22, GOOD, show=1), lab(X02c(-3), 230, "−3", 56, GOOD, show=1)]},
               items=[it("pause", "Start at 2, go 5 steps left", "bullet"), it("answer", "−3!", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Negative = below zero", "good"), it("recap", "Left side of the number line", "note")])])

# ---------------------------------------------------------------- 03 fractions
check((3, 4), (3, 4)); from fractions import Fraction as _F; check(_F(2, 8), _F(1, 4))
def bar(n, shade, y=120, x0=90, x1=810, h=150, show=None, col=GOLD, sh_show=None):
    w = (x1 - x0) / n; out = []
    for i in range(n):
        out.append(rect(x0 + i * w, y, w, h, None, "#ffffff", stroke=CHOC, r=6, show=show))
        if i < shade: out.append(rect(x0 + i * w, y, w, h, None, col, stroke=CHOC, r=6, show=sh_show))
    return out
P03 = bar(4, 1, sh_show=1) + [rect(90 + 180, 120, 180, 150, None, GOLD, stroke=CHOC, r=6, show=3), rect(90 + 360, 120, 180, 150, None, GOLD, stroke=CHOC, r=6, show=3),
    lab(180, 330, "1/4", 44, CHOC, show=1, hide=3),
    lab(330, 450, "1", 110, INK, show=2, hide=3), lab(330, 450, "3", 110, GOOD, show=3), curve([280, 515], [380, 515], color=INK, w=7, show=2), lab(330, 590, "4", 110, INK, show=2),
    lab(420, 450, "← how many you take", 36, ACC, "left", show=2), lab(420, 590, "← equal parts", 36, ACC, "left", show=2)]
video(id="bms-03", slug="what-is-a-fraction", title="What Is a Fraction?", tag="FRACTIONS",
  topic="what a fraction means: equal parts of one whole",
  blurb="A fraction shares one whole into equal parts. Cut a chocolate bar into 4 equal pieces: each piece is 1/4. The bottom number says how many equal parts; the top says how many you take. Three pieces is 3/4.\nThe parts must be equal: two uneven pieces are not halves.\nTry it: a bar cut into 8 equal parts, eat 2. That's 2/8, the same as 1/4.\n\n",
  tags=["fractions", "equal parts", "numerator and denominator", "math basics", "math for kids", "elementary math"],
  lines=[("hook", "What is a fraction? It's a way to split one whole into equal parts."),
         ("s1", "Cut a chocolate bar into four equal pieces. Each piece is one fourth."),
         ("s2", "The bottom number says how many equal parts. The top says how many you take."),
         ("s3", "Take three pieces, and you have three fourths of the bar."),
         ("m1", "Careful: the parts must be equal. Two uneven pieces are not halves!"),
         ("pause", "Your turn! A bar has eight equal pieces. You eat two. What fraction is that?"),
         ("answer", "Two eighths! And that's the same amount as one fourth."),
         ("recap", "A fraction is equal parts of a whole. Bottom: the parts. Top: how many you take."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="BIG IDEA", diagram={"w": W, "h": H, "parts": P03},
               items=[it("hook", "Fraction = equal parts of one whole", "bullet"), it("s1", "4 equal pieces: each is 1/4"),
                      it("s2", "Bottom: equal parts · Top: parts you take", "good"), it("s3", "3 pieces = 3/4")]),
          dict(from_="m1", section="COMMON MISTAKE", diagram={"w": W, "h": H, "parts": [
                   rect(90, 110, 540, 150, None, GOLD, stroke=CHOC, r=6), rect(630, 110, 180, 150, None, "#ffffff", stroke=CHOC, r=6), lab(450, 320, "not halves  ✗", 48, BAD),
                   rect(90, 400, 360, 150, None, GOLD, stroke=CHOC, r=6), rect(450, 400, 360, 150, None, "#ffffff", stroke=CHOC, r=6), lab(450, 610, "halves  ✓", 48, GOOD)]},
               items=[it("m1", "The parts must be equal!", "warn")]),
          dict(from_="pause", section="YOUR TURN", pause=True, diagram={"w": W, "h": H, "parts": bar(8, 2, y=150, sh_show=1) + [
                   lab(450, 420, "2/8", 90, GOOD, show=1), lab(450, 540, "= 1/4", 70, ACC, show=1)]},
               items=[it("pause", "8 equal pieces, eat 2: what fraction?", "bullet"), it("answer", "2/8 = 1/4", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Equal parts of one whole", "good"), it("recap", "Bottom: the parts · Top: how many you take", "note")])])

# ---------------------------------------------------------------- 04 powers
check(2 ** 3, 8); check(2 ** 10, 1024); check(3 ** 4, 81); check([2 ** k for k in range(1, 5)], [2, 4, 8, 16])
def bars04():
    out = []
    for k in range(1, 11):
        v = 2 ** k; h = max(6, v / 1024 * 470); x = 60 + (k - 1) * 80; s = 0 if k <= 4 else 1
        out += [rect(x, 560 - h, 60, h, None, ACC if k < 10 else GOOD, stroke=False, r=8, show=s), lab(x + 30, 545 - h - 18, str(v), 26 if v < 1000 else 30, INK, show=s),
                lab(x + 30, 600, f"2{'¹²³⁴⁵⁶⁷⁸⁹'[k - 1] if k < 10 else '¹⁰'}", 30, MUTED, show=s)]
    return out
video(id="bms-04", slug="what-is-a-power", title="What Is a Power?", tag="POWERS",
  topic="what a power (exponent) means: repeated multiplication that grows fast",
  blurb="A power is repeated multiplication. 2³ means 2 × 2 × 2 = 8. The big number is the base; the small raised number, the exponent, says how many copies to multiply.\nCareful: 2³ is 8, not 2 × 3 = 6.\nPowers grow fast: 2, 4, 8, 16, … and 2¹⁰ = 1024.\nTry it: 3⁴ = 3 × 3 × 3 × 3 = 81.\n\n",
  tags=["exponents", "powers", "repeated multiplication", "math basics", "math for kids", "elementary math"],
  lines=[("hook", "What does two to the tenth mean? And why is it more than one thousand?"),
         ("s1", "A power is repeated multiplication. Two to the third means two times two times two."),
         ("s2", "The big number is the base. The small raised number says how many copies."),
         ("m1", "Careful: two to the third is eight, not six. It's not two times three!"),
         ("s3", "Now watch powers grow. Start with two. Then four, eight, sixteen. Doubling every time."),
         ("s4", "By two to the tenth, you reach one thousand twenty four!"),
         ("pause", "Your turn! What is three to the fourth?"),
         ("answer", "Eighty one! Three times three is nine. Times three, twenty seven. Times three, eighty one."),
         ("recap", "A power multiplies the base by itself, again and again. It grows fast!"),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="BIG IDEA", diagram={"w": W, "h": H, "parts": [
                   lab(330, 220, "2", 200, INK), lab(420, 120, "3", 100, ACC), lab(450, 420, "= 2 × 2 × 2 = 8", 64, GOOD, show=1),
                   lab(330, 350, "base", 36, MUTED, show=2), lab(560, 110, "← how many copies", 34, ACC, "left", show=2),
                   lab(450, 560, "not 2 × 3 = 6  ✗", 48, BAD, show=3)]},
               items=[it("hook", "What does 2¹⁰ mean?", "bullet"), it("s1", "2³ = 2 × 2 × 2 = 8"), it("s2", "Base 2 · exponent 3 = how many copies", "good"), it("m1", "2³ is 8, not 6!", "warn")]),
          dict(from_="s3", section="WATCH IT GROW", diagram={"w": W, "h": H, "parts": bars04()},
               items=[it("s3", "2, 4, 8, 16, … doubling"), it("s4", "2¹⁰ = 1024", "answer")]),
          dict(from_="pause", section="YOUR TURN", pause=True, diagram={"w": W, "h": H, "parts": [
                   lab(450, 180, "3⁴ = ?", 110, INK), lab(450, 360, "3 × 3 × 3 × 3", 70, MUTED, show=1), lab(450, 500, "= 81", 100, GOOD, show=1)]},
               items=[it("pause", "3⁴ = ?", "bullet"), it("answer", "3 × 3 × 3 × 3 = 81", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Power = repeated multiplication", "good"), it("recap", "It grows fast!", "note")])])

# ---------------------------------------------------------------- 05 place value
check(342, 300 + 40 + 2); check(5600 // 100 % 10 * 100, 600)
video(id="bms-05", slug="what-is-place-value", title="What Is Place Value?", tag="PLACE VALUE",
  topic="place value: where a digit sits decides what it is worth",
  blurb="Each spot in a number has a value: ones, tens, hundreds. One place to the left is worth ten times more, so the 2 in 200 is worth more than the 2 in 20.\n342 = 3 hundreds + 4 tens + 2 ones = 300 + 40 + 2.\nTry it: in 5,600 the 6 is worth 600.\n\n",
  tags=["place value", "ones tens hundreds", "number sense", "math basics", "math for kids", "elementary math"],
  lines=[("hook", "Why is the two in two hundred worth more than the two in twenty?"),
         ("s1", "Each spot in a number has a value. Ones, then tens, then hundreds."),
         ("s2", "Move one spot left, and a digit is worth ten times more."),
         ("s3", "So in three hundred forty two, the three means three hundreds. That's three hundred."),
         ("s4", "The four means four tens, or forty. The two is just two ones."),
         ("pause", "Your turn! In five thousand six hundred, what is the six worth?"),
         ("answer", "Six hundred! It sits in the hundreds place."),
         ("recap", "Where a digit sits decides what it's worth. Each place to the left is ten times bigger."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="BIG IDEA", diagram={"w": W, "h": H, "parts": cols(["hundreds", "tens", "ones"], ["2", "0", "0"], x0=220, w=210, y=60, hi=0) + [
                   rect(430, 400, 190, 160, "2", "#fff3c4", 110, INK, stroke=GREY, r=16), rect(640, 400, 190, 160, "0", "#ffffff", 110, INK, stroke=GREY, r=16),
                   lab(110, 235, "200", 56, ACC), lab(110, 480, "20", 56, ACC),
                   lab(450, 600, "one place left = 10 times more", 40, GOOD, show=2)]},
               items=[it("hook", "Why is 2 worth more in 200 than in 20?", "bullet"), it("s1", "ones · tens · hundreds"), it("s2", "One place left = 10 times more", "good")]),
          dict(from_="s3", section="READ THE NUMBER", diagram={"w": W, "h": H, "parts": cols(["hundreds", "tens", "ones"], ["3", "4", "2"]) + [
                   lab(220, 470, "300", 60, ACC), lab(440, 470, "40", 60, ACC, show=1), lab(660, 470, "2", 60, ACC, show=1),
                   lab(450, 580, "300 + 40 + 2 = 342", 54, GOOD, show=1)]},
               items=[it("s3", "3 hundreds = 300"), it("s4", "4 tens = 40 · 2 ones = 2")]),
          dict(from_="pause", section="YOUR TURN", pause=True, diagram={"w": W, "h": H, "parts": cols(["thousands", "hundreds", "tens", "ones"], ["5", "6", "0", "0"], x0=30, w=210) + [
                   rect(240, 240, 190, 160, None, "#fff3c4", stroke=GOLD, r=16, show=1), lab(335, 330, "6", 110, INK, show=1), lab(335, 500, "= 600", 70, GOOD, show=1)]},
               items=[it("pause", "In 5,600, what is the 6 worth?", "bullet"), it("answer", "600", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Where a digit sits decides its value", "good"), it("recap", "Each place left: 10 times bigger", "note")])])

# ---------------------------------------------------------------- 06 decimals
check((0.5 > 0.15, 0.7 > 0.65, 3 + 5 / 10), (True, True, 3.5))
def halfstrip(x0, x1, k, y, h, show=None, col=GOLD):   # k and a half tenths shaded, on top of a 10-strip bar
    w = (x1 - x0) / 10; return [rect(x0 + k * w, y, w / 2, h, None, col, stroke=CHOC, r=4, show=show)]
P06 = [rect(250, 30, 150, 150, "3", "#ffffff", 110, INK, stroke=GREY, r=16), lab(450, 120, ".", 140, BAD), rect(500, 30, 150, 150, "5", "#ffffff", 110, INK, stroke=GREY, r=16),
       lab(325, 220, "wholes", 34, ACC, show=1), lab(575, 220, "tenths", 34, ACC, show=2)]
for i, x in enumerate((40, 220, 400)): P06.append(rect(x, 300, 160, 160, None, GOLD, stroke=CHOC, r=8, show=1))
P06 += bar(10, 5, y=300, x0=600, x1=860, h=160, show=2, sh_show=3) + [lab(240, 520, "3 wholes", 36, INK, show=1), lab(730, 520, "5 tenths", 36, INK, show=2), lab(450, 600, "3.5 = three and a half", 44, GOOD, show=3)]
video(id="bms-06", slug="what-is-a-decimal", title="What Is a Decimal?", tag="DECIMALS",
  topic="what the decimal point means: wholes on the left, tenths on the right",
  blurb="The decimal point is a wall between whole things and pieces of one. The first spot after the dot is tenths: one whole cut into 10 equal parts. So 3.5 is 3 wholes and 5 tenths, three and a half.\nCareful: 0.5 is bigger than 0.15. Compare the tenths first.\nTry it: 0.7 is bigger than 0.65, because 7 tenths beats 6 tenths.\n\n",
  tags=["decimals", "tenths", "decimal point", "math basics", "math for kids", "elementary math"],
  lines=[("hook", "What does the dot in three point five mean? It's a tiny wall between wholes and parts."),
         ("s1", "Left of the dot are whole things. Right of the dot are pieces of one."),
         ("s2", "The first spot after the dot is tenths. Cut one whole into ten equal parts."),
         ("s3", "So three point five is three wholes and five tenths. That's three and a half!"),
         ("m1", "Careful: zero point five is bigger than zero point one five. Compare the tenths first."),
         ("pause", "Your turn! Which is bigger, zero point seven, or zero point six five?"),
         ("answer", "Zero point seven! Seven tenths is more than six tenths."),
         ("recap", "The dot splits wholes from parts. Each spot to the right is ten times smaller."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="BIG IDEA", diagram={"w": W, "h": H, "parts": P06},
               items=[it("hook", "The dot: wholes | parts", "bullet"), it("s1", "Left: wholes · Right: parts"), it("s2", "First spot after the dot: tenths"), it("s3", "3.5 = 3 wholes + 5 tenths", "good")]),
          dict(from_="m1", section="COMMON MISTAKE", diagram={"w": W, "h": H, "parts": bar(10, 5, y=90, h=130) + bar(10, 1, y=360, h=130) + halfstrip(90, 810, 1, 360, 130) + [
                   lab(450, 280, "0.5 = 5 tenths", 46, GOOD), lab(450, 550, "0.15 = 1 and a half tenths", 46, BAD), lab(450, 620, "0.5 is bigger!", 40, INK)]},
               items=[it("m1", "0.5 is bigger than 0.15", "warn"), it("m1", "Compare tenths first", "note")]),
          dict(from_="pause", section="YOUR TURN", pause=True, diagram={"w": W, "h": H, "parts": bar(10, 7, y=90, h=130, sh_show=1) + bar(10, 6, y=360, h=130, sh_show=1) + halfstrip(90, 810, 6, 360, 130, show=1) + [
                   lab(450, 280, "0.7", 50, INK), lab(450, 550, "0.65", 50, INK), lab(450, 620, "0.7 is bigger ✓", 44, GOOD, show=1)]},
               items=[it("pause", "Bigger: 0.7 or 0.65?", "bullet"), it("answer", "0.7!", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "The dot splits wholes from parts", "good"), it("recap", "Each spot right: 10 times smaller", "note")])])

# ---------------------------------------------------------------- 07 percent
check((25 / 100, 80 // 10), (0.25, 8))
def grid07():
    out = []
    for i in range(100):
        r, c = divmod(i, 10); x, y = 200 + c * 50, 20 + r * 50
        out.append(rect(x, y, 50, 50, None, "#ffffff", stroke=GREY, r=2))
        if i < 25: out.append(rect(x, y, 50, 50, None, GOLD, stroke=CHOC, r=2, show=1))
        elif i < 50: out.append(rect(x, y, 50, 50, None, "#f7d56b", stroke=CHOC, r=2, show=3))
    return out + [lab(450, 580, "25% = 25 out of 100", 46, ACC, show=2, hide=3), lab(450, 580, "50% = half", 50, GOOD, show=3)]
def bar80(show_hi):
    out = []
    for i in range(10):
        out += [rect(60 + i * 78, 260, 78, 130, "$8" if i == 0 else None, GOLD if i == 0 else "#ffffff", 34, INK, stroke=CHOC, r=6, show=show_hi if i == 0 else None)]
        if i == 0: out.append(rect(60, 260, 78, 130, None, "#ffffff", stroke=CHOC, r=6, hide=show_hi))
    return out + [lab(450, 120, "10% of $80 = ?", 70, INK), curve([60, 230], [840, 230], color=MUTED, w=4), lab(450, 200, "$80 in 10 equal parts", 32, MUTED, show=0),
                  lab(450, 520, "$80 ÷ 10 = $8", 64, GOOD, show=show_hi)]
video(id="bms-07", slug="what-is-a-percent", title="What Is a Percent?", tag="PERCENT",
  topic="what percent means: out of one hundred",
  blurb="Percent means \"out of one hundred.\" Color 25 squares of a 100-square grid and you've colored 25%. 50% is half the grid; 100% is the whole thing.\nQuick trick: 10% of any number is that number divided by 10.\nTry it: 10% of $80 is $8.\n\n",
  tags=["percent", "percentages", "out of one hundred", "math basics", "math for kids", "elementary math"],
  lines=[("hook", "What does percent mean? It's just a fancy way to say out of one hundred."),
         ("s1", "Here's a grid of one hundred squares. Let's color twenty five of them gold."),
         ("s2", "That's twenty five percent. Twenty five out of every hundred."),
         ("s3", "Fifty percent is half the grid. One hundred percent is the whole thing, every single square."),
         ("s4", "Now, a quick trick. Ten percent of any number? Just divide it by ten."),
         ("pause", "Your turn! What is ten percent of eighty dollars?"),
         ("answer", "Eight dollars! Eighty divided by ten is eight."),
         ("recap", "Percent means out of one hundred. Fifty percent is half, and ten percent is one tenth."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="BIG IDEA", diagram={"w": W, "h": H, "parts": grid07()},
               items=[it("hook", "Percent = out of 100", "bullet"), it("s1", "Color 25 of 100 squares"), it("s2", "25 out of 100 = 25%", "good"), it("s3", "50% = half · 100% = all")]),
          dict(from_="s4", section="YOUR TURN", pause=True, diagram={"w": W, "h": H, "parts": bar80(2)},
               items=[it("s4", "10% of a number: divide by 10", "good"), it("pause", "10% of $80 = ?", "bullet"), it("answer", "$8!", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Percent = out of 100", "good"), it("recap", "50% is half · 10% is one tenth", "note")])])

# ---------------------------------------------------------------- 08 order of operations
check((2 + 3 * 4, (2 + 3) * 4, 10 - 2 * 3), (14, 20, 4))
video(id="bms-08", slug="order-of-operations", title="Which Comes First: Order of Operations", tag="ORDER OF OPERATIONS",
  topic="the order of operations: parentheses, then multiply and divide, then add and subtract",
  blurb="Is 2 + 3 × 4 equal to 20 or 14? Math has an order so everyone gets the same answer: multiply and divide before you add and subtract. 3 × 4 = 12 first, then 2 + 12 = 14.\nWant to add first? Use parentheses: (2 + 3) × 4 = 20.\nTry it: 10 − 2 × 3 = 10 − 6 = 4.\n\n",
  tags=["order of operations", "PEMDAS", "parentheses", "math basics", "math for kids", "elementary math"],
  lines=[("hook", "What is two plus three times four? Is it twenty, or fourteen?"),
         ("s1", "Math has an order, so everyone gets the same answer."),
         ("s2", "Multiply and divide before you add and subtract."),
         ("s3", "So three times four comes first. That's twelve. Then two plus twelve is fourteen."),
         ("s4", "Want to add first? Use parentheses. Whatever is inside them always goes first."),
         ("s5", "Two plus three, in parentheses, times four. Now it really is twenty."),
         ("pause", "Your turn! What is ten minus two times three?"),
         ("answer", "Four! Two times three is six. Then ten minus six is four."),
         ("recap", "Parentheses first. Then multiply and divide. Then add and subtract."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="BIG IDEA", diagram={"w": W, "h": H, "parts": [
                   lab(450, 150, "2 + 3 × 4 = ?", 100, INK), lab(450, 330, "20  or  14 ?", 70, BAD, hide=3),
                   lab(450, 330, "= 2 + 12", 80, MUTED, show=3), lab(450, 490, "= 14", 110, GOOD, show=3)]},
               items=[it("hook", "2 + 3 × 4 = ?", "bullet"), it("s1", "Math has an order"), it("s2", "× and ÷ before + and −", "good"), it("s3", "3 × 4 = 12, then 2 + 12 = 14")]),
          dict(from_="s4", section="PARENTHESES", diagram={"w": W, "h": H, "parts": [
                   lab(450, 150, "(2 + 3) × 4", 100, INK, show=1), lab(450, 330, "= 5 × 4", 80, MUTED, show=1), lab(450, 490, "= 20", 110, GOOD, show=1),
                   lab(450, 150, "( … ) goes first", 80, ACC, hide=1)]},
               items=[it("s4", "Parentheses go first", "good"), it("s5", "(2 + 3) × 4 = 5 × 4 = 20")]),
          dict(from_="pause", section="YOUR TURN", pause=True, diagram={"w": W, "h": H, "parts": [
                   lab(450, 150, "10 − 2 × 3 = ?", 100, INK), lab(450, 330, "= 10 − 6", 80, MUTED, show=1), lab(450, 490, "= 4", 110, GOOD, show=1)]},
               items=[it("pause", "10 − 2 × 3 = ?", "bullet"), it("answer", "4!", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "1. Parentheses", "good"), it("recap", "2. Multiply and divide", "good"), it("recap", "3. Add and subtract", "good")])])

# ---------------------------------------------------------------- 09 square roots
check((3 * 3, 4 * 4, 9 / 2 != 3), (9, 16, True))
def tiles(n, size, x0, y0, show=None, hide=None, col=BLUE):
    return [rect(x0 + c * size, y0 + r * size, size - 6, size - 6, None, col, stroke=False, r=10, show=show, hide=hide) for r in range(n) for c in range(n)]
P09 = [rect(45 + i * 92, 40, 82, 82, None, BLUE, stroke=False, r=10, hide=1) for i in range(9)] + tiles(3, 120, 273, 110, show=1) + [
       lab(230, 290, "3", 70, ACC, show=2), lab(450, 500, "3", 70, ACC, show=2), lab(450, 600, "√9 = 3", 70, GOOD, show=3, hide=4), lab(450, 600, "not 9 ÷ 2 = 4.5  ✗", 50, BAD, show=4)]
video(id="bms-09", slug="what-is-a-square-root", title="What Is a Square Root?", tag="SQUARE ROOTS",
  topic="what a square root means: the side of a square",
  blurb="Arrange 9 tiles into a perfect square: 3 across and 3 down, because 3 × 3 = 9. So the square root of 9 is 3, the side of the square.\nCareful: √9 is not 9 ÷ 2. A square root asks which number times itself makes 9.\nTry it: 16 tiles make a 4 by 4 square, so √16 = 4.\n\n",
  tags=["square roots", "perfect squares", "multiplication", "math basics", "math for kids", "elementary math"],
  lines=[("hook", "What is the square root of nine? Let's build a square to find out."),
         ("s1", "Take nine tiles. Now, arrange them into a perfect square."),
         ("s2", "It's three tiles across and three tiles down. Three times three is nine."),
         ("s3", "So the square root of nine is three. It's the side of the square."),
         ("m1", "Careful: the square root of nine is not four and a half. Don't divide by two!"),
         ("pause", "Your turn! Sixteen tiles make a square. What is the square root of sixteen?"),
         ("answer", "Four! Four rows of four tiles make sixteen."),
         ("recap", "A square root asks: what number times itself makes this? It's the side of the square."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="BIG IDEA", diagram={"w": W, "h": H, "parts": P09},
               items=[it("hook", "√9 = ?", "bullet"), it("s1", "Arrange 9 tiles into a square"), it("s2", "3 across, 3 down: 3 × 3 = 9"), it("s3", "√9 = 3, the side", "good"), it("m1", "Not 9 ÷ 2!", "warn")]),
          dict(from_="pause", section="YOUR TURN", pause=True, diagram={"w": W, "h": H, "parts": [lab(450, 60, "√16 = ?", 80, INK)] + tiles(4, 100, 253, 130, show=1, col=GOLD) + [
                   lab(450, 600, "4 × 4 = 16, so √16 = 4", 50, GOOD, show=1)]},
               items=[it("pause", "16 tiles make a square. √16 = ?", "bullet"), it("answer", "4!", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "What number times itself makes this?", "good"), it("recap", "It's the side of the square", "note")])])

# ---------------------------------------------------------------- 10 variables
check((7 - 3, 10 // 2, 2 * 5), (4, 5, 10))
video(id="bms-10", slug="what-is-a-variable", title="Why Are There Letters in Math?", tag="VARIABLES",
  topic="what a variable is: a letter that stands for a mystery number",
  blurb="A letter in math can stand for a mystery number, like a box with a number hidden inside. Box + 3 = 7 is written x + 3 = 7. The box holds 4, because 4 + 3 = 7, so x = 4.\nCareful: x can be a different number in a different problem.\nTry it: 2 × n = 10, so n = 5.\n\n",
  tags=["variables", "algebra", "equations", "math basics", "math for kids", "pre-algebra"],
  lines=[("hook", "Why do letters show up in math? A letter can stand for a mystery number."),
         ("s1", "Picture a box with a number hidden inside. Box plus three equals seven."),
         ("s2", "In math, we write the box as a letter, like x. So x plus three equals seven."),
         ("s3", "What's in the box? Four, because four plus three is seven. So x is four."),
         ("m1", "Careful: x can be a different number in a different problem."),
         ("pause", "Your turn! If two times n equals ten, what is n?"),
         ("answer", "Five! Two times five is ten, so n is five."),
         ("recap", "A variable is a letter that stands for a number. Your job is to find it!"),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="BIG IDEA", diagram={"w": W, "h": H, "parts": [
                   rect(170, 70, 170, 170, "?", "#fff3c4", 110, CHOC, stroke=CHOC, r=18), lab(570, 160, "+ 3 = 7", 100, INK),
                   rect(170, 70, 170, 170, "4", "#e3f5ea", 110, GOOD, stroke=GOOD, r=18, show=3),
                   lab(450, 360, "x + 3 = 7", 100, ACC, show=2), lab(450, 500, "x = 4", 100, GOOD, show=3), lab(450, 610, "new problem: x + 1 = 10, x = 9", 40, MUTED, show=4)]},
               items=[it("hook", "A letter can stand for a number", "bullet"), it("s1", "Box + 3 = 7"), it("s2", "Write the box as x: x + 3 = 7"), it("s3", "4 + 3 = 7, so x = 4", "good"), it("m1", "x can change from problem to problem", "warn")]),
          dict(from_="pause", section="YOUR TURN", pause=True, diagram={"w": W, "h": H, "parts": [
                   lab(450, 150, "2 × n = 10", 100, INK), lab(450, 330, "n = 5", 110, GOOD, show=1), lab(450, 490, "2 × 5 = 10  ✓", 70, MUTED, show=1)]},
               items=[it("pause", "2 × n = 10. n = ?", "bullet"), it("answer", "n = 5!", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "A variable: a letter that stands for a number", "good"), it("recap", "Your job: find it!", "note")])])

# ---------------------------------------------------------------- 11 prime numbers
def _isp(n): return n > 1 and all(n % p for p in range(2, int(n ** .5) + 1))
check(([n for n in range(1, 13) if _isp(n)], _isp(9), [(a, 12 // a) for a in range(1, 13) if 12 % a == 0 and a <= 12 // a]), ([2, 3, 5, 7, 11], False, [(1, 12), (2, 6), (3, 4)]))
def trect(rows, cols, size, x0, y0, col=BLUE, **kw):
    return [rect(x0 + c * size, y0 + r * size, size - 6, size - 6, None, col, stroke=False, r=8, **kw) for r in range(rows) for c in range(cols)]
P11 = trect(1, 12, 70, 30, 280, hide=1) + trect(3, 4, 70, 100, 40, show=1, hide=2) + trect(2, 6, 70, 470, 75, show=1, hide=2) + [
      lab(240, 290, "3 × 4", 44, ACC, show=1, hide=2), lab(680, 290, "2 × 6", 44, ACC, show=1, hide=2), lab(450, 400, "12 makes many rectangles", 40, MUTED, show=1, hide=2)] + \
      trect(1, 7, 100, 103, 120, col=GOLD, show=2) + [lab(450, 290, "only 1 × 7", 48, ACC, show=2), lab(450, 420, "7 is prime!", 64, GOOD, show=3),
      lab(450, 560, "1 is not prime: only one factor", 40, BAD, show=4)]
video(id="bms-11", slug="what-is-a-prime-number", title="What Makes a Number Prime?", tag="PRIME NUMBERS",
  topic="what a prime number is, using tiles and rectangles",
  blurb="Twelve tiles make lots of rectangles: 2 by 6, 3 by 4. Seven tiles only make one long row, 1 by 7. That makes 7 a prime number: its only factors are 1 and itself.\nCareful: 1 is not prime. A prime has exactly two different factors.\nTry it: 9 tiles make a 3 by 3 square, so 9 is not prime.\nThe first primes: 2, 3, 5, 7, 11.\n\n",
  tags=["prime numbers", "factors", "composite numbers", "math basics", "math for kids", "elementary math"],
  lines=[("hook", "What makes a number prime? Try arranging tiles into a rectangle."),
         ("s1", "Twelve tiles can make lots of rectangles. Two by six, or three by four."),
         ("s2", "Now try seven tiles. The only rectangle is one long row."),
         ("s3", "That's a prime number. Its only factors are one and itself."),
         ("m1", "Careful: one is not prime. A prime needs exactly two different factors."),
         ("pause", "Your turn! Is nine prime? Try to make a rectangle."),
         ("answer", "Not prime! Nine tiles make a three by three square, so three is a factor."),
         ("recap", "A prime number has exactly two factors: one and itself. Like two, three, five, seven, and eleven."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="BIG IDEA", diagram={"w": W, "h": H, "parts": P11},
               items=[it("hook", "Arrange tiles into rectangles", "bullet"), it("s1", "12: 2 × 6 or 3 × 4"), it("s2", "7: only one long row"),
                      it("s3", "Prime: factors are only 1 and itself", "good"), it("m1", "1 is not prime!", "warn")]),
          dict(from_="pause", section="YOUR TURN", pause=True, diagram={"w": W, "h": H, "parts": trect(1, 9, 90, 48, 120, hide=1) + trect(3, 3, 110, 285, 60, col=GOLD, show=1) + [
                   lab(450, 330, "9 tiles: a rectangle?", 48, INK, hide=1), lab(450, 470, "3 × 3: not prime", 60, BAD, show=1), lab(450, 560, "(a square counts as a rectangle)", 34, MUTED, show=1)]},
               items=[it("pause", "Is 9 prime?", "bullet"), it("answer", "No: 9 = 3 × 3", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Prime: exactly two factors, 1 and itself", "good"), it("recap", "2, 3, 5, 7, 11, …", "note")])])

# ---------------------------------------------------------------- 12 pi
import math as _m
check((round(_m.pi, 2), round(2 * 3.14, 2), 3 < _m.pi < 3.2), (3.14, 6.28, True))
FT = 200
P12 = [curve([20, 330], [880, 330], color=INK, w=5), circ(120, 230, 100, "#ffffff", stroke=INK, hide=2), circ(120, 230, 100, "#ffffff", stroke=GREY, show=2),
       curve([20, 230], [220, 230], color=ACC, w=6, show=1), lab(120, 205, "1 ft", 34, ACC, show=1),
       curve([120, 330], [120 + 3.14 * FT, 330], color=RED, w=12, show=2), circ(120 + 3.14 * FT, 230, 100, "#ffffff", stroke=INK, show=2), circ(120 + 3.14 * FT, 330, 10, RED, show=2)]
for k in range(4): P12 += [curve([120 + k * FT, 315], [120 + k * FT, 345], color=INK, w=4, show=2), lab(120 + k * FT, 380, f"{k} ft" if k else "0", 30, MUTED, show=2)]
P12 += [lab(450, 460, "a little more than 3: about 3.14 ft", 40, RED, show=3), lab(450, 580, "π ≈ 3.14", 90, GOOD, show=4)]
video(id="bms-12", slug="what-is-pi", title="What Is Pi?", tag="PI",
  topic="what pi means, by rolling a wheel",
  blurb="Take a wheel 1 foot across (its diameter) and roll it one full turn. It travels a little more than 3 feet: about 3.14 feet. That number is pi. Any circle's distance around (its circumference) is about 3.14 times its diameter.\nTry it: a wheel 2 feet across goes about 2 × 3.14 = 6.28 feet in one turn.\n\n",
  tags=["pi", "circles", "circumference", "diameter", "math basics", "math for kids"],
  lines=[("hook", "Why does pi show up in every circle? Let's roll one and see."),
         ("s1", "Take a wheel that's one foot across. That distance is called the diameter."),
         ("s2", "Now roll the wheel one full turn, and mark how far it went."),
         ("s3", "It goes a little more than three feet. About three point one four feet."),
         ("s4", "That number is pi. The distance around any circle is about three point one four times its diameter."),
         ("pause", "Your turn! A wheel is two feet across. About how far does one turn go?"),
         ("answer", "About six point two eight feet! That's two times three point one four."),
         ("recap", "Pi is how many diameters fit around a circle. It's always about three point one four."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="BIG IDEA", diagram={"w": W, "h": H, "parts": P12},
               items=[it("hook", "Roll a circle", "bullet"), it("s1", "Diameter: 1 foot across"), it("s2", "Roll it one full turn"),
                      it("s3", "It goes about 3.14 feet"), it("s4", "Around ≈ 3.14 × diameter", "good")]),
          dict(from_="pause", section="YOUR TURN", pause=True, diagram={"w": W, "h": H, "parts": [
                   circ(450, 210, 160, "#ffffff", stroke=INK), curve([290, 210], [610, 210], color=ACC, w=6), lab(450, 185, "2 ft", 44, ACC),
                   lab(450, 480, "one turn ≈ ?", 64, INK, hide=1), lab(450, 480, "2 × 3.14 ≈ 6.28 ft", 60, GOOD, show=1)]},
               items=[it("pause", "2 ft across: one turn ≈ ?", "bullet"), it("answer", "About 6.28 feet", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Pi: how many diameters fit around", "good"), it("recap", "π ≈ 3.14, for every circle", "note")])])

# ---------------------------------------------------------------- writer
def lint(V):
    ids = [i for i, _ in V["lines"]]; assert len(ids) == len(set(ids)) and ids[0] == "hook" and ids[-1] == "cta" and "pause" in ids and ids[ids.index("pause") + 1] == "answer", ids
    for i, s in V["lines"]:
        n = len(s.split()); assert n <= 25, (V["id"], i, n, s)
        assert not re.search(r"[0-9%=×÷/<>+&π]", s), (V["id"], i, s)
        assert "ninths" not in s.lower(), (V["id"], i)
    for s in V["scenes"]:
        assert s["from_"] in ids, s["from_"]
        for x in s.get("items", []): assert x["at"] in ids, (V["id"], x["at"])
        for p in s.get("diagram", {}).get("parts", []):
            for key in ("show", "hide"):
                if p.get(key) is not None: assert p[key] < len(s["items"]), (V["id"], s["from_"], key, p[key])
def write(V):
    lint(V); d = ROOT / f"{V['id']}-{V['slug']}"; d.mkdir(exist_ok=True)
    lines = [{"id": i, "text": s} | ({"after": 3.6} if i == "pause" else {}) for i, s in V["lines"]]
    (d / "script.json").write_text(json.dumps({"title": V["title"], "size": [1080, 1920], "lead": 0.6, "gap": 0.4, "tail": 2.0, "lines": lines}, ensure_ascii=False, indent=1))
    scenes = [{("from" if k == "from_" else k): v for k, v in s.items()} for s in V["scenes"]]
    les = {"title": V["title"], "tag": f"MATH BASICS  ·  {V['tag']}", "portrait": True, "cover": True,
           "cta": {"top": "More free practice", "big": "ALGEBRA ARCADE", "sub": "Free math games in your browser · no sign-up", "foot": "More Math Basics on the channel"}, "scenes": scenes}
    (d / "lesson.js").write_text("window.LESSON = " + json.dumps(les, ensure_ascii=False, indent=1, default=float) + ";\n")
    (d / "animation.html").write_text(HEAD_P.format(title=V["title"]))
    title = V["title"] + SUF
    first = f"Math basics for kids, ages 8 to 12: {V['topic']}."
    desc = first + "\n\n" + V["blurb"] + AA + ORIG + "\n\n" + HELEN + "\n\n#MathBasics #MathForKids #Shorts"
    tags = V["tags"] + ["math concepts", "learn math", "kids math", "Shorts"]
    y = {"title": title, "description": desc, "tags": tags, "categoryId": "27", "containsSyntheticMedia": True}
    assert len(title) <= 100; check_brackets(y); assert "<" not in json.dumps(y) and ">" not in json.dumps(y)
    assert sum(len(t) + 2 for t in tags) < 500
    (d / "youtube.json").write_text(json.dumps(y, ensure_ascii=False, indent=2) + "\n")
    return d

if __name__ == "__main__":
    force = "--force" in sys.argv; want = [a for a in sys.argv[1:] if a != "--force"]
    for V in VIDS:
        if want and not any(V["id"].startswith(w) for w in want): continue
        d = ROOT / f"{V['id']}-{V['slug']}"
        if not force and (d / "out" / f"{d.name}.mp4").exists(): lint(V); print(d.name, "rendered: skipped (use --force)"); continue
        d = write(V); print(d.name, len(V["lines"]), "lines", sum(len(t.split()) for _, t in V["lines"]), "words")
