/* Why is the sky blue? With Pepper the panda, Maple the red panda and Zip, a little bit of blue light. Look and characters: tools/crayon-kit.js */
const RBW = ['#e8423f', '#f28c28', '#f5d23a', '#5bb553', '#3a7fd9', '#8a4fc8'], CNAMES = ['red', 'orange', 'yellow', 'green', 'blue', 'violet'], ZB = '#3a8ef0';
const tg = (s, x, y, t, a, b, o) => { if (t > a - .1 && t < b) tag(s, x, y, t, a, o); };
const hx = (a, b, k) => '#' + [1, 3, 5].map(i => Math.round(lerp(parseInt(a.substr(i, 2), 16), parseInt(b.substr(i, 2), 16), clamp(k))).toString(16).padStart(2, '0')).join('');

/* a light wave from x0 to x1 (grown to fraction k), drawn with a dark outline */
function wav(x0, x1, y, amp, len, t, col, w = 14, sp = 1, k = 1) {
  if (k <= 0) return; const p = [], xe = lerp(x0, x1, clamp(k));
  for (let x = x0; x <= xe + .1; x += len / 12) p.push([x, y + Math.sin((x - x0) / len * TAU - t * 6 * sp) * amp]);
  if (p.length > 1) { line(p, w + 10, KK); line(p, w, col); }
}
/* the same wave along any direction */
const ray = (a, b, amp, len, t, col, w, sp, k) => at(a[0], a[1], 1, () => wav(0, Math.hypot(b[0] - a[0], b[1] - a[1]), 0, amp, len, t, col, w, sp, k), Math.atan2(b[1] - a[1], b[0] - a[0]));
/* Zip: a bit of blue light, a round blue head with a wiggly wave for a tail. dir = travel direction */
function zipC(x, y, s, t, o = {}) {
  const d = o.dir || [1, 0], flip = d[0] < 0;
  at(x, y, s, () => { if (flip) ctx.scale(-1, 1); ctx.rotate(clamp(Math.atan2(d[1], flip ? -d[0] : d[0]), -1.1, 1.1));
    if (o.tail !== 0) { const tl = []; for (let j = 0; j < 24; j++) tl.push([-38 - j * 11, Math.sin(j * .8 - t * 10) * 17 * Math.min(1, j / 4)]); line(tl, 28, KK); line(tl, 15, ZB); }
    sq(0, 0, 54, 52, 2.3, ZB, KK, 8); for (const q of [-1, 1]) A(.6, () => ell(q * 31, 20, 10, 6, PINK));
    at(0, -6, .55, () => { eyes(t, 32, -4, o.mood, o.i ?? 5); at(0, 36, 1, () => snout2(o.mood)); }); });
}
/* an air molecule: two stuck-together balls with a tiny face. kind 0 = nitrogen, 1 = oxygen */
function mol(x, y, s, t, kind = 0, i = 0) {
  const c = kind ? '#f19a96' : '#9db0e6'; at(x, y + Math.sin(t * 2 + i) * 6, s, () => { ctx.rotate(Math.sin(t * .8 + i) * .35 + (i % 3 - 1) * .4);
    circ(-21, 0, 27, c, KK, 6); circ(21, 0, 27, c, KK, 6); raw(() => { circ(-9, -4, 4.5, KK); circ(9, -4, 4.5, KK); ctx.beginPath(); ctx.arc(0, 4, 7, .3, PI - .3); fs(null, KK, 3.5); }); });
}
/* a glass space helmet over a seated Pepper or Maple */
function helmet(x, y, s) { at(x, y, s, () => raw(() => { circ(0, -262, 214, '#e2f4ff40'); circ(0, -262, 214, null, '#eef2f8', 18); circ(0, -262, 214, null, KK, 5); A(.7, () => { ctx.beginPath(); ctx.arc(0, -262, 178, PI * 1.15, PI * 1.42); fs(null, WHITE, 12); }); })); }
/* a zigzag path from the sun through air molecules */
function zig(i, from, pts, end) { const r = rng(i * 53 + 5), p = [from]; for (let j = 0; j < 3; j++) p.push(pts[(r() * pts.length) | 0]); p.push(end); return p; }
function travel(path, k, s, t, i) { const p = pathAt(path, k), q = pathAt(path, Math.min(1, k + .01)); zipC(p[0], p[1], s, t, { i, mood: 'grin', dir: [q[0] - p[0] + 1e-3, q[1] - p[1]] }); }

