/* The surah names, the long basmalah and the band behind a surah's name, as the mushaf of the app draws them, for use outside it.
   node plates.mjs FOLDER   downloads the pages it needs into FOLDER, writes FOLDER/plates.json; then python3 plates.py FOLDER makes fonts/surah.woff2 and mushaf/band.svg
   Nothing is drawn here: every outline is copied from quran-ws page data (CC BY 4.0) and its ornament set. */
import fs from 'fs';import vm from 'vm';import {fileURLToPath as F} from 'url';import path from 'path';import {execFileSync as X} from 'child_process';
const R=path.join(path.dirname(F(import.meta.url)),'../../mushaf/'),D=process.argv[2]+'/',CDN='https://cdn.quran.ws/qvp/v0.9.0/';
class P2{constructor(s){this.o=s?[...s.o]:[]}moveTo(...a){this.o.push(['M',...a])}lineTo(...a){this.o.push(['L',...a])}quadraticCurveTo(...a){this.o.push(['Q',...a])}bezierCurveTo(...a){this.o.push(['C',...a])}closePath(){this.o.push(['Z'])}rect(x,y,w,h){this.o.push(['M',x,y],['L',x+w,y],['L',x+w,y+h],['L',x,y+h],['Z'])}addPath(p,m){if(m)throw Error('matrix');this.o.push(...p.o)}}
globalThis.Path2D=P2;vm.runInThisContext(fs.readFileSync(R+'engine/qvp.js','utf8'));globalThis.window=globalThis;globalThis.document={currentScript:{src:R+'reader.js'}};vm.runInThisContext(fs.readFileSync(R+'reader.js','utf8'));
const dl=f=>{if(!fs.existsSync(D+f))X('curl',['-sfL','--retry','3','-o',D+f,CDN+f]);return new Uint8Array(fs.readFileSync(D+f))};
const meta=JSON.parse(fs.readFileSync(R+'../data/meta.json')),e=await QVP.QvpEngine.init(new Uint8Array(fs.readFileSync(R+'engine/qvp_ffi.wasm'))),orn=e.loadOrnaments(dl('ornaments.qvo')),out={names:{},bas:null,band:null};
/* meta.json is one page early for some, and a name can stand at the foot of the page before */
for(const n of[...new Set(meta.sur.flatMap(s=>[s[3]-1,s[3],s[3]+1].filter(n=>n>0&&n<605)))]){const f=String(n).padStart(3,'0'),p=e.loadPage(dl(f+'.qvp'));p.attachWords(new TextDecoder().decode(dl(f+'.words.json')));const B=p.buildPaths();
 for(const d of p.decorations){if(d.decoration==1){const o=[];for(let i=0;i<d.nPaths;i++)o.push(...B[d.firstPath+i].o);out.names[d.surah]={box:[d.x0,d.y0,d.x1,d.y1],o}}
  if(d.decoration==2&&!out.bas&&d.x1-d.x0>150){const A=basmalahShapes(p,d),part=v=>A.filter(c=>!!c.name==v).flatMap(c=>c.o.map(([q,v])=>['MLQCZ'[q],...v]));out.bas={box:[d.x0,d.y0,d.x1,d.y1],rest:part(false),name:part(true)}}}
 if(n==50&&!out.band){p.layout({viewportW:345,viewportH:550,surahFrames:false});p.dress(orn,{surahHeader:75});const L=p.dressDrawList().filter(o=>o.kind=='surah_header'),d=p.decorations.find(d=>d.decoration==1);
  out.band={name:[d.x0,d.y0,d.x1,d.y1],draws:L.map(o=>({part:o.part,t:o.transform,color:o.color,placement:o.placement,gradient:o.gradient,evenOdd:o.evenOdd,stroke:o.stroke,sw:o.strokeWidth,o:o.path?.o??null}))}}
 p.free()}
fs.writeFileSync(D+'plates.json',JSON.stringify(out));
console.log(Object.keys(out.names).length,'names',out.bas?.box,out.band.draws.map(x=>[x.part,x.o?.length,x.placement,x.stroke,x.sw].join(' ')).slice(0,12),out.band.draws.length);
