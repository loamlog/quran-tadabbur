/* Where a dot stands on the drawn page: over its letter, at an even height, clear of every stroke. The same file serves the app and tools/check.mjs.
   All numbers are in units of the page (the text is 328 wide, a line 41.8 high). Nothing here changes the page. */
{
const K=6.15,N=[2,2,4,6,0],T=6;                                        /* T = a cell of the grid of ink points */
/* every outline of the page as points no more than 1.1 apart */
function ink(p){const G=new Map(),t=p.table,s=p.pts,put=(x,y)=>{const k=(x/T|0)*4096+(y/T|0);const q=G.get(k);q?q.push(x,y):G.set(k,[x,y])};
 const n=p.N0??p.nPaths,bas=(p.decorations||[]).filter(d=>d.decoration==2);for(let i=0;i<n;i++){if(p.pathWord(i)<0&&!bas.some(d=>i>=d.firstPath&&i<d.firstPath+(d.nPaths||1)))continue;let k=t[i*8+2],x=0,y=0,X=0,Y=0;
  for(let o=t[i*8],e=o+t[i*8+1];o<e;o++){const q=p.ops[o],v=k;k+=N[q];
   if(q==0){x=X=s[v];y=Y=s[v+1];put(x,y);continue}
   const line=(a,b)=>{const m=Math.max(1,Math.ceil(Math.hypot(a-x,b-y)/1.1));for(let j=1;j<=m;j++)put(x+(a-x)*j/m,y+(b-y)*j/m);x=a;y=b};
   if(q==1)line(s[v],s[v+1]);else if(q==4)line(X,Y);
   else{const a=q==2,x0=x,y0=y,x1=s[v],y1=s[v+1],x2=s[v+2],y2=s[v+3],x3=a?x2:s[v+4],y3=a?y2:s[v+5],m=Math.max(2,Math.ceil((Math.hypot(x1-x0,y1-y0)+Math.hypot(x2-x1,y2-y1)+(a?0:Math.hypot(x3-x2,y3-y2)))/1.1));
    for(let j=1;j<=m;j++){const u=j/m,w=1-u;a?put(w*w*x0+2*w*u*x1+u*u*x2,w*w*y0+2*w*u*y1+u*u*y2):put(w*w*w*x0+3*w*w*u*x1+3*w*u*u*x2+u*u*u*x3,w*w*w*y0+3*w*w*u*y1+3*w*u*u*y2+u*u*u*y3)}x=x3;y=y3}}}
 for(const m of p.ayahMarks?.()||[])for(let a=0;a<6.3;a+=.13)for(const r of[1,.8])put(m.cx+Math.cos(a)*m.r*r,m.cy+Math.sin(a)*m.r*r);
 return G}
const near=(G,x,y,max)=>{let b=max*max;const i=x/T|0,j=y/T|0,r=Math.ceil(max/T);for(let a=i-r;a<=i+r;a++)for(let c=j-r;c<=j+r;c++){const q=G.get(a*4096+c);if(q)for(let k=0;k<q.length;k+=2){const d=(q[k]-x)**2+(q[k+1]-y)**2;if(d<b)b=d}}return Math.sqrt(b)};
/* the line the letters stand on: the feet of its alifs, dals and ras' neighbours agree; the middle one is taken */
function feet(p){const L=new Map;for(const w of p.words)for(const l of p.letters(w.index)){if(!'اأإدذبتثنيئفقسشكلهةمٱ'.includes(l.text)||!l.hasInk)continue;const b=body(p,l);if(b&&'اأدذٱل'.includes(l.text))(L.get(w.line)||L.set(w.line,[]).get(w.line)).push(b.y1)}
 const o={};for(const w of p.words)if(!(w.line in o)){const a=(L.get(w.line)||[]).sort((x,y)=>x-y),l=p.lines.find(l=>l.lineNumber==w.line);o[w.line]=a.length>2?a[a.length*.45|0]:(l?.centre??(w.y0+w.y1)/2)+5}return o}
/* the letter without its vowels: its box, and the middle of its stroke */
function body(p,l){const t=p.table,s=p.pts;let x0=1e9,x1=-1e9,y0=1e9,y1=-1e9;for(const m of l.members){if(!m.isBody)continue;let k=t[m.path*8+2];for(let o=t[m.path*8],e=o+t[m.path*8+1];o<e;o++){const q=p.ops[o];for(let j=0;j<N[q];j+=2){const x=s[k+j],y=s[k+j+1];x0=Math.min(x0,x);x1=Math.max(x1,x);y0=Math.min(y0,y);y1=Math.max(y1,y)}k+=N[q]}}return x1<x0?null:{x0,x1,y0,y1}}
/* owner, 2 Jan 2027: the dot stands over the vowel, never between the vowel and its letter and never beside it. So nothing of the word may lie above the dot in its own column.
   Tried in this order: the full size straight above, then a little to the side, then smaller where the line above comes down low. [r, gap, side, how much further up] */
const STEP=[[.4,.2,.12,.5],[.4,.14,.3,.8],[.4,.09,.45,1],[.36,.08,.45,1.1],[.32,.07,.5,1.2],[.28,.06,.55,1.3],[.25,.05,.7,1.5],[.22,.04,.8,1.8]];
/* col(x0,x1) = the highest ink of the word between two places */
function put(G,x,top,foot,taken,col){const X=x/K,B=foot/K;
 for(const[r,g,mx,lim]of STEP){let best=null,bc=1e9;
  for(let i=-Math.round(mx/.05);i<=mx/.05+.01;i++){const dx=i*.05,a=(X+dx)*K,t=Math.min(top,col(a-r*K*.8,a+r*K*.8))/K,lo=t-r-g,want=Math.min(lo,B-2.55);
   for(let y=want;y>=lo-lim-.001&&y>=want-lim;y-=.05){const b=y*K,c=Math.abs(y-want)+1.5*Math.abs(dx);if(c>=bc)break;if(taken.some(q=>Math.hypot(a-q[0],b-q[1])<=(r+.1)*K+q[2]))continue;if(near(G,a,b,(r+g)*K)<(r+g-.02)*K)continue;best=[a,b,r*K];bc=c;break}}
  if(best)return best}
 return null}
/* how far along its stroke a letter is marked, from the right edge (0) to the left (1): the middle of where the teacher marks it, by letter and by whether it is joined on its left */
const LEAN={"ل":0.57,"ب":0.39,"د":0.49,"ه":0.57,"ز":0.27,"خ":0.58,"ئ":0.32,"ع":0.5,"ك":0.67,"ت":0.52,"ر":0.25,"و":0.3,"م":0.4,"ف":0.56,"إ":0.4,"س":0.38,"ن":0.61,"أ":0.8,"ق":0.54,"ذ":0.67,"ظ":0.27,"ي":0.49,"ح":0.55,"ط":0.27,"ج":0.59,"ث":0.68,"ش":0.47,"ء":0.7,"ض":0.5,"ص":0.44,"غ":0.65,"ـ":0.5,"ؤ":0.41};
function at(p,w,off){const L=p.letters(w),i=p.letterAtOffset(w,off);const l=L[i?.index??i];if(!l)return null;const b=body(p,l)||l.box,k=l.text+(l===L.at(-1)?'.':''),f=LEAN[k]??LEAN[l.text]??.5;
 /* its own signs above it: the vowel, the doubling, the sukun */const mid=(b.y0+b.y1)/2,S=l.members.filter(m=>!m.isBody).map(m=>box1(p,m.path)).filter(q=>q&&(q.y0+q.y1)/2<mid&&q.y0<b.y0+4),x=b.x1-(b.x1-b.x0)*f;let top=b.y0,vx=null;for(const q of S)if(q.y0<top){top=q.y0;vx=(q.x0+q.x1)/2}
 return{x:vx==null?x:vx+Math.max(-3,Math.min(3,(x-vx)*.35)),y:b.y0,top,b,l}}
function box1(p,i){const t=p.table,s=p.pts;let k=t[i*8+2],x0=1e9,x1=-1e9,y0=1e9,y1=-1e9;for(let o=t[i*8],e=o+t[i*8+1];o<e;o++){const q=p.ops[o];for(let j=0;j<N[q];j+=2){x0=Math.min(x0,s[k+j]);x1=Math.max(x1,s[k+j]);y0=Math.min(y0,s[k+j+1]);y1=Math.max(y1,s[k+j+1])}k+=N[q]}return x1<x0?null:{x0,x1,y0,y1}}
/* the outline of a word as points, for its highest ink in a column */
function pts(p,w){const W=p.words[w];if(W.P)return W.P;const t=p.table,s=p.pts,o=[];for(let i=W.firstPath;i<W.firstPath+W.nPaths;i++){let k=t[i*8+2],X=0,Y=0;for(let a=t[i*8],e=a+t[i*8+1];a<e;a++){const n=N[p.ops[a]];if(n){const x=s[k+n-2],y=s[k+n-1];o.push(x,y);if(p.ops[a])for(let u=.25;u<1;u+=.25)o.push(X+(x-X)*u,Y+(y-Y)*u);X=x;Y=y}k+=n}}return W.P=o}
/* D = [[word index, offset, colour]] -> the same with x, y, r */
function spots(p,D){p.nG??=ink(p);p.nF??=feet(p);const A=D.map(d=>({d,a:at(p,d[0],d[1])})).filter(o=>o.a).sort((a,b)=>p.words[a.d[0]].line-p.words[b.d[0]].line||b.a.x-a.a.x),done=[],o=[];
 for(const{d,a}of A){const P=pts(p,d[0]),col=(x0,x1)=>{let y=1e9;for(let i=0;i<P.length;i+=2)if(P[i]>=x0&&P[i]<=x1&&P[i+1]<y)y=P[i+1];return y};const q=put(p.nG,a.x,a.top,p.nF[p.words[d[0]].line],done,col),s=q||[a.x,a.top-2.2,1.4];done.push(s);o.push({w:d[0],at:d[1],c:d[2],x:s[0],y:s[1],r:s[2],forced:!q,px:a.x,top:a.top})}return o}
window.Nabr={spots,at,ink,near,body,K};
}
