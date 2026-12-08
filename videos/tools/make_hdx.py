"""Generate the 12 landscape Heredity explainers (videos/hdx-NN-slug/), drawn by tools/lesson-kit.js.

Each takes one of the harder questions from the 2025-26 Heredity sample exams (regional, state,
national), revises it, and teaches it step by step: the challenge, the overall strategy, key
concepts, a worked solution with animated diagrams, common mistakes, a new "your turn" problem
with a pause, and a recap. Every number and every codon is checked below.
usage: make_hdx.py
"""
import json, pathlib, itertools
from fractions import Fraction as F

ROOT = pathlib.Path(__file__).resolve().parent.parent
PAUSE = "Pause the video now and try it yourself!"
CTA = "Want more practice? Try Gene Lab, our free interactive heredity tutorial. The link is in the description!"
LESSONS = []
def lesson(**d): LESSONS.append(d); return d
def it(at, text, kind=None, **kw):
    d = {"at": at, "text": text}
    if kind: d["kind"] = kind
    d.update(kw); return d
def check(a, b): assert a == b, (a, b)

# ---------- drawing helpers (parts for lesson-kit.js) ----------
INK, MUTED, ACC, GOOD, BAD, SOFT = "#2a2440", "#5f5a70", "#6b3fc4", "#1a7f4b", "#b3402e", "#ece4fb"
BASE = {"A": "#f29f3d", "T": "#e05a4f", "U": "#e05a4f", "G": "#2fa36b", "C": "#4a7fe0"}
def kw_(d, kw): d.update({k: v for k, v in kw.items() if v is not None}); return d
def wire(*pts, **kw): return kw_({"k": "wire", "pts": [list(p) for p in pts]}, kw)
def lab(x, y, s, size=30, color=None, align="center", **kw): return kw_({"k": "label", "at": [x, y], "s": s, "size": size, "color": color, "align": align}, kw)
def rect(x, y, w, h, text=None, fill=None, size=30, tc=None, **kw): return kw_({"k": "rect", "at": [x, y], "w": w, "h": h, "text": text, "fill": fill, "size": size, "tc": tc}, kw)
def arrow(a, b, color=None, label=None, **kw): return kw_({"k": "arrow", "a": list(a), "b": list(b), "color": color, "label": label}, kw)
def circ(x, y, r, fill=None, text=None, **kw): return kw_({"k": "circle", "at": [x, y], "r": r, "fill": fill, "text": text}, kw)
def per(x, y, sex, st="un", label=None, g=None, **kw): return kw_({"k": "person", "at": [x, y], "sex": sex, "st": st, "label": label, "g": g}, kw)
def chrom(x, y, h=110, color="#4a7fe0", two=True, **kw): return kw_({"k": "chrom", "at": [x, y], "h": h, "color": color, "two": two}, kw)

def geno(g1, g2):
    """Join two gametes gene by gene, dominant letter first: ('Ry','ry') -> 'Rryy'."""
    return "".join("".join(sorted(a + b, key=lambda c: (c.islower(), c))) for a, b in zip(g1, g2))
def punnett(x, y, cs, top, side, cells=None, fills=None, size=34, pre="p", hs=None, tcs=None, **kw):
    """Gametes across the top and down the side; cell ids p<r><c> can be highlighted."""
    out = [rect(x + (j + 1) * cs, y, cs, cs * .7, g, SOFT, size, ACC, stroke=False, **kw) for j, g in enumerate(top)]
    out += [rect(x, y + cs * .7 + i * cs, cs, cs, g, SOFT, size, ACC, stroke=False, **kw) for i, g in enumerate(side)]
    for i, gs in enumerate(side):
        for j, gt in enumerate(top):
            txt = cells[i][j] if cells else geno(gt, gs)
            f = fills[i][j] if fills else "#ffffff"
            tc = tcs[i][j] if tcs else ("#ffffff" if f in ("#2a2440", "#8a5a2b", "#8e44ad") else INK)
            out.append(rect(x + (j + 1) * cs, y + cs * .7 + i * cs, cs, cs, txt, f, hs or size, tc, id=f"{pre}{i}{j}", r=6, **kw))
    return out
def seq(x, y, s, cw=62, name=None, ends=("5′", "3′"), **kw):
    """A strand as coloured base tiles; spaces leave a codon gap."""
    out, cx = [], x
    if name: out.append(lab(x - 30, y + cw / 2, name, 28, MUTED, "right", **kw))
    out.append(lab(cx - 2 + (0 if not name else 0), y - 22, ends[0], 26, ACC, "left", **kw))
    for ch in s:
        if ch == " ": cx += cw * .35; continue
        out.append(rect(cx, y, cw - 6, cw, ch, BASE.get(ch, "#ffffff"), cw * .55, "#ffffff", stroke=False, r=10, **kw)); cx += cw
    out.append(lab(cx - 6, y - 22, ends[1], 26, ACC, "right", **kw))
    return out

PAIR = {"A": "T", "T": "A", "G": "C", "C": "G"}
RNA_PAIR = {"A": "U", "T": "A", "G": "C", "C": "G"}
bases = "UCAG"; aa = "FFLLSSSSYY**CC*WLLLLPPPPHHQQRRRRIIIMTTTTNNKKSSRRVVVVAAAADDEEGGGG"
CODON = {a + b + c: aa[16 * i + 4 * j + k] for i, a in enumerate(bases) for j, b in enumerate(bases) for k, c in enumerate(bases)}
NAME = {"M": "Met", "P": "Pro", "E": "Glu", "F": "Phe", "G": "Gly", "W": "Trp", "H": "His", "V": "Val", "N": "Asn", "I": "Ile", "R": "Arg", "A": "Ala", "L": "Leu", "*": "Stop"}
def translate(m):
    out = []
    for i in range(0, len(m) - 2, 3):
        a = CODON[m[i:i + 3]]; out.append(NAME[a])
        if a == "*": break
    return out

# =====================================================================
# 1. Dihybrid cross by splitting genes (National #2 Q8, State #2 Q30)
# =====================================================================
gA, gB = ["RY", "Ry", "rY", "ry"], ["Ry", "ry"]
cells = [[geno(t, s) for t in gA] for s in gB]
rg = sum(1 for row in cells for g in row if "R" in g[:2] and g[2:] == "yy")
check(rg, 3); check(F(3, 4) * F(1, 2), F(3, 8)); check(F(1, 4) * F(1, 2), F(1, 8))
check(F(1, 4) ** 3, F(1, 64)); check(F(3, 4) ** 3, F(27, 64))
def pea(c): return {"Ry": "#f2c94c", "RY": "#f2c94c"}.get(c)
fills1 = [["#f6e27a" if "y" not in g[2:] or g[2:] != "yy" else "#a6d36a" for g in row] for row in cells]
FULLP = {"w": 860, "h": 560, "parts": punnett(70, 40, 150, gA, gB, fills=fills1, size=36) +
         [lab(430, 520, "yellow box = yellow seeds · green box = green seeds", 26, MUTED)]}
def parents1(g):
  return {"w": 860, "h": 600, "parts": [
    circ(220, 150, 80, "#f6e27a"), lab(220, 270, "round · yellow", 30, INK), rect(130, 300, 180, 70, "RrYy", SOFT, 40, ACC, id="P1"),
    lab(430, 150, "×", 70, MUTED),
    circ(640, 150, 80, "#a6d36a"), lab(640, 270, "round · green", 30, INK), rect(550, 300, 180, 70, "Rryy", SOFT, 40, ACC, id="P2"),
    *([rect(40 + 95 * i, 450, 85, 60, x, "#ffffff", 30, INK, show=0, id="g1") for i, x in enumerate(gA)] +
      [rect(565 + 95 * i, 450, 85, 60, x, "#ffffff", 30, INK, show=1, id="g2") for i, x in enumerate(gB)] +
      [lab(210, 550, "4 kinds of gametes", 28, GOOD, show=0), lab(660, 550, "2 kinds", 28, GOOD, show=1)] if g else [])]}
SPLIT = {"w": 860, "h": 640, "parts": [lab(200, 30, "Shape: Rr × Rr", 34, ACC)] +
         punnett(60, 60, 110, ["R", "r"], ["R", "r"], fills=[["#ffffff", "#ffffff"], ["#ffffff", "#dcd3ee"]], size=38, pre="s") +
         [lab(200, 450, "¾ round", 36, GOOD), lab(640, 30, "Color: Yy × yy", 34, ACC, show=1)] +
         punnett(500, 60, 110, ["Y", "y"], ["y", "y"], fills=[["#f6e27a", "#a6d36a"], ["#f6e27a", "#a6d36a"]], size=38, pre="c", show=1) +
         [lab(640, 450, "½ green", 36, GOOD, show=1), rect(230, 520, 400, 90, "¾ × ½ = ⅜", "#e1f3e8", 46, GOOD, show=2)]}