/* ---------- scenery ---------- */
const beach = () => art('beach', W, H, g => {
  pen(g, rect(0, 0, W, 540), BLUES, { ang: .1, len: 180, lw: 9 });
  pen(g, [[0, 520], [W, 520], [W, 780], [0, 800]], ['#3f9fd0', '#2f7fc0', '#6cc0de', '#3a6fb8'], { ang: .02, len: 120, lw: 7, d: 2 });
  { const r = rng(4); g.strokeStyle = '#ffffff'; for (let i = 0; i < 40; i++) { const x = r() * W, y = 560 + r() * 210; g.globalAlpha = .6; g.lineWidth = 4; g.beginPath(); g.moveTo(x, y); g.quadraticCurveTo(x + 20, y - 10, x + 44, y); g.stroke(); } g.globalAlpha = 1; }
  pen(g, [[0, 790], [600, 760], [1300, 800], [W, 770], [W, H], [0, H]], ['#f2d394', '#e8c47a', '#f7e2b0', '#ddb46a'], { ang: -.3, len: 60, lw: 6, d: 1.8 });
});
const desert = () => art('desert', 960, H, g => {
  pen(g, rect(0, 0, 960, 640), BLUES, { ang: .1, len: 180, lw: 9 });
  pen(g, [[0, 650], [250, 560], [520, 630], [760, 545], [960, 600], [960, H], [0, H]], ['#f0b565', '#e59d4a', '#f6cf8a', '#d9893c'], { ang: -.25, len: 70, lw: 7 });
  pen(g, [[0, 830], [400, 770], [960, 840], [960, H], [0, H]], ['#e8a456', '#d98c3e', '#f2c07a'], { ang: -.2, len: 60, lw: 6 });
  for (const [x, y, h] of [[170, 640, 260], [820, 700, 170]]) { pen(g, rect(x - 26, y, 52, h), GREENS, { ang: 1.5, len: 40, lw: 5, edge: '#2c6a35', ew: 5 }); pen(g, rect(x - 80, y + 50, 40, 26), GREENS, { edge: '#2c6a35', ew: 4 }); pen(g, rect(x - 80, y - 10, 26, 80), GREENS, { ang: 1.5, edge: '#2c6a35', ew: 4 }); pen(g, rect(x + 26, y + 80, 44, 24), GREENS, { edge: '#2c6a35', ew: 4 }); pen(g, rect(x + 50, y + 30, 26, 70), GREENS, { ang: 1.5, edge: '#2c6a35', ew: 4 }); }
});
const space = () => art('space15', W, H, g => { pen(g, rect(0, 0, W, H), ['#1d2350', '#162045', '#2a2f63', '#20264f'], { ang: .1, len: 180, lw: 10, base: 1 }); const r = rng(8); for (let i = 0; i < 150; i++) { g.globalAlpha = .4 + r() * .6; g.fillStyle = '#fff8dc'; g.beginPath(); g.arc(r() * W, r() * H, 1.5 + r() * 2.5, 0, TAU); g.fill(); } g.globalAlpha = 1; });
const HZ = [[0, 700], [300, 680], [640, 722], [980, 690], [1350, 724], [1700, 686], [1920, 706]];
const moonland = () => art('moon15', W, H, g => {
  pen(g, [[0, 0], [W, 0], ...[...HZ].reverse()], ['#fff3dc', '#fde9c4', '#fcefd9'], { ang: -.75, len: 150, lw: 10, base: .45 });
  pen(g, [...HZ, [W, H], [0, H]], ['#a9a6b3', '#8f8c9c', '#c3c0ca', '#9b97a6'], { ang: -.2, len: 70, lw: 7, d: 1.8 });
  for (const [x, y, rx] of [[220, 900, 120], [1500, 820, 90], [1720, 980, 140], [420, 760, 60], [1250, 1010, 70]]) { pen(g, blob(x, y, rx, rx * .32, x, 14, .1), ['#6f6b7c', '#7d798b', '#888496'], { smooth: 1, len: 30, lw: 5 }); g.strokeStyle = '#d6d3dc'; g.lineWidth = 6; g.beginPath(); g.ellipse(x, y + 4, rx, rx * .32, 0, .1, PI - .1); g.stroke(); }
});
const sunsetCard = (x, y, k) => at(x, y, k, () => { box(-190, -130, 380, 260, 26, WHITE, KK, 9); ctx.save(); ctx.beginPath(); ctx.roundRect(-176, -116, 352, 232, 18); ctx.clip(); box(-180, -120, 360, 240, 0, '#f59a4a'); box(-180, -120, 360, 90, 0, '#e8606a'); circ(0, 60, 70, '#ffd23f'); poly([[-180, 60], [-60, 30], [60, 55], [180, 25], [180, 130], [-180, 130]], '#6a4a86'); ctx.restore(); box(-190, -130, 380, 260, 26, null, KK, 9); }, -.05);

