/* Listening on the mushaf: Sheikh Ibrahim al-Akhdar, whole surahs and their word and letter times from MP3Quran. The app's own au/ files have other times: never mix the two. */
{
const API='https://api.mp3quran.net/v4/recitations/ibrahim-akhdar/r1/surahs/',MP3='https://server6.mp3quran.net/akdr/';
/* the last ayat of these surahs lack some word times: the whole ayah is marked instead */
const GAPS=new Set(['2:286','3:200','4:176','5:120','7:206','9:129','17:111','18:110']);
const SURE=.5;                                              /* a letter whose time is less certain than this is not marked */
const BAS=s=>s!=1&&s!=9;                                   /* the file of every other surah opens with the basmalah, before its first word */
const last=(L,k,t)=>{let a=0,b=L.length-1,r=-1;while(a<=b){const m=(a+b)>>1;if(L[m][k]<=t){r=m;a=m+1}else b=m-1}return r};
window.Listen=(m,O={})=>{
 const A=new Audio();A.preload='auto';A.preservesPitch=true;const S={on:false,by:'word',rep:'',rate:1,times:0,k:'',busy:false,...O.set},data=new Map();let cur=null,range=null,free=false,mine=false,want=null;
 const J=u=>fetch(u).then(r=>r.ok?r.json():Promise.reject(Error(u)));
 const load=s=>{if(!data.has(s)){const f=O.files?.(s),p=Promise.all([J(f?.word||API+s+'/word-timings'),J(f?.letter||API+s+'/letter-timings').catch(()=>null)]).then(([w,l])=>({s,mp3:f?.mp3||MP3+String(s).padStart(3,'0')+'.mp3',w:w.data.words,n:(l?.data.letters||[]).reduce((o,x)=>{const k=x[0]+':'+x[1];if(!(o[k]>=x[2]))o[k]=x[2];return o},{}),l:(l?.data.letters||[]).filter(x=>x[6]!=null&&x[6]>=SURE)}));data.set(s,p);p.catch(()=>data.delete(s))}return data.get(s)};
 const tell=()=>O.on?.({...S,play:!A.paused});
 const span=(a,b)=>{const L=cur.w.filter(r=>r[0]>=a&&r[0]<=b);return L.length?[L[0][2],L.at(-1)[3]]:null};
 /* what is repeated: this ayah, this opening of the book, or the range that was chosen */
 const loop=()=>{if(!S.k||!S.rep)return null;const a=+S.k.split(':')[1];if(S.rep=='ayah')return span(a,a);if(S.rep=='range')return range;
  const P=m.ayahs().map(k=>k.split(':').map(Number)).filter(x=>x[0]==cur.s).map(x=>x[1]);return P.includes(a)?span(Math.min(...P),Math.max(...P)):null};
 let round=0;function bound(){const l=loop();if(l?.[0]!=S.lim?.[0])round=0;S.lim=l}
 function frame(){if(!S.on)return;const t=A.currentTime*1000;
  /* the end of what is repeated: again, or on after the chosen number of rounds (0 = until stopped) */
  if(S.lim&&t>=S.lim[1]&&!A.seeking){if(t<S.lim[1]+60)return;if(!S.times||++round<S.times){A.currentTime=S.lim[0]/1000;return}round=0;if(S.rep=='range')return api.stop();S.lim=null}
  let i=last(cur.w,2,t);const bas=i<0&&BAS(cur.s);if(bas!=!!S.bas){S.bas=bas;tell()}if(i<0){m.follow(null);if(S.k!=cur.s+':1'){S.k=cur.s+':1';tell()}const n=O.pageOf(cur.s,1);if(!m.shows(n)&&!free){mine=true;m.shows(n-1)||m.shows(n-2)?m.turn(1):m.go(n);mine=false}return}const[a,w]=cur.w[i],k=cur.s+':'+a;
  if(k!=S.k){S.k=k;if(S.rep!='range')bound();tell()}
  const n=O.pageOf(cur.s,a);if(!m.shows(n)){if(free)return;mine=true;m.shows(n-1)||m.shows(n-2)?m.turn(1):m.go(n);mine=false}else free=false;
  let nth=0;if(S.by=='letter'){const j=last(cur.l,3,t),x=cur.l[j];if(x&&x[0]==a&&x[1]==w)nth=x[2]}
  GAPS.has(k)?m.follow(k,0,0):m.follow(k,w,nth,cur.n[a+':'+w])}
 let raf;const run=()=>{frame();if(!A.paused)raf=requestAnimationFrame(run)};
 A.onplay=()=>{cancelAnimationFrame(raf);run();tell()};A.onpause=tell;A.onseeked=frame;A.onwaiting=()=>{S.busy=true;tell()};A.onplaying=()=>{S.busy=false;tell()};
 /* a surah ends: the next begins with its own basmalah, unless something is being repeated */
 A.onended=()=>{if(S.lim){A.currentTime=S.lim[0]/1000;A.play()}else if(cur.s<114)api.start(cur.s+1,1,1,null,true);else api.stop()};
 A.ontimeupdate=()=>{if(A.duration&&A.duration-A.currentTime<25&&cur?.s<114&&warm!=cur.s+1){warm=cur.s+1;load(warm).then(d=>{next=new Audio();next.preload='auto';next.muted=true;next.src=d.mp3}).catch(()=>{})}};let warm=0,next;
 A.onerror=()=>{if(S.on){S.on=false;m.follow(null);O.on?.({...S,play:false,error:true})}};
 const api={get state(){return{...S,play:!A.paused}},audio:A,
  /* from a word, an ayah or a range [s,a,w,s2,a2,w2] */
  async start(s,a,w=1,to,on){const me=want={};S.on=true;S.busy=true;S.k=s+':'+a;S.bas=false;range=null;if(!on)free=false;tell();let d;
   try{d=await load(s)}catch{if(want==me){S.on=false;O.on?.({...S,play:false,error:true})}return}if(want!=me)return;
   if(cur!==d){cur=d;A.src=d.mp3}const r=d.w.find(r=>r[0]==a&&r[1]>=w)||d.w.find(r=>r[0]>=a);if(to&&to[0]==s){const e=d.w.findLast(r=>r[0]==to[1]&&r[1]<=to[2]);if(e&&r){range=[r[2],e[3]];S.rep='range'}}else if(S.rep=='range')S.rep='';
   A.playbackRate=S.rate;A.currentTime=a==1&&w==1&&!range?0:(r?.[2]||0)/1000;bound();try{await A.play()}catch(e){if(want==me&&e.name!='AbortError'){S.on=false;O.on?.({...S,play:false,error:true})}}},
  toggle(){A.paused?A.play():A.pause()},
  get time(){return[A.currentTime||0,A.duration||0]},seek(t){A.currentTime=Math.max(0,Math.min((A.duration||1)-.2,t));free=false},
  /* one ayah on or back, into the neighbouring surah too */
  step(d){if(!cur||!S.k)return;const a=+S.k.split(':')[1]+d,r=cur.w.find(r=>r[0]==a);free=false;if(r){if(S.rep=='range')S.rep='';A.currentTime=a==1?0:r[2]/1000;S.k=cur.s+':'+a;bound();tell();if(A.paused)A.play()}else if(d>0&&cur.s<114)api.start(cur.s+1,1);else if(d<0)a<1&&cur.s>1?load(cur.s-1).then(x=>api.start(cur.s-1,x.w.at(-1)[0])).catch(()=>{}):A.currentTime=0},stop(){want=null;S.on=false;A.pause();S.k='';S.lim=null;S.rep='';S.bas=false;range=null;m.follow(null);tell()},
  rep(v){const L=range?['','ayah','page','range']:['','ayah','page'];S.rep=v??L[(L.indexOf(S.rep)+1)%L.length];round=0;bound();tell()},times(n){S.times=n;round=0;tell()},
  /* how far into its ayah the voice is, 0-1 */
  get part(){const a=+S.k.split(':')[1],s=cur&&a&&!S.bas?span(a,a):null;return s?Math.max(0,Math.min(1,(A.currentTime*1000-s[0])/(s[1]-s[0]||1))):0},
  rate(v){const L=[1,1.25,1.5,2,.75];S.rate=A.playbackRate=v??L[(L.indexOf(S.rate)+1)%L.length];tell()},
  by(){S.by=S.by=='word'?'letter':'word';if(S.on)frame();tell()},
  back(){free=false;if(S.k){const[s,a]=S.k.split(':').map(Number),n=O.pageOf(s,a);if(!m.shows(n))m.go(n)}},
  page(){if(S.on&&!mine)free=true},frame};
 return api};
}
