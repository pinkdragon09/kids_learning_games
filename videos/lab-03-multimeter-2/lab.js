/* Multimeter Part 2 (Circuit Lab Hands-On Lab 3): continuity beep, diode test, the fuse. Drawn with tools/hands-kit.js.
   Layout as in lab-multimeter: the meter on the left (its own coordinates), a bench card on the right where the hands
   hold the probes. The display is computed from the dial, the red lead's jack and what the two probe tips touch. */
const Q = {
  icons: [/continuity/i, /diode/i, /fuse/i].map((re, i) => wt('plan', re, 0, .2 + .3 * i)),
  c1dial: wt('c1', /dial/i, 0, .3), c1stay: wt('c1', /stays/i, 0, .75),
  c2off: wt('c2', /off/i, 0, .3), c2unplug: wt('c2', /unplug/i, 0, .6),
  c3touch: wt('c3', /touch/i, 0, .1), c3beep: wt('c3', /beep/i, 0, .4), c3good: wt('c3', /good/i, 0, .85),
  c4: wt('c4', /touch/i, 0, .5), c5: T('c5'), c6next: wt('c6', /next/i, 0, .1), c6ol: wt('c6', /shows/i, 0, .5), c6broken: wt('c6', /broken/i, 0, .7),
  c7same: wt('c7', /same/i, 0, .5), c7diff: wt('c7', /different/i, 0, .8),
  d1dial: wt('d1', /dial/i, 0, .3), d1tri: wt('d1', /triangle/i, 0, .7),
  d2one: wt('d2', /one/i, 0, .7),
  d3red: wt('d3', /red/i, 0, .2), d3black: wt('d3', /black/i, 0, .6),
  d4glow: wt('d4', /glows/i, 0, .2), d4read: wt('d4', /reads/i, 0, .5),
  d5other: wt('d5', /colors/i, 0, .1), d5blue: wt('d5', /blue/i, 0, .35), d5normal: wt('d5', /normal/i, 0, .8),
  d6swap: wt('d6', /swap/i, 0, .1), d6ol: wt('d6', /shows/i, 0, .4), d7glow: wt('d7', /glows/i, 0, .6),
  f1mA: wt('f1', /milliamps/i, 0, .55), f1series: wt('f1', /series/i, 0, .9),
  f2fuse: wt('f2', /fuse/i, 0, .2), f2melt: wt('f2', /melts/i, 0, .65), f2open: wt('f2', /opens/i, 0, .95),
  f3touch: wt('f3', /touching/i, 0, .4), f4pop: wt('f4', /pop/i, 0, .7),
  f5zero: wt('f5', /zero/i, 0, .9), f6move: wt('f6', /move/i, 0, .45), f6every: wt('f6', /every/i, 0, .95),
  tryA: wt('try_2', /^A$/, 0, .2), tryB: wt('try_2', /^B$/, 0, .7), tryQ: wt('try_3', /which/i, 0, .1),
  m1w: wt('m1', /connected/i, 0, .45), m1r: wt('m1', /unplug/i, 0, .85), m2w: wt('m2', /milliamps/i, 0, .45), m2r: wt('m2', /fuses/i, 0, .9),
  rc1: wt('recap', /beep/i, 0, .2), rc2: wt('recap', /O/, 1, .7)
};
const MOVE = .75;
const POS = [['OFF', '', ''], ['V', '20', 'dc'], ['Ω', '2k', ''], ['', '', 'diode'], ['', '', 'beep'], ['mA', '200', 'dc']];
const DIAL_EV = [[0, 0], [Q.c1dial - .1, 4], [Q.d1dial - .1, 3], [T('f1') - .1, 5], [Q.f6move + 1.2, 3]];
const RED_EV = [[0, 'VΩ'], [Q.f1mA - .3, 'mA'], [Q.f6move, 'VΩ']];
function redPlug(t) {
  let i = 0; RED_EV.forEach((e, k) => { if (t >= e[0]) i = k; });
  const x1 = MM.JACK[RED_EV[i][1]]; if (i === 0) return { x: x1, y: 872 };
  const k = easeInOut(prog(t, RED_EV[i][0], 1));
  return { x: lerp(MM.JACK[RED_EV[i - 1][1]], x1, k), y: 872 + 120 * Math.sin(Math.PI * k) };
}
/* ---------- probe places [x, y, angle] and tracks ---------- */
const BB = makeBoard(1082, 392, 11, 32, false);
const bbP = (c, r) => BB.hole(c, r);
const LED = { x: 1290, y: 430, s: 1.3 }, legL = [LED.x - 14 * LED.s, LED.y + 150 * LED.s], legS = [LED.x + 14 * LED.s, LED.y + 110 * LED.s];
const legA = [LED.x - 14 * LED.s, LED.y + 130 * LED.s], legB = [LED.x + 14 * LED.s, LED.y + 130 * LED.s];
const P = {
  R: [1610, 888, 180], B: [1610, 846, 180],
  TOG_R: [1282, 560, 30], TOG_B: [1300, 560, 150],
  W1L: [1000, 480, 40], W1R: [1580, 480, 140], W2L: [1000, 700, 40], W2R: [1580, 700, 140],
  BBS_R: [...bbP(5, 'a'), 60], BBS_B: [...bbP(5, 'e'), 120], BBD_R: [...bbP(4, 'b'), 60], BBD_B: [...bbP(8, 'b'), 120],
  LONG_R: [...legL, 30], SHORT_B: [...legS, 150], SHORT_R: [...legS, 150], LONG_B: [...legL, 30],
  BAT_P: [1262, 523, 30], BAT_N: [1318, 523, 150], G1: [1520, 780, 150], G2: [1420, 780, 30],
  A_R: [...legA, 30], B_B: [...legB, 150], B_R: [...legB, 150], A_B: [...legA, 30]
};
const RED = [[0, 'R', 0], [Q.c3touch - .4, 'TOG_R', 1], [Q.c4 - .5, 'W1L', 1], [Q.c6next - .3, 'W2L', 1], [Q.c7same - .6, 'BBS_R', 1], [Q.c7diff - .5, 'BBD_R', 1],
  [E('c7') + .3, 'R', 0], [Q.d3red - .4, 'LONG_R', 1], [Q.d6swap - .1, 'SHORT_R', 1], [T('d7') - .1, 'LONG_R', 1], [E('d7') + .3, 'R', 0],
  [Q.f3touch - .5, 'BAT_P', 1], [Q.f4pop + .8, 'R', 0], [T('f5') + .1, 'G1', 1], [E('f5') + .3, 'R', 0],
  [Q.tryA - .5, 'A_R', 1], [Q.tryB - .5, 'B_R', 1], [E('ans2') + .3, 'R', 0]];
