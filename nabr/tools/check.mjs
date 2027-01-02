/* Looks the dots over: every one names a real letter, and (with a folder of page files NNN.qvp .qvl .words.json from cdn.quran.ws/qvp/v0.9.0) stands clear of every stroke.
   node tools/check.mjs [folder] */
import fs from 'fs';import vm from 'vm';
const H=new URL('..',import.meta.url).pathname,J=f=>JSON.parse(fs.readFileSync(H+f)),D=J('data/dots.json'),F=process.argv[2];let n=0,lines=0,diff=[],W={};
for(const p in D)for(const t of D[p]){const[,k]=t.match(/^(\d+:\d+:\d+):\d+[a-z]?$/)||[];if(!k)throw Error('bad '+t);W[k]=(W[k]||0)+1;n++}
for(let p=1;p<=604;p++)J(`data/t/${p}.json`).forEach((r,i)=>{lines++;const c=r[3].reduce((a,k)=>a+(W[k]||0),0);if(c!=r[2].length)diff.push(`${p}/${i+1}`)});
console.log(Object.keys(D).length,'pages',n,'dots',lines,'lines; differ from the picture on',new Set(diff.map(x=>x.split('/')[0])).size,'pages:',diff.join(' '));
if(F){globalThis.window=globalThis;for(const f of['engine/qvp.js','place.js'])vm.runInThisContext(fs.readFileSync(H+f,'utf8'));const rd=f=>new Uint8Array(fs.readFileSync(f)),e=await QVP.QvpEngine.init(rd(H+'engine/qvp_ffi.wasm'));let touch=0,lost=0,forced=0,under=0,off=0;
 for(let g=1;g<=604;g++){const f=F+'/'+String(g).padStart(3,'0'),p=e.loadPage(rd(f+'.qvp'));p.N0=p.nPaths;p.attachWords(fs.readFileSync(f+'.words.json','utf8'));p.attachLetters(rd(f+'.qvl'));const L=D[g].map(t=>{const[s,a,w,o]=t.split(':').map(x=>parseInt(x));return[p.findWord(s,a,w),o,'r']}),A=(Nabr.ease(p,L),Nabr.spots(p,L));off+=A.filter(d=>Math.abs(d.x-d.px)>1).length;lost+=L.length-A.length;for(const d of A){forced+=d.forced;if(d.y+d.r>d.top+.01||d.r!=2.46)under++;if(Nabr.near(p.nG,d.x,d.y,8)<d.r)touch++}p.free()}
 console.log('without a letter',lost,'· without a clear place',forced,'· touching ink',touch,'· not above the vowel',under,'· over 1 unit off the middle',off);if(lost||touch||under)process.exit(1)}
