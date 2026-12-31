/* ---- ornament, all drawn from numbers: scrolling stems (rinceau), layered roses, lotus palmettes ---- */
const C={bg:'#c59598',bg2:'#b98488',cr:'#fdf3e8',iv:'#fbf7ee',gd:'#b2935c',gl:'#dcc597',rs:'#a3525f',rm:'#d08d95',rl:'#f3d3cf',sg:'#8fa184',sl:'#c3cdb2'};
const n=x=>+x.toFixed(1),PI=Math.PI;
/* a stem that thins as it goes */
function stem(f,w0,w1,c=C.cr,N=36){const P=[],Q=[];for(let i=0;i<=N;i++){const t=i/N,[x,y]=f(t),[a,b]=f(Math.min(1,t+.004)),[d,e]=f(Math.max(0,t-.004)),l=Math.hypot(a-d,b-e)||1,w=(w0+(w1-w0)*t)/2,u=-(b-e)/l*w,v=(a-d)/l*w;P.push(n(x+u)+' '+n(y+v));Q.unshift(n(x-u)+' '+n(y-v))}return`<path d="M${P.join('L')}L${Q.join('L')}Z" fill="${c}"/>`}
const arc=(x,y,r0,r1,a0,a1)=>t=>{const a=a0+(a1-a0)*t,r=r0+(r1-r0)*t;return[x+r*Math.cos(a),y+r*Math.sin(a)]};
const T=(x,y,a,s,g,fy=1)=>`<g transform="translate(${n(x)} ${n(y)}) rotate(${n(a)}) scale(${n(s*100)/100} ${n(s*100*fy)/100})">${g}</g>`;
/* half-palmette leaf (points along +x, 40 long) */
const RUMI=(f=C.cr,v=C.bg2)=>`<path d="M0 0C3 -11 14 -18 27 -15C35 -13 40 -7 42 1C36 -5 29 -5 25 0C21 6 12 9 0 0Z" fill="${f}"/><path d="M5 -2C11 -9 19 -11 28 -9" fill="none" stroke="${v}" stroke-width="1.3" stroke-linecap="round"/>`;
const LEAF=(f=C.sl,v=C.sg)=>`<path d="M0 0C8 -10 23 -11 36 0C23 11 8 10 0 0Z" fill="${f}"/><path d="M4 0H29M11 0l5 -4.5M11 0l5 4.5M18 0l5 -3.6M18 0l5 3.6" fill="none" stroke="${v}" stroke-width="1.2" stroke-linecap="round"/>`;
/* rose seen from above, radius 30 */
const ROSE=(()=>{let s='';const pet=(k,r,w,h,f,st,o)=>{for(let i=0;i<k;i++)s+=`<path transform="rotate(${n(i*360/k+o)})" d="M0 0C${-w} ${-r*.45} ${-w} ${-r} ${-w*.42} ${-r-h*.2}Q0 ${-r+h*.55} ${w*.42} ${-r-h*.2}C${w} ${-r} ${w} ${-r*.45} 0 0Z" fill="${f}" stroke="${st}" stroke-width="1.1" stroke-linejoin="round"/>`};
 pet(5,29,19,5,C.rl,C.rm,0);pet(5,21,14,4,'#e6aeb0',C.rs,36);pet(5,13.5,9,3,C.rm,C.rs,0);s+=`<circle r="4.6" fill="${C.gl}" stroke="${C.rs}" stroke-width="1"/><circle r="1.6" fill="${C.rs}"/>`;return s})();
/* lotus, opens along -y, about 34 high */
const LOTUS=(()=>{const p=(a,l,w,f)=>`<path transform="rotate(${a})" d="M0 4C${-w} ${-l*.3} ${-w} ${-l*.68} 0 ${-l}C${w} ${-l*.68} ${w} ${-l*.3} 0 4Z" fill="${f}" stroke="${C.rs}" stroke-width="1.1" stroke-linejoin="round"/>`;
 return p(-74,25,8,C.rl)+p(74,25,8,C.rl)+p(-46,30,10,C.rl)+p(46,30,10,C.rl)+p(-22,33,10,'#ecbfbf')+p(22,33,10,'#ecbfbf')+p(0,36,10,C.rm)+p(0,20,5,C.rl)+`<path d="M-11 4Q0 -5 11 4Q0 13 -11 4Z" fill="${C.sl}" stroke="${C.sg}" stroke-width="1"/>`})();
