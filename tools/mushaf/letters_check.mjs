/* Do the letter times name the same letters as the page? node letters_check.mjs CDNFOLDER SOUNDFOLDER(N.letter.json) — uses the rule inside reader.js */
import fs from 'fs';import path from 'path';import{fileURLToPath as F}from'url';
const src=fs.readFileSync(path.join(path.dirname(F(import.meta.url)),'../../mushaf/reader.js'),'utf8'),a=src.indexOf(" const NJ="),b=src.indexOf(" const letterOf=");const slots=new Function(src.slice(a,b)+';return slots')();
const[,,D,S]=process.argv,W={};for(let p=1;p<=604;p++)Object.assign(W,JSON.parse(fs.readFileSync(`${D}/${String(p).padStart(3,'0')}.words.json`)));let ok=0,bad=[];
for(let s=1;s<=114;s++){const M={};for(const r of JSON.parse(fs.readFileSync(`${S}/${s}.letter.json`)).data.letters){const k=`${s}:${r[0]}:${r[1]}`;M[k]=Math.max(M[k]||0,r[2])}for(const k in M)slots(W[k].qpc).o.length==M[k]?ok++:bad.push(k)}console.log(ok,'agree;',bad.length,'do not:',bad.join(' '));
