/* How do clouds form? With Pepper the panda, Maple the red panda and Dusty the dust speck. Look and characters: tools/crayon-kit.js */
const VP = /vapou?r/;

/* ---------- pieces for this video ---------- */
const PUFFS = [[-150, 22, 85], [-70, -40, 105], [42, -62, 115], [145, -12, 92], [198, 40, 64], [-205, 52, 56], [0, 30, 100]];
/* a crayon cloud: one thick outline around all puffs, white fill, optional face */
function cloudC(x, y, s, t, o = {}) { at(x, y, s, () => { ctx.translate(0, Math.sin(t * 1.5 + (o.i || 0)) * 5); const col = o.col || '#ffffff';
  for (const [a, b, r] of PUFFS) circ(a, b, r, null, KK, 22); box(-225, 30, 450, 78, 39, null, KK, 22);
  for (const [a, b, r] of PUFFS) circ(a, b, r, col); box(-225, 30, 450, 78, 39, col);
  A(.35, () => raw(() => { ctx.beginPath(); ctx.arc(-70, -40, 78, PI * 1.1, PI * 1.5); fs(null, WHITE, 14); }));
  if (o.face) { eyes(t, 44, 18, o.mood, o.i ?? 9, o.look); for (const q of [-1, 1]) A(.6, () => ell(q * 84, 44, 17, 10, PINK)); at(0, 44, 1, () => snout2(o.mood)); } }); }
/* Dusty: a fuzzy brown speck, centre 0,0, about 130 across */
function dusty(x, y, s, t, o = {}) { at(x, y, s, () => { const w = Math.sin(t * 3 + (o.i || 0)) * .06; ctx.rotate(w);
  for (let i = 0; i < 16; i++) { const a = i / 16 * TAU, r1 = 54, r2 = 72 + 6 * Math.sin(i * 2.3); line([[Math.cos(a) * r1, Math.sin(a) * r1], [Math.cos(a) * r2, Math.sin(a) * r2]], 8, '#5a3d28'); }
  if (o.arms) for (const q of [-1, 1]) line([[q * 52, 10], [q * (52 + 42 * Math.sin(o.arms)), 10 + 42 * Math.cos(o.arms)]], 11, '#5a3d28');
  sq(0, 0, 64, 58, 2.35, '#a8805a', KK, 8); for (const [a, b, r] of [[-30, -30, 7], [34, -22, 5], [24, 34, 6]]) circ(a, b, r, '#8a6440');
  eyes(t, 22, -6, o.mood, o.i ?? 5, o.look); for (const q of [-1, 1]) A(.55, () => ell(q * 40, 18, 10, 6, PINK)); at(0, 20, .7, () => snout2(o.mood)); }); }
/* a small droplet, and a six-armed ice crystal */
const droplet = (x, y, r, a = 1) => A(a, () => { circ(x, y, r, '#bfe5f8', AQD, Math.max(2, r * .22)); raw(() => circ(x - r * .35, y - r * .35, r * .25, WHITE)); });
function flake(x, y, s, r = 0) { at(x, y, s, () => { for (let i = 0; i < 6; i++) { const a = i * PI / 3; line([[0, 0], [Math.cos(a) * 40, Math.sin(a) * 40]], 16, AQD); line([[0, 0], [Math.cos(a) * 40, Math.sin(a) * 40]], 7, WHITE); } }, r); }
/* faint, dashed vapor drop: a = how visible */
const ghost = (x, y, s, a) => vapor(x, y, s, a);
/* hot air balloon, basket bottom at x, y; Pepper and Maple ride in it */
function balloon(x, y, s, t, o = {}) { at(x, y, s, () => {
  for (const q of [-1, 1]) line([[q * 150, -330], [q * 120, -100]], 7, KK);
  sq(0, -500, 190, 210, 2.1, '#f5a31f', KK, 11); ctx.save(); ctx.beginPath(); ctx.ellipse(0, -500, 186, 206, 0, 0, TAU); ctx.clip(); for (const q of [-1, 1]) { sq(q * 120, -500, 46, 220, 2, RED); } sq(0, -500, 38, 220, 2, '#ffd34d'); ctx.restore(); sq(0, -500, 190, 210, 2.1, null, KK, 11);
  box(-46, -306, 92, 30, 10, '#d9703f', KK, 7);
  panda(-62, -14, .42, t, { mood: o.mood, look: 1, arms: o.arms }); maple(66, -14, .4, t, { mood: o.mood2 || o.mood, look: -1, arms: o.arms });
  box(-150, -100, 300, 100, 16, '#c98a4b', KK, 10); for (let i = 1; i < 6; i++) line([[-150 + i * 50, -96], [-150 + i * 50, -4]], 5, '#8f5a2e'); line([[-146, -50], [146, -50]], 5, '#8f5a2e'); }); }
