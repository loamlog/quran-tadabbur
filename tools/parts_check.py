"""Looks the parts for memorising (data/topics.json "t") over against three outside divisions and writes what it would change, to a folder outside this repository. It changes nothing in data/.
   python3 tools/parts_check.py <folder with the references> <folder to write to>      (docs/parts-check.md says what came out and where each reference is from)
   The references are not kept here: QPC is CC BY-NC-ND 4.0 (no changed copy may be passed on), QSU is CC BY-NC 3.0, the tafsir is its publisher's. So neither they nor the full tables belong in this public repository.
     QQA23_TaskA_QPC_v1.1.tsv · QSU.csv · WBS.csv · ik.json = [first ayah of each run of ayat explained together], api.quran.com tafsir 169
   WBS has four values, not two: yes = a unit must begin here, both = one may begin here or the reading goes on, taanuq = either of a pair, no = the words before go on. Read as yes/other, 57 parts looked as if QSU.csv and WBS.csv differed; they never do.
   What weighs, heaviest first, as the owner ordered it (2 Jan 2027): the sentence is not broken (QSU) · a topic is not crossed (QPC, more when the tafsir begins anew there too) · no crumb under 12 words · the cut that is there now stays · the page · the length, about 43 words. The stories themselves are never touched: a doubt about their own edges goes to the list for a scholar."""
import csv,json,os,sys,re,collections as C
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')
if len(sys.argv)<3:sys.exit(__doc__)
IN,OUT=sys.argv[1:3];J=lambda p:json.load(open(os.path.join(R,p)));P=lambda s:tuple(map(int,s.split(':')));K=lambda x:'%d:%d'%x
def find(n):
  for d,_,f in os.walk(IN):
    if n in f:return os.path.join(d,n)
  sys.exit('missing '+n)
T=J('data/topics.json');SUR=J('data/meta.json')['sur'];AY=[];TXT={};W={};PG={}
for i in range(31):
  for p,L in sorted(J(f'data/q{i}.json').items(),key=lambda x:int(x[0])):
    for a in L:k=P(a['k']);AY.append(k);W[k]=len(a['w']);PG[k]=int(p);TXT[k]=[w[0]for w in a['w']]
assert len(AY)==6236 and AY==sorted(AY);IX={k:i for i,k in enumerate(AY)}
QPC=[]
for l in open(find('QQA23_TaskA_QPC_v1.1.tsv'),encoding='utf8'):
  s,r=l.split('\t')[0].split(':');a,b=map(int,r.split('-'));QPC.append((int(s),a,b))
QS={(s,a)for s,a,_ in QPC};cov=C.Counter((s,x)for s,a,b in QPC for x in range(a,b+1));assert len(cov)==6236;DOUBLE=sorted(k for k,n in cov.items()if n>1)
WB=list(csv.DictReader(open(find('WBS.csv'),encoding='utf-8-sig')));ST={P(x['location']):x['unit_begins']for x in WB};WW=C.defaultdict(list)
for x in WB:WW[P(x['location'])[:2]].append(x['word'])
US={P(x['start_location'])for x in csv.DictReader(open(find('QSU.csv'),encoding='utf-8-sig'))};assert US=={k for k,v in ST.items()if v!='no'},'QSU.csv and WBS.csv differ'
IK={P(x)for x in json.load(open(find('ik.json')))}
edge=lambda k:ST[k+(1,)];U=[P(x[0])for x in T['u']];PT=[P(x)for x in T['t']];US_=set(U)
end=lambda L,i:AY[(IX[L[i+1]]if i+1<len(L)else 6236)-1]
rng=lambda a,b:f'{a[0]}:{a[1]}'+(f'–{b[1]}'if a!=b else'');words=lambda a,b:sum(W[AY[i]]for i in range(IX[a],IX[b]+1))
def name(k):
  L=T['g'][str(k[0])];o=[]
  while L:
    x=next((x for x in L if x[1]<=k[1]<=x[2]),None)
    if not x or not x[0]:break
    o.append(x[0]);L=x[3]
  return' › '.join(o)
inner=lambda a,b:[AY[i]for i in range(IX[a]+1,IX[b]+1)]
def cost(a,b,old):
  """one part from a to b; old = the cuts that stand now"""
  n=words(a,b);c=((n-43)/43)**2+(((n-90)/20)**2 if n>90 else 0)+(4 if n<12 else 0)+(.3 if PG[a]!=PG[b]else 0)
  for k in inner(a,b):
    if k in QS and edge(k)!='no':c+=3 if k in IK else 1.5
    if k in old:c+=.6
  return c
def recut(a,b,old):
  i0,i1=IX[a],IX[b]+1;B={i0:(0,None)}
  for j in range(i0+1,i1+1):
    for i in range(i0,j):
      if i not in B:continue
      k=AY[i];c=B[i][0]+cost(k,AY[j-1],old)+(0 if i==i0 else(20 if edge(k)=='no'else 0)+(0 if k in old else .6))
      if j not in B or c<B[j][0]:B[j]=(c,i)
  o=[];j=i1
  while j!=i0:j=B[j][1];o.insert(0,AY[j])
  return o
