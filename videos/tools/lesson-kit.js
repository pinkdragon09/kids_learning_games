/* Landscape (1920x1080) Circuit Lab Challenge explainers, drawn entirely from data.
   Load after timeline.js and the video's lesson.js, which sets window.LESSON:
   {
     title, tag, short: 'clc-NN slug of the matching Short (shown on the CTA)',
     scenes: [{
       from: 'lineId',                     // scene starts when this narration line starts
       section: 'WORKED SOLUTION',         // chip at the top left
       head?: 'Step 1: combine the inner parallel pair',
       diagram?: { w, h, parts: [...] },   // drawn on the left (or centred on top when wide: true)
       wide?: true,                        // diagram across the top, items below
       items: [{ at: 'lineId', word?: 'regex', n?, frac?, text, kind?: 'eq'|'bullet'|'answer'|'warn'|'good'|'note',
                 hi?: [partIds], notes?: [[x, y, 'text', color?]] }],
       pause?: true                        // countdown in the gap after the 'pause' line
     }]
   }
   Parts: everything circuit-challenge.js draws (wire R C bat bulb led diode sw fuse coil core meter dot ground label q arrow gate)
   plus circle {at, r, fill?, stroke?, text?}, ellipse {at, rx, ry, stroke?}, curve {pts, color?, dash?},
   rect {at:[x,y], w, h, fill?, stroke?, text?, size?}, table {at:[x,y], cw, ch, rows:[[...]], head?: true}
   Any part may carry show: k / hide: k (indices of the scene's items) to appear or vanish with an item.
   Table rows highlight with hi ids 'row1', 'row2', ...
   Genetics: person {at, sex:'m'|'f', st:'aff'|'car'|'un'|'unk', label?, g?} (pedigree symbol), chrom {at, h, w, color, two?, band?, ang?}.
   beads {at, g:'Aa', r?} allele beads (capital purple, small orange, ? grey, Y grey bar), xout {at, s} red cross drawn in,
   area {at, s, fx:[a,b], fy:[c,d], fill?, text?} a shaded piece of a unit square that grows in when shown;
   wire/curve with grow: true draw themselves in. LESSON.portrait = true lays everything out for a 1080x1920 Short.
   LESSON.cta = {top, big, sub} replaces the Circuit Lab end card. LESSON.cover = true shows the first scene from t = 0.
   LESSON.badge = 'TOOL: …' draws a gold corner pill under the title (landscape only). */
