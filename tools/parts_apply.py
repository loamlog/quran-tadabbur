"""Puts the changes of parts the owner approved (tools/parts-approved.json) into "t" of data/topics.json: python3 tools/parts_apply.py. Run it again after tools/topics.js, which cuts the parts anew by length. Running it twice changes nothing.
   Each change is looked at by itself: if what it means to change is not there, or an ayah would be lost, or the edge of a story would go, that one is left out and named, and the parts there stay as they are."""
import json,os
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..');p=R+'/data/topics.json';T=json.load(open(p));P=lambda k:tuple(map(int,k.split(':')));A=json.load(open(R+'/tools/parts-approved.json'))['rows'];len_=[x[2]for x in json.load(open(R+'/data/meta.json'))['sur']]
U={u for u,_ in T['u']};t=set(T['t']);done=was=0;left=[]
for r in A:
  n,w=set(r['now']),set(r['parts']);lo,hi=min(map(P,n|w)),max(map(P,n|w));here={k for k in t if lo<=P(k)<=hi}
  if here==w:was+=1;continue
  good=here==n and r['now'][0]==r['parts'][0]and n&U==w&U and all(1<=P(k)[1]<=len_[P(k)[0]-1]for k in w)and sorted(w,key=P)==r['parts']
  if not good:left.append(r['id']);continue
  t=t-n|w;done+=1
L=sorted(t,key=P);assert U<=t and L[0]=='1:1'and len(L)==len(t)
# every ayah is in one part and one only, and no part leaves its surah
E=[f'{s+1}:{a}'for s,n in enumerate(len_)for a in range(1,n+1)];assert len(E)==6236 and t<=set(E)and all(f'{s}:1'in t for s in range(1,115))
T['t']=L;json.dump(T,open(p,'w'),ensure_ascii=False,separators=(',',':'));print('put in',done,'· there already',was,'· left out',left,'· parts',len(L))