/* the puddle */
function puddle(x, y, s) { at(x, y, s, () => { sq(0, 0, 320, 66, 2, '#63b6d6', AQD, 9); raw(() => { ell(-120, -14, 70, 12, '#bfe8f6'); ell(90, 16, 40, 8, '#bfe8f6'); }); }); }
function thermo(x, y, h, lvl, col) { box(x - 26, y - h, 52, h, 26, WHITE, KK, 8); circ(x, y + 20, 44, col, KK, 8); box(x - 13, y - h * lvl, 26, h * lvl + 10, 13, col); for (let i = 1; i < 6; i++) line([[x + 26, y - h * i / 6], [x + 44, y - h * i / 6]], 5, KK); }
const sky16 = () => paper('sky16', ['#bfe3f5', '#a9d6f0', '#d9eef8', '#c6dcf3'], { ang: .12, len: 200 });

/* ---------- 1: a cloud pillow? ---------- */
scene('hook', t => {
  boil(t); put(meadow()); const pp = K('hook', /pepper/, 0, .1), mp = K('hook', /^maple/, 0, .35), ct = K('hook', /catch/, 0, .6), pl = K('hook', /pillow/, 0, .95);
  const wt = K('h2', /water/, 0, .25), hv = K('h2', /heavy/, 0, .45), th = K('h2', /there/, 0, .7), fl = K('h2', /float/, 0, .85), gs = K('h2', /guess/, 0, .97);
  sunny(1760, 140, 72, t, 'happy');
  cloudC(640, 300, 1, t, { face: 1, mood: t > fl - .2 ? 'think' : t > wt ? 'wow' : 'happy' });
  if (t > wt - .1) for (let i = 0; i < 7; i++) { const k = pop(t, wt - .1 + i * .06); if (k > 0) tear(470 + i * 58, 300 + (i % 2) * 40 + Math.sin(t * 3 + i) * 5, .2 * k); }
  /* Maple jumps with a net */
  const jump = t > ct - .2 && t < th ? Math.abs(Math.sin((t - ct) * 4.2)) * 70 : 0, my = 1010 - jump;
  maple(1060, my, 1.02, t, { mood: t > fl - .2 ? 'think' : t > hv - .1 ? 'wow' : 'grin', look: -1, arms: t > ct - .2 ? [.5, 2.5] : [.5, .5] });
  if (t > ct - .2) { const a = [1150, my - 470], b = [860, 440 - jump * .6]; line([a, b], 22, KK); line([a, b], 11, '#e0b36a'); circ(b[0] - 40, b[1] - 30, 62, '#ffffff55', KK, 9); }
  /* Pepper and the pillow */
  panda(1500, 1010, 1.02, t, { mood: t > hv - .1 && t < fl ? 'wow' : 'happy', look: -1, arms: [1.4, 1.4], sweat: t > hv && t < fl });
  if (t > pl - .4) { const k = pop(t, pl - .4); at(1500, 905, k * .85, () => { box(-135, -70, 270, 140, 50, '#fff7ef', KK, 9); line([[-80, 0], [80, 0]], 5, '#e8d6c8'); }); }
  if (t > hv - .1) { bucket(300, 860, 1.25 * pop(t, hv - .1), Math.sin(t * 6) * .04); tag('heavy!', 300, 700, t, hv, { bg: RED, size: 60, rot: -.05 }); }
  if (t < ct) tag('Pepper', 1500, 520, t, pp, { bg: '#332c3d', size: 56 });
  if (t > mp - .2 && t < ct) tag('Maple', 1060, 540, t, mp, { bg: RB, size: 56 });
  if (t > wt - .1 && t < fl) tag('made of water', 640, 62, t, wt, { bg: AQD, size: 54 });
  if (t > fl - .1) tag('How does it float?', 640, 62, t, fl, { bg: PUR, size: 58 });
  if (t > gs - .4) tag('Take a guess!', 1230, 110, t, gs - .3, { bg: PUR, size: 56 });
});
sfx(K('hook', /pepper/, 0, .1), 'pop'); sfx(K('hook', /catch/, 0, .6), 'boing'); sfx(K('hook', /pillow/, 0, .95), 'pop'); sfx(K('h2', /water/, 0, .25), 'sparkle'); sfx(K('h2', /heavy/, 0, .45), 'boing'); sfx(K('h2', /float/, 0, .85), 'ding');

