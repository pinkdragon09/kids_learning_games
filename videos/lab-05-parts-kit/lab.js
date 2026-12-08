/* Know Your Circuit Parts (Circuit Lab Hands-On Lab 5). Drawn with tools/hands-kit.js.
   Each part gets a spotlight: the part as it looks on the left (with a digital hand using it), its circuit symbol on the
   right, and a tag saying whether it goes in either way or has a + side. */
const Q = {
  box: wt('hook', /box/i, 0, .3), look: wt('hook', /looks/i, 0, .5), sym: wt('hook', /symbol/i, 0, .7), way: wt('hook', /way/i, 0, .9),
  stripes: wt('r1', /stripes/i, 1, .8), zig: wt('r2', /zigzag/i, 0, .3), either1: wt('r2', /either/i, 0, .9),
  long: wt('l2', /long/i, 0, .2), flat: wt('l2', /flat/i, 0, .6), tri: wt('l3', /triangle/i, 0, .25), arrows: wt('l3', /arrows/i, 0, .5), right: wt('l3_2', /right/i, 0, .5),
  snap: wt('b1', /snap/i, 0, .55), aa: wt('b1', /holder/i, 0, .9), red: wt('b2', /red/i, 0, .15), black: wt('b2', /black/i, 0, .45), longLine: wt('b2', /long/i, 0, .85),
  jumpers: wt('w1', /jumper/i, 0, .1), clips: wt('w1', /clips/i, 0, .6),
  press: wt('s1', /press/i, 0, .85), sp: wt('s2', /legs/i, 0, .6), openClosed: wt('s2', /closed/i, 0, .95),
  three: wt('s3', /three/i, 0, .5), middle: wt('s3', /middle/i, 0, .8), other: wt('s3', /other/i, 0, .95),
  outer: wt('p1', /outer/i, 0, .6), wiper: wt('p2', /wiper/i, 0, .3), turn: wt('p2', /turn/i, 0, .85),
  melts: wt('f1', /melts/i, 0, .6), box2: wt('f2', /box/i, 0, .3), either2: wt('f2', /either/i, 0, .9),
  coil: wt('y1', /coil/i, 0, .6), flips: wt('y2', /flips/i, 0, .5), bigger: wt('y2', /bigger/i, 0, .95), coilPins: wt('y3', /coil/i, 0, .4), swPins: wt('y3', /switch/i, 0, .9),
  rc1: wt('recap', /look/i, 0, .2), rc2: wt('recap', /LEDs/i, 0, .55), rc3: wt('recap', /fuses/i, 0, .9)
};
const LX = 600, SX = 1380, CY_ = 540;
const sc = (t, a, b) => win(t, T(a) - .1, T(b) - .1, .3, .4);

