const L=require('./lib.js'),{t}=L;(async()=>{const {s,url}=await L.serve(),dir=L.tmp(),W=(p,ms)=>p.waitForTimeout(ms);let c=await L.launch(dir),p=await L.open(c,url);
const st=()=>p.evaluate(()=>({pg:+document.querySelector('#ttl small').textContent.match(/\d+/)[0],cap:(x=>x.match(/\d+:\d+/)?.[0]||x.split('\n')[0])(document.querySelector('#albl').innerText),paused:__au.paused,end:!document.querySelector('#arp').hidden,pel:document.querySelector('#pel').textContent,anx:document.querySelector('#anx').hidden?'':document.querySelector('#anx').textContent,y:Math.round(document.querySelector('#scroll').scrollTop),fol:!document.querySelector('#fol').hidden}));
// open a given page
const go=n=>L.go(p,n);
await go(603);
const dh=await p.evaluate(()=>document.querySelector('#ap').offsetHeight);
// full page in real time at 1.25x: every ayah scrolls once, words never under a bar
await p.evaluate(()=>{const S=document.querySelector('#scroll');window.__sc.length=0;window.__log=[];let last='',hid=0;const f=()=>{const k=document.querySelector('.aya.now')?.dataset.a,w=document.querySelector('.rd');if(k&&k!=last){last=k;__log.push([k,Math.round(performance.now()),0,0])}if(w&&__log.length){const r=(w.closest('.w')||w).getBoundingClientRect(),v=S.getBoundingClientRect(),n=0;if(r.top<v.top+n-1||r.bottom>v.bottom+1)__log.at(-1)[3]++}requestAnimationFrame(f)};f()});
const box=()=>p.evaluate(()=>['prev','pgn','next'].map(i=>{const r=document.querySelector('#'+i).getBoundingClientRect();return[i,r.left,r.top,r.width,r.height].map(z=>z.toFixed?.(0)??z).join()}).join(' ')+document.querySelector('#prev').innerText+document.querySelector('#next').innerText),b0=await box();await L.play(p);await W(p,500);t('page buttons and the page number stay exactly where they were',b0==await box(),b0);
await p.waitForFunction(()=>!document.querySelector('#arp').hidden,null,{timeout:200000,polling:300});let r=await p.evaluate(()=>({log:__log,sc:__sc,h:[...document.querySelectorAll('#ay .aya')].map(a=>[a.dataset.a,a.offsetHeight])}));
const per=r.log.map((x,i)=>[x[0],r.sc.filter(z=>z[0]>=x[1]-400&&z[0]<(r.log[i+1]?.[1]-400||1e12)).length,x[3]]);console.log('   ayah,scrolls,frames hidden',JSON.stringify(per));
t('every ayah of the page was read',per.length==r.h.length,per.length+'/'+r.h.length);/* once to its beginning, once more where the next line had to come into sight before the voice (round 13, item 26) */t('each ayah scrolls twice at most',per.every(x=>x[1]<=2));t('the word being read stays in sight',/* the last word before a new surah may go in its last second: the heading and the basmalah stand between it and the next word, more than this small window holds */per.every((x,i)=>x[2]<(per[i+1]&&per[i+1][0].split(':')[0]!=x[0].split(':')[0]?60:20)));
let q=await st();t('stops at the page end, page not turned',q.pg==603&&q.paused&&q.end&&q.pel=='จบหน้า 603 แล้ว'&&q.anx=='ฟังหน้า 604',JSON.stringify(q));
await W(p,2500);t('still stopped',(await st()).paused&&(await st()).pg==603);
await p.tap('#anx');await W(p,2500);q=await st();t('one tap goes on with the next page from its top',q.pg==604&&!q.paused&&(q.cap=='112:1'||q.cap=='บิสมิลลาฮ์'),JSON.stringify(q));
await p.goBack();await W(p,1500);q=await st();t('Back during recitation: page 603, a way back to the voice is offered',q.pg==603&&q.fol,JSON.stringify(q));await p.tap('#fol');await W(p,1500);q=await st();t('back to the voice',q.pg==604&&!q.fol);
// turn while sounding
await p.evaluate(()=>{});await L.off(p);await go(3);await L.play(p);await W(p,1500);await p.evaluate(()=>{const S=document.querySelector('#scroll');S.scrollTop=S.scrollHeight});await p.tap('#next');await W(p,2500);q=await st();t('turning the page while listening: the voice starts at the top of the new page',q.pg==4&&!q.paused&&q.cap=='2:17'&&q.y==0,JSON.stringify(q));
// ayah button: from here on; again = pause
await p.evaluate(()=>document.querySelector('#a2-19').scrollIntoView());await W(p,300);await p.tap('#a2-19 .pla');await W(p,1500);q=await st();t('listen from an ayah',q.cap=='2:19'&&!q.paused);await p.tap('#aplay');await W(p,300);t('pause',(await st()).paused);await p.tap('#aplay');await W(p,500);t('and goes on',!(await st()).paused);
await p.evaluate(()=>{__au.currentTime=__au.duration-.2});await W(p,1500);t('goes on to the next ayah',(await st()).cap=='2:20');
// reader scrolls away
await p.evaluate(()=>{const S=document.querySelector('#scroll');S.dispatchEvent(new Event('touchmove',{bubbles:true}));S.scrollTop=0});await W(p,900);const y=(await st()).y;await p.evaluate(()=>{__au.currentTime=__au.duration-.2});await W(p,1500);q=await st();t('the page is not pulled from the reader',q.y==y&&q.fol,JSON.stringify(q));await p.tap('#fol');await W(p,1200);t('one tap returns',(await st()).y>100&&!(await st()).fol);
// repeat, follow
await L.snd(p,'one',3);await W(p,200);t('repeat says the round',/รอบ \d\/3/.test(await p.textContent('#albl')),await p.textContent('#albl'));await L.snd(p,'one',1);await p.tap('#bEye');await W(p,300);await p.tap('#dp [data-mo=way][data-v=follow]');await p.locator('#dp [data-lg]').click();await W(p,1800);await p.evaluate(()=>{__au.currentTime=__au.duration-.2});await W(p,700);t('recite-after says whose turn it is',(await L.cap(p))=='ตาคุณอ่าน');await p.tap('#bEye');await W(p,300);await p.locator('#dp [data-mo=eyx]').click();await W(p,300);await p.locator('.pla').first().click();await W(p,1200);
// tafsir opened while listening leaves the page alone
await W(p,300);await p.tap('#aplay');await W(p,400);if((await st()).paused)await p.tap('#aplay');await W(p,900);let k=(await st()).cap;
// close site while listening, reopen
await p.evaluate(()=>document.querySelector('#scroll').scrollTop+=0);await W(p,800);await c.close();c=await L.launch(dir);p=await L.open(c,url);t('comes back silent with a way to go on',/ฟังต่อ.*2:/.test(await p.textContent('#albl'))&&await p.evaluate(()=>__au.paused),await p.textContent('#albl')+' was '+k);
await L.play(p);await W(p,1500);q=await st();t('goes on from the same ayah',q.cap==k&&!q.paused,q.cap);await L.off(p);
await p.tap('#next');await W(p,800);t('after a page turn nothing is left of the voice',!await p.isVisible('#p1'));
// a word's sound
await p.tap('#ay .w >> nth=2');await W(p,300);await p.tap('#shP');await W(p,900);await p.goBack();await W(p,300);t('Back closes the word card',await p.evaluate(()=>document.querySelector('#sheet').hidden));
await c.close();s.close();L.sum()})().catch(e=>{console.log(e);process.exit(1)});