/* ---------- 1: lying in the grass ---------- */
scene('hook', t => {
  boil(t); put(meadow());
  const pp = K('hook', /pepper/, 0, .1), mp = K('hook', /maple/, 0, .3), bl = K('hook', /blue/, 0, .9), wh = K('h2', /white/, 0, .15), why = K('h2', /^why/, 0, .35), or = K('h2', /orange/, 0, .7), gs = K('h2', /guess/, 0, .97);
  sunny(1650, 190, 100, t, t > wh - .2 ? 'grin' : 'happy');
  if (t > wh - .2) { const a = [1560, 290], b = mix(a, [1380, 860], pr(t, wh - .2, .5)); line([a, b], 74, '#ffffffaa'); line([a, b], 40, WHITE); }
  panda(520, 1010, 1.1, t, { mood: t > or ? 'wow' : t > why ? 'think' : 'grin', look: 1, arms: t > pp - .2 && t < mp ? [2.6 + Math.sin(t * 9) * .3, .5] : [.5, .5] });
  maple(1000, 1010, 1.05, t, { mood: t > or ? 'wow' : t > why ? 'think' : 'happy', look: -1, arms: t > mp - .2 && t < bl - .3 ? [.5, 2.6 + Math.sin(t * 9) * .3] : t > bl - .3 && t < why ? [.5, 2.5] : [.5, .5] });
  tg('Pepper', 520, 440, t, pp, mp + 2.2, { bg: '#332c3d', size: 60 }); tg('Maple', 1000, 480, t, mp + .2, wh - .3, { bg: RB, size: 60 });
  tg('blue sky', 760, 150, t, bl, why - .1, { bg: AQD, size: 70 }); tg('white?', 1250, 470, t, wh + .2, 1e9, { bg: '#8a8496', size: 56 });
  tg('Why blue?', 760, 150, t, why, 1e9, { bg: RED, size: 84, rot: -.03 });
  if (t > or - .2) { sunsetCard(330, 330, pop(t, or - .2)); say('?', 600, 420, t, or + .3, 120, RED, { w: 900, halo: WHITE }); }
  tg('Take a guess!', 1600, 985, t, gs - .3, 1e9, { bg: PUR, size: 60 });
});
sfx(K('hook', /pepper/, 0, .1), 'pop'); sfx(K('hook', /maple/, 0, .3), 'pop'); sfx(K('h2', /white/, 0, .15), 'whoosh'); sfx(K('h2', /^why/, 0, .35), 'ding'); sfx(K('h2', /orange/, 0, .7), 'pop'); sfx(K('h2', /guess/, 0, .97), 'boing');

/* ---------- 2: sunlight through a prism ---------- */
scene('c1', t => {
  boil(t); put(paper('dark15', ['#3b3552', '#2f2a45', '#4a4266', '#38304f']));
  const sl = K('c1', /sunlight/, 0, .2), mx = K('c1', /mix/, 0, .7), pz = K('c2', /prism/, 0, .3), Y = 500, ent = [722, 506], ext = [920, 520];
  const cs = [/^red/, /orange/, /yellow/, /green/, /blue/, /violet/].map((r, i) => K('c2', r, 0, .45 + i * .09));
  const bk = pr(t, sl - .3, .8), e = t > pz - .1 ? ent : [lerp(-10, 1930, bk), Y];
  if (bk > 0) { line([[-10, Y], e], 60, '#ffffff55'); line([[-10, Y], e], 32, WHITE); if (t > mx - .2) A(pr(t, mx - .2, .5), () => RBW.forEach((c, i) => line([[-10, Y - 12 + i * 5], [e[0], Y - 12 + i * 5 + (e === ent ? 6 : 0)]], 3, c))); }
  const pk = pop(t, pz - .3); if (pk > 0) at(820, 560, pk, () => { poly([[0, -230], [190, 130], [-190, 130]], '#d8eef8', KK, 10); A(.6, () => raw(() => line([[-40, -120], [-120, 60]], 12, WHITE))); });
  cs.forEach((c, i) => { const k = pr(t, c - .15, .45); if (k <= 0) return; const y0 = 330 + i * 72, x1 = lerp(ext[0], 1450, k);
    A(.92, () => poly([[ext[0], ext[1] - 6 + i * 2.4], [x1, lerp(ext[1], y0, k)], [x1, lerp(ext[1], y0 + 72, k)], [ext[0], ext[1] - 3.6 + i * 2.4]], RBW[i])); tag(CNAMES[i], 1600, y0 + 36, t, c, { bg: RBW[i], size: 40 }); });
  panda(230, 1010, .95, t, { mood: t > cs[0] ? 'wow' : 'happy', look: 1 }); maple(480, 1010, .9, t, { mood: t > cs[3] ? 'grin' : t > pz ? 'wow' : 'happy', look: 1, arms: t > cs[5] ? [.5, 2.5] : [.5, .5] });
  tg('sunlight', 330, 400, t, sl, pz, { bg: '#e0a400', size: 50 }); tg('every color!', 520, 200, t, mx, pz, { bg: PUR, size: 60 }); tg('prism', 820, 780, t, pz, 1e9, { bg: '#4a6fa5', size: 56 });
});
sfx(K('c1', /sunlight/, 0, .2), 'whoosh'); sfx(K('c1', /mix/, 0, .7), 'sparkle'); sfx(K('c2', /prism/, 0, .3), 'pop');
[/^red/, /orange/, /yellow/, /green/, /blue/, /violet/].forEach((r, i) => sfx(K('c2', r, 0, .45 + i * .09), 'click'));

