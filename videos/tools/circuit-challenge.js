/* Circuit Lab Challenge Shorts: one data-driven animation for every problem.
   Load after timeline.js, short-kit.js and the video's problem.js, which sets window.PROBLEM:
   {
     title, tag?,
     text: ['short problem lines', ...],            // shown on the problem card from the hook
     diagram: { w, h, parts: [...] } | null,         // schematic in its own coordinates (see part kinds below)
     steps: [{ at: 'lineId', frac?: 0..1, word?: 'regex', eq: 'R = 6 + 6 = 12 Ω', hi?: ['R1'], notes?: [[x, y, 'text']] }],
     answer: 'I = 0.25 A',                            // big result shown on the 'answer' line
     check?: 'text shown on the check / tip line'      // optional, line id 'check'
   }
   Part kinds (coordinates in diagram units):
     wire {pts}, R/C/led/bulb/bat/sw/fuse/diode {id, a, b, label, open?}, meter {id, at, letter},
     dot {at}, label {at, s, size?, color?}, q {at, sign, label} (point charge), arrow {a, b, label?},
     coil {a, b, n} (inductor / transformer winding), core {a, b}, gate {at, type, label?}, ground {at}
   Script line ids: hook, plan, s1..sN (any ids used in steps), pause, answer, check?, cta. */
