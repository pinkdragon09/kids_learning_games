/* Soldering for Kids (Circuit Lab Hands-On Lab 4, General Science). Drawn with tools/hands-kit.js.
   Layout: a full-width stage. Safety rules: an icon on the left, the list on the right. The steps: a big side view of
   a circuit board with a copper pad and a part's leg, a soldering iron and solder wire held by digital hands. */
const Q = {
  hookJ: wt('hook', /metal/i, 0, .5),
  never: wt('rule', /never/i, 0, .35), allow: wt('rule', /allow/i, 0, .55), home: wt('rule', /home/i, 0, .95),
  rules: ['s1', 's2', 's3', 's4', 's5', 's6'].map(id => T(id)),
  hot: wt('s3', /fifty/i, 0, .4), handle: wt('s3', /handle/i, 0, .95), stand: wt('s4', /stand/i, 0, .7), every: wt('s4', /every/i, 0, .9),
  fan: wt('s5', /fan/i, 0, .6),
  kit: [/iron/i, /sponge/i, /solder/i, /board/i].map(re => wt('kit', re, 0, .5)),
  wipe: wt('tin1', /wipe/i, 0, .4), melt: wt('tin1', /melt/i, 0, .75), shinyTip: wt('tin2', /shiny/i, 0, .2),
  push: wt('place', /push/i, 0, .2), bend: wt('place', /bend/i, 0, .6),
  touch: wt('heat', /touch/i, 0, .2), together: wt('heat', /together/i, 0, .5), count: wt('heat', /count/i, 0, .75),
  feed: wt('feed', /feed/i, 0, .2), away: wt('feed', /away/i, 0, .6), notIron: wt('feed', /not/i, 0, .85),
  flows: wt('flow', /flows/i, 0, .7),
  pullS: wt('remove', /pull/i, 0, .25), liftI: wt('remove', /lift/i, 0, .55), back: wt('remove', /stand/i, 0, .9),
  volcano: wt('shiny', /volcano/i, 0, .7), snip: wt('trim', /trim/i, 0, .25), holdEnd: wt('trim', /hold/i, 0, .75),
  shinyA: wt('try', /shiny/i, 0, .3), dullB: wt('try_2', /dull/i, 0, .2),
  cold: wt('ans1', /cold/i, 0, .85), reheat: wt('ans2', /reheat/i, 0, .7), fresh: wt('ans2', /fresh/i, 0, .9),
  m1w: wt('m1', /dripping/i, 0, .45), m1r: wt('m1', /let/i, 0, .8), m2w: wt('m2', /table/i, 0, .45), m2r: wt('m2', /stand/i, 0, .95),
  rc1: wt('recap', /adult/i, 0, .1), rc2: wt('recap', /heat/i, 0, .6)
};
const sc = (t, a, b) => win(t, T(a) - .1, T(b) - .1, .3, .4);

