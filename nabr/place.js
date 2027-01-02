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
const STEP=[[.4,.24,.2,.35],[.4,.17,.3,.55],[.4,.11,.4,.7],[.36,.1,.4,.7],[.32,.09,.45,.75],[.4,.08,.6,1.15],[.34,.08,.75,1.5],[.28,.08,.8,1.8],[.28,.06,.6,2.3],[.24,.05,.7,9]];
/* clear of every stroke, at an even height; never nearer to the letter than a comfortable gap. taken = dots already standing [x,y,r] */
/* an alif that carries its hamza and vowel on top: the dot goes over them, not beside */
const TALL=[[.4,.14,.15,1.7],[.36,.09,.2,2],[.32,.08,.25,2.4]];
function put(G,x,top,foot,taken,tall){const X=x/K,Y0=top/K,B=foot/K;
 for(const[r,g,mx,lim]of tall?[...TALL,...STEP]:STEP){const lo=Y0-r-(r>.35?.2:.13),t0=Math.min(lo,B-2.55);let best=null,bc=lim;
  for(let i=-Math.round(mx/.05);i<=mx/.05+.01;i++)for(let y=t0-1.6;y<=lo+.6;y+=.05){const dx=i*.05,c=1.2*Math.max(0,B-4.35-y)+Math.abs(y-t0)*(y<t0?1.25:1)+1.7*Math.abs(dx);if(c>=bc)continue;
   if(y>lo+.001&&Math.abs(dx)<.45)continue;const a=(X+dx)*K,b=y*K;if(taken.some(q=>Math.hypot(a-q[0],b-q[1])<=(r+.15)*K+q[2]))continue;if(near(G,a,b,(r+g)*K)<(r+g-.02)*K)continue;best=[a,b,r*K];bc=c}
  if(best)return best}
 return null}
/* how far along its stroke a letter is marked, from the right edge (0) to the left (1): the middle of where the teacher marks it, by letter and by whether it is joined on its left */
const LEAN={"ل":0.57,"ب":0.39,"د":0.49,"ه":0.57,"ز":0.27,"خ":0.58,"ئ":0.32,"ع":0.5,"ك":0.67,"ت":0.52,"ر":0.25,"و":0.3,"م":0.4,"ف":0.56,"إ":0.4,"س":0.38,"ن":0.61,"أ":0.8,"ق":0.54,"ذ":0.67,"ظ":0.27,"ي":0.49,"ح":0.55,"ط":0.27,"ج":0.59,"ث":0.68,"ش":0.47,"ء":0.7,"ض":0.5,"ص":0.44,"غ":0.65,"ـ":0.5,"ؤ":0.41};
function at(p,w,off){const L=p.letters(w),i=p.letterAtOffset(w,off);const l=L[i?.index??i];if(!l)return null;const b=body(p,l)||l.box,k=l.text+(l===L.at(-1)?'.':''),f=LEAN[k]??LEAN[l.text]??.5;return{x:b.x1-(b.x1-b.x0)*f,y:b.y0,b,l}}
/* D = [[word index, offset, colour]] -> the same with x, y, r */
function spots(p,D){p.nG??=ink(p);p.nF??=feet(p);const A=D.map(d=>({d,a:at(p,d[0],d[1])})).filter(o=>o.a).sort((a,b)=>p.words[a.d[0]].line-p.words[b.d[0]].line||b.a.x-a.a.x),done=[],o=[];
 for(const{d,a}of A){const q=put(p.nG,a.x,a.y,p.nF[p.words[d[0]].line],done,'أا'.includes(a.l.text));const s=q||[a.x,a.y-3,1.6];done.push(s);o.push({w:d[0],at:d[1],c:d[2],x:s[0],y:s[1],r:s[2],forced:!q,px:a.x})}return o}
window.Nabr={spots,at,ink,near,body,K};
}
