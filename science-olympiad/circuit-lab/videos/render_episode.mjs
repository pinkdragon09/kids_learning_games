// Render one landscape episode (1920x1080, 30 fps) with its narration.
//   node render_episode.mjs ep03 <timeline.json> <narration.wav> [out.mp4]
//   node render_episode.mjs ep03 --stills 5,20,60 <timeline.json>   (PNG stills only)
// Needs Google Chrome, ffmpeg and Node 22+. The timeline comes from the
// narration generator (one entry per sentence with start/end times).
import {spawn} from 'node:child_process';
import fs from 'node:fs';import path from 'node:path';import os from 'node:os';import {fileURLToPath} from 'node:url';
const here=path.dirname(fileURLToPath(import.meta.url));
const CHROME=process.env.CHROME||'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const FPS=30,W=1920,H=1080,sleep=ms=>new Promise(r=>setTimeout(r,ms));
const args=process.argv.slice(2);const id=args[0];
const stills=args[1]==='--stills'?args[2].split(',').map(Number):null;
const tlPath=stills?args[3]:args[1],wav=stills?null:args[2];
const out=stills?null:(args[3]||path.join(here,'out',`circuit-lab-${id}.mp4`));
const ep=JSON.parse(fs.readFileSync(path.join(here,id+'.json'),'utf8'));
const tl=tlPath&&fs.existsSync(tlPath)?JSON.parse(fs.readFileSync(tlPath,'utf8')):null;

const port=9400+Math.floor(Math.random()*400),prof=fs.mkdtempSync(path.join(os.tmpdir(),'ep-chrome-'));
const chrome=spawn(CHROME,['--headless=new','--disable-gpu','--hide-scrollbars',`--remote-debugging-port=${port}`,`--user-data-dir=${prof}`,`--window-size=${W},${H}`,'about:blank'],{stdio:'ignore'});
let tabs;for(let i=0;i<60;i++){try{tabs=await (await fetch(`http://127.0.0.1:${port}/json`)).json();if(tabs.length)break;}catch{}await sleep(200);}
const ws=new WebSocket(tabs.find(t=>t.type==='page').webSocketDebuggerUrl);await new Promise(r=>ws.onopen=r);
let n=0;const pend={};
ws.onmessage=e=>{const m=JSON.parse(e.data);if(m.id&&pend[m.id]){pend[m.id](m);delete pend[m.id];}if(m.method==='Runtime.exceptionThrown')console.error('page error:',m.params.exceptionDetails.exception?.description);};
const send=(method,params={})=>new Promise(r=>{const i=++n;pend[i]=r;ws.send(JSON.stringify({id:i,method,params}));});
const ev=async x=>{const r=await send('Runtime.evaluate',{expression:x,returnByValue:true});if(r.result.exceptionDetails)throw new Error(r.result.exceptionDetails.exception?.description);return r.result.result.value;};
await send('Runtime.enable');await send('Page.enable');
await send('Emulation.setDeviceMetricsOverride',{width:W,height:H,deviceScaleFactor:1,mobile:false});
await send('Page.navigate',{url:'file://'+path.join(here,'episode.html')+'?render=1'});await sleep(1200);
const dur=await ev(`load(${JSON.stringify(ep)},${tl?JSON.stringify(tl):'null'})`);
if(stills){
  fs.mkdirSync(path.join(here,'out','stills'),{recursive:true});
  for(const t of stills){await ev(`renderAt(${t})`);const s=await send('Page.captureScreenshot',{format:'png'});fs.writeFileSync(path.join(here,'out','stills',`${id}-${t}s.png`),Buffer.from(s.result.data,'base64'));}
  console.log('stills saved, duration',dur.toFixed(1),'s');
} else {
  fs.mkdirSync(path.dirname(out),{recursive:true});
  const frames=Math.round(dur*FPS);
  const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate',String(FPS),'-i','-','-i',wav,
    '-c:v','libx264','-preset','medium','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-ar','48000','-shortest','-movflags','+faststart',out],{stdio:['pipe','inherit','inherit']});
  const t0=Date.now();
  for(let f=0;f<frames;f++){await ev(`renderAt(${(f/FPS).toFixed(4)})`);const s=await send('Page.captureScreenshot',{format:'jpeg',quality:92});
    const b=Buffer.from(s.result.data,'base64');if(!ff.stdin.write(b))await new Promise(r=>ff.stdin.once('drain',r));
    if(f%(FPS*30)===0)console.log(`  ${Math.round(f/FPS)}s / ${Math.round(dur)}s`);}
  ff.stdin.end();await new Promise(r=>ff.on('close',r));
  console.log(`${id}: ${dur.toFixed(1)}s, ${frames} frames → ${out} (${((Date.now()-t0)/1000).toFixed(0)}s)`);
}
ws.close();chrome.kill();
