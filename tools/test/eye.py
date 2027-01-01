"""The eye arrives before the voice (round 13, item 26), measured with the real recitation: for every word, how long the next word had been in sight when its sound began. EYE=0..4 one screen of the mushaf, z enlarged, r the reading page (all together takes over ten minutes); RD=hu the second reciter. EYE=0 RD=hu python3 eye.py [OUT]"""
import sys,os,http.server,threading,functools,tempfile
from playwright.sync_api import sync_playwright as P
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../..');OUT=sys.argv[1] if len(sys.argv)>1 else '';EY=os.environ.get('EYE','01234zr');RD=os.environ.get('RD','ak')
class H(http.server.SimpleHTTPRequestHandler):
  old=False
  def log_message(s,*a): pass
  def do_GET(s):
    if H.old and s.path.split('?')[0]=='/':
      d=open('/tmp/old.html','rb').read();s.send_response(200);s.send_header('content-type','text/html');s.end_headers();s.wfile.write(d);return
    super().do_GET()
s=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=R));threading.Thread(target=s.serve_forever,daemon=True).start()
U=f'http://127.0.0.1:{s.server_port}/';px=os.environ.get('HTTPS_PROXY');ok=bad=0;errs=[]
def t(n,c,x=''):
  global ok,bad;ok+=bool(c);bad+=not c;print('  ok ' if c else 'FAIL ',n,x,flush=True)
