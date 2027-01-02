"""A whole book about the ayat that are alike, one record an item, read from digital text (no OCR). The first is al-Karmani.
python3 tools/book.py prep <folder with a.txt (OpenITI Shamela0003580) b.txt (OpenITI JK000463) [live/1.html ..196.html]>   builds books/karmani/{source.jsonl,ayah-map.json,validation-report.json}
How an ayah is known: the words quoted are looked for in the notebook's own Quran text, and the surah is the one the author names just before (or the chapter). Copy b carries the editor's ayah numbers after the quotes: where
  they say the same, the link is 'both'. how: both text+number · text found once in the surah named · quran found once in the whole Quran · many more than one place, all kept · none not found · item found in the ayat this item already has for certain · eye tools/book-src/karmani-eye.json, looked up by hand. Nothing is guessed: 'many' and 'none' wait for an eye."""
import json,re,os,sys,hashlib,difflib,collections as C
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..');J=lambda f:json.load(open(os.path.join(R,f),encoding='utf-8'));B='books/karmani/'
def quran():
  A=[]
  for i in range(31):
    q=J(f'data/q{i}.json')
    for p in q:A+=[(a,int(p)) for a in q[p]]
  return A
# spelling of today and of the mushaf brought together, for looking up only
def nz(s):
  s=re.sub('[وي\u0649]\u0670','',s);s=re.sub('[\u06e5\u06e6\u06e7\u06e8]','',s);s=re.sub('[^\u0621-\u064a\u0671]','',s)
  s=s.replace('ؤ','و').replace('ئ','ي').replace('ة','ه').replace('ت','ه') if len(s)<2 else s.replace('ؤ','و').replace('ئ','ي').replace('ة','ت')
  return re.sub('[اأإآٱءىـ]','',s)
hard=lambda s:re.sub('[وي]','',s)
def squeeze(t):return re.sub(r'(.)\1',r'\1',t)
NAMES={}
def names():
  # the names the author himself uses for surahs, beside the headings
  al={'الفاتحة':1,'البقرة':2,'آل عمران':3,'النساء':4,'المائدة':5,'الأنعام':6,'الأعراف':7,'الأنفال':8,'التوبة':9,'براءة':9,'يونس':10,'هود':11,'يوسف':12,'الرعد':13,'إبراهيم':14,'الحجر':15,'النحل':16,'سبحان':17,'الإسراء':17,'بني إسرائيل':17,'الكهف':18,'مريم':19,'طه':20,'الأنبياء':21,'الحج':22,'المؤمنين':23,'المؤمنون':23,'النور':24,'الفرقان':25,'الشعراء':26,'النمل':27,'القصص':28,'العنكبوت':29,'الروم':30,'لقمان':31,'السجدة':32,'الأحزاب':33,'سبأ':34,'فاطر':35,'الملائكة':35,'يس':36,'الصافات':37,'ص':38,'الزمر':39,'غافر':40,'المؤمن':40,'فصلت':41,'حم السجدة':41,'المصابيح':41,'الشورى':42,'حم عسق':42,'عسق':42,'الزخرف':43,'الدخان':44,'الجاثية':45,'الأحقاف':46,'القتال':47,'محمد':47,'الفتح':48,'الحجرات':49,'ق':50,'الذاريات':51,'الطور':52,'النجم':53,'القمر':54,'اقتربت':54,'الرحمن':55,'الواقعة':56,'الحديد':57,'المجادلة':58,'الحشر':59,'الممتحنة':60,'الصف':61,'الجمعة':62,'المنافقون':63,'المنافقين':63,'التغابن':64,'الطلاق':65,'التحريم':66,'الملك':67,'تبارك':67,'ن':68,'القلم':68,'الحاقة':69,'المعارج':70,'سأل سائل':70,'المعراج':70,'نوح':71,'الجن':72,'المزمل':73,'المدثر':74,'القيامة':75,'الإنسان':76,'الدهر':76,'هل أتى':76,'المرسلات':77,'النبأ':78,'عم':78,'النازعات':79,'عبس':80,'التكوير':81,'كورت':81,'الانفطار':82,'انفطرت':82,'المطففين':83,'الانشقاق':84,'انشقت':84,'البروج':85,'الطارق':86,'الأعلى':87,'سبح':87,'الغاشية':88,'الفجر':89,'البلد':90,'الشمس':91,'الليل':92,'الضحى':93,'ألم نشرح':94,'التين':95,'العلق':96,'القدر':97,'البينة':98,'لم يكن':98,'الزلزلة':99,'العاديات':100,'القارعة':101,'التكاثر':102,'العصر':103,'الهمزة':104,'الفيل':105,'قريش':106,'الماعون':107,'الكوثر':108,'الكافرون':109,'النصر':110,'المسد':111,'الإخلاص':112,'الفلق':113,'الناس':114}
  return al
