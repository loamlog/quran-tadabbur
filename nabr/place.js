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
/* the letter without its vowels: its box, and the middle of its stroke */
function body(p,l){const t=p.table,s=p.pts;let x0=1e9,x1=-1e9,y0=1e9,y1=-1e9;for(const m of l.members){if(!m.isBody)continue;let k=t[m.path*8+2];for(let o=t[m.path*8],e=o+t[m.path*8+1];o<e;o++){const q=p.ops[o];for(let j=0;j<N[q];j+=2){const x=s[k+j],y=s[k+j+1];x0=Math.min(x0,x);x1=Math.max(x1,x);y0=Math.min(y0,y);y1=Math.max(y1,y)}k+=N[q]}}return x1<x0?null:{x0,x1,y0,y1}}
/* owner, 2 Jan 2027: every dot is of one size; it stands over the middle of its letter's own vowel, or, where the vowel is below, over the letter itself; close above, never pushed high by a sign of pausing or a maddah beside it, and it covers nothing.
   x,top = where it belongs: the middle and the highest point of what it stands over. own = true when that is a vowel, which it may not sink beside */
const SIZE=2.46,RISE=15;                                              /* RISE: how far above the line of writing a dot stands when its letter has no vowel above it: level with its neighbours (owner, 2 Jan 2027) */
/* per line: where the writing stands (the middle foot of its letters), and how far down the line above reaches in each unit of width; a dot stays on its own side of that */
function rows(p){const B={},R={};for(const w of p.words){const L=p.letters(w.index);R[w.line]??=new Float32Array(400).fill(-1e9);L.slice(0,-1).forEach(l=>{const b=body(p,l);if(b)(B[w.line]??=[]).push(b.y1)})}
 const nos=Object.keys(R).map(Number),n=p.N0??p.nPaths,cell=[];
 for(let i=0;i<n;i++){const k=p.pathWord(i);if(k<0)continue;const l=p.words[k].line+1;if(!R[l])continue;for(const q of ink({table:p.table.subarray(i*8,i*8+8),pts:p.pts,ops:p.ops,N0:1,pathWord:()=>1}).values())for(let c=0;c<q.length;c+=2)for(let x=Math.floor(q[c]-1.5);x<=q[c]+1.5;x++)if(x>=0&&x<400&&R[l][x]<q[c+1])R[l][x]=q[c+1]}
 const o={};for(const l of nos){const b=(B[l]||[]).sort((a,b)=>a-b);o[l]={base:b[b.length>>1],roof:R[l]}}return o}
function put(G,x,top,own,taken,row){const r=SIZE,low=top-r,goal=own?low-1.4:Math.min(low-2.8,(row.base??low)-RISE);
 for(const roof of[true,false])for(const[g,gap,mx,up]of[[1,1.4,1.2,2.5],[.7,.9,2.2,4],[.45,.6,3.2,6],[.25,.4,4.4,8],[.12,.3,6,11],[.04,.1,7,11]]){let best=null,bc=1e9;const y0=low-gap;
  for(let i=-Math.round(mx/.25);i<=mx/.25+.01;i++){const a=x+i*.25,lid=row.roof[Math.round(a)]??-1e9;for(let y=y0;y>=Math.min(y0,goal)-up;y-=.25){if(roof&&y<lid)break;const c=Math.abs(goal-y)*(y>goal?.6:1)+1.9*Math.abs(a-x);if(c>=bc)continue;if(taken.some(q=>Math.hypot(a-q[0],y-q[1])<=r*2+.5)||near(G,a,y,r+g)<r+Math.max(.02,g-.05))continue;best=[a,y,r];bc=c}}
  if(best)return best}
 return null}
/* how far along its stroke a letter is marked, from the right edge (0) to the left (1): the middle of where the teacher marks it, by letter and by whether it is joined on its left */
const LEAN={"ل":0.57,"ب":0.39,"د":0.49,"ه":0.57,"ز":0.27,"خ":0.58,"ئ":0.32,"ع":0.5,"ك":0.67,"ت":0.52,"ر":0.25,"و":0.3,"م":0.4,"ف":0.56,"إ":0.4,"س":0.38,"ن":0.61,"أ":0.8,"ق":0.54,"ذ":0.67,"ظ":0.27,"ي":0.49,"ح":0.55,"ط":0.27,"ج":0.59,"ث":0.68,"ش":0.47,"ء":0.7,"ض":0.5,"ص":0.44,"غ":0.65,"ـ":0.5,"ؤ":0.41};
function at(p,w,off){const L=p.letters(w),i=p.letterAtOffset(w,off);const l=L[i?.index??i];if(!l)return null;const b=body(p,l)||l.box,k=l.text+(l===L.at(-1)?'.':''),f=LEAN[k]??LEAN[l.text]??.5,mid=(b.y0+b.y1)/2;let x=b.x1-(b.x1-b.x0)*f,top=b.y0,own=false;
 const M=l.members.filter(m=>!m.isBody).map(m=>({n:m.markName,q:box1(p,m.path)})).filter(o=>o.q),cx=q=>(q.x0+q.x1)/2,V=M.filter(o=>/fath|damm|kasr|shadd|sukun|tanw/i.test(o.n)&&cx(o.q)>b.x0-7&&cx(o.q)<b.x1+7),A=V.filter(o=>(o.q.y0+o.q.y1)/2<mid),U=V.filter(o=>(o.q.y0+o.q.y1)/2>=mid);
 if(A.length){const t=A.reduce((a,o)=>o.q.y0<a.q.y0?o:a);x=cx(t.q);top=t.q.y0;own=true}
 else{/* nothing above it but its own dots: over the letter, drawn a little to the vowel below */for(const o of M)if(o.q.y0<top&&/dot|hamza/i.test(o.n)&&cx(o.q)>b.x0-2&&cx(o.q)<b.x1+2)top=o.q.y0;const h=l.text=='ئ'&&M.find(o=>/hamza/i.test(o.n)&&o.q.y0>mid);if(h)x=cx(h.q);else if(U.length){const u=cx(U[0].q);x=Math.max(b.x0,Math.min(b.x1,x+(u-x)*.35))}}
 return{x,y:b.y0,top,own,b,l}}
function box1(p,i){const t=p.table,s=p.pts;let k=t[i*8+2],x0=1e9,x1=-1e9,y0=1e9,y1=-1e9;for(let o=t[i*8],e=o+t[i*8+1];o<e;o++){const q=p.ops[o];for(let j=0;j<N[q];j+=2){x0=Math.min(x0,s[k+j]);x1=Math.max(x1,s[k+j]);y0=Math.min(y0,s[k+j+1]);y1=Math.max(y1,s[k+j+1])}k+=N[q]}return x1<x0?null:{x0,x1,y0,y1}}
/* D = [[word index, offset, colour]] -> the same with x, y, r */
function spots(p,D){p.nG??=ink(p);p.nR??=rows(p);const A=D.map(d=>({d,a:at(p,d[0],d[1])})).filter(o=>o.a).sort((a,b)=>p.words[a.d[0]].line-p.words[b.d[0]].line||b.a.x-a.a.x),done=[],o=[];
 for(const{d,a}of A){const q=put(p.nG,a.x,a.top,a.own,done,p.nR[p.words[d[0]].line]),s=q||[a.x,a.top-SIZE-.5,SIZE];done.push(s);o.push({w:d[0],at:d[1],c:d[2],x:s[0],y:s[1],r:s[2],forced:!q,px:a.x,top:a.top,own:a.own})}return o}
window.Nabr={spots,at,ink,near,body,K};
}
