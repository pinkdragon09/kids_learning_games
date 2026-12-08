/* Breadboard Hands-On (Circuit Lab Hands-On Lab 2). Drawn with tools/hands-kit.js.
   Layout: a breadboard on the left of the stage, a close-up panel on the right, a 9 V battery bottom-left.
   Build: red jumper + rail (col 2) → a3 · resistor c3–c7 · LED long leg e7, short leg e8 · black jumper a8 → − rail (col 9). */
const Q = {
  hookT: T('hook'), kit: [/breadboard/i, /nine/i, /resistor/i, /LED/i, /jumper/i].map(re => wt('kit', re, 0, .5)),
  last: wt('rule', /last/i, 0, .4), off: wt('rule', /off/i, 0, .9),
  joined: wt('recall', /joined/i, 0, .5), rails: wt('recall', /rails/i, 0, .85),
  fold: wt('bend1', /fold/i, 0, .6), four: wt('bend2', /four/i, 0, .7),
  cut: wt('trim', /cutters/i, 0, .55), hold: wt('trim', /hold/i, 0, .8),
  line: wt('push1', /line/i, 0, .3), push: wt('push1', /push/i, 0, .7), close: wt('push2', /close/i, 0, .3), half: wt('push2', /half/i, 0, .7),
  long: wt('led1', /long/i, 0, .5), plus: wt('led1', /plus/i, 0, .9),
  ledIn: wt('led2', /long/i, 0, .2), same: wt('led2', /same/i, 0, .45), short: wt('led2', /short/i, 0, .8),
  red: wt('jump1', /red/i, 0, .6), black: wt('jump1', /black/i, 0, .85),
  rj: wt('jump2', /run/i, 0, .2), bj: wt('jump3', /run/i, 0, .2),
  trace: wt('check1', /trace/i, 0, .5),
  ck: [/plus/i, /red/i, /resistor/i, /LED/i, /black/i, /minus/i].map((re, i) => wt('check2', re, 0, .1 + i * .1)), shares: wt('check2', /shares/i, 0, .85),
  both: wt('check3', /both/i, 0, .5),
  snapR: wt('power1', /red/i, 0, .45), snapB: wt('power1', /black/i, 0, .75),
  lights: wt('power2', /lights/i, 0, .2), unplug: wt('power2', /unplug/i, 0, .7),
  t8: wt('try', /eight/i, 0, .3), t9: wt('try', /nine/i, 0, .6),
  gap: wt('ans1', /gap/i, 0, .9), move: wt('ans2', /move/i, 0, .1), lit2: wt('ans2', /lights/i, 0, .9),
  m1w: wt('m1', /half/i, 0, .4), m1r: wt('m1', /connected/i, 0, .95), m2w: wt('m2', /wrong/i, 0, .3), m2r: wt('m2', /dark/i, 0, .95),
  rc1: wt('recap', /power/i, 0, .2), rc2: wt('recap', /push/i, 0, .5), rc3: wt('recap', /red/i, 0, .8)
};
const B = makeBoard(300, 228, 14, 46, false);
const PX = 1100, PW = 700, PCX = PX + PW / 2, PY = 228, PH = 672;
const H_ = (c, r) => B.hole(c, r), R_ = (r, c) => B.rail(r, c);
const BAT = { x: 196, y: 772, s: .55 };
const boardOn = t => win(t, T('recall') - .2, T('mistakes') - .2, .5, .5);
const panelOn = (t, a, b) => win(t, T(a) - .1, T(b) - .1, .3, .3);

