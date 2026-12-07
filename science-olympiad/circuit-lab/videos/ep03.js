/* Episode 3 visuals: Current, Voltage, Resistance & Power.
   Each draw(step, p, st, t): step = sentence index in the scene,
   p = progress through that sentence (0..1), st = seconds since scene start,
   t = video time (for continuous motion such as flowing charge). */
VISUALS.ep03={
  title:(step,p,st,t)=>{
    let s=T(960,400,'Current, Voltage,',{size:112,w:800,op:ease(st/1.2)})+T(960,530,'Resistance & Power',{size:112,w:800,fill:C.amber,op:ease((st-.4)/1.2)});
    const chips=[['I','amps (A)',C.amber],['V','volts (V)',C.teal],['R','ohms (Ω)',C.pink],['P','watts (W)',C.purple]];
    chips.forEach(([l,u,c],i)=>{const op=step<1?0:ease(p*4-i*.6);s+=chip(150+i*420,680,380,170,l,u,c,op);});
    return s;},

  current:(step,p,st,t)=>{
    const loop=[[160,300],[860,300],[860,900],[160,900],[160,300]];
    let s=poly(loop)+flow(loop,t,150)+batteryV(160,600,'')+resistorV(860,500,200,'');
    s+=`<line x1="510" y1="250" x2="510" y2="350" stroke="${C.teal}" stroke-width="6" stroke-dasharray="12 10"/>`+T(510,230,'checkpoint',{size:34,fill:C.teal});
    s+=T(510,980,'Count the charges passing the checkpoint each second',{size:32,fill:C.muted,w:500});
    s+=`<g opacity="${show(step,1,p)}">${R(1020,290,800,300)}${T(1420,420,'I = Q ÷ t',{size:96,fill:C.amber})}${T(1420,520,'1 A = 1 coulomb per second',{size:40,fill:C.muted,w:600})}</g>`;
    s+=`<g opacity="${show(step,2,p)}">${R(1020,630,800,270,{fill:C.panel2,stroke:C.teal,sw:3})}${T(1420,720,'Q = 6 C   t = 3 s',{size:52})}${T(1420,830,'I = 6 ÷ 3 = 2 A',{size:68,fill:C.amber})}</g>`;
    return s;},

  voltage:(step,p,st,t)=>{
    /* energy "lift": the battery raises each charge's energy, the resistor lets it down */
    let s=R(200,280,140,620,{fill:C.panel2})+T(270,950,'battery',{size:36,fill:C.muted,w:600});
    s+=flow([[270,880],[270,300]],t,120,C.amber,70,12)+poly([[270,300],[700,300]],C.wire,8)+flow([[270,300],[700,300]],t,120,C.amber,70,12);
    let ramp='M 700 300';for(let i=0;i<8;i++)ramp+=` L ${i%2?700:760} ${300+(i+1)*72}`;
    s+=`<path d="${ramp}" fill="none" stroke="${C.pink}" stroke-width="9" stroke-linejoin="round"/>`+T(800,610,'resistor',{size:36,a:'start',fill:C.pink});
    s+=poly([[700,880],[270,880]],C.wire,8)+flow([[700,880],[270,880]],t,120,C.amber,70,12);
    s+=arrow(130,880,130,320,C.teal,6)+T(130,280,'more energy',{size:32,fill:C.teal});
    s+=`<g opacity="${show(step,0,p)}">${T(1400,380,'Voltage = energy per charge',{size:52})}${T(1400,450,'the “push” from the battery',{size:38,fill:C.muted,w:500})}</g>`;
    s+=`<g opacity="${show(step,1,p)}">${R(1000,540,800,330)}${T(1400,670,'V = E ÷ Q',{size:96,fill:C.teal})}${T(1400,760,'1 V = 1 joule per coulomb',{size:42,fill:C.muted,w:600})}${T(1400,830,'9 V battery → 9 J for every coulomb',{size:38,fill:C.amber,w:600})}</g>`;
    return s;},

  resistance:(step,p,st,t)=>{
    let s='';
    if(step===0){
      const A=[[200,330],[660,330],[660,830],[200,830],[200,330]],B=[[1160,330],[1620,330],[1620,830],[1160,830],[1160,330]];
      s+=poly(A)+flow(A,t,160)+batteryV(200,580,'6 V')+resistorV(660,480,200,'10 Ω');
      s+=poly(B)+flow(B,t,40)+batteryV(1160,580,'6 V')+resistorV(1620,480,200,'40 Ω');
      s+=T(430,930,'small R → big current',{size:44,fill:C.amber,op:ease(p*3)})+T(1390,930,'big R → small current',{size:44,fill:C.pink,op:ease(p*3-.5)});
      s+=T(960,1010,'Resistance is measured in ohms (Ω)',{size:38,fill:C.muted,w:600,op:ease(p*3-1)});
    } else {
      const op1=ease(p*3),op2=ease(p*3-.8);
      s+=`<g opacity="${op1}">${T(500,330,'Long, thin wire',{size:50,fill:C.pink})}<path d="M 180 440 C 300 380 420 500 540 440 S 780 380 820 440" fill="none" stroke="${C.wire}" stroke-width="6"/>${T(500,560,'MORE resistance',{size:46})}</g>`;
      s+=`<g opacity="${op2}">${T(1420,330,'Short, thick wire',{size:50,fill:C.teal})}${R(1220,410,400,60,{fill:C.wire,r:30})}${T(1420,560,'LESS resistance',{size:46})}</g>`;
      s+=`<g opacity="${ease(p*3-1.6)}">${R(300,680,1320,240)}${T(960,780,'Like drinking through a straw:',{size:46,fill:C.muted,w:600})}${T(960,860,'a long, skinny straw is harder than a short, wide one.',{size:44})}</g>`;
    }
    return s;},

  ohm:(step,p,st,t)=>{
    const hide=step===1?'I':step===2?'R':'';
    const tri=`<path d="M 520 300 L 860 880 L 180 880 Z" fill="${C.panel}" stroke="${C.wire}" stroke-width="7"/>`+L(298,640,742,640,C.wire,7)+L(520,640,520,880,C.wire,7);
    const lab=(k,x,y,col)=>T(x,y,k,{size:140,w:800,fill:k===hide?C.off:col});
    let s=tri+lab('V',520,580,C.teal)+lab('I',405,830,C.amber)+lab('R',638,830,C.pink);
    s+=`<g opacity="${show(step,0,p)}">${T(1380,400,'V = I × R',{size:110,fill:C.teal})}${T(1380,470,'voltage = current × resistance',{size:38,fill:C.muted,w:600})}</g>`;
    s+=`<g opacity="${show(step,1,p)}">${R(1000,560,760,140,{fill:step===1?C.panel2:C.panel,stroke:step===1?C.amber:'none',sw:3})}${T(1380,655,'Cover I:  I = V ÷ R',{size:60,fill:C.amber})}</g>`;
    s+=`<g opacity="${show(step,2,p)}">${R(1000,730,760,140,{fill:C.panel2,stroke:C.pink,sw:3})}${T(1380,825,'Cover R:  R = V ÷ I',{size:60,fill:C.pink})}</g>`;
    return s;},

  problem1:(step,p,st,t)=>{
    const loop=[[170,330],[680,330],[680,880],[170,880],[170,330]],solved=step>=3;
    let s=poly(loop)+flow(loop,t,solved?70:0)+batteryV(170,605,'9 V')+resistorV(680,505,200,'450 Ω');
    s+=T(425,620,solved?(step>=4?'I = 20 mA':'I = 0.02 A'):'I = ?',{size:66,fill:C.amber});
    s+=R(940,250,880,150,{fill:C.panel})+T(1380,315,'9 V battery + 450 Ω resistor.',{size:42})+T(1380,370,'What is the current?',{size:42,fill:C.amber});
    const items=[['Write what you know','V = 9 V,  R = 450 Ω'],['Pick the formula','I = V ÷ R'],['Plug in','I = 9 ÷ 450 = 0.02 A',C.amber],['Convert the unit','0.02 A × 1000 = 20 mA',C.teal]];
    if(step>=1)s+=steps(940,430,items,step-1,p,{w:880});
    return s;},

  power:(step,p,st,t)=>{
    const g=.55+.45*Math.sin(t*2.2)*.3+.3;
    let s=`<circle cx="450" cy="560" r="${190+30*g}" fill="${C.amber}" opacity="${.14*g}"/><circle cx="450" cy="560" r="130" fill="${C.amber}" stroke="${C.ink}" stroke-width="8"/><path d="M 400 575 q 25 -55 50 0 q 25 55 50 0" fill="none" stroke="${C.bg}" stroke-width="8"/>${R(400,690,100,70,{fill:C.wire,r:10})}`;
    s+=`<g opacity="${show(step,0,p)}">${T(1340,340,'Power = how fast energy is used',{size:50})}${T(1340,410,'1 watt (W) = 1 joule per second',{size:42,fill:C.muted,w:600})}</g>`;
    const f=[['P = I × V',C.amber],['P = I² × R',C.teal],['P = V² ÷ R',C.pink]];
    f.forEach(([e,c],i)=>{const op=step<1?0:ease(p*4-i*.9);s+=`<g opacity="${op}">${R(960,500+i*165,760,135,{fill:i?C.panel:C.panel2})}${T(1340,592+i*165,e,{size:76,fill:c})}</g>`;});
    return s;},

  problem2:(step,p,st,t)=>{
    const heat=step>=2?1:0;
    let s=R(150,250,700,640,{fill:C.panel});
    s+=resistorH(250,560,500,'450 Ω');
    for(let i=0;i<5;i++){const x=300+i*100,y0=470-((t*40+i*30)%90);s+=`<path d="M ${x} ${y0} q 14 -20 0 -40 q -14 -20 0 -40" fill="none" stroke="${C.red}" stroke-width="5" opacity="${heat*.7}"/>`;}
    s+=T(500,760,'9 V across it, 20 mA through it',{size:38,fill:C.muted,w:600});
    s+=T(500,850,step>=2?'P = 0.18 W':'P = ?',{size:64,fill:C.amber});
    const items=[['Convert first','20 mA = 0.02 A'],['Use P = I × V','0.02 × 9 = 0.18 W',C.amber],['Check: P = V² ÷ R','81 ÷ 450 = 0.18 W  ✓',C.teal]];
    s+=R(940,250,880,130)+T(1380,330,'How much power does the resistor use?',{size:40});
    if(step>=1)s+=steps(940,410,items,step-1,p,{w:880,gap:140});
    return s;},

  energy:(step,p,st,t)=>{
    const sweep=clamp(p*1.15),a=sweep*2*Math.PI,x=480+200*Math.sin(a),y=560-200*Math.cos(a);
    let s=`<circle cx="480" cy="560" r="220" fill="${C.panel}" stroke="${C.wire}" stroke-width="8"/><path d="M 480 560 L 480 360 A 200 200 0 ${sweep>.5?1:0} 1 ${x.toFixed(1)} ${y.toFixed(1)} Z" fill="${C.teal}" opacity=".35"/>${L(480,560,x,y,C.teal,8)}${T(480,850,Math.round(sweep*60)+' s',{size:60,fill:C.teal})}`;
    s+=T(1340,380,'E = P × t',{size:110,fill:C.amber,op:ease(p*4)});
    s+=T(1340,520,'0.18 W × 60 s',{size:64,op:ease(p*3-.8)});
    s+=T(1340,640,'= 10.8 J',{size:92,fill:C.teal,op:ease(p*2.2-1.4)});
    s+=T(1340,760,'watts × seconds = joules',{size:40,fill:C.muted,w:600,op:ease(p*2.2-1.6)});
    return s;},

  problem3:(step,p,st,t)=>{
    const loop=[[170,330],[680,330],[680,880],[170,880],[170,330]],lit=step>=3?1:.35;
    let s=poly(loop)+flow(loop,t,step>=1?90:0)+batteryV(170,605,'6 V');
    s+=R(600,500,160,210,{fill:C.bg,r:0})+`<circle cx="680" cy="605" r="${130+30*lit}" fill="${C.amber}" opacity="${.16*lit}"/><circle cx="680" cy="605" r="78" fill="${C.amber}" opacity="${.4+.6*lit}" stroke="${C.ink}" stroke-width="7"/><path d="M 650 618 q 15 -34 30 0 q 15 34 30 0" fill="none" stroke="${C.bg}" stroke-width="6"/>`;
    s+=T(385,560,'I = 0.5 A',{size:56,fill:C.amber,op:show(step,1,p)});
    s+=T(385,660,'R = 12 Ω',{size:56,fill:C.pink,op:show(step,2,p)});
    s+=T(385,760,'P = 3 W',{size:56,fill:C.teal,op:show(step,3,p)});
    s+=R(940,250,880,150)+T(1380,315,'Bulb draws 0.5 A from a 6 V battery.',{size:40})+T(1380,370,'Find R and P.',{size:42,fill:C.amber});
    const items=[['Write what you know','V = 6 V,  I = 0.5 A'],['Resistance: R = V ÷ I','6 ÷ 0.5 = 12 Ω',C.pink],['Power: P = I × V','0.5 × 6 = 3 W',C.teal],['Check: P = I² × R','0.25 × 12 = 3 W  ✓',C.green]];
    if(step>=1)s+=steps(940,430,items,step-1,p,{w:880,gap:140});
    return s;},

  quiz:(step,p,st,t)=>{
    const q=[['Current','I','amps (A)',C.amber],['Voltage','V','volts (V)',C.teal],['Resistance','R','ohms (Ω)',C.pink],['Power','P','watts (W)',C.purple]];
    let s='';
    q.forEach(([n,sym,u,c],i)=>{const x=150+(i%2)*840,y=260+Math.floor(i/2)*330,rev=step>=1+Math.floor(i/2);const op=rev&&step===1+Math.floor(i/2)?ease(p*2.5):rev?1:0;
      s+=R(x,y,780,280,{fill:C.panel,stroke:rev?c:'none',sw:rev?4:0})+T(x+60,y+110,n,{size:60,a:'start'})+T(x+700,y+110,sym,{size:80,a:'end',fill:c});
      s+=T(x+60,y+215,'unit: ?',{size:52,a:'start',fill:C.muted,op:1-op})+T(x+60,y+215,'unit: '+u,{size:52,a:'start',fill:c,op});});
    if(step===0){const pulse=.6+.4*Math.sin(st*4);s+=`<g opacity="${pulse}">${R(840,940,240,90,{fill:C.teal,r:45})}${T(960,1000,'❚❚ Pause',{size:40,fill:C.bg})}</g>`;}
    return s;},

  recap:(step,p,st,t)=>{
    const rows=[['Current','I','amps (A)','I = Q ÷ t',C.amber],['Voltage','V','volts (V)','V = I × R',C.teal],['Resistance','R','ohms (Ω)','R = V ÷ I',C.pink],['Power','P','watts (W)','P = I × V',C.purple]];
    let s='';
    rows.forEach(([n,sym,u,f,c],i)=>{const op=step>0?1:ease(p*5-i*.8);s+=`<g opacity="${op}">${R(150,240+i*120,1000,100,{fill:C.panel})}${T(200,305+i*120,n,{size:44,a:'start'})}${T(560,305+i*120,sym,{size:52,fill:c})}${T(700,305+i*120,u,{size:40,a:'start',fill:C.muted,w:600})}${T(1110,305+i*120,f,{size:40,a:'end',fill:c})}</g>`;});
    const tips=['Always write units','Change mA to A before calculating','Check your answer a second way'];
    tips.forEach((tp,i)=>{const op=step<1?0:ease(p*4-i*.9);s+=`<g opacity="${op}">${R(1220,240+i*160,580,130,{fill:C.panel2})}${T(1270,320+i*160,'✓',{size:54,a:'start',fill:C.green})}${T(1340,318+i*160,tp,{size:34,a:'start'})}</g>`;});
    s+=T(960,960,'Next: Episode 4 · Series & parallel circuits',{size:44,fill:C.teal,op:step<1?0:ease(p*2-1)});
    return s;}
};
