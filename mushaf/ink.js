/* The words of a page as the mushaf draws them, letter by letter in their tajweed colours, for the reading page. The same outlines and the same colour file as reader.js: nothing is worked out here.
   MushafInk(n) -> {"surah:ayah": [word, ...]}, words counted as in data/q*.json: {w, h, b: width, height and depth below the line, in ems of the text font, p: [[path, group of the legend or -1, offset of the character it draws]]} */
{
const here=document.currentScript.src.replace(/[^/]*$/,''),CDN='https://cdn.quran.ws/qvp/v0.9.0/',TJ='https://cdn.quran.ws/tajweed/v0.3.0/dar-al-maarifa.qtd';
const get=async(u,as)=>{const r=await fetch(u);if(!r.ok)throw Error(u);return as=='text'?r.text():as=='json'?r.json():new Uint8Array(await r.arrayBuffer())};
let base=null;const open=()=>base??=(async()=>{if(!window.QvpEngine&&!window.QVP)await new Promise((ok,no)=>{const e=document.createElement('script');e.src=here+'engine/qvp.js';e.onload=ok;e.onerror=no;document.head.append(e)});
 const[wasm,tj,nm]=await Promise.all([get(here+'engine/qvp_ffi.wasm'),get(TJ),get(here+'names.json','json')]),e=await QVP.QvpEngine.init(wasm),t=e.loadTajweed(tj);return{e,t,split:nm.split}})().catch(x=>{base=null;throw x});
const N=[2,2,4,6,0],C='MLQCZ',r1=v=>Math.round(v*10)/10;
/* one unit of the print in ems of the text font: the height of the same words in both, measured once */
let em=0;const unit=(p,l)=>{if(em)return em;const c=document.createElement('canvas').getContext('2d');c.font='200px QPC';const q=[];for(const w of p.words.slice(0,60)){const t=p.wordForm(w.index,'qpc'),m=c.measureText(t),b=l.get(w.index);if(b&&b.y1-b.y0>9)q.push((m.actualBoundingBoxAscent+m.actualBoundingBoxDescent)/200/(b.y1-b.y0))}q.sort((a,b)=>a-b);return em=q[q.length>>1]};
const pages=new Map();
window.MushafInk=n=>{if(!pages.has(n)){const p=(async()=>{await document.fonts.load('30px QPC','ٱ');const{e,t,split}=await open(),f=CDN+String(n).padStart(3,'0'),[q,l,w]=await Promise.all([get(f+'.qvp'),get(f+'.qvl'),get(f+'.words.json','text')]),p=e.loadPage(q);p.attachWords(w);p.attachLetters(l);
  /* every group gets a colour of its own, read back path by path */
  const L=t.header.legend;L.forEach((g,i)=>g.classes.forEach(c=>p.styleTajweed(t,{classIndex:c,color:QVP.rgba('#0000'+String(i+1).padStart(2,'0'))})));
  const col=p.colors(),T=p.table,S=p.pts,by=new Map;
  for(let i=0;i<p.nPaths;i++){const x=p.pathWord(i);if(x<0)continue;const c=(col[i]>>>8)&0xffffff,g=c>0&&c<=L.length?c-1:-1;let k=T[i*8+2],d=[],b=by.get(x);if(!b)by.set(x,b={x0:1e9,x1:-1e9,y0:1e9,y1:-1e9,d:[]});
   for(let o=T[i*8],z=o+T[i*8+1];o<z;o++){const op=p.ops[o],v=S.subarray(k,k+=N[op]);for(let j=0;j<v.length;j+=2){b.x0=Math.min(b.x0,v[j]);b.x1=Math.max(b.x1,v[j]);b.y0=Math.min(b.y0,v[j+1]);b.y1=Math.max(b.y1,v[j+1])}d.push([C[op],[...v]])}const a=p.pathLetter(i);b.d.push([d,g,a?a.at:-1,p.pathEvenOdd(i)])}
  const u=unit(p,by),c=document.createElement('canvas').getContext('2d');c.font='200px QPC';
  /* the line the words stand on: from the depth of each word in the text font, the middle one of its line */
  const lines=new Map;for(const w of p.words){const b=by.get(w.index);if(!b)continue;const m=c.measureText(p.wordForm(w.index,'qpc')),y=b.y1-m.actualBoundingBoxDescent/200/u;(lines.get(w.line)||lines.set(w.line,[]).get(w.line)).push(y)}for(const[l,a]of lines){a.sort((x,y)=>x-y);lines.set(l,a[a.length>>1])}
  const out={};for(const w of p.words){const b=by.get(w.index);if(!b)continue;const k=w.surah+':'+w.ayah,s=split[k],o=(s&&w.word>s?w.word-1:w.word)-1,y=lines.get(w.line),z={w:(b.x1-b.x0)*u,h:(b.y1-b.y0)*u,b:(b.y1-y)*u,t:p.wordForm(w.index,'qpc'),vb:[0,0,r1(b.x1-b.x0),r1(b.y1-b.y0)],p:b.d.map(([d,g,a,eo])=>[d.map(([c,v])=>c+v.map((x,i)=>r1(x-(i%2?b.y0:b.x0))).join(' ')).join(''),g,a,eo])},A=out[k]??=[];
   /* a word the two texts divide differently stays as plain text */if(A[o]!==undefined)A[o]=null;else A[o]=s==o+1?null:z}
  p.free();return{words:out,legend:L.map(x=>({color:x.color,ar:x.label.ar}))}})();pages.set(n,p);p.catch(()=>pages.delete(n));if(pages.size>12)pages.delete(pages.keys().next().value)}return pages.get(n)};
}