/* ---------- build state from the time ---------- */
const resK = t => easeInOut(prog(t, Q.push - .2, .9));           // resistor pushed into the board
const ledK = t => easeInOut(prog(t, Q.ledIn - .1, .9));
const redJ = t => easeInOut(prog(t, Q.rj + .2, 1.2));            // red jumper end travels from the rail to a3
const blkJ = t => easeInOut(prog(t, Q.bj + .2, 1.2));
const blackCol = t => t < T('try') - .1 ? 8 : lerp(9, 8, easeInOut(prog(t, Q.move, 1)));
const snapK = (t, w) => easeInOut(prog(t, (w === 'r' ? Q.snapR : Q.snapB) - .2, 1));
const lit = t => Math.max(win(t, Q.lights - .3, T('try') - .1, .3, .3), prog(t, Q.lit2 - .6, .4));
const LOOP = () => [R_('tp', 1), R_('tp', 2), H_(3, 'a'), H_(3, 'c'), H_(7, 'c'), H_(7, 'e'), H_(8, 'e'), H_(8, 'a'), R_('tm', 9), R_('tm', 1)];

function drawBoardScene(t) {
  const a = boardOn(t); if (a <= 0) return;
  withAlpha(a, () => {
    const strips = [], rails = [];
    const sj = win(t, Q.joined - .3, E('recall') + .3);
    strips.push([3, 'top', 'rgba(23,104,81,.22)', sj]);
    rails.push(['tp', 'rgba(208,52,44,.16)', win(t, Q.rails - .3, E('recall') + .3)], ['tm', 'rgba(47,111,208,.16)', win(t, Q.rails - .1, E('recall') + .3)]);
    strips.push([3, 'top', 'rgba(23,104,81,.22)', win(t, Q.line - .2, E('push2'))], [7, 'top', 'rgba(23,104,81,.22)', win(t, Q.line - .2, E('push2'))]);
    strips.push([7, 'top', 'rgba(26,127,75,.28)', win(t, Q.same - .3, E('led2') + .2)], [8, 'top', 'rgba(230,155,0,.22)', win(t, Q.short - .3, E('led2') + .2)]);
    const ckA = i => win(t, Q.ck[i] - .1, E('check2') + .2, .2, .3);
    [[3, 1], [7, 2], [8, 3]].forEach(([c, i]) => strips.push([c, 'top', 'rgba(26,127,75,.25)', ckA(i)]));
    strips.push([8, 'top', 'rgba(230,155,0,.3)', win(t, Q.t8 - .2, Q.move + .5)], [9, 'top', 'rgba(230,155,0,.3)', win(t, Q.t9 - .2, Q.move + .5)]);
    B.draw({ strips, rails });
    // the red jumper, + rail col 2 → a3
    if (t > Q.rj) { const k = redJ(t), [x0, y0] = R_('tp', 2), [x1, y1] = H_(3, 'a'), ex = lerp(x0 + 60, x1, k), ey = lerp(y0 - 70, y1, k); jumper(x0, y0, ex, ey, C.red, 30); }
    // the black jumper, row (8 or 9) a → − rail col 9
    if (t > Q.bj) { const k = blkJ(t), [x1, y1] = R_('tm', 9), [x0, y0] = H_(blackCol(t), 'a'); jumper(lerp(x1 + 50, x0, k), lerp(y1 - 70, y0, k), x1, y1, '#1c1f1e', 30); }
    // resistor c3 – c7, coming down from above
    if (t > Q.line - .3) {
      const k = resK(t), [x1, y] = H_(3, 'c'), [x2] = H_(7, 'c'), dy = -90 * (1 - k);
      withAlpha(prog(t, Q.line - .3, .3), () => {
        if (k < 1) { ctx.fillStyle = 'rgba(0,0,0,.08)'; rr(x1, y - 14, x2 - x1, 28, 14); ctx.fill(); }
        resistor(x1, y + dy, x2, y + dy, { seat: k > .98 });
      });
      handTrack(t, [[Q.line - .3, Q.push + .7, (x1 + x2) / 2, y - 90, (x1 + x2) / 2, y - 6, 90, 'pinch']]);
    }
    // LED: long leg e7, short leg e8
    if (t > Q.ledIn - .4) {
      const k = ledK(t), [x1, y] = H_(7, 'e'), [x2] = H_(8, 'e'), dy = -80 * (1 - k);
      withAlpha(prog(t, Q.ledIn - .4, .3), () => ledTop(x1, y + dy, x2, y + dy, '#e8413a', lit(t), { seat: k > .98 }));
      handTrack(t, [[Q.ledIn - .4, Q.ledIn + .9, (x1 + x2) / 2, y - 110, (x1 + x2) / 2, y - 30, 90, 'pinch']]);
    }
    // battery + snap leads
    battery9(BAT.x, BAT.y, BAT.s);
    const loose = (dx) => [BAT.x + dx, BAT.y - 190];
    const rEnd = R_('tp', 1), bEnd = R_('tm', 1), kr = snapK(t, 'r'), kb = snapK(t, 'b');
    snapLeads(BAT.x, BAT.y, BAT.s, [lerp(loose(-60)[0], rEnd[0], kr), lerp(loose(-60)[1], rEnd[1], kr)], [lerp(loose(60)[0], bEnd[0], kb), lerp(loose(60)[1], bEnd[1], kb)]);
    handTrack(t, [[Q.snapR - .3, Q.snapR + .8, BAT.x - 60, BAT.y - 190, rEnd[0], rEnd[1], -30, 'pinch'],
                  [Q.snapB - .3, Q.snapB + .8, BAT.x + 60, BAT.y - 190, bEnd[0], bEnd[1], -30, 'pinch']], .8);
    // current flowing when lit
    const L = lit(t); if (L > 0) withAlpha(L, () => flow(LOOP(), t, 100, 7, 44));
    // jumper hands
    handTrack(t, [[Q.rj + .2, Q.rj + 1.4, R_('tp', 2)[0] + 60, R_('tp', 2)[1] - 70, H_(3, 'a')[0], H_(3, 'a')[1], 60, 'pinch'],
                  [Q.bj + .2, Q.bj + 1.4, R_('tm', 9)[0] + 50, R_('tm', 9)[1] - 70, H_(8, 'a')[0], H_(8, 'a')[1], 120, 'pinch'],
                  [Q.move, Q.move + 1, H_(9, 'a')[0], H_(9, 'a')[1], H_(8, 'a')[0], H_(8, 'a')[1], 120, 'pinch']]);
    // tracing finger along the loop
    const tr = win(t, Q.trace - .2, Q.shares, .3, .3);
    if (tr > 0) {
      const pts = LOOP().slice(1, 9), k = clamp((t - Q.ck[0]) / Math.max(1, Q.ck[5] + .6 - Q.ck[0]));
      const seg = k * (pts.length - 1), i = Math.min(pts.length - 2, Math.floor(seg)), f = seg - i;
      handAt(lerp(pts[i][0], pts[i + 1][0], f), lerp(pts[i][1], pts[i + 1][1], f), 25 * RAD, 'point', tr, .8);
    }
    // your-turn gap marker
    withAlpha(win(t, Q.gap - .4, Q.move + .3), () => {
      const xm = (B.cx(8) + B.cx(9)) / 2, y = B.hy('c'); cross(xm, y, 1.1); pill('gap', xm, y - 150, 30, C.badSoft, C.bad, 20, 52);
    });
    withAlpha(win(t, Q.t8 - .2, T('ans1')), () => pill('?', B.cx(8.5), B.hy('a') - 110, 40, C.ampSoft, C.amp, 20, 70));
    sparkles(...H_(7, 'e'), 90, t, Q.lights); sparkles(...H_(7, 'e'), 90, t, Q.lit2);
    badge('unplug first, then look again', B.x0 + B.w / 2, 880, 30, C.bad, C.badSoft, win(t, Q.unplug - .2, T('try') - .1));
  });
}

