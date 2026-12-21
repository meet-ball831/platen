import hashlib, sys

NEW_SHA256 = "db07aa1e4148411f3fba0d7add7bf4d1bd32df7f72de0f33f5877668ee4e29e1"
OPS = [
    ('sub', r'''const ALIAS={''', r'''/* ===== FUNNY FILTERS AND VOICE CHANGER ===== */
const E=n=>String.fromCodePoint(n);
const FUNX=[['none','No distortion'],['bulge','Big head (bulge)'],['pinch','Tiny head (pinch)'],['swirl','Swirl'],['tall','Stretch tall'],['wide','Stretch wide'],['wave','Wavy'],['ripple','Ripple'],['mirrorl','Mirror: copy left side'],['mirrorr','Mirror: copy right side'],['mirrort','Mirror: copy top half'],['mirrorb','Mirror: copy bottom half'],['kaleido','Kaleidoscope'],['glitch','Glitch'],['vhs','VHS tape'],['cartoon','Cartoon'],['neon','Neon edges'],['thermal','Thermal camera'],['popart','Pop art'],['night','Night vision']];
const STK={sun:[0x1F60E,0,0,2.1],clown:[0x1F921,0,0,2.1],robot:[0x1F916,0,0,2.1],alien:[0x1F47D,0,0,2.1],dog:[0x1F436,0,0,2.1],cat:[0x1F431,0,0,2.1],monkey:[0x1F435,0,0,2.1],cowboy:[0x1F920,0,0,2.1],ghost:[0x1F47B,0,0,2.1],poop:[0x1F4A9,0,0,2.1],crown:[0x1F451,0,-1.15,1.2],hat:[0x1F3A9,0,-1.15,1.3],glasses:[0x1F576,0,-.15,1.5],nerd:[0x1F453,0,-.15,1.5],lips:[0x1F48B,0,.45,.9],nose:[0x1F534,0,.1,.5],tongue:[0x1F445,0,.55,.8]};
const STKL=[['none','No sticker'],['sun','Sunglasses face'],['clown','Clown face'],['robot','Robot face'],['alien','Alien face'],['dog','Dog face'],['cat','Cat face'],['monkey','Monkey face'],['cowboy','Cowboy face'],['ghost','Ghost'],['poop','Poop'],['crown','Crown (above head)'],['hat','Top hat (above head)'],['glasses','Dark glasses (eyes)'],['nerd','Glasses (eyes)'],['lips','Lips (mouth)'],['nose','Red nose'],['tongue','Tongue (mouth)']];
function funApply(x,W,H,o){
const fx=o.fx||'none';
if(fx!=='none'){
const src=x.getImageData(0,0,W,H),sd=src.data,out=x.createImageData(W,H),od=out.data,N=W*H;
const s=(o.s??50)/50,cx=(o.cx??50)/100*W,cy=(o.cy??40)/100*H,R=Math.max(8,(o.r??30)/100*Math.min(W,H)),t=o.t||0;
const smp=(X,Y,i)=>{X=X<0?0:X>W-1?W-1:X;Y=Y<0?0:Y>H-1?H-1:Y;const x0=X|0,y0=Y|0,x1=x0+1<W?x0+1:x0,y1=y0+1<H?y0+1:y0,u=X-x0,v=Y-y0,a=(y0*W+x0)*4,b=(y0*W+x1)*4,c=(y1*W+x0)*4,d=(y1*W+x1)*4;for(let k=0;k<4;k++)od[i+k]=(sd[a+k]*(1-u)+sd[b+k]*u)*(1-v)+(sd[c+k]*(1-u)+sd[d+k]*u)*v};
let mx=0,my=0;
const maps={
bulge:(X,Y)=>{const dx=X-cx,dy=Y-cy,d=Math.hypot(dx,dy);if(d>=R||d===0){mx=X;my=Y;return}const f=Math.pow(d/R,1+s)*R/d;mx=cx+dx*f;my=cy+dy*f},
pinch:(X,Y)=>{const dx=X-cx,dy=Y-cy,d=Math.hypot(dx,dy);if(d>=R||d===0){mx=X;my=Y;return}const f=Math.pow(d/R,1/(1+s))*R/d;mx=cx+dx*f;my=cy+dy*f},
swirl:(X,Y)=>{const dx=X-cx,dy=Y-cy,d=Math.hypot(dx,dy);if(d>=R){mx=X;my=Y;return}const a=Math.atan2(dy,dx)+s*3*Math.pow(1-d/R,2);mx=cx+d*Math.cos(a);my=cy+d*Math.sin(a)},
tall:(X,Y)=>{const dx=X-cx,dy=Y-cy,g=Math.exp(-(dx*dx+dy*dy)/(R*R));mx=X;my=cy+dy/(1+s*1.2*g)},
wide:(X,Y)=>{const dx=X-cx,dy=Y-cy,g=Math.exp(-(dx*dx+dy*dy)/(R*R));mx=cx+dx/(1+s*1.2*g);my=Y},
wave:(X,Y)=>{mx=X+Math.sin(Y/(H/10)+t*3)*s*W*.02;my=Y+Math.sin(X/(W/10)+t*3)*s*H*.015},
ripple:(X,Y)=>{const dx=X-cx,dy=Y-cy,d=Math.hypot(dx,dy)||1,off=Math.sin(d/(R*.15)-t*4)*s*R*.06;mx=X+dx/d*off;my=Y+dy/d*off},
mirrorl:(X,Y)=>{mx=X>cx?2*cx-X:X;my=Y},mirrorr:(X,Y)=>{mx=X<cx?2*cx-X:X;my=Y},mirrort:(X,Y)=>{mx=X;my=Y>cy?2*cy-Y:Y},mirrorb:(X,Y)=>{mx=X;my=Y<cy?2*cy-Y:Y},
kaleido:(X,Y)=>{const dx=X-cx,dy=Y-cy,d=Math.hypot(dx,dy),seg=Math.PI*2/(3+Math.round(s*3));let a=Math.atan2(dy,dx)+t*.4;a=((a%seg)+seg)%seg;if(a>seg/2)a=seg-a;mx=cx+d*Math.cos(a);my=cy+d*Math.sin(a)}};
const lumA=()=>{const L=new Float32Array(N);for(let i=0;i<N;i++)L[i]=.299*sd[i*4]+.587*sd[i*4+1]+.114*sd[i*4+2];return L};
const edges=L=>{const M=new Float32Array(N);for(let y=1;y<H-1;y++)for(let X=1;X<W-1;X++){const i=y*W+X,gx=-L[i-W-1]-2*L[i-1]-L[i+W-1]+L[i-W+1]+2*L[i+1]+L[i+W+1],gy=-L[i-W-1]-2*L[i-W]-L[i-W+1]+L[i+W-1]+2*L[i+W]+L[i+W+1];M[i]=Math.sqrt(gx*gx+gy*gy)}return M};
let seed=Math.floor(t*8)*9301+49297;const rnd=()=>{seed=(seed*9301+49297)%233280;return seed/233280};
if(maps[fx]){const m=maps[fx];for(let y=0,i=0;y<H;y++)for(let X=0;X<W;X++,i+=4){m(X,y);smp(mx,my,i)}}
else if(fx==='glitch'){od.set(sd);const n=6+Math.round(s*8);for(let k=0;k<n;k++){const y0=Math.floor(rnd()*H),hh=Math.floor(rnd()*H*.08)+2,sh=Math.floor((rnd()-.5)*W*.25*s);for(let y=y0;y<Math.min(H,y0+hh);y++)for(let X=0;X<W;X++){const sx=Math.min(W-1,Math.max(0,X-sh)),a=(y*W+X)*4,b=(y*W+sx)*4;od[a]=sd[b];od[a+1]=sd[b+1];od[a+2]=sd[b+2]}}const sp=Math.max(1,Math.round(W*.012*s)),c2=new Uint8ClampedArray(od);for(let y=0;y<H;y++)for(let X=0;X<W;X++){const a=(y*W+X)*4;od[a]=c2[(y*W+Math.min(W-1,X+sp))*4];od[a+2]=c2[(y*W+Math.max(0,X-sp))*4+2]}}
else if(fx==='vhs'){for(let y=0;y<H;y++){const wob=Math.sin(y*.04+t*8)*s*3,dim=y%3===0?.7:1;for(let X=0;X<W;X++){const a=(y*W+X)*4,r=Math.min(W-1,Math.max(0,Math.round(X+wob+s*3))),g=Math.min(W-1,Math.max(0,Math.round(X+wob))),b=Math.min(W-1,Math.max(0,Math.round(X+wob-s*3))),nz=(rnd()-.5)*40*s;od[a]=sd[(y*W+r)*4]*dim+nz;od[a+1]=sd[(y*W+g)*4+1]*dim+nz;od[a+2]=sd[(y*W+b)*4+2]*dim+nz;od[a+3]=255}}}
else if(fx==='cartoon'){const L=lumA(),M=edges(L),lv=Math.max(3,Math.round(7-s*2)),q=255/(lv-1);for(let i=0;i<N;i++){const a=i*4,dark=M[i]>110/(0.5+s*.5);for(let k=0;k<3;k++)od[a+k]=dark?0:Math.round(sd[a+k]/q)*q;od[a+3]=255}}
else if(fx==='neon'){const L=lumA(),M=edges(L);for(let y=0;y<H;y++)for(let X=0;X<W;X++){const i=y*W+X,a=i*4,hue=(X/W*360+t*60)%360,m=Math.min(1,M[i]/(160/(.4+s))),c=hue/60,f=c-Math.floor(c),q=1-f,k=Math.floor(c)%6,rgb=[[1,f,0],[q,1,0],[0,1,f],[0,q,1],[f,0,1],[1,0,q]][k];od[a]=rgb[0]*255*m;od[a+1]=rgb[1]*255*m;od[a+2]=rgb[2]*255*m;od[a+3]=255}}
else if(fx==='thermal'){const L=lumA(),P=[[0,0,0],[40,0,120],[200,0,120],[255,80,0],[255,220,0],[255,255,255]];for(let i=0;i<N;i++){const v=Math.min(.999,L[i]/255)*(P.length-1),k=Math.floor(v),f=v-k,a=i*4;for(let c=0;c<3;c++)od[a+c]=P[k][c]*(1-f)+P[k+1][c]*f;od[a+3]=255}}
else if(fx==='popart'){const L=lumA(),P=[[20,30,110],[220,30,140],[255,140,0],[255,235,60]];for(let i=0;i<N;i++){const k=Math.min(3,Math.floor(L[i]/64)),a=i*4;od[a]=P[k][0];od[a+1]=P[k][1];od[a+2]=P[k][2];od[a+3]=255}}
else if(fx==='night'){const L=lumA();for(let y=0;y<H;y++)for(let X=0;X<W;X++){const i=y*W+X,a=i*4,dx=(X-W/2)/(W/2),dy=(y-H/2)/(H/2),vg=Math.max(.15,1-(dx*dx+dy*dy)*.6),v=Math.min(255,L[i]*(1.3+s*.5)*vg+(rnd()-.5)*50*s);od[a]=v*.15;od[a+1]=v;od[a+2]=v*.2;od[a+3]=255}}
x.putImageData(out,0,0)}
const st=STK[o.st];
if(st){const R2=Math.max(8,(o.r??30)/100*Math.min(W,H)),cx2=(o.cx??50)/100*W,cy2=(o.cy??40)/100*H,sz=R2*st[3];x.save();x.font=Math.round(sz)+'px "Apple Color Emoji","Segoe UI Emoji","Noto Color Emoji",sans-serif';x.textAlign='center';x.textBaseline='middle';x.fillText(E(st[0]),cx2+st[1]*R2,cy2+st[2]*R2);x.restore()}
const tx=(s2,top)=>{if(!s2)return;const fs=Math.round(H*.1);x.save();x.font='900 '+fs+'px Impact,"Arial Black",sans-serif';x.textAlign='center';x.textBaseline=top?'top':'bottom';x.lineJoin='round';x.lineWidth=Math.max(2,fs/7);x.strokeStyle='#000';x.fillStyle='#fff';const T=String(s2).toUpperCase(),y=top?H*.03:H*.97;x.strokeText(T,W/2,y,W*.95);x.fillText(T,W/2,y,W*.95);x.restore()};
tx(o.top,true);tx(o.bot,false)}
const FUNSPEC=[{k:'fx',label:'Effect',...SEL(FUNX),def:'bulge'},{k:'s',label:'Strength',type:'range',min:0,max:100,def:50},{k:'cx',label:'Center X %',type:'range',min:0,max:100,def:50},{k:'cy',label:'Center Y %',type:'range',min:0,max:100,def:40},{k:'r',label:'Size %',type:'range',min:5,max:100,def:30},{k:'st',label:'Sticker',...SEL(STKL),def:'none'},{k:'top',label:'Top text',w:'180px'},{k:'bot',label:'Bottom text',w:'180px'}];
imgTool('funny-face','Funny Face Filters','Instagram-style fun: big head, tiny head, swirl, stretch, glitch, cartoon, stickers and meme text',[...FUNSPEC,{k:'format',label:'Format',...SEL(FMT),def:'same'},Q],(img,v)=>{const m=Math.min(1,2400/Math.max(img.naturalWidth,img.naturalHeight)),c=mkCanvas(Math.round(img.naturalWidth*m),Math.round(img.naturalHeight*m)),x=c.getContext('2d',{willReadFrequently:true});x.drawImage(img,0,0,c.width,c.height);funApply(x,c.width,c.height,v);return c});
reg({id:'funny-video',cat:'Media',name:'Funny Video Filters',desc:'Put big-head, swirl, glitch, VHS and cartoon filters, stickers and meme text on a video',render(root){const{box,vals}=optsUI([...FUNSPEC,{k:'w',label:'Width px',type:'number',def:480,w:'80px'},{k:'sv',label:'Start (s)',type:'number',def:0,step:'any',w:'70px'},{k:'ev',label:'End (s, 0 = end)',type:'number',def:0,step:'any',w:'70px'},{k:'mute',label:'Remove audio',type:'check'},{k:'fmt',label:'Format',...SEL([['webm','WebM'],['mp4','MP4 (if supported)']]),def:'webm'}]);let file=null;const st=h('div',{class:'muted'},'Choose a video'),res=h('div'),err=h('div',{class:'bad'});
root.append(fileIn('video/*',false,fs=>{file=fs[0];st.textContent=file.name+' ('+fmtBytes(file.size)+')'},'Drop a video or '),box,h('button',{class:'pri',onclick:async()=>{if(!file){err.textContent='Choose a video first';return}err.textContent='';res.innerHTML='';const t0=performance.now();try{const b=await runVideoJob(file,{s:vals.sv,e:vals.ev,w:vals.w,sc:100,kbps:2500,fmt:vals.fmt,mute:vals.mute,post:(x,W,H)=>funApply(x,W,H,{...vals,t:(performance.now()-t0)/1000})},st);const u=URL.createObjectURL(b),ext=/mp4/.test(b.type)?'mp4':'webm';st.textContent='Done: '+fmtBytes(file.size)+' to '+fmtBytes(b.size);res.append(h('video',{src:u,controls:true,style:'max-width:100%;max-height:420px'}),h('div',{class:'row'},h('button',{class:'pri',onclick:()=>dl(b,file.name.replace(/[.][^.]+$/,'')+'-funny.'+ext)},'Download')))}catch(e){err.textContent='Error: '+e.message}}},'Apply filter'),err,res,h('p',{class:'muted'},'The video is re-encoded in real time in your browser, so it takes about as long as the clip. Keep this tab open.'))}});
reg({id:'funny-camera',cat:'Media',name:'Funny Camera',desc:'Live webcam filters like on Instagram: warp your face, add stickers and meme text, take photos or record clips',render(root){const{box,vals}=optsUI([...FUNSPEC,{k:'mirror',label:'Mirror like a selfie',type:'check',def:true},{k:'follow',label:'Follow my face (only if this browser supports it)',type:'check'}]);
const cv=h('canvas',{width:640,height:360,style:'max-width:100%;border:1px solid var(--bd);border-radius:8px;background:#000'}),vid=h('video',{playsinline:true,muted:true}),st=h('div',{class:'muted'},'Camera is off. Nothing leaves your device.'),err=h('div',{class:'bad'});let stream=null,t0=0,rec=null,chunks=[],fd=null,face=null,lastFd=0;
const loop=()=>{if(!stream)return;if(!root.isConnected){stop();return}const W=vid.videoWidth,H=vid.videoHeight;if(W){if(cv.width!==W||cv.height!==H){cv.width=W;cv.height=H}const x=cv.getContext('2d',{willReadFrequently:true});x.save();if(vals.mirror){x.translate(W,0);x.scale(-1,1)}x.drawImage(vid,0,0,W,H);x.restore();let o={...vals,t:(performance.now()-t0)/1000};if(vals.follow&&'FaceDetector' in window){const now=performance.now();if(now-lastFd>200){lastFd=now;fd=fd||new FaceDetector({fastMode:true,maxDetectedFaces:1});fd.detect(vid).then(f=>{if(f[0]){const b=f[0].boundingBox;face={cx:(vals.mirror?1-(b.x+b.width/2)/W:(b.x+b.width/2)/W)*100,cy:(b.y+b.height/2)/H*100,r:Math.max(b.width,b.height)/2/Math.min(W,H)*100*1.1}}}).catch(()=>{})}if(face)o={...o,...face}}funApply(x,W,H,o)}requestAnimationFrame(loop)};
const stop=()=>{if(rec&&rec.state!=='inactive')rec.stop();if(stream)stream.getTracks().forEach(t=>t.stop());stream=null;st.textContent='Camera is off.'};
const start=async()=>{err.textContent='';try{try{stream=await navigator.mediaDevices.getUserMedia({video:{width:{ideal:960},height:{ideal:540}},audio:true})}catch(e){stream=await navigator.mediaDevices.getUserMedia({video:true})}vid.srcObject=stream;await vid.play();t0=performance.now();st.textContent='Live. Click on a slider to change the effect.';loop()}catch(e){err.textContent='Cannot open the camera: '+e.message}};
const snap=()=>{if(!stream){err.textContent='Start the camera first';return}cv.toBlob(b=>dl(b,'funny-photo.png'),'image/png')};
const recBtn=h('button',{onclick:()=>{if(!stream){err.textContent='Start the camera first';return}if(rec&&rec.state==='recording'){rec.stop();recBtn.textContent='Record clip';return}const cs=cv.captureStream(30);stream.getAudioTracks().forEach(a=>cs.addTrack(a));const mt=pickMime('webm');chunks=[];rec=new MediaRecorder(cs,mt?{mimeType:mt}:{});rec.ondataavailable=e=>e.data.size&&chunks.push(e.data);rec.onstop=()=>{const b=new Blob(chunks,{type:rec.mimeType||'video/webm'});dl(b,'funny-clip.webm')};rec.start(250);recBtn.textContent='Stop and save'}},'Record clip');
root.append(h('div',{class:'row'},h('button',{class:'pri',onclick:start},'Start camera'),h('button',{onclick:stop},'Stop camera'),h('button',{onclick:snap},'Take photo'),recBtn),box,st,cv,err,h('p',{class:'muted'},'Everything is processed live in your browser. Pick the center of the effect with the X and Y sliders, or turn on face following where the browser supports it.'))}});
const lenOf=c=>c[0].length;
async function viaGraph(chs,sr,build,tail){const n=lenOf(chs)+Math.floor((tail||0)*sr),ctx=new OfflineAudioContext(chs.length,n,sr),buf=ctx.createBuffer(chs.length,lenOf(chs),sr);chs.forEach((c,i)=>buf.copyToChannel(c,i));const s=ctx.createBufferSource();s.buffer=buf;build(ctx,s).connect(ctx.destination);s.start();const r=await ctx.startRendering();return Array.from({length:r.numberOfChannels},(_,i)=>Float32Array.from(r.getChannelData(i)))}
const ringMod=(ctx,inp,f)=>{const g=ctx.createGain();g.gain.value=0;const o=ctx.createOscillator();o.frequency.value=f;o.connect(g.gain);o.start();inp.connect(g);return g};
const biq=(ctx,type,f,q,gain)=>{const b=ctx.createBiquadFilter();b.type=type;b.frequency.value=f;if(q)b.Q.value=q;if(gain!==undefined)b.gain.value=gain;return b};
const dist=(ctx,amt)=>{const w=ctx.createWaveShaper(),k=new Float32Array(2048);for(let i=0;i<2048;i++){const v=i/1024-1;k[i]=Math.tanh(v*amt)}w.curve=k;return w};
const vibrato=(ctx,inp,hz,depth)=>{const d=ctx.createDelay(1);d.delayTime.value=depth*2;const o=ctx.createOscillator();o.frequency.value=hz;const g=ctx.createGain();g.gain.value=depth;o.connect(g);g.connect(d.delayTime);o.start();inp.connect(d);return d};
const echoG=(ctx,inp,time,fb,wet)=>{const d=ctx.createDelay(2);d.delayTime.value=time;const f=ctx.createGain();f.gain.value=fb;const w=ctx.createGain();w.gain.value=wet;const mix=ctx.createGain();inp.connect(mix);inp.connect(d);d.connect(f);f.connect(d);d.connect(w);w.connect(mix);return mix};
const mixAdd=(ctx,a,b,wb)=>{const m=ctx.createGain(),g=ctx.createGain();g.gain.value=wb;a.connect(m);b.connect(g);g.connect(m);return m};
const VOICEFX=[
['chipmunk','Chipmunk',async(c,sr)=>pitchShift(c,9,sr)],
['giant','Giant',async(c,sr)=>viaGraph(pitchShift(c,-6,sr),sr,(x,s)=>{const b=biq(x,'lowshelf',250,0,9);s.connect(b);return b})],
['monster','Monster',async(c,sr)=>viaGraph(pitchShift(c,-9,sr),sr,(x,s)=>{const d=dist(x,3);s.connect(d);const l=biq(x,'lowpass',1800,.7);d.connect(l);return l})],
['robot','Robot',async(c,sr)=>viaGraph(c,sr,(x,s)=>{const r=ringMod(x,s,60),e=x.createDelay(.1);e.delayTime.value=.008;s.connect(e);return mixAdd(x,r,e,.6)})],
['dalek','Dalek',async(c,sr)=>viaGraph(c,sr,(x,s)=>{const r=ringMod(x,s,30),h2=biq(x,'highpass',200);r.connect(h2);return h2})],
['alien','Alien',async(c,sr)=>viaGraph(pitchShift(c,4,sr),sr,(x,s)=>{const r=ringMod(x,s,320);return mixAdd(x,s,r,.9)})],
['telephone','Old telephone',async(c,sr)=>viaGraph(c,sr,(x,s)=>{const a=biq(x,'highpass',400,.7),b=biq(x,'lowpass',3400,.7),d=dist(x,2);s.connect(a);a.connect(b);b.connect(d);return d})],
['megaphone','Megaphone',async(c,sr)=>viaGraph(c,sr,(x,s)=>{const a=biq(x,'bandpass',1500,.6),d=dist(x,4),g=x.createGain();g.gain.value=2.5;s.connect(a);a.connect(d);d.connect(g);return g})],
['cave','Cave',async(c,sr)=>viaGraph(c,sr,(x,s)=>{const L=Math.floor(x.sampleRate*2.5),ir=x.createBuffer(2,L,x.sampleRate);for(let ch=0;ch<2;ch++){const d=ir.getChannelData(ch);for(let i=0;i<L;i++)d[i]=(Math.random()*2-1)*Math.pow(1-i/L,3)}const cv2=x.createConvolver();cv2.buffer=ir;s.connect(cv2);const w=x.createGain();w.gain.value=.6;cv2.connect(w);return mixAdd(x,s,w,1)},2.6)],
['echo','Echo',async(c,sr)=>viaGraph(c,sr,(x,s)=>echoG(x,s,.28,.45,.7),2)],
['underwater','Underwater',async(c,sr)=>viaGraph(c,sr,(x,s)=>{const l=biq(x,'lowpass',650,1);s.connect(l);return vibrato(x,l,5,.002)})],
['wobble','Wobble',async(c,sr)=>viaGraph(c,sr,(x,s)=>vibrato(x,s,6.5,.004))],
['drunk','Drunk',async(c,sr)=>viaGraph(pitchShift(c,-2,sr),sr,(x,s)=>{const l=biq(x,'lowpass',3000,.5);s.connect(l);return vibrato(x,l,.7,.02)})],
['ghost','Ghost',async(c,sr)=>viaGraph(pitchShift(c,-3,sr),sr,(x,s)=>{const l=biq(x,'lowpass',3200,.7);s.connect(l);return echoG(x,l,.35,.5,.8)},2)],
['arcade','Arcade 8-bit',async(c)=>c.map(ch=>{const o=new Float32Array(ch.length);let v=0;for(let i=0;i<ch.length;i++){if(i%6===0)v=Math.round(ch[i]*7)/7;o[i]=v}return o})],
['stutter','Stutter',async(c,sr)=>c.map(ch=>{const seg=Math.floor(sr*.09),o=new Float32Array(ch.length);for(let i=0;i<ch.length;i+=seg*4){for(let k=0;k<4;k++)for(let j=0;j<seg;j++){const d=i+k*seg+j;if(d<ch.length)o[d]=ch[Math.min(ch.length-1,i+j)]}}return o})]];
reg({id:'voice-changer',cat:'Media',name:'Voice Changer',desc:'Record your voice or upload audio and turn it into a chipmunk, robot, monster, alien, ghost and more',render(root){let srcA=null,rec=null,mstream=null,chunks=[];const info=h('div',{class:'muted'},'Record your voice or choose an audio file, then pick a voice.'),res=h('div'),err=h('div',{class:'bad'}),grid=h('div',{class:'row'});
const setSrc=async f=>{err.textContent='';try{srcA=await decodeAudioFile(f);info.textContent='Ready: '+dur(srcA.chs,srcA.sr)+', '+srcA.sr+' Hz. Pick a voice below.'}catch(e){srcA=null;err.textContent='Cannot decode this audio: '+e.message}};
const recBtn=h('button',{class:'pri',onclick:async()=>{err.textContent='';if(rec&&rec.state==='recording'){rec.stop();return}try{mstream=await navigator.mediaDevices.getUserMedia({audio:true});chunks=[];rec=new MediaRecorder(mstream);rec.ondataavailable=e=>e.data.size&&chunks.push(e.data);rec.onstop=async()=>{mstream.getTracks().forEach(t=>t.stop());recBtn.textContent='Record my voice';await setSrc(new Blob(chunks,{type:rec.mimeType}))};rec.start();recBtn.textContent='Stop recording';info.textContent='Recording... speak now.'}catch(e){err.textContent='Cannot use the microphone: '+e.message}}},'Record my voice');
for(const[id,label,fn]of VOICEFX)grid.append(h('button',{onclick:async()=>{if(!srcA){err.textContent='Record or choose audio first';return}err.textContent='';res.textContent='Working...';try{let ch=await fn(srcA.chs.map(c=>Float32Array.from(c)),srcA.sr);ch=normalizeAudio(ch,-1);const b=wavN(ch,srcA.sr,16),u=URL.createObjectURL(b);res.innerHTML='';res.append(h('div',{class:'muted'},label+' voice'),h('audio',{src:u,controls:true,autoplay:true,style:'width:100%'}),h('button',{class:'pri',onclick:()=>dl(b,'voice-'+id+'.wav')},'Download WAV'))}catch(e){res.innerHTML='';err.textContent='Error: '+e.message}}},label));
root.append(h('div',{class:'row'},recBtn),fileIn('audio/*,video/*',false,fs=>setSrc(fs[0]),'Or drop an audio or video file or '),info,h('h4',{},'Pick a voice'),grid,err,res,h('p',{class:'muted'},'Your voice never leaves your device. Use headphones if you play the result while recording again.'))}});
const ALIAS={'''),
    ('sub', r'''x.drawImage(v,sx,sy,sw,sh,-dw/2,-dh/2,dw,dh);x.restore();''', r'''x.drawImage(v,sx,sy,sw,sh,-dw/2,-dh/2,dw,dh);x.restore();if(o.post)o.post(x,W,H);'''),
    ('sub', r''''remove-metadata','image-info','image-filters']''', r''''remove-metadata','image-info','image-filters','funny-face']'''),
    ('sub', r''''audio-inspector','audio-convert',''', r''''audio-inspector','audio-convert','voice-changer','''),
    ('sub', r''''video-frames','video-target','video-convert',''', r''''video-frames','video-target','video-convert','funny-video','''),
]

def apply(text):
    for kind, a, b in OPS:
        if kind == "sub":
            if text.count(a) != 1:
                print("sub does not match:", a[:60]); sys.exit(1)
            text = text.replace(a, b)
            continue
        lines = text.split("\n")
        hits = [i for i, l in enumerate(lines) if a in l]
        if len(hits) != 1:
            print("line does not match:", a[:60]); sys.exit(1)
        i = hits[0]
        if kind == "rep":
            lines[i] = b
        elif kind == "del":
            del lines[i]
        elif kind == "after":
            lines.insert(i + 2, b)
        elif kind == "blk":
            j = next(n for n in range(i, len(lines)) if b in lines[n])
            del lines[i:j + 1]
        text = "\n".join(lines)
    return text

s = open("index.html", encoding="utf-8", newline="").read()
if hashlib.sha256(s.encode("utf-8")).hexdigest() == NEW_SHA256:
    print("Already up to date")
    sys.exit(0)
s = apply(s)
if hashlib.sha256(s.encode("utf-8")).hexdigest() != NEW_SHA256:
    print("Result check failed, nothing written")
    sys.exit(1)
open("index.html", "w", encoding="utf-8", newline="").write(s)
print("Updated index.html")