/* ---------- symbols, drawn around (0, 0), about 320 wide ---------- */
const SW = 8;
function symLine(pts, color = C.ink) { wire(pts, color, SW); }
function sym(kind, t, st = {}) {
  const ink = C.ink;
  if (kind === 'resistor') { const z = [[-160, 0], [-90, 0]]; for (let i = 0; i < 6; i++) z.push([-75 + i * 30, i % 2 ? 30 : -30]); z.push([90, 0], [160, 0]); symLine(z); }
  if (kind === 'led') {
    symLine([[-160, 0], [-40, 0]]); symLine([[40, 0], [160, 0]]);
    ctx.fillStyle = ink; ctx.beginPath(); ctx.moveTo(-40, -45); ctx.lineTo(36, 0); ctx.lineTo(-40, 45); ctx.closePath(); ctx.fill(); ctx.fillRect(36, -45, 10, 90);
    withAlpha(st.arrows ?? 1, () => { arrowLine(0, -60, 50, -110, C.amp, 6, 18); arrowLine(30, -50, 80, -100, C.amp, 6, 18); });
    withAlpha(st.pm ?? 0, () => { text('+', -130, -40, 46, C.red, 900); text('−', 130, -40, 46, C.ink, 900); });
  }
  if (kind === 'battery') {
    symLine([[-160, 0], [-20, 0]]); symLine([[20, 0], [160, 0]]);
    symLine([[-20, -70], [-20, 70]]); wire([[20, -36], [20, 36]], ink, 14);
    withAlpha(st.pm ?? 0, () => { text('+', -50, -80, 46, C.red, 900); text('−', 52, -80, 46, C.ink, 900); text('long line = +', 0, 120, 30, C.red, 900); });
  }
  if (kind === 'button') {
    const up = st.pressed ? 0 : 1;
    symLine([[-160, 0], [-60, 0]]); symLine([[60, 0], [160, 0]]);
    [-60, 60].forEach(x => { ctx.beginPath(); ctx.arc(x, 0, 10, 0, 7); ctx.fillStyle = ink; ctx.fill(); });
    symLine([[-75, -18 - 28 * up], [75, -18 - 28 * up]]); symLine([[0, -18 - 28 * up], [0, -80 - 28 * up]]); symLine([[-24, -80 - 28 * up], [24, -80 - 28 * up]]);
  }
  if (kind === 'spst') {
    const a = st.closed ? 0 : -.5;
    symLine([[-160, 0], [-60, 0]]); symLine([[60, 0], [160, 0]]);
    [-60, 60].forEach(x => { ctx.beginPath(); ctx.arc(x, 0, 10, 0, 7); ctx.fillStyle = ink; ctx.fill(); });
    symLine([[-60, 0], [-60 + 124 * Math.cos(a), 124 * Math.sin(a)]]);
  }
  if (kind === 'spdt') {
    const k = st.side ?? 0; // 0 up, 1 down
    symLine([[-160, 0], [-60, 0]]); symLine([[60, -60], [160, -60]]); symLine([[60, 60], [160, 60]]);
    [[-60, 0], [60, -60], [60, 60]].forEach(([x, y]) => { ctx.beginPath(); ctx.arc(x, y, 10, 0, 7); ctx.fillStyle = ink; ctx.fill(); });
    const ty = lerp(-56, 56, k); symLine([[-60, 0], [56, ty]], C.accent);
  }
  if (kind === 'pot') {
    sym('resistor', t); const wx = st.wx ?? 0;
    arrowLine(wx, -110, wx, -36, C.accent, 7, 20);
  }
  if (kind === 'fuse') { symLine([[-160, 0], [-80, 0]]); symLine([[80, 0], [160, 0]]); ctx.lineWidth = SW; ctx.strokeStyle = ink; rr(-80, -32, 160, 64, 6); ctx.stroke(); symLine([[-80, 0], [80, 0]]); }
  if (kind === 'relay') {
    ctx.lineWidth = SW; ctx.strokeStyle = ink; rr(-170, -60, 120, 120, 6); ctx.stroke();
    symLine([[-170, -30], [-50, 30]]);
    symLine([[-110, -60], [-110, -110]]); symLine([[-110, 60], [-110, 110]]);
    ctx.setLineDash([14, 12]); wire([[-50, 0], [60, 0]], C.muted, 5); ctx.setLineDash([]);
    [[60, 60], [160, 60]].forEach(([x, y]) => { ctx.beginPath(); ctx.arc(x, y, 10, 0, 7); ctx.fillStyle = ink; ctx.fill(); });
    symLine([[60, 60], [60 + 110 * Math.cos(st.closed ? 0 : -.5), 60 + 110 * Math.sin(st.closed ? 0 : -.5)]]);
    symLine([[60, 60], [60, 120]]); symLine([[160, 60], [160, 120]]);
  }
}
function symPanel(t, kind, st, cue, tag, good, tagCue) {
  at(SX, CY_, pop(t, cue - .25), () => { text('symbol', 0, -200, 30, C.muted, 800); sym(kind, t, st); });
  if (tag) withAlpha(prog(t, tagCue - .25, .3), () => pill(tag, SX, CY_ + 230, 34, good ? C.soft : C.badSoft, good ? C.good : C.bad, 26, 66));
}