AL=names();ALK=sorted(AL,key=len,reverse=True)
sha=lambda s:hashlib.sha256(s.encode()).hexdigest()[:12]
words=lambda s:re.findall('[\u0621-\u064a]+',s)
def raw(f):
  s=open(f,encoding='utf-8').read().split('#META#Header#End#')[1];s=re.sub(r'\n~~',' ',s);return re.sub(r' ?ms\d+ ?',' ',s)
def unitsA(s):
  """the main copy. Heads that are no item numbers (an ayah number that stood alone on a line) are put back where they stood"""
  # a page's number stands at its end
  U=[];sura=0;exp=1;page=63;cur=None;log=[];fix={(208,308):308,(419,469):469,(544,554):554}
  def new(id,no):
    nonlocal cur;cur=dict(id=id,no=no,s=sura,p=[page,page],t='');U.append(cur)
  for l in s.split('\n'):
    l=l.strip()
    if not l:continue
    m=re.match(r'### \| (.*)',l)
    if m:
      h=m[1].strip();d=re.match(r'(\d+) ?- ?(\d*)',h)
      if not d:
        if h.startswith('بسم'):new('K000',None);cur['t']=h+'\n';continue
        n=re.sub(' +',' ',h.replace('سورة ','')).strip();n=AL[n]
        if cur and re.search(r'وخصت\s*$',cur['t']):log.append(['heading inside an item',cur['id'],h]);cur['t']+=' سورة الكهف ';joined=1;continue
        if n<=sura:raise Exception(h)
        sura=n;pend=True;cur=None;continue
      n=int(d[1])
      if (n,exp) in fix:log.append(['number misprinted',f'{n} is {exp}']);n=exp
      if n==267 and exp==268:new('K267b','267 م');log.append(['number used twice','267 and 267 م']);continue
      if n==exp or n-exp==1:
        if n==557:sura=85;log.append(['heading missing','سورة البروج before 557'])
        if n!=exp:log.append(['number absent from the print',exp])
        new(f'K{n:03d}',str(n));exp=n+1;continue
      cur['t']+=f' «{n}» ';log.append(['ayah number that looked like an item',cur['id'],n]);continue
    l=re.sub(r'^# ?','',l);P=re.split(r'(PageV\d+P\d+)',l)
    for x in P:
      z=re.match(r'PageV(\d+)P(\d+)',x)
      if z:
        if z[1]=='01':page=int(z[2])+1
        continue
      if not x.strip():continue
      if cur is None:new(f'S{sura:03d}',None)
      cur['t']+=('\n' if cur['t'] and not cur['t'].endswith(' ') and x is P[0] else ' ')+x.strip();cur['p'][1]=page
  return U,log
def unitsB(s):
  s=s.replace('@QB@','{').replace('@QE@','}');s=re.sub(r'PageV\d+P\d+|%',' ',s);O={};fx={(208,308):308,(419,469):469,(544,554):554};exp=1;id='K000';O[id]=''
  for l in s.split('\n'):
    l=re.sub(r'^# ?','',l)
    for k,x in enumerate(re.split(r'(\$ سورة [^\n{}\d]{0,16})',l)):
      m=re.match(r'(\d+) (?:(م) )?(?=\D)',x) if k==0 else None
      if m:
        n=int(m[1]);n=fx.get((n,exp),n)
        if m[2]:id='K267b';O[id]='';x=x[m.end():]
        elif 0<=n-exp<=1:id=f'K{n:03d}';O[id]='';exp=n+1;x=x[m.end():]
      if x.startswith('$'):continue
      O[id]+=' '+x
  return O
