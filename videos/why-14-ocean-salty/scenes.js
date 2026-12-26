/* Why is the ocean salty, but rivers aren't? Pepper the panda, Maple the red panda and Drip the raindrop. Look and characters: tools/crayon-kit.js */
const SEAS = ['#3f8fc9', '#2f6fb0', '#63b6d6', '#4a78bd'], SANDS = ['#f3d9a4', '#e9c98a', '#f7e6bf', '#dcb877'], ROCKS = ['#9a91a8', '#857c96', '#b3abc0', '#6f6782'], RIVS = ['#8fd3ec', '#6fc0e6', '#b6e4f3', '#7fb9e8'];
const SALT = '#ffffff';

/* ---------- helpers ---------- */
function ribbon(p, w0, w1) { const Lf = [], Rt = []; p.forEach((q, i) => { const a = p[Math.max(0, i - 1)], b = p[Math.min(p.length - 1, i + 1)], g = Math.atan2(b[1] - a[1], b[0] - a[0]), w = lerp(w0, w1, i / (p.length - 1)); Lf.push([q[0] - Math.sin(g) * w, q[1] + Math.cos(g) * w]); Rt.push([q[0] + Math.sin(g) * w, q[1] - Math.cos(g) * w]); }); return Lf.concat(Rt.reverse()); }
/* a salt crystal: a little white cube */
function salt(x, y, s, r = 0) { at(x, y, s, () => { poly([[0, -30], [30, -15], [0, 0], [-30, -15]], SALT, KK, 5); poly([[-30, -15], [0, 0], [0, 34], [-30, 19]], '#dfe8f0', KK, 5); poly([[30, -15], [0, 0], [0, 34], [30, 19]], '#c5d3e0', KK, 5); }, r); }
/* tiny salt specks dissolved in water (no outline) */
function specks(x0, y0, w, h, n, sd = 1, clip) { raw(() => { for (let i = 0; i < n; i++) { const x = x0 + rnd(i * 3.1 + sd) * w, y = y0 + rnd(i * 7.7 + sd * 2) * h; if (clip && !clip(x, y)) continue; ctx.save(); ctx.translate(x, y); ctx.rotate(rnd(i + sd) * 2); ctx.fillStyle = WHITE; ctx.strokeStyle = '#6c8aa8'; ctx.lineWidth = 2; ctx.fillRect(-6, -6, 12, 12); ctx.strokeRect(-6, -6, 12, 12); ctx.restore(); } }); }
/* painted fish: bold orange and black */
function fish(x, y, s, t, col = OG, flip = 0) { at(x, y, s, () => { if (flip) ctx.scale(-1, 1); const w = Math.sin(t * 6 + x) * .25; at(-70, 0, 1, () => poly([[0, 0], [-60, -42], [-48, 0], [-60, 42]], col, KK, 6), w); ell(0, 0, 80, 46, col, KK, 7); for (const q of [-18, 16]) { ctx.beginPath(); ctx.moveTo(q, -44); ctx.quadraticCurveTo(q + 16, 0, q, 44); fs(null, KK, 12); } poly([[0, -44], [20, -70], [40, -40]], col, KK, 5); raw(() => { circ(44, -8, 11, WHITE, KK, 4); circ(47, -8, 5, KK); }); }); }
/* Maple's or Pepper's hand position, for holding things */
function hand(x, y, s, a, q, mp = 1) { const h = reach(a, mp ? 70 : 74), p = [q * (mp ? 68 : 74), mp ? -142 : -148]; return [x + (p[0] + q * h[0]) * s, y + (p[1] + h[1]) * s]; }
function cup(x, y, s, r, full = 1) { at(x, y, s, () => { poly([[-34, -50], [34, -50], [24, 40], [-24, 40]], '#f6f1e6', KK, 6); if (full) poly([[-30, -36], [30, -36], [26, -10], [-26, -10]], AQ); line([[-26, 0], [26, 0]], 6, PINK); }, r); }
function boat(x, y, s) { at(x, y, s, () => { poly([[-230, -40], [230, -40], [170, 50], [-170, 50]], '#c0703a', KK, 9); line([[-210, -16], [210, -16]], 8, '#8f4a2a'); }); }
function bleh(x, y, t, t0) { const k = pop(t, t0); if (k > 0) at(x, y, k, () => { for (const q of [-1, 0, 1]) curve([[q * 40, 0], [q * 40 + 14, -24], [q * 40 - 6, -46], [q * 40 + 10, -70]], 9, '#6aa84f'); }); }
function vent(x, y, s, t, a) { at(x, y, s, () => { poly([[-70, 0], [-46, -230], [-30, -260], [30, -260], [46, -230], [70, 0]], '#4b4453', KK, 8); for (let i = 0; i < 6; i++) { const u = (t * .35 + i / 6) % 1; A(a * (1 - u), () => circ(Math.sin(u * 7 + i) * 26 * u, -280 - u * 380, 30 + u * 60, '#3c3542')); } }); }

