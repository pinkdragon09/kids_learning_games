/* Circuit Lab Shorts, narrated (v2). The drawing code below is copied from
   science-olympiad/circuit-lab/shorts/shorts.html, the captioned v1 Shorts.
   mountShort() times each scene to the narration in timeline.js instead of a
   fixed length: a scene runs from its first line's start to the next scene's,
   and its progress p is split at `bp` so each step lands on its own line.
   Frames are SVG drawn into the canvas, so renderAt returns a promise and
   frameJPEG waits for it. */
'use strict';

const C={bg:'#0f1b2d',panel:'#16263f',ink:'#f4f7fb',muted:'#9fb0c8',wire:'#c9d6e8',amber:'#ffc145',teal:'#4fd1c0',pink:'#ff7aa2',blue:'#6aa6f2',green:'#5cd68a',red:'#ff6b6b',off:'#33445e'};
const FONT='-apple-system,BlinkMacSystemFont,"Segoe UI",Helvetica,Arial,sans-serif';
const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x));
const ease=x=>{x=clamp(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2;};
const prog=(t,a,d)=>clamp((t-a)/d);
const esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
function T(x,y,s,o={}){const sz=o.size||48;const ff=o.mono?'ui-monospace,Menlo,monospace':FONT;return `<text x="${x}" y="${y}" font-family='${ff}' font-size="${sz}" font-weight="${o.w||700}" fill="${o.fill||C.ink}" text-anchor="${o.a||'middle'}" opacity="${o.op??1}">${esc(s)}</text>`;}
function R(x,y,w,h,o={}){return `<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${o.r??24}" fill="${o.fill||C.panel}" stroke="${o.stroke||'none'}" stroke-width="${o.sw||0}" opacity="${o.op??1}"/>`;}
function L(x1,y1,x2,y2,col=C.wire,w=10,op=1){return `<line x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}" stroke="${col}" stroke-width="${w}" stroke-linecap="round" opacity="${op}"/>`;}
function poly(pts,col=C.wire,w=10){return `<polyline points="${pts.map(p=>p.join(',')).join(' ')}" fill="none" stroke="${col}" stroke-width="${w}" stroke-linejoin="round" stroke-linecap="round"/>`;}
/* moving charge dots along a closed or open polyline */
function flow(pts,t,speed,col=C.amber,spacing=70,r=11){
  const seg=[];let tot=0;for(let i=0;i<pts.length-1;i++){const l=Math.hypot(pts[i+1][0]-pts[i][0],pts[i+1][1]-pts[i][1]);seg.push(l);tot+=l;}
  let out='';const off=((t*speed)%spacing+spacing)%spacing;
  for(let d=off;d<tot;d+=spacing){let k=0,acc=0;while(k<seg.length-1&&acc+seg[k]<d){acc+=seg[k];k++;}const f=(d-acc)/seg[k];
    const x=pts[k][0]+(pts[k+1][0]-pts[k][0])*f,y=pts[k][1]+(pts[k+1][1]-pts[k][1])*f;out+=`<circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="${r}" fill="${col}"/>`;}
  return out;
}
/* components drawn over a wire; each covers its wire gap with the background */
function resistorV(x,y,h,label,col=C.pink){const n=6,w=34;let d=`M ${x} ${y}`;for(let i=0;i<n;i++){const yy=y+h*(i+.5)/n;d+=` L ${x+(i%2?-w:w)} ${yy}`;}d+=` L ${x} ${y+h}`;
  return R(x-50,y-4,100,h+8,{fill:C.bg,r:0})+`<path d="${d}" fill="none" stroke="${col}" stroke-width="10" stroke-linejoin="round" stroke-linecap="round"/>`+(label?T(x+70,y+h/2+18,label,{size:54,a:'start',fill:col}):'');}
function resistorH(x,y,w,label,col=C.pink){const n=6,h=34;let d=`M ${x} ${y}`;for(let i=0;i<n;i++){const xx=x+w*(i+.5)/n;d+=` L ${xx} ${y+(i%2?-h:h)}`;}d+=` L ${x+w} ${y}`;
  return R(x-4,y-50,w+8,100,{fill:C.bg,r:0})+`<path d="${d}" fill="none" stroke="${col}" stroke-width="10" stroke-linejoin="round" stroke-linecap="round"/>`+(label?T(x+w/2,y-62,label,{size:54,fill:col}):'');}
function batteryV(x,y,label){return R(x-70,y-40,140,80,{fill:C.bg,r:0})+L(x-60,y-18,x+60,y-18,C.ink,10)+L(x-32,y+18,x+32,y+18,C.ink,14)+T(x+90,y-6,'+',{size:54,a:'start',fill:C.amber})+(label?T(x-90,y+18,label,{size:54,a:'end',fill:C.amber}):'');}
function bulb(x,y,glow){const g=clamp(glow);return `<circle cx="${x}" cy="${y}" r="${110+60*g}" fill="${C.amber}" opacity="${0.18*g}"/><circle cx="${x}" cy="${y}" r="70" fill="${g>0.02?C.amber:C.off}" opacity="${0.35+0.65*g}" stroke="${C.ink}" stroke-width="6"/><path d="M ${x-26} ${y+10} q 13 -30 26 0 q 13 30 26 0" fill="none" stroke="${C.bg}" stroke-width="6"/>`;}
function lamp(x,y,on,r=58){return `<circle cx="${x}" cy="${y}" r="${r+26}" fill="${C.amber}" opacity="${on?0.25:0}"/><circle cx="${x}" cy="${y}" r="${r}" fill="${on?C.amber:C.off}" stroke="${C.ink}" stroke-width="5"/>`;}
function bit(x,y,v,label,w=120){return R(x-w/2,y-w/2,w,w,{fill:v?C.teal:C.off,r:20})+T(x,y+24,v?'1':'0',{size:72,fill:v?C.bg:C.muted})+(label!==undefined?T(x,y-w/2-22,label,{size:40,fill:C.muted,w:600}):'');}
function caption(lines,op=1,y=1420){let s='';lines.forEach((l,i)=>s+=T(540,y+i*86,l,{size:64,w:700,op}));return s;}
function header(tag,title,op=1){return T(80,150,tag,{size:38,a:'start',fill:C.teal,w:700,op})+T(80,250,title,{size:86,a:'start',w:800,op});}
function card(x,y,w,h,inner,op=1){return `<g opacity="${op}">${R(x,y,w,h)}${inner}</g>`;}
function eqLine(y,text,op=1,col=C.ink,size=76){return T(540,y,text,{size,fill:col,op,w:800});}

/* ========== SHORTS ========== */
const SHORTS={};
const END=(n)=>({d:4,draw:(p,t)=>`${T(540,780,'Practice more, free:',{size:60,fill:C.muted,w:600})}${T(540,880,'Logic Lab & Circuit Lab games',{size:66})}${T(540,980,'pinkdragon09.github.io/',{size:56,fill:C.teal})}${T(540,1050,'kids_learning_games',{size:56,fill:C.teal})}${T(540,1250,`Circuit Lab short ${n} of 5`,{size:44,fill:C.muted,w:600})}`});

/* 1 · Ohm's law */
{
  const loop=[[240,520],[840,520],[840,1080],[240,1080],[240,520]];
  const circ=(t,R0,I,showI)=>poly(loop)+flow(loop,t,60*I)+batteryV(240,800,'9 V')+resistorV(840,700,200,R0+' Ω')+(showI?T(540,640,`I = ${I} A`,{size:70,fill:C.amber}):'');
  SHORTS.ohm={title:"Ohm's law",scenes:[
    {d:3.5,draw:(p,t)=>header('CIRCUIT LAB · 1',"Ohm’s law")+T(540,900,'V = I × R',{size:180,w:800,fill:C.amber,op:ease(p*2)})+caption(['The one equation you','will use all season.'],ease(p*3-1))},
    {d:8,draw:(p,t)=>header('CIRCUIT LAB · 1',"Ohm’s law")+circ(t,3,3,false)+caption(p<.5?['Voltage (V) pushes charge.','Measured in volts.']:['Resistance (R) resists it.','Current (I) is the flow, in amps.'])},
    {d:9,draw:(p,t)=>{const tri=`<path d="M 540 520 L 860 1060 L 220 1060 Z" fill="${C.panel}" stroke="${C.wire}" stroke-width="8"/>`+L(330,830,750,830,C.wire,8)+L(540,830,540,1060,C.wire,8);
      const k=Math.min(2,Math.floor(p*3)),hide=['V','I','R'][k];
      const lab=(s,x,y)=>T(x,y,s,{size:130,w:800,fill:s===hide?C.off:C.amber});
      return header('CIRCUIT LAB · 1','The triangle trick')+tri+lab('V',540,780)+lab('I',430,1000)+lab('R',650,1000)+caption([`Cover ${hide}:`,['V = I × R','I = V ÷ R','R = V ÷ I'][k]]);}},
    {d:9,draw:(p,t)=>header('CIRCUIT LAB · 1','Try it')+circ(t,3,3,p>.55)+caption(p<.3?['9 V battery, 3 Ω resistor.','What is the current?']:p<.55?['I = V ÷ R','= 9 ÷ 3']:['I = 3 A'])},
    {d:7,draw:(p,t)=>header('CIRCUIT LAB · 1','Double the resistance')+circ(t,6,1.5,true)+caption(['6 Ω → I = 9 ÷ 6 = 1.5 A','Twice the R, half the current.'])},
    END(1)]};
}
/* 2 · Series vs parallel */
{
  const ser=[[200,560],[880,560],[880,1080],[200,1080],[200,560]];
  const parA=[[200,560],[880,560],[880,1080],[200,1080],[200,560]],parB=[[540,560],[540,1080]];
  SHORTS.series={title:'Series vs parallel',scenes:[
    {d:3.5,draw:(p,t)=>header('CIRCUIT LAB · 2','Series vs parallel')+T(540,820,'One path?',{size:110,fill:C.pink,op:ease(p*2)})+T(540,960,'or two?',{size:110,fill:C.teal,op:ease(p*2-.6)})+caption(['How to find the total','resistance, fast.'],ease(p*3-1.2))},
    {d:9,draw:(p,t)=>header('CIRCUIT LAB · 2','Series: one path')+poly(ser)+flow(ser,t,60)+batteryV(200,820,'9 V')+resistorH(380,560,180,'6 Ω')+resistorV(880,740,180,'3 Ω')+(p>.45?T(560,980,'I = 9 ÷ 9 = 1 A',{size:60,fill:C.amber}):'')+caption(p<.45?['Resistances simply add:','R = 6 + 3 = 9 Ω']:['Same current through','every part: 1 A.'])},
    {d:11,draw:(p,t)=>header('CIRCUIT LAB · 2','Parallel: two paths')+poly(parA)+poly(parB)+flow([[200,1080],[200,560],[540,560]],t,135)+flow([[540,560],[540,1080]],t,45,C.amber)+flow([[540,560],[880,560],[880,1080]],t,90)+flow([[880,1080],[540,1080]],t,90)+flow([[540,1080],[200,1080]],t,135)+batteryV(200,820,'9 V')+resistorV(540,730,180,'6 Ω')+resistorV(880,730,180,'3 Ω')
      +(p>.55?T(600,1000,'1.5 A',{size:50,a:'start',fill:C.amber})+T(940,1000,'3 A',{size:50,a:'start',fill:C.amber}):'')
      +caption(p<.3?['Each branch gets the','full 9 V.']:p<.55?['1/R = 1/6 + 1/3 = 1/2','so R = 2 Ω']:['Total I = 9 ÷ 2 = 4.5 A','= 1.5 A + 3 A'])},
    {d:7,draw:(p,t)=>header('CIRCUIT LAB · 2','Shortcut for two')+eqLine(720,'R = (R₁ × R₂) ÷ (R₁ + R₂)',ease(p*2),C.ink,70)+eqLine(860,'= (6 × 3) ÷ (6 + 3) = 2 Ω',ease(p*2-.5),C.amber,70)+caption(['Parallel total is always','less than the smallest branch.'],ease(p*2-1))},
    END(2)]};
}
/* 3 · Power */
{
  const loop=[[240,560],[840,560],[840,1080],[240,1080],[240,560]];
  SHORTS.power={title:'Electric power',scenes:[
    {d:3.5,draw:(p,t)=>header('CIRCUIT LAB · 3','Electric power')+T(540,880,'P = I × V',{size:170,w:800,fill:C.amber,op:ease(p*2)})+caption(['How fast energy is used.','Measured in watts (W).'],ease(p*3-1))},
    {d:9,draw:(p,t)=>{const g=ease(p*1.5);return header('CIRCUIT LAB · 3','A 12 V lamp')+poly(loop)+flow(loop,t,120)+batteryV(240,820,'12 V')+R(700,700,280,240,{fill:C.bg,r:0})+bulb(840,820,g)+T(780,1030,'I = 2 A',{size:56,a:'end',fill:C.amber})+caption(p<.5?['12 V and 2 A.','How much power?']:['P = I × V = 2 × 12','= 24 W']);}},
    {d:9,draw:(p,t)=>header('CIRCUIT LAB · 3','Three ways to write it')+eqLine(660,'P = I × V',ease(p*3),C.amber,96)+eqLine(820,'P = I² × R',ease(p*3-.7),C.teal,96)+eqLine(980,'P = V² ÷ R',ease(p*3-1.4),C.pink,96)+caption(['Swap in V = I × R','to pick the easy one.'],ease(p*3-2))},
    {d:9,draw:(p,t)=>header('CIRCUIT LAB · 3','Try it')+R(140,560,800,520)+eqLine(680,'8 V across a 4 Ω resistor',1,C.ink,60)+eqLine(820,'P = V² ÷ R = 64 ÷ 4',ease(p*3-.3),C.pink,70)+eqLine(940,'= 16 W',ease(p*3-.9),C.amber,96)+eqLine(1050,'Check: I = 2 A, I²R = 4 × 4 = 16 ✓',ease(p*3-1.6),C.muted,46)+caption(['1 watt = 1 joule','every second.'],ease(p*3-2))},
    {d:6,draw:(p,t)=>header('CIRCUIT LAB · 3','Energy = power × time')+eqLine(760,'E = P × t',ease(p*2),C.amber,120)+eqLine(920,'24 W × 60 s = 1,440 J',ease(p*2-.6),C.ink,70)+caption(['Watch the units:','seconds give joules.'],ease(p*2-1))},
    END(3)]};
}
/* 4 · Logic gates */
{
  const gateRows=(name,fn,p)=>{const rows=[[0,0],[0,1],[1,0],[1,1]],shown=Math.min(4,Math.floor(p*5));let s='';
    s+=T(330,640,'A',{size:56,fill:C.muted})+T(470,640,'B',{size:56,fill:C.muted})+T(700,640,name,{size:56,fill:C.amber});
    rows.forEach(([a,b],i)=>{if(i>=shown)return;const y=740+i*130,o=fn(a,b);s+=bit(330,y,a)+bit(470,y,b)+lamp(700,y,o,46)+T(820,y+20,o?'ON':'off',{size:48,a:'start',fill:o?C.amber:C.muted});});
    return s;};
  const G=(name,fn,cap)=>({d:7,draw:(p,t)=>header('CIRCUIT LAB · 4',name+' gate')+gateRows(name,fn,p)+caption(cap)});
  SHORTS.gates={title:'Logic gates',scenes:[
    {d:3.5,draw:(p,t)=>header('CIRCUIT LAB · 4','Logic gates')+T(540,860,'1 = ON   0 = OFF',{size:96,fill:C.teal,op:ease(p*2)})+caption(['Four gates, four','truth tables.'],ease(p*3-1))},
    G('AND',(a,b)=>a&b,['ON only when','A AND B are both 1.']),
    G('OR',(a,b)=>a|b,['ON when A OR B','(or both) is 1.']),
    {d:6,draw:(p,t)=>{const a=p<.5?0:1;return header('CIRCUIT LAB · 4','NOT gate')+bit(360,880,a,'A',160)+`<path d="M 520 780 L 520 980 L 690 880 Z" fill="none" stroke="${C.ink}" stroke-width="8"/><circle cx="712" cy="880" r="20" fill="none" stroke="${C.ink}" stroke-width="8"/>`+lamp(860,880,!a,60)+caption(['NOT flips the input:',a?'1 in → 0 out':'0 in → 1 out']);}},
    G('NAND',(a,b)=>a&b?0:1,['NOT-AND: off only for 1,1.','Any circuit can be built from NANDs.']),
    END(4)]};
}
/* 5 · Binary */
{
  const vals=[8,4,2,1];
  const row=(n,y,lit=true)=>vals.map((v,i)=>bit(240+i*200,y,(n>>(3-i))&1,lit?String(v):undefined,150)).join('');
  SHORTS.binary={title:'Binary',scenes:[
    {d:3.5,draw:(p,t)=>header('CIRCUIT LAB · 5','Binary numbers')+T(540,880,'1101 = ?',{size:160,fill:C.amber,op:ease(p*2)})+caption(['Computers count with','only 0 and 1.'],ease(p*3-1))},
    {d:9,draw:(p,t)=>{const n=Math.min(7,Math.floor(p*8));return header('CIRCUIT LAB · 5','Place values double')+row(n,820)+T(540,1100,`= ${n}`,{size:120,fill:C.amber})+caption(['Each place is worth twice','the one to its right.']);}},
    {d:8,draw:(p,t)=>header('CIRCUIT LAB · 5','Read 1101')+row(13,820)+eqLine(1060,'8 + 4 + 0 + 1',ease(p*2.5),C.ink,90)+eqLine(1190,'= 13',ease(p*2.5-1),C.amber,110)+caption(['Add the place values','under each 1.'],ease(p*2.5-1.4))},
    {d:12,draw:(p,t)=>{const k=Math.min(4,Math.floor(p*5));const top=[0,1,0,1],bot=[0,0,1,1],res=[1,0,0,0],carry=[0,1,1,1];
      let s=header('CIRCUIT LAB · 5','Add 5 + 3');
      for(let i=0;i<4;i++){const x=300+i*160;s+=T(x,700,top[i],{size:110,mono:true})+T(x,840,bot[i],{size:110,mono:true});
        const col=3-i;if(col<k&&carry[i]&&i>0)s+=T(x-160,600,'1',{size:56,fill:C.pink});if(col<k)s+=T(x,1010,res[i],{size:110,fill:C.amber,mono:true});}
      s+=T(140,840,'+',{size:110})+L(200,880,880,880,C.wire,8);
      const steps=['Right to left, like normal.','1 + 1 = 10: write 0, carry 1','0 + 1 + 1 = 10: write 0, carry 1','1 + 0 + 1 = 10: write 0, carry 1','0 + 0 + 1 = 1 → 1000 = 8 ✓'];
      return s+caption([steps[k]],1,1420);}},
    END(5)]};
}


/* ========== narrated player ========== */
function mountShort(id, plan, cues = []) {
  const TL = window.TIMELINE, short = SHORTS[id], LN = Object.fromEntries(TL.lines.map(l => [l.id, l]));
  if (plan.length !== short.scenes.length) throw new Error(`${id}: plan has ${plan.length} scenes, short has ${short.scenes.length}`);
  const S = plan.map((pl, i) => ({ ...pl, sc: short.scenes[i], bp: [0, ...(pl.bp || []), 1] }));
  S.forEach((s, i) => { s.start = i ? LN[s.lines[0]].start - 0.25 : 0; });
  S.forEach((s, i) => { s.end = i < S.length - 1 ? S[i + 1].start : TL.duration; });
  const cv = document.getElementById('c'), ctx = cv.getContext('2d');
  let last = Promise.resolve();
  function frameSVG(t) {
    const i = Math.max(0, S.findLastIndex(s => t >= s.start)), s = S[i], lt = t - s.start;
    // which line of the scene we are in, and how far through it
    let j = 0; s.lines.forEach((l, k) => { if (k && t >= LN[l].start - 0.1) j = k; });
    const a = j ? LN[s.lines[j]].start - 0.1 : s.start, b = j < s.lines.length - 1 ? LN[s.lines[j + 1]].start - 0.1 : s.end;
    const p = s.bp[j] + (s.bp[j + 1] - s.bp[j]) * clamp((t - a) / Math.max(0.01, b - a));
    const lastScene = i === S.length - 1;
    const fade = clamp(lt / 0.35) * (lastScene ? 1 : clamp((s.end - t) / 0.25));
    const bar = `<rect x="0" y="1908" width="${(1080 * clamp(t / TL.duration)).toFixed(1)}" height="12" fill="${C.teal}"/>`;
    return `<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920" viewBox="0 0 1080 1920"><rect width="1080" height="1920" fill="${C.bg}"/><g opacity="${fade.toFixed(3)}">${s.sc.draw(p, lt)}</g>${bar}</svg>`;
  }
  function renderAt(t) {
    const svg = frameSVG(t);
    last = new Promise((res, rej) => {
      const img = new Image();
      img.onload = () => { ctx.drawImage(img, 0, 0); res(); };
      img.onerror = rej;
      img.src = 'data:image/svg+xml;charset=utf-8,' + encodeURIComponent(svg);
    });
    return last;
  }
  // sound: a whoosh on each new scene, plus [lineId, kind, wordRegex?] cues
  const wt = (l, re) => { const w = re && LN[l].words.find(w => re.test(w.w)); return w ? w.t : LN[l].start; };
  window.SFX = [...S.slice(1).map(s => ({ t: s.start + 0.1, kind: 'whoosh' })),
                ...cues.map(([l, kind, re]) => ({ t: wt(l, re), kind }))]
    .map(e => ({ t: +e.t.toFixed(3), kind: e.kind })).sort((x, y) => x.t - y.t);
  window.renderAt = renderAt;
  window.frameJPEG = q => last.then(() => cv.toDataURL('image/jpeg', q || .92));
  const params = new URLSearchParams(location.search);
  if (params.has('render')) { document.body.classList.add('render'); return; }
  const voice = document.getElementById('voice');
  renderAt(params.has('t') ? +params.get('t') : 3);
  document.getElementById('play').onclick = () => {
    document.body.classList.add('playing'); voice.currentTime = 0; voice.play().catch(() => {});
    const start = performance.now();
    (function loop() {
      const t = voice.paused || !isFinite(voice.duration) ? (performance.now() - start) / 1000 : voice.currentTime;
      renderAt(Math.min(t, TL.duration));
      if (t < TL.duration) requestAnimationFrame(loop); else document.body.classList.remove('playing');
    })();
  };
}
window.mountShort = mountShort;