QT=re.compile(r'\{([^{}]*)\}')
def sayn(t,sec):
  """the surah named in the words that lead to a quote; the last one named wins; 'this surah' is the chapter"""
  best=(-1,None)
  for n in ALK:
    for m in re.finditer(rf'(?:في|سورة|وفي|وسورة|في سورة|من|و|كما في|أما|أما في) ?{n}(?![\u0621-\u064a])',t):
      if m.end()>best[0] or m.end()==best[0] and best[1] is None:best=(m.end(),AL[n])
  for m in re.finditer('هذه السورة|فيها|هنا|هاهنا',t):
    if m.end()>best[0]:best=(m.end(),sec)
  return best[1]
def main(D):
  A=quran();K=[a['k'] for a,_ in A];ix={k:i for i,k in enumerate(K)}
  W=[];own=[]
  for i,(a,_) in enumerate(A):
    for j,w in enumerate(a['w']):W.append(nz(w[0]));own.append((i,j))
  W1=[squeeze(x) for x in W];first=C.defaultdict(list)
  for i,x in enumerate(W1):first[hard(x)].append(i)
  def find(q):
    z=[squeeze(nz(x)) for x in words(q)]
    if not z:return[],0
    # a word of the mushaf may be written as two today (يا أيها) and the other way round: compared as one run of letters
    T=''.join(z);H=squeeze(hard(T));o=[]
    st=set()
    for k in range(1,min(3,len(z))+1):st|=set(first.get(hard(squeeze(''.join(z[:k]))),[]))
    for s in st:
      acc='';e=s
      while e<len(W1) and own[e][0]-own[s][0]<4 and K[own[e][0]].split(':')[0]==K[own[s][0]].split(':')[0] and len(squeeze(hard(acc)))<len(H):acc+=W1[e];e+=1
      if squeeze(hard(acc))==H:
        o.append((own[s][0],own[s][1],own[e-1][1]+1 if own[e-1][0]==own[s][0] else len(A[own[s][0]][0]['w']),difflib.SequenceMatcher(None,acc,T).ratio(),own[e-1][0],own[e-1][1]+1))
    if not o:return[],0
    m=max(x[3] for x in o);return[x for x in o if x[3]>=m-.03 and x[3]>.7],m
  U,log=unitsA(raw(D+'/a.txt'));OB=unitsB(raw(D+'/b.txt'));out=[];M=[];cnt=C.Counter();var=0;rep=[]
  held={}
  for x,y in zip(U,U[1:]):
    if y['id'] not in OB:held[y['id']]=held.get(x['id'],x['id'])
  EYE=J('tools/book-src/karmani-eye.json')
  for u in U:
    t=re.sub(' +',' ',u['t']).replace(' \n','\n').strip();sec=u['s'];b=OB.get(held.get(u['id'],u['id']),'')
    t=re.sub(r'(?<![\u0621-\u064a])و\d{1,3}','',t)
    # the editor's ayah numbers, kept as evidence and taken out of the author's words
    numA=[(m.start(),int(m[1])) for m in re.finditer(r'[« ](\d{1,3})(?=[» ]|$)',t)]
    clean=re.sub(r' ?«\d+» ?|(?<![\u0621-\u064a\d])\d{1,3}(?![\u0621-\u064a\d]) ?',' ',t);clean=re.sub('[ ]+',' ',clean).replace(' \n','\n').replace('\n ','\n').strip();clean=re.sub(r'\n{2,}','\n',clean);clean=re.sub('^م (?=قوله)','',clean)
    # quotes of copy b with the numbers after them
    qb=[]
    for m in QT.finditer(b):
      n=re.match(r'\s*((?:\d{1,3}\s+)+)',b[m.end():]+' ');qb.append((''.join(nz(x) for x in words(m[1])),[int(x) for x in n[1].split()] if n else []))
    sb=[x[0] for x in qb];qs=list(QT.finditer(clean));sa=[''.join(nz(x) for x in words(m[1])) for m in qs];pair={}
    for op in difflib.SequenceMatcher(None,sa,sb,autojunk=False).get_matching_blocks():
      for k in range(op.size):pair[op.a+k]=op.b+k
    last=0;q=[];ctx=sec or 1
    for k,m in enumerate(qs):
      lead=clean[last:m.start()];last=m.end();nm=sayn(lead,sec)
      if nm:ctx=nm
      elif re.search('قوله|وبعده|بعده|قبله|وقبله',lead) and '\n' in lead:ctx=sec
      L,_=find(m[1]);n=[]
      if k in pair:
        j=pair[k]
        # several quotes in a row share the numbers that stand after the last of them
        while j<len(qb) and not qb[j][1] and j-pair[k]<3 and re.fullmatch(r'\s*(و\s*)?',b[[x for x in QT.finditer(b)][j].end():][:3].split('{')[0]):j+=1
        if j<len(qb):n=qb[j][1]
      txt=m[1].strip();r=lambda L:[x for i,u0,v0,_,z,v1 in L for x in [[K[i],u0,v0]]+[[K[y],0,v1 if y==z else len(A[y][0]['w'])] for y in range(i+1,z+1)]]
      if not words(txt) or txt=='قوله':continue
      S=lambda s:[x for x in L if K[x[0]].startswith(f'{s}:')]
      ok=[x for x in L if int(K[x[0]].split(':')[1]) in n];c1=[x for x in ok if K[x[0]].startswith(f'{ctx}:')]or[x for x in ok if K[x[0]].startswith(f'{sec}:')]
      if c1:how,g=('both',c1)
      elif len({x[0] for x in S(ctx)})==1:how,g=('text',S(ctx))
      elif len({x[0] for x in L})==1:how,g=('quran',L)
      elif L:how,g=('many',S(ctx) or L)
      else:how,g=('none',[])
      if how=='both' and len({x[0] for x in g})>1 and len(n)<len({x[0] for x in g}):how='many'
      q.append([txt,how,g,n,L])
    # a word said again inside an item is a word of the ayat the item is about: looked for there before it is called uncertain
    it={x[0] for z in q if z[1]=='both' or z[1]=='quran' and len(z[0].split())>1 for x in z[2]}
    for k,(txt,how,g,n,L) in enumerate(q):
      if how in('many','text'):
        g1=[x for x in L if x[0] in it]
        if g1:how,g=('item',g1)
      if txt in EYE.get(u['id'],{}):how,g='eye',[(ix[a],x0,y0,1,ix[a],y0) for a,x0,y0 in EYE[u['id']][txt]]
      cnt[how]+=1;e={'q':txt,'how':how,'at':r(g[:8])}
      if len(g)>8:e['more']=len(g)-8
      if n:e['no']=n
      q[k]=e
    wa=words(re.sub(r'\d','',clean));wb=words(re.sub(r'\d','',b));V=[];grp=u['id'] in held or u['id'] in held.values()
    for op in difflib.SequenceMatcher(None,[nz(x)for x in wa],[nz(x) for x in wb],autojunk=False).get_opcodes():
      if op[0]!='equal' and not(grp and max(op[2]-op[1],op[4]-op[3])>5) and ''.join(nz(x) for x in wa[op[1]:op[2]])!=''.join(nz(x) for x in wb[op[3]:op[4]]):V.append([' '.join(wa[max(0,op[1]-2):op[1]]),' '.join(wa[op[1]:op[2]])[:160],' '.join(wb[op[3]:op[4]])[:160]])
    var+=len(V)
    pg=[u['p'][0],u['p'][1]];x={'id':u['id'],'no':u['no'],'s':sec,'p':pg,'u':[f'https://shamela.ws/book/3580/{p-62}' for p in dict.fromkeys(pg)],'ar':clean,'n':len(wa),'sha':sha(clean)}
    if V:x['var']=V
    if u['id']=='K230':x['note']='ในต้นฉบับ ข้อ 231 (أفلم يسيروا) ไม่มีเลขของตนเอง เนื้อความต่ออยู่ในข้อนี้'
    out.append(x);M.append({'id':u['id'],'q':q})
  os.makedirs(os.path.join(R,B),exist_ok=True)
  with open(os.path.join(R,B,'source.jsonl'),'w',encoding='utf-8') as f:
    for x in out:f.write(json.dumps(x,ensure_ascii=False,separators=(',',':'))+'\n')
  return out,M,cnt,log,var,OB,U

