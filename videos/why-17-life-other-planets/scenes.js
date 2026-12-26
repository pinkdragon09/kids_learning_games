/* Can life exist on other planets? Pepper the panda, Maple the red panda and Tardy the water bear. Look and characters: tools/crayon-kit.js */
const NUM = (w, d) => new RegExp('^(' + w + '|' + d + ')\\.?$');

/* ---------- scenery and props ---------- */
const nightArt = () => art('night17', W, H, g => {
  pen(g, rect(0, 0, W, H), ['#2a2f6b', '#1f2457', '#3a3a80', '#2c2560'], { ang: .1, len: 200, lw: 12, d: 1.8, base: .9 });
  pen(g, [[0, 870], [420, 810], [900, 845], [1400, 800], [1920, 850], [1920, 1080], [0, 1080]], ['#2f6b4a', '#255a3d', '#3c7d52', '#4a8a5a'], { ang: -1.3, len: 44, lw: 6, d: 1.8, base: .85 });
});
const spaceArt = () => art('space17', W, H, g => pen(g, rect(0, 0, W, H), ['#241f52', '#1b1840', '#332a6b', '#2a2058'], { ang: .1, len: 200, lw: 12, d: 1.8, base: .92 }));
function stars17(t, ymax = H, n = 80) { raw(() => { for (let i = 0; i < n; i++) { const x = rnd(i) * W, y = rnd(i + 300) * ymax, r = 2 + rnd(i + 600) * 4; A(.45 + .55 * Math.abs(Math.sin(t * 1.7 + i)), () => circ(x, y, r, '#fff7d6')); } }); }
function twinkle(x, y, r, t, col = '#fff3b0') { glow(x, y, r * 4, col, .6 + .3 * Math.sin(t * 5)); raw(() => { const k = 1 + .2 * Math.sin(t * 6); poly([[x, y - r * 2 * k], [x + r * .4, y - r * .4], [x + r * 2 * k, y], [x + r * .4, y + r * .4], [x, y + r * 2 * k], [x - r * .4, y + r * .4], [x - r * 2 * k, y], [x - r * .4, y - r * .4]], col); }); }
function telescope(x, y, s, ang = -2.6) { at(x, y, s, () => { for (const [a, b] of [[-110, 210], [110, 210], [10, 225]]) { line([[0, 0], [a, b]], 22, KK); line([[0, 0], [a, b]], 11, '#c99a6b'); }
  at(0, 0, 1, () => { box(-170, -36, 340, 72, 22, PUR, KK, 9); box(-200, -50, 52, 100, 14, '#f2c14e', KK, 8); raw(() => ell(-203, 0, 10, 38, '#bfe6fb', KK, 5)); box(150, -22, 60, 44, 10, '#5a3d8a', KK, 7); }, ang + PI); circ(0, 0, 18, '#f2c14e', KK, 6); }); }
function planet(x, y, r, col, o = {}) {
  if (r < 8) return;
  sq(x, y, r, r, 2, col, KK, o.lw || 8);
  if (o.bands || o.spots) { ctx.save(); ctx.beginPath(); ctx.arc(x, y, r - 5, 0, TAU); ctx.clip(); (o.bands || []).forEach(([dy, h, c]) => box(x - r, y + dy * r, 2 * r, h * r, 0, c)); (o.spots || []).forEach(([dx, dy, rx, ry, c]) => sq(x + dx * r, y + dy * r, rx * r, ry * r, 2, c)); ctx.restore(); sq(x, y, r, r, 2, null, KK, o.lw || 8); }
  if (o.face) at(x, y, r / 110, () => { eyes(o.t || 0, 34, -10, o.face, o.i || 3); for (const q of [-1, 1]) A(.55, () => ell(q * 58, 20, 14, 9, PINK)); at(0, 24, 1, () => snout2(o.face)); });
}
const VENUS = (x, y, r, o = {}) => planet(x, y, r, '#f0c46a', { bands: [[-.5, .25, '#f6d993'], [.15, .2, '#e2a94f']], ...o });
const EARTH = (x, y, r, o = {}) => planet(x, y, r, '#4a90d9', { spots: [[-.35, -.25, .38, .3, GR], [.35, .3, .32, .42, '#79b043'], [0, -.85, .5, .2, WHITE]], ...o });
const MARS = (x, y, r, o = {}) => planet(x, y, r, '#d4623a', { spots: [[0, -.88, .45, .2, WHITE], [-.3, .2, .25, .18, '#a9452a'], [.35, -.1, .18, .14, '#a9452a']], ...o });
const MOON = (x, y, r, o = {}) => planet(x, y, r, '#b8b4bd', { spots: [[-.35, -.3, .2, .2, '#9a96a2'], [.3, .25, .26, .24, '#9a96a2'], [.4, -.4, .12, .12, '#9a96a2'], [-.2, .45, .14, .12, '#9a96a2']], ...o });
const JUP = (x, y, r) => planet(x, y, r, '#e8c39a', { bands: [[-.75, .16, '#c98a5a'], [-.38, .2, '#f1dcc0'], [-.05, .18, '#b9744a'], [.32, .2, '#f1dcc0'], [.62, .16, '#c98a5a']], spots: [[.35, .1, .2, .12, '#c4513a']] });
function saturn(x, y, r) { const ring = () => { ell(x, y, r * 2, r * .55, null, KK, 26, -.18); ell(x, y, r * 2, r * .55, null, '#e8cf8f', 14, -.18); };
  ctx.save(); ctx.beginPath(); ctx.rect(x - 3 * r, y - 2 * r, 6 * r, 2 * r); ctx.clip(); ring(); ctx.restore();
  planet(x, y, r, '#efd59a', { bands: [[-.4, .2, '#d9b46c'], [.2, .2, '#f6e4b8']] });
  ctx.save(); ctx.beginPath(); ctx.rect(x - 3 * r, y, 6 * r, 2 * r); ctx.clip(); ring(); ctx.restore(); }