/* ---------- 3: short waves and long waves, meet Zip ---------- */
scene('c3', t => {
  boil(t); put(paper('waves15', ['#e9f3fb', '#d9ebf8', '#f3f8fc', '#dfe9f6']));
  const wv = K('c3', /wave/, 0, .15), zp = K('c3', /zip/, 0, .3), bw = K('c3', /^blue/, 1, .5), ch = K('c3', /chop/, 0, .68), rw = K('c3', /^red/, 0, .78), lz = K('c3', /lazy/, 0, .97);
  A(win(t, wv - .2, zp + .2), () => wav(150, 1250, 560, 50, 240, t, '#5bb553'));
  wav(120, 1190, 330, 44, 95, t, ZB, 14, 1.4, pr(t, bw - .2, .8));
  wav(120, 1300, 770, 78, 380, t, '#e8423f', 16, .6, pr(t, rw - .2, .9));
  const zk = pop(t, zp - .3); if (zk > 0) zipC(1250, 330 + Math.sin(t * 3) * 10, 1.15 * zk, t, { mood: 'grin', tail: 0 });
  tg('Zip', 1250, 190, t, zp, 1e9, { bg: ZB, size: 60 }); tg('short & choppy', 640, 170, t, ch, 1e9, { bg: AQD, size: 58 }); tg('long & lazy', 640, 610, t, lz, 1e9, { bg: '#c7352f', size: 58 });
  maple(1660, 1010, 1, t, { mood: t > lz ? 'grin' : t > zp ? 'wow' : 'happy', look: -1, arms: t > zp && t < bw ? [2.5, .5] : [.5, .5] });
});
sfx(K('c3', /zip/, 0, .3), 'boing'); sfx(K('c3', /chop/, 0, .68), 'pop'); sfx(K('c3', /lazy/, 0, .97), 'pop');

/* ---------- 4: air molecules, and scattering ---------- */
const MOLS = [...Array(16)].map((_, i) => [150 + (i % 6) * 300 + rnd(i) * 130, 260 + Math.floor(i / 6) * 240 + rnd(i + 9) * 80, i % 5 === 1 ? 1 : 0]);
scene('c4', t => {
  boil(t); put(paper('air15', ['#e4f1fb', '#d3e8f7', '#eef6fc', '#dce8f8'], { ang: .1 }));
  const ml = K('c4', /molec/, 0, .3), ni = K('c4', /nitro/, 0, .5), ox = K('c4', /oxy/, 0, .6), sm = K('c4', /smaller/, 0, .85), c5 = T('c5'), hi = K('c5', /hits/, 0, .15), bo = K('c5', /bounc/, 0, .55), sc = K('c5', /scatt/, 0, .9);
  const fade = 1 - .65 * pr(t, c5 - .2, .5);
  A(fade, () => MOLS.forEach(([x, y, k], i) => { if (i === 7 && t > c5 - .2) return; mol(x, y, .9 * pop(t, ml - .3 + i * .04), t, k, i); }));
  if (t > sm - .3 && t < c5 + .2) A(win(t, sm - .3, c5 + .2), () => wav(-20, 1940, 560, 210, 1100, t, '#e8423f', 22, .3));
  if (t > c5 - .2) { const z = pop(t, c5 - .2); sunny(180, 180, 90 * z, t, 'happy'); mol(880, 560, 2.3 * z, t, 0, 3); }
  /* red goes straight through, blue bounces */
  if (t > hi - .3) ray([290, 260], [1930, 600], 26, 150, t, '#e8423f', 13, .8, pr(t, hi - .3, 1.4));
  if (t > hi - .3) { const P = [[290, 270], [830, 540], [1240, 230], [1480, 600], [1120, 900]], k = mv(t, hi - .2, Math.max(1.5, E('c5') - hi + .6)); travel(P, k, .75, t, 5); }
  tg('molecules', 960, 100, t, ml, ni - .1, { bg: PUR, size: 66 }); tg('nitrogen', 700, 100, t, ni, sm - .1, { bg: '#4d64a8', size: 60 }); tg('oxygen', 1220, 100, t, ox, sm - .1, { bg: '#c74e5a', size: 60 });
  tg('much smaller', 960, 100, t, sm, c5, { bg: RED, size: 64 }); tg('bounce!', 1130, 400, t, bo, sc, { bg: ZB, size: 54, rot: .06 }); tg('scattering', 960, 100, t, sc, 1e9, { bg: AQD, size: 74 });
  maple(1690, 1010, .9, t, { mood: t > sc ? 'grin' : t > bo ? 'wow' : 'happy', look: -1 });
});
sfx(K('c4', /molec/, 0, .3), 'pop'); sfx(K('c4', /nitro/, 0, .5), 'click'); sfx(K('c4', /oxy/, 0, .6), 'click'); sfx(K('c4', /smaller/, 0, .85), 'whoosh'); sfx(K('c5', /bounc/, 0, .55), 'boing'); sfx(K('c5', /scatt/, 0, .9), 'ding');

