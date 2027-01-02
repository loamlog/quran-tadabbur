/* Listening on the mushaf: Sheikh Ibrahim al-Akhdar, whole surahs and their word and letter times from MP3Quran; or another reciter, given by O.voice(surah) in the same shape (who() names the one in use). The app's own au/ files have other times: never mix the two. */
{
const API='https://api.mp3quran.net/v4/recitations/ibrahim-akhdar/r1/surahs/',MP3='https://server6.mp3quran.net/akdr/';
/* the last ayat of these surahs lack some word times: the whole ayah is marked instead */
const GAPS=new Set(['2:286','3:200','4:176','5:120','7:206','9:129','17:111','18:110']);
const SURE=.5;                                              /* a letter whose time is less certain than this is not marked */
const BAS=s=>s!=1&&s!=9;                                   /* the file of every other surah opens with the basmalah, before its first word */
const last=(L,k,t)=>{let a=0,b=L.length-1,r=-1;while(a<=b){const m=(a+b)>>1;if(L[m][k]<=t){r=m;a=m+1}else b=m-1}return r};
window.Listen=(m,O={})=>{
 const A=O.audio||new Audio();A.preload='auto';A.preservesPitch=true;const S={on:false,by:'word',rep:'',rate:1,times:1,one:1,next:1,n:0,end:null,k:'',busy:false,...O.set},data=new Map();let cur=null,range=null,free=false,mine=false,want=null;
 /* what the reader has kept for listening without a line (the store "tadabbur-au") is used first */
 const kept=async u=>{try{return await(await caches.open('tadabbur-au')).match(u)}catch{}},J=async u=>{const c=await kept(u);if(c)return c.json();const r=await fetch(u);if(!r.ok)throw Error(u);return r.json()};
 const own=async d=>{if(d.src)return d.src;const c=await kept(d.mp3);return d.src=c?URL.createObjectURL(await c.blob()):d.mp3};
 const load=s0=>{const s=(O.who?.()||'')+s0;if(!data.has(s)){const f=O.files?.(s0),p=(async()=>{const v=await O.voice?.(s0);if(v)return v;return main(s0,f)})();data.set(s,p);p.catch(()=>data.delete(s))}return data.get(s)};
 const main=(s,f)=>Promise.all([J(f?.word||API+s+'/word-timings'),J(f?.letter||API+s+'/letter-timings').catch(()=>null)]).then(([w,l])=>({s,mp3:f?.mp3||MP3+String(s).padStart(3,'0')+'.mp3',w:w.data.words,n:(l?.data.letters||[]).reduce((o,x)=>{const k=x[0]+':'+x[1];if(!(o[k]>=x[2]))o[k]=x[2];return o},{}),l:(l?.data.letters||[]).filter(x=>x[6]!=null&&x[6]>=SURE)}));
 const tell=()=>O.on?.({...S,play:!A.paused||!!S.say||!!S.hop});
 /* ---- taking over: the same recitation is sounding elsewhere (the reading page's own files). take() = {k, w: word in the engine's numbering, d: ms into it, play} at this moment. This voice starts beside it, is put in step with it, and only then is the other one let go: done() */
 let take=null;const spotOf=q=>{const[s,a]=q.k.split(':').map(Number),L=cur?.s==s?cur.w:null,i=L?L.findIndex(r=>r[0]==a&&r[1]>=q.w):-1;return i<0?null:Math.min(L[i][2]+q.d,(L[i+1]?.[2]??1e12)-20)/1000};
 async function joinIn(){const q=take,p=q?.at();if(!q)return A.play();take=null;const t=p&&spotOf(p);if(t!=null)A.currentTime=t;if(!q.play){q.done();frame();tell();return}A.muted=true;try{await A.play();for(let i=0;i<3;i++){const n=q.at(),x=n&&spotOf(n);if(x==null||Math.abs(x-A.currentTime)<.07)break;await new Promise(r=>{const f=()=>{A.removeEventListener('seeked',f);clearTimeout(z);r()},z=setTimeout(f,1500);A.addEventListener('seeked',f);A.currentTime=x+.04*(i+1)})}}catch(e){A.muted=false;q.done();throw e}A.muted=false;q.done()}
 /* ---- steps: pieces of ayat one after another, each with a silence after it for the reader's own voice (recite after, memorise). S.it = [{s,a,b,c,d,g,...}]: surah s, from ayah a word b to ayah c word d (b null = whole), g = the silence: 0, 'auto' or seconds */
 /* ---- a voice whose surahs are without their basmalah (d.pre = the file it is in): heard first, by this same player, then the surah. fore() is false when something else was asked for meanwhile */
 let pre=null;const drop=v=>{const f=pre;pre=null;f?.(v)};
 async function fore(d,me){drop(false);const u=await own({mp3:d.pre});if(want!=me)return false;cur=null;S.bas=true;A.src=u;A.playbackRate=S.rate;const p=new Promise(f=>pre=f);tell();A.play().catch(e=>{if(want==me&&e.name!='AbortError')drop(true)});return await p&&want==me}
 let tm=0,sum=0;const clearIt=()=>{drop(false);clearTimeout(tm);S.it=null;S.say=S.hop=S.held=S.seg=S.end=null;S.n=0;sum=0};
 async function piece(){drop(false);const me=want={},z=S.it?.[S.x];clearTimeout(tm);S.say=S.held=null;S.seg=null;if(!z){if(S.it?.length&&S.loop){S.x=0;return piece()}const n=S.it?.length;api.stop();if(n)O.on?.({...S,play:false,done:true});return}
  S.k=z.s+':'+z.a;S.hop=true;S.bas=false;S.lim=null;tell();let d;try{d=await load(z.s)}catch{if(want==me){clearIt();S.on=false;O.on?.({...S,play:false,error:true})}return}if(want!=me)return;if(cur!==d){const u=await own(d);if(want!=me)return;cur=d;A.src=u}
  const gp=d.gaps||GAPS,whole=z.b==null||gp.has(z.s+':'+z.a),L=d.w,i=L.findIndex(r=>r[0]==z.a&&(whole||r[1]>=z.b)),/* he may read words again: a piece of an ayah is the first time it is read */j=!whole&&d.gaps?L.findIndex((r,x)=>x>=i&&r[0]==z.c&&r[1]==z.d):L.findLastIndex(r=>r[0]==z.c&&(whole||r[1]<=z.d));if(i<0||j<i){S.x++;return piece()}
  const t0=z.bas&&z.a==1&&!i?0:L[i][2],e=L[j][3]+40,t1=L[j+1]?Math.min(e,Math.max(L[j][3],L[j+1][2]-10)):e;free=false;await there(z.s,z.a);if(want!=me||S.it?.[S.x]!=z)return;if(z.bas&&z.a==1&&!i&&d.pre&&BAS(z.s)&&!take){const u=await own(d);if(!await fore(d,me)||S.it?.[S.x]!=z)return;cur=d;S.bas=false;A.src=u}S.seg=[t0,t1];A.playbackRate=S.rate;if(!take)A.currentTime=t0/1000;try{await joinIn()}catch(x){if(want==me&&x.name!='AbortError'){clearIt();S.on=false;O.on?.({...S,play:false,error:true})}return}if(want==me)S.hop=false}
 /* an ayah that simply follows the one before it goes on without a break in the sound */
 const joins=(z,n)=>n&&!z.g&&!z.inf&&z.b==null&&n.b==null&&n.s==z.s&&n.a==z.c+1&&m.shows(O.pageOf(n.s,n.a));
 function passed(){const z=S.it[S.x],nx=S.it[S.x+1];if(joins(z,nx)&&!A.ended){const L=cur.w,i=L.findIndex(r=>r[0]==nx.a),j=L.findLastIndex(r=>r[0]==nx.c);if(i>=0){const e=L[j][3]+40;S.x++;S.k=nx.s+':'+nx.a;S.seg=[S.seg[1],L[j+1]?Math.min(e,Math.max(L[j][3],L[j+1][2]-10)):e];return tell()}}const[a,b]=S.seg;S.seg=null;S.hop=true;A.pause();sum+=(b-a)/1000/S.rate;const on=()=>{S.say=null;if(!z.inf)S.x++;piece()};if(!z.g)return on();const g=z.g=='auto'?Math.max(1.2,sum*1.15+.4):+z.g;sum=0;S.say=true;S.hop=false;tell();tm=setTimeout(on,g*1000)}
 const span=(a,b)=>{const L=cur.w.filter(r=>r[0]>=a&&r[0]<=b);return L.length?[L[0][2],L.at(-1)[3]]:null};
 /* what is repeated: the range that was chosen, S.times rounds, else each ayah, S.one rounds (0 = until stopped) */
 const loop=()=>{if(!S.k||S.it)return null;if(S.rep=='range')return S.times==1?null:range;if(S.one==1)return null;const a=+S.k.split(':')[1];return span(a,a)},rounds=()=>S.rep=='range'?S.times:S.one;
 /* the end of the opening: S.next 0 = wait there, 1 = read on, 2 = the same opening again */
 const alike=(n,q)=>m.two?(n-1)>>1==(q-1)>>1:n==q;
 function pageEnd(s,a){if(S.next==2){const[s1,a1]=m.ayahs()[0].split(':').map(Number);return api.start(s1,a1,1,null,true)}S.end=s+':'+a;A.pause();tell()}
 /* the eye arrives before the voice: the page a word stands on is open, and lies flat, before that word is heard. early = the page that was turned to while the last word of the one before was still sounding */
 let early=0,half='';const LEAD=1250,LEAF=820;
 const there=async(s,a)=>{const n=O.pageOf(s,a);if(m.shows(n))return;const near=m.shows(n-1)||m.shows(n-2);mine=true;near?m.turn(1):m.go(n);mine=false;await new Promise(r=>setTimeout(r,near?LEAF:300))};
 let round=0;function bound(){const l=loop();if(l?.[0]!=S.lim?.[0]){round=0;S.n=0}S.lim=l}
 function frame(){if(!S.on||S.end||pre)return;const t=A.currentTime*1000;if(S.it){if(!S.seg||A.seeking)return;if(t>=S.seg[1])return passed();if(t<S.seg[0]-400)return}
  /* the end of what is repeated: again, or on after the chosen number of rounds (0 = until stopped) */
  if(S.lim&&t>=S.lim[1]&&!A.seeking){if(t<S.lim[1]+60)return;if(!rounds()||++round<rounds()){S.n=round;tell();const b=S.lim[0],r=cur.w.find(r=>r[2]>=b);if(r&&!free&&!m.shows(O.pageOf(cur.s,r[0]))){const me=want;S.hop=true;A.pause();there(cur.s,r[0]).then(()=>{if(me!=want||!S.on)return;S.hop=false;A.currentTime=b/1000;A.play()});return}A.currentTime=b/1000;return}round=0;if(S.rep=='range')return api.stop();S.lim=null}
  if(S.rep=='range'&&S.times==1&&range&&t>=range[1]&&!A.seeking)return api.stop();
  let i=last(cur.w,2,t);const bas=i<0&&cur.bas!==false&&BAS(cur.s);if(bas!=!!S.bas){S.bas=bas;tell()}if(i<0){m.follow(null);if(S.k!=cur.s+':1'){S.k=cur.s+':1';tell()}const n=O.pageOf(cur.s,1);if(!m.shows(n)&&!free){mine=true;m.shows(n-1)||m.shows(n-2)?m.turn(1):m.go(n);mine=false}return}const[a,w]=cur.w[i],k=cur.s+':'+a;
  /* the silence he leaves for the pupil after an ayah is passed over; before another page it is long enough for the page to turn, so that the eye arrives first */const rest=(r,x)=>!free&&O.pageOf(cur.s,r[0])!=O.pageOf(cur.s,x[0])?LEAD*S.rate:550;if(cur.tail&&!S.it&&!A.seeking){const r=cur.w[i],x=cur.w[i+1];if(x&&x[0]!=r[0]&&t>r[3]+rest(r,x)&&x[2]-t>260){A.currentTime=(x[2]-40)/1000;return}}
  if(k!=S.k){S.k=k;if(S.rep!='range')bound();tell()}
  const n=O.pageOf(cur.s,a),e=cur.w[i],x=cur.w[i+1];if(n==early||early&&!m.shows(early))early=0;
  if(x&&t>=(e[2]+e[3])/2){const id=k+':'+w,again=S.it?x[2]>=S.seg[1]-60:S.rep=='range'?x[2]>=range[1]:S.lim&&x[2]>=S.lim[1]&&(!S.one||round+1<S.one);if(!again){if(half!=id){half=id;m.ahead?.(cur.s+':'+x[0],x[1]);O.ahead?.()}
    const q=O.pageOf(cur.s,x[0]);if(S.next!=1&&!S.it&&S.rep!='range'&&!alike(n,q)){if(t>=Math.min(x[2]-40,e[3]+300))return pageEnd(cur.s,x[0])}else if(q!=n&&!early&&!free&&m.shows(n)&&!m.shows(q)&&t>=(cur.tail&&!S.it&&x[0]!=a?Math.min(x[2],e[3]+rest(e,x)+40):x[2])-LEAD*S.rate){early=q;mine=true;m.turn(1,S.rate>1.2?460:680);mine=false}}}
  if(!m.shows(n)&&!early){if(free)return;mine=true;m.shows(n-1)||m.shows(n-2)?m.turn(1):m.go(n);mine=false}else if(!early)free=false;
  let nth=0;if(S.by=='letter'){const j=last(cur.l,3,t),x=cur.l[j];if(x&&x[0]==a&&x[1]==w)nth=x[2]}
  (cur.gaps||GAPS).has(k)?m.follow(k,0,0):m.follow(k,w,nth,cur.n[a+':'+w])}
 let raf;const run=()=>{frame();if(!A.paused)raf=requestAnimationFrame(run)};
 A.onplay=()=>{cancelAnimationFrame(raf);run();tell()};A.onpause=tell;A.onseeked=frame;A.onwaiting=()=>{S.busy=true;tell()};A.onplaying=()=>{S.busy=false;tell()};
 /* a surah ends: the next begins with its own basmalah, unless something is being repeated */
 A.onended=()=>{if(pre)return drop(true);if(S.it)return S.seg?passed():0;if(S.lim&&(!rounds()||++round<rounds())){S.n=round;tell();A.currentTime=S.lim[0]/1000;A.play()}else if(S.rep=='range')api.stop();else if(cur.s<114){if(S.next!=1&&S.rep!='range'&&!alike(O.pageOf(cur.s,cur.w.at(-1)[0]),O.pageOf(cur.s+1,1)))return pageEnd(cur.s+1,1);api.start(cur.s+1,1,1,null,true)}else api.stop()};
 A.ontimeupdate=()=>{if(A.duration&&A.duration-A.currentTime<25&&cur?.s<114&&warm!=cur.s+1){warm=cur.s+1;load(warm).then(async d=>{next=new Audio();next.preload='auto';next.muted=true;next.src=await own(d)}).catch(()=>{})}};let warm=0,next;
 A.onerror=()=>{if(pre)return drop(true);if(S.on){clearIt();S.on=false;m.follow(null);O.on?.({...S,play:false,error:true})}};
 const api={get state(){return{...S,play:!A.paused||!!S.say||!!S.hop}},steps(it,x=0,again,tk){clearIt();take=tk||null;S.loop=again;S.on=true;S.busy=true;S.rep='';range=null;S.it=it;S.x=x;return piece()},audio:A,/* other numbers of rounds while it sounds: the same steps in another count */swap(it,x,again){if(S.it){S.it=it;S.x=x;S.loop=again;tell()}},
  /* from a word, an ayah or a range [s,a,w,s2,a2,w2] */
  async start(s,a,w=1,to,on,tk){clearIt();take=tk||null;const me=want={};S.on=true;S.busy=true;S.k=s+':'+a;S.bas=false;range=null;if(!on)free=false;tell();let d;
   try{d=await load(s)}catch{if(want==me){S.on=false;O.on?.({...S,play:false,error:true})}return}if(want!=me)return;
   if(cur!==d){const u=await own(d);if(want!=me)return;cur=d;A.src=u}const r=d.w.find(r=>r[0]==a&&r[1]>=w)||d.w.find(r=>r[0]>=a);if(to&&to[0]==s){const e=d.w.findLast(r=>r[0]==to[1]&&r[1]<=to[2]);if(e&&r){range=[r[2],e[3]];S.rep='range'}}else if(S.rep=='range')S.rep='';if(!on||to)round=S.n=0;
   if(!free){await there(s,a);if(want!=me)return}
   if(a==1&&w==1&&!range&&!take&&d.pre&&BAS(s)){const u=await own(d);if(!await fore(d,me))return;cur=d;S.bas=false;A.src=u}
   A.playbackRate=S.rate;if(!take)A.currentTime=a==1&&w==1&&!range?0:(r?.[2]||0)/1000;bound();try{await joinIn()}catch(e){if(want==me&&e.name!='AbortError'){S.on=false;O.on?.({...S,play:false,error:true})}}},
  toggle(){if(S.end){const[s,a]=S.end.split(':').map(Number);return api.start(s,a,1,null)}if(pre)return A.paused?A.play():A.pause();if(S.it){if(S.say){clearTimeout(tm);S.say=null;S.held=true;return tell()}if(S.held){S.x++;return piece()}if(!S.seg)return}A.paused?A.play():A.pause()},
  /* where the voice is now: the ayah, the word, ms into that word */
  get here(){if(!S.on||!cur||S.bas)return null;const t=A.currentTime*1000,i=last(cur.w,2,t+1);if(i<0)return null;const r=cur.w[i];return{k:cur.s+':'+r[0],w:r[1],d:t-r[2]}},get taking(){return!!take},
  get time(){return[A.currentTime||0,A.duration||0]},seek(t){A.currentTime=Math.max(0,Math.min((A.duration||1)-.2,t));free=false},
  /* one ayah on or back, into the neighbouring surah too */
  step(d){S.end=null;if(S.it){const g=S.it[S.x]?.sg;let x=S.x;while(S.it[x]&&S.it[x].sg==g)x+=d;if(d<0){const h=S.it[x]?.sg;while(x>0&&S.it[x-1].sg==h)x--}A.pause();sum=0;S.x=Math.max(0,x);return piece()}if(pre){const[s,a]=S.k.split(':').map(Number);return api.start(s,Math.max(1,a+d))}if(!cur||!S.k)return;const a=+S.k.split(':')[1]+d,r=cur.w.find(r=>r[0]==a);free=false;if(r){if(S.rep=='range')S.rep='';round=S.n=0;A.currentTime=a==1?0:r[2]/1000;S.k=cur.s+':'+a;bound();tell();if(A.paused)A.play()}else if(d>0&&cur.s<114)api.start(cur.s+1,1);else if(d<0)a<1&&cur.s>1?load(cur.s-1).then(x=>api.start(cur.s-1,x.w.at(-1)[0])).catch(()=>{}):A.currentTime=0},stop(){want=null;take=null;clearIt();S.on=false;A.pause();S.k='';S.lim=null;S.rep='';S.bas=false;range=null;m.follow(null);tell()},
  /* how it goes on, from the one sheet both readers share */
  mode(o){const k=S.one!=o.one||S.times!=o.times;S.one=o.one;S.times=o.times;S.next=o.next;if(S.end&&S.next)S.end=null;if(S.by!=o.by){S.by=o.by;if(S.on)frame()}if(S.rate!=o.rate)S.rate=A.playbackRate=o.rate;if(k&&S.on&&cur){round=S.n=0;bound()}tell()},get early(){return early},
  /* a whole surah and its times, kept on this device */
  async keep(s,f){const d=await load(s),c=await caches.open('tadabbur-au'),F=O.files?.(s);for(const u of d.urls||[F?.word||API+s+'/word-timings',F?.letter||API+s+'/letter-timings'])if(!await c.match(u)){const r=await fetch(u);if(r.ok)await c.put(u,r)}if(await c.match(d.mp3))return;const r=await fetch(d.mp3);if(!r.ok)throw 0;const all=+r.headers.get('content-length')||0,q=r.body.getReader(),B=[];let n=0;for(;;){const{done,value}=await q.read();if(done)break;B.push(value);n+=value.length;f?.(n,all)}await c.put(d.mp3,new Response(new Blob(B,{type:'audio/mpeg'}),{headers:{'content-type':'audio/mpeg'}}))},
  /* how far into its ayah the voice is, 0-1 */
  get part(){const a=+S.k.split(':')[1],s=cur&&a&&!S.bas?span(a,a):null;return s?Math.max(0,Math.min(1,(A.currentTime*1000-s[0])/(s[1]-s[0]||1))):0},
  rate(v){S.rate=A.playbackRate=v;tell()},
  back(){free=false;if(S.k){const[s,a]=S.k.split(':').map(Number),n=O.pageOf(s,a);if(!m.shows(n))m.go(n)}},
  page(){if(S.on&&!mine)free=true},frame};
 return api};
}