/* ---------- 2: the puddle and invisible vapor ---------- */
scene('c1', t => {
  boil(t); put(meadow()); const pd = K('c1', /puddle/, 0, .15), sw = K('c1', /warms/, 0, .35), gs = K('c1', /gas/, 0, .7), vp = K('c1', VP, 0, .95);
  const iv = K('c2', /invisible/, 0, .2), ar = K('c2', /around/, 0, .5), now = K('c2', /now/, 0, .7);
  sunny(1650, 170, 92, t, t > sw - .2 ? 'grin' : 'happy');
  if (t > sw - .1) for (let i = 0; i < 4; i++) { const u = (t * .7 + i / 4) % 1, a = [1540 - i * 40, 260 + i * 20], b = [900 - i * 60, 880]; A(Math.sin(PI * u) * pr(t, sw - .1, .4), () => line([mix(a, b, u * .8), mix(a, b, u * .8 + .12)], 12, '#f5a31f')); }
  puddle(720, 975, pop(t, pd - .3));
  const vis = t < iv ? 1 : lerp(1, .22, mv(t, iv - .1, .8));
  if (t > sw) for (let i = 0; i < 10; i++) { const u = ((t - sw) * .22 + i / 10) % 1, x = 720 + (rnd(i) - .5) * 520 + Math.sin(u * 6 + i) * 30, y = 940 - u * 760; ghost(x, y, .42 + u * .15, Math.sin(PI * u) * pr(t, sw, .8) * vis); }
  if (t > gs - .2) A(vis, () => wisp(650, 860, t, 4));
  /* the friends wave through the vapor they can't see */
  if (t > ar - .2) for (let i = 0; i < 9; i++) { const x = 1160 + (i % 3) * 230 + Math.sin(t * 1.3 + i) * 30, y = 420 + Math.floor(i / 3) * 140 + Math.cos(t * 1.1 + i) * 20; ghost(x, y, .38, .2 * pr(t, ar - .2, .6)); }
  const wave = t > ar ? Math.sin(t * 7) * .4 : 0;
  panda(1260, 1010, 1, t, { mood: t > iv - .1 ? 'wow' : 'happy', look: t > ar ? Math.sin(t * 2) : -1, arms: t > ar ? [2.2 + wave, 2.2 - wave] : [.5, .5] });
  maple(1640, 1010, .92, t, { mood: t > now - .2 ? 'grin' : t > iv - .1 ? 'wow' : 'happy', look: -1, arms: t > now - .2 ? [.5, 2.4] : [.5, .5] });
  if (t > pd - .1 && t < sw + 1.5) tag('puddle', 720, 1035, t, pd, { bg: AQD, size: 46 });
  if (t > gs - .1 && t < vp) tag('gas', 720, 130, t, gs, { bg: '#5aa9dc', size: 64 });
  if (t > vp - .1) tag('water vapor', 720, 130, t, vp, { bg: AQD, size: 70 });
  if (t > iv - .1) tag('invisible!', 720, 250, t, iv, { bg: PUR, size: 60, rot: -.04 });
});
sfx(K('c1', /puddle/, 0, .15), 'pop'); sfx(K('c1', /warms/, 0, .35), 'sparkle'); sfx(K('c1', VP, 0, .95), 'ding'); sfx(K('c2', /invisible/, 0, .2), 'whoosh'); sfx(K('c2', /around/, 0, .5), 'boing');

/* ---------- 3: warm air rises and cools ---------- */
const altArt = () => art('alt16', W, H, g => {
  pen(g, rect(0, 0, W, 380), ['#9fc4ea', '#b7d3f0', '#cfe3f6', '#a9c0e6'], { ang: .1, len: 190, lw: 10 });
  pen(g, rect(0, 360, W, 360), ['#cfe6f5', '#dcecf5', '#e9f0f2', '#d3e3f3'], { ang: .1, len: 190, lw: 10 });
  pen(g, rect(0, 700, W, 280), ['#fde3c4', '#fbd5a8', '#fff0dc', '#f9dcc0'], { ang: .1, len: 190, lw: 10 });
  for (const [x, y] of [[520, 120], [1700, 250]]) pen(g, blob(x, y, 150, 40, x), ['#ffffff', '#eef4fb'], { smooth: 1, ang: .1, len: 60, lw: 7 });
  for (let i = 0; i < 11; i++) bush(g, i * 200, 975, 150, 70, i + 30, i % 2 ? GREENS : LIMES);
  pen(g, rect(0, 975, W, 110), LIMES, { ang: -1.35, len: 44, lw: 6, d: 1.9 }); grass(g, 0, W, 1000, 200, 14);
});
scene('c3', t => {
  boil(t); put(altArt()); const wa = K('c3', /warm/, 0, .1), ri = K('c3', /rises/, 0, .3), hb = K('c3', /balloon/, 0, .6), ca = K('c3', /carries/, 0, .75);
  const hi = K('c4', /higher/, 0, .15), co = K('c4', /colder/, 0, .4), ho = K('c4', /hold/, 0, .7), lv = K('c4', VP, 0, .95);
  const k = mv(t, ri - .2, Math.max(1.5, hi - ri + 1.6)), by = lerp(820, 300, k), cold = mv(t, hi - .2, 1.2);
  /* thermometer */
  thermo(150, 900, 700, lerp(.82, .25, cold), cold > .5 ? '#4a8fe0' : RED);
  if (t > co - .1) { tag('colder', 330, 160, t, co, { bg: '#4a8fe0', size: 54 }); arrow([330, 820], [330, 240], pr(t, co - .1, .6), 12, '#4a8fe0', 36); }
  /* the rising blob of warm air */
  A(pop(t, wa - .3), () => { ctx.setLineDash([24, 16]); circ(700, by, 175, cold > .5 ? '#dcecf899' : '#ffe2b8aa', cold > .5 ? '#4a8fe0' : '#e07b00', 9); ctx.setLineDash([]); });
  const crowd = mv(t, ho - .3, .7);
  for (let i = 0; i < 9; i++) { const a = i / 9 * TAU + t * .4, r = lerp(95, 60, crowd) + 22 * Math.sin(t * 2 + i), jig = crowd * Math.sin(t * 13 + i) * 7; ghost(700 + Math.cos(a) * r + jig, by + Math.sin(a) * r + 20, .3, pr(t, ca - .3, .5) * .9 + .1); }
  if (t > wa - .1) tag(cold > .5 ? 'cold air' : 'warm air', 700, by + 230, t, wa, { bg: cold > .5 ? '#4a8fe0' : '#e07b00', size: 52 });
  if (t > ri - .1 && t < hi) arrow([930, 760], [930, 330], pr(t, ri - .1, .6), 16, '#e07b00', 46);
  if (t > ho - .1) tag('holds less vapor', 700, by - 240, t, ho, { bg: AQD, size: 50 });
  /* Pepper and Maple ride along in a hot air balloon */
  const bk = mv(t, hb - .2, Math.max(1.4, hi - hb + 1.3)), shiv = t > co ? Math.sin(t * 30) * 3 : 0;
  balloon(1430 + shiv, lerp(1050, 760, bk), pop(t, hb - .35), t, { mood: t > co ? 'wow' : 'grin', mood2: t > co ? 'sad' : 'grin', arms: t > co ? [.6, .6] : [2.3, 2.3] });
  if (t > hb - .1 && t < hi) tag('like a hot air balloon', 1430, 60, t, hb, { bg: '#e07b00', size: 46 });
  if (t > co + .2) for (let i = 0; i < 8; i++) flake(1230 + (i * 61) % 420, (t * 60 + i * 131) % 700, .35, t + i);
});
sfx(K('c3', /warm/, 0, .1), 'pop'); sfx(K('c3', /rises/, 0, .3), 'whoosh'); sfx(K('c3', /balloon/, 0, .6), 'pop'); sfx(K('c4', /colder/, 0, .4), 'boing'); sfx(K('c4', /hold/, 0, .7), 'click');

