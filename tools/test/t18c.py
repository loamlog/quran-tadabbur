"""Round 18, 3: the division by story: contents, range, grounds on both pages, old ranges. SHOT=dir keeps pictures"""
from h import *
D=os.environ.get('SHOT');shot=lambda g,n:D and g.screenshot(path=f'{D}/{n}.png')
import json
T=json.load(open(R+'/data/topics.json'));t('data',len(T['g'])==114 and len(T['u'])==882 and T['t'][0]=='1:1' and set(x[0] for x in T['u'])<=set(T['t']))
for nm,w,h,sch in[('phone',393,852,'light'),('tablet',1180,820,'light'),('phone-dark',393,852,'dark'),('tablet-dark',1180,820,'dark')]:
  print(nm);c=ctx(w,h,scheme=sch);g=page(c,'#a12-4')
  L=lambda:g.evaluate("JSON.parse(localStorage['td-listen']||'{}')")
  # an older choice of a range, and the grounds always on
  g.evaluate("s=>{const L=JSON.parse(localStorage['td-listen']||'{}');localStorage['td-listen']=JSON.stringify({...L,v:L.v||8,rg:'part',from:'12:5',to:'12:8'});const V=JSON.parse(localStorage['td-view']||'{}');localStorage['td-view']=JSON.stringify({...V,mu:{...V.mu,tint:2},...(s=='dark'?{th:'dark'}:{})})}",sch);g.reload();g.wait_for_timeout(2600)
  t('an older range is kept as it was',L()['from']=='12:5' and L()['to']=='12:8',L())
  z=g.evaluate("[...document.querySelectorAll('#ay .aya')].map(d=>[d.dataset.a,d.dataset.tn,getComputedStyle(d).backgroundColor])");by={k:int(v) for k,v,_ in z};t('reading page: each topic its own ground',all(v for _,v,_ in z) and by['12:3']//4!=by['12:4']//4 and len({b for *_,b in z})>=2,z);shot(g,nm+'-read')
  js(g,'#ttl');g.wait_for_timeout(400);js(g,'#tabs [data-t=t]');g.wait_for_timeout(700);z=g.evaluate("(()=>{const L=document.querySelector('#list'),h=L.querySelector('.here'),r=h?.getBoundingClientRect();return[L.querySelectorAll('.tpg').length,h?.textContent,r&&r.top>0&&r.bottom<innerHeight,L.scrollWidth<=L.clientWidth,document.querySelector('#tabs').scrollWidth<=document.querySelector('#tabs').clientWidth]})()")
  t('contents: every surah, here in sight, nothing cut',z[0]==115 and ('ความฝัน' in z[1] or 'คุณลักษณะ' in z[1]) and z[2] and z[3] and z[4],z);shot(g,nm+'-toc')
  g.fill('#find','อียิปต์');g.wait_for_timeout(1500);t('found by words of the title',g.locator('#list .tp').count()>=1,g.locator('#list .tp').count());shot(g,nm+'-find')
  js(g,'#list .tp[data-a="12:21"]');g.wait_for_timeout(1500);t('a topic opens at its first ayah',g.evaluate("JSON.parse(localStorage['td-last'])") in(237,238) ,g.evaluate("localStorage['td-last']"))
  # the range sheet and the mushaf
  js(g,'#bMu');g.wait_for_function('window.mushaf',timeout=60000);drawn(g,g.evaluate('mushaf.m.page'));g.wait_for_timeout(1200);z=g.evaluate("(()=>{const p=mushaf.m._.ready.get(mushaf.m.page);return p.tg&&new Set(p.tg.map(b=>b.t)).size})()");t('mushaf: the same grounds',z and z>=1,z);shot(g,nm+'-mushaf')
  g.evaluate("localStorage['td-listen']=JSON.stringify({...JSON.parse(localStorage['td-listen']),rg:'part'})");g.close();g=page(c,'#a12-21');g.wait_for_timeout(1200);js(g,'#mhs');g.wait_for_selector('#dp .pts:not(.ways) button');g.wait_for_timeout(400)
  z=g.evaluate("[...document.querySelectorAll('#dp .tph')].map(e=>e.textContent)");t('range: parts stand under their topic',len(z)>=2 and 'ฟิตนะฮ์จากภรรยาของกษัตริย์อียิปต์' in z,z);g.evaluate("document.querySelector('#dp .tph').scrollIntoView({block:'center'})");shot(g,nm+'-parts')
  js(g,'#dp [data-v=ruku],#dp [data-lv2=ruku]') if g.locator('#dp [data-v=ruku]').count() else g.click('#dp button:text-is("เรื่อง")');g.wait_for_timeout(400);js(g,'#dp [data-tpk="12:21"]');g.wait_for_timeout(400);z=L();t('range: a topic chosen whole',[z['rg'],z['from'],z['to']]==['ruku','12:21','12:35'],z);shot(g,nm+'-topics')
  c.close()
done()