/* ---------- scenery ---------- */
const RIV0 = [[1700, 600], [1560, 640], [1420, 625], [1290, 680], [1150, 670], [1010, 640]];
const beach = () => art('beach', W, H, g => {
  pen(g, rect(0, 0, W, 640), BLUES, { ang: .12, len: 190, lw: 9 });
  for (const [x, y, s] of [[420, 170, 1], [1300, 120, 2]]) pen(g, blob(x, y, 180, 52, s + 40), ['#ffffff', '#f7e3ec', '#ece2f5'], { smooth: 1, ang: .1, len: 70, lw: 7 });
  pen(g, [[900, 640], [1150, 470], [1420, 560], [1700, 430], [1920, 520], [1920, 700], [900, 700]], GREENS, { smooth: 1, ang: -.8, len: 60, lw: 7 });
  pen(g, rect(0, 600, W, 480), SANDS, { ang: -.3, len: 70, lw: 6, d: 1.7 });
  pen(g, ribbon(RIV0, 18, 46), RIVS, { smooth: 1, ang: .05, len: 60, lw: 6, d: 2 });
  pen(g, [[0, 600], [1060, 600], [990, 720], [780, 870], [580, 1000], [450, 1080], [0, 1080]], SEAS, { ang: .03, len: 130, lw: 8, d: 2 });
  for (let i = 0; i < 6; i++) { g.strokeStyle = '#ffffff'; g.globalAlpha = .7; g.lineWidth = 6; g.beginPath(); const y = 650 + i * 70, x = 120 + (i % 3) * 230; g.moveTo(x, y); g.quadraticCurveTo(x + 40, y - 18, x + 80, y); g.quadraticCurveTo(x + 120, y + 18, x + 160, y); g.stroke(); } g.globalAlpha = 1;
  for (const [x, y] of [[1120, 960], [1780, 1050], [880, 1040]]) pen(g, blob(x, y, 26, 18, x, 9), ['#f2a7b5', '#f7c6cf'], { smooth: 1, len: 16, lw: 4, edge: '#b86a78', ew: 3 });
});
const SL = [[700, 215], [860, 330], [1000, 430], [1150, 545], [1260, 625]];
const mountain = () => art('mountain', W, H, g => {
  pen(g, rect(0, 0, W, H), BLUES, { ang: .12, len: 190, lw: 9 });
  pen(g, [[0, 1080], [0, 700], [380, 330], [620, 160], [860, 330], [1150, 545], [1460, 760], [1700, 900], [1920, 960], [1920, 1080]], ROCKS, { ang: -.9, len: 90, lw: 8, d: 1.8 });
  pen(g, [[520, 255], [620, 160], [740, 245], [690, 280], [640, 250], [590, 290]], ['#ffffff', '#eef3fb', '#dfe8f5'], { ang: -.4, len: 40, lw: 6 });
  pen(g, [[1300, 1080], [1500, 905], [1760, 960], [1920, 980], [1920, 1080]], LIMES, { smooth: 1, ang: -1.3, len: 44, lw: 6 });
  { const r = rng(5); for (let i = 0; i < 14; i++) { const x = 180 + r() * 1100, y = 600 + r() * 420; pen(g, blob(x, y, 40 + r() * 40, 28 + r() * 20, i + 9, 9), ['#a49bb5', '#8b82a0', '#c3bccd'], { smooth: 1, len: 28, lw: 4, edge: '#5d566d', ew: 4 }); } }
  grass(g, 1380, 1920, 990, 140, 3);
});
const RV = [[230, 300], [380, 420], [330, 560], [520, 680], [800, 650], [1000, 780], [1260, 840], [1520, 930]];
const valley = () => art('valley', W, H, g => {
  pen(g, rect(0, 0, W, 420), BLUES, { ang: .12, len: 190, lw: 9 });
  pen(g, [[0, 420], [60, 260], [230, 110], [420, 300], [560, 420]], ROCKS, { ang: -.9, len: 70, lw: 7 });
  pen(g, [[170, 165], [230, 110], [300, 175], [250, 200]], ['#ffffff', '#eef3fb'], { len: 30, lw: 5 });
  pen(g, [[0, 400], [400, 330], [800, 380], [1300, 330], [1920, 380], [1920, 1080], [0, 1080]], LIMES.concat(GREENS.slice(0, 2)), { smooth: 0, ang: -1.2, len: 50, lw: 6, d: 1.7 });
  for (let i = 0; i < 7; i++) bush(g, 650 + i * 190, 360 + (i % 2) * 20, 110, 60, i + 30, i % 2 ? GREENS : LIMES);
  pen(g, ribbon(RV, 16, 70), RIVS, { smooth: 1, ang: .1, len: 60, lw: 6, d: 2 });
  pen(g, [[1360, 1080], [1440, 950], [1600, 860], [1920, 790], [1920, 1080]], SEAS, { smooth: 1, ang: .03, len: 120, lw: 8, d: 2 });
  grass(g, 0, 1300, 1040, 160, 9);
});
const seasky = () => art('seasky', W, H, g => {
  pen(g, rect(0, 0, W, 600), BLUES, { ang: .12, len: 190, lw: 9 });
  pen(g, [[1420, 600], [1560, 420], [1690, 330], [1800, 400], [1920, 360], [1920, 600]], ROCKS, { ang: -.9, len: 60, lw: 6 });
  pen(g, [[1650, 365], [1690, 330], [1730, 360]], ['#ffffff'], { len: 20, lw: 5 });
  pen(g, ribbon([[1700, 400], [1650, 480], [1560, 540], [1470, 600]], 8, 22), RIVS, { smooth: 1, len: 30, lw: 5 });
  pen(g, rect(0, 590, W, 490), SEAS, { ang: .03, len: 140, lw: 9, d: 2.1 });
});
const deep = () => art('deep', W, H, g => {
  pen(g, rect(0, 0, W, H), ['#1f5c96', '#17477c', '#2a6fa8', '#1d5288'], { ang: 1.45, len: 160, lw: 10, d: 1.6, base: .7 });
  pen(g, [[0, 1080], [0, 900], [160, 860], [300, 640], [420, 560], [520, 600], [640, 830], [900, 900], [1400, 880], [1920, 920], [1920, 1080]], ['#5b4c5f', '#4a3e52', '#6c5a68', '#3d3346'], { smooth: 0, ang: -.6, len: 60, lw: 7, d: 1.8 });
  for (let i = 0; i < 9; i++) { const x = 760 + i * 130; pen(g, rect(x, 840 - (i % 3) * 30, 14, 70 + (i % 3) * 30), ['#3f8a4a', '#2f7046', '#7fae3c'], { ang: 1.5, len: 30, lw: 5 }); }
});
const glassBg = () => paper('glasses', ['#e6f2fb', '#d5e9f7', '#f0f7fc', '#dbe6f4']);
const estuary = () => art('estuary', W, H, g => {
  pen(g, rect(0, 0, W, H), SEAS, { ang: .05, len: 140, lw: 9, d: 2 });
  pen(g, [[820, 0], [1100, 0], [1180, 260], [1400, 480], [1920, 560], [1920, 0]], GREENS, { ang: -.9, len: 60, lw: 7 });
  pen(g, [[0, 0], [820, 0], [760, 260], [520, 480], [0, 560]], GREENS, { ang: -.9, len: 60, lw: 7 });
  pen(g, [[820, 0], [1100, 0], [1180, 260], [1400, 480], [1920, 560], [1920, 620], [0, 620], [0, 560], [520, 480], [760, 260]], RIVS, { ang: .05, len: 80, lw: 7, base: .55 });
  for (const [x, y] of [[300, 300], [1600, 320], [180, 150], [1750, 150]]) bush(g, x, y, 90, 60, x, LIMES);
});
const lakes = () => art('lakes', W, H, g => {
  pen(g, rect(0, 0, W, 300), BLUES, { ang: .12, len: 190, lw: 9 });
  pen(g, rect(0, 280, W, 800), LIMES.concat(GREENS.slice(0, 2)), { ang: -1.25, len: 48, lw: 6, d: 1.7 });
  pen(g, ribbon([[480, 280], [470, 380], [490, 470]], 22, 26), RIVS, { smooth: 1, len: 40, lw: 6 });
  pen(g, ribbon([[490, 800], [470, 920], [500, 1080]], 26, 30), RIVS, { smooth: 1, len: 40, lw: 6 });
  pen(g, ribbon([[1440, 280], [1430, 380], [1450, 470]], 22, 26), RIVS, { smooth: 1, len: 40, lw: 6 });
  pen(g, blob(480, 640, 330, 190, 4, 16, .16), SEAS, { smooth: 1, ang: .03, len: 100, lw: 7, d: 2 });
  pen(g, blob(1440, 640, 330, 190, 6, 16, .16), SEAS, { smooth: 1, ang: .03, len: 100, lw: 7, d: 2 });
  grass(g, 0, W, 1030, 200, 4);
});

