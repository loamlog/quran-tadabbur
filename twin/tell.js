/* What can be told of a difference from the letters alone, in plain Thai. Two kinds, never mixed with what scholars explain:
   lang  a remark on the language of one place where two ayat part
   cue   a way to remember which is which. Found by tools/twin.js, which checks it against the whole Quran; here it is only put into words */
(function(g){const C=g.TwinCore||(typeof require!='undefined'&&require('./core.js'));
const PN={كم:'พวกเจ้า',هم:'พวกเขา',نا:'เรา',ك:'เจ้า',ه:'เขา หรือสิ่งเพศชาย',ها:'นาง หรือสิ่งเพศหญิง',هن:'พวกนาง',كما:'เจ้าทั้งสอง',هما:'เขาทั้งสอง'},SU=Object.keys(PN).sort((a,b)=>b.length-a.length);
const cj=b=>/^[وف]/.test(b)?[b[0],b.slice(1)]:['',b],W={و:'وَ (และ)',ف:'فَ (แล้ว, ดังนั้น)'};
function lang(p,q,kind,k,o){if(!p.length||!q.length)return'';if(p.length>1||q.length>1)return'';const a=C.bare(p[0][0]),b=C.bare(q[0][0]),[u,x]=cj(a),[v,y]=cj(b);
  if(kind=='vowel')return'ตัวอักษรเดียวกัน สระต่างกัน';
  if(x==y&&u!=v&&u&&v)return`คำเชื่อม ${W[u]} ↔ ${W[v]}`;if(a==v+b||b==u+a||u+b==a||v+a==b)return u&&!v||v&&!u?`${u?k:o} มีคำเชื่อม ${W[u||v]}`:'';
  const dx=x.startsWith('ال')&&x.slice(2)==y,dy=y.startsWith('ال')&&y.slice(2)==x;if(dx||dy)return`${dx?k:o} เจาะจง (มี ال) ${dx?o:k} ไม่เจาะจง`;
  for(const s of SU)for(const t of SU)if(s!=t&&a.endsWith(s)&&b.endsWith(t)&&a.length-s.length>1&&a.slice(0,-s.length)==b.slice(0,-t.length))return`สรรพนามท้ายคำ ${PN[s]} ↔ ${PN[t]}`;
  if(p[0][3]=='คำบุพบท'&&q[0][3]=='คำบุพบท'&&p[0][4]&&q[0][4])return p[0][4]==q[0][4]?'คำบุพบทเดียวกัน สรรพนามต่างกัน':'คำบุพบทต่างกัน';
  if(p[0][2]&&p[0][2]==q[0][2])return p[0][3]=='คำกริยา'&&q[0][3]=='คำกริยา'?'คำกริยาเดียวกัน ผันต่างกัน':'รากเดียวกัน รูปคำต่างกัน';return''}
const cue=(z,E,k,b)=>{if(!z)return'';const[t,side,w,...r]=z,at=side?b:k,B=w=>`<bdi>${E(w)}</bdi>`;
  return{u:()=>`${B(w)} คำรูปนี้มีที่ <b>${at}</b> แห่งเดียวในอัลกุรอาน`,
   n:()=>`${B(w)} ที่ <b>${at}</b> มีคำรากเดียวกันอยู่ในอายะฮ์${r[1]}ด้วย คือ ${B(r[0])} (${r[2]})`,
   l:()=>`${B(w)} มีอักษร ${B(r[0])} เหมือนชื่อซูเราะฮ์ ${B(r[1])} (${at})`,
   a:()=>`ไล่ตามอักษรอาหรับ ${B(r[0])} มาก่อน ${B(r[1])} ตรงกับลำดับในเล่ม <b>${r[2]}</b> มาก่อน <b>${r[3]}</b>`,
   d:()=>`<b>${at}</b> เป็นคำเจาะจง ${B(w)} อีกที่ไม่มี ${B('ال')}`,
   m:()=>r[0]?`<b>${at}</b> มี ${B(r[0]=='و'?'وَ':'فَ')} นำหน้า เป็น ${B(w)} อีกที่ไม่มี`:`<b>${at}</b> มีคำเพิ่ม ${B(w)} อีกที่ไม่มี`}[t]()};
g.TwinTell={lang,cue,cj};if(typeof module!='undefined')module.exports=g.TwinTell})(typeof globalThis!='undefined'?globalThis:this);