/* ---------- 4: Dusty, the secret seed ---------- */
const DX = 760, DY = 560;
const specks = [['sea salt', 1210, 230], ['smoke', 1440, 450], ['pollen', 1210, 690]];
function salt(s) { poly([[-40, -30], [30, -44], [44, 26], [-30, 40]], '#ffffff', KK, 7); line([[-40, -30], [-18, -16], [44, 26]], 4, '#c9d6e3'); }
function smoke(s) { for (const [a, b, r] of [[-30, 8, 32], [8, -14, 38], [36, 12, 28]]) circ(a, b, r, '#8c8a96', KK, 7); for (const [a, b, r] of [[-30, 8, 32], [8, -14, 38], [36, 12, 28]]) circ(a, b, r, '#8c8a96'); }
function pollen(s) { for (let i = 0; i < 14; i++) { const a = i / 14 * TAU; line([[Math.cos(a) * 30, Math.sin(a) * 30], [Math.cos(a) * 50, Math.sin(a) * 50]], 10, '#b8860b'); } circ(0, 0, 38, '#ffd23f', KK, 7); }
scene('c5', t => {
  boil(t); put(paper('mist16', ['#d6e9f7', '#c4def3', '#e6f1f9', '#cfe0f0'], { ang: .1, len: 190 })); const lq = K('c5', /liquid/, 0, .4), gr = K('c5', /grab/, 0, .85);
  const ds = K('c6', /dusty/, 0, .12), sp = K('c6', /specks/, 0, .45), sa = K('c6', /salt/, 0, .72), sm = K('c6', /smoke/, 0, .85), po = K('c6', /pollen/, 0, .97);
  const ga = K('c7', /gathers/, 0, .2), dr = K('c7', /droplet/, 0, .6), cn = K('c7', /condens/, 0, .9);
  /* vapor drifting, looking for something to hold */
  const VPS = [...Array(12)].map((_, i) => [160 + (i * 173) % 1100 + Math.sin(t * .8 + i) * 60, 140 + (i * 241) % 820 + Math.cos(t * .7 + i * 2) * 40]);
  VPS.forEach(([x, y], i) => { const k = mv(t, ga - .2 + i * .07, .9), d = Math.hypot(x - DX, y - DY); if (k < 1) { const p = mix([x, y], [DX + (x - DX) / d * 120, DY + (y - DY) / d * 120], k); ghost(p[0], p[1], .4, .85 * (1 - k * .9)); if (t > gr - .2 && t < ga && i % 3 === 0) say('?', p[0] + 46, p[1] - 60, t, gr - .2 + i * .04, 60, PUR, { w: 900, halo: WHITE }); } });
  if (t > lq - .1 && t < ds) tag('back to liquid', 760, 110, t, lq, { bg: AQD, size: 56 });
  if (t > gr - .1 && t < ds) tag('grab onto?', 760, 1000, t, gr, { bg: PUR, size: 58 });
  /* the droplet grows around Dusty */
  const g = mv(t, dr - .5, .9);
  if (g > 0) { circ(DX, DY, 200 * g, '#9fd6f5', AQD, 10); A(.5, () => raw(() => ell(DX - 90 * g, DY - 100 * g, 30 * g, 60 * g, WHITE, null, 0, .6))); }
  dusty(DX, DY + (g > 0 ? 0 : Math.sin(t * 2) * 10), 1.55 * pop(t, ds - .3), t, { mood: t > cn - .3 ? 'grin' : t > ga ? 'wow' : 'happy', arms: t < sp ? 2.4 + Math.sin(t * 8) * .4 : 1.2, look: t > ga ? 0 : 1 });
  if (t > ds - .1 && t < ga) tag('Dusty', DX, 300, t, ds, { bg: '#8a6440', size: 62 });
  specks.forEach(([n, x, y], i) => { const t0 = [sa, sm, po][i], k = pop(t, t0 - .3); if (k > 0) { at(x, y + Math.sin(t * 2 + i) * 8, k, [salt, smoke, pollen][i]); if (t < dr) tag(n, x, y + 105, t, t0, { bg: ['#5f7388', '#6c6a78', '#c9930d'][i], size: 42 }); } });
  if (t > sp - .1 && t < ga) for (let i = 0; i < 14; i++) { const x = 120 + (i * 137) % 1000, y = 160 + (i * 311) % 820; if (Math.hypot(x - DX, y - DY) > 230) A(pr(t, sp - .1, .5), () => dusty(x, y + Math.sin(t * 2 + i) * 6, .28, t, { i, mood: 'happy' })); }
  if (t > cn - .1) tag('condensation', DX, 1000, t, cn, { bg: AQD, size: 66 });
  maple(1720, 1010, .78, t, { mood: t > cn - .2 ? 'grin' : t > ds ? 'wow' : 'think', look: -1, arms: t > cn - .2 ? [2.4, 2.4] : [.5, .5] });
});
sfx(K('c5', /liquid/, 0, .4), 'pop'); sfx(K('c5', /grab/, 0, .85), 'click'); sfx(K('c6', /dusty/, 0, .12), 'boing'); [[/salt/, .72], [/smoke/, .85], [/pollen/, .97]].forEach(([r, f]) => sfx(K('c6', r, 0, f) - .3, 'pop')); sfx(K('c7', /gathers/, 0, .2), 'whoosh'); sfx(K('c7', /condens/, 0, .9), 'ding');