/* ---------- 5: blue everywhere ---------- */
const SKYM = [...Array(12)].map((_, i) => [470 + (i % 6) * 250 + rnd(i + 3) * 90, 130 + Math.floor(i / 6) * 220 + rnd(i + 21) * 120, i % 4 === 2 ? 1 : 0]);
scene('c6', t => {
  boil(t); put(meadow()); const c6 = T('c6'), fv = K('c6', /^(five|5)/, 0, .3), zp = K('c6', /zip/, 0, .45), di = K('c6', /direction/, 0, .97), zm = K('c7', /zoom/, 0, .3), gl = K('c7', /glows/, 0, .9);
  const kk = [K('k1', /every/, 0, .25), K('k1', /scatter/, 0, .55), K('k1', /fills/, 0, .85)];
  if (t > gl - .4) A(.5 * mv(t, gl - .4, .8), () => { ctx.fillStyle = grad(['#2f86e0', '#2f86e000'], 0, 0, 0, 760); ctx.fillRect(0, 0, W, 760); });
  sunny(210, 180, 95, t, t > zm ? 'grin' : 'happy');
  SKYM.forEach(([x, y, k], i) => mol(x, y, .62, t, k, i));
  for (let i = 0; i < 7; i++) { const u = ((t - c6) * .28 + i / 7) % 1, P = zig(i, [300, 240], SKYM, i % 2 ? [1000, 540] : [1450, 590]); if (t > c6) A(Math.min(1, u * 6, (1 - u) * 6), () => travel(P, u, .42, t, i)); }
  if (t > zm - .3) [[430, 900], [560, 900], [690, 900]].forEach((b, i) => ray([290 + i * 20, 270], b, 14, 110, t, RBW[i], 10, 1, pr(t, zm - .3 + i * .12, .8)));
  if (t > di - .3 && t < kk[0]) for (let i = 0; i < 6; i++) { const a = -2.9 + i * .43, c = [1000, 738]; arrow([c[0] + Math.cos(a) * 340, c[1] + Math.sin(a) * 340], [c[0] + Math.cos(a) * 245, c[1] + Math.sin(a) * 245], pr(t, di - .3 + i * .06, .3), 12, ZB, 34); }
  panda(1000, 1010, 1, t, { mood: t > gl ? 'grin' : t > di - .2 ? 'wow' : 'happy', look: -1 }); maple(1450, 1010, .95, t, { mood: t > zp ? 'grin' : 'happy', look: -1, arms: t > kk[2] ? [2.5, 2.5] : [.5, .5] });
  tg('blue: 5× more', 760, 110, t, fv, zm, { bg: ZB, size: 60 }); tg('straight through', 400, 1000, t, zm + .3, kk[0], { bg: '#e07b00', size: 50 });
  tg('sky glows blue', 760, 110, t, gl, kk[0], { bg: AQD, size: 60 });
  [['every color', RED], ['air scatters blue', PUR], ['blue fills the sky', AQD]].forEach(([s, c], i) => tag(s, 1480, 150 + i * 125, t, kk[i], { bg: c, size: 54 }));
});
sfx(K('c6', /^(five|5)/, 0, .3), 'ding'); sfx(K('c6', /zip/, 0, .45), 'boing'); sfx(K('c6', /direction/, 0, .97), 'whoosh'); sfx(K('c7', /zoom/, 0, .3), 'whoosh'); sfx(K('c7', /glows/, 0, .9), 'sparkle');
[[/every/, .25], [/scatter/, .55], [/fills/, .85]].forEach(([r, f]) => sfx(K('k1', r, 0, f), 'click'));