(function () {
const TL = window.TIMELINE, LS = window.LESSON, PORT = !!LS.portrait, W = PORT ? 1080 : 1920, H = PORT ? 1920 : 1080;
const cv = document.getElementById('c'), ctx = cv.getContext('2d');
const C = { bg: '#f6f5fb', bg2: '#ebe5f8', ink: '#1d1a2b', muted: '#5f5a70', accent: '#6b3fc4', soft: '#ece4fb', white: '#fff',
  gold: '#f2b705', good: '#1a7f4b', goodSoft: '#e1f3e8', bad: '#b3402e', badSoft: '#fbe5e1', elec: '#e0762a', wire: '#2a2440', blue: '#3b6fd8' };
const FONT = 'ui-rounded, "SF Pro Rounded", "Avenir Next", system-ui, sans-serif';
const L = Object.fromEntries(TL.lines.map(l => [l.id, l]));
const T = id => { if (!L[id]) throw new Error('no line ' + id); return L[id].start; }, E = id => L[id].end;
const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
const prog = (t, t0, d) => d <= 0 ? (t >= t0 ? 1 : 0) : clamp((t - t0) / d);
const lerp = (a, b, k) => a + (b - a) * k;
const easeOut = x => 1 - Math.pow(1 - x, 3);
const easeInOut = x => x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2;
const backOut = x => { const c1 = 1.9, c3 = c1 + 1; return x <= 0 ? 0 : 1 + c3 * Math.pow(x - 1, 3) + c1 * Math.pow(x - 1, 2); };
const pop = (t, t0, d = .45) => backOut(prog(t, t0, d));
const win = (t, a, b, fi = .35, fo = .35) => Math.min(prog(t, a, fi), 1 - prog(t, b - fo, fo));
function wt(id, re, n = 0, frac = 0) {
  const ws = L[id].words, hits = re ? ws.filter(w => re.test(w.w.replace(/[^\w.%-]/g, ''))) : [];
  return hits.length ? hits[Math.min(n, hits.length - 1)].t : L[id].start + frac * (L[id].end - L[id].start);
}

/* ---------- primitives ---------- */
function rr(x, y, w, h, r) { ctx.beginPath(); ctx.moveTo(x + r, y); ctx.arcTo(x + w, y, x + w, y + h, r); ctx.arcTo(x + w, y + h, x, y + h, r); ctx.arcTo(x, y + h, x, y, r); ctx.arcTo(x, y, x + w, y, r); ctx.closePath(); }
function text(s, x, y, size, color = C.ink, weight = 800, align = 'center') { ctx.font = `${weight} ${size}px ${FONT}`; ctx.fillStyle = color; ctx.textAlign = align; ctx.textBaseline = 'middle'; ctx.fillText(s, x, y); }
function tw(s, size, weight = 800) { ctx.font = `${weight} ${size}px ${FONT}`; return ctx.measureText(s).width; }
function withAlpha(a, fn) { if (a <= .001) return; ctx.save(); ctx.globalAlpha *= clamp(a); fn(); ctx.restore(); }
function at(x, y, s, fn) { if (s <= .001) return; ctx.save(); ctx.translate(x, y); ctx.scale(s, s); fn(); ctx.restore(); }
function pill(s, x, y, size, bg, fg, padX = size * .7, h = size * 1.9) { const w = tw(s, size) + padX * 2; rr(x - w / 2, y - h / 2, w, h, h / 2); ctx.fillStyle = bg; ctx.fill(); text(s, x, y + size * .04, size, fg); return w; }
function card(x, y, w, h, r = 30, fill = C.white) { ctx.save(); ctx.shadowColor = 'rgba(40,20,80,.13)'; ctx.shadowBlur = 34; ctx.shadowOffsetY = 10; rr(x, y, w, h, r); ctx.fillStyle = fill; ctx.fill(); ctx.restore(); }
function line(pts, w = 6, col = C.wire, dash) { ctx.strokeStyle = col; ctx.lineWidth = w; ctx.lineCap = 'round'; ctx.lineJoin = 'round'; if (dash) ctx.setLineDash(dash); ctx.beginPath(); pts.forEach(([x, y], i) => i ? ctx.lineTo(x, y) : ctx.moveTo(x, y)); ctx.stroke(); ctx.setLineDash([]); }
function wrap(s, size, maxW, weight = 700) { const out = []; let cur = ''; s.split(/\s+/).forEach(w => { const n = cur ? cur + ' ' + w : w; if (tw(n, size, weight) > maxW && cur) { out.push(cur); cur = w; } else cur = n; }); if (cur) out.push(cur); return out; }
function star(r, color) { ctx.beginPath(); for (let i = 0; i < 10; i++) { const a = i * Math.PI / 5 - Math.PI / 2, rad = i % 2 ? r * .42 : r; ctx.lineTo(Math.cos(a) * rad, Math.sin(a) * rad); } ctx.closePath(); ctx.fillStyle = color; ctx.fill(); }
function sparkles(x, y, r, t, t0, n = 10) { const k = prog(t, t0, .9); if (k <= 0 || k >= 1) return; for (let i = 0; i < n; i++) { const a = i / n * Math.PI * 2 + .3, d = r * (.6 + .7 * easeOut(k)); withAlpha(1 - k, () => at(x + Math.cos(a) * d, y + Math.sin(a) * d, 1 - k * .5, () => star(18, C.gold))); } }

/* ---------- scenes & timing ---------- */
const itemT = it => it.word ? wt(it.at, new RegExp(it.word, 'i'), it.n || 0, it.frac || 0) : T(it.at) + (it.frac || 0) * (E(it.at) - T(it.at));
const SC = LS.scenes.map((s, i) => ({ ...s, t0: T(s.from), times: (s.items || []).map(itemT) }));
SC.forEach((s, i) => { s.t1 = i + 1 < SC.length ? SC[i + 1].t0 : TL.duration + 1; });
const tCta = T('cta');
const PAUSE_END = L.pause ? (TL.lines[TL.lines.findIndex(l => l.id === 'pause') + 1] || { start: E('pause') + 4 }).start : 0;

/* ---------- schematic parts ---------- */
/* time-driven parts (flow, readout, lcurve, charges): elapsed time from item `start` (or the scene start), frozen at item `stop` */
let DYN = { t: 0, s: null }, GROW = 1;
function elT(p) { const s = DYN.s; if (!s) return -1; const t0 = p.start != null ? s.times[p.start] : s.t0; if (t0 == null) return -1;
  let tt = DYN.t; if (p.stop != null && s.times[p.stop] != null) tt = Math.min(tt, s.times[p.stop]); return tt - t0; }
function F(p) { const e = elT(p); if (p.f === 'up') return e <= 0 ? 0 : 1 - Math.exp(-e / p.tau); if (p.f === 'down') return e <= 0 ? 1 : Math.exp(-e / p.tau);
  if (p.f === 'lin') return e <= 0 ? 0 : clamp(e / p.dur); return 1; }
function along(pts, d) { for (let i = 1; i < pts.length; i++) { const [x0, y0] = pts[i - 1], [x1, y1] = pts[i], l = Math.hypot(x1 - x0, y1 - y0); if (d <= l) return [x0 + (x1 - x0) * d / l, y0 + (y1 - y0) * d / l]; d -= l; } return pts[pts.length - 1]; }
function plen(pts) { let L = 0; for (let i = 1; i < pts.length; i++) L += Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]); return L; }
const HI = '#f2b705';
function part(pts, k) { if (k >= 1) return pts; const L = plen(pts) * k; const out = [pts[0]]; let d = 0;
  for (let i = 1; i < pts.length; i++) { const l = Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]); if (d + l >= L) { out.push(along([pts[i - 1], pts[i]], L - d)); return out; } d += l; out.push(pts[i]); } return out; }
const BEAD = { dom: '#6b3fc4', rec: '#e0762a', unk: '#b9b3c8', y: '#8a8598' };
function bead(ch, r) { ctx.save(); ctx.shadowColor = 'rgba(30,10,60,.25)'; ctx.shadowBlur = r * .3; ctx.shadowOffsetY = r * .08;
  const col = ch === '?' ? BEAD.unk : ch === 'Y' ? BEAD.y : ch === ch.toUpperCase() ? BEAD.dom : BEAD.rec;
  ctx.beginPath(); if (ch === 'Y') rr(-r * .55, -r, r * 1.1, r * 2, r * .4); else ctx.arc(0, 0, r, 0, 7); ctx.fillStyle = col; ctx.fill(); ctx.restore();
  ctx.lineWidth = r * .14; ctx.strokeStyle = C.white; ctx.stroke(); text(ch, 0, r * .06, r * 1.15, C.white, 900); }
