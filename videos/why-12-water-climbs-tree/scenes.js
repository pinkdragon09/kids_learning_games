/* How water climbs a tree, with Pepper the panda, Maple the red panda and Drip the water drop. Look and characters: tools/crayon-kit.js */
const XY = /xyl|zyl|sil|zil/;

/* ---------- 1: the giant tree ---------- */
scene('hook', t => {
  boil(t); const pp = K('hook', /pepper/, 0, .1), mp = K('hook', /^maple/, 0, .3), up = K('hook', /^maple/, 1, .55), th = K('hook', /thirsty/, 0, .95), h2 = T('h2'), h3 = T('h3'), ph = K('h2', /phew/, 0, .95);
  const lv = K('h3', /leaves/, 0, .2), ht = K('h3', /heart/, 0, .55), pu = K('h3', /pump/, 0, .68), how = K('h3', /how/, 0, .8), gs = K('h3', /guess/, 0, .97);
  const ck = pr(t, h2, h3 - h2), py = lerp(2650, 1500, ck);
  let cy = lerp(2160, 0, mv(t, up - 1.1, 1.8)); cy = lerp(cy, clamp(py - 700, 0, 2160), mv(t, h2 - .35, .8)); cy = lerp(cy, 0, mv(t, h3 - .3, 1.1));
  put(forest(), cy); ctx.save(); ctx.translate(0, -cy);
  /* ladder */
  for (const x of [TX - 62, TX + 62]) { line([[x, 900], [x, 3080]], 24, KK); line([[x, 900], [x, 3080]], 13, '#e0b36a'); } for (let y = 940; y < 3060; y += 92) { line([[TX - 62, y], [TX + 62, y]], 22, KK); line([[TX - 62, y], [TX + 62, y]], 12, '#e0b36a'); }
  /* canopy friends */
  const thirsty = t > th - .2 && t < h3;
  maple(1240, 822, .98, t, { mood: t > lv ? (t > how ? 'think' : 'wow') : thirsty ? 'sad' : 'happy', look: -1, arms: t > mp && t < th ? [.5, 2.6 + Math.sin(t * 9) * .25] : [.5, .5] });
  finch(1640, 752, .8, t);
  /* leaves, full of water */
  [[470, 560, 2.6], [330, 420, 3.6], [560, 420, -1.9], [960, 470, -.5], [1060, 330, -1.1], [1430, 480, -.2], [1560, 360, -.9]].forEach(([x, y, r], i) => { leaf(x, y, .95, r + Math.sin(t * 1.6 + i) * .06, i % 2 ? GR : '#86b440'); const k = pop(t, lv - .1 + i * .07); if (k > 0) tear(x + Math.cos(r) * 78, y + Math.sin(r) * 78 + 6, .36 * k * (1 + .08 * Math.sin(t * 5 + i))); });
  if (t > th - .2 && t < h3 - .2) { const k = pop(t, th - .2); at(930, 400, k, () => { ell(0, 0, 125, 100, WHITE, KK, 8); circ(95, 110, 22, WHITE, KK, 7); circ(140, 150, 13, WHITE, KK, 6); tear(0, 10, .85); }); }
  /* Pepper */
  if (t < h2 - .1) { panda(1420, 3150, 1.15 * pop(t, pp - .4), t, { mood: 'grin', look: -1, arms: t < pp + 2 ? [2.6 + Math.sin(t * 9) * .3, .5] : [.5, .5] }); }
  else { const top = mv(t, h3 - .3, 1.1), y = lerp(py, 1085, top), st = Math.sin(t * 7), sw = t < h3 ? Math.sin(t * 5) * .22 : .05; bucket(TX + 205, y - 10, .95, sw); line([[TX + 106, y - 178], [TX + 203, y - 80]], 38, KK); line([[TX + 106, y - 178], [TX + 203, y - 80]], 26, '#332c3d');
    panda(TX, y, .95, t, { mood: t > ph - .1 && t < h3 ? 'sad' : t < h3 ? 'happy' : t > how ? 'think' : 'wow', look: 1, sweat: t < h3, arms: [2.5 + st * .35, 1.1] });
    if (t < h3) for (let i = 0; i < 3; i++) { const u = (t * .9 + i / 3) % 1; A(1 - u, () => tear(TX + 205 + (i - 1) * 60 * u, y + 20 + 340 * u * u, .22)); } }
  ctx.restore();
  if (t < up - .9) tag('Pepper', 1420, 375, t, pp, { bg: '#332c3d', size: 60 });
  if (t > up - .2 && t < h2) tag('Maple', 1240, 930, t, up + .2, { bg: RB, size: 60 });
  if (t > ph - .1 && t < h3 - .1) tag('Phew!', 1260, 420, t, ph, { bg: AQD, size: 74, rot: .06 });
  if (t > ht - .1) { const k = pop(t, ht - .1); at(170, 890, k, () => { ctx.beginPath(); ctx.moveTo(0, 52); ctx.bezierCurveTo(-110, -20, -54, -92, 0, -38); ctx.bezierCurveTo(54, -92, 110, -20, 0, 52); ctx.closePath(); fs(PINK, KK, 9); }); cross(240, 940, .9, t, ht + .25); }
  if (t > pu - .1) { const k = pop(t, pu - .1); at(400, 900, k, () => { box(-24, -50, 48, 100, 10, RED, KK, 9); line([[0, -50], [0, -84], [-62, -62]], 14, KK); line([[24, -18], [66, -18], [66, 10]], 18, KK); }); cross(470, 950, .9, t, pu + .25); }
  if (t > how - .1) tag('How?', 1660, 130, t, how, { bg: RED, size: 84, rot: .05 });
  if (t > gs - .4) tag('Take a guess!', 1600, 985, t, gs - .3, { bg: PUR, size: 60 });
});
sfx(K('hook', /pepper/, 0, .1), 'pop'); sfx(K('hook', /^maple/, 1, .55) - .9, 'whoosh'); sfx(K('hook', /^maple/, 1, .55) + .2, 'pop'); sfx(K('hook', /thirsty/, 0, .95), 'boing'); sfx(K('h2', /phew/, 0, .95), 'boing'); sfx(K('h3', /leaves/, 0, .2), 'sparkle'); sfx(K('h3', /heart/, 0, .55) + .25, 'buzz'); sfx(K('h3', /pump/, 0, .68) + .25, 'buzz'); sfx(K('h3', /how/, 0, .8), 'ding');

