"""Round 15, part A: what comes up is small, light and of clear glass; no line under the kept ayah. python3 t15.py"""
from h import *
from PIL import Image
import io
PT={'light':('light',''),'sepia':('light','sepia'),'dark':('dark','')}
lum=lambda c:sum(k*(v/12.92 if v<=.03928 else((v+.055)/1.055)**2.4) for k,v in zip((.2126,.7152,.0722),[x/255 for x in c[:3]]))
con=lambda a,b:(max(lum(a),lum(b))+.05)/(min(lum(a),lum(b))+.05)
rgb=lambda g,v:g.evaluate("v=>{const e=document.createElement('canvas').getContext('2d',{willReadFrequently:true}),d=document.createElement('i');d.style.color=v;document.body.append(d);e.fillStyle=getComputedStyle(d).color;d.remove();e.fillRect(0,0,1,1);return[...e.getImageData(0,0,1,1).data]}",v)
def ground(g,q):
  """the worst ground under the words of q, whatever lies behind the glass"""
  g.evaluate("q=>{const s=document.head.appendChild(document.createElement('style'));s.id='hh';s.textContent=q+'>*{visibility:hidden!important}'}",q);g.wait_for_timeout(120);b=box(g,q);im=Image.open(io.BytesIO(g.screenshot(clip=dict(x=b[0]+6,y=b[1]+6,width=b[2]-b[0]-12,height=b[3]-b[1]-12)))).convert('RGB');g.evaluate("document.querySelector('#hh').remove()")
  P={c for _,c in im.getcolors(1<<20)};return min(P,key=lum),max(P,key=lum)
def read(g,n,q,vs=('var(--ink)','var(--rose)','var(--mute)')):
  lo,hi=ground(g,q);z=[round(min(con(rgb(g,v),lo),con(rgb(g,v),hi)),2) for v in vs];t(n+': every word on it reads, 4.5 and up',min(z)>=4.5,z)
for name,w,h in(('phone',393,760),('small',360,640),('side',760,360),('tablet',820,1180)):
  for pn,(sch,pa) in PT.items():
    if name!='phone' and pn!='light': continue
    print(name,pn);c=ctx(w,h,scheme=sch);pa and c.add_init_script("document.documentElement&&(document.documentElement.dataset.paper='sepia')");g=page(c,'#a18-28');pa and g.evaluate("document.documentElement.dataset.paper='sepia'")
    tp=lambda q:(lambda b:(g.touchscreen.tap((b[0]+b[2])/2,(b[1]+b[3])/2),g.wait_for_timeout(450)))(box(g,q))
    tp('#a18-28 .mo');b=box(g,'#ays');z=g.evaluate("[...document.querySelectorAll('#ays button')].map(e=>{const s=getComputedStyle(e);return[e.offsetHeight,parseFloat(s.fontSize),+s.fontWeight,e.scrollWidth<=e.clientWidth,e.innerText.trim().length]})")
    t('the menu: about half of a phone at most, no more than 40% of its height',b[2]-b[0]<=(w*.53 if w<w+1 and w>=393 else 210) and (h<600 or b[3]-b[1]<=max(h*.4,290)),b)
    t('its rows: 40px to touch, 14px light words, all named, none cut',all(x[0]>=40 and x[1]==14 and x[2]==400 and x[3] and x[4] for x in z),z);read(g,'the menu','#ays')
    t('glass where it can be drawn','blur' in g.evaluate("getComputedStyle(document.querySelector('#ays')).backdropFilter"))
    tp('#ays [data-do=g-share]');b=box(g,'#ays');t('its second part whole on the screen',b[0]>=11 and b[1]>=11 and b[3]<=h-11 and g.evaluate("document.querySelector('#ays').scrollHeight<=document.querySelector('#ays').clientHeight+1"),b);g.keyboard.press('Escape');g.wait_for_timeout(600)
    tp('#a18-28 .mo');tp('#ays [data-do=t-tf]');g.wait_for_timeout(500);js(g,'#a18-28 .mo');g.wait_for_timeout(400);t('what is open is rose, the rest is not',g.evaluate("[...document.querySelectorAll('#ays [aria-pressed=true]')].map(e=>e.dataset.do).join()")=='t-tf' and g.evaluate("getComputedStyle(document.querySelector('#ays [data-do=t-tf]')).color!=getComputedStyle(document.querySelector('#ays [data-do=t-vc]')).color"));js(g,'#ays [data-do=t-tf]');g.wait_for_timeout(700)
    g.evaluate("document.querySelector('#a18-28').scrollIntoView()");js(g,'#a18-28 [data-w]');g.wait_for_timeout(500);read(g,'the label of a word','#sheet')
    js(g,'#a18-28 .no');g.wait_for_timeout(500);read(g,'a notice','#toast');js(g,'#bView');g.wait_for_timeout(400);q=box(g,'#toast button');t('a notice stays in sight and in reach over a sheet opened after it',g.evaluate("([x,y])=>!!document.elementFromPoint(x,y)?.closest('#toast button')",[(q[0]+q[2])/2,(q[1]+q[3])/2]),q);js(g,'[data-vx]');g.wait_for_timeout(500);t('and after it is closed',g.evaluate("document.querySelector('#toast').parentNode==document.body&&document.querySelector('#toast').offsetHeight>0"));t('no line under the kept ayah, its own line kept',not g.locator('.kpl').count() and g.evaluate("getComputedStyle(document.querySelector('#a18-28')).borderBottomColor==getComputedStyle(document.querySelector('#a18-29')).borderBottomColor"))
    js(g,'#bMu');drawn(g,297);g.wait_for_timeout(1300);g.evaluate("mushaf.m.clear()");K=('18:30',2) if h>500 else ('18:28',4);hold(g,wordpt(g,*K));z=g.evaluate("[...document.querySelectorAll('#mtip button')].map(e=>[e.innerText.trim(),e.offsetHeight,e.offsetWidth])");t('the label of an ayah on the mushaf: each tool has its name',[x[0] for x in z]==['ฟัง','คั่น' if h>500 else 'เอาออก','ความหมาย','ซ่อน'] and min(x[1] for x in z)>=44 and min(x[2] for x in z)>=44,z);b=box(g,'#mtip');t('whole on the page',b[0]>=0 and b[2]<=w and b[1]>=0,b);read(g,'it','#mtip')
    t('no glass on the paper, nor behind the text',g.evaluate("[...document.querySelectorAll('#mub,#mub *,#ay,#ay *,#scroll')].filter(e=>getComputedStyle(e).backdropFilter!='none'&&!['mtip','sheet'].includes(e.id)).length")==0)
    c.close()
done()