ST=['new','translated','compared','with-scholar','scholar','publish']
def L(f):return [json.loads(l) for l in open(os.path.join(R,f),encoding='utf-8') if l.strip()]
def W_(f,o,lines=False):
  with open(os.path.join(R,f),'w',encoding='utf-8') as h:
    if lines:
      for x in o:h.write(json.dumps(x,ensure_ascii=False,separators=(',',':'))+'\n')
    else:json.dump(o,h,ensure_ascii=False,separators=(',',':'))
def live(D,U):
  """every page set beside the page as it stands on shamela.ws now: [page, words here and not there]"""
  import html,glob
  o=[];T=C.defaultdict(list);tot=0
  if not os.path.exists(D+'/live/1.html'):return None
  there=[]
  for i in range(1,197):
    t=open(f'{D}/live/{i}.html',encoding='utf-8').read();assert f'data-page-num="{i+62}"' in t,i
    a=t.index('<div class="nass');b=t.index('bu_load_next') if 'bu_load_next' in t else len(t);x=re.sub(r'<a [^>]*btn_tag.*?</a>',' ',t[a:b],flags=re.S);there+=[(nz(w),i+62) for w in words(re.sub('[\u064b-\u0655\u0670\u0640]','',html.unescape(re.sub('<[^>]+>',' ',x))))]
  here=[(nz(w),u['id']) for u in U for w in words(u['t'])]
  bad=[]
  for op in difflib.SequenceMatcher(None,[x[0] for x in there],[x[0] for x in here],autojunk=False).get_opcodes():
    if op[0]!='equal':
      x=''.join(z[0] for z in there[op[1]:op[2]]);y=''.join(z[0] for z in here[op[3]:op[4]])
      if x!=y:bad.append([there[min(op[1],len(there)-1)][1],x[:80],y[:80]])
  return {'words_there':len(there),'words_here':len(here),'differences':bad}
