/* Comparing two ayat word by word. One engine for the browser and for tools/twin.js, which builds data/twin.json with it, so what is counted and what is shown can never differ.
   It reads the words the notebook already has ([arabic, thai, root, kind, form]) and never changes a letter of them. Nothing here is a statement about meaning: it only says which words are the same, which are not, and where they stand. */
(function(g){
/* the word as it is pronounced alone: pause signs, tajweed signs and the small differences that come from the word next to it are left out */
const clean=s=>s.replace(/[\u06d6-\u06de\u06e9\u06e2\u06ed\u06df\u06e0\u06e1\u0652\u0653\u0640\s]/g,'').replace(/^(.[\u064b-\u0650\u0670]*)\u0651/,'$1').replace(/[\u0657\u08f0]/g,'\u064b').replace(/[\u065e\u08f1]/g,'\u064c').replace(/[\u0656\u08f2]/g,'\u064d').replace(/\u06e5/g,'').replace(/\u06e6/g,'');
/* the small yeh of إِبۡرَٰهِـۧمَ is the letter yeh: one word, written in two ways in the mushaf */
const bare=s=>s.replace(/\u06e7/g,'ي').replace(/\u0670/g,'').replace(/[^\u0621-\u064a\u0671]/g,'').replace(/[أإآٱ]/g,'ا').replace(/ى/g,'ي').replace(/ة/g,'ه').replace(/ؤ/g,'و').replace(/ئ/g,'ي').replace(/ء/g,'');
/* the last vowel may only be there to join the next word (هُمُ for هُمۡ): one without and one with it are the same word */
const V=/[\u064b-\u0650]$/,sameV=(a,b)=>a==b||a.replace(V,'')==b.replace(V,'')&&(!V.test(a)||!V.test(b));
/* spelling only: the small alif and the written one sound alike */
const say=s=>s.replace(/\u06e7/g,'ي').replace(/\u064e?\u0670/g,'\u064eا').replace(/[أإآٱ]/g,'ا').replace(/ى/g,'ي');
const stem=b=>{const k=b.replace(/^[وف](?=...)/,'');const z=k.replace(/(كما|هما|كم|هم|هن|كن|نا|ها|ك|ه)$/,'');return z.length>2?z:k};
const tok=w=>{const c=clean(w[0]),b=bare(w[0]);return{c,b,y:say(c),r:w[2]||'',k:b.replace(/^[وف](?=...)/,''),z:stem(b)}};
/* 3 same word · 2.6 same letters, other vowels · 1.5 same root, or the same word but for a و / ف before it or a pronoun after it · 0 not the same */
const like=(a,b)=>a.b&&a.b==b.b?(sameV(a.y,b.y)?3:2.6):sameV(a.y,b.y)?3:a.r&&a.r==b.r?1.5:a.k.length>2&&(a.k==b.k||a.z.length>2&&a.z==b.z)?1.5:0;
/* the best way to lay one over the other, in order. Rare words pull harder than common ones, and words in a run harder than words alone */
function align(A,B,idf){const n=A.length,m=B.length,S=Array.from({length:n+1},()=>new Float64Array(m+1)),T=Array.from({length:n+1},()=>new Uint8Array(m+1)),R=Array.from({length:n+1},()=>new Uint8Array(m+1));
  for(let i=1;i<=n;i++)for(let j=1;j<=m;j++){const l=like(A[i-1],B[j-1]);let v=-1;if(l){const w=Math.min(idf(A[i-1].b),idf(B[j-1].b));v=S[i-1][j-1]+l*(.4+w/3)+(R[i-1][j-1]?1.5:0)}
    const u=S[i-1][j],h=S[i][j-1];if(l&&v>=u&&v>=h){S[i][j]=v;T[i][j]=1;R[i][j]=1}else if(u>=h){S[i][j]=u;T[i][j]=2}else{S[i][j]=h;T[i][j]=3}}
  const P=[];let i=n,j=m;while(i&&j){if(T[i][j]==1){P.push([i-1,j-1,like(A[i-1],B[j-1])]);i--;j--}else if(T[i][j]==2)i--;else j--}return P.reverse()}
/* lone small words far from the rest are chance, not likeness: what stays is the run of matches that belong together */
function core(P,A,B,idf){const L=[];let c=null;for(const p of P){if(c&&Math.max(p[0]-c.at(-1)[0],p[1]-c.at(-1)[1])<=7)c.push(p);else L.push(c=[p])}
  const w=c=>c.reduce((s,[i,j,l],x)=>s+(l>=2.6?1:.35)*Math.min(idf(A[i].b),idf(B[j].b))+(x&&c[x-1][0]==i-1&&c[x-1][1]==j-1?.8:0),0);
  const g=L.map(c=>[w(c),c]).filter(([s,c],_,a)=>c.length>1||a.length==1);if(!g.length)return{P:[],s:0};const top=Math.max(...g.map(x=>x[0]));const k=g.filter(([s,c])=>s>=Math.max(4,top*.18)||s==top);return{P:k.flatMap(x=>x[1]),s:k.reduce((n,x)=>n+x[0],0)}}
/* parts said in the other order: a run left over on one side that stands elsewhere on the other */
function moved(A,B,P,idf){const ua=new Set(A.map((_,i)=>i)),ub=new Set(B.map((_,i)=>i)),out=[];for(const p of P){ua.delete(p[0]);ub.delete(p[1])}
  for(const i of [...ua]){if(!ua.has(i))continue;let best=null;for(const j of ub){let e=0;while(ua.has(i+e)&&ub.has(j+e)&&like(A[i+e],B[j+e])>=1.5)e++;if(e&&A.slice(i,i+e).some(t=>idf(t.b)>2.6)&&(!best||e>best[2]))best=[i,j,e]}
    if(best&&(best[2]>1||idf(A[i].b)>3.2||like(A[i],B[best[1]])>=3&&A[i].b.length>2)){out.push(best);for(let x=0;x<best[2];x++){ua.delete(best[0]+x);ub.delete(best[1]+x)}}}return out}
const PR=[['كم','هم'],['كم','نا'],['هم','نا'],['ك','ه'],['ها','ه']],tail=(a,b)=>{for(const[x,y]of PR){if(a.endsWith(x)&&b.endsWith(y)&&a.slice(0,-x.length)==b.slice(0,-y.length))return x+y;if(a.endsWith(y)&&b.endsWith(x)&&a.slice(0,-y.length)==b.slice(0,-x.length))return y+x}return''};
/* a = words of one ayah, b = of the other. Answers:
   ma mb  what each word is: 0 outside the shared part · 1 the same · 2 only here, or another word there · 3 same letters, other vowels · 4 same root, other form · 5 the same but elsewhere
   to fro the word it stands against · D the places where they part: [a0,a1,b0,b1,kind] · span the shared part on each side · same how many words are the same · swap two pronouns change places · s the weight */
function compare(aw,bw,idf,whole){const A=aw.map(tok),B=bw.map(tok);idf??=()=>4;const C=core(align(A,B,idf),A,B,idf),P=C.P,ma=Array(A.length).fill(0),mb=Array(B.length).fill(0),to=Array(A.length).fill(-1),fro=Array(B.length).fill(-1);
  const out={ma,mb,to,fro,D:[],span:null,same:0,swap:0,move:0,s:C.s};if(!P.length)return out;
  const M=moved(A,B,P,idf);let a0=P[0][0],a1=P.at(-1)[0]+1,b0=P[0][1],b1=P.at(-1)[1]+1;for(const[i,j,e]of M)if(i>=a0-6&&i+e<=a1+6&&j>=b0-6&&j+e<=b1+6){a0=Math.min(a0,i);a1=Math.max(a1,i+e);b0=Math.min(b0,j);b1=Math.max(b1,j+e);for(let x=0;x<e;x++){ma[i+x]=mb[j+x]=5;to[i+x]=j+x;fro[j+x]=i+x}out.move+=e}
  /* a word or two that goes before or after belongs to the picture when the whole ayah is short */
  if(whole||a0<=2&&b0<=2)a0=b0=0;if(whole||A.length-a1<=2&&B.length-b1<=2){a1=A.length;b1=B.length}
  for(const[i,j,l]of P){ma[i]=mb[j]=l>=3?1:l>=2.6?3:4;to[i]=j;fro[j]=i;if(l>=3)out.same++}
  for(let i=a0;i<a1;i++)if(!ma[i])ma[i]=2;for(let j=b0;j<b1;j++)if(!mb[j])mb[j]=2;out.span=[a0,a1,b0,b1];
  /* the places where they part, in reading order of the first */
  const Q=P.filter(p=>p[2]>=3);let i=a0,j=b0;const put=(x,y)=>{if(x>i||y>j){/* forms that answer each other one by one are told one by one */let s=[i,j];const z=P.filter(p=>p[2]<3&&p[0]>=i&&p[0]<x&&p[1]>=j&&p[1]<y);const cut=(u,v,k)=>{if(u>s[0]||v>s[1])out.D.push([s[0],u,s[1],v,k||(u==s[0]?'add':v==s[1]?'less':'other')]);s=[u,v]};for(const[u,v,l]of z){cut(u,v);cut(u+1,v+1,l>=2.6?'vowel':'form')}cut(x,y)}i=x;j=y};
  for(const[x,y]of Q){put(x,y);i=x+1;j=y+1}put(a1,b1);
  const t=P.filter(p=>p[2]<3).map(p=>tail(A[p[0]].b,B[p[1]].b)).filter(Boolean);out.swap=t.some(x=>t.includes(x.slice(x.length/2)+x.slice(0,x.length/2))&&x.slice(0,x.length/2)!=x.slice(x.length/2))?1:0;
  return out}
/* two forms of one word, letter by letter. A letter is taken with everything written on it (vowels, small letters, pause sign) and never cut from it; lam and the alif after it are one. Whether two words are one word is not judged here (twin/tell.js does, from root, lemma and the corpus).
   Answers {a:[[from,to]..], b:[..]}: places in the strings as they are written; null where so little is the same that the whole word is the difference */
const cl=s=>{const o=[];for(let i=0;i<s.length;i++){const ch=s[i],base=/[\u0621-\u063a\u0641-\u064a\u0671]/.test(ch)||ch=='\u0640'&&/^.[\u064b-\u0652]*\u0654/.test(s.slice(i));if(base&&!(o.length&&ch=='ا'&&/\u0640[\u064b-\u0652]*\u0654/.test(s.slice(...o.at(-1)))))o.push([i,i+1]);else if(o.length)o.at(-1)[1]=i+1}return o};
/* does a colour end where two letters are written into one another? In this font ج ح خ begin under the joined letter before them, a last ي ى ع غ runs back under it, and the arm of ك lies over ل. There no line can be drawn between the two, so the whole word is taken (measured: tools/test/letters-font.py) */
const knit=(s,C,F)=>C.some((c,i)=>{if(!i||F[i]==F[i-1]||/[اأإآٱدذرزوؤءةى]/.test(s[C[i-1][0]]))return!1;const z=s[c[0]];return/[جحخ]/.test(z)||i==C.length-1&&/[يىعغئ]/.test(z)||z=='ل'&&s[C[i-1][0]]=='ك'});
function letters(x,y){const P=cl(x),Q=cl(y),L=(s,c)=>s.slice(...c).replace(/[\u06e7]/g,'ي')[0].replace(/[أإآٱ]/g,'ا').replace('ى','ي').replace('\u0640','ء');
  const mk=(s,C,i)=>{let t=clean(s.slice(...C[i]));t=t.slice(1)+(/[أإ]/.test(s[C[i][0]])?'ء':'');if(s.slice(...C[i]).includes('\u06e6'))t+='ۦ';if(s.slice(...C[i]).includes('\u06e5'))t+='ۥ';/* doubled only because al- melts into it, or the word before does */if(!i||i==1&&/[وف]/.test(s[C[0][0]])||i&&L(s,C[i-1])=='ل'&&i>1&&L(s,C[i-2])=='ا')t=t.replace('\u0651','');return t};
  const n=P.length,m=Q.length,S=Array.from({length:n+1},()=>Array(m+1).fill(0));const sc=(i,j)=>{if(L(x,P[i])!=L(y,Q[j]))return-1;return 2+(mk(x,P,i)==mk(y,Q,j)?1:0)};
  for(let i=n-1;i>=0;i--)for(let j=m-1;j>=0;j--){const e=sc(i,j);S[i][j]=Math.max(S[i+1][j],S[i][j+1],e>0?e+S[i+1][j+1]:0)}
  const A=Array(n).fill(1),B=Array(m).fill(1),M=[];let i=0,j=0,same=0;while(i<n&&j<m){const e=sc(i,j);if(e>0&&S[i][j]==e+S[i+1][j+1]){let eq=e==3;/* the last vowel may only join it to the next word */if(!eq&&i==n-1&&j==m-1){const u=mk(x,P,i),v=mk(y,Q,j);eq=sameV(u,v)}if(eq){A[i]=B[j]=0;M.push([i,j]);same++}i++;j++}else if(S[i+1][j]>=S[i][j+1])i++;else j++}
  const lam=(s,C,F)=>{for(let i=1;i<C.length;i++)if(L(s,C[i])=='ا'&&L(s,C[i-1])=='ل'&&F[i]!=F[i-1]&&!(s[C[i][0]]=='\u0670'))F[i]=F[i-1]=1};/* what is lit on one side for the sake of its shape is lit on the other too */for(let z=0;z<2;z++){lam(x,P,A);lam(y,Q,B);for(const[u,v]of M)if(A[u]!=B[v])A[u]=B[v]=1}
  const R=(C,F)=>{const o=[];F.forEach((f,i)=>{if(!f)return;const q=o.at(-1);q&&q[1]==C[i][0]?q[1]=C[i][1]:o.push([...C[i]])});return o},a=R(P,A),b=R(Q,B);
  /* the font draws the name of Allah as one shape: only what is joined before it may stand apart */const G=(s,L)=>L.length&&/\u06e5\u06e4/.test(s)||/لله/.test(bare(s))&&(!/الله/.test(bare(s))||L.some(q=>q[1]>cl(s)[0][1]));if(G(x,a)||G(y,b))return null;if(knit(x,P,A)||knit(y,Q,B))return null;if(!a.length&&!b.length||same<2&&Math.min(n,m)>2||same<1||a.length>3||b.length>3||same/Math.min(n,m)<.4||same/Math.max(n,m)<.5&&(a.length>1||b.length>1))return null;return{a,b}}
/* where a whole group parts: after the same words, which word comes next in each of them. That is the place a memoriser takes the wrong road. ws = the words of the first, L = [[key, words, compared with the first]..].
   Answers [{u, n, V:[{w: the next word, ks: [keys, '' = the first], at: [which word it is there]}]}]. An ayah that does not have the word before that place, the very same word, is left out of it: nothing is guessed */
function slots(ws,L){const U=new Set;for(const[,,c]of L)for(const d of c.D)if(d[0]&&c.ma[d[0]-1]==1&&d[0]<ws.length)U.add(d[0]);const ky=w=>clean(w[0]).replace(V,''),o=[];
  for(const u of[...U].sort((a,b)=>a-b)){const G=new Map,put=(k,w,i)=>{const z=ky(w);G.has(z)||G.set(z,{w,ks:[],at:[]});G.get(z).ks.push(k);G.get(z).at.push(i)};put('',ws[u],u);let n=1;for(const[k,b,c]of L){if(!c.span||c.ma[u-1]!=1)continue;const w=b[c.to[u-1]+1];if(!w)continue;put(k,w,c.to[u-1]+1);n++}if(n>2&&G.size>1)o.push({u,n,V:[...G.values()]})}return o}
/* the same for the eye: places that stand in one phrase are one set, and each ayah gives its own words, from before the first place to where the phrase is whole. ws L as in slots, S = what slots answered, end(k,i) = where the phrase of word i ends in ayah k ('' the first), noun(k,i).
   Answers [{n, keys, lead:[u,v] words of the first that stand in all of them letter for letter, pre: text is left out before, cols, diff:[is there a difference in this column], rows:[{ks, s:{key:from}, w:[[column, word index from the start]..], pre, post}]}] */
function sets(ws,L,S,end,noun){const A=[['',ws,null],...L],B=new Map(A.map(z=>[z[0],z])),Z=[];for(const z of S){const q=Z.at(-1);if(q&&z.u-q.at(-1).u<=3&&z.u-q[0].u<=6)q.push(z);else Z.push([z])}
  return Z.map(Q=>{/* a last place where nearly everyone goes his own way is where the likeness ends, not a place to tell apart */while(Q.length>1&&Q.at(-1).n>3&&Q.at(-1).V.length>=Q.at(-1).n-1)Q.pop();const u0=Q[0].u,u1=Q.at(-1).u,K=[...new Set(Q.flatMap(z=>z.V.flatMap(v=>v.ks)))].sort((x,y)=>A.findIndex(z=>z[0]==x)-A.findIndex(z=>z[0]==y)),W=k=>B.get(k)[1],c=k=>B.get(k)[2],is=(k,i)=>!k?i<ws.length:c(k).ma[i]==1,to=(k,i)=>k?c(k).to[i]:i;
    const P={};for(const k of K){let i=u0-1;while(i<u1&&!is(k,i))i++;let j=u1;while(j>=i&&!is(k,j))j--;P[k]=[Math.max(0,to(k,i)-(i-u0)),Math.min(W(k).length-1,to(k,j)+(u1-j))]}
    /* before: what is the same in all, letter for letter, at most three words; if there is none, each has its own word */
    let n=0;while(n<3&&u0-n-1>=0&&K.every(k=>{const j=P[k][0]-n-1;return j>=0&&W(k)[j][0]==ws[u0-n-1][0]}))n++;const all=m=>K.every(k=>P[k][0]-m>0)||K.every(k=>P[k][0]==m);while(n&&!all(n))n--;const own=n?0:1;
    /* after: to the end of the phrase, so that a deed is seen with the one it is done to; or to the word where they meet again */
    let t=Math.min(3,...K.map(k=>Math.max(0,end(k,P[k][1])-1-P[k][1])));if(t<1&&!K.every(k=>noun(k,P[k][1])))t=1;let e=null;for(let i=u1+1;i<=u1+3&&i<ws.length&&!e;i++)if(K.every(k=>is(k,i)&&to(k,i)>P[k][1]&&to(k,i)-P[k][1]<=3))e=i;
    const R=K.map(k=>{const s=Math.max(0,P[k][0]-own),f=Math.min(W(k).length,Math.max(P[k][1]+t,e!=null&&(t||e==u1+1)?to(k,e):0)+1);return{k,s,f}});
    /* put in columns: a word stands under the one it answers */
    const T=new Map(),tk=w=>T.get(w)||(T.set(w,tok(w)),T.get(w)),C=[];R.forEach((r,x)=>{const w=W(r.k).slice(r.s,r.f);if(!x){w.forEach(z=>C.push([z]));r.c=w.map((_,i)=>i);return}
      const N=C.length,M=w.length,Y=C.map(q=>w.map(y=>Math.max(...q.filter(Boolean).map(z=>like(tk(z),tk(y))))||.3)),sc=(i,j)=>Y[i][j],D=Array.from({length:N+1},()=>Array(M+1).fill(0));for(let i=N-1;i>=0;i--)for(let j=M-1;j>=0;j--)D[i][j]=Math.max(D[i+1][j],D[i][j+1],sc(i,j)+D[i+1][j+1]);
      r.c=[];let i=0,j=0,at=0;while(j<M){if(i<N&&D[i][j]==sc(i,j)+D[i+1][j+1]){r.c.push(at);C[at][x]=w[j];i++;j++;at++}else if(i<N&&D[i][j]==D[i+1][j]){i++;at++}else{C.splice(at,0,[]);C[at][x]=w[j];R.slice(0,x).forEach(q=>q.c=q.c.map(v=>v>=at?v+1:v));r.c.push(at);at++;j++}}});
    const diff=C.map((_,x)=>{const z=R.map(r=>{const j=r.c.indexOf(x);return j<0?null:tk(W(r.k)[r.s+j])});return z.some(v=>!v||!z[0]||like(v,z[0])<3)}),G=new Map;
    for(const r of R){const pre=!n&&r.s>0,post=r.f<W(r.k).length,id=[pre,post,r.c,...W(r.k).slice(r.s,r.f).map(w=>w[0])].join('|');G.has(id)||G.set(id,{ks:[],s:{},w:r.c.map((v,j)=>[v,j]),pre,post});const g=G.get(id);g.ks.push(r.k);g.s[r.k]=r.s}
    return{n:K.length,keys:K,lead:[u0-n,u0],pre:n>0&&u0-n>0,cols:C.length,diff,rows:[...G.values()]}}).filter(z=>z.cols<9&&z.diff.some(Boolean)&&z.rows.length>1)}
/* in each column of a set where they part: which word is which. word(key,i) gives a word. Answers per column 0 (the same in all) or [{w, ks, f}], a word absent is w undefined. f is the colour: 0 the word most of them have, 1 the other, 2 and 3 the third and fourth, 4 the rest (and, where there are five or more, every word that one ayah alone has: a colour there would say nothing). The commonest first, then the order of the rows; an addition that few have is 1, not 0. Two columns that only change places keep each word's colour */
function forms(z,word){const O=[];z.diff.forEach((d,c)=>{if(!d)return O.push(0);const o=[];for(const r of z.rows){const q=r.w.find(y=>y[0]==c),k=r.ks[0],w=q&&word(k,r.s[k]+q[1]),i=q&&r.s[k]+q[1],g=o.find(y=>w?y.w&&like(tok(y.w),tok(w))==3:!y.w);if(g)g.ks.push(...r.ks);else o.push({w,ks:[...r.ks],k,i})}
    const P=o.filter(y=>y.w).map((y,i)=>[y,i]).sort((a,b)=>b[0].ks.length-a[0].ks.length||a[1]-b[1]).map(y=>y[0]),no=o.find(y=>!y.w),up=P.length==1&&no&&no.ks.length>P[0].ks.length?1:0;P.forEach((y,i)=>y.f=P.length>4&&y.ks.length<2?4:Math.min(4,i+up));if(no)no.f=-1;
    const t=O.find(q=>q&&q.length==o.length&&P.length>1&&!no&&q.every(a=>a.w&&o.some(b=>like(tok(a.w),tok(b.w))==3)));if(t)for(const y of o)y.f=t.find(a=>like(tok(a.w),tok(y.w))==3).f;O.push(o)});return O}
/* what may be said of a pair from the words alone */
const dens=c=>c.ma.reduce((t,x)=>t+(x==1||x==3||x==5?1:x==4?.5:0),0)/((c.span[1]-c.span[0]+c.span[3]-c.span[2])/2);
const kind=(c,n,m)=>!c.span?'':!c.D.length&&c.same==n&&n==m?'same':(c.swap||c.move)&&dens(c)>=.55?'order':!c.D.length?'part':c.D.length<=3&&c.span[1]-c.span[0]>=n*.7&&c.span[3]-c.span[2]>=m*.7?'near':'phrase';
g.TwinCore={same:(a,b)=>like(tok(a),tok(b))==3,compare,slots,sets,forms,letters,cl,kind,tok,bare,clean,like};if(typeof module!='undefined')module.exports=g.TwinCore})(typeof globalThis!='undefined'?globalThis:this);