/* icy moon: cracked ice; o.cut opens a wedge to show the ocean, o.warm glows the ocean */
function icyMoon(x, y, r, t, o = {}) {
  if (r < 8) return;
  at(x, y, 1, () => { if (o.sx) ctx.scale(o.sx, 1 / o.sx);
    sq(0, 0, r, r, 2, '#e3f1fa', KK, 9);
    ctx.save(); ctx.beginPath(); ctx.arc(0, 0, r - 5, 0, TAU); ctx.clip(); raw(() => { for (let i = 0; i < 7; i++) { const a = rnd(i + 40) * TAU, b = a + .8 + rnd(i + 50); curve([[Math.cos(a) * r, Math.sin(a) * r], [Math.cos(a + .4) * r * .3, Math.sin(b) * r * .4], [Math.cos(b) * r, Math.sin(b) * r]], 5, '#b5654a'); } }); ctx.restore();
    const c = clamp(o.cut || 0); if (c > 0) { const a0 = -PI / 2, a1 = a0 + c * PI * .6; const sec = rr => { ctx.beginPath(); ctx.moveTo(0, 0); ctx.arc(0, 0, rr, a0, a1); ctx.closePath(); };
      sec(r - 2); fs('#f6fbff'); sec(r * .82); fs(AQ); if (o.warm) A(o.warm, () => { sec(r * .82); fs('#ffb35c'); }); sec(r * .5); fs('#8a6a55');
      for (let i = 0; i < 4; i++) { const a = a0 + c * PI * .6 * (i + .5) / 4; raw(() => curve([[Math.cos(a - .05) * r * .62, Math.sin(a - .05) * r * .62], [Math.cos(a) * r * .68, Math.sin(a) * r * .68], [Math.cos(a + .05) * r * .74, Math.sin(a + .05) * r * .74]], 4, WHITE)); }
      sec(r); fs(null, KK, 8); }
  });
}
function jets(x, y, t, a = 1) { if (a <= 0) return; raw(() => { for (let i = 0; i < 22; i++) { const u = (t * .7 + i / 22) % 1, sp = (rnd(i) - .5) * 1.1; A(a * (1 - u), () => circ(x + Math.sin(sp) * 260 * u, y - Math.cos(sp) * 300 * u, 5 + 7 * (1 - u), '#bfe6fb')); } }); }
function ring17(cx, cy, r0, r1, col, a) { A(a, () => raw(() => { ctx.beginPath(); ctx.arc(cx, cy, r1, 0, TAU); ctx.arc(cx, cy, r0, 0, TAU, true); ctx.fillStyle = col; ctx.fill(); })); }
/* Tardy the water bear: centred at 0,0, facing left, about 480 wide at s = 1 */
function tardy(x, y, s, t, o = {}) {
  const BD = '#ecc9a2', BD2 = '#dcae82', mood = o.mood || 'happy';
  at(x, y + Math.sin(t * 3) * 4, s, () => { if (o.flip) ctx.scale(-1, 1);
    for (let i = 0; i < 4; i++) { const lx = -150 + i * 105, w = Math.sin(t * 7 + i * 1.7) * .25; at(lx, 70, 1, () => { sq(0, 30, 32, 46, 2.2, BD2, KK, 8); raw(() => { for (const c of [-14, 0, 14]) line([[c, 70], [c - 6, 92]], 6, KK); }); }, w); }
    sq(10, 0, 215, 112, 2.3, BD, KK, 10);
    raw(() => { for (const cx of [-60, 40, 140]) curve([[cx, -100], [cx + 14, 0], [cx, 100]], 5, BD2); });
    sq(-185, -12, 96, 88, 2.4, BD, KK, 10);
    sq(-275, 2, 24, 20, 2, '#d99c78', KK, 6); raw(() => ell(-281, 2, 8, 9, '#5a2a2a'));
    at(-190, 0, 1, () => { eyes(t, 30, -38, mood, o.i ?? 5, -1); if (mood === 'grin') raw(() => { ctx.beginPath(); ctx.arc(0, 14, 20, .25, PI - .25); fs(null, KK, 6); }); });
    for (const q of [-1, 1]) A(.6, () => ell(-185 + q * 52, 4, 15, 9, PINK));
  });
}
function rocket(x, y, s, t, o = {}) {
  at(x, y + Math.sin(t * 2) * 8, s, () => {
    const f = .7 + .3 * Math.sin(t * 23);
    poly([[-262, 40], [-262 - 150 * f, 85], [-262, 130]], OG, '#d6333f', 6); poly([[-262, 62], [-262 - 80 * f, 85], [-262, 108]], '#ffe066');
    panda(-120, 70, .55, t, { mood: o.pm || 'happy', look: 1, arms: o.pa || [.5, .5] }); maple(118, 70, .55, t, { mood: o.mm || 'happy', look: 1, arms: o.ma || [.5, .5] });
    poly([[-262, -10], [-340, -80], [-312, 40]], RED, KK, 9); poly([[-262, 170], [-345, 235], [-300, 120]], RED, KK, 9);
    box(-265, -12, 530, 185, 40, '#d9a066', KK, 10); poly([[262, -12], [420, 80], [262, 173]], RED, KK, 10);
    raw(() => { for (const [sx, sy] of [[-170, 60], [-30, 110], [120, 55]]) txt('★', sx, sy, 48, '#fff3b0'); });
  });
}
function needIcon(kind, x, y, s, t) { at(x, y, s, () => {
  if (kind === 0) drip(0, 0, 1.3, t, { mood: 'grin', col: '#37c3e8' });
  else if (kind === 1) sunny(0, 0, 78, t, 'grin');
  else { for (const g of [0, 1, 2, 3]) { const a = g * PI / 2 + PI / 4, p = [Math.cos(a) * 120, Math.sin(a) * 120]; line([[0, 0], p], 16, KK); circ(p[0], p[1], 30, WHITE, KK, 7); } circ(0, 0, 70, '#4a4458', KK, 9); txt('C', 0, 6, 80, WHITE, { w: 900 }); }
}); }

