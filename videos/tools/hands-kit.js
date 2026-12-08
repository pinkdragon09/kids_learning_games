/* hands-kit.js: shared drawing kit for the Circuit Lab hands-on lab videos (lab-NN-*, 1920x1080).
   Load after timeline.js and before the video's lab.js. Everything is drawn from the time alone (renderAt(t)),
   with cue times taken from the Whisper word timings, so re-recording a line re-syncs the animation.
   Generalized from lab-multimeter/animation.html: helpers, digital hands, probes, a multimeter, a breadboard
   with hole coordinates, parts drawn as they look, a magnifier lens for close-ups, captions with a pause countdown,
   cards for mistakes / recap / end screen, and the boot code that render.py drives. */
const TL = window.TIMELINE;
const W = 1920, H = 1080;
const cv = document.getElementById('c'), ctx = cv.getContext('2d');
const C = {
  bg: '#f4f8f6', bg2: '#e3f1eb', ink: '#14302a', muted: '#58706a', line: '#d3e3dc',
  accent: '#176851', soft: '#dcefe7', white: '#ffffff', wire: '#2b3b37',
  res: '#d0476b', resSoft: '#fbe3ea', amp: '#e69b00', ampSoft: '#fff3dc',
  volt: '#2f74d0', voltSoft: '#e1ecfb', good: '#1a7f4b', bad: '#b3402e', badSoft: '#fbe5e1', gold: '#f2b705',
  red: '#d0342c', black: '#262b2a', blue: '#2f6fd0', skin: '#f5c7a1', skinLine: '#c98a5a', sleeve: '#4f7bd9', cuff: '#3d63b8',
  lcd: '#c5d6b3', lcdInk: '#1d2b22', metal: '#b9c2c6', lead: '#9aa5a3', board: '#f7f5ee', boardEdge: '#dcd6c4'
};
const FONT = 'ui-rounded, "SF Pro Rounded", "Avenir Next", system-ui, sans-serif';
const MONO = 'ui-monospace, "SF Mono", Menlo, monospace';
const RAD = Math.PI / 180;

/* ---------- timing ---------- */
const L = Object.fromEntries(TL.lines.map(l => [l.id, l]));
const T = id => L[id].start, E = id => L[id].end;
function wt(id, re, n = 0, frac = 0) {   // time of the n-th word matching re in line id, or a fraction of the line
  const hits = L[id].words.filter(w => re.test(w.w));
  return hits.length ? hits[Math.min(n, hits.length - 1)].t : L[id].start + frac * (L[id].end - L[id].start);
}
const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
const prog = (t, t0, d) => d <= 0 ? (t >= t0 ? 1 : 0) : clamp((t - t0) / d);
const lerp = (a, b, k) => a + (b - a) * k;
const easeOut = x => 1 - Math.pow(1 - x, 3);
const easeInOut = x => x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2;
const backOut = x => { const c1 = 1.9, c3 = c1 + 1; return x <= 0 ? 0 : 1 + c3 * Math.pow(x - 1, 3) + c1 * Math.pow(x - 1, 2); };
const pop = (t, t0, d = .45) => backOut(prog(t, t0, d));
const win = (t, a, b, fi = .35, fo = .35) => Math.min(prog(t, a, fi), 1 - prog(t, b - fo, fo));
const span = (t, a, b) => t >= a && t < b;
// scene window from line a's start to line b's start
const sceneA = (t, a, b) => win(t, T(a) - .1, T(b) - .1, .3, .4);
// step value from a sorted event list [[time, value], ...]
function stepAt(ev, t) { let v = ev[0][1]; ev.forEach(e => { if (t >= e[0]) v = e[1]; }); return v; }

