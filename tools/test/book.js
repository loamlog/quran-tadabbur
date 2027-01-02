/* data/book*.json and books/karmani against the Quran text, apart from the code that made them. node tools/test/book.js */
const fs=require('fs'),p=require('path'),crypto=require('crypto'),R=p.join(__dirname,'../..'),T=f=>fs.readFileSync(p.join(R,f),'utf8'),J=f=>JSON.parse(T(f)),L=f=>T(f).trim().split('\n').map(x=>JSON.parse(x));let bad=0,ok=0;const t=(n,c,x='')=>{c?ok++:bad++;console.log(c?'  ok ':'FAIL ',n,c?'':x)};
const A={};for(let i=0;i<31;i++){const q=J(`data/q${i}.json`);for(const g in q)for(const a of q[g])A[a.k]=a}
const U=L('books/karmani/source.jsonl'),M=J('books/karmani/ayah-map.json'),Q=L('books/karmani/translation-queue.jsonl'),B=J('data/book.json');
t('589 items, each once, the same in all three',U.length==589&&new Set(U.map(u=>u.id)).size==589&&U.every((u,i)=>u.id==M[i].id&&u.id==Q[i].id&&B.i[u.id]));
t('checksums',U.every((u,i)=>crypto.createHash('sha256').update(u.ar).digest('hex').slice(0,12)==u.sha&&Q[i].sha==u.sha));
const pg=new Set(U.flatMap(u=>{const o=[];for(let i=u.p[0];i<=u.p[1];i++)o.push(i);return o}));t('pages 63 to 258, none missing',[...Array(196)].every((_,i)=>pg.has(i+63))&&pg.size==196);
/* a link is right when the skeleton of the words quoted stands in that ayah at that place. Long vowels and hamza are written otherwise today, so only the other letters are compared */
const sk=s=>s.replace(/[وىي]\u0670/g,'').replace(/[^\u0621-\u063a\u0641-\u064a]/g,'').replace(/[اأإآءىيوؤئ]/g,'').replace(/[ةت]/g,'ت').replace(/(.)\1+/g,'$1');const wr=[];let n=0;
for(const m of M)for(const q of m.q){if(!['both','text','quran'].includes(q.how)||!q.at.length)continue;n++;const g=q.at;const w=g.map(([k,u,v])=>A[k].w.slice(u,v).map(x=>x[0]).join('')).join('');const same=k=>sk(k)==sk(q.q);if(!same(w)&&!g.some(([k,u,v])=>same(A[k].w.slice(u,v).map(x=>x[0]).join(''))))wr.push(m.id+' '+q.q+' '+g[0])}
t(n+' links: the words are there',!wr.length,wr.slice(0,8));
t('nothing untranslated is shown as translated',Q.every(q=>B.i[q.id][6]<2||q.pub));t('no summary on the site',!/"b":|"t":"/.test(T('data/book.json')+T('data/twin.json').slice(0,2e6)));t('no scholar named where none checked',Q.every(q=>q.st!='scholar'||q.by?.scholar));
console.log(ok,'ok',bad,'bad');process.exit(bad?1:0)