/* ---------- 1: the beach ---------- */
const MX = 1250, MY = 1010, PX = 1640;
scene('hook', t => {
  boil(t); put(beach()); const pp = K('hook', /pepper/, 0, .1), mp = K('hook', /^maple/, 0, .22), be = K('hook', /beach/, 0, .45), gu = K('hook', /gulp/, 0, .78), bl = K('hook', /bleh/, 0, .97);
  const sa = K('h2', /salty/, 0, .08), rv = K('h2', /river/, 0, .3), fr = K('h2', /fresh/, 0, .5), wh = K('h2', /where/, 0, .7), gs = K('h2', /guess/, 0, .97);
  const yuck = t > bl - .15 && t < fr - .2, arm = t > be && t < bl ? 2.2 : t > bl ? lerp(2.2, .5, mv(t, sa + .4, .5)) : .5;
  maple(MX, MY, .95, t, { mood: yuck ? 'sad' : t > fr ? (t > wh ? 'think' : 'wow') : 'happy', look: -1, arms: [arm, .5] });
  if (t > be - .2) { const hp = hand(MX, MY - 6, .95, arm, -1), tilt = t > gu - .3 && t < bl ? -1.1 : -.15; cup(hp[0], hp[1] - 30, .95 * pop(t, be - .2), tilt, t < bl); }
  if (yuck) bleh(MX - 40, MY - 450, t, bl - .1);
  panda(PX, MY, .95, t, { mood: yuck ? 'grin' : t > wh ? 'think' : 'happy', look: -1, arms: t > rv && t < wh ? [1.6, .5] : [.5, .5] });
  /* fresh water in the river */
  if (t > rv - .2) { for (let i = 0; i < 4; i++) { const u = (t * .25 + i / 4) % 1, p = pathAt(RIV0, u); A(Math.sin(PI * u), () => tear(p[0], p[1] - 4, .16)); } }
  if (t < mp + 1.6) tag('Pepper', PX, 520, t, pp, { bg: '#332c3d', size: 56 });
  if (t > mp - .2 && t < bl - .2) tag('Maple', MX, 540, t, mp, { bg: RB, size: 56 });
  if (t > bl - .15 && t < rv) tag('Bleh!', 900, 330, t, bl, { bg: '#4f8f2a', size: 90, rot: -.06 });
  if (t > sa - .1 && t < gs) tag('salty!', 560, 470, t, sa, { bg: '#4a78bd', size: 72, rot: -.04 });
  if (t > fr - .15) { tag('fresh?', 1500, 380, t, fr, { bg: '#2c9bb8', size: 64, rot: .05 }); }
  if (t > wh - .1) tag('Where does the salt come from?', 960, 100, t, wh, { bg: RED, size: 62 });
  if (t > gs - .4) tag('Take a guess!', 560, 880, t, gs - .3, { bg: PUR, size: 60 });
});
sfx(K('hook', /pepper/, 0, .1), 'pop'); sfx(K('hook', /^maple/, 0, .22), 'pop'); sfx(K('hook', /gulp/, 0, .78), 'whoosh'); sfx(K('hook', /bleh/, 0, .97), 'boing'); sfx(K('h2', /fresh/, 0, .5), 'sparkle'); sfx(K('h2', /where/, 0, .7), 'ding');