/* ---------- drawn tools ---------- */
// soldering iron: tip at (x, y), pointing along ang (radians)
function iron(x, y, ang, hot = 1) {
  ctx.save(); ctx.translate(x, y); ctx.rotate(ang);
  if (hot > 0) glow(0, 0, 60, '255,120,40', .55 * hot);
  ctx.fillStyle = '#a7b0b3'; ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(-70, -10); ctx.lineTo(-70, 10); ctx.closePath(); ctx.fill();
  rr(-190, -16, 124, 32, 10); ctx.fillStyle = '#7d8a87'; ctx.fill();
  rr(-210, -22, 24, 44, 8); ctx.fillStyle = '#2c3331'; ctx.fill();
  rr(-440, -30, 236, 60, 28); ctx.fillStyle = '#3a6fd0'; ctx.fill();
  for (let i = 0; i < 6; i++) { ctx.fillStyle = 'rgba(0,0,0,.18)'; ctx.fillRect(-400 + i * 30, -28, 10, 56); }
  ctx.strokeStyle = '#2c3331'; ctx.lineWidth = 8; ctx.beginPath(); ctx.moveTo(-440, 0); ctx.quadraticCurveTo(-520, 10, -560, 80); ctx.stroke();
  ctx.restore();
}
const ironHandle = (x, y, ang) => [x - 320 * Math.cos(ang), y - 320 * Math.sin(ang)];
function ironWithHand(x, y, ang, hot = 1, a = 1) { withAlpha(a, () => { iron(x, y, ang, hot); const [hx, hy] = ironHandle(x, y, ang); handAt(hx, hy, ang, 'grip', 1, .9); }); }
function stand(x, y, s = 1) {
  at(x, y, s, () => {
    rr(-150, 40, 300, 40, 12); ctx.fillStyle = '#3d4d4a'; ctx.fill();
    ctx.strokeStyle = '#9aa5a3'; ctx.lineWidth = 6;
    for (let i = 0; i < 9; i++) { ctx.beginPath(); ctx.ellipse(-70 + i * 18, -40 + i * 6, 16, 40, -.5, 0, 7); ctx.stroke(); }
    rr(-40, 0, 20, 50, 4); ctx.fillStyle = '#3d4d4a'; ctx.fill();
  });
}
function ironInStand(x, y, s = 1, hot = 0) { at(x, y, s, () => { stand(0, 0, 1); at(-50, -30, .6, () => iron(0, 0, 2.5, hot)); }); }
function sponge(x, y, s = 1) { at(x, y, s, () => { rr(-90, -30, 180, 60, 14); ctx.fillStyle = '#f2c14e'; ctx.fill(); for (let i = 0; i < 12; i++) { ctx.beginPath(); ctx.arc(-70 + (i % 6) * 28, -10 + Math.floor(i / 6) * 22, 4, 0, 7); ctx.fillStyle = 'rgba(0,0,0,.15)'; ctx.fill(); } }); }
function spool(x, y, s = 1) { at(x, y, s, () => { ctx.beginPath(); ctx.arc(0, 0, 70, 0, 7); ctx.fillStyle = '#c9ced0'; ctx.fill(); ctx.beginPath(); ctx.arc(0, 0, 50, 0, 7); ctx.fillStyle = '#e4e8ea'; ctx.fill(); ctx.beginPath(); ctx.arc(0, 0, 18, 0, 7); ctx.fillStyle = '#3d4d4a'; ctx.fill(); text('lead free', 0, 98, 24, C.muted, 800); }); }
function pcbTop(x, y, s = 1) { at(x, y, s, () => { rr(-140, -90, 280, 180, 12); ctx.fillStyle = '#2f7d4f'; ctx.fill(); for (let i = 0; i < 4; i++) for (let j = 0; j < 3; j++) { ctx.beginPath(); ctx.arc(-90 + i * 60, -50 + j * 50, 16, 0, 7); ctx.fillStyle = '#d99a4e'; ctx.fill(); ctx.beginPath(); ctx.arc(-90 + i * 60, -50 + j * 50, 6, 0, 7); ctx.fillStyle = '#163d27'; ctx.fill(); } }); }
// solder wire ending at (x, y), coming from upper left, length len
function solderWire(x, y, len, a = 1) {
  withAlpha(a, () => { const ang = -2.75; wire([[x, y], [x + Math.cos(ang) * len, y + Math.sin(ang) * len]], '#c9ced0', 9); handAt(x + Math.cos(ang) * (len - 40), y + Math.sin(ang) * (len - 40), ang + Math.PI, 'pinch', 1, .85); });
}

