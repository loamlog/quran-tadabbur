"""Al-Mukhtasar tafsir (Thai), taken word for word from the QuranEnc.com API.

python3 tools/tafsir.py         fetch the current edition, verify it, write it into data/ (nothing is written if any check fails)
python3 tools/tafsir.py check   verify what is in data/ against QuranEnc.com, write nothing
python3 tools/tafsir.py new     only ask whether QuranEnc.com has a newer version

The text goes into field "m" of data/q*.json untouched: never respell, trim, shorten or fill in a missing ayah.
Its source, version and checksum go into "tf" of data/meta.json, which the app shows beside the tafsir."""
import json,sys,os,time,sqlite3,tempfile,hashlib,unicodedata,urllib.request
KEY='thai_mokhtasar';H='https://quranenc.com';API=H+'/api/v1'
def get(u,n=4):
    for i in range(n):
        try:
            with urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'quran-tadabbur'}),timeout=90) as r: return r.read()
        except Exception as e:
            if i==n-1: sys.exit(f'STOP, nothing written: {u}: {e}')
            time.sleep(2*(i+1))
def rd(p):
    s=open(p,encoding='utf-8',newline='').read();d=json.loads(s)
    for k in ((',',':'),(', ',': ')):
        if json.dumps(d,ensure_ascii=False,separators=k)==s: return d,k
    sys.exit('STOP: cannot keep the format of '+p)
sk=lambda s:''.join(c for c in unicodedata.normalize('NFD',s) if '\u0621'<=c<='\u064a' and c not in '\u0621\u0640')
sha=lambda T,order:hashlib.sha256('\n'.join(k+'\t'+T[k] for k in order).encode()).hexdigest()
cmd=sys.argv[1] if len(sys.argv)>1 else ''
meta,mk=rd('data/meta.json');cur=meta.get('tf',{})
up=json.loads(get(f'{API}/translations/updates?key={KEY}'));ver,upd=up['version'],up['last_update']
print('QuranEnc.com version',ver,'| here',cur.get('v','-'))
if cmd=='new': sys.exit()
files={f:rd(f'data/q{f}.json') for f in range(31)}
app={a['k']:a for d,_ in files.values() for l in d.values() for a in l}
order=[f'{s}:{a}' for s in range(1,115) for a in range(1,meta['sur'][s-1][2]+1)]
err=[]
if set(order)!=set(app) or len(order)!=6236: err.append('the app itself does not hold 6236 ayat')
T={}
for s in range(1,115):
    r=json.loads(get(f'{API}/translation/sura/{KEY}/{s}'))['result'];n=meta['sur'][s-1][2]
    if [(int(x['sura']),int(x['aya'])) for x in r]!=[(s,a) for a in range(1,n+1)]: err.append(f'sura {s}: numbering or count is wrong')
    for x in r:
        k=f"{x['sura']}:{x['aya']}";t=x['translation']
        if not t or not t.strip(): err.append(k+': empty')
        if x['footnotes']: err.append(k+': has a footnote, which the app does not show yet')
        if k in app and sk(''.join(w[0] for w in app[k]['w']))!=sk(x['arabic_text']): err.append(k+': Arabic is another ayah')
        T[k]=t
    time.sleep(.1)
if set(T)!=set(order): err.append(f'{len(T)} ayat, 6236 expected')
# second copy of the same edition: the site's own database file
with tempfile.TemporaryDirectory() as d:
    p=os.path.join(d,'t.sqlite');open(p,'wb').write(get(up['database_uncompressed_url']))
    c=sqlite3.connect(p);D={f'{s}:{a}':t for s,a,t in c.execute('select sura,aya,translation from translations')};c.close()
dif=[k for k in order if D.get(k)!=T.get(k)]
if dif or len(D)!=6236: err.append(f'API and database file differ: {len(dif)} ayat {dif[:8]}')
if err: print(*err[:40],sep='\n');sys.exit('STOP, nothing written')
h=sha(T,order);print('verified: 114 suras,',len(T),'ayat, API = database file, sha256',h[:16])
old=[k for k in order if app[k]['m']!=T[k]]
if cmd=='check':
    bad=old or cur.get('v')!=ver or cur.get('sha')!=h
    print('data/ differs from the source in',len(old),'ayat' if old else 'ayat');sys.exit(1 if bad else 0)
for k in old: app[k]['m']=T[k]
meta['tf']=dict(v=ver,upd=time.strftime('%Y-%m-%d',time.gmtime(upd+3*3600)),got=time.strftime('%Y-%m-%d',time.gmtime(time.time()+7*3600)),n=len(T),sha=h,url=f'{H}/th/browse/{KEY}')
for p,(d,k) in [(f'data/q{f}.json',v) for f,v in files.items()]+[('data/meta.json',(meta,mk))]:
    open(p+'.new','w',encoding='utf-8',newline='').write(json.dumps(d,ensure_ascii=False,separators=k))
for p in [f'data/q{f}.json' for f in range(31)]+['data/meta.json']: os.replace(p+'.new',p)
print('written, changed',len(old),'ayat')