/* ---------- 6: the ocean trap ---------- */
scene('n1', t => {
  boil(t); put(beach()); const rf = K('n1', /reflect/, 0, .7), cf = K('n1', /careful/, 0, .97), de = K('n2', /desert/, 0, .3), r2 = K('n2', /reflect/, 0, .85);
  const dx = lerp(1920, 960, mv(t, de - .4, .8));
  if (t > rf - .3 && t < de) { curve([[760, 660], [820, 450], [760, 250]], 22, WHITE, pr(t, rf - .3, .6)); if (t > rf) arrow([780, 320], [760, 240], 1, 22, WHITE, 50); }
  tg('reflects the ocean?', 760, 140, t, rf, de, { bg: AQD, size: 58 }); if (t < de) cross(1130, 140, 1.1, t, cf);
  if (t > r2 - .3) for (const x of [220, 480, 740]) arrow([x, 260], [x, 620], pr(t, r2 - .3, .6), 16, '#1a6fb5', 44);
  tg('sea reflects the sky', 480, 140, t, r2, 1e9, { bg: '#1a6fb5', size: 54 });
  panda(420, 1040, .85, t, { mood: t > r2 ? 'grin' : t > cf - .1 ? 'wow' : 'happy', look: 1 });
  if (dx < 1919) { ctx.drawImage(desert(), dx, 0); line([[dx, -10], [dx, 1090]], 14, KK);
    maple(dx + 560, 1040, .85, t, { mood: t > de + .6 ? 'grin' : 'wow', look: -1, arms: t > de + .6 ? [.5, 2.5] : [.5, .5] });
    tag('still blue!', dx + 420, 160, t, de + .4, { bg: AQD, size: 62 }); check(dx + 420, 300, 1.2, t, de + .7); }
});
sfx(K('n1', /reflect/, 0, .7), 'whoosh'); sfx(K('n1', /careful/, 0, .97), 'buzz'); sfx(K('n2', /desert/, 0, .3), 'whoosh'); sfx(K('n2', /desert/, 0, .3) + .7, 'ding'); sfx(K('n2', /reflect/, 0, .85), 'pop');

/* ---------- 7: why not violet? ---------- */
scene('n3', t => {
  boil(t); put(paper('violet15', ['#efe6f8', '#e4d8f3', '#f6f0fb', '#e9def6']));
  const vi = K('n3', /violet/, 0, .1), sh = K('n3', /shorter/, 0, .3), sl = K('n3', /sunlight/, 0, .45), ls = K('n3', /less/, 0, .55), ey = K('n3', /eyes/, 0, .78), bt = K('n3', /better/, 0, .97);
  wav(100, 760, 260, 40, 95, t, ZB, 14, 1.4); tag('blue', 880, 260, t, T('n3') - .3, { bg: ZB, size: 40 });
  wav(100, 760, 480, 36, 60, t, '#8a4fc8', 14, 1.8, pr(t, vi - .2, .7)); tg('violet', 880, 480, t, vi, 1e9, { bg: '#8a4fc8', size: 40 }); tg('even shorter', 430, 600, t, sh, 1e9, { bg: '#8a4fc8', size: 50 });
  const hs = [270, 295, 310, 300, 275, 140]; if (t > sl - .3) { hs.forEach((h, i) => { const k = mv(t, sl - .3 + i * .07, .5); box(1020 + i * 62, 700 - h * k, 50, h * k, 8, RBW[i], KK, 6); }); line([[1000, 702], [1400, 702]], 10, KK); tag('sunlight', 1200, 300, t, sl, { bg: '#e0a400', size: 46 }); }
  tg('less violet', 1200, 790, t, ls, 1e9, { bg: '#8a4fc8', size: 50 });
  const ek = pop(t, ey - .3); if (ek > 0) at(440, 850, ek, () => { ctx.beginPath(); ctx.moveTo(-150, 0); ctx.quadraticCurveTo(0, -120, 150, 0); ctx.quadraticCurveTo(0, 120, -150, 0); ctx.closePath(); fs(WHITE, KK, 9); circ(0, 0, 56, ZB, KK, 6); raw(() => { circ(0, 0, 24, KK); circ(12, -14, 10, WHITE); }); });
  if (t > bt - .3) at(640, 770, pop(t, bt - .3) * (1 + .05 * Math.sin(t * 6)), () => { ctx.beginPath(); ctx.moveTo(0, 40); ctx.bezierCurveTo(-80, -14, -40, -66, 0, -28); ctx.bezierCurveTo(40, -66, 80, -14, 0, 40); ctx.closePath(); fs(PINK, KK, 7); });
  tg('eyes see blue best', 440, 1010, t, bt, 1e9, { bg: AQD, size: 46 });
  panda(1700, 1010, .95, t, { mood: t > bt ? 'grin' : t > vi ? 'think' : 'happy', look: -1 });
});
sfx(K('n3', /violet/, 0, .1), 'pop'); sfx(K('n3', /less/, 0, .55), 'click'); sfx(K('n3', /eyes/, 0, .78), 'pop'); sfx(K('n3', /better/, 0, .97), 'chime');