function lead(a, b, len) { const dx = b[0] - a[0], dy = b[1] - a[1], d = Math.hypot(dx, dy), ux = dx / d, uy = dy / d, m = [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2], h = Math.min(len, d) / 2; return { p: [m[0] - ux * h, m[1] - uy * h], q: [m[0] + ux * h, m[1] + uy * h], ux, uy, m, d, ang: Math.atan2(dy, dx) }; }
function partLabel(p, g, s) { if (!p.label) return; const off = p.labelOff || (Math.abs(g.uy) > .7 ? [46, 0] : [0, -44]); text(p.label, g.m[0] + off[0], g.m[1] + off[1], s, C.accent, 800, off[0] > 0 ? 'left' : off[0] < 0 ? 'right' : 'center'); }
function drawPart(p, hi, S) {
  const LS2 = 30 / S;
  const two = (len, body) => { const g = lead(p.a, p.b, len); line([p.a, g.p]); line([g.q, p.b]); ctx.save(); ctx.translate(g.m[0], g.m[1]); ctx.rotate(g.ang);
    if (hi > 0) withAlpha(hi * .55, () => { rr(-len / 2 - 14, -34, len + 28, 68, 20); ctx.fillStyle = HI; ctx.fill(); });
    body(len); ctx.restore(); partLabel(p, g, LS2); return g; };
  const glow = (x, y, r) => { if (hi > 0) withAlpha(hi * .5, () => { ctx.beginPath(); ctx.arc(x, y, r, 0, 7); ctx.fillStyle = HI; ctx.fill(); }); };
  switch (p.k) {
    case 'wire': line(p.grow ? part(p.pts, GROW) : p.pts, p.w || 6, p.color || C.wire, p.dash); break;
    case 'R': two(110, L => { ctx.strokeStyle = C.wire; ctx.lineWidth = 6; ctx.lineJoin = 'round'; ctx.beginPath(); ctx.moveTo(-L / 2, 0); for (let i = 0; i < 6; i++) ctx.lineTo(-L / 2 + (i + .5) * L / 6, i % 2 ? 18 : -18); ctx.lineTo(L / 2, 0); ctx.stroke(); }); break;
    case 'C': two(36, L => { line([[-L / 2, 0], [-8, 0]]); line([[8, 0], [L / 2, 0]]); line([[-8, -30], [-8, 30]], 7); line([[8, -30], [8, 30]], 7); }); break;
    case 'bat': two(44, L => { line([[-L / 2, 0], [-10, 0]]); line([[10, 0], [L / 2, 0]]); line([[-10, -36], [-10, 36]], 6); line([[10, -18], [10, 18]], 12); text('+', -30, -40, 28, C.bad, 900); }); break;
    case 'bulb': two(70, L => { ctx.beginPath(); ctx.arc(0, 0, 30, 0, 7); ctx.fillStyle = C.white; ctx.fill(); ctx.strokeStyle = C.wire; ctx.lineWidth = 6; ctx.stroke(); line([[-21, -21], [21, 21]], 5); line([[-21, 21], [21, -21]], 5); }); break;
    case 'fuse': two(80, L => { rr(-L / 2, -16, L, 32, 10); ctx.strokeStyle = C.wire; ctx.lineWidth = 5; ctx.stroke(); line([[-L / 2, 0], [L / 2, 0]], 3); }); break;
    case 'sw': two(80, L => { ctx.beginPath(); ctx.arc(-L / 2, 0, 7, 0, 7); ctx.arc(L / 2, 0, 7, 0, 7); ctx.fillStyle = C.wire; ctx.fill(); line(p.open ? [[-L / 2, 0], [L / 2 - 6, -34]] : [[-L / 2, 0], [L / 2, 0]]); }); break;
    case 'coil': { const g = lead(p.a, p.b, Math.hypot(p.b[0] - p.a[0], p.b[1] - p.a[1])); ctx.save(); ctx.translate(g.m[0], g.m[1]); ctx.rotate(g.ang); const n = p.n || 5, L = g.d, r = L / n / 2; ctx.strokeStyle = p.color || C.elec; ctx.lineWidth = 6; ctx.beginPath(); for (let i = 0; i < n; i++) ctx.arc(-L / 2 + r + i * 2 * r, 0, r, Math.PI, 0, !!p.flip); ctx.stroke(); ctx.restore(); partLabel(p, g, LS2); break; }
    case 'core': line([p.a, p.b], 14, '#8a8598'); break;
    case 'meter': { const [x, y] = p.at; glow(x, y, 50); ctx.beginPath(); ctx.arc(x, y, 36, 0, 7); ctx.fillStyle = C.white; ctx.fill(); ctx.strokeStyle = C.wire; ctx.lineWidth = 6; ctx.stroke(); text(p.letter, x, y + 2, 38, C.accent, 900); if (p.label) text(p.label, x, y - 58, LS2, C.accent, 800); break; }
    case 'dot': ctx.beginPath(); ctx.arc(p.at[0], p.at[1], p.r || 10, 0, 7); ctx.fillStyle = p.color || C.wire; ctx.fill(); break;
    case 'ground': { const [x, y] = p.at; line([[x, y], [x, y + 20]]); [34, 22, 10].forEach((w, i) => line([[x - w, y + 20 + i * 11], [x + w, y + 20 + i * 11]], 5)); break; }
    case 'label': text(p.s, p.at[0], p.at[1], (p.size || 30) / S, p.color || C.muted, p.weight || 800, p.align || 'center'); break;
    case 'q': { const [x, y] = p.at, r = p.r || 46; glow(x, y, r + 14); ctx.beginPath(); ctx.arc(x, y, r, 0, 7); ctx.fillStyle = p.sign === '-' ? C.blue : C.bad; ctx.fill(); text(p.sign === '-' ? '−' : '+', x, y + 2, r * 1.3, C.white, 900); if (p.label) text(p.label, x, y + r + 34, LS2, C.ink, 800); break; }
    case 'arrow': { const [x1, y1] = p.a, [x2, y2] = p.b, an = Math.atan2(y2 - y1, x2 - x1), col = p.color || C.muted, hw = p.head || 22;
      line([p.a, p.b], p.w || 5, col); ctx.beginPath(); ctx.moveTo(x2, y2); ctx.lineTo(x2 - hw * Math.cos(an - .45), y2 - hw * Math.sin(an - .45)); ctx.lineTo(x2 - hw * Math.cos(an + .45), y2 - hw * Math.sin(an + .45)); ctx.closePath(); ctx.fillStyle = col; ctx.fill();
      if (p.label) text(p.label, (x1 + x2) / 2 + (p.lx || 0), (y1 + y2) / 2 + (p.ly == null ? -30 : p.ly), LS2, col, 800); break; }
    case 'gate': { const [x, y] = p.at, ty = p.type; if (hi > 0) withAlpha(hi * .55, () => { rr(x - 75, y - 62, 160, 124, 24); ctx.fillStyle = HI; ctx.fill(); });
      ctx.strokeStyle = C.wire; ctx.lineWidth = 6; ctx.fillStyle = C.white; ctx.beginPath();
      if (/AND/.test(ty)) { ctx.moveTo(x - 50, y - 45); ctx.lineTo(x, y - 45); ctx.arc(x, y, 45, -Math.PI / 2, Math.PI / 2); ctx.lineTo(x - 50, y + 45); ctx.closePath(); }
      else if (/OR/.test(ty)) { ctx.moveTo(x - 55, y - 45); ctx.quadraticCurveTo(x + 10, y - 45, x + 50, y); ctx.quadraticCurveTo(x + 10, y + 45, x - 55, y + 45); ctx.quadraticCurveTo(x - 25, y, x - 55, y - 45); }
      else { ctx.moveTo(x - 40, y - 38); ctx.lineTo(x + 34, y); ctx.lineTo(x - 40, y + 38); ctx.closePath(); }
      ctx.fill(); ctx.stroke(); if (/^X/.test(ty)) { ctx.beginPath(); ctx.moveTo(x - 69, y - 45); ctx.quadraticCurveTo(x - 39, y, x - 69, y + 45); ctx.stroke(); }
      if (/^N|NOT/.test(ty)) { const bx = /NOT/.test(ty) ? x + 44 : x + (/OR/.test(ty) ? 60 : 55); ctx.beginPath(); ctx.arc(bx, y, 10, 0, 7); ctx.fill(); ctx.stroke(); }
      if (p.label) text(p.label, x, y + 78, LS2, C.accent, 800); if (p.out != null) text(String(p.out), x + 100, y - 30, 40 / S, p.out ? C.good : C.bad, 900); break; }
    case 'flow': { const L = plen(p.pts), e = elT(p), n = p.n || 16; const d = e <= 0 ? 0 : (p.tau ? p.v * p.tau * (1 - Math.exp(-e / p.tau)) : p.v * e);
      for (let i = 0; i < n; i++) { let u = ((i * L / n + d * (p.dir || 1)) % L + L) % L; if (!p.loop && L - u < 4) continue; const [x, y] = along(p.pts, u);
        ctx.beginPath(); ctx.arc(x, y, p.r || 9, 0, 7); ctx.fillStyle = p.color || C.blue; ctx.fill(); if (p.sign) text(p.sign, x, y + 1, (p.r || 9) * 1.6, C.white, 900); } break; }
    case 'readout': { const [x, y] = p.at, v = (p.a || 0) * F(p) + (p.b || 0), str = (p.fmt || '{}').replace('{}', v.toFixed(p.dec == null ? 1 : p.dec)), fs = (p.size || 34) / S;
      if (p.box !== false) { const w = Math.max(tw(str, fs, 900) + 30 / S, p.w || 0); rr(x - w / 2, y - fs * .85, w, fs * 1.7, 12); ctx.fillStyle = '#1d1a2e'; ctx.fill(); }
      text(str, x, y + 2 / S, fs, p.color || '#7CFC9A', 900); if (p.label) text(p.label, x, y - fs * 1.4, 24 / S, C.muted, 800); break; }
    case 'lcurve': { const f = F(p), pts = p.pts, m = (pts.length - 1) * f, k = Math.floor(m); if (f <= 0) break; const out = pts.slice(0, k + 1);
      if (k < pts.length - 1) { const [x0, y0] = pts[k], [x1, y1] = pts[k + 1], r = m - k; out.push([x0 + (x1 - x0) * r, y0 + (y1 - y0) * r]); }
      line(out, p.w || 7, p.color || C.accent); const [hx, hy] = out[out.length - 1]; ctx.beginPath(); ctx.arc(hx, hy, 10, 0, 7); ctx.fillStyle = p.color || C.accent; ctx.fill(); break; }
    case 'charges': { const k = Math.round((p.n || 8) * F(p)), [x1, x2] = [p.x1, p.x2], [y1, y2] = [p.y1, p.y2];
      for (let i = 0; i < k; i++) { const y = y1 + (i + .5) * (y2 - y1) / (p.n || 8); text('+', x1 - 22, y, 34 / S * Math.min(1, S * 1.5), C.bad, 900); text('−', x2 + 22, y, 34 / S * Math.min(1, S * 1.5), C.blue, 900); } break; }
    case 'hcharges': { const n = p.n || 6, k = Math.round(n * F(p)), fs = 34 / S * Math.min(1, S * 1.5);
      for (let i = 0; i < k; i++) { const x = p.x1 + (i + .5) * (p.x2 - p.x1) / n; text('+', x, p.yt, fs, C.bad, 900); text('−', x, p.yb, fs, C.blue, 900); } break; }
    case 'circle': { const [x, y] = p.at; glow(x, y, p.r + 14); ctx.beginPath(); ctx.arc(x, y, p.r, 0, 7); if (p.fill) { ctx.fillStyle = p.fill; ctx.fill(); } if (p.stroke !== false) { ctx.strokeStyle = p.stroke || C.wire; ctx.lineWidth = p.lw || 6; ctx.stroke(); } if (p.text) text(p.text, x, y + 2, (p.size || 30) / S, p.tc || C.ink, 900); break; }
    case 'ellipse': { const [x, y] = p.at; ctx.beginPath(); ctx.ellipse(x, y, p.rx, p.ry, 0, 0, 7); ctx.strokeStyle = p.stroke || C.bad; ctx.lineWidth = p.lw || 10; ctx.stroke(); break; }
    case 'curve': line(p.grow ? part(p.pts, GROW) : p.pts, p.w || 6, p.color || C.accent, p.dash); break;
    case 'beads': { const [x, y] = p.at, r = p.r || 40, g = p.g, n = g.length, br = p.br || r * (n > 1 ? .4 : .5), sp = p.sp || r * .9;
      [...g].forEach((ch, i) => at(x + (i - (n - 1) / 2) * sp, y, backOut(clamp((GROW - .6 * i / n) / .4)), () => bead(ch, br))); break; }
    case 'xout': { const [x, y] = p.at, s = p.s || 60, k = GROW; ctx.strokeStyle = p.color || C.bad; ctx.lineWidth = p.w || s * .16; ctx.lineCap = 'round';
      const a = clamp(k * 2), b = clamp(k * 2 - 1); ctx.beginPath(); ctx.moveTo(x - s / 2, y - s / 2); ctx.lineTo(x - s / 2 + s * a, y - s / 2 + s * a); ctx.stroke();
      if (b > 0) { ctx.beginPath(); ctx.moveTo(x + s / 2, y - s / 2); ctx.lineTo(x + s / 2 - s * b, y - s / 2 + s * b); ctx.stroke(); } break; }
    case 'area': { const [x, y] = p.at, s = p.s, k = easeInOut(GROW), fx = p.fx || [0, 1], fy = p.fy || [0, 1];
      const x1 = fx[0] + (fx[1] - fx[0]) * (p.dir === 'y' ? 1 : k), y1 = fy[0] + (fy[1] - fy[0]) * (p.dir === 'x' ? 1 : k);
      if (hi > 0) withAlpha(hi * .6, () => { ctx.fillStyle = HI; ctx.fillRect(x + fx[0] * s - 10, y + fy[0] * s - 10, (x1 - fx[0]) * s + 20, (y1 - fy[0]) * s + 20); });
      ctx.fillStyle = p.fill || 'rgba(107,63,196,.35)'; ctx.fillRect(x + fx[0] * s, y + fy[0] * s, (x1 - fx[0]) * s, (y1 - fy[0]) * s);
      if (p.text && k > .6) withAlpha((k - .6) / .4, () => text(p.text, x + (fx[0] + fx[1]) / 2 * s, y + (fy[0] + fy[1]) / 2 * s + 2, (p.size || 40) / S, p.tc || C.ink, 900)); break; }
    case 'poly': ctx.beginPath(); p.pts.forEach(([x, y], i) => i ? ctx.lineTo(x, y) : ctx.moveTo(x, y)); ctx.closePath(); ctx.fillStyle = p.color || C.accent; ctx.fill(); break;
    case 'rect': { const [x, y] = p.at; if (hi > 0) withAlpha(hi * .55, () => { rr(x - 12, y - 12, p.w + 24, p.h + 24, 18); ctx.fillStyle = HI; ctx.fill(); }); rr(x, y, p.w, p.h, p.r || 14); ctx.fillStyle = p.fill || C.white; ctx.fill(); if (p.stroke !== false) { ctx.strokeStyle = p.stroke || C.wire; ctx.lineWidth = 5; ctx.stroke(); } if (p.text) text(p.text, x + p.w / 2, y + p.h / 2 + 2, (p.size || 30) / S, p.tc || C.ink, 900); break; }
    case 'person': { const [x, y] = p.at, r = p.r || 40; glow(x, y, r + 20);
      const path = () => { ctx.beginPath(); if (p.sex === 'm') ctx.rect(x - r, y - r, 2 * r, 2 * r); else ctx.arc(x, y, r, 0, 7); };
      path(); ctx.fillStyle = C.white; ctx.fill();
      if (p.st === 'aff') { path(); ctx.fillStyle = p.color || C.wire; ctx.fill(); }
      if (p.st === 'car') { ctx.save(); path(); ctx.clip(); ctx.fillStyle = p.color || C.wire; ctx.fillRect(x, y - r - 2, r + 2, 2 * r + 4); ctx.restore(); }
      if (p.st === 'unk') text('?', x, y + 2, r * 1.2, C.accent, 900);
      path(); ctx.strokeStyle = C.wire; ctx.lineWidth = 6; ctx.stroke();
      if (p.label) text(p.label, x, y + r + 30, 26 / S, C.muted, 800);
      if (p.g) text(p.g, x, y + r + (p.label ? 66 : 32), (p.gs || 32) / S, p.gc || C.accent, 900);
      break; }
    case 'chrom': { const [x, y] = p.at, h = p.h || 120, w = p.w || 26, col = p.color || C.blue, ang = p.ang || 0;
      if (hi > 0) withAlpha(hi * .55, () => { rr(x - w * 1.8, y - h / 2 - 16, w * 3.6, h + 32, 20); ctx.fillStyle = HI; ctx.fill(); });
      ctx.save(); ctx.translate(x, y); ctx.rotate(ang);
      const rod = dx => { rr(dx - w / 2, -h / 2, w, h, w / 2); ctx.fillStyle = col; ctx.fill(); ctx.strokeStyle = 'rgba(0,0,0,.25)'; ctx.lineWidth = 3; ctx.stroke();
        if (p.band) { ctx.fillStyle = p.band; ctx.fillRect(dx - w / 2 + 2, -h / 2 + h * .18, w - 4, h * .14); } };
      if (p.two) { rod(-w * .55); rod(w * .55); ctx.beginPath(); ctx.ellipse(0, 0, w * .9, w * .45, 0, 0, 7); ctx.fillStyle = col; ctx.fill(); } else rod(0);
      ctx.restore(); if (p.label) text(p.label, x, y + h / 2 + 30, 26 / S, C.muted, 800); break; }
    case 'table': { const [x0, y0] = p.at, cw = p.cw, ch = p.ch;
      p.rows.forEach((row, r) => { const y = y0 + r * ch, rh = hiOf('row' + r);
        if (p.head && r === 0) { rr(x0, y, cw * row.length, ch, 10); ctx.fillStyle = C.soft; ctx.fill(); }
        if (rh > 0) withAlpha(rh * .6, () => { rr(x0, y, cw * row.length, ch, 10); ctx.fillStyle = HI; ctx.fill(); });
        row.forEach((c, j) => text(String(c), x0 + j * cw + cw / 2, y + ch / 2 + 2, (p.size || 34) / S * Math.min(1, S * 1.2), p.head && r === 0 ? C.accent : C.ink, p.head && r === 0 ? 900 : 800)); });
      ctx.strokeStyle = C.line || '#ddd'; ctx.lineWidth = 2; for (let r = 1; r < p.rows.length; r++) line([[x0, y0 + r * ch], [x0 + cw * p.rows[0].length, y0 + r * ch]], 2, '#ddd6ea'); break; }
  }
}
let hiOf = () => 0;
function diagram(s, t, box) {
  const D = s.diagram; if (!D) return;
  const S = Math.min((box.w - 60) / D.w, (box.h - 60) / D.h), ox = box.x + (box.w - D.w * S) / 2, oy = box.y + (box.h - D.h * S) / 2;
  const cur = s.times.filter(x => t >= x - .05).length - 1; // index of the newest item
  hiOf = id => { let a = 0; (s.items || []).forEach((it, i) => { if (!it.hi || !it.hi.includes(id)) return; const end = i + 1 < s.times.length ? s.times[i + 1] : s.t1; a = Math.max(a, win(t, s.times[i] - .1, end + .1, .3, .3)); }); return a; };
  DYN = { t, s };
  ctx.save(); ctx.translate(ox, oy); ctx.scale(S, S);
  D.parts.forEach(p => {
    if ((p.show != null && s.times[p.show] == null)) return;
    const showT = p.show != null ? s.times[p.show] : -1e9, hideT = p.hide != null && s.times[p.hide] != null ? s.times[p.hide] : 1e9;
    const a = Math.min(prog(t, showT - .05, .4), 1 - prog(t, hideT - .05, .35)); if (a <= 0) return;
    GROW = p.show != null ? prog(t, showT, p.dur || .7) : 1;
    withAlpha(a, () => drawPart(p, p.id ? hiOf(p.id) : 0, S)); GROW = 1;
  });
  (s.items || []).forEach((it, i) => (it.notes || []).forEach(([x, y, str, col]) => at(x, y, pop(t, s.times[i] + .15, .45), () => {
    const fs = 30 / S, w = tw(str, fs, 900) + 26 / S; rr(-w / 2, -fs * .8, w, fs * 1.6, fs * .5); ctx.fillStyle = col || C.good; ctx.fill(); text(str, 0, 2 / S, fs, C.white, 900); })));
  ctx.restore(); hiOf = () => 0;
  return cur;
}

