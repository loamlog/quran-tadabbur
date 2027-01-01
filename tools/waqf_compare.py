"""Our stops (data/waqf.json) against the word times of the same recitation at Quran.com; results in docs/waqf-check.md. Run in an empty folder that holds q1.json ... q114.json, each from
https://api.qurancdn.com/api/qdc/audio/reciters/12/audio_files?chapter=N&segments=true . Nothing in data/ is changed."""
import json
W=json.load(open('/home/claude/quran-tadabbur/data/waqf.json'));N={k:w for k,w,*_ in json.load(open('/home/claude/quran-tadabbur/data/words.json'))[1:]}
S={}
for s in range(1,115):
  for v in json.load(open(f'q{s}.json'))['audio_files'][0]['verse_timings']: S[v['verse_key']]=[x for x in v['segments'] if len(x)==3]
def brk(sg): # [(stop,restart)]
  return [(a[0],b[0]) for a,b in zip(sg,sg[1:]) if b[1]-a[2]>=15 or b[0]<=a[0]]
both=ow=oq=rd=0;D=[]
for k in N:
  if max(x[0] for x in S[k])!=len(N[k]): continue
  A={a:b for a,b in W['w'].get(k,[])};Q={}
  for a,b in brk(S[k]): Q.setdefault(a,b)
  for a in set(A)|set(Q):
    if a in A and a in Q:
      if A[a]==Q[a]: both+=1
      else: rd+=1;D.append(('restart',k,a,A[a],Q[a]))
    elif a in A: ow+=1;D.append(('ours',k,a,A[a],None))
    else: oq+=1;D.append(('qdc',k,a,None,Q[a]))
if __name__=='__main__':
  print('same',both,'other restart',rd,'only ours',ow,'only second',oq);print(D[:12]);json.dump(D,open('D.json','w'))
