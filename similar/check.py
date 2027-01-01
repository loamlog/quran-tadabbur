"""Every link between ayat must name its source and the place in it, and point at words that exist. python3 similar/check.py [folder]"""
import json,sys,os
H=os.path.dirname(os.path.abspath(__file__));D=sys.argv[1] if len(sys.argv)>1 else H
L=lambda f:json.load(open(f,encoding='utf-8'))
N={a[0]:len(a[1]) for a in L(H+'/../data/words.json')[1:]};S=L(D+'/sources.json');K=L(D+'/links.json');bad=[];seen=set()
for s,v in S.items():
  for f in('title','author','edition','use'):
    if not str(v.get(f,'')).strip(): bad.append(f'source {s}: no {f}')
for i,x in enumerate(K,1):
  k=x.get('k',[]);e=lambda m:bad.append(f'link {i} {k}: {m}')
  if len(k)<2 or len(set(k))<len(k): e('needs two different ayat or more')
  if [a for a in k if a not in N]: e('no such ayah')
  if x.get('src') not in S: e('source not named')
  if not str(x.get('at','')).strip(): e('no place in the source')
  if x.get('th') and not x.get('ar'): e('a translation without the original')
  w=x.get('w')
  if w is not None and (len(w)!=len(k) or any(a in N and not(len(r)==2 and 1<=r[0]<=r[1]<=N[a]) for a,r in zip(k,w))): e('words outside the ayah')
  if set(x)-{'k','w','src','at','kind','ar','th','by'}: e('unknown field')
  t=(tuple(sorted(k)),x.get('src'),str(x.get('at')))
  if t in seen: e('twice')
  seen.add(t)
print(*bad,sep='\n');print(len(S),'sources',len(K),'links',len(bad),'bad');sys.exit(bool(bad))