const BLACK = [[0, 'B', 0], [Q.c3touch - .3, 'TOG_B', 1], [Q.c4 - .3, 'W1R', 1], [Q.c6next - .2, 'W2R', 1], [Q.c7same - .4, 'BBS_B', 1], [Q.c7diff - .3, 'BBD_B', 1],
  [E('c7') + .3, 'B', 0], [Q.d3black - .4, 'SHORT_B', 1], [Q.d6swap - .1, 'LONG_B', 1], [T('d7'), 'SHORT_B', 1], [E('d7') + .3, 'B', 0],
  [Q.f3touch - .4, 'BAT_N', 1], [Q.f4pop + .8, 'B', 0], [T('f5') + .2, 'G2', 1], [E('f5') + .3, 'B', 0],
  [Q.tryA - .4, 'B_B', 1], [Q.tryB - .4, 'A_B', 1], [E('ans2') + .3, 'B', 0]];
const pair = t => { const r = track(RED, P, t, MOVE), b = track(BLACK, P, t, MOVE); return r.arrived && b.arrived && r.held > .9 ? r.name + '|' + b.name : ''; };
const blown = t => t >= Q.f4pop && t < Q.f6move + 1;
function readout(t) {
  const d = dialFrom(DIAL_EV, t), i = Math.round(d), p = pair(t);
  if (Math.abs(d - i) > .02 || i === 0) return { digits: '' };
  if (i === 4) { const on = ['TOG_R|TOG_B', 'W1L|W1R', 'BBS_R|BBS_B'].includes(p); return { digits: on ? '0.0' : 'OL', mode: 'CONT', unit: 'Ω', beep: on }; }
  if (i === 3) { const on = ['LONG_R|SHORT_B', 'A_R|B_B'].includes(p); return { digits: on ? '1.80' : 'OL', mode: 'DIODE', unit: on ? 'V' : '' }; }
  if (i === 5) return { digits: p === 'BAT_P|BAT_N' && t < Q.f4pop ? '999' : '0.0', mode: 'DC mA', unit: 'mA' };
  return { digits: '0.00', mode: 'DC V', unit: 'V' };
}
const ledGlow = t => ['LONG_R|SHORT_B', 'A_R|B_B'].includes(pair(t)) ? .4 : 0;