/* ---------- the parts as they look ---------- */
function partLabel(s, a = 1) { withAlpha(a, () => text(s, LX, 300, 48, C.ink, 900)); }
function pushButton(x, y, s, pressed) {
  at(x, y, s, () => {
    wire([[-50, 50], [-50, 120]], C.lead, 6); wire([[50, 50], [50, 120]], C.lead, 6);
    rr(-80, -10, 160, 70, 10); ctx.fillStyle = '#2c3331'; ctx.fill();
    ctx.beginPath(); ctx.arc(0, -16 + 14 * pressed, 42, Math.PI, 0); ctx.rect(-42, -16 + 14 * pressed, 84, 20); ctx.fillStyle = '#e04f3c'; ctx.fill();
  });
}
function toggleSwitch(x, y, s, legs, lever) {   // lever -1..1
  at(x, y, s, () => {
    const xs = legs === 2 ? [-40, 40] : [-60, 0, 60];
    xs.forEach(lx => wire([[lx, 50], [lx, 130]], C.lead, 6));
    rr(-110, -20, 220, 70, 10); ctx.fillStyle = '#3d4d4a'; ctx.fill();
    ctx.save(); ctx.translate(0, -20); ctx.rotate(lever * .5); rr(-10, -100, 20, 100, 8); ctx.fillStyle = C.metal; ctx.fill(); ctx.restore();
  });
}
function potPart(x, y, s, knobAng) {
  at(x, y, s, () => {
    [-60, 0, 60].forEach(lx => wire([[lx, 60], [lx, 150]], C.lead, 6));
    rr(-110, -40, 220, 110, 16); ctx.fillStyle = '#2f6fd0'; ctx.fill();
    ctx.beginPath(); ctx.arc(0, -40, 60, 0, 7); ctx.fillStyle = '#e4e8ea'; ctx.fill();
    ctx.save(); ctx.translate(0, -40); ctx.rotate(knobAng); ctx.fillStyle = C.ink; ctx.fillRect(-5, -56, 10, 40); ctx.restore();
  });
}
function fusePart(x, y, s, melt) {
  at(x, y, s, () => {
    rr(-170, -42, 340, 84, 42); ctx.fillStyle = 'rgba(210,230,240,.7)'; ctx.fill(); ctx.lineWidth = 4; ctx.strokeStyle = '#9fb6c2'; ctx.stroke();
    [-1, 1].forEach(sg => { rr(sg > 0 ? 140 : -200, -48, 60, 96, 12); ctx.fillStyle = C.metal; ctx.fill(); });
    if (melt < 1) wire([[-140, 0], [140, 0]], '#7d8a87', 4); else { wire([[-140, 0], [-24, 6]], '#7d8a87', 4); wire([[24, -4], [140, 0]], '#7d8a87', 4); }
    if (melt > 0 && melt < 1) glow(0, 0, 100, '255,120,40', melt);
  });
}
function relayPart(x, y, s, on, cut) {
  at(x, y, s, () => {
    [-90, -30, 30, 90].forEach((lx, i) => { wire([[lx, 90], [lx, 170]], C.lead, 6); });
    rr(-150, -130, 300, 220, 14); ctx.fillStyle = '#25292a'; ctx.fill();
    withAlpha(cut, () => {
      rr(-136, -116, 272, 192, 10); ctx.fillStyle = '#f2f5f4'; ctx.fill();
      // coil on the left
      rr(-120, -80, 60, 140, 8); ctx.fillStyle = on ? '#e69b00' : '#c77d3a'; ctx.fill();
      for (let i = 0; i < 8; i++) wire([[-124, -70 + i * 17], [-56, -64 + i * 17]], '#8a5226', 4);
      if (on) glow(-90, -10, 90, '230,155,0', .7);
      // the switch arm on the right
      ctx.beginPath(); ctx.arc(20, 50, 8, 0, 7); ctx.fillStyle = C.ink; ctx.fill(); ctx.beginPath(); ctx.arc(100, -60, 8, 0, 7); ctx.fill();
      wire([[20, 50], [20 + 120 * Math.cos(on ? -.95 : -.45), 50 + 120 * Math.sin(on ? -.95 : -.45)]], C.ink, 7);
      text('coil', -90, -98, 22, C.ink, 900); text('switch', 85, 60, 22, C.accent, 900);
    });
  });
}

