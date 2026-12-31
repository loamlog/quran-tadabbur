"""mushaf/names.json {ayah: [[engine word, name | 0 for Allah]]}: where the divine names stand, numbered as Quran Engine numbers words.
SPLIT is the one table that maps our words to the engine's; reader.js gets it from this file under the key "split"."""
import json,os,sys
H=os.path.dirname(os.path.abspath(__file__));R=H+'/../../';sys.path.insert(0,H)
SPLIT={'2:181':3,'8:6':4,'13:37':8,'27:20':4,'36:22':1,'37:130':3}
def engine_word(k,j): return j+(1 if k in SPLIT and j>SPLIT[k] else 0)
if __name__=='__main__':
  import unicodedata as U
  bare=lambda s:''.join({'ٱ':'ا','أ':'ا','إ':'ا','آ':'ا'}.get(c,c) for c in s if (U.category(c)=='Lo' and c not in 'ۦۥۧ'))
  A={'والله','ولله','بالله','تالله','فالله','ابالله','وتالله','الله','لله','فلله','اللهم','ءالله'}
  N={}
  for i in range(31):
    for P in json.load(open(R+f'data/q{i}.json')).values():
      for a in P:
        for j,w in enumerate(a['w'],1):
          if w[2]=='ا ل ه' and bare(w[0]) in A: N.setdefault(a['k'],[]).append([engine_word(a['k'],j),0])
  assert sum(map(len,N.values()))==2704
  for k,v in json.load(open(H+'/asma.json')).items():
    for j,n in v: N.setdefault(k,[]).append([engine_word(k,j),n])
  for v in N.values(): v.sort(key=lambda x:x[0])
  json.dump({'split':SPLIT,'names':N},open(R+'mushaf/names.json','w'),ensure_ascii=False,separators=(',',':'));print(len(N),sum(map(len,N.values())))
