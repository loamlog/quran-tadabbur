"""Round 20: colours by the kind of content. Data: whole and honest; the app: grounds, line, sheet, maps, shares. SHOT=dir keeps pictures"""
from h import *
import json,subprocess;O=os.environ.get('SHOT') or tempfile.mkdtemp()
D=json.load(open(R+'/data/topics.json'));K=json.load(open(R+'/data/kinds.json'));st={u for u,_ in D['u']}
t('kinds: every entry is a story that is there',set(K['e'])<=st);t('kinds: none called checked without a book',all(x['st'] in K['st'] and (x['st'] not in('book','checked') or u.split(':')[0]=='112' or x.get('src')) for u,x in K['e'].items()))
t('two kinds, no main one',all(('k' in x)!=(len(x.get('also',[]))>1) or x.get('src') for x in K['e'].values()))
CL=json.load(open(R+'/data/colours.json'));t('colours: every entry is a story that is there, one of four, and says where it is from',set(CL['e'])<=st and all(x['c'] in 'trnh' and (x['by'] in('title','book') or x['by']=='read' and x['why'] in CL['why']) for x in CL['e'].values()))
t('colours read from a title follow the kinds of the book',all(K['e'][u].get('k')==x['c'] for u,x in CL['e'].items() if x['by']=='title'));t('the kinds of the book are as they were',sum('k' in x for x in K['e'].values())==529)
# the app keeps its names to itself: this page alone is served with a few of them let out
src=open(R+'/index.html',encoding='utf8').read();mk='/* small, and wanted at once when memorising begins */';assert src.count(mk)==1
open('/tmp/old.html','w',encoding='utf8').write(src.replace(mk,'setTimeout(()=>window.T={kindSum,toneOf,TNC,M:()=>M,RK:()=>RK,range,VU},0);'+mk));H.old=True
c=ctx(393,852);g=page(c,'#a21-74');g.wait_for_timeout(1200);H.old=False
g.evaluate("Object.assign(window,{kindSum:T.kindSum,toneOf:T.toneOf,TNC:T.TNC,M:T.M(),RK:T.RK(),range:T.range,VU:T.VU})")
z=g.evaluate("""()=>{const S=Array.from({length:115},(_,s)=>kindSum(s)),b=[];for(let u=1;u<RK.r.length;u++){const[a,c]=[RK.r[u-1],RK.r[u]];if(a.split(':')[0]==c.split(':')[0]&&RK.h[u]==RK.h[u-1])b.push(c)}return{all:S[0].n,sum:S.slice(1).reduce((a,x)=>a+x.n,0),each:S.every((x,s)=>!s||x.n==M.sur[s-1][2]),pc:S.every(x=>x.P.reduce((a,b)=>a+b)==100),kinds:[0,1,2,3,4].every(i=>S.slice(1).reduce((a,x)=>a+x.C[i],0)==S[0].C[i]),b,tn:['rose','sepia','dark'].map(p=>TNC[p].length)}}""")
t('ayat counted once, 6236 in all',z['all']==6236==z['sum'] and z['each'] and z['kinds'],z);t('percents add up to 100 in every surah',z['pc']);t('stories that touch never share a ground',not z['b'],z['b']);t('sixteen grounds on each paper',z['tn']==[18,18,18])
gr=lambda k:g.evaluate("k=>toneOf(k)>>2",k)
t('no story, no ground: the bare paper',g.evaluate("['21:92','21:95','9:124','9:129'].every(k=>toneOf(k)===null)") and [gr(k) for k in('23:1','91:1','31:12')]==[3,3,3])
t('the kinds of the places asked about',[gr(k) for k in('21:74','112:1','12:30','4:43','21:92','9:125','21:48')]==[2,0,2,1,0,0,2],[gr(k) for k in('21:74','112:1','12:30','4:43','21:92','9:125','21:48')])
t('reading: one ground for a whole story',g.evaluate("new Set(range('2:40','2:121').map(toneOf)).size")==1);t('reading: on without being asked',g.evaluate("document.querySelector('#ay .aya').dataset.tn")!=None)
g.evaluate("VU.tint=3");t('memorising: its parts come out',g.evaluate("new Set(range('2:40','2:121').map(toneOf)).size")==2);g.evaluate("VU.tint=2")
x=g.evaluate("document.querySelector('#atb').textContent");t('the line: name, place, kind, range',all(w in x for w in('ลูฏ','1 จาก 2','เรื่องราว','21:74–75')),x);g.screenshot(path=O+'/read.png')
js(g,'#atb');g.wait_for_timeout(700);z=g.evaluate("[document.querySelector('.tpc').textContent,document.querySelectorAll('#dp [data-tpj]').length,document.querySelector('.pgb2')!=null,document.querySelector('#dpi').scrollWidth<=document.querySelector('#dpi').clientWidth+1]");t('the sheet',('เรื่องราว ข่าวสาร และโลกหน้า' in z[0]) and z[1]==6 and z[2] and z[3],z);g.screenshot(path=O+'/sheet.png')
js(g,'#dp [data-tpa=all]');g.wait_for_timeout(700);t('map: four cells in the open surah',g.locator('#list .op .kdg button').count()==4);g.evaluate("document.querySelector('#list .op').scrollIntoView()");g.wait_for_timeout(200);g.screenshot(path=O+'/map.png')
js(g,'#list .op [data-kd="0"]');g.wait_for_timeout(300);z=g.evaluate("[document.querySelector('#list .op .kds').textContent,[...document.querySelectorAll('#list .op .smr .tp')].map(e=>e.dataset.a),document.querySelectorAll('#list .op .smt .dm').length]");t('a kind alone',z[1]==['21:1','21:16','21:21','21:107'] and '%' in z[0] and z[2]>5,z);g.screenshot(path=O+'/kind.png')
js(g,'#list .op [data-kd="0"]');t('and all again',g.locator('#list .op .smr .tp').count()>15)
js(g,'#list [data-tpm="0"]');g.wait_for_timeout(200);js(g,'#list [data-sm="0"] [data-kd="1"]');g.wait_for_timeout(300);t('the whole Quran by a kind, to go to',g.locator('#list [data-sm="0"] .tp').count()>50);g.evaluate("document.querySelector('#list').scrollTop=0");g.screenshot(path=O+'/quran.png')
js(g,'#list [data-sm="0"] .tp');g.wait_for_timeout(1500);t('gone there',not g.evaluate("document.querySelector('#toc').open"));c.close()
# without the file of colours all of it still works, on the bare paper
c=ctx(393,852);g=c.new_page();g.route('**/data/colours.json',lambda r:r.abort());g.goto(U+'#a21-74');g.wait_for_selector('#main section.on',state='attached');g.wait_for_timeout(2000);t('no colours: the line still says the story',g.evaluate("document.querySelector('[data-a=\"21:74\"]').dataset.tn")==None and 'ลูฏ' in g.evaluate("document.querySelector('#atb').textContent"));c.close()
# the places that were open: nothing falls over where there is no story, or two
for w,h in((360,640),(430,932),(852,393),(820,1180),(1180,820)):
  c=ctx(w,h);g=page(c,'#a21-92');bad_=[]
  for k in('21-92','9-124','21-8','112-1','2-121'):
    g.evaluate("k=>location.hash='#a'+k",k);g.wait_for_timeout(900);z=g.evaluate("[document.querySelector('#atb').textContent,document.documentElement.scrollWidth<=innerWidth+1,document.querySelector('#atb').scrollWidth<=document.querySelector('#atb').clientWidth+1]")
    if not z[0] or not z[1] or not z[2]: bad_.append([k,z])
  t(f'{w}x{h}: line stands, nothing wider than the screen',not bad_,bad_)
  js(g,'#bMu');g.wait_for_function('window.mushaf',timeout=60000);drawn(g,g.evaluate('mushaf.m.page'));g.wait_for_timeout(900);z=g.evaluate("(()=>{const a=document.querySelector('#mtb').getBoundingClientRect(),b=document.querySelector('#mbar').getBoundingClientRect(),p=document.querySelector('#mub').getBoundingClientRect();return[a.height>20,innerWidth<innerHeight||innerHeight>500?a.bottom<=b.top+1:true,p.bottom<=a.top+1]})()");t(f'{w}x{h}: mushaf, the line covers no page',all(z),z);c.close()
done()