/* ---------- close-up panel ---------- */
function panel(a, fn) { withAlpha(a, () => { rr(PX, PY, PW, PH, 28); ctx.fillStyle = '#f2f7f5'; ctx.fill(); fn(); }); }
// resistor seen from the side, big: legs straight (bend 0) or folded down (bend 1); trim shortens them
function resistorSide(cx, cy, bend, trimK, t) {
  const leg = lerp(230, 130, trimK), piv = 120;
  [-1, 1].forEach(s => {
    const ang = lerp(0, Math.PI / 2, bend), px = cx + s * piv;
    wire([[cx + s * 100, cy], [px, cy], [px + s * Math.cos(ang) * leg, cy + Math.sin(ang) * leg]], C.lead, 8);
    if (trimK > 0 && trimK < 1.01) {   // the clipped bits fly off
      const f = prog(t, Q.cut + .3, 1.1);
      if (f > 0 && f < 1) withAlpha(1 - f, () => wire([[px + s * 0, cy + 130 + 240 * f], [px + s * 30 * f, cy + 230 + 240 * f]], C.lead, 8));
    }
  });
  rr(cx - 100, cy - 34, 200, 68, 34); ctx.fillStyle = '#e9cf9b'; ctx.fill(); ctx.lineWidth = 4; ctx.strokeStyle = '#c4a46a'; ctx.stroke();
  ['#e8731a', '#e8731a', '#7a4a22', '#d6a72c'].forEach((c, i) => { ctx.fillStyle = c; ctx.fillRect(cx - 60 + i * 30 + (i === 3 ? 20 : 0), cy - 34, 16, 68); });
}
function cutters(x, y, open) {
  ctx.save(); ctx.translate(x, y);
  [-1, 1].forEach(s => {
    ctx.save(); ctx.rotate(s * open * .25);
    ctx.fillStyle = '#4d5a57'; ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(60, s * 10); ctx.lineTo(70, 0); ctx.closePath(); ctx.fill();
    rr(-180, s * 14 - 11, 170, 22, 11); ctx.fillStyle = '#e04f3c'; ctx.fill();
    ctx.restore();
  });
  ctx.restore();
}
// side cross-section of a breadboard hole with its spring clip, and a leg pushed in to depth k
function crossSection(cx, cy, k, w = 300) {
  rr(cx - w / 2, cy, w, 170, 12); ctx.fillStyle = C.board; ctx.fill(); ctx.lineWidth = 3; ctx.strokeStyle = C.boardEdge; ctx.stroke();
  ctx.fillStyle = '#d9d3c0'; ctx.fillRect(cx - 18, cy, 36, 140);
  const grip = k > .8;
  [-1, 1].forEach(s => wire([[cx + s * 30, cy + 30], [cx + s * 8, cy + 85], [cx + s * 30, cy + 135]], grip ? C.good : '#b08b2a', 8));
  const tip = cy - 70 + k * 190;
  wire([[cx, cy - 170], [cx, tip]], C.lead, 9);
  if (grip) withAlpha(1, () => ring(cx, cy + 85, 34, C.good, 5));
}
function drawPanel(t) {
  // recall
  panel(panelOn(t, 'recall', 'bend1'), () => {
    stageTitle('Breadboard reminder', 1, C.accent, PY + 50, PCX);
    rowsList(t, PX + 80, PY + 180, 170, [[Q.joined, '5', 'A row of 5 holes', 'all joined inside', C.accent], [Q.rails, '↔', 'Rails: + and −', 'run along the edge', C.red]], 40);
  });
  // bend + trim
  const bA = panelOn(t, 'bend1', 'push1');
  panel(bA, () => {
    const step = t < T('trim') - .1 ? 'Bend the legs' : 'Trim long legs';
    stepBadge(1, step, PX + 30, PY + 50, 1);
    const bend = easeInOut(prog(t, Q.fold - .2, 1.2)), trimK = easeInOut(prog(t, Q.cut + .3, .4)), cx = PCX, cy = PY + 330;
    resistorSide(cx, cy, bend, trimK, t);
    handAt(cx - 30, cy - 20, 30 * RAD, 'pinch', win(t, T('bend1'), E('trim') + .3), .85);
    // the four-rows-apart guide
    withAlpha(win(t, Q.four - .3, T('trim') + .2), () => {
      for (let i = -2; i <= 2; i++) { ctx.fillStyle = (i === -2 || i === 2) ? C.good : '#3b4744'; ctx.fillRect(cx + i * 60 - 9, cy + 250, 18, 18); }
      text('row 3', cx - 120, cy + 300, 28, C.good, 900); text('row 7', cx + 120, cy + 300, 28, C.good, 900);
      pill('4 rows apart', cx, cy + 360, 32, C.soft, C.good, 22, 58);
    });
    withAlpha(win(t, T('trim') - .1, E('trim') + .3), () => {
      const open = 1 - prog(t, Q.cut + .1, .25) + prog(t, Q.cut + .4, .3);
      cutters(cx + 120 + 90, cy + 140, clamp(open));
      badge('hold the end so it doesn\'t fly', cx, PY + PH - 60, 30, C.bad, C.badSoft, win(t, Q.hold - .3, E('trim') + .3));
    });
  });
  // push in: the cross-section close-up
  panel(panelOn(t, 'push1', 'led1'), () => {
    stepBadge(2, 'Push in firmly', PX + 30, PY + 50, 1);
    if (t < T('push2') - .1) {
      crossSection(PCX, PY + 340, easeInOut(prog(t, Q.push - .2, .9)));
      text('inside the hole: a metal spring clip', PCX, PY + 590, 30, C.muted, 800);
    } else {
      crossSection(PCX - 170, PY + 340, .25, 260); crossSection(PCX + 170, PY + 340, 1, 260);
      withAlpha(prog(t, Q.half - .3, .4), () => { cross(PCX - 170, PY + 580, 1.2); text('half in', PCX - 170, PY + 640, 32, C.bad, 900); });
      check(PCX + 170, PY + 580, 1.2); text('all the way', PCX + 170, PY + 640, 32, C.good, 900);
    }
  });
  // LED close-up
  panel(panelOn(t, 'led1', 'jump1'), () => {
    stepBadge(3, 'The LED', PX + 30, PY + 50, 1);
    if (t < T('led2') - .1) {
      ledSide(PCX, PY + 280, 1.3, '#e8413a', 0, { labels: prog(t, Q.long - .2, .3) > .5, longLen: 170, shortLen: 120 });
      handAt(PCX - 26, PY + 280 + 1.3 * 70, 0, 'point', win(t, Q.long - .3, E('led1') + .3), .8);
      badge('long leg = plus (+)', PCX, PY + PH - 60, 34, C.red, C.badSoft, prog(t, Q.plus - .2, .3));
    } else {
      text('long leg → row 7', PCX, PY + 250, 44, C.good, 900);
      text('(same row as the resistor)', PCX, PY + 310, 30, C.muted, 800);
      withAlpha(prog(t, Q.short - .3, .3), () => text('short leg → row 8', PCX, PY + 430, 44, C.amp, 900));
    }
  });
  // jumper colors
  panel(panelOn(t, 'jump1', 'check1'), () => {
    stepBadge(4, 'Jumper wires', PX + 30, PY + 50, 1);
    at(PCX, PY + 250, pop(t, Q.red - .3), () => { jumper(-180, 40, 180, 40, C.red, 70); text('red = plus (+)', 0, 110, 40, C.red, 900); });
    at(PCX, PY + 470, pop(t, Q.black - .3), () => { jumper(-180, 40, 180, 40, '#1c1f1e', 70); text('black = minus (−)', 0, 110, 40, C.ink, 900); });
  });
  // check list
  panel(panelOn(t, 'check1', 'power1'), () => {
    stepBadge(5, 'Trace the loop', PX + 30, PY + 50, 1);
    if (t < T('check3') - .1) {
      ['+ rail', 'red wire', 'resistor', 'LED', 'black wire', '− rail'].forEach((s, i) => {
        const k = pop(t, Q.ck[i] - .2), y = PY + 140 + i * 72;
        at(PX + 90, y, k, () => check(0, 0, .9));
        withAlpha(clamp(k * 1.4), () => text(s, PX + 140, y, 38, C.ink, 900, 'left'));
      });
      badge('each part shares a row with the next', PCX, PY + PH - 50, 28, C.good, C.soft, prog(t, Q.shares - .3, .3));
    } else {
      // both legs in one row: shorted
      const cx = PCX, y0 = PY + 230;
      for (let r = 0; r < 5; r++) for (let c = -2; c <= 2; c++) { ctx.fillStyle = c === 0 ? 'rgba(179,64,46,.25)' : '#d3dcd9'; if (c === 0) { ctx.fillRect(cx - 22, y0 + r * 50 - 22, 44, 44); } ctx.fillStyle = '#3b4744'; ctx.fillRect(cx + c * 50 - 7, y0 + r * 50 - 7, 14, 14); }
      resistor(cx, y0, cx, y0 + 150, { dx: 70 });
      withAlpha(prog(t, Q.both - .3, .3), () => { cross(cx + 190, y0 + 80, 1.3); text('both legs in one row', cx, y0 + 330, 36, C.bad, 900); text('= shorted, does nothing', cx, y0 + 380, 30, C.muted, 800); });
    }
  });
  // power
  panel(panelOn(t, 'power1', 'try'), () => {
    stepBadge(6, 'Battery last', PX + 30, PY + 50, 1);
    rowsList(t, PX + 80, PY + 190, 150, [[Q.snapR, '+', 'red snap → + rail', '', C.red], [Q.snapB, '−', 'black snap → − rail', '', C.black], [Q.lights, '✓', 'LED lights!', '', C.good]], 40);
  });
  // your turn
  panel(panelOn(t, 'try', 'mistakes'), () => {
    stageTitle(t < T('ans1') - .1 ? 'Your turn: will it light?' : t < T('ans2') - .1 ? 'No: rows 8 and 9 aren\'t joined' : 'Fix: jumper into row 8', 1, t < T('ans1') ? C.accent : C.good, PY + 50, PCX);
    text('LED short leg: row 8', PCX, PY + 220, 40, C.amp, 900);
    text('black jumper: row ' + (blackCol(t) > 8.5 ? '9' : '8'), PCX, PY + 300, 40, blackCol(t) > 8.5 ? C.bad : C.good, 900);
    withAlpha(win(t, T('ans1') - .1, Q.move), () => { cross(PCX, PY + 440, 1.6); });
    withAlpha(prog(t, Q.lit2 - .5, .3), () => { check(PCX, PY + 440, 1.6); text('the loop is complete', PCX, PY + 540, 34, C.good, 900); });
  });
}

