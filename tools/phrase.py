"""Where a phrase of an ayah stands in the Thai translation the notebook already has. Builds data/phrase.json: python3 tools/phrase.py
Nothing is translated here and no letter of the translation is changed: what is written is only places (from word .. to word, from letter .. to letter).
How a place is known
  1 which Thai words answer which Arabic words: counted over all 6236 ayat (IBM model 1, both ways), together with the word by word meanings (w[1])
  2 a division is made only where the translators themselves left a space, and only if everything known on its left stands left and everything on its right stands right,
    and the word it falls at is certain. Where that is not so there is no division: the phrase simply stays longer. Word counts and pause signs are never used
  3 tools/twin-src/phrases.txt: divisions read by eye, which go before the counted ones
out {v, n:{ayah:[fingerprint of the translation, by eye 1|0]}, p:{ayah:[[word0,word1,letter0,letter1],..]}, h:{ayah:{word:[[letter0,letter1],..]}}}"""
import json,re,os,sys,math,collections as C
from pythainlp.tokenize import word_tokenize
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..');J=lambda f:json.load(open(os.path.join(R,f),encoding='utf-8'))
A=[]
for i in range(31):
  q=J(f'data/q{i}.json')
  for p in q:A+=q[p]
bare=lambda s:re.sub('ى','ي',re.sub('[أإآٱ]','ا',re.sub(r'[^\u0621-\u064a\u0671]','',s.replace('\u0670',''))))
STOP=set('และ ที่ ได้ จะ จง ของ แก่ ใน ให้ เป็น นั้น ว่า ก็ นี้ ซึ่ง ไว้ ไป มา แล้ว โดย กับ ต่อ ด้วย มี คือ อยู่ จาก เขา พวก เจ้า เรา ท่าน พวกเจ้า พวกเขา พวกท่าน พวกเรา มัน นั่น ทั้งหลาย บรรดา ผู้ ผู้ที่ สิ่ง สิ่งที่ การ ความ อัน ๆ ทรง พระองค์ ขึ้น เอา กัน ถึง เข้า ออก ลง ดังนั้น เถิด เล่า หรือ ไม่ อย่า ฉัน ข้า เธอ นาง แต่ เมื่อ หาก เพื่อ'.split())
# half a word is never lit: where the other half stands beside it, unclaimed, it is taken in
PAIR=[('พระ','เจ้า'),('พระ','องค์'),('ชรา','ภาพ'),('อภัย','โทษ'),('เนื่อง','จาก'),('เนื่อง','ด้วย'),('รัก','ใคร่'),('กิน','ดอกเบี้ย'),('ผิด','สัญญา'),('เตรียม','การ'),('วาง','แผน'),('กลุ่ม','ชน'),('ร่วม','กับ'),('มี','ชีวิต'),('มี','สติปัญญา'),('มี','ความรู้'),('มี','อำนาจ'),('กล่าว','ร้าย'),('ลืม','ตัว')]
def grow(h,t):
  h={x:[list(q) for q in S] for x,S in h.items()};own=set()
  for S in h.values():
    for u,v in S:own|=set(range(u,v))
  for S in h.values():
    for s in S:
      for a,b in PAIR:
        if t[s[0]:s[1]].endswith(a) and t.startswith(b,s[1]) and not own&set(range(s[1],s[1]+len(b))):s[1]+=len(b);own|=set(range(s[0],s[1]))
        if t[s[0]:s[1]].startswith(b) and s[0]>=len(a) and t[s[0]-len(a):s[0]]==a and not own&set(range(s[0]-len(a),s[0])):s[0]-=len(a);own|=set(range(s[0],s[1]))
  return h
# the fingerprint (FNV-1a over the letters) of the very translation the places belong to; twin/mean.js counts it the same way. The same length is not enough
def fp(s):
  h=2166136261
  for c in s:h=((h^ord(c))*16777619)&0xffffffff
  return f'{h:08x}'
def toks(s):
  o=[];i=0
  for t in word_tokenize(s,engine='newmm',keep_whitespace=True):
    j=i+len(t)
    if t.strip() and re.search('[\u0e00-\u0e7f]',t):o.append((t,i,j))
    i=j
  assert i==len(s);return o
# footnote marks are kept in their places but are not words
T=[toks(re.sub(r'\[\d+\]',lambda m:' '*len(m[0]),a['th'])) for a in A]
G=[[set(t for t,_,_ in toks(w[1])) for w in a['w']] for a in A]
key=lambda w:w[2] or bare(w[0])
S=[[key(w) for w in a['w']] for a in A]
def ibm(X,Y,it=6):
  t=C.defaultdict(lambda:1.0)
  for n in range(it):
    c=C.defaultdict(float);z=C.defaultdict(float)
    for x,y in zip(X,Y):
      x=x+['']
      for v in y:
        s=sum(t[u,v] for u in x)
        for u in x:
          d=t[u,v]/s;c[u,v]+=d;z[u]+=d
    t=C.defaultdict(float,{k:v/z[k[0]] for k,v in c.items() if v/z[k[0]]>1e-4})
  return t