rows,prop,keep=[],[],set();LAB={'yes':'เริ่มหน่วยความหมาย','both':'เริ่มได้หรืออ่านต่อได้','taanuq':'หยุดคู่','no':'ความยังต่อจากอายะฮ์ก่อน'}
for q,a in enumerate(U):
  b=end(U,q);old=[k for k in PT if IX[a]<=IX[k]<=IX[b]];new=recut(a,b,set(old))if a!=b else old;com=[k for k in old if k in new]
  for n,k in enumerate(com):
    z=AY[IX[com[n+1]]-1]if n+1<len(com)else b;o=[x for x in old if IX[k]<=IX[x]<=IX[z]];w=[x for x in new if IX[k]<=IX[x]<=IX[z]]
    if o==w:keep|=set(o);continue
    seg=lambda L:[(x,AY[IX[L[i+1]]-1]if i+1<len(L)else z)for i,x in enumerate(L)]
    gone=[x for x in o if x not in w];came=[x for x in w if x not in o];why=[]
    for x in gone:
      if edge(x)=='no':why.append(f'QSU: {K(x)} ความยังต่อจากอายะฮ์ก่อน จึงไม่ควรตัดตรงนี้')
    for x in came:
      s=[n for n,g in(('QPC เปลี่ยนหัวข้อ',x in QS),('QSU เริ่มหน่วยความหมาย'if edge(x)=='yes'else'QSU เริ่มได้หรืออ่านต่อได้',edge(x)!='no'),('ตัฟซีรขึ้นช่วงใหม่',x in IK))if g];why.append(f'{K(x)}: '+' · '.join(s))
    wit=min([sum((x in QS,edge(x)!='no',x in IK))for x in came]or[1]);strong=(not gone or all(edge(x)=='no'for x in gone))and wit==3
    prop.append(dict(id='p%d-%d'%k,type='split'if len(o)==1 else'merge'if len(w)==1 else'move',story=K(a),title=name(a)or'(ไม่มีเรื่อง)',now=[rng(*x)for x in seg(o)],now_words=[words(*x)for x in seg(o)],propose=[rng(*x)for x in seg(w)],propose_words=[words(*x)for x in seg(w)],why=why or['ความยาว หลังจุดข้างเคียงเปลี่ยน'],weight='สามแหล่งตรงกัน'if strong else'จุดเดิมตัดกลางความ'if any(edge(x)=='no'for x in gone)else'บางแหล่ง',status='proposed',by='tools/parts_check.py',approved_by=None,checked_by=None))
where={};[where.__setitem__(x,p)for p in prop for x in[P(y.split('–')[0])for y in p['now']]]
ref,human=[],[]
for i,a in enumerate(PT):
  b=end(PT,i);u=max(x for x in U if x<=a);n=U.index(u);mine=[k for k in PT if IX[u]<=IX[k]<=IX[end(U,n)]];cr=[k for k in inner(a,b)if k in QS];nx=AY[IX[b]+1]if IX[b]<6235 else None
  rel='exact'if any(s==a[0]and x==a[1]and y==b[1]for s,x,y in QPC)else'within'if any(s==a[0]and x<=a[1]and y>=b[1]for s,x,y in QPC)else'across'
  p=where.get(a);doubt=[]
  if edge(a)=='no'and a in US_:doubt.append('ขอบเรื่องเดิมอยู่ที่ซึ่ง QSU ว่าความยังต่อ')
  if edge(a)=='no'and a not in US_ and not p:doubt.append('ตัดกลางความแต่ไม่มีจุดอื่นที่ดีกว่าในช่วงที่ท่องไหว')
  if a in US_ and a[1]>1 and a not in QS and a not in IK:doubt.append('ขอบเรื่องเดิมไม่ตรงกับ QPC และช่วงตัฟซีร')
  left=[k for k in cr if not p]
  rows.append(dict(id='t%d-%d'%a,part=rng(a,b),words=words(a,b),page=PG[a],page_end=PG[b],story=K(u),title=name(a),n=mine.index(a)+1,of=len(mine),qpc=rel,qsu_start=edge(a),qsu_end=edge(nx)if nx and nx[0]==b[0]else'yes',tafsir_start=int(a in IK),verdict=p['type']if p else'keep',proposal=p['id']if p else'',crosses_left='; '.join(f'{K(k)} '+('ความยังต่อ'if edge(k)=='no'else'เศษสั้นหรือความยาวไม่เหมาะ')for k in left),doubt=' · '.join(doubt)))
  if doubt:human.append(dict(id='t%d-%d'%a,at=K(a),title=name(a),why=doubt,story_edge=a in US_))
