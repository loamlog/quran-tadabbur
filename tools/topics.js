/* The division by story, out of the owner's own app (loamlog/juz-amma-tracker-plus, _DEFAULT_GROUPS): node tools/topics.js <clone>/index.html -> data/topics.json, and her Thai names of the surahs into data/meta.json (sur[i][1]; the name used before stays as sur[i][4], so that it is still found). Her titles and limits are copied, never written or mended here.
   g = her topics as they stand {surah:[[title,from,to,[the same again]]]}; a run of ayat that is in none of them stands in its place with an empty title.
   u = [first ayah, colour 0-9]: the smallest topic each ayah is in, so that every ayah has one and only one; where two overlap (21:8) the earlier keeps it for now, which decides nothing: docs/topics-check.md. The colour is that of the big topic, in turn, as in her app.
   t = first ayah of each part: a rule of this app, nobody's scholarship: a unit longer than about a third of a page (43 words) is cut at ends of ayat, never across two units. Then run python3 tools/parts_apply.py, which puts back the changes the owner approved. */
const fs=require('fs'),vm=require('vm'),R=__dirname+'/../',s=fs.readFileSync(process.argv[2],'utf8');
const cut=(a,o)=>{let i=s.indexOf(a);i=s.indexOf(o,i);let d=0,q='',j=i;for(;;j++){const c=s[j];if(q){if(c=='\\')j++;else if(c==q)q='';continue}if(c=="'"||c=='"'||c=='`'){q=c;continue}if(c=='/'&&s[j+1]=='/'){j=s.indexOf('\n',j);continue}if('{['.includes(c))d++;if('}]'.includes(c)&&!--d)break}return vm.runInNewContext('('+s.slice(i,j+1)+')')};
const G=cut('const _DEFAULT_GROUPS=','{'),M=JSON.parse(fs.readFileSync(R+'data/meta.json')),A=[],ix={};
for(let i=0;i<31;i++){const q=JSON.parse(fs.readFileSync(R+`data/q${i}.json`));for(const p of Object.keys(q).map(Number).sort((a,b)=>a-b))for(const a of q[p]){ix[a.k]=A.length;A.push([a.k,a.w.length,p])}}
const need=(c,w)=>{if(!c){console.error('STOP: '+w);process.exit(1)}};need(A.length==6236,'ayat '+A.length);
const g={},u=[],notes=[];let big=0,sub=0;
const copy=(L,lo,hi)=>L.map(x=>{need(x.title.trim()&&x.f>=lo&&x.to<=hi&&x.f<=x.to,'limits '+x.title);return[x.title.trim(),x.f,x.to,copy(x.subs||[],x.f,x.to)]});
for(let k=1;k<=114;k++){const n=M.sur[k-1][2];need(G[k]?.length,'surah '+k);const L=copy(G[k],1,n),o=[];let e=0;
 L.forEach((x,i)=>{if(x[1]>e+1){o.push(['',e+1,x[1]-1,[]]);notes.push(`${k}:${e+1}-${x[1]-1} in no topic`)}if(x[1]<=e)notes.push(`${k}:${x[1]}-${e} in two topics`);o.push(x);e=Math.max(e,x[2])});if(e<n){o.push(['',e+1,n,[]]);notes.push(`${k}:${e+1}-${n} in no topic`)}
 g[k]=o;let last;for(let a=1;a<=n;a++){const at=(L,d)=>{const x=L.find(x=>x[1]<=a&&x[2]>=a);return x?at(x[3],x):d},b=o.findIndex(x=>x[1]<=a&&x[2]>=a),x=at(o,null);if(x!=last){u.push([k+":"+a,b%10]);last=x}}
 const c=L=>L.forEach(x=>{sub++;c(x[3])});big+=L.length;L.forEach(x=>c(x[3]))}
const nm={};for(const a of['const SURAHS=','const ALL_SURAHS ='])cut(a,'[').forEach(x=>nm[x.n]=x.name.trim());
M.sur.forEach((z,i)=>{const x=nm[i+1];need(x&&!/[\u0600-\u06ff]/.test(x),'name '+(i+1));if(z[1]!=x){z[4]??=z[1];z[1]=x}});fs.writeFileSync(R+'data/meta.json',JSON.stringify(M));
const S=[...u.map(x=>ix[x[0]]),6236],W=43,t=[];need(S.every((x,i)=>!i||x>S[i-1]),'order');
for(let q=0;q<S.length-1;q++){const a=S[q],b=S[q+1],B={[a]:[0,a]};for(let j=a+1;j<=b;j++){let n=0;for(let i=j-1;i>=a;i--){n+=A[i][1];const c=B[i][0]+(n-W)**2+(A[i][2]!=A[j-1][2]?500:0);if(!B[j]||c<B[j][0])B[j]=[c,i]}}const c=[];for(let j=b;j!=a;)c.unshift(j=B[j][1]);t.push(...c.map(i=>A[i][0]))}
fs.writeFileSync(R+'data/topics.json',JSON.stringify({src:'loamlog/juz-amma-tracker-plus _DEFAULT_GROUPS',g,u,t}));
const w=t.map((k,i)=>{let n=0;for(let j=ix[k];j<(t[i+1]?ix[t[i+1]]:6236);j++)n+=A[j][1];return n}).sort((a,b)=>a-b);console.log({big,sub,units:u.length,parts:t.length,median:w[w.length>>1],max:w.at(-1),notes});
