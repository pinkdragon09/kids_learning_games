"""Generate Heredity tutorials hdx-16..26 (1920x1080) and their paired Shorts hds-01..11 (1080x1920).

Pedigree and probability first (batch A: hdx-16..20, hds-01..05). Drawn by tools/lesson-kit.js
(Shorts set LESSON.portrait). Alleles are coloured beads inside pedigree symbols, probabilities are
areas of a unit square, birth orders are branching trees. Every number is checked below.
usage: make_hdx2.py [prefix ...]   e.g. make_hdx2.py hdx-16 hds-01
"""
import json, re, sys, pathlib, itertools
from fractions import Fraction as F
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from make_hdx import (lab, rect, arrow, circ, per, wire, it, check, kw_, INK, MUTED, ACC, GOOD, BAD, SOFT, PAUSE, CTA, HEAD)
from levels_2027 import label, check_brackets

ROOT = pathlib.Path(__file__).resolve().parent.parent
CTA_S = "Want more practice? Try Gene Lab. The link is in the description!"
VIDS = []
def video(**d): VIDS.append(d); return d

# ---------- parts ----------
PURP, ORNG, SHADE, DARK = "#6b3fc4", "#e0762a", "rgba(107,63,196,.28)", "rgba(42,36,64,.85)"
def bd(x, y, g, **kw): return kw_({"k": "beads", "at": [x, y], "g": g}, kw)
def xo(x, y, s=60, **kw): return kw_({"k": "xout", "at": [x, y], "s": s}, kw)
def area(x, y, s, fx=(0, 1), fy=(0, 1), fill=SHADE, text=None, **kw):
    return kw_({"k": "area", "at": [x, y], "s": s, "fx": [float(v) for v in fx], "fy": [float(v) for v in fy], "fill": fill, "text": text}, kw)
def ln(*pts, **kw): return wire(*pts, grow=True, **kw)
def fam(x1, x2, y, kids, yk, r=40, **kw):
    """Marriage line between the parents at (x1,y),(x2,y); children hang at y=yk from a sibship line."""
    m, top = (x1 + x2) / 2, yk - r - 40
    out = [ln((x1 + r, y), (x2 - r, y), **kw)]
    if len(kids) == 1: return out + [ln((m, y), (m, yk - r), **kw)]
    out += [ln((m, y), (m, top), **kw), ln((min(kids), top), (max(kids), top), **kw)]
    return out + [ln((k, top), (k, yk - r), **kw) for k in kids]
def nums(xs, y, start=1, **kw): return [lab(x, y, str(start + i), 28, MUTED, **kw) for i, x in enumerate(xs)]
def pill_note(x, y, s, col=GOOD): return [x, y, s, col]
def bar(x, y, w, h, segs, **kw):
    """A proportion bar: segs = [(count, text, fill)]."""
    tot, out, cx = sum(c for c, _, _ in segs), [], x
    for c, t, f in segs:
        ww = w * c / tot; out.append(rect(cx, y, ww, h, t, f, 30, "#ffffff", stroke=False, r=8, **kw)); cx += ww
    return out
def tree(x0, y0, dx, ys, levels, hi=None, r=13, show=None, hshow=None):
    """Binary tree of births: each level branches into affected 'a' (top) and unaffected 'A' (bottom).
    ys = leaf y-coordinates; hi = leaf paths (strings) to highlight."""
    n = levels; leaves = 2 ** n; out, pos = [], {}
    def ypos(path):
        k = len(path)
        if k == 0: return (ys[0] + ys[-1]) / 2
        lo = int(path.replace("a", "0").replace("A", "1"), 2) * 2 ** (n - k)
        return (ys[lo] + ys[lo + 2 ** (n - k) - 1]) / 2
    for k in range(n + 1):
        for p in ("".join(t) for t in itertools.product("aA", repeat=k)):
            pos[p] = (x0 + k * dx, ypos(p))
    for p, (x, y) in pos.items():
        if p: out.append(ln(pos[p[:-1]], (x, y), w=4, color="#b9b3c8", show=show))
    if hi:
        for h in hi:
            for k in range(1, n + 1):
                out.append(ln(pos[h[:k - 1]], pos[h[:k]], w=9, color="#f2b705", show=hshow, dur=1.2))
    for p, (x, y) in pos.items():
        if p: out.append(bd(x, y, p[-1], br=r, show=show))
    out.append(circ(x0, pos[""][1], 12, INK, stroke=False, show=show))
    return out, pos

# =====================================================================
# hdx-16  Draw the pedigree from the story
# =====================================================================
KEY16 = {"w": 880, "h": 680, "parts": [
    per(120, 90, "m"), lab(120, 165, "male", 28, MUTED), per(290, 90, "f"), lab(290, 165, "female", 28, MUTED),
    per(470, 90, "m", "aff"), per(570, 90, "f", "aff"), lab(520, 165, "affected", 28, MUTED),
    per(160, 300, "m", show=1), per(400, 300, "f", show=1), *fam(160, 400, 300, [160, 400], 500, show=1),
    lab(280, 280, "marriage line", 26, ACC, show=1), lab(280, 400, "sibship line", 26, ACC, show=1),
    per(160, 500, "f", show=1), per(400, 500, "m", show=1),
    lab(40, 300, "I", 40, ACC, show=2), lab(40, 500, "II", 40, ACC, show=2),
    *nums([160, 400], 375, show=2), *nums([160, 400], 575, show=2),
    lab(680, 300, "generations ↓", 30, ACC, show=2), lab(680, 500, "people →", 30, ACC, show=2)]}
X1, X2, KX = 330, 530, [220, 430, 640]
def ped16(extra):
    return {"w": 880, "h": 620, "parts": [
        lab(60, 110, "I", 42, ACC, show=3), lab(60, 330, "II", 42, ACC, show=3),
        per(X1, 110, "m", show=0, id="I1"), per(X2, 110, "f", show=0, id="I2"), ln((X1 + 40, 110), (X2 - 40, 110), show=0),
        ln((430, 110), (430, 250), show=1), ln((220, 250), (640, 250), show=1), *[ln((k, 250), (k, 290), show=1) for k in KX],
        per(220, 330, "m", show=2), per(430, 330, "f", "aff", show=2, id="II2"), per(640, 330, "m", show=2),
        *nums([X1, X2], 185, show=3), *nums(KX, 405, show=3),
        arrow((330, 450), (395, 380), ACC, head=26, w=7, show=4), lab(300, 480, "proband", 28, ACC, show=4)] + extra}
PED16 = ped16([])
PED16b = {"w": 880, "h": 620, "parts": [{**p, **({"show": None} if p.get("show") is not None else {})} for p in ped16([])["parts"]] + [
    lab(600, 520, "dominant", 30, BAD, show=0), ln((530, 520), (670, 520), color=BAD, w=6, show=0, dur=.5),
    lab(600, 570, "X-linked recessive", 30, BAD, show=1), ln((470, 570), (730, 570), color=BAD, w=6, show=1, dur=.5),
    bd(X1, 110, "Aa", show=2), bd(X2, 110, "Aa", show=2), bd(430, 330, "aa", show=2), bd(220, 330, "A?", show=2), bd(640, 330, "A?", show=2)]}
TX = [150, 290, 430, 570, 710]
TRY16 = {"w": 880, "h": 520, "parts": [
    lab(440, 120, "draw it on paper first:", 34, ACC, hide=1), lab(440, 200, "■ affected dad  ×  ○ unaffected mom", 34, INK, hide=1),
    lab(440, 270, "3 daughters, all affected · 2 sons, unaffected", 30, INK, hide=1), lab(440, 380, "then: which pattern fits?", 34, MUTED, hide=1),
    per(330, 100, "m", "aff", show=1), per(530, 100, "f", show=1), *fam(330, 530, 100, TX, 330, show=1),
    *[per(x, 330, s, st, show=1) for x, s, st in zip(TX, "fmfmf", ["aff", "un", "aff", "un", "aff"])],
    lab(440, 460, "X-linked dominant", 40, GOOD, show=2)]}
