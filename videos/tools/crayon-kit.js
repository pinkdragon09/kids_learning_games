/* Kids' hand-drawn look for the why-NN videos: thick marker outlines, crayon-textured fills, coloured-pencil scenery.
   Load after why-kit.js and before scenes.js (make_why.py does this for videos listed in CRAYON_STYLE). It replaces the kit's fs() and ell(),
   so every why-kit helper (tag, box, check, ...) gets the crayon texture too. Call boil(t) first in every scene.
   Scenery: forest() is three screens tall (put(forest(), cameraY), 2160 = ground, 0 = canopy); meadow(), soilArt(), paper(name, colours) are one screen.
   Characters sit with feet at x, y: panda, maple (red panda). Centred: drip (water drop), finch, sunny. Example: why-12-water-climbs-tree. */
const KK = '#221c28', OG = '#ec9a3c', RB = '#a94c1c', CRM = '#fff0d2', AQ = '#4fb3f0', AQD = '#1a6fb5', GR = '#4f9d45', GRD = '#2c6a35', BARK = '#8a5a3a', RED = '#d6333f', PINK = '#f27fa8', PUR = '#7a4fb8', SOIL = '#8c6142';

/* ---------- crayon engine ---------- */
function rng(a) { return () => { a |= 0; a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
const PATS = [1, 2, 3].map(seed => {
  const S = 420, c = document.createElement('canvas'); c.width = c.height = S; const g = c.getContext('2d'), r = rng(seed * 977); g.lineCap = 'round';
  for (let i = 0; i < 620; i++) {
    const x = r() * S, y = r() * S, a = -.85 + (r() - .5) * .3, l = 30 + r() * 90, light = r() < .62;
    g.strokeStyle = light ? `rgba(255,255,255,${.08 + r() * .2})` : `rgba(70,30,20,${.04 + r() * .09})`; g.lineWidth = 1.2 + r() * 3;
    for (const dx of [-S, 0, S]) for (const dy of [-S, 0, S]) { g.beginPath(); g.moveTo(x + dx, y + dy); g.lineTo(x + dx + Math.cos(a) * l, y + dy + Math.sin(a) * l); g.stroke(); }
  }
  for (let i = 0; i < 2600; i++) { g.fillStyle = `rgba(255,255,255,${r() * .3})`; g.fillRect(r() * S, r() * S, 1.6, 1.6); }
  return ctx.createPattern(c, 'repeat');
});
let PAT = PATS[0], CRAYON = true;
const boil = t => { PAT = PATS[Math.floor(t * 4) % 3]; };
const raw = f => { const o = CRAYON; CRAYON = false; f(); CRAYON = o; };
fs = function (fill, stroke, lw = 5) {
  const solid = c => CRAYON && typeof c === 'string' && c.length <= 7;
  if (fill) { ctx.fillStyle = fill; ctx.fill(); if (solid(fill)) { ctx.fillStyle = PAT; ctx.fill(); } }
  if (stroke) { ctx.lineWidth = lw; ctx.lineJoin = ctx.lineCap = 'round'; ctx.strokeStyle = stroke; ctx.stroke(); if (lw >= 18 && solid(stroke)) { ctx.strokeStyle = PAT; ctx.stroke(); } }
};
/* slightly uneven, hand-drawn rounds. n > 2 gives a squarer head */
function sq(x, y, rx, ry, n, fill, stroke, lw, rot = 0) {
  const sd = rx * .37 + ry * .11, N = 44, cr = Math.cos(rot), sr = Math.sin(rot); ctx.beginPath();
  for (let i = 0; i < N; i++) { const a = i / N * TAU, c = Math.cos(a), s = Math.sin(a), w = 1 + .009 * (Math.sin(3 * a + sd) + Math.sin(5 * a + sd * 2)), p = Math.sign(c) * Math.abs(c) ** (2 / n) * rx * w, q = Math.sign(s) * Math.abs(s) ** (2 / n) * ry * w, X = x + p * cr - q * sr, Y = y + p * sr + q * cr; i ? ctx.lineTo(X, Y) : ctx.moveTo(X, Y); }
  ctx.closePath(); fs(fill, stroke, lw);
}
ell = function (x, y, rx, ry, fill, stroke, lw, rot = 0) { if (rx <= 0 || ry <= 0) return; sq(x, y, rx, ry, 2, fill, stroke, lw, rot); };

/* ---------- coloured-pencil scenery, drawn once ---------- */
const ART = {};
function art(name, w, h, f) { if (!ART[name]) { SEED = 1 + [...name].reduce((h, q) => h * 31 + q.charCodeAt(0) | 0, 7) % 9999; const c = document.createElement('canvas'); c.width = w; c.height = h; const g = c.getContext('2d'); g.lineCap = g.lineJoin = 'round'; g.fillStyle = '#fdf8ec'; g.fillRect(0, 0, w, h); f(g); ART[name] = c; } return ART[name]; }
function trace(g, p, smooth) { g.beginPath(); if (!smooth) { p.forEach((q, i) => i ? g.lineTo(...q) : g.moveTo(...q)); } else { const n = p.length, m = (a, b) => [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2]; g.moveTo(...m(p[n - 1], p[0])); for (let i = 0; i < n; i++) g.quadraticCurveTo(...p[i], ...m(p[i], p[(i + 1) % n])); } g.closePath(); }
let SEED = 1;
/* fill an outline with layered pencil strokes. o: ang, d (density), len, lw, j (angle jitter), smooth, edge, base (alpha) */
function pen(g, p, cols, o = {}) {
  const r = rng(SEED++ * 7919), xs = p.map(q => q[0]), ys = p.map(q => q[1]), x0 = Math.min(...xs), x1 = Math.max(...xs), y0 = Math.min(...ys), y1 = Math.max(...ys), len = o.len || 70, lw = o.lw || 5;
  g.save(); trace(g, p, o.smooth); g.globalAlpha = o.base ?? .5; g.fillStyle = cols[0]; g.fill(); g.clip();
  const n = (x1 - x0) * (y1 - y0) / (len * lw) * (o.d || 1.5);
  for (let i = 0; i < n; i++) { const x = x0 + r() * (x1 - x0), y = y0 + r() * (y1 - y0), a = (o.ang ?? -.9) + (r() - .5) * (o.j ?? .35), l = len * (.5 + r() * .8);
    g.globalAlpha = .28 + r() * .42; g.strokeStyle = cols[r() * cols.length | 0]; g.lineWidth = lw * (.4 + r() * .8); g.beginPath(); g.moveTo(x - Math.cos(a) * l / 2, y - Math.sin(a) * l / 2); g.quadraticCurveTo(x + (r() - .5) * 8, y + (r() - .5) * 8, x + Math.cos(a) * l / 2, y + Math.sin(a) * l / 2); g.stroke(); }
  g.restore(); if (o.edge) { trace(g, p, o.smooth); g.strokeStyle = o.edge; g.lineWidth = o.ew || 5; g.stroke(); }
}
const rect = (x, y, w, h) => [[x, y], [x + w, y], [x + w, y + h], [x, y + h]];
const blob = (x, y, rx, ry, sd, n = 14, b = .2) => { const r = rng(sd * 131); return [...Array(n)].map((_, i) => { const a = i / n * TAU, k = 1 - b / 2 + r() * b; return [x + Math.cos(a) * rx * k, y + Math.sin(a) * ry * k]; }); };
const GREENS = ['#4f8f4a', '#2f7046', '#7fae3c', '#3c7f5c', '#a5c53f'], LIMES = ['#b5cf45', '#8fba48', '#d3dc6a', '#6fa14a'], BLUES = ['#a9d3ef', '#86bfe8', '#cfe6f5', '#b9c9ec'], BROWNS = ['#8a5a3a', '#6d4229', '#a8734a', '#5a3524', '#b98558'], SOILS = ['#a3754f', '#8c6142', '#b98b60', '#7a5135'];
function bush(g, x, y, rx, ry, sd, cols = GREENS) { pen(g, blob(x, y, rx, ry, sd, 16, .34), cols, { smooth: 1, ang: -.7 + (sd % 5) * .25, len: 46, lw: 6, j: .9, d: 1.8 }); }
function grass(g, x0, x1, y, n, sd) { const r = rng(sd); for (let i = 0; i < n; i++) { const x = x0 + r() * (x1 - x0), yy = y + r() * 26; g.globalAlpha = .8; g.strokeStyle = LIMES.concat(GREENS)[r() * 9 | 0]; g.lineWidth = 3 + r() * 4; g.beginPath(); g.moveTo(x, yy); g.quadraticCurveTo(x + (r() - .5) * 14, yy - 24, x + (r() - .5) * 40, yy - 30 - r() * 34); g.stroke(); } g.globalAlpha = 1; }
const TX = 760;   /* the giant tree's centre line */
/* the giant tree, three screens tall: ground at the bottom (camera y 2160), canopy at the top (camera y 0) */
const forest = () => art('forest', 1920, 3240, g => {
  pen(g, rect(0, 0, 1920, 2800), BLUES, { ang: .12, len: 190, lw: 9, d: 1.5 });
  for (const [x, y, rx, ry, s] of [[1500, 330, 260, 80, 3], [330, 1250, 250, 80, 4], [1480, 1650, 300, 90, 5], [200, 2050, 220, 70, 6]]) pen(g, blob(x, y, rx, ry, s), ['#fbeef2', '#f4dbe6', '#ffffff', '#e6dbf1'], { smooth: 1, ang: .1, len: 80, lw: 8 });
  pen(g, [[0, 2560], [260, 2330], [520, 2500], [900, 2290], [1260, 2480], [1580, 2300], [1920, 2470], [1920, 2850], [0, 2850]], ['#9fb2d8', '#8aa0cb', '#b9b5dc', '#a7c3dd'], { ang: -1, len: 90, lw: 7 });
  for (let i = 0; i < 13; i++) { const x = i * 165 - 20, h = 190 + rnd(i) * 190; pen(g, rect(x - 10, 2830 - h * .7, 22, h * .8), BROWNS, { ang: 1.5, len: 50, lw: 5 }); bush(g, x, 2790 - h, 125, 120 + rnd(i + 4) * 60, i + 10, i % 3 ? GREENS : LIMES); }
  pen(g, rect(0, 2800, 1920, 440), LIMES, { ang: -1.35, len: 46, lw: 6, d: 1.8 });
  /* pond and bridge */
  pen(g, [[1080, 2905], [1400, 2860], [1920, 2850], [1920, 3010], [1500, 3020], [1180, 2985]], ['#63b6d6', '#3f8fc9', '#8fd3d8', '#4a78bd'], { smooth: 1, ang: .03, len: 110, lw: 7, d: 2 });
  g.lineCap = 'round'; for (const [dy, w, c] of [[0, 30, '#8f4a2a'], [-74, 13, '#a65a34']]) { g.strokeStyle = c; g.lineWidth = w; g.beginPath(); g.moveTo(1290, 2890 + dy); g.quadraticCurveTo(1560, 2770 + dy, 1830, 2890 + dy); g.stroke(); }
  for (let i = 0; i < 8; i++) { const k = i / 7, x = 1290 + 540 * k, y = 2890 - 240 * k * (1 - k); g.strokeStyle = '#7c3d22'; g.lineWidth = 12; g.beginPath(); g.moveTo(x, y); g.lineTo(x, y - 80); g.stroke(); }
  for (const [x, y, s] of [[1110, 2985, 60], [1190, 3010, 42], [90, 3080, 80]]) pen(g, blob(x, y, s, s * .7, x), ['#a49bb5', '#8b82a0', '#c3bccd'], { smooth: 1, len: 30, lw: 4, edge: '#5d566d', ew: 4 });
  grass(g, 0, 1920, 3050, 260, 5); grass(g, 0, 1920, 3190, 260, 6);
  /* trunk */
  const tr = [[TX - 250, 3110], [TX - 165, 2960], [TX - 140, 2500], [TX - 112, 1200], [TX - 84, 330], [TX + 84, 330], [TX + 112, 1200], [TX + 140, 2500], [TX + 165, 2960], [TX + 260, 3110]];
  /* branches */
  const br = (p, w) => { for (const [c, ww] of [['#4a2c1c', w + 12], ['#8a5a3a', w]]) { g.strokeStyle = c; g.lineWidth = ww; g.beginPath(); g.moveTo(...p[0]); g.quadraticCurveTo(...p[1], ...p[2]); g.stroke(); } };
  for (const [x, y, rx, ry, s] of [[300, 330, 330, 230, 41], [1250, 230, 420, 220, 42], [760, 130, 430, 230, 43], [120, 560, 230, 170, 44], [1720, 420, 230, 180, 45]]) bush(g, x, y, rx, ry, s);
  br([[TX + 60, 860], [1150, 800], [1640, 850]], 54); br([[TX - 60, 820], [470, 720], [150, 740]], 42); br([[TX - 90, 1500], [500, 1400], [330, 1430]], 34); br([[TX + 90, 1750], [1050, 1640], [1230, 1690]], 34);
  pen(g, tr, BROWNS, { ang: 1.53, len: 150, lw: 8, j: .12, d: 2, edge: '#3d2417', ew: 12 });
  { const r = rng(77); g.strokeStyle = '#4a2c1c'; for (let i = 0; i < 120; i++) { const y = 400 + r() * 2560, hw = lerp(80, 150, y / 3000), x = TX + (r() - .5) * 1.7 * hw; g.globalAlpha = .45; g.lineWidth = 3 + r() * 4; g.beginPath(); g.moveTo(x, y); g.quadraticCurveTo(x + 8 * (r() - .5), y + 40, x + 6 * (r() - .5), y + 60 + r() * 90); g.stroke(); } g.globalAlpha = 1; }
  for (const [x, y, s] of [[300, 1420, 51], [1290, 1680, 52]]) bush(g, x, y, 170, 100, s, LIMES);
  for (const [x, y, rx, ry, s, l] of [[560, 210, 260, 150, 61, 1], [980, 180, 270, 150, 62, 0], [760, 60, 330, 130, 63, 1], [140, 700, 180, 100, 64, 0], [650, 330, 190, 110, 65, 0], [850, 340, 200, 115, 66, 1], [755, 300, 170, 120, 67, 0]]) bush(g, x, y, rx, ry, s, l ? LIMES : GREENS);
});
const soilArt = () => art('soil', W, H, g => {
  pen(g, rect(0, 0, W, 270), BLUES, { ang: .1, len: 150, lw: 9 }); for (let i = 0; i < 9; i++) bush(g, i * 240, 170, 150, 100, i + 70, i % 2 ? GREENS : LIMES);
  pen(g, [[0, 235], [500, 215], [1100, 240], [W, 215], [W, H], [0, H]], SOILS, { ang: .25, len: 80, lw: 8, j: .8, d: 1.9 });
  pen(g, [[0, 800], [600, 840], [1300, 800], [W, 850], [W, H], [0, H]], ['#7a5135', '#66432c', '#8c6142'], { ang: .15, len: 90, lw: 8, j: .7, base: .6 });
  { const r = rng(9); for (let i = 0; i < 26; i++) { const x = r() * W, y = 330 + r() * 700, s = 14 + r() * 30; pen(g, blob(x, y, s * 1.3, s, i + 3, 9), ['#b9b0c2', '#9a91a8', '#d0c8d4'], { smooth: 1, len: 20, lw: 4, edge: '#5d4a44', ew: 3 }); } }
  grass(g, 0, W, 240, 260, 8);
});
const paper = (name, cols, o = {}) => art(name, W, H, g => pen(g, rect(0, 0, W, H), cols, { ang: -.75, len: 150, lw: 10, d: 1.5, base: .45, ...o }));
const meadow = () => art('meadow', W, H, g => { pen(g, rect(0, 0, W, 900), BLUES, { ang: .12, len: 190, lw: 9 }); for (const [x, y, s] of [[300, 180, 1], [1180, 130, 2]]) pen(g, blob(x, y, 190, 56, s + 80), ['#ffffff', '#f7e3ec', '#ece2f5'], { smooth: 1, ang: .1, len: 70, lw: 7 }); for (let i = 0; i < 11; i++) bush(g, i * 200, 890, 160, 90, i + 90, i % 2 ? GREENS : LIMES); pen(g, rect(0, 900, W, 180), LIMES, { ang: -1.35, len: 44, lw: 6, d: 1.9 }); grass(g, 0, W, 930, 220, 12); });
const put = (c, y = 0) => ctx.drawImage(c, 0, -y);

/* ---------- characters ---------- */
const reach = (a, l) => { const k = a > 1.4 ? 1.4 + (a - 1.4) * .65 : a; return [Math.sin(k) * l, Math.cos(k) * l].map(v => v * (1 + .95 * clamp((a - 1.6) / .7))); };
const bone = (a, b, w, col) => { line([a, b], w + 14, KK); line([a, b], w, col); };
function eyes(t, gap, y, mood, i, look = 0) { const b = blink(t, i), k = mood === 'wow' ? 1.2 : 1; raw(() => { for (const q of [-1, 1]) { ctx.beginPath(); ctx.ellipse(q * gap + look * 4, y, 17 * k, 19 * k * b, 0, 0, TAU); fs('#0c0a10'); if (b > .5) { circ(q * gap + 5 + look * 5, y - 6, 7, WHITE); circ(q * gap - 5 + look * 5, y + 7, 3.4, WHITE); } } }); }
function snout(y, mood, s = 1) { raw(() => { sq(0, y, 12 * s, 8 * s, 2.4, KK); ctx.beginPath(); const m = y + 11 * s;
  if (mood === 'wow') { ell(0, y + 26 * s, 10 * s, 13 * s, '#8c2f3a', KK, 4); } else if (mood === 'grin') { ctx.moveTo(-20 * s, m); ctx.quadraticCurveTo(0, m + 36 * s, 20 * s, m); ctx.closePath(); fs('#c9475a', KK, 5); } else if (mood === 'sad') { ctx.arc(0, m + 16 * s, 13 * s, PI * 1.15, PI * 1.85); fs(null, KK, 6); }
  else { ctx.moveTo(-17 * s, m + 2); ctx.quadraticCurveTo(-9 * s, m + 13 * s, 0, m - 2); ctx.quadraticCurveTo(9 * s, m + 13 * s, 17 * s, m + 2); fs(null, KK, 6); } }); }
/* Pepper: sits with feet at 0,0, about 400 tall. arms: 0 = down, PI = up */
function panda(x, y, s, t, o = {}) {
  const mood = o.mood || 'happy', b = Math.sin(t * 2.3) * 3, arms = o.arms || [.5, .5], BL = '#332c3d';
  at(x, y, s, () => {
    A(.18, () => raw(() => ell(0, 2, 130, 16, '#000')));
    sq(0, -92 + b * .3, 96, 96, 2.7, '#fffdf8', KK, 10);
    for (const q of [-1, 1]) { ell(q * 78, -38, 46, 48, BL, KK, 9, q * -.35); ell(q * 84, -34, 19, 20, '#564c63'); }
    ctx.translate(0, b);
    for (const q of [-1, 1]) { const h = reach(arms[q < 0 ? 0 : 1], 74), p = [q * 74, -148]; bone(p, [p[0] + q * h[0], p[1] + h[1]], 40, BL); }
    for (const q of [-1, 1]) ell(q * 118, -372, 44, 46, BL, KK, 9);
    sq(0, -272, 152, 118, 2.7, '#fffdf8', KK, 11);
    for (const q of [-1, 1]) { ell(q * 72, -266, 45, 58, BL, KK, 5, q * .5); A(.5, () => ell(q * 112, -210, 20, 12, PINK)); }
    eyes(t, 64, -262, mood, 0, o.look); snout(-228, mood);
    if (o.sweat) for (const q of [0, 1]) { const u = (t * 1.2 + q * .5) % 1; A(1 - u, () => tear(170 + u * 40, -330 + u * 60, .28)); }
  });
}
/* Maple: same seat, about 390 tall */
function maple(x, y, s, t, o = {}) {
  const mood = o.mood || 'happy', b = Math.sin(t * 2.3 + 1) * 3, arms = o.arms || [.5, .5];
  at(x, y, s, () => {
    A(.18, () => raw(() => ell(0, 2, 120, 15, '#000')));
    const w = Math.sin(t * 1.9) * 14, TL2 = [[70, -40], [130, -60], [185, -110], [222, -180 + w]], q0 = curve(TL2, 70, KK); curve(TL2, 54, OG);
    for (const k of [.3, .52, .74, .96]) { const i = k * 3, a = Math.min(2, i | 0), p = mix(TL2[a], TL2[a + 1], i - a), d = Math.atan2(TL2[a + 1][1] - TL2[a][1], TL2[a + 1][0] - TL2[a][0]) + PI / 2; line([[p[0] - Math.cos(d) * 20, p[1] - Math.sin(d) * 20], [p[0] + Math.cos(d) * 20, p[1] + Math.sin(d) * 20]], 17, RB); }
    sq(0, -88 + b * .3, 88, 92, 2.7, OG, KK, 10);
    for (const q of [-1, 1]) { ell(q * 72, -36, 40, 45, RB, KK, 9, q * -.35); ell(q * 76, -32, 17, 19, '#d68445'); }
    ctx.translate(0, b);
    for (const q of [-1, 1]) { const h = reach(arms[q < 0 ? 0 : 1], 70), p = [q * 68, -142]; bone(p, [p[0] + q * h[0], p[1] + h[1]], 36, RB); }
    for (const q of [-1, 1]) { poly([[q * 52, -340], [q * 132, -392], [q * 130, -272]], OG, KK, 10); poly([[q * 82, -338], [q * 118, -364], [q * 116, -300]], CRM, KK, 4); }
    sq(0, -254, 136, 104, 2.7, OG, KK, 11);
    ell(0, -216, 40, 30, CRM); for (const q of [-1, 1]) { ell(q * 46, -306, 20, 12, CRM, KK, 4, q * (mood === 'sad' ? .5 : -.35)); raw(() => line([[q * 68, -214], [q * 78, -222], [q * 86, -212], [q * 95, -221], [q * 104, -212]], 6, RB)); }
    eyes(t, 54, -262, mood, 2, o.look); snout(-226, mood, .95);
  });
}
/* a plain water drop, then Drip and friends (centre 0,0, about 150 tall) */
function dropPath() { ctx.beginPath(); ctx.moveTo(0, -92); ctx.bezierCurveTo(16, -46, 60, -18, 60, 22); ctx.bezierCurveTo(60, 88, -60, 88, -60, 22); ctx.bezierCurveTo(-60, -18, -16, -46, 0, -92); ctx.closePath(); }
function tear(x, y, s, col = AQ, r = 0) { at(x, y, s, () => { dropPath(); fs(col, AQD, 9); A(.7, () => raw(() => ell(-26, 14, 9, 20, WHITE, null, 0, .3))); }, r); }
function drip(x, y, s, t, o = {}) { at(x, y, s, () => { const z = 1 + .03 * Math.sin(t * 4 + (o.i || 0)); ctx.scale(z, 1 / z);
  if (o.arms) for (const q of [-1, 1]) line([[q * 52, 14], [q * (52 + 40 * Math.sin(o.arms)), 14 + 40 * Math.cos(o.arms)]], 13, AQD);
  dropPath(); fs(o.col || AQ, KK, 8); A(.7, () => raw(() => ell(-38, -2, 7, 17, WHITE, null, 0, .3))); for (const q of [-1, 1]) A(.55, () => ell(q * 40, 36, 11, 7, PINK)); eyes(t, 22, 14, o.mood, o.i ?? 4, o.look); at(0, 32, .8, () => snout2(o.mood)); }, o.r || 0); }
function snout2(m) { raw(() => { ctx.beginPath(); if (m === 'wow') ell(0, 12, 8, 10, '#12456f'); else if (m === 'sad') { ctx.arc(0, 18, 11, PI * 1.15, PI * 1.85); fs(null, KK, 6); } else if (m === 'grin') { ctx.moveTo(-17, 2); ctx.quadraticCurveTo(0, 30, 17, 2); ctx.closePath(); fs('#12456f', KK, 4); } else { ctx.arc(0, 2, 12, .3, PI - .3); fs(null, KK, 6); } }); }
/* drops along a path, holding hands */
function chain(pts, t, s = .5, o = {}) { for (let i = 0; i + 1 < pts.length; i++) if (pts[i] && pts[i + 1]) { const a = pts[i], b = pts[i + 1]; line([a, b], 34 * s, KK); line([a, b], 20 * s, AQD); } pts.forEach((p, i) => p && drip(p[0], p[1], s, t, { i, mood: i === o.star ? 'grin' : 'happy', col: i === o.star ? '#37c3e8' : AQ })); }
function finch(x, y, s, t, o = {}) { const h = Math.sin(t * 3) * 3; at(x, y, s * (o.flip ? 1 : 1), () => { if (o.flip) ctx.scale(-1, 1); for (const q of [0, 22]) line([[q, 40], [q + 4, 82]], 8, '#5a3a35'); poly([[60, 10], [215, 88], [200, 112], [40, 52]], '#e88a9a', KK, 7); ell(10, 0, 88, 58, '#f6b3bb', KK, 8, .35); ell(42, -2, 64, 30, '#7c3b35', KK, 6, .5); for (const k of [0, 1, 2]) line([[18 + k * 20, -10 + k * 12], [54 + k * 22, 12 + k * 13]], 4, '#e0a493'); ctx.translate(0, h); poly([[-92, -74], [-140, -54], [-88, -44]], '#c79a6a', KK, 6); circ(-58, -62, 48, RED, KK, 8); eyes2(-72, -70, t); }); }
function eyes2(x, y, t) { raw(() => { ell(x, y, 11, 12 * blink(t, 6), '#0c0a10'); circ(x + 3, y - 4, 4, WHITE); }); }
function bucket(x, y, s, r = 0, full = 1) { at(x, y, s, () => { ctx.beginPath(); ctx.arc(0, -20, 62, PI, TAU); fs(null, KK, 8); poly([[-64, -20], [64, -20], [48, 80], [-48, 80]], '#b9c3cf', KK, 9); if (full) ell(0, -20, 62, 16, AQ, KK, 7); else ell(0, -20, 62, 16, '#6c7683', KK, 7); line([[-56, 22], [56, 22]], 6, '#7d8896'); }, r); }
function leaf(x, y, s, r, col = GR) { at(x, y, s, () => { ctx.beginPath(); ctx.moveTo(0, 0); ctx.quadraticCurveTo(50, -64, 150, 0); ctx.quadraticCurveTo(50, 64, 0, 0); ctx.closePath(); fs(col, GRD, 6); line([[8, 0], [128, 0]], 5, GRD); }, r); }
function sunny(x, y, r, t, mood) { glow(x, y, r * 2.4, '#ffe066', .5); for (let i = 0; i < 12; i++) { const a = i * TAU / 12 + t * .15, d = 1.25 + .06 * Math.sin(t * 2 + i); line([[x + Math.cos(a) * r * d, y + Math.sin(a) * r * d], [x + Math.cos(a) * r * (d + .28), y + Math.sin(a) * r * (d + .28)]], 18, '#f5a31f'); } ell(x, y, r, r, '#ffcf3d', KK, 9); at(x, y + 10, r / 95, () => { eyes(t, 34, -8, mood, 7); for (const q of [-1, 1]) A(.6, () => ell(q * 58, 16, 15, 10, '#ff8a5c')); at(0, 18, 1, () => snout2(mood)); }); }
function vapor(x, y, s, a) { A(a, () => at(x, y, s, () => { dropPath(); ctx.setLineDash([16, 14]); fs('#e6f5ffcc', '#5aa9dc', 8); ctx.setLineDash([]); })); }
const wisp = (x, y, t, n = 3) => { for (let i = 0; i < n; i++) curve([0, 1, 2, 3, 4].map(j => [x + i * 34 + Math.sin(t * 3 + j * 1.6 + i) * 10, y - j * 24]), 6, '#7fbfe6'); };
const pathAt = (p, k) => { const L2 = p.slice(1).map((q, i) => Math.hypot(q[0] - p[i][0], q[1] - p[i][1])); let d = clamp(k) * L2.reduce((a, b) => a + b); for (let i = 0; i < L2.length; i++) { if (d <= L2[i]) return mix(p[i], p[i + 1], d / L2[i]); d -= L2[i]; } return p[p.length - 1]; };