/* ---------- drawing primitives ---------- */
function rr(x, y, w, h, r) {
  r = Math.min(r, w / 2, h / 2);
  ctx.beginPath(); ctx.moveTo(x + r, y); ctx.arcTo(x + w, y, x + w, y + h, r);
  ctx.arcTo(x + w, y + h, x, y + h, r); ctx.arcTo(x, y + h, x, y, r); ctx.arcTo(x, y, x + w, y, r); ctx.closePath();
}
function text(s, x, y, size, color = C.ink, weight = 800, align = 'center', font = FONT) {
  ctx.font = `${weight} ${size}px ${font}`; ctx.fillStyle = color;
  ctx.textAlign = align; ctx.textBaseline = 'middle'; ctx.fillText(s, x, y);
}
function tw(s, size, weight = 800) { ctx.font = `${weight} ${size}px ${FONT}`; return ctx.measureText(s).width; }
function withAlpha(a, fn) { if (a <= 0.001) return; ctx.save(); ctx.globalAlpha *= clamp(a); fn(); ctx.restore(); }
function at(x, y, s, fn) { if (s <= 0.001) return; ctx.save(); ctx.translate(x, y); ctx.scale(s, s); fn(); ctx.restore(); }
function pill(s, x, y, size, bg, fg, padX = size * .7, h = size * 1.8, align = 'center') {
  const w = tw(s, size) + padX * 2, x0 = align === 'left' ? x : x - w / 2;
  rr(x0, y - h / 2, w, h, h / 2); ctx.fillStyle = bg; ctx.fill(); text(s, x0 + w / 2, y + size * .04, size, fg);
  return w;
}
function card(x, y, w, h, r = 28, fill = C.white) {
  ctx.save(); ctx.shadowColor = 'rgba(10,50,40,.12)'; ctx.shadowBlur = 30; ctx.shadowOffsetY = 8;
  rr(x, y, w, h, r); ctx.fillStyle = fill; ctx.fill(); ctx.restore();
}
function star(r, color) {
  ctx.beginPath();
  for (let i = 0; i < 10; i++) { const a = i * Math.PI / 5 - Math.PI / 2, rad = i % 2 ? r * .42 : r; ctx.lineTo(Math.cos(a) * rad, Math.sin(a) * rad); }
  ctx.closePath(); ctx.fillStyle = color; ctx.fill();
}
function sparkles(x, y, r, t, t0, n = 8) {
  const k = prog(t, t0, .9); if (k <= 0 || k >= 1) return;
  for (let i = 0; i < n; i++) {
    const a = i / n * Math.PI * 2 + .3, d = r * (.6 + .7 * easeOut(k));
    withAlpha(1 - k, () => at(x + Math.cos(a) * d, y + Math.sin(a) * d, 1 - k * .5, () => star(14, C.gold)));
  }
}
function wire(pts, color = C.wire, lw = 9) {
  ctx.strokeStyle = color; ctx.lineWidth = lw; ctx.lineCap = 'round'; ctx.lineJoin = 'round';
  ctx.beginPath(); pts.forEach(([x, y], i) => i ? ctx.lineTo(x, y) : ctx.moveTo(x, y)); ctx.stroke();
}
function flow(pts, t, speed, r = 8, spacing = 54, color = C.amp) {
  const seg = []; let tot = 0;
  for (let i = 0; i < pts.length - 1; i++) { const l = Math.hypot(pts[i + 1][0] - pts[i][0], pts[i + 1][1] - pts[i][1]); seg.push(l); tot += l; }
  const off = ((t * speed) % spacing + spacing) % spacing;
  ctx.fillStyle = color;
  for (let d = off; d < tot; d += spacing) {
    let k = 0, acc = 0; while (k < seg.length - 1 && acc + seg[k] < d) { acc += seg[k]; k++; }
    const f = (d - acc) / seg[k];
    ctx.beginPath(); ctx.arc(pts[k][0] + (pts[k + 1][0] - pts[k][0]) * f, pts[k][1] + (pts[k + 1][1] - pts[k][1]) * f, r, 0, 7); ctx.fill();
  }
}
function badge(s, x, y, size, color, bg, a = 1) { withAlpha(a, () => pill(s, x, y, size, bg, color, size * .55, size * 1.7)); }
function check(x, y, s, color = C.good) {
  ctx.strokeStyle = color; ctx.lineWidth = 9 * s; ctx.lineCap = 'round'; ctx.lineJoin = 'round';
  ctx.beginPath(); ctx.moveTo(x - 20 * s, y); ctx.lineTo(x - 5 * s, y + 16 * s); ctx.lineTo(x + 24 * s, y - 18 * s); ctx.stroke();
}
function cross(x, y, s, color = C.bad) {
  ctx.strokeStyle = color; ctx.lineWidth = 9 * s; ctx.lineCap = 'round';
  ctx.beginPath(); ctx.moveTo(x - 18 * s, y - 18 * s); ctx.lineTo(x + 18 * s, y + 18 * s); ctx.moveTo(x + 18 * s, y - 18 * s); ctx.lineTo(x - 18 * s, y + 18 * s); ctx.stroke();
}
function ring(x, y, r, color, lw = 8) { ctx.lineWidth = lw; ctx.strokeStyle = color; ctx.beginPath(); ctx.arc(x, y, r, 0, 7); ctx.stroke(); }
function arrowLine(x1, y1, x2, y2, color, lw = 7, head = 22) {
  wire([[x1, y1], [x2, y2]], color, lw);
  const a = Math.atan2(y2 - y1, x2 - x1);
  ctx.fillStyle = color; ctx.beginPath(); ctx.moveTo(x2 + Math.cos(a) * 6, y2 + Math.sin(a) * 6);
  ctx.lineTo(x2 - Math.cos(a - .45) * head, y2 - Math.sin(a - .45) * head); ctx.lineTo(x2 - Math.cos(a + .45) * head, y2 - Math.sin(a + .45) * head);
  ctx.closePath(); ctx.fill();
}
function glow(x, y, r, color = '255,214,80', a = 1) {
  withAlpha(a, () => {
    const g = ctx.createRadialGradient(x, y, r * .1, x, y, r); g.addColorStop(0, `rgba(${color},.8)`); g.addColorStop(1, `rgba(${color},0)`);
    ctx.fillStyle = g; ctx.beginPath(); ctx.arc(x, y, r, 0, 7); ctx.fill();
  });
}

/* ---------- the digital hands ---------- */
// local frame: fingers point along +x. 'grip' wraps a rod on the x axis; 'point' has the index fingertip at (112, 0);
// 'pinch' holds something small between thumb and index at (104, 0).
function skinShape(fn) { fn(); ctx.fillStyle = C.skin; ctx.fill(); ctx.lineWidth = 4; ctx.strokeStyle = C.skinLine; ctx.stroke(); }
function hand(pose) {
  rr(-200, -44, 120, 88, 22); ctx.fillStyle = C.sleeve; ctx.fill();
  rr(-96, -47, 22, 94, 9); ctx.fillStyle = C.cuff; ctx.fill();
  if (pose === 'grip') {
    skinShape(() => rr(-80, -46, 92, 92, 36));
    for (let i = 0; i < 4; i++) skinShape(() => rr(-54 + i * 23, -40, 22, 78, 11));
    skinShape(() => { ctx.beginPath(); ctx.ellipse(14, -36, 34, 14, -.15, 0, 7); });
  } else if (pose === 'pinch') {
    skinShape(() => rr(-80, -40, 90, 88, 34));
    skinShape(() => rr(-4, 18, 42, 22, 11)); skinShape(() => rr(-6, 34, 36, 20, 10));
    skinShape(() => rr(-2, -6, 108, 26, 13));                                   // index
    skinShape(() => { ctx.beginPath(); ctx.ellipse(58, -24, 50, 14, .22, 0, 7); });   // thumb meets the index tip
  } else {
    skinShape(() => rr(-80, -40, 90, 88, 34));
    skinShape(() => rr(-4, 16, 46, 22, 11)); skinShape(() => rr(-6, 34, 40, 20, 10));
    skinShape(() => rr(-2, -14, 116, 28, 14));
    skinShape(() => { ctx.beginPath(); ctx.ellipse(-16, -42, 30, 13, -.2, 0, 7); });
  }
}
// (x, y) is the working point: the fingertip for 'point', the pinch point for 'pinch', the rod centre for 'grip'
function handAt(x, y, ang, pose, a = 1, s = .95) {
  withAlpha(a, () => {
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s);
    if (pose === 'point') ctx.translate(-112, 0); if (pose === 'pinch') ctx.translate(-104, 0);
    hand(pose); ctx.restore();
  });
}
// a hand that comes in, works, and leaves: [[t0, t1, x0, y0, x1, y1, ang, pose], ...] (moves x0,y0 -> x1,y1 over the window)
function handTrack(t, moves, s = .95) {
  moves.forEach(([t0, t1, x0, y0, x1, y1, ang, pose]) => {
    const a = win(t, t0 - .3, t1 + .3, .3, .3); if (a <= 0) return;
    const k = easeInOut(prog(t, t0, Math.max(.3, t1 - t0)));
    handAt(lerp(x0, x1, k), lerp(y0, y1, k), ang * RAD, pose, a, s);
  });
}
// keyframe track for something carried around: keys [[time, name], ...] over places P = {name: [x, y, angDeg]}
function track(keys, P, t, move = .75, hop = 60) {
  let i = 0; keys.forEach((e, k) => { if (t >= e[0]) i = k; });
  const cur = keys[i], prev = keys[Math.max(0, i - 1)], k = i === 0 ? 1 : easeInOut(prog(t, cur[0], move));
  const a = P[prev[1]], b = P[cur[1]];
  let da = b[2] - a[2]; if (da > 180) da -= 360; if (da < -180) da += 360;
  return { x: lerp(a[0], b[0], k), y: lerp(a[1], b[1], k) - hop * Math.sin(Math.PI * k) * (i ? 1 : 0), ang: (a[2] + da * k) * RAD,
           held: lerp(prev[2] ?? 1, cur[2] ?? 1, k), name: cur[1], arrived: k >= 1 };
}

