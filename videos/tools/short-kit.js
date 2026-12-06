/* Shared drawing kit for portrait (1080x1920) tutorial Shorts.
   Load after timeline.js. Each animation.html then defines KIT.title,
   KIT.tag, KIT.scenes(t) and calls KIT.start(previewTime).
   Everything is a pure function of time t, so render.py can step frames. */
(function () {
const TL = window.TIMELINE, W = 1080, H = 1920;
const cv = document.getElementById('c'), ctx = cv.getContext('2d');
const C = {
  bg: '#f8f7fb', bg2: '#efe8fb', ink: '#1d1a2b', muted: '#5f5a70', line: '#e2ddec',
  accent: '#6b3fc4', soft: '#ece4fb', white: '#ffffff', gold: '#f2b705',
  good: '#1a7f4b', goodSoft: '#e1f3e8', bad: '#b3402e', badSoft: '#fbe5e1',
  dom: '#6b3fc4', rec: '#e0762a', grey: '#9a94ab', aff: '#2a2440'
};
const FONT = 'ui-rounded, "SF Pro Rounded", "Avenir Next", system-ui, sans-serif';

/* timing */
const L = Object.fromEntries(TL.lines.map(l => [l.id, l]));
const T = id => L[id].start, E = id => L[id].end;
function wt(id, re, n = 0, frac = 0) {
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

/* primitives */
function rr(x, y, w, h, r) {
  ctx.beginPath(); ctx.moveTo(x + r, y); ctx.arcTo(x + w, y, x + w, y + h, r);
  ctx.arcTo(x + w, y + h, x, y + h, r); ctx.arcTo(x, y + h, x, y, r); ctx.arcTo(x, y, x + w, y, r); ctx.closePath();
}
function text(s, x, y, size, color = C.ink, weight = 800, align = 'center') {
  ctx.font = `${weight} ${size}px ${FONT}`; ctx.fillStyle = color;
  ctx.textAlign = align; ctx.textBaseline = 'middle'; ctx.fillText(s, x, y);
}
function tw(s, size, weight = 800) { ctx.font = `${weight} ${size}px ${FONT}`; return ctx.measureText(s).width; }
function withAlpha(a, fn) { if (a <= 0.001) return; ctx.save(); ctx.globalAlpha *= clamp(a); fn(); ctx.restore(); }
function at(x, y, s, fn, rot = 0) { if (s <= 0.001) return; ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s); fn(); ctx.restore(); }
function pill(s, x, y, size, bg, fg, padX = size * .7, h = size * 1.9) {
  const w = tw(s, size) + padX * 2; rr(x - w / 2, y - h / 2, w, h, h / 2); ctx.fillStyle = bg; ctx.fill();
  text(s, x, y + size * .04, size, fg); return w;
}
function card(x, y, w, h, r = 36, fill = C.white) {
  ctx.save(); ctx.shadowColor = 'rgba(40,20,80,.14)'; ctx.shadowBlur = 36; ctx.shadowOffsetY = 10;
  rr(x, y, w, h, r); ctx.fillStyle = fill; ctx.fill(); ctx.restore();
}
function check(x, y, s, color = C.good) {
  ctx.strokeStyle = color; ctx.lineWidth = s * .2; ctx.lineCap = 'round'; ctx.lineJoin = 'round';
  ctx.beginPath(); ctx.moveTo(x - s * .45, y); ctx.lineTo(x - s * .1, y + s * .35); ctx.lineTo(x + s * .5, y - s * .4); ctx.stroke();
}
function cross(x, y, s, color = C.bad, k = 1) {
  ctx.strokeStyle = color; ctx.lineWidth = s * .18; ctx.lineCap = 'round';
  const a = clamp(k * 2), b = clamp(k * 2 - 1);
  ctx.beginPath(); ctx.moveTo(x - s * .45, y - s * .45); ctx.lineTo(x - s * .45 + s * .9 * a, y - s * .45 + s * .9 * a); ctx.stroke();
  if (b > 0) { ctx.beginPath(); ctx.moveTo(x + s * .45, y - s * .45); ctx.lineTo(x + s * .45 - s * .9 * b, y - s * .45 + s * .9 * b); ctx.stroke(); }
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
    withAlpha(1 - k, () => at(x + Math.cos(a) * d, y + Math.sin(a) * d, 1 - k * .5, () => star(16, C.gold)));
  }
}
// Allele chip: capital = dominant (filled), lower case = recessive (outlined)
function chip(letter, size = 100, color) {
  const dom = letter === letter.toUpperCase(), col = color || (dom ? C.dom : C.rec), s = size;
  ctx.save(); ctx.shadowColor = 'rgba(40,20,80,.16)'; ctx.shadowBlur = s * .14; ctx.shadowOffsetY = s * .05;
  rr(-s / 2, -s / 2, s, s, s * .22); ctx.fillStyle = dom ? col : C.white; ctx.fill(); ctx.restore();
  if (!dom) { rr(-s / 2, -s / 2, s, s, s * .22); ctx.lineWidth = s * .06; ctx.strokeStyle = col; ctx.stroke(); }
  text(letter, 0, s * .03, s * (dom ? .7 : .78), dom ? C.white : col, 900);
}
// a genotype like 'Cc' or 'BbEe' as a row of chips
function geno(g, size = 80, gap = size * .1, colors) {
  const n = g.length, w = n * size + (n - 1) * gap;
  [...g].forEach((ch, i) => at(-w / 2 + size / 2 + i * (size + gap), 0, 1, () => chip(ch, size, colors && colors[i])));
}
function fraction(num, den, x, y, size, color = C.ink) {
  text(String(num), x, y - size * .58, size, color, 900);
  const w = Math.max(tw(String(num), size, 900), tw(String(den), size, 900)) + size * .2;
  ctx.fillStyle = color; ctx.fillRect(x - w / 2, y - size * .07, w, size * .12);
  text(String(den), x, y + size * .6, size, color, 900);
}
// pedigree symbol: male square / female circle, affected filled, carrier half-filled
function person(male, state, s = 90) {
  const r = s / 2; ctx.lineWidth = s * .07; ctx.strokeStyle = C.ink;
  const path = () => { ctx.beginPath(); if (male) ctx.rect(-r, -r, s, s); else ctx.arc(0, 0, r, 0, Math.PI * 2); };
  path(); ctx.fillStyle = state === 'aff' ? C.aff : C.white; ctx.fill();
  if (state === 'car') { ctx.save(); path(); ctx.clip(); ctx.fillStyle = C.aff; ctx.fillRect(0, -r, r, s); ctx.restore(); }
  if (state === 'unk') { text('?', 0, 2, s * .6, C.accent, 900); }
  path(); ctx.stroke();
}

/* Punnett square: cells[i][j] is a genotype string; top/side are gametes.
   opts.cellAt(i, j) -> reveal time; opts.style(i, j, t) -> {fill, alpha, label, labelColor, x: 0..1, ring} */
function punnett(cx, cy, cs, top, side, cells, t, opts = {}) {
  const n = top.length, m = side.length, gx = cx - cs * n / 2, gy = cy - cs * m / 2;
  const draw = opts.drawAt != null ? easeInOut(prog(t, opts.drawAt, .9)) : 1;
  withAlpha(draw, () => { rr(gx, gy, cs * n, cs * m, 24); ctx.fillStyle = C.white; ctx.fill(); });
  top.forEach((g, j) => at(gx + cs * j + cs / 2, gy - cs * .42, pop(t, opts.topAt != null ? opts.topAt + j * .12 : -9), () => chip(g, cs * .5)));
  side.forEach((g, i) => at(gx - cs * .42, gy + cs * i + cs / 2, pop(t, opts.sideAt != null ? opts.sideAt + i * .12 : -9), () => chip(g, cs * .5)));
  for (let i = 0; i < m; i++) for (let j = 0; j < n; j++) {
    const x = gx + cs * j, y = gy + cs * i, k = prog(t, opts.cellAt ? opts.cellAt(i, j) : -9, .35);
    const st = opts.style ? opts.style(i, j, t) : {};
    if (st.fill) withAlpha(st.fillA == null ? 1 : st.fillA, () => { ctx.fillStyle = st.fill; ctx.fillRect(x + 4, y + 4, cs - 8, cs - 8); });
    if (k > 0) withAlpha(k * (st.alpha == null ? 1 : st.alpha), () => {
      at(x + cs / 2, y + cs / 2 - (st.label ? cs * .1 : 0), lerp(.6, 1, easeOut(k)), () => geno(cells[i][j], cs * (cells[i][j].length > 2 ? .2 : .3), cs * .03));
      if (st.label) text(st.label, x + cs / 2, y + cs * .78, cs * .13, st.labelColor || C.muted, 900);
    });
    if (st.ring) withAlpha(st.ring, () => { ctx.lineWidth = 9; ctx.strokeStyle = st.ringColor || C.gold; rr(x + 8, y + 8, cs - 16, cs - 16, 16); ctx.stroke(); });
    if (st.x) withAlpha(Math.min(1, st.x * 3), () => cross(x + cs / 2, y + cs / 2, cs * .7, C.bad, st.x));
  }
  withAlpha(draw, () => {
    ctx.strokeStyle = C.ink; ctx.lineWidth = 7; ctx.lineCap = 'round';
    for (let i = 0; i <= m; i++) { ctx.beginPath(); ctx.moveTo(gx, gy + cs * i); ctx.lineTo(gx + cs * n * draw, gy + cs * i); ctx.stroke(); }
    for (let j = 0; j <= n; j++) { ctx.beginPath(); ctx.moveTo(gx + cs * j, gy); ctx.lineTo(gx + cs * j, gy + cs * m * draw); ctx.stroke(); }
  });
  return { gx, gy };
}

/* strategy checklist: steps = [[label, tIn, tOn, tOff]]; stays near the top once shown */
function strategy(steps, t, y = 290, until = Infinity) {
  const a = Math.min(prog(t, steps[0][1] - .4, .4), 1 - prog(t, until - .4, .4)); if (a <= 0) return;
  withAlpha(a, () => {
    const h = 64 + steps.length * 58;
    card(70, y, W - 140, h, 30);
    text('STRATEGY', 110, y + 38, 28, C.accent, 900, 'left');
    steps.forEach(([label, tIn, tOn, tOff], i) => {
      const yy = y + 92 + i * 58, k = prog(t, tIn - .1, .35); if (k <= 0) return;
      withAlpha(k, () => {
        const on = win(t, tOn, tOff, .25, .25), done = t >= tOff;
        if (on > 0) withAlpha(on, () => { rr(88, yy - 26, W - 176, 52, 14); ctx.fillStyle = C.goodSoft; ctx.fill(); });
        ctx.beginPath(); ctx.arc(130, yy, 20, 0, 7); ctx.fillStyle = done || on > .5 ? C.good : C.soft; ctx.fill();
        if (done) check(130, yy, 20, C.white); else text(String(i + 1), 130, yy + 1, 24, on > .5 ? C.white : C.accent, 900);
        text(label, 166, yy + 2, 34, C.ink, on > .5 ? 900 : 700, 'left');
      });
    });
  });
}

/* chrome */
function background(t) {
  const g = ctx.createLinearGradient(0, 0, 0, H); g.addColorStop(0, C.bg); g.addColorStop(1, C.bg2);
  ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
  for (let i = 0; i < 14; i++) {
    const x = (i * 197 + 80) % W, y = (i * 331 + 120 + t * 14 * (1 + i % 3)) % H;
    ctx.beginPath(); ctx.arc(x, y, 10 + (i % 4) * 7, 0, 7); ctx.fillStyle = 'rgba(107,63,196,.06)'; ctx.fill();
  }
}
function header(t) {
  ctx.fillStyle = C.accent; ctx.fillRect(0, 0, W * clamp(t / TL.duration), 10);
  pill(KIT.tag || 'GENE LAB  ·  HEREDITY CHALLENGE', W / 2, 90, 28, C.soft, C.accent);
  let s = 60; while (tw(KIT.title, s, 900) > W - 100) s -= 2;
  text(KIT.title, W / 2, 178, s, C.ink, 900);
}
function pauseBadge(t, y = 360) {
  const a = win(t, T('pause') - .05, T('answer') + .1, .25, .4); if (a <= 0) return;
  withAlpha(a, () => at(W / 2, y, pop(t, T('pause'), .5), () => {
    ctx.save(); ctx.shadowColor = 'rgba(179,64,46,.35)'; ctx.shadowBlur = 30; ctx.shadowOffsetY = 8;
    pill('❚❚  PAUSE!', 0, 0, 60, C.bad, C.white, 56, 120); ctx.restore();
  }, Math.sin(t * 6) * .03));
}
const CAPS = TL.lines.map(l => {
  const words = l.text.split(/\s+/), nW = l.words.length;
  const times = words.map((_, k) => nW ? l.words[Math.min(nW - 1, Math.floor(k * nW / words.length))].t : l.start);
  const chunks = []; let cur = [];
  words.forEach((w, k) => { cur.push(k); if (cur.length >= 7 || (/[.!?,]$/.test(w) && cur.length >= 3) || k === words.length - 1) { chunks.push(cur); cur = []; } });
  return { l, words, times, chunks };
});
const CS = E('pause') + .25, CE = () => T('answer') - .15;
function captionCard() {
  ctx.save(); ctx.shadowColor = 'rgba(40,20,80,.12)'; ctx.shadowBlur = 30; ctx.shadowOffsetY = 8;
  rr(50, 1540, 980, 250, 44); ctx.fillStyle = 'rgba(255,255,255,.96)'; ctx.fill(); ctx.restore();
}
function captions(t) {
  if (t >= CS - .2 && t < T('answer')) {
    const a = win(t, CS - .2, T('answer') + .05, .2, .2), per = (CE() - CS) / 3, k = Math.floor((t - CS) / per);
    withAlpha(a, () => {
      captionCard();
      if (t < CS) { text('Think…', 540, 1665, 70, C.muted, 800); return; }
      const n = 3 - clamp(k, 0, 2), f = ((t - CS) % per) / per;
      ctx.lineWidth = 16; ctx.strokeStyle = C.soft; ctx.beginPath(); ctx.arc(540, 1665, 90, 0, 7); ctx.stroke();
      ctx.strokeStyle = C.accent; ctx.beginPath(); ctx.arc(540, 1665, 90, -Math.PI / 2, -Math.PI / 2 + Math.PI * 2 * (1 - f)); ctx.stroke();
      at(540, 1667, backOut(clamp(f * 3)), () => text(String(n), 0, 0, 110, C.ink, 900));
    });
    return;
  }
  const cap = CAPS.find((c, i) => t >= c.l.start - .15 && t < (CAPS[i + 1] ? CAPS[i + 1].l.start - .15 : TL.duration));
  if (!cap || t > cap.l.end + .6) return;
  let ci = 0; cap.chunks.forEach((ch, i) => { if (t >= cap.times[ch[0]] - .05) ci = i; });
  const ch = cap.chunks[ci], a = Math.min(prog(t, cap.l.start - .15, .2), 1 - prog(t, cap.l.end + .3, .3));
  withAlpha(a, () => {
    captionCard(); ctx.font = `800 60px ${FONT}`;
    const lines = [[]]; let w = 0;
    ch.forEach(k => { const ww = ctx.measureText(cap.words[k] + ' ').width; if (w + ww > 900 && lines[lines.length - 1].length) { lines.push([]); w = 0; } lines[lines.length - 1].push(k); w += ww; });
    lines.forEach((ln, li) => {
      const full = ln.map(k => cap.words[k]).join(' '); let x = 540 - tw(full, 60) / 2;
      const y = 1665 + (li - (lines.length - 1) / 2) * 78;
      ln.forEach(k => { text(cap.words[k], x, y, 60, t >= cap.times[k] - .02 ? C.accent : C.ink, 800, 'left'); x += tw(cap.words[k] + ' ', 60); });
    });
  });
}
function ctaCard(t) {
  const a = prog(t, T('cta') - .1, .45); if (a <= 0) return;
  withAlpha(a, () => {
    ctx.fillStyle = 'rgba(248,247,251,.85)'; ctx.fillRect(0, 230, W, 1290);
    at(540, 900, lerp(.9, 1, easeOut(prog(t, T('cta') - .1, .5))), () => {
      card(-440, -470, 880, 940, 60);
      const cta = KIT.cta || {};
      if (cta.icon) cta.icon(t); else for (let i = 0; i < 12; i++) {
        const yy = -400 + i * 27, ph = t * 2.2 + i * .55, dx = Math.sin(ph) * 110, z = Math.cos(ph);
        ctx.strokeStyle = 'rgba(95,90,112,.35)'; ctx.lineWidth = 6; ctx.beginPath(); ctx.moveTo(-dx, yy); ctx.lineTo(dx, yy); ctx.stroke();
        ctx.beginPath(); ctx.arc(dx, yy, 14 + 4 * z, 0, 7); ctx.fillStyle = C.accent; ctx.fill();
        ctx.beginPath(); ctx.arc(-dx, yy, 14 - 4 * z, 0, 7); ctx.fillStyle = C.rec; ctx.fill();
      }
      text(cta.head || 'More genetics practice', 0, -20, 56, C.ink, 900);
      let ns = 110; while (tw(cta.name || 'GENE LAB', ns, 900) > 800) ns -= 4;
      text(cta.name || 'GENE LAB', 0, 90, ns, C.accent, 900);
      text('free · in your browser · no sign-up', 0, 180, 36, C.muted, 700);
      const b = 1 + .04 * Math.sin(t * 6) * prog(t, wt('cta', /play/i, 0, .5), .3);
      at(0, 330, b, () => pill('▶  Link in description', 0, 0, 46, C.accent, C.white, 50, 110));
      text('pinkdragon09.github.io/kids_learning_games', 0, 425, 30, C.muted, 700);
    });
  });
}

const KIT = window.KIT = {
  W, H, ctx, C, FONT, TL, L, T, E, wt, clamp, prog, lerp, easeOut, easeInOut, backOut, pop, win,
  rr, text, tw, withAlpha, at, pill, card, check, cross, star, sparkles, chip, geno, fraction, person,
  punnett, strategy, pauseBadge, countStart: CS, title: '', tag: '', scenes: () => {}, sfx: [],
  start(preview) {
    window.SFX = [...KIT.sfx, [T('pause'), 'boing'], ...[0, 1, 2].map(k => [CS + k * (CE() - CS) / 3, 'tick']),
      [T('cta') + .1, 'chime']].map(([t, kind]) => ({ t: +t.toFixed(3), kind }));
    window.renderAt = t => {
      ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha = 1;
      background(t); header(t); KIT.scenes(t); pauseBadge(t, KIT.pauseY || 360); ctaCard(t); captions(t);
    };
    window.frameJPEG = q => cv.toDataURL('image/jpeg', q || .92);
    const params = new URLSearchParams(location.search);
    if (params.has('render')) { document.body.classList.add('render'); return; }
    const voice = document.getElementById('voice'); let st = null;
    window.renderAt(params.has('t') ? +params.get('t') : preview);
    document.getElementById('play').onclick = () => {
      document.body.classList.add('playing'); voice.currentTime = 0; voice.play().catch(() => {}); st = performance.now();
      (function loop() {
        const t = voice.paused || !isFinite(voice.duration) ? (performance.now() - st) / 1000 : voice.currentTime;
        window.renderAt(Math.min(t, TL.duration));
        if (t < TL.duration) requestAnimationFrame(loop); else document.body.classList.remove('playing');
      })();
    };
  }
};
})();