/* ---------- 1: stargazing ---------- */
const DOT = [470, 230];
scene('hook', t => {
  boil(t); put(nightArt()); stars17(t, 760);
  const pp = K('hook', /pepper/, 0, .1), mp = K('hook', /^ma[pb]/, 0, .3), tel = K('hook', /telescope/, 0, .95), dot = K('h2', /dot/, 0, .2), liv = K('h2', /living/, 0, .4), pl = K('h2', /planets/, 0, .8), gs = K('h2', /guess/, 0, .97);
  const tk = pop(t, tel - .4); if (tk > 0) telescope(1030, 700, tk, -2.6);
  if (t > dot - .2) { twinkle(...DOT, 16 * pop(t, dot - .2), t); seg([884, 612], DOT, pr(t, dot, .5), 6, '#fff3b099', [18, 16]); }
  maple(1190, 975, .85, t, { mood: t > dot ? (t > pl ? 'think' : 'wow') : 'happy', look: -1, arms: t > mp && t < mp + 1.6 ? [.5, 2.5 + Math.sin(t * 9) * .3] : [.5, .5] });
  panda(1610, 995, 1, t, { mood: t > liv ? 'wow' : 'grin', look: -1, arms: t < pp + 1.8 && t > pp ? [2.5 + Math.sin(t * 9) * .3, .5] : t > liv ? [1.6, 1.6] : [.5, .5] });
  if (t < T('h2')) { tag('Pepper', 1610, 520, t, pp, { bg: '#332c3d', size: 56 }); if (t > mp - .1) tag('Maple', 1190, 575, t, mp, { bg: RB, size: 56 }); }
  if (t > liv - .1) tag('Anybody out there?', 820, 110, t, liv, { bg: PUR, size: 64 });
  if (t > pl - .1) tag('life?', 470, 400, t, pl, { bg: GRD, size: 64, rot: -.05 });
  if (t > gs - .4) tag('Take a guess!', 1560, 400, t, gs - .3, { bg: RED, size: 58 });
});
sfx(K('hook', /pepper/, 0, .1), 'pop'); sfx(K('hook', /^ma[pb]/, 0, .3), 'pop'); sfx(K('hook', /telescope/, 0, .95) - .4, 'whoosh'); sfx(K('h2', /dot/, 0, .2), 'sparkle'); sfx(K('h2', /living/, 0, .4), 'ding'); sfx(K('h2', /planets/, 0, .8), 'pop');

/* ---------- 2: what life needs ---------- */
scene('c1', t => {
  boil(t); put(paper('needs17', ['#fde9c4', '#fbd9a5', '#fff3dc', '#fce0c8']));
  const th = K('c1', NUM('three', 3), 0, .9), wa = K('c2', /water/, 0, .12), en = K('c2', /energy/, 0, .35), su = K('c2', /sunlight/, 0, .5), ing = K('c2', /ingredients/, 0, .8), ca = K('c2', /carbon/, 0, .95);
  tag('What does life need?', 700, 110, t, T('c1') + .2, { bg: PUR, size: 66 });
  if (t > th - .1 && t < wa) say('3', 700, 520, t, th, 300, RED, { w: 900, halo: WHITE });
  [[wa, 0, 'liquid water', AQD], [en, 1, 'energy', '#e07b00'], [ing, 2, 'ingredients', '#4a4458']].forEach(([t0, k, s, c], i) => { const x = 250 + i * 450, z = pop(t, t0 - .15); if (z > 0) { circ(x, 510, 170 * z, WHITE, KK, 9); needIcon(k, x, 510, z, t); tag(s, x, 760, t, t0, { bg: c, size: 54 }); } });
  if (t > su - .1) tag('sunlight', 700, 860, t, su, { bg: '#f5a31f', size: 44 }); if (t > ca - .1) tag('carbon', 1150, 860, t, ca, { bg: '#4a4458', size: 44 });
  panda(1660, 1010, 1.15, t, { mood: t > ca ? 'grin' : 'happy', look: -1, arms: t > th - .2 && t < wa ? [.5, 2.5] : [.5, .5] });
});
sfx(K('c1', NUM('three', 3), 0, .9), 'pop'); [[/water/, .12], [/energy/, .35], [/ingredients/, .8]].forEach(([r, f]) => sfx(K('c2', r, 0, f), 'ding'));

