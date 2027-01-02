/* What can be told of a difference from the letters alone, in plain Thai. Two kinds, never mixed with what scholars explain:
   lang  a remark on the language of one place where two ayat part
   cue   a way to remember which is which. Found by tools/twin.js, which checks it against the whole Quran; here it is only put into words */
(function(g){const C=g.TwinCore||(typeof require!='undefined'&&require('./core.js'));
/* who is meant, by the corpus's own signs (person, gender, number) */
const PN={'1S':'ฉัน','1P':'เรา','2MS':'เจ้า','2FS':'เจ้า (หญิง)','2D':'เจ้าทั้งสอง','2MD':'เจ้าทั้งสอง','2MP':'พวกเจ้า','2FP':'พวกเจ้า (หญิง)','3MS':'เขา หรือสิ่งเพศชาย','3FS':'นาง หรือสิ่งเพศหญิง','3D':'ทั้งสอง','3MD':'ทั้งสอง','3FD':'ทั้งสอง (หญิง)','3MP':'พวกเขา','3FP':'พวกนาง'},NB={S:'เอกพจน์',D:'ทวิพจน์',P:'พหูพจน์'},GD={M:'เพศชาย',F:'เพศหญิง'},TN={P:'อดีต',I:'ปัจจุบันหรืออนาคต',C:'คำสั่ง'};
const cj=b=>/^[وف]/.test(b)?[b[0],b.slice(1)]:['',b],W={w:'وَ (และ)',f:'فَ (แล้ว, ดังนั้น)',و:'وَ (และ)',ف:'فَ (แล้ว, ดังนั้น)'};
/* the signs of one word out of data/gram.json (tools/gram.py): {v: verb [tense, voice, form, who], n: noun [gender, number, known by al- | with tanween], r o: [gender, number], s: pronoun joined to it, c: و ف joined before it} */
const feat=(G,k,i)=>{const t=G&&G.a[k],x=t&&G.t[t.charCodeAt(i)-256];if(!x)return null;const[m,s,p]=x.split(';'),o={s,c:p.replace('D',''),t:m[0]},z=m.slice(1);if(m[0]=='V'){const[a,w]=z.split(' ');o.v=[a[0],a[1],a.slice(2),w];if(s==w)o.s=''}else if('NRO'.includes(m[0])){const q=z.match(/^([123]?)([MF]?)([SDP]?)(I?)$/)||[];o.n=[q[2]||'',q[3]||'',p.includes('D')?'D':q[4]||'',q[1]||'']}return o};
/* a remark on the language of one place, only from what the corpus says of both words; '' where it says nothing. k o = the two ayat */
function lang(p,q,kind,k,o,x,y){if(p.length!=1||q.length!=1)return'';const a=p[0],b=q[0],same=a[2]&&a[2]==b[2]||a[4]&&a[4]==b[4],R=[];if(x&&y){
  if(x.c!=y.c)R.push(x.c&&y.c?`คำเชื่อม ${W[x.c[0]]} ↔ ${W[y.c[0]]}`:`${x.c?k:o} มีคำเชื่อม ${W[(x.c||y.c)[0]]}`);
  if(same&&x.v&&y.v){const[t,c,f,w]=x.v,[t2,c2,f2,w2]=y.v;if(c!=c2)R.push(`${c=='p'?k:o} เป็นรูปถูกกระทำ`);if(t!=t2)R.push(`กริยา${TN[t]} ↔ ${TN[t2]}`);if(f!=f2)R.push(`กริยารากเดียวกัน คนละรูป (รูปที่ ${f} ↔ ${f2})`);if(c==c2&&w!=w2&&PN[w]&&PN[w2]&&PN[w]!=PN[w2])R.push(`ประธาน ${PN[w]} ↔ ${PN[w2]}`)}
  if((same||x.t=='R'&&y.t=='R')&&x.n&&y.n&&x.t==y.t&&x.t!='O'){if(x.n[1]&&y.n[1]&&x.n[1]!=y.n[1])R.push(`${NB[x.n[1]]} ↔ ${NB[y.n[1]]}`);if(x.n[0]&&y.n[0]&&x.n[0]!=y.n[0])R.push(`รูป${GD[x.n[0]]} ↔ รูป${GD[y.n[0]]}`);if(x.n[2]&&y.n[2]&&x.n[2]!=y.n[2])R.push(`${x.n[2]=='D'?k:o} เจาะจง (มี ال) ${x.n[2]=='D'?o:k} ไม่เจาะจง`)}
  const pr=f=>f.t=='O'&&f.n?f.n[3]+f.n[0]+f.n[1]:f.s,s=pr(x),s2=pr(y);if(s&&s2&&s!=s2&&PN[s]&&PN[s2]&&PN[s]!=PN[s2]&&(same||x.t=='O'&&y.t=='O'||a[3]=='คำบุพบท'&&b[3]=='คำบุพบท'))R.push(`สรรพนาม ${PN[s]} ↔ ${PN[s2]}`)}
  if(R.length)return R.slice(0,2).join(' · ');if(kind=='vowel')return'ตัวอักษรเดียวกัน สระต่างกัน';if(a[3]=='คำบุพบท'&&b[3]=='คำบุพบท'&&a[4]&&b[4]&&a[4]!=b[4])return'คำบุพบทต่างกัน';if(a[2]&&a[2]==b[2])return'รากเดียวกัน รูปคำต่างกัน';return''}
/* are these two one word in two forms? Only by the notebook's root and lemma or the corpus; likeness of shape alone is not enough */
const one=(p,q,x,y)=>!!(p[2]&&p[2]==q[2]||p[4]&&p[4]==q[4]||x&&y&&(x.t=='R'&&y.t=='R'||x.t=='O'&&y.t=='O')&&C.bare(p[0]).slice(0,1)==C.bare(q[0]).slice(0,1));
/* which letters part, and which words of the Thai answer exactly those letters. th = the place of the word's meaning in the translation or its own meaning. {a b: letters} and w(side, thai) = [from,to] of the pronoun or the joining word in it, or null where that cannot be known */
const TP={'1S':['ข้าพระองค์','ฉัน','ข้า'],'1P':['พวกข้าพระองค์','พวกเรา','เรา'],'2MS':['เจ้า'],'2MP':['พวกเจ้า','พวกท่าน'],'3MP':['พวกเขา'],'3FP':['พวกนาง'],'3FS':['นาง'],'2D':['เจ้าทั้งสอง','ท่านทั้งสอง'],'3D':['เขาทั้งสอง','ทั้งสอง']};
const find=(t,L)=>{for(const z of L){const i=t.indexOf(z);if(i<0)continue;if(t.indexOf(z,i+1)>=0)return null;if(z=='เจ้า'&&/(พวก|พระ)$/.test(t.slice(0,i))||z=='เรา'&&/พวก$/.test(t.slice(0,i))||z=='นาง'&&/พวก$/.test(t.slice(0,i)))return null;return[i,i+z.length]}return null};
const JT={w:/^(และ|โดยที่|ทั้ง ๆ ที่)/,f:/^(ดังนั้น|แล้ว|ฉะนั้น|จึง)/};
function parts(p,q,x,y){if(!one(p,q,x,y))return null;const r=C.letters(p[0],q[0]);if(!r)return null;let w=()=>null;const pr=f=>f?(f.t=='O'&&f.n?f.n[3]+f.n[0]+f.n[1]:f.s):'',s=pr(x),t=pr(y),c=(x?.c||'')!=(y?.c||'');
  if(x&&y&&s&&t&&s!=t&&!c)w=(side,th)=>TP[side?t:s]?find(th,TP[side?t:s]):null;
  else if(x&&y&&c&&s==t)w=(side,th)=>{const f=(side?y:x).c[0],m=f&&JT[f]?.exec(th);return m?[0,m[0].length]:null};
  return{...r,w,why:s&&t&&s!=t?'s':c?'c':''}}
const cue=(z,E,k,b)=>{if(!z)return'';const[t,side,w,...r]=z,at=side?b:k,B=w=>`<bdi>${E(w)}</bdi>`;
  return{u:()=>`${B(w)} คำรูปนี้มีที่ <b>${at}</b> แห่งเดียวในอัลกุรอาน`,
   n:()=>`${B(w)} ที่ <b>${at}</b> มีคำรากเดียวกันอยู่ในอายะฮ์${r[1]}ด้วย คือ ${B(r[0])} (${r[2]})`,
   l:()=>`${B(w)} มีอักษร ${B(r[0])} เหมือนชื่อซูเราะฮ์ ${B(r[1])} (${at})`,
   a:()=>`ไล่ตามอักษรอาหรับ ${B(r[0])} มาก่อน ${B(r[1])} ตรงกับลำดับในเล่ม <b>${r[2]}</b> มาก่อน <b>${r[3]}</b>`,
   d:()=>`<b>${at}</b> ใช้ ${B(w)} มี ${B('ال')} (เจาะจง) ส่วน <b>${side?k:b}</b> ใช้ ${B(r[0])} ไม่มี ${B('ال')}${side?' · แห่งที่มาก่อนไม่เจาะจง แห่งหลังเจาะจง':''}`,
   x:()=>`<b>${k}</b> ใช้ ${B(w)} รูป${GD[r[1]]} ส่วน <b>${b}</b> ใช้ ${B(r[0])} รูป${GD[r[2]]}${r[1]=='M'?' · รูปเพศชายมาก่อนในเล่ม':''}`,
   s:()=>E(w),
   m:()=>(r[0]?`<b>${at}</b> มี ${B(r[0]=='و'?'وَ':'فَ')} นำหน้า เป็น ${B(w)} อีกที่ไม่มี`:`<b>${at}</b> มีคำเพิ่ม ${B(w)} อีกที่ไม่มี`)+(side?' · แห่งที่มาทีหลังมีเพิ่ม':'')}[t]()};
g.TwinTell={lang,cue,cj,feat,one,parts};if(typeof module!='undefined')module.exports=g.TwinTell})(typeof globalThis!='undefined'?globalThis:this);