/* ---------- scenes ---------- */
function sceneHook(t) {
  withAlpha(sc(t, 'hook', 'r1'), () => {
    text('Know your parts', W / 2, 290, 80, C.ink, 900);
    at(W / 2, 640, pop(t, Q.box - .3), () => {
      resistor(-220, -40, -40, -100, { seat: false }); ledSide(40, -90, .6); pushButton(200, -60, .6, 0); potPart(-120, -40, .5, 0);
      rr(-340, -40, 680, 200, 20); ctx.fillStyle = '#d9b77c'; ctx.fill(); rr(-340, -40, 680, 40, 12); ctx.fillStyle = '#c8a266'; ctx.fill();
    });
    [['what it looks like', Q.look], ['its symbol', Q.sym], ['which way it goes in', Q.way]].forEach(([s, c], i) =>
      at(W / 2 - 520 + i * 520, 860, pop(t, c - .2), () => pill(s, 0, 0, 34, C.soft, C.accent, 24, 64)));
  });
}
function sceneResistor(t) {
  const a = sc(t, 'r1', 'l1'); if (a <= 0) return;
  withAlpha(a, () => {
    partLabel('Resistor');
    resistor(LX - 250, CY_ + 40, LX + 250, CY_ + 40, { seat: false, s: 2.4 });
    withAlpha(win(t, Q.stripes - .3, T('r2')), () => pill('stripes = resistance', LX, CY_ + 180, 32, C.ampSoft, C.amp, 22, 60));
    symPanel(t, 'resistor', {}, Q.zig, 'either way ✓', true, Q.either1);
  });
}
function sceneLED(t) {
  const a = sc(t, 'l1', 'b1'); if (a <= 0) return;
  withAlpha(a, () => {
    partLabel('LED (light emitting diode)');
    ledSide(LX, CY_ + 10, 1.5, '#e8413a', 0, { labels: prog(t, Q.long - .2, .3) > .5, longLen: 160, shortLen: 115 });
    withAlpha(win(t, Q.flat - .3, T('l3')), () => { arrowLine(LX + 160, CY_ - 90, LX + 68, CY_ - 2, C.bad); text('flat spot = −', LX + 170, CY_ - 120, 32, C.bad, 900, 'left'); });
    if (t > T('l3') - .3) symPanel(t, 'led', { arrows: prog(t, Q.arrows - .2, .3), pm: prog(t, Q.right - .4, .3) }, Q.tri, 'has + and −: goes ONE way', false, Q.right);
  });
}
function sceneBattery(t) {
  const a = sc(t, 'b1', 'w1'); if (a <= 0) return;
  withAlpha(a, () => {
    partLabel('Batteries');
    at(LX - 170, CY_ + 80, pop(t, Q.snap - .3), () => { battery9(0, 0, .9); snapLeads(0, 0, .9, [-90, -260], [90, -260]); });
    at(LX + 200, CY_ + 80, pop(t, Q.aa - .3), () => aaHolder(0, 0, .8, [-120, -200], [120, -200]));
    withAlpha(prog(t, Q.red - .3, .3), () => text('red = +', LX - 170, CY_ + 290, 34, C.red, 900));
    withAlpha(prog(t, Q.black - .3, .3), () => text('black = −', LX + 200, CY_ + 290, 34, C.ink, 900));
    if (t > T('b2') - .3) symPanel(t, 'battery', { pm: prog(t, Q.longLine - .3, .3) }, T('b2'), 'has + and −', false, Q.longLine);
  });
}
function sceneWires(t) {
  const a = sc(t, 'w1', 's1'); if (a <= 0) return;
  withAlpha(a, () => {
    partLabel('Jumper wires and alligator clips');
    at(LX, CY_, pop(t, Q.jumpers - .3), () => { jumper(-220, -40, 220, -40, C.red, 90); jumper(-220, 40, 220, 40, '#1c1f1e', 90); jumper(-220, 120, 220, 120, '#e0a21a', 90); });
    at(SX, CY_, pop(t, Q.clips - .3), () => { wire([[-90, 0], [90, 0]], '#2e9d5b', 12); gator(-90, 0, Math.PI, '#2e9d5b', 2.4); gator(90, 0, 0, '#2e9d5b', 2.4); text('grabs a leg or a terminal', 0, 120, 32, C.muted, 800); });
  });
}
function sceneSwitches(t) {
  // push button
  withAlpha(sc(t, 's1', 's2'), () => {
    partLabel('Push button');
    const pressed = win(t, Q.press - .3, E('s1') + .3, .2, .2);
    pushButton(LX, CY_ + 20, 2, pressed);
    handAt(LX + 30, CY_ - 60 + 30 * pressed, 160 * RAD, 'point', win(t, Q.press - .6, E('s1') + .4), .8);
    symPanel(t, 'button', { pressed: pressed > .5 }, T('s1'), pressed > .5 ? 'pressed: connected' : 'released: open', pressed > .5, T('s1'));
  });
  // SPST
  withAlpha(sc(t, 's2', 's3'), () => {
    partLabel('On-off switch (SPST)');
    const lever = lerp(-1, 1, easeInOut(prog(t, Q.openClosed - .4, .5)));
    toggleSwitch(LX, CY_ + 60, 1.7, 2, lever);
    withAlpha(prog(t, Q.sp - .3, .3), () => text('2 legs', LX, CY_ + 330, 36, C.accent, 900));
    handAt(LX + 170 * Math.sin(lever * .5) + 14, CY_ + 60 + 1.7 * (-20 - 100 * Math.cos(lever * .5)), Math.PI, 'point', win(t, Q.openClosed - .7, E('s2') + .3), .85);
    symPanel(t, 'spst', { closed: lever > 0 }, T('s2'), lever > 0 ? 'closed: connected' : 'open', lever > 0, T('s2'));
  });
  // SPDT
  withAlpha(sc(t, 's3', 'p1'), () => {
    partLabel('SPDT switch');
    const side = easeInOut(prog(t, Q.other - .3, .5)), lever = lerp(-1, 1, side);
    toggleSwitch(LX, CY_ + 60, 1.7, 3, lever);
    withAlpha(prog(t, Q.three - .3, .3), () => { text('3 legs', LX, CY_ + 330, 36, C.accent, 900); });
    withAlpha(prog(t, Q.middle - .3, .3), () => { ring(LX, CY_ + 60 + 1.7 * 95, 24, C.accent, 6); });
    symPanel(t, 'spdt', { side }, T('s3'), 'middle → one side or the other', true, Q.middle);
  });
}
function scenePot(t) {
  const a = sc(t, 'p1', 'f1'); if (a <= 0) return;
  withAlpha(a, () => {
    partLabel('Potentiometer');
    const turn = Math.sin(Math.max(0, t - Q.turn) * 2) * win(t, Q.turn - .2, E('p2') + .3);
    potPart(LX, CY_ + 20, 2, turn * 1.8);
    handAt(LX + 40, CY_ - 60, -30 * RAD, 'pinch', win(t, Q.turn - .5, E('p2') + .3), .9);
    withAlpha(prog(t, Q.outer - .3, .3), () => { text('end', LX - 120, CY_ + 360, 32, C.ink, 900); text('end', LX + 120, CY_ + 360, 32, C.ink, 900); });
    withAlpha(prog(t, Q.wiper - .3, .3), () => text('wiper', LX, CY_ + 360, 34, C.accent, 900));
    symPanel(t, 'pot', { wx: 90 * turn }, T('p1'), 'middle pin = wiper', true, Q.wiper);
  });
}
function sceneFuse(t) {
  const a = sc(t, 'f1', 'y1'); if (a <= 0) return;
  withAlpha(a, () => {
    partLabel('Fuse');
    const m = prog(t, Q.melts - .3, .7) >= 1 ? 1 : prog(t, Q.melts - .3, .7);
    fusePart(LX, CY_ + 40, 1.4, t < T('f2') - .2 ? m : 0);
    if (m < 1 && t < T('f2')) flow([[LX - 300, CY_ + 40], [LX + 300, CY_ + 40]], t, 120 + 300 * m, 9, 46);
    withAlpha(win(t, Q.melts - .3, T('f2')), () => pill('too much current → melts → open', LX, CY_ + 200, 30, C.badSoft, C.bad, 22, 58));
    if (t > T('f2') - .3) symPanel(t, 'fuse', {}, Q.box2, 'either way ✓', true, Q.either2);
  });
}
function sceneRelay(t) {
  const a = sc(t, 'y1', 'try'); if (a <= 0) return;
  withAlpha(a, () => {
    partLabel('Relay');
    const on = t > Q.flips - .3 && t < E('y2') + .3;
    relayPart(LX, CY_ + 20, 1.6, on, prog(t, Q.coil - .5, .4));
    withAlpha(prog(t, Q.coilPins - .3, .3), () => { ring(LX + 1.6 * -90, CY_ + 20 + 1.6 * 150, 22, C.amp, 6); ring(LX + 1.6 * -30, CY_ + 20 + 1.6 * 150, 22, C.amp, 6); });
    withAlpha(prog(t, Q.swPins - .3, .3), () => { ring(LX + 1.6 * 30, CY_ + 20 + 1.6 * 150, 22, C.accent, 6); ring(LX + 1.6 * 90, CY_ + 20 + 1.6 * 150, 22, C.accent, 6); });
    symPanel(t, 'relay', { closed: on }, T('y1'), 'small circuit controls a bigger one', true, Q.bigger);
  });
}
function sceneTry(t) {
  const a = sc(t, 'try', 'recap'); if (a <= 0) return;
  withAlpha(a, () => {
    text(t < T('ans1') - .1 ? 'Your turn: which must go in the right way?' : 'Only the LED', W / 2, 270, 46, t < T('ans1') ? C.accent : C.good, 900);
    const ans = prog(t, T('ans1'), .4), wayOK = prog(t, T('ans2'), .4);
    [[500, 'resistor', () => resistor(-170, 0, 170, 0, { seat: false, s: 1.6 })], [960, 'LED', () => ledSide(0, -40, 1.1)], [1420, 'fuse', () => fusePart(0, 0, .9, 0)]].forEach(([x, n, fn], i) =>
      at(x, 560, pop(t, wt('try', new RegExp(n, 'i'), 0, .5 + i * .1) - .3), () => {
        fn(); text(n, 0, 210, 40, C.ink, 900);
        if (i === 1) withAlpha(ans, () => { ring(0, 0, 190, C.bad, 8); pill('one way only', 0, 280, 32, C.badSoft, C.bad, 22, 60); });
        else withAlpha(wayOK, () => pill('either way ✓', 0, 280, 32, C.soft, C.good, 22, 60));
      }));
    sparkles(960, 560, 160, t, T('ans1'));
  });
}