/* ---------- 8: sunsets ---------- */
scene('x1', t => {
  boil(t); put(space()); const ss = K('x1', /sunset/, 1, .3), lg = K('x1', /long/, 0, .55), ai = K('x1', /air/, 0, .95), bl = K('x2', /blue/, 0, .15), sc = K('x2', /scatt/, 0, .3), rd = K('x2', /reds/, 0, .75);
  const k = mv(t, ss - .4, 1.4), r = lerp(570, 790, k), a = lerp(-PI / 2, -PI - .02, k), S = [960 + r * Math.cos(a), 690 + r * Math.sin(a)], gone = mv(t, bl - .2, 2);
  if (gone > 0) glow(S[0], S[1], 700, '#ff8a3d', .45 * gone);
  A(.5, () => circ(960, 2350, 1760, '#7fc4f0')); circ(960, 2350, 1550, '#3f9a55', KK, 10); ell(640, 860, 220, 34, '#3a7fd9'); ell(1350, 850, 180, 30, '#3a7fd9');
  /* the light's trip to Pepper's eyes */
  const tgt = [912, 690], st = mix(S, tgt, .1), N = 26;
  for (let i = 0; i < N; i++) { const p0 = mix(st, tgt, i / N), p1 = mix(st, tgt, (i + 1) / N), inAir = Math.hypot(p0[0] - 960, p0[1] - 2350) < 1760; line([p0, p1], inAir ? 30 : 22, hx('#ffffff', '#ff7a1a', gone * (i / N) * 1.4)); }
  if (t > bl - .2) for (let i = 0; i < 5; i++) { const t0 = bl - .1 + i * .35, u = (t - t0) / 1.6; if (u > 0 && u < 1) { const p = mix(st, tgt, .3 + i * .12); A(Math.min(1, (1 - u) * 4), () => zipC(p[0] - 140 * u, p[1] - 520 * u, .33, t, { i, mood: 'grin', dir: [-.3, -1] })); } }
  sunny(S[0], S[1], 70, t, gone > .5 ? 'grin' : 'happy');
  panda(925, 806, .42, t, { mood: t > rd ? 'grin' : 'happy', look: -1 }); maple(1010, 806, .4, t, { mood: t > rd ? 'grin' : t > ss ? 'wow' : 'happy', look: -1 });
  tg('noon: short path', 1290, 420, t, T('x1') + .2, ss, { bg: '#4a6fa5', size: 50 }); tg('sunset: long path', 560, 560, t, lg, 1e9, { bg: '#e07b00', size: 50 }); tg('lots of air', 560, 450, t, ai, bl, { bg: AQD, size: 48 });
  tg('blue scatters away', 560, 450, t, sc, 1e9, { bg: ZB, size: 48 }); tg('reds & oranges', 1290, 560, t, rd, 1e9, { bg: '#e8423f', size: 54 });
});
sfx(K('x1', /sunset/, 1, .3), 'whoosh'); sfx(K('x1', /long/, 0, .55), 'click'); sfx(K('x2', /scatt/, 0, .3), 'boing'); sfx(K('x2', /reds/, 0, .75), 'chime');

