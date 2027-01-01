"""Round 17: what was lost comes back (tab and band that follow the reading, green for what is written), nothing floats over the text, the mushaf turns as the meanings are scrolled on. python3 t17.py; SHOT=dir keeps pictures"""
from h import *
D=os.environ.get('SHOT');shot=lambda g,n:D and g.screenshot(path=f'{D}/{n}.png')
def drag(g,x,y0,y1,n=14):
  d=g.context.new_cdp_session(g);e=lambda k,y:d.send('Input.dispatchTouchEvent',{'type':k,'touchPoints':[{'x':x,'y':y}] if y is not None else []})
  e('touchStart',y0)
  for i in range(1,n+1): e('touchMove',y0+(y1-y0)*i/n);g.wait_for_timeout(16)
  g.wait_for_timeout(120);e('touchEnd',None)
at=lambda g:g.evaluate("document.querySelector('#mfo .at')?.dataset.mv");on=lambda g:g.evaluate("document.querySelector('#mf .la.on')?.dataset.la");pg=lambda g:g.evaluate("mushaf.m.page")
H2=lambda g:g.inner_text('#mft0 h2')
band=lambda g:g.evaluate("(()=>{const r=mushaf.m.spot();return!!r})()")
for nm,w,h,sch in[('phone',393,852,'light'),('tablet',1180,820,'light'),('flat',780,346,'light'),('phone-dark',393,852,'dark'),('tablet-dark',1180,820,'dark')]:
  print(nm);c=ctx(w,h,scheme=sch);g=page(c,'#a60-1')
  if sch=='dark': g.evaluate("localStorage.setItem('td-view',JSON.stringify({...JSON.parse(localStorage['td-view']||'{}'),th:'dark'}))");g.reload();g.wait_for_timeout(1800)
  js(g,'#bMu');drawn(g,549);g.wait_for_timeout(900)
  if not g.evaluate("!!document.querySelector('#mfo')?.offsetHeight"): js(g,'#mmn')
  g.wait_for_selector('#mf .la');g.wait_for_timeout(1200)
  for v in('tf','vc','rf'):
    if g.get_attribute(f'[data-mv={v}]','aria-checked')!='true': js(g,f'[data-mv={v}]');g.wait_for_timeout(350)
  true=lambda:g.evaluate("(()=>{const y=document.querySelector('#mfh').getBoundingClientRect().bottom+24;return[...document.querySelectorAll('#mf [data-pt]')].find(e=>e.getBoundingClientRect().bottom>y)?.dataset.pt})()")
  js(g,'[data-mv=tf]');g.wait_for_timeout(1700);t('a tab leads to its part, which stands under the head',at(g)=='tf' and g.evaluate("(()=>{const a=document.querySelector('#mfh').getBoundingClientRect().bottom;return[...document.querySelectorAll('#mf [data-pt=tf]')].some(e=>Math.abs(e.getBoundingClientRect().top-a)<30)})()"),at(g));js(g,'[data-mv=th]');g.wait_for_timeout(900);t('and back to the translation',at(g)=='th' and true()=='th',[at(g),true()])
  js(g,'[data-ms="1"]');g.wait_for_timeout(1000);t('the next ayah begins at its translation, not at the part before it',at(g)=='th',at(g));js(g,'[data-ms="-1"]');g.wait_for_timeout(900)
  b=box(g,'#scroll');x=(b[0]+b[2])//2;o=g.evaluate("(()=>{const o=document.querySelector('#mfo');return[o.scrollWidth,o.clientWidth]})()");t('the tabs fit',o[0]<=o[1]+1 or nm=='flat',o)
  seen=[at(g)];las=[on(g)];ok1=True
  for i in range(7):
    drag(g,x,b[3]-30,max(b[1]+90,b[3]-330));g.wait_for_timeout(700);seen.append(at(g));ok1&=at(g)==true();las.append(on(g));ok1&=(on(g) in H2(g)) and box(g,'#mfh')[1]>=b[1]-90 and g.evaluate("getComputedStyle(document.querySelector('#mfh')).opacity")=='1'
    if i==2: shot(g,nm+'-read')
  t('a tab is lit for the part being read, and moves',len(set(seen))>1 and None not in seen,seen);t('the ayah too, named in the head which stays',(len(set(las))>1 or nm=='flat') and ok1,las);t('the band stands on it in the mushaf',band(g))
  p=pg(g);g.evaluate("document.querySelector('#scroll').scrollTop=1e6");g.wait_for_timeout(500);drag(g,x,b[3]-40,b[3]-70);g.wait_for_timeout(900);t('a small move at the end turns nothing',pg(g)==p)
  drag(g,x,b[3]-30,b[3]-190);g.wait_for_timeout(2600);t('drawn on past the end: the next page, its first ayah',g.evaluate("n=>mushaf.m.shows(n)",p+1) and on(g)==g.evaluate("document.querySelector('#mf .la').dataset.la") and g.evaluate("document.querySelector('#scroll').scrollTop")<4,[p,pg(g),on(g)])
  g.evaluate("document.querySelector('#scroll').scrollTop=0");g.wait_for_timeout(400);drag(g,x,b[1]+110,b[1]+250);g.wait_for_timeout(2600);t('back past the top: the page before, its last ayah',g.evaluate("n=>mushaf.m.shows(n)",p) and on(g)==g.evaluate("[...document.querySelectorAll('#mf .la')].at(-1).dataset.la"),[pg(g),on(g)])
  # voice
  g.evaluate('mushaf.L.start(60,3)')
  try: g.wait_for_function("mushaf.L.state.on&&mushaf.L.state.play",timeout=30000)
  except Exception: t('the voice plays',False);c.close();continue
  g.wait_for_timeout(700);g.evaluate("mushaf.m.go(552)");g.wait_for_timeout(2600)
  t('away from the voice: nothing floats, its button leads back',not g.is_visible('#gov') and g.evaluate("document.querySelector('#mgo').classList.contains('aw')") and '60:' in g.text_content('#mgo small'));shot(g,nm+'-away')
  js(g,'#mgo');g.wait_for_timeout(2400);t('one touch: back, with its controls',g.evaluate("mushaf.m.shows(549)||mushaf.m.shows(550)") and not g.evaluate("document.querySelector('#mgo').classList.contains('aw')") and not g.evaluate("document.querySelector('#mpl').classList.contains('off')"))
  g.evaluate("document.querySelector('#scroll').scrollTop=0");g.wait_for_timeout(300);drag(g,x,b[3]-30,max(b[1]+90,b[3]-330));g.wait_for_timeout(900);k=on(g);t('read on by hand while it sounds: the band stands there too',k==g.evaluate("mushaf.L.state.k") or band(g),[k,g.evaluate("mushaf.L.state.k")])
  js(g,'#mrd');g.wait_for_timeout(1800)
  if g.evaluate("!!document.querySelector('#p1')&&!document.querySelector('#p1').hidden"):
    js(g,'#next');g.wait_for_timeout(1500);f=g.is_visible('#fol');t('reading page: the way back is in the bar',f and not g.is_visible('#gov'),[f,g.is_visible('#gov')]);shot(g,nm+'-bar');js(g,'#aoff')
  # the sheet of memorising; the band whole; words without roots
  g.goto(U+'#a112-1');g.reload();g.wait_for_timeout(2200);t('no roots under the words, one height',g.evaluate("!document.querySelector('#ay .w u')"));z=g.evaluate("(()=>{const r=document.querySelector('.sura .bnd').getBoundingClientRect();return[r.left,r.right,innerWidth]})()");t('the band of the surah is whole',z[0]>=0 and z[1]<=z[2],z)
  js(g,'#a112-1 .pla');g.wait_for_function("document.querySelector('#ay .rd')",timeout=40000);g.wait_for_timeout(700);shot(g,nm+'-hear');js(g,'#aoff');js(g,'#a112-1 .mo');js(g,'[data-do=hz]');g.wait_for_timeout(900);shot(g,nm+'-hifz')
  # word page, tie card, answer
  g.goto(U+'#a2-9');g.reload();g.wait_for_timeout(2200);js(g,'#a2-9 [data-w]');g.wait_for_timeout(300);js(g,'#shC');g.wait_for_timeout(2200);t('word page opens',g.is_visible('#tct button'));shot(g,nm+'-word');js(g,'#x');g.wait_for_timeout(500)
  g.goto(U+'#a2-9');g.reload();g.wait_for_timeout(2000);js(g,'#nav [data-s=reflect]');g.wait_for_timeout(600);g.evaluate("document.querySelector('#reflect [data-wo]').click()");g.wait_for_timeout(600);g.locator('#fs textarea').fill('คำตอบของฉัน');js(g,'#fx');g.wait_for_timeout(900);col=g.evaluate("getComputedStyle(document.querySelector('#reflect .wrt span')).color");t('the answer is green',col in('rgb(63, 112, 85)','rgb(151, 201, 166)'),col);g.evaluate("document.querySelector('#reflect .wrt').scrollIntoView({block:'center'})");g.wait_for_timeout(300);shot(g,nm+'-ans')
  c.close()
done()