/* ---------- items (equations / bullets) ---------- */
const KIND = { eq: { c: C.ink, w: 800 }, bullet: { c: C.ink, w: 700 }, answer: { c: C.white, w: 900, bg: C.good }, warn: { c: C.bad, w: 800, bg: C.badSoft }, good: { c: C.good, w: 800, bg: C.goodSoft }, note: { c: C.muted, w: 700 } };
function items(s, t, box) {
  const its = s.items || []; if (!its.length) return;
  const shown = s.times.filter(x => t >= x - .05).length; if (!shown) return;
  let size = PORT ? (box === FULLP ? 58 : 50) : box === FULL ? (its.length > 4 ? 52 : 60) : its.length > 7 ? 38 : its.length > 5 ? 42 : 48; let gap = size * .55;
  const blocks = its.map(it => wrap(it.text, size, box.w - 110, (KIND[it.kind || 'eq'] || KIND.eq).w));
  let tot = blocks.reduce((a, b) => a + b.length * size * 1.22 + gap * 1.4, 0);
  while (tot > box.h - 40 && size > 26) { size -= 2; gap = size * .45; tot = blocks.reduce((a, b) => a + b.length * size * 1.22 + size * .5 + gap, 0); }
  let y = box.y + 20;
  its.forEach((it, i) => {
    const lines = wrap(it.text, size, box.w - 110, (KIND[it.kind || 'eq'] || KIND.eq).w), h = lines.length * size * 1.22 + size * .5;
    const k = prog(t, s.times[i] - .05, .4), K = KIND[it.kind || 'eq'] || KIND.eq, cur = i === shown - 1 && t < s.t1 - .3;
    if (k > 0) withAlpha(k, () => {
      const dx = (1 - easeOut(k)) * 30;
      if (K.bg || cur) { rr(box.x + dx, y - 6, box.w, h + 6, 18); ctx.fillStyle = K.bg || '#fff1c2'; ctx.fill(); }
      if (it.kind === 'bullet' || it.kind === 'warn' || it.kind === 'good') { ctx.beginPath(); ctx.arc(box.x + 40 + dx, y + size * .62, size * .2, 0, 7); ctx.fillStyle = K.c === C.white ? C.white : (it.kind === 'warn' ? C.bad : it.kind === 'good' ? C.good : C.accent); ctx.fill(); }
      else if (it.kind !== 'answer' && it.kind !== 'note') { ctx.beginPath(); ctx.arc(box.x + 40 + dx, y + size * .62, size * .46, 0, 7); ctx.fillStyle = cur ? C.accent : C.good; ctx.fill(); text(String(its.slice(0, i + 1).filter(x => !x.kind || x.kind === 'eq').length), box.x + 40 + dx, y + size * .64, size * .52, C.white, 900); }
      lines.forEach((ln, j) => text(ln, box.x + (it.kind === 'answer' ? box.w / 2 : 82) + dx, y + size * .62 + j * size * 1.22, size, K.c, cur && !K.bg ? 900 : K.w, it.kind === 'answer' ? 'center' : 'left'));
      if (it.kind === 'answer') sparkles(box.x + box.w / 2, y + h / 2, 200, t, s.times[i]);
    });
    y += h + gap;
  });
}

