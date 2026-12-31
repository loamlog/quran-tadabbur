"""The names of Allah, word by word. A word counts when its form is a name AND our word-by-word Thai speaks of Allah there
(ทรง / พระผู้). Everything else with the same form goes to a list for a person to check."""
import json,re,unicodedata as U
from collections import defaultdict,Counter
D='/home/claude/quran-tadabbur/data/'
bare=lambda s:''.join({'ٱ':'ا','أ':'ا','إ':'ا','آ':'ا','ى':'ي','ؤ':'و','ئ':'ي'}.get(c,c) for c in s if U.category(c)=='Lo' and c not in 'ۦۥۧ')
# name : (root, bare word forms after و ف ب ل ال are taken off, count in the reference list)
N='''الرحمن|ر ح م|رحمن|57
الرحيم|ر ح م|رحيم رحيما|114
الملك|م ل ك|ملك|5
القدوس|ق د س|قدوس|2
السلام|س ل م|سلم|1
المؤمن|ا م ن|مومن|1
المهيمن|ه م ن|مهيمن|1
العزيز|ع ز ز|عزيز عزيزا|88
الجبار|ج ب ر|جبار|1
المتكبر|ك ب ر|متكبر|1
الخالق|خ ل ق|خلق|7
البارئ|ب ر ا|باري باريكم|1
المصور|ص و ر|مصور|1
الغفار|غ ف ر|غفر غفار غفارا|5
القهار|ق ه ر|قهر قهار|6
الوهاب|و ه ب|وهاب|3
الرزاق|ر ز ق|رزاق|1
الفتاح|ف ت ح|فتاح|1
العليم|ع ل م|عليم عليما|152
السميع|س م ع|سميع سميعا|45
البصير|ب ص ر|بصير بصيرا|42
الحكم|ح ك م|حكما|1
اللطيف|ل ط ف|لطيف لطيفا|7
الخبير|خ ب ر|خبير خبيرا|44
الحليم|ح ل م|حليم حليما|11
العظيم|ع ظ م|عظيم|6
الغفور|غ ف ر|غفور غفورا|91
الشكور|ش ك ر|شكور|4
العلي|ع ل و|علي عليا|8
الكبير|ك ب ر|كبير كبيرا|6
الحفيظ|ح ف ظ|حفيظ|3
المقيت|ق و ت|مقيتا|1
الحسيب|ح س ب|حسيبا|3
الكريم|ك ر م|كريم|2
الرقيب|ر ق ب|رقيب رقيبا|3
المجيب|ج و ب|مجيب|1
الواسع|و س ع|وسع وسعا|9
الحكيم|ح ك م|حكيم حكيما|91
الودود|و د د|ودود|2
المجيد|م ج د|مجيد|2
الشهيد|ش ه د|شهيد شهيدا|19
الحق|ح ق ق|حق|10
الوكيل|و ك ل|وكيل وكيلا|13
القوي|ق و ي|قوي قويا|9
المتين|م ت ن|متين|1
الولي|و ل ي|ولي وليا ولينا وليهم وليي وليهما|8
الحميد|ح م د|حميد حميدا|17
المحيي|ح ي ي|محي|2
الحي|ح ي ي|حي|5
القيوم|ق و م|قيوم|3
الواحد|و ح د|وحد وحدا|22
الصمد|ص م د|صمد|1
القادر|ق د ر|قادر قدر قدرون قدرين|7
المقتدر|ق د ر|مقتدر مقتدرا|3
الأول|ا و ل|اول|1
الآخر|ا خ ر|اخر|1
الظاهر|ظ ه ر|ظهر|1
الباطن|ب ط ن|باطن|1
المتعال|ع ل و|متعال|1
البر|ب ر ر|بر|1
التواب|ت و ب|تواب توابا|11
العفو|ع ف و|عفو عفوا|5
الرءوف|ر ا ف|رءوف روف|10
مالك الملك|م ل ك|ملك|1
الغني|غ ن ي|غني غنيا|18
النور|ن و ر|نور|1
الهادي|ه د ي|هاد هاديا|2
البديع|ب د ع|بديع|2'''
NA=[(a,b,set(c.split()),int(d)) for a,b,c,d in(x.split('|') for x in N.split('\n'))]
def strip(b):
  o={b};x=b
  for _ in range(3):
    if x[:1] in 'وفبلءاك' and len(x)>2: x=x[1:];o.add(x)
  for y in list(o):
    if y.startswith('ال'): o.add(y[2:])
    if y.startswith('لل'): o.add(y[2:])
  return o
