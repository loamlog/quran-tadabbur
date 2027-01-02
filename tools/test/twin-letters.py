"""Letters lit in the browser: the shapes stay as they were, in every colour and width; the Thai that answers them; hiding a letter; the group and its meanings; there and back. python3 tools/test/twin-letters.py"""
from h import *
import io,os
from unicodedata import normalize as NF
from PIL import Image,ImageChops,ImageFilter
ev=lambda g,x:g.evaluate(x);W=lambda g,m=300:g.wait_for_timeout(m)
def go(g,a,b=None):g.evaluate("([a,b])=>TWN.open(a,b)",[a,b]);g.wait_for_function("k=>document.querySelector('.xstage [data-v=\"'+k+'\"] .xth')",arg=a,timeout=20000);W(g,500)
CASES=[('6:151','17:31'),('2:58','7:161'),('26:154','26:186'),('16:66','23:21'),('19:15','19:33'),('2:136','3:84'),('2:61','3:112'),('2:61','3:21'),('2:61','4:155')]
LIT="k=>[...document.querySelectorAll('.xstage [data-v=\"'+k+'\"] .plain .xp[data-d]')].filter(e=>e.dataset.d).map(e=>e.dataset.d.split(',').map(q=>e.textContent.slice(...q.split('-'))).join('+'))"
TXT="""async()=>{const M={};for(let i=0;i<31;i++){const q=await fetch('data/q'+i+'.json').then(r=>r.json());for(const p in q)for(const a of q[p])M[a.k]=a}return[...document.querySelectorAll('.xstage .plain [data-w]')].every(e=>e.textContent==M[e.closest('article').dataset.v].w[e.dataset.w][0]&&e.childNodes.length==1)}"""
def ink(g):
  B=g.query_selector('.xstage').bounding_box();return Image.open(io.BytesIO(g.screenshot(clip={'x':B['x'],'y':max(52,B['y']),'width':B['width'],'height':min(B['height'],g.viewport_size['height']-130)}))).convert('RGB')
def shape(im,bg):return ImageChops.difference(im,Image.new('RGB',im.size,bg)).convert('L').point(lambda v:255 if v>40 else 0)
for w,h,sch,pap in[(390,844,'light',''),(390,844,'dark',''),(390,844,'light','sepia'),(320,640,'light',''),(820,1180,'light',''),(1440,900,'light','')]:
  c=ctx(w,h,w<1400,sch);g=page(c,'#a6-151');g.wait_for_function("window.TWN");pap and ev(g,f"document.documentElement.dataset.paper='{pap}'");print(w,sch,pap)
  for a,b in CASES:
    go(g,a,b);on=ink(g);R=ev(g,"[...document.querySelectorAll('.xstage [data-w]')].map(e=>{const g=document.createRange();g.selectNodeContents(e);const r=g.getBoundingClientRect();return[r.left,r.top,r.width].map(v=>v.toFixed(1))}).join()");ev(g,"window._H=[...document.querySelectorAll('[data-ink]')].map(e=>[e,e.dataset.ink]);_H.forEach(([e])=>e.removeAttribute('data-ink'))");W(g,120);off=ink(g);same=R==ev(g,"[...document.querySelectorAll('.xstage [data-w]')].map(e=>{const g=document.createRange();g.selectNodeContents(e);const r=g.getBoundingClientRect();return[r.left,r.top,r.width].map(v=>v.toFixed(1))}).join()");ev(g,"_H.forEach(([e,v])=>e.dataset.ink=v)")
    bg=off.getpixel((1,1));A,B=shape(on,bg),shape(off,bg);fat=lambda q:q.filter(ImageFilter.MaxFilter(5));d=sum(sum(1 for v in ImageChops.subtract(p,fat(q)).tobytes() if v) for p,q in((A,B),(B,A)));n=sum(1 for v in B.tobytes() if v);lit=sum(1 for v in b''.join(ch.tobytes() for ch in ImageChops.difference(on,off).split()) if v>25)
    t(f'{a} {b}: same shapes ({d} of {n} dots), same lines, some lit',d==0 and same and (lit>20 or not ev(g,"!!document.querySelector('.xstage [data-ink]')")),(d,n,lit,same))
  c.close()