/* ---------- 2: into the root ---------- */
const ROOT = [[780, 180], [790, 340], [850, 480], [960, 590], [1090, 680]], HAIR = [[1090, 680], [1180, 705], [1270, 760]];
scene('c1', t => {
  boil(t); put(soilArt()); const nm = K('c1', /drip/, 0, .4), so = K('c1', /soil/, 0, .65), sl = K('c1', /slips/, 0, .75), hr = K('c1', /hair/, 0, .97), end = T('c2');
  const rt = (p, w) => { curve(p, w + 14, '#4a2c1c'); curve(p, w, '#c99a6b'); };
  for (const p of [[[700, 190], [640, 340], [480, 460], [270, 540]], [[740, 200], [700, 420], [640, 640], [560, 830]], [[270, 540], [180, 600], [120, 700]], [[640, 640], [740, 760], [770, 900]], [[480, 460], [420, 600], [330, 690]]]) rt(p, 34);
  for (const [a, b] of [[270, 540], [560, 830], [770, 900], [330, 690], [120, 700], [640, 640], [480, 460]].map(p => [p, 0])) for (let i = 0; i < 5; i++) { const g = .2 + i * .6; line([a, [a[0] + Math.cos(g) * 62, a[1] + Math.sin(g) * 62]], 7, '#e2bd92'); }
  rt(HAIR, 26); for (const [x, y, g] of [[930, 565, -.3], [1010, 625, 1.9], [1040, 645, -.5], [1110, 690, 1.5], [1170, 705, -.7], [1200, 718, 1.7]]) line([[x, y], [x + Math.cos(g) * 78, y + Math.sin(g) * 78]], 10, '#e2bd92');
  rt(ROOT, 58); poly([[560, -20], [590, 130], [520, 262], [1000, 262], [950, 130], [970, -20]], BARK, '#3d2417', 12); for (let i = 0; i < 6; i++) line([[620 + i * 62, 0], [612 + i * 66, 215]], 5, '#5a3524');
  [[1500, 560], [1690, 700], [1380, 930], [1600, 980], [1770, 890], [1050, 900], [250, 880], [420, 980]].forEach(([x, y], i) => drip(x, y + Math.sin(t * 2 + i) * 8, .42, t, { i, mood: 'happy' }));
  const k1 = mv(t, sl - .2, Math.max(.8, hr - sl + .3)), k2 = mv(t, hr + .35, Math.max(.7, end - hr - .5)), start = [1500, 790], tip = HAIR[2], mid = mix(start, tip, k1);
  const p = k2 > 0 ? pathAt([...HAIR].reverse().concat([...ROOT].reverse()), k2) : mid, z = lerp(lerp(1.15, .62, k1), .4, k2);
  drip(p[0], p[1] + (k1 ? 0 : Math.sin(t * 3) * 10), z * pop(t, nm - .5), t, { mood: k1 > 0 ? 'grin' : 'happy', col: '#37c3e8', arms: t < sl ? 2.3 + Math.sin(t * 9) * .4 : 1.2, look: -1 });
  if (t < sl) tag('Drip', 1500, 625, t, nm, { bg: AQD, size: 62 }); if (t > so - .1) tag('soil', 160, 350, t, so, { bg: '#5a3524', size: 50 });
  if (t > hr - .3) { arrow([1330, 560], [1225, 690], pr(t, hr - .3, .4), 10, KK); tag('root hair', 1400, 510, t, hr - .25, { bg: '#b5622a', size: 58 }); }
});
sfx(K('c1', /drip/, 0, .4), 'boing'); sfx(K('c1', /slips/, 0, .75), 'whoosh'); sfx(K('c1', /hair/, 0, .97), 'pop');