def prep(D):
  U,M,cnt,log,var,OB,raw_=main(D);A={a['k']:a for a,_ in quran()};P=J('data/phrase.json');tw=J('data/twin.json');N=J('tools/twin-src/notes.json')
  # pairs: two places the author sets side by side in one item, where both are certain
  sure={'both','eye','quran'};pairs={};amap=[]
  for x in M:
    ks=[]
    for q in x['q']:
      if (q['how'] in sure and (q['how']!='quran' or len(q['q'].split())>1) or q['how']=='text' and len(q['q'].split())>2) and q['at'] and q['at'][0][0] not in ks:ks.append(q['at'][0][0])
    x['ayat']=ks;amap.append(x)
  W_(B+'ayah-map.json',amap)
  # where the work already done stands
  prior=C.defaultdict(list)
  for k,v in N.items():
    for n in v:
      if 'กิรมานีย์' in n['by']:
        ids=[f'K{int(z):03d}' for z in re.findall(r'\d+',n['at'].split('หน้า')[0])] if 'ข้อ' in n['at'] else []
        prior[n.get('km') or (ids[0] if ids else '?')].append(k)
  # sheets: whole items, in the book's order, about a thousand words each; a surah is not cut when it need not be
  bt=[];cur=[];w=0
  for x in U:
    if cur and (w+x['n']>1150 or w>800 and x['s']!=cur[-1]['s']):bt.append(cur);cur=[];w=0
    cur.append(x);w+=x['n']
  bt.append(cur);Q=[];mp={x['id']:x for x in M};os.makedirs(os.path.join(R,B,'sheets'),exist_ok=True)
  for f in os.listdir(os.path.join(R,B,'sheets')):os.remove(os.path.join(R,B,'sheets',f))
  for i,b in enumerate(bt,1):
    o=[f'@sheet b{i:02d} {b[0]["id"]}-{b[-1]["id"]} {sum(x["n"] for x in b)} words'];th={}
    for x in b:
      o.append(f'#{x["id"]} {x["sha"]} {"ข้อ "+x["no"] if x["no"] else "ไม่มีเลขข้อ"} หน้า {x["p"][0]}'+(f'–{x["p"][1]}' if x['p'][1]!=x['p'][0] else '')+(f' ซูเราะฮ์ {x["s"]}' if x['s'] else ''))
      it=iter([q for q in mp[x['id']]['q']]);nx=next(it,None)
      def mark(m):
        nonlocal nx
        if nx is None or m[1].strip()!=nx['q']:return m[0]
        q=nx;nx=next(it,None);a=list(dict.fromkeys(z[0] for z in q['at']));y=m[0]+'⟦'+(' '.join(a[:3]) if a else '?')+('?' if q['how']=='many' else '')+'⟧'
        if q['how']!='many':
          for k,u,v in q['at']:
            a=A[k];g=[z for z in P['p'].get(k,[]) if z[1]>u and z[0]<v] if P['n'].get(k,[0])[0]==len(a['th']) else []
            t=a['th'][g[0][2]:g[-1][3]] if g else a['th'];t=re.sub(r'\[\d+\]','',t).strip();l=th.setdefault(k,[])
            if not any(t in z for z in l):l[:]=[z for z in l if z not in t]+[t]
        return y
      o.append(QT.sub(mark,x['ar']));assert nx is None,x['id']
      for v in x.get('var',[]):
        if v[2] and len(v[1])+len(v[2])<90:o.append(f'! อีกฉบับดิจิทัลเป็น: {v[0]} {v[2]} (ฉบับนี้: {v[1] or "ไม่มี"})')
      if x.get('note'):o.append('! '+x['note'])
      e={'id':x['id'],'sheet':f'b{i:02d}','n':x['n'],'sha':x['sha'],'st':'new'}
      if prior.get(x['id']):e['summary_exists']=prior[x['id']]
      Q.append(e)
    o.append('@ayat คำแปลในแอปของอายะฮ์ที่ยกในชุดนี้ (เฉพาะช่วงที่เกี่ยวเมื่อรู้ช่วงแน่นอน)')
    for k in sorted(th,key=lambda z:[int(y) for y in z.split(':')]):o.append(k+' '+' … '.join(th[k]))
    open(os.path.join(R,B,'sheets',f'b{i:02d}.txt'),'w',encoding='utf-8').write('\n'.join(o)+'\n')
  W_(B+'translation-queue.jsonl',Q,True)
  lv=live(D,raw_);ids=[x['id'] for x in U];al=[q for x in M for q in x['q']];shas=[x['sha'] for x in U]
  PR={tuple(sorted((a,b),key=lambda z:[int(y) for y in z.split(':')])) for x in M for n,a in enumerate(x['ayat']) for b in x['ayat'][n+1:] if len(x['ayat'])<7};have={(a,y[0]) for a,v in tw['r'].items() for y in v}
  rep={'book':'karmani','items':len(U),'numbered':sum(1 for x in U if x['no']),'words':sum(x['n'] for x in U),'letters':sum(len(x['ar']) for x in U),'pages':[U[0]['p'][0],U[-1]['p'][1]],'pages_missing':[p for p in range(63,259) if not any(x['p'][0]<=p<=x['p'][1] for x in U)],'chapters':len({x['s'] for x in U if x['s']}),'surahs_without_chapter':[s for s in range(1,115) if s not in {x['s'] for x in U}],
   'same_text_twice':[k for k,n in C.Counter(shas).items() if n>1],'order_ok':all(a['p'][0]<=b['p'][0] and a['s']<=b['s'] for a,b in zip(U,U[1:])),'sheets':len(bt),'quotes':len(al),'quotes_by_certainty':dict(C.Counter(q['how'] for q in al)),'items_with_sure_ayat':sum(1 for x in M if x['ayat']),'ayat_named_sure':len({k for x in M for k in x['ayat']}),
   'pairs_named_by_author':len(PR),'of_them_already_computed':sum(1 for a,b in PR if (a,b) in have or (b,a) in have),'against_second_copy':{'copy':'OpenITI JK000463','places_different':var},'against_shamela_today':lv,'numbering':log,'wait_for_an_eye':[[x['id'],q['q'],q['how']] for x in M for q in x['q'] if q['how'] in('many','none')],'summaries_already_made':{k:v for k,v in prior.items()}}
  json.dump(rep,open(os.path.join(R,B,'validation-report.json'),'w',encoding='utf-8'),ensure_ascii=False,indent=1)
  print({k:v for k,v in rep.items() if k not in('numbering','wait_for_an_eye','against_shamela_today')});print('live',lv and (lv['words_there'],lv['words_here'],len(lv['differences']),lv['differences'][:12]))