def scan():
  S,Q=defaultdict(list),defaultdict(list)
  for i in range(31):
    for A in json.load(open(D+f'q{i}.json')).values():
      for a in A:
        for j,w in enumerate(a['w'],1):
          if w[3]=='คำกริยา': continue
          b=strip(bare(w[0]));r=bare(w[2].replace(' ',''))
          for nm,root,f,c in NA:
            if bare(root.replace(' ',''))==r and b&f:
              g=w[1];ok=('ทรง' in g or g.startswith(('พระผู้','แด่พระผู้')) or 'พระผู้ทรง' in g) and not re.search('ทรงคุณธรรม|อันทรงเกียรติ|ทรงเกียรติ$',g)
              (S if ok else Q)[nm].append((a['k'],j,w[0],g))
  return S,Q
if __name__=='__main__':
  S,Q=scan();t=0
  for nm,_,_,c in NA:
    t+=len(S[nm]);d=len(S[nm])-c
    print(nm,len(S[nm]),'ref',c,('  DIFF %+d'%d if d else ''),'| to check',len(Q[nm]),[(q[0],q[3][:26]) for q in Q[nm]][:9] if d<0 and len(Q[nm])<140 else '')
  print('sum',t,sum(x[3] for x in NA))
# read one by one: the verse itself says this word of Allah, though our Thai lacks ทรง
ADD={'الرحمن':'17:110#6','الغفار':'20:82#2','النور':'24:35#2','الكريم':'27:40#38','الشهيد':'4:79#18 6:19#8 10:29#3 10:46#12 13:43#9 17:96#4 29:52#6 46:8#20 48:28#14',
'الوكيل':'3:173#17 4:81#24 4:132#10 4:171#53 6:102#16 11:12#27 12:66#24 17:65#9 33:3#6 73:9#9','الواحد':'2:133#24 2:163#3 4:171#38 5:73#14 6:19#33 9:31#16 14:52#10 16:22#3 16:51#10 18:110#11 21:108#8 22:34#16 29:46#22 41:6#11'}
# not a name of Allah, or scholars differ: left out, listed for a person
OUT='41:41#9 12:76#33 9:13#15 33:37#23 1:4#1 23:18#13 23:95#7 70:40#7 75:4#2 77:23#3'.split()
FIND={'الملك':['20:114','23:116','59:23','62:1','114:2'],'الحق':['6:62','10:30','10:32','22:62','23:116']}
def build():
  S,Q=scan();T={};R=defaultdict(list)
  for i in range(31):
    for P in json.load(open(D+f'q{i}.json')).values():
      for a in P:T[a['k']]=a['w']
  for nm,L in S.items():
    for k,j,w,g in L:
      n=nm
      if f'{k}#{j}' in OUT and not(nm=='مالك الملك'): continue
      if g.startswith('อัน'): print('left out',k,j,w,g);continue
      if nm=='الملك': continue
      if nm=='مالك الملك' and k!='3:26': continue
      if nm=='العلي' and k in('87:1','92:20'): n='الأعلى'
      if nm=='الخالق' and 'ٱلۡخَلَّٰقُ' in w: n='الخلاق'
      R[k].append((j,n))
  for nm,s in ADD.items():
    for x in s.split():
      k,j=x.split('#');R[k].append((int(j),nm))
  for nm,ks in FIND.items():
    for k in ks:
      c=[j for j,w in enumerate(T[k],1) if bare(w[0])=={'الملك':'الملك','الحق':'الحق'}[nm] or (k=='114:2' and bare(w[0])=='ملك')]
      if k=='10:32': c=c[:1]  # your Lord, the Truth; the second is truth against error
      assert len(c)==1,(nm,k,c,[w[0] for w in T[k]]);R[k].append((c[0],nm))
  C=Counter(n for v in R.values() for _,n in v);ref={a:d for a,_,_,d in NA}
  print('names',len(C),'words',sum(C.values()),'ayat',len(R));print('differs from the reference list',{n:(C[n],ref.get(n)) for n in set(C)|set(ref) if C[n]!=ref.get(n)})
  for v in R.values(): assert len({j for j,_ in v})==len(v),v
  return {k:sorted(set(v)) for k,v in R.items()}
if __name__=='__main__': json.dump(build(),open('/tmp/s2/asma.json','w'),ensure_ascii=False)