/* ---------- 3: Tardy the water bear ---------- */
const moss17 = () => art('moss17', W, H, g => { pen(g, rect(0, 0, W, H), ['#e6f2d0', '#d6eabd', '#f1f7e2', '#cfe3b4'], { ang: -.75, len: 150, lw: 10, base: .5 }); for (let i = 0; i < 9; i++) bush(g, i * 230, 1060, 170, 90, i + 120, i % 2 ? GREENS : LIMES); });
scene('c3', t => {
  boil(t); put(moss17());
  const nm = K('c3', /tardy/, 0, .1), tg = K('c3', /grade|tardig/, 0, .3), wb = K('c3', /bear/, 0, .5), se = K('c3', /sesame/, 0, .75), tou = K('c3', /tough/, 0, .95);
  const co = K('c4', /cold/, 0, .15), he = K('c4', /heat/, 0, .3), sp = K('c4', /space/, 0, .45), ba = K('c4', /babies/, 0, .7), lq = K('c4', /liquid/, 0, .9);
  /* magnifier */
  const cx = 720, cy = 500, R0 = 360, k = pop(t, T('c3') + .1);
  at(cx, cy, k, () => { line([[250, 270], [420, 440]], 62, KK); line([[250, 270], [420, 440]], 44, '#b5622a');
    ctx.save(); ctx.beginPath(); ctx.arc(0, 0, R0, 0, TAU); ctx.fillStyle = '#eaf6e0'; ctx.fill(); ctx.clip();
    for (let i = 0; i < 7; i++) { const a = i / 7 * TAU; raw(() => curve([[Math.cos(a) * 420, Math.sin(a) * 420], [Math.cos(a + .3) * 300, Math.sin(a + .3) * 300], [Math.cos(a + .5) * 380, Math.sin(a + .5) * 380]], 30, '#9cc77a')); }
    tardy(20, 30, 1.15 * pop(t, nm - .3), t, { mood: t > ba && t < lq ? 'think' : t > tou || (t > nm && t < tg) ? 'grin' : 'happy' });
    ctx.restore(); circ(0, 0, R0, null, KK, 34); circ(0, 0, R0, null, '#f2c14e', 18); });
  if (t > nm - .1 && t < co) tag('Tardy', cx, 900, t, nm, { bg: '#b5622a', size: 62 });
  if (t > tg - .1 && t < co) tag('tardigrade', cx, 90, t, tg, { bg: PUR, size: 64 });
  if (t > wb - .1 && t < co) tag('water bear', 1420, 140, t, wb, { bg: AQD, size: 56 });
  /* smaller than a sesame seed */
  if (t > se - .2 && t < co - .1) { const z = pop(t, se - .2); at(1330, 300, z, () => { sq(0, 0, 120, 70, 2, '#f3e3bd', KK, 8, .2); raw(() => line([[-80, 0], [80, 30]], 4, '#d6c18f')); }); tardy(1505, 350, .11 * z, t, { mood: 'grin' }); tag('smaller than a sesame seed', 1390, 450, t, se, { bg: '#b5622a', size: 40 }); }
  if (t > tou - .1 && t < co) tag('super tough!', 1330, 590, t, tou, { bg: RED, size: 56, rot: -.04 });
  /* survives... */
  [[co, 'freezing cold', '#5aa9dc', 0], [he, 'scorching heat', '#e0483b', 1], [sp, 'outer space', '#4a3d8a', 2]].forEach(([t0, s, c, i]) => { if (t < t0 - .1) return; const y = 180 + i * 190; at(1290, y, pop(t, t0 - .1), () => { circ(0, 0, 62, c, KK, 8); raw(() => { if (i === 0) for (let j = 0; j < 3; j++) { const a = j * PI / 3; line([[Math.cos(a) * -36, Math.sin(a) * -36], [Math.cos(a) * 36, Math.sin(a) * 36]], 9, WHITE); } else if (i === 1) { ctx.beginPath(); ctx.moveTo(0, -38); ctx.quadraticCurveTo(34, 0, 0, 36); ctx.quadraticCurveTo(-34, 0, 0, -38); fs('#ffd43b'); } else for (const [a, b] of [[-20, -18], [18, -6], [-6, 22]]) txt('★', a, b, 30, '#fff3b0'); }); }); tag(s, 1520, y, t, t0, { bg: c, size: 44 }); check(1720, y, .7, t, t0 + .3); });
  if (t > ba - .1) { const z = pop(t, ba - .1); at(cx, 860, z, () => { drip(0, 0, .7, t, { mood: 'grin', col: '#37c3e8' }); }); }
  if (t > lq - .1) tag('needs liquid water', cx, 990, t, lq, { bg: AQD, size: 56 });
  maple(1680, 1010, 1, t, { mood: t > co && t < ba ? 'wow' : t > lq ? 'grin' : 'happy', look: -1, arms: t > sp && t < ba ? [2.5, 2.5] : [.5, .5] });
});
sfx(K('c3', /tardy/, 0, .1), 'pop'); sfx(K('c3', /grade|tardig/, 0, .3), 'ding'); sfx(K('c3', /sesame/, 0, .75), 'pop'); sfx(K('c3', /tough/, 0, .95), 'boing');
[[/cold/, .15], [/heat/, .3], [/space/, .45]].forEach(([r, f]) => sfx(K('c4', r, 0, f), 'click')); sfx(K('c4', /liquid/, 0, .9), 'chime');

