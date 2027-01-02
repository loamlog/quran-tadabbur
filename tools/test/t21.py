"""Round 21: the parts of a story in the sheet and the line, the four colours on both pages, data untouched. SHOT=dir keeps pictures"""
from h import *
import json,subprocess;O=os.environ.get('SHOT') or tempfile.mkdtemp()
D0=json.load(open(R+'/data/topics.json'));git=lambda f,v='0fff524':subprocess.check_output(['git','-C',R,'show',v+':'+f])
for f in('data/kinds.json','data/meta.json','mushaf/names.json',*[f'data/q{i}.json' for i in range(31)]):
  if git(f)!=open(R+'/'+f,'rb').read(): t('unchanged '+f,False)
O_=json.loads(git('data/topics.json'));t('stories, titles and limits as before',O_['g']==D0['g'] and O_['u']==D0['u'])
t('text and kinds are byte for byte as before',bad==0)
D=json.load(open(R+'/data/topics.json'));U=[u for u,_ in D['u']];t('2,003 parts in order, each story begins with one',len(D['t'])==2003 and set(U)<=set(D['t']) and [tuple(map(int,x.split(':'))) for x in D['t']]==sorted(tuple(map(int,x.split(':'))) for x in D['t']))
c=ctx(393,852);g=page(c,'#a21-60');js(g,'#atb');g.wait_for_timeout(700)
T=lambda:g.evaluate("document.querySelector('.tps2 p')?.textContent||''")
t('the sheet: which part of the story',T().startswith('ท่อนที่ 2 จาก 4') and '21:58–62' in T(),T());t('a picture of its four parts, this one marked',g.evaluate("[document.querySelectorAll('.tpg2 i').length,[...document.querySelectorAll('.tpg2 i')].findIndex(e=>e.className=='on')]")==[4,1])
if os.environ.get('SHOT'): g.screenshot(path=O+'/part.png')
js(g,'.tps2 button:last-of-type');g.wait_for_timeout(1200);t('the next part: gone there, sheet still open','ท่อนที่ 3 จาก 4' in T() and g.evaluate("document.querySelector('#dp').open"),T())
js(g,'.tps2 button');g.wait_for_timeout(1000);js(g,'.tps2 button');g.wait_for_timeout(1000);t('the first has none before it','ท่อนที่ 1 จาก 4' in T() and g.evaluate("document.querySelector('.tps2 button').disabled"),T())
t('hearing and memorising the whole story are still there',g.locator('.tpx button').count()==2);js(g,'#dp [data-vx]');g.wait_for_timeout(300)
t('reading: the line speaks of no part','ท่อน' not in g.evaluate("document.querySelector('#atb').textContent"))
js(g,'#bEye');g.wait_for_timeout(700);js(g,'#dp [data-mo=eyo]');g.wait_for_timeout(1500);x=g.evaluate("document.querySelector('#atb').textContent");t('memorising: the line says the part','ท่อน 1/4' in x and '21:51–57' in x,x);js(g,'#mdone');g.wait_for_timeout(700);t('memorising over: it is gone again','ท่อน' not in g.evaluate("document.querySelector('#atb').textContent"))
g.evaluate("location.hash='#a21-74'");g.wait_for_timeout(1200);js(g,'#dp[open] [data-vx]') if g.evaluate("document.querySelector('#dp').open") else 0;js(g,'#atb');g.wait_for_timeout(700);t('a story of one part has no row of parts',g.locator('.tps2').count()==0);c.close()
# the same story has the same colour on both pages, and over the turn of a page; nothing wider than the screen
for w,h,s in((360,640,'light'),(852,393,'light'),(820,1180,'dark'),(1180,820,'light')):
  c=ctx(w,h,scheme=s);g=page(c,'#a2-282');js(g,'#atb');g.wait_for_timeout(600);z=g.evaluate("(()=>{const d=document.querySelector('#dpi');return[d.scrollWidth<=d.clientWidth+1,document.documentElement.scrollWidth<=innerWidth+1,document.querySelector('.tpg2').scrollWidth<=document.querySelector('.tpg2').clientWidth+1]})()");t(f'{w}x{h}: 2:282, the sheet fits',all(z),z);js(g,'#dp [data-vx]')
  js(g,'#bMu');g.wait_for_function('window.mushaf',timeout=60000);drawn(g,g.evaluate('mushaf.m.page'));g.wait_for_timeout(600);js(g,'#mtb');g.wait_for_timeout(600);x=g.evaluate("document.querySelector('.tps2 p')?.textContent||''");t(f'{w}x{h}: mushaf, the same sheet','ท่อนที่' in x,x);c.close()
done()