/* ---------- 5: billions of droplets make a cloud ---------- */
const CX = 640, CY = 330, CS = 1.25;
const SPOTS = (() => { const r = rng(42), p = []; while (p.length < 150) { const x = (r() - .5) * 480, y = (r() - .5) * 280 - 10; if (PUFFS.some(([a, b, rr]) => Math.hypot(x - a, y - b) < rr - 14) || (Math.abs(x) < 220 && y > 30 && y < 100)) p.push([x, y, r()]); } return p; })();
scene('c8', t => {
  boil(t); put(meadow()); const bi = K('c8', /billions/, 0, .2), cr = K('c8', /crowd/, 0, .55), se = K('c8', /see/, 0, .8), cl = K('c8', /cloud/, 0, .97);
  const kk = [K('k1', /warms/, 0, .15), K('k1', /rises/, 0, .32), K('k1', /condenses/, 0, .62), K('k1', /born/, 0, .95)];
  const gather = mv(t, cr - .5, 1.2), fade = mv(t, cl - .5, .6);
  if (fade > 0) A(fade, () => cloudC(CX, CY, CS, t, { face: 1, mood: t > kk[3] - .2 ? 'grin' : 'happy' }));
  if (fade < 1) A(1 - fade, () => SPOTS.forEach(([x, y, r], i) => { if (t < bi - .3 + r * .9) return; const sx = (rnd(i) - .5) * 1500 + 200, sy = (rnd(i + 3) - .5) * 700 + 380, p = mix([sx, sy], [CX + x * CS, CY + y * CS], gather); droplet(p[0] + Math.sin(t * 3 + i) * 3 * (1 - gather), p[1], 11 + 4 * r); }));
  /* the whole trip, once more */
  if (t > kk[0] - .3) { puddle(330, 990, .6 * pop(t, kk[0] - .3)); for (let i = 0; i < 5; i++) { const u = (t * .3 + i / 5) % 1, p = [330 + Math.sin(u * 7 + i) * 40 + u * 150, 950 - u * 480]; ghost(p[0], p[1], .3, Math.sin(PI * u) * .8 * pr(t, kk[1] - .3, .5)); } }
  [['sun warms', kk[0], '#e07b00'], ['rises and cools', kk[1], '#4a8fe0'], ['condenses on specks', kk[2], AQD], ['a cloud is born!', kk[3], PUR]].forEach(([s, t0, c], i) => { if (t > t0 - .1) tag(s, 1470, 110 + i * 120, t, t0, { bg: c, size: 50 }); });
  if (t > bi - .1 && t < kk[0] - .3) tag('billions of droplets', CX, 640, t, bi, { bg: AQD, size: 56 });
  if (t > cl - .1 && t < kk[0] - .3) tag('cloud!', CX, 90, t, cl, { bg: PUR, size: 66 });
  panda(1240, 1010, .95, t, { mood: t > se - .2 ? 'grin' : 'wow', look: -1, arms: t > cl - .1 && t < cl + 2 ? [2.4, 2.4] : [.5, .5] });
  maple(1640, 1010, .9, t, { mood: t > se - .2 ? 'grin' : 'wow', look: -1, arms: t > kk[3] - .1 ? [2.4, 2.4] : [.5, .5] });
});
sfx(K('c8', /billions/, 0, .2), 'sparkle'); sfx(K('c8', /crowd/, 0, .55), 'whoosh'); sfx(K('c8', /cloud/, 0, .97), 'chime'); [[/warms/, .15], [/rises/, .32], [/condenses/, .62], [/born/, .95]].forEach(([r, f]) => sfx(K('k1', r, 0, f), 'click'));

