"""Thumbnails (1280x720 JPG) for the why-NN videos, drawn with each video's own characters.
usage: why_thumbs.py [video...]  -> videos/thumbnails/<video>.jpg (all, or only the named ones). One picture, few words, no answer, bottom-right corner clear for the duration label."""
import base64, io, pathlib, sys
from PIL import Image
from playwright.sync_api import sync_playwright
R = pathlib.Path(__file__).resolve().parent.parent
TH = {
"why-01-long-division": """bg('#4c3bb0','#8a63f0'); glow(1240,560,700,'#ffe066',.5); txt('WHY “bring down”?',960,150,170,WHITE,{w:900});
 box(60,250,800,800,60,'#fffdf7'); ldiv(1e6,400,600,'3','72',[['2',0,-1.15,0,'#1d8a4c'],['1',0,1.2,0,'#d9480f']],[],190); at(0,0,1,()=>{}); arrow([590,730],[590,980],1,26,'#ff3f93',70);
 bill(10,1130,560,2.3,-.12); for(let i=0;i<2;i++) bill(1,1010+i*250,830+i*20,1.6,.1-i*.15); at(1560,1070,1.9,()=>kid(0,0,1,2,{...KIDS[1],mood:'wow',look:-1,arms:[2.3,.4]}));""",
"why-02-adding-fractions": """bg('#3b2a6b','#7a55d0'); frac(1,3,270,330,290,WHITE); txt('+',560,330,240,WHITE,{w:900}); frac(2,5,850,330,290,WHITE); txt('=',1140,330,240,WHITE,{w:900}); frac(3,8,1440,330,290,'#ffd43b');
 line([[1250,600],[1640,70]],34,'#ff3b3b'); line([[1250,70],[1640,600]],34,'#ff3b3b'); choco(960,850,1.35,2,'wow'); txt('NOPE!',430,860,200,'#ff8fa8',{w:900});""",
"why-03-dividing-fractions": """bg('#5a1846','#c23a6e'); txt('÷',260,400,300,WHITE,{w:900}); frac(2,3,590,400,300,'#ffd43b'); txt('×',1010,400,300,WHITE,{w:900}); frac(3,2,1340,400,300,'#ffd43b');
 curve([[600,110],[800,20],[1130,20],[1300,95]],22,'#8ce99a'); arrow([1250,60],[1330,125],1,22,'#8ce99a',60); txt('WHY flip?',600,900,200,WHITE,{w:900}); pop1(1390,850,1.3,2,'think');""",
"why-04-photosynthesis": """bg('#8fd8ff','#e6f8e6'); ground(900); tree(1330,920,1.5,2,{mood:'wow'}); txt('Made of',500,200,200,INK,{w:900}); txt('WHAT?!',510,410,220,'#d9480f',{w:900}); sprout(420,900,1.6,2,'think');""",
"why-05-water-cycle": """bg('#ffd8a8','#fff0d6'); sun(1720,160,100,2); ctx.fillStyle='#a9cf7a'; ctx.fillRect(0,820,W,300); ell(560,960,560,100,WB,WD,8); dino(1290,930,1.45,2); drop(420,800,1.25,2,'wow',{look:1}); txt('Dinosaurs drank',800,130,150,INK,{w:900}); txt('YOUR water?!',720,310,170,'#d9480f',{w:900});""",
"why-06-mitosis": """bg('#1a2356','#4a4cc0'); cell(1250,560,1.0,2,4.02); txt('1 → 2',340,330,190,'#ffd43b',{w:900}); txt('HOW?',330,620,200,WHITE,{w:900});""",
"why-07-moon-phases": """SP(); glow(1330,520,760,'#fff3c4',.35); moon(1330,520,430,.22); txt('It’s NOT',480,230,190,WHITE,{w:900}); txt('a shadow!',500,420,165,'#ffd43b',{w:900}); kid(420,1070,1.35,2,{...KIDS[1],mood:'wow',look:1,lookY:-1,arms:[.35,2.2]});""",
"why-08-main-idea": """TT=2; SEA(); txt('It’s NOT “octopus”',960,150,180,WHITE,{w:900}); card(580,600,1000,600); for(let i=0;i<5;i++) box(140,375+i*100,[820,760,860,700,480][i],46,23,i==0?'#ffd43b':'#d5cbb5'); tag('main idea = ?',580,960,9,0,{bg:'#e03131',size:120,rot:-.03}); octo(1480,600,2,2,'think',{look:-1});""",
"why-09-venn-diagrams": """bg('#bfe7fb','#eaf8df'); ctx.lineWidth=16; for(const [c,col] of [[[500,640],WG],[[900,640],FU]]){ctx.beginPath();ctx.arc(c[0],c[1],330,0,TAU);ctx.fillStyle=col+'2a';ctx.fill();ctx.strokeStyle=col;ctx.stroke();}
 ctx.save();ctx.beginPath();ctx.arc(500,640,330,0,TAU);ctx.clip();ctx.beginPath();ctx.arc(900,640,330,0,TAU);ctx.fillStyle=BO+'30';ctx.fill();ctx.restore(); bat(700,190,1.1,2,'wow'); txt('?',900,170,170,AP,{w:900,halo:WHITE}); tag('wings',330,250,9,0,{bg:WG,size:80}); tag('fur',1070,250,9,0,{bg:FU,size:80});
 txt('Where does',1530,150,120,INK,{w:900}); txt('it go?',1530,290,150,AP,{w:900}); fox(1560,1060,1.55,2,{mood:'grin',look:-1});""",
"why-10-comparing-decimals": """bg('#cdeefc','#f3fbe6'); ctx.fillStyle='#9ad17f'; ctx.fillRect(0,930,W,150); txt('Which is',960,110,120,INK,{w:900}); txt('BIGGER?',960,250,170,'#e03131',{w:900,halo:WHITE});
 numCard(620,560,[['0'],['.'],['2'],['5']],9,0,{size:200}); numCard(1320,560,[['0'],['.'],['5']],9,0,{size:200}); txt('or',985,570,90,INK,{w:900});
 squirrel(230,1070,1.25,2,{mood:'grin',look:1}); fox(1690,1070,1.25,2,{mood:'think',look:-1});""",
"why-11-area-perimeter": """bg('#c5ecff','#effbe2'); ctx.fillStyle='#a9dc8c'; ctx.fillRect(0,330,W,800); txt('Same fence...',700,110,130,INK,{w:900}); txt('same SPACE?',700,260,150,'#e03131',{w:900,halo:WHITE});
 garden(90,640,7,1,100,2,{}); garden(850,430,4,4,100,2,{}); tag('16 fence',440,580,9,0,{bg:WOOD,size:60}); tag('16 fence',1050,370,9,0,{bg:WOOD,size:60}); txt('?',440,830,150,'#e03131',{w:900,halo:WHITE}); txt('?',1050,640,150,'#e03131',{w:900,halo:WHITE});
 fox(1630,1070,1.3,2,{mood:'think',look:-1});""",
"why-12-water-climbs-tree": """PAT=PATS[0]; put(forest(),1980); line([[TX,1200],[TX,-40]],150,KK); line([[TX,1200],[TX,-40]],122,'#ddf1fb'); arrow([TX,560],[TX,60],1,46,RED,110); drip(TX,800,1.75,1,{mood:'wow',col:'#37c3e8',lookY:-1});
 txt('NO',300,170,210,RED,{w:900,halo:WHITE}); txt('PUMP?!',305,360,138,KK,{w:900,halo:WHITE}); txt('How does water',1410,130,112,KK,{w:900,halo:WHITE}); txt('climb a tree?',1410,270,136,AQD,{w:900,halo:WHITE});
 panda(1210,1030,1.42,2,{mood:'wow',look:-1,arms:[2.4,.5]}); maple(1600,1010,1.2,2,{mood:'think',look:-1});""",
"why-13-seed-which-way-up": """PAT=PATS[0]; put(garden()); for(const [a,b] of [[[560,690],[560,520]],[[560,950],[560,1060]]]){ line([a,b],14,RED,[24,18]); } poly([[560,470],[524,532],[596,532]],RED); txt('?',660,520,150,RED,{w:900,halo:WHITE}); txt('?',660,1000,130,RED,{w:900,halo:WHITE});
 bean(560,820,1.5,2,{r:PI,mood:'wow',i:3}); txt('Which way',500,130,118,KK,{w:900,halo:WHITE}); txt('is UP?',500,290,180,RED,{w:900,halo:WHITE});
 panda(1240,655,.98,2,{mood:'wow',look:-1,arms:[2.4,.5]}); maple(1600,655,.92,2,{mood:'think',look:-1});""",
"why-14-ocean-salty": """PAT=PATS[0]; put(beach()); for(const [x,y,r] of [[200,800,.2],[330,900,-.3],[150,960,.5],[420,1010,.1]]) salt(x,y,1.5,r);
 txt('Why is the ocean',560,130,108,KK,{w:900,halo:WHITE}); txt('SO SALTY?!',560,300,170,RED,{w:900,halo:WHITE}); tag('river: fresh?',1480,420,9,0,{bg:'#2c9bb8',size:62,rot:.05});
 maple(1180,1010,1.05,1,{mood:'sad',look:-1,arms:[2.2,.5]}); const hp=hand(1180,1004,1.05,2.2,-1); cup(hp[0],hp[1]-32,1.05,-.2,0); bleh(1140,520,9,0); panda(1580,1010,1.0,1,{mood:'wow',look:-1});""",
"why-15-sky-blue": """PAT=PATS[0]; put(meadow()); sunny(1620,200,120,2,'happy'); zipC(820,470,2.1,2,{mood:'wow',dir:[1,-.15]});
 txt('WHY is the sky',560,130,112,KK,{w:900,halo:WHITE}); txt('BLUE?',560,300,190,AQD,{w:900,halo:WHITE});
 panda(1180,1030,1.35,2,{mood:'wow',look:-1,arms:[2.4,.5]}); maple(1530,1010,1.0,2,{mood:'think',look:-1});""",
"why-16-clouds-form": """PAT=PATS[0]; put(meadow()); cloudC(620,330,1.35,1,{face:1,mood:'wow'}); dusty(1010,560,1.3,1,{mood:'grin',arms:2.4});
 txt('How do',1420,130,118,KK,{w:900,halo:WHITE}); txt('CLOUDS form?',1420,280,128,AQD,{w:900,halo:WHITE}); txt('?',1140,470,130,RED,{w:900,halo:WHITE});
 maple(330,1010,1.05,2,{mood:'grin',look:1,arms:[.5,2.5]}); panda(1280,1010,1.0,1,{mood:'think',look:-1});""",
"why-17-life-other-planets": """PAT=PATS[0]; put(nightArt()); stars17(2,760); twinkle(560,560,26,2); seg([884,612],[560,560],1,6,'#fff3b099',[18,16]); telescope(1030,700,1,-2.6);
 txt('Anybody',470,120,120,WHITE,{w:900,halo:KK}); txt('OUT THERE?',560,280,150,'#ffd43b',{w:900,halo:KK}); tardy(330,860,.55,2,{mood:'grin'});
 maple(1190,975,.85,2,{mood:'wow',look:-1}); panda(1580,995,1,2,{mood:'wow',look:-1,arms:[2.4,.5]});""",
}
ONLY = sys.argv[1:]
ims = []
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport=dict(width=1920, height=1080))
    for n, js in TH.items():
        if ONLY and n not in ONLY: continue
        pg.goto((R / n / "animation.html").as_uri() + "?render")
        u = pg.evaluate("(()=>{ctx.setTransform(1,0,0,1,0,0);ctx.globalAlpha=1;" + js + ";return frameJPEG(.97)})()")
        im = Image.open(io.BytesIO(base64.b64decode(u.split(",", 1)[1]))).resize((1280, 720), Image.LANCZOS); im.save(R / "thumbnails" / f"{n}.jpg", quality=92); ims.append(im)
    b.close()
if ONLY: raise SystemExit
sh = Image.new("RGB", (4 * 484, 2 * 274))
for i, im in enumerate(ims): sh.paste(im.resize((480, 270), Image.LANCZOS), (i % 4 * 484, i // 4 * 274))
sh.save(R / "thumbnails" / "preview" / "why-series.png")