/* ---------- full-stage scenes ---------- */
function sceneHook(t) {
  const a = sceneA(t, 'hook', 'kit'); if (a <= 0) return;
  withAlpha(a, () => {
    at(W / 2, 430, pop(t, T('hook') - .1, .7), () => { text('Breadboard Hands-On', 0, -60, 96, C.ink, 900); text('your first build, step by step', 0, 40, 48, C.accent, 900); });
    at(W / 2, 690, pop(t, wt('hook', /hands/i, 0, .6) - .2), () => { ledSide(-120, 40, .7, '#e8413a', .8); resistor(-20, 20, 220, 20, { seat: false }); });
  });
}
function sceneKit(t) {
  const a = sceneA(t, 'kit', 'rule'); if (a <= 0) return;
  withAlpha(a, () => {
    stageTitle('Our kit', 1);
    const xs = [330, 650, 960, 1260, 1580], names = ['breadboard', '9 V battery + snap', 'resistor (330 Ω)', 'red LED', 'jumper wires'];
    xs.forEach((x, i) => at(x, 540, pop(t, Q.kit[i] - .25), () => {
      if (i === 0) { const mb = makeBoard(-120, -190, 8, 24, false); mb.draw(); }
      if (i === 1) { battery9(0, 40, .75); snapLeads(0, 40, .75, null, null); }
      if (i === 2) resistor(-120, 0, 120, 0, { seat: false, s: 1.3 });
      if (i === 3) ledSide(0, -10, 1);
      if (i === 4) { jumper(-110, -10, 110, -10, C.red, 60); jumper(-110, 80, 110, 80, '#1c1f1e', 60); }
      text(names[i], 0, 250, 32, C.ink, 900);
    }));
  });
}
function sceneRule(t) {
  const a = sceneA(t, 'rule', 'recall'); if (a <= 0) return;
  withAlpha(a, () => {
    stageTitle('Safety habit', 1, C.bad);
    at(560, 580, pop(t, T('rule')), () => { battery9(0, 0, 1.2); });
    at(560, 320, pop(t, Q.last - .2), () => pill('LAST!', 0, 0, 52, C.bad, C.white, 34, 96));
    rowsList(t, 960, 470, 190, [[Q.last, '1', 'The battery goes in last', 'after every part is placed', C.bad], [Q.off, '2', 'Build with the power OFF', 'no battery while wiring', C.accent]], 44);
  });
}