const S={ros:ROSE,lot:LOTUS,rum:RUMI(),lef:LEAF()};
const U=(id,x,y,a=0,s=1,fy=1)=>T(x,y,a,s,`<use href="#o-${id}"/>`,fy);
/* one run of scrolls from x=0: the stem goes over one ring and under the next; each ring curls in to a flower */
function run(k,R,first=-1){let s='',f='';for(let i=0;i<k;i++){const x=(2*i+1)*R,d=i%2?-first:first,q=d<0?1:-1; /* d<0: over the top */
  const e=q>0?[PI,2*PI]:[PI,0];s+=stem(arc(x,0,R,R,e[0],e[1]),R*.085,R*.085);
  s+=stem(arc(x,0,R,R*.5,q>0?0:0,q*PI*1.42),R*.085,R*.03);
  const L=R/62,at=(r,a)=>[x+r*Math.cos(a),q*r*Math.sin(a)];
  let p=at(R*.93,PI*.2);f+=U('rum',p[0],p[1],q*(PI*.2*57.3+62),.78*L,q);
  p=at(R*.8,PI*.56);f+=U('lef',p[0],p[1],q*(PI*.56*57.3+38),.72*L);
  p=at(R*.68,PI*.98);f+=U('rum',p[0],p[1],q*(PI*.98*57.3+45),.62*L,-q);
  p=at(R*1.0,-PI*.3);f+=U('lef',p[0],p[1],q*(-PI*.3*57.3-148),.6*L);p=at(R*1.0,-PI*.7);f+=U('lef',p[0],p[1],q*(-PI*.7*57.3+125),.6*L);
  f+=i%2?U('lot',x,11*L,0,.98*L):U('ros',x,0,i*17,1.02*L);
  /* the empty corner on the far side of each join */
  if(i<k-1){f+=U('rum',x+R,q*R*.5,q*62,.62*L,q)+U('rum',x+R,q*R*.5,q*118,.62*L,-q);f+=`<circle cx="${n(x+R)}" cy="${n(q*R*.46)}" r="${n(3.4*L)}" fill="${C.gl}"/>`}}
 return s+f}
const pearls=(x0,x1,y,st=13)=>{const k=Math.round((x1-x0)/st);let s='';for(let i=0;i<=k;i++)s+=`<circle cx="${n(x0+(x1-x0)*i/k)}" cy="${y}" r="2.1"/>`;return`<g fill="${C.gl}">${s}</g>`};
/* lobed cartouche, half-width w (to the tip), half-height h */
const cart=(w,h)=>{const q=(a,b)=>n(a)+' '+n(b),side=(m,v)=>[[w,0],[w-14,-3*v,w-20,-h*.2*v,w-24,-h*.34*v],[w-40,-h*.3*v,w-58,-h*.46*v,w-54,-h*.68*v],[w-72,-h*.66*v,w-90,-h*.8*v,w-92,-h*v]];
 const R=side(1,1),B=side(1,-1),f=(p,m)=>p.map((z,i)=>i%2?n(z):n(z*m)).join(' ');
 const back=(L,m)=>{const P=L;return`C${q(P[3][2]*m,P[3][3])} ${q(P[3][0]*m,P[3][1])} ${q(P[2][4]*m,P[2][5])}C${q(P[2][2]*m,P[2][3])} ${q(P[2][0]*m,P[2][1])} ${q(P[1][4]*m,P[1][5])}C${q(P[1][2]*m,P[1][3])} ${q(P[1][0]*m,P[1][1])} ${q(P[0][0]*m,0)}`};
 return`M${q(w,0)}C${f(R[1],1)}C${f(R[2],1)}C${f(R[3],1)}H${n(-w+92)}${back(R,-1)}C${f(B[1],-1)}C${f(B[2],-1)}C${f(B[3],-1)}H${n(w-92)}${back(B,1)}Z`};