/* ---------- 9: your turn, on the Moon ---------- */
scene('t1', t => {
  boil(t); put(moonland()); const as = K('t1', /astro/, 0, .1), dt = K('t1', /daytime/, 0, .4), na = K('t1', /air/, 0, .75), co = K('t1', /color/, 0, .9), a1 = T('a1'), ml = K('a1', /molec/, 0, .4), no = K('a1', /nothing/, 0, .6), zm = K('a2', /zoom/, 0, .15), bk = K('a2', /black/, 0, .65), dy = K('a2', /daytime/, 0, .97);
  const rv = mv(t, bk - .4, .8);
  if (rv > 0) A(rv, () => { poly([[0, 0], [W, 0], ...[...HZ].reverse()], '#16141f'); for (let i = 0; i < 60; i++) raw(() => circ(rnd(i) * W, rnd(i + 99) * 640, 2 + rnd(i + 7) * 2.5, '#fff8dc')); circ(600, 170, 70, '#3a7fd9', KK, 7); ell(580, 150, 30, 22, GR); ell(625, 200, 22, 14, GR); });
  sunny(1560, 200, 80, t, 'happy');
  if (t > zm - .2) { const b = mix([1500, 270], [1360, 820], pr(t, zm - .2, .5)); line([[1500, 270], b], 30, WHITE); }
  if (t < bk - .3) say('?', 960, 380, t, co, 260, RED, { w: 900, halo: WHITE });
  line([[1420, 960], [1420, 700]], 12, KK); poly([[1420, 700], [1560, 735], [1420, 770]], PINK, KK, 6);
  const md = t > bk ? 'grin' : t > a1 ? 'wow' : t > co ? 'think' : 'happy';
  panda(700, 1000, .85, t, { mood: md, look: 1, arms: t > dy - .3 ? [2.5, 2.5] : [.5, .5] }); helmet(700, 1000, .85); maple(1100, 1000, .8, t, { mood: md, look: -1, arms: t > dy - .3 ? [2.5, 2.5] : [.5, .5] }); helmet(1100, 1000, .8);
  tg('the Moon', 960, 560, t, as + .5, co - .2, { bg: '#6f6b7c', size: 54 }); tg('daytime', 1180, 420, t, dt, a1, { bg: '#e0a400', size: 50 }); tg('no air', 300, 620, t, na, 1e9, { bg: '#6f6b7c', size: 56 });
  tg('What color is the sky?', 960, 120, t, co, bk - .1, { bg: RED, size: 62 }); tg('black sky!', 960, 120, t, bk, 1e9, { bg: KK, size: 74 });
  countdown(t, 'pause', 300, 330, 110);
  if (t > ml - .3) { at(300, 330, pop(t, ml - .3), () => mol(0, 0, 1.6, t, 0, 1)); cross(400, 400, 1, t, no); }
  check(1180, 420, 1.4, t, dy); confetti(t, dy, 80);
});
sfx(K('t1', /astro/, 0, .1), 'pop'); sfx(K('t1', /air/, 0, .75), 'click'); sfx(K('t1', /color/, 0, .9), 'ding'); sfx(K('a1', /nothing/, 0, .6), 'buzz'); sfx(K('a2', /zoom/, 0, .15), 'whoosh'); sfx(K('a2', /black/, 0, .65), 'boing'); sfx(K('a2', /daytime/, 0, .97), 'sparkle');

/* ---------- 10: callback ---------- */
scene('end', t => {
  boil(t); put(meadow()); const e0 = T('end'), ml = K('end', /molec/, 0, .4), sc = K('end', /scatter/, 0, .5), th = K('end', /thanks/, 0, .9);
  sunny(1650, 190, 100, t, 'grin');
  const pts = SKYM.map(([x, y, k]) => [x - 300, y + 40, k]);
  pts.forEach(([x, y, k], i) => mol(x, y, .58 * pop(t, ml - .3 + i * .04), t, k, i));
  for (let i = 0; i < 6; i++) { const u = ((t - e0) * .3 + i / 6) % 1, P = zig(i + 20, [1520, 260], pts, [160 + i * 260, 640]); if (t > sc - .2) A(Math.min(1, u * 6, (1 - u) * 6, pr(t, sc - .2, .5)), () => travel(P, u, .42, t, i)); }
  const up = t > th - .3; panda(700, 1010, 1.05, t, { mood: 'grin', look: 1, arms: up ? [2.4 + Math.sin(t * 8) * .2, 2.4] : [.5, .5] }); maple(1150, 1010, 1, t, { mood: 'grin', look: -1, arms: up ? [2.4, 2.4 - Math.sin(t * 8) * .2] : [.5, .5] });
  tg('air scatters blue', 900, 150, t, sc, 1e9, { bg: AQD, size: 62 }); tg('Thanks, air!', 900, 290, t, th, 1e9, { bg: PUR, size: 66, rot: -.03 });
  confetti(t, th, 90);
});
sfx(K('end', /molec/, 0, .4), 'pop'); sfx(K('end', /scatter/, 0, .5), 'whoosh'); sfx(K('end', /thanks/, 0, .9), 'sparkle');
start();