(function () {
const K = window.KIT, P = window.PROBLEM;
const { C, T, E, wt, prog, win, pop, lerp, easeOut, easeInOut, at, withAlpha, text, pill, card, tw, sparkles } = K;
const ctx = K.ctx, W = 1080;
K.title = P.title;
K.tag = P.tag || 'CIRCUIT LAB  ·  CHALLENGE';
K.cta = { head: 'More circuit practice', name: 'CIRCUIT LAB', icon: ctaIcon };
const Y = { prob: 250, diag: 0, steps: 0 }; // filled in by layout()
const ELEC = '#e0762a', WIRE = '#2a2440', HI = '#f2b705';

/* when each step appears */
const stepT = P.steps.map(s => {
  if (s.word) return wt(s.at, new RegExp(s.word, 'i'), s.n || 0, s.frac || 0);
  return K.L[s.at].start + (s.frac || 0) * (K.L[s.at].end - K.L[s.at].start);
});
const tAns = T('answer'), tCta = T('cta'), tPlan = K.L.plan ? T('plan') : stepT[0];

/* ---------- layout: problem card, diagram card, steps panel ---------- */
const TXT = 38, LH = 50;
function wrap(s, size, maxW, weight = 700) {
  const out = []; let cur = '';
  s.split(/\s+/).forEach(w => { const n = cur ? cur + ' ' + w : w; if (tw(n, size, weight) > maxW && cur) { out.push(cur); cur = w; } else cur = n; });
  if (cur) out.push(cur); return out;
}
const probLines = P.text.flatMap(p => wrap(p, TXT, W - 200));
const probH = 60 + probLines.length * LH;
Y.diag = Y.prob + probH + 30;
const diagH = P.diagram ? Math.min(520, 1180 - Y.diag) : 0;
Y.steps = Y.diag + (P.diagram ? diagH + 30 : 0);
const stepsH = 1515 - Y.steps;

function problemCard(t) {
  const a = prog(t, 0, .4); if (a <= 0) return;
  withAlpha(a, () => {
    card(60, Y.prob, W - 120, probH, 30);
    probLines.forEach((ln, i) => {
      const k = prog(t, .15 + i * .18, .35);
      withAlpha(k, () => text(ln, 100, Y.prob + 52 + i * LH, TXT, C.ink, 700, 'left'));
    });
  });
}

/* ---------- schematic ---------- */
function hiAmt(id, t) {
  let a = 0;
  P.steps.forEach((s, i) => {
    if (!s.hi || !s.hi.includes(id)) return;
    const end = i + 1 < P.steps.length ? stepT[i + 1] : tAns;
    a = Math.max(a, win(t, stepT[i] - .1, end + .2, .3, .3));
  });
  return a;
}
function lead(a, b, len) { // returns body endpoints for a two-terminal part centred between a and b
  const dx = b[0] - a[0], dy = b[1] - a[1], d = Math.hypot(dx, dy), ux = dx / d, uy = dy / d;
  const m = [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2], h = Math.min(len, d) / 2;
  return { p: [m[0] - ux * h, m[1] - uy * h], q: [m[0] + ux * h, m[1] + uy * h], ux, uy, m, d, ang: Math.atan2(dy, dx) };
}
function line(pts, w = 6, col = WIRE) {
  ctx.strokeStyle = col; ctx.lineWidth = w; ctx.lineCap = 'round'; ctx.lineJoin = 'round';
  ctx.beginPath(); pts.forEach(([x, y], i) => i ? ctx.lineTo(x, y) : ctx.moveTo(x, y)); ctx.stroke();
}
function partLabel(p, g, s) {
  if (!p.label) return;
  const off = p.labelOff || (Math.abs(g.uy) > .7 ? [46, 0] : [0, -44]);
  const x = g.m[0] + off[0], y = g.m[1] + off[1];
  ctx.font = `800 ${s}px ${K.FONT}`;
  text(p.label, x, y, s, C.accent, 800, off[0] > 0 ? 'left' : off[0] < 0 ? 'right' : 'center');
}
function drawPart(p, t, S) {
  const hi = p.id ? hiAmt(p.id, t) : 0, LS = 30 / S;
  const two = (len, body) => {
    const g = lead(p.a, p.b, len);
    line([p.a, g.p]); line([g.q, p.b]);
    ctx.save(); ctx.translate(g.m[0], g.m[1]); ctx.rotate(g.ang);
    if (hi > 0) withAlpha(hi * .55, () => { K.rr(-len / 2 - 14, -34, len + 28, 68, 20); ctx.fillStyle = HI; ctx.fill(); });
    body(len); ctx.restore(); partLabel(p, g, LS); return g;
  };
  switch (p.k) {
    case 'wire': line(p.pts); break;
    case 'R': two(110, L => { // zigzag
      ctx.strokeStyle = WIRE; ctx.lineWidth = 6; ctx.lineJoin = 'round'; ctx.beginPath(); ctx.moveTo(-L / 2, 0);
      for (let i = 0; i < 6; i++) ctx.lineTo(-L / 2 + (i + .5) * L / 6, i % 2 ? 18 : -18);
      ctx.lineTo(L / 2, 0); ctx.stroke(); }); break;
    case 'C': two(36, L => { line([[-L / 2, 0], [-8, 0]]); line([[8, 0], [L / 2, 0]]); line([[-8, -30], [-8, 30]], 7); line([[8, -30], [8, 30]], 7); }); break;
    case 'bat': two(44, L => { // a is the + side
      line([[-L / 2, 0], [-10, 0]]); line([[10, 0], [L / 2, 0]]);
      line([[-10, -36], [-10, 36]], 6); line([[10, -18], [10, 18]], 12);
      text('+', -30, -40, 28, C.bad, 900); }); break;
    case 'bulb': two(70, L => {
      ctx.beginPath(); ctx.arc(0, 0, 30, 0, 7); ctx.fillStyle = p.lit ? '#fff3b0' : C.white; ctx.fill(); ctx.strokeStyle = WIRE; ctx.lineWidth = 6; ctx.stroke();
      line([[-21, -21], [21, 21]], 5); line([[-21, 21], [21, -21]], 5); }); break;
    case 'led': case 'diode': two(60, L => {
      ctx.beginPath(); ctx.moveTo(-20, -24); ctx.lineTo(-20, 24); ctx.lineTo(18, 0); ctx.closePath();
      ctx.fillStyle = p.k === 'led' ? (p.color || '#e23d3d') : WIRE; ctx.fill(); line([[-30, 0], [-20, 0]]); line([[18, -24], [18, 24]], 6); line([[18, 0], [30, 0]]);
      if (p.k === 'led') { line([[4, -30], [18, -50]], 4, ELEC); line([[16, -26], [30, -46]], 4, ELEC); } }); break;
    case 'sw': two(80, L => {
      ctx.beginPath(); ctx.arc(-L / 2, 0, 7, 0, 7); ctx.arc(L / 2, 0, 7, 0, 7); ctx.fillStyle = WIRE; ctx.fill();
      line(p.open ? [[-L / 2, 0], [L / 2 - 6, -34]] : [[-L / 2, 0], [L / 2, 0]]); }); break;
    case 'fuse': two(80, L => { K.rr(-L / 2, -16, L, 32, 10); ctx.strokeStyle = WIRE; ctx.lineWidth = 5; ctx.stroke(); line([[-L / 2, 0], [L / 2, 0]], 3); }); break;
    case 'coil': { const g = lead(p.a, p.b, Math.hypot(p.b[0] - p.a[0], p.b[1] - p.a[1]));
      ctx.save(); ctx.translate(g.m[0], g.m[1]); ctx.rotate(g.ang);
      const n = p.n || 5, L = g.d, r = L / n / 2; ctx.strokeStyle = p.color || ELEC; ctx.lineWidth = 6; ctx.beginPath();
      for (let i = 0; i < n; i++) ctx.arc(-L / 2 + r + i * 2 * r, 0, r, Math.PI, 0, !!p.flip);
      ctx.stroke(); ctx.restore(); partLabel(p, g, LS); break; }
    case 'core': line([p.a, p.b], 14, '#8a8598'); break;
    case 'meter': {
      const [x, y] = p.at; if (hi > 0) withAlpha(hi * .55, () => { ctx.beginPath(); ctx.arc(x, y, 50, 0, 7); ctx.fillStyle = HI; ctx.fill(); });
      ctx.beginPath(); ctx.arc(x, y, 36, 0, 7); ctx.fillStyle = C.white; ctx.fill(); ctx.strokeStyle = WIRE; ctx.lineWidth = 6; ctx.stroke();
      text(p.letter, x, y + 2, 38, C.accent, 900); if (p.label) text(p.label, x + (p.labelOff ? p.labelOff[0] : 0), y + (p.labelOff ? p.labelOff[1] : -58), LS, C.accent, 800); break; }
    case 'dot': ctx.beginPath(); ctx.arc(p.at[0], p.at[1], 10, 0, 7); ctx.fillStyle = WIRE; ctx.fill(); break;
    case 'ground': { const [x, y] = p.at; line([[x, y], [x, y + 20]]); [34, 22, 10].forEach((w, i) => line([[x - w, y + 20 + i * 11], [x + w, y + 20 + i * 11]], 5)); break; }
    case 'label': text(p.s, p.at[0], p.at[1], (p.size || 30) / S, p.color || C.muted, p.weight || 800, p.align || 'center'); break;
    case 'q': { const [x, y] = p.at, r = p.r || 46;
      if (hi > 0) withAlpha(hi * .55, () => { ctx.beginPath(); ctx.arc(x, y, r + 14, 0, 7); ctx.fillStyle = HI; ctx.fill(); });
      ctx.beginPath(); ctx.arc(x, y, r, 0, 7); ctx.fillStyle = p.sign === '-' ? '#3b6fd8' : C.bad; ctx.fill();
      text(p.sign === '-' ? '−' : '+', x, y + 2, r * 1.3, C.white, 900); if (p.label) text(p.label, x, y + r + 34, LS, C.ink, 800); break; }
    case 'arrow': { const [x1, y1] = p.a, [x2, y2] = p.b, an = Math.atan2(y2 - y1, x2 - x1);
      line([p.a, p.b], 5, p.color || C.muted);
      ctx.beginPath(); ctx.moveTo(x2, y2); ctx.lineTo(x2 - 22 * Math.cos(an - .45), y2 - 22 * Math.sin(an - .45)); ctx.lineTo(x2 - 22 * Math.cos(an + .45), y2 - 22 * Math.sin(an + .45)); ctx.closePath(); ctx.fillStyle = p.color || C.muted; ctx.fill();
      if (p.label) text(p.label, (x1 + x2) / 2 + (p.lx || 0), (y1 + y2) / 2 + (p.ly || -30), LS, p.color || C.muted, 800); break; }
    case 'gate': { const [x, y] = p.at, ty = p.type;
      if (hi > 0) withAlpha(hi * .55, () => { K.rr(x - 70, y - 60, 150, 120, 24); ctx.fillStyle = HI; ctx.fill(); });
      ctx.strokeStyle = WIRE; ctx.lineWidth = 6; ctx.fillStyle = C.white; ctx.beginPath();
      if (/AND/.test(ty)) { ctx.moveTo(x - 50, y - 45); ctx.lineTo(x, y - 45); ctx.arc(x, y, 45, -Math.PI / 2, Math.PI / 2); ctx.lineTo(x - 50, y + 45); ctx.closePath(); }
      else if (/OR/.test(ty)) { ctx.moveTo(x - 55, y - 45); ctx.quadraticCurveTo(x + 10, y - 45, x + 50, y); ctx.quadraticCurveTo(x + 10, y + 45, x - 55, y + 45); ctx.quadraticCurveTo(x - 25, y, x - 55, y - 45); }
      else { ctx.moveTo(x - 40, y - 38); ctx.lineTo(x + 34, y); ctx.lineTo(x - 40, y + 38); ctx.closePath(); }
      ctx.fill(); ctx.stroke();
      if (/^N|NOT/.test(ty)) { const bx = /NOT/.test(ty) ? x + 44 : x + (/OR/.test(ty) ? 60 : 55); ctx.beginPath(); ctx.arc(bx, y, 10, 0, 7); ctx.fill(); ctx.stroke(); }
      if (/XOR|XNOR/.test(ty)) { ctx.beginPath(); ctx.moveTo(x - 68, y - 45); ctx.quadraticCurveTo(x - 38, y, x - 68, y + 45); ctx.stroke(); }
      if (p.label) text(p.label, x, y + 76, LS, C.accent, 800); break; }
  }
}
function diagram(t) {
  const D = P.diagram; if (!D) return;
  const a = prog(t, .3, .5); if (a <= 0) return;
  const S = Math.min((W - 160) / D.w, (diagH - 40) / D.h), ox = (W - D.w * S) / 2, oy = Y.diag + (diagH - D.h * S) / 2;
  withAlpha(a, () => {
    card(60, Y.diag, W - 120, diagH, 30);
    ctx.save(); ctx.translate(ox, oy); ctx.scale(S, S);
    D.parts.forEach(p => drawPart(p, t, S));
    // step annotations (currents, voltages) placed on the diagram
    P.steps.forEach((s, i) => (s.notes || []).forEach(([x, y, str, col]) => {
      at(x, y, pop(t, stepT[i] + .15, .45), () => {
        const fs = 30 / S, w = tw(str, fs, 900) + 24 / S;
        K.rr(-w / 2, -fs * .8, w, fs * 1.6, fs * .5); ctx.fillStyle = col || C.good; ctx.fill(); text(str, 0, 2 / S, fs, C.white, 900);
      });
    }));
    ctx.restore();
  });
}

/* ---------- steps panel: equations appear one by one, newest highlighted ---------- */
function stepsPanel(t) {
  const a = win(t, stepT[0] - .3, tCta, .35, .3); if (a <= 0) return;
  const shown = stepT.filter(s => t >= s - .05).length;
  const ROW = Math.max(76, Math.min(112, (stepsH - 150) / P.steps.length)), FS = Math.min(54, ROW * .56), maxRows = Math.max(1, Math.floor((stepsH - 40) / ROW));
  withAlpha(a, () => {
    card(60, Y.steps, W - 120, stepsH, 30, '#fffdf6');
    ctx.save(); K.rr(60, Y.steps, W - 120, stepsH, 30); ctx.clip();
    const first = Math.max(0, shown - maxRows);
    // smooth scroll as old rows leave
    const sc = shown > maxRows ? easeInOut(prog(t, stepT[shown - 1] - .05, .4)) : 1;
    for (let i = Math.max(0, first - 1); i < shown; i++) {
      const row = i - first + (shown > maxRows ? 1 - sc : 0), y = Y.steps + 20 + ROW / 2 + row * ROW;
      if (y < Y.steps - ROW) continue;
      const k = prog(t, stepT[i] - .05, .4), cur = i === shown - 1 && t < tAns;
      withAlpha(k * (i < first ? sc > 0 ? 1 - sc : 1 : 1), () => {
        if (cur) { K.rr(84, y - ROW / 2 + 6, W - 168, ROW - 12, 18); ctx.fillStyle = '#fff1c2'; ctx.fill(); }
        ctx.beginPath(); ctx.arc(124, y, FS * .55, 0, 7); ctx.fillStyle = cur ? C.accent : C.good; ctx.fill();
        text(String(i + 1), 124, y + 1, FS * .6, C.white, 900);
        let s = FS; while (tw(P.steps[i].eq, s, 800) > W - 260 && s > 24) s -= 2;
        text(P.steps[i].eq, 164, y + 2, s, C.ink, cur ? 900 : 700, 'left');
      });
    }
    ctx.restore();
  });
}

/* ---------- answer + optional check ---------- */
function answerBadge(t) {
  const a = win(t, tAns - .1, tCta, .3, .3); if (a <= 0) return;
  const y = P.diagram ? Y.diag + diagH / 2 : Y.steps + stepsH / 2;
  withAlpha(a, () => {
    ctx.fillStyle = 'rgba(248,247,251,.72)'; ctx.fillRect(60, y - 130, W - 120, 260);
    at(540, y, pop(t, tAns, .55), () => {
      let s = 76; while (tw(P.answer, s, 900) > W - 240 && s > 30) s -= 2;
      const w = tw(P.answer, s, 900) + 110;
      ctx.save(); ctx.shadowColor = 'rgba(26,127,75,.35)'; ctx.shadowBlur = 36; ctx.shadowOffsetY = 10;
      K.rr(-w / 2, -80, w, 160, 44); ctx.fillStyle = C.good; ctx.fill(); ctx.restore();
      text(P.answer, 0, 4, s, C.white, 900);
    });
    sparkles(540, y, 260, t, tAns, 12);
    if (P.check && K.L.check) withAlpha(prog(t, T('check'), .4), () => at(540, y + 118, pop(t, T('check'), .45), () => {
      let s = 34; while (tw(P.check, s, 800) > W - 200 && s > 20) s -= 2;
      pill(P.check, 0, 0, s, C.gold, C.ink, 30, s * 2.1);
    }));
  });
}
function planPill(t) { // "PLAN" banner across the problem card while the plan is read
  if (!K.L.plan) return;
  const a = win(t, T('plan') - .1, E('plan') + .4, .3, .3); if (a <= 0 || !P.plan) return;
  withAlpha(a, () => at(540, Y.prob + probH + 2, pop(t, T('plan'), .45), () => {
    let s = 32; while (tw('PLAN: ' + P.plan, s, 900) > W - 180 && s > 20) s -= 2;
    pill('PLAN: ' + P.plan, 0, 0, s, C.accent, C.white, 30, s * 2.2);
  }));
}
function ctaIcon(t) { // little circuit with a glowing bulb
  ctx.save(); ctx.translate(0, -250);
  line([[-180, -90], [180, -90], [180, 90], [-180, 90], [-180, -90]], 8);
  ctx.fillStyle = C.white; ctx.fillRect(-40, -120, 80, 60); ctx.fillRect(-210, -30, 60, 60); ctx.fillRect(150, -40, 60, 80);
  line([[-210, -10], [-150, -10]], 8); line([[-195, 12], [-165, 12]], 16);
  const g = .6 + .4 * Math.sin(t * 5);
  ctx.beginPath(); ctx.arc(180, 0, 44, 0, 7); ctx.fillStyle = `rgba(255,214,64,${g})`; ctx.fill(); ctx.strokeStyle = WIRE; ctx.lineWidth = 7; ctx.stroke();
  ctx.strokeStyle = WIRE; ctx.lineWidth = 7; ctx.beginPath(); ctx.moveTo(-40, -90);
  for (let i = 0; i < 6; i++) ctx.lineTo(-40 + (i + .5) * 80 / 6, -90 + (i % 2 ? 16 : -16)); ctx.lineTo(40, -90); ctx.stroke();
  for (let i = 0; i < 6; i++) { const u = ((t * .35 + i / 6) % 1) * 4, x = u < 1 ? lerp(-180, 180, u) : u < 2 ? 180 : u < 3 ? lerp(180, -180, u - 2) : -180, y = u < 1 ? -90 : u < 2 ? lerp(-90, 90, u - 1) : u < 3 ? 90 : lerp(90, -90, u - 3);
    ctx.beginPath(); ctx.arc(x, y, 9, 0, 7); ctx.fillStyle = ELEC; ctx.fill(); }
  ctx.restore();
}

K.sfx = [...stepT.map(s => [s, 'pop']), [tAns, 'chime'], ...(K.L.check ? [[T('check'), 'ding']] : []), ...(K.L.plan ? [[T('plan'), 'whoosh']] : [])];
K.scenes = t => { problemCard(t); diagram(t); stepsPanel(t); planPill(t); answerBadge(t); };
K.pauseY = P.diagram ? Y.diag + diagH / 2 : 1515 - 90;
K.start(stepT[Math.min(2, stepT.length - 1)] + 1);
})();
