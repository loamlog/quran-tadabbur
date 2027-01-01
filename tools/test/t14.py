"""Round 14, part 1: one family for what comes up by itself, the menu under its dots, one line at the foot of a wide screen, a second reciter who stops where the stops are marked. python3 t14.py [OUT]"""
import sys,os,http.server,threading,functools,tempfile
from playwright.sync_api import sync_playwright as P
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../..');OUT=sys.argv[1] if len(sys.argv)>1 else ''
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

  SPY="window.AUS=[];window.Audio=class extends window.Audio{constructor(...a){super(...a);AUS.push(this)}};window.LOG=[];setInterval(()=>{const s=AUS.filter(a=>!a.paused&&!a.muted&&a.readyState>2),r=document.querySelector('#ay .rd'),mu=document.documentElement.classList.contains('mu'),h=window.mushaf?.L.here,k=mu?(h?h.k+':'+mushaf.m.ours(h.k,h.w):''):r?r.closest('.aya').dataset.a+':'+([...r.closest('.aya').querySelectorAll('[data-w]')].indexOf(r)+1):'';LOG.push([Math.round(performance.now()),s.length,k,mu,mushafLit()])},50);window.mushafLit=()=>{const m=window.mushaf?.m,c=m?._.front()[0];return c?.p.rw||''}"
  opt=lambda g,k,v:(g.evaluate("([k,v])=>document.querySelector(`#dp [data-mo=${k}][data-v='${v}']`).click()",[k,v]),g.wait_for_timeout(400))
  def listen(g,k): g.evaluate("k=>[...document.querySelectorAll('.pla')].find(b=>b.dataset.from==k).click()",k);g.wait_for_function("document.querySelector('#ay .rd')",timeout=60000)
  hid=lambda g:g.locator('#ay .hd').count();rows=lambda g:g.evaluate("[...document.querySelectorAll('#dpi .optl>span')].map(e=>e.textContent)")
  n2=lambda k:[int(x) for x in k.split(':')] if k else None
  def log(g): return g.evaluate("LOG.splice(0)")
  def steady(L):
    """longest silence in ms, most voices at once, words going back"""
    gap=mx=0;last=L[0][0]
    for t0,n,*_ in L:
      if n: last=t0
      gap=max(gap,t0-last);mx=max(mx,n)
    W=[n2(x[2]) for x in L if x[2]];back=sum(1 for a,b in zip(W,W[1:]) if b<a and not (a[:2]==b[:2] and a[2]-b[2]==1))
    return gap,mx,back


  box=lambda g,q:g.evaluate("q=>{const r=document.querySelector(q).getBoundingClientRect();return[r.left,r.top,r.right,r.bottom]}",q);sty=lambda g,q,k:g.evaluate("([q,k])=>getComputedStyle(document.querySelector(q))[k]",[q,k])
  for name,w,h in(('phone',390,780),('tablet',820,1180),('side',1180,820)):
    print(name);c=ctx(w,h);g=page(c,'#a18-28')
    # a notice
    js(g,'#a18-28 .no');g.wait_for_timeout(500);b=box(g,'#toast');a=box(g,'#ap');t('a notice: paper, not a black box, above the bar',sty(g,'#toast','backgroundColor')!=sty(g,'body','color') and b[3]<=a[1]-6 and b[3]>a[1]-30 and abs((b[0]+b[2])/2-w/2)<2,[b,a[1]]);shot(g,name+'-toast')
    js(g,'#ttl');g.wait_for_timeout(300);js(g,'#list .kx');g.wait_for_timeout(400);t('seen over an open sheet too',g.evaluate("(()=>{const o=document.querySelector('#toast'),r=o.getBoundingClientRect(),e=document.elementsFromPoint((r.left+r.right)/2-20,(r.top+r.bottom)/2);return o.matches(':popover-open')&&getComputedStyle(o).display=='flex'})()"));js(g,'#x');g.wait_for_timeout(300)
    # the menu of an ayah, wherever its dots are
    for k in('18-28','18-29','18-34'):
      g.evaluate("k=>document.querySelector('#a'+k).scrollIntoView({block:k=='18-34'?'end':'start'})",k);g.wait_for_timeout(300);d=box(g,f'#a{k} .mo');js(g,f'#a{k} .mo');g.wait_for_timeout(350);b=box(g,'#ays');t(f'{k}: the menu stands under its dots, on their side, whole',abs(b[2]-min(d[2],w-12))<3 and b[1]>=11 and b[3]<=h-11 and b[0]>=11,[b,d]);shot(g,name+'-menu'+k) if k=='18-28' else 0;js(g,'#ays [data-do=g-share]');g.wait_for_timeout(200);b=box(g,'#ays');t('and its second part',b[1]>=11 and b[3]<=h-11);g.keyboard.press('Escape');g.wait_for_timeout(300)
    # the foot
    listen(g,'18:28');g.wait_for_timeout(600);p1=box(g,'#p1');bb=box(g,'#ap .bb');tx=box(g,'#a18-28');z=g.evaluate("[...document.querySelectorAll('#p1 button,#ap .bb button')].filter(e=>e.offsetWidth).map(e=>{const r=e.getBoundingClientRect();return[e.id,r.left,r.right,r.width]})")
    if w>=764: t('voice and page on one line, as wide as the text',abs(p1[1]-bb[1])<3 and p1[2]<=bb[0]+1 and abs(p1[0]-tx[0])<14 and abs(bb[2]-tx[2])<14,[p1,bb,tx]);srt=sorted(z,key=lambda x:x[1]);t('nothing crowds',all(a[2]<=b[1]+1 for a,b in zip(srt,srt[1:])) and min(x[3] for x in z)>=40,min(x[3] for x in z))
    else: t('a phone keeps two lines',p1[3]<=bb[1]+1)
    shot(g,name+'-foot');js(g,'#aoff')
    # a word, and an ayah from its list
    g.evaluate("document.querySelector('#a18-28').scrollIntoView()");js(g,'#a18-28 [data-w]');g.wait_for_timeout(300);js(g,'#shC');g.wait_for_timeout(2500);z=g.evaluate("(()=>{const q=s=>document.querySelector(s),s=q('#tct small').getClientRects();return[q('#cwP').textContent,q('#cwK').textContent,s.length,q('#tct small').scrollWidth<=q('#tct').clientWidth]})()");t('the page of a word: tools with their names, the root unbroken',z[0]=='ฟัง' and z[1]=='เก็บคำ' and z[2]==1 and z[3],z);shot(g,name+'-word')
    T=box(g,'#toc');js(g,'#list .cr');g.wait_for_timeout(600);b=box(g,'#ays');t('an ayah of the list opens in its place',max(abs(x-y) for x,y in zip(T,b))<3,[T,b]);shot(g,name+'-peek');js(g,'#ays [data-do=x]');g.wait_for_timeout(400);t('and back to the list',g.is_visible('#toc') and not g.is_visible('#ays'));c.close()
  # ---- the second reciter
  c=ctx(390,780);c.add_init_script(SPY);g=page(c,'#a2-9');js(g,'#bView');js(g,'[data-vx]');listen(g,'2:9');g.wait_for_timeout(600);js(g,'#aset');g.wait_for_timeout(300);js(g,'[data-lo=rd][data-v=hu]');shot(g,'reciter');js(g,'#dp [data-vx]');lit="(()=>{const r=document.querySelector('#ay .rd');return r?r.closest('.aya').dataset.a+':'+([...r.closest('.aya').querySelectorAll('[data-w]')].indexOf(r)+1):''})()"
  src=lambda g:g.evaluate("AUS.find(a=>!a.paused)?.duration||0")
  g.wait_for_function("AUS.find(a=>!a.paused&&a.duration>30)",timeout=40000);t('another reciter while it sounds: the same ayah, his file',32<src(g)<33.5 and g.evaluate(lit).startswith('2:9'),[src(g),g.evaluate(lit)])
  L=[]
  for s in(7.2,12.0,13.5,18.6,20.5): g.evaluate("s=>AUS.find(a=>!a.paused).currentTime=s",s);g.wait_for_timeout(350);L.append(g.evaluate(lit))
  t('he stops after word 8 and reads again from word 5: the light goes back with him',L==['2:9:6','2:9:8','2:9:5','2:9:6','2:9:7'],L)
  g.evaluate("AUS.find(a=>!a.paused).currentTime=27.4");a=g.evaluate("performance.now()");g.wait_for_function("k=>{const r=document.querySelector('#ay .rd');return r&&r.closest('.aya').dataset.a==k}",arg='2:10',timeout=20000);d=g.evaluate("performance.now()")-a;t('the silence after the ayah is passed over',d<2600,round(d))
  js(g,'#bMu');g.wait_for_function("window.mushaf?.L.state.on&&!mushaf.L.taking",timeout=60000);g.wait_for_timeout(1200);h=g.evaluate("[mushaf.L.here,mushaf.L.audio.src]");t('the mushaf goes on with him',h[0] and h[0]['k'] in('2:10','2:11') and 'husary' in h[1],h)
  g.evaluate("mushaf.L.start(2,9)");g.wait_for_function("mushaf.L.state.k=='2:9'&&mushaf.L.state.play&&!mushaf.L.state.busy",timeout=40000);L=[]
  for s in(170.4,172.0,177.5): g.evaluate("s=>mushaf.L.audio.currentTime=s",s);g.wait_for_timeout(500);L.append(g.evaluate("mushaf.L.here?.w"))
  t('there too the light goes back',L==[8,5,6],L);g.evaluate("mushaf.L.audio.currentTime=185.5");g.wait_for_timeout(2300);z=g.evaluate("[mushaf.L.state.k,mushaf.L.audio.currentTime]");t('and the silence is passed over',z[0]=='2:10' and z[1]>190.9,z)
  js(g,'#mbh');g.wait_for_timeout(300);js(g,'[data-mo=way][data-v=mem]');js(g,'[data-lo=rg][data-v=page]');js(g,'.lgo[data-lg]');g.wait_for_function("mushaf.L.state.it&&mushaf.L.state.seg",timeout=40000);g.evaluate("mushaf.L.step(1)");g.wait_for_timeout(600);g.wait_for_function("mushaf.L.state.seg",timeout=20000);z=g.evaluate("(()=>{const s=mushaf.L.state,i=s.it[s.x];return[i.lb,i.b,i.d,s.seg]})()");t('word after word with him',z[3] and 200<z[3][1]-z[3][0]<9000,z);js(g,'#moff')
  js(g,'#mgo');g.wait_for_timeout(1000);js(g,'#mvs');g.wait_for_timeout(300);js(g,'[data-lo=rd][data-v=ak]');g.wait_for_function("mushaf.L.audio.src.includes('akdr')&&!mushaf.L.audio.paused",timeout=40000);t('and back to the first',True);c.close()
  t('no error on the page',not errs,errs[:3])
print(f'{ok} ok, {bad} failed');sys.exit(bad>0)
