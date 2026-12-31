"""python3 plates.py FOLDER   after plates.mjs. Outlines are copied, never redrawn: fonts/surah.woff2 (U+E001-E072 the 114 names, U+E100 the long basmalah without the name of Allah, U+E101 that name) and mushaf/band.svg."""
import json,sys,os
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.t2CharStringPen import T2CharStringPen
import pathops
D=sys.argv[1];R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../..');d=json.load(open(D+'/plates.json'));K=30
def path(o,f,rule):
  p=pathops.Path(fillType=rule);pen=p.getPen();op=False
  for q,*v in o:
    a=[f(v[i],v[i+1]) for i in range(0,len(v),2)]
    if q=='M':
      if op: pen.closePath()
      pen.moveTo(a[0]);op=True
    elif q=='L': pen.lineTo(a[0])
    elif q=='Q': pen.qCurveTo(*a)
    elif q=='C': pen.curveTo(*a)
    elif q=='Z' and op: pen.closePath();op=False
  if op: pen.closePath()
  p.simplify(fix_winding=True,keep_starting_points=True);return p
G={'.notdef':(None,500)};cm={}
def glyph(n,u,o,box,rule):
  # pages 1 and 2 are printed smaller
  x0,y0,x1,y1=box;c=(y0+y1)/2;pen=T2CharStringPen((x1-x0)*K+60,None);path(o,lambda x,y:((x-x0)*K+30,350-(y-c)*K),rule).draw(pen);G[n]=(pen.getCharString(),round((x1-x0)*K+60));cm[u]=n
NZ,EO=pathops.FillType.WINDING,pathops.FillType.EVEN_ODD
for s in range(1,115): z=d['names'][str(s)];K=36.6 if s<3 else 30;glyph(f's{s}',0xE000+s,z['o'],z['box'],NZ)
K=30;b=d['bas'];glyph('bas',0xE100,b['rest'],b['box'],EO);glyph('basn',0xE101,b['name'],b['box'],EO)
e=T2CharStringPen(500,None);G['.notdef']=(e.getCharString(),500)
f=FontBuilder(1000,isTTF=False);f.setupGlyphOrder(list(G));f.setupCharacterMap(cm);f.setupCFF('TadabburSurah',{'FullName':'Tadabbur Surah'},{k:v[0] for k,v in G.items()},{})
f.setupHorizontalMetrics({k:(v[1],0) for k,v in G.items()});f.setupHorizontalHeader(ascent=850,descent=-150);f.setupNameTable({'familyName':'Tadabbur Surah','styleName':'Regular','licenseDescription':'Outlines from quran-ws page data, CC BY 4.0, made into a font without change of shape'});f.setupOS2(sTypoAscender=850,sTypoDescender=-150,usWinAscent=850,usWinDescent=150);f.setupPost()
f.font.flavor='woff2';f.save(R+'/fonts/surah.woff2')
def svg(o,t):
  a,b_,c,e_,x,y=t;r=lambda v:('%.1f'%v).rstrip('0').rstrip('.');s=''
  for q,*v in o: s+=q+' '.join(r(w) for i in range(0,len(v),2) for w in(a*v[i]+c*v[i+1]+x,b_*v[i]+e_*v[i+1]+y))
  return s
P={}
for q in d['band']['draws']: k=(q['part'],round(q['sw']*q['t'][0]*4,2) if q['stroke'] else 0);P[k]=P.get(k,'')+svg(q['o'],[v*4 for v in q['t']])
import re
n=[float(x) for x in re.findall(r'-?\d+\.?\d*',''.join(P.values()))];xs,ys=n[::2],n[1::2];vb=[min(xs)-2,min(ys)-2,max(xs)-min(xs)+4,max(ys)-min(ys)+4]
open(R+'/mushaf/band.svg','w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="%s">'%' '.join('%.0f'%v for v in vb)+''.join((f'<path class="l{k[0]}" stroke-width="{k[1]}" d="{v}"/>' if k[1] else f'<path class="b{k[0]}" d="{v}"/>') for k,v in P.items())+'</svg>')
print(vb,{k:len(v) for k,v in P.items()},[x*4 for x in d['band']['name']],os.path.getsize(R+'/fonts/surah.woff2'),os.path.getsize(R+'/mushaf/band.svg'))
