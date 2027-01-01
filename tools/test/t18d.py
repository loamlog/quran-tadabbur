"""Round 18, 4: the owner's Thai names everywhere, old names still found, nothing cut. SHOT=dir"""
from h import *
import json
D=os.environ.get('SHOT');M0=json.load(open(R+'/data/meta.json'))['sur'];t('names',len(M0)==114 and M0[1][1]=='อัลบะเกาะเราะฮ์' and M0[11][1]=='ยูสุฟ' and M0[11][4]=='ยูซุฟ')
for w,h in((360,740),(1180,820)):
  c=ctx(w,h);g=page(c,'#a12-4');t('head',g.evaluate("document.querySelector('#ttl').innerText").startswith('ยูสุฟ'),g.evaluate("document.querySelector('#ttl').innerText"))
  js(g,'#ttl');g.wait_for_timeout(400);js(g,'#tabs [data-t=s]');g.wait_for_timeout(300)
  z=g.evaluate("[...document.querySelectorAll('#list .sr span')].filter(e=>e.scrollWidth>e.clientWidth+1).length");t('no name cut',z==0 and g.locator('#list .sr').count()==114,z)
  for q,n in(('ยูซุฟ',12),('ยูสุฟ',12),('อัล-ฟาติฮะฮ์',1),('อัลฟาติหะฮ์',1),('กุเรช',106),('กุร็อยช์',106),('الكهف',18)):
    g.fill('#find',q);g.wait_for_timeout(450);z=g.evaluate("[...document.querySelectorAll('#list .sr button[data-a]')].map(b=>b.dataset.a)");t('found: '+q,f'{n}:1' in z,z)
  miss=[]
  for i,x in enumerate(M0):
    for q in x[1:2]+x[4:]:
      g.fill('#find',q);g.wait_for_timeout(215)
      if not g.locator(f'#list .sr button[data-a="{i+1}:1"]').count(): miss.append(q)
    if w>400: break
  t('every surah by both names',not miss,miss);c.close()
done()
