"""Generate geometry tutorials (videos/geo-NN-slug/): Part 1 concept videos, Part 2 problem videos.

usage: python3 tools/make_geo.py [geo-01 ...] [--force]
Same pipeline, look and QA as the AMC series (.claude/skills/amc8-tutorial/SKILL.md); plan in videos/geo-plan.md.
Concept videos (kind "concept") have 7 scenes: the idea, why it works, example 1, example 2, common mistake,
your turn, recap. Every explanation, diagram and example is original. Contest problems (Part 2) are
publicly posted AMC 8 problems, credited to the MAA.
A folder whose out/<folder>.mp4 exists is skipped unless --force is given.
"""
import json, re, sys, pathlib
from fractions import Fraction as Fr

ROOT = pathlib.Path(__file__).resolve().parent.parent
HEAD = (ROOT / "tools" / "amc_anim_head.html").read_text().replace("· AMC 8 tutorial", "· Geometry")
ARCADE = "https://pinkdragon09.github.io/kids_learning_games/math/algebra-arcade/"
CTA_LINE = "Now, want more? Practice free in Algebra Arcade, and find more geometry lessons on our channel. The link is in the description!"
CTA = {"top": "More geometry on the channel", "big": "ALGEBRA ARCADE", "sub": "Free math games in your browser · no sign-up"}
HELEN = "Narration is an AI voice clone of Helen's own voice."
VIDS = []

def video(**v): VIDS.append(v)

GEO_JS = r"""
/* geometry helpers: angles in degrees, counterclockwise from +x, screen y down */
const BLUE = '#2f6fd6', ORANGE = '#e07a1f';
const rad = d => d * Math.PI / 180;
const P = (o, r, d) => [o[0] + r * Math.cos(rad(d)), o[1] - r * Math.sin(rad(d))];
const dirOf = (a, b) => Math.atan2(a[1] - b[1], b[0] - a[0]) * 180 / Math.PI;
const dist = (a, b) => Math.hypot(b[0] - a[0], b[1] - a[1]);
const mid = (a, b, k = .5) => [lerp(a[0], b[0], k), lerp(a[1], b[1], k)];
const add = (a, v) => [a[0] + v[0], a[1] + v[1]];
function arcA(o, r, d0, d1, col = C.accent, k = 1, lw = 5, fillA = .2) {
  if (k <= 0) return; const e = d0 + (d1 - d0) * easeOut(clamp(k)), ccw = d1 > d0;
  ctx.beginPath(); ctx.moveTo(o[0], o[1]); ctx.arc(o[0], o[1], r, -rad(d0), -rad(e), ccw); ctx.closePath();
  A(fillA, () => { ctx.fillStyle = col; ctx.fill(); });
  ctx.beginPath(); ctx.arc(o[0], o[1], r, -rad(d0), -rad(e), ccw); ctx.strokeStyle = col; ctx.lineWidth = lw; ctx.stroke();
}
/* angle arc from d0 to d1 with a label just outside it */
function angL(o, r, d0, d1, s, col, k, size = 30, lr = 0) {
  arcA(o, r, d0, d1, col, k);
  if (s && k > .4) A(prog(k, .4, .6), () => { const p = P(o, lr || r + 36, (d0 + d1) / 2); text(s, p[0], p[1], size, col, 900); });
}
/* the interior angle at V between rays to P1 and P2, as [d0, d1] with d1 > d0 */
function span(V, P1, P2) { const d1 = dirOf(V, P1), d2 = dirOf(V, P2), df = ((d2 - d1) % 360 + 360) % 360; return df <= 180 ? [d1, d1 + df] : [d2, d2 + 360 - df]; }
function angAt(V, P1, P2, r, s, col, k, size = 30, lr = 0) { const [a, b] = span(V, P1, P2); angL(V, r, a, b, s, col, k, size, lr); }
function lineD(o, d, l1, l2, w = 5, col = C.ink, k = 1) { seg(P(o, l1, d + 180), P(o, l2, d), k, w, col); }
function arrowMark(p, d, col = C.ink, s = 18) { arrowHead(p[0], p[1], -rad(d), s, col); }
function lab(s, p, col = C.ink, size = 34) { text(s, p[0], p[1], size, col, 900); }
function ptN(name, p, d, r = 34, col = C.ink) { dot(p[0], p[1], 7, col); const q = P(p, r, d); text(name, q[0], q[1], 32, col, 900); }
function rA(o, d0, s = 24, col = C.ink) { const a = P(o, s, d0), b = P(o, s, d0 + 90), c = P(a, s, d0 + 90); line([a, c, b], 3, col); }
function triFrom(Ap, Bp, a, b) { const c = dist(Ap, Bp) * Math.sin(rad(b)) / Math.sin(rad(a + b)); return P(Ap, c, dirOf(Ap, Bp) + a); }
/* label beside segment ab, off pixels to its left (seen walking from a to b) */
function sideLab(s, a, b, off, col = C.accent, size = 32) { const q = P(mid(a, b), off, dirOf(a, b) + 90); text(s, q[0], q[1], size, col, 900); }
function sidePill(s, a, b, off, k, bg = C.accent, fg = '#fff', size = 30) { if (k <= 0) return; const q = P(mid(a, b), off, dirOf(a, b) + 90); A(prog(k, 0, .3), () => S(q[0], q[1], backOut(k), () => pill(s, 0, 0, size, bg, fg))); }
function wedge(o, r, d0, d1, fill, stroke) { ctx.beginPath(); ctx.moveTo(o[0], o[1]); ctx.arc(o[0], o[1], r, -rad(d0), -rad(d1), d1 > d0); ctx.closePath(); ctx.fillStyle = fill; ctx.fill(); if (stroke) { ctx.strokeStyle = stroke; ctx.lineWidth = 3; ctx.stroke(); } }
function tri(pts, k, fill, stroke = C.ink, lw = 5) { if (k <= 0) return; A(k, () => poly(pts, fill, stroke, lw)); }
function edges(pts, k, w = 5, col = C.ink) { const n = pts.length; for (let i = 0; i < n; i++) seg(pts[i], pts[(i + 1) % n], clamp(k * n - i), w, col); }
/* n by m grid of cells on a parallelogram with corner o and edge vectors u (n cells) and v (m cells) */
function gridP(o, u, v, n, m, col, w = 2) {
  for (let i = 0; i <= n; i++) line([add(o, [u[0] * i / n, u[1] * i / n]), add(add(o, [u[0] * i / n, u[1] * i / n]), v)], w, col);
  for (let j = 0; j <= m; j++) line([add(o, [v[0] * j / m, v[1] * j / m]), add(add(o, [v[0] * j / m, v[1] * j / m]), u)], w, col);
}
"""