# --- the translation coming back -------------------------------------------------
FORM="""#K115 <sha>      as it stands in the sheet
t ...            the whole item in Thai, nothing left out; a new t for a new paragraph. Every {quote} of the Quran stays in { } : as many as in the Arabic
b ...            the same in one or two short sentences, out of t only (at most 260 letters)
d 6:151|17:31|<words of the Arabic item, copied>|<what differs there, as the author says it>     0 or more
w ...            the reason or setting the author gives, if he gives one
x ...            what the translator is not sure of"""
CODE={'@':'อัลลอฮ์','~':'อัลกุรอาน','^':'อายะฮ์','&':'ผู้ทรงสูงส่ง','*':'ผู้ทรงมหาบริสุทธิ์'}
def X(t):
  for a,b in CODE.items():t=t.replace(a,b)
  return t.strip()
BS=[B,'books/tafsir/'] # al-Karmani's book; the passages of tafsir that are shown beside a pair
allL=lambda f:[x for b in BS for x in L(b+f)]
def read(files):
  U={x['id']:x for x in allL('source.jsonl')};M={x['id']:x['q'] or [{'at':[[k]]} for k in x['ayat']] for b in BS for x in J(b+'ayah-map.json')};AK={a['k'] for a,_ in quran()};T={};E_=[];N_=[]
  for f in files:
    c=None
    for n,l in enumerate(open(f,encoding='utf-8'),1):
      l=l.rstrip('\n');at=f'{os.path.basename(f)}:{n}';e=lambda m:E_.append(f'{at} {m}')
      if not l.strip() or l.startswith(('```','//')):continue
      if l[0]=='#':
        z=l[1:].split();c=None
        if not z or z[0] not in U:e('no such item '+l[:20]);continue
        if z[0] in T:e('item twice '+z[0]);continue
        if len(z)<2 or z[1]!=U[z[0]]['sha']:e(f'{z[0]}: the Arabic is not the one in source.jsonl (sha)')
        c=T[z[0]]=dict(t=[],b='',d=[],w=[],x=[],at=at);continue
      if c is None or l[1:2]!=' ' or l[0] not in 'tbdwx':e('unknown line '+l[:30]);continue
      k,v=l[0],X(l[2:])
      if k=='b':
        if c['b']:e('two summaries')
        c['b']=v
      elif k=='d':c['d'].append([y.strip() for y in l[2:].split('|')])
      else:c[k].append(v)
  for k,c in T.items():
    u=U[k];e=lambda m:E_.append(f'{k}: {m}');t='\n'.join(c['t']);own={z[0] for q in M[k] for z in q['at']}
    if not t or not c['b']:e('needs t and b');continue
    a,b=len(QT.findall(u['ar'])),len(QT.findall(t))
    if a!=b:e(f'{a} quotes of the Quran in the Arabic, {b} in the Thai')
    if len(c['b'])>260:e(f'summary of {len(c["b"])} letters')
    h=len(t)/len(u['ar'])
    if u['n']>12 and not .75<h<4:e(f'length {h:.1f} times the Arabic: something missing or added?')
    if re.search('ฮฺ|ศ็อลลัลลอฮุ|ซอลลัล',t+c['b']):e('ฮ์ not ฮฺ, and ﷺ only')
    for d in c['d']:
      if len(d)!=4:e('d needs 4 parts');continue
      for y in d[:2]:
        if y not in AK:e('no such ayah '+y)
        elif y not in own:N_.append(f'{k}: {y} is not among the ayat found in this item, look again')
      if nz(d[2]) not in nz(u['ar']):e('d: these words are not in the Arabic: '+d[2])
  return T,E_,N_