/* ---------- 3: xylem ---------- */
scene('c2', t => {
  boil(t); put(meadow()); const tr = K('c2', /trunk/, 0, .15), tb = K('c2', /tubes/, 0, .35), xy = K('c2', XY, 0, .48), st = K('c2', /straws/, 0, .65), ro = K('c2', /roots/, 0, .82), lf = K('c2', /leaves/, 0, .96);
  /* whole tree */
  for (const g of [-.95, -.35, .35, .95]) { const p = [[350, 930], [350 + g * 90, 975], [350 + g * 190, 1030]]; curve(p, 30, KK); curve(p, 18, '#c99a6b'); }
  poly([[290, 940], [315, 420], [385, 420], [410, 940]], BARK, KK, 10);
  for (const [x, y, rx, ry, c] of [[220, 360, 140, 110, '#3f8a4a'], [480, 360, 140, 110, '#3f8a4a'], [350, 250, 190, 150, '#79b043']]) sq(x, y, rx, ry, 2.2, c, KK, 10);
  const rk = pr(t, ro - .3, Math.max(.5, lf - ro + .1)); if (rk > 0) { for (const q of [-18, 18]) curve([[350 + q * 2, 1000], [350 + q, 900], [350 + q, 600], [350 + q * 1.4, 400], [350 + q * 3.4, 260]], 13, AQ, rk); }
  if (t > ro - .1) tag('roots', 590, 1015, t, ro, { bg: '#b5622a', size: 46 }); if (t > lf - .1) tag('leaves', 350, 250, t, lf, { bg: GRD, size: 50 });
  /* magnifier on the trunk */
  const k = pop(t, tr - .1), cx = 1080, cy = 560, R0 = 390; if (k > 0) {
    A(pr(t, tr, .3) * .5, () => poly([[385, 660], [900, 215], [900, 905]], '#fff6d8'));
    circ(350, 660, 46, null, KK, 9);
    at(cx, cy, k, () => { line([[270, 290], [430, 460]], 62, KK); line([[270, 290], [430, 460]], 44, '#b5622a');
      ctx.save(); ctx.beginPath(); ctx.arc(0, 0, R0, 0, TAU); ctx.fillStyle = '#d9ac7c'; ctx.fill(); ctx.fillStyle = PAT; ctx.fill(); ctx.clip();
      for (let i = -3; i <= 3; i++) { const x = i * 118, a = pop(t, tb - .3 + (i + 3) * .06); if (a > 0) { box(x - 40 * a, -420, 80 * a, 840, 14, i % 2 ? '#cfeaf8' : '#ddf1fb', '#6d4229', 8); for (let j = 0; j < 3; j++) line([[x - 40 * a, -330 + j * 290 + (i % 2) * 110], [x - 22 * a, -330 + j * 290 + (i % 2) * 110]], 7, '#6d4229');
          const sp = 190, of = (t * 95 + i * 60) % sp; for (let j = -3; j < 4; j++) if (!(i === 0)) tear(x, j * sp - of + 100, .3 * a); } }
      const u = ((t - T('c2')) * 95) % 1000; drip(0, 430 - u, .42, t, { mood: 'grin', col: '#37c3e8' });
      ctx.restore(); circ(0, 0, R0, null, KK, 34); circ(0, 0, R0, null, '#f2c14e', 18); });
  }
  if (t > xy - .1) tag('xylem', cx, 110, t, xy, { bg: AQD, size: 78 });
  if (t > st - .1) { const z = pop(t, st - .1); at(1690, 560, z, () => { line([[0, 260], [0, -130], [90, -230]], 66, KK); line([[0, 260], [0, -130], [90, -230]], 48, WHITE); for (let i = 0; i < 6; i++) line([[-20, 220 - i * 62], [20, 196 - i * 62]], 18, RED); }, .06); txt('=', 1545, 560, 130, KK, { w: 900, halo: WHITE }); }
});
sfx(K('c2', /trunk/, 0, .15), 'pop'); sfx(K('c2', XY, 0, .48), 'ding'); sfx(K('c2', /straws/, 0, .65), 'boing'); sfx(K('c2', /leaves/, 0, .96), 'chime');