/* ---------- chrome ---------- */
function background(t) {
  const g = ctx.createLinearGradient(0, 0, W, H); g.addColorStop(0, C.bg); g.addColorStop(1, C.bg2); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
  for (let i = 0; i < 16; i++) { const x = (i * 263 + 90) % W, y = (i * 191 + 60 + t * 10 * (1 + i % 3)) % H; ctx.beginPath(); ctx.arc(x, y, 10 + (i % 4) * 8, 0, 7); ctx.fillStyle = 'rgba(107,63,196,.05)'; ctx.fill(); }
}
function header(t, s) {
  if (PORT) return headerP(t, s);
  ctx.fillStyle = C.accent; ctx.fillRect(0, 0, W * clamp(t / TL.duration), 8);
  pill(LS.tag, 60 + tw(LS.tag, 24) / 2 + 17, 58, 24, C.soft, C.accent);
  let sz = 50; while (tw(LS.title, sz, 900) > 1150) sz -= 2; text(LS.title, W - 60, 60, sz, C.ink, 900, 'right');
  if (s && s.section) { const a = LS.cover && s === SC[0] && t < s.t0 ? 1 : prog(t, s.t0 - .1, .4); withAlpha(a, () => { const w = tw(s.section, 26) + 44; rr(60, 104, w, 46, 23); ctx.fillStyle = s.section === 'COMMON MISTAKE' ? C.bad : s.section === 'YOUR TURN' ? C.gold : C.accent; ctx.fill(); text(s.section, 60 + w / 2, 128, 26, s.section === 'YOUR TURN' ? C.ink : C.white, 900); }); }
  if (s && s.head) withAlpha(prog(t, s.t0, .4), () => text(s.head, 60 + (s.section ? tw(s.section, 26) + 70 : 0), 128, 34, C.ink, 800, 'left'));
  if (LS.badge) pill(LS.badge, W - 60 - tw(LS.badge, 24) / 2 - 17, 128, 24, C.gold, C.ink);
}
function headerP(t, s) {
  ctx.fillStyle = C.accent; ctx.fillRect(0, 0, W * clamp(t / TL.duration), 10);
  pill(LS.tag, W / 2, 82, 26, C.soft, C.accent);
  let sz = 66; while (tw(LS.title, sz, 900) > 980 && sz > 54) sz -= 2;
  const tl = tw(LS.title, sz, 900) > 980 ? wrap(LS.title, sz, 980, 900) : [LS.title]; tl.forEach((ln, i) => text(ln, W / 2, 170 + i * sz * 1.1 - (tl.length - 1) * sz * .3, sz, C.ink, 900));
  if (s && s.section) { const a = LS.cover && s === SC[0] && t < s.t0 ? 1 : prog(t, s.t0 - .1, .4); withAlpha(a, () => { const w = tw(s.section, 30) + 50; rr(W / 2 - w / 2, 285, w, 54, 27); ctx.fillStyle = s.section === 'COMMON MISTAKE' ? C.bad : s.section === 'YOUR TURN' ? C.gold : C.accent; ctx.fill(); text(s.section, W / 2, 313, 30, s.section === 'YOUR TURN' ? C.ink : C.white, 900); }); }
  if (s && s.head) withAlpha(prog(t, s.t0, .4), () => { let hs = 42; while (tw(s.head, hs, 800) > 980 && hs > 30) hs -= 2; text(s.head, W / 2, 378, hs, C.ink, 800); });
}
const CAPS = TL.lines.map(l => { const words = l.text.split(/\s+/), nW = l.words.length; const times = words.map((_, k) => nW ? l.words[Math.min(nW - 1, Math.floor(k * nW / words.length))].t : l.start); const chunks = []; let cur = []; words.forEach((w, k) => { cur.push(k); if (cur.length >= (PORT ? 6 : 11) || (/[.!?,]$/.test(w) && cur.length >= (PORT ? 3 : 4)) || k === words.length - 1) { chunks.push(cur); cur = []; } }); return { l, words, times, chunks }; });
function captions(t) {
  const cap = CAPS.find((c, i) => t >= c.l.start - .15 && t < (CAPS[i + 1] ? CAPS[i + 1].l.start - .15 : TL.duration)); if (!cap || t > cap.l.end + .5) return;
  let ci = 0; cap.chunks.forEach((ch, i) => { if (t >= cap.times[ch[0]] - .05) ci = i; });
  const ch = cap.chunks[ci], a = Math.min(prog(t, cap.l.start - .15, .2), 1 - prog(t, cap.l.end + .25, .25)), full = ch.map(k => cap.words[k]).join(' ');
  let fs = PORT ? 54 : 44; while (tw(full, fs) > (PORT ? 960 : 1680) && fs > 30) fs -= 2; const cy = PORT ? 1660 : 1012, ch2 = PORT ? 100 : 84;
  withAlpha(a, () => { const w = tw(full, fs) + 80; ctx.save(); ctx.shadowColor = 'rgba(40,20,80,.12)'; ctx.shadowBlur = 24; rr(W / 2 - w / 2, cy - ch2 / 2, w, ch2, 30); ctx.fillStyle = 'rgba(255,255,255,.96)'; ctx.fill(); ctx.restore();
    let x = W / 2 - tw(full, fs) / 2; ch.forEach(k => { text(cap.words[k], x, cy, fs, t >= cap.times[k] - .02 ? C.accent : C.ink, 800, 'left'); x += tw(cap.words[k] + ' ', fs); }); });
}
function countdown(t, s, cx, cy) {
  if (!s.pause || !L.pause) return; const a0 = E('pause') + .2, a1 = PAUSE_END - .2;
  if (t < T('pause') || t > a1 + .3) return;
  withAlpha(win(t, T('pause'), a1 + .3, .25, .3), () => at(cx, cy, pop(t, T('pause'), .5), () => {
    ctx.save(); ctx.shadowColor = 'rgba(179,64,46,.35)'; ctx.shadowBlur = 30; pill('❚❚  PAUSE & TRY IT', 0, 0, 34, C.bad, C.white, 34, 80); ctx.restore();
    if (t > a0) { const per = (a1 - a0) / 3, k = Math.floor((t - a0) / per), n = 3 - clamp(k, 0, 2), f = ((t - a0) % per) / per;
      ctx.lineWidth = 14; ctx.strokeStyle = C.soft; ctx.beginPath(); ctx.arc(0, 150, 70, 0, 7); ctx.stroke(); ctx.strokeStyle = C.accent; ctx.beginPath(); ctx.arc(0, 150, 70, -Math.PI / 2, -Math.PI / 2 + Math.PI * 2 * (1 - f)); ctx.stroke();
      at(0, 152, backOut(clamp(f * 3)), () => text(String(n), 0, 0, 84, C.ink, 900)); }
  }));
}
function cta(t) {
  const a = prog(t, tCta - .1, .5); if (a <= 0) return;
  if (PORT) return withAlpha(a, () => { ctx.fillStyle = 'rgba(246,245,251,.92)'; ctx.fillRect(0, 260, W, 1320);
    at(W / 2, 900, lerp(.92, 1, easeOut(prog(t, tCta - .1, .5))), () => { card(-460, -440, 920, 880, 56); const K = LS.cta;
      text(K.top, 0, -300, 56, C.ink, 900); let bs = 110; while (tw(K.big, bs, 900) > 820) bs -= 4; text(K.big, 0, -170, bs, C.accent, 900);
      wrap(K.sub, 38, 800).forEach((ln, i) => text(ln, 0, -40 + i * 50, 38, C.muted, 700));
      const b = 1 + .04 * Math.sin(t * 6); at(0, 170, b, () => pill('▶  Link in description', 0, 0, 46, C.accent, C.white, 50, 110));
      text(K.foot || 'Full tutorial on the channel', 0, 330, 34, C.muted, 700); }); });
  withAlpha(a, () => { ctx.fillStyle = 'rgba(246,245,251,.9)'; ctx.fillRect(0, 160, W, 790);
    at(W / 2, 560, lerp(.92, 1, easeOut(prog(t, tCta - .1, .5))), () => { card(-640, -320, 1280, 640, 50);
      const K = LS.cta || { top: 'Practice more Circuit Lab', big: 'CIRCUIT LAB CHALLENGE', sub: '44 Shorts + free interactive games · no sign-up' };
      text(K.top, 0, -200, 60, C.ink, 900);
      let bs = 84; while (tw(K.big, bs, 900) > 1180) bs -= 4; text(K.big, 0, -100, bs, C.accent, 900);
      text(K.sub, 0, 0, 38, C.muted, 700);
      const b = 1 + .04 * Math.sin(t * 6); at(0, 130, b, () => pill('▶  Links in the description', 0, 0, 44, C.accent, C.white, 50, 104));
      text('pinkdragon09.github.io/kids_learning_games', 0, 240, 32, C.muted, 700); }); });
}

