/* All 604 pages as data: node engine_all.mjs FOLDER (NNN.qvp, .qvl, .words.json from the CDN, and ornaments.qvo).
   Checks: every page and letter layer opens; words are the 77,432; each name in names.json stands on a word that holds it;
   the basmalah's name is found in all 112; the running head, juz and page number are drawn on every page from 3 on. */
import fs from 'fs';import vm from 'vm';import {fileURLToPath as F} from 'url';import path from 'path';
const R=path.join(path.dirname(F(import.meta.url)),'../../mushaf/'),D=process.argv[2]+'/';vm.runInThisContext(fs.readFileSync(R+'engine/qvp.js','utf8'));
globalThis.window=globalThis;globalThis.document={currentScript:{src:R+'reader.js'}};vm.runInThisContext(fs.readFileSync(R+'reader.js','utf8'));
const B=f=>new Uint8Array(fs.readFileSync(f)),NM=JSON.parse(fs.readFileSync(R+'names.json')).names,meta=JSON.parse(fs.readFileSync(R+'../data/meta.json'));
const e=await QVP.QvpEngine.init(B(R+'engine/qvp_ffi.wasm')),orn=e.loadOrnaments(B(D+'ornaments.qvo'));
const bare=s=>s.normalize('NFD').replace(/[^\u0621-\u064a\u0671]/g,'').replace(/[ٱأإآ]/g,'ا');let W=0,bas=0,names=0,left=new Set(Object.entries(NM).flatMap(([k,v])=>v.map(x=>k+':'+x[0]))),bad=[],odd=[];
for(let n=1;n<=604;n++){const f=D+String(n).padStart(3,'0'),p=e.loadPage(B(f+'.qvp'));p.attachWords(fs.readFileSync(f+'.words.json','utf8'));if(!p.attachLetters(B(f+'.qvl')))bad.push(n+' letters');W+=p.words.length;
 const w0=p.words[0];if(w0.surah+':'+w0.ayah!=meta.first[n-1]&&w0.word==1)bad.push(n+' first '+w0.surah+':'+w0.ayah+' '+meta.first[n-1]);
 for(const d of p.decorations)if(d.decoration==2){bas++;if(!basmalahShapes(p,d))bad.push(n+' basmalah')}
 for(const w of p.words){const N=NM[w.surah+':'+w.ayah]?.find(x=>x[0]==w.word);if(!N)continue;names++;left.delete(w.surah+':'+w.ayah+':'+w.word);const t=bare(p.wordForm(w.index,'qpc'));if(!N[1]?!t.includes('لله'):!t.includes(bare(N[1]).replace(/^ال/,'').replace(/ا/g,''))&&![...bare(N[1]).replace(/^ال/,'')].filter(c=>c!='ا').every(c=>t.includes(c)))odd.push(w.surah+':'+w.ayah+':'+w.word+' '+p.wordForm(w.index,'qpc')+' '+N[1])}
 p.layout({viewportW:600,viewportH:950,surahFrames:false});p.dress(orn,{surahHeader:75,ayahMark:47,labels:true,lettering:76});const L=p.dressLabels();if(n>2)for(const k of['surah_name','juz','page_number'])if(!L.some(l=>l.label==k&&l.isDrawn))bad.push(n+' '+k);for(const l of L)if(!l.isDrawn)bad.push(n+' not drawn '+l.label);p.free()}
console.log({words:W,basmalah:bas,names,left:[...left],bad,odd});