lesson(n=1, slug="dihybrid-split", title="Split the Cross: Dihybrid Odds Without a 16-Box Square", topic="dihybrid crosses, gametes and the product rule",
  tags=["dihybrid cross", "product rule", "independent assortment", "Punnett square", "gametes"],
  lines=[("hook", "A pea plant that is round and yellow is crossed with one that is round and green. What fraction of the babies are round and green? You could draw a giant Punnett square. But there's a faster way."),
         ("q", "Here are the facts. Round, big R, beats wrinkled, little r. Yellow, big Y, beats green, little y. One parent is big R little r, big Y little y. The other is big R little r, little y little y."),
         ("strat1", "Here is our strategy. We split the problem. Treat each gene as its own small cross, then multiply the answers together."),
         ("strat2", "First we'll count the gametes. Then we'll solve the seed shape, then the seed color, and finally combine them."),
         ("k1", "Key concept one. The law of segregation. Each parent passes on just one copy of each gene, chosen at random."),
         ("k2", "Key concept two. Independent assortment. Genes on different chromosomes are passed on independently, like flipping two separate coins."),
         ("k3", "Key concept three. The product rule. The chance that two independent things both happen is the chance of one, times the chance of the other."),
         ("s1", "Step one. Gametes. The first parent can give big R or little r, and big Y or little y. Two times two makes four kinds of gametes."),
         ("s2", "The second parent can give big R or little r, but only little y. So just two kinds of gametes."),
         ("s3", "Step two. Seed shape alone. Big R little r crossed with big R little r gives three round out of four."),
         ("s4", "Step three. Seed color alone. Big Y little y crossed with little y little y gives one half yellow, and one half green."),
         ("s5", "Now for step four. We multiply. Round, three fourths, times green, one half, gives three eighths."),
         ("s6", "And wrinkled and green? One fourth times one half is one eighth."),
         ("check", "Let's check with the full Punnett square. Four gametes across, two down, eight boxes. Count the round green boxes. Three out of eight. It matches!"),
         ("m1", "A common mistake: saying the big R little r, big Y little y plant makes only two kinds of gametes. It makes four, because the genes sort independently."),
         ("m2", "Another one: adding the probabilities instead of multiplying. Round and green means both must happen, so multiply."),
         ("try", "Now it's your turn. Cross two plants that are big A little a, big B little b, big C little c. What fraction of the babies are recessive for all three genes? And what fraction show all three dominant traits?"),
         ("pause", PAUSE),
         ("ans1", "For each gene, the chance of recessive is one fourth. One fourth times one fourth times one fourth is one sixty fourth."),
         ("ans2", "And for all three dominant traits, it's three fourths, three times over. That's twenty seven out of sixty four."),
         ("recap", "To recap: split a big cross into one gene at a time, solve each small cross, then multiply."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", diagram=parents1(False), items=[it("hook", "RrYy × Rryy: what fraction are round AND green?", "bullet"),
               it("q", "R round > r wrinkled · Y yellow > y green", "note")]),
          dict(from_="strat1", section="STRATEGY", items=[it("strat1", "Split the cross: one gene at a time, then multiply", "good"),
               it("strat2", "1. Count gametes   2. Shape   3. Color   4. Combine", "bullet")]),
          dict(from_="k1", section="KEY CONCEPTS", items=[it("k1", "Segregation: each parent passes ONE allele of each gene", "bullet"),
               it("k2", "Independent assortment: different genes = separate coin flips", "bullet"), it("k3", "Product rule: P(A and B) = P(A) × P(B)", "good")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Step 1: count the gametes", diagram=parents1(True), items=[it("s1", "RrYy → RY, Ry, rY, ry: 2 × 2 = 4 kinds", hi=["P1", "g1"]),
               it("s2", "Rryy → Ry, ry: 2 × 1 = 2 kinds", hi=["P2", "g2"])]),
          dict(from_="s3", section="WORKED SOLUTION", head="Steps 2–4: one gene at a time", diagram=SPLIT, items=[it("s3", "Rr × Rr → ¾ round", hi=["s00", "s01", "s10"]),
               it("s4", "Yy × yy → ½ yellow, ½ green", hi=["c01", "c11"]), it("s5", "Round AND green = ⅜", "answer"),
               it("s6", "Wrinkled AND green = ¼ × ½ = ⅛")]),
          dict(from_="check", section="WORKED SOLUTION", head="Check: the full 4 × 2 square", diagram=FULLP, items=[it("check", "Round green (R_yy) boxes: 3 of 8 = ⅜ ✓", "good",
               hi=[f"p{i}{j}" for i in range(2) for j in range(4) if "R" in cells[i][j][:2] and cells[i][j][2:] == "yy"])]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ “RrYy makes 2 kinds of gametes” → it makes 4", "warn"), it("m2", "✗ Adding: ¾ + ½ → “and” means MULTIPLY", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, items=[it("try", "AaBbCc × AaBbCc: P(aabbcc)? P(all three dominant)?", "bullet"),
               it("ans1", "aabbcc = ¼ × ¼ × ¼ = 1/64"), it("ans2", "A_B_C_ = ¾ × ¾ × ¾ = 27/64", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Split by gene → solve each small cross → multiply", "good")])])

# =====================================================================
# 2. ABO blood types (National #1 Q9, Q36, Q80)
# =====================================================================
A, B, O = "Iᴬ", "Iᴮ", "i"
def abo(a, b):
    s = {a, b}
    return "AB" if s == {A, B} else "A" if A in s else "B" if B in s else "O"
sq = [[abo(t, s) for t in (A, O)] for s in (B, O)]
check(sorted(x for r in sq for x in r), ["A", "AB", "B", "O"]); check(F(1, 4) * F(1, 4), F(1, 16))
check(sorted({abo(t, "i") for t in (A, B)}), ["A", "B"])
COL = {"A": "#f6c1b8", "B": "#bcd3f5", "AB": "#d7c5f2", "O": "#ffffff"}
FAM2 = {"w": 860, "h": 640, "parts": [wire((210, 140), (650, 140)), wire((430, 140), (430, 330)),
    per(210, 140, "f", "un", "Mom · type A", id="mom"), per(650, 140, "m", "un", "Dad · type B", id="dad"), per(430, 400, "f", "un", "Baby · type O", id="baby")]}
FAM2b = {"w": 860, "h": 640, "parts": FAM2["parts"] + [lab(430, 510, "ii", 36, ACC, show=0), lab(210, 250, f"{A}i", 36, ACC, show=1), lab(650, 250, f"{B}i", 36, ACC, show=1),
    lab(430, 600, "each parent hides an i", 30, GOOD, show=1)]}
SQ2 = {"w": 860, "h": 640}; SQ2["parts"] = punnett(150, 40, 190, [A, O], [B, O], cells=[[f"{A}{B} = AB", f"{B}i = B"], [f"{A}i = A", "ii = O"]], size=40, hs=34, pre="b",
        fills=[[COL[x] for x in r] for r in sq]) + [lab(150 + 190 * 1.5, 640 - 40, "4 blood types, ¼ each", 32, GOOD, show=2)]
lesson(n=2, slug="abo-blood-type", title="Blood Type Detective: An O Baby From A and B Parents", topic="ABO blood types, codominance and multiple alleles",
  tags=["ABO blood type", "codominance", "multiple alleles", "Punnett square", "blood type genetics"],
  lines=[("hook", "A mom with type A blood and a dad with type B blood have a baby with type O blood. Is that even possible? And what's the chance their next baby is type AB?"),
         ("q", "Our questions. What are the parents' genotypes? What is the chance the next child is type AB? And what is the chance the next two children are both type O?"),
         ("strat1", "Our strategy: work backward from the baby to find the parents' hidden alleles. Then work forward with a Punnett square."),
         ("k1", "Key concept one. The ABO gene has three alleles. Big I A, big I B, and little i."),
         ("k2", "Here's key concept two. Big I A and big I B are codominant. If you have both, both show, and you are type AB."),
         ("k3", "Key concept three. Little i is recessive. Type O means little i, little i. But type A can be big I A, big I A, or big I A, little i."),
         ("s1", "Step one. Work backward. The type O baby is little i, little i. It got one little i from each parent."),
         ("s2", "So mom is big I A, little i. And dad is big I B, little i. Each one is hiding a little i."),
         ("s3", "Step two. Draw the Punnett square. Mom's alleles go across the top, and dad's go down the side."),
         ("s4", "Fill it in. Big I A, big I B is type AB. Big I B, little i is type B. Big I A, little i is type A. And little i, little i is type O."),
         ("s5", "Four different blood types, one box each. So the chance of type AB is one fourth."),
         ("s6", "Now for step three. What is the chance the next two children are both type O? Each birth is independent, so multiply. One fourth times one fourth is one sixteenth."),
         ("why", "Why does this work? Each child gets a fresh, random allele from each parent. Earlier children don't change the odds for the next one."),
         ("m1", "A common mistake: thinking type A plus type B can never make type O. It can, if both parents carry a hidden little i."),
         ("m2", "Another one: thinking that after one O baby, the next can't be O. Each child is a brand new coin flip."),
         ("try", "Your turn. A mother with type AB blood and a father with type O blood. Which blood types can their children have, and with what chances?"),
         ("pause", PAUSE),
         ("ans1", "Mom gives big I A or big I B. Dad can only give little i. So the children are big I A, little i, or big I B, little i."),
         ("ans2", "That's type A or type B, one half each. They can never be type AB, or type O!"),
         ("recap", "To recap: an O child reveals hidden little i alleles in both parents. Then a Punnett square gives the odds, and independent births multiply."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", diagram=FAM2, items=[it("hook", "Type A mom × type B dad → type O baby?!", "bullet"),
               it("q", "Find: parents' genotypes · P(next child AB) · P(next two both O)", "note")]),
          dict(from_="strat1", section="STRATEGY", items=[it("strat1", "Work BACKWARD from the O baby → parents' hidden alleles. Then FORWARD with a Punnett square.", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", items=[it("k1", f"Three alleles: {A}, {B}, i", "bullet"), it("k2", f"{A} and {B} are codominant: {A}{B} = type AB", "bullet"),
               it("k3", f"i is recessive: O = ii · A = {A}{A} or {A}i", "bullet")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Step 1: work backward", diagram=FAM2b, items=[it("s1", "Type O baby = ii → one i from EACH parent", hi=["baby"]),
               it("s2", f"Mom = {A}i, Dad = {B}i", hi=["mom", "dad"])]),
          dict(from_="s3", section="WORKED SOLUTION", head="Step 2: work forward", diagram=SQ2, items=[it("s3", f"Mom ({A}, i) across · Dad ({B}, i) down"),
               it("s4", "AB, B, A, O — one box each", hi=["b00", "b01", "b10", "b11"]), it("s5", "P(type AB) = ¼", "answer", hi=["b00"]),
               it("s6", "P(two O children) = ¼ × ¼ = 1/16", hi=["b11"])]),
          dict(from_="why", section="WHY IT WORKS", items=[it("why", "Each birth is a fresh, independent draw from both parents", "good")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ “A × B can never give O” → it can if both carry i", "warn"), it("m2", "✗ “One O baby makes another O less likely” → each child is a new flip", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, items=[it("try", "Type AB mother × type O father: which blood types, and how likely?", "bullet"),
               it("ans1", f"{A}{B} × ii → {A}i or {B}i"), it("ans2", "Type A ½ · type B ½ · never AB or O", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "O child → both parents carry i. Punnett square → odds. Independent births → multiply.", "good")])])

# =====================================================================
# 3. Recessive epistasis, mouse coat colour (National #2 Q7)
# =====================================================================
gm = ["BC", "Bc", "bC", "bc"]
def mouse(g):  # g like 'BbCc'
    return "white" if g[2:] == "cc" else "black" if "B" in g[:2] else "brown"
mc = [[geno(t, s) for t in gm] for s in gm]
cnt = {k: sum(mouse(g) == k for r in mc for g in r) for k in ("black", "brown", "white")}
check(cnt, {"black": 9, "brown": 3, "white": 4}); check([64 // 16 * cnt[k] for k in ("black", "brown", "white")], [36, 12, 16])
tc = [mouse(geno(g, "bc")) for g in gm]; check(sorted(tc), ["black", "brown", "white", "white"])
MC = {"black": "#2a2440", "brown": "#8a5a2b", "white": "#ffffff"}
def grp(g):
    return "B_C_" if "B" in g[:2] and "C" in g[2:] else "bbC_" if "C" in g[2:] else "B_cc" if "B" in g[:2] else "bbcc"
GC = {"B_C_": "#2a2440", "bbC_": "#8a5a2b", "B_cc": "#e9b44c", "bbcc": "#9fc5e8"}
SQ3 = {"w": 860, "h": 700, "parts": punnett(90, 20, 140, gm, gm, fills=[[GC[grp(g)] for g in r] for r in mc], size=30, pre="m", hide=1,
        tcs=[["#ffffff" if grp(g) in ("B_C_", "bbC_") else INK for g in r] for r in mc]) +
        punnett(90, 20, 140, gm, gm, fills=[[MC[mouse(g)] for g in r] for r in mc], size=30, pre="n", show=1)}
lesson(n=3, slug="mouse-epistasis", title="Black, Brown, or White? Recessive Epistasis in Mice", topic="recessive epistasis and the 9:3:4 ratio",
  tags=["epistasis", "recessive epistasis", "9:3:4 ratio", "dihybrid cross", "mouse coat color", "albino"],
  lines=[("hook", "Two black mice have sixty four babies. Some are black, some are brown, and some are pure white! How many of each should we expect?"),
         ("q", "Here are the genes. Big B makes black fur, little b makes brown. A second gene, big C, lets the color form at all. Little c, little c mice are white. Both parents are big B little b, big C little c."),
         ("strat1", "Here is our strategy. We start with the normal nine, three, three, one dihybrid pattern. Then check which groups the second gene turns white, and regroup them."),
         ("k1", "Key concept one. Crossing two double heterozygotes gives four groups, in the ratio nine to three to three to one."),
         ("k2", "Key concept two. Epistasis means one gene hides the effect of another gene."),
         ("k3", "Here's key concept three. In recessive epistasis, two recessive copies of one gene mask the other gene completely."),
         ("s1", "Step one. Write the four groups. Nine with big B and big C. Three that are little b little b with big C. Three with big B that are little c little c. And one that is recessive for both."),
         ("s2", "Now for step two. We apply the C gene. Any mouse with little c, little c is white. So the group of three, and the group of one, both turn white."),
         ("s3", "Step three. Regroup. Nine black, three brown, and three plus one, four white. That's nine to three to four."),
         ("s4", "Step four. Scale to sixty four pups. Sixty four divided by sixteen is four. So thirty six black, twelve brown, and sixteen white."),
         ("s5", "Bonus question. Of the white mice, what fraction are recessive for both genes? One part out of four white parts. One fourth."),
         ("why", "Why does this happen? Making fur color is a pathway. If the first step is broken, it doesn't matter which color the second gene would have made."),
         ("m1", "A common mistake: expecting four colors in a nine to three to three to one ratio. Epistasis merges two groups. The total is still sixteen, but there are only three colors."),
         ("try", "Your turn. A black mouse, big B little b, big C little c, is crossed with a white mouse that is little b little b, little c little c. What ratio of colors do you expect?"),
         ("pause", PAUSE),
         ("ans1", "The white parent only gives little b, little c. The black parent gives four kinds of gametes equally. So one baby type is black, one is brown, and two have little c, little c, so they're white."),
         ("ans2", "One black, to one brown, to two white."),
         ("recap", "To recap: start from nine to three to three to one, let the masking gene repaint its groups, then regroup and scale."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[it("hook", "BbCc × BbCc black mice → 64 pups: how many black, brown, white?", "bullet"),
               it("q", "B black > b brown · C lets color form · cc = white (albino)", "note")]),
          dict(from_="strat1", section="STRATEGY", items=[it("strat1", "Start from 9 : 3 : 3 : 1 → let cc turn its groups white → regroup → scale", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", items=[it("k1", "Dihybrid: AaBb × AaBb → 9 : 3 : 3 : 1", "bullet"), it("k2", "Epistasis: one gene hides another gene's effect", "bullet"),
               it("k3", "Recessive epistasis: cc masks the B gene completely", "bullet")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Color the 16 boxes", diagram=SQ3, items=[it("s1", "9 B_C_ · 3 bbC_ · 3 B_cc · 1 bbcc"),
               it("s2", "cc → white: B_cc and bbcc turn white", hi=[f"n{i}{j}" for i in range(4) for j in range(4) if mc[i][j][2:] == "cc"]),
               it("s3", "9 black : 3 brown : 4 white", "answer"), it("s4", "64 ÷ 16 = 4 → 36 black · 12 brown · 16 white"),
               it("s5", "White that are bbcc: 1 of 4 parts = ¼", hi=["n33"])]),
          dict(from_="why", section="WHY IT WORKS", items=[it("why", "Color is a pathway: if step C is broken, gene B has nothing to work on", "good")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Expecting 4 colors (9:3:3:1) → epistasis merges groups: 9:3:4", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, items=[it("try", "BbCc (black) × bbcc (white): what color ratio?", "bullet"),
               it("ans1", "Babies: BbCc black · bbCc brown · Bbcc + bbcc white"), it("ans2", "1 black : 1 brown : 2 white", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "9:3:3:1 → masking gene repaints → regroup (9:3:4) → scale", "good")])])

# =====================================================================
# 4. Complementation (National #2 Q11)
# =====================================================================
gene = {"W1": "a", "W2": "b", "W3": "a"}
comp = lambda x, y: gene[x] != gene[y]
check([comp("W1", "W2"), comp("W1", "W3"), comp("W2", "W3")], [True, False, True])
purple = sum(1 for g in (geno(t, s) for t in ["AB", "Ab", "aB", "ab"] for s in ["AB", "Ab", "aB", "ab"]) if "A" in g[:2] and "B" in g[2:])
check(purple, 9)
M = {"M1": 1, "M2": 1, "M3": 3, "M4": 4}; check(len(set(M.values())), 3)
PATH = {"w": 1700, "h": 330, "parts": [
    rect(40, 140, 240, 100, "white", "#ffffff", 40), arrow((300, 190), (640, 190), ACC, None, w=7), lab(470, 120, "enzyme A (gene A)", 32, ACC),
    rect(660, 140, 240, 100, "white", "#ffffff", 40), arrow((920, 190), (1260, 190), ACC, None, w=7), lab(1090, 120, "enzyme B (gene B)", 32, ACC),
    rect(1280, 140, 300, 100, "PURPLE", "#8e44ad", 40, "#ffffff"), lab(810, 300, "broken step anywhere → flower stays white", 30, BAD, show=1)]}
CROSS4 = {"w": 860, "h": 640, "parts": [
    {"k": "table", "at": [80, 40], "cw": 350, "ch": 90, "head": True, "rows": [["Cross", "Babies"], ["W1 × W2", "purple"], ["W1 × W3", "white"], ["W2 × W3", "purple"]]},
    lab(430, 470, "W1 = aaBB   W2 = AAbb", 34, ACC, show=1), lab(430, 530, "F1 = AaBb → purple", 34, GOOD, show=1),
    rect(140, 570, 580, 60, "gene A: W1, W3   ·   gene B: W2", "#e1f3e8", 30, GOOD, show=4)]}
lesson(n=4, slug="complementation-test", title="Two White Flowers Make Purple? The Complementation Test", topic="complementation tests and the 9:7 ratio",
  tags=["complementation", "complementation test", "9:7 ratio", "gene pathway", "recessive mutation"],
  lines=[("hook", "Cross two white flowers, and get all purple babies! It sounds like magic. But it tells scientists something very important about genes."),
         ("q", "A plant normally has purple flowers. Scientists find three white mutants, W one, W two, and W three. Each white color is recessive. W one crossed with W two gives purple. W one with W three gives white. W two with W three gives purple. How many genes are broken?"),
         ("strat1", "Our strategy: think of purple color as a pathway that needs every gene working. Then read each cross as a test. Purple babies mean different genes. White babies mean the same gene."),
         ("k1", "Here's key concept one. Purple pigment is made in steps. Each step needs an enzyme, made by a different gene."),
         ("k2", "Here's key concept two. A recessive mutant needs two broken copies to show. One working copy is enough."),
         ("k3", "Key concept three. Complementation. If two mutants are broken in different genes, each parent supplies the working copy the other one lacks."),
         ("s1", "Step one. W one times W two gives purple. They complement, so they are broken in different genes."),
         ("s2", "Let's write it out. W one is little a little a, big B big B. W two is big A big A, little b little b. Their babies are big A little a, big B little b. Both steps work. Purple!"),
         ("s3", "Step two. W one times W three gives white. No complementation. So W three is broken in the same gene as W one."),
         ("s4", "Step three. W two times W three gives purple. Different genes, which agrees."),
         ("s5", "So there are two groups. W one and W three share one gene, and W two has the other. Two genes."),
         ("s6", "Bonus. Self cross the purple babies. Only plants with at least one big A and one big B are purple. Nine out of sixteen. The other seven are white. Nine to seven."),
         ("m1", "A common mistake: thinking purple babies mean the mutations repaired each other. Purple means different genes, each covered by a good copy from the other parent."),
         ("try", "Your turn. Four white mutants. M one crossed with M two gives white. Every other pair gives purple. How many genes are involved?"),
         ("pause", PAUSE),
         ("ans1", "M one and M two fail to complement, so they share a gene. M three and M four complement with everyone."),
         ("ans2", "So the groups are M one and M two, then M three, then M four. Three genes."),
         ("recap", "To recap: in a complementation test, purple babies mean different genes, and white babies mean the same gene. Count the groups to count the genes."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", diagram={"w": 860, "h": 640, "parts": CROSS4["parts"][:1]}, items=[it("hook", "White × white → all PURPLE babies?!", "bullet"),
               it("q", "3 recessive white mutants. How many genes are broken?", "note")]),
          dict(from_="strat1", section="STRATEGY", items=[it("strat1", "Color = a pathway. Read each cross as a test:", "good"),
               it("strat1", "Purple babies → DIFFERENT genes · white babies → SAME gene", "bullet", frac=.6)]),
          dict(from_="k1", section="KEY CONCEPTS", wide=True, diagram=PATH, items=[it("k1", "Pigment is made step by step; each step needs one gene's enzyme", "bullet"),
               it("k2", "Recessive mutant: one working copy is enough", "bullet"), it("k3", "Complementation: each parent covers the other's broken gene", "good")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Read the crosses", diagram=CROSS4, items=[it("s1", "W1 × W2 → purple: different genes", hi=["row1"]),
               it("s2", "aaBB × AAbb → AaBb: both steps work"), it("s3", "W1 × W3 → white: SAME gene", hi=["row2"]),
               it("s4", "W2 × W3 → purple: different ✓", hi=["row3"]), it("s5", "2 groups → 2 genes", "answer"),
               it("s6", "AaBb selfed: A_B_ purple 9 : white 7")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ “The mutations repaired each other” → purple means different genes, each covered by a good copy", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, items=[it("try", "M1 × M2 → white; every other pair → purple. How many genes?", "bullet"),
               it("ans1", "M1, M2 share a gene; M3 and M4 complement everyone"), it("ans2", "Groups {M1, M2} {M3} {M4} → 3 genes", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Purple → different genes · white → same gene · count the groups", "good")])])

# =====================================================================
# 5. X-linked recessive colour blindness (National #2 Q67, National #1 Q71)
# =====================================================================
XB, Xb, Y = "Xᴮ", "Xᵇ", "Y"
kids = [(m, d) for m in (XB, Xb) for d in (XB, Y)]
aff = lambda m, d: m == Xb and (d == Y or d == Xb)
sons = [k for k in kids if k[1] == Y]; dau = [k for k in kids if k[1] != Y]
check(F(sum(aff(*k) for k in sons), len(sons)), F(1, 2)); check(F(sum(aff(*k) for k in dau), len(dau)), 0)
check(F(sum(aff(*k) and k[1] == Y for k in kids), len(kids)), F(1, 4))
k2 = [(m, d) for m in (XB, Xb) for d in (Xb, Y)]
check(F(sum(aff(*k) for k in k2 if k[1] != Y), 2), F(1, 2)); check(F(sum(aff(*k) for k in k2), 4), F(1, 2))
FAM5 = {"w": 860, "h": 660, "parts": [wire((210, 90), (430, 90)), wire((320, 90), (320, 250)),
    per(210, 90, "m", "aff", "her father", g=f"{Xb}Y", id="gf", gs=30), per(430, 90, "f", "un", ""), wire((320, 250), (540, 250)), wire((430, 250), (430, 440)),
    per(320, 250, "f", "car", "the woman", id="mom"), per(540, 250, "m", "un", "husband", id="dad"),
    per(350, 500, "m", "unk", "son?"), per(510, 500, "f", "unk", "daughter?")]}
FAM5b = {"w": 860, "h": 660, "parts": FAM5["parts"] + [lab(270, 350, f"{XB}{Xb}", 32, ACC, show=0), lab(590, 350, f"{XB}Y", 32, ACC, show=1)]}
SQ5 = {"w": 860, "h": 640, "parts": punnett(170, 40, 180, [XB, Xb], [XB, Y], cells=[[f"{XB}{XB}", f"{XB}{Xb}"], [f"{XB}Y", f"{Xb}Y"]], size=40, pre="x",
        fills=[["#ffffff", "#f3e6f7"], ["#ffffff", "#2a2440"]], tcs=[[INK, INK], [INK, "#ffffff"]]) +
        [lab(130, 40 + 126 + 90, "daughters", 26, MUTED, "right"), lab(130, 40 + 126 + 270, "sons", 26, MUTED, "right")]}
lesson(n=5, slug="x-linked-colorblind", title="Color Blindness in the Family: X-Linked Odds, Step by Step", topic="X-linked recessive inheritance and conditional probability",
  tags=["X-linked recessive", "sex-linked traits", "color blindness", "carrier", "Punnett square", "pedigree"],
  lines=[("hook", "A woman with normal vision has a color blind father. She marries a man with normal vision. Could their children be color blind?"),
         ("q", "We'll find her genotype, the chance that a son is color blind, the chance that their next child is a color blind son, and the chance that a daughter is color blind."),
         ("strat1", "Our strategy: track the X chromosomes. Find the mother's genotype from her father, then make a Punnett square with X and Y."),
         ("k1", "Here's key concept one. Red green color blindness is X linked recessive. The gene sits on the X chromosome."),
         ("k2", "Key concept two. Females have two X chromosomes, so one normal copy covers a broken one. Males have only one X, so a single broken copy shows."),
         ("k3", "Key concept three. A father gives his X to every daughter, and his Y to every son. Sons get their X from their mother."),
         ("s1", "Step one. Her father is color blind. He gave her his broken X. She has normal vision, so her other X is normal. She is a carrier."),
         ("s2", "Her husband has normal vision. A normal X, and a Y."),
         ("s3", "Step two. The Punnett square. Mom's two X chromosomes go across the top. Dad's X and Y go down the side."),
         ("s4", "The daughters all get dad's normal X. So they all have normal vision. The chance a daughter is color blind is zero."),
         ("s5", "The sons get a normal X or a broken X from mom. So the chance a son is color blind is one half."),
         ("s6", "But the chance their next child is a color blind son is one box out of four. One fourth."),
         ("why", "Why the difference? Asking about a son means we already know it's a boy. Asking about the next child also includes the chance of having a boy."),
         ("m1", "A common mistake: thinking a son can inherit color blindness from his father. A father passes his Y to sons, never his X."),
         ("m2", "Another one: mixing up one half and one fourth. Read carefully. Is the question about a son, or about any child?"),
         ("try", "Your turn. A color blind man marries a carrier woman. What fraction of their daughters will be color blind? And what's the chance any child is color blind?"),
         ("pause", PAUSE),
         ("ans1", "Dad gives his broken X to every daughter. Mom gives a broken X half the time. So half the daughters are color blind!"),
         ("ans2", "Sons get mom's X, so half the sons are color blind too. Overall, one half of all children."),
         ("recap", "To recap: track the X chromosomes. Sons get their X from mom. And read whether the question is about a son, or about any child."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", diagram=FAM5, items=[it("hook", "Carrier? mom × normal dad → color blind kids?", "bullet"),
               it("q", "Find: her genotype · P(son CB) · P(next child = CB son) · P(daughter CB)", "note")]),
          dict(from_="strat1", section="STRATEGY", items=[it("strat1", "Track the X chromosomes: grandfather → mother → Punnett square with X and Y", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", items=[it("k1", "Color blindness: X-linked recessive", "bullet"), it("k2", "Females XX: one good copy covers · males XY: one bad copy shows", "bullet"),
               it("k3", "Dad → X to daughters, Y to sons · sons' X comes from MOM", "good")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Step 1: genotypes", diagram=FAM5b, items=[it("s1", f"Her father {Xb}Y gave her {Xb} → she is {XB}{Xb} (carrier)", hi=["gf", "mom"]),
               it("s2", f"Husband: {XB}Y", hi=["dad"])]),
          dict(from_="s3", section="WORKED SOLUTION", head="Step 2: the Punnett square", diagram=SQ5, items=[it("s3", f"Mom {XB}, {Xb} across · Dad {XB}, Y down"),
               it("s4", "P(daughter color blind) = 0", hi=["x00", "x01"]), it("s5", "P(son color blind) = ½", hi=["x10", "x11"]),
               it("s6", "P(next child is a CB son) = ¼", "answer", hi=["x11"])]),
          dict(from_="why", section="WHY IT WORKS", items=[it("why", "“A son” = we already know it's a boy (2 boxes). “Next child” = all 4 boxes.", "good")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Son inherits it from dad → dad gives sons his Y, never his X", "warn"), it("m2", "✗ Mixing ½ (a son) with ¼ (any child)", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, items=[it("try", f"Color blind man ({Xb}Y) × carrier ({XB}{Xb}): P(daughter CB)? P(child CB)?", "bullet"),
               it("ans1", f"Daughters: {Xb} from dad + {XB} or {Xb} → ½"), it("ans2", "Sons ½ too → any child: ½", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Track the X's · sons' X comes from mom · son vs. any child", "good")])])

# =====================================================================
# 6. Pedigree detective (National #2 Q14, Q77)
# =====================================================================
check(F(2, 3) * F(1, 2) * F(1, 2), F(1, 6)); check(F(2, 3) * F(1, 2), F(1, 3))
PED6 = {"w": 860, "h": 700, "parts": [wire((300, 80), (560, 80)), wire((430, 80), (430, 230)), wire((180, 230), (620, 230)),
    wire((180, 230), (180, 290)), wire((400, 230), (400, 290)), wire((620, 230), (620, 290)),
    per(300, 80, "m", "un", "I-1", id="I1"), per(560, 80, "f", "un", "I-2", id="I2"),
    per(180, 330, "m", "un", "II-1"), per(400, 330, "f", "aff", "II-2", id="II2"), per(620, 330, "f", "un", "II-3", id="II3"),
    wire((620, 330), (810, 330)), per(810, 330, "m", "car", "carrier", id="hus"), wire((715, 330), (715, 580)), per(715, 620, "m", "unk", "III-1", id="kid")]}
PED6b = {"w": 860, "h": 700, "parts": PED6["parts"] + [lab(300, 190, "Aa", 32, GOOD, show=3), lab(560, 190, "Aa", 32, GOOD, show=3), lab(400, 440, "aa", 32, GOOD, show=3),
    lab(590, 440, "AA or Aa?", 28, BAD, show=3), lab(810, 440, "Aa", 32, GOOD, show=3)]}
SQ6 = {"w": 860, "h": 640, "parts": punnett(190, 40, 170, ["A", "a"], ["A", "a"], size=42, pre="d", fills=[["#ffffff", "#f3e6f7"], ["#f3e6f7", "#2a2440"]],
        tcs=[[INK, INK], [INK, "#ffffff"]]) + [wire((190 + 340 + 25, 40 + 119 + 170 + 25), (190 + 510 - 25, 40 + 119 + 340 - 25), color=BAD, w=10, show=0),
        wire((190 + 510 - 25, 40 + 119 + 170 + 25), (190 + 340 + 25, 40 + 119 + 340 - 25), color=BAD, w=10, show=0),
        lab(445, 600, "healthy → 3 boxes left, 2 are carriers", 32, GOOD, show=0)]}
lesson(n=6, slug="pedigree-detective", title="Pedigree Detective: Rule Out Every Pattern, Then Find the Odds", topic="pedigree analysis, ruling out inheritance modes and conditional probability",
  tags=["pedigree", "pedigree analysis", "autosomal recessive", "carrier probability", "two thirds", "inheritance patterns"],
  lines=[("hook", "Two healthy parents have a daughter with a rare trait. Their healthy younger daughter marries a man who is a known carrier. What's the chance their baby has the trait? Let's be pedigree detectives."),
         ("q", "Here is the family. In generation one, two unaffected parents. In generation two, an unaffected son, an affected daughter, and an unaffected daughter who marries a carrier."),
         ("strat1", "Our strategy: test all four inheritance patterns, and rule out the ones that break a rule. Then use what's left to find each person's genotype, and multiply the chances."),
         ("k1", "Key concept one. A dominant trait can't appear in a child unless a parent has it."),
         ("k2", "Key concept two. For an X linked recessive trait, an affected daughter must have an affected father."),
         ("k3", "Here's key concept three. If we know someone does not have the trait, we cross out the impossible genotypes before computing chances."),
         ("s1", "Step one. Could it be autosomal dominant? The affected daughter has two unaffected parents. Ruled out."),
         ("s2", "X linked dominant? That also needs an affected parent. Ruled out."),
         ("s3", "X linked recessive? The affected daughter's father is unaffected. He can't give her a broken X. Ruled out."),
         ("s4", "That leaves autosomal recessive. The affected daughter is little a little a, so both parents are carriers, big A little a."),
         ("s5", "Step two. The healthy sister. A carrier cross gives big A big A, two big A little a, and little a little a. She is healthy, so cross out little a little a. Two of the three remaining boxes are carriers. Two thirds."),
         ("s6", "Step three. Her baby is affected only if she is a carrier, and she passes little a, and her husband passes little a. Two thirds, times one half, times one half."),
         ("s7", "That's two out of twelve, which is one sixth."),
         ("m1", "A common mistake: saying the sister is a carrier with chance one half. Once we know she's healthy, only three boxes remain, and two are carriers."),
         ("m2", "Another one: forgetting to multiply by her chance of being a carrier at all."),
         ("try", "Here is one for you to try. Suppose the healthy sister married a man who has the trait. What's the chance their baby has it?"),
         ("pause", PAUSE),
         ("ans1", "He is little a little a, so he always passes little a. She is a carrier two thirds of the time, and then passes little a half the time."),
         ("ans2", "Two thirds times one half. One third."),
         ("recap", "To recap: rule out patterns using the family's clues, cross out impossible genotypes, then multiply the chances along the chain."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", diagram=PED6, items=[it("hook", "P(III-1 has the trait)?", "bullet", hi=["kid"]),
               it("q", "Unaffected parents · affected daughter II-2 · II-3 marries a carrier", "note")]),
          dict(from_="strat1", section="STRATEGY", items=[it("strat1", "Rule out patterns → assign genotypes → multiply along the chain", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", items=[it("k1", "Dominant: an affected child needs an affected parent", "bullet"),
               it("k2", "X-linked recessive: an affected daughter needs an affected father", "bullet"), it("k3", "Known healthy → cross out impossible genotypes first", "good")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Step 1: rule out patterns", diagram=PED6b, items=[it("s1", "Autosomal dominant ✗ (parents unaffected)", "warn", hi=["I1", "I2"]),
               it("s2", "X-linked dominant ✗", "warn"), it("s3", "X-linked recessive ✗ (father I-1 unaffected)", "warn", hi=["I1", "II2"]),
               it("s4", "Autosomal recessive ✓ → I-1, I-2 = Aa", "good", hi=["II2"])]),
          dict(from_="s5", section="WORKED SOLUTION", head="Steps 2–3: the odds", diagram=SQ6, items=[it("s5", "II-3 is healthy → cross out aa → P(Aa) = ⅔", hi=["d01", "d10"]),
               it("s6", "P = ⅔ (carrier) × ½ (she passes a) × ½ (he passes a)"), it("s7", "= 2/12 = 1/6", "answer")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ P(carrier) = ½ → healthy leaves 3 boxes: ⅔", "warn"), it("m2", "✗ Forgetting the ⅔ in the chain", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, items=[it("try", "II-3 marries an AFFECTED man (aa). P(baby affected)?", "bullet"),
               it("ans1", "He always passes a · she: ⅔ carrier × ½"), it("ans2", "⅔ × ½ = ⅓", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Rule out → cross out → multiply along the chain", "good")])])

# =====================================================================
# 7. DNA -> mRNA -> protein (National #1 Q28, Q43; National #2 Q47, Q49)
# =====================================================================
tmpl = "TACGGACTTATT"                    # written 3' -> 5'
mrna = "".join(RNA_PAIR[b] for b in tmpl)  # 5' -> 3'
coding = mrna.replace("U", "T")
check(mrna, "AUGCCUGAAUAA"); check(translate(mrna), ["Met", "Pro", "Glu", "Stop"])
check("".join({"A": "U", "U": "A", "G": "C", "C": "G"}[b] for b in "CCU"), "GGA")  # anticodon 3'-GGA-5'
t2 = "TACAAACCGACT"; m2 = "".join(RNA_PAIR[b] for b in t2)
check(m2, "AUGUUUGGCUGA"); check(translate(m2), ["Met", "Phe", "Gly", "Stop"])
sp = lambda s: " ".join(s[i:i + 3] for i in range(0, len(s), 3))
DNA7 = {"w": 1700, "h": 400, "parts": seq(300, 30, sp(tmpl), 66, "template", ("3′", "5′"), id="tm") +
        seq(300, 150, sp(mrna), 66, "mRNA", show=0) + seq(300, 270, sp(coding), 66, "coding", show=1)}
PEP7 = {"w": 1700, "h": 400, "parts": seq(300, 40, sp(mrna), 66, "mRNA") +
        [rect(300 + i * 221, 170, 190, 70, n, ["#d7c5f2", "#bcd3f5", "#f6c1b8", "#fbe5e1"][i], 34, INK if i < 3 else BAD, show=0 if i == 0 else 1) for i, n in enumerate(["Met", "Pro", "Glu", "STOP"])] +
        seq(521, 300, "GGA", 66, "anticodon", ("3′", "5′"), show=3)}
lesson(n=7, slug="dna-to-protein", title="From DNA to Protein: Read the Strands in the Right Direction", topic="transcription, translation, antiparallel strands and the codon table",
  tags=["transcription", "translation", "mRNA", "codon", "anticodon", "antiparallel", "central dogma", "DNA"],
  lines=[("hook", "Here is a stretch of DNA. Can you turn it into a protein? The trick is reading the strands in the right direction."),
         ("q", "The template strand reads three prime, T A C, G G A, C T T, A T T, five prime. Find the messenger RNA, the coding strand, the amino acids, and the anticodon for the second codon."),
         ("strat1", "Here is our strategy. We pair up every base, keep the strands antiparallel, split the messenger RNA into codons, then look each codon up in the table."),
         ("k1", "Key concept one. Base pairing. In DNA, A pairs with T, and G pairs with C. In RNA, U takes the place of T."),
         ("k2", "Key concept two. Strands are antiparallel. If one runs three prime to five prime, its partner runs five prime to three prime."),
         ("k3", "Key concept three. RNA polymerase reads the template three prime to five prime, and builds the RNA five prime to three prime."),
         ("s1", "Step one. Pair each template base. T pairs with A, A with U, C with G. The messenger RNA is five prime, A U G, C C U, G A A, U A A, three prime."),
         ("s2", "Now for step two. The coding strand matches the messenger RNA, but with T instead of U. Five prime, A T G, C C T, G A A, T A A, three prime."),
         ("s3", "Step three. Read the codons from the five prime end. A U G is methionine, the start codon."),
         ("s4", "C C U is proline. G A A is glutamic acid. And U A A is a stop codon."),
         ("s5", "So the peptide is methionine, proline, glutamic acid. Three amino acids."),
         ("s6", "Now for step four. The anticodon for C C U pairs with it antiparallel. It is three prime, G G A, five prime."),
         ("m1", "A common mistake: writing the RNA in the same direction as the template. They are antiparallel, so the ends flip."),
         ("m2", "Another one: putting T in RNA. RNA uses U."),
         ("try", "Now it's your turn. The template strand is three prime, T A C, A A A, C C G, A C T, five prime. What's the peptide?"),
         ("pause", PAUSE),
         ("ans1", "The messenger RNA starts at the five prime end. First, A U G. Then, U U U. Then, G G C. And last, U G A."),
         ("ans2", "Methionine, phenylalanine, glycine, then stop."),
         ("recap", "To recap: pair the bases, keep the strands antiparallel, read codons from the five prime end, and stop at the stop codon."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", wide=True, diagram={"w": 1700, "h": 400, "parts": seq(300, 150, sp(tmpl), 66, "template", ("3′", "5′"))},
               items=[it("hook", "Template 3′-TAC GGA CTT ATT-5′ → protein?", "bullet"), it("q", "Find: mRNA · coding strand · amino acids · anticodon of codon 2", "note")]),
          dict(from_="strat1", section="STRATEGY", items=[it("strat1", "Pair bases → keep antiparallel → split into codons → look up the table", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", items=[it("k1", "A–T, G–C in DNA · RNA uses U instead of T", "bullet"), it("k2", "Antiparallel: 3′→5′ pairs with 5′→3′", "bullet"),
               it("k3", "RNA polymerase reads template 3′→5′, builds RNA 5′→3′", "good")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Steps 1–2: pair the bases", wide=True, diagram=DNA7, items=[it("s1", "mRNA 5′-AUG CCU GAA UAA-3′"),
               it("s2", "Coding 5′-ATG CCT GAA TAA-3′ (= mRNA with T)")]),
          dict(from_="s3", section="WORKED SOLUTION", head="Steps 3–4: translate", wide=True, diagram=PEP7, items=[it("s3", "AUG = Met (start)"),
               it("s4", "CCU = Pro · GAA = Glu · UAA = STOP"), it("s5", "Peptide: Met–Pro–Glu", "answer"), it("s6", "Anticodon for CCU: 3′-GGA-5′")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ RNA written in the template's direction → the ends flip", "warn"), it("m2", "✗ T in RNA → use U", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, items=[it("try", "Template 3′-TAC AAA CCG ACT-5′ → peptide?", "bullet"),
               it("ans1", "mRNA 5′-AUG UUU GGC UGA-3′"), it("ans2", "Met–Phe–Gly–stop", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Pair → antiparallel → read 5′→3′ in codons → stop at STOP", "good")])])

# =====================================================================
# 8. Classify mutations (National #2 Q32, Q33, Q35, Q72, Q78)
# =====================================================================
wt = "AUGGAAUGGCAUUAA"
check(translate(wt), ["Met", "Glu", "Trp", "His", "Stop"])
mut = {"silent": wt[:3] + "GAG" + wt[6:], "missense": wt[:3] + "GUA" + wt[6:], "nonsense": wt[:6] + "UGA" + wt[9:],
       "frameshift": wt[:3] + wt[4:], "inframe": wt[:3] + wt[6:]}
check(translate(mut["silent"]), translate(wt)); check(translate(mut["missense"])[1], "Val"); check(translate(mut["nonsense"]), ["Met", "Glu", "Stop"])
check(translate(mut["frameshift"])[:4], ["Met", "Asn", "Gly", "Ile"]); check(translate(mut["inframe"]), ["Met", "Trp", "His", "Stop"])
ins = wt[:3] + "A" + wt[3:]; check(translate(ins + "A")[:5], ["Met", "Arg", "Met", "Ala", "Leu"])
def row8(y, m, name, show, ids):
    return seq(260, y, sp(m), 52, name, show=show, id=ids)
MUT8 = {"w": 1700, "h": 545, "parts": row8(20, wt, "normal", None, "wt") + [lab(1250, 46, "Met Glu Trp His ■", 30, MUTED, "left")] +
        row8(110, mut["silent"], "1", 0, "m1") + [lab(1250, 136, "Met Glu Trp His ■  silent", 30, GOOD, "left", show=0)] +
        row8(200, mut["missense"], "2", 1, "m2") + [lab(1250, 226, "Met Val Trp His ■  missense", 30, ACC, "left", show=1)] +
        row8(290, mut["nonsense"], "3", 2, "m3") + [lab(1250, 316, "Met Glu ■  nonsense", 30, BAD, "left", show=2)] +
        row8(380, mut["frameshift"], "4", 3, "m4") + [lab(1250, 406, "Met Asn Gly Ile…  frameshift", 30, BAD, "left", show=3)] +
        row8(470, mut["inframe"], "5", 4, "m5") + [lab(1250, 496, "Met Trp His ■  in-frame", 30, ACC, "left", show=4)]}
for p in MUT8["parts"]:
    if p["k"] == "label" and p["s"] in ("5′", "3′") and p.get("show") is not None: p["s"] = ""
lesson(n=8, slug="classify-mutations", title="Silent, Missense, Nonsense, or Frameshift? Classify Five Mutations", topic="point mutations, frameshifts and their effect on proteins",
  tags=["mutations", "silent mutation", "missense", "nonsense mutation", "frameshift", "codon", "sickle cell"],
  lines=[("hook", "One letter can change everything, or nothing at all. Let's classify five mutations in the same gene, and see what each one does to the protein."),
         ("q", "The normal messenger RNA is A U G, G A A, U G G, C A U, U A A. That codes methionine, glutamic acid, tryptophan, histidine, then stop."),
         ("strat1", "Our strategy: line up the codons, make the change, re read the codons from the start, and compare the new protein with the old one."),
         ("k1", "Key concept one. A substitution swaps one base. It can be silent, with the same amino acid. Missense, with a different amino acid. Or nonsense, with an early stop."),
         ("k2", "Here's key concept two. Inserting or deleting bases shifts the reading frame, unless the number is a multiple of three."),
         ("k3", "Key concept three. The genetic code is redundant. Several codons can code the same amino acid. That's why silent mutations exist."),
         ("s1", "Mutation one. G A A becomes G A G. Both are glutamic acid. The protein doesn't change. Silent."),
         ("s2", "Mutation two. G A A becomes G U A. That's valine instead of glutamic acid. Missense. The same kind of swap causes sickle cell anemia."),
         ("s3", "Mutation three. U G G becomes U G A. That's a stop codon. The protein ends early, after just two amino acids. Nonsense."),
         ("s4", "Mutation four. Delete the first G of the second codon. Now every codon after it shifts. A A U, G G C, A U U. Asparagine, glycine, isoleucine. Frameshift."),
         ("s5", "Mutation five. Delete all three bases, G A A. The frame stays in step. We just lose one amino acid. Methionine, tryptophan, histidine."),
         ("why", "So which one is usually the worst? The frameshift or the nonsense, because everything after the change is lost or scrambled."),
         ("m1", "A common mistake: calling every deletion a frameshift. Deleting three bases removes one codon, and the frame stays the same."),
         ("try", "Your turn. Insert one A right after the start codon. What happens to the protein?"),
         ("pause", PAUSE),
         ("ans1", "The messenger RNA becomes A U G, A G A, A U G, G C A, U U A, and so on."),
         ("ans2", "Methionine, arginine, methionine, alanine, leucine. Every codon after the insertion changes. It's a frameshift."),
         ("recap", "To recap: substitutions can be silent, missense, or nonsense. Insertions and deletions shift the frame, unless they come in threes."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", wide=True, diagram={"w": 1700, "h": 300, "parts": seq(260, 60, sp(wt), 62, "normal") + [lab(850, 230, "Met – Glu – Trp – His – STOP", 40, INK)]},
               items=[it("hook", "Classify 5 mutations of the same gene", "bullet"), it("q", "Normal: 5′-AUG GAA UGG CAU UAA-3′", "note")]),
          dict(from_="strat1", section="STRATEGY", items=[it("strat1", "Make the change → re-read codons from the START → compare proteins", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", items=[it("k1", "Substitution → silent · missense · nonsense", "bullet"), it("k2", "Insertion/deletion → frameshift, unless a multiple of 3", "bullet"),
               it("k3", "Redundant code: many codons → same amino acid", "good")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Five mutations, one gene", wide=True, diagram=MUT8, items=[it("s1", "1. GAA → GAG: Glu → Glu · SILENT"),
               it("s2", "2. GAA → GUA: Glu → Val · MISSENSE"), it("s3", "3. UGG → UGA: Trp → STOP · NONSENSE"), it("s4", "4. Delete one G → AAU GGC AUU… · FRAMESHIFT"),
               it("s5", "5. Delete GAA → lose one amino acid · IN-FRAME")]),
          dict(from_="why", section="WHY IT MATTERS", items=[it("why", "Frameshift and nonsense usually do the most damage: everything after the change is lost or scrambled", "good")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ “Every deletion is a frameshift” → 3 bases = one codon lost, frame kept", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, items=[it("try", "Insert one A right after AUG. What happens?", "bullet"),
               it("ans1", "AUG AGA AUG GCA UUA …"), it("ans2", "Met–Arg–Met–Ala–Leu… FRAMESHIFT", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Substitution: silent / missense / nonsense · indels shift the frame unless in 3s", "good")])])

# =====================================================================
# 9. PCR doubling (National #2 Q52-Q56, Q63, Q74)
# =====================================================================
check(5 * 2 ** 10, 5120); n_ = next(n for n in range(40) if 5 * 2 ** n >= 1_000_000); check(n_, 18)
check(2 ** 17, 131072); check(2 ** 18, 262144); check(5 * 2 ** 18, 1310720); check(3 * 2 ** 12, 12288)
def ty(T): return 360 - (T - 40) * 5.2
cyc = []
for c in range(3):
    x = 100 + c * 500
    cyc += [(x, ty(72)), (x + 40, ty(95)), (x + 160, ty(95)), (x + 200, ty(55)), (x + 320, ty(55)), (x + 350, ty(72)), (x + 500, ty(72))]
PCR9 = {"w": 1700, "h": 400, "parts": [wire((90, 380), (1640, 380), w=4, color=MUTED), wire((90, 380), (90, 20), w=4, color=MUTED),
    {"k": "curve", "pts": [list(p) for p in cyc], "color": BAD, "w": 8},
    lab(240, ty(95) - 30, "95 °C denature", 30, BAD, show=0), lab(360, ty(55) + 40, "55 °C anneal", 30, ACC, show=1), lab(560, ty(72) + 45, "72 °C extend", 30, GOOD, show=2),
    lab(50, 200, "°C", 28, MUTED), lab(1600, 400 - 30, "time", 26, MUTED)]}
BARS = {"w": 860, "h": 640, "parts": [wire((80, 600), (820, 600), w=4, color=MUTED)] +
    [rect(100 + i * 120, 600 - 5 * 2 ** i * 3.5, 90, 5 * 2 ** i * 3.5, None, "#bcd3f5", show=0) for i in range(6)] +
    [lab(145 + i * 120, 600 - 5 * 2 ** i * 3.5 - 24, str(5 * 2 ** i), 28, INK, show=0) for i in range(6)] +
    [lab(145 + i * 120, 625, f"cycle {i}", 22, MUTED) for i in range(6)]}
lesson(n=9, slug="pcr-doubling", title="PCR by the Numbers: How Many Cycles to a Million Copies?", topic="PCR steps, temperatures and exponential doubling",
  tags=["PCR", "polymerase chain reaction", "Taq polymerase", "DNA amplification", "denaturation", "annealing", "extension"],
  lines=[("hook", "A crime lab has only five copies of a DNA sample. That's far too little to study. P C R can turn it into millions. But how many cycles does it take?"),
         ("q", "Starting with five copies, and assuming perfect doubling, how many copies are there after ten cycles? And how many cycles until we pass one million?"),
         ("strat1", "Our strategy: understand one cycle, notice that every cycle doubles the DNA, then use powers of two."),
         ("k1", "Here's key concept one: denaturation. Heat to about ninety five degrees Celsius, and the two DNA strands separate."),
         ("k2", "Key concept two. Annealing. Cool to about fifty five degrees, so short primers stick to each strand."),
         ("k3", "Key concept three. Extension. At seventy two degrees, Taq polymerase adds nucleotides to the primers, building new strands five prime to three prime."),
         ("s1", "Step one. One cycle copies every strand, so the number of DNA molecules doubles."),
         ("s2", "Step two. After n cycles, the copies equal the starting number, times two to the n."),
         ("s3", "After ten cycles, that's five times two to the tenth. Two to the tenth is one thousand twenty four. So, five thousand one hundred twenty copies."),
         ("s4", "Step three. To reach one million, divide by five. We need two to the n to be at least two hundred thousand."),
         ("s5", "Two to the seventeenth is about one hundred thirty one thousand. Not enough. Two to the eighteenth is about two hundred sixty two thousand. Eighteen cycles!"),
         ("s6", "Check. Five times two hundred sixty two thousand is about one point three million."),
         ("why", "Why Taq polymerase? It comes from bacteria that live in hot springs, so it survives the ninety five degree steps in every cycle."),
         ("m1", "A common mistake: adding instead of doubling. Ten cycles is not five plus twenty. It's five times one thousand twenty four."),
         ("m2", "Another one: thinking P C R needs helicase to unzip the DNA. In P C R, heat separates the strands instead."),
         ("try", "Your turn. Start with three copies. How many copies are there after twelve cycles?"),
         ("pause", PAUSE),
         ("ans1", "Two to the twelfth is four thousand ninety six."),
         ("ans2", "Three times four thousand ninety six is twelve thousand two hundred eighty eight copies."),
         ("recap", "To recap: each P C R cycle is denature, anneal, extend, and it doubles the DNA. Copies equal the start, times two to the n."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[it("hook", "5 copies of DNA → over 1,000,000?", "bullet"),
               it("q", "Copies after 10 cycles? Cycles to pass one million?", "note")]),
          dict(from_="strat1", section="STRATEGY", items=[it("strat1", "One cycle → it doubles → powers of 2", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", wide=True, diagram=PCR9, items=[it("k1", "Denature ~95 °C: strands separate", "bullet"),
               it("k2", "Anneal ~55 °C: primers stick", "bullet"), it("k3", "Extend 72 °C: Taq polymerase builds 5′→3′", "bullet")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Each cycle doubles", diagram=BARS, items=[it("s1", "1 cycle → × 2"), it("s2", "Copies = start × 2ⁿ", "good"),
               it("s3", "5 × 2¹⁰ = 5 × 1024 = 5120", "answer"), it("s4", "1,000,000 ÷ 5 → need 2ⁿ ≥ 200,000"),
               it("s5", "2¹⁷ = 131,072 ✗ · 2¹⁸ = 262,144 ✓ → 18 cycles", "answer"), it("s6", "5 × 262,144 = 1,310,720 ✓")]),
          dict(from_="why", section="WHY IT WORKS", items=[it("why", "Taq polymerase comes from hot-spring bacteria: it survives 95 °C every cycle", "good")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Adding: 5 + 2×10 → multiply: 5 × 2¹⁰", "warn"), it("m2", "✗ PCR needs helicase → heat separates the strands", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, items=[it("try", "Start with 3 copies. Copies after 12 cycles?", "bullet"),
               it("ans1", "2¹² = 4096"), it("ans2", "3 × 4096 = 12,288 copies", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Denature → anneal → extend = ×2 · copies = start × 2ⁿ", "good")])])

# =====================================================================
# 10. Sanger sequencing gel (National #2 Q58, Q60, Q80)
# =====================================================================
new = "GATTCAG"; temp35 = "".join(PAIR[b] for b in new); temp53 = temp35[::-1]
check(temp35, "CTAAGTC"); check(temp53, "CTGAATC")
new2 = "TGCAA"; check("".join(PAIR[b] for b in new2), "ACGTT"); check("".join(PAIR[b] for b in new2)[::-1], "TTGCA")
LANES = "ACGT"
def gel(readout, show_from=None):
    parts = [rect(110 + i * 160, 40, 120, 560, None, "#eef0f6", stroke=False) for i in range(4)] + [lab(170 + i * 160, 20, f"dd{b}", 30, BASE[b]) for i, b in enumerate(LANES)]
    parts += [lab(740, 70, "− (long)", 26, MUTED, "left"), lab(740, 570, "+ (short)", 26, MUTED, "left")]
    for k, b in enumerate(readout):
        y = 540 - k * 66; i = LANES.index(b)
        parts.append(rect(118 + i * 160, y, 104, 26, None, BASE[b], stroke=False, id=f"b{k}", r=6))
    return parts
GEL10 = {"w": 880, "h": 640, "parts": gel(new) + [arrow((60, 560), (60, 120), ACC, None, w=6), lab(60, 600, "read up", 24, ACC)]}
lesson(n=10, slug="sanger-gel", title="Read a Sanger Sequencing Gel, Then Find the Template", topic="Sanger sequencing, dideoxy nucleotides and antiparallel strands",
  tags=["Sanger sequencing", "dideoxynucleotide", "DNA sequencing", "gel electrophoresis", "template strand", "antiparallel"],
  lines=[("hook", "This gel holds a secret DNA sequence. Four lanes, and a ladder of bands. Can you read it? Let's decode a Sanger sequencing gel."),
         ("q", "In this gel, each lane got a different stopper: A, C, G, or T. Read the new strand, then write the template strand it was copied from."),
         ("strat1", "Our strategy: understand why each band stops where it does. Then read from the bottom, the shortest band, up to the top. Finally, pair the bases to get the template."),
         ("k1", "Key concept one. Sanger sequencing copies DNA like P C R, but with just one primer, plus a few special dideoxy nucleotides."),
         ("k2", "Key concept two. A dideoxy nucleotide is missing the three prime O H group. Once it's added, the strand can't grow any longer. It stops."),
         ("k3", "Here's key concept three. In a gel, shorter pieces travel farther. So the bottom band is the first base after the primer."),
         ("s1", "Step one. Find the lowest band. It's in the G lane. So the first base is G."),
         ("s2", "Now move up, one band at a time. A, then T, then T, then C, then A, then G."),
         ("s3", "So the new strand reads five prime, G A T T C A G, three prime."),
         ("s4", "Step two. The template pairs with it, antiparallel. G pairs with C, and A pairs with T. The template is three prime, C T A A G T C, five prime."),
         ("s5", "Written five prime to three prime, that's C T G A A T C."),
         ("why", "Why read it bottom to top? Polymerase always adds to the three prime end. So each longer piece is one base further along the strand."),
         ("m1", "A common mistake: reading the gel from the top down. That gives the sequence backward."),
         ("m2", "Another one: reporting the new strand when the question asks for the template."),
         ("try", "Now it's your turn. The bands from bottom to top are in lanes T, G, C, A, A. What is the new strand? And what is the template, written five prime to three prime?"),
         ("pause", PAUSE),
         ("ans1", "The new strand is five prime, T G C A A, three prime."),
         ("ans2", "The template pairs as three prime, A C G T T, five prime. Written five prime to three prime, that's T T G C A."),
         ("recap", "To recap: each band ends with a dideoxy stopper. Read from the bottom up, then pair antiparallel to get the template."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", diagram=GEL10, items=[it("hook", "Read the sequence from this gel", "bullet"),
               it("q", "Find the new strand and its template", "note")]),
          dict(from_="strat1", section="STRATEGY", items=[it("strat1", "Why bands stop → read bottom (short) to top → pair to get the template", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", items=[it("k1", "Like PCR, but one primer + a few dideoxy (dd) nucleotides", "bullet"),
               it("k2", "ddNTP has no 3′-OH → the strand stops", "bullet"), it("k3", "Shorter pieces travel farther → bottom band = first base", "good")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Read from the bottom up", diagram=GEL10, items=[it("s1", "Lowest band: G lane → G", hi=["b0"]),
               it("s2", "Then A, T, T, C, A, G", hi=[f"b{k}" for k in range(1, 7)]), it("s3", "New strand 5′-GATTCAG-3′", "answer"),
               it("s4", "Template 3′-CTAAGTC-5′"), it("s5", "= 5′-CTGAATC-3′", "answer")]),
          dict(from_="why", section="WHY IT WORKS", items=[it("why", "Polymerase adds to the 3′ end, so each longer piece is one base further along", "good")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Reading top → bottom gives the sequence backward", "warn"), it("m2", "✗ Giving the new strand when asked for the template", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, items=[it("try", "Bands bottom → top: T, G, C, A, A. New strand? Template 5′→3′?", "bullet"),
               it("ans1", "New: 5′-TGCAA-3′"), it("ans2", "Template 3′-ACGTT-5′ = 5′-TTGCA-3′", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "dd stopper ends each band → read up → pair antiparallel", "good")])])

# =====================================================================
# 11. Nondisjunction: meiosis I or II? (National #1 Q39, Q46, Q79; National #2 Q23, Q68)
# =====================================================================
check(sorted([3, 3, 1, 1]), [1, 1, 3, 3]); check(sorted([2, 2, 3, 1]), [1, 2, 2, 3]); check(23 + 1 + 23, 47)
BL, PK = "#4a7fe0", "#e86fa6"
def cell(x, y, r, chs, label=None, **kw):
    out = [circ(x, y, r, "#ffffff", stroke="#9b93b5", lw=4, **kw)]
    n = len(chs)
    for i, (col, h, two) in enumerate(chs):
        out.append(chrom(x + (i - (n - 1) / 2) * min(46, 1.6 * r / max(n, 1)), y, h, col, two, w=18 if two else 14, **kw))
    if label: out.append(lab(x, y + r + 34, label, 28, BAD if label not in ("n = 2", "2 ✓") else GOOD, **kw))
    return out
def meiosis(err):
    P = [(BL, 110, True), (PK, 110, True), (BL, 60, True), (PK, 60, True)]
    if err == 1:
        mid = [[(BL, 110, True), (PK, 110, True), (BL, 60, True)], [(PK, 60, True)]]
        gam = [[(BL, 110, False), (PK, 110, False), (BL, 60, False)]] * 2 + [[(PK, 60, False)]] * 2
        labs = ["3", "3", "1", "1"]
    else:
        mid = [[(BL, 110, True), (BL, 60, True)], [(PK, 110, True), (PK, 60, True)]]
        gam = [[(BL, 110, False), (BL, 60, False)]] * 2 + [[(PK, 110, False), (PK, 60, False), (PK, 60, False)], [(PK, 110, False)]]
        labs = ["2 ✓", "2 ✓", "3", "1"]
    parts = cell(150, 300, 130, P) + [lab(150, 470, "2n = 4", 30, INK)]
    parts += [arrow((290, 300), (380, 170), MUTED, None, show=0), arrow((290, 300), (380, 430), MUTED, None, show=0)]
    parts += cell(490, 170, 100, mid[0], show=0) + cell(490, 430, 100, mid[1], show=0)
    parts += [lab(490, 30, "meiosis I", 28, ACC, show=0), lab(1080, 30, "meiosis II", 28, ACC, show=1)]
    for k, g in enumerate(gam):
        x, y = 860 + (k % 2) * 220, 140 + (k // 2) * 270
        parts += [arrow((600, 170 if k < 2 else 430), (x - 80, y), MUTED, None, show=1)] + cell(x, y, 72, g, show=1) + [lab(x, y + 105, labs[k], 32, GOOD if "✓" in labs[k] else BAD, show=1)]
    return {"w": 1200, "h": 560, "parts": parts}
XXY = {"w": 860, "h": 640, "parts": [lab(430, 40, "Father's meiosis", 32, ACC)] +
    cell(180, 230, 110, [(BL, 110, True), ("#7a5cc4", 60, True)]) + [lab(180, 375, "X  +  Y", 30, INK)] +
    [arrow((300, 230), (430, 230), MUTED)] + cell(560, 170, 95, [(BL, 110, True), ("#7a5cc4", 60, True)], show=0) + cell(560, 400, 95, [], show=0) +
    [lab(560, 520, "X and Y stayed together → meiosis I", 30, BAD, show=1), rect(130, 570, 600, 60, "sperm XY + egg X → 47,XXY", "#fbe5e1", 30, BAD, show=1)]}
lesson(n=11, slug="nondisjunction", title="Nondisjunction: Was It Meiosis I or Meiosis II? Count the Chromosomes", topic="meiosis, nondisjunction, trisomy and monosomy",
  tags=["nondisjunction", "meiosis", "trisomy", "Klinefelter syndrome", "Down syndrome", "karyotype", "aneuploidy"],
  lines=[("hook", "A boy is born with two X chromosomes and one Y. Forty seven chromosomes in all. If the extra one came from his father, did the mistake happen in meiosis one, or meiosis two? Let's find out."),
         ("q", "First, we'll use a simple cell with four chromosomes, in two pairs. We'll follow a mistake in meiosis one, then in meiosis two, and count the chromosomes in each gamete."),
         ("strat1", "Our strategy: draw the chromosomes through each division. Track what separates at each step. Then compare the gametes."),
         ("k1", "Key concept one. In meiosis one, the homologous pairs separate. In meiosis two, the sister chromatids separate."),
         ("k2", "Key concept two. Nondisjunction is when a pair, or a set of sisters, fails to separate, and both move to the same side."),
         ("k3", "Key concept three. A gamete with one extra chromosome, joined with a normal gamete, makes a trisomy. One missing makes a monosomy."),
         ("s1", "Step one. Nondisjunction in meiosis one. One pair goes to the same side. One cell gets three chromosomes, and the other gets just one."),
         ("s2", "After meiosis two, all four gametes are abnormal. Two have three chromosomes, and two have only one."),
         ("s3", "Step two. Nondisjunction in meiosis two. Meiosis one is normal. But in one cell, two sisters stay together."),
         ("s4", "So here is the result: two normal gametes with two chromosomes, one with three, and one with one. Only half are abnormal."),
         ("s5", "Step three. The X X Y boy. Say the egg gave one X. Then the sperm carried both an X and a Y."),
         ("s6", "X and Y are a homologous pair. They separate in meiosis one. So a sperm with both means the father's meiosis one went wrong."),
         ("why", "Remember, meiosis two only separates sisters. A mistake there would give two X's, or two Y's, but never an X and a Y together."),
         ("m1", "A common mistake: thinking nondisjunction always makes just one bad gamete. In meiosis one, all four gametes are affected."),
         ("try", "Your turn. A boy has forty seven chromosomes, X Y Y. The extra Y came from his father. Which meiotic division failed?"),
         ("pause", PAUSE),
         ("ans1", "The sperm carried two Y chromosomes. Those are the two sister chromatids of one Y."),
         ("ans2", "Sisters separate in meiosis two. So the error was in the father's meiosis two."),
         ("recap", "To recap: pairs split in meiosis one, and sisters split in meiosis two. Look at what traveled together, and you can tell where it went wrong."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[it("hook", "47,XXY boy · extra chromosome from his father: meiosis I or II?", "bullet"),
               it("q", "Warm-up: a 2n = 4 cell, error in meiosis I vs meiosis II", "note")]),
          dict(from_="strat1", section="STRATEGY", items=[it("strat1", "Draw chromosomes through each division → track what separates → compare gametes", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", items=[it("k1", "Meiosis I: homologous PAIRS separate · meiosis II: SISTERS separate", "bullet"),
               it("k2", "Nondisjunction: they fail to separate and go to one side", "bullet"), it("k3", "n + 1 gamete → trisomy (2n + 1) · n − 1 → monosomy", "good")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Error in meiosis I", wide=True, diagram=meiosis(1), items=[it("s1", "One pair goes to one side: 3 and 1"),
               it("s2", "All four gametes abnormal: 3, 3, 1, 1", "warn")]),
          dict(from_="s3", section="WORKED SOLUTION", head="Error in meiosis II", wide=True, diagram=meiosis(2), items=[it("s3", "Meiosis I normal; one set of sisters stays together"),
               it("s4", "Gametes 2, 2, 3, 1: only half abnormal", "good")]),
          dict(from_="s5", section="WORKED SOLUTION", head="The XXY boy", diagram=XXY, items=[it("s5", "Egg gave X → sperm carried X AND Y"),
               it("s6", "X and Y are homologs → they split in meiosis I → father's meiosis I failed", "answer")]),
          dict(from_="why", section="WHY IT WORKS", items=[it("why", "Meiosis II error → XX or YY sperm, never X with Y", "good")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ “Only one bad gamete” → a meiosis I error affects all four", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, items=[it("try", "47,XYY boy, extra Y from his father: which division failed?", "bullet"),
               it("ans1", "YY sperm = the two sister chromatids of one Y"), it("ans2", "Sisters split in meiosis II → father's meiosis II", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Pairs split in I, sisters split in II · what traveled together tells you where", "good")])])

# =====================================================================
# 12. Lac operon mutants (National #2 Q46, Q50, Q73)
# =====================================================================
def lac_on(lactose, operator_ok=True, repressor="normal", promoter_ok=True):
    if not promoter_ok: return False
    if repressor == "none" or not operator_ok or repressor == "nobind_op": return True
    if repressor == "nobind_lac": return False
    return lactose
check([lac_on(False), lac_on(True)], [False, True]); check([lac_on(x, operator_ok=False) for x in (0, 1)], [True, True])
check([lac_on(x, repressor="none") for x in (0, 1)], [True, True]); check([lac_on(x, repressor="nobind_lac") for x in (0, 1)], [False, False])
check([lac_on(x, promoter_ok=False) for x in (0, 1)], [False, False]); check(lac_on(False, repressor="nobind_op"), True)
def operon(rep="on", lac=False, pol="go", **kw):
    p = [wire((40, 240), (1660, 240), w=10, color="#9b93b5", **kw),
         rect(60, 200, 170, 80, "lacI", "#f6c1b8", 32, **kw), rect(320, 200, 200, 80, "promoter", "#e1f3e8", 30, id="P", **kw),
         rect(520, 200, 180, 80, "operator", "#fff1c2", 30, id="O", **kw)] + \
        [rect(740 + i * 300, 200, 280, 80, g, "#d7c5f2", 34, **kw) for i, g in enumerate(["lacZ", "lacY", "lacA"])]
    if rep == "on": p.append(rect(530, 90, 160, 100, "repressor", "#b3402e", 26, "#ffffff", id="R", r=40, **kw))
    if rep == "off": p.append(rect(530, 360, 160, 100, "repressor", "#b3402e", 26, "#ffffff", id="R", r=40, **kw))
    if lac: p.append(circ(560 if rep == "off" else 700, 345 if rep == "off" else 80, 26, "#f2b705", "lac", **kw))
    if pol == "go": p += [rect(330, 100, 180, 90, "RNA pol", "#4a7fe0", 28, "#ffffff", id="pol", r=40, **kw), arrow((510, 145), (900, 145), GOOD, "transcribe →", w=7, **kw)]
    if pol == "block": p.append(rect(330, 100, 180, 90, "RNA pol", "#4a7fe0", 28, "#ffffff", id="pol", r=40, **kw))
    p.append(lab(1500, 130, {"go": "ON", "block": "OFF", "none": "OFF"}[pol], 60, GOOD if pol == "go" else BAD, **kw))
    return p
D12a = {"w": 1700, "h": 480, "parts": operon("on", False, "block")}
D12b = {"w": 1700, "h": 480, "parts": operon("on", False, "block", hide=1) + operon("off", True, "go", show=1)}
lesson(n=12, slug="lac-operon-mutants", title="The Lac Operon Switch: Predict Four Mutants", topic="the lac operon, repressors, operators and mutants",
  tags=["lac operon", "gene regulation", "repressor", "operator", "promoter", "transcription", "E. coli"],
  lines=[("hook", "Here's something cool: bacteria are thrifty. They only make the enzymes to digest lactose when lactose is around. How does a gene know when to switch on? And what happens when the switch breaks?"),
         ("q", "We'll predict whether the lac genes are on or off, with and without lactose, for normal cells and for four kinds of mutants."),
         ("strat1", "Our strategy: learn what each part does. Then, for each mutant, ask one question. Can the repressor sit on the operator, and block RNA polymerase?"),
         ("k1", "Key concept one. The operon has a promoter, where RNA polymerase binds, an operator, and the genes for digesting lactose."),
         ("k2", "Key concept two. A repressor protein binds the operator and blocks RNA polymerase. The genes are off."),
         ("k3", "Key concept three. Lactose acts as an inducer. It binds the repressor and changes its shape, so it falls off the operator. The genes turn on."),
         ("s1", "Normal cells. With no lactose, the repressor blocks the operator. Off. With lactose, the repressor lets go. On."),
         ("s2", "Now for mutant number one. The operator is changed, so the repressor can't bind. Nothing can block RNA polymerase. On, with or without lactose."),
         ("s3", "Next, mutant number two. The repressor gene is deleted. No repressor at all. Again, always on."),
         ("s4", "Next comes the third mutant. A repressor that can't bind lactose. It stays stuck on the operator. Always off, even with lactose."),
         ("s5", "And finally, the fourth mutant. The promoter is broken, so RNA polymerase can't bind. Always off."),
         ("why", "This is negative control. The repressor's job is to say no. Lactose takes the no away."),
         ("m1", "A common mistake: thinking lactose binds to the operator, or to the DNA. Lactose binds the repressor protein."),
         ("m2", "Another one: mixing up the promoter and the operator. The promoter is where RNA polymerase lands. The operator is where the repressor sits."),
         ("try", "Your turn. A cell has a repressor that can't bind the operator, but everything else is normal. Without lactose, are the genes on or off?"),
         ("pause", PAUSE),
         ("ans1", "If the repressor can't grab the operator, nothing blocks RNA polymerase."),
         ("ans2", "So the genes are on, even without lactose. Just like having no repressor at all."),
         ("recap", "To recap: the repressor sits on the operator to block transcription, and lactose pulls it off. To predict a mutant, ask whether the repressor can still block RNA polymerase."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", wide=True, diagram=D12a, items=[it("hook", "How does a gene know when to switch on?", "bullet"),
               it("q", "Predict ON / OFF, with and without lactose, for 4 mutants", "note")]),
          dict(from_="strat1", section="STRATEGY", items=[it("strat1", "Know each part → for every mutant ask: can the repressor still block RNA polymerase?", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", wide=True, diagram=D12b, items=[it("k1", "Promoter (RNA pol binds) · operator · lacZ, lacY, lacA", "bullet", hi=["P", "O"]),
               it("k2", "Repressor on the operator → OFF", "bullet", hi=["R"]), it("k3", "Lactose binds the repressor → it falls off → ON", "good")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Normal cells and four mutants", diagram={"w": 900, "h": 620, "parts": [
               {"k": "table", "at": [30, 20], "cw": 280, "ch": 96, "size": 30, "head": True, "rows": [["cell", "no lactose", "lactose"], ["normal", "OFF", "ON"],
                ["1 bad operator", "ON", "ON"], ["2 no repressor", "ON", "ON"], ["3 stuck repressor", "OFF", "OFF"], ["4 bad promoter", "OFF", "OFF"]]}]},
               items=[it("s1", "Normal: OFF without lactose, ON with it", hi=["row1"]), it("s2", "1. Operator can't hold the repressor → always ON", hi=["row2"]),
                      it("s3", "2. No repressor → always ON", hi=["row3"]), it("s4", "3. Repressor ignores lactose → always OFF", hi=["row4"]),
                      it("s5", "4. RNA polymerase can't bind → always OFF", hi=["row5"])]),
          dict(from_="why", section="WHY IT WORKS", items=[it("why", "Negative control: the repressor says NO; lactose takes the no away", "good")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Lactose binds the DNA → it binds the REPRESSOR", "warn"), it("m2", "✗ Promoter vs operator: polymerase lands on the promoter, repressor sits on the operator", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, items=[it("try", "Repressor can't bind the operator. No lactose: ON or OFF?", "bullet"),
               it("ans1", "Nothing blocks RNA polymerase"), it("ans2", "ON, even without lactose", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Repressor on operator = OFF · lactose pulls it off = ON · ask: can it still block?", "good")])])

# ---------- write ----------
HEAD = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{title} · Heredity explainer</title>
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
    d = ROOT / f"hdx-{L['n']:02d}-{L['slug']}"; d.mkdir(exist_ok=True)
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
    tag = f"HEREDITY  ·  PROBLEM {L['n']}  ·  STEP BY STEP"
    cta = {"top": "Practice more Heredity", "big": "GENE LAB", "sub": "Free interactive heredity tutorial · no sign-up"}
    (d / "lesson.js").write_text("window.LESSON = " + json.dumps({"title": L["title"], "tag": tag, "cta": cta, "scenes": scenes}, ensure_ascii=False, indent=1) + ";\n")
    (d / "animation.html").write_text(HEAD.format(title=L["title"]))
    title = f"{L['title']} | Science Olympiad Div B Heredity"
    if len(title) > 100: title = f"{L['title']} | SciOly Heredity"
    if len(title) > 100: title = L["title"][:100]
    desc = (f"Science Olympiad, Division B, Heredity · Problem {L['n']}, explained step by step: {L['topic']}.\n\n"
            "CHAPTERS (filled in after rendering)\n\n"
            "The challenge, the overall strategy, the key concepts, an animated worked solution, common mistakes, and a new problem to try yourself.\n\n"
            "🧬 Practice in Gene Lab, a free interactive heredity tutorial (runs in your browser, no sign-up):\nhttps://pinkdragon09.github.io/kids_learning_games/science-olympiad/heredity/\n\n"
            "Original practice problem, revised from a 2025–26 Heredity sample exam question. Not affiliated with or endorsed by Science Olympiad, Inc.\n\n"
            "Narration is an AI voice clone of Helen's own voice.\n\n#Genetics #Heredity #ScienceOlympiad #Biology")
    tags = L["tags"] + ["genetics", "heredity", "Science Olympiad", "Division B", "step by step", "Gene Lab"]
    (d / "youtube.json").write_text(json.dumps({"title": title, "description": desc, "tags": tags, "categoryId": "27", "containsSyntheticMedia": True}, ensure_ascii=False, indent=2) + "\n")
    return d

if __name__ == "__main__":
    for L in LESSONS: print(write(L).name, len(L["lines"]), "lines", sum(len(t.split()) for _, t in L["lines"]), "words")