def queue():return allL('translation-queue.jsonl')
def keep(Q):
  for b in BS:
    own={x['id'] for x in L(b+'source.jsonl')};W_(b+'translation-queue.jsonl',[q for q in Q if q['id'] in own],True)
def take():
  import glob
  T,E_,N_=read(sorted(glob.glob(os.path.join(R,'src/km/*.txt'))));print(*N_,sep='\n')
  if E_:print(*E_,sep='\n');print(len(E_),'to mend, nothing written');sys.exit(1)
  Q=queue()
  for q in Q:
    k=q['id']
    if k in T:
      h=sha(json.dumps([T[k][z] for z in 'tbdw'],ensure_ascii=False))
      # words changed after they were checked are unchecked again
      if q['st']=='new' or q.get('tr')!=h:q.update(st='translated',tr=h);q.pop('by',None);q.pop('pub',None)
    elif q['st']!='new':sys.exit(k+': its translation is gone from src/km')
  keep(Q);site(T,Q);print(len(T),'of',len(Q),'items translated',dict(C.Counter(q['st'] for q in Q)))
def site(T=None,Q=None):
  """data/book.json (which item speaks of which ayah, light) and data/book/N.json (the items, sixty in each, fetched only when one is opened). Of a translation only the whole text (t) goes there; the short summary (b) is kept in src/km for checking and never shown as the scholar's words"""
  import glob
  if T is None:T=read(sorted(glob.glob(os.path.join(R,'src/km/*.txt'))))[0]
  Q={q['id']:q for q in(Q or queue())};U=L(B+'source.jsonl');M=J(B+'ayah-map.json');A=C.defaultdict(list);I={};P=C.defaultdict(dict)
  for i,(u,m) in enumerate(zip(U,M)):
    q=Q[u['id']];k=u['id'];pub=q.get('pub') and q['st'] in('compared','with-scholar','scholar') and k in T;f=i//60
    for a in m['ayat'][:5]:A[a].append(k)
    # last: 0 not translated · 1 translated, waits to be compared and let out · 2 let out · 3 let out and passed by a scholar
    I[k]=[u['no'] or '',u['p'][0],u['p'][1],u['s'],f,m['ayat'][:2],(3 if q['st']=='scholar' else 2) if pub else int(k in T)]
    x={'ar':u['ar'],'q':[z['at'][0][0] if z['how'] in('both','quran','eye','text') and z['at'] else 0 for z in m['q']]}
    if pub:x['th']=T[k]['t']
    P[f][k]=x
  for u in L(BS[1]+'source.jsonl'):
    q=Q[u['id']];k=u['id'];pub=q.get('pub') and q['st'] in('compared','with-scholar','scholar') and k in T
    I[k]=['',u['p'][0],u['p'][1],u['s'],'t',u['ayat'],(3 if q['st']=='scholar' else 2) if pub else int(k in T),u['src'],u['at']];P['t'][k]={'ar':u['ar'],'q':[],'u':u['u'],**({'th':T[k]['t']} if pub else {})}
  os.makedirs(os.path.join(R,'data/book'),exist_ok=True)
  W_('data/book.json',{'v':2,'src':{'km':['อัลกิรมานีย์','البرهان في توجيه متشابه القرآن','دار الفضيلة'],'ik':['ตัฟซีรอิบนุกะษีร','تفسير القرآن العظيم','دار طيبة'],'rz':['ตัฟซีรอัรรอซีย์','مفاتيح الغيب','دار إحياء التراث العربي']},'a':dict(A),'i':I})
  for f,x in P.items():W_(f'data/book/{f}.json',x)
