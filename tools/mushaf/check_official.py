import json,sqlite3,glob
from collections import defaultdict,Counter
from fontTools.ttLib import TTFont
W=json.load(open(glob.glob('/tmp/qx/*.json')[0]));W={int(w['id']):w for w in W.values()};print(len(W),W[1])
db=sqlite3.connect(glob.glob('/tmp/qx/*.db')[0]);T=[r[0] for r in db.execute("select name from sqlite_master")];print(T,[r[1] for r in db.execute('pragma table_info(pages)')])
rows=list(db.execute('select page_number,line_number,line_type,is_centered,first_word_id,last_word_id,surah_number from pages order by 1,2'));print(len(rows),Counter(r[2] for r in rows),rows[:3])
mine=json.load(open('/tmp/w/rows.json'))['rows'];d=defaultdict(str)
for p,r in mine.items():
  for x in r: d[int(p),x[0]]+=x[4]
o={};out=[];seen=[]
for p,l,t,c,a,b,s in rows:
  if t=='ayah':
    ws=[W[i] for i in range(int(a),int(b)+1)];seen+=range(int(a),int(b)+1)
    o[p,l]=''.join(w['text'].replace(' ','') for w in ws)
print('ids once each, in order',seen==sorted(W))
print('same lines',set(o)==set(d),'diff',[(k,len(o[k]),len(d.get(k,''))) for k in o if o[k]!=d.get(k)][:20])
# widths
odd=[];cen={(r[0],r[1]) for r in rows if r[3]};F={}
for p in range(1,605):
  t=TTFont(f'/tmp/f/p{p}.woff2');cm=t.getBestCmap();h=t['hmtx'];L={l:sum(h[cm[ord(c)]][0] for c in s) for (q,l),s in o.items() if q==p};F[p]=L
  m=sorted(L.values())[len(L)//2]
  odd+=[(p,l,round(x/m,2)) for l,x in L.items() if abs(x/m-1)>.03 and (p,l) not in cen]
print('full-width lines >3% off',odd);print('median widths',Counter(round(sorted(L.values())[len(L)//2],-2) for L in F.values()).most_common(6))
# vs site
site=defaultdict(int)
import glob as g
S={}
for i in range(31):
  for p,A in json.load(open(f'/home/claude/quran-tadabbur/data/q{i}.json')).items():
    for a in A:S[a['k']]=(int(p),len(a['w']))
cnt=Counter();pg=defaultdict(set)
for (p,l,t,c,a,b,s) in rows:
  if t=='ayah':
    for i in range(int(a),int(b)+1):
      w=W[i];k=f"{w['surah']}:{w['ayah']}";cnt[k]+=1;pg[k].add(p)
print('count diff',[(k,n,cnt[k]-1) for k,(p,n) in S.items() if cnt[k]-1!=n],'page diff',[k for k,(p,n) in S.items() if pg[k]!={p}])