/* ---------- 4: adhesion in three tubes ---------- */
scene('c3', t => {
  boil(t); put(paper('tubes', ['#fde9c4', '#fbd9a5', '#fff3dc', '#fce0c8'])); const sk = K('c3', /stick/, 0, .2), ad = K('c3', /adh/, 0, .55), sn = K('c3', /skinny/, 0, .72), up = K('c3', /creep/, 0, .9);
  const rise = mv(t, sk - .3, 1.8), Y = 890;
  [[330, 210, 90], [720, 110, 172], [1030, 46, 410]].forEach(([x, w, h], i) => { const y = Y - h * (i === 2 ? lerp(rise * .55, 1, mv(t, sn - .1, 1.3)) : rise);
    ctx.save(); ctx.beginPath(); ctx.rect(x - w / 2, 0, w, 960); ctx.clip(); ctx.beginPath(); ctx.moveTo(x - w / 2, y - 26); ctx.quadraticCurveTo(x, y + 30, x + w / 2, y - 26); ctx.lineTo(x + w / 2, 960); ctx.lineTo(x - w / 2, 960); ctx.closePath(); fs(AQ, AQD, 8); ctx.restore();
    for (const q of [-1, 1]) line([[x + q * w / 2, 300], [x + q * w / 2, 960]], 12, KK); ell(x, 300, w / 2, 12, '#ffffffaa', KK, 8);
    const a = win(t, sk, i === 2 ? 1e9 : sn, .3); A(a, () => { for (const q of [-1, 1]) arrow([x + q * (w / 2 + 40), y + 70], [x + q * (w / 2 + 40), y - 30], 1, 10, RED, 26); }); });
  box(110, 890, 1130, 130, 30, AQ, KK, 11); line([[130, 912], [1220, 912]], 7, '#bfe6fb');
  if (t > ad - .1) { tag('adhesion', 680, 120, t, ad, { bg: RED, size: 80 }); }
  if (t > ad + .5) tag('sticks to the walls', 680, 225, t, ad + .6, { bg: WHITE, fg: RED, size: 46 });
  if (t > sn - .1) tag('skinny!', 1200, 400, t, sn, { bg: PUR, size: 52, rot: .05 });
  maple(1600, 1010, 1.25, t, { mood: t > up - .2 ? 'grin' : 'happy', look: -1, arms: t > sn ? [2.2, .5] : [.5, .5] });
});
sfx(K('c3', /stick/, 0, .2), 'pop'); sfx(K('c3', /adh/, 0, .55), 'ding'); sfx(K('c3', /skinny/, 0, .72), 'whoosh');
scene('c4', t => {
  boil(t); put(meadow()); const on = K('c4', /only/, 0, .35), tm = K('c4', /tummy/, 0, .62), sg = K('c4', /stronger/, 0, .97), Y = 820;
  poly([[330, 1030], [400, 860], [420, -20], [800, -20], [820, 860], [900, 1030]], BARK, KK, 12); for (let i = 0; i < 5; i++) line([[455 + i * 76, 0], [448 + i * 80, 960]], 5, '#5a3524');
  box(560, -40, 100, 1040, 16, '#ddf1fb', KK, 10); const y = lerp(1000, Y, mv(t, T('c4') + .2, Math.max(1, tm - T('c4') - .5))); ctx.save(); ctx.beginPath(); ctx.rect(565, y - 10, 90, 1000 - y); ctx.clip(); box(565, y, 90, 1000 - y, 4, AQ); ctx.restore();
  drip(610, y - 40, .5, t, { mood: t > tm ? 'sad' : 'happy', col: '#37c3e8' });
  panda(1250, 1010, 1.75, t, { mood: t > sg - .6 ? 'think' : t > tm ? 'wow' : 'happy', look: -1, arms: t > tm - .2 ? [1.5, .5] : [.5, .5] });
  seg([665, Y], [1130, Y], pr(t, tm - .3, .5), 11, RED, [26, 20]); if (t > on - .1) tag('only this high', 1250, 130, t, on + .2, { bg: RED, size: 60 });
  if (t > tm) { arrow([740, 700], [740, 90], pr(t, tm + .2, .9), 16, WHITE, 46); say('?', 740, 760, t, tm + .9, 120, WHITE, { w: 900, halo: KK }); }
});
sfx(K('c4', /tummy/, 0, .62), 'boing'); sfx(K('c4', /stronger/, 0, .97), 'click');

/* ---------- 5: cohesion, holding hands ---------- */
scene('c5', t => {
  boil(t); put(paper('hearts', ['#fbd3e0', '#f7b9d0', '#fde6ee', '#f9c6d8'])); const ot = K('c5', /each/, 0, .3), co = K('c5', /coh/, 0, .55), ha = K('c5', /hands/, 0, .85), ch = K('c5', /chain/, 0, .98);
  box(330, -40, 330, 1160, 10, '#e4f4fc', KK, 14); for (const q of [0, 1, 2]) line([[330, 200 + q * 330], [372, 200 + q * 330]], 10, KK);
  const k = mv(t, ot - .3, .9), rise = 120 * Math.max(0, t - ha) * pr(t, ha, .8), sp = 178;
  const pts = [...Array(13)].map((_, i) => { const y = -60 + i * sp - rise % sp; return [495 + (1 - k) * (rnd(i) - .5) * 190 + Math.sin(t * 2 + i) * 5, y + (1 - k) * (rnd(i + 7) - .5) * 60]; });
  const hk = pr(t, ha - .5, .4); if (hk > 0) for (let i = 0; i < 12; i++) { const a = pts[i], b = pts[i + 1]; for (const q of [-1, 1]) { const p = [[a[0] + q * 50, a[1] + 20], [a[0] + q * 88, a[1] + sp / 2 + 5], [b[0] + q * 50, b[1] + 10]]; curve(p, 20, KK, hk); curve(p, 10, AQ, hk); } }
  pts.forEach((p, i) => drip(p[0], p[1], .98, t, { i, mood: k > .5 ? 'grin' : 'happy', col: i === 3 ? '#37c3e8' : AQ }));
  /* the friends hold hands too, in front of a big crayon heart */
  const hb = pop(t, ot - .1) * (1 + .025 * Math.sin(t * 5)); at(1280, 560, hb, () => { ctx.beginPath(); ctx.moveTo(0, 440); ctx.bezierCurveTo(-840, 0, -560, -600, 0, -250); ctx.bezierCurveTo(560, -600, 840, 0, 0, 440); ctx.closePath(); fs('#f58fb4', KK, 11); });
  const ak = mv(t, ha - .6, .5), a2 = lerp(.5, 1.45, ak); panda(1105, 810, 1.12, t, { mood: 'grin', look: 1, arms: [.5, a2] }); maple(1425, 810, 1.12, t, { mood: 'grin', look: -1, arms: [a2, .5] });
  if (t > co - .1) tag('cohesion', 1280, 120, t, co, { bg: PUR, size: 84 }); if (t > ha - .1) tag('drops hold hands', 1280, 1015, t, ha, { bg: WHITE, fg: PUR, size: 54 });
});
sfx(K('c5', /each/, 0, .3), 'pop'); sfx(K('c5', /coh/, 0, .55), 'ding'); sfx(K('c5', /hands/, 0, .85), 'chime');

