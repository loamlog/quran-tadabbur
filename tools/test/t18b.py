"""Round 18, 2: the 94 places of the divine names. Each is the word it should be in our text, in Quran Engine's own word file (the net), and coloured on both pages. SHOT=dir"""
from h import *
import json,re,urllib.request,concurrent.futures as cf,unicodedata as un
SHO=os.environ.get('SHOT');shot=lambda g,n:SHO and g.screenshot(path=f'{SHO}/{n}.png')
src=open(R+'/tools/mushaf/names_next.py').read().split("if '--take'")[0].replace('__file__',repr(R+'/tools/mushaf/names_next.py'));n={};exec(src,n)
N=[(k,j,nm) for nm,L in n['NEXT'].items() for k,j in L]
pg={a['k']:(int(p),a) for i in range(31) for p,A in json.load(open(R+f'/data/q{i}.json')).items() for a in A}
J=json.load(open(R+'/mushaf/names.json'));base=lambda s:''.join({'ٱ':'ا','أ':'ا','إ':'ا','آ':'ا','ى':'ي'}.get(c,c) for c in un.normalize('NFC',s) if un.category(c)=='Lo')
get=lambda p:json.loads(urllib.request.urlopen(f'https://cdn.quran.ws/qvp/v0.9.0/{p:03d}.words.json',timeout=60).read())
P0=sorted({pg[k][0] for k,_,_ in N})
with cf.ThreadPoolExecutor(6) as ex: EN={};[EN.update(z) for z in ex.map(get,P0)]
b=[]
for k,j,nm in N:
  w=pg[k][1]['w'];e=EN.get(f'{k}:{j}')
  if [j,nm] not in J['names'][k] or k in J['split'] or not e or base(e['qpc'])!=base(w[j-1][0]) or sum(z.startswith(k+':') for z in EN)!=len(w): b.append((k,j,nm,w[j-1][0],e and e['qpc']))
t('94 places: our word is the word of the mushaf',len(N)==94 and not b,b)
no=[(k,j) for k,j in[z for _,s in n['HELD'] for z in n['p'](s)] if any(x[0]==j for x in J['names'].get(k,[]))];t('the four held ones stay as they were',not no,no)
c=ctx(393,852);g=page(c,'#a112-1');miss=[]
for p in P0:
  K=[(k,j) for k,j,_ in N if pg[k][0]==p];g.evaluate("k=>{location.hash='#a'+k.replace(':','-')}",K[0][0])
  try: g.wait_for_function("k=>document.querySelector('#a'+k.replace(':','-'))&&document.querySelector('#ay .nA,#ay .nN')",arg=K[0][0],timeout=9000);g.wait_for_timeout(250)
  except Exception: pass
  miss+=[z for z in K if not g.evaluate("([k,j])=>[...document.querySelectorAll('#a'+k.replace(':','-')+' [data-w]')].some(e=>e.dataset.w.split(',')[1]==j-1&&(e.querySelector('b')||e).classList.contains('nN'))",list(z))]
t(f'reading page: every one is coloured ({len(P0)} pages)',not miss,miss);c.close()
for nm,w,h,sch in[('phone',393,852,'light'),('tablet',1180,820,'light'),('phone-dark',393,852,'dark'),('tablet-dark',1180,820,'dark')]:
  c=ctx(w,h,scheme=sch);g=page(c,'#a8-40');shot(g,'n-'+nm+'-read');js(g,'#bMu');drawn(g,181);g.wait_for_timeout(1200);z=g.evaluate("[6,8,10].map(i=>!!mushaf.m.wordRect('8:40',i))");t(nm+': the mushaf has them',all(z),z);shot(g,'n-'+nm+'-mushaf');c.close()
done()