/* ---------- the board in side view: pad top at (BX, BY) ---------- */
const BX = 860, BY = 640;
function boardSide(t, legK, bendK) {
  rr(BX - 420, BY, 840, 34, 6); ctx.fillStyle = '#2f7d4f'; ctx.fill();
  rr(BX - 60, BY - 6, 120, 8, 3); ctx.fillStyle = '#d99a4e'; ctx.fill();                      // copper pad (top side)
  rr(BX - 60, BY + 32, 120, 8, 3); ctx.fill();
  ctx.fillStyle = '#163d27'; ctx.fillRect(BX - 10, BY, 20, 34);                                 // the hole
  // the part below the board, its leg up through the hole
  const up = lerp(-60, 0, legK), top = BY - 150 - up * 2, bend = bendK * 40;
  rr(BX - 70, BY + 70 + up, 140, 60, 30); ctx.fillStyle = '#e9cf9b'; ctx.fill();
  wire([[BX, BY + 70 + up], [BX, BY - 60 + up * 2], [BX + bend, top + up]], C.lead, 8);
}
// solder joint around the leg at the pad: kind 'cone' | 'ball'; k grows it
function joint(x, y, kind, k, shine = 1) {
  if (k <= 0) return;
  ctx.save();
  if (kind === 'cone') {
    const h = 60 * k, w = 60 * Math.min(1, k * 1.3);
    ctx.beginPath(); ctx.moveTo(x - w, y); ctx.quadraticCurveTo(x - 12, y - 10, x - 8, y - h); ctx.lineTo(x + 8, y - h); ctx.quadraticCurveTo(x + 12, y - 10, x + w, y); ctx.closePath();
    const g = ctx.createLinearGradient(x - w, y - h, x + w, y); g.addColorStop(0, '#f4f6f7'); g.addColorStop(.5, '#b9c2c6'); g.addColorStop(1, '#8b969a');
    ctx.fillStyle = g; ctx.fill();
    if (shine > 0) withAlpha(shine, () => { ctx.beginPath(); ctx.ellipse(x - 22, y - 22, 6, 16, .5, 0, 7); ctx.fillStyle = 'rgba(255,255,255,.9)'; ctx.fill(); });
  } else {
    ctx.beginPath(); ctx.arc(x, y - 38, 40 * k, 0, 7); ctx.fillStyle = '#8f9597'; ctx.fill();
    for (let i = 0; i < 6; i++) { ctx.beginPath(); ctx.arc(x - 20 + (i % 3) * 18, y - 52 + Math.floor(i / 3) * 24, 8 * k, 0, 7); ctx.fillStyle = 'rgba(0,0,0,.12)'; ctx.fill(); }
  }
  ctx.restore();
}

/* ---------- scenes ---------- */
function sceneHook(t) {
  withAlpha(sc(t, 'hook', 'rule'), () => {
    at(W / 2 - 200, 420, pop(t, T('hook')), () => { text('Soldering Basics', 0, -50, 92, C.ink, 900); text('for home projects', 0, 40, 46, C.accent, 900); });
    at(1440, 600, pop(t, Q.hookJ - .3), () => { rr(-160, 40, 320, 30, 6); ctx.fillStyle = '#2f7d4f'; ctx.fill(); rr(-50, 36, 100, 8, 3); ctx.fillStyle = '#d99a4e'; ctx.fill(); wire([[0, 40], [0, -100]], C.lead, 8); joint(0, 40, 'cone', 1); });
    ironWithHand(1490, 590, -2.3, 1, prog(t, Q.hookJ, .4));
  });
}
function sceneRule(t) {
  withAlpha(sc(t, 'rule', 'safe0'), () => {
    at(W / 2, 420, pop(t, Q.never - .3), () => {
      rr(-640, -150, 1280, 300, 36); ctx.fillStyle = C.badSoft; ctx.fill();
      text('Science Olympiad Circuit Lab:', 0, -60, 46, C.ink, 900);
      text('NO soldering. The rules don\'t allow it.', 0, 30, 56, C.bad, 900);
    });
    at(W / 2, 720, pop(t, Q.home - .3), () => pill('This video: building projects at HOME', 0, 0, 44, C.soft, C.good, 34, 90));
  });
}
const RULES = [['1', 'An adult with you', 'always'], ['2', 'Safety glasses', 'hot solder can spit'], ['3', 'Never touch the tip', 'about 350 °C · hold the handle'],
  ['4', 'Iron back in its stand', 'every single time'], ['5', 'Lead-free solder + a fan', 'carry the smoke away'], ['6', 'Wash your hands', 'when you\'re done']];