/* ---------- 2: rain on the mountain ---------- */
scene('c1', t => {
  boil(t); put(mountain()); const nm = K('c1', /drip/, 0, .3), fa = K('c1', /falls/, 0, .45), mt = K('c1', /mountain/, 0, .65), rk = K('c1', /rocky/, 0, .9);
  const so = K('c2', /sour/, 0, .15), le = K('c2', /lemon/, 0, .35), wr = K('c2', /wears/, 0, .62), sl = K('c2', /salt/, 0, .95), end = T('c3');
  /* rain */
  for (let i = 0; i < 22; i++) { const x = (i * 97) % 1900 + 10, u = (t * .9 + rnd(i)) % 1; A(.75, () => tear(x, -40 + u * 1150, .14)); }
  /* Drip falls, lands, then slides down with the salt */
  const land = [760, 200], fk = mv(t, fa - .3, Math.max(.6, mt - fa + .2)), sk = mv(t, wr + .2, Math.max(1, end - wr - .4));
  let p = fk < 1 ? mix([760, -120], land, fk) : land; if (sk > 0) p = pathAt(SL.map(q => [q[0], q[1] - 58]), sk);
  if (t > wr - .1) for (let i = 0; i < 7; i++) { const u = ((t - wr) * .7 + i / 7) % 1; A(1 - u, () => circ(770 + (rnd(i) - .5) * 80 + u * 30, 262 + u * 120, 6 + rnd(i + 3) * 6, '#6f6782')); }
  const ns = t < wr ? 0 : Math.min(3, Math.floor((t - wr) / .45) + 1);
  for (let i = 0; i < ns; i++) { const k = pop(t, wr + i * .45), q = [p[0] + [-70, 66, 0][i], p[1] + [40, 46, 84][i]]; salt(q[0], q[1], .55 * k, .2 * i); }
  drip(p[0], p[1], .8 * pop(t, nm - .5), t, { mood: t > rk - .2 && t < wr ? 'wow' : 'grin', col: '#37c3e8', arms: fk < 1 ? 2.4 : 1.3, look: 1 });
  maple(1540, 1040, .72, t, { mood: t > sl - .3 ? 'wow' : 'happy', look: -1 }); panda(1790, 1040, .72, t, { mood: t > so && t < wr ? 'think' : 'happy', look: -1 });
  if (t < fa + .5) tag('Drip', 760, 360, t, nm, { bg: AQD, size: 62 });
  if (t > rk - .1 && t < so) tag('rock', 330, 640, t, rk, { bg: '#5d566d', size: 60 });
  if (t > so - .1) { const k = pop(t, le - .2); at(240, 220, k, () => { ell(0, 0, 100, 100, '#ffe066', KK, 9); ell(0, 0, 78, 78, '#fff3a8'); for (let i = 0; i < 8; i++) line([[0, 0], [Math.cos(i * TAU / 8) * 72, Math.sin(i * TAU / 8) * 72]], 6, '#f2c94c'); }); tag('a tiny bit sour', 300, 80, t, so, { bg: '#d39b00', size: 52 }); }
  if (t > wr - .1) tag('wears away rock', 1180, 260, t, wr, { bg: '#5d566d', size: 54 });
  if (t > sl - .15) tag('salt!', p[0] + 160, p[1] - 90, t, sl, { bg: '#4a78bd', size: 58 });
});
sfx(K('c1', /drip/, 0, .3), 'boing'); sfx(K('c1', /mountain/, 0, .65), 'pop'); sfx(K('c2', /lemon/, 0, .35), 'pop'); sfx(K('c2', /wears/, 0, .62), 'click'); sfx(K('c2', /salt/, 0, .95), 'sparkle');