/* ---------- 6: the vapor trap ---------- */
scene('n1', t => {
  boil(t); put(paper('trap16', ['#fde9c4', '#fbd9a5', '#fff3dc', '#fce0c8'])); const pe = K('n1', /people/, 0, .3), cf = K('n1', /careful/, 0, .97);
  const iv = K('n2', /invisible/, 0, .15), se = K('n2', /see/, 0, .32), dr = K('n2', /drops/, 0, .62), ic = K('n2', /ice/, 0, .75), hi = K('n2', /high/, 0, .97);
  cloudC(560, 300, 1.05, t, { face: 1, mood: t > cf - .1 && t < se ? 'wow' : 'happy' });
  if (t > pe - .1 && t < iv + .4) { tag('cloud = water vapor?', 560, 610, t, pe, { bg: RED, size: 52 }); cross(960, 610, .9, t, cf); }
  /* vapor you can't see */
  if (t > iv - .2) { for (let i = 0; i < 6; i++) ghost(220 + (i % 3) * 150 + Math.sin(t + i) * 20, 800 + Math.floor(i / 3) * 130 + Math.cos(t * 1.2 + i) * 15, .36, .22 * pr(t, iv - .2, .5)); tag('vapor: invisible', 370, 1020, t, iv, { bg: '#5aa9dc', size: 46 }); }
  /* look closer */
  const k = pop(t, se - .2), LX = 1110, LY = 430, R = 260;
  if (k > 0) { A(.45 * k, () => poly([[690, 260], [LX - R * .7, LY - R * .7], [LX - R * .7, LY + R * .7], [690, 380]], '#ffffff'));
    at(LX, LY, k, () => { line([[R * .72, R * .72], [R * 1.15, R * 1.15]], 58, KK); line([[R * .72, R * .72], [R * 1.15, R * 1.15]], 40, '#b5622a');
      ctx.save(); ctx.beginPath(); ctx.arc(0, 0, R, 0, TAU); ctx.fillStyle = '#eaf6fd'; ctx.fill(); ctx.clip();
      for (let i = 0; i < 26; i++) { const x = (rnd(i) - .5) * 480, y = (rnd(i + 9) - .5) * 480 + Math.sin(t * 1.5 + i) * 6; if (i % 4 === 3) { if (t > ic - .2) flake(x, y, .7 * pop(t, ic - .2 + rnd(i) * .3), t * .3 + i); } else droplet(x, y, 20 + 8 * rnd(i + 2), pr(t, dr - .3 + rnd(i) * .3, .3)); }
      ctx.restore(); circ(0, 0, R, null, KK, 32); circ(0, 0, R, null, '#f2c14e', 16); }); }
  if (t > dr - .1) tag('tiny drops', 980, 790, t, dr, { bg: AQD, size: 48 });
  if (t > ic - .1) tag('ice crystals', 1290, 790, t, ic, { bg: '#5f7388', size: 48 });
  panda(1660, 1010, 1.05, t, { mood: t < pe ? 'happy' : t < cf ? 'grin' : t < se ? 'wow' : 'think', look: -1, arms: t > pe && t < cf ? [.5, 2.3] : [.5, .5] });
});
sfx(K('n1', /people/, 0, .3), 'pop'); sfx(K('n1', /careful/, 0, .97), 'buzz'); sfx(K('n2', /invisible/, 0, .15), 'whoosh'); sfx(K('n2', /see/, 0, .32), 'pop'); sfx(K('n2', /drops/, 0, .62), 'sparkle'); sfx(K('n2', /ice/, 0, .75), 'ding');