for k in DOUBLE:human.append(dict(id='q%d-%d'%k,at=K(k),title=name(k),why=['QPC จัดอายะฮ์นี้ไว้สองช่วง ต้องเปิดมุศฮัฟของ Swar'],story_edge=False))
# ---- ayat too long for one sitting: places inside them where Sheikh al-Husary stopped and went on from the next word AND a unit of QSU begins
sk=lambda s:re.sub('[اأإآٱىيئوؤءٰ]','',re.sub('[^\u0621-\u064a\u0671]','',s));WQ=J('data/waqf.json');long_=[]
def align(k):
  """word of WBS -> word of the app (يا أيها is two words there, one here)"""
  A,Bw=TXT[k],WW[k];m={};i=j=0
  while j<len(Bw):
    m[j+1]=i+1
    if len(Bw)-j>len(A)-i and sk(Bw[j])!=sk(A[i])and j+1<len(Bw)and(sk(Bw[j])+sk(Bw[j+1]))==sk(A[i]):m[j+2]=i+1;j+=1
    i+=1;j+=1
  return m if i==len(A)else None
unal=[]
for k in AY:
  if W[k]<60:continue
  m=align(k)
  if not m:unal.append(K(k));continue
  be={m[j]:ST[k+(j,)]for j in range(len(WW[k]),0,-1)if ST[k+(j,)]!='no'};stop={r:s for s,r in WQ['w'].get(K(k),[])if r==s+1};c=sorted(x for x in be if x in stop and x>1)
  # the fewest pieces that hold about 43 words, cut only at those places
  B={1:(0,None)};n=W[k]
  for j in c+[n+1]:
    for i in list(B):
      q=j-i;v=B[i][0]+((q-43)/43)**2+(4 if q<12 else 0)+(0 if j>n or be[j]=='yes'else .5)
      if i<j and(j not in B or v<B[j][0]):B[j]=(v,i)
  o=[];j=n+1
  while j!=1:j=B[j][1];o.insert(0,j)
  long_.append(dict(id='a%d-%d'%k,ayah=K(k),words=n,places=[dict(word=x,qsu=be[x],husary_stops_after=stop[x])for x in c],pieces=[[x,(o[i+1]-1 if i+1<len(o)else n)]for i,x in enumerate(o)],status='prepared, not used'))
os.makedirs(OUT,exist_ok=True)
def tab(n,L):
  if not L:return
  with open(os.path.join(OUT,n),'w',encoding='utf-8-sig',newline='')as f:
    w=csv.DictWriter(f,list(L[0]));w.writeheader();[w.writerow({k:' | '.join(map(str,v))if isinstance(v,list)else v for k,v in x.items()})for x in L]
tab('parts-all.csv',rows);tab('parts-keep.csv',[r for r in rows if r['verdict']=='keep'])
for t in('split','merge','move'):tab(f'parts-{t}.csv',[p for p in prop if p['type']==t])
tab('for-scholar.csv',human);json.dump({'about':'ข้อเสนอ ไม่ใช่ข้อมูลของแอป ยังไม่มีผู้รู้ตรวจ ยังไม่ได้รับอนุมัติ','rows':prop},open(OUT+'/parts-proposed.json','w'),ensure_ascii=False,indent=1);json.dump({'about':'จุดแบ่งภายในอายะฮ์ยาว เตรียมไว้ แอปยังไม่ใช้','rows':long_},open(OUT+'/long-ayat.json','w'),ensure_ascii=False,indent=1)
# the story as the app stands and with the proposal: the same ayat, none lost, none twice, no story broken
NEW=sorted((set(PT)-{P(y.split('–')[0])for p in prop for y in p['now']})|{P(y.split('–')[0])for p in prop for y in p['propose']});assert US_<=set(NEW);assert sum(words(a,end(NEW,i))for i,a in enumerate(NEW))==sum(W.values())
def sumup(L):
  L=sorted(L);w=sorted(words(a,end(L,i))for i,a in enumerate(L));x=sum(any(k in QS for k in inner(a,end(L,i)))for i,a in enumerate(L));return dict(parts=len(L),begin_mid_sentence=sum(edge(a)=='no'for a in L),of_these_story_edges=sum(edge(a)=='no'and a in US_ for a in L),across_QPC=x,median=w[len(w)//2],under12=sum(v<12 for v in w),over90=sum(v>90 for v in w),max=w[-1],two_pages=sum(PG[a]!=PG[end(L,i)]for i,a in enumerate(L)))
S=dict(now=sumup(PT),proposed=sumup(NEW),verdicts=dict(C.Counter(r['verdict']for r in rows)),proposals=dict(C.Counter(p['type']for p in prop)),weight=dict(C.Counter(p['weight']for p in prop)),qpc=dict(C.Counter(r['qpc']for r in rows)),start=dict(C.Counter(r['qsu_start']for r in rows)),qpc_double=[K(k)for k in DOUBLE],for_scholar=len(human),words_app=sum(W.values()),words_qsu=len(WB),ayat_counted_otherwise=sum(len(WW[k])!=W[k]for k in AY),long_ayat=len(long_),long_cut=sum(len(x['pieces'])>1 for x in long_),not_aligned=unal,tafsir_edges_met=sum(r['tafsir_start']for r in rows))
json.dump(S,open(OUT+'/summary.json','w'),ensure_ascii=False,indent=1);print(json.dumps(S,ensure_ascii=False,indent=1))