c=ctx(390,844);g=page(c,'#a6-151');g.wait_for_function("window.TWN")
WANT={('6:151','17:31'):(['كُ','هُ'],['هُ','كُ']),('26:154','26:186'):([],['وَ']),('2:136','3:84'):(None,['لۡ','وَ']),('16:66','23:21'):(['هِۦ'],['هَا'])}
for a,b in CASES:
  go(g,a,b);t(f'{a} {b}: the text letter for letter, nothing inside a word',ev(g,TXT))
  if(a,b) in WANT:
    for k,z in zip((a,b),WANT[a,b]):
      if z is not None:L=g.evaluate(LIT,k);t(f'  {k} lit {z}',L==z,L)
go(g,'6:151','17:31');q="k=>[...document.querySelectorAll('.xstage [data-v=\"'+k+'\"] .xth .k4:not(.k6)')].map(e=>e.textContent.replace(/\\u200b/g,''))"
t('Thai: only who is meant',g.evaluate(q,'6:151')==['พวกเจ้า','พวกเขา'] and g.evaluate(q,'17:31')==['พวกเขา','พวกเจ้า'],[g.evaluate(q,'6:151'),g.evaluate(q,'17:31')])
ev(g,"document.querySelector('.xstage [data-v=\"6:151\"] .plain .xp').click()");W(g);t('touch the Arabic: its Thai and the other ayah light',ev(g,"document.querySelectorAll('.xth .hit').length")>=2);ev(g,"document.querySelector('.xstage [data-v=\"17:31\"] .xth .k4').click()");W(g);t('touch the Thai: its Arabic lights',ev(g,"!!document.querySelector('.xstage [data-v=\"17:31\"] .plain .hit')"))
go(g,'6:151','17:31');g.click('[data-r=hide]');W(g,600);t('one letter is hidden, the rest of the word is read',ev(g,"[...document.querySelectorAll('.xstage [data-ink=hid]')].map(e=>e.textContent.slice(...e.dataset.d.split('-'))).join()")=='كُ,هُ,هُ,كُ' and ev(g,"[...document.querySelectorAll('.xhid .plain .xp')].every(e=>getComputedStyle(e).getPropertyValue('--ig').includes('transparent'))"));ev(g,"document.querySelector('.xhid .plain .xp').click()");W(g);t('a touch uncovers it with its Thai',ev(g,"document.querySelectorAll('.xstage [data-ink=hid]').length==3&&document.querySelectorAll('.xstage [data-ink=see]').length==1&&!!document.querySelector('.xth .xsee')"))
go(g,'26:154','26:186');g.click('[data-r=hide]');W(g,500);t('a letter that is only on one side does not give itself away',ev(g,"!document.querySelector('[data-ink=hid]')&&document.querySelectorAll('.xhid .plain .k2').length==2&&!document.querySelector('.xhid .xp')"))
go(g,'2:61','3:112');g.click('[data-r=gm]');W(g,200);t('meanings put away with one key',ev(g,"[...document.querySelectorAll('.xgc i,.xth1')].every(e=>!e.offsetWidth)&&document.querySelectorAll('.xgr [data-r=gm]').length==1"));g.click('[data-r=gm]');W(g,200)
t('every phrase is the notebook\'s own',ev(g,"""(async()=>{const M={};for(let i=0;i<31;i++){const q=await fetch('data/q'+i+'.json').then(r=>r.json());for(const p in q)for(const a of q[p])M[a.k]=a.th.replace(/ *\\[\\d+\\]/g,'')}return[...document.querySelectorAll('.xgf>div')].every(d=>{const s=d.querySelector('.xth1'),b=d.querySelector('[data-k]');return s.querySelector('em')||M[b.dataset.k].replace(/[\\u200b\\u2060]/g,'').includes(s.textContent.replace(/[\\u200b\\u2060]/g,''))})})()"""))
t('2:61 3:112 3:21 4:155 one set, the whole phrase of each',NF('NFC',ev(g,"[...document.querySelectorAll('.xgw')].map((r,i)=>[...r.querySelectorAll(':scope>.xgc bdi')].map(b=>b.textContent).join(' ').replace(/[\u06da]/g,'')).join('/')"))==NF('NFC','وَيَقۡتُلُونَ ٱلنَّبِيِّـۧنَ بِغَيۡرِ ٱلۡحَقِّ …/وَيَقۡتُلُونَ ٱلۡأَنۢبِيَآءَ بِغَيۡرِ حَقّٖ …/وَيَقۡتُلُونَ ٱلنَّبِيِّـۧنَ بِغَيۡرِ حَقّٖ …/وَقَتۡلِهِمُ ٱلۡأَنۢبِيَآءَ بِغَيۡرِ حَقّٖ …'))
COL="(()=>[...document.querySelectorAll('.xgw')].map(r=>[...r.querySelectorAll(':scope>.xgc[data-g]')].map(e=>(e.className.match(/xf(\\d)/)||[,'-'])[1]).join('')).join(' '))()"
t('2:61 3:112 3:21 4:155: one word one colour, what is not like the rest is the rose',ev(g,COL)=='00-1 01-0 00-0 11-0',ev(g,COL))
POS="[...document.querySelectorAll('.xgr bdi')].map(e=>{const r=e.getBoundingClientRect();return[r.left,r.top,r.width].map(v=>v.toFixed(1))}).join()"
p0=ev(g,POS);g.click('.xgw >> nth=1 >> .xgc.xf1');W(g);t('a word touched: its like and its Thai lit, the other form still to be seen, the rest steps back, nothing moves',ev(g,"(()=>{const S=document.querySelector('.xgs[data-on]'),q=s=>S.querySelectorAll(s);return q('.xgw>.on').length==2&&q('.xgw>.alt').length==2&&[...q('.xth1 .on')].length==2&&[...q('.xgw>.alt')].every(e=>getComputedStyle(e).opacity=='1')})()") and p0==ev(g,POS))
g.click('.xgw >> nth=1 >> .xgc.xf1');W(g);t('touched again: as it was',ev(g,"!document.querySelector('.xgs[data-on],.xgr .on,.xgr .alt')") and p0==ev(g,POS));g.click('.xth1 [data-g] >> nth=1');W(g);t('from the Thai to the Arabic',ev(g,"!!document.querySelector('.xgw>.on')&&!document.querySelector('.xvw')"));g.click('.xth1 [data-g] >> nth=1');W(g)
OVER="[...document.querySelectorAll('.xgw')].flatMap(r=>{const B=[...r.querySelectorAll('bdi')].map(b=>{const g=document.createRange();g.selectNodeContents(b);return g.getBoundingClientRect()});return B.slice(1).filter((q,i)=>Math.abs(q.top-B[i].top)<9&&q.right>B[i].left+1)}).length"
t('words answer each other in straight columns',ev(g,"(()=>{const R=[...document.querySelectorAll('.xgw')].map(r=>[...r.querySelectorAll(':scope>.xgc')].map(b=>{const q=b.getBoundingClientRect();return(q.left+q.right)/2}));return R.every(r=>r.every((x,i)=>Math.abs(x-R[0][i])<2))})()"))
go(g,'4:155','3:181');t('no word runs into the next',ev(g,OVER)==0);go(g,'2:61','3:112')
ev(g,"(()=>{const e=document.querySelectorAll('.xgf [data-r=vw]')[3];twb.scrollTop+=e.getBoundingClientRect().top-300})()");W(g);y=ev(g,'twb.scrollTop');g.click('.xgf [data-r=vw] >> nth=3');W(g,900);t('an ayah with what stands around it',ev(g,"document.querySelectorAll('.xst3 .xnb').length")==2);g.go_back();W(g,900);t('Back: the same line',abs(ev(g,'twb.scrollTop')-y)<2,(y,ev(g,'twb.scrollTop')))
c.close()
# a browser that cannot light letters: whole words as before
c=ctx(390,844);c.add_init_script("const was=CSS.supports.bind(CSS);CSS.supports=(a,b)=>/background-clip/.test(a)?false:was(a,b)");g=page(c,'#a6-151');g.wait_for_function("window.TWN");go(g,'6:151','17:31');t('without it: the whole word is lit',ev(g,"!twn.classList.contains('xhl')&&getComputedStyle(document.querySelector('.plain .xp')).color==getComputedStyle(document.querySelector('.plain .k2')).color"));g.click('[data-r=hide]');W(g);t('and the whole word is hidden',ev(g,"getComputedStyle(document.querySelector('.xhid .plain .k4')).color")=='rgba(0, 0, 0, 0)');c.close()
# groups of every make, a sample of the whole Quran: the room opens, nothing runs over, nothing is wider than the room
import json,random
T=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../data/twin.json')))['r'];random.seed(3);K=random.sample([(k,v[0][0]) for k,v in T.items() if sum(r[1] in 'onfp' for r in v)>1],90)
for w in(390,820):
  c=ctx(w,844);g=page(c,'#a6-151');g.wait_for_function("window.TWN");B=[]
  for a,b in K:
    try:go(g,a,b)
    except Exception:B.append((a,'does not open'));continue
    r=ev(g,"["+OVER+",twb.scrollWidth-twb.clientWidth]");r!=[0,0] and B.append((a,r))
  t(f'{w}: {len(K)} groups open, no word over another',not B,B);c.close()
done()