const PARTS = [['hook', 'The parts box'], ['r1', 'Resistor'], ['l1', 'LED'], ['b1', 'Batteries'], ['w1', 'Wires and clips'], ['s1', 'Switches'],
  ['p1', 'Potentiometer'], ['f1', 'Fuse'], ['y1', 'Relay'], ['try', 'Your turn'], ['recap', 'Recap']];
setSFX([
  [T('hook'), 'whoosh'], [Q.box, 'pop'], [Q.look, 'pop'], [Q.sym, 'pop'], [Q.way, 'pop'],
  ...['r1', 'l1', 'b1', 'w1', 's1', 's2', 's3', 'p1', 'f1', 'y1'].map(id => [T(id), 'whoosh']),
  [Q.zig, 'pop'], [Q.either1, 'ding'], [Q.long, 'pop'], [Q.flat, 'pop'], [Q.tri, 'pop'], [Q.right, 'buzz'], [Q.snap, 'pop'], [Q.aa, 'pop'], [Q.longLine, 'ding'],
  [Q.jumpers, 'pop'], [Q.clips, 'pop'], [Q.press, 'click'], [Q.openClosed, 'click'], [Q.other, 'click'], [Q.wiper, 'pop'], [Q.melts, 'buzz'], [Q.either2, 'ding'],
  [Q.flips, 'click'], [Q.bigger, 'ding'],
  [T('try'), 'boing'], ...countdownSFX(), [T('ans1'), 'chime'], [T('ans2'), 'ding'], [T('recap'), 'whoosh'], [T('cta') + .1, 'chime']]);
boot(t => {
  background(t); header(t, 'CIRCUIT LAB  ·  HANDS-ON 5', 'Know Your Parts', PARTS);
  stage(win(t, T('hook') - .2, T('recap') - .2, .4, .5));
  withAlpha(win(t, T('r1') - .1, T('try') - .1), () => { ctx.strokeStyle = C.line; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(990, 260); ctx.lineTo(990, 860); ctx.stroke(); });
  sceneHook(t); sceneResistor(t); sceneLED(t); sceneBattery(t); sceneWires(t); sceneSwitches(t); scenePot(t); sceneFuse(t); sceneRelay(t); sceneTry(t);
  recapCard(t, 'Recap: know your parts', [[Q.rc1, 'Learn each look and symbol', 'they go together on a diagram', C.accent],
    [Q.rc2, 'LEDs and batteries have a + side', 'long leg, red wire, long line', C.bad], [Q.rc3, 'Resistors and fuses: either way', 'no + or − side', C.good],
    [T('recap2'), 'Three legs means a choice', 'SPDT middle leg · potentiometer wiper', C.volt]]);
  ctaCard(t, 'Circuit Lab · Hands-On Lab 5');
  captions(t);
}, T('l3') + 2);