/* ---------- frame ---------- */
const PARTS = [['hook', 'Getting ready'], ['recall', 'Reminder'], ['bend1', 'Step 1 · Bend'], ['push1', 'Step 2 · Push in'], ['led1', 'Step 3 · LED'],
  ['jump1', 'Step 4 · Jumpers'], ['check1', 'Step 5 · Check'], ['power1', 'Step 6 · Power'], ['try', 'Your turn'], ['mistakes', 'Common mistakes'], ['recap', 'Recap']];
setSFX([
  [T('hook'), 'whoosh'], ...Q.kit.map(x => [x, 'pop']), [Q.last, 'ding'], [Q.joined, 'pop'], [Q.rails, 'pop'],
  [Q.fold + .6, 'click'], [Q.four, 'ding'], [Q.cut + .35, 'click'], [Q.push + .7, 'click'], [Q.half, 'buzz'],
  [Q.long, 'pop'], [Q.ledIn + .8, 'click'], [Q.same, 'ding'], [Q.red, 'pop'], [Q.black, 'pop'], [Q.rj + 1.4, 'click'], [Q.bj + 1.4, 'click'],
  ...Q.ck.map(x => [x, 'tick']), [Q.both, 'buzz'], [Q.snapR + .8, 'click'], [Q.snapB + .8, 'click'], [Q.lights, 'sparkle'],
  [T('try'), 'boing'], ...countdownSFX(), [T('ans1'), 'chime'], [Q.gap, 'buzz'], [Q.move + 1, 'click'], [Q.lit2, 'sparkle'],
  [T('mistakes'), 'whoosh'], [Q.m1w, 'buzz'], [Q.m1r, 'ding'], [Q.m2w, 'buzz'], [Q.m2r, 'ding'], [T('recap'), 'whoosh'], [T('cta') + .1, 'chime']]);
boot(t => {
  background(t); header(t, 'CIRCUIT LAB  ·  HANDS-ON 2', 'Breadboard Hands-On', PARTS);
  stage(win(t, T('hook') - .2, T('mistakes') - .2, .4, .5));
  sceneHook(t); sceneKit(t); sceneRule(t);
  drawBoardScene(t); drawPanel(t);
  mistakesCard(t, [[T('m1'), Q.m1w, Q.m1r, 'A leg only half pushed in', 'looks placed, not connected', 'push until it sits close'],
                   [T('m2'), Q.m2w, Q.m2r, 'A wire in the wrong rail', 'plus and minus mixed up', 'red to +, black to −']]);
  recapCard(t, 'Recap: build like a pro', [[Q.rc1, 'Power off while building', 'the battery goes in last', C.bad], [Q.rc2, 'Push parts in firmly', 'all the way down', C.accent],
    [Q.rc3, 'Red for +, black for −', 'a habit that prevents mix-ups', C.red], [T('recap2'), 'Trace the loop row by row', 'before you connect the battery', C.good]]);
  ctaCard(t, 'Circuit Lab · Hands-On Lab 2');
  captions(t);
}, T('led2') + 2);