/* surah heading, 1620 x 172 */
const BANNER=(()=>{const W=808,H=78,sd=(()=>{let s='';const c=640;
  s+=`<circle cx="${c}" r="57" fill="${C.bg2}" stroke="${C.gl}" stroke-width="2.2"/>`+U('ros',c,0,0,1.62);
  s+=`<g transform="translate(${c+57})">${run(1,49)}</g><g transform="translate(${c-57}) scale(-1 1)">${run(1,49)}</g>`;
  for(const v of[-1,1]){s+=stem(t=>[507-112*t,v*(43+24*Math.sin(t*PI/2))],4,1.4)+U('lef',470,v*56,v>0?208:152,.62)+U('rum',442,v*63,v>0?176:184,.72,v>0?-1:1)+U('lef',486,v*58,v*24,.5)+U('rum',782,v*48,v*62,.6,v)+U('rum',c+57,v*20,v*66,.8,v)+U('rum',c-57,v*20,180-v*66,.8,-v)}
  return s})();
 return`<rect x="${-W}" y="${-H}" width="${2*W}" height="${2*H}" rx="9" fill="${C.bg}"/>${sd}<g transform="scale(-1 1)">${sd}</g>`+
 `<path d="${cart(474,68)}" fill="${C.iv}" stroke="${C.gd}" stroke-width="3.4"/><path d="${cart(459,60)}" fill="none" stroke="${C.gl}" stroke-width="1.6"/>`+
 `<rect x="${-W}" y="${-H}" width="${2*W}" height="${2*H}" rx="9" fill="none" stroke="${C.gd}" stroke-width="4"/><rect x="${-W+8}" y="${-H+8}" width="${2*W-16}" height="${2*H-16}" rx="5" fill="none" stroke="${C.gl}" stroke-width="1.6"/>`})();
/* the opening pages: W x H outside, band b */
function FRAME(W,H,b,p1){const R=b*.415,x=W/2,y=H/2,h=b/2;let s='';
 const side=(len,big)=>{const k=Math.floor((len/2-R*1.25)/(2*R)),sc=(len/2-R*1.25)/(2*R*k);const h=`<g transform="translate(${n(R*1.25)}) scale(${sc.toFixed(3)} 1)">${run(k,R)}</g>`;
  return h+`<g transform="scale(-1 1)">${h}</g>`+`<circle r="${n(R*1.12)}" fill="${C.bg2}" stroke="${C.gl}" stroke-width="2.4"/>`+U('ros',0,0,0,R/62*1.75)};
 const Lx=W-2*b,Ly=H-2*b;
 s+=`<rect width="${W}" height="${H}" rx="6" fill="${C.bg}"/>`;
 s+=`<g transform="translate(${x} ${h})">${side(Lx)}</g><g transform="translate(${x} ${H-h}) rotate(180)">${side(Lx)}</g><g transform="translate(${h} ${y}) rotate(-90)">${side(Ly)}</g><g transform="translate(${W-h} ${y}) rotate(90)">${side(Ly)}</g>`;
 for(const[i,j]of[[0,0],[1,0],[0,1],[1,1]]){const u=i*(W-b),v=j*(H-b);s+=`<rect x="${u}" y="${v}" width="${b}" height="${b}" fill="${C.cr}" stroke="${C.gd}" stroke-width="3"/><rect x="${u+9}" y="${v+9}" width="${b-18}" height="${b-18}" fill="none" stroke="${C.gl}" stroke-width="1.6"/>`;
  for(let a=0;a<4;a++)s+=U('lef',u+h,v+h,45+a*90,b/150*1.7)+U('rum',u+h+Math.cos(a*PI/2)*24*b/150,v+h+Math.sin(a*PI/2)*24*b/150,a*90,b/150*.0+.01);s+=U('ros',u+h,v+h,0,b/150*1.42)}
 /* rules */
 const rc=(d,w,c,f='none')=>`<rect x="${d}" y="${d}" width="${W-2*d}" height="${H-2*d}" rx="4" fill="${f}" stroke="${c}" stroke-width="${w}"/>`;
 s+=rc(0,4.5,C.gd)+rc(b,5,C.gd,C.iv)+rc(b+10,1.8,C.gl)+`<g>${pearls(b+10,W-b-10,b+19)}${pearls(b+10,W-b-10,H-b-19)}<g transform="rotate(90)">${pearls(b+19,H-b-19,-b-19)}${pearls(b+19,H-b-19,-W+b+19)}</g></g>`+rc(b+28,1.8,C.gl);
 /* little spears around the edge */
 let sp='';const spear=(l)=>`<path d="M0 0V${-l*.45}M0 ${-l}C-5 ${-l*.75} -5 ${-l*.6} 0 ${-l*.45}C5 ${-l*.6} 5 ${-l*.75} 0 ${-l}Z" fill="${C.gd}" stroke="${C.gd}" stroke-width="1.6"/>`;
 const row=(L,a,f)=>{const k=2*Math.round(L/150);for(let i=1;i<k;i++)sp+=`<g transform="${f(L*i/k)}${a}">${spear(i%2?20:32)}</g>`};
 row(W,'',t=>`translate(${n(t)} -3)`);row(W,' rotate(180)',t=>`translate(${n(t)} ${H+3})`);row(H,' rotate(-90)',t=>`translate(-3 ${n(t)})`);row(H,' rotate(90)',t=>`translate(${W+3} ${n(t)})`);
 return s+sp}
