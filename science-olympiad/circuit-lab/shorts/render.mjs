// Render the Circuit Lab shorts to vertical MP4s (1080x1920, 30 fps).
// Needs Google Chrome and ffmpeg. Uses only Node's built-ins (Node 22+).
//   node render.mjs            -> renders every short
//   node render.mjs ohm gates  -> renders the named shorts
//   PREVIEW=1 node render.mjs ohm  -> also saves a PNG every 2 seconds
import {spawn} from 'node:child_process';
import fs from 'node:fs';import path from 'node:path';import os from 'node:os';import {fileURLToPath} from 'node:url';

const here=path.dirname(fileURLToPath(import.meta.url));
const CHROME=process.env.CHROME||'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const FPS=30,W=1080,H=1920;
const sleep=ms=>new Promise(r=>setTimeout(r,ms));

const port=9400+Math.floor(Math.random()*400);
const prof=fs.mkdtempSync(path.join(os.tmpdir(),'shorts-chrome-'));
const chrome=spawn(CHROME,['--headless=new','--disable-gpu','--hide-scrollbars',`--remote-debugging-port=${port}`,`--user-data-dir=${prof}`,`--window-size=${W},${H}`,'about:blank'],{stdio:'ignore'});
let tabs;for(let i=0;i<60;i++){try{tabs=await (await fetch(`http://127.0.0.1:${port}/json`)).json();if(tabs.length)break;}catch{}await sleep(200);}
const ws=new WebSocket(tabs.find(t=>t.type==='page').webSocketDebuggerUrl);await new Promise(r=>ws.onopen=r);
let id=0;const pend={};
ws.onmessage=e=>{const m=JSON.parse(e.data);if(m.id&&pend[m.id]){pend[m.id](m);delete pend[m.id];}if(m.method==='Runtime.exceptionThrown')console.error('page error:',m.params.exceptionDetails.exception?.description);};
const send=(method,params={})=>new Promise(r=>{const i=++id;pend[i]=r;ws.send(JSON.stringify({id:i,method,params}));});
const evaluate=async expr=>{const r=await send('Runtime.evaluate',{expression:expr,returnByValue:true,awaitPromise:true});if(r.result.exceptionDetails)throw new Error(r.result.exceptionDetails.exception?.description);return r.result.result.value;};

await send('Runtime.enable');await send('Page.enable');
await send('Emulation.setDeviceMetricsOverride',{width:W,height:H,deviceScaleFactor:1,mobile:false});
await send('Page.navigate',{url:'file://'+path.join(here,'shorts.html')+'?render=1'});await sleep(1200);

const all=await evaluate('Object.keys(SHORTS)');
const ids=process.argv.slice(2).length?process.argv.slice(2):all;
const outDir=path.join(here,'video');fs.mkdirSync(outDir,{recursive:true});
for(const sid of ids){
  if(!all.includes(sid)){console.error('unknown short:',sid);continue;}
  const dur=await evaluate(`setShort(${JSON.stringify(sid)})`),frames=Math.round(dur*FPS);
  const out=path.join(outDir,`circuit-lab-${sid}.mp4`);
  const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate',String(FPS),'-i','-','-f','lavfi','-i','anullsrc=r=44100:cl=stereo',
    '-shortest','-c:v','libx264','-preset','medium','-crf','21','-pix_fmt','yuv420p','-c:a','aac','-b:a','64k','-movflags','+faststart',out],{stdio:['pipe','inherit','inherit']});
  const t0=Date.now();
  for(let f=0;f<frames;f++){
    await evaluate(`renderAt(${(f/FPS).toFixed(4)})`);
    const shot=await send('Page.captureScreenshot',{format:'jpeg',quality:92});
    const buf=Buffer.from(shot.result.data,'base64');
    if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r));
    if(process.env.PREVIEW&&f%(FPS*2)===0){fs.mkdirSync(path.join(outDir,'preview'),{recursive:true});fs.writeFileSync(path.join(outDir,'preview',`${sid}-${String(f/FPS).padStart(2,'0')}s.jpg`),buf);}
  }
  ff.stdin.end();await new Promise(r=>ff.on('close',r));
  console.log(`${sid}: ${dur}s, ${frames} frames → ${path.relative(process.cwd(),out)} (${((Date.now()-t0)/1000).toFixed(0)}s)`);
}
ws.close();chrome.kill();
