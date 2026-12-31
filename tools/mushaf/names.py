"""Which words hold the name Allah, and which part of the printed glyph it is. Text and positions are never touched."""
import json,unicodedata as U
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.recordingPen import DecomposingRecordingPen
D='/home/claude/quran-tadabbur/data/'
bare=lambda s:''.join({'ٱ':'ا','أ':'ا','إ':'ا','آ':'ا'}.get(c,c) for c in s if (U.category(c)=='Lo' and c not in 'ۦۥۧ'))
PRE={'والله':1,'ولله':1,'بالله':1,'تالله':1,'فالله':1,'ابالله':2,'وتالله':2}
WHOLE={'الله','لله','فلله','اللهم','ءالله'}
MERGE={'2:181':3,'8:6':4,'13:37':8,'15:7':1,'27:20':4,'36:22':1}
def find():
  R={}
  for i in range(31):
    for A in json.load(open(D+f'q{i}.json')).values():
      for a in A:
        for j,w in enumerate(a['w'],1):
          if w[2]=='ا ل ه' and bare(w[0]) in PRE.keys()|WHOLE:
            n=j+(1 if a['k'] in MERGE and j>MERGE[a['k']] else 0);R[a['k'],n]=PRE.get(bare(w[0]),0)
  assert len(R)==2704,len(R);return R
def contours(font,g):
  p=DecomposingRecordingPen(font.getGlyphSet());font.getGlyphSet()[g].draw(p);C=[];c=[]
  for op,a in p.value:
    c.append((op,a))
    if op in('closePath','endPath'):
      P=[q for _,x in c for q in x if q];X=[q[0] for q in P];Y=[q[1] for q in P];C.append((c,min(X),max(X),min(Y),max(Y)));c=[]
  return C
def path(cs):
  s=SVGPathPen(None)
  for c in cs:
    for op,a in c[0]: getattr(s,op)(*a)
  return s.getCommands()
def html(font,code,skip):
  cm=font.getBestCmap();adv=[font['hmtx'][cm[ord(c)]][0] for c in code];i=max(k for k,a in enumerate(adv) if a>0);a,ch,z=code[:i],code[i],code[i+1:]
  if not skip: return f'{a}<s class="al">{ch}</s>{z}'
  C=contours(font,cm[ord(ch)]);inner=lambda c:any(o is not c and o[1]<=c[1] and o[2]>=c[2] and o[3]<=c[3] and o[4]>=c[4] for o in C)
  B=sorted([c for c in C if not inner(c) and c[4]-c[3]>620 and c[3]<500 and c[4]>250],key=lambda c:-(c[1]+c[2]))
  cut=B[skip][2]
  pre=[c for c in C if (c[1]+c[2])/2>cut];nm=[c for c in C if c not in pre];h=font['hhea']
  return f'{a}<s class="ap">{ch}<svg viewBox="0 {-h.ascent} {adv[i]} {h.ascent-h.descent}" aria-hidden="true"><g transform="scale(1 -1)"><path d="{path(pre)}"/><path class="al" d="{path(nm)}"/></g></svg></s>{z}'
