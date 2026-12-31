"""data/waqf.json for the mushaf, from the data set in waqf/ (its own folder and its own tool, waqf/tools/refresh.py).
python3 tools/waqf.py          asks the source for a newer version, checks everything, writes data/waqf.json
python3 tools/waqf.py --check  checks what is here, no network
Any failed check stops the build: nothing is guessed. The source's terms ask an app to follow its versions, so run this before every release."""
import json,sys,subprocess,hashlib
from pathlib import Path
R=Path(__file__).resolve().parent.parent;W=R/'waqf';check='--check' in sys.argv
subprocess.run([sys.executable,str(W/'tools/refresh.py'),*sys.argv[1:]],check=True)
load=lambda p:json.loads(p.read_bytes())
src=load(W/'sources.json');rep=load(W/'validation_report.json');spans=load(W/'reading_spans.json')
def need(ok,why):
  if not ok: sys.exit('STOP: '+why)
need(hashlib.sha256((R/'data/words.json').read_bytes()).hexdigest()==src['A']['sha256'],'data/words.json is not the one the positions were made for')
words={k:w for k,w,*_ in load(R/'data/words.json')[1:]};held=rep['no_spans_on_held_ayahs'];d={}
for r in load(W/'waqf_restart.json'):
  k=f"{r['surah']}:{r['ayah']}";s,b=r['stop_word'],r['restart_word']
  need(r['restart_ayah']==r['ayah'] and 1<=s<len(words[k]) and 1<=b<=s+1 and (r['mode']=='next')==(b==s+1),f'{k} {s} {b}')
  d.setdefault(k,[]).append([s,b])
# the app works the spans out from the stops: from where the reading goes on to the next stop, or to the end of the ayah
for k,L in d.items():
  need(L==sorted(L),k+' order')
  if k in held: need(k not in spans,k);continue
  need([[a,b] for a,b in zip([1]+[b for _,b in L],[s for s,_ in L]+[len(words[k])])]==spans[k],k+' spans')
need(set(spans)==set(d)-set(held),'ayat with spans')
o=json.dumps({'v':src['H']['version'],'date':src['H']['release_date'],'held':held,'n':{k:len(words[k]) for k in d},'w':d},separators=(',',':'))
f=R/'data/waqf.json'
if check: need(f.read_text()==o,'data/waqf.json is older than waqf/')
else: f.write_text(o)
print('data/waqf.json',src['H']['version'],sum(map(len,d.values())),'stops',len(o)//1024,'KB')