/* ---------- meter, leads, hands ---------- */
const BX0 = 720, BX1 = 1860, BCX = (BX0 + BX1) / 2;
const onA = t => win(t, T('hook') - .2, T('mistakes') - .2, .5, .5);
function meterAll(t) {
  const a = onA(t); if (a <= 0) return;
  withAlpha(a, () => at(MM.MX, 560, pop(t, T('hook') - .2, .7), () => {
    ctx.translate(-MM.MX, -560);
    const d = dialFrom(DIAL_EV, t), rp = redPlug(t);
    const hl = win(t, Q.c1stay - .2, E('c1') + .3) ? 'VΩ' : win(t, Q.f1mA - .3, E('f1') + .3) || win(t, Q.m2w - .2, 0) ? 'mA' : win(t, Q.f6move + .9, E('f6') + .4) ? 'VΩ' : null;
    drawMeter(POS, d, readout(t), { hlJack: hl, hlColor: hl === 'mA' ? C.amp : C.good });
    // fuse badge on the meter while blown
    withAlpha(win(t, Q.f4pop, Q.f6move + 1), () => pill('fuse blown', MM.MX, 160, 26, C.bad, C.white, 18, 48));
  }));
}
function leads(t) {
  const a = onA(t); if (a <= 0) return;
  withAlpha(a, () => {
    const rp = track(RED, P, t, MOVE), bp = track(BLACK, P, t, MOVE), rd = redPlug(t);
    cable(MM.JACK.COM, 872, bp, '#1c1f1e'); cable(rd.x, rd.y, rp, C.red);
    plug(MM.JACK.COM, 872, C.black); plug(rd.x, rd.y, C.red);
    probe(bp, C.black); probe(rp, C.red); probeHand(bp); probeHand(rp);
    RED_EV.slice(1).forEach(e => handAt(rd.x, rd.y + 6, -Math.PI / 2, 'grip', win(t, e[0] - .2, e[0] + 1.6, .3, .3), .8));
    dialHand(POS, dialFrom(DIAL_EV, t), dialTurning(DIAL_EV, t));
  });
}