/* ---------- probes, plugs and cables ---------- */
const PROBE_LEN = 280;
function probe(p, color) {
  ctx.save(); ctx.translate(p.x, p.y); ctx.rotate(p.ang);
  ctx.fillStyle = C.metal; ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(-72, -6); ctx.lineTo(-72, 6); ctx.closePath(); ctx.fill();
  rr(-86, -24, 14, 48, 6); ctx.fillStyle = color; ctx.fill();
  rr(-PROBE_LEN, -17, PROBE_LEN - 86, 34, 17); ctx.fillStyle = color; ctx.fill();
  rr(-PROBE_LEN + 20, -11, 150, 6, 3); ctx.fillStyle = 'rgba(255,255,255,.25)'; ctx.fill();
  ctx.restore();
}
const probeTail = p => [p.x - PROBE_LEN * Math.cos(p.ang), p.y - PROBE_LEN * Math.sin(p.ang)];
function probeHand(p, a = 1) { if (p.held > .02) handAt(p.x - 170 * Math.cos(p.ang), p.y - 170 * Math.sin(p.ang), p.ang, 'grip', a * clamp(p.held * 1.4)); }
function plug(x, y, color) {
  rr(x - 18, y - 34, 36, 64, 10); ctx.fillStyle = color; ctx.fill();
  rr(x - 12, y - 30, 8, 52, 4); ctx.fillStyle = 'rgba(255,255,255,.2)'; ctx.fill();
}
function cable(px, py, p, color) {
  const [tx, ty] = probeTail(p), dx = Math.cos(p.ang), dy = Math.sin(p.ang);
  ctx.strokeStyle = color; ctx.lineWidth = 10; ctx.lineCap = 'round';
  ctx.beginPath(); ctx.moveTo(px, py + 28); ctx.bezierCurveTo(px, py + 190, tx - dx * 200, ty - dy * 200, tx, ty); ctx.stroke();
}

