import hashlib, sys

NEW_SHA256 = "6799c1dfed1b1e1c0002d43e7dccde84d24b0507b19b72d6de1ea7652f6fc7f1"
OPS = [
    ('rep', r'''pageOp('pdf-extract','Extract Pages''', r'''pageOp('pdf-extract','Extract, Delete & Reorder Pages','Keep, delete, reorder, reverse, or split odd and even pages',[{k:'m',label:'Action',...SEL([['keep','Keep these pages (type an order to reorder)'],['delete','Delete these pages'],['odd','Keep odd pages only'],['even','Keep even pages only'],['reverse','Reverse all pages']]),def:'keep'},{...PGS,label:'Pages (1-3, 7 or 3,1,2)',def:'1-3'},{k:'rev',label:'Reverse the result',type:'check'}],'Apply',(d,v)=>{const n=d.pages.length;let a;if(v.m==='delete')a=delFn(d,v);else if(v.m==='odd'||v.m==='even')a=pageRange(v.m,n);else if(v.m==='reverse')a=d.pages.map((_,i)=>n-1-i);else a=pageRange(v.p,n);return v.rev&&v.m!=='reverse'?a.reverse():a},'edited');'''),
    ('del', r'''pageOp('pdf-delete''', r''''''),
    ('del', r'''pageOp('pdf-remove-range''', r''''''),
    ('del', r'''pageOp('pdf-reorder''', r''''''),
    ('del', r'''pageOp('pdf-reverse''', r''''''),
    ('del', r'''pageOp('pdf-oddeven''', r''''''),
    ('rep', r'''pdfTool('pdf-protect''', r'''pdfTool('pdf-protect','Protect & Restrict PDF','Set an open password, block copying, editing or printing, or change an existing password',{spec:[{k:'user',label:'Open password (blank = anyone can open)',type:'password'},{k:'owner',label:'Owner password (needed to change restrictions)',type:'password'},...PERMS],btn:'Protect',note:'Uses AES-128 encryption. A PDF that already has a password asks for it when you choose the file, so this also changes passwords. With no open password, restrictions are a courtesy lock rather than strong security. Passwords cannot be recovered.',run:async(docs,v)=>{const d=docs[0];if(!v.user&&!v.owner)throw new Error('Enter an open password, an owner password, or both');return pdfOut(await pdfBuild(d.pages.map(pg=>({doc:d,pg})),{post:ctx=>pdfEncryptPost(ctx,{user:v.user||'',owner:v.owner||v.user,flags:permFlags(v)})}),d,'protected',v.user?'AES-128, password required to open':'opens without a password, restrictions applied')}});'''),
    ('del', r'''pdfTool('pdf-change-password''', r''''''),
    ('del', r'''pdfTool('pdf-restrict''', r''''''),
    ('sub', r'''t.bates||'');''', r'''t.bates||'').split('{datelong}').join(new Date().toLocaleDateString('en-US',{year:'numeric',month:'long',day:'numeric'})).split('{dateus}').join(new Date().toLocaleDateString('en-US'));'''),
    ('rep', r'''stampTool('pdf-add-text''', r'''stampTool('pdf-add-text','Add Text, Page Numbers & Dates','Stamp custom text, page numbers, Bates numbers or dates on chosen pages',[{k:'t',label:'Text ({n} page, {N} total, {bates}, {date}, {datelong}, {file})',def:'Page {n} of {N}',w:'280px'},POSOPT('bc'),{k:'dx',label:'Offset X',type:'number',def:0,w:'60px'},{k:'dy',label:'Offset Y',type:'number',def:0,w:'60px'},{k:'sz',label:'Size',type:'number',def:11,w:'50px'},{k:'c',label:'Color',type:'color',def:'#000000'},{k:'b',label:'Bold',type:'check'},{k:'st',label:'Numbers start at',type:'number',def:1,w:'60px'},{k:'dg',label:'Bates digits',type:'number',def:6,w:'50px'}],(v,x)=>{const s=v.st||1,t={...tokOf(x.doc,x),n:x.idx+s,N:x.count+s-1,bates:String(x.idx+s).padStart(Math.max(1,v.dg|0),'0')};return[{text:fillTok(v.t,t),pos:v.pos,dx:v.dx,dy:v.dy,size:v.sz||11,rgb:hex2rgb(v.c),bold:v.b,m:36}]},{suffix:'stamped'});'''),
    ('del', r'''stampTool('pdf-page-numbers''', r''''''),
    ('del', r'''stampTool('pdf-bates''', r''''''),
    ('del', r'''stampTool('pdf-add-date''', r''''''),
    ('sub', r''''Save with new metadata'),err,res)}});''', r''''Save with new metadata'),h('button',{onclick:async()=>{if(!doc){err.textContent='Choose a PDF first';return}try{showResult(res,pdfOut(await pdfBuild(doc.pages.map(pg=>({doc,pg})),{info:{}}),doc,'clean','all metadata removed'))}catch(e){err.textContent='Error: '+e.message}}},'Remove all metadata'),err,res)}});'''),
    ('sub', r"""name:'PDF Metadata',desc:'View and edit title, author and document info'""", r"""name:'PDF Metadata',desc:'View, edit or remove title, author, software and document info'"""),
    ('del', r'''pdfTool('pdf-strip-metadata''', r''''''),
    ('sub', r'''pdfTool('pdf-structure','PDF Structure Inspector',''', r'''const insp=[];const inspPart=(title,name,desc,o)=>insp.push([title,o.run]);inspPart('OVERVIEW','PDF Structure Inspector','''),
    ('sub', r'''pdfTool('pdf-page-count',''', r'''inspPart('PAGES AND PAPER SIZES','''),
    ('sub', r'''pdfTool('pdf-page-size',''', r'''inspPart('EVERY PAGE','''),
    ('sub', r'''pdfTool('pdf-version',''', r'''inspPart('VERSION AND FEATURES','''),
    ('after', r"""inspPart('VERSION AND FEATURES'""", r'''pdfTool('pdf-structure','PDF Inspector','Pages, paper sizes, version, encryption, fonts, attachments and annotations in one report',{auto:true,run:async(docs)=>{const out=[];for(const[t,f]of insp){const r=await f(docs);out.push('=== '+t+' ==='+String.fromCharCode(10)+r.text)}return{text:out.join(String.fromCharCode(10,10))}}});'''),
    ('sub', r'''const sigCanvas=async()=>{if(!sign){const f=imgIn.files[0];if(!f)throw new Error('Choose an image file');''', r'''const sigCanvas=async()=>{const f=imgIn.files[0];if(f||!sign){if(!f)throw new Error('Choose an image file');'''),
    ('sub', r'''sign?h('div',{},h('h4',{},'Draw your signature'),pad,h('div',{class:'row'},h('button',{onclick:()=>{px.clearRect(0,0,pad.width,pad.height);dirty=false}},'Clear'),typed)):h('div',{class:'row'},'Image: ',imgIn)''', r'''h('div',{},h('h4',{},'Draw or type a signature'),pad,h('div',{class:'row'},h('button',{onclick:()=>{px.clearRect(0,0,pad.width,pad.height);dirty=false}},'Clear'),typed),h('div',{class:'row'},'Or place an image instead (logo, stamp, scanned signature): ',imgIn))'''),
    ('sub', r'''imageStamp('pdf-sign','Sign PDF','Draw or type a signature and place it on chosen pages',true);''', r'''imageStamp('pdf-sign','Sign PDF & Add Image','Draw or type a signature, or place a logo, stamp or picture, on chosen pages',true);'''),
    ('del', r'''imageStamp('pdf-add-image''', r''''''),
    ('del', r'''for(const[id,name,desc,pl,mn,mx,df,extra]of FXT)''', r''''''),
    ('sub', r'''SEL(FXT.filter(x=>!['look','cbsim'].includes(x[0])).map(''', r'''SEL(FXT.map('''),
    ('sub', r'''{k:'c1',label:'Color 1',type:'color',def:'#1b1464'},{k:'c2',label:'Color 2',type:'color',def:'#ff8fc7'},{k:'format',label:'Format',...SEL(FMT),def:'same'},Q],(img,v)=>{const t=FXT.find(''', r'''{k:'c1',label:'Color 1 (shadows / ink / tint)',type:'color',def:'#1b1464'},{k:'c2',label:'Color 2 (highlights / paper)',type:'color',def:'#ff8fc7'},{k:'look',label:'Look (Film Looks)',...SEL([['noir','Noir'],['warm','Warm'],['cool','Cool'],['matte','Matte'],['fade','Faded'],['vivid','Vivid']]),def:'noir'},{k:'k',label:'Type (Color Blindness)',...SEL([['protan','Protanopia (red-blind)'],['deutan','Deuteranopia (green-blind)'],['tritan','Tritanopia (blue-blind)'],['achroma','Achromatopsia (no color)']]),def:'deutan'},{k:'inv',label:'Dark lines on white (Edge Detection)',type:'check'},{k:'format',label:'Format',...SEL(FMT),def:'same'},Q],(img,v)=>{const t=FXT.find('''),
    ('sub', r'''return runFx(v.fx,img,{...v,a,inv:false})''', r'''return runFx(v.fx,img,{...v,a})'''),
    ('sub', r"""'21 effects in one place: duotone, halftone, sketch, emboss, edges, posterize and more'""", r"""'All 21 effects in one place: grayscale, sepia, duotone, halftone, sketch, emboss, edges, blur, film looks, color blindness and more'"""),
    ('del', r'''convTool('jpg-to-png''', r''''''),
    ('del', r'''convTool('webp-to-jpg''', r''''''),
    ('del', r'''convTool('bmp-to-png''', r''''''),
    ('del', r'''convTool('any-to-png''', r''''''),
    ('del', r'''pxTool('remove-white''', r''''''),
    ('blk', r'''reg({id:'audio-trimmer''', r''''Trim & download WAV'))}});'''),
    ('blk', r'''reg({id:'audio-volume''', r'''output is clamped.'))}});'''),
    ('del', r'''audioProc('audio-fade''', r''''''),
    ('del', r'''audioProc('audio-channels''', r''''''),
    ('rep', r'''audioProc('audio-extract''', r'''audioProc('audio-convert','Audio Converter & Editor','Trim, change volume, fade, switch channels, resample and convert audio or a video soundtrack to WAV',[{k:'s',label:'Start (s)',type:'number',def:0,step:'any',w:'80px'},{k:'e',label:'End (s, 0 = end)',type:'number',def:0,step:'any',w:'80px'},{k:'g',label:'Gain %',type:'number',def:100,w:'70px'},{k:'fi',label:'Fade in (s)',type:'number',def:0,step:'any',w:'70px'},{k:'fo',label:'Fade out (s)',type:'number',def:0,step:'any',w:'70px'},{k:'m',label:'Channels',...SEL([['keep','Keep as is'],['mono','Mix to mono'],['dup','Mono duplicated to 2 channels'],['left','Left channel only'],['right','Right channel only'],['swap','Swap left and right'],['stereo','Make stereo (copy left to right if mono)']]),def:'keep'},{k:'sr',label:'Sample rate',...SEL([['0','Keep original'],['8000','8000 Hz'],['16000','16000 Hz'],['22050','22050 Hz'],['32000','32000 Hz'],['44100','44100 Hz'],['48000','48000 Hz'],['96000','96000 Hz']]),def:'0'},{k:'bits',label:'Bit depth',...SEL([['16','16-bit PCM'],['24','24-bit PCM'],['32','32-bit float']]),def:'16'}],async(c,sr,v)=>{let ch=clampT(c,sr,v.s,v.e);const g=(v.g??100)/100;if(g!==1)ch.forEach(d=>{for(let i=0;i<d.length;i++){const x=d[i]*g;d[i]=x>1?1:x<-1?-1:x}});ch=fadeIO(ch,sr,v.fi,v.fo);if(v.m&&v.m!=='keep')ch=chanMode(ch,v.m);let r=sr;if(+v.sr&&+v.sr!==sr){ch=await resampleOffline(ch,sr,+v.sr);r=+v.sr}return{chs:ch,sr:r}},{btn:'Process'});'''),
    ('del', r'''audioProc('audio-convert','Audio to WAV Converter''', r''''''),
    ('sub', r'''['mp4','MP4 (if supported)']]),def:'webm'}};''', r'''['mp4','MP4 (if supported)']]),def:'webm'},ar0:{k:'ar',label:'Crop to',...SEL([['0','No crop'],['1','1:1'],['0.8','4:5'],['0.5625','9:16'],['1.7778','16:9']]),def:'0'},w0:{k:'w',label:'Width px (0 = original)',type:'number',def:0,w:'90px'},rot0:{k:'rot',label:'Rotate',...SEL([['0','0°'],['90','90° clockwise'],['180','180°'],['270','270° clockwise']]),def:'0'},speed1:{k:'speed',label:'Speed ×',type:'number',def:1,min:.25,max:4,step:'any',w:'70px'},mute:{k:'mute',label:'Remove audio',type:'check'},kb:{k:'kbps',label:'Video kbps',type:'number',def:2500,w:'80px'}};'''),
    ('rep', r'''vidTool('video-convert''', r'''vidTool('video-convert','Video Editor & Converter','Trim, crop, resize, rotate, flip, change speed, remove audio or convert a video to WebM or MP4 (re-encoded in real time)',['s','e','ar0','w0','rot0','fx','fy','speed1','mute','kb','fmt'],{sc:100});'''),
    ('del', r'''vidTool('video-trim''', r''''''),
    ('del', r'''vidTool('video-crop''', r''''''),
    ('del', r'''vidTool('video-resize''', r''''''),
    ('del', r'''vidTool('video-mute''', r''''''),
    ('del', r'''vidTool('video-rotate''', r''''''),
    ('del', r'''vidTool('video-speed''', r''''''),
    ('rep', r'''tt('join-lines''', r'''tt('join-lines','Text','Join Lines & Remove Line Breaks','Combine lines with a separator; use a space to turn text into one paragraph',(s,o)=>{const BS=String.fromCharCode(92),d=(o.d||'').split(BS+'n').join(String.fromCharCode(10)).split(BS+'t').join(String.fromCharCode(9)),r=lines(s).filter(l=>!o.skip||l.trim()).join(d);return o.collapse?r.replace(/ {2,}/g,' ').trim():r},[{k:'d',label:'Separator',def:', '},{k:'skip',label:'Skip empty',type:'check',def:true},{k:'collapse',label:'Collapse repeated spaces',type:'check'}]);'''),
    ('del', r'''tt('remove-linebreaks''', r''''''),
    ('sub', r'''const alg={sha1:'SHA-1',sha256:'SHA-256',sha384:'SHA-384',sha512:'SHA-512'}[o.alg];''', r'''if(o.alg==='md5')return md5(enc.encode(s));if(o.alg==='crc32')return crc32(enc.encode(s)).toString(16).padStart(8,'0');const alg={sha1:'SHA-1',sha256:'SHA-256',sha384:'SHA-384',sha512:'SHA-512'}[o.alg];'''),
    ('sub', r'''SEL([['sha1','SHA-1'],['sha256','SHA-256'],['sha384','SHA-384'],['sha512','SHA-512']]),def:'sha256'}''', r'''SEL([['md5','MD5 (not for security)'],['sha1','SHA-1'],['sha256','SHA-256'],['sha384','SHA-384'],['sha512','SHA-512'],['crc32','CRC32 checksum']]),def:'sha256'}'''),
    ('sub', r"""'Hash Generator','SHA-1/256/384/512 and HMAC'""", r"""'Hash Generator','MD5, SHA-1/256/384/512, CRC32 and HMAC'"""),
    ('del', r'''tt('md5''', r''''''),
    ('del', r'''tt('crc32-text''', r''''''),
    ('rep', r'''tt('sql-format''', r'''tt('sql-format','Developer','SQL Formatter & Minifier','Line-break major clauses, or collapse SQL onto one line',(s,o)=>o.m==='min'?sqlMin(s):sqlFormat(s),[{k:'m',label:'Mode',...SEL([['fmt','Format (line breaks)'],['min','Minify (one line)']]),def:'fmt'}]);'''),
    ('del', r'''tt('sql-minify''', r''''''),
    ('sub', r'''tt('csv-json','Data','CSV to JSON','Convert CSV to JSON',''', r'''const CAP={};const ttCap=(id,cat,name,desc,fn,spec,o)=>{CAP[id]={fn,spec,o}};ttCap('c2j','Data','CSV to JSON','Convert CSV to JSON','''),
    ('sub', r'''tt('json-csv','Data','JSON to CSV','Convert an array of objects to CSV',''', r'''ttCap('j2c','Data','JSON to CSV','Convert an array of objects to CSV','''),
    ('sub', r'''reg({id:'csv-studio',''', r'''tt('csv-json','Data','CSV ⇄ JSON','Convert CSV to JSON or JSON to CSV (direction is detected automatically)',(s,o)=>{const t=s.trim(),dir=o.dir==='auto'?(t[0]==='['||t[0]==='{'?'j2c':'c2j'):o.dir;return CAP[dir].fn(s,dir==='c2j'?o:{...o,d:o.d==='tab'?String.fromCharCode(9):o.d})},[{k:'dir',label:'Direction',...SEL([['auto','Auto-detect'],['c2j','CSV → JSON'],['j2c','JSON → CSV']]),def:'auto'},{k:'d',label:'Delimiter',...SEL([[',','Comma'],[';','Semicolon'],['tab','Tab'],['|','Pipe']]),def:','},{k:'hdr',label:'First row is header (CSV → JSON)',type:'check',def:true},{k:'types',label:'Detect numbers/booleans (CSV → JSON)',type:'check',def:true}],{sample:'id,name,qty'+String.fromCharCode(10)+'1,Ada,12'+String.fromCharCode(10)+'2,Lin,8'});reg({id:'csv-studio','''),
    ('del', r'''calcTool('age','Utilities','Age Calculator''', r''''''),
    ('sub', r'''{k:'a',label:'From',type:'date',def:t},{k:'b',label:'To',type:'date',def:t}''', r'''{k:'a',label:'From (or birth date)',type:'date',def:t},{k:'b',label:'To (or as-of date)',type:'date',def:t}'''),
    ('sub', r'''const go=()=>{if(!vals.a||!vals.b){out.textContent='';return}let A=new Date(''', r'''const nxl=(A,B)=>{let nx=new Date(Date.UTC(B.getUTCFullYear(),A.getUTCMonth(),A.getUTCDate()));if(nx<=B)nx=new Date(Date.UTC(B.getUTCFullYear()+1,A.getUTCMonth(),A.getUTCDate()));return String.fromCharCode(10)+'Next birthday / anniversary of the earlier date: in '+Math.round((nx-B)/864e5)+' days'};const go=()=>{if(!vals.a||!vals.b){out.textContent='';return}let A=new Date('''),
    ('sub', r'''${y} years, ${m} months, ${d} days`};root.append(box,out);go()}});''', r'''${y} years, ${m} months, ${d} days${nxl(A,B)}`};root.append(box,out);go()}});'''),
    ('sub', r"""name:'Date Difference',desc:'Days, weeks and calendar span between dates'""", r"""name:'Date Difference & Age',desc:'Days, weeks, exact age and next birthday between two dates'"""),
    ('del', r'''reg({id:'file-type''', r''''''),
    ('sub', r"""desc:'Type by signature, hashes and hex dump'""", r"""desc:'Detect file type by contents, plus hashes and a hex dump'"""),
    ('sub', r'''no:pre+'-001',date:''', r'''type:title,no:pre+'-001',date:'''),
    ('sub', r'''<h2 style="margin-top:0">${esc(title)}</h2>''', r'''<h2 style="margin-top:0">${esc(S.type)}</h2>'''),
    ('sub', r'''form.append(fld('From','from','area'),''', r'''const noFld=fld('Document #','no');const PFX={'INVOICE':'INV','QUOTE':'QUO','RECEIPT':'REC','PURCHASE ORDER':'PO'};const typeSel=h('label',{style:'display:block;margin:6px 0'},'Document type ',h('select',{onchange:e=>{const o=S.type;S.type=e.target.value;if(S.no.indexOf(PFX[o]+'-')===0)S.no=PFX[S.type]+S.no.slice(PFX[o].length);noFld.querySelector('input').value=S.no;draw()}},...Object.keys(PFX).map(x=>h('option',{value:x,selected:x===S.type},x))));form.append(typeSel,fld('From','from','area'),'''),
    ('sub', r'''fld('Document #','no'),fld('Date',''', r'''noFld,fld('Date','''),
    ('sub', r'''invTool('invoice','Invoice Generator','INVOICE','INV','Line items, tax, discount; save as PDF via print');''', r'''invTool('invoice','Invoice, Quote & Receipt Generator','INVOICE','INV','Invoices, quotes, receipts and purchase orders with line items, tax and discount; save as PDF via print');'''),
    ('del', r'''invTool('quote''', r''''''),
    ('del', r'''invTool('receipt''', r''''''),
    ('del', r'''invTool('purchase-order''', r''''''),
    ('sub', r''''audio-inspector','audio-trimmer','audio-convert',''', r''''audio-inspector','audio-convert','''),
    ('sub', r"""'video-frames','video-target','video-trim','video-thumbs','video-gif','audio-extract','video-metadata'""", r"""'video-frames','video-target','video-convert','video-thumbs','video-gif','video-metadata'"""),
    ('sub', r'''return['file-inspector','file-type']''', r'''return['file-inspector']'''),
    ('sub', r'''const toolsOf=ids=>''', r'''const ALIAS={"pdf-delete":"pdf-extract","pdf-remove-range":"pdf-extract","pdf-reorder":"pdf-extract","pdf-reverse":"pdf-extract","pdf-oddeven":"pdf-extract","pdf-change-password":"pdf-protect","pdf-restrict":"pdf-protect","pdf-page-numbers":"pdf-add-text","pdf-bates":"pdf-add-text","pdf-add-date":"pdf-add-text","pdf-strip-metadata":"pdf-metadata","pdf-page-count":"pdf-structure","pdf-page-size":"pdf-structure","pdf-version":"pdf-structure","pdf-add-image":"pdf-sign","remove-white":"remove-bg","audio-trimmer":"audio-convert","audio-volume":"audio-convert","audio-fade":"audio-convert","audio-extract":"audio-convert","audio-channels":"audio-convert","video-trim":"video-convert","video-crop":"video-convert","video-resize":"video-convert","video-mute":"video-convert","video-rotate":"video-convert","video-speed":"video-convert","remove-linebreaks":"join-lines","md5":"hash","crc32-text":"hash","sql-minify":"sql-format","json-csv":"csv-json","age":"date-diff","file-type":"file-inspector","quote":"invoice","receipt":"invoice","purchase-order":"invoice","any-to-png":"batch-images","any-to-jpg":"batch-images","any-to-webp":"batch-images","jpg-to-png":"image-converter","png-to-jpg":"image-converter","jpg-to-webp":"image-converter","png-to-webp":"image-converter","webp-to-jpg":"image-converter","webp-to-png":"image-converter","avif-to-jpg":"image-converter","avif-to-png":"image-converter","bmp-to-png":"image-converter","gif-to-png":"image-converter","heic-to-jpg":"image-converter","fx-gray":"image-effects","fx-sepia":"image-effects","fx-invert":"image-effects","fx-duotone":"image-effects","fx-posterize":"image-effects","fx-threshold":"image-effects","fx-emboss":"image-effects","fx-edges":"image-effects","fx-sketch":"image-effects","fx-halftone":"image-effects","fx-pixelate":"image-effects","fx-colorize":"image-effects","fx-vignette":"image-effects","fx-grain":"image-effects","fx-blur":"image-effects","fx-sharpen":"image-effects","fx-gamma":"image-effects","fx-hue":"image-effects","fx-solarize":"image-effects","fx-look":"image-effects","fx-cbsim":"image-effects"};(()=>{try{for(const k of ['lk-fav','lk-recent']){const a=ls.get(k,[]),b=[...new Set(a.map(x=>ALIAS[x]||x))];if(b.length!==a.length||b.some((x,i)=>x!==a[i]))ls.set(k,b)}const u=ls.get('lk-uses',{});let ch=false;for(const k of Object.keys(u))if(ALIAS[k]){u[ALIAS[k]]=(u[ALIAS[k]]||0)+u[k];delete u[k];ch=true}if(ch)ls.set('lk-uses',u);const fix=()=>{const m=location.hash.match(/^#[/]tool[/](.+)$/);if(m&&ALIAS[m[1]])history.replaceState(null,'','#/tool/'+ALIAS[m[1]])};fix();addEventListener('hashchange',fix)}catch(e){}})();const toolsOf=ids=>'''),
    ('sub', r'''return['json','json-csv']''', r'''return['json','csv-json']'''),
    ('sub', r"""'Convert between PNG, JPEG, WebP and AVIF'""", r"""'Convert between PNG, JPEG (JPG), WebP and AVIF, e.g. JPG to PNG, PNG to JPG, HEIC or BMP to JPG'"""),
    ('sub', r"""'Make plain backgrounds transparent: logos, products, signatures'""", r"""'Make plain or white backgrounds transparent: logos, products, signatures'"""),
    ('sub', r"""'Pages, paper sizes, version, encryption, fonts, attachments and annotations in one report'""", r"""'Page count, page sizes, PDF version, encryption, fonts, attachments and annotations in one report'"""),
    ('sub', r"""desc:'View, edit or remove title, author, software and document info'""", r"""desc:'View, edit, strip or remove title, author, software and document info'"""),
    ('sub', r"""'Line-break major clauses, or collapse SQL onto one line'""", r"""'Format SQL with line breaks, or minify it onto one line'"""),
    ('sub', r"""remove audio or convert a video to WebM or MP4 (re-encoded in real time)'""", r"""mute or remove audio, or convert a video to WebM or MP4 (re-encoded in real time)'"""),
    ('sub', r"""'Resize, convert and compress many images into a ZIP'""", r"""'Resize, convert (JPG to PNG, PNG to WebP and more) and compress many images into a ZIP'"""),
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
