"""Round 18, 5: the search page. SHOT=dir"""
from h import *
D=os.environ.get('SHOT');shot=lambda g,n:D and g.screenshot(path=f'{D}/{n}.png')
for nm,w,h,sch in[('phone',393,852,'light'),('small',360,640,'light'),('tablet',1180,820,'light'),('flat',780,346,'light'),('upright',820,1180,'light'),('phone-dark',393,852,'dark'),('tablet-dark',1180,820,'dark')]:
  print(nm);c=ctx(w,h,scheme=sch);g=page(c,'#a12-4');js(g,'#bFind');g.wait_for_timeout(900);shot(g,nm+'-sk0')
  g.fill('#skq','อดทน');g.wait_for_function("document.querySelector('#skt [data-ss=tf]')&&document.querySelector('#skt [data-ss=tp]')",timeout=30000);g.wait_for_timeout(700);shot(g,nm+'-sk1')
  z=g.evaluate("(()=>{const L=document.querySelector('#skl');return[L.scrollWidth-L.clientWidth,[...L.querySelectorAll('button')].filter(b=>b.getBoundingClientRect().height<40).length,L.querySelectorAll('.skc').length,L.querySelectorAll('mark').length]})()");t('fits, all easy to press, in cards',z[0]<=0 and z[1]==0 and z[2]>=3 and z[3]>5,z)
  z=g.evaluate("[...document.querySelectorAll('#skl [data-sk=th] span,#skl [data-sk=tf] span')].filter(e=>!e.querySelector('mark')).length");t('every piece shows the word found',z==0,z)
  js(g,'#skt [data-ss=gd]');g.wait_for_timeout(400);z=g.evaluate("(()=>{const r=document.querySelector('#skt .on').getBoundingClientRect(),q=document.querySelector('#sk').getBoundingClientRect();return[r.left>=q.left,r.right<=q.right]})()");t('the source chosen is in sight',all(z),z)
  js(g,'#skt [data-ss=tp]');g.wait_for_timeout(300);k=g.evaluate("document.querySelector('#skl .skp small').textContent").split()[-1].split('–')[0];js(g,'#skl .skp');g.wait_for_timeout(1800);t('a topic opens at its ayah',not g.evaluate("document.querySelector('#sk').open") and g.locator('#a'+k.replace(':','-')).count()==1,k)
  g.go_back();g.wait_for_timeout(1200);t('back returns to the same results',g.evaluate("document.querySelector('#sk').open&&document.querySelector('#skq').value")=='อดทน')
  g.fill('#skq','');g.wait_for_timeout(400);t('what was looked for is kept','อดทน' in g.inner_text('#skl .skc'));g.fill('#skq','2:255');g.wait_for_timeout(700);js(g,'#skl [data-sj]');g.wait_for_timeout(1500);t('a place typed opens',g.locator('#a2-255').count()==1);c.close()
done()