/* ---------- multimeter (drawn in its own frame: body 196..644 x 186..936, centre x 420) ---------- */
const MM = { MX: 420, DY: 585, KNOB: 88, JY: 850, JACK: { '10A': 270, 'mA': 360, 'COM': 480, 'VΩ': 570 } };
function dcSym(x, y, s = 1, color) {
  ctx.fillStyle = color; ctx.fillRect(x, y - 6 * s, 26 * s, 3.5 * s);
  for (let k = 0; k < 3; k++) ctx.fillRect(x + k * 10 * s, y + 2 * s, 6 * s, 3.5 * s);
}
function beepSym(x, y, s, color) {
  ctx.strokeStyle = color; ctx.lineWidth = 3.5 * s; ctx.lineCap = 'round';
  ctx.beginPath(); ctx.arc(x - 8 * s, y, 4 * s, 0, 7); ctx.fillStyle = color; ctx.fill();
  for (let k = 1; k <= 3; k++) { ctx.beginPath(); ctx.arc(x - 8 * s, y, 7 * k * s, -.7, .7); ctx.stroke(); }
}
function diodeSym(x, y, s, color) {   // small diode symbol: triangle pointing right into a bar
  ctx.fillStyle = color; ctx.strokeStyle = color; ctx.lineWidth = 3.5 * s;
  ctx.beginPath(); ctx.moveTo(x - 22 * s, y); ctx.lineTo(x - 12 * s, y); ctx.stroke();
  ctx.beginPath(); ctx.moveTo(x - 12 * s, y - 10 * s); ctx.lineTo(x + 4 * s, y); ctx.lineTo(x - 12 * s, y + 10 * s); ctx.closePath(); ctx.fill();
  ctx.fillRect(x + 4 * s, y - 10 * s, 3.5 * s, 20 * s);
  ctx.beginPath(); ctx.moveTo(x + 7 * s, y); ctx.lineTo(x + 18 * s, y); ctx.stroke();
}
// pos: [[main, sub, sym], ...] around the dial (sym: 'dc' | 'beep' | 'diode' | ''); d: dial position (float);
// r: {digits, mode, unit, beep}; opts: {hlJack: name, hlColor, fuse: 'ok'|'blown'|undefined, open: 0..1}
function drawMeter(pos, d, r, opts = {}) {
  const { MX, DY, KNOB, JY, JACK } = MM, n = pos.length - 1;
  ctx.save(); ctx.shadowColor = 'rgba(10,50,40,.22)'; ctx.shadowBlur = 36; ctx.shadowOffsetY = 12;
  rr(196, 186, 448, 750, 50); ctx.fillStyle = C.gold; ctx.fill(); ctx.restore();
  rr(222, 212, 396, 698, 34); ctx.fillStyle = '#2c3a37'; ctx.fill();
  rr(250, 240, 340, 150, 16); ctx.fillStyle = C.lcd; ctx.fill();
  ctx.lineWidth = 6; ctx.strokeStyle = '#94a888'; rr(250, 240, 340, 150, 16); ctx.stroke();
  if (r.mode) text(r.mode, 268, 266, 20, C.lcdInk, 900, 'left');
  if (r.digits) {
    const ol = r.digits === 'OL';
    text(r.digits, 520, 330, 78, ol ? C.bad : C.lcdInk, 900, 'right', MONO);
    if (r.unit) text(r.unit, 530, 345, 32, C.lcdInk, 900, 'left');
  }
  if (r.beep) beepSym(560, 270, 1.1, C.lcdInk);
  ctx.beginPath(); ctx.arc(MX, DY, 122, 0, 7); ctx.fillStyle = '#3d4d4a'; ctx.fill();
  const sel = Math.round(d), angOf = i => (-198 + 216 * i / n) * RAD;
  pos.forEach(([main, sub, sym], i) => {
    const ang = angOf(i), x = MX + Math.cos(ang) * 160, y = DY + Math.sin(ang) * 160;
    const color = i === sel && Math.abs(d - sel) < .02 && i ? C.gold : C.white;
    if (sym === 'beep') { beepSym(x, y, 1.3, color); return; }
    if (sym === 'diode') { diodeSym(x, y, 1.3, color); return; }
    const mw = tw(main, 26, 900), sw = sym === 'dc' ? 30 : 0, x0 = x - (mw + sw) / 2;
    text(main, x0, y - (sub ? 8 : 0), 26, color, 900, 'left');
    if (sym === 'dc') dcSym(x0 + mw + 5, y - (sub ? 8 : 0), 1, color);
    if (sub) text(sub, x, y + 16, 18, color === C.white ? '#9fb3ad' : color, 800);
  });
  const ang = lerp(angOf(0), angOf(n), d / n);
  ctx.beginPath(); ctx.arc(MX, DY, KNOB, 0, 7); ctx.fillStyle = '#1b2321'; ctx.fill();
  ctx.save(); ctx.translate(MX, DY); ctx.rotate(ang);
  rr(-26, -24, 110, 48, 24); ctx.fillStyle = '#334340'; ctx.fill();
  ctx.fillStyle = C.white; ctx.beginPath(); ctx.moveTo(KNOB - 2, 0); ctx.lineTo(KNOB - 30, -12); ctx.lineTo(KNOB - 30, 12); ctx.closePath(); ctx.fill();
  ctx.restore();
  Object.entries(JACK).forEach(([name, x]) => {
    text(name, x, JY - 50, 22, name === 'COM' ? '#cfd8d5' : '#ff8f87', 900);
    ctx.beginPath(); ctx.arc(x, JY, 26, 0, 7); ctx.fillStyle = name === 'COM' ? '#111' : C.red; ctx.fill();
    ctx.beginPath(); ctx.arc(x, JY, 13, 0, 7); ctx.fillStyle = '#0b0f0e'; ctx.fill();
  });
  if (opts.hlJack) withAlpha(opts.hlA ?? 1, () => ring(JACK[opts.hlJack], JY, 40, opts.hlColor || C.amp));
  return { knobAng: ang };
}
const dialAngle = (pos, d) => lerp(-198, 18, d / (pos.length - 1)) * RAD;
// pointing hand on the knob while the dial turns
function dialHand(pos, d, a) { if (a <= 0) return; const ang = dialAngle(pos, d), r = MM.KNOB - 22; handAt(MM.MX + Math.cos(ang) * r, MM.DY + Math.sin(ang) * r, ang + Math.PI / 2, 'point', a, .9); }
// smooth dial position from events [[time, index], ...]
function dialFrom(ev, t, dur = .6) {
  let i = 0; ev.forEach((e, k) => { if (t >= e[0]) i = k; });
  return i === 0 ? ev[0][1] : lerp(ev[i - 1][1], ev[i][1], easeInOut(prog(t, ev[i][0], dur)));
}
const dialTurning = (ev, t) => ev.slice(1).reduce((m, e) => Math.max(m, win(t, e[0] - .5, e[0] + 1, .3, .3)), 0);

