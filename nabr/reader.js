/* made by tools/pull.py from ../mushaf/reader.js: do not edit here */
/* The mushaf reader. Quran Engine (quran.ws) draws the printed page; nothing here touches the text or moves a word.
   Layers: DATA (files) · PAGE (one drawn page) · BOOK (pages side by side, turning, zoom) · the host builds its own controls.
   const m=await Mushaf(box,{...}); m.go(548); m.select('59:23'); m.hide('page'); m.follow('59:23',8); m.on=(what,value)=>{}
   Colours never share a meaning: ink = names or tajweed (one at a time) · sage (cream) or yellow (sepia) band = chosen · rose band = being recited · violet shade = where a reciter stopped and what he read again. */
{
const {QvpEngine,CanvasRenderer,Sel,LAYER}=QVP;
const here=document.currentScript.src.replace(/[^/]*$/,'');
const CDN='https://cdn.quran.ws/qvp/v0.9.0/';              /* a fixed version, never "latest" */
const pad3=n=>String(n).padStart(3,'0');
const TOTAL=604;

/* ---- colours: chosen by the owner, see docs/ROUND12.md */
const BAND=75,RING=47,MARGIN=57,LETTER=76;                  /* Warsh 1440 · Sousi 1437 · Warsh margin frame · Hafs 1441 lettering */
const THEMES={
 rose:{paper:'#fbf7ee',ink:'#1c1916',desk:'#ece4d6',head:'#a3606b',title:'#7a2f45',num:'#6d2d3c',foot:'#75503f',allah:'#b03a52',name:'#3f7055',sel:'#a5bf8654',now:'#e08a9a4d',letter:'#c2185b',stop:'#8468ad',
  keep:{1:'#a04a5c',2:'#a85667',3:'#a04a5c',4:'#f3d9d6',5:'#fffaf5'},orn:{paper:'#fffaf5',c:['#f7e6e4','#cfdac6','#e7b9bf','#dcc8a8','#9fb597','#8a5a63'],ring:['#f3cfcb','#e7b9bf','#b0606f','#8a5a63'],mg:['#fbecea','#dcc8a8','#e7b9bf','#c06f80','#8a5a63']}},
 sepia:{paper:'#f4edde',ink:'#2b2118',desk:'#e6dccb',head:'#96584f',title:'#743342',num:'#6b3038',foot:'#6f4d38',allah:'#a8324a',name:'#37664c',sel:'#e6c25a45',now:'#cf6f7a47',letter:'#b01650',stop:'#7a5c9c',
  keep:{1:'#9c4657',2:'#a45263',3:'#9c4657',4:'#eed3bd',5:'#faf4e6'},orn:{paper:'#faf4e6',c:['#f0dccb','#c9cfae','#dfae9f','#d3b98d','#96a67e','#815548'],ring:['#ecc7b4','#dfae9f','#a65a58','#815548'],mg:['#f3dccb','#d3b98d','#dfae9f','#b56a62','#815548']}},
 dark:{paper:'#1f1b19',ink:'#ebe2d6',desk:'#151210',head:'#c9929b',title:'#f0c9cd',num:'#f0d3d4',foot:'#b99a86',allah:'#f08ea0',name:'#97c9a6',sel:'#d6a56a38',now:'#e58a9b4a',letter:'#ff9db3',stop:'#8a6fc4',dark:true,
  keep:{1:'#e3a3ad',2:'#dc98a3',3:'#e3a3ad',4:'#8a4a56',5:'#3a1f24'},orn:{paper:'#2a2321',c:['#3d2c2d','#3c4637','#71464e','#6b5a40','#63775b','#c79aa0'],ring:['#4a3033','#71464e','#b5727e','#c79aa0'],mg:['#3d2c2d','#6b5a40','#71464e','#b5727e','#c79aa0']}}};
const palette=t=>[[BAND,1,t.orn.paper],...t.orn.c.map((c,i)=>[BAND,i+2,c]),[RING,1,t.orn.paper],...t.orn.ring.map((c,i)=>[RING,i+2,c]),
 [LETTER,0,t.head]];

/* ---- DATA: every file once, again after a failure */
const kept=new Map();
const get=(url,as)=>{if(!kept.has(url)){const p=fetch(url).then(r=>{if(!r.ok)throw Error(r.status+' '+url);return as=='bytes'?r.arrayBuffer().then(b=>new Uint8Array(b)):as=='text'?r.text():r.json()});kept.set(url,p);p.catch(()=>kept.delete(url));if(as=='bytes'&&/qv[pl]$/.test(url)){/* the page object keeps what it needs */p.then(()=>setTimeout(()=>kept.delete(url),0),()=>{})}}return kept.get(url)};

/* ---- the basmalah above a surah is one outline in the print. Its closed shapes are sorted by where they stand: the name's eight, and the rest.
   Two drawings exist, the long one and that of page 2; tools/mushaf/engine_all.mjs checks all 112. */
const basmalahShapes=(page,d)=>{const t=page.table,s=page.pts,A=[],N=[2,2,4,6,0];let k=t[d.firstPath*8+2],c;
 for(let o=t[d.firstPath*8],e=o+t[d.firstPath*8+1];o<e;o++){const q=page.ops[o];if(q==0)A.push(c={o:[],l:1e9,r:-1e9});const v=s.slice(k,k+=N[q]);c.o.push([q,v]);for(let i=0;i<v.length;i+=2){c.l=Math.min(c.l,v[i]-d.x0);c.r=Math.max(c.r,v[i]-d.x0)}}
 const[l,r]=d.x1-d.x0>150?[103.05-.1,120.6]:[59.1,74.5];A.forEach(c=>c.name=c.l>=l&&c.r<=r);return A.filter(c=>c.name).length==8?A:null};
function basmalah(page,d){const A=basmalahShapes(page,d);if(!A)return null;const a=[new Path2D(),new Path2D()];
 for(const c of A){const p=a[+c.name];for(const[q,v]of c.o)q==0?p.moveTo(...v):q==1?p.lineTo(...v):q==2?p.quadraticCurveTo(...v):q==3?p.bezierCurveTo(...v):p.closePath()}return a}

window.basmalahShapes=basmalahShapes;
window.Mushaf=async(box,O={})=>{
 const base=O.pages||CDN,opt={names:2,theme:'rose',spread:'auto',page:'auto',tajweed:0,tjOff:[],...O.set},on=(w,v)=>api.on?.(w,v);
 const [engine,ornBytes,NM]=await Promise.all([get(here+'engine/qvp_ffi.wasm','bytes').then(b=>QvpEngine.init(b)),get(base+'ornaments.qvo','bytes'),get(here+'names.json')]);
 const orn=engine.loadOrnaments(ornBytes),SPLIT=NM.split;
 /* tajweed: the colours of Dar al-Maarifa's printed mushaf, letter by letter, from quran-ws/quran-tajweed. Nothing is worked out here. */
 let tj=null;const needTj=async()=>tj||=engine.loadTajweed(await get(O.tajweed||'https://cdn.quran.ws/tajweed/v0.3.0/dar-al-maarifa.qtd','bytes'));
 const tjInk=c=>{if(!THEMES[opt.theme].dark)return c;const h=[1,3,5].map(i=>parseInt(c.slice(i,i+2),16)),l=(h[0]*.3+h[1]*.59+h[2]*.11)/255,k=l<.5?(.62-l)/(1-l):0;return'#'+h.map(v=>Math.round(v+(255-v)*k).toString(16).padStart(2,'0')).join('')};
 if(opt.tajweed)await needTj().catch(()=>opt.tajweed=0);
 /* our word numbers <-> the engine's: six ayat only */
 const ours=(k,w)=>k in SPLIT&&w>SPLIT[k]?w-1:w,theirs=(k,w)=>k in SPLIT?(w>SPLIT[k]?[w+1]:w==SPLIT[k]?[w,w+1]:[w]):[w];

 /* ---- PAGE */
 const pages=new Map();
 const load=n=>{if(!pages.has(n)){const p=(async()=>{const b=base+pad3(n),[q,l,w]=await Promise.all([get(b+'.qvp','bytes'),get(b+'.qvl','bytes').catch(()=>null),get(b+'.words.json','text')]);
   const p=engine.loadPage(q);p.n=n;p.N0=p.nPaths;p.attachWords(w);if(l)p.attachLetters(l);await O.ease?.(p);
   p.bas=p.decorations.filter(d=>d.decoration==2).map(d=>({line:d.line,path:d.firstPath,s:basmalah(p,d)})).filter(b=>b.s);
   const list=p.dressDrawList.bind(p);                      /* inks of the labels, and the running head drawn in to the width of the text */
   p.dressDrawList=()=>{const t=THEMES[opt.theme],H=headFit(p),F=frames(p);let i=-1;const D=list();
    D.forEach(o=>{if(o.kind=='margin_frame'&&o.part==2){const f=F[++i];if(!f)return;const top=(o.transform[5]-f.y)*f.k+f.y-6,two=D.some(q=>q.kind=='margin_frame'&&q.part==5&&q.transform[5]>f.y+8&&q.transform[5]<f.y+70),bot=two?2*f.y-top:f.y+24*f.k;f.d=top<1?1-top:bot>574?574-bot:0}});i=-1;
    /* the ring of the ayah read last: the same drawing with its colours turned round, the ground filled and the lines in the colour of the paper */const km=p.km&&D.find(o=>o.kind=='ayah_mark'&&Math.hypot(o.transform[4]+9.55-p.km.cx,o.transform[5]+12.42-p.km.cy)<4)?.placement,K=t.keep;
    return D.map(o=>{if(km!=null&&o.kind=='ayah_mark'&&o.placement==km)return{...o,color:QVP.rgba(K[o.part]||K[5])};if(o.kind=='margin_frame'){if(o.part==2)i++;return F[i]?place(tintMargin(o,t),F[i]):o}if(o.kind!='lettering')return o;
     const T=o.transform;if(F.length&&(T[4]<0||T[4]>338)){const f=F.reduce((a,b)=>Math.abs(b.y-T[5])<Math.abs(a.y-T[5])?b:a);return place({...o,color:QVP.rgba(t.title)},f)}
     if(T[5]>300)return{...o,color:QVP.rgba(t.foot)};if(!H)return{...o,color:QVP.rgba(t.head)};
     const{s,x,y}=H;return{...o,color:QVP.rgba(t.head),transform:[T[0]*s,T[1]*s,T[2]*s,T[3]*s,T[4]*s+x,(T[5]-y)*s+y]}})};
   paint(p);return p})();pages.set(n,p);p.catch(()=>pages.delete(n))}return pages.get(n)};
 const ready=new Map();
 const headFit=p=>{const L=p.L,D=p.dressLabels?.()||[],u=v=>(v-L.offsetX)/L.scale,a=D.find(d=>d.label=='surah_name'),j=D.find(d=>d.label=='juz');if(!L||!a||!j)return null;const l=Math.min(u(a.x0),u(j.x0)),r=Math.max(u(a.x1),u(j.x1)),A=8.5,Z=334,s=(Z-A)/(r-l);return{s,x:A-l*s,y:(a.baseline-L.offsetY)/L.scale}};
 const tintMargin=(o,t)=>{const m=t.orn.mg,c={2:m[0],3:m[1],4:m[2],6:m[4],7:t.orn.paper}[o.part];
   if(o.gradient)return {...o,gradient:{...o.gradient,stops:o.gradient.stops.map((s,i,a)=>({...s,color:QVP.rgba(i*2<a.length?m[3]:m[2])}))}};
   return c?{...o,color:QVP.rgba(c)}:o};
 /* where the name begins in a word: after a joined و ف ب ت ك or أ, never inside the name */
 const from=(t,allah)=>{const i=[...t].indexOf('ٱ');return i>0&&(allah||i<=2)?i:0};
 function paint(p){const t=THEMES[opt.theme];(p.rules||[]).forEach(h=>p.removeStyle(h));p.rules=[];
  p.setDefaultColor(t.ink);p.theme({ink:t.ink,numeral:t.num,ayahMark:t.num,headers:t.title});
  p.bas.forEach(b=>p.rules.push(p.style(Sel.path(b.path),t.ink+'00',{layer:LAYER.TOP})));
  if(opt.tajweed&&tj)tj.header.legend.forEach((g,i)=>opt.tjOff.includes(i)||g.classes.forEach(c=>p.rules.push(p.styleTajweed(tj,{classIndex:c,color:tjInk(g.color)}))));
  else if(opt.names)for(const w of p.words){const N=NM.names[w.surah+':'+w.ayah]?.find(x=>x[0]==w.word);if(!N||(N[1]&&opt.names<2))continue;
   const f=from(p.wordForm(w.index,'qpc')||w.text,!N[1]);p.rules.push(p.style(f&&p._letters?Sel.wordChars(w.index,f,99):Sel.word(w.index),N[1]?t.name:t.allah,{layer:20}))}
  rim(p);p.look=(p.look||0)+1}
 let KP='';const rim=p=>{if(p.kr!=null){p.removeStyle(p.kr);p.kr=null}p.km=KP&&p.ayahMarks().find(d=>d.surah+':'+d.ayah==KP)||null;if(p.km)p.kr=p.style(Sel.path(p.km.numeralPath),THEMES[opt.theme].keep[5],{layer:LAYER.TOP})};
 /* two ways to set the page: 'mushaf' keeps the printed margin with its juz, hizb and sajdah marks; 'full' gives the room to the text. The text itself is the same drawing in both. */
 const full=()=>opt.page=='auto'?phone:opt.page=='full';
 function dress(p,phone){const t=THEMES[opt.theme],f=full();p.dress(orn,{surahHeader:BAND,ayahMark:RING,ayahMarkScale:O.ring||1.12,labels:f&&!phone?false:f?['surah_name','juz','page_number']:['surah_name','juz','page_number','margin_mark'],...(f?{}:{marginFrame:MARGIN}),lettering:LETTER,atBinding:!f&&p.n>2,colors:palette(t)})}
 const spec=(p,w,h,phone)=>{const f=full(),side=w*(phone?.022:f?.042:.02),fold=!f&&p.n>2?w*(phone?.012:.03):side,out=!f&&p.n>2?0:side;
  return{viewportW:w,viewportH:h,surahFrames:false,padLeft:p.n%2?fold:out,padRight:p.n%2?out:fold,padTop:h*(phone?.012:f?.018:.022),padBottom:h*(phone?.012:f?.018:.02)}};
 /* the marks in the margin: a little under the printed size so they stay out of the eye's way, in the middle of the margin, and never off the paper */
 function frames(p){const L=p.L,D=(p.dressLabels?.()||[]).filter(d=>d.label=='margin_mark');if(!D.length)return[];const u=v=>(v-L.offsetX)/L.scale,y=v=>(v-L.offsetY)/L.scale,left=u(D[0].x0)<100,edge=left?u(-L.fitX/L.fitScale):u((PW-L.fitX)/L.fitScale),text=left?7.2:335.5,room=Math.abs(text-edge),k=Math.min(.8,(room-(phone?8:19))/43);
  return D.map(d=>({x0:(u(d.x0)+u(d.x1))/2,x:(edge+text)/2-(left?-1:1)*1,y:(y(d.ink.y0)+y(d.ink.y1))/2,k,d:0}))}
 const place=(o,f)=>{const T=o.transform,k=f.k;return{...o,transform:[T[0]*k,T[1]*k,T[2]*k,T[3]*k,(T[4]-f.x0)*k+f.x,(T[5]-f.y)*k+f.y+f.d]}};
 function drawInto(p,canvas,view,dpr){const r=canvas.r||(canvas.r=new CanvasRenderer(canvas));/* the engine keeps the ornaments as a picture: made again when the filled ring changes */if(r.km!==p.km){r.km=p.km;r.ornamentKey=''}p.tick(performance.now());r.draw(p,view,dpr);const t=THEMES[opt.theme],c=r.ctx;
  for(const b of p.bas){r.setGroupTransform(c,p,view,b.line-1>=0?p.pathLine(b.path):0,dpr);c.fillStyle=t.ink;c.fill(b.s[0],'evenodd');c.fillStyle=opt.names&&!opt.tajweed?t.allah:t.ink;c.fill(b.s[1],'evenodd')}
  O.over?.(p,c,view,dpr);disc(p,c,view,dpr);folds(p,c,view,dpr);tints(p,c,view,dpr)}
 /* the ground inside the filled ring, under its number */
 function disc(p,c,view,dpr){const d=p.km&&p.ayahMarksView().find(d=>d.decoration==p.km.decoration);if(!d)return;c.save();c.globalCompositeOperation='destination-over';c.setTransform(dpr*view.scale,0,0,dpr*view.scale,dpr*view.offsetX,dpr*view.offsetY);c.fillStyle=THEMES[opt.theme].keep[1];c.beginPath();c.arc(d.cx,d.cy,d.r*.745,0,7);c.fill();c.restore()}

 /* ---- the parts a page is memorised in: the colour of its topic, deeper and lighter by turns, so that one part is told from the next. TN(ayah) = a ground 0-15, or null for none; TC = those grounds for each paper (tools/tones.py, handed in by index.html); laid under everything that is already drawn */
 let TN=null,TC=null,tv=0;
 function tints(p,c,view,dpr){if(!TN)return;const S=sel&&!(wp&&sel.kind=='word')?sel.keys:null,key=p.fitKey+tv+(S?[...S].join():'');if(p.tk!=key){p.tk=key;const by=new Map;for(const w of p.words){const k=w.surah+':'+w.ayah,t=S?.has(k+':'+w.word)?-1/* what is chosen lies on the bare paper, so that its colour stays clean */:TN(k);if(t!=null)(by.get(t)||by.set(t,[]).get(t)).push(w.index)}const A=[...by].flatMap(([t,I])=>[...p.wordBandsView(I,{height:'lineSpacing',padX:.6,padY:0})].map(b=>({t,x0:b.x0,x1:b.x1,y0:b.y0,y1:b.y1})));
   /* the ring of an ayah's number belongs to the words before it: the ground runs on under it, to the next band or to the edge of the text */
   const l=Math.min(...A.map(b=>b.x0)),r=Math.max(...A.map(b=>b.x1)),near=(r-l)*.14,rows=new Map;for(const b of A){const y=Math.round((b.y0+b.y1)/8);const q=rows.get(y)||rows.get(y-1)||rows.get(y+1);q?q.push(b):rows.set(y,[b])}
   for(const q of rows.values()){q.sort((a,b)=>b.x0-a.x0);if(r-q[0].x1<near)q[0].x1=r;q.forEach((b,i)=>{b.o=b.x0;const to=q[i+1]?q[i+1].x1:b.x0-l<near?l:b.x0;b.x0=Math.min(b.x0,to)})}/* the edges of the whole: a little air beside the text, four soft corners */for(const b of A){if(b.x1==r)b.x1+=3;if(b.x0==l)b.x0-=3}p.tb=[l-3,Math.min(...A.map(b=>b.y0)),r+3,Math.max(...A.map(b=>b.y1))];p.tg=A}
  c.save();c.globalCompositeOperation='destination-over';c.setTransform(dpr*view.scale,0,0,dpr*view.scale,dpr*view.offsetX,dpr*view.offsetY);const[l,u,r,d]=p.tb;c.beginPath();c.roundRect?c.roundRect(l,u,r-l,d-u,6):c.rect(l,u,r-l,d-u);c.clip();for(const b of p.tg){if(b.t<0){/* only the ring after it, in the same colour as its words */const w=b.o-1-b.x0;/* their band reaches 1 further than this one */if(w>1){c.fillStyle=THEMES[opt.theme].sel;c.fillRect(b.x0,b.y0,w,b.y1-b.y0)}continue}c.fillStyle=TC[opt.theme][b.t];c.fillRect(b.x0,b.y0,b.x1-b.x0,b.y1-b.y0)}c.restore()}

 /* ---- where the reciter stopped (data/waqf.json). Like a fold in the paper: a shade that ends sharply after the word he stopped at. Where he read again, the shade reaches back to the word he began from.
    It is laid under the ink that is already drawn, never over it, and has no dot or stroke that could be taken for a mark of the script. Without WQ nothing at all is drawn.
    One stop chosen: its words again are deep, what is read next up to the following stop is faint, and the other folds step back. */
 let WQ=null,wp=null;
 const wnext=(k,s)=>{const L=WQ?.w[k],i=L?L.findIndex(x=>x[0]==s):-1;return i<0?null:{k,stop:s,start:L[i][1],end:WQ.held.includes(k)?null:L[i+1]?.[0]??WQ.n[k]}};
 const wbands=(p,k,a,b)=>{const I=[];for(let i=a;i<=b;i++)for(const x of theirs(k,i)){const j=p.wx[k]?.[x];if(j==null)return[];I.push(j)}return I.length?p.wordBandsView(I,{height:'lineSpacing',padX:0,padY:0}):[]};
 const wgeo=p=>{const key=p.fitKey+WQ.v;if(p.wk==key)return p.wg;p.wk=key;p.wx={};for(const w of p.words)(p.wx[w.surah+':'+w.ayah]??={})[w.word]=w.index;p.wg=[];
  for(const k in p.wx)for(const[s,b]of WQ.w[k]||[]){const e=wbands(p,k,s,s),q=wbands(p,k,Math.min(b,s),s);if(e.length&&q.length)p.wg.push({k,s,again:b<=s,e:e.at(-1),q})}return p.wg};
 function folds(p,c,view,dpr){if(!WQ)return;const G=wgeo(p),V=THEMES[opt.theme].stop,A=n=>V+Math.round(n*255).toString(16).padStart(2,'0'),N=THEMES[opt.theme].dark,D=N?1.25:1;
  const box=(b,x0,x1,l,r,a)=>{const h=b.y1-b.y0;c.fillStyle=A(a*D);c.beginPath();c.roundRect(x0,b.y0+h*.1,x1-x0,h*.84,[l,r,r,l]);c.fill()};
  c.save();c.globalCompositeOperation='destination-over';c.setTransform(dpr*view.scale,0,0,dpr*view.scale,dpr*view.offsetX,dpr*view.offsetY);
  for(const g of G){/* a stop says nothing about a word that is still hidden */if(hid&&p.words.some(w=>w.surah+':'+w.ayah==g.k&&theirs(g.k,g.s).includes(w.word)&&dark(w)))continue;const on=wp&&wp.k==g.k&&wp.stop==g.s,m=on?1.5:wp?.5:1,b=g.e,h=b.y1-b.y0,x=b.x0-1,F=c.createLinearGradient(x,0,x+11,0);/* at night the light ink needs a darker ground, so the edge is no brighter than the shade allows */F.addColorStop(0,A((N?.2:.27)*m*D));F.addColorStop(1,A(0));c.fillStyle=F;c.fillRect(x,b.y0+h*.1,11,h*.84);
   if(g.again)g.q.forEach((b,i,q)=>{const z=i==q.length-1;box(b,z?x:b.x0,b.x1+.8,0,i?0:5,on?.2:.1*m)})}
  if(wp?.end&&p.wx[wp.k]){const a=Math.max(wp.start,wp.stop+1);if(a<=wp.end)for(const b of wbands(p,wp.k,a,wp.end))box(b,b.x0,b.x1,0,0,.075)}
  c.restore()}

 /* ---- BOOK */
 box.classList.add('mf');box.innerHTML='<div class="mf-b" dir="rtl" tabindex="0" role="region" aria-label="มุศฮัฟ"></div><canvas class="mf-z" hidden></canvas>';
 const B=box.firstChild,Z=box.lastChild,secs=new Map();let two,phone,tall,RIM=1,W,H,PW,PH,at=O.page||1,N;
 const DPR=()=>Math.min(3,Math.max(2,devicePixelRatio||1));
 function build(){W=box.clientWidth;H=box.clientHeight;/* a phone on its side: one page as wide as the screen, read by scrolling, for a whole page would be too small */tall=!!window.NB?.tall||O.tall!==false&&H<440&&innerWidth>innerHeight;two=!tall&&(opt.spread=='two'||(opt.spread=='auto'&&W/H>(window.NB?.on?1.6:1.12)));phone=tall||!two&&W<600&&innerWidth<600;const R=full()?.655:.69;
  PW=phone?W:Math.min(two?W/2:W,H*R);if(!two&&PW>W*.93)PW=W;PH=two?Math.min(H,PW/R*1.04):H;if(!phone&&!two)PH=Math.min(H,PW/R*1.06);
  if(tall){PW=Math.round(Math.min(W,760,Math.max(470,H*1.62)));PH=Math.round(PW/.655)}box.classList.toggle('tall',tall);box.classList.toggle('two',two);box.classList.toggle('phone',phone);box.classList.toggle('full',full());box.style.setProperty('--pw',PW+'px');box.style.setProperty('--ph',PH+'px');
  RIM=two?1:2;end(true);secs.clear();B.textContent='';N=two?TOTAL/2:TOTAL;jump(at)}
 const idx=n=>two?(n-1)>>1:n-1,first=i=>two?i*2+1:i+1;
 /* only this opening and its neighbours exist (two leaves on either side of a single page, so that quick turns never meet an empty one); they lie drawn and unseen */
 const sheet=i=>{if(i<0||i>=N)return null;let s=secs.get(i);if(!s){s=document.createElement('section');const n=first(i);s.innerHTML=`<div class="mf-i">${(two?[n,n+1]:[n]).map(n=>`<div class="mf-p ${n%2?'odd':'even'}" data-n="${n}" role="img" aria-label="หน้า ${n}"></div>`).join('')}</div>`;secs.set(i,s);B.append(s)}return s};
 const lay=()=>{const i=idx(at);sheet(i);for(const[k,s]of secs)s.className=k==i?'cur':''};
 function jump(n){end(true);at=first(idx(n));lay();if(tall)B.scrollTop=0;near()}
 async function near(){const i=idx(at);for(const[d,s]of secs)if(Math.abs(d-i)>RIM){s.querySelectorAll('canvas').forEach(c=>{c.width=c.height=0});s.remove();secs.delete(d)}
  for(const [n]of pages)if(Math.abs(idx(n)-i)>4){const p=pages.get(n);pages.delete(n);ready.delete(n);p.then(p=>p.free(),()=>{})}
  for(const d of two?[i,i+1,i-1]:[i,i+1,i-1,i+2,i-2]){while(T)await new Promise(r=>setTimeout(r,40));if(idx(at)!=i)return;const s=sheet(d);if(s)for(const e of s.firstChild.children)await show(e);if(idx(at)!=i)return}}
 async function show(e,again){const n=+e.dataset.n;let c=e.querySelector('canvas');if(c&&!again&&c.p===ready.get(n))return;const w=W,s=PW;
  try{const p=await load(n);if(!e.isConnected||w!=W||s!=PW||Math.abs(idx(n)-idx(at))>RIM)return;ready.set(n,p);p.rw=null;e.classList.remove('bad');e.querySelector('button')?.remove();if(!W)return;
   if(!c){c=document.createElement('canvas');e.append(c)}const k=DPR();const cw=Math.round(PW*k),ch=Math.round(PH*k);if(c.width!=cw||c.height!=ch){c.width=cw;c.height=ch}
   const key=[PW,PH,phone,opt.theme,opt.page].join();if(p.fitKey!=key){p.undress();p.L=p.layout(spec(p,PW,PH,phone));dress(p,phone);p.L=p.layout(spec(p,PW,PH,phone));p.fitKey=key}
   veil(p);c.p=p;c.view={scale:p.L.fitScale,offsetX:p.L.fitX,offsetY:p.L.fitY};redraw(c)
  }catch(x){console.warn(x);if(!e.querySelector('canvas,button')){e.classList.add('bad');e.innerHTML=`<button>${O.missing?.(n)||`เปิดหน้า ${n} ไม่ได้ แตะเพื่อลองใหม่`}</button>`;e.firstChild.onclick=()=>show(e)}}}
 const redraw=c=>drawInto(c.p,c,c.view,DPR());
 const shown=()=>[...B.querySelectorAll('canvas')].filter(c=>c.p);
 const front=()=>[...(secs.get(idx(at))?.querySelectorAll('canvas')||[])].filter(c=>c.p);
 const refresh=()=>{shown().forEach(redraw);z&&zdraw()};
 /* ---- turning a leaf. The outer edge is lifted and drawn across; the paper bends at a fold that moves half as fast as the edge, and the back of the leaf shows.
    In an open book that back is the next right-hand page itself; alone, it is blank paper with the ink showing faintly through. Only transforms change, so it keeps up with the finger.
    t: 0 = lying on the left, 1 = turned. up = the leaf's own opening, under = the one beneath */
 let T=null;const calm=()=>matchMedia('(prefers-reduced-motion:reduce)').matches;
 function begin(d){end(true);const i=idx(at),u=d>0?i:i-1,up=sheet(u),un=sheet(u+1);if(u<0||!un)return null;
  const f=document.createElement('div');f.className='mf-f';f.innerHTML='<i class="mf-s1"></i><div class="mf-c"><div class="mf-p '+(two?'odd':'mf-bk')+'"></div><i></i></div><i class="mf-s2"></i>';
  const src=(two?un:up).firstChild.children[0].querySelector('canvas');if(src?.width){/* alone, the back is a faint shadow of the ink: a small copy is enough, and quick */const c=document.createElement('canvas'),k=two?1:.4;c.width=src.width*k;c.height=src.height*k;c.getContext('2d').drawImage(src,0,0,c.width,c.height);f.children[1].firstChild.append(c)}
  up.className='cur up';un.className='cur';B.append(f);on('turn',d);T={d,i,up,un,f,t:d>0?0:1,L:(W-(two?2*PW:PW))/2,y:tall?0:(H-PH)/2};f.style.cssText=`top:${T.y}px;height:${PH}px`;bend(T.t);return T}
 function bend(t){const q=T;q.t=t=Math.max(0,Math.min(1,t));const d=PW*t,fold=q.L+d,k=Math.sin(Math.PI*Math.min(1,t*1.02)),x=(e,v)=>e.style.transform=`translate3d(${v}px,0,0)`,[s1,c,s2]=q.f.children;
  x(q.up,fold);x(q.up.firstChild,-fold);x(c,fold);x(c.firstChild,d-PW);c.lastChild.style.transform=`scaleX(${Math.max(.02,Math.min(1,d/PW))})`;c.lastChild.style.opacity=.35+.65*k;
  x(s1,fold-60);s1.style.opacity=k*.9;x(s2,fold+d);s2.style.opacity=k;if(!two)q.f.style.opacity=W>PW?Math.min(1,(1-t)*4):1}
 function run(to,ms,ease,done){const q=T,a=q.t,t0=performance.now();const f=n=>{if(T!=q)return;const p=Math.min(1,Math.max(0,(n-t0)/ms));bend(a+(to-a)*ease(p));p<1?q.raf=requestAnimationFrame(f):done()};q.raf=requestAnimationFrame(f)}
 function end(quick){const q=T;if(!q)return;T=null;cancelAnimationFrame(q.raf);q.f.remove();q.up.style.transform=q.up.firstChild.style.transform='';lay();if(q.gone){if(tall)B.scrollTo({top:0,behavior:quick?'instant':'smooth'});near();if(hid)veils()}on('rest',at)}
 const out=p=>1-Math.pow(1-p,3),both=p=>p<.5?4*p*p*p:1-Math.pow(-2*p+2,3)/2;
 /* the reader's place changes the moment the leaf is let go; the heavy work waits until it lies flat */
 function fall(go,ms,ease){const q=T;if(go){q.gone=true;at=first(q.i+q.d);on('page',at)}if(T==q)run((q.d>0)==go?1:0,ms,ease,()=>end())}
 function turnTo(d,ms){const i=idx(at)+d;if(i<0||i>=N)return;if(z)unzoom();if(calm()||!begin(d)){at=first(i);lay();on('page',at);near();if(hid)veils();on('rest',at);return}fall(true,ms||680,both)}
 function swipe(x,y,e){if(!g||g.hold||z||pin)return false;const dx=x-g.x,dy=y-g.y;if(!g.turn){if(Math.abs(dx)<7||Math.abs(dx)<Math.abs(dy)*(tall?1.3:.8))return false;const d=dx>0?1:-1;if(!begin(d)){g.turn=9;return false}g.turn=d;g.x1=x;g.v=0;g.tm=performance.now()}
  if(g.turn==9||!T)return false;if(e?.cancelable)e.preventDefault();const n=performance.now(),dt=Math.max(1,n-g.tm);g.v=g.v*.6+(x-g.x1)/dt*.4;g.x1=x;g.tm=n;const w=PW*(two?2:1.35),p=(x-g.x-(g.turn>0?7:-7))/w;bend(g.turn>0?p:1+p);return true}
 function drop(q,cancel){if(!T)return;const v=performance.now()-q.tm>90?0:q.v*q.turn,far=q.turn>0?T.t:1-T.t,go=!cancel&&(v>.12||far>.16&&v>-.12);fall(go,Math.max(200,Math.min(520,(go?1-far:far)*(v>1?420:640))),out)}
 new ResizeObserver(()=>{if(box.clientWidth!=W||box.clientHeight!=H){if(z)unzoom();build()}}).observe(box);

 /* ---- what is chosen: a band behind the words and nothing else, so nothing can move */
 let sel=null;
 const wordsOf=(p,s)=>s.keys?p.words.filter(w=>s.keys.has(w.surah+':'+w.ayah+':'+w.word)):[];
 function mark(){for(const [,p]of ready){if(p.hl!=null){p.removeHighlight(p.hl);p.hl=null}if(!sel||wp&&sel.kind=='word')continue;const ws=wordsOf(p,sel);if(ws.length)p.hl=p.highlight({target:2,words:ws.map(w=>w.index)},{mode:'band',band:THEMES[opt.theme].sel,height:'lineSpacing',padX:1.6,radius:2.5,ms:0})}refresh();}
 const pick=(kind,ws,more)=>{sel=ws&&ws.length?{kind,keys:new Set(ws.map(w=>w.surah+':'+w.ayah+':'+w.word)),...more}:null;mark();
  on('select',sel&&{kind,ayah:ws[0].surah+':'+ws[0].ayah,to:ws.at(-1).surah+':'+ws.at(-1).ayah,word:ours(ws[0].surah+':'+ws[0].ayah,ws[0].word),count:ws.length,page:more?.page,rule:more?.rule,last:[ws.at(-1).surah,ws.at(-1).ayah,ws.at(-1).word],names:[...new Set(ws.flatMap(w=>(NM.names[w.surah+':'+w.ayah]||[]).filter(x=>x[0]==w.word).map(x=>x[1])))]})};
 const inAyah=k=>[...ready.values()].sort((a,b)=>a.n-b.n).flatMap(p=>p.words.filter(w=>w.surah+':'+w.ayah==k));
 function hit(x,y){let c,v,p,X,Y;if(z){c=z.c;p=c.p;v=z.v;const b=box.getBoundingClientRect();X=x-b.left;Y=y-b.top}else{c=front().find(c=>{const r=c.getBoundingClientRect();return x>=r.left&&x<=r.right&&y>=r.top&&y<=r.bottom});if(!c)return null;p=c.p;v=c.view;const r=c.getBoundingClientRect();X=x-r.left;Y=y-r.top}
  const q=p.viewToLayout(v,X,Y),h=p.hitTestView(q.x,q.y,{maxDistance:9});if(!h||h.word==null||h.word<0||h.word>=p.words.length)return null;const l=opt.tajweed&&tj&&p.hitTestLetterView(q.x,q.y),c2=l?p.tajweedClassAt(tj,l.word,l.at):null,g=c2==null?-1:tj.header.legend.findIndex(x=>x.classes.includes(c2));
  return{p,w:p.words[h.word],rule:g>=0&&!opt.tjOff.includes(g)&&l.word==h.word?g:null}}
 const same=(h,s)=>s&&s.kind=='word'&&(s.rule??null)===h.rule&&s.keys.has(h.w.surah+':'+h.w.ayah+':'+h.w.word);
 function tapWord(h){if(h&&!hid&&shaded(h.w)){hv.open=true;return veils()}if(h&&api.tap?.(h.w.surah,h.w.ayah,h.w.word))return;/* a touch beside the words puts an open label away first */if(hid&&(h?dark(h.w):!(sel&&box.querySelector('#mtip'))))return api.hideTap?api.hideTap(h):h&&flip([h.w]);if(!h||same(h,sel))return pick(null);const k=h.w.surah+':'+h.w.ayah,m=ours(k,h.w.word);pick('word',h.p.words.filter(w=>w.surah==h.w.surah&&w.ayah==h.w.ayah&&theirs(k,m).includes(w.word)),{page:h.p.n,rule:h.rule})}

 /* ---- hiding: the ink goes clear and its place stays. hid={keys:null for whole pages, open: words shown again, cue: first words of an ayah left in sight, a number or k=>number in our numbering,
   only: ayat outside this set stay in sight, rnd: {seed, lv 1-4, weak(k,word)} some words only: a third, two thirds, all but the first of an ayah, all. The same seed hides the same words wherever the leaf is turned, and each level keeps what the one before it hid} */
 let hid=null;const id=w=>w.surah+':'+w.ayah+':'+w.word,chance=(s,k,o)=>{let h=s|0;for(const c of k+'.'+o)h=Math.imul(h^c.charCodeAt(0),2654435761)+(h<<6)|0;h=Math.imul(h^h>>>15,2246822507);h=Math.imul(h^h>>>13,3266489909);return((h^h>>>16)>>>0)/4294967296},
  picked=w=>{const r=hid.rnd,k=w.surah+':'+w.ayah,o=ours(k,w.word);return r.lv>3||(r.lv>2?o>1:chance(r.seed,k,o)<r.lv/3*(1+.35*Math.min(3,r.weak?.(k,o)||0)))},
  meant=w=>(!hid.keys||hid.keys.has(id(w)))&&(!hid.only||hid.only.has(w.surah+':'+w.ayah))&&(!hid.rnd||picked(w)),dark=w=>hid&&meant(w)&&!hid.open.has(id(w))&&!led(w),led=w=>{const c=hid.cue;if(typeof c!='function')return w.word<=c;const k=w.surah+':'+w.ayah,n=hid.led[k]??=Math.max(0,...theirs(k,c(k)||0));return w.word<=n};
 const open2=()=>[at,...(two?[at+1]:[])].map(n=>ready.get(n)).filter(Boolean);
 /* words of the ayah being recited put out of sight for the reader to say them (the choice in the sheet of the voice). A touch shows them until the voice comes to the next round */
 let hv=null;const shaded=w=>!!hv&&!hv.open&&w.surah+':'+w.ayah==hv.k&&hv.W.includes(w.word);
 function veil(p){p.unmask();if(p.nx!=null){p.removeHighlight(p.nx);p.nx=null}if(!hid){const I=p.words.filter(shaded).map(w=>w.index);if(I.length)p.mask({target:2,words:I},'hide');return}const I=p.words.filter(dark).map(w=>w.index);if(I.length)p.mask({target:2,words:I},'hide');
  if(hid.rnd)return;const first=queue()[0];if(first&&first[0]===p)p.nx=p.highlight({target:2,words:[first[1].index]},{mode:'band',band:THEMES[opt.theme].sel,height:'lineSpacing',padX:1.2,radius:2.5,ms:0})}
 /* hid.fo = the part being recited (ayah => yes or no): its words come back first, then those after it, then the rest */
 const queue=()=>{const L=open2().flatMap(p=>p.words.filter(dark).map(w=>[p,w])),f=hid?.fo;if(!f)return L;const k=([,w])=>w.surah+':'+w.ayah,a=L.filter(x=>f(k(x)));if(a.length)return[...a,...L.filter(x=>!f(k(x)))];const all=open2().flatMap(p=>p.words.map(w=>[p,w])),e=all.findLastIndex(x=>f(k(x))),i=L.findIndex(x=>all.findIndex(y=>y[1]===x[1])>e);return i>0?[...L.slice(i),...L.slice(0,i)]:L};
 const told=()=>{const V=open2().flatMap(p=>p.words.filter(w=>hid&&meant(w)));on('hide',hid&&{left:V.filter(dark).length,all:V.length,cue:hid.cue,lv:hid.rnd?.lv||0,only:hid.only})};
 function veils(){for(const[,p]of ready)veil(p);refresh();if(z)zdraw();if(hid||veils.was)told();veils.was=!!hid}
 /* what the voice has passed comes back into sight, if the host asks for it */
 function along(k,w){let n=0;const[s,a]=k.split(':').map(Number);for(const c of shown()){const L=c.p.words.filter(x=>x.surah==s&&x.ayah==a&&(!w||x.word<=w)&&dark(x));if(L.length){L.forEach(x=>hid.open.add(id(x)));n=1}}if(n){for(const c of front()){veil(c.p);redraw(c)}told()}}
 function flip(ws){const o=ws.some(dark);for(const w of ws){if(led(w))continue;o?hid.open.add(id(w)):hid.open.delete(id(w))}if(!o&&hid.keys)ws.forEach(w=>hid.keys.add(id(w)));veils()}

 /* ---- following the recitation: a band behind the word (or the ayah), and the letter in its own ink */
 let now='';function follow(k,w,nth,all){const key=[k,w,nth].join();if(key==now)return true;const T=THEMES[opt.theme],[s,a]=(k||':').split(':').map(Number);let found=!k;
  for(const c of shown()){const p=c.p,ws=k?p.words.filter(x=>x.surah==s&&x.ayah==a&&(!w||x.word==w)).map(x=>x.index):[],kw=ws.length?k+':'+(w||''):'';let ch=false;
   if((p.rw||'')!=kw){if(p.rh!=null){p.removeHighlight(p.rh);p.rh=null}if(ws.length)p.rh=p.highlight({target:2,words:ws},{mode:'band',band:T.now,height:'lineSpacing',padX:1.2,radius:2.5,ms:0});p.rw=kw;ch=true}
   if(p.rl!=null){p.removeStyle(p.rl);p.rl=null;ch=true}
   if(ws.length){found=true;if(w&&nth){const l=letterOf(p,ws[0],nth,all);if(l){p.rl=p.style(l,T.letter,{layer:LAYER.TOP-1});ch=true}}}
   if(ch){redraw(c);if(z&&z.c==c){if(ws.length)keepIn(p,ws[0]);zdraw()}}}
  now=found?key:'';if(found&&k&&hid&&api.along)along(k,w);return found}
 /* the timings number the letters of another spelling (tatweel counted, small waw and ya not). Checked on the whole Quran: the count agrees for 77,394 of 77,407 words; where it does not, no letter is marked. */
 const NJ='ٱاأإآدذرزوؤةىء',isL=c=>/\p{L}/u.test(c||'');
 const slots=t=>{const c=[...t],o=[],small=x=>x=='ۥ'||x=='ۦ',prev=i=>{while(--i>=0&&!isL(c[i]));return c[i]||''},more=i=>{while(++i<c.length)if(isL(c[i])&&!small(c[i]))return true;return false};
  c.forEach((x,i)=>{if(small(x))return;if(isL(x)){const p=prev(i);if(x=='أ'&&c[i+1]=='ٓ'&&p&&!NJ.includes(p))o.push(i);o.push(i)}else if(x=='ٰ'){const p=prev(i);if(p&&p!='\u0640'&&!NJ.includes(p)&&more(i))o.push(i)}});return{o,n:c.length}};
 const letterOf=(p,i,nth,all)=>{const{o,n}=slots(p.wordForm(i,'qpc')||'');if(o.length!=all)return null;return Sel.wordChars(i,o[nth-1],Math.max(o[nth-1],(o[nth]??n)-1))};
 /* enlarged, the word being read, the one after it and the whole height of the next line are in the window; a hand on the page is left alone */
 const lineBox=(p,l)=>{const b=p.words.filter(w=>w.line==l).map(w=>p.wordBoundsView(w.index));return b.length?{y0:Math.min(...b.map(b=>b.y0)),y1:Math.max(...b.map(b=>b.y1))}:null},below=(p,l)=>{const n=p.words.reduce((m,w)=>w.line>l&&w.line<m?w.line:m,99);return n<99?lineBox(p,n):null};
 let hd=0,zr=0;const keepIn=(p,i,next)=>{if(Date.now()-hd<2500)return;const w=p.words[i],n=p.words[i+1],b=p.wordBoundsView(i),v=z.v,q=!next&&n&&n.line==w.line?p.wordBoundsView(n.index):b,X=x=>v.offsetX+v.scale*x,Y=y=>v.offsetY+v.scale*y,l=lineBox(p,w.line),d=below(p,w.line)||l,m=W*.04;let ox=v.offsetX,oy=v.offsetY;
  if(X(b.x1)>W-m||X(Math.min(q.x0,b.x0))<m)ox+=W*.92-X(b.x1);if(Y(l.y0)<8||Y(d.y1)>H-12)oy+=Math.max(10,Math.min(H*.25,H-14-v.scale*(d.y1-l.y0)))-Y(l.y0);if(ox!=v.offsetX||oy!=v.offsetY)zglide(ox,oy,next?190:380)};
 const zglide=(ox,oy,ms)=>{const c=z,a=z.v,t0=performance.now(),me=++zr,f=n=>{if(z!=c||me!=zr||Date.now()-hd<300)return;const k=calm()?1:out(Math.min(1,Math.max(0,(n-t0)/ms)));zset({...a,offsetX:a.offsetX+(ox-a.offsetX)*k,offsetY:a.offsetY+(oy-a.offsetY)*k});if(k<1)requestAnimationFrame(f)};requestAnimationFrame(f)};
 for(const e of['touchmove','wheel'])box.addEventListener(e,()=>{hd=Date.now()},{passive:true,capture:true});

 /* ---- fingers: tap a word · hold an ayah, go on dragging for a range · two fingers or a double tap to enlarge */
 let g=null,z=null,last=0,lx=0,ly=0;
 const span=(a,b)=>{const p=a.p.n<=b.p.n?[a,b]:[b,a];if(a.p===b.p&&a.w.index>b.w.index)p.reverse();const A=p[0],Q=p[1];return A.p===Q.p?A.p.words.slice(A.w.index,Q.w.index+1):[...A.p.words.slice(A.w.index),...Q.p.words.slice(0,Q.w.index+1)]};
 const down=(x,y,mouse)=>{g={x,y,mouse,t:setTimeout(()=>{if(!g||g.moved)return;const h=hit(x,y);if(!h)return;g.hold=h;navigator.vibrate?.(8);const A=inAyah(h.w.surah+':'+h.w.ayah);if(hid&&A.some(dark)){g.done=true;A.filter(dark).forEach(w=>hid.open.add(id(w)));veils();return}pick('ayah',inAyah(h.w.surah+':'+h.w.ayah),{page:h.p.n})},450)}};
 const move=(x,y)=>{if(!g)return false;const far=Math.hypot(x-g.x,y-g.y)>9;if(g.mouse&&far&&!g.hold&&!z){const h=hit(g.x,g.y);if(h&&!dark(h.w))g.hold=h}
  if(g.hold){if(far&&!g.done){const h=hit(x,y);if(h&&h.w!==g.end){g.end=h.w;g.range=true;pick('range',span(g.hold,h),{page:g.hold.p.n})}}return true}
  if(Math.hypot(x-g.x,y-g.y)>6)clearTimeout(g.t);if(far)g.moved=true;return false};
 const up=(x,y)=>{if(!g)return;clearTimeout(g.t);const q=g;g=null;if(q.turn)return drop(q);if(q.hold||q.moved)return;const n=performance.now();
  if(n-last<300&&Math.hypot(x-lx,y-ly)<28&&!hid){last=0;pick(null);z?unzoom():zoomAt(x,y,2.1);return}last=n;lx=x;ly=y;const num=api.mark&&!z&&markAt(x,y);if(num){last=0;return api.mark(num)}const h=hit(x,y);tapWord(h);if(!h)on('blank')};
 /* the ring with an ayah's number, a little wider than it is drawn */
 const markAt=(x,y)=>{for(const c of front()){const r=c.getBoundingClientRect(),v=c.view,p=c.p;let best=null,far=1e9;for(const d of p.ayahMarksView()){const X=r.left+v.offsetX+v.scale*d.cx,Y=r.top+v.offsetY+v.scale*d.cy,q=Math.hypot(x-X,(y-Y)*.8);if(q<far){far=q;best=d.surah+':'+d.ayah}}if(far<Math.max(15,p.L.fitScale*13))return best}return null};
 const mid=t=>[(t[0].clientX+t[1].clientX)/2,(t[0].clientY+t[1].clientY)/2,Math.hypot(t[0].clientX-t[1].clientX,t[0].clientY-t[1].clientY)];
 let pin=null,pan=null;
 box.addEventListener('touchstart',e=>{const t=e.touches;if(t.length==2){clearTimeout(g?.t);if(g?.turn)drop(g,true);g=null;const[x,y,d]=mid(t);if(!z&&!zoomAt(x,y,1))return;pin={d,x,y,v:{...z.v}};pan=null}else if(t.length==1&&e.target.tagName!='BUTTON'){down(t[0].clientX,t[0].clientY);if(z)pan={x:t[0].clientX,y:t[0].clientY,v:{...z.v}}}},{passive:true});
 box.addEventListener('touchmove',e=>{const t=e.touches;if(pin&&t.length>1){e.preventDefault();const[x,y,d]=mid(t);zset(about(pin.v,pin.x,pin.y,d/pin.d,x-pin.x,y-pin.y));return}
  if(g&&move(t[0].clientX,t[0].clientY)){e.preventDefault();return}if(swipe(t[0].clientX,t[0].clientY,e))return;if(z&&pan){e.preventDefault();zset({...pan.v,offsetX:pan.v.offsetX+t[0].clientX-pan.x,offsetY:pan.v.offsetY+t[0].clientY-pan.y})}},{passive:false});
 box.addEventListener('touchend',e=>{if(pin){if(e.touches.length<2){pin=null;pan=null;g=null;if(z&&z.v.scale<z.v0.scale*1.06)unzoom()}return}pan=null;const t=e.changedTouches[0];if(e.target.tagName!='BUTTON'){if(g&&e.cancelable)e.preventDefault();up(t.clientX,t.clientY)}},{passive:false});
 box.addEventListener('touchcancel',()=>{clearTimeout(g?.t);if(g?.turn)drop(g,true);g=pin=pan=null});
 box.addEventListener('mousedown',e=>{if(e.button||e.target.tagName=='BUTTON')return;if(z)pan={x:e.clientX,y:e.clientY,v:{...z.v}};down(e.clientX,e.clientY,true)});
 addEventListener('mousemove',e=>{if(!g)return;if(!move(e.clientX,e.clientY)&&z&&pan)zset({...pan.v,offsetX:pan.v.offsetX+e.clientX-pan.x,offsetY:pan.v.offsetY+e.clientY-pan.y})});
 addEventListener('mouseup',e=>{pan=null;up(e.clientX,e.clientY)});
 box.addEventListener('contextmenu',e=>e.preventDefault());
 let wh=0;box.addEventListener('wheel',e=>{if(!e.ctrlKey){if(!z&&Math.abs(e.deltaX)>Math.abs(e.deltaY)&&Math.abs(e.deltaX)>12&&Date.now()>wh){wh=Date.now()+700;turnTo(e.deltaX<0?1:-1)}return}e.preventDefault();if(!z&&(e.deltaY>0||!zoomAt(e.clientX,e.clientY,1)))return;zset(about(z.v,e.clientX,e.clientY,Math.exp(-e.deltaY*.006),0,0));if(z.v.scale<z.v0.scale*1.03)unzoom()},{passive:false});

 /* ---- enlarging: the page is drawn again at the new size, so the ink stays sharp */
 const about=(v,x,y,f,dx,dy)=>{const b=box.getBoundingClientRect(),s=Math.max(z.v0.scale*.96,Math.min(z.v0.scale*4,v.scale*f)),k=s/v.scale;x-=b.left;y-=b.top;return{scale:s,offsetX:x-(x-v.offsetX)*k+dx,offsetY:y-(y-v.offsetY)*k+dy}};
 function zoomAt(x,y,f){const h=front().find(c=>{const r=c.getBoundingClientRect();return x>=r.left&&x<=r.right&&y>=r.top&&y<=r.bottom});if(!h)return false;const r=h.getBoundingClientRect(),b=box.getBoundingClientRect(),v={scale:h.view.scale,offsetX:r.left-b.left+h.view.offsetX,offsetY:r.top-b.top+h.view.offsetY};
  z={c:h,v,v0:v};const k=DPR();Z.width=W*k;Z.height=H*k;Z.hidden=false;box.classList.add('zoomed');zset(f==1?v:about(v,x,y,f,0,0));on('zoom',true);return true}
 function zset(v){const p=z.c.p,cw=p.L.contentW*v.scale,ch=p.L.contentH*v.scale,m=8,c=(o,s,V)=>s+2*m<=V?(V-s)/2:Math.min(m,Math.max(V-s-m,o));
  if(v.scale>z.v0.scale*1.02)v={scale:v.scale,offsetX:c(v.offsetX,cw,W),offsetY:c(v.offsetY,ch,H)};z.v=v;if(!z.q){z.q=1;requestAnimationFrame(()=>{if(z){z.q=0;zdraw()}})}}
 function zdraw(){drawInto(z.c.p,Z,z.v,DPR())}
 function unzoom(){if(!z)return;z=null;Z.hidden=true;Z.width=Z.height=0;Z.r=null;box.classList.remove('zoomed');on('zoom',false)}

 B.addEventListener('keydown',e=>{const d={ArrowLeft:1,PageDown:1,ArrowRight:-1,PageUp:-1}[e.key];if(d){e.preventDefault();api.turn(d)}else if(e.key=='Escape'){z?unzoom():pick(null)}});
 const theme=()=>{const t=THEMES[opt.theme];for(const k of['paper','desk','ink','head','foot','allah','name'])document.documentElement.style.setProperty('--m-'+k,t[k]);document.documentElement.dataset.mushaf=opt.theme};
 const api={redraw:()=>refresh(),/* the ayah read last, '' for none */
  keep(k){if(k==KP)return;KP=k||'';for(const p of ready.values())rim(p);shown().forEach(redraw);if(z)zdraw()},
  /* the stopping places: data, or null for none · one of them chosen by its word, in our numbering */
  stops(d){WQ=d||null;wp=null;refresh()},stop(k,w){const n=k?wnext(k,w):null;if(n||wp){wp=n;mark()}return n},get page(){return at},get two(){return two},get tall(){return tall},
  /* sideways on a phone: bring an ayah, or the word being recited, into the window */
  /* the line being recited and the one after it, on the screen: {line, top, bottom, next: the foot of the next line}. part = how far into its ayah the voice is, for the few ayat that are marked whole */
  lines(part=0){for(const c of front()){const p=c.p;if(!p.rw)continue;const whole=p.rw.endsWith(':'),ws=p.words.filter(w=>whole?w.surah+':'+w.ayah+':'==p.rw:w.surah+':'+w.ayah+':'+w.word==p.rw);if(!ws.length)continue;const w=ws[whole?Math.min(ws.length-1,Math.floor(ws.length*part)):0],a=lineBox(p,w.line),n=below(p,w.line),r=c.getBoundingClientRect(),Y=y=>r.top+c.view.offsetY+c.view.scale*y;return{line:p.n+':'+w.line,top:Y(a.y0),bottom:Y(a.y1),next:n?Y(n.y1):null,ntop:n?Y(n.y0):null}}return null},
  /* the light behind the word being recited, as it lies on the screen, with the ink of the word if that reaches further */
  band(){for(const c of front()){const p=c.p;if(!p.rw)continue;const I=p.words.filter(w=>p.rw.endsWith(':')?w.surah+':'+w.ayah+':'==p.rw:w.surah+':'+w.ayah+':'+w.word==p.rw).map(w=>w.index);if(!I.length)continue;const b=[...p.wordBandsView(I.slice(0,1),{height:'lineSpacing',padX:1.2,padY:0})][0],w=p.wordBoundsView(I[0]),r=c.getBoundingClientRect(),v=c.view,X=x=>r.left+v.offsetX+v.scale*x,Y=y=>r.top+v.offsetY+v.scale*y;return{left:X(b.x0),right:X(b.x1),top:Y(Math.min(b.y0,w.y0)),bottom:Y(Math.max(b.y1,w.y1)),ink:{top:Y(w.y0),bottom:Y(w.y1)}}}return null},
  /* W = word numbers of ayah k out of sight, or null */
  shade(k,W,key){if(!k&&!hv||hv&&hv.key==key)return;hv=k&&W.length?{k,W,key}:null;if(!hid)veils()},
  /* the voice is half through a word: the next one comes into the window, if the page is enlarged */
  ahead(k,w){if(!z)return;const p=z.c.p,x=p.words.find(x=>x.surah+':'+x.ayah==k&&x.word==w);if(x)keepIn(p,x.index,true)},
  into(k,part){if(!tall||T)return;if(k=='now'){if(Date.now()-hd<2500)return;const q=api.lines(part);if(!q)return;const b=box.getBoundingClientRect(),y0=q.top-b.top,y2=(q.next??q.bottom)-b.top;if(y0>=4&&y2<=H-8)return;B.scrollTo({top:B.scrollTop+y0-Math.max(8,Math.min(H*.2,H-12-(y2-y0))),behavior:calm()?'instant':'smooth'});return}const r=k=='now'?api.spot('now'):api.rect(k),b=box.getBoundingClientRect();if(!r)return;const y0=r.top-b.top,y1=r.bottom-b.top;if(y0<8||y1>H-14&&y0>H*.45||y0>H-60)B.scrollTo({top:B.scrollTop+y0-H*.2,behavior:calm()?'instant':'smooth'})},get zoomed(){return!!z},opt,total:TOTAL,ours,theirs,unzoom,
  go(n){n=Math.max(1,Math.min(TOTAL,n));if(z)unzoom();jump(n);on('page',at);if(hid)veils();on('rest',at)},
  turn:turnTo,
  async set(o){if(o.tajweed&&!tj)await needTj();Object.assign(opt,o);theme();if('spread'in o||'page'in o){if(z)unzoom();build();return}for(const[,p]of ready)paint(p);if('theme'in o){for(const c of shown())c.p.fitKey='';for(const c of shown())await show(c.parentNode,true);mark();now='';for(const[,p]of ready){p.rw=null;if(p.rh!=null){p.removeHighlight(p.rh);p.rh=null}}if(hid)veils();return}refresh()},
  select(k){pick(k?'ayah':null,k&&inAyah(k),{page:at})},clear(){pick(null)},follow,slots,/* where an ayah stands on the screen now */
  rect(k){for(const c of front()){const b=c.p.words.filter(w=>w.surah+':'+w.ayah==k).map(w=>c.p.wordBoundsView(w.index));if(b.length){const r=c.getBoundingClientRect(),v=c.view,X=x=>r.left+v.offsetX+v.scale*x,Y=y=>r.top+v.offsetY+v.scale*y;return{left:X(Math.min(...b.map(x=>x.x0))),right:X(Math.max(...b.map(x=>x.x1))),top:Y(Math.min(...b.map(x=>x.y0))),bottom:Y(Math.max(...b.map(x=>x.y1)))}}}return null},wordRect(k,n){for(const c of front()){const b=c.p.words.filter(w=>w.surah+':'+w.ayah==k&&theirs(k,n).includes(w.word)).map(w=>c.p.wordBoundsView(w.index));if(b.length){const r=c.getBoundingClientRect(),v=c.view,X=x=>r.left+v.offsetX+v.scale*x,Y=y=>r.top+v.offsetY+v.scale*y;return{left:X(Math.min(...b.map(x=>x.x0))),right:X(Math.max(...b.map(x=>x.x1))),top:Y(Math.min(...b.map(x=>x.y0))),bottom:Y(Math.max(...b.map(x=>x.y1)))}}}return null},shows:n=>n==at||(two&&n==at+1),/* where the first line of what is chosen, or of the word being recited, stands on the screen now */
  spot(what){const f=front();for(const c of f){const p=c.p,ws=what=='now'?p.words.filter(w=>p.rw&&(p.rw.endsWith(':')?w.surah+':'+w.ayah+':'==p.rw:w.surah+':'+w.ayah+':'+w.word==p.rw)):sel?wordsOf(p,sel):[];if(!ws.length)continue;const l=ws.filter(w=>w.line==ws[0].line).map(w=>p.wordBoundsView(w.index)),a=ws.map(w=>p.wordBoundsView(w.index)),r=c.getBoundingClientRect(),v=c.view,X=x=>r.left+v.offsetX+v.scale*x,Y=y=>r.top+v.offsetY+v.scale*y;return{left:X(Math.min(...l.map(x=>x.x0))),right:X(Math.max(...l.map(x=>x.x1))),top:Y(Math.min(...l.map(x=>x.y0))),bottom:Y(Math.max(...a.map(x=>x.y1)))}}return null},
  get legend(){return tj?.header.legend.map(g=>({...g,color:tjInk(g.color)}))},needTajweed:needTj,
  ayahs:()=>[...new Set(open2().flatMap(p=>p.words.map(w=>w.surah+':'+w.ayah)))],
  /* hide('page') every page as it opens · hide('sel') what is chosen · hide(null) ends it */
  hide(k,o={}){const T=s=>new Set([...s].flatMap(x=>{const i=x.lastIndexOf(':'),k=x.slice(0,i);return theirs(k,+x.slice(i+1)).map(w=>k+':'+w)}));hid=k?{cue:0,led:{},...o,keys:k=='sel'&&sel?new Set(sel.keys):o.keys?T(o.keys):null,open:o.open?T(o.open):new Set()}:null;if(k)pick(null);veils()},
  /* what is hidden and what was opened, in our numbering, for the reading page to go on with */
  get hidden(){const O=s=>new Set([...s].map(x=>{const i=x.lastIndexOf(':'),k=x.slice(0,i);return k+':'+ours(k,+x.slice(i+1))}));return hid&&{keys:hid.keys&&O(hid.keys),open:O(hid.open)}},/* the part to go on with */focus(f){if(hid){hid.fo=f;veils()}},
  /* change how it hides while hiding: {rnd, only}; what was opened is covered again */
  how(o){if(!hid)return;Object.assign(hid,o);hid.open.clear();veils()},
  /* one hidden word opened by a touch on it, or covered again. Answers [ayah, word in our numbering, opened now], or nothing where no word is hidden */
  touch(h){if(!hid||!h)return null;const k=h.w.surah+':'+h.w.ayah,o=ours(k,h.w.word),W=h.p.words.filter(w=>w.surah==h.w.surah&&w.ayah==h.w.ayah&&ours(k,w.word)==o);if(!meant(h.w)||led(h.w))return null;const d=dark(h.w);W.forEach(w=>d?hid.open.add(id(w)):hid.open.delete(id(w)));veils();return[k,o,d]},
  /* words of the open leaves that are hidden now, in our numbering */
  get covered(){return hid?[...new Set(open2().flatMap(p=>p.words.filter(dark).map(w=>{const k=w.surah+':'+w.ayah;return k+':'+ours(k,w.word)})))]:[]},
  get picked(){return sel?[...sel.keys][0].split(':',2).join(':'):''},
  tones(f,c){TN=f||null;TC=c||TC;tv++;refresh()},
  /* the last thing opened is covered again */
  back(all){if(!hid||!hid.open.size)return;const L=[...hid.open],x=L.at(-1),k=x.replace(/:\d+$/,'');for(let i=L.length;i--;){if(i<L.length-1&&!(all&&L[i].replace(/:\d+$/,'')==k))break;hid.open.delete(L[i])}veils()},
  revealAyah(){if(!hid)return;const L=queue().map(x=>x[1]),f=L[0];if(f)L.filter(w=>w.surah==f.surah&&w.ayah==f.ayah).forEach(w=>hid.open.add(id(w)));veils()},
  reveal(n){if(!hid)return;const L=queue().map(x=>x[1]);L.slice(0,n).forEach(w=>hid.open.add(id(w)));veils()},
  cover(){if(hid){hid.open.clear();veils()}},cue(n){if(hid){hid.cue=n;hid.led={};veils()}},/* the ayah of the first word still hidden */get next(){const w=hid&&queue()[0]?.[1];return w?w.surah+':'+w.ayah:''},get hiding(){return!!hid},
  /* for tests: every page's boxes, and what is ready */
  _:{/* enlarged: where a word lies in the window, [left,top,right,bottom,width,height] */zbox:(k,w)=>{if(!z)return null;const p=z.c.p,x=p.words.find(x=>x.surah+':'+x.ayah==k&&x.word==w),b=x&&p.wordBoundsView(x.index),v=z.v;return b&&[v.offsetX+v.scale*b.x0,v.offsetY+v.scale*b.y0,v.offsetX+v.scale*b.x1,v.offsetY+v.scale*b.y1,W,H]},ready,engine,orn,hit,shown,front,markOf:k=>{for(const c of front())for(const d of c.p.ayahMarksView())if(d.surah+':'+d.ayah==k){const r=c.getBoundingClientRect();return[r.left+c.view.offsetX+c.view.scale*d.cx,r.top+c.view.offsetY+c.view.scale*d.cy]}},get turning(){return T?.t},boxOf:(n,k)=>{const c=shown().find(c=>c.p.n==n),w=c.p.words.find(w=>w.surah+':'+w.ayah+':'+w.word==k),b=c.p.wordBoundsView(w.index),r=c.getBoundingClientRect();return[r.left+c.view.offsetX+c.view.scale*(b.x0+b.x1)/2,r.top+c.view.offsetY+c.view.scale*(b.y0+b.y1)/2]}}};
 theme();build();await load(at).catch(()=>{});return api};
}
