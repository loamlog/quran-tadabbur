"""Round 18: ayat that are alike (twin/). Both readers, going there and back, hearing, hiding, telling apart, ties, sizes. python3 tools/test/twin.py"""
from h import *
import json,time
W=lambda g,ms=500:g.wait_for_timeout(ms)
ev=lambda g,x:g.evaluate(x)
def ready(g): g.wait_for_function("window.TWN",timeout=20000)
Y="document.querySelector('#scroll').scrollTop"
over="(()=>{const b=document.querySelector('#twb').getBoundingClientRect();return [...document.querySelectorAll('#twb *')].filter(e=>{const r=e.getBoundingClientRect();return r.width&&e.checkVisibility()&&!e.closest('details:not([open])')&&!e.closest('.xtabs')&&(r.right>b.right+1||r.left<b.left-1)}).map(e=>e.className+':'+e.textContent.slice(0,20)).slice(0,4)})()"
small="[...document.querySelectorAll('#twn button')].filter(e=>{const r=e.getBoundingClientRect(),a=getComputedStyle(e,'::after');return r.width&&!e.matches('.xel')&&r.height<(a.content!='none'?34:40)}).map(e=>e.className+e.textContent.trim().slice(0,14)+Math.round(e.getBoundingClientRect().height)).slice(0,5)"
SZ=[(360,740,1),(390,844,1),(820,1180,1),(1280,800,0),(844,390,1)]
for w,h,tc in SZ:
  c=ctx(w,h,bool(tc));g=page(c,'#a6-151');ready(g);W(g);print(w,h)
  ev(g,"document.querySelector('#a6-151 .twl').scrollIntoView({block:'center'})");W(g,400);y0=ev(g,Y)
  g.click('#a6-151 .twl');g.wait_for_selector('.xdf .xg2');t('one touch from the reading page to 17:31',ev(g,"TWN.steps[0].b")=='17:31')
  t('nothing wider than the room',not ev(g,over),ev(g,over));t('targets of a fair size',not ev(g,small),ev(g,small))
  g.click('#twn [data-r=full]');W(g);W(g,700);t('whole ayah, whole text',ev(g,"[...document.querySelectorAll('[data-side=a] [data-w]')].map(e=>e.textContent).join(' ')")==ev(g,"fetch('data/q7.json').then(r=>r.json()).then(q=>q[148].find(a=>a.k=='6:151').w.map(w=>w[0]).join(' '))") and not ev(g,over),ev(g,over))
  g.click('#twh [data-r=full]');W(g,900);g.click('.xnx1');W(g,900);t('on to 17:31 as the one compared',ev(g,"TWN.steps.length")==2 and ev(g,"TWN.steps[1].k")=='17:31')
  g.go_back();W(g,600);t('Back: one step',ev(g,"TWN.steps.length==1&&TWN.on"));g.go_back();W(g,600);t('Back: the page, at its line',not ev(g,"TWN.on") and abs(ev(g,Y)-y0)<2,(ev(g,Y),y0))
  # away to the page of the other and back again
  g.click('#a6-151 .twl');g.wait_for_selector('.xdf .xg2');g.click('#twn article:nth-child(2) .xvh0 [data-r=more] >> nth=1');W(g,900);g.click('[data-r=go]');W(g,1800);t('to the page of 17:31',ev(g,"location.pathname!=''&&!TWN.on&&!!document.querySelector('#a17-31')"))
  g.go_back();W(g,1800);t('Back: page 148 with the room open as it was',ev(g,"TWN.on&&!!document.querySelector('#a6-151')&&TWN.steps[0].b=='17:31'"));g.click('#twn [data-r=x]');W(g,700);t('closed at the same line',abs(ev(g,Y)-y0)<2,(ev(g,Y),y0));c.close()
print('mushaf')
c=ctx(390,844);g=page(c,'#a6-151');ready(g);g.click('#bMu');g.wait_for_function("window.mushaf?.m?.rect('6:151')",timeout=40000);W(g,1500)
t('the key in the bar',ev(g,"!document.querySelector('#mtw').hidden"));g.click('#mtw');W(g,1500);t('one touch from the mushaf',ev(g,"TWN.on&&TWN.steps[0].k=='6:151'&&TWN.steps[0].b=='17:31'"),ev(g,"JSON.stringify(TWN.steps)"));ev(g,"document.querySelector('[data-r=pg]').click()");W(g,900);t('the others of this page',ev(g,"TWN.steps[1].pg.length>1"));g.go_back();W(g,700);g.go_back();W(g,700);t('Back: still the mushaf, page 148',ev(g,"document.documentElement.classList.contains('mu')&&mushaf.m.page==148"))
bx=ev(g,"(()=>{const r=mushaf.m.wordRect('6:151',17);return r&&[(r.left+r.right)/2,(r.top+r.bottom)/2]})()");g.touchscreen.tap(*bx);W(g,1500);t('the label of مِّنۡ tells of خَشۡيَةَ',ev(g,"document.querySelector('#mtip .twp')?.textContent||''").find('17:31')>=0,ev(g,"document.querySelector('#mtip')?.textContent"))
if ev(g,"!!document.querySelector('#mtip .twp')"):
  g.tap('#mtip .twp');W(g,1500);t('and leads there',ev(g,"TWN.on&&TWN.steps[0].b=='17:31'"))
  g.click('#twn article:nth-child(2) .xvh0 [data-r=more] >> nth=1');W(g,900);g.click('[data-r=go]');W(g,4000);t('to page 285 in the mushaf',ev(g,"document.documentElement.classList.contains('mu')&&mushaf.m.page==285"),ev(g,"mushaf.m.page"));g.go_back();W(g,3500);t('Back: 148 and the room',ev(g,"mushaf.m.page==148&&TWN.on"),ev(g,"mushaf.m.page+' '+TWN.on"));g.click('#twn [data-r=x]');W(g,600)