video(id="hdx-16", slug="draw-the-pedigree", level="R", title="Draw the Pedigree: Turn a Family Story into a Chart",
  topic="drawing a pedigree from a family story: symbols, lines, generations, the proband, and the first clue to the inheritance pattern",
  tags=["pedigree", "pedigree symbols", "proband", "autosomal recessive", "X-linked dominant", "family tree genetics"],
  lines=[("hook", "Here's a family story. Two healthy parents have three children, and only their daughter has a rare trait. Can you draw it as a pedigree?"),
         ("strat1", "Here is our strategy. First draw the people, then connect them, then label them. Only then do we ask how the trait is passed down."),
         ("k1", "Key concept one. Symbols. A square is a male, and a circle is a female. A filled shape means the person is affected."),
         ("k2", "Key concept two. Lines. A marriage line joins a couple. Their children hang below it from a sibling line."),
         ("k3", "Key concept three. Labels. Each generation gets a Roman numeral, starting at the top. People are numbered from left to right."),
         ("s1", "Step one. Draw generation one. Dad is a square and Mom is a circle. Both are healthy, so we leave them empty, and join them."),
         ("s2", "Step two. Drop a line down from the marriage line, then draw a sibling line across. The oldest child goes on the left."),
         ("s3", "Our story says a son, then the affected daughter, then another son. So a square, a filled circle, and a square."),
         ("s4", "Step three. Label everything. Mom and Dad are generation one, people one and two. The children are generation two, people one, two and three."),
         ("s5", "The daughter is the person we noticed first, so she gets a small arrow. She is called the proband."),
         ("s6", "Step four. Now read it. Two unaffected parents have an affected child. A dominant trait would show in a parent, so it's recessive."),
         ("s7", "Could it be X linked recessive? Then the daughter's father would be affected too. He isn't. So it's autosomal recessive."),
         ("s8", "Now fill in the beads. The daughter is little a little a. So Mom and Dad must each be big A little a."),
         ("m1", "A common mistake: restarting the numbers for each couple. Number everyone in a generation from left to right, including people who married in."),
         ("m2", "Another one: calling a trait dominant just because it shows up. Check the parents first."),
         ("try", "Your turn. An affected father and an unaffected mother have three daughters and two sons. Every daughter is affected. No son is. Name the pattern."),
         ("pause", PAUSE),
         ("ans1", "Here's the pedigree. A filled square married to an empty circle. Below them, three filled circles and two empty squares."),
         ("ans2", "A father gives his X to every daughter and never to a son. So this points to X linked dominant."),
         ("ans3", "Autosomal dominant could match by luck in a small family. But all daughters and no sons is the classic X linked dominant clue."),
         ("recap", "To recap: squares and circles, fill in the affected, marriage and sibling lines, numerals down, numbers across. Then read the clues."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[it("hook", "Two healthy parents · three children · only the daughter has a rare trait", "bullet"), it("hook", "Draw the pedigree. Then name the pattern.", "note", frac=.8)]),
          dict(from_="strat1", section="STRATEGY", items=[it("strat1", "People → lines → labels → then read the pattern", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", diagram=KEY16, items=[it("k1", "□ male · ○ female · filled = affected", "bullet"),
               it("k2", "Marriage line joins a couple · sibship line holds their children", "bullet"), it("k3", "I, II, III go down · 1, 2, 3 go left to right", "bullet")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Steps 1–3: draw it", diagram=PED16, items=[it("s1", "Generation I: □ dad + ○ mom, unaffected, joined"),
               it("s2", "Drop line → sibship line, oldest on the left"), it("s3", "Son · affected daughter · son"),
               it("s4", "Label: I-1, I-2 · II-1, II-2, II-3"), it("s5", "Arrow = proband, the first case noticed", hi=["II2"])]),
          dict(from_="s6", section="WORKED SOLUTION", head="Step 4: read it", diagram=PED16b, items=[it("s6", "Unaffected parents → affected child: recessive", "good", hi=["I1", "I2"]),
               it("s7", "X-linked recessive needs an affected dad ✗ → autosomal recessive", "good", hi=["I1"]),
               it("s8", "II-2 = aa → I-1 and I-2 are both Aa", "answer", hi=["II2"])]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Restarting numbers for each couple → one count per generation, left to right", "warn"),
               it("m2", "✗ “It shows up, so it's dominant” → check the parents first", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=TRY16, items=[it("try", "Affected dad × unaffected mom · 3 daughters all affected · 2 sons unaffected", "bullet"),
               it("ans1", "Filled □ — ○ · ● ● ● and □ □"), it("ans2", "Dad's X goes to every daughter, never a son → X-linked dominant", "answer"), it("ans3", "Autosomal dominant fits only by luck in a small family", "note")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "□ ○ · fill the affected · marriage + sibship lines · I, II down · 1, 2, 3 across · then read the clues", "good")])])

# =====================================================================
# hdx-17  X-linked carrier chain
# =====================================================================
check(F(1, 2) * F(1, 2), F(1, 4)); check(F(1, 4) * F(1, 2), F(1, 8))
Y17 = [80, 290, 520, 740]
def ped17(st=None, b=()):
    st = st or {}
    y1, y2, y3, y4 = Y17
    P = [("I1", 300, y1, "m", "I-1"), ("I2", 500, y1, "f", "I-2"), ("II1", 150, y2, "m", "II-1"), ("II2", 330, y2, "m", "II-2"),
         ("II3", 540, y2, "f", "II-3"), ("II4", 740, y2, "m", "II-4"), ("III1", 500, y3, "m", "III-1"), ("III2", 740, y3, "f", "III-2"),
         ("III3", 900, y3, "m", "III-3"), ("IV1", 820, y4, "m", "IV-1")]
    parts = [*fam(300, 500, y1, [150, 330, 540], y2), *fam(540, 740, y2, [500, 740], y3), *fam(740, 900, y3, [820], y4)]
    parts += [per(x, y, s, st.get(i, "un"), lb, id=i) for i, x, y, s, lb in P]
    return {"w": 980, "h": 860, "parts": parts + list(b)}
PED17 = ped17({"II1": "aff", "III1": "unk", "IV1": "unk"})
PED17a = ped17({"II1": "aff", "III1": "unk", "IV1": "unk"}, [bd(150, 290, "hY", show=0), bd(300, 80, "HY", show=0), arrow((280, 130), (175, 240), ACC, label="Y", show=0),
    arrow((470, 125), (195, 250), "#e0762a", w=6, label="h", show=1, lx=60), bd(500, 80, "Hh", show=1), lab(660, 30, "obligate carrier", 30, GOOD, show=1)])
PED17b = ped17({"II1": "aff", "III1": "unk", "IV1": "unk"}, [bd(150, 290, "hY"), bd(300, 80, "HY"), bd(500, 80, "Hh"), bd(540, 290, "H?", show=0), bd(740, 290, "HY", show=0),
    bd(740, 520, "H?", show=2), bd(900, 520, "HY", show=2)])
HALF17 = {"w": 1100, "h": 470, "parts": [x for i, (f, t) in enumerate([(F(1), "mom: 1"), (F(1, 2), "sister: ½"), (F(1, 4), "son: ¼"), (F(1, 8), "grandson: ⅛")])
    for x in (rect(40 + i * 270, 60, 200, 200, None, "#ffffff", r=4), area(40 + i * 270, 60, 200, (0, 1), (1 - f, 1), "rgba(224,118,42,.8)", show=0, dir="y", dur=.8 + .6 * i),
              lab(140 + i * 270, 310, t, 36, INK))] + [arrow((252 + i * 270, 160), (298 + i * 270, 160), MUTED, label="× ½", ly=-34) for i in range(3)] +
    [lab(550, 410, "the risk halves at every link", 44, GOOD, show=0)]}
TRY17 = {"w": 880, "h": 560, "parts": [per(300, 80, "m", "aff"), per(500, 80, "f"), *fam(300, 500, 80, [400], 260), per(400, 260, "f", id="d"), per(600, 260, "m"),
    ln((440, 260), (560, 260)), ln((500, 260), (500, 400)), per(500, 440, "m", "unk"), bd(300, 80, "hY"), bd(500, 80, "HH"), bd(600, 260, "HY"),
    bd(400, 260, "Hh", show=1), lab(260, 330, "must be a carrier", 26, GOOD, show=1), lab(500, 525, "affected: ½", 36, GOOD, show=2)]}
video(id="hdx-17", slug="x-linked-carrier-chain", level="R", title="X-Linked Carrier Chain: Who Carries It, and the Risk Down the Line",
  topic="X-linked recessive pedigrees: obligate carriers and multiplying carrier risk down a family",
  tags=["X-linked recessive", "obligate carrier", "hemophilia", "pedigree", "carrier probability", "sex-linked inheritance"],
  lines=[("hook", "A boy has hemophilia, but his parents don't. His sister is planning a family. How worried should she be? Let's follow the risk."),
         ("q", "The disease is hemophilia, which is X linked recessive. In generation two, the affected boy is person one. His sister is person three."),
         ("strat1", "Here is our strategy. Find who must be a carrier. Then follow the X down, one generation at a time, multiplying the chances."),
         ("k1", "Key concept one. A boy gets his only X from his mom. His Y comes from his dad."),
         ("k2", "Key concept two. A female with one recessive allele is a carrier. She's unaffected, but she can pass it on."),
         ("k3", "Key concept three. Each child gets one of Mom's two X chromosomes, at random. That's a one half chance either way."),
         ("s1", "Step one. The boy's X came from his mom, because Dad gave him a Y."),
         ("s1b", "Mom is unaffected, so she has one normal X and one hemophilia X. She must be a carrier. We call her an obligate carrier."),
         ("s2", "Step two. His sister got one of Mom's two X chromosomes. So she is a carrier with a chance of one half."),
         ("s3", "Now, step three. If she's a carrier, her son has a one half chance of getting it. One half times one half is one fourth."),
         ("s4", "Her daughter is a carrier with the same chance. One half times one half, one fourth."),
         ("s5", "Step four. And that daughter's son? One fourth times one half is one eighth."),
         ("s6", "See the pattern? Each link down the chain cuts the risk in half."),
         ("m1", "A common mistake: blaming the father. A father gives his son a Y, never an X. So he never passes it to his sons."),
         ("m2", "Another one: forgetting the sister might not be a carrier at all. Always multiply by her chance of being a carrier first."),
         ("try", "Your turn. A man with hemophilia has a daughter. She marries an unaffected man. What's the chance that her son is affected?"),
         ("pause", PAUSE),
         ("ans1", "Her dad gave her his only X, and it carries hemophilia. So she is an obligate carrier, for sure."),
         ("ans2", "So her son's chance is just one half. There's no extra fraction, because we already know she's a carrier."),
         ("recap", "To recap: boys get their X from Mom. Find the obligate carriers, then cut the risk in half at each link."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", diagram=PED17, items=[it("hook", "II-1 has hemophilia · his parents don't", "bullet", hi=["II1"]),
               it("q", "X-linked recessive · no new mutations · risk for II-3's family?", "note", hi=["II3"])]),
          dict(from_="strat1", section="STRATEGY", items=[it("strat1", "Find the must-be carriers → follow the X down → multiply", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", items=[it("k1", "A son's X comes from MOM · his Y from dad", "bullet"),
               it("k2", "Carrier female: Hh — unaffected, can pass h", "bullet"), it("k3", "Each child gets one of mom's two X's: ½ each", "bullet")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Step 1: the obligate carrier", diagram=PED17a, items=[it("s1", "Dad gave II-1 his Y", hi=["I1"]),
               it("s1b", "So h came from mom → I-2 is Hh: obligate carrier", "answer", hi=["I2"])]),
          dict(from_="s2", section="WORKED SOLUTION", head="Steps 2–4: follow the X", diagram=PED17b, items=[it("s2", "II-3 carrier: ½", hi=["II3"], notes=[pill_note(540, 405, "carrier ½")]),
               it("s3", "III-1 affected: ½ × ½ = ¼", hi=["III1"], notes=[pill_note(470, 635, "affected ¼", BAD)]),
               it("s4", "III-2 carrier: ½ × ½ = ¼", hi=["III2"], notes=[pill_note(740, 635, "carrier ¼")]),
               it("s5", "IV-1 affected: ¼ × ½ = ⅛", "answer", hi=["IV1"], notes=[pill_note(820, 855, "affected ⅛", BAD)])]),
          dict(from_="s6", section="THE PATTERN", diagram=HALF17, wide=True, items=[it("s6", "Each link down the chain halves the risk", "good")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Affected dad → affected son? Never: dad gives sons his Y", "warn"),
               it("m2", "✗ Skipping the sister's ½ chance of being a carrier", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=TRY17, items=[it("try", "Affected man's daughter × unaffected man: P(her son affected)?", "bullet"),
               it("ans1", "Dad's only X → she is Hh for sure", hi=["d"]), it("ans2", "P(son affected) = ½", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Sons' X comes from mom · find obligate carriers · × ½ at each link", "good")])])

# =====================================================================
# hdx-18  Both sides of the family: 2/3 x 2/3 x 1/4
# =====================================================================
c = F(2, 3)
check(c * c * F(1, 4), F(1, 9)); check(c * c * F(1, 2) + 2 * c * (1 - c) * F(1, 2), F(4, 9))
check(c * c, F(4, 9)); check(2 * c * (1 - c), F(4, 9)); check((1 - c) ** 2, F(1, 9))
PED18 = {"w": 900, "h": 540, "parts": [*fam(120, 300, 80, [120, 300], 260), *fam(600, 780, 80, [600, 780], 260), *fam(300, 600, 260, [450], 450),
    per(120, 80, "m", id="a1"), per(300, 80, "f", id="a2"), per(600, 80, "m", id="b1"), per(780, 80, "f", id="b2"),
    per(120, 260, "m", "aff", "brother"), per(300, 260, "f", label="woman", id="her"), per(600, 260, "m", label="man", id="him"), per(780, 260, "f", "aff", "sister"),
    per(450, 450, "f", "unk", "baby?", id="baby"),
    *[bd(x, 80, "Aa", show=1) for x in (120, 300, 600, 780)], bd(120, 260, "aa", show=0), bd(780, 260, "aa", show=0)]}
S18, X18, Y18 = 430, 260, 140
def lbl18(show): return [lab(X18 + S18 / 3, Y18 - 30, "her: carrier ⅔", 28, ACC, show=show), lab(X18 + S18 * 5 / 6, Y18 - 30, "⅓", 28, MUTED, show=show)]
def lbl18y(show): return [lab(X18 - 20, Y18 + S18 / 3, "him ⅔", 28, ACC, "right", show=show), lab(X18 - 20, Y18 + S18 * 5 / 6, "⅓", 28, MUTED, "right", show=show)]
AREA18 = {"w": 900, "h": 680, "parts": [rect(X18, Y18, S18, S18, None, "#ffffff", r=4),
    area(X18, Y18, S18, (0, c), (0, 1), "rgba(107,63,196,.18)", show=0, dir="x"), *lbl18(0),
    area(X18, Y18, S18, (0, 1), (0, c), "rgba(107,63,196,.18)", show=1, dir="y"), *lbl18y(1),
    area(X18, Y18, S18, (0, c), (0, c), "rgba(107,63,196,.35)", "both: 4/9", size=36, show=2, id="both"),
    area(X18, Y18, S18, (0, c), (0, c / 4), DARK, "1/9", size=34, tc="#ffffff", show=3, dir="y", id="aff"),
    lab(450, 650, "running total:  ⅔  →  4/9  →  1/9", 34, GOOD, show=3)]}
AREA18b = {"w": 900, "h": 680, "parts": [rect(X18, Y18, S18, S18, None, "#ffffff", r=4),
    area(X18, Y18, S18, (0, c), (0, c), "rgba(107,63,196,.35)", "4/9", hide=1), area(X18, Y18, S18, (0, c), (0, c / 4), DARK, "1/9", tc="#ffffff", hide=1),
    *lbl18(None)[:1], lab(450, 40, "first baby is affected!", 34, BAD, show=0),
    area(X18, Y18, S18, (0, 1), (0, 1), "rgba(107,63,196,.35)", "both carriers: 1", size=34, show=1, dur=1.2),
    area(X18, Y18, S18, (0, 1), (0, .25), DARK, "¼", size=44, tc="#ffffff", show=1, dir="y", dur=1.6),
    lab(450, 650, "next baby: ¼, not 1/9", 36, GOOD, show=1)]}
AREA18c = {"w": 900, "h": 680, "parts": [rect(X18, Y18, S18, S18, None, "#ffffff", r=4), *lbl18(None), *lbl18y(None),
    *[ln((X18 + S18 * c, Y18), (X18 + S18 * c, Y18 + S18), w=3, color=MUTED, dash=[10, 8]), ln((X18, Y18 + S18 * c), (X18 + S18, Y18 + S18 * c), w=3, color=MUTED, dash=[10, 8])],
    area(X18, Y18, S18, (0, c), (0, c / 2), "rgba(26,127,75,.55)", "2/9", show=1, dir="y"),
    area(X18, Y18, S18, (c, 1), (0, c / 2), "rgba(26,127,75,.55)", "1/9", show=2, dir="y", size=28),
    area(X18, Y18, S18, (0, c), (c, c + (1 - c) / 2), "rgba(26,127,75,.55)", "1/9", show=2, dir="y", size=28),
    xo(X18 + S18 * 5 / 6, Y18 + S18 * 5 / 6, 70, show=3), lab(450, 650, "2/9 + 1/9 + 1/9 = 4/9", 38, GOOD, show=3)]}
video(id="hdx-18", slug="both-sides-risk", level="R", title="Both Sides of the Family: Why the Risk Is One Ninth",
  topic="carrier risk from both sides of a family: two thirds times two thirds times one fourth, and updating after an affected child",
  tags=["cystic fibrosis", "carrier probability", "two thirds", "one ninth", "conditional probability", "pedigree", "area model"],
  lines=[("hook", "A woman's brother has cystic fibrosis. Her husband's sister has it too. Neither of them has it. What's the chance their baby does?"),
         ("q", "Cystic fibrosis is autosomal recessive. Each affected sibling has unaffected parents, so both sets of parents, hers and his, are carriers, big A little a."),
         ("strat1", "Here is our strategy. Find each parent's chance of being a carrier. Then multiply by the chance that two carriers have an affected baby."),
         ("k1", "Key concept one. Two carriers have children in a one, two, one pattern: big A big A, big A little a, little a little a."),
         ("k2", "Key concept two. If someone is unaffected, cross out little a little a. Three boxes are left, and two are carriers. Two thirds."),
         ("k3", "Key concept three. An area model. A square holds every possibility. Each chance slices it, and the shaded part is the answer."),
         ("s1", "Step one. The woman is unaffected, and her parents are carriers. So her chance of being a carrier is two thirds."),
         ("s2", "Step two. Her husband's situation is exactly the same. Two thirds."),
         ("s3", "Step three. Where the slices overlap, both are carriers. Two thirds of two thirds is four out of nine."),
         ("s4", "Step four. Two carriers have an affected baby one time in four. Four out of nine, times one fourth, is one ninth."),
         ("s5", "So the risk is one ninth, about eleven percent."),
         ("s6", "Here's a twist. What if their first baby has cystic fibrosis? Now we know for sure that both parents are carriers."),
         ("s7", "The uncertainty collapses. Both two thirds become one. So the next baby's chance is one fourth, not one ninth."),
         ("m1", "A common mistake: using one half for each parent's carrier chance. An unaffected child of two carriers is a carrier two thirds of the time."),
         ("m2", "Another one: keeping one ninth after an affected baby is born. New information changes the odds."),
         ("try", "Your turn. Same couple, before any children. What's the chance that their first baby is an unaffected carrier?"),
         ("pause", PAUSE),
         ("ans1", "If both parents are carriers, which is four out of nine, the baby is a carrier half the time. That's two out of nine."),
         ("ans2", "If exactly one is a carrier, another four out of nine, the baby is a carrier half the time. Another two out of nine."),
         ("ans3", "If neither is a carrier, the baby can't be one. So two out of nine, plus two out of nine, is four out of nine."),
         ("recap", "To recap: unaffected with carrier parents means two thirds. Multiply both carrier chances, then one fourth. And update when you learn something new."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", diagram=PED18, items=[it("hook", "Her brother and his sister have CF · neither of them does", "bullet", hi=["her", "him"]),
               it("q", "Autosomal recessive → her parents and his parents are all Aa", "note")]),
          dict(from_="strat1", section="STRATEGY", items=[it("strat1", "P(she's a carrier) × P(he's a carrier) × P(two carriers → aa baby)", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", items=[it("k1", "Aa × Aa → 1 AA : 2 Aa : 1 aa", "bullet"), it("k2", "Unaffected → cross out aa → P(carrier) = ⅔", "bullet"),
               it("k3", "Area model: slice a unit square · shaded area = probability", "bullet")]),
          dict(from_="s1", section="WORKED SOLUTION", head="The area model", diagram=AREA18, items=[it("s1", "She is a carrier: ⅔"), it("s2", "He is a carrier: ⅔"),
               it("s3", "Both carriers: ⅔ × ⅔ = 4/9", hi=["both"]), it("s4", "4/9 × ¼ = 1/9", hi=["aff"]), it("s5", "P(baby has CF) = 1/9 ≈ 11%", "answer")]),
          dict(from_="s6", section="TWIST", head="New information", diagram=AREA18b, items=[it("s6", "First baby has CF → both parents ARE carriers", "warn"),
               it("s7", "⅔ → 1 for each · next baby: ¼", "answer")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ ½ for each parent → unaffected child of carriers is ⅔", "warn"),
               it("m2", "✗ Keeping 1/9 after an affected baby → update to ¼", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=AREA18c, items=[it("try", "Same couple: P(first baby is an unaffected carrier, Aa)?", "bullet"),
               it("ans1", "Both carriers 4/9 × ½ = 2/9"), it("ans2", "Exactly one carrier 4/9 × ½ = 2/9"), it("ans3", "Neither → 0 · total 4/9", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "⅔ × ⅔ × ¼ = 1/9 · update when you learn more", "good")])])

# =====================================================================
# hdx-19  Exactly two of four: count the birth orders
# =====================================================================
q, p_ = F(1, 4), F(3, 4)
orders = [o for o in itertools.product("aA", repeat=4) if o.count("a") == 2]
check(len(orders), 6); check(q * q * p_ * p_, F(9, 256)); check(6 * F(9, 256), F(27, 128))
check(round(float(F(27, 128)) * 100), 21)
o3 = [o for o in itertools.product("aA", repeat=3) if o.count("a") == 1]
check(len(o3), 3); check(3 * q * p_ * p_, F(27, 64))
KIDX = [170, 340, 510, 680]
ORDER19 = {"w": 860, "h": 520, "parts": [*[per(x, 120, "m" if i % 2 else "f", "aff" if i < 2 else "un", f"child {i + 1}") for i, x in enumerate(KIDX)],
    *[bd(x, 120, g) for x, g in zip(KIDX, ["aa", "aa", "A?", "A?"])],
    *[lab(x, 260, f, 48, ACC, show=0) for x, f in zip(KIDX, ["¼", "¼", "¾", "¾"])], *[lab(x, 260, "×", 40, MUTED, show=0) for x in (255, 425, 595)],
    lab(430, 390, "= 9/256  (one order)", 50, GOOD, show=1)]}
YS = [40 + i * 44 for i in range(16)]
hl = ["".join(o) for o in orders]
TP, POS = tree(60, 0, 170, YS, 4, hl, r=17, show=0, hshow=1)
TREE19 = {"w": 900, "h": 790, "parts": TP + [lab(760 + 50, POS[h][1], "✓", 30, GOOD, show=1) for h in hl] +
          [lab(200, 760, "a = affected ¼    A = not ¾", 30, MUTED, show=0), lab(680, 760, "6 paths with exactly two a", 30, GOOD, show=1)]}
YS3 = [80 + i * 70 for i in range(8)]
h3 = ["".join(o) for o in o3]
TP3, POS3 = tree(120, 0, 200, YS3, 3, h3, r=16, show=1, hshow=1)
TRY19 = {"w": 900, "h": 680, "parts": [bd(450, 200, "???", br=40, sp=110, hide=1), lab(450, 300, "three children", 34, ACC, hide=1), lab(450, 380, "each: aa ¼ · not aa ¾", 36, INK, hide=1), lab(450, 470, "exactly one aa?", 36, MUTED, hide=1)] + TP3 + [lab(810, POS3[h][1], "9/64", 30, GOOD, show=1) for h in h3] + [lab(450, 650, "3 × 9/64 = 27/64", 40, GOOD, show=2)]}
video(id="hdx-19", slug="exactly-two-of-four", level="R", title="Exactly Two of Four Kids: Count the Birth Orders",
  topic="exactly k of n children: the probability of one birth order times the number of orders, shown on a branching tree",
  tags=["probability", "binomial", "birth order", "Punnett square", "exactly two", "carrier parents"],
  lines=[("hook", "Both parents are carriers, and they plan to have four children. What's the chance that exactly two of them have the recessive trait?"),
         ("strat1", "Here is our strategy. Find the chance of one particular birth order. Then count how many orders there are, and multiply."),
         ("k1", "Key concept one. Each child of two carriers is little a little a one fourth of the time. Three fourths of the time, it's not."),
         ("k2", "Key concept two. Each birth is independent, like a fresh coin flip. So for one exact order, we multiply the chances."),
         ("k3", "Key concept three. Exactly two can happen in different orders. Each order is a separate outcome, so we add them up."),
         ("s1", "Step one. Pick one order: affected, affected, unaffected, unaffected. That's one fourth, times one fourth, times three fourths, times three fourths."),
         ("s2", "That's nine over two hundred fifty six."),
         ("s3", "Step two. Count the orders with a tree. Each child branches into affected or not. Four children make sixteen paths."),
         ("s4", "Now light up the paths with exactly two affected. There are six of them."),
         ("s5", "Another way to count: choose which two of the four children are affected. Four times three, divided by two, is six."),
         ("s6", "Step three. Six orders, each nine over two hundred fifty six. That's fifty four over two hundred fifty six."),
         ("s7", "That simplifies to twenty seven over one hundred twenty eight. About twenty one percent."),
         ("m1", "The most common mistake: forgetting the six. Nine over two hundred fifty six is just one order, not the whole answer."),
         ("m2", "Another one: using one half, not one fourth. Parents who are both carriers have a little a little a child one time out of four."),
         ("try", "Your turn. Two carriers have three children. What's the chance that exactly one of them is little a little a?"),
         ("pause", PAUSE),
         ("ans1", "One order: one fourth, times three fourths, times three fourths. That's nine over sixty four."),
         ("ans2", "The affected child can be first, second, or third. Three orders. Three times nine over sixty four is twenty seven over sixty four."),
         ("recap", "To recap: the chance of one order, times the number of orders. Draw the tree if you're not sure how many."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[it("hook", "Aa × Aa · four children · P(exactly two are aa)?", "bullet")]),
          dict(from_="strat1", section="STRATEGY", items=[it("strat1", "P(one order) × (number of orders)", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", items=[it("k1", "Each child: aa ¼ · not aa ¾", "bullet"), it("k2", "Independent births → multiply along one order", "bullet"),
               it("k3", "Different orders → add them", "bullet")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Step 1: one order", diagram=ORDER19, items=[it("s1", "aa, aa, A_, A_ → ¼ × ¼ × ¾ × ¾"), it("s2", "= 9/256", "good")]),
          dict(from_="s3", section="WORKED SOLUTION", head="Step 2: count the orders", diagram=TREE19, items=[it("s3", "4 children → 2⁴ = 16 paths"),
               it("s4", "Exactly two a: 6 paths", "good"), it("s5", "Or choose 2 of 4: (4 × 3) ÷ 2 = 6", "note")]),
          dict(from_="s6", section="WORKED SOLUTION", head="Step 3: multiply", items=[it("s6", "6 × 9/256 = 54/256"), it("s7", "= 27/128 ≈ 21%", "answer")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Stopping at 9/256 → that's ONE order. Multiply by 6.", "warn"),
               it("m2", "✗ Using ½ → Aa × Aa gives aa with ¼", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=TRY19, items=[it("try", "Aa × Aa · three children · P(exactly one aa)?", "bullet"),
               it("ans1", "One order: ¼ × ¾ × ¾ = 9/64"), it("ans2", "3 orders → 27/64", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "P(one order) × number of orders · draw the tree", "good")])])

# =====================================================================
# hdx-20  Work backward: parents from offspring ratios
# =====================================================================
def split(cross):
    """Phenotype counts (dominant first) for a two-gene cross like ('AaBb','aabb')."""
    from collections import Counter
    g1, g2 = cross
    def gam(g): return [a + b for a in g[0:2] for b in g[2:4]]
    cnt = Counter((("A" in x[0] + y[0]), ("B" in x[1] + y[1])) for x in gam(g1) for y in gam(g2))
    return [cnt[(True, True)], cnt[(True, False)], cnt[(False, True)], cnt[(False, False)]]
def ratio(v):
    from math import gcd
    from functools import reduce
    g = reduce(gcd, [x for x in v if x]); return [x // g for x in v]
check(ratio(split(("AaBb", "aabb"))), [1, 1, 1, 1]); check(ratio(split(("Aabb", "aaBb"))), [1, 1, 1, 1])
check(ratio(split(("AaBb", "Aabb"))), [3, 3, 1, 1]); check(ratio(split(("AaBb", "AaBb"))), [9, 3, 3, 1])
T, S_ = "#6b3fc4", "#e0762a"
ONE20 = {"w": 900, "h": 680, "parts": [lab(40, 40, "74 tall : 26 short", 34, INK, "left"), *bar(40, 70, 820, 70, [(74, "74 tall", T), (26, "26", S_)]),
    lab(450, 180, "≈ 3 : 1  →  Aa × Aa", 38, GOOD),
    lab(40, 260, "testcross: ? × aa", 34, INK, "left", show=1), *bar(40, 290, 820, 70, [(49, "49 tall", T), (51, "51 short", S_)], show=1),
    lab(450, 400, "≈ 1 : 1  →  Aa × aa", 38, GOOD, show=1),
    bd(220, 500, "Aa", show=2, dur=2.5), lab(320, 500, "×", 40, MUTED, show=2), bd(420, 500, "aa", show=2), arrow((500, 500), (580, 500), MUTED, show=2), bd(660, 500, "aa", show=2),
    lab(660, 560, "one aa baby", 26, S_, show=2), lab(220, 560, "proven Aa", 26, GOOD, show=2),
    lab(40, 630, "all tall?  → AA likely, but a small litter can fool you", 30, ACC, "left", show=3)]}
TWO20 = {"w": 900, "h": 680, "parts": [lab(40, 40, "1 : 1 : 1 : 1", 36, INK, "left"),
    *bar(40, 70, 820, 60, [(1, "AB", T), (1, "Ab", "#8d68d6"), (1, "aB", "#f09a55"), (1, "ab", S_)]),
    lab(450, 175, "gene A  1 : 1   ×   gene B  1 : 1", 32, ACC, show=0),
    rect(60, 220, 370, 80, "AaBb × aabb", "#e1f3e8", 36, GOOD, show=1), rect(470, 220, 370, 80, "Aabb × aaBb", "#e1f3e8", 36, GOOD, show=2),
    lab(450, 340, "same ratio → can't tell which!", 32, BAD, show=3),
    lab(40, 420, "3 : 3 : 1 : 1", 36, INK, "left", show=4), *bar(40, 450, 820, 60, [(3, "A_B_", T), (3, "A_bb", "#8d68d6"), (1, "aaB_", "#f09a55"), (1, "aabb", S_)], show=4),
    lab(450, 555, "A  3 : 1  ×  B  1 : 1", 32, ACC, show=4), rect(220, 590, 460, 76, "AaBb × Aabb", "#e1f3e8", 36, GOOD, show=5)]}
TRY20 = {"w": 900, "h": 520, "parts": [*bar(40, 60, 820, 70, [(9, "9", T), (3, "3", "#8d68d6"), (3, "3", "#f09a55"), (1, "1", S_)]),
    lab(450, 200, "A_ : aa = 12 : 4 = 3 : 1", 34, ACC, show=1), lab(450, 260, "B_ : bb = 12 : 4 = 3 : 1", 34, ACC, show=1),
    rect(200, 340, 500, 90, "AaBb × AaBb", "#e1f3e8", 44, GOOD, show=2)]}
video(id="hdx-20", slug="work-backward", level="R", title="Work Backward: Find the Parents from the Babies",
  topic="inferring parent genotypes from offspring ratios: three to one, one to one, testcrosses and two-gene ratios",
  tags=["offspring ratios", "testcross", "dihybrid", "9:3:3:1", "parent genotypes", "monohybrid cross"],
  lines=[("hook", "A breeder shows you a litter, but not the parents. Can you figure out the parents' genotypes from the babies alone?"),
         ("strat1", "Here is our strategy. Turn the offspring counts into a ratio. Then match the ratio to the cross that makes it."),
         ("k1", "Key concept one. Big A little a times big A little a gives three dominant to one recessive."),
         ("k2", "Key concept two. Big A little a times little a little a gives one to one. Crossing with the recessive is a testcross."),
         ("k3", "Key concept three. For two genes, split the ratio into one gene at a time, and match each piece."),
         ("s1", "Step one. Seventy four tall plants and twenty six short. That's close to three to one. So both parents are big A little a."),
         ("s2", "Step two. A testcross gives forty nine tall and fifty one short. That's one to one. So the tall parent is big A little a."),
         ("s3", "In fact, one short baby is enough proof. That baby got a little a from each parent, including the tall one."),
         ("s4", "What if every baby is tall? Probably big A big A. But in a small litter, a carrier parent could just be lucky."),
         ("s5", "Step three. Two genes, with a one, one, one, one ratio. Split it. Each gene is one to one, so each gene is a testcross."),
         ("s6", "That fits big A little a, big B little b, crossed with little a little a, little b little b."),
         ("s7", "But it also fits big A little a, little b little b, crossed with little a little a, big B little b. Same ratio!"),
         ("s7b", "So from these babies alone, you can't tell which pair of parents it was."),
         ("s8", "And three, three, one, one? Split it. The first gene is three to one, and the second gene is one to one."),
         ("s9", "So the parents are big A little a, big B little b, crossed with big A little a, little b little b."),
         ("m1", "A common mistake: expecting exact numbers. Real counts wobble. Seventy four to twenty six still means three to one."),
         ("m2", "Another one: stopping at the first answer that fits. Always check whether another pair of parents gives the same ratio."),
         ("try", "Your turn. A two gene cross gives nine, three, three, one. What were the parents?"),
         ("pause", PAUSE),
         ("ans1", "Split it. Nine plus three is twelve, to three plus one is four. Three to one for each gene."),
         ("ans2", "Three to one means a carrier cross for both genes. So both parents are big A little a, big B little b."),
         ("recap", "To recap: find the ratio, split it gene by gene, and match each piece. Three to one, one to one, or all dominant."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[it("hook", "Babies → parents' genotypes?", "bullet")]),
          dict(from_="strat1", section="STRATEGY", items=[it("strat1", "Counts → ratio → match the cross", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", items=[it("k1", "Aa × Aa → 3 : 1", "bullet"), it("k2", "Aa × aa → 1 : 1 (testcross)", "bullet"),
               it("k3", "Two genes: split the ratio gene by gene", "bullet")]),
          dict(from_="s1", section="WORKED SOLUTION", head="One gene", diagram=ONE20, items=[it("s1", "74 : 26 ≈ 3 : 1 → Aa × Aa"), it("s2", "49 : 51 ≈ 1 : 1 → Aa × aa"),
               it("s3", "One aa baby proves the dominant parent is Aa", "good"), it("s4", "All dominant → AA likely · beware small samples", "note")]),
          dict(from_="s5", section="WORKED SOLUTION", head="Two genes", diagram=TWO20, items=[it("s5", "1:1:1:1 = (1:1) × (1:1)"), it("s6", "AaBb × aabb ✓"),
               it("s7", "Aabb × aaBb ✓ too", "warn"), it("s7b", "Ambiguous: can't tell which!", "warn"), it("s8", "3:3:1:1 = (3:1) × (1:1)"), it("s9", "→ AaBb × Aabb", "good")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Expecting exact numbers → 74 : 26 is still 3 : 1", "warn"),
               it("m2", "✗ One answer and done → check for another cross with the same ratio", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=TRY20, items=[it("try", "9 : 3 : 3 : 1 → parents?", "bullet"),
               it("ans1", "Each gene 12 : 4 = 3 : 1"), it("ans2", "AaBb × AaBb", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Ratio → split by gene → 3:1, 1:1, or all dominant", "good")])])

# =====================================================================
# Shorts hds-01..05 (portrait)
# =====================================================================
def mini(kind):
    """Small pedigrees for the four clues."""
    if kind == "rec": return [per(330, 120, "m", show=0), per(570, 120, "f", show=0), *fam(330, 570, 120, [450], 330, show=0), per(450, 330, "f", "aff", show=0)]
    if kind == "notxr": return [per(330, 120, "m", show=0), per(570, 120, "f", show=0), *fam(330, 570, 120, [450], 330, show=0), per(450, 330, "f", "aff", show=0)]
    if kind == "f2s": return [per(330, 120, "m", "aff", show=0), per(570, 120, "f", show=0), *fam(330, 570, 120, [450], 330, show=0), per(450, 330, "m", "aff", show=0)]
    if kind == "xd":
        xs = [210, 370, 530, 690]
        return [per(330, 120, "m", "aff", show=0), per(570, 120, "f", show=0), *fam(330, 570, 120, xs, 330, show=0),
                *[per(x, 330, s, st, show=0) for x, s, st in zip(xs, "fmfm", ["aff", "un", "aff", "un"])]]
CLUES = {"w": 900, "h": 560}
def clue(kind, txt, show_txt=1, extra=()):
    return {**CLUES, "parts": mini(kind) + [lab(450, 480, txt, 40, GOOD, show=show_txt)] + list(extra)}
video(id="hds-01", slug="pedigree-four-clues", level="R", short=True, pair="hdx-16", title="Four Clues That Crack a Pedigree",
  topic="the four quick clues for reading a pedigree",
  tags=["pedigree", "inheritance patterns", "autosomal recessive", "X-linked", "genetics"],
  lines=[("hook", "Four clues crack almost any pedigree. Ready?"),
         ("c1", "Clue one. Two unaffected parents with an affected child? The trait is recessive."),
         ("c2", "Clue two. An affected daughter with an unaffected father? It can't be X linked recessive. Her dad would have to be affected too."),
         ("c3", "Clue three. A father passes it to his son? It can't be X linked. A dad gives his son a Y."),
         ("c4", "Clue four. An affected father, and every daughter is affected, but no sons? Think X linked dominant."),
         ("pause", "Pause now! Two unaffected parents have an affected son. Which patterns can you rule out?"),
         ("ans", "Both dominant patterns. A dominant trait would show up in one of the parents."),
         ("recap", "Recessive hides. Dominant shows. And Dad's X goes only to his daughters."),
         ("cta", CTA_S)],
  scenes=[dict(from_="hook", section="PEDIGREE CLUES", items=[it("hook", "4 clues · under 1 minute", "good")]),
          dict(from_="c1", section="CLUE 1", diagram=clue("rec", "→ recessive", 1), items=[it("c1", "Unaffected parents · affected child", "bullet"), it("c1", "Recessive", "answer", frac=.85)]),
          dict(from_="c2", section="CLUE 2", diagram=clue("notxr", "X-linked recessive needs an affected dad", 1), items=[it("c2", "Affected daughter · unaffected dad", "bullet"), it("c2", "Not X-linked recessive", "answer", frac=.85)]),
          dict(from_="c3", section="CLUE 3", diagram=clue("f2s", "dad → son: not X-linked", 1), items=[it("c3", "Father passes it to son", "bullet"), it("c3", "Not X-linked", "answer", frac=.8)]),
          dict(from_="c4", section="CLUE 4", diagram=clue("xd", "X-linked dominant", 1), items=[it("c4", "Affected dad → all daughters, no sons", "bullet"), it("c4", "X-linked dominant", "answer", frac=.85)]),
          dict(from_="pause", section="YOUR TURN", pause=True, diagram={**CLUES, "parts": [per(330, 120, "m"), per(570, 120, "f"), *fam(330, 570, 120, [450], 330), per(450, 330, "m", "aff"),
               lab(450, 480, "dominant ✗  (both kinds)", 40, BAD, show=1)]}, items=[it("pause", "Rule out which patterns?", "bullet"), it("ans", "Both dominant patterns", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Recessive hides · dominant shows · dad's X → daughters only", "good")])])

P02 = {"w": 900, "h": 520, "parts": [*fam(300, 600, 100, [300, 600], 330), per(300, 100, "m", id="dad"), per(600, 100, "f", id="mom"),
    per(300, 330, "m", "aff", id="son"), per(600, 330, "f", id="sis"), bd(300, 330, "hY", show=1), bd(300, 100, "HY", show=1),
    arrow((250, 150), (250, 280), ACC, label="Y", lx=-36, ly=0, show=1), bd(600, 100, "H?", show=0, hide=2), bd(600, 100, "Hh", show=2),
    lab(600, 30, "obligate carrier", 32, GOOD, show=3)]}
P02b = {"w": 900, "h": 720, "parts": [*fam(300, 600, 100, [300, 600], 330), per(300, 100, "m"), per(600, 100, "f"), per(300, 330, "m", "aff"), per(600, 330, "f", id="sis"),
    bd(300, 330, "hY"), bd(300, 100, "HY"), bd(600, 100, "Hh"), bd(600, 330, "H?"), lab(600, 420, "carrier ½", 34, GOOD, show=1),
    *fam(600, 800, 330, [700], 570, show=2), per(800, 330, "m", show=2), per(700, 570, "m", "unk", show=2), lab(700, 660, "affected ¼", 34, BAD, show=2)]}
video(id="hds-02", slug="obligate-carrier", level="R", short=True, pair="hdx-17", title="Affected Son, Healthy Dad: Look at Mom",
  topic="obligate carriers in X-linked recessive pedigrees",
  tags=["obligate carrier", "X-linked recessive", "hemophilia", "pedigree", "genetics"],
  lines=[("hook", "A boy has an X linked recessive disease. His mom and dad are both unaffected. Who passed it to him?"),
         ("k1", "A boy gets a Y from his dad. So his only X came from his mom."),
         ("k2", "Mom is unaffected. So she has one normal X, and one X carrying the allele."),
         ("k3", "She must be a carrier. We call her an obligate carrier."),
         ("pause", "Pause now! What's the chance that his sister is a carrier too?"),
         ("ans", "One half. She got Dad's normal X, and one of Mom's two X chromosomes."),
         ("bonus", "And her son? One half times one half. One fourth."),
         ("recap", "Affected son, unaffected dad? Look to his mother. She's the carrier."),
         ("cta", CTA_S)],
  scenes=[dict(from_="hook", section="X-LINKED RECESSIVE", diagram=P02, items=[it("hook", "Affected son · unaffected parents", "bullet", hi=["son"]), it("k1", "Dad → Y · Mom → X", "bullet"),
               it("k2", "Mom: one normal X + one h", "bullet", hi=["mom"]), it("k3", "Obligate carrier!", "answer")]),
          dict(from_="pause", section="YOUR TURN", pause=True, diagram=P02b,
               items=[it("pause", "P(sister is a carrier)?", "bullet"), it("ans", "½", "answer", hi=["sis"]), it("bonus", "Her son: ½ × ½ = ¼", "good")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Affected son + unaffected dad → mom is the carrier", "good")])])

S3, X3, Y3 = 520, 230, 110
A03 = {"w": 900, "h": 720, "parts": [rect(X3, Y3, S3, S3, None, "#ffffff", r=4),
    area(X3, Y3, S3, (0, c), (0, 1), "rgba(107,63,196,.18)", show=1, dir="x"), lab(X3 + S3 / 3, Y3 - 35, "her ⅔", 36, ACC, show=1),
    area(X3, Y3, S3, (0, 1), (0, c), "rgba(107,63,196,.18)", show=1, dir="y", dur=1.4), lab(X3 - 20, Y3 + S3 / 3, "his ⅔", 36, ACC, "right", show=1),
    area(X3, Y3, S3, (0, c), (0, c), "rgba(107,63,196,.35)", "4/9", size=48, show=2),
    area(X3, Y3, S3, (0, c), (0, c / 4), DARK, "1/9", size=44, tc="#ffffff", show=4, dir="y")]}
video(id="hds-03", slug="both-sides-one-ninth", level="R", short=True, pair="hdx-18", title="Two Thirds, Two Thirds, One Fourth: The One Ninth Risk",
  topic="carrier risk from both sides of a family",
  tags=["carrier probability", "two thirds", "one ninth", "cystic fibrosis", "genetics probability"],
  lines=[("hook", "Her brother has cystic fibrosis. So does her husband's sister. Neither of them has it. What about their baby?"),
         ("k1", "On both sides, all four parents are carriers. Being unaffected crosses out one box, so each is a carrier two thirds of the time."),
         ("k2", "Slice a square. Two thirds one way for her, and two thirds the other way for him."),
         ("k3", "Where they overlap, she and he are both carriers. That's four out of nine."),
         ("pause", "Pause now! Two carriers have an affected baby one time in four. So what's the total chance?"),
         ("ans", "Four out of nine, times one fourth. One ninth!"),
         ("twist", "But if their first baby is affected, both are carriers for sure. Then each baby's chance is one fourth."),
         ("recap", "Two thirds, times two thirds, times one fourth. And update when you learn more."),
         ("cta", CTA_S)],
  scenes=[dict(from_="hook", section="BOTH SIDES", diagram=A03, items=[it("hook", "Her brother + his sister have CF", "bullet"), it("k1", "She and he: carrier ⅔ each", "bullet"), it("k3", "Both carriers: 4/9", "good"),
               it("pause", "4/9 × ¼ = ?", "bullet"), it("ans", "1/9 ≈ 11%", "answer")], pause=True),
          dict(from_="twist", section="TWIST", items=[it("twist", "Affected first baby → both carriers for sure → ¼", "warn")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "⅔ × ⅔ × ¼ = 1/9 · update with new facts", "good")])])

ROW4 = [210, 370, 530, 690]
SIX = ["aaAA", "aAaA", "aAAa", "AaaA", "AaAa", "AAaa"]
check(sorted(SIX), sorted(hl))
O04 = {"w": 900, "h": 720, "parts": [*[bd(x, 90, g, br=34, show=1) for x, g in zip(ROW4, "aaAA")], *[lab(x, 170, f, 44, ACC, show=1) for x, f in zip(ROW4, "¼¼¾¾")],
    lab(450, 250, "= 9/256", 52, GOOD, show=1),
    *[bd(x, 330 + 62 * i, g, br=24, show=3, dur=.4 + .25 * i) for i, o in enumerate(SIX) for x, g in zip(ROW4, o)],
    *[lab(820, 330 + 62 * i, str(i + 1), 34, GOOD, show=3) for i in range(6)]]}
video(id="hds-04", slug="why-times-six", level="R", short=True, pair="hdx-19", title="Exactly Two of Four Kids: Why Times Six?",
  topic="exactly two of four children: counting birth orders",
  tags=["probability", "binomial", "birth order", "genetics probability", "carrier parents"],
  lines=[("hook", "Two carriers have four kids. What's the chance that exactly two have the recessive trait?"),
         ("s1", "One order, like yes, yes, no, no. One fourth, one fourth, three fourths, three fourths. Nine over two hundred fifty six."),
         ("s2", "But the two could be any two of the four kids."),
         ("pause", "Pause now! How many different orders have exactly two?"),
         ("ans", "Six! Here they are. Each one has the same chance, nine over two hundred fifty six."),
         ("s3", "So six times nine over two hundred fifty six. Twenty seven over one hundred twenty eight. About twenty one percent."),
         ("recap", "Exactly means count the orders. Don't forget the six!"),
         ("cta", CTA_S)],
  scenes=[dict(from_="hook", section="EXACTLY TWO", diagram=O04, pause=True, items=[it("hook", "Aa × Aa · 4 kids · exactly 2 aa?", "bullet"), it("s1", "One order: 9/256"),
               it("s2", "Which two? Many orders…", "bullet"), it("ans", "6 orders", "good")]),
          dict(from_="s3", section="ANSWER", items=[it("s3", "6 × 9/256 = 27/128 ≈ 21%", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Exactly → count the orders · don't forget the 6!", "good")])])

P05 = {"w": 900, "h": 720, "parts": [per(300, 100, "m", "aff", "black"), per(600, 100, "f", label="white"), ln((340, 100), (560, 100)), bd(300, 100, "B?"), bd(600, 100, "bb"),
    rect(40, 230, 390, 70, "if BB: all black", SOFT, 32, ACC, show=1), rect(470, 230, 390, 70, "if Bb: half white", SOFT, 32, ACC, show=2),
    *fam(300, 600, 100, [270, 390, 510, 630], 440, show=4), *[per(x, 440, "m" if i % 2 else "f", "aff" if i != 2 else "un", show=4) for i, x in enumerate([270, 390, 510, 630])],
    lab(510, 520, "white!", 34, S_, show=4), bd(510, 440, "bb", show=5), bd(300, 100, "Bb", show=5, dur=1.5), lab(450, 650, "black parent = Bb", 44, GOOD, show=5)]}
video(id="hds-05", slug="one-baby-proves-it", level="R", short=True, pair="hdx-20", title="Testcross: One Baby Proves It",
  topic="the testcross: one recessive offspring proves the parent is heterozygous",
  tags=["testcross", "heterozygous", "genotype", "guinea pig", "genetics"],
  lines=[("hook", "A black guinea pig. Is it big B big B, or big B little b? You can't tell just by looking."),
         ("s1", "So do a testcross. Mate it with a white one, little b little b."),
         ("s2", "If it's big B big B, every baby gets a big B. They're all black."),
         ("s3", "If it's big B little b, about half the babies get a little b from it. They're white."),
         ("pause", "Pause now! The litter has one white baby. What is the black parent?"),
         ("ans", "Big B little b! That white baby got a little b from each parent."),
         ("s4", "But if all the babies are black? Probably big B big B. With a small litter, though, you could just be lucky."),
         ("recap", "One recessive baby proves the parent is a carrier."),
         ("cta", CTA_S)],
  scenes=[dict(from_="hook", section="TESTCROSS", diagram=P05, pause=True, items=[it("hook", "Black: BB or Bb?", "bullet"), it("s1", "Cross with bb", "bullet"),
               it("s2", "BB → all black", "bullet"), it("s3", "Bb → about half white", "bullet"), it("pause", "One white baby → ?", "bullet"), it("ans", "Bb!", "answer")]),
          dict(from_="s4", section="CAREFUL", items=[it("s4", "All black → probably BB · small litters can fool you", "warn")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "One recessive baby → the parent is a carrier", "good")])])
# the pause diagram index: pause is item index? hds-05 items are hook,s1,s2,s3,ans → kids appear at 'pause' via show=3? fix below

# =====================================================================
# BATCH B
# =====================================================================
import random, math
from make_hdx import chrom, punnett
BL, PK = "#4a7fe0", "#e86fa6"
WORDS = "zero one two three four five six seven eight nine ten".split()
def wf(seed, N=10, start=5, gens=12):
    """Wright-Fisher bead jar: each generation draws N beads at random from the last one (fixed seed)."""
    r = random.Random(seed); cur = ["A"] * start + ["a"] * (N - start); rows = [cur]
    for _ in range(gens):
        cur = sorted((r.choice(cur) for _ in range(N)), key=lambda c: c == "a"); rows.append(cur)
        if len(set(cur)) == 1: break
    return ["".join(x) for x in rows]

# ---------- hdx-21  count chromosomes ----------
def cellc(x, y, r, chs, **kw):
    """A cell; chs = [(color, height, two, band)]."""
    out = [circ(x, y, r, "#ffffff", stroke="#9b93b5", lw=4, **kw)]
    n = len(chs); gap = min(46, 1.7 * r / max(n, 1))
    for i, ch in enumerate(chs):
        col, h, two = ch[:3]; band = ch[3] if len(ch) > 3 else None
        out.append(chrom(x + (i - (n - 1) / 2) * gap, y, h, col, two, w=16 if two else 13, band=band, **kw))
    return out
def count(x, y, a, b, **kw): return [rect(x - 130, y, 260, 60, f"{a} · {b}", "#1d1a2e", 30, "#7CFC9A", stroke=False, r=12, **kw)]
G1 = [(BL, 100, False), (PK, 100, False), (BL, 56, False), (PK, 56, False)]
SX = [(BL, 100, True), (PK, 100, True), (BL, 56, True), (PK, 56, True)]
MIT21 = {"w": 1300, "h": 480, "parts": [lab(150, 25, "G₁", 34, ACC), *count(150, 50, "4 chr", "4 ct"), *cellc(150, 300, 110, G1),
    lab(150, 450, "chromosomes · chromatids", 24, MUTED),
    arrow((270, 300), (390, 300), MUTED, show=1), lab(330, 340, "S phase", 26, MUTED, show=1),
    lab(510, 25, "after S", 34, ACC, show=1), *count(510, 50, "4 chr", "8 ct", show=1), *cellc(510, 300, 110, SX, show=1),
    arrow((630, 300), (790, 215), MUTED, show=2), arrow((630, 300), (790, 385), MUTED, show=2), lab(690, 300, "mitosis", 26, MUTED, "left", show=2),
    lab(1000, 25, "two 2n cells", 34, ACC, show=2), *count(1000, 50, "4 chr", "4 ct", show=2),
    *cellc(880, 215, 75, G1, show=2), *cellc(880, 395, 75, G1, show=2), *count(1120, 215, "4 chr", "4 ct", show=2), *count(1120, 375, "4 chr", "4 ct", show=2)]}
X1_ = [(BL, 100, True, PK), (PK, 100, True, BL)]
MEI21 = {"w": 1300, "h": 490, "parts": [lab(120, 25, "after S", 32, ACC), *count(120, 50, "4 chr", "8 ct"), *cellc(120, 300, 100, SX),
    arrow((225, 300), (290, 300), MUTED, show=0), lab(400, 25, "prophase I", 32, ACC, show=0),
    *cellc(400, 300, 100, [(BL, 100, True, PK), (PK, 100, True, BL), (BL, 56, True), (PK, 56, True)], show=0), lab(400, 440, "pairs cross over", 26, BAD, show=0),
    arrow((505, 300), (625, 220), MUTED, show=1), arrow((505, 300), (625, 390), MUTED, show=1), lab(700, 25, "meiosis I", 32, ACC, show=1), *count(700, 50, "2 chr", "4 ct", show=1),
    *cellc(700, 220, 70, [(BL, 100, True, PK), (BL, 56, True)], show=1), *cellc(700, 390, 70, [(PK, 100, True, BL), (PK, 56, True)], show=1),
    *[arrow(a_, b_, MUTED, show=2) for a_, b_ in [((775, 220), (950, 170)), ((775, 220), (950, 260)), ((775, 390), (950, 350)), ((775, 390), (950, 440))]],
    lab(1000, 25, "meiosis II", 32, ACC, show=2), *count(1000, 50, "2 chr", "2 ct", show=2),
    *[p for y, ch in [(170, [(BL, 70, False), (BL, 40, False)]), (260, [(PK, 70, False), (BL, 40, False)]), (350, [(PK, 70, False), (PK, 40, False)]), (440, [(BL, 70, False), (PK, 40, False)])]
      for p in cellc(1000, y, 42, ch, show=2)], lab(1180, 300, "four n cells", 30, ACC, show=2)]}
HUM21 = {"w": 900, "h": 520, "parts": [{"k": "table", "at": [60, 40], "cw": 260, "ch": 88, "head": True, "size": 36,
    "rows": [["stage", "chromosomes", "chromatids"], ["G₁", "46", "46"], ["after S", "46", "92"], ["after meiosis I", "23", "46"], ["after meiosis II", "23", "23"]]}]}
TRY21 = {"w": 900, "h": 560, "parts": [*cellc(450, 230, 190, [(BL if i % 2 else PK, 70 + (i % 3) * 18, True) for i in range(7)], show=1),
    lab(450, 30, "metaphase II: 23 chromosomes on the midline (7 shown)", 28, MUTED, show=1), *count(450, 460, "23 chr", "46 ct", show=2)]}
check((46, 46 * 2, 23, 46, 23, 23), (46, 92, 23, 46, 23, 23))
video(id="hdx-21", slug="count-chromosomes", level="R", title="Count Chromosomes and Chromatids: Mitosis vs Meiosis",
  topic="counting chromosomes and chromatids through S phase, mitosis, meiosis I and meiosis II",
  tags=["chromosomes", "chromatids", "mitosis", "meiosis", "sister chromatids", "crossing over", "cell division"],
  lines=[("hook", "A human cell has forty six chromosomes. After it copies its DNA, does it have ninety two? Let's learn to count like a pro."),
         ("strat1", "Here is our strategy. Follow one small cell through every step, and count two things: chromosomes and chromatids."),
         ("k1", "Key concept one. The counting rule. Count the centromeres. Two sister chromatids joined together still count as one chromosome."),
         ("k2", "Key concept two. In S phase, each chromosome copies itself. The chromatids double, but the chromosome count stays the same."),
         ("k3", "Now, key concept three. Homologs are matching chromosomes, one from Mom and one from Dad. Sisters are identical copies joined at the centromere."),
         ("s1", "Step one. Here's a cell where two n equals four. Four chromosomes, in two matching pairs. Before S phase, that's four chromatids."),
         ("s2", "After S phase, each chromosome is an X shape. Still four chromosomes, but now eight chromatids."),
         ("s3", "Step two. Mitosis. The sisters pull apart. Each new cell gets four chromosomes. Two identical cells, both two n."),
         ("s4", "Step three. Meiosis one. First the homologs pair up and swap pieces, in prophase one. This is crossing over."),
         ("s5", "Then the homologs separate. Each cell gets two chromosomes, still X shaped. So two chromosomes and four chromatids."),
         ("s6", "Step four. Meiosis two. Now the sisters separate. Four cells, each with two chromosomes and two chromatids."),
         ("s7", "For humans: before S phase, forty six chromosomes and forty six chromatids. After S phase, forty six and ninety two."),
         ("s8", "After meiosis one, twenty three and forty six. After meiosis two, twenty three and twenty three."),
         ("m1", "A common mistake: counting each chromatid as a chromosome. An X shape is one chromosome, with two chromatids."),
         ("m2", "Another one: mixing up the two divisions. Meiosis one separates homologs. Meiosis two separates sisters, just like mitosis."),
         ("try", "Your turn. How many chromatids are in a human cell at metaphase two of meiosis?"),
         ("pause", PAUSE),
         ("ans1", "After meiosis one, the cell has twenty three chromosomes. At metaphase two, they're still X shaped, lined up in the middle."),
         ("ans2", "Twenty three chromosomes, each with two chromatids. That's forty six chromatids."),
         ("recap", "To recap: count centromeres for chromosomes. S phase doubles the chromatids. Meiosis one splits homologs, and meiosis two splits sisters."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[it("hook", "46 chromosomes → copy the DNA → 92?", "bullet")]),
          dict(from_="strat1", section="STRATEGY", items=[it("strat1", "Follow one cell · count chromosomes AND chromatids at every step", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", items=[it("k1", "Chromosomes = centromeres · joined sisters count as ONE", "bullet"),
               it("k2", "S phase: chromatids double, chromosomes don't", "bullet"), it("k3", "Homologs: one from mom, one from dad · sisters: identical copies", "bullet")]),
          dict(from_="s1", section="WORKED SOLUTION", head="S phase and mitosis (2n = 4)", wide=True, diagram=MIT21, items=[it("s1", "G₁: 4 chromosomes · 4 chromatids"),
               it("s2", "After S: 4 chromosomes · 8 chromatids"), it("s3", "Mitosis: sisters split → two 2n cells, 4 · 4", "good")]),
          dict(from_="s4", section="WORKED SOLUTION", head="Meiosis", wide=True, diagram=MEI21, items=[it("s4", "Prophase I: homologs pair and cross over"),
               it("s5", "Meiosis I: homologs split → 2 chromosomes · 4 chromatids"), it("s6", "Meiosis II: sisters split → 2 · 2, four cells", "good")]),
          dict(from_="s7", section="WORKED SOLUTION", head="Human numbers", diagram=HUM21, items=[it("s7", "G₁ 46 · 46 → after S 46 · 92", hi=["row1", "row2"]),
               it("s8", "Meiosis I 23 · 46 → meiosis II 23 · 23", "good", hi=["row3", "row4"])]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Counting chromatids as chromosomes → an X is ONE chromosome", "warn"),
               it("m2", "✗ Mixing up I and II → I splits homologs, II splits sisters", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=TRY21, items=[it("try", "Human cell at metaphase II: how many chromatids?", "bullet"),
               it("ans1", "23 chromosomes, still X-shaped"), it("ans2", "23 × 2 = 46 chromatids", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Centromeres = chromosomes · S doubles chromatids · I splits homologs · II splits sisters", "good")])])

# ---------- hdx-22  read a karyotype ----------
def kh(n): return {"X": 110, "Y": 42}[n] if isinstance(n, str) else 150 - (n - 1) * 5
KROWS = [([1, 2, 3, 4, 5], 175, 170), ([6, 7, 8, 9, 10, 11, 12], 340, 120), ([13, 14, 15, 16, 17, 18], 485, 140), ([19, 20, 21, 22, "sex"], 615, 160)]
def karyo(extra=None, sex="XY", missing_sex=False, show=None, hi_n=None, x0=90):
    out = []
    for nums_, base, sp in KROWS:
        for i, n in enumerate(nums_):
            x = x0 + i * sp
            pair = [sex[0], sex[1]] if n == "sex" else [n, n]
            if n == "sex" and missing_sex: pair = [sex[0]]
            if n == extra: pair = pair + [n]
            for j, m in enumerate(pair):
                h = kh(m); col = "#7a5cc4" if n == "sex" else BL
                out.append(chrom(x - 16 + j * 30, base - h / 2, h, col, False, w=14, band="#2a3f80" if n != "sex" else "#4b2f8f", show=show, id=f"c{n}" if n == hi_n else None))
            out.append(lab(x + (15 if n == extra else 0), base + 24, "".join(pair) if n == "sex" else str(n), 22, MUTED, show=show))
    return out
rs = random.Random(22)
SCAT = [(rs.uniform(-150, 150), rs.uniform(-150, 150), rs.uniform(-1.5, 1.5), rs.choice([40, 60, 80, 100])) for _ in range(18)]
def scatter(band, **kw):
    return [chrom(450 + dx, 300 + dy, h, BL, True, w=12, ang=a, band="#2a3f80" if band else None, **kw) for dx, dy, a, h in SCAT if dx * dx + dy * dy < 170 ** 2]
KARY22 = {"w": 1000, "h": 740, "parts": [circ(450, 300, 220, "#ffffff", stroke="#9b93b5", lw=4, hide=2), *scatter(False, hide=1), *scatter(True, show=1, hide=2),
    lab(450, 560, "metaphase: most condensed", 30, ACC, hide=1), lab(450, 560, "stained: bands show", 30, ACC, show=1, hide=2),
    *karyo(extra=21, sex="XY", show=2, hi_n=21), rect(330, 660, 340, 66, "47,XY,+21", "#e1f3e8", 38, GOOD, show=4)]}
TRY22 = {"w": 1000, "h": 740, "parts": [*karyo(extra=18, sex="XX", show=1, hi_n=18), rect(330, 660, 340, 66, "47,XX,+18", "#e1f3e8", 38, GOOD)]}
check(46 + 1, 47); check(46 - 1, 45)
video(id="hdx-22", slug="read-a-karyotype", level="R", title="Read a Karyotype: Count, Pair, and Write the Code",
  topic="how a karyotype is made and read, and karyotype notation such as 47,XY,+21",
  tags=["karyotype", "trisomy 21", "Down syndrome", "chromosome notation", "aneuploidy", "sex chromosomes"],
  lines=[("hook", "Doctors can photograph all of a person's chromosomes in one picture, called a karyotype. What can it tell us, and what can't it?"),
         ("strat1", "Here is our strategy. Learn how a karyotype is made. Then count, pair, and write the result in a standard code."),
         ("k1", "Key concept one. Humans have twenty two pairs of autosomes, plus two sex chromosomes. X X is female, and X Y is male."),
         ("k2", "Now, key concept two. Homolog pairs are matched by size, by where the centromere sits, and by their stripe pattern, called bands."),
         ("k3", "Now, key concept three. The code. First the total number, then the sex chromosomes, then any extra or missing chromosome."),
         ("s1", "Step one. Collect dividing cells, and stop them at metaphase, when the chromosomes are most condensed."),
         ("s2", "Step two. Stain them, so each chromosome shows its bands. Then take a picture."),
         ("s3", "Step three. Pair the homologs, and line them up from biggest to smallest, roughly. Number one is the largest."),
         ("s4", "Step four. Count. Here, chromosome twenty one has three copies. That's forty seven chromosomes in total."),
         ("s5", "The sex chromosomes are X and Y. So we write forty seven, X Y, plus twenty one. That's trisomy twenty one, or Down syndrome."),
         ("s6", "Two more codes. Forty five, X means just one X and no second sex chromosome. Forty seven, X X Y has an extra X."),
         ("m1", "A common mistake: expecting to see a point mutation. One changed base is far too small. Karyotypes show big changes, like deletions and translocations."),
         ("m2", "Another one: forgetting to include the sex chromosomes in the total count."),
         ("try", "Your turn. A karyotype reads forty seven, X X, plus eighteen. What does it mean?"),
         ("pause", PAUSE),
         ("ans1", "Forty seven chromosomes. X X means female. Plus eighteen means an extra chromosome eighteen."),
         ("ans2", "So it's a female with trisomy eighteen."),
         ("recap", "To recap: arrest, stain, pair, count. Then write the total, the sex chromosomes, and any extra or missing one."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[it("hook", "One picture of all the chromosomes: what can it show?", "bullet")]),
          dict(from_="strat1", section="STRATEGY", items=[it("strat1", "Make it → pair → count → write the code", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", items=[it("k1", "22 pairs of autosomes + XX (female) or XY (male)", "bullet"),
               it("k2", "Match homologs by size · centromere · bands", "bullet"), it("k3", "Code: total, sex chromosomes, +/− extra or missing", "bullet")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Make and read a karyotype", diagram=KARY22, items=[it("s1", "Arrest dividing cells at metaphase"),
               it("s2", "Stain → bands → photograph"), it("s3", "Pair homologs, largest to smallest"), it("s4", "Three copies of 21 → 47 in total", hi=["c21"]),
               it("s5", "47,XY,+21 = trisomy 21 (Down syndrome)", "answer")]),
          dict(from_="s6", section="MORE CODES", items=[it("s6", "45,X → one X only · 47,XXY → an extra X", "good")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Point mutations are too small to see → big deletions and translocations show", "warn"),
               it("m2", "✗ Leaving the sex chromosomes out of the total", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=TRY22, items=[it("try", "Read: 47,XX,+18", "bullet"),
               it("ans1", "47 total · XX female · extra 18", hi=["c18"]), it("ans2", "Female with trisomy 18", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Arrest · stain · pair · count → total, sex chromosomes, extra or missing", "good")])])

# ---------- hdx-23  replication fork ----------
def on(a, b, k, off=0):
    """Point a fraction k along segment a→b, pushed `off` pixels sideways (normal to the left)."""
    (x1, y1), (x2, y2) = a, b; L = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** .5; nx, ny = -(y2 - y1) / L, (x2 - x1) / L
    return (x1 + (x2 - x1) * k + nx * off, y1 + (y2 - y1) * k + ny * off)
TOP, BOT, FK = ((60, 60), (520, 270)), ((60, 540), (520, 330)), (520, 300)
DARKS = "#2a2440"
def fork(parts_extra):
    return {"w": 960, "h": 620, "parts": [wire(*TOP, w=8, color=DARKS), wire(*BOT, w=8, color=DARKS), wire((520, 270), (920, 270), w=8, color=DARKS), wire((520, 330), (920, 330), w=8, color=DARKS),
        *[wire((x, 270), (x, 330), w=3, color="#b9b3c8") for x in range(590, 920, 30)],
        lab(40, 60, "3′", 28, ACC, "right"), lab(40, 540, "5′", 28, ACC, "right"), lab(940, 270, "5′", 28, ACC, "left"), lab(940, 330, "3′", 28, ACC, "left"),
        lab(740, 600, "fork moves →", 28, MUTED)] + parts_extra}
LEAD = [ln(on(*TOP, 0, 34), on(*TOP, .93, 34), color="#e0762a", w=8, show=4, dur=2.5), arrow(on(*TOP, .8, 34), on(*TOP, .93, 34), "#e0762a", w=8, show=4),
        circ(*on(*TOP, .82, 50), 30, "#1a7f4b", "pol", tc="#ffffff", size=22, show=4), lab(730, 190, "leading strand: continuous", 28, "#e0762a", show=4), ln((560, 205), (450, 225), w=3, color="#e0762a", show=4)]
FR = [(.05, .3), (.35, .6), (.65, .9)]
LAG = []
for i, (a, b) in enumerate(FR):
    LAG += [ln(on(*BOT, b, -34), on(*BOT, a, -34), color="#e0762a", w=8, show=5, dur=.6 + .5 * i),
            wire(on(*BOT, b, -34), on(*BOT, b - .05, -34), color=BAD, w=10, show=3 if i == 2 else 5)]
LAG += [lab(730, 410, "lagging strand: in pieces", 28, "#e0762a", show=5), lab(730, 445, "(Okazaki fragments)", 24, "#e0762a", show=5), circ(*on(*BOT, .1, -64), 26, "#1a7f4b", "pol", tc="#ffffff", size=20, show=5)]
ENZ = [circ(520, 300, 40, "#6b3fc4", "helicase", tc="#ffffff", size=16, show=0), circ(760, 300, 34, "#ffffff", "topo", stroke="#6b3fc4", size=20, show=0),
       *[circ(*on(*TOP, k, -14), 9, "#f2b705", stroke=False, show=1) for k in (.55, .7)], *[circ(*on(*BOT, k, 14), 9, "#f2b705", stroke=False, show=1) for k in (.6, .75)],
       lab(*on(*TOP, .62, -45), "SSB", 24, "#b88a00", show=1), circ(*on(*BOT, .7, -64), 26, "#b3402e", "prim", tc="#ffffff", size=18, show=2), lab(730, 520, "red = RNA primer", 26, BAD, show=3)]
FORK23 = fork(ENZ + LEAD + LAG + [lab(230, 590, "ligase seals the gaps", 28, GOOD, show=6), circ(*on(*BOT, .32, -34), 18, GOOD, stroke=False, show=6), circ(*on(*BOT, .62, -34), 18, GOOD, stroke=False, show=6)])
def helix(x, y, old_top):
    return [wire((x, y), (x + 300, y), w=10, color=DARKS if old_top else "#e0762a"), wire((x, y + 50), (x + 300, y + 50), w=10, color="#e0762a" if old_top else DARKS),
            *[wire((xx, y), (xx, y + 50), w=3, color="#b9b3c8") for xx in range(x + 20, x + 300, 30)]]
SEMI23 = {"w": 900, "h": 420, "parts": [*helix(40, 80, True), *helix(520, 80, False), lab(190, 200, "one old + one new", 28, INK), lab(670, 200, "one old + one new", 28, INK),
    lab(450, 300, "dark = old strand   orange = new strand", 28, MUTED), lab(450, 370, "semiconservative", 40, GOOD)]}
TRY23 = fork([*[p | {"show": 1} for p in LAG[:-2]], lab(730, 520, "a new primer for every piece", 28, BAD, show=2)] + [wire(on(*BOT, b, -34), on(*BOT, b - .05, -34), color=BAD, w=14, show=2) for a, b in FR])
video(id="hdx-23", slug="replication-fork", level="R", title="Inside the Replication Fork: Who Does What When DNA Copies",
  topic="DNA replication at the fork: helicase, topoisomerase, single-strand binding proteins, primase, DNA polymerase, leading and lagging strands, ligase and proofreading",
  tags=["DNA replication", "replication fork", "Okazaki fragments", "DNA polymerase", "helicase", "leading strand", "lagging strand", "semiconservative"],
  lines=[("hook", "Before a cell divides, it copies all of its DNA. Billions of letters, with almost no mistakes. Let's zoom into the replication fork."),
         ("strat1", "Here is our strategy. Meet the crew one at a time, in the order they work. Then follow the two new strands."),
         ("k1", "Key concept one. DNA's two strands run in opposite directions. We label the ends five prime and three prime."),
         ("k2", "Key concept two. DNA polymerase can only add new letters to a three prime end. So new DNA always grows five prime to three prime."),
         ("k3", "Key concept three. Polymerase can't start from nothing. It needs a short primer to build on."),
         ("s1", "Step one. Helicase unzips the double helix, making a fork. Ahead of it, an enzyme called topo-isomerase relieves the twisting."),
         ("s2", "Single strand binding proteins hold the open strands apart, so they don't snap back together."),
         ("s3", "Step two. Primase lays down a short RNA primer."),
         ("s3b", "Now DNA polymerase has a three prime end, and it can start adding letters."),
         ("s4", "Step three. On the leading strand, polymerase follows the fork and builds one long, continuous strand."),
         ("s5", "On the lagging strand, it has to work away from the fork. So it builds short pieces called Okazaki fragments."),
         ("s6", "Each fragment needs its own primer. Later, the RNA primers are replaced with DNA, and ligase seals the gaps."),
         ("s7", "Polymerase also proofreads. If it adds a wrong letter, it backs up, removes it, and tries again."),
         ("s8", "In the end, each new double helix has one old strand and one new strand. This is called semiconservative replication."),
         ("m1", "A common mistake: mixing up reading and building. Polymerase reads the template three prime to five prime, but builds five prime to three prime."),
         ("m2", "Another one: mixing up helicase and ligase. Helicase opens the helix. Ligase seals the gaps at the end."),
         ("try", "Your turn. Which strand needs many primers, the leading strand or the lagging strand? And why?"),
         ("pause", PAUSE),
         ("ans1", "The lagging strand. It's built in short pieces, away from the fork."),
         ("ans2", "Every Okazaki fragment starts with its own primer, so the lagging strand needs many."),
         ("recap", "To recap: helicase opens, primase primes, polymerase builds five prime to three prime, and ligase seals. Leading is smooth, lagging comes in pieces."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[it("hook", "Copy billions of letters with almost no mistakes: who does what?", "bullet")]),
          dict(from_="strat1", section="STRATEGY", items=[it("strat1", "Meet the crew in order → follow both new strands", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", items=[it("k1", "Antiparallel strands: 5′ → 3′ and 3′ → 5′", "bullet"),
               it("k2", "Polymerase adds only to a 3′ end → builds 5′ → 3′", "bullet"), it("k3", "Polymerase needs a primer to start", "bullet")]),
          dict(from_="s1", section="WORKED SOLUTION", head="The replication fork", diagram=FORK23, items=[it("s1", "Helicase unzips · topoisomerase eases twisting"),
               it("s2", "SSB proteins hold strands apart"), it("s3", "Primase lays an RNA primer"), it("s3b", "Polymerase extends the 3′ end"),
               it("s4", "Leading strand: continuous, toward the fork"), it("s5", "Lagging strand: Okazaki fragments, away from the fork"),
               it("s6", "Primers → DNA · ligase seals", "good")]),
          dict(from_="s7", section="WORKED SOLUTION", head="Proofreading and the result", diagram=SEMI23, items=[it("s7", "Proofreading: back up, remove the wrong letter (3′ → 5′ exonuclease)"),
               it("s8", "Each helix: one old + one new strand", "answer")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Builds 3′→5′? No: reads 3′→5′, builds 5′→3′", "warn"),
               it("m2", "✗ Helicase vs ligase → helicase opens, ligase seals", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=TRY23, items=[it("try", "Which strand needs many primers? Why?", "bullet"),
               it("ans1", "The lagging strand: built in pieces, away from the fork"), it("ans2", "Every Okazaki fragment needs its own primer", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Helicase opens · primase primes · polymerase builds 5′ → 3′ · ligase seals · leading smooth, lagging in pieces", "good")])])

# ---------- hdx-24  pink and roan ----------
RED, WHITE, PINK = "#d9384a", "#ffffff", "#f59ab3"
def flower(x, y, col, s=1, **kw):
    out = [circ(x + 42 * s * c, y + 42 * s * d, 34 * s, col, stroke="#9b6b7a", lw=3, **kw) for c, d in [(0, -1), (.95, -.31), (.59, .81), (-.59, .81), (-.95, -.31)]]
    return out + [circ(x, y, 22 * s, "#f2b705", stroke=False, **kw)]
def cow(x, y, coat, **kw):
    """coat: 'red', 'white', 'roan' (each hair pure red or pure white)."""
    fill = {"red": RED, "white": WHITE, "roan": WHITE}[coat]
    out = [wire((x - 60, y + 40), (x - 60, y + 100), w=10, **kw), wire((x + 60, y + 40), (x + 60, y + 100), w=10, **kw),
           rect(x - 100, y - 50, 200, 100, None, fill, r=40, **kw), circ(x + 120, y - 40, 40, fill, **kw)]
    if coat == "roan":
        rh = random.Random(9)
        for i in range(34):
            cx, cy = rh.uniform(x - 80, x + 80), rh.uniform(y - 36, y + 36)
            out.append(wire((cx - 4, cy + 9), (cx + 4, cy - 9), w=5, color=RED if i % 2 == 0 else "#d8d2cc", **kw))
        for i in range(8):
            a = rh.uniform(0, 6.28); d = rh.uniform(0, 26); cx, cy = x + 120 + d * math.cos(a), y - 40 + d * math.sin(a)
            out.append(wire((cx - 4, cy + 9), (cx + 4, cy - 9), w=5, color=RED if i % 2 == 0 else "#d8d2cc", **kw))
    return out
def hairs(x, y, r, mode, **kw):
    rh = random.Random(24); out = [circ(x, y, r, "#fff7f2", stroke="#9b93b5", lw=4, **kw)]
    for i in range(26):
        a, d = rh.uniform(0, 6.28), rh.uniform(0, r * .75); cx, cy = x + d * math.cos(a), y + d * math.sin(a)
        col = (RED if i % 2 else "#f3f0ee") if mode == "roan" else "#e7a0aa"
        out.append(wire((cx - 10, cy + 22), (cx + 10, cy - 22), w=7, color=col, **kw))
    return out
FL24 = {"w": 900, "h": 640, "parts": [*flower(150, 110, RED), lab(150, 210, "RR red", 30, INK), *flower(450, 110, PINK, show=0), lab(450, 210, "RW pink", 30, INK, show=0),
    *flower(750, 110, WHITE), lab(750, 210, "WW white", 30, INK),
    *punnett(250, 270, 110, ["R", "W"], ["R", "W"], cells=[["RR", "RW"], ["RW", "WW"]], fills=[[RED, PINK], [PINK, WHITE]], tcs=[["#ffffff", INK], [INK, INK]], size=36, pre="f", show=1),
    lab(450, 620, "1 red : 2 pink : 1 white", 40, GOOD, show=2)]}
COW24 = {"w": 900, "h": 640, "parts": [*cow(200, 120, "red"), lab(200, 250, "red", 28, INK), *cow(640, 120, "white"), lab(640, 250, "white", 28, INK),
    *cow(300, 420, "roan", show=0), lab(300, 560, "roan (one of each)", 28, INK, show=0), *hairs(690, 420, 150, "roan", show=0), lab(690, 600, "up close: red + white hairs", 26, ACC, show=0)]}
TRY24 = {"w": 900, "h": 560, "parts": [*flower(260, 230, PINK, s=1.3, hide=1), lab(450, 240, "×", 70, INK, hide=1), *flower(640, 230, WHITE, s=1.3, hide=1),
    lab(260, 370, "pink (RW)", 34, ACC, hide=1), lab(640, 370, "white (WW)", 34, ACC, hide=1), lab(450, 470, "offspring: what fraction pink?", 34, INK, hide=1),*punnett(250, 60, 120, ["R", "W"], ["W", "W"], cells=[["RW", "WW"], ["RW", "WW"]], fills=[[PINK, WHITE], [PINK, WHITE]], tcs=[[INK, INK], [INK, INK]], size=36, pre="t", show=1),
    lab(450, 530, "½ pink · ½ white", 44, GOOD, show=2)]}
video(id="hdx-24", slug="pink-and-roan", level="S", title="Pink Flowers and Roan Cows: Incomplete Dominance vs Codominance",
  topic="incomplete dominance (pink snapdragons) versus codominance (roan cattle), and the one, two, one ratio",
  tags=["incomplete dominance", "codominance", "snapdragon", "roan cattle", "1:2:1 ratio", "non-Mendelian inheritance"],
  lines=[("hook", "Red snapdragons crossed with white ones give pink flowers. But red cattle crossed with white ones give red and white hairs. Why the difference?"),
         ("strat1", "Here is our strategy. Look closely at the heterozygote. Is it a blend, or does it show both traits?"),
         ("k1", "Now, key concept one. In incomplete dominance, the heterozygote is in between. Neither allele fully wins, so red and white make pink."),
         ("k2", "Key concept two. In codominance, the heterozygote shows both traits fully, side by side. Nothing blends."),
         ("k3", "Now, key concept three. With either pattern, a heterozygote cross gives a one to two to one ratio of phenotypes, not three to one."),
         ("s1", "Step one. Snapdragons. Two red alleles make red. Two white alleles make white. One of each makes pink."),
         ("s2", "Cross pink with pink. The Punnett square gives one red, two pink, and one white."),
         ("s3", "So the ratio is one red, to two pink, to one white. Every genotype has its own color."),
         ("s4", "Step two. Roan cattle. One of each allele gives a roan coat. Look closely. Each hair is either fully red or fully white."),
         ("s5", "Both colors show up completely. That's codominance, not blending."),
         ("s6", "Blood type A B works the same way. Both the A and the B markers appear on the red blood cells."),
         ("m1", "A common mistake: calling roan incomplete dominance because it looks pinkish from far away. Up close, each hair is pure red or white."),
         ("m2", "Another one: expecting three to one. When the heterozygote looks different, you see one, two, one."),
         ("try", "Your turn. Cross a pink snapdragon with a white one. What fraction of the offspring are pink?"),
         ("pause", PAUSE),
         ("ans1", "Pink has one red allele and one white. White has two white alleles. So half the offspring get the red allele."),
         ("ans2", "That's one half pink, and one half white."),
         ("recap", "To recap: incomplete dominance blends into an in between color. Codominance shows both fully. Both give one, two, one."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[it("hook", "Red × white snapdragon → pink · red × white cattle → red AND white hairs", "bullet")]),
          dict(from_="strat1", section="STRATEGY", items=[it("strat1", "Look closely at the heterozygote: blend, or both?", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", items=[it("k1", "Incomplete dominance: heterozygote in between (pink)", "bullet"),
               it("k2", "Codominance: both traits fully, side by side", "bullet"), it("k3", "Either way: heterozygote cross → 1 : 2 : 1", "good")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Snapdragons: incomplete dominance", diagram=FL24, items=[it("s1", "RR red · RW pink · WW white"),
               it("s2", "Pink × pink → Punnett square"), it("s3", "1 red : 2 pink : 1 white", "answer")]),
          dict(from_="s4", section="WORKED SOLUTION", head="Roan cattle: codominance", diagram=COW24, items=[it("s4", "One of each allele → roan coat"),
               it("s5", "Every hair pure red or pure white → codominance", "good"), it("s6", "Like blood type AB: both A and B markers", "note")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Roan = blend? → zoom in: pure red + pure white hairs", "warn"),
               it("m2", "✗ Expecting 3 : 1 → heterozygote looks different → 1 : 2 : 1", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=TRY24, items=[it("try", "Pink (RW) × white (WW): fraction pink?", "bullet"),
               it("ans1", "Half the offspring get R from the pink parent"), it("ans2", "½ pink · ½ white", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "In between = incomplete dominance · both = codominance · both give 1 : 2 : 1", "good")])])

# ---------- hdx-25  how many genes ----------
from math import comb
def hist(x, y, w, h, n, show=None, label=True, col="rgba(107,63,196,.75)", dur=1.2):
    k = 2 * n + 1; vals = [comb(2 * n, i) for i in range(k)]; m = max(vals); bw = w / k; out = []
    for i, v in enumerate(vals):
        out.append(area(x + i * bw + 4, y, h, (0, (bw - 8) / h), (1, 1 - v / m), col, show=show, dir="y", dur=dur + .1 * i))
        if label: out.append(lab(x + i * bw + bw / 2, y + h + 26, str(i), 24, MUTED, show=show))
    return out
check([comb(6, i) for i in range(7)], [1, 6, 15, 20, 15, 6, 1]); check(F(1, 4) ** 3, F(1, 64)); check(F(1, 4) ** 4, F(1, 256)); check(2 * 4 + 1, 9)
rd = random.Random(8)
DRAWS = ["".join(rd.choice("Aa") for _ in range(6)) for _ in range(4)]
H25a = {"w": 960, "h": 640, "parts": [lab(160, 30, "1 gene", 32, ACC), *hist(40, 60, 240, 200, 1), lab(160, 320, "3 classes", 28, GOOD),
    lab(520, 30, "2 genes", 32, ACC, show=1), *hist(360, 60, 320, 200, 2, show=1), lab(520, 320, "5 classes · extremes 1/16", 28, GOOD, show=1),
    lab(480, 400, "each capital allele adds one block of height", 30, MUTED)]}
H25b = {"w": 960, "h": 660, "parts": [*[p for i, d in enumerate(DRAWS) for p in (bd(260, 50 + i * 62, d, br=22, sp=50, show=0, dur=.5 + .3 * i),
                                                                       lab(460, 50 + i * 62, f"{d.count('A')} capitals", 28, ACC, "left", show=0))],
    *hist(80, 300, 800, 260, 3, show=1, dur=1.8), lab(480, 640, "number of capital alleles (0 to 6): 7 classes", 28, GOOD, show=1),
    lab(130, 290, "1/64", 26, BAD, show=2), lab(830, 290, "1/64", 26, BAD, show=2)]}
TRY25 = {"w": 900, "h": 560, "parts": [lab(450, 180, "shortest plants:", 40, ACC, hide=1), lab(450, 270, "1 in 256", 80, INK, hide=1), lab(450, 380, "(¼) to the n = 1/256 → n = ?", 36, MUTED, hide=1),*hist(60, 60, 780, 320, 4, show=1, dur=1.5), lab(450, 470, "4 genes → 9 classes · extremes 1/256", 36, GOOD, show=2)]}
video(id="hdx-25", slug="how-many-genes", level="S", title="How Many Genes? Count the Classes in an Additive Trait",
  topic="additive polygenic traits: two n plus one classes, extremes at one fourth to the n, and working back to the number of genes",
  tags=["polygenic inheritance", "additive alleles", "quantitative traits", "number of genes", "histogram", "F2 classes"],
  lines=[("hook", "Cross a very tall plant with a very short one. Their grandkids come in seven different heights. How many genes control height?"),
         ("strat1", "Here is our strategy. Count the height classes, or find how rare the extremes are. Then work backward to the number of genes."),
         ("k1", "Key concept one. In an additive trait, each capital allele adds the same amount, like stacking blocks. There's no dominance."),
         ("k2", "Key concept two. With n genes, a plant can have zero up to two n capital alleles. That's two n plus one classes."),
         ("k3", "Key concept three. An extreme plant must be homozygous for every gene. Each gene gives one fourth, so multiply."),
         ("s1", "Step one. Start with one gene. Big A little a times big A little a gives zero, one, or two capitals. Three classes."),
         ("s2", "Step two. Add a second gene. Now zero to four capitals. Five classes, with the extremes at one sixteenth."),
         ("s3", "Now, step three. Three genes. Each grandkid draws six alleles, like flipping six coins. Count the capitals."),
         ("s4", "Watch the histogram build up. Seven classes, from zero capitals to six. The middle is the most common."),
         ("s5", "The extremes are one fourth, times one fourth, times one fourth. One sixty fourth each."),
         ("s6", "So seven classes means two n plus one equals seven, which gives three genes."),
         ("m1", "A common mistake: thinking the number of classes equals the number of genes. Seven classes means three genes, not seven."),
         ("m2", "Another one: using one half for each gene's extreme. To be little a little a, both alleles must be little a. That's one fourth."),
         ("try", "Your turn. In a cross like this, the shortest plants are one in two hundred fifty six. How many genes, and how many classes?"),
         ("pause", PAUSE),
         ("ans1", "One fourth to what power is one over two hundred fifty six? Four times. So four genes."),
         ("ans2", "And two times four, plus one, is nine classes."),
         ("recap", "To recap: classes equal two n plus one, and each extreme is one fourth to the n. Use either clue to find n."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[it("hook", "Tall × short → F₂ in 7 height classes: how many genes?", "bullet")]),
          dict(from_="strat1", section="STRATEGY", items=[it("strat1", "Count classes, or how rare the extremes are → work back to n", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", items=[it("k1", "Additive: each capital adds one block · no dominance", "bullet"),
               it("k2", "n genes → 0 to 2n capitals → 2n + 1 classes", "bullet"), it("k3", "Each extreme: (¼)ⁿ", "bullet")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Build it up", diagram=H25a, items=[it("s1", "1 gene: 0, 1, 2 capitals → 3 classes"), it("s2", "2 genes: 5 classes · extremes 1/16")]),
          dict(from_="s3", section="WORKED SOLUTION", head="Three genes", diagram=H25b, items=[it("s3", "6 allele draws per grandkid → count capitals"),
               it("s4", "7 classes · middle most common"), it("s5", "Extremes: (¼)³ = 1/64"), it("s6", "2n + 1 = 7 → n = 3 genes", "answer")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Classes = genes → 7 classes is 3 genes", "warn"),
               it("m2", "✗ ½ per gene → homozygous recessive is ¼ per gene", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, diagram=TRY25, items=[it("try", "Shortest = 1/256: how many genes? how many classes?", "bullet"),
               it("ans1", "(¼)⁴ = 1/256 → 4 genes"), it("ans2", "2 × 4 + 1 = 9 classes", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Classes = 2n + 1 · extremes = (¼)ⁿ · either finds n", "good")])])

# ---------- hdx-26  allele frequencies change ----------
DR = wf(2); check([r.count("A") for r in DR], [5, 7, 5, 4, 7, 4, 2, 0])
BIG = wf(5, N=24, start=12, gens=5)
def rows(x, y, R, br=16, sp=34, dy=46, show=None, label=True, step=.35):
    out = []
    for i, r in enumerate(R):
        out.append(bd(x, y + i * dy, r, br=br, sp=sp, show=show, dur=.4 + step * i))
        if label: out.append(lab(x + len(r) * sp / 2 + 30, y + i * dy, f"{r.count('a')}/{len(r)}", 24, ORNG, "left", show=show))
    return out
def wf_big(seed, N=400, gens=7):
    r = random.Random(seed); q = .5; out = [q]
    for _ in range(gens): q = sum(r.random() < q for _ in range(N)) / N; out.append(q)
    return out
BIGQ = wf_big(0)
def fbar(x, y, w, q, **kw):
    return [rect(x, y - 16, w * (1 - q), 32, None, PURP, stroke=False, r=6, **kw), rect(x + w * (1 - q), y - 16, w * q, 32, None, ORNG, stroke=False, r=6, **kw),
            lab(x + w + 20, y, f"{round(q * 100)}%", 24, ORNG, "left", **kw)]
DRIFT26 = {"w": 900, "h": 720, "parts": [lab(220, 20, "tiny jar: 10 beads", 30, ACC), *rows(200, 80, DR, br=15, sp=34, dy=78, show=0, step=.6),
    lab(660, 20, "big jar: 400 beads", 30, ACC, show=1), *[p for i, q in enumerate(BIGQ) for p in fbar(520, 80 + i * 78, 240, q, show=1)],
    lab(450, 700, "tiny jar: orange fixed by luck · big jar: barely moves", 28, BAD, show=1)]}
check(DR[-1], "a" * 10)
rb = random.Random(26)
POP = "".join(sorted("A" * 10 + "a" * 10, key=lambda c: rb.random()))
SURV = [1, 6, 9, 15]; SV = "".join(POP[i] for i in SURV)
NEWB = "".join(sorted((rb.choice(SV) for _ in range(20)), key=lambda c: c == "a"))
FOUND = "Aaaa"; ISL = "A" * 5 + "a" * 15
BOT26 = {"w": 1000, "h": 780, "parts": [lab(40, 30, "bottleneck", 34, ACC, "left", show=0), bd(500, 90, POP, br=16, sp=40, show=0),
    *[xo(500 + (i - 9.5) * 40, 90, 34, show=0, dur=1.5) for i in range(20) if i not in SURV], lab(500, 140, f"survivors: {SV.count('a')} of 4 orange", 26, BAD, show=0),
    bd(500, 190, NEWB, br=16, sp=40, show=0, dur=1.6),
    lab(40, 290, "founder effect", 34, ACC, "left", show=1), bd(500, 350, "AAAAAAAAAAAAaaaaaaaa", br=16, sp=40, show=1), lab(150, 410, "4 leave:", 26, ACC, "left", show=1), bd(380, 410, FOUND, br=16, sp=40, show=1), arrow((470, 410), (540, 440), MUTED, show=1),
    bd(500, 470, ISL, br=16, sp=40, show=1, dur=1.4), lab(500, 515, "island jar: 1 in 4 purple, like the founders", 26, MUTED, show=1),
    lab(40, 580, "migration", 34, ACC, "left", show=2), bd(330, 640, "AAAAAAAAaa", br=14, sp=32, show=2), bd(760, 640, "Aaaaaaaaaa", br=14, sp=32, show=2),
    arrow((620, 595), (480, 595), MUTED, "gene flow", show=2), arrow((480, 625), (620, 625), MUTED, show=2),
    bd(330, 720, "AAAAAAAaaa", br=14, sp=32, show=2, dur=2), bd(760, 720, "AAaaaaaaaa", br=14, sp=32, show=2, dur=2), lab(545, 760, "after: more alike", 26, GOOD, show=2)]}
fit = [F(1), F(1), F(1, 2)]; N0 = [25, 50, 25]; N1 = [n * f for n, f in zip(N0, fit)]
check(N1, [25, 50, F(25, 2)]); qn = (N1[1] / 2 + N1[2]) / sum(N1); check(qn, F(3, 7)); check(F(75, 2) / F(175, 2), F(3, 7))
def gbar(x, y, vals, show=None, hl=None):
    out = []
    for i, (g, v) in enumerate(zip(["AA", "Aa", "aa"], vals)):
        out += [area(x + i * 200, y, 260, (0, 140 / 260), (1, 1 - float(v) / 50), "rgba(107,63,196,.6)" if g != "aa" else "rgba(224,118,42,.75)", show=show, dir="y", dur=1),
                lab(x + i * 200 + 70, y + 290, g, 30, INK, show=show), lab(x + i * 200 + 70, y + 260 - float(v) / 50 * 260 - 24, f"{float(v):g}", 30, ACC, show=show)]
    return out
SEL26 = {"w": 900, "h": 680, "parts": [lab(450, 10, "offspring: 4 · 4 · 2 → fitness 1 · 1 · ½", 30, ACC, show=0), *gbar(120, 100, N0, show=1, hl=None),
    area(520, 100, 260, (0, 140 / 260), (1, 1 - 12.5 / 50), "rgba(224,118,42,1)", show=2, dir="y", dur=1.2), lab(590, 260, "→ 12.5", 30, BAD, show=2),
    rect(90, 470, 720, 80, "q = (25 + 12.5) / 87.5", "#ffffff", 40, INK, show=3), rect(90, 570, 720, 80, "q = 3/7 ≈ 0.43 (was ½)", "#e1f3e8", 40, GOOD, show=4)]}
video(id="hdx-26", slug="allele-frequencies-change", level="R", title="Why Allele Frequencies Change: Drift, Bottlenecks, Founders, Gene Flow, Selection",
  topic="genetic drift, bottlenecks, the founder effect, migration and natural selection, with a worked fitness calculation",
  tags=["genetic drift", "bottleneck effect", "founder effect", "gene flow", "natural selection", "allele frequency", "relative fitness", "Hardy-Weinberg"],
  lines=[("hook", "In a big, calm population, allele frequencies stay the same for generations. So what makes them change? Let's shake some bead jars."),
         ("strat1", "Here is our strategy. Treat a population like a jar of beads. Draw beads to fill each new generation's jar. Then change one rule."),
         ("k1", "Key concept one. Say orange beads are little a. Then q is the fraction of orange beads. Half orange means q is one half."),
         ("k2", "Now, key concept two. Frequencies stay put if the population is huge, mates at random, and has no selection, mutation or migration."),
         ("k3", "Key concept three. Break any one of those rules, and the frequencies can change. That's evolution."),
         ("s1", "Step one. Genetic drift. In a tiny jar of ten beads, random draws wander. Here, orange takes over after a few generations."),
         ("s2", "In a bigger jar, the same luck moves the frequency much less. Drift is strongest in small populations."),
         ("s3", "Step two. A bottleneck. The population crashes, and only a few survive, by chance. The survivors may not match the old jar."),
         ("s4", "Step three. The founder effect. A few individuals leave and start a new colony. The new jar starts with only their alleles."),
         ("s5", "Step four. Migration, or gene flow. Beads move in from another jar, and the two jars become more alike."),
         ("s6", "Step five. Selection. Some genotypes leave more offspring than others."),
         ("s6b", "Say big A big A and big A little a have four offspring each, but little a little a has only two."),
         ("s7", "So their relative fitness is one, one, and one half. Start with twenty five, fifty, and twenty five individuals."),
         ("s8", "After selection, the little a little a group shrinks to twelve and a half. The others stay the same."),
         ("s9", "The new q is half the carriers, plus all of little a little a, divided by everyone left."),
         ("s10", "That's thirty seven and a half, over eighty seven and a half. Three sevenths. It started at one half."),
         ("m1", "A common mistake: thinking drift has a direction. Drift is random luck. Selection is what favors certain alleles."),
         ("m2", "Another one: counting individuals instead of alleles. Each carrier holds just one little a."),
         ("try", "Your turn. Name the mechanism. First, a few people settle an empty island. Second, a disease wipes out most of a herd."),
         ("try2", "Third, pollen blows in from a field in the next valley."),
         ("pause", PAUSE),
         ("ans1", "The people who settle the island show the founder effect. The disease is a bottleneck."),
         ("ans2", "And the pollen from the next valley is migration, also called gene flow."),
         ("recap", "To recap: drift is luck, strongest when small. Bottlenecks and founders are small samples. Migration mixes, and selection favors the fittest."),
         ("cta", CTA)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[it("hook", "What makes allele frequencies change?", "bullet")]),
          dict(from_="strat1", section="STRATEGY", items=[it("strat1", "Population = bead jar · draw the next generation · change one rule at a time", "good")]),
          dict(from_="k1", section="KEY CONCEPTS", items=[it("k1", "q = fraction of orange (a) beads", "bullet"),
               it("k2", "Stable if: huge · random mating · no selection, mutation, migration", "bullet"), it("k3", "Break a rule → frequencies change = evolution", "good")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Drift", diagram=DRIFT26, items=[it("s1", "Tiny jar: random draws wander → orange fixed"),
               it("s2", "Bigger jar: wanders less · drift strongest when small", "good")]),
          dict(from_="s3", section="WORKED SOLUTION", head="Small samples and gene flow", diagram=BOT26, items=[it("s3", "Bottleneck: crash → random survivors"),
               it("s4", "Founder effect: a few start a new colony"), it("s5", "Migration: jars become more alike", "good")]),
          dict(from_="s6", section="WORKED SOLUTION", head="Selection", diagram=SEL26, items=[it("s6", "Some genotypes leave more offspring"), it("s6b", "AA 4 · Aa 4 · aa 2"),
               it("s7", "Fitness 1 · 1 · ½ · start 25 · 50 · 25"), it("s8", "After: 25 · 50 · 12.5"), it("s9", "q = (½ × 50 + 12.5) / 87.5"), it("s10", "q = 37.5 / 87.5 = 3/7", "answer")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[it("m1", "✗ Drift has a direction → it's random luck", "warn"), it("m2", "✗ Counting people, not alleles → a carrier has ONE a", "warn")]),
          dict(from_="try", section="YOUR TURN", pause=True, items=[it("try", "① A few people settle an empty island", "bullet"), it("try", "② A disease wipes out most of a herd", "bullet", frac=.6),
               it("try2", "③ Pollen blows in from the next valley", "bullet"), it("ans1", "① founder effect · ② bottleneck", "good"), it("ans2", "③ migration (gene flow)", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Drift = luck (small) · bottleneck & founder = small samples · migration mixes · selection favors the fittest", "good")])])

# ---------- Shorts hds-06..11 ----------
X06 = {"w": 900, "h": 700, "parts": [chrom(450, 200, 220, BL, True, w=34), circ(450, 200, 16, "#f2b705", stroke=False, show=1), lab(560, 200, "1 centromere", 34, ACC, "left", show=1),
    lab(450, 360, "1 chromosome", 44, GOOD, show=1), lab(300, 200, "2 chromatids", 34, ACC, "right", show=2),
    *[chrom(240 + i * 140, 520, 110, [BL, PK][i % 2], True, w=20, show=3) for i in range(4)], lab(450, 650, "4 chromosomes · 8 chromatids", 40, GOOD, show=3)]}
video(id="hds-06", slug="chromatid-counting-trick", level="R", short=True, pair="hdx-21", title="The Chromatid Counting Trick",
  topic="counting chromosomes and chromatids",
  tags=["chromosomes", "chromatids", "centromere", "cell division", "meiosis"],
  lines=[("hook", "Is an X shaped chromosome one chromosome, or two? This trick makes counting easy."),
         ("s1", "Count chromosomes by counting centromeres, the pinch points. An X shape has one centromere. So it's one chromosome."),
         ("s2", "Count chromatids by counting strands. An X is made of two sister chromatids."),
         ("s3", "So four X shapes means four chromosomes, and eight chromatids."),
         ("pause", "Pause now! A human cell after S phase has forty six X shapes. How many chromatids?"),
         ("ans", "Ninety two! Forty six chromosomes, each with two chromatids."),
         ("s4", "When the sisters split apart, each one becomes its own chromosome, with one chromatid."),
         ("recap", "Centromeres count chromosomes. Strands count chromatids."),
         ("cta", CTA_S)],
  scenes=[dict(from_="hook", section="COUNTING TRICK", diagram=X06, pause=True, items=[it("hook", "One chromosome or two?", "bullet"), it("s1", "Centromeres → chromosomes"),
               it("s2", "Strands → chromatids"), it("s3", "4 X's → 4 · 8"), it("pause", "46 X's after S → chromatids?", "bullet"), it("ans", "46 X's → 92 chromatids", "answer")]),
          dict(from_="s4", section="AFTER THE SPLIT", items=[it("s4", "Sisters split → each is its own chromosome (1 chromatid)", "good")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Centromeres count chromosomes · strands count chromatids", "good")])])

def karyo_s(extra, sex, show=None, hi_n=None): return karyo(extra=extra, sex=sex, show=show, hi_n=hi_n, x0=80)
K07 = {"w": 1000, "h": 650, "parts": [*karyo_s(21, "XY", hi_n=21)]}
video(id="hds-07", slug="read-47-xy-21", level="R", short=True, pair="hdx-22", title="Read the Code: 47,XY,+21",
  topic="reading karyotype notation",
  tags=["karyotype", "trisomy 21", "Down syndrome", "chromosome notation", "genetics"],
  lines=[("hook", "Forty seven, X Y, plus twenty one. What does this karyotype code mean?"),
         ("s1", "The first number is the total. Forty seven chromosomes, one more than the usual forty six."),
         ("s2", "Next come the sex chromosomes. X Y means male."),
         ("s3", "Last, any extra or missing chromosome. Plus twenty one means a third copy of chromosome twenty one."),
         ("pause", "Pause now! What condition comes from three copies of chromosome twenty one?"),
         ("ans", "Down syndrome, also called trisomy twenty one."),
         ("s4", "More codes. Forty five, X means a single X. Forty seven, X X Y means an extra X."),
         ("recap", "Total, then sex chromosomes, then the extra or missing one."),
         ("cta", CTA_S)],
  scenes=[dict(from_="hook", section="47,XY,+21", diagram=K07, pause=True, items=[it("s1", "47 = total"), it("s2", "XY = male"), it("s3", "+21 = extra 21", hi=["c21"]),
               it("ans", "Trisomy 21 · Down syndrome", "answer")]),
          dict(from_="s4", section="MORE CODES", items=[it("s4", "45,X → one X · 47,XXY → extra X", "good")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Total → sex chromosomes → extra or missing", "good")])])

F08 = fork([*[p | {"show": 3} for p in LEAD[:2]], LEAD[3] | {"show": 3}, *[p | {"show": 5} for p in LAG]])
video(id="hds-08", slug="why-lagging-strand-pieces", level="R", short=True, pair="hdx-23", title="Why Is the Lagging Strand Built in Pieces?",
  topic="leading and lagging strands in DNA replication",
  tags=["DNA replication", "Okazaki fragments", "lagging strand", "leading strand", "DNA polymerase"],
  lines=[("hook", "When DNA copies itself, one new strand is smooth, and the other is built in pieces. Why?"),
         ("s1", "DNA polymerase can only build in one direction, five prime to three prime."),
         ("s2", "The two old strands run in opposite directions. So the two new strands must too."),
         ("s3", "The leading strand grows toward the fork, so it can follow the zipper as it opens."),
         ("pause", "Pause now! The other strand has to grow away from the fork. What does that force it to do?"),
         ("ans", "Build in short pieces, called Okazaki fragments, each starting from a new primer."),
         ("s4", "Then ligase stitches the pieces together into one strand."),
         ("recap", "One direction only. Toward the fork is smooth. Away from the fork comes in pieces."),
         ("cta", CTA_S)],
  scenes=[dict(from_="hook", section="REPLICATION FORK", diagram=F08, pause=True, items=[it("hook", "Smooth strand + strand in pieces", "bullet"), it("s1", "Polymerase builds 5′ → 3′ only"),
               it("s2", "Strands are antiparallel"), it("s3", "Leading: toward the fork, smooth"), it("pause", "Lagging: away from the fork → ?", "bullet"),
               it("ans", "Okazaki fragments, each with a primer", "answer")]),
          dict(from_="s4", section="FINISH", items=[it("s4", "Ligase stitches the pieces together", "good")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Toward the fork: smooth · away: in pieces", "good")])])

P09 = {"w": 900, "h": 700, "parts": [*flower(160, 110, RED), *flower(450, 110, PINK), *flower(740, 110, WHITE), lab(450, 220, "red × white → pink: in between", 32, ACC, show=0),
    *cow(240, 380, "roan", show=1), *hairs(690, 400, 110, "roan", show=1), lab(450, 540, "roan: every hair pure red or pure white", 30, ACC, show=1),
    lab(450, 630, "1 red : 2 pink : 1 white", 44, GOOD, show=3)]}
video(id="hds-09", slug="pink-not-blending", level="S", short=True, pair="hdx-24", title="Pink Flowers vs Roan Cows: Blend or Both?",
  topic="incomplete dominance versus codominance",
  tags=["incomplete dominance", "codominance", "snapdragon", "roan cattle", "genetics"],
  lines=[("hook", "A red flower and a white flower make pink. A red cow and a white cow make roan. Is that the same thing?"),
         ("s1", "Pink is incomplete dominance. One red allele isn't enough for full red, so the flower is in between."),
         ("s2", "Roan is codominance. Zoom in, and every hair is pure red or pure white. Both show fully."),
         ("pause", "Pause now! Cross two pink snapdragons. What ratio of colors do you get?"),
         ("ans", "One red, two pink, one white. One to two to one."),
         ("s3", "Two roan cattle give the same kind of ratio: one red, two roan, one white."),
         ("recap", "In between is incomplete dominance. Both at once is codominance."),
         ("cta", CTA_S)],
  scenes=[dict(from_="hook", section="BLEND OR BOTH?", diagram=P09, pause=True, items=[it("s1", "Pink = incomplete dominance"), it("s2", "Roan = codominance"),
               it("pause", "Pink × pink → ?", "bullet"), it("ans", "1 : 2 : 1", "answer")]),
          dict(from_="s3", section="ROAN TOO", items=[it("s3", "Roan × roan → 1 red : 2 roan : 1 white", "good")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "In between = incomplete · both at once = codominance", "good")])])

H10 = {"w": 900, "h": 700, "parts": [*hist(60, 80, 780, 380, 3, show=0, dur=1.8), lab(450, 560, "7 classes", 44, ACC, show=0), lab(450, 640, "2n + 1 = 7 → n = 3", 44, GOOD, show=3)]}
video(id="hds-10", slug="seven-classes-three-genes", level="S", short=True, pair="hdx-25", title="Seven Heights, How Many Genes?",
  topic="counting genes from the number of classes in an additive trait",
  tags=["polygenic inheritance", "additive alleles", "quantitative traits", "genetics"],
  lines=[("hook", "The grandkids of a tall plant and a short plant come in seven heights. How many genes control height?"),
         ("s1", "Each capital allele adds one block of height. With n genes, a plant can have zero up to two n capitals."),
         ("s2", "That's two n plus one height classes."),
         ("pause", "Pause now! Two n plus one equals seven. What is n?"),
         ("ans", "Three genes!"),
         ("s3", "Check with the extremes. One fourth, three times over, is one sixty fourth."),
         ("recap", "Count the classes, subtract one, and divide by two."),
         ("cta", CTA_S)],
  scenes=[dict(from_="hook", section="HOW MANY GENES?", diagram=H10, pause=True, items=[it("s1", "n genes → 0 to 2n capitals"), it("s2", "2n + 1 classes"),
               it("pause", "2n + 1 = 7 → n = ?", "bullet"), it("ans", "n = 3", "answer")]),
          dict(from_="s3", section="CHECK", items=[it("s3", "Extremes: (¼)³ = 1/64", "good")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "(classes − 1) ÷ 2 = number of genes", "good")])])

DR11 = wf(72); n11 = [r.count("A") for r in DR11]; check(n11, [5, 4, 6, 8, 9, 9, 10])
J11 = {"w": 900, "h": 700, "parts": [*rows(400, 60, DR11[:4], br=20, sp=46, dy=90, show=1, step=1.2), *rows(400, 420, DR11[4:], br=20, sp=46, dy=90, show=2, step=.8),
    lab(450, 690, "purple fixed · orange lost", 34, BAD, show=2)]}
for p in J11["parts"]:
    if p.get("k") == "label" and "/" in p["s"]: p["s"] = f"{10 - int(p['s'].split('/')[0])}/10"; p["color"] = PURP
video(id="hds-11", slug="tiny-island-drift", level="R", short=True, pair="hdx-26", title="Tiny Island Drift: Ten Beads, Pure Luck",
  topic="genetic drift in a tiny population",
  tags=["genetic drift", "small population", "fixation", "allele frequency", "evolution"],
  lines=[("hook", "Ten beads on a tiny island. Half purple, half orange. No selection at all. Watch what happens."),
         ("s1", "Each generation, we draw ten new beads at random from the old ones."),
         ("s2", f"Just by luck, the numbers wander. {WORDS[n11[1]].capitalize()} purple. Then {WORDS[n11[2]]}. Then {WORDS[n11[3]]}."),
         ("s3", "A few generations later, orange is gone forever. Purple is fixed."),
         ("pause", "Pause now! Would this happen as fast with ten thousand beads?"),
         ("ans", "No! In a big population, luck averages out. Drift is strongest in small populations."),
         ("recap", "Tiny populations drift fast. That's genetic drift."),
         ("cta", CTA_S)],
  scenes=[dict(from_="hook", section="BEAD JAR", diagram=J11, pause=True, items=[it("hook", "10 beads · 5 purple, 5 orange", "bullet"), it("s1", "Draw 10 at random each generation"),
               it("s3", "Orange lost · purple fixed", "warn"), it("pause", "10,000 beads: as fast?", "bullet"), it("ans", "No: drift is strongest when small", "answer")]),
          dict(from_="recap", section="RECAP", items=[it("recap", "Tiny populations drift fast = genetic drift", "good")])])

# ---------- write ----------
HEAD_P = HEAD.replace("aspect-ratio: 16 / 9", "aspect-ratio: 9 / 16").replace('width="1920" height="1080"', 'width="1080" height="1920"') \
    .replace("canvas {{ width: 100vw; max-height: 100vh;", "canvas {{ height: 100vh; max-width: 100vw;").replace("body.render canvas {{ width: 1920px; max-height: none; }}", "body.render canvas {{ width: 1080px; height: auto; max-width: none; }}")
assert "1080px" in HEAD_P and "9 / 16" in HEAD_P
GL = ("🧬 Practice in Gene Lab, a free interactive heredity tutorial (runs in your browser, no sign-up):\nhttps://pinkdragon09.github.io/kids_learning_games/science-olympiad/heredity/\n\n"
      "💻 Gene Lab on GitHub:\nhttps://github.com/pinkdragon09/kids_learning_games/tree/main/science-olympiad/heredity\n\n")
def lint(V):
    for i, s in V["lines"]:
        n = len(s.split()); assert n <= 25, (V["id"], i, n, s)
        assert not re.search(r"[0-9%=×÷/<>+]", s), (V["id"], i, s)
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
            for p in s["diagram"]["parts"]:
                for key in ("show", "hide"):
                    if p.get(key) is not None: assert p[key] < len(s["items"]), (V["id"], s["from"], key, p[key])
        scenes.append(s)
    n = int(V["id"][4:])
    tag = f"HEREDITY  ·  PROBLEM {n}  ·  STEP BY STEP"
    cta = {"top": "Practice more Heredity", "big": "GENE LAB", "sub": "Free interactive heredity tutorial · no sign-up"}
    les = {"title": V["title"], "tag": "GENE LAB  ·  HEREDITY" if short else tag, "cta": cta, "scenes": scenes} | ({"portrait": True} if short else {})
    (d / "lesson.js").write_text("window.LESSON = " + json.dumps(les, ensure_ascii=False, indent=1, default=float) + ";\n")
    (d / "animation.html").write_text((HEAD_P if short else HEAD).format(title=V["title"]))
    if short:
        title = f"{V['title']} | Science Olympiad Heredity #Shorts"
        desc = (f"Science Olympiad, Division B, Heredity · {V['topic']}.\n\n" + V.get("blurb", "") +
                f"Full step-by-step tutorial on the channel: {next(x['title'] for x in VIDS if x['id'] == V['pair'])}\n\n" + GL +
                "Original practice problem. Not affiliated with or endorsed by Science Olympiad, Inc.\n\n"
                "Narration is an AI voice clone of Helen's own voice.\n\n#Genetics #Heredity #ScienceOlympiad #Shorts")
        tags = V["tags"] + ["Science Olympiad", "Heredity", "Gene Lab", "Shorts"]
    else:
        title = f"{V['title']} | Science Olympiad Div B Heredity"
        desc = (f"Science Olympiad, Division B, Heredity · {V['topic']}.\n\n"
                "CHAPTERS (filled in after rendering)\n\n"
                "The challenge, the overall strategy, the key concepts, an animated worked solution, common mistakes, and a new problem to try yourself.\n\n" + GL +
                "Original practice problem. Not affiliated with or endorsed by Science Olympiad, Inc.\n\n"
                "Narration is an AI voice clone of Helen's own voice.\n\n#Genetics #Heredity #ScienceOlympiad #Biology")
        tags = V["tags"] + ["genetics", "heredity", "Science Olympiad", "Division B", "step by step", "Gene Lab"]
    y = label(d.name, {"title": title, "description": desc, "tags": tags, "categoryId": "27", "containsSyntheticMedia": True})
    assert "SciOly 2027" in y["title"], y["title"]; check_brackets(y)
    (d / "youtube.json").write_text(json.dumps(y, ensure_ascii=False, indent=2) + "\n")
    return d

if __name__ == "__main__":
    want = sys.argv[1:]
    for V in VIDS:
        if want and not any(V["id"].startswith(w) for w in want): continue
        d = write(V); print(d.name, len(V["lines"]), "lines", sum(len(t.split()) for _, t in V["lines"]), "words")
