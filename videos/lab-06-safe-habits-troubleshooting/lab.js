/* Safe Lab Habits & Troubleshooting (Circuit Lab Hands-On Lab 6). Drawn with tools/hands-kit.js.
   Layout: a breadboard circuit on the left, a checklist panel on the right. The example's fault: the resistor ends in
   row 6 but the LED starts in row 7. The your-turn fault: the LED is in backward. */
const Q = {
  q: wt('hook', /nothing/i, 0, .3), panic: wt('hook', /panic/i, 0, .45),
  hab: ['h1', 'h2', 'h3', 'h4'].map(id => T(id)), last: wt('h1', /last/i, 0, .9), short: wt('h2b', /short/i, 0, .2), between: wt('h2b', /between/i, 0, .95),
  hot: wt('h3b', /warm/i, 0, .3), unplugH: wt('h3b', /unplug/i, 0, .7), outlet: wt('h4', /outlet/i, 0, .9),
  chk: ['t1', 't2', 't3', 't4', 't5'].map(id => T(id)),
  t1read: wt('t1', /read/i, 0, .85), t2turn: wt('t2', /turn/i, 0, .85), t3trace: wt('t3', /trace/i, 0, .85), t4press: wt('t4', /press/i, 0, .45), t4half: wt('t4', /half/i, 0, .85),
  t5unplug: wt('t5', /unplug/i, 0, .3), t5beep: wt('t5', /beep/i, 0, .7),
  dark: wt('ex1', /dark/i, 0, .9), ex2: wt('ex2', /reads/i, 0, .3), ex2ok: wt('ex2', /fine/i, 0, .9), ex3ok: wt('ex3', /fine/i, 0, .9),
  six: wt('ex4', /six/i, 0, .5), seven: wt('ex4', /seven/i, 0, .75), found: wt('ex4', /found/i, 0, .95),
  ex5unplug: wt('ex5', /unplug/i, 0, .1), ex5move: wt('ex5', /move/i, 0, .35), ex5plug: wt('ex5', /plug/i, 0, .7), ex5lights: wt('ex5', /lights/i, 0, .95),
  tShort: wt('try_2', /closely/i, 0, .4), backward: wt('ans1', /backward/i, 0, .3), turn: wt('ans2', /turn/i, 0, .1), lights2: wt('ans2', /lights/i, 0, .95),
  m1w: wt('m1', /connected/i, 0, .7), m1r: wt('m1', /unplug/i, 0, .95), m2w: wt('m2', /random/i, 0, .3), m2r: wt('m2', /same/i, 0, .7),
  rc1: wt('recap', /power/i, 0, .2), rc2: wt('recap', /shorts/i, 0, .6), rc3: wt('recap', /warm/i, 0, .9)
};
const sc = (t, a, b) => win(t, T(a) - .1, T(b) - .1, .3, .4);
const B = makeBoard(250, 228, 14, 46, false);
const H_ = (c, r) => B.hole(c, r), R_ = (r, c) => B.rail(r, c);
const BAT = { x: 172, y: 790, s: .5 };
const PX = 1060, PW = 740, PCX = PX + PW / 2, PY = 228, PH = 672;