/* a corner spray inside the opening pages, grows from 0,0 to +x +y */
const SPRAY=(()=>{const h=stem(t=>[8+165*t,8+34*Math.sin(t*PI)*1],5,2,C.gd)+stem(arc(150,34,26,8,-PI/2,PI*1.2),3.6,1.4,C.gd)+U('lef',52,30,48,.9)+U('lef',92,36,30,.8)+U('lef',70,18,-22,.0+.6)+U('lef',120,24,-24,.6)+U('ros',150,34,0,.42);
 return h+`<g transform="matrix(0 1 1 0 0 0)">${h}</g>`+U('lot',34,34,135,1.0)+U('ros',20,20,0,.8)})();
/* margin signs, 156 wide; the text sits in the ivory window (0,0 is the window's middle) */
const DOME=`<path d="M-72 0V-14C-72 -44 -50 -46 -44 -60C-38 -76 -12 -78 0 -112C12 -78 38 -76 44 -60C50 -46 72 -44 72 -14V0Z" fill="${C.bg}" stroke="${C.gd}" stroke-width="3.4" stroke-linejoin="round"/>`+U('lot',0,-34,0,1.0)+U('rum',14,-14,-8,.98,-1)+T(0,0,0,1,`<g transform="scale(-1 1)">${U('rum',14,-14,-8,.98,-1)}</g>`)+`<path d="M0 -112V-150" stroke="${C.gd}" stroke-width="3" stroke-linecap="round"/><path d="M0 -140C-7 -130 -7 -124 0 -116C7 -124 7 -130 0 -140Z" fill="${C.rm}" stroke="${C.gd}" stroke-width="1.6"/>`;
const mark=(h,both)=>`<g transform="translate(0 ${-h})">${DOME}</g>${both?`<g transform="translate(0 ${h}) scale(1 -1)">${DOME}</g>`:''}<rect x="-72" y="${-h}" width="144" height="${2*h}" fill="${C.iv}" stroke="${C.gd}" stroke-width="3.4"/><rect x="-65" y="${-h+7}" width="130" height="${2*h-14}" fill="none" stroke="${C.gl}" stroke-width="1.5"/>`;
const DEFS=`<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>${Object.entries(S).map(([k,v])=>`<g id="o-${k}">${v}</g>`).join('')}<g id="o-ban">${BANNER}</g></defs></svg>`;