/* ---------- 3: down the river, into the sea ---------- */
scene('c3', t => {
  boil(t); put(valley()); const ri = K('c3', /river/, 0, .25), ca = K('c3', /carries/, 0, .45), li = K('c3', /little/, 0, .7), th = K('c3', /there/, 0, .97);
  const oc = K('c4', /ocean/, 0, .3), dr = K('c4', /drops/, 0, .5), mi = K('c4', /millions/, 0, .85), k1 = T('k1');
  const rk = mv(t, ri - .4, Math.max(1.5, dr - ri)), p = pathAt(RV, rk), sea = rk >= 1;
  /* salt building up in the sea */
  const n = t < dr ? 0 : Math.floor(lerp(4, t > mi ? 70 + (t - mi) * 30 : 24, pr(t, dr, 2)));
  specks(1440, 860, 480, 210, Math.min(n, 140), 3, (x, y) => y > 1080 - (x - 1360) * .9 && y > 790 + (1920 - x) * .2);
  const dk = pr(t, dr - .2, .8);
  for (let i = 0; i < 3; i++) { const q = dk > 0 ? [lerp(p[0] + [-50, 46, 0][i], 1560 + i * 90, dk), lerp(p[1] + [26, 30, 60][i], 990 + i * 18, dk)] : [p[0] + [-50, 46, 0][i], p[1] + [26, 30, 60][i]]; salt(q[0], q[1], .36 * (1 - .3 * dk), i * .4); }
  drip(p[0], p[1] - 40 - (sea ? 20 * Math.sin(t * 3) : 0), .5, t, { mood: 'grin', col: '#37c3e8', arms: 2.3 + Math.sin(t * 8) * .2 });
  maple(330, 1040, .72, t, { mood: t > li && t < oc ? 'think' : 'happy', look: 1 }); panda(590, 1040, .72, t, { mood: t > mi ? 'wow' : 'happy', look: 1, arms: t > th - .3 && t < oc ? [.5, 1.6] : [.5, .5] });
  if (t > ri - .1 && t < oc) tag('river', 900, 560, t, ri, { bg: '#2c9bb8', size: 58 });
  if (t > li - .1 && t < dr) { const z = pop(t, li - .1); at(1180, 600, z, () => { circ(0, 0, 120, '#e6f5fc', KK, 26); circ(0, 0, 120, null, '#f2c14e', 13); line([[85, 85], [150, 150]], 34, KK); line([[85, 85], [150, 150]], 20, '#b5622a'); }); if (z > .9) specks(1120, 560, 120, 90, 3, 8); tag('too little to taste', 1180, 410, t, li + .1, { bg: PUR, size: 50 }); }
  if (t > oc - .1) tag('ocean', 1700, 760, t, oc, { bg: AQD, size: 60 });
  if (t > mi - .15) tag('millions of years', 1200, 180, t, mi, { bg: RED, size: 62, rot: -.03 });
});
sfx(K('c3', /river/, 0, .25), 'whoosh'); sfx(K('c3', /little/, 0, .7), 'pop'); sfx(K('c4', /drops/, 0, .5), 'boing'); sfx(K('c4', /millions/, 0, .85), 'ding');

/* ---------- 4: the sun takes the water, not the salt ---------- */
const SALTP = [640, 860], CL = [560, 210];
scene('c5', t => {
  boil(t); put(seasky()); const su = K('c5', /sun/, 0, .2), ev = K('c5', /evap/, 0, .4), fl = K('c5', /floats/, 0, .6), ca = K('c5', /can/, 0, .85);
  const st = K('c6', /stays/, 0, .12), ra = K('c6', /rains|drips/, 0, .35), pu = K('c6', /picks/, 0, .55), br = K('c6', /brings/, 0, .75), ag = K('c6', /again/, 0, .9), end = T('c7');
  sunny(1180, 150, 85, t, t > su - .2 ? 'grin' : 'happy'); if (t > su - .1 && t < ra) for (let i = 0; i < 4; i++) { const u = (t * .8 + i / 4) % 1; A(Math.sin(PI * u), () => line([mix([1110, 230], [700, 600], u * .8), mix([1110, 230], [700, 600], u * .8 + .12)], 12, '#f5a31f')); }
  /* salt in the sea, more each trip */
  const trips = t < ag ? 0 : Math.floor((t - ag) / .7) + 1; specks(80, 640, 1340, 420, 18 + trips * 16 + (t > br ? 10 : 0), 11);
  /* the cloud */
  const ck = pop(t, fl), cx = lerp(CL[0], 1700, mv(t, st + .2, Math.max(.8, ra - st - .2)));
  if (ck > 0) raw(() => cloud(cx, CL[1] + 30 * (1 - ck), 1.3 * ck, '#f4f8ff', .95));
  /* Drip: in the sea, up as vapour, back as rain down the mountain river */
  const ek = mv(t, ev - .2, Math.max(.8, fl - ev + .9));
  salt(SALTP[0] + 40, SALTP[1] + 40, .7, -.2);
  if (t < ev - .2) drip(SALTP[0], SALTP[1] - 70 + Math.sin(t * 3) * 8, .75, t, { mood: 'grin', col: '#37c3e8', arms: 1.2 });
  else if (ek < 1) { const y = lerp(SALTP[1] - 70, CL[1] + 40, ek); vapor(SALTP[0] - 10 + Math.sin(ek * 9) * 20, y, lerp(.7, .5, ek), 1); at(SALTP[0] - 10 + Math.sin(ek * 9) * 20, y, lerp(.7, .5, ek), () => { eyes(t, 22, 14, 'happy', 4); at(0, 32, .8, () => snout2('grin')); }); }
  else if (t < ra - .2) drip(cx, CL[1] + 40, .42, t, { mood: 'grin', col: '#e6f5ff' });
  else { const rk2 = mv(t, ra - .2, Math.max(1.2, br - ra + .4)), path = [[1700, CL[1] + 70], [1700, 400], [1650, 470], [1560, 530], [1460, 610], [1250, 760], [SALTP[0] + 260, SALTP[1] - 60]], p = pathAt(path, rk2); drip(p[0], p[1] - 30, .55, t, { mood: 'grin', col: '#37c3e8' }); if (t > pu - .1) salt(p[0] + 40, p[1] + 20, .4 * pop(t, pu - .1), .3); }
  if (t > ag - .2) { const z = pop(t, ag - .2); A(z, () => { const rot = t * 1.6; for (let i = 0; i < 2; i++) at(330, 330, 1, () => { ctx.beginPath(); ctx.arc(0, 0, 130, rot + i * PI, rot + i * PI + 2.2); fs(null, PUR, 18); const a = rot + i * PI + 2.2; at(Math.cos(a) * 130, Math.sin(a) * 130, 1, () => poly([[0, 0], [-36, -20], [-36, 20]], PUR), a + PI / 2); }); }); }
  boat(1120, 790, .85); panda(1040, 760, .5, t, { mood: t > st && t < ra ? 'wow' : 'happy', look: -1 }); maple(1210, 760, .5, t, { mood: t > ca - .2 && t < ra ? 'think' : 'grin', look: -1, arms: t > ag ? [2.4, 2.4] : [.5, .5] });
  if (t > ev - .1 && t < st) tag('evaporates', 900, 480, t, ev, { bg: '#5aa9dc', size: 56 });
  if (t > st - .1) tag('salt stays!', SALTP[0] + 30, 1000, t, st, { bg: '#4a78bd', size: 58 });
  if (t > ag - .1) tag('again and again!', 330, 540, t, ag, { bg: PUR, size: 52 });
});
sfx(K('c5', /sun/, 0, .2), 'sparkle'); sfx(K('c5', /evap/, 0, .4), 'whoosh'); sfx(K('c6', /stays/, 0, .12), 'boing'); sfx(K('c6', /rains|drips/, 0, .35), 'pop'); sfx(K('c6', /again/, 0, .9), 'chime');