function ruleIcon(i, t) {
  const x = 520, y = 560;
  if (i === 0) { at(x, y, 1, () => { [[-90, 1.25, '#3a6fd0'], [100, .9, '#e0a21a']].forEach(([dx, s, c]) => at(dx, 0, s, () => { ctx.beginPath(); ctx.arc(0, -110, 50, 0, 7); ctx.fillStyle = C.skin; ctx.fill(); rr(-70, -50, 140, 180, 60); ctx.fillStyle = c; ctx.fill(); })); }); }
  if (i === 1) { at(x, y, 1.6, () => { rr(-150, -50, 300, 100, 40); ctx.fillStyle = '#2c3331'; ctx.fill(); [-70, 70].forEach(dx => { ctx.beginPath(); ctx.ellipse(dx, 0, 62, 40, 0, 0, 7); ctx.fillStyle = 'rgba(160,210,240,.85)'; ctx.fill(); }); }); }
  if (i === 2) { ironWithHand(x + 60, y - 40, -.5, 1); withAlpha(.5 + .5 * Math.sin(t * 6), () => glow(x + 60, y - 40, 130, '255,90,30')); pill('≈ 350 °C', x + 60, y - 190, 46, C.bad, C.white, 30, 86); }
  if (i === 3) ironInStand(x, y + 60, 1.4, 1);
  if (i === 4) { at(x, y, 1, () => { ctx.beginPath(); ctx.arc(0, 0, 120, 0, 7); ctx.fillStyle = '#dfe7e4'; ctx.fill(); for (let k = 0; k < 4; k++) { ctx.save(); ctx.rotate(t * 6 + k * Math.PI / 2); ctx.beginPath(); ctx.ellipse(55, 0, 55, 22, 0, 0, 7); ctx.fillStyle = '#6f8f86'; ctx.fill(); ctx.restore(); } }); for (let k = 0; k < 5; k++) { const f = (t * .6 + k / 5) % 1; withAlpha(1 - f, () => { ctx.beginPath(); ctx.arc(x + 160 + f * 200, y - 40 - k * 10 - f * 60, 20 + f * 30, 0, 7); ctx.fillStyle = 'rgba(150,160,160,.5)'; ctx.fill(); }); } }
  if (i === 5) { at(x, y, 1, () => { [-60, 60].forEach(dx => { rr(dx - 40, -40, 80, 120, 36); ctx.fillStyle = C.skin; ctx.fill(); }); for (let k = 0; k < 6; k++) { const f = (t * .9 + k / 6) % 1; ctx.beginPath(); ctx.arc(-80 + k * 32, -120 + f * 200, 10, 0, 7); ctx.fillStyle = 'rgba(47,116,208,.6)'; ctx.fill(); } }); }
}
function sceneSafety(t) {
  const a = sc(t, 'safe0', 'kit'); if (a <= 0) return;
  withAlpha(a, () => {
    text('6 safety rules', W / 2, 252, 44, C.bad, 900);
    let cur = -1; Q.rules.forEach((r, i) => { if (t >= r - .1) cur = i; });
    if (cur >= 0) withAlpha(prog(t, Q.rules[cur] - .1, .3), () => ruleIcon(cur, t));
    RULES.forEach(([n, head, sub], i) => {
      const k = pop(t, Q.rules[i] - .2), y = 340 + i * 92, on = i === cur;
      at(1000, y, k, () => { ctx.beginPath(); ctx.arc(0, 0, 30, 0, 7); ctx.fillStyle = on ? C.bad : C.line; ctx.fill(); text(n, 0, 2, 30, on ? C.white : C.ink, 900); });
      withAlpha(clamp(k * 1.4) * (on ? 1 : .6), () => { text(head, 1050, y - 13, 36, C.ink, 900, 'left'); text(sub, 1050, y + 22, 24, C.muted, 800, 'left'); });
    });
  });
}
function sceneKit(t) {
  withAlpha(sc(t, 'kit', 'tin1'), () => {
    text('The kit', W / 2, 252, 44, C.accent, 900);
    const items = [[360, 'iron in its stand', () => ironInStand(0, 60, 1)], [800, 'damp sponge', () => sponge(0, 40, 1.3)],
      [1180, 'solder wire', () => spool(0, 0, 1.3)], [1560, 'board with copper pads', () => pcbTop(0, 0, 1.2)]];
    items.forEach(([x, name, fn], i) => at(x, 560, pop(t, Q.kit[i] - .25), () => { fn(); text(name, 0, 210, 34, C.ink, 900); }));
  });
}
function stepTag(t, n, s, a, b) { withAlpha(sc(t, a, b), () => stepBadge(n, s, 160, 260, 1)); }
function sceneTin(t) {
  const a = sc(t, 'tin1', 'place'); if (a <= 0) return;
  withAlpha(a, () => {
    stepTag(t, 1, 'Tin the tip', 'tin1', 'place');
    sponge(760, 720, 2);
    const wipe = win(t, Q.wipe - .3, Q.melt - .2), wx = 760 + 120 * Math.sin((t - Q.wipe) * 7) * wipe;
    const tip = t < Q.melt - .2 ? [wx, 690] : [lerp(wx, 1000, prog(t, Q.melt - .2, .5)), lerp(690, 520, prog(t, Q.melt - .2, .5))];
    ironWithHand(tip[0], tip[1], 2.5, 1);
    const sk = prog(t, Q.melt, .6);
    if (t > Q.melt - .5) solderWire(tip[0] + 10, tip[1] - 6, lerp(380, 340, sk), win(t, Q.melt - .5, T('tin2') + .5));
    withAlpha(sk, () => { ctx.beginPath(); ctx.arc(tip[0] - 4, tip[1] + 4, 12, 0, 7); ctx.fillStyle = '#eef2f3'; ctx.fill(); });
    sparkles(tip[0], tip[1], 70, t, Q.shinyTip);
    badge('a shiny tip carries heat better', 1400, 840, 34, C.good, C.soft, prog(t, Q.shinyTip - .2, .3));
  });
}
function sceneSteps(t) {
  const a = sc(t, 'place', 'try'); if (a <= 0) return;
  withAlpha(a, () => {
    stepTag(t, 2, 'Leg through the hole', 'place', 'heat'); stepTag(t, 3, 'Heat pad + leg', 'heat', 'feed');
    stepTag(t, 4, 'Feed the solder in', 'feed', 'remove'); stepTag(t, 5, 'Solder away, then iron', 'remove', 'trim'); stepTag(t, 6, 'Trim the leg', 'trim', 'try');
    const legK = easeInOut(prog(t, Q.push - .2, .9)), bendK = easeInOut(prog(t, Q.bend - .2, .6));
    const trimK = prog(t, Q.snip + .3, .2);
    ctx.save(); if (trimK > 0) { ctx.beginPath(); ctx.rect(0, BY - 62, W, H); ctx.clip(); }
    boardSide(t, legK, bendK); ctx.restore();
    if (trimK > 0) { const f = prog(t, Q.snip + .3, 1.2); if (f < 1) withAlpha(1 - f, () => wire([[BX + 60 * f, BY - 70 - 200 * f], [BX + 40 + 60 * f, BY - 150 - 200 * f]], C.lead, 8)); }
    handTrack(t, [[Q.push - .4, Q.push + .6, BX, BY + 230, BX, BY + 170, -90, 'pinch'], [Q.bend - .2, Q.bend + .5, BX + 20, BY - 150, BX + 40, BY - 150, 180, 'pinch']]);
    // the joint grows while the solder feeds
    const jk = easeOut(prog(t, Q.feed + .4, Math.max(1, Q.flows - Q.feed)));
    joint(BX, BY - 6, 'cone', jk, prog(t, T('shiny') - .2, .4));
    // iron
    const ironIn = win(t, Q.touch - .4, Q.liftI + .2, .5, .5), tipX = BX + 18, tipY = BY - 14;
    if (ironIn > 0) { const k = easeInOut(ironIn); ironWithHand(lerp(tipX + 200, tipX, k), lerp(tipY - 200, tipY, k), 2.4, 1); }
    // count to two
    [1, 2].forEach(n => withAlpha(win(t, Q.count + (n - 1) * .6, Q.count + n * .6 + .3, .15, .2), () => pill(String(n), BX + 260, BY - 220, 54, C.ampSoft, C.amp, 26, 96)));
    // solder wire from the other side
    const sIn = win(t, Q.feed - .3, Q.pullS + .3, .4, .4);
    if (sIn > 0) { const k = easeInOut(sIn); solderWire(lerp(BX - 220, BX - 22, k), lerp(BY - 200, BY - 16, k), lerp(260, 190, prog(t, Q.feed + .4, 2)), 1); }
    withAlpha(win(t, Q.away - .2, T('flow')), () => { pill('the side away from the iron', BX - 230, BY + 160, 30, C.soft, C.good, 20, 56); });
    withAlpha(win(t, Q.notIron - .2, T('flow') + .3), () => { cross(BX + 330, BY - 120, 1); text('not onto the iron', BX + 330, BY - 60, 30, C.bad, 900); });
    // stand on the right for "back in its stand"
    withAlpha(win(t, T('remove') - .1, T('try') - .1), () => { if (t > Q.back) ironInStand(1560, 760, 1, .6); else stand(1560, 760, 1); });
    // labels on the right
    const panel = (s, sub, color, a0, a1) => withAlpha(win(t, a0, a1), () => { text(s, 1560, 330, 46, color, 900); if (sub) text(sub, 1560, 390, 30, C.muted, 800); });
    panel('push through, bend a little', 'so it can\'t fall out', C.ink, Q.push - .2, T('heat'));
    panel('pad AND leg together', 'the iron heats both', C.amp, Q.together - .3, T('feed'));
    panel('it flows all around', 'the hot pad and leg melt it', C.good, T('flow') - .1, T('remove'));
    panel('shiny volcano ✓', 'smooth, cone shaped', C.good, T('shiny') - .1, T('trim'));
    sparkles(BX, BY - 40, 100, t, Q.volcano);
    withAlpha(win(t, T('trim') - .1, T('try') - .1), () => {
      const open = clamp(1 - prog(t, Q.snip + .1, .2) + prog(t, Q.snip + .4, .3));
      ctx.save(); ctx.translate(BX + 150, BY - 90); [-1, 1].forEach(s => { ctx.save(); ctx.rotate(Math.PI + s * open * .25); ctx.fillStyle = '#4d5a57'; ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(60, s * 10); ctx.lineTo(70, 0); ctx.closePath(); ctx.fill(); rr(-180, s * 14 - 11, 170, 22, 11); ctx.fillStyle = '#e04f3c'; ctx.fill(); ctx.restore(); }); ctx.restore();
      badge('hold the end so it doesn\'t fly', 1500, 840, 30, C.bad, C.badSoft, prog(t, Q.holdEnd - .3, .3));
    });
  });
}
function sceneTry(t) {
  const a = sc(t, 'try', 'mistakes'); if (a <= 0) return;
  withAlpha(a, () => {
    text(t < T('ans1') - .1 ? 'Your turn: which joint is good, A or B?' : 'A is good · B is a cold joint', W / 2, 252, 44, t < T('ans1') ? C.accent : C.good, 900);
    const fix = prog(t, Q.fresh, 1.2);
    [[640, 'A', 'cone', Q.shinyA], [1280, 'B', fix >= 1 ? 'cone' : 'ball', Q.dullB]].forEach(([x, n, kind, cue]) => at(x, 640, pop(t, cue - .4), () => {
      rr(-260, 0, 520, 30, 6); ctx.fillStyle = '#2f7d4f'; ctx.fill(); rr(-60, -6, 120, 8, 3); ctx.fillStyle = '#d99a4e'; ctx.fill();
      wire([[0, 0], [0, -110]], C.lead, 8); joint(0, -6, kind, kind === 'cone' && n === 'B' ? fix : 1);
      text(n, 0, 120, 60, C.ink, 900);
    }));
    const ans = prog(t, T('ans1'), .4);
    withAlpha(ans, () => { ring(640, 580, 150, C.good); check(820, 520, 1.4); cross(1460, 520, 1.4); text('cold joint: dull, lumpy', 1280, 860, 34, C.bad, 900); });
    sparkles(640, 580, 140, t, T('ans1'));
    const ir = win(t, Q.reheat - .6, Q.fresh + 1.3);
    if (ir > 0) withAlpha(ir, () => ironWithHand(1298, 626, 2.4, 1));
    if (t > Q.fresh - .4 && t < Q.fresh + 1.5) solderWire(1262, 620, 320, win(t, Q.fresh - .4, Q.fresh + 1.5));
  });
}

