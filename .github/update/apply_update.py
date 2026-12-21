import hashlib, sys

NEW_SHA256 = "c0b91cc7b2c8f8feab0432f535eb850249702c3182f854c9eed706823bfa331d"
OPS = [
    (r'''<title>Platen · private press for files</title>
''',
     r'''<title>Platen · private press for files</title>
<meta name='description' content='Platen: 250+ private tools that run in your browser. Nothing is uploaded.'>
<meta name='theme-color' content='#efe3c8'><meta name='color-scheme' content='light dark'>
<link rel='icon' href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' fill='%23ff5a1f'/%3E%3Ctext x='32' y='50' font-size='52' text-anchor='middle' font-family='Georgia,serif' font-style='italic' fill='%231b1713'%3EP%3C/text%3E%3C/svg%3E">
'''),
    (r'''p<Math.max(1,vals.n||1);p++){let s=[]''',
     r'''p<Math.min(100,Math.max(1,vals.n||1));p++){let s=[]'''),
    (r'''const H=JSON.parse(dec.decode(b64dec(p[0]))),P=JSON.parse(dec.decode(b64dec(p[1])));''',
     r'''let H,P;try{H=JSON.parse(dec.decode(b64dec(p[0])));P=JSON.parse(dec.decode(b64dec(p[1])))}catch(e){throw new Error('Not a valid JWT: header and payload must be Base64URL-encoded JSON')}'''),
    (r'''c.width=Math.max(1,Math.round(w));c.height=Math.max(1,Math.round(hh));return c};''',
     r'''c.width=Math.min(16384,Math.max(1,Math.round(w)||1));c.height=Math.min(16384,Math.max(1,Math.round(hh)||1));return c};'''),
    (r'''n=Math.round((vals.y||1)*12),i=(vals.r||0)/1200''',
     r'''n=Math.min(1200,Math.max(1,Math.round((vals.y||1)*12))),i=(vals.r||0)/1200'''),
    (r'''const money=x=>new Intl.NumberFormat(undefined,{style:'currency',currency:S.cur}).format(x);''',
     r'''const money=x=>{try{return new Intl.NumberFormat(undefined,{style:'currency',currency:String(S.cur||'USD').trim().toUpperCase()}).format(x)}catch(e){return esc((S.cur?String(S.cur).toUpperCase()+' ':'')+(Number(x)||0).toFixed(2))}};'''),
    (r'''Discount (${S.disc}%)''',
     r'''Discount (${esc(S.disc)}%)'''),
    (r'''Tax (${S.tax}%)''',
     r'''Tax (${esc(S.tax)}%)'''),
    (r'''Array(Math.min(10000,Math.max(0,o.n|0))).fill(s)''',
     r'''Array(Math.min(10000,Math.max(0,o.n|0),Math.max(1,Math.floor(2e6/Math.max(1,s.length))))).fill(s)'''),
    (r'''vidTool('video-compress','Compress Video','Smaller video by lowering resolution and bitrate',['sc','kbps','fmt','s','e']);
''',
     r''''''),
    (r'''title:'Favorite',onclick''',
     r'''title:'Favorite','aria-label':'Toggle favorite',onclick'''),
    (r'''video-trim','video-compress','video-thumbs''',
     r'''video-target','video-trim','video-thumbs'''),
]

s = open("index.html", encoding="utf-8", newline="").read()
if hashlib.sha256(s.encode("utf-8")).hexdigest() == NEW_SHA256:
    print("Already up to date")
    sys.exit(0)
for find, repl in OPS:
    if s.count(find) != 1:
        print("Patch does not match the current file:", find[:60])
        sys.exit(1)
    s = s.replace(find, repl)
if hashlib.sha256(s.encode("utf-8")).hexdigest() != NEW_SHA256:
    print("Result check failed, nothing written")
    sys.exit(1)
open("index.html", "w", encoding="utf-8", newline="").write(s)
print("Updated index.html")
