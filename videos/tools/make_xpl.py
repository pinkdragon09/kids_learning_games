"""Generate landscape step-by-step explainers (videos/xpl-NN-slug/) for packed one-minute Shorts.

Each expands a Short that crammed too much into 60 seconds into a 2-3 minute lesson drawn by
tools/lesson-kit.js. Problem videos open with THE CHALLENGE, then strategy, key concepts and a
worked solution. Concept videos open with WHAT WE'LL LEARN, then key ideas and step-by-step
examples. Both end with common mistakes, a "your turn" pause, a recap and a link to the game.
Every answer is checked below.
usage: make_xpl.py      (then: run_clc.py --pre xpl, clcx_chapters.py xpl)
"""
import json, pathlib
from fractions import Fraction as F
from make_hdx import it, check, wire, lab, rect, arrow, circ, per, punnett, geno, HEAD, INK, MUTED, ACC, GOOD, BAD, SOFT

ROOT = pathlib.Path(__file__).resolve().parent.parent
PAUSE = "Pause the video now and try it yourself!"
EVENTS = {
    "heredity": dict(name="Heredity", tag="HEREDITY", hashtags="#Genetics #Heredity #ScienceOlympiad #Biology",
        cta_line="Want more practice? Try Gene Lab, our free interactive heredity tutorial. The link is in the description!",
        cta={"top": "Practice more Heredity", "big": "GENE LAB", "sub": "Free interactive heredity tutorial · no sign-up"},
        link="🧬 Practice in Gene Lab, a free interactive heredity tutorial (runs in your browser, no sign-up):\nhttps://pinkdragon09.github.io/kids_learning_games/science-olympiad/heredity/",
        tags=["genetics", "heredity", "Science Olympiad", "Division B", "Gene Lab"]),
    "circuit": dict(name="Circuit Lab", tag="CIRCUIT LAB", hashtags="#CircuitLab #ScienceOlympiad #ComputerScience #Electronics",
        cta_line="Want more practice? Play the free Circuit Lab and Logic Lab games. The link is in the description!",
        cta={"top": "Practice more Circuit Lab", "big": "LOGIC LAB", "sub": "Free interactive games · no sign-up"},
        link="🎮 Practice free with interactive games (no sign-up):\nhttps://pinkdragon09.github.io/kids_learning_games/\n\n🔌 Logic Lab, the Circuit Lab digital logic tutorial:\nhttps://pinkdragon09.github.io/kids_learning_games/science-olympiad/circuit-lab/logic-lab.html",
        tags=["Circuit Lab", "Science Olympiad", "Division B", "digital logic", "Logic Lab"]),
    "anatomy": dict(name="Anatomy and Physiology", tag="ANATOMY & PHYSIOLOGY", hashtags="#Anatomy #Physiology #ScienceOlympiad #Biology",
        cta_line="Want more practice? Try Body Lab, our free animated anatomy tutorial. The link is in the description!",
        cta={"top": "Practice more Anatomy", "big": "BODY LAB", "sub": "Free animated anatomy tutorial · no sign-up"},
        link="🫁 Practice in Body Lab, a free animated anatomy tutorial (runs in your browser, no sign-up):\nhttps://pinkdragon09.github.io/kids_learning_games/science-olympiad/anatomy-and-physiology/",
        tags=["anatomy", "physiology", "Science Olympiad", "Division B", "Body Lab"], short_name="A&P"),
    "meteo": dict(name="Meteorology", tag="METEOROLOGY", hashtags="#Meteorology #Weather #ScienceOlympiad #EarthScience",
        cta_line="Ready to practice? Play Storm Spotter Academy, our free weather training game. The link is in the description!",
        cta={"top": "Practice more Meteorology", "big": "STORM SPOTTER ACADEMY", "sub": "Free weather training game · no sign-up"},
        link="⛈️ Practice it in Storm Spotter Academy, a free meteorology training game (runs in your browser, no sign-up):\nhttps://pinkdragon09.github.io/kids_learning_games/science-olympiad/meteorology/",
        tags=["meteorology", "weather", "Science Olympiad", "Division B", "Storm Spotter Academy"]),
    "algebra": dict(name="Algebra", tag="ALGEBRA", hashtags="#Algebra #Math #Equations #MathHelp",
        cta_line="Want more practice? Play Algebra Arcade, our free equation game. The link is in the description!",
        cta={"top": "Practice more Algebra", "big": "ALGEBRA ARCADE", "sub": "Free equation game · no sign-up"},
        link="🎮 Practice in Algebra Arcade, a free equation game (runs in your browser, no sign-up):\nhttps://pinkdragon09.github.io/kids_learning_games/math/algebra-arcade/",
        tags=["algebra", "math", "equations", "pre-algebra", "Algebra Arcade"],
        desc_head="Pre-algebra", suffixes=(" | Pre-Algebra", " | Algebra"), disclaimer="Original practice problem written for this channel."),
}
LESSONS = []
def lesson(**d): LESSONS.append(d); return d
PURPLE, WHITE_, GREEN_, YEL = "#c9a6ec", "#ffffff", "#a6d36a", "#f6e27a"

# =====================================================================
# 1. Punnett squares (concept) — from the Short "punnett-square"
# =====================================================================
cells = [[geno(t, s) for t in ["P", "p"]] for s in ["P", "p"]]
check(cells, [["PP", "Pp"], ["Pp", "pp"]]); check(sum(g == "pp" for r in cells for g in r), 1)
cells2 = [[geno(t, s) for t in ["P", "p"]] for s in ["p", "p"]]; check(sum(g == "pp" for r in cells2 for g in r), 2)
col = lambda g: PURPLE if "P" in g else WHITE_
FLOW1 = {"w": 860, "h": 520, "parts": [circ(220, 170, 90, PURPLE), lab(220, 300, "purple", 32, INK), lab(430, 170, "×", 70, MUTED), circ(640, 170, 90, PURPLE), lab(640, 300, "purple", 32, INK),
         arrow((430, 330), (430, 400), MUTED), circ(430, 450, 55, WHITE_, id="baby"), lab(610, 450, "white?!", 34, BAD)]}
ALLELES = {"w": 860, "h": 520, "parts": [rect(90, 60, 300, 110, "P  P", PURPLE, 54, INK, show=1), lab(240, 200, "purple", 30, INK, show=1),
         rect(470, 60, 300, 110, "P  p", PURPLE, 54, INK, show=1), lab(620, 200, "purple (hides white)", 30, INK, show=1),
         rect(280, 280, 300, 110, "p  p", WHITE_, 54, INK, show=2), lab(430, 420, "white", 30, INK, show=2),
         lab(430, 480, "genotype = letters · phenotype = what you see", 28, ACC, show=3)]}