# ================================================================ Part 1: concept videos
# ---------------------------------------------------------------- geo-01 angle chasing
video(id="geo-01", slug="angle-chasing", kind="concept", num=1, title="Angle Chasing: Find Every Angle from One",
  idea="Chase one angle at a time", topic="angle chasing with straight lines, vertical angles and parallel lines",
  big="three simple rules (a straight line makes 180°, vertical angles are equal, parallel lines copy angles) let you find unknown angles one at a time.",
  tags=["angle chasing", "angles", "parallel lines", "vertical angles", "supplementary angles", "transversal"],
  lines=[("hook", "Two parallel streets are crossed by one straight road. If you know just one angle, can you find all eight? Let's chase them!"),
         ("idea1", "Angle chasing means finding unknown angles one at a time, using a few simple rules. Here are the three big ones."),
         ("idea2", "Rule one. Angles that sit together on a straight line add up to one hundred eighty degrees."),
         ("idea3", "Rule two. When two lines cross, the opposite angles are equal. Rule three. Parallel lines copy angles."),
         ("why1", "Now, why are opposite angles equal? Look at the top angle and the left angle. Together they fill a straight line."),
         ("why2", "The bottom angle and that same left angle also fill a straight line. Both pairs add to one hundred eighty."),
         ("why3", "So the top angle and the bottom angle must be equal. Each one fills the same leftover space."),
         ("why4", "And parallel lines? Slide the crossing down the road. The streets point the same way, so the angle is copied exactly."),
         ("a1", "Example one. Two lines cross, and one of the angles is forty degrees. Let's find the other three."),
         ("a2", "Its neighbor shares a straight line, so it's one hundred eighty minus forty, which is one hundred forty degrees."),
         ("a3", "Opposite angles match. So the four angles are forty, one hundred forty, forty, and one hundred forty."),
         ("b1", "Example two. Two parallel streets are cut by a road. One angle at the top crossing is seventy degrees."),
         ("b2", "Now, the bottom crossing copies the top one. So the matching angle down there is also seventy degrees."),
         ("b3", "Its neighbor on the straight line is one hundred ten. From just one number, we found all eight angles!"),
         ("m1", "A common mistake: copying angles because two lines only look parallel. Use the copy rule only when you know they're parallel."),
         ("m2", "Another trap: using three hundred sixty for a straight line. A straight line makes one eighty. A full turn makes three sixty."),
         ("try", "Now, your turn. Two parallel streets are crossed by a road. One angle at the top crossing is one hundred fifteen degrees."),
         ("try2", "Now, what are the two different angle sizes at the bottom crossing?"),
         ("pause", "Pause the video now and try it yourself!"),
         ("ans1", "Okay, the bottom crossing copies the top one, so one size is one hundred fifteen degrees."),
         ("ans2", "Its neighbor on the straight line is one hundred eighty minus one hundred fifteen. That's sixty five degrees."),
         ("recap", "Let's recap. A straight line makes one eighty, opposite angles are equal, and parallel lines copy angles. Chase one angle at a time!"),
         ("cta", CTA_LINE)],
  scenes=[dict(from_="hook", section="THE IDEA", head="Three rules for chasing angles", items=[
              dict(at="hook", word="eight", kind="note", text="Know one angle → find all eight?"),
              dict(at="idea2", word="straight", kind="bullet", text="① On a straight line: angles add to 180°"),
              dict(at="idea3", word="opposite", kind="bullet", text="② Lines cross: opposite angles are equal"),
              dict(at="idea3", word="Parallel", kind="bullet", text="③ Parallel lines copy angles")]),
          dict(from_="why1", section="WHY IT WORKS", head="Opposite angles share a neighbor", items=[
              dict(at="why1", word="straight", text="top + left = 180°"),
              dict(at="why2", word="straight", text="bottom + left = 180°"),
              dict(at="why3", word="equal", kind="good", text="So top = bottom"),
              dict(at="why4", word="copied", kind="good", text="Parallel: same direction, same angle")]),
          dict(from_="a1", section="EXAMPLE 1", head="Two crossing lines", items=[
              dict(at="a1", word="forty", kind="bullet", text="One angle is 40°"),
              dict(at="a2", word="minus", text="Neighbor: 180° − 40° = 140°"),
              dict(at="a3", word="match", kind="good", text="40°, 140°, 40°, 140°")]),
          dict(from_="b1", section="EXAMPLE 2", head="Parallel streets, one road", items=[
              dict(at="b1", word="seventy", kind="bullet", text="Top crossing: 70°"),
              dict(at="b2", word="copies", text="Bottom crossing copies it: 70°"),
              dict(at="b3", word="hundred", text="Neighbor: 180° − 70° = 110°"),
              dict(at="b3", word="eight", kind="good", text="All eight are 70° or 110°")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[
              dict(at="m1", word="look", kind="warn", text="✗ Copying angles when lines only look parallel"),
              dict(at="m2", word="straight", kind="warn", text="✗ Straight line = 360°?  No: 180°. A full turn is 360°.")]),
          dict(from_="try", section="YOUR TURN", pause=True, items=[
              dict(at="try", word="fifteen", kind="bullet", text="Parallel streets, top angle 115°"),
              dict(at="try2", word="bottom", kind="bullet", text="The two angle sizes at the bottom crossing?"),
              dict(at="ans1", word="copies", text="Copied: 115°"),
              dict(at="ans2", word="sixty", kind="answer", text="115° and 65°")]),
          dict(from_="recap", section="RECAP", items=[
              dict(at="recap", word="straight", kind="good", text="Straight line 180° · opposite angles equal · parallel lines copy"),
              dict(at="recap", word="Chase", kind="note", text="Find one angle at a time.")])],
  sfx=[("why4", "Slide", "whoosh"), ("b3", "eight", "sparkle")],
  js=r"""
const Y1 = 330, Y2 = 630;
/* two parallel streets and a road at angle td; returns the two crossings */
function streets(t, t0, td, x1 = 500) {
  const X1 = [x1, Y1], L = (Y2 - Y1) / Math.sin(rad(td)), X2 = P(X1, L, td + 180), k = prog(t, t0, .8);
  seg([110, Y1], [910, Y1], k, 5, C.ink); seg([110, Y2], [910, Y2], k, 5, C.ink);
  A(k, () => { [Y1, Y2].forEach(y => { arrowMark([820, y], 0, C.ink, 20); arrowMark([850, y], 0, C.ink, 20); }); });
  seg(P(X1, L + 170, td + 180), P(X1, 170, td), prog(t, t0 + .4, .8), 6, BLUE);
  return [X1, X2];
}
const Q4 = td => [[0, td], [td, 180], [180, 180 + td], [180 + td, 360]];
function idea(t) {
  const [X1, X2] = streets(t, T('hook'), 70), ta = wt('hook', /angle/i), te = wt('hook', /eight/i);
  angL(X1, 62, 0, 70, '70°', C.gold, prog(t, ta - .2, .6), 30, 104);
  A(win(t, te, T('idea2'), .3, .3), () => {
    Q4(70).forEach(([a, b], i) => { if (i) { const p = P(X1, 70, (a + b) / 2); text('?', p[0], p[1], 34, C.bad, 900); } });
    Q4(70).forEach(([a, b]) => { const p = P(X2, 70, (a + b) / 2); text('?', p[0], p[1], 34, C.bad, 900); }); });
  const t2 = wt('idea2', /straight/i), t3 = wt('idea3', /opposite/i), t4 = wt('idea3', /Parallel/i);
  A(win(t, t2 - .2, t3, .3, .3), () => { angL(X1, 50, 70, 180, '110°', C.accent, prog(t, t2 - .2, .6), 30, 90);
    S(500, 860, pop(t, wt('idea2', /eighty/i)), () => pill('70° + 110° = 180°', 0, 0, 38, C.accent, '#fff')); });
  A(win(t, t3 - .2, t4, .3, .3), () => { angL(X1, 62, 180, 250, '70°', C.gold, prog(t, t3 - .2, .6), 30, 104);
    S(500, 860, pop(t, t3), () => pill('opposite angles are equal', 0, 0, 36, C.gold, C.ink)); });
  A(prog(t, t4 - .2, .4), () => { angL(X2, 62, 0, 70, '70°', C.gold, prog(t, t4 - .2, .6), 30, 104);
    S(500, 860, pop(t, t4), () => pill('parallel lines copy angles', 0, 0, 36, C.good, '#fff')); });
}
function why(t) {
  const O = [500, 430], t4 = wt('why4', /Slide/i);
  A(1 - prog(t, t4 - .4, .4), () => {
    lineD(O, 30, 330, 330, 6, C.ink); lineD(O, 150, 330, 330, 6, C.ink); dot(...O, 8);
    const tt = wt('why1', /top/i), tl = wt('why1', /left/i), tb = wt('why2', /bottom/i);
    angL(O, 80, 30, 150, 'top', C.gold, prog(t, tt - .2, .6), 30, 122);
    angL(O, 60, 150, 210, 'left', C.accent, prog(t, tl - .2, .6), 30, 112);
    angL(O, 80, 210, 330, 'bottom', C.gold, prog(t, tb - .2, .6), 30, 122);
    pillAt('top + left = 180°', 500, 720, t, wt('why1', /straight/i), 34, C.accent, '#fff');
    pillAt('bottom + left = 180°', 500, 800, t, wt('why2', /straight/i), 34, C.accent, '#fff');
    pillAt('top = bottom', 500, 880, t, wt('why3', /equal/i), 36, C.good, '#fff');
  });
  A(prog(t, t4 - .2, .4), () => {
    const [X1, X2] = streets(t, t4 - .3, 60, 560), k = easeInOut(prog(t, t4 + .4, 2.2)), M = mid(X1, X2, k);
    angL(X1, 62, 0, 60, '60°', C.gold, 1, 30, 104);
    A(.9, () => { line([[M[0] - 150, M[1]], [M[0] + 150, M[1]]], 4, C.gold, [10, 8]); });
    angL(M, 62, 0, 60, '', C.gold, 1);
    A(prog(k, .98, .02), () => { angL(X2, 62, 0, 60, '60°', C.gold, 1, 30, 104); S(500, 860, pop(t, t4 + 2.6), () => pill('the angle is copied', 0, 0, 36, C.good, '#fff')); });
  });
}
function ex1(t) {
  const O = [500, 470];
  lineD(O, 0, 360, 360, 6, C.ink, prog(t, T('a1'), .6)); lineD(O, 40, 330, 330, 6, BLUE, prog(t, T('a1') + .3, .6));
  angL(O, 80, 0, 40, '40°', C.gold, prog(t, wt('a1', /forty/i) - .2, .6), 30, 128);
  angL(O, 60, 40, 180, '140°', C.accent, prog(t, wt('a2', /hundred/i, 1) - .2, .6), 30, 104);
  const t3 = wt('a3', /match/i);
  angL(O, 80, 180, 220, '40°', C.gold, prog(t, t3 - .2, .6), 30, 128);
  angL(O, 60, 220, 360, '140°', C.accent, prog(t, t3 + .3, .6), 30, 104);
}
function ex2(t) {
  const [X1, X2] = streets(t, T('b1'), 70);
  angL(X1, 62, 0, 70, '70°', C.gold, prog(t, wt('b1', /seventy/i) - .2, .6), 30, 104);
  angL(X2, 62, 0, 70, '70°', C.gold, prog(t, wt('b2', /seventy/i) - .2, .6), 30, 104);
  angL(X2, 50, 70, 180, '110°', C.accent, prog(t, wt('b3', /hundred/i) - .2, .6), 30, 92);
  const t8 = wt('b3', /eight/i);
  [[X1, 70, 180, 1], [X1, 180, 250, 0], [X1, 250, 360, 1], [X2, 180, 250, 0], [X2, 250, 360, 1]].forEach(([X, a, b, big], i) =>
    angL(X, big ? 50 : 62, a, b, big ? '110°' : '70°', big ? C.accent : C.gold, prog(t, t8 - .3 + i * .15, .5), 30, big ? 92 : 104));
}
function yourTurn(t) {
  const [X1, X2] = streets(t, T('try'), 115);
  angL(X1, 50, 0, 115, '115°', C.gold, prog(t, wt('try', /fifteen/i) - .2, .6), 30, 92);
  const tq = wt('try2', /bottom/i), t1 = wt('ans1', /fifteen/i);
  A(win(t, tq, t1, .3, .3), () => Q4(115).forEach(([a, b]) => { const p = P(X2, 66, (a + b) / 2); text('?', p[0], p[1], 34, C.bad, 900); }));
  angL(X2, 50, 0, 115, '115°', C.gold, prog(t, t1 - .2, .6), 30, 92);
  angL(X2, 62, 115, 180, '65°', C.good, prog(t, wt('ans2', /sixty/i) - .2, .6), 30, 104);
}
const DRAW = { hook: idea, why1: why, a1: ex1, b1: ex2, try: yourTurn };
""")

# ---------------------------------------------------------------- geo-02 triangle angle sum
video(id="geo-02", slug="triangle-angle-sum", kind="concept", num=2, title="Why a Triangle's Angles Add to 180°",
  idea="Three angles make a straight line", topic="the triangle angle sum and the exterior angle",
  big="the three angles of any triangle fit together on a straight line, so they add to 180°, and an exterior angle equals the two far inside angles.",
  tags=["triangle angle sum", "exterior angle", "triangles", "angles", "180 degrees", "angle chasing"],
  lines=[("hook", "Every triangle you will ever draw, skinny or wide, has the same angle total. What is it, and why?"),
         ("idea1", "Here's the big idea. The three angles inside any triangle always add up to one hundred eighty degrees."),
         ("idea2", "And here's a bonus. Stretch one side past a corner. The outside angle you make is called an exterior angle."),
         ("idea3", "An exterior angle equals the two far inside angles added together. You don't need the third angle first!"),
         ("why1", "Now, why one hundred eighty? Try this. Tear off the three corners of a paper triangle."),
         ("why2", "Line the three corners up, point to point. They fit together perfectly along a straight line."),
         ("why3", "A straight line is one hundred eighty degrees, so the three angles add to one hundred eighty. Every time."),
         ("why4", "Now, the exterior angle. The outside angle and the inside angle next to it also make a straight line."),
         ("why5", "Both groups make one eighty with the same neighbor. So the outside angle equals the two far angles together."),
         ("a1", "Example one. A triangle has angles of fifty and sixty degrees. What is the third angle?"),
         ("a2", "Fifty plus sixty is one hundred ten. Then one hundred eighty minus one hundred ten leaves seventy degrees."),
         ("a3", "We didn't measure anything. In a triangle, two angles are always enough to find the third."),
         ("b1", "Example two. The two far angles of a triangle are forty five and seventy degrees. Find the exterior angle at the third corner."),
         ("b2", "We don't need the third angle. Just add the far angles. Forty five plus seventy is one hundred fifteen degrees."),
         ("b3", "Let's check. The inside angle there is sixty five, and sixty five plus one fifteen makes a straight line. It works!"),
         ("m1", "A common mistake: adding the inside angle right next to the exterior angle. The exterior angle equals the two far angles."),
         ("m2", "Another trap: thinking bigger triangles have bigger totals. Tiny or huge, the angles always add to one hundred eighty."),
         ("try", "Now, your turn. A triangle has angles of thirty five and eighty five degrees at two of its corners."),
         ("try2", "Now, find the third angle, and the exterior angle at that third corner."),
         ("pause", "Pause the video now and try it yourself!"),
         ("ans1", "Okay, thirty five plus eighty five is one hundred twenty, so the third angle is sixty degrees."),
         ("ans2", "And the exterior angle there is the sum of the far angles. That's one hundred twenty degrees."),
         ("recap", "Let's recap. Inside angles add to one hundred eighty. An exterior angle equals the two far inside angles added together."),
         ("cta", CTA_LINE)],
  scenes=[dict(from_="hook", section="THE IDEA", head="The angle total of every triangle", items=[
              dict(at="hook", word="total", kind="note", text="Skinny or wide: same angle total?"),
              dict(at="idea1", word="eighty", kind="bullet", text="Inside angles add to 180°"),
              dict(at="idea2", word="exterior", kind="bullet", text="Exterior angle: stretch a side past a corner"),
              dict(at="idea3", word="far", kind="good", text="Exterior angle = the two far inside angles")]),
          dict(from_="why1", section="WHY IT WORKS", head="Tear off the corners", items=[
              dict(at="why1", word="Tear", text="Tear off the three corners"),
              dict(at="why2", word="straight", text="They fill a straight line"),
              dict(at="why3", word="Every", kind="good", text="So they add to 180°"),
              dict(at="why5", word="equals", kind="good", text="Outside angle = the two far angles")]),
          dict(from_="a1", section="EXAMPLE 1", head="Find the third angle", items=[
              dict(at="a1", word="sixty", kind="bullet", text="Angles 50° and 60°"),
              dict(at="a2", word="seventy", text="180° − 110° = 70°"),
              dict(at="a3", word="enough", kind="good", text="Two angles give you the third")]),
          dict(from_="b1", section="EXAMPLE 2", head="Exterior angle, no third angle needed", items=[
              dict(at="b1", word="seventy", kind="bullet", text="Far angles 45° and 70°"),
              dict(at="b2", word="fifteen", text="Exterior = 45° + 70° = 115°"),
              dict(at="b3", word="works", kind="good", text="65° + 115° = 180° ✓")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[
              dict(at="m1", word="next", kind="warn", text="✗ Using the inside angle next to the exterior angle"),
              dict(at="m2", word="bigger", kind="warn", text="✗ Bigger triangle, bigger total?  No: always 180°")]),
          dict(from_="try", section="YOUR TURN", pause=True, items=[
              dict(at="try", word="eighty", kind="bullet", text="Angles 35° and 85°"),
              dict(at="try2", word="exterior", kind="bullet", text="Third angle? Exterior angle there?"),
              dict(at="ans1", word="sixty", text="Third angle: 60°"),
              dict(at="ans2", word="twenty", kind="answer", text="Exterior angle: 120°")]),
          dict(from_="recap", section="RECAP", items=[
              dict(at="recap", word="eighty", kind="good", text="Inside angles: 180° in every triangle"),
              dict(at="recap", word="together", kind="note", text="Exterior angle = sum of the two far inside angles")])],
  sfx=[("why2", "Line", "whoosh"), ("why3", "Every", "chime")],
  js=r"""
function abc(Ap, Bp, Cp, k, fill = 'rgba(107,63,196,.10)') { tri([Ap, Bp, Cp], k, fill, C.ink, 5); }
function idea(t) {
  const Ap = [200, 700], Bp = [760, 700], Cp = triFrom(Ap, Bp, 55, 65), k = prog(t, T('hook'), .8);
  abc(Ap, Bp, Cp, k);
  const ta = wt('idea1', /angles/i);
  angAt(Ap, Bp, Cp, 60, '55°', C.gold, prog(t, ta - .2, .6), 30, 100);
  angAt(Bp, Ap, Cp, 60, '65°', C.accent, prog(t, ta, .6), 30, 100);
  angAt(Cp, Ap, Bp, 60, '60°', C.good, prog(t, ta + .2, .6), 30, 100);
  A(win(t, wt('idea1', /eighty/i), T('idea2'), .3, .3), () => S(480, 850, pop(t, wt('idea1', /eighty/i)), () => pill('55° + 65° + 60° = 180°', 0, 0, 38, C.accent, '#fff')));
  const ts = wt('idea2', /Stretch/i), tx = wt('idea2', /exterior/i);
  A(prog(t, ts - .2, .3), () => seg(Bp, [930, 700], prog(t, ts - .2, .6), 5, C.ink, [12, 10]));
  angL(Bp, 80, 0, 115, '115°', BLUE, prog(t, tx - .2, .6), 32, 122);
  pillAt('115° = 55° + 60°', 480, 850, t, wt('idea3', /together/i), 38, C.good, '#fff');
}
function why(t) {
  const Ap = [260, 580], Bp = [700, 580], Cp = triFrom(Ap, Bp, 50, 70), Q = [480, 830], r = 100;
  const tt = wt('why1', /Tear/i), tl = wt('why2', /Line/i), t4 = T('why4');
  abc(Ap, Bp, Cp, 1, 'rgba(0,0,0,0)');
  const k = easeInOut(prog(t, tl, 1.6)), gone = 1 - prog(t, t4 - .3, .4);
  const W = [[Ap, 0, 50, C.gold, 0], [Cp, 230, 290, C.good, 50], [Bp, 110, 180, C.accent, 110]];
  A(prog(t, tt, .4) * gone, () => W.forEach(([V, d0, d1, col, e0]) => { const p = mid(V, Q, k), s = lerp(d0, e0, k); wedge(p, r, s, s + d1 - d0, col, C.ink); }));
  A(prog(t, tl + .4, .4) * gone, () => line([[200, Q[1]], [760, Q[1]]], 5, C.ink));
  A(prog(t, tt, .4) * (1 - k) * gone, () => { [[Ap, 0, 50], [Cp, 230, 290], [Bp, 110, 180]].forEach(([V, a, b]) => arcA(V, r, a, b, C.ink, 1, 2, 0)); });
  A(win(t, wt('why3', /straight/i), t4, .3, .3), () => S(480, 920, pop(t, wt('why3', /straight/i)), () => pill('one straight line = 180°', 0, 0, 34, C.good, '#fff')));
  const kx = prog(t, t4 - .2, .5);
  A(kx, () => { line([Bp, [900, 580]], 5, C.ink, [12, 10]); arcA(Bp, 80, 0, 70, BLUE, 1); arcA(Bp, 60, 70, 180, C.accent, 1);
    lab('outside', P(Bp, 140, 30), BLUE, 30); lab('inside', P(Bp, 104, 150), C.accent, 28); });
  A(prog(t, wt('why5', /far/i) - .2, .4), () => { angAt(Ap, Bp, Cp, 60, '', C.gold, 1); angAt(Cp, Ap, Bp, 60, '', C.good, 1);
    S(480, 820, pop(t, wt('why5', /far/i)), () => pill('outside = far angle + far angle', 0, 0, 34, C.good, '#fff')); });
}
function ex1(t) {
  const Ap = [200, 700], Bp = [760, 700], Cp = triFrom(Ap, Bp, 50, 60);
  abc(Ap, Bp, Cp, prog(t, T('a1'), .8));
  angAt(Ap, Bp, Cp, 60, '50°', C.gold, prog(t, wt('a1', /fifty/i) - .2, .6), 30, 100);
  angAt(Bp, Ap, Cp, 60, '60°', C.accent, prog(t, wt('a1', /sixty/i) - .2, .6), 30, 100);
  const t7 = wt('a2', /seventy/i);
  A(win(t, wt('a1', /third/i), t7, .3, .2), () => { const p = P(Cp, 80, 270); text('?', p[0], p[1] + 20, 40, C.bad, 900); });
  angAt(Cp, Ap, Bp, 50, '70°', C.good, prog(t, t7 - .2, .6), 30, 92);
  pillAt('50° + 60° + 70° = 180°  ✓', 480, 850, t, wt('a3', /enough/i), 36, C.good, '#fff');
}
function ex2(t) {
  const Ap = [160, 660], Bp = [700, 660], Cp = triFrom(Ap, Bp, 45, 65);
  abc(Ap, Bp, Cp, prog(t, T('b1'), .8));
  A(prog(t, T('b1') + .4, .4), () => line([Bp, [900, 660]], 5, C.ink, [12, 10]));
  angAt(Ap, Bp, Cp, 64, '45°', C.gold, prog(t, wt('b1', /forty/i) - .2, .6), 30, 110);
  angAt(Cp, Ap, Bp, 56, '70°', C.good, prog(t, wt('b1', /seventy/i) - .2, .6), 30, 96);
  const tx = wt('b1', /exterior/i), t15 = wt('b2', /fifteen/i);
  arcA(Bp, 80, 0, 115, BLUE, prog(t, tx - .2, .6));
  A(win(t, tx, t15, .3, .2), () => lab('?', P(Bp, 124, 57), C.bad, 40));
  A(prog(t, t15 - .2, .4), () => lab('115°', P(Bp, 128, 57), BLUE, 32));
  angL(Bp, 50, 115, 180, '65°', C.accent, prog(t, wt('b3', /sixty/i) - .2, .6), 28, 88);
}
function yourTurn(t) {
  const Ap = [160, 690], Bp = [720, 690], Cp = triFrom(Ap, Bp, 35, 85), Xp = P(Cp, 120, 35);
  abc(Ap, Bp, Cp, prog(t, T('try'), .8));
  angAt(Ap, Bp, Cp, 80, '35°', C.gold, prog(t, wt('try', /thirty/i) - .2, .6), 30, 128);
  angAt(Bp, Ap, Cp, 56, '85°', C.accent, prog(t, wt('try', /eighty/i) - .2, .6), 30, 96);
  const tq = wt('try2', /third/i), tx = wt('try2', /exterior/i), t1 = wt('ans1', /sixty/i), t2 = wt('ans2', /twenty/i);
  A(prog(t, tx - .2, .4), () => line([Cp, Xp], 5, C.ink, [12, 10]));
  angAt(Cp, Ap, Bp, 46, '', C.good, prog(t, tq - .2, .6));
  angAt(Cp, Xp, Bp, 62, '', BLUE, prog(t, tx - .2, .6));
  const [c0, c1] = span(Cp, Ap, Bp), [x0, x1] = span(Cp, Xp, Bp);
  A(win(t, tq, t1, .3, .2), () => lab('?', P(Cp, 84, (c0 + c1) / 2), C.bad, 36));
  A(win(t, tx, t2, .3, .2), () => lab('?', P(Cp, 100, (x0 + x1) / 2), C.bad, 36));
  A(prog(t, t1 - .2, .4), () => lab('60°', P(Cp, 86, (c0 + c1) / 2), C.good, 28));
  A(prog(t, t2 - .2, .4), () => lab('120°', P(Cp, 108, (x0 + x1) / 2), BLUE, 30));
}
const DRAW = { hook: idea, why1: why, a1: ex1, b1: ex2, try: yourTurn };
""")

# ---------------------------------------------------------------- geo-03 Pythagorean theorem
video(id="geo-03", slug="pythagorean-theorem", kind="concept", num=3, title="The Pythagorean Theorem, Seen with Squares",
  idea="a² + b² = c²", topic="the Pythagorean theorem and the common Pythagorean triples",
  big="in a right triangle, the squares on the two legs add up to the square on the hypotenuse, and a few whole-number triples (3-4-5, 5-12-13, 8-15-17) show up again and again.",
  tags=["Pythagorean theorem", "Pythagorean triples", "right triangles", "hypotenuse", "proof without words", "squares"],
  lines=[("hook", "A ladder leans against a wall. How can you find a length you can't even measure? A right triangle holds the secret."),
         ("idea1", "In a right triangle, the two short sides are called legs. The longest side, across from the right angle, is the hypotenuse."),
         ("idea2", "The Pythagorean theorem says: A squared plus B squared equals C squared, where C is the hypotenuse."),
         ("idea3", "Now, for legs of three and four, nine plus sixteen is twenty five. So the hypotenuse is five."),
         ("why1", "Now, why does it work? Take four copies of the same right triangle, and fit them inside a big square."),
         ("why2", "Arranged like this, they leave a tilted square in the middle. Its side is the hypotenuse, so its area is C squared."),
         ("why3", "Now slide the triangles around inside the same big square. The empty space becomes two squares, A squared and B squared."),
         ("why4", "The big square and the triangles didn't change, so neither did the empty space. A squared plus B squared equals C squared."),
         ("a1", "Example one. Some right triangles have whole number sides. They're called Pythagorean triples. Let's meet the famous ones."),
         ("a2", "Three, four, five. Then five, twelve, thirteen. And eight, fifteen, seventeen. Contest problems use them all the time."),
         ("a3", "Multiples work too. Double three, four, five to get six, eight, ten. Triple it for nine, twelve, fifteen."),
         ("b1", "Example two. A right triangle has a hypotenuse of thirteen and one leg of five. Let's find the other leg."),
         ("b2", "Now, thirteen squared is one hundred sixty nine. Five squared is twenty five. Subtract to get one hundred forty four."),
         ("b3", "The square root of one hundred forty four is twelve. Or just spot the triple: five, twelve, thirteen!"),
         ("m1", "A common mistake: squaring the legs but treating the longest side like a leg. C must be the side across from the right angle."),
         ("m2", "Another trap: forgetting to square. Three plus four is seven, but the hypotenuse is five. Square first, then add."),
         ("try", "Now, your turn. A ladder twenty six feet long leans against a wall. Its foot is ten feet from the wall."),
         ("try2", "Now, how high up the wall does the ladder reach?"),
         ("pause", "Pause the video now and try it yourself!"),
         ("ans1", "Okay, ten and twenty six are double five and thirteen. It's a doubled five, twelve, thirteen triangle."),
         ("ans2", "So the height is double twelve. The ladder reaches twenty four feet up the wall."),
         ("recap", "Let's recap. In a right triangle, A squared plus B squared equals C squared. Learn the triples to spot answers fast."),
         ("cta", CTA_LINE)],
  scenes=[dict(from_="hook", section="THE IDEA", head="Legs, hypotenuse and three squares", items=[
              dict(at="hook", word="secret", kind="note", text="Find a length you can't measure"),
              dict(at="idea1", word="hypotenuse", kind="bullet", text="Legs a and b, hypotenuse c (across from the right angle)"),
              dict(at="idea2", word="equals", kind="good", text="a² + b² = c²"),
              dict(at="idea3", word="five", n=0, text="3² + 4² = 9 + 16 = 25 = 5²")]),
          dict(from_="why1", section="WHY IT WORKS", head="Same square, same triangles, same empty space", items=[
              dict(at="why1", word="four", text="Four copies inside one big square"),
              dict(at="why2", word="tilted", text="Empty space: one tilted square, c²"),
              dict(at="why3", word="slide", text="Slide them: two squares, a² and b²"),
              dict(at="why4", word="equals", kind="good", text="So a² + b² = c²")]),
          dict(from_="a1", section="EXAMPLE 1", head="Triples to know by heart", items=[
              dict(at="a2", word="Three", kind="bullet", text="3, 4, 5"),
              dict(at="a2", word="twelve", kind="bullet", text="5, 12, 13"),
              dict(at="a2", word="fifteen", kind="bullet", text="8, 15, 17"),
              dict(at="a3", word="Double", kind="good", text="Multiples work: 6, 8, 10 and 9, 12, 15")]),
          dict(from_="b1", section="EXAMPLE 2", head="Find a missing leg", items=[
              dict(at="b1", word="five", kind="bullet", text="Hypotenuse 13, leg 5"),
              dict(at="b2", word="Subtract", text="13² − 5² = 169 − 25 = 144"),
              dict(at="b3", word="twelve", n=0, kind="good", text="√144 = 12   (5, 12, 13)")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[
              dict(at="m1", word="longest", kind="warn", text="✗ c must be the side across from the right angle"),
              dict(at="m2", word="seven", kind="warn", text="✗ 3 + 4 = 7?  Square first: 9 + 16 = 25, so c = 5")]),
          dict(from_="try", section="YOUR TURN", pause=True, items=[
              dict(at="try", word="twenty", kind="bullet", text="Ladder 26 ft, foot 10 ft from the wall"),
              dict(at="try2", word="high", kind="bullet", text="How high does it reach?"),
              dict(at="ans1", word="double", text="10, ?, 26 = 2 × (5, 12, 13)"),
              dict(at="ans2", word="twenty", kind="answer", text="24 feet")]),
          dict(from_="recap", section="RECAP", items=[
              dict(at="recap", word="equals", kind="good", text="a² + b² = c²  (c across from the right angle)"),
              dict(at="recap", word="triples", kind="note", text="Know 3-4-5, 5-12-13, 8-15-17 and their multiples")])],
  sfx=[("why3", "slide", "whoosh"), ("why4", "equals", "chime")],
  js=r"""
function ladder(t, t0, foot, h, u, kq) {
  const W = 760, G = 760, F = [W - foot * u, G], Tp = [W, G - h * u];
  A(prog(t, t0, .5), () => { line([[200, G], [880, G]], 5, C.ink); ctx.fillStyle = '#d9d3e6'; ctx.fillRect(W, G - 520, 40, 520); line([[W, G - 520], [W, G]], 5, C.ink); });
  A(prog(t, t0 + .3, .5), () => { line([F, Tp], 12, ORANGE); for (let i = 1; i < 9; i++) { const p = mid(F, Tp, i / 9), q = P(p, 16, dirOf(F, Tp) + 90), r = P(p, 16, dirOf(F, Tp) - 90); line([q, r], 4, ORANGE); } });
  return [F, Tp, [W, G]];
}
function idea(t) {
  const t1 = T('idea1');
  A(1 - prog(t, t1 - .3, .4), () => { const [F, Tp, Wb] = ladder(t, T('hook'), 7, 8, 50); A(prog(t, wt('hook', /measure/i), .4), () => lab('?', [Wb[0] + 70, (Tp[1] + Wb[1]) / 2], C.bad, 48)); });
  const R = [380, 640], Bp = [620, 640], Tp = [380, 460];
  A(prog(t, t1 - .1, .4), () => {
    tri([R, Bp, Tp], 1, 'rgba(242,183,5,.35)', C.ink, 5); rA(R, 0, 22);
    const th = wt('idea1', /hypotenuse/i), t2 = wt('idea2', /equals/i);
    const t3s = wt('idea3', /three/i);
    A(win(t, wt('idea1', /legs/i), t2, .3, .3), () => { lab('leg', [R[0] - 50, 550], C.accent, 30); lab('leg', [500, 680], C.accent, 30); });
    A(win(t, th - .2, t2, .3, .3), () => sideLab('hypotenuse', Tp, Bp, 78, BLUE, 28));
    A(win(t, t2 - .2, t3s, .3, .3), () => { lab('a', [R[0] - 32, 550], C.accent, 36); lab('b', [500, 676], C.accent, 36); sideLab('c', Tp, Bp, 32, BLUE, 36); });
  });
  const t3 = wt('idea3', /three/i), t25 = wt('idea3', /twenty/i);
  A(prog(t, t3 - .2, .5), () => { ctx.fillStyle = 'rgba(107,63,196,.16)'; ctx.fillRect(200, 460, 180, 180); gridP([200, 460], [180, 0], [0, 180], 3, 3, C.accent, 2); lab('9', [290, 550], C.accent, 44); });
  A(prog(t, wt('idea3', /four/i) - .2, .5), () => { ctx.fillStyle = 'rgba(107,63,196,.16)'; ctx.fillRect(380, 640, 240, 240); gridP([380, 640], [240, 0], [0, 240], 4, 4, C.accent, 2); lab('16', [500, 760], C.accent, 44); });
  A(prog(t, t25 - .3, .5), () => { const q = [[380, 460], [620, 640], [800, 400], [560, 220]]; poly(q, 'rgba(47,111,214,.16)', null); gridP([380, 460], [240, 180], [180, -240], 5, 5, BLUE, 2); lab('25', [590, 430], BLUE, 48); });
  pillAt('9 + 16 = 25', 790, 760, t, t25, 36, C.good, '#fff');
}
function why(t) {
  const u = 90, a = 3, b = 4, s = 7, x0 = 195, y0 = 195, Q = (x, y) => [x0 + x * u, y0 + y * u];
  const T1 = [[0, 0], [a, 0], [0, b]], T2 = [[s, 0], [a, 0], [s, a]], T3 = [[s, s], [b, s], [s, a]], T4 = [[0, s], [b, s], [0, b]];
  const M = [[0, a], [0, 0], [-b, 0], [a, -b]], k = easeInOut(prog(t, wt('why3', /slide/i), 1.8));
  A(prog(t, T('why1'), .4), () => { ctx.fillStyle = 'rgba(107,63,196,.14)'; ctx.fillRect(x0, y0, s * u, s * u); line([Q(0, 0), Q(s, 0), Q(s, s), Q(0, s), Q(0, 0)], 6, C.ink); });
  const t4 = wt('why1', /four/i);
  [T1, T2, T3, T4].forEach((tr, i) => A(prog(t, t4 + i * .2, .3), () => poly(tr.map(([x, y]) => Q(x + M[i][0] * k, y + M[i][1] * k)), 'rgba(242,183,5,.9)', C.ink, 4)));
  A(prog(t, wt('why2', /squared/i) - .2, .4) * (1 - prog(t, wt('why3', /slide/i), .3)), () => lab('c²', Q(3.5, 3.5), BLUE, 60));
  A(prog(k, .9, .1), () => { lab('a²', Q(1.5, 1.5), C.accent, 60); lab('b²', Q(5, 5), C.accent, 64); });
  pillAt('a² + b² = c²', 510, 885, t, wt('why4', /equals/i), 40, C.good, '#fff');
}
function rt(R, h, v, k, labs, col = 'rgba(242,183,5,.35)') {
  const Bp = [R[0] + h, R[1]], Tp = [R[0], R[1] - v];
  A(k, () => { poly([R, Bp, Tp], col, C.ink, 4); rA(R, 0, 16); text(labs[0], R[0] - 24, R[1] - v / 2, 30, C.accent, 900); text(labs[1], R[0] + h / 2, R[1] + 30, 30, C.accent, 900); sideLab(labs[2], Tp, Bp, 28, BLUE, 30); });
}
function ex1(t) {
  rt([110, 470], 220, 165, prog(t, wt('a2', /Three/i) - .2, .4), ['3', '4', '5']);
  rt([400, 470], 240, 100, prog(t, wt('a2', /twelve/i) - .2, .4), ['5', '12', '13']);
  rt([680, 470], 240, 128, prog(t, wt('a2', /fifteen/i) - .2, .4), ['8', '15', '17']);
  textAt('3, 4, 5  × 2  →  6, 8, 10', 510, 620, t, wt('a3', /Double/i), 40, C.good, 900);
  textAt('3, 4, 5  × 3  →  9, 12, 15', 510, 720, t, wt('a3', /Triple/i), 40, C.good, 900);
}
function ex2(t) {
  const R = [280, 660], Bp = [760, 660], Tp = [280, 460];
  tri([R, Bp, Tp], prog(t, T('b1'), .6), 'rgba(242,183,5,.35)', C.ink, 5); A(prog(t, T('b1'), .6), () => rA(R, 0, 22));
  A(prog(t, wt('b1', /thirteen/i) - .2, .4), () => sideLab('13', Tp, Bp, 34, BLUE, 36));
  A(prog(t, wt('b1', /five/i) - .2, .4), () => lab('5', [R[0] - 34, 560], C.accent, 36));
  const t12 = wt('b3', /twelve/i);
  A(win(t, wt('b1', /other/i), t12, .3, .2), () => lab('?', [520, 702], C.bad, 40));
  A(prog(t, t12 - .1, .4), () => S(520, 706, pop(t, t12 - .1), () => pill('12', 0, 0, 32, C.good, '#fff')));
  textAt('13² − 5² = 169 − 25 = 144', 510, 820, t, wt('b2', /Subtract/i), 40, C.ink, 900);
}
function yourTurn(t) {
  const [F, Tp, Wb] = ladder(t, T('try'), 10, 24, 20);
  A(prog(t, wt('try', /twenty/i) - .2, .4), () => sidePill('26', F, Tp, 44, 1, ORANGE, '#fff', 30));
  A(prog(t, wt('try', /ten/i) - .2, .4), () => S((F[0] + Wb[0]) / 2, Wb[1] + 40, 1, () => pill('10', 0, 0, 30, C.accent, '#fff')));
  const t24 = wt('ans2', /twenty/i);
  A(win(t, wt('try2', /high/i), t24, .3, .2), () => lab('?', [Wb[0] + 80, (Tp[1] + Wb[1]) / 2], C.bad, 48));
  A(prog(t, t24 - .1, .4), () => S(Wb[0] + 80, (Tp[1] + Wb[1]) / 2, pop(t, t24 - .1), () => pill('24', 0, 0, 34, C.good, '#fff')));
  textAt('10, ?, 26  =  2 × (5, 12, 13)', 420, 860, t, wt('ans1', /double/i), 36, C.ink, 900);
}
const DRAW = { hook: idea, why1: why, a1: ex1, b1: ex2, try: yourTurn };
""")

# ---------------------------------------------------------------- geo-04 similar triangles
video(id="geo-04", slug="similar-triangles", kind="concept", num=4, title="Similar Triangles: Same Shape, Different Size",
  idea="Same angles, same shape", topic="similar triangles and scale factors",
  big="triangles with the same angles are similar: every side is multiplied by one scale factor, so matching sides have equal ratios (and areas grow by the factor squared).",
  tags=["similar triangles", "scale factor", "ratios", "proportions", "shadows", "indirect measurement"],
  lines=[("hook", "How tall is a tree you can't climb? A short pole and two shadows can tell you, thanks to similar triangles."),
         ("idea1", "Two triangles are similar when they have the same three angles. They're the same shape, just a different size."),
         ("idea2", "Then every side is multiplied by the same number, called the scale factor. If one side doubles, every side doubles."),
         ("idea3", "So matching sides make equal ratios. Small side over big side is the same for every pair."),
         ("why1", "Now, why does the same shape mean the same scale? Draw a triangle, then a line across it, parallel to the bottom."),
         ("why2", "The parallel line copies the bottom angles. So the small top triangle has the same three angles as the big one."),
         ("why3", "Now, zoom the small triangle up from the top corner. It grows until it fits the big triangle exactly."),
         ("why4", "Zooming stretches every length by the same factor. That's why matching sides keep the same ratio."),
         ("a1", "Example one. A small triangle has sides three, four, and five. In a similar big triangle, the shortest side is nine."),
         ("a2", "Nine over three is three, so the scale factor is three. Every side triples."),
         ("a3", "So the other sides are four times three, twelve, and five times three, fifteen."),
         ("b1", "Example two, the tree. A pole two meters tall casts a three meter shadow. The tree's shadow is fifteen meters."),
         ("b2", "The sun's rays hit both at the same angle, and both stand straight up. So the two triangles are similar."),
         ("b3", "The tree's shadow is five times longer, so the tree is five times taller. Five times two is ten meters."),
         ("m1", "A common mistake: matching the wrong sides. Always pair sides across from equal angles, like shortest with shortest."),
         ("m2", "Another trap: area. If every side doubles, the area doesn't just double. It grows two times two, which is four times."),
         ("try", "Now, your turn. A fence post one meter tall casts a shadow two meters long."),
         ("try2", "At the same moment, a tall pole with a flag casts a shadow fourteen meters long. How tall is that pole?"),
         ("pause", "Pause the video now and try it yourself!"),
         ("ans1", "Okay, the shadows give a scale factor of fourteen over two, which is seven."),
         ("ans2", "So the tall pole is seven times taller than the post. It's seven meters tall."),
         ("recap", "Let's recap. Same angles means similar triangles. Find the scale factor from one matching pair, then use it on every side."),
         ("cta", CTA_LINE)],
  scenes=[dict(from_="hook", section="THE IDEA", head="Same angles → same shape", items=[
              dict(at="hook", word="tree", kind="note", text="How tall is a tree you can't climb?"),
              dict(at="idea1", word="angles", kind="bullet", text="Similar: the same three angles"),
              dict(at="idea2", word="factor", kind="bullet", text="Every side × the same scale factor"),
              dict(at="idea3", word="ratios", kind="good", text="3/6 = 4/8 = 5/10")]),
          dict(from_="why1", section="WHY IT WORKS", head="A parallel line cuts off a mini copy", items=[
              dict(at="why1", word="parallel", text="Draw a line parallel to the bottom"),
              dict(at="why2", word="copies", text="It copies the bottom angles"),
              dict(at="why3", word="zoom", text="Zoom the small triangle up"),
              dict(at="why4", word="same", kind="good", text="Every length × the same factor")]),
          dict(from_="a1", section="EXAMPLE 1", head="Find the scale factor first", items=[
              dict(at="a1", word="nine", kind="bullet", text="3-4-5 triangle; similar one has shortest side 9"),
              dict(at="a2", word="factor", text="Scale factor 9 ÷ 3 = 3"),
              dict(at="a3", word="fifteen", kind="good", text="Sides 9, 12, 15")]),
          dict(from_="b1", section="EXAMPLE 2", head="Shadows make similar triangles", items=[
              dict(at="b1", word="fifteen", kind="bullet", text="Pole 2 m, shadow 3 m; tree shadow 15 m"),
              dict(at="b2", word="similar", text="Same sun angle + right angle → similar"),
              dict(at="b3", word="ten", kind="good", text="Factor 15 ÷ 3 = 5, tree = 5 × 2 = 10 m")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[
              dict(at="m1", word="wrong", kind="warn", text="✗ Pairing the wrong sides: match shortest with shortest"),
              dict(at="m2", word="four", kind="warn", text="✗ Sides × 2 means area × 4, not × 2")]),
          dict(from_="try", section="YOUR TURN", pause=True, items=[
              dict(at="try", word="two", kind="bullet", text="Post 1 m tall, shadow 2 m"),
              dict(at="try2", word="fourteen", kind="bullet", text="Flagpole shadow 14 m. Height?"),
              dict(at="ans1", word="seven", text="Scale factor 14 ÷ 2 = 7"),
              dict(at="ans2", word="meters", kind="answer", text="7 meters")]),
          dict(from_="recap", section="RECAP", items=[
              dict(at="recap", word="similar", kind="good", text="Same angles → similar → one scale factor for every side"),
              dict(at="recap", word="every", kind="note", text="Area scales by the factor squared")])],
  sfx=[("why3", "zoom", "whoosh"), ("b3", "ten", "chime")],
  js=r"""
function rt34(R, u, k, labs, fill = 'rgba(242,183,5,.35)') {
  const Bp = [R[0] + 4 * u, R[1]], Tp = [R[0], R[1] - 3 * u];
  A(k, () => { poly([R, Bp, Tp], fill, C.ink, 4); rA(R, 0, 16); if (labs) { text(labs[0], R[0] - 26, R[1] - 1.5 * u, 30, C.accent, 900); text(labs[1], R[0] + 2 * u, R[1] + 30, 30, C.accent, 900); sideLab(labs[2], Tp, Bp, 28, BLUE, 30); } });
  return [R, Bp, Tp];
}
function angs(R, Bp, Tp, k) { angAt(Bp, R, Tp, 44, '', C.gold, k); angAt(Tp, R, Bp, 36, '', C.good, k); }
function idea(t) {
  const ta = wt('idea1', /angles/i), td = wt('idea2', /doubles/i);
  const s = rt34([150, 620], 50, prog(t, T('hook'), .6), prog(t, td, .1) ? ['3', '4', '5'] : null);
  const b = rt34([420, 790], 100, prog(t, T('hook') + .3, .6), prog(t, td, .1) ? ['6', '8', '10'] : null);
  angs(...s, prog(t, ta - .2, .6)); angs(...b, prog(t, ta, .6));
  A(prog(t, td - .2, .4), () => S(300, 330, pop(t, td - .2), () => pill('every side × 2', 0, 0, 36, C.accent, '#fff')));
  pillAt('3/6 = 4/8 = 5/10', 300, 860, t, wt('idea3', /ratios/i), 38, C.good, '#fff');
}
function why(t) {
  const Ap = [150, 720], Bp = [770, 720], Cp = [540, 240], f = .45, D = mid(Cp, Ap, f), E = mid(Cp, Bp, f);
  tri([Ap, Bp, Cp], prog(t, T('why1'), .6), 'rgba(107,63,196,.08)', C.ink, 5);
  seg(D, E, prog(t, wt('why1', /parallel/i) - .2, .7), 5, BLUE);
  A(prog(t, wt('why1', /parallel/i), .4), () => { arrowMark(mid(D, E, .55), 0, BLUE, 18); arrowMark(mid(Ap, Bp, .55), 0, C.ink, 18); });
  const tc = wt('why2', /copies/i), tz = wt('why3', /zoom/i);
  angAt(Ap, Bp, Cp, 60, '', C.gold, prog(t, tc - .2, .6)); angAt(D, E, Cp, 60, '', C.gold, prog(t, tc, .6));
  angAt(Bp, Ap, Cp, 60, '', C.accent, prog(t, tc - .2, .6)); angAt(E, D, Cp, 60, '', C.accent, prog(t, tc, .6));
  A(prog(t, wt('why2', /small/i) - .2, .4), () => poly([Cp, D, E], 'rgba(242,183,5,.45)', null));
  const k = easeInOut(prog(t, tz, 2)), g = lerp(f, 1, k), D2 = mid(Cp, Ap, g), E2 = mid(Cp, Bp, g);
  A(prog(t, tz - .2, .3), () => poly([Cp, D2, E2], null, C.good, 6));
  pillAt('every side × the same factor', 460, 860, t, wt('why4', /factor/i), 36, C.good, '#fff');
}
function ex1(t) {
  rt34([140, 560], 35, prog(t, T('a1'), .5), ['3', '4', '5']);
  const R = [410, 820], k = prog(t, wt('a1', /big/i) - .2, .5), u = 35 * 3;
  A(k, () => { poly([R, [R[0] + 4 * u, R[1]], [R[0], R[1] - 3 * u]], 'rgba(47,111,214,.14)', C.ink, 4); rA(R, 0, 20); });
  A(prog(t, wt('a1', /nine/i) - .2, .4), () => lab('9', [R[0] - 30, R[1] - 1.5 * u], C.accent, 34));
  pillAt('× 3', 310, 380, t, wt('a2', /factor/i), 40, C.gold, C.ink);
  A(prog(t, wt('a3', /twelve/i) - .2, .4), () => lab('12', [R[0] + 2 * u, R[1] + 34], C.accent, 34));
  A(prog(t, wt('a3', /fifteen/i) - .2, .4), () => sideLab('15', [R[0], R[1] - 3 * u], [R[0] + 4 * u, R[1]], 34, BLUE, 34));
}
function scene(t, t0, u, poleX, ph, ps, treeX, th, ts, labs) {
  const G = 780, k = prog(t, t0, .6);
  A(k, () => { line([[90, G], [930, G]], 5, C.ink); circle(140, 230, 42, C.gold); });
  A(k, () => { line([[poleX, G], [poleX, G - ph * u]], 8, C.ink); line([[treeX, G], [treeX, G - th * u]], 14, '#8a5a3c');
    circle(treeX, G - th * u + 30, 52, 'rgba(26,127,75,.85)'); circle(treeX - 40, G - th * u + 70, 40, 'rgba(26,127,75,.85)'); circle(treeX + 40, G - th * u + 70, 40, 'rgba(26,127,75,.85)'); });
  A(prog(t, t0 + .4, .5), () => { line([[poleX, G], [poleX + ps * u, G]], 10, '#3b3550'); line([[treeX, G], [treeX + ts * u, G]], 10, '#3b3550'); });
  return G;
}
function shadowTri(x, G, h, s, u, k, col) { if (k <= 0) return; A(k, () => { poly([[x, G], [x + s * u, G], [x, G - h * u]], col, null); line([[x, G - h * u], [x + s * u, G]], 3, C.gold, [10, 8]); }); }
function ex2(t) {
  const u = 30, G = scene(t, T('b1'), u, 130, 2, 3, 400, 10, 15);
  const tp = wt('b1', /pole/i), t3 = wt('b1', /three/i), t15 = wt('b1', /fifteen/i), ts = wt('b2', /similar/i), t10 = wt('b3', /ten/i);
  A(prog(t, tp, .4), () => lab('2 m', [80, G - 30], C.accent, 28)); A(prog(t, t3 - .2, .4), () => lab('3 m', [175, G + 34], C.accent, 28));
  A(prog(t, t15 - .2, .4), () => lab('15 m', [625, G + 34], C.accent, 30));
  A(win(t, t15, t10, .3, .2), () => lab('?', [350, G - 150], C.bad, 48));
  shadowTri(130, G, 2, 3, u, prog(t, ts - .3, .5), 'rgba(242,183,5,.45)'); shadowTri(400, G, 10, 15, u, prog(t, ts - .1, .5), 'rgba(242,183,5,.3)');
  pillAt('× 5', 720, 420, t, wt('b3', /five/i), 40, C.gold, C.ink);
  A(prog(t, t10 - .1, .4), () => S(330, G - 150, pop(t, t10 - .1), () => pill('10 m', 0, 0, 34, C.good, '#fff')));
}
function yourTurn(t) {
  const u = 40, G = 780, k = prog(t, T('try'), .6), px = 120, fx = 330;
  A(k, () => { line([[90, G], [930, G]], 5, C.ink); circle(140, 230, 42, C.gold); line([[px, G], [px, G - u]], 10, '#8a5a3c'); line([[px, G], [px + 2 * u, G]], 10, '#3b3550'); });
  A(prog(t, wt('try', /one/i) - .2, .4), () => lab('1 m', [px - 50, G - 22], C.accent, 26));
  A(prog(t, wt('try', /two/i) - .2, .4), () => lab('2 m', [px + u, G + 34], C.accent, 26));
  const tf = wt('try2', /flag/i), t7 = wt('ans2', /seven/i, 1);
  A(prog(t, tf - .2, .5), () => { line([[fx, G], [fx, G - 7 * u]], 8, C.ink); poly([[fx, G - 7 * u], [fx + 80, G - 7 * u + 26], [fx, G - 7 * u + 52]], C.bad, null); line([[fx, G], [fx + 14 * u, G]], 10, '#3b3550'); });
  A(prog(t, wt('try2', /fourteen/i) - .2, .4), () => lab('14 m', [fx + 7 * u, G + 34], C.accent, 30));
  A(win(t, wt('try2', /tall/i), t7, .3, .2), () => lab('?', [fx - 50, G - 3.5 * u], C.bad, 48));
  pillAt('× 7', 700, 380, t, wt('ans1', /seven/i), 40, C.gold, C.ink);
  A(prog(t, t7 - .1, .4), () => S(fx - 70, G - 3.5 * u, pop(t, t7 - .1), () => pill('7 m', 0, 0, 34, C.good, '#fff')));
}
const DRAW = { hook: idea, why1: why, a1: ex1, b1: ex2, try: yourTurn };
""")

# ---------------------------------------------------------------- geo-05 area tricks
video(id="geo-05", slug="area-tricks", kind="concept", num=5, title="Area Tricks: Same Base, Same Height, Same Area",
  idea="Base and height decide area", topic="area tricks: shared bases and heights, cutting and rearranging",
  big="a triangle's area is half of base times height, so triangles with the same base and height have the same area, and cutting and moving pieces never changes area.",
  tags=["area", "triangle area", "parallelogram", "base and height", "shared height", "rearranging"],
  lines=[("hook", "Can you find an area without measuring a single slanted side? Two clever tricks make hard areas easy."),
         ("idea1", "Trick one. A triangle's area is half of base times height. The height goes straight up from the base, not along a slanted side."),
         ("idea2", "So triangles with the same base and the same height have the same area, no matter how slanted they look."),
         ("idea3", "Now, trick two. Cut a shape into pieces and move them around. The area doesn't change when you rearrange."),
         ("why1", "Now, why half of base times height? Draw a rectangle around the triangle, as wide as the base and as tall as the height."),
         ("why2", "The height line splits the rectangle into two smaller rectangles. A side of the triangle cuts each one in half."),
         ("why3", "So the triangle fills exactly half of each small rectangle. That's half of the whole rectangle."),
         ("why4", "Now, slide the top corner along a line parallel to the base. The height never changes, so the area never changes!"),
         ("a1", "Example one. A parallelogram has a base of eight and a height of five. What is its area?"),
         ("a2", "Cut off the slanted triangle on the left, and slide it over to the right side. Now it's a rectangle!"),
         ("a3", "So the area is base times height. Eight times five is forty. The slanted side doesn't matter at all."),
         ("b1", "Example two. A triangle has an area of twenty four. A line from the top corner splits its base into three and five."),
         ("b2", "Now, both small triangles share the same height. So their areas split the same way as their bases, three to five."),
         ("b3", "Okay, eight parts make twenty four, so each part is three. The two areas are nine and fifteen."),
         ("m1", "A common mistake: using a slanted side as the height. The height must meet the base at a right angle."),
         ("m2", "Another trap: forgetting the half. Base times height gives the whole rectangle. A triangle is only half of it."),
         ("try", "Now, your turn. A rectangle is twelve wide and eight tall. Point P is anywhere on the top side."),
         ("try2", "Now, P is joined to the two bottom corners. What is the area of the shaded triangle?"),
         ("pause", "Pause the video now and try it yourself!"),
         ("ans1", "Okay, the base is the bottom side, twelve. The height is the rectangle's height, eight."),
         ("ans2", "So the area is half of twelve times eight, which is forty eight. Exactly half the rectangle!"),
         ("recap", "Let's recap. Same base and same height means same area. And cut and slide pieces freely, because area never changes."),
         ("cta", CTA_LINE)],
  scenes=[dict(from_="hook", section="THE IDEA", head="Two area tricks", items=[
              dict(at="hook", word="slanted", kind="note", text="Area without measuring slanted sides?"),
              dict(at="idea1", word="half", kind="bullet", text="① Triangle = ½ × base × height"),
              dict(at="idea2", word="same", kind="good", text="Same base + same height → same area"),
              dict(at="idea3", word="Cut", kind="bullet", text="② Cut and rearrange: area stays the same")]),
          dict(from_="why1", section="WHY IT WORKS", head="Half of a rectangle", items=[
              dict(at="why1", word="rectangle", text="Box it in a base × height rectangle"),
              dict(at="why2", word="half", text="Each small rectangle is cut in half"),
              dict(at="why3", word="whole", kind="good", text="Triangle = ½ × rectangle"),
              dict(at="why4", word="slide", kind="good", text="Slide the top along a parallel: same area")]),
          dict(from_="a1", section="EXAMPLE 1", head="Parallelogram → rectangle", items=[
              dict(at="a1", word="five", kind="bullet", text="Base 8, height 5"),
              dict(at="a2", word="slide", text="Cut and slide the slanted piece"),
              dict(at="a3", word="forty", kind="good", text="8 × 5 = 40")]),
          dict(from_="b1", section="EXAMPLE 2", head="Shared height → areas split like bases", items=[
              dict(at="b1", word="five", kind="bullet", text="Area 24, base split 3 and 5"),
              dict(at="b2", word="share", text="Same height → areas in ratio 3 : 5"),
              dict(at="b3", word="fifteen", kind="good", text="24 ÷ 8 = 3 per part → 9 and 15")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[
              dict(at="m1", word="slanted", kind="warn", text="✗ Slanted side as the height: it must meet the base at 90°"),
              dict(at="m2", word="half", kind="warn", text="✗ Forgetting the ½: base × height is the whole rectangle")]),
          dict(from_="try", section="YOUR TURN", pause=True, items=[
              dict(at="try", word="eight", kind="bullet", text="Rectangle 12 × 8, P anywhere on top"),
              dict(at="try2", word="area", kind="bullet", text="Area of the shaded triangle?"),
              dict(at="ans1", word="height", text="Base 12, height 8"),
              dict(at="ans2", word="forty", kind="answer", text="½ × 12 × 8 = 48")]),
          dict(from_="recap", section="RECAP", items=[
              dict(at="recap", word="area", kind="good", text="Same base + same height → same area"),
              dict(at="recap", word="slide", kind="note", text="Cutting and sliding never changes area")])],
  sfx=[("why4", "slide", "whoosh"), ("a2", "slide", "whoosh")],
  js=r"""
function idea(t) {
  const B1 = [180, 700], B2 = [620, 700], H = 330, ts = wt('idea2', /same/i), ke = prog(t, ts, 3);
  const ax = ke > 0 ? 500 + Math.sin(ke * Math.PI * 2) * 260 * (1 - prog(ke, .85, .15)) : 500, Ap = [ax, H];
  tri([B1, B2, Ap], prog(t, T('hook'), .7), 'rgba(242,183,5,.4)', C.ink, 5);
  A(prog(t, wt('idea1', /base/i) - .2, .4), () => lab('base', [400, 744], C.accent, 32));
  A(prog(t, wt('idea1', /height/i) - .2, .4), () => { line([Ap, [ax, 700]], 4, BLUE, [12, 9]); rA([ax, 700], 90, 20, BLUE); lab('height', [ax - 70, 560], BLUE, 30); });
  A(win(t, wt('idea1', /slanted/i) - .2, ts, .3, .3), () => sideLab('not this one', B1, Ap, 96, C.bad, 28));
  A(prog(t, ts - .2, .4), () => line([[100, H], [930, H]], 3, C.muted, [6, 10]));
  pillAt('same base, same height → same area', 480, 860, t, wt('idea2', /area/i), 32, C.good, '#fff');
}
function why(t) {
  const B1 = [200, 700], B2 = [740, 700], tsl = wt('why4', /slide/i), k = prog(t, tsl, 2.6);
  const ax = k > 0 ? 560 + Math.sin(k * Math.PI * 2) * 240 * (1 - prog(k, .85, .15)) : 560, Ap = [ax, 320];
  const tr = wt('why1', /rectangle/i), t2 = wt('why2', /splits/i), th = wt('why2', /half/i);
  A(prog(t, tr - .2, .5), () => { ctx.fillStyle = 'rgba(185,179,200,.25)'; ctx.fillRect(200, 320, 540, 380); line([[200, 320], [740, 320], [740, 700], [200, 700], [200, 320]], 4, C.muted, [12, 9]); });
  tri([B1, B2, Ap], prog(t, T('why1'), .6), 'rgba(242,183,5,.55)', C.ink, 5);
  A(prog(t, t2 - .2, .4), () => { line([Ap, [ax, 700]], 4, BLUE, [12, 9]); rA([ax, 700], 90, 20, BLUE); });
  A(prog(t, th - .2, .4) * (1 - prog(t, tsl - .3, .3)), () => { lab('½', [(200 + ax) / 2 - 40, 420], C.muted, 40); lab('½', [(200 + ax) / 2 + 30, 600], C.ink, 40);
    lab('½', [(ax + 740) / 2 + 40, 420], C.muted, 40); lab('½', [(ax + 740) / 2 - 30, 600], C.ink, 40); });
  A(win(t, wt('why3', /whole/i) - .2, tsl, .3, .3), () => S(470, 860, pop(t, wt('why3', /whole/i)), () => pill('triangle = ½ × rectangle', 0, 0, 36, C.good, '#fff')));
  pillAt('same height → same area', 470, 860, t, wt('why4', /never/i, 1), 36, C.good, '#fff');
}
function ex1(t) {
  const u = 55, x0 = 180, y0 = 700, sh = 2 * u, k = easeInOut(prog(t, wt('a2', /slide/i), 1.4));
  const p = [[x0 + sh, y0 - 5 * u], [x0 + 8 * u + sh, y0 - 5 * u], [x0 + 8 * u, y0], [x0 + sh, y0]];
  A(prog(t, T('a1'), .6), () => { poly(p, 'rgba(242,183,5,.4)', C.ink, 5); });
  const cut = prog(t, wt('a2', /Cut/i) - .2, .4), dx = 8 * u * k;
  A(cut, () => { poly([[x0 + dx, y0], [x0 + sh + dx, y0 - 5 * u], [x0 + sh + dx, y0]], 'rgba(224,122,31,.7)', C.ink, 4); line([[x0 + sh, y0 - 5 * u], [x0 + sh, y0]], 4, BLUE, [12, 9]); });
  A(prog(t, T('a1'), .6) * (1 - cut), () => poly([[x0, y0], [x0 + sh, y0 - 5 * u], [x0 + sh, y0]], 'rgba(242,183,5,.4)', C.ink, 5));
  A(prog(t, wt('a1', /eight/i) - .2, .4), () => lab('8', [x0 + 4 * u + sh / 2, y0 + 36], C.accent, 34));
  A(prog(t, wt('a1', /five/i) - .2, .4), () => { line([[x0 + sh, y0 - 5 * u], [x0 + sh, y0]], 4, BLUE, [12, 9]); lab('5', [x0 + sh - 30, y0 - 2.5 * u], BLUE, 34); });
  pillAt('8 × 5 = 40', 480, 860, t, wt('a3', /forty/i), 40, C.good, '#fff');
}
function ex2(t) {
  const B1 = [160, 700], B2 = [800, 700], D = [400, 700], Ap = [360, 300], ts = wt('b2', /share/i);
  tri([B1, B2, Ap], prog(t, T('b1'), .6), 'rgba(242,183,5,.3)', C.ink, 5);
  A(prog(t, wt('b1', /twenty/i) - .2, .4) * (1 - prog(t, ts, .3)), () => lab('area 24', [430, 560], C.ink, 34));
  seg(Ap, D, prog(t, wt('b1', /line/i) - .2, .6), 5, C.ink);
  A(prog(t, wt('b1', /three/i) - .2, .4), () => lab('3', [280, 740], C.accent, 34));
  A(prog(t, wt('b1', /five/i) - .2, .4), () => lab('5', [600, 740], C.accent, 34));
  A(prog(t, ts - .2, .5), () => { poly([B1, D, Ap], 'rgba(107,63,196,.3)', null); poly([D, B2, Ap], 'rgba(47,111,214,.25)', null); line([Ap, [360, 700]], 4, C.bad, [12, 9]); rA([360, 700], 0, 18, C.bad); });
  A(prog(t, wt('b3', /nine/i) - .2, .4), () => lab('9', [310, 620], C.accent, 44));
  A(prog(t, wt('b3', /fifteen/i) - .2, .4), () => lab('15', [520, 620], BLUE, 44));
}
function yourTurn(t) {
  const u = 50, x0 = 180, y0 = 700, tP = wt('try', /^P$/), kP = prog(t, tP + .3, 2.4), Pp = [470 + Math.sin(kP * Math.PI * 2) * 220 * (1 - prog(kP, .85, .15)), y0 - 8 * u];
  A(prog(t, T('try'), .6), () => { line([[x0, y0], [x0 + 12 * u, y0], [x0 + 12 * u, y0 - 8 * u], [x0, y0 - 8 * u], [x0, y0]], 5, C.ink); });
  A(prog(t, wt('try', /twelve/i) - .2, .4), () => lab('12', [x0 + 6 * u, y0 + 36], C.accent, 34));
  A(prog(t, wt('try', /eight/i) - .2, .4), () => lab('8', [x0 + 12 * u + 34, y0 - 4 * u], C.accent, 34));
  A(prog(t, tP - .2, .4), () => ptN('P', Pp, 90, 34, C.bad));
  tri([[x0, y0], [x0 + 12 * u, y0], Pp], prog(t, wt('try2', /joined/i) - .2, .6), 'rgba(242,183,5,.5)', C.ink, 4);
  A(prog(t, wt('ans1', /height/i) - .2, .4), () => { line([Pp, [Pp[0], y0]], 4, BLUE, [12, 9]); rA([Pp[0], y0], 90, 18, BLUE); });
  pillAt('½ × 12 × 8 = 48', 480, 870, t, wt('ans2', /forty/i), 38, C.good, '#fff');
}
const DRAW = { hook: idea, why1: why, a1: ex1, b1: ex2, try: yourTurn };
""")

# ---------------------------------------------------------------- geo-06 circle angles and tangents
video(id="geo-06", slug="circle-angles-and-tangents", kind="concept", num=6, title="Circle Angles: Inscribed Angles and Tangents",
  idea="An inscribed angle is half its arc", topic="central and inscribed angles, the right angle in a semicircle, and tangent lines",
  big="an angle with its corner on a circle is half of the arc it cuts off, an angle on a diameter is a right angle, and a tangent meets the radius at a right angle.",
  tags=["inscribed angle", "central angle", "circles", "arcs", "tangent line", "Thales theorem"],
  lines=[("hook", "Slide the corner of an angle around a circle, keeping its two ends fixed. Watch closely. The angle never changes size!"),
         ("idea1", "A central angle has its corner at the center of the circle. It's the same size as the arc it cuts off."),
         ("idea2", "An inscribed angle has its corner on the circle itself. It's always half of the arc it cuts off."),
         ("idea3", "And one more rule. A tangent line touches the circle at one point, and it meets the radius there at a right angle."),
         ("why1", "Now, why half? Start with the easy case, where one side of the inscribed angle passes through the center."),
         ("why2", "Draw a radius to the other point. Two radii make an isosceles triangle, so its base angles are equal. Call each one x."),
         ("why3", "The central angle is an exterior angle of that triangle. So it equals x plus x, which is two x."),
         ("why4", "So the inscribed angle is half of the central angle, and half of its arc. Other cases split into two of these."),
         ("a1", "Example one. An inscribed angle cuts off an arc of one hundred degrees. How big is the angle?"),
         ("a2", "It's half the arc, so the angle is fifty degrees. Any corner on the same side of the circle gives fifty degrees too."),
         ("a3", "Here's a famous special case. An angle that cuts off a half circle is half of one hundred eighty. That's a right angle!"),
         ("b1", "Example two. A line touches a circle at point T. The center is O, and point P is on the tangent line."),
         ("b2", "Angle T O P is fifty five degrees. Now, what is angle O P T?"),
         ("b3", "The radius meets the tangent at a right angle. So angle O P T is ninety minus fifty five, which is thirty five degrees."),
         ("m1", "A common mistake: making the inscribed angle equal to its arc. Only a central angle equals its arc. An inscribed angle is half."),
         ("m2", "Another trap: missing the right angle at a tangent point. Whenever you see a tangent, draw the radius to that point."),
         ("try", "Now, your turn. Points A, B, C are on a circle. Arc A B, away from C, is one hundred forty degrees."),
         ("try2", "Now, how big is angle A C B?"),
         ("pause", "Pause the video now and try it yourself!"),
         ("ans1", "Okay, angle A C B has its corner on the circle, so it's an inscribed angle. It's half of its arc."),
         ("ans2", "Half of one hundred forty is seventy. So angle A C B is seventy degrees."),
         ("recap", "Let's recap. Inscribed angles are half their arcs, a half circle gives a right angle, and a tangent is perpendicular to the radius."),
         ("cta", CTA_LINE)],
  scenes=[dict(from_="hook", section="THE IDEA", head="Angles in and around a circle", items=[
              dict(at="hook", word="never", kind="note", text="Corner slides, angle stays the same?"),
              dict(at="idea1", word="center", kind="bullet", text="Central angle = its arc"),
              dict(at="idea2", word="half", kind="good", text="Inscribed angle = ½ of its arc"),
              dict(at="idea3", word="right", kind="bullet", text="Tangent ⟂ radius at the touching point")]),
          dict(from_="why1", section="WHY IT WORKS", head="Two radii make an isosceles triangle", items=[
              dict(at="why1", word="center", text="One side goes through the center"),
              dict(at="why2", word="equal", text="Isosceles: both base angles are x"),
              dict(at="why3", word="two", text="Exterior angle: x + x = 2x"),
              dict(at="why4", word="half", kind="good", text="Inscribed angle = ½ central angle")]),
          dict(from_="a1", section="EXAMPLE 1", head="Half the arc", items=[
              dict(at="a1", word="hundred", kind="bullet", text="Arc 100°"),
              dict(at="a2", word="fifty", kind="good", text="Inscribed angle 50°, from any corner on that side"),
              dict(at="a3", word="right", kind="good", text="Half circle (180°) → right angle")]),
          dict(from_="b1", section="EXAMPLE 2", head="Tangent meets radius at 90°", items=[
              dict(at="b1", word="tangent", kind="bullet", text="Tangent at T, center O, P on the tangent"),
              dict(at="b2", word="fifty", kind="bullet", text="∠TOP = 55°. Find ∠OPT."),
              dict(at="b3", word="right", text="∠OTP = 90°"),
              dict(at="b3", word="thirty", kind="good", text="∠OPT = 90° − 55° = 35°")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[
              dict(at="m1", word="equal", kind="warn", text="✗ Inscribed angle = arc?  No: half the arc"),
              dict(at="m2", word="missing", kind="warn", text="✗ Missing the 90° where a tangent touches")]),
          dict(from_="try", section="YOUR TURN", pause=True, items=[
              dict(at="try", word="forty", kind="bullet", text="Arc AB (away from C) = 140°"),
              dict(at="try2", word="big", kind="bullet", text="∠ACB = ?"),
              dict(at="ans1", word="inscribed", text="Inscribed: half its arc"),
              dict(at="ans2", word="seventy", n=1, kind="answer", text="∠ACB = 70°")]),
          dict(from_="recap", section="RECAP", items=[
              dict(at="recap", word="half", kind="good", text="Inscribed angle = ½ arc · half circle → 90°"),
              dict(at="recap", word="tangent", kind="note", text="Tangent ⟂ radius")])],
  sfx=[("hook", "Slide", "whoosh"), ("a3", "right", "chime")],
  js=r"""
function circ(O, R, k = 1) { if (k <= 0) return; ctx.beginPath(); ctx.arc(O[0], O[1], R, 0, PI2 * easeOut(clamp(k))); ctx.strokeStyle = C.ink; ctx.lineWidth = 5; ctx.stroke(); }
function arcOn(O, R, d0, d1, col, k = 1, w = 12) { if (k <= 0) return; ctx.beginPath(); ctx.arc(O[0], O[1], R, -rad(d0), -rad(d0 + (d1 - d0) * easeOut(clamp(k))), d1 > d0); ctx.strokeStyle = col; ctx.lineWidth = w; ctx.lineCap = 'round'; ctx.stroke(); }
function inAng(V, Ap, Bp, r, s, col, k, size = 30, lr = 0) { seg(V, Ap, k, 5, col); seg(V, Bp, k, 5, col); angAt(V, Ap, Bp, r, s, col, prog(k, .5, .5), size, lr); }
function idea(t) {
  const O = [480, 480], R = 260, a = P(O, R, 220), b = P(O, R, 320);
  circ(O, R, prog(t, T('hook'), .8)); dot(...O, 7);
  arcOn(O, R, 220, 320, C.gold, prog(t, T('hook') + .5, .6));
  A(prog(t, T('hook') + .5, .4), () => { ptN('', a, 220, 0); ptN('', b, 320, 0); });
  const ts = wt('hook', /Slide/i), t1 = T('idea1'), ks = prog(t, ts, 4), dv = 90 + Math.sin(ks * Math.PI * 2) * 55;
  A(1 - prog(t, t1 - .2, .4), () => inAng(P(O, R, dv), a, b, 54, '50°', C.accent, prog(t, ts - .3, .4), 28, 92));
  A(win(t, t1, T('idea3'), .3, .3), () => { inAng(O, a, b, 60, '100°', C.gold, prog(t, wt('idea1', /center/i) - .2, .5), 30, 98);
    lab('arc 100°', P(O, R + 52, 270), C.gold, 30); });
  A(win(t, T('idea2'), T('idea3'), .3, .3), () => inAng(P(O, R, 90), a, b, 54, '50°', C.accent, prog(t, wt('idea2', /circle/i) - .2, .5), 28, 92));
  const t3 = wt('idea3', /tangent/i), Tp = P(O, R, 0);
  A(prog(t, t3 - .2, .4), () => { line([[Tp[0], 200], [Tp[0], 760]], 5, BLUE); seg(O, Tp, prog(t, t3, .5), 5, C.accent); dot(...Tp, 8, BLUE); });
  A(prog(t, wt('idea3', /right/i) - .2, .4), () => rA(Tp, 90, 24, C.bad));
}
function why(t) {
  const O = [480, 480], R = 250, V = P(O, R, 150), Q = P(O, R, 330), B = P(O, R, 250);
  circ(O, R, 1); dot(...O, 7); lab('center', [O[0] + 50, O[1] - 24], C.muted, 24);
  const t1 = T('why1'), t2 = wt('why2', /radius/i), tx = wt('why2', /x/i), t3 = wt('why3', /two/i);
  seg(V, Q, prog(t, t1, .7), 5, C.accent); seg(V, B, prog(t, t1 + .3, .7), 5, C.accent);
  A(prog(t, t1 + .5, .4), () => { dot(...V, 8); dot(...Q, 8); dot(...B, 8); });
  seg(O, B, prog(t, t2 - .2, .6), 6, C.good);
  A(prog(t, t2 + .2, .4), () => { [mid(V, O), mid(O, B)].forEach(m => { line([P(m, 14, dirOf(V, O) + 90), P(m, 14, dirOf(V, O) - 90)], 4, C.good); }); });
  A(prog(t, tx - .3, .4), () => { angAt(V, O, B, 70, 'x', C.gold, 1, 34, 108); angAt(B, O, V, 70, 'x', C.gold, 1, 34, 108); });
  A(prog(t, t3 - .3, .4), () => angAt(O, B, Q, 56, '2x', BLUE, 1, 34, 96));
  pillAt('inscribed = ½ × central', 480, 880, t, wt('why4', /half/i), 34, C.good, '#fff');
}
function ex1(t) {
  const O = [480, 470], R = 250, a = P(O, R, 220), b = P(O, R, 320), t3 = T('a3');
  circ(O, R, prog(t, T('a1'), .6));
  A(1 - prog(t, t3 - .3, .4), () => { arcOn(O, R, 220, 320, C.gold, prog(t, wt('a1', /arc/i) - .2, .6)); A(prog(t, wt('a1', /hundred/i), .4), () => lab('100°', P(O, R + 48, 270), C.gold, 32));
    inAng(P(O, R, 95), a, b, 56, '50°', C.accent, prog(t, wt('a2', /fifty/i) - .3, .5), 28, 94);
    inAng(P(O, R, 150), a, b, 56, '50°', BLUE, prog(t, wt('a2', /Any/i) - .2, .5), 28, 94); });
  A(prog(t, t3 - .2, .4), () => { const L = P(O, R, 180), Rt = P(O, R, 0), V = P(O, R, 115); line([L, Rt], 5, C.ink); dot(...O, 7);
    arcOn(O, R, 180, 360, C.gold, prog(t, t3, .6)); inAng(V, L, Rt, 0, '', C.accent, prog(t, wt('a3', /half/i) - .2, .5)); A(prog(t, wt('a3', /right/i) - .2, .4), () => { rA(V, dirOf(V, Rt), 26, C.bad); S(480, 860, pop(t, wt('a3', /right/i)), () => pill('half circle → 90°', 0, 0, 36, C.good, '#fff')); }); });
}
function ex2(t) {
  const O = [360, 500], R = 180, Tp = P(O, R, 90), Pp = [Tp[0] + R * Math.tan(rad(55)), Tp[1]];
  circ(O, R, prog(t, T('b1'), .6)); A(prog(t, T('b1') + .3, .4), () => ptN('O', O, 225, 34));
  A(prog(t, wt('b1', /touches/i) - .2, .5), () => { line([[140, Tp[1]], [900, Tp[1]]], 5, BLUE); ptN('T', Tp, 120, 36); });
  A(prog(t, wt('b1', /^P$/) - .2, .4), () => ptN('P', Pp, 60, 36));
  A(prog(t, wt('b2', /Angle/i) - .2, .5), () => { line([O, Tp], 5, C.ink); line([O, Pp], 5, C.ink); });
  angAt(O, Tp, Pp, 60, '55°', C.gold, prog(t, wt('b2', /fifty/i) - .2, .5), 30, 96);
  const t35 = wt('b3', /thirty/i);
  A(win(t, wt('b2', /what/i), t35, .3, .2), () => lab('?', P(Pp, 110, 205), C.bad, 40));
  A(prog(t, wt('b3', /right/i) - .2, .4), () => rA(Tp, 270, 24, C.bad));
  angAt(Pp, O, Tp, 74, '35°', C.good, prog(t, t35 - .2, .5), 30, 116);
}
function yourTurn(t) {
  const O = [480, 470], R = 260, a = P(O, R, 200), b = P(O, R, 340), c = P(O, R, 100);
  circ(O, R, prog(t, T('try'), .6));
  A(prog(t, wt('try', /circle/i) - .2, .4), () => { ptN('A', a, 200, 34); ptN('B', b, 340, 34); ptN('C', c, 100, 34); });
  arcOn(O, R, 200, 340, C.gold, prog(t, wt('try', /Arc/i) - .2, .7));
  A(prog(t, wt('try', /forty/i) - .2, .4), () => lab('140°', P(O, R + 50, 270), C.gold, 32));
  const t70 = wt('ans2', /seventy/i, 1);
  inAng(c, a, b, 60, '', C.accent, prog(t, wt('try2', /angle/i) - .2, .5));
  A(win(t, wt('try2', /big/i), t70, .3, .2), () => lab('?', P(c, 104, 270), C.bad, 40));
  A(prog(t, t70 - .2, .4), () => lab('70°', P(c, 104, 270), C.good, 34));
}
const DRAW = { hook: idea, why1: why, a1: ex1, b1: ex2, try: yourTurn };
""")

# ---------------------------------------------------------------- geo-07 coordinates
video(id="geo-07", slug="coordinates-as-a-tool", kind="concept", num=7, title="Coordinates: Turn Geometry into Subtraction",
  idea="Put the shape on a grid", topic="coordinates as a geometry tool: lengths by subtraction and slanted distances by the Pythagorean theorem",
  big="on a grid, flat and upright lengths are just differences of coordinates, and every slanted length is the hypotenuse of a right triangle hiding underneath.",
  tags=["coordinate geometry", "coordinate plane", "distance formula", "Pythagorean theorem", "graphing", "area on a grid"],
  lines=[("hook", "Some geometry problems get much easier the moment you put them on a grid. Let's turn shapes into numbers."),
         ("idea1", "Every point gets an address, an x coordinate and a y coordinate. Go over first, then up."),
         ("idea2", "On the grid, a flat length or an upright length is easy. Just subtract the coordinates."),
         ("idea3", "And a slanted length? Draw the right triangle underneath it, then use the Pythagorean theorem."),
         ("why1", "Now, why does that work? Take two points. The first is at one, one, and the second is at four, five."),
         ("why2", "Go across from the first point, then up. Across is four minus one, three. Up is five minus one, four."),
         ("why3", "Across and up meet at a right angle. So the slanted distance is the hypotenuse of that right triangle."),
         ("why4", "Three, four, five! The distance is five. Every slanted length on a grid hides a right triangle like this."),
         ("a1", "Example one. A rectangle's bottom left corner is at two, one. Its top right corner is at eight, five. What is its area?"),
         ("a2", "The width is eight minus two, which is six. The height is five minus one, which is four."),
         ("a3", "So the area is six times four, twenty four. No ruler needed, just subtraction."),
         ("a4", "Now, the perimeter is just as easy. Six plus four plus six plus four is twenty."),
         ("b1", "Example two. How far apart are the point negative two, negative three and the point four, five?"),
         ("b2", "Across is four minus negative two, which is six. Up is five minus negative three, which is eight."),
         ("b2b", "Notice the negatives. Subtracting a negative is the same as adding, so across is really four plus two."),
         ("b3", "Six, eight, ten is a doubled three, four, five triangle. So the distance is ten."),
         ("m1", "A common mistake: mixing up the order. The x coordinate always comes first, then y. Over, then up."),
         ("m2", "Another trap: adding the across and up lengths. Six plus eight is fourteen, but the straight path is only ten."),
         ("try", "Now, your turn. Find the distance from the point one, two to the point six, fourteen."),
         ("try2", "Now, draw the right triangle underneath, and look for a triple you know."),
         ("pause", "Pause the video now and try it yourself!"),
         ("ans1", "Okay, across is six minus one, which is five. Up is fourteen minus two, which is twelve."),
         ("ans2", "Five, twelve, thirteen! The distance is thirteen."),
         ("recap", "Let's recap. Put the shape on a grid. Subtract for flat and upright lengths, and use a right triangle for slanted ones."),
         ("cta", CTA_LINE)],
  scenes=[dict(from_="hook", section="THE IDEA", head="Shapes become numbers", items=[
              dict(at="hook", word="grid", kind="note", text="Put the problem on a grid"),
              dict(at="idea1", word="address", kind="bullet", text="Point (x, y): over x, then up y"),
              dict(at="idea2", word="subtract", kind="bullet", text="Flat or upright length: subtract"),
              dict(at="idea3", word="slanted", kind="good", text="Slanted length: right triangle + Pythagoras")]),
          dict(from_="why1", section="WHY IT WORKS", head="A right triangle under every slanted segment", items=[
              dict(at="why1", word="five", kind="bullet", text="From (1, 1) to (4, 5)"),
              dict(at="why2", word="Up", n=1, text="Across 4 − 1 = 3, up 5 − 1 = 4"),
              dict(at="why3", word="hypotenuse", text="Slanted distance = hypotenuse"),
              dict(at="why4", word="distance", kind="good", text="√(3² + 4²) = 5")]),
          dict(from_="a1", section="EXAMPLE 1", head="Area by subtraction", items=[
              dict(at="a1", word="area", kind="bullet", text="Corners (2, 1) and (8, 5)"),
              dict(at="a2", word="four", kind="bullet", text="Width 8 − 2 = 6, height 5 − 1 = 4"),
              dict(at="a3", word="twenty", kind="good", text="Area 6 × 4 = 24"),
              dict(at="a4", word="perimeter", kind="bullet", text="Perimeter 6 + 4 + 6 + 4 = 20")]),
          dict(from_="b1", section="EXAMPLE 2", head="Distance with negative coordinates", items=[
              dict(at="b1", word="five", kind="bullet", text="From (−2, −3) to (4, 5)"),
              dict(at="b2", word="eight", kind="bullet", text="Across 4 − (−2) = 6, up 5 − (−3) = 8"),
              dict(at="b2b", word="adding", kind="note", text="Minus a negative = plus"),
              dict(at="b3", word="ten", n=1, kind="good", text="6-8-10 triangle: distance 10")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[
              dict(at="m1", word="order", kind="warn", text="✗ Mixing up the order: (x, y) is over, then up"),
              dict(at="m2", word="adding", kind="warn", text="✗ Adding across + up: 6 + 8 = 14, but the straight path is 10")]),
          dict(from_="try", section="YOUR TURN", pause=True, items=[
              dict(at="try", word="fourteen", kind="bullet", text="Distance from (1, 2) to (6, 14)?"),
              dict(at="try2", word="triple", kind="bullet", text="Draw the right triangle underneath"),
              dict(at="ans1", word="twelve", text="Across 5, up 12"),
              dict(at="ans2", word="thirteen", n=1, kind="answer", text="Distance 13")]),
          dict(from_="recap", section="RECAP", items=[
              dict(at="recap", word="Subtract", kind="good", text="Flat or upright: subtract coordinates"),
              dict(at="recap", word="slanted", kind="note", text="Slanted: right triangle + Pythagoras")])],
  sfx=[("why4", "five", "chime"), ("b3", "ten", "chime")],
  js=r"""
/* a grid with origin pixel o, unit u, from x0..x1 and y0..y1; returns the point mapper */
function grid(o, u, x0, x1, y0, y1, k = 1) {
  const G = (x, y) => [o[0] + x * u, o[1] - y * u];
  A(.6 * k, () => { for (let x = x0; x <= x1; x++) line([G(x, y0), G(x, y1)], 2, '#d6d0e4'); for (let y = y0; y <= y1; y++) line([G(x0, y), G(x1, y)], 2, '#d6d0e4'); });
  A(k, () => { line([G(x0, 0), G(x1 + .4, 0)], 4, C.ink); line([G(0, y0), G(0, y1 + .4)], 4, C.ink); arrowMark(G(x1 + .4, 0), 0, C.ink, 16); arrowMark(G(0, y1 + .4), 90, C.ink, 16);
    text('x', ...G(x1 + .4, -.5), 26, C.muted, 900); text('y', ...G(-.5, y1 + .4), 26, C.muted, 900); });
  return G;
}
function ptC(G, x, y, s, k, col = C.accent, dx = 0, dy = -34) { if (k <= 0) return; A(k, () => { const p = G(x, y); dot(...p, 9, col); text(s, p[0] + dx, p[1] + dy, 28, col, 900); }); }
function rightTri(G, a, b, k, cA = C.gold, cU = C.good) {
  const p = G(...a), q = G(b[0], a[1]), r = G(...b);
  seg(p, q, k, 6, cA); seg(q, r, prog(k, .4, .6), 6, cU); A(prog(k, .9, .1), () => rA(q, 90, 18, C.ink));
}
function idea(t) {
  const G = grid([140, 820], 80, 0, 8, 0, 6, prog(t, T('hook'), .7));
  const t1 = wt('idea1', /address/i);
  A(win(t, t1 - .2, T('idea2'), .3, .3), () => { const k = prog(t, t1, 1.2); line([G(0, 0), G(3 * clamp(k * 2), 0)], 6, C.gold); line([G(3, 0), G(3, 4 * clamp(k * 2 - 1))], 6, C.good); ptC(G, 3, 4, '(3, 4)', prog(t, t1 + 1, .3), C.accent, 0, -36); });
  const t2 = wt('idea2', /subtract/i);
  A(win(t, T('idea2'), T('idea3'), .3, .3), () => { line([G(1, 2), G(6, 2)], 6, C.gold); ptC(G, 1, 2, '(1, 2)', 1); ptC(G, 6, 2, '(6, 2)', 1); A(prog(t, t2 - .2, .4), () => text('6 − 1 = 5', ...G(3.5, 1.3), 34, C.gold, 900)); });
  const t3 = wt('idea3', /triangle/i);
  A(prog(t, T('idea3') - .2, .4), () => { line([G(1, 1), G(7, 5)], 6, C.accent); ptC(G, 1, 1, '', 1); ptC(G, 7, 5, '', 1); rightTri(G, [1, 1], [7, 5], prog(t, t3 - .2, .8)); });
}
function why(t) {
  const G = grid([160, 820], 100, 0, 6, 0, 6, 1);
  ptC(G, 1, 1, '(1, 1)', prog(t, wt('why1', /one/i) - .2, .4), C.accent, -10, 40);
  ptC(G, 4, 5, '(4, 5)', prog(t, wt('why1', /four/i) - .2, .4), C.accent, 0, -36);
  const ta = wt('why2', /Across/i), tu = wt('why2', /Up/i, 1), th = wt('why3', /hypotenuse/i);
  rightTri(G, [1, 1], [4, 5], prog(t, T('why2'), 1.2));
  A(prog(t, wt('why2', /three/i) - .2, .4), () => text('3', ...G(2.5, .55), 36, C.gold, 900));
  A(prog(t, wt('why2', /four/i, 1) - .2, .4), () => text('4', ...G(4.4, 3), 36, C.good, 900));
  seg(G(1, 1), G(4, 5), prog(t, th - .3, .7), 7, C.accent);
  A(prog(t, wt('why4', /five/i, 1) - .2, .4), () => S(...G(2.1, 3.5), pop(t, wt('why4', /five/i, 1) - .2), () => pill('5', 0, 0, 34, C.accent, '#fff')));
}
function ex1(t) {
  const G = grid([140, 800], 80, 0, 9, 0, 6, prog(t, T('a1'), .6));
  ptC(G, 2, 1, '(2, 1)', prog(t, wt('a1', /bottom/i), .4), C.accent, 0, 38);
  ptC(G, 8, 5, '(8, 5)', prog(t, wt('a1', /top/i), .4), C.accent, 0, -36);
  A(prog(t, wt('a1', /area/i) - .2, .5), () => { const a = G(2, 5), b = G(8, 1); ctx.fillStyle = 'rgba(242,183,5,.3)'; ctx.fillRect(a[0], a[1], b[0] - a[0], b[1] - a[1]); line([G(2, 1), G(8, 1), G(8, 5), G(2, 5), G(2, 1)], 5, C.ink); });
  A(prog(t, wt('a2', /six/i) - .2, .4), () => S(...G(5, 5.5), 1, () => pill('6', 0, 0, 30, C.gold, C.ink)));
  A(prog(t, wt('a2', /four/i) - .2, .4), () => S(...G(8.55, 3), 1, () => pill('4', 0, 0, 30, C.good, '#fff')));
  A(prog(t, wt('a3', /twenty/i) - .2, .4), () => S(...G(5, 3), pop(t, wt('a3', /twenty/i) - .2), () => pill('24', 0, 0, 40, C.accent, '#fff')));
}
function ex2(t) {
  const G = grid([305, 640], 55, -3, 5, -4, 6, prog(t, T('b1'), .6));
  ptC(G, -2, -3, '(−2, −3)', prog(t, wt('b1', /negative/i) - .2, .4), C.accent, 0, 36);
  ptC(G, 4, 5, '(4, 5)', prog(t, wt('b1', /four/i) - .2, .4), C.accent, -10, -32);
  rightTri(G, [-2, -3], [4, 5], prog(t, T('b2'), 1.4));
  A(prog(t, wt('b2', /six/i) - .2, .4), () => S(...G(1, -3.6), 1, () => pill('6', 0, 0, 28, C.gold, C.ink)));
  A(prog(t, wt('b2', /eight/i) - .2, .4), () => S(...G(4.7, 1), 1, () => pill('8', 0, 0, 28, C.good, '#fff')));
  seg(G(-2, -3), G(4, 5), prog(t, T('b3'), .7), 6, C.accent);
  A(prog(t, wt('b3', /ten/i, 1) - .2, .4), () => S(...G(.2, 1.6), pop(t, wt('b3', /ten/i, 1) - .2), () => pill('10', 0, 0, 32, C.accent, '#fff')));
}
function yourTurn(t) {
  const G = grid([180, 860], 40, 0, 8, 0, 15, prog(t, T('try'), .6));
  ptC(G, 1, 2, '(1, 2)', prog(t, wt('try', /one/i) - .2, .4), C.accent, 40, 20);
  ptC(G, 6, 14, '(6, 14)', prog(t, wt('try', /six/i) - .2, .4), C.accent, 60, 0);
  seg(G(1, 2), G(6, 14), prog(t, wt('try', /distance/i), .6), 5, C.accent);
  const t13 = wt('ans2', /thirteen/i, 1);
  A(win(t, wt('try', /fourteen/i), t13, .3, .2), () => lab('?', G(2.6, 9), C.bad, 44));
  rightTri(G, [1, 2], [6, 14], prog(t, T('ans1'), 1.2));
  A(prog(t, wt('ans1', /five/i) - .2, .4), () => S(...G(3.5, 1.2), 1, () => pill('5', 0, 0, 28, C.gold, C.ink)));
  A(prog(t, wt('ans1', /twelve/i) - .2, .4), () => S(...G(7, 8), 1, () => pill('12', 0, 0, 28, C.good, '#fff')));
  A(prog(t, t13 - .2, .4), () => S(...G(2.4, 9), pop(t, t13 - .2), () => pill('13', 0, 0, 32, C.accent, '#fff')));
}
const DRAW = { hook: idea, why1: why, a1: ex1, b1: ex2, try: yourTurn };
""")

# ---------------------------------------------------------------- geo-08 draw the helpful line
video(id="geo-08", slug="draw-the-helpful-line", kind="concept", num=8, title="Draw One Helpful Line: A Geometry Strategy",
  idea="Add one line to make a shape you know", topic="a problem-solving strategy: draw one extra line (a radius, a height, a diagonal or a parallel)",
  big="when a figure looks strange, add one line, such as a radius, a height, a diagonal or a parallel line, to create a right triangle, an isosceles triangle or copied angles.",
  tags=["geometry strategy", "auxiliary line", "problem solving", "diagonal", "parallel lines", "circles"],
  lines=[("hook", "Stuck on a geometry problem? Often, one extra line turns a strange shape into one you already know."),
         ("idea1", "Here's the strategy. Add one line that creates something familiar, like a right triangle, equal radii, or parallel lines."),
         ("idea2", "The most helpful lines are a radius to a special point, a height straight down, a diagonal, or a new parallel line."),
         ("idea3", "So ask yourself, what shape do I already know how to handle? Then draw the line that makes it."),
         ("why1", "Now, why does one line help so much? Here's a kite with diagonals of eight and six. Its slanted sides look tricky."),
         ("why2", "Draw the long diagonal. Now the kite is two triangles, and each one has a base of eight."),
         ("why3", "Each triangle's height is half of the short diagonal, which is three. So each triangle has an area of twelve."),
         ("why4", "Together that's twenty four. One line turned a strange shape into two triangles we already know."),
         ("a1", "Example one. A rectangle has all four corners on a circle. Its sides are six and eight. Let's find the radius."),
         ("a2", "Draw a diagonal of the rectangle. It passes through the center, so it's a diameter of the circle."),
         ("a3", "The diagonal is the long side of a six, eight, ten triangle. So the diameter is ten, and the radius is five."),
         ("b1", "Example two. A zigzag goes from one parallel line to another, bending at a point P."),
         ("b2", "The top angle is thirty degrees, and the bottom angle is forty degrees. How big is the bend at P?"),
         ("b3", "Draw a third parallel line through P. It splits the bend into two copied angles, thirty and forty. So the bend is seventy degrees."),
         ("m1", "A common mistake: drawing lines that don't make anything new. Every extra line should create a shape you know."),
         ("m2", "Another trap: trusting the picture. A line may look like a diameter or a height, so check why it really is one."),
         ("try", "Now, your turn. A rectangle has all four corners on a circle of radius thirteen. One side of the rectangle is ten."),
         ("try2", "Now, how long is the other side? Draw the helpful line first."),
         ("pause", "Pause the video now and try it yourself!"),
         ("ans1", "Okay, draw a diagonal. It's a diameter, so it's twice thirteen, which is twenty six."),
         ("ans2", "Ten, twenty four, twenty six is a doubled five, twelve, thirteen. The other side is twenty four."),
         ("recap", "Let's recap. When a shape looks strange, add one helpful line, a radius, a height, a diagonal, or a parallel, to make a familiar shape."),
         ("cta", CTA_LINE)],
  scenes=[dict(from_="hook", section="THE IDEA", head="One line can unlock the figure", items=[
              dict(at="hook", word="strange", kind="note", text="Strange shape → one extra line → familiar shape"),
              dict(at="idea2", word="radius", kind="bullet", text="A radius to a special point"),
              dict(at="idea2", word="height", kind="bullet", text="A height, a diagonal, or a parallel"),
              dict(at="idea3", word="handle", kind="good", text="Ask: what shape do I know? Draw the line that makes it.")]),
          dict(from_="why1", section="WHY IT WORKS", head="A kite becomes two triangles", items=[
              dict(at="why1", word="six", kind="bullet", text="Kite with diagonals 8 and 6"),
              dict(at="why2", word="eight", text="Long diagonal: two triangles, base 8"),
              dict(at="why3", word="twelve", text="Height 3 each: ½ × 8 × 3 = 12"),
              dict(at="why4", word="twenty", kind="good", text="Total 24")]),
          dict(from_="a1", section="EXAMPLE 1", head="The diagonal is a diameter", items=[
              dict(at="a1", word="eight", kind="bullet", text="Rectangle 6 by 8, corners on a circle"),
              dict(at="a2", word="diameter", text="Diagonal = diameter"),
              dict(at="a3", word="five", kind="good", text="6-8-10: diameter 10, radius 5")]),
          dict(from_="b1", section="EXAMPLE 2", head="A new parallel line copies angles", items=[
              dict(at="b2", word="forty", kind="bullet", text="Top angle 30°, bottom angle 40°"),
              dict(at="b3", word="parallel", text="Draw a parallel through P"),
              dict(at="b3", word="seventy", kind="good", text="Bend = 30° + 40° = 70°")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[
              dict(at="m1", word="new", kind="warn", text="✗ Lines that create nothing new"),
              dict(at="m2", word="picture", kind="warn", text="✗ Trusting the picture: check why it's a diameter or a height")]),
          dict(from_="try", section="YOUR TURN", pause=True, items=[
              dict(at="try", word="ten", kind="bullet", text="Rectangle in a circle of radius 13, one side 10"),
              dict(at="try2", word="other", kind="bullet", text="The other side?"),
              dict(at="ans1", word="twenty", text="Diagonal = diameter = 26"),
              dict(at="ans2", word="four", n=1, kind="answer", text="10-24-26: the other side is 24")]),
          dict(from_="recap", section="RECAP", items=[
              dict(at="recap", word="strange", kind="good", text="Radius · height · diagonal · parallel"),
              dict(at="recap", word="familiar", kind="note", text="Draw the line that makes a shape you know")])],
  sfx=[("why2", "Draw", "whoosh"), ("b3", "seventy", "chime")],
  js=r"""
function circ(O, R, k = 1) { if (k <= 0) return; ctx.beginPath(); ctx.arc(O[0], O[1], R, 0, PI2 * easeOut(clamp(k))); ctx.strokeStyle = C.ink; ctx.lineWidth = 5; ctx.stroke(); }
const KITE = [[240, 500], [400, 320], [720, 500], [400, 680]];
function idea(t) {
  const t1 = T('idea1');
  A(1 - prog(t, wt('idea2', /radius/i) - .5, .4), () => {
    tri(KITE, prog(t, T('hook'), .7), 'rgba(242,183,5,.35)', C.ink, 5);
    A(win(t, wt('hook', /strange/i), t1 + .5, .3, .3), () => lab('?', [480, 470], C.bad, 56));
    seg(KITE[0], KITE[2], prog(t, wt('idea1', /familiar/i) - .2, .7), 5, BLUE);
  });
  const ic = [['radius', [270, 330]], ['height', [690, 330]], ['diagonal', [270, 650]], ['parallel', [690, 650]]];
  ic.forEach(([w, c], i) => A(prog(t, wt('idea2', new RegExp(w, 'i')) - .2, .4), () => {
    ctx.fillStyle = 'rgba(107,63,196,.06)'; rr(c[0] - 180, c[1] - 140, 360, 280, 24); ctx.fill();
    if (i === 0) { circle(c[0], c[1] - 10, 95, null, C.ink, 4); dot(c[0], c[1] - 10, 6); line([[c[0], c[1] - 10], P([c[0], c[1] - 10], 95, 30)], 5, BLUE, [10, 7]); }
    if (i === 1) { poly([[c[0] - 120, c[1] + 70], [c[0] + 120, c[1] + 70], [c[0] + 40, c[1] - 90]], 'rgba(242,183,5,.35)', C.ink, 4); line([[c[0] + 40, c[1] - 90], [c[0] + 40, c[1] + 70]], 5, BLUE, [10, 7]); }
    if (i === 2) { line([[c[0] - 120, c[1] - 75], [c[0] + 120, c[1] - 75], [c[0] + 120, c[1] + 65], [c[0] - 120, c[1] + 65], [c[0] - 120, c[1] - 75]], 4, C.ink); line([[c[0] - 120, c[1] + 65], [c[0] + 120, c[1] - 75]], 5, BLUE, [10, 7]); }
    if (i === 3) { line([[c[0] - 140, c[1] - 70], [c[0] + 140, c[1] - 70]], 4, C.ink); line([[c[0] - 140, c[1] + 70], [c[0] + 140, c[1] + 70]], 4, C.ink); line([[c[0] - 140, c[1]], [c[0] + 140, c[1]]], 5, BLUE, [10, 7]); }
    text(w, c[0], c[1] + 112, 28, C.accent, 900); }));
}
function why(t) {
  const [L, Tp, Rt, B] = KITE, M = [400, 500];
  tri(KITE, prog(t, T('why1'), .6), 'rgba(242,183,5,.25)', C.ink, 5);
  A(prog(t, wt('why1', /eight/i) - .2, .5) * (1 - prog(t, T('why2'), .3)), () => { line([L, Rt], 3, C.muted, [8, 8]); line([Tp, B], 3, C.muted, [8, 8]); lab('8', [560, 530], C.muted, 30); lab('6', [425, 600], C.muted, 30); });
  const t2 = wt('why2', /Draw/i);
  seg(L, Rt, prog(t, t2 - .2, .7), 6, BLUE);
  A(prog(t, wt('why2', /two/i) - .2, .5), () => { poly([L, Tp, Rt], 'rgba(107,63,196,.25)', null); poly([L, B, Rt], 'rgba(47,111,214,.2)', null); });
  A(prog(t, wt('why2', /eight/i) - .2, .4), () => S(560, 536, 1, () => pill('8', 0, 0, 28, BLUE, '#fff')));
  A(prog(t, wt('why3', /three/i) - .2, .4), () => { line([Tp, M], 4, C.bad, [10, 7]); line([M, B], 4, C.bad, [10, 7]); lab('3', [372, 410], C.bad, 32); lab('3', [372, 590], C.bad, 32); });
  A(prog(t, wt('why3', /twelve/i) - .2, .4), () => { lab('12', [470, 440], C.accent, 38); lab('12', [470, 570], BLUE, 38); });
  pillAt('12 + 12 = 24', 480, 840, t, wt('why4', /twenty/i), 38, C.good, '#fff');
}
function rectCircle(t, t0, u, w, h, O = [480, 490]) {
  const R = Math.hypot(w, h) / 2 * u, x0 = O[0] - w * u / 2, y0 = O[1] - h * u / 2, x1 = O[0] + w * u / 2, y1 = O[1] + h * u / 2;
  circ(O, R, prog(t, t0, .7));
  A(prog(t, t0 + .3, .5), () => { line([[x0, y0], [x1, y0], [x1, y1], [x0, y1], [x0, y0]], 5, C.ink); ctx.fillStyle = 'rgba(242,183,5,.25)'; ctx.fillRect(x0, y0, x1 - x0, y1 - y0); });
  return { O, R, x0, y0, x1, y1 };
}
function ex1(t) {
  const g = rectCircle(t, T('a1'), 50, 8, 6);
  A(prog(t, wt('a1', /six/i) - .2, .4), () => lab('6', [g.x0 - 30, g.O[1]], C.accent, 34));
  A(prog(t, wt('a1', /eight/i) - .2, .4), () => lab('8', [g.O[0], g.y1 + 34], C.accent, 34));
  seg([g.x0, g.y1], [g.x1, g.y0], prog(t, wt('a2', /diagonal/i) - .2, .7), 6, BLUE);
  A(prog(t, wt('a2', /center/i) - .2, .4), () => dot(...g.O, 9, BLUE));
  A(prog(t, wt('a3', /ten/i) - .2, .4), () => S(g.O[0] + 40, g.O[1] + 50, 1, () => pill('10', 0, 0, 30, BLUE, '#fff')));
  A(prog(t, wt('a3', /radius/i) - .2, .4), () => { line([g.O, P(g.O, g.R, 70)], 6, C.good); S(...P(g.O, g.R / 2, 70).map((v, i) => v + (i ? 0 : 36)), pop(t, wt('a3', /radius/i) - .2), () => pill('5', 0, 0, 30, C.good, '#fff')); });
}
function ex2(t) {
  const U = [250, 300], Pp = [250 + 200 / Math.tan(rad(30)), 500], Lb = [Pp[0] - 200 / Math.tan(rad(40)), 700], k = prog(t, T('b1'), .7);
  seg([120, 300], [900, 300], k, 5); seg([120, 700], [900, 700], k, 5);
  A(k, () => { [300, 700].forEach(y => { arrowMark([820, y], 0, C.ink, 20); arrowMark([850, y], 0, C.ink, 20); }); });
  seg(U, Pp, prog(t, wt('b1', /zigzag/i) - .1, .6), 6, C.accent); seg(Pp, Lb, prog(t, wt('b1', /zigzag/i) + .4, .6), 6, C.accent);
  A(prog(t, wt('b1', /^P/) - .2, .4), () => ptN('P', Pp, 0, 34));
  angL(U, 70, -30, 0, '30°', C.gold, prog(t, wt('b2', /thirty/i) - .2, .5), 28, 120);
  angL(Lb, 70, 0, 40, '40°', C.good, prog(t, wt('b2', /forty/i) - .2, .5), 28, 116);
  const t70 = wt('b3', /seventy/i);
  A(win(t, wt('b2', /bend/i), t70, .3, .2), () => lab('?', [Pp[0] - 90, 500], C.bad, 44));
  const tp = wt('b3', /parallel/i);
  A(prog(t, tp - .2, .4), () => { line([[120, 500], [900, 500]], 4, BLUE, [12, 9]); arrowMark([820, 500], 0, BLUE, 18); arrowMark([850, 500], 0, BLUE, 18); });
  angL(Pp, 64, 150, 180, '30°', C.gold, prog(t, wt('b3', /thirty/i) - .2, .5), 26, 104);
  angL(Pp, 64, 180, 220, '40°', C.good, prog(t, wt('b3', /forty/i) - .2, .5), 26, 104);
  pillAt('30° + 40° = 70°', 480, 860, t, t70, 38, C.good, '#fff');
}
function yourTurn(t) {
  const g = rectCircle(t, T('try'), 17, 10, 24);
  A(prog(t, wt('try', /thirteen/i) - .2, .4), () => { line([g.O, P(g.O, g.R, 15)], 5, C.good); dot(...g.O, 7); S(...P(g.O, g.R * .62, 15).map((v, i) => v + (i ? -26 : 0)), 1, () => pill('13', 0, 0, 28, C.good, '#fff')); });
  A(prog(t, wt('try', /ten/i) - .2, .4), () => lab('10', [g.O[0], g.y1 + 34], C.accent, 32));
  const t24 = wt('ans2', /four/i, 1);
  A(win(t, wt('try2', /other/i), t24, .3, .2), () => lab('?', [g.x0 - 34, g.O[1]], C.bad, 40));
  seg([g.x0, g.y1], [g.x1, g.y0], prog(t, wt('ans1', /diagonal/i) - .2, .7), 6, BLUE);
  A(prog(t, wt('ans1', /twenty/i) - .2, .4), () => S(g.O[0] + 60, g.O[1] + 40, 1, () => pill('26', 0, 0, 28, BLUE, '#fff')));
  A(prog(t, t24 - .2, .4), () => S(g.x0 - 40, g.O[1], pop(t, t24 - .2), () => pill('24', 0, 0, 30, C.good, '#fff')));
}
const DRAW = { hook: idea, why1: why, a1: ex1, b1: ex2, try: yourTurn };
""")

# ================================================================ Part 2: problem videos
# ---------------------------------------------------------------- geo-09  2014 AMC 8 #9 (answer D, 140)
def check_(got, want):
    assert got == want, f"check failed: {got!r} != {want!r}"

check_(180 - (180 - 2 * 70), 140); check_(2 * 25, 50)        # exterior angle = 70 + 70; your turn 25 + 25
video(id="geo-09", slug="isosceles-angle-chase", kind="problem", year=2014, pnum=9, answer="D", uses=["geo-01", "geo-02"],
  title="Chase the Angle Through an Isosceles Triangle", idea="Find the isosceles triangle, then go outside",
  big="BD = DC makes triangle BDC isosceles, so the angle at B copies the 70° at C, and the exterior angle rule gives ∠ADB = 70° + 70° = 140°.",
  tags=["angle chasing", "isosceles triangle", "exterior angle", "triangle angle sum", "angles"],
  lines=[("hook", "A triangle hides a smaller isosceles triangle inside it. Only one angle is given. Can you chase your way to the answer?"),
         ("q1", "This one is from the twenty fourteen A M C eight. In triangle A B C, point D sits on side A C."),
         ("q2", "Segment B D is drawn, and B D is equal to D C. Angle B C D is seventy degrees."),
         ("q3", "What is the measure of angle A D B? The choices are one hundred, one twenty, one thirty five, one forty, and one fifty."),
         ("strat1", "Now, before we calculate anything, let's think. What makes this problem hard?"),
         ("strat2", "The angles at A and at B are never given. So the big triangle's angle sum can't help us directly."),
         ("strat3", "So let's change the question. Look at the small triangle B D C instead. Two equal sides mean two equal angles."),
         ("strat4", "And angle A D B sits outside that small triangle, on a straight line with angle B D C. It's an exterior angle."),
         ("strat5", "So the big idea: spot the triangle with two equal sides first, then step outside with the exterior angle rule."),
         ("s1", "Okay, step one. In triangle B D C, sides B D and D C are equal. That makes the triangle isosceles."),
         ("s2", "The equal angles sit across from the equal sides. Those are the angles at B and at C."),
         ("s3", "So angle D B C is also seventy degrees."),
         ("s4", "Next, step two. Angle A D B is outside triangle B D C, on a straight line with angle B D C."),
         ("s5", "An exterior angle equals the sum of the two inside angles across from it. So angle A D B is seventy plus seventy."),
         ("s6", "That's one hundred forty degrees. Answer D."),
         ("chk1", "Now, let's check it another way, with the angle sum. The angles of triangle B D C add to one hundred eighty."),
         ("chk2", "Seventy plus seventy is one hundred forty, so angle B D C is forty degrees."),
         ("chk3", "Angle A D B and angle B D C fill a straight line. So angle A D B is one hundred eighty minus forty."),
         ("chk4", "That's one hundred forty again. It checks out!"),
         ("m1", "A common mistake: stopping at angle B D C, which is forty degrees. That's the angle on the other side of B D."),
         ("m2", "Another trap: making the wrong angles equal. The equal angles are across from the equal sides, at B and C, not at D."),
         ("try", "Now, your turn. Same setup. Point D is on side A C, and B D is equal to D C."),
         ("try2", "This time, angle B C D is twenty five degrees. What is angle A D B?"),
         ("pause", "Pause the video now and try it yourself!"),
         ("ans1", "Okay, triangle B D C is isosceles, so angle D B C is also twenty five degrees."),
         ("ans2", "Now, add the two inside angles. Twenty five plus twenty five makes the answer: fifty degrees."),
         ("recap", "Let's recap. Spot the isosceles triangle to copy an angle, then use the exterior angle rule to step outside."),
         ("cta", CTA_LINE)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[
              dict(at="hook", word="answer", kind="note", text="One angle given: chase it to ∠ADB"),
              dict(at="q1", word="sits", kind="bullet", text="D is on side AC of triangle ABC"),
              dict(at="q2", word="equal", kind="bullet", text="BD = DC"),
              dict(at="q2", word="seventy", kind="bullet", text="∠BCD = 70°"),
              dict(at="q3", word="choices", kind="note", text="∠ADB?  (A) 100  (B) 120  (C) 135  (D) 140  (E) 150")]),
          dict(from_="strat1", section="STRATEGY", head="Find the isosceles triangle, then go outside", wide=True, items=[
              dict(at="strat2", word="never", kind="warn", text="✗ The big triangle: angles at A and B are unknown"),
              dict(at="strat3", word="equal", n=1, kind="good", text="Small triangle BDC: equal sides → equal angles"),
              dict(at="strat4", word="exterior", kind="good", text="∠ADB is an exterior angle of triangle BDC")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Copy the angle, then step outside", items=[
              dict(at="s1", word="isosceles", text="BD = DC: triangle BDC is isosceles"),
              dict(at="s3", word="seventy", text="∠DBC = ∠BCD = 70°"),
              dict(at="s5", word="plus", text="∠ADB = 70° + 70°"),
              dict(at="s6", word="Answer", kind="answer", text="(D) 140°")]),
          dict(from_="chk1", section="CHECK ANOTHER WAY", head="Angle sum, then a straight line", items=[
              dict(at="chk2", word="forty", n=1, text="∠BDC = 180° − 140° = 40°"),
              dict(at="chk3", word="minus", text="∠ADB = 180° − 40°"),
              dict(at="chk4", word="checks", kind="good", text="= 140°  ✓")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[
              dict(at="m1", word="forty", kind="warn", text="✗ Stopping at ∠BDC = 40°: the wrong side of BD"),
              dict(at="m2", word="wrong", kind="warn", text="✗ Equal angles go across from the equal sides (at B and C)")]),
          dict(from_="try", section="YOUR TURN", pause=True, items=[
              dict(at="try", word="equal", kind="bullet", text="D on AC, BD = DC"),
              dict(at="try2", word="twenty", kind="bullet", text="∠BCD = 25°. Find ∠ADB."),
              dict(at="ans1", word="twenty", text="∠DBC = 25° too"),
              dict(at="ans2", word="fifty", kind="answer", text="∠ADB = 25° + 25° = 50°")]),
          dict(from_="recap", section="RECAP", items=[
              dict(at="recap", word="isosceles", kind="good", text="Isosceles triangle: copy the angle"),
              dict(at="recap", word="exterior", kind="note", text="Exterior angle = the two far inside angles")])],
  sfx=[("strat3", "change", "pop"), ("s6", "Answer", "ding")],
  js=r"""
/* D is the centre of a circle through A, C and B (BD = DC = DA in the contest figure) */
function fig(D, r, dB, k = 1) {
  const Ap = [D[0] - r, D[1]], Cp = [D[0] + r, D[1]], Bp = P(D, r, dB);
  edges([Ap, Bp, Cp], k, 5, C.ink); seg(D, Bp, prog(k, .6, .4), 5, C.accent);
  A(prog(k, .7, .3), () => { ptN('A', Ap, 210, 34); ptN('C', Cp, 330, 34); ptN('D', D, 270, 34); ptN('B', Bp, dB < 90 ? 60 : 120, 34); });
  return [Ap, Bp, Cp];
}
function eqTicks(a, b, col = C.good) { const m = mid(a, b), d = dirOf(a, b) + 90; line([P(m, 14, d), P(m, 14, d + 180)], 5, col); }
function challenge(t) {
  const D = [490, 690], r = 340, [Ap, Bp, Cp] = fig(D, r, 40, prog(t, T('hook'), 1.2));
  A(prog(t, wt('q2', /equal/i) - .2, .4), () => { eqTicks(D, Bp); eqTicks(D, Cp); });
  angAt(Cp, D, Bp, 70, '70°', C.gold, prog(t, wt('q2', /seventy/i) - .2, .6), 30, 112);
  angAt(D, Ap, Bp, 56, '?', C.bad, prog(t, wt('q3', /measure/i) - .2, .6), 40, 100);
}
function strategy(t) {
  const D = [420, 560], r = 230, [Ap, Bp, Cp] = fig(D, r, 40, 1);
  A(win(t, T('strat2'), T('strat3'), .3, .3), () => { tri([Ap, Bp, Cp], 1, 'rgba(179,64,46,.12)', null); lab('?', P(Ap, 70, 18), C.bad, 36); lab('?', P(Bp, 70, 240), C.bad, 36);
    text('angles at A and B: never given', 1250, 330, 40, C.bad, 900); });
  const t3 = wt('strat3', /small/i), t4 = wt('strat4', /exterior/i);
  A(prog(t, t3 - .2, .5), () => { poly([D, Bp, Cp], 'rgba(242,183,5,.45)', null); eqTicks(D, Bp); eqTicks(D, Cp); angAt(Cp, D, Bp, 50, '', C.gold, 1); angAt(Bp, D, Cp, 50, '', C.gold, 1); });
  A(win(t, t3 - .2, T('strat5') + 2, .3, .3), () => S(1250, 300, pop(t, t3 - .2), () => pill('equal sides → equal angles', 0, 0, 44, C.gold, C.ink)));
  A(prog(t, t4 - .2, .5), () => { angAt(D, Ap, Bp, 50, '', BLUE, 1); text('exterior angle = the two far angles', 1250, 420, 40, BLUE, 900); });
}
function solution(t) {
  const D = [490, 690], r = 340, [Ap, Bp, Cp] = fig(D, r, 40, 1);
  angAt(Cp, D, Bp, 70, '70°', C.gold, 1, 30, 112);
  A(prog(t, wt('s1', /equal/i) - .2, .4), () => { eqTicks(D, Bp); eqTicks(D, Cp); poly([D, Bp, Cp], 'rgba(242,183,5,.3)', null); });
  angAt(Bp, D, Cp, 56, '70°', C.gold, prog(t, wt('s3', /seventy/i) - .2, .6), 30, 104);
  const t5 = wt('s5', /plus/i), t6 = wt('s6', /forty/i);
  angAt(D, Ap, Bp, 56, '', BLUE, prog(t, wt('s4', /outside/i) - .2, .6));
  A(win(t, t5 - .2, t6, .3, .2), () => S(490, 860, pop(t, t5 - .2), () => pill('70° + 70°', 0, 0, 38, BLUE, '#fff')));
  A(prog(t, t6 - .2, .4), () => { lab('140°', P(D, 104, 110), BLUE, 34); S(490, 860, pop(t, t6 - .2), () => pill('∠ADB = 140°', 0, 0, 38, C.good, '#fff')); });
}
function sCheck(t) {
  const D = [490, 690], r = 340, [Ap, Bp, Cp] = fig(D, r, 40, 1);
  angAt(Cp, D, Bp, 70, '70°', C.gold, 1, 30, 112); angAt(Bp, D, Cp, 56, '70°', C.gold, 1, 30, 104);
  angAt(D, Bp, Cp, 64, '40°', C.accent, prog(t, wt('chk2', /forty/i, 1) - .2, .6), 30, 104);
  A(prog(t, wt('chk3', /straight/i) - .2, .4), () => line([[Ap[0] - 20, D[1]], [Cp[0] + 20, D[1]]], 8, 'rgba(107,63,196,.35)'));
  angAt(D, Ap, Bp, 50, '140°', BLUE, prog(t, wt('chk4', /forty/i) - .2, .6), 32, 104);
  pillAt('180° − 40° = 140°  ✓', 490, 860, t, wt('chk4', /checks/i), 36, C.good, '#fff');
}
function yourTurn(t) {
  const D = [490, 690], r = 330, [Ap, Bp, Cp] = fig(D, r, 130, prog(t, T('try'), 1));
  A(prog(t, wt('try', /equal/i) - .2, .4), () => { eqTicks(D, Bp); eqTicks(D, Cp); });
  angAt(Cp, D, Bp, 90, '25°', C.gold, prog(t, wt('try2', /twenty/i) - .2, .6), 30, 140);
  const t50 = wt('ans2', /fifty/i);
  angAt(D, Ap, Bp, 56, '', BLUE, prog(t, wt('try2', /What/i) - .2, .6));
  A(win(t, wt('try2', /What/i), t50, .3, .2), () => lab('?', P(D, 96, 155), C.bad, 40));
  angAt(Bp, D, Cp, 90, '25°', C.gold, prog(t, wt('ans1', /twenty/i) - .2, .6), 30, 140);
  A(prog(t, t50 - .2, .4), () => lab('50°', P(D, 100, 155), BLUE, 34));
}
const DRAW = { hook: challenge, strat1: strategy, s1: solution, chk1: sCheck, try: yourTurn };
""")

# ---------------------------------------------------------------- geo-10  2011 AMC 8 #20 (answer D, 750)
check_((15 ** 2 - 12 ** 2, 20 ** 2 - 12 ** 2), (81, 256))                  # bottom pieces 9 and 16
check_((50 + 9 + 50 + 16) * 12 // 2, 750); check_(50 * 12 + 9 * 12 // 2 + 16 * 12 // 2, 750)
check_((10 ** 2 - 8 ** 2, 17 ** 2 - 8 ** 2, (30 + 51) * 8 // 2), (36, 225, 324))   # your turn: 6 and 15, area 324
video(id="geo-10", slug="trapezoid-with-hidden-triples", kind="problem", year=2011, pnum=20, answer="D", uses=["geo-03", "geo-08"],
  title="A Trapezoid Hiding Two Right Triangles", idea="Drop the heights, find the triples",
  big="dropping the two heights splits the trapezoid into a rectangle and two right triangles, 9-12-15 and 12-16-20, so the bottom side is 9 + 50 + 16 = 75 and the area is 750.",
  tags=["trapezoid", "area", "Pythagorean triples", "right triangles", "altitude"],
  lines=[("hook", "A trapezoid with two slanted sides and only one height. Can you find its area without knowing the bottom side?"),
         ("q1", "This one is from the twenty eleven A M C eight. Quadrilateral A B C D is a trapezoid, with A B along the top."),
         ("q2", "The top side A B is fifty. The slanted sides are A D, fifteen, and B C, twenty. The height is twelve."),
         ("q3", "What is the area of the trapezoid? The choices are six hundred, six fifty, seven hundred, seven fifty, and eight hundred."),
         ("strat1", "Now, before we calculate anything, let's think. What makes this problem hard?"),
         ("strat2", "A trapezoid's area needs both parallel sides, but the bottom side, D C, is never given."),
         ("strat3", "So let's draw helpful lines. Drop a height from A and from B, straight down to the bottom side."),
         ("strat4", "Now the trapezoid splits into a rectangle and two right triangles, with slanted sides fifteen and twenty, and height twelve."),
         ("strat5", "Those right triangles are Pythagorean triples in disguise. They'll hand us the bottom side."),
         ("s1", "Okay, step one. Drop the two heights. The middle piece is a rectangle, fifty wide and twelve tall."),
         ("s2", "Next, step two. The left triangle has a long side of fifteen and a height of twelve."),
         ("s3", "Twelve and fifteen are three times four and five. So it's a scaled three, four, five triangle, and its bottom is nine."),
         ("s4", "The right triangle has a long side of twenty and a height of twelve. That's four times three, four, five, so its bottom is sixteen."),
         ("s5", "Then, step three. The bottom side is nine plus fifty plus sixteen, which is seventy five."),
         ("s6", "The area is the average of the two parallel sides, times the height. Fifty and seventy five average to sixty two and a half."),
         ("s7", "Sixty two and a half times twelve is seven hundred fifty. Answer D."),
         ("chk1", "Now, let's check by adding up the three pieces."),
         ("chk2", "The rectangle is fifty times twelve, which is six hundred."),
         ("chk3", "The left triangle is half of nine times twelve, fifty four. The right one is half of sixteen times twelve, ninety six."),
         ("chk4", "Six hundred plus fifty four plus ninety six is seven hundred fifty. It checks out!"),
         ("m1", "A common mistake: using a slanted side as a height. Fifteen and twenty don't go straight up, so they can't be heights."),
         ("m2", "Another trap: forgetting the triangles. Fifty times twelve is six hundred, which is answer A, but that's only the rectangle."),
         ("try", "Now, your turn. A trapezoid has a top side of thirty and a height of eight."),
         ("try2", "Its slanted sides are ten and seventeen, both leaning outward. What is its area?"),
         ("pause", "Pause the video now and try it yourself!"),
         ("ans1", "Okay, the triangles are six, eight, ten and eight, fifteen, seventeen. So the bottom pieces are six and fifteen."),
         ("ans2", "The bottom is fifty one. The area is thirty plus fifty one, divided by two, times eight. That's three hundred twenty four."),
         ("recap", "Let's recap. When a trapezoid has slanted sides, drop the heights. Right triangles appear, and they're often Pythagorean triples."),
         ("cta", CTA_LINE)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[
              dict(at="hook", word="area", kind="note", text="Area without the bottom side?"),
              dict(at="q2", word="fifty", kind="bullet", text="AB = 50 (top)"),
              dict(at="q2", word="twenty", kind="bullet", text="AD = 15, BC = 20"),
              dict(at="q2", word="height", kind="bullet", text="Height 12"),
              dict(at="q3", word="choices", kind="note", text="Area?  (A) 600  (B) 650  (C) 700  (D) 750  (E) 800")]),
          dict(from_="strat1", section="STRATEGY", head="Drop the heights, find the triples", wide=True, items=[
              dict(at="strat2", word="never", kind="warn", text="✗ The bottom side DC is never given"),
              dict(at="strat3", word="Drop", kind="good", text="Drop the heights from A and B"),
              dict(at="strat5", word="triples", kind="good", text="Two right triangles: Pythagorean triples")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Rectangle + two right triangles", items=[
              dict(at="s1", word="twelve", text="Middle rectangle: 50 by 12"),
              dict(at="s3", word="nine", text="Left: 9, 12, 15  (3 × 3-4-5)"),
              dict(at="s4", word="sixteen", text="Right: 12, 16, 20  (4 × 3-4-5)"),
              dict(at="s5", word="seventy", text="DC = 9 + 50 + 16 = 75"),
              dict(at="s7", word="Answer", kind="answer", text="(D) ½(50 + 75) × 12 = 750")]),
          dict(from_="chk1", section="CHECK ANOTHER WAY", head="Add up the pieces", items=[
              dict(at="chk2", word="six", text="Rectangle 50 × 12 = 600"),
              dict(at="chk3", word="ninety", text="Triangles 54 and 96"),
              dict(at="chk4", word="checks", kind="good", text="600 + 54 + 96 = 750  ✓")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[
              dict(at="m1", word="slanted", kind="warn", text="✗ A slanted side is not a height"),
              dict(at="m2", word="six", kind="warn", text="✗ 50 × 12 = 600 (A) is only the rectangle")]),
          dict(from_="try", section="YOUR TURN", pause=True, items=[
              dict(at="try", word="eight", kind="bullet", text="Top 30, height 8"),
              dict(at="try2", word="seventeen", kind="bullet", text="Slanted sides 10 and 17. Area?"),
              dict(at="ans1", word="fifteen", n=1, text="6-8-10 and 8-15-17: bottom 6 + 30 + 15 = 51"),
              dict(at="ans2", word="twenty", kind="answer", text="½(30 + 51) × 8 = 324")]),
          dict(from_="recap", section="RECAP", items=[
              dict(at="recap", word="heights", kind="good", text="Slanted sides? Drop the heights."),
              dict(at="recap", word="triples", kind="note", text="Look for Pythagorean triples")])],
  sfx=[("strat3", "Drop", "whoosh"), ("s7", "Answer", "ding")],
  js=r"""
/* trapezoid with top w, height h, left run a, right run b; x scale ux, y scale uy (not to scale on purpose) */
function trap(o, w, h, a, b, ux, uy) {
  const D = o, Cc = [o[0] + (a + w + b) * ux, o[1]], Ap = [o[0] + a * ux, o[1] - h * uy], Bp = [o[0] + (a + w) * ux, o[1] - h * uy];
  return { D, C: Cc, A: Ap, B: Bp, Ad: [Ap[0], o[1]], Bd: [Bp[0], o[1]] };
}
function drawTrap(g, k, names = true) { tri([g.A, g.B, g.C, g.D], k, 'rgba(107,63,196,.08)', C.ink, 5); if (names) A(prog(k, .7, .3), () => { ptN('A', g.A, 120, 34); ptN('B', g.B, 60, 34); ptN('C', g.C, 330, 34); ptN('D', g.D, 210, 34); }); }
function heights(g, k) { seg(g.A, g.Ad, k, 4, BLUE, [12, 9]); seg(g.B, g.Bd, k, 4, BLUE, [12, 9]); A(prog(k, .8, .2), () => { rA(g.Ad, 0, 18, BLUE); rA(g.Bd, 90, 18, BLUE); }); }
function challenge(t) {
  const g = trap([105, 720], 50, 12, 9, 16, 10, 24);
  drawTrap(g, prog(t, T('hook'), 1));
  A(prog(t, wt('q2', /fifty/i) - .2, .4), () => lab('50', [(g.A[0] + g.B[0]) / 2, g.A[1] - 30], C.accent, 34));
  A(prog(t, wt('q2', /fifteen/i) - .2, .4), () => sideLab('15', g.D, g.A, 30, C.accent, 34));
  A(prog(t, wt('q2', /twenty/i) - .2, .4), () => sideLab('20', g.B, g.C, 30, C.accent, 34));
  A(prog(t, wt('q2', /height/i) - .2, .4), () => { const x = 450; line([[x, g.A[1]], [x, g.D[1]]], 4, BLUE, [12, 9]); rA([x, g.D[1]], 0, 18, BLUE); lab('12', [x + 30, 600], BLUE, 34); });
  A(prog(t, wt('q3', /area/i) - .2, .4), () => lab('?', [(g.D[0] + g.C[0]) / 2, g.D[1] + 40], C.bad, 40));
  A(prog(t, T('q1'), .5), () => text('not drawn to scale', 480, 860, 24, C.muted, 800));
}
function strategy(t) {
  const g = trap([120, 560], 50, 12, 9, 16, 7.6, 22);
  drawTrap(g, 1, false); lab('50', [(g.A[0] + g.B[0]) / 2, g.A[1] - 26], C.accent, 30); sideLab('15', g.D, g.A, 26, C.accent, 30); sideLab('20', g.B, g.C, 26, C.accent, 30);
  A(win(t, wt('strat2', /bottom/i) - .2, T('strat3'), .3, .3), () => { lab('?', [(g.D[0] + g.C[0]) / 2, g.D[1] + 32], C.bad, 40); text('bottom side DC is never given', 1290, 330, 40, C.bad, 900); });
  heights(g, prog(t, wt('strat3', /Drop/i) - .1, .8));
  const t4 = wt('strat4', /rectangle/i);
  A(prog(t, t4 - .2, .5), () => { poly([g.D, g.A, g.Ad], 'rgba(242,183,5,.5)', null); poly([g.Bd, g.B, g.C], 'rgba(242,183,5,.5)', null); poly([g.Ad, g.A, g.B, g.Bd], 'rgba(47,111,214,.12)', null); });
  A(win(t, t4, T('strat5') + 3, .3, .3), () => S(1290, 300, pop(t, t4), () => pill('rectangle + two right triangles', 0, 0, 42, C.gold, C.ink)));
  pillAt('Pythagorean triples!', 1290, 420, t, wt('strat5', /triples/i), 44, C.good, '#fff');
}
function solution(t) {
  const g = trap([105, 700], 50, 12, 9, 16, 10, 24);
  drawTrap(g, 1); heights(g, prog(t, T('s1'), .8));
  lab('50', [(g.A[0] + g.B[0]) / 2, g.A[1] - 30], C.accent, 32); sideLab('15', g.D, g.A, 30, C.accent, 32); sideLab('20', g.B, g.C, 30, C.accent, 32);
  A(prog(t, wt('s1', /rectangle/i) - .2, .4), () => { poly([g.Ad, g.A, g.B, g.Bd], 'rgba(47,111,214,.12)', null); lab('12', [g.A[0] + 34, 560], BLUE, 30); });
  A(prog(t, wt('s2', /left/i) - .2, .4), () => poly([g.D, g.A, g.Ad], 'rgba(242,183,5,.55)', null));
  A(prog(t, wt('s3', /nine/i) - .2, .4), () => S((g.D[0] + g.Ad[0]) / 2, g.D[1] + 38, 1, () => pill('9', 0, 0, 28, C.gold, C.ink)));
  A(prog(t, wt('s4', /right/i) - .2, .4), () => poly([g.Bd, g.B, g.C], 'rgba(242,183,5,.55)', null));
  A(prog(t, wt('s4', /sixteen/i) - .2, .4), () => S((g.Bd[0] + g.C[0]) / 2, g.D[1] + 38, 1, () => pill('16', 0, 0, 28, C.gold, C.ink)));
  A(prog(t, wt('s5', /seventy/i) - .2, .4), () => S((g.Ad[0] + g.Bd[0]) / 2, g.D[1] + 38, 1, () => pill('50', 0, 0, 28, BLUE, '#fff')));
  pillAt('DC = 9 + 50 + 16 = 75', 480, 840, t, wt('s5', /seventy/i), 34, C.accent, '#fff');
  pillAt('area = ½ (50 + 75) × 12 = 750', 480, 905, t, wt('s7', /hundred/i), 34, C.good, '#fff');
}
function sCheck(t) {
  const g = trap([105, 700], 50, 12, 9, 16, 10, 24);
  drawTrap(g, 1, false); heights(g, 1);
  A(prog(t, wt('chk2', /fifty/i) - .2, .4), () => { poly([g.Ad, g.A, g.B, g.Bd], 'rgba(47,111,214,.2)', null); lab('600', [(g.A[0] + g.B[0]) / 2, 600], BLUE, 44); });
  A(prog(t, wt('chk3', /fifty/i) - .2, .4), () => { poly([g.D, g.A, g.Ad], 'rgba(242,183,5,.55)', null); lab('54', [g.D[0] + 62, 650], C.ink, 30); });
  A(prog(t, wt('chk3', /ninety/i) - .2, .4), () => { poly([g.Bd, g.B, g.C], 'rgba(242,183,5,.55)', null); lab('96', [g.Bd[0] + 52, 650], C.ink, 34); });
  pillAt('600 + 54 + 96 = 750  ✓', 480, 860, t, wt('chk4', /checks/i), 36, C.good, '#fff');
}
function yourTurn(t) {
  const g = trap([100, 700], 30, 8, 6, 15, 15, 34);
  drawTrap(g, prog(t, T('try'), 1), false);
  A(prog(t, wt('try', /thirty/i) - .2, .4), () => lab('30', [(g.A[0] + g.B[0]) / 2, g.A[1] - 30], C.accent, 34));
  A(prog(t, wt('try', /eight/i) - .2, .4), () => { const x = 450; line([[x, g.A[1]], [x, g.D[1]]], 4, BLUE, [12, 9]); rA([x, g.D[1]], 0, 18, BLUE); lab('8', [x + 26, 560], BLUE, 34); });
  A(prog(t, wt('try2', /ten/i) - .2, .4), () => sideLab('10', g.D, g.A, 30, C.accent, 34));
  A(prog(t, wt('try2', /seventeen/i) - .2, .4), () => sideLab('17', g.B, g.C, 30, C.accent, 34));
  const t1 = wt('ans1', /triangles/i);
  heights(g, prog(t, t1 - .2, .7));
  A(prog(t, wt('ans1', /six/i, 1) - .2, .4), () => S((g.D[0] + g.Ad[0]) / 2, g.D[1] + 38, 1, () => pill('6', 0, 0, 28, C.gold, C.ink)));
  A(prog(t, wt('ans1', /fifteen/i, 1) - .2, .4), () => S((g.Bd[0] + g.C[0]) / 2, g.D[1] + 38, 1, () => pill('15', 0, 0, 28, C.gold, C.ink)));
  pillAt('area = ½ (30 + 51) × 8 = 324', 480, 860, t, wt('ans2', /twenty/i), 34, C.good, '#fff');
}
const DRAW = { hook: challenge, strat1: strategy, s1: solution, chk1: sCheck, try: yourTurn };
""")

# ================================================================ Geometry problem sets (gps-*, unlisted): publicly posted AMC 8 problems
# ---------------------------------------------------------------- gps-01  2014 AMC 8 #14 (answer B, 13)
check_((5 * 6 * 2 // 5, 5 ** 2 + 12 ** 2), (12, 13 ** 2)); check_((6 * 4 * 2 // 6, 6 ** 2 + 8 ** 2), (8, 10 ** 2))
video(id="gps-01", slug="rectangle-and-triangle-trapezoid", kind="problem", year=2014, pnum=14, answer="B", uses=["geo-05", "geo-03"],
  title="Same Area, Find the Slanted Side", idea="Area gives the leg, a triple gives the rest",
  big="the triangle has the rectangle's area, 30, so ½ × 5 × CE = 30 gives CE = 12, and the 5-12-13 triple gives DE = 13.",
  tags=["area", "right triangle", "Pythagorean triples", "trapezoid", "rectangle"],
  lines=[("hook", "A rectangle and a right triangle have exactly the same area. Put them side by side. How long is the slanted edge?"),
         ("q1", "This one is from the twenty fourteen A M C eight. Rectangle A B C D sits next to right triangle D C E."),
         ("q2", "The rectangle is five tall and six wide. And the rectangle and the triangle have the same area."),
         ("q3", "Together they make a trapezoid. What is D E? The choices are twelve, thirteen, fourteen, fifteen, and sixteen."),
         ("strat1", "Now, before we calculate anything, let's think. What makes this problem hard?"),
         ("strat2", "We want the slanted side D E, but we only know one leg of the triangle. The bottom leg, C E, is missing."),
         ("strat3", "So let's change the question. Use the equal areas to find the missing leg first."),
         ("strat4", "Once we know both legs, the right triangle hands us D E. And keep an eye out for a Pythagorean triple."),
         ("strat5", "So the big idea: the area gives the leg, and a triple gives the slanted side."),
         ("s1", "Okay, step one. The rectangle's area is five times six, which is thirty."),
         ("s2", "So the triangle's area is also thirty. Its height is D C, which is five, the same as A B."),
         ("s3", "Next, step two. Half of five times C E is thirty. So five times C E is sixty, and C E is twelve."),
         ("s4", "Then, step three. The legs are five and twelve. Five, twelve, thirteen is a triple we know!"),
         ("s5", "So D E is thirteen. Answer B."),
         ("chk1", "Now, let's check with the Pythagorean theorem itself."),
         ("chk2", "Five squared is twenty five. Twelve squared is one hundred forty four."),
         ("chk3", "Twenty five plus one hundred forty four is one hundred sixty nine. And thirteen squared is one hundred sixty nine."),
         ("chk4", "So D E is thirteen. It checks out!"),
         ("m1", "A common mistake: forgetting the half in the triangle's area. Then C E comes out as six, and D E isn't even a choice."),
         ("m2", "Another trap: answering twelve. That's C E, the bottom of the triangle, not the slanted side D E."),
         ("try", "Now, your turn. A rectangle is six tall and four wide. A right triangle shares its six tall side."),
         ("try2", "The triangle has the same area as the rectangle. How long is the triangle's slanted side?"),
         ("pause", "Pause the video now and try it yourself!"),
         ("ans1", "Okay, the rectangle's area is twenty four. Half of six times the bottom is twenty four, so the bottom is eight."),
         ("ans2", "The legs are six and eight, a doubled three, four, five. The slanted side is ten."),
         ("recap", "Let's recap. When two shapes share an area, use it to find a missing length. Then look for a Pythagorean triple."),
         ("cta", CTA_LINE)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[
              dict(at="hook", word="slanted", kind="note", text="Same area: how long is the slanted edge?"),
              dict(at="q2", word="wide", kind="bullet", text="Rectangle ABCD: 5 tall, 6 wide"),
              dict(at="q2", word="same", kind="bullet", text="Right triangle DCE: same area"),
              dict(at="q3", word="choices", kind="note", text="DE?  (A) 12  (B) 13  (C) 14  (D) 15  (E) 16")]),
          dict(from_="strat1", section="STRATEGY", head="Area gives the leg, a triple gives the rest", wide=True, items=[
              dict(at="strat2", word="missing", kind="warn", text="✗ Only one leg of the triangle is known"),
              dict(at="strat3", word="areas", kind="good", text="Equal areas → the missing leg CE"),
              dict(at="strat4", word="triple", kind="good", text="Two legs → DE (watch for a triple)")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Area first, then the triple", items=[
              dict(at="s1", word="thirty", text="Rectangle: 5 × 6 = 30"),
              dict(at="s3", word="twelve", text="½ × 5 × CE = 30 → CE = 12"),
              dict(at="s4", word="triple", text="Legs 5 and 12: the 5-12-13 triple"),
              dict(at="s5", word="Answer", kind="answer", text="(B) DE = 13")]),
          dict(from_="chk1", section="CHECK ANOTHER WAY", head="Use a² + b² = c²", items=[
              dict(at="chk2", word="Twelve", text="5² + 12² = 25 + 144"),
              dict(at="chk3", word="thirteen", text="= 169 = 13²"),
              dict(at="chk4", word="checks", kind="good", text="DE = 13  ✓")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[
              dict(at="m1", word="half", kind="warn", text="✗ Forgetting the ½: CE = 6, and DE isn't a choice"),
              dict(at="m2", word="twelve", kind="warn", text="✗ Answering 12: that's CE, not DE")]),
          dict(from_="try", section="YOUR TURN", pause=True, items=[
              dict(at="try", word="wide", kind="bullet", text="Rectangle 6 tall, 4 wide"),
              dict(at="try2", word="slanted", kind="bullet", text="Right triangle with the same area: slanted side?"),
              dict(at="ans1", word="eight", text="½ × 6 × bottom = 24 → bottom 8"),
              dict(at="ans2", word="ten", kind="answer", text="6-8-10: the slanted side is 10")]),
          dict(from_="recap", section="RECAP", items=[
              dict(at="recap", word="area", kind="good", text="Shared area → missing length"),
              dict(at="recap", word="triple", kind="note", text="Then look for a Pythagorean triple")])],
  sfx=[("strat3", "change", "pop"), ("s5", "Answer", "ding")],
  js=r"""
/* rectangle (width w, height h) joined to right triangle with bottom e, unit u, bottom-left B */
function shape(B, w, h, e, u) { const Ab = [B[0], B[1] - h * u], Cc = [B[0] + w * u, B[1]], D = [Cc[0], Ab[1]], E = [Cc[0] + e * u, B[1]]; return { A: Ab, B, C: Cc, D, E }; }
function draw(g, k, names = true, fillR = 'rgba(47,111,214,.10)', fillT = 'rgba(242,183,5,.25)') {
  tri([g.A, g.B, g.C, g.D], k, fillR, C.ink, 5); tri([g.D, g.C, g.E], prog(k, .3, .7), fillT, C.ink, 5);
  A(prog(k, .8, .2), () => { rA(g.C, 0, 20); if (names) { ptN('A', g.A, 135, 34); ptN('B', g.B, 225, 34); ptN('C', g.C, 270, 34); ptN('D', g.D, 60, 34); ptN('E', g.E, 330, 34); } });
}
function challenge(t) {
  const g = shape([110, 700], 6, 5, 12, 40); draw(g, prog(t, T('hook'), 1.2));
  A(prog(t, wt('q2', /tall/i) - .2, .4), () => lab('5', [g.A[0] - 30, (g.A[1] + g.B[1]) / 2], C.accent, 34));
  A(prog(t, wt('q2', /wide/i) - .2, .4), () => lab('6', [(g.A[0] + g.D[0]) / 2, g.A[1] - 30], C.accent, 34));
  A(prog(t, wt('q2', /same/i) - .2, .4), () => { lab('area', [(g.A[0] + g.C[0]) / 2, 600], BLUE, 30); lab('same area', [g.C[0] + 130, 650], C.gold, 30); });
  A(prog(t, wt('q3', /What/i) - .2, .4), () => sideLab('?', g.D, g.E, 34, C.bad, 44));
}
function strategy(t) {
  const g = shape([150, 560], 6, 5, 12, 24); draw(g, 1, false);
  lab('5', [g.A[0] - 24, (g.A[1] + g.B[1]) / 2], C.accent, 30); lab('6', [(g.A[0] + g.D[0]) / 2, g.A[1] - 24], C.accent, 30);
  A(prog(t, wt('strat2', /slanted/i) - .2, .4), () => sideLab('?', g.D, g.E, 30, C.bad, 40));
  A(prog(t, wt('strat2', /missing/i) - .2, .4), () => lab('?', [(g.C[0] + g.E[0]) / 2, g.C[1] + 34], C.bad, 40));
  const t3 = wt('strat3', /areas/i);
  A(win(t, t3 - .2, T('strat5') + 2, .3, .3), () => S(1250, 290, pop(t, t3 - .2), () => pill('equal areas → the missing leg', 0, 0, 44, C.gold, C.ink)));
  pillAt('two legs → slanted side (a triple?)', 1250, 410, t, wt('strat4', /triple/i), 40, C.good, '#fff');
}
function solution(t) {
  const g = shape([110, 700], 6, 5, 12, 40); draw(g, 1);
  lab('5', [g.A[0] - 30, (g.A[1] + g.B[1]) / 2], C.accent, 34); lab('6', [(g.A[0] + g.D[0]) / 2, g.A[1] - 30], C.accent, 34);
  A(prog(t, wt('s1', /thirty/i) - .2, .4), () => { poly([g.A, g.B, g.C, g.D], 'rgba(47,111,214,.25)', null); lab('30', [(g.A[0] + g.C[0]) / 2, 600], BLUE, 44); });
  A(prog(t, wt('s2', /thirty/i) - .2, .4), () => { poly([g.D, g.C, g.E], 'rgba(242,183,5,.45)', null); lab('30', [g.C[0] + 110, 655], C.ink, 40); });
  A(prog(t, wt('s2', /five/i) - .2, .4), () => lab('5', [g.C[0] - 26, (g.C[1] + g.D[1]) / 2], C.good, 32));
  A(prog(t, wt('s3', /twelve/i) - .2, .4), () => S((g.C[0] + g.E[0]) / 2, g.C[1] + 38, pop(t, wt('s3', /twelve/i) - .2), () => pill('12', 0, 0, 30, C.gold, C.ink)));
  A(win(t, wt('s3', /Half/i) - .2, T('s4'), .3, .2), () => S(480, 850, 1, () => pill('½ × 5 × CE = 30', 0, 0, 36, C.accent, '#fff')));
  A(prog(t, wt('s5', /thirteen/i) - .2, .4), () => { sidePill('13', g.D, g.E, 40, 1, C.good, '#fff', 32); S(480, 850, pop(t, wt('s5', /thirteen/i) - .2), () => pill('5, 12, 13 → DE = 13', 0, 0, 36, C.good, '#fff')); });
}
function sCheck(t) {
  const R = [200, 720], Bp = [740, 720], Tp = [200, 495];
  tri([R, Bp, Tp], 1, 'rgba(242,183,5,.35)', C.ink, 5); rA(R, 0, 22);
  lab('5', [R[0] - 30, 607], C.accent, 34); lab('12', [470, 756], C.accent, 34);
  A(prog(t, wt('chk4', /thirteen/i) - .3, .4), () => sideLab('13', Tp, Bp, 34, C.good, 36));
  textAt('5² + 12² = 25 + 144', 480, 300, t, wt('chk2', /Five/i), 40, C.ink, 900);
  textAt('= 169 = 13²', 480, 370, t, wt('chk3', /thirteen/i), 40, C.ink, 900);
  pillAt('DE = 13  ✓', 480, 860, t, wt('chk4', /checks/i), 38, C.good, '#fff');
}
function yourTurn(t) {
  const g = shape([150, 720], 4, 6, 8, 60); draw(g, prog(t, T('try'), 1.2), false, 'rgba(47,111,214,.10)', 'rgba(242,183,5,.25)');
  A(prog(t, wt('try', /six/i) - .2, .4), () => lab('6', [g.A[0] - 30, (g.A[1] + g.B[1]) / 2], C.accent, 34));
  A(prog(t, wt('try', /four/i) - .2, .4), () => lab('4', [(g.A[0] + g.D[0]) / 2, g.A[1] - 30], C.accent, 34));
  const t10 = wt('ans2', /ten/i);
  A(win(t, wt('try2', /slanted/i) - .2, t10, .3, .2), () => sideLab('?', g.D, g.E, 34, C.bad, 44));
  A(prog(t, wt('ans1', /eight/i) - .2, .4), () => S((g.C[0] + g.E[0]) / 2, g.C[1] + 38, 1, () => pill('8', 0, 0, 30, C.gold, C.ink)));
  A(prog(t, t10 - .2, .4), () => sidePill('10', g.D, g.E, 40, 1, C.good, '#fff', 32));
}
const DRAW = { hook: challenge, strat1: strategy, s1: solution, chk1: sCheck, try: yourTurn };
""")

# ---------------------------------------------------------------- gps-02  2015 AMC 8 #19 (answer A, 1/6)
def _shoe(p): return abs(sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p)))) / 2
check_((_shoe([(1, 3), (5, 1), (4, 4)]), 12 - 4 - 1.5 - 1.5, 5 / 30), (5.0, 5.0, 1 / 6))
check_((_shoe([(0, 0), (4, 1), (1, 3)]), 12 - 2 - 3 - 1.5), (5.5, 5.5))
video(id="gps-02", slug="triangle-on-a-grid", kind="problem", year=2015, pnum=19, answer="A", uses=["geo-07", "geo-05"],
  title="Box the Slanted Triangle", idea="Box it, then subtract the corners",
  big="no side of the triangle follows the grid, so box it in a 4 × 3 rectangle (area 12) and subtract the three right triangles at the corners (4, 1½ and 1½): the triangle is 5 of the grid's 30 squares, 1/6.",
  tags=["coordinate geometry", "area", "grid", "triangle area", "fractions"],
  lines=[("hook", "A slanted triangle sits on a grid. None of its sides lines up with the grid lines. How much of the grid does it cover?"),
         ("q1", "From the twenty fifteen A M C eight: a triangle has corners A at one, three, B at five, one, and C at four, four."),
         ("q2", "It's drawn on a grid six units wide and five units tall. What fraction of the grid does the triangle cover?"),
         ("q3", "The choices are one sixth, one fifth, one fourth, one third, and one half."),
         ("strat1", "Now, before we calculate anything, let's think. What makes this problem hard?"),
         ("strat2", "All three sides are slanted, so there's no easy base or height. Measuring them would take square roots."),
         ("strat3", "So let's change the question. Box the triangle in with a rectangle that follows the grid lines."),
         ("strat4", "The box is easy to measure. And the pieces outside the triangle are right triangles, which are easy too."),
         ("strat5", "So the big idea: box it in, then subtract the corners."),
         ("s1", "Okay, step one. Box the triangle. The box runs across from one to five, and up from one to four."),
         ("s2", "So the box is four wide and three tall. Its area is twelve."),
         ("s3", "Next, step two. Find the three corner triangles. The bottom one has legs four and two, so its area is four."),
         ("s4", "The right one has legs one and three, so its area is one and a half. The top left one is the same size."),
         ("s5", "Then, step three. The triangle is twelve, minus four, minus one and a half, minus one and a half. That's five."),
         ("s6", "The whole grid is six times five, thirty squares. Five out of thirty is one sixth. Answer A."),
         ("chk1", "Now, let's check another way. Draw an upright line from C straight down to side A B."),
         ("chk2", "Side A B drops one unit for every two across. So the line meets it at a height of one and a half."),
         ("chk3", "So the line is two and a half long. It splits the triangle into two triangles, three wide and one wide."),
         ("chk4", "Their areas are three and three quarters, and one and a quarter. Together that's five. It checks out!"),
         ("m1", "A common mistake: multiplying two slanted sides together. Base and height must meet at a right angle."),
         ("m2", "Another trap: stopping at the area, five. The question asks for a fraction of the grid, five out of thirty."),
         ("try", "Now, your turn. A triangle has corners at zero, zero, at four, one, and at one, three."),
         ("try2", "Find its area. Box it in, then subtract the corners."),
         ("pause", "Pause the video now and try it yourself!"),
         ("ans1", "Okay, the box is four by three, area twelve. The corner triangles have areas two, three, and one and a half."),
         ("ans2", "Twelve minus six and a half leaves five and a half square units."),
         ("recap", "Let's recap. For a slanted shape on a grid, box it in with a rectangle, then subtract the right triangles at the corners."),
         ("cta", CTA_LINE)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[
              dict(at="hook", word="grid", kind="note", text="How much of the grid does it cover?"),
              dict(at="q1", word="corners", kind="bullet", text="A(1, 3), B(5, 1), C(4, 4)"),
              dict(at="q2", word="tall", kind="bullet", text="Grid: 6 by 5"),
              dict(at="q3", word="choices", kind="note", text="(A) 1/6  (B) 1/5  (C) 1/4  (D) 1/3  (E) 1/2")]),
          dict(from_="strat1", section="STRATEGY", head="Box it, then subtract the corners", wide=True, items=[
              dict(at="strat2", word="slanted", kind="warn", text="✗ No side follows the grid: no easy base or height"),
              dict(at="strat3", word="Box", kind="good", text="Box it in a grid rectangle"),
              dict(at="strat4", word="right", kind="good", text="The leftover corners are right triangles")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Box minus corners", items=[
              dict(at="s2", word="twelve", text="Box: 4 × 3 = 12"),
              dict(at="s4", word="half", text="Corners: 4 + 1½ + 1½ = 7"),
              dict(at="s5", word="five", text="Triangle: 12 − 7 = 5"),
              dict(at="s6", word="Answer", kind="answer", text="(A) 5/30 = 1/6")]),
          dict(from_="chk1", section="CHECK ANOTHER WAY", head="Cut it with an upright line", items=[
              dict(at="chk3", word="half", text="Line from C down to AB: 2½ long"),
              dict(at="chk4", word="quarters", text="Areas ½ × 2½ × 3 and ½ × 2½ × 1"),
              dict(at="chk4", word="checks", kind="good", text="3¾ + 1¼ = 5  ✓")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[
              dict(at="m1", word="slanted", kind="warn", text="✗ Slanted sides don't meet at a right angle"),
              dict(at="m2", word="fraction", kind="warn", text="✗ Answering 5: the question asks for a fraction")]),
          dict(from_="try", section="YOUR TURN", pause=True, items=[
              dict(at="try", word="three", kind="bullet", text="Triangle (0, 0), (4, 1), (1, 3)"),
              dict(at="try2", word="area", kind="bullet", text="Area?"),
              dict(at="ans1", word="half", text="Box 12, corners 2 + 3 + 1½"),
              dict(at="ans2", word="half", kind="answer", text="12 − 6½ = 5½")]),
          dict(from_="recap", section="RECAP", items=[
              dict(at="recap", word="box", kind="good", text="Slanted shape on a grid: box it in"),
              dict(at="recap", word="subtract", kind="note", text="Subtract the corner right triangles")])],
  sfx=[("strat3", "Box", "pop"), ("s6", "Answer", "ding")],
  js=r"""
function grid(o, u, x1, y1, k = 1, axes = true) {
  const G = (x, y) => [o[0] + x * u, o[1] - y * u];
  A(k, () => { for (let x = 0; x <= x1; x++) line([G(x, 0), G(x, y1)], 2, '#cfc8de'); for (let y = 0; y <= y1; y++) line([G(0, y), G(x1, y)], 2, '#cfc8de');
    if (axes) { line([G(0, 0), G(x1, 0)], 4, C.ink); line([G(0, 0), G(0, y1)], 4, C.ink); } });
  return G;
}
const TA = [1, 3], TB = [5, 1], TC = [4, 4];
function triG(G, k, fill = 'rgba(107,63,196,.35)', names = true) { tri([G(...TA), G(...TB), G(...TC)], k, fill, C.ink, 5); if (names) A(prog(k, .7, .3), () => { ptN('A', G(...TA), 200, 32); ptN('B', G(...TB), 330, 32); ptN('C', G(...TC), 80, 32); }); }
function corners(G, k3, k4, k5) {
  A(k3, () => { poly([G(1, 1), G(5, 1), G(1, 3)], 'rgba(242,183,5,.55)', C.ink, 2); text('4', ...G(2, 1.6), 34, C.ink, 900); });
  A(k4, () => { poly([G(5, 1), G(5, 4), G(4, 4)], 'rgba(242,183,5,.55)', C.ink, 2); text('1½', ...G(4.7, 3), 26, C.ink, 900); });
  A(k5, () => { poly([G(1, 3), G(1, 4), G(4, 4)], 'rgba(242,183,5,.55)', C.ink, 2); text('1½', ...G(1.9, 3.7), 26, C.ink, 900); });
}
function challenge(t) {
  const G = grid([170, 800], 110, 6, 5, prog(t, T('hook'), .6));
  triG(G, prog(t, T('hook') + .4, .8));
  A(prog(t, wt('q1', /corners/i), .5), () => { text('(1, 3)', ...G(.95, 3.45), 26, C.accent, 900); text('(5, 1)', ...G(5.45, .6), 26, C.accent, 900); text('(4, 4)', ...G(4.5, 4.35), 26, C.accent, 900); });
  A(prog(t, wt('q2', /wide/i) - .2, .4), () => text('6', ...G(3, -.4), 30, C.muted, 900)); A(prog(t, wt('q2', /tall/i) - .2, .4), () => text('5', ...G(-.35, 2.5), 30, C.muted, 900));
}
function strategy(t) {
  const G = grid([200, 580], 70, 6, 5, 1); triG(G, 1, 'rgba(107,63,196,.35)', false);
  A(win(t, wt('strat2', /slanted/i) - .2, T('strat3'), .3, .3), () => { [[TA, TB], [TB, TC], [TC, TA]].forEach(([a, b]) => line([G(...a), G(...b)], 7, C.bad)); text('every side is slanted', 1250, 330, 40, C.bad, 900); });
  const t3 = wt('strat3', /Box/i);
  A(prog(t, t3 - .2, .4), () => line([G(1, 1), G(5, 1), G(5, 4), G(1, 4), G(1, 1)], 5, BLUE, [12, 8]));
  A(win(t, t3 - .2, T('strat5') + 2, .3, .3), () => S(1250, 290, pop(t, t3 - .2), () => pill('box it in', 0, 0, 46, C.gold, C.ink)));
  corners(G, prog(t, wt('strat4', /right/i) - .2, .4), prog(t, wt('strat4', /right/i), .4), prog(t, wt('strat4', /right/i) + .2, .4));
  pillAt('triangle = box − corners', 1250, 410, t, wt('strat5', /subtract/i), 44, C.good, '#fff');
}
function solution(t) {
  const G = grid([170, 800], 110, 6, 5, 1); triG(G, 1);
  const t1 = wt('s1', /Box/i);
  A(prog(t, t1 - .2, .4), () => line([G(1, 1), G(5, 1), G(5, 4), G(1, 4), G(1, 1)], 6, BLUE, [12, 8]));
  A(prog(t, wt('s2', /twelve/i) - .2, .4) * (1 - prog(t, T('s3'), .3)), () => S(...G(3, 2.5), pop(t, wt('s2', /twelve/i) - .2), () => pill('box 12', 0, 0, 34, BLUE, '#fff')));
  corners(G, prog(t, wt('s3', /bottom/i) - .2, .4), prog(t, wt('s4', /right/i) - .2, .4), prog(t, wt('s4', /top/i) - .2, .4));
  A(prog(t, wt('s5', /five/i) - .2, .4), () => S(...G(3.3, 2.7), pop(t, wt('s5', /five/i) - .2), () => pill('5', 0, 0, 34, C.accent, '#fff')));
  pillAt('5 / 30 = 1/6', 500, 880, t, wt('s6', /sixth/i), 38, C.good, '#fff');
}
function sCheck(t) {
  const G = grid([170, 800], 110, 6, 5, 1); triG(G, 1);
  const k = prog(t, wt('chk1', /line/i) - .2, .7);
  seg(G(4, 4), G(4, 1.5), k, 6, BLUE); A(prog(k, .9, .1), () => dot(...G(4, 1.5), 8, BLUE));
  A(prog(t, wt('chk3', /half/i) - .2, .4), () => S(...G(4.45, 2.75), 1, () => pill('2½', 0, 0, 28, BLUE, '#fff')));
  A(prog(t, wt('chk3', /three/i) - .2, .4), () => { poly([G(...TA), G(4, 4), G(4, 1.5)], 'rgba(242,183,5,.5)', null); text('3', ...G(2.5, .5), 30, C.gold, 900); });
  A(prog(t, wt('chk3', /one/i) - .2, .4), () => { poly([G(...TB), G(4, 4), G(4, 1.5)], 'rgba(26,127,75,.35)', null); text('1', ...G(4.5, .5), 30, C.good, 900); });
  pillAt('3¾ + 1¼ = 5  ✓', 500, 880, t, wt('chk4', /checks/i), 38, C.good, '#fff');
}
function yourTurn(t) {
  const G = grid([200, 790], 120, 5, 4, prog(t, T('try'), .6)), P0 = [0, 0], P1 = [4, 1], P2 = [1, 3];
  tri([G(...P0), G(...P1), G(...P2)], prog(t, wt('try', /corners/i), .8), 'rgba(107,63,196,.35)', C.ink, 5);
  A(prog(t, wt('try', /corners/i) + .4, .4), () => { text('(0, 0)', ...G(-.1, -.3), 26, C.accent, 900); text('(4, 1)', ...G(4.45, .75), 26, C.accent, 900); text('(1, 3)', ...G(1, 3.3), 26, C.accent, 900); });
  const t1 = wt('ans1', /box/i);
  A(prog(t, t1 - .2, .4), () => line([G(0, 0), G(4, 0), G(4, 3), G(0, 3), G(0, 0)], 6, BLUE, [12, 8]));
  A(prog(t, wt('ans1', /two/i) - .2, .4), () => { poly([G(0, 0), G(4, 0), G(4, 1)], 'rgba(242,183,5,.55)', C.ink, 2); text('2', ...G(3, .3), 30, C.ink, 900); });
  A(prog(t, wt('ans1', /three/i, 1) - .2, .4), () => { poly([G(4, 1), G(4, 3), G(1, 3)], 'rgba(242,183,5,.55)', C.ink, 2); text('3', ...G(3.3, 2.4), 30, C.ink, 900); });
  A(prog(t, wt('ans1', /half/i) - .2, .4), () => { poly([G(0, 0), G(0, 3), G(1, 3)], 'rgba(242,183,5,.55)', C.ink, 2); text('1½', ...G(.35, 2.3), 26, C.ink, 900); });
  pillAt('12 − 6½ = 5½', 500, 880, t, wt('ans2', /five/i), 38, C.good, '#fff');
}
const DRAW = { hook: challenge, strat1: strategy, s1: solution, chk1: sCheck, try: yourTurn };
""")

# ---------------------------------------------------------------- gps-03  2022 AMC 8 #18 (answer C, 40)
check_((_shoe([(-3, 0), (2, 0), (5, 4), (0, 4)]) * 2, _shoe([(-2, -2), (6, 2), (4, 6), (-4, 2)]), 80 - 16 - 4 - 16 - 4), (40.0, 40.0, 40))
check_((_shoe([(0, 0), (5, 0), (9, 3), (4, 3)]) * 2, 5 ** 2, 4 ** 2 + 3 ** 2), (30.0, 25, 25))   # your turn: a rhombus (5 = √(4² + 3²)), rectangle 30
video(id="gps-03", slug="rectangle-from-its-midpoints", kind="problem", year=2022, pnum=18, answer="C", uses=["geo-07", "geo-05"],
  title="A Rectangle Known Only by Its Midpoints", idea="The midpoint shape is exactly half",
  big="joining the side midpoints of any rectangle makes a shape with exactly half its area; here that shape is a parallelogram with base 5 and height 4, area 20, so the rectangle is 40.",
  tags=["coordinate geometry", "midpoints", "area", "rectangle", "parallelogram"],
  lines=[("hook", "You're given only the midpoints of a rectangle's four sides. Can you find its area without finding a single corner?"),
         ("q1", "This one is from the twenty twenty two A M C eight. We know the midpoints of the four sides of a rectangle."),
         ("q2", "They are negative three, zero, then two, zero, then five, four, and zero, four."),
         ("q3", "What is the area of the rectangle? The choices are twenty, twenty five, forty, fifty, and eighty."),
         ("strat1", "Now, before we calculate anything, let's think. What makes this problem hard?"),
         ("strat2", "The rectangle is tilted. Finding its corners would mean working with slanted lines."),
         ("strat3", "So let's change the question. Join the four midpoints. They make a shape that's easy to measure on the grid."),
         ("strat4", "And here's the key. That midpoint shape always covers exactly half of the rectangle."),
         ("strat5", "So the big idea: find the area of the midpoint shape, then double it."),
         ("s1", "Okay, step one. Join the midpoints in order. The bottom side runs from negative three to two, so it's five long."),
         ("s2", "The top side runs from zero to five, also five long, and both sides are flat. So the shape is a parallelogram."),
         ("s3", "Its height is four, from zero up to four. So its area is five times four, which is twenty."),
         ("s4", "Next, step two. Why is the rectangle exactly double? Draw two lines joining opposite midpoints."),
         ("s5", "They cut the rectangle into four small rectangles. Each side of the midpoint shape cuts one of them exactly in half."),
         ("s6", "Then, step three. The midpoint shape is half the rectangle, so the rectangle is twice twenty. That's forty. Answer C."),
         ("chk1", "Now, let's check by finding the actual corners. Each corner sits where two neighboring sides meet."),
         ("chk2", "They turn out to be negative two, negative two, then six, two, then four, six, and negative four, two."),
         ("chk3", "Box the rectangle in a ten by eight box, area eighty. The four corner triangles have areas sixteen, four, sixteen, and four."),
         ("chk4", "Eighty minus forty is forty. It checks out!"),
         ("m1", "A common mistake: answering twenty. That's the midpoint shape, and the rectangle is double it."),
         ("m2", "Another trap: treating the rectangle as if it sits flat on the grid. It's tilted, so its sides aren't simple differences."),
         ("try", "Now, your turn. A rectangle's side midpoints are zero, zero, then five, zero, then nine, three, and four, three."),
         ("try2", "Now, what is the area of the rectangle?"),
         ("pause", "Pause the video now and try it yourself!"),
         ("ans1", "Okay, the midpoint shape has a flat base of five and a height of three. Its area is fifteen."),
         ("ans2", "The rectangle is double that. Its area is thirty."),
         ("recap", "Let's recap. Joining the midpoints of a rectangle's sides makes a shape with exactly half its area. Find that, then double it."),
         ("cta", CTA_LINE)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[
              dict(at="hook", word="corner", kind="note", text="Area from the four side midpoints?"),
              dict(at="q2", word="three", kind="bullet", text="(−3, 0), (2, 0), (5, 4), (0, 4)"),
              dict(at="q3", word="choices", kind="note", text="Area?  (A) 20  (B) 25  (C) 40  (D) 50  (E) 80")]),
          dict(from_="strat1", section="STRATEGY", head="The midpoint shape is exactly half", wide=True, items=[
              dict(at="strat2", word="tilted", kind="warn", text="✗ Tilted rectangle: corners are hard to find"),
              dict(at="strat3", word="Join", kind="good", text="Join the midpoints: easy to measure"),
              dict(at="strat4", word="half", kind="good", text="Midpoint shape = ½ of the rectangle")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Measure, then double", items=[
              dict(at="s2", word="parallelogram", text="Parallelogram: base 5"),
              dict(at="s3", word="twenty", text="Height 4: area 5 × 4 = 20"),
              dict(at="s5", word="half", text="Each small rectangle is cut in half"),
              dict(at="s6", word="Answer", kind="answer", text="(C) 2 × 20 = 40")]),
          dict(from_="chk1", section="CHECK ANOTHER WAY", head="Find the corners, then box it", items=[
              dict(at="chk2", word="negative", text="Corners (−2, −2), (6, 2), (4, 6), (−4, 2)"),
              dict(at="chk3", word="eighty", text="Box 10 × 8 = 80; corners 16 + 4 + 16 + 4 = 40"),
              dict(at="chk4", word="checks", kind="good", text="80 − 40 = 40  ✓")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[
              dict(at="m1", word="twenty", kind="warn", text="✗ 20 is the midpoint shape, not the rectangle"),
              dict(at="m2", word="tilted", kind="warn", text="✗ The rectangle is tilted: not simple differences")]),
          dict(from_="try", section="YOUR TURN", pause=True, items=[
              dict(at="try", word="midpoints", kind="bullet", text="Midpoints (0, 0), (5, 0), (9, 3), (4, 3)"),
              dict(at="try2", word="area", kind="bullet", text="Area of the rectangle?"),
              dict(at="ans1", word="fifteen", text="Midpoint shape: 5 × 3 = 15"),
              dict(at="ans2", word="thirty", kind="answer", text="Rectangle: 2 × 15 = 30")]),
          dict(from_="recap", section="RECAP", items=[
              dict(at="recap", word="half", kind="good", text="Midpoint shape = ½ rectangle"),
              dict(at="recap", word="double", kind="note", text="Measure it on the grid, then double")])],
  sfx=[("strat4", "half", "pop"), ("s6", "Answer", "ding")],
  js=r"""
function grid(o, u, x0, x1, y0, y1, k = 1) {
  const G = (x, y) => [o[0] + x * u, o[1] - y * u];
  A(k, () => { for (let x = x0; x <= x1; x++) line([G(x, y0), G(x, y1)], 2, '#d6d0e4'); for (let y = y0; y <= y1; y++) line([G(x0, y), G(x1, y)], 2, '#d6d0e4');
    line([G(x0, 0), G(x1, 0)], 3, C.muted); line([G(0, y0), G(0, y1)], 3, C.muted); });
  return G;
}
const M = [[-3, 0], [2, 0], [5, 4], [0, 4]], RC = [[-2, -2], [6, 2], [4, 6], [-4, 2]], CEN = [1, 2];
function mids(G, k, labels = true) { A(k, () => M.forEach((m, i) => { dot(...G(...m), 9, C.bad); if (labels) text(['(−3, 0)', '(2, 0)', '(5, 4)', '(0, 4)'][i], ...add(G(...m), [[-40, 30, 40, -40][i], [30, 30, -26, -28][i]]), 24, C.bad, 900); })); }
function challenge(t) {
  const G = grid([415, 695], 52, -5, 7, -3, 7, prog(t, T('hook'), .6));
  A(prog(t, wt('q1', /rectangle/i) - .2, .5), () => line([...RC.map(p => G(...p)), G(...RC[0])], 4, C.muted, [10, 9]));
  mids(G, prog(t, wt('q2', /They/i), .6));
  A(prog(t, wt('q3', /area/i) - .2, .4), () => lab('area = ?', G(1, 2), C.bad, 36));
}
function strategy(t) {
  const G = grid([700, 520], 34, -5, 7, -3, 7, 1);
  line([...RC.map(p => G(...p)), G(...RC[0])], 4, C.ink); mids(G, 1, false);
  A(win(t, wt('strat2', /tilted/i) - .2, T('strat3'), .3, .3), () => { RC.forEach(p => lab('?', add(G(...p), [0, -26]), C.bad, 30)); text('corners: slanted lines, hard', 1400, 330, 38, C.bad, 900); });
  const t3 = wt('strat3', /Join/i);
  tri(M.map(p => G(...p)), prog(t, t3 - .2, .6), 'rgba(242,183,5,.5)', C.accent, 4);
  A(prog(t, wt('strat4', /half/i) - .2, .4), () => S(1400, 300, pop(t, wt('strat4', /half/i) - .2), () => pill('midpoint shape = ½ rectangle', 0, 0, 42, C.gold, C.ink)));
  pillAt('find it, then double it', 1400, 420, t, wt('strat5', /double/i), 42, C.good, '#fff');
}
function solution(t) {
  const G = grid([415, 695], 52, -5, 7, -3, 7, 1);
  line([...RC.map(p => G(...p)), G(...RC[0])], 4, C.ink); mids(G, 1, false);
  tri(M.map(p => G(...p)), prog(t, T('s1'), .7), 'rgba(242,183,5,.5)', C.accent, 4);
  A(prog(t, wt('s1', /five/i) - .2, .4), () => S(...G(-.5, -.6), 1, () => pill('5', 0, 0, 28, C.accent, '#fff')));
  A(prog(t, wt('s2', /five/i) - .2, .4), () => S(...G(2.5, 4.6), 1, () => pill('5', 0, 0, 28, C.accent, '#fff')));
  A(prog(t, wt('s3', /four/i) - .2, .4), () => { line([G(0, 0), G(0, 4)], 4, BLUE, [10, 8]); S(...G(-.6, 2), 1, () => pill('4', 0, 0, 28, BLUE, '#fff')); });
  A(prog(t, wt('s3', /twenty/i) - .2, .4) * (1 - prog(t, T('s4'), .3)), () => S(...G(1.3, 2), pop(t, wt('s3', /twenty/i) - .2), () => pill('20', 0, 0, 36, C.good, '#fff')));
  const t4 = wt('s4', /Draw/i);
  A(prog(t, t4 - .2, .5), () => { line([G(...M[0]), G(...M[2])], 4, BLUE, [10, 8]); line([G(...M[1]), G(...M[3])], 4, BLUE, [10, 8]); });
  A(prog(t, wt('s5', /half/i) - .2, .4), () => { [[RC[0], M[0], M[1]], [RC[1], M[1], M[2]], [RC[2], M[2], M[3]], [RC[3], M[3], M[0]]].forEach(([c, a, b]) => poly([G(...c), G(...a), G(...b)], 'rgba(185,179,200,.45)', null)); });
  pillAt('rectangle = 2 × 20 = 40', 480, 885, t, wt('s6', /forty/i), 36, C.good, '#fff');
}
function sCheck(t) {
  const G = grid([415, 695], 52, -5, 7, -3, 7, 1);
  line([...RC.map(p => G(...p)), G(...RC[0])], 5, C.ink); mids(G, 1, false);
  A(prog(t, wt('chk2', /negative/i) - .2, .5), () => RC.forEach((p, i) => { dot(...G(...p), 9, C.accent); text(['(−2, −2)', '(6, 2)', '(4, 6)', '(−4, 2)'][i], ...add(G(...p), [[0, 32], [56, 0], [0, -30], [-60, 0]][i]), 24, C.accent, 900); }));
  A(prog(t, wt('chk3', /Box/i) - .2, .4), () => line([G(-4, -2), G(6, -2), G(6, 6), G(-4, 6), G(-4, -2)], 5, BLUE, [12, 8]));
  A(prog(t, wt('chk3', /corner/i) - .2, .5), () => { [[[-2, -2], [6, -2], [6, 2]], [[6, 2], [6, 6], [4, 6]], [[4, 6], [-4, 6], [-4, 2]], [[-4, 2], [-4, -2], [-2, -2]]].forEach(tr => poly(tr.map(p => G(...p)), 'rgba(242,183,5,.5)', null));
    text('16', ...G(3.5, -1), 30, C.ink, 900); text('4', ...G(5.4, 4.6), 28, C.ink, 900); text('16', ...G(-1.5, 5), 30, C.ink, 900); text('4', ...G(-3.4, -.6), 28, C.ink, 900); });
  pillAt('80 − 40 = 40  ✓', 480, 885, t, wt('chk4', /checks/i), 36, C.good, '#fff');
}
function yourTurn(t) {
  const G = grid([220, 700], 60, -1, 10, -2, 5, prog(t, T('try'), .6)), MM = [[0, 0], [5, 0], [9, 3], [4, 3]];
  A(prog(t, wt('try', /midpoints/i), .6), () => MM.forEach((m, i) => { dot(...G(...m), 9, C.bad); text(['(0, 0)', '(5, 0)', '(9, 3)', '(4, 3)'][i], ...add(G(...m), [[-10, 30], [10, 30], [0, -30], [0, -30]][i]), 24, C.bad, 900); }));
  tri(MM.map(p => G(...p)), prog(t, wt('ans1', /shape/i) - .2, .6), 'rgba(242,183,5,.5)', C.accent, 4);
  A(prog(t, wt('ans1', /fifteen/i) - .2, .4), () => S(...G(4.5, 1.5), pop(t, wt('ans1', /fifteen/i) - .2), () => pill('15', 0, 0, 32, C.accent, '#fff')));
  pillAt('rectangle = 2 × 15 = 30', 480, 870, t, wt('ans2', /thirty/i), 36, C.good, '#fff');
}
const DRAW = { hook: challenge, strat1: strategy, s1: solution, chk1: sCheck, try: yourTurn };
""")

# ---------------------------------------------------------------- gps-04  2011 AMC 8 #16 (answer C, A = B)
check_((30 * (25 ** 2 - 15 ** 2) ** .5 / 2, 40 * (25 ** 2 - 20 ** 2) ** .5 / 2), (300.0, 300.0))
check_((10 * (13 ** 2 - 5 ** 2) ** .5 / 2, 24 * (13 ** 2 - 12 ** 2) ** .5 / 2), (60.0, 60.0))
video(id="gps-04", slug="two-isosceles-triangles", kind="problem", year=2011, pnum=16, answer="C", uses=["geo-03", "geo-08"],
  title="Wider Base, Same Area? Two Isosceles Triangles", idea="Draw the height, let the triples work",
  big="the height of an isosceles triangle lands in the middle of the base, so both triangles split into two 15-20-25 right triangles: both areas are 300.",
  tags=["isosceles triangle", "area", "Pythagorean triples", "height", "right triangles"],
  lines=[("hook", "Two isosceles triangles have the same two equal sides. One has a much wider base. Which one has more area?"),
         ("q1", "From the twenty eleven A M C eight: the first triangle has sides twenty five, twenty five, and thirty. Its area is A."),
         ("q2", "The second triangle has sides twenty five, twenty five, and forty. Its area is B."),
         ("q3", "How are A and B related? The choices compare them, from A is nine sixteenths of B, to A is sixteen ninths of B."),
         ("strat1", "Now, before we calculate anything, let's think. What makes this problem hard?"),
         ("strat2", "We know all three sides, but not the heights. And a wider base doesn't tell us which area is bigger."),
         ("strat3", "So let's draw the helpful line. In an isosceles triangle, the height from the top lands right in the middle of the base."),
         ("strat4", "That splits each triangle into two right triangles, each with a long side of twenty five."),
         ("strat5", "So the big idea: draw the height, and let the Pythagorean triples do the work."),
         ("s1", "Okay, step one. In the first triangle, the height cuts the base of thirty into two fifteens."),
         ("s2", "Fifteen and twenty five are five times three and five. It's a scaled three, four, five triangle, so the height is twenty."),
         ("s3", "So area A is half of thirty times twenty, which is three hundred."),
         ("s4", "Next, step two. In the second triangle, the height cuts the base of forty into two twenties."),
         ("s5", "Twenty and twenty five are five times four and five, so this height is fifteen. Area B is half of forty times fifteen."),
         ("s6", "That's three hundred too! The areas are equal. Answer C."),
         ("chk1", "Now, let's see why, by looking at the pieces."),
         ("chk2", "Each triangle is made of two copies of the same right triangle, with sides fifteen, twenty, and twenty five."),
         ("chk3", "In the first triangle, the pieces stand tall. In the second, they lie down. It's the same two pieces, rearranged."),
         ("chk4", "Same pieces, same area. It checks out!"),
         ("m1", "A common mistake: assuming the wider triangle has more area. It's wider, but it's also shorter."),
         ("m2", "Another trap: using a slanted side, twenty five, as the height. The height must go straight up from the base."),
         ("try", "Now, your turn. Two isosceles triangles both have equal sides of thirteen. One base is ten, and the other base is twenty four."),
         ("try2", "Now, which triangle has more area?"),
         ("pause", "Pause the video now and try it yourself!"),
         ("ans1", "Okay, the half bases are five and twelve. Five, twelve, thirteen gives heights of twelve and five."),
         ("ans2", "Half of ten times twelve is sixty, and half of twenty four times five is sixty. They're equal again!"),
         ("recap", "Let's recap. In an isosceles triangle, draw the height to the middle of the base. Then look for a Pythagorean triple."),
         ("cta", CTA_LINE)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[
              dict(at="hook", word="area", kind="note", text="Same equal sides, wider base: more area?"),
              dict(at="q1", word="thirty", kind="bullet", text="Triangle A: 25, 25, 30"),
              dict(at="q2", word="forty", kind="bullet", text="Triangle B: 25, 25, 40"),
              dict(at="q3", word="choices", kind="note", text="(A) A = 9/16 B  (B) A = 3/4 B  (C) A = B  (D) A = 4/3 B  (E) A = 16/9 B")]),
          dict(from_="strat1", section="STRATEGY", head="Draw the height, let the triples work", wide=True, items=[
              dict(at="strat2", word="heights", kind="warn", text="✗ Three sides known, heights unknown"),
              dict(at="strat3", word="middle", kind="good", text="Isosceles: the height lands in the middle of the base"),
              dict(at="strat4", word="right", kind="good", text="Two right triangles with long side 25")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Heights from triples", items=[
              dict(at="s2", word="twenty", n=1, text="A: halves 15, height 20 (15-20-25)"),
              dict(at="s3", word="hundred", text="A = ½ × 30 × 20 = 300"),
              dict(at="s5", word="fifteen", n=1, text="B: halves 20, height 15; B = ½ × 40 × 15"),
              dict(at="s6", word="Answer", kind="answer", text="(C) A = B = 300")]),
          dict(from_="chk1", section="CHECK ANOTHER WAY", head="Same two pieces", items=[
              dict(at="chk2", word="same", text="Both are two 15-20-25 right triangles"),
              dict(at="chk3", word="rearranged", text="Standing up or lying down"),
              dict(at="chk4", word="checks", kind="good", text="Same pieces, same area  ✓")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[
              dict(at="m1", word="wider", kind="warn", text="✗ Wider base ≠ more area: it's also shorter"),
              dict(at="m2", word="slanted", kind="warn", text="✗ 25 is a slanted side, not a height")]),
          dict(from_="try", section="YOUR TURN", pause=True, items=[
              dict(at="try", word="twenty", kind="bullet", text="13, 13, 10 and 13, 13, 24"),
              dict(at="try2", word="more", kind="bullet", text="Which has more area?"),
              dict(at="ans1", word="heights", text="5-12-13: heights 12 and 5"),
              dict(at="ans2", word="equal", kind="answer", text="60 and 60: equal")]),
          dict(from_="recap", section="RECAP", items=[
              dict(at="recap", word="middle", kind="good", text="Isosceles: height to the middle of the base"),
              dict(at="recap", word="triple", kind="note", text="Then look for a Pythagorean triple")])],
  sfx=[("strat3", "helpful", "pop"), ("s6", "Answer", "ding")],
  js=r"""
/* isosceles triangle: base b, height h (units), unit u, base centre m */
function iso(m, b, h, u) { return { L: [m[0] - b * u / 2, m[1]], R: [m[0] + b * u / 2, m[1]], T: [m[0], m[1] - h * u], F: m }; }
function drawIso(g, k, fill, sides) { tri([g.L, g.R, g.T], k, fill, C.ink, 5); if (sides) A(prog(k, .7, .3), () => { sideLab(sides[0], g.L, g.T, 30, C.accent, 30); sideLab(sides[0], g.T, g.R, 30, C.accent, 30); lab(sides[1], [g.F[0], g.F[1] + 34], C.accent, 32); }); }
function hgt(g, k, lbl) { seg(g.T, g.F, k, 4, BLUE, [12, 9]); A(prog(k, .8, .2), () => { rA(g.F, 0, 18, BLUE); if (lbl) lab(lbl, [g.F[0] + 30, (g.T[1] + g.F[1]) / 2], BLUE, 30); }); }
function challenge(t) {
  const a = iso([260, 690], 30, 20, 10), b = iso([690, 690], 40, 15, 10);
  drawIso(a, prog(t, T('hook') + .3, .8), 'rgba(107,63,196,.15)', ['25', '30']);
  drawIso(b, prog(t, T('hook') + .8, .8), 'rgba(242,183,5,.3)', ['25', '40']);
  A(prog(t, wt('q1', /area/i) - .2, .4), () => lab('A', [a.F[0], a.F[1] - 70], C.accent, 44));
  A(prog(t, wt('q2', /area/i) - .2, .4), () => lab('B', [b.F[0], b.F[1] - 50], C.ink, 44));
  A(prog(t, wt('q3', /related/i) - .2, .4), () => lab('A ? B', [480, 820], C.bad, 44));
}
function strategy(t) {
  const a = iso([240, 560], 30, 20, 8.5), b = iso([640, 560], 40, 15, 8.5);
  drawIso(a, 1, 'rgba(107,63,196,.15)', ['25', '30']); drawIso(b, 1, 'rgba(242,183,5,.3)', ['25', '40']);
  A(win(t, wt('strat2', /heights/i) - .2, T('strat3'), .3, .3), () => { lab('h = ?', [a.F[0], 470], C.bad, 30); lab('h = ?', [b.F[0], 500], C.bad, 30); text('three sides, but no heights', 1350, 330, 40, C.bad, 900); });
  const t3 = wt('strat3', /middle/i);
  hgt(a, prog(t, t3 - .3, .6)); hgt(b, prog(t, t3, .6));
  A(win(t, t3 - .2, T('strat5') + 2, .3, .3), () => S(1350, 290, pop(t, t3 - .2), () => pill('height lands in the middle', 0, 0, 44, C.gold, C.ink)));
  pillAt('right triangles → triples', 1350, 410, t, wt('strat5', /triples/i), 44, C.good, '#fff');
}
function solution(t) {
  const a = iso([260, 660], 30, 20, 10), b = iso([690, 660], 40, 15, 10);
  drawIso(a, 1, 'rgba(107,63,196,.15)', ['25', '']); drawIso(b, 1, 'rgba(242,183,5,.3)', ['25', '']);
  hgt(a, prog(t, wt('s1', /height/i) - .2, .6), prog(t, wt('s2', /twenty/i, 1) - .2, .1) ? '20' : '');
  A(prog(t, wt('s1', /fifteens/i) - .2, .4), () => { lab('15', [(a.L[0] + a.F[0]) / 2, a.F[1] + 32], C.accent, 28); lab('15', [(a.R[0] + a.F[0]) / 2, a.F[1] + 32], C.accent, 28); });
  A(prog(t, wt('s3', /hundred/i) - .2, .4), () => S(a.F[0], 800, pop(t, wt('s3', /hundred/i) - .2), () => pill('A = 300', 0, 0, 34, C.accent, '#fff')));
  hgt(b, prog(t, wt('s4', /height/i) - .2, .6), prog(t, wt('s5', /fifteen/i, 1) - .2, .1) ? '15' : '');
  A(prog(t, wt('s4', /twenties/i) - .2, .4), () => { lab('20', [(b.L[0] + b.F[0]) / 2, b.F[1] + 32], C.accent, 28); lab('20', [(b.R[0] + b.F[0]) / 2, b.F[1] + 32], C.accent, 28); });
  A(prog(t, wt('s6', /hundred/i) - .2, .4), () => S(b.F[0], 800, pop(t, wt('s6', /hundred/i) - .2), () => pill('B = 300', 0, 0, 34, C.gold, C.ink)));
  pillAt('A = B', 480, 890, t, wt('s6', /equal/i), 38, C.good, '#fff');
}
function sCheck(t) {
  const a = iso([260, 660], 30, 20, 10), b = iso([690, 660], 40, 15, 10), k = prog(t, wt('chk2', /copies/i) - .2, .6);
  [a, b].forEach((g, i) => { tri([g.L, g.F, g.T], k, 'rgba(242,183,5,.55)', C.ink, 4); tri([g.F, g.R, g.T], k, 'rgba(47,111,214,.3)', C.ink, 4); });
  A(prog(t, wt('chk2', /fifteen/i) - .2, .4), () => { lab('15', [(a.L[0] + a.F[0]) / 2, 694], C.accent, 26); lab('20', [a.F[0] + 26, 560], BLUE, 26); lab('20', [(b.L[0] + b.F[0]) / 2, 694], C.accent, 26); lab('15', [b.F[0] + 26, 590], BLUE, 26); });
  A(prog(t, wt('chk3', /tall/i) - .2, .4), () => lab('standing', [a.F[0], 400], C.muted, 30));
  A(prog(t, wt('chk3', /down/i) - .2, .4), () => lab('lying down', [b.F[0], 450], C.muted, 30));
  pillAt('same pieces, same area  ✓', 480, 860, t, wt('chk4', /checks/i), 36, C.good, '#fff');
}
function yourTurn(t) {
  const a = iso([230, 690], 10, 12, 22), b = iso([660, 690], 24, 5, 22);
  drawIso(a, prog(t, wt('try', /ten/i) - .2, .7), 'rgba(107,63,196,.15)', ['13', '10']);
  drawIso(b, prog(t, wt('try', /twenty/i) - .2, .7), 'rgba(242,183,5,.3)', ['13', '24']);
  const t60 = wt('ans2', /sixty/i);
  A(win(t, wt('try2', /more/i), t60, .3, .2), () => lab('?', [445, 560], C.bad, 56));
  hgt(a, prog(t, wt('ans1', /heights/i) - .2, .6), '12'); hgt(b, prog(t, wt('ans1', /heights/i), .6), '5');
  A(prog(t, t60 - .2, .4), () => S(a.F[0], 800, 1, () => pill('60', 0, 0, 32, C.accent, '#fff')));
  A(prog(t, wt('ans2', /sixty/i, 1) - .2, .4), () => S(b.F[0], 800, 1, () => pill('60', 0, 0, 32, C.gold, C.ink)));
}
const DRAW = { hook: challenge, strat1: strategy, s1: solution, chk1: sCheck, try: yourTurn };
""")

# ---------------------------------------------------------------- gps-05  2018 AMC 8 #15 (answer D, 1)
check_((4 * Fr(1, 2) - 1, 9 * 1 - 3), (1, 6))
video(id="gps-05", slug="circles-inside-a-circle", kind="problem", year=2018, pnum=15, answer="D", uses=["geo-04"],
  title="Two Circles Inside a Circle: What's Left?", idea="Double the radius, four times the area",
  big="the big radius is twice a small radius, so the big circle has four times a small circle's area: 4 × ½ = 2, and the shaded region is 2 − 1 = 1. No π needed.",
  tags=["circles", "area", "scale factor", "similar figures", "shaded region"],
  lines=[("hook", "Two small circles fit inside a big circle, side by side. Together they have an area of one. What's left over?"),
         ("q1", "This one is from the twenty eighteen A M C eight. A diameter of each small circle is a radius of the large circle."),
         ("q2", "The two small circles have a combined area of one square unit."),
         ("q3", "What is the area of the shaded region, inside the big circle but outside the small ones?"),
         ("q4", "The choices are one quarter, one third, one half, one, and pi over two."),
         ("strat1", "Now, before we calculate anything, let's think. What makes this problem hard?"),
         ("strat2", "We don't know any radius. Finding one would mean working backwards from an area with pi in it."),
         ("strat3", "So let's change the question. Compare the circles. The big radius is exactly twice a small radius."),
         ("strat4", "When lengths double, areas grow by two times two, which is four. So the big circle holds four small circles' worth of area."),
         ("strat5", "So the big idea: compare areas with the scale factor squared. No pi needed."),
         ("s1", "Okay, step one. A small circle's diameter is the big circle's radius. So the big radius is twice the small radius."),
         ("s2", "Each small circle has an area of one half, since the two together make one."),
         ("s3", "Next, step two. Double the radius, and the area becomes four times bigger. So the big circle's area is four halves, which is two."),
         ("s4", "Then, step three. The shaded region is the big circle minus the two small circles."),
         ("s5", "Two minus one is one. Answer D."),
         ("chk1", "Now, let's check with the area formula. Say a small circle has radius r. Its area is pi r squared."),
         ("chk2", "Two small circles make two pi r squared, and that equals one."),
         ("chk3", "The big circle has radius two r, so its area is pi times four r squared. That's four pi r squared."),
         ("chk4", "Four pi r squared is twice two pi r squared, so it's two. Two minus one is one. It checks out!"),
         ("m1", "A common mistake: thinking double the radius gives double the area. Then the big circle would be one, with nothing left over!"),
         ("m2", "Another trap: answering one half. That's just one small circle, not the shaded region."),
         ("try", "Now, your turn. Three equal small circles sit in a row across the big circle's diameter, filling it exactly."),
         ("try2", "Together, the small circles have an area of three. What is the shaded area?"),
         ("pause", "Pause the video now and try it yourself!"),
         ("ans1", "Okay, the big radius is three small radii, so the big area is nine times a small circle's area. That's nine."),
         ("ans2", "Nine minus three leaves six. The shaded area is six."),
         ("recap", "Let's recap. When lengths are multiplied by a scale factor, areas are multiplied by that factor squared."),
         ("cta", CTA_LINE)],
  scenes=[dict(from_="hook", section="THE CHALLENGE", items=[
              dict(at="hook", word="left", kind="note", text="What's left over?"),
              dict(at="q1", word="radius", kind="bullet", text="Small diameter = big radius"),
              dict(at="q2", word="combined", kind="bullet", text="Small circles together: area 1"),
              dict(at="q4", word="choices", kind="note", text="Shaded?  (A) 1/4  (B) 1/3  (C) 1/2  (D) 1  (E) π/2")]),
          dict(from_="strat1", section="STRATEGY", head="Double the radius, four times the area", wide=True, items=[
              dict(at="strat2", word="radius", kind="warn", text="✗ No radius given: working backwards through π"),
              dict(at="strat3", word="twice", kind="good", text="Big radius = 2 × small radius"),
              dict(at="strat4", word="four", kind="good", text="Lengths × 2 → areas × 4")]),
          dict(from_="s1", section="WORKED SOLUTION", head="Compare, don't compute π", items=[
              dict(at="s2", word="half", text="Each small circle: ½"),
              dict(at="s3", word="two", n=1, text="Big circle: 4 × ½ = 2"),
              dict(at="s5", word="Answer", kind="answer", text="(D) 2 − 1 = 1")]),
          dict(from_="chk1", section="CHECK ANOTHER WAY", head="Use πr²", items=[
              dict(at="chk2", word="one", text="2πr² = 1"),
              dict(at="chk3", word="four", n=1, text="Big: π(2r)² = 4πr² = 2"),
              dict(at="chk4", word="checks", kind="good", text="2 − 1 = 1  ✓")]),
          dict(from_="m1", section="COMMON MISTAKE", items=[
              dict(at="m1", word="double", kind="warn", text="✗ Radius × 2 → area × 2?  No: × 4"),
              dict(at="m2", word="half", kind="warn", text="✗ ½ is one small circle, not the shaded part")]),
          dict(from_="try", section="YOUR TURN", pause=True, items=[
              dict(at="try", word="row", kind="bullet", text="Three equal circles across the diameter"),
              dict(at="try2", word="three", kind="bullet", text="Small circles total 3. Shaded area?"),
              dict(at="ans1", word="nine", n=1, text="Radius × 3 → area × 9: big = 9"),
              dict(at="ans2", word="six", n=1, kind="answer", text="9 − 3 = 6")]),
          dict(from_="recap", section="RECAP", items=[
              dict(at="recap", word="squared", kind="good", text="Lengths × k → areas × k²"),
              dict(at="recap", word="factor", kind="note", text="Compare shapes instead of computing π")])],
  sfx=[("strat4", "four", "pop"), ("s5", "Answer", "ding")],
  js=r"""
function circles(O, R, n, k, shade = 1) {
  const r = R / n, cs = Array.from({ length: n }, (_, i) => [O[0] - R + r + 2 * r * i, O[1]]);
  A(k, () => { A(shade, () => circle(O[0], O[1], R, 'rgba(107,63,196,.35)', null)); cs.forEach(c => circle(c[0], c[1], r, '#ffffff', C.ink, 4)); circle(O[0], O[1], R, null, C.ink, 5); });
  return { r, cs };
}
function challenge(t) {
  const O = [480, 500], R = 280, g = circles(O, R, 2, prog(t, T('hook'), .8), prog(t, wt('q3', /shaded/i) - .2, .5));
  A(prog(t, wt('q1', /radius/i) - .2, .5), () => { line([O, [O[0] + R, O[1]]], 5, C.gold); dot(...O, 8); lab('big radius', [O[0] + R / 2, O[1] + 34], C.gold, 26); lab('small diameter', [O[0] + R / 2, O[1] - 30], C.accent, 26); });
  A(prog(t, wt('q2', /one/i) - .2, .4), () => { lab('½', g.cs[0], C.accent, 40); lab('½', [g.cs[1][0], g.cs[1][1] + 70], C.accent, 40); });
  A(prog(t, wt('q3', /area/i) - .2, .4), () => lab('?', [O[0], O[1] - 200], C.bad, 52));
}
function strategy(t) {
  const O = [420, 390], R = 200, g = circles(O, R, 2, 1, 1);
  A(win(t, wt('strat2', /radius/i) - .2, T('strat3'), .3, .3), () => { lab('r = ?', [O[0], O[1] + 230], C.bad, 36); text('no radius given', 1300, 330, 40, C.bad, 900); });
  const t3 = wt('strat3', /twice/i), t4 = wt('strat4', /four/i);
  A(prog(t, t3 - .2, .4), () => { line([O, [O[0] + R, O[1]]], 5, C.gold); line([[O[0] + R, O[1] + 40], [O[0] + R, O[1] + 40]], 1, C.gold); });
  A(win(t, t3 - .2, T('strat5') + 2, .3, .3), () => S(1300, 290, pop(t, t3 - .2), () => pill('big radius = 2 × small radius', 0, 0, 42, C.gold, C.ink)));
  A(prog(t, t4 - .2, .5), () => { const s = 46, x0 = 1000, y0 = 380; for (let i = 0; i < 4; i++) circle(x0 + i * 2.2 * s, y0 + 40, s, 'rgba(255,255,255,1)', C.accent, 4); text('=', x0 + 4 * 2.2 * s - 10, y0 + 40, 50, C.ink, 900); circle(x0 + 4 * 2.2 * s + 80, y0 + 40, 2 * s, null, C.ink, 4); });
  pillAt('× 2 length → × 4 area', 1300, 560, t, wt('strat5', /squared/i), 34, C.good, '#fff');
}
function solution(t) {
  const O = [480, 470], R = 270, g = circles(O, R, 2, 1, prog(t, wt('s4', /shaded/i) - .2, .5));
  A(prog(t, wt('s1', /twice/i) - .2, .4), () => { line([O, [O[0] + R, O[1]]], 5, C.gold); dot(...O, 7); lab('2r', [O[0] + R / 2, O[1] + 34], C.gold, 32); lab('r', [g.cs[0][0], g.cs[0][1] + 34], C.accent, 32); line([g.cs[0], [g.cs[0][0] - g.r, O[1]]], 4, C.accent); });
  A(prog(t, wt('s2', /half/i) - .2, .4), () => { lab('½', [g.cs[0][0], O[1] - 60], C.accent, 44); lab('½', [g.cs[1][0], O[1] - 60], C.accent, 44); });
  A(prog(t, wt('s3', /two/i, 1) - .2, .4), () => S(O[0], 810, pop(t, wt('s3', /two/i, 1) - .2), () => pill('big circle = 4 × ½ = 2', 0, 0, 34, C.gold, C.ink)));
  A(prog(t, wt('s5', /one/i, 1) - .2, .4), () => { lab('1', [O[0], O[1] - 200], '#fff', 54); S(O[0], 880, pop(t, wt('s5', /one/i, 1) - .2), () => pill('shaded = 2 − 1 = 1', 0, 0, 34, C.good, '#fff')); });
}
function sCheck(t) {
  const O = [480, 440], R = 240, g = circles(O, R, 2, 1, 1);
  textAt('small: πr²    two: 2πr² = 1', 480, 760, t, wt('chk2', /two/i), 34, C.accent, 900);
  textAt('big: π(2r)² = 4πr² = 2', 480, 820, t, wt('chk3', /four/i, 1), 34, C.gold, 900);
  pillAt('2 − 1 = 1  ✓', 480, 890, t, wt('chk4', /checks/i), 36, C.good, '#fff');
}
function yourTurn(t) {
  const O = [480, 470], R = 300, g = circles(O, R, 3, prog(t, wt('try', /row/i) - .3, .8), prog(t, wt('try2', /shaded/i) - .2, .5));
  A(prog(t, wt('try2', /three/i) - .2, .4), () => g.cs.forEach(c => lab('1', c, C.accent, 40)));
  A(win(t, wt('try2', /shaded/i), wt('ans2', /six/i, 1), .3, .2), () => lab('?', [O[0], O[1] - 200], C.bad, 52));
  A(prog(t, wt('ans1', /nine/i, 1) - .2, .4), () => S(O[0], 840, 1, () => pill('big = 9 × 1 = 9', 0, 0, 34, C.gold, C.ink)));
  A(prog(t, wt('ans2', /six/i, 1) - .2, .4), () => { lab('6', [O[0], O[1] - 200], '#fff', 54); S(O[0], 900, 1, () => pill('9 − 3 = 6', 0, 0, 34, C.good, '#fff')); });
}
const DRAW = { hook: challenge, strat1: strategy, s1: solution, chk1: sCheck, try: yourTurn };
""")

# ================================================================ writer
BANNED = re.compile(r"[0-9<>%=+/]")
CONCEPT_CH = {"hook": None, "why1": "Why it works", "a1": "Example 1", "b1": "Example 2",
              "m1": "Common mistakes", "try": "Your turn (pause and try)", "recap": "Recap"}
PROBLEM_CH = {"hook": "The challenge", "strat1": None, "s1": "Worked solution", "chk1": "Check it another way",
              "m1": "Common mistakes", "try": "Your turn (pause and try)", "recap": "Recap"}
MAA = "AMC problems are copyright the Mathematical Association of America (MAA). This channel is not affiliated with or endorsed by the MAA."

def concept_title(cid):
    v = next(x for x in VIDS if x["id"] == cid); return f"“{v['title']}”"

def full_title(V):
    if V["kind"] == "concept": return f"{V['title']} | Geometry Concepts #{V['num']}"
    if V.get("year"): return f"{V['title']} | {V['year']} AMC 8 Problem {V['pnum']}, Geometry Step by Step"
    return f"{V['title']} | Geometry Problem Solving, Step by Step"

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
            if "word" in it:
                hits = [w for w in text[it["at"]].split() if re.search(it["word"], re.sub(r"[^\w.%-]", "", w), re.I)]
                assert len(hits) > it.get("n", 0), (V["id"], it["at"], it["word"])
    for m in re.finditer(r"wt\('(\w+)', /([^/]+)/i?(?:, (\d+))?", V["js"]):
        lid, rx, n = m.group(1), m.group(2), int(m.group(3) or 0)
        assert lid in text, (V["id"], lid)
        hits = [w for w in text[lid].split() if re.search(rx, re.sub(r"[^\w.%-]", "", w), re.I)]
        assert len(hits) > n, f"{V['id']}: wt('{lid}', /{rx}/, {n}) has {len(hits)} matches in: {text[lid]}"
    for a, w, _ in V["sfx"]:
        assert re.search(w, text[a], re.I), (V["id"], a, w)
    title = full_title(V)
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
    if V["kind"] == "concept": tag, badge = f"GEOMETRY  ·  CONCEPT {V['num']}", f"BIG IDEA: {V['idea']}"
    else: tag, badge = (f"GEOMETRY  ·  {V['year']} AMC 8 PROBLEM {V['pnum']}" if V.get("year") else "GEOMETRY  ·  ORIGINAL PROBLEM"), f"STRATEGY: {V['idea']}"
    les = {"title": V["title"], "tag": tag, "cover": True, "badge": badge, "cta": CTA, "scenes": scenes}
    (d / "lesson.js").write_text("window.LESSON = " + json.dumps(les, indent=1, ensure_ascii=False) + ";\n")
    if V["kind"] == "concept":
        chapters = "".join(f"0:{i:02d} {CONCEPT_CH[s['from_']] or 'The big idea: ' + V['idea']}\n" for i, s in enumerate(V["scenes"]))
        desc = (f"Geometry for middle school (grades 6 to 8): {V['topic']}.\n"
                f"The big idea: {V['big']}\n\nCHAPTERS\n{chapters}\n"
                "The idea, a short visual proof of why it works, two worked examples, common mistakes, and a problem to try yourself.\n\n"
                f"➕ More free practice: Algebra Arcade (runs in your browser, no sign-up):\n{ARCADE}\n\n"
                "Original lesson made for this channel: the explanations, diagrams and examples are our own.\n\n"
                f"{HELEN}\n\n#Geometry #MiddleSchoolMath #MathForKids")
        tags = ["geometry", "middle school geometry"] + V["tags"] + ["math for kids", "middle school math", "competition math", "step by step"]
    else:
        chapters = "".join(f"0:{i:02d} {PROBLEM_CH[s['from_']] or 'Strategy first: ' + V['idea'][0].lower() + V['idea'][1:]}\n" for i, s in enumerate(V["scenes"]))
        uses = " and ".join(concept_title(c) for c in V["uses"])
        src = (f"{V['year']} AMC 8 Problem {V['pnum']}, solved step by step" if V.get("year") else "an original problem, solved step by step")
        credit = (f"Problem from the {V['year']} AMC 8. {MAA} The solution, diagrams and the Your Turn problem are our own.\n\n" if V.get("year")
                  else "Original problem made for this channel: the problem, solution and diagrams are our own.\n\n")
        desc = (f"Geometry problem solving (grades 6 to 8): {src}.\n"
                f"The big idea: {V['big']}\n\nCHAPTERS\n{chapters}\n"
                f"Builds on the concept video{'s' if len(V['uses']) > 1 else ''} {uses} in this geometry series.\n\n"
                f"➕ More free practice: Algebra Arcade (runs in your browser, no sign-up):\n{ARCADE}\n\n"
                f"{credit}{HELEN}\n\n#Geometry #AMC8 #CompetitionMath")
        tags = (["geometry", f"AMC 8 {V['year']}", f"AMC 8 problem {V['pnum']}"] if V.get("year") else ["geometry", "geometry problem"]) + V["tags"] + ["competition math", "middle school math", "step by step"]
    yj = {"title": title, "description": desc, "tags": tags[:14], "categoryId": "27", "containsSyntheticMedia": True}
    blob = json.dumps(yj, ensure_ascii=False); assert "<" not in blob and ">" not in blob, V["id"]
    (d / "youtube.json").write_text(json.dumps(yj, indent=2, ensure_ascii=False) + "\n")
    sfx = ", ".join(f"[wt('{a}', /{w}/i), '{k}']" for a, w, k in V["sfx"])
    foot = ("\nwindow.renderAt = t => {\n  base(t);\n  SC.forEach((s, i) => { const f = DRAW[s.from]; if (!f) return; const a = alphaOf(i, t); if (a > 0) A(a, () => f(i === 0 && t < .3 ? E(s.from) - .05 : t)); });\n};\n"
            f"const extra = [{sfx}];\n"
            "window.SFX = window.SFX.concat(extra.filter(([x]) => x > 0 && x < TL.duration).map(([x, kind]) => ({ t: +x.toFixed(3), kind }))).sort((a, b) => a.t - b.t);\n"
            "if (!new URLSearchParams(location.search).has('render')) window.renderAt(new URLSearchParams(location.search).has('t') ? +new URLSearchParams(location.search).get('t') : 8);\n"
            "})();\n</script>\n</body>\n</html>\n")
    (d / "animation.html").write_text(HEAD.replace("@@TITLE@@", V["title"]) + GEO_JS.strip("\n") + "\n" + V["js"].strip("\n") + "\n" + foot)
    return d

if __name__ == "__main__":
    force = "--force" in sys.argv; want = [a for a in sys.argv[1:] if a != "--force"]
    for V in VIDS:
        if want and V["id"] not in want: continue
        d = ROOT / f"{V['id']}-{V['slug']}"
        if not force and (d / "out" / f"{d.name}.mp4").exists():
            lint(V); print(d.name, "rendered: skipped (use --force)"); continue
        d = write(V); print(d.name, len(V["lines"]), "lines", sum(len(s.split()) for _, s in V["lines"]), "words")