with P() as p:
  def ctx(w,h,touch=True,sw='block'): return p.chromium.launch_persistent_context(tempfile.mkdtemp(),executable_path='/usr/bin/google-chrome',viewport={'width':w,'height':h},device_scale_factor=2,has_touch=touch,is_mobile=touch,service_workers=sw,args=['--no-sandbox','--autoplay-policy=no-user-gesture-required','--mute-audio'],**({'proxy':{'server':px,'bypass':'127.0.0.1'}} if px else {}))
  def page(c,h=''): g=c.new_page();g.on('pageerror',lambda e:errs.append(str(e)));g.goto(U+h);g.wait_for_selector('#main section.on',state='attached');g.wait_for_timeout(1500);return g
  def shut(g):
    if g.is_visible('#mft0 [data-ms=x]'): g.click('#mft0 [data-ms=x]');g.wait_for_timeout(500)
  M='mushaf.m';drawn=lambda g,n:g.wait_for_function(f'window.mushaf&&{M}.shows({n})&&{M}._.ready.has({n})&&{M}._.shown().length',timeout=60000)
  say=lambda g:g.inner_text('#mtip') if g.locator('#mtip').count() else ''
  num=lambda g,k:g.evaluate('k=>mushaf.m._.markOf(k)',k)
  on=lambda g:g.evaluate("document.querySelector('#mf .la.on')?.dataset.la")
  td=lambda g:g.evaluate("JSON.parse(localStorage['td-last'])")
  band=lambda g,k:g.evaluate("k=>{const p=mushaf.m._.ready.get(+[...document.querySelectorAll('.cur .mf-p')].map(e=>e.dataset.n).find(n=>mushaf.m._.ready.get(+n)?.words.some(w=>w.surah+':'+w.ayah==k)));return !!p&&p.hl!=null}",k)
  def finger(g,xs,y=300,end=True):
    d=g._cdp=getattr(g,'_cdp',None) or g.context.new_cdp_session(g);d.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[{'x':xs[0],'y':y}]})
    for x in xs[1:]: d.send('Input.dispatchTouchEvent',{'type':'touchMove','touchPoints':[{'x':x,'y':y}]});g.wait_for_timeout(16)
    if end: d.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]});g.wait_for_timeout(1300)
  shot=lambda g,n:OUT and g.screenshot(path=OUT+n+'.png')
  at=lambda g,n,k:g.evaluate(f'([n,k])=>{M}._.boxOf(n,k)',[n,k])
  def tap(g,q): g.touchscreen.tap(*q);g.wait_for_timeout(500)

  cls=lambda g,c:g.evaluate("c=>document.documentElement.classList.contains(c)",c);top=lambda g:g.evaluate("document.querySelector('#scroll').scrollTop")
  st=lambda g:g.evaluate("mushaf.L.state.k");pg=lambda g:g.evaluate(M+'.page')
  def seek(g,k,back=0):
    g.evaluate("([k,b])=>{const[s,a]=k.split(':');mushaf.L.start(+s,+a)}",[k,back]);g.wait_for_function("k=>mushaf.L.state.k==k&&mushaf.L.state.play&&!mushaf.L.state.busy",arg=k,timeout=30000)
  def chip(g,x,v='true'):
    if g.get_attribute(f'[data-mv={x}]','aria-checked')!=v: g.click(f'[data-mv={x}]');g.wait_for_timeout(300)
  js=lambda g,q:g.evaluate("document.querySelector(%r).click()"%q);vis=lambda g,q:g.locator(q).count() and g.is_visible(q)

  LOG="""rate=>{const m=mushaf.m,L=mushaf.L,out=window.EYE=[];let seen={},lastk='';const W={};const box=document.querySelector('#mub'),sc=document.querySelector('#scroll');
   const inview=(s,a,w)=>{const n=PG(s,a);if(!m.shows(n)||m._.turning!=null)return false;if(m.zoomed){const q=m._.zbox(s+':'+a,w);return!!q&&q[0]>=-1&&q[1]>=-1&&q[2]<=q[4]+1&&q[3]<=q[5]+1}const r=m.wordRect(s+':'+a,m.ours(s+':'+a,w));if(!r)return false;let foot=innerHeight-60;if(document.documentElement.classList.contains('mup')&&!document.documentElement.classList.contains('mul'))foot=sc.getBoundingClientRect().top;else foot=box.getBoundingClientRect().bottom;return r.top>=-1&&r.bottom<=foot+1};
   const f=()=>{if(!window.EYEon)return;const D=window.EYEdata,t=L.audio.currentTime*1000;if(L.state.play&&D){let i=-1;for(let j=0;j<D.length&&D[j][2]<=t;j++)i=j;const now=performance.now();for(const j of[i,i+1]){const x=D[j];if(!x)continue;const k=x[0]+':'+x[1],v=inview(EYEs,x[0],x[1]);if(v){seen[k]??=now}else delete seen[k];if(j==i&&lastk!=k){lastk=k;out.push([k,v?Math.round(now-seen[k]):-1])}}}requestAnimationFrame(f)};window.EYEon=1;f()}"""
  import json,urllib.request
  def words(s0):
    if RD=='hu':
      v=json.load(urllib.request.urlopen(urllib.request.Request(f'https://api.qurancdn.com/api/qdc/audio/reciters/12/audio_files?chapter={s0}&segments=true',headers={'User-Agent':'Mozilla/5.0'})))['audio_files'][0]['verse_timings'];return[[int(x['verse_key'].split(':')[1]),z[0],z[1],z[2]] for x in v for z in x['segments'] if len(z)==3]
    return json.load(urllib.request.urlopen(f'https://api.mp3quran.net/v4/recitations/ibrahim-akhdar/r1/surahs/{s0}/word-timings'))['data']['words']
  def run(g,name,s0,a0,a1,rate,mean=True):
    D=words(s0);end=[x for x in D if x[0]==a1][-1][3];g.evaluate("([D,s])=>{window.EYEdata=D;window.EYEs=s;window.PG=(s,a)=>{return FIRST(s,a)}}",[D,s0])
    g.evaluate("async()=>{const M=await fetch('data/meta.json').then(r=>r.json());const o=k=>{const[s,v]=k.split(':').map(Number);return s*1000+v};window.FIRST=(s,a)=>{let n=1;M.first.forEach((k,i)=>{if(o(k)<=s*1000+a)n=i+1});return n}}")
    g.evaluate("r=>mushaf.L.mode({one:1,times:1,next:1,by:'word',rate:r})",rate);seek(g,f'{s0}:{a0}');g.evaluate(LOG,rate);shots=[]
    try:g.wait_for_function("e=>mushaf.L.audio.currentTime*1000>=e||!mushaf.L.state.on",arg=end,timeout=240000)
    except Exception as e:print('timeout')
    R=g.evaluate("(()=>{window.EYEon=0;mushaf.L.stop();return EYE})()")[1:];late=[x for x in R if x[1]<0];ms=sorted(x[1] for x in R if x[1]>=0)
    t(f'{name} {s0}:{a0}-{a1} x{rate}: every word in sight before its sound',not late and len(R)>5,f'{len(R)} words, least {ms[0] if ms else None} ms, late {late}');return R
  def openm(g,k,mean):
    drawn(g,g.evaluate("+document.documentElement.dataset.x||mushaf.m.page"))
    if mean: g.evaluate("k=>mushaf.m.mark(k)",k);g.wait_for_timeout(1500)
  WHO=[('tablet upright',800,1230,True),('phone',390,780,True),('phone, page alone',390,780,False),('phone on its side',780,360,False),('tablet on its side',1230,800,True)]
  for name,w,h,mean in[x for i,x in enumerate(WHO) if str(i) in EY]:
    c=ctx(w,h);RD=='hu' and c.add_init_script("localStorage['td-listen']||(localStorage['td-listen']=JSON.stringify({rd:'hu',rg:'page'}))");g=page(c,'#a84-6');js(g,'#bMu');g.wait_for_function('window.mushaf&&mushaf.m._.shown().length',timeout=60000);g.wait_for_timeout(1500);openm(g,'84:6',mean)
    shot(g,'eye-'+name.replace(' ','-').replace(',',''))
    g.evaluate("localStorage['td-listen']||0");
    for r in(1,2):run(g,name,84,6,9,r)
    for r in(1,2):run(g,name+', over a page end',2,16,17,r)
    c.close()
  if 'z' in EY:
    c=ctx(390,780);RD=='hu' and c.add_init_script("localStorage['td-listen']||(localStorage['td-listen']=JSON.stringify({rd:'hu',rg:'page'}))");g=page(c,'#a84-6');js(g,'#bMu');g.wait_for_function('window.mushaf&&mushaf.m._.shown().length',timeout=60000);g.wait_for_timeout(1500)
    for _ in range(2): g.touchscreen.tap(200,330);g.wait_for_timeout(90)
    g.wait_for_timeout(500);t('enlarged',g.evaluate('mushaf.m.zoomed'))
    for r in(1,2):run(g,'phone, enlarged',84,6,9,r)
    c.close()
  # the reading page, on the ayah files: the next word stands in the reading area when its sound begins
  for name,w,h in(('phone',390,780),('tablet upright',800,1230)) if 'r' in EY else ():
    for r in(1,2):
      c=ctx(w,h);c.add_init_script("localStorage['td-listen']||(localStorage['td-listen']=JSON.stringify({v:7,next:1,by:'word',gl:0,rate:%s,rg:'page',rd:'%s'}))"%(r,RD));g=page(c,'#a2-17')
      g.evaluate("""()=>{window.EYE=[];let seen=new Map,last=null;const f=()=>{const A=[...document.querySelectorAll('#ay [data-w]')],l=document.querySelector('.rd'),i=A.indexOf(l),now=performance.now(),hd=document.querySelector('header').getBoundingClientRect().bottom,ap=document.querySelector('#ap').getBoundingClientRect().top;for(const j of[i,i+1]){const e=A[j];if(!e||i<0)continue;const q=e.getBoundingClientRect(),v=q.top>=Math.max(0,hd)-1&&q.bottom<=ap+1;if(v){seen.has(e)||seen.set(e,now)}else seen.delete(e);if(j==i&&last!=e){last=e;EYE.push([e.dataset.w,v?Math.round(now-seen.get(e)):-1])}}requestAnimationFrame(f)};f()}""")
      g.evaluate("[...document.querySelectorAll('.pla')].find(b=>b.dataset.from=='2:19').click()")
      try:g.wait_for_function("document.querySelector('.rd')?.closest('[data-a]')?.dataset.a=='2:21'",timeout=180000)
      except Exception:print('timeout')
      R=g.evaluate('EYE')[1:];late=[x for x in R if x[1]<0];ms=sorted(x[1] for x in R if x[1]>=0);t(f'reading page, {name} 2:19-20 x{r}: every word in sight before its sound',not late and len(R)>20,f'{len(R)} words, least {ms[0] if ms else None} ms, late {late}');c.close()
print(ok,'ok',bad,'bad',errs[:3])