/* ---------- bench scenes ---------- */
function bench(t) { const a = onA(t); if (a > 0) withAlpha(a, () => card(BX0, 190, BX1 - BX0, 740, 34)); }
const benchTitle = (s, a, color = C.accent) => withAlpha(a, () => text(s, BCX, 240, 38, color, 900));
const sc = (t, a, b) => win(t, T(a) - .1, T(b) - .1, .3, .4);
function sceneIntro(t) {
  withAlpha(sc(t, 'hook', 'plan'), () => {
    at(BCX, 440, pop(t, T('hook')), () => { text('Multimeter Part 2', 0, -50, 84, C.ink, 900); text('three more tools on the dial', 0, 40, 44, C.accent, 900); });
  });
  withAlpha(sc(t, 'plan', 'c1'), () => {
    benchTitle('Today', 1);
    rowsList(t, BX0 + 160, 400, 170, [[Q.icons[0], '🔊', 'Continuity beep', 'is it connected?', C.good], [Q.icons[1], '▶', 'Diode test', 'check an LED, find its legs', C.volt], [Q.icons[2], '!', 'The fuse', 'how not to blow it', C.bad]], 46);
  });
}
function sceneCont(t) {
  const a = sc(t, 'c1', 'd1'); if (a <= 0) return;
  withAlpha(a, () => {
    benchTitle('CONTINUITY · the beep test', 1, C.good);
    badge('red lead stays in VΩ', BCX, 880, 32, C.good, C.soft, win(t, Q.c1stay - .3, T('c2')));
    // power off: the snap comes off the battery
    withAlpha(win(t, T('c2') - .1, T('c3') - .1), () => {
      const k = easeInOut(prog(t, Q.c2unplug, .8));
      battery9(1290, 680, .9); at(1290, 680 - 110 * k, 1, () => { rr(-63, -138 * .9 - 14, 126, 30, 9); ctx.fillStyle = '#1b1d1c'; ctx.fill(); wire([[-30, -150], [-60, -260]], C.red, 9); wire([[30, -150], [60, -260]], '#1c1f1e', 9); });
      handTrack(t, [[Q.c2unplug - .2, Q.c2unplug + .8, 1290, 530, 1290, 420, 180, 'grip']], .8);
      badge('power OFF first', BCX, 880, 34, C.bad, C.badSoft, prog(t, Q.c2off - .2, .3));
    });
    // two wires, the second broken inside
    withAlpha(win(t, T('c4') - .3, T('c7') - .1), () => {
      ctx.strokeStyle = '#2e9d5b'; ctx.lineWidth = 12; ctx.lineCap = 'round';
      ctx.beginPath(); ctx.moveTo(1000, 480); ctx.bezierCurveTo(1150, 390, 1420, 570, 1580, 480); ctx.stroke();
      withAlpha(prog(t, Q.c6next - .4, .3), () => {
        ctx.strokeStyle = '#e0a21a'; ctx.beginPath(); ctx.moveTo(1000, 700); ctx.bezierCurveTo(1150, 610, 1420, 790, 1580, 700); ctx.stroke();
        withAlpha(prog(t, Q.c6broken - .2, .3), () => { cross(1290, 700, 1.1); pill('broken inside', 1290, 620, 28, C.badSoft, C.bad, 18, 50); });
      });
      withAlpha(win(t, Q.c5 - .1, Q.c6next), () => { check(1290, 400, 1.2); });
    });
    // breadboard rows
    withAlpha(win(t, T('c7') - .2, T('d1') - .1), () => {
      BB.draw({ strips: [[5, 'top', 'rgba(26,127,75,.25)', win(t, Q.c7same - .3, Q.c7diff - .4)], [4, 'top', 'rgba(179,64,46,.2)', prog(t, Q.c7diff - .4, .3)], [8, 'top', 'rgba(179,64,46,.2)', prog(t, Q.c7diff - .4, .3)]] });
      badge('same row: beep', BCX, 880, 32, C.good, C.soft, win(t, Q.c7same, Q.c7diff - .2));
      badge('different rows: no beep', BCX, 880, 32, C.bad, C.badSoft, prog(t, Q.c7diff + .3, .3));
    });
    // BEEP pill
    const p = pair(t), on = ['TOG_R|TOG_B', 'W1L|W1R', 'BBS_R|BBS_B'].includes(p) && Math.round(dialFrom(DIAL_EV, t)) === 4;
    withAlpha(on ? 1 : 0, () => pill('BEEP!  connected', BCX, 300, 40, C.soft, C.good, 28, 78));
    withAlpha(['W2L|W2R', 'BBD_R|BBD_B'].includes(p) ? 1 : 0, () => pill('no beep · OL', BCX, 300, 40, C.badSoft, C.bad, 28, 78));
  });
}
function bigDiode(x, y, s, color) {
  at(x, y, s, () => {
    wire([[-160, 0], [-40, 0]], color, 10); wire([[40, 0], [160, 0]], color, 10);
    ctx.fillStyle = color; ctx.beginPath(); ctx.moveTo(-40, -50); ctx.lineTo(36, 0); ctx.lineTo(-40, 50); ctx.closePath(); ctx.fill();
    ctx.fillRect(36, -50, 12, 100);
  });
}
function sceneDiode(t) {
  const a = sc(t, 'd1', 'f1'); if (a <= 0) return;
  withAlpha(a, () => {
    benchTitle('DIODE TEST · check an LED', 1, C.volt);
    withAlpha(win(t, T('d1') - .1, T('d3') - .1), () => {
      bigDiode(BCX, 470, 1.3, C.ink);
      withAlpha(prog(t, Q.d1tri - .3, .3), () => text('a triangle pointing at a bar', BCX, 620, 36, C.muted, 800));
      withAlpha(prog(t, T('d2') - .1, .3), () => {
        flow([[BCX - 210, 400], [BCX + 210, 400]], t, 90, 8, 50);
        arrowLine(BCX - 120, 360, BCX + 120, 360, C.good); check(BCX + 170, 360, .8);
        withAlpha(prog(t, Q.d2one - .2, .3), () => pill('current flows ONE way only', BCX, 740, 34, C.voltSoft, C.volt, 24, 64));
      });
    });
    withAlpha(win(t, T('d3') - .2, T('f1') - .1), () => {
      ledSide(LED.x, LED.y, LED.s, '#e8413a', ledGlow(t));
      text('long leg', legL[0] - 20, legL[1] + 60, 28, C.red, 900, 'right'); text('short leg', legS[0] + 30, legS[1] + 30, 28, C.ink, 900, 'left');
      sparkles(LED.x, LED.y - 100, 90, t, Q.d4glow);
      badge('glows a tiny bit · about 1.8 V for a red LED', BCX, 880, 30, C.good, C.soft, win(t, Q.d4read - .2, T('d5') - .1));
      withAlpha(win(t, T('d5') - .1, T('d6') - .1), () => {
        [['red', '#e8413a', '≈ 1.8 V'], ['blue', '#3a7bd5', '≈ 3 V'], ['white', '#e9eef0', '≈ 3 V']].forEach(([n, col, v], i) => {
          const k = pop(t, (i ? Q.d5blue + (i - 1) * .4 : Q.d5other) - .2), x = BX0 + 120 + i * 0, y = 330 + i * 120;
          at(1000 + i * 290, 780, k, () => { ctx.beginPath(); ctx.arc(-90, 0, 32, 0, 7); ctx.fillStyle = col; ctx.fill(); ctx.lineWidth = 3; ctx.strokeStyle = C.line; ctx.stroke(); text(v, -40, 2, 34, C.ink, 900, 'left'); });
        });
        badge('different colors, different readings: normal!', BCX, 880, 30, C.good, C.soft, prog(t, Q.d5normal - .3, .3));
      });
      badge('swapped: OL · no current backward', BCX, 880, 30, C.bad, C.badSoft, win(t, Q.d6ol - .2, T('d7') - .1));
      badge('it glows → the red probe is on the + leg', BCX, 880, 30, C.volt, C.voltSoft, prog(t, Q.d7glow - .4, .3));
    });
  });
}
function fuseBig(x, y, s, melt, t) {
  at(x, y, s, () => {
    rr(-200, -50, 400, 100, 50); ctx.fillStyle = 'rgba(210,230,240,.6)'; ctx.fill(); ctx.lineWidth = 4; ctx.strokeStyle = '#9fb6c2'; ctx.stroke();
    [-1, 1].forEach(sg => { rr(sg > 0 ? 160 : -230, -56, 70, 112, 14); ctx.fillStyle = C.metal; ctx.fill(); });
    if (melt < 1) wire([[-160, 0], [160, 0]], '#7d8a87', 5);
    else { wire([[-160, 0], [-30, 8]], '#7d8a87', 5); wire([[30, -6], [160, 0]], '#7d8a87', 5); ctx.beginPath(); ctx.arc(-28, 10, 8, 0, 7); ctx.arc(28, -6, 8, 0, 7); ctx.fillStyle = '#7d8a87'; ctx.fill(); }
    if (melt > 0 && melt < 1) glow(0, 0, 120, '255,120,40', melt);
  });
}
function sceneFuse(t) {
  const a = sc(t, 'f1', 'try'); if (a <= 0) return;
  withAlpha(a, () => {
    benchTitle('THE FUSE · protects the meter', 1, C.bad);
    // f1: the meter goes in series
    withAlpha(win(t, T('f1') - .1, T('f2') - .1), () => {
      badge('red lead → mA jack', BCX, 400, 36, C.red, C.badSoft, prog(t, Q.f1mA - .3, .3));
      badge('meter in SERIES', BCX, 520, 36, C.amp, C.ampSoft, prog(t, Q.f1series - .3, .3));
    });
    // f2: inside the fuse
    withAlpha(win(t, T('f2') - .1, T('f3') - .1), () => {
      const m = prog(t, Q.f2melt - .3, .8) >= 1 ? 1 : prog(t, Q.f2melt - .3, .8);
      fuseBig(BCX, 500, 1.4, m, t);
      if (m < 1) flow([[BCX - 330, 500], [BCX + 330, 500]], t, 120 + 300 * m, 9, 46);
      text('a thin wire inside', BCX, 660, 34, C.muted, 800);
      badge('too much current → it melts → the circuit opens', BCX, 880, 30, C.bad, C.badSoft, prog(t, Q.f2melt - .2, .3));
    });
    // f3, f4: across a battery from the mA jack
    withAlpha(win(t, T('f3') - .1, T('f5') - .1), () => {
      battery9(1290, 690, .8);
      badge('red lead in mA + probes across a battery', BCX, 880, 30, C.bad, C.badSoft, win(t, Q.f3touch - .3, T('f4')));
      const pk = prog(t, Q.f4pop - .1, .6);
      if (pk > 0 && pk < 1) withAlpha(1 - pk, () => at(1290, 480, .6 + pk, () => { star(120, C.gold); text('POP!', 0, 4, 54, C.bad, 900); }));
      withAlpha(prog(t, Q.f4pop + .3, .3), () => fuseBig(1620, 320, .5, 1, t));
      if (t < Q.f4pop && pair(t) === 'BAT_P|BAT_N') withAlpha(.9, () => flow([[1262, 523], [1262, 300], [1318, 300], [1318, 523]], t, 400, 8, 30, C.bad));
    });
    // f5: blown fuse reads zero
    withAlpha(win(t, T('f5') - .1, T('f6') - .1), () => {
      wire([[904, 545], [904, 420], [1650, 420], [1650, 780], [1520, 780]]); wire([[1420, 780], [1010, 780], [1010, 505], [956, 505], [956, 545]]);
      battery9(930, 660, .75); ctx.fillStyle = C.white; ctx.fillRect(1240, 410, 100, 20); ledTop(1240, 420, 1340, 420, '#e8413a', 0, { dy: -30, seat: false });
      badge('meter still turns on · current always reads 0', BCX, 880, 30, C.bad, C.badSoft, prog(t, Q.f5zero - .4, .3));
    });
    // f6: lead back
    withAlpha(win(t, T('f6') - .1, T('try') - .1), () => {
      at(BCX, 480, pop(t, T('f6')), () => { text('done measuring current?', 0, -60, 46, C.ink, 900); text('red lead → back to VΩ', 0, 20, 56, C.good, 900); });
      badge('every time!', BCX, 700, 40, C.white, C.good, prog(t, Q.f6every - .3, .3));
    });
  });
}
function sceneTry(t) {
  const a = sc(t, 'try', 'mistakes'); if (a <= 0) return;
  withAlpha(a, () => {
    benchTitle(t < T('ans1') - .1 ? 'Your turn: which leg is plus?' : 'Leg A is plus', 1, t < T('ans1') ? C.accent : C.good);
    ledSide(LED.x, LED.y, LED.s, '#e8413a', ledGlow(t), { longLen: 130, shortLen: 130 });
    text('A', legA[0] - 40, legA[1] + 20, 46, C.ink, 900); text('B', legB[0] + 40, legB[1] + 20, 46, C.ink, 900);
    badge('red on A: 1.80 V', 1000, 760, 30, C.good, C.soft, prog(t, Q.tryA + .5, .3));
    badge('red on B: OL', 1580, 760, 30, C.bad, C.badSoft, prog(t, Q.tryB + .5, .3));
    const ans = prog(t, T('ans1'), .4);
    withAlpha(ans, () => { ring(legA[0] - 40, legA[1] + 20, 46, C.good); text('+', legA[0] - 40, legA[1] - 50, 50, C.red, 900); });
    withAlpha(prog(t, T('ans2'), .3), () => badge('mark it with a little bend', BCX, 880, 32, C.good, C.soft));
    sparkles(legA[0] - 40, legA[1] + 20, 90, t, T('ans1'));
  });
}

