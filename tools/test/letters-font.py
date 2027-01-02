"""The same letters through the mushaf font itself (HarfBuzz): no place where colour changes falls inside a shape the font makes of several letters. node tools/test/letters.js /tmp/l.json; python3 tools/test/letters-font.py /tmp/l.json"""
import json,sys,io,os,collections
import uharfbuzz as hb
from fontTools.ttLib import TTFont
f=TTFont(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../qpc.woff2'));f.flavor=None;b=io.BytesIO();f.save(b);F=hb.Font(hb.Face(b.getvalue()));bad=collections.Counter();n=0
for s,L in json.load(open(sys.argv[1])):
  B=hb.Buffer();B.add_str(s);B.direction='rtl';B.script='Arab';B.language='ar';B.cluster_level=hb.BufferClusterLevel.MONOTONE_GRAPHEMES;hb.shape(F,B);c={g.cluster for g in B.glyph_infos}|{len(s)};n+=1
  for u,v in L:
    for e in(u,v):
      if e not in c:bad[s+' '+str(L)]+=1
print(n,'forms',len(bad),'cut inside a shape',list(bad)[:15]);json.dump(list(bad),open('/tmp/cut.json','w'),ensure_ascii=False)