const PARTS = [['hook', 'Before we start'], ['safe0', 'Safety first'], ['kit', 'The kit'], ['tin1', 'Step by step'], ['try', 'Your turn'], ['mistakes', 'Common mistakes'], ['recap', 'Recap']];
setSFX([
  [T('hook'), 'whoosh'], [Q.never, 'buzz'], [Q.home, 'ding'], [T('safe0'), 'whoosh'], ...Q.rules.map(x => [x, 'pop']), [Q.hot, 'buzz'], [Q.every, 'ding'],
  ...Q.kit.map(x => [x, 'pop']), [Q.wipe, 'whoosh'], [Q.shinyTip, 'sparkle'], [Q.push + .5, 'click'], [Q.together, 'tick'], [Q.count, 'tick'], [Q.count + .6, 'tick'],
  [Q.notIron, 'buzz'], [Q.flows, 'ding'], [Q.back, 'click'], [Q.volcano, 'sparkle'], [Q.snip + .35, 'click'],
  [T('try'), 'boing'], ...countdownSFX(), [T('ans1'), 'chime'], [Q.cold, 'buzz'], [Q.fresh + 1.2, 'sparkle'],
  [T('mistakes'), 'whoosh'], [Q.m1w, 'buzz'], [Q.m1r, 'ding'], [Q.m2w, 'buzz'], [Q.m2r, 'ding'], [T('recap'), 'whoosh'], [T('cta') + .1, 'chime']]);