/* ---------- 4: the Goldilocks zone ---------- */
const SX = 110, SY = 540, PV = 470, PE = 715, PM = 1010;
scene('c5', t => {
  boil(t); put(spaceArt()); stars17(t);
  const cl = K('c5', /close/, 0, .35), bo = K('c5', /boils/, 0, .55), fa = K('c5', /far/, 0, .7), fr = K('c5', /freezes/, 0, .85);
  const hz = K('c6', /habitable/, 0, .2), gz = K('c6', /goldi/, 0, .45), jr = K('c6', /right/, 0, .9);
  const ve = K('c7', /venus/, 0, .05), ov = K('c7', /oven/, 0, .3), ma = K('c7', /mars/, 0, .4), fz = K('c7', /frozen/, 0, .7), ea = K('c7', /earth/, 0, .85), ri = K('c7', /right/, 0, .97);
  /* zones */
  const zk = pr(t, cl - .3, .6); ring17(SX, SY, 160, 470, '#ff6b4a', .28 * zk); ring17(SX, SY, 800, 1900, '#7fbfe6', .22 * pr(t, fa - .3, .6));
  const gk = pr(t, hz - .2, .6); ring17(SX, SY, 470, 800, '#6fdc6a', (.25 + .12 * Math.sin(t * 4) * pr(t, hz, .5)) * gk);
  if (gk > 0) { raw(() => { for (const r of [470, 800]) { ctx.beginPath(); ctx.arc(SX, SY, r, 0, TAU); ctx.setLineDash([22, 18]); ctx.strokeStyle = '#9ff59a'; ctx.lineWidth = 6; A(gk, () => ctx.stroke()); ctx.setLineDash([]); } }); }
  for (const r of [PV - SX, PE - SX, PM - SX]) raw(() => { ctx.beginPath(); ctx.arc(SX, SY, r, 0, TAU); A(.25, () => { ctx.strokeStyle = WHITE; ctx.lineWidth = 3; ctx.stroke(); }); });
  sunny(SX, SY, 150, t, t > bo && t < hz ? 'wow' : 'happy');
  /* too close, too far */
  if (t > cl - .2 && t < hz - .1) { const z = pop(t, cl - .2), b = pr(t, bo - .1, .8); A(1 - b, () => drip(400, 290, .55 * z, t, { mood: 'wow', col: '#37c3e8' })); if (b > 0) { for (let i = 0; i < 3; i++) vapor(370 + i * 30, 290 - b * 120 - i * 20, .35, (1 - b * .7) * (1 - pr(t, ve - .6, .4))); A(1 - pr(t, hz - .4, .3), () => tag('boils away', 400, 140, t, bo, { bg: '#e0483b', size: 46 })); } }
  if (t > fa - .2 && t < hz - .1) { const z = pop(t, fa - .2), f = pr(t, fr - .1, .5); drip(1240, 300, .6 * z, t, { mood: f > .5 ? 'sad' : 'happy', col: f > .5 ? '#d6f0ff' : '#37c3e8' }); if (f > 0) { A(f, () => box(1175, 225, 130, 150, 22, '#ffffff55', '#bfe6fb', 8)); A(1 - pr(t, hz - .4, .3), () => tag('freezes solid', 1240, 140, t, fr, { bg: '#5aa9dc', size: 46 })); } }
  if (t > hz - .1 && t < jr - .1) { tag('habitable zone', 640, 140, t, hz, { bg: '#2f9e44', size: 54 }); } if (t > gz - .1) tag('Goldilocks zone', 640, 960, t, gz, { bg: '#2f9e44', size: 56 });
  if (t > jr - .1 && t < ve - .1) tag('just right!', 640, 140, t, jr, { bg: GRD, size: 54, rot: -.03 });
  /* Venus, Earth, Mars */
  const pk = pop(t, ve - .4); if (pk > 0) { VENUS(PV, SY, 74 * pk, { face: t > ov ? 'sad' : 'happy', t, i: 1 }); EARTH(PE, SY, 80 * pop(t, ea - .3), { face: 'grin', t, i: 2 }); MARS(PM, SY, 58 * pop(t, ma - .3), { face: t > fz ? 'sad' : 'happy', t, i: 3 }); }
  if (t > ve) { tag('Venus', PV, 665, t, ve + .1, { bg: '#c98a2a', size: 40 }); if (t > ov - .1) { tag('too hot!', PV, 340, t, ov, { bg: '#e0483b', size: 46 }); for (let i = 0; i < 3; i++) wisp(PV - 40 + i * 28, 455, t, 1); } }
  if (t > ma - .2) { tag('Mars', PM, 665, t, ma, { bg: '#a9452a', size: 40 }); if (t > fz - .1) tag('too cold!', PM, 385, t, fz, { bg: '#5aa9dc', size: 46 }); }
  if (t > ea - .2) { tag('Earth', PE, 385, t, ea, { bg: AQD, size: 44 }); check(PE + 95, 455, .8, t, ri); }
  rocket(1560, 600, .78, t, { pm: t > ea ? 'grin' : t > fr && t < hz ? 'wow' : 'happy', mm: t > ve && t < ea ? 'think' : t > ea ? 'grin' : 'happy', ma: t > ri ? [2.5, 2.5] : [.5, .5] });
});
sfx(K('c5', /boils/, 0, .55), 'whoosh'); sfx(K('c5', /freezes/, 0, .85), 'click'); sfx(K('c6', /habitable/, 0, .2), 'chime'); sfx(K('c6', /goldi/, 0, .45), 'ding'); sfx(K('c7', /venus/, 0, .05), 'pop'); sfx(K('c7', /mars/, 0, .4), 'pop'); sfx(K('c7', /earth/, 0, .85), 'pop'); sfx(K('c7', /right/, 0, .97), 'sparkle');

