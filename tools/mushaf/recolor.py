import re,subprocess,sys
import numpy as np
from PIL import Image
n=sys.argv[1];K=5
s=open(f'{n}.svg').read();G='rgb(75%, 90.830994%, 75.784302%)'
open('t.svg','w').write(s.replace(G,'rgb(100%, 100%, 100%)'))
o=[]
def bb(d):
  v=list(map(float,re.findall(r'-?\d+\.?\d*',d)));return min(v[::2]),min(v[1::2]),max(v[::2]),max(v[1::2])
ban=[]
for m in re.finditer(r'<path[^>]*>',s):
  t=m.group(0)
  if G not in t: continue
  d=re.search(r' d="([^"]+)"',t).group(1);b=bb(d);w=b[2]-b[0]
  if w>280: o.insert(0,(d,'#f5ebe1','#b99f70',.5))
  elif w>200: ban.append(b);o.append((d,'#ecd6d0','#b48f62',.55))
  elif w<20: o.append((d,'#f4e3da','#bb9c6b',.4))
  else: o.append((d,'#ecd6d0','#b48f62',.5))
open('g.svg','w').write('<svg xmlns="http://www.w3.org/2000/svg" width="382.677" height="547.086" viewBox="0 0 382.677 547.086"><rect width="100%" height="100%" fill="#fcf9f2"/>'+''.join(f'<path fill-rule="evenodd" d="{d}" fill="{f}" stroke="{c}" stroke-width="{w}" stroke-linejoin="round"/>' for d,f,c,w in o)+'</svg>')
open('r.js','w').write("""const {chromium}=require('/opt/npm-tools/node_modules/playwright');(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome'});const p=await b.newPage({viewport:{width:383,height:548},deviceScaleFactor:%d});for(const f of['t','g']){await p.setContent('<body style="margin:0;background:#fff">'+require('fs').readFileSync('/tmp/ai/'+f+'.svg','utf8').replace(/<\\?xml.*?\\?>/,''));await p.waitForTimeout(500);await p.screenshot({path:'/tmp/ai/'+f+'.png'})}await b.close()})()"""%K)
subprocess.run(['node','r.js'],check=True)
T=np.asarray(Image.open('t.png').convert('L')).astype(float)/255;B=np.asarray(Image.open('g.png').convert('RGB')).astype(float)
a=np.clip((1-T)/(1-.13),0,1)[...,None];C=np.zeros_like(B);C[:]=(30,26,23)
hx=lambda h:[int(h[i:i+2],16) for i in(0,2,4)]
C[:int(47*K)]=hx('9a5a64');C[int(499*K):]=hx('7d6248')
for b in ban:C[int((b[1]+1)*K):int((b[3]-1)*K),int(b[0]*K):int(b[2]*K)]=hx('8a4350')
R=(B*(1-a)+C*a).astype('uint8');im=Image.fromarray(R).crop((int(42*K),int(22*K),int(383*K),int(524*K)));im.save('/tmp/s2/mushaf-official-604.png');print(im.size,len(o),ban)