/* ---------- 6: the leaf and the big pull ---------- */
const STO = [880, 420], VEIN = [[430, 1180], [430, 930], [470, 740], [600, 570], [740, 470], STO];
function stoma(x, y, s, open) { at(x, y, s, () => { raw(() => ell(0, 0, 60, 30 * open + 3, '#173a22')); for (const q of [-1, 1]) { ctx.beginPath(); ctx.moveTo(-84, 0); ctx.quadraticCurveTo(0, q * (70 + 34 * open), 84, 0); ctx.quadraticCurveTo(0, q * (26 * open + 4), -84, 0); ctx.closePath(); fs('#a8d05a', KK, 8); } }); }
scene('c6', t => {
  boil(t); put(paper('sky6', ['#bfe3f5', '#a9d6f0', '#d9eef8', '#c6dcf3'], { ang: .12, len: 200 }));
  const so = K('c6', /st[ou]m/, 0, .4), su = K('c6', /sun/, 0, .55), dr = K('c6', /drifts/, 0, .82), tp = K('c7', /transp/, 0, .2), tg = K('c7', /tugs/, 0, .62), wc = K('c7', /whole/, 0, .8), k1 = T('k1');
  const kk = [K('k1', /sticks/, 0, .2), K('k1', /holds/, 0, .35), K('k1', /pulled/, 0, .55), K('k1', /sun/, 0, .82)];
  if (t > kk[3] - .1) glow(1660, 190, 420, '#ffc21a', .6 + .3 * Math.sin(t * 6));
  sunny(1660, 190, 105, t, t > su - .2 ? 'grin' : 'happy');
  /* leaf and stem */
  curve(VEIN.slice(0, 4), 130, KK); curve(VEIN.slice(0, 4), 112, '#79b043');
  ctx.beginPath(); ctx.moveTo(380, 760); ctx.bezierCurveTo(240, 330, 620, 60, 1330, 190); ctx.bezierCurveTo(1290, 640, 830, 860, 380, 760); ctx.closePath(); fs(GR, KK, 13);
  for (const [a, b] of [[[560, 610], [520, 400]], [[720, 490], [700, 270]], [[600, 590], [840, 690]], [[780, 450], [1010, 560]]]) line([a, b], 11, '#8cc25a');
  curve(VEIN, 96, '#2c6a35'); curve(VEIN, 76, '#ddf1fb'); line([STO, [1260, 225]], 13, '#8cc25a');
  const op = mv(t, so - .2, .7); for (const [x, y, s] of [[560, 330, .62], [1080, 350, .7], [960, 660, .62]]) stoma(x, y, s, op);
  stoma(STO[0] + 20, STO[1], 1.15, op);
  if (t > su - .1) for (let i = 0; i < 3; i++) { const u = (t * .8 + i / 3) % 1, a = [1500 - i * 20, 230 + i * 45], b = [1130 - i * 10, 270 + i * 55]; A(win(t, su - .1, kk[0], .3) * Math.sin(PI * u), () => line([mix(a, b, u * .8), mix(a, b, u * .8 + .2)], 13, '#f5a31f')); }
  /* the chain: one step up for each drop that leaves */
  const SP = .128, per = .95, u0 = Math.max(0, (t - dr) / per), gate = t < dr ? 0 : t < tg ? Math.min(1, u0) : 0;
  let of = t < dr ? 0 : io(clamp((t - dr) / .9)); if (t > tg - .3) { const v = (t - tg + .3) / per, n = Math.floor(v); of = 1 + n + io(clamp((v - n) * 1.5)); }
  const fr2 = of % 1, n0 = Math.floor(of), pts = [], ids = []; for (let j = 0; j < 9; j++) { const s = 1 - SP * .3 - j * SP + fr2 * SP; if (s > 0 && s <= 1 - SP * .3 + .001) { pts.push(pathAt(VEIN, s)); ids.push(j + n0); } }
  for (let i = 0; i + 1 < pts.length; i++) { line([pts[i], pts[i + 1]], 24, KK); line([pts[i], pts[i + 1]], 13, AQ); }
  pts.forEach((p, i) => drip(p[0], p[1], .5, t, { i: ids[i], mood: t > tg ? 'grin' : 'happy', col: ids[i] === 5 ? '#37c3e8' : AQ }));
  /* vapour leaves from the opening */
  for (let n = 0; n <= n0; n++) { if (!of) break; const t0 = n === 0 ? dr + .1 : tg - .3 + (n - 1) * per + .1, u = (t - t0) / 2.6; if (u > 0 && u < 1) { const p = [STO[0] + 30 + u * 380, STO[1] - u * 520 + Math.sin(u * 9 + n) * 22]; vapor(p[0], p[1], lerp(.5, .72, u), Math.min(1, u * 8) * (1 - u)); } }
  if (t > dr) A(win(t, dr, 1e9), () => wisp(920, 330, t));
  /* labels */
  if (t > so - .1 && t < tp) { arrow([800, 905], [885, 500], pr(t, so - .1, .4), 11, KK); tag('stomata', 800, 950, t, so, { bg: GRD, size: 70 }); }
  if (t > tp - .1) tag('transpiration', 870, 950, t, tp, { bg: AQD, size: 74 });
  if (t > tg - .1 && t < k1) { arrow([250, 980], [250, 560], .75 + .25 * Math.sin(t * 5), 22, RED, 56); tag('tug!', 210, 440, t, tg, { bg: RED, size: 62, rot: -.06 }); }
  if (t < kk[0] - .2) maple(1590, 1010, 1.15, t, { mood: t > dr && t < tp ? 'wow' : t > wc ? 'grin' : 'happy', look: -1, arms: t > wc ? [2.5, 2.5] : [.5, .5] });
  [['sticks to walls', kk[0], RED], ['holds hands', kk[1], PUR], ['pulled from the top', kk[2], AQD]].forEach(([s, t0, c], i) => tag(s, 1580, 500 + i * 130, t, t0, { bg: c, size: 54 }));
  if (t > kk[3] - .1) { tag('the sun does the work!', 1560, 910, t, kk[3], { bg: '#e07b00', size: 50, rot: -.03 }); }
});
sfx(K('c6', /st[ou]m/, 0, .4), 'pop'); sfx(K('c6', /sun/, 0, .55), 'sparkle'); sfx(K('c6', /drifts/, 0, .82), 'whoosh'); sfx(K('c7', /transp/, 0, .2), 'ding'); sfx(K('c7', /tugs/, 0, .62), 'boing'); sfx(K('c7', /whole/, 0, .8), 'chime');
[[/sticks/, .2], [/holds/, .35], [/pulled/, .55], [/sun/, .82]].forEach(([r, f]) => sfx(K('k1', r, 0, f), 'click'));

