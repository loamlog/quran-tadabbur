const L=require('./lib.js'),{t}=L;(async()=>{const {s,url}=await L.serve(),dir=L.tmp();
const top=p=>p.evaluate(()=>{const S=document.querySelector('#scroll'),v=S.getBoundingClientRect(),n=document.querySelector('#nav').offsetHeight,sec=document.querySelector('#main section.on')?.id,b=[...document.querySelectorAll('#'+sec+' .aya,#'+sec+' .card')].find(e=>e.getBoundingClientRect().bottom>v.top+70);return{pg:+(document.querySelector('#ttl small')?.textContent.match(/\d+/)||[0])[0],sec,k:b?.dataset.a||b?.id,d:b?Math.round(b.getBoundingClientRect().top-v.top):0,y:Math.round(S.scrollTop)}});
const same=(a,b)=>a.pg==b.pg&&a.sec==b.sec&&a.k==b.k&&Math.abs(a.d-b.d)<=3;
const W=(p,ms)=>p.waitForTimeout(ms);const sc=(p,y)=>p.evaluate(y=>{document.querySelector('#scroll').scrollTop=y},y);
// 0 note written with the OLD version
L.setOld(true);let c=await L.launch(dir),p=await L.open(c,url);
await p.locator('#a1-2 [data-tb=nt]').first().tap();await p.fill('#a1-2 [data-pn=nt] textarea','จดจากรุ่นเก่า 2:255');await p.tap('#nav [data-s=reflect]');await W(p,300);await p.tap('#rf-0 [data-ty=s0]');await p.fill('#rf-0 textarea[data-k=s0]','คำตอบเก่า');await W(p,1500);await c.close();
L.setOld(false);c=await L.launch(dir);p=await L.open(c,url);
t('old note still there',(await p.inputValue('#rf-0 textarea[data-k=s0]'))=='คำตอบเก่า');
t('reopened where the old version stopped',(await top(p)).sec=='reflect');
await p.tap('#nav [data-s=ayah]');await W(p,400);t('old ayah note shown under its ayah',(await p.textContent('#a1-2 .myn')).includes('จดจากรุ่นเก่า'));
// 1 choose content, count taps
await p.tap('#bView');await p.tap('#dp [data-sl=tf]');await p.tap('#dp [data-sl=rf]');await W(p,200);await p.tap('#dp [data-vx]');
const cnt=()=>p.evaluate(()=>{const v=q=>[...document.querySelectorAll('#ay '+q)].filter(e=>e.offsetParent&&e.textContent.trim()).length;return{a:document.querySelectorAll('#ay .aya').length,tf:v('[data-pn=tf] .pb'),rf:v('[data-pn=rf] .pb'),rfp:document.querySelectorAll('#ay [data-pn=rf]').length,vc:v('[data-pn=vc] .pb')}});
let n=await cnt();t('tafsir and reflections open under every ayah',n.tf==n.a&&n.rf==n.rfp&&n.rf>0&&n.vc==0,JSON.stringify(n));
const pic=()=>p.evaluate(()=>[...document.querySelectorAll('#ay .pic')].filter(i=>i.offsetParent&&i.querySelector('img').naturalWidth>0).length);t('no book picture until asked for',await pic()==0);await p.locator('#ay .it [data-pic]').first().tap();t('one picture opens after the words',await pic()==1&&await p.evaluate(()=>{const c=[...document.querySelectorAll('#ay .pic')].find(i=>i.offsetParent),q=c.closest('.it').querySelector('.q');return c.getBoundingClientRect().top>q.getBoundingClientRect().bottom}));
// all 7 reflections are somewhere on the page
const all7=()=>p.evaluate(()=>new Set([...document.querySelectorAll('#ay textarea[data-k^=s]')].map(e=>e.dataset.k)).size);t('no reflection lost on page 1',(await all7())==7,await all7());
// 2 page turn keeps the choice, opens at top
await sc(p,900);await W(p,500);const A=await top(p);await p.tap('#next');await W(p,900);let q=await top(p);t('next page opens at its top',q.pg==2&&q.y==0,JSON.stringify(q));n=await cnt();t('choice kept on the next page; the tafsir of 2:3-4 stands once',n.tf==n.a-1&&n.rf==n.rfp,JSON.stringify(n));
// 3 back / forward
await sc(p,700);await W(p,500);let B=await top(p);await p.goBack();await W(p,1000);q=await top(p);t('Back after a page turn: same page, same line',same(q,A),JSON.stringify([A,q]));
await p.goForward();await W(p,1000);q=await top(p);t('Forward: same line',same(q,B),JSON.stringify([B,q]));
const up=()=>p.evaluate(()=>{const S=document.querySelector('#scroll');S.dispatchEvent(new Event('touchmove'));S.scrollTop-=30});t('categories step aside while reading on',!await p.isVisible('#nav'));await up();await W(p,600);t('a small scroll up brings them back',await p.isVisible('#nav'));B=await top(p);await p.tap('#nav [data-s=act]');await W(p,500);await p.goBack();await W(p,700);q=await top(p);t('Back from a category: the line in the text',same(q,B),JSON.stringify(q));
await up();await W(p,400);B=await top(p);await p.tap('#nav [data-s=reflect]');await W(p,300);await p.locator('#rf-2 .t').scrollIntoViewIfNeeded();await W(p,500);const C=await top(p);await p.tap('#rf-2 .t');await W(p,700);t('the ayah of a reflection opens right here',await p.isVisible('#ays .pk .plain')&&(await top(p)).sec=='reflect');await p.goBack();await W(p,900);q=await top(p);t('Back returns to that reflection',same(q,C),JSON.stringify([C,q]));
await p.goBack();await W(p,700);await p.tap('#bView');await W(p,300);await p.goBack();await W(p,300);t('Back closes the sheet only',!(await p.evaluate(()=>document.querySelector('#dp').open))&&(await top(p)).pg==2);
// jump through contents
await p.tap('#ttl');await W(p,300);await p.fill('#find','2:255');await W(p,500);await p.tap('#list button');await W(p,1200);q=await top(p);t('go to 2:255',q.pg==42&&q.k=='2:255',JSON.stringify(q));await p.goBack();await W(p,1000);q=await top(p);t('Back from the jump: page 2, same line',same(q,B),JSON.stringify(q));
// 4 one ayah differs from the general choice
await p.evaluate(()=>document.querySelector('#a2-5').scrollIntoView());await W(p,300);await p.tap('#a2-5 .pt[data-tb=tf]');await W(p,300);
t('tafsir of one ayah closed, others open',await p.evaluate(()=>document.querySelector('#a2-5 [data-pn=tf] .pb').hidden&&!document.querySelector('#a2-4 [data-pn=tf] .pb').hidden));
await p.locator('#a2-3 .tb [data-tb=vc]').scrollIntoViewIfNeeded();await p.tap('#a2-3 .tb [data-tb=vc]');await W(p,300);await p.locator('#a2-3 .tb [data-tb=vc]').scrollIntoViewIfNeeded();const y1=await p.evaluate(()=>document.querySelector('#a2-3 .tb').getBoundingClientRect().top);t('vocabulary of one ayah opened',await p.isVisible('#a2-3 [data-pn=vc] .pb'));await p.tap('#a2-3 .tb [data-tb=vc]');const y2=await p.evaluate(()=>document.querySelector('#a2-3 .tb').getBoundingClientRect().top);t('closing keeps the tapped row under the finger',Math.abs(y1-y2)<2,[y1,y2].join());
await p.tap('#a2-3 .tb [data-tb=vc]');
// 5 note at the ayah: two taps from reading to typing
await p.evaluate(()=>document.querySelector('#a2-4').scrollIntoView());await p.locator('#a2-4 [data-tb=nt]').scrollIntoViewIfNeeded();await p.tap('#a2-4 [data-tb=nt]');t('note field ready for typing at once',await p.evaluate(()=>document.activeElement.dataset.k=='a2:4'));await p.keyboard.type('โน้ตใหม่');
const ft=await p.evaluate(()=>{const a=getComputedStyle(document.activeElement),b=getComputedStyle(document.querySelector('.full'));return[a.fontSize,b.fontSize,a.fontFamily==b.fontFamily]});t('note text as large as the reading text',ft[0]==ft[1]&&ft[2],ft.join());
await W(p,1500);await p.evaluate(()=>document.activeElement.blur());await sc(p,1500);await W(p,900);const D=await top(p);await c.close();
// 6 close the browser, come back
c=await L.launch(dir);p=await L.open(c,url);q=await top(p);t('reopened at the same line',same(q,D),JSON.stringify([D,q]));n=await cnt();
t('choices kept after closing',await p.evaluate(()=>document.querySelector('#a2-5 [data-pn=tf] .pb').hidden&&!document.querySelector('#a2-3 [data-pn=vc] .pb').hidden&&!document.querySelector('#a2-4 [data-pn=tf] .pb').hidden));
t('new note kept',(await p.inputValue('#a2-4 [data-pn=nt] textarea'))=='โน้ตใหม่');t('nothing plays by itself',await p.evaluate(()=>__au.paused));
// 7 mixes
await p.tap('#bView');for(const k of['ww','th','tf'])await p.tap(`#dp [data-sl=${k}]`);await W(p,200);t('text with reflections only',await p.evaluate(()=>!document.querySelector('#ay .full')&&!document.querySelector('#ay .w')&&!document.querySelector('#ay [data-pn=tf]:not([hidden])')&&!!document.querySelector('#ay [data-pn=rf] .pb')));
await p.tap('#dp [data-sl=ar]');await p.tap('#dp [data-sl=rf]');t('the last one cannot be turned off',await p.evaluate(()=>document.querySelector('#dp [data-sl=rf]').getAttribute('aria-checked')=='true'));
await p.tap('#dp [data-sl=ww]');t('word by word brings the text back',await p.evaluate(()=>!!document.querySelector('#ay .w i')));
const pre=async n=>{await p.locator(`#dp [data-pre="${n}"]`).scrollIntoViewIfNeeded();await p.tap(`#dp [data-pre="${n}"]`)};
await pre(0);t('the text alone runs on like the mushaf',await p.evaluate(()=>!!document.querySelector('.flow')&&!document.querySelector('#ay .full')?.offsetParent));await p.tap('#dp [data-sl=fl][data-v="0"]');t('or ayah by ayah',await p.evaluate(()=>!document.querySelector('.flow')&&!!document.querySelector('#ay .plain')));
await p.locator('#dp [data-sl=tf]').scrollIntoViewIfNeeded();await p.tap('#dp [data-sl=tf]');t('text with tafsir',await p.evaluate(()=>!document.querySelector('.flow')&&!!document.querySelector('#ay [data-pn=tf] .pb p')&&!document.querySelector('#ay .full')));await pre(1);t('text, meaning and its notes',await p.evaluate(()=>!!document.querySelector('#ay .full')&&!!document.querySelector('#ay .fns .pb p')&&!document.querySelector('#ay .w')));
await c.close();s.close();L.sum()})().catch(e=>{console.log(e);process.exit(1)});