BLANK = [["", ""], ["", ""]]
def empty_sq(top, side):
    """Parents on the edges, boxes still empty: shown while the viewer tries."""
    return punnett(190, 40, 170, top, side, cells=BLANK, fills=[["#ffffff"] * 2] * 2, size=46, pre="e")
def psq(top, side, cl, hl=None, reveal=None, **kw):
    pre = empty_sq(top, side) if reveal is not None else []
    if reveal is not None: kw["show"] = reveal
    return {"w": 860, "h": 620, "parts": pre + punnett(190, 40, 170, top, side, cells=cl, fills=[[col(g) for g in r] for r in cl], size=46, **kw) +
            [lab(500, 20, "parent 1 →", 28, MUTED), lab(120, 260, "parent 2 ↓", 28, MUTED)]}
lesson(n=1, slug="punnett-square", screen="Punnett Squares, Step by Step", event="heredity", short="Punnett Square in 60 Seconds", kind="concept",
  title="Punnett Squares, Step by Step: Why Two Purple Flowers Can Have a White Baby", topic="dominant and recessive alleles, Punnett squares and the 3:1 ratio",
  tags=["Punnett square", "dominant", "recessive", "alleles", "genotype", "phenotype", "Mendel", "3:1 ratio"],
  lines=[("hook", "A purple flower and a purple flower have a baby, and it's white! How can that happen? In this video, we'll learn to use a Punnett square to predict what the babies of two parents could look like."),
         ("goal", "By the end, you'll know what dominant and recessive mean, how to set up the square, how to fill it in, and how to turn it into a ratio."),
         ("k1", "Here's key idea one. Every pea plant has two copies of the flower color gene, one from each parent. The different versions of a gene are called alleles."),
         ("k2", "Here's key idea two. Big P is the purple allele. It's dominant, so just one copy is enough to make the flower purple."),
         ("k3", "Here's key idea three. Little p is the white allele. It's recessive. A flower is white only when both of its copies are little p."),
         ("k4", "And key idea four. The two letters are called the genotype. What the flower looks like is called the phenotype."),
         ("s1", "Let's start with step one, the parents. Both are purple, but they had a white baby. That baby needed a little p from each parent. So both parents must be big P, little p."),
         ("s2", "Now for step two. Each parent passes on just one allele, big P or little p, each half of the time."),
         ("s3", "Now for step three. Draw a two by two grid. Put one parent's alleles across the top, and the other parent's down the side."),
         ("s4", "Now for step four. Fill each box with one letter from the top and one from the side."),
         ("s5", "The top left box is big P, big P. The next two boxes are big P, little p. And the last box, at the bottom right, is little p, little p."),
         ("s6", "Now for step five, read the colors. Any box with a big P is purple. That's three boxes. Only little p, little p is white."),
         ("s7", "So the ratio is three purple to one white. Each baby has a one in four chance, or twenty five percent, of being white."),
         ("why", "Why does this work? Each box is one equally likely way the alleles can combine. So counting boxes is the same as finding probabilities."),
         ("m1", "A common mistake: thinking three to one means exactly three purple out of every four babies. It's a chance. With only four babies, you could get two white ones, or none."),
         ("m2", "Another one: mixing up genotypes and phenotypes. There are three genotypes here, but only two colors."),
         ("try", "Now it's your turn. Cross a big P, little p plant with a white plant, little p, little p. What fraction of the babies are white?"),
         ("pause", PAUSE),
         ("ans1", "Across the top, big P and little p. Down the side, little p and little p. That gives two boxes of big P little p, and two boxes of little p little p."),
         ("ans2", "Two white boxes out of four. So one half of the babies are white, a one to one ratio."),
         ("recap", "To recap: find the parents' alleles, put them on the sides of the square, fill in the boxes, then count. Dominant hides recessive, so white can skip a generation."),
         ("cta", EVENTS["heredity"]["cta_line"])],
  scenes=[dict(from_="hook", section="WHAT WE'LL LEARN", diagram=FLOW1, items=[it("hook", "Purple × purple → a WHITE baby? How?", "bullet", hi=["baby"]),
               it("goal", "Dominant & recessive · set up the square · fill it in · find the ratio", "good")]),
          dict(from_="k1", section="KEY IDEAS", diagram=ALLELES, items=[it("k1", "Two copies of each gene (alleles), one from each parent", "bullet"),
               it("k2", "P = purple, DOMINANT: one copy is enough", "bullet"), it("k3", "p = white, RECESSIVE: needs two copies (pp)", "bullet"),
               it("k4", "Genotype = the letters · phenotype = the look", "good")]),
          dict(from_="s1", section="STEP BY STEP", head="Who are the parents?", items=[it("s1", "White baby = pp → got p from EACH parent → parents are Pp × Pp"),
               it("s2", "Each parent passes on ONE allele: P or p, ½ each")]),
          dict(from_="s3", section="STEP BY STEP", head="Build and fill the square", diagram=psq(["P", "p"], ["P", "p"], cells), items=[
               it("s3", "2 × 2 grid: one parent on top, one down the side"), it("s4", "Each box: one letter from the top + one from the side"),
               it("s5", "PP · Pp · Pp · pp", hi=["p00", "p01", "p10", "p11"]), it("s6", "Any P → purple (3 boxes) · pp → white (1 box)", hi=["p11"]),
               it("s7", "3 purple : 1 white → ¼ = 25% white", "answer")]),
          dict(from_="why", section="WHY IT WORKS", items=[it("why", "Each box is an equally likely combination → counting boxes = probability", "good")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ 3:1 means exactly 3 of every 4 babies   ✓ it's a CHANCE", "warn"),
               it("m2", "✗ Genotype = phenotype   ✓ 3 genotypes, only 2 colors", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=psq(["P", "p"], ["p", "p"], cells2, reveal=1), items=[it("try", "Pp × pp. What fraction of the babies are white?", "bullet"),
               it("ans1", "Pp · pp · Pp · pp", hi=["p00", "p01", "p10", "p11"]), it("ans2", "2 of 4 white → ½ (a 1:1 ratio)", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Parents' alleles → sides of the square → fill → count · dominant hides recessive", "good")])])

# =====================================================================
# 2. Lethal alleles (problem) — from the Short "heredity-lethal-allele"
# =====================================================================
c2 = [[geno(t, s) for t in ["C", "c"]] for s in ["C", "c"]]
alive = [g for r in c2 for g in r if g != "CC"]; check(len(alive), 3); check(F(sum(g == "cc" for g in alive), len(alive)), F(1, 3))
check(100 * F(1, 4), 25); check(75 * F(1, 3), 25)
c2b = [[geno(t, s) for t in ["C", "c"]] for s in ["c", "c"]]; check(sum(g == "CC" for r in c2b for g in r), 0); check(F(sum("C" in g for r in c2b for g in r), 4), F(1, 2))
LFILL = lambda g: "#2a2440" if g == "CC" else ("#f2c94c" if "C" in g else "#cfe3f7")
def lsq(top, side, cl, x_out=False, reveal=None):
    p = empty_sq(top, side) if reveal is not None else []
    p += punnett(190, 40, 170, top, side, cells=cl, fills=[[LFILL(g) for g in r] for r in cl], size=46, **({"show": reveal} if reveal is not None else {}))
    p += [lab(500, 610, "gold = curly · blue = straight · dark = never hatches", 26, MUTED)]
    if x_out: p += [wire((372, 171), (518, 317), w=12, color=BAD, show=x_out), wire((518, 171), (372, 317), w=12, color=BAD, show=x_out)]
    return {"w": 860, "h": 640, "parts": p}
lesson(n=2, slug="lethal-allele", event="heredity", short="When 3:1 Becomes 2:1: Lethal Alleles", kind="problem",
  title="When 3:1 Becomes 2:1: Solving a Lethal Allele Cross", topic="lethal alleles and modified Mendelian ratios",
  tags=["lethal allele", "2:1 ratio", "Punnett square", "fruit fly", "dominant allele", "modified ratios"],
  lines=[("hook", "Here's a puzzle. Two curly winged fruit flies lay one hundred eggs. But some of the eggs never hatch! How many will hatch? And what fraction of the babies have straight wings?"),
         ("q", "Curly wings come from a dominant allele, big C. Straight wings come from little c. But two copies of big C are deadly. A big C, big C egg never hatches."),
         ("strat1", "Here is our strategy. Find the parents' genes. Make the Punnett square as usual. Then remove the boxes that die, before we count."),
         ("k1", "Here's key concept one. A dominant allele shows up with just one copy. So a curly fly could be big C big C, or big C little c."),
         ("k2", "Here's key concept two. A lethal allele kills the individual, here when there are two copies. Those eggs never hatch, so they're never counted."),
         ("k3", "And key concept three. A Punnett square gives the chances among all the eggs. If some die, we count only the survivors."),
         ("s1", "Let's start with step one. The parents are curly, and alive. Big C big C would be deadly, so each parent must be big C, little c."),
         ("s2", "Now for step two, make the square. One big C big C, two big C little c, and one little c little c."),
         ("s3", "Now for step three. Cross out big C big C. That's one fourth of the eggs. One fourth of a hundred is twenty five eggs that never hatch."),
         ("s4", "So seventy five eggs hatch."),
         ("s5", "Now for step four. Among the survivors, two parts are curly, and one part is straight. Straight wings are one third of the babies."),
         ("s6", "One third of seventy five is twenty five straight winged flies, and fifty curly ones. That's a two to one ratio."),
         ("why", "Why does this matter? A normal cross gives three to one. Whenever you see two to one instead, it's a big clue that one genotype is missing, often because it's lethal."),
         ("m1", "A common mistake: saying one fourth of the babies have straight wings. One fourth is out of all the eggs. Out of the flies that hatch, it's one third."),
         ("m2", "Another one: thinking a curly parent could be big C big C. In this species, that fly would never have hatched."),
         ("try", "Now it's your turn. A curly fly mates with a straight winged fly, and they lay sixty eggs. How many hatch, and what fraction are curly?"),
         ("pause", PAUSE),
         ("ans1", "Big C little c, crossed with little c little c, gives half big C little c, and half little c little c. No big C big C at all."),
         ("ans2", "So all sixty eggs hatch. Half are curly, that's thirty flies, and half are straight."),
         ("recap", "To recap: make the square, remove the lethal boxes, then count only the survivors. A two to one ratio is the clue for a lethal allele."),
         ("cta", EVENTS["heredity"]["cta_line"])],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[it("hook", "Curly × curly → 100 eggs. How many hatch? What fraction are straight?", "bullet"),
               it("q", "C = curly (dominant) · c = straight · CC never hatches", "note")]),
          dict(from_="strat1", section="STRATEGY", items=[it("strat1", "Parents' genes → Punnett square → remove the boxes that die → count survivors", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", items=[it("k1", "Dominant: one copy shows → curly = CC or Cc", "bullet"),
               it("k2", "Lethal allele: CC dies, so it's never counted", "bullet"), it("k3", "Square = chances among EGGS · count only the survivors", "good")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Square, cross out, then count", diagram=lsq(["C", "c"], ["C", "c"], c2, x_out=2), items=[
               it("s1", "Curly AND alive → Cc × Cc"), it("s2", "1 CC · 2 Cc · 1 cc", hi=["p00", "p01", "p10", "p11"]),
               it("s3", "Cross out CC: ¼ × 100 = 25 never hatch", hi=["p00"]), it("s4", "75 eggs hatch"),
               it("s5", "Survivors: 2 curly : 1 straight → ⅓ straight", hi=["p01", "p10", "p11"]), it("s6", "⅓ × 75 = 25 straight, 50 curly (2:1)", "answer")]),
          dict(from_="why", section="WHY IT MATTERS", items=[it("why", "Expected 3:1 but got 2:1? → a genotype is missing → think LETHAL allele", "good")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ ¼ of the babies are straight   ✓ ⅓ of the flies that hatch", "warn"),
               it("m2", "✗ A curly parent could be CC   ✓ CC never hatches", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=lsq(["C", "c"], ["c", "c"], c2b, reveal=1), items=[it("try", "Curly × straight, 60 eggs. How many hatch? Fraction curly?", "bullet"),
               it("ans1", "Cc × cc → ½ Cc, ½ cc, no CC", hi=["p00", "p01", "p10", "p11"]), it("ans2", "All 60 hatch · ½ curly (30 flies)", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Square → remove lethal boxes → count survivors · 2:1 = lethal-allele clue", "good")])])

# =====================================================================
# 3. "At least one" (problem) — from the Short "heredity-at-least-one"
# =====================================================================
check(1 - F(3, 4) ** 3, F(37, 64)); check(round(float(F(37, 64)) * 100), 58); check(1 - F(3, 4) ** 2, F(7, 16)); check(round(float(F(7, 16)) * 100), 44)
check(F(1, 4) ** 3, F(1, 64))
def kids(n, show_frac=None):
    p = []
    for i in range(n):
        x = 160 + i * 270 if n == 3 else 290 + i * 280
        p += [per(x, 160, "f" if i % 2 else "m", "un", f"child {i + 1}", id=f"k{i}", r=60), lab(x, 300, "¾ unaffected", 30, GOOD, show=show_frac)]
    if n == 3: p += [lab(295, 300, "×", 40, MUTED, show=show_frac), lab(565, 300, "×", 40, MUTED, show=show_frac)]
    return {"w": 860, "h": 380, "parts": p}
lesson(n=3, slug="at-least-one", event="heredity", short="At Least One? Flip It!", kind="problem",
  title="At Least One? Flip It! The Complement Rule in Genetics", topic="the product rule and the complement rule (1 − none)",
  tags=["probability", "complement rule", "product rule", "at least one", "carrier", "recessive"],
  lines=[("hook", "Two parents are both carriers of a recessive trait. They have three children. What's the chance that at least one child shows the trait? It's tempting to add. But adding gives the wrong answer!"),
         ("q", "Each parent is big A, little a. A child shows the trait only if it is little a, little a."),
         ("strat1", "Here is our strategy. Flip the question. Instead of at least one, find the chance of none, and then subtract it from one."),
         ("k1", "Here's key concept one. Two carriers give each child a one in four chance of being little a little a, and a three in four chance of being unaffected."),
         ("k2", "Here's key concept two. Each child is independent, like a separate coin flip. To find the chance that several things all happen, multiply."),
         ("k3", "And key concept three, the complement rule. The chance of at least one equals one, minus the chance of none."),
         ("s1", "Let's start with step one. Why not add? One fourth plus one fourth plus one fourth is three fourths. But with four children, adding would give one hundred percent. That can't be right."),
         ("s2", "Now for step two. The chance that one child is unaffected is three fourths."),
         ("s3", "Now for step three. For all three to be unaffected, multiply. Three fourths, times three fourths, times three fourths, is twenty seven over sixty four."),
         ("s4", "Now for step four, subtract from one. Sixty four over sixty four, minus twenty seven over sixty four, is thirty seven over sixty four."),
         ("s5", "That's about fifty eight percent. Better than a coin flip, but far from certain."),
         ("why", "Why does flipping work? At least one covers many cases: one child, two children, or all three. None is just one case. It's much easier to find, and the two chances always add up to one."),
         ("m1", "A common mistake: adding the chances. Adding only works when the events can't happen together, and here two children can both have the trait."),
         ("m2", "Another one: using one fourth, cubed. That's the chance that all three children have the trait, not at least one."),
         ("try", "Now it's your turn. The same parents have two children. What's the chance that at least one shows the trait?"),
         ("pause", PAUSE),
         ("ans1", "The chance that neither shows it is three fourths times three fourths, which is nine sixteenths."),
         ("ans2", "One minus nine sixteenths is seven sixteenths. That's about forty four percent."),
         ("recap", "To recap: the word and means multiply. At least one means one, minus none."),
         ("cta", EVENTS["heredity"]["cta_line"])],
  scenes=[dict(from_="hook", section="THE CHALLENGE", diagram=kids(3), wide=True, items=[it("hook", "Aa × Aa, three children. P(at least one is aa)?", "bullet"),
               it("q", "Only aa shows the trait", "note")]),
          dict(from_="strat1", section="STRATEGY", items=[it("strat1", "Flip it: P(at least one) = 1 − P(none)", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", items=[it("k1", "Aa × Aa → each child: ¼ aa, ¾ unaffected", "bullet"),
               it("k2", "Independent children → AND means MULTIPLY", "bullet"), it("k3", "Complement: P(at least one) = 1 − P(none)", "good")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Find 'none', then flip", diagram=kids(3, show_frac=1), items=[
               it("s1", "✗ ¼ + ¼ + ¼ = ¾ (4 kids would give 100%!)", "warn"), it("s2", "One child unaffected: ¾"),
               it("s3", "None of 3: ¾ × ¾ × ¾ = 27/64"), it("s4", "1 − 27/64 = 37/64", "answer"), it("s5", "≈ 58% · better than a coin flip, far from certain", "note")]),
          dict(from_="why", section="WHY IT WORKS", items=[it("why", "'At least one' = 1, 2 or 3 kids (many cases) · 'none' = just one case · together = 1", "good")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Adding chances that can happen together", "warn"), it("m2", "✗ (¼)³ = 1/64 is ALL three, not at least one", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=kids(2), wide=True, items=[it("try", "Same parents, TWO children. P(at least one aa)?", "bullet"),
               it("ans1", "None: ¾ × ¾ = 9/16"), it("ans2", "1 − 9/16 = 7/16 ≈ 44%", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "AND → multiply · AT LEAST ONE → 1 − none", "good")])])

# =====================================================================
# 4. Binary numbers (concept) — from the Short "circuit-lab-binary-v2"
# =====================================================================
check(int("1101", 2), 13); check(format(11, "b"), "1011"); check(int("10110", 2), 22); check(format(5 + 3, "04b"), "1000")
carries = []; c = 0
for a, b in zip(reversed("0101"), reversed("0011")):
    s_ = int(a) + int(b) + c; carries.append((s_ % 2, s_ // 2)); c = s_ // 2
check(carries, [(0, 1), (0, 1), (0, 1), (1, 0)])
def bitrow(x, y, s, cw=130, fill=WHITE_, tc=INK, size=54, ids=None, show=None):
    return [rect(x + i * cw, y, cw - 14, cw - 14, ch, fill, size, tc, id=(ids[i] if ids else None), show=show) for i, ch in enumerate(s)]
PLACE = {"w": 860, "h": 520, "parts": [lab(80 + i * 180 + 58, 60, v, 40, ACC, show=0) for i, v in enumerate(["1000", "100", "10", "1"])] +
         [lab(430, 130, "base 10: × 10 each place", 30, MUTED, show=0)] +
         [lab(80 + i * 180 + 58, 260, v, 40, GOOD, show=1) for i, v in enumerate(["8", "4", "2", "1"])] + [lab(430, 330, "base 2: × 2 each place", 30, MUTED, show=1)] +
         [rect(170 + i * 140, 400, 110, 90, b, "#1d1a2b" if b == "1" else WHITE_, 46, WHITE_ if b == "1" else INK, show=2) for i, b in enumerate("1010")] +
         [lab(430, 510, "bit = 0 or 1 · off or on", 28, MUTED, show=2)]}
READ = {"w": 860, "h": 560, "parts": [lab(140 + i * 150 + 58, 50, v, 40, GOOD) for i, v in enumerate(["8", "4", "2", "1"])] +
        bitrow(140, 90, "1101", cw=150, ids=["b8", "b4", "b2", "b1"]) +
        [lab(430, 310, "8 + 4 + 0 + 1 = 13", 52, ACC, show=1),
         lab(430, 400, "11 = 8 + 2 + 1", 40, INK, show=2), lab(430, 470, "→ 1 0 1 1", 46, GOOD, show=3)]}
ADDG = {"w": 860, "h": 620, "parts": [lab(70, 70, "carry", 30, BAD, "right")] +
        [lab(190 + i * 150, 70, ch, 42, BAD, show=k) for i, ch, k in [(2, "1", 1), (1, "1", 2), (0, "1", 3)]] +
        [lab(70, 175, "5", 40, MUTED, "right")] + bitrow(130, 120, "0101", cw=150) +
        [lab(70, 305, "+ 3", 40, MUTED, "right")] + bitrow(130, 250, "0011", cw=150) +
        [wire((130, 395), (720, 395), w=6)] +
        [rect(130 + i * 150, 420, 136, 136, ch, "#e1f3e8", 54, GOOD, show=k) for i, ch, k in [(3, "0", 1), (2, "0", 2), (1, "0", 3), (0, "1", 3)]] +
        [lab(430, 600, "1000 = 8 ✓", 40, ACC, show=3)]}
lesson(n=4, slug="binary-numbers", screen="How to Count in Binary, Step by Step", event="circuit", short="How to Count in Binary", kind="concept",
  title="How to Count in Binary, Step by Step: Read, Write and Add", topic="binary place values, converting numbers, and binary addition with carries",
  tags=["binary", "binary numbers", "place value", "binary addition", "bits", "computer science"],
  lines=[("hook", "Here's a fun fact. Computers store every number using only two digits, zero and one. So what number is one one zero one? And how does a computer add? In this video, we'll learn to count in binary."),
         ("goal", "We'll learn place values, how to read a binary number, how to write one, and how to add two binary numbers with carries."),
         ("k1", "Here's key idea one. In our normal numbers, each place is worth ten times the place to its right. Ones, tens, hundreds, thousands."),
         ("k2", "Here's key idea two. In binary, each place is worth two times the place to its right. Ones, twos, fours, eights, and so on."),
         ("k3", "And key idea three. Each binary digit is called a bit. It's either zero or one, like a switch that's off or on."),
         ("s1", "Let's start with step one, reading binary. Take one one zero one. Write the place values above it: eight, four, two, one."),
         ("s2", "Now add up the place values that have a one under them. Eight, plus four, plus zero, plus one, equals thirteen."),
         ("s3", "Now for step two, writing a number in binary. Let's try eleven. The biggest place value that fits is eight. Eleven minus eight leaves three."),
         ("s4", "Four doesn't fit into three, so that place gets a zero. Two fits, leaving one. And one fits. So eleven is one zero one one."),
         ("s5", "Now for step three, adding. Let's add five plus three. Five is zero one zero one, and three is zero zero one one. Start from the right, just like normal addition."),
         ("s6", "One plus one is two, which is one zero in binary. Write zero, and carry the one."),
         ("s7", "In the next column, zero plus one, plus the carry, is one zero again. Write zero, and carry one."),
         ("s8", "Next, one plus zero, plus the carry, is one zero again. Write zero, carry one. Finally, the carry drops down. The answer is one zero zero zero, which is eight!"),
         ("why", "Why do computers use binary? Each bit can be stored by anything with just two states, like a switch, a tiny transistor, or a magnet pointing up or down. Two states are easy to tell apart."),
         ("m1", "A common mistake: reading the place values from the left. The ones place is always on the right."),
         ("m2", "Another one: writing two when one plus one. In binary, one plus one is one zero. Write the zero, and carry the one."),
         ("try", "Now it's your turn. What is one zero one one zero, in our normal numbers?"),
         ("pause", PAUSE),
         ("ans1", "The place values are sixteen, eight, four, two, and one. Add the places with a one: sixteen, plus four, plus two."),
         ("ans2", "That's twenty two!"),
         ("recap", "Let's recap. Each binary place is worth twice the one to its right. To read a number, add the place values under the ones. To add, go right to left, and carry when you get two."),
         ("cta", EVENTS["circuit"]["cta_line"])],
  scenes=[dict(from_="hook", section="WHAT WE'LL LEARN", items=[it("hook", "Only 0 and 1. What number is 1101? How does a computer add?", "bullet"),
               it("goal", "Place values · read binary · write binary · add with carries", "good")]),
          dict(from_="k1", section="KEY IDEAS", diagram=PLACE, items=[it("k1", "Base 10: each place × 10 → 1, 10, 100, 1000", "bullet"),
               it("k2", "Base 2: each place × 2 → 1, 2, 4, 8, 16 …", "bullet"), it("k3", "A bit is 0 or 1: off or on", "good")]),
          dict(from_="s1", section="STEP BY STEP", head="Read it, then write it", diagram=READ, items=[it("s1", "Place values over 1101: 8, 4, 2, 1"),
               it("s2", "8 + 4 + 0 + 1 = 13", "answer", hi=["b8", "b4", "b1"]), it("s3", "Write 11: 8 fits → 11 − 8 = 3"), it("s4", "4 ✗ · 2 ✓ (1 left) · 1 ✓ → 1011", "answer")]),
          dict(from_="s5", section="STEP BY STEP", head="Add 5 + 3, right to left", diagram=ADDG, items=[it("s5", "0101 + 0011, start at the right"),
               it("s6", "1 + 1 = 10 → write 0, carry 1"), it("s7", "0 + 1 + 1 = 10 → write 0, carry 1"), it("s8", "1 + 0 + 1 = 10 → 0, carry 1 → 1000 = 8", "answer")]),
          dict(from_="why", section="WHY IT MATTERS", items=[it("why", "Two states (switch, transistor, magnet) are easy to store and to tell apart", "good")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Ones place on the left   ✓ ones place is on the RIGHT", "warn"), it("m2", "✗ 1 + 1 = 2   ✓ 1 + 1 = 10 (write 0, carry 1)", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, items=[it("try", "What is 10110 in normal numbers?", "bullet"),
               it("ans1", "Places 16, 8, 4, 2, 1 → 16 + 4 + 2"), it("ans2", "= 22", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Each place × 2 · read: add the places with a 1 · add: right to left, carry at 2", "good")])])

# =====================================================================
# 5. Logic gates (concept) — from the Short "circuit-lab-gates-v2"
# =====================================================================
AND = lambda a, b: a & b; OR = lambda a, b: a | b; NOT = lambda a: 1 - a; NAND = lambda a, b: 1 - (a & b)
Y = lambda a, b, c: OR(AND(a, b), NOT(c)); check(Y(1, 0, 0), 1); check(Y(0, 1, 1), 0)
for a in (0, 1):
    check(NAND(a, a), NOT(a))
    for b in (0, 1): check(NOT(NAND(a, b)), AND(a, b)); check(NAND(NOT(a), NOT(b)), OR(a, b))
def gate_tt(ty, f, two=True):
    rows = [["A", "B", ty]] + [[a, b, f(a, b)] for a in (0, 1) for b in (0, 1)] if two else [["A", "NOT A"], [0, 1], [1, 0]]
    p = [{"k": "gate", "at": [430, 110], "type": ty}, wire((230, 85 if two else 110), (380 if two else 390, 85 if two else 110))]
    if two: p += [wire((230, 135), (380, 135))]
    p += [wire((480 if ty != "NAND" else 500, 110), (640, 110)), lab(205, 85 if two else 110, "A", 32, ACC, "right")] + ([lab(205, 135, "B", 32, ACC, "right")] if two else [])
    p += [{"k": "table", "at": [180 if two else 260, 230], "cw": 170, "ch": 66, "head": True, "size": 38, "rows": rows}]
    return {"w": 860, "h": 600 if two else 450, "parts": p}
COMB = {"w": 860, "h": 470, "parts": [{"k": "gate", "at": [300, 140], "type": "AND", "id": "g_and"}, {"k": "gate", "at": [300, 360], "type": "NOT", "id": "g_not"},
        {"k": "gate", "at": [610, 250], "type": "OR", "id": "g_or"},
        wire((110, 115), (250, 115)), wire((110, 165), (250, 165)), wire((110, 360), (260, 360)),
        wire((345, 140), (470, 140), (470, 228), (565, 228)), wire((354, 360), (470, 360), (470, 272), (565, 272)), wire((660, 250), (780, 250)),
        lab(90, 115, "A", 32, ACC, "right"), lab(90, 165, "B", 32, ACC, "right"), lab(90, 360, "C", 32, ACC, "right"), lab(810, 250, "Y", 34, ACC)]}
def vals(base, A, B, C, k_in, k_mid, k_out):
    a_, n_, y_ = AND(A, B), NOT(C), Y(A, B, C)
    v = lambda x, y, s, k: lab(x, y, str(s), 34, GOOD if s else BAD, show=k)
    return {"w": base["w"], "h": base["h"], "parts": base["parts"] + [v(160, 92, A, k_in), v(160, 190, B, k_in), v(160, 335, C, k_in),
            v(410, 115, a_, k_mid), v(410, 335, n_, k_mid), v(740, 225, y_, k_out)]}
lesson(n=5, slug="logic-gates", screen="Logic Gates and Truth Tables, Step by Step", event="circuit", short="Logic Gates and Truth Tables", kind="concept",
  title="Logic Gates, Step by Step: AND, OR, NOT, NAND and Truth Tables", topic="logic gates, truth tables and combining gates",
  tags=["logic gates", "truth table", "AND gate", "OR gate", "NOT gate", "NAND gate", "digital logic", "Boolean"],
  lines=[("hook", "Every computer, phone, and game console is built from tiny switches called logic gates. In this video, we'll learn the four most important gates, read their truth tables, and then combine gates to solve a circuit."),
         ("k1", "Here's key idea one. In logic, one means on, or true, and zero means off, or false."),
         ("k2", "Here's key idea two. A truth table lists every possible input, and the output for each one. With two inputs, there are four rows."),
         ("s1", "Let's start with the AND gate. Its output is one only when A and B are both one."),
         ("s2", "Zero zero gives zero. Zero one gives zero. One zero gives zero. Only one one gives one."),
         ("s3", "Now for the OR gate. Its output is one when A, or B, or both, is one."),
         ("s4", "Zero zero gives zero. All the other rows give one."),
         ("s5", "Next comes the NOT gate. It has just one input, and it flips it. Zero becomes one, and one becomes zero."),
         ("s6", "And finally, the NAND gate, which means not AND. It's an AND gate followed by a NOT. Its output is zero only when both inputs are one."),
         ("s7", "Here's a cool fact. You can build any logic circuit at all, using only NAND gates!"),
         ("ex1", "Now let's combine gates. A and B go into an AND gate. C goes into a NOT gate. Both outputs go into an OR gate."),
         ("ex2", "Suppose A is one, B is zero, and C is zero. The AND gate sees one and zero, so it outputs zero."),
         ("ex3", "The NOT gate flips zero into one. Then the OR gate sees zero and one, so the final output is one."),
         ("why", "Why does NAND matter? A NOT gate is just a NAND with both inputs tied together. And with NOTs and NANDs, you can make AND and OR. That's why chip makers love NAND."),
         ("m1", "A common mistake: thinking OR means only one or the other. In logic, OR also gives one when both inputs are one."),
         ("m2", "Another one: mixing up AND and NAND. NAND gives the opposite of AND in every row."),
         ("try", "Now it's your turn. Same circuit. What's the output when A is zero, B is one, and C is one?"),
         ("pause", PAUSE),
         ("ans1", "The AND gate sees zero and one, so it outputs zero. The NOT gate flips one into zero."),
         ("ans2", "The OR gate sees zero and zero, so the output is zero."),
         ("recap", "To recap: AND needs both, OR needs at least one, NOT flips, and NAND is the opposite of AND. To solve a circuit, work from the inputs to the output, one gate at a time."),
         ("cta", EVENTS["circuit"]["cta_line"])],
  scenes=[dict(from_="hook", section="WHAT WE'LL LEARN", items=[it("hook", "Logic gates: the tiny switches inside every computer", "bullet"),
               it("hook", "Four gates · truth tables · combine gates to solve a circuit", "good", frac=.6)]),
          dict(from_="k1", section="KEY IDEAS", items=[it("k1", "1 = on (true) · 0 = off (false)", "bullet"), it("k2", "Truth table: every input → its output (2 inputs = 4 rows)", "bullet")]),
          dict(from_="s1", section="STEP BY STEP", head="The AND gate", diagram=gate_tt("AND", AND), items=[it("s1", "AND: 1 only when A AND B are both 1"),
               it("s2", "00 → 0 · 01 → 0 · 10 → 0 · 11 → 1", hi=["row4"])]),
          dict(from_="s3", section="STEP BY STEP", head="The OR gate", diagram=gate_tt("OR", OR), items=[it("s3", "OR: 1 when A or B (or both) is 1"),
               it("s4", "00 → 0 · every other row → 1", hi=["row2", "row3", "row4"])]),
          dict(from_="s5", section="STEP BY STEP", head="The NOT gate", diagram=gate_tt("NOT", None, two=False), items=[it("s5", "NOT: one input, flips it: 0 → 1, 1 → 0", hi=["row1", "row2"])]),
          dict(from_="s6", section="STEP BY STEP", head="The NAND gate", diagram=gate_tt("NAND", NAND), items=[it("s6", "NAND = NOT AND: 0 only for 1, 1", hi=["row4"]),
               it("s7", "Any circuit can be built from NAND gates alone!", "good")]),
          dict(from_="ex1", section="WORKED EXAMPLE", head="Combine three gates", diagram=vals(COMB, 1, 0, 0, 1, 2, 2), items=[it("ex1", "A, B → AND · C → NOT · both → OR"),
               it("ex2", "A = 1, B = 0, C = 0 → AND gives 0", hi=["g_and"]), it("ex3", "NOT 0 = 1 → OR(0, 1) = 1", "answer", hi=["g_not", "g_or"])]),
          dict(from_="why", section="WHY IT MATTERS", items=[it("why", "NAND(A, A) = NOT A · NOT + NAND → AND and OR · so NAND builds everything", "good")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ OR = only one of them   ✓ OR(1, 1) = 1", "warn"), it("m2", "✗ Mixing up AND and NAND   ✓ NAND flips every row", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=vals(COMB, 0, 1, 1, 1, 1, 2), items=[it("try", "Same circuit: A = 0, B = 1, C = 1. Output Y?", "bullet"),
               it("ans1", "AND(0, 1) = 0 · NOT 1 = 0"), it("ans2", "OR(0, 0) = 0 → Y = 0", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "AND both · OR at least one · NOT flips · NAND = opposite of AND · work inputs → output", "good")])])

# =====================================================================
# 6. Station model (concept) — from the Short "meteo-station-model"
# =====================================================================
def pressure(code):
    v = code / 10
    return (1000 if code < 500 else 900) + v
check(pressure(84), 1008.4); check(round(pressure(987), 1), 998.7); check(10 + 10 + 5, 25); check(10 + 5, 15)
import math as _math
def barbs(end, u, n_long, n_short, show=None):
    px, py = -u[1], u[0]; out = []
    for i in range(n_long + n_short):
        bx, by = end[0] - u[0] * i * 34, end[1] - u[1] * i * 34; L_ = 95 if i < n_long else 52
        out.append(wire((bx, by), (bx + px * L_ + u[0] * 24, by + py * L_ + u[1] * 24), w=9, show=show))
    return out
def station(cx=500, cy=350, code="084", t="78", td="65", long_=2, short_=1, show=(None,) * 5):
    u = (-1 / _math.sqrt(2), -1 / _math.sqrt(2)); s0 = (cx + u[0] * 92, cy + u[1] * 92); end = (cx + u[0] * 330, cy + u[1] * 330)
    sh = lambda k: show[k]
    p = [per(cx, cy, "f", "car", r=90, id="sky", show=sh(2)), lab(cx - 190, cy - 100, t, 76, BAD, id="T", show=sh(0)), lab(cx - 190, cy + 110, td, 76, GOOD, show=sh(1)),
         lab(cx + 200, cy - 100, code, 76, "#3b6fd8", show=sh(3)), wire(s0, end, w=9, show=sh(4))] + barbs(end, u, long_, short_, show=sh(4))
    return p
def SM(show=(None,) * 5, extra=()):
    return {"w": 860, "h": 600, "parts": station(show=show) + list(extra)}
LBLS = [lab(240, 250, "temperature °F", 30, BAD, "right", show=0), lab(240, 460, "dew point °F", 30, GOOD, "right", show=1), lab(500, 480, "cloud cover", 30, MUTED, show=3),
        lab(700, 170, "pressure code", 30, "#3b6fd8", show=3), lab(330, 70, "← wind comes FROM here", 30, INK, "left", show=4)]
PRESS = {"w": 860, "h": 520, "parts": [rect(80, 60, 200, 110, "084", SOFT, 56, "#3b6fd8"), arrow((300, 115), (380, 115), MUTED, show=0),
         rect(400, 60, 200, 110, "08.4", SOFT, 56, "#3b6fd8", show=0), arrow((620, 115), (700, 115), MUTED, show=1),
         lab(430, 240, "code < 500 → put 10 in front", 34, INK, show=1), lab(430, 300, "code > 500 → put 9 in front", 34, INK, show=1),
         rect(180, 360, 500, 120, "1008.4 mb", "#e1f3e8", 60, GOOD, show=1)]}
lesson(n=6, slug="station-model", screen="How to Read a Station Model, Step by Step", event="meteo", short="Read a Station Model in 60 Seconds", kind="concept",
  title="How to Read a Station Model, Step by Step: Temperature, Clouds, Pressure and Wind", topic="station models on weather maps",
  tags=["station model", "weather map", "wind barbs", "dew point", "air pressure", "millibars", "cloud cover"],
  lines=[("hook", "This little circle on a weather map holds a whole weather report: temperature, humidity, clouds, pressure, and wind. Can you read it? In this video, we'll learn how, one piece at a time."),
         ("goal", "By the end, you'll be able to read the temperature, the dew point, the cloud cover, the air pressure, and the wind speed and direction."),
         ("strat1", "Here is our strategy. Read it in the same order every time. Start at the top left, go down, then the center, then the right, and finish with the wind."),
         ("s1", "Let's start with step one. The number at the top left is the temperature, in degrees Fahrenheit on United States maps. Here it's seventy eight degrees."),
         ("s2", "Now for step two. The number at the bottom left is the dew point. That's the temperature where the air would become saturated, and dew would form. Here it's sixty five."),
         ("s3", "When the temperature and the dew point are close together, the air is humid. A big gap means the air is dry."),
         ("s4", "Now for step three. The circle shows the cloud cover. An empty circle means clear skies, and a full circle means overcast. This one is half filled, so about half the sky is covered."),
         ("s5", "Now for step four. The top right shows the air pressure, in a short code. Zero eight four. First, put a decimal point before the last digit: zero eight point four."),
         ("s6", "Then put a ten or a nine in front. If the code is less than five hundred, use ten. If it's more, use nine. So zero eight four means ten oh eight point four millibars."),
         ("s7", "Now for step five, the wind. The line points toward the direction the wind is coming from. This one points to the northwest, so it's a northwest wind."),
         ("s8", "The barbs show the speed. A long barb is ten knots, a short barb is five, and a triangle flag is fifty. Two long barbs and one short barb make twenty five knots."),
         ("why", "Why use a code? A weather map shows hundreds of stations. Packing each report into one small symbol lets forecasters spot patterns, like a cold front, at a glance."),
         ("m1", "A common mistake: thinking the wind line points where the wind is going. It points where the wind comes from."),
         ("m2", "Another one: putting the wrong number in front of the pressure. Remember, sea level pressure is almost always between about nine hundred fifty and ten fifty millibars. So pick the one that lands in that range."),
         ("try", "Now it's your turn. The pressure code is nine eight seven, and the wind has one long barb and one short barb. What are the pressure and the wind speed?"),
         ("pause", PAUSE),
         ("ans1", "Nine eight seven is more than five hundred, so put a nine in front. That's nine ninety eight point seven millibars."),
         ("ans2", "One long barb and one short barb is ten plus five. Fifteen knots."),
         ("recap", "To recap: temperature at the top left, dew point at the bottom left, cloud cover in the circle, pressure at the top right, and the wind line points to where the wind comes from."),
         ("cta", EVENTS["meteo"]["cta_line"])],
  scenes=[dict(from_="hook", section="WHAT WE'LL LEARN", diagram=SM(), items=[it("hook", "One little circle = a whole weather report", "bullet"),
               it("goal", "Temperature · dew point · clouds · pressure · wind", "good")]),
          dict(from_="strat1", section="STRATEGY", items=[it("strat1", "Same order every time: top left → bottom left → circle → top right → wind", "good")]),
          dict(from_="s1", section="STEP BY STEP", head="Temperature, dew point, clouds", diagram=SM(show=(0, 1, 3, None, None), extra=LBLS[:3]), items=[
               it("s1", "Top left: temperature = 78 °F"), it("s2", "Bottom left: dew point = 65 °F"), it("s4", "Circle: half filled → about half the sky is cloudy", hi=["sky"]),
               ]),
          dict(from_="s5", section="STEP BY STEP", head="Decode the pressure", diagram=PRESS, items=[it("s5", "084 → decimal before the last digit → 08.4"),
               it("s6", "Under 500 → 10 in front → 1008.4 mb", "answer")]),
          dict(from_="s7", section="STEP BY STEP", head="Read the wind", diagram={"w": 860, "h": 600, "parts": station() + [{**LBLS[4], "show": 0}]}, items=[
               it("s7", "The line points to where the wind comes FROM → northwest wind"), it("s8", "Long = 10, short = 5, flag = 50 → 10 + 10 + 5 = 25 knots", "answer")]),
          dict(from_="why", section="WHY IT MATTERS", items=[it("why", "Hundreds of stations on one map → tiny symbols let forecasters spot fronts at a glance", "good")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Wind line points where the wind GOES   ✓ where it COMES FROM", "warn"),
               it("m2", "✗ Wrong prefix   ✓ pick 10 or 9 so it lands in 950–1050 mb", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, items=[it("try", "Pressure code 987 · one long + one short barb. Pressure? Wind speed?", "bullet"),
               it("ans1", "987 > 500 → 9 in front → 998.7 mb"), it("ans2", "10 + 5 = 15 knots", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Top left T · bottom left dew point · circle clouds · top right pressure · wind FROM", "good")])])
# the humidity line belongs to the first STEP BY STEP scene, between the dew point and the circle
LESSONS[-1]["scenes"][2]["items"].insert(2, it("s3", "Close together → humid · big gap → dry", "note"))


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

# ---------- write ----------
def write(L):
    E = EVENTS[L["event"]]
    d = ROOT / f"{L.get('pre', 'xpl')}-{L['n']:02d}-{L['slug']}"; d.mkdir(exist_ok=True)
    L = dict(L, lines=split_long(L["lines"]))
    ids = [i for i, _ in L["lines"]]; assert len(ids) == len(set(ids)), ids
    lines = [{"id": i, "text": s} | ({"after": 5.0} if i == "pause" else {}) for i, s in L["lines"]]
    (d / "script.json").write_text(json.dumps({"title": L["title"], "size": [1920, 1080], "lead": 0.6, "gap": 0.5, "tail": 2.5, "lines": lines}, ensure_ascii=False, indent=1))
    scenes = []
    for s in L["scenes"]:
        s = dict(s); s["from"] = s.pop("from_"); assert s["from"] in ids, s["from"]
        for x in s.get("items", []): assert x["at"] in ids, (L["slug"], x["at"])
        if "diagram" in s:
            for p in s["diagram"]["parts"]:
                for key in ("show", "hide"):
                    if p.get(key) is not None: assert p[key] < len(s["items"]), (L["slug"], s["from"], key, p[key])
        scenes.append(s)
    scenes.append({"from": "cta", "items": []})
    tag = f"{E['tag']}  ·  EXPLAINED  ·  STEP BY STEP"
    (d / "lesson.js").write_text("window.LESSON = " + json.dumps({"title": L.get("screen", L["title"]), "tag": tag, "cta": E["cta"], "scenes": scenes}, ensure_ascii=False, indent=1) + ";\n")
    (d / "animation.html").write_text(HEAD.format(title=L["title"]).replace("Heredity explainer", f"{E['name']} explainer"))
    title = L["title"] if len(L["title"]) <= 100 else L["title"][:100]
    for suffix in E.get("suffixes", (f" | Science Olympiad Div B {E['name']}", f" | SciOly {E.get('short_name', E['name'])}")):
        if len(L["title"] + suffix) <= 100: title = L["title"] + suffix; break
    intro = ("The challenge, the overall strategy, the key concepts, an animated worked solution, common mistakes, and a new problem to try yourself."
             if L["kind"] == "problem" else
             "What we'll learn, the key ideas, step-by-step examples with animations, common mistakes, and a question to try yourself.")
    desc = (f"{E.get('desc_head', 'Science Olympiad, Division B, ' + E['name'])} · explained step by step: {L['topic']}.\n\n"
            "CHAPTERS (filled in after rendering)\n\n" + intro + "\n\n" +
            (f"⚡ The one-minute Short of this lesson: \"{L['short']}\"\n\n" if L.get("short") else "") + E["link"] + "\n\n"
            + E.get("disclaimer", "Original practice problem written for this channel. Not affiliated with or endorsed by Science Olympiad, Inc.") + "\n\n"
            "Narration is an AI voice clone of Helen's own voice.\n\n" + E["hashtags"])
    (d / "youtube.json").write_text(json.dumps({"title": title, "description": desc, "tags": L["tags"] + E["tags"] + ["step by step", "explained"],
        "categoryId": "27", "containsSyntheticMedia": True}, ensure_ascii=False, indent=2) + "\n")
    return d

if __name__ == "__main__":
    for L in LESSONS: print(write(L).name, len(L["lines"]), "lines", sum(len(t.split()) for _, t in L["lines"]), "words")
