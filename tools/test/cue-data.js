/* Every way to remember in data/twin.json is looked up again in the text, apart from the code that made it; and every note leads to a pair of the Quran */
const A={},L=[];for(let i=0;i<31;i++){const q=require('../../data/q'+i+'.json');for(const p in q)for(const a of q[p])if(!A[a.k]){A[a.k]=a;L.push(a)}}
const b=s=>s.normalize('NFC').replace(/[ٱأإآ]/g,'ا').replace(/ٰ/g,'').replace(/[^\u0621-\u064a]/g,''),T=require('../../data/twin.json');let bad=0,n={};const say=(...x)=>{bad++;if(bad<15)console.log('  BAD',...x)};
const G=require('../../data/gram.json'),gk=(a,i)=>G.t[G.a[a].charCodeAt(i)-256],OR=require('../twin-src/order.json');const C=require('../../twin/core.js'),W=new Map;for(const a of L)for(const w of a.w){const k=C.bare(w[0]);(W.get(k)||W.set(k,new Set).get(k)).add(a.k)}
for(const f in T.c){const z=T.c[f],k=f.split('|'),me=k[z[1]],ot=k[1-z[1]],txt=a=>A[a].w.map(w=>C.bare(w[0]));n[z[0]]=(n[z[0]]||0)+1;
 if('ulndx'.includes(z[0])&&!txt(me).includes(C.bare(z[2])))say(f,'word not there',z);
 const at=(a,w)=>A[a].w.map((x,i)=>C.bare(x[0])==C.bare(w)?gk(a,i):'').filter(Boolean);
 if(z[0]=='d'&&(!at(me,z[2]).some(x=>x.split(';')[2].includes('D'))||!at(ot,z[3]).some(x=>/I;/.test(x))))say(f,'known and unknown',z);
 if(z[0]=='x'){const g=(x,s)=>new RegExp('(^|[;R]|[NO]3?|3)'+s).test(x);if(z[4]==z[5]||!at(k[0],z[2]).some(x=>g(x,z[4]))||!at(k[1],z[3]).some(x=>g(x,z[5])))say(f,'gender',z)}
 if(z[0]=='s'&&!OR.some(o=>k.every(x=>o.ks.includes(x))&&o.t==z[2]&&/ข้อ \d+/.test(o.at)))say(f,'order without a source',z);
 if(z[0]=='u'){const s=W.get(C.bare(z[2]));if(s.size!=1||!s.has(me))say(f,'not the only place',[...s])}
 if(z[0]=='l'&&(!b(z[2]).includes(z[3])||!b(z[4]).includes(z[3])))say(f,'letter',z);
 if(z[0]=='n'&&!A[z[5]].w.some(w=>C.bare(w[0])==C.bare(z[3])))say(f,'near',z);
 if(z[0]=='m'&&z[3]&&(C.bare(z[2])[0]!=z[3]||!txt(ot).includes(C.bare(z[2]).slice(1))))say(f,'conj',z);
 if(z[0]=='a'){const o='ابتثجحخدذرزسشصضطظعغفقكلمنهوي';if(o.indexOf(z[3])>=o.indexOf(z[4])||L.indexOf(A[z[5]])>=L.indexOf(A[z[6]]))say(f,'order',z)}}
const BKD=require('../../data/book.json');for(const f in T.n){if(!f.split('|').every(k=>A[k])||!T.n[f].length)say(f);for(const z of T.n[f])if(typeof z!='string'||!BKD.i[z])say(f,'no original',z)}
console.log(n,'notes',Object.keys(T.n).length,bad?bad+' bad':'all ok');
