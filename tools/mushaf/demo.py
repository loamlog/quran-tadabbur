"""A stand-alone copy of the trial page with a few pages inside: python3 demo.py CDNFOLDER OUT SOUNDFOLDER (tajweed.qtd among the CDN files; NNN.mp3, N.word.json and N.letter.json in SOUNDFOLDER; for a Claude artifact, which cannot reach the CDN)."""
import sys,os,json,shutil,base64
H=os.path.dirname(os.path.abspath(__file__));R=H+'/../../';D,O=sys.argv[1]+'/',sys.argv[2]+'/'
b=lambda f:base64.b64encode(open(f,'rb').read()).decode()
dump=lambda x,f:json.dump(x,open(O+f,'w'),ensure_ascii=False,separators=(',',':'))
N=[n for a,z in((1,4),(41,44),(91,94),(175,178),(253,256),(547,550),(601,604)) for n in range(a,z+1)]
os.makedirs(O+'p',exist_ok=True);os.makedirs(O+'engine',exist_ok=True)
for f in('engine/qvp.js','reader.js','listen.js','names.json'): shutil.copy(R+'mushaf/'+f,O+f)
for f in('icon.png','data/meta.json'): shutil.copy(R+f,O)
dump({'qvo':b(D+'ornaments.qvo')},'p/ornaments.json');dump({'wasm':b(R+'mushaf/engine/qvp_ffi.wasm')},'engine/qvp_ffi.json');W={}
for n in N:
  f=f'{D}{n:03}';dump({'qvp':b(f+'.qvp'),'qvl':b(f+'.qvl'),'words':json.load(open(f+'.words.json'))},f'p/{n:03}.json')
  W[n]=[{'k':a['k'],'w':[w[:2] for w in a['w']]} for a in json.load(open(R+f'data/q{n//20}.json'))[str(n)]]
dump(W,'words.json');dump({'qtd':b(D+'tajweed.qtd')},'p/tajweed.json');T=sys.argv[3]+'/'
for q in(1,59,112,113,114): shutil.copy(f'{T}{q:03}.mp3',O+f'p/s{q}.mp3');[shutil.copy(f'{T}{q}.{k}.json',O+f'p/s{q}-{k}.json') for k in('word','letter')]
s=open(R+'mushaf/index.html').read().replace('../qpc.woff2','data:font/woff2;base64,'+b(R+'qpc.woff2')).replace('../icon.png','icon.png')
conf="<script>\n"+open(H+'/demo_net.js').read()+"window.CONF={pages:'p/',data:'./',start:548,only:"+json.dumps(N)+",words:()=>'words.json',tajweed:'p/tajweed.qtd',sound:'ตัวอย่างนี้มีเสียงเฉพาะหน้า 1 547-549 และ 604',files:s=>({mp3:`p/s${s}.mp3`,word:`p/s${s}-word.json`,letter:`p/s${s}-letter.json`})}\n</script>\n"
s=s.replace('<script src="engine/qvp.js">',conf+'<script src="engine/qvp.js">',1);open(O+'index.html','w').write(s)