/* ---------- the circuit ---------- */
// opts: {resEnd: column, ledRev: bool, lit, snapped 0..1, strips, ledFade}
function circuit(t, o) {
  B.draw({ strips: o.strips || [] });
  jumper(...R_('tp', 2), ...H_(3, 'a'), C.red, 30);
  jumper(...H_(8, 'a'), ...R_('tm', 9), '#1c1f1e', 30);
  const [x1, y] = H_(3, 'c'), x2 = B.cx(o.resEnd ?? 7); resistor(x1, y, x2, y);
  const a = H_(7, 'e'), b = H_(8, 'e');
  withAlpha(o.ledFade ?? 1, () => o.ledRev ? ledTop(...b, ...a, '#e8413a', 0) : ledTop(...a, ...b, '#e8413a', o.lit || 0));
  battery9(BAT.x, BAT.y, BAT.s);
  const s = o.snapped ?? 1, lr = [BAT.x - 50, BAT.y - 170], lb = [BAT.x + 50, BAT.y - 170], er = R_('tp', 1), eb = R_('tm', 1);
  snapLeads(BAT.x, BAT.y, BAT.s, [lerp(lr[0], er[0], s), lerp(lr[1], er[1], s)], [lerp(lb[0], eb[0], s), lerp(lb[1], eb[1], s)]);
  if ((o.lit || 0) > 0) withAlpha(o.lit, () => flow([R_('tp', 1), R_('tp', 2), H_(3, 'a'), H_(3, 'c'), H_(7, 'c'), H_(7, 'e'), H_(8, 'e'), H_(8, 'a'), R_('tm', 9), R_('tm', 1)], t, 100, 7, 44));
}
function panel(a, fn) { withAlpha(a, () => { rr(PX, PY, PW, PH, 28); ctx.fillStyle = '#f2f7f5'; ctx.fill(); fn(); }); }
const CHECKS = ['the battery', 'the LED\'s direction', 'the rows', 'loose wires', 'the meter'];
function checklist(t, done, cur) {
  text('Check in this order', PCX, PY + 50, 38, C.accent, 900);
  CHECKS.forEach((s, i) => {
    const k = pop(t, Q.chk[i] - .25), y = PY + 140 + i * 96, on = i === cur;
    withAlpha(clamp(k * 1.4), () => {
      if (on) { rr(PX + 30, y - 40, PW - 60, 80, 20); ctx.fillStyle = C.soft; ctx.fill(); }
      ctx.beginPath(); ctx.arc(PX + 80, y, 30, 0, 7); ctx.fillStyle = done[i] === 1 ? C.good : done[i] === -1 ? C.bad : on ? C.accent : C.line; ctx.fill();
      text(done[i] === 1 ? '✓' : done[i] === -1 ? '!' : String(i + 1), PX + 80, y + 2, 30, C.white, 900);
      text(s, PX + 130, y, 38, C.ink, 900, 'left');
    });
  });
}