/* ---------- frame ---------- */
const DIAGP = { x: 50, y: 410, w: 980, h: 700 }, ITEMSP = { x: 80, y: 1135, w: 920, h: 450 }, FULLP = { x: 90, y: 430, w: 900, h: 1120 };
const LEFT = { x: 60, y: 175, w: 900, h: 770 }, RIGHT = { x: 1000, y: 185, w: 860, h: 760 }, TOP = { x: 60, y: 170, w: 1800, h: 440 }, BELOW = { x: 120, y: 630, w: 1680, h: 320 }, FULL = { x: 160, y: 200, w: 1600, h: 740 };
function scene(s, t) {
  const a = LS.cover && s === SC[0] && t < s.t0 ? 1 : win(t, s.t0 - .2, s.t1 + .05, .35, .3); if (a <= 0) return;   // cover: first scene already on screen at t = 0 (Short preview frame)
  if (PORT) return withAlpha(a, () => {
    if (s.diagram) { card(DIAGP.x, DIAGP.y, DIAGP.w, DIAGP.h); diagram(s, t, DIAGP); items(s, t, ITEMSP); } else items(s, t, FULLP);
    const pa = s.pauseAt || [W / 2, 1600]; if (L.pause && t >= E('pause') + .8) countdown(t, s, pa[0], pa[1]);
  });
  withAlpha(a, () => {
    if (s.diagram && s.wide) { card(TOP.x, TOP.y, TOP.w, TOP.h); diagram(s, t, TOP); items(s, t, BELOW); }
    else if (s.diagram) { card(LEFT.x, LEFT.y, LEFT.w, LEFT.h); diagram(s, t, LEFT); items(s, t, RIGHT); }
    else items(s, t, FULL);
    if (s.pauseAt) countdown(t, s, s.pauseAt[0], s.pauseAt[1]); else countdown(t, s, s.diagram && !s.wide ? RIGHT.x + RIGHT.w / 2 : W / 2, s.diagram && !s.wide ? 600 : s.wide ? 720 : 620);
  });
}
window.renderAt = t => {
  ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha = 1; background(t);
  const s = SC.filter(x => t >= x.t0 - .2).pop() || SC[0];
  SC.forEach(x => { if ((LS.cover && x === SC[0] && t < x.t0) || (t >= x.t0 - .25 && t < x.t1 + .1)) scene(x, t); });
  header(t, s); cta(t); captions(t);
};
window.frameJPEG = q => cv.toDataURL('image/jpeg', q || .92);
const sfx = [];
SC.forEach(s => { sfx.push([s.t0, 'whoosh']); s.times.forEach((x, i) => sfx.push([x, s.items[i].kind === 'answer' ? 'chime' : s.items[i].kind === 'warn' ? 'buzz' : 'pop'])); });
if (L.pause) { sfx.push([T('pause'), 'boing']); const a0 = E('pause') + .2, a1 = PAUSE_END - .2; [0, 1, 2].forEach(k => sfx.push([a0 + k * (a1 - a0) / 3, 'tick'])); }
sfx.push([tCta + .1, 'chime']);
window.SFX = sfx.filter(([x]) => x > 0 && x < TL.duration).map(([x, kind]) => ({ t: +x.toFixed(3), kind }));
const params = new URLSearchParams(location.search);
if (params.has('render')) document.body.classList.add('render');
else {
  const voice = document.getElementById('voice'); let st = null; window.renderAt(params.has('t') ? +params.get('t') : 8);
  document.getElementById('play').onclick = () => { document.body.classList.add('playing'); voice.currentTime = 0; voice.play().catch(() => {}); st = performance.now();
    (function loop() { const t = voice.paused || !isFinite(voice.duration) ? (performance.now() - st) / 1000 : voice.currentTime; window.renderAt(Math.min(t, TL.duration)); if (t < TL.duration) requestAnimationFrame(loop); else document.body.classList.remove('playing'); })(); };
}
})();