/* ---------- 5: icy moons ---------- */
scene('c8', t => {
  boil(t); put(spaceArt()); stars17(t);
  const wt = K('c8', /wait/, 0, .1), ic = K('c8', /icy/, 0, .4), oc = K('c8', /oceans/, 0, .65), ice = K('c8', /^ice\.?$/, 0, .95);
  const x1 = T('x1'), ju = K('x1', /jupiter/, 0, .15), eu = K('x1', /^eu|^you|rop/, 0, .35), sa = K('x1', /saturn/, 0, .45), en = K('x1', /cel|lad/, 0, .6), je = K('x1', /jets/, 0, .85);
  const sqz = K('x2', /squeeze/, 0, .3), st = K('x2', /stretch/, 0, .45), wm = K('x2', /warm/, 0, .75), lq = K('x2', /liquid/, 0, .95);
  const mk = mv(t, x1 - .2, 1.1), mx = lerp(960, 700, mk), my = lerp(540, 600, mk), mr = lerp(330, 170, mk), cut = lerp(pr(t, oc - .4, .8), 1, mk);
  const jk = pop(t, ju - .3); if (jk > 0) JUP(lerp(-200, 220, jk), 600, 300);
  const wob = t > sqz - .2 ? 1 + .12 * Math.sin((t - sqz) * 5) * pr(t, sqz - .2, .4) : 1;
  icyMoon(mx, my, mr * pop(t, ic - .3), t, { cut, sx: wob, warm: pr(t, wm - .2, .6) * (.55 + .2 * Math.sin(t * 4)) });
  if (t < x1 - .1) { if (t > oc - .1) { arrow([1420, 470], [mx + 150, my - 130], pr(t, oc, .4), 10, WHITE, 30); tag('ocean', 1500, 430, t, oc, { bg: AQD, size: 56 }); } if (t > ice - .1) { arrow([1420, 250], [mx + 90, my - 300], pr(t, ice, .4), 10, WHITE, 30); tag('ice shell', 1520, 220, t, ice, { bg: '#5aa9dc', size: 56 }); } if (t > ic - .1) tag('icy moons', 960, 960, t, ic, { bg: PUR, size: 60 }); }
  if (t > ju - .1) tag('Jupiter', 220, 220, t, ju, { bg: '#b9744a', size: 50 });
  if (t > eu - .1) tag('Europa', mx, my + mr + 70, t, eu, { bg: '#5aa9dc', size: 50 });
  const sk = pop(t, sa - .3); if (sk > 0) at(1420, 300, sk, () => saturn(0, 0, 120));
  if (t > sa - .1) tag('Saturn', 1420, 90, t, sa, { bg: '#c9a04a', size: 46 });
  const ek = pop(t, en - .3); if (ek > 0) { jets(1650, 610, t, pr(t, je - .2, .5)); icyMoon(1650, 700, 100 * ek, t, {}); tag('Enceladus', 1650, 860, t, en, { bg: '#5aa9dc', size: 50 }); }
  if (t > je - .1 && t < T('x2') + 1) tag('jets of water!', 1360, 520, t, je, { bg: AQD, size: 46, rot: -.04 });
  if (t > sqz - .2) { const a = .85 + .15 * Math.sin((t - sqz) * 5); for (const q of [-1, 1]) arrow([mx + q * (mr + 120), my], [mx + q * (mr + 30), my], a * pr(t, sqz - .2, .4), 14, '#ffb35c', 40); for (const q of [-1, 1]) A(pr(t, st - .2, .4), () => arrow([mx, my + q * (mr + 30)], [mx, my + q * (mr + 110)], a, 14, '#ffb35c', 40)); tag('squeeze and stretch', 960, 110, t, sqz, { bg: '#e07b00', size: 52 }); }
  if (t > lq - .1) tag('stays liquid!', 700, 960, t, lq, { bg: AQD, size: 54 });
  rocket(lerp(1600, 1080, mk), lerp(870, 900, mk), .5, t, { pm: t > oc ? 'wow' : 'happy', mm: t > je - .2 ? 'grin' : 'happy', ma: t > je && t < T('x2') ? [2.5, 2.5] : [.5, .5] });
});
sfx(K('c8', /wait/, 0, .1), 'boing'); sfx(K('c8', /icy/, 0, .4), 'pop'); sfx(K('c8', /oceans/, 0, .65), 'whoosh'); sfx(K('x1', /jupiter/, 0, .15) - .3, 'whoosh'); sfx(K('x1', /saturn/, 0, .45), 'pop'); sfx(K('x1', /cel|lad/, 0, .6), 'pop'); sfx(K('x1', /jets/, 0, .85), 'sparkle'); sfx(K('x2', /squeeze/, 0, .3), 'boing'); sfx(K('x2', /liquid/, 0, .95), 'chime');

/* ---------- 6: the recipe ---------- */
scene('k1', t => {
  boil(t); put(paper('recap17', ['#e7e0fb', '#d9cff5', '#f1ecfd', '#dcd6f2']));
  const kk = [[/water/, .15], [/energy/, .3], [/ingredients/, .45], [/^gol/, .7], [/icy/, .9]].map(([r, f]) => K('k1', r, 0, f));
  [['liquid water', AQD, 0], ['energy', '#e07b00', 1], ['ingredients', '#4a4458', 2]].forEach(([s, c, i]) => { const x = 230 + i * 330, z = pop(t, kk[i] - .15); if (z > 0) { circ(x, 400, 135 * z, WHITE, KK, 9); needIcon(i, x, 400, .78 * z, t); tag(s, x, 610, t, kk[i], { bg: c, size: 46 }); } });
  if (t > kk[2] + .2) txt('Look here:', 560, 760, 60, KK, { w: 900 });
  if (t > kk[3] - .2) { const z = pop(t, kk[3] - .2); at(330, 900, z, () => { ring17(-150, 0, 80, 150, '#6fdc6a', .5); sunny(-150, 0, 45, t, 'happy'); EARTH(-35, 0, 24); }); tag('Goldilocks zone', 330, 1015, t, kk[3], { bg: '#2f9e44', size: 40 }); }
  if (t > kk[4] - .2) { icyMoon(800, 890, 90 * pop(t, kk[4] - .2), t, { cut: 1 }); tag('under icy moons', 800, 1015, t, kk[4], { bg: '#5aa9dc', size: 40 }); }
  panda(1360, 1010, 1.05, t, { mood: 'grin', look: -1, arms: t > kk[4] ? [2.5, 2.5] : [.5, .5] }); maple(1700, 1010, 1.05, t, { mood: t > kk[2] ? 'grin' : 'happy', look: -1, arms: t > kk[3] ? [2.5, 2.5] : [.5, .5] });
});
[[/water/, .15], [/energy/, .3], [/ingredients/, .45], [/^gol/, .7], [/icy/, .9]].forEach(([r, f]) => sfx(K('k1', r, 0, f), 'click'));

