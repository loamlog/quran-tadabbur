/* The mushaf reader. Quran Engine (quran.ws) draws the printed page; nothing here touches the text or moves a word.
   Layers: DATA (files) · PAGE (one drawn page) · BOOK (pages side by side, turning, zoom) · the host builds its own controls.
   const m=await Mushaf(box,{...}); m.go(548); m.select('59:23'); m.on=(what,value)=>{} */
{
const {QvpEngine,CanvasRenderer,Sel,LAYER}=QVP;
const here=document.currentScript.src.replace(/[^/]*$/,'');
const CDN='https://cdn.quran.ws/qvp/v0.9.0/';              /* a fixed version, never "latest" */
const pad3=n=>String(n).padStart(3,'0');
const TOTAL=604;

/* ---- colours: chosen by the owner, see docs/ROUND12.md */
const BAND=75,RING=47,MARGIN=57,LETTER=76;                  /* Warsh 1440 · Sousi 1437 · Warsh margin frame · Hafs 1441 lettering */
const THEMES={
 rose:{paper:'#fbf7ee',ink:'#1c1916',desk:'#ece4d6',head:'#a3606b',title:'#7a2f45',num:'#6d2d3c',foot:'#75503f',allah:'#b03a52',name:'#3f7055',sel:'#e9c46a4d',
  orn:{paper:'#fffaf5',c:['#f7e6e4','#cfdac6','#e7b9bf','#dcc8a8','#9fb597','#8a5a63'],ring:['#f3cfcb','#e7b9bf','#b0606f','#8a5a63'],mg:['#fbecea','#dcc8a8','#e7b9bf','#c06f80','#8a5a63']}},
 sepia:{paper:'#f3e8d2',ink:'#2b2118',desk:'#e2d3b8',head:'#96584f',title:'#743342',num:'#6b3038',foot:'#6f4d38',allah:'#a8324a',name:'#37664c',sel:'#d9a4414d',
  orn:{paper:'#f9efdc',c:['#f0dccb','#c9cfae','#dfae9f','#d3b98d','#96a67e','#815548'],ring:['#ecc7b4','#dfae9f','#a65a58','#815548'],mg:['#f3dccb','#d3b98d','#dfae9f','#b56a62','#815548']}},
 dark:{paper:'#1f1b19',ink:'#ebe2d6',desk:'#151210',head:'#c9929b',title:'#f0c9cd',num:'#f0d3d4',foot:'#b99a86',allah:'#f08ea0',name:'#97c9a6',sel:'#e9c46a33',dark:true,
  orn:{paper:'#2a2321',c:['#3d2c2d','#3c4637','#71464e','#6b5a40','#63775b','#c79aa0'],ring:['#4a3033','#71464e','#b5727e','#c79aa0'],mg:['#3d2c2d','#6b5a40','#71464e','#b5727e','#c79aa0']}}};
const palette=t=>[[BAND,1,t.orn.paper],...t.orn.c.map((c,i)=>[BAND,i+2,c]),[RING,1,t.orn.paper],...t.orn.ring.map((c,i)=>[RING,i+2,c]),
 [MARGIN,1,t.orn.paper],[LETTER,0,t.head]];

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
 const base=O.pages||CDN,opt={names:2,theme:'rose',spread:'auto',...O.set},on=(w,v)=>api.on?.(w,v);
 const [engine,ornBytes,NM]=await Promise.all([get(here+'engine/qvp_ffi.wasm','bytes').then(b=>QvpEngine.init(b)),get(base+'ornaments.qvo','bytes'),get(here+'names.json')]);
 const orn=engine.loadOrnaments(ornBytes),SPLIT=NM.split;
 /* our word numbers <-> the engine's: six ayat only */
 const ours=(k,w)=>k in SPLIT&&w>SPLIT[k]?w-1:w,theirs=(k,w)=>k in SPLIT?(w>SPLIT[k]?[w+1]:w==SPLIT[k]?[w,w+1]:[w]):[w];

 /* ---- PAGE */
 const pages=new Map();
 const load=n=>{if(!pages.has(n)){const p=(async()=>{const b=base+pad3(n),[q,l,w]=await Promise.all([get(b+'.qvp','bytes'),get(b+'.qvl','bytes').catch(()=>null),get(b+'.words.json','text')]);
   const p=engine.loadPage(q);p.n=n;p.attachWords(w);if(l)p.attachLetters(l);
   p.bas=p.decorations.filter(d=>d.decoration==2).map(d=>({line:d.line,path:d.firstPath,s:basmalah(p,d)})).filter(b=>b.s);
   const list=p.dressDrawList.bind(p);                      /* inks of the labels, and the running head drawn in to the width of the text */
   p.dressDrawList=()=>{const t=THEMES[opt.theme],h=300,H=headFit(p);return list().map(o=>{if(o.kind=='margin_frame')return tintMargin(o,t);if(o.kind!='lettering')return o;
    const T=o.transform,foot=T[5]>h,mark=p.inMargin&&T[4]>=p.inMargin[0]&&T[4]<=p.inMargin[1];if(foot&&!mark)return{...o,color:QVP.rgba(t.foot)};if(mark||!H||T[5]>40)return{...o,color:QVP.rgba(t.title)};
    const{s,x,y}=H;return{...o,color:QVP.rgba(t.head),transform:[T[0]*s,T[1]*s,T[2]*s,T[3]*s,T[4]*s+x,(T[5]-y)*s+y]}})};
   paint(p);return p})();pages.set(n,p);p.catch(()=>pages.delete(n))}return pages.get(n)};
 const ready=new Map();
 const headFit=p=>{const L=p.L,D=p.dressLabels?.()||[],u=v=>(v-L.offsetX)/L.scale,a=D.find(d=>d.label=='surah_name'),j=D.find(d=>d.label=='juz'),g=D.find(d=>d.label=='margin_mark');
   p.inMargin=g?[u(g.x0)-8,u(g.x1)+8]:null;if(!L||!a||!j)return null;const l=Math.min(u(a.x0),u(j.x0)),r=Math.max(u(a.x1),u(j.x1)),A=8.5,Z=334,s=(Z-A)/(r-l);return{s,x:A-l*s,y:(a.baseline-L.offsetY)/L.scale}};
 const tintMargin=(o,t)=>{const m=t.orn.mg,c={2:m[0],3:m[1],4:m[2],6:m[4],7:t.orn.paper}[o.part];
   if(o.gradient)return {...o,gradient:{...o.gradient,stops:o.gradient.stops.map((s,i,a)=>({...s,color:QVP.rgba(i*2<a.length?m[3]:m[2])}))}};
   return c?{...o,color:QVP.rgba(c)}:o};
 /* where the name begins in a word: after a joined و ف ب ت ك or أ, never inside the name */
 const from=(t,allah)=>{const i=[...t].indexOf('ٱ');return i>0&&(allah||i<=2)?i:0};
 function paint(p){const t=THEMES[opt.theme];(p.rules||[]).forEach(h=>p.removeStyle(h));p.rules=[];
  p.setDefaultColor(t.ink);p.theme({ink:t.ink,numeral:t.num,ayahMark:t.num,headers:t.title});
  p.bas.forEach(b=>p.rules.push(p.style(Sel.path(b.path),t.ink+'00',{layer:LAYER.TOP})));
  if(opt.names)for(const w of p.words){const N=NM.names[w.surah+':'+w.ayah]?.find(x=>x[0]==w.word);if(!N||(N[1]&&opt.names<2))continue;
   const f=from(p.wordForm(w.index,'qpc')||w.text,!N[1]);p.rules.push(p.style(f&&p._letters?Sel.wordChars(w.index,f,99):Sel.word(w.index),N[1]?t.name:t.allah,{layer:20}))}
  p.look=(p.look||0)+1}
 function dress(p,phone){const t=THEMES[opt.theme];p.dress(orn,{surahHeader:BAND,ayahMark:RING,ayahMarkScale:O.ring||1.12,labels:phone?['surah_name','juz','page_number']:['surah_name','juz','page_number','margin_mark'],...(phone?{}:{marginFrame:MARGIN}),lettering:LETTER,atBinding:!phone&&p.n>2,colors:palette(t)})}
 const spec=(w,h,phone)=>({viewportW:w,viewportH:h,surahFrames:false,padLeft:phone?w*.022:0,padRight:phone?w*.022:0,padTop:h*(phone?.012:.022),padBottom:h*(phone?.012:.018)});
 function drawInto(p,canvas,view,dpr){const r=canvas.r||(canvas.r=new CanvasRenderer(canvas));p.tick(performance.now());r.draw(p,view,dpr);const t=THEMES[opt.theme],c=r.ctx;
  for(const b of p.bas){r.setGroupTransform(c,p,view,b.line-1>=0?p.pathLine(b.path):0,dpr);c.fillStyle=t.ink;c.fill(b.s[0],'evenodd');c.fillStyle=opt.names?t.allah:t.ink;c.fill(b.s[1],'evenodd')}}

 /* ---- BOOK */
 box.classList.add('mf');box.innerHTML='<div class="mf-b" dir="rtl" tabindex="0" role="region" aria-label="มุศฮัฟ"></div><canvas class="mf-z" hidden></canvas>';
 const B=box.firstChild,Z=box.lastChild;let two,phone,W,H,PW,PH,at=O.page||1,sheets=[],still;
 const DPR=()=>Math.min(3,Math.max(2,devicePixelRatio||1));
 function build(){W=box.clientWidth;H=box.clientHeight;two=opt.spread=='two'||(opt.spread=='auto'&&W/H>1.12);phone=!two&&W<600;const R=.628;
  PW=phone?W:Math.min(two?W/2:W,H*R);PH=two?Math.min(H,PW/R*1.04):H;if(!phone&&!two)PH=Math.min(H,PW/R*1.06);
  box.classList.toggle('two',two);box.classList.toggle('phone',phone);box.style.setProperty('--pw',PW+'px');box.style.setProperty('--ph',PH+'px');
  let h='';for(let i=1;i<=TOTAL;i+=two?2:1)h+=`<section>${[i,i+1].slice(0,two?2:1).map(n=>`<div class="mf-p ${n%2?'odd':'even'}" data-n="${n}" role="img" aria-label="หน้า ${n}"></div>`).join('')}</section>`;
  B.innerHTML=h;sheets=[...B.children];jump(at,false)}
 const idx=n=>two?(n-1)>>1:n-1,first=i=>two?i*2+1:i+1;
 function jump(n,soft){at=n;const i=idx(n);B.scrollTo({left:-i*W,behavior:soft?'smooth':'instant'});near()}
 /* draw this opening and its neighbours, let the far ones go */
 async function near(){const i=idx(at);for(let d=0;d<sheets.length;d++)if(Math.abs(d-i)>1)sheets[d].querySelectorAll('canvas').forEach(c=>{c.width=c.height=0;c.remove()});
  for(const [n]of pages)if(Math.abs(idx(n)-i)>3){const p=pages.get(n);pages.delete(n);ready.delete(n);p.then(p=>p.free(),()=>{})}
  for(const d of[i,i+1,i-1])if(sheets[d])for(const e of sheets[d].children)await show(e);}
 async function show(e,again){const n=+e.dataset.n;let c=e.querySelector('canvas');if(c&&!again&&c.p===ready.get(n))return;const w=W,s=PW;
  try{const p=await load(n);if(!e.isConnected||w!=W||s!=PW||Math.abs(idx(n)-idx(at))>1)return;ready.set(n,p);e.classList.remove('bad');e.querySelector('button')?.remove();
   if(!c){c=document.createElement('canvas');e.append(c)}const k=DPR();const cw=Math.round(PW*k),ch=Math.round(PH*k);if(c.width!=cw||c.height!=ch){c.width=cw;c.height=ch}
   const key=[PW,PH,phone,opt.theme].join();if(p.fitKey!=key){p.undress();p.L=p.layout(spec(PW,PH,phone));dress(p,phone);p.L=p.layout(spec(PW,PH,phone));p.fitKey=key}
   c.p=p;c.view={scale:p.L.fitScale,offsetX:p.L.fitX,offsetY:p.L.fitY};redraw(c)
  }catch(x){console.warn(x);if(!e.querySelector('canvas,button')){e.classList.add('bad');e.innerHTML=`<button>${O.missing?.(n)||`เปิดหน้า ${n} ไม่ได้ แตะเพื่อลองใหม่`}</button>`;e.firstChild.onclick=()=>show(e)}}}
 const redraw=c=>drawInto(c.p,c,c.view,DPR());
 const shown=()=>[...B.querySelectorAll('canvas')].filter(c=>c.p);
 const refresh=()=>{shown().forEach(redraw);z&&zdraw()};
 let busy;B.addEventListener('scroll',()=>{clearTimeout(busy);const i=Math.round(-B.scrollLeft/W),n=first(i);if(idx(at)!=i&&sheets[i]){at=n;on('page',at);near()}},{passive:true});
 new ResizeObserver(()=>{if(box.clientWidth!=W||box.clientHeight!=H){if(z)unzoom();build()}}).observe(box);

 /* ---- what is chosen: a band behind the words and nothing else, so nothing can move */
 let sel=null;
 const wordsOf=(p,s)=>s.keys?p.words.filter(w=>s.keys.has(w.surah+':'+w.ayah+':'+w.word)):[];
 function mark(){for(const [,p]of ready){if(p.hl!=null){p.removeHighlight(p.hl);p.hl=null}if(!sel)continue;const ws=wordsOf(p,sel);if(ws.length)p.hl=p.highlight({target:2,words:ws.map(w=>w.index)},{mode:'band',band:THEMES[opt.theme].sel,height:'lineSpacing',padX:1.6,radius:2.5,ms:0})}refresh();}
 const pick=(kind,ws,more)=>{sel=ws&&ws.length?{kind,keys:new Set(ws.map(w=>w.surah+':'+w.ayah+':'+w.word)),...more}:null;mark();
  on('select',sel&&{kind,ayah:ws[0].surah+':'+ws[0].ayah,to:ws.at(-1).surah+':'+ws.at(-1).ayah,word:ours(ws[0].surah+':'+ws[0].ayah,ws[0].word),count:ws.length,page:more?.page,names:[...new Set(ws.flatMap(w=>(NM.names[w.surah+':'+w.ayah]||[]).filter(x=>x[0]==w.word).map(x=>x[1])))]})};
 const inAyah=k=>[...ready.values()].sort((a,b)=>a.n-b.n).flatMap(p=>p.words.filter(w=>w.surah+':'+w.ayah==k));
 function hit(x,y){let c,v,p,X,Y;if(z){c=z.c;p=c.p;v=z.v;const b=box.getBoundingClientRect();X=x-b.left;Y=y-b.top}else{c=shown().find(c=>{const r=c.getBoundingClientRect();return x>=r.left&&x<=r.right&&y>=r.top&&y<=r.bottom});if(!c)return null;p=c.p;v=c.view;const r=c.getBoundingClientRect();X=x-r.left;Y=y-r.top}
  const q=p.viewToLayout(v,X,Y),h=p.hitTestView(q.x,q.y,{maxDistance:9});if(!h||h.word==null||h.word<0||h.word>=p.words.length)return null;return{p,w:p.words[h.word],mark:h.decoration>=0&&h.isExact}}
 const same=(h,s)=>s&&s.kind=='word'&&s.keys.has(h.w.surah+':'+h.w.ayah+':'+h.w.word);
 function tapWord(h){if(!h||same(h,sel))return pick(null);const k=h.w.surah+':'+h.w.ayah,m=ours(k,h.w.word);pick('word',h.p.words.filter(w=>w.surah==h.w.surah&&w.ayah==h.w.ayah&&theirs(k,m).includes(w.word)),{page:h.p.n})}

 /* ---- fingers: tap a word · hold an ayah, go on dragging for a range · two fingers or a double tap to enlarge */
 let g=null,z=null,last=0,lx=0,ly=0;
 const span=(a,b)=>{const p=a.p.n<=b.p.n?[a,b]:[b,a];if(a.p===b.p&&a.w.index>b.w.index)p.reverse();const A=p[0],Q=p[1];return A.p===Q.p?A.p.words.slice(A.w.index,Q.w.index+1):[...A.p.words.slice(A.w.index),...Q.p.words.slice(0,Q.w.index+1)]};
 const down=(x,y,mouse)=>{g={x,y,mouse,t:setTimeout(()=>{if(!g||g.moved)return;const h=hit(x,y);if(!h)return;g.hold=h;navigator.vibrate?.(8);pick('ayah',inAyah(h.w.surah+':'+h.w.ayah),{page:h.p.n})},380)}};
 const move=(x,y)=>{if(!g)return false;const far=Math.hypot(x-g.x,y-g.y)>9;if(g.mouse&&far&&!g.hold&&!z)g.hold=hit(g.x,g.y);
  if(g.hold){if(far){const h=hit(x,y);if(h&&h.w!==g.end){g.end=h.w;g.range=true;pick('range',span(g.hold,h),{page:g.hold.p.n})}}return true}
  if(far){g.moved=true;clearTimeout(g.t)}return false};
 const up=(x,y)=>{if(!g)return;clearTimeout(g.t);const q=g;g=null;if(q.hold||q.moved)return;const n=performance.now();
  if(n-last<300&&Math.hypot(x-lx,y-ly)<28){last=0;pick(null);z?unzoom():zoomAt(x,y,2.1);return}last=n;lx=x;ly=y;const h=hit(x,y);tapWord(h);if(!h)on('blank')};
 const mid=t=>[(t[0].clientX+t[1].clientX)/2,(t[0].clientY+t[1].clientY)/2,Math.hypot(t[0].clientX-t[1].clientX,t[0].clientY-t[1].clientY)];
 let pin=null,pan=null;
 box.addEventListener('touchstart',e=>{const t=e.touches;if(t.length==2){clearTimeout(g?.t);g=null;const[x,y,d]=mid(t);if(!z&&!zoomAt(x,y,1))return;pin={d,x,y,v:{...z.v}};pan=null}else if(t.length==1&&e.target.tagName!='BUTTON'){down(t[0].clientX,t[0].clientY);if(z)pan={x:t[0].clientX,y:t[0].clientY,v:{...z.v}}}},{passive:true});
 box.addEventListener('touchmove',e=>{const t=e.touches;if(pin&&t.length>1){e.preventDefault();const[x,y,d]=mid(t);zset(about(pin.v,pin.x,pin.y,d/pin.d,x-pin.x,y-pin.y));return}
  if(g&&move(t[0].clientX,t[0].clientY)){e.preventDefault();return}if(z&&pan){e.preventDefault();zset({...pan.v,offsetX:pan.v.offsetX+t[0].clientX-pan.x,offsetY:pan.v.offsetY+t[0].clientY-pan.y})}},{passive:false});
 box.addEventListener('touchend',e=>{if(pin){if(e.touches.length<2){pin=null;pan=null;g=null;if(z&&z.v.scale<z.v0.scale*1.06)unzoom()}return}pan=null;const t=e.changedTouches[0];if(e.target.tagName!='BUTTON'){if(g&&e.cancelable)e.preventDefault();up(t.clientX,t.clientY)}},{passive:false});
 box.addEventListener('touchcancel',()=>{clearTimeout(g?.t);g=pin=pan=null});
 box.addEventListener('mousedown',e=>{if(e.button||e.target.tagName=='BUTTON')return;if(z)pan={x:e.clientX,y:e.clientY,v:{...z.v}};down(e.clientX,e.clientY,true)});
 addEventListener('mousemove',e=>{if(!g)return;if(!move(e.clientX,e.clientY)&&z&&pan)zset({...pan.v,offsetX:pan.v.offsetX+e.clientX-pan.x,offsetY:pan.v.offsetY+e.clientY-pan.y})});
 addEventListener('mouseup',e=>{pan=null;up(e.clientX,e.clientY)});
 box.addEventListener('contextmenu',e=>e.preventDefault());
 box.addEventListener('wheel',e=>{if(!e.ctrlKey)return;e.preventDefault();if(!z&&(e.deltaY>0||!zoomAt(e.clientX,e.clientY,1)))return;zset(about(z.v,e.clientX,e.clientY,Math.exp(-e.deltaY*.006),0,0));if(z.v.scale<z.v0.scale*1.03)unzoom()},{passive:false});

 /* ---- enlarging: the page is drawn again at the new size, so the ink stays sharp */
 const about=(v,x,y,f,dx,dy)=>{const b=box.getBoundingClientRect(),s=Math.max(z.v0.scale*.96,Math.min(z.v0.scale*4,v.scale*f)),k=s/v.scale;x-=b.left;y-=b.top;return{scale:s,offsetX:x-(x-v.offsetX)*k+dx,offsetY:y-(y-v.offsetY)*k+dy}};
 function zoomAt(x,y,f){const h=shown().find(c=>{const r=c.getBoundingClientRect();return x>=r.left&&x<=r.right&&y>=r.top&&y<=r.bottom});if(!h)return false;const r=h.getBoundingClientRect(),b=box.getBoundingClientRect(),v={scale:h.view.scale,offsetX:r.left-b.left+h.view.offsetX,offsetY:r.top-b.top+h.view.offsetY};
  z={c:h,v,v0:v};const k=DPR();Z.width=W*k;Z.height=H*k;Z.hidden=false;box.classList.add('zoomed');zset(f==1?v:about(v,x,y,f,0,0));on('zoom',true);return true}
 function zset(v){const p=z.c.p,cw=p.L.contentW*v.scale,ch=p.L.contentH*v.scale,m=8,c=(o,s,V)=>s+2*m<=V?(V-s)/2:Math.min(m,Math.max(V-s-m,o));
  if(v.scale>z.v0.scale*1.02)v={scale:v.scale,offsetX:c(v.offsetX,cw,W),offsetY:c(v.offsetY,ch,H)};z.v=v;if(!z.q){z.q=1;requestAnimationFrame(()=>{if(z){z.q=0;zdraw()}})}}
 function zdraw(){drawInto(z.c.p,Z,z.v,DPR())}
 function unzoom(){if(!z)return;z=null;Z.hidden=true;Z.width=Z.height=0;Z.r=null;box.classList.remove('zoomed');on('zoom',false)}

 B.addEventListener('keydown',e=>{const d={ArrowLeft:1,PageDown:1,ArrowRight:-1,PageUp:-1}[e.key];if(d){e.preventDefault();api.turn(d)}else if(e.key=='Escape'){z?unzoom():pick(null)}});
 const theme=()=>{const t=THEMES[opt.theme];for(const k of['paper','desk','ink','head','foot','allah','name'])document.documentElement.style.setProperty('--m-'+k,t[k]);document.documentElement.dataset.mushaf=opt.theme};
 const api={get page(){return at},get two(){return two},get zoomed(){return!!z},opt,total:TOTAL,ours,theirs,unzoom,
  go(n){n=Math.max(1,Math.min(TOTAL,n));if(z)unzoom();jump(n,false);on('page',at)},
  turn(d){const i=Math.max(0,Math.min(sheets.length-1,idx(at)+d));if(i==idx(at))return;if(z)unzoom();at=first(i);B.scrollTo({left:-i*W,behavior:matchMedia('(prefers-reduced-motion:reduce)').matches?'instant':'smooth'});on('page',at);near()},
  async set(o){Object.assign(opt,o);theme();if('spread'in o){if(z)unzoom();build();return}for(const[,p]of ready)paint(p);if('theme'in o){for(const c of shown())c.p.fitKey='';for(const c of shown())await show(c.parentNode,true);mark();return}refresh()},
  select(k){pick(k?'ayah':null,k&&inAyah(k),{page:at})},clear(){pick(null)},
  /* for tests: every page's boxes, and what is ready */
  _:{ready,engine,orn,hit,shown,boxOf:(n,k)=>{const c=shown().find(c=>c.p.n==n),w=c.p.words.find(w=>w.surah+':'+w.ayah+':'+w.word==k),b=c.p.wordBoundsView(w.index),r=c.getBoundingClientRect();return[r.left+c.view.offsetX+c.view.scale*(b.x0+b.x1)/2,r.top+c.view.offsetY+c.view.scale*(b.y0+b.y1)/2]}}};
 theme();build();await load(at).catch(()=>{});return api};
}
