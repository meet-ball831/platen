import hashlib, sys

NEW_SHA256 = "0e82c46ef62566a1d57de72616620f687272f3dd88f829ae96a7cf362a9e3615"
OPS = [
    ('sub', r'''const PRE={meme:{nose:.9,lips:.9,eyes:-.55,chin:.5},boxy:{lips:.35,eyes:-.15,width:.15,box:.5},doll:{nose:-.55,lips:-.35,eyes:.1,chin:-.15,width:.5,smooth:.85,doll:1},model:{nose:.1,lips:.3,eyes:.45,chin:.25,width:-.2,smooth:.45,brows:1},lips:{lips:1.3},nose:{nose:1.4},eyes:{eyes:-1},bigeyes:{eyes:1},longface:{chin:1,width:-.25},squish:{width:1,chin:-.55,box:.35},bighead:{head:1},custom:{}};''', r'''const PRE={meme:{nose:.9,lips:.9,eyes:-.8,chin:.5},boxy:{lips:.35,eyes:-.15,width:.15,box:.5},doll:{nose:-.45,lips:-.4,eyes:0,chin:-.2,cheeks:.9,width:.45,smooth:.95,doll:1,blush:.75},model:{nose:.1,lips:.3,eyes:.45,chin:.25,width:-.2,smooth:.45,brows:1},lips:{lips:1},nose:{nose:1},eyes:{eyes:-.8},bigeyes:{eyes:.6},longface:{chin:.6,width:-.2},squish:{width:1,chin:-.55,box:.35},bighead:{head:.5},custom:{}};'''),
    ('sub', r'''function faceW(o){const b=PRE[o.fx]||{},k=(o.s??100)/100,g=n=>(+o[n]||0)/100,w={};for(const n of['nose','lips','eyes','chin','width','box','head','smooth','doll','brows'])w[n]=(b[n]||0)*k+(['smooth','doll','brows','head'].includes(n)?0:g(n));return w}
function faceOps(M,w){const u=M.u,L=[];if(w.nose)L.push({t:'b',c:M.no,r:1.05*u,a:.85*w.nose});if(w.lips)L.push({t:'b',c:[M.mo[0],M.mo[1]+.05*u],r:1.15*u,a:.8*w.lips});if(w.eyes){L.push({t:'b',c:M.el,r:.62*u,a:.75*w.eyes});L.push({t:'b',c:M.er,r:.62*u,a:.75*w.eyes})}if(w.chin)L.push({t:'s',c:[M.mo[0],M.mo[1]+.1*u],rx:1.6*u,ry:1.6*u,kx:0,ky:.7*w.chin});if(w.width)L.push({t:'s',c:M.fc,rx:1.7*u,ry:2*u,kx:.5*w.width,ky:0});if(w.head)L.push({t:'b',c:M.fc,r:2.3*u,a:.75*w.head});if(w.box>0)L.push({t:'q',c:[M.em[0],M.em[1]+.55*u],rx:1.45*u,ry:1.85*u,a:Math.min(1,w.box)});return L}''', r'''function faceW(o){const b=PRE[o.fx]||{},k=(o.s??100)/100,g=n=>(+o[n]||0)/100,w={};for(const n of['nose','lips','eyes','chin','cheeks','width','box','head','smooth','doll','brows','blush'])w[n]=(b[n]||0)*k+(['smooth','doll','brows','head','blush'].includes(n)?0:g(n));return w}
function faceOps(M,w){const u=M.u,L=[];if(w.nose)L.push({t:'b',c:M.no,r:.95*u,a:.55*w.nose});if(w.lips)L.push({t:'b',c:[M.mo[0],M.mo[1]+.05*u],r:1.1*u,a:.5*w.lips});if(w.eyes){L.push({t:'b',c:M.el,r:.62*u,a:.75*w.eyes});L.push({t:'b',c:M.er,r:.62*u,a:.75*w.eyes})}if(w.cheeks){L.push({t:'b',c:[M.el[0]-.2*u,M.no[1]+.1*u],r:1.2*u,a:.65*w.cheeks});L.push({t:'b',c:[M.er[0]+.2*u,M.no[1]+.1*u],r:1.2*u,a:.65*w.cheeks})}if(w.chin)L.push({t:'s',c:[M.mo[0],M.mo[1]+.1*u],rx:1.6*u,ry:1.6*u,kx:0,ky:.7*w.chin});if(w.width)L.push({t:'s',c:M.fc,rx:1.7*u,ry:2*u,kx:.5*w.width,ky:0});if(w.head)L.push({t:'b',c:M.fc,r:2.3*u,a:.75*w.head});if(w.box>0)L.push({t:'q',c:[M.em[0],M.em[1]+.55*u],rx:1.45*u,ry:1.85*u,a:Math.min(1,w.box)});return L}'''),
    ('sub', r'''const s=(o.s??100)/50,cx=M.fc[0],cy=M.fc[1],R=Math.max(20,2*M.u),t=o.t||0;''', r'''const s=(o.s??100)/80,cx=M.fc[0],cy=M.fc[1],R=Math.max(20,2*M.u),t=o.t||0;'''),
    ('sub', r'''if(isFace&&w.doll>0){const dd=w.doll;for(const e of[M.el,M.er]){x.save();x.translate(e[0],e[1]);x.rotate(M.th);const g=x.createRadialGradient(-.06*u,-.08*u,.01*u,0,0,.34*u);g.addColorStop(0,'#3a3a46');g.addColorStop(.35,'#0b0b10');g.addColorStop(1,'#000');x.fillStyle=g;x.beginPath();x.ellipse(0,0,.27*u*dd,.31*u*dd,0,0,7);x.fill();x.fillStyle='rgba(255,255,255,.92)';x.beginPath();x.arc(-.09*u*dd,-.1*u*dd,.055*u*dd,0,7);x.fill();x.beginPath();x.arc(.07*u*dd,.09*u*dd,.028*u*dd,0,7);x.fill();x.restore()}}
if(isFace&&w.brows>0){x.save();x.lineCap='round';x.strokeStyle='rgba(28,20,15,'+(.55*Math.min(1,w.brows))+')';x.lineWidth=.17*u;for(const[e,sg]of[[M.el,-1],[M.er,1]]){x.save();x.translate(e[0],e[1]);x.rotate(M.th);x.beginPath();x.moveTo(-.5*u,-.4*u+(sg<0?.05*u:-.02*u));x.quadraticCurveTo(0,-.72*u,.5*u,-.42*u+(sg<0?-.02*u:.05*u));x.stroke();x.restore()}x.restore()}''', r'''if(isFace&&w.doll>0){const dd=w.doll;if(w.blush>0){const bg=x.createRadialGradient(0,0,.1*u,0,0,.75*u);bg.addColorStop(0,'rgba(255,90,120,'+(.32*w.blush)+')');bg.addColorStop(1,'rgba(255,90,120,0)');for(const chk of[[M.el[0]-.18*u,M.no[1]+.12*u],[M.er[0]+.18*u,M.no[1]+.12*u]]){x.save();x.translate(chk[0],chk[1]);x.fillStyle=bg;x.beginPath();x.arc(0,0,.75*u,0,7);x.fill();x.restore()}}for(const e of[M.el,M.er]){x.save();x.translate(e[0],e[1]);x.rotate(M.th);const g=x.createRadialGradient(-.04*u,-.04*u,.01*u,0,0,.18*u);g.addColorStop(0,'#2b2b34');g.addColorStop(.4,'#09090e');g.addColorStop(1,'#000');x.fillStyle=g;x.beginPath();x.arc(0,0,.17*u*dd,0,7);x.fill();x.fillStyle='rgba(255,255,255,.95)';x.beginPath();x.arc(-.055*u*dd,-.055*u*dd,.042*u*dd,0,7);x.fill();x.beginPath();x.arc(.04*u*dd,.04*u*dd,.02*u*dd,0,7);x.fill();x.restore()}}
if(isFace&&w.brows>0){x.save();x.lineCap='round';x.strokeStyle='rgba(28,20,15,'+(.4*Math.min(1,w.brows))+')';x.lineWidth=.17*u;for(const[e,sg]of[[M.el,-1],[M.er,1]]){x.save();x.translate(e[0],e[1]);x.rotate(M.th);x.beginPath();x.moveTo(-.5*u,-.4*u+(sg<0?.05*u:-.02*u));x.quadraticCurveTo(0,-.72*u,.5*u,-.42*u+(sg<0?-.02*u:.05*u));x.stroke();x.restore()}x.restore()}'''),
    ('sub', r'''const FUNSPEC=[{k:'fx',label:'Filter',...SEL([...FACEFX,...CLASSIC]),def:'meme'},{k:'s',label:'Strength',type:'range',min:0,max:100,def:100},{k:'nose',label:'Nose size',type:'range',min:-100,max:100,def:0},{k:'lips',label:'Lips size',type:'range',min:-100,max:100,def:0},{k:'eyes',label:'Eye size',type:'range',min:-100,max:100,def:0},{k:'chin',label:'Chin length',type:'range',min:-100,max:100,def:0},{k:'width',label:'Face width',type:'range',min:-100,max:100,def:0},{k:'box',label:'Boxy face',type:'range',min:0,max:100,def:0},''', r'''const FUNSPEC=[{k:'fx',label:'Filter',...SEL([...FACEFX,...CLASSIC]),def:'doll'},{k:'s',label:'Strength',type:'range',min:0,max:100,def:100},{k:'cheeks',label:'Puffy cheeks',type:'range',min:0,max:100,def:0},{k:'nose',label:'Nose size',type:'range',min:-100,max:100,def:0},{k:'lips',label:'Lips size',type:'range',min:-100,max:100,def:0},{k:'eyes',label:'Eye size',type:'range',min:-100,max:100,def:0},{k:'chin',label:'Chin length',type:'range',min:-100,max:100,def:0},{k:'width',label:'Face width',type:'range',min:-100,max:100,def:0},{k:'box',label:'Boxy face',type:'range',min:0,max:100,def:0},'''),
    ('insert_after', r'''const eqz=G=>{const h=new Int32Array(256);for(let i=0;i<G.length;i++)h[G[i]]++;const lut=new Uint8Array(256);let c=0,mn=0;for(let i=0;i<256;i++){if(h[i]){mn=h[i];break}}const n=G.length;let first=true,cmin=0;for(let i=0;i<256;i++){c+=h[i];if(first&&h[i]){cmin=c;first=false}lut[i]=Math.round((c-cmin)/Math.max(1,n-cmin)*255)}for(let i=0;i<G.length;i++)G[i]=lut[G[i]]};''', r'''async function findFace(src,W,H,pts){const tries=[[{angles:[0],minN:3},2],[{angles:[0,-15,15,-30,30],minN:2},1],[{angles:[0],minN:1,minFace:.15},0]];for(const[o,lvl]of tries){if(await autoFace(src,W,H,pts,o))return lvl}return -1}
const FOUND=['Found a face, but with low confidence: check the dots and drag any that are off.','Face found. Drag the dots if any are off.','Face found. Drag the dots if any are off.'];'''),
    ('sub', r'''const ok=await autoFace(img,img.naturalWidth,img.naturalHeight,pts,{angles:[0,-15,15,-30,30],minN:2});hs.place();info.textContent=ok?'Face found. Drag the dots if any are off.':FACEHELP;sched()}''', r'''const ok=await findFace(img,img.naturalWidth,img.naturalHeight,pts);hs.place();info.textContent=ok>=0?FOUND[ok]:'No face found. '+FACEHELP;sched()}'''),
    ('sub', r'''const ok=await autoFace(c,c.width,c.height,pts,{angles:[0,-15,15,-30,30],minN:2});hs.place();''', r'''const ok=await findFace(c,c.width,c.height,pts);hs.place();st.textContent=ok>=0?FOUND[ok]:'No face found. Drag the dots onto the face in this frame. '+FACEHELP;sched()}'''),
    ('sub', r'''const VOICEFX=[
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
['stutter','Stutter',async(c,sr)=>c.map(ch=>{const seg=Math.floor(sr*.09),o=new Float32Array(ch.length);for(let i=0;i<ch.length;i+=seg*4){for(let k=0;k<4;k++)for(let j=0;j<seg;j++){const d=i+k*seg+j;if(d<ch.length)o[d]=ch[Math.min(ch.length-1,i+j)]}}return o})]];''', r'''const VOICEFX=[
['helium','Helium',async(c,sr)=>pitchShift(c,16,sr)],
['giant','Giant',async(c,sr)=>viaGraph(pitchShift(c,-8,sr),sr,(x,s)=>{const b=biq(x,'lowshelf',200,0,12);s.connect(b);return b})],
['vocalist','Vocalist',async(c,sr)=>viaGraph(c,sr,(x,s)=>{
const m=x.createGain();m.gain.value=.8;
const c1=x.createDelay(1);c1.delayTime.value=.018;const o1=x.createOscillator();o1.frequency.value=.4;const g1=x.createGain();g1.gain.value=.0025;o1.connect(g1);g1.connect(c1.delayTime);o1.start();
const c2=x.createDelay(1);c2.delayTime.value=.028;const o2=x.createOscillator();o2.frequency.value=.25;const g2=x.createGain();g2.gain.value=.0035;o2.connect(g2);g2.connect(c2.delayTime);o2.start();
const e1=x.createDelay(1);e1.delayTime.value=.14;const eg=x.createGain();eg.gain.value=.25;
const eq=biq(x,'peaking',3000,1,3);
s.connect(eq);eq.connect(m);
s.connect(c1);c1.connect(m);
s.connect(c2);c2.connect(m);
s.connect(e1);e1.connect(eg);eg.connect(m);
return m;
},0.5)],
['announcer','Announcer',async(c,sr)=>viaGraph(c,sr,(x,s)=>{
const hp=biq(x,'highpass',80,0.7);
const warm=biq(x,'lowshelf',180,0,6);
const mid=biq(x,'peaking',2800,1.2,4);
const comp=dist(x,1.4);
const d=x.createDelay(1);d.delayTime.value=.085;const dg=x.createGain();dg.gain.value=.35;
const m=x.createGain();m.gain.value=1.1;
s.connect(hp);hp.connect(warm);warm.connect(mid);mid.connect(comp);
comp.connect(m);comp.connect(d);d.connect(dg);dg.connect(m);
return m;
},0.2)],
['robot','Robot',async(c,sr)=>viaGraph(c,sr,(x,s)=>{const r=ringMod(x,s,55),e=x.createDelay(.1);e.delayTime.value=.012;s.connect(e);return mixAdd(x,r,e,.7)})],
['chipmunk','Chipmunk',async(c,sr)=>pitchShift(c,10,sr)],
['deep','Deep / Baritone',async(c,sr)=>viaGraph(pitchShift(c,-5,sr),sr,(x,s)=>{const b=biq(x,'lowshelf',220,0,8);s.connect(b);return b})],
['monster','Monster',async(c,sr)=>viaGraph(pitchShift(c,-10,sr),sr,(x,s)=>{const d=dist(x,3.5);s.connect(d);const l=biq(x,'lowpass',1700,.8);d.connect(l);return l})],
['alien','Alien',async(c,sr)=>viaGraph(pitchShift(c,5,sr),sr,(x,s)=>{const r=ringMod(x,s,280);return mixAdd(x,s,r,.85)})],
['dalek','Dalek',async(c,sr)=>viaGraph(c,sr,(x,s)=>{const r=ringMod(x,s,30),h2=biq(x,'highpass',220);r.connect(h2);return h2})],
['telephone','Old telephone',async(c,sr)=>viaGraph(c,sr,(x,s)=>{const a=biq(x,'highpass',450,.7),b=biq(x,'lowpass',3200,.7),d=dist(x,2.2);s.connect(a);a.connect(b);b.connect(d);return d})],
['megaphone','Megaphone',async(c,sr)=>viaGraph(c,sr,(x,s)=>{const a=biq(x,'bandpass',1400,.8),d=dist(x,4.5),g=x.createGain();g.gain.value=2.4;s.connect(a);a.connect(d);d.connect(g);return g})],
['cave','Cave Reverb',async(c,sr)=>viaGraph(c,sr,(x,s)=>{const L=Math.floor(x.sampleRate*2.5),ir=x.createBuffer(2,L,x.sampleRate);for(let ch=0;ch<2;ch++){const d=ir.getChannelData(ch);for(let i=0;i<L;i++)d[i]=(Math.random()*2-1)*Math.pow(1-i/L,3)}const cv2=x.createConvolver();cv2.buffer=ir;s.connect(cv2);const w=x.createGain();w.gain.value=.6;cv2.connect(w);return mixAdd(x,s,w,1)},2.6)],
['echo','Echo',async(c,sr)=>viaGraph(c,sr,(x,s)=>echoG(x,s,.28,.45,.7),2)],
['underwater','Underwater',async(c,sr)=>viaGraph(c,sr,(x,s)=>{const l=biq(x,'lowpass',600,1.2);s.connect(l);return vibrato(x,l,4.5,.003)})],
['wobble','Wobble',async(c,sr)=>viaGraph(c,sr,(x,s)=>vibrato(x,s,6.5,.004))],
['drunk','Drunk',async(c,sr)=>viaGraph(pitchShift(c,-2,sr),sr,(x,s)=>{const l=biq(x,'lowpass',2800,.5);s.connect(l);return vibrato(x,l,.7,.022)})],
['ghost','Ghost',async(c,sr)=>viaGraph(pitchShift(c,-3,sr),sr,(x,s)=>{const l=biq(x,'lowpass',3000,.7);s.connect(l);return echoG(x,l,.35,.5,.8)},2)],
['arcade','Arcade 8-bit',async(c)=>c.map(ch=>{const o=new Float32Array(ch.length);let v=0;for(let i=0;i<ch.length;i++){if(i%6===0)v=Math.round(ch[i]*7)/7;o[i]=v}return o})],
['stutter','Stutter',async(c,sr)=>c.map(ch=>{const seg=Math.floor(sr*.09),o=new Float32Array(ch.length);for(let i=0;i<ch.length;i+=seg*4){for(let k=0;k<4;k++)for(let j=0;j<seg;j++){const d=i+k*seg+j;if(d<ch.length)o[d]=ch[Math.min(ch.length-1,i+j)]}}return o})]];'''),
]

s = open("index.html", encoding="utf-8", newline="").read()
if hashlib.sha256(s.encode("utf-8")).hexdigest() == NEW_SHA256:
    print("Already up to date")
    sys.exit(0)

for kind, a, b in OPS:
    if kind == "sub":
        if s.count(a) != 1:
            print("sub match failed:", a[:60])
            sys.exit(1)
        s = s.replace(a, b)
    elif kind == "insert_after":
        if s.count(a) != 1:
            print("insert match failed:", a[:60])
            sys.exit(1)
        s = s.replace(a, a + "\n" + b)

if hashlib.sha256(s.encode("utf-8")).hexdigest() != NEW_SHA256:
    print("Hash check failed!")
    sys.exit(1)

open("index.html", "w", encoding="utf-8", newline="").write(s)
print("Updated index.html successfully")
