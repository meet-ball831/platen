import hashlib, sys
NEW = "7aaabcf148c788b39309cb5de6b0dca25b6f6aa4f6d964ba0fc4b76833bf0e44"
OLD = "32689237be8e6ccc01f9c61c9ea7735bc7f4653dcc684d2c87f6b8af74a7575c"
PAIRS = [('blurRGBA(bl,W,H,Math.max(2,M.u*.1))', 'blurRGBA(bl,W,H,Math.max(2,M.u*.06))'), ('m=Math.min(1,Math.max(0,(1-q)*3))*Math.min(1,w.smooth),i=(y*W+X)*4;', 'm=Math.min(1,Math.max(0,(1-q)*3))*Math.min(1,w.smooth)*.55*Math.pow(Math.min(1,Math.min(Math.hypot(X-M.el[0],y-M.el[1]),Math.hypot(X-M.er[0],y-M.er[1]))/(.6*M.u)),2),i=(y*W+X)*4;'), ("x.createRadialGradient(0,0,.1*u,0,0,.75*u);bg.addColorStop(0,'rgba(255,90,120,'+(.32*w.blush)+')');bg.addColorStop(1,'rgba(255,90,120,0)')", "x.createRadialGradient(0,0,0,0,0,.5*u);bg.addColorStop(0,'rgba(255,100,125,'+(.2*w.blush)+')');bg.addColorStop(.6,'rgba(255,100,125,'+(.08*w.blush)+')');bg.addColorStop(1,'rgba(255,100,125,0)')"), ('x.arc(0,0,.75*u,0,7);x.fill();x.restore()}}for(const e of[M.el,M.er]){x.save();x.translate(e[0],e[1]);x.rotate(M.th);const g=x.createRadialGradient(-.04', 'x.arc(0,0,.5*u,0,7);x.fill();x.restore()}}for(const e of[M.el,M.er]){x.save();x.translate(e[0],e[1]);x.rotate(M.th);const g=x.createRadialGradient(-.04'), ('cheeks:.9,width:.45,smooth:.95,doll:1,blush:.75', 'cheeks:.7,width:.35,smooth:.7,doll:1,blush:.7'), ('goof:{width:.9,cheeks:.8,eyes:-.3,chin:-.3,smooth:.3}', 'goof:{width:.6,cheeks:.6,eyes:-.2,chin:-.2,smooth:.2}'), ('nervous:{eyes:.7,lips:-.5,width:-.25,chin:.2}', 'nervous:{eyes:.5,lips:-.4,width:-.2,chin:.15}'), ('meme:{nose:.9,lips:.9,eyes:-.8,chin:.5}', 'meme:{nose:.8,lips:.8,eyes:-.6,chin:.4}'), ('model:{nose:.1,lips:.3,eyes:.45,chin:.25,width:-.2,smooth:.45,brows:1}', 'model:{nose:.1,lips:.3,eyes:.4,chin:.25,width:-.2,smooth:.5,brows:1}')]
raw = open("index.html", "rb").read()
h = hashlib.sha256(raw).hexdigest()
if h == NEW:
    print("Already up to date"); sys.exit(0)
if h != OLD:
    print("Unexpected base file:", h); sys.exit(1)
s = raw.decode("utf-8")
for a, b in PAIRS:
    if s.count(a) != 1:
        print("match failed:", a[:60]); sys.exit(1)
    s = s.replace(a, b)
if hashlib.sha256(s.encode("utf-8")).hexdigest() != NEW:
    print("Hash check failed"); sys.exit(1)
open("index.html", "wb").write(s.encode("utf-8"))
print("Updated")
