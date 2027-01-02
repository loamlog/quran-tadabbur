"""python3 km-check.py b01.txt ...    needs km-sheets.txt (and km-extra.txt) beside it. Checks the form and that nothing was left out; it cannot tell whether a meaning is right."""
import re,os,sys,glob
H=os.path.dirname(os.path.abspath(__file__));U={};S={};k=None;sh=''
for l in (l for f in sorted(glob.glob(H+'/km-*.txt')) for l in open(f,encoding='utf-8')):
  if l.startswith('@sheet'):sh=l.split()[1];k=None
  elif l.startswith('@'):k=None
  elif l[0]=='#':k=l[1:].split()[0];U[k]=dict(sha=l.split()[1],ar='',sh=sh);S.setdefault(sh,[]).append(k)
  elif k and l[0]!='!':U[k]['ar']+=re.sub('⟦[^⟧]*⟧','',l)
nz=lambda s:re.sub('[^\u0621-\u064a]','',s);bad=0
def e(*a):
  global bad;bad+=1;print(*a)
for f in sys.argv[1:]:
  T={};c=None
  for n,l in enumerate(open(f,encoding='utf-8'),1):
    l=l.rstrip('\n')
    if not l.strip():continue
    if l[0]=='#':
      z=l[1:].split();c=None
      if z[0] not in U:e(f,n,'no such item',z[0]);continue
      if len(z)<2 or z[1]!=U[z[0]]['sha']:e(f,n,z[0],'sha is not the one in the sheet')
      if z[0] in T:e(f,n,z[0],'twice')
      c=T[z[0]]={x:[] for x in'tbdwx'}
    elif c is None or l[1:2]!=' ' or l[0] not in 'tbdwx':e(f,n,'unknown line',l[:40])
    else:c[l[0]].append(l[2:].strip())
  for k,c in T.items():
    u=U[k];t='\n'.join(c['t'])
    if not t or len(c['b'])!=1:e(k,'needs t, and one b');continue
    a,b=u['ar'].count('{'),t.count('{')
    if a!=b or t.count('}')!=b:e(k,f'{a} quotes in the Arabic, {b} in the Thai')
    if len(c['b'][0])>260:e(k,'b has',len(c['b'][0]),'letters')
    h=len(t)/max(1,len(u['ar']))
    if len(u['ar'])>70 and not .75<h<4:e(k,f'{h:.1f} times as long as the Arabic: something missing or added?')
    if re.search('ฮฺ|ศ็อลลัลลอฮุ|ซอลลัล|⟦',t+c['b'][0]):e(k,'ฮ์ not ฮฺ, ﷺ only, no ⟦⟧')
    for d in c['d']:
      d=d.split('|')
      if len(d)!=4 or not all(re.fullmatch(r'\d+:\d+',x.strip()) for x in d[:2]):e(k,'d: 6:151|17:31|Arabic|Thai')
      elif nz(d[2]) not in nz(u['ar']):e(k,'d: not in the Arabic:',d[2])
  for s in {U[k]['sh'] for k in T}:
    m=[k for k in S[s] if k not in T]
    if m:e(s,'items missing:',*m)
  print(f,len(T),'items')
print(bad,'to mend');sys.exit(bool(bad))