/* ---------- 7: the Goldilocks trap ---------- */
scene('n1', t => {
  boil(t); put(spaceArt()); stars17(t);
  const gz = K('n1', /goldi/, 0, .6), lf = K('n1', /life/, 0, .8), cf = K('n1', /careful/, 0, .97), mo = K('n2', /moon/, 0, .15), na = K('n2', /air/, 0, .6), lq = K('n2', /liquid/, 0, .9), n3 = T('n3'), th = K('n3', /thousands/, 0, .2), ea = K('n3', /earth/, 0, .8), ny = K('n3', /yet/, 0, .97);
  const out = mv(t, n3 - .3, .6);
  A(1 - out, () => {
    ring17(SX - 100, SY, 470, 800, '#6fdc6a', .3 + .1 * Math.sin(t * 4)); sunny(SX - 100, SY, 140, t, 'happy');
    EARTH(PE - 100, SY + 60, 60, { face: 'happy', t, i: 2 });
    const mk = mv(t, mo - .3, .9), mx = lerp(PE - 20, 1040, mk), my = lerp(SY - 40, 500, mk), mr = lerp(22, 190, mk); MOON(mx, my, mr, mk > .5 ? { face: t > na ? 'sad' : 'happy', t, i: 4 } : {});
    if (t > gz - .1 && t < mo) tag('Goldilocks zone', 520, 140, t, gz, { bg: '#2f9e44', size: 54 });
    if (t > lf - .1 && t < mo) { tag('must have life?', 760, 860, t, lf, { bg: PUR, size: 56 }); cross(1010, 860, 1, t, cf); }
    if (t > mo - .1) tag('our Moon', 1040, 250, t, mo, { bg: '#6d6a78', size: 52 });
    if (t > na - .1) { tag('no air', 1040, 760, t, na, { bg: '#e0483b', size: 52 }); const u = ((t - na) * .5) % 1; drip(1250 + u * 60, 420 - u * 160, .4, t, { mood: 'wow', col: '#37c3e8' }); A(1 - u, () => vapor(1290 + u * 120, 330 - u * 230, .4, .8)); }
    if (t > lq - .1) { tag("water can't stay liquid", 1040, 880, t, lq, { bg: AQD, size: 44 }); cross(1290, 560, 1, t, lq + .2); }
  });
  if (out > 0) A(out, () => {
    for (let i = 0; i < 26; i++) { const x = 120 + rnd(i + 900) * 1250, y = 120 + rnd(i + 950) * 620, z = pop(t, th - .4 + i * .04), c = ['#d4623a', '#f0c46a', '#7fbfe6', '#b8b4bd', '#c98a5a', '#9b7fd1'][i % 6]; if (z > 0) { twinkle(x - 46, y - 30, 4, t + i); planet(x, y, (14 + rnd(i + 990) * 22) * z, c, { lw: 5 }); } }
    if (t > th - .1) tag('thousands of planets', 700, 860, t, th, { bg: PUR, size: 56 });
    if (t > ea - .3) { EARTH(1460, 420, 110 * pop(t, ea - .3), { face: 'grin', t, i: 2 }); at(1580, 300, pop(t, ea), () => { ctx.beginPath(); ctx.moveTo(0, 30); ctx.bezierCurveTo(-60, -10, -30, -55, 0, -22); ctx.bezierCurveTo(30, -55, 60, -10, 0, 30); ctx.closePath(); fs(PINK, KK, 6); }); tag('life: only Earth', 1460, 600, t, ea, { bg: GRD, size: 48 }); }
    if (t > ny - .2) tag('Not yet!', 1460, 140, t, ny - .1, { bg: RED, size: 64, rot: -.05 });
  });
  rocket(1640, lerp(940, 890, out), .55, t, { pm: t > cf && t < n3 ? 'wow' : t > ny ? 'grin' : 'happy', mm: t > lf && t < na ? 'think' : t > na && t < n3 ? 'sad' : t > ea ? 'grin' : 'happy', ma: t > ny ? [2.5, 2.5] : [.5, .5] });
});
sfx(K('n1', /goldi/, 0, .6), 'pop'); sfx(K('n1', /careful/, 0, .97), 'buzz'); sfx(K('n2', /moon/, 0, .15), 'whoosh'); sfx(K('n2', /air/, 0, .6), 'boing'); sfx(K('n2', /liquid/, 0, .9), 'buzz'); sfx(K('n3', /thousands/, 0, .2), 'sparkle'); sfx(K('n3', /earth/, 0, .8), 'pop'); sfx(K('n3', /yet/, 0, .97), 'ding');