boot(t => {
  background(t); header(t, 'HANDS-ON 4  ·  GENERAL SCIENCE', 'Soldering Basics', PARTS);
  stage(win(t, T('hook') - .2, T('mistakes') - .2, .4, .5));
  sceneHook(t); sceneRule(t); sceneSafety(t); sceneKit(t); sceneTin(t); sceneSteps(t); sceneTry(t);
  mistakesCard(t, [[T('m1'), Q.m1w, Q.m1r, 'Dripping solder off the iron', 'melting solder on the iron', 'heat the joint, it melts the solder'],
                   [T('m2'), Q.m2w, Q.m2r, 'Setting the iron on the table', 'hot iron left lying around', 'always back in its stand']]);
  recapCard(t, 'Recap: solder safely', [[Q.rc1, 'Adult · glasses · iron in its stand', 'never touch the tip (≈ 350 °C)', C.bad],
    [Q.rc2, 'Heat pad + leg, then feed solder', 'into the joint, not onto the iron', C.amp], [T('recap2'), 'Look for a shiny volcano', 'dull and lumpy = cold joint: reheat', C.good],
    [wt('recap2', /remember/i, 0, .6), 'No soldering at Circuit Lab', 'it\'s for projects at home', C.accent]]);
  ctaCard(t, 'Hands-On Lab 4 · General Science');
  captions(t);
}, T('feed') + 2);
