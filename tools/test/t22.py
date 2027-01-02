"""Round 22: the four choices of colour, on both pages, in the three papers, remembered. SHOT=dir keeps pictures"""
from h import *
import json;O=os.environ.get('SHOT')
def put(g,v):
  js(g,'#bView' if g.evaluate("document.querySelector('#bView').offsetParent!=null") else '#mbl');g.wait_for_timeout(350);js(g,f'#dp [data-mo=tint][data-v="{v}"]');g.wait_for_timeout(450)
shut=lambda g:(js(g,'#dp [data-vx]'),g.wait_for_timeout(400))
tn=lambda g:g.evaluate("[...document.querySelectorAll('#ay .aya')].map(e=>e.dataset.tn??null)");line=lambda g:g.evaluate("document.querySelector('#atb').textContent")
for p,sch in(('rose','light'),('sepia','light'),('dark','dark')):
  c=ctx(393,852,scheme=sch);g=page(c,'#a21-60')
  if p=='sepia':js(g,'#bView');g.wait_for_timeout(300);js(g,'#dp [data-v=sepia]');g.wait_for_timeout(300);shut(g)
  js(g,'#bView');g.wait_for_timeout(300);z=g.evaluate("[[...document.querySelectorAll('#dp [data-mo=tint]')].map(e=>e.dataset.v+(e.classList.contains('on')?'*':'')),document.querySelector('#dpi').scrollWidth<=document.querySelector('#dpi').clientWidth+1]");shut(g);t(p+': four choices, the stories at first',z==[['0','2*','3','4'],True],z)
  S=tn(g);t(p+': stories, one ground through the story',len(set(S))==1 and None not in S,S)
  put(g,3);shut(g);A=tn(g);t(p+': stories and parts, two shades of the one colour',len(set(A))==2 and {int(x)>>2 for x in A}=={2},A);t(p+': the line says the part','ท่อน' in line(g),line(g))
  put(g,4);shut(g);B=tn(g);t(p+': parts alone',set(B)=={'16','17'},B);t(p+': and changes at the same ayat',[x==y for x,y in zip(A,A[1:])]==[x==y for x,y in zip(B,B[1:])])
  if O:g.screenshot(path=f'{O}/{p}4.png')
  g.reload();g.wait_for_selector('#main section.on',state='attached');g.wait_for_timeout(2000);t(p+': remembered',tn(g)==B)
  js(g,'#bMu');g.wait_for_function('window.mushaf',timeout=60000);drawn(g,g.evaluate('mushaf.m.page'));g.wait_for_timeout(1200);pic=[]
  px_=lambda:g.evaluate("(()=>{const o=[];for(const c of document.querySelectorAll('#mu canvas')){if(!c.width)continue;const d=c.getContext('2d')?.getImageData(0,0,c.width,c.height).data;if(!d)continue;let h=0;for(let i=0;i<d.length;i+=404)h=(h*31+d[i]+d[i+1]*3+d[i+2]*7)|0;o.push(h)}return o.join()})()")
  if O:g.screenshot(path=f'{O}/{p}4m.png')
  for v in(4,0,2,3):
    put(g,v)
    if O and v==3:shut(g);g.screenshot(path=f'{O}/{p}3m.png')
    g.wait_for_timeout(500);pic.append(px_())
  t(p+': mushaf, four pages that differ',len(set(pic))==4,pic);c.close()
c=ctx(360,640);g=page(c,'#a2-282');put(g,0);t('360: none shown',set(tn(g))=={None});z=g.evaluate("(()=>{const r=[...document.querySelectorAll('#dp [data-mo=tint]')].map(e=>{const b=e.getBoundingClientRect();return[b.top|0,e.scrollWidth<=e.clientWidth+1,b.right<=innerWidth]});return r})()");t('360: the four in one row, no word cut',len({x[0] for x in z})==1 and all(x[1] and x[2] for x in z),z)
if O:g.evaluate("document.querySelector('#dp [data-mo=tint]').scrollIntoView({block:'center'})");g.screenshot(path=O+'/set.png')
# the choice of before, "while memorising", reads as the stories
g.evaluate("(()=>{const x=JSON.parse(localStorage['td-view']);x.mu.tint=1;localStorage['td-view']=JSON.stringify(x)})()");g.reload();g.wait_for_selector('#main section.on',state='attached');g.wait_for_timeout(2000);t('the old middle choice opens as the stories',None not in tn(g));c.close()
# no two parts that touch look the same, all through the Quran; stories neither
src=open(R+'/index.html',encoding='utf8').read();mk='/* small, and wanted at once when memorising begins */';open('/tmp/old.html','w',encoding='utf8').write(src.replace(mk,'setTimeout(()=>window.T={RK:()=>RK,toneOf,VU},0);'+mk));H.old=True
c=ctx(393,852);g=page(c);g.wait_for_timeout(800);H.old=False
z=g.evaluate("()=>[3,4].map(v=>{T.VU.tint=v;const K=T.RK().t;return K.slice(1).filter((k,i)=>K[i].split(':')[0]==k.split(':')[0]&&T.toneOf(k)!=null&&T.toneOf(k)===T.toneOf(K[i])).length})");t('parts that touch never share a ground',z==[0,0],z);c.close()
done()