const PARTS = [['hook', 'Three more tools'], ['c1', 'Part 1 · Continuity'], ['d1', 'Part 2 · Diode test'], ['f1', 'Part 3 · The fuse'], ['try', 'Your turn'], ['mistakes', 'Common mistakes'], ['recap', 'Recap']];
setSFX([
  [T('hook'), 'whoosh'], ...Q.icons.map(x => [x, 'pop']), ...DIAL_EV.slice(1).map(e => [e[0] + .55, 'click']),
  [Q.c2unplug + .4, 'click'], [Q.c3touch - .3 + MOVE, 'beep'], [Q.c4 - .3 + MOVE, 'beep'], [Q.c6next - .2 + MOVE, 'buzz'], [Q.c7same - .4 + MOVE, 'beep'], [Q.c7diff - .3 + MOVE, 'buzz'],
  [Q.d1tri, 'pop'], [Q.d3black - .4 + MOVE, 'tick'], [Q.d4glow, 'sparkle'], [Q.d5blue, 'pop'], [Q.d5normal, 'ding'], [Q.d6swap - .1 + MOVE, 'buzz'],
  [Q.f1mA + .7, 'click'], [Q.f2melt, 'buzz'], [Q.f4pop, 'pop'], [Q.f4pop + .1, 'buzz'], [Q.f5zero, 'buzz'], [Q.f6move + .7, 'click'], [Q.f6every, 'ding'],
  [T('try'), 'boing'], ...countdownSFX(), [T('ans1'), 'chime'],
  [T('mistakes'), 'whoosh'], [Q.m1w, 'buzz'], [Q.m1r, 'ding'], [Q.m2w, 'buzz'], [Q.m2r, 'ding'], [T('recap'), 'whoosh'], [T('cta') + .1, 'chime']]);
boot(t => {
  background(t); header(t, 'CIRCUIT LAB  ·  HANDS-ON 3', 'Multimeter Part 2', PARTS);
  bench(t); sceneIntro(t); sceneCont(t); sceneDiode(t); sceneFuse(t); sceneTry(t);
  meterAll(t); leads(t);
  mistakesCard(t, [[T('m1'), Q.m1w, Q.m1r, 'Continuity test with the power on', 'battery still connected', 'unplug the power first'],
                   [T('m2'), Q.m2w, Q.m2r, 'Red lead left in the mA jack', 'how fuses get blown', 'move it back to VΩ']]);
  recapCard(t, 'Recap: three more tools', [[Q.rc1, 'Beep = connected', 'OL = not connected · power off first', C.good],
    [T('recap2'), 'Diode test finds the + leg', 'it glows: red probe on +', C.volt], [wt('recap2', /measuring/i, 0, .7), 'After current: red lead → VΩ', 'or the fuse blows next time', C.bad]]);
  ctaCard(t, 'Circuit Lab · Hands-On Lab 3');
  captions(t);
}, T('d4') + 1.5);