/* ---------- 7: why a cloud floats, and a million droplets ---------- */
scene('n3', t => {
  boil(t); put(sky16()); const ti = K('n3', /tiny/, 0, .15), sl = K('n3', /slowly/, 0, .45), ri = K('n3', /rising/, 0, .65), fl = K('n3', /floats/, 0, .95);
  const rd = K('n4', /raindrop/, 0, .3), mi = K('n4', /million/, 0, .55), bu = K('n4', /bump/, 0, .85);
  /* left: one droplet, held up by rising air */
  const fall = lerp(230, 470, mv(t, ti, Math.max(.8, ri - ti))), hold = t > ri ? Math.sin(t * 2.5) * 12 : 0;
  if (t > ri - .3) for (let i = 0; i < 4; i++) { const u = (t * .6 + i / 4) % 1; A(Math.sin(PI * u) * pr(t, ri - .3, .5), () => arrow([210 + i * 110, 930 - u * 200], [210 + i * 110, 780 - u * 200], 1, 14, '#e07b00', 40)); }
  droplet(370, fall + hold, 70 * pop(t, ti - .3)); if (t > ti - .1) at(370, fall + hold, pop(t, ti - .3), () => { eyes(t, 22, -4, t > ri ? 'grin' : 'happy', 3); at(0, 26, .7, () => snout2(t > ri ? 'grin' : 'happy')); });
  if (t > sl - .1 && t < ri) tag('falls super slowly', 370, 110, t, sl, { bg: AQD, size: 50 });
  if (t > ri - .1) tag('rising air', 370, 1010, t, ri, { bg: '#e07b00', size: 52 });
  if (t > fl - .1) tag('it floats!', 370, 110, t, fl, { bg: PUR, size: 58 });
  /* right: a million droplets bump into one raindrop */
  const m = mv(t, bu - .3, 1.4), RX = 1480, RY = 520;
  if (t > T('n4') - .2) { const a = pr(t, T('n4') - .2, .5); for (let i = 0; i < 14; i++) for (let j = 0; j < 12; j++) { const n = i * 12 + j, x = 1100 + i * 56 + Math.sin(t * 2 + n) * 3, y = 210 + j * 56; const p = mix([x, y], [RX, RY], io(clamp(m * 1.3 - rnd(n) * .3))); if (m < 1) droplet(p[0], p[1], 10 * (1 - m * .6), a * (1 - m)); } }
  if (m > .3) drip(RX, RY, 1.4 * mv(t, bu, .8), t, { mood: 'grin', col: '#37c3e8', arms: 2.3 });
  if (t > mi - .1) tag('about 1,000,000 droplets', RX, 110, t, mi, { bg: AQD, size: 50 });
  if (t > rd - .1) tag('= 1 raindrop', RX, 900, t, Math.max(rd, bu), { bg: PUR, size: 56 });
  maple(940, 1010, .82, t, { mood: t > bu ? 'grin' : t > mi ? 'wow' : 'happy', look: t > rd ? 1 : -1, arms: t > bu + .5 ? [2.4, 2.4] : [.5, .5] });
});
sfx(K('n3', /tiny/, 0, .15), 'pop'); sfx(K('n3', /rising/, 0, .65), 'whoosh'); sfx(K('n3', /floats/, 0, .95), 'chime'); sfx(K('n4', /million/, 0, .55), 'sparkle'); sfx(K('n4', /bump/, 0, .85), 'boing');

/* ---------- 8: your turn, breath clouds ---------- */
const winter = () => art('winter16', 960, H, g => { pen(g, rect(0, 0, 960, H), ['#d4e4f2', '#c3d8ec', '#e4eef7', '#b9cfe6'], { ang: .08, len: 180, lw: 11 }); for (let i = 0; i < 6; i++) bush(g, i * 190, 900, 120, 70, i + 50, ['#e8f0f8', '#d2e0ee', '#ffffff', '#c4d6ea']); pen(g, rect(0, 900, 960, 180), ['#ffffff', '#e6eef7', '#d8e4f0'], { ang: -1.3, len: 60, lw: 7 }); });
const summer = () => art('summer16', 960, H, g => { pen(g, rect(0, 0, 960, H), ['#fde3a7', '#fbd48a', '#fff0c9', '#f9cf9a'], { ang: .08, len: 180, lw: 11 }); for (let i = 0; i < 6; i++) bush(g, i * 190, 900, 120, 70, i + 60, LIMES); pen(g, rect(0, 900, 960, 180), ['#d3c45f', '#c2b552', '#e0d583'], { ang: -1.3, len: 44, lw: 6 }); });
function scarf(x, y, s) { at(x, y, s, () => { line([[-96, -158], [96, -158]], 38, KK); line([[-96, -158], [96, -158]], 26, RED); line([[50, -150], [74, -70]], 34, KK); line([[50, -150], [74, -70]], 22, RED); }); }
scene('t1', t => {
  boil(t); const co = K('t1', /cold/, 0, .1), lc = K('t1', /cloud/, 0, .5), ho = K('t1', /hot/, 0, .65), no = K('t1', /nothing/, 0, .85), wh = K('t1', /why/, 0, .97);
  const a1 = T('a1'), wa = K('a1', /warm/, 0, .2), cd = K('a1', /cold/, 0, .7), a2 = T('a2'), cn = K('a2', /condens/, 0, .15), mc = K('a2', /mini/, 0, .45), iv = K('a2', /invisible/, 0, .9);
  ctx.drawImage(winter(), 0, 0); ctx.drawImage(summer(), 960, 0); sunny(1810, 130, 66, t, 'happy');
  for (let i = 0; i < 14; i++) { const x = (i * 71 + Math.sin(t + i) * 30) % 940 + 10, y = (t * 70 + i * 97) % 1080; raw(() => circ(x, y, 6, WHITE)); }
  /* breath from the winter Pepper's mouth */
  const MX = 600, MY = 760, breathe = (t - co) % 2.6;
  panda(480, 1000, 1.05, t, { mood: t > mc - .2 ? 'grin' : 'happy', look: 1, arms: [.5, .5] }); scarf(480, 1000, 1.05);
  if (t > lc - .7 && t < a1) { const u = clamp(breathe / 1.6); A(Math.sin(PI * u), () => cloudC(MX + 60 + u * 120, MY - 60 - u * 60, .25 + u * .25, t, {})); }
  if (t > a1 - .1) { for (let i = 0; i < 6; i++) { const u = ((t - a1) * .5 + i / 6) % 1, x = MX + u * 260, y = MY - u * 160 + Math.sin(u * 8 + i) * 16, c = mv(t, cn - .3, .8); if (c < 1) ghost(x, y, .26, (1 - c) * Math.sin(PI * u)); else droplet(x, y, 12, Math.sin(PI * u)); } if (t > mc - .3) cloudC(MX + 210, MY - 180, .42 * pop(t, mc - .3), t, { face: 1, mood: 'grin' }); }
  if (t > wa - .1 && t < cn) tag('warm, wet breath', 480, 260, t, wa, { bg: '#e07b00', size: 50 });
  if (t > cd - .1) thermo(110, 820, 340, lerp(.7, .2, mv(t, cd - .1, .6)), '#4a8fe0');
  if (t > mc - .1) tag('mini cloud!', 480, 260, t, mc, { bg: PUR, size: 56 });
  /* summer Pepper: breath stays invisible */
  panda(1440, 1000, 1.05, t, { mood: t > iv - .3 ? 'grin' : 'happy', look: -1, sweat: true, arms: [.5, .5] });
  if (t > a2 + .5) for (let i = 0; i < 5; i++) { const u = ((t - a2) * .5 + i / 5) % 1; ghost(1320 - u * 240, 760 - u * 150 + Math.sin(u * 8 + i) * 14, .26, .2 * Math.sin(PI * u)); }
  if (t > no - .1 && t < a2) tag('nothing', 1440, 520, t, no, { bg: '#d9822b', size: 50 });
  if (t > iv - .1) tag('stays invisible', 1440, 520, t, iv, { bg: '#5aa9dc', size: 50 });
  line([[960, -10], [960, 1090]], 16, KK);
  tag('cold winter', 400, 110, t, co, { bg: '#5f7388', size: 56 }); if (t > ho - .1) tag('hot summer', 1340, 110, t, ho, { bg: '#d9822b', size: 56 });
  if (t > wh - .1 && t < a1) tag('Why?', 960, 270, t, wh, { bg: RED, size: 72 });
  countdown(t, 'pause', 960, 520, 105); check(760, 430, 1.3, t, mc + .2); confetti(t, iv, 70);
});
sfx(K('t1', /cold/, 0, .1), 'pop'); sfx(K('t1', /cloud/, 0, .5), 'whoosh'); sfx(K('t1', /hot/, 0, .65), 'pop'); sfx(K('t1', /why/, 0, .97), 'ding'); sfx(K('a1', /warm/, 0, .2), 'pop'); sfx(K('a2', /mini/, 0, .45), 'sparkle'); sfx(K('a2', /invisible/, 0, .9), 'chime');