/* ---------- breadboard ---------- */
// numbered rows are vertical strips of five holes (a-e above the centre gap, f-j below); rails run along the top and bottom.
function makeBoard(x0, y0, n, p = 40, bottom = true) {
  const B = { x0, y0, n, p };
  B.w = (n + 2) * p; B.h = 15 * p;
  B.cx = c => x0 + (c + .5) * p;                                         // column (row number) 1..n -> x
  const ys = { tp: 1, tm: 2, a: 4, b: 5, c: 6, d: 7, e: 8, f: 10, g: 11, h: 12, i: 13, j: 14, bp: 15.6, bm: 16.6 };
  B.hy = r => y0 + ys[r] * p - p * .3;                                    // hole letter -> y
  B.h = ((bottom ? ys.bm : ys.j) + .9) * p;
  B.hole = (c, r) => [B.cx(c), B.hy(r)];
  B.rail = (which, c) => [B.cx(c), B.hy(which)];                         // which: tp tm (top +, top −) bp bm (bottom +, bottom −)
  B.draw = (opts = {}) => {
    ctx.save(); ctx.shadowColor = 'rgba(10,50,40,.16)'; ctx.shadowBlur = 24; ctx.shadowOffsetY = 8;
    rr(x0, y0, B.w, B.h, 18); ctx.fillStyle = C.board; ctx.fill(); ctx.restore();
    ctx.lineWidth = 3; ctx.strokeStyle = C.boardEdge; rr(x0, y0, B.w, B.h, 18); ctx.stroke();
    // rail stripes
    [['tp', C.red, -.62], ['tm', C.blue, .62], ['bp', C.red, -.62], ['bm', C.blue, .62]].slice(0, bottom ? 4 : 2).forEach(([r, col, off]) => {
      wire([[B.cx(1) - p * .4, B.hy(r) + off * p], [B.cx(n) + p * .4, B.hy(r) + off * p]], col, 4);
    });
    text('+', x0 + p * .45, B.hy('tp'), p * .7, C.red, 900); text('−', x0 + p * .45, B.hy('tm'), p * .7, C.blue, 900);
    if (bottom) { text('+', x0 + p * .45, B.hy('bp'), p * .7, C.red, 900); text('−', x0 + p * .45, B.hy('bm'), p * .7, C.blue, 900); }
    // centre gap
    rr(B.cx(1) - p * .5, (B.hy('e') + B.hy('f')) / 2 - p * .28, n * p, p * .56, p * .2); ctx.fillStyle = C.boardEdge; ctx.fill();
    // strip highlights (behind the holes)
    (opts.strips || []).forEach(([c, half, col, a]) => withAlpha(a ?? 1, () => {
      const r0 = half === 'top' ? 'a' : 'f', r1 = half === 'top' ? 'e' : 'j';
      rr(B.cx(c) - p * .42, B.hy(r0) - p * .42, p * .84, B.hy(r1) - B.hy(r0) + p * .84, p * .3); ctx.fillStyle = col; ctx.fill();
    }));
    (opts.rails || []).forEach(([r, col, a]) => withAlpha(a ?? 1, () => {
      rr(B.cx(1) - p * .45, B.hy(r) - p * .38, (n - 1) * p + p * .9, p * .76, p * .3); ctx.fillStyle = col; ctx.fill();
    }));
    ctx.fillStyle = '#3b4744';
    const hs = p * .3;
    for (let c = 1; c <= n; c++) {
      ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j'].forEach(r => ctx.fillRect(B.cx(c) - hs / 2, B.hy(r) - hs / 2, hs, hs));
      (bottom ? ['tp', 'tm', 'bp', 'bm'] : ['tp', 'tm']).forEach(r => { if ((c - 1) % 6 !== 5) ctx.fillRect(B.cx(c) - hs / 2, B.hy(r) - hs / 2, hs, hs); });
      text(String(c), B.cx(c), B.hy('a') - p * .72, p * .38, C.muted, 800);
    }
  };
  return B;
}
// a hole being filled: small dark ring so a lead end looks seated
function seat(x, y, s = 1) { ctx.beginPath(); ctx.arc(x, y, 7 * s, 0, 7); ctx.fillStyle = '#7f8b88'; ctx.fill(); }

