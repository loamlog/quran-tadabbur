"""Where a passage begins, for memorising one matter at a time. python3 tools/ruku.py quran-data.xml   (https://tanzil.net/res/text/metadata/quran-data.xml, CC BY) -> data/ruku.json
r = the 556 ruku' of Tanzil, first ayah of each, exactly as published. t = a rule of this app, nobody's scholarship: every ruku' cut at ends of ayat into parts of about a third of a page (43 words),
a part crossing to the next page only when the cut would leave crumbs."""
import re,sys,json,os
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..');x=open(sys.argv[1]).read()
r=[(int(a),int(b)) for a,b in re.findall(r'<ruku index="\d+" sura="(\d+)" aya="(\d+)"',x)];assert len(r)==556
q={}
for i in range(31): q.update(json.load(open(f'{R}/data/q{i}.json')))
A=[(tuple(map(int,a['k'].split(':'))),len(a['w']),p) for p in range(1,605) for a in q[str(p)]];ix={a[0]:i for i,a in enumerate(A)};assert len(A)==6236
S=[ix[k] for k in r]+[6236];assert S==sorted(S) and S[0]==0;assert all(ix[(s,1)] in S for s in range(1,115))
G=43;t=[]
for a,b in zip(S,S[1:]):
  best={a:(0,None)}
  for j in range(a+1,b+1):
    c=[]
    for i in range(a,j):
      n=sum(z[1] for z in A[i:j]);c.append((best[i][0]+(n-G)**2+(500 if A[i][2]!=A[j-1][2] else 0),i))
    best[j]=min(c)
  cut=[];j=b
  while j!=a: j=best[j][1];cut.append(j)
  t+=cut[::-1]
k=lambda i:'%d:%d'%A[i][0]
json.dump({'src':'Tanzil quran-data.xml 1.0 (CC BY)','r':[k(i) for i in S[:-1]],'t':[k(i) for i in t]},open(R+'/data/ruku.json','w'),separators=(',',':'))
import statistics as st
E=t[1:]+[6236];w=[sum(z[1] for z in A[i:j]) for i,j in zip(t,E)];print(len(t),'parts, words median',st.median(w),'max',max(w),'min',min(w),'over 80:',sum(v>80 for v in w),'under 15:',sum(v<15 for v in w),'cross a page:',sum(A[i][2]!=A[j-1][2] for i,j in zip(t,E)),'most ayat',max(j-i for i,j in zip(t,E)))