/* ---------- 9: callback, no cloud pillows ---------- */
scene('end', t => {
  boil(t); put(meadow()); const ri = K('end', /rises/, 0, .35), co = K('end', /cools/, 0, .45), cn = K('end', /condens/, 0, .6), so = K('end', /sorry/, 0, .75), np = K('end', /pillows/, 0, .97);
  sunny(190, 150, 70, t, 'grin');
  cloudC(720, 290, 1.05, t, { face: 1, mood: t > so ? 'grin' : 'happy' });
  const jump = t > so - .6 && t < np ? Math.abs(Math.sin((t - so + .6) * 4)) * 80 : 0, my = 1010 - jump, wet = t > so;
  maple(1060, my, 1.02, t, { mood: t > np - .2 ? 'grin' : wet ? 'sad' : 'happy', look: -1, arms: t < np - .2 ? [.5, 2.5] : [1.4, 1.4] });
  if (t < np - .2) { const a = [1150, my - 470], b = [880, 420 - jump * .6]; line([a, b], 22, KK); line([a, b], 11, '#e0b36a'); circ(b[0] - 40, b[1] - 30, 62, '#ffffff55', KK, 9); }
  if (wet) for (let i = 0; i < 6; i++) { const u = ((t - so) * 1.1 + i / 6) % 1; tear(960 + (i * 47) % 220, lerp(420, my - 300, u), .2); }
  panda(1500, 1010, 1.02, t, { mood: 'grin', look: -1, arms: t > np - .5 ? [1.4, 1.4] : [.5, .5] });
  if (t > np - .5) { const k = mv(t, np - .5, .8); cloudC(lerp(1500, 1275, k), lerp(900, 935, k), .42 * pop(t, np - .5), t, { col: '#fff7ef' }); tag('cloud pillow!', 1340, 560, t, np + .3, { bg: PINK, size: 52 }); }
  [['rises', ri, '#e07b00'], ['cools', co, '#4a8fe0'], ['condenses on specks', cn, AQD]].forEach(([s, t0, c], i) => { if (t > t0 - .1) tag(s, 1520, 110 + i * 115, t, t0, { bg: c, size: 50 }); });
  confetti(t, np + .3, 80);
});
sfx(K('end', /rises/, 0, .35), 'click'); sfx(K('end', /cools/, 0, .45), 'click'); sfx(K('end', /condens/, 0, .6), 'click'); sfx(K('end', /sorry/, 0, .75), 'boing'); sfx(K('end', /pillows/, 0, .97), 'sparkle');
start();