g.click('#mmn');W(g,1500);t('the line among the meanings',ev(g,"!!document.querySelector('#mf .la[data-la=\"6:151\"] .twl')"));g.click('#mbar #mrd',force=True) if 0 else None;c.close()
print('reading page: words, hearing, hiding, telling apart, ties')
c=ctx(390,844);g=page(c,'#a6-151');ready(g);ev(g,"document.querySelectorAll('#a6-151 [data-w]')[16].click()");W(g,1500);t('the label of the word',ev(g,"document.querySelector('#sheet .twp')?.textContent||''").find('17:31')>=0);ev(g,"document.querySelector('#sheet .twp').click()");g.wait_for_selector('.xdf .xg2');t('leads there',ev(g,"TWN.steps[0].b=='17:31'"))
g.click('[data-r=hide]');W(g);t('hidden words',ev(g,"getComputedStyle(document.querySelector('.xhid .k2')).color")=='rgba(0, 0, 0, 0)');g.click('.xhid .k2 >> nth=0');W(g,300);t('one comes back',ev(g,"!!document.querySelector('.xhid .k2.xsee')"));g.click('[data-r=hide]');W(g)
g.click('[data-r=play]');L=[];t0=time.time()
while time.time()-t0<40:
  q=ev(g,"(()=>{const e=document.querySelector('.xstage .rd');return [e?e.closest('article').dataset.v+'.'+e.dataset.w:'',document.querySelector('[data-r=play]').textContent]})()")
  if q[0] and (not L or L[-1]!=q[0]):L.append(q[0])
  if L and q[1]=='ฟังเทียบ':break
  W(g,60)
t('only the part that is alike, one then the other',L and all(12<=int(x.split('.')[1])<=20 for x in L if x[0]=='6') and any(x[:2]=='17' for x in L),L)
t('the page under it did not move',ev(g,"!!document.querySelector('#a6-151')"))
g.click('[data-r=drill]');W(g)
for i in range(8):
  if not ev(g,"!!document.querySelector('[data-r=ans]')"):break
  g.click('[data-r=ans] >> nth=0');W(g,150);g.click('[data-r=nextq]');W(g,150)
t('telling apart comes to its end',ev(g,"!!document.querySelector('[data-r=dagain]')"));g.go_back();W(g,800);t('Back: the comparison',ev(g,"TWN.on&&!!document.querySelector('.xdf .xg2')"))
g.click('[data-r=tie]');W(g);g.fill('#find','2:255');W(g,900);g.click('#list [data-a="2:255"]');W(g,1200);t('tied by hand',ev(g,"JSON.parse(localStorage['td-links']).l.length")==1);ev(g,"TWN.open('2:255')");W(g,1500)
ev(g,"document.querySelector('#twn [data-r=all]')?.click()");W(g,900);t('seen from the other side too',ev(g,"!!document.querySelector('.xrw[data-k=\"6:151\"]')"));g.click('.xrw[data-k="6:151"] [data-r=un]');W(g,1200);t('untied',ev(g,"JSON.parse(localStorage['td-links']).l.length")==0,ev(g,"localStorage['td-links']"))
ev(g,"TWN.open('55:13')");W(g,1500);t('55:13: 30 others',ev(g,"TWN.rel('55:13').filter(r=>r[1]=='s').length")==30);ev(g,"document.querySelector('#twn [data-r=all]').click()");W(g,1200);t('each told by the ayah before it',ev(g,"[...document.querySelectorAll('.xrw bdi')].filter(e=>e.textContent.trim()).length")>=29)
ev(g,"TWN.open('26:106')");W(g,1800);t('a run of ayat',ev(g,"!!document.querySelector('.xrn')"));ev(g,"document.querySelector('.xrn [data-d=\"1\"]').click()");W(g,1000);t('the next pair of it',ev(g,"TWN.steps[0].k")=='26:107')
ev(g,"TWN.open('105:3')");W(g,900);t('an ayah with none says so',ev(g,"document.querySelector('.xnone').textContent").find('ยังไม่พบ')>=0);g.click('#twn [data-r=x]');W(g,500)
ev(g,"document.querySelector('#a6-151 .mo').click()");W(g,300);g.click('[data-do=g-like]');W(g,1200);t('the menu leads there',ev(g,"TWN.on"));g.click('[data-r=x]');c.close()
done()