/* ---------- 7: do the roots push? ---------- */
function tallTree(x, y, h, k) { at(x, y, k, () => { for (const g of [-1, -.4, .4, 1]) { const p = [[0, -10], [g * 60, 30], [g * 130, 70]]; curve(p, 26, KK); curve(p, 15, '#c99a6b'); } poly([[-58, 10], [-34, -80], [-20, -h + 60], [20, -h + 60], [34, -80], [58, 10]], BARK, KK, 10); for (let i = 0; i < 7; i++) { const f = i / 6; sq((i % 2 ? 1 : -1) * 22, -h * .42 - f * h * .5, 150 - f * 78, 54, 2.2, i % 2 ? GR : '#79b043', KK, 8); } }); }
scene('n1', t => {
  boil(t); put(meadow()); const ps = K('n1', /push/, 0, .6), cf = K('n1', /careful/, 0, .97), sm = K('n2', /small/, 0, .35), tl = K('n2', /tallest/, 0, .5), th = K('n2', /^(thirty|30)/, 0, .8), pl = K('n3', /pull/, 0, .7), top = K('n3', /top/, 0, .95);
  /* small plant */
  const k = pop(t, sm - .3); if (k > 0) at(330, 950, k, () => { for (const g of [-1, 0, 1]) line([[0, 0], [g * 46, 62]], 9, '#c99a6b'); curve([[0, 0], [4, -70], [0, -150]], 22, KK); curve([[0, 0], [4, -70], [0, -150]], 11, '#79b043'); leaf(0, -80, .75, -.5); leaf(0, -80, .75, PI + .5); leaf(0, -145, .7, -1.2); }); arrow([200, 970], [200, 830], pr(t, sm, .4), 18, '#b5622a', 44); check(330, 720, 1, t, sm + .5);
  const big = mv(t, tl - .4, 1), x = 760; tallTree(x, 955, 850, lerp(.62, 1, big));
  if (t < sm - .2) { for (const q of [-1, 1]) arrow([x + q * 130, 1010], [x + q * 130, 760], pr(t, ps - .2, .5) * (.85 + .15 * Math.sin(t * 8)), 24, '#b5622a', 58); tag('roots push?', 330, 850, t, ps, { bg: '#b5622a', size: 62 }); cross(330, 720, 1.5, t, cf); }
  /* 30 floors */
  const b = pop(t, th - .3); if (b > 0) at(1130, 955, b, () => { box(-95, -720, 190, 720, 8, '#c9b6dd', KK, 10); for (let r = 0; r < 30; r++) for (let c = 0; c < 4; c++) raw(() => box(-74 + c * 40, -706 + r * 23.4, 26, 13, 2, (r * 3 + c * 5) % 7 < 3 ? '#ffe27a' : '#7d6a99')); }); if (t > th - .1) tag('30 floors', 1130, 985, t, th, { bg: PUR, size: 50 });
  /* pull from the top */
  if (t > T('n3') - .2) { const z = pr(t, T('n3') - .2, .4); A(z, () => { line([[x, 930], [x, 190]], 34, KK); line([[x, 930], [x, 190]], 22, '#ddf1fb'); for (let i = 0; i < 9; i++) { const yy = 930 - ((i * 84 + Math.max(0, t - pl) * 150) % 750); tear(x, yy, .2); } }); arrow([x + 240, 330], [x + 240, 90], pr(t, pl - .1, .4), 30, RED, 66); tag('PULL', 470, 210, t, pl, { bg: RED, size: 86 }); }
  sunny(1690, 180, 95, t, t > pl ? 'grin' : 'happy');
  panda(1590, 1010, 1.2, t, { mood: t < cf ? 'happy' : t < sm ? 'wow' : t > tl && t < T('n3') ? 'wow' : 'grin', look: -1, arms: t > pl ? [2.5, 2.5] : [.5, .5] });
});
sfx(K('n1', /push/, 0, .6), 'pop'); sfx(K('n1', /careful/, 0, .97), 'buzz'); sfx(K('n2', /small/, 0, .35), 'pop'); sfx(K('n2', /tallest/, 0, .5), 'whoosh'); sfx(K('n2', /^(thirty|30)/, 0, .8), 'pop'); sfx(K('n3', /pull/, 0, .7), 'chime');

