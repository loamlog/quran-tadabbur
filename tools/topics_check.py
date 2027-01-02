"""Looks over data/topics.json and data/kinds.json and changes nothing. python3 tools/topics_check.py
Every surah, every level: ayat in no story, ayat in two, chapters that leave ayat of their story out, limits outside the surah, the same title twice side by side, and that the kinds fit. Ends with 1 if something is there that docs/topics-check.md does not know yet."""
import json,os,sys
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..');J=lambda p:json.load(open(os.path.join(R,p)))
T,K,S=J('data/topics.json'),J('data/kinds.json'),J('data/meta.json')['sur'];bad=[]
KNOWN={('none','9:124-129'),('two','21:8-8'),('none','21:92-95'),('chapters','21:48-50')}
runs=lambda A:[] if not A else[(lambda L:L)(r)for r in(lambda A:[(a,b)for a,b in zip([x for i,x in enumerate(A)if not i or A[i-1]!=x-1],[x for i,x in enumerate(A)if i==len(A)-1 or A[i+1]!=x+1])])(A)]
def look(s,L,lo,hi,top):
  n={a:0 for a in range(lo,hi+1)};was=None
  for t,a,b,sub in L:
    if a<lo or b>hi or a>b:bad.append(('limits',f'{s}:{a}-{b}'));continue
    if t:
      for x in range(a,b+1):n[x]+=1
      if t==was:bad.append(('twice',f'{s}:{a}-{b}'))
    was=t
    if sub:look(s,sub,a,b,0)
  bad.extend(('none'if top else'chapters',f'{s}:{a}-{b}')for a,b in runs([x for x in n if not n[x]]));bad.extend(('two',f'{s}:{a}-{b}')for a,b in runs([x for x in n if n[x]>1]))
for s in range(1,115):look(s,T['g'][str(s)],1,S[s-1][2],1)
U={u for u,_ in T['u']};bad+=[('kind of no story',u)for u in K['e']if u not in U]
new=[x for x in bad if x not in KNOWN];print('surahs 114, stories',len(U));[print('  ',*x,'' if x in KNOWN else'  <- NEW')for x in bad];[print('   mended',*x)for x in KNOWN-set(bad)];sys.exit(bool(new))