def mark(ids,st,by):
  """compared: set beside the Arabic by someone other than who wrote it · scholar: only with the scholar's name · publish: the owner's word"""
  if st not in ST[2:]:sys.exit('one of '+' '.join(ST[2:]))
  if not by.strip():sys.exit('who? --by NAME')
  Q=queue();z=set(ids);n=0
  for q in Q:
    if q['id'] in z or q['sheet'] in z:
      if q['st']=='new':sys.exit(q['id']+' has no translation')
      if st=='publish':
        if q['st']=='translated':sys.exit(q['id']+' was not compared with the Arabic yet')
        q['pub']=by
      else:q['st']=st;q.setdefault('by',{})[st]=by
      n+=1
  keep(Q);site(None,Q);print(n,'marked',st,'by',by)
if __name__=='__main__':
  a=sys.argv[1:]
  if a[:1]==['prep'] and len(a)>1:prep(a[1]);site()
  elif a[:1]==['check'] and len(a)>1:
    T,E_,N_=read(a[1:]);print(*N_,*E_,sep='\n');print(len(T),'items',len(E_),'to mend');sys.exit(bool(E_))
  elif a[:1]==['take']:take()
  elif a[:1]==['mark'] and '--by' in a and len(a)>4:i=a.index('--by');mark(a[1:i-1],a[i-1],' '.join(a[i+1:]))
  elif a[:1]==['form']:print(FORM)
  elif a[:1]==['left']:
    Q=queue();print(dict(C.Counter(q['st'] for q in Q)),'sheets with work left:',*dict.fromkeys(q['sheet'] for q in Q if q['st']=='new'))
  else:print(__doc__);print('check FILE.. · take (src/km/*.txt into the site) · mark ID|SHEET.. compared|with-scholar|scholar|publish --by NAME · form · left')
