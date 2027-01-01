"""Round 13, item 46 and the findings of 1 Jan 2027, 16:56: read up to here, the shade of the stops in one piece, nothing over the text. python3 t13h.py [OUT]   needs /tmp/old.html = the released index.html"""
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


  kp=lambda g:g.evaluate("JSON.parse(localStorage['td-marks']||'{}').a?.k||''");ring=lambda g:g.evaluate("[...document.querySelectorAll('#ay .aya.kpt')].map(e=>e.dataset.a).join()")
  PX="""k=>{const m=mushaf.m._,q=m.markOf(k),c=[...document.querySelectorAll('.cur canvas')].find(c=>{const r=c.getBoundingClientRect();return q[0]>r.left&&q[0]<r.right}),r=c.getBoundingClientRect(),s=c.width/r.width,d=c.getContext('2d').getImageData((q[0]-r.left-8)*s,(q[1]-r.top-8)*s,16*s,16*s).data;let n=0;for(let i=0;i<d.length;i+=4)if(d[i+3]>200&&d[i]>130&&d[i]<185&&d[i+1]<100)n++;return n/(d.length/4)}"""
  c=ctx(390,780);c.add_init_script("if(location.protocol!='about:'&&localStorage.zz){const[p,u]=JSON.parse(localStorage.zz),q=JSON.parse(localStorage['td-place']);delete localStorage.zz;q.t.p=p;q.u=u;localStorage['td-place']=JSON.stringify(q)}");g=page(c,'#a18-28');wait=lambda g:g.wait_for_timeout(1400)
  tap(g,g.evaluate("(()=>{const e=document.querySelector('#a18-28 .no');e.scrollIntoView({block:'center'});const r=e.getBoundingClientRect();return[(r.left+r.right)/2,(r.top+r.bottom)/2]})()"));wait(g);t('a touch on the ring: kept, the ring filled and no line under it',kp(g)=='18:28' and ring(g)=='18:28' and not g.locator('.kpl').count(),[kp(g),ring(g)])
  js(g,'#a18-29 [data-ay]');g.wait_for_timeout(300);t('also among the tools of the ayah',g.inner_text('#ays [data-do=kp]').strip()=='อ่านถึงตรงนี้');js(g,'#ays [data-do=kp]');wait(g);t('a new one takes the place of the old',kp(g)=='18:29' and ring(g)=='18:29')
  js(g,'#toast button');wait(g);t('undone by one touch',kp(g)=='18:28');js(g,'#a18-28 .no');wait(g);t('taken off by the same ring',kp(g)=='' and ring(g)=='');js(g,'#a18-28 .no');wait(g);js(g,'#a18-28 [data-ay]');g.wait_for_timeout(300);t('the menu says how to take it off',g.inner_text('#ays [data-do=kp]').strip()=='เอาที่คั่นออก');js(g,'#ays [data-do=kp]');wait(g);t('and does',kp(g)=='');js(g,'#a18-29 .no');wait(g)
  for m in('1.45','.85'): g.evaluate("v=>document.documentElement.style.setProperty('--as',v)",m);g.wait_for_timeout(150);z=g.evaluate("(()=>{const r=document.querySelector('#a18-29 .no').getBoundingClientRect();return[r.width,r.height]})()");shot(g,'ring'+m)
  js(g,'#bMu');drawn(g,297);g.wait_for_timeout(1200);g.evaluate('mushaf.m.clear()');a=[g.evaluate(PX,k) for k in('18:29','18:30')];t('the same ring is filled on the mushaf, and only that one',a[0]>.35 and a[1]<.2,a);shot(g,'mushaf')
  tap(g,num(g,'18:31'));g.wait_for_timeout(1500);js(g,'#mf .la.on [data-mx=mo]');g.wait_for_timeout(300);js(g,'#ays [data-do=kp]');wait(g);a=[g.evaluate(PX,k) for k in('18:29','18:31')];t('from the meanings of the mushaf: the ring moves',kp(g)=='18:31' and a[0]<.2 and a[1]>.35,a);js(g,'#mft0 [data-ms=x]');g.wait_for_timeout(600)
  q=g.evaluate("(()=>{const r=mushaf.m.wordRect('18:30',2);return[(r.left+r.right)/2,(r.top+r.bottom)/2]})()");d=c.new_cdp_session(g);d.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[{'x':q[0],'y':q[1]}]});g.wait_for_timeout(800);d.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]});g.wait_for_timeout(400);t('held: the label of the ayah offers it',g.locator('#mtip [data-t=kp]').count()==1);shot(g,'hold');js(g,'#mtip [data-t=kp]');wait(g);t('and keeps it',kp(g)=='18:30',kp(g))
  js(g,'#mwh');g.wait_for_timeout(400);t('"go to" shows it first',g.is_visible('#list .kpr') and '18:30' in g.inner_text('#list .kpr'));shot(g,'goto');js(g,'#x');g.wait_for_timeout(300);js(g,'#bMark');wait(g);t('kept pages stand beside it, untouched',g.evaluate("JSON.parse(localStorage['td-marks']).p")==[297] and kp(g)=='18:30')
  # opening again
  def again(pg,h):
    g.evaluate("([p,h])=>{localStorage.zz=JSON.stringify([p,Date.now()-h*36e5])}",[pg,h]);g.goto('about:blank');g.goto(U);g.wait_for_selector('#main section.on',state='attached');g.wait_for_timeout(2500);return g.evaluate("JSON.parse(localStorage['td-last'])")
  t('opened again after looking elsewhere: at the kept page',again(50,5)==297);drawn(g,297);js(g,'#mrd');g.wait_for_timeout(900);z=again(300,5);t('read on past it: where the reader was',z==300,z);z=again(50,0);t('left a moment ago: where the reader was',z==50,z);z=again(50,5);r=g.evaluate("document.querySelector('.kpt .no')?.getBoundingClientRect().top");t('reading page: its ring in sight, what comes next under it',z==297 and r and 100<r<360,[z,r]);shot(g,'again')
  js(g,'#ttl');g.wait_for_timeout(300);js(g,'#list .kx');wait(g);t('taken off from the list',kp(g)=='' and not g.locator('#list .kpr').count());js(g,'#x');g.wait_for_timeout(300)
  # backup and the version before
  js(g,'#a18-30 .no');wait(g);M1=g.evaluate("localStorage['td-marks']");z=g.evaluate("JSON.parse(localStorage['td-marks'])");t('kept in a field of its own',sorted(z)==['a','p','u'] and z['p']==[297],z);H.old=True;g.goto('about:blank');g.goto(U);g.wait_for_timeout(2500);g.evaluate("document.querySelector('#bMark').click()");g.wait_for_timeout(1500);z=g.evaluate("JSON.parse(localStorage['td-marks'])");t('the released version opens it and leaves it alone',z.get('a',{}).get('k')=='18:30',z);H.old=False;c.close()
  # ---- nothing between the bars, nothing over the text
  for dpr in(2,2.75,3):
    c=p.chromium.launch_persistent_context(tempfile.mkdtemp(),executable_path='/usr/bin/google-chrome',viewport={'width':393,'height':800},device_scale_factor=dpr,has_touch=True,is_mobile=True,service_workers='block',args=['--no-sandbox','--mute-audio','--autoplay-policy=no-user-gesture-required']);g=page(c,'#a18-28');g.evaluate("document.querySelector('#scroll').scrollTop=400");g.wait_for_timeout(300);g.evaluate("document.querySelector('#scroll').scrollTop=250");g.wait_for_timeout(600);g.evaluate("document.querySelector('#nav').classList.remove('up')");g.wait_for_timeout(400)
    z=g.evaluate("(()=>{const h=document.querySelector('header').getBoundingClientRect(),n=document.querySelector('#nav').getBoundingClientRect();return[h.bottom,n.top,n.height]})()");t(f'no strip between the two bars ({dpr})',z[1]<=z[0]-.5 and z[1]>z[0]-6 and z[2]>30,z)
    if dpr==2: listen(g,'18:28');g.evaluate("document.querySelector('#scroll').dispatchEvent(new Event('touchmove'))");g.evaluate("P0=document.querySelector('#fol');P0.hidden=false;P0.innerHTML='<b>18:28</b><small>กลับไปที่เสียง</small>'");g.wait_for_timeout(200);z=g.evaluate("(()=>{const f=document.querySelector('#fol').getBoundingClientRect(),q=document.querySelector('#p1').getBoundingClientRect();return[f.top>=q.top-1,f.bottom<=q.bottom+1,f.width,document.querySelector('#albl').offsetWidth]})()");t('back to the voice stands in the player',z[0] and z[1] and z[2]>70 and z[3]==0,z);shot(g,'away')
    c.close()
  # ---- stops in one shade
  for w,h in((390,780),(820,1180)):
    c=ctx(w,h);g=page(c,'#a18-14')
    chk="""()=>{const o=[];for(const f of document.querySelectorAll('#ay .fld:not(.hid)')){const h=f.parentNode.getBoundingClientRect(),r=f.getBoundingClientRect();o.push([f.dataset.f,r.left>=h.left-6&&r.right<=h.right+6,r.width>3&&r.height>20])}const L=[...document.querySelectorAll('#a18-14 .fld')].filter(f=>f.dataset.f=='18:14:10').map(f=>f.getBoundingClientRect());return[o.length,o.filter(x=>!x[1]||!x[2]).length,L.length,new Set(L.map(r=>Math.round(r.top))).size]}"""
    z=g.evaluate(chk);t(f'{w}: one piece for each line, inside the text',z[0]>5 and z[1]==0 and z[2]==z[3]>=1,z);js(g,'#bView');js(g,'#dp [data-sl=ww]');g.wait_for_timeout(500);z=g.evaluate(chk);t('without the meanings under the words too',z[0]>5 and z[1]==0 and z[2]==z[3]>=1,z);js(g,'#dp [data-mo=as]:nth-of-type(4)');g.wait_for_timeout(600);z2=g.evaluate(chk);t('and with larger letters',z2[1]==0 and z2[2]==z2[3],z2)
    js(g,'#dp [data-mo=waqf][data-v="0"]');g.wait_for_timeout(300);t('off: none',not g.locator('#ay .fld').count());c.close()
  # ---- the page of a word
  c=ctx(360,740);g=page(c,'#a18-14');js(g,'#a18-14 [data-w]');g.wait_for_timeout(300);js(g,'#shC');g.wait_for_timeout(2500);z=g.evaluate("(()=>{const q=s=>document.querySelector(s).getBoundingClientRect();return[q('#cs').top,q('#cwP').top,q('#x').top,q('#cwK').right<=q('#x').left+1,document.querySelector('#toc .list').getBoundingClientRect().top]})()");t('the page of a word: its tools under it, the findings begin high',z[4]<270,z);js(g,'#cwK');g.wait_for_timeout(300);t('kept for review, said so',g.get_attribute('#cwK','aria-pressed')=='true' and 'เก็บไว้' in g.inner_text('#toast') if g.is_visible('#toast') else g.get_attribute('#cwK','aria-pressed')=='true');c.close()
  t('no error on the page',not errs,errs[:3])
print(f'{ok} ok, {bad} failed');sys.exit(bad>0)