/* ---------- 8: your turn ---------- */
function potted(x, y, s, t, sway, happy) { at(x, y, s, () => { const sw = Math.sin(t * 2.2) * sway + sway * .8, st = [[0, -130], [sw * .3, -260], [sw, -400]]; curve(st, 30, KK); curve(st, 17, '#79b043'); [[-.5, -230], [PI + .5, -230], [-.4, -320], [PI + .4, -320], [-.9, -400], [PI + .9, -400]].forEach(([r, yy], i) => leaf(sw * (-yy - 130) / 270, yy, 1.15, r + sw * .004, i % 2 ? GR : '#79b043')); poly([[-115, -150], [115, -150], [84, 0], [-84, 0]], '#d9703f', KK, 10); box(-128, -172, 256, 44, 12, '#e58553', KK, 10); ell(0, -170, 104, 12, '#5a3524'); at(0, -62, .9, () => { eyes(t, 30, -8, happy, 8); at(0, 16, 1, () => snout2(happy)); }); for (const q of [-60, 55]) tear(q, -172, .16); }); }
const foggy = () => art('fog', 960, H, g => { pen(g, rect(0, 0, 960, H), ['#cdd5de', '#b9c4d1', '#dfe4ea', '#aebccb'], { ang: .08, len: 180, lw: 11 }); pen(g, rect(0, 930, 960, 150), ['#9fb59a', '#8ca68c', '#b3c4a8'], { ang: -1.3, len: 44, lw: 6 }); });
const breezy = () => art('breeze', 960, H, g => { pen(g, rect(0, 0, 960, H), ['#fde3a7', '#fbd48a', '#fff0c9', '#f9cf9a'], { ang: .08, len: 180, lw: 11 }); pen(g, rect(0, 930, 960, 150), ['#d3c45f', '#c2b552', '#e0d583'], { ang: -1.3, len: 44, lw: 6 }); });
scene('t1', t => {
  boil(t); const fg = K('t1', /fog/, 0, .45), br = K('t1', /breeze/, 0, .72), wh = K('t1', /which/, 0, .8), a1 = T('a1'), wk = K('a1', /weak/, 0, .97), a2 = T('a2'), fa = K('a2', /fast/, 0, .3), cl = K('a2', /climbs/, 0, .65), wn = K('a2', /wins/, 0, .97);
  ctx.drawImage(foggy(), 0, 0); ctx.drawImage(breezy(), 960, 0); sunny(1800, 130, 72, t, 'happy');
  /* wind */
  for (let i = 0; i < 5; i++) { const u = (t * .45 + i * .23) % 1, x = 960 + u * 1000 - 120, y = 300 + i * 120; A(Math.sin(PI * u) * pr(t, br - .5, .5), () => curve([[x, y], [x + 80, y - 18], [x + 170, y + 14], [x + 250, y - 6]], 11, WHITE)); }
  potted(480, 985, 1.25, t, 3, t > a1 && t < a2 ? 'sad' : 'happy'); potted(1440, 985, 1.25, t, 26, t > fa ? 'grin' : 'happy');
  if (t > a1) { for (let i = 0; i < 3; i++) { const u = ((t - a1) * .35 + i / 3) % 1, q = i - 1; vapor(480 + q * 190 + Math.sin(u * 8) * 10, 500 - Math.sin(PI * u) * 45, .34, .9); } arrow([700, 900], [700, 820], pr(t, wk - .3, .4), 12, RED, 32); }
  if (t > a2) { for (let i = 0; i < 9; i++) { const u = ((t - fa + .3) * .65 + i / 9) % 1; if (t > fa - .3 + 0) vapor(1440 + (rnd(i) - .5) * 260 + u * 420, 610 - rnd(i + 4) * 170 - u * 170, .4, Math.sin(PI * u)); } arrow([1200, 930], [1200, 500], pr(t, cl - .2, .5) * (.9 + .1 * Math.sin(t * 7)), 30, RED, 70); for (let i = 0; i < 4; i++) if (t > cl) { const u = (t * .9 + i / 4) % 1; tear(1440 + 10 * u, lerp(790, 500, u), .22); } }
  for (let i = 0; i < 6; i++) { const x = (i * 210 + t * 16) % 1180 - 110, y = 250 + (i * 173) % 640; ctx.save(); ctx.beginPath(); ctx.rect(0, 0, 957, H); ctx.clip(); raw(() => cloud(x, y, 1.25, '#eef2f6', .55 * pr(t, fg - .6, .8))); ctx.restore(); }
  line([[960, -10], [960, 1090]], 16, KK);
  tag('cool, thick fog', 400, 110, t, fg, { bg: '#5f7388', size: 56 }); tag('warm, dry breeze', 1340, 110, t, br, { bg: '#d9822b', size: 56 });
  if (t > wh - .1 && t < a1) tag('Which drinks faster?', 960, 260, t, wh, { bg: RED, size: 66 });
  if (t > wk - .1 && t < a2 + .5) tag('weak pull', 480, 260, t, wk, { bg: RED, size: 58 }); if (t > cl - .1) tag('strong pull', 1340, 260, t, cl, { bg: RED, size: 62 });
  countdown(t, 'pause', 960, 500, 110); check(1700, 420, 1.7, t, wn); confetti(t, wn, 80);
});
sfx(K('t1', /fog/, 0, .45), 'pop'); sfx(K('t1', /breeze/, 0, .72), 'whoosh'); sfx(K('t1', /which/, 0, .8), 'ding'); sfx(K('a1', /weak/, 0, .97), 'boing'); sfx(K('a2', /fast/, 0, .3), 'whoosh'); sfx(K('a2', /climbs/, 0, .65), 'pop'); sfx(K('a2', /wins/, 0, .97), 'sparkle');