/* ---------- 5: vents and volcanoes on the sea floor ---------- */
scene('c7', t => {
  boil(t); put(deep()); const so = K('c7', /some/, 0, .1), ve = K('c7', /vents/, 0, .5), vo = K('c7', /volcan/, 0, .65), fl = K('c7', /floor/, 0, .95);
  /* volcano glow */
  const gk = pr(t, vo - .3, .5); glow(420, 560, 260, '#ff7a1a', .55 * gk); if (gk > 0) for (let i = 0; i < 5; i++) { const u = (t * .3 + i / 5) % 1; A(gk * (1 - u), () => circ(420 + Math.sin(u * 8 + i) * 30, 540 - u * 420, 18 + u * 30, '#8fa3b8')); }
  vent(1250, 880, 1, t, pr(t, ve - .4, .5));
  for (let i = 0; i < 8; i++) { const u = (t * .22 + i / 8) % 1, src = i % 2 ? [420, 540] : [1250, 620]; if ((i % 2 ? vo : ve) - .3 < t) salt(src[0] + Math.sin(u * 6 + i) * 60, src[1] - u * 520, .4, u * 3); }
  fish(lerp(-200, 2100, (t * .05) % 1), 300, .8, t, OG); fish(lerp(2100, -200, (t * .04 + .3) % 1), 470, .65, t, '#f2c14e', 1); fish(lerp(-200, 2100, (t * .06 + .6) % 1), 160, .55, t, OG);
  for (let i = 0; i < 12; i++) { const u = (t * .2 + rnd(i)) % 1; A(.5, () => circ(rnd(i + 2) * W, 1080 - u * 1100, 6 + rnd(i) * 6, null, '#cfe6f5', 3)); }
  if (t > ve - .1) tag('hot vents', 1250, 160, t, ve, { bg: '#4b4453', size: 64 });
  if (t > vo - .1) tag('volcanoes', 420, 120, t, vo, { bg: '#e0571f', size: 64 });
  if (t > fl - .1) tag('sea floor', 960, 990, t, fl, { bg: '#5b4c5f', size: 52 });
});
sfx(K('c7', /vents/, 0, .5), 'pop'); sfx(K('c7', /volcan/, 0, .65), 'boing'); sfx(K('c7', /floor/, 0, .95), 'click');

/* ---------- 6: the whole story ---------- */
scene('k1', t => {
  boil(t); put(valley()); const br = K('k1', /bring/, 0, .2), su = K('k1', /sun/, 0, .42), pi = K('k1', /piles/, 0, .68), ke = K('k1', /keeps/, 0, .95);
  sunny(1100, 150, 80, t, 'grin'); raw(() => cloud(560, 160, 1.1, '#f4f8ff', .95));
  for (let i = 0; i < 6; i++) { const u = (t * .35 + i / 6) % 1, p = pathAt(RV, u); salt(p[0], p[1] - 4, .28, u * 4); }
  if (t > su - .2) for (let i = 0; i < 4; i++) { const u = (t * .4 + i / 4) % 1; vapor(1620 + i * 60 - u * 300, 820 - u * 560, .35, Math.sin(PI * u) * pr(t, su - .2, .4)); }
  const pile = pr(t, pi - .3, 1.2); specks(1440, 860, 480, 210, 40 + pile * 100, 3, (x, y) => y > 1080 - (x - 1360) * .9 && y > 790 + (1920 - x) * .2);
  maple(330, 1040, .72, t, { mood: 'grin', look: 1, arms: t > ke - .2 ? [2.4, 2.4] : [.5, .5] }); panda(590, 1040, .72, t, { mood: t > pi ? 'grin' : 'happy', look: 1 });
  tag('rivers bring salt in', 820, 520, t, br, { bg: '#2c9bb8', size: 50 });
  if (t > su - .1) tag('sun takes water out', 1450, 330, t, su, { bg: '#e07b00', size: 50 });
  if (t > pi - .1) tag('salt piles up', 1640, 690, t, pi, { bg: '#4a78bd', size: 50 });
  if (t > ke - .1) tag('the ocean keeps it!', 1080, 1000, t, ke, { bg: AQD, size: 58, rot: -.03 });
});
[[/bring/, .2], [/sun/, .42], [/piles/, .68], [/keeps/, .95]].forEach(([r, f]) => sfx(K('k1', r, 0, f), 'click'));