/* ---------- scenes ---------- */
function sceneHook(t) {
  withAlpha(sc(t, 'hook', 'h0'), () => {
    circuit(t, {});
    at(B.cx(7.5), B.hy('e') - 120, pop(t, Q.q - .2), () => pill('?', 0, 0, 60, C.ampSoft, C.amp, 30, 100));
    panel(1, () => { text('Why won\'t my', PCX, PY + 240, 60, C.ink, 900); text('LED light?', PCX, PY + 320, 72, C.bad, 900); at(PCX, PY + 470, pop(t, Q.panic - .3), () => pill('Don\'t panic!', 0, 0, 44, C.soft, C.good, 30, 84)); });
  });
}
const HAB = [['Power off while wiring', 'the battery goes in last'], ['Look for shorts', 'no wire straight from + to −'], ['Check for warm parts', 'a finger near, not on'], ['Batteries only', 'never a wall outlet']];
function sceneHabits(t) {
  const a = sc(t, 'h0', 't0'); if (a <= 0) return;
  withAlpha(a, () => {
    let cur = -1; Q.hab.forEach((c, i) => { if (t >= c - .1) cur = i; });
    // left: the board shows each habit
    const shortOn = cur === 1, hotOn = cur === 2;
    B.draw({ rails: shortOn ? [['tp', 'rgba(179,64,46,.18)', 1], ['tm', 'rgba(179,64,46,.18)', 1]] : [] });
    battery9(BAT.x, BAT.y, BAT.s);
    const unplugged = cur === 0 || cur === 1;
    snapLeads(BAT.x, BAT.y, BAT.s, unplugged ? [BAT.x - 50, BAT.y - 170] : R_('tp', 1), unplugged ? [BAT.x + 50, BAT.y - 170] : R_('tm', 1));
    if (cur === 0) at(BAT.x, BAT.y - 260, pop(t, Q.last - .3), () => pill('LAST', 0, 0, 34, C.bad, C.white, 22, 64));
    if (shortOn) {
      jumper(...R_('tp', 5), ...R_('tm', 8), '#e0a21a', 40);
      withAlpha(prog(t, Q.short - .3, .3), () => { cross(B.cx(6.5), B.hy('tp') - 60, 1.1); pill('short: + straight to −', B.cx(7), B.hy('c'), 32, C.badSoft, C.bad, 22, 60); });
    }
    if (hotOn) {
      const [x1, y] = H_(3, 'c'); resistor(x1, y, B.cx(7), y); ledTop(...H_(7, 'e'), ...H_(8, 'e'));
      handAt(B.cx(5), y - 130, 70 * RAD, 'point', win(t, Q.hab[2], E('h3b') + .3), .7); withAlpha(win(t, Q.hab[2] + .5, E('h3b') + .3), () => { ctx.setLineDash([6, 8]); wire([[B.cx(5), y - 140], [B.cx(5), y - 30]], C.muted, 3); ctx.setLineDash([]); pill('near, not on', B.cx(5) + 150, y - 90, 26, C.ink, C.white, 16, 46); });
      withAlpha(prog(t, Q.hot - .3, .3), () => { for (let i = 0; i < 3; i++) { const yy = y - 40 - ((t * 60 + i * 30) % 90); wire([[B.cx(4) + i * 40, yy], [B.cx(4) + i * 40 + 10, yy - 20]], C.bad, 5); } pill('warm or smelly? unplug!', B.cx(5), B.hy('e') + 30, 32, C.badSoft, C.bad, 22, 60); });
    }
    if (cur === 3) at(B.cx(7.5), B.hy('d'), pop(t, Q.hab[3]), () => {
      rr(-160, -200, 320, 400, 40); ctx.fillStyle = '#f7f5ee'; ctx.fill(); ctx.lineWidth = 6; ctx.strokeStyle = C.line; ctx.stroke();
      [-50, 50].forEach(x => { rr(x - 12, -110, 24, 80, 8); ctx.fillStyle = C.ink; ctx.fill(); }); ctx.beginPath(); ctx.arc(0, 60, 26, Math.PI, 0); ctx.fill();
      withAlpha(prog(t, Q.outlet - .4, .3), () => { ctx.strokeStyle = C.bad; ctx.lineWidth = 16; ctx.beginPath(); ctx.moveTo(-170, -210); ctx.lineTo(170, 210); ctx.stroke(); });
    });
    panel(1, () => {
      text('4 safe lab habits', PCX, PY + 50, 38, C.bad, 900);
      HAB.forEach(([h, s], i) => {
        const k = pop(t, Q.hab[i] - .25), y = PY + 160 + i * 130, on = i === cur;
        at(PX + 80, y, k, () => { ctx.beginPath(); ctx.arc(0, 0, 34, 0, 7); ctx.fillStyle = on ? C.bad : C.line; ctx.fill(); text(String(i + 1), 0, 2, 34, on ? C.white : C.ink, 900); });
        withAlpha(clamp(k * 1.4) * (on ? 1 : .6), () => { text(h, PX + 136, y - 16, 38, C.ink, 900, 'left'); text(s, PX + 136, y + 26, 28, C.muted, 800, 'left'); });
      });
    });
  });
}
function sceneOrder(t) {
  const a = sc(t, 't0', 'ex1'); if (a <= 0) return;
  withAlpha(a, () => {
    let cur = -1; Q.chk.forEach((c, i) => { if (t >= c - .1) cur = i; });
    // left illustration for the current check
    const L = (i, fn) => withAlpha(cur === i ? prog(t, Q.chk[i] - .1, .3) : 0, fn);
    L(0, () => { battery9(600, 620, 1.2); const rp = { x: 558, y: 445, ang: 40 * RAD }, bp = { x: 642, y: 445, ang: 140 * RAD }; probe(rp, C.red); probe(bp, C.black); pill('DC volts: ≈ 9 V ✓', 600, 830, 36, C.soft, C.good, 24, 68); });
    L(1, () => { ledSide(600, 500, 1.4, '#e8413a', 0, { labels: true }); withAlpha(prog(t, Q.t2turn - .3, .3), () => pill('wrong way? turn it around', 600, 300, 34, C.ampSoft, C.amp, 22, 64)); });
    L(2, () => { circuit(t, { strips: [[3, 'top', 'rgba(26,127,75,.25)', 1], [7, 'top', 'rgba(26,127,75,.25)', 1], [8, 'top', 'rgba(26,127,75,.25)', 1]] });
      const k = clamp((t - Q.t3trace) / 2.5), pts = [R_('tp', 2), H_(3, 'a'), H_(3, 'c'), H_(7, 'c'), H_(7, 'e'), H_(8, 'e'), H_(8, 'a'), R_('tm', 9)];
      const seg = k * (pts.length - 1), i = Math.min(pts.length - 2, Math.floor(seg)), f = seg - i;
      handAt(lerp(pts[i][0], pts[i + 1][0], f), lerp(pts[i][1], pts[i + 1][1], f), 25 * RAD, 'point', win(t, Q.t3trace - .3, E('t3') + .3), .8); });
    L(3, () => { circuit(t, {}); handAt(...H_(3, 'a'), 90 * RAD, 'point', win(t, Q.t4press - .3, E('t4') + .3), .8); withAlpha(prog(t, Q.t4half - .3, .3), () => pill('half in = not connected', B.cx(7.5), B.hy('e') + 40, 32, C.badSoft, C.bad, 22, 60)); });
    L(4, () => { circuit(t, { snapped: 1 - easeInOut(prog(t, Q.t5unplug - .2, .8)) }); withAlpha(prog(t, Q.t5beep - .3, .3), () => pill('BEEP = connected', B.cx(7.5), B.hy('e') + 40, 34, C.soft, C.good, 24, 64)); });
    panel(1, () => checklist(t, [], cur));
  });
}
function sceneExample(t) {
  const a = sc(t, 'ex1', 'try'); if (a <= 0) return;
  withAlpha(a, () => {
    const mv = easeInOut(prog(t, Q.ex5move, .9)), snapped = t < Q.ex5unplug ? 1 : t < Q.ex5plug ? 1 - easeInOut(prog(t, Q.ex5unplug, .7)) : easeInOut(prog(t, Q.ex5plug, .7));
    const lit = prog(t, Q.ex5lights - .4, .4);
    circuit(t, { resEnd: lerp(6, 7, mv), snapped, lit,
      strips: [[6, 'top', 'rgba(179,64,46,.25)', win(t, Q.six - .3, Q.ex5move + .5)], [7, 'top', 'rgba(230,155,0,.25)', win(t, Q.seven - .3, Q.ex5move + .5)], [7, 'top', 'rgba(26,127,75,.25)', prog(t, Q.ex5move + .5, .3)]] });
    handTrack(t, [[Q.ex5move - .2, Q.ex5move + .9, B.cx(6), B.hy('c'), B.cx(7), B.hy('c'), 90, 'pinch']]);
    withAlpha(win(t, Q.dark - .3, T('ex2')), () => pill('dark', B.cx(7.5), B.hy('e') - 110, 36, C.ampSoft, C.amp, 22, 64));
    withAlpha(win(t, Q.found - .3, Q.ex5move), () => pill('found it! row 6 ≠ row 7', B.cx(7.5), B.hy('e') + 40, 34, C.badSoft, C.bad, 22, 64));
    withAlpha(win(t, Q.ex5unplug, Q.ex5plug + .5), () => pill('battery unplugged', BAT.x + 60, BAT.y - 300, 28, C.badSoft, C.bad, 18, 52));
    sparkles(...H_(7, 'e'), 100, t, Q.ex5lights);
    const done = [t >= Q.ex2ok - .2 ? 1 : 0, t >= Q.ex3ok - .2 ? 1 : 0, t >= Q.ex5lights ? 1 : t >= Q.found - .2 ? -1 : 0];
    const cur = t < T('ex3') ? 0 : t < T('ex4') ? 1 : 2;
    panel(1, () => { checklist(t, done, cur); withAlpha(win(t, Q.ex2, T('ex3')), () => pill('9.3 V', PX + PW - 120, PY + 140, 34, C.soft, C.good, 20, 60)); });
  });
}
function sceneTry(t) {
  const a = sc(t, 'try', 'mistakes'); if (a <= 0) return;
  withAlpha(a, () => {
    const turnK = prog(t, Q.turn, .8), rev = turnK < .5, fade = Math.abs(1 - 2 * turnK);
    circuit(t, { ledRev: rev, ledFade: turnK > 0 && turnK < 1 ? fade : 1, lit: prog(t, Q.lights2 - .4, .4) });
    withAlpha(1 - prog(t, Q.turn + .3, .3), () => { const [xa, y] = H_(7, 'e'), [xb] = H_(8, 'e'); pill('short', xa - 20, y + 60, 24, C.ampSoft, C.amp, 14, 42); pill('long', xb + 20, y + 60, 24, C.soft, C.good, 14, 42); withAlpha(prog(t, Q.backward, .3), () => pill('on + side', xa - 20, y + 108, 22, C.badSoft, C.bad, 12, 38)); });
    withAlpha(prog(t, Q.turn + .5, .3), () => { const [xa, y] = H_(7, 'e'), [xb] = H_(8, 'e'); pill('long', xa - 20, y + 60, 24, C.soft, C.good, 14, 42); pill('short', xb + 20, y + 60, 24, C.ampSoft, C.amp, 14, 42); });
    handTrack(t, [[Q.turn - .3, Q.turn + .9, B.cx(7.5), B.hy('e') - 110, B.cx(7.5), B.hy('e') - 40, 90, 'pinch']]);
    sparkles(...H_(7, 'e'), 100, t, Q.lights2);
    panel(1, () => {
      text(t < T('ans1') - .1 ? 'Your turn: what\'s wrong?' : 'The LED is in backward', PCX, PY + 50, 38, t < T('ans1') ? C.accent : C.good, 900);
      [['battery: 9 V', 1], ['rows: right', 1], [t >= T('ans1') - .1 ? 'LED: short leg on +' : 'LED: ?', t >= T('ans1') - .1 ? -1 : 0]].forEach(([s, ok], i) => {
        const y = PY + 180 + i * 110; ctx.beginPath(); ctx.arc(PX + 80, y, 30, 0, 7); ctx.fillStyle = ok === 1 ? C.good : ok === -1 ? C.bad : C.amp; ctx.fill();
        text(ok === 1 ? '✓' : ok === -1 ? '!' : '?', PX + 80, y + 2, 30, C.white, 900); text(s, PX + 130, y, 38, C.ink, 900, 'left');
      });
      withAlpha(prog(t, T('ans2'), .3), () => pill('turn it around → it lights', PCX, PY + 560, 34, C.soft, C.good, 24, 64));
    });
  });
}

