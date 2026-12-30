/* switching between reading, listening, typing, pen, categories, pages and Back.
   One rule is checked after every step: the pen's tools are on screen only while there is something to draw on, and
   whenever nothing is being written the page number is there, the page scrolls, and what was written is kept.
   node t7.js old  runs the same journey on /tmp/old.html (version 6), where it is expected to fail */
const L=require('./lib.js'),{t}=L,OLD=process.argv[2]=='old';(async()=>{const {s,url}=await L.serve();L.setOld(OLD);
const c=await L.launch(L.tmp()),p=await L.open(c,url),W=ms=>p.waitForTimeout(ms);
const st=()=>p.evaluate(()=>{const v=e=>!!e&&e.getClientRects().length>0&&getComputedStyle(e).visibility!='hidden',q=s=>[...document.querySelectorAll(s)].filter(v);
  const fs=!!document.querySelector('#fs'),tools=q('#tools,#fs .pt2').length>0,S=document.querySelector('#scroll'),paper=q('#main canvas[data-pad],#fs canvas').length;
  return{fs,tools,paper,next:v(document.querySelector('#next')),lock:S.classList.contains('lock')||getComputedStyle(S).overflowY=='hidden',dlg:q('dialog[open]').length}});
const rest=async n=>{await W(250);const x=await st();t(n,!x.tools&&!x.fs&&x.next&&!x.lock,JSON.stringify(x))};
const cdp=await c.newCDPSession(p);
const stroke=async(sel,dx=0)=>{const b=await p.locator(sel).first().boundingBox(),x=b.x+60+dx,y=b.y+70;await cdp.send('Input.dispatchTouchEvent',{type:'touchStart',touchPoints:[{x,y}]});for(let i=1;i<9;i++)await cdp.send('Input.dispatchTouchEvent',{type:'touchMove',touchPoints:[{x:x+i*9,y:y+(i%2)*9}]});await cdp.send('Input.dispatchTouchEvent',{type:'touchEnd',touchPoints:[]});await W(60)};
const read=(f='t')=>p.evaluate(async f=>{await new Promise(r=>setTimeout(r,1500));const id=(f=='t'?'n':'k')+String((document.querySelector('#ttl small')?.textContent.match(/\d+/)||[1])[0]).padStart(3,'0');return JSON.parse(localStorage.getItem('td-'+id)||'{}')[f]||{}},f);
if(OLD){const nt='#a1-2 [data-tb=nt]',pb='#a1-2 [data-pn=nt] [data-pen]';const openN=async()=>{await p.locator(nt).first().tap();await W(200)};
  await openN();await p.tap(pb);await p.tap(pb);await rest('pen pressed twice: the tools go away');await p.locator('#nav [data-s=ayah]').evaluate(e=>e.click());await p.evaluate(()=>document.querySelector('#pdone')?.click());
  await p.tap(pb);await p.locator(nt).first().tap();await rest('note closed while writing: the tools go away');await p.evaluate(()=>document.querySelector('#pdone')?.click());
  await openN();if(!await p.isVisible('#a1-2 .pad'))await p.tap(pb);await p.tap('#a1-2 [data-pn=nt] textarea');await W(200);t('typing puts the pen away',!(await st()).tools);
  await p.evaluate(()=>{if(document.querySelector('#bar').hidden)document.querySelector('#a1-2 [data-pn=nt] [data-pen]').click()});await p.tap('#tools [data-c=er]');await p.tap('#pdone');if(!await p.isVisible('#a1-2 .pad'))await p.tap(pb);t('a new writing starts with ink, not the eraser',!await p.evaluate(()=>document.querySelector('#tools [data-c=er]').classList.contains('on')));
  await p.goBack().catch(()=>{});await W(300);t('Back leaves the pen first',!(await st()).tools&&await p.isVisible('#ay'));
}else await require('./t7new.js')({p,c,t,W,st,rest,stroke,read,cdp,L,url});
await c.close();s.close();L.sum()})().catch(e=>{console.log(e);process.exit(1)});