/* ---------- 7: the no-salt trap ---------- */
function glass(x, y, lvl, col) { box(x - 150, y - 330, 300, 330, 26, '#ffffff66', KK, 10); box(x - 140, y - 330 * lvl, 280, 330 * lvl - 10, 20, col); line([[x - 110, y - 300], [x - 110, y - 60]], 10, '#ffffffaa'); }
scene('n1', t => {
  boil(t); put(glassBg()); const no = K('n1', /no/, 0, .45), cf = K('n1', /careful/, 0, .97), li = K('n2', /little/, 0, .2), ta = K('n2', /taste/, 0, .45), hu = K('n2', /hundred/, 0, .75), sa = K('n2', /saltier/, 0, .95);
  glass(520, 900, .8, '#9fd8f2'); glass(1100, 900, .8, '#4a8fd0');
  if (t > li - .1) specks(410, 670, 220, 200, 3, 5);
  const n = t > hu - .2 ? Math.floor(lerp(3, 160, pr(t, hu - .2, 1))) : 0; if (n) specks(985, 650, 230, 230, n, 7);
  tag('river', 520, 960, t, T('n1') + .2, { bg: '#2c9bb8', size: 54 }); tag('ocean', 1100, 960, t, T('n1') + .4, { bg: AQD, size: 54 });
  if (t > no - .1 && t < li) { tag('no salt?', 520, 470, t, no, { bg: '#5d566d', size: 60 }); cross(680, 560, 1, t, cf); }
  if (t > li - .1) tag('a little salt', 520, 470, t, li, { bg: '#2c9bb8', size: 54 });
  if (t > hu - .15) tag('100× saltier!', 1100, 470, t, hu, { bg: RED, size: 64, rot: -.04 });
  panda(1620, 1010, 1.05, t, { mood: t < cf ? 'happy' : t < li ? 'wow' : t > hu ? 'wow' : 'think', look: -1, arms: t > hu ? [2.4, .5] : [.5, .5] });
});
sfx(K('n1', /careful/, 0, .97), 'buzz'); sfx(K('n2', /little/, 0, .2), 'pop'); sfx(K('n2', /hundred/, 0, .75), 'ding');

/* ---------- 8: estuary ---------- */
scene('n3', t => {
  boil(t); put(estuary()); const me = K('n3', /meets/, 0, .2), es = K('n3', /estu/, 0, .35), mx = K('n3', /mix/, 0, .55), br = K('n3', /brack/, 0, .95);
  /* salt density rises toward the sea */
  for (let r = 0; r < 6; r++) specks(0, 560 + r * 90, W, 90, 4 + r * r * 3, r + 20, (x, y) => true);
  specks(880, 60, 160, 180, 1, 3); specks(780, 300, 360, 200, 6 * pr(t, mx - .3, .8), 4);
  for (let i = 0; i < 6; i++) { const u = (t * .3 + i / 6) % 1; A(Math.sin(PI * u), () => curve([[700 + i * 90 + Math.sin(u * 6) * 20, 320 + u * 300], [740 + i * 90, 360 + u * 300], [700 + i * 90, 400 + u * 300]], 8, WHITE)); }
  boat(1130, 760, .85); panda(1050, 730, .5, t, { mood: t > br - .3 ? 'think' : 'happy', look: -1 }); maple(1220, 730, .5, t, { mood: t > br - .3 ? 'grin' : 'happy', look: -1 });
  tag('fresh', 960, 120, t, T('n3') + .2, { bg: '#2c9bb8', size: 54 }); tag('salty', 360, 1000, t, me, { bg: AQD, size: 54 });
  if (t > es - .1) tag('estuary', 1480, 640, t, es, { bg: '#2f7046', size: 64 });
  if (t > br - .15) tag('brackish = a little salty', 960, 1000, t, br, { bg: PUR, size: 54 });
});
sfx(K('n3', /estu/, 0, .35), 'ding'); sfx(K('n3', /mix/, 0, .55), 'whoosh'); sfx(K('n3', /brack/, 0, .95), 'pop');