const PARTS = [['hook', 'Nothing lights?'], ['h0', 'Safe lab habits'], ['t0', 'The troubleshooting order'], ['ex1', 'Worked example'], ['try', 'Your turn'], ['mistakes', 'Common mistakes'], ['recap', 'Recap']];
setSFX([
  [T('hook'), 'whoosh'], [Q.q, 'boing'], [Q.panic, 'ding'], [T('h0'), 'whoosh'], ...Q.hab.map(x => [x, 'pop']), [Q.short, 'buzz'], [Q.hot, 'buzz'], [Q.outlet, 'buzz'],
  [T('t0'), 'whoosh'], ...Q.chk.map(x => [x, 'pop']), [Q.t5beep, 'beep'],
  [T('ex1'), 'whoosh'], [Q.ex2ok, 'ding'], [Q.ex3ok, 'ding'], [Q.found, 'buzz'], [Q.ex5unplug + .6, 'click'], [Q.ex5move + .9, 'click'], [Q.ex5plug + .6, 'click'], [Q.ex5lights, 'sparkle'],
  [T('try'), 'boing'], ...countdownSFX(), [T('ans1'), 'chime'], [Q.turn + .8, 'click'], [Q.lights2, 'sparkle'],
  [T('mistakes'), 'whoosh'], [Q.m1w, 'buzz'], [Q.m1r, 'ding'], [Q.m2w, 'buzz'], [Q.m2r, 'ding'], [T('recap'), 'whoosh'], [T('cta') + .1, 'chime']]);
boot(t => {
  background(t); header(t, 'CIRCUIT LAB  ·  HANDS-ON 6', 'Safe Habits & Troubleshooting', PARTS);
  stage(win(t, T('hook') - .2, T('mistakes') - .2, .4, .5));
  sceneHook(t); sceneHabits(t); sceneOrder(t); sceneExample(t); sceneTry(t);
  mistakesCard(t, [[T('m1'), Q.m1w, Q.m1r, 'Changing wires with the power on', 'battery still connected', 'unplug it first'],
                   [T('m2'), Q.m2w, Q.m2r, 'Checking things at random', 'easy to miss the problem', 'the same order every time']]);
  recapCard(t, 'Recap: safe and systematic', [[Q.rc1, 'Power off while wiring', 'the battery goes in last', C.bad], [Q.rc2, 'Look for shorts', 'no wire straight from + to −', C.amp],
    [Q.rc3, 'Check for warm parts', 'a finger near, not on · warm? unplug', C.bad], [T('recap2'), 'Battery → LED → rows → wires → meter', 'the same order every time', C.good]]);
  ctaCard(t, 'Circuit Lab · Hands-On Lab 6');
  captions(t);
}, T('ex4') + 2);