/* ---------- parts (top view on the board) ---------- */
// axial resistor between two points with its body centred; bands default 330 Ω (orange orange brown gold)
function resistor(x1, y1, x2, y2, opts = {}) {
  const cx = (x1 + x2) / 2 + (opts.dx || 0), cy = (y1 + y2) / 2 + (opts.dy || 0), ang = Math.atan2(y2 - y1, x2 - x1), s = opts.s || 1;
  wire([[x1, y1], [cx, cy], [x2, y2]], C.lead, 5 * s);
  ctx.save(); ctx.translate(cx, cy); ctx.rotate(ang); ctx.scale(s, s);
  rr(-48, -17, 96, 34, 17); ctx.fillStyle = '#e9cf9b'; ctx.fill(); ctx.lineWidth = 3; ctx.strokeStyle = '#c4a46a'; ctx.stroke();
  (opts.bands || ['#e8731a', '#e8731a', '#7a4a22', '#d6a72c']).forEach((c, i) => { ctx.fillStyle = c; ctx.fillRect(-30 + i * 15 + (i === 3 ? 10 : 0), -17, 9, 34); });
  ctx.restore();
  if (opts.seat !== false) { seat(x1, y1); seat(x2, y2); }
}
// LED from the top: dome between its legs; p1 = long leg (+), p2 = short leg (−, flat side)
function ledTop(x1, y1, x2, y2, color = '#e8413a', lit = 0, opts = {}) {
  const cx = (x1 + x2) / 2 + (opts.dx || 0), cy = (y1 + y2) / 2 + (opts.dy ?? -26), ang = Math.atan2(y2 - y1, x2 - x1);
  wire([[x1, y1], [cx - Math.cos(ang) * 10, cy - Math.sin(ang) * 10]], C.lead, 5);
  wire([[x2, y2], [cx + Math.cos(ang) * 10, cy + Math.sin(ang) * 10]], C.lead, 5);
  if (lit > 0) glow(cx, cy, 120, '255,90,70', lit);
  ctx.save(); ctx.translate(cx, cy); ctx.rotate(ang);
  ctx.beginPath(); ctx.arc(0, 0, 30, -Math.PI * .38, Math.PI * .38, true); ctx.closePath();   // flat edge on the + x (cathode) side
  ctx.fillStyle = lit > .3 ? '#ff7a6b' : color; ctx.fill(); ctx.lineWidth = 3; ctx.strokeStyle = 'rgba(0,0,0,.25)'; ctx.stroke();
  ctx.beginPath(); ctx.arc(-8, -8, 9, 0, 7); ctx.fillStyle = 'rgba(255,255,255,.45)'; ctx.fill();
  ctx.restore();
  if (opts.seat !== false) { seat(x1, y1); seat(x2, y2); }
}
// LED from the side, standing up: base at (x, y); long leg on the left (+). bend: 0..1 legs straight
function ledSide(x, y, s = 1, color = '#e8413a', lit = 0, opts = {}) {
  at(x, y, s, () => {
    if (lit > 0) glow(0, -90, 150, '255,90,70', lit);
    wire([[-14, 0], [-14, opts.longLen || 150]], C.lead, 6); wire([[14, 0], [14, opts.shortLen || 110]], C.lead, 6);
    ctx.beginPath(); ctx.moveTo(-34, 0); ctx.lineTo(-34, -90); ctx.arc(0, -90, 34, Math.PI, 0); ctx.lineTo(34, 0); ctx.closePath();
    ctx.fillStyle = lit > .3 ? '#ff7a6b' : color; ctx.fill();
    rr(-42, -8, 84, 16, 5); ctx.fill();
    ctx.fillStyle = 'rgba(0,0,0,.25)'; ctx.fillRect(34, -10, 8, 20);                // the flat side on the rim, at the short leg
    ctx.beginPath(); ctx.ellipse(-14, -96, 8, 22, 0, 0, 7); ctx.fillStyle = 'rgba(255,255,255,.4)'; ctx.fill();
    if (opts.labels) { text('+ long leg', -24, (opts.longLen || 150) + 30, 30, C.red, 900, 'right'); text('− short leg', 24, (opts.shortLen || 110) + 30, 30, C.ink, 900, 'left'); }
  });
}
// jumper wire with metal pins, arcing up between holes
function jumper(x1, y1, x2, y2, color, lift = 40, a = 1) {
  withAlpha(a, () => {
    const mx = (x1 + x2) / 2, my = (y1 + y2) / 2 - lift;
    ctx.strokeStyle = 'rgba(0,0,0,.12)'; ctx.lineWidth = 12; ctx.lineCap = 'round';
    ctx.beginPath(); ctx.moveTo(x1 + 4, y1 + 6); ctx.quadraticCurveTo(mx + 4, my + 14, x2 + 4, y2 + 6); ctx.stroke();
    ctx.strokeStyle = color; ctx.lineWidth = 11; ctx.beginPath(); ctx.moveTo(x1, y1); ctx.quadraticCurveTo(mx, my, x2, y2); ctx.stroke();
    [[x1, y1], [x2, y2]].forEach(([x, y]) => { ctx.beginPath(); ctx.arc(x, y, 8, 0, 7); ctx.fillStyle = C.metal; ctx.fill(); });
  });
}
// 9 V battery standing up at (x, y), with optional snap wires running to two points
function battery9(x, y, s = 1) {
  at(x, y, s, () => {
    rr(-80, -130, 160, 260, 16); ctx.fillStyle = '#2c3331'; ctx.fill();
    ctx.save(); rr(-80, -130, 160, 260, 16); ctx.clip(); ctx.fillStyle = C.gold; ctx.fillRect(-80, 30, 160, 100); ctx.restore();
    text('9V', 0, -50, 64, C.white, 900);
    rr(-56, -142, 42, 14, 4); ctx.fillStyle = '#7d8a87'; ctx.fill();
    ctx.beginPath(); ctx.arc(-35, -146, 14, 0, 7); ctx.fillStyle = C.metal; ctx.fill(); ctx.lineWidth = 3; ctx.strokeStyle = '#7d8a87'; ctx.stroke();
    ctx.beginPath(); for (let k = 0; k < 6; k++) { const a = k * Math.PI / 3; ctx.lineTo(35 + Math.cos(a) * 21, -144 + Math.sin(a) * 21); }
    ctx.closePath(); ctx.fillStyle = C.metal; ctx.fill(); ctx.stroke();
    text('+', -96, -150, 40, C.red, 900); text('−', 96, -150, 40, C.ink, 900);
  });
}
// battery snap on top of a 9 V at (x, y, s), red and black wires to the given ends (null = loose, hanging)
function snapLeads(x, y, s, redEnd, blackEnd) {
  const top = y - 160 * s, rx = x - 35 * s, bx = x + 35 * s;
  rr(x - 70 * s, top - 14 * s, 140 * s, 34 * s, 10 * s); ctx.fillStyle = '#1b1d1c'; ctx.fill();
  const lead = (sx, end, col, dir) => {
    const e = end || [sx + dir * 90 * s, top - 120 * s];
    ctx.strokeStyle = col; ctx.lineWidth = 9; ctx.lineCap = 'round';
    ctx.beginPath(); ctx.moveTo(sx, top - 10 * s); ctx.bezierCurveTo(sx, top - 160 * s, e[0], e[1] + 120, e[0], e[1]); ctx.stroke();
    ctx.beginPath(); ctx.arc(e[0], e[1], 7, 0, 7); ctx.fillStyle = C.metal; ctx.fill();
  };
  lead(rx, redEnd, C.red, -1); lead(bx, blackEnd, '#1c1f1e', 1);
}
// 2 x AA holder, top view, centre (x, y)
function aaHolder(x, y, s = 1, redEnd, blackEnd) {
  at(x, y, s, () => {
    rr(-130, -80, 260, 160, 14); ctx.fillStyle = '#25292a'; ctx.fill();
    [-40, 40].forEach((dy, i) => {
      rr(-110, dy - 30, 220, 60, 28); ctx.fillStyle = i ? '#3a7bd5' : '#e0a21a'; ctx.fill();
      rr(i ? 98 : -116, dy - 12, 18, 24, 5); ctx.fillStyle = C.metal; ctx.fill();
      text(i ? '− AA +' : '+ AA −', 0, dy + 2, 28, C.white, 900);
    });
  });
  const lead = (end, col, sx) => { if (!end) return; wire([[x + sx * s, y - 70 * s], [x + sx * s, y - 120 * s], [end[0], end[1]]], col, 8); };
  lead(redEnd, C.red, -100); lead(blackEnd, '#1c1f1e', 100);
}
function bulb(x, y, lit) {
  if (lit > 0) glow(x, y - 58, 130, '255,214,80', lit);
  ctx.beginPath(); ctx.arc(x, y - 62, 46, 0, 7); ctx.fillStyle = lit > .5 ? '#fff3b8' : '#eef4f2'; ctx.fill();
  ctx.lineWidth = 4; ctx.strokeStyle = '#9aa5a3'; ctx.stroke();
  wire([[x - 14, y - 20], [x - 10, y - 66], [x - 4, y - 58], [x + 2, y - 70], [x + 8, y - 60], [x + 14, y - 20]], lit > .5 ? C.amp : '#7d8a87', 4);
  rr(x - 22, y - 22, 44, 24, 6); ctx.fillStyle = '#8f9a98'; ctx.fill();
}
// alligator clip, jaws at (x, y) pointing along ang
function gator(x, y, ang, color, s = 1) {
  ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s);
  rr(-90, -16, 70, 32, 8); ctx.fillStyle = color; ctx.fill();
  ctx.fillStyle = C.metal; ctx.beginPath(); ctx.moveTo(-24, -14); ctx.lineTo(0, -4); ctx.lineTo(0, 4); ctx.lineTo(-24, 14); ctx.closePath(); ctx.fill();
  ctx.strokeStyle = '#7d8a87'; ctx.lineWidth = 2; for (let k = 0; k < 4; k++) { ctx.beginPath(); ctx.moveTo(-22 + k * 5, -8 + k * 2); ctx.lineTo(-22 + k * 5, 8 - k * 2); ctx.stroke(); }
  ctx.restore();
}

