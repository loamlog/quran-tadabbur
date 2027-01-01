/* Ayat that are alike, and ayat tied together: one room for both readers.
   x = what the notebook lends (X2 in index.html), D = data/twin.json. Nothing is stored here but what the reader ties, in the notebook's own "links".
   On the page: one quiet line under an ayah that has a near twin, one key in the mushaf's bar, one line in the label of a touched word that is another word there.
   In the room: two ayat, one over the other; where they part; then the others. Every ayah opens what the notebook has for it, and can itself become the one that is compared. Back undoes one step at a time. */
function Twin(x,D){
const{$,E,X,XT,ic,ard,ls,nm,ord,pageOf,ayOf,load20,annot,LZ,TR,P}=x,C=TwinCore,idf=b=>D.idf[b]??7.6,sn=k=>x.M.sur[k.split(':')[0]-1][1],ref=k=>`<b>${k}</b> ${E(sn(k))}`;
document.querySelector('svg symbol').parentNode.insertAdjacentHTML('beforeend','<symbol id="i-twin" viewBox="0 0 24 24"><circle cx="8.800" cy="12" r="5.700"/><circle cx="15.200" cy="12" r="5.700"/></symbol>');
document.body.insertAdjacentHTML('beforeend','<dialog id="twn" aria-label="อายะฮ์ที่คล้ายกัน"><div id="twh"></div><div id="twb" tabindex="-1"></div></dialog>');x.joinD('twn');
$('srcs')?.querySelector('p')?.insertAdjacentText('beforeend',' · อายะฮ์ที่คล้ายกัน : คอมพิวเตอร์เทียบตัวสะกดของตัวบทในสมุดนี้ รวมรายการมุตะชาบิฮาตของ Waqar144 (github.com/Waqar144/Quran_Mutashabihat_Data, CC0) ยังไม่ผ่านผู้รู้ตรวจทาน');
const W=$('twn'),BD=$('twb');
/* what is known of an ayah: [other, kind, weight, places, listed, from, length] and the reader's own ties */
const rel=k=>D.r[k]||[],tied=k=>x.links.l.filter(p=>p.includes(k)).map(p=>p[0]==k?p[1]:p[0]),told=k=>rel(k)[0]?.[2]>=D.show,
 say=r=>({s:'เหมือนทุกคำ',o:'สลับคำ',p:'มีช่วงที่ซ้ำกัน'})[r[1]]||`ต่างกัน ${r[3]} จุด`;
const tease=k=>{if(!told(k)&&tied(k).length)return[`เชื่อมกับ ${sn(tied(k)[0])} ${tied(k)[0]}`,tied(k).length>1?`อีก ${tied(k).length-1}`:'ที่ฉันเชื่อมไว้'];const L=rel(k).filter(r=>r[2]>=D.show),r=L[0],s=L.filter(r=>r[1]=='s').length;return s>2?[`ซ้ำทุกคำอีก ${s} แห่ง`,`เริ่มจาก ${r[0]}`]:[`คล้ายกับ ${sn(r[0])} ${r[0]}`,say(r)+(L.length>1?` · อีก ${L.length-1}`:'')]};
const line=k=>{const[a,b]=tease(k);return`<button class="twl" data-tw="${k}" aria-label="${E(a)} ${E(b)} เปิดเทียบ">${ic('twin')}<span>${E(a)}<small>${E(b)}</small></span></button>`};
/* ---- on the page */
function read(){const A=document.querySelectorAll('#ay .aya');for(const d of A){const k=d.dataset.a;if(d.querySelector('.twl,.twi')||!told(k))continue;const f=x.mode=='fl'&&d.querySelector('button.no');
  if(f)f.insertAdjacentHTML('afterend',` <button class="twi" data-tw="${k}" aria-label="${E(tease(k)[0])} เปิดเทียบ">${ic('twin')}</button>`);else d.querySelector('.tx')?.insertAdjacentHTML('afterend',line(k))}}
function mean(){for(const d of document.querySelectorAll('#mf .la')){const k=d.dataset.la;if(d.querySelector('.twl')||!told(k))continue;const t=d.querySelector('[data-pt=th] .full')||d.querySelector('.lah');t.insertAdjacentHTML('afterend',line(k))}}
/* this file came after the page was already being read: the lines go in without moving what is in sight */
function late(){const S=x.hh(),t=S.getBoundingClientRect().top+60,e=[...document.querySelectorAll(x.sec=='mf'?'#mf .la':'#ay .aya')].find(e=>e.getBoundingClientRect().bottom>t),f=()=>e?.getBoundingClientRect().top,y=f();read();mean();if(e&&S.scrollTop>1&&Math.abs(f()-y)>.5)S.scrollTop+=f()-y}
/* the mushaf: nothing is put on the printed page. The key in its bar is there only where this page has something to show; it is lit and carries the number of the ayah in hand */
let key=null;const here=()=>{const L=x.MU?.ayahs()||[];return L.filter(k=>told(k)||tied(k).length)};
function bar(){if(!$('mmn'))return;if(!key){key=document.createElement('button');key.id='mtw';key.className='mic';$('mmn').before(key);key.onclick=()=>{const a=x.MU.at(),L=here();a&&L.includes(a)?open(a):L.length==1?open(L[0]):open(L,0)}}
  const a=x.MU?.at(),L=here(),on=a&&L.includes(a),sig=L.length+'|'+(on?a:'');if(key.sig===sig)return;key.sig=sig;key.hidden=!L.length;$('mu').classList.toggle('twk',!!L.length);key.classList.toggle('on',!!on);key.innerHTML=ic('twin')+`<small>${on?a.split(':')[1]:L.length}</small>`;key.setAttribute('aria-label',on?`${tease(a)[0]} เปิดเทียบ`:`หน้านี้มี ${L.length} อายะฮ์ที่คล้ายที่อื่น`)}
setInterval(()=>{if(x.sec=='mf')bar()},500);
/* a touched word that is another word in the nearest ayat */
async function tip(k,i){for(const r of rel(k).filter(r=>r[2]>=D.show&&!/[sp]/.test(r[1])).slice(0,2)){try{await Promise.all([load20(pageOf(k)),load20(pageOf(r[0]))])}catch{return''}const a=ayOf(k).w,b=ayOf(r[0]).w,c=C.compare(a,b,idf);if(![2,3,4].includes(c.ma[i]))continue;const d=c.D.find(d=>i>=d[0]&&i<d[1]);if(!d)continue;const w=b.slice(d[2],d[3]).filter((_,z)=>c.mb[d[2]+z]!=5);if(w.length>4)continue;
  return`<p class="twp" data-t="tw" data-tw="${k}" data-to="${r[0]}" role="button">ที่ ${r[0]} ${w.length?`<bdi>${w.map(z=>E(z[0])).join(' ')}</bdi>`:'ไม่มีคำนี้'}${ic('r')}</p>`}return''}
/* ---- the room. T = the steps taken: {k, b: the one compared, full, hide, ctx, all, by, y, m: what stands open under each ayah} or {pg:[ayat]} */
let T=[],ret=null,cmp=null,seq=0;const now=()=>T.at(-1),fresh=(k,b)=>({k,b:b||null,full:0,hide:0,ctx:0,all:0,by:0,y:0,m:{},q:null});
function open(k,b){ret=null;T=[Array.isArray(k)?{pg:k,y:0}:fresh(k,b)];if(!W.open)W.showModal();draw(0)}
const back1=()=>{const y=T.length>1;if(!y)return;stop();T.pop();draw(now().y)};
function push(s){now().y=BD.scrollTop;stop();T.push(s);x.ovOpen('tw'+T.length,back1);draw(0)}
function shut(){stop();for(let i=T.length;i>1;i--)x.ovGone('tw'+i);T.length=Math.min(T.length,1);W.close()}
W.addEventListener('close',()=>{stop();drill=null});
/* to somewhere else in the notebook; Back from there opens the room again as it was */
async function leave(f){now().y=BD.scrollTop;const keepT=T.map(s=>({...s})),was=x.vn;shut();await f();T=keepT;ret=was}
function back(n){if(ret!==n||ret==null)return;const t=T;ret=null;T=[t[0]];W.showModal();for(let i=2;i<=t.length;i++){T.push(t[i-1]);x.ovOpen('tw'+i,back1)}draw(now().y)}
function linked(){if(W.open&&now()?.k){now().b=null;draw(BD.scrollTop)}}
/* ---- drawing */
const list=s=>{const L=rel(s.k),own=tied(s.k).filter(k=>!L.some(r=>r[0]==k)).map(k=>[k,'u',0,0,0]);return[...L,...own]};
const words=(a,m,sp,s,side)=>{const A=a.w.map((w,i)=>`<span data-w="${i}" class="k${m?m[i]:0}${sp&&(i<sp[0]||i>=sp[1])?' xout':''}">${E(w[0])}</span>`);const cutA=sp&&sp[0]>0,cutB=sp&&sp[1]<a.w.length,more=`<button class="xel" data-r="full" aria-label="แสดงเต็มอายะฮ์">…</button>`;
  return`<p class="plain" dir="rtl" data-side="${side}">${cutA?more+' ':''}${A.join(' ')} ${cutB?more+' ':''}<span class="no">${ard(a.k.split(':')[1])}</span></p>`};
const art=(a,m,sp,s,side)=>{const o=s.m[a.k];return`<article data-v="${a.k}"${s.full?' class="xfull1"':''}><div class="xvh0"><button class="xnm" data-r="more" aria-expanded="${!!o}">${ref(a.k)}</button><button class="ic" data-r="say" aria-label="ฟัง ${a.k}">${ic('po')}</button><button class="ic" data-r="more" aria-label="ศึกษาอายะฮ์ ${a.k}" aria-expanded="${!!o}">${ic('more')}</button></div>${words(a,m,sp,s,side)}${s.full?`<p class="xth">${X(a.th.replace(/ *\[\d+\]/g,''))}</p>`:''}<div class="xst2"${o?'':' hidden'}>${o?study(a,o,s):''}</div></article>`};
/* what the notebook has for this ayah, and only that */
const has=a=>{const k=a.k,p=pageOf(k),t=TR[p],n=x.noteOf(p).t['a'+k],of=(g,i)=>x.span(x.tieKey(p,g,i)).includes(k),st=[0,1,2,3,4,5,6].filter(i=>x.span(x.stopKey(p,i)).includes(k)),li=L=>L.map(h=>`<p>${h}</p>`).join('');const o=[['th','คำแปล',()=>`<p>${X(a.th).replace(/ *\[(\d+)\]/g,'\u2060<sup>$1</sup>')}</p>${a.f.map(f=>`<p class="xfn"><b>${+f[0]}</b> ${X(f[1])}</p>`).join('')}`]];
  if(a.m)o.push(['tf','ตัฟซีร',()=>LZ.tf(k)]);o.push(['vc','ศัพท์และราก',()=>LZ.vc(k)]);
  if(t&&st.length)o.push(['rf','ใคร่ครวญ',()=>li(st.flatMap(i=>[X(t.s[i][0])+` <small>${E(t.s[i][1])}</small>`,'<i>'+X(t.s[i][2])+'</i>']))+x.PROV]);
  for(const[g,c,l]of[['a','pa','ปฏิบัติ'],['d','gd','ข้อชี้แนะ']]){const z=t?[0,1,2].filter(i=>of(g,i)):[];if(z.length)o.push([c,l,()=>li(z.map(i=>X((g=='a'?t.a:t.d)[i])))+x.PROV])}
  if(n)o.push(['nt','ที่จดไว้',()=>`<p class="xme">${E(n)}</p>`]);return o};
const study=(a,o,s)=>{const H=has(a),c=H.find(h=>h[0]==o)||H[0],k=a.k,n=rel(k).length;return`<div class="xtabs" role="tablist">${H.map(h=>`<button role="tab" data-r="tab" data-t="${h[0]}" aria-selected="${h==c}">${h[1]}</button>`).join('')}</div><div class="xpane">${c[2]()}</div><div class="xacts"><button data-r="go">${ic('book')}ไปหน้า ${pageOf(k)}</button><button data-r="note">${ic('pen')}จด</button><button data-r="hz">${ic('hifz')}ท่องจำ</button><button data-r="kp">${ic(x.kpIs(k)?'kpd':'kp')}${x.kpIs(k)?'เอาที่คั่นออก':'คั่น'}</button></div>`};
const ar=(w,c)=>w.length?`<bdi>${(w.length>8?[...w.slice(0,5),['…',''],...w.slice(-2)]:w).map(z=>E(z[0])).join(' ')}</bdi><i>${X(w.length>8?'':w.map(z=>z[1]).join(' '))}</i>`:'<em>ไม่มี</em>';
/* where they part, a line each: this ayah | the other. A part that only stands elsewhere is told once, with the word it comes after */
const rows=(a,b,c)=>{const o=[];for(const d of c.D){const f=(w,m,u,v)=>w.slice(u,v).filter((_,i)=>m[u+i]!=5),p=f(a.w,c.ma,d[0],d[1]),q=f(b.w,c.mb,d[2],d[3]);if(p.length||q.length)o.push([d[0],ar(p),ar(q),{vowel:'สระต่างกัน',add:'เพิ่มคำ',less:'ไม่มีคำนี้'}[d[4]]||''])}
  for(let i=0;i<a.w.length;i++)if(c.ma[i]==5){let e=1;while(c.ma[i+e]==5&&c.to[i+e]==c.to[i+e-1]+1)e++;const j=c.to[i],z=(w,i)=>i?`<s>${E(w[i-1][0])}</s> `:'';o.push([i,`<bdi>${z(a.w,i)}${a.w.slice(i,i+e).map(t=>E(t[0])).join(' ')}</bdi><i>${X(a.w.slice(i,i+e).map(t=>t[1]).join(' '))}</i>`,`<bdi>${z(b.w,j)}${b.w.slice(j,j+e).map(t=>E(t[0])).join(' ')}</bdi><i>${X(b.w.slice(j,j+e).map(t=>t[1]).join(' '))}</i>`,'สลับที่']);i+=e-1}
  return o.sort((a,b)=>a[0]-b[0])};
const around=(k,s)=>{const f=(z,c)=>{const a=z&&ayOf(z);return a?`<div class="xnb ${c}"><span>${z}</span><p class="plain" dir="rtl">${a.w.map(w=>E(w[0])).join(' ')}</p><p class="xth">${X(a.th.replace(/ *\[\d+\]/g,''))}</p></div>`:''},p=x.befKey(k),n=x.nextKey(k),su=z=>z&&z.split(':')[0]==k.split(':')[0]?z:null;let r='';try{const t=x.topOf(k).at(-1);r=t?E(t[0]):''}catch{}
  return`<div class="xctx"><h4>${k}${r?`<small>${r}</small>`:''}</h4>${su(p)?f(p,'xb4'):'<p class="xhint2">ต้นซูเราะฮ์</p>'}<div class="xme1">${k}</div>${su(n)?f(n,'xaf'):'<p class="xhint2">จบซูเราะฮ์</p>'}</div>`};
const note=(a,b)=>{const n=D.n[a+'|'+b]||D.n[b+'|'+a];return n?`<div class="xsay"><h3>ผู้รู้กล่าวไว้</h3>${n.map(z=>`<p>${X(z.t)}</p><small>${E(z.by)} · สรุปเป็นไทย ยังไม่ผ่านผู้รู้ตรวจทาน <a href="${E(z.u)}" target="_blank" rel="noopener">เปิดต้นฉบับ</a></small>`).join('')}</div>`:''};
const head=(t,s)=>{$('twh').innerHTML=`${T.length>1||s?`<button class="ic" data-r="bk" aria-label="ย้อนกลับ">${ic('l')}</button>`:''}<h2>${t}</h2><button class="ic" data-r="x" aria-label="ปิด">${ic('x')}</button>`};
const need=ks=>Promise.all([...new Set(ks.map(k=>pageOf(k)))].map(load20));
const KN=[['s','เหมือนทุกคำ'],['o','สลับคำ หรือต่างบางคำ'],['p','มีช่วงที่ซ้ำกัน'],['u','ที่ฉันเชื่อมไว้']],grp=r=>/[nf]/.test(r[1])?'o':r[1];
async function draw(y){const s=now(),me=++seq;drill=null;if(!s)return;if(s.pg){head(`หน้านี้คล้ายที่อื่น<small>${s.pg.length} อายะฮ์</small>`);try{await need(s.pg)}catch{return bad()}if(me!=seq)return;BD.innerHTML=`<div class="xls">${s.pg.map(k=>{const[a,b]=tease(k),t=ayOf(k).w;return`<button class="xrw" data-r="in" data-k="${k}"><span class="xl">${ref(k)}</span><bdi>${t.slice(0,7).map(w=>E(w[0])).join(' ')}${t.length>7?' …':''}</bdi><small>${E(a)} · ${E(b)}</small></button>`}).join('')}</div>`;BD.scrollTop=y||0;return}
  const k=s.k,L=list(s),r=L.find(r=>r[0]==s.b)||(s.b?[s.b,'u',0,0,0]:L[0]);head('อายะฮ์ที่คล้ายกัน');
  if(!r){try{await need([k])}catch{return bad()}if(me!=seq)return;BD.innerHTML=`<div class="xstage xone">${art(ayOf(k),null,null,s,'a')}</div><p class="xhint2 xnone">ยังไม่พบอายะฮ์อื่นที่ใช้ถ้อยคำคล้ายกันพอให้เทียบ</p>${foot(s,null)}`;return wrap(y)}
  s.b=r[0];const b=s.b;if(!BD.firstChild||BD.dataset.k!=k+b)BD.innerHTML='<p class="xhint2 xnone">กำลังเปิด…</p>';BD.dataset.k=k+b;
  try{await need([k,b,...[k,b].flatMap(z=>[x.befKey(z),x.nextKey(z)]).filter(Boolean)]);await x.loadRK().catch(()=>{})}catch{return bad()}if(me!=seq)return;
  const A=ayOf(k),B=ayOf(b),c=cmp=C.compare(A.w,B.w,idf),z=c.span,cutA=z&&(z[0]>0||z[1]<A.w.length),cutB=z&&(z[2]>0||z[3]<B.w.length),R=rows(A,B,c),same=r[1]=='s',run=r[6]>2&&[r[5],r[6]],ctx=s.ctx||same;
  const kn=!z?'ถ้อยคำไม่คล้ายกัน เชื่อมไว้โดยคุณ':same?'เหมือนกันทุกคำ ที่ช่วยแยกคืออายะฮ์ก่อนหน้า':c.swap&&!c.move?`สลับสรรพนาม · ต่างกัน ${R.length} จุด`:c.move?`สลับที่ · ต่างกัน ${R.length} จุด`:R.length?`ต่างกัน ${R.length} จุด`:'ช่วงนี้เหมือนกันทุกคำ';
  const off=(k,n)=>{const[u,v]=k.split(':').map(Number);return u+':'+(v+n)};
  BD.innerHTML=`<div class="xstage${s.hide?' xhid':''}">${art(A,c.ma,s.full?null:z&&z.slice(0,2),s,'a')}${art(B,c.mb,s.full?null:z&&z.slice(2),s,'b')}</div>
<div class="xtl"><button data-r="play">${ic('po')}<span>ฟังเทียบ</span></button>${R.length?`<button data-r="hide" aria-pressed="${!!s.hide}">${ic(s.hide?'eye':'hide')}<span>${s.hide?'เปิดทั้งหมด':'ซ่อนจุดต่าง'}</span></button><button data-r="drill">${ic('check')}<span>ฝึกแยก</span></button>`:`<button data-r="pair">${ic('hifz')}<span>ท่องคู่นี้</span></button>`}</div>
<div class="xdf"><h3>${kn}${cutA||cutB||s.full?`<button data-r="full">${s.full?'เฉพาะช่วงที่คล้าย':'เต็มอายะฮ์'}</button>`:''}</h3>${R.length&&!s.hide?`<div class="xg2 twc"><b>${k}</b><b>${b}</b></div>${R.map(q=>`<div class="xg2"><div>${q[1]}</div><div>${q[2]}</div>${q[3]?`<small>${q[3]}</small>`:''}</div>`).join('')}`:''}</div>
${run?`<div class="xrn"><button data-r="run" data-d="-1"${run[0]?'':' disabled'} aria-label="คู่ก่อน">${ic('r')}</button><p>คล้ายต่อเนื่องกัน ${run[1]} อายะฮ์<small>${off(k,-run[0])}–${off(k,run[1]-run[0]-1).split(':')[1]} กับ ${off(b,-run[0])}–${off(b,run[1]-run[0]-1).split(':')[1]}</small></p><button data-r="run" data-d="1"${run[0]<run[1]-1?'':' disabled'} aria-label="คู่ถัดไป">${ic('l')}</button></div>`:''}
${note(k,b)}
<details class="xcx"${ctx?' open':''}><summary>อายะฮ์ก่อนและหลัง${ic('d')}</summary><div class="xg2 xcxs">${around(k)}${around(b)}</div></details>
<div id="twm">${others(s,L,r)}</div>${foot(s,r)}`;
  wrap(y);fill(s,L,r,me)}
const bad=()=>{BD.innerHTML=`<p class="xhint2 xnone">โหลดไม่ได้ ตรวจอินเทอร์เน็ต<br><button data-r="again">ลองอีกครั้ง</button></p>`};
const wrap=y=>{BD.scrollTop=y||0;paint()};
/* the other ayat: each shows the words it shares, marked where it differs from the one above. Those of pages not yet here come in as they arrive, in a place kept for them */
const N0=6;const order=(s,L,r)=>{const O=L.filter(q=>q!=r&&q[0]!=s.b);return s.by?O.sort((a,b)=>ord(a[0])-ord(b[0])):KN.flatMap(g=>O.filter(q=>grp(q)==g[0]))};
function others(s,L,r){const O=order(s,L,r),n=s.all?O.length:N0;let g='';const ba=rel(s.b).filter(q=>q[0]!=s.k).length;return(O.length?`<div class="xoh"><h3>อีก ${O.length} แห่ง</h3>${O.length>3?`<button data-r="by" aria-pressed="${!!s.by}">${s.by?'เรียงตามมุศฮัฟ':'เรียงตามความคล้าย'}</button>`:''}</div><div class="xls">${O.slice(0,n).map(q=>{const h=!s.by&&grp(q)!=g&&O.some(z=>grp(z)!=grp(O[0]))?`<h4>${KN.find(z=>z[0]==(g=grp(q)))[1]}</h4>`:'';g=grp(q);return h+`<div class="xrw" data-k="${q[0]}"><button data-r="pick" data-k="${q[0]}"><span class="xl">${ref(q[0])}</span><bdi></bdi><small>${q[1]=='u'?'เชื่อมไว้':say(q)}</small></button>${q[1]=='u'?`<button class="ic" data-r="un" data-k="${q[0]}" aria-label="เลิกเชื่อม ${q[0]}">${ic('x')}</button>`:''}</div>`}).join('')}</div>${O.length>n?`<button class="xmr" data-r="all">แสดงอีก ${O.length-n} แห่ง</button>`:''}`:'')+(ba?`<button class="xmr xnx1" data-r="in" data-k="${s.b}"><span>${s.b} ยังคล้ายที่อื่นอีก ${ba} แห่ง</span>${ic('r')}</button>`:'')}
function fill(s,L,r,me){const A=ayOf(s.k).w;for(const e of BD.querySelectorAll('#twm .xrw')){const k=e.dataset.k,pv=()=>{const B=ayOf(k);if(me!=seq||!e.isConnected||!B)return;if(L.find(q=>q[0]==k)?.[1]=='s'){const p=x.befKey(k),w=p&&p.split(':')[0]==k.split(':')[0]&&ayOf(p)?.w;e.querySelector('bdi').innerHTML=w?`<s>${w.slice(-5).map(z=>E(z[0])).join(' ')}</s>`:'';if(w)e.querySelector('small').textContent='อายะฮ์ก่อนหน้า '+p;return}
    const c=C.compare(A,B.w,idf),[,,u,v]=c.span||[0,0,0,Math.min(9,B.w.length)];e.querySelector('bdi').innerHTML=(u?'… ':'')+B.w.slice(u,v).map((w,i)=>c.mb[u+i]>1?`<u>${E(w[0])}</u>`:E(w[0])).join(' ')+(v<B.w.length?' …':'')};
  ayOf(k)?Promise.resolve(x.befKey(k)&&load20(pageOf(x.befKey(k)))).then(pv):need([k,x.befKey(k)].filter(Boolean)).then(pv).catch(()=>{})}}
const foot=(s,r)=>`${x.sec=='mf'&&T.length==1&&here().length>1?`<button class="xmr xnx1" data-r="pg"><span>หน้านี้มี ${here().length} อายะฮ์ที่คล้ายที่อื่น</span>${ic('r')}</button>`:''}<div class="xft0"><button data-r="tie">${ic('link')}เชื่อมกับอายะฮ์อื่นเอง</button><p>เทียบจากตัวสะกดของตัวบทด้วยคอมพิวเตอร์ ไม่ใช่คำอธิบายความหมาย${r?.[4]?' · คู่นี้อยู่ในรายการมุตะชาบิฮาตของ Waqar144 (CC0) ด้วย':''} · ความหมายคำจาก thai-quran-master-data ซึ่งใช้ AI ช่วยตรวจ</p></div>`;
/* ---- hearing one after the other, by the notebook's own voice: only the part that is alike, or the whole */
let pb=null;function stop(){if(P.pk?.at)x.endAu()}
const paint=()=>{pb=BD.querySelector('[data-r=play]');const on=!!P.pk?.at&&P.pk.two;if(pb)pb.innerHTML=ic(on?'pause':'po')+`<span>${on?'หยุด':'ฟังเทียบ'}</span>`;BD.querySelectorAll('[data-r=say]').forEach(b=>b.innerHTML=ic(P.pk?.at&&P.pk.one==b.closest('[data-v]').dataset.v?'pause':'po'))};
function hear(ks,two){const s=now(),z=s.full||!cmp?.span?null:cmp.span,it=ks.map(k=>{const a=k==s.k,p=z&&(a?z.slice(0,2):z.slice(2)),n=ayOf(k).w.length,w=p&&(p[0]>0||p[1]<n);return{k,a:w?p[0]:null,b:w?p[1]-1:null,g:0,n:0,of:1,sg:1,lb:''}});x.wake();stop();
  const pk={two,one:two?'':ks[0],at:k=>BD.querySelector(`.xstage [data-v="${k}"]`),done:()=>{BD.querySelectorAll('.rd').forEach(e=>e.classList.remove('rd'));if(W.open)paint()}};x.begin(ks,'listen',0,0,{it,pk});paint()}
/* ---- telling them apart: one place at a time, two ways to go on. No marks are kept */
let drill=null;const seg=(w,u,v)=>w.slice(u,v).map(z=>E(z[0])).join(' ');
function drillGo(){const s=now(),A=ayOf(s.k),B=ayOf(s.b),c=cmp,Q=[];for(const d of c.D){const p=seg(A.w,d[0],d[1]),q=seg(B.w,d[2],d[3]);if(p!=q&&d[1]-d[0]<9&&d[3]-d[2]<9)Q.push({k:A.k,w:A.w,u:d[0],v:d[1],lo:c.span[0],hi:c.span[1],o:[p,q]},{k:B.k,w:B.w,u:d[2],v:d[3],lo:c.span[2],hi:c.span[3],o:[q,p]})}
  for(let i=Q.length-1;i>0;i--){const j=Math.random()*(i+1)|0;[Q[i],Q[j]]=[Q[j],Q[i]]}drill={Q:Q.slice(0,8),i:0};const y=BD.scrollTop;now().y=y;x.ovOpen('twd',()=>{drill=null;draw(now().y)});head('ฝึกแยก',1);drillDraw()}
function drillDraw(){const q=drill.Q[drill.i];if(!q){BD.innerHTML=`<div class="xdr"><p class="xdn">ครบทุกจุดแล้ว</p><div class="xtl"><button data-r="dagain">${ic('rep')}<span>อีกรอบ</span></button><button data-r="pair">${ic('hifz')}<span>ท่องคู่นี้ต่อ</span></button></div><button class="xmr" data-r="dx">กลับไปเทียบ</button></div>`;return}
  const u=Math.max(q.lo,q.u-7),v=Math.min(q.hi,q.v+5),o=Math.random()<.5?[0,1]:[1,0],blank=q.got==null?'<span class="xbl" aria-label="ช่องว่าง"></span>':`<span class="xan">${q.o[0]||'·'}</span>`;q.ord??=o;
  BD.innerHTML=`<div class="xdr"><p class="xdq">ที่ ${ref(q.k)} อ่านว่าอย่างไร<small>${drill.i+1}/${drill.Q.length}</small></p><p class="plain" dir="rtl">${u?'… ':''}${seg(q.w,u,q.u)} ${blank} ${seg(q.w,q.v,v)}${v<q.w.length?' …':''}</p><div class="xop">${q.ord.map(i=>`<button data-r="ans" data-i="${i}" class="${q.got==null?'':i==0?'xok':q.got==i?'xno1':'xdim'}"${q.got==null?'':' disabled'}>${q.o[i]?`<bdi>${q.o[i]}</bdi>`:'ไม่มีคำเพิ่ม'}</button>`).join('')}</div>${q.got==null?'':`<p class="xfb">${q.got==0?'ถูกแล้ว':`อีกแบบเป็นของ ${q.k==now().k?now().b:now().k}`}</p><div class="xtl"><button data-r="nextq"><span>ต่อไป</span>${ic('r')}</button></div>`}</div>`;BD.scrollTop=0}
/* ---- touches */
const mark=i=>BD.querySelectorAll('.hit').forEach(e=>e.classList.remove('hit'));
W.addEventListener('click',async e=>{if(e.target==W)return shut();const cc=e.target.closest('[data-cc]');if(cc){const[k,i]=cc.dataset.cc.split(',');return x.openConc(ayOf(k).w[+i],k,+i)}const j=e.target.closest('[data-j]');if(j)return push(fresh(j.dataset.j));
  const w=e.target.closest('.xstage [data-w]'),b=e.target.closest('[data-r]'),s=now();if(w&&!b)return word(w);if(!b){untip();return}untip();const r=b.dataset.r,v=b.closest('[data-v]')?.dataset.v,k=b.dataset.k,y=BD.scrollTop,re=()=>draw(BD.scrollTop);
  if(r=='x')return shut();if(r=='bk')return history.back();if(r=='again')return draw(0);if(r=='in')return push(fresh(k));if(r=='pg')return push({pg:here(),y:0});
  if(r=='pick'){stop();s.b=k;s.hide=0;s.m={};s.ctx=0;return draw(0)}
  if(r=='full'){s.full=s.full?0:1;stop();return draw(y)}if(r=='hide'){s.hide=s.hide?0:1;return draw(y)}if(r=='by'){s.by=s.by?0:1;return re()}if(r=='all'){s.all=1;return re()}
  if(r=='run'){const n=+b.dataset.d,f=z=>{const[a,c]=z.split(':').map(Number);return a+':'+(c+n)};stop();Object.assign(s,fresh(f(s.k),f(s.b)),{full:s.full,hide:s.hide});return draw(0)}
  if(r=='more'){s.m[v]=s.m[v]?'':'th';const a=b.closest('article'),p=a.querySelector('.xst2');p.hidden=!s.m[v];p.innerHTML=s.m[v]?study(ayOf(v),s.m[v],s):'';a.querySelectorAll('[data-r=more]').forEach(q=>q.setAttribute('aria-expanded',!!s.m[v]));return}
  if(r=='tab'){s.m[v]=b.dataset.t;b.closest('.xst2').innerHTML=study(ayOf(v),s.m[v],s);return}
  if(r=='go')return leave(()=>x.jump(v));if(r=='note')return leave(()=>x.jump(v).then(()=>x.openWr('a'+v)));if(r=='hz')return leave(async()=>x.hrec(v)?x.startRev([[v]]):x.startNew([v]));if(r=='kp'){x.setKeep(v);b.closest('.xst2').innerHTML=study(ayOf(v),s.m[v],s);return}
  if(r=='pair')return leave(async()=>[s.k,s.b].every(x.hrec)?x.startRev([[s.k],[s.b]]):x.startNew([s.k,s.b]));
  if(r=='say'){const on=P.pk?.at&&P.pk.one==v;return on?stop():hear([v],0)}if(r=='play')return P.pk?.at&&P.pk.two?stop():hear([s.k,s.b],1);
  if(r=='un'){const was=[...x.links.l],put=l=>{x.links.l=l;x.keep('links',x.links);x.relink()};put(was.filter(p=>!(p.includes(s.k)&&p.includes(k))));return x.toast('เลิกเชื่อมแล้ว',()=>put(was))}
  if(r=='tie')return x.openFind({pick:s.k});if(r=='drill')return drillGo();if(r=='ans'){drill.Q[drill.i].got=+b.dataset.i;return drillDraw()}if(r=='nextq'){drill.i++;return drillDraw()}if(r=='dagain'){drill.Q.forEach(q=>{q.got=null;q.ord=null});drill.i=0;return drillDraw()}if(r=='dx')return history.back()});
BD.addEventListener('toggle',e=>{if(e.target.matches('.xcx')&&now())now().ctx=e.target.open?1:0},true);
/* a touched word: first it is uncovered if it was hidden; then its meaning above it, and the word that stands against it lights up in the other ayah */
const untip=()=>{BD.querySelector('#twt')?.remove();mark()};
function word(w){const a=w.closest('article'),k=a.dataset.v,i=+w.dataset.w,s=now(),f=k==s.k;if(s.hide&&/k[2-5]/.test(w.className)&&!w.classList.contains('xsee')){w.classList.add('xsee');return}const was=w.classList.contains('hit')&&BD.querySelector('#twt');untip();if(was)return;w.classList.add('hit');const o=cmp&&(f?cmp.to:cmp.fro)[i];if(o>=0)BD.querySelector(`.xstage [data-side=${f?'b':'a'}] [data-w="${o}"]`)?.classList.add('hit');
  const z=ayOf(k).w[i],t=document.createElement('div');t.id='twt';t.innerHTML=`<button aria-label="ฟังคำนี้">${ic('po')}</button><button><span>${X(z[1])}</span>${ic('r')}</button>`;BD.append(t);const[q,c]=t.children;q.onclick=e=>{e.stopPropagation();x.playWord(k,i)};c.onclick=e=>{e.stopPropagation();x.openConc(z,k,i)};
  const r=w.getBoundingClientRect(),b=BD.getBoundingClientRect(),W1=t.offsetWidth,H1=t.offsetHeight,m=(r.left+r.right)/2-b.left,l=Math.max(8,Math.min(BD.clientWidth-W1-8,m-W1/2)),dn=r.top-b.top<H1+10;t.classList.toggle('xdn',dn);t.style.left=l+'px';t.style.top=(dn?r.bottom-b.top+6:r.top-b.top-H1-2)+BD.scrollTop+'px';t.style.setProperty('--x',Math.max(14,Math.min(W1-14,m-l))+'px')}
return{open,read,mean,late,bar,tip,back,leave,linked,rel,told,compare:(a,b)=>C.compare(ayOf(a).w,ayOf(b).w,idf),get on(){return W.open},get steps(){return T}}}
