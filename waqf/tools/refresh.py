"""Internal app cache. Run before deployment and on a recurring schedule. No third-party modules."""
import json,hashlib,sys,urllib.request,unicodedata,re,os
from pathlib import Path
from collections import Counter,defaultdict
if not __debug__:raise RuntimeError('Requires assertions; run without -O')
root=Path(__file__).resolve().parent.parent
def enc(o):return json.dumps(o,ensure_ascii=False,separators=(',',':')).encode()
def sha(b):return hashlib.sha256(b).hexdigest()
def load(n):return json.loads((root/(n+'.json')).read_bytes())
def get(u):
 with urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'QuranTadabbur-data/1.0'}),timeout=60) as f:return f.read()
def pos(k):return tuple(map(int,k.split(':')))
def letters(w):return re.sub('[^ء-غف-يٱ]','',unicodedata.normalize('NFC',w))
def key(r):return r['surah'],r['ayah'],r['stop_word'],r['source_id']
# Mobin positions of the first of two source tokens within one app word.
merged={(2,181):3,(8,6):4,(13,37):8,(27,20):4,(36,22):1,(37,130):3}
def convert(k,w,start):
 p=merged.get(k)
 if p is None:return w
 assert w!=p+int(start),'Inside app token'
 return w-int(w>p)
def recitations(W,M,A):
 rec='husary_muallim'
 assert rec in [x['id'] for x in W['reciters']]
 repeats={x['after']:x['from'] for x in W['ibtida_with_repeat'] if rec in x['by']}
 bad={x['key'] for x in W['suspect'] if x['reciter']==rec}
 out=[];hold={};seen=set()
 for x in W['waqf']:
  if rec not in x['by']:continue
  t=x['key'];s,a,w=pos(t);k=(s,a)
  assert t not in seen and k in A and 0<w<len(M[k])==x['ayah_words']
  seen.add(t)
  assert letters(x['word'])==letters(M[k][w-1]) and letters(x['next'])==letters(M[k][w])
  b=x['resume'].get(rec)
  assert b==repeats.get(t)
  if k in [(60,1),(71,2)] or t in bad:
   hold[t]='source_token_issue' if t not in bad else 'also_in_suspect'
   continue
  assert len(M[k])==len(A[k])+int(k in merged)
  sw=convert(k,w,False)
  # Upstream fields.resume explicitly specifies next word when no repetition is recorded.
  if b:
   assert pos(b)[:2]==k and 1<=pos(b)[2]<=w
   rw=convert(k,pos(b)[2],True)
  else:rw=convert(k,w+1,True)
  assert 1<=rw<=sw+1<=len(A[k]) and bool(b)==(rw<=sw)
  out.append(dict(surah=s,ayah=a,stop_word=sw,restart_ayah=a,restart_word=rw,source_id='H',verification_status='technical',kind='recitation',mode='repeat' if b else 'next'))
 assert set(repeats)<=seen and len(set(map(key,out)))==len(out)
 return out,hold
def build(rows,A,held,src):
 rows=sorted(rows,key=key)
 groups=defaultdict(list)
 for r in rows:
  s,a,w,_=key(r);k=s,a;v=r['restart_word']
  assert r['source_id']=='H' and r['kind']=='recitation' and r['restart_ayah']==a
  assert 1<=w<len(A[k]) and 1<=v<=w+1
  assert r['mode']==('next' if v==w+1 else 'repeat')
  groups[k].append((w,v))
 assert len({key(x) for x in rows})==len(rows)
 # Display windows are clipped to the numbered ayah. No pause at the edge is implied.
 windows={}
 hold_ayahs={pos(k)[:2] for k in held}|{(60,1),(71,2)}
 for k,items in groups.items():
  if k in hold_ayahs:continue
  start=1;spans=[]
  for end,next_start in items:
   assert start<=end
   spans.append([start,end])
   start=next_start
  spans.append([start,len(A[k])])
  assert set(i for l,h in spans for i in range(l,h+1))==set(range(1,len(A[k])+1))
  windows['%d:%d'%k]=spans
 out=dict(waqf_restart=rows,reading_spans=windows,sources=src)
 report=dict(version=src['H']['version'],scope='H only. Technical coordinates, no independent listening or scholarly certification. Windows are a visual derivation, not audio boundaries.',ayahs_with_stops=len(groups),by_mode=Counter(r['mode'] for r in rows),excluded_source_keys=held,span_count=sum(map(len,windows.values())),no_spans_on_held_ayahs=sorted('%d:%d'%k for k in hold_ayahs),files={n+'.json':dict(sha256=sha(enc(o)),records=len(o)) for n,o in out.items()})
 out['validation_report']=report
 return out
def save(out):
 for n,o in out.items():(root/(n+'.tmp')).write_bytes(enc(o))
 for n in out:os.replace(root/(n+'.tmp'),root/(n+'.json'))
def verify():
 report=load('validation_report')
 for n,d in report['files'].items():
  b=(root/n).read_bytes()
  assert sha(b)==d['sha256'] and len(json.loads(b))==d['records'],n
 src=load('sources');assert src['H']['version']==report['version']
 if report['version']=='2.1.0':
  w=load('reading_spans')
  assert w['2:9']==[[1,8],[5,10]] and w['2:5']==[[1,5],[6,8]]
  assert w['2:17'][0:2]==[[1,7],[6,12]] and w['2:17'][2][0]==10
  assert w['2:6'][1][0]==6 and w['4:113'][:3]==[[1,6],[7,7],[6,14]]
  assert report['by_mode']=={'next':4380,'repeat':1881}
  assert not any(x in w for x in ['5:116','60:1','71:2'])
 print('OK',report['version'],report['by_mode'],report['span_count'])
def refresh():
 src=load('sources');h=src['H'];v=json.loads(get(h['version_url']))
 assert sha(get(h['terms']))==h['terms_sha256'],'Changed upstream terms, review required'
 digest=v['files']['waqf-ibtida.json']['sha256']
 if '--force' not in sys.argv and (v['version'],digest)==(h['version'],h['sha256']):
  verify();return
 buf=get(h['url']);assert sha(buf)==digest
 W=json.loads(buf)
 assert W['fields']['resume']==load_resume_semantics,'Review semantics before re-indexing'
 def checked(i):
  b=get(src[i]['url']);assert sha(b)==src[i]['sha256'],'Word data changed, re-align first'
  return json.loads(b)
 A={pos(k):words for k,words,*_ in checked('A')[1:]}
 M={(s,a):words for s,a,p,words,*_ in checked('M')}
 rows,held=recitations(W,M,A)
 assert rows and len(A)==6236 and len(A)==len(M)
 h.update(version=v['version'],sha256=digest,release_date=v['date'])
 out=build(rows,A,held,src);save(out);verify()
load_resume_semantics='من أعاد بعد الوقف: الكلمة التي ابتدأ منها (ومن لم يُذكر ابتدأ بالكلمة التالية)'
if __name__=='__main__':
 if '--check' in sys.argv:verify()
 else:refresh()