/* ---------- magnifier lens for close-ups ---------- */
// draws fn (in scene coordinates) magnified by k around (sx, sy), inside a circle of radius r centred at (x, y)
function lens(x, y, r, sx, sy, k, fn, a = 1, label) {
  withAlpha(a, () => {
    ctx.save(); ctx.setLineDash([8, 10]); ctx.lineWidth = 3; ctx.strokeStyle = 'rgba(23,104,81,.45)';
    ctx.beginPath(); ctx.arc(sx, sy, r / k, 0, 7); ctx.stroke();
    const d = Math.hypot(x - sx, y - sy), ux = (x - sx) / d, uy = (y - sy) / d;
    ctx.beginPath(); ctx.moveTo(sx + ux * r / k, sy + uy * r / k); ctx.lineTo(x - ux * r, y - uy * r); ctx.stroke(); ctx.restore();
    ctx.save(); ctx.shadowColor = 'rgba(10,50,40,.25)'; ctx.shadowBlur = 30; ctx.shadowOffsetY = 10;
    ctx.beginPath(); ctx.arc(x, y, r, 0, 7); ctx.fillStyle = C.white; ctx.fill(); ctx.restore();
    ctx.save(); ctx.beginPath(); ctx.arc(x, y, r - 4, 0, 7); ctx.clip();
    ctx.translate(x, y); ctx.scale(k, k); ctx.translate(-sx, -sy); fn(); ctx.restore();
    ring(x, y, r, C.accent, 10);
    if (label) pill(label, x, y + r + 34, 28, C.accent, C.white, 22, 52);
  });
}

/* ---------- scene furniture ---------- */
const ST = { x0: 100, x1: 1820, y0: 200, y1: 920 };   // the stage card
function stage(a) { withAlpha(a, () => card(ST.x0, ST.y0, ST.x1 - ST.x0, ST.y1 - ST.y0, 36)); }
function stageTitle(s, a, color = C.accent, y = 252, x = W / 2) { withAlpha(a, () => { let sz = 40; while (tw(s, sz) > (x === W / 2 ? 1600 : 640) && sz > 26) sz -= 2; text(s, x, y, sz, color, 900); }); }
// numbered rows of [cue, icon, head, sub, color] on the stage
function rowsList(t, x, y0, dy, rows, size = 48) {
  rows.forEach(([cue, icon, head, sub, color], i) => {
    const k = pop(t, cue - .25), y = y0 + i * dy;
    at(x, y, k, () => { ctx.beginPath(); ctx.arc(0, 0, size * .95, 0, 7); ctx.fillStyle = color || C.accent; ctx.fill(); text(icon, 0, 2, size * .9, C.white, 900); });
    withAlpha(clamp(k * 1.4), () => { text(head, x + size * 1.7, y - (sub ? size * .48 : 0), size, C.ink, 900, 'left'); if (sub) text(sub, x + size * 1.7, y + size * .66, size * .68, C.muted, 800, 'left'); });
  });
}
function stepBadge(n, label, x, y, a, color = C.accent) {
  withAlpha(a, () => { const w = pill(`Step ${n}`, x, y, 30, color, C.white, 22, 60, 'left'); text(label, x + w + 20, y + 1, 38, C.ink, 900, 'left'); });
}
function background(t) {
  const g = ctx.createLinearGradient(0, 0, 0, H); g.addColorStop(0, C.bg); g.addColorStop(1, C.bg2);
  ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
  for (let i = 0; i < 12; i++) {
    const x = (i * 337 + 80) % W, y = (i * 211 + 120 + t * 9 * (1 + i % 3)) % H;
    ctx.beginPath(); ctx.arc(x, y, 9 + (i % 4) * 6, 0, 7); ctx.fillStyle = 'rgba(23,104,81,.05)'; ctx.fill();
  }
}
// parts: [[lineId, label], ...] — the label of the latest part whose line has started
function header(t, tag, title, parts) {
  ctx.fillStyle = C.accent; ctx.fillRect(0, 0, W * clamp(t / TL.duration), 8);
  const w = pill(tag, 60, 62, 22, C.soft, C.accent, 18, 44, 'left');
  text(title, 60 + w + 30, 63, 34, C.ink, 900, 'left');
  let part = ''; parts.forEach(([id, s]) => { if (t >= T(id) - .1) part = s; });
  text(part, W - 60, 63, 28, C.muted, 800, 'right');
}
function mistakesCard(t, rows, from = 'mistakes', to = 'recap') {
  const a = win(t, T(from) - .1, T(to) - .1, .4, .4); if (a <= 0) return;
  withAlpha(a, () => {
    card(200, 170, 1520, 740, 36);
    text(`${rows.length} common mistakes`, W / 2, 250, 58, C.bad, 900);
    rows.forEach(([t0, tw0, tr0, title, wrong, right], i) => {
      const y = 380 + i * 270, k = pop(t, t0 - .1, .45);
      withAlpha(clamp(k * 1.4), () => {
        text(`${i + 1}. ${title}`, 280, y, 40, C.ink, 900, 'left');
        const kw = pop(t, tw0 - .2, .4), kr = pop(t, tr0 - .2, .4);
        at(600, y + 105, kw, () => {
          rr(-320, -48, 640, 96, 22); ctx.fillStyle = C.badSoft; ctx.fill();
          let sz = 36; while (tw(wrong, sz) > 520 && sz > 24) sz -= 2;
          text(wrong, 20, 2, sz, C.bad, 900); text('✗', -280, 2, 44, C.bad, 900);
        });
        at(1320, y + 105, kr, () => {
          rr(-340, -48, 680, 96, 22); ctx.fillStyle = C.soft; ctx.fill();
          let sz = 36; while (tw(right, sz) > 560 && sz > 24) sz -= 2;
          text(right, 25, 2, sz, C.good, 900); text('✓', -295, 2, 44, C.good, 900);
        });
        sparkles(1320, y + 105, 120, t, tr0);
      });
    });
  });
}
function recapCard(t, title, items, from = 'recap', to = 'cta') {
  const a = win(t, T(from) - .1, T(to) - .1, .4, .4); if (a <= 0) return;
  withAlpha(a, () => {
    card(260, 160, 1400, 760, 36);
    text(title, W / 2, 235, 54, C.ink, 900);
    const dy = items.length > 4 ? 115 : 140;
    items.forEach(([c, s, sub, color], i) => {
      const k = pop(t, c - .2, .45), y = 345 + i * dy;
      at(400, y, k, () => { ctx.beginPath(); ctx.arc(0, 0, 40, 0, 7); ctx.fillStyle = color || C.accent; ctx.fill(); text(String(i + 1), 0, 2, 40, C.white, 900); });
      withAlpha(k, () => { text(s, 470, y - 20, 46, C.ink, 900, 'left'); text(sub, 470, y + 30, 32, C.muted, 800, 'left'); });
    });
  });
}
function ctaCard(t, sub) {
  const a = prog(t, T('cta') - .1, .5); if (a <= 0) return;
  withAlpha(a, () => {
    card(360, 260, 1200, 520, 36);
    text('Practice more, free', W / 2, 360, 60, C.ink, 900);
    text('interactive games · no sign-up', W / 2, 440, 36, C.muted, 800);
    pill('pinkdragon09.github.io/kids_learning_games', W / 2, 560, 40, C.soft, C.accent, 34, 84);
    text(sub, W / 2, 690, 34, C.accent, 900);
  });
}