/* ---------- 9: your turn, two lakes ---------- */
scene('t1', t => {
  boil(t); put(lakes()); const l1 = K('t1', /one/, 0, .25), l2 = K('t1', /two/, 0, .7), no = K('t1', /way/, 0, .95), ev = K('t2', /evap/, 0, .4), wh = K('t2', /which/, 0, .8);
  const a1 = T('a1'), aw = K('a1', /away/, 0, .5), fr = K('a1', /fresh/, 0, .95), a2 = T('a2'), ke = K('a2', /keeps/, 0, .2), sa = K('a2', /saltier/, 0, .5), gs = K('a2', /great/, 0, .8);
  sunny(1760, 130, 70, t, 'happy');
  /* salt carried in and out */
  for (let i = 0; i < 4; i++) { const u = (t * .35 + i / 4) % 1; salt(480 + Math.sin(u * 5) * 10, lerp(270, 470, u), .26, u * 3); salt(1440 + Math.sin(u * 5) * 10, lerp(270, 470, u), .26, u * 3); salt(490 + Math.sin(u * 5) * 10, lerp(800, 1080, u), .26 * (t > a1 - .1 ? 1.2 : 1), u * 3); }
  specks(240, 540, 480, 200, 8, 2, (x, y) => ((x - 480) / 300) ** 2 + ((y - 640) / 170) ** 2 < 1);
  const n2 = t > a2 ? Math.floor(lerp(8, 170, pr(t, ke - .2, 1.5))) : 8; specks(1200, 470, 480, 340, n2, 9, (x, y) => ((x - 1440) / 300) ** 2 + ((y - 640) / 170) ** 2 < 1);
  if (t > sa - .2) A(pr(t, sa - .2, .8), () => sq(1440, 640, 330, 192, 2.1, null, '#f8fbff', 22));
  if (t > ev - .2) for (let i = 0; i < 4; i++) { const u = (t * .35 + i / 4) % 1; vapor(1300 + i * 90, 600 - u * 340, .32, Math.sin(PI * u)); }
  tag('lake 1', 480, 870, t, l1, { bg: '#2c9bb8', size: 54 }); if (t > l2 - .1) tag('lake 2', 1440, 870, t, l2, { bg: '#2c9bb8', size: 54 });
  if (t > l1 + .3) { arrow([600, 300], [530, 420], pr(t, l1 + .3, .4), 10, KK); tag('in', 650, 280, t, l1 + .3, { bg: '#5d566d', size: 40 }); arrow([600, 900], [560, 1010], pr(t, l1 + .8, .4), 10, KK); tag('out', 650, 960, t, l1 + .8, { bg: '#5d566d', size: 40 }); }
  if (t > no - .2) { tag('no way out', 1440, 1000, t, no, { bg: RED, size: 46 }); }
  if (t > wh - .1 && t < a1) tag('Which gets salty?', 960, 120, t, wh, { bg: RED, size: 66 });
  countdown(t, 'pause', 960, 640, 100);
  if (t > fr - .1) { tag('stays fresh', 480, 380, t, fr, { bg: '#2c9bb8', size: 54 }); }
  if (t > sa - .1) { tag('saltier and saltier!', 1440, 380, t, sa, { bg: RED, size: 54 }); check(1720, 520, 1.3, t, sa + .3); }
  if (t > gs - .1) tag('Great Salt Lake', 960, 120, t, gs, { bg: PUR, size: 60 });
  confetti(t, sa + .3, 80);
});
sfx(K('t1', /one/, 0, .25), 'pop'); sfx(K('t1', /two/, 0, .7), 'pop'); sfx(K('t2', /which/, 0, .8), 'ding'); sfx(K('a1', /fresh/, 0, .95), 'pop'); sfx(K('a2', /saltier/, 0, .5), 'sparkle'); sfx(K('a2', /great/, 0, .8), 'chime');

/* ---------- 10: callback at the beach ---------- */
scene('end', t => {
  boil(t); put(beach()); const ri = K('end', /rivers/, 0, .35), su = K('end', /sun/, 0, .55), st = K('end', /stays/, 0, .8), bl = K('end', /bl[eu]h/, 0, .97);
  sunny(1500, 150, 80, t, 'grin');
  for (let i = 0; i < 4; i++) { const u = (t * .25 + i / 4) % 1, p = pathAt(RIV0, u); salt(p[0], p[1] - 6, .24, u * 3); }
  const vk = mv(t, su - .2, 1.6); salt(560, 820, .7, -.2);
  if (vk <= 0) drip(560, 740 + Math.sin(t * 3) * 8, .7, t, { mood: 'grin', col: '#37c3e8' }); else { const y = lerp(740, 240, vk); vapor(560, y, lerp(.7, .5, vk), 1); at(560, y, lerp(.7, .5, vk), () => { eyes(t, 22, 14, 'happy', 4); at(0, 32, .8, () => snout2('grin')); }); }
  const yuck = t > bl - .2;
  maple(MX, MY, .95, t, { mood: yuck ? 'sad' : 'happy', look: -1, arms: [yuck ? 2.2 : .5, .5] }); if (yuck) { const hp = hand(MX, MY - 6, .95, 2.2, -1); cup(hp[0], hp[1] - 30, .95, -.2, 0); bleh(MX - 40, MY - 450, t, bl - .1); }
  panda(PX, MY, .95, t, { mood: 'grin', look: -1, arms: t > st ? [2.3, 2.3] : [.5, .5] });
  if (t > ri - .1) tag('salt in', 1450, 470, t, ri, { bg: '#2c9bb8', size: 56 });
  if (t > su - .1) tag('water out', 860, 360, t, su, { bg: '#e07b00', size: 56 });
  if (t > st - .1) tag('salt stays', 560, 960, t, st, { bg: '#4a78bd', size: 56 });
  if (t > bl - .15) tag('Bleh!', 900, 130, t, bl, { bg: '#4f8f2a', size: 90, rot: -.06 });
  confetti(t, st + .3, 80);
});
sfx(K('end', /rivers/, 0, .35), 'click'); sfx(K('end', /sun/, 0, .55), 'whoosh'); sfx(K('end', /stays/, 0, .8), 'sparkle'); sfx(K('end', /bl[eu]h/, 0, .97), 'boing');
start();
