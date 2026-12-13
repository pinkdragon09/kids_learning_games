"""Generate AMC 8 strategy-first tutorials (videos/amc-NN-slug/) in the format of amc-01-roll-of-tape.

usage: python3 tools/make_amc.py [amc-02 ...] [--force]
Writes script.json, lesson.js, youtube.json and animation.html for each video. A folder whose
out/<folder>.mp4 exists is skipped unless --force is given. The format, narration rules and QA are in
.claude/skills/amc8-tutorial/SKILL.md; each problem's text and answer were read from the saved AoPS
wikitext and the official answer key (math/amc8/, local only) and worked by hand.
"""
import json, re, sys, pathlib
from fractions import Fraction as Fr
from itertools import combinations, permutations
from math import comb

ROOT = pathlib.Path(__file__).resolve().parent.parent
HEAD = (ROOT / "tools" / "amc_anim_head.html").read_text()
CTA_LINE = "Now, want more? Practice free in Algebra Arcade, and find more competition problems on our channel. The link is in the description!"
CTA = {"top": "More problems on the channel", "big": "ALGEBRA ARCADE", "sub": "Free math games in your browser · no sign-up"}
ARCADE = "https://pinkdragon09.github.io/kids_learning_games/math/algebra-arcade/"
VIDS = []

def check(got, want):
    assert got == want, f"check failed: {got!r} != {want!r}"

def video(**v): VIDS.append(v)

# ---------------------------------------------------------------- 02  2010 #19
check((10 ** 2 - 8 ** 2, Fr(16, 2)), (36, 8))            # inner radius 6, half chord 8
check(10 ** 2 - 6 ** 2, 64)                                # ring = 100π − 36π = 64π  (C)
check(12 ** 2, 144)                                        # your turn: chord 24 → 144π
video(id="amc-02", slug="ring-area-from-a-chord", year=2010, num=19, answer="C",
  title="Area Between Two Circles from One Chord", idea="You don't need either radius",
  big="the ring's area is π(R² − r²), and the right triangle under the chord hands you R² − r² directly, so you never need the small radius.",
  tags=["geometry", "circles", "annulus", "Pythagorean theorem", "tangent", "chord"],
  lines=[("hook", "Two circles share a center. A chord of the big circle just touches the small one. What's the area of the ring between them?"),
         ("q1", "This one is from the twenty ten A M C eight. Chord A D touches the inner circle at point B."),
         ("q2", "Now, A C, from the big circle to the center C, is ten. And the chord A D is sixteen long."),
         ("q3", "What is the area between the two circles? The choices run from thirty six pi up to one hundred pi."),
         ("strat1", "Now, before we calculate anything, let's think. What makes this problem hard?"),
         ("strat2", "We're never told the small circle's radius. Finding each radius, then each area, then subtracting, takes several steps."),
         ("strat3", "So let's change the question. We don't need either radius. We only need big radius squared minus small radius squared."),
         ("strat4", "And a right triangle hands us exactly that. The radius to the touching point meets the chord at a right angle."),
         ("strat5", "So the ring's area is pi times the half chord, squared. One right triangle does all the work."),
         ("s1", "Okay, step one. The ring's area is pi times big radius squared, minus pi times small radius squared."),
         ("s2", "Next, step two. C B is a radius of the small circle, and it meets the chord at a right angle."),
         ("s3", "A radius at right angles to a chord cuts it in half, so A B is eight."),
         ("s4", "Then, step three. In right triangle A B C, A C squared equals A B squared plus B C squared."),
         ("s5", "So big radius squared minus small radius squared equals A B squared, which is sixty four."),
         ("s6", "The ring's area is pi times sixty four, or sixty four pi. Answer C."),
         ("chk1", "Now, let's check it by finding the small radius. The triangle has a leg of eight and a long side of ten."),
         ("chk2", "Ten squared minus eight squared is thirty six, so the small radius is six. It's a six, eight, ten triangle."),
         ("chk3", "So the big circle has area one hundred pi, and the small circle has area thirty six pi."),
         ("chk4", "One hundred pi minus thirty six pi is sixty four pi. Same answer!"),
         ("m1", "A common mistake: using sixteen, the whole chord, in the triangle. That gives two hundred fifty six pi, which isn't even a choice."),
         ("m2", "Another trap: stopping at the small circle. Its area, thirty six pi, is answer A, but the question asks for the ring."),
         ("try", "Now, your turn. Two circles share a center. A chord of the big circle is twenty four long and touches the small circle."),
         ("try2", "Now, what is the area between the two circles? You won't need either radius."),
         ("pause", "Pause the video now and try it yourself!"),
         ("ans1", "Okay, half the chord is twelve. The right triangle says big radius squared minus small radius squared is twelve squared."),
         ("ans2", "So, the area between the circles is one hundred forty four pi."),
         ("recap", "Let's recap. When you need a difference of squares, look for a right triangle that hands it to you."),
         ("cta", CTA_LINE)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[
              dict(at="hook", word="area", kind="note", text="Two circles, one center: what's the area between them?"),
              dict(at="q1", word="touches", kind="bullet", text="Chord AD touches the inner circle at B"),
              dict(at="q2", word="ten", kind="bullet", text="AC = 10   (C is the center)"),
              dict(at="q2", word="sixteen", kind="bullet", text="Chord AD = 16"),
              dict(at="q3", word="choices", kind="note", text="(A) 36π  (B) 49π  (C) 64π  (D) 81π  (E) 100π")]),
          dict(from_="strat1", section="STRATEGY", head="Don't find the radii. Find R² − r².", wide=True, items=[
              dict(at="strat2", kind="warn", text="✗ Slow way: find r, then two areas, then subtract"),
              dict(at="strat3", word="squared", n=1, kind="good", text="Ring area = πR² − πr² = π(R² − r²)"),
              dict(at="strat5", word="triangle", kind="good", text="Right triangle: R² − r² = (half chord)²")]),
          dict(from_="s1", section="WORKED SOLUTION", head="One right triangle does it", items=[
              dict(at="s1", word="minus", text="Ring = πR² − πr²"),
              dict(at="s2", word="right", text="CB ⟂ AD at B"),
              dict(at="s3", word="eight", text="So AB = 16 ÷ 2 = 8"),
              dict(at="s4", word="squared", n=1, text="AC² = AB² + BC²"),
              dict(at="s5", word="sixty", kind="good", text="R² − r² = AB² = 64"),
              dict(at="s6", word="Answer", kind="answer", text="(C) 64π")]),
          dict(from_="chk1", section="CHECK ANOTHER WAY", head="Find r after all", items=[
              dict(at="chk1", word="eight", text="Legs 8 and r, long side 10"),
              dict(at="chk2", word="six", n=1, text="r² = 100 − 64 = 36, so r = 6"),
              dict(at="chk3", word="thirty", text="Areas 100π and 36π"),
              dict(at="chk4", word="Same", kind="good", text="100π − 36π = 64π  ✓")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[
              dict(at="m1", word="sixteen", kind="warn", text="✗ Whole chord as the leg: 16² → 256π, not a choice"),
              dict(at="m2", word="small", kind="warn", text="✗ Stopped at the small circle: 36π is (A), not the ring")]),
          dict(from_="try", section="YOUR TURN", pause=True, items=[
              dict(at="try", word="twenty", kind="bullet", text="Chord 24 long, touching the small circle"),
              dict(at="try2", word="area", kind="bullet", text="Area between the circles?"),
              dict(at="ans1", word="twelve", text="Half chord 12: R² − r² = 12² = 144"),
              dict(at="ans2", word="hundred", kind="answer", text="144π")]),
          dict(from_="recap", section="RECAP", items=[
              dict(at="recap", word="squares", kind="good", text="Need a difference of squares? Look for a right triangle."),
              dict(at="recap", word="hands", kind="note", text="Here: R² − r² = (half chord)², no radius needed.")])],
  sfx=[("strat3", "only", "pop"), ("strat4", "triangle", "whoosh")],
  js=r"""
const U = 28, O = [510, 480], Rr = 10 * U, rr_ = 6 * U;
const B = [O[0], O[1] + rr_], Ap = [O[0] - 8 * U, O[1] + rr_], Dp = [O[0] + 8 * U, O[1] + rr_];
function rings(cx, cy, R, r, shade) {
  if (shade > 0) A(shade, () => ring(cx, cy, R, r, 'rgba(107,63,196,.16)'));
  circle(cx, cy, R, null, C.ink, 4); circle(cx, cy, r, null, C.ink, 4); dot(cx, cy, 7);
}
function lab(s, x, y, col = C.ink, size = 34) { text(s, x, y, size, col, 900); }
function challenge(t) {
  rings(O[0], O[1], Rr, rr_, prog(t, wt('hook', /area/i) - .2, .6));
  lab('C', O[0] + 26, O[1] - 22);
  seg(Ap, Dp, prog(t, wt('q1', /Chord/i) - .1, .8), 5, C.accent);
  A(prog(t, wt('q1', /touches/i) - .1, .4), () => { dot(...B, 8, C.accent); lab('B', B[0], B[1] + 34, C.accent); });
  A(prog(t, wt('q1', /Chord/i) + .5, .4), () => { dot(...Ap, 8); dot(...Dp, 8); lab('A', Ap[0] - 30, Ap[1] + 26); lab('D', Dp[0] + 30, Dp[1] + 26); });
  const k10 = prog(t, wt('q2', /ten/i) - .3, .7);
  seg(O, Ap, k10, 5, C.gold);
  A(prog(t, wt('q2', /ten/i), .4), () => S(lerp(O[0], Ap[0], .5) - 26, lerp(O[1], Ap[1], .5) - 18, pop(t, wt('q2', /ten/i)), () => pill('10', 0, 0, 30, C.gold, C.ink)));
  dim(Ap[0], Dp[0], Ap[1] + 92, '16', prog(t, wt('q2', /sixteen/i) - .2, .7), C.accent, 40);
  pillAt('area = ?', O[0], O[1] - (Rr + rr_) / 2, t, wt('q3', /area/i), 34, C.bad, '#fff');
}
function strategy(t) {
  const u = 17, o = [330, 380], R = 10 * u, r = 6 * u, b = [o[0], o[1] + r], a = [o[0] - 8 * u, o[1] + r], d = [o[0] + 8 * u, o[1] + r];
  rings(o[0], o[1], R, r, 1); line([a, d], 4, C.accent);
  const a2 = win(t, T('strat2'), T('strat3') + .2, .3, .4);
  A(a2, () => { line([o, [o[0] + r, o[1]]], 4, C.bad); text('r = ?', o[0] + r / 2, o[1] - 24, 30, C.bad, 900);
    text('find r  →  area of each circle  →  subtract', 640, 330, 38, C.bad, 900, 'left');
    text('several steps, and r is never given', 640, 390, 32, C.muted, 800, 'left'); });
  const t3 = wt('strat3', /only/i);
  A(win(t, t3 - .2, T('strat5') + 1.5, .3, .4), () => S(1250, 300, pop(t, t3 - .2), () => pill('We only need  R² − r²', 0, 0, 50, C.gold, C.ink)));
  const t4 = wt('strat4', /triangle/i), k4 = prog(t, t4 - .2, .8);
  if (k4 > 0) A(k4, () => { poly([o, a, b], 'rgba(242,183,5,.45)', C.ink, 3); rightMark(b[0], b[1], 0, -1, -1, 0, 16);
    text('R', lerp(o[0], a[0], .5) - 18, lerp(o[1], a[1], .5) - 14, 28, C.ink, 900); text('r', o[0] + 14, (o[1] + b[1]) / 2, 28, C.ink, 900, 'left');
    text('half chord', (a[0] + b[0]) / 2, b[1] + 30, 24, C.accent, 900); });
  textAt('R² = r² + (half chord)²', 1250, 420, t, wt('strat4', /right/i, 1), 44, C.ink, 900);
  pillAt('ring area = π × (half chord)²', 1250, 530, t, wt('strat5', /pi/i), 40, C.good, '#fff');
}
function solution(t) {
  rings(O[0], O[1], Rr, rr_, 1); line([Ap, Dp], 5, C.accent); lab('C', O[0] + 26, O[1] - 22);
  dot(...Ap, 8); dot(...Dp, 8); dot(...B, 8, C.accent); lab('A', Ap[0] - 30, Ap[1] + 26); lab('D', Dp[0] + 30, Dp[1] + 26); lab('B', B[0], B[1] + 34, C.accent);
  const t2 = wt('s2', /radius/i), t3 = wt('s3', /eight/i), t4 = wt('s4', /triangle/i), t5 = wt('s5', /sixty/i), t6 = wt('s6', /sixty/i);
  A(prog(t, t4 - .2, .6), () => poly([O, Ap, B], 'rgba(242,183,5,.4)', null));
  seg(O, B, prog(t, t2 - .2, .6), 6, C.bad);
  A(prog(t, t2 + .3, .4), () => { rightMark(B[0], B[1], 0, -1, -1, 0, 20, C.bad); text('r', O[0] + 16, (O[1] + B[1]) / 2, 32, C.bad, 900, 'left'); });
  A(prog(t, t3 - .3, .5), () => { line([Ap, B], 9, C.accent); S((Ap[0] + B[0]) / 2, B[1] + 46, pop(t, t3 - .2), () => pill('8', 0, 0, 30, C.accent, '#fff')); });
  A(prog(t, t4, .5), () => { line([O, Ap], 5, C.gold); S(lerp(O[0], Ap[0], .5) - 26, lerp(O[1], Ap[1], .5) - 18, 1, () => pill('10', 0, 0, 30, C.gold, C.ink)); });
  A(win(t, T('s1'), t5, .3, .3), () => S(510, 860, pop(t, T('s1')), () => pill('ring = πR² − πr²', 0, 0, 36, C.accent, '#fff')));
  A(win(t, t5 - .1, t6, .3, .3), () => S(510, 860, pop(t, t5 - .1), () => pill('R² − r² = 8² = 64', 0, 0, 36, C.gold, C.ink)));
  A(prog(t, t6 - .1, .4), () => { ctx.save(); ctx.shadowColor = C.gold; ctx.shadowBlur = 26; circle(O[0], O[1], Rr + 4, null, C.gold, 7); ctx.restore();
    S(510, 860, pop(t, t6 - .1), () => pill('ring area = 64π', 0, 0, 38, C.good, '#fff')); });
}
function sCheck(t) {
  const k = 62, b = [700, 740], a = [b[0] - 8 * k, b[1]], c = [b[0], b[1] - 6 * k];
  poly([a, b, c], 'rgba(242,183,5,.35)', C.ink, 5); rightMark(b[0], b[1], -1, 0, 0, -1, 26);
  text('8', (a[0] + b[0]) / 2, b[1] + 36, 36, C.accent, 900); text('10', (a[0] + c[0]) / 2 - 28, (a[1] + c[1]) / 2 - 24, 36, C.ink, 900);
  A(1 - prog(t, wt('chk2', /six/i, 1), .3), () => text('r = ?', c[0] + 22, (b[1] + c[1]) / 2, 36, C.bad, 900, 'left'));
  A(prog(t, wt('chk2', /six/i, 1), .3), () => S(c[0] + 50, (b[1] + c[1]) / 2, pop(t, wt('chk2', /six/i, 1)), () => pill('6', 0, 0, 32, C.bad, '#fff')));
  textAt('10² − 8² = 100 − 64 = 36', 420, 260, t, wt('chk2', /Ten/i), 34, C.ink, 900);
  pillAt('100π − 36π = 64π  ✓', 510, 860, t, wt('chk4', /sixty/i), 38, C.good, '#fff');
  A(prog(t, wt('chk3', /hundred/i) - .1, .4) * (1 - prog(t, wt('chk4', /sixty/i), .3)), () => text('big 100π   ·   small 36π', 510, 860, 34, C.accent, 900));
}
function yourTurn(t) {
  const u = 20, o = [510, 470], R = 13 * u, r = 5 * u, b = [o[0], o[1] + r], a = [o[0] - 12 * u, o[1] + r], d = [o[0] + 12 * u, o[1] + r];
  rings(o[0], o[1], R, r, 1); seg(a, d, prog(t, wt('try', /chord/i) - .1, .8), 5, C.accent); dot(...b, 7, C.accent);
  dim(a[0], d[0], a[1] + 80, '24', prog(t, wt('try', /twenty/i) - .2, .7), C.accent, 40);
  pillAt('area = ?', o[0], o[1] - (R + r) / 2, t, wt('try2', /area/i), 34, C.bad, '#fff');
  const t1 = wt('ans1', /twelve/i);
  A(prog(t, t1 - .2, .5), () => { poly([o, a, b], 'rgba(242,183,5,.45)', C.ink, 3); rightMark(b[0], b[1], 0, -1, -1, 0, 16); text('12', (a[0] + b[0]) / 2, b[1] - 26, 32, C.accent, 900); });
  pillAt('144π', o[0], 860, t, wt('ans2', /hundred/i), 40, C.good, '#fff');
}
const DRAW = { hook: challenge, strat1: strategy, s1: solution, chk1: sCheck, try: yourTurn };
""")

# ---------------------------------------------------------------- 03  2025 #20
s_share = sum(Fr(1, 2) * Fr(1, 8) ** k for k in range(60))
check(round(float(s_share), 9), round(4 / 7, 9)); check([Fr(1, 2), Fr(1, 4), Fr(1, 8)], [Fr(4, 8), Fr(2, 8), Fr(1, 8)])
check(round(float(sum(Fr(1, 2) * Fr(1, 4) ** k for k in range(60))), 9), round(2 / 3, 9))   # your turn: 2 : 1 → 2/3
video(id="amc-03", slug="sharing-the-cheese", year=2025, num=20, answer="A",
  title="Who Eats the Most Cheese?", idea="Every round has the same ratio",
  big="when a process repeats forever, look at one full round. Every round splits the cheese 4 : 2 : 1, so the whole block splits that way too.",
  tags=["fractions", "ratios", "geometric series", "infinite series", "sequences", "problem solving"],
  lines=[("hook", "Three friends take turns eating half of a block of cheese. How much does the first friend end up eating?"),
         ("q1", "This one is from the twenty twenty five A M C eight. Sarika, Dev, and Rajiv share a big block of cheese."),
         ("q2", "In turn, each person eats half of what remains. Sarika first, then Dev, then Rajiv, then back to Sarika."),
         ("q3", "They stop when the cheese is too small to see. About what fraction of the block does Sarika eat?"),
         ("strat1", "Now, before we calculate anything, let's think. What makes this problem hard?"),
         ("strat2", "The turns go on and on. Adding up a half, then a sixteenth, then smaller and smaller pieces looks endless."),
         ("strat3", "So let's change the question. Instead of every bite, look at one full round of three turns."),
         ("strat4", "In every round, Sarika eats twice what Dev eats, and Dev eats twice what Rajiv eats. Every round has the same ratio."),
         ("strat5", "So the whole block splits in that same ratio, four to two to one. No endless sum needed."),
         ("s1", "Okay, step one. Call the cheese at the start of a round one whole. Sarika eats half of it."),
         ("s2", "Dev eats half of the remaining half, which is one quarter. Rajiv eats half of what's left, one eighth."),
         ("s3", "So in one round, the shares are four eighths, two eighths, and one eighth. That's a ratio of four to two to one."),
         ("s4", "Next, step two. The next round starts with only one eighth of the cheese, but the ratio is exactly the same."),
         ("s5", "Then, step three. Every round splits four to two to one, so the whole block does too."),
         ("s6", "Four plus two plus one is seven parts, and Sarika gets four of the seven parts."),
         ("s7", "So Sarika eats about four sevenths of the cheese. Answer A."),
         ("chk1", "Now, let's check with a running total. Sarika's bites are one half, then one sixteenth, then even smaller."),
         ("chk2", "Each of her bites is one eighth of her bite before, since a full round of halving happens in between."),
         ("chk3", "One half plus one sixteenth is nine sixteenths, about zero point five six."),
         ("chk4", "Four sevenths is about zero point five seven. The tiny bites close that small gap. It checks out!"),
         ("m1", "A common mistake: answering one half, because Sarika's first bite is half. She also gets a bite every round after that."),
         ("m2", "Another trap: one third each, as if it's fair. The shares shrink by half each turn, so they can't be equal."),
         ("try", "Now, your turn. Two friends share a pizza. Taking turns, each one eats half of what remains."),
         ("try2", "Now, about what fraction of the pizza does the first friend eat?"),
         ("pause", "Pause the video now and try it yourself!"),
         ("ans1", "Okay, in each round the first friend eats twice as much as the second. That's a ratio of two to one."),
         ("ans2", "So, the first friend eats two of the three parts, which is two thirds of the pizza."),
         ("recap", "Let's recap. When a process repeats forever, look at one round. If every round has the same ratio, so does the total."),
         ("cta", CTA_LINE)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[
              dict(at="hook", word="first", kind="note", text="Take turns eating half of what's left. Who gets how much?"),
              dict(at="q1", word="Sarika", kind="bullet", text="Sarika, Dev and Rajiv share one block"),
              dict(at="q2", word="half", kind="bullet", text="Each eats half of what remains, in order S, D, R, S, …"),
              dict(at="q3", word="fraction", kind="bullet", text="About what fraction does Sarika eat?"),
              dict(at="q3", word="Sarika", kind="note", text="(A) 4/7  (B) 3/5  (C) 2/3  (D) 3/4  (E) 7/8")]),
          dict(from_="strat1", section="STRATEGY", head="Don't add forever. Look at one round.", wide=True, items=[
              dict(at="strat2", kind="warn", text="✗ Slow way: add 1/2 + 1/16 + 1/128 + … forever"),
              dict(at="strat3", word="round", kind="good", text="One round = three turns: S, D, R"),
              dict(at="strat5", word="four", kind="good", text="Every round splits 4 : 2 : 1, so the whole block does too")]),
          dict(from_="s1", section="WORKED SOLUTION", head="One round, then the ratio", items=[
              dict(at="s1", word="half", text="Sarika: 1/2 of the round's cheese"),
              dict(at="s2", word="quarter", text="Dev: 1/4"),
              dict(at="s2", word="eighth", text="Rajiv: 1/8"),
              dict(at="s3", word="ratio", kind="good", text="4/8 : 2/8 : 1/8 = 4 : 2 : 1"),
              dict(at="s4", word="same", text="Next round: 1/8 as big, same ratio"),
              dict(at="s6", word="seven", text="4 + 2 + 1 = 7 parts, Sarika gets 4"),
              dict(at="s7", word="Answer", kind="answer", text="(A) 4/7")]),
          dict(from_="chk1", section="CHECK ANOTHER WAY", head="A running total", items=[
              dict(at="chk1", word="sixteenth", text="Sarika's bites: 1/2, 1/16, 1/128, …"),
              dict(at="chk2", word="eighth", text="Each bite is 1/8 of her bite before"),
              dict(at="chk3", word="nine", text="1/2 + 1/16 = 9/16 ≈ 0.56"),
              dict(at="chk4", word="checks", kind="good", text="4/7 ≈ 0.57: the tiny bites close the gap  ✓")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[
              dict(at="m1", word="half", kind="warn", text="✗ 1/2: forgets Sarika's later bites"),
              dict(at="m2", word="third", kind="warn", text="✗ 1/3 each: the shares halve each turn, so they're not equal")]),
          dict(from_="try", section="YOUR TURN", pause=True, items=[
              dict(at="try", word="pizza", kind="bullet", text="Two friends take turns eating half of what's left"),
              dict(at="try2", word="fraction", kind="bullet", text="About what fraction does the first friend eat?"),
              dict(at="ans1", word="ratio", text="Every round splits 2 : 1"),
              dict(at="ans2", word="thirds", kind="answer", text="2/3 of the pizza")]),
          dict(from_="recap", section="RECAP", items=[
              dict(at="recap", word="round", kind="good", text="Repeats forever? Look at one round."),
              dict(at="recap", word="ratio", kind="note", text="Same ratio every round → same ratio for the total.")])],
  sfx=[("strat3", "round", "pop"), ("strat4", "ratio", "whoosh")],
  js=r"""
const PC = ['#6b3fc4', '#3b7ddd', '#e09a12'], PN = ['Sarika', 'Dev', 'Rajiv'];
const CHEESE = '#ffe08a', CHEDGE = '#d9a521';
function cheese(x, y, w, h) { rr(x, y, w, h, 12); ctx.fillStyle = CHEESE; ctx.fill(); ctx.strokeStyle = CHEDGE; ctx.lineWidth = 4; ctx.stroke();
  ctx.fillStyle = 'rgba(217,165,33,.35)'; [[.15, .3, .07], [.42, .7, .05], [.7, .35, .06], [.88, .72, .04]].forEach(([a, b, c]) => { ctx.beginPath(); ctx.arc(x + a * w, y + b * h, c * h * 2.2, 0, PI2); ctx.fill(); }); }
/* eaten pieces from the left: piece i has width w / 2^(i+1), coloured by its eater; n may be fractional */
function eaten(x, y, w, h, n) { let x0 = x, pw = w / 2;
  for (let i = 0; i < Math.ceil(n) && pw > .3; i++) { const k = clamp(n - i); rr(x0, y, Math.max(1, pw * easeOut(k)), h, Math.min(10, pw / 3)); ctx.fillStyle = PC[i % 3]; ctx.fill(); x0 += pw; pw /= 2; } }
function avatar(x, y, i, s = 1) { S(x, y, s, () => { circle(0, 0, 40, PC[i], '#fff', 4); text(PN[i][0], 0, 2, 40, '#fff', 900); text(PN[i], 0, 66, 26, C.ink, 800); }); }
function challenge(t) {
  [0, 1, 2].forEach(i => avatar(250 + i * 260, 280, i, pop(t, wt('q1', new RegExp(PN[i], 'i')) - .2)));
  cheese(110, 470, 800, 140);
  const n = prog(t, wt('q2', /Sarika/i) - .1, .6) + prog(t, wt('q2', /Dev/i) - .1, .6) + prog(t, wt('q2', /Rajiv/i) - .1, .6) + 4 * prog(t, wt('q2', /back/i), 1.6);
  eaten(110, 470, 800, 140, n);
  A(prog(t, wt('q2', /Sarika/i), .4), () => text('1/2', 310, 660, 30, PC[0], 900));
  A(prog(t, wt('q2', /Dev/i), .4), () => text('1/4', 710, 660, 30, PC[1], 900));
  A(prog(t, wt('q2', /Rajiv/i), .4), () => text('1/8', 860, 660, 26, PC[2], 900));
  pillAt('Sarika’s total = ?', 510, 790, t, wt('q3', /fraction/i), 36, C.bad, '#fff');
}
function strategy(t) {
  const x = 120, y = 230, w = 1680, h = 90;
  cheese(x, y, w, h);
  const n = 30 * prog(t, T('strat2'), E('strat2') - T('strat2'));
  eaten(x, y, w, h, Math.max(n, prog(t, T('strat3'), .1) * 30));
  A(win(t, T('strat2') + .5, T('strat3') + .2, .3, .4), () => text('1/2 + 1/16 + 1/128 + 1/1024 + …   forever?', 960, 400, 44, C.bad, 900));
  const t3 = wt('strat3', /round/i);
  A(prog(t, t3 - .2, .5), () => { line([[x, y - 16], [x, y - 30], [x + w * 7 / 8, y - 30], [x + w * 7 / 8, y - 16]], 4, C.ink); S(x + w * 7 / 16, y - 52, pop(t, t3 - .2), () => pill('one round', 0, 0, 28, C.gold, C.ink)); });
  const t4 = wt('strat4', /ratio/i), k4 = prog(t, wt('strat4', /twice/i) - .3, .6);
  A(k4, () => { [[x + w / 4, '4'], [x + w * 5 / 8, '2'], [x + w * 13 / 16, '1']].forEach(([cx, s], i) => text(s, cx, y + h / 2, 44, '#fff', 900)); });
  // the next round, blown up to the same size: the same picture again
  const kz = prog(t, t4 - .2, .9);
  if (kz > 0) A(kz, () => { const yy = 420, ww = lerp(w / 8, 1260, easeOut(kz)), xx = lerp(x + w * 7 / 8, 330, easeOut(kz));
    cheese(xx, yy, ww, 80); eaten(xx, yy, ww, 80, 3); [[1 / 4, '4'], [5 / 8, '2'], [13 / 16, '1']].forEach(([f, s]) => text(s, xx + ww * f, yy + 40, 40 * kz, '#fff', 900));
    text('next round, zoomed in', xx + ww / 2, yy + 120, 28, C.muted, 800); });
  pillAt('every round  4 : 2 : 1', 1660, 560, t, wt('strat5', /four/i), 32, C.good, '#fff');
}
function solution(t) {
  const x = 110, y = 250, w = 800, h = 120;
  cheese(x, y, w, h);
  const n = prog(t, wt('s1', /half/i) - .1, .6) + prog(t, wt('s2', /quarter/i) - .1, .6) + prog(t, wt('s2', /eighth/i) - .1, .6);
  eaten(x, y, w, h, n);
  textAt('4/8', x + w / 4, y + h + 36, t, wt('s1', /half/i), 32, PC[0], 900);
  textAt('2/8', x + w * 5 / 8, y + h + 36, t, wt('s2', /quarter/i), 32, PC[1], 900);
  textAt('1/8', x + w * 13 / 16, y + h + 36, t, wt('s2', /eighth/i), 28, PC[2], 900);
  const t4 = wt('s4', /same/i), kz = prog(t, wt('s4', /round/i) - .2, .9);
  if (kz > 0) A(kz, () => { const yy = 480, ww = lerp(w / 8, 560, easeOut(kz)), xx = lerp(x + w * 7 / 8, 230, easeOut(kz));
    line([[x + w * 7 / 8, y + h], [xx, yy]], 2, C.muted, [6, 6]); line([[x + w, y + h], [xx + ww, yy]], 2, C.muted, [6, 6]);
    cheese(xx, yy, ww, 80); eaten(xx, yy, ww, 80, 3 * prog(t, t4 - .2, .8)); });
  textAt('same 4 : 2 : 1', 510, 600, t, t4, 30, C.ink, 900);
  const t6 = wt('s6', /seven/i), k6 = prog(t, wt('s5', /block/i) - .2, .8);
  if (k6 > 0) for (let i = 0; i < 7; i++) { const c = i < 4 ? 0 : i < 6 ? 1 : 2, bx = 145 + i * 105;
    A(prog(k6, i / 9, .3), () => { rr(bx, 680, 90, 90, 14); ctx.fillStyle = PC[c]; ctx.fill(); text(PN[c][0], bx + 45, 727, 40, '#fff', 900); }); }
  pillAt('Sarika: 4 of 7 parts = 4/7', 510, 860, t, wt('s7', /four/i), 36, C.good, '#fff');
  A(prog(t, t6 - .1, .4) * (1 - prog(t, wt('s7', /four/i) - .1, .3)), () => text('4 + 2 + 1 = 7 parts', 510, 860, 34, C.ink, 900));
}
function sCheck(t) {
  const x0 = 120, x1 = 900, v0 = .45, v1 = .6, X = v => lerp(x0, x1, (v - v0) / (v1 - v0)), y = 560;
  line([[x0, y], [x1, y]], 4, C.ink); [.45, .5, .55, .6].forEach(v => { line([[X(v), y - 12], [X(v), y + 12]], 3, C.ink); text(v.toFixed(2), X(v), y + 42, 26, C.muted, 800); });
  const t4 = wt('chk4', /sevenths/i);
  A(prog(t, t4 - .2, .4), () => { line([[X(4 / 7), y - 150], [X(4 / 7), y + 10]], 5, C.gold, [10, 8]); S(X(4 / 7) + 20, y - 180, 1, () => pill('4/7 ≈ 0.571', 0, 0, 28, C.gold, C.ink)); });
  const pts = [[1 / 2, '1/2', wt('chk1', /half/i)], [9 / 16, '+ 1/16', wt('chk3', /nine/i)], [73 / 128, '+ 1/128', wt('chk4', /tiny/i)], [585 / 1024, '', wt('chk4', /gap/i)]];
  pts.forEach(([v, s, t0], i) => A(prog(t, t0 - .2, .4), () => { circle(X(v), y, 12, C.accent, '#fff', 3); if (s) text(s, X(v) - (i === 2 ? 10 : 0), y - 40 - i * 34, 28, C.accent, 900); }));
  textAt('9/16 = 0.5625', 510, 330, t, wt('chk3', /nine/i), 34, C.ink, 900);
  pillAt('approaching 4/7  ✓', 510, 800, t, wt('chk4', /checks/i), 36, C.good, '#fff');
}
function yourTurn(t) {
  const cx = 510, cy = 520, R = 270, cols = [PC[0], PC[1]];
  circle(cx, cy, R, '#f6c86b', '#c9882a', 6); circle(cx, cy, R - 22, '#e8584a', null);
  const n = 2 * prog(t, wt('try', /half/i) - .2, 1.4) + 7 * prog(t, T('ans1'), 2.4);
  let a0 = -Math.PI / 2, sw = Math.PI;
  for (let i = 0; i < Math.ceil(n) && sw > .002; i++) { const k = easeOut(clamp(n - i)); ctx.beginPath(); ctx.moveTo(cx, cy); ctx.arc(cx, cy, R - 22, a0, a0 + sw * k); ctx.closePath(); ctx.fillStyle = cols[i % 2]; ctx.fill(); a0 += sw; sw /= 2; }
  A(prog(t, wt('try', /friends/i) - .1, .4), () => { text('friend 1', 210, 230, 30, PC[0], 900); text('friend 2', 810, 230, 30, PC[1], 900); });
  pillAt('2 : 1 every round', cx, 860, t, wt('ans1', /ratio/i), 32, C.gold, C.ink);
  A(prog(t, wt('ans2', /thirds/i) - .1, .4), () => S(cx, cy, pop(t, wt('ans2', /thirds/i) - .1), () => pill('2/3', 0, 0, 56, C.good, '#fff')));
}
const DRAW = { hook: challenge, strat1: strategy, s1: solution, chk1: sCheck, try: yourTurn };
""")

# ---------------------------------------------------------------- 04  2018 #21
sols = [n for n in range(100, 1000) if n % 6 == 2 and n % 9 == 5 and n % 11 == 7]
check(sols, [194, 392, 590, 788, 986])                     # 5  (E)
check([(194 // 6, 194 % 6), (194 // 9, 194 % 9), (194 // 11, 194 % 11)], [(32, 2), (21, 5), (17, 7)])
check([n for n in range(100, 1000) if n % 594 == 590], [590])  # mistake: lcm as product → 1
ty = [n for n in range(100, 1000) if n % 4 == 3 and n % 5 == 4 and n % 6 == 5]
check((len(ty), ty[0], ty[-1]), (15, 119, 959))
video(id="amc-04", slug="remainder-riddle-all-short-by-four", year=2018, num=21, answer="E",
  title="The Remainder Riddle: All Short by Four", idea="Look at how short each remainder is",
  big="each remainder is exactly 4 short of its divisor (2 = 6 − 4, 5 = 9 − 4, 7 = 11 − 4), so n + 4 is a multiple of 6, 9 and 11, which means a multiple of 198.",
  tags=["number theory", "remainders", "least common multiple", "LCM", "divisibility", "modular arithmetic"],
  lines=[("hook", "Three different remainders, all at once. Checking numbers one by one would take forever. Is there a shortcut?"),
         ("q1", "This one is from the twenty eighteen A M C eight. We want positive numbers with three digits."),
         ("q2", "Divided by six, the remainder is two. Divided by nine, it's five. And divided by eleven, it's seven."),
         ("q3", "How many three digit numbers do all three? The choices are one, two, three, four, or five."),
         ("strat1", "Now, before we calculate anything, let's think. What makes this problem hard?"),
         ("strat2", "Three different remainders. Testing hundreds of numbers against three conditions, one at a time, would take forever."),
         ("strat3", "So let's change the question. Look at each remainder next to its divisor. How far short is it?"),
         ("strat4", "Two is four short of six. Five is four short of nine. Seven is four short of eleven. They're all four short!"),
         ("strat5", "So if we add four to our number, it divides evenly by six, by nine, and by eleven."),
         ("s1", "Okay, step one. Call the number n. Then n plus four is a multiple of six, nine, and eleven."),
         ("s2", "Next, step two. The smallest number that all three divide is their least common multiple."),
         ("s3", "Six and nine share a three, so together they need eighteen. Eighteen times eleven is one hundred ninety eight."),
         ("s4", "So n plus four is a multiple of one hundred ninety eight. That makes n four less than a multiple."),
         ("s5", "Then, step three. List them: one ninety four, three ninety two, five ninety, then seven eighty eight, and nine eighty six."),
         ("s6", "The next one would be eleven eighty four, which has four digits. So there are five numbers. Answer E."),
         ("chk1", "Now, let's check one of them the slow way. Take one hundred ninety four."),
         ("chk2", "Divided by six, it's thirty two with remainder two. Divided by nine, it's twenty one with remainder five."),
         ("chk3", "Divided by eleven, it's seventeen with remainder seven. All three remainders match!"),
         ("chk4", "Each next number adds one ninety eight, and all three divisors go into that. So the remainders never change."),
         ("m1", "A common mistake: multiplying six, nine, and eleven to get five ninety four. That skips numbers and finds only one."),
         ("m2", "Another trap: forgetting to subtract four. Multiples of one ninety eight leave remainder zero, not the ones we need."),
         ("try", "Now, your turn. Divided by four, a number leaves three. Divided by five, it leaves four. Divided by six, it leaves five."),
         ("try2", "Now, how many three digit numbers do all three?"),
         ("pause", "Pause the video now and try it yourself!"),
         ("ans1", "Okay, every remainder is one short, so n plus one is a multiple of four, five, and six. That means a multiple of sixty."),
         ("ans2", "So n is one nineteen, one seventy nine, and so on, up to nine fifty nine. That's fifteen numbers."),
         ("recap", "Let's recap. When remainders look messy, compare each one to its divisor. A shared gap turns them into one multiple."),
         ("cta", CTA_LINE)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[
              dict(at="hook", word="shortcut", kind="note", text="Three remainders at once: is there a shortcut?"),
              dict(at="q1", word="three", kind="bullet", text="Positive three-digit integers"),
              dict(at="q2", word="two", kind="bullet", text="÷ 6 leaves 2"),
              dict(at="q2", word="five", kind="bullet", text="÷ 9 leaves 5"),
              dict(at="q2", word="seven", kind="bullet", text="÷ 11 leaves 7"),
              dict(at="q3", word="choices", kind="note", text="How many?  (A) 1  (B) 2  (C) 3  (D) 4  (E) 5")]),
          dict(from_="strat1", section="STRATEGY", head="Don't test numbers. Look at the gaps.", wide=True, items=[
              dict(at="strat2", kind="warn", text="✗ Slow way: test 900 numbers against 3 conditions"),
              dict(at="strat4", word="all", kind="good", text="Every remainder is 4 short of its divisor"),
              dict(at="strat5", word="four", kind="good", text="So n + 4 divides evenly by 6, 9 and 11")]),
          dict(from_="s1", section="WORKED SOLUTION", head="n + 4 is a multiple of 198", items=[
              dict(at="s1", word="multiple", text="n + 4 is a multiple of 6, 9 and 11"),
              dict(at="s2", word="least", text="Least common multiple:"),
              dict(at="s3", word="eighteen", text="LCM(6, 9) = 18, and 18 × 11 = 198"),
              dict(at="s4", word="less", text="n = 198k − 4"),
              dict(at="s5", word="eighty", n=1, kind="good", text="194, 392, 590, 788, 986"),
              dict(at="s6", word="Answer", kind="answer", text="(E) 5 numbers")]),
          dict(from_="chk1", section="CHECK ANOTHER WAY", head="Test one the slow way", items=[
              dict(at="chk2", word="six", text="194 = 6 × 32 + 2   and   194 = 9 × 21 + 5"),
              dict(at="chk3", word="seventeen", text="194 = 11 × 17 + 7"),
              dict(at="chk4", word="never", kind="good", text="+198 keeps every remainder  ✓")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[
              dict(at="m1", word="ninety", kind="warn", text="✗ 6 × 9 × 11 = 594 is not the LCM: finds only 590, answer (A)"),
              dict(at="m2", word="four", kind="warn", text="✗ Forgot the −4: multiples of 198 leave remainder 0")]),
          dict(from_="try", section="YOUR TURN", pause=True, items=[
              dict(at="try", word="three", kind="bullet", text="÷ 4 leaves 3,  ÷ 5 leaves 4,  ÷ 6 leaves 5"),
              dict(at="try2", word="many", kind="bullet", text="How many three-digit numbers?"),
              dict(at="ans1", word="sixty", text="All 1 short: n + 1 is a multiple of 60"),
              dict(at="ans2", word="fifteen", kind="answer", text="119, 179, …, 959: 15 numbers")]),
          dict(from_="recap", section="RECAP", items=[
              dict(at="recap", word="divisor", kind="good", text="Messy remainders? Compare each to its divisor."),
              dict(at="recap", word="gap", kind="note", text="A shared gap turns three conditions into one multiple.")])],
  sfx=[("strat4", "short", "pop"), ("strat5", "four", "whoosh")],
  js=r"""
/* a remainder as boxes: n cells, the first f filled; gap cells dashed */
function slots(x, y, n, f, cell, fill, gapK = 0, plusK = 0) {
  for (let i = 0; i < n; i++) { const bx = x + i * (cell + 6);
    rr(bx, y, cell, cell, 8);
    if (i < f) { ctx.fillStyle = fill; ctx.fill(); }
    else { if (plusK > 0) { ctx.fillStyle = `rgba(26,127,75,${.85 * plusK})`; ctx.fill(); } else if (gapK > 0) { ctx.fillStyle = `rgba(242,183,5,${.5 * gapK})`; ctx.fill(); }
      ctx.setLineDash([6, 5]); ctx.strokeStyle = C.muted; ctx.lineWidth = 2.5; ctx.stroke(); ctx.setLineDash([]); } }
  return x + n * (cell + 6);
}
const ROWS = [[6, 2], [9, 5], [11, 7]];
function card(x, y, d, r, k) { A(k, () => S(x, y, backOut(clamp(k)), () => { rr(-330, -42, 660, 84, 20); ctx.fillStyle = '#fff'; ctx.fill(); ctx.strokeStyle = C.soft; ctx.lineWidth = 4; ctx.stroke();
  text(`n ÷ ${d}`, -170, 2, 40, C.ink, 900); text('→', -20, 2, 40, C.muted, 900); text(`remainder ${r}`, 150, 2, 40, C.accent, 900); })); }
function challenge(t) {
  textAt('n = a three-digit number   (100 to 999)', 510, 250, t, wt('q1', /three/i), 32, C.muted, 800);
  card(510, 400, 6, 2, prog(t, wt('q2', /six/i) - .2, .5)); card(510, 520, 9, 5, prog(t, wt('q2', /nine/i) - .2, .5)); card(510, 640, 11, 7, prog(t, wt('q2', /eleven/i) - .2, .5));
  pillAt('how many?', 510, 800, t, wt('q3', /many/i), 38, C.bad, '#fff');
}
function strategy(t) {
  const t4 = wt('strat4', /Two/i), t5 = wt('strat5', /add/i);
  ROWS.forEach(([d, r], i) => { const y = 225 + i * 120;
    text(`÷ ${d}  leaves ${r}`, 120, y + 30, 38, C.ink, 900, 'left');
    const tg = wt('strat4', /short/i, i), gk = prog(t, tg - .3, .5), pk = prog(t, t5 - .1 + i * .25, .5);
    const xe = slots(470, y, d, r, 60, C.accent, gk, pk);
    A(gk * (1 - pk), () => S(xe + 90, y + 30, pop(t, tg - .3), () => pill('4 short', 0, 0, 28, C.gold, C.ink)));
    A(pk, () => S(xe + 90, y + 30, pop(t, t5 - .1 + i * .25), () => pill('+4 → full', 0, 0, 28, C.good, '#fff')));
  });
  A(win(t, T('strat2') + .3, T('strat3') + .2, .3, .4), () => { text('100? 101? 102? …', 1540, 300, 40, C.bad, 900); text('× 3 checks each', 1540, 360, 32, C.muted, 800); });
  A(win(t, wt('strat3', /short/i) - .3, t4 + .3, .3, .4), () => S(1540, 330, pop(t, wt('strat3', /short/i) - .3), () => pill('How far short?', 0, 0, 44, C.gold, C.ink)));
  pillAt('n + 4 divides by 6, 9, 11', 1600, 420, t, wt('strat5', /evenly/i), 34, C.good, '#fff');
}
function solution(t) {
  textAt('n + 4  =  multiple of 6, 9 and 11', 510, 220, t, wt('s1', /multiple/i), 34, C.ink, 900);
  textAt('LCM(6, 9) = 18', 510, 300, t, wt('s3', /eighteen/i), 34, C.accent, 900);
  textAt('18 × 11 = 198', 510, 360, t, wt('s3', /ninety/i), 34, C.accent, 900);
  pillAt('n = 198k − 4', 510, 450, t, wt('s4', /less/i), 38, C.gold, C.ink);
  const y = 650, X = v => 110 + v / 1200 * 800, k5 = prog(t, T('s5') - .3, .6);
  A(k5, () => { line([[X(0), y], [X(1200), y]], 4, C.ink); [0, 200, 400, 600, 800, 1000, 1200].forEach(v => { line([[X(v), y - 8], [X(v), y + 8]], 2, C.muted); });
    text('0', X(0), y + 34, 24, C.muted, 800);
    line([[X(999.5), y - 14], [X(999.5), y + 60]], 3, C.bad, [8, 6]); text('999', X(999.5) + 4, y + 82, 24, C.bad, 800); });
  [194, 392, 590, 788, 986].forEach((v, i) => { const tt = wt('s5', /ninety|eighty/i, i);
    A(prog(t, tt - .2, .4), () => { circle(X(v), y, 11, C.good, '#fff', 3); text(String(v), X(v), y + (i % 2 ? 40 : -36), 26, C.good, 900); }); });
  A(prog(t, wt('s6', /eleven/i) - .2, .4), () => { circle(X(1184), y, 11, C.coreEdge, '#fff', 3); text('1184', X(1184), y + 40, 24, C.muted, 900); cross(X(1184), y, 14, C.bad, 5); });
  pillAt('5 numbers', 510, 830, t, wt('s6', /five/i), 40, C.good, '#fff');
}
function sCheck(t) {
  const rows = [['194 = 6 × 32 + 2', wt('chk2', /two/i)], ['194 = 9 × 21 + 5', wt('chk2', /five/i)], ['194 = 11 × 17 + 7', wt('chk3', /seven/i, 1)]];
  rows.forEach(([s, t0], i) => { textAt(s, 470, 300 + i * 110, t, t0, 44, C.ink, 900); A(prog(t, t0 + .2, .3), () => tick(780, 300 + i * 110, 22)); });
  pillAt('+198 keeps every remainder  ✓', 510, 720, t, wt('chk4', /never/i), 36, C.good, '#fff');
  textAt('198 = 6 × 33 = 9 × 22 = 11 × 18', 510, 810, t, wt('chk4', /divisors/i), 28, C.muted, 800);
}
function yourTurn(t) {
  card(510, 360, 4, 3, prog(t, wt('try', /three/i) - .2, .5)); card(510, 480, 5, 4, prog(t, wt('try', /four/i, 1) - .2, .5)); card(510, 600, 6, 5, prog(t, wt('try', /five/i, 1) - .2, .5));
  pillAt('n + 1 = multiple of 60', 510, 730, t, wt('ans1', /sixty/i), 34, C.gold, C.ink);
  pillAt('119, 179, …, 959  →  15', 510, 840, t, wt('ans2', /fifteen/i), 36, C.good, '#fff');
}
const DRAW = { hook: challenge, strat1: strategy, s1: solution, chk1: sCheck, try: yourTurn };
""")

# ---------------------------------------------------------------- 05  2016 #21
def reds_first(seq):
    r = g = 0
    for c in seq:
        r += c == "R"; g += c == "G"
        if r == 3: return True
        if g == 2: return False
arr = set(permutations("RRRGG"))
check(Fr(sum(reds_first(s) for s in arr), len(arr)), Fr(2, 5))                     # (B)
check((len(arr), sum(s[-1] == "G" for s in arr)), (10, 4))
def blues_first(seq):
    b = 0
    for c in seq:
        b += c == "B"
        if b == 4: return True
        if c == "Y": return False
arr2 = set(permutations("BBBBY"))
check(Fr(sum(blues_first(s) for s in arr2), len(arr2)), Fr(1, 5))
video(id="amc-05", slug="chips-from-a-top-hat", year=2016, num=21, answer="B",
  title="Red or Green: Which Chips Run Out First?", idea="Finish the drawing",
  big="imagine drawing every chip. The three reds come out first exactly when the last chip is green, and each chip is equally likely to be last.",
  tags=["probability", "counting", "without replacement", "arrangements", "combinatorics", "problem solving"],
  lines=[("hook", "A hat holds red and green chips. We draw until one color runs out. How likely is it that the reds run out first?"),
         ("q1", "This one is from the twenty sixteen A M C eight. A top hat holds three red chips and two green chips."),
         ("q2", "Chips are drawn one at a time, without putting them back, until all three reds or both greens are out."),
         ("q3", "What is the probability that all three red chips are drawn first?"),
         ("strat1", "Now, before we calculate anything, let's think. What makes this problem hard?"),
         ("strat2", "Here's the problem. The game can stop after two, three, or four draws, and tracking every branch gets messy fast."),
         ("strat3", "So let's change the question. What if we just keep drawing until the hat is empty?"),
         ("strat4", "Extra draws can't change who ran out first. The reds are all out first exactly when the last chip is green."),
         ("strat5", "So the question becomes: what's the chance that the very last chip is green?"),
         ("s1", "Okay, step one. Pretend we draw all five chips and line them up in order."),
         ("s2", "Next, step two. If the last chip is green, all three reds came out before it. The reds finished first."),
         ("s3", "If the last chip is red, both greens came out before it. Then the greens finished first."),
         ("s4", "Then, step three. Each chip is equally likely to be the last one, and two of the five chips are green."),
         ("s5", "So the chance that the last chip is green is two out of five. Answer B."),
         ("chk1", "Now, let's check by counting. There are ten ways to choose the two spots for the green chips."),
         ("chk2", "The reds finish first when a green is in the last spot. The other green can be in any of the first four spots."),
         ("chk3", "That's four of the ten arrangements."),
         ("chk4", "Four out of ten is two out of five, the same answer!"),
         ("m1", "A common mistake: thinking the reds are more likely to finish, because there are more of them. Three reds take longer to run out."),
         ("m2", "Another trap: answering three out of five. That's the chance the greens finish first. Check which color the question asks about."),
         ("try", "Now, your turn. A bag holds four blue marbles and one yellow marble. You draw them one at a time."),
         ("try2", "Now, you stop when all four blues are out, or the yellow is out. What's the chance the blues finish first?"),
         ("pause", "Pause the video now and try it yourself!"),
         ("ans1", "Okay, keep drawing to the end. The blues finish first exactly when the last marble is the yellow one."),
         ("ans2", "So, the chance is one out of five."),
         ("recap", "Let's recap. When a game stops early, imagine it running to the end. Often the last item decides everything."),
         ("cta", CTA_LINE)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[
              dict(at="hook", word="reds", kind="note", text="Draw until one color runs out: which runs out first?"),
              dict(at="q1", word="three", kind="bullet", text="3 red chips and 2 green chips"),
              dict(at="q2", word="without", kind="bullet", text="Draw one at a time, no putting back"),
              dict(at="q2", word="greens", kind="bullet", text="Stop when all 3 reds or both greens are out"),
              dict(at="q3", word="probability", kind="note", text="P(reds first)?  (A) 3/10  (B) 2/5  (C) 1/2  (D) 3/5  (E) 7/10")]),
          dict(from_="strat1", section="STRATEGY", head="Don't track the tree. Finish the drawing.", wide=True, items=[
              dict(at="strat2", kind="warn", text="✗ Slow way: a tree that stops after 2, 3 or 4 draws"),
              dict(at="strat3", word="empty", kind="good", text="Keep drawing until the hat is empty"),
              dict(at="strat5", word="green", kind="good", text="Reds first  ⇔  the last chip is green")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Look at the last chip", items=[
              dict(at="s1", word="order", text="Draw all 5 chips in a row"),
              dict(at="s2", word="green", text="Last chip green → reds finished first"),
              dict(at="s3", word="red", text="Last chip red → greens finished first"),
              dict(at="s4", word="equally", text="Each chip is equally likely to be last"),
              dict(at="s5", word="Answer", kind="answer", text="(B) 2/5")]),
          dict(from_="chk1", section="CHECK ANOTHER WAY", head="Count all 10 arrangements", items=[
              dict(at="chk1", word="ten", text="C(5, 2) = 10 places for the greens"),
              dict(at="chk2", word="last", text="A green in the last spot: 4 ways"),
              dict(at="chk4", word="same", kind="good", text="4/10 = 2/5  ✓")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[
              dict(at="m1", word="more", kind="warn", text="✗ “More reds, so reds finish first”: 3 reds take longer"),
              dict(at="m2", word="greens", kind="warn", text="✗ 3/5 is the chance the greens finish first")]),
          dict(from_="try", section="YOUR TURN", pause=True, items=[
              dict(at="try", word="blue", kind="bullet", text="4 blue marbles and 1 yellow marble"),
              dict(at="try2", word="chance", kind="bullet", text="P(all 4 blues come out before the yellow)?"),
              dict(at="ans1", word="last", text="Blues first ⇔ the last marble is yellow"),
              dict(at="ans2", word="five", kind="answer", text="1/5")]),
          dict(from_="recap", section="RECAP", items=[
              dict(at="recap", word="end", kind="good", text="Game stops early? Imagine it running to the end."),
              dict(at="recap", word="last", kind="note", text="Often the last item decides everything.")])],
  sfx=[("strat3", "empty", "pop"), ("strat4", "last", "whoosh")],
  js=r"""
const RED = '#e0524a', GRN = '#2f9e5b', BLU = '#3b7ddd', YEL = '#f2b705';
function chip(x, y, r, col, s = 1) { S(x, y, s, () => { circle(0, 0, r, col, 'rgba(0,0,0,.25)', 3); circle(0, 0, r * .62, null, 'rgba(255,255,255,.6)', 3); }); }
function hat(x, y, w = 260) { rr(x - w / 2, y - 220, w, 220, 18); ctx.fillStyle = '#2a2638'; ctx.fill(); rr(x - w / 2 - 70, y - 10, w + 140, 34, 16); ctx.fillStyle = '#2a2638'; ctx.fill(); rr(x - w / 2, y - 70, w, 32, 0); ctx.fillStyle = C.accent; ctx.fill(); }
function row(x, y, seq, cell = 86, k = 1, hi = -1, hiCol = C.gold) {
  seq.forEach((c, i) => { const bx = x + i * cell; rr(bx - 36, y - 36, 72, 72, 14); ctx.fillStyle = '#fff'; ctx.fill(); ctx.strokeStyle = i === hi ? hiCol : C.soft; ctx.lineWidth = i === hi ? 7 : 3; ctx.stroke();
    if (c) chip(bx, y, 27, c === 'R' ? RED : c === 'G' ? GRN : c === 'B' ? BLU : YEL, backOut(clamp(k * seq.length - i))); }); }
function challenge(t) {
  hat(510, 640);
  const kc = i => pop(t, wt('q1', i < 3 ? /red/i : /green/i) - .3 + (i % 3) * .15);
  ['R', 'R', 'R', 'G', 'G'].forEach((c, i) => chip(330 + i * 90, 330, 34, c === 'R' ? RED : GRN, kc(i)));
  const kd = prog(t, wt('q2', /one/i) - .1, 2.2);
  if (kd > 0) row(290, 790, ['R', 'G', 'R', 'G', ''], 110, kd);
  A(prog(t, wt('q2', /greens/i) - .1, .4), () => text('both greens out → stop', 510, 870, 28, GRN, 900));
  pillAt('P(reds first) = ?', 510, 220, t, wt('q3', /probability/i), 34, C.bad, '#fff');
}
function strategy(t) {
  const a2 = win(t, T('strat2'), T('strat3') + .3, .3, .4);
  A(a2, () => { const nodes = [[200, 390]], k = prog(t, T('strat2'), 2.4);
    const L = (p, q, c) => line([p, q], 4, c);
    const lv = [[[340, 300], [340, 480]], [[480, 250], [480, 350], [480, 430], [480, 530]], [[620, 220], [620, 280], [620, 330], [620, 380], [620, 420], [620, 470], [620, 520], [620, 570]]];
    lv.forEach((lev, li) => lev.forEach((q, qi) => { const par = li === 0 ? [200, 390] : lv[li - 1][qi >> 1]; if (k > li / 3) { L(par, q, C.bad); chip(q[0], q[1], 12, qi % 2 ? GRN : RED); } }));
    chip(200, 390, 14, C.muted); text('stop? stop? stop?', 420, 610 - 20, 30, C.bad, 900); });
  const t3 = wt('strat3', /empty/i);
  A(win(t, t3 - .2, wt('strat4', /last/i) + .4, .3, .3), () => S(1260, 280, pop(t, t3 - .2), () => pill('Keep drawing until the hat is empty', 0, 0, 40, C.gold, C.ink)));
  const k4 = prog(t, T('strat4') - .2, 2.0);
  if (k4 > 0) { row(880, 420, ['R', 'G', 'R', 'R', 'G'], 100, k4, prog(t, wt('strat4', /last/i) - .2, .3) > .5 ? 4 : -1);
    A(prog(t, wt('strat4', /first/i) - .3, .4), () => { line([[1230, 360], [1230, 480]], 5, C.accent, [8, 6]); text('reds done here', 1100, 500, 26, RED, 900); });
    A(prog(t, wt('strat4', /last/i), .4), () => text('last chip', 1280, 500, 26, GRN, 900)); }
  pillAt('P(last chip is green) = ?', 1280, 570, t, wt('strat5', /last/i), 34, C.good, '#fff');
}
function solution(t) {
  const k1 = prog(t, T('s1') - .2, 1.6), t2 = wt('s2', /green/i), t3 = wt('s3', /red/i);
  if (k1 > 0) row(250, 300, ['R', 'G', 'R', 'R', 'G'], 105, k1, t > t2 ? 4 : -1, GRN);
  A(prog(t, t2 + .2, .4), () => { text('reds out by here', 460, 380, 26, RED, 900); S(510, 430, pop(t, t2 + .3), () => pill('reds finish first', 0, 0, 28, RED, '#fff')); });
  const k3 = prog(t, t3 - .4, 1.2);
  if (k3 > 0) row(250, 560, ['G', 'R', 'G', 'R', 'R'], 105, k3, t > t3 ? 4 : -1, RED);
  A(prog(t, t3 + .3, .4), () => S(510, 640, pop(t, t3 + .3), () => pill('greens finish first', 0, 0, 28, GRN, '#fff')));
  const t4 = wt('s4', /equally/i);
  A(prog(t, t4 - .2, .5), () => { ['R', 'R', 'R', 'G', 'G'].forEach((c, i) => chip(270 + i * 120, 760, 30, c === 'R' ? RED : GRN)); text('each one: 1 in 5 to be last', 510, 815, 26, C.muted, 800); });
  pillAt('P(last is green) = 2/5', 510, 885, t, wt('s5', /two/i), 34, C.good, '#fff');
}
function sCheck(t) {
  const combos = []; for (let a = 0; a < 5; a++) for (let b = a + 1; b < 5; b++) combos.push([a, b]);
  const t2 = wt('chk2', /last/i);
  combos.forEach(([a, b], i) => { const col = i % 2, r = i >> 1, x0 = 110 + col * 430, y0 = 250 + r * 120;
    A(prog(t, T('chk1') + i * .18, .3), () => { const good = b === 4, on = t > t2 && good;
      if (on) { rr(x0 - 12, y0 - 40, 400, 80, 18); ctx.fillStyle = 'rgba(26,127,75,.14)'; ctx.fill(); ctx.strokeStyle = C.good; ctx.lineWidth = 4; ctx.stroke(); }
      for (let s = 0; s < 5; s++) chip(x0 + 30 + s * 76, y0, 25, s === a || s === b ? GRN : RED); }); });
  pillAt('4 of 10 = 2/5  ✓', 510, 880, t, wt('chk4', /Four/i), 36, C.good, '#fff');
}
function yourTurn(t) {
  rr(300, 300, 420, 360, 60); ctx.fillStyle = '#efe6d2'; ctx.fill(); ctx.strokeStyle = '#a98f5c'; ctx.lineWidth = 6; ctx.stroke();
  ['B', 'B', 'B', 'B', 'Y'].forEach((c, i) => chip(380 + (i % 3) * 130, 430 + Math.floor(i / 3) * 120, 36, c === 'B' ? BLU : YEL, pop(t, wt('try', i < 4 ? /blue/i : /yellow/i) - .3 + (i % 4) * .12)));
  const k1 = prog(t, wt('ans1', /end/i) - .2, 1.4);
  if (k1 > 0) row(250, 780, ['B', 'B', 'B', 'B', 'Y'], 105, k1, prog(t, wt('ans1', /yellow/i), .2) > .5 ? 4 : -1, YEL);
  pillAt('1/5', 510, 880, t, wt('ans2', /five/i), 44, C.good, '#fff');
}
const DRAW = { hook: challenge, strat1: strategy, s1: solution, chk1: sCheck, try: yourTurn };
""")

# ---------------------------------------------------------------- 06  2018 #23
def oct_sides(n, tri): return sum(((b - a) % n in (1, n - 1)) for a, b in combinations(tri, 2))
tris = list(combinations(range(8), 3))
check((len(tris), sum(oct_sides(8, x) == 0 for x in tris), sum(oct_sides(8, x) == 2 for x in tris), sum(oct_sides(8, x) == 1 for x in tris)), (56, 16, 8, 32))
check(Fr(56 - 16, 56), Fr(5, 7))                                          # (D)
check(sum(1 for a, b in combinations([2, 3, 4, 5, 6], 2) if b - a > 1), 6)
h = list(combinations(range(6), 3)); check((len(h), sum(oct_sides(6, x) == 0 for x in h)), (20, 2)); check(Fr(18, 20), Fr(9, 10))
video(id="amc-06", slug="octagon-triangle-touching-a-side", year=2018, num=23, answer="D",
  title="Octagon Triangles That Touch a Side", idea="Count the opposite",
  big="“at least one” means one or two shared sides, which is messy. Count the triangles that share no side instead (16 of 56), then subtract.",
  tags=["probability", "counting", "complementary counting", "combinations", "octagon", "geometry"],
  lines=[("hook", "Pick three corners of an octagon and connect them. How likely is it that the triangle shares a side with the octagon?"),
         ("q1", "This one is from the twenty eighteen A M C eight. Three vertices of a regular octagon are chosen at random."),
         ("q2", "Then they're connected to form a triangle."),
         ("q3", "What's the probability that at least one side of the triangle is also a side of the octagon?"),
         ("strat1", "Now, before we calculate anything, let's think. What makes this problem hard?"),
         ("strat2", "At least one side could mean one side, or two sides. Counting both cases without double counting is tricky."),
         ("strat3", "So let's change the question. Count the opposite: triangles that share no side with the octagon."),
         ("strat4", "No shared side means no two chosen corners are next to each other. That's a cleaner thing to count."),
         ("strat5", "Then subtract. All the triangles, minus the ones with no shared side, gives the ones we want."),
         ("s1", "Okay, step one. Count all triangles. Choosing three of eight corners gives eight times seven times six, over six, which is fifty six."),
         ("s2", "Next, step two. Count triangles with no shared side. Pick one corner first. Its two neighbors are off limits."),
         ("s3", "That leaves five corners in a row. We need two of them that aren't next to each other. There are six ways."),
         ("s4", "Okay, there are eight first corners, each with six ways. That's forty eight. But each triangle got counted three times, once from each corner."),
         ("s5", "So there are sixteen triangles with no shared side."),
         ("s6", "Then, step three. Fifty six minus sixteen is forty. So forty triangles share at least one side."),
         ("s7", "Forty out of fifty six simplifies to five sevenths. Answer D."),
         ("chk1", "Now, let's check by counting directly. Three corners in a row make a triangle with two octagon sides. There are eight of those."),
         ("chk2", "For exactly one shared side, pick one of the eight sides. The third corner can't touch either end of it."),
         ("chk3", "That leaves four choices, so eight times four is thirty two."),
         ("chk4", "Eight plus thirty two is forty, the same as before. It checks out!"),
         ("m1", "A common mistake: for each side, allowing any third corner. That gives forty eight, but triangles with two sides got counted twice."),
         ("m2", "Another trap: forgetting to divide by three when counting from each corner. Then you'd have forty eight bad triangles, which is impossible."),
         ("try", "Now, your turn. Three corners of a regular hexagon are chosen at random and joined into a triangle."),
         ("try2", "Now, what's the probability that at least one side of the triangle is a side of the hexagon?"),
         ("pause", "Pause the video now and try it yourself!"),
         ("ans1", "Okay, there are twenty triangles. Only two share no side: the ones that use every other corner."),
         ("ans2", "So, eighteen out of twenty, which is nine tenths."),
         ("recap", "Let's recap. When a problem says at least one, count the opposite, then subtract it from the total."),
         ("cta", CTA_LINE)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[
              dict(at="hook", word="side", kind="note", text="Does the triangle share a side with the octagon?"),
              dict(at="q1", word="random", kind="bullet", text="3 random vertices of a regular octagon"),
              dict(at="q2", word="triangle", kind="bullet", text="Joined into a triangle"),
              dict(at="q3", word="least", kind="bullet", text="P(at least one side is an octagon side)?"),
              dict(at="q3", word="octagon", kind="note", text="(A) 2/7  (B) 5/42  (C) 11/14  (D) 5/7  (E) 6/7")]),
          dict(from_="strat1", section="STRATEGY", head="Don't count “at least one”. Count the opposite.", wide=True, items=[
              dict(at="strat2", kind="warn", text="✗ Slow way: one side or two sides, without double counting"),
              dict(at="strat3", word="opposite", kind="good", text="Count triangles with no shared side"),
              dict(at="strat5", word="subtract", kind="good", text="Want = all − none")]),
          dict(from_="s1", section="WORKED SOLUTION", head="All minus none", items=[
              dict(at="s1", word="fifty", text="All: (8 × 7 × 6) ÷ 6 = 56"),
              dict(at="s3", word="six", n=0, text="No shared side: 6 ways per first corner"),
              dict(at="s4", word="three", text="8 × 6 = 48, counted 3 times each"),
              dict(at="s5", word="sixteen", text="48 ÷ 3 = 16 with no shared side"),
              dict(at="s6", word="forty", kind="good", text="56 − 16 = 40 share a side"),
              dict(at="s7", word="Answer", kind="answer", text="(D) 40/56 = 5/7")]),
          dict(from_="chk1", section="CHECK ANOTHER WAY", head="Count it directly", items=[
              dict(at="chk1", word="eight", text="Two shared sides (3 in a row): 8"),
              dict(at="chk3", word="thirty", text="Exactly one: 8 sides × 4 third corners = 32"),
              dict(at="chk4", word="forty", kind="good", text="8 + 32 = 40  ✓")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[
              dict(at="m1", word="twice", kind="warn", text="✗ 8 sides × 6 corners = 48: counts two-side triangles twice (6/7)"),
              dict(at="m2", word="three", kind="warn", text="✗ Forgot ÷ 3: 48 “no-side” triangles out of 56?")]),
          dict(from_="try", section="YOUR TURN", pause=True, items=[
              dict(at="try", word="hexagon", kind="bullet", text="3 random corners of a regular hexagon"),
              dict(at="try2", word="probability", kind="bullet", text="P(at least one side is a hexagon side)?"),
              dict(at="ans1", word="two", n=0, text="20 triangles, only 2 share no side"),
              dict(at="ans2", word="tenths", kind="answer", text="18/20 = 9/10")]),
          dict(from_="recap", section="RECAP", items=[
              dict(at="recap", word="opposite", kind="good", text="“At least one”? Count the opposite."),
              dict(at="recap", word="total", kind="note", text="Then subtract it from the total.")])],
  sfx=[("strat3", "opposite", "pop"), ("strat5", "subtract", "whoosh")],
  js=r"""
function verts(cx, cy, R, n = 8, off = 22.5) { return Array.from({ length: n }, (_, i) => { const a = (off + 360 / n * i) * Math.PI / 180 - Math.PI / 2; return [cx + R * Math.cos(a), cy + R * Math.sin(a)]; }); }
function shape(V, fill = '#f4f0fb') { poly(V, fill, C.ink, 4); V.forEach(p => dot(...p, 8)); }
function tri(V, ids, fill, stroke = C.accent, lw = 5) { poly(ids.map(i => V[i]), fill, stroke, lw); }
function sideHi(V, i, j, col = C.gold, w = 11) { line([V[i], V[j]], w, col); }
function challenge(t) {
  const V = verts(510, 500, 290); shape(V);
  const k = prog(t, wt('q1', /random/i) - .2, .5), kt = prog(t, wt('q2', /triangle/i) - .3, .7);
  if (k > 0) [0, 1, 5].forEach((i, n) => A(prog(k, n * .25, .3), () => circle(...V[i], 18, null, C.accent, 5)));
  if (kt > 0) A(kt, () => tri(V, [0, 1, 5], 'rgba(107,63,196,.22)'));
  A(prog(t, wt('q3', /side/i) - .2, .5), () => sideHi(V, 0, 1));
  pillAt('P = ?', 510, 880, t, wt('q3', /probability/i), 36, C.bad, '#fff');
}
function strategy(t) {
  const xs = [300, 760, 1220], y = 390, R = 150, Vs = xs.map(x => verts(x, y, R));
  const a2 = prog(t, T('strat2'), .4);
  A(a2, () => { shape(Vs[0]); tri(Vs[0], [0, 1, 4], 'rgba(179,64,46,.18)', C.bad, 4); sideHi(Vs[0], 0, 1, C.gold, 9); text('1 shared side', xs[0], y + R + 34, 28, C.bad, 900);
    shape(Vs[1]); tri(Vs[1], [0, 1, 2], 'rgba(179,64,46,.18)', C.bad, 4); sideHi(Vs[1], 0, 1, C.gold, 9); sideHi(Vs[1], 1, 2, C.gold, 9); text('2 shared sides', xs[1], y + R + 34, 28, C.bad, 900); });
  const t3 = wt('strat3', /opposite/i), k3 = prog(t, t3 - .2, .5);
  A(k3, () => { shape(Vs[2]); tri(Vs[2], [0, 3, 5], 'rgba(242,183,5,.4)', C.ink, 4); text('no shared side', xs[2], y + R + 34, 28, C.good, 900); });
  A(prog(t, wt('strat4', /next/i) - .2, .4), () => { [0, 3, 5].forEach(i => circle(...Vs[2][i], 15, null, C.good, 5)); [1, 2, 4, 6, 7].forEach(i => circle(...Vs[2][i], 10, '#fff', C.muted, 3)); });
  A(win(t, t3 - .2, T('strat5'), .3, .3), () => S(1640, 300, pop(t, t3 - .2), () => pill('Count the opposite', 0, 0, 34, C.gold, C.ink)));
  pillAt('want = all − none', 1640, 420, t, wt('strat5', /subtract/i), 34, C.good, '#fff');
}
function solution(t) {
  const V = verts(510, 430, 230); shape(V);
  pillAt('all: C(8, 3) = 56', 510, 760, t, wt('s1', /fifty/i), 32, C.accent, '#fff');
  const t2 = wt('s2', /corner/i), t2n = wt('s2', /neighbors/i), t3 = wt('s3', /five/i), t3w = wt('s3', /six/i), t4 = wt('s4', /forty/i);
  A(win(t, t2 - .2, wt('s6', /fifty/i), .3, .3), () => {
    circle(...V[0], 20, C.accent, '#fff', 4);
    A(prog(t, t2n - .1, .3), () => { cross(...V[1], 16); cross(...V[7], 16); });
    A(prog(t, t3 - .2, .4), () => [2, 3, 4, 5, 6].forEach(i => circle(...V[i], 16, null, C.good, 5)));
    const pairs = [[2, 4], [2, 5], [2, 6], [3, 5], [3, 6], [4, 6]], kp = prog(t, t3w - .4, 2.2);
    if (kp > 0) { const p = pairs[Math.min(5, Math.floor(kp * 6))]; A(.9, () => tri(V, [0, ...p], 'rgba(242,183,5,.35)', C.ink, 4)); text(`${Math.min(6, 1 + Math.floor(kp * 6))} of 6`, 510, 430, 34, C.ink, 900); }
  });
  pillAt('8 × 6 ÷ 3 = 16 with no shared side', 510, 840, t, wt('s5', /sixteen/i), 30, C.gold, C.ink);
  A(prog(t, t4 - .1, .4) * (1 - prog(t, wt('s5', /sixteen/i) - .1, .3)), () => text('8 × 6 = 48, each counted 3 times', 510, 840, 30, C.ink, 900));
  A(prog(t, wt('s6', /forty/i) - .1, .4), () => { rr(110, 700, 800, 200, 30); ctx.fillStyle = '#fff'; ctx.fill();
    S(510, 760, pop(t, wt('s6', /forty/i) - .1), () => pill('56 − 16 = 40', 0, 0, 38, C.gold, C.ink)); });
  pillAt('40/56 = 5/7', 510, 850, t, wt('s7', /five/i), 40, C.good, '#fff');
}
function sCheck(t) {
  const V = verts(510, 440, 240); shape(V);
  const t1 = wt('chk1', /row/i), t2 = wt('chk2', /side/i), t3 = wt('chk3', /four/i);
  A(win(t, t1 - .2, t2, .3, .3), () => { tri(V, [0, 1, 2], 'rgba(242,183,5,.35)', C.ink, 4); sideHi(V, 0, 1); sideHi(V, 1, 2); });
  A(prog(t, wt('chk1', /eight/i) - .1, .4), () => text('two sides: 8', 510, 760, 32, C.ink, 900));
  A(prog(t, t2 - .2, .4), () => { sideHi(V, 4, 5, C.accent, 12); cross(...V[3], 15); cross(...V[6], 15); });
  A(prog(t, t3 - .2, .4), () => [7, 0, 1, 2].forEach(i => circle(...V[i], 16, null, C.good, 5)));
  A(prog(t, wt('chk3', /thirty/i) - .1, .4), () => text('one side: 8 × 4 = 32', 510, 810, 32, C.ink, 900));
  pillAt('8 + 32 = 40  ✓', 510, 880, t, wt('chk4', /forty/i), 36, C.good, '#fff');
}
function yourTurn(t) {
  const V = verts(510, 480, 270, 6, 0); shape(V);
  A(prog(t, wt('ans1', /every/i) - .2, .5), () => { tri(V, [0, 2, 4], 'rgba(242,183,5,.3)', C.ink, 4); tri(V, [1, 3, 5], 'rgba(107,63,196,.18)', C.accent, 4); });
  pillAt('18/20 = 9/10', 510, 860, t, wt('ans2', /tenths/i), 40, C.good, '#fff');
}
const DRAW = { hook: challenge, strat1: strategy, s1: solution, chk1: sCheck, try: yourTurn };
""")

# ---------------------------------------------------------------- 07  2010 #25
def climbs(n, steps):
    f = [1] + [0] * n
    for i in range(1, n + 1): f[i] = sum(f[i - s] for s in steps if i - s >= 0)
    return f
check(climbs(6, (1, 2, 3))[1:], [1, 2, 4, 7, 13, 24])                     # (E)
check(climbs(6, (1, 2))[6], 13); check(climbs(7, (1, 2))[1:], [1, 2, 3, 5, 8, 13, 21])
def comps(n, parts): return [c for k in range(1, n + 1) for c in __import__("itertools").product(parts, repeat=k) if sum(c) == n]
cs = comps(6, (1, 2, 3)); check((len(cs), sum(c.count(3) == 0 for c in cs), sum(c.count(3) == 1 for c in cs), sum(c.count(3) == 2 for c in cs)), (24, 13, 10, 1))
check([sum(c.count(2) == k for c in cs if 3 not in c) for k in range(4)], [1, 5, 6, 1])
bad = [1, 2, 3]; [bad.append(sum(bad[-3:])) for _ in range(3)]; check(bad[-1], 20)
video(id="amc-07", slug="climbing-stairs-one-two-or-three", year=2010, num=25, answer="E",
  title="How Many Ways Up Six Stairs?", idea="Start small and build up",
  big="don't list every climb. Count the ways to reach each stair: the last move came from 1, 2 or 3 stairs below, so each count is the sum of the three before it.",
  tags=["counting", "recursion", "patterns", "sequences", "combinatorics", "problem solving"],
  lines=[("hook", "Jo climbs six stairs, taking one, two, or three at a time. How many different ways can Jo do it?"),
         ("q1", "This one is from the twenty ten A M C eight. Every day at school, Jo climbs a flight of six stairs."),
         ("q2", "Jo can take the stairs one, two, or three at a time. For example, three, then one, then two."),
         ("q3", "In how many ways can Jo climb the stairs? The choices run from thirteen up to twenty four."),
         ("strat1", "Now, before we calculate anything, let's think. What makes this problem hard?"),
         ("strat2", "Listing every possible climb by hand is risky. It's easy to miss one, or to count one twice."),
         ("strat3", "So let's change the question. Start small. How many ways are there to reach each stair?"),
         ("strat4", "Here's the key. To land on a stair, Jo's last move came from one, two, or three stairs below. So add those three counts."),
         ("strat5", "Every count comes from the three counts before it. We build up, stair by stair, all the way to stair six."),
         ("s1", "Okay, step one. To reach stair one, there's one way. To reach stair two, there are two ways."),
         ("s2", "For stair three, there are four ways: one at a time, one and two, two and one, or all three at once."),
         ("s3", "Next, step two. Stair four adds the three counts below it. One plus two plus four is seven."),
         ("s4", "Stair five is two plus four plus seven, which is thirteen."),
         ("s5", "Then, step three. Stair six is four plus seven plus thirteen, which is twenty four."),
         ("s6", "So Jo can climb the stairs in twenty four ways. Answer E."),
         ("chk1", "Now, let's check another way. Sort the climbs by how many three stair jumps they use."),
         ("chk2", "Now, take climbs with no threes. Zero, one, two, or three twos give one, five, six, and one ways. That's thirteen."),
         ("chk3", "Now count the climbs with exactly one three. The rest give ten ways. And with two threes, there's just one way."),
         ("chk4", "Thirteen plus ten plus one is twenty four. Same answer!"),
         ("m1", "A common mistake: forgetting that Jo can take all three stairs at once. Then stair three has three ways, and you end at twenty."),
         ("m2", "Another trap: adding only the last two counts. That works for steps of one or two, and gives thirteen, answer A."),
         ("try", "Now, your turn. A frog hops up seven steps, one or two steps at a time."),
         ("try2", "Now, in how many different ways can the frog reach the top?"),
         ("pause", "Pause the video now and try it yourself!"),
         ("ans1", "Okay, now each count is the sum of the two before it: one, two, three, five, eight, thirteen."),
         ("ans2", "So, the seventh step has eight plus thirteen, which is twenty one ways."),
         ("recap", "Let's recap. When counting gets big, start small. Find how each step builds from the ones before it."),
         ("cta", CTA_LINE)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[
              dict(at="hook", word="ways", kind="note", text="Six stairs, 1, 2 or 3 at a time: how many ways?"),
              dict(at="q1", word="six", kind="bullet", text="A flight of 6 stairs"),
              dict(at="q2", word="one", kind="bullet", text="Jo takes 1, 2 or 3 stairs at a time"),
              dict(at="q2", word="example", kind="bullet", text="Example: 3, then 1, then 2"),
              dict(at="q3", word="choices", kind="note", text="(A) 13  (B) 18  (C) 20  (D) 22  (E) 24")]),
          dict(from_="strat1", section="STRATEGY", head="Don't list every climb. Start small.", wide=True, items=[
              dict(at="strat2", kind="warn", text="✗ Slow way: list every climb (easy to miss or repeat one)"),
              dict(at="strat4", word="below", kind="good", text="The last move came from 1, 2 or 3 stairs below"),
              dict(at="strat5", word="three", kind="good", text="Each count = the sum of the three before it")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Build up one stair at a time", items=[
              dict(at="s1", word="two", n=1, text="Stair 1: 1 way · stair 2: 2 ways"),
              dict(at="s2", word="four", text="Stair 3: 4 ways (1+1+1, 1+2, 2+1, 3)"),
              dict(at="s3", word="seven", text="Stair 4: 1 + 2 + 4 = 7"),
              dict(at="s4", word="thirteen", text="Stair 5: 2 + 4 + 7 = 13"),
              dict(at="s5", word="twenty", kind="good", text="Stair 6: 4 + 7 + 13 = 24"),
              dict(at="s6", word="Answer", kind="answer", text="(E) 24 ways")]),
          dict(from_="chk1", section="CHECK ANOTHER WAY", head="Sort by the number of 3-jumps", items=[
              dict(at="chk2", word="thirteen", text="No 3s: 1 + 5 + 6 + 1 = 13"),
              dict(at="chk3", word="ten", text="One 3: 10 ways"),
              dict(at="chk3", word="just", text="Two 3s: 1 way"),
              dict(at="chk4", word="Same", kind="good", text="13 + 10 + 1 = 24  ✓")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[
              dict(at="m1", word="twenty", kind="warn", text="✗ Forgot the jump of 3 at stair 3: 1, 2, 3, 6, 11, 20"),
              dict(at="m2", word="thirteen", kind="warn", text="✗ Added only the last two: 1, 2, 3, 5, 8, 13")]),
          dict(from_="try", section="YOUR TURN", pause=True, items=[
              dict(at="try", word="frog", kind="bullet", text="A frog hops up 7 steps, 1 or 2 at a time"),
              dict(at="try2", word="ways", kind="bullet", text="How many ways to reach the top?"),
              dict(at="ans1", word="thirteen", text="1, 2, 3, 5, 8, 13, …"),
              dict(at="ans2", word="twenty", kind="answer", text="8 + 13 = 21 ways")]),
          dict(from_="recap", section="RECAP", items=[
              dict(at="recap", word="small", kind="good", text="Counting gets big? Start small."),
              dict(at="recap", word="builds", kind="note", text="Find how each step builds from the ones before it.")])],
  sfx=[("strat3", "small", "pop"), ("strat4", "below", "whoosh")],
  js=r"""
/* stairs rising to the right: stair k has its tread at (sx(k), sy(k)) */
function stairs(x0, y0, n, w, h, hi = -1) {
  const pts = [[x0, y0]]; for (let k = 1; k <= n; k++) { pts.push([x0 + (k - 1) * w, y0 - k * h]); pts.push([x0 + k * w, y0 - k * h]); }
  pts.push([x0 + n * w, y0]); poly(pts, '#efe9fb', C.ink, 4);
  for (let k = 1; k <= n; k++) { if (k === hi) { rr(x0 + (k - 1) * w + 4, y0 - k * h - 10, w - 8, 14, 6); ctx.fillStyle = C.gold; ctx.fill(); } }
  return { sx: k => x0 + (k - .5) * w, sy: k => y0 - k * h };
}
function hop(P, a, b, k, col = C.accent) { if (k <= 0) return; const x1 = P.sx(a), y1 = P.sy(a) - 14, x2 = P.sx(b), y2 = P.sy(b) - 14, top = Math.min(y1, y2) - 60 - 18 * (b - a);
  const N = 30, m = Math.ceil(N * clamp(k)), pts = []; for (let i = 0; i <= m; i++) { const u = i / N; pts.push([lerp(x1, x2, u), (1 - u) * (1 - u) * y1 + 2 * u * (1 - u) * top + u * u * y2]); }
  line(pts, 5, col); if (k >= 1) arrowHead(x2, y2, Math.atan2(y2 - pts[N - 1][1], x2 - pts[N - 1][0]), 16, col); }
function countAt(P, k, s, t, t0, col = C.accent) { A(prog(t, t0 - .1, .3), () => S(P.sx(k), P.sy(k) - 44, pop(t, t0 - .1), () => pill(s, 0, 0, 32, col, '#fff'))); }
function challenge(t) {
  const P = stairs(130, 830, 6, 125, 95);
  text('start', 100, 870, 26, C.muted, 800); text('top', P.sx(6), P.sy(6) - 30, 26, C.muted, 800);
  const te = wt('q2', /example/i);
  hop({ sx: k => k === 0 ? 70 : P.sx(k), sy: k => k === 0 ? 830 : P.sy(k) }, 0, 3, prog(t, te + .3, .6));
  hop(P, 3, 4, prog(t, te + 1.1, .5)); hop(P, 4, 6, prog(t, te + 1.8, .6));
  pillAt('how many ways?', 330, 260, t, wt('q3', /ways/i), 36, C.bad, '#fff');
}
function strategy(t) {
  const list = ['1+1+1+1+1+1', '1+1+1+1+2', '1+1+1+2+1', '1+1+2+1+1', '1+2+1+1+1', '2+1+1+1+1', '1+1+2+2', '3+1+2', '2+2+2', '3+3', '1+2+3', '…?'];
  const a2 = win(t, T('strat2'), T('strat3') + .3, .3, .4), k2 = prog(t, T('strat2'), 2.6);
  A(a2, () => list.forEach((s, i) => A(prog(k2, i / 12, .1), () => text(s, 140 + (i % 4) * 300, 250 + Math.floor(i / 4) * 80, 34, i === 11 ? C.bad : C.muted, 900, 'left'))));
  const k3 = prog(t, wt('strat3', /small/i) - .3, .5);
  A(k3, () => { const P = stairs(560, 590, 6, 115, 48, 5);
    const t4 = wt('strat4', /one/i), t5 = wt('strat4', /add/i);
    [2, 3, 4].forEach((a, i) => hop(P, a, 5, prog(t, t4 - .2 + i * .35, .5), [C.good, C.accent, C.gold][i]));
    A(prog(t, t5, .4), () => { text('ways(5) =', 1580, 250, 34, C.ink, 900); text('ways(4) + ways(3) + ways(2)', 1580, 300, 30, C.ink, 900); }); });
  A(win(t, wt('strat3', /small/i) - .3, T('strat4'), .3, .3), () => S(1580, 330, pop(t, wt('strat3', /small/i) - .3), () => pill('Start small', 0, 0, 50, C.gold, C.ink)));
  pillAt('each = sum of the three before', 1580, 430, t, wt('strat5', /three/i), 30, C.good, '#fff');
}
function solution(t) {
  const P = stairs(130, 860, 6, 125, 95);
  countAt(P, 1, '1', t, wt('s1', /one/i, 1)); countAt(P, 2, '2', t, wt('s1', /two/i, 1)); countAt(P, 3, '4', t, wt('s2', /four/i));
  countAt(P, 4, '7', t, wt('s3', /seven/i)); countAt(P, 5, '13', t, wt('s4', /thirteen/i)); countAt(P, 6, '24', t, wt('s5', /twenty/i), C.good);
  const sums = [[4, 's3', /One/i], [5, 's4', /two/i], [6, 's5', /four/i]];
  sums.forEach(([k, id, rx], j) => { const t0 = wt(id, rx); const nxt = j < 2 ? T(sums[j + 1][1]) : T('s6');
    A(win(t, t0 - .2, nxt, .3, .3), () => [1, 2, 3].forEach(d => hop(P, k - d, k, prog(t, t0 - .2 + d * .25, .5), [C.good, C.accent, C.gold][d - 1]))); });
  pillAt('24 ways', 330, 260, t, wt('s6', /twenty/i), 42, C.good, '#fff');
}
function sCheck(t) {
  const cols = [['no 3s', '13', wt('chk2', /thirteen/i), C.accent], ['one 3', '10', wt('chk3', /ten/i), C.gold], ['two 3s', '1', wt('chk3', /just/i), C.good]];
  textAt('1 + 5 + 6 + 1  (by number of 2s)', 510, 260, t, wt('chk2', /twos/i), 30, C.muted, 800);
  cols.forEach(([lab, n, t0, col], i) => { const x = 220 + i * 290;
    A(prog(t, t0 - .2, .4), () => { rr(x - 120, 360, 240, 260, 26); ctx.fillStyle = '#fff'; ctx.fill(); ctx.strokeStyle = col; ctx.lineWidth = 5; ctx.stroke();
      text(lab, x, 410, 34, C.ink, 900); S(x, 520, pop(t, t0 - .2), () => text(n, 0, 0, 90, col, 900)); });
    if (i < 2) textAt('+', x + 145, 490, t, cols[i + 1][2], 60, C.ink, 900); });
  textAt('3 + 1 + 1 + 1 → 4 orders  ·  3 + 1 + 2 → 6 orders', 510, 680, t, wt('chk3', /ten/i), 26, C.muted, 800);
  pillAt('13 + 10 + 1 = 24  ✓', 510, 800, t, wt('chk4', /twenty/i), 40, C.good, '#fff');
}
function yourTurn(t) {
  const P = stairs(110, 860, 7, 110, 80);
  text('start', 90, 900, 24, C.muted, 800);
  A(prog(t, wt('try', /frog/i) - .2, .4), () => { circle(70, 836, 22, '#4caf50', '#2e7d32', 3); dot(63, 830, 4, '#fff'); dot(77, 830, 4, '#fff'); });
  pillAt('ways = ?', P.sx(7), P.sy(7) - 44, t, wt('try2', /ways/i), 30, C.bad, '#fff');
  const v = [1, 2, 3, 5, 8, 13]; v.forEach((n, i) => countAt(P, i + 1, String(n), t, T('ans1') + .6 + i * .45));
  A(prog(t, wt('ans2', /twenty/i) - .1, .3), () => { rr(P.sx(7) - 110, P.sy(7) - 84, 220, 80, 20); ctx.fillStyle = '#fff'; ctx.fill(); });
  countAt(P, 7, '21', t, wt('ans2', /twenty/i), C.good);
}
const DRAW = { hook: challenge, strat1: strategy, s1: solution, chk1: sCheck, try: yourTurn };
""")

# ---------------------------------------------------------------- 08  2011 #22
check(pow(7, 2011, 100), 43); check([pow(7, k, 100) for k in range(1, 6)], [7, 49, 43, 1, 7]); check(divmod(2011, 4), (502, 3))
check(len(str(7 ** 2011)), 1700); check(7 ** 7, 823543)
check([pow(43, k, 100) for k in range(1, 6)], [43, 49, 7, 1, 43]); check((2027 % 4, pow(43, 2027, 100) // 10), (3, 0))
video(id="amc-08", slug="tens-digit-of-seven-to-the-2011", year=2011, num=22, answer="D",
  title="The Tens Digit of 7 to the 2011th Power", idea="The last two digits repeat",
  big="you never need the whole number. Keep only the last two digits: 07, 49, 43, 01, then they repeat. 2011 leaves remainder 3 when divided by 4, so it ends in 43.",
  tags=["number theory", "exponents", "powers", "cycles", "patterns", "last two digits"],
  lines=[("hook", "Seven to the power two thousand eleven has seventeen hundred digits. Can you find its tens digit without writing it out?"),
         ("q1", "This one is from the twenty eleven A M C eight. What is the tens digit of seven to the power two thousand eleven?"),
         ("q2", "The choices are zero, one, three, four, or seven."),
         ("strat1", "Now, before we calculate anything, let's think. What makes this problem hard?"),
         ("strat2", "That number is far too big to write out. Multiplying by seven two thousand times is out of the question."),
         ("strat3", "So let's change the question. The tens digit only depends on the last two digits. Do those repeat?"),
         ("strat4", "Multiply by seven, but keep only the last two digits each time: zero seven, forty nine, forty three, zero one."),
         ("strat5", "Then it's back to zero seven. The last two digits go around in a cycle of four."),
         ("s1", "Okay, step one. Seven to the first ends in zero seven. Seven squared is forty nine."),
         ("s2", "And seven cubed is three hundred forty three, ending in forty three. Times seven again ends in zero one."),
         ("s3", "Next, step two. Zero one times seven is zero seven again, so the cycle has length four."),
         ("s4", "Then, step three. Divide the power by four. Two thousand eleven is four times five hundred two, plus three."),
         ("s5", "Remainder three puts us on the third spot in the cycle, which is forty three."),
         ("s6", "So seven to the power two thousand eleven ends in forty three. The tens digit is four. Answer D."),
         ("chk1", "Now, let's check the cycle on a power we can multiply out: seven to the seventh."),
         ("chk2", "Seven divided by four leaves three, so the cycle says it should end in forty three."),
         ("chk3", "Multiplying it out, seven to the seventh is eight hundred twenty three thousand, five hundred forty three."),
         ("chk4", "It ends in forty three, just like the cycle predicted. It checks out!"),
         ("m1", "A common mistake: using the cycle of last digits, seven, nine, three, one. That finds the units digit, three, which is answer C."),
         ("m2", "Another trap: landing on the wrong spot. Remainder three is the third spot, forty three, not the fourth spot, zero one."),
         ("try", "Now, your turn. Take forty three to the power two thousand twenty seven. What is its tens digit?"),
         ("try2", "Now, find the cycle of the last two digits first."),
         ("pause", "Pause the video now and try it yourself!"),
         ("ans1", "Okay, the last two digits go forty three, forty nine, zero seven, zero one, then repeat. That's a cycle of four."),
         ("ans2", "Two thousand twenty seven leaves remainder three, so it ends in zero seven. The tens digit is zero."),
         ("recap", "Let's recap. When a power is too big to compute, keep only the digits you need, and look for a cycle."),
         ("cta", CTA_LINE)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[
              dict(at="hook", word="tens", kind="note", text="A 1700-digit number: what is its tens digit?"),
              dict(at="q1", word="tens", kind="bullet", text="The tens digit of 7²⁰¹¹"),
              dict(at="q2", word="choices", kind="note", text="(A) 0  (B) 1  (C) 3  (D) 4  (E) 7")]),
          dict(from_="strat1", section="STRATEGY", head="Don't compute it. Keep the last two digits.", wide=True, items=[
              dict(at="strat2", kind="warn", text="✗ Slow way: multiply by 7 two thousand times"),
              dict(at="strat3", word="repeat", kind="good", text="Only the last two digits matter"),
              dict(at="strat5", word="cycle", kind="good", text="07 → 49 → 43 → 01 → 07 …  a cycle of 4")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Find the cycle, then the spot", items=[
              dict(at="s1", word="forty", text="7¹ → 07,  7² → 49"),
              dict(at="s2", word="one", text="7³ = 343 → 43,  7⁴ → 01"),
              dict(at="s3", word="four", text="Then 07 again: cycle length 4"),
              dict(at="s4", word="three", text="2011 = 4 × 502 + 3"),
              dict(at="s5", word="forty", kind="good", text="Spot 3 in the cycle: 43"),
              dict(at="s6", word="Answer", kind="answer", text="(D) 4")]),
          dict(from_="chk1", section="CHECK ANOTHER WAY", head="Test the cycle on 7⁷", items=[
              dict(at="chk2", word="three", n=1, text="7 = 4 × 1 + 3, so the cycle says 43"),
              dict(at="chk3", word="hundred", text="7⁷ = 823,543"),
              dict(at="chk4", word="checks", kind="good", text="Ends in 43, as predicted  ✓")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[
              dict(at="m1", word="units", kind="warn", text="✗ Last-digit cycle 7, 9, 3, 1 → finds the units digit 3, answer (C)"),
              dict(at="m2", word="spot", kind="warn", text="✗ Remainder 3 is spot 3 (43), not spot 4 (01)")]),
          dict(from_="try", section="YOUR TURN", pause=True, items=[
              dict(at="try", word="tens", kind="bullet", text="The tens digit of 43²⁰²⁷"),
              dict(at="try2", word="cycle", kind="bullet", text="Find the last-two-digit cycle first"),
              dict(at="ans1", word="cycle", text="43 → 49 → 07 → 01 → 43 …"),
              dict(at="ans2", word="zero", n=1, kind="answer", text="2027 = 4 × 506 + 3 → 07: tens digit 0")]),
          dict(from_="recap", section="RECAP", items=[
              dict(at="recap", word="cycle", kind="good", text="Too big to compute? Keep only the digits you need."),
              dict(at="recap", word="cycle", kind="note", text="Then look for a cycle.")])],
  sfx=[("strat3", "repeat", "pop"), ("strat5", "cycle", "whoosh")],
  js=r"""
/* a cycle of last-two-digit values on a circle, with ×k arrows between them */
function wheel(cx, cy, R, vals, shown, mult, hi = -1, pw = 34) {
  const n = vals.length, P = i => { const a = -Math.PI / 2 + i * PI2 / n; return [cx + R * Math.cos(a), cy + R * Math.sin(a)]; };
  for (let i = 0; i < n; i++) { const k = clamp(shown - i); if (k <= 0) continue;
    if (i > 0 || shown >= n + .5) { const j = i === 0 ? n - 1 : i - 1, a0 = -Math.PI / 2 + j * PI2 / n + .32, a1 = -Math.PI / 2 + (j + 1) * PI2 / n - .32;
      const kk = i === 0 ? clamp(shown - n) : k, pts = []; for (let s = 0; s <= 20; s++) { const a = lerp(a0, a1, s / 20 * kk); pts.push([cx + R * Math.cos(a), cy + R * Math.sin(a)]); }
      line(pts, 5, C.muted); if (kk >= 1) { const a = a1; arrowHead(cx + R * Math.cos(a), cy + R * Math.sin(a), a + Math.PI / 2, 16, C.muted); }
      const am = (a0 + a1) / 2; A(kk, () => text(mult, cx + (R + 46) * Math.cos(am), cy + (R + 46) * Math.sin(am), 24, C.muted, 800)); }
    const [x, y] = P(i); S(x, y, backOut(k), () => { circle(0, 0, pw + 14, i === hi ? C.gold : '#fff', i === hi ? C.ink : C.accent, 5); text(vals[i], 0, 2, pw, C.ink, 900); }); }
  return P;
}
function challenge(t) {
  S(510, 330, pop(t, T('hook')), () => { text('7', -40, 20, 150, C.accent, 900); text('2011', 85, -55, 64, C.accent, 900); });
  const k = prog(t, wt('hook', /digits/i) - .3, 1.6);
  A(k, () => { ctx.save(); rr(110, 470, 800, 120, 20); ctx.clip(); const s = '7 1 4 8 9 2 0 3 5 6 0 1 9 8 7 3 4 2 6 5 1 0 9 8 3 7 2 4 6 1 5 8 9 0 3 '.repeat(3);
    text(s, 910 - 2000 * easeOut(k), 530, 40, C.muted, 800, 'left'); ctx.restore(); rr(110, 470, 800, 120, 20); ctx.strokeStyle = C.soft; ctx.lineWidth = 4; ctx.stroke();
    text('… 1700 digits …', 510, 640, 30, C.muted, 800); });
  A(prog(t, wt('q1', /tens/i) - .2, .4), () => { rr(600, 700, 260, 110, 18); ctx.fillStyle = '#fff'; ctx.fill(); ctx.strokeStyle = C.ink; ctx.lineWidth = 3; ctx.stroke();
    text('…  ?  ?', 730, 755, 56, C.ink, 900); line([[766, 830], [766, 880]], 4, C.bad); arrowHead(766, 828, -Math.PI / 2, 16, C.bad); text('tens digit', 766, 905, 28, C.bad, 900); });
}
function strategy(t) {
  A(win(t, T('strat2'), T('strat3') + .3, .3, .4), () => { text('7 × 7 × 7 × 7 × 7 × 7 × 7 × …', 960, 300, 50, C.bad, 900); text('2011 sevens: far too many', 960, 380, 36, C.muted, 800); });
  A(win(t, wt('strat3', /tens/i) - .2, T('strat4') + .3, .3, .3), () => S(960, 330, pop(t, wt('strat3', /tens/i) - .2), () => pill('Only the last two digits matter', 0, 0, 48, C.gold, C.ink)));
  const t4 = T('strat4') + 1.6, shown = 4.6 * prog(t, t4, 4.0);
  if (t > T('strat4')) wheel(700, 400, 150, ['07', '49', '43', '01'], shown, '×7');
  A(prog(t, T('strat4'), .4), () => { text('keep only', 250, 370, 30, C.muted, 800); text('the last two digits', 250, 415, 30, C.muted, 800); });
  pillAt('cycle of 4', 1300, 330, t, wt('strat5', /cycle/i), 44, C.good, '#fff');
  textAt('07 → 49 → 43 → 01 → 07 → …', 1300, 450, t, wt('strat5', /back/i), 40, C.ink, 900);
}
function solution(t) {
  const rows = [['7¹', '07', wt('s1', /seven/i, 1)], ['7²', '49', wt('s1', /forty/i)], ['7³', '343 → 43', wt('s2', /forty/i)], ['7⁴', '…01', wt('s2', /one/i)], ['7⁵', '…07', wt('s3', /seven/i, 1)]];
  rows.forEach(([a, b, t0], i) => A(prog(t, t0 - .2, .4), () => { text(a, 180, 240 + i * 74, 40, C.accent, 900, 'left'); text(b, 330, 240 + i * 74, 40, i === 4 ? C.good : C.ink, 900, 'left'); }));
  A(prog(t, wt('s3', /four/i) - .2, .5), () => { line([[640, 240], [680, 240], [680, 536], [640, 536]], 4, C.good); text('repeats', 770, 388, 30, C.good, 900); });
  textAt('2011 = 4 × 502 + 3', 510, 660, t, wt('s4', /four/i, 1), 40, C.ink, 900);
  A(prog(t, wt('s5', /third/i) - .2, .5), () => { rr(150, 342, 460, 60, 14); ctx.strokeStyle = C.gold; ctx.lineWidth = 6; ctx.stroke(); text('remainder 3  →  spot 3 in the cycle', 510, 730, 32, C.gold, 900); });
  pillAt('7²⁰¹¹ ends in …43  →  tens digit 4', 510, 840, t, wt('s6', /four/i), 34, C.good, '#fff');
}
function sCheck(t) {
  const P = wheel(510, 430, 160, ['07', '49', '43', '01'], 4.6, '×7', t > wt('chk2', /forty/i) ? 2 : -1);
  textAt('7 = 4 × 1 + 3  →  spot 3', 510, 690, t, wt('chk2', /three/i, 1), 34, C.ink, 900);
  textAt('7⁷ = 823,543', 510, 780, t, wt('chk3', /hundred/i), 48, C.accent, 900);
  pillAt('ends in 43  ✓', 510, 870, t, wt('chk4', /forty/i), 38, C.good, '#fff');
}
function yourTurn(t) {
  S(510, 300, pop(t, wt('try', /forty/i) - .2), () => { text('43', -50, 20, 120, C.accent, 900); text('2027', 95, -45, 56, C.accent, 900); });
  const shown = 4.6 * prog(t, wt('ans1', /forty/i) - .2, 3.2);
  if (shown > 0) wheel(510, 600, 150, ['43', '49', '07', '01'], shown, '×43', t > wt('ans2', /zero/i) ? 2 : -1);
  pillAt('2027 = 4 × 506 + 3  →  …07  →  0', 510, 880, t, wt('ans2', /zero/i, 1), 32, C.good, '#fff');
}
const DRAW = { hook: challenge, strat1: strategy, s1: solution, chk1: sCheck, try: yourTurn };
""")

# ---------------------------------------------------------------- 09  2011 #24
def isprime(n): return n > 1 and all(n % p for p in range(2, int(n ** .5) + 1))
check(sum(1 for p in range(2, 10001 // 2 + 1) if isprime(p) and isprime(10001 - p)), 0)    # (A)
check((9999 == 9 * 1111, sum(map(int, "9999"))), (True, 36)); check(sum(isprime(p) for p in range(2, 10001)), 1229)
check((isprime(2027), sum(1 for p in range(2, 2029 // 2 + 1) if isprime(p) and isprime(2029 - p))), (True, 1))
check([(a, 11 - a) for a in range(2, 6)], [(2, 9), (3, 8), (4, 7), (5, 6)]); check(isprime(13 - 2), True)
video(id="amc-09", slug="ten-thousand-one-as-two-primes", year=2011, num=24, answer="A",
  title="Can 10001 Be Two Primes?", idea="Check odd and even first",
  big="10001 is odd, and an odd number is always odd + even. The only even prime is 2, so the split would have to be 2 + 9999, and 9999 = 9 × 1111 isn't prime.",
  tags=["number theory", "prime numbers", "parity", "odd and even", "divisibility", "problem solving"],
  lines=[("hook", "Here's a number: ten thousand and one. Can it be split into two prime numbers? There are over a thousand primes to try."),
         ("q1", "This one is from the twenty eleven A M C eight."),
         ("q2", "In how many ways can the number ten thousand and one be written as the sum of two primes?"),
         ("q3", "The choices are zero, one, two, three, or four."),
         ("strat1", "Now, before we calculate anything, let's think. What makes this problem hard?"),
         ("strat2", "There are more than a thousand primes below ten thousand. Testing every pair would take forever."),
         ("strat3", "So let's change the question. Before asking which primes, ask a simpler question: odd or even?"),
         ("strat4", "Look at ten thousand and one. It's odd, and an odd number is always an odd plus an even, never two odds or two evens."),
         ("strat5", "And there's only one even prime, the number two. So one of the two primes must be two."),
         ("s1", "Okay, step one. Ten thousand and one is odd, so one of the two numbers must be even."),
         ("s2", "Next, step two. The only even prime is two. Every bigger even number divides by two, so it isn't prime."),
         ("s3", "So the other number must be ten thousand and one, minus two. That's nine thousand nine hundred ninety nine."),
         ("s4", "Then, step three. Is that prime? Its digits add up to thirty six, so it divides by nine."),
         ("s5", "Indeed, nine thousand nine hundred ninety nine is nine times eleven hundred eleven. It's not prime."),
         ("s6", "So there are zero ways. Answer A."),
         ("chk1", "Now, let's check the odd and even idea on a small number, like eleven."),
         ("chk2", "Eleven splits as two plus nine, three plus eight, four plus seven, or five plus six. Each has one odd, one even."),
         ("chk3", "Only two plus nine uses the even prime, and nine isn't prime. So eleven can't be two primes either."),
         ("chk4", "But thirteen is two plus eleven, and both are prime. The same quick test finds that right away."),
         ("m1", "A common mistake: thinking any big number splits into two primes. That's a famous guess about even numbers, not odd ones."),
         ("m2", "Another trap: calling nine thousand nine hundred ninety nine prime because it looks unusual. Always test small divisors like three and nine."),
         ("try", "Now, your turn. In how many ways can two thousand twenty nine be written as the sum of two primes?"),
         ("try2", "Now, you may use this fact: two thousand twenty seven is a prime number."),
         ("pause", "Pause the video now and try it yourself!"),
         ("ans1", "Okay, two thousand twenty nine is odd, so one prime must be two. The other is two thousand twenty seven."),
         ("ans2", "That one is prime, so there's exactly one way."),
         ("recap", "Let's recap. Before testing lots of cases, check odd and even. Parity can rule out almost everything at once."),
         ("cta", CTA_LINE)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[
              dict(at="hook", word="prime", kind="note", text="10001 = prime + prime?"),
              dict(at="q2", word="ways", kind="bullet", text="In how many ways can 10001 be written as a sum of two primes?"),
              dict(at="q3", word="choices", kind="note", text="(A) 0  (B) 1  (C) 2  (D) 3  (E) 4")]),
          dict(from_="strat1", section="STRATEGY", head="Don't test pairs. Check odd and even.", wide=True, items=[
              dict(at="strat2", kind="warn", text="✗ Slow way: test pairs from over 1000 primes"),
              dict(at="strat4", word="odd", kind="good", text="Odd = odd + even, always"),
              dict(at="strat5", word="two", n=1, kind="good", text="The only even prime is 2, so one prime must be 2")]),
          dict(from_="s1", section="WORKED SOLUTION", head="One prime must be 2", items=[
              dict(at="s1", word="even", text="10001 is odd → one part is even"),
              dict(at="s2", word="two", text="The only even prime is 2"),
              dict(at="s3", word="ninety", text="So 10001 = 2 + 9999"),
              dict(at="s4", word="nine", n=1, text="Digit sum 36 → divisible by 9"),
              dict(at="s5", word="prime", kind="good", text="9999 = 9 × 1111, not prime"),
              dict(at="s6", word="Answer", kind="answer", text="(A) 0 ways")]),
          dict(from_="chk1", section="CHECK ANOTHER WAY", head="Try the idea on small numbers", items=[
              dict(at="chk2", word="six", text="11 = 2+9 = 3+8 = 4+7 = 5+6: one odd, one even each"),
              dict(at="chk3", word="either", text="Only 2 + 9 uses the even prime, and 9 isn't prime"),
              dict(at="chk4", word="eleven", kind="good", text="13 = 2 + 11 works: the test finds it at once  ✓")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[
              dict(at="m1", word="famous", kind="warn", text="✗ “Big numbers always split into two primes”: that guess is about even numbers"),
              dict(at="m2", word="nine", n=1, kind="warn", text="✗ 9999 looks prime? Test 3 and 9 first")]),
          dict(from_="try", section="YOUR TURN", pause=True, items=[
              dict(at="try", word="ways", kind="bullet", text="2029 = prime + prime: how many ways?"),
              dict(at="try2", word="prime", kind="bullet", text="Fact: 2027 is prime"),
              dict(at="ans1", word="two", n=1, text="2029 is odd → 2 + 2027"),
              dict(at="ans2", word="exactly", kind="answer", text="Exactly 1 way")]),
          dict(from_="recap", section="RECAP", items=[
              dict(at="recap", word="even", kind="good", text="Before testing cases, check odd and even."),
              dict(at="recap", word="everything", kind="note", text="Parity can rule out almost everything at once.")])],
  sfx=[("strat3", "odd", "pop"), ("strat5", "two", "whoosh")],
  js=r"""
/* a number as a row of dot pairs: an odd number has one dot left over */
function pairs(x, y, n, col, r = 11, k = 1) { for (let i = 0; i < n; i++) { const px = x + Math.floor(i / 2) * 30, py = y + (i % 2) * 30; A(clamp(k * n - i), () => circle(px, py, r, col)); }
  if (n % 2) A(clamp(k * n - n + 1), () => circle(x + Math.floor((n - 1) / 2) * 30, y, r + 6, null, C.bad, 4)); }
function eq(s, x, y, size, col = C.ink) { text(s, x, y, size, col, 900); }
function challenge(t) {
  S(510, 330, pop(t, T('hook')), () => eq('10001 = ? + ?', 0, 0, 84, C.ink));
  textAt('prime + prime', 510, 420, t, wt('hook', /prime/i), 34, C.accent, 900);
  const k = prog(t, wt('hook', /thousand/i, 1) - .2, 2.4), P = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97, 101, 103, 107, 109, 113, 127, 131, 137, 139, 149, 151];
  A(k, () => P.forEach((p, i) => A(prog(k, i / 36, .06), () => text(String(p), 150 + (i % 9) * 90, 520 + Math.floor(i / 9) * 60, 30, C.muted, 800))));
  A(k, () => text('… 1229 primes below 10001', 510, 790, 30, C.muted, 800));
  pillAt('how many ways?', 510, 880, t, wt('q2', /ways/i), 36, C.bad, '#fff');
}
function strategy(t) {
  A(win(t, T('strat2'), T('strat3') + .3, .3, .4), () => { for (let i = 0; i < 6; i++) for (let j = 0; j < 4; j++) text(`${[3, 7, 13, 29, 101, 977][i]} + ${[9998, 9994, 9988, 9972][j]}?`, 200 + i * 290, 250 + j * 80, 30, C.bad, 800); });
  A(win(t, wt('strat3', /odd/i) - .3, T('strat4') + .2, .3, .3), () => S(960, 360, pop(t, wt('strat3', /odd/i) - .3), () => pill('odd or even?', 0, 0, 60, C.gold, C.ink)));
  const t4 = T('strat4');
  A(prog(t, t4, .4), () => { text('odd', 260, 250, 34, C.bad, 900); pairs(220, 290, 7, C.accent, 11, prog(t, t4, .8)); text('+', 420, 305, 50, C.ink, 900);
    text('even', 560, 250, 34, C.good, 900); pairs(520, 290, 6, C.accent, 11, prog(t, t4 + .4, .8)); text('=', 700, 305, 50, C.ink, 900);
    text('odd', 860, 250, 34, C.bad, 900); pairs(780, 290, 13, C.accent, 11, prog(t, t4 + .9, .8)); });
  A(prog(t, wt('strat4', /never/i) - .2, .4), () => { text('odd + odd = even   ·   even + even = even', 560, 460, 34, C.muted, 800); });
  pillAt('one prime must be 2', 1480, 330, t, wt('strat5', /two/i, 1), 44, C.good, '#fff');
}
function solution(t) {
  textAt('10001 is odd → one part is even', 510, 240, t, wt('s1', /even/i), 34, C.ink, 900);
  textAt('the only even prime: 2', 510, 320, t, wt('s2', /two/i), 34, C.accent, 900);
  A(prog(t, wt('s3', /ninety/i) - .2, .5), () => S(510, 430, pop(t, wt('s3', /ninety/i) - .2), () => eq('10001 = 2 + 9999', 0, 0, 58)));
  textAt('9 + 9 + 9 + 9 = 36  →  divisible by 9', 510, 540, t, wt('s4', /thirty/i), 32, C.ink, 800);
  A(prog(t, wt('s5', /times/i) - .2, .5), () => { eq('9999 = 9 × 1111', 510, 630, 48, C.bad); });
  A(prog(t, wt('s5', /prime/i) - .2, .4), () => S(510, 700, pop(t, wt('s5', /prime/i) - .2), () => pill('not prime', 0, 0, 30, C.bad, '#fff')));
  pillAt('0 ways', 510, 810, t, wt('s6', /zero/i), 48, C.good, '#fff');
}
function sCheck(t) {
  const sp = [['2 + 9', wt('chk2', /two/i)], ['3 + 8', wt('chk2', /three/i)], ['4 + 7', wt('chk2', /four/i)], ['5 + 6', wt('chk2', /five/i)]];
  eq('11 =', 200, 250, 50, C.ink);
  sp.forEach(([s, t0], i) => A(prog(t, t0 - .2, .4), () => { const x = 330 + i * 150; text(s, x, 250, 40, C.ink, 900); text('odd+even', x, 300, 20, C.muted, 800); }));
  A(prog(t, wt('chk3', /Only/i) - .2, .4), () => { rr(275, 210, 110, 80, 16); ctx.strokeStyle = C.gold; ctx.lineWidth = 5; ctx.stroke(); text('9 = 3 × 3, not prime', 330, 380, 30, C.bad, 900); });
  A(prog(t, wt('chk4', /thirteen/i) - .2, .5), () => { eq('13 = 2 + 11', 510, 540, 60, C.good); text('both prime', 510, 610, 32, C.good, 900); });
  pillAt('the parity test finds it at once  ✓', 510, 760, t, wt('chk4', /right/i), 34, C.good, '#fff');
}
function yourTurn(t) {
  S(510, 330, pop(t, wt('try', /twenty/i) - .2), () => eq('2029 = ? + ?', 0, 0, 80, C.ink));
  textAt('fact: 2027 is prime', 510, 460, t, wt('try2', /fact/i), 34, C.muted, 800);
  A(prog(t, wt('ans1', /two/i, 1) - .2, .5), () => { rr(110, 540, 800, 120, 24); ctx.fillStyle = '#fff'; ctx.fill(); eq('2029 = 2 + 2027', 510, 600, 60, C.accent); });
  pillAt('exactly 1 way', 510, 760, t, wt('ans2', /exactly/i), 44, C.good, '#fff');
}
const DRAW = { hook: challenge, strat1: strategy, s1: solution, chk1: sCheck, try: yourTurn };
""")

# ---------------------------------------------------------------- 10  2012 #19
sol10 = [(r, g, b) for r in range(20) for g in range(20) for b in range(20) if g + b == 6 and r + b == 8 and r + g == 4]
check((sol10, sum(sol10[0])), ([(3, 1, 5)], 9))            # (C)
pets = [(c, d, f) for c in range(20) for d in range(20) for f in range(20) if d + f == 9 and c + f == 7 and c + d == 10]
check((pets, sum(pets[0])), ([(4, 6, 3)], 13))
video(id="amc-10", slug="all-but-six-are-red", year=2012, num=19, answer="C",
  title="All but Six Are Red: How Many Marbles?", idea="Add the clues together",
  big="“all but 6 are red” means green + blue = 6. Adding all three clues counts every marble exactly twice, so the total is (6 + 8 + 4) ÷ 2 = 9.",
  tags=["algebra", "systems of equations", "word problems", "logic", "counting", "symmetry"],
  lines=[("hook", "A jar of marbles: all but six are red, all but eight are green, all but four are blue. How many marbles are there?"),
         ("q1", "This one is from the twenty twelve A M C eight. A jar holds red, green, and blue marbles."),
         ("q2", "All but six are red. All but eight are green. And all but four are blue."),
         ("q3", "How many marbles are in the jar? The choices are six, eight, nine, ten, or twelve."),
         ("strat1", "Now, before we calculate anything, let's think. What makes this problem hard?"),
         ("strat2", "We could guess and check how many of each color, but juggling three unknowns at once is a lot."),
         ("strat3", "So let's change the question. What does all but six are red really tell us?"),
         ("strat4", "It means the green and blue marbles add up to six. Each clue is the total of the other two colors."),
         ("strat5", "So add all three clues. Every color gets counted exactly twice."),
         ("s1", "Okay, step one. Write each clue as a pair. Green plus blue is six. Red plus blue is eight. Red plus green is four."),
         ("s2", "Next, step two. Add all three clues. Six plus eight plus four is eighteen."),
         ("s3", "In that sum, every color shows up twice. So eighteen is twice the total number of marbles."),
         ("s4", "Then, step three. Half of eighteen is nine. There are nine marbles. Answer C."),
         ("chk1", "Now, let's check by finding each color. There are nine marbles, and all but six are red, so three are red."),
         ("chk2", "All but eight are green, so one is green. All but four are blue, so five are blue."),
         ("chk3", "Three plus one plus five is nine. It checks out!"),
         ("m1", "A common mistake: adding six, eight, and four, and stopping at eighteen. Every marble got counted twice, so halve it."),
         ("m2", "Another trap: reading all but six are red as six red marbles. It means six marbles are not red."),
         ("try", "Now, your turn. A pet shop has only cats, dogs, and fish."),
         ("try2", "Now, all but nine are cats, all but seven are dogs, and all but ten are fish. How many pets are there?"),
         ("pause", "Pause the video now and try it yourself!"),
         ("ans1", "Okay, add the clues. Nine plus seven plus ten is twenty six, and that counts every pet twice."),
         ("ans2", "So, there are thirteen pets."),
         ("recap", "Let's recap. When each clue leaves something out, add them all. Everything gets counted the same number of times."),
         ("recap2", "Now, next time you see the words all but, ask what is left out. That is usually where the clue hides."),
         ("cta", CTA_LINE)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[
              dict(at="hook", word="marbles", kind="note", text="Three “all but” clues: how many marbles?"),
              dict(at="q2", word="six", kind="bullet", text="All but 6 are red"),
              dict(at="q2", word="eight", kind="bullet", text="All but 8 are green"),
              dict(at="q2", word="four", kind="bullet", text="All but 4 are blue"),
              dict(at="q3", word="choices", kind="note", text="(A) 6  (B) 8  (C) 9  (D) 10  (E) 12")]),
          dict(from_="strat1", section="STRATEGY", head="Don't guess. Add the clues.", wide=True, items=[
              dict(at="strat2", kind="warn", text="✗ Slow way: guess and check three unknowns"),
              dict(at="strat4", word="six", kind="good", text="“All but 6 are red” means green + blue = 6"),
              dict(at="strat5", word="twice", kind="good", text="Adding all three clues counts every color twice")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Add, then halve", items=[
              dict(at="s1", word="four", text="G + B = 6,  R + B = 8,  R + G = 4"),
              dict(at="s2", word="eighteen", text="6 + 8 + 4 = 18"),
              dict(at="s3", word="twice", n=1, text="18 = 2 × (R + G + B)"),
              dict(at="s4", word="Answer", kind="answer", text="(C) 9 marbles")]),
          dict(from_="chk1", section="CHECK ANOTHER WAY", head="Find each color", items=[
              dict(at="chk1", word="three", text="Red: 9 − 6 = 3"),
              dict(at="chk2", word="one", text="Green: 9 − 8 = 1"),
              dict(at="chk2", word="five", text="Blue: 9 − 4 = 5"),
              dict(at="chk3", word="checks", kind="good", text="3 + 1 + 5 = 9  ✓")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[
              dict(at="m1", word="twice", kind="warn", text="✗ Stopped at 18: every marble was counted twice"),
              dict(at="m2", word="not", kind="warn", text="✗ “All but 6 are red” ≠ 6 red marbles")]),
          dict(from_="try", section="YOUR TURN", pause=True, items=[
              dict(at="try", word="cats", kind="bullet", text="Only cats, dogs and fish"),
              dict(at="try2", word="fish", n=1, kind="bullet", text="All but 9 are cats, all but 7 are dogs, all but 10 are fish"),
              dict(at="ans1", word="twice", text="9 + 7 + 10 = 26 counts every pet twice"),
              dict(at="ans2", word="thirteen", kind="answer", text="13 pets")]),
          dict(from_="recap", section="RECAP", items=[
              dict(at="recap", word="add", kind="good", text="Each clue leaves something out? Add them all."),
              dict(at="recap", word="times", kind="note", text="Everything gets counted the same number of times.")])],
  sfx=[("strat3", "really", "pop"), ("strat5", "twice", "whoosh")],
  js=r"""
const RED = '#e0524a', GRN = '#2f9e5b', BLU = '#3b7ddd';
function marble(x, y, r, col, s = 1) { S(x, y, s, () => { circle(0, 0, r, col, 'rgba(0,0,0,.25)', 3); circle(-r * .35, -r * .35, r * .25, 'rgba(255,255,255,.55)'); }); }
function jar(x, y, w, h) { rr(x - w / 2, y - h, w, h, 40); ctx.fillStyle = 'rgba(200,225,245,.35)'; ctx.fill(); ctx.strokeStyle = '#8fb3cf'; ctx.lineWidth = 6; ctx.stroke(); rr(x - w / 2 - 14, y - h - 34, w + 28, 40, 12); ctx.fillStyle = '#c9c4d6'; ctx.fill(); }
/* a colour-pair card: two coloured chips and "= n" */
function pairCard(x, y, c1, c2, n, k, lab) { A(k, () => S(x, y, backOut(clamp(k)), () => { rr(-210, -46, lab ? 500 : 420, 92, 22); ctx.fillStyle = '#fff'; ctx.fill(); ctx.strokeStyle = C.soft; ctx.lineWidth = 4; ctx.stroke();
  marble(-150, 0, 22, c1); text('+', -100, 0, 36, C.ink, 900); marble(-50, 0, 22, c2); text(`= ${n}`, 60, 2, 44, C.ink, 900); if (lab) text(lab, 205, 2, 24, C.muted, 800); })); }
function challenge(t) {
  jar(300, 800, 300, 420);
  S(300, 610, pop(t, T('hook') + .2), () => text('?', 0, 0, 160, C.bad, 900));
  const cl = [['all but 6 are red', RED, wt('q2', /six/i)], ['all but 8 are green', GRN, wt('q2', /eight/i)], ['all but 4 are blue', BLU, wt('q2', /four/i)]];
  cl.forEach(([s, col, t0], i) => A(prog(t, t0 - .2, .4), () => { rr(500, 280 + i * 110, 380, 80, 18); ctx.fillStyle = '#fff'; ctx.fill(); ctx.strokeStyle = col; ctx.lineWidth = 5; ctx.stroke(); text(s, 690, 322 + i * 110, 30, col, 900); }));
  pillAt('how many marbles?', 690, 660, t, wt('q3', /many/i), 32, C.bad, '#fff');
}
function strategy(t) {
  A(win(t, T('strat2'), T('strat3') + .3, .3, .4), () => { ['R = 2, G = 3, B = 4?', 'R = 4, G = 1, B = 2?', 'R = 1, G = 5, B = 3?'].forEach((s, i) => text(s, 400, 260 + i * 90, 40, C.bad, 900)); text('three unknowns at once…', 1300, 350, 40, C.muted, 800); });
  A(win(t, wt('strat3', /really/i) - .3, T('strat4') + .2, .3, .3), () => S(960, 330, pop(t, wt('strat3', /really/i) - .3), () => pill('What does “all but 6 are red” say?', 0, 0, 44, C.gold, C.ink)));
  const t4 = wt('strat4', /green/i);
  pairCard(420, 260, GRN, BLU, 6, prog(t, t4 - .2, .5), 'not red');
  pairCard(420, 380, RED, BLU, 8, prog(t, wt('strat4', /Each/i) - .2, .5), 'not green');
  pairCard(420, 500, RED, GRN, 4, prog(t, wt('strat4', /two/i) + .1, .5), 'not blue');
  const t5 = wt('strat5', /twice/i), k5 = prog(t, t5 - .4, .8);
  A(k5, () => { [[RED, 'red'], [GRN, 'green'], [BLU, 'blue']].forEach(([c, s], i) => { marble(1000, 260 + i * 120, 26, c); text(s, 1060, 260 + i * 120, 32, C.ink, 900, 'left'); text('× 2', 1220, 260 + i * 120, 40, C.good, 900); }); });
  pillAt('every color counted twice', 1620, 380, t, t5, 32, C.good, '#fff');
}
function solution(t) {
  pairCard(510, 250, GRN, BLU, 6, prog(t, wt('s1', /six/i) - .2, .4));
  pairCard(510, 360, RED, BLU, 8, prog(t, wt('s1', /eight/i) - .2, .4));
  pairCard(510, 470, RED, GRN, 4, prog(t, wt('s1', /four/i) - .2, .4));
  A(prog(t, wt('s2', /eighteen/i) - .3, .4), () => { line([[300, 535], [720, 535]], 4, C.ink); text('+', 270, 470, 44, C.ink, 900); text('2R + 2G + 2B = 18', 510, 590, 44, C.ink, 900); });
  textAt('R + G + B = 18 ÷ 2', 510, 680, t, wt('s3', /twice/i, 1), 40, C.accent, 900);
  pillAt('9 marbles', 510, 800, t, wt('s4', /nine/i), 46, C.good, '#fff');
}
function sCheck(t) {
  jar(300, 820, 320, 440);
  const cols = [[RED, 3, wt('chk1', /three/i)], [GRN, 1, wt('chk2', /one/i)], [BLU, 5, wt('chk2', /five/i)]];
  let n = 0; const pos = i => [200 + (i % 3) * 100, 760 - Math.floor(i / 3) * 90];
  cols.forEach(([c, m, t0], j) => { for (let i = 0; i < m; i++, n++) { const [x, y] = pos(n); marble(x, y, 32, c, pop(t, t0 - .2 + i * .12)); } });
  textAt('red  9 − 6 = 3', 700, 300, t, wt('chk1', /three/i), 34, RED, 900);
  textAt('green  9 − 8 = 1', 700, 380, t, wt('chk2', /one/i), 34, GRN, 900);
  textAt('blue  9 − 4 = 5', 700, 460, t, wt('chk2', /five/i), 34, BLU, 900);
  pillAt('3 + 1 + 5 = 9  ✓', 700, 600, t, wt('chk3', /nine/i), 38, C.good, '#fff');
}
function yourTurn(t) {
  const items = [['C', '#e09a12', 'cats'], ['D', '#8b5e3c', 'dogs'], ['F', '#3b7ddd', 'fish']];
  items.forEach(([l, c, s], i) => A(prog(t, wt('try', /cats|dogs|fish/i, i) - .2, .4), () => { circle(250 + i * 260, 270, 46, c, '#fff', 4); text(l, 250 + i * 260, 272, 44, '#fff', 900); text(s, 250 + i * 260, 345, 28, C.ink, 800); }));
  const cl = [['all but 9 are cats', wt('try2', /nine/i)], ['all but 7 are dogs', wt('try2', /seven/i)], ['all but 10 are fish', wt('try2', /ten/i)]];
  cl.forEach(([s, t0], i) => textAt(s, 510, 440 + i * 66, t, t0, 34, C.ink, 900));
  textAt('9 + 7 + 10 = 26 = 2 × total', 510, 700, t, wt('ans1', /twenty/i), 36, C.accent, 900);
  pillAt('13 pets', 510, 820, t, wt('ans2', /thirteen/i), 46, C.good, '#fff');
}
const DRAW = { hook: challenge, strat1: strategy, s1: solution, chk1: sCheck, try: yourTurn };
""")

# ---------------------------------------------------------------- 11  2013 #17
six = [n for n in range(1, 2013) if sum(range(n, n + 6)) == 2013]
check((six, six[0] + 5, Fr(2013, 6)), ([333], 338, Fr(671, 2)))
check((333 + 338, 3 * 671), (671, 2013))
five = [n for n in range(1, 2025) if sum(range(n, n + 5)) == 2025]; check((five, five[0] + 4), ([403], 407))
video(id="amc-11", slug="six-in-a-row-sum-2013", year=2013, num=17, answer="B",
  title="Six Numbers in a Row Add to 2013", idea="Work from the middle",
  big="numbers in a row are balanced around their average. 2013 ÷ 6 = 335.5 sits between the 3rd and 4th numbers (335 and 336), so the six are 333 to 338.",
  tags=["arithmetic", "consecutive integers", "averages", "mean", "sums", "number sense"],
  lines=[("hook", "Six numbers in a row add up to two thousand thirteen. What's the biggest one? There's no need to guess."),
         ("q1", "This one is from the twenty thirteen A M C eight. Six consecutive positive integers add up to two thousand thirteen."),
         ("q2", "What is the largest of the six? The choices run from three thirty five up to three fifty."),
         ("strat1", "Now, before we calculate anything, let's think. What makes this problem hard?"),
         ("strat2", "We could call the smallest one n and build a long equation. That works, but it's easy to slip."),
         ("strat3", "So let's change the question. Instead of starting at the ends, start from the middle. What's the average?"),
         ("strat4", "Numbers in a row are balanced around their middle. If you even them out, every one equals the average."),
         ("strat5", "So divide the total by six to find the center, then count outward."),
         ("s1", "Okay, step one. Two thousand thirteen divided by six is three hundred thirty five and a half."),
         ("s2", "Next, step two. With six numbers, the center falls halfway between the third and fourth numbers."),
         ("s3", "So the third number is three thirty five, and the fourth is three thirty six."),
         ("s4", "Then, step three. Count up two more from three thirty six: three thirty seven, then three thirty eight."),
         ("s5", "The six numbers are three thirty three through three thirty eight. The largest is three thirty eight. Answer B."),
         ("chk1", "Now, let's check by adding them in pairs. The first and last make three thirty three plus three thirty eight."),
         ("chk2", "That's six seventy one. Every pair, from the outside in, also adds to six seventy one."),
         ("chk3", "There are three pairs, and three times six seventy one is two thousand thirteen. It checks out!"),
         ("m1", "A common mistake: dividing by six and stopping. Three thirty five is near the middle, not the largest. That's answer A."),
         ("m2", "Another trap: counting up three from three thirty six. That gives three thirty nine, which isn't even a choice."),
         ("try", "Now, your turn. Five consecutive whole numbers add up to two thousand twenty five."),
         ("try2", "Now, what is the largest of the five?"),
         ("pause", "Pause the video now and try it yourself!"),
         ("ans1", "Okay, two thousand twenty five divided by five is four hundred five. With five numbers, that's the middle one."),
         ("ans2", "So, count up two: the largest is four hundred seven."),
         ("recap", "Let's recap. For numbers in a row, start from the middle. The average sits right at the center."),
         ("recap2", "Now, this works for any count of numbers in a row, odd or even. Just find the center first."),
         ("cta", CTA_LINE)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[
              dict(at="hook", word="biggest", kind="note", text="Six numbers in a row add to 2013: the biggest?"),
              dict(at="q1", word="consecutive", kind="bullet", text="Six consecutive positive integers"),
              dict(at="q1", word="thirteen", n=1, kind="bullet", text="Their sum is 2013"),
              dict(at="q2", word="choices", kind="note", text="Largest?  (A) 335  (B) 338  (C) 340  (D) 345  (E) 350")]),
          dict(from_="strat1", section="STRATEGY", head="Don't start at the end. Start in the middle.", wide=True, items=[
              dict(at="strat2", kind="warn", text="✗ Slow way: n + (n+1) + … + (n+5) = 2013"),
              dict(at="strat4", word="average", kind="good", text="Numbers in a row balance around their average"),
              dict(at="strat5", word="six", kind="good", text="Total ÷ 6 = the center, then count outward")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Find the center, count out", items=[
              dict(at="s1", word="half", text="2013 ÷ 6 = 335.5"),
              dict(at="s2", word="fourth", text="Center: between the 3rd and 4th numbers"),
              dict(at="s3", word="six", text="3rd = 335, 4th = 336"),
              dict(at="s4", word="eight", text="5th = 337, 6th = 338"),
              dict(at="s5", word="Answer", kind="answer", text="(B) 338")]),
          dict(from_="chk1", section="CHECK ANOTHER WAY", head="Add them in pairs", items=[
              dict(at="chk1", word="eight", text="333 + 338"),
              dict(at="chk2", word="seventy", text="Every outside-in pair makes 671"),
              dict(at="chk3", word="checks", kind="good", text="3 × 671 = 2013  ✓")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[
              dict(at="m1", word="largest", kind="warn", text="✗ Stopped at 335: that's near the middle, answer (A)"),
              dict(at="m2", word="nine", kind="warn", text="✗ Counted 3 up from 336: 339 isn't a choice")]),
          dict(from_="try", section="YOUR TURN", pause=True, items=[
              dict(at="try", word="five", kind="bullet", text="Five consecutive whole numbers add to 2025"),
              dict(at="try2", word="largest", kind="bullet", text="The largest?"),
              dict(at="ans1", word="middle", text="2025 ÷ 5 = 405 is the middle number"),
              dict(at="ans2", word="seven", kind="answer", text="403, 404, 405, 406, 407 → 407")]),
          dict(from_="recap", section="RECAP", items=[
              dict(at="recap", word="middle", kind="good", text="Numbers in a row? Start from the middle."),
              dict(at="recap", word="center", kind="note", text="The average sits right at the center.")])],
  sfx=[("strat3", "middle", "pop"), ("strat4", "even", "whoosh")],
  js=r"""
/* bars for consecutive numbers; k levels them to the average */
function bars(x0, base, vals, unit, w, gap, k, col = C.accent, labels = true) {
  const avg = vals.reduce((a, b) => a + b, 0) / vals.length;
  vals.forEach((v, i) => { const h = lerp(v, avg, easeInOut(k)) * unit, x = x0 + i * (w + gap); rr(x, base - h, w, h, 10); ctx.fillStyle = col; ctx.fill();
    if (labels) A(1 - k, () => text(String(v), x + w / 2, base - h - 24, 26, C.ink, 900)); });
  return avg;
}
function challenge(t) {
  for (let i = 0; i < 6; i++) A(prog(t, wt('q1', /Six/i) - .2 + i * .12, .3), () => { rr(125 + i * 135, 335, 100, 100, 20); ctx.fillStyle = '#fff'; ctx.fill(); ctx.strokeStyle = C.accent; ctx.lineWidth = 5; ctx.stroke(); text('?', 175 + i * 135, 386, 50, C.accent, 900);
    if (i < 5) text('+', 242 + i * 135, 386, 30, C.ink, 900); });
  textAt('consecutive: each one is 1 more', 510, 500, t, wt('q1', /consecutive/i), 30, C.muted, 800);
  textAt('= 2013', 510, 600, t, wt('q1', /thirteen/i, 1), 70, C.ink, 900);
  pillAt('largest = ?', 510, 740, t, wt('q2', /largest/i), 38, C.bad, '#fff');
}
function strategy(t) {
  A(win(t, T('strat2'), T('strat3') + .3, .3, .4), () => { text('n + (n+1) + (n+2) + (n+3) + (n+4) + (n+5) = 2013', 960, 330, 46, C.bad, 900); text('6n + 15 = 2013 …', 960, 410, 40, C.muted, 800); });
  A(win(t, wt('strat3', /middle/i) - .3, T('strat4') + .2, .3, .3), () => S(960, 330, pop(t, wt('strat3', /middle/i) - .3), () => pill('Start from the middle', 0, 0, 54, C.gold, C.ink)));
  const t4 = wt('strat4', /even/i), k = prog(t, t4 - .2, 1.6);
  if (t > T('strat4')) { const avg = bars(360, 560, [1, 2, 3, 4, 5, 6], 52, 120, 30, k, C.accent, false);
    A(prog(t, t4 + 1.2, .4), () => { line([[330, 560 - avg * 52], [1260, 560 - avg * 52]], 5, C.gold, [12, 8]); text('average', 1330, 560 - avg * 52, 30, C.gold, 900, 'left'); }); }
  pillAt('center = total ÷ 6', 1550, 300, t, wt('strat5', /six/i), 38, C.good, '#fff');
}
function solution(t) {
  textAt('2013 ÷ 6 = 335.5', 510, 230, t, wt('s1', /half/i), 48, C.ink, 900);
  const y = 520, X = v => 130 + (v - 332) * 120;
  A(prog(t, T('s2') - .2, .4), () => { line([[X(332), y], [X(339) + 20, y]], 4, C.ink); for (let v = 333; v <= 338; v++) line([[X(v), y - 12], [X(v), y + 12]], 3, C.muted); });
  A(prog(t, wt('s2', /center/i) - .2, .4), () => { line([[X(335.5), y - 140], [X(335.5), y + 40]], 5, C.gold, [10, 8]); S(X(335.5), y - 170, pop(t, wt('s2', /center/i) - .2), () => pill('335.5', 0, 0, 30, C.gold, C.ink)); });
  const pts = [[335, wt('s3', /five/i)], [336, wt('s3', /six/i)], [337, wt('s4', /seven/i)], [338, wt('s4', /eight/i)], [334, wt('s5', /three/i, 1)], [333, wt('s5', /three/i, 1)]];
  pts.forEach(([v, t0], i) => A(prog(t, t0 - .2, .3), () => { circle(X(v), y, 16, v === 338 && t > wt('s5', /largest/i) ? C.good : C.accent, '#fff', 3); text(String(v), X(v), y + 50, 30, C.ink, 900); }));
  A(prog(t, wt('s5', /largest/i) - .1, .4), () => S(X(338), y - 80, pop(t, wt('s5', /largest/i) - .1), () => pill('largest 338', 0, 0, 30, C.good, '#fff')));
  textAt('3rd  ·  4th', X(335.5), y + 100, t, wt('s2', /third/i), 26, C.muted, 800);
}
function sCheck(t) {
  const y = 520, X = v => 160 + (v - 333) * 140, vals = [333, 334, 335, 336, 337, 338];
  vals.forEach(v => { circle(X(v), y, 16, C.accent, '#fff', 3); text(String(v), X(v), y + 50, 30, C.ink, 900); });
  const arc = (a, b, h, k, col) => { if (k <= 0) return; const pts = []; for (let i = 0; i <= 30 * k; i++) { const u = i / 30; pts.push([lerp(X(a), X(b), u), y - 24 - h * Math.sin(Math.PI * u)]); } line(pts, 5, col); };
  arc(333, 338, 230, prog(t, wt('chk1', /first/i) - .2, .7), C.gold);
  arc(334, 337, 150, prog(t, wt('chk2', /Every/i) - .1, .6), C.good); arc(335, 336, 80, prog(t, wt('chk2', /Every/i) + .4, .6), C.accent);
  textAt('671', X(335.5), y - 270, t, wt('chk2', /seventy/i), 36, C.gold, 900);
  textAt('671', X(335.5), y - 190, t, wt('chk2', /seventy/i, 1), 32, C.good, 900);
  textAt('671', X(335.5), y - 120, t, wt('chk2', /seventy/i, 1) + .3, 28, C.accent, 900);
  pillAt('3 × 671 = 2013  ✓', 510, 750, t, wt('chk3', /thirteen/i), 40, C.good, '#fff');
}
function yourTurn(t) {
  for (let i = 0; i < 5; i++) A(prog(t, wt('try', /five/i) - .2 + i * .12, .3), () => { rr(150 + i * 150, 320, 120, 120, 20); ctx.fillStyle = '#fff'; ctx.fill(); ctx.strokeStyle = C.accent; ctx.lineWidth = 5; ctx.stroke();
    const v = 403 + i, show = prog(t, wt('ans2', /two/i) + i * .15, .3); text(i === 2 && t > wt('ans1', /hundred/i) ? '405' : '?', 210 + i * 150, 381, i === 2 && t > wt('ans1', /hundred/i) ? 40 : 54, C.accent, 900);
    if (i !== 2) A(show, () => { rr(152 + i * 150, 322, 116, 116, 18); ctx.fillStyle = '#fff'; ctx.fill(); text(String(v), 210 + i * 150, 381, 40, i === 4 ? C.good : C.accent, 900); }); });
  textAt('sum = 2025', 510, 520, t, wt('try', /twenty/i), 50, C.ink, 900);
  textAt('2025 ÷ 5 = 405  (the middle one)', 510, 620, t, wt('ans1', /hundred/i), 34, C.accent, 900);
  pillAt('largest = 407', 510, 760, t, wt('ans2', /seven/i), 44, C.good, '#fff');
}
const DRAW = { hook: challenge, strat1: strategy, s1: solution, chk1: sCheck, try: yourTurn };
""")

# ---------------------------------------------------------------- 12  2016 #15
def v_p(n, p):
    e = 0
    while n % p == 0: n //= p; e += 1
    return e
check((13 ** 4 - 11 ** 4, v_p(13 ** 4 - 11 ** 4, 2), 2 ** v_p(13 ** 4 - 11 ** 4, 2)), (13920, 5, 32))      # (C)
check((13 ** 2 - 11 ** 2, 13 ** 2 + 11 ** 2, [v_p(x, 2) for x in (2, 24, 290)], 13920 // 32 % 2), (48, 290, [1, 3, 1], 1))
check((9 ** 4 - 7 ** 4, 2 * 16 * 130, 2 ** v_p(9 ** 4 - 7 ** 4, 2)), (4160, 4160, 64))
video(id="amc-12", slug="power-of-two-dividing-13-4-minus-11-4", year=2016, num=15, answer="C",
  title="The Largest Power of 2 Dividing 13⁴ − 11⁴", idea="Factor before you compute",
  big="don't compute 13⁴ − 11⁴ and keep halving. Factor it as a difference of squares, twice: 2 × 24 × 290. Then count the 2s in each small factor: 1 + 3 + 1 = 5, so 2⁵ = 32.",
  tags=["number theory", "factoring", "difference of squares", "divisibility", "powers of two", "exponents"],
  lines=[("hook", "Thirteen to the fourth, minus eleven to the fourth. What's the biggest power of two that divides it?"),
         ("q1", "This one is from the twenty sixteen A M C eight."),
         ("q2", "What is the largest power of two that divides thirteen to the fourth minus eleven to the fourth?"),
         ("q3", "The choices are eight, sixteen, thirty two, sixty four, or one hundred twenty eight."),
         ("strat1", "Now, before we calculate anything, let's think. What makes this problem hard?"),
         ("strat2", "We could compute both powers, subtract, and keep halving. Big numbers mean lots of chances for a slip."),
         ("strat3", "So let's change the question. Instead of computing first, can we factor first?"),
         ("strat4", "A difference of squares factors: big squared minus small squared is big minus small, times big plus small."),
         ("strat5", "Then each small factor is easy to check for twos. We just count them up."),
         ("s1", "Okay, step one. Thirteen to the fourth minus eleven to the fourth is a difference of squares."),
         ("s2", "It factors as thirteen squared minus eleven squared, times thirteen squared plus eleven squared."),
         ("s3", "Next, step two. Factor again. Thirteen squared minus eleven squared is two times twenty four."),
         ("s4", "And thirteen squared plus eleven squared is one sixty nine plus one twenty one, which is two ninety."),
         ("s5", "Then, step three. Count the twos. Two has one, twenty four has three, and two ninety has one."),
         ("s6", "One plus three plus one is five twos. So the answer is two to the fifth, thirty two. Answer C."),
         ("chk1", "Now, let's check by computing. Thirteen to the fourth is twenty eight thousand, five hundred sixty one."),
         ("chk2", "Eleven to the fourth is fourteen thousand, six hundred forty one. The difference is thirteen thousand, nine hundred twenty."),
         ("chk3", "That's thirty two times four hundred thirty five, and four thirty five is odd."),
         ("chk4", "So there are exactly five twos. Same answer!"),
         ("m1", "A common mistake: forgetting that two ninety is even. Then you count only four twos and pick sixteen, answer B."),
         ("m2", "Another trap: thinking twenty four has two twos. It's eight times three, so it has three."),
         ("try", "Now, your turn. What is the largest power of two that divides nine to the fourth minus seven to the fourth?"),
         ("try2", "Now, factor first, then count the twos."),
         ("pause", "Pause the video now and try it yourself!"),
         ("ans1", "Okay, it's two, times sixteen, times one hundred thirty. That's one two, plus four, plus one."),
         ("ans2", "So, six twos in all. The answer is two to the sixth, sixty four."),
         ("recap", "Let's recap. Before you compute something huge, try to factor it. Small factors are easy to read."),
         ("cta", CTA_LINE)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[
              dict(at="hook", word="power", kind="note", text="13⁴ − 11⁴: how many factors of 2?"),
              dict(at="q2", word="largest", kind="bullet", text="The largest power of 2 that divides 13⁴ − 11⁴"),
              dict(at="q3", word="choices", kind="note", text="(A) 8  (B) 16  (C) 32  (D) 64  (E) 128")]),
          dict(from_="strat1", section="STRATEGY", head="Don't compute it. Factor first.", wide=True, items=[
              dict(at="strat2", kind="warn", text="✗ Slow way: compute 13⁴ − 11⁴, then keep halving"),
              dict(at="strat4", word="squares", kind="good", text="a² − b² = (a − b)(a + b)"),
              dict(at="strat5", word="twos", kind="good", text="Count the 2s in each small factor")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Factor twice, then count 2s", items=[
              dict(at="s2", word="times", text="(13² − 11²)(13² + 11²)"),
              dict(at="s3", word="twenty", text="13² − 11² = 2 × 24"),
              dict(at="s4", word="ninety", text="13² + 11² = 169 + 121 = 290"),
              dict(at="s5", word="ninety", kind="good", text="2s: 1 + 3 + 1"),
              dict(at="s6", word="Answer", kind="answer", text="(C) 2⁵ = 32")]),
          dict(from_="chk1", section="CHECK ANOTHER WAY", head="Compute it directly", items=[
              dict(at="chk2", word="difference", text="13⁴ − 11⁴ = 13,920"),
              dict(at="chk3", word="odd", text="13,920 = 32 × 435, and 435 is odd"),
              dict(at="chk4", word="Same", kind="good", text="Exactly five 2s  ✓")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[
              dict(at="m1", word="sixteen", kind="warn", text="✗ Forgot 290 is even → 16, answer (B)"),
              dict(at="m2", word="eight", kind="warn", text="✗ 24 = 8 × 3 has three 2s, not two")]),
          dict(from_="try", section="YOUR TURN", pause=True, items=[
              dict(at="try", word="largest", kind="bullet", text="The largest power of 2 dividing 9⁴ − 7⁴"),
              dict(at="try2", word="factor", kind="bullet", text="Factor first, then count the 2s"),
              dict(at="ans1", word="plus", n=1, text="2 × 16 × 130: 1 + 4 + 1 twos"),
              dict(at="ans2", word="sixty", kind="answer", text="2⁶ = 64")]),
          dict(from_="recap", section="RECAP", items=[
              dict(at="recap", word="factor", kind="good", text="Before computing something huge, try to factor it."),
              dict(at="recap", word="read", kind="note", text="Small factors are easy to read.")])],
  sfx=[("strat3", "factor", "pop"), ("strat5", "twos", "whoosh")],
  js=r"""
function box(s, x, y, w, col, k) { A(k, () => S(x, y, backOut(clamp(k)), () => { rr(-w / 2, -45, w, 90, 20); ctx.fillStyle = '#fff'; ctx.fill(); ctx.strokeStyle = col; ctx.lineWidth = 5; ctx.stroke(); text(s, 0, 2, 46, C.ink, 900); })); }
function challenge(t) {
  S(510, 330, pop(t, T('hook')), () => text('13⁴ − 11⁴', 0, 0, 110, C.ink, 900));
  textAt('= 2 × 2 × 2 × … × (odd)', 510, 480, t, wt('hook', /power/i), 40, C.accent, 900);
  pillAt('largest power of 2?', 510, 600, t, wt('q2', /largest/i), 36, C.bad, '#fff');
}
function strategy(t) {
  A(win(t, T('strat2'), T('strat3') + .3, .3, .4), () => { text('28,561 − 14,641 = 13,920', 960, 300, 52, C.bad, 900); text('÷ 2,  ÷ 2,  ÷ 2,  ÷ 2,  …', 960, 380, 40, C.muted, 800); });
  A(win(t, wt('strat3', /factor/i) - .3, T('strat4') + .2, .3, .3), () => S(960, 330, pop(t, wt('strat3', /factor/i) - .3), () => pill('Factor first', 0, 0, 60, C.gold, C.ink)));
  A(prog(t, T('strat4') + .2, .5), () => { const x = 330, y = 240, a = 280, b = 150;
    poly([[x, y], [x + a, y], [x + a, y + a - b], [x + a - b, y + a - b], [x + a - b, y + a], [x, y + a]], 'rgba(106,63,208,.18)', C.accent, 4);
    poly([[x + a - b, y + a - b], [x + a, y + a - b], [x + a, y + a], [x + a - b, y + a]], null, C.muted, 3);
    text('a² − b²', x + (a - b) / 2 + 20, y + (a - b) / 2 + 20, 40, C.accent, 900); text('b²', x + a - b / 2, y + a - b / 2, 34, C.muted, 900); });
  textAt('a² − b² = (a − b)(a + b)', 1150, 300, t, wt('strat4', /minus/i, 1), 50, C.ink, 900);
  pillAt('each small factor: count its 2s', 1150, 430, t, wt('strat5', /twos/i), 36, C.good, '#fff');
}
function solution(t) {
  textAt('13⁴ − 11⁴', 510, 230, t, wt('s1', /thirteen/i), 50, C.ink, 900);
  textAt('= (13² − 11²)(13² + 11²)', 510, 310, t, wt('s2', /factors/i), 42, C.ink, 900);
  textAt('= (13 − 11)(13 + 11)(169 + 121)', 510, 390, t, wt('s3', /again/i), 38, C.muted, 900);
  box('2', 190, 510, 140, C.accent, prog(t, wt('s3', /two/i, 1) - .2, .4));
  box('24', 500, 510, 160, C.accent, prog(t, wt('s3', /twenty/i) - .2, .4));
  box('290', 820, 510, 190, C.accent, prog(t, wt('s4', /ninety/i) - .2, .4));
  textAt('×', 345, 510, t, wt('s3', /twenty/i), 44, C.ink, 900); textAt('×', 655, 510, t, wt('s4', /ninety/i), 44, C.ink, 900);
  pillAt('one 2', 190, 610, t, wt('s5', /one/i), 30, C.gold, C.ink);
  pillAt('8 × 3: three 2s', 500, 610, t, wt('s5', /three/i, 1), 30, C.gold, C.ink);
  pillAt('2 × 145: one 2', 820, 610, t, wt('s5', /one/i, 1), 30, C.gold, C.ink);
  textAt('1 + 3 + 1 = 5', 510, 710, t, wt('s6', /five/i), 42, C.ink, 900);
  pillAt('2⁵ = 32', 510, 810, t, wt('s6', /thirty/i), 46, C.good, '#fff');
}
function sCheck(t) {
  textAt('13⁴ = 28,561', 510, 250, t, wt('chk1', /twenty/i), 46, C.ink, 900);
  textAt('11⁴ = 14,641', 510, 330, t, wt('chk2', /fourteen/i), 46, C.ink, 900);
  textAt('13⁴ − 11⁴ = 13,920', 510, 430, t, wt('chk2', /difference/i), 48, C.accent, 900);
  textAt('13,920 = 32 × 435', 510, 550, t, wt('chk3', /times/i), 48, C.ink, 900);
  textAt('435 is odd', 510, 630, t, wt('chk3', /odd/i), 34, C.muted, 800);
  pillAt('exactly five 2s  ✓', 510, 760, t, wt('chk4', /five/i), 40, C.good, '#fff');
}
function yourTurn(t) {
  S(510, 320, pop(t, wt('try', /largest/i) - .2), () => text('9⁴ − 7⁴', 0, 0, 100, C.ink, 900));
  textAt('factor first, then count the 2s', 510, 450, t, wt('try2', /factor/i), 32, C.muted, 800);
  textAt('= 2 × 16 × 130', 510, 570, t, wt('ans1', /sixteen/i), 52, C.accent, 900);
  textAt('2s: 1 + 4 + 1 = 6', 510, 660, t, wt('ans1', /plus/i, 1), 40, C.ink, 900);
  pillAt('2⁶ = 64', 510, 790, t, wt('ans2', /sixty/i), 46, C.good, '#fff');
}
const DRAW = { hook: challenge, strat1: strategy, s1: solution, chk1: sCheck, try: yourTurn };
""")

# ---------------------------------------------------------------- 13  2017 #19
from math import factorial as _f
check((v_p(_f(98) + _f(99) + _f(100), 5), v_p(_f(98), 5), 1 + 99 + 99 * 100, v_p(_f(100), 5)), (26, 22, 10000, 24))   # (D)
check((98 // 5, 98 // 25, len([k for k in range(5, 99, 5)])), (19, 3, 19))
check((_f(3) + _f(4) + _f(5), _f(3) * 25, v_p(_f(23) + _f(24), 5), v_p(_f(23), 5)), (150, 150, 6, 4))
video(id="amc-13", slug="fives-in-a-factorial-sum", year=2017, num=19, answer="D",
  title="How Many 5s Divide 98! + 99! + 100!?", idea="Factor out the common part",
  big="fives in a sum don't simply add, but fives in a product do. Pull out 98!: the sum is 98! × (1 + 99 + 9900) = 98! × 10,000. 98! has 19 + 3 = 22 fives, and 10,000 has 4 more: 26.",
  tags=["number theory", "factorials", "factoring", "prime factors", "divisibility", "exponents"],
  lines=[("hook", "Ninety eight factorial plus ninety nine factorial plus one hundred factorial. How many fives divide it?"),
         ("q1", "This one is from the twenty seventeen A M C eight. M factorial means the product of the whole numbers from one to M."),
         ("q2", "What is the largest n for which five to the n divides ninety eight factorial, plus ninety nine factorial, plus one hundred factorial?"),
         ("q3", "The choices are twenty three, twenty four, twenty five, twenty six, or twenty seven."),
         ("strat1", "Now, before we calculate anything, let's think. What makes this problem hard?"),
         ("strat2", "Counting fives in a sum is tricky. The fives in each term don't simply add when you add the terms."),
         ("strat3", "So let's change the question. What do all three terms have in common?"),
         ("strat4", "Each one contains ninety eight factorial. Pull it out, and the sum becomes a product."),
         ("strat5", "In a product, the fives do add up. Count the fives in each factor."),
         ("s1", "Okay, step one. Ninety nine factorial is ninety nine times ninety eight factorial. One hundred factorial is one hundred times that."),
         ("s2", "So the sum is ninety eight factorial, times one plus ninety nine plus ninety nine hundred. That's ten thousand."),
         ("s3", "Next, step two. Count the fives in ninety eight factorial. Nineteen numbers up to ninety eight are multiples of five."),
         ("s4", "And twenty five, fifty, and seventy five each give an extra five. That's nineteen plus three, or twenty two."),
         ("s5", "Then, step three. Ten thousand is ten to the fourth, so it has four more fives."),
         ("s6", "Twenty two plus four is twenty six. Answer D."),
         ("chk1", "Now, let's check the factoring trick on a small case: three factorial, plus four factorial, plus five factorial."),
         ("chk2", "Directly, that's six plus twenty four plus one hundred twenty, which is one hundred fifty."),
         ("chk3", "Now, pull out three factorial instead. That's three factorial times one plus four plus twenty. That's six times twenty five, also one fifty."),
         ("chk4", "Same number, and now the two fives are easy to see. The trick works!"),
         ("m1", "A common mistake: counting the fives in one hundred factorial alone. That gives twenty four, answer B."),
         ("m2", "Another trap: forgetting that twenty five, fifty, and seventy five each hold two fives. Then you'd get twenty three, answer A."),
         ("try", "Now, your turn. What is the largest n for which five to the n divides twenty three factorial plus twenty four factorial?"),
         ("try2", "Now, pull out the common factor first."),
         ("pause", "Pause the video now and try it yourself!"),
         ("ans1", "Okay, the sum is twenty three factorial times one plus twenty four, which is twenty five."),
         ("ans2", "Twenty three factorial has four fives, and twenty five has two more. So n is six."),
         ("recap", "Let's recap. When terms share a big common piece, factor it out. A sum becomes a product, and products are easy to count."),
         ("cta", CTA_LINE)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[
              dict(at="hook", word="fives", kind="note", text="How many 5s divide 98! + 99! + 100!?"),
              dict(at="q1", word="product", kind="bullet", text="M! = 1 × 2 × 3 × … × M"),
              dict(at="q2", word="largest", kind="bullet", text="Largest n with 5ⁿ dividing 98! + 99! + 100!"),
              dict(at="q3", word="choices", kind="note", text="(A) 23  (B) 24  (C) 25  (D) 26  (E) 27")]),
          dict(from_="strat1", section="STRATEGY", head="Find what the terms share.", wide=True, items=[
              dict(at="strat2", kind="warn", text="✗ Fives in a sum don't simply add up"),
              dict(at="strat4", word="product", kind="good", text="Pull out 98!: the sum becomes a product"),
              dict(at="strat5", word="add", kind="good", text="In a product, the 5s add up")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Factor out 98!, then count", items=[
              dict(at="s1", word="hundred", n=1, text="99! = 99 × 98!,  100! = 100 × 99!"),
              dict(at="s2", word="thousand", text="Sum = 98! × (1 + 99 + 9900) = 98! × 10,000"),
              dict(at="s3", word="multiples", text="Multiples of 5 up to 98: 19"),
              dict(at="s4", word="two", text="25, 50, 75 add one more each: 19 + 3 = 22"),
              dict(at="s5", word="four", n=1, text="10,000 = 10⁴ → 4 more 5s"),
              dict(at="s6", word="Answer", kind="answer", text="(D) 26")]),
          dict(from_="chk1", section="CHECK ANOTHER WAY", head="Test the trick on 3! + 4! + 5!", items=[
              dict(at="chk2", word="fifty", text="6 + 24 + 120 = 150"),
              dict(at="chk3", word="fifty", text="3! × (1 + 4 + 20) = 6 × 25 = 150"),
              dict(at="chk4", word="works", kind="good", text="Same number, and 25 = 5 × 5 is in plain sight  ✓")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[
              dict(at="m1", word="twenty", kind="warn", text="✗ Counted the 5s in 100! alone → 24, answer (B)"),
              dict(at="m2", word="three", kind="warn", text="✗ Forgot 25, 50, 75 hold two 5s each → 23, answer (A)")]),
          dict(from_="try", section="YOUR TURN", pause=True, items=[
              dict(at="try", word="largest", kind="bullet", text="Largest n with 5ⁿ dividing 23! + 24!"),
              dict(at="try2", word="common", kind="bullet", text="Pull out the common factor first"),
              dict(at="ans1", word="five", text="23! × (1 + 24) = 23! × 25"),
              dict(at="ans2", word="six", kind="answer", text="n = 4 + 2 = 6")]),
          dict(from_="recap", section="RECAP", items=[
              dict(at="recap", word="factor", kind="good", text="Terms share a big piece? Factor it out."),
              dict(at="recap", word="count", kind="note", text="A sum becomes a product, and products are easy to count.")])],
  sfx=[("strat3", "common", "pop"), ("strat4", "product", "whoosh")],
  js=r"""
function challenge(t) {
  S(510, 320, pop(t, T('hook')), () => text('98! + 99! + 100!', 0, 0, 84, C.ink, 900));
  textAt('M! = 1 × 2 × 3 × … × M', 510, 450, t, wt('q1', /product/i), 34, C.muted, 800);
  textAt('5ⁿ divides it. Largest n?', 510, 560, t, wt('q2', /largest/i), 44, C.accent, 900);
}
function strategy(t) {
  A(win(t, T('strat2'), T('strat3') + .3, .3, .4), () => { text('5s in 98!  +  5s in 99!  +  5s in 100!  =  5s in the sum?', 960, 300, 42, C.bad, 900); text('No: 5 + 5 = 10 has one 5, not two', 960, 380, 36, C.muted, 800); });
  A(win(t, wt('strat3', /common/i) - .3, T('strat4') + .2, .3, .3), () => S(960, 330, pop(t, wt('strat3', /common/i) - .3), () => pill('What do they share?', 0, 0, 56, C.gold, C.ink)));
  const t4 = wt('strat4', /contains/i), terms = [['', 430], ['99 ×', 860], ['100 × 99 ×', 1520]];
  terms.forEach(([pre, x], i) => A(prog(t, t4 - .2 + i * .3, .4), () => { if (pre) text(pre, x - 70, 290, 44, C.ink, 900, 'right'); S(x, 290, 1, () => pill('98!', 0, 0, 44, C.gold, C.ink));
    if (i < 2) text('+', [600, 1040][i], 290, 50, C.ink, 900); }));
  textAt('= 98! × (1 + 99 + 9900)', 960, 410, t, wt('strat4', /product/i), 48, C.accent, 900);
  pillAt('in a product, the 5s add up', 960, 520, t, wt('strat5', /add/i), 36, C.good, '#fff');
}
function solution(t) {
  textAt('98! + 99! + 100!', 510, 230, t, T('s1'), 40, C.ink, 900);
  textAt('= 98! × (1 + 99 + 9900)', 510, 300, t, wt('s2', /times/i), 40, C.accent, 900);
  textAt('= 98! × 10,000', 510, 370, t, wt('s2', /thousand/i), 44, C.ink, 900);
  const k3 = prog(t, wt('s3', /multiples/i) - .3, 1.4), t4 = wt('s4', /twenty/i);
  for (let i = 0; i < 19; i++) { const x = 160 + i * 39, m = 5 * (i + 1);
    A(prog(k3, i / 19, .08), () => { circle(x, 510, 14, C.accent); text(String(m), x, 548, 15, C.muted, 800); });
    if (m % 25 === 0) A(prog(t, t4 - .1 + (m / 25 - 1) * .35, .3), () => circle(x, 470, 14, C.gold)); }
  textAt('19 multiples of 5', 510, 430, t, wt('s3', /Nineteen/i), 30, C.muted, 800);
  textAt('19 + 3 = 22 fives', 510, 610, t, wt('s4', /two/i), 40, C.ink, 900);
  textAt('10,000 = 2⁴ × 5⁴  →  4 more', 510, 690, t, wt('s5', /four/i, 1), 38, C.ink, 900);
  pillAt('22 + 4 = 26', 510, 800, t, wt('s6', /six/i), 46, C.good, '#fff');
}
function sCheck(t) {
  textAt('3! + 4! + 5!', 510, 250, t, wt('chk1', /three/i), 58, C.ink, 900);
  textAt('= 6 + 24 + 120 = 150', 510, 360, t, wt('chk2', /hundred/i), 44, C.ink, 900);
  textAt('= 3! × (1 + 4 + 20)', 510, 480, t, wt('chk3', /times/i), 44, C.accent, 900);
  textAt('= 6 × 25 = 150', 510, 570, t, wt('chk3', /fifty/i), 44, C.ink, 900);
  pillAt('25 = 5 × 5: two 5s in plain sight  ✓', 510, 720, t, wt('chk4', /easy/i), 32, C.good, '#fff');
}
function yourTurn(t) {
  S(510, 310, pop(t, wt('try', /largest/i) - .2), () => text('23! + 24!', 0, 0, 92, C.ink, 900));
  textAt('5ⁿ divides it. Largest n?', 510, 420, t, wt('try', /divides/i), 38, C.accent, 900);
  textAt('pull out the common factor', 510, 500, t, wt('try2', /common/i), 30, C.muted, 800);
  textAt('= 23! × (1 + 24) = 23! × 25', 510, 610, t, wt('ans1', /five/i), 44, C.accent, 900);
  textAt('4 fives + 2 fives', 510, 700, t, wt('ans2', /two/i), 38, C.ink, 900);
  pillAt('n = 6', 510, 810, t, wt('ans2', /six/i), 46, C.good, '#fff');
}
const DRAW = { hook: challenge, strat1: strategy, s1: solution, chk1: sCheck, try: yourTurn };
""")

# ---------------------------------------------------------------- 14  2017 #21
sgn = lambda x: (x > 0) - (x < 0)
R14 = [(a, b) for a in range(-9, 10) for b in range(-9, 10) if a and b and a + b]
check({sgn(a) + sgn(b) + sgn(-a - b) + sgn(a * b * (-a - b)) for a, b in R14}, {0})        # (A)
check({sgn(a) + sgn(b) + sgn(-a - b) for a, b in R14}, {1, -1})
check([sgn(a) + sgn(b) + sgn(c) + sgn(a * b * c) for a, b, c in ((1, 2, -3), (-1, -2, 3))], [0, 0])
video(id="amc-14", slug="signs-that-add-to-zero", year=2017, num=21, answer="A",
  title="a + b + c = 0: What Can This Sign Sum Be?", idea="Split into sign cases",
  big="a/|a| is just the sign of a, 1 or −1. Since a + b + c = 0, the signs are + + − or − − +. Each case gives 0, so 0 is the only value.",
  tags=["algebra", "absolute value", "casework", "signs", "logic", "problem solving"],
  lines=[("hook", "Three numbers add up to zero. Then we build a strange sum from their signs. What values can it take?"),
         ("q1", "This one is from the twenty seventeen A M C eight. The numbers a, b, and c are nonzero, and they add up to zero."),
         ("q2", "Add a over the absolute value of a, the same for b and c, and a b c over its absolute value."),
         ("q3", "What are the possible values of this sum? Look at the five choices on screen."),
         ("strat1", "Now, before we calculate anything, let's think. What makes this problem hard?"),
         ("strat2", "There are endless choices for a, b, and c. We can't try them all."),
         ("strat3", "So let's change the question. What does a over the absolute value of a actually tell us?"),
         ("strat4", "It's just the sign. It equals one if a is positive, and minus one if a is negative."),
         ("strat5", "So only the signs matter. And there are only a few sign patterns to check."),
         ("s1", "Okay, step one. Since the sum is zero, the numbers can't all be positive, and they can't all be negative."),
         ("s2", "So either two are positive and one is negative, or two are negative and one is positive."),
         ("s3", "Next, step two. Two positives and one negative: the first three terms give one plus one minus one, which is one."),
         ("s4", "The product a b c is negative, so the last term is minus one. One minus one is zero."),
         ("s5", "Then, step three. Two negatives and one positive: the first three give minus one. The product is positive, adding one. Zero again."),
         ("s6", "Both cases give zero, so zero is the only possible value. Answer A."),
         ("chk1", "Now, let's check with real numbers. Try one, two, and minus three. They add to zero."),
         ("chk2", "The signs give one plus one minus one, and the product, minus six, gives minus one. Total: zero."),
         ("chk3", "Now try minus one, minus two, and three. That's minus one minus one plus one, plus one for the positive product."),
         ("chk4", "Zero again. It checks out!"),
         ("m1", "A common mistake: treating each fraction as one. That gives four, but the numbers can't all be positive."),
         ("m2", "Another trap: forgetting the last term. The first three alone give one or minus one, which is answer B."),
         ("try", "Now, your turn. The numbers x, y, and z are nonzero, and they add up to zero."),
         ("try2", "Now, what values can x over the absolute value of x, plus the same for y and z, take?"),
         ("pause", "Pause the video now and try it yourself!"),
         ("ans1", "Okay, the signs are two positives and a negative, or two negatives and a positive."),
         ("ans2", "So the sum is one, or minus one. Both values are possible."),
         ("recap", "Let's recap. When a problem has endless cases, find what really matters. Here, only the signs mattered."),
         ("cta", CTA_LINE)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[
              dict(at="hook", word="values", kind="note", text="a + b + c = 0: what can the sign sum be?"),
              dict(at="q1", word="zero", kind="bullet", text="a, b, c are nonzero, and a + b + c = 0"),
              dict(at="q2", word="Add", kind="bullet", text="Find a/|a| + b/|b| + c/|c| + abc/|abc|"),
              dict(at="q3", word="choices", kind="note", text="(A) 0  (B) 1 and −1  (C) 2 and −2  (D) 0, 2, −2  (E) 0, 1, −1")]),
          dict(from_="strat1", section="STRATEGY", head="Endless numbers, but only a few sign patterns.", wide=True, items=[
              dict(at="strat2", kind="warn", text="✗ Slow way: try lots of numbers"),
              dict(at="strat4", word="sign", kind="good", text="a/|a| is just the sign of a: 1 or −1"),
              dict(at="strat5", word="patterns", kind="good", text="Only the sign patterns matter")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Check each sign pattern", items=[
              dict(at="s1", word="negative", text="Sum is 0 → not all the same sign"),
              dict(at="s2", word="positive", n=1, text="Patterns: + + −  or  − − +"),
              dict(at="s3", word="which", text="+ + −: 1 + 1 − 1 = 1"),
              dict(at="s4", word="zero", text="abc < 0 adds −1: total 0"),
              dict(at="s5", word="Zero", text="− − +: −1, and abc > 0 adds +1: total 0"),
              dict(at="s6", word="Answer", kind="answer", text="(A) 0 only")]),
          dict(from_="chk1", section="CHECK ANOTHER WAY", head="Try real numbers", items=[
              dict(at="chk1", word="three", text="1, 2, −3"),
              dict(at="chk2", word="zero", text="1 + 1 − 1 − 1 = 0"),
              dict(at="chk3", word="three", text="−1, −2, 3: −1 − 1 + 1 + 1 = 0"),
              dict(at="chk4", word="checks", kind="good", text="0 both times  ✓")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[
              dict(at="m1", word="four", kind="warn", text="✗ Every fraction = 1 → 4? They can't all be positive"),
              dict(at="m2", word="minus", kind="warn", text="✗ Dropped the last term → 1 or −1, answer (B)")]),
          dict(from_="try", section="YOUR TURN", pause=True, items=[
              dict(at="try", word="zero", kind="bullet", text="x, y, z nonzero, x + y + z = 0"),
              dict(at="try2", word="take", kind="bullet", text="Possible values of x/|x| + y/|y| + z/|z|?"),
              dict(at="ans1", word="positive", text="+ + − → 1,   − − + → −1"),
              dict(at="ans2", word="possible", kind="answer", text="1 or −1")]),
          dict(from_="recap", section="RECAP", items=[
              dict(at="recap", word="matters", kind="good", text="Endless cases? Find what really matters."),
              dict(at="recap", word="signs", kind="note", text="Here, only the signs mattered.")])],
  sfx=[("strat3", "actually", "pop"), ("strat5", "patterns", "whoosh")],
  js=r"""
function frac(n, d, x, y, s, col = C.ink) { const w = Math.max(tw(n, s, 900), tw(d, s, 900)) + 14; text(n, x, y - s * .58, s, col, 900); line([[x - w / 2, y], [x + w / 2, y]], 4, col); text(d, x, y + s * .62, s, col, 900); }
function sumExpr(cx, y, s, vs, col = C.ink) { const ws = vs.map(v => tw(`|${v}|`, s, 900) + 14), pw = s * 1.2; let x = cx - (ws.reduce((a, b) => a + b, 0) + pw * (vs.length - 1)) / 2;
  vs.forEach((v, i) => { frac(v, `|${v}|`, x + ws[i] / 2, y, s, col); x += ws[i]; if (i < vs.length - 1) { text('+', x + pw / 2, y, s, col, 900); x += pw; } }); }
function challenge(t) {
  textAt('a + b + c = 0', 510, 260, t, wt('hook', /zero/i), 64, C.ink, 900);
  A(prog(t, wt('q2', /Add/i) - .2, .5), () => sumExpr(510, 440, 58, ['a', 'b', 'c', 'abc']));
  textAt('= ?', 510, 590, t, wt('q3', /values/i), 64, C.bad, 900);
}
function strategy(t) {
  A(win(t, T('strat2'), T('strat3') + .3, .3, .4), () => { ['1, 2, −3', '5, −1, −4', '−7, 2, 5', '0.5, 3, −3.5', '−10, 4, 6', '…'].forEach((s, i) => text(s, 450 + (i % 3) * 500, 290 + Math.floor(i / 3) * 90, 44, i === 5 ? C.bad : C.muted, 900)); });
  A(win(t, wt('strat3', /actually/i) - .3, T('strat4') + .2, .3, .3), () => S(960, 330, pop(t, wt('strat3', /actually/i) - .3), () => pill('What does a/|a| tell us?', 0, 0, 52, C.gold, C.ink)));
  A(prog(t, T('strat4'), .4), () => { line([[250, 400], [1150, 400]], 4, C.ink); line([[700, 385], [700, 415]], 4, C.ink); text('0', 700, 445, 30, C.ink, 900);
    A(prog(t, wt('strat4', /positive/i) - .2, .4), () => { circle(950, 400, 14, C.good); S(950, 300, 1, () => pill('a/|a| = 1', 0, 0, 36, C.good, '#fff')); });
    A(prog(t, wt('strat4', /negative/i) - .2, .4), () => { circle(420, 400, 14, C.bad); S(420, 300, 1, () => pill('a/|a| = −1', 0, 0, 36, C.bad, '#fff')); }); });
  const t5 = wt('strat5', /patterns/i);
  [['+ + +', 0], ['− − −', 0], ['+ + −', 1], ['− − +', 1]].forEach(([s, ok], i) => A(prog(t, t5 - .2 + i * .25, .4), () => { const y = 260 + i * 80; text(s, 1480, y, 48, ok ? C.ink : C.muted, 900); if (ok) tick(1620, y, 20); else cross(1620, y, 20); }));
}
function solution(t) {
  const cols = [200, 420, 640, 830], hd = ['signs', 'first three', 'abc/|abc|', 'total'];
  A(prog(t, wt('s3', /positives/i) - .3, .4), () => hd.forEach((h, i) => text(h, cols[i], 250, 28, C.muted, 900)));
  const row = (y, cells) => cells.forEach(([s, t0, col], i) => A(prog(t, t0 - .2, .3), () => text(s, cols[i], y, 46, col || C.ink, 900)));
  row(350, [['+ + −', wt('s3', /positives/i)], ['1', wt('s3', /which/i)], ['−1', wt('s4', /minus/i)], ['0', wt('s4', /zero/i), C.good]]);
  row(460, [['− − +', wt('s5', /negatives/i)], ['−1', wt('s5', /minus/i)], ['+1', wt('s5', /adding/i)], ['0', wt('s5', /Zero/i), C.good]]);
  A(prog(t, wt('s1', /positive/i) - .2, .3), () => { text('+ + +', 330, 640, 44, C.muted, 900); cross(440, 640, 18); });
  A(prog(t, wt('s1', /negative/i) - .2, .3), () => { text('− − −', 640, 640, 44, C.muted, 900); cross(750, 640, 18); });
  textAt('can’t add to 0', 510, 700, t, wt('s1', /negative/i), 28, C.muted, 800);
  pillAt('always 0', 510, 820, t, wt('s6', /zero/i), 46, C.good, '#fff');
}
function sCheck(t) {
  textAt('a, b, c = 1, 2, −3', 510, 250, t, wt('chk1', /one/i), 46, C.ink, 900);
  textAt('abc = −6  →  −1', 510, 320, t, wt('chk2', /product/i), 32, C.muted, 800);
  textAt('1 + 1 − 1 − 1 = 0', 510, 390, t, wt('chk2', /zero/i), 46, C.accent, 900);
  textAt('a, b, c = −1, −2, 3', 510, 530, t, wt('chk3', /minus/i), 46, C.ink, 900);
  textAt('abc = 6  →  +1', 510, 600, t, wt('chk3', /positive/i), 32, C.muted, 800);
  textAt('−1 − 1 + 1 + 1 = 0', 510, 670, t, wt('chk4', /Zero/i), 46, C.accent, 900);
  pillAt('0 both times  ✓', 510, 800, t, wt('chk4', /checks/i), 40, C.good, '#fff');
}
function yourTurn(t) {
  textAt('x + y + z = 0', 510, 260, t, wt('try', /zero/i), 60, C.ink, 900);
  A(prog(t, wt('try2', /values/i) - .2, .5), () => sumExpr(510, 420, 58, ['x', 'y', 'z']));
  textAt('= ?', 510, 560, t, wt('try2', /take/i), 56, C.bad, 900);
  textAt('+ + −  →  1 + 1 − 1 = 1', 510, 650, t, wt('ans1', /positives/i), 38, C.accent, 900);
  textAt('− − +  →  −1 − 1 + 1 = −1', 510, 720, t, wt('ans1', /negatives/i), 38, C.accent, 900);
  pillAt('1 or −1', 510, 830, t, wt('ans2', /possible/i), 46, C.good, '#fff');
}
const DRAW = { hook: challenge, strat1: strategy, s1: solution, chk1: sCheck, try: yourTurn };
""")

# ---------------------------------------------------------------- 15  2017 #22
r15 = Fr(2 * 30, 5 + 13); check((r15, (12 - r15) ** 2 == 8 ** 2 + r15 ** 2), (Fr(10, 3), True))            # (D)
check((Fr(60, 13), Fr(5 + 12 - 13, 2)), (Fr(60, 13), 2))
rt = Fr(2 * 24, 6 + 10); check((rt, (8 - rt) ** 2 == 4 ** 2 + rt ** 2), (3, True))
video(id="amc-15", slug="semicircle-in-a-right-triangle", year=2017, num=22, answer="D",
  title="The Radius of a Semicircle in a 5-12-13 Triangle", idea="Find the area two ways",
  big="don't hunt for the center. Cut the triangle along B and the center O: both pieces have height r. So ½·5·r + ½·13·r = 30, which gives 9r = 30 and r = 10/3.",
  tags=["geometry", "triangles", "circles", "area", "tangent lines", "Pythagorean theorem"],
  lines=[("hook", "A semicircle sits snugly inside a right triangle, touching two sides. How big is its radius?"),
         ("q1", "This one is from the twenty seventeen A M C eight. In right triangle A B C, the right angle is at C."),
         ("q2", "A C is twelve and B C is five. A semicircle on side A C touches the other two sides."),
         ("q3", "What is its radius? The choices are fractions, from seven sixths up to sixty thirteenths."),
         ("strat1", "Now, before we calculate anything, let's think. What makes this problem hard?"),
         ("strat2", "Finding the center directly takes coordinates or tricky angle facts. That's a lot of work."),
         ("strat3", "So let's change the question. Can we find the triangle's area in two different ways?"),
         ("strat4", "Draw a line from B to the center. It cuts the triangle into two pieces, and the radius is the height of both."),
         ("strat5", "Add the two pieces' areas, set that equal to the whole area, and solve for the radius."),
         ("s1", "Okay, step one. The hypotenuse A B is thirteen, from the five, twelve, thirteen right triangle."),
         ("s2", "The whole triangle has area half of five times twelve, which is thirty."),
         ("s3", "Next, step two. Call the center O. Triangles O B C and O B A have bases five and thirteen, and both have height r."),
         ("s4", "So their areas add up to half of five r, plus half of thirteen r. That's nine r."),
         ("s5", "Then, step three. Nine r equals thirty, so r is thirty divided by nine, which is ten thirds."),
         ("s6", "The radius is ten thirds. Answer D."),
         ("chk1", "Now, let's check with tangent lengths. From B, both tangent segments are equal, so each is five."),
         ("chk2", "That leaves eight from A to where the semicircle touches the hypotenuse."),
         ("chk3", "The radius meets the hypotenuse at a right angle. So twelve minus r, squared, equals eight squared plus r squared."),
         ("chk4", "That gives twenty four r equals eighty, so r is ten thirds. Same answer!"),
         ("m1", "A common mistake: using the height from C to the hypotenuse. That's sixty thirteenths, answer E, but it isn't the radius."),
         ("m2", "Another trap: forgetting the second piece. Half of five r equals thirty gives twelve, which is far too big."),
         ("try", "Now, your turn. A right triangle has legs eight and six, with a semicircle on the leg of length eight."),
         ("try2", "Now, the semicircle touches the other two sides. What is its radius?"),
         ("pause", "Pause the video now and try it yourself!"),
         ("ans1", "Okay, the hypotenuse is ten, and the area is twenty four. The two pieces give half of six r plus half of ten r."),
         ("ans2", "That's eight r equals twenty four, so the radius is three."),
         ("recap", "Let's recap. When a length is hard to find, write an area two ways. The unknown often falls right out."),
         ("cta", CTA_LINE)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[
              dict(at="hook", word="radius", kind="note", text="A semicircle inside a right triangle: its radius?"),
              dict(at="q1", word="angle", kind="bullet", text="Right triangle ABC, right angle at C"),
              dict(at="q2", word="five", kind="bullet", text="AC = 12, BC = 5"),
              dict(at="q2", word="touches", kind="bullet", text="Semicircle on AC touches AB and BC"),
              dict(at="q3", word="fractions", kind="note", text="(A) 7/6  (B) 13/5  (C) 59/18  (D) 10/3  (E) 60/13")]),
          dict(from_="strat1", section="STRATEGY", head="Don't hunt for the center. Find the area two ways.", wide=True, items=[
              dict(at="strat2", kind="warn", text="✗ Slow way: coordinates or angle facts for the center"),
              dict(at="strat4", word="height", kind="good", text="Cut from B to the center: r is the height of both pieces"),
              dict(at="strat5", word="whole", kind="good", text="piece + piece = whole area")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Area two ways", items=[
              dict(at="s1", word="thirteen", text="AB = 13  (5-12-13)"),
              dict(at="s2", word="thirty", text="Area = ½ × 5 × 12 = 30"),
              dict(at="s3", word="thirteen", text="Pieces OBC (base 5) and OBA (base 13), height r"),
              dict(at="s4", word="nine", text="½·5r + ½·13r = 9r"),
              dict(at="s5", word="thirds", text="9r = 30 → r = 10/3"),
              dict(at="s6", word="Answer", kind="answer", text="(D) 10/3")]),
          dict(from_="chk1", section="CHECK ANOTHER WAY", head="Check with tangent lengths", items=[
              dict(at="chk1", word="five", text="Tangents from B: 5 and 5"),
              dict(at="chk2", word="eight", text="A to the touch point: 13 − 5 = 8"),
              dict(at="chk3", word="equals", text="(12 − r)² = 8² + r²"),
              dict(at="chk4", word="Same", kind="good", text="24r = 80 → r = 10/3  ✓")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[
              dict(at="m1", word="sixty", kind="warn", text="✗ Used the height from C: 60/13, answer (E)"),
              dict(at="m2", word="twelve", kind="warn", text="✗ Forgot a piece: ½·5r = 30 gives r = 12")]),
          dict(from_="try", section="YOUR TURN", pause=True, items=[
              dict(at="try", word="semicircle", kind="bullet", text="Right triangle, legs 8 and 6; semicircle on the 8 leg"),
              dict(at="try2", word="radius", kind="bullet", text="It touches the other two sides: radius?"),
              dict(at="ans1", word="pieces", text="Area 24 = ½·6r + ½·10r = 8r"),
              dict(at="ans2", word="three", kind="answer", text="r = 3")]),
          dict(from_="recap", section="RECAP", items=[
              dict(at="recap", word="ways", kind="good", text="Hard length? Write an area two ways."),
              dict(at="recap", word="out", kind="note", text="The unknown often falls right out.")])],
  sfx=[("strat3", "area", "pop"), ("strat4", "height", "whoosh")],
  js=r"""
/* right triangle: A left, C right angle, B above C; semicircle centred on AC */
function geo(ax, ay, sc, a, b) { const c = Math.hypot(a, b), r = a * b / (b + c), Pa = [ax, ay], Pc = [ax + a * sc, ay], Pb = [ax + a * sc, ay - b * sc], O = [Pc[0] - r * sc, ay];
  const dx = Pb[0] - Pa[0], dy = Pb[1] - Pa[1], u = ((O[0] - Pa[0]) * dx + (O[1] - Pa[1]) * dy) / (dx * dx + dy * dy); return { Pa, Pb, Pc, O, R: r * sc, Tp: [Pa[0] + u * dx, Pa[1] + u * dy], sc }; }
function drawTri(G, semK = 1, labels = true) { poly([G.Pa, G.Pb, G.Pc], '#f6f2fd', C.ink, 4); rightMark(G.Pc[0], G.Pc[1], -1, 0, 0, -1, 22);
  if (semK > 0) { ctx.beginPath(); ctx.arc(G.O[0], G.O[1], G.R, Math.PI, Math.PI + Math.PI * clamp(semK)); ctx.strokeStyle = C.accent; ctx.lineWidth = 5; ctx.stroke(); }
  if (labels) { text('A', G.Pa[0] - 28, G.Pa[1] + 6, 30, C.ink, 900); text('B', G.Pb[0] + 26, G.Pb[1] - 10, 30, C.ink, 900); text('C', G.Pc[0] + 26, G.Pc[1] + 10, 30, C.ink, 900); } }
function piece(G, which, k, col) { A(k * .9, () => poly(which === 'c' ? [G.O, G.Pb, G.Pc] : [G.Pa, G.Pb, G.O], col, null, 0)); }
function radii(G, k, col = C.good) { if (k <= 0) return; seg(G.O, G.Pc, k, 6, col); seg(G.O, G.Tp, k, 6, col); dot(G.O[0], G.O[1], 8, C.ink); }
function challenge(t) {
  const G = geo(170, 760, 50, 12, 5);
  A(prog(t, T('hook'), .4), () => drawTri(G, prog(t, wt('hook', /semicircle/i) - .2, .8), t > wt('q1', /triangle/i)));
  textAt('12', 470, 805, t, wt('q2', /twelve/i), 34, C.accent, 900); textAt('5', 805, 635, t, wt('q2', /five/i), 34, C.accent, 900);
  pillAt('r = ?', 470, 400, t, wt('q3', /radius/i), 40, C.bad, '#fff');
}
function strategy(t) {
  A(win(t, T('strat2'), T('strat3') + .3, .3, .4), () => { text('center = ( ? , ? )   ·   angle bisector?   ·   coordinates?', 960, 300, 42, C.bad, 900); text('a lot of work', 960, 380, 36, C.muted, 800); });
  A(win(t, wt('strat3', /area/i) - .3, T('strat4') + .2, .3, .3), () => S(1150, 330, pop(t, wt('strat3', /area/i) - .3), () => pill('Area two ways', 0, 0, 56, C.gold, C.ink)));
  const G = geo(240, 580, 30, 12, 5);
  A(prog(t, wt('strat3', /area/i) - .3, .4), () => { piece(G, 'c', prog(t, wt('strat4', /pieces/i) - .2, .4), 'rgba(242,183,5,.4)'); piece(G, 'a', prog(t, wt('strat4', /pieces/i), .4), 'rgba(106,63,208,.2)');
    drawTri(G, 1); seg(G.Pb, G.O, prog(t, wt('strat4', /line/i) - .2, .5), 4, C.ink, [10, 8]); radii(G, prog(t, wt('strat4', /height/i) - .2, .5));
    A(prog(t, wt('strat4', /height/i), .3), () => { text('r', (G.O[0] + G.Pc[0]) / 2, G.O[1] + 30, 30, C.good, 900); text('r', (G.O[0] + G.Tp[0]) / 2 - 18, (G.O[1] + G.Tp[1]) / 2 - 6, 30, C.good, 900); }); });
  textAt('piece 1  +  piece 2  =  whole triangle', 1250, 300, t, wt('strat5', /Add/i), 40, C.ink, 900);
  pillAt('then solve for r', 1250, 410, t, wt('strat5', /solve/i), 38, C.good, '#fff');
}
function solution(t) {
  const G = geo(170, 760, 50, 12, 5);
  piece(G, 'c', prog(t, wt('s3', /five/i) - .2, .4), 'rgba(242,183,5,.4)'); piece(G, 'a', prog(t, wt('s3', /thirteen/i) - .2, .4), 'rgba(106,63,208,.2)');
  drawTri(G, 1); text('12', 470, 805, 34, C.accent, 900); text('5', 805, 635, 34, C.accent, 900);
  textAt('13', 440, 600, t, wt('s1', /thirteen/i), 34, C.accent, 900);
  seg(G.Pb, G.O, prog(t, wt('s3', /center/i) - .2, .4), 4, C.ink, [10, 8]); radii(G, prog(t, wt('s3', /height/i) - .2, .4));
  A(prog(t, wt('s3', /center/i), .3), () => text('O', G.O[0], G.O[1] + 34, 28, C.ink, 900));
  textAt('area = ½ × 5 × 12 = 30', 450, 250, t, wt('s2', /thirty/i), 36, C.ink, 900);
  textAt('½·5·r + ½·13·r = 9r', 450, 320, t, wt('s4', /nine/i), 36, C.accent, 900);
  textAt('9r = 30', 450, 390, t, wt('s5', /thirty/i), 36, C.ink, 900);
  pillAt('r = 10/3', 450, 870, t, wt('s5', /thirds/i), 42, C.good, '#fff');
}
function sCheck(t) {
  const G = geo(170, 760, 50, 12, 5); drawTri(G, 1); A(1 - prog(t, wt('chk3', /right/i) - .2, .3), () => text('12', 470, 805, 34, C.muted, 900));
  const k1 = prog(t, wt('chk1', /tangent/i) - .2, .6); seg(G.Pb, G.Pc, k1, 9, C.gold); seg(G.Pb, G.Tp, k1, 9, C.gold);
  A(k1, () => { text('5', 805, 635, 34, C.gold, 900); text('5', (G.Pb[0] + G.Tp[0]) / 2 - 22, (G.Pb[1] + G.Tp[1]) / 2 - 26, 34, C.gold, 900); });
  const k2 = prog(t, wt('chk2', /eight/i) - .2, .6); seg(G.Pa, G.Tp, k2, 9, C.accent);
  A(k2, () => text('8', (G.Pa[0] + G.Tp[0]) / 2 - 22, (G.Pa[1] + G.Tp[1]) / 2 - 26, 34, C.accent, 900));
  const k3 = prog(t, wt('chk3', /right/i) - .2, .5); seg(G.O, G.Tp, k3, 6, C.good); seg(G.Pa, G.O, k3, 6, C.bad);
  A(k3, () => { dot(G.O[0], G.O[1], 8, C.ink); text('r', (G.O[0] + G.Tp[0]) / 2 + 20, (G.O[1] + G.Tp[1]) / 2, 30, C.good, 900); text('12 − r', (G.Pa[0] + G.O[0]) / 2, G.O[1] + 40, 30, C.bad, 900); });
  textAt('(12 − r)² = 8² + r²', 450, 250, t, wt('chk3', /equals/i), 40, C.ink, 900);
  textAt('144 − 24r = 64', 450, 320, t, wt('chk4', /twenty/i), 36, C.ink, 900);
  pillAt('r = 10/3  ✓', 450, 400, t, wt('chk4', /Same/i), 38, C.good, '#fff');
}
function yourTurn(t) {
  const G = geo(170, 760, 60, 8, 6);
  A(prog(t, wt('try', /triangle/i) - .2, .4), () => { drawTri(G, prog(t, wt('try', /semicircle/i) - .2, .7)); text('8', 410, 805, 34, C.accent, 900); text('6', 685, 580, 34, C.accent, 900); });
  A(win(t, wt('try2', /radius/i) - .2, wt('ans2', /three/i) - .1, .3, .2), () => S(300, 380, pop(t, wt('try2', /radius/i) - .2), () => pill('r = ?', 0, 0, 38, C.bad, '#fff')));
  textAt('10', 380, 555, t, wt('ans1', /ten/i), 34, C.accent, 900);
  piece(G, 'c', prog(t, wt('ans1', /pieces/i) - .2, .4), 'rgba(242,183,5,.4)'); piece(G, 'a', prog(t, wt('ans1', /pieces/i), .4), 'rgba(106,63,208,.2)');
  if (t > wt('ans1', /pieces/i)) { drawTri(G, 1, true); seg(G.Pb, G.O, 1, 4, C.ink, [10, 8]); }
  textAt('24 = ½·6r + ½·10r = 8r', 450, 250, t, wt('ans1', /pieces/i), 36, C.ink, 900);
  A(prog(t, wt('ans2', /three/i) - .1, .3), () => { radii(G, 1); S(300, 380, pop(t, wt('ans2', /three/i) - .1), () => pill('r = 3', 0, 0, 40, C.good, '#fff')); });
}
const DRAW = { hook: challenge, strat1: strategy, s1: solution, chk1: sCheck, try: yourTurn };
""")

# ---------------------------------------------------------------- 16  2018 #22
def shoelace(P): return abs(sum(P[i][0] * P[(i + 1) % len(P)][1] - P[(i + 1) % len(P)][0] * P[i][1] for i in range(len(P)))) / 2
Aq, Bq, Cq, Dq, Eq, Fq = (0, 6), (6, 6), (6, 0), (0, 0), (3, 0), (4, 2)
check((Fq[1] == 6 - Fq[0], Fq[1] == 2 * Fq[0] - 6), (True, True))
check((Fr(int(shoelace([Aq, Fq, Eq, Dq])), 36), 45 / Fr(5, 12), shoelace([Fq, Eq, Cq]), shoelace([Aq, Dq, Eq]), shoelace([Aq, Eq, Fq])), (Fr(5, 12), 108, 3, 9, 6))   # (B)
check((Fr(int(2 * shoelace([Aq, (3, 3), Eq, Dq])), 72), 45 / Fr(3, 8), Fr(int(shoelace([Aq, Bq, Fq])), 36), 20 * 3), (Fr(3, 8), 120, Fr(1, 3), 60))
video(id="amc-16", slug="square-midpoint-and-a-diagonal", year=2018, num=22, answer="B",
  title="A Square, a Midpoint and a Diagonal: Find the Area", idea="Similar triangles give the ratios",
  big="locate F first. Triangles FEC and FBA are similar with ratio 1 : 2, so F is ⅓ of a side above CD. Then FEC is 1/12 of the square, AFED is ½ − 1/12 = 5/12, and 45 ÷ 5/12 = 108.",
  tags=["geometry", "similar triangles", "squares", "area", "ratios", "coordinates"],
  lines=[("hook", "A square, a diagonal, and a line to a midpoint. One piece has area forty five. How big is the square?"),
         ("q1", "This one is from the twenty eighteen A M C eight. E is the midpoint of side C D of square A B C D."),
         ("q2", "Segment B E meets diagonal A C at point F. Quadrilateral A F E D has area forty five."),
         ("q3", "What is the area of the square? The choices are one hundred, one oh eight, one twenty, one thirty five, or one forty four."),
         ("strat1", "Now, before we calculate anything, let's think. What makes this problem hard?"),
         ("strat2", "Quadrilateral A F E D is an odd shape. There's no simple formula for its area."),
         ("strat3", "So let's change the question. Where exactly is F? Look for similar triangles."),
         ("strat4", "Triangles F E C and F B A have the same angles. And E C is half of A B."),
         ("strat5", "So F is twice as far from A B as from C D. That turns every area into a fraction of the square."),
         ("s1", "Okay, step one. Since E C is half of A B, F splits A C in the ratio two to one."),
         ("s2", "So F's height above side C D is one third of the side."),
         ("s3", "Next, step two. Triangle A C D is half the square. Triangle F E C has base half a side and height one third."),
         ("s4", "That makes triangle F E C one twelfth of the square. So A F E D is one half minus one twelfth."),
         ("s5", "Then, step three. That's five twelfths of the square, and it equals forty five."),
         ("s6", "So one twelfth is nine, and the whole square is one hundred eight. Answer B."),
         ("chk1", "Now, let's check with a grid. Make the side six, so the square's area is thirty six."),
         ("chk2", "Then F sits two units above C D. Triangle A D E has area nine, and triangle A E F has area six."),
         ("chk3", "So A F E D is fifteen out of thirty six, which is five twelfths. It checks out!"),
         ("m1", "A common mistake: assuming F is the center of the square. Then the shape is three eighths of the square, giving one twenty, answer C."),
         ("m2", "Another trap: taking A F E D as half the square. That gives ninety, which isn't even a choice."),
         ("try", "Now, your turn. Same square, same points E and F."),
         ("try2", "Now, triangle A B F has area twenty. What is the area of the square?"),
         ("pause", "Pause the video now and try it yourself!"),
         ("ans1", "Okay, F is two thirds of a side below A B. So triangle A B F is half a side times two thirds."),
         ("ans2", "That's one third of the square. So the square has area sixty."),
         ("recap", "Let's recap. When a point sits where two lines cross, look for similar triangles. Their ratio tells you where it is."),
         ("cta", CTA_LINE)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[
              dict(at="hook", word="square", n=1, kind="note", text="AFED has area 45: area of the square?"),
              dict(at="q1", word="midpoint", kind="bullet", text="E is the midpoint of CD in square ABCD"),
              dict(at="q2", word="F", kind="bullet", text="BE meets diagonal AC at F"),
              dict(at="q2", word="forty", kind="bullet", text="Area of AFED = 45"),
              dict(at="q3", word="choices", kind="note", text="(A) 100  (B) 108  (C) 120  (D) 135  (E) 144")]),
          dict(from_="strat1", section="STRATEGY", head="Locate F first: look for similar triangles.", wide=True, items=[
              dict(at="strat2", kind="warn", text="✗ No simple formula for AFED"),
              dict(at="strat4", word="half", kind="good", text="△FEC ~ △FBA, and EC = ½ AB"),
              dict(at="strat5", word="twice", kind="good", text="F is twice as far from AB as from CD")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Find F, then the areas", items=[
              dict(at="s1", word="ratio", text="AF : FC = 2 : 1"),
              dict(at="s2", word="third", text="F is ⅓ of a side above CD"),
              dict(at="s3", word="third", text="△ACD = ½;  △FEC: base ½, height ⅓"),
              dict(at="s4", word="minus", text="△FEC = 1/12, so AFED = ½ − 1/12"),
              dict(at="s5", word="forty", text="AFED = 5/12 of the square = 45"),
              dict(at="s6", word="Answer", kind="answer", text="(B) 108")]),
          dict(from_="chk1", section="CHECK ANOTHER WAY", head="Check on a 6 × 6 grid", items=[
              dict(at="chk1", word="thirty", text="Side 6, area 36"),
              dict(at="chk2", word="six", text="△ADE = 9,  △AEF = 6"),
              dict(at="chk3", word="checks", kind="good", text="15/36 = 5/12  ✓")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[
              dict(at="m1", word="twenty", kind="warn", text="✗ F at the center → 3/8 of the square → 120, answer (C)"),
              dict(at="m2", word="ninety", kind="warn", text="✗ AFED is not half: that gives 90")]),
          dict(from_="try", section="YOUR TURN", pause=True, items=[
              dict(at="try", word="Same", kind="bullet", text="Same square, same E and F"),
              dict(at="try2", word="twenty", kind="bullet", text="△ABF has area 20: area of the square?"),
              dict(at="ans1", word="thirds", n=1, text="△ABF = ½ × side × ⅔ side"),
              dict(at="ans2", word="sixty", kind="answer", text="⅓ of the square = 20 → 60")]),
          dict(from_="recap", section="RECAP", items=[
              dict(at="recap", word="similar", kind="good", text="Point where two lines cross? Look for similar triangles."),
              dict(at="recap", word="ratio", kind="note", text="Their ratio tells you where it is.")])],
  sfx=[("strat3", "similar", "pop"), ("strat5", "twice", "whoosh")],
  js=r"""
function sq(x0, y0, s) { return { A: [x0, y0], B: [x0 + s, y0], C: [x0 + s, y0 + s], D: [x0, y0 + s], E: [x0 + s / 2, y0 + s], F: [x0 + 2 * s / 3, y0 + 2 * s / 3], s }; }
function drawSq(P, kAC = 1, kBE = 1, lab = true, size = 30) {
  poly([P.A, P.B, P.C, P.D], null, C.ink, 4); seg(P.A, P.C, kAC, 4, C.ink); seg(P.B, P.E, kBE, 4, C.ink);
  if (lab) { const L = [['A', P.A, -22, -20], ['B', P.B, 22, -20], ['C', P.C, 22, 24], ['D', P.D, -22, 24], ['E', P.E, 0, 34]]; L.forEach(([s, p, dx, dy]) => text(s, p[0] + dx, p[1] + dy, size, C.ink, 900));
    if (kAC >= 1 && kBE >= 1) { dot(P.F[0], P.F[1], 7, C.ink); text('F', P.F[0] + 26, P.F[1] + 4, size, C.ink, 900); } } }
const GOLDF = 'rgba(242,183,5,.45)', PURF = 'rgba(106,63,208,.2)', REDF = 'rgba(224,82,74,.3)';
function fill(pts, col, k) { A(k, () => poly(pts, col, null, 0)); }
function challenge(t) {
  const P = sq(240, 290, 520);
  fill([P.A, P.F, P.E, P.D], GOLDF, prog(t, wt('hook', /forty/i) - .2, .5));
  A(prog(t, T('hook'), .4), () => drawSq(P, prog(t, wt('hook', /diagonal/i) - .2, .5), prog(t, wt('hook', /midpoint/i) - .2, .5), t > wt('q1', /midpoint/i)));
  textAt('45', 360, 650, t, wt('hook', /forty/i), 56, C.ink, 900);
  pillAt('square = ?', 560, 360, t, wt('q3', /area/i), 38, C.bad, '#fff');
}
function strategy(t) {
  A(win(t, T('strat2'), T('strat3') + .3, .3, .4), () => { text('AFED: four sides, no simple formula', 1150, 300, 44, C.bad, 900); });
  A(win(t, wt('strat3', /Where/i) - .3, T('strat4') + .2, .3, .3), () => S(1150, 330, pop(t, wt('strat3', /Where/i) - .3), () => pill('Where exactly is F?', 0, 0, 54, C.gold, C.ink)));
  const P = sq(320, 235, 330);
  fill([P.A, P.F, P.E, P.D], GOLDF, win(t, T('strat2'), T('strat3'), .3, .3));
  fill([P.F, P.E, P.C], PURF, prog(t, wt('strat4', /Triangles/i) - .2, .4)); fill([P.F, P.B, P.A], REDF, prog(t, wt('strat4', /Triangles/i) + .3, .4));
  drawSq(P, 1, 1, true, 24);
  const k4 = prog(t, wt('strat4', /half/i) - .2, .4); seg(P.E, P.C, k4, 9, C.accent); seg(P.A, P.B, k4, 9, C.bad);
  textAt('△FEC ~ △FBA', 1150, 290, t, wt('strat4', /angles/i), 48, C.ink, 900);
  textAt('EC = ½ AB', 1150, 380, t, wt('strat4', /half/i), 44, C.accent, 900);
  const k5 = prog(t, wt('strat5', /twice/i) - .2, .5), x = P.B[0] + 40;
  A(k5, () => { line([[x, P.A[1]], [x, P.F[1]]], 6, C.bad); line([[x, P.F[1]], [x, P.C[1]]], 6, C.accent); line([[P.F[0], P.F[1]], [x, P.F[1]]], 3, C.muted, [6, 6]);
    text('2', x + 26, (P.A[1] + P.F[1]) / 2, 34, C.bad, 900); text('1', x + 26, (P.F[1] + P.C[1]) / 2, 34, C.accent, 900); });
  pillAt('F: 2 parts from AB, 1 part from CD', 1150, 490, t, wt('strat5', /twice/i), 36, C.good, '#fff');
}
function solution(t) {
  const P = sq(150, 330, 420), cx = 785;
  fill([P.A, P.C, P.D], PURF, win(t, wt('s3', /half/i) - .2, wt('s4', /minus/i), .3, .3));
  fill([P.F, P.E, P.C], REDF, prog(t, wt('s3', /base/i) - .2, .4));
  fill([P.A, P.F, P.E, P.D], GOLDF, prog(t, wt('s4', /minus/i) - .2, .5));
  drawSq(P);
  const k1 = prog(t, wt('s1', /ratio/i) - .2, .5); seg(P.A, P.F, k1, 8, C.bad); seg(P.F, P.C, k1, 8, C.accent);
  A(k1, () => { text('2', (P.A[0] + P.F[0]) / 2 + 22, (P.A[1] + P.F[1]) / 2 - 18, 32, C.bad, 900); text('1', (P.F[0] + P.C[0]) / 2 + 22, (P.F[1] + P.C[1]) / 2 - 18, 32, C.accent, 900); });
  A(prog(t, wt('s2', /third/i) - .2, .4), () => { line([[P.F[0], P.F[1]], [P.F[0], P.C[1]]], 4, C.good, [8, 6]); text('⅓', P.F[0] - 26, (P.F[1] + P.C[1]) / 2, 32, C.good, 900); });
  textAt('△FEC = ½ · ½ · ⅓ = 1/12', cx, 380, t, wt('s4', /twelfth/i), 28, C.ink, 900);
  textAt('AFED = ½ − 1/12', cx, 450, t, wt('s4', /minus/i), 28, C.ink, 900);
  textAt('= 5/12 of the square', cx, 510, t, wt('s5', /five/i), 28, C.accent, 900);
  textAt('5/12 → 45', cx, 590, t, wt('s5', /forty/i), 28, C.ink, 900);
  textAt('1/12 → 9', cx, 650, t, wt('s6', /nine/i), 28, C.ink, 900);
  pillAt('12 × 9 = 108', cx, 760, t, wt('s6', /hundred/i), 40, C.good, '#fff');
}
function sCheck(t) {
  const P = sq(150, 330, 420), u = 70, cx = 785;
  A(prog(t, wt('chk1', /grid/i) - .2, .5), () => { for (let i = 1; i < 6; i++) { line([[150 + i * u, 330], [150 + i * u, 750]], 2, '#ddd5ef'); line([[150, 330 + i * u], [570, 330 + i * u]], 2, '#ddd5ef'); } });
  fill([P.A, P.D, P.E], GOLDF, prog(t, wt('chk2', /nine/i) - .2, .4)); fill([P.A, P.E, P.F], PURF, prog(t, wt('chk2', /six/i) - .2, .4));
  drawSq(P);
  textAt('9', 230, 640, t, wt('chk2', /nine/i), 44, C.ink, 900); textAt('6', 315, 565, t, wt('chk2', /six/i), 44, C.accent, 900);
  textAt('side 6 → area 36', cx, 390, t, wt('chk1', /thirty/i), 28, C.ink, 900);
  textAt('F: 2 units above CD', cx, 460, t, wt('chk2', /two/i), 28, C.muted, 800);
  textAt('9 + 6 = 15', cx, 540, t, wt('chk3', /fifteen/i), 28, C.ink, 900);
  textAt('15/36 = 5/12', cx, 610, t, wt('chk3', /twelfths/i), 28, C.accent, 900);
  pillAt('it checks out  ✓', cx, 710, t, wt('chk3', /checks/i), 36, C.good, '#fff');
}
function yourTurn(t) {
  const P = sq(150, 330, 420), cx = 785;
  fill([P.A, P.B, P.F], GOLDF, prog(t, wt('try2', /twenty/i) - .2, .4));
  A(prog(t, T('try') - .1, .4), () => drawSq(P));
  textAt('20', 330, 420, t, wt('try2', /twenty/i), 46, C.ink, 900);
  textAt('square = ?', cx, 420, t, wt('try2', /area/i, 1), 38, C.bad, 900);
  A(prog(t, wt('ans1', /thirds/i) - .2, .4), () => { line([[P.F[0], P.A[1]], [P.F[0], P.F[1]]], 4, C.good, [8, 6]); text('⅔', P.F[0] + 26, (P.A[1] + P.F[1]) / 2, 32, C.good, 900); });
  textAt('△ABF = ½ · 1 · ⅔ = ⅓', cx, 520, t, wt('ans1', /thirds/i, 1), 28, C.accent, 900);
  pillAt('3 × 20 = 60', cx, 640, t, wt('ans2', /sixty/i), 42, C.good, '#fff');
}
const DRAW = { hook: challenge, strat1: strategy, s1: solution, chk1: sCheck, try: yourTurn };
""")

# ---------------------------------------------------------------- shared JS for fraction rows (batch 4)
FRAC_JS = r"""
function frac(n, d, x, y, s, col = C.ink) { const w = Math.max(tw(n, s, 900), tw(d, s, 900)) + 14; text(n, x, y - s * .58, s, col, 900); line([[x - w / 2, y], [x + w / 2, y]], 4, col); text(d, x, y + s * .62, s, col, 900); }
/* a row of fractions [n, d] and plain strings; strikes = [[tokenIndex, 'n'|'d'], ...] drawn with progress sk */
function row(tk, cx, y, s, col = C.ink, strikes = [], sk = 0) {
  const W = tk.map(v => Array.isArray(v) ? Math.max(tw(v[0], s, 900), tw(v[1], s, 900)) + 22 : tw(v, s, 900) + 20);
  let x = cx - W.reduce((a, b) => a + b, 0) / 2;
  tk.forEach((v, i) => { const c = x + W[i] / 2;
    if (Array.isArray(v)) { frac(v[0], v[1], c, y, s, col);
      if (sk > 0) strikes.filter(z => z[0] === i).forEach(([, part]) => { const yy = part === 'n' ? y - s * .58 : y + s * .62, hw = tw(part === 'n' ? v[0] : v[1], s, 900) / 2 + 6, k = clamp(sk);
        line([[c - hw, yy + s * .32], [lerp(c - hw, c + hw, k), yy + s * .32 - s * .64 * k]], 4, C.bad); }); }
    else text(v, c, y, s, col, 900);
    x += W[i]; });
}
"""

# ---------------------------------------------------------------- 17  2019 #17
from math import prod as _prod
P17 = _prod(Fr(k * (k + 2), (k + 1) ** 2) for k in range(1, 99))
check((P17, Fr(1, 99) * Fr(100, 2)), (Fr(50, 99), Fr(50, 99)))                            # (B)
check((Fr(3, 4) * Fr(8, 9), Fr(1, 3) * Fr(4, 2), Fr(98 * 100, 99 * 99) < 1, Fr(9800, 9801)), (Fr(2, 3), Fr(2, 3), True, Fr(9800, 9801)))
check((_prod(Fr(k * (k + 2), (k + 1) ** 2) for k in range(1, 10)), Fr(1, 10) * Fr(11, 2)), (Fr(11, 20), Fr(11, 20)))
video(id="amc-17", slug="the-collapsing-product", year=2019, num=17, answer="B",
  title="98 Fractions That Collapse to 50/99", idea="Let neighbors cancel",
  big="split each factor k(k + 2)/(k + 1)² into k/(k + 1) × (k + 2)/(k + 1). Each chain telescopes: 1/2 × 2/3 × … × 98/99 = 1/99 and 3/2 × 4/3 × … × 100/99 = 100/2 = 50. The product is 50/99.",
  tags=["algebra", "telescoping", "fractions", "products", "patterns", "cancellation"],
  lines=[("hook", "Ninety eight fractions multiplied together, each one just under one. What does the whole product equal?"),
         ("q1", "This one is from the twenty nineteen A M C eight. Each factor is k times k plus two, over k plus one squared."),
         ("q2", "It starts with one times three over two times two, and ends with ninety eight times one hundred over ninety nine times ninety nine."),
         ("q3", "What is the value of the product? Look at the five choices on screen."),
         ("strat1", "Now, before we calculate anything, let's think. What makes this problem hard?"),
         ("strat2", "Multiplying ninety eight fractions one by one would take forever, and the numbers get huge."),
         ("strat3", "So let's change the question. Can we split each factor so that neighbors cancel?"),
         ("strat4", "Each factor is k over k plus one, times k plus two over k plus one. That gives two chains of fractions."),
         ("strat5", "In each chain, every top number cancels a bottom number next door. Almost everything disappears."),
         ("s1", "Okay, step one. The first chain is one half, times two thirds, times three fourths, and so on, up to ninety eight over ninety nine."),
         ("s2", "Each top cancels the bottom before it. Only the first top and the last bottom survive: one over ninety nine."),
         ("s3", "Next, step two. The second chain is three halves, times four thirds, and so on, up to one hundred over ninety nine."),
         ("s4", "Again, neighbors cancel. Only one hundred on top and two on the bottom survive. That's fifty."),
         ("s5", "Then, step three. Multiply the chains: one over ninety nine, times fifty, is fifty over ninety nine."),
         ("s6", "So the product is fifty over ninety nine. Answer B."),
         ("chk1", "Now, let's check the shortcut on a short product: just the first two factors."),
         ("chk2", "Three fourths times eight over nine is twenty four over thirty six, which is two thirds."),
         ("chk3", "The shortcut says one over three, times four over two. That's also two thirds. It checks out!"),
         ("m1", "A common mistake: thinking the product is close to one because every factor is. Tiny shortfalls pile up to about one half."),
         ("m2", "Another trap: looking only at the last factor, ninety eight hundred over ninety eight hundred one. That's answer C."),
         ("try", "Now, your turn. Use the same kind of product, but stop at nine times eleven over ten times ten."),
         ("try2", "Now, what does the product equal?"),
         ("pause", "Pause the video now and try it yourself!"),
         ("ans1", "Okay, the first chain collapses to one over ten. The second chain collapses to eleven over two."),
         ("ans2", "So, the product is eleven over twenty."),
         ("recap", "Let's recap. When a long product looks scary, split each piece so that neighbors cancel. Then watch it collapse."),
         ("cta", CTA_LINE)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[
              dict(at="hook", word="product", kind="note", text="98 factors, each just under 1: the product?"),
              dict(at="q1", word="factor", kind="bullet", text="Each factor: k(k + 2) / (k + 1)²"),
              dict(at="q2", word="ends", kind="bullet", text="From (1·3)/(2·2) to (98·100)/(99·99)"),
              dict(at="q3", word="choices", kind="note", text="(A) 1/2  (B) 50/99  (C) 9800/9801  (D) 100/99  (E) 50")]),
          dict(from_="strat1", section="STRATEGY", head="Don't multiply. Let neighbors cancel.", wide=True, items=[
              dict(at="strat2", kind="warn", text="✗ Slow way: multiply 98 fractions one by one"),
              dict(at="strat4", word="chains", kind="good", text="k/(k + 1) × (k + 2)/(k + 1): two chains"),
              dict(at="strat5", word="disappears", kind="good", text="Each top cancels a bottom next door")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Two chains that collapse", items=[
              dict(at="s1", word="ninety", text="1/2 × 2/3 × 3/4 × … × 98/99"),
              dict(at="s2", word="nine", text="→ 1/99"),
              dict(at="s3", word="hundred", text="3/2 × 4/3 × … × 100/99"),
              dict(at="s4", word="fifty", text="→ 100/2 = 50"),
              dict(at="s5", word="fifty", n=1, text="1/99 × 50 = 50/99"),
              dict(at="s6", word="Answer", kind="answer", text="(B) 50/99")]),
          dict(from_="chk1", section="CHECK ANOTHER WAY", head="Test it on two factors", items=[
              dict(at="chk2", word="thirds", text="3/4 × 8/9 = 24/36 = 2/3"),
              dict(at="chk3", word="checks", kind="good", text="Shortcut: 1/3 × 4/2 = 2/3  ✓")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[
              dict(at="m1", word="half", kind="warn", text="✗ “Each factor ≈ 1, so the product ≈ 1”: it's about ½"),
              dict(at="m2", word="answer", kind="warn", text="✗ Only the last factor: 9800/9801, answer (C)")]),
          dict(from_="try", section="YOUR TURN", pause=True, items=[
              dict(at="try", word="stop", kind="bullet", text="Same product, stopping at (9·11)/(10·10)"),
              dict(at="try2", word="equal", kind="bullet", text="What does it equal?"),
              dict(at="ans1", word="two", text="Chains: 1/10 and 11/2"),
              dict(at="ans2", word="twenty", kind="answer", text="11/20")]),
          dict(from_="recap", section="RECAP", items=[
              dict(at="recap", word="cancel", kind="good", text="Long product? Split each piece so neighbors cancel."),
              dict(at="recap", word="collapse", kind="note", text="Then watch it collapse.")])],
  sfx=[("strat3", "cancel", "pop"), ("strat5", "disappears", "whoosh")],
  js=FRAC_JS + r"""
const CH1 = [['1', '2'], '×', ['2', '3'], '×', ['3', '4'], '×', '…', '×', ['98', '99']], S1 = [[0, 'd'], [2, 'd'], [4, 'd'], [2, 'n'], [4, 'n'], [8, 'n']];
const CH2 = [['3', '2'], '×', ['4', '3'], '×', ['5', '4'], '×', '…', '×', ['100', '99']], S2 = [[0, 'n'], [2, 'n'], [4, 'n'], [2, 'd'], [4, 'd'], [8, 'd']];
function challenge(t) {
  A(prog(t, T('hook'), .5), () => row([['1·3', '2·2'], '×', ['2·4', '3·3'], '×', ['3·5', '4·4'], '×', '…', '×', ['98·100', '99·99']], 510, 330, 34));
  A(prog(t, wt('hook', /under/i) - .2, .5), () => { [['0.75', 205], ['0.89', 330], ['0.94', 455], ['0.9999', 760]].forEach(([s, x]) => text(s, x, 450, 26, C.muted, 800)); text('each one just under 1', 510, 510, 28, C.muted, 800); });
  pillAt('product = ?', 510, 640, t, wt('q3', /value/i), 40, C.bad, '#fff');
}
function strategy(t) {
  A(win(t, T('strat2'), T('strat3') + .3, .3, .4), () => { text('3/4 × 8/9 = 2/3,  × 15/16 = 5/8,  × 24/25 = 3/5,  × …', 960, 300, 44, C.bad, 900); text('98 of them…', 960, 380, 36, C.muted, 800); });
  A(win(t, wt('strat3', /cancel/i) - .3, T('strat4') + .2, .3, .3), () => S(960, 330, pop(t, wt('strat3', /cancel/i) - .3), () => pill('Can neighbors cancel?', 0, 0, 56, C.gold, C.ink)));
  A(prog(t, T('strat4') + .2, .5), () => row([['k(k+2)', '(k+1)²'], '=', ['k', 'k+1'], '×', ['k+2', 'k+1']], 600, 330, 46));
  A(prog(t, wt('strat4', /chains/i) - .2, .4), () => { text('chain 1', 700, 450, 28, C.accent, 900); text('chain 2', 900, 450, 28, C.accent, 900); });
  A(prog(t, T('strat5') - .1, .4), () => row([['1', '2'], '×', ['2', '3'], '×', ['3', '4'], '×', '…'], 1450, 330, 44, C.ink, [[0, 'd'], [2, 'd'], [2, 'n'], [4, 'n']], prog(t, wt('strat5', /cancels/i), .8)));
  pillAt('almost everything cancels', 1450, 470, t, wt('strat5', /disappears/i), 34, C.good, '#fff');
}
function solution(t) {
  A(prog(t, wt('s1', /half/i) - .2, .5), () => row(CH1, 360, 300, 38, C.ink, S1, prog(t, wt('s2', /cancels/i), 1)));
  textAt('= 1/99', 820, 300, t, wt('s2', /nine/i), 44, C.accent, 900);
  A(prog(t, wt('s3', /halves/i) - .2, .5), () => row(CH2, 360, 520, 38, C.ink, S2, prog(t, wt('s4', /cancel/i), 1)));
  textAt('= 100/2 = 50', 790, 520, t, wt('s4', /fifty/i), 40, C.accent, 900);
  textAt('1/99 × 50 = 50/99', 510, 700, t, wt('s5', /fifty/i, 1), 46, C.ink, 900);
  pillAt('50/99', 510, 820, t, wt('s6', /fifty/i), 46, C.good, '#fff');
}
function sCheck(t) {
  A(prog(t, wt('chk1', /two/i) - .2, .5), () => row([['1·3', '2·2'], '×', ['2·4', '3·3']], 510, 280, 44));
  A(prog(t, wt('chk2', /thirds/i) - .5, .5), () => row([['3', '4'], '×', ['8', '9'], '=', ['24', '36'], '=', ['2', '3']], 510, 440, 46));
  A(prog(t, wt('chk3', /shortcut/i), .5), () => row([['1', '3'], '×', ['4', '2'], '=', ['2', '3']], 510, 610, 46, C.accent));
  pillAt('same: 2/3  ✓', 510, 780, t, wt('chk3', /checks/i), 40, C.good, '#fff');
}
function yourTurn(t) {
  A(prog(t, wt('try', /stop/i) - .2, .5), () => row([['1·3', '2·2'], '×', ['2·4', '3·3'], '×', '…', '×', ['9·11', '10·10']], 510, 300, 38));
  textAt('= ?', 510, 420, t, wt('try2', /equal/i), 56, C.bad, 900);
  A(prog(t, wt('ans1', /ten/i) - .2, .5), () => row([['1', '2'], '×', '…', '×', ['9', '10'], '=', ['1', '10']], 510, 540, 36, C.accent));
  A(prog(t, wt('ans1', /two/i) - .2, .5), () => row([['3', '2'], '×', '…', '×', ['11', '10'], '=', ['11', '2']], 510, 670, 36, C.accent));
  pillAt('1/10 × 11/2 = 11/20', 510, 820, t, wt('ans2', /twenty/i), 42, C.good, '#fff');
}
const DRAW = { hook: challenge, strat1: strategy, s1: solution, chk1: sCheck, try: yourTurn };
""")

# ---------------------------------------------------------------- 18  2019 #22
check([p for p in (16, 20, 28, 36, 40) if Fr(100 + p, 100) * Fr(100 - p, 100) == Fr(84, 100)], [40])     # (E)
check((140 - Fr(40, 100) * 140, Fr(108, 100) * Fr(92, 100), [p for p in range(1, 100) if (100 + p) * (100 - p) == 9100]), (84, Fr(9936, 10000), [30]))
video(id="amc-18", slug="up-then-down-by-the-same-percent", year=2019, num=22, answer="E",
  title="Up, Then Down by the Same Percent: Ends at 84%", idea="Multipliers, not percents",
  big="up p% multiplies by (1 + p) and down p% multiplies by (1 − p). So (1 + p)(1 − p) = 1 − p² = 0.84, which gives p² = 0.16 and p = 0.4: 40%.",
  tags=["percents", "multipliers", "algebra", "difference of squares", "word problems", "money"],
  lines=[("hook", "Here's a puzzle. A price goes up by some percent, then down by the same percent, ending at eighty four percent. What's the percent?"),
         ("q1", "This one is from the twenty nineteen A M C eight. A store raised a shirt's price by a certain percent."),
         ("q2", "Then it lowered the new price by the same percent. The final price was eighty four percent of the original."),
         ("q3", "By what percent was the price raised and lowered? The choices are sixteen, twenty, twenty eight, thirty six, or forty."),
         ("strat1", "Now, before we calculate anything, let's think. What makes this problem hard?"),
         ("strat2", "It's tempting to work with percents directly. But up and down by the same percent don't cancel, so that gets confusing."),
         ("strat3", "So let's change the question. What do you multiply the price by at each step?"),
         ("strat4", "Going up by p percent multiplies by one plus p. Going down multiplies by one minus p."),
         ("strat5", "So the final price is the original, times one plus p, times one minus p. Now it's one equation."),
         ("s1", "Okay, step one. One plus p, times one minus p, must equal zero point eight four."),
         ("s2", "Next, step two. That product is one minus p squared. It's a difference of squares."),
         ("s3", "So p squared equals one minus zero point eight four, which is zero point one six."),
         ("s4", "Then, step three. P is the square root of zero point one six, which is zero point four."),
         ("s5", "That's forty percent. Answer E."),
         ("chk1", "Now, let's check with real dollars. Start the shirt at one hundred dollars."),
         ("chk2", "Up forty percent makes it one hundred forty dollars. Then forty percent of that is fifty six dollars."),
         ("chk3", "One hundred forty minus fifty six is eighty four dollars. That's eighty four percent. It checks out!"),
         ("m1", "A common mistake: one hundred minus eighty four is sixteen, so guess sixteen percent. That's answer A, but it's far too small."),
         ("m2", "Another trap: splitting the drop, eight percent each way. Up eight then down eight loses less than one percent."),
         ("try", "Now, your turn. A price goes up by some percent, then down by the same percent."),
         ("try2", "Now, it ends at ninety one percent of the original. What was the percent?"),
         ("pause", "Pause the video now and try it yourself!"),
         ("ans1", "Okay, one minus p squared is zero point nine one, so p squared is zero point zero nine."),
         ("ans2", "So, p is zero point three, which is thirty percent."),
         ("recap", "Okay, let's recap. For percent changes, turn each step into a multiplier. Then multiply, and the algebra gets easy."),
         ("recap2", "Now, remember: up and then down by the same percent always ends a little lower than where you started."),
         ("cta", CTA_LINE)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[
              dict(at="hook", word="percent", n=2, kind="note", text="Up p%, then down p%: ends at 84%. Find p."),
              dict(at="q1", word="raised", kind="bullet", text="Price raised by p%"),
              dict(at="q2", word="lowered", kind="bullet", text="Then lowered by the same p%"),
              dict(at="q2", word="eighty", kind="bullet", text="Final price = 84% of the original"),
              dict(at="q3", word="choices", kind="note", text="(A) 16  (B) 20  (C) 28  (D) 36  (E) 40")]),
          dict(from_="strat1", section="STRATEGY", head="Percents mislead. Use multipliers.", wide=True, items=[
              dict(at="strat2", kind="warn", text="✗ Up p% and down p% don't cancel"),
              dict(at="strat4", word="minus", kind="good", text="Up p% → × (1 + p),  down p% → × (1 − p)"),
              dict(at="strat5", word="equation", kind="good", text="Final = original × (1 + p)(1 − p)")]),
          dict(from_="s1", section="WORKED SOLUTION", head="One equation", items=[
              dict(at="s1", word="four", text="(1 + p)(1 − p) = 0.84"),
              dict(at="s2", word="squared", text="1 − p² = 0.84"),
              dict(at="s3", word="six", text="p² = 0.16"),
              dict(at="s4", word="four", text="p = 0.4"),
              dict(at="s5", word="Answer", kind="answer", text="(E) 40%")]),
          dict(from_="chk1", section="CHECK ANOTHER WAY", head="Try it on $100", items=[
              dict(at="chk2", word="fifty", text="$100 → $140,  40% of $140 = $56"),
              dict(at="chk3", word="checks", kind="good", text="$140 − $56 = $84  ✓")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[
              dict(at="m1", word="sixteen", n=1, kind="warn", text="✗ 100 − 84 = 16 → 16%, answer (A)"),
              dict(at="m2", word="less", kind="warn", text="✗ 8% each way: 1.08 × 0.92 = 0.9936, barely a drop")]),
          dict(from_="try", section="YOUR TURN", pause=True, items=[
              dict(at="try", word="same", kind="bullet", text="Up p%, then down the same p%"),
              dict(at="try2", word="ninety", kind="bullet", text="Ends at 91%: find p"),
              dict(at="ans1", word="nine", n=1, text="1 − p² = 0.91 → p² = 0.09"),
              dict(at="ans2", word="thirty", kind="answer", text="p = 0.3 → 30%")]),
          dict(from_="recap", section="RECAP", items=[
              dict(at="recap", word="multiplier", kind="good", text="Percent changes? Turn each step into a multiplier."),
              dict(at="recap", word="easy", kind="note", text="Then multiply, and the algebra gets easy.")])],
  sfx=[("strat3", "multiply", "pop"), ("strat4", "minus", "whoosh")],
  js=r"""
function bar(x, base, h, w, col, lab, k) { A(k, () => { const hh = h * easeOut(clamp(k)); rr(x - w / 2, base - hh, w, hh, 10); ctx.fillStyle = col; ctx.fill(); text(lab, x, base - hh - 26, 32, C.ink, 900); }); }
function hop(x1, x2, y, lab, k, col) { if (k <= 0) return; seg([x1, y], [x2, y], k, 5, col); if (k >= 1) arrowHead(x2, y, 0, 16, col); A(k, () => text(lab, (x1 + x2) / 2, y - 30, 30, col, 900)); }
function threeBars(t, base, unit, mid, end, endLab, t1, t2, t3) {
  bar(230, base, 100 * unit, 150, C.accent, '100%', prog(t, t1, .5));
  bar(510, base, mid * unit, 150, '#c9b8f0', '?', prog(t, t2, .5));
  bar(790, base, end * unit, 150, C.gold, endLab, prog(t, t3, .5));
  hop(310, 430, base - 120 * unit - 40, '+ p%', prog(t, t2, .5), C.good); hop(590, 710, base - 120 * unit - 40, '− p%', prog(t, t3, .5), C.bad);
}
function challenge(t) {
  threeBars(t, 780, 3.4, 120, 84, '84%', T('hook'), wt('hook', /up/i), wt('hook', /down/i));
  pillAt('p = ?', 510, 860, t, wt('q3', /percent/i), 40, C.bad, '#fff');
}
function strategy(t) {
  A(win(t, T('strat2'), T('strat3') + .3, .3, .4), () => { text('+ p%  then  − p%  =  no change?', 960, 300, 52, C.bad, 900); text('No: 10% up, then 10% down: 100 → 110 → 99', 960, 380, 38, C.muted, 800); });
  A(win(t, wt('strat3', /multiply/i) - .3, T('strat4') + .2, .3, .3), () => S(960, 330, pop(t, wt('strat3', /multiply/i) - .3), () => pill('What do you multiply by?', 0, 0, 54, C.gold, C.ink)));
  const bx = (s, x, k, col) => A(k, () => S(x, 300, backOut(clamp(k)), () => { rr(-150, -50, 300, 100, 22); ctx.fillStyle = '#fff'; ctx.fill(); ctx.strokeStyle = col; ctx.lineWidth = 5; ctx.stroke(); text(s, 0, 2, 42, C.ink, 900); }));
  const k0 = prog(t, T('strat4'), .4), k1 = prog(t, wt('strat4', /plus/i) - .2, .4), k2 = prog(t, wt('strat4', /minus/i) - .2, .4);
  bx('price', 330, k0, C.muted); bx('× (1 + p)', 760, k1, C.good); bx('× (1 − p)', 1190, k2, C.bad); bx('final', 1620, k2, C.gold);
  [[480, 610, k1], [910, 1040, k2], [1340, 1470, k2]].forEach(([a, b, k]) => { if (k > 0) { seg([a, 300], [b, 300], k, 5, C.muted); if (k >= 1) arrowHead(b, 300, 0, 14, C.muted); } });
  textAt('final = original × (1 + p)(1 − p)', 960, 450, t, wt('strat5', /times/i), 46, C.accent, 900);
}
function solution(t) {
  textAt('(1 + p)(1 − p) = 0.84', 510, 250, t, wt('s1', /equal/i), 46, C.ink, 900);
  textAt('1 − p² = 0.84', 510, 350, t, wt('s2', /squared/i), 46, C.accent, 900);
  textAt('difference of squares', 510, 410, t, wt('s2', /difference/i), 28, C.muted, 800);
  textAt('p² = 1 − 0.84 = 0.16', 510, 510, t, wt('s3', /six/i), 46, C.ink, 900);
  textAt('p = √0.16 = 0.4', 510, 610, t, wt('s4', /four/i), 46, C.ink, 900);
  pillAt('40%', 510, 750, t, wt('s5', /forty/i), 52, C.good, '#fff');
}
function sCheck(t) {
  const base = 800, u = 3;
  bar(230, base, 100 * u, 150, C.accent, '$100', prog(t, wt('chk1', /hundred/i), .5));
  bar(510, base, 140 * u, 150, '#c9b8f0', '$140', prog(t, wt('chk2', /makes/i), .5));
  bar(790, base, 84 * u, 150, C.gold, '$84', prog(t, wt('chk3', /eighty/i), .5));
  hop(310, 430, 330, '+ 40%', prog(t, wt('chk2', /makes/i), .5), C.good); hop(590, 710, 330, '− $56', prog(t, wt('chk2', /fifty/i), .5), C.bad);
  pillAt('84% of the original  ✓', 510, 870, t, wt('chk3', /checks/i), 36, C.good, '#fff');
}
function yourTurn(t) {
  threeBars(t, 640, 2.6, 120, 91, '91%', wt('try', /price/i), wt('try', /up/i), wt('try2', /ends/i));
  textAt('1 − p² = 0.91  →  p² = 0.09', 510, 730, t, wt('ans1', /nine/i, 1), 38, C.accent, 900);
  pillAt('p = 0.3 → 30%', 510, 840, t, wt('ans2', /thirty/i), 44, C.good, '#fff');
}
const DRAW = { hook: challenge, strat1: strategy, s1: solution, chk1: sCheck, try: yourTurn };
""")

# ---------------------------------------------------------------- 19  2019 #25
check(sum(1 for a in range(2, 25) for b in range(2, 25) if 24 - a - b >= 2), 190)            # (C)
check((20 * 19 // 2, sum(range(1, 20)), [sum(1 for b in range(2, 25) if 24 - a - b >= 2) for a in (2, 3, 20)]), (190, 190, [19, 18, 1]))
check((sum(1 for a in range(1, 11) for b in range(1, 11) if 10 - a - b >= 1), 9 * 8 // 2), (36, 36))
video(id="amc-19", slug="sharing-24-apples", year=2019, num=25, answer="C",
  title="Sharing 24 Apples, at Least 2 Each", idea="Hand out what's required first",
  big="give everyone their 2 apples first. That leaves 18 apples to share with no rules: line them up with 2 dividers, 20 spots in all, and choose where the dividers go: 20 × 19 ÷ 2 = 190.",
  tags=["counting", "combinatorics", "stars and bars", "combinations", "distributions", "problem solving"],
  lines=[("hook", "Twenty four apples, three friends, and everyone needs at least two. How many ways can they be shared?"),
         ("q1", "This one is from the twenty nineteen A M C eight. Alice has twenty four apples to share with Becky and Chris."),
         ("q2", "Each of the three must end up with at least two apples. In how many ways can the apples be shared?"),
         ("q3", "The choices are one hundred five, one hundred fourteen, one hundred ninety, two hundred ten, or three hundred eighty."),
         ("strat1", "Now, before we calculate anything, let's think. What makes this problem hard?"),
         ("strat2", "Listing every split, like two, two, twenty, then two, three, nineteen, would take a very long time."),
         ("strat3", "So let's change the question. First, hand out what's required. Then count the free part."),
         ("strat4", "Give everyone two apples right away. That uses six, leaving eighteen apples to share with no rules at all."),
         ("strat5", "To share eighteen apples among three people, line them up and drop in two dividers."),
         ("s1", "Okay, step one. After giving two apples each, eighteen apples are left, and anyone can get any number."),
         ("s2", "Next, step two. Put the eighteen apples in a row, plus two dividers. That's twenty spots in all."),
         ("s3", "Apples before the first divider go to Alice, between them to Becky, and after the second to Chris."),
         ("s4", "Then, step three. Choose which two of the twenty spots hold the dividers. That's twenty times nineteen, divided by two."),
         ("s5", "Twenty times nineteen is three eighty. Half of that is one hundred ninety. Answer C."),
         ("chk1", "Now, let's check by fixing Alice's share. If Alice has two, Becky can have two up to twenty. That's nineteen ways."),
         ("chk2", "If Alice has three, there are eighteen ways. Each extra apple for Alice removes one way."),
         ("chk3", "So the total is nineteen, plus eighteen, plus seventeen, all the way down to one."),
         ("chk4", "That sum is nineteen times twenty, divided by two, which is one hundred ninety. Same answer!"),
         ("m1", "A common mistake: forgetting to hand out the six required apples first. Then you'd count ways to share all twenty four."),
         ("m2", "Another trap: treating two, two, twenty and twenty, two, two as the same. It matters who gets what, so they're different."),
         ("try", "Now, your turn. Share ten cookies among three kids, so that each kid gets at least one."),
         ("try2", "Now, in how many ways can it be done?"),
         ("pause", "Pause the video now and try it yourself!"),
         ("ans1", "Okay, give each kid one cookie first. That leaves seven, plus two dividers, which is nine spots."),
         ("ans2", "So, choose two of the nine spots: nine times eight, divided by two, is thirty six ways."),
         ("recap", "Let's recap. Hand out what's required first. Then count the free part with dividers."),
         ("cta", CTA_LINE)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[
              dict(at="hook", word="shared", kind="note", text="24 apples, 3 people, at least 2 each: how many ways?"),
              dict(at="q1", word="share", kind="bullet", text="Alice shares 24 apples with Becky and Chris"),
              dict(at="q2", word="least", kind="bullet", text="Each person ends up with at least 2"),
              dict(at="q3", word="choices", kind="note", text="(A) 105  (B) 114  (C) 190  (D) 210  (E) 380")]),
          dict(from_="strat1", section="STRATEGY", head="Hand out what's required, then count the rest.", wide=True, items=[
              dict(at="strat2", kind="warn", text="✗ Slow way: list every split"),
              dict(at="strat4", word="eighteen", kind="good", text="Give 2 each: 18 apples left, no rules"),
              dict(at="strat5", word="dividers", kind="good", text="18 apples + 2 dividers in a row")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Apples and dividers", items=[
              dict(at="s1", word="left", text="24 − 6 = 18 free apples"),
              dict(at="s2", word="twenty", text="18 apples + 2 dividers = 20 spots"),
              dict(at="s3", word="Chris", text="Alice | Becky | Chris"),
              dict(at="s4", word="two", n=1, text="Choose 2 of 20 spots: 20 × 19 ÷ 2"),
              dict(at="s5", word="Answer", kind="answer", text="(C) 190")]),
          dict(from_="chk1", section="CHECK ANOTHER WAY", head="Fix Alice's share", items=[
              dict(at="chk1", word="nineteen", text="Alice 2: Becky 2 to 20 → 19 ways"),
              dict(at="chk2", word="eighteen", text="Alice 3: 18 ways, and so on"),
              dict(at="chk3", word="one", text="19 + 18 + 17 + … + 1"),
              dict(at="chk4", word="Same", kind="good", text="= 19 × 20 ÷ 2 = 190  ✓")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[
              dict(at="m1", word="six", kind="warn", text="✗ Forgot to hand out the 6 required apples"),
              dict(at="m2", word="different", kind="warn", text="✗ 2-2-20 and 20-2-2 are different ways")]),
          dict(from_="try", section="YOUR TURN", pause=True, items=[
              dict(at="try", word="cookies", kind="bullet", text="10 cookies, 3 kids, at least 1 each"),
              dict(at="try2", word="ways", kind="bullet", text="How many ways?"),
              dict(at="ans1", word="nine", text="7 cookies + 2 dividers = 9 spots"),
              dict(at="ans2", word="thirty", kind="answer", text="9 × 8 ÷ 2 = 36 ways")]),
          dict(from_="recap", section="RECAP", items=[
              dict(at="recap", word="first", kind="good", text="Hand out what's required first."),
              dict(at="recap", word="dividers", kind="note", text="Then count the free part with dividers.")])],
  sfx=[("strat3", "required", "pop"), ("strat5", "dividers", "whoosh")],
  js=r"""
function apple(x, y, r = 15, col = '#e0524a') { circle(x, y, r, col, 'rgba(0,0,0,.2)', 2); line([[x, y - r], [x + 3, y - r - 8]], 3, '#6b4b2a'); }
function divider(x, y, h = 70) { rr(x - 5, y - h / 2, 10, h, 5); ctx.fillStyle = C.accent; ctx.fill(); }
/* a row of n slots; dividers at slot indices dv; returns slot x */
function slotRow(x0, y, n, gap, dv, k = 1, col = '#e0524a') { for (let i = 0; i < n; i++) A(prog(k, i / n, .1), () => { if (dv.includes(i)) divider(x0 + i * gap, y); else apple(x0 + i * gap, y, gap * .38, col); }); }
function challenge(t) {
  for (let i = 0; i < 24; i++) A(prog(t, T('hook') + i * .04, .2), () => apple(170 + (i % 8) * 80, 280 + Math.floor(i / 8) * 75, 24));
  const names = [['Alice', 230], ['Becky', 510], ['Chris', 790]];
  names.forEach(([s, x], i) => A(prog(t, wt('q1', /Alice|Becky|Chris/i, i) - .2, .4), () => S(x, 590, 1, () => pill(s, 0, 0, 36, C.accent, '#fff'))));
  textAt('at least 2 each', 510, 670, t, wt('q2', /least/i), 34, C.ink, 900);
  pillAt('how many ways?', 510, 790, t, wt('q2', /ways/i), 38, C.bad, '#fff');
}
function strategy(t) {
  A(win(t, T('strat2'), T('strat3') + .3, .3, .4), () => { ['2, 2, 20', '2, 3, 19', '2, 4, 18', '3, 2, 19', '3, 3, 18', '…'].forEach((s, i) => text(s, 360 + i * 260, 320, 42, C.bad, 900)); });
  A(win(t, wt('strat3', /required/i) - .3, T('strat4') + .2, .3, .3), () => S(960, 330, pop(t, wt('strat3', /required/i) - .3), () => pill('Hand out what’s required first', 0, 0, 52, C.gold, C.ink)));
  const k4 = prog(t, wt('strat4', /two/i) - .2, .5);
  A(k4, () => [['A', 300], ['B', 470], ['C', 640]].forEach(([s, x]) => { apple(x - 22, 280, 18); apple(x + 22, 280, 18); text(s, x, 340, 30, C.accent, 900); }));
  textAt('6 handed out', 470, 400, t, wt('strat4', /six/i), 30, C.muted, 800);
  textAt('18 left, no rules', 470, 460, t, wt('strat4', /eighteen/i), 36, C.ink, 900);
  A(prog(t, wt('strat5', /line/i) - .2, .5), () => slotRow(900, 330, 20, 42, [5, 12], prog(t, wt('strat5', /line/i) - .2, 1.2)));
  textAt('18 apples + 2 dividers', 1300, 430, t, wt('strat5', /dividers/i), 36, C.accent, 900);
}
function solution(t) {
  textAt('24 − 6 = 18 free apples', 510, 240, t, wt('s1', /eighteen/i), 40, C.ink, 900);
  const sets = [[5, 12], [2, 9], [10, 15], [0, 19]], ck = wt('s4', /Choose/i);
  const dv = t < ck ? sets[0] : sets[Math.floor((t - ck) / .9) % sets.length];
  A(prog(t, wt('s2', /row/i) - .2, .5), () => slotRow(150, 380, 20, 38, dv, prog(t, wt('s2', /row/i) - .2, 1.2)));
  textAt('20 spots', 510, 450, t, wt('s2', /twenty/i), 30, C.muted, 800);
  A(prog(t, wt('s3', /Alice/i) - .2, .4), () => { if (t < ck) { pill('Alice', 226, 520, 26, C.accent, '#fff'); pill('Becky', 454, 520, 26, C.accent, '#fff'); pill('Chris', 758, 520, 26, C.accent, '#fff'); } });
  textAt('choose 2 of the 20 spots', 510, 600, t, ck, 36, C.ink, 900);
  textAt('20 × 19 ÷ 2', 510, 680, t, wt('s4', /divided/i), 44, C.accent, 900);
  pillAt('190 ways', 510, 810, t, wt('s5', /ninety/i), 46, C.good, '#fff');
}
function sCheck(t) {
  const rows = [['Alice 2  →  Becky 2 to 20  →  19 ways', wt('chk1', /nineteen/i)], ['Alice 3  →  18 ways', wt('chk2', /eighteen/i)], ['Alice 4  →  17 ways', wt('chk3', /seventeen/i)], ['⋮', wt('chk3', /down/i)], ['Alice 20  →  1 way', wt('chk3', /one/i)]];
  rows.forEach(([s, t0], i) => textAt(s, 510, 250 + i * 70, t, t0, 34, i === 0 ? C.ink : C.muted, 900));
  textAt('19 + 18 + … + 1 = 19 × 20 ÷ 2', 510, 650, t, wt('chk4', /times/i), 38, C.accent, 900);
  pillAt('190  ✓', 510, 780, t, wt('chk4', /Same/i), 44, C.good, '#fff');
}
function yourTurn(t) {
  for (let i = 0; i < 10; i++) A(prog(t, wt('try', /cookies/i) - .2 + i * .05, .2), () => apple(195 + i * 70, 290, 24, '#b07a45'));
  [['kid 1', 230], ['kid 2', 510], ['kid 3', 790]].forEach(([s, x], i) => A(prog(t, wt('try', /kids/i) - .1 + i * .1, .3), () => S(x, 390, 1, () => pill(s, 0, 0, 30, C.accent, '#fff'))));
  textAt('at least 1 each', 510, 460, t, wt('try', /least/i), 30, C.ink, 900);
  A(prog(t, wt('ans1', /seven/i) - .2, .5), () => slotRow(210, 590, 9, 75, [3, 6], prog(t, wt('ans1', /seven/i) - .2, 1), '#b07a45'));
  textAt('7 cookies + 2 dividers = 9 spots', 510, 680, t, wt('ans1', /nine/i), 32, C.accent, 900);
  pillAt('9 × 8 ÷ 2 = 36 ways', 510, 800, t, wt('ans2', /thirty/i), 42, C.good, '#fff');
}
const DRAW = { hook: challenge, strat1: strategy, s1: solution, chk1: sCheck, try: yourTurn };
""")

# ---------------------------------------------------------------- 20  2020 #23
from itertools import product as _iprod
check(sum(1 for f in _iprod(range(3), repeat=5) if len(set(f)) == 3), 150)                    # (B)
_sh = lambda f: tuple(sorted((f.count(i) for i in range(3)), reverse=True))
check((sum(1 for f in _iprod(range(3), repeat=5) if _sh(f) == (3, 1, 1)), sum(1 for f in _iprod(range(3), repeat=5) if _sh(f) == (2, 2, 1)), 3 ** 5 - 3 * 2 ** 5 + 3), (60, 90, 150))
check((sum(1 for f in _iprod(range(2), repeat=4) if len(set(f)) == 2), 2 * 4, 6), (14, 8, 6))
video(id="amc-20", slug="five-awards-three-students", year=2020, num=23, answer="B",
  title="5 Different Awards, 3 Students, Everyone Gets One", idea="Sort by the shape of the split",
  big="with at least one award each, the split is either 3-1-1 or 2-2-1. Count each shape: 3 × 10 × 2 = 60 and 3 × 5 × 6 = 90. Add: 150.",
  tags=["counting", "combinatorics", "casework", "combinations", "inclusion-exclusion", "problem solving"],
  lines=[("hook", "Five different awards, three students, and nobody leaves empty handed. How many ways can the awards go out?"),
         ("q1", "This one is from the twenty twenty A M C eight. Five different awards are given to three students."),
         ("q2", "Each student gets at least one award. In how many different ways can the awards be given out?"),
         ("q3", "The choices are one twenty, one fifty, one eighty, two ten, or two forty."),
         ("strat1", "Now, before we calculate anything, let's think. What makes this problem hard?"),
         ("strat2", "Tracking every award one at a time, while making sure nobody is left out, gets tangled fast."),
         ("strat3", "So let's change the question. What shapes can the split take? How many awards does each student get?"),
         ("strat4", "Five awards, three students, at least one each. The only shapes are three, one, one, and two, two, one."),
         ("strat5", "Count each shape separately, then add. Each shape is a short, clean count."),
         ("s1", "Okay, step one. Shape three, one, one. Choose who gets three: three ways. Choose their three awards: ten ways."),
         ("s2", "The last two awards go to the other two students, one each, in two ways. Three times ten times two is sixty."),
         ("s3", "Next, step two. Shape two, two, one. Choose who gets just one award: three ways. Choose that award: five ways."),
         ("s4", "Split the last four awards into pairs for the other two students. That's six ways. Three times five times six is ninety."),
         ("s5", "Then, step three. Add the shapes. Sixty plus ninety is one hundred fifty. Answer B."),
         ("chk1", "Now, let's check another way. With no rules, each award can go to any of three students. That's two forty three ways."),
         ("chk2", "Now remove the ways where someone gets nothing. Leaving one student out gives thirty two ways, for each of three students."),
         ("chk3", "Now, cases where one student gets everything were removed twice, so add those three back."),
         ("chk4", "Two forty three, minus ninety six, plus three, is one hundred fifty. Same answer!"),
         ("m1", "A common mistake: counting only one shape. Three, one, one alone gives sixty, which isn't even a choice."),
         ("m2", "Another trap: treating the awards as identical. They're different, so who gets which award matters."),
         ("try", "Now, your turn. Four different prizes go to two kids, and each kid gets at least one."),
         ("try2", "Now, in how many ways can the prizes be given out?"),
         ("pause", "Pause the video now and try it yourself!"),
         ("ans1", "Okay, the shapes are three and one, which gives eight ways, and two and two, which gives six ways."),
         ("ans2", "So, there are fourteen ways in all."),
         ("recap", "Let's recap. When a count has a rule like at least one, sort the cases by shape. Count each shape, then add."),
         ("cta", CTA_LINE)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[
              dict(at="hook", word="ways", kind="note", text="5 different awards, 3 students, everyone gets one"),
              dict(at="q1", word="different", kind="bullet", text="5 different awards, 3 students"),
              dict(at="q2", word="least", kind="bullet", text="Each student gets at least one"),
              dict(at="q3", word="choices", kind="note", text="(A) 120  (B) 150  (C) 180  (D) 210  (E) 240")]),
          dict(from_="strat1", section="STRATEGY", head="Sort by shape: 3-1-1 or 2-2-1.", wide=True, items=[
              dict(at="strat2", kind="warn", text="✗ Tracking awards one by one gets tangled"),
              dict(at="strat4", word="shapes", kind="good", text="Only two shapes: 3-1-1 and 2-2-1"),
              dict(at="strat5", word="add", kind="good", text="Count each shape, then add")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Count each shape", items=[
              dict(at="s1", word="ten", text="3-1-1: who gets 3 (3) × which 3 awards (10)"),
              dict(at="s2", word="sixty", text="× 2 for the last two = 60"),
              dict(at="s3", word="five", text="2-2-1: who gets 1 (3) × which award (5)"),
              dict(at="s4", word="ninety", text="× 6 ways to pair the rest = 90"),
              dict(at="s5", word="Answer", kind="answer", text="(B) 60 + 90 = 150")]),
          dict(from_="chk1", section="CHECK ANOTHER WAY", head="Count all, then remove the bad ones", items=[
              dict(at="chk1", word="forty", text="No rules: 3⁵ = 243"),
              dict(at="chk2", word="thirty", text="Someone left out: 3 × 2⁵ = 96"),
              dict(at="chk3", word="back", text="Add back the 3 all-to-one cases"),
              dict(at="chk4", word="Same", kind="good", text="243 − 96 + 3 = 150  ✓")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[
              dict(at="m1", word="sixty", kind="warn", text="✗ Only 3-1-1: 60, not a choice"),
              dict(at="m2", word="matters", kind="warn", text="✗ Awards are different: who gets which matters")]),
          dict(from_="try", section="YOUR TURN", pause=True, items=[
              dict(at="try", word="prizes", kind="bullet", text="4 different prizes, 2 kids, at least 1 each"),
              dict(at="try2", word="ways", kind="bullet", text="How many ways?"),
              dict(at="ans1", word="six", text="3-1: 8 ways,  2-2: 6 ways"),
              dict(at="ans2", word="fourteen", kind="answer", text="14 ways")]),
          dict(from_="recap", section="RECAP", items=[
              dict(at="recap", word="shape", kind="good", text="A rule like “at least one”? Sort the cases by shape."),
              dict(at="recap", word="add", kind="note", text="Count each shape, then add.")])],
  sfx=[("strat3", "shapes", "pop"), ("strat4", "only", "whoosh")],
  js=r"""
const MED = ['#e0524a', '#f2b705', '#2f9e5b', '#3b7ddd', '#8e5bd6'];
function medal(x, y, i, r = 28) { circle(x, y, r, MED[i % 5], '#fff', 4); text(String(i + 1), x, y + 2, r * .95, '#fff', 900); }
function bin(x, y, lab, w = 220) { rr(x - w / 2, y - 70, w, 140, 22); ctx.fillStyle = '#fff'; ctx.fill(); ctx.strokeStyle = C.soft; ctx.lineWidth = 4; ctx.stroke(); text(lab, x, y + 100, 30, C.ink, 900); }
function shapeDots(cx, y, counts, col = C.accent) { counts.forEach((c, i) => { const x = cx + (i - (counts.length - 1) / 2) * 56; rr(x - 22, y - 4, 44, 8, 4); ctx.fillStyle = C.soft; ctx.fill(); for (let j = 0; j < c; j++) circle(x, y - 22 - j * 34, 14, col); }); }
function challenge(t) {
  const X = [250, 510, 770], asg = [0, 1, 2, 0, 1], k = prog(t, wt('q2', /least/i), 1.2);
  X.forEach((x, i) => A(prog(t, wt('hook', /students/i) - .2 + i * .1, .3), () => bin(x, 640, 'student ' + (i + 1))));
  for (let i = 0; i < 5; i++) A(prog(t, T('hook') + i * .12, .3), () => { const j = asg.slice(0, i).filter(b => b === asg[i]).length, tx = X[asg[i]] + (j - .5) * 64, ty = 640;
    const sx = 250 + i * 130, kk = easeInOut(clamp(k * 1.6 - i * .15)); medal(lerp(sx, tx, kk), lerp(300, ty, kk) - Math.sin(Math.PI * kk) * 60, i); });
  pillAt('how many ways?', 510, 860, t, wt('q2', /ways/i), 36, C.bad, '#fff');
}
function strategy(t) {
  A(win(t, T('strat2'), T('strat3') + .3, .3, .4), () => { text('award 1 → ?,  award 2 → ?,  …   and nobody left out?', 960, 320, 46, C.bad, 900); });
  A(win(t, wt('strat3', /shapes/i) - .3, T('strat4') + .2, .3, .3), () => S(960, 330, pop(t, wt('strat3', /shapes/i) - .3), () => pill('What shapes can the split take?', 0, 0, 52, C.gold, C.ink)));
  const card = (x, lab, counts, k, ok) => A(k, () => S(x, 330, backOut(clamp(k)), () => { rr(-190, -110, 380, 220, 24); ctx.fillStyle = '#fff'; ctx.fill(); ctx.strokeStyle = ok ? C.good : C.muted; ctx.lineWidth = 5; ctx.stroke();
    text(lab, 0, -70, 40, ok ? C.ink : C.muted, 900); shapeDots(0, 90, counts, ok ? C.accent : '#cfc8dc'); if (!ok) cross(150, -70, 22); }));
  card(450, '3 · 1 · 1', [3, 1, 1], prog(t, wt('strat4', /three/i) - .2, .4), true);
  card(960, '2 · 2 · 1', [2, 2, 1], prog(t, wt('strat4', /two/i) - .2, .4), true);
  card(1470, '4 · 1 · 0', [4, 1, 0], prog(t, wt('strat4', /least/i) - .2, .4), false);
  pillAt('count each shape, then add', 960, 520, t, wt('strat5', /add/i), 36, C.good, '#fff');
}
function solution(t) {
  const card = (y, lab, counts, k) => A(k, () => { rr(110, y - 100, 800, 200, 24); ctx.fillStyle = '#fff'; ctx.fill(); ctx.strokeStyle = C.soft; ctx.lineWidth = 4; ctx.stroke(); text(lab, 230, y - 60, 36, C.ink, 900); shapeDots(230, y + 80, counts); });
  card(340, '3 · 1 · 1', [3, 1, 1], prog(t, T('s1'), .4)); card(610, '2 · 2 · 1', [2, 2, 1], prog(t, T('s3'), .4));
  const f = (s, x, y, t0, col = C.ink, sub = '') => A(prog(t, t0 - .2, .3), () => { text(s, x, y, 46, col, 900); if (sub) text(sub, x, y + 50, 22, C.muted, 800); });
  f('3', 430, 330, wt('s1', /three/i, 2), C.ink, 'who'); f('× 10', 540, 330, wt('s1', /ten/i), C.ink, 'which 3'); f('× 2', 660, 330, wt('s2', /ways/i), C.ink, 'last 2'); f('= 60', 790, 330, wt('s2', /sixty/i), C.accent);
  f('3', 430, 600, wt('s3', /three/i), C.ink, 'who'); f('× 5', 540, 600, wt('s3', /five/i), C.ink, 'which 1'); f('× 6', 660, 600, wt('s4', /six/i), C.ink, 'pairs'); f('= 90', 790, 600, wt('s4', /ninety/i), C.accent);
  pillAt('60 + 90 = 150', 510, 820, t, wt('s5', /fifty/i), 46, C.good, '#fff');
}
function sCheck(t) {
  textAt('no rules: 3⁵ = 243', 510, 260, t, wt('chk1', /forty/i), 44, C.ink, 900);
  textAt('someone left out: − 3 × 2⁵ = − 96', 510, 370, t, wt('chk2', /thirty/i), 40, C.bad, 900);
  textAt('all to one student, removed twice: + 3', 510, 480, t, wt('chk3', /back/i), 36, C.accent, 900);
  textAt('243 − 96 + 3 = 150', 510, 610, t, wt('chk4', /fifty/i), 50, C.ink, 900);
  pillAt('150  ✓', 510, 750, t, wt('chk4', /Same/i), 44, C.good, '#fff');
}
function yourTurn(t) {
  for (let i = 0; i < 4; i++) A(prog(t, wt('try', /prizes/i) - .2 + i * .1, .3), () => medal(315 + i * 130, 300, i));
  [[340, 'kid 1'], [680, 'kid 2']].forEach(([x, s], i) => A(prog(t, wt('try', /kids/i) - .1 + i * .1, .3), () => bin(x, 500, s, 260)));
  textAt('at least 1 each', 510, 660, t, wt('try', /least/i), 30, C.ink, 900);
  textAt('3 · 1:  2 × 4 = 8     2 · 2:  6', 510, 740, t, wt('ans1', /six/i), 36, C.accent, 900);
  pillAt('8 + 6 = 14 ways', 510, 840, t, wt('ans2', /fourteen/i), 42, C.good, '#fff');
}
const DRAW = { hook: challenge, strat1: strategy, s1: solution, chk1: sCheck, try: yourTurn };
""")

# ---------------------------------------------------------------- 21  2020 #18
r21 = Fr(9 + 16 + 9, 2); check((r21, (r21 ** 2 - 8 ** 2), 16 * 15, 25 * 9), (17, 225, 240, 225))    # (A)
check((16 * 17, Fr(4 + 12 + 4, 2), 10 ** 2 - 6 ** 2, 12 * 8), (272, 10, 64, 96))
video(id="amc-21", slug="rectangle-in-a-semicircle", year=2020, num=18, answer="A",
  title="A Rectangle in a Semicircle: Find Its Area", idea="Draw the radius",
  big="the radius is the one length you know everywhere on a circle. FE = 34, so r = 17. Draw OB: OA = 8 and OB = 17, so AB = 15 and the area is 16 × 15 = 240.",
  tags=["geometry", "circles", "rectangles", "Pythagorean theorem", "area", "radius"],
  lines=[("hook", "A rectangle fits snugly inside a semicircle. We know its base, but not its height. Can we find its area?"),
         ("q1", "This one is from the twenty twenty A M C eight. Rectangle A B C D sits inside a semicircle with diameter F E."),
         ("q2", "D A is sixteen, and F D and A E are each nine. What is the area of the rectangle?"),
         ("q3", "The choices are two forty, two forty eight, two fifty six, two sixty four, or two seventy two."),
         ("strat1", "Now, before we calculate anything, let's think. What makes this problem hard?"),
         ("strat2", "The height isn't given, and nothing in the picture seems to connect to it directly."),
         ("strat3", "So let's change the question. What length do we know everywhere on a circle? The radius!"),
         ("strat4", "Draw a radius from the center to corner B. It's the slanted side of a right triangle."),
         ("strat5", "The other two sides are half the base and the height. So the Pythagorean theorem finds the height."),
         ("s1", "Okay, step one. The diameter is nine plus sixteen plus nine, which is thirty four. So the radius is seventeen."),
         ("s2", "Next, step two. The center O is the middle of D A, so O A is half of sixteen, which is eight."),
         ("s3", "Triangle O A B has a right angle at A. Its slanted side O B is a radius, seventeen."),
         ("s4", "So A B squared is seventeen squared minus eight squared. That's two eighty nine minus sixty four, or two twenty five."),
         ("s5", "Then, step three. A B is fifteen. The area is sixteen times fifteen, which is two forty. Answer A."),
         ("chk1", "Now, let's check another way. Reflect the semicircle to make a full circle. Then A B is half of a chord."),
         ("chk2", "Where two chords cross, the pieces multiply to the same thing. So A B times A B equals F A times A E."),
         ("chk3", "F A is twenty five and A E is nine. Twenty five times nine is two twenty five, so A B is fifteen. Same answer!"),
         ("m1", "A common mistake: using the radius, seventeen, as the height. That gives two seventy two, answer E."),
         ("m2", "Another trap: using all of D A, sixteen, in the triangle. The center is in the middle, so the short side is eight."),
         ("try", "Now, your turn. A rectangle with base twelve sits in a semicircle, with four more on each side of the base."),
         ("try2", "Now, what is the area of the rectangle?"),
         ("pause", "Pause the video now and try it yourself!"),
         ("ans1", "Okay, the diameter is twenty, so the radius is ten. Half the base is six."),
         ("ans2", "So, the height is eight, from six, eight, ten. The area is twelve times eight, which is ninety six."),
         ("recap", "Let's recap. In circle problems, draw a radius to every point you care about. Each radius is a length you already know."),
         ("cta", CTA_LINE)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[
              dict(at="hook", word="area", kind="note", text="A rectangle in a semicircle: its area?"),
              dict(at="q1", word="semicircle", kind="bullet", text="ABCD sits in a semicircle with diameter FE"),
              dict(at="q2", word="nine", kind="bullet", text="DA = 16,  FD = AE = 9"),
              dict(at="q3", word="choices", kind="note", text="(A) 240  (B) 248  (C) 256  (D) 264  (E) 272")]),
          dict(from_="strat1", section="STRATEGY", head="Draw the radius.", wide=True, items=[
              dict(at="strat2", kind="warn", text="✗ The height isn't tied to anything we know"),
              dict(at="strat4", word="triangle", kind="good", text="Radius OB is the slanted side of a right triangle"),
              dict(at="strat5", word="height", n=1, kind="good", text="Its sides: half the base, the height, the radius")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Radius, then Pythagoras", items=[
              dict(at="s1", word="seventeen", text="FE = 9 + 16 + 9 = 34 → r = 17"),
              dict(at="s2", word="eight", text="OA = 16 ÷ 2 = 8"),
              dict(at="s3", word="seventeen", text="OB = 17 (a radius)"),
              dict(at="s4", word="five", text="AB² = 17² − 8² = 289 − 64 = 225"),
              dict(at="s5", word="Answer", kind="answer", text="(A) AB = 15, area 16 × 15 = 240")]),
          dict(from_="chk1", section="CHECK ANOTHER WAY", head="Crossing chords", items=[
              dict(at="chk1", word="chord", text="Reflect: AB is half of a chord"),
              dict(at="chk2", word="equals", text="AB × AB = FA × AE"),
              dict(at="chk3", word="Same", kind="good", text="25 × 9 = 225 → AB = 15  ✓")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[
              dict(at="m1", word="seventy", kind="warn", text="✗ Radius 17 as the height → 272, answer (E)"),
              dict(at="m2", word="eight", kind="warn", text="✗ Used OA = 16: the center is in the middle, so OA = 8")]),
          dict(from_="try", section="YOUR TURN", pause=True, items=[
              dict(at="try", word="twelve", kind="bullet", text="Base 12, with 4 more on each side"),
              dict(at="try2", word="area", kind="bullet", text="Area of the rectangle?"),
              dict(at="ans1", word="six", text="Diameter 20 → r = 10, half base 6"),
              dict(at="ans2", word="ninety", kind="answer", text="Height 8 → area 12 × 8 = 96")]),
          dict(from_="recap", section="RECAP", items=[
              dict(at="recap", word="radius", kind="good", text="Circle problem? Draw a radius to every point you care about."),
              dict(at="recap", word="know", kind="note", text="Each radius is a length you already know.")])],
  sfx=[("strat3", "radius", "pop"), ("strat4", "Draw", "whoosh")],
  js=r"""
/* semicircle with centre (cx, cy), radius R units * sc; rectangle half-width hw units, height h units */
function geo(cx, cy, sc, R, hw, h) { const P = (x, y) => [cx + x * sc, cy - y * sc]; return { O: P(0, 0), F: P(-R, 0), E: P(R, 0), D: P(-hw, 0), A: P(hw, 0), B: P(hw, h), C: P(-hw, h), R: R * sc, sc, cx, cy }; }
function drawSemi(G, full = 0) { ctx.beginPath(); ctx.arc(G.cx, G.cy, G.R, Math.PI, 2 * Math.PI); ctx.strokeStyle = C.ink; ctx.lineWidth = 4; ctx.stroke(); line([G.F, G.E], 4, C.ink);
  if (full > 0) { ctx.save(); ctx.setLineDash([10, 8]); ctx.beginPath(); ctx.arc(G.cx, G.cy, G.R, 0, Math.PI * clamp(full)); ctx.strokeStyle = C.muted; ctx.lineWidth = 3; ctx.stroke(); ctx.restore(); } }
function drawRect(G, lab = true, s = 28) { poly([G.D, G.A, G.B, G.C], 'rgba(106,63,208,.15)', C.accent, 4);
  if (lab) { [['A', G.A, 0, 32], ['B', G.B, 18, -20], ['C', G.C, -18, -20], ['D', G.D, 0, 32], ['E', G.E, 16, 32], ['F', G.F, -16, 32]].forEach(([n, p, dx, dy]) => text(n, p[0] + dx, p[1] + dy, s, C.ink, 900)); } }
function tri(G, k) { if (k <= 0) return; A(k, () => poly([G.O, G.A, G.B], 'rgba(242,183,5,.4)', null, 0)); seg(G.O, G.B, k, 6, C.good); }
function challenge(t) {
  const G = geo(510, 720, 20, 17, 8, 15);
  A(prog(t, T('hook'), .4), () => drawSemi(G)); A(prog(t, wt('hook', /rectangle/i) - .2, .4), () => drawRect(G, t > wt('q1', /Rectangle/i)));
  textAt('16', 510, 760, t, wt('q2', /sixteen/i), 32, C.accent, 900);
  textAt('9', 260, 760, t, wt('q2', /nine/i), 32, C.accent, 900); textAt('9', 760, 760, t, wt('q2', /nine/i), 32, C.accent, 900);
  pillAt('area = ?', 510, 570, t, wt('q2', /area/i), 38, C.bad, '#fff');
}
function strategy(t) {
  A(win(t, T('strat2'), T('strat3') + .3, .3, .4), () => { text('height = ?   nothing connects to it…', 1250, 320, 46, C.bad, 900); });
  A(win(t, wt('strat3', /circle/i) - .3, T('strat4') + .2, .3, .3), () => S(1250, 330, pop(t, wt('strat3', /circle/i) - .3), () => pill('Known everywhere: the radius', 0, 0, 50, C.gold, C.ink)));
  const G = geo(520, 390, 12, 17, 8, 15);
  drawSemi(G); drawRect(G, false);
  const k4 = prog(t, wt('strat4', /radius/i) - .2, .6); tri(G, k4); A(k4, () => dot(G.O[0], G.O[1], 7, C.ink));
  A(prog(t, T('strat5'), .4), () => { text('half base', (G.O[0] + G.A[0]) / 2, G.O[1] + 26, 22, C.ink, 900); text('height', G.A[0] + 56, (G.A[1] + G.B[1]) / 2, 22, C.ink, 900); text('r', (G.O[0] + G.B[0]) / 2 - 16, (G.O[1] + G.B[1]) / 2 - 8, 28, C.good, 900); });
  textAt('r² = (half base)² + height²', 1250, 330, t, wt('strat5', /Pythagorean/i), 46, C.accent, 900);
  pillAt('the height falls out', 1250, 450, t, wt('strat5', /finds/i), 38, C.good, '#fff');
}
function solution(t) {
  const G = geo(510, 760, 20, 17, 8, 15);
  drawSemi(G); drawRect(G);
  textAt('9 + 16 + 9 = 34  →  r = 17', 510, 250, t, wt('s1', /seventeen/i), 38, C.ink, 900);
  const k2 = prog(t, wt('s2', /center/i) - .2, .4); A(k2, () => { dot(G.O[0], G.O[1], 8, C.ink); text('O', G.O[0], G.O[1] + 32, 28, C.ink, 900); });
  A(prog(t, wt('s2', /eight/i) - .2, .4), () => { seg(G.O, G.A, 1, 8, C.gold); text('8', (G.O[0] + G.A[0]) / 2, G.O[1] - 22, 30, C.ink, 900); });
  const k3 = prog(t, wt('s3', /slanted/i) - .2, .6); tri(G, k3); A(k3, () => { rightMark(G.A[0], G.A[1], -1, 0, 0, -1, 22); text('17', (G.O[0] + G.B[0]) / 2 - 26, (G.O[1] + G.B[1]) / 2 - 6, 32, C.good, 900); });
  textAt('AB² = 17² − 8² = 225', 510, 310, t, wt('s4', /five/i), 38, C.accent, 900);
  A(prog(t, wt('s5', /fifteen/i) - .2, .4), () => text('15', G.A[0] + 34, (G.A[1] + G.B[1]) / 2, 32, C.ink, 900));
  pillAt('16 × 15 = 240', 510, 870, t, wt('s5', /forty/i), 42, C.good, '#fff');
}
function sCheck(t) {
  const G = geo(510, 610, 14, 17, 8, 15), Bp = [G.B[0], G.cy + 15 * G.sc];
  drawSemi(G, prog(t, wt('chk1', /Reflect/i) - .2, .8)); drawRect(G);
  const k1 = prog(t, wt('chk1', /chord/i) - .2, .5); seg(G.B, Bp, k1, 5, C.gold, [10, 6]); A(k1, () => { dot(Bp[0], Bp[1], 7, C.ink); text("B'", Bp[0] + 24, Bp[1] + 10, 26, C.ink, 900); });
  A(prog(t, wt('chk3', /twenty/i) - .2, .4), () => { line([G.F, G.A], 8, 'rgba(59,125,221,.7)'); text('25', (G.F[0] + G.A[0]) / 2, G.cy + 66, 30, '#3b7ddd', 900); });
  A(prog(t, wt('chk3', /nine/i) - .2, .4), () => { line([G.A, G.E], 8, 'rgba(224,82,74,.7)'); text('9', (G.A[0] + G.E[0]) / 2, G.cy + 66, 30, C.bad, 900); });
  textAt('AB × AB = FA × AE', 510, 250, t, wt('chk2', /equals/i), 40, C.ink, 900);
  pillAt('25 × 9 = 225 → AB = 15  ✓', 510, 880, t, wt('chk3', /Same/i), 36, C.good, '#fff');
}
function yourTurn(t) {
  const G = geo(510, 760, 30, 10, 6, 8);
  A(prog(t, wt('try', /rectangle/i) - .2, .4), () => { drawSemi(G); drawRect(G, false); });
  textAt('12', 510, 800, t, wt('try', /twelve/i), 32, C.accent, 900);
  textAt('4', 270, 800, t, wt('try', /four/i), 32, C.accent, 900); textAt('4', 750, 800, t, wt('try', /four/i), 32, C.accent, 900);
  A(win(t, wt('try2', /area/i) - .2, wt('ans2', /eight/i), .3, .2), () => S(510, 640, pop(t, wt('try2', /area/i) - .2), () => pill('area = ?', 0, 0, 36, C.bad, '#fff')));
  const k1 = prog(t, wt('ans1', /ten/i) - .2, .5); tri(G, k1);
  A(k1, () => { dot(G.O[0], G.O[1], 7, C.ink); text('10', (G.O[0] + G.B[0]) / 2 - 26, (G.O[1] + G.B[1]) / 2 - 6, 30, C.good, 900); });
  textAt('6', 600, 735, t, wt('ans1', /six/i), 28, C.ink, 900);
  A(prog(t, wt('ans2', /eight/i) - .2, .4), () => text('8', G.A[0] + 30, (G.A[1] + G.B[1]) / 2, 30, C.ink, 900));
  pillAt('12 × 8 = 96', 510, 300, t, wt('ans2', /ninety/i), 42, C.good, '#fff');
}
const DRAW = { hook: challenge, strat1: strategy, s1: solution, chk1: sCheck, try: yourTurn };
""")

# ---------------------------------------------------------------- 22  2022 #16
check(((42 + 60 - 52) / 2, (22 + 28) / 2, [42 - 20, 52 - 20, 60 - 32], (20 + 34 - 28) / 2), (25, 25, [22, 32, 28], 13))      # (B)
video(id="amc-22", slug="four-numbers-three-averages", year=2022, num=16, answer="B",
  title="Four Numbers, Three Averages: Find the Ends", idea="Work with sums, not the single numbers",
  big="turn each average into a sum: a + b = 42, b + c = 52, c + d = 60. Add the first and last sums and take away the middle one: a + d = 42 + 60 − 52 = 50, so the average is 25.",
  tags=["averages", "sums", "algebra", "systems", "number sense", "problem solving"],
  lines=[("hook", "Four numbers in a row, and we only know the averages of neighbors. Can we find the average of the first and last?"),
         ("q1", "This one is from the twenty twenty two A M C eight. Four numbers are written in a row."),
         ("q2", "The average of the first two is twenty one. The middle two average twenty six. The last two average thirty."),
         ("q3", "What is the average of the first and last numbers? The choices are twenty four, twenty five, twenty six, twenty seven, or twenty eight."),
         ("strat1", "Now, before we calculate anything, let's think. What makes this problem hard?"),
         ("strat2", "There are four unknown numbers, and only three facts. We can't find each number on its own."),
         ("strat3", "So let's change the question. Instead of averages, work with sums. Sums add and subtract nicely."),
         ("strat4", "An average of twenty one for two numbers means their sum is forty two. Every average becomes a sum."),
         ("strat5", "Then we don't need the single numbers at all. We just combine the sums."),
         ("s1", "Okay, step one. The first two add to forty two. The middle two add to fifty two. The last two add to sixty."),
         ("s2", "Next, step two. Add the first sum and the last sum. That's forty two plus sixty, which is one hundred two."),
         ("s3", "That total counts all four numbers. Take away the middle two, fifty two, and one hundred two minus fifty two is fifty."),
         ("s4", "Then, step three. Fifty is the sum of the first and last numbers. Their average is half of that, twenty five."),
         ("s5", "So the answer is twenty five. Answer B."),
         ("chk1", "Now, let's check with real numbers. Pick the second number to be twenty. Then the first is twenty two."),
         ("chk2", "The third is fifty two minus twenty, which is thirty two. The fourth is sixty minus thirty two, which is twenty eight."),
         ("chk3", "Twenty two and twenty eight average to twenty five. It checks out! Any starting pick gives the same answer."),
         ("m1", "A common mistake: averaging the three averages. That gives about twenty five and two thirds, which isn't even a choice."),
         ("m2", "Another trap: picking twenty six, the middle average. The middle pair alone tells us nothing about the ends."),
         ("try", "Now, your turn. Four numbers are in a row. The first two average ten, and the middle two average fourteen."),
         ("try2", "Now, the last two average seventeen. What is the average of the first and last?"),
         ("pause", "Pause the video now and try it yourself!"),
         ("ans1", "Okay, the sums are twenty, twenty eight, and thirty four. Twenty plus thirty four, minus twenty eight, is twenty six."),
         ("ans2", "So, the average of the first and last is thirteen."),
         ("recap", "Let's recap. When a problem gives averages, turn them into sums. Sums are easy to add and subtract."),
         ("recap2", "Now, notice we never found the four numbers. Sometimes you don't need every piece to answer the question."),
         ("cta", CTA_LINE)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[
              dict(at="hook", word="average", kind="note", text="Find the average of the first and last"),
              dict(at="q1", word="row", kind="bullet", text="Four numbers in a row"),
              dict(at="q2", word="thirty", kind="bullet", text="Averages: first two 21, middle two 26, last two 30"),
              dict(at="q3", word="choices", kind="note", text="(A) 24  (B) 25  (C) 26  (D) 27  (E) 28")]),
          dict(from_="strat1", section="STRATEGY", head="Turn averages into sums.", wide=True, items=[
              dict(at="strat2", kind="warn", text="✗ 4 unknowns, only 3 facts"),
              dict(at="strat4", word="sum", kind="good", text="Two numbers average 21 → their sum is 42"),
              dict(at="strat5", word="combine", kind="good", text="Combine the sums: no single numbers needed")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Add and subtract sums", items=[
              dict(at="s1", word="sixty", text="a + b = 42,  b + c = 52,  c + d = 60"),
              dict(at="s2", word="hundred", text="(a + b) + (c + d) = 102"),
              dict(at="s3", word="fifty", n=2, text="a + d = 102 − 52 = 50"),
              dict(at="s4", word="five", text="Average = 50 ÷ 2 = 25"),
              dict(at="s5", word="Answer", kind="answer", text="(B) 25")]),
          dict(from_="chk1", section="CHECK ANOTHER WAY", head="Try real numbers", items=[
              dict(at="chk2", word="eight", text="b = 20 → a = 22, c = 32, d = 28"),
              dict(at="chk3", word="checks", kind="good", text="(22 + 28) ÷ 2 = 25  ✓")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[
              dict(at="m1", word="choice", kind="warn", text="✗ Average of 21, 26, 30 ≈ 25.67: not a choice"),
              dict(at="m2", word="ends", kind="warn", text="✗ 26, the middle average: answer (C)")]),
          dict(from_="try", section="YOUR TURN", pause=True, items=[
              dict(at="try", word="fourteen", kind="bullet", text="First two average 10, middle two 14"),
              dict(at="try2", word="seventeen", kind="bullet", text="Last two average 17: first and last?"),
              dict(at="ans1", word="six", text="Sums 20, 28, 34:  20 + 34 − 28 = 26"),
              dict(at="ans2", word="thirteen", kind="answer", text="26 ÷ 2 = 13")]),
          dict(from_="recap", section="RECAP", items=[
              dict(at="recap", word="sums", kind="good", text="Averages given? Turn them into sums."),
              dict(at="recap2", word="need", kind="note", text="You may not need every single number.")])],
  sfx=[("strat3", "sums", "pop"), ("strat4", "Every", "whoosh")],
  js=r"""
function nbox(x, y, v, k = 1, col = C.ink, w = 130) { A(k, () => { rr(x - w / 2, y - 50, w, 100, 18); ctx.fillStyle = '#fff'; ctx.fill(); ctx.strokeStyle = C.soft; ctx.lineWidth = 4; ctx.stroke(); text(v, x, y + 2, 44, col, 900); }); }
function brk(x1, x2, y, up, lab, k, col = C.accent) { if (k <= 0) return; const d = up ? 18 : -18; A(k, () => { line([[x1, y + d], [x1, y], [x2, y], [x2, y + d]], 4, col); text(lab, (x1 + x2) / 2, up ? y - 30 : y + 34, 30, col, 900); }); }
const BX = [255, 425, 595, 765];
function four(t, y, vals, times, labs, bt, col = C.ink) {
  vals.forEach((v, i) => nbox(BX[i], y, v, prog(t, times[i] - .2, .4), col));
  brk(190, 490, y - 80, true, labs[0], prog(t, bt[0] - .2, .4)); brk(360, 660, y + 80, false, labs[1], prog(t, bt[1] - .2, .4)); brk(530, 830, y - 80, true, labs[2], prog(t, bt[2] - .2, .4));
}
function challenge(t) {
  four(t, 440, ['?', '?', '?', '?'], [0, 1, 2, 3].map(i => T('hook') + .3 + i * .1), ['avg 21', 'avg 26', 'avg 30'], [wt('q2', /\bone\b/i), wt('q2', /six/i), wt('q2', /thirty/i)]);
  pillAt('average of first and last = ?', 510, 720, t, wt('q3', /average/i), 34, C.bad, '#fff');
}
function strategy(t) {
  A(win(t, T('strat2'), T('strat3') + .3, .3, .4), () => { text('4 unknowns, only 3 facts', 960, 300, 54, C.bad, 900); text('we can’t find each number alone', 960, 380, 36, C.muted, 800); });
  A(win(t, wt('strat3', /sums/i) - .3, T('strat4') + .2, .3, .3), () => S(960, 330, pop(t, wt('strat3', /sums/i) - .3), () => pill('Work with sums', 0, 0, 56, C.gold, C.ink)));
  ['avg 21 → sum 42', 'avg 26 → sum 52', 'avg 30 → sum 60'].forEach((s, i) => textAt(s, 480 + i * 480, 320, t, i === 0 ? wt('strat4', /sum/i) : wt('strat4', /Every/i) + i * .25, 44, i === 0 ? C.accent : C.ink, 900));
  pillAt('no single numbers needed', 960, 430, t, wt('strat5', /combine/i), 36, C.good, '#fff');
}
function solution(t) {
  const eq = (s, y, t0, col = C.ink, z = 42) => textAt(s, 510, y, t, t0, z, col, 900);
  eq('numbers: a, b, c, d', 240, T('s1') + .3, C.muted, 30);
  eq('a + b = 42', 310, wt('s1', /forty/i)); eq('b + c = 52', 375, wt('s1', /fifty/i)); eq('c + d = 60', 440, wt('s1', /sixty/i));
  eq('(a + b) + (c + d) = 102', 530, wt('s2', /hundred/i), C.accent);
  eq('a + d = 102 − 52 = 50', 610, wt('s3', /\bfifty\b/i, 2), C.accent);
  eq('average = 50 ÷ 2 = 25', 690, wt('s4', /twenty/i));
  pillAt('25', 510, 810, t, wt('s5', /Answer/i), 52, C.good, '#fff');
}
function sCheck(t) {
  four(t, 420, ['22', '20', '32', '28'], [wt('chk1', /\btwo\b/i), wt('chk1', /\btwenty\b/i), wt('chk2', /thirty/i), wt('chk2', /eight/i)], ['sum 42', 'sum 52', 'sum 60'], [T('chk1') + .3, T('chk1') + .3, T('chk1') + .3], C.accent);
  pillAt('(22 + 28) ÷ 2 = 25  ✓', 510, 680, t, wt('chk3', /checks/i), 40, C.good, '#fff');
  textAt('any starting pick works', 510, 780, t, wt('chk3', /Any/i), 30, C.muted, 800);
}
function yourTurn(t) {
  four(t, 400, ['?', '?', '?', '?'], [0, 1, 2, 3].map(i => T('try') + .3 + i * .1), ['avg 10', 'avg 14', 'avg 17'], [wt('try', /\bten\b/i), wt('try', /fourteen/i), wt('try2', /seventeen/i)]);
  textAt('sums: 20, 28, 34', 510, 640, t, wt('ans1', /thirty/i), 36, C.ink, 900);
  textAt('20 + 34 − 28 = 26', 510, 710, t, wt('ans1', /six/i), 40, C.accent, 900);
  pillAt('26 ÷ 2 = 13', 510, 820, t, wt('ans2', /thirteen/i), 44, C.good, '#fff');
}
const DRAW = { hook: challenge, strat1: strategy, s1: solution, chk1: sCheck, try: yourTurn };
""")

# ---------------------------------------------------------------- 23  2022 #25
from itertools import product as _ip2
def _home(n, k):
    p = [Fr(1)]
    for _ in range(n): p.append((1 - p[-1]) / (k - 1))
    return p
def _paths(n, k):
    c = 0
    for h in _ip2(range(k), repeat=n):
        pos, ok = 0, True
        for x in h:
            if x == pos: ok = False; break
            pos = x
        c += ok and pos == 0
    return c
check((_home(4, 4), _paths(4, 4), Fr(_paths(4, 4), 81)), ([1, 0, Fr(1, 3), Fr(2, 9), Fr(7, 27)], 21, Fr(7, 27)))           # (E)
check((_home(4, 3)[4], Fr(_paths(4, 3), 16)), (Fr(3, 8), Fr(3, 8)))
video(id="amc-23", slug="cricket-on-four-leaves", year=2022, num=25, answer="E",
  title="A Cricket on 4 Leaves: Home After 4 Hops?", idea="Track only home or away",
  big="only two states matter: on the start leaf or not. From home the cricket must leave; from away it hops home with chance 1/3. So the chance of being home goes 1, 0, 1/3, 2/9, 7/27.",
  tags=["probability", "states", "recursion", "counting paths", "patterns", "problem solving"],
  lines=[("hook", "A cricket hops between four leaves, picking a new leaf each time. After four hops, how likely is it back where it started?"),
         ("q1", "This one is from the twenty twenty two A M C eight. A cricket hops between four leaves."),
         ("q2", "On each turn, it hops to one of the other three leaves, each equally likely."),
         ("q3", "After four hops, what is the probability it's back on its starting leaf? Look at the five choices on screen."),
         ("strat1", "Now, before we calculate anything, let's think. What makes this problem hard?"),
         ("strat2", "Tracking every path means three times three times three times three, eighty one paths. That's a lot to list."),
         ("strat3", "So let's change the question. Does it matter which other leaf the cricket is on? Not really!"),
         ("strat4", "Only two things matter: is the cricket home, or away? Let's track the chance of being home after each hop."),
         ("strat5", "From home, it must leave. From away, it hops home one time in three."),
         ("s1", "Okay, step one. At the start, the cricket is home for sure. After one hop, it's surely away. The chance is zero."),
         ("s2", "Next, step two. After two hops, it's coming from away, so the chance of being home is one third."),
         ("s3", "Then, step three. To be home after three hops, it must be away first, two thirds, then hop home, one third. That's two ninths."),
         ("s4", "Finally, after four hops: the chance of being away first is seven ninths. Times one third, that's seven over twenty seven. Answer E."),
         ("chk1", "Now, let's check by counting paths. Four hops with three choices each makes eighty one paths."),
         ("chk2", "Now, count paths ending home or away. After two hops, three end home and six end away."),
         ("chk3", "After three hops, six end home and twenty one end away. Each away path has one way home."),
         ("chk4", "So twenty one paths come home. Twenty one over eighty one is seven over twenty seven. Same answer!"),
         ("m1", "A common mistake: guessing one fourth, since there are four leaves. That's answer D. But the cricket can never stay put."),
         ("m2", "Another trap: using one third at every hop. After one hop, the chance of being home is zero, not one third."),
         ("try", "Now, your turn. A cricket hops between three leaves, always to one of the other two, equally likely."),
         ("try2", "Now, after four hops, what is the chance it's back on its starting leaf?"),
         ("pause", "Pause the video now and try it yourself!"),
         ("ans1", "Okay, from away it hops home half the time. The chances go one, zero, one half, one fourth."),
         ("ans2", "So, after four hops, it's away three fourths, times one half. That's three eighths."),
         ("recap", "Let's recap. When only one thing matters, track just that. Home or away is all the cricket needs."),
         ("cta", CTA_LINE)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[
              dict(at="hook", word="started", kind="note", text="4 leaves, 4 hops: back home?"),
              dict(at="q1", word="leaves", kind="bullet", text="A cricket hops between 4 leaves"),
              dict(at="q2", word="equally", kind="bullet", text="Each hop: one of the other 3 leaves, equally likely"),
              dict(at="q3", word="choices", kind="note", text="(A) 2/9  (B) 19/80  (C) 20/81  (D) 1/4  (E) 7/27")]),
          dict(from_="strat1", section="STRATEGY", head="Track only: home or away?", wide=True, items=[
              dict(at="strat2", kind="warn", text="✗ 81 paths to list"),
              dict(at="strat4", word="away", kind="good", text="Only two states: home or away"),
              dict(at="strat5", word="three", kind="good", text="Home → away always;  away → home 1/3")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Chance of being home, hop by hop", items=[
              dict(at="s1", word="zero", text="Start: 1,  hop 1: 0"),
              dict(at="s2", word="third", text="Hop 2: 1 × 1/3 = 1/3"),
              dict(at="s3", word="ninths", text="Hop 3: 2/3 × 1/3 = 2/9"),
              dict(at="s4", word="twenty", text="Hop 4: 7/9 × 1/3 = 7/27"),
              dict(at="s4", word="Answer", kind="answer", text="(E) 7/27")]),
          dict(from_="chk1", section="CHECK ANOTHER WAY", head="Count the paths", items=[
              dict(at="chk1", word="eighty", text="3⁴ = 81 paths"),
              dict(at="chk3", word="twenty", text="Hop 3: 6 home, 21 away"),
              dict(at="chk4", word="Same", kind="good", text="21/81 = 7/27  ✓")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[
              dict(at="m1", word="leaves", kind="warn", text="✗ 4 leaves → 1/4, answer (D)"),
              dict(at="m2", word="zero", kind="warn", text="✗ 1/3 at every hop: after hop 1 it's 0")]),
          dict(from_="try", section="YOUR TURN", pause=True, items=[
              dict(at="try", word="three", kind="bullet", text="3 leaves, hop to one of the other 2"),
              dict(at="try2", word="four", kind="bullet", text="After 4 hops: back home?"),
              dict(at="ans1", word="fourth", text="Chances: 1, 0, 1/2, 1/4, …"),
              dict(at="ans2", word="eighths", kind="answer", text="3/4 × 1/2 = 3/8")]),
          dict(from_="recap", section="RECAP", items=[
              dict(at="recap", word="track", kind="good", text="Only one thing matters? Track just that."),
              dict(at="recap", word="away", kind="note", text="Home or away is all you need.")])],
  sfx=[("strat3", "matter", "pop"), ("strat4", "home", "whoosh")],
  js=r"""
function leaf(x, y, s, lab) { S(x, y, 1, () => { ctx.save(); ctx.rotate(-.5); ctx.beginPath(); ctx.ellipse(0, 0, s, s * .6, 0, 0, 2 * Math.PI); ctx.fillStyle = '#7cc46f'; ctx.fill(); ctx.strokeStyle = '#3d8b3d'; ctx.lineWidth = 3; ctx.stroke(); ctx.restore(); if (lab) text(lab, 0, s * .9 + 12, 24, C.ink, 900); }); }
function cricket(x, y, r = 16) { circle(x, y, r, '#8b5a2b', '#fff', 3); dot(x + r * .45, y - r * .3, 3, '#fff'); }
function hopPos(P, path, k) { const n = path.length - 1, u = clamp(k) * n, i = Math.min(Math.floor(u), n - 1), f = u - i, a = P[path[i]], b = P[path[i + 1]]; return [lerp(a[0], b[0], f), lerp(a[1], b[1], f) - Math.sin(Math.PI * f) * 70]; }
const LV = [[330, 330], [690, 330], [690, 600], [330, 600]];
function challenge(t) {
  LV.forEach((p, i) => A(prog(t, T('hook') + i * .1, .3), () => leaf(p[0], p[1], 70, i === 0 ? 'start' : '')));
  const k = prog(t, wt('hook', /hops/i), 3.2); A(prog(t, T('hook') + .4, .3), () => { const [x, y] = hopPos(LV, [0, 2, 1, 3, 0], k); cricket(x, y); });
  pillAt('back home after 4 hops?', 510, 810, t, wt('q3', /probability/i), 36, C.bad, '#fff');
}
function bubble(x, y, lab, col, k) { A(k, () => S(x, y, backOut(clamp(k)), () => { circle(0, 0, 76, '#fff', col, 6); text(lab, 0, 2, 36, col, 900); })); }
function strategy(t) {
  A(win(t, T('strat2'), T('strat3') + .3, .3, .4), () => { text('3 × 3 × 3 × 3 = 81 paths', 960, 300, 54, C.bad, 900); text('too many to list…', 960, 380, 36, C.muted, 800); });
  A(win(t, wt('strat3', /matter/i) - .3, T('strat4') + .2, .3, .3), () => S(960, 330, pop(t, wt('strat3', /matter/i) - .3), () => pill('Which other leaf? It doesn’t matter', 0, 0, 50, C.gold, C.ink)));
  bubble(700, 345, 'HOME', C.good, prog(t, wt('strat4', /home/i) - .2, .4));
  bubble(1220, 345, 'AWAY', C.accent, prog(t, wt('strat4', /away/i) - .2, .4));
  const k1 = prog(t, wt('strat5', /leave/i) - .2, .5), k2 = prog(t, wt('strat5', /three/i) - .2, .5);
  if (k1 > 0) { seg([790, 310], [1130, 310], k1, 5, C.ink); if (k1 >= 1) arrowHead(1130, 310, 0, 16, C.ink); A(k1, () => text('always', 960, 282, 30, C.ink, 900)); }
  if (k2 > 0) { seg([1130, 385], [790, 385], k2, 5, C.good); if (k2 >= 1) arrowHead(790, 385, Math.PI, 16, C.good); A(k2, () => { text('1/3', 960, 418, 34, C.good, 900); text('2/3: stays away', 1220, 450, 28, C.accent, 900); }); }
}
function solution(t) {
  const R = [['start', '1', T('s1') + .3], ['after hop 1', '0', wt('s1', /zero/i)], ['after hop 2', '1 × 1/3 = 1/3', wt('s2', /third/i)], ['after hop 3', '2/3 × 1/3 = 2/9', wt('s3', /ninths/i)], ['after hop 4', '7/9 × 1/3 = 7/27', wt('s4', /twenty/i)]];
  textAt('chance of being home', 510, 240, t, T('s1'), 30, C.muted, 800);
  R.forEach(([a, b, t0], i) => A(prog(t, t0 - .2, .4), () => { text(a, 290, 310 + i * 85, 32, C.ink, 800); text(b, 650, 310 + i * 85, 40, i === 4 ? C.accent : C.ink, 900); }));
  textAt('home next = away now × 1/3', 510, 745, t, wt('s3', /must/i), 32, C.good, 900);
  pillAt('7/27', 510, 845, t, wt('s4', /Answer/i), 48, C.good, '#fff');
}
function sCheck(t) {
  textAt('3⁴ = 81 paths', 510, 240, t, wt('chk1', /eighty/i), 40, C.ink, 900);
  A(prog(t, T('chk2'), .4), () => { text('hops', 300, 320, 28, C.muted, 800); text('home', 510, 320, 28, C.good, 900); text('away', 720, 320, 28, C.accent, 900); });
  const rows = [['1', '0', '3', T('chk2') + .3], ['2', '3', '6', wt('chk2', /six/i)], ['3', '6', '21', wt('chk3', /twenty/i)], ['4', '21', '', wt('chk4', /come/i)]];
  rows.forEach(([h, a, b, t0], i) => A(prog(t, t0 - .2, .4), () => { const y = 390 + i * 75; text(h, 300, y, 38, C.ink, 900); text(a, 510, y, 38, i === 3 ? C.accent : C.ink, 900); text(b, 720, y, 38, C.ink, 900); }));
  textAt('each away path has one way home', 510, 700, t, wt('chk3', /Each/i), 28, C.muted, 800);
  pillAt('21/81 = 7/27  ✓', 510, 820, t, wt('chk4', /Same/i), 42, C.good, '#fff');
}
const TV = [[510, 280], [360, 500], [660, 500]];
function yourTurn(t) {
  TV.forEach((p, i) => A(prog(t, wt('try', /leaves/i) - .2 + i * .1, .3), () => leaf(p[0], p[1], 55, i === 0 ? 'start' : '')));
  textAt('after 4 hops: home?', 510, 640, t, wt('try2', /four/i), 34, C.bad, 900);
  textAt('chances: 1, 0, 1/2, 1/4', 510, 720, t, wt('ans1', /fourth/i), 36, C.accent, 900);
  pillAt('3/4 × 1/2 = 3/8', 510, 830, t, wt('ans2', /eighths/i), 44, C.good, '#fff');
}
const DRAW = { hook: challenge, strat1: strategy, s1: solution, chk1: sCheck, try: yourTurn };
""")

# ---------------------------------------------------------------- 24  2023 #22
def _seq(a, b):
    s = [a, b]
    while len(s) < 6: s.append(s[-1] * s[-2])
    return s
check(([(a, b) for a in range(1, 50) for b in range(1, 50) if _seq(a, b)[5] == 4000], _seq(5, 2)), ([(5, 2)], [5, 2, 10, 20, 200, 4000]))   # (D)
check(([(a, b) for a in range(1, 50) for b in range(1, 50) if _seq(a, b)[5] == 864], 2 ** 5 * 3 ** 3), ([(3, 2)], 864))
video(id="amc-24", slug="product-sequence-sixth-term-4000", year=2023, num=22, answer="D",
  title="Each Term Is the Product of the Last Two: 6th Term 4000", idea="Write every term with the first two",
  big="call the first two terms a and b. The terms are a, b, ab, ab², a²b³, a³b⁵. So a³b⁵ = 4000 = 2⁵ × 5³, which gives b = 2 and a = 5.",
  tags=["sequences", "exponents", "prime factorization", "algebra", "patterns", "number theory"],
  lines=[("hook", "Each term is the product of the two before it. The sixth term is four thousand. What was the first term?"),
         ("q1", "This one is from the twenty twenty three A M C eight. It's a sequence of positive whole numbers."),
         ("q2", "Each term after the second is the product of the previous two terms. The sixth term is four thousand."),
         ("q3", "What is the first term? The choices are one, two, four, five, or ten."),
         ("strat1", "Now, before we calculate anything, let's think. What makes this problem hard?"),
         ("strat2", "Now, we could guess the first two terms and multiply forward. But there are two unknowns, so guessing gets messy."),
         ("strat3", "So let's change the question. Write every term using just the first two."),
         ("strat4", "Call the first term A and the second term B. Then each new term is the product of the two before it."),
         ("strat5", "The powers of A and B pile up in a pattern. The sixth term becomes one clean equation."),
         ("s1", "Okay, step one. The third term is A times B. The fourth is B times A B, which is A times B squared."),
         ("s2", "The fifth is A squared B cubed. The sixth is A cubed times B to the fifth."),
         ("s3", "Next, step two. Break four thousand into primes. It's two to the fifth, times five cubed."),
         ("s4", "Then, step three. Match the powers. The A part must be five cubed, and the B part must be two to the fifth."),
         ("s5", "So A is five and B is two. The first term is five. Answer D."),
         ("chk1", "Now, let's check by building the sequence. Start with five and two."),
         ("chk2", "Five times two is ten. Two times ten is twenty. Ten times twenty is two hundred."),
         ("chk3", "And twenty times two hundred is four thousand. It checks out!"),
         ("m1", "A common mistake: seeing that four thousand ends in zeros, and guessing the first term is ten. That's answer E."),
         ("m2", "Another trap: mixing up A and B. Two is the second term, not the first. That's answer B."),
         ("try", "Now, your turn. Same rule: each term is the product of the previous two."),
         ("try2", "Now, the sixth term is eight hundred sixty four. What is the first term?"),
         ("pause", "Pause the video now and try it yourself!"),
         ("ans1", "Okay, eight sixty four is two to the fifth, times three cubed. So B is two and A is three."),
         ("ans2", "So, the first term is three. Check: three, two, six, twelve, seventy two, eight sixty four."),
         ("recap", "Let's recap. When a sequence follows a rule, write every term with letters. Then match the pattern."),
         ("recap2", "Now, here's a bonus. The powers of B go one, one, two, three, five. Each is the sum of the two before it."),
         ("cta", CTA_LINE)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[
              dict(at="hook", word="first", kind="note", text="6th term is 4000: what's the first term?"),
              dict(at="q1", word="positive", kind="bullet", text="A sequence of positive whole numbers"),
              dict(at="q2", word="product", kind="bullet", text="Each term after the 2nd = product of the previous two"),
              dict(at="q2", word="thousand", kind="bullet", text="6th term = 4000"),
              dict(at="q3", word="choices", kind="note", text="(A) 1  (B) 2  (C) 4  (D) 5  (E) 10")]),
          dict(from_="strat1", section="STRATEGY", head="Write every term with the first two.", wide=True, items=[
              dict(at="strat2", kind="warn", text="✗ Guess and multiply: two unknowns"),
              dict(at="strat4", word="second", kind="good", text="First term a, second term b"),
              dict(at="strat5", word="equation", kind="good", text="6th term → one clean equation")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Letters, then primes", items=[
              dict(at="s1", word="squared", text="a, b, ab, ab²"),
              dict(at="s2", word="fifth", text="a²b³, a³b⁵"),
              dict(at="s3", word="cubed", text="4000 = 2⁵ × 5³"),
              dict(at="s4", word="fifth", n=1, text="a³ = 5³,  b⁵ = 2⁵"),
              dict(at="s5", word="Answer", kind="answer", text="(D) a = 5")]),
          dict(from_="chk1", section="CHECK ANOTHER WAY", head="Build it forward", items=[
              dict(at="chk2", word="hundred", text="5, 2, 10, 20, 200"),
              dict(at="chk3", word="checks", kind="good", text="20 × 200 = 4000  ✓")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[
              dict(at="m1", word="zeros", kind="warn", text="✗ Ends in zeros → 10, answer (E)"),
              dict(at="m2", word="second", kind="warn", text="✗ Mixed up a and b → 2, answer (B)")]),
          dict(from_="try", section="YOUR TURN", pause=True, items=[
              dict(at="try", word="product", kind="bullet", text="Same rule: product of the previous two"),
              dict(at="try2", word="sixty", kind="bullet", text="6th term = 864: first term?"),
              dict(at="ans1", word="cubed", text="864 = 2⁵ × 3³ → b = 2, a = 3"),
              dict(at="ans2", word="three", kind="answer", text="First term: 3")]),
          dict(from_="recap", section="RECAP", items=[
              dict(at="recap", word="letters", kind="good", text="Rule-based sequence? Write the terms with letters."),
              dict(at="recap", word="pattern", kind="note", text="Then match the pattern."),
              dict(at="recap2", word="sum", kind="note", text="Powers of b: 1, 1, 2, 3, 5: each is the sum of the two before")])],
  sfx=[("strat3", "Write", "pop"), ("strat5", "pattern", "whoosh")],
  js=r"""
const ORD = ['1st', '2nd', '3rd', '4th', '5th', '6th'];
function termRow(t, vals, cx, y, w, gap, times, size = 40, col = C.ink, k0 = 0) {
  const ko = prog(t, k0, .4);
  vals.forEach((v, i) => { const x = cx + (i - 2.5) * (w + gap);
    A(ko, () => { rr(x - w / 2, y - 48, w, 96, 18); ctx.fillStyle = '#fff'; ctx.fill(); ctx.strokeStyle = C.soft; ctx.lineWidth = 4; ctx.stroke(); text(ORD[i], x, y - 72, 22, C.muted, 800); });
    A(ko * prog(t, times[i] - .2, .4), () => text(v, x, y + 2, size, col, 900)); });
}
function challenge(t) {
  const h = T('hook') + .3;
  termRow(t, ['?', '?', '?', '?', '?', '4000'], 510, 400, 130, 14, [h, h, h, h, h, wt('hook', /thousand/i)], 38, C.ink, T('hook'));
  textAt('each term = product of the two before', 510, 520, t, wt('q2', /product/i), 30, C.muted, 800);
  pillAt('first term = ?', 510, 660, t, wt('q3', /first/i), 40, C.bad, '#fff');
}
function strategy(t) {
  A(win(t, T('strat2'), T('strat3') + .3, .3, .4), () => { text('guess the 1st and 2nd, multiply forward…', 960, 300, 48, C.bad, 900); text('two unknowns: messy', 960, 380, 36, C.muted, 800); });
  A(win(t, wt('strat3', /Write/i) - .3, T('strat4') + .2, .3, .3), () => S(960, 330, pop(t, wt('strat3', /Write/i) - .3), () => pill('Write every term with the first two', 0, 0, 50, C.gold, C.ink)));
  termRow(t, ['a', 'b', 'ab', 'ab²', 'a²b³', 'a³b⁵'], 960, 350, 220, 30, [wt('strat4', /first/i), wt('strat4', /second/i), wt('strat4', /product/i), wt('strat5', /powers/i), wt('strat5', /pattern/i), wt('strat5', /sixth/i)], 46, C.accent, T('strat4') + .2);
  pillAt('6th term: a³b⁵ = 4000', 960, 455, t, wt('strat5', /equation/i), 30, C.good, '#fff');
}
function solution(t) {
  termRow(t, ['a', 'b', 'ab', 'ab²', 'a²b³', 'a³b⁵'], 510, 300, 130, 14, [T('s1'), T('s1'), wt('s1', /third/i), wt('s1', /squared/i), wt('s2', /cubed/i), wt('s2', /fifth/i, 1)], 34, C.ink, T('s1'));
  textAt('4000 = 2⁵ × 5³', 510, 450, t, wt('s3', /cubed/i), 46, C.accent, 900);
  textAt('a³ b⁵ = 5³ × 2⁵', 510, 550, t, wt('s4', /Match/i), 46, C.ink, 900);
  textAt('a = 5,   b = 2', 510, 650, t, wt('s5', /\btwo\b/i), 46, C.ink, 900);
  pillAt('first term: 5', 510, 790, t, wt('s5', /Answer/i), 46, C.good, '#fff');
}
function sCheck(t) {
  termRow(t, ['5', '2', '10', '20', '200', '4000'], 510, 380, 130, 14, [wt('chk1', /five/i), wt('chk1', /\btwo\b/i), wt('chk2', /\bten\b/i), wt('chk2', /twenty/i), wt('chk2', /hundred/i), wt('chk3', /thousand/i)], 38, C.accent, T('chk1'));
  pillAt('20 × 200 = 4000  ✓', 510, 600, t, wt('chk3', /checks/i), 42, C.good, '#fff');
}
function yourTurn(t) {
  const h = T('try') + .3;
  termRow(t, ['?', '?', '?', '?', '?', '864'], 510, 330, 130, 14, [h, h, h, h, h, wt('try2', /eight/i)], 38, C.ink, T('try'));
  textAt('864 = 2⁵ × 3³', 510, 480, t, wt('ans1', /cubed/i), 44, C.accent, 900);
  textAt('3, 2, 6, 12, 72, 864', 510, 590, t, wt('ans2', /Check/i), 40, C.ink, 900);
  pillAt('first term: 3', 510, 720, t, wt('ans2', /three/i), 44, C.good, '#fff');
}
const DRAW = { hook: challenge, strat1: strategy, s1: solution, chk1: sCheck, try: yourTurn };
""")

# ---------------------------------------------------------------- 25  2024 #25
from itertools import combinations as _cmb
def _plane(rows, empty):
    S = [(r, c) for r in range(rows) for c in range(3)]; g = n = 0
    for E in _cmb(S, empty):
        s = set(E); n += 1; g += any((r, c) in s and (r, c + 1) in s for r in range(rows) for c in range(2))
    return g, n
check((_plane(4, 4), Fr(300, 495), 3 ** 4 + 12 * 9 + 6, 4 * (2 * 36 + 9) - 6 * 4), ((300, 495), Fr(20, 33), 195, 300))   # (C)
check((_plane(3, 3), Fr(39, 84), 27 + 18), ((39, 84), Fr(13, 28), 45))
video(id="amc-25", slug="airplane-empty-rows", year=2024, num=25, answer="C",
  title="Can the Couple Sit Together? 8 Passengers, 12 Seats", idea="Count the opposite",
  big="8 passengers leave 4 empty seats: 495 ways. Count the bad ones, where no row has 2 empty neighbors. Each row is full, has 1 empty seat (3 ways), or has only its window seats empty: 81 + 108 + 6 = 195. So 300 are good, and 300/495 = 20/33.",
  tags=["probability", "counting", "complementary counting", "combinations", "casework", "problem solving"],
  lines=[("hook", "Twelve seats, eight passengers already sitting. Will a couple still find two seats side by side?"),
         ("q1", "This one is from the twenty twenty four A M C eight. A plane has four rows of seats, with three seats in each row."),
         ("q2", "Eight passengers have boarded and sit randomly. A married couple boards next."),
         ("q3", "What is the probability there are two empty seats next to each other in the same row? Look at the choices on screen."),
         ("strat1", "Now, before we calculate anything, let's think. What makes this problem hard?"),
         ("strat2", "The couple could sit together in lots of different places. Counting all the good seatings directly is tangled."),
         ("strat3", "So let's change the question. Count the opposite: seatings where no two empty seats are side by side."),
         ("strat4", "Think about the four empty seats instead of the eight people. In a bad seating, no row has empty neighbors."),
         ("strat5", "Then each row is full, has one empty seat, or has only its two window seats empty."),
         ("s1", "Okay, step one. Choose four of twelve seats to be empty: twelve times eleven times ten times nine, over twenty four. That's four ninety five."),
         ("s2", "Next, step two. Count the bad ones. If every row has one empty seat, that's three choices per row: eighty one ways."),
         ("s3", "If one row has both window seats empty, another is full, and two have one: twelve times nine, one hundred eight."),
         ("s4", "If two rows have both window seats empty, there are six ways. So the bad total is one ninety five."),
         ("s5", "Then, step three. Good seatings are four ninety five minus one ninety five, which is three hundred."),
         ("s6", "Three hundred over four ninety five simplifies to twenty over thirty three. Answer C."),
         ("chk1", "Now, let's check by counting good seatings directly. Pick one row that has two empty neighbors."),
         ("chk2", "That row has eighty one such seatings, so four rows give three hundred twenty four."),
         ("chk3", "But twenty four seatings have two such rows and were counted twice. Three twenty four minus twenty four is three hundred. Same answer!"),
         ("m1", "A common mistake: treating the two window seats in a row as neighbors. The middle seat sits between them."),
         ("m2", "Another trap: checking only one row. The couple can use any of the four rows."),
         ("try", "Now, your turn. A small plane has three rows of three seats. Six passengers sit randomly."),
         ("try2", "Now, what is the chance that a couple can still sit side by side in one row?"),
         ("pause", "Pause the video now and try it yourself!"),
         ("ans1", "Okay, there are eighty four ways to leave three seats empty. Forty five of them have no empty neighbors."),
         ("ans2", "So, the good ones are thirty nine out of eighty four. That's thirteen over twenty eight."),
         ("recap", "Let's recap. When the good cases are tangled, count the opposite. Then subtract from the total."),
         ("cta", CTA_LINE)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[
              dict(at="hook", word="side", kind="note", text="8 passengers, 12 seats: can a couple sit together?"),
              dict(at="q1", word="three", kind="bullet", text="4 rows of 3 seats"),
              dict(at="q2", word="randomly", kind="bullet", text="8 passengers sit randomly; a couple is next"),
              dict(at="q3", word="choices", kind="note", text="(A) 8/15  (B) 32/55  (C) 20/33  (D) 34/55  (E) 8/11")]),
          dict(from_="strat1", section="STRATEGY", head="Count the opposite.", wide=True, items=[
              dict(at="strat2", kind="warn", text="✗ Good seatings are tangled"),
              dict(at="strat4", word="neighbors", kind="good", text="Bad: no row has two empty neighbors"),
              dict(at="strat5", word="window", kind="good", text="Each row: full, 1 empty, or both windows empty")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Total minus bad", items=[
              dict(at="s1", word="ninety", text="Empty seats: 12·11·10·9 ÷ 24 = 495"),
              dict(at="s2", word="eighty", text="Bad, one empty per row: 3⁴ = 81"),
              dict(at="s3", word="hundred", text="Windows, full, two singles: 12 × 9 = 108"),
              dict(at="s4", word="ninety", text="Two window rows: 6 → bad = 195"),
              dict(at="s5", word="hundred", text="Good = 495 − 195 = 300"),
              dict(at="s6", word="Answer", kind="answer", text="(C) 300/495 = 20/33")]),
          dict(from_="chk1", section="CHECK ANOTHER WAY", head="Count the good ones directly", items=[
              dict(at="chk2", word="twenty", text="One row with empty neighbors: 81 each → 324"),
              dict(at="chk3", word="Same", kind="good", text="324 − 24 counted twice = 300  ✓")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[
              dict(at="m1", word="neighbors", kind="warn", text="✗ The two window seats aren't neighbors"),
              dict(at="m2", word="rows", kind="warn", text="✗ Checking only one row")]),
          dict(from_="try", section="YOUR TURN", pause=True, items=[
              dict(at="try", word="three", kind="bullet", text="3 rows of 3 seats, 6 passengers"),
              dict(at="try2", word="side", kind="bullet", text="Chance a couple can sit side by side?"),
              dict(at="ans1", word="Forty", text="84 ways, 45 with no empty neighbors"),
              dict(at="ans2", word="thirteen", kind="answer", text="39/84 = 13/28")]),
          dict(from_="recap", section="RECAP", items=[
              dict(at="recap", word="opposite", kind="good", text="Good cases tangled? Count the opposite."),
              dict(at="recap", word="subtract", kind="note", text="Then subtract from the total.")])],
  sfx=[("strat3", "opposite", "pop"), ("strat5", "window", "whoosh")],
  js=r"""
function seatGrid(cx, cy, R, E, s = 72, hl = [], k = 1) {
  const g = 12, rg = 26;
  for (let r = 0; r < R; r++) for (let c = 0; c < 3; c++) A(k, () => { const x = cx + (c - 1) * (s + g), y = cy + (r - (R - 1) / 2) * (s + rg), em = E.some(e => e[0] === r && e[1] === c), h = hl.some(e => e[0] === r && e[1] === c);
    rr(x - s / 2, y - s / 2, s, s, 12); ctx.fillStyle = em ? '#fff' : '#ece6f8'; ctx.fill(); ctx.strokeStyle = h ? C.gold : C.soft; ctx.lineWidth = h ? 7 : 4; ctx.stroke();
    if (!em) { circle(x, y - s * .1, s * .18, C.accent); rr(x - s * .26, y + s * .12, s * .52, s * .2, 8); ctx.fillStyle = C.accent; ctx.fill(); } });
}
function tl(t, s, y, t0, col = C.ink, z = 38) { textAt(s, 510, y, t, t0, z, col, 900); }
function challenge(t) {
  const E = [[0, 0], [0, 1], [2, 2], [3, 1]];
  seatGrid(510, 450, 4, E, 80, t > wt('q3', /next/i) ? [[0, 0], [0, 1]] : [], prog(t, T('hook'), .5));
  tl(t, '8 seated, 4 empty', 720, wt('q2', /randomly/i), C.muted, 30);
  pillAt('chance of 2 empty neighbors?', 510, 820, t, wt('q3', /probability/i), 34, C.bad, '#fff');
}
function strategy(t) {
  A(win(t, T('strat2'), T('strat3') + .3, .3, .4), () => { text('row 1? row 2? left pair? right pair? …', 960, 310, 46, C.bad, 900); });
  A(win(t, wt('strat3', /opposite/i) - .3, T('strat4') + .2, .3, .3), () => S(960, 330, pop(t, wt('strat3', /opposite/i) - .3), () => pill('Count the opposite', 0, 0, 56, C.gold, C.ink)));
  A(win(t, T('strat4') + .2, T('strat5'), .3, .3), () => text('focus on the 4 empty seats', 960, 320, 48, C.ink, 900));
  textAt('bad = no row has two empty neighbors', 960, 448, t, wt('strat4', /neighbors/i), 32, C.bad, 900);
  [[560, [], 'full: 1 way', /full/i], [960, [[0, 1]], 'one empty: 3 ways', /\bone\b/i], [1360, [[0, 0], [0, 2]], 'both windows: 1 way', /window/i]].forEach(([x, E, lab, rx]) => {
    const k = prog(t, wt('strat5', rx) - .2, .4); seatGrid(x, 305, 1, E, 64, [], k); A(k, () => text(lab, x, 382, 28, C.ink, 900)); });
}
function solution(t) {
  tl(t, '12·11·10·9 ÷ 24 = 495 ways', 250, wt('s1', /ninety/i));
  tl(t, 'bad (empty seats per row):', 330, wt('s2', /bad/i), C.muted, 30);
  tl(t, '1·1·1·1:  3⁴ = 81', 400, wt('s2', /eighty/i));
  tl(t, '2·1·1·0:  12 × 9 = 108', 470, wt('s3', /hundred/i));
  tl(t, '2·2·0·0:  6', 540, wt('s4', /six/i));
  tl(t, 'bad = 81 + 108 + 6 = 195', 620, wt('s4', /ninety/i), C.bad);
  tl(t, 'good = 495 − 195 = 300', 700, wt('s5', /hundred/i), C.good);
  pillAt('300/495 = 20/33', 510, 820, t, wt('s6', /thirty/i), 44, C.good, '#fff');
}
function sCheck(t) {
  tl(t, 'pick a row with two empty neighbors', 250, T('chk1') + .3, C.muted, 30);
  seatGrid(510, 340, 1, [[0, 0], [0, 1]], 64, [[0, 0], [0, 1]], prog(t, wt('chk1', /neighbors/i), .4));
  tl(t, '2 × 36 + 9 = 81 per row', 440, wt('chk2', /eighty/i));
  tl(t, '4 rows: 4 × 81 = 324', 520, wt('chk2', /twenty/i));
  tl(t, 'two such rows at once: 6 × 4 = 24', 600, wt('chk3', /twice/i), C.bad, 34);
  tl(t, '324 − 24 = 300', 690, wt('chk3', /hundred/i), C.accent, 44);
  pillAt('300  ✓', 510, 810, t, wt('chk3', /Same/i), 44, C.good, '#fff');
}
function yourTurn(t) {
  seatGrid(510, 390, 3, [[0, 1], [1, 0], [2, 2]], 70, [], prog(t, wt('try', /rows/i) - .2, .4));
  tl(t, '9·8·7 ÷ 6 = 84 ways', 610, wt('ans1', /eighty/i), C.ink, 34);
  tl(t, 'no empty neighbors: 45', 670, wt('ans1', /Forty/i), C.bad, 34);
  pillAt('39/84 = 13/28', 510, 800, t, wt('ans2', /thirteen/i), 44, C.good, '#fff');
}
const DRAW = { hook: challenge, strat1: strategy, s1: solution, chk1: sCheck, try: yourTurn };
""")

# ---------------------------------------------------------------- 26  2014 #25
check((5280 // 40, Fr(5280 // 40 * 20, 5280), Fr(1, 2) / 5, Fr(3, 2) / 6, Fr(1, 5)), (132, Fr(1, 2), Fr(1, 10), Fr(1, 4), Fr(1, 5)))   # (B), in units of π
video(id="amc-26", slug="semicircle-bike-ride", year=2014, num=25, answer="B",
  title="Biking Semicircles Down a Closed Mile of Highway", idea="Compare with the straight path",
  big="each semicircle is π/2 times the stretch of road it covers. So the whole wavy path is π/2 times the straight mile: π/2 miles. At 5 miles per hour that takes π/10 hours.",
  tags=["geometry", "circles", "semicircles", "rates", "distance speed time", "pi"],
  lines=[("hook", "A highway is closed, so Robert rides his bike in wavy semicircles all the way down it. How long does the ride take?"),
         ("q1", "This one is from the twenty fourteen A M C eight. A straight one mile stretch of highway, forty feet wide, is closed."),
         ("q2", "Robert rides along it on a path made of semicircles, as shown. He rides at five miles per hour."),
         ("q3", "How many hours will it take him to cover the one mile stretch? Look at the five choices on screen."),
         ("strat1", "Now, before we calculate anything, let's think. What makes this problem hard?"),
         ("strat2", "Counting every semicircle and adding up feet sounds like a lot of work with big numbers."),
         ("strat3", "So let's change the question. How does one semicircle compare with the straight path under it?"),
         ("strat4", "A semicircle is half a circle, so its length is pi over two times its diameter. That's true for every one."),
         ("strat5", "So the whole wavy path is pi over two times the straight mile. No need to count the semicircles!"),
         ("s1", "Okay, step one. The road is forty feet wide, so each semicircle has radius twenty feet and covers forty feet of road."),
         ("s2", "Its length is pi times twenty, which is twenty pi feet. That's pi over two times the forty feet it covers."),
         ("s3", "Next, step two. Since every semicircle stretches by pi over two, the whole path is pi over two miles."),
         ("s4", "Then, step three. Time is distance divided by speed. Pi over two, divided by five, is pi over ten hours."),
         ("s5", "So the ride takes pi over ten hours. Answer B."),
         ("chk1", "Now, let's check by counting. One mile is fifty two eighty feet. Each semicircle covers forty feet, so there are one hundred thirty two."),
         ("chk2", "Each is twenty pi feet long, so the path is twenty six forty pi feet. That's half of fifty two eighty, times pi."),
         ("chk3", "So the path is pi over two miles, and the time is pi over ten hours. Same answer!"),
         ("m1", "A common mistake: using the straight mile. At five miles per hour, that's one fifth of an hour, which isn't a choice."),
         ("m2", "Another trap: using full circles instead of semicircles. That doubles the distance, giving pi over five, answer C."),
         ("try", "Now, your turn. Someone rides semicircles down a closed road that is three miles long."),
         ("try2", "Now, they ride at six miles per hour. How many hours does it take?"),
         ("pause", "Pause the video now and try it yourself!"),
         ("ans1", "Okay, the wavy path is pi over two times three miles, which is three pi over two miles."),
         ("ans2", "So, the time is three pi over two, divided by six. That's pi over four hours."),
         ("recap", "Let's recap. When a path repeats a shape, compare one piece with the straight line under it. Then scale up."),
         ("recap2", "Now, notice the road's width didn't change the answer. Any size semicircles stretch the path by pi over two."),
         ("cta", CTA_LINE)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[
              dict(at="hook", word="long", kind="note", text="A wavy bike path: how long does it take?"),
              dict(at="q1", word="wide", kind="bullet", text="1-mile stretch, 40 feet wide"),
              dict(at="q2", word="semicircles", kind="bullet", text="Path of semicircles at 5 miles per hour"),
              dict(at="q3", word="choices", kind="note", text="(A) π/11  (B) π/10  (C) π/5  (D) 2π/5  (E) 2π/3")]),
          dict(from_="strat1", section="STRATEGY", head="Compare with the straight path.", wide=True, items=[
              dict(at="strat2", kind="warn", text="✗ Count every semicircle and add up feet"),
              dict(at="strat4", word="diameter", kind="good", text="Semicircle = π/2 × its diameter"),
              dict(at="strat5", word="whole", kind="good", text="Whole path = π/2 × the straight mile")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Stretch factor π/2", items=[
              dict(at="s1", word="radius", text="r = 20 ft, covers 40 ft of road"),
              dict(at="s2", word="forty", text="Arc = 20π ft = π/2 × 40 ft"),
              dict(at="s3", word="miles", text="Path = π/2 miles"),
              dict(at="s4", word="ten", text="Time = π/2 ÷ 5 = π/10"),
              dict(at="s5", word="Answer", kind="answer", text="(B) π/10 hours")]),
          dict(from_="chk1", section="CHECK ANOTHER WAY", head="Count the semicircles", items=[
              dict(at="chk1", word="thirty", text="5280 ÷ 40 = 132 semicircles"),
              dict(at="chk2", word="half", text="132 × 20π = 2640π ft = π/2 miles"),
              dict(at="chk3", word="Same", kind="good", text="π/2 ÷ 5 = π/10  ✓")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[
              dict(at="m1", word="fifth", kind="warn", text="✗ Straight mile: 1/5 hour, not a choice"),
              dict(at="m2", word="full", kind="warn", text="✗ Full circles: π/5, answer (C)")]),
          dict(from_="try", section="YOUR TURN", pause=True, items=[
              dict(at="try", word="three", kind="bullet", text="Semicircles down a 3-mile road"),
              dict(at="try2", word="six", kind="bullet", text="6 miles per hour: how many hours?"),
              dict(at="ans1", word="miles", n=1, text="Path = π/2 × 3 = 3π/2 miles"),
              dict(at="ans2", word="four", kind="answer", text="3π/2 ÷ 6 = π/4 hours")]),
          dict(from_="recap", section="RECAP", items=[
              dict(at="recap", word="straight", kind="good", text="Repeating shape? Compare one piece with the straight line."),
              dict(at="recap", word="scale", kind="note", text="Then scale up."),
              dict(at="recap2", word="width", kind="note", text="The width doesn't matter: always × π/2")])],
  sfx=[("strat3", "compare", "pop"), ("strat5", "whole", "whoosh")],
  js=r"""
function road(x0, x1, yc, r) { rr(x0, yc - r - 14, x1 - x0, 2 * r + 28, 10); ctx.fillStyle = '#ddd7e6'; ctx.fill(); seg([x0, yc], [x1, yc], 1, 3, '#fff', [22, 16]); }
function wave(x0, yc, r, n, k, col = C.accent, w = 6) { ctx.strokeStyle = col; ctx.lineWidth = w; for (let i = 0; i < n; i++) { const kk = clamp(k * n - i); if (kk <= 0) break; const cx = x0 + r + 2 * r * i; ctx.beginPath(); if (i % 2 === 0) ctx.arc(cx, yc, r, Math.PI, Math.PI + Math.PI * kk); else ctx.arc(cx, yc, r, Math.PI, Math.PI - Math.PI * kk, true); ctx.stroke(); } }
function wavePt(x0, yc, r, n, k) { const u = clamp(k) * n, i = Math.min(Math.floor(u), n - 1), f = u - i, cx = x0 + r + 2 * r * i, a = i % 2 === 0 ? Math.PI + Math.PI * f : Math.PI - Math.PI * f; return [cx + r * Math.cos(a), yc + r * Math.sin(a)]; }
function bike(x, y) { circle(x, y, 14, C.bad, '#fff', 3); }
function hdim(x0, x1, y, lab, k) { A(k, () => { line([[x0, y], [x1, y]], 3, C.muted); arrowHead(x1, y, 0, 12, C.muted); arrowHead(x0, y, Math.PI, 12, C.muted); text(lab, (x0 + x1) / 2, y + 34, 30, C.ink, 900); }); }
function challenge(t) {
  A(prog(t, T('hook'), .4), () => road(100, 840, 440, 74));
  const k = prog(t, wt('hook', /semicircles/i) - .3, 4); wave(100, 440, 74, 5, k); A(k, () => { const [x, y] = wavePt(100, 440, 74, 5, k); bike(x, y); });
  hdim(100, 840, 575, '1 mile', prog(t, wt('q1', /mile/i) - .2, .4));
  A(prog(t, wt('q1', /forty/i) - .2, .4), () => { line([[880, 352], [880, 528]], 3, C.muted); text('40 ft', 935, 440, 26, C.ink, 900); });
  textAt('5 mph', 470, 300, t, wt('q2', /five/i), 34, C.bad, 900);
  pillAt('hours = ?', 470, 720, t, wt('q3', /hours/i), 40, C.bad, '#fff');
}
function strategy(t) {
  A(win(t, T('strat2'), T('strat3') + .3, .3, .4), () => { text('count every semicircle, add up feet…', 960, 320, 48, C.bad, 900); });
  A(win(t, wt('strat3', /compare/i) - .3, T('strat4') + .2, .3, .3), () => S(960, 330, pop(t, wt('strat3', /compare/i) - .3), () => pill('One piece vs. the straight line under it', 0, 0, 48, C.gold, C.ink)));
  const ka = prog(t, wt('strat4', /half/i) - .2, .8), kd = prog(t, wt('strat4', /diameter/i) - .2, .5);
  if (ka > 0) { ctx.strokeStyle = C.accent; ctx.lineWidth = 7; ctx.beginPath(); ctx.arc(640, 425, 130, Math.PI, Math.PI + Math.PI * ka); ctx.stroke(); }
  if (kd > 0) { seg([510, 425], [770, 425], kd, 7, C.gold); A(kd, () => text('d', 640, 455, 30, C.ink, 900)); }
  textAt('length = ½ × π × d', 1330, 300, t, wt('strat4', /half/i), 44, C.ink, 900);
  textAt('= π/2 × d', 1330, 370, t, wt('strat4', /diameter/i), 44, C.accent, 900);
  textAt('whole path = π/2 × straight', 1330, 445, t, wt('strat5', /whole/i), 38, C.good, 900);
}
function solution(t) {
  A(prog(t, T('s1'), .4), () => { road(100, 840, 330, 74); wave(100, 330, 74, 5, 1); });
  A(prog(t, wt('s1', /forty/i) - .2, .4), () => { line([[880, 242], [880, 418]], 3, C.muted); text('40 ft', 935, 330, 26, C.ink, 900); });
  const kr = prog(t, wt('s1', /radius/i) - .2, .4); A(kr, () => { line([[174, 330], [174, 256]], 4, C.ink); dot(174, 330, 6, C.ink); text('r = 20', 235, 285, 26, C.ink, 900); });
  const kc = prog(t, wt('s1', /covers/i) - .2, .5); seg([100, 330], [248, 330], kc, 7, C.gold);
  textAt('arc = π × 20 = 20π ft', 510, 500, t, wt('s2', /feet/i), 38, C.ink, 900);
  textAt('= π/2 × 40 ft', 510, 565, t, wt('s2', /forty/i), 38, C.accent, 900);
  textAt('path = π/2 × 1 mile = π/2 miles', 510, 650, t, wt('s3', /miles/i), 38, C.ink, 900);
  textAt('time = π/2 ÷ 5 = π/10', 510, 730, t, wt('s4', /\bten\b/i), 40, C.ink, 900);
  pillAt('π/10 hours', 510, 840, t, wt('s5', /Answer/i), 44, C.good, '#fff');
}
function sCheck(t) {
  textAt('5280 ÷ 40 = 132 semicircles', 510, 280, t, wt('chk1', /thirty/i), 40, C.ink, 900);
  textAt('132 × 20π = 2640π ft', 510, 380, t, wt('chk2', /forty/i), 40, C.ink, 900);
  textAt('2640 = ½ × 5280  →  π/2 miles', 510, 480, t, wt('chk2', /half/i), 38, C.accent, 900);
  textAt('π/2 ÷ 5 = π/10 hours', 510, 580, t, wt('chk3', /\bten\b/i), 40, C.ink, 900);
  pillAt('π/10  ✓', 510, 720, t, wt('chk3', /Same/i), 44, C.good, '#fff');
}
function yourTurn(t) {
  const r = 740 / 12, k0 = wt('try', /road/i) - .2;
  A(prog(t, k0, .4), () => road(100, 840, 360, r));
  const k = prog(t, k0, 2.5); wave(100, 360, r, 6, k); A(k, () => { const [x, y] = wavePt(100, 360, r, 6, k); bike(x, y); });
  hdim(100, 840, 480, '3 miles', prog(t, wt('try', /three/i) - .2, .4));
  textAt('6 mph', 470, 570, t, wt('try2', /six/i), 32, C.bad, 900);
  textAt('path = π/2 × 3 = 3π/2 miles', 510, 660, t, wt('ans1', /miles/i, 1), 36, C.accent, 900);
  pillAt('3π/2 ÷ 6 = π/4 hours', 510, 790, t, wt('ans2', /four/i), 42, C.good, '#fff');
}
const DRAW = { hook: challenge, strat1: strategy, s1: solution, chk1: sCheck, try: yourTurn };
""")

# ---------------------------------------------------------------- 27  2013 #25
check(((100 - 2) + (60 + 2) + (80 - 2), 100 + 60 + 80, 102 + 62 + 82, (50 - 3) + (30 - 3)), (238, 240, 246, 74))   # (A), in units of π
video(id="amc-27", slug="ball-on-a-semicircle-track", year=2013, num=25, answer="A",
  title="A Ball Rolling on Semicircles: Follow the Center", idea="Follow the center of the ball",
  big="the center of the ball always stays 2 inches from the track, so it moves on its own semicircles: radius 98 in the first dip, 62 over the hump and 78 in the last dip. π(98 + 62 + 78) = 238π.",
  tags=["geometry", "circles", "semicircles", "arc length", "pi", "rolling"],
  lines=[("hook", "A ball rolls along a wavy track of three half circles. How far does the center of the ball travel?"),
         ("q1", "Here's the problem, from the twenty thirteen A M C eight. A ball four inches across rolls along a track of three semicircles."),
         ("q2", "Their radii are one hundred, sixty, and eighty inches. The ball stays on the track and never slips."),
         ("q3", "How far does the center of the ball travel from A to B? Look at the five choices on screen."),
         ("strat1", "Now, before we calculate anything, let's think. What makes this problem hard?"),
         ("strat2", "It's tempting to just measure the track. But the question asks about the center of the ball, not the track."),
         ("strat3", "So let's change the question. Where exactly is the center of the ball as it rolls?"),
         ("strat4", "The center always stays two inches from the track. So it moves along its own semicircles."),
         ("strat5", "In a dip, the center is closer to the arc's middle, so its radius shrinks by two. Over a hump, it grows by two."),
         ("s1", "Okay, step one. The first arc is a dip of radius one hundred. The center rides on radius ninety eight."),
         ("s2", "Next, step two. The middle arc is a hump of radius sixty. The center rides on radius sixty two."),
         ("s3", "Then, step three. The last arc is a dip of radius eighty. The center rides on radius seventy eight."),
         ("s4", "A semicircle of radius r has length pi times r. So the total is pi times ninety eight plus sixty two plus seventy eight."),
         ("s5", "That's two hundred thirty eight pi. Answer A."),
         ("chk1", "Now, let's check another way. The track itself is pi times one hundred plus sixty plus eighty, which is two forty pi."),
         ("chk2", "The center loses two pi in each dip and gains two pi on the hump. That's minus two pi overall."),
         ("chk3", "Two forty pi minus two pi is two thirty eight pi. Same answer!"),
         ("m1", "A common mistake: measuring the track itself. That gives two forty pi, answer B."),
         ("m2", "Another trap: adding two to every radius. That gives two forty six pi, which isn't a choice."),
         ("try", "Now, your turn. A ball six inches across rolls through two dips, with radii fifty and thirty inches."),
         ("try2", "Now, how far does the center of the ball travel?"),
         ("pause", "Pause the video now and try it yourself!"),
         ("ans1", "Okay, the ball's radius is three, so each dip shrinks by three. The center rides on radii forty seven and twenty seven."),
         ("ans2", "So, the center travels pi times seventy four, which is seventy four pi inches."),
         ("recap", "Let's recap. When something rolls, follow its center. The center's path tells you the true distance."),
         ("cta", CTA_LINE)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[
              dict(at="hook", word="center", kind="note", text="Three semicircle arcs: how far does the ball's center go?"),
              dict(at="q1", word="four", kind="bullet", text="Ball 4 inches across, track of 3 semicircles"),
              dict(at="q2", word="eighty", kind="bullet", text="R₁ = 100,  R₂ = 60,  R₃ = 80 inches"),
              dict(at="q3", word="choices", kind="note", text="(A) 238π  (B) 240π  (C) 260π  (D) 280π  (E) 500π")]),
          dict(from_="strat1", section="STRATEGY", head="Follow the center of the ball.", wide=True, items=[
              dict(at="strat2", kind="warn", text="✗ Measuring the track itself"),
              dict(at="strat4", word="two", kind="good", text="The center stays 2 inches from the track"),
              dict(at="strat5", word="grows", kind="good", text="Dip: radius − 2.   Hump: radius + 2.")]),
          dict(from_="s1", section="WORKED SOLUTION", head="The center's own semicircles", items=[
              dict(at="s1", word="eight", text="Dip R₁: 100 − 2 = 98"),
              dict(at="s2", word="two", n=1, text="Hump R₂: 60 + 2 = 62"),
              dict(at="s3", word="seventy", text="Dip R₃: 80 − 2 = 78"),
              dict(at="s4", word="pi", text="Length = π(98 + 62 + 78)"),
              dict(at="s5", word="Answer", kind="answer", text="(A) 238π")]),
          dict(from_="chk1", section="CHECK ANOTHER WAY", head="Start from the track", items=[
              dict(at="chk1", word="forty", text="Track: π(100 + 60 + 80) = 240π"),
              dict(at="chk2", word="overall", text="Dips −2π each, hump +2π: −2π overall"),
              dict(at="chk3", word="Same", kind="good", text="240π − 2π = 238π  ✓")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[
              dict(at="m1", word="track", kind="warn", text="✗ The track's length: 240π, answer (B)"),
              dict(at="m2", word="every", kind="warn", text="✗ + 2 on every radius: 246π, not a choice")]),
          dict(from_="try", section="YOUR TURN", pause=True, items=[
              dict(at="try", word="thirty", kind="bullet", text="Ball 6 inches across; dips of radius 50 and 30"),
              dict(at="try2", word="center", kind="bullet", text="How far does the center travel?"),
              dict(at="ans1", word="forty", text="Ball radius 3: center radii 47 and 27"),
              dict(at="ans2", word="seventy", kind="answer", text="47π + 27π = 74π inches")]),
          dict(from_="recap", section="RECAP", items=[
              dict(at="recap", word="center", kind="good", text="Something rolls? Follow its center."),
              dict(at="recap", word="distance", kind="note", text="The center's path is the true distance.")])],
  sfx=[("strat3", "center", "pop"), ("strat5", "shrinks", "whoosh")],
  js=r"""
/* rs: [[radius, +1 dip | -1 hump], ...] in units; u px per unit; off = ball radius in px (drawn larger than scale) */
function arcsOf(x0, u, rs) { let x = x0; return rs.map(([R, d]) => { const c = x + R * u; x += 2 * R * u; return [c, R * u, d]; }); }
function track(x0, yc, u, rs, k = 1, col = C.ink, w = 5, off = 0, dash = null) {
  const A_ = arcsOf(x0, u, rs), n = A_.length; ctx.save(); if (dash) ctx.setLineDash(dash); ctx.strokeStyle = col; ctx.lineWidth = w;
  A_.forEach(([c, r, d], i) => { const kk = clamp(k * n - i); if (kk <= 0) return; const rad = r - d * off; ctx.beginPath();
    if (d > 0) ctx.arc(c, yc, rad, Math.PI, Math.PI - Math.PI * kk, true); else ctx.arc(c, yc, rad, Math.PI, Math.PI + Math.PI * kk); ctx.stroke(); });
  ctx.restore();
}
function centerPt(x0, yc, u, rs, k, off) { const A_ = arcsOf(x0, u, rs), n = A_.length, v = clamp(k) * n, i = Math.min(Math.floor(v), n - 1), f = v - i, [c, r, d] = A_[i], rad = r - d * off, a = d > 0 ? Math.PI - Math.PI * f : Math.PI + Math.PI * f; return [c + rad * Math.cos(a), yc + rad * Math.sin(a)]; }
function ball(p, r) { circle(p[0], p[1], r, '#3a2f55', '#fff', 3); dot(p[0], p[1], 4, '#fff'); }
const TR = [[100, 1], [60, -1], [80, 1]], U = 1.7, X0 = 100, YC = 430, BR = 14;
function challenge(t) {
  A(prog(t, T('hook'), .3), () => { seg([X0 - 20, YC], [X0 + 480 * U + 20, YC], 1, 2, C.soft, [8, 8]); text('A', X0 - 6, YC - 30, 30, C.ink, 900); text('B', X0 + 480 * U + 6, YC - 30, 30, C.ink, 900); });
  track(X0, YC, U, TR, prog(t, T('hook'), 1.2));
  const k = prog(t, wt('hook', /rolls/i), 4); A(prog(t, T('hook') + .3, .3), () => ball(centerPt(X0, YC, U, TR, k, BR), BR));
  const AR = arcsOf(X0, U, TR);
  [['100', /hundred/i], ['60', /sixty/i], ['80', /eighty/i]].forEach(([s, rx], i) => { const [c, r, d] = AR[i]; textAt(s, c, YC + d * (r + 34), t, wt('q2', rx), 30, C.accent, 900); });
  pillAt('center travels how far?', 510, 820, t, wt('q3', /center/i), 36, C.bad, '#fff');
}
function strategy(t) {
  A(win(t, T('strat2'), T('strat3') + .3, .3, .4), () => { text('track length?  The question asks about the center', 960, 320, 46, C.bad, 900); });
  A(win(t, wt('strat3', /center/i) - .3, T('strat4') + .2, .3, .3), () => S(960, 330, pop(t, wt('strat3', /center/i) - .3), () => pill('Where is the center of the ball?', 0, 0, 52, C.gold, C.ink)));
  const k0 = prog(t, T('strat4') + .2, .4), kp = prog(t, wt('strat4', /semicircles/i) - .2, .8), b = 26;
  A(k0, () => { ctx.strokeStyle = C.ink; ctx.lineWidth = 6; ctx.beginPath(); ctx.arc(700, 290, 130, 0, Math.PI); ctx.stroke(); ctx.beginPath(); ctx.arc(1220, 430, 130, Math.PI, 2 * Math.PI); ctx.stroke(); });
  if (kp > 0) { ctx.save(); ctx.setLineDash([10, 8]); ctx.strokeStyle = C.accent; ctx.lineWidth = 4; ctx.beginPath(); ctx.arc(700, 290, 130 - b, Math.PI, Math.PI - Math.PI * kp, true); ctx.stroke(); ctx.beginPath(); ctx.arc(1220, 430, 130 + b, Math.PI, Math.PI + Math.PI * kp); ctx.stroke(); ctx.restore(); }
  A(k0, () => { const a1 = Math.PI - Math.PI * kp, a2 = Math.PI + Math.PI * kp; ball([700 + (130 - b) * Math.cos(a1), 290 + (130 - b) * Math.sin(a1)], b); ball([1220 + (130 + b) * Math.cos(a2), 430 + (130 + b) * Math.sin(a2)], b); });
  textAt('dip: r − 2', 470, 330, t, wt('strat5', /shrinks/i), 36, C.accent, 900);
  textAt('hump: r + 2', 1530, 300, t, wt('strat5', /grows/i), 36, C.accent, 900);
}
function solution(t) {
  const AR = arcsOf(X0, U, TR), k = prog(t, T('s1'), .4);
  A(k, () => track(X0, YC, U, TR, 1));
  [['100', 0], ['60', 1], ['80', 2]].forEach(([s, i]) => { const [c, r, d] = AR[i]; A(k, () => text(s, c, YC + d * (r + 34), 26, C.muted, 900)); });
  const tk = [wt('s1', /eight/i), wt('s2', /\btwo\b/i, 1), wt('s3', /seventy/i)], lab = ['98', '62', '78'];
  tk.forEach((t0, i) => { const kk = prog(t, t0 - .4, .6), [c, r, d] = AR[i]; if (kk > 0) { track(X0 + 2 * TR.slice(0, i).reduce((s, v) => s + v[0], 0) * U, YC, U, [TR[i]], kk, C.accent, 4, BR, [10, 8]); A(kk, () => text(lab[i], c, YC + d * 60, 34, C.accent, 900)); } });
  textAt('π(98 + 62 + 78) = 238π', 510, 720, t, wt('s4', /total/i), 42, C.ink, 900);
  pillAt('238π', 510, 830, t, wt('s5', /Answer/i), 48, C.good, '#fff');
}
function sCheck(t) {
  textAt('track: π(100 + 60 + 80) = 240π', 510, 270, t, wt('chk1', /forty/i), 40, C.ink, 900);
  textAt('each dip: − 2π     the hump: + 2π', 510, 370, t, wt('chk2', /gains/i), 36, C.accent, 900);
  textAt('− 2π − 2π + 2π = − 2π', 510, 450, t, wt('chk2', /overall/i), 40, C.ink, 900);
  textAt('240π − 2π = 238π', 510, 560, t, wt('chk3', /thirty/i), 44, C.ink, 900);
  pillAt('238π  ✓', 510, 690, t, wt('chk3', /Same/i), 44, C.good, '#fff');
}
const TY = [[50, 1], [30, 1]], UY = 5, XY = 110, YY = 330;
function yourTurn(t) {
  const AR = arcsOf(XY, UY, TY), k0 = wt('try', /dips/i) - .2;
  track(XY, YY, UY, TY, prog(t, k0, 1));
  const kb = prog(t, k0, 3); A(prog(t, k0, .3), () => ball(centerPt(XY, YY, UY, TY, kb, 15), 15));
  textAt('50', AR[0][0], YY + 290, t, wt('try', /fifty/i), 30, C.accent, 900); textAt('30', AR[1][0], YY + 190, t, wt('try', /thirty/i), 30, C.accent, 900);
  textAt('center radii: 47 and 27', 640, 700, t, wt('ans1', /forty/i), 34, C.ink, 900);
  pillAt('47π + 27π = 74π', 640, 800, t, wt('ans2', /seventy/i), 42, C.good, '#fff');
}
const DRAW = { hook: challenge, strat1: strategy, s1: solution, chk1: sCheck, try: yourTurn };
""")

# ---------------------------------------------------------------- 28  2019 #21
def _tri(P): return Fr(abs(sum(P[i][0] * P[(i + 1) % 3][1] - P[(i + 1) % 3][0] * P[i][1] for i in range(3))), 2)
check((_tri([(0, 1), (4, 5), (-4, 5)]), 8 * 4 - 8 - 8, _tri([(0, 1), (4, 9), (-4, 9)])), (16, 16, 32))   # (E)
video(id="amc-28", slug="triangle-from-three-lines", year=2019, num=21, answer="E",
  title="The Triangle Formed by Three Lines: Find the Area", idea="Sketch first, then read off base and height",
  big="sketch the lines. y = 5 is flat, so it makes the base; the slanted lines meet it at x = 4 and x = −4 (base 8) and cross each other at (0, 1) (height 4). Area = ½ × 8 × 4 = 16.",
  tags=["coordinate geometry", "lines", "triangles", "area", "graphing", "algebra"],
  lines=[("hook", "Three straight lines cross to make a triangle. What is its area?"),
         ("q1", "This one is from the twenty nineteen A M C eight. Three lines are given by their equations."),
         ("q2", "They are y equals five, y equals one plus x, and y equals one minus x."),
         ("q3", "What is the area of the triangle they form? The choices are four, eight, ten, twelve, or sixteen."),
         ("strat1", "Now, before we calculate anything, let's think. What makes this problem hard?"),
         ("strat2", "Working only with equations, it's hard to see which points matter, or which side is the base."),
         ("strat3", "So let's change the question. Sketch the lines first. Then read off the base and the height."),
         ("strat4", "Y equals five is a flat line. The other two lines cross where x is zero, at y equals one."),
         ("strat5", "The flat line makes a perfect base, and the height is just the straight drop to the bottom corner."),
         ("s1", "Okay, step one. Find where y equals one plus x meets y equals five. That's at x equals four."),
         ("s2", "By symmetry, y equals one minus x meets y equals five at x equals negative four."),
         ("s3", "Next, step two. The base runs from negative four to four. That's eight units long."),
         ("s4", "The bottom corner is at y equals one, so the height is five minus one, which is four."),
         ("s5", "Then, step three. The area is one half, times eight, times four. That's sixteen. Answer E."),
         ("chk1", "Now, let's check another way. Draw a box around the triangle: eight wide and four tall, with area thirty two."),
         ("chk2", "Two right triangles are left over, each with legs four and four. Each one has area eight."),
         ("chk3", "Thirty two minus eight minus eight is sixteen. Same answer!"),
         ("m1", "A common mistake: forgetting the one half. Eight times four is thirty two, which isn't even a choice."),
         ("m2", "Another trap: using only half the base, four, from the middle to one side. That gives eight, answer B."),
         ("try", "Now, your turn. The lines are y equals nine, y equals two x plus one, and y equals one minus two x."),
         ("try2", "Now, what is the area of the triangle they form?"),
         ("pause", "Pause the video now and try it yourself!"),
         ("ans1", "Okay, the slanted lines meet y equals nine at x equals four and negative four. The base is eight."),
         ("ans2", "So, the height is nine minus one, which is eight. The area is one half times eight times eight, thirty two."),
         ("recap", "Let's recap. With lines and equations, sketch first. The picture shows you the base and the height."),
         ("recap2", "Now, notice how a flat line like y equals five makes the base easy to measure. Look for one like it."),
         ("cta", CTA_LINE)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[
              dict(at="hook", word="area", kind="note", text="Three lines make a triangle: its area?"),
              dict(at="q1", word="equations", kind="bullet", text="Three lines, given by equations"),
              dict(at="q2", word="minus", kind="bullet", text="y = 5,   y = 1 + x,   y = 1 − x"),
              dict(at="q3", word="choices", kind="note", text="(A) 4  (B) 8  (C) 10  (D) 12  (E) 16")]),
          dict(from_="strat1", section="STRATEGY", head="Sketch first, then read off base and height.", wide=True, items=[
              dict(at="strat2", kind="warn", text="✗ Equations alone hide the shape"),
              dict(at="strat4", word="flat", kind="good", text="y = 5 is flat; the slanted lines cross at (0, 1)"),
              dict(at="strat5", word="base", kind="good", text="Flat base, straight-down height")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Corners, base, height", items=[
              dict(at="s1", word="four", text="1 + x = 5 → x = 4"),
              dict(at="s2", word="negative", text="1 − x = 5 → x = −4"),
              dict(at="s3", word="eight", text="Base = 4 − (−4) = 8"),
              dict(at="s4", word="four", text="Height = 5 − 1 = 4"),
              dict(at="s5", word="Answer", kind="answer", text="(E) ½ × 8 × 4 = 16")]),
          dict(from_="chk1", section="CHECK ANOTHER WAY", head="Box it in", items=[
              dict(at="chk1", word="thirty", text="Box: 8 × 4 = 32"),
              dict(at="chk2", word="eight", text="Two corner triangles: 8 each"),
              dict(at="chk3", word="Same", kind="good", text="32 − 8 − 8 = 16  ✓")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[
              dict(at="m1", word="half", kind="warn", text="✗ Forgot the ½: 32, not a choice"),
              dict(at="m2", word="four", kind="warn", text="✗ Half the base: 8, answer (B)")]),
          dict(from_="try", section="YOUR TURN", pause=True, items=[
              dict(at="try", word="nine", kind="bullet", text="y = 9,   y = 2x + 1,   y = 1 − 2x"),
              dict(at="try2", word="area", kind="bullet", text="Area of the triangle?"),
              dict(at="ans1", word="eight", text="Corners at x = ±4: base 8"),
              dict(at="ans2", word="thirty", kind="answer", text="Height 8: ½ × 8 × 8 = 32")]),
          dict(from_="recap", section="RECAP", items=[
              dict(at="recap", word="sketch", kind="good", text="Lines and equations? Sketch first."),
              dict(at="recap", word="height", kind="note", text="The picture shows the base and the height."),
              dict(at="recap2", word="flat", kind="note", text="Look for a flat line to use as the base.")])],
  sfx=[("strat3", "Sketch", "pop"), ("strat5", "base", "whoosh")],
  js=r"""
function Pt(o, x, y) { return [o[0] + x * o[2], o[1] - y * o[2]]; }
function grid(o, x0, x1, y0, y1, k, labs = true) { A(k, () => {
  for (let x = x0; x <= x1; x++) line([Pt(o, x, y0), Pt(o, x, y1)], 1, '#ece6f5');
  for (let y = y0; y <= y1; y++) line([Pt(o, x0, y), Pt(o, x1, y)], 1, '#ece6f5');
  line([Pt(o, x0, 0), Pt(o, x1, 0)], 2, C.muted); line([Pt(o, 0, y0), Pt(o, 0, y1)], 2, C.muted);
  if (labs) { for (let x = x0; x <= x1; x += 2) if (x) { const p = Pt(o, x, 0); text(String(x), p[0], p[1] + 20, 18, C.muted, 800); } for (let y = y0; y <= y1; y += 2) if (y > 0) { const p = Pt(o, 0, y); text(String(y), p[0] - 18, p[1], 18, C.muted, 800); } } }); }
function L2(o, a, b, k, col, w = 5) { seg(Pt(o, a[0], a[1]), Pt(o, b[0], b[1]), k, w, col); }
function triFill(o, P, k, col = 'rgba(106,63,208,.22)') { A(k, () => poly(P.map(p => Pt(o, p[0], p[1])), col, null, 0)); }
const O1 = [510, 690, 52];
function three(t, o, tk, lab) {
  L2(o, [-6, 5], [6, 5], prog(t, tk[0], .6), C.ink); L2(o, [-2, -1], [6, 7], prog(t, tk[1], .6), C.accent); L2(o, [-6, 7], [2, -1], prog(t, tk[2], .6), C.good);
  if (lab) { A(prog(t, tk[0], .4), () => text('y = 5', Pt(o, -5.2, 4.55)[0], Pt(o, -5.2, 4.55)[1], 24, C.ink, 900)); A(prog(t, tk[1], .4), () => text('y = 1 + x', Pt(o, 5.7, 5.6)[0], Pt(o, 5.7, 5.6)[1], 24, C.accent, 900)); A(prog(t, tk[2], .4), () => text('y = 1 − x', Pt(o, -5.7, 5.6)[0], Pt(o, -5.7, 5.6)[1], 24, C.good, 900)); }
}
function challenge(t) {
  grid(O1, -6, 6, -1, 7, prog(t, T('hook'), .4));
  three(t, O1, [wt('q2', /five/i), wt('q2', /plus/i), wt('q2', /minus/i)], true);
  triFill(O1, [[0, 1], [4, 5], [-4, 5]], prog(t, wt('q3', /triangle/i) - .2, .5));
  pillAt('area = ?', 510, 820, t, wt('q3', /area/i), 38, C.bad, '#fff');
}
function strategy(t) {
  A(win(t, T('strat2'), T('strat3') + .3, .3, .4), () => { text('y = 5,   y = 1 + x,   y = 1 − x   … which side is the base?', 960, 320, 44, C.bad, 900); });
  A(win(t, wt('strat3', /Sketch/i) - .3, T('strat4') + .2, .3, .3), () => S(960, 330, pop(t, wt('strat3', /Sketch/i) - .3), () => pill('Sketch first', 0, 0, 56, C.gold, C.ink)));
  const o = [960, 448, 26], k0 = T('strat4') + .2;
  grid(o, -6, 6, -1, 7, prog(t, k0, .4), false); three(t, o, [k0, k0 + .2, k0 + .4], false);
  triFill(o, [[0, 1], [4, 5], [-4, 5]], prog(t, wt('strat4', /cross/i), .4));
  A(prog(t, wt('strat4', /one/i) - .2, .4), () => dot(...Pt(o, 0, 1), 7, C.bad));
  textAt('flat line → base', 470, 300, t, wt('strat4', /flat/i), 36, C.ink, 900);
  textAt('cross at (0, 1)', 470, 380, t, wt('strat4', /cross/i), 36, C.ink, 900);
  A(prog(t, wt('strat5', /base/i) - .2, .4), () => L2(o, [-4, 5], [4, 5], 1, C.gold, 8)); textAt('base on y = 5', 1460, 300, t, wt('strat5', /base/i), 36, C.gold, 900);
  A(prog(t, wt('strat5', /height/i) - .2, .4), () => seg(Pt(o, 0, 5), Pt(o, 0, 1), 1, 5, C.bad, [8, 6])); textAt('height: straight down', 1460, 380, t, wt('strat5', /height/i), 36, C.bad, 900);
}
function solution(t) {
  const o = [510, 680, 52];
  grid(o, -6, 6, -1, 7, prog(t, T('s1'), .4)); three(t, o, [T('s1'), T('s1'), T('s1')], true);
  triFill(o, [[0, 1], [4, 5], [-4, 5]], prog(t, T('s1') + .3, .4));
  A(prog(t, wt('s1', /four/i) - .2, .4), () => { dot(...Pt(o, 4, 5), 8, C.bad); text('(4, 5)', Pt(o, 4, 5)[0] + 52, Pt(o, 4, 5)[1] + 26, 24, C.ink, 900); });
  A(prog(t, wt('s2', /negative/i) - .2, .4), () => { dot(...Pt(o, -4, 5), 8, C.bad); text('(−4, 5)', Pt(o, -4, 5)[0] - 56, Pt(o, -4, 5)[1] + 26, 24, C.ink, 900); });
  A(prog(t, wt('s3', /eight/i) - .2, .4), () => { L2(o, [-4, 5], [4, 5], 1, C.gold, 8); text('8', Pt(o, 0, 5.5)[0], Pt(o, 0, 5.5)[1], 32, C.ink, 900); });
  A(prog(t, wt('s4', /height/i) - .2, .4), () => { seg(Pt(o, 0, 5), Pt(o, 0, 1), 1, 5, C.bad, [8, 6]); dot(...Pt(o, 0, 1), 8, C.bad); text('4', Pt(o, .5, 3)[0], Pt(o, .5, 3)[1], 32, C.bad, 900); });
  pillAt('½ × 8 × 4 = 16', 510, 830, t, wt('s5', /sixteen/i), 44, C.good, '#fff');
}
function sCheck(t) {
  const o = [510, 680, 52];
  grid(o, -6, 6, -1, 7, prog(t, T('chk1'), .3), false); triFill(o, [[0, 1], [4, 5], [-4, 5]], prog(t, T('chk1'), .3));
  A(prog(t, wt('chk1', /box/i) - .2, .4), () => { ctx.save(); ctx.setLineDash([10, 6]); poly([Pt(o, -4, 1), Pt(o, 4, 1), Pt(o, 4, 5), Pt(o, -4, 5)], null, C.ink, 4); ctx.restore(); });
  textAt('box: 8 × 4 = 32', 510, 280, t, wt('chk1', /thirty/i), 40, C.ink, 900);
  const k2 = prog(t, wt('chk2', /left/i) - .2, .4);
  triFill(o, [[-4, 1], [0, 1], [-4, 5]], k2, 'rgba(224,82,74,.3)'); triFill(o, [[4, 1], [0, 1], [4, 5]], k2, 'rgba(224,82,74,.3)');
  textAt('8', Pt(o, -2.8, 2.3)[0], Pt(o, -2.8, 2.3)[1], t, wt('chk2', /eight/i), 34, C.bad, 900); textAt('8', Pt(o, 2.8, 2.3)[0], Pt(o, 2.8, 2.3)[1], t, wt('chk2', /eight/i), 34, C.bad, 900);
  pillAt('32 − 8 − 8 = 16  ✓', 510, 830, t, wt('chk3', /Same/i), 42, C.good, '#fff');
}
function yourTurn(t) {
  const o = [510, 720, 38];
  grid(o, -6, 6, -1, 10, prog(t, T('try'), .4));
  L2(o, [-6, 9], [6, 9], prog(t, wt('try', /nine/i), .6), C.ink); L2(o, [-1, -1], [4.5, 10], prog(t, wt('try', /plus/i), .6), C.accent); L2(o, [-4.5, 10], [1, -1], prog(t, wt('try', /minus/i), .6), C.good);
  triFill(o, [[0, 1], [4, 9], [-4, 9]], prog(t, wt('try2', /triangle/i) - .2, .4));
  A(prog(t, wt('ans1', /negative/i) - .2, .4), () => { L2(o, [-4, 9], [4, 9], 1, C.gold, 7); dot(...Pt(o, 4, 9), 7, C.bad); dot(...Pt(o, -4, 9), 7, C.bad); });
  A(prog(t, wt('ans2', /height/i) - .2, .4), () => seg(Pt(o, 0, 9), Pt(o, 0, 1), 1, 5, C.bad, [8, 6]));
  textAt('base 8, height 8', 510, 290, t, wt('ans2', /height/i), 32, C.ink, 900);
  pillAt('½ × 8 × 8 = 32', 510, 830, t, wt('ans2', /thirty/i), 42, C.good, '#fff');
}
const DRAW = { hook: challenge, strat1: strategy, s1: solution, chk1: sCheck, try: yourTurn };
""")

# ---------------------------------------------------------------- 29  2020 #25
def _lay(W, H, s, p):
    q = H - p - s; a, b = s + q, p + s
    return (a + s + b, p + a, b + q)
check(((3322 - 2020) // 2, _lay(3322, 2020, 651, 700), (1000 - 700) // 2, _lay(1000, 700, 150, 300)), (651, (3322, 2020, 2020), 150, (1000, 700, 700)))   # (A)
video(id="amc-29", slug="squares-in-a-rectangle", year=2020, num=25, answer="A",
  title="Three Squares in a 3322 × 2020 Rectangle", idea="Name one unknown and chase lengths",
  big="call the middle square's side s and the rectangles' heights p and q. The left square is s + q, the right square is p + s, and the height is p + s + q = 2020. The width is (s + q) + s + (p + s) = 2s + 2020 = 3322, so s = 651.",
  tags=["geometry", "rectangles", "squares", "algebra", "length chasing", "problem solving"],
  lines=[("hook", "Three squares and two rectangles fit together into one big rectangle. Can we find the middle square?"),
         ("q1", "Now, here's the problem, from the twenty twenty A M C eight. Two rectangles and three squares form a big rectangle."),
         ("q2", "The big rectangle is thirty three twenty two units wide and twenty twenty units high."),
         ("q3", "What is the side length of the middle square, S two? The choices are on screen."),
         ("strat1", "Now, before we calculate anything, let's think. What makes this problem hard?"),
         ("strat2", "There are lots of unknown lengths: three squares and two rectangles. It looks like too many to solve."),
         ("strat3", "So let's change the question. Name just a few lengths, then chase the others across the picture."),
         ("strat4", "Call the middle square's side s. Call the bottom rectangle's height p, and the top rectangle's height q."),
         ("strat5", "Now every other length can be written with s, p, and q. Then compare the width and the height."),
         ("s1", "Okay, step one. The left square's side is s plus q, since it matches the middle square and the top rectangle."),
         ("s2", "The right square's side is p plus s, since it matches the bottom rectangle and the middle square."),
         ("s3", "Next, step two. The height is p plus s plus q, and that's twenty twenty."),
         ("s4", "The width is the three squares side by side: s plus q, then s, then p plus s."),
         ("s5", "That's two s, plus p plus s plus q. So the width is two s plus twenty twenty."),
         ("s6", "Now, step three. Two s plus twenty twenty is thirty three twenty two. So two s is thirteen hundred two."),
         ("s7", "So s is six fifty one. Answer A."),
         ("chk1", "Now, let's check with real numbers. Pick p as seven hundred, so q is six sixty nine."),
         ("chk2", "The left square is thirteen twenty, and the right square is thirteen fifty one. Add six fifty one in the middle."),
         ("chk3", "Thirteen twenty plus six fifty one plus thirteen fifty one is thirty three twenty two. It checks out!"),
         ("m1", "A common mistake: assuming the two rectangles have the same height. Nothing says so, and we never needed it."),
         ("m2", "Another trap: subtracting twenty twenty from thirty three twenty two and stopping. That gives two s, not s."),
         ("try", "Now, your turn. The same layout forms a rectangle one thousand units wide and seven hundred units high."),
         ("try2", "Now, what is the side of the middle square?"),
         ("pause", "Pause the video now and try it yourself!"),
         ("ans1", "Okay, the width is two s plus the height. So two s plus seven hundred is one thousand."),
         ("ans2", "So, two s is three hundred, and s is one fifty."),
         ("recap", "Let's recap. With many unknown lengths, name a few, chase the rest, then compare two ways to measure."),
         ("cta", CTA_LINE)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[
              dict(at="hook", word="middle", kind="note", text="3 squares + 2 rectangles: the middle square?"),
              dict(at="q1", word="squares", kind="bullet", text="R₁, R₂, S₁, S₂, S₃ form one rectangle"),
              dict(at="q2", word="high", kind="bullet", text="3322 wide, 2020 high"),
              dict(at="q3", word="choices", kind="note", text="(A) 651  (B) 655  (C) 656  (D) 662  (E) 666")]),
          dict(from_="strat1", section="STRATEGY", head="Name a few lengths, chase the rest.", wide=True, items=[
              dict(at="strat2", kind="warn", text="✗ Five unknown shapes"),
              dict(at="strat4", word="side", kind="good", text="S₂ side s; rectangle heights p (bottom), q (top)"),
              dict(at="strat5", word="compare", kind="good", text="Write all lengths with s, p, q; compare width and height")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Chase the lengths", items=[
              dict(at="s1", word="plus", text="S₁ side = s + q"),
              dict(at="s2", word="plus", text="S₃ side = p + s"),
              dict(at="s3", word="twenty", text="Height: p + s + q = 2020"),
              dict(at="s5", word="twenty", text="Width: (s + q) + s + (p + s) = 2s + 2020"),
              dict(at="s6", word="hundred", text="2s = 3322 − 2020 = 1302"),
              dict(at="s7", word="Answer", kind="answer", text="(A) s = 651")]),
          dict(from_="chk1", section="CHECK ANOTHER WAY", head="Try real numbers", items=[
              dict(at="chk1", word="nine", text="p = 700, q = 669"),
              dict(at="chk2", word="middle", text="S₁ = 1320, S₂ = 651, S₃ = 1351"),
              dict(at="chk3", word="checks", kind="good", text="1320 + 651 + 1351 = 3322  ✓")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[
              dict(at="m1", word="height", kind="warn", text="✗ Assuming the rectangles match in height"),
              dict(at="m2", word="stopping", kind="warn", text="✗ 3322 − 2020 = 1302 is 2s, not s")]),
          dict(from_="try", section="YOUR TURN", pause=True, items=[
              dict(at="try", word="high", kind="bullet", text="Same layout: 1000 wide, 700 high"),
              dict(at="try2", word="middle", kind="bullet", text="Side of the middle square?"),
              dict(at="ans1", word="thousand", text="2s + 700 = 1000"),
              dict(at="ans2", word="fifty", kind="answer", text="2s = 300 → s = 150")]),
          dict(from_="recap", section="RECAP", items=[
              dict(at="recap", word="chase", kind="good", text="Many unknown lengths? Name a few, chase the rest."),
              dict(at="recap", word="measure", kind="note", text="Then compare two ways to measure.")])],
  sfx=[("strat3", "Name", "pop"), ("strat5", "compare", "whoosh")],
  js=r"""
function lay(W, H, s, p, sc, x0, y0) { const q = H - p - s, a = s + q, b = p + s, R = (x, y, w, h) => [x0 + x * sc, y0 - (y + h) * sc, w * sc, h * sc];
  return { R1: R(0, 0, a + s, p), S1: R(0, p, a, a), S2: R(a, p, s, s), S3: R(a + s, 0, b, b), R2: R(a, p + s, W - a, q) }; }
const FILL = { R1: '#efe9fb', R2: '#efe9fb', S1: '#fff3c4', S2: '#ffd9d4', S3: '#d9f0e0' }, NAME = { R1: 'R₁', R2: 'R₂', S1: 'S₁', S2: 'S₂', S3: 'S₃' };
function box(r, fill, k) { A(k, () => { ctx.fillStyle = fill; ctx.fillRect(r[0], r[1], r[2], r[3]); ctx.strokeStyle = C.ink; ctx.lineWidth = 3; ctx.strokeRect(r[0], r[1], r[2], r[3]); }); }
function mid(r) { return [r[0] + r[2] / 2, r[1] + r[3] / 2]; }
function drawLay(G, k, labs, size = 30) { Object.keys(FILL).forEach(n => box(G[n], FILL[n], k)); if (labs) Object.keys(labs).forEach(n => A(k, () => { const [x, y] = mid(G[n]); text(labs[n], x, y, size, C.ink, 900); })); }
function labAt(G, n, s, t, t0, size = 30, col = C.accent) { const [x, y] = mid(G[n]); textAt(s, x, y + (n === 'S2' ? 0 : 0), t, t0, size, col, 900); }
const G1 = lay(3322, 2020, 651, 700, .25, 95, 760);
function challenge(t) {
  drawLay(G1, prog(t, T('hook'), .5), NAME);
  A(prog(t, wt('q2', /thirty/i) - .2, .4), () => { line([[95, 790], [925, 790]], 3, C.muted); arrowHead(925, 790, 0, 12, C.muted); arrowHead(95, 790, Math.PI, 12, C.muted); text('3322', 510, 822, 30, C.ink, 900); });
  A(prog(t, wt('q2', /high/i) - .2, .4), () => text('2020', 968, 508, 26, C.ink, 900));
  pillAt('S₂ side = ?', 510, 880, t, wt('q3', /side/i), 34, C.bad, '#fff');
}
function strategy(t) {
  A(win(t, T('strat2'), T('strat3') + .3, .3, .4), () => { text('five shapes, lots of unknown lengths…', 960, 320, 50, C.bad, 900); });
  A(win(t, wt('strat3', /Name/i) - .3, T('strat4') + .2, .3, .3), () => S(960, 330, pop(t, wt('strat3', /Name/i) - .3), () => pill('Name a few lengths, chase the rest', 0, 0, 50, C.gold, C.ink)));
  const G = lay(3322, 2020, 651, 700, .1, 200, 460), k0 = prog(t, T('strat4') + .2, .4);
  drawLay(G, k0, null);
  labAt(G, 'S2', 's', t, wt('strat4', /side/i), 30); labAt(G, 'R1', 'p', t, wt('strat4', /bottom/i), 30); labAt(G, 'R2', 'q', t, wt('strat4', /top/i), 30);
  textAt('left square = s + q', 1150, 300, t, wt('strat5', /written/i), 40, C.ink, 900);
  textAt('right square = p + s', 1150, 370, t, wt('strat5', /written/i) + .4, 40, C.ink, 900);
  pillAt('compare width and height', 1150, 445, t, wt('strat5', /compare/i), 32, C.good, '#fff');
}
function solution(t) {
  const G = lay(3322, 2020, 651, 700, .22, 145, 700), k0 = prog(t, T('s1'), .4);
  drawLay(G, k0, null);
  labAt(G, 'S2', 's', t, T('s1') + .3, 34, C.ink); labAt(G, 'R1', 'p', t, T('s1') + .3, 34, C.ink); labAt(G, 'R2', 'q', t, T('s1') + .3, 34, C.ink);
  labAt(G, 'S1', 's + q', t, wt('s1', /plus/i), 36); labAt(G, 'S3', 'p + s', t, wt('s2', /plus/i), 36);
  A(prog(t, wt('s3', /twenty/i) - .2, .4), () => text('2020', 916, 480, 24, C.ink, 900));
  textAt('width = 2s + 2020 = 3322', 510, 770, t, wt('s6', /thirty/i), 36, C.accent, 900);
  pillAt('s = 651', 510, 850, t, wt('s7', /Answer/i), 44, C.good, '#fff');
}
function sCheck(t) {
  const G = lay(3322, 2020, 651, 700, .22, 145, 700);
  drawLay(G, prog(t, T('chk1'), .4), null);
  labAt(G, 'R1', 'p = 700', t, wt('chk1', /seven/i), 28, C.ink); labAt(G, 'R2', 'q = 669', t, wt('chk1', /nine/i), 28, C.ink);
  labAt(G, 'S1', '1320', t, wt('chk2', /twenty/i), 34); labAt(G, 'S3', '1351', t, wt('chk2', /fifty/i), 34); labAt(G, 'S2', '651', t, wt('chk2', /middle/i), 30);
  pillAt('1320 + 651 + 1351 = 3322  ✓', 510, 800, t, wt('chk3', /checks/i), 38, C.good, '#fff');
}
function yourTurn(t) {
  const G = lay(1000, 700, 150, 300, .6, 210, 650);
  drawLay(G, prog(t, wt('try', /layout/i) - .2, .4), NAME);
  A(prog(t, wt('try', /thousand/i) - .2, .4), () => text('1000', 510, 690, 30, C.ink, 900));
  A(prog(t, wt('try', /seven/i) - .2, .4), () => text('700', 850, 440, 28, C.ink, 900));
  textAt('2s + 700 = 1000', 510, 760, t, wt('ans1', /thousand/i), 38, C.accent, 900);
  pillAt('s = 150', 510, 850, t, wt('ans2', /fifty/i), 44, C.good, '#fff');
}
const DRAW = { hook: challenge, strat1: strategy, s1: solution, chk1: sCheck, try: yourTurn };
""")

# ---------------------------------------------------------------- 30  2010 #24
check(((10 ** 2) ** 4 == 10 ** 8, (5 ** 3) ** 4 == 5 ** 12, (2 ** 6) ** 4 == 2 ** 24, sorted([10 ** 8, 5 ** 12, 2 ** 24]) == [2 ** 24, 10 ** 8, 5 ** 12], sorted([3 ** 20, 2 ** 30, 5 ** 10]) == [5 ** 10, 2 ** 30, 3 ** 20]), (True,) * 5)   # (A)
video(id="amc-30", slug="which-power-is-biggest", year=2010, num=24, answer="A",
  title="Put 10^8, 5^12 and 2^24 in Order", idea="Make the exponents match",
  big="8, 12 and 24 are all multiples of 4, so write every number as a 4th power: 10⁸ = 100⁴, 5¹² = 125⁴, 2²⁴ = 64⁴. With the exponents matched, compare the bases: 2²⁴ < 10⁸ < 5¹².",
  tags=["exponents", "powers", "comparing numbers", "number sense", "algebra", "problem solving"],
  lines=[("hook", "Ten to the eighth, five to the twelfth, and two to the twenty fourth. Which is biggest, and which is smallest?"),
         ("q1", "This one is from the twenty ten A M C eight. We need to put three numbers in order."),
         ("q2", "The numbers are ten to the eighth, five to the twelfth, and two to the twenty fourth."),
         ("q3", "Which ordering is correct? The five choices are on screen."),
         ("strat1", "Now, before we calculate anything, let's think. What makes this problem hard?"),
         ("strat2", "Both the bases and the exponents are different. A bigger base doesn't help if the exponent is smaller."),
         ("strat3", "So let's change the question. Can we rewrite them all with the same exponent?"),
         ("strat4", "Eight, twelve, and twenty four are all multiples of four. So let's make every exponent four."),
         ("strat5", "Once the exponents match, we just compare the bases. The bigger base wins."),
         ("s1", "Okay, step one. Ten to the eighth is ten squared, to the fourth. That's one hundred to the fourth."),
         ("s2", "Next, step two. Five to the twelfth is five cubed, to the fourth. That's one twenty five to the fourth."),
         ("s3", "Then, step three. Two to the twenty fourth is two to the sixth, to the fourth. That's sixty four to the fourth."),
         ("s4", "Now compare sixty four, one hundred, and one twenty five. Two to the twenty fourth is smallest, then ten to the eighth."),
         ("s5", "Five to the twelfth is biggest. Answer A."),
         ("chk1", "Now, let's check with real values. Two to the twenty fourth is about sixteen point eight million."),
         ("chk2", "Ten to the eighth is one hundred million. Five to the twelfth is about two hundred forty four million."),
         ("chk3", "Same order: two to the twenty fourth, then ten to the eighth, then five to the twelfth. It checks out!"),
         ("m1", "A common mistake: looking only at the exponents. Twenty four is biggest, but two to the twenty fourth is the smallest."),
         ("m2", "Another trap: looking only at the bases. Ten is the biggest base, but ten to the eighth lands in the middle."),
         ("try", "Now, your turn. Put these in order: three to the twentieth, two to the thirtieth, and five to the tenth."),
         ("try2", "Now, which is smallest, and which is biggest?"),
         ("pause", "Pause the video now and try it yourself!"),
         ("ans1", "Okay, make every exponent ten. That's nine to the tenth, eight to the tenth, and five to the tenth."),
         ("ans2", "So, five to the tenth is smallest, then two to the thirtieth, and three to the twentieth is biggest."),
         ("recap", "Let's recap. To compare powers, make the exponents match. Then the bigger base wins."),
         ("recap2", "Now, you could also match the bases instead, when they share a factor. Pick whichever is easier."),
         ("cta", CTA_LINE)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[
              dict(at="hook", word="smallest", kind="note", text="10⁸, 5¹², 2²⁴: put them in order"),
              dict(at="q1", word="order", kind="bullet", text="Put three numbers in order"),
              dict(at="q2", word="fourth", kind="bullet", text="10⁸,   5¹²,   2²⁴"),
              dict(at="q3", word="choices", kind="note", text="(A) 2²⁴ < 10⁸ < 5¹²  (B) 2²⁴ < 5¹² < 10⁸  (C) 5¹² < 2²⁴ < 10⁸  (D) 10⁸ < 5¹² < 2²⁴  (E) 10⁸ < 2²⁴ < 5¹²")]),
          dict(from_="strat1", section="STRATEGY", head="Make the exponents match.", wide=True, items=[
              dict(at="strat2", kind="warn", text="✗ Bases and exponents both differ"),
              dict(at="strat4", word="four", n=2, kind="good", text="8, 12, 24 are multiples of 4: make every exponent 4"),
              dict(at="strat5", word="wins", kind="good", text="Same exponent: the bigger base wins")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Everything to the 4th power", items=[
              dict(at="s1", word="hundred", text="10⁸ = (10²)⁴ = 100⁴"),
              dict(at="s2", word="twenty", text="5¹² = (5³)⁴ = 125⁴"),
              dict(at="s3", word="sixty", text="2²⁴ = (2⁶)⁴ = 64⁴"),
              dict(at="s4", word="compare", text="64 < 100 < 125"),
              dict(at="s5", word="Answer", kind="answer", text="(A) 2²⁴ < 10⁸ < 5¹²")]),
          dict(from_="chk1", section="CHECK ANOTHER WAY", head="Real values", items=[
              dict(at="chk1", word="million", text="2²⁴ ≈ 16.8 million"),
              dict(at="chk2", word="forty", text="10⁸ = 100 million,  5¹² ≈ 244 million"),
              dict(at="chk3", word="checks", kind="good", text="Same order  ✓")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[
              dict(at="m1", word="exponents", kind="warn", text="✗ Biggest exponent ≠ biggest number: answer (D)"),
              dict(at="m2", word="bases", kind="warn", text="✗ Biggest base, 10, lands in the middle")]),
          dict(from_="try", section="YOUR TURN", pause=True, items=[
              dict(at="try", word="tenth", kind="bullet", text="Order 3²⁰,  2³⁰,  5¹⁰"),
              dict(at="try2", word="biggest", kind="bullet", text="Smallest to biggest?"),
              dict(at="ans1", word="nine", text="9¹⁰,  8¹⁰,  5¹⁰"),
              dict(at="ans2", word="biggest", kind="answer", text="5¹⁰ < 2³⁰ < 3²⁰")]),
          dict(from_="recap", section="RECAP", items=[
              dict(at="recap", word="match", kind="good", text="Comparing powers? Make the exponents match."),
              dict(at="recap", word="wins", kind="note", text="Then the bigger base wins."),
              dict(at="recap2", word="bases", kind="note", text="Or match the bases, if that's easier.")])],
  sfx=[("strat3", "same", "pop"), ("strat5", "bases", "whoosh")],
  js=r"""
function card(x, y, s, k, w = 230, col = C.ink, size = 56) { A(k, () => S(x, y, backOut(clamp(k)), () => { rr(-w / 2, -60, w, 120, 22); ctx.fillStyle = '#fff'; ctx.fill(); ctx.strokeStyle = C.soft; ctx.lineWidth = 5; ctx.stroke(); text(s, 0, 4, size, col, 900); })); }
function hbar(x, y, w, lab, val, k, col) { A(k, () => { rr(x, y - 22, w * easeOut(clamp(k)), 44, 10); ctx.fillStyle = col; ctx.fill(); text(lab, x - 60, y, 30, C.ink, 900); text(val, x + w * easeOut(clamp(k)) + 50, y, 28, C.ink, 900); }); }
function challenge(t) {
  card(230, 380, '10⁸', prog(t, wt('q2', /\bten\b/i) - .2, .4)); card(510, 380, '5¹²', prog(t, wt('q2', /five/i) - .2, .4)); card(790, 380, '2²⁴', prog(t, wt('q2', /\btwo\b/i) - .2, .4));
  pillAt('?  <  ?  <  ?', 510, 600, t, wt('q3', /ordering/i), 44, C.bad, '#fff');
}
function strategy(t) {
  A(win(t, T('strat2'), T('strat3') + .3, .3, .4), () => { text('bigger base?  bigger exponent?  both differ…', 960, 320, 48, C.bad, 900); });
  A(win(t, wt('strat3', /same/i) - .3, T('strat4') + .2, .3, .3), () => S(960, 330, pop(t, wt('strat3', /same/i) - .3), () => pill('Same exponent for all', 0, 0, 56, C.gold, C.ink)));
  const t4 = wt('strat4', /four/i, 1);
  [['10⁸ = (10²)⁴', 480], ['5¹² = (5³)⁴', 960], ['2²⁴ = (2⁶)⁴', 1440]].forEach(([s, x], i) => card(x, 320, s, prog(t, t4 + i * .3, .4), 360, C.ink, 48));
  pillAt('compare the bases: the bigger base wins', 960, 440, t, wt('strat5', /bases/i), 32, C.good, '#fff');
}
function solution(t) {
  textAt('10⁸ = (10²)⁴ = 100⁴', 510, 260, t, wt('s1', /hundred/i), 42, C.ink, 900);
  textAt('5¹² = (5³)⁴ = 125⁴', 510, 340, t, wt('s2', /twenty/i), 42, C.ink, 900);
  textAt('2²⁴ = (2⁶)⁴ = 64⁴', 510, 420, t, wt('s3', /sixty/i), 42, C.ink, 900);
  const k = prog(t, wt('s4', /compare/i) - .2, .8);
  hbar(230, 520, 64 * 4.2, '2²⁴', '64⁴', k, '#c9b8f0'); hbar(230, 590, 100 * 4.2, '10⁸', '100⁴', prog(k, .2, .8), C.accent); hbar(230, 660, 125 * 4.2, '5¹²', '125⁴', prog(k, .4, .6), C.gold);
  pillAt('2²⁴ < 10⁸ < 5¹²', 510, 790, t, wt('s5', /Answer/i), 46, C.good, '#fff');
}
function sCheck(t) {
  textAt('2²⁴ = 16,777,216 ≈ 16.8 million', 510, 300, t, wt('chk1', /million/i), 38, C.ink, 900);
  textAt('10⁸ = 100,000,000', 510, 390, t, wt('chk2', /hundred/i), 38, C.ink, 900);
  textAt('5¹² = 244,140,625 ≈ 244 million', 510, 480, t, wt('chk2', /forty/i), 38, C.ink, 900);
  pillAt('same order  ✓', 510, 620, t, wt('chk3', /checks/i), 44, C.good, '#fff');
}
function yourTurn(t) {
  card(230, 360, '3²⁰', prog(t, wt('try', /three/i) - .2, .4)); card(510, 360, '2³⁰', prog(t, wt('try', /\btwo\b/i) - .2, .4)); card(790, 360, '5¹⁰', prog(t, wt('try', /five/i) - .2, .4));
  textAt('9¹⁰,   8¹⁰,   5¹⁰', 510, 560, t, wt('ans1', /nine/i), 46, C.accent, 900);
  pillAt('5¹⁰ < 2³⁰ < 3²⁰', 510, 700, t, wt('ans2', /biggest/i), 46, C.good, '#fff');
}
const DRAW = { hook: challenge, strat1: strategy, s1: solution, chk1: sCheck, try: yourTurn };
""")

# ---------------------------------------------------------------- 31  2012 #24
import math as _m
check((round(((4 ** 2) - _m.pi * 4) / (_m.pi * 4), 9) == round((4 - _m.pi) / _m.pi, 9), round(16 - 4 * _m.pi, 1), round((16 - 4 * _m.pi) / (4 * _m.pi), 2), round(36 - 9 * _m.pi, 2)), (True, 3.4, 0.27, 7.73))   # (A)
video(id="amc-31", slug="star-from-four-arcs", year=2012, num=24, answer="A",
  title="A Star From Four Arcs of a Circle: Area Ratio", idea="Cut and rearrange: square minus circle",
  big="put the star in a square of side 4 (two radii). The corners of the square are four quarter circles of radius 2, one whole circle. So the star is 16 − 4π, and the ratio is (16 − 4π)/4π = (4 − π)/π.",
  tags=["geometry", "circles", "area", "pi", "cut and rearrange", "ratios"],
  lines=[("hook", "A circle is cut into four arcs, and the arcs are flipped to make a star. How does the star's area compare?"),
         ("q1", "This one is from the twenty twelve A M C eight. A circle of radius two is cut into four equal arcs."),
         ("q2", "The four arcs are joined to form the star shape shown."),
         ("q3", "What is the ratio of the star's area to the circle's area? Look at the five choices on screen."),
         ("strat1", "Now, before we calculate anything, let's think. What makes this problem hard?"),
         ("strat2", "The star has curved sides bending inward. There's no simple formula for a shape like that."),
         ("strat3", "So let's change the question. Can we cut and rearrange it into shapes we know?"),
         ("strat4", "Put the star inside a square. Each corner of the square holds a quarter circle that's not part of the star."),
         ("strat5", "So the star is the square, minus four quarter circles. And four quarter circles make one whole circle."),
         ("s1", "Okay, step one. Each quarter circle has radius two, so the square's side is two plus two, which is four."),
         ("s2", "The square's area is four times four, which is sixteen."),
         ("s3", "Next, step two. The four quarter circles make a full circle of radius two. Its area is four pi."),
         ("s4", "So the star's area is sixteen minus four pi."),
         ("s5", "Then, step three. Divide by the circle's area, four pi. That's sixteen minus four pi, over four pi."),
         ("s6", "Divide top and bottom by four. The ratio is four minus pi, over pi. Answer A."),
         ("chk1", "Now, let's check with decimals. Four pi is about twelve point six, so the star's area is about three point four."),
         ("chk2", "Three point four divided by twelve point six is about zero point two seven."),
         ("chk3", "And four minus pi, over pi, is about zero point eight six over three point one four, again zero point two seven."),
         ("m1", "A common mistake: thinking the star has the same area as the circle, since it uses the same arcs. Its area is much smaller."),
         ("m2", "Now, another trap: using a square of side two instead of four. The square's side is two radii."),
         ("try", "Now, your turn. Make the same kind of star from a circle of radius three."),
         ("try2", "Now, what is the area of the star?"),
         ("pause", "Pause the video now and try it yourself!"),
         ("ans1", "Okay, the square's side is six, so its area is thirty six. The circle's area is nine pi."),
         ("ans2", "So, the star's area is thirty six minus nine pi. And the ratio is still four minus pi, over pi."),
         ("recap", "Let's recap. For a curvy shape, cut and rearrange. A square minus a circle is easy to find."),
         ("cta", CTA_LINE)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[
              dict(at="hook", word="compare", kind="note", text="Four arcs of a circle flipped into a star: area?"),
              dict(at="q1", word="radius", kind="bullet", text="Circle of radius 2, cut into 4 equal arcs"),
              dict(at="q2", word="star", kind="bullet", text="The arcs are joined into a star"),
              dict(at="q3", word="choices", kind="note", text="(A) (4 − π)/π  (B) 1/π  (C) √2/π  (D) (π − 1)/π  (E) 3/π")]),
          dict(from_="strat1", section="STRATEGY", head="Cut and rearrange: square minus circle.", wide=True, items=[
              dict(at="strat2", kind="warn", text="✗ Curved sides: no simple formula"),
              dict(at="strat4", word="quarter", kind="good", text="Star in a square; quarter circles fill the corners"),
              dict(at="strat5", word="whole", kind="good", text="Star = square − one whole circle")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Square minus circle", items=[
              dict(at="s1", word="four", text="Square side = 2 + 2 = 4"),
              dict(at="s2", word="sixteen", text="Square: 4 × 4 = 16"),
              dict(at="s3", word="pi", text="Circle: π × 2² = 4π"),
              dict(at="s4", word="minus", text="Star: 16 − 4π"),
              dict(at="s5", word="Divide", text="Ratio: (16 − 4π) ÷ 4π"),
              dict(at="s6", word="Answer", kind="answer", text="(A) (4 − π)/π")]),
          dict(from_="chk1", section="CHECK ANOTHER WAY", head="Use decimals", items=[
              dict(at="chk1", word="three", text="4π ≈ 12.6, star ≈ 3.4"),
              dict(at="chk2", word="seven", text="3.4 ÷ 12.6 ≈ 0.27"),
              dict(at="chk3", word="again", kind="good", text="(4 − π)/π ≈ 0.27  ✓")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[
              dict(at="m1", word="smaller", kind="warn", text="✗ Same arcs ≠ same area"),
              dict(at="m2", word="four", kind="warn", text="✗ Square side 2: it's two radii, 4")]),
          dict(from_="try", section="YOUR TURN", pause=True, items=[
              dict(at="try", word="three", kind="bullet", text="Same star from a circle of radius 3"),
              dict(at="try2", word="area", kind="bullet", text="Area of the star?"),
              dict(at="ans1", word="nine", text="Square 6 × 6 = 36, circle 9π"),
              dict(at="ans2", word="still", kind="answer", text="36 − 9π; ratio still (4 − π)/π")]),
          dict(from_="recap", section="RECAP", items=[
              dict(at="recap", word="rearrange", kind="good", text="Curvy shape? Cut and rearrange."),
              dict(at="recap", word="circle", kind="note", text="A square minus a circle is easy.")])],
  sfx=[("strat3", "rearrange", "pop"), ("strat5", "whole", "whoosh")],
  js=r"""
const ACOL = ['#e0524a', '#f2b705', '#2f9e5b', '#3b7ddd'];
/* star in a square of half-side h, centred at (cx, cy): arcs centred on the square's corners */
const SA = [[1, 1, Math.PI, 1.5 * Math.PI], [1, -1, .5 * Math.PI, Math.PI], [-1, -1, 0, .5 * Math.PI], [-1, 1, 1.5 * Math.PI, 2 * Math.PI]];
function starPath(cx, cy, h) { ctx.beginPath(); ctx.moveTo(cx, cy + h); SA.forEach(([sx, sy, a0, a1]) => ctx.arc(cx + sx * h, cy + sy * h, h, a0, a1)); ctx.closePath(); }
function starFill(cx, cy, h, k, col = 'rgba(106,63,208,.25)') { A(k, () => { starPath(cx, cy, h); ctx.fillStyle = col; ctx.fill(); }); }
function starArcs(cx, cy, h, k, w = 6) { A(k, () => SA.forEach(([sx, sy, a0, a1], i) => { ctx.beginPath(); ctx.arc(cx + sx * h, cy + sy * h, h, a0, a1); ctx.strokeStyle = ACOL[i]; ctx.lineWidth = w; ctx.stroke(); })); }
function circleArcs(cx, cy, r, k, w = 6) { A(k, () => [0, 1, 2, 3].forEach(i => { ctx.beginPath(); ctx.arc(cx, cy, r, i * Math.PI / 2 + Math.PI / 4, (i + 1) * Math.PI / 2 + Math.PI / 4); ctx.strokeStyle = ACOL[i]; ctx.lineWidth = w; ctx.stroke(); })); }
function corners(cx, cy, h, k, col = 'rgba(242,183,5,.55)') { A(k, () => SA.forEach(([sx, sy, a0, a1]) => { const x = cx + sx * h, y = cy + sy * h; ctx.beginPath(); ctx.moveTo(x, y); ctx.arc(x, y, h, a0, a1); ctx.closePath(); ctx.fillStyle = col; ctx.fill(); })); }
function square(cx, cy, h, k, col = C.ink) { A(k, () => { ctx.save(); ctx.setLineDash([10, 6]); poly([[cx - h, cy - h], [cx + h, cy - h], [cx + h, cy + h], [cx - h, cy + h]], null, col, 3); ctx.restore(); }); }
function challenge(t) {
  circleArcs(290, 440, 150, prog(t, T('hook'), .5));
  A(prog(t, wt('q1', /two/i) - .2, .4), () => { line([[290, 440], [440, 440]], 3, C.ink); dot(290, 440, 6, C.ink); text('2', 365, 418, 30, C.ink, 900); });
  const k = prog(t, wt('hook', /flipped/i) - .2, .6);
  A(k, () => { line([[470, 440], [540, 440]], 4, C.muted); arrowHead(540, 440, 0, 14, C.muted); });
  starFill(730, 440, 150, prog(t, wt('q2', /star/i) - .2, .5)); starArcs(730, 440, 150, k);
  pillAt('star area ÷ circle area = ?', 510, 720, t, wt('q3', /ratio/i), 36, C.bad, '#fff');
}
function strategy(t) {
  A(win(t, T('strat2'), T('strat3') + .3, .3, .4), () => { text('curved sides bending inward: no simple formula…', 960, 320, 48, C.bad, 900); });
  A(win(t, wt('strat3', /rearrange/i) - .3, T('strat4') + .2, .3, .3), () => S(960, 330, pop(t, wt('strat3', /rearrange/i) - .3), () => pill('Cut and rearrange', 0, 0, 56, C.gold, C.ink)));
  const h = 95, k0 = prog(t, T('strat4') + .2, .4);
  starFill(620, 360, h, k0); starArcs(620, 360, h, k0, 4); square(620, 360, h, prog(t, wt('strat4', /square/i) - .2, .4));
  corners(620, 360, h, prog(t, wt('strat4', /quarter/i) - .2, .5));
  A(prog(t, wt('strat5', /whole/i) - .2, .5), () => { circle(1120, 360, 95, 'rgba(242,183,5,.55)', C.ink, 3); });
  textAt('star = square − circle', 1560, 360, t, wt('strat5', /minus/i), 44, C.accent, 900);
}
function solution(t) {
  const h = 150, cx = 510, cy = 420, k0 = prog(t, T('s1'), .4);
  starFill(cx, cy, h, k0); starArcs(cx, cy, h, k0, 4); square(cx, cy, h, k0); corners(cx, cy, h, prog(t, T('s1') + .3, .4));
  A(prog(t, wt('s1', /two/i, 1) - .2, .4), () => { text('2', cx - h / 2, cy + h + 28, 28, C.ink, 900); text('2', cx + h / 2, cy + h + 28, 28, C.ink, 900); });
  textAt('square: 4 × 4 = 16', 510, 670, t, wt('s2', /sixteen/i), 38, C.ink, 900);
  textAt('circle: π × 2² = 4π', 510, 725, t, wt('s3', /pi/i), 38, C.ink, 900);
  textAt('star: 16 − 4π', 510, 780, t, wt('s4', /minus/i), 38, C.accent, 900);
  pillAt('(16 − 4π)/4π = (4 − π)/π', 510, 855, t, wt('s6', /Answer/i), 38, C.good, '#fff');
}
function sCheck(t) {
  textAt('4π ≈ 12.6', 510, 280, t, wt('chk1', /twelve/i), 40, C.ink, 900);
  textAt('star ≈ 16 − 12.6 = 3.4', 510, 360, t, wt('chk1', /three/i), 40, C.ink, 900);
  textAt('3.4 ÷ 12.6 ≈ 0.27', 510, 460, t, wt('chk2', /seven/i), 42, C.accent, 900);
  textAt('(4 − π)/π ≈ 0.86 ÷ 3.14 ≈ 0.27', 510, 560, t, wt('chk3', /eight/i), 38, C.ink, 900);
  pillAt('same  ✓', 510, 700, t, wt('chk3', /again/i), 44, C.good, '#fff');
}
function yourTurn(t) {
  const h = 120, cx = 510, cy = 400, k0 = prog(t, wt('try', /star/i) - .2, .5);
  starFill(cx, cy, h, k0); starArcs(cx, cy, h, k0, 4);
  textAt('r = 3', 510, 580, t, wt('try', /three/i), 32, C.ink, 900);
  A(prog(t, wt('ans1', /side/i) - .2, .4), () => { square(cx, cy, h, 1); corners(cx, cy, h, 1); });
  textAt('square 6 × 6 = 36,   circle 9π', 510, 650, t, wt('ans1', /nine/i), 34, C.accent, 900);
  pillAt('star = 36 − 9π', 510, 750, t, wt('ans2', /thirty/i), 42, C.good, '#fff');
  textAt('ratio still (4 − π)/π', 510, 840, t, wt('ans2', /still/i), 32, C.muted, 800);
}
const DRAW = { hook: challenge, strat1: strategy, s1: solution, chk1: sCheck, try: yourTurn };
""")

# ---------------------------------------------------------------- 32  2010 #20
check(([max(0, n * 2 // 5 + n * 3 // 4 - n) for n in (20, 40, 60)], 3 + 5, 3 + 12, 3 + 5 + 12, 8 + 9 - 12), ([3, 6, 9], 8, 15, 20, 5))   # (A)
video(id="amc-32", slug="gloves-and-hats", year=2010, num=20, answer="A",
  title="Gloves and Hats: the Fewest Wearing Both", idea="Smallest room, then push the groups apart",
  big="2/5 and 3/4 of the room must be whole numbers, so the room is a multiple of 20. In a room of 20, 8 wear gloves and 15 wear hats. 8 + 15 = 23 is 3 more than 20, so at least 3 people wear both, and a bigger room only raises that.",
  tags=["fractions", "overlap", "sets", "Venn diagrams", "logic", "problem solving"],
  lines=[("hook", "Two fifths of a room wear gloves, and three fourths wear hats. What's the fewest people who must wear both?"),
         ("q1", "This one is from the twenty ten A M C eight. In a room, two fifths of the people are wearing gloves."),
         ("q2", "Three fourths of the people are wearing hats. Some people may wear both, or neither."),
         ("q3", "What is the smallest number of people wearing both a hat and a glove? The choices are three, five, eight, fifteen, or twenty."),
         ("strat1", "Now, before we calculate anything, let's think. What makes this problem hard?"),
         ("strat2", "We don't even know how many people are in the room. And the overlap changes depending on who wears what."),
         ("strat3", "So let's change the question. First, how small can the room be? Then, how far apart can the two groups slide?"),
         ("strat4", "Two fifths and three fourths of the room must both be whole numbers. So the room size is a multiple of twenty."),
         ("strat5", "To keep the overlap small, push the glove wearers to one end of the line and the hat wearers to the other."),
         ("s1", "Okay, step one. Try the smallest room, twenty people. Two fifths of twenty is eight people with gloves."),
         ("s2", "Three fourths of twenty is fifteen people with hats."),
         ("s3", "Next, step two. Eight plus fifteen is twenty three. But there are only twenty people."),
         ("s4", "So at least three people must be counted twice. They wear both a hat and a glove."),
         ("s5", "Then, step three. A bigger room only makes the overlap bigger, so the minimum is three. Answer A."),
         ("chk1", "Now, let's check that three really works. Give three people both a hat and gloves."),
         ("chk2", "Five more wear only gloves, and twelve more wear only hats. That's three plus five plus twelve, twenty people."),
         ("chk3", "Gloves: three plus five is eight. Hats: three plus twelve is fifteen. It checks out!"),
         ("m1", "A common mistake: multiplying two fifths by three fourths. That assumes the groups are mixed evenly, and it's not the minimum."),
         ("m2", "Another trap: picking eight, where every glove wearer also wears a hat. That's the most overlap, not the least."),
         ("try", "Now, your turn. In a class, two thirds of the students wear glasses, and three fourths wear sneakers."),
         ("try2", "Now, what is the fewest students who must wear both?"),
         ("pause", "Pause the video now and try it yourself!"),
         ("ans1", "Okay, the smallest class is twelve. Eight wear glasses and nine wear sneakers."),
         ("ans2", "So, eight plus nine is seventeen, which is five more than twelve. At least five wear both."),
         ("recap", "Let's recap. To find the smallest overlap, push the groups apart. Whatever doesn't fit must overlap."),
         ("cta", CTA_LINE)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[
              dict(at="hook", word="both", kind="note", text="2/5 wear gloves, 3/4 wear hats: fewest wearing both?"),
              dict(at="q1", word="gloves", kind="bullet", text="2/5 of the room wear gloves"),
              dict(at="q2", word="hats", kind="bullet", text="3/4 wear hats"),
              dict(at="q3", word="choices", kind="note", text="(A) 3  (B) 5  (C) 8  (D) 15  (E) 20")]),
          dict(from_="strat1", section="STRATEGY", head="Smallest room, then push the groups apart.", wide=True, items=[
              dict(at="strat2", kind="warn", text="✗ Unknown room size, unknown mix"),
              dict(at="strat4", word="twenty", kind="good", text="Room size: a multiple of 20"),
              dict(at="strat5", word="other", kind="good", text="Gloves at one end, hats at the other")]),
          dict(from_="s1", section="WORKED SOLUTION", head="8 + 15 vs. 20", items=[
              dict(at="s1", word="eight", text="20 people: 2/5 → 8 gloves"),
              dict(at="s2", word="fifteen", text="3/4 → 15 hats"),
              dict(at="s3", word="twenty", n=1, text="8 + 15 = 23, but only 20 people"),
              dict(at="s4", word="three", text="At least 3 are counted twice"),
              dict(at="s5", word="Answer", kind="answer", text="(A) 3")]),
          dict(from_="chk1", section="CHECK ANOTHER WAY", head="Build the room", items=[
              dict(at="chk2", word="twelve", text="3 both, 5 gloves only, 12 hats only"),
              dict(at="chk3", word="checks", kind="good", text="Gloves 8, hats 15, total 20  ✓")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[
              dict(at="m1", word="multiplying", kind="warn", text="✗ 2/5 × 3/4 assumes an even mix"),
              dict(at="m2", word="eight", kind="warn", text="✗ 8 is the most overlap: answer (C)")]),
          dict(from_="try", section="YOUR TURN", pause=True, items=[
              dict(at="try", word="sneakers", kind="bullet", text="2/3 wear glasses, 3/4 wear sneakers"),
              dict(at="try2", word="both", kind="bullet", text="Fewest wearing both?"),
              dict(at="ans1", word="nine", text="Class of 12: 8 glasses, 9 sneakers"),
              dict(at="ans2", word="five", kind="answer", text="8 + 9 − 12 = 5")]),
          dict(from_="recap", section="RECAP", items=[
              dict(at="recap", word="apart", kind="good", text="Smallest overlap? Push the groups apart."),
              dict(at="recap", word="overlap", n=1, kind="note", text="Whatever doesn't fit must overlap.")])],
  sfx=[("strat3", "slide", "pop"), ("strat5", "push", "whoosh")],
  js=r"""
/* a row of n people; gk(i), hk(i) give glove / hat visibility 0..1 */
function crowd(x0, y, n, gap, k, gk, hk, r = 13, hl = () => 0) {
  for (let i = 0; i < n; i++) A(k, () => { const x = x0 + i * gap, h = hl(i);
    if (h > 0) A(h, () => { rr(x - r * 1.3, y - r * 3.4, r * 2.6, r * 5, 10); ctx.fillStyle = 'rgba(224,82,74,.18)'; ctx.fill(); });
    circle(x, y - r * 1.4, r * .7, '#f2d2b6', C.ink, 2); rr(x - r * .8, y - r * .5, r * 1.6, r * 2, 6); ctx.fillStyle = '#b9b2c9'; ctx.fill();
    const g = gk(i); if (g > 0) A(g, () => { circle(x - r * 1.05, y + r * .6, r * .45, C.gold, C.ink, 1.5); circle(x + r * 1.05, y + r * .6, r * .45, C.gold, C.ink, 1.5); });
    const hh = hk(i); if (hh > 0) A(hh, () => poly([[x - r * .9, y - r * 1.85], [x + r * .9, y - r * 1.85], [x, y - r * 3.1]], C.accent, null, 0)); });
}
function gbar(x0, x1, y, col, lab, k) { if (k <= 0) return; A(k, () => { rr(x0, y - 18, (x1 - x0) * easeOut(clamp(k)), 36, 8); ctx.fillStyle = col; ctx.fill(); text(lab, (x0 + x1) / 2, y + 2, 24, '#fff', 900); }); }
const in_ = (i, a, b) => (i >= a && i <= b ? 1 : 0);
function challenge(t) {
  const k = prog(t, T('hook'), .5);
  crowd(120, 400, 20, 41, k, i => prog(t, wt('q1', /gloves/i) + i * .03, .3) * in_(i, 0, 7), i => prog(t, wt('q2', /hats/i) + i * .03, .3) * in_(i, 0, 14));
  textAt('20 people?  40?  60?', 510, 520, t, wt('q2', /neither/i), 30, C.muted, 800);
  pillAt('fewest wearing both = ?', 510, 640, t, wt('q3', /smallest/i), 36, C.bad, '#fff');
}
function strategy(t) {
  A(win(t, T('strat2'), T('strat3') + .3, .3, .4), () => { text('how many people?  who wears what?', 960, 320, 52, C.bad, 900); });
  A(win(t, wt('strat3', /small/i) - .3, T('strat4') + .2, .3, .3), () => S(960, 330, pop(t, wt('strat3', /small/i) - .3), () => pill('Smallest room, then slide the groups apart', 0, 0, 46, C.gold, C.ink)));
  textAt('2/5 and 3/4 of the room → room = 20, 40, 60, …', 960, 300, t, wt('strat4', /twenty/i), 40, C.ink, 900);
  A(prog(t, T('strat5'), .3), () => { rr(560, 382, 800, 6, 3); ctx.fillStyle = C.soft; ctx.fill(); });
  gbar(560, 880, 410, C.gold, 'gloves', prog(t, wt('strat5', /glove/i), .5)); gbar(760, 1360, 455, C.accent, 'hats', prog(t, wt('strat5', /other/i) - .2, .5));
  A(prog(t, wt('strat5', /other/i) + .3, .4), () => { ctx.save(); ctx.setLineDash([6, 5]); poly([[760, 388], [880, 388], [880, 476], [760, 476]], 'rgba(224,82,74,.15)', C.bad, 3); ctx.restore(); text('overlap', 820, 500, 22, C.bad, 900); });
}
function solution(t) {
  const k = prog(t, wt('s1', /twenty/i) - .2, .4);
  crowd(120, 330, 20, 41, k, i => prog(t, wt('s1', /eight/i) + i * .03, .3) * in_(i, 0, 7), i => prog(t, wt('s2', /fifteen/i) + i * .03, .3) * in_(i, 5, 19), 13, i => prog(t, wt('s4', /three/i), .4) * in_(i, 5, 7));
  gbar(100, 428, 440, C.gold, '8 gloves', prog(t, wt('s1', /eight/i), .5)); gbar(305, 920, 490, C.accent, '15 hats', prog(t, wt('s2', /fifteen/i), .5));
  textAt('8 + 15 = 23,  only 20 people', 510, 580, t, wt('s3', /twenty/i, 1), 36, C.ink, 900);
  textAt('23 − 20 = 3 counted twice', 510, 650, t, wt('s4', /three/i), 36, C.bad, 900);
  pillAt('minimum: 3', 510, 780, t, wt('s5', /Answer/i), 46, C.good, '#fff');
}
function sCheck(t) {
  const k = prog(t, T('chk1'), .4);
  crowd(120, 360, 20, 41, k, i => (in_(i, 5, 7) * prog(t, wt('chk1', /three/i), .4)) + (in_(i, 0, 4) * prog(t, wt('chk2', /Five/i), .4)), i => (in_(i, 5, 7) * prog(t, wt('chk1', /three/i), .4)) + (in_(i, 8, 19) * prog(t, wt('chk2', /twelve/i), .4)), 13, i => prog(t, wt('chk1', /three/i), .4) * in_(i, 5, 7));
  [['5 gloves only', 202, wt('chk2', /Five/i)], ['3 both', 345, wt('chk1', /three/i)], ['12 hats only', 653, wt('chk2', /twelve/i)]].forEach(([s, x, t0]) => textAt(s, x, 450, t, t0, 26, C.ink, 900));
  textAt('gloves 3 + 5 = 8     hats 3 + 12 = 15', 510, 560, t, wt('chk3', /fifteen/i), 34, C.accent, 900);
  pillAt('20 people  ✓', 510, 690, t, wt('chk3', /checks/i), 42, C.good, '#fff');
}
function yourTurn(t) {
  const k = prog(t, wt('try', /class/i) - .2, .4);
  crowd(180, 360, 12, 60, k, () => 0, () => 0, 16, i => prog(t, wt('ans2', /five/i), .4) * in_(i, 4, 7));
  gbar(150, 630, 470, C.gold, '8 glasses', prog(t, wt('ans1', /Eight/i), .5)); gbar(390, 930, 520, C.accent, '9 sneakers', prog(t, wt('ans1', /nine/i), .5));
  textAt('8 + 9 = 17,  17 − 12 = 5', 510, 620, t, wt('ans2', /seventeen/i), 36, C.ink, 900);
  pillAt('at least 5', 510, 740, t, wt('ans2', /least/i), 44, C.good, '#fff');
}
const DRAW = { hook: challenge, strat1: strategy, s1: solution, chk1: sCheck, try: yourTurn };
""")

# ---------------------------------------------------------------- 33  2016 #16
check((Fr(4) * Fr(5, 4), Fr(1) / (Fr(5, 4) - 1), 2000 // 400, Fr(1) / (Fr(3, 2) - 1) * Fr(3, 2)), (5, 4, 5, 3))   # (D)
video(id="amc-33", slug="annie-laps-bonnie", year=2016, num=16, answer="D",
  title="When Does the Faster Runner Lap the Slower One?", idea="Track the lead",
  big="passing means being exactly one lap ahead. Annie runs 5 laps for every 4 of Bonnie's, so she gains ¼ lap per Bonnie lap. A full lap's lead takes 4 Bonnie laps, and by then Annie has run 5.",
  tags=["rates", "ratios", "percents", "relative speed", "word problems", "problem solving"],
  lines=[("hook", "Annie runs a little faster than Bonnie around the same track. How many laps until Annie passes her?"),
         ("q1", "This one is from the twenty sixteen A M C eight. Annie and Bonnie run laps around a four hundred meter track."),
         ("q2", "They start at the same time and place. Annie runs twenty five percent faster than Bonnie."),
         ("q3", "How many laps will Annie have run when she first passes Bonnie? Look at the five choices on screen."),
         ("strat1", "Now, before we calculate anything, let's think. What makes this problem hard?"),
         ("strat2", "Tracking both runners meter by meter, all the way around the oval, would be confusing."),
         ("strat3", "So let's change the question. When does Annie pass Bonnie? When she's exactly one full lap ahead."),
         ("strat4", "Twenty five percent faster means that for every four laps Bonnie runs, Annie runs five."),
         ("strat5", "So we just ask: when is Annie's lead a whole lap? Watch how the lead grows."),
         ("s1", "Okay, step one. Each time Bonnie runs one lap, Annie runs one and a quarter laps."),
         ("s2", "So Annie gains a quarter of a lap for every lap Bonnie runs."),
         ("s3", "Next, step two. To gain one full lap, Annie needs four of those quarters. So Bonnie runs four laps."),
         ("s4", "Then, step three. In that time, Annie runs four laps plus one more, which is five laps. Answer D."),
         ("chk1", "Now, let's check with meters. Say Bonnie runs four hundred meters a minute, so Annie runs five hundred."),
         ("chk2", "Annie gains one hundred meters each minute. A full lap is four hundred meters, so that takes four minutes."),
         ("chk3", "In four minutes, Annie runs two thousand meters, which is five laps. Same answer!"),
         ("m1", "A common mistake: answering four. That's how many laps Bonnie has run, not Annie."),
         ("m2", "Another trap: answering one and a quarter. After one of Bonnie's laps, Annie is only a quarter lap ahead."),
         ("try", "Now, your turn. Two runners start together, and one runs fifty percent faster than the other."),
         ("try2", "Now, how many laps has the faster runner run when she first passes the slower one?"),
         ("pause", "Pause the video now and try it yourself!"),
         ("ans1", "Okay, the faster runner gains half a lap for every lap the slower one runs. Two laps give a full lap's lead."),
         ("ans2", "So, the slower runner runs two laps, and the faster runner runs three."),
         ("recap", "Let's recap. To find when one runner laps another, track the lead. Passing means one full lap ahead."),
         ("recap2", "Now, notice the size of the track didn't matter at all. Only the ratio of the speeds did."),
         ("cta", CTA_LINE)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[
              dict(at="hook", word="passes", kind="note", text="25% faster: when does Annie pass Bonnie?"),
              dict(at="q1", word="track", kind="bullet", text="400-meter track, same start"),
              dict(at="q2", word="faster", kind="bullet", text="Annie runs 25% faster"),
              dict(at="q3", word="choices", kind="note", text="(A) 1¼  (B) 3⅓  (C) 4  (D) 5  (E) 25")]),
          dict(from_="strat1", section="STRATEGY", head="Track the lead: passing = one lap ahead.", wide=True, items=[
              dict(at="strat2", kind="warn", text="✗ Tracking both runners meter by meter"),
              dict(at="strat4", word="five", kind="good", text="Bonnie 4 laps ↔ Annie 5 laps"),
              dict(at="strat5", word="lead", kind="good", text="Pass when the lead is one whole lap")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Watch the lead grow", items=[
              dict(at="s1", word="quarter", text="Bonnie 1 lap → Annie 1¼ laps"),
              dict(at="s2", word="gains", text="Lead grows ¼ lap per Bonnie lap"),
              dict(at="s3", word="four", n=1, text="4 quarters → Bonnie runs 4 laps"),
              dict(at="s4", word="Answer", kind="answer", text="(D) Annie runs 5 laps")]),
          dict(from_="chk1", section="CHECK ANOTHER WAY", head="Use meters", items=[
              dict(at="chk1", word="hundred", n=1, text="Bonnie 400 m/min, Annie 500 m/min"),
              dict(at="chk2", word="minutes", text="Gain 100 m/min → 400 m in 4 minutes"),
              dict(at="chk3", word="Same", kind="good", text="4 × 500 = 2000 m = 5 laps  ✓")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[
              dict(at="m1", word="Bonnie", kind="warn", text="✗ 4 is Bonnie's laps: answer (C)"),
              dict(at="m2", word="quarter", kind="warn", text="✗ 1¼: only a quarter lap ahead")]),
          dict(from_="try", section="YOUR TURN", pause=True, items=[
              dict(at="try", word="fifty", kind="bullet", text="One runner is 50% faster"),
              dict(at="try2", word="passes", kind="bullet", text="Faster runner's laps at the first pass?"),
              dict(at="ans1", word="half", text="Gains ½ lap per slow lap → 2 slow laps"),
              dict(at="ans2", word="three", kind="answer", text="3 laps")]),
          dict(from_="recap", section="RECAP", items=[
              dict(at="recap", word="lead", kind="good", text="Lapping problem? Track the lead."),
              dict(at="recap", word="ahead", kind="note", text="Passing means one full lap ahead."),
              dict(at="recap2", word="ratio", kind="note", text="Only the ratio of the speeds matters.")])],
  sfx=[("strat3", "ahead", "pop"), ("strat4", "five", "whoosh")],
  js=r"""
function trackRing(cx, cy, r) { circle(cx, cy, r + 26, '#e4dcf0', null, 0); circle(cx, cy, r - 26, '#fff', null, 0); ctx.save(); ctx.setLineDash([12, 10]); circle(cx, cy, r, null, '#fff', 3); ctx.restore(); line([[cx, cy - r - 26], [cx, cy - r + 26]], 4, C.ink); }
function runner(cx, cy, r, laps, col, lab) { const a = -Math.PI / 2 + 2 * Math.PI * laps, x = cx + r * Math.cos(a), y = cy + r * Math.sin(a); circle(x, y, 16, col, '#fff', 3); text(lab, x, y + 1, 16, '#fff', 900); }
function lapBoxes(x0, y, n, w, col, lab, k) { for (let i = 0; i < n; i++) A(prog(k, i / n, 1 / n), () => { rr(x0 + i * w + 3, y - 24, w - 6, 48, 10); ctx.fillStyle = col; ctx.fill(); text('lap ' + (i + 1), x0 + i * w + w / 2, y + 1, 20, '#fff', 900); }); A(k, () => text(lab, x0 - 70, y, 28, C.ink, 900)); }
function challenge(t) {
  const cx = 510, cy = 440, r = 190, t0 = T('hook') + .5, b = 2 * easeInOut(clamp((t - t0) / (T('strat1') - t0 - .3)));
  A(prog(t, T('hook'), .4), () => { trackRing(cx, cy, r); runner(cx, cy, r, b, C.gold, 'B'); runner(cx, cy, r, b * 1.25, C.accent, 'A'); });
  A(prog(t, T('hook'), .4), () => { text('Annie: ' + (b * 1.25).toFixed(2) + ' laps', cx, cy - 20, 30, C.accent, 900); text('Bonnie: ' + b.toFixed(2) + ' laps', cx, cy + 24, 30, C.gold, 900); });
  pillAt('Annie’s laps when she passes?', 510, 760, t, wt('q3', /passes/i), 34, C.bad, '#fff');
}
function strategy(t) {
  A(win(t, T('strat2'), T('strat3') + .3, .3, .4), () => { text('meter by meter around the oval…', 960, 320, 52, C.bad, 900); });
  A(win(t, wt('strat3', /ahead/i) - .5, T('strat4') + .2, .3, .3), () => S(960, 330, pop(t, wt('strat3', /ahead/i) - .5), () => pill('Pass = one full lap ahead', 0, 0, 54, C.gold, C.ink)));
  lapBoxes(560, 300, 4, 180, C.gold, 'Bonnie', prog(t, wt('strat4', /four/i) - .2, .8));
  lapBoxes(560, 370, 5, 180, C.accent, 'Annie', prog(t, wt('strat4', /five/i) - .2, .9));
  A(prog(t, wt('strat5', /lead/i) - .2, .4), () => { line([[1280, 420], [1280, 440], [1460, 440], [1460, 420]], 4, C.bad); text('lead = 1 lap', 1370, 465, 28, C.bad, 900); });
}
function solution(t) {
  const rows = [['1', '1¼', '¼', wt('s1', /quarter/i)], ['2', '2½', '½', wt('s2', /gains/i)], ['3', '3¾', '¾', wt('s3', /quarters/i)], ['4', '5', '1 lap!', wt('s3', /four/i, 1)]];
  A(prog(t, T('s1'), .4), () => { text('Bonnie', 270, 250, 28, C.gold, 900); text('Annie', 510, 250, 28, C.accent, 900); text('lead', 750, 250, 28, C.bad, 900); });
  rows.forEach(([b, a, l, t0], i) => A(prog(t, t0 - .2, .4), () => { const y = 320 + i * 80; text(b, 270, y, 40, C.ink, 900); text(a, 510, y, 40, i === 3 ? C.accent : C.ink, 900); text(l, 750, y, 36, C.bad, 900); }));
  pillAt('Annie: 5 laps', 510, 720, t, wt('s4', /five/i), 46, C.good, '#fff');
}
function sCheck(t) {
  textAt('Bonnie 400 m/min,  Annie 500 m/min', 510, 280, t, wt('chk1', /hundred/i, 1), 36, C.ink, 900);
  textAt('Annie gains 100 m each minute', 510, 370, t, wt('chk2', /hundred/i), 36, C.ink, 900);
  textAt('400 ÷ 100 = 4 minutes', 510, 460, t, wt('chk2', /minutes/i), 38, C.accent, 900);
  textAt('4 × 500 = 2000 m = 5 laps', 510, 560, t, wt('chk3', /thousand/i), 38, C.ink, 900);
  pillAt('5 laps  ✓', 510, 690, t, wt('chk3', /Same/i), 44, C.good, '#fff');
}
function yourTurn(t) {
  lapBoxes(260, 340, 2, 180, C.gold, 'slow', prog(t, wt('ans1', /Two/i) - .2, .5));
  lapBoxes(260, 420, 3, 180, C.accent, 'fast', prog(t, wt('ans2', /three/i) - .2, .6));
  textAt('1.5 × as fast: gain ½ lap per slow lap', 510, 250, t, wt('ans1', /half/i), 30, C.ink, 900);
  pillAt('3 laps', 510, 620, t, wt('ans2', /three/i), 46, C.good, '#fff');
}
const DRAW = { hook: challenge, strat1: strategy, s1: solution, chk1: sCheck, try: yourTurn };
""")

# ---------------------------------------------------------------- 34  2017 #17
check(([(c, 6 * c + 3) for c in range(3, 50) if 9 * (c - 2) == 6 * c + 3], [(c, 6 * c + 4) for c in range(2, 50) if 8 * (c - 1) == 6 * c + 4]), ([(7, 45)], [(6, 40)]))   # (C)
video(id="amc-34", slug="gold-coins-and-chests", year=2017, num=17, answer="C",
  title="Gold Coins and Treasure Chests: Count Two Ways", idea="Same coins, counted two ways",
  big="let c be the number of chests. Nine per chest fills c − 2 chests: 9(c − 2) coins. Six per chest fills all c with 3 left: 6c + 3 coins. Same coins, so 9c − 18 = 6c + 3, c = 7, and there are 45 coins.",
  tags=["algebra", "equations", "word problems", "counting two ways", "linear equations", "problem solving"],
  lines=[("hook", "Nine coins per chest leaves two chests empty. Six coins per chest leaves three coins over. How many coins are there?"),
         ("q1", "This one is from the twenty seventeen A M C eight. I have some gold coins and some empty treasure chests."),
         ("q2", "Putting nine coins in each chest leaves two chests empty. Putting six coins in each chest leaves three coins left over."),
         ("q3", "How many gold coins did I have? The choices are nine, twenty seven, forty five, sixty three, or eighty one."),
         ("strat1", "Now, before we calculate anything, let's think. What makes this problem hard?"),
         ("strat2", "There are two setups, and we don't know the number of chests or coins. It's easy to mix them up."),
         ("strat3", "So let's change the question. Both setups use the same coins. Count the coins two ways and set them equal."),
         ("strat4", "Call the number of chests c. Write the coin total for each setup using c."),
         ("strat5", "Same coins, two expressions. Setting them equal gives us c."),
         ("s1", "Okay, step one. With nine per chest, two chests are empty, so c minus two chests are filled. That's nine times c minus two coins."),
         ("s2", "With six per chest, every chest is filled, plus three extra coins. That's six c plus three coins."),
         ("s3", "Next, step two. Set them equal. Nine c minus eighteen equals six c plus three."),
         ("s4", "So three c equals twenty one, and c is seven chests."),
         ("s5", "Then, step three. Six times seven plus three is forty five coins. Answer C."),
         ("chk1", "Now, let's check both setups with forty five coins and seven chests."),
         ("chk2", "Forty five divided by nine fills five chests. Seven minus five leaves two empty. Good!"),
         ("chk3", "Six times seven is forty two, leaving three coins over. It checks out!"),
         ("m1", "A common mistake: writing nine c instead of nine times c minus two. That forgets the empty chests."),
         ("m2", "Another trap: stopping at seven. That's the number of chests, but the question asks for coins."),
         ("try", "Now, your turn. Putting eight coins in each chest leaves one chest empty."),
         ("try2", "Now, putting six coins in each chest leaves four coins over. How many coins are there?"),
         ("pause", "Pause the video now and try it yourself!"),
         ("ans1", "Okay, eight times c minus one equals six c plus four. So two c is twelve, and c is six."),
         ("ans2", "So, there are six times six plus four, which is forty coins."),
         ("recap", "Let's recap. When the same amount is described two ways, write both and set them equal."),
         ("recap2", "Now, always check what the question asks for. Here it was coins, not chests."),
         ("cta", CTA_LINE)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[
              dict(at="hook", word="there", kind="note", text="9 per chest: 2 empty.  6 per chest: 3 left over."),
              dict(at="q1", word="chests", kind="bullet", text="Some gold coins, some empty chests"),
              dict(at="q2", word="empty", kind="bullet", text="9 per chest → 2 chests empty"),
              dict(at="q2", word="over", kind="bullet", text="6 per chest → 3 coins left over"),
              dict(at="q3", word="choices", kind="note", text="(A) 9  (B) 27  (C) 45  (D) 63  (E) 81")]),
          dict(from_="strat1", section="STRATEGY", head="Same coins, counted two ways.", wide=True, items=[
              dict(at="strat2", kind="warn", text="✗ Two setups, two unknowns"),
              dict(at="strat4", word="using", kind="good", text="Let c = number of chests"),
              dict(at="strat5", word="equal", kind="good", text="Set the two coin counts equal")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Two expressions, one equation", items=[
              dict(at="s1", word="filled", text="9 per chest: 9(c − 2) coins"),
              dict(at="s2", word="extra", text="6 per chest: 6c + 3 coins"),
              dict(at="s3", word="eighteen", text="9c − 18 = 6c + 3"),
              dict(at="s4", word="seven", text="3c = 21 → c = 7"),
              dict(at="s5", word="Answer", kind="answer", text="(C) 6 × 7 + 3 = 45")]),
          dict(from_="chk1", section="CHECK ANOTHER WAY", head="Test both setups", items=[
              dict(at="chk2", word="empty", text="45 ÷ 9 = 5 full chests, 2 empty"),
              dict(at="chk3", word="checks", kind="good", text="6 × 7 = 42, 3 left over  ✓")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[
              dict(at="m1", word="empty", kind="warn", text="✗ 9c forgets the empty chests"),
              dict(at="m2", word="chests", kind="warn", text="✗ 7 is the chests, not the coins")]),
          dict(from_="try", section="YOUR TURN", pause=True, items=[
              dict(at="try", word="empty", kind="bullet", text="8 per chest → 1 chest empty"),
              dict(at="try2", word="four", kind="bullet", text="6 per chest → 4 coins over"),
              dict(at="ans1", word="six", text="8(c − 1) = 6c + 4 → c = 6"),
              dict(at="ans2", word="forty", kind="answer", text="6 × 6 + 4 = 40 coins")]),
          dict(from_="recap", section="RECAP", items=[
              dict(at="recap", word="equal", kind="good", text="Same amount, two descriptions? Set them equal."),
              dict(at="recap2", word="coins", kind="note", text="Answer what's asked: coins, not chests.")])],
  sfx=[("strat3", "Count", "pop"), ("strat5", "equal", "whoosh")],
  js=r"""
function chest(x, y, lab, k, empty = false, w = 92) { A(k, () => { rr(x - w / 2, y - 30, w, 64, 10); ctx.fillStyle = empty ? '#e9e4ef' : '#a86b32'; ctx.fill(); ctx.strokeStyle = '#5c3a17'; ctx.lineWidth = 3; ctx.stroke();
  rr(x - w / 2 - 4, y - 44, w + 8, 18, 8); ctx.fillStyle = empty ? '#d6cfe0' : '#8c5626'; ctx.fill(); ctx.stroke(); if (lab) text(lab, x, y + 4, 28, empty ? C.muted : '#ffe38a', 900); }); }
function coinPile(x, y, n, k) { A(k, () => { for (let i = 0; i < n; i++) circle(x - 20 + i * 20, y, 14, C.gold, '#a77b00', 2); }); }
function setupRow(t, y, vals, k, extra) { const x0 = 140, g = 112; vals.forEach((v, i) => { if (v === '…') A(k, () => text('…', x0 + i * g, y, 40, C.ink, 900)); else chest(x0 + i * g, y, v === 'e' ? '' : v, k, v === 'e'); }); if (extra) { coinPile(x0 + vals.length * g + 10, y, extra[0], prog(k, .5, .5)); A(k, () => text(extra[1], x0 + vals.length * g + 10, y + 40, 22, C.ink, 900)); } }
function challenge(t) {
  textAt('9 per chest', 510, 250, t, wt('q2', /nine/i), 28, C.ink, 900);
  setupRow(t, 330, ['9', '9', '9', '…', 'e', 'e'], prog(t, wt('q2', /nine/i), .5));
  textAt('2 empty', 700, 395, t, wt('q2', /empty/i), 24, C.bad, 900);
  textAt('6 per chest', 510, 480, t, wt('q2', /six/i), 28, C.ink, 900);
  setupRow(t, 560, ['6', '6', '6', '…', '6', '6'], prog(t, wt('q2', /six/i), .5), [3, '+ 3 left']);
  pillAt('how many coins?', 510, 720, t, wt('q3', /coins/i), 38, C.bad, '#fff');
}
function strategy(t) {
  A(win(t, T('strat2'), T('strat3') + .3, .3, .4), () => { text('chests?  coins?  two different setups…', 960, 320, 52, C.bad, 900); });
  A(win(t, wt('strat3', /Count/i) - .3, T('strat4') + .2, .3, .3), () => S(960, 330, pop(t, wt('strat3', /Count/i) - .3), () => pill('Same coins, counted two ways', 0, 0, 54, C.gold, C.ink)));
  textAt('setup 1:  9 × (c − 2)', 600, 310, t, wt('strat4', /each/i), 44, C.ink, 900);
  textAt('setup 2:  6c + 3', 1320, 310, t, wt('strat4', /each/i) + .4, 44, C.ink, 900);
  pillAt('9(c − 2) = 6c + 3', 960, 430, t, wt('strat5', /equal/i), 40, C.good, '#fff');
}
function solution(t) {
  textAt('9 per chest:  9 × (c − 2)', 510, 260, t, wt('s1', /coins/i), 38, C.ink, 900);
  textAt('6 per chest:  6c + 3', 510, 330, t, wt('s2', /coins/i), 38, C.ink, 900);
  textAt('9c − 18 = 6c + 3', 510, 430, t, wt('s3', /eighteen/i), 44, C.accent, 900);
  textAt('3c = 21  →  c = 7', 510, 510, t, wt('s4', /seven/i), 44, C.ink, 900);
  textAt('6 × 7 + 3 = 45', 510, 600, t, wt('s5', /forty/i), 44, C.ink, 900);
  pillAt('45 coins', 510, 730, t, wt('s5', /Answer/i), 46, C.good, '#fff');
}
function sCheck(t) {
  setupRow(t, 330, ['9', '9', '9', '9', '9', 'e', 'e'], prog(t, wt('chk2', /five/i) - .3, .5));
  textAt('45 ÷ 9 = 5 full, 2 empty', 510, 410, t, wt('chk2', /empty/i), 32, C.ink, 900);
  setupRow(t, 520, ['6', '6', '6', '6', '6', '6', '6'], prog(t, wt('chk3', /forty/i) - .3, .5), [3, '+ 3']);
  pillAt('6 × 7 + 3 = 45  ✓', 510, 700, t, wt('chk3', /checks/i), 42, C.good, '#fff');
}
function yourTurn(t) {
  textAt('8 per chest', 510, 250, t, wt('try', /eight/i), 28, C.ink, 900);
  setupRow(t, 320, ['8', '8', '8', '…', 'e'], prog(t, wt('try', /eight/i), .5));
  textAt('6 per chest', 510, 440, t, wt('try2', /six/i), 28, C.ink, 900);
  setupRow(t, 510, ['6', '6', '6', '…', '6'], prog(t, wt('try2', /six/i), .5), [4, '+ 4 left']);
  textAt('8(c − 1) = 6c + 4  →  c = 6', 510, 660, t, wt('ans1', /six/i, 1), 34, C.accent, 900);
  pillAt('40 coins', 510, 770, t, wt('ans2', /forty/i), 44, C.good, '#fff');
}
const DRAW = { hook: challenge, strat1: strategy, s1: solution, chk1: sCheck, try: yourTurn };
""")

# ---------------------------------------------------------------- 35  2018 #16
from itertools import permutations as _perm
def _blocks(items, groups):
    def ok(p, g):
        ix = [i for i, b in enumerate(p) if b[0] == g]; return max(ix) - min(ix) == len(ix) - 1
    return sum(1 for p in _perm(items) if all(ok(p, g) for g in groups))
check((_blocks('A1 A2 G1 G2 G3 S1 S2 S3 S4'.split(), 'AS'), 120 * 2 * 24, _blocks(['A1', 'A2', 'G1'], 'A'), _blocks('M1 M2 S1 S2 S3 N'.split(), 'MS')), (5760, 5760, 4, 72))   # (C)
video(id="amc-35", slug="books-that-stay-together", year=2018, num=16, answer="C",
  title="Books That Must Stay Together on a Shelf", idea="Tape each group into a block",
  big="tape the 2 Arabic books into one block and the 4 Spanish books into another. With the 3 German books that's 5 items: 5! = 120 orders. Inside the blocks: 2! × 4! = 48. Total 120 × 2 × 24 = 5760.",
  tags=["counting", "permutations", "factorials", "combinatorics", "blocks", "problem solving"],
  lines=[("hook", "Nine different books on a shelf, with two groups that must stay together. How many ways can we arrange them?"),
         ("q1", "This one is from the twenty eighteen A M C eight. Professor Chang has nine different language books on a shelf."),
         ("q2", "There are two Arabic, three German, and four Spanish books. The Arabic books stay together, and so do the Spanish books."),
         ("q3", "How many arrangements are possible? Look at the five choices on screen."),
         ("strat1", "Now, before we calculate anything, let's think. What makes this problem hard?"),
         ("strat2", "Listing arrangements is hopeless, and the together rules make it hard to count book by book."),
         ("strat3", "So let's change the question. Tape each group that must stay together into one big block."),
         ("strat4", "The two Arabic books become one block, and the four Spanish books become another block."),
         ("strat5", "Now arrange the blocks and the German books. Then arrange the books inside each block."),
         ("s1", "Okay, step one. We have the Arabic block, the Spanish block, and three German books. That's five items."),
         ("s2", "Five items can be arranged in five factorial ways. That's one hundred twenty."),
         ("s3", "Next, step two. Inside the Arabic block, the two books can switch places: two ways."),
         ("s4", "Inside the Spanish block, four books can be arranged in four factorial ways. That's twenty four."),
         ("s5", "Then, step three. Multiply: one twenty, times two, times twenty four, is five thousand seven hundred sixty. Answer C."),
         ("chk1", "Now, let's check the idea on a tiny shelf: two Arabic books that stay together, and one German book."),
         ("chk2", "The block and the German book make two items, in two orders. Inside the block, two orders. That's four."),
         ("chk3", "If we list them all, we find exactly four orders. The method works!"),
         ("m1", "A common mistake: forgetting to arrange the books inside the blocks. That gives just one hundred twenty."),
         ("m2", "Another trap: treating the German books as a block too. Nothing says they must stay together."),
         ("try", "Now, your turn. Arrange two math books, three science books, and one novel, all different."),
         ("try2", "Now, the math books stay together, and the science books stay together. How many ways?"),
         ("pause", "Pause the video now and try it yourself!"),
         ("ans1", "Okay, there are three items: two blocks and the novel. That's three factorial, six ways."),
         ("ans2", "So, six times two times six, for inside the blocks, is seventy two ways."),
         ("recap", "Let's recap. When things must stay together, tape them into a block. Arrange the blocks, then arrange inside."),
         ("recap2", "Now, notice the German books moved freely. Only tape the groups the problem names."),
         ("cta", CTA_LINE)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[
              dict(at="hook", word="arrange", kind="note", text="9 books, two groups stay together: how many orders?"),
              dict(at="q1", word="shelf", kind="bullet", text="9 different books on a shelf"),
              dict(at="q2", word="German", kind="bullet", text="2 Arabic, 3 German, 4 Spanish"),
              dict(at="q2", word="together", kind="bullet", text="Arabic together, Spanish together"),
              dict(at="q3", word="choices", kind="note", text="(A) 1440  (B) 2880  (C) 5760  (D) 182,440  (E) 362,880")]),
          dict(from_="strat1", section="STRATEGY", head="Tape each group into a block.", wide=True, items=[
              dict(at="strat2", kind="warn", text="✗ Listing arrangements is hopeless"),
              dict(at="strat4", word="block", kind="good", text="Arabic block, Spanish block"),
              dict(at="strat5", word="inside", kind="good", text="Arrange the items, then inside each block")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Blocks, then inside", items=[
              dict(at="s1", word="five", text="2 blocks + 3 German books = 5 items"),
              dict(at="s2", word="hundred", text="5! = 120"),
              dict(at="s3", word="ways", text="Arabic inside: 2! = 2"),
              dict(at="s4", word="twenty", text="Spanish inside: 4! = 24"),
              dict(at="s5", word="Answer", kind="answer", text="(C) 120 × 2 × 24 = 5760")]),
          dict(from_="chk1", section="CHECK ANOTHER WAY", head="Test on a tiny shelf", items=[
              dict(at="chk2", word="four", text="2 orders × 2 inside = 4"),
              dict(at="chk3", word="works", kind="good", text="Listing gives exactly 4  ✓")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[
              dict(at="m1", word="twenty", kind="warn", text="✗ Forgot the inside orders: 120"),
              dict(at="m2", word="German", kind="warn", text="✗ The German books don't need to stay together")]),
          dict(from_="try", section="YOUR TURN", pause=True, items=[
              dict(at="try", word="novel", kind="bullet", text="2 math, 3 science, 1 novel"),
              dict(at="try2", word="together", kind="bullet", text="Math together, science together"),
              dict(at="ans1", word="six", text="3 items: 3! = 6"),
              dict(at="ans2", word="seventy", kind="answer", text="6 × 2! × 3! = 72")]),
          dict(from_="recap", section="RECAP", items=[
              dict(at="recap", word="block", kind="good", text="Must stay together? Tape them into a block."),
              dict(at="recap", word="inside", kind="note", text="Arrange the blocks, then arrange inside."),
              dict(at="recap2", word="names", kind="note", text="Only tape the groups the problem names.")])],
  sfx=[("strat3", "Tape", "pop"), ("strat5", "inside", "whoosh")],
  js=r"""
const BC = { A: '#e0524a', G: '#2f9e5b', S: '#3b7ddd', M: '#e0524a', N: '#8e5bd6' };
function book(x, y, w, h, id) { rr(x - w / 2, y - h, w, h, 6); ctx.fillStyle = BC[id[0]]; ctx.fill(); ctx.strokeStyle = 'rgba(0,0,0,.25)'; ctx.lineWidth = 2; ctx.stroke(); text(id, x, y - h / 2, Math.min(22, w * .42), '#fff', 900); }
function shelf(ids, cx, y, w, h, gap, k, tape = []) { const n = ids.length, x0 = cx - (n * (w + gap) - gap) / 2 + w / 2;
  A(k, () => { rr(x0 - w / 2 - 20, y, n * (w + gap) - gap + 40, 10, 4); ctx.fillStyle = '#8c5626'; ctx.fill(); ids.forEach((id, i) => book(x0 + i * (w + gap), y, w, h, id)); });
  tape.forEach(([a, b, kk]) => A(kk, () => { ctx.save(); ctx.setLineDash([8, 6]); ctx.strokeStyle = C.gold; ctx.lineWidth = 5; ctx.strokeRect(x0 + a * (w + gap) - w / 2 - 8, y - h - 10, (b - a) * (w + gap) + w + 16, h + 16); ctx.restore(); })); }
function challenge(t) {
  const mixed = ['G1', 'A1', 'S1', 'G2', 'S2', 'A2', 'S3', 'G3', 'S4'], grouped = ['G1', 'A1', 'A2', 'G2', 'S1', 'S2', 'S3', 'S4', 'G3'], tq = wt('q2', /together/i);
  shelf(t < tq ? mixed : grouped, 510, 470, 70, 150, 14, prog(t, T('hook'), .5), t < tq ? [] : [[1, 2, prog(t, tq, .4)], [4, 7, prog(t, tq + .3, .4)]]);
  A(prog(t, wt('q2', /Arabic/i) - .2, .4), () => { [['Arabic', BC.A], ['German', BC.G], ['Spanish', BC.S]].forEach(([s, c], i) => { circle(300 + i * 170, 560, 10, c); text(s, 350 + i * 170, 560, 22, C.ink, 900); }); });
  pillAt('how many orders?', 510, 680, t, wt('q3', /arrangements/i), 38, C.bad, '#fff');
}
function strategy(t) {
  A(win(t, T('strat2'), T('strat3') + .3, .3, .4), () => { text('9 books, 362,880 orders, with rules…', 960, 320, 52, C.bad, 900); });
  A(win(t, wt('strat3', /Tape/i) - .3, T('strat4') + .2, .3, .3), () => S(960, 330, pop(t, wt('strat3', /Tape/i) - .3), () => pill('Tape each group into a block', 0, 0, 54, C.gold, C.ink)));
  shelf(['G1', 'A1', 'A2', 'G2', 'S1', 'S2', 'S3', 'S4', 'G3'], 960, 420, 56, 120, 12, prog(t, T('strat4') + .2, .4), [[1, 2, prog(t, wt('strat4', /Arabic/i), .4)], [4, 7, prog(t, wt('strat4', /Spanish/i), .4)]]);
  textAt('5 items, then inside each block', 1560, 360, t, wt('strat5', /inside/i), 34, C.accent, 900);
}
function item(x, y, lab, col, w, k) { A(k, () => { rr(x - w / 2, y - 45, w, 90, 14); ctx.fillStyle = col; ctx.fill(); text(lab, x, y, 26, '#fff', 900); }); }
function solution(t) {
  const k = prog(t, wt('s1', /block/i) - .2, .5);
  item(190, 290, 'Arabic ×2', BC.A, 150, k); item(370, 290, 'Spanish ×4', BC.S, 170, prog(t, wt('s1', /Spanish/i) - .2, .4));
  [520, 640, 760].forEach((x, i) => item(x, 290, 'G' + (i + 1), BC.G, 90, prog(t, wt('s1', /German/i) - .2 + i * .1, .4)));
  textAt('5 items: 5! = 120', 510, 410, t, wt('s2', /hundred/i), 40, C.ink, 900);
  textAt('Arabic inside: 2! = 2', 510, 480, t, wt('s3', /ways/i), 36, C.ink, 900);
  textAt('Spanish inside: 4! = 24', 510, 550, t, wt('s4', /twenty/i), 36, C.ink, 900);
  textAt('120 × 2 × 24 = 5760', 510, 640, t, wt('s5', /sixty/i), 44, C.accent, 900);
  pillAt('5760', 510, 760, t, wt('s5', /Answer/i), 48, C.good, '#fff');
}
function sCheck(t) {
  const L4 = [['A1', 'A2', 'G1'], ['A2', 'A1', 'G1'], ['G1', 'A1', 'A2'], ['G1', 'A2', 'A1']];
  L4.forEach((ids, i) => shelf(ids, 300 + (i % 2) * 420, 340 + Math.floor(i / 2) * 200, 60, 120, 10, prog(t, wt('chk2', /orders/i) + i * .3, .4), []));
  textAt('2 orders × 2 inside = 4', 510, 690, t, wt('chk2', /four/i), 38, C.accent, 900);
  pillAt('exactly 4  ✓', 510, 800, t, wt('chk3', /works/i), 42, C.good, '#fff');
}
function yourTurn(t) {
  shelf(['M1', 'M2', 'S1', 'S2', 'S3', 'N'], 510, 430, 76, 150, 16, prog(t, wt('try', /books/i), .5), [[0, 1, prog(t, wt('try2', /math/i), .4)], [2, 4, prog(t, wt('try2', /science/i), .4)]]);
  textAt('3 items: 3! = 6', 510, 560, t, wt('ans1', /six/i), 38, C.ink, 900);
  textAt('6 × 2! × 3! = 6 × 2 × 6', 510, 630, t, wt('ans2', /times/i), 38, C.accent, 900);
  pillAt('72 ways', 510, 750, t, wt('ans2', /seventy/i), 46, C.good, '#fff');
}
const DRAW = { hook: challenge, strat1: strategy, s1: solution, chk1: sCheck, try: yourTurn };
""")

# ---------------------------------------------------------------- 36  2019 #20
check((sorted({s * (5 + v) ** .5 for v in (4, -4) for s in (1, -1)}), sorted({s * (4 + v) ** .5 for v in (4, -4) for s in (1, -1)})), ([-3.0, -1.0, 1.0, 3.0], sorted({-(8 ** .5), 0.0, 8 ** .5})))   # (D)
video(id="amc-36", slug="peel-the-square", year=2019, num=20, answer="D",
  title="How Many x Solve (x² − 5)² = 16?", idea="Peel one layer at a time",
  big="something squared is 16, so x² − 5 = 4 or −4. Then x² = 9 or x² = 1, and each gives two numbers: x = ±3 and x = ±1. That's 4 different real numbers.",
  tags=["algebra", "equations", "square roots", "quadratics", "negative numbers", "problem solving"],
  lines=[("hook", "How many different numbers x make x squared minus five, all squared, equal sixteen?"),
         ("q1", "This one is from the twenty nineteen A M C eight. We want real numbers x that solve one equation."),
         ("q2", "The equation is x squared minus five, all squared, equals sixteen."),
         ("q3", "Now, how many different real numbers x work? The choices are zero, one, two, four, or eight."),
         ("strat1", "Now, before we calculate anything, let's think. What makes this problem hard?"),
         ("strat2", "Expanding the square gives a messy fourth power equation. That's hard to solve directly."),
         ("strat3", "So let's change the question. Peel the equation one layer at a time, from the outside in."),
         ("strat4", "The outside layer says: something squared is sixteen. So that something is four, or negative four."),
         ("strat5", "Each answer gives a new, simpler equation. Then peel again, and don't forget the negatives."),
         ("s1", "Okay, step one. Since the square is sixteen, x squared minus five is four, or negative four."),
         ("s2", "Next, step two. If x squared minus five is four, then x squared is nine. So x is three or negative three."),
         ("s3", "If x squared minus five is negative four, then x squared is one. So x is one or negative one."),
         ("s4", "Then, step three. That's four different numbers: negative three, negative one, one, and three. Answer D."),
         ("chk1", "Now, let's check by plugging in. For x equals three, nine minus five is four, and four squared is sixteen."),
         ("chk2", "For x equals one, one minus five is negative four, and negative four squared is also sixteen."),
         ("chk3", "The negatives work the same way, since squaring removes the sign. All four check out!"),
         ("m1", "A common mistake: forgetting that negative four squared is also sixteen. Then you only find two answers."),
         ("m2", "Another trap: forgetting negative x. If x squared is nine, x can be three or negative three."),
         ("try", "Now, your turn. How many different numbers x make x squared minus four, all squared, equal sixteen?"),
         ("try2", "Now, careful: watch what happens at each layer."),
         ("pause", "Pause the video now and try it yourself!"),
         ("ans1", "Okay, x squared minus four is four or negative four. So x squared is eight, or x squared is zero."),
         ("ans2", "So, x squared equals eight gives two answers, but x squared equals zero gives only zero. That's three numbers."),
         ("recap", "Let's recap. To solve a nested equation, peel it one layer at a time. Keep both signs at every square."),
         ("recap2", "Now, notice that zero has only one square root. That's why your turn had three answers, not four."),
         ("cta", CTA_LINE)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[
              dict(at="hook", word="sixteen", kind="note", text="(x² − 5)² = 16: how many x?"),
              dict(at="q1", word="real", kind="bullet", text="Real numbers x"),
              dict(at="q2", word="sixteen", kind="bullet", text="(x² − 5)² = 16"),
              dict(at="q3", word="choices", kind="note", text="(A) 0  (B) 1  (C) 2  (D) 4  (E) 8")]),
          dict(from_="strat1", section="STRATEGY", head="Peel one layer at a time.", wide=True, items=[
              dict(at="strat2", kind="warn", text="✗ Expanding gives a messy 4th-power equation"),
              dict(at="strat4", word="negative", kind="good", text="(something)² = 16 → something = 4 or −4"),
              dict(at="strat5", word="negatives", kind="good", text="Peel again; keep the negatives")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Two layers, two signs each", items=[
              dict(at="s1", word="negative", text="x² − 5 = 4  or  x² − 5 = −4"),
              dict(at="s2", word="three", text="x² = 9 → x = 3 or −3"),
              dict(at="s3", word="negative", n=1, text="x² = 1 → x = 1 or −1"),
              dict(at="s4", word="Answer", kind="answer", text="(D) 4 numbers: −3, −1, 1, 3")]),
          dict(from_="chk1", section="CHECK ANOTHER WAY", head="Plug them in", items=[
              dict(at="chk1", word="sixteen", text="x = 3: (9 − 5)² = 4² = 16"),
              dict(at="chk2", word="also", text="x = 1: (1 − 5)² = (−4)² = 16"),
              dict(at="chk3", word="check", kind="good", text="The negatives work too  ✓")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[
              dict(at="m1", word="two", kind="warn", text="✗ Forgot −4: only 2 answers, (C)"),
              dict(at="m2", word="negative", kind="warn", text="✗ Forgot negative x")]),
          dict(from_="try", section="YOUR TURN", pause=True, items=[
              dict(at="try", word="sixteen", kind="bullet", text="(x² − 4)² = 16: how many x?"),
              dict(at="try2", word="layer", kind="bullet", text="Watch each layer"),
              dict(at="ans1", word="zero", text="x² = 8  or  x² = 0"),
              dict(at="ans2", word="three", kind="answer", text="x = ±2√2 and 0: 3 numbers")]),
          dict(from_="recap", section="RECAP", items=[
              dict(at="recap", word="layer", kind="good", text="Nested equation? Peel one layer at a time."),
              dict(at="recap", word="signs", kind="note", text="Keep both signs at every square."),
              dict(at="recap2", word="zero", kind="note", text="Zero has only one square root.")])],
  sfx=[("strat3", "Peel", "pop"), ("strat5", "negatives", "whoosh")],
  js=r"""
function node(s, x, y, k, col = C.ink, size = 34, bg = '#fff') { A(k, () => S(x, y, backOut(clamp(k)), () => { const w = tw(s, size, 900) + 36; rr(-w / 2, -32, w, 64, 16); ctx.fillStyle = bg; ctx.fill(); ctx.strokeStyle = C.soft; ctx.lineWidth = 3; ctx.stroke(); text(s, 0, 2, size, col, 900); })); }
function link2(a, b, k) { if (k > 0) seg([a[0], a[1] + 32], [b[0], b[1] - 32], k, 3, C.muted); }
function numLine(y, pts, k, t) { A(k, () => { line([[150, y], [870, y]], 3, C.ink); for (let v = -4; v <= 4; v++) { const x = 510 + v * 85; line([[x, y - 8], [x, y + 8]], 2, C.ink); text(String(v), x, y + 30, 20, C.muted, 800); } }); pts.forEach(([v, t0]) => A(prog(t, t0, .3), () => circle(510 + v * 85, y, 13, C.bad, '#fff', 3))); }
function challenge(t) {
  node('(x² − 5)² = 16', 510, 360, prog(t, wt('q2', /equation/i), .5), C.ink, 54);
  pillAt('how many real x?', 510, 540, t, wt('q3', /many/i), 40, C.bad, '#fff');
}
function strategy(t) {
  A(win(t, T('strat2'), T('strat3') + .3, .3, .4), () => { text('x⁴ − 10x² + 25 = 16  … messy', 960, 320, 54, C.bad, 900); });
  A(win(t, wt('strat3', /Peel/i) - .3, T('strat4') + .2, .3, .3), () => S(960, 330, pop(t, wt('strat3', /Peel/i) - .3), () => pill('Peel one layer at a time', 0, 0, 56, C.gold, C.ink)));
  textAt('( ■ )² = 16   →   ■ = 4  or  ■ = −4', 960, 320, t, wt('strat4', /something/i), 50, C.ink, 900);
  pillAt('peel again, and keep the negatives', 960, 440, t, wt('strat5', /peel/i), 34, C.good, '#fff');
}
function solution(t) {
  const R0 = [510, 250], L1 = [300, 360], R1 = [720, 360], L2 = [300, 470], R2 = [720, 470];
  node('(x² − 5)² = 16', ...R0, prog(t, T('s1'), .4), C.ink, 32);
  const k1 = prog(t, wt('s1', /four/i) - .2, .4), k1b = prog(t, wt('s1', /negative/i) - .2, .4);
  link2(R0, L1, k1); node('x² − 5 = 4', ...L1, k1, C.ink, 30); link2(R0, R1, k1b); node('x² − 5 = −4', ...R1, k1b, C.ink, 30);
  const k2 = prog(t, wt('s2', /nine/i) - .2, .4), k3 = prog(t, wt('s3', /\bone\b/i) - .2, .4);
  link2(L1, L2, k2); node('x² = 9', ...L2, k2, C.accent, 30); link2(R1, R2, k3); node('x² = 1', ...R2, k3, C.accent, 30);
  const k2b = prog(t, wt('s2', /three/i) - .2, .4), k3b = prog(t, wt('s3', /negative/i, 1) - .2, .4);
  [[220, '3', k2b], [380, '−3', k2b], [640, '1', k3b], [800, '−1', k3b]].forEach(([x, s, k], i) => { link2(i < 2 ? L2 : R2, [x, 570], k); node('x = ' + s, x, 570, k, C.good, 28); });
  numLine(680, [[-3, wt('s4', /four/i)], [-1, wt('s4', /four/i) + .15], [1, wt('s4', /four/i) + .3], [3, wt('s4', /four/i) + .45]], prog(t, wt('s4', /four/i) - .3, .3), t);
  pillAt('4 numbers', 510, 800, t, wt('s4', /Answer/i), 44, C.good, '#fff');
}
function sCheck(t) {
  textAt('x = 3:  (9 − 5)² = 4² = 16', 510, 290, t, wt('chk1', /sixteen/i), 40, C.ink, 900);
  textAt('x = 1:  (1 − 5)² = (−4)² = 16', 510, 390, t, wt('chk2', /sixteen/i), 40, C.ink, 900);
  textAt('x = −3, −1:  same squares', 510, 490, t, wt('chk3', /sign/i), 38, C.accent, 900);
  pillAt('all 4 work  ✓', 510, 630, t, wt('chk3', /check/i), 44, C.good, '#fff');
}
function yourTurn(t) {
  node('(x² − 4)² = 16', 510, 300, prog(t, wt('try', /equal/i), .5), C.ink, 46);
  textAt('x² − 4 = 4  →  x² = 8  →  x = ±2√2', 510, 470, t, wt('ans1', /eight/i), 34, C.ink, 900);
  textAt('x² − 4 = −4  →  x² = 0  →  x = 0', 510, 550, t, wt('ans1', /zero/i), 34, C.accent, 900);
  pillAt('3 numbers', 510, 690, t, wt('ans2', /three/i), 46, C.good, '#fff');
}
const DRAW = { hook: challenge, strat1: strategy, s1: solution, chk1: sCheck, try: yourTurn };
""")

# ---------------------------------------------------------------- 37  2011 #18
from itertools import product as _prod
check((Fr(sum(a >= b for a, b in _prod(range(1, 7), repeat=2)), 36), Fr(sum(a > b for a, b in _prod(range(1, 5), repeat=2)), 16)), (Fr(7, 12), Fr(3, 8)))   # (D)
video(id="amc-37", slug="die-first-at-least-second", year=2011, num=18, answer="D",
  title="Two Dice Rolls: Is the First at Least the Second?", idea="Use symmetry, then count the ties",
  big="'first bigger' and 'second bigger' are mirror images, so they are equally likely. Ties are 6 of 36 = 1/6. The other 5/6 splits in half: 5/12 each. First ≥ second = 5/12 + 1/6 = 7/12.",
  tags=["probability", "dice", "symmetry", "counting", "fractions", "problem solving"],
  lines=[("hook", "Roll a die twice. What's the chance the first number is at least as big as the second?"),
         ("q1", "This one is from the twenty eleven A M C eight. A fair six sided die is rolled twice."),
         ("q2", "We want the first number to be greater than or equal to the second number."),
         ("q3", "Now, what is that probability? Think about it for a moment, then look at the five choices on screen."),
         ("strat1", "Now, before we calculate anything, let's think. What makes this problem hard?"),
         ("strat2", "There are thirty six possible pairs. Checking every single one takes a long time."),
         ("strat3", "So let's change the question. Split the pairs into three kinds: first bigger, second bigger, or a tie."),
         ("strat4", "First bigger and second bigger are mirror images. Swap the two rolls, and one kind turns into the other."),
         ("strat5", "So those two kinds are equally likely. We only need to count the ties."),
         ("s1", "Okay, step one. A tie means both rolls match. There are six ties out of thirty six, which is one sixth."),
         ("s2", "Next, step two. The other five sixths split evenly between first bigger and second bigger."),
         ("s3", "So the first roll wins with half of five sixths, which is five twelfths."),
         ("s4", "Then, step three. Add the ties: five twelfths plus two twelfths is seven twelfths. Answer D."),
         ("chk1", "Now, let's check by counting. Make a six by six grid of all the pairs."),
         ("chk2", "When the first roll is one, only one pair works. When it's two, two pairs work, and so on up to six."),
         ("chk3", "One plus two plus three plus four plus five plus six is twenty one. Twenty one over thirty six is seven twelfths!"),
         ("m1", "A common mistake: forgetting the ties. First strictly bigger is only five twelfths, answer B."),
         ("m2", "Another trap: guessing one half. The ties push the chance above one half."),
         ("try", "Now, your turn. Roll a fair four sided die twice, with faces one through four."),
         ("try2", "Now, what is the chance the first number is strictly bigger than the second?"),
         ("pause", "Pause the video now and try it yourself!"),
         ("ans1", "Okay, ties are four out of sixteen, which is one fourth. The other three fourths split evenly."),
         ("ans2", "So, the chance is half of three fourths, which is three eighths."),
         ("recap", "Okay, let's recap. When two cases are mirror images, they're equally likely. Count only what's left over, like the ties."),
         ("recap2", "Now, notice how symmetry turned a big counting job into one small count. Look for mirror images in other problems too."),
         ("cta", CTA_LINE)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[
              dict(at="hook", word="second", kind="note", text="Roll twice: P(first ≥ second)?"),
              dict(at="q1", word="twice", kind="bullet", text="A fair 6-sided die, rolled twice"),
              dict(at="q2", word="equal", kind="bullet", text="First ≥ second"),
              dict(at="q3", word="choices", kind="note", text="(A) 1/6  (B) 5/12  (C) 1/2  (D) 7/12  (E) 5/6")]),
          dict(from_="strat1", section="STRATEGY", head="Use symmetry, then count the ties.", wide=True, items=[
              dict(at="strat2", kind="warn", text="✗ Checking all 36 pairs one by one"),
              dict(at="strat4", word="mirror", kind="good", text="First bigger ↔ second bigger: mirror images"),
              dict(at="strat5", word="ties", kind="good", text="Equally likely, so count only the ties")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Ties, then split the rest", items=[
              dict(at="s1", word="sixth", text="Ties: 6/36 = 1/6"),
              dict(at="s2", word="evenly", text="The other 5/6 splits evenly"),
              dict(at="s3", word="twelfths", text="First bigger: 5/12"),
              dict(at="s4", word="Answer", kind="answer", text="(D) 5/12 + 2/12 = 7/12")]),
          dict(from_="chk1", section="CHECK ANOTHER WAY", head="Count the grid", items=[
              dict(at="chk2", word="six", n=1, text="First roll k → k pairs work"),
              dict(at="chk3", word="twelfths", kind="good", text="1 + 2 + … + 6 = 21, 21/36 = 7/12  ✓")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[
              dict(at="m1", word="ties", kind="warn", text="✗ Forgot the ties: 5/12, answer (B)"),
              dict(at="m2", word="half", kind="warn", text="✗ Guessing 1/2: ties push it higher")]),
          dict(from_="try", section="YOUR TURN", pause=True, items=[
              dict(at="try", word="four", kind="bullet", text="A fair 4-sided die, rolled twice"),
              dict(at="try2", word="strictly", kind="bullet", text="P(first > second)?"),
              dict(at="ans1", word="evenly", text="Ties 4/16 = 1/4, the rest splits evenly"),
              dict(at="ans2", word="eighths", kind="answer", text="½ × ¾ = 3/8")]),
          dict(from_="recap", section="RECAP", items=[
              dict(at="recap", word="likely", kind="good", text="Mirror-image cases are equally likely."),
              dict(at="recap", word="ties", kind="note", text="Count only what's left over, like the ties."),
              dict(at="recap2", word="symmetry", kind="note", text="Symmetry shrinks the counting job.")])],
  sfx=[("strat3", "kinds", "pop"), ("strat4", "mirror", "whoosh")],
  js=r"""
const TIE = '#f5c542', FB = '#8e5bd6', SB = '#9ec5f0';
function dgrid(x0, y0, n, c, k, col, labels = true) { if (k <= 0) return; A(k, () => {
  for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) { rr(x0 + j * c + 2, y0 + i * c + 2, c - 4, c - 4, 6); ctx.fillStyle = col(i, j) || '#f1edf7'; ctx.fill(); }
  if (labels) { for (let j = 0; j < n; j++) text(String(j + 1), x0 + j * c + c / 2, y0 - 18, 20, C.muted, 900); for (let i = 0; i < n; i++) text(String(i + 1), x0 - 18, y0 + i * c + c / 2, 20, C.muted, 900);
    text('second roll →', x0 + n * c / 2, y0 - 46, 20, C.ink, 900); ctx.save(); ctx.translate(x0 - 48, y0 + n * c / 2); ctx.rotate(-Math.PI / 2); text('first roll →', 0, 0, 20, C.ink, 900); ctx.restore(); } }); }
function kind(i, j, kt, kf, ks) { return i === j ? (kt > .5 ? TIE : null) : i > j ? (kf > .5 ? FB : null) : (ks > .5 ? SB : null); }
function challenge(t) {
  dgrid(300, 250, 6, 70, prog(t, wt('q1', /twice/i), .5), () => null);
  pillAt('P(first ≥ second) = ?', 510, 760, t, wt('q3', /probability/i), 38, C.bad, '#fff');
}
function strategy(t) {
  A(win(t, T('strat2'), T('strat3') + .3, .3, .4), () => { text('36 pairs to check, one by one…', 960, 320, 54, C.bad, 900); });
  const t3 = wt('strat3', /kinds/i);
  A(win(t, t3 - .3, T('strat4') + .2, .3, .3), () => S(960, 330, pop(t, t3 - .3), () => pill('Three kinds: first bigger, second bigger, tie', 0, 0, 44, C.gold, C.ink)));
  const kt = prog(t, wt('strat5', /ties/i) - .3, .3), kf = prog(t, wt('strat4', /First/i), .3), ks = prog(t, wt('strat4', /second/i), .3);
  dgrid(700, 250, 6, 36, prog(t, T('strat4'), .4), (i, j) => kind(i, j, kt, kf, ks), false);
  textAt('mirror images: same count', 1240, 300, t, wt('strat4', /mirror/i), 32, C.accent, 900);
  textAt('count only the ties', 1240, 380, t, wt('strat5', /ties/i), 32, C.ink, 900);
}
function solution(t) {
  const kt = prog(t, wt('s1', /ties/i), .3), kr = prog(t, wt('s2', /evenly/i), .3), kf = prog(t, wt('s3', /half/i), .3);
  dgrid(110, 280, 6, 50, prog(t, T('s1'), .4), (i, j) => i === j ? (kt > .5 ? TIE : null) : i > j ? (kf > .5 ? FB : kr > .5 ? '#cdbbe9' : null) : (kr > .5 ? SB : null));
  textAt('ties: 6/36 = 1/6', 690, 320, t, wt('s1', /sixth/i), 34, '#b88a00', 900);
  textAt('rest: 5/6, split in half', 690, 400, t, wt('s2', /evenly/i), 32, C.ink, 900);
  textAt('first bigger: 5/12', 690, 480, t, wt('s3', /twelfths/i), 34, FB, 900);
  textAt('5/12 + 2/12 = 7/12', 690, 580, t, wt('s4', /seven/i), 36, C.ink, 900);
  pillAt('7/12', 690, 690, t, wt('s4', /Answer/i), 48, C.good, '#fff');
}
function sCheck(t) {
  const rows = [1, 2, 3, 4, 5, 6].map(r => wt('chk2', /one/i) + (r - 1) * .35);
  dgrid(110, 280, 6, 50, prog(t, T('chk1'), .4), (i, j) => (j <= i && t >= rows[i]) ? (i === j ? TIE : FB) : null);
  [1, 2, 3, 4, 5, 6].forEach((r, i) => textAt(String(r), 450, 305 + i * 50, t, rows[i], 26, C.accent, 900));
  textAt('1 + 2 + 3 + 4 + 5 + 6 = 21', 720, 380, t, wt('chk3', /twenty/i), 32, C.ink, 900);
  pillAt('21/36 = 7/12  ✓', 720, 500, t, wt('chk3', /twelfths/i), 40, C.good, '#fff');
}
function yourTurn(t) {
  const kt = prog(t, wt('ans1', /fourth/i), .3), kf = prog(t, wt('ans2', /half/i), .3);
  dgrid(330, 300, 4, 72, prog(t, wt('try', /four/i), .4), (i, j) => i === j ? (kt > .5 ? TIE : null) : i > j ? (kf > .5 ? FB : null) : null);
  pillAt('3/8', 510, 690, t, wt('ans2', /eighths/i), 48, C.good, '#fff');
}
const DRAW = { hook: challenge, strat1: strategy, s1: solution, chk1: sCheck, try: yourTurn };
""")

# ---------------------------------------------------------------- 38  2012 #20
check((sorted([Fr(5, 19), Fr(7, 21), Fr(9, 23)]) == [Fr(5, 19), Fr(7, 21), Fr(9, 23)], sorted([Fr(6, 13), Fr(7, 14), Fr(9, 17)]) == [Fr(6, 13), Fr(7, 14), Fr(9, 17)]), (True, True))   # (B)
video(id="amc-38", slug="three-fractions-near-a-third", year=2012, num=20, answer="B",
  title="Order 5/19, 7/21 and 9/23 Without a Calculator", idea="Compare with a benchmark",
  big="7/21 is exactly 1/3, so use 1/3 as a benchmark. 5/19 < 5/15 = 1/3 and 9/23 > 9/27 = 1/3. So 5/19 < 7/21 < 9/23.",
  tags=["fractions", "comparing fractions", "benchmarks", "number sense", "estimation", "problem solving"],
  lines=[("hook", "Five over nineteen, seven over twenty one, and nine over twenty three. Can you order them without a calculator?"),
         ("q1", "This one is from the twenty twelve A M C eight. We need to order three fractions from smallest to largest."),
         ("q2", "The fractions are five over nineteen, seven over twenty one, and nine over twenty three."),
         ("q3", "Which ordering is correct? Look at the five choices on screen."),
         ("strat1", "Now, before we calculate anything, let's think. What makes this problem hard?"),
         ("strat2", "A common denominator here means huge numbers. Nineteen times twenty one times twenty three is messy."),
         ("strat3", "So let's change the question. Compare each fraction to one simple benchmark, instead of to each other."),
         ("strat4", "Seven over twenty one is exactly one third. That makes one third a great benchmark."),
         ("strat5", "For each fraction, ask: is the bottom more or less than three times the top?"),
         ("s1", "Okay, step one. Five over nineteen: three times five is fifteen, and nineteen is bigger. So it's less than one third."),
         ("s2", "Next, step two. Seven over twenty one: three times seven is twenty one. It equals one third exactly."),
         ("s3", "Then, step three. Nine over twenty three: three times nine is twenty seven, and twenty three is smaller. So it's more than one third."),
         ("s4", "So the order is five over nineteen, then seven over twenty one, then nine over twenty three. Answer B."),
         ("chk1", "Now, let's check with decimals. Five divided by nineteen is about zero point two six."),
         ("chk2", "Seven over twenty one is about zero point three three. Nine over twenty three is about zero point three nine."),
         ("chk3", "Same order, from smallest to largest. It checks out!"),
         ("m1", "A common mistake: comparing only the bottoms. Nineteen is smallest, so five over nineteen looks biggest. That's answer A, and it's wrong."),
         ("m2", "Another trap: cross multiplying every pair. It works, but it's slow and easy to slip on."),
         ("try", "Now, your turn. Put these in order: six over thirteen, seven over fourteen, and nine over seventeen."),
         ("try2", "Now, look for a benchmark. Which simple fraction is close to all three?"),
         ("pause", "Pause the video now and try it yourself!"),
         ("ans1", "Okay, use one half. Six over thirteen is less than half, and seven over fourteen is exactly half."),
         ("ans2", "So, nine over seventeen is more than half. The order is six over thirteen, seven over fourteen, nine over seventeen."),
         ("recap", "Let's recap. To compare tricky fractions, compare each one to a simple benchmark, like one third or one half."),
         ("recap2", "Now, look for a fraction that simplifies. Here, seven over twenty one handed us the benchmark."),
         ("cta", CTA_LINE)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[
              dict(at="hook", word="calculator", kind="note", text="5/19, 7/21, 9/23: smallest to largest?"),
              dict(at="q1", word="order", kind="bullet", text="Order three fractions"),
              dict(at="q2", word="fractions", kind="bullet", text="5/19,  7/21,  9/23"),
              dict(at="q3", word="choices", kind="note", text="(A) 9/23 < 7/21 < 5/19  (B) 5/19 < 7/21 < 9/23  (C) 9/23 < 5/19 < 7/21  (D) 5/19 < 9/23 < 7/21  (E) 7/21 < 5/19 < 9/23")]),
          dict(from_="strat1", section="STRATEGY", head="Compare with a benchmark.", wide=True, items=[
              dict(at="strat2", kind="warn", text="✗ Common denominator: 19 × 21 × 23"),
              dict(at="strat4", word="third", n=1, kind="good", text="7/21 = 1/3: a ready-made benchmark"),
              dict(at="strat5", word="top", kind="good", text="Bottom vs. 3 × top")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Each fraction vs. 1/3", items=[
              dict(at="s1", word="less", text="5/19: 19 > 15, so less than 1/3"),
              dict(at="s2", word="exactly", text="7/21 = 1/3"),
              dict(at="s3", word="more", text="9/23: 23 < 27, so more than 1/3"),
              dict(at="s4", word="Answer", kind="answer", text="(B) 5/19 < 7/21 < 9/23")]),
          dict(from_="chk1", section="CHECK ANOTHER WAY", head="Decimals", items=[
              dict(at="chk1", word="six", text="5/19 ≈ 0.26"),
              dict(at="chk2", word="nine", n=1, text="7/21 ≈ 0.33,  9/23 ≈ 0.39"),
              dict(at="chk3", word="checks", kind="good", text="Same order  ✓")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[
              dict(at="m1", word="bottoms", kind="warn", text="✗ Smallest bottom ≠ biggest fraction: (A)"),
              dict(at="m2", word="slow", kind="warn", text="✗ Cross-multiplying every pair: slow")]),
          dict(from_="try", section="YOUR TURN", pause=True, items=[
              dict(at="try", word="order", kind="bullet", text="Order 6/13, 7/14, 9/17"),
              dict(at="try2", word="benchmark", kind="bullet", text="Find a benchmark"),
              dict(at="ans1", word="exactly", text="Benchmark ½: 6/13 < ½ = 7/14"),
              dict(at="ans2", word="order", kind="answer", text="6/13 < 7/14 < 9/17")]),
          dict(from_="recap", section="RECAP", items=[
              dict(at="recap", word="benchmark", kind="good", text="Tricky fractions? Compare with a benchmark."),
              dict(at="recap2", word="simplifies", kind="note", text="A fraction that simplifies can be the benchmark.")])],
  sfx=[("strat3", "benchmark", "pop"), ("strat4", "third", "whoosh")],
  js=r"""
function frc(s, x, y, k, col = C.ink, size = 44) { if (k <= 0) return; A(k, () => S(x, y, backOut(clamp(k)), () => { const [a, b] = s.split('/'); rr(-70, -70, 140, 140, 18); ctx.fillStyle = '#fff'; ctx.fill(); ctx.strokeStyle = C.soft; ctx.lineWidth = 3; ctx.stroke();
  text(a, 0, -28, size, col, 900); line([[-36, 2], [36, 2]], 4, col); text(b, 0, 36, size, col, 900); })); }
function nline(x0, x1, y, lo, hi, k, ticks) { A(k, () => { line([[x0, y], [x1, y]], 4, C.ink); ticks.forEach(([v, s]) => { const x = x0 + (v - lo) / (hi - lo) * (x1 - x0); line([[x, y - 10], [x, y + 10]], 3, C.ink); text(s, x, y + 34, 22, C.muted, 900); }); }); }
function fdot(x0, x1, y, lo, hi, v, s, col, k, up = true) { A(k, () => { const x = x0 + (v - lo) / (hi - lo) * (x1 - x0); circle(x, y, 13, col, '#fff', 3); text(s, x, y + (up ? -36 : 60), 26, col, 900); }); }
function challenge(t) {
  [['5/19', 290], ['7/21', 510], ['9/23', 730]].forEach(([s, x], i) => frc(s, x, 380, prog(t, wt('q2', /fractions/i) + i * .4, .4)));
  pillAt('smallest → largest?', 510, 600, t, wt('q3', /ordering/i), 38, C.bad, '#fff');
}
function strategy(t) {
  A(win(t, T('strat2'), T('strat3') + .3, .3, .4), () => { text('19 × 21 × 23 = 9177 … messy', 960, 320, 54, C.bad, 900); });
  A(win(t, wt('strat3', /benchmark/i) - .3, T('strat4') + .2, .3, .3), () => S(960, 330, pop(t, wt('strat3', /benchmark/i) - .3), () => pill('Compare each fraction with ONE benchmark', 0, 0, 46, C.gold, C.ink)));
  textAt('7/21 = 1/3', 960, 300, t, wt('strat4', /third/i), 56, C.accent, 900);
  textAt('bottom > 3 × top  →  less than 1/3      bottom < 3 × top  →  more than 1/3', 960, 420, t, wt('strat5', /top/i), 30, C.ink, 900);
}
function solution(t) {
  const x0 = 120, x1 = 900, y = 640, lo = .2, hi = .45, kL = prog(t, T('s1'), .4);
  nline(x0, x1, y, lo, hi, kL, [[.25, '1/4'], [1 / 3, '1/3'], [.4, '2/5']]);
  textAt('5/19:  3 × 5 = 15 < 19', 510, 280, t, wt('s1', /fifteen/i), 36, C.ink, 900);
  textAt('7/21:  3 × 7 = 21', 510, 360, t, wt('s2', /twenty/i, 1), 36, C.ink, 900);
  textAt('9/23:  3 × 9 = 27 > 23', 510, 440, t, wt('s3', /seven/i), 36, C.ink, 900);
  fdot(x0, x1, y, lo, hi, 5 / 19, '5/19', C.bad, prog(t, wt('s1', /less/i), .3));
  fdot(x0, x1, y, lo, hi, 1 / 3, '7/21', C.accent, prog(t, wt('s2', /exactly/i), .3));
  fdot(x0, x1, y, lo, hi, 9 / 23, '9/23', C.good, prog(t, wt('s3', /more/i), .3));
  pillAt('5/19 < 7/21 < 9/23', 510, 780, t, wt('s4', /Answer/i), 40, C.good, '#fff');
}
function sCheck(t) {
  const x0 = 120, x1 = 900, y = 560, lo = .2, hi = .45;
  nline(x0, x1, y, lo, hi, prog(t, T('chk1'), .4), [[.2, '0.20'], [.25, '0.25'], [.3, '0.30'], [.35, '0.35'], [.4, '0.40'], [.45, '0.45']]);
  fdot(x0, x1, y, lo, hi, 5 / 19, '≈ 0.26', C.bad, prog(t, wt('chk1', /six/i), .3));
  fdot(x0, x1, y, lo, hi, 1 / 3, '≈ 0.33', C.accent, prog(t, wt('chk2', /three/i, 1), .3));
  fdot(x0, x1, y, lo, hi, 9 / 23, '≈ 0.39', C.good, prog(t, wt('chk2', /nine/i, 1), .3));
  pillAt('same order  ✓', 510, 720, t, wt('chk3', /checks/i), 42, C.good, '#fff');
}
function yourTurn(t) {
  [['6/13', 290], ['7/14', 510], ['9/17', 730]].forEach(([s, x], i) => frc(s, x, 330, prog(t, wt('try', /order/i) + i * .4, .4)));
  const x0 = 140, x1 = 880, y = 580, lo = .4, hi = .6, kL = prog(t, wt('ans1', /half/i), .4);
  nline(x0, x1, y, lo, hi, kL, [[.5, '1/2']]);
  fdot(x0, x1, y, lo, hi, 6 / 13, '6/13', C.bad, prog(t, wt('ans1', /less/i), .3));
  fdot(x0, x1, y, lo, hi, .5, '7/14', C.accent, prog(t, wt('ans1', /exactly/i), .3));
  fdot(x0, x1, y, lo, hi, 9 / 17, '9/17', C.good, prog(t, wt('ans2', /more/i), .3));
  pillAt('6/13 < 7/14 < 9/17', 510, 740, t, wt('ans2', /order/i), 38, C.good, '#fff');
}
const DRAW = { hook: challenge, strat1: strategy, s1: solution, chk1: sCheck, try: yourTurn };
""")

# ---------------------------------------------------------------- 39  2014 #24
def _maxmed(n, c):
    best, k = Fr(0), n // 2
    for a in range(1, c):
        for b in range(a, c):
            if (k - 1) + a + b * (n - k) <= c: best = max(best, Fr(a + b, 2))
    return best
check((_maxmed(100, 252), 49 + 3 + 50 * 4, _maxmed(10, 39), 4 + 5 + 5 * 6), (Fr(7, 2), 252, Fr(11, 2), 39))   # (C)
video(id="amc-39", slug="soda-cans-biggest-median", year=2014, num=24, answer="C",
  title="252 Cans, 100 Customers: the Biggest Median", idea="Starve the bottom, waste nothing at the top",
  big="the median of 100 numbers is the average of the 50th and 51st. Give the first 49 customers 1 can each (49 cans), leaving 203 for 51 customers. All 51 at 4 would need 204, so the 50th gets 3 and the rest get 4: median (3 + 4)/2 = 3.5.",
  tags=["statistics", "median", "optimization", "averages", "data", "problem solving"],
  lines=[("hook", "A store sold two hundred fifty two cans to one hundred customers. How big can the median be?"),
         ("q1", "This one is from the twenty fourteen A M C eight. A store sold two hundred fifty two cans of soda to one hundred customers."),
         ("q2", "Every customer bought at least one can."),
         ("q3", "What is the largest possible median number of cans per customer? Look at the five choices on screen."),
         ("strat1", "Now, before we calculate anything, let's think. What makes this problem hard?"),
         ("strat2", "There are countless ways to split up the cans. We can't try them all."),
         ("strat3", "So let's change the question. Line the customers up from fewest cans to most. The median lives in the middle."),
         ("strat4", "With one hundred customers, the median is the average of the fiftieth and fifty first customers."),
         ("strat5", "To push the middle up, give the bottom as little as possible, and don't waste cans at the top."),
         ("s1", "Okay, step one. The first forty nine customers buy just one can each. That uses forty nine cans."),
         ("s2", "That leaves two hundred three cans for the last fifty one customers."),
         ("s3", "Next, step two. If all fifty one bought four, that's two hundred four cans. One too many!"),
         ("s4", "So the fiftieth customer buys three, and the other fifty buy four. That's exactly two hundred three."),
         ("s5", "Then, step three. The median is the average of three and four, which is three point five. Answer C."),
         ("chk1", "Now, let's check the total. Forty nine customers buy one, one buys three, and fifty buy four."),
         ("chk2", "Now, forty nine plus three plus two hundred is two hundred fifty two. Every can is counted."),
         ("chk3", "Could the median be four? Then the last fifty one need two hundred four cans. Not enough. It checks out!"),
         ("m1", "A common mistake: dividing the cans by the customers. That's the mean, about two and a half, not the biggest median."),
         ("m2", "Another trap: giving the top customers lots of cans. Extra cans above the median are wasted."),
         ("try", "Now, your turn. Ten customers buy thirty nine cans, and everyone buys at least one."),
         ("try2", "Now, what is the largest possible median?"),
         ("pause", "Pause the video now and try it yourself!"),
         ("ans1", "Okay, the first four buy one each. That leaves thirty five cans for the last six."),
         ("ans2", "So, give the fifth customer five, and the last five customers six each. The median is five point five."),
         ("recap", "Let's recap. To make the middle as big as possible, starve the bottom and waste nothing at the top."),
         ("recap2", "Now, remember: with an even count, the median is the average of the two middle values."),
         ("cta", CTA_LINE)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[
              dict(at="hook", word="median", kind="note", text="252 cans, 100 customers: biggest median?"),
              dict(at="q1", word="customers", kind="bullet", text="252 cans sold to 100 customers"),
              dict(at="q2", word="least", kind="bullet", text="Everyone buys at least 1"),
              dict(at="q3", word="choices", kind="note", text="(A) 2.5  (B) 3.0  (C) 3.5  (D) 4.0  (E) 4.5")]),
          dict(from_="strat1", section="STRATEGY", head="Starve the bottom, waste nothing at the top.", wide=True, items=[
              dict(at="strat2", kind="warn", text="✗ Too many ways to split the cans"),
              dict(at="strat4", word="average", kind="good", text="Median = average of the 50th and 51st"),
              dict(at="strat5", word="waste", kind="good", text="Bottom: as little as possible. Top: no extras")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Build the line of customers", items=[
              dict(at="s1", word="cans", text="First 49 buy 1 each: 49 cans"),
              dict(at="s2", word="three", text="203 cans left for 51 customers"),
              dict(at="s3", word="many", text="51 × 4 = 204: one too many"),
              dict(at="s4", word="exactly", text="50th buys 3, the last 50 buy 4"),
              dict(at="s5", word="Answer", kind="answer", text="(C) (3 + 4)/2 = 3.5")]),
          dict(from_="chk1", section="CHECK ANOTHER WAY", head="Check the total, and try 4", items=[
              dict(at="chk2", word="counted", text="49 + 3 + 200 = 252"),
              dict(at="chk3", word="checks", kind="good", text="Median 4 would need 204 > 203  ✓")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[
              dict(at="m1", word="mean", kind="warn", text="✗ 252 ÷ 100 is the mean, not the median"),
              dict(at="m2", word="wasted", kind="warn", text="✗ Extra cans at the top are wasted")]),
          dict(from_="try", section="YOUR TURN", pause=True, items=[
              dict(at="try", word="least", kind="bullet", text="10 customers, 39 cans, at least 1 each"),
              dict(at="try2", word="median", kind="bullet", text="Biggest median?"),
              dict(at="ans1", word="five", text="First 4 buy 1: 35 left for 6"),
              dict(at="ans2", word="point", kind="answer", text="5, 6, 6, 6, 6, 6 → median 5.5")]),
          dict(from_="recap", section="RECAP", items=[
              dict(at="recap", word="starve", kind="good", text="Biggest median? Starve the bottom."),
              dict(at="recap", word="waste", kind="note", text="Waste nothing at the top."),
              dict(at="recap2", word="average", kind="note", text="Even count: average the two middle values.")])],
  sfx=[("strat3", "middle", "pop"), ("strat5", "waste", "whoosh")],
  js=r"""
function bars(x0, yb, vals, w, gap, unit, k, colf, hi = -1) { if (k <= 0) return; vals.forEach((v, i) => A(prog(k, i / vals.length * .6, .4), () => { const h = v * unit; rr(x0 + i * (w + gap), yb - h, w, h, Math.min(3, w / 2)); ctx.fillStyle = colf(i, v); ctx.fill(); })); }
const ARR = (n1, v1, n2, v2, n3, v3) => [...Array(n1).fill(v1), ...Array(n2).fill(v2), ...Array(n3).fill(v3)];
function challenge(t) {
  textAt('252 cans  →  100 customers', 510, 300, t, wt('q1', /customers/i), 44, C.ink, 900);
  textAt('each buys at least 1 can', 510, 380, t, wt('q2', /least/i), 34, C.accent, 900);
  pillAt('biggest possible median?', 510, 520, t, wt('q3', /largest/i), 40, C.bad, '#fff');
}
function strategy(t) {
  A(win(t, T('strat2'), T('strat3') + .3, .3, .4), () => { text('so many ways to split 252 cans…', 960, 320, 54, C.bad, 900); });
  A(win(t, wt('strat3', /middle/i) - .3, T('strat4') + .2, .3, .3), () => S(960, 330, pop(t, wt('strat3', /middle/i) - .3), () => pill('Line them up: the median lives in the middle', 0, 0, 44, C.gold, C.ink)));
  const v = ARR(49, 1, 2, 3, 49, 4);
  bars(560, 470, v, 6, 2, 40, prog(t, T('strat4'), .6), i => (i === 49 || i === 50) ? C.bad : '#cdbbe9');
  textAt('50th & 51st', 960, 290, t, wt('strat4', /fiftieth/i), 30, C.bad, 900);
}
function solution(t) {
  const k1 = prog(t, wt('s1', /one/i), .6), k2 = prog(t, wt('s4', /three/i), .4);
  const v = ARR(49, 1, 1, k2 > 0 ? 3 : 0, 50, k2 > 0 ? 4 : 0);
  bars(110, 545, v, 6, 2, 42, k1, (i, val) => i < 49 ? C.soft : i === 49 ? C.bad : i === 50 ? C.bad : C.accent);
  textAt('49 × 1 = 49 cans', 300, 600, t, wt('s1', /cans/i), 28, C.ink, 900);
  textAt('252 − 49 = 203 for 51 people', 510, 262, t, wt('s2', /three/i), 34, C.ink, 900);
  textAt('51 × 4 = 204: one too many', 510, 318, t, wt('s3', /many/i), 34, C.bad, 900);
  textAt('3 + 50 × 4 = 203', 700, 600, t, wt('s4', /exactly/i), 28, C.ink, 900);
  pillAt('median = (3 + 4)/2 = 3.5', 510, 720, t, wt('s5', /point/i), 40, C.good, '#fff');
}
function sCheck(t) {
  textAt('49 × 1  +  1 × 3  +  50 × 4', 510, 290, t, wt('chk1', /fifty/i), 40, C.ink, 900);
  textAt('49 + 3 + 200 = 252', 510, 380, t, wt('chk2', /counted/i), 42, C.accent, 900);
  textAt('median 4?  51 × 4 = 204 > 203', 510, 490, t, wt('chk3', /four/i, 1), 36, C.bad, 900);
  pillAt('3.5 is the biggest  ✓', 510, 620, t, wt('chk3', /checks/i), 42, C.good, '#fff');
}
function yourTurn(t) {
  const k1 = prog(t, wt('ans1', /four/i), .5), k2 = prog(t, wt('ans2', /fifth/i), .5);
  const v = [1, 1, 1, 1, k2 > 0 ? 5 : 0, ...Array(5).fill(k2 > 0 ? 6 : 0)];
  bars(260, 560, v, 46, 10, 40, k1, (i) => (i === 4 || i === 5) ? C.bad : i < 4 ? C.soft : C.accent);
  textAt('10 customers, 39 cans', 510, 250, t, wt('try', /customers/i), 32, C.ink, 900);
  pillAt('median 5.5', 510, 680, t, wt('ans2', /point/i), 44, C.good, '#fff');
}
const DRAW = { hook: challenge, strat1: strategy, s1: solution, chk1: sCheck, try: yourTurn };
""")

# ---------------------------------------------------------------- 40  2018 #18
def _nd(n): return sum(1 for d in range(1, n + 1) if n % d == 0)
check((_nd(23232), 2 ** 6 * 3 * 11 ** 2, _nd(1584), 2 ** 4 * 3 ** 2 * 11, _nd(12)), (42, 23232, 30, 1584, 6))   # (E)
video(id="amc-40", slug="factors-of-23232", year=2018, num=18, answer="E",
  title="How Many Factors Does 23,232 Have?", idea="Prime factorize, then count choices",
  big="23,232 = 2⁶ × 3 × 11². A factor picks 0–6 twos (7 choices), 0–1 threes (2 choices) and 0–2 elevens (3 choices): 7 × 2 × 3 = 42 factors.",
  tags=["number theory", "factors", "prime factorization", "divisors", "counting", "problem solving"],
  lines=[("hook", "How many positive factors does twenty three thousand, two hundred thirty two have? Listing them would take forever."),
         ("q1", "This one is from the twenty eighteen A M C eight. We want to count the factors of one number."),
         ("q2", "The number is twenty three thousand, two hundred thirty two."),
         ("q3", "How many positive factors does it have? The choices are nine, twelve, twenty eight, thirty six, or forty two."),
         ("strat1", "Now, before we calculate anything, let's think. What makes this problem hard?"),
         ("strat2", "Listing factors one by one is slow, and it's easy to miss some."),
         ("strat3", "So let's change the question. Break the number into primes. Every factor is just a choice of how many of each prime."),
         ("strat4", "Now, for each prime, choose how many copies to use, from zero up to all of them."),
         ("strat5", "Multiply the number of choices for each prime. That's the number of factors."),
         ("s1", "Okay, step one. The number is even. Halve it six times, and we reach three sixty three."),
         ("s2", "Next, step two. Three sixty three is three times one twenty one, and one twenty one is eleven squared."),
         ("s3", "So the number is two to the sixth, times three, times eleven squared."),
         ("s4", "Then, step three. Choices for two: seven. Choices for three: two. Choices for eleven: three."),
         ("s5", "Seven times two times three is forty two factors. Answer E."),
         ("chk1", "Now, let's check the method on a small number, twelve."),
         ("chk2", "Twelve is two squared times three. That's three choices times two choices, which is six."),
         ("chk3", "The factors of twelve are one, two, three, four, six, and twelve. Six of them! It checks out."),
         ("m1", "A common mistake: multiplying the exponents, six times one times two. That gives twelve, answer B."),
         ("m2", "Another trap: forgetting the zero choice. Using none of a prime counts too, so add one to each exponent."),
         ("try", "Now, your turn. How many positive factors does fifteen hundred eighty four have?"),
         ("try2", "Now, start by breaking it into primes."),
         ("pause", "Pause the video now and try it yourself!"),
         ("ans1", "Okay, fifteen eighty four is two to the fourth, times three squared, times eleven."),
         ("ans2", "So, the count is five times three times two, which is thirty factors."),
         ("recap", "Let's recap. To count factors, break the number into primes. Add one to each exponent, then multiply."),
         ("recap2", "Now, remember the plus one is for choosing zero copies of a prime."),
         ("cta", CTA_LINE)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[
              dict(at="hook", word="forever", kind="note", text="How many positive factors does 23,232 have?"),
              dict(at="q2", word="thirty", kind="bullet", text="The number: 23,232"),
              dict(at="q3", word="choices", kind="note", text="(A) 9  (B) 12  (C) 28  (D) 36  (E) 42")]),
          dict(from_="strat1", section="STRATEGY", head="Prime factorize, then count choices.", wide=True, items=[
              dict(at="strat2", kind="warn", text="✗ Listing factors: slow, easy to miss some"),
              dict(at="strat4", word="zero", kind="good", text="Each prime: choose 0 up to all copies"),
              dict(at="strat5", word="Multiply", kind="good", text="Multiply the numbers of choices")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Primes, then choices", items=[
              dict(at="s1", word="sixty", text="23,232 ÷ 2⁶ = 363"),
              dict(at="s2", word="squared", text="363 = 3 × 121 = 3 × 11²"),
              dict(at="s3", word="squared", text="23,232 = 2⁶ × 3 × 11²"),
              dict(at="s4", word="eleven", text="Choices: 7, 2, 3"),
              dict(at="s5", word="Answer", kind="answer", text="(E) 7 × 2 × 3 = 42")]),
          dict(from_="chk1", section="CHECK ANOTHER WAY", head="Test the method on 12", items=[
              dict(at="chk2", word="six", text="12 = 2² × 3 → 3 × 2 = 6"),
              dict(at="chk3", word="checks", kind="good", text="1, 2, 3, 4, 6, 12: six  ✓")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[
              dict(at="m1", word="exponents", kind="warn", text="✗ 6 × 1 × 2 = 12: answer (B)"),
              dict(at="m2", word="zero", kind="warn", text="✗ Forgot the zero choice: add 1 to each exponent")]),
          dict(from_="try", section="YOUR TURN", pause=True, items=[
              dict(at="try", word="factors", kind="bullet", text="How many positive factors does 1584 have?"),
              dict(at="try2", word="primes", kind="bullet", text="Start with primes"),
              dict(at="ans1", word="eleven", text="1584 = 2⁴ × 3² × 11"),
              dict(at="ans2", word="thirty", kind="answer", text="5 × 3 × 2 = 30")]),
          dict(from_="recap", section="RECAP", items=[
              dict(at="recap", word="primes", kind="good", text="Count factors: break into primes."),
              dict(at="recap", word="multiply", kind="note", text="Add 1 to each exponent, then multiply."),
              dict(at="recap2", word="zero", kind="note", text="The +1 is for choosing zero copies.")])],
  sfx=[("strat3", "primes", "pop"), ("strat5", "Multiply", "whoosh")],
  js=r"""
function chip(s, x, y, k, col = C.accent, size = 30) { if (k <= 0) return; A(k, () => S(x, y, backOut(clamp(k)), () => { const w = tw(s, size, 900) + 30; rr(-w / 2, -28, w, 56, 14); ctx.fillStyle = col; ctx.fill(); text(s, 0, 2, size, '#fff', 900); })); }
function choiceRow(lab, opts, x, y, k, col) { if (k <= 0) return; A(k, () => { text(lab, x - 60, y, 30, C.ink, 900); }); opts.forEach((o, i) => chip(o, x + 30 + i * 74, y, prog(k, i / opts.length * .6, .4), col, 22)); }
function challenge(t) {
  textAt('23,232', 510, 330, t, wt('q2', /number/i), 90, C.ink, 900);
  pillAt('how many factors?', 510, 520, t, wt('q3', /factors/i), 40, C.bad, '#fff');
}
function strategy(t) {
  A(win(t, T('strat2'), T('strat3') + .3, .3, .4), () => { text('1, 2, 3, 4, 6, 8, 11, 12, …  slow!', 960, 320, 54, C.bad, 900); });
  A(win(t, wt('strat3', /primes/i) - .3, T('strat4') + .2, .3, .3), () => S(960, 330, pop(t, wt('strat3', /primes/i) - .3), () => pill('A factor = a choice of how many of each prime', 0, 0, 44, C.gold, C.ink)));
  choiceRow('2:', ['2⁰', '2¹', '2²', '…'], 760, 300, prog(t, wt('strat4', /zero/i), .5), C.accent);
  textAt('choices × choices × choices', 1300, 300, t, wt('strat5', /Multiply/i), 34, C.good, 900);
  textAt('= number of factors', 1300, 380, t, wt('strat5', /factors/i), 34, C.good, 900);
}
function solution(t) {
  textAt('23,232 ÷ 2 ÷ 2 ÷ 2 ÷ 2 ÷ 2 ÷ 2 = 363', 510, 260, t, wt('s1', /Halve/i), 32, C.ink, 900);
  textAt('363 = 3 × 121 = 3 × 11²', 510, 330, t, wt('s2', /squared/i), 34, C.ink, 900);
  textAt('23,232 = 2⁶ × 3 × 11²', 510, 410, t, wt('s3', /squared/i), 42, C.accent, 900);
  choiceRow('2:', ['0', '1', '2', '3', '4', '5', '6'], 260, 500, prog(t, wt('s4', /seven/i), .6), C.accent);
  choiceRow('3:', ['0', '1'], 260, 570, prog(t, wt('s4', /two/i, 1), .5), C.good);
  choiceRow('11:', ['0', '1', '2'], 260, 640, prog(t, wt('s4', /eleven/i), .5), '#e0524a');
  pillAt('7 × 2 × 3 = 42', 510, 760, t, wt('s5', /forty/i), 44, C.good, '#fff');
}
function sCheck(t) {
  textAt('12 = 2² × 3', 510, 280, t, wt('chk2', /squared/i), 44, C.ink, 900);
  textAt('(2 + 1) × (1 + 1) = 3 × 2 = 6', 510, 370, t, wt('chk2', /six/i), 38, C.accent, 900);
  ['1', '2', '3', '4', '6', '12'].forEach((s, i) => chip(s, 260 + i * 100, 480, prog(t, wt('chk3', /factors/i) + i * .3, .3), C.good, 30));
  pillAt('six factors  ✓', 510, 620, t, wt('chk3', /checks/i), 42, C.good, '#fff');
}
function yourTurn(t) {
  textAt('1584', 510, 300, t, wt('try', /factors/i), 80, C.ink, 900);
  textAt('1584 = 2⁴ × 3² × 11', 510, 450, t, wt('ans1', /eleven/i), 40, C.accent, 900);
  textAt('(4 + 1)(2 + 1)(1 + 1) = 5 × 3 × 2', 510, 540, t, wt('ans2', /times/i), 34, C.ink, 900);
  pillAt('30 factors', 510, 670, t, wt('ans2', /thirty/i), 46, C.good, '#fff');
}
const DRAW = { hook: challenge, strat1: strategy, s1: solution, chk1: sCheck, try: yourTurn };
""")

# ---------------------------------------------------------------- 41  2023 #18
def _fewest(r, l, target):
    best = None
    for b in range(0, r + 1):
        if (target + l * b) % r == 0:
            t = (target + l * b) // r + b; best = t if best is None else min(best, t)
    return best
check((_fewest(5, 3, 2023), (2023 + 12) // 5, _fewest(4, 3, 50), [b for b in range(4) if (50 + 3 * b) % 4 == 0][0]), (411, 407, 16, 2))   # (D)
video(id="amc-41", slug="grasshopper-five-right-three-left", year=2023, num=18, answer="D",
  title="Five Right or Three Left: Fewest Jumps to 2023", idea="Order doesn't matter: count each kind of jump",
  big="only the number of each jump matters: 5 × (right jumps) − 3 × (left jumps) = 2023. Use as few left jumps as possible: 2023 + 3L must be a multiple of 5, first at L = 4, giving 2035 = 5 × 407. Total 407 + 4 = 411.",
  tags=["number theory", "divisibility", "remainders", "equations", "counting", "problem solving"],
  lines=[("hook", "A grasshopper jumps five pads right or three pads left. What's the fewest jumps to go two thousand twenty three pads right?"),
         ("q1", "This one is from the twenty twenty three A M C eight. Greta Grasshopper sits on a long line of lily pads."),
         ("q2", "Each jump goes five pads to the right, or three pads to the left."),
         ("q3", "Now, what is the fewest jumps to reach the pad two thousand twenty three to the right? Look at the choices on screen."),
         ("strat1", "Now, before we calculate anything, let's think. What makes this problem hard?"),
         ("strat2", "Simulating the jumps one at a time would take hundreds of steps."),
         ("strat3", "So let's change the question. The order of the jumps doesn't matter. Only how many of each kind."),
         ("strat4", "Five times the right jumps, minus three times the left jumps, must equal two thousand twenty three."),
         ("strat5", "To use few jumps, make as few left jumps as possible."),
         ("s1", "Okay, step one. With no left jumps, the right jumps must cover two thousand twenty three. But that's not a multiple of five."),
         ("s2", "Next, step two. Each left jump adds three more pads that the right jumps must cover. Try one, two, three, four."),
         ("s3", "With four left jumps, the right jumps cover two thousand thirty five. That's four hundred seven jumps of five."),
         ("s4", "Then, step three. Four hundred seven plus four is four hundred eleven jumps. Answer D."),
         ("chk1", "Now, let's check. Four hundred seven jumps right is two thousand thirty five pads."),
         ("chk2", "Four jumps left is twelve pads back. Two thousand thirty five minus twelve is two thousand twenty three."),
         ("chk3", "And with one, two, or three left jumps, the total isn't a multiple of five. It checks out!"),
         ("m1", "A common mistake: dividing by five and rounding to four hundred five. Those jumps don't land exactly."),
         ("m2", "Another trap: pairing a right jump with a left jump to move two pads. That wastes hundreds of jumps."),
         ("try", "Now, your turn. A frog jumps four pads right or three pads left."),
         ("try2", "Now, what is the fewest jumps to land exactly fifty pads to the right?"),
         ("pause", "Pause the video now and try it yourself!"),
         ("ans1", "Okay, zero or one left jump doesn't work. With two left jumps, the right jumps must cover fifty six."),
         ("ans2", "So, that's fourteen right jumps plus two left jumps, which is sixteen jumps."),
         ("recap", "Let's recap. When order doesn't matter, just count each kind of move. Then use as few backward moves as possible."),
         ("recap2", "Now, the key test was divisibility. The right jumps had to cover a multiple of five."),
         ("cta", CTA_LINE)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[
              dict(at="hook", word="right", n=1, kind="note", text="+5 or −3 per jump: fewest jumps to +2023?"),
              dict(at="q1", word="pads", kind="bullet", text="A long line of lily pads"),
              dict(at="q2", word="left", kind="bullet", text="Each jump: 5 right or 3 left"),
              dict(at="q3", word="choices", kind="note", text="(A) 405  (B) 407  (C) 409  (D) 411  (E) 413")]),
          dict(from_="strat1", section="STRATEGY", head="Order doesn't matter: count each kind of jump.", wide=True, items=[
              dict(at="strat2", kind="warn", text="✗ Simulating hundreds of jumps"),
              dict(at="strat4", word="equal", kind="good", text="5 × right − 3 × left = 2023"),
              dict(at="strat5", word="few", n=1, kind="good", text="As few left jumps as possible")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Try 0, 1, 2, … left jumps", items=[
              dict(at="s1", word="multiple", text="0 left: 2023 is not a multiple of 5"),
              dict(at="s2", word="four", text="Each left jump adds 3: 2026, 2029, 2032, 2035"),
              dict(at="s3", word="seven", text="4 left: 2035 = 5 × 407"),
              dict(at="s4", word="Answer", kind="answer", text="(D) 407 + 4 = 411")]),
          dict(from_="chk1", section="CHECK ANOTHER WAY", head="Run the jumps", items=[
              dict(at="chk2", word="twenty", text="407 × 5 − 4 × 3 = 2035 − 12 = 2023"),
              dict(at="chk3", word="checks", kind="good", text="Fewer left jumps never land  ✓")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[
              dict(at="m1", word="rounding", kind="warn", text="✗ 2023 ÷ 5 ≈ 405 doesn't land exactly"),
              dict(at="m2", word="wastes", kind="warn", text="✗ Pairs of +5 −3 waste jumps")]),
          dict(from_="try", section="YOUR TURN", pause=True, items=[
              dict(at="try", word="left", kind="bullet", text="Jumps: 4 right or 3 left"),
              dict(at="try2", word="fifty", kind="bullet", text="Fewest jumps to +50?"),
              dict(at="ans1", word="six", text="2 left: 50 + 6 = 56 = 4 × 14"),
              dict(at="ans2", word="sixteen", kind="answer", text="14 + 2 = 16 jumps")]),
          dict(from_="recap", section="RECAP", items=[
              dict(at="recap", word="kind", kind="good", text="Order doesn't matter? Count each kind of move."),
              dict(at="recap", word="backward", kind="note", text="Use as few backward moves as possible."),
              dict(at="recap2", word="divisibility", kind="note", text="The key test: divisibility.")])],
  sfx=[("strat3", "order", "pop"), ("strat5", "few", "whoosh")],
  js=r"""
function pads(x0, x1, y, n, k) { A(k, () => { line([[x0 - 20, y], [x1 + 20, y]], 3, '#8cc6a6'); for (let i = 0; i <= n; i++) { const x = x0 + (x1 - x0) * i / n; ctx.beginPath(); ctx.ellipse(x, y, 18, 9, 0, 0, Math.PI * 2); ctx.fillStyle = '#5fbf7f'; ctx.fill(); } }); }
function hop(xa, xb, y, h, k, col) { if (k <= 0) return; const e = easeInOut(clamp(k)); ctx.save(); ctx.strokeStyle = col; ctx.lineWidth = 4; ctx.beginPath(); const N = 30;
  for (let i = 0; i <= N * e; i++) { const u = i / N, x = xa + (xb - xa) * u, yy = y - 4 * h * u * (1 - u); i ? ctx.lineTo(x, yy) : ctx.moveTo(x, yy); } ctx.stroke(); ctx.restore(); }
function challenge(t) {
  const x0 = 110, x1 = 910, y = 430, n = 16, px = i => x0 + (x1 - x0) * i / n;
  pads(x0, x1, y, n, prog(t, wt('q1', /pads/i), .4));
  A(prog(t, wt('q1', /Greta/i), .3), () => { circle(px(6), y - 26, 14, '#3a9b5c', '#fff', 3); text('G', px(6), y - 25, 16, '#fff', 900); });
  hop(px(6), px(11), y - 20, 50, prog(t, wt('q2', /right/i), .5), C.accent); textAt('+5', px(8.5), y - 90, t, wt('q2', /right/i), 28, C.accent, 900);
  hop(px(6), px(3), y - 20, 40, prog(t, wt('q2', /left/i), .5), C.bad); textAt('−3', px(4.5), y - 80, t, wt('q2', /left/i), 28, C.bad, 900);
  pillAt('fewest jumps to +2023?', 510, 600, t, wt('q3', /fewest/i), 40, C.bad, '#fff');
}
function strategy(t) {
  A(win(t, T('strat2'), T('strat3') + .3, .3, .4), () => { text('+5, +5, −3, +5, … hundreds of jumps', 960, 320, 50, C.bad, 900); });
  A(win(t, wt('strat3', /order/i) - .3, T('strat4') + .2, .3, .3), () => S(960, 330, pop(t, wt('strat3', /order/i) - .3), () => pill('Only HOW MANY of each jump matters', 0, 0, 50, C.gold, C.ink)));
  textAt('5 × (right) − 3 × (left) = 2023', 960, 320, t, wt('strat4', /equal/i), 50, C.ink, 900);
  textAt('fewest left jumps', 960, 420, t, wt('strat5', /few/i, 1), 38, C.good, 900);
}
function solution(t) {
  const rows = [['0 left', '2023', '✗'], ['1 left', '2026', '✗'], ['2 left', '2029', '✗'], ['3 left', '2032', '✗'], ['4 left', '2035 = 5 × 407', '✓']];
  const ts = [wt('s1', /multiple/i), wt('s2', /one/i), wt('s2', /two/i), wt('s2', /three/i), wt('s3', /thirty/i)];
  A(prog(t, T('s1'), .3), () => { text('left jumps', 250, 250, 26, C.muted, 900); text('right jumps cover', 560, 250, 26, C.muted, 900); });
  rows.forEach(([a, b, c], i) => A(prog(t, ts[i] - .2, .3), () => { const y = 310 + i * 66, ok = c === '✓'; text(a, 250, y, 32, C.ink, 900); text(b, 560, y, 32, ok ? C.good : C.ink, 900); text(c, 820, y, 34, ok ? C.good : C.bad, 900); }));
  pillAt('407 + 4 = 411 jumps', 510, 720, t, wt('s4', /eleven/i), 42, C.good, '#fff');
}
function sCheck(t) {
  textAt('407 × 5 = 2035', 510, 290, t, wt('chk1', /thirty/i), 44, C.ink, 900);
  textAt('4 × 3 = 12 back', 510, 370, t, wt('chk2', /twelve/i), 40, C.bad, 900);
  textAt('2035 − 12 = 2023', 510, 450, t, wt('chk2', /twenty/i), 44, C.accent, 900);
  pillAt('lands exactly  ✓', 510, 590, t, wt('chk3', /checks/i), 42, C.good, '#fff');
}
function yourTurn(t) {
  textAt('+4 or −3 per jump, reach +50', 510, 260, t, wt('try2', /fifty/i), 34, C.ink, 900);
  [['0 left', '50', '✗'], ['1 left', '53', '✗'], ['2 left', '56 = 4 × 14', '✓']].forEach(([a, b, c], i) => A(prog(t, wt('ans1', i < 2 ? /left/i : /two/i) - .2 + i * .3, .3), () => { const y = 360 + i * 66, ok = c === '✓'; text(a, 270, y, 32, C.ink, 900); text(b, 560, y, 32, ok ? C.good : C.ink, 900); text(c, 800, y, 34, ok ? C.good : C.bad, 900); }));
  pillAt('14 + 2 = 16 jumps', 510, 640, t, wt('ans2', /sixteen/i), 44, C.good, '#fff');
}
const DRAW = { hook: challenge, strat1: strategy, s1: solution, chk1: sCheck, try: yourTurn };
""")

# ---------------------------------------------------------------- 42  2010 #21
def _hui(N):
    r = Fr(N); r -= r / 5 + 12; r -= r / 4 + 15; r -= r / 3 + 18; return r
def _mia(N):
    r = Fr(N); r -= r / 2 + 5; r -= r / 2 + 5; return r
check(([N for N in range(1, 600) if _hui(N) == 62], [N for N in range(1, 300) if _mia(N) == 10]), ([240], [70]))   # (C)
video(id="amc-42", slug="hui-reads-a-book-backwards", year=2010, num=21, answer="C",
  title="Hui's Four Days of Reading: Work Backwards", idea="Start at the end and undo each step",
  big="start from the 62 pages left and undo each day, plus part first. Day 3: 62 + 18 = 80 is 2/3, so 120. Day 2: 120 + 15 = 135 is 3/4, so 180. Day 1: 180 + 12 = 192 is 4/5, so 240 pages.",
  tags=["fractions", "working backwards", "word problems", "inverse operations", "reasoning", "problem solving"],
  lines=[("hook", "Hui reads a book over four days, with a strange rule each day. How many pages does the book have?"),
         ("q1", "This one is from the twenty ten A M C eight. On day one, Hui reads one fifth of the pages, plus twelve more."),
         ("q2", "On day two, she reads one fourth of what's left, plus fifteen. On day three, one third of what's left, plus eighteen."),
         ("q3", "Then sixty two pages are left for day four. How many pages are in the book? Look at the choices on screen."),
         ("strat1", "Now, before we calculate anything, let's think. What makes this problem hard?"),
         ("strat2", "Going forward, every step depends on a number we don't know yet. The fractions pile up."),
         ("strat3", "So let's change the question. Start at the end, where we know the number, and work backwards."),
         ("strat4", "Each day, undo the plus part first, then undo the fraction."),
         ("strat5", "If she reads one third, two thirds is left. So we can grow the pages back, one day at a time."),
         ("s1", "Okay, step one. Undo day three. Sixty two plus eighteen is eighty, and that's two thirds of the pages she had."),
         ("s2", "So before day three, she had one hundred twenty pages."),
         ("s3", "Next, step two. Undo day two. One twenty plus fifteen is one thirty five, which is three fourths. So she had one eighty."),
         ("s4", "Then, step three. Undo day one. One eighty plus twelve is one ninety two, which is four fifths of the book."),
         ("s5", "So the book has two hundred forty pages. Answer C."),
         ("chk1", "Now, let's check going forward. Day one: one fifth of two forty is forty eight, plus twelve is sixty. One eighty left."),
         ("chk2", "Day two: forty five plus fifteen is sixty, leaving one twenty. Day three: forty plus eighteen is fifty eight."),
         ("chk3", "One twenty minus fifty eight is sixty two. It checks out!"),
         ("m1", "A common mistake: undoing the fraction before the plus part. That undoes the steps in the wrong order."),
         ("m2", "Another trap: taking each fraction of the whole book. Each day's fraction is of what's left."),
         ("try", "Now, your turn. On day one, Mia reads half her book plus five pages."),
         ("try2", "Now, on day two she reads half of what's left plus five, and ten pages remain. How long is the book?"),
         ("pause", "Pause the video now and try it yourself!"),
         ("ans1", "Okay, undo day two. Ten plus five is fifteen, which is half. So she had thirty."),
         ("ans2", "So, undo day one. Thirty plus five is thirty five, which is half. The book has seventy pages."),
         ("recap", "Let's recap. When you know the end, work backwards. Undo the last step first."),
         ("recap2", "Now, when you undo a step, undo the plus part first, then the fraction."),
         ("cta", CTA_LINE)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[
              dict(at="hook", word="pages", kind="note", text="Four days of reading: how many pages?"),
              dict(at="q1", word="twelve", kind="bullet", text="Day 1: 1/5 of the pages + 12"),
              dict(at="q2", word="fifteen", kind="bullet", text="Day 2: 1/4 of the rest + 15"),
              dict(at="q2", word="eighteen", kind="bullet", text="Day 3: 1/3 of the rest + 18"),
              dict(at="q3", word="sixty", kind="bullet", text="62 pages left for day 4"),
              dict(at="q3", word="choices", kind="note", text="(A) 120  (B) 180  (C) 240  (D) 300  (E) 360")]),
          dict(from_="strat1", section="STRATEGY", head="Start at the end and undo each step.", wide=True, items=[
              dict(at="strat2", kind="warn", text="✗ Forward: every step uses an unknown"),
              dict(at="strat3", word="backwards", kind="good", text="Start from the 62 pages and go backwards"),
              dict(at="strat4", word="fraction", kind="good", text="Undo the plus part, then the fraction")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Undo days 3, 2, 1", items=[
              dict(at="s1", word="thirds", text="Day 3: 62 + 18 = 80 = 2/3"),
              dict(at="s2", word="twenty", text="Before day 3: 120"),
              dict(at="s3", word="eighty", text="Day 2: 120 + 15 = 135 = 3/4 → 180"),
              dict(at="s4", word="fifths", text="Day 1: 180 + 12 = 192 = 4/5"),
              dict(at="s5", word="Answer", kind="answer", text="(C) 240 pages")]),
          dict(from_="chk1", section="CHECK ANOTHER WAY", head="Go forward from 240", items=[
              dict(at="chk1", word="left", text="Day 1: 48 + 12 = 60, 180 left"),
              dict(at="chk2", word="eight", text="Day 2: 60, 120 left.  Day 3: 58"),
              dict(at="chk3", word="checks", kind="good", text="120 − 58 = 62  ✓")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[
              dict(at="m1", word="order", kind="warn", text="✗ Undoing the fraction first"),
              dict(at="m2", word="left", kind="warn", text="✗ Fractions of the whole book, not of what's left")]),
          dict(from_="try", section="YOUR TURN", pause=True, items=[
              dict(at="try", word="five", kind="bullet", text="Day 1: half the book + 5"),
              dict(at="try2", word="remain", kind="bullet", text="Day 2: half the rest + 5, then 10 remain"),
              dict(at="ans1", word="thirty", text="10 + 5 = 15 is half → 30"),
              dict(at="ans2", word="seventy", kind="answer", text="30 + 5 = 35 is half → 70 pages")]),
          dict(from_="recap", section="RECAP", items=[
              dict(at="recap", word="backwards", kind="good", text="Know the end? Work backwards."),
              dict(at="recap2", word="fraction", kind="note", text="Undo the plus part first, then the fraction.")])],
  sfx=[("strat3", "backwards", "pop"), ("strat4", "undo", "whoosh")],
  js=r"""
function pageBar(x, y, w, val, max, col, lab, k) { if (k <= 0) return; A(k, () => { const ww = w * val / max * easeOut(clamp(k)); rr(x, y - 22, ww, 44, 10); ctx.fillStyle = col; ctx.fill(); text(lab, x - 70, y, 26, C.ink, 900); text(String(val), x + ww + 40, y, 26, col, 900); }); }
function arrowL(x1, x2, y, k, lab) { if (k <= 0) return; A(k, () => { seg([x1, y], [x2, y], clamp(k), 4, C.accent); poly([[x2, y], [x2 + 14, y - 9], [x2 + 14, y + 9]], C.accent, null, 0); text(lab, (x1 + x2) / 2, y - 22, 22, C.accent, 900); }); }
function challenge(t) {
  [['day 1', '1/5 + 12', wt('q1', /twelve/i)], ['day 2', '1/4 of rest + 15', wt('q2', /fifteen/i)], ['day 3', '1/3 of rest + 18', wt('q2', /eighteen/i)], ['day 4', '62 pages', wt('q3', /sixty/i)]].forEach(([d, s, t0], i) =>
    A(prog(t, t0 - .2, .4), () => { const y = 270 + i * 80; rr(130, y - 30, 760, 60, 14); ctx.fillStyle = i === 3 ? '#fff4c9' : '#f1edf7'; ctx.fill(); text(d, 220, y, 28, C.accent, 900); text(s, 560, y, 30, C.ink, 900); }));
  pillAt('how many pages?', 510, 640, t, wt('q3', /pages/i, 1), 38, C.bad, '#fff');
}
function strategy(t) {
  A(win(t, T('strat2'), T('strat3') + .3, .3, .4), () => { text('? → ? → ? → 62', 960, 320, 64, C.bad, 900); });
  A(win(t, wt('strat3', /backwards/i) - .3, T('strat4') + .2, .3, .3), () => S(960, 330, pop(t, wt('strat3', /backwards/i) - .3), () => pill('Start at the end: work backwards', 0, 0, 52, C.gold, C.ink)));
  textAt('undo + 18,  then undo × 2/3', 960, 300, t, wt('strat4', /fraction/i), 44, C.ink, 900);
  textAt('62  ←  120  ←  180  ←  ?', 960, 410, t, wt('strat5', /back/i), 48, C.accent, 900);
}
function solution(t) {
  const W = 560, X = 260, M = 260;
  pageBar(X, 290, W, 62, M, C.soft, 'end', prog(t, T('s1'), .4));
  pageBar(X, 380, W, 120, M, '#cdbbe9', 'day 3', prog(t, wt('s2', /twenty/i), .5));
  pageBar(X, 470, W, 180, M, '#a98ae0', 'day 2', prog(t, wt('s3', /eighty/i), .5));
  pageBar(X, 560, W, 240, M, C.accent, 'start', prog(t, wt('s5', /forty/i), .5));
  textAt('62 + 18 = 80 = 2/3', 700, 335, t, wt('s1', /eighty/i), 22, C.ink, 900);
  textAt('120 + 15 = 135 = 3/4', 700, 425, t, wt('s3', /thirty/i), 22, C.ink, 900);
  textAt('180 + 12 = 192 = 4/5', 700, 515, t, wt('s4', /ninety/i), 22, C.ink, 900);
  pillAt('240 pages', 510, 690, t, wt('s5', /Answer/i), 46, C.good, '#fff');
}
function sCheck(t) {
  textAt('240 − (48 + 12) = 180', 510, 300, t, wt('chk1', /sixty/i), 40, C.ink, 900);
  textAt('180 − (45 + 15) = 120', 510, 390, t, wt('chk2', /twenty/i), 40, C.ink, 900);
  textAt('120 − (40 + 18) = 62', 510, 480, t, wt('chk3', /sixty/i), 40, C.accent, 900);
  pillAt('62 pages left  ✓', 510, 620, t, wt('chk3', /checks/i), 42, C.good, '#fff');
}
function yourTurn(t) {
  textAt('half + 5,  half of rest + 5,  10 left', 510, 260, t, wt('try2', /remain/i), 30, C.ink, 900);
  textAt('10 + 5 = 15 = ½  →  30', 510, 400, t, wt('ans1', /thirty/i), 38, C.ink, 900);
  textAt('30 + 5 = 35 = ½  →  70', 510, 490, t, wt('ans2', /seventy/i), 38, C.accent, 900);
  pillAt('70 pages', 510, 630, t, wt('ans2', /seventy/i), 46, C.good, '#fff');
}
const DRAW = { hook: challenge, strat1: strategy, s1: solution, chk1: sCheck, try: yourTurn };
""")

# ---------------------------------------------------------------- 43  2013 #16
def _ratmin(a, b, c, d):
    for e in range(1, 400):
        if (e * b) % a == 0 and (e * d) % c == 0: return e + e * b // a + e * d // c
check((_ratmin(5, 3, 8, 5), _ratmin(3, 2, 4, 3)), (89, 29))   # (E)
video(id="amc-43", slug="three-grades-two-ratios", year=2013, num=16, answer="E",
  title="Two Ratios, Three Grades: the Smallest Group", idea="Make the shared part match",
  big="8th : 6th = 5 : 3 and 8th : 7th = 8 : 5 share the 8th graders. Make that part the same: LCM(5, 8) = 40. Then 40 : 24 and 40 : 25, so the smallest group is 40 + 24 + 25 = 89.",
  tags=["ratios", "least common multiple", "proportions", "word problems", "scaling", "problem solving"],
  lines=[("hook", "Eighth graders to sixth graders is five to three. Eighth to seventh is eight to five. What's the smallest group?"),
         ("q1", "This one is from the twenty thirteen A M C eight. Students from three grades join a community service project together."),
         ("q2", "Eighth graders to sixth graders is five to three. Eighth graders to seventh graders is eight to five."),
         ("q3", "What is the smallest number of students that could be in the project? Look at the choices on screen."),
         ("strat1", "Now, before we calculate anything, let's think. What makes this problem hard?"),
         ("strat2", "The two ratios use different numbers for the eighth graders. Five parts in one, and eight parts in the other."),
         ("strat3", "So let's change the question. Rewrite both ratios so the eighth graders match."),
         ("strat4", "The shared number must be a multiple of five and of eight. The smallest is forty."),
         ("strat5", "Scale each ratio so the eighth graders become forty. Then add all three grades."),
         ("s1", "Okay, step one. Five to three, times eight, is forty to twenty four."),
         ("s2", "Next, step two. Eight to five, times five, is forty to twenty five."),
         ("s3", "So there are forty eighth graders, twenty four sixth graders, and twenty five seventh graders."),
         ("s4", "Then, step three. Forty plus twenty four plus twenty five is eighty nine. Answer E."),
         ("chk1", "Now, let's check. Forty to twenty four simplifies to five to three. Good."),
         ("chk2", "Forty to twenty five simplifies to eight to five. Good again."),
         ("chk3", "And the eighth graders must be a multiple of both five and eight, so forty is the smallest. No smaller group works. It checks out!"),
         ("m1", "A common mistake: adding five plus three plus eight plus five. That counts the eighth graders twice."),
         ("m2", "Another trap: using five plus three plus five. The two fives don't stand for the same group size."),
         ("try", "Now, your turn. Cats to dogs is three to two, and cats to birds is four to three."),
         ("try2", "Now, what's the smallest possible total number of animals?"),
         ("pause", "Pause the video now and try it yourself!"),
         ("ans1", "Okay, make the cats match. Three and four both go into twelve. So it's twelve to eight, and twelve to nine."),
         ("ans2", "So, twelve plus eight plus nine is twenty nine animals."),
         ("recap", "Let's recap. When two ratios share a group, rewrite them so that group matches. Use the least common multiple."),
         ("recap2", "Now, after scaling, add all the parts to get the smallest total. Always double check by simplifying back."),
         ("cta", CTA_LINE)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[
              dict(at="hook", word="group", kind="note", text="8th : 6th = 5 : 3,  8th : 7th = 8 : 5"),
              dict(at="q2", word="three", kind="bullet", text="8th : 6th = 5 : 3"),
              dict(at="q2", word="seventh", kind="bullet", text="8th : 7th = 8 : 5"),
              dict(at="q3", word="choices", kind="note", text="(A) 16  (B) 40  (C) 55  (D) 79  (E) 89")]),
          dict(from_="strat1", section="STRATEGY", head="Make the shared part match.", wide=True, items=[
              dict(at="strat2", kind="warn", text="✗ 8th graders are 5 parts in one, 8 in the other"),
              dict(at="strat4", word="forty", kind="good", text="LCM(5, 8) = 40"),
              dict(at="strat5", word="add", kind="good", text="Scale both, then add all three grades")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Scale to 40 eighth graders", items=[
              dict(at="s1", word="four", text="5 : 3 = 40 : 24"),
              dict(at="s2", word="five", n=2, text="8 : 5 = 40 : 25"),
              dict(at="s4", word="Answer", kind="answer", text="(E) 40 + 24 + 25 = 89")]),
          dict(from_="chk1", section="CHECK ANOTHER WAY", head="Simplify back", items=[
              dict(at="chk1", word="Good", text="40 : 24 = 5 : 3"),
              dict(at="chk2", word="Good", text="40 : 25 = 8 : 5"),
              dict(at="chk3", word="checks", kind="good", text="8th graders: a multiple of 40  ✓")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[
              dict(at="m1", word="twice", kind="warn", text="✗ 5 + 3 + 8 + 5 counts 8th graders twice"),
              dict(at="m2", word="same", kind="warn", text="✗ 5 + 3 + 5: the parts are different sizes")]),
          dict(from_="try", section="YOUR TURN", pause=True, items=[
              dict(at="try", word="birds", kind="bullet", text="Cats : dogs = 3 : 2,  cats : birds = 4 : 3"),
              dict(at="try2", word="smallest", kind="bullet", text="Smallest total?"),
              dict(at="ans1", word="nine", text="12 : 8 and 12 : 9"),
              dict(at="ans2", word="twenty", kind="answer", text="12 + 8 + 9 = 29")]),
          dict(from_="recap", section="RECAP", items=[
              dict(at="recap", word="matches", kind="good", text="Ratios share a group? Make it match."),
              dict(at="recap", word="multiple", kind="note", text="Use the least common multiple."),
              dict(at="recap2", word="parts", kind="note", text="Then add all the parts.")])],
  sfx=[("strat3", "match", "pop"), ("strat4", "forty", "whoosh")],
  js=r"""
const G8 = '#8e5bd6', G6 = '#f5a623', G7 = '#2f9e5b';
function blocks(x, y, n, col, k, sz = 22, lab = '') { if (k <= 0) return; for (let i = 0; i < n; i++) A(prog(k, i / Math.max(n, 1) * .6, .4), () => { rr(x + i * (sz + 4), y - sz / 2, sz, sz, 5); ctx.fillStyle = col; ctx.fill(); }); if (lab) A(k, () => text(lab, x - 60, y, 24, col, 900)); }
function challenge(t) {
  blocks(300, 330, 5, G8, prog(t, wt('q2', /five/i), .5), 40, '8th'); blocks(300, 390, 3, G6, prog(t, wt('q2', /three/i), .5), 40, '6th');
  blocks(300, 490, 8, G8, prog(t, wt('q2', /eight/i, 1), .5), 40, '8th'); blocks(300, 550, 5, G7, prog(t, wt('q2', /five/i, 1), .5), 40, '7th');
  pillAt('smallest total?', 510, 680, t, wt('q3', /smallest/i), 38, C.bad, '#fff');
}
function strategy(t) {
  A(win(t, T('strat2'), T('strat3') + .3, .3, .4), () => { text('8th graders: 5 parts?  8 parts?', 960, 320, 54, C.bad, 900); });
  A(win(t, wt('strat3', /match/i) - .3, T('strat4') + .2, .3, .3), () => S(960, 330, pop(t, wt('strat3', /match/i) - .3), () => pill('Make the 8th graders match', 0, 0, 54, C.gold, C.ink)));
  textAt('multiples of 5:  5, 10, … 40      multiples of 8:  8, 16, … 40', 960, 300, t, wt('strat4', /multiple/i), 34, C.ink, 900);
  pillAt('8th graders = 40', 960, 420, t, wt('strat4', /forty/i), 42, C.good, '#fff');
}
function solution(t) {
  textAt('5 : 3  × 8  →  40 : 24', 510, 270, t, wt('s1', /forty/i), 38, C.ink, 900);
  textAt('8 : 5  × 5  →  40 : 25', 510, 340, t, wt('s2', /forty/i), 38, C.ink, 900);
  const k = prog(t, T('s3'), .6);
  blocks(200, 440, 40, G8, k, 12, '8th');
  blocks(200, 490, 24, G6, prog(t, wt('s3', /sixth/i), .6), 12, '6th'); blocks(200, 540, 25, G7, prog(t, wt('s3', /seventh/i), .6), 12, '7th');
  pillAt('40 + 24 + 25 = 89', 510, 680, t, wt('s4', /eighty/i), 42, C.good, '#fff');
}
function sCheck(t) {
  textAt('40 : 24  ÷ 8  =  5 : 3', 510, 300, t, wt('chk1', /simplifies/i), 42, C.ink, 900);
  textAt('40 : 25  ÷ 5  =  8 : 5', 510, 390, t, wt('chk2', /simplifies/i), 42, C.ink, 900);
  textAt('8th graders: 40, 80, 120, …', 510, 490, t, wt('chk3', /multiple/i), 36, C.accent, 900);
  pillAt('89 is the smallest  ✓', 510, 620, t, wt('chk3', /checks/i), 42, C.good, '#fff');
}
function yourTurn(t) {
  textAt('cats : dogs = 3 : 2      cats : birds = 4 : 3', 510, 270, t, wt('try', /birds/i), 32, C.ink, 900);
  textAt('LCM(3, 4) = 12', 510, 380, t, wt('ans1', /twelve/i), 38, C.accent, 900);
  textAt('12 : 8   and   12 : 9', 510, 460, t, wt('ans1', /nine/i), 40, C.ink, 900);
  pillAt('12 + 8 + 9 = 29', 510, 600, t, wt('ans2', /twenty/i), 44, C.good, '#fff');
}
const DRAW = { hook: challenge, strat1: strategy, s1: solution, chk1: sCheck, try: yourTurn };
""")

# ---------------------------------------------------------------- 44  2017 #24
check((sum(1 for d in range(1, 366) if d % 3 and d % 4 and d % 5), 121 + 91 + 73 - 30 - 24 - 18 + 6, sum(1 for d in range(1, 61) if not (d % 3 and d % 4 and d % 5)), sum(1 for d in range(1, 31) if d % 2 and d % 3)), (146, 219, 36, 10))   # (D)
video(id="amc-44", slug="days-with-no-phone-call", year=2017, num=24, answer="D",
  title="Calls Every 3, 4 and 5 Days: How Many Quiet Days?", idea="Add, subtract the overlaps, add back the triple",
  big="count call days in 365: 121 + 91 + 73 = 285. Subtract days two call (every 12, 15, 20 days): 30 + 24 + 18 = 72. Add back days all three call (every 60): 6. Call days 219, so quiet days 365 − 219 = 146.",
  tags=["counting", "inclusion-exclusion", "multiples", "least common multiple", "complement", "problem solving"],
  lines=[("hook", "Three grandchildren call every three, four, and five days. On how many days of the year does Grandma get no call?"),
         ("q1", "This one is from the twenty seventeen A M C eight. Mrs. Sanders has three grandchildren who call her."),
         ("q2", "One calls every three days, one every four days, and one every five days. All three called on December thirty first."),
         ("q3", "On how many days of the next year did nobody call? Look at the choices on screen."),
         ("strat1", "Now, before we calculate anything, let's think. What makes this problem hard?"),
         ("strat2", "Checking all three hundred sixty five days one by one would take forever, and the calls overlap."),
         ("strat3", "So let's change the question. Count the days with a call, then subtract from the whole year."),
         ("strat4", "To count call days, add each grandchild's calls. Then fix the days we counted twice, or three times."),
         ("strat5", "Subtract the days two people call. Then add back the days all three call."),
         ("s1", "Okay, step one. The year has three sixty five days. Calls every three days happen one twenty one times."),
         ("s2", "Calls every four days happen ninety one times, and calls every five days happen seventy three times."),
         ("s3", "Next, step two. Pairs call together every twelve, fifteen, or twenty days. That's thirty, twenty four, and eighteen days."),
         ("s4", "All three call together every sixty days. That's six days."),
         ("s5", "Then, step three. One twenty one plus ninety one plus seventy three is two eighty five. Minus seventy two, plus six, is two nineteen."),
         ("s6", "So three sixty five minus two nineteen is one forty six days with no call. Answer D."),
         ("chk1", "Now, let's check with one sixty day block. Call days are twenty plus fifteen plus twelve."),
         ("chk2", "Subtract five, four, and three for pairs, and add one for all three. That's thirty six call days."),
         ("chk3", "So twenty four quiet days per sixty. Six blocks give one forty four, and the last five days add two more. It checks out!"),
         ("m1", "A common mistake: subtracting the pair days but forgetting to add back the triple days. That gives one fifty two, answer E."),
         ("m2", "Another trap: just adding the three counts. Days with two calls get counted twice."),
         ("try", "Now, your turn. In a thirty day month, one friend calls every two days, and another every three days."),
         ("try2", "Now, on how many days does nobody call?"),
         ("pause", "Pause the video now and try it yourself!"),
         ("ans1", "Okay, fifteen days plus ten days, minus five days when both call, is twenty call days."),
         ("ans2", "So, thirty minus twenty leaves ten quiet days."),
         ("recap", "Let's recap. To count days with no call, count the call days and subtract. Add, subtract the overlaps, then add back the triple."),
         ("recap2", "Now, this add and subtract method has a name: inclusion exclusion."),
         ("cta", CTA_LINE)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[
              dict(at="hook", word="call", n=1, kind="note", text="Calls every 3, 4 and 5 days: days with no call?"),
              dict(at="q2", word="five", kind="bullet", text="Every 3 days, every 4 days, every 5 days"),
              dict(at="q2", word="December", kind="bullet", text="All three called on Dec 31, 2016"),
              dict(at="q3", word="choices", kind="note", text="(A) 78  (B) 80  (C) 144  (D) 146  (E) 152")]),
          dict(from_="strat1", section="STRATEGY", head="Add, subtract the overlaps, add back the triple.", wide=True, items=[
              dict(at="strat2", kind="warn", text="✗ Checking all 365 days"),
              dict(at="strat3", word="subtract", kind="good", text="Quiet days = 365 − call days"),
              dict(at="strat5", word="back", kind="good", text="Subtract pair days, add back triple days")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Inclusion-exclusion", items=[
              dict(at="s2", word="seventy", text="Singles: 121 + 91 + 73 = 285"),
              dict(at="s3", word="eighteen", text="Pairs: 30 + 24 + 18 = 72"),
              dict(at="s4", word="six", text="All three: 6"),
              dict(at="s5", word="nineteen", text="Call days: 285 − 72 + 6 = 219"),
              dict(at="s6", word="Answer", kind="answer", text="(D) 365 − 219 = 146")]),
          dict(from_="chk1", section="CHECK ANOTHER WAY", head="One 60-day block", items=[
              dict(at="chk2", word="thirty", text="20 + 15 + 12 − 12 + 1 = 36 call days"),
              dict(at="chk3", word="checks", kind="good", text="6 × 24 + 2 = 146  ✓")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[
              dict(at="m1", word="triple", kind="warn", text="✗ Forgot to add back the triples: 152, (E)"),
              dict(at="m2", word="twice", kind="warn", text="✗ Just adding counts days twice")]),
          dict(from_="try", section="YOUR TURN", pause=True, items=[
              dict(at="try", word="three", kind="bullet", text="30 days: calls every 2 days and every 3 days"),
              dict(at="try2", word="nobody", kind="bullet", text="Days with no call?"),
              dict(at="ans1", word="twenty", text="15 + 10 − 5 = 20 call days"),
              dict(at="ans2", word="ten", kind="answer", text="30 − 20 = 10 quiet days")]),
          dict(from_="recap", section="RECAP", items=[
              dict(at="recap", word="subtract", kind="good", text="Count call days, subtract from the total."),
              dict(at="recap", word="triple", kind="note", text="Add, subtract overlaps, add back the triple."),
              dict(at="recap2", word="inclusion", kind="note", text="It's called inclusion-exclusion.")])],
  sfx=[("strat3", "subtract", "pop"), ("strat5", "back", "whoosh")],
  js=r"""
function cal(x0, y0, n, cols, c, k, colf, numbers = true) { if (k <= 0) return; for (let d = 1; d <= n; d++) A(prog(k, (d - 1) / n * .7, .3), () => { const i = (d - 1) % cols, j = Math.floor((d - 1) / cols), x = x0 + i * c, y = y0 + j * c;
  rr(x + 2, y + 2, c - 4, c - 4, 6); ctx.fillStyle = colf(d) || '#f1edf7'; ctx.fill(); if (numbers) text(String(d), x + c / 2, y + c / 2 + 1, c * .36, colf(d) ? '#fff' : C.muted, 800); }); }
const callCol = (d, k3, k4, k5) => { const n = (d % 3 === 0 && k3) + (d % 4 === 0 && k4) + (d % 5 === 0 && k5); return n === 0 ? null : n === 1 ? '#a98ae0' : n === 2 ? '#f5a623' : C.bad; };
function challenge(t) {
  const k3 = t > wt('q2', /three/i), k4 = t > wt('q2', /four/i), k5 = t > wt('q2', /five/i);
  cal(150, 250, 60, 12, 60, prog(t, T('q1'), .6), d => callCol(d, k3, k4, k5));
  pillAt('days with no call = ?', 510, 600, t, wt('q3', /nobody/i), 38, C.bad, '#fff');
}
function strategy(t) {
  A(win(t, T('strat2'), T('strat3') + .3, .3, .4), () => { text('365 days, one by one…', 960, 320, 56, C.bad, 900); });
  A(win(t, wt('strat3', /subtract/i) - .3, T('strat4') + .2, .3, .3), () => S(960, 330, pop(t, wt('strat3', /subtract/i) - .3), () => pill('Quiet days = 365 − call days', 0, 0, 54, C.gold, C.ink)));
  textAt('add singles  →  subtract pairs  →  add back triples', 960, 330, t, wt('strat5', /back/i), 40, C.ink, 900);
}
function solution(t) {
  textAt('365 ÷ 3 → 121     365 ÷ 4 → 91     365 ÷ 5 → 73', 510, 270, t, wt('s2', /seventy/i), 28, C.ink, 900);
  textAt('every 12 → 30     every 15 → 24     every 20 → 18', 510, 350, t, wt('s3', /eighteen/i), 28, C.ink, 900);
  textAt('every 60 → 6', 510, 430, t, wt('s4', /six/i), 30, C.bad, 900);
  textAt('285 − 72 + 6 = 219 call days', 510, 520, t, wt('s5', /nineteen/i), 36, C.accent, 900);
  pillAt('365 − 219 = 146', 510, 650, t, wt('s6', /forty/i), 44, C.good, '#fff');
}
function sCheck(t) {
  cal(150, 250, 60, 12, 60, prog(t, T('chk1'), .6), d => callCol(d, true, true, true), true);
  textAt('36 call days, 24 quiet days per 60', 510, 590, t, wt('chk2', /thirty/i), 32, C.ink, 900);
  pillAt('6 × 24 + 2 = 146  ✓', 510, 690, t, wt('chk3', /checks/i), 42, C.good, '#fff');
}
function yourTurn(t) {
  const shown = t > wt('ans1', /fifteen/i);
  cal(150, 260, 30, 10, 72, prog(t, wt('try', /month/i), .6), d => shown ? ((d % 2 === 0 && d % 3 === 0) ? '#f5a623' : (d % 2 === 0 || d % 3 === 0) ? '#a98ae0' : null) : null);
  pillAt('10 quiet days', 510, 560, t, wt('ans2', /ten/i), 44, C.good, '#fff');
}
const DRAW = { hook: challenge, strat1: strategy, s1: solution, chk1: sCheck, try: yourTurn };
""")

# ---------------------------------------------------------------- 45  2019 #16
check(([x for x in range(1, 400) if Fr(15 + x) / (Fr(15, 30) + Fr(x, 55)) == 50], [x for x in range(1, 400) if Fr(20 + x) / (Fr(20, 40) + Fr(x, 60)) == 50]), ([110], [30]))   # (D)
video(id="amc-45", slug="average-speed-fifty", year=2019, num=16, answer="D",
  title="How Far at 55 mph to Average 50?", idea="Average speed = total distance ÷ total time",
  big="the first 15 miles at 30 mph take ½ hour. With d more miles at 55 mph, total time is ½ + d/55, and for a 50 mph average it must be (15 + d)/50. Setting them equal: 11(15 + d) = 275 + 10d, so d = 110.",
  tags=["rates", "average speed", "distance rate time", "equations", "word problems", "problem solving"],
  lines=[("hook", "Drive fifteen miles at thirty miles per hour. How far at fifty five to average fifty for the whole trip?"),
         ("q1", "This one is from the twenty nineteen A M C eight. A driver goes fifteen miles at thirty miles per hour."),
         ("q2", "Then he drives more miles at fifty five miles per hour."),
         ("q3", "How many more miles does he need, to average fifty miles per hour for the whole trip? Look at the choices on screen."),
         ("strat1", "Now, before we calculate anything, let's think. What makes this problem hard?"),
         ("strat2", "It's tempting to average the speeds. But that ignores how long he drives at each speed."),
         ("strat3", "So let's change the question. Average speed means total distance divided by total time."),
         ("strat4", "Write the time for each part. Then the whole trip must take the total distance divided by fifty."),
         ("strat5", "Same time, written two ways. Set them equal and solve."),
         ("s1", "Okay, step one. Fifteen miles at thirty miles per hour takes half an hour."),
         ("s2", "Call the extra distance d. At fifty five, that takes d over fifty five hours."),
         ("s3", "Next, step two. At fifty overall, the whole trip takes fifteen plus d, over fifty hours."),
         ("s4", "Set them equal, and multiply by five fifty to clear fractions. Eleven times fifteen plus d equals two seventy five plus ten d."),
         ("s5", "Then, step three. One sixty five plus eleven d equals two seventy five plus ten d. So d is one hundred ten. Answer D."),
         ("chk1", "Now, let's check. One hundred ten miles at fifty five miles per hour takes two hours."),
         ("chk2", "Total distance is one twenty five miles. Total time is two and a half hours."),
         ("chk3", "One twenty five divided by two and a half is fifty. It checks out!"),
         ("m1", "A common mistake: averaging the two speeds. Speeds must be weighted by time, not just added and halved."),
         ("m2", "Another trap: forgetting that the slow first part takes a whole half hour. That time has to be made up."),
         ("try", "Now, your turn. Drive twenty miles at forty miles per hour."),
         ("try2", "Now, how many more miles at sixty miles per hour will make the average fifty?"),
         ("pause", "Pause the video now and try it yourself!"),
         ("ans1", "Okay, the first part takes half an hour. The rest takes d over sixty, and the whole trip takes twenty plus d, over fifty."),
         ("ans2", "So, solving gives d equals thirty. Fifty miles in one hour is fifty miles per hour."),
         ("recap", "Let's recap. Average speed is total distance divided by total time. Never just average the speeds."),
         ("recap2", "Now, write the total time two ways, and set them equal."),
         ("cta", CTA_LINE)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[
              dict(at="hook", word="trip", kind="note", text="15 mi at 30 mph, then how far at 55 mph to average 50?"),
              dict(at="q1", word="hour", kind="bullet", text="15 miles at 30 mph"),
              dict(at="q2", word="five", kind="bullet", text="Then more miles at 55 mph"),
              dict(at="q3", word="choices", kind="note", text="(A) 45  (B) 62  (C) 90  (D) 110  (E) 135")]),
          dict(from_="strat1", section="STRATEGY", head="Average speed = total distance ÷ total time.", wide=True, items=[
              dict(at="strat2", kind="warn", text="✗ Averaging the speeds ignores the time"),
              dict(at="strat3", word="time", kind="good", text="Average = total distance ÷ total time"),
              dict(at="strat5", word="equal", kind="good", text="Write the total time two ways")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Total time, two ways", items=[
              dict(at="s1", word="half", text="15 mi at 30 mph: ½ hour"),
              dict(at="s2", word="hours", text="d mi at 55 mph: d/55 hours"),
              dict(at="s3", word="fifty", n=1, text="Whole trip: (15 + d)/50 hours"),
              dict(at="s4", word="seventy", text="11(15 + d) = 275 + 10d"),
              dict(at="s5", word="Answer", kind="answer", text="(D) d = 110")]),
          dict(from_="chk1", section="CHECK ANOTHER WAY", head="Total distance ÷ total time", items=[
              dict(at="chk1", word="hours", text="110 mi at 55 mph: 2 hours"),
              dict(at="chk2", word="half", text="125 miles in 2½ hours"),
              dict(at="chk3", word="checks", kind="good", text="125 ÷ 2.5 = 50  ✓")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[
              dict(at="m1", word="averaging", kind="warn", text="✗ Averaging speeds: weight them by time"),
              dict(at="m2", word="half", kind="warn", text="✗ Ignoring the slow half hour")]),
          dict(from_="try", section="YOUR TURN", pause=True, items=[
              dict(at="try", word="forty", kind="bullet", text="20 miles at 40 mph"),
              dict(at="try2", word="fifty", kind="bullet", text="How far at 60 mph to average 50?"),
              dict(at="ans1", word="fifty", text="½ + d/60 = (20 + d)/50"),
              dict(at="ans2", word="thirty", kind="answer", text="d = 30: 50 miles in 1 hour")]),
          dict(from_="recap", section="RECAP", items=[
              dict(at="recap", word="time", kind="good", text="Average speed = total distance ÷ total time."),
              dict(at="recap", word="speeds", n=1, kind="note", text="Never just average the speeds."),
              dict(at="recap2", word="equal", kind="note", text="Write total time two ways, set equal.")])],
  sfx=[("strat3", "total", "pop"), ("strat5", "equal", "whoosh")],
  js=r"""
function road(x0, x1, y, k) { A(k, () => { rr(x0, y - 16, x1 - x0, 32, 16); ctx.fillStyle = '#d9d3e3'; ctx.fill(); ctx.save(); ctx.setLineDash([16, 12]); line([[x0 + 10, y], [x1 - 10, y]], 3, '#fff'); ctx.restore(); }); }
function legBox(x0, x1, y, col, top, bot, k) { if (k <= 0) return; A(k, () => { rr(x0, y - 16, (x1 - x0) * easeOut(clamp(k)), 32, 16); ctx.fillStyle = col; ctx.fill(); text(top, (x0 + x1) / 2, y - 42, 26, col, 900); text(bot, (x0 + x1) / 2, y + 44, 24, C.ink, 900); }); }
function challenge(t) {
  road(120, 900, 380, prog(t, T('q1'), .4));
  legBox(120, 260, 380, C.bad, '15 mi', '30 mph', prog(t, wt('q1', /thirty/i), .5));
  legBox(260, 900, 380, C.accent, 'd mi = ?', '55 mph', prog(t, wt('q2', /five/i), .5));
  pillAt('average 50 mph overall', 510, 560, t, wt('q3', /average/i), 38, C.bad, '#fff');
}
function strategy(t) {
  A(win(t, T('strat2'), T('strat3') + .3, .3, .4), () => { text('(30 + 55) ÷ 2 = 42.5 ?  No!', 960, 320, 56, C.bad, 900); });
  A(win(t, wt('strat3', /total/i) - .3, T('strat4') + .2, .3, .3), () => S(960, 330, pop(t, wt('strat3', /total/i) - .3), () => pill('average speed = total distance ÷ total time', 0, 0, 46, C.gold, C.ink)));
  textAt('time of part 1 + time of part 2  =  total distance ÷ 50', 960, 330, t, wt('strat4', /fifty/i), 38, C.ink, 900);
  pillAt('same time, two ways', 960, 440, t, wt('strat5', /equal/i), 38, C.good, '#fff');
}
function solution(t) {
  textAt('15 ÷ 30 = ½ hour', 510, 260, t, wt('s1', /half/i), 36, C.ink, 900);
  textAt('d ÷ 55 hours', 510, 330, t, wt('s2', /hours/i), 36, C.ink, 900);
  textAt('½ + d/55  =  (15 + d)/50', 510, 420, t, wt('s3', /fifty/i, 1), 40, C.accent, 900);
  textAt('× 550:  275 + 10d = 165 + 11d', 510, 510, t, wt('s4', /seventy/i), 34, C.ink, 900);
  pillAt('d = 110', 510, 660, t, wt('s5', /ten/i, 1), 46, C.good, '#fff');
}
function sCheck(t) {
  road(120, 900, 330, prog(t, T('chk1'), .4));
  legBox(120, 220, 330, C.bad, '15 mi', '½ h', 1 * prog(t, T('chk1'), .4));
  legBox(220, 900, 330, C.accent, '110 mi', '2 h', prog(t, wt('chk1', /hours/i), .5));
  textAt('125 miles ÷ 2.5 hours', 510, 480, t, wt('chk2', /half/i), 38, C.ink, 900);
  pillAt('= 50 mph  ✓', 510, 600, t, wt('chk3', /checks/i), 44, C.good, '#fff');
}
function yourTurn(t) {
  road(120, 900, 330, prog(t, T('try'), .4));
  legBox(120, 380, 330, C.bad, '20 mi', '40 mph', prog(t, wt('try', /forty/i), .5));
  legBox(380, 900, 330, C.accent, 'd mi = ?', '60 mph', prog(t, wt('try2', /sixty/i), .5));
  textAt('½ + d/60 = (20 + d)/50', 510, 490, t, wt('ans1', /fifty/i), 36, C.accent, 900);
  pillAt('d = 30', 510, 620, t, wt('ans2', /thirty/i), 46, C.good, '#fff');
}
const DRAW = { hook: challenge, strat1: strategy, s1: solution, chk1: sCheck, try: yourTurn };
""")

# ---------------------------------------------------------------- 46  2020 #19
def _flip(n):
    s = str(n); return len(set(s)) == 2 and all(s[i] == s[i % 2] for i in range(len(s)))
check(([n for n in range(10000, 100000) if _flip(n) and n % 15 == 0], [n for n in range(100, 1000) if _flip(n) and n % 15 == 0]), ([50505, 53535, 56565, 59595], [525, 585]))   # (B)
video(id="amc-46", slug="flippy-numbers-divisible-by-15", year=2020, num=19, answer="B",
  title="Flippy Numbers Divisible by 15", idea="Split 15 into 3 × 5, one rule at a time",
  big="a five-digit flippy number is ababa, so it starts and ends with a. Divisible by 5 means a is 0 or 5, and a can't be 0, so a = 5. Divisible by 3: 15 + 2b is a multiple of 3, so b = 0, 3, 6 or 9: four numbers.",
  tags=["number theory", "divisibility rules", "digits", "counting", "patterns", "problem solving"],
  lines=[("hook", "A flippy number alternates two digits, like three seven three seven three. How many five digit flippy numbers divide by fifteen?"),
         ("q1", "This one is from the twenty twenty A M C eight. A number is flippy if its digits alternate between two different digits."),
         ("q2", "Now, for example, two zero two zero is flippy, but three eight eight three is not."),
         ("q3", "How many five digit flippy numbers are divisible by fifteen? Look at the choices on screen."),
         ("strat1", "Now, before we calculate anything, let's think. What makes this problem hard?"),
         ("strat2", "There are lots of five digit flippy numbers. Testing each one for fifteen is slow."),
         ("strat3", "So let's change the question. Fifteen is three times five. Use the rule for five first, then the rule for three."),
         ("strat4", "A five digit flippy number looks like a b a b a. It starts and ends with the same digit."),
         ("strat5", "That's the key. The last digit is also the first digit, so it can't be zero."),
         ("s1", "Okay, step one. Divisible by five means the last digit is zero or five. It can't be zero, so it's five."),
         ("s2", "So the number looks like five, b, five, b, five."),
         ("s3", "Next, step two. Divisible by three means the digit sum is too. That sum is fifteen plus two b."),
         ("s4", "Now, fifteen is already a multiple of three, so two b must be too. So b is zero, three, six, or nine."),
         ("s5", "Then, step three. The digit b can't be five, and none of these are five. So there are four numbers. Answer B."),
         ("chk1", "Now, let's list them. Five zero five zero five, five three five three five, five six five six five, and five nine five nine five."),
         ("chk2", "Each ends in five, so each divides by five. Their digit sums are fifteen, twenty one, twenty seven, and thirty three."),
         ("chk3", "All four sums divide by three. It checks out!"),
         ("m1", "A common mistake: allowing the last digit to be zero. Then the number would start with zero, too."),
         ("m2", "Another trap: forgetting zero as the middle digit. Five zero five zero five is flippy, and it works."),
         ("try", "Now, your turn. How many three digit flippy numbers are divisible by fifteen?"),
         ("try2", "Now, use the same two rules, one at a time."),
         ("pause", "Pause the video now and try it yourself!"),
         ("ans1", "Okay, the number is five, b, five. The digit sum is ten plus b, so b is two, five, or eight."),
         ("ans2", "So, b can't be five, which leaves five two five and five eight five. That's two numbers."),
         ("recap", "Let's recap. For a big divisor, split it into simple rules, and apply them one at a time."),
         ("recap2", "Now, notice the strongest clue came from the shape: the first and last digits match."),
         ("cta", CTA_LINE)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[
              dict(at="hook", word="fifteen", kind="note", text="Five-digit flippy numbers divisible by 15?"),
              dict(at="q1", word="alternate", kind="bullet", text="Flippy: digits alternate between two digits"),
              dict(at="q2", word="not", kind="bullet", text="2020 is flippy;  3883 is not"),
              dict(at="q3", word="choices", kind="note", text="(A) 3  (B) 4  (C) 5  (D) 6  (E) 8")]),
          dict(from_="strat1", section="STRATEGY", head="Split 15 into 3 × 5, one rule at a time.", wide=True, items=[
              dict(at="strat2", kind="warn", text="✗ Testing every flippy number"),
              dict(at="strat3", word="three", n=1, kind="good", text="15 = 3 × 5: rule for 5, then rule for 3"),
              dict(at="strat5", word="zero", kind="good", text="ababa: first digit = last digit ≠ 0")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Rule for 5, then rule for 3", items=[
              dict(at="s1", word="five", n=2, text="Last digit 0 or 5, can't be 0 → 5"),
              dict(at="s2", word="looks", text="5b5b5"),
              dict(at="s3", word="sum", n=1, text="Digit sum 15 + 2b"),
              dict(at="s4", word="nine", text="b = 0, 3, 6 or 9"),
              dict(at="s5", word="Answer", kind="answer", text="(B) 4 numbers")]),
          dict(from_="chk1", section="CHECK ANOTHER WAY", head="List them", items=[
              dict(at="chk1", word="nine", text="50505, 53535, 56565, 59595"),
              dict(at="chk2", word="thirty", text="Digit sums 15, 21, 27, 33"),
              dict(at="chk3", word="checks", kind="good", text="All divisible by 3 and 5  ✓")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[
              dict(at="m1", word="zero", n=1, kind="warn", text="✗ Last digit 0 means first digit 0"),
              dict(at="m2", word="zero", kind="warn", text="✗ Forgetting b = 0: 50505 works")]),
          dict(from_="try", section="YOUR TURN", pause=True, items=[
              dict(at="try", word="fifteen", kind="bullet", text="Three-digit flippy numbers divisible by 15?"),
              dict(at="try2", word="rules", kind="bullet", text="Same two rules"),
              dict(at="ans1", word="eight", text="5b5: 10 + b divisible by 3 → b = 2, 5, 8"),
              dict(at="ans2", word="two", n=1, kind="answer", text="525 and 585: 2 numbers")]),
          dict(from_="recap", section="RECAP", items=[
              dict(at="recap", word="time", kind="good", text="Big divisor? Split it into simple rules."),
              dict(at="recap2", word="match", kind="note", text="Use the shape: first and last digits match.")])],
  sfx=[("strat3", "Fifteen", "pop"), ("strat5", "zero", "whoosh")],
  js=r"""
function digits(s, cx, y, k, colf = () => C.ink, w = 92) { if (k <= 0) return; const n = s.length, x0 = cx - (n * w) / 2 + w / 2;
  [...s].forEach((ch, i) => A(prog(k, i / n * .6, .4), () => { rr(x0 + i * w - w / 2 + 6, y - 50, w - 12, 100, 16); ctx.fillStyle = '#fff'; ctx.fill(); ctx.strokeStyle = C.soft; ctx.lineWidth = 3; ctx.stroke(); text(ch, x0 + i * w, y + 2, 56, colf(i, ch), 900); })); }
function challenge(t) {
  digits('37373', 510, 320, prog(t, T('hook'), .5), (i) => i % 2 ? C.accent : C.bad);
  textAt('2020 ✓      3883 ✗', 510, 450, t, wt('q2', /not/i), 38, C.ink, 900);
  pillAt('5-digit flippy, divisible by 15: how many?', 510, 590, t, wt('q3', /divisible/i), 32, C.bad, '#fff');
}
function strategy(t) {
  A(win(t, T('strat2'), T('strat3') + .3, .3, .4), () => { text('12121, 13131, …, 98989: too many to test', 960, 320, 46, C.bad, 900); });
  A(win(t, wt('strat3', /Fifteen/i) - .3, T('strat4') + .2, .3, .3), () => S(960, 330, pop(t, wt('strat3', /Fifteen/i) - .3), () => pill('15 = 3 × 5: one rule at a time', 0, 0, 52, C.gold, C.ink)));
  digits('ababa', 960, 330, prog(t, T('strat4'), .5), (i) => (i === 0 || i === 4) && t > wt('strat4', /same/i) ? C.bad : C.ink, 100);
  textAt('first = last, and the first digit can’t be 0', 960, 450, t, wt('strat5', /zero/i), 34, C.good, 900);
}
function solution(t) {
  digits(t < T('s2') ? 'a b a' .replace(/ /g, '') + 'ba' : '5b5b5', 510, 300, prog(t, T('s1'), .4), (i, ch) => ch === '5' ? C.bad : C.accent);
  textAt('÷ 5: last digit 0 or 5  →  5', 510, 420, t, wt('s1', /five/i, 2), 32, C.ink, 900);
  textAt('÷ 3: 15 + 2b is a multiple of 3', 510, 490, t, wt('s3', /fifteen/i), 32, C.ink, 900);
  textAt('b = 0, 3, 6, 9', 510, 570, t, wt('s4', /nine/i), 42, C.accent, 900);
  pillAt('4 numbers', 510, 690, t, wt('s5', /Answer/i), 46, C.good, '#fff');
}
function sCheck(t) {
  [['50505', '15'], ['53535', '21'], ['56565', '27'], ['59595', '33']].forEach(([s, sum], i) => {
    A(prog(t, wt('chk1', /five/i) + i * .8, .4), () => text(s, 380, 280 + i * 80, 46, C.ink, 900));
    A(prog(t, wt('chk2', /sums/i) + i * .5, .4), () => text('sum ' + sum + ' ✓', 680, 280 + i * 80, 34, C.good, 900)); });
  pillAt('all four work  ✓', 510, 650, t, wt('chk3', /checks/i), 42, C.good, '#fff');
}
function yourTurn(t) {
  digits('aba', 510, 300, prog(t, wt('try', /three/i), .4), () => C.ink);
  textAt('5b5:  10 + b divisible by 3', 510, 440, t, wt('ans1', /sum/i), 34, C.ink, 900);
  textAt('b = 2 or 8   (not 5)', 510, 520, t, wt('ans2', /leaves/i), 38, C.accent, 900);
  pillAt('525 and 585: 2 numbers', 510, 650, t, wt('ans2', /numbers/i), 40, C.good, '#fff');
}
const DRAW = { hook: challenge, strat1: strategy, s1: solution, chk1: sCheck, try: yourTurn };
""")

# ---------------------------------------------------------------- 47  2011 #15
check((len(str(4 ** 5 * 5 ** 10)), 4 ** 5 * 5 ** 10, len(str(8 ** 3 * 5 ** 10))), (11, 10 ** 10, 10))   # (D)
video(id="amc-47", slug="digits-in-four-to-five-times-five-to-ten", year=2011, num=15, answer="D",
  title="How Many Digits in 4⁵ × 5¹⁰?", idea="Pair each 2 with a 5 to make a 10",
  big="4⁵ = 2¹⁰, so the product is 2¹⁰ × 5¹⁰ = (2 × 5)¹⁰ = 10¹⁰: a 1 followed by ten zeros, which is 11 digits.",
  tags=["exponents", "powers of ten", "factoring", "digits", "number sense", "problem solving"],
  lines=[("hook", "How many digits are in four to the fifth, times five to the tenth? You don't need to multiply it out."),
         ("q1", "This one is from the twenty eleven A M C eight. We multiply four to the fifth by five to the tenth."),
         ("q2", "That's five fours multiplied together, times ten fives multiplied together."),
         ("q3", "How many digits does the product have? The choices are eight, nine, ten, eleven, or twelve."),
         ("strat1", "Now, before we calculate anything, let's think. What makes this problem hard?"),
         ("strat2", "Multiplying it out by hand would take a long time, and it's easy to slip. The numbers get huge fast."),
         ("strat3", "So let's change the question. Every two times a five makes a ten. And tens are easy to count."),
         ("strat4", "Write everything with twos and fives. Four is two times two."),
         ("strat5", "Then pair each two with a five. Each pair adds one zero to the end. Zeros are easy to count."),
         ("s1", "Okay, step one. Four to the fifth is two to the tenth, because each four is two twos. Five fours give ten twos."),
         ("s2", "Next, step two. Now we have ten twos and ten fives. That's ten pairs. Every two has a partner."),
         ("s3", "Each pair makes ten, so the product is ten to the tenth."),
         ("s4", "Then, step three. Ten to the tenth is a one followed by ten zeros. That's eleven digits. Answer D."),
         ("chk1", "Now, let's check with real numbers. Four to the fifth is one thousand twenty four. That's also two to the tenth."),
         ("chk2", "Five to the tenth is nine million, seven hundred sixty five thousand, six hundred twenty five."),
         ("chk3", "Multiply them, and you get exactly ten billion, a one with ten zeros. That's eleven digits. It checks out!"),
         ("m1", "A common mistake: counting ten digits for ten to the tenth. Don't forget the leading one."),
         ("m2", "Another trap: adding the exponents, five plus ten, and guessing fifteen digits. Pair the twos and fives instead."),
         ("try", "Now, your turn. How many digits are in eight cubed, times five to the tenth?"),
         ("try2", "Now, try pairing the twos and fives again. Watch out for a leftover."),
         ("pause", "Pause the video now and try it yourself!"),
         ("ans1", "Okay, eight cubed is two to the ninth. Nine twos pair with nine fives, leaving one five."),
         ("ans2", "So, the product is five times ten to the ninth. That's a five followed by nine zeros, ten digits."),
         ("recap", "Let's recap. To count the digits of a product, pair twos with fives. Each pair makes a ten."),
         ("recap2", "Now, any leftover factors sit in front of the zeros. Count those digits too, like the five in your turn."),
         ("cta", CTA_LINE)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[
              dict(at="hook", word="digits", kind="note", text="How many digits in 4⁵ × 5¹⁰?"),
              dict(at="q2", word="fours", kind="bullet", text="4⁵ × 5¹⁰"),
              dict(at="q3", word="choices", kind="note", text="(A) 8  (B) 9  (C) 10  (D) 11  (E) 12")]),
          dict(from_="strat1", section="STRATEGY", head="Pair each 2 with a 5 to make a 10.", wide=True, items=[
              dict(at="strat2", kind="warn", text="✗ Multiplying it all out"),
              dict(at="strat4", word="two", n=1, kind="good", text="Write it with 2s and 5s: 4 = 2 × 2"),
              dict(at="strat5", word="zero", kind="good", text="Each 2 × 5 pair adds a zero")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Twos and fives", items=[
              dict(at="s1", word="tenth", text="4⁵ = 2¹⁰"),
              dict(at="s2", word="pairs", text="Ten 2s and ten 5s: ten pairs"),
              dict(at="s3", word="tenth", text="2¹⁰ × 5¹⁰ = 10¹⁰"),
              dict(at="s4", word="Answer", kind="answer", text="(D) 1 followed by 10 zeros: 11 digits")]),
          dict(from_="chk1", section="CHECK ANOTHER WAY", head="Real numbers", items=[
              dict(at="chk1", word="four", n=1, text="4⁵ = 1024"),
              dict(at="chk2", word="five", n=2, text="5¹⁰ = 9,765,625"),
              dict(at="chk3", word="checks", kind="good", text="1024 × 9,765,625 = 10,000,000,000  ✓")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[
              dict(at="m1", word="one", kind="warn", text="✗ 10¹⁰ has 11 digits, not 10"),
              dict(at="m2", word="fifteen", kind="warn", text="✗ Adding exponents: 5 + 10 = 15")]),
          dict(from_="try", section="YOUR TURN", pause=True, items=[
              dict(at="try", word="digits", kind="bullet", text="How many digits in 8³ × 5¹⁰?"),
              dict(at="try2", word="pairing", kind="bullet", text="Pair the twos and fives"),
              dict(at="ans1", word="five", n=1, text="8³ = 2⁹: nine pairs, one 5 left"),
              dict(at="ans2", word="ten", kind="answer", text="5 × 10⁹: 10 digits")]),
          dict(from_="recap", section="RECAP", items=[
              dict(at="recap", word="fives", kind="good", text="Digits of a product? Pair 2s with 5s."),
              dict(at="recap2", word="zeros", kind="note", text="Leftover factors sit in front of the zeros.")])],
  sfx=[("strat3", "ten", "pop"), ("strat5", "pair", "whoosh")],
  js=r"""
function tok(s, x, y, col, k, sz = 46) { if (k <= 0) return; A(k, () => S(x, y, backOut(clamp(k)), () => { circle(0, 0, sz / 2 + 4, col, '#fff', 3); text(s, 0, 2, sz * .6, '#fff', 900); })); }
function pairRow(n2, n5, x0, y, gap, t, t2, t5, tp) { for (let i = 0; i < Math.max(n2, n5); i++) { const x = x0 + i * gap, kp = prog(t, tp + i * .08, .3);
  if (i < n2) tok('2', x, y - 30 * (1 - kp), C.accent, prog(t, t2 + i * .05, .3), 40);
  if (i < n5) tok('5', x, y + 30 * (1 - kp) + (kp > 0 ? 0 : 0), C.gold, prog(t, t5 + i * .05, .3), 40);
  if (i < Math.min(n2, n5) && kp > .9) A(prog(t, tp + i * .08 + .3, .3), () => { rr(x - 28, y - 70, 56, 140, 20); ctx.strokeStyle = C.good; ctx.lineWidth = 4; ctx.stroke(); text('10', x, y + 100, 26, C.good, 900); }); } }
function challenge(t) {
  textAt('4⁵ × 5¹⁰', 510, 340, t, wt('q1', /multiply/i), 96, C.ink, 900);
  pillAt('how many digits?', 510, 520, t, wt('q3', /digits/i), 40, C.bad, '#fff');
}
function strategy(t) {
  A(win(t, T('strat2'), T('strat3') + .3, .3, .4), () => { text('4 × 4 × 4 × 4 × 4 × 5 × 5 × … ?', 960, 320, 54, C.bad, 900); });
  A(win(t, wt('strat3', /ten/i) - .3, T('strat4') + .2, .3, .3), () => S(960, 330, pop(t, wt('strat3', /ten/i) - .3), () => pill('2 × 5 = 10, and tens are easy to count', 0, 0, 50, C.gold, C.ink)));
  textAt('4 = 2 × 2', 760, 330, t, wt('strat4', /Four/i), 46, C.ink, 900);
  A(prog(t, wt('strat5', /pair/i), .4), () => { tok('2', 1180, 300, C.accent, 1, 44); tok('5', 1180, 380, C.gold, 1, 44); text('= 10', 1290, 340, 44, C.good, 900); });
}
function solution(t) {
  textAt('4⁵ = (2²)⁵ = 2¹⁰', 510, 270, t, wt('s1', /tenth/i), 40, C.ink, 900);
  pairRow(10, 10, 150, 440, 80, t, wt('s1', /tenth/i), wt('s2', /fives/i), wt('s2', /pairs/i));
  textAt('2¹⁰ × 5¹⁰ = 10¹⁰', 510, 640, t, wt('s3', /tenth/i), 40, C.accent, 900);
  pillAt('10,000,000,000: 11 digits', 510, 740, t, wt('s4', /eleven/i), 38, C.good, '#fff');
}
function sCheck(t) {
  textAt('4⁵ = 1,024', 510, 290, t, wt('chk1', /four/i, 1), 44, C.ink, 900);
  textAt('5¹⁰ = 9,765,625', 510, 380, t, wt('chk2', /twenty/i), 44, C.ink, 900);
  textAt('1,024 × 9,765,625 = 10,000,000,000', 510, 480, t, wt('chk3', /billion/i), 34, C.accent, 900);
  pillAt('11 digits  ✓', 510, 610, t, wt('chk3', /checks/i), 44, C.good, '#fff');
}
function yourTurn(t) {
  textAt('8³ × 5¹⁰', 510, 280, t, wt('try', /digits/i), 80, C.ink, 900);
  pairRow(9, 10, 150, 450, 80, t, wt('ans1', /ninth/i), wt('ans1', /fives/i), wt('ans1', /leaving/i));
  pillAt('5 × 10⁹: 10 digits', 510, 690, t, wt('ans2', /ten/i), 40, C.good, '#fff');
}
const DRAW = { hook: challenge, strat1: strategy, s1: solution, chk1: sCheck, try: yourTurn };
""")

# ---------------------------------------------------------------- 48  2014 #22
check(([n for n in range(10, 100) if (n // 10) * (n % 10) + n // 10 + n % 10 == n], [n for n in range(10, 100) if n == 7 * (n // 10 + n % 10)]), ([19, 29, 39, 49, 59, 69, 79, 89, 99], [21, 42, 63, 84]))   # (E)
video(id="amc-48", slug="digit-product-plus-digit-sum", year=2014, num=22, answer="E",
  title="Digit Product + Digit Sum = the Number", idea="Write the number with place value: 10a + b",
  big="write the number as 10a + b. Then 10a + b = ab + a + b, so 9a = ab and b = 9. Every two-digit number ending in 9 works, so the units digit is 9.",
  tags=["algebra", "place value", "digits", "equations", "number puzzles", "problem solving"],
  lines=[("hook", "A two digit number equals the product of its digits plus the sum of its digits. What's its units digit?"),
         ("q1", "This one is from the twenty fourteen A M C eight. We have a two digit number."),
         ("q2", "Multiply its digits, then add the sum of its digits. The result is the number itself."),
         ("q3", "What is the units digit of the number? The choices are one, three, five, seven, or nine."),
         ("strat1", "Now, before we calculate anything, let's think. What makes this problem hard?"),
         ("strat2", "We could test all ninety two digit numbers, but that's slow. And it wouldn't explain why the answer works."),
         ("strat3", "So let's change the question. Write the number with letters, using place value."),
         ("strat4", "If the tens digit is a and the units digit is b, the number is ten a plus b."),
         ("strat5", "Now the sentence becomes an equation. Simplify it, and the answer falls out."),
         ("s1", "Okay, step one. The product of the digits is a times b. The sum is a plus b. Now add them together."),
         ("s2", "So ten a plus b equals a b, plus a, plus b."),
         ("s3", "Next, step two. Subtract a and b from both sides. That leaves nine a equals a b."),
         ("s4", "Then, step three. Divide both sides by a. So b equals nine, no matter what a is. Answer E."),
         ("chk1", "Now, let's check with thirty nine. The product of the digits is twenty seven."),
         ("chk2", "The sum of the digits is twelve. Twenty seven plus twelve is thirty nine. It works!"),
         ("chk3", "Any two digit number ending in nine works the same way. Try fifty nine, or ninety nine. It checks out!"),
         ("m1", "A common mistake: checking only a few numbers, then stopping. Algebra shows the pattern for all of them."),
         ("m2", "Another trap: writing the number as a plus b. The tens digit is worth ten times as much."),
         ("try", "Now, your turn. A two digit number is seven times the sum of its digits."),
         ("try2", "Now, how many such numbers are there? Use ten a plus b again."),
         ("pause", "Pause the video now and try it yourself!"),
         ("ans1", "Okay, ten a plus b equals seven a plus seven b. So three a equals six b, and a is two b."),
         ("ans2", "So, the numbers are twenty one, forty two, sixty three, and eighty four. That's four numbers."),
         ("recap", "Let's recap. For digit puzzles, write the number with place value, like ten a plus b. Then simplify."),
         ("recap2", "Now, notice how letters let you check every number at once. That's the power of algebra."),
         ("cta", CTA_LINE)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[
              dict(at="hook", word="digit", n=2, kind="note", text="Digit product + digit sum = the number. Units digit?"),
              dict(at="q2", word="itself", kind="bullet", text="product of digits + sum of digits = number"),
              dict(at="q3", word="choices", kind="note", text="(A) 1  (B) 3  (C) 5  (D) 7  (E) 9")]),
          dict(from_="strat1", section="STRATEGY", head="Write the number with place value: 10a + b.", wide=True, items=[
              dict(at="strat2", kind="warn", text="✗ Testing all 90 two-digit numbers"),
              dict(at="strat4", word="ten", kind="good", text="Tens digit a, units digit b: 10a + b"),
              dict(at="strat5", word="equation", kind="good", text="The sentence becomes an equation")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Simplify the equation", items=[
              dict(at="s2", word="equals", text="10a + b = ab + a + b"),
              dict(at="s3", word="nine", text="9a = ab"),
              dict(at="s4", word="Answer", kind="answer", text="(E) b = 9")]),
          dict(from_="chk1", section="CHECK ANOTHER WAY", head="Try 39", items=[
              dict(at="chk1", word="seven", text="3 × 9 = 27"),
              dict(at="chk2", word="works", text="3 + 9 = 12,  27 + 12 = 39"),
              dict(at="chk3", word="checks", kind="good", text="Any number ending in 9 works  ✓")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[
              dict(at="m1", word="few", kind="warn", text="✗ Checking a few numbers and stopping"),
              dict(at="m2", word="ten", kind="warn", text="✗ Writing the number as a + b")]),
          dict(from_="try", section="YOUR TURN", pause=True, items=[
              dict(at="try", word="seven", kind="bullet", text="Number = 7 × (sum of digits)"),
              dict(at="try2", word="many", kind="bullet", text="How many such numbers?"),
              dict(at="ans1", word="two", text="10a + b = 7a + 7b → a = 2b"),
              dict(at="ans2", word="four", n=1, kind="answer", text="21, 42, 63, 84: 4 numbers")]),
          dict(from_="recap", section="RECAP", items=[
              dict(at="recap", word="place", kind="good", text="Digit puzzle? Write 10a + b."),
              dict(at="recap2", word="every", kind="note", text="Letters check every number at once.")])],
  sfx=[("strat3", "letters", "pop"), ("strat5", "equation", "whoosh")],
  js=r"""
function digBox(s, x, y, col, k, w = 110) { if (k <= 0) return; A(k, () => S(x, y, backOut(clamp(k)), () => { rr(-w / 2, -60, w, 120, 18); ctx.fillStyle = '#fff'; ctx.fill(); ctx.strokeStyle = col; ctx.lineWidth = 4; ctx.stroke(); text(s, 0, 4, 64, col, 900); })); }
function challenge(t) {
  digBox('?', 440, 330, C.accent, prog(t, wt('q1', /number/i), .4)); digBox('?', 570, 330, C.gold, prog(t, wt('q1', /number/i) + .2, .4));
  textAt('(product of digits) + (sum of digits) = the number', 510, 480, t, wt('q2', /itself/i), 28, C.ink, 900);
  pillAt('units digit = ?', 510, 600, t, wt('q3', /units/i), 40, C.bad, '#fff');
}
function strategy(t) {
  A(win(t, T('strat2'), T('strat3') + .3, .3, .4), () => { text('10, 11, 12, … 99: 90 numbers to test', 960, 320, 52, C.bad, 900); });
  A(win(t, wt('strat3', /letters/i) - .3, T('strat4') + .2, .3, .3), () => S(960, 330, pop(t, wt('strat3', /letters/i) - .3), () => pill('Write the number with letters', 0, 0, 54, C.gold, C.ink)));
  digBox('a', 820, 330, C.accent, prog(t, wt('strat4', /tens/i), .4), 100); digBox('b', 930, 330, C.gold, prog(t, wt('strat4', /units/i), .4), 100);
  textAt('= 10a + b', 1180, 330, t, wt('strat4', /ten/i), 50, C.ink, 900);
}
function solution(t) {
  textAt('product: ab      sum: a + b', 510, 270, t, wt('s1', /sum/i), 36, C.ink, 900);
  textAt('10a + b = ab + a + b', 510, 370, t, wt('s2', /equals/i), 44, C.ink, 900);
  textAt('9a = ab', 510, 470, t, wt('s3', /nine/i), 50, C.accent, 900);
  textAt('÷ a:   b = 9', 510, 570, t, wt('s4', /nine/i), 50, C.ink, 900);
  pillAt('units digit 9', 510, 700, t, wt('s4', /Answer/i), 44, C.good, '#fff');
}
function sCheck(t) {
  digBox('3', 440, 300, C.accent, prog(t, wt('chk1', /thirty/i), .4)); digBox('9', 570, 300, C.gold, prog(t, wt('chk1', /thirty/i) + .2, .4));
  textAt('3 × 9 = 27', 510, 440, t, wt('chk1', /seven/i), 40, C.ink, 900);
  textAt('3 + 9 = 12      27 + 12 = 39', 510, 520, t, wt('chk2', /thirty/i), 38, C.accent, 900);
  pillAt('19, 29, 39, …, 99 all work  ✓', 510, 650, t, wt('chk3', /checks/i), 36, C.good, '#fff');
}
function yourTurn(t) {
  textAt('number = 7 × (sum of digits)', 510, 270, t, wt('try', /seven/i), 36, C.ink, 900);
  textAt('10a + b = 7a + 7b  →  3a = 6b  →  a = 2b', 510, 400, t, wt('ans1', /two/i), 32, C.accent, 900);
  textAt('21   42   63   84', 510, 500, t, wt('ans2', /eighty/i), 46, C.ink, 900);
  pillAt('4 numbers', 510, 640, t, wt('ans2', /four/i, 1), 44, C.good, '#fff');
}
const DRAW = { hook: challenge, strat1: strategy, s1: solution, chk1: sCheck, try: yourTurn };
""")

# ---------------------------------------------------------------- 49  2016 #18
def _races(n, lanes):
    r = 0
    while n > 1:
        g = min(lanes, n); n -= g - 1; r += 1
    return r
check((_races(216, 6), 215 // 5, _races(100, 4)), (43, 43, 33))   # (C)
video(id="amc-49", slug="sprinters-count-the-losers", year=2016, num=18, answer="C",
  title="216 Sprinters, 6 Lanes: How Many Races?", idea="Count the losers, not the races",
  big="every race eliminates exactly 5 sprinters, and everyone except the champion is eliminated once. 216 − 1 = 215 eliminations ÷ 5 per race = 43 races.",
  tags=["counting", "logic", "division", "tournaments", "invariants", "problem solving"],
  lines=[("hook", "Two hundred sixteen sprinters, six lanes, and only winners move on. How many races to crown a champion?"),
         ("q1", "This one is from the twenty sixteen A M C eight. Two hundred sixteen sprinters enter a race."),
         ("q2", "Six run at a time. The five who don't win are out, and the winner races again later."),
         ("q3", "How many races are needed to find the champion? Look at the choices on screen."),
         ("strat1", "Now, before we calculate anything, let's think. What makes this problem hard?"),
         ("strat2", "Tracking rounds gets messy, because winners from different races get mixed together."),
         ("strat3", "So let's change the question. Count the sprinters who get eliminated, not the races."),
         ("strat4", "Every race knocks out exactly five sprinters. No more, no less. It doesn't matter who is racing."),
         ("strat5", "In the end, everyone but the champion is knocked out. So how many must go?"),
         ("s1", "Okay, step one. Two hundred sixteen sprinters, and one champion. So two hundred fifteen must be eliminated."),
         ("s2", "Next, step two. Each race eliminates exactly five sprinters. The winner stays in, so only the other five leave."),
         ("s3", "Then, step three. Two hundred fifteen divided by five is forty three. So we need forty three races. Answer C."),
         ("chk1", "Now, let's check with rounds. First, thirty six races cut two sixteen down to thirty six winners."),
         ("chk2", "Then six races cut thirty six down to six. Then one final race."),
         ("chk3", "Thirty six plus six plus one is forty three. Same number of races, counted round by round. It checks out!"),
         ("m1", "A common mistake: dividing two sixteen by six, and stopping at thirty six. The winners still have to race again."),
         ("m2", "Another trap: dividing by six instead of five. Only five sprinters leave each race, because the winner stays."),
         ("try", "Now, your turn. One hundred players play a game, four at a time."),
         ("try2", "Now, three players are out after each game, and the winner plays again. How many games until one champion?"),
         ("pause", "Pause the video now and try it yourself!"),
         ("ans1", "Okay, ninety nine players must be eliminated, three per game."),
         ("ans2", "So, ninety nine divided by three is thirty three games. The champion is the only player who never loses."),
         ("recap", "Let's recap. When each round removes the same number, count what gets removed instead of the rounds. Then divide."),
         ("recap2", "Now, remember the champion is the only one never removed. Everyone else leaves exactly once."),
         ("cta", CTA_LINE)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[
              dict(at="hook", word="champion", kind="note", text="216 sprinters, 6 lanes: races to find a champion?"),
              dict(at="q1", word="race", kind="bullet", text="216 sprinters"),
              dict(at="q2", word="later", kind="bullet", text="6 per race; 5 losers out, the winner races again"),
              dict(at="q3", word="choices", kind="note", text="(A) 36  (B) 42  (C) 43  (D) 60  (E) 72")]),
          dict(from_="strat1", section="STRATEGY", head="Count the losers, not the races.", wide=True, items=[
              dict(at="strat2", kind="warn", text="✗ Tracking rounds gets messy"),
              dict(at="strat4", word="five", kind="good", text="Every race removes exactly 5"),
              dict(at="strat5", word="champion", kind="good", text="Everyone but the champion is removed")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Eliminations ÷ 5", items=[
              dict(at="s1", word="eliminated", text="216 − 1 = 215 eliminations"),
              dict(at="s2", word="five", text="5 per race"),
              dict(at="s3", word="Answer", kind="answer", text="(C) 215 ÷ 5 = 43")]),
          dict(from_="chk1", section="CHECK ANOTHER WAY", head="Round by round", items=[
              dict(at="chk1", word="winners", text="216 → 36 winners: 36 races"),
              dict(at="chk2", word="final", text="36 → 6: 6 races, then 1 final"),
              dict(at="chk3", word="checks", kind="good", text="36 + 6 + 1 = 43  ✓")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[
              dict(at="m1", word="again", kind="warn", text="✗ 216 ÷ 6 = 36: winners race again"),
              dict(at="m2", word="five", kind="warn", text="✗ Only 5 leave each race, not 6")]),
          dict(from_="try", section="YOUR TURN", pause=True, items=[
              dict(at="try", word="four", kind="bullet", text="100 players, 4 per game"),
              dict(at="try2", word="champion", kind="bullet", text="3 out per game: games until one champion?"),
              dict(at="ans1", word="three", text="99 eliminations, 3 per game"),
              dict(at="ans2", word="thirty", kind="answer", text="99 ÷ 3 = 33 games")]),
          dict(from_="recap", section="RECAP", items=[
              dict(at="recap", word="removed", kind="good", text="Same number removed each round? Count removals."),
              dict(at="recap2", word="once", kind="note", text="Everyone but the champion leaves exactly once.")])],
  sfx=[("strat3", "eliminated", "pop"), ("strat4", "five", "whoosh")],
  js=r"""
function runners(x0, y, n, k, outk) { for (let i = 0; i < n; i++) A(prog(k, i / n * .6, .4), () => { const x = x0 + i * 60, out = i > 0 && outk > 0;
  ctx.globalAlpha *= out ? 1 - .7 * clamp(outk) : 1; circle(x, y - 34, 12, '#f2d2b6', C.ink, 2); rr(x - 12, y - 20, 24, 36, 8); ctx.fillStyle = i === 0 ? C.gold : C.accent; ctx.fill();
  if (out) { line([[x - 18, y - 46], [x + 18, y + 18]], 4, C.bad); line([[x + 18, y - 46], [x - 18, y + 18]], 4, C.bad); } }); }
function challenge(t) {
  runners(360, 350, 6, prog(t, wt('q2', /Six/i), .5), prog(t, wt('q2', /out/i), .4));
  A(prog(t, wt('q2', /winner/i), .4), () => text('winner races again', 510, 430, 28, '#b88a00', 900));
  textAt('216 sprinters', 510, 260, t, wt('q1', /sprinters/i), 40, C.ink, 900);
  pillAt('how many races?', 510, 560, t, wt('q3', /races/i), 40, C.bad, '#fff');
}
function strategy(t) {
  A(win(t, T('strat2'), T('strat3') + .3, .3, .4), () => { text('round 1, round 2, leftovers…?', 960, 320, 54, C.bad, 900); });
  A(win(t, wt('strat3', /eliminated/i) - .3, T('strat4') + .2, .3, .3), () => S(960, 330, pop(t, wt('strat3', /eliminated/i) - .3), () => pill('Count the eliminated, not the races', 0, 0, 52, C.gold, C.ink)));
  textAt('1 race = 5 out', 760, 330, t, wt('strat4', /five/i), 50, C.ink, 900);
  textAt('everyone out except 1', 1240, 330, t, wt('strat5', /champion/i), 42, C.accent, 900);
}
function solution(t) {
  textAt('216 − 1 = 215 must go', 510, 300, t, wt('s1', /fifteen/i), 46, C.ink, 900);
  textAt('5 per race', 510, 400, t, wt('s2', /five/i), 46, C.accent, 900);
  textAt('215 ÷ 5 = 43', 510, 500, t, wt('s3', /forty/i), 54, C.ink, 900);
  pillAt('43 races', 510, 640, t, wt('s3', /Answer/i), 46, C.good, '#fff');
}
function sCheck(t) {
  textAt('216 → 36 winners:  36 races', 510, 300, t, wt('chk1', /winners/i), 38, C.ink, 900);
  textAt('36 → 6:  6 races', 510, 390, t, wt('chk2', /six/i, 1), 38, C.ink, 900);
  textAt('6 → 1:  1 race', 510, 480, t, wt('chk2', /final/i), 38, C.ink, 900);
  pillAt('36 + 6 + 1 = 43  ✓', 510, 620, t, wt('chk3', /checks/i), 42, C.good, '#fff');
}
function yourTurn(t) {
  runners(420, 360, 4, prog(t, wt('try', /four/i), .5), prog(t, wt('try2', /out/i), .4));
  textAt('100 players, 3 out per game', 510, 260, t, wt('try2', /three/i), 34, C.ink, 900);
  textAt('99 ÷ 3 = 33', 510, 500, t, wt('ans2', /thirty/i), 48, C.accent, 900);
  pillAt('33 games', 510, 630, t, wt('ans2', /games/i), 44, C.good, '#fff');
}
const DRAW = { hook: challenge, strat1: strategy, s1: solution, chk1: sCheck, try: yourTurn };
""")

# ---------------------------------------------------------------- 50  2018 #25
check((sum(1 for k in range(1, 100) if 2 ** 8 + 1 <= k ** 3 <= 2 ** 18 + 1), 64 ** 3 == 2 ** 18, sum(1 for k in range(1, 200) if 2 ** 6 + 1 <= k * k <= 2 ** 12 + 1)), (58, True, 56))   # (E)
video(id="amc-50", slug="perfect-cubes-in-a-range", year=2018, num=25, answer="E",
  title="How Many Perfect Cubes Between 2⁸ + 1 and 2¹⁸ + 1?", idea="Count the cube roots instead",
  big="the cubes are 7³ (343, the first above 257) up to 64³ = 2¹⁸ (just below 2¹⁸ + 1). Counting cube roots 7, 8, …, 64 gives 64 − 7 + 1 = 58.",
  tags=["exponents", "perfect cubes", "counting", "number sense", "inclusive counting", "problem solving"],
  lines=[("hook", "How many perfect cubes lie between two to the eighth plus one, and two to the eighteenth plus one?"),
         ("q1", "This one is from the twenty eighteen A M C eight. We want to count perfect cubes in a range."),
         ("q2", "The range starts at two to the eighth plus one, and ends at two to the eighteenth plus one, including both ends."),
         ("q3", "How many perfect cubes are in that range? The choices are four, nine, ten, fifty seven, or fifty eight."),
         ("strat1", "Now, before we calculate anything, let's think. What makes this problem hard?"),
         ("strat2", "Listing cubes one by one, up to about two hundred sixty thousand, would take forever."),
         ("strat3", "So let's change the question. Count the cube roots instead. Those are just whole numbers in a row."),
         ("strat4", "Find the smallest cube root that fits, and the largest. Then count the whole numbers between them."),
         ("strat5", "And look for a shortcut. Two to the eighteenth is already a perfect cube."),
         ("s1", "Okay, step one. Two to the eighth plus one is two fifty seven. Six cubed is two sixteen, too small."),
         ("s2", "Seven cubed is three forty three, which fits. So the smallest cube root is seven."),
         ("s3", "Next, step two. Two to the eighteenth is two to the sixth, cubed. That's sixty four cubed."),
         ("s4", "Sixty four cubed is just below two to the eighteenth plus one. So the largest cube root is sixty four."),
         ("s5", "Then, step three. From seven to sixty four, that's sixty four minus seven, plus one. Fifty eight. Answer E."),
         ("chk1", "Now, let's check the ends. Seven cubed is three forty three, which is inside the range."),
         ("chk2", "Sixty five cubed is about two hundred seventy five thousand. That's past the end."),
         ("chk3", "Now, the cube roots run from seven to sixty four. That's fifty eight numbers. It checks out!"),
         ("m1", "A common mistake: subtracting sixty four minus seven and stopping at fifty seven. Count both ends!"),
         ("m2", "Another trap: missing that two to the eighteenth is a perfect cube. Then the top end is hard to find."),
         ("try", "Now, your turn. How many perfect squares lie between two to the sixth plus one, and two to the twelfth plus one?"),
         ("try2", "Now, count the square roots, and include both ends."),
         ("pause", "Pause the video now and try it yourself!"),
         ("ans1", "Okay, two to the sixth plus one is sixty five. Nine squared is eighty one, the first square that fits."),
         ("ans2", "So, two to the twelfth is sixty four squared. From nine to sixty four, that's fifty six squares."),
         ("recap", "Let's recap. To count perfect powers in a range, count their roots instead. Include both ends."),
         ("recap2", "Now, remember: from a to b, including both, there are b minus a plus one numbers."),
         ("cta", CTA_LINE)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[
              dict(at="hook", word="cubes", kind="note", text="Perfect cubes from 2⁸ + 1 to 2¹⁸ + 1?"),
              dict(at="q2", word="ends", n=1, kind="bullet", text="From 2⁸ + 1 to 2¹⁸ + 1, inclusive"),
              dict(at="q3", word="choices", kind="note", text="(A) 4  (B) 9  (C) 10  (D) 57  (E) 58")]),
          dict(from_="strat1", section="STRATEGY", head="Count the cube roots instead.", wide=True, items=[
              dict(at="strat2", kind="warn", text="✗ Listing cubes up to 262,145"),
              dict(at="strat4", word="largest", kind="good", text="Smallest and largest cube root"),
              dict(at="strat5", word="cube", kind="good", text="Shortcut: 2¹⁸ = (2⁶)³")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Smallest and largest root", items=[
              dict(at="s1", word="small", text="2⁸ + 1 = 257;  6³ = 216 too small"),
              dict(at="s2", word="seven", n=1, text="7³ = 343: smallest root 7"),
              dict(at="s3", word="sixty", text="2¹⁸ = (2⁶)³ = 64³"),
              dict(at="s4", word="largest", text="Largest root 64"),
              dict(at="s5", word="Answer", kind="answer", text="(E) 64 − 7 + 1 = 58")]),
          dict(from_="chk1", section="CHECK ANOTHER WAY", head="Check the ends", items=[
              dict(at="chk1", word="inside", text="7³ = 343: inside"),
              dict(at="chk2", word="past", text="65³ = 274,625: past 262,145"),
              dict(at="chk3", word="checks", kind="good", text="Roots 7 to 64: 58  ✓")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[
              dict(at="m1", word="ends", kind="warn", text="✗ 64 − 7 = 57 forgets an end: (D)"),
              dict(at="m2", word="cube", kind="warn", text="✗ Missing that 2¹⁸ is a cube")]),
          dict(from_="try", section="YOUR TURN", pause=True, items=[
              dict(at="try", word="squares", kind="bullet", text="Perfect squares from 2⁶ + 1 to 2¹² + 1?"),
              dict(at="try2", word="ends", kind="bullet", text="Count roots, include both ends"),
              dict(at="ans1", word="fits", text="65 → first square 9² = 81"),
              dict(at="ans2", word="fifty", kind="answer", text="2¹² = 64²: 64 − 9 + 1 = 56")]),
          dict(from_="recap", section="RECAP", items=[
              dict(at="recap", word="roots", kind="good", text="Perfect powers in a range? Count the roots."),
              dict(at="recap2", word="one", n=1, kind="note", text="From a to b inclusive: b − a + 1 numbers.")])],
  sfx=[("strat3", "roots", "pop"), ("strat5", "shortcut", "whoosh")],
  js=r"""
function rootLine(x0, x1, y, lo, hi, a, b, k, ka, kb, labs = true) { A(k, () => { line([[x0, y], [x1, y]], 4, C.ink); for (let v = lo; v <= hi; v++) { const x = x0 + (v - lo) / (hi - lo) * (x1 - x0); const inside = v >= a && v <= b;
  ctx.globalAlpha = 1; if (inside && kb > 0) { circle(x, y, 7, C.accent); } else line([[x, y - 6], [x, y + 6]], 2, C.muted); } }); A(ka, () => { const x = x0 + (a - lo) / (hi - lo) * (x1 - x0); circle(x, y, 13, C.good, '#fff', 3); text(String(a), x, y + 40, 26, C.good, 900); });
  A(kb, () => { const x = x0 + (b - lo) / (hi - lo) * (x1 - x0); circle(x, y, 13, C.good, '#fff', 3); text(String(b), x, y + 40, 26, C.good, 900); }); }
function challenge(t) {
  textAt('2⁸ + 1   …   2¹⁸ + 1', 510, 320, t, wt('q2', /starts/i), 60, C.ink, 900);
  textAt('= 257   …   262,145', 510, 410, t, wt('q2', /ends/i), 36, C.muted, 900);
  pillAt('how many perfect cubes?', 510, 560, t, wt('q3', /cubes/i), 38, C.bad, '#fff');
}
function strategy(t) {
  A(win(t, T('strat2'), T('strat3') + .3, .3, .4), () => { text('1, 8, 27, 64, 125, 216, 343, …', 960, 320, 54, C.bad, 900); });
  A(win(t, wt('strat3', /roots/i) - .3, T('strat4') + .2, .3, .3), () => S(960, 330, pop(t, wt('strat3', /roots/i) - .3), () => pill('Count the cube roots: whole numbers in a row', 0, 0, 46, C.gold, C.ink)));
  textAt('smallest root  …  largest root', 960, 300, t, wt('strat4', /largest/i), 42, C.ink, 900);
  textAt('2¹⁸ = (2⁶)³ = 64³', 960, 400, t, wt('strat5', /cube/i), 46, C.accent, 900);
}
function solution(t) {
  textAt('6³ = 216 < 257 ≤ 343 = 7³', 510, 270, t, wt('s2', /seven/i, 1), 34, C.ink, 900);
  textAt('2¹⁸ = (2⁶)³ = 64³ = 262,144', 510, 340, t, wt('s3', /sixty/i), 34, C.ink, 900);
  rootLine(120, 900, 480, 0, 70, 7, 64, prog(t, T('s2'), .4), prog(t, wt('s2', /seven/i, 1), .3), prog(t, wt('s4', /largest/i), .3));
  textAt('64 − 7 + 1 = 58', 510, 590, t, wt('s5', /eight/i), 42, C.accent, 900);
  pillAt('58 cubes', 510, 710, t, wt('s5', /Answer/i), 44, C.good, '#fff');
}
function sCheck(t) {
  textAt('7³ = 343  ✓ inside', 510, 300, t, wt('chk1', /inside/i), 40, C.good, 900);
  textAt('65³ = 274,625  ✗ past 262,145', 510, 400, t, wt('chk2', /past/i), 38, C.bad, 900);
  pillAt('roots 7 … 64: 58  ✓', 510, 560, t, wt('chk3', /checks/i), 42, C.good, '#fff');
}
function yourTurn(t) {
  textAt('squares from 2⁶ + 1 to 2¹² + 1', 510, 270, t, wt('try', /squares/i), 36, C.ink, 900);
  textAt('65 … 81 = 9²', 510, 390, t, wt('ans1', /eighty/i), 40, C.ink, 900);
  textAt('2¹² = 64² = 4096', 510, 470, t, wt('ans2', /squared/i), 40, C.ink, 900);
  pillAt('64 − 9 + 1 = 56', 510, 610, t, wt('ans2', /fifty/i), 44, C.good, '#fff');
}
const DRAW = { hook: challenge, strat1: strategy, s1: solution, chk1: sCheck, try: yourTurn };
""")

# ---------------------------------------------------------------- 51  2023 #21
from itertools import combinations as _comb
def _parts(cards, g):
    cards = list(cards); tot = sum(cards)
    if tot % g: return 0
    T, res = tot // g, set()
    def rec(rem, acc):
        if not rem: res.add(frozenset(acc)); return
        for c in _comb(rem[1:], len(cards) // g - 1):
            grp = (rem[0],) + c
            if sum(grp) == T: rec([x for x in rem if x not in grp], acc + [frozenset(grp)])
    rec(cards, []); return len(res)
check((_parts(range(1, 10), 3), _parts(range(1, 7), 2)), (2, 0))   # (C)
video(id="amc-51", slug="nine-cards-three-equal-groups", year=2023, num=21, answer="C",
  title="Nine Cards, Three Groups, Equal Sums", idea="Target sum first, then the biggest card",
  big="1 + 2 + … + 9 = 45, so each group sums to 15. The 9 needs partners adding to 6: {1, 5} or {2, 4}. Each case forces the rest: {9,1,5}, {8,3,4}, {2,6,7} and {9,2,4}, {8,1,6}, {3,5,7}. That's 2 ways.",
  tags=["counting", "casework", "sums", "logic", "partitions", "problem solving"],
  lines=[("hook", "Split cards one through nine into three groups of three, with equal sums. How many ways?"),
         ("q1", "This one is from the twenty twenty three A M C eight. Alina has nine cards, numbered one through nine."),
         ("q2", "She splits them into three groups of three cards. Every group must have the same sum."),
         ("q3", "In how many ways can she do this? The choices are zero, one, two, three, or four."),
         ("strat1", "Now, before we calculate anything, let's think. What makes this problem hard?"),
         ("strat2", "There are hundreds of ways to split nine cards. Trying them randomly is hopeless."),
         ("strat3", "So let's change the question. First find the target sum. Then place the biggest card first."),
         ("strat4", "One through nine adds up to forty five. Three equal groups means each group sums to fifteen."),
         ("strat5", "The nine card is the hardest to place. Its two partners must add up to six."),
         ("s1", "Okay, step one. Nine needs partners adding to six: one and five, or two and four."),
         ("s2", "Next, step two. Case one: nine, one, five. Now eight needs partners adding to seven. Three and four is the only option left."),
         ("s3", "That leaves two, six, and seven, which also add to fifteen. That's one way!"),
         ("s4", "Then, step three. Case two: nine, two, four. Eight needs seven: one and six works. Then three, five, seven is left."),
         ("s5", "Each case gives exactly one split. That's two ways. Answer C."),
         ("chk1", "Now, let's check the first split: nine one five, eight three four, and two six seven."),
         ("chk2", "The second split: nine two four, eight one six, and three five seven. Every group is fifteen."),
         ("chk3", "And nine's partners can only be one and five, or two and four. So there are no others. It checks out!"),
         ("m1", "A common mistake: counting the same groups in a different order as a new way. The groups aren't labeled."),
         ("m2", "Another trap: starting with the small cards. The big cards have the fewest choices, so place them first."),
         ("try", "Now, your turn. Split cards one through six into two groups of three, with equal sums."),
         ("try2", "Now, how many ways can it be done?"),
         ("pause", "Pause the video now and try it yourself!"),
         ("ans1", "Okay, first find the target. One through six adds up to twenty one."),
         ("ans2", "So, twenty one is odd, so it can't split into two equal whole numbers. There are zero ways!"),
         ("recap", "Let's recap. For equal groups, find the target sum first. Then place the most limited piece, the biggest card."),
         ("recap2", "Now, notice the target check can even show there's no way at all."),
         ("cta", CTA_LINE)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[
              dict(at="hook", word="ways", kind="note", text="Cards 1–9 into three groups of 3, equal sums"),
              dict(at="q2", word="sum", kind="bullet", text="Three groups of 3 cards, same sum"),
              dict(at="q3", word="choices", kind="note", text="(A) 0  (B) 1  (C) 2  (D) 3  (E) 4")]),
          dict(from_="strat1", section="STRATEGY", head="Target sum first, then the biggest card.", wide=True, items=[
              dict(at="strat2", kind="warn", text="✗ Trying splits at random"),
              dict(at="strat4", word="fifteen", kind="good", text="45 ÷ 3 = 15 per group"),
              dict(at="strat5", word="six", kind="good", text="The 9 needs partners adding to 6")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Place 9, then 8", items=[
              dict(at="s1", word="four", text="9 + {1, 5}  or  9 + {2, 4}"),
              dict(at="s3", word="way", text="Case 1: {9,1,5} {8,3,4} {2,6,7}"),
              dict(at="s4", word="left", text="Case 2: {9,2,4} {8,1,6} {3,5,7}"),
              dict(at="s5", word="Answer", kind="answer", text="(C) 2 ways")]),
          dict(from_="chk1", section="CHECK ANOTHER WAY", head="Add up every group", items=[
              dict(at="chk2", word="fifteen", text="Every group sums to 15"),
              dict(at="chk3", word="checks", kind="good", text="Only two choices for 9's partners  ✓")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[
              dict(at="m1", word="labeled", kind="warn", text="✗ Reordering groups isn't a new way"),
              dict(at="m2", word="first", kind="warn", text="✗ Starting with small cards")]),
          dict(from_="try", section="YOUR TURN", pause=True, items=[
              dict(at="try", word="sums", kind="bullet", text="Cards 1–6 into two groups of 3, equal sums"),
              dict(at="try2", word="ways", kind="bullet", text="How many ways?"),
              dict(at="ans1", word="twenty", text="1 + 2 + … + 6 = 21"),
              dict(at="ans2", word="zero", kind="answer", text="21 is odd: 0 ways")]),
          dict(from_="recap", section="RECAP", items=[
              dict(at="recap", word="target", kind="good", text="Equal groups? Find the target sum first."),
              dict(at="recap", word="biggest", kind="note", text="Place the most limited piece first."),
              dict(at="recap2", word="way", kind="note", text="The target can show there's no way at all.")])],
  sfx=[("strat3", "target", "pop"), ("strat5", "six", "whoosh")],
  js=r"""
function card(n, x, y, k, col = C.accent, w = 70) { if (k <= 0) return; A(k, () => S(x, y, backOut(clamp(k)), () => { rr(-w / 2, -w * .65, w, w * 1.3, 12); ctx.fillStyle = '#fff'; ctx.fill(); ctx.strokeStyle = col; ctx.lineWidth = 4; ctx.stroke(); text(String(n), 0, 2, w * .55, col, 900); })); }
function group3(nums, x, y, k, col, w = 62) { nums.forEach((n, i) => card(n, x + (i - 1) * (w + 8), y, prog(k, i * .15, .5), col, w)); A(prog(k, .5, .4), () => text('= 15', x, y + w * .9 + 14, 24, C.good, 900)); }
function challenge(t) {
  for (let n = 1; n <= 9; n++) card(n, 150 + (n - 1) * 90, 330, prog(t, wt('q1', /nine/i, 1) + n * .08, .4));
  pillAt('3 groups of 3, equal sums: how many ways?', 510, 520, t, wt('q3', /ways/i), 32, C.bad, '#fff');
}
function strategy(t) {
  A(win(t, T('strat2'), T('strat3') + .3, .3, .4), () => { text('hundreds of splits…', 960, 320, 56, C.bad, 900); });
  A(win(t, wt('strat3', /target/i) - .3, T('strat4') + .2, .3, .3), () => S(960, 330, pop(t, wt('strat3', /target/i) - .3), () => pill('Target sum first, then the biggest card', 0, 0, 48, C.gold, C.ink)));
  textAt('1 + 2 + … + 9 = 45,  45 ÷ 3 = 15', 960, 300, t, wt('strat4', /fifteen/i), 44, C.ink, 900);
  textAt('9 + ? + ? = 15  →  partners add to 6', 960, 400, t, wt('strat5', /six/i), 40, C.accent, 900);
}
function solution(t) {
  textAt('case 1', 140, 300, t, wt('s2', /Case/i), 26, C.muted, 900); textAt('case 2', 140, 540, t, wt('s4', /Case/i), 26, C.muted, 900);
  group3([9, 1, 5], 330, 300, prog(t, wt('s2', /Case/i), .6), C.accent); group3([8, 3, 4], 580, 300, prog(t, wt('s2', /Three/i), .6), C.gold); group3([2, 6, 7], 830, 300, prog(t, wt('s3', /leaves/i), .6), C.good);
  group3([9, 2, 4], 330, 540, prog(t, wt('s4', /Case/i), .6), C.accent); group3([8, 1, 6], 580, 540, prog(t, wt('s4', /works/i), .6), C.gold); group3([3, 5, 7], 830, 540, prog(t, wt('s4', /left/i), .6), C.good);
  pillAt('2 ways', 510, 740, t, wt('s5', /Answer/i), 46, C.good, '#fff');
}
function sCheck(t) {
  [['9 + 1 + 5', '8 + 3 + 4', '2 + 6 + 7', wt('chk1', /first/i)], ['9 + 2 + 4', '8 + 1 + 6', '3 + 5 + 7', wt('chk2', /second/i)]].forEach(([a, b, c, t0], r) =>
    [a, b, c].forEach((s, i) => textAt(s + ' = 15', 200 + i * 310, 300 + r * 100, t, t0 + i * .5, 28, C.ink, 900)));
  textAt('9 pairs with {1, 5} or {2, 4} only', 510, 520, t, wt('chk3', /partners/i), 32, C.accent, 900);
  pillAt('exactly 2  ✓', 510, 650, t, wt('chk3', /checks/i), 42, C.good, '#fff');
}
function yourTurn(t) {
  for (let n = 1; n <= 6; n++) card(n, 210 + (n - 1) * 120, 320, prog(t, wt('try', /cards/i) + n * .08, .4));
  textAt('1 + 2 + … + 6 = 21', 510, 470, t, wt('ans1', /twenty/i), 40, C.ink, 900);
  textAt('21 ÷ 2 = 10.5  ✗', 510, 550, t, wt('ans2', /odd/i), 40, C.bad, 900);
  pillAt('0 ways', 510, 680, t, wt('ans2', /zero/i), 46, C.good, '#fff');
}
const DRAW = { hook: challenge, strat1: strategy, s1: solution, chk1: sCheck, try: yourTurn };
""")

# ---------------------------------------------------------------- writer
BANNED = re.compile(r"[0-9<>%=+/]")
CHAPTER_LABELS = {"hook": "The challenge", "strat1": None, "s1": "Worked solution", "chk1": "Check it another way",
                  "m1": "Common mistakes", "try": "Your turn (pause and try)", "recap": "Recap"}

def lint(V):
    ids = [i for i, _ in V["lines"]]
    assert len(ids) == len(set(ids)), V["id"]
    for i, s in V["lines"]:
        assert not BANNED.search(s), f"{V['id']}/{i}: digit or symbol in narration: {s}"
        assert len(s.split()) <= 25, f"{V['id']}/{i}: {len(s.split())} words"
    text = dict(V["lines"])
    for sc in V["scenes"]:
        assert sc["from_"] in text, sc["from_"]
        for it in sc["items"]:
            assert it["at"] in text, (V["id"], it["at"])
            if "word" in it: assert re.search(it["word"], text[it["at"]], re.I), (V["id"], it["at"], it["word"])
    for m in re.finditer(r"wt\('(\w+)', /([^/]+)/i?(?:, (\d+))?", V["js"]):
        lid, rx, n = m.group(1), m.group(2), int(m.group(3) or 0)
        assert lid in text, (V["id"], lid)
        hits = [w for w in text[lid].split() if re.search(rx, re.sub(r"[^\w.%-]", "", w), re.I)]
        assert len(hits) > n, f"{V['id']}: wt('{lid}', /{rx}/, {n}) has {len(hits)} matches in: {text[lid]}"
    title = f"{V['title']} | AMC 8 {V['year']} Problem {V['num']}, Strategy First"
    assert len(title) <= 100 and "<" not in title and ">" not in title, title
    return title

def write(V):
    title = lint(V)
    d = ROOT / f"{V['id']}-{V['slug']}"; (d / "out").mkdir(parents=True, exist_ok=True)
    lines = [dict(id=i, text=s) | ({"after": 5.0} if i == "pause" else {}) for i, s in V["lines"]]
    (d / "script.json").write_text(json.dumps({"title": V["title"], "size": [1920, 1080], "lead": .6, "gap": .5, "tail": 2.5, "lines": lines}, indent=1, ensure_ascii=False) + "\n")
    scenes = []
    for sc in V["scenes"]:
        o = {"from": sc["from_"], "section": sc["section"]}
        if "head" in sc: o["head"] = sc["head"]
        if sc.get("wide"): o["wide"] = True
        if sc.get("pause"): o["pause"] = True
        if sc["section"] not in ("COMMON MISTAKE", "RECAP"): o["diagram"] = {"w": 1800, "h": 440, "parts": []} if sc.get("wide") else {"w": 900, "h": 770, "parts": []}
        o["items"] = sc["items"]; scenes.append(o)
    les = {"title": V["title"], "tag": f"AMC 8  ·  {V['year']} PROBLEM {V['num']}", "cover": True, "badge": f"STRATEGY: {V['idea']}", "cta": CTA, "scenes": scenes}
    (d / "lesson.js").write_text("window.LESSON = " + json.dumps(les, indent=1, ensure_ascii=False) + ";\n")
    chapters = "".join(f"0:{i:02d} {CHAPTER_LABELS[s['from_']] or 'Strategy first: ' + V['idea'][0].lower() + V['idea'][1:]}\n" for i, s in enumerate(V["scenes"]))
    desc = (f"Competition math (AMC 8, grades 6 to 8): {V['year']} AMC 8 Problem {V['num']}, solved strategy first.\n"
            f"The big idea: {V['big']}\n\nCHAPTERS\n{chapters}\n"
            "The strategy, an animated step-by-step solution, a second way to check the answer, common mistakes, and a new problem to try yourself.\n\n"
            f"➕ More free practice: Algebra Arcade (runs in your browser, no sign-up):\n{ARCADE}\n\n"
            f"Problem from the {V['year']} AMC 8. AMC problems are copyright the Mathematical Association of America (MAA). This channel is not affiliated with or endorsed by the MAA.\n\n"
            "Narration is an AI voice clone of Helen's own voice.\n\n#AMC8 #CompetitionMath #MiddleSchoolMath")
    tags = ["AMC 8", f"AMC 8 {V['year']}", f"AMC 8 problem {V['num']}", "competition math"] + V["tags"] + ["middle school math", "step by step"]
    yj = {"title": title, "description": desc, "tags": tags[:14], "categoryId": "27", "containsSyntheticMedia": True}
    (d / "youtube.json").write_text(json.dumps(yj, indent=2, ensure_ascii=False) + "\n")
    sfx = ", ".join(f"[wt('{a}', /{w}/i), '{k}']" for a, w, k in V["sfx"])
    foot = ("\nwindow.renderAt = t => {\n  base(t);\n  SC.forEach((s, i) => { const f = DRAW[s.from]; if (!f) return; const a = alphaOf(i, t); if (a > 0) A(a, () => f(t)); });\n};\n"
            f"const extra = [{sfx}];\n"
            "window.SFX = window.SFX.concat(extra.filter(([x]) => x > 0 && x < TL.duration).map(([x, kind]) => ({ t: +x.toFixed(3), kind }))).sort((a, b) => a.t - b.t);\n"
            "if (!new URLSearchParams(location.search).has('render')) window.renderAt(new URLSearchParams(location.search).has('t') ? +new URLSearchParams(location.search).get('t') : 8);\n"
            "})();\n</script>\n</body>\n</html>\n")
    (d / "animation.html").write_text(HEAD.replace("@@TITLE@@", V["title"]) + V["js"].strip("\n") + "\n" + foot)
    return d

if __name__ == "__main__":
    force = "--force" in sys.argv; want = [a for a in sys.argv[1:] if a != "--force"]
    for V in VIDS:
        if want and V["id"] not in want: continue
        d = ROOT / f"{V['id']}-{V['slug']}"
        if not force and (d / "out" / f"{d.name}.mp4").exists():
            lint(V); print(d.name, "rendered: skipped (use --force)"); continue
        d = write(V); print(d.name, len(V["lines"]), "lines", sum(len(s.split()) for _, s in V["lines"]), "words")