/* ---------- captions (karaoke words; a 3-2-1 countdown after the 'pause' line) ---------- */
const CAPS = TL.lines.map(l => {
  const words = l.text.split(/\s+/), nW = l.words.length;
  const times = words.map((_, k) => nW ? l.words[Math.min(nW - 1, Math.floor(k * nW / words.length))].t : l.start);
  const chunks = []; let cur = [];
  words.forEach((w, k) => {
    cur.push(k);
    if (cur.length >= 11 || (/[.!?]$/.test(w) && cur.length >= 3) || k === words.length - 1) { chunks.push(cur); cur = []; }
  });
  return { l, words, times, chunks };
});
const PI_ = TL.lines.findIndex(l => l.id === 'pause');
const COUNT = PI_ >= 0 && TL.lines[PI_ + 1] ? { s: E('pause') + .25, e: TL.lines[PI_ + 1].start - .2, next: TL.lines[PI_ + 1].start } : null;
const CY = 1000;
function captionCard() {
  ctx.save(); ctx.shadowColor = 'rgba(10,50,40,.12)'; ctx.shadowBlur = 24; ctx.shadowOffsetY = 6;
  rr(120, CY - 52, W - 240, 104, 34); ctx.fillStyle = 'rgba(255,255,255,.97)'; ctx.fill(); ctx.restore();
}
function captions(t) {
  if (COUNT && t >= COUNT.s - .2 && t < COUNT.next) {
    const a = win(t, COUNT.s - .2, COUNT.next + .05, .2, .2), per = (COUNT.e - COUNT.s) / 3, k = Math.floor((t - COUNT.s) / per);
    withAlpha(a, () => {
      captionCard();
      if (t < COUNT.s) { text('Think…', W / 2, CY, 48, C.muted, 800); return; }
      const n = 3 - clamp(k, 0, 2), f = ((t - COUNT.s) % per) / per;
      text('Pause and decide!', W / 2 - 120, CY, 44, C.bad, 900, 'right');
      ctx.lineWidth = 10; ctx.strokeStyle = C.soft; ctx.beginPath(); ctx.arc(W / 2 + 40, CY, 38, 0, 7); ctx.stroke();
      ctx.strokeStyle = C.accent; ctx.beginPath(); ctx.arc(W / 2 + 40, CY, 38, -Math.PI / 2, -Math.PI / 2 + Math.PI * 2 * (1 - f)); ctx.stroke();
      at(W / 2 + 40, CY + 2, backOut(clamp(f * 3)), () => text(String(n), 0, 0, 50, C.ink, 900));
    });
    return;
  }
  const cap = CAPS.find((c, i) => t >= c.l.start - .15 && t < (CAPS[i + 1] ? CAPS[i + 1].l.start - .15 : TL.duration));
  if (!cap || t > cap.l.end + .6) return;
  let ci = 0; cap.chunks.forEach((ch, i) => { if (t >= cap.times[ch[0]] - .05) ci = i; });
  const ch = cap.chunks[ci];
  const a = Math.min(prog(t, cap.l.start - .15, .2), 1 - prog(t, cap.l.end + .3, .3));
  withAlpha(a, () => {
    captionCard();
    let size = 44; while (tw(ch.map(k => cap.words[k]).join(' '), size) > W - 320 && size > 28) size -= 2;
    const full = ch.map(k => cap.words[k]).join(' '); let x = W / 2 - tw(full, size) / 2;
    ch.forEach(k => {
      text(cap.words[k], x, CY + 2, size, t >= cap.times[k] - .02 ? C.accent : C.ink, 800, 'left');
      x += tw(cap.words[k] + ' ', size);
    });
  });
}

/* ---------- sound effects and boot ---------- */
function setSFX(list) { window.SFX = list.filter(e => isFinite(e[0])).map(([t, kind]) => ({ t: +(+t).toFixed(3), kind })).sort((a, b) => a.t - b.t); }
function countdownSFX() { return COUNT ? [0, 1, 2].map(k => [COUNT.s + k * (COUNT.e - COUNT.s) / 3, 'tick']) : []; }
function boot(draw, previewAt) {
  const renderAt = t => { ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha = 1; draw(t); };
  window.renderAt = renderAt;
  window.frameJPEG = q => cv.toDataURL('image/jpeg', q || .92);
  const params = new URLSearchParams(location.search);
  if (params.has('render')) { document.body.classList.add('render'); return; }
  const voice = document.getElementById('voice'); let start = null;
  renderAt(params.has('t') ? +params.get('t') : previewAt);
  document.getElementById('play').onclick = () => {
    document.body.classList.add('playing'); voice.currentTime = 0; voice.play().catch(() => {});
    start = performance.now();
    (function loop() {
      const t = voice.paused || !isFinite(voice.duration) ? (performance.now() - start) / 1000 : voice.currentTime;
      renderAt(Math.min(t, TL.duration));
      if (t < TL.duration) requestAnimationFrame(loop); else document.body.classList.remove('playing');
    })();
  };
}