Y=[[t for t,_,_ in x if t not in STOP] for x in T];f=ibm(S,Y);b=ibm(Y,S)
df=C.Counter(t for y in Y for t in set(y));idf=lambda t:math.log(6237/(1+df[t]))
def anchors(i):
  """certain meetings of an Arabic word with places in the translation: {word:[(from,to,strength)]}"""
  w=A[i]['w'];n=len(w);m=T[i];sc={}
  for j,(t,u,v) in enumerate(m):
    if t in STOP:continue
    for x in range(n):
      g=t in G[i][x];p=f[S[i][x],t]*b[t,S[i][x]]
      s=(2.2+.35*idf(t) if g else 0)+(3+.3*idf(t) if p>.05 else 1.6+.2*idf(t) if p>.012 else 0)
      if not g and len(t)>4 and any(len(z)>4 and (z in t or t in z) and z not in STOP for z in G[i][x]):s+=2
      if s>=2.4:sc[x,j]=s
  o=C.defaultdict(list)
  for(x,j),s in sc.items():
    # the same word twice in an ayah: the one that stands in the matching place, and only if it is clearly so
    rx=[z for z in range(n) if z!=x and sc.get((z,j),0)>=s*.75];rj=[z for z in range(len(m)) if z!=j and sc.get((x,z),0)>=s*.75 and abs(z-j)>3]
    d=lambda x,j:abs((x+.5)/n-(j+.5)/len(m))
    if any(d(z,j)<d(x,j)+.16 for z in rx) or any(d(x,z)<d(x,j)+.16 for z in rj):
      if d(x,j)>.04 or any(d(z,j)<d(x,j)+.05 for z in rx) or any(d(x,z)<d(x,j)+.05 for z in rj):continue
    if sc[x,j]<max(sc.get((z,j),0) for z in range(n))*.7:continue
    if d(x,j)>.45:continue
    o[x].append((m[j][1],m[j][2],s))
  return o
CONJ=('และ','ดังนั้น','แล้ว','แต่','ครั้น','หรือ');PRE=set('علي الي هن هما ايا لا ما ان الذين الذي التي من في الى علي عن الا لم لن قد لو هل اذا اذ او ثم حتي لعل لكن يايها ايها يا كل بعد قبل عند مع غير بين كما فلا ولا وما فما ومن فمن وان فان ولقد لقد واذا واذ فاذا والذين وقد فلما ولما ولو الم افلا اولم انما كان ولكن بل سوف هو هم هذا ذلك اولئك'.split())
TIE=set('وحسن نعم بئس يوم ذو ذي اهل رب الا'.split());HANG=r'(ของ|นั่นเอง|ดอก|เถิด|ด้วย(?!เหตุ)|ก็ตาม|เท่านั้น|ต่าง ๆ|ทั้งหลาย|อีก(?!ทั้ง)|นี้|นั้น)'
def end(s):
  m=re.findall('[\u064b-\u0650\u0656\u0657\u065e]',s);return {'\u064b':'a','\u064e':'a','\u0657':'a','\u064c':'u','\u064f':'u','\u065e':'u'}.get(m[-1],'i') if m else ''
last=lambda o:o[-1][0] if o else 0
def cuts(i,an):
  a=A[i];w=a['w'];n=len(w);th=a['th'];o=[];dep=0;L=[]
  for c,ch in enumerate(th):
    if ch in '([“':dep+=1
    elif ch in ')]”':dep=max(0,dep-1)
    elif ch==' ' and not dep and c+1<len(th) and th[c+1] not in '([ๆ' and not th[c+1:].startswith('ๆ'):L.append(c)
  al=[(x,u,v,s) for x,z in an.items() for u,v,s in z]
  for c in L:
    lf=[(x,s) for x,u,v,s in al if v<=c];rt=[(x,s) for x,u,v,s in al if u>c]
    if not lf or not rt:continue
    lo=max(x for x,_ in lf);hi=min(x for x,_ in rt)
    if lo>=hi:continue
    if sum(s for x,s in lf if x>lo-4)<3.4 or sum(s for x,s in rt if x<hi+4)<3.4:continue
    g=list(range(lo+1,hi+1));nx=th[c+1:]
    if len(g)==1:at=hi
    else:
      # words nothing is known of stand between. A joining word that is joined in Thai too decides; else small words that always go with what follows
      cj=[x for x in g if re.match('[وف]',bare(w[x][0])) and (w[x][1].startswith(CONJ))]
      if nx.startswith(CONJ) and len(cj)==1:at=cj[0]
      elif nx.startswith(CONJ):continue
      elif not cj and all(bare(w[x][0]) in PRE for x in g[:-1]) and len(g)<=3:at=g[0]
      else:continue
      if nx.startswith(CONJ) is False and cj:continue
    # Thai begins with a joining word where Arabic has none, or the other word is torn from what it governs: not certain
    r=bare(w[at][0]);l=bare(w[at-1][0])
    if nx.startswith(('และ','ดังนั้น','แล้ว')) and not re.match('[وف]|ثم|او',r):continue
    if l in PRE or l in TIE or re.sub('^[وف]','',l) in PRE|TIE:continue
    if re.match(HANG,nx):continue
    # two nouns joined under one word before them (السماوات والأرض) stay together
    if r[0]=='و' and w[at][3]==w[at-1][3]=='คำนาม' and end(w[at][0])==end(w[at-1][0]) and (n-at<2 or at-last(o)<4):continue
    o.append((at,c))
  # both orders must agree
  o.sort();k=[]
  for at,c in o:
    if k and (at<=k[-1][0] or c<=k[-1][1]):
      if at==k[-1][0]:k.pop() # two spaces claim one word: neither is certain
      continue
    k.append((at,c))
  return k