/* ---------- 8: your turn, three worlds ---------- */
function lava(x, y, r, t) { if (r < 8) return; glow(x, y, r * 1.9, '#ff7a2a', .5 + .15 * Math.sin(t * 5)); planet(x, y, r, '#c43a1f', {}); ctx.save(); ctx.beginPath(); ctx.arc(x, y, r - 6, 0, TAU); ctx.clip(); raw(() => { for (let i = 0; i < 6; i++) { const a = rnd(i + 70) * TAU; curve([[x + Math.cos(a) * r, y + Math.sin(a) * r], [x + Math.cos(a + .5) * r * .3, y + Math.sin(a + .9) * r * .3], [x + Math.cos(a + 2) * r, y + Math.sin(a + 2) * r]], 9, '#ffcf3d'); } }); ctx.restore(); sq(x, y, r, r, 2, null, KK, 8); }
scene('t1', t => {
  boil(t); put(spaceArt()); stars17(t);
  const be = K('t1', /best/, 0, .3), w1 = K('t1', NUM('one', 1), 0, .55), na = K('t1', /air/, 0, .97), w2 = K('t2', NUM('two', 2), 0, .05), oc = K('t2', /ocean/, 0, .4), w3 = K('t2', NUM('three', 3), 0, .6), gl = K('t2', /glow/, 0, .97);
  const a1 = T('a1'), ar = K('a1', /air/, 0, .2), hot = K('a1', /hot/, 0, .95), wa = K('a2', /water/, 0, .15), en = K('a2', /energy/, 0, .35), wn = K('a2', /wins/, 0, .97);
  const X = [330, 960, 1590], Y = 450, R = 190;
  for (const x of [640, 1280]) line([[x, 60], [x, 1020]], 8, '#ffffff33', [20, 18]);
  const z1 = pop(t, w1 - .3), z2 = pop(t, w2 - .3), z3 = pop(t, w3 - .3);
  if (z1 > 0) { ring17(X[0] - 330, Y, 230, 420, '#6fdc6a', .25 * z1); MOON(X[0], Y, R * z1, { face: t > ar ? 'sad' : 'happy', t, i: 1 }); tag('1', X[0], 140, t, w1, { bg: '#6d6a78', size: 70 }); }
  if (z2 > 0) { icyMoon(X[1], Y, R * z2, t, { cut: pr(t, oc - .4, .8) }); tag('2', X[1], 140, t, w2, { bg: '#5aa9dc', size: 70 }); }
  if (z3 > 0) { lava(X[2], Y, R * z3, t); tag('3', X[2], 140, t, w3, { bg: '#c43a1f', size: 70 }); }
  if (t > na - .1) tag('Goldilocks, no air', X[0], 720, t, na, { bg: '#6d6a78', size: 40 });
  if (t > oc - .1) tag('ocean under ice', X[1], 720, t, oc, { bg: '#5aa9dc', size: 40 });
  if (t > gl - .1) tag('rocks glow', X[2], 720, t, gl, { bg: '#c43a1f', size: 40 });
  if (t > be - .1 && t < a1) tag('Best place for life?', 960, 60, t, be, { bg: PUR, size: 52 });
  countdown(t, 'pause', 960, 900, 100);
  cross(X[0] + 150, Y + 150, 1.1, t, ar + .3); if (t > ar) tag("can't stay liquid", X[0], 840, t, ar + .4, { bg: '#e0483b', size: 38 });
  cross(X[2] + 150, Y + 150, 1.1, t, hot); if (t > hot) tag('too hot!', X[2], 840, t, hot + .1, { bg: '#e0483b', size: 42 });
  if (t > wa - .1) { tag('water + energy', X[1], 840, t, wa, { bg: AQD, size: 42 }); }
  check(X[1] + 150, Y + 150, 1.3, t, wn); confetti(t, wn, 90);
  if (t > en - .1) { const a = .85 + .15 * Math.sin(t * 6); for (const q of [-1, 1]) arrow([X[1] + q * (R + 100), Y], [X[1] + q * (R + 25), Y], a, 12, '#ffb35c', 34); }
});
sfx(K('t1', /best/, 0, .3), 'ding'); sfx(K('t1', NUM('one', 1), 0, .55), 'pop'); sfx(K('t2', NUM('two', 2), 0, .05), 'pop'); sfx(K('t2', NUM('three', 3), 0, .6), 'pop'); sfx(K('a1', /air/, 0, .2) + .3, 'buzz'); sfx(K('a1', /hot/, 0, .95), 'buzz'); sfx(K('a2', /wins/, 0, .97), 'sparkle');

/* ---------- 9: callback, keep looking up ---------- */
scene('end', t => {
  boil(t); put(nightArt()); stars17(t, 760);
  const my = K('end', /maybe/, 0, .15), wa = K('end', /water/, 0, .45), en = K('end', /energy/, 0, .55), ig = K('end', /ingredients/, 0, .65), ch = K('end', /chance/, 0, .8), lu = K('end', /looking/, 0, .92);
  twinkle(...DOT, 16, t); for (const [x, y, i] of [[260, 420, 1], [700, 160, 2], [1300, 200, 3]]) twinkle(x, y, 9, t + i, '#d8f0ff');
  { const u = ((t - lu) * .6); if (u > 0 && u < 1) { const p = [lerp(200, 1400, u), lerp(120, 380, u)]; A(1 - u, () => { line([[p[0] - 220, p[1] - 48], p], 10, '#fff3b0'); twinkle(p[0], p[1], 8, t); }); } }
  telescope(1030, 700, 1, -2.6);
  maple(1190, 975, .85, t, { mood: t > ch ? 'grin' : 'happy', look: -1, arms: [.5, .5] });
  panda(1610, 995, 1, t, { mood: t > my ? 'grin' : 'happy', look: -1, arms: t > lu ? [2.5 + Math.sin(t * 8) * .2, 2.5 - Math.sin(t * 8) * .2] : [.5, .5] });
  if (t > my - .1) tag('Maybe!', 470, 360, t, my, { bg: GRD, size: 66, rot: -.05 });
  [['liquid water', wa, AQD], ['energy', en, '#e07b00'], ['ingredients', ig, '#4a4458']].forEach(([s, t0, c], i) => { if (t > t0 - .1) tag(s, 250 + i * 300, 480, t, t0, { bg: c, size: 44 }); });
  if (t > lu - .1) tag('Keep looking up!', 760, 960, t, lu, { bg: PUR, size: 66 });
  confetti(t, lu + .3, 90);
});
sfx(K('end', /maybe/, 0, .15), 'ding'); [[/water/, .45], [/energy/, .55], [/ingredients/, .65]].forEach(([r, f]) => sfx(K('end', r, 0, f), 'click')); sfx(K('end', /looking/, 0, .92), 'sparkle');
start();
