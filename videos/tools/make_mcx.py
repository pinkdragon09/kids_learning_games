"""Generate MATHCOUNTS-style Sprint Challenge tutorials mcx-01..15 (1920x1080) and their matching
Shorts mcs-01..15 (1080x1920).

Design: videos/mathcounts-2027-plan.md. All 15 problems are original (the official MATHCOUNTS
rounds are copyrighted and never shown or read). Every answer is brute-force checked below.
Drawn by tools/lesson-kit.js (LESSON.cover shows the problem at t = 0, LESSON.badge is the tool
badge; Shorts set LESSON.portrait). The problem stays on screen as a Sprint-sheet card.
usage: make_mcx.py [prefix ...]   e.g. make_mcx.py mcx-01 mcs-01
"""
import json, re, sys, pathlib, math
from fractions import Fraction as Fr
from itertools import product
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from make_hdx import (lab, rect, arrow, circ, wire, it, check, kw_, INK, MUTED, ACC, GOOD, BAD, SOFT, PAUSE, HEAD)
from levels_2027 import label, check_brackets

ROOT = pathlib.Path(__file__).resolve().parent.parent
CTA = "Now, want the one minute version? Watch the matching Short on our channel, and practice free in Algebra Arcade. The link is in the description!"
CTA_S = "Want the full step by step tutorial? It's on our channel, and Algebra Arcade is linked in the description!"
CTA_S2 = "The full tutorial, with a new problem to try, is on our channel. Algebra Arcade is linked in the description!"
CTA_S3 = "Watch the full tutorial on our channel to see every step. And practice free in Algebra Arcade, linked below!"
AA = ("➕ More free practice: Algebra Arcade (runs in your browser, no sign-up):\n"
      "https://pinkdragon09.github.io/kids_learning_games/math/algebra-arcade/\n\n")
FIRST = "Competition math (MATHCOUNTS-style Sprint Round practice, grades 6 to 8)."
NOTAFF = "Original practice problem. Not affiliated with or endorsed by the MATHCOUNTS Foundation."
HELEN = "Narration is an AI voice clone of Helen's own voice."
VIDS = []
def video(**d): VIDS.append(d); return d

# ---------- parts ----------
BLUE, RED, GOLD, GREY, PAPER = "#4a7fe0", "#e05a4f", "#f2b705", "#b9b3c8", "#fffdf4"
def poly(pts, color, **kw): return kw_({"k": "poly", "pts": [list(p) for p in pts], "color": color}, kw)
def curve(*pts, color=ACC, w=6, dash=None, grow=None, **kw): return kw_({"k": "curve", "pts": [list(p) for p in pts], "color": color, "w": w, "dash": dash, "grow": grow}, kw)
def chip(x, y, w, h, text, fill, size=26, tc="#ffffff", **kw): return rect(x - w / 2, y - h / 2, w, h, text, fill, size, tc, stroke=False, r=h / 2, **kw)
def box(x, y, w, h, text, size=26, fill="#ffffff", tc=INK, stroke=MUTED, **kw): return rect(x, y, w, h, text, fill, size, tc, stroke=stroke, r=12, **kw)

W_, H_ = 900, 760
def shift(p, dy):
    q = dict(p)
    for k in ("at", "a", "b"):
        if k in q: q[k] = [q[k][0], q[k][1] + dy]
    if "pts" in q: q["pts"] = [[x, y + dy] for x, y in q["pts"]]
    return q
def wrap(text, n):
    out, cur = [], ""
    for w in [w for w in text.split(" ") if w]:  # split on plain spaces only, so NBSP keeps expressions whole
        if cur and len(cur) + 1 + len(w) > n: out.append(cur); cur = w
        else: cur = (cur + " " + w).strip()
    return out + [cur]
def sheetS(tag, lines, parts=(), h=H_, n=27):
    """Shorts: the same card with the problem re-wrapped large (it is the thumbnail frame); work shifts down."""
    big = wrap(" ".join(lines), n); dy = (96 + len(big) * 62) - (64 + len(lines) * 44)
    return sheet(tag, big, [shift(p, dy) for p in parts], h + dy, 40, 62, 30)
def sheet(tag, lines, parts=(), h=H_, size=32, lh=None, pad=0):
    """A Sprint-sheet card at the top (the problem stays visible), work area below."""
    lh = lh or size + 12; ph = 64 + pad + len(lines) * lh
    out = [rect(0, 0, W_, ph, None, PAPER, stroke="#d8cfb8", r=14), lab(24, 30, tag, 22, MUTED, "left")]
    out += [lab(24, 70 + pad + i * lh, s, size, INK, "left") for i, s in enumerate(lines)]
    return {"w": W_, "h": h, "parts": out + list(parts)}
def mline(y, s, show=None, color=INK, size=36, x=40, align="left", **kw): return lab(x, y, s, size, color, align, show=show, **kw)
def ok(x, y, show=None, good=True): return lab(x, y, "✓" if good else "✗", 34, GOOD if good else BAD, "left", show=show)

# =====================================================================
# Batch 1 · Number sense (01-05)
# =====================================================================

# ---------- 01  exactly 16 divisors ----------
def ndiv(n): return sum(1 for d in range(1, n + 1) if n % d == 0)
check(next(n for n in range(1, 5000) if ndiv(n) == 16), 120); check(next(n for n in range(1, 5000) if ndiv(n) == 18), 180)
check(ndiv(12), 6)
ROWS01 = [("16", "2¹⁵", "32,768", 2 ** 15), ("8 × 2", "2⁷ × 3", "384", 2 ** 7 * 3), ("4 × 4", "2³ × 3³", "216", 2 ** 3 * 3 ** 3),
          ("4 × 2 × 2", "2³ × 3 × 5", "120", 2 ** 3 * 3 * 5), ("2 × 2 × 2 × 2", "2 × 3 × 5 × 7", "210", 210)]
for _, _, v, n in ROWS01: check(int(v.replace(",", "")), n); check(ndiv(n), 16)
check(min(n for *_, n in ROWS01), 120); check(5 ** 3 * 2 * 3, 750)
P01 = ["Least positive integer with exactly", "16 positive divisors?"]
T01 = ["Least positive integer with exactly", "18 positive divisors?"]
def table01(pat=None, num=None, val=None, best=None, rows=ROWS01, y0=210):
    """pat/num/val = per-row show indices ('x' = hidden); best = index that highlights the winner."""
    out = [lab(40, y0, "16 =", 26, MUTED, "left"), lab(330, y0, "number", 26, MUTED, "left"), lab(700, y0, "value", 26, MUTED, "left")]
    for i, (p, n, v, _) in enumerate(rows):
        y = y0 + 70 + i * 96
        g = lambda a: None if a is None else a[i]
        if best is not None and v == "120": out.append(rect(20, y - 40, 860, 80, None, "rgba(26,127,75,.12)", stroke=False, r=16, show=best))
        if g(pat) != "x": out.append(mline(y, p, g(pat), ACC, 32))
        if g(num) != "x": out.append(mline(y, n, g(num), INK, 34, 330))
        if g(val) != "x": out.append(mline(y, v, g(val), GOOD if v == "120" else MUTED, 34, 700))
    return out
KEY01 = {"w": W_, "h": 640, "parts": [mline(60, "12 = 2² × 3", 0, INK, 44), mline(170, "exponents  2  and  1", 1, MUTED, 34),
    mline(260, "(2 + 1) × (1 + 1) = 6 divisors", 1, ACC, 38), mline(350, "1, 2, 3, 4, 6, 12", 1, MUTED, 32),
    mline(470, "small number → big exponent", 2, GOOD, 34), mline(530, "on the smallest prime", 2, GOOD, 34)]}