E={};EH={};STALE=[];AY={a['k']:a for a in A}
for l in open(os.path.join(R,'tools/twin-src/phrases.txt'),encoding='utf-8'):
  if l[0]=='#' or not l.strip():continue
  l,_,h=l.strip().partition(' h ');k,q,*z=l.split();th=AY[k]['th']
  if q!='='+fp(th):STALE.append(k);continue
  sp=[i for i,c in enumerate(th) if c==' ']
  E[k]=[(int(x),sp[int(y)-1]) for x,y in(q.split(':') for q in z)]
  assert all(p[0]<q[0] and p[1]<q[1] for p,q in zip(E[k],E[k][1:])) and E[k][-1][0]<len(AY[k]['w']),k
  for x,t in re.findall(r'(\d+)=(\S+)',h):
    assert th.count(t)==1,(k,t);EH.setdefault(k,{})[int(x)]=[[th.index(t),th.index(t)+len(t)]]
P={};H={};N={}
for i,a in enumerate(A):
  k=a['k'];an=anchors(i);n=len(a['w']);th=a['th'];K=[tuple(x) for x in E[k]] if k in E else cuts(i,an)
  s=(0,0);o=[]
  for at,c in K+[(n,len(th))]:
    o.append([s[0],at,s[1],c]);s=(at,c+1)
  if k in E or len(o)>1:P[k]=o
  N[k]=[fp(th),1 if k in E else 0]
  h={};par=[m.span() for m in re.finditer(r'\([^)]*\)',th)];ins=lambda u,v:any(y<v and u<z for y,z in par)
  B={x for _,u,v in T[i] for x in(u,v)}
  for x,w in enumerate(a['w']):
    g=w[1].strip();pc=next(q for q in o if q[0]<=x<q[1]);m=[]
    # the whole meaning of the word stands there letter by letter, once: that is its place
    for y in(g,re.sub('^(และ|ดังนั้น|แล้ว)','',g)):
      if len(y)>5 and y not in('พวกเจ้า','พวกเขา','พระองค์') and th.count(y,pc[2],pc[3])==1 and sum(y in q[1] for q in a['w'][pc[0]:pc[1]])==1:u=th.index(y,pc[2],pc[3]);m=[[u,u+len(y)]];break
    if not m:
      for u,v,z in sorted(an.get(x,[])):
        t=th[u:v];gl=t in G[i][x] or t in g
        if not(pc[2]<=u and v<=pc[3]) or ins(u,v) or len(t)<3 and not(gl and t in G[i][x]) or not gl and (z<4.2 or len(t)<4) or z<3.2:continue
        if gl:
          # as far as the letters of its meaning go on, whole words only
          while True:
            n1=[c for c in B if c>v and th[u:c] in g and c<=pc[3]]
            if n1:v=max(n1)
            n2=[c for c in B if c<u and th[c:v] in g and c>=pc[2]]
            if n2:u=min(n2)
            if not n1 and not n2:break
        if m and u<=m[-1][1]:m[-1][1]=max(v,m[-1][1])
        else:m.append([u,v])
      if len(m)>1 and m[-1][1]-m[0][0]>40:m=[]
    m=[q for q in m if q[1]-q[0]>2 and not re.fullmatch('[ก-ฮ]?นฺ?|ผู้ทรง|ที่อยู่|กล่าวว่า$^',th[q[0]:q[1]])]
    if m:h[x]=m
  # one place cannot be the meaning of two words unless they stand side by side
  for x in list(h):
    for y in list(h):
      if y-x>2 and y in h and x in h and any(p[0]<q[1] and q[0]<p[1] for p in h[x] for q in h[y]):del h[y]
  h.update(EH.get(k,{}))
  if h:H[k]=grow(h,th)
if __name__=='__main__':
  # read by eye once, but the translation has been changed since: they wait again
  open(os.path.join(R,'tools/twin-src/phrases-stale.txt'),'w').write(' '.join(STALE)+'\n' if STALE else '')
  if STALE:print('TRANSLATION CHANGED, read again:',*STALE)
  json.dump({'v':1,'n':{k:v for k,v in N.items() if k in P or k in H},'p':P,'h':H},open(os.path.join(R,'data/phrase.json'),'w'),separators=(',',':'),ensure_ascii=False)
  print('ayat divided',len(P),'pieces',sum(map(len,P.values())),'words with a place',sum(map(len,H.values())),'of',sum(len(a['w']) for a in A),os.path.getsize(os.path.join(R,'data/phrase.json'))>>10,'KB')
