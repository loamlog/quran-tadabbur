"""Round 20: the parts of a group, al-Karmani's item, calling to mind, the fingerprint of the translation, side by side. python3 tools/test/twin-more.py"""
from h import *
import json,re
ev=lambda g,x:g.evaluate(x);W=lambda g,m=400:g.wait_for_timeout(m)
def go(g,a,b=None):g.evaluate("([a,b])=>TWN.open(a,b)",[a,b]);g.wait_for_function("k=>document.querySelector('.xstage [data-v=\"'+k+'\"] .xth')",arg=a,timeout=20000);W(g,500)
out="(()=>{const R=twb.getBoundingClientRect();return[...twb.querySelectorAll('.xgr *,.xbr *,.xdr *,.xcue *')].filter(e=>{const r=e.getBoundingClientRect();return r.width&&(r.right>R.right+1||r.left<R.left-1)}).length+(twb.scrollWidth>twb.clientWidth)})()"
for w,h in[(320,640),(390,844),(820,1180),(1280,800),(844,390)]:
  c=ctx(w,h);g=page(c,'#a6-151');g.wait_for_function("window.TWN");print(w,h)
  go(g,'2:61','3:112');t('the group: after بِغَيۡرِ',ev(g,"[...document.querySelectorAll('.xgs')].some(s=>s.textContent.includes('بِغَيۡرِ')&&s.querySelectorAll('.xgv').length==2&&[...s.querySelectorAll('.xgw i')].every(i=>i.textContent.trim())&&s.querySelectorAll('.xth1').length==4)"));t('nothing wider than the room',not ev(g,out),ev(g,out))
  t('how to remember comes before the table',ev(g,"!!(document.querySelector('.xcue').compareDocumentPosition(document.querySelector('.xdf'))&4)"))
  t('fair targets in the group',ev(g,"[...document.querySelectorAll('.xgv button')].every(b=>b.offsetHeight>=40)"))
  go(g,'6:151','17:31');g.click('.xsrc[data-id=K115] summary');W(g,700);g.click('.xsrc[data-id=K115] [data-r=bk1]');W(g,900);s=g.inner_text('#twb');t('the item: Arabic, its ayat, its licence',all(z in s for z in('نرزقهم وإياكم','6:151','17:31','OpenITI','ยังไม่มีคำแปลไทย')),s[:200]);t('nothing wider',not ev(g,out));g.click('.xbr [data-j="17:31"] >> nth=0');W(g,900);t('a quoted ayah opens',ev(g,"TWN.steps.at(-1).k")=='17:31')
  g.go_back();W(g,600);g.go_back();W(g,600);t('Back twice: the comparison',ev(g,"TWN.steps.length==1&&TWN.steps[0].k=='6:151'"),ev(g,"JSON.stringify(TWN.steps)"))
  # calling to mind: nothing beyond what was opened can be read
  g.click('[data-r=drill]');W(g,200);g.click('[data-r=dm][data-m="1"]');W(g,200);n=ev(g,"document.querySelectorAll('.xcv').length");t('covered from the word before the place',n>=3 and ev(g,"[...document.querySelectorAll('.xcv')].every(e=>getComputedStyle(e).color=='rgba(0, 0, 0, 0)')"))
  y=ev(g,"document.querySelector('.xtl button').getBoundingClientRect().top");L=[]
  for i in range(n):g.click('.xtl [data-r=nw]');W(g,40);L.append(ev(g,"document.querySelectorAll('.xcv').length"))
  t('one word at a time, to the end',L==list(range(n-1,-1,-1)),L);t('the key stays where the thumb is',abs(ev(g,"document.querySelector('.xtl button').getBoundingClientRect().top")-y)<2);t('the other form is told',bool(g.inner_text('.xfb').strip()));t('nothing wider',not ev(g,out))
  for i in range(8):
    while g.query_selector('.xtl [data-r=nw]'):g.click('.xtl [data-r=nw]')
    if not g.query_selector('[data-r=rk]'):break
    g.click('[data-r=rk][data-i="0"]');W(g,60)
  t('it ends',ev(g,"!!document.querySelector('[data-r=dagain]')"));g.go_back();W(g,600);t('Back: the comparison',ev(g,"!!document.querySelector('.xdf .xg2')"))
  if w>=700 and h>520:
    go(g,'2:58','7:161');r=ev(g,"(()=>{const U=s=>[...document.querySelectorAll('.xstage article:nth-child('+s+') .xun>div')].map(e=>Math.round(e.getBoundingClientRect().top));return[U(1),U(2)]})()");t('answering phrases stand level',r[0] and abs(r[0][1]-r[1][1])<3,r)
  c.close()
print('start of an ayah; no evidence, no line; the book without the net')
c=ctx(390,844);g=page(c,'#a6-151');g.wait_for_function("window.TWN")
go(g,'2:18','2:171');t('2:18 ~ 2:171: a way to remember',ev(g,"!!document.querySelector('.xcue')"));go(g,'3:47','19:20');t('3:47 ~ 19:20: none, and none made up',not ev(g,"!!document.querySelector('.xcue')"))
go(g,'26:154','26:186');g.click('[data-r=drill]');W(g,200);g.click('[data-r=dm][data-m="1"]');W(g,200)
t('the last two words of the ayah before lead in',ev(g,"(document.querySelector('.xpv')?.textContent||'').trim().split(/\\s+/).length")==3,ev(g,"document.querySelector('.xpv')?.textContent"));g.go_back();W(g)
go(g,'56:58','56:63');t('56:58: no order told in the book\'s name before it is translated',not g.query_selector('.xcue') and 'ข้อ 502' in g.inner_text('.xsr'));t('and no false twin among the counted ones',not ev(g,"TWN.rel('56:58').some(r=>r[0]=='56:71'&&r[1]=='s')"))
go(g,'16:66','23:21');t('gender from the corpus','เพศชาย' in g.inner_text('.xcue') and 'เพศหญิง' in g.inner_text('.xcue'));c.close()
c=ctx(390,844);c.route('**/gram.json*',lambda r:r.abort());c.route('**/book*.json*',lambda r:r.abort());g=page(c,'#a6-151');g.wait_for_function("window.TWN");go(g,'6:151','17:31');t('without the two files the room still stands',ev(g,"document.querySelectorAll('.xdf .xg2').length")==4);c.close()
# one letter of the translation changed, its length the same: its places are not used
def other(r):
  b=r.fetch().text().replace('เนื่องจากความจน','เนื่องจากความจม',1);r.fulfill(body=b,content_type='application/json')
c=ctx(390,844);c.route('**/data/q7.json*',other);g=page(c,'#a6-151');g.wait_for_function("window.TWN");go(g,'6:151','17:31');a=g.inner_text('.xstage [data-v="6:151"]');t('same length, other letter: the whole translation, unmarked','คำแปลเต็มอายะฮ์' in a and not ev(g,"document.querySelector('.xstage [data-v=\"6:151\"] .xth [data-h]')"),a[:120]);t('the other ayah keeps its places',ev(g,"!!document.querySelector('.xstage [data-v=\"17:31\"] .xth [data-h]')"));c.close()
errs[:]=[e for e in errs if 'FAILED' not in e]
done()