video(id="mcx-01", slug="exactly-16-divisors", title="Exactly 16 Divisors: Find the Smallest", short_id="mcs-01", tool="Divisor formula",
  topic="the divisor-count formula (add one to each exponent, then multiply) and building the least number with a given number of divisors",
  tags=["number theory", "divisors", "number of divisors", "prime factorization", "exponents", "least integer"],
  lines=[("hook", "Some numbers have lots of divisors. Twelve has six. But which small number has exactly sixteen?"),
         ("hook_2", "Guess and check would take forever. With the right tool, this Sprint problem takes about a minute."),
         ("q", "What is the least positive integer that has exactly sixteen positive divisors?"),
         ("strat", "Our tool is the divisor formula. Count divisors from the prime factorization, then build the smallest number with that count."),
         ("k1", "Now, key idea one. Write a number as primes with exponents. Twelve is two squared times three."),
         ("k2", "Now, key idea two. Add one to each exponent, then multiply. Two plus one, times one plus one, gives six divisors."),
         ("k3", "Now, key idea three. To keep a number small, give the biggest exponent to the smallest prime."),
         ("s1", "Now, step one. Each factor of sixteen is an exponent plus one. So list the ways to write sixteen as a product."),
         ("s2", "Sixteen alone, eight times two, four times four, four times two times two, and two times two times two times two."),
         ("s3", "Now, step two. Sixteen alone means two to the fifteenth. That's over thirty two thousand. Far too big."),
         ("s4", "Eight times two gives two to the seventh times three. That's three hundred eighty four."),
         ("s5", "Next, four times four gives two cubed times three cubed. That's two hundred sixteen. Better, but keep going."),
         ("s6", "Then, four times two times two gives two cubed times three times five. That's eight times fifteen, one hundred twenty!"),
         ("s7", "Two times two times two times two uses four primes. Two times three times five times seven is two hundred ten."),
         ("why", "Now, compare all five candidates. The smallest is one hundred twenty, and it has exactly sixteen divisors."),
         ("m1", "A common mistake: stopping at the first pattern you try. Check every way to factor sixteen. Here, the fourth one wins."),
         ("m2", "Another trap: putting the big exponent on a big prime. Five cubed times two times three is seven hundred fifty, way bigger."),
         ("try", "Now, your turn. What is the least positive integer with exactly eighteen positive divisors?"),
         ("pause", PAUSE),
         ("ans1", "Now, eighteen is three times three times two. So use two squared, times three squared, times five."),
         ("ans2", "That's four times nine times five, which is one hundred eighty."),
         ("recap", "Now, to recap. Add one to each exponent and multiply. List the patterns, put big exponents on small primes, and compare."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", diagram=sheet("SPRINT · PROBLEM 1", P01, [mline(330, "12 has 6 divisors:", None, MUTED, 32), mline(390, "1, 2, 3, 4, 6, 12", None, ACC, 34), lab(450, 560, "16 divisors → ?", 60, BAD)]),
               items=[it("hook", "Which small number has exactly 16 divisors?", "bullet"), it("q", "Least positive integer with exactly 16 positive divisors?", "note"),
                      it("strat", "Tool: the divisor formula", "good")]),
          dict(from_="k1", section="KEY IDEA", head="Count divisors from exponents", diagram=KEY01,
               items=[it("k1", "12 = 2² × 3", "bullet"), it("k2", "(exponent + 1) multiplied → 3 × 2 = 6", "bullet"), it("k3", "Biggest exponent → smallest prime", "bullet")]),
          dict(from_="s1", section="WORKED SOLUTION", head="List the patterns", diagram=sheet("SPRINT · PROBLEM 1", P01, table01(pat=[1] * 5, num=["x"] * 5, val=["x"] * 5)),
               items=[it("s1", "Each factor = exponent + 1"), it("s2", "16 · 8×2 · 4×4 · 4×2×2 · 2×2×2×2")]),
          dict(from_="s3", section="WORKED SOLUTION", head="Build each number", diagram=sheet("SPRINT · PROBLEM 1", P01, table01(num=[0, 1, 2, 3, 4], val=[0, 1, 2, 3, 4], best=5)),
               items=[it("s3", "2¹⁵ = 32,768 · too big"), it("s4", "2⁷ × 3 = 384"), it("s5", "2³ × 3³ = 216"), it("s6", "2³ × 3 × 5 = 120"),
                      it("s7", "2 × 3 × 5 × 7 = 210"), it("why", "Smallest: 120", "good")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Stop at the first pattern → check them all", "warn"),
               it("m2", "✗ Big exponent on a big prime → 5³ × 2 × 3 = 750", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=sheet("YOUR TURN", T01, [mline(260, "18 = 3 × 3 × 2", 1, ACC, 40), mline(360, "2² × 3² × 5", 1, INK, 44),
               mline(470, "= 4 × 9 × 5 = 180", 2, GOOD, 44)]),
               items=[it("try", "Least positive integer with exactly 18 divisors?", "bullet"), it("ans1", "18 = 3 × 3 × 2 → 2² × 3² × 5"), it("ans2", "180", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "(exponent + 1) multiplied · list the patterns · big exponents on small primes · compare", "good")])])

video(id="mcs-01", slug="exactly-16-divisors", short=True, pair="mcx-01", title="Exactly 16 Divisors", tool="Divisor formula",
  topic="the least positive integer with exactly 16 divisors",
  blurb="Number of divisors = (each exponent + 1), multiplied. 16 = 16, 8×2, 4×4, 4×2×2, 2×2×2×2.\n2¹⁵, 2⁷×3 = 384, 2³×3³ = 216, 2³×3×5 = 120, 2×3×5×7 = 210. The least is 120.\n\n",
  tags=["divisors", "number theory", "prime factorization"],
  lines=[("hook", "What is the smallest positive integer with exactly sixteen divisors? You have about forty seconds."),
         ("plan", "Plan: use the divisor formula. Add one to each exponent, then multiply."),
         ("s1", "So split sixteen into factors. Each factor is an exponent plus one."),
         ("s2", "Two to the seventh times three is three hundred eighty four. Two cubed times three cubed is two hundred sixteen."),
         ("s3", "Two times three times five times seven is two hundred ten."),
         ("s4", "Now try four times two times two. That's two cubed, times three, times five."),
         ("pause", "Pause now! What's the smallest number?"),
         ("answer", "One hundred twenty! It has exactly sixteen divisors, the smallest of all the patterns."),
         ("cta", CTA_S)],
  scenes=[dict(from_="hook", section="CAN YOU SOLVE IT?", diagram=sheetS("SPRINT · PROBLEM 1", P01, [mline(330, "12 has 6 divisors:", None, MUTED, 32), mline(390, "1, 2, 3, 4, 6, 12", None, ACC, 34), lab(450, 560, "16 divisors → ?", 60, BAD)]),
               items=[it("hook", "Least number with exactly 16 divisors?", "bullet"), it("plan", "Divisor formula: (exponent + 1), multiplied", "good")]),
          dict(from_="s1", section="BUILD THE NUMBERS", diagram=sheetS("SPRINT · PROBLEM 1", P01, table01(pat=[0] * 5, num=["x", 1, 1, "x", 2], val=["x", 1, 1, "x", 2])),
               items=[it("s1", "Split 16 into factors"), it("s2", "2⁷ × 3 = 384 · 2³ × 3³ = 216"), it("s3", "2 × 3 × 5 × 7 = 210")]),
          dict(from_="s4", section="BUILD THE NUMBERS", pause=True, diagram=sheetS("SPRINT · PROBLEM 1", P01, table01(num=["x", None, None, 0, None], val=["x", None, None, 2, None], best=2)),
               items=[it("s4", "4 × 2 × 2 → 2³ × 3 × 5"), it("pause", "Pause: the smallest?", "bullet"), it("answer", "120!", "answer")])])

# ---------- 02  units digit of a giant power ----------
check((pow(7, 2027, 10) + pow(3, 2027, 10)) % 10, 0); check(pow(2, 2027, 10), 8); check(divmod(2027, 4), (506, 3))
CYC = {7: [7, 9, 3, 1], 3: [3, 9, 7, 1], 2: [2, 4, 8, 6]}
for b, c in CYC.items(): check([pow(b, k, 10) for k in range(1, 5)], c)
check(len(str(7 ** 2027)) > 1700, True)
P02 = ["Units digit of  7²⁰²⁷ + 3²⁰²⁷ ?"]
T02 = ["Units digit of  2²⁰²⁷ ?"]
def cycles02(rows=((7, None), (3, None)), mark=None, y0=200, labels=True):
    """rows = (base, show); mark = show index that rings the third spot."""
    out = []
    if labels: out += [lab(340 + k * 145, y0, f"{['1st', '2nd', '3rd', '4th'][k]}", 24, MUTED) for k in range(4)]
    for r, (b, sh) in enumerate(rows):
        y = y0 + 80 + r * 120
        out += [mline(y, f"{b}ⁿ ends in", sh, INK, 30)]
        for k, dgt in enumerate(CYC[b]):
            out.append(circ(340 + k * 145, y, 40, "#ffffff" if k != 2 else "#fff4cc", str(dgt), stroke=ACC, lw=4, size=36, show=sh))
        if mark is not None: out.append(circ(340 + 2 * 145, y, 50, None, stroke=GOOD, lw=7, show=mark))
    return out
KEY02 = {"w": W_, "h": 620, "parts": [mline(60, "only units digits multiply:", 0, MUTED, 30), mline(130, "…7 × …7 = …9", 0, INK, 40),
    *cycles02(((7, 1), (3, 2)), None, 230)]}

video(id="mcx-02", slug="units-digit-of-a-giant-power", title="Units Digit of a Giant Power", short_id="mcs-02", tool="Find the cycle",
  topic="cycles of units digits of powers and using the remainder of the exponent to find the units digit",
  tags=["units digit", "number theory", "exponents", "cycles", "remainders", "modular arithmetic"],
  lines=[("hook", "Here's a giant number. Seven to the two thousand twenty seventh power has over seventeen hundred digits. But we only need its last digit."),
         ("hook_2", "Then add three to the same power. Impossible by hand? With the right tool, it takes one minute."),
         ("q", "What is the units digit of seven to the two thousand twenty seventh, plus three to the two thousand twenty seventh?"),
         ("strat", "Our tool is find the cycle. Units digits of powers repeat in a short pattern, so only the remainder matters."),
         ("k1", "Now, key idea one. The units digit of a product depends only on the units digits you multiply."),
         ("k2", "Now, key idea two. So units digits of powers repeat. For seven, they go seven, nine, three, one, then repeat."),
         ("k3", "Now, key idea three. For three, they go three, nine, seven, one. Both cycles have length four."),
         ("s1", "Now, step one. Divide the exponent by the cycle length. Two thousand twenty seven divided by four."),
         ("s2", "Four goes into it five hundred six times, with a remainder of three. So we land on the third spot of each cycle."),
         ("s3", "Now, step two. The third spot in the cycle of seven is three."),
         ("s4", "And the third spot in the cycle of three is seven."),
         ("s5", "Now, step three. Add the units digits. Three plus seven is ten."),
         ("s6", "So the units digit of the sum is zero."),
         ("why", "Why does this work? Every four steps, both cycles return to one. So only the remainder matters."),
         ("m1", "A common mistake: misreading the remainder. A remainder of zero means the fourth spot, not the first."),
         ("m2", "Another trap: answering ten. The question asks for one digit, and ten has a units digit of zero."),
         ("try", "Now, your turn. What is the units digit of two to the two thousand twenty seventh?"),
         ("pause", PAUSE),
         ("ans1", "Powers of two end in two, four, eight, six. The remainder is three again, so take the third spot."),
         ("ans2", "The units digit is eight."),
         ("recap", "Now, to recap. Find the cycle, divide the exponent by its length, and use the remainder to pick the spot."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", diagram=sheet("SPRINT · PROBLEM 2", P02, [mline(250, "7²⁰²⁷ has 1,700+ digits", None, MUTED, 34), lab(450, 460, "…?", 110, BAD)]),
               items=[it("hook", "7²⁰²⁷ has 1,700+ digits · we only need the last", "bullet"), it("q", "Units digit of 7²⁰²⁷ + 3²⁰²⁷?", "note"), it("strat", "Tool: find the cycle", "good")]),
          dict(from_="k1", section="KEY IDEA", head="Units digits repeat", diagram=KEY02,
               items=[it("k1", "Only units digits matter in a product", "bullet"), it("k2", "7ⁿ: 7, 9, 3, 1, repeat", "bullet"), it("k3", "3ⁿ: 3, 9, 7, 1 · cycle length 4", "bullet")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Use the remainder", diagram=sheet("SPRINT · PROBLEM 2", P02, [mline(190, "2027 ÷ 4", 0, INK, 40), lab(250, 190, "= 506 R 3  → 3rd spot", 36, ACC, "left", show=1),
               *cycles02(((7, None), (3, None)), 1, 210, False), mline(600, "3 + 7 = 10", 4, INK, 42), mline(680, "units digit: 0", 5, GOOD, 42)]),
               items=[it("s1", "2027 ÷ 4"), it("s2", "= 506 R 3 → 3rd spot"), it("s3", "7²⁰²⁷ ends in 3"), it("s4", "3²⁰²⁷ ends in 7"), it("s5", "3 + 7 = 10"), it("s6", "Units digit: 0", "good")]),
          dict(from_="why", section="WORKED SOLUTION", head="Why the remainder works", items=[it("why", "Every 4 steps both cycles return to 1 → only the remainder matters", "good")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Remainder 0 = 1st spot → it's the 4th spot", "warn"), it("m2", "✗ Answer 10 → one digit: 0", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=sheet("YOUR TURN", T02, [*cycles02(((2, 1),), 1, 200), mline(470, "2027 ÷ 4 = 506 R 3", 1, ACC, 38), mline(570, "units digit: 8", 2, GOOD, 44)]),
               items=[it("try", "Units digit of 2²⁰²⁷?", "bullet"), it("ans1", "2, 4, 8, 6 · remainder 3 → 3rd spot"), it("ans2", "8", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Find the cycle · divide the exponent by its length · the remainder picks the spot", "good")])])

video(id="mcs-02", slug="units-digit-of-a-giant-power", short=True, pair="mcx-02", title="Units Digit of a Giant Power", tool="Find the cycle",
  topic="the units digit of 7^2027 + 3^2027",
  blurb="Units digits of powers of 7 cycle 7, 9, 3, 1; powers of 3 cycle 3, 9, 7, 1.\n2027 = 4 × 506 + 3, so take the 3rd spot: 3 + 7 = 10, units digit 0.\n\n",
  tags=["units digit", "number theory", "exponents", "cycles"],
  lines=[("hook", "What is the units digit of seven to the two thousand twenty seventh, plus three to the two thousand twenty seventh?"),
         ("plan", "Plan: find the cycle of units digits."),
         ("s1", "Powers of seven end in seven, nine, three, one, then repeat."),
         ("s2", "Powers of three end in three, nine, seven, one."),
         ("s3", "Two thousand twenty seven divided by four leaves a remainder of three."),
         ("s4", "So take the third spot in each cycle, then add."),
         ("pause", "Pause now! What's the units digit?"),
         ("answer", "Three plus seven is ten, so the units digit is zero!"),
         ("cta", CTA_S)],
  scenes=[dict(from_="hook", section="CAN YOU SOLVE IT?", diagram=sheetS("SPRINT · PROBLEM 2", P02, [mline(250, "7²⁰²⁷ has 1,700+ digits", None, MUTED, 34), lab(450, 460, "…?", 110, BAD)]),
               items=[it("hook", "Units digit of 7²⁰²⁷ + 3²⁰²⁷?", "bullet"), it("plan", "Find the cycle", "good")]),
          dict(from_="s1", section="FIND THE CYCLE", diagram=sheetS("SPRINT · PROBLEM 2", P02, cycles02(((7, 0), (3, 1)), None, 200)),
               items=[it("s1", "7ⁿ: 7, 9, 3, 1"), it("s2", "3ⁿ: 3, 9, 7, 1")]),
          dict(from_="s3", section="FIND THE CYCLE", pause=True, diagram=sheetS("SPRINT · PROBLEM 2", P02, [*cycles02(((7, None), (3, None)), 1, 200), mline(560, "2027 ÷ 4 = 506 R 3", 0, ACC, 38),
               mline(650, "3 + 7 = 10 → 0", 3, GOOD, 44)]),
               items=[it("s3", "2027 ÷ 4 → remainder 3"), it("s4", "3rd spot of each, then add"), it("pause", "Pause: the units digit?", "bullet"), it("answer", "0!", "answer")])])

# ---------- 03  the remainder riddle ----------
def lcm(*a):
    r = 1
    for x in a: r = r * x // math.gcd(r, x)
    return r
check(lcm(2, 3, 4, 5, 6), 60)
check(next(n for n in range(1, 10 ** 4) if all(n % k == 1 for k in (2, 3, 4, 5, 6)) and n % 7 == 0), 301)
check(next(n for n in range(1, 10 ** 4) if all(n % k == 2 for k in (3, 4, 5)) and n % 7 == 0), 182)
check((301, 121, 721 % 7, 182), (7 * 43, 11 * 11, 0, 7 * 26))
CANDS03 = [61, 121, 181, 241, 301]; check([c % 7 == 0 for c in CANDS03], [False] * 4 + [True])
P03 = ["Least positive n: remainder 1 when divided by", "2, 3, 4, 5 or 6, and n is divisible by 7."]
T03 = ["Least positive n: remainder 2 when divided by", "3, 4 or 5, and n is divisible by 7."]
def cands03(shows, y0=360, ticks=None, vals=CANDS03, best=None):
    out = []
    for i, v in enumerate(vals):
        x = 40 + i * 170
        out.append(box(x, y0, 150, 76, str(v), 34, show=shows[i]))
        if ticks is not None and ticks[i] != "x": out.append(lab(x + 75, y0 + 120, "✓" if v % 7 == 0 else "✗", 40, GOOD if v % 7 == 0 else BAD, show=ticks[i]))
    if best is not None: out.append(mline(y0 + 210, f"{vals[-1]} = 7 × {vals[-1] // 7}", best, GOOD, 40))
    return out

video(id="mcx-03", slug="the-remainder-riddle", title="The Remainder Riddle: LCM Plus One", short_id="mcs-03", tool="LCM plus one",
  topic="using the least common multiple to solve remainder problems, then testing an extra divisibility condition",
  tags=["remainders", "LCM", "least common multiple", "divisibility", "number theory"],
  lines=[("hook", "A number leaves a remainder of one when divided by two, three, four, five, or six. But seven divides it evenly. What is it?"),
         ("hook_2", "You could test numbers one at a time. But there's a much faster way to build the answer."),
         ("q", "Now, find the least positive integer with remainder one when divided by two, three, four, five, and six, that is also divisible by seven."),
         ("strat", "Our tool is L C M plus one. Subtract the remainder, and the number becomes a common multiple."),
         ("k1", "Now, key idea one. If n leaves a remainder of one each time, then n minus one divides evenly."),
         ("k2", "Now, key idea two. A number divisible by two, three, four, five and six is a multiple of their least common multiple."),
         ("k3", "Now, key idea three. Build the L C M from the highest power of each prime you need."),
         ("s1", "Now, step one. Four needs two squared. Three and five need one each. And six is already covered."),
         ("s2", "So the L C M is four times three times five, which is sixty."),
         ("s3", "Now, step two. So n minus one is a multiple of sixty. The candidates are sixty one, a hundred twenty one, and so on."),
         ("s4", "Now, step three. Test each one for seven. Sixty one, no. A hundred twenty one is eleven times eleven, no."),
         ("s5", "Then, a hundred eighty one fails. Two hundred forty one fails too."),
         ("s6", "Next, three hundred one is seven times forty three. Yes! It's divisible by seven."),
         ("why", "We tested the candidates in order, so three hundred one is the least number that works."),
         ("m1", "A common mistake: multiplying two through six to get seven hundred twenty. That's a common multiple, but not the least one."),
         ("m2", "Another trap: forgetting the plus one. Sixty itself leaves a remainder of zero, not one."),
         ("try", "Now, your turn. Find the least positive integer with remainder two when divided by three, four, and five, that is divisible by seven."),
         ("pause", PAUSE),
         ("ans1", "Now, n minus two is a multiple of sixty. So try sixty two, a hundred twenty two, and a hundred eighty two."),
         ("ans2", "Now, a hundred eighty two is seven times twenty six. The answer is one hundred eighty two."),
         ("recap", "Now, to recap. Subtract the remainder, find the L C M, list the candidates, and test the extra condition."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", diagram=sheet("SPRINT · PROBLEM 3", P03, [lab(450, 420, "n = ?", 90, BAD)]),
               items=[it("hook", "Remainder 1 for 2, 3, 4, 5, 6 · divisible by 7", "bullet"), it("q", "Least positive n?", "note"), it("strat", "Tool: LCM plus one", "good")]),
          dict(from_="k1", section="KEY IDEA", head="Subtract the remainder", diagram=sheet("SPRINT · PROBLEM 3", P03, [mline(240, "n leaves remainder 1", 0, INK, 38), mline(320, "→ n − 1 divides evenly", 0, ACC, 38),
               mline(420, "n − 1 = multiple of LCM(2, 3, 4, 5, 6)", 1, INK, 32), mline(510, "LCM: highest power of each prime", 2, GOOD, 32)]),
               items=[it("k1", "n − 1 divides evenly", "bullet"), it("k2", "n − 1 is a multiple of the LCM", "bullet"), it("k3", "LCM: highest power of each prime", "bullet")]),
          dict(from_="s1", section="WORKED SOLUTION", head="LCM, then candidates", diagram=sheet("SPRINT · PROBLEM 3", P03, [mline(210, "LCM = 2² × 3 × 5", 0, INK, 40), mline(280, "= 60", 1, ACC, 40),
               *cands03([2] * 5, 330, [3, 3, 4, 4, 5], best=5)]),
               items=[it("s1", "4 = 2² · 3 · 5 · (6 covered)"), it("s2", "LCM = 60"), it("s3", "n = 61, 121, 181, …"), it("s4", "61 ✗ · 121 = 11 × 11 ✗"), it("s5", "181 ✗ · 241 ✗"), it("s6", "301 = 7 × 43 ✓", "good")]),
          dict(from_="why", section="WORKED SOLUTION", head="Why it's the least", items=[it("why", "Candidates tested in order → 301 is the least", "good")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ 2 × 3 × 4 × 5 × 6 = 720 → a multiple, not the least", "warn"), it("m2", "✗ Forget the + 1 → 60 leaves remainder 0", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=sheet("YOUR TURN", T03, [mline(210, "n − 2 = multiple of 60", 1, INK, 38), *cands03([1, 1, 1], 300, [1, 1, 2], vals=[62, 122, 182], best=2)]),
               items=[it("try", "Remainder 2 for 3, 4, 5 · divisible by 7 · least n?", "bullet"), it("ans1", "n − 2 = 60k → 62, 122, 182"), it("ans2", "182 = 7 × 26", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Subtract the remainder · LCM · list candidates · test the extra condition", "good")])])

video(id="mcs-03", slug="the-remainder-riddle", short=True, pair="mcx-03", title="The Remainder Riddle", tool="LCM plus one",
  topic="the least number with remainder 1 when divided by 2 to 6 that is divisible by 7",
  blurb="n − 1 is a multiple of LCM(2, 3, 4, 5, 6) = 60, so n = 61, 121, 181, 241, 301, …\nThe first divisible by 7 is 301 = 7 × 43.\n\n",
  tags=["remainders", "LCM", "divisibility", "number theory"],
  lines=[("hook", "Remainder one when divided by two, three, four, five, or six, and divisible by seven. What's the least such number?"),
         ("plan", "Plan: L C M plus one."),
         ("s1", "The L C M of two through six is sixty."),
         ("s2", "So the number is one more than a multiple of sixty."),
         ("s3", "So try sixty one, a hundred twenty one, a hundred eighty one, two hundred forty one."),
         ("s4", "None of those are divisible by seven. Try the next one."),
         ("pause", "Pause now! What's the number?"),
         ("answer", "It's three hundred one! It's seven times forty three."),
         ("cta", CTA_S)],
  scenes=[dict(from_="hook", section="CAN YOU SOLVE IT?", diagram=sheetS("SPRINT · PROBLEM 3", P03, [lab(450, 420, "n = ?", 90, BAD)]),
               items=[it("hook", "Remainder 1 for 2–6, divisible by 7: least n?", "bullet"), it("plan", "LCM plus one", "good")]),
          dict(from_="s1", section="LCM PLUS ONE", diagram=sheetS("SPRINT · PROBLEM 3", P03, [mline(210, "LCM(2, 3, 4, 5, 6) = 60", 0, INK, 38), mline(290, "n = 60k + 1", 1, ACC, 40)]),
               items=[it("s1", "LCM(2–6) = 60"), it("s2", "n = 60k + 1")]),
          dict(from_="s3", section="LCM PLUS ONE", pause=True, diagram=sheetS("SPRINT · PROBLEM 3", P03, [mline(210, "n = 60k + 1", None, ACC, 40), *cands03([0, 0, 0, 0, 3], 290, [1, 1, 1, 1, 3], best=3)]),
               items=[it("s3", "61, 121, 181, 241"), it("s4", "None divisible by 7 → next"), it("pause", "Pause: the number?", "bullet"), it("answer", "301 = 7 × 43!", "answer")])])

# ---------- 04  how many pages ----------
def pages(digits):
    t = 0
    for p in range(1, 10 ** 5):
        t += len(str(p))
        if t == digits: return p
check((pages(300), pages(492)), (136, 200)); check((9 + 90 * 2, 300 - 189, 111 // 3, 99 + 37), (189, 111, 37, 136)); check((492 - 189, 303 // 3, 99 + 101), (303, 101, 200))
P04 = ["Numbering a book's pages, starting at page 1,", "uses 300 digits in all. How many pages?"]
T04 = ["Numbering a book's pages, starting at page 1,", "uses 492 digits in all. How many pages?"]
def bar04(shows=(None, None, None), third="?", total=300, y=300):
    """A digit budget bar: 9 | 180 | rest, scaled to total."""
    sc = 820 / total; x = 40; out = []
    for (w, c, t1, t2), sh in zip([(9, BLUE, "1–9", "9"), (180, ACC, "10–99", "180"), (total - 189, GOLD, f"100–{third}", str(total - 189))], shows):
        out += [rect(x, y, max(w * sc, 14), 90, None, c, stroke=False, r=8, show=sh), lab(x + max(w * sc, 14) / 2, y + 130, t1, 26, INK, show=sh),
                lab(x + max(w * sc, 14) / 2, y - 30, t2 + " digits", 24, MUTED, show=sh)]
        x += w * sc
    return out

video(id="mcx-04", slug="how-many-pages-count-the-digits", title="How Many Pages? Count the Digits", short_id="mcs-04", tool="Break into cases",
  topic="counting digits used to number pages by breaking into one-, two- and three-digit cases",
  tags=["counting", "digits", "page numbers", "casework", "arithmetic"],
  lines=[("hook", "A printer numbers every page of a book. It uses exactly three hundred digits. How many pages does the book have?"),
         ("hook_2", "Careful. Page seven uses one digit, page seventy uses two, and page one hundred uses three."),
         ("q", "Numbering the pages of a book, starting at page one, uses three hundred digits in total. How many pages does it have?"),
         ("strat", "Our tool is break into cases. Group the pages by how many digits each page number uses."),
         ("k1", "Now, key idea one. Pages one through nine use one digit each. That's nine digits."),
         ("k2", "Now, key idea two. Pages ten through ninety nine are ninety pages, with two digits each."),
         ("k3", "Now, key idea three. From page one hundred on, every page uses three digits."),
         ("s1", "Now, step one. Ninety pages, with two digits each, use one hundred eighty digits."),
         ("s2", "Plus nine digits for the first nine pages. That's one hundred eighty nine digits through page ninety nine."),
         ("s3", "Now, step two. Three hundred minus one hundred eighty nine leaves one hundred eleven digits."),
         ("s4", "Those go to three digit page numbers. One hundred eleven divided by three is thirty seven pages."),
         ("s5", "Now, step three. Ninety nine plus thirty seven is one hundred thirty six pages."),
         ("why", "Check it. Pages one hundred through one hundred thirty six are thirty seven pages, using one hundred eleven digits."),
         ("m1", "A common mistake: adding thirty seven to one hundred. Page one hundred is the first of the thirty seven, so add to ninety nine."),
         ("m2", "Another trap: counting ninety nine two digit pages. Ten through ninety nine is only ninety pages."),
         ("try", "Now, your turn. Numbering a book's pages uses four hundred ninety two digits. How many pages does it have?"),
         ("pause", PAUSE),
         ("ans1", "Now, four hundred ninety two minus one hundred eighty nine is three hundred three. Divided by three, that's one hundred one pages."),
         ("ans2", "So, ninety nine plus one hundred one is two hundred pages."),
         ("recap", "Now, to recap. Break the pages into one, two, and three digit cases. Subtract, divide, then add to ninety nine."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", diagram=sheet("SPRINT · PROBLEM 4", P04, [mline(260, "page 7 → 1 digit", None, MUTED, 34), mline(330, "page 70 → 2 digits", None, MUTED, 34),
               mline(400, "page 100 → 3 digits", None, MUTED, 34), lab(450, 560, "pages = ?", 80, BAD)]),
               items=[it("hook", "300 digits to number the pages: how many pages?", "bullet"), it("q", "Starting at page 1 · 300 digits in all", "note"), it("strat", "Tool: break into cases", "good")]),
          dict(from_="k1", section="KEY IDEA", head="Three kinds of page", diagram=sheet("SPRINT · PROBLEM 4", P04, bar04((0, 1, 2), "…"))
               , items=[it("k1", "1–9: 9 pages × 1 digit", "bullet"), it("k2", "10–99: 90 pages × 2 digits", "bullet"), it("k3", "100 on: 3 digits each", "bullet")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Spend the digit budget", diagram=sheet("SPRINT · PROBLEM 4", P04, [*bar04((1, 0, 2), "136"), mline(520, "189 used through page 99", 1, INK, 34),
               mline(590, "300 − 189 = 111 → 111 ÷ 3 = 37", 3, ACC, 34), mline(660, "99 + 37 = 136", 4, GOOD, 42)]),
               items=[it("s1", "90 × 2 = 180"), it("s2", "+ 9 = 189 through page 99"), it("s3", "300 − 189 = 111"), it("s4", "111 ÷ 3 = 37 pages"), it("s5", "99 + 37 = 136", "good"),
                      it("why", "Check: 100–136 = 37 pages × 3 = 111 ✓", "note")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ 100 + 37 → page 100 is the first of the 37: 99 + 37", "warn"), it("m2", "✗ 99 two-digit pages → 10–99 is 90 pages", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=sheet("YOUR TURN", T04, [*bar04((None, None, 1), "200", 492), mline(520, "492 − 189 = 303 → 303 ÷ 3 = 101", 1, ACC, 34),
               mline(600, "99 + 101 = 200", 2, GOOD, 42)]),
               items=[it("try", "492 digits → how many pages?", "bullet"), it("ans1", "492 − 189 = 303 · ÷ 3 = 101"), it("ans2", "99 + 101 = 200 pages", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "1-, 2-, 3-digit cases · subtract · divide · add to 99", "good")])])

video(id="mcs-04", slug="how-many-pages-count-the-digits", short=True, pair="mcx-04", title="How Many Pages?", tool="Break into cases",
  topic="how many pages a book has if numbering them uses 300 digits",
  blurb="Pages 1–9: 9 digits. Pages 10–99: 90 × 2 = 180 digits. Total 189.\n300 − 189 = 111 digits left, 111 ÷ 3 = 37 three-digit pages. 99 + 37 = 136 pages.\n\n",
  tags=["counting", "digits", "page numbers", "casework"],
  lines=[("hook", "Numbering a book's pages uses exactly three hundred digits. How many pages does the book have?"),
         ("plan", "Plan: break into cases by digits."),
         ("s1", "Pages one to nine use nine digits."),
         ("s2", "Pages ten to ninety nine use one hundred eighty more. That's one hundred eighty nine so far."),
         ("s3", "So one hundred eleven digits are left, for three digit pages."),
         ("s4", "So, one hundred eleven divided by three is thirty seven pages, starting at page one hundred."),
         ("pause", "Pause now! How many pages?"),
         ("answer", "It's one hundred thirty six! Ninety nine plus thirty seven."),
         ("cta", CTA_S)],
  scenes=[dict(from_="hook", section="CAN YOU SOLVE IT?", diagram=sheetS("SPRINT · PROBLEM 4", P04, [mline(260, "page 7 → 1 digit", None, MUTED, 34), mline(330, "page 70 → 2 digits", None, MUTED, 34),
               mline(400, "page 100 → 3 digits", None, MUTED, 34), lab(450, 560, "pages = ?", 80, BAD)]),
               items=[it("hook", "300 digits → how many pages?", "bullet"), it("plan", "Break into cases", "good")]),
          dict(from_="s1", section="BREAK INTO CASES", diagram=sheetS("SPRINT · PROBLEM 4", P04, [*bar04((0, 1, "x")), mline(520, "9 + 180 = 189", 1, INK, 38)]),
               items=[it("s1", "1–9: 9 digits"), it("s2", "10–99: 180 → 189 so far")]),
          dict(from_="s3", section="BREAK INTO CASES", pause=True, diagram=sheetS("SPRINT · PROBLEM 4", P04, [*bar04((None, None, 0)), mline(520, "300 − 189 = 111", 0, INK, 38),
               mline(600, "111 ÷ 3 = 37 pages", 1, ACC, 38), mline(680, "99 + 37 = 136", 3, GOOD, 42)]),
               items=[it("s3", "111 digits left"), it("s4", "111 ÷ 3 = 37 pages from page 100"), it("pause", "Pause: how many pages?", "bullet"), it("answer", "136!", "answer")])])

# ---------- 05  the percent trap ----------
check(Fr(25, 125), Fr(1, 5)); check(Fr(125, 100) * Fr(80, 100), 1); check(Fr(120, 100) * Fr(80, 100), Fr(96, 100)); check(Fr(125) * Fr(75, 100), Fr(9375, 100))
P05 = ["A price increases by 25%. By what percent must", "the new price decrease to return to the original?"]
T05 = ["A price rises 20%, then falls 20%. The final price", "is what percent of the original price?"]
def bars05(vals, shows, y0=720, sc=3.2, labels=None):
    """Vertical price bars standing on y0."""
    out = []
    for i, (v, sh) in enumerate(zip(vals, shows)):
        if sh == "x": continue
        x = 90 + i * 260
        out += [rect(x, y0 - v * sc, 150, v * sc, None, [BLUE, ACC, GOOD][i % 3], stroke=False, r=10, show=sh), lab(x + 75, y0 - v * sc - 30, f"${v:g}", 32, INK, show=sh)]
        if labels: out.append(lab(x + 75, y0 + 30, labels[i], 24, MUTED, show=sh))
    return out

video(id="mcx-05", slug="the-percent-trap", title="The Percent Trap: Up 25%, Down How Much?", short_id="mcs-05", tool="Pick 100",
  topic="percent increase and decrease, and why a percent change must be measured from the value just before it",
  tags=["percent", "percent change", "percent increase", "percent decrease", "word problems", "ratios"],
  lines=[("hook", "A price goes up twenty five percent. To get back to the original price, it must go down by what percent?"),
         ("hook_2", "Most people say twenty five percent. Let's see why that's a trap."),
         ("q", "A price is increased by twenty five percent. By what percent must the new price decrease to return to the original price?"),
         ("strat", "Our tool is pick one hundred. Choose an easy starting price, and every percent becomes a plain number."),
         ("k1", "Now, key idea one. A percent change is always measured from the value just before that change."),
         ("k2", "Now, key idea two. Going up twenty five percent means multiplying by one and one fourth."),
         ("k3", "Now, key idea three. Starting at one hundred dollars makes every percent easy to read."),
         ("s1", "Now, step one. Start at one hundred dollars. Up twenty five percent adds twenty five, for one hundred twenty five."),
         ("s2", "Now, step two. To get back to one hundred, the price must drop twenty five dollars."),
         ("s3", "Now, step three. But that drop is measured from one hundred twenty five, the new price."),
         ("s4", "And twenty five out of one hundred twenty five is one fifth."),
         ("s5", "And one fifth is twenty percent. So the price must fall twenty percent, not twenty five."),
         ("why", "Why the difference? The same twenty five dollars is a smaller share of a bigger price."),
         ("m1", "A common mistake: undoing a percent with the same percent. Up twenty five, then down twenty five, lands below the start."),
         ("m2", "Another trap: using the original price as the base for the second change. Each change uses the price just before it."),
         ("try", "Now, your turn. A price goes up twenty percent, then down twenty percent. What percent of the original is the final price?"),
         ("pause", PAUSE),
         ("ans1", "Start at one hundred. Up twenty percent gives one hundred twenty. Down twenty percent of that removes twenty four."),
         ("ans2", "That leaves ninety six. The final price is ninety six percent of the original, a four percent loss."),
         ("recap", "Now, to recap. Pick one hundred, apply each change to the current price, and measure the drop from the new value."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", diagram=sheet("SPRINT · PROBLEM 5", P05, [lab(450, 330, "+25%  then  −?%", 64, INK), lab(450, 500, "25%?", 90, BAD), lab(450, 590, "(most people's guess)", 28, MUTED)]),
               items=[it("hook", "Up 25% · down what percent to get back?", "bullet"), it("hook_2", "Most people say 25%…", "note"), it("strat", "Tool: pick 100", "good")]),
          dict(from_="k1", section="KEY IDEA", head="Measure from the value before", diagram=sheet("SPRINT · PROBLEM 5", P05, [mline(260, "percent change", 0, INK, 38), mline(330, "= change ÷ value before", 0, ACC, 38),
               mline(430, "+25%  =  × 1¼", 1, INK, 40), mline(530, "start at $100", 2, GOOD, 40)]),
               items=[it("k1", "Change ÷ value before the change", "bullet"), it("k2", "+25% = × 1¼", "bullet"), it("k3", "Start at $100", "bullet")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Pick 100", diagram=sheet("SPRINT · PROBLEM 5", P05, [*bars05([100, 125, 100], [0, 0, 1], labels=["start", "+25%", "back"]),
               lab(700, 240, "−25 out of 125", 32, BAD, show=2), lab(700, 290, "= 1/5 = 20%", 36, GOOD, show=4)]),
               items=[it("s1", "$100 → $125"), it("s2", "Drop $25 to get back"), it("s3", "Measured from $125"), it("s4", "25 ÷ 125 = 1/5"), it("s5", "= 20%, not 25%", "good"),
                      it("why", "Same $25 is a smaller share of a bigger price", "note")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Undo +25% with −25% → $125 → $93.75", "warn"), it("m2", "✗ Base the 2nd change on the original → use the price just before", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=sheet("YOUR TURN", T05, bars05([100, 120, 96], [None, 1, 2], labels=["start", "+20%", "−20%"])),
               items=[it("try", "+20%, then −20% → what percent of the start?", "bullet"), it("ans1", "$100 → $120 → minus $24"), it("ans2", "96% (a 4% loss)", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Pick 100 · apply each change to the current price · measure from the new value", "good")])])

video(id="mcs-05", slug="the-percent-trap", short=True, pair="mcx-05", title="The Percent Trap", tool="Pick 100",
  topic="the percent decrease that undoes a 25% increase",
  blurb="Start at $100. Up 25% → $125. To get back you drop $25, measured from $125.\n25 ÷ 125 = 1/5 = 20%, not 25%.\n\n",
  tags=["percent", "percent change", "percent decrease"],
  lines=[("hook", "A price goes up twenty five percent. By what percent must it drop to get back to the start?"),
         ("plan", "Plan: pick one hundred."),
         ("s1", "Start at one hundred dollars."),
         ("s2", "Up twenty five percent makes one hundred twenty five."),
         ("s3", "To get back, it must drop twenty five dollars."),
         ("s4", "But the drop is measured from one hundred twenty five."),
         ("pause", "Pause now! What percent is the drop?"),
         ("answer", "So, twenty five out of one hundred twenty five is one fifth. Twenty percent, not twenty five!"),
         ("cta", CTA_S)],
  scenes=[dict(from_="hook", section="CAN YOU SOLVE IT?", diagram=sheetS("SPRINT · PROBLEM 5", P05, [lab(450, 330, "+25%  then  −?%", 64, INK), lab(450, 500, "?", 110, BAD)]),
               items=[it("hook", "Up 25% · down what percent to get back?", "bullet"), it("plan", "Pick 100", "good")]),
          dict(from_="s1", section="PICK 100", diagram=sheetS("SPRINT · PROBLEM 5", P05, bars05([100, 125], [0, 1], labels=["start", "+25%"])),
               items=[it("s1", "Start: $100"), it("s2", "+25% → $125")]),
          dict(from_="s3", section="PICK 100", pause=True, diagram=sheetS("SPRINT · PROBLEM 5", P05, [*bars05([100, 125, 100], [None, None, 0], labels=["start", "+25%", "back"]),
               lab(700, 240, "−25 out of 125", 32, BAD, show=1), lab(700, 290, "= 1/5 = 20%", 36, GOOD, show=3)]),
               items=[it("s3", "Drop $25 to get back"), it("s4", "Measured from $125"), it("pause", "Pause: what percent?", "bullet"), it("answer", "20%, not 25%!", "answer")])])

# =====================================================================
# Batch 2 · Counting and probability (06-10)
# =====================================================================

# ---------- 06  climbing digits ----------
def digs(n): return [int(c) for c in str(n)]
check(sum(1 for n in range(100, 1000) if digs(n)[0] < digs(n)[1] < digs(n)[2]), 84)
check(sum(1 for n in range(100, 1000) if digs(n)[0] > digs(n)[1] > digs(n)[2]), 120)
check((9 * 8 * 7, 504 // 6, 10 * 9 * 8 // 6), (504, 84, 120))
P06 = ["How many three-digit numbers have strictly", "increasing digits, like 147?"]
T06 = ["How many three-digit numbers have strictly", "decreasing digits, like 730?"]
def digits06(y=250, pick=(), pick_show=None, zero_bad=None, show=None):
    """Chips for the digits 0-9; pick = digits ringed at pick_show; zero_bad = show index that strikes out 0."""
    out = []
    for d in range(10):
        x = 45 + d * 90
        out.append(circ(x, y, 36, "#ffffff", str(d), stroke=ACC, lw=4, size=34, show=show))
        if d in pick: out.append(circ(x, y, 36, "#fff4cc", str(d), stroke=GOOD, lw=7, size=34, show=pick_show))
    if zero_bad is not None: out += [circ(45, y, 36, "#e4e0ea", "0", stroke=GREY, lw=4, size=34, show=zero_bad), lab(45, y + 66, "✗", 34, BAD, show=zero_bad)]
    return out
HOOK06 = [lab(450, 290, "147  ✓  climbs", 52, GOOD), lab(450, 380, "174  ✗", 52, BAD), lab(450, 560, "how many?", 70, BAD)]

video(id="mcx-06", slug="climbing-digits-strictly-increasing", title="Climbing Digits: Strictly Increasing Numbers", short_id="mcs-06", tool="Choose, then order",
  topic="counting numbers with strictly increasing digits by choosing the digits (combinations), since each choice has exactly one increasing order",
  tags=["counting", "combinations", "combinatorics", "digits", "choose", "increasing digits"],
  lines=[("hook", "Some numbers climb, like one four seven. Each digit is bigger than the one before. How many three digit numbers climb like that?"),
         ("hook_2", "Listing them all would take a while. With the right tool, you never write a single list."),
         ("q", "How many three digit numbers have strictly increasing digits? For example, one four seven."),
         ("strat", "Our tool is choose, then order. First choose which digits to use. Then count how many ways they can be ordered."),
         ("k1", "Now, key idea one. Zero can't be used. In a climbing number it would have to come first, and a number can't start with zero."),
         ("k2", "Now, key idea two. Any three different digits can be put in increasing order in exactly one way."),
         ("k3", "Now, key idea three. So counting the numbers is the same as counting the ways to choose three digits."),
         ("s1", "Now, step one. We choose three digits from one through nine. That's nine digits to choose from."),
         ("s2", "If order mattered, there would be nine times eight times seven choices. That's five hundred four."),
         ("s3", "But each group of three gets counted six times, once for every order."),
         ("s4", "Now, step two. Divide by six. Five hundred and four, divided by six, is eighty four."),
         ("s5", "So there are eighty four three digit numbers with strictly increasing digits."),
         ("why", "Check a small case. From one, two, three, four, choose three. That's four groups, and four climbing numbers. It matches."),
         ("m1", "A common mistake: stopping at nine times eight times seven. That counts every order, but only one order climbs."),
         ("m2", "Another trap: including zero. A number like zero one two isn't a three digit number."),
         ("try", "Now, your turn. How many three digit numbers have strictly decreasing digits, like seven three zero?"),
         ("pause", PAUSE),
         ("ans1", "Now, zero is allowed this time, because it can only go last. So choose three digits from all ten."),
         ("ans2", "So, ten times nine times eight, divided by six, is one hundred twenty."),
         ("recap", "Now, to recap. When only one order works, just choose the digits. Count ordered choices, then divide by the number of orders."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", diagram=sheet("SPRINT · PROBLEM 6", P06, HOOK06),
               items=[it("hook", "Digits that climb, like 147: how many 3-digit numbers?", "bullet"), it("q", "Strictly increasing digits", "note"), it("strat", "Tool: choose, then order", "good")]),
          dict(from_="k1", section="KEY IDEA", head="One order per choice", diagram=sheet("SPRINT · PROBLEM 6", P06, [*digits06(260, (1, 4, 7), 1, 0),
               lab(450, 440, "{1, 4, 7}  →  147 only", 44, ACC, show=1), lab(450, 570, "count numbers = count choices", 36, GOOD, show=2)]),
               items=[it("k1", "No 0: it would have to lead", "bullet"), it("k2", "3 different digits → exactly 1 increasing order", "bullet"), it("k3", "Count the numbers = count the choices", "bullet")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Choose 3 of the digits 1–9", diagram=sheet("SPRINT · PROBLEM 6", P06, [*digits06(250, (), None, 0),
               mline(400, "9 × 8 × 7 = 504 ordered", 1, INK, 38), mline(480, "each group counted 6 times", 2, MUTED, 34), mline(570, "504 ÷ 6 = 84", 3, ACC, 44), mline(660, "84 numbers", 4, GOOD, 44)]),
               items=[it("s1", "Choose 3 of the digits 1–9"), it("s2", "9 × 8 × 7 = 504 if order mattered"), it("s3", "Each group counted 6 times"), it("s4", "504 ÷ 6 = 84"),
                      it("s5", "84 numbers", "good"), it("why", "Check: from {1, 2, 3, 4} → 4 groups, 4 numbers ✓", "note")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ 9 × 8 × 7 = 504 → counts every order; only 1 climbs", "warn"), it("m2", "✗ Using 0 → 012 isn't a 3-digit number", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=sheet("YOUR TURN", T06, [*digits06(250, (7, 3, 0), 1),
               mline(420, "0 can go last → choose from 10", 1, ACC, 36), mline(530, "10 × 9 × 8 ÷ 6 = 120", 2, GOOD, 44)]),
               items=[it("try", "Strictly decreasing digits, like 730?", "bullet"), it("ans1", "0 allowed (only last) → choose 3 of 10"), it("ans2", "10 × 9 × 8 ÷ 6 = 120", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "One order works → just choose · ordered count ÷ number of orders", "good")])])

video(id="mcs-06", slug="climbing-digits-strictly-increasing", short=True, pair="mcx-06", title="Climbing Digits", tool="Choose, then order",
  topic="how many 3-digit numbers have strictly increasing digits",
  blurb="0 can't be used (it would have to lead). Any 3 of the digits 1–9 go in increasing order exactly one way.\nSo count choices: 9 × 8 × 7 ÷ 6 = 84.\n\n",
  tags=["counting", "combinations", "digits"],
  lines=[("hook", "Here's a puzzle. How many three digit numbers have strictly increasing digits, like one four seven?"),
         ("plan", "Plan: choose the digits, then order them."),
         ("s1", "Zero can't be used, because it would have to come first."),
         ("s2", "So choose three digits from one through nine."),
         ("s3", "Each group of three climbs in exactly one order."),
         ("s4", "So count the groups. Nine times eight times seven, divided by six."),
         ("pause", "Pause now! How many numbers?"),
         ("answer", "It's eighty four! Five hundred four divided by six."),
         ("cta", CTA_S)],
  scenes=[dict(from_="hook", section="CAN YOU SOLVE IT?", diagram=sheetS("SPRINT · PROBLEM 6", P06, HOOK06),
               items=[it("hook", "Strictly increasing digits, like 147: how many?", "bullet"), it("plan", "Choose, then order", "good")]),
          dict(from_="s1", section="CHOOSE, THEN ORDER", diagram=sheetS("SPRINT · PROBLEM 6", P06, [*digits06(260, (1, 4, 7), 2, 0), lab(450, 440, "{1, 4, 7}  →  147 only", 44, ACC, show=2)]),
               items=[it("s1", "No 0: it would lead"), it("s2", "Choose 3 of 1–9"), it("s3", "Each group: 1 climbing order")]),
          dict(from_="s4", section="CHOOSE, THEN ORDER", pause=True, diagram=sheetS("SPRINT · PROBLEM 6", P06, [*digits06(260, (), None, None), mline(420, "9 × 8 × 7 = 504", 0, INK, 42),
               mline(510, "÷ 6 orders each", 0, MUTED, 36), mline(610, "504 ÷ 6 = 84", 2, GOOD, 46)]),
               items=[it("s4", "9 × 8 × 7, then ÷ 6"), it("pause", "Pause: how many?", "bullet"), it("answer", "84!", "answer")])])

# ---------- 07  at least one 7 ----------
check(sum(1 for n in range(1000, 10000) if "7" in str(n)), 3168); check(sum(1 for n in range(100, 1000) if "5" in str(n)), 252)
check((8 * 9 ** 3, 9000 - 5832, 8 * 9 * 9, 900 - 648), (5832, 3168, 648, 252))
P07 = ["How many four-digit numbers have at least", "one digit equal to 7?"]
T07 = ["How many three-digit numbers have at least", "one digit equal to 5?"]
def slots07(vals, notes, show=None, y=330, x0=95, gap=190):
    out = []
    for i, (v, n) in enumerate(zip(vals, notes)):
        x = x0 + i * gap
        out += [box(x - 70, y - 60, 140, 120, str(v), 56, show=show), lab(x, y + 95, n, 22, MUTED, show=show)]
        if i < len(vals) - 1: out.append(lab(x + gap / 2, y, "×", 44, MUTED, show=show))
    return out
HOOK07 = [mline(270, "1007 · 7777 · 3170 · 9873 …", None, MUTED, 34), mline(350, "one 7? two? three? which spot?", None, MUTED, 32), lab(450, 560, "how many?", 70, BAD)]

video(id="mcx-07", slug="at-least-one-7-count-the-opposite", title="At Least One 7: Count the Opposite", short_id="mcs-07", tool="Count the opposite",
  topic="counting 'at least one' by counting the complement (numbers with none) and subtracting from the total",
  tags=["counting", "complementary counting", "combinatorics", "digits", "at least one", "multiplication principle"],
  lines=[("hook", "How many four digit numbers have at least one seven in them? Counting them directly is a mess."),
         ("hook_2", "You'd need one seven, two sevens, three sevens, in every spot. There's a much faster way."),
         ("q", "How many four digit numbers have at least one digit equal to seven?"),
         ("strat", "Our tool is count the opposite. Count the numbers with no seven at all, then subtract from the total."),
         ("k1", "First, key idea one. At least one is the opposite of none. Together they make up every number."),
         ("k2", "Next, key idea two. There are nine thousand numbers with four digits, from one thousand to nine thousand nine hundred ninety nine."),
         ("k3", "Then, key idea three. Counting numbers with no seven is easy. Just count the choices for each digit."),
         ("s1", "Okay, step one. The first digit can't be zero or seven. That leaves eight choices."),
         ("s2", "Each of the other three digits can be anything but seven. That's nine choices each."),
         ("s3", "Next, step two. Eight times nine times nine times nine is five thousand eight hundred thirty two numbers with no seven."),
         ("s4", "Then, step three. Subtract from the total. Nine thousand minus five thousand eight hundred thirty two."),
         ("s5", "That's three thousand one hundred sixty eight numbers with at least one seven."),
         ("why", "Why subtract? Every four digit number either has a seven or doesn't. So the two counts add up to nine thousand."),
         ("m1", "A common mistake: giving the first digit nine choices. It can't be zero or seven, so only eight digits are left."),
         ("m2", "Another trap: counting one seven in each spot and adding. Numbers with two sevens get counted twice."),
         ("try", "Now, your turn. How many three digit numbers have at least one digit equal to five?"),
         ("pause", PAUSE),
         ("ans1", "Okay, there are nine hundred numbers with three digits. With no five, it's eight times nine times nine, six hundred forty eight."),
         ("ans2", "So, nine hundred minus six hundred forty eight is two hundred fifty two."),
         ("recap", "Let's recap. For at least one, count the opposite. Count the numbers with none, then subtract from the total."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", diagram=sheet("SPRINT · PROBLEM 7", P07, HOOK07),
               items=[it("hook", "4-digit numbers with at least one 7?", "bullet"), it("hook_2", "Direct counting is a mess", "note"), it("strat", "Tool: count the opposite", "good")]),
          dict(from_="k1", section="KEY IDEA", head="At least one = all − none", diagram=sheet("SPRINT · PROBLEM 7", P07, [rect(60, 230, 780, 130, None, SOFT, stroke=False, r=16, show=0),
               lab(450, 295, "all 4-digit numbers: 9000", 38, INK, show=1), rect(60, 400, 500, 110, "no 7", "#e4e0ea", 36, INK, stroke=False, r=16, show=0),
               rect(580, 400, 260, 110, "at least one 7", "#cdeedb", 28, GOOD, stroke=False, r=16, show=0), mline(600, "count the easy side: no 7", 2, ACC, 36)]),
               items=[it("k1", "At least one ↔ none", "bullet"), it("k2", "1000–9999: 9000 numbers", "bullet"), it("k3", "No 7: count choices per digit", "bullet")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Count the numbers with no 7", diagram=sheet("SPRINT · PROBLEM 7", P07, [*slots07([8, 9, 9, 9], ["not 0, not 7", "not 7", "not 7", "not 7"], 0),
               mline(530, "8 × 9 × 9 × 9 = 5832", 2, INK, 40), mline(610, "9000 − 5832", 3, ACC, 40), mline(690, "= 3168", 4, GOOD, 44)]),
               items=[it("s1", "1st digit: 8 choices (not 0, not 7)"), it("s2", "Others: 9 choices each"), it("s3", "8 × 9 × 9 × 9 = 5832 with no 7"), it("s4", "9000 − 5832"),
                      it("s5", "3168 with at least one 7", "good"), it("why", "Every number has a 7 or doesn't → the two counts total 9000", "note")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ 9 choices for the 1st digit → not 0 and not 7: 8", "warn"), it("m2", "✗ Add one 7 per spot → double counts 7s", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=sheet("YOUR TURN", T07, [*slots07([8, 9, 9], ["not 0, not 5", "not 5", "not 5"], 1, 330, 190, 260),
               mline(540, "900 − 8 × 9 × 9 = 900 − 648", 1, ACC, 36), mline(630, "= 252", 2, GOOD, 46)]),
               items=[it("try", "3-digit numbers with at least one 5?", "bullet"), it("ans1", "900 total · 8 × 9 × 9 = 648 with no 5"), it("ans2", "900 − 648 = 252", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "At least one → count none · subtract from the total", "good")])])

video(id="mcs-07", slug="at-least-one-7-count-the-opposite", short=True, pair="mcx-07", title="At Least One 7", tool="Count the opposite",
  topic="how many 4-digit numbers have at least one digit 7",
  blurb="All 4-digit numbers: 9000. With no 7: 8 × 9 × 9 × 9 = 5832 (the first digit can't be 0 or 7).\n9000 − 5832 = 3168.\n\n",
  tags=["counting", "complementary counting", "digits"],
  lines=[("hook", "How many four digit numbers have at least one digit equal to seven?"),
         ("plan", "Plan: count the opposite."),
         ("s1", "In all, there are nine thousand numbers with four digits."),
         ("s2", "So count the numbers with no seven at all, digit by digit."),
         ("s3", "Careful. The first digit can't be zero."),
         ("pause", "Pause now! How many have a seven?"),
         ("answer", "It's three thousand one hundred sixty eight! With no seven, it's eight times nine cubed, five thousand eight hundred thirty two."),
         ("cta", CTA_S2)],
  scenes=[dict(from_="hook", section="CAN YOU SOLVE IT?", diagram=sheetS("SPRINT · PROBLEM 7", P07, HOOK07),
               items=[it("hook", "4-digit numbers with at least one 7?", "bullet"), it("plan", "Count the opposite", "good")]),
          dict(from_="s1", section="COUNT THE OPPOSITE", pause=True, diagram=sheetS("SPRINT · PROBLEM 7", P07, [mline(240, "all: 9000", 0, INK, 42),
               *slots07(["?", "?", "?", "?"], ["not 0, not 7", "not 7", "not 7", "not 7"], 1, 400), mline(560, "no 7s = ?", 1, BAD, 42),
               mline(650, "8 × 9 × 9 × 9 = 5832", 4, INK, 38), mline(730, "9000 − 5832 = 3168", 4, GOOD, 42)]),
               items=[it("s1", "All 4-digit numbers: 9000"), it("s2", "Count the numbers with no 7"), it("s3", "1st digit: not 0"), it("pause", "Pause: how many have a 7?", "bullet"),
                      it("answer", "3168!", "answer")])])

# ---------- 08  grid paths with a puddle ----------
def npaths(n, bad=()):
    t = [[0] * (n + 1) for _ in range(n + 1)]
    for i in range(n + 1):
        for j in range(n + 1):
            t[i][j] = 0 if (i, j) in bad else (1 if i == j == 0 else (t[i - 1][j] if i else 0) + (t[i][j - 1] if j else 0))
    return t
check(npaths(4)[4][4], 70); check(npaths(4, {(2, 2)})[4][4], 34); check(npaths(2)[2][2] ** 2, 36)
check(npaths(3)[3][3], 20); check(npaths(3, {(1, 1)})[3][3], 8); check(npaths(1)[1][1] * npaths(2)[2][2], 12)
check(math.comb(8, 4), 70)
P08 = ["Moving only right or up on a 4 × 4 grid of blocks,", "how many corner-to-corner paths avoid", "the center point?"]
T08 = ["Same rules on a 3 × 3 grid: how many paths avoid", "the point 1 right and 1 up from the start?"]
def grid08(n=4, cell=110, x0=60, top=250, bad=(2, 2), counts=None, path=None, path_show=None, show=None):
    """Lattice (0..n)²; screen y grows down. counts = show index for the add-the-corners numbers."""
    X = lambda i: x0 + i * cell; Y = lambda j: top + (n - j) * cell
    out = []
    for k in range(n + 1):
        out += [curve((X(0), Y(k)), (X(n), Y(k)), color=GREY, w=4, show=show), curve((X(k), Y(0)), (X(k), Y(n)), color=GREY, w=4, show=show)]
    if path: out.append(curve(*[(X(i), Y(j)) for i, j in path], color=ACC, w=9, show=path_show))
    out += [circ(X(0), Y(0), 14, INK, show=show), lab(X(0) - 28, Y(0) + 34, "A", 30, INK, show=show), circ(X(n), Y(n), 14, INK, show=show), lab(X(n) + 28, Y(n) - 30, "B", 30, INK, show=show)]
    if bad: out.append(circ(X(bad[0]), Y(bad[1]), 26, BLUE, show=show))
    if counts is not None:
        t = npaths(n, {bad} if bad else set())
        for i in range(n + 1):
            for j in range(n + 1):
                if (i, j) == (0, 0): continue
                out.append(circ(X(i), Y(j), 24, "#ffffff" if (i, j) != bad else "#dbe7fb", str(t[i][j]), stroke=GOOD if (i, j) == (n, n) else MUTED, lw=3, size=22, show=counts))
    return out
PATH08 = [(0, 0), (1, 0), (2, 0), (2, 1), (2, 2), (3, 2), (3, 3), (4, 3), (4, 4)]
HOOK08 = [*grid08(path=PATH08, path_show=None), lab(720, 470, "puddle", 30, BLUE), arrow((640, 470), (310, 470), BLUE), lab(720, 620, "paths = ?", 46, BAD)]

video(id="mcx-08", slug="grid-paths-with-a-puddle", title="Grid Paths with a Puddle", short_id="mcs-08", tool="Count the opposite, then multiply",
  topic="counting lattice paths with combinations, and subtracting the paths through a blocked point (multiply ways in by ways out)",
  tags=["counting", "lattice paths", "grid paths", "combinations", "complementary counting", "combinatorics"],
  lines=[("hook", "You walk from one corner of a city grid to the opposite corner, only moving right or up. But there's a puddle in the middle."),
         ("hook_2", "How many paths avoid the puddle? Drawing them all would be a nightmare."),
         ("q", "On a four by four grid of blocks, how many shortest paths from corner to corner avoid the center point?"),
         ("strat", "Our tool is count the opposite, then multiply. Count all paths, then subtract the paths that hit the puddle."),
         ("k1", "First, key idea one. Every shortest path uses four rights and four ups, in some order. That's eight moves."),
         ("k2", "Next, key idea two. So a path is just a choice of which four of the eight moves go right."),
         ("k3", "Then, key idea three. To pass through a point, multiply the ways to reach it by the ways to leave it."),
         ("s1", "Okay, step one. Choose four of eight moves. Eight times seven times six times five, divided by twenty four, is seventy."),
         ("s2", "Next, step two. To reach the center, you need two rights and two ups. That's six ways."),
         ("s3", "And from the center to the corner, there are six more ways. So six times six is thirty six paths through the puddle."),
         ("s4", "Then, step three. Seventy minus thirty six is thirty four paths that stay dry."),
         ("why", "Check it another way. Write the number of paths at each point, adding from below and left, with zero at the puddle."),
         ("s5", "The top corner gets thirty four. Both methods agree."),
         ("m1", "A common mistake: adding the two halves instead of multiplying. Each first half pairs with every second half."),
         ("m2", "Another trap: subtracting just one path through the puddle. Every path through it must go, all thirty six."),
         ("try", "Now, your turn. On a three by three grid, how many paths avoid the point one block right and one block up from the start?"),
         ("pause", PAUSE),
         ("ans1", "Okay, all paths choose three of six moves, twenty ways. Through that point, two ways in, times six ways out, is twelve."),
         ("ans2", "So, twenty minus twelve leaves eight paths."),
         ("recap", "Let's recap. Count all paths by choosing moves. Multiply in and out to count paths through the bad point, then subtract."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", diagram=sheet("SPRINT · PROBLEM 8", P08, HOOK08),
               items=[it("hook", "Corner to corner, only right or up · avoid the puddle", "bullet"), it("q", "4 × 4 blocks · avoid the center point", "note"),
                      it("strat", "Tool: count the opposite, then multiply", "good")]),
          dict(from_="k1", section="KEY IDEA", head="A path is a choice of moves", diagram=sheet("SPRINT · PROBLEM 8", P08, [*grid08(path=PATH08, path_show=0, bad=None),
               mline(260, "R R U U R U R U", 0, ACC, 30, 560), mline(340, "4 R + 4 U = 8 moves", 1, INK, 30, 560), mline(420, "choose the 4 R's", 1, GOOD, 30, 560),
               mline(540, "through a point:", 2, MUTED, 28, 560), mline(600, "ways in × ways out", 2, ACC, 30, 560)]),
               items=[it("k1", "4 rights + 4 ups = 8 moves", "bullet"), it("k2", "Path = which 4 moves go right", "bullet"), it("k3", "Through a point: ways in × ways out", "bullet")]),
          dict(from_="s1", section="WORKED SOLUTION", head="All paths − wet paths", diagram=sheet("SPRINT · PROBLEM 8", P08, [*grid08(), mline(260, "all: 70", 0, INK, 36, 560),
               mline(350, "A → puddle: 6", 1, MUTED, 30, 560), mline(420, "puddle → B: 6", 2, MUTED, 30, 560), mline(500, "wet: 6 × 6 = 36", 2, BAD, 32, 560), mline(600, "70 − 36 = 34", 3, GOOD, 40, 560)]),
               items=[it("s1", "8 × 7 × 6 × 5 ÷ 24 = 70 paths"), it("s2", "A → center: 6 ways"), it("s3", "Center → B: 6 · wet = 6 × 6 = 36"), it("s4", "70 − 36 = 34 dry paths", "good")]),
          dict(from_="why", section="WORKED SOLUTION", head="Check: add the corners", diagram=sheet("SPRINT · PROBLEM 8", P08, [*grid08(counts=0), mline(300, "each point =", 0, MUTED, 30, 560),
               mline(360, "below + left", 0, ACC, 32, 560), mline(440, "puddle = 0", 0, BLUE, 32, 560), mline(560, "B = 34 ✓", 1, GOOD, 40, 560)]),
               items=[it("why", "Write paths at each point · add below + left · 0 at the puddle", "bullet"), it("s5", "Top corner: 34 · both methods agree", "good")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ 6 + 6 → each first half pairs with every second half: 6 × 6", "warn"), it("m2", "✗ Subtract 1 wet path → all 36 must go", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=sheet("YOUR TURN", T08, [*grid08(3, 130, 80, 210, (1, 1)), mline(280, "all: 20", 1, INK, 34, 560),
               mline(370, "wet: 2 × 6 = 12", 1, BAD, 32, 560), mline(480, "20 − 12 = 8", 2, GOOD, 40, 560)]),
               items=[it("try", "3 × 3 grid · avoid the point (1 right, 1 up)", "bullet"), it("ans1", "All: 20 · through it: 2 × 6 = 12"), it("ans2", "20 − 12 = 8", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "All paths: choose the moves · bad point: in × out · subtract", "good")])])

video(id="mcs-08", slug="grid-paths-with-a-puddle", short=True, pair="mcx-08", title="Grid Paths with a Puddle", tool="Count the opposite, then multiply",
  topic="corner-to-corner paths on a 4 × 4 grid that avoid the center point",
  blurb="Every path is 4 rights and 4 ups: choose 4 of 8 moves = 70 paths.\nThrough the center: 6 ways in × 6 ways out = 36. 70 − 36 = 34.\n\n",
  tags=["counting", "lattice paths", "combinations"],
  lines=[("hook", "Corner to corner on a four by four grid, moving only right or up. How many paths avoid the puddle in the center?"),
         ("plan", "Plan: count all paths, then subtract the wet ones."),
         ("s1", "Every path is four rights and four ups. Choosing four of eight moves gives seventy paths."),
         ("s2", "So count the wet paths. Each one goes into the center, then back out."),
         ("pause", "Pause now! How many paths stay dry?"),
         ("answer", "It's thirty four! Six ways in, times six ways out, is thirty six wet paths."),
         ("cta", CTA_S3)],
  scenes=[dict(from_="hook", section="CAN YOU SOLVE IT?", diagram=sheetS("SPRINT · PROBLEM 8", P08, HOOK08),
               items=[it("hook", "Corner to corner · avoid the puddle", "bullet"), it("plan", "All paths − wet paths", "good")]),
          dict(from_="s1", section="COUNT THE OPPOSITE", pause=True, diagram=sheetS("SPRINT · PROBLEM 8", P08, [*grid08(), mline(260, "all: 70", 0, INK, 36, 560),
               mline(360, "wet: ? in × ? out", 1, BAD, 30, 560), mline(440, "6 × 6 = 36", 3, BAD, 34, 560), mline(560, "70 − 36 = 34", 3, GOOD, 40, 560)]),
               items=[it("s1", "Choose 4 of 8 moves: 70 paths"), it("s2", "Wet paths: in to the center, then out"), it("pause", "Pause: how many stay dry?", "bullet"), it("answer", "34!", "answer")])])

# ---------- 09  two dice, a prime sum ----------
PR = {2, 3, 5, 7, 11}
check(Fr(sum(1 for a in range(1, 7) for b in range(1, 7) if a + b in PR), 36), Fr(5, 12))
check([sum(1 for a in range(1, 7) for b in range(1, 7) if a + b == s) for s in sorted(PR)], [1, 2, 4, 6, 2])
check(Fr(sum(1 for a in range(1, 7) for b in range(1, 7) if a * b % 2 == 0), 36), Fr(3, 4)); check(1 - Fr(9, 36), Fr(3, 4))
P09 = ["Two fair six-sided dice are rolled. What is", "the probability that the sum is prime?", "Express your answer as a common fraction."]
T09 = ["Two fair dice are rolled. What is the", "probability that the product is even?"]
def table09(op="+", shade=None, show=None, x0=250, y0=270, c=66):
    """6×6 outcome table; shade = show index that tints the favorable cells (prime sums, or odd products in red)."""
    out = [lab(x0 - 50, y0 - 30, op, 30, ACC, show=show)]
    for k in range(6):
        out += [lab(x0 + k * c + 30, y0 - 30, str(k + 1), 26, MUTED, show=show), lab(x0 - 30, y0 + k * c + 30, str(k + 1), 26, MUTED, show=show)]
    for a in range(1, 7):
        for b in range(1, 7):
            v = a + b if op == "+" else a * b; x, y = x0 + (b - 1) * c, y0 + (a - 1) * c
            out.append(rect(x, y, 60, 60, str(v), "#ffffff", 24, INK, stroke="#d8cfb8", r=8, show=show))
            hit = v in PR if op == "+" else v % 2 == 1
            if hit and shade is not None: out.append(rect(x, y, 60, 60, str(v), "#cdeedb" if op == "+" else "#f6d6d0", 24, GOOD if op == "+" else BAD, stroke=False, r=8, show=shade))
    return out
HOOK09 = [lab(450, 320, "roll 1 and 5 → sum 6", 50, INK), lab(450, 430, "prime?", 60, MUTED), lab(450, 590, "P = ?", 70, BAD)]

video(id="mcx-09", slug="two-dice-a-prime-sum", title="Two Dice, a Prime Sum", short_id="mcs-09", tool="Make a 6×6 table",
  topic="probability with two dice using a 6 × 6 outcome table, counting favorable outcomes over 36",
  tags=["probability", "dice", "prime numbers", "outcome table", "counting", "common fraction"],
  lines=[("hook", "Roll two dice and add them. What's the chance the sum is a prime number?"),
         ("hook_2", "It sounds like a guess. But a simple table turns it into counting."),
         ("q", "Here's the question. You roll two ordinary dice, each with six sides. What is the probability that the sum is prime? Give a common fraction."),
         ("strat", "Our tool is make a six by six table. Every roll gets its own cell, and every cell is equally likely."),
         ("k1", "First, key idea one. Two dice give six times six, or thirty six, equally likely outcomes."),
         ("k2", "Next, key idea two. The possible sums run from two to twelve. The primes among them are two, three, five, seven, and eleven."),
         ("k3", "Then, key idea three. Probability is favorable cells over all cells. Then simplify."),
         ("s1", "Okay, step one. Fill each cell with its sum, and shade the primes."),
         ("s2", "A sum of two happens once. Three happens twice. Five happens four times."),
         ("s3", "And seven happens six times, the most of any sum. Eleven happens twice."),
         ("s4", "Next, step two. Add them up. One plus two plus four plus six plus two is fifteen cells."),
         ("s5", "Then, step three. Fifteen out of thirty six simplifies to five twelfths."),
         ("why", "Why a table? It keeps three plus four and four plus three as separate cells, so every cell is equally likely."),
         ("m1", "A common mistake: counting nine as prime. Nine is three times three, so it's not prime."),
         ("m2", "Another trap: treating the eleven sums as equally likely. A sum of seven is six times as likely as a sum of two."),
         ("try", "Now, your turn. Roll two dice and multiply. What's the probability that the product is even?"),
         ("pause", PAUSE),
         ("ans1", "Okay, a product is odd only when both dice are odd. That's three times three, or nine cells."),
         ("ans2", "So, the probability is one minus nine out of thirty six, which is three fourths."),
         ("recap", "Let's recap. Make the table, shade the favorable cells, count them, and divide by thirty six."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", diagram=sheet("SPRINT · PROBLEM 9", P09, HOOK09),
               items=[it("hook", "Two dice: P(sum is prime)?", "bullet"), it("hook_2", "A table turns it into counting", "note"), it("strat", "Tool: make a 6×6 table", "good")]),
          dict(from_="k1", section="KEY IDEA", head="36 equally likely cells", diagram=sheet("SPRINT · PROBLEM 9", P09, [*table09(show=0), mline(720, "primes: 2, 3, 5, 7, 11", 1, ACC, 32, 250)]),
               items=[it("k1", "6 × 6 = 36 equally likely outcomes", "bullet"), it("k2", "Sums 2–12 · primes: 2, 3, 5, 7, 11", "bullet"), it("k3", "P = favorable ÷ 36, then simplify", "bullet")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Shade the prime sums", diagram=sheet("SPRINT · PROBLEM 9", P09, [*table09(shade=0), mline(720, "1 + 2 + 4 + 6 + 2 = 15 → 15/36 = 5/12", 3, GOOD, 30, 160)]),
               items=[it("s1", "Fill in sums · shade the primes"), it("s2", "2: 1 · 3: 2 · 5: 4"), it("s3", "7: 6 · 11: 2"), it("s4", "1 + 2 + 4 + 6 + 2 = 15"), it("s5", "15/36 = 5/12", "good"),
                      it("why", "3 + 4 and 4 + 3 are different cells → all 36 equally likely", "note")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ 9 is prime → 9 = 3 × 3", "warn"), it("m2", "✗ 11 equally likely sums → 7 is 6× as likely as 2", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=sheet("YOUR TURN", T09, [*table09("×", shade=1), mline(720, "odd: 3 × 3 = 9 → P(even) = 1 − 9/36 = 3/4", 2, GOOD, 28, 130)]),
               items=[it("try", "Two dice: P(product is even)?", "bullet"), it("ans1", "Odd only if both odd: 3 × 3 = 9 cells"), it("ans2", "1 − 9/36 = 3/4", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Make the table · shade · count · ÷ 36 · simplify", "good")])])

video(id="mcs-09", slug="two-dice-a-prime-sum", short=True, pair="mcx-09", title="Two Dice, a Prime Sum", tool="Make a 6×6 table",
  topic="the probability that the sum of two dice is prime",
  blurb="36 equally likely rolls. Prime sums: 2, 3, 5, 7, 11, which happen 1 + 2 + 4 + 6 + 2 = 15 ways.\n15/36 = 5/12. (9 is not prime!)\n\n",
  tags=["probability", "dice", "prime numbers"],
  lines=[("hook", "Roll two dice and add. What's the probability the sum is prime?"),
         ("plan", "Plan: make a six by six table."),
         ("s1", "There are thirty six equally likely rolls."),
         ("s2", "The prime sums are two, three, five, seven, and eleven."),
         ("s3", "So count the cells with a prime sum."),
         ("pause", "Pause now! What's the probability?"),
         ("answer", "It's five out of twelve! Fifteen of the thirty six cells have a prime sum."),
         ("cta", CTA_S)],
  scenes=[dict(from_="hook", section="CAN YOU SOLVE IT?", diagram=sheetS("SPRINT · PROBLEM 9", P09, HOOK09),
               items=[it("hook", "Two dice: P(sum is prime)?", "bullet"), it("plan", "Make a 6×6 table", "good")]),
          dict(from_="s1", section="MAKE A 6×6 TABLE", pause=True, diagram=sheetS("SPRINT · PROBLEM 9", P09, [*table09(shade=4, show=0), mline(720, "15/36 = 5/12", 4, GOOD, 40, 330)]),
               items=[it("s1", "36 equally likely rolls"), it("s2", "Primes: 2, 3, 5, 7, 11"), it("s3", "Count the prime cells"), it("pause", "Pause: the probability?", "bullet"), it("answer", "5/12!", "answer")])])

# ---------- 10  matching socks ----------
def p_same(r, b):
    socks = "R" * r + "B" * b; pairs = [(i, j) for i in range(len(socks)) for j in range(i + 1, len(socks))]
    return Fr(sum(1 for i, j in pairs if socks[i] == socks[j]), len(pairs))
check(p_same(4, 6), Fr(7, 15)); check(p_same(3, 5), Fr(13, 28))
check((math.comb(4, 2), math.comb(6, 2), math.comb(10, 2), math.comb(3, 2), math.comb(5, 2), math.comb(8, 2)), (6, 15, 45, 3, 10, 28))
check(Fr(4, 10) * Fr(3, 9) + Fr(6, 10) * Fr(5, 9), Fr(7, 15)); check(Fr(4, 10) * Fr(3, 9), Fr(2, 15)); check(Fr(6, 10) * Fr(5, 9), Fr(1, 3))
P10 = ["A drawer holds 4 red and 6 blue socks. Two are", "drawn at random. What is the probability", "they match? Express as a common fraction."]
T10 = ["A drawer holds 3 red and 5 blue socks. Two are", "drawn. What is the probability they match?"]
def socks10(r=4, b=6, y=270, show=None):
    gap = 80 if r + b <= 10 else 70; x0 = 450 - (r + b - 1) * gap / 2
    return [circ(x0 + i * gap, y, 30, RED if i < r else BLUE, show=show) for i in range(r + b)]
HOOK10 = [*socks10(), lab(450, 420, "grab 2 in the dark", 40, MUTED), lab(450, 560, "match?  P = ?", 64, BAD)]

video(id="mcx-10", slug="matching-socks-in-the-dark", title="Matching Socks in the Dark", short_id="mcs-10", tool="Count pairs",
  topic="probability of drawing two of the same color by counting pairs (combinations) of matching outcomes over all pairs",
  tags=["probability", "combinations", "counting pairs", "without replacement", "common fraction", "socks problem"],
  lines=[("hook", "It's dark, and you grab two socks from a drawer. What are the chances they match?"),
         ("hook_2", "The drawer has four red socks and six blue socks. Let's count our way to the answer."),
         ("q", "A drawer holds four red and six blue socks. Two are drawn at random. What's the probability they're the same color?"),
         ("strat", "Our tool is count pairs. Count the matching pairs, count all possible pairs, and divide."),
         ("k1", "First, key idea one. The order you grab the socks doesn't matter. A pair is just a group of two."),
         ("k2", "Next, key idea two. To count pairs from a group, multiply the size by one less, then divide by two."),
         ("k3", "Then, key idea three. Matching means both red or both blue. Add those two counts."),
         ("s1", "Okay, step one. Red pairs: four times three, divided by two, is six."),
         ("s2", "Blue pairs: six times five, divided by two, is fifteen."),
         ("s3", "So there are twenty one matching pairs."),
         ("s4", "Next, step two. All pairs: ten times nine, divided by two, is forty five."),
         ("s5", "Then, step three. Twenty one out of forty five simplifies to seven out of fifteen."),
         ("why", "Check it another way. Both red has probability two fifteenths, and both blue has one third. Together, seven fifteenths."),
         ("m1", "A common mistake: forgetting that the first sock is gone. The second draw has only nine socks left."),
         ("m2", "Another trap: counting ordered pairs on top but unordered pairs on the bottom. Use the same kind for both."),
         ("try", "Now, your turn. A drawer holds three red and five blue socks. Draw two. What's the probability they match?"),
         ("pause", PAUSE),
         ("ans1", "Okay, red pairs are three, and blue pairs are ten. That's thirteen matching pairs."),
         ("ans2", "All pairs: eight times seven over two, twenty eight. So the probability is thirteen out of twenty eight."),
         ("recap", "Let's recap. Count the matching pairs, count all pairs, and divide. Then simplify."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", diagram=sheet("SPRINT · PROBLEM 10", P10, HOOK10),
               items=[it("hook", "Grab 2 socks in the dark: P(match)?", "bullet"), it("hook_2", "4 red · 6 blue", "note"), it("strat", "Tool: count pairs", "good")]),
          dict(from_="k1", section="KEY IDEA", head="Pairs, not orders", diagram=sheet("SPRINT · PROBLEM 10", P10, [*socks10(), mline(380, "pair = group of 2 (order doesn't matter)", 0, INK, 32),
               mline(470, "pairs from n = n × (n − 1) ÷ 2", 1, ACC, 36), mline(570, "match = both red + both blue", 2, GOOD, 34)]),
               items=[it("k1", "Order doesn't matter: a pair is a group of 2", "bullet"), it("k2", "Pairs from n: n × (n − 1) ÷ 2", "bullet"), it("k3", "Match = both red or both blue", "bullet")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Matching pairs ÷ all pairs", diagram=sheet("SPRINT · PROBLEM 10", P10, [*socks10(), mline(360, "red: 4 × 3 ÷ 2 = 6", 0, RED, 34),
               mline(430, "blue: 6 × 5 ÷ 2 = 15", 1, BLUE, 34), mline(500, "match: 21", 2, INK, 34), mline(580, "all: 10 × 9 ÷ 2 = 45", 3, MUTED, 34), mline(680, "21/45 = 7/15", 4, GOOD, 44)]),
               items=[it("s1", "Red pairs: 4 × 3 ÷ 2 = 6"), it("s2", "Blue pairs: 6 × 5 ÷ 2 = 15"), it("s3", "21 matching pairs"), it("s4", "All pairs: 10 × 9 ÷ 2 = 45"), it("s5", "21/45 = 7/15", "good"),
                      it("why", "Check: 4/10 × 3/9 + 6/10 × 5/9 = 2/15 + 1/3 = 7/15 ✓", "note")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ 4/10 × 4/10 → the 1st sock is gone: 9 left", "warn"), it("m2", "✗ Ordered on top, unordered below → same kind for both", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=sheet("YOUR TURN", T10, [*socks10(3, 5), mline(380, "match: 3 + 10 = 13", 1, INK, 36), mline(470, "all: 8 × 7 ÷ 2 = 28", 2, MUTED, 36),
               mline(580, "P = 13/28", 2, GOOD, 46)]),
               items=[it("try", "3 red · 5 blue · P(match)?", "bullet"), it("ans1", "Red 3 + blue 10 = 13 matching pairs"), it("ans2", "All 28 → 13/28", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Matching pairs ÷ all pairs · simplify", "good")])])

video(id="mcs-10", slug="matching-socks-in-the-dark", short=True, pair="mcx-10", title="Matching Socks in the Dark", tool="Count pairs",
  topic="the probability that two socks drawn from 4 red and 6 blue match",
  blurb="Red pairs: 4 × 3 ÷ 2 = 6. Blue pairs: 6 × 5 ÷ 2 = 15. All pairs: 10 × 9 ÷ 2 = 45.\n(6 + 15) ÷ 45 = 21/45 = 7/15.\n\n",
  tags=["probability", "combinations", "socks problem"],
  lines=[("hook", "A drawer has four red socks and six blue socks. Grab two in the dark. What's the chance they match?"),
         ("plan", "Plan: count pairs."),
         ("s1", "All pairs: ten times nine over two, which is forty five."),
         ("s2", "So count the matching pairs: both red, or both blue."),
         ("pause", "Pause now! What's the probability, simplified?"),
         ("answer", "It's seven out of fifteen! Six red pairs plus fifteen blue pairs is twenty one, out of forty five."),
         ("cta", CTA_S2)],
  scenes=[dict(from_="hook", section="CAN YOU SOLVE IT?", diagram=sheetS("SPRINT · PROBLEM 10", P10, HOOK10),
               items=[it("hook", "4 red · 6 blue · grab 2: P(match)?", "bullet"), it("plan", "Count pairs", "good")]),
          dict(from_="s1", section="COUNT PAIRS", pause=True, diagram=sheetS("SPRINT · PROBLEM 10", P10, [*socks10(), mline(360, "all: 10 × 9 ÷ 2 = 45", 0, MUTED, 36),
               mline(440, "matching pairs = ?", 1, BAD, 36), mline(530, "red 6 + blue 15 = 21", 3, INK, 36), mline(620, "21/45 = 7/15", 3, GOOD, 46)]),
               items=[it("s1", "All pairs: 45"), it("s2", "Matching: both red or both blue"), it("pause", "Pause: simplified?", "bullet"), it("answer", "7/15!", "answer")])])

# ---------- 11  two hoses and a drain ----------
check(1 / (Fr(1, 6) + Fr(1, 3) - Fr(1, 4)), 4); check(1 / (Fr(1, 4) + Fr(1, 12) - Fr(1, 6)), 6)
check((Fr(2, 12), Fr(4, 12), Fr(3, 12)), (Fr(1, 6), Fr(1, 3), Fr(1, 4))); check(Fr(4, 6) + Fr(4, 3) - 1, 1)
P11 = ["Hose A fills a pool in 6 hours; hose B fills it", "in 3 hours. A drain empties it in 4 hours. With", "all three open, how many hours to fill it?"]
T11 = ["A fills a pool in 4 hours, B in 12 hours, and a", "drain empties it in 6 hours. All open: how long?"]
def row12(y, n, color, label, show=None):
    """A strip of twelve cells (twelfths of the pool per hour) with the first n filled."""
    out = [lab(30, y, label, 26, color, "left", show=show)]
    for k in range(12):
        out.append(rect(340 + k * 45, y - 24, 41, 48, None, color if k < n else "#ffffff", stroke=False if k < n else "#d8cfb8", r=6, show=show))
    return out
P11S = ["Hose A fills a pool in 6 h, hose B in 3 h.", "A drain empties it in 4 h. With all three", "open, how many hours to fill it?"]
HOOK11 = [lab(170, 300, "A: 6 h", 40, BLUE), lab(450, 300, "B: 3 h", 40, ACC), lab(730, 300, "drain: 4 h", 40, RED),
          lab(450, 430, "all three open", 36, MUTED), lab(450, 580, "hours = ?", 70, BAD)]

video(id="mcx-11", slug="two-hoses-and-a-drain", title="Two Hoses and a Drain: Add the Rates", short_id="mcs-11", tool="Add the rates",
  topic="work-rate problems: turning times into rates (jobs per hour), adding helpers and subtracting a drain",
  tags=["work problems", "rates", "rate problems", "fractions", "word problems", "pipes and cisterns"],
  lines=[("hook", "Two hoses fill a pool while a drain lets water out. How long until the pool is full?"),
         ("hook_2", "You can't just add the hours. But you can add something else."),
         ("q", "One hose fills the pool in six hours, and a second hose takes three. The drain empties it in four. All three open: how long?"),
         ("strat", "Our tool is add the rates. Turn each time into pools per hour, then add, and subtract the drain."),
         ("k1", "First, key idea one. A rate is the job per hour. Six hours for one pool means one sixth of a pool each hour."),
         ("k2", "Next, key idea two. Rates working together add. A drain works against you, so subtract its rate."),
         ("k3", "Then, key idea three. Time equals one job divided by the combined rate."),
         ("s1", "Okay, step one. The first hose fills one sixth per hour. The second fills one third per hour."),
         ("s2", "And the drain empties one fourth per hour."),
         ("s3", "Next, step two. Use twelfths. One sixth is two twelfths, one third is four twelfths, and one fourth is three twelfths."),
         ("s4", "So each hour, the pool gains two plus four minus three. That's three parts out of twelve."),
         ("s5", "Then, step three. Three twelfths equals one fourth. One fourth of the pool per hour means four hours."),
         ("why", "Let's check it. In four hours, the first hose fills two thirds, the second fills four thirds, and the drain removes one. Exactly one pool."),
         ("m1", "A common mistake: adding or averaging the hours. Times don't add. Rates do."),
         ("m2", "Another trap: adding the drain's rate. It removes water, so its rate is subtracted."),
         ("try", "Now, your turn. One hose takes four hours, another takes twelve, and the drain empties the pool in six. How long?"),
         ("pause", PAUSE),
         ("ans1", "Okay, using twelve parts: three plus one minus two is two parts out of twelve. That's one sixth of the pool per hour."),
         ("ans2", "So, the pool fills in six hours."),
         ("recap", "Let's recap. Turn times into rates, add the helpers, subtract the drain, then flip the combined rate to get the time."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", diagram=sheet("SPRINT · PROBLEM 11", P11, HOOK11),
               items=[it("hook", "2 hoses fill · 1 drain empties: how long?", "bullet"), it("q", "A: 6 h · B: 3 h · drain: 4 h", "note"), it("strat", "Tool: add the rates", "good")]),
          dict(from_="k1", section="KEY IDEA", head="Times don't add. Rates do.", diagram=sheet("SPRINT · PROBLEM 11", P11, [mline(280, "6 hours per pool", 0, MUTED, 36),
               mline(350, "→ 1/6 pool per hour", 0, ACC, 40), mline(460, "helpers add · drain subtracts", 1, INK, 36), mline(570, "time = 1 ÷ combined rate", 2, GOOD, 40)]),
               items=[it("k1", "6 h for 1 pool → 1/6 pool per hour", "bullet"), it("k2", "Helpers add · the drain subtracts", "bullet"), it("k3", "Time = 1 job ÷ combined rate", "bullet")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Count in twelfths", diagram=sheet("SPRINT · PROBLEM 11", P11, [*row12(290, 2, BLUE, "A: 1/6 = 2/12", 0), *row12(380, 4, ACC, "B: 1/3 = 4/12", 0),
               *row12(470, 3, RED, "drain: −3/12", 1), *row12(580, 3, GOOD, "net: 3/12 = 1/4", 3), mline(680, "1/4 pool per hour → 4 hours", 4, GOOD, 40)]),
               items=[it("s1", "A: 1/6 per hour · B: 1/3 per hour"), it("s2", "Drain: −1/4 per hour"), it("s3", "In twelfths: 2 + 4 − 3"), it("s4", "= 3/12 of the pool per hour"),
                      it("s5", "3/12 = 1/4 → 4 hours", "good"), it("why", "Check: 4/6 + 4/3 − 4/4 = 1 pool ✓", "note")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Add or average the hours → add the rates", "warn"), it("m2", "✗ Add the drain → subtract its rate", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=sheet("YOUR TURN", T11, [*row12(250, 3, BLUE, "A: 1/4 = 3/12", 1), *row12(340, 1, ACC, "B: 1/12", 1),
               *row12(430, 2, RED, "drain: −2/12", 1), *row12(540, 2, GOOD, "net: 2/12 = 1/6", 1), mline(650, "→ 6 hours", 2, GOOD, 44)]),
               items=[it("try", "A: 4 h · B: 12 h · drain: 6 h → how long?", "bullet"), it("ans1", "3 + 1 − 2 = 2/12 = 1/6 per hour"), it("ans2", "6 hours", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Times → rates · add helpers · subtract the drain · time = 1 ÷ rate", "good")])])

video(id="mcs-11", slug="two-hoses-and-a-drain", short=True, pair="mcx-11", title="Two Hoses and a Drain", tool="Add the rates",
  topic="how long two hoses and a drain take to fill a pool",
  blurb="Rates add: A fills 1/6 per hour, B fills 1/3, the drain empties 1/4.\n2/12 + 4/12 − 3/12 = 3/12 = 1/4 pool per hour, so 4 hours.\n\n",
  tags=["work problems", "rates", "fractions"],
  lines=[("hook", "Here's a puzzle. One hose fills the pool in six hours, and another takes three. The drain empties it in four. All open, how long?"),
         ("plan", "Plan: add the rates."),
         ("s1", "The first hose fills one sixth of the pool per hour, and the second fills one third."),
         ("s2", "The drain takes away one fourth per hour."),
         ("s3", "So add the hoses, and subtract the drain."),
         ("pause", "Pause now! How many hours?"),
         ("answer", "It's four hours! Together, they fill one fourth of the pool each hour."),
         ("cta", CTA_S3)],
  scenes=[dict(from_="hook", section="CAN YOU SOLVE IT?", diagram=sheetS("SPRINT · PROBLEM 11", P11S, HOOK11),
               items=[it("hook", "A: 6 h · B: 3 h · drain: 4 h → how long?", "bullet"), it("plan", "Add the rates", "good")]),
          dict(from_="s1", section="ADD THE RATES", pause=True, diagram=sheetS("SPRINT · PROBLEM 11", P11S, [mline(240, "A: 1/6 pool per hour", 0, BLUE, 38),
               mline(310, "B: 1/3 pool per hour", 0, ACC, 38), mline(380, "drain: −1/4 per hour", 1, RED, 38), mline(470, "total rate = ?", 2, BAD, 40),
               mline(570, "2/12 + 4/12 − 3/12 = 1/4", 4, INK, 36), mline(660, "→ 4 hours", 4, GOOD, 46)]),
               items=[it("s1", "A: 1/6 · B: 1/3 per hour"), it("s2", "Drain: −1/4 per hour"), it("s3", "Add the hoses, subtract the drain"), it("pause", "Pause: how many hours?", "bullet"),
                      it("answer", "4 hours!", "answer")])])

# ---------- 12  the average speed trap ----------
check(Fr(120, 60 // 30 + 60 // 60), 40); check(Fr(240, 120 // 40 + 120 // 60), 48)
check(Fr(2 * 30 * 60, 30 + 60), 40); check(Fr(2 * 40 * 60, 40 + 60), 48)
for d in (30, 90, 150): check(Fr(2 * d) / (Fr(d, 30) + Fr(d, 60)), 40)
P12 = ["You drive to a town at 30 mph and return on", "the same road at 60 mph. What is your average", "speed for the whole round trip?"]
T12 = ["A car climbs a mountain road at 40 mph and comes", "back down at 60 mph. Average speed for the trip?"]
def road12(dist, v1, v2, there=None, back=None, a="home", b="town", y=280, dshow=None):
    x0, x1 = 120, 780
    return [curve((x0, y), (x1, y), color=GREY, w=6), circ(x0, y, 16, INK), circ(x1, y, 16, INK), lab(x0, y + 45, a, 26, MUTED), lab(x1, y + 45, b, 26, MUTED),
            lab(450, y - 40, f"{dist} miles", 30, INK, show=dshow),
            arrow((x0 + 30, y + 110), (x1 - 30, y + 110), BLUE, show=there), lab(450, y + 150, f"{v1} mph · {Fr(dist, v1)} h", 32, BLUE, show=there),
            arrow((x1 - 30, y + 220), (x0 + 30, y + 220), RED, show=back), lab(450, y + 260, f"{v2} mph · {Fr(dist, v2)} h", 32, RED, show=back)]
HOOK12 = [mline(280, "there: 30 mph →", None, BLUE, 40, 120), mline(360, "← back: 60 mph", None, RED, 40, 120), lab(450, 500, "average = 45?", 56, BAD), lab(450, 590, "(most people's guess)", 28, MUTED)]

video(id="mcx-12", slug="the-average-speed-trap", title="The Average Speed Trap", short_id="mcs-12", tool="Total distance ÷ total time",
  topic="average speed for a round trip as total distance divided by total time (not the average of the speeds)",
  tags=["average speed", "rates", "distance rate time", "word problems", "harmonic mean", "trap problems"],
  lines=[("hook", "You drive to a town at thirty miles per hour, and come back at sixty. What's your average speed?"),
         ("hook_2", "Most people say forty five. It sounds right, but it's a trap."),
         ("q", "You drive to a town at thirty miles per hour and return at sixty. What is your average speed for the round trip?"),
         ("strat", "Our tool is total distance divided by total time. Average speed is never just the average of the speeds."),
         ("k1", "First, key idea one. Average speed means total distance divided by total time, for the whole trip."),
         ("k2", "Next, key idea two. The distance isn't given, so pick an easy one. Sixty miles works for both speeds."),
         ("k3", "Then, key idea three. You spend more time at the slow speed, so the average leans toward thirty."),
         ("s1", "Okay, step one. Going there, sixty miles at thirty miles per hour takes two hours."),
         ("s2", "Coming back, sixty miles at sixty miles per hour takes one hour."),
         ("s3", "Next, step two. The total distance is one hundred twenty miles. The total time is three hours."),
         ("s4", "Then, step three. One hundred twenty divided by three is forty miles per hour."),
         ("s5", "So the average speed is forty, not forty five."),
         ("why", "Why not forty five? You drive slowly for two hours but fast for only one. The slow part counts double."),
         ("m1", "A common mistake: averaging the two speeds. That only works when you spend equal time at each speed."),
         ("m2", "Another trap: thinking the answer depends on the distance. Try any distance. You'll still get forty."),
         ("try", "Now, your turn. A car climbs a mountain road at forty miles per hour and comes back down at sixty. Average speed?"),
         ("pause", PAUSE),
         ("ans1", "Okay, pick one hundred twenty miles. Up takes three hours, down takes two. That's two hundred forty miles in five hours."),
         ("ans2", "So, two hundred forty divided by five is forty eight miles per hour."),
         ("recap", "Let's recap. Pick an easy distance, find the total time, and divide total distance by total time."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", diagram=sheet("SPRINT · PROBLEM 12", P12, HOOK12),
               items=[it("hook", "30 mph there · 60 mph back: average speed?", "bullet"), it("hook_2", "Most people say 45…", "note"), it("strat", "Tool: total distance ÷ total time", "good")]),
          dict(from_="k1", section="KEY IDEA", head="Average speed = total distance ÷ total time", diagram=sheet("SPRINT · PROBLEM 12", P12, [mline(280, "average speed =", 0, MUTED, 36),
               mline(350, "total distance ÷ total time", 0, ACC, 40), mline(460, "pick a distance: 60 miles", 1, INK, 38), mline(570, "more time at 30 → leans to 30", 2, GOOD, 36)]),
               items=[it("k1", "Total distance ÷ total time", "bullet"), it("k2", "Pick an easy distance: 60 miles", "bullet"), it("k3", "More time at the slow speed", "bullet")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Pick 60 miles each way", diagram=sheet("SPRINT · PROBLEM 12", P12, [*road12(60, 30, 60, 0, 1, dshow=0),
               mline(660, "120 miles ÷ 3 h = 40 mph", 3, GOOD, 40)]),
               items=[it("s1", "There: 60 ÷ 30 = 2 h"), it("s2", "Back: 60 ÷ 60 = 1 h"), it("s3", "Total: 120 miles in 3 h"), it("s4", "120 ÷ 3 = 40 mph"), it("s5", "40, not 45", "good"),
                      it("why", "2 slow hours, only 1 fast hour → slow counts double", "note")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ (30 + 60) ÷ 2 = 45 → only for equal times", "warn"), it("m2", "✗ \"It depends on the distance\" → any distance gives 40", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=sheet("YOUR TURN", T12, [*road12(120, 40, 60, 1, 1, "bottom", "top", 250, 1),
               mline(660, "240 miles ÷ 5 h = 48 mph", 2, GOOD, 40)]),
               items=[it("try", "40 mph up · 60 mph down: average speed?", "bullet"), it("ans1", "Pick 120 miles: 3 h + 2 h = 5 h for 240 miles"), it("ans2", "240 ÷ 5 = 48 mph", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Pick a distance · total time · total distance ÷ total time", "good")])])

video(id="mcs-12", slug="the-average-speed-trap", short=True, pair="mcx-12", title="The Average Speed Trap", tool="Total distance ÷ total time",
  topic="the average speed of a round trip at 30 mph there and 60 mph back",
  blurb="Pick 60 miles each way: 2 hours there, 1 hour back.\n120 miles ÷ 3 hours = 40 mph, not 45.\n\n",
  tags=["average speed", "rates", "distance rate time"],
  lines=[("hook", "You drive there at thirty miles per hour, and back at sixty. What's your average speed? Hint: it's not forty five."),
         ("plan", "Plan: total distance divided by total time."),
         ("s1", "Pick sixty miles each way."),
         ("s2", "Find the time for each leg, then divide the total distance by the total time."),
         ("pause", "Pause now! What's the average speed?"),
         ("answer", "It's forty miles per hour! Two hours there, one hour back, so one hundred twenty miles in three hours."),
         ("cta", CTA_S)],
  scenes=[dict(from_="hook", section="CAN YOU SOLVE IT?", diagram=sheetS("SPRINT · PROBLEM 12", P12, HOOK12),
               items=[it("hook", "30 mph there · 60 mph back: average?", "bullet"), it("plan", "Total distance ÷ total time", "good")]),
          dict(from_="s1", section="TOTAL ÷ TOTAL", pause=True, diagram=sheetS("SPRINT · PROBLEM 12", P12, [*road12(60, 30, 60, 3, 3, dshow=0),
               mline(650, "120 miles ÷ 3 h", 3, INK, 40), mline(730, "= 40 mph", 3, GOOD, 46)]),
               items=[it("s1", "Pick 60 miles each way"), it("s2", "Time each leg · total ÷ total"), it("pause", "Pause: average speed?", "bullet"), it("answer", "40 mph!", "answer")])])

# ---------- 13  the sliding ladder ----------
def leg(c, a): b = math.isqrt(c * c - a * a); assert b * b + a * a == c * c, (c, a); return b
check((leg(13, 5), leg(13, 12), leg(13, 5) - leg(13, 12)), (12, 5, 7)); check((leg(25, 7), leg(25, 15), leg(25, 7) - leg(25, 15)), (24, 20, 4))
check(5 ** 2 + 12 ** 2, 13 ** 2)
P13 = ["A 13-foot ladder leans on a wall, its foot 5 feet", "from the wall. The foot slides out to 12 feet.", "How many feet does the top slide down?"]
T13 = ["A 25-foot ladder's foot is 7 feet from the wall. It", "slides out to 15 feet. How far does the top drop?"]
def ladder13(L, a1, a2, sc, s1=None, h1=None, s2=None, h2=None, drop=None, q1=False, wall=700, floor=700):
    """Two ladder positions against a wall; s*/h* = show indices for each ladder and its height label ('x' hides)."""
    t1, t2 = floor - leg(L, a1) * sc, floor - leg(L, a2) * sc; f1, f2 = wall - a1 * sc, wall - a2 * sc
    out = [curve((wall, floor), (wall, min(t1, t2) - 40), color=INK, w=8), curve((60, floor), (wall + 60, floor), color=INK, w=6)]
    for k, (f, t, a, c, s, h) in enumerate(((f1, t1, a1, ACC, s1, h1), (f2, t2, a2, GOLD, s2, h2))):
        if s == "x": continue
        out += [curve((f, floor), (wall, t), color=c, w=10, show=s), lab(f + (wall - f) / 2, floor + 38, f"{a} ft", 24, c, show=s)]
        if k == 0: out.append(lab((f + wall) / 2 - 56, (floor + t) / 2, f"{L} ft", 26, c, show=s))
        if h != "x": out.append(lab(wall + 16, t, "? ft" if q1 else f"{leg(L, a)} ft", 26, c, "left", show=h))
    if drop is not None: out += [arrow((wall + 120, t1), (wall + 120, t2), BAD, show=drop), lab(wall + 160, (t1 + t2) / 2, f"{leg(L, a1) - leg(L, a2)}", 34, BAD, show=drop)]
    return out
HOOK13 = [*ladder13(13, 5, 12, 36, None, None, "x", "x", q1=True), lab(300, 300, "top drops ? ft", 40, BAD)]

video(id="mcx-13", slug="the-sliding-ladder", title="The Sliding Ladder: Pythagorean Triples", short_id="mcs-13", tool="Pythagorean triples",
  topic="the Pythagorean theorem and common triples (5-12-13, 7-24-25) applied to a ladder sliding down a wall",
  tags=["geometry", "Pythagorean theorem", "Pythagorean triples", "right triangles", "ladder problem", "word problems"],
  lines=[("hook", "A ladder leans against a wall. Its foot slips outward. How far does the top slide down?"),
         ("hook_2", "You might guess it's the same distance. But ladders don't work that way."),
         ("q", "A thirteen foot ladder leans on a wall, its foot five feet out. The foot slides to twelve feet. How far does the top drop?"),
         ("strat", "Our tool is Pythagorean triples. Whole number right triangles we already know save us from square roots."),
         ("k1", "First, key idea one. The wall, the ground, and the ladder make a right triangle. The ladder is the hypotenuse."),
         ("k2", "Next, key idea two. The ladder's length never changes as it slides. Only the two legs change."),
         ("k3", "Then, key idea three. Know your triples. Three, four, five. Five, twelve, thirteen. Seven, twenty four, twenty five."),
         ("s1", "Okay, step one. Before the slide, one leg is five and the hypotenuse is thirteen."),
         ("s2", "That's the five, twelve, thirteen triple. So the top starts twelve feet up."),
         ("s3", "Next, step two. After the slide, the foot is twelve feet out. Same triple, legs swapped."),
         ("s4", "So the top is now only five feet up."),
         ("s5", "Then, step three. Twelve minus five is seven. The top slides down seven feet."),
         ("why", "Check it. Five squared plus twelve squared is twenty five plus one hundred forty four, which is one hundred sixty nine, thirteen squared."),
         ("m1", "A common mistake: subtracting lengths directly, like thirteen minus five. Use the Pythagorean theorem for each position."),
         ("m2", "Another trap: changing the ladder's length. It stays thirteen feet in both triangles."),
         ("try", "Now, your turn. A twenty five foot ladder's foot is seven feet out. It slides to fifteen feet. How far does the top drop?"),
         ("pause", PAUSE),
         ("ans1", "Okay, the seven, twenty four, twenty five triangle puts the top at twenty four feet. The fifteen, twenty, twenty five triangle puts it at twenty."),
         ("ans2", "So, the top drops four feet. Here the foot moved eight, so the two distances don't match."),
         ("recap", "Let's recap. Draw the right triangle, keep the ladder as the hypotenuse, and use known triples before and after."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", diagram=sheet("SPRINT · PROBLEM 13", P13, HOOK13),
               items=[it("hook", "The foot slips out: how far does the top drop?", "bullet"), it("q", "13 ft ladder · foot 5 ft → 12 ft", "note"), it("strat", "Tool: Pythagorean triples", "good")]),
          dict(from_="k1", section="KEY IDEA", head="A right triangle with a fixed hypotenuse", diagram=sheet("SPRINT · PROBLEM 13", P13, [*ladder13(13, 5, 12, 36, 0, "x", "x", "x"),
               mline(300, "a² + b² = c²", 0, INK, 40, 60), mline(380, "c = ladder, fixed", 1, ACC, 32, 60), mline(470, "3-4-5", 2, GOOD, 34, 60), mline(530, "5-12-13", 2, GOOD, 34, 60),
               mline(590, "7-24-25", 2, GOOD, 34, 60)]),
               items=[it("k1", "Wall + ground + ladder = right triangle", "bullet"), it("k2", "The ladder (hypotenuse) never changes", "bullet"), it("k3", "Triples: 3-4-5 · 5-12-13 · 7-24-25", "bullet")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Before and after", diagram=sheet("SPRINT · PROBLEM 13", P13, [*ladder13(13, 5, 12, 36, 0, 1, 2, 3, 4),
               mline(300, "5-12-13", 1, ACC, 36, 60), mline(370, "12-5-13", 3, GOLD, 36, 60), mline(460, "12 − 5 = 7 ft", 4, GOOD, 38, 60)]),
               items=[it("s1", "Before: leg 5, hypotenuse 13"), it("s2", "5-12-13 → top at 12 ft"), it("s3", "After: foot at 12 ft · same triple"), it("s4", "Top at 5 ft"),
                      it("s5", "12 − 5 = 7 ft", "good"), it("why", "Check: 25 + 144 = 169 = 13² ✓", "note")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ 13 − 5 → use a² + b² = c² for each position", "warn"), it("m2", "✗ Change the ladder's length → it stays 13 ft", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=sheet("YOUR TURN", T13, [*ladder13(25, 7, 15, 19, None, 1, None, 1, 2),
               mline(300, "7-24-25 → 24 ft", 1, ACC, 32, 60), mline(370, "15-20-25 → 20 ft", 1, GOLD, 32, 60), mline(460, "drop: 4 ft", 2, GOOD, 38, 60)]),
               items=[it("try", "25 ft ladder · foot 7 ft → 15 ft: drop?", "bullet"), it("ans1", "7-24-25 → 24 ft · 15-20-25 → 20 ft"), it("ans2", "4 ft", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Right triangle · ladder = hypotenuse · triples before and after", "good")])])

video(id="mcs-13", slug="the-sliding-ladder", short=True, pair="mcx-13", title="The Sliding Ladder", tool="Pythagorean triples",
  topic="how far the top of a 13-foot ladder drops when its foot slides from 5 to 12 feet out",
  blurb="5-12-13: with the foot 5 ft out, the top is 12 ft up.\nWith the foot 12 ft out, the top is 5 ft up. It dropped 12 − 5 = 7 ft.\n\n",
  tags=["Pythagorean theorem", "Pythagorean triples", "geometry"],
  lines=[("hook", "A thirteen foot ladder's foot is five feet from the wall. It slides out to twelve feet. How far does the top drop?"),
         ("plan", "Plan: use Pythagorean triples."),
         ("s1", "First, five, twelve, thirteen means the top starts twelve feet up."),
         ("s2", "After the slide, the foot is twelve feet out."),
         ("s3", "So find the new height of the top."),
         ("pause", "Pause now! How far did the top drop?"),
         ("answer", "It's seven feet! Same triple, legs swapped, so the top is now five feet up."),
         ("cta", CTA_S2)],
  scenes=[dict(from_="hook", section="CAN YOU SOLVE IT?", diagram=sheetS("SPRINT · PROBLEM 13", P13, HOOK13),
               items=[it("hook", "13 ft ladder · foot 5 ft → 12 ft: drop?", "bullet"), it("plan", "Pythagorean triples", "good")]),
          dict(from_="s1", section="PYTHAGOREAN TRIPLES", pause=True, diagram=sheetS("SPRINT · PROBLEM 13", P13, [*ladder13(13, 5, 12, 36, None, 0, 1, 4, 4),
               mline(300, "5-12-13", 0, ACC, 36, 60), mline(370, "new height = ?", 2, BAD, 34, 60), mline(440, "12-5-13", 4, GOLD, 36, 60)]),
               items=[it("s1", "5-12-13 → top at 12 ft"), it("s2", "Foot slides to 12 ft"), it("s3", "Find the new height"), it("pause", "Pause: how far did it drop?", "bullet"),
                      it("answer", "7 ft!", "answer")])])

# ---------- 14  four quarter circles ----------
check((10 * 10, Fr(4, 4) * 5 * 5, 8 * 8, 4 * 4), (100, 25, 64, 16)); check(round(100 - 25 * math.pi, 1), 21.5); check(round(25 * math.pi, 1), 78.5)
P14 = ["A square has side 10. A quarter circle of radius 5", "is cut from each corner. What area is left?", "Express your answer in terms of π."]
T14 = ["A circle is inscribed in a square with side 8. What is", "the area inside the square but outside the circle?"]
def sector(cx, cy, r, a0, a1, color, show=None, n=24):
    return poly([(cx, cy)] + [(cx + r * math.cos(math.radians(a0 + (a1 - a0) * k / n)), cy + r * math.sin(math.radians(a0 + (a1 - a0) * k / n))) for k in range(n + 1)], color, show=show)
LEFT14 = "#fde9a8"
def square14(sq=None, quarters=None, whole=None, x0=70, y0=250, s=260, labels=True):
    """Square with a quarter circle at each corner; whole = show index that assembles the four quarters into one circle on the right."""
    x1, y1, r = x0 + s, y0 + s, s / 2; q = "rgba(74,127,224,.75)"
    out = [rect(x0, y0, s, s, None, LEFT14, stroke=INK, r=0, show=sq)]
    if quarters != "x":
        out += [sector(x0, y0, r, 0, 90, q, quarters), sector(x1, y0, r, 90, 180, q, quarters), sector(x1, y1, r, 180, 270, q, quarters), sector(x0, y1, r, 270, 360, q, quarters)]
    if labels: out += [lab(x0 + s / 2, y1 + 34, "10", 28, INK, show=sq), lab(x0 + r / 2, y0 + r / 2 - 6, "r = 5", 22, "#ffffff", show=quarters)]
    if whole is not None:
        cx, cy = 700, y0 + s / 2
        out += [sector(cx, cy, r, 0, 90, q, whole), sector(cx, cy, r, 90, 180, q, whole), sector(cx, cy, r, 180, 270, q, whole), sector(cx, cy, r, 270, 360, q, whole),
                lab(cx, cy, "r = 5", 28, "#ffffff", show=whole), lab(cx, y1 + 34, "4 quarters = 1 circle", 26, MUTED, show=whole)]
    return out
def inscribed14(sq=None, circ_show=None, x0=70, y0=230, s=300):
    return [rect(x0, y0, s, s, None, LEFT14, stroke=INK, r=0, show=sq), circ(x0 + s / 2, y0 + s / 2, s / 2, "rgba(74,127,224,.75)", show=circ_show),
            lab(x0 + s / 2, y0 + s + 34, "8", 28, INK, show=sq)]

video(id="mcx-14", slug="four-quarter-circles-in-a-square", title="Four Quarter Circles: Area in Terms of π", short_id="mcs-14", tool="Whole minus parts",
  topic="shaded-area problems: area of the whole square minus four quarter circles (one full circle), answered in terms of pi",
  tags=["geometry", "area", "circles", "shaded area", "pi", "quarter circle"],
  lines=[("hook", "A square has a quarter circle cut from each corner. How much area is left in the middle?"),
         ("hook_2", "You don't need any fancy curve formulas. Just a whole, and some parts."),
         ("q", "A square with side ten has a quarter circle of radius five at each corner. What area is left? Answer in terms of pi."),
         ("strat", "Our tool is whole minus parts. Find the area of the whole shape, then subtract the pieces you remove."),
         ("k1", "First, key idea one. The area of a circle is pi times the radius squared."),
         ("k2", "Next, key idea two. A quarter circle is one fourth of that. And four quarters make one whole circle."),
         ("k3", "Then, key idea three. In terms of pi means leave pi as a symbol. Don't use three point one four."),
         ("s1", "Okay, step one. The whole square has area ten times ten, which is one hundred."),
         ("s2", "Next, step two. Slide the four corner pieces together. They form one full circle of radius five."),
         ("s3", "That circle's area is pi times five squared, which is twenty five pi."),
         ("s4", "Then, step three. Subtract. The area left is one hundred minus twenty five pi."),
         ("why", "Check the size. Twenty five pi is about seventy eight and a half, so about twenty one and a half square units remain."),
         ("m1", "A common mistake: using a radius of ten. Each quarter circle has radius five, half the side."),
         ("m2", "Another trap: subtracting four whole circles. Each corner piece is only a quarter."),
         ("try", "Now, your turn. A circle fits exactly inside a square with side eight. What area is inside the square but outside the circle?"),
         ("pause", PAUSE),
         ("ans1", "Okay, the square's area is sixty four. The circle's radius is four, so its area is sixteen pi."),
         ("ans2", "So, the corner area is sixty four minus sixteen pi."),
         ("recap", "Let's recap. Find the whole, find the parts, and subtract. Leave pi as pi."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", diagram=sheet("SPRINT · PROBLEM 14", P14, [*square14(), lab(700, 380, "area = ?", 56, BAD)]),
               items=[it("hook", "Quarter circles cut from each corner: area left?", "bullet"), it("q", "Side 10 · radius 5 · in terms of π", "note"), it("strat", "Tool: whole minus parts", "good")]),
          dict(from_="k1", section="KEY IDEA", head="Circle area: πr²", diagram=sheet("SPRINT · PROBLEM 14", P14, [*square14(whole=1), mline(640, "A = πr²", 0, ACC, 40, 70),
               mline(700, "leave π as π", 2, GOOD, 34, 70)]),
               items=[it("k1", "Circle: A = πr²", "bullet"), it("k2", "Quarter = ¼ · four quarters = one circle", "bullet"), it("k3", "\"In terms of π\": keep π, don't use 3.14", "bullet")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Whole minus parts", diagram=sheet("SPRINT · PROBLEM 14", P14, [*square14(whole=1), mline(620, "square: 10 × 10 = 100", 0, INK, 34, 70),
               mline(680, "circle: π × 5² = 25π", 2, ACC, 34, 70), mline(745, "left: 100 − 25π", 3, GOOD, 40, 70)], h=800),
               items=[it("s1", "Square: 10 × 10 = 100"), it("s2", "4 quarters → 1 circle, r = 5"), it("s3", "π × 5² = 25π"), it("s4", "100 − 25π", "good"),
                      it("why", "25π ≈ 78.5 → about 21.5 left", "note")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Radius 10 → radius is half the side: 5", "warn"), it("m2", "✗ Subtract 4 whole circles → each is a quarter", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=sheet("YOUR TURN", T14, [*inscribed14(), mline(330, "square: 64", 1, INK, 34, 440),
               mline(400, "circle: π × 4² = 16π", 1, ACC, 34, 440), mline(500, "64 − 16π", 2, GOOD, 44, 440)]),
               items=[it("try", "Circle inside a square of side 8: area outside?", "bullet"), it("ans1", "Square 64 · circle r = 4 → 16π"), it("ans2", "64 − 16π", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Whole − parts · four quarters = one circle · keep π", "good")])])

video(id="mcs-14", slug="four-quarter-circles-in-a-square", short=True, pair="mcx-14", title="Four Quarter Circles in a Square", tool="Whole minus parts",
  topic="the area left in a square of side 10 after a quarter circle of radius 5 is cut from each corner",
  blurb="Square: 10 × 10 = 100. The four quarter circles make one circle of radius 5: π × 5² = 25π.\nArea left: 100 − 25π.\n\n",
  tags=["geometry", "area", "circles", "pi"],
  lines=[("hook", "A square with side ten has a quarter circle of radius five at each corner. What area is left?"),
         ("plan", "Plan: whole minus parts."),
         ("s1", "The square's area is one hundred."),
         ("s2", "The four quarter circles fit together into one circle of radius five."),
         ("pause", "Pause now! What area is left?"),
         ("answer", "It's one hundred minus twenty five pi! The circle's area is pi times five squared."),
         ("cta", CTA_S3)],
  scenes=[dict(from_="hook", section="CAN YOU SOLVE IT?", diagram=sheetS("SPRINT · PROBLEM 14", P14, [*square14(), lab(700, 380, "area = ?", 56, BAD)]),
               items=[it("hook", "Side 10 · quarter circles r = 5: area left?", "bullet"), it("plan", "Whole minus parts", "good")]),
          dict(from_="s1", section="WHOLE MINUS PARTS", pause=True, diagram=sheetS("SPRINT · PROBLEM 14", P14, [*square14(whole=1), mline(620, "square: 100", 0, INK, 36, 70),
               mline(690, "circle: π × 5² = 25π", 3, ACC, 36, 70), mline(760, "left: 100 − 25π", 3, GOOD, 40, 70)], h=800),
               items=[it("s1", "Square: 100"), it("s2", "4 quarters = 1 circle, r = 5"), it("pause", "Pause: area left?", "bullet"), it("answer", "100 − 25π!", "answer")])])

# ---------- 15  polygon detective ----------
def ngon_from_interior(a): assert 360 % (180 - a) == 0; return 360 // (180 - a)
check((ngon_from_interior(150), ngon_from_interior(144)), (12, 10)); check((12 * 9 // 2, 10 * 7 // 2, 4 * 1 // 2), (54, 35, 2))
check(sum(1 for i in range(12) for j in range(i + 1, 12) if (j - i) % 12 not in (1, 11)), 54)
P15 = ["Each interior angle of a regular polygon is 150°.", "How many diagonals does the polygon have?"]
T15 = ["Each interior angle of a regular polygon is 144°.", "How many diagonals does it have?"]
def poly15(n=12, cx=250, cy=460, R=200, show=None, ext=None, diag=None):
    V = [(cx + R * math.cos(math.radians(-90 + 360 * k / n)), cy + R * math.sin(math.radians(-90 + 360 * k / n))) for k in range(n)]
    out = [poly(V, SOFT, show=show), curve(*V, V[0], color=ACC, w=5, show=show)]
    if diag is not None: out += [curve(V[0], V[k], color=GOOD, w=3, show=diag) for k in range(2, n - 1)]
    if ext is not None:
        (x0, y0), (x1, y1) = V[0], V[1]; ex = (x1 + (x1 - x0) * 0.9, y1 + (y1 - y0) * 0.9)
        out += [curve((x1, y1), ex, color=BAD, w=4, dash=[10, 8], show=ext), lab(x1 + 46, y1 - 2, f"{360 // n}°", 26, BAD, show=ext),
                lab(x1 - 34, y1 + 40, f"{180 - 360 // n}°", 24, ACC, show=show)]
    return out
HOOK15 = [*poly15(12, 250, 460, 200, None), lab(680, 380, "sides?", 46, MUTED), lab(680, 500, "diagonals?", 46, BAD)]

video(id="mcx-15", slug="polygon-detective-angles-to-diagonals", title="Polygon Detective: Angles to Diagonals", short_id="mcs-15", tool="Exterior angles",
  topic="finding the number of sides of a regular polygon from its exterior angle (360 ÷ exterior angle), then counting diagonals n(n − 3)/2",
  tags=["geometry", "polygons", "interior angles", "exterior angles", "diagonals", "regular polygon"],
  lines=[("hook", "A regular polygon has interior angles of one hundred fifty degrees. How many diagonals does it have?"),
         ("hook_2", "That's two problems in one. First find the number of sides, then count the diagonals."),
         ("q", "Each interior angle of a regular polygon is one hundred fifty degrees. How many diagonals does the polygon have?"),
         ("strat", "Our tool is exterior angles. They always add to three sixty, which makes counting the sides easy."),
         ("k1", "First, key idea one. At each corner, the interior and exterior angles make a straight line, one hundred eighty degrees."),
         ("k2", "Next, key idea two. Walk around any polygon and you turn a full circle. The exterior angles add to three hundred sixty."),
         ("k3", "Then, key idea three. From each corner, you can draw a diagonal to every corner except itself and its two neighbors."),
         ("s1", "Okay, step one. Each exterior angle is one hundred eighty minus one hundred fifty, which is thirty degrees."),
         ("s2", "Next, step two. Three hundred sixty divided by thirty is twelve. So the polygon has twelve sides."),
         ("s3", "Then, step three. From each of the twelve corners, you can draw nine diagonals."),
         ("s4", "That counts each diagonal twice, once from each end. So divide by two."),
         ("s5", "So, twelve times nine, divided by two, is fifty four diagonals."),
         ("why", "Check with a square. Four times one, divided by two, is two diagonals. That's right."),
         ("m1", "A common mistake: dividing three sixty by the interior angle. Use the exterior angle, thirty degrees."),
         ("m2", "Another trap: forgetting to divide by two. Each diagonal has two ends, so it gets counted twice."),
         ("try", "Now, your turn. Each interior angle of a regular polygon is one hundred forty four degrees. How many diagonals?"),
         ("pause", PAUSE),
         ("ans1", "Okay, the exterior angle is thirty six. Three hundred sixty divided by thirty six is ten sides."),
         ("ans2", "So, ten times seven, divided by two, is thirty five diagonals."),
         ("recap", "Let's recap. Exterior angle first, then sides from three sixty, then diagonals from n times n minus three over two."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", diagram=sheet("SPRINT · PROBLEM 15", P15, HOOK15),
               items=[it("hook", "Interior angles of 150° → how many diagonals?", "bullet"), it("hook_2", "Two problems in one: sides, then diagonals", "note"),
                      it("strat", "Tool: exterior angles", "good")]),
          dict(from_="k1", section="KEY IDEA", head="Exterior angles add to 360°", diagram=sheet("SPRINT · PROBLEM 15", P15, [*poly15(12, 250, 460, 200, None, 0, 2),
               mline(330, "interior + exterior = 180°", 0, INK, 30, 500), mline(420, "exteriors add to 360°", 1, ACC, 32, 500), mline(510, "diagonals from a corner:", 2, MUTED, 28, 500),
               mline(560, "n − 3", 2, GOOD, 34, 500)]),
               items=[it("k1", "Interior + exterior = 180°", "bullet"), it("k2", "Exterior angles add to 360°", "bullet"), it("k3", "From each corner: n − 3 diagonals", "bullet")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Sides, then diagonals", diagram=sheet("SPRINT · PROBLEM 15", P15, [*poly15(12, 250, 460, 200, None, 0, 2),
               mline(300, "180 − 150 = 30°", 0, INK, 32, 500), mline(370, "360 ÷ 30 = 12 sides", 1, ACC, 32, 500), mline(450, "9 from each corner", 2, MUTED, 30, 500),
               mline(520, "counted twice → ÷ 2", 3, MUTED, 30, 500), mline(610, "12 × 9 ÷ 2 = 54", 4, GOOD, 38, 500)]),
               items=[it("s1", "Exterior: 180 − 150 = 30°"), it("s2", "360 ÷ 30 = 12 sides"), it("s3", "12 − 3 = 9 diagonals from each corner"), it("s4", "Each counted twice → ÷ 2"),
                      it("s5", "12 × 9 ÷ 2 = 54", "good"), it("why", "Check a square: 4 × 1 ÷ 2 = 2 ✓", "note")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ 360 ÷ 150 → use the exterior angle: 30°", "warn"), it("m2", "✗ Forget ÷ 2 → each diagonal has two ends", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=sheet("YOUR TURN", T15, [*poly15(10, 250, 460, 200, 1, 1, 1),
               mline(330, "exterior 36° → 10 sides", 1, ACC, 30, 500), mline(430, "10 × 7 ÷ 2 = 35", 2, GOOD, 38, 500)]),
               items=[it("try", "Interior angles of 144° → diagonals?", "bullet"), it("ans1", "Exterior 36° → 360 ÷ 36 = 10 sides"), it("ans2", "10 × 7 ÷ 2 = 35", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Exterior angle → sides = 360 ÷ exterior → diagonals = n(n − 3) ÷ 2", "good")])])

video(id="mcs-15", slug="polygon-detective-angles-to-diagonals", short=True, pair="mcx-15", title="Polygon Detective", tool="Exterior angles",
  topic="the number of diagonals of a regular polygon whose interior angles are 150°",
  blurb="Exterior angle: 180° − 150° = 30°. Sides: 360 ÷ 30 = 12.\nDiagonals: 12 × 9 ÷ 2 = 54.\n\n",
  tags=["geometry", "polygons", "exterior angles", "diagonals"],
  lines=[("hook", "Each interior angle of a regular polygon is one hundred fifty degrees. How many diagonals does it have?"),
         ("plan", "Plan: use exterior angles."),
         ("s1", "Each exterior angle is one hundred eighty minus one hundred fifty, or thirty degrees."),
         ("s2", "Next, the exterior angles add to three sixty. That gives the number of sides."),
         ("s3", "Then count the diagonals from each corner, and don't count any twice."),
         ("pause", "Pause now! How many diagonals?"),
         ("answer", "It's fifty four! Twelve sides, nine diagonals from each corner, divided by two."),
         ("cta", CTA_S)],
  scenes=[dict(from_="hook", section="CAN YOU SOLVE IT?", diagram=sheetS("SPRINT · PROBLEM 15", P15, HOOK15),
               items=[it("hook", "Interior angles 150° → diagonals?", "bullet"), it("plan", "Exterior angles", "good")]),
          dict(from_="s1", section="EXTERIOR ANGLES", pause=True, diagram=sheetS("SPRINT · PROBLEM 15", P15, [*poly15(12, 250, 460, 200, None, 0, 4),
               mline(300, "180 − 150 = 30°", 0, INK, 32, 500), mline(370, "sides = 360 ÷ 30", 1, ACC, 32, 500), mline(450, "diagonals = ?", 2, BAD, 32, 500),
               mline(540, "12 × 9 ÷ 2 = 54", 4, GOOD, 38, 500)]),
               items=[it("s1", "Exterior: 30°"), it("s2", "Exteriors add to 360° → sides"), it("s3", "Diagonals per corner · no double count"), it("pause", "Pause: how many diagonals?", "bullet"),
                      it("answer", "54!", "answer")])])

# =====================================================================
# Set 2 · Batch 4 · Number theory (16-20)
# =====================================================================
SUP = str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹")

# ---------- 16  zeros at the end of 2027! ----------
def zeros(n):
    f = math.factorial(n); s = str(f); return len(s) - len(s.rstrip("0"))
def fives(n, p=5):
    t, q = 0, p
    while q <= n: t += n // q; q *= p
    return t
check((zeros(2027), zeros(125)), (505, 31)); check((fives(2027), fives(125)), (505, 31))
check([2027 // p for p in (5, 25, 125, 625)], [405, 81, 16, 3]); check([125 // p for p in (5, 25, 125)], [25, 5, 1]); check(5 ** 5 > 2027, True)
P16 = ["How many zeros are at the end of 2027!", "(2027 factorial = 2027 × 2026 × … × 2 × 1)?"]
T16 = ["How many zeros are at the end of 125!", "(125 factorial)?"]
def fives16(N, pows, rows, vals, y0=260, dy=80):
    out = []
    for i, p in enumerate(pows):
        y = y0 + i * dy
        out += [mline(y, f"{N} ÷ {p}", rows[i], INK, 36, 80), lab(560, y, f"→ {N // p}", 36, ACC, "left", show=vals[i])]
    return out
HOOK16 = [lab(450, 300, "2027! = 2027 × 2026 × … × 2 × 1", 34, INK), lab(450, 430, "…000000", 70, MUTED), lab(450, 560, "how many zeros?", 56, BAD)]

video(id="mcx-16", slug="zeros-at-the-end-of-2027-factorial", title="Zeros at the End of 2027!: Count the Fives", short_id="mcs-16", tool="Count the fives",
  topic="counting trailing zeros of a factorial by counting factors of 5 (divide by 5, 25, 125, … and add)",
  tags=["number theory", "factorial", "trailing zeros", "prime factors", "Legendre's formula", "counting"],
  lines=[("hook", "Here's a monster. Two thousand twenty seven factorial ends in a long string of zeros. How many zeros are there?"),
         ("hook_2", "You'll never multiply it out. But you can count the zeros in under a minute."),
         ("q", "How many zeros end two thousand twenty seven factorial, the product of all whole numbers from one to two thousand twenty seven?"),
         ("strat", "Our tool is count the fives. Every zero at the end comes from a ten, and every ten needs a five."),
         ("k1", "First, key idea one. Each trailing zero comes from a factor of ten, which is two times five."),
         ("k2", "Next, key idea two. Factors of two are everywhere, but fives are rarer. So the fives decide."),
         ("k3", "Then, key idea three. Some numbers hold more than one five. Twenty five holds two, and one hundred twenty five holds three."),
         ("s1", "Okay, step one. Every multiple of five gives one five. Two thousand twenty seven divided by five is four hundred five, rounding down."),
         ("s2", "Multiples of twenty five give a second five. Dividing by twenty five gives eighty one."),
         ("s3", "Next, step two. Multiples of one hundred twenty five give a third five. That's sixteen more."),
         ("s4", "Then multiples of six hundred and twenty five give a fourth five. That's three more."),
         ("s5", "Then, step three. Add them up. Four hundred five plus eighty one plus sixteen plus three is five hundred five."),
         ("why", "Why stop there? The next power, three thousand one hundred twenty five, is bigger than two thousand twenty seven."),
         ("m1", "A common mistake: dividing by five only once. That misses the extra fives in numbers like twenty five and fifty."),
         ("m2", "Another trap: counting the twos. There are far more twos than fives, so the fives run out first."),
         ("try", "Now, your turn. How many zeros are at the end of one hundred twenty five factorial?"),
         ("pause", PAUSE),
         ("ans1", "Okay, divide by five, twenty five, and one hundred twenty five. That gives twenty five, five, and one."),
         ("ans2", "So, one hundred twenty five factorial ends in thirty one zeros."),
         ("recap", "Let's recap. Zeros come from fives. Divide by five, twenty five, one hundred twenty five, and so on, then add."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", diagram=sheet("SPRINT · PROBLEM 16", P16, HOOK16),
               items=[it("hook", "2027! ends in a string of zeros: how many?", "bullet"), it("q", "2027! = 2027 × 2026 × … × 1", "note"), it("strat", "Tool: count the fives", "good")]),
          dict(from_="k1", section="KEY IDEA", head="Zeros come from fives", diagram=sheet("SPRINT · PROBLEM 16", P16, [mline(270, "10 = 2 × 5", 0, INK, 44),
               mline(360, "2s: plenty · 5s: fewer", 1, ACC, 36), mline(460, "25 = 5 × 5 → two 5s", 2, GOOD, 36), mline(530, "125 = 5 × 5 × 5 → three 5s", 2, GOOD, 36)]),
               items=[it("k1", "Each zero = a 10 = 2 × 5", "bullet"), it("k2", "2s are everywhere · 5s decide", "bullet"), it("k3", "25 holds two 5s · 125 holds three", "bullet")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Divide by 5, 25, 125, 625", diagram=sheet("SPRINT · PROBLEM 16", P16, [*fives16(2027, (5, 25, 125, 625), (0, 1, 2, 3), (0, 1, 2, 3)),
               mline(610, "405 + 81 + 16 + 3 = 505", 4, GOOD, 40)]),
               items=[it("s1", "2027 ÷ 5 → 405 (round down)"), it("s2", "÷ 25 → 81"), it("s3", "÷ 125 → 16"), it("s4", "÷ 625 → 3"), it("s5", "405 + 81 + 16 + 3 = 505", "good"),
                      it("why", "Next power 3125 > 2027 → stop", "note")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Divide by 5 once → misses the extra 5s in 25, 50, …", "warn"), it("m2", "✗ Count the 2s → there are far more 2s than 5s", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=sheet("YOUR TURN", T16, [*fives16(125, (5, 25, 125), (1, 1, 1), (1, 1, 1)), mline(520, "25 + 5 + 1 = 31", 2, GOOD, 42)]),
               items=[it("try", "Zeros at the end of 125!?", "bullet"), it("ans1", "÷ 5, 25, 125 → 25, 5, 1"), it("ans2", "31 zeros", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Zeros = 5s · divide by 5, 25, 125, … · add", "good")])])

video(id="mcs-16", slug="zeros-at-the-end-of-2027-factorial", short=True, pair="mcx-16", title="Zeros at the End of 2027!", tool="Count the fives",
  topic="how many zeros are at the end of 2027 factorial",
  blurb="Each zero needs a 2 × 5, and 5s are scarcer. Count them: 2027 ÷ 5 = 405, ÷ 25 = 81, ÷ 125 = 16, ÷ 625 = 3.\n405 + 81 + 16 + 3 = 505 zeros.\n\n",
  tags=["factorial", "trailing zeros", "number theory"],
  lines=[("hook", "How many zeros are at the end of two thousand twenty seven factorial?"),
         ("plan", "Plan: count the fives."),
         ("s1", "Every zero needs a ten, and every ten needs a five."),
         ("s2", "Multiples of five give one five each. That's four hundred five."),
         ("s3", "But multiples of twenty five, one hundred twenty five, and six hundred twenty five give extra fives."),
         ("pause", "Pause now! How many zeros?"),
         ("answer", "It's five hundred five! Four hundred five, plus eighty one, plus sixteen, plus three."),
         ("cta", CTA_S)],
  scenes=[dict(from_="hook", section="CAN YOU SOLVE IT?", diagram=sheetS("SPRINT · PROBLEM 16", P16, HOOK16),
               items=[it("hook", "Zeros at the end of 2027!?", "bullet"), it("plan", "Count the fives", "good")]),
          dict(from_="s1", section="COUNT THE FIVES", pause=True, diagram=sheetS("SPRINT · PROBLEM 16", P16, [mline(220, "10 = 2 × 5", 0, MUTED, 36),
               *fives16(2027, (5, 25, 125, 625), (1, 2, 2, 2), (1, 4, 4, 4), 310), mline(650, "405 + 81 + 16 + 3 = 505", 4, GOOD, 40)]),
               items=[it("s1", "Each zero needs a 5"), it("s2", "2027 ÷ 5 → 405"), it("s3", "Extra 5s: ÷ 25, ÷ 125, ÷ 625"), it("pause", "Pause: how many zeros?", "bullet"), it("answer", "505!", "answer")])])

# ---------- 17  square divisors ----------
def divs(n): return [d for d in range(1, n + 1) if n % d == 0]
def is_sq(d): return math.isqrt(d) ** 2 == d
check((sum(1 for d in divs(3600) if is_sq(d)), sum(1 for d in divs(720) if is_sq(d)), len(divs(3600))), (12, 6, 45))
check((2 ** 4 * 3 ** 2 * 5 ** 2, 2 ** 4 * 3 ** 2 * 5), (3600, 720))
P17 = ["How many positive divisors of 3600", "are perfect squares?"]
T17 = ["How many positive divisors of 720", "are perfect squares?"]
def exps17(rows, show=None, ring=None, y0=360, dy=100):
    """rows = [(prime, max exponent)]; ring = show index (or per-row tuple) that rings the even exponents and strikes the odd ones."""
    out = []
    for r, (b, m) in enumerate(rows):
        y = y0 + r * dy; rg = ring[r] if isinstance(ring, tuple) else ring
        out.append(mline(y, f"{b}:", show, INK, 40, 90))
        for e in range(m + 1):
            x = 250 + e * 105
            out.append(circ(x, y, 36, "#ffffff", str(e), stroke=ACC, lw=4, size=32, show=show))
            if rg is None: continue
            if e % 2 == 0: out.append(circ(x, y, 46, None, stroke=GOOD, lw=6, show=rg))
            else: out += [circ(x, y, 36, "#e4e0ea", str(e), stroke=GREY, lw=4, size=32, show=rg)]
        if rg is not None: out.append(lab(820, y, f"{m // 2 + 1}", 40, GOOD, show=rg))
    return out
HOOK17 = [lab(450, 290, "3600 has 45 divisors", 40, MUTED), lab(450, 380, "1, 4, 9, 16, …?", 44, ACC), lab(450, 540, "how many squares?", 56, BAD)]

video(id="mcx-17", slug="square-divisors-halve-the-exponents", title="Square Divisors: Halve the Exponents", short_id="mcs-17", tool="Even exponents",
  topic="counting perfect-square divisors from the prime factorization (each exponent must be even, including zero)",
  tags=["number theory", "divisors", "perfect squares", "prime factorization", "exponents", "counting"],
  lines=[("hook", "The number three thousand six hundred has forty five divisors. How many of them are perfect squares?"),
         ("hook_2", "Listing all forty five would be slow. The prime factorization makes it quick."),
         ("q", "How many positive divisors of three thousand six hundred are perfect squares?"),
         ("strat", "Our tool is even exponents. A number is a perfect square exactly when every prime exponent is even."),
         ("k1", "First, key idea one. Factor it. Three thousand six hundred is two to the fourth, times three squared, times five squared."),
         ("k2", "Next, key idea two. Any divisor uses each prime with an exponent from zero up to the exponent in three thousand six hundred."),
         ("k3", "Then, key idea three. A perfect square has only even exponents. Like thirty six, which is two squared times three squared."),
         ("s1", "Okay, step one. For the prime two, the even choices are zero, two, and four. That's three choices."),
         ("s2", "For three, the even choices are zero and two. That's two choices."),
         ("s3", "And for five, also zero and two. Two more choices."),
         ("s4", "Next, step two. Multiply the choices. Three times two times two is twelve square divisors."),
         ("why", "Let's check a few. One, four, nine, sixteen, twenty five, thirty six, and so on, up to three thousand six hundred itself."),
         ("m1", "A common mistake: counting all forty five divisors. Only the ones with even exponents are squares."),
         ("m2", "Another trap: forgetting the exponent zero. Zero is even, and it means leaving that prime out entirely."),
         ("try", "Now, your turn. How many positive divisors of seven hundred twenty are perfect squares?"),
         ("pause", PAUSE),
         ("ans1", "Okay, seven hundred twenty is two to the fourth, times three squared, times five. Five has only the exponent zero."),
         ("ans2", "So, three times two times one is six square divisors."),
         ("recap", "Let's recap. Factor the number, count the even exponent choices for each prime, and multiply."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", diagram=sheet("SPRINT · PROBLEM 17", P17, HOOK17),
               items=[it("hook", "3600 has 45 divisors: how many are squares?", "bullet"), it("hook_2", "Factor it instead of listing", "note"), it("strat", "Tool: even exponents", "good")]),
          dict(from_="k1", section="KEY IDEA", head="Squares have even exponents", diagram=sheet("SPRINT · PROBLEM 17", P17, [mline(250, "3600 = 2⁴ × 3² × 5²", 0, INK, 44),
               *exps17([(2, 4), (3, 2), (5, 2)], 1, None), mline(690, "36 = 2² × 3² → square", 2, GOOD, 36)]),
               items=[it("k1", "3600 = 2⁴ × 3² × 5²", "bullet"), it("k2", "Divisor: each exponent from 0 up to the max", "bullet"), it("k3", "Square ⇔ every exponent even", "bullet")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Count the even choices", diagram=sheet("SPRINT · PROBLEM 17", P17, [mline(250, "3600 = 2⁴ × 3² × 5²", None, INK, 44),
               *exps17([(2, 4), (3, 2), (5, 2)], None, (0, 1, 2)), mline(690, "3 × 2 × 2 = 12", 3, GOOD, 44)]),
               items=[it("s1", "2: exponents 0, 2, 4 → 3 choices"), it("s2", "3: 0, 2 → 2 choices"), it("s3", "5: 0, 2 → 2 choices"), it("s4", "3 × 2 × 2 = 12", "good"),
                      it("why", "1, 4, 9, 16, 25, 36, … 3600 ✓", "note")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ All 45 divisors → only even exponents", "warn"), it("m2", "✗ Skip exponent 0 → 0 is even", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=sheet("YOUR TURN", T17, [mline(250, "720 = 2⁴ × 3² × 5", 1, INK, 44),
               *exps17([(2, 4), (3, 2), (5, 1)], 1, 1), mline(690, "3 × 2 × 1 = 6", 2, GOOD, 44)]),
               items=[it("try", "Square divisors of 720?", "bullet"), it("ans1", "720 = 2⁴ × 3² × 5 → 5 only gets 0"), it("ans2", "3 × 2 × 1 = 6", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Factor · count even exponent choices · multiply", "good")])])

video(id="mcs-17", slug="square-divisors-halve-the-exponents", short=True, pair="mcx-17", title="Square Divisors", tool="Even exponents",
  topic="how many divisors of 3600 are perfect squares",
  blurb="3600 = 2⁴ × 3² × 5². A square divisor needs even exponents (0 counts):\n2 → 0, 2, 4 (3 choices); 3 → 0, 2; 5 → 0, 2. 3 × 2 × 2 = 12.\n\n",
  tags=["divisors", "perfect squares", "prime factorization"],
  lines=[("hook", "How many positive divisors of three thousand six hundred are perfect squares?"),
         ("plan", "Plan: use even exponents."),
         ("s1", "First, three thousand six hundred is two to the fourth, times three squared, times five squared."),
         ("s2", "A square divisor needs every exponent even, and zero counts."),
         ("s3", "So count the even choices for each prime, then multiply."),
         ("pause", "Pause now! How many square divisors?"),
         ("answer", "It's twelve! Three choices for two, and two each for three and five."),
         ("cta", CTA_S2)],
  scenes=[dict(from_="hook", section="CAN YOU SOLVE IT?", diagram=sheetS("SPRINT · PROBLEM 17", P17, HOOK17),
               items=[it("hook", "Square divisors of 3600?", "bullet"), it("plan", "Even exponents", "good")]),
          dict(from_="s1", section="EVEN EXPONENTS", pause=True, diagram=sheetS("SPRINT · PROBLEM 17", P17, [mline(250, "3600 = 2⁴ × 3² × 5²", 0, INK, 44),
               *exps17([(2, 4), (3, 2), (5, 2)], 0, 4), mline(690, "3 × 2 × 2 = 12", 4, GOOD, 44)]),
               items=[it("s1", "3600 = 2⁴ × 3² × 5²"), it("s2", "Square: every exponent even (0 counts)"), it("s3", "Count the choices · multiply"), it("pause", "Pause: how many?", "bullet"),
                      it("answer", "12!", "answer")])])

# ---------- 18  remainder of 2^100 / 7 ----------
check((pow(2, 100, 7), pow(3, 100, 7), len(str(2 ** 100))), (2, 4, 31)); check([pow(2, k, 7) for k in range(1, 4)], [2, 4, 1]); check([pow(3, k, 7) for k in range(1, 7)], [3, 2, 6, 4, 5, 1])
check((divmod(100, 3), divmod(100, 6)), ((33, 1), (16, 4)))
P18 = ["What is the remainder when 2¹⁰⁰", "is divided by 7?"]
T18 = ["What is the remainder when 3¹⁰⁰", "is divided by 7?"]
def cyc18(base, vals, show=None, mark=None, mark_i=0, y=330, x0=160, gap=120):
    out = []
    for k, v in enumerate(vals):
        x = x0 + k * gap
        out += [lab(x, y - 70, f"{base}{str(k + 1).translate(SUP)}", 28, MUTED, show=show), circ(x, y, 40, "#ffffff", str(v), stroke=ACC, lw=4, size=36, show=show)]
        if mark is not None and k == mark_i: out.append(circ(x, y, 40, "#fff4cc", str(v), stroke=ACC, lw=4, size=36, show=mark))
    if mark is not None: out.append(circ(x0 + mark_i * gap, y, 50, None, stroke=GOOD, lw=7, show=mark))
    out.append(lab(x0 + len(vals) * gap - 30, y, "↺", 44, MUTED, show=show))
    return out
HOOK18 = [lab(450, 300, "2¹⁰⁰ = 1,267,650,600,…", 40, MUTED), lab(450, 380, "(31 digits)", 30, MUTED), lab(450, 540, "÷ 7 → remainder ?", 56, BAD)]

video(id="mcx-18", slug="remainder-of-2-to-the-100-divided-by-7", title="Remainder of 2¹⁰⁰ ÷ 7: Find the Cycle", short_id="mcs-18", tool="Find the cycle",
  topic="remainders of powers repeat in a cycle; using the exponent's remainder to find 2^100 mod 7",
  tags=["number theory", "remainders", "modular arithmetic", "exponents", "cycles", "powers"],
  lines=[("hook", "Take two to the hundredth power. It has thirty one digits. Divide it by seven. What's the remainder?"),
         ("hook_2", "Long division is out of the question. But remainders repeat, just like units digits."),
         ("q", "What is the remainder when two to the hundredth power is divided by seven?"),
         ("strat", "Our tool is find the cycle. Remainders of powers repeat, so only the exponent's place in the cycle matters."),
         ("k1", "First, key idea one. To get the next remainder, double the last one, then take the remainder again."),
         ("k2", "Next, key idea two. Two, four, eight. And eight divided by seven leaves one. So the remainders go two, four, one."),
         ("k3", "Then, key idea three. After one, the pattern starts over. The cycle has length three."),
         ("s1", "Okay, step one. Divide the exponent by the cycle length. One hundred divided by three is thirty three, remainder one."),
         ("s2", "So two to the hundredth lands on the first spot of the cycle."),
         ("s3", "Next, step two. The first spot is two. So the remainder is two."),
         ("why", "Why does this work? Two cubed is eight, which is one more than seven. So every three steps, we're back to one."),
         ("m1", "A common mistake: giving the exponent's remainder as the answer. A remainder of one points to the first spot, which is two."),
         ("m2", "Another trap: starting the cycle at two to the zero. Start counting at two to the first."),
         ("try", "Now, your turn. What is the remainder when three to the hundredth power is divided by seven?"),
         ("pause", PAUSE),
         ("ans1", "Okay, powers of three leave three, two, six, four, five, one. That cycle has length six."),
         ("ans2", "So, one hundred is six times sixteen, plus four. The fourth spot is four."),
         ("recap", "Let's recap. List remainders until they repeat, divide the exponent by the cycle length, and let the remainder pick the spot."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", diagram=sheet("SPRINT · PROBLEM 18", P18, HOOK18),
               items=[it("hook", "2¹⁰⁰ has 31 digits: remainder ÷ 7?", "bullet"), it("hook_2", "Remainders repeat", "note"), it("strat", "Tool: find the cycle", "good")]),
          dict(from_="k1", section="KEY IDEA", head="Remainders cycle", diagram=sheet("SPRINT · PROBLEM 18", P18, [mline(250, "double, then take the remainder", 0, MUTED, 32),
               *cyc18(2, [2, 4, 1], 1, None, 0, 400), mline(560, "8 = 7 + 1 → back to 1", 1, ACC, 36), mline(640, "cycle length 3", 2, GOOD, 40)]),
               items=[it("k1", "Next remainder: double, then reduce", "bullet"), it("k2", "2, 4, 8 → 1: remainders 2, 4, 1", "bullet"), it("k3", "Cycle length 3", "bullet")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Use the exponent's remainder", diagram=sheet("SPRINT · PROBLEM 18", P18, [*cyc18(2, [2, 4, 1], None, 1, 0, 330),
               mline(490, "100 = 3 × 33 + 1 → 1st spot", 0, INK, 36), mline(580, "remainder: 2", 2, GOOD, 44)]),
               items=[it("s1", "100 ÷ 3 = 33 R 1"), it("s2", "→ 1st spot of the cycle"), it("s3", "2¹⁰⁰ ÷ 7 leaves 2", "good"), it("why", "2³ = 8 = 7 + 1 → every 3 steps back to 1", "note")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Answer 1 (the exponent's remainder) → it picks the spot: 2", "warn"), it("m2", "✗ Start at 2⁰ → start at 2¹", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=sheet("YOUR TURN", T18, [*cyc18(3, [3, 2, 6, 4, 5, 1], 1, 2, 3, 330, 110, 115),
               mline(490, "100 = 6 × 16 + 4 → 4th spot", 2, INK, 36), mline(580, "remainder: 4", 2, GOOD, 44)]),
               items=[it("try", "Remainder of 3¹⁰⁰ ÷ 7?", "bullet"), it("ans1", "3, 2, 6, 4, 5, 1 · cycle length 6"), it("ans2", "100 = 6 × 16 + 4 → 4", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "List remainders until they repeat · exponent ÷ cycle length · remainder picks the spot", "good")])])

video(id="mcs-18", slug="remainder-of-2-to-the-100-divided-by-7", short=True, pair="mcx-18", title="Remainder of 2¹⁰⁰ ÷ 7", tool="Find the cycle",
  topic="the remainder when 2^100 is divided by 7",
  blurb="Powers of 2 leave remainders 2, 4, 1 when divided by 7, then repeat (cycle length 3).\n100 = 3 × 33 + 1 → 1st spot → remainder 2.\n\n",
  tags=["remainders", "modular arithmetic", "exponents"],
  lines=[("hook", "What is the remainder when two to the hundredth power is divided by seven?"),
         ("plan", "Plan: find the cycle."),
         ("s1", "Powers of two leave remainders two, four, one, then repeat."),
         ("s2", "So the cycle has length three."),
         ("s3", "Then divide the exponent, one hundred, by three, and let the remainder pick the spot."),
         ("pause", "Pause now! What's the remainder?"),
         ("answer", "It's two! One hundred leaves a remainder of one, so take the first spot."),
         ("cta", CTA_S3)],
  scenes=[dict(from_="hook", section="CAN YOU SOLVE IT?", diagram=sheetS("SPRINT · PROBLEM 18", P18, HOOK18),
               items=[it("hook", "Remainder of 2¹⁰⁰ ÷ 7?", "bullet"), it("plan", "Find the cycle", "good")]),
          dict(from_="s1", section="FIND THE CYCLE", pause=True, diagram=sheetS("SPRINT · PROBLEM 18", P18, [*cyc18(2, [2, 4, 1], 0, 4, 0, 330),
               mline(470, "cycle length 3", 1, ACC, 38), mline(550, "100 ÷ 3 → remainder ?", 2, BAD, 38), mline(640, "R 1 → 1st spot → 2", 4, GOOD, 40)]),
               items=[it("s1", "Remainders: 2, 4, 1, repeat"), it("s2", "Cycle length 3"), it("s3", "100 ÷ 3 → remainder picks the spot"), it("pause", "Pause: the remainder?", "bullet"),
                      it("answer", "2!", "answer")])])

# ---------- 19  multiples of 3 or 5 ----------
check(sum(n for n in range(1, 100) if n % 3 == 0 or n % 5 == 0), 2318); check(sum(n for n in range(1, 101) if n % 4 == 0 or n % 6 == 0), 1684)
check((3 * 33 * 34 // 2, 5 * 19 * 20 // 2, 15 * 6 * 7 // 2), (1683, 950, 315)); check((4 * 25 * 26 // 2, 6 * 16 * 17 // 2, 12 * 8 * 9 // 2), (1300, 816, 432))
check(33 * 34 // 2, 561); check(19 * 20 // 2, 190); check(6 * 7 // 2, 21)
P19 = ["What is the sum of all positive integers less than", "100 that are multiples of 3 or 5?"]
T19 = ["What is the sum of all integers from 1 to 100", "that are multiples of 4 or 6?"]
def venn19(la, lb, va, vb, vab, show=None, sa=None, sb=None, sab=None, y=440):
    return [circ(330, y, 180, "rgba(74,127,224,.18)", stroke=BLUE, lw=4, show=show), circ(570, y, 180, "rgba(224,90,79,.18)", stroke=RED, lw=4, show=show),
            lab(250, y - 205, la, 26, BLUE, show=show), lab(650, y - 205, lb, 26, RED, show=show),
            lab(240, y, va, 36, BLUE, show=sa), lab(660, y, vb, 36, RED, show=sb), lab(450, y, vab, 30, ACC, show=sab)]
HOOK19 = [lab(450, 290, "3 + 5 + 6 + 9 + 10 + 12 + 15 + …", 38, INK), lab(450, 380, "… + 99", 38, INK), lab(450, 540, "total = ?", 64, BAD)]

video(id="mcx-19", slug="multiples-of-3-or-5-dont-count-twice", title="Multiples of 3 or 5: Don't Count Twice", short_id="mcs-19", tool="Inclusion-exclusion",
  topic="summing multiples with the formula 1 + 2 + … + n = n(n + 1)/2 and inclusion-exclusion to remove the double-counted multiples of 15",
  tags=["number theory", "inclusion-exclusion", "arithmetic series", "sum of multiples", "counting", "series"],
  lines=[("hook", "Add up every number below one hundred that's a multiple of three or five. What's the total?"),
         ("hook_2", "Adding them one by one invites mistakes. There's a cleaner way, with one twist."),
         ("q", "What is the sum of all positive integers less than one hundred that are multiples of three or five?"),
         ("strat", "Our tool is inclusion exclusion. Add both lists, then subtract what got counted twice."),
         ("k1", "First, key idea one. The sum of one through n is n times n plus one, over two."),
         ("k2", "Next, key idea two. Multiples of three are three times one, three times two, and so on. So factor out the three."),
         ("k3", "Then, key idea three. Multiples of fifteen are in both lists. They get added twice, so subtract them once."),
         ("s1", "Okay, step one. The multiples of three below one hundred go up to ninety nine, which is three times thirty three."),
         ("s2", "So the sum from one to thirty three is five hundred and sixty one. Times three, that's one thousand six hundred eighty three."),
         ("s3", "Next, step two. Multiples of five go up to ninety five. Five times one hundred and ninety is nine hundred and fifty."),
         ("s4", "Then, step three. Multiples of fifteen go up to ninety. Fifteen times twenty one is three hundred fifteen."),
         ("s5", "So the total is one thousand six hundred eighty three, plus nine hundred fifty, minus three hundred fifteen. That's two thousand three hundred eighteen."),
         ("why", "Why subtract? Numbers like fifteen and thirty are multiples of both, so they showed up in both lists."),
         ("m1", "A common mistake: including one hundred. The problem says less than one hundred, so stop at ninety nine and ninety five."),
         ("m2", "Another trap: subtracting the overlap twice. It was counted twice, so remove it once."),
         ("try", "Now, your turn. Find the sum of the multiples of four or six from one to one hundred."),
         ("pause", PAUSE),
         ("ans1", "Okay, the fours add to one thousand three hundred, the sixes to eight hundred and sixteen, and multiples of twelve to four hundred thirty two."),
         ("ans2", "So, one thousand three hundred plus eight hundred and sixteen, minus four hundred thirty two, is one thousand six hundred eighty four."),
         ("recap", "Let's recap. Sum each list by factoring out the multiple, add the lists, and subtract the overlap once."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", diagram=sheet("SPRINT · PROBLEM 19", P19, HOOK19),
               items=[it("hook", "Sum of multiples of 3 or 5 below 100?", "bullet"), it("hook_2", "Cleaner than adding one by one", "note"), it("strat", "Tool: inclusion-exclusion", "good")]),
          dict(from_="k1", section="KEY IDEA", head="Factor out, then add", diagram=sheet("SPRINT · PROBLEM 19", P19, [mline(260, "1 + 2 + … + n = n(n + 1) ÷ 2", 0, INK, 38),
               mline(350, "3 + 6 + … + 99 = 3 × (1 + … + 33)", 1, ACC, 34), mline(450, "15, 30, 45, … are in both lists", 2, BAD, 34)]),
               items=[it("k1", "1 + … + n = n(n + 1) ÷ 2", "bullet"), it("k2", "Factor out the 3", "bullet"), it("k3", "Multiples of 15: counted twice → subtract once", "bullet")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Add both, subtract the overlap", diagram=sheet("SPRINT · PROBLEM 19", P19, [*venn19("multiples of 3", "multiples of 5", "1683", "950", "315", None, 1, 2, 3),
               mline(700, "1683 + 950 − 315 = 2318", 4, GOOD, 40)]),
               items=[it("s1", "Multiples of 3: up to 99 = 3 × 33"), it("s2", "3 × 561 = 1683"), it("s3", "Multiples of 5: 5 × 190 = 950"), it("s4", "Multiples of 15: 15 × 21 = 315"),
                      it("s5", "1683 + 950 − 315 = 2318", "good"), it("why", "15, 30, … were in both lists", "note")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Include 100 → less than 100: stop at 99 and 95", "warn"), it("m2", "✗ Subtract the overlap twice → once", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=sheet("YOUR TURN", T19, [*venn19("multiples of 4", "multiples of 6", "1300", "816", "432", None, 1, 1, 1),
               mline(700, "1300 + 816 − 432 = 1684", 2, GOOD, 40)]),
               items=[it("try", "Sum of multiples of 4 or 6, from 1 to 100?", "bullet"), it("ans1", "4s: 1300 · 6s: 816 · overlap (12s): 432"), it("ans2", "1684", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Factor out · sum each list · add · subtract the overlap once", "good")])])

video(id="mcs-19", slug="multiples-of-3-or-5-dont-count-twice", short=True, pair="mcx-19", title="Multiples of 3 or 5", tool="Inclusion-exclusion",
  topic="the sum of all positive integers below 100 that are multiples of 3 or 5",
  blurb="Multiples of 3: 3 × (1 + … + 33) = 1683. Multiples of 5: 5 × (1 + … + 19) = 950.\nMultiples of 15 were counted twice: 15 × (1 + … + 6) = 315. 1683 + 950 − 315 = 2318.\n\n",
  tags=["inclusion-exclusion", "arithmetic series", "number theory"],
  lines=[("hook", "What's the sum of all positive integers below one hundred that are multiples of three or five?"),
         ("plan", "Plan: inclusion exclusion."),
         ("s1", "Multiples of three add to one thousand six hundred eighty three."),
         ("s2", "Multiples of five add to nine hundred and fifty."),
         ("s3", "But multiples of fifteen were counted twice. So find their sum and subtract it."),
         ("pause", "Pause now! What's the total?"),
         ("answer", "It's two thousand three hundred eighteen! The fifteens add to three hundred fifteen."),
         ("cta", CTA_S)],
  scenes=[dict(from_="hook", section="CAN YOU SOLVE IT?", diagram=sheetS("SPRINT · PROBLEM 19", P19, HOOK19),
               items=[it("hook", "Multiples of 3 or 5 below 100: sum?", "bullet"), it("plan", "Inclusion-exclusion", "good")]),
          dict(from_="s1", section="DON'T COUNT TWICE", pause=True, diagram=sheetS("SPRINT · PROBLEM 19", P19, [*venn19("multiples of 3", "multiples of 5", "1683", "950", "?", None, 0, 1, 2),
               mline(700, "1683 + 950 − 315 = 2318", 4, GOOD, 40)]),
               items=[it("s1", "3s: 1683"), it("s2", "5s: 950"), it("s3", "15s counted twice → subtract"), it("pause", "Pause: the total?", "bullet"), it("answer", "2318!", "answer")])])

# ---------- 20  product is 16 times the sum ----------
def consec(k): return [n for n in range(1, 200) if n * (n + 1) * (n + 2) == k * 3 * (n + 1)]
check((consec(16), consec(8)), ([6], [4])); check((6 + 7 + 8, 4 + 5 + 6, 6 * 7 * 8, 16 * 21), (21, 15, 336, 336))
P20 = ["The product of three consecutive positive", "integers is 16 times their sum.", "What is their sum?"]
T20 = ["The product of three consecutive positive", "integers is 8 times their sum. What is their sum?"]
HOOK20 = [lab(450, 300, "□ × □ × □ = 16 × (□ + □ + □)", 40, INK), lab(450, 400, "three in a row", 32, MUTED), lab(450, 560, "sum = ?", 64, BAD)]

video(id="mcx-20", slug="three-in-a-row-product-is-16-times-the-sum", title="Three in a Row: Product Is 16 Times the Sum", short_id="mcs-20", tool="Factor and cancel",
  topic="consecutive integers algebra: writing the sum as 3(n + 1) and cancelling the common factor",
  tags=["algebra", "consecutive integers", "factoring", "equations", "word problems", "number theory"],
  lines=[("hook", "Pick three numbers in a row. Their product is sixteen times their sum. What's the sum?"),
         ("hook_2", "Guessing might work eventually. But a little algebra gets there in three lines."),
         ("q", "The product of three consecutive positive integers is sixteen times their sum. What is their sum?"),
         ("strat", "Our tool is factor and cancel. Write the sum in factored form, and a common factor cancels."),
         ("k1", "First, key idea one. Call the numbers n, n plus one, and n plus two."),
         ("k2", "Next, key idea two. Their sum is three n plus three, which factors as three times n plus one."),
         ("k3", "Then, key idea three. The middle number appears on both sides, so we can divide it out."),
         ("s1", "Okay, step one. The product is n times n plus one times n plus two. That equals sixteen times three times n plus one."),
         ("s2", "Next, step two. Cancel n plus one from both sides. Now n times n plus two equals forty eight."),
         ("s3", "Since six times eight is forty eight, n is six. The numbers are six, seven, and eight."),
         ("s4", "Then, step three. Their sum is six plus seven plus eight, which is twenty one."),
         ("why", "Let's check it. Six times seven times eight is three hundred thirty six, and sixteen times twenty one is also three hundred thirty six."),
         ("m1", "A common mistake: answering six. The question asks for the sum, not the smallest number."),
         ("m2", "Another trap: expanding everything into a cubic. Cancel the common factor first, and it stays simple."),
         ("try", "Now, your turn. Three consecutive positive integers have a product equal to eight times their sum. What's their sum?"),
         ("pause", PAUSE),
         ("ans1", "Okay, cancel n plus one again. Now n times n plus two is twenty four, so n is four."),
         ("ans2", "So, the numbers are four, five, and six, and their sum is fifteen."),
         ("recap", "Let's recap. Name the numbers, factor the sum, cancel what's shared, and answer the question that was asked."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", diagram=sheet("SPRINT · PROBLEM 20", P20, HOOK20),
               items=[it("hook", "Product = 16 × sum: what's the sum?", "bullet"), it("hook_2", "Three lines of algebra", "note"), it("strat", "Tool: factor and cancel", "good")]),
          dict(from_="k1", section="KEY IDEA", head="Factor the sum", diagram=sheet("SPRINT · PROBLEM 20", P20, [mline(270, "n, n + 1, n + 2", 0, INK, 44),
               mline(370, "sum = 3n + 3 = 3(n + 1)", 1, ACC, 40), mline(470, "(n + 1) on both sides → cancel", 2, GOOD, 36)]),
               items=[it("k1", "n, n + 1, n + 2", "bullet"), it("k2", "Sum = 3(n + 1)", "bullet"), it("k3", "Cancel the shared n + 1", "bullet")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Cancel, then solve", diagram=sheet("SPRINT · PROBLEM 20", P20, [mline(250, "n(n + 1)(n + 2) = 16 × 3(n + 1)", 0, INK, 34),
               mline(340, "÷ (n + 1):  n(n + 2) = 48", 1, ACC, 38), mline(430, "6 × 8 = 48 → n = 6", 2, INK, 38), mline(510, "6, 7, 8", 2, MUTED, 40), mline(610, "sum = 21", 3, GOOD, 48)]),
               items=[it("s1", "n(n + 1)(n + 2) = 48(n + 1)"), it("s2", "Cancel → n(n + 2) = 48"), it("s3", "n = 6 → 6, 7, 8"), it("s4", "Sum = 21", "good"), it("why", "6 × 7 × 8 = 336 = 16 × 21 ✓", "note")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Answer 6 → the question asks for the sum", "warn"), it("m2", "✗ Expand into a cubic → cancel first", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=sheet("YOUR TURN", T20, [mline(270, "n(n + 2) = 24", 1, ACC, 42), mline(360, "n = 4 → 4, 5, 6", 1, INK, 40), mline(470, "sum = 15", 2, GOOD, 48)]),
               items=[it("try", "Product = 8 × sum: the sum?", "bullet"), it("ans1", "n(n + 2) = 24 → n = 4"), it("ans2", "4 + 5 + 6 = 15", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Name the numbers · sum = 3(n + 1) · cancel · answer what's asked", "good")])])

video(id="mcs-20", slug="three-in-a-row-product-is-16-times-the-sum", short=True, pair="mcx-20", title="Three in a Row", tool="Factor and cancel",
  topic="three consecutive integers whose product is 16 times their sum",
  blurb="Call them n, n + 1, n + 2. The sum is 3(n + 1), so n(n + 1)(n + 2) = 48(n + 1).\nCancel: n(n + 2) = 48, n = 6. The numbers are 6, 7, 8 and the sum is 21.\n\n",
  tags=["algebra", "consecutive integers", "factoring"],
  lines=[("hook", "The product of three consecutive positive integers is sixteen times their sum. What's their sum?"),
         ("plan", "Plan: factor and cancel."),
         ("s1", "Call them n, n plus one, and n plus two. Their sum is three times n plus one."),
         ("s2", "So the product equals forty eight times n plus one."),
         ("s3", "Cancel n plus one from both sides, and solve for n."),
         ("pause", "Pause now! What's the sum?"),
         ("answer", "It's twenty one! n times n plus two is forty eight, so the numbers are six, seven, and eight."),
         ("cta", CTA_S2)],
  scenes=[dict(from_="hook", section="CAN YOU SOLVE IT?", diagram=sheetS("SPRINT · PROBLEM 20", P20, HOOK20),
               items=[it("hook", "Product = 16 × sum: the sum?", "bullet"), it("plan", "Factor and cancel", "good")]),
          dict(from_="s1", section="FACTOR AND CANCEL", pause=True, diagram=sheetS("SPRINT · PROBLEM 20", P20, [mline(240, "n, n + 1, n + 2", 0, INK, 40),
               mline(320, "sum = 3(n + 1)", 0, ACC, 38), mline(400, "product = 48(n + 1)", 1, INK, 38), mline(480, "n(n + 2) = ?", 2, BAD, 38),
               mline(570, "n(n + 2) = 48 → n = 6", 4, INK, 36), mline(650, "6 + 7 + 8 = 21", 4, GOOD, 44)]),
               items=[it("s1", "Sum = 3(n + 1)"), it("s2", "Product = 48(n + 1)"), it("s3", "Cancel (n + 1), solve"), it("pause", "Pause: the sum?", "bullet"), it("answer", "21!", "answer")])])

# =====================================================================
# Set 2 · Batch 5 · Counting and probability (21-25)
# =====================================================================
from math import comb
from itertools import permutations

# ---------- 21  three-group Venn ----------
def venn3(n, none, a, b, c, ab, ac, bc):
    """Brute-force check: return (center, exactly one, exactly two) for the 3-set Venn problem."""
    t = (n - none) - (a + b + c - ab - ac - bc)
    pab, pac, pbc = ab - t, ac - t, bc - t
    ones = (a - pab - pac - t, b - pab - pbc - t, c - pac - pbc - t)
    return t, ones, (pab, pac, pbc)
T21, ONES21, PAIRS21 = venn3(120, 20, 50, 45, 40, 20, 15, 12)
check((T21, ONES21, PAIRS21, sum(ONES21), sum(PAIRS21)), (12, (27, 25, 25), (8, 3, 0), 77, 11))
check(sum(ONES21) + sum(PAIRS21) + T21, 100)
P21 = ["Of 120 students, 20 are in no club. Band has 50,", "chorus 45, orchestra 40. Band and chorus share 20,", "band and orchestra 15, chorus and orchestra 12.", "How many are in exactly one club?"]
T21P = ["Same clubs as before: how many students are", "in exactly two clubs?"]
def venn21(show=None, center=None, pairs=None, ones=None, q=None, none=None, y=520, r=135, odx=-200):
    """ones: show index for the one-group values (or a 3-tuple); q: show index for '?' placeholders that vanish when the values appear."""
    cb, cc, co = (380, y - 40), (520, y - 40), (450, y + 80)
    os_ = ones if isinstance(ones, tuple) else (ones,) * 3
    spots = ((310, y - 60, BLUE), (590, y - 60, RED), (450, y + 160, "#b58a00"))
    out = [circ(*cb, r, "rgba(74,127,224,.15)", stroke=BLUE, lw=4, show=show), circ(*cc, r, "rgba(224,90,79,.15)", stroke=RED, lw=4, show=show),
           circ(*co, r, "rgba(242,183,5,.18)", stroke=GOLD, lw=4, show=show),
           lab(cb[0] - 120, cb[1] - 140, "band 50", 26, BLUE, show=show), lab(cc[0] + 120, cc[1] - 140, "chorus 45", 26, RED, show=show), lab(co[0] + odx, co[1] + 100, "orchestra 40", 26, "#b58a00", show=show),
           lab(450, y + 5, str(T21), 34, ACC, show=center),
           lab(450, y - 110, str(PAIRS21[0]), 30, INK, show=pairs), lab(370, y + 60, str(PAIRS21[1]), 30, INK, show=pairs), lab(530, y + 60, str(PAIRS21[2]), 30, INK, show=pairs),
           lab(800, y + 190, "none: 20", 26, MUTED, show=none)]
    for (x, yy, c), v, o in zip(spots, ONES21, os_):
        if o is not None or q is None: out.append(lab(x, yy, str(v), 34, c, show=o))
        if q is not None: out.append(lab(x, yy, "?", 34, c, show=q, hide=o))
    return out
HOOK21 = [lab(450, 380, "50 + 45 + 40 = 135 … but only 100 students", 32, INK), lab(450, 520, "exactly one club = ?", 52, BAD)]

video(id="mcx-21", slug="three-clubs-venn-exactly-one", title="Three Clubs Venn: Exactly One", short_id="mcs-21", tool="Find the middle first",
  topic="three-set Venn diagrams: inclusion-exclusion to find the triple overlap, then subtracting outward to fill every region",
  tags=["counting", "Venn diagram", "inclusion-exclusion", "sets", "logic", "word problems"],
  lines=[("hook", "Here's a puzzle. Three music clubs, lots of overlap. How many students are in exactly one club?"),
         ("hook_2", "Adding the group sizes counts some students twice, or even three times. A Venn diagram sorts it out."),
         ("q", "Of one hundred twenty students, twenty are in no club. Band has fifty, chorus forty five, and orchestra forty."),
         ("q2", "Band and chorus share twenty, band and orchestra fifteen, chorus and orchestra twelve. How many are in exactly one club?"),
         ("strat", "Our tool is find the middle first. Fill the Venn diagram from the center, then work outward."),
         ("k1", "First, key idea one. One hundred twenty minus twenty means one hundred students are in at least one club."),
         ("k2", "Next, key idea two. Add the three clubs, subtract the three pairs, and add back the students in all three."),
         ("k3", "Then, key idea three. Once the center is known, every other region follows by subtraction."),
         ("s1", "Okay, step one. Fifty plus forty five plus forty is one hundred thirty five. Subtract twenty, fifteen, and twelve. That leaves eighty eight."),
         ("s2", "So the center, plus eighty eight, equals one hundred. The center is twelve students in all three clubs."),
         ("s3", "Next, step two. Pairs only: twenty minus twelve is eight, fifteen minus twelve is three, and twelve minus twelve is zero."),
         ("s4", "Then, step three. Band only is fifty, minus eight, three, and twelve. That's twenty seven."),
         ("s5", "Chorus only is forty five, minus eight, zero, and twelve, which is twenty five. Orchestra only is also twenty five."),
         ("s6", "Add them. Twenty seven plus twenty five plus twenty five is seventy seven students in exactly one club."),
         ("why", "Check it. Seventy seven, plus eleven in two clubs, plus twelve in all three, makes one hundred. That matches."),
         ("m1", "A common mistake: forgetting the twenty students in no club. Only one hundred are inside the circles."),
         ("m2", "Here's another trap: using the pair totals as pair only regions. Each pair total includes the center."),
         ("try", "Now, your turn. Using the same diagram, how many students are in exactly two clubs?"),
         ("pause", PAUSE),
         ("ans1", "Okay, the pair only regions are eight, three, and zero."),
         ("ans2", "So, eleven students are in exactly two clubs."),
         ("recap", "Let's recap. Find the center with inclusion exclusion, subtract outward, then add the regions you need."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", diagram=sheet("SPRINT · PROBLEM 21", P21, HOOK21),
               items=[it("hook", "Exactly one of three clubs: how many?", "bullet"), it("hook_2", "Club sizes overlap", "note"), it("strat", "Tool: find the middle first", "good")]),
          dict(from_="k1", section="KEY IDEA", head="Center first", diagram=sheet("SPRINT · PROBLEM 21", P21, [mline(300, "120 − 20 = 100 inside", 0, INK, 38),
               mline(380, "50 + 45 + 40 − 20 − 15 − 12 + center", 1, ACC, 32), mline(450, "center known → subtract outward", 2, GOOD, 32)]),
               items=[it("k1", "120 − 20 = 100 in at least one club", "bullet"), it("k2", "Add clubs · subtract pairs · add back the center", "bullet"), it("k3", "Then each region by subtraction", "bullet")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Fill from the center out", diagram=sheet("SPRINT · PROBLEM 21", P21,
               venn21(None, 1, 2, (3, 4, 4), 2, 0) + [mline(735, "27 + 25 + 25 = 77", 5, GOOD, 34)]),
               items=[it("s1", "135 − 47 = 88"), it("s2", "88 + center = 100 → center 12"), it("s3", "Pairs only: 8, 3, 0"), it("s4", "Band only: 50 − 8 − 3 − 12 = 27"),
                      it("s5", "Chorus only 25 · orchestra only 25"), it("s6", "27 + 25 + 25 = 77", "good"), it("why", "77 + 11 + 12 = 100 ✓", "note")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Forget the 20 in no club → only 100 inside", "warn"), it("m2", "✗ Pair totals as pair-only → subtract the center", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=sheet("YOUR TURN", T21P, venn21(None, None, 1, None, None, None, 470) + [mline(720, "8 + 3 + 0 = 11", 2, GOOD, 38)]),
               items=[it("try", "Exactly two clubs?", "bullet"), it("ans1", "Pair-only regions: 8, 3, 0"), it("ans2", "11", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Center by inclusion-exclusion · subtract outward · add what you need", "good")])])

video(id="mcs-21", slug="three-clubs-venn-exactly-one", short=True, pair="mcx-21", title="Three Clubs Venn", tool="Find the middle first",
  topic="how many students are in exactly one of three overlapping groups",
  blurb="100 students are in at least one group. 50 + 45 + 40 − 20 − 15 − 12 = 88, so 12 are in all three.\nPairs only: 8, 3, 0. Exactly one: 27 + 25 + 25 = 77.\n\n",
  tags=["Venn diagram", "inclusion-exclusion", "counting"],
  lines=[("hook", "Of one hundred twenty students, twenty are in no club. How many are in exactly one of band, chorus, or orchestra?"),
         ("plan", "Plan: find the middle first."),
         ("s1", "Adding groups and subtracting pairs puts twelve students in all three."),
         ("s2", "Subtract outward to get the pair only regions: eight, three, and zero."),
         ("s3", "Each one club region is that club, minus its pieces."),
         ("pause", "Pause now! How many are in exactly one?"),
         ("answer", "It's seventy seven! Twenty seven, plus twenty five, plus twenty five."),
         ("cta", CTA_S3)],
  scenes=[dict(from_="hook", section="CAN YOU SOLVE IT?", diagram=sheetS("SPRINT · PROBLEM 21", P21, HOOK21, n=24),
               items=[it("hook", "Exactly one group: how many?", "bullet"), it("plan", "Find the middle first", "good")]),
          dict(from_="s1", section="CENTER OUT", pause=True, diagram=sheetS("SPRINT · PROBLEM 21", P21, venn21(0, 0, 1, 4, 2, 0, odx=-260) + [mline(820, "27 + 25 + 25 = 77", 4, GOOD, 36)], h=H_ + 90, n=24),
               items=[it("s1", "Center: 12"), it("s2", "Pairs only: 8, 3, 0"), it("s3", "One club only: subtract its pieces"), it("pause", "Pause: exactly one?", "bullet"), it("answer", "77!", "answer")])])

# ---------- 22  points on two parallel lines ----------
def tri_count(top, bot):
    pts = [(i, 0) for i in range(top)] + [(i, 1) for i in range(bot)]
    from itertools import combinations
    return sum(1 for t in combinations(pts, 3) if len({p[1] for p in t}) == 2)
check((tri_count(5, 4), tri_count(6, 3)), (70, 63)); check((comb(9, 3), comb(5, 3), comb(4, 3), comb(6, 3), comb(3, 3)), (84, 10, 4, 20, 1))
check((comb(5, 2) * 4 + 5 * comb(4, 2)), 70)
P22 = ["Five points lie on one line, and four points lie", "on a parallel line. How many triangles have all", "three vertices among these nine points?"]
T22 = ["Six points lie on one line, and three points lie", "on a parallel line. How many triangles?"]
def lines22(top=5, bot=4, show=None, tri=None, bad_top=False, bad_bot=False, y1=320, y2=520):
    xs = lambda n: [450 + (i - (n - 1) / 2) * 120 for i in range(n)]
    out = [curve((90, y1), (810, y1), color=MUTED, w=3, show=show), curve((90, y2), (810, y2), color=MUTED, w=3, show=show)]
    out += [circ(x, y1, 14, BLUE, show=show) for x in xs(top)] + [circ(x, y2, 14, RED, show=show) for x in xs(bot)]
    a, b = xs(top), xs(bot)
    out += [poly([(a[1], y1), (a[3], y1), (b[2], y2)], "rgba(52,168,83,.25)", show=tri), curve((a[1], y1), (a[3], y1), (b[2], y2), (a[1], y1), color=GOOD, w=4, show=tri)]
    if bad_top is not False: out += [curve((a[0] - 20, y1 - 30), (a[2] + 20, y1 - 30), color=BAD, w=5, show=bad_top), lab(a[1], y1 - 60, "flat ✗", 26, BAD, show=bad_top)]
    if bad_bot is not False: out += [curve((b[0] - 20, y2 + 30), (b[2] + 20, y2 + 30), color=BAD, w=5, show=bad_bot), lab(b[1], y2 + 60, "flat ✗", 26, BAD, show=bad_bot)]
    return out
HOOK22 = lines22(5, 4, None, None) + [lab(450, 640, "how many triangles?", 52, BAD)]

video(id="mcx-22", slug="triangles-from-two-parallel-lines", title="Triangles from Two Parallel Lines", short_id="mcs-22", tool="Count the opposite",
  topic="counting triangles with combinations: all triples minus the collinear triples on each line",
  tags=["counting", "combinations", "choose", "triangles", "complementary counting", "geometry"],
  lines=[("hook", "Nine dots sit on two parallel lines. How many triangles can you draw using the dots as corners?"),
         ("hook_2", "Most groups of three dots make a triangle. But some don't, and those are easy to count."),
         ("q", "Five points lie on one line and four on a parallel line. How many triangles have their vertices among these nine points?"),
         ("strat", "Our tool is count the opposite. Count every group of three, then remove the groups that can't make a triangle."),
         ("k1", "First, key idea one. Any three points make a triangle, unless all three sit on one line."),
         ("k2", "Next, key idea two. Choosing three of nine points, order doesn't matter. That's nine choose three."),
         ("k3", "Then, key idea three. The flat ones lie entirely on the top line or entirely on the bottom line."),
         ("s1", "Okay, step one. Nine choose three is nine times eight times seven, divided by six. That's eighty four."),
         ("s2", "Next, step two. Three points all on the top line: five choose three, which is ten."),
         ("s3", "And three points all on the bottom line: four choose three, which is four."),
         ("s4", "Then, step three. Eighty four minus ten minus four is seventy triangles."),
         ("why", "Check it another way. Two on top and one below gives forty. One on top and two below gives thirty. Seventy."),
         ("m1", "A common mistake: counting three points on one line. They make a flat shape, not a triangle."),
         ("m2", "Another trap: forgetting to divide by six. The order of the three points doesn't matter, so each triangle would be counted six times."),
         ("try", "Now, your turn. Six points lie on one line and three on a parallel line. How many triangles?"),
         ("pause", PAUSE),
         ("ans1", "Okay, nine choose three is still eighty four. Six choose three is twenty, and three choose three is one."),
         ("ans2", "So, eighty four minus twenty minus one is sixty three triangles."),
         ("recap", "Let's recap. Count all groups of three, subtract the ones on a single line, and the rest are triangles."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", diagram=sheet("SPRINT · PROBLEM 22", P22, HOOK22),
               items=[it("hook", "9 dots on 2 parallel lines: how many triangles?", "bullet"), it("hook_2", "A few triples are flat", "note"), it("strat", "Tool: count the opposite", "good")]),
          dict(from_="k1", section="KEY IDEA", head="Flat triples don't count", diagram=sheet("SPRINT · PROBLEM 22", P22, lines22(5, 4, None, 0, 2) + [mline(660, "C(9, 3): order doesn't matter", 1, ACC, 32)]),
               items=[it("k1", "3 points → triangle, unless on one line", "bullet"), it("k2", "Choose 3 of 9: C(9, 3)", "bullet"), it("k3", "Bad triples: all top or all bottom", "bullet")]),
          dict(from_="s1", section="WORKED SOLUTION", head="All triples minus flat ones", diagram=sheet("SPRINT · PROBLEM 22", P22, lines22(5, 4, None, None, 1, 2) + [mline(640, "C(9, 3) = 84", 0, INK, 34),
               mline(690, "C(5, 3) = 10 · C(4, 3) = 4", 1, BAD, 30), mline(740, "84 − 10 − 4 = 70", 3, GOOD, 36)]),
               items=[it("s1", "C(9, 3) = 9 × 8 × 7 ÷ 6 = 84"), it("s2", "All top: C(5, 3) = 10"), it("s3", "All bottom: C(4, 3) = 4"), it("s4", "84 − 10 − 4 = 70", "good"),
                      it("why", "2 top + 1 bottom: 40 · 1 top + 2 bottom: 30 → 70 ✓", "note")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Count 3 points on one line → flat, not a triangle", "warn"), it("m2", "✗ 9 × 8 × 7 without ÷ 6 → order doesn't matter", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=sheet("YOUR TURN", T22, lines22(6, 3, None, None, 1, 1, 300, 480) + [mline(620, "C(9, 3) = 84 · C(6, 3) = 20 · C(3, 3) = 1", 1, INK, 28),
               mline(690, "84 − 20 − 1 = 63", 2, GOOD, 38)]),
               items=[it("try", "6 + 3 points: how many triangles?", "bullet"), it("ans1", "84 · C(6, 3) = 20 · C(3, 3) = 1"), it("ans2", "84 − 20 − 1 = 63", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "All triples − triples on one line = triangles", "good")])])

video(id="mcs-22", slug="triangles-from-two-parallel-lines", short=True, pair="mcx-22", title="Triangles from Two Lines", tool="Count the opposite",
  topic="how many triangles use 5 points on one line and 4 on a parallel line",
  blurb="Any 3 of the 9 points: C(9, 3) = 84. Three points on one line make no triangle:\nC(5, 3) = 10 on top, C(4, 3) = 4 below. 84 − 10 − 4 = 70.\n\n",
  tags=["combinations", "counting", "triangles"],
  lines=[("hook", "Five points on one line, four on a parallel line. How many triangles use these points as corners?"),
         ("plan", "Plan: count the opposite."),
         ("s1", "Pick any three of the nine points. Nine choose three is eighty four."),
         ("s2", "But three points on the same line make no triangle."),
         ("s3", "So count the groups of three on each line, and take them away."),
         ("pause", "Pause now! How many triangles?"),
         ("answer", "It's seventy! Ten groups on top and four on the bottom come off."),
         ("cta", CTA_S)],
  scenes=[dict(from_="hook", section="CAN YOU SOLVE IT?", diagram=sheetS("SPRINT · PROBLEM 22", P22, HOOK22),
               items=[it("hook", "How many triangles?", "bullet"), it("plan", "Count the opposite", "good")]),
          dict(from_="s1", section="COUNT THE OPPOSITE", pause=True, diagram=sheetS("SPRINT · PROBLEM 22", P22, lines22(5, 4, None, 0, 1, 1) + [mline(640, "C(9, 3) = 84", 0, INK, 34),
               mline(690, "flat: C(5, 3) + C(4, 3) = ?", 2, BAD, 30), mline(740, "84 − 10 − 4 = 70", 4, GOOD, 36)]),
               items=[it("s1", "C(9, 3) = 84"), it("s2", "Flat triples: no triangle"), it("s3", "Subtract each line's triples"), it("pause", "Pause: how many?", "bullet"), it("answer", "70!", "answer")])])

# ---------- 23  BANANA with no two A's together ----------
def no_adj(word, ch):
    return sum(1 for p in set(permutations(word)) if all(not (p[i] == ch == p[i + 1]) for i in range(len(p) - 1)))
check((no_adj("BANANA", "A"), no_adj("AAABCD", "A"), len(set(permutations("BANANA")))), (12, 24, 60))
check((len(set(permutations("BNN"))), comb(4, 3), len(set(permutations("BCD")))), (3, 4, 6))
P23 = ["How many arrangements of the letters in BANANA", "have no two A's next to each other?"]
T23 = ["How many arrangements of A, A, A, B, C, D", "have no two A's next to each other?"]
def gaps23(letters="BNN", show=None, gap_show=None, a_show=None, a_pick=(0, 1, 2), y=330, x0=150, step=180):
    out = []
    for i, ch in enumerate(letters):
        out.append(rect(x0 + step / 2 + i * step - 40, y - 40, 80, 80, ch, "#ffffff", 44, INK, stroke=ACC, r=10, show=show))
    for g in range(len(letters) + 1):
        x = x0 + g * step
        out.append(lab(x, y + 10, "_", 56, MUTED, show=gap_show))
        if g in a_pick: out.append(circ(x, y - 4, 30, "#fff4cc", "A", stroke=GOLD, lw=4, size=34, show=a_show))
    return out
HOOK23 = [lab(450, 330, "B A N A N A", 64, INK), lab(450, 430, "no two A's side by side", 34, MUTED), lab(450, 560, "how many ways?", 56, BAD)]

video(id="mcx-23", slug="banana-no-two-as-together", title="BANANA: No Two A's Together", short_id="mcs-23", tool="Gaps method",
  topic="arrangements with restrictions: arrange the other letters first, then choose gaps for the letters that must stay apart",
  tags=["counting", "arrangements", "permutations", "combinations", "gap method", "word problems"],
  lines=[("hook", "Here's a puzzle. Rearrange the letters of banana so that no two A's touch. How many ways?"),
         ("hook_2", "Counting the bad cases gets messy. Instead, build only the good ones."),
         ("q", "How many arrangements of the letters in banana have no two A's next to each other?"),
         ("strat", "Our tool is the gaps method. Place the other letters first, then drop the A's into the gaps between them."),
         ("k1", "First, key idea one. Banana has three copies of A, two copies of N, and one B."),
         ("k2", "Next, key idea two. Arrange B, N, N first. The gaps before, between, and after them keep the A's apart."),
         ("k3", "Then, key idea three. Each gap gets at most one A, so we only choose which gaps."),
         ("s1", "Okay, step one. Arrange B, N, and N. Three letters with two the same gives three orders."),
         ("s2", "Next, step two. Each order has four gaps: one at each end and two in between."),
         ("s3", "Choose three of the four gaps for the A's. Four choose three is four."),
         ("s4", "Then, step three. Three orders times four gap choices is twelve arrangements."),
         ("why", "Why gaps? Two A's in different gaps always have another letter between them."),
         ("m1", "A common mistake: counting all sixty arrangements of banana. Many of those put A's together."),
         ("m2", "Another trap: treating the two N's as different. Swapping them gives the same word."),
         ("try", "Now, your turn. How many arrangements of A, A, A, B, C, D have no two A's next to each other?"),
         ("pause", PAUSE),
         ("ans1", "Okay, B, C, D can be ordered six ways, and each order has four gaps."),
         ("ans2", "So, six orders times four gap choices is twenty four."),
         ("recap", "Let's recap. Arrange the other letters, count the gaps, and choose gaps for the letters that must stay apart."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", diagram=sheet("SPRINT · PROBLEM 23", P23, HOOK23),
               items=[it("hook", "BANANA, no two A's touching: how many?", "bullet"), it("hook_2", "Build only the good ones", "note"), it("strat", "Tool: gaps method", "good")]),
          dict(from_="k1", section="KEY IDEA", head="Gaps keep letters apart", diagram=sheet("SPRINT · PROBLEM 23", P23, [mline(270, "A A A · N N · B", 0, INK, 40),
               *gaps23("BNN", 1, 1, 2, (0, 2, 3), 420), mline(540, "one A per gap → never touching", 2, GOOD, 32)]),
               items=[it("k1", "3 A's · 2 N's · 1 B", "bullet"), it("k2", "Arrange B, N, N first → gaps", "bullet"), it("k3", "At most one A per gap", "bullet")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Orders × gap choices", diagram=sheet("SPRINT · PROBLEM 23", P23, [mline(260, "BNN · NBN · NNB → 3 orders", 0, INK, 34),
               *gaps23("BNN", None, 1, 2, (0, 1, 3), 400), mline(520, "4 gaps, choose 3: C(4, 3) = 4", 2, ACC, 32), mline(600, "3 × 4 = 12", 3, GOOD, 42)]),
               items=[it("s1", "B, N, N → 3 orders"), it("s2", "_ B _ N _ N _ → 4 gaps"), it("s3", "Choose 3 gaps: C(4, 3) = 4"), it("s4", "3 × 4 = 12", "good"),
                      it("why", "A's in different gaps never touch", "note")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ All 60 arrangements → many have A's together", "warn"), it("m2", "✗ Two different N's → swapping changes nothing", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=sheet("YOUR TURN", T23, [mline(260, "B, C, D → 6 orders", 1, INK, 36),
               *gaps23("BCD", 1, 1, 1, (0, 2, 3), 400), mline(520, "6 × C(4, 3) = 6 × 4 = 24", 2, GOOD, 36)]),
               items=[it("try", "A, A, A, B, C, D: no two A's together?", "bullet"), it("ans1", "6 orders · 4 gaps each"), it("ans2", "6 × 4 = 24", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Arrange the others · count gaps · choose gaps", "good")])])

video(id="mcs-23", slug="banana-no-two-as-together", short=True, pair="mcx-23", title="BANANA: No Two A's Together", tool="Gaps method",
  topic="arrangements of BANANA with no two A's next to each other",
  blurb="Arrange B, N, N first: 3 orders. Each leaves 4 gaps (_B_N_N_).\nPut the 3 A's in 3 different gaps: C(4, 3) = 4. 3 × 4 = 12.\n\n",
  tags=["arrangements", "counting", "gap method"],
  lines=[("hook", "How many ways can you arrange the letters of banana with no two A's side by side?"),
         ("plan", "Plan: the gaps method."),
         ("s1", "First, arrange B, N, and N. There are three orders."),
         ("s2", "Each order leaves four gaps, at the ends and in between."),
         ("s3", "Then put the three A's into different gaps."),
         ("pause", "Pause now! How many arrangements?"),
         ("answer", "It's twelve! Four choose three is four, times three orders."),
         ("cta", CTA_S2)],
  scenes=[dict(from_="hook", section="CAN YOU SOLVE IT?", diagram=sheetS("SPRINT · PROBLEM 23", P23, HOOK23),
               items=[it("hook", "BANANA, no two A's together?", "bullet"), it("plan", "Gaps method", "good")]),
          dict(from_="s1", section="GAPS METHOD", pause=True, diagram=sheetS("SPRINT · PROBLEM 23", P23, [mline(260, "BNN · NBN · NNB → 3 orders", 0, INK, 34),
               *gaps23("BNN", 0, 1, 4, (0, 1, 3), 400), mline(520, "A's go in 3 of 4 gaps: ? ways", 2, BAD, 32), mline(600, "3 × 4 = 12", 4, GOOD, 42)]),
               items=[it("s1", "3 orders of B, N, N"), it("s2", "_ B _ N _ N _ : 4 gaps"), it("s3", "A's in different gaps"), it("pause", "Pause: how many?", "bullet"), it("answer", "12!", "answer")])])

# ---------- 24  first to roll a six ----------
def first_wins(p):
    q = 1 - p; return p / (1 - q * q)
check((first_wins(Fr(1, 6)), first_wins(Fr(1, 2))), (Fr(6, 11), Fr(2, 3)))
check(sum(Fr(1, 6) * Fr(25, 36) ** k for k in range(200)) - Fr(6, 11) < Fr(1, 10 ** 9), True)
P24 = ["You and a friend take turns rolling a fair die,", "and you go first. The first to roll a 6 wins.", "What is the probability that you win?", "Express your answer as a common fraction."]
T24 = ["Same game with a fair coin: you flip first, and the", "first to flip heads wins. What is your probability?"]
def loop24(pw="1/6", pm="5/6", show=None, eq=None, y=350):
    return [box(70, y, 200, 70, "you roll", 30, show=show), box(390, y, 200, 70, "friend rolls", 30, show=show),
            arrow((270, y + 35), (390, y + 35), MUTED, pm, show=show), chip(170, y + 160, 240, 54, f"6: you win ({pw})", GOOD, 24, show=show),
            arrow((170, y + 70), (170, y + 140), GOOD, show=show), chip(490, y + 160, 270, 54, f"6: friend wins ({pw})", BAD, 24, show=show),
            arrow((490, y + 70), (490, y + 140), BAD, show=show),
            curve((590, y + 35), (700, y + 35), (700, y - 50), (170, y - 50), (170, y), color=ACC, w=5, show=show), lab(735, y - 10, pm, 26, ACC, "left", show=show),
            lab(440, y - 75, "both miss → restart", 26, ACC, show=show), lab(450, y + 270, "p = 1/6 + (25/36)p", 40, INK, show=eq)]
HOOK24 = [lab(450, 330, "🎲 you → friend → you → …", 40, INK), lab(450, 430, "first 6 wins", 34, MUTED), lab(450, 560, "your chance = ?", 56, BAD)]

video(id="mcx-24", slug="first-to-roll-a-six", title="First to Roll a Six: The Game Restarts", short_id="mcs-24", tool="Infinite repeat",
  topic="probability of winning an alternating game, using the fact that the game restarts after both players miss",
  tags=["probability", "dice", "infinite games", "equations", "fractions", "counting"],
  lines=[("hook", "You and a friend take turns rolling a die. First six wins, and you go first. How big is your edge?"),
         ("hook_2", "The game could go on forever. But there's a neat trick. After two misses, the game restarts."),
         ("q", "Players take turns rolling a fair die, and you go first. The first to roll a six wins. What's the probability you win?"),
         ("strat", "Our tool is infinite repeat. If both players miss, you're right back at the start, with the same chance."),
         ("k1", "First, key idea one. Call your chance of winning p. That's what we want to find."),
         ("k2", "Next, key idea two. You win right away with probability one sixth."),
         ("k3", "Then, key idea three. If you miss and your friend misses, which happens twenty five out of thirty six times, the game starts over."),
         ("s1", "Okay, step one. Write one equation. p equals one sixth, plus twenty five out of thirty six, times p."),
         ("s2", "Next, step two. Gather the p terms. Eleven out of thirty six, times p, equals one sixth."),
         ("s3", "Then, step three. Divide. p is one sixth times thirty six over eleven, which is six out of eleven."),
         ("why", "Check it. Your friend wins five out of eleven. Together that's all eleven. Going first helps, but only a little."),
         ("m1", "A common mistake: saying one half. Going first gives you the first shot, so your chance is higher."),
         ("m2", "Another trap: answering one sixth. That's only your first roll. You can also win in later rounds."),
         ("try", "Now, your turn. Play the same game with a coin. The first to flip heads wins, and you go first. What's your chance?"),
         ("pause", PAUSE),
         ("ans1", "Okay, p equals one half, plus one fourth times p. So three fourths of p is one half."),
         ("ans2", "So, p is two thirds."),
         ("recap", "Let's recap. Name the probability, notice when the game restarts, write one equation, and solve."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", diagram=sheet("SPRINT · PROBLEM 24", P24, HOOK24),
               items=[it("hook", "Take turns, first 6 wins: your chance?", "bullet"), it("hook_2", "After two misses, it restarts", "note"), it("strat", "Tool: infinite repeat", "good")]),
          dict(from_="k1", section="KEY IDEA", head="The restart loop", diagram=sheet("SPRINT · PROBLEM 24", P24, loop24("1/6", "5/6", 1, None)),
               items=[it("k1", "Your chance: p", "bullet"), it("k2", "Win at once: 1/6", "bullet"), it("k3", "Both miss (5/6 × 5/6) → back to the start", "bullet")]),
          dict(from_="s1", section="WORKED SOLUTION", head="One equation", diagram=sheet("SPRINT · PROBLEM 24", P24, loop24("1/6", "5/6", None, 0) + [
               lab(450, 700, "(11/36)p = 1/6 → p = 6/11", 38, GOOD, show=1)]),
               items=[it("s1", "p = 1/6 + (25/36)p"), it("s2", "(11/36)p = 1/6"), it("s3", "p = 6/11", "good"), it("why", "Friend: 5/11 · total 11/11 ✓", "note")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ 1/2 → going first helps", "warn"), it("m2", "✗ 1/6 → that's only the first roll", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=sheet("YOUR TURN", T24, [mline(300, "p = 1/2 + (1/4)p", 1, INK, 42), mline(390, "(3/4)p = 1/2", 1, ACC, 40), mline(500, "p = 2/3", 2, GOOD, 48)]),
               items=[it("try", "Coin version: your chance?", "bullet"), it("ans1", "p = 1/2 + (1/4)p → (3/4)p = 1/2"), it("ans2", "2/3", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Name p · find the restart · one equation · solve", "good")])])

video(id="mcs-24", slug="first-to-roll-a-six", short=True, pair="mcx-24", title="First to Roll a Six", tool="Infinite repeat",
  topic="the probability that the first player wins a take-turns game where the first six wins",
  blurb="You win at once with probability 1/6. If both miss (5/6 × 5/6 = 25/36), the game restarts.\np = 1/6 + (25/36)p → (11/36)p = 1/6 → p = 6/11.\n\n",
  tags=["probability", "dice", "equations"],
  lines=[("hook", "You and a friend take turns rolling a die, and you go first. First six wins. What's your chance?"),
         ("plan", "Plan: infinite repeat."),
         ("s1", "You win at once with probability one sixth."),
         ("s2", "If you both miss, which has a chance of twenty five out of thirty six, the game restarts."),
         ("s3", "So your chance p equals one sixth, plus twenty five out of thirty six, times p."),
         ("pause", "Pause now! Solve for p."),
         ("answer", "It's six out of eleven! Eleven out of thirty six, times p, equals one sixth."),
         ("cta", CTA_S3)],
  scenes=[dict(from_="hook", section="CAN YOU SOLVE IT?", diagram=sheetS("SPRINT · PROBLEM 24", P24, HOOK24, n=21),
               items=[it("hook", "First 6 wins: your chance?", "bullet"), it("plan", "Infinite repeat", "good")]),
          dict(from_="s1", section="INFINITE REPEAT", pause=True, diagram=sheetS("SPRINT · PROBLEM 24", P24, [mline(300, "you win at once: 1/6", 0, GOOD, 40),
               mline(390, "both miss: 5/6 × 5/6 = 25/36", 1, INK, 38), mline(450, "→ the game restarts", 1, ACC, 34),
               mline(550, "p = 1/6 + (25/36)p", 2, INK, 44), mline(650, "(11/36)p = 1/6 → p = 6/11", 4, GOOD, 38)], n=21),
               items=[it("s1", "Win at once: 1/6"), it("s2", "Both miss → restart"), it("s3", "p = 1/6 + (25/36)p"), it("pause", "Pause: solve for p", "bullet"), it("answer", "6/11!", "answer")])])

# ---------- 25  digit sum 10 below 1000 ----------
def dsum(n): return sum(map(int, str(n)))
check((sum(1 for n in range(1, 1000) if dsum(n) == 10), sum(1 for n in range(1, 1000) if dsum(n) == 5)), (63, 21))
check((comb(12, 2), comb(7, 2)), (66, 21)); check(sum(1 for a in range(11) for b in range(11) if a + b <= 10 and (a > 9 or b > 9 or 10 - a - b > 9)), 3)
P25 = ["How many positive integers less than 1000", "have digits that add up to 10?"]
T25 = ["How many positive integers less than 1000", "have digits that add up to 5?"]
def stars25(groups=(1, 9, 0), show=None, y=330, x0=95, gap=55):
    out, x = [], x0
    for gi, g in enumerate(groups):
        for _ in range(g): out.append(lab(x, y, "★", 40, GOLD, show=show)); x += gap
        if gi < 2: out.append(lab(x, y, "|", 52, ACC, show=show)); x += gap
    out.append(lab(450, y + 60, "→ " + " ".join(map(str, groups)) + f"  ({int(''.join(map(str, groups)))})", 30, MUTED, show=show))
    return out
def overflow25(show=None, cross=None, y=560):
    out = []
    for i, s in enumerate(("10 | 0 | 0", "0 | 10 | 0", "0 | 0 | 10")):
        x = 170 + i * 280
        out += [chip(x, y, 220, 52, s, "#ece6f5", 28, INK, show=show), curve((x - 100, y + 18), (x + 100, y - 18), color=BAD, w=5, show=cross)]
    return out
HOOK25 = [lab(450, 320, "19 · 73 · 307 · 550 · …", 40, INK), lab(450, 420, "digits add to 10", 32, MUTED), lab(450, 560, "how many?", 60, BAD)]

video(id="mcx-25", slug="digit-sum-10-stars-and-bars", title="Digit Sum 10: Stars and Bars", short_id="mcs-25", tool="Stars and bars, minus overflow",
  topic="stars and bars: counting digit strings with a fixed digit sum, then removing the cases where a digit would be 10",
  tags=["counting", "stars and bars", "combinations", "digits", "choose", "complementary counting"],
  lines=[("hook", "Here's a puzzle. How many numbers below one thousand have digits adding to ten? Like nineteen, or seventy three."),
         ("hook_2", "Listing them takes forever. Stars and bars counts them in one line, plus a small fix."),
         ("q", "How many positive integers less than one thousand have digits that add up to ten?"),
         ("strat", "Our tool is stars and bars, minus overflow. Split ten stars into three digits with two bars, then remove the impossible splits."),
         ("k1", "First, key idea one. Write every number with three digits, using leading zeros. Nineteen becomes zero one nine."),
         ("k2", "Next, key idea two. Ten stars and two bars make twelve symbols. Where the bars go decides the three digits."),
         ("k3", "Then, key idea three. A digit can't be ten. So remove any split that puts all ten stars in one group."),
         ("s1", "Okay, step one. Choose two of the twelve places for the bars. Twelve choose two is sixty six."),
         ("s2", "Next, step two. Find the overflow cases. One digit gets all ten stars, and the others get zero."),
         ("s3", "That happens three ways: ten in the hundreds place, the tens place, or the ones place."),
         ("s4", "Then, step three. Sixty six minus three is sixty three numbers."),
         ("why", "So why can't two digits overflow? Each would need ten stars, but there are only ten in total."),
         ("m1", "A common mistake: forgetting the overflow cases. Ten isn't a single digit."),
         ("m2", "Another trap: worrying about leading zeros. Zero one nine is just nineteen, so each number is counted once."),
         ("try", "Now, your turn. How many positive integers less than one thousand have digits that add up to five?"),
         ("pause", PAUSE),
         ("ans1", "Okay, five stars and two bars make seven symbols. Seven choose two is twenty one."),
         ("ans2", "So, no digit can reach ten, and the answer is twenty one."),
         ("recap", "Let's recap. Pad with zeros, count with stars and bars, then subtract any split where a digit overflows."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", diagram=sheet("SPRINT · PROBLEM 25", P25, HOOK25),
               items=[it("hook", "Below 1000, digit sum 10: how many?", "bullet"), it("hook_2", "One line, plus a small fix", "note"), it("strat", "Tool: stars and bars, minus overflow", "good")]),
          dict(from_="k1", section="KEY IDEA", head="10 stars, 2 bars", diagram=sheet("SPRINT · PROBLEM 25", P25, [mline(250, "19 → 019", 0, INK, 38), *stars25((0, 1, 9), 1, 360),
               *stars25((3, 0, 7), 1, 500), mline(640, "10 | 0 | 0 → digit 10?  ✗", 2, BAD, 32)]),
               items=[it("k1", "Pad to 3 digits: 19 → 019", "bullet"), it("k2", "10 stars + 2 bars = 12 symbols", "bullet"), it("k3", "A digit can't be 10", "bullet")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Count, then remove overflow", diagram=sheet("SPRINT · PROBLEM 25", P25, [*stars25((3, 0, 7), None, 290),
               mline(430, "C(12, 2) = 66", 0, INK, 38), *overflow25(1, 2, 540), mline(660, "66 − 3 = 63", 3, GOOD, 44)]),
               items=[it("s1", "Bars in 2 of 12 places: C(12, 2) = 66"), it("s2", "Overflow: one digit gets all 10"), it("s3", "3 ways: hundreds, tens, ones"), it("s4", "66 − 3 = 63", "good"),
                      it("why", "Two digits can't both reach 10", "note")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Keep the overflow splits → 10 isn't a digit", "warn"), it("m2", "✗ Worry about leading zeros → 019 is just 19", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=sheet("YOUR TURN", T25, [*stars25((1, 3, 1), 1, 300), mline(430, "C(7, 2) = 21", 1, INK, 40),
               mline(510, "no overflow (5 < 10)", 2, MUTED, 32), mline(600, "21", 2, GOOD, 48)]),
               items=[it("try", "Digit sum 5, below 1000?", "bullet"), it("ans1", "5 stars + 2 bars: C(7, 2) = 21"), it("ans2", "No overflow → 21", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Pad with zeros · stars and bars · remove overflow", "good")])])

video(id="mcs-25", slug="digit-sum-10-stars-and-bars", short=True, pair="mcx-25", title="Digit Sum 10", tool="Stars and bars, minus overflow",
  topic="how many positive integers below 1000 have digits that add up to 10",
  blurb="Write each as 3 digits (19 → 019) and split 10 stars with 2 bars: C(12, 2) = 66.\nRemove the 3 splits where one digit would be 10: 66 − 3 = 63.\n\n",
  tags=["stars and bars", "combinations", "digits"],
  lines=[("hook", "How many positive integers below one thousand have digits that add up to ten?"),
         ("plan", "Plan: stars and bars, minus overflow."),
         ("s1", "Write each with three digits, and split ten stars into three groups with two bars."),
         ("s2", "Twelve choose two is sixty six ways."),
         ("s3", "But a digit can't be ten. So remove the splits that put all ten stars together."),
         ("pause", "Pause now! How many numbers?"),
         ("answer", "It's sixty three! Three splits overflow, so sixty six minus three."),
         ("cta", CTA_S)],
  scenes=[dict(from_="hook", section="CAN YOU SOLVE IT?", diagram=sheetS("SPRINT · PROBLEM 25", P25, HOOK25),
               items=[it("hook", "Digit sum 10, below 1000?", "bullet"), it("plan", "Stars and bars, minus overflow", "good")]),
          dict(from_="s1", section="STARS AND BARS", pause=True, diagram=sheetS("SPRINT · PROBLEM 25", P25, [*stars25((3, 0, 7), 0, 290),
               mline(430, "C(12, 2) = 66", 1, INK, 38), mline(510, "overflow splits = ?", 2, BAD, 34), *overflow25(4, 4, 590), mline(690, "66 − 3 = 63", 4, GOOD, 44)]),
               items=[it("s1", "Pad · 10 stars, 2 bars"), it("s2", "C(12, 2) = 66"), it("s3", "Remove digit-10 splits"), it("pause", "Pause: how many?", "bullet"), it("answer", "63!", "answer")])])

# =====================================================================
# Set 2 · Batch 6 · Geometry, clocks, mixtures (26-30)
# =====================================================================
def shoelace(pts): return abs(sum(x1 * y2 - x2 * y1 for (x1, y1), (x2, y2) in zip(pts, pts[1:] + pts[:1]))) / 2

# ---------- 26  diamond ring ----------
def diamond(a, b): return [(a, 0), (0, b), (-a, 0), (0, -b)]
check((shoelace(diamond(6, 6)) - shoelace(diamond(3, 3)), shoelace(diamond(4, 2))), (54, 16))
check(sum(1 for i in range(-600, 601) for j in range(-600, 601) if 3 < abs(i / 100) + abs(j / 100) <= 6) / 10 ** 4 - 54 < 0.1, True)
P26 = ["What is the area of the region between the graphs", "of |x| + |y| = 6 and |x| + |y| = 3?"]
P26S = ["What is the area of the region between the graphs of", "|x|\u00a0+\u00a0|y|\u00a0=\u00a06 and |x|\u00a0+\u00a0|y|\u00a0=\u00a03?"]
T26 = ["What is the area of the region enclosed by", "the graph of |x| + 2|y| = 4?"]
def grid26(big=6, small=3, show=None, big_show=None, small_show=None, ring=None, labels=None, cx=450, cy=500, u=34, by=None):
    by = big if by is None else by
    out = [curve((cx - 7 * u, cy), (cx + 7 * u, cy), color=GREY, w=2, show=show), curve((cx, cy - 7 * u), (cx, cy + 7 * u), color=GREY, w=2, show=show),
           lab(cx + 7 * u + 18, cy, "x", 24, MUTED, show=show), lab(cx, cy - 7 * u - 20, "y", 24, MUTED, show=show)]
    P = lambda pts: [(cx + x * u, cy - y * u) for x, y in pts]
    out.append(poly(P(diamond(big, by)), "rgba(52,168,83,.28)" if ring is not None else "rgba(74,127,224,.18)", show=big_show))
    out.append(curve(*P(diamond(big, by) + [(big, 0)]), color=BLUE, w=4, show=big_show))
    if small:
        out.append(poly(P(diamond(small, small)), "#ffffff", show=small_show))
        out.append(curve(*P(diamond(small, small) + [(small, 0)]), color=RED, w=4, show=small_show))
    if labels is not None:
        out += [lab(cx + big * u + 22, cy + 24, str(big), 26, BLUE, show=labels), lab(cx + 18, cy - by * u - 20, str(by), 26, BLUE, show=labels)]
        if small: out += [lab(cx + small * u + 8, cy + 24, str(small), 24, RED, show=labels)]
    return out
HOOK26 = grid26(6, 3, None, None, None) + [lab(450, 760, "area between = ?", 44, BAD)]

video(id="mcx-26", slug="diamond-ring-area-between-two-diamonds", title="Diamond Ring: Area Between Two Diamonds", short_id="mcs-26", tool="Diamond area",
  topic="graphs of |x| + |y| = k are diamonds (tilted squares) with area 2k²; the area between two of them",
  tags=["geometry", "absolute value", "graphing", "area", "coordinate geometry", "rhombus"],
  lines=[("hook", "Here's a puzzle. Two diamonds, one inside the other, drawn by absolute values. What's the area of the ring between them?"),
         ("hook_2", "No counting squares needed. Each diamond is just a square turned on its corner."),
         ("q", "Find the area between two graphs. The first is absolute value of x plus absolute value of y equals six."),
         ("q2", "The second is absolute value of x plus absolute value of y equals three. What's the area of the ring between them?"),
         ("strat", "Our tool is diamond area. A diamond reaching k units from the center has area two k squared."),
         ("k1", "First, key idea one. The graph of absolute value of x plus absolute value of y equals k is a diamond."),
         ("k2", "Next, key idea two. Its corners sit k units from the center, on the axes. So each diagonal is two k long."),
         ("k3", "Then, key idea three. A diamond's area is half the product of its diagonals. Half of two k times two k is two k squared."),
         ("s1", "Okay, step one. The big diamond has k equal to six. Two times thirty six is seventy two."),
         ("s2", "Next, step two. The small diamond has k equal to three. Two times nine is eighteen."),
         ("s3", "Then, step three. Subtract. Seventy two minus eighteen is fifty four."),
         ("why", "Check it. Doubling k makes the diamond four times bigger. Eighteen times four is seventy two."),
         ("m1", "A common mistake: using six as the side length. Six is the distance to a corner, not a side."),
         ("m2", "Another trap: thinking the area halves when k halves. Area scales with the square, so it drops to one fourth."),
         ("try", "Now, your turn. Find the area enclosed by absolute value of x, plus two times absolute value of y, equals four."),
         ("pause", PAUSE),
         ("ans1", "Okay, the corners are at x equals four and y equals two. So the diagonals are eight and four."),
         ("ans2", "So, half of eight times four is sixteen."),
         ("recap", "Let's recap. Absolute value sums make diamonds. Find the corners, then take half the product of the diagonals."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", diagram=sheet("SPRINT · PROBLEM 26", P26, HOOK26),
               items=[it("hook", "Area between two diamonds?", "bullet"), it("hook_2", "Each is a square on its corner", "note"), it("strat", "Tool: diamond area", "good")]),
          dict(from_="k1", section="KEY IDEA", head="Area = 2k²", diagram=sheet("SPRINT · PROBLEM 26", P26, grid26(6, 0, None, 0, None, None, 1) + [
               curve((450 - 6 * 34, 500), (450 + 6 * 34, 500), color=ACC, w=5, show=1), curve((450, 500 - 6 * 34), (450, 500 + 6 * 34), color=ACC, w=5, show=1),
               mline(745, "½ × 2k × 2k = 2k²", 2, GOOD, 34, 520)]),
               items=[it("k1", "|x| + |y| = k → a diamond", "bullet"), it("k2", "Corners k from the center → diagonals 2k", "bullet"), it("k3", "Area = ½ × 2k × 2k = 2k²", "bullet")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Big minus small", diagram=sheet("SPRINT · PROBLEM 26", P26, grid26(6, 3, None, None, 1, 2, None) + [
               mline(260, "big: 2 × 6² = 72", 0, BLUE, 30, 560), mline(300, "small: 2 × 3² = 18", 1, RED, 30, 560), mline(745, "72 − 18 = 54", 2, GOOD, 38, 520)]),
               items=[it("s1", "Big: k = 6 → 2 × 36 = 72"), it("s2", "Small: k = 3 → 2 × 9 = 18"), it("s3", "72 − 18 = 54", "good"), it("why", "Double k → 4 × the area: 18 × 4 = 72 ✓", "note")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ 6 as the side → 6 reaches a corner", "warn"), it("m2", "✗ Half of k → half the area? No: one fourth", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=sheet("YOUR TURN", T26, grid26(4, 0, None, 1, None, None, 1, by=2) + [
               mline(745, "½ × 8 × 4 = 16", 2, GOOD, 38, 520)]),
               items=[it("try", "Area inside |x| + 2|y| = 4?", "bullet"), it("ans1", "Corners (±4, 0), (0, ±2) → diagonals 8 and 4"), it("ans2", "16", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Absolute value sums → diamonds · ½ × diagonal × diagonal", "good")])])

video(id="mcs-26", slug="diamond-ring-area-between-two-diamonds", short=True, pair="mcx-26", title="Diamond Ring", tool="Diamond area",
  topic="the area between the graphs of |x| + |y| = 6 and |x| + |y| = 3",
  blurb="|x| + |y| = k is a diamond with diagonals 2k, so its area is ½ × 2k × 2k = 2k².\nBig: 2 × 36 = 72. Small: 2 × 9 = 18. Ring: 72 − 18 = 54.\n\n",
  tags=["absolute value", "area", "graphing"],
  lines=[("hook", "Here's the question. What's the area between the diamonds where absolute value of x plus absolute value of y equals six, and equals three?"),
         ("plan", "Plan: diamond area."),
         ("s1", "Each graph is a diamond with corners k units from the center."),
         ("s2", "Its diagonals are two k long, so its area is two k squared."),
         ("s3", "Find both areas, then subtract."),
         ("pause", "Pause now! What's the area of the ring?"),
         ("answer", "It's fifty four! Seventy two minus eighteen."),
         ("cta", CTA_S2)],
  scenes=[dict(from_="hook", section="CAN YOU SOLVE IT?", diagram=sheetS("SPRINT · PROBLEM 26", P26S, HOOK26),
               items=[it("hook", "Area between the diamonds?", "bullet"), it("plan", "Diamond area", "good")]),
          dict(from_="s1", section="DIAMOND AREA", pause=True, diagram=sheetS("SPRINT · PROBLEM 26", P26S, grid26(6, 3, None, None, None, 4, 0, cy=470, u=28) + [
               mline(720, "area = 2k² · big ? small ?", 1, BAD, 34), mline(790, "72 − 18 = 54", 4, GOOD, 40)], h=H_ + 60),
               items=[it("s1", "Corners k from the center"), it("s2", "Area = 2k²"), it("s3", "Big − small"), it("pause", "Pause: the ring's area?", "bullet"), it("answer", "54!", "answer")])])

# ---------- 27  rectangle from diagonal and perimeter ----------
def rect_area(diag, per):
    return [a * b for a in range(1, per) for b in range(a, per) if 2 * (a + b) == per and a * a + b * b == diag * diag]
check((rect_area(25, 62), rect_area(10, 28)), ([168], [48])); check((31 ** 2, 31 ** 2 - 625, 14 ** 2 - 100), (961, 336, 96))
P27 = ["A rectangle has a diagonal of length 25 and a", "perimeter of 62. What is its area?"]
T27 = ["A rectangle has a diagonal of length 10 and a", "perimeter of 28. What is its area?"]
def rect27(d="25", show=None, x0=110, y0=260, w=420, h=150):
    return [rect(x0, y0, w, h, None, "rgba(74,127,224,.12)", stroke=BLUE, show=show), curve((x0, y0 + h), (x0 + w, y0), color=ACC, w=5, show=show),
            lab(x0 + w / 2, y0 + h + 30, "a", 32, INK, show=show), lab(x0 - 26, y0 + h / 2, "b", 32, INK, show=show), lab(x0 + w / 2 + 20, y0 + h / 2 - 30, d, 32, ACC, show=show)]
HOOK27 = rect27("25") + [lab(450, 520, "perimeter 62", 34, MUTED), lab(450, 640, "area = ?", 56, BAD)]

video(id="mcx-27", slug="rectangle-from-diagonal-and-perimeter", title="Rectangle from Diagonal and Perimeter", short_id="mcs-27", tool="Square the sum",
  topic="finding ab from a + b and a² + b² using (a + b)² = a² + b² + 2ab, without solving for the sides",
  tags=["algebra", "geometry", "rectangles", "Pythagorean theorem", "identities", "area"],
  lines=[("hook", "A rectangle's diagonal is twenty five, and its perimeter is sixty two. Can you find the area without finding the sides?"),
         ("hook_2", "You could solve for each side. But one squaring trick hands you the area directly."),
         ("q", "A rectangle has a diagonal of length twenty five and a perimeter of sixty two. What is its area?"),
         ("strat", "Our tool is square the sum. Squaring a plus b creates exactly the product we need."),
         ("k1", "First, key idea one. Call the sides a and b. Half the perimeter gives a plus b equals thirty one."),
         ("k2", "Next, key idea two. The diagonal makes a right triangle. So a squared plus b squared equals six hundred and twenty five."),
         ("k3", "Then, key idea three. The square of a plus b equals a squared plus b squared, plus two a b."),
         ("s1", "Okay, step one. Thirty one squared is nine hundred and sixty one."),
         ("s2", "Next, step two. So nine hundred and sixty one equals six hundred and twenty five, plus two a b."),
         ("s3", "Subtract. Two a b is three hundred and thirty six."),
         ("s4", "Then, step three. Divide by two. The area, a times b, is one hundred sixty eight."),
         ("why", "Check it. The sides are seven and twenty four. Seven times twenty four is one hundred sixty eight."),
         ("m1", "A common mistake: using sixty two as a plus b. The perimeter counts each side twice, so a plus b is thirty one."),
         ("m2", "Another trap: solving for the sides first. It works, but it's slower, and the question only asks for the area."),
         ("try", "Now, your turn. A rectangle has a diagonal of ten and a perimeter of twenty eight. What is its area?"),
         ("pause", PAUSE),
         ("ans1", "Okay, a plus b is fourteen, and fourteen squared is one hundred ninety six. Subtract one hundred to get ninety six."),
         ("ans2", "So, two a b is ninety six, and the area is forty eight."),
         ("recap", "Let's recap. Get a plus b and a squared plus b squared. Square the sum, and the leftover is twice the area."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", diagram=sheet("SPRINT · PROBLEM 27", P27, HOOK27),
               items=[it("hook", "Diagonal 25, perimeter 62: area?", "bullet"), it("hook_2", "No need for the sides", "note"), it("strat", "Tool: square the sum", "good")]),
          dict(from_="k1", section="KEY IDEA", head="(a + b)² = a² + b² + 2ab", diagram=sheet("SPRINT · PROBLEM 27", P27, rect27("25") + [
               mline(500, "a + b = 31", 0, INK, 38), mline(570, "a² + b² = 625", 1, INK, 38), mline(650, "(a + b)² = a² + b² + 2ab", 2, ACC, 36)]),
               items=[it("k1", "Half the perimeter: a + b = 31", "bullet"), it("k2", "Diagonal: a² + b² = 625", "bullet"), it("k3", "(a + b)² = a² + b² + 2ab", "bullet")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Square the sum", diagram=sheet("SPRINT · PROBLEM 27", P27, [mline(260, "31² = 961", 0, INK, 40),
               mline(350, "961 = 625 + 2ab", 1, ACC, 40), mline(440, "2ab = 336", 2, INK, 40), mline(540, "ab = 168", 3, GOOD, 48), mline(640, "(7 × 24 = 168 · 7² + 24² = 625)", 4, MUTED, 28)]),
               items=[it("s1", "31² = 961"), it("s2", "961 = 625 + 2ab"), it("s3", "2ab = 336"), it("s4", "Area ab = 168", "good"), it("why", "Sides 7 and 24 → 7 × 24 = 168 ✓", "note")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ a + b = 62 → the perimeter counts each side twice", "warn"), it("m2", "✗ Solve for the sides first → slower, not needed", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=sheet("YOUR TURN", T27, [mline(270, "a + b = 14 · a² + b² = 100", 1, INK, 34),
               mline(360, "196 = 100 + 2ab → 2ab = 96", 1, ACC, 34), mline(460, "area = 48", 2, GOOD, 48)]),
               items=[it("try", "Diagonal 10, perimeter 28: area?", "bullet"), it("ans1", "14² = 196 → 196 − 100 = 96"), it("ans2", "2ab = 96 → 48", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "a + b and a² + b² · square the sum · leftover = 2 × area", "good")])])

video(id="mcs-27", slug="rectangle-from-diagonal-and-perimeter", short=True, pair="mcx-27", title="Rectangle from Diagonal and Perimeter", tool="Square the sum",
  topic="the area of a rectangle with diagonal 25 and perimeter 62",
  blurb="a + b = 31 and a² + b² = 625. Square the sum: 961 = 625 + 2ab, so 2ab = 336.\nThe area ab = 168 (the sides are 7 and 24, but you never need them).\n\n",
  tags=["algebra", "rectangles", "Pythagorean theorem"],
  lines=[("hook", "A rectangle has a diagonal of twenty five and a perimeter of sixty two. What's its area?"),
         ("plan", "Plan: square the sum."),
         ("s1", "The sides add to thirty one, and their squares add to six hundred and twenty five."),
         ("s2", "Square the sum. Thirty one squared is nine hundred and sixty one."),
         ("s3", "That equals the squares, plus two times the area."),
         ("pause", "Pause now! What's the area?"),
         ("answer", "It's one hundred sixty eight! The difference is three hundred and thirty six, and half of that is the area."),
         ("cta", CTA_S3)],
  scenes=[dict(from_="hook", section="CAN YOU SOLVE IT?", diagram=sheetS("SPRINT · PROBLEM 27", P27, HOOK27),
               items=[it("hook", "Diagonal 25, perimeter 62: area?", "bullet"), it("plan", "Square the sum", "good")]),
          dict(from_="s1", section="SQUARE THE SUM", pause=True, diagram=sheetS("SPRINT · PROBLEM 27", P27, [mline(260, "a + b = 31 · a² + b² = 625", 0, INK, 34),
               mline(350, "31² = 961", 1, INK, 40), mline(440, "961 = 625 + 2ab", 2, ACC, 40), mline(530, "area = ?", 2, BAD, 40), mline(630, "2ab = 336 → ab = 168", 4, GOOD, 40)]),
               items=[it("s1", "a + b = 31 · a² + b² = 625"), it("s2", "31² = 961"), it("s3", "961 = 625 + 2ab"), it("pause", "Pause: the area?", "bullet"), it("answer", "168!", "answer")])])

# ---------- 28  incircle of a right triangle ----------
def inradius(a, b, c): s = Fr(a + b + c, 2); return Fr(a * b, 2) / s
check((inradius(9, 12, 15), inradius(5, 12, 13), Fr(9 + 12 - 15, 2), Fr(5 + 12 - 13, 2)), (3, 2, 3, 2)); check(9 * 9 + 12 * 12, 225)
P28 = ["A circle is inscribed in a right triangle", "with sides 9, 12 and 15. What is the", "radius of the circle?"]
T28 = ["A circle is inscribed in a right triangle", "with sides 5, 12 and 13. What is its radius?"]
def tri28(a=9, b=12, r=3, show=None, circle=None, split=None, radii=None, u=34, x0=120, y0=740):
    A, B, C = (x0, y0 - a * u), (x0 + b * u, y0), (x0, y0)
    I = (x0 + r * u, y0 - r * u)
    out = [poly([A, B, C], "rgba(74,127,224,.10)", show=show), curve(A, B, C, A, color=BLUE, w=4, show=show),
           lab(x0 - 28, y0 - a * u / 2, str(a), 30, INK, show=show), lab(x0 + b * u / 2, y0 + 30, str(b), 30, INK, show=show),
           lab(x0 + b * u / 2 + 30, y0 - a * u / 2 - 20, str(int((a * a + b * b) ** 0.5)), 30, INK, show=show),
           circ(*I, r * u, "rgba(242,183,5,.20)", stroke=GOLD, lw=4, show=circle), circ(*I, 6, INK, show=circle)]
    if split is not None: out += [curve(I, P, color=ACC, w=3, dash=[8, 6], show=split) for P in (A, B, C)]
    if radii is not None:
        h = math.hypot(b, a); foot = (I[0] + r * u * a / h, I[1] - r * u * b / h)
        out += [curve(I, (I[0], y0), color=BAD, w=4, show=radii), curve(I, (x0, I[1]), color=BAD, w=4, show=radii), curve(I, foot, color=BAD, w=4, show=radii),
                lab(I[0] + 16, (I[1] + y0) / 2, "r", 28, BAD, "left", show=radii)]
    return out
HOOK28 = tri28(9, 12, 3, None, None) + [lab(680, 450, "r = ?", 60, BAD)]

video(id="mcx-28", slug="circle-inside-a-right-triangle", title="Circle Inside a Right Triangle", short_id="mcs-28", tool="Area two ways",
  topic="the inradius of a right triangle: area = r × semiperimeter, plus the shortcut r = (a + b − c)/2",
  tags=["geometry", "incircle", "inscribed circle", "right triangles", "area", "radius"],
  lines=[("hook", "A circle fits snugly inside a right triangle with sides nine, twelve, and fifteen. What's its radius?"),
         ("hook_2", "No ruler needed. Just compute the triangle's area in two different ways."),
         ("q", "A circle is inscribed in a right triangle with sides nine, twelve, and fifteen. What is the radius of the circle?"),
         ("strat", "Our tool is area two ways. Find the area with the legs, then again using the radius, and set them equal."),
         ("k1", "First, key idea one. The legs are nine and twelve, so the area is half of nine times twelve, fifty four."),
         ("k2", "Next, key idea two. Draw lines from the center to the three corners. That makes three smaller triangles."),
         ("k3", "Then, key idea three. Each small triangle has height r, the radius, and one side of the big triangle as its base."),
         ("s1", "Okay, step one. The three areas add to half of r, times nine plus twelve plus fifteen."),
         ("s2", "That's half of r times thirty six, or eighteen r."),
         ("s3", "Next, step two. Set eighteen r equal to fifty four."),
         ("s4", "Then, step three. Divide. The radius is three."),
         ("why", "Here's a shortcut for right triangles. Add the legs, subtract the long side, and halve it. That gives three again."),
         ("m1", "A common mistake: using the full perimeter instead of half. That gives a radius of one and a half."),
         ("m2", "Another trap: trying to measure the circle directly. The radius is the height of all three small triangles."),
         ("try", "Now, your turn. Find the radius of the circle inscribed in a five, twelve, thirteen right triangle."),
         ("pause", PAUSE),
         ("ans1", "Okay, the area is thirty, and half the perimeter is fifteen. So fifteen r equals thirty."),
         ("ans2", "So, the radius is two."),
         ("recap", "Let's recap. Find the area from the legs, write it again as the radius times half the perimeter, and solve."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", diagram=sheet("SPRINT · PROBLEM 28", P28, HOOK28),
               items=[it("hook", "Circle inside a 9-12-15 triangle: radius?", "bullet"), it("hook_2", "Area, two ways", "note"), it("strat", "Tool: area two ways", "good")]),
          dict(from_="k1", section="KEY IDEA", head="Three triangles, height r", diagram=sheet("SPRINT · PROBLEM 28", P28, tri28(9, 12, 3, None, None, 1, 2) + [
               mline(330, "area = ½ × 9 × 12 = 54", 0, INK, 32, 470)]),
               items=[it("k1", "Area = ½ × 9 × 12 = 54", "bullet"), it("k2", "Center to corners → 3 triangles", "bullet"), it("k3", "Each has height r", "bullet")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Set the areas equal", diagram=sheet("SPRINT · PROBLEM 28", P28, tri28(9, 12, 3, None, 3, None, None) + [
               mline(330, "½ r (9 + 12 + 15)", 0, INK, 36, 470), mline(400, "= 18r", 1, ACC, 38, 470), mline(470, "18r = 54", 2, INK, 38, 470), mline(550, "r = 3", 3, GOOD, 48, 470)]),
               items=[it("s1", "½ × r × (9 + 12 + 15)"), it("s2", "= 18r"), it("s3", "18r = 54"), it("s4", "r = 3", "good"), it("why", "Shortcut: (9 + 12 − 15) ÷ 2 = 3 ✓", "note")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Full perimeter → r = 1.5", "warn"), it("m2", "✗ Measure the circle → r is each small triangle's height", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=sheet("YOUR TURN", T28, tri28(5, 12, 2, None, 2, None, None, 38, 120, 740) + [
               mline(340, "area = 30", 1, INK, 36, 500), mline(400, "half perimeter = 15", 1, INK, 32, 500), mline(470, "15r = 30 → r = 2", 1, ACC, 36, 500)]),
               items=[it("try", "Radius inside 5-12-13?", "bullet"), it("ans1", "Area 30 · half perimeter 15 → 15r = 30"), it("ans2", "2", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Area from the legs = r × half the perimeter", "good")])])

video(id="mcs-28", slug="circle-inside-a-right-triangle", short=True, pair="mcx-28", title="Circle Inside a Right Triangle", tool="Area two ways",
  topic="the radius of the circle inscribed in a 9-12-15 right triangle",
  blurb="Area from the legs: ½ × 9 × 12 = 54. Split from the center into 3 triangles of height r:\nr × (9 + 12 + 15) ÷ 2 = 18r. 18r = 54, so r = 3.\n\n",
  tags=["incircle", "right triangles", "area"],
  lines=[("hook", "A circle fits inside a right triangle with sides nine, twelve, and fifteen. What's its radius?"),
         ("plan", "Plan: area two ways."),
         ("s1", "From the legs, the area is fifty four."),
         ("s2", "Split it from the center into three triangles, each with height r."),
         ("s3", "Together, that's r times half the perimeter, eighteen r."),
         ("pause", "Pause now! What's the radius?"),
         ("answer", "It's three! Eighteen r equals fifty four."),
         ("cta", CTA_S)],
  scenes=[dict(from_="hook", section="CAN YOU SOLVE IT?", diagram=sheetS("SPRINT · PROBLEM 28", P28, HOOK28),
               items=[it("hook", "Radius of the circle?", "bullet"), it("plan", "Area two ways", "good")]),
          dict(from_="s1", section="AREA TWO WAYS", pause=True, diagram=sheetS("SPRINT · PROBLEM 28", P28, tri28(9, 12, 3, None, None, 1, 1) + [
               mline(330, "area = 54", 0, INK, 38, 470), mline(400, "= 18r", 2, ACC, 38, 470), mline(470, "r = ?", 2, BAD, 44, 470), mline(550, "r = 3", 4, GOOD, 48, 470)]),
               items=[it("s1", "Area = 54"), it("s2", "3 triangles, height r"), it("s3", "Total = 18r"), it("pause", "Pause: the radius?", "bullet"), it("answer", "3!", "answer")])])

# ---------- 29  clock hands after 3:00 ----------
def meet(h): return Fr(30 * h, Fr(11, 2))
check((meet(3), meet(4)), (Fr(180, 11), Fr(240, 11))); check((divmod(180, 11), divmod(240, 11)), ((16, 4), (21, 9)))
check((Fr(90 + Fr(1, 2) * Fr(180, 11)) == 6 * Fr(180, 11)), True)
P29 = ["After 3:00, how many minutes pass before", "the hour and minute hands first point in", "the same direction?"]
T29 = ["After 4:00, how many minutes pass before", "the hour and minute hands first point in", "the same direction?"]
def hand(cx, cy, deg, L): t = math.radians(deg); return (cx + L * math.sin(t), cy - L * math.cos(t))
def clock29(h=3, times=(0, 8, None), shows=(None, 1, 2), cx=300, cy=470, R=170):
    """times: minutes after h:00 for each frame; None = the meeting time. Each frame shows at its index and hides at the next."""
    t_meet = float(meet(h))
    out = [circ(cx, cy, R, "#ffffff", stroke=INK, lw=5)]
    out += [lab(*hand(cx, cy, 30 * k, R - 26), str(k if k else 12), 24, MUTED) for k in range(12)]
    for i, t in enumerate(times):
        t = t_meet if t is None else t; hd, md = 30 * h + 0.5 * t, 6 * t
        sh, hi = shows[i], (shows[i + 1] if i + 1 < len(shows) else None)
        gap = (hd - md) % 360
        out += [curve((cx, cy), hand(cx, cy, md, R - 30), color=BLUE, w=6, show=sh, hide=hi), curve((cx, cy), hand(cx, cy, hd, R - 70), color=RED, w=11, show=sh, hide=hi)]
        if gap > 1:
            arc = [hand(cx, cy, md + gap * k / 12, R - 50) for k in range(13)]
            out += [curve(*arc, color=GOLD, w=5, show=sh, hide=hi), lab(cx, cy + R + 40, f"{h}:{int(t):02d} · gap {gap:g}°", 28, "#b58a00", show=sh, hide=hi)]
        else: out.append(lab(cx, cy + R + 40, "together!", 30, GOOD, show=sh, hide=hi))
    out.append(circ(cx, cy, 10, INK))
    return out
HOOK29 = clock29(3, (0,), (None,)) + [lab(700, 420, "catch up", 34, MUTED), lab(700, 480, "when?", 52, BAD)]

video(id="mcx-29", slug="when-do-the-clock-hands-meet-after-3", title="When Do the Clock Hands Meet After 3:00?", short_id="mcs-29", tool="Relative speed",
  topic="clock-hand problems as a chase: the minute hand gains 5.5° per minute on the hour hand",
  tags=["clock problems", "relative speed", "angles", "rates", "fractions", "word problems"],
  lines=[("hook", "It's three o'clock. The minute hand starts chasing the hour hand. When does it catch up?"),
         ("hook_2", "It's not at three fifteen. The hour hand keeps moving too, so it takes a little longer."),
         ("q", "After three o'clock, how many minutes pass before the hour and minute hands first point the same way?"),
         ("strat", "Our tool is relative speed. Treat it like a chase, and divide the gap by how fast it closes."),
         ("k1", "First, key idea one. The minute hand goes all the way around in sixty minutes. That's six degrees per minute."),
         ("k2", "Next, key idea two. The hour hand moves thirty degrees per hour. That's half a degree per minute."),
         ("k3", "Then, key idea three. So the minute hand gains five and a half degrees every minute."),
         ("s1", "Okay, step one. At three o'clock, the hands are ninety degrees apart."),
         ("s2", "Next, step two. Divide the gap by the closing speed. Ninety divided by five and a half."),
         ("s3", "That's ninety times two, over eleven, which is one hundred eighty over eleven."),
         ("s4", "Then, step three. One hundred eighty over eleven is sixteen and four elevenths minutes after three."),
         ("why", "Check it. The hour hand moves a little over eight degrees, and the minute hand moves ninety more than that."),
         ("m1", "A common mistake: saying three fifteen. By then, the hour hand has already moved past the three."),
         ("m2", "Another trap: using six degrees as the closing speed. You must subtract the hour hand's half degree."),
         ("try", "Now, your turn. After four o'clock, how many minutes pass before the hands first point the same way?"),
         ("pause", PAUSE),
         ("ans1", "Okay, at four o'clock the gap is one hundred twenty degrees. Divide by five and a half."),
         ("ans2", "So, it's two hundred forty over eleven, which is twenty one and nine elevenths minutes."),
         ("recap", "Let's recap. Find each hand's speed, subtract to get the closing speed, then divide the starting gap by it."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", diagram=sheet("SPRINT · PROBLEM 29", P29, HOOK29),
               items=[it("hook", "After 3:00: when do the hands meet?", "bullet"), it("hook_2", "Not 3:15: the hour hand moves too", "note"), it("strat", "Tool: relative speed", "good")]),
          dict(from_="k1", section="KEY IDEA", head="A chase at 5.5° per minute", diagram=sheet("SPRINT · PROBLEM 29", P29, clock29(3, (0,), (None,)) + [
               mline(330, "minute: 6° per min", 0, BLUE, 30, 520), mline(400, "hour: 0.5° per min", 1, RED, 30, 520), mline(480, "gain: 5.5° per min", 2, GOOD, 32, 520)]),
               items=[it("k1", "Minute hand: 360° ÷ 60 = 6° per min", "bullet"), it("k2", "Hour hand: 30° ÷ 60 = 0.5° per min", "bullet"), it("k3", "Gap closes 5.5° per min", "bullet")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Gap ÷ closing speed", diagram=sheet("SPRINT · PROBLEM 29", P29, clock29(3, (0, 8, None), (None, 1, 3)) + [
               mline(330, "90 ÷ 5.5", 1, INK, 34, 520), mline(400, "= 180/11", 2, ACC, 34, 520), mline(480, "= 16 4/11 min", 3, GOOD, 38, 520)]),
               items=[it("s1", "At 3:00 the gap is 90°"), it("s2", "90 ÷ 5.5"), it("s3", "= 180/11"), it("s4", "16 4/11 minutes after 3", "good"),
                      it("why", "Hour moves 8 2/11° · minute moves 98 2/11° ✓", "note")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ 3:15 → the hour hand has moved past the 3", "warn"), it("m2", "✗ Closing speed 6° → subtract 0.5°", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=sheet("YOUR TURN", T29, clock29(4, (0, None), (None, 1)) + [
               mline(330, "120 ÷ 5.5", 1, INK, 34, 520), mline(400, "= 240/11", 1, ACC, 34, 520), mline(480, "= 21 9/11 min", 2, GOOD, 38, 520)]),
               items=[it("try", "After 4:00: when do they meet?", "bullet"), it("ans1", "Gap 120° ÷ 5.5"), it("ans2", "240/11 = 21 9/11 minutes", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Each hand's speed · subtract · starting gap ÷ closing speed", "good")])])

video(id="mcs-29", slug="when-do-the-clock-hands-meet-after-3", short=True, pair="mcx-29", title="Clock Hands Meet After 3:00", tool="Relative speed",
  topic="when the hour and minute hands first meet after 3:00",
  blurb="The minute hand moves 6° per minute and the hour hand 0.5°, so the 90° gap at 3:00 closes at 5.5° per minute.\n90 ÷ 5.5 = 180/11 = 16 4/11 minutes after 3.\n\n",
  tags=["clock problems", "relative speed", "angles"],
  lines=[("hook", "After three o'clock, when do the hour and minute hands first meet?"),
         ("plan", "Plan: relative speed."),
         ("s1", "The minute hand moves six degrees per minute, and the hour hand moves half a degree."),
         ("s2", "So the gap closes five and a half degrees every minute."),
         ("s3", "At three o'clock, the gap is ninety degrees."),
         ("pause", "Pause now! How many minutes after three?"),
         ("answer", "It's sixteen and four elevenths minutes! Ninety divided by five and a half."),
         ("cta", CTA_S2)],
  scenes=[dict(from_="hook", section="CAN YOU SOLVE IT?", diagram=sheetS("SPRINT · PROBLEM 29", P29, HOOK29),
               items=[it("hook", "When do the hands meet after 3:00?", "bullet"), it("plan", "Relative speed", "good")]),
          dict(from_="s1", section="RELATIVE SPEED", pause=True, diagram=sheetS("SPRINT · PROBLEM 29", P29, clock29(3, (0, 8, None), (None, 1, 4)) + [
               mline(330, "6° − 0.5° = 5.5° per min", 1, ACC, 28, 500), mline(400, "gap at 3:00: 90°", 2, INK, 30, 500), mline(470, "minutes = ?", 2, BAD, 34, 500),
               mline(550, "90 ÷ 5.5 = 16 4/11", 4, GOOD, 32, 500)]),
               items=[it("s1", "6° vs 0.5° per minute"), it("s2", "Gap closes 5.5° per minute"), it("s3", "Starting gap: 90°"), it("pause", "Pause: how many minutes?", "bullet"),
                      it("answer", "16 4/11 minutes!", "answer")])])

# ---------- 30  acid mixture ----------
check(next(x for x in range(1, 100) if Fr(6 + x) == Fr(1, 2) * (20 + x)), 8); check(next(x for x in range(1, 100) if Fr(4) == Fr(1, 4) * (10 + x)), 6)
check((Fr(30, 100) * 20, Fr(40, 100) * 10, Fr(14, 28)), (6, 4, Fr(1, 2)))
P30 = ["20 liters of a 30% acid solution are mixed", "with pure acid to make a 50% acid solution.", "How many liters of pure acid are added?"]
T30 = ["How many liters of water must be added to", "10 liters of a 40% acid solution to make", "a 25% solution?"]
def beaker(x, total, acid, show=None, label=None, top_txt=None, y_bot=700, k=12, w=150, acid_txt=None, hide=None):
    h, a = total * k, acid * k
    out = [rect(x, y_bot - h, w, h, None, "rgba(74,127,224,.10)", stroke=BLUE, show=show, hide=hide), rect(x, y_bot - a, w, a, acid_txt, "rgba(224,90,79,.45)", 26, INK, show=show, hide=hide)]
    if top_txt: out.append(lab(x + w / 2, y_bot - h - 26, top_txt, 28, INK, show=show, hide=hide))
    if label: out.append(lab(x + w / 2, y_bot + 30, label, 26, MUTED, show=show, hide=hide))
    return out
HOOK30 = beaker(150, 20, 6, None, "30% acid", "20 L", acid_txt="6 L") + [lab(520, 520, "+ pure acid", 36, BAD), lab(520, 600, "→ 50% ?", 42, BAD)]

video(id="mcx-30", slug="acid-mixture-how-much-pure-acid", title="Acid Mixture: How Much Pure Acid?", short_id="mcs-30", tool="Track the pure part",
  topic="mixture problems: track the amount of the pure ingredient before and after, then set up one equation",
  tags=["mixtures", "percent", "algebra", "equations", "word problems", "ratios"],
  lines=[("hook", "Here's the question. Start with twenty liters of thirty percent acid. How much pure acid do you add to make it fifty percent?"),
         ("hook_2", "The percents change, but one thing is easy to track: the amount of pure acid."),
         ("q", "Twenty liters of thirty percent acid are mixed with pure acid to make a fifty percent solution. How many liters are added?"),
         ("strat", "Our tool is track the pure part. Count the liters of pure acid before and after, then write one equation."),
         ("k1", "First, key idea one. Thirty percent of twenty liters is six liters of pure acid."),
         ("k2", "Next, key idea two. Adding x liters of pure acid adds x to the acid, and x to the total."),
         ("k3", "Then, key idea three. At the end, the acid must be half of the total."),
         ("s1", "Okay, step one. The acid becomes six plus x. The total becomes twenty plus x."),
         ("s2", "Next, step two. Set six plus x equal to half of twenty plus x."),
         ("s3", "Double both sides. Twelve plus two x equals twenty plus x."),
         ("s4", "Then, step three. Subtract. x equals eight liters."),
         ("why", "Check it. Fourteen liters of acid in twenty eight liters total is exactly half."),
         ("m1", "A common mistake: averaging the percents. Thirty and one hundred only average to fifty with equal amounts."),
         ("m2", "Another trap: forgetting that the total grows too. The new acid adds to both the acid and the total."),
         ("try", "Now, your turn. How much water do you add to ten liters of forty percent acid to make it twenty five percent?"),
         ("pause", PAUSE),
         ("ans1", "Okay, water adds no acid, so there are still four liters of acid. Four equals one fourth of ten plus x."),
         ("ans2", "So, ten plus x is sixteen, and x is six liters of water."),
         ("recap", "Let's recap. Track the pure part before and after, and set it equal to the target percent of the new total."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", diagram=sheet("SPRINT · PROBLEM 30", P30, HOOK30),
               items=[it("hook", "30% → 50%: how much pure acid?", "bullet"), it("hook_2", "Track the acid itself", "note"), it("strat", "Tool: track the pure part", "good")]),
          dict(from_="k1", section="KEY IDEA", head="Follow the acid", diagram=sheet("SPRINT · PROBLEM 30", P30, beaker(150, 20, 6, None, "before", "20 L", acid_txt="6 L") + [
               lab(450, 520, "+ x L pure", 32, BAD, show=1), *beaker(600, 28, 14, 2, "after: half acid", "20 + x", acid_txt="6 + x")]),
               items=[it("k1", "30% of 20 L = 6 L acid", "bullet"), it("k2", "+ x L pure → acid + x, total + x", "bullet"), it("k3", "Goal: acid = ½ of the total", "bullet")]),
          dict(from_="s1", section="WORKED SOLUTION", head="One equation", diagram=sheet("SPRINT · PROBLEM 30", P30, [mline(300, "acid 6 + x · total 20 + x", 0, INK, 34),
               mline(380, "6 + x = ½(20 + x)", 1, ACC, 40), mline(460, "12 + 2x = 20 + x", 2, INK, 40), mline(560, "x = 8 L", 3, GOOD, 50), mline(650, "14 L of 28 L = 50% ✓", 4, MUTED, 30)]),
               items=[it("s1", "Acid 6 + x · total 20 + x"), it("s2", "6 + x = ½(20 + x)"), it("s3", "12 + 2x = 20 + x"), it("s4", "x = 8 liters", "good"), it("why", "14 of 28 = half ✓", "note")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Average the percents → only for equal amounts", "warn"), it("m2", "✗ Forget the total grows → x goes in both", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=sheet("YOUR TURN", T30, [mline(290, "acid stays 4 L", 1, INK, 36), mline(370, "4 = ¼(10 + x)", 1, ACC, 40),
               mline(460, "10 + x = 16", 2, INK, 40), mline(560, "x = 6 L of water", 2, GOOD, 44)]),
               items=[it("try", "Water to dilute 10 L of 40% to 25%?", "bullet"), it("ans1", "Acid 4 L · 4 = ¼(10 + x)"), it("ans2", "6 liters", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Track the pure part · before and after · = target % of the new total", "good")])])

video(id="mcs-30", slug="acid-mixture-how-much-pure-acid", short=True, pair="mcx-30", title="Acid Mixture", tool="Track the pure part",
  topic="how much pure acid turns 20 liters of 30% acid into 50% acid",
  blurb="20 L of 30% acid holds 6 L of acid. Add x L of pure acid: 6 + x = ½(20 + x).\nSo 12 + 2x = 20 + x and x = 8 L (14 L of acid in 28 L).\n\n",
  tags=["mixtures", "percent", "equations"],
  lines=[("hook", "Here's the question. Start with twenty liters of thirty percent acid. How much pure acid makes it fifty percent?"),
         ("plan", "Plan: track the pure part."),
         ("s1", "Right now, there are six liters of pure acid."),
         ("s2", "Add x liters of pure acid. Now it's six plus x, out of twenty plus x."),
         ("s3", "Set the acid equal to half of the total."),
         ("pause", "Pause now! How many liters of pure acid?"),
         ("answer", "It's eight liters! Then fourteen out of twenty eight is exactly half."),
         ("cta", CTA_S3)],
  scenes=[dict(from_="hook", section="CAN YOU SOLVE IT?", diagram=sheetS("SPRINT · PROBLEM 30", P30, HOOK30),
               items=[it("hook", "30% → 50%: how much pure acid?", "bullet"), it("plan", "Track the pure part", "good")]),
          dict(from_="s1", section="TRACK THE PURE PART", pause=True, diagram=sheetS("SPRINT · PROBLEM 30", P30, [mline(280, "acid now: 6 L", 0, INK, 38),
               mline(360, "6 + x out of 20 + x", 1, ACC, 38), mline(450, "6 + x = ½(20 + x)", 2, INK, 40), mline(540, "x = ?", 2, BAD, 44), mline(640, "x = 8 L", 4, GOOD, 48)]),
               items=[it("s1", "6 L of acid now"), it("s2", "6 + x out of 20 + x"), it("s3", "Acid = ½ of the total"), it("pause", "Pause: how many liters?", "bullet"), it("answer", "8 L!", "answer")])])

# ---------- writer ----------
HEAD_P = HEAD.replace("aspect-ratio: 16 / 9", "aspect-ratio: 9 / 16").replace('width="1920" height="1080"', 'width="1080" height="1920"') \
    .replace("canvas {{ width: 100vw; max-height: 100vh;", "canvas {{ height: 100vh; max-width: 100vw;").replace("body.render canvas {{ width: 1920px; max-height: none; }}", "body.render canvas {{ width: 1080px; height: auto; max-width: none; }}")
assert "1080px" in HEAD_P and "9 / 16" in HEAD_P
BYID = lambda i: next(x for x in VIDS if x["id"] == i)
SUFX, SUFS = " | MATHCOUNTS-style Sprint Problem", " | MATHCOUNTS-style Sprint Problem #Shorts"
def lint(V):
    for i, s in V["lines"]:
        n = len(s.split()); assert n <= 25, (V["id"], i, n, s)
        assert not re.search(r"[0-9%=×÷/<>+&π]", s), (V["id"], i, s)
        assert "ninths" not in s.lower(), (V["id"], i)
    ids = [i for i, _ in V["lines"]]
    if V.get("short"): assert ids[-3:] == ["pause", "answer", "cta"] and ids[:2] == ["hook", "plan"], ids
    else:
        assert ids.index("try") < ids.index("pause") < ids.index("ans1") and ids[-2:] == ["recap", "cta"], ids
        norm = lambda t: re.sub(r"[^a-z]", "", t.lower().replace("100", "one hundred").replace("6", "six").replace("×", " by ").replace("÷", " divided by "))
        assert norm(V["tool"]) in norm(dict(V["lines"])["strat"]), (V["id"], "strat must name the tool")
def write(V):
    lint(V); short = V.get("short")
    d = ROOT / f"{V['id']}-{V['slug']}"; d.mkdir(exist_ok=True)
    ids = [i for i, _ in V["lines"]]; assert len(ids) == len(set(ids)), ids
    after = 4.0 if short else 5.0
    lines = [{"id": i, "text": s} | ({"after": after} if i == "pause" else {}) for i, s in V["lines"]]
    size = [1080, 1920] if short else [1920, 1080]
    (d / "script.json").write_text(json.dumps({"title": V["title"], "size": size, "lead": 0.6, "gap": 0.45 if short else 0.5, "tail": 2.0 if short else 2.5, "lines": lines}, ensure_ascii=False, indent=1))
    scenes = []
    for s in V["scenes"]:
        s = dict(s); s["from"] = s.pop("from_"); assert s["from"] in ids, s["from"]
        for x in s.get("items", []): assert x["at"] in ids, (V["id"], x["at"])
        if "diagram" in s:
            s["diagram"] = {**s["diagram"], "parts": [p for p in s["diagram"]["parts"] if p.get("show") != "x"]}   # "x" = never shown in this scene
            for p in s["diagram"]["parts"]:
                for key in ("show", "hide"):
                    if p.get(key) is not None: assert p[key] < len(s["items"]), (V["id"], s["from"], key, p[key])
        scenes.append(s)
    n = int(V["id"][4:])
    if short:
        tut = BYID(V["pair"])
        les = {"title": V["title"], "tag": f"SPRINT  ·  {V['tool'].upper()}", "portrait": True, "cover": True,
               "cta": {"top": "More free practice", "big": "ALGEBRA ARCADE", "sub": "Free math games in your browser · no sign-up"}, "scenes": scenes}
        title = V["title"] + SUFS
        desc = (f"{FIRST}\nThe problem: {V['topic']}. Tool: {V['tool'].lower()}.\n\n" + V["blurb"] +
                f"Full step-by-step tutorial on the channel: \"{tut['title']}\"\n\n" + AA + NOTAFF + "\n\n" + HELEN + "\n\n#MATHCOUNTS #CompetitionMath #MathShorts #Shorts")
        tags = V["tags"] + ["competition math", "MATHCOUNTS style", "Sprint Round", "middle school math", "math problem", "Shorts"]
    else:
        sh = BYID(V["short_id"])
        les = {"title": V["title"], "tag": f"MATHCOUNTS-STYLE SPRINT  ·  PROBLEM {n}", "cover": True, "badge": f"TOOL: {V['tool']}",
               "cta": {"top": "Watch the one-minute Short · practice free", "big": "ALGEBRA ARCADE", "sub": "Free math games in your browser · no sign-up"}, "scenes": scenes}
        title = V["title"] + SUFX
        desc = (f"{FIRST}\nThis problem: {V['topic']}. Tool: {V['tool'].lower()}.\n\n"
                "CHAPTERS (filled in after rendering)\n\n"
                "The challenge, the key idea, an animated worked solution, common mistakes, and a new problem to try yourself.\n\n"
                f"⚡ The one-minute Short of this problem: \"{sh['title']}\"\n\n" + AA + NOTAFF + "\n\n" + HELEN + "\n\n#MATHCOUNTS #CompetitionMath #MiddleSchoolMath")
        tags = V["tags"] + ["competition math", "MATHCOUNTS style", "Sprint Round", "middle school math", "math problem solving", "step by step", "grades 6 to 8"]
    (d / "lesson.js").write_text("window.LESSON = " + json.dumps(les, ensure_ascii=False, indent=1, default=float) + ";\n")
    (d / "animation.html").write_text((HEAD_P if short else HEAD).format(title=V["title"]))
    y = label(d.name, {"title": title, "description": desc, "tags": tags, "categoryId": "27", "containsSyntheticMedia": True})
    assert y["title"] == title and len(title) <= 100 and "SciOly" not in title, title; check_brackets(y)
    assert y["description"].split("\n")[0] == FIRST and NOTAFF in y["description"] and HELEN in y["description"] and "math/algebra-arcade/" in y["description"]
    assert sum(len(t) + 2 for t in tags) < 500, (V["id"], "tags too long")
    (d / "youtube.json").write_text(json.dumps(y, ensure_ascii=False, indent=2) + "\n")
    return d

if __name__ == "__main__":
    # Folders that already have their final out/<folder>.mp4 are left alone (their youtube.json carries the
    # real chapters); pass --force to rewrite them anyway (then re-run clcx_chapters.py).
    force = "--force" in sys.argv; want = [a for a in sys.argv[1:] if a != "--force"]
    for V in VIDS:
        if want and not any(V["id"].startswith(w) for w in want): continue
        d = ROOT / f"{V['id']}-{V['slug']}"
        if not force and (d / "out" / f"{d.name}.mp4").exists():
            lint(V); print(d.name, "rendered: skipped (use --force)"); continue
        d = write(V); print(d.name, len(V["lines"]), "lines", sum(len(t.split()) for _, t in V["lines"]), "words")