/* ---------- 9: callback, all the way up ---------- */
scene('end', t => {
  boil(t); const su = K('end', /sun/, 0, .4), ha = K('end', /hands/, 0, .6), dp = K('end', /^drip/, 0, .65), al = K('end', /way/, 0, .8), nb = K('end', /bucket/, 0, .95), k = mv(t, dp - .3, Math.max(1.4, al - dp + .9)), cy = lerp(2160, 0, k);
  put(forest(), cy); ctx.save(); ctx.translate(0, -cy);
  line([[TX, 3080], [TX, 560]], 96, KK); line([[TX, 3080], [TX, 560]], 76, '#ddf1fb');
  const y0 = lerp(2790, 600, k), sp = 130; const c = pr(t, ha - .4, .4); for (let i = 0; i < 9; i++) { const y = y0 + i * sp - (k <= 0 ? (t * 30) % 1 : 0); if (i && c > 0 && y < 3060) { line([[TX, y - sp], [TX, y]], 26, KK); line([[TX, y - sp], [TX, y]], 14, AQ); } }
  for (let i = 8; i >= 0; i--) if (y0 + i * sp < 3060) drip(TX + (i ? Math.sin(t * 3 + i) * 5 : 0), y0 + i * sp, i ? .6 : .86, t, { i, mood: i ? 'happy' : 'grin', col: i ? AQ : '#37c3e8', arms: i ? 0 : k >= 1 ? 2.5 : 0 });
  panda(1420, 3150, 1.15, t, { mood: 'happy', look: -1, arms: [.9, .5] }); bucket(1270, 3080, 1, 0);
  const ar = t > dp + (al - dp) * .7; maple(1240, 822, .98, t, { mood: ar ? 'grin' : 'happy', look: -1, arms: ar ? [2.4 + Math.sin(t * 8) * .2, 2.4 - Math.sin(t * 8) * .2] : [.5, .5] }); finch(1640, 752, .8, t);
  [[470, 560, 2.6], [330, 420, 3.6], [560, 420, -1.9], [960, 470, -.5], [1060, 330, -1.1], [1430, 480, -.2], [1560, 360, -.9]].forEach(([x, y, r], i) => { leaf(x, y, .95, r + Math.sin(t * 1.6 + i) * .06, i % 2 ? GR : '#86b440'); tear(x + Math.cos(r) * 78, y + Math.sin(r) * 78 + 6, .36); });
  ctx.restore();
  /* Pepper drops the bucket at the top */
  const pk = mv(t, al, .7); if (pk > 0) { panda(380, lerp(1500, 1075, pk), .95, t, { mood: 'grin', look: 1, arms: t > nb - .2 ? [2.5, 2.5] : [.5, .9] }); const f = Math.max(0, t - nb + .1); bucket(590, lerp(1440, 960, pk) + (f > 0 ? -380 * f + 900 * f * f : 0), .85, f * 4, 0); }
  sunny(1710, 170, 100, t, 'grin'); if (t > su - .1) tag('sun pulls', 1420, 130, t, su, { bg: '#e07b00', size: 60 }); if (t > ha - .1) tag('drops hold hands', 1310, 250, t, ha, { bg: PUR, size: 54 });
  confetti(t, al + .3, 90);
});
sfx(K('end', /sun/, 0, .4), 'click'); sfx(K('end', /hands/, 0, .6), 'click'); sfx(K('end', /^drip/, 0, .65), 'whoosh'); sfx(K('end', /way/, 0, .8) + .3, 'sparkle'); sfx(K('end', /bucket/, 0, .95), 'boing');
start();
