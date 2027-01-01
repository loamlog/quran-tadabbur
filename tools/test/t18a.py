"""Round 18, 1: the five stops of 60:1 on both pages, and an old profile opened by the new file. /tmp/old.html = the released index.html. SHOT=file keeps a picture"""
from h import *
c=ctx(393,852)
if os.path.exists('/tmp/old.html'): H.old=True;g=page(c,'#a60-1');g.evaluate("localStorage.setItem('td-marks',JSON.stringify({a:{k:'60:1'},p:[549]}))");H.old=False;g.close()
g=page(c,'#a60-1');g.wait_for_timeout(1200)
f=g.evaluate("[...new Set([...document.querySelectorAll('.fld')].map(f=>f.dataset.f).filter(f=>f.startsWith('60:1:')))].sort()");t('reading page: five stops',f==['60:1:10','60:1:17','60:1:26','60:1:32','60:1:41'],f)
if os.path.exists('/tmp/old.html'): t('marks of the old version kept',g.evaluate("JSON.parse(localStorage['td-marks']).p")==[549])
js(g,'#bView');g.wait_for_timeout(500);z=g.evaluate("document.querySelector('#dp .wqd').textContent");t('said to be the app\'s own','60:1' in z and 'แอปนี้เติมเอง' in z);g.keyboard.press('Escape');g.wait_for_timeout(400)
js(g,'#bMu');drawn(g,549);g.wait_for_timeout(1500)
for i,say in((26,'إِن'),(17,None)):
  q=wordpt(g,'60:1',i);g.touchscreen.tap(*q);g.wait_for_timeout(900);z=g.evaluate("document.querySelector('#mtip')?.innerText||''");t(f'mushaf: word {i} tells the stop',('ย้อน' in z or 'หยุด' in z),z)
  if i==26 and os.environ.get('SHOT'): g.screenshot(path=os.environ['SHOT'])
done()
