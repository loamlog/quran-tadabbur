"""Stopping places on the mushaf: right pairs, the text untouched, off = as before. python3 waqf.py [OUT]   also needs /tmp/old-reader.js = the released mushaf/reader.js   needs /tmp/old.html = the released index.html (git show origin/main:index.html > /tmp/old.html)"""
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

  import json
  D=json.load(open(R+'/data/waqf.json'));SH='D=>{'
  ink=lambda g:g.evaluate("()=>[...document.querySelectorAll('.cur canvas')].map(c=>{const d=c.getContext('2d').getImageData(0,0,c.width,c.height).data;let h=2166136261;for(let i=0;i<d.length;i++)h=Math.imul(h^d[i],16777619);return h>>>0}).filter((h,i,a)=>a.indexOf(h)==i).join()")
  pop=lambda g:g.evaluate("()=>{const p=document.querySelector('#mtip p');return p?p.innerText:''}")
  def setw(g,v): g.click('#mbl');g.click(f'[data-mo=waqf][data-v="{v}"]');g.wait_for_timeout(300);g.click('#dp [data-vx]');g.wait_for_timeout(300)
  def pg_(g,n): g.evaluate(M+f'.go({n})');drawn(g,n);g.wait_for_timeout(2500)
  for name,w,h in(('phone',390,780),('tablet',820,1180),('wide',1180,820)):
    print(name);c=ctx(w,h);H.old=True;c.route('**/mushaf/reader.js',lambda r:r.fulfill(path='/tmp/old-reader.js',content_type='text/javascript'));g=page(c,'#a2-9');H.old=False;g.evaluate("document.querySelector('#bMu').click()");drawn(g,3);pg_(g,3);g.evaluate(M+'.clear()');g.wait_for_timeout(300);p_old=ink(g);c.unroute('**/mushaf/reader.js');g.close()
    g=page(c,'#a2-9')
    if not g.evaluate("document.documentElement.classList.contains('mu')"): g.evaluate("document.querySelector('#bMu').click()")
    drawn(g,3);pg_(g,3);g.evaluate(M+'.clear()');g.wait_for_timeout(300);on=ink(g);shot(g,name+'-rest');setw(g,0);off=ink(g);t('off: every pixel as in the released version',off==p_old and on!=off,(p_old,off));
    g.reload();g.wait_for_timeout(1500);drawn(g,3);t('the choice is kept',g.evaluate("JSON.parse(localStorage['td-view']).mu.waqf")==0);setw(g,1);g.evaluate(M+'.clear()');g.wait_for_timeout(200);t('on again, the same',ink(g)==on)
    # the ink itself: whatever is opaque without the folds is the same with them
    r=g.evaluate("""async D=>{const f=()=>{const c=document.querySelector('.cur canvas');return c.getContext('2d').getImageData(0,0,c.width,c.height).data.slice()};const a=f();mushaf.m.stops(null);const b=f();mushaf.m.stops(D);let ink=0,bad=0;for(let i=3;i<b.length;i+=4)if(b[i]==255){ink++;if(a[i-3]!=b[i-3]||a[i-2]!=b[i-2]||a[i-1]!=b[i-1])bad++}return[ink,bad]}""",D);t('no pixel of the ink is touched',r[0]>1000 and r[1]==0,r)
    for q,n,want,no in(('2:9:8',3,'ย้อน',5),('2:6:6',3,'ย้อน',6),('2:17:7',4,'ย้อน',6),('2:17:12',4,'ย้อน',10),('2:5:5',2,'อ่านต่อ',6),('4:113:7',96,'ย้อน',6)):
      if not g.evaluate('n=>mushaf.m.shows(n)',n): pg_(g,n)
      k,s_=q.rsplit(':',1);tap(g,at(g,n,q));g.wait_for_timeout(300);x=pop(g);a=g.evaluate("([k,n])=>fetch('data/words.json').then(r=>r.json()).then(W=>W.find(x=>x[0]==k)[1][n-1])",[k,no])
      cov=g.evaluate("([k,n])=>{const r=mushaf.m.wordRect(k,n),t=document.querySelector('#mtip')?.getBoundingClientRect();return!!t&&!(r.right<=t.left||r.left>=t.right||r.bottom<=t.top+3||r.top>=t.bottom-3)}",[k,no]) if want=='ย้อน' else False
      t(q+' -> '+str(no),want in x and a in x and not cov,(x,cov))
      if q in('2:9:8','4:113:7','2:17:12'): shot(g,name+'-pair-'+q.replace(':','-'))
      g.evaluate("document.querySelector('header')&&mushaf.m.clear()");g.wait_for_timeout(150)
    t('4:113 in order',D['w']['4:113'][:2]==[[6,7],[7,6]])
    pg_(g,48);g.evaluate(M+'.clear()');g.wait_for_timeout(300);shot(g,name+'-48');rest=ink(g);tap(g,at(g,48,'2:282:5'));a=pop(g);shot(g,name+'-48-pair');g.wait_for_timeout(300);tap(g,at(g,48,'2:282:5'));g.wait_for_timeout(400);t('touched again: back to rest',a!='' and say(g)=='' and ink(g)==rest,(a,))
    x,y=at(g,48,'2:282:5');tap(g,at(g,48,'2:282:3'));t('a word without a stop: only its meaning',say(g)!='' and pop(g)=='');g.evaluate(M+'.clear()')
    # enlarge, turn, rotate, back
    g.evaluate("()=>{const b=document.querySelector('#mub').getBoundingClientRect();document.querySelector('#mub .mf').dispatchEvent(new WheelEvent('wheel',{ctrlKey:true,deltaY:-90,clientX:b.left+b.width/2,clientY:b.top+b.height/3,bubbles:true,cancelable:true}))}" if g.locator('#mub .mf').count() else "()=>{const e=document.querySelector('#mub'),b=e.getBoundingClientRect();e.dispatchEvent(new WheelEvent('wheel',{ctrlKey:true,deltaY:-90,clientX:b.left+b.width/2,clientY:b.top+b.height/3,bubbles:true,cancelable:true}))}");g.wait_for_timeout(600);t('enlarged',g.evaluate(M+'.zoomed'));shot(g,name+'-zoom');g.evaluate(M+'.unzoom()');g.wait_for_timeout(400);t('back from it: as before',ink(g)==rest)
    g.set_viewport_size({'width':h,'height':w});g.wait_for_timeout(2500);shot(g,name+'-turned');g.set_viewport_size({'width':w,'height':h});g.wait_for_timeout(2500);pg_(g,48);g.evaluate(M+'.clear()');g.wait_for_timeout(500);t('rotated and back: as before',ink(g)==rest)
    # with the voice, and while recalling
    g.evaluate('mushaf.L.start(2,282)');g.wait_for_timeout(3500);t('the voice reads on over it',st_(g) if False else g.evaluate('mushaf.L.state.play'));g.evaluate('mushaf.L.stop()');g.wait_for_timeout(400);t('and leaves it as it was',ink(g)==rest)
    g.evaluate(M+".hide('page')");g.wait_for_timeout(300);a=ink(g);g.evaluate(M+'.stops(null)');b=ink(g);t('while recalling no fold is drawn',a==b);g.evaluate('D=>mushaf.m.stops(D)',D);g.evaluate(M+'.hide(null)');g.wait_for_timeout(300)
    g.click('#mbl');g.click('.wqd summary');g.wait_for_timeout(500);shot(g,name+'-settings');g.click('#dp [data-vx]');c.close()
  # every record of the book against the drawn words
  c=ctx(390,780);g=page(c,'#a2-9');g.evaluate("document.querySelector('#bMu').click()");drawn(g,3)
  r=g.evaluate("""async D=>{const W=new Map((await fetch('data/words.json').then(r=>r.json())).slice(1).map(x=>[x[0],x[1]])),N=s=>s.normalize('NFC').replace(/[^ء-غف-يٱ]/g,''),bad=[];let n=0;const m=mushaf.m;
   for(const pn of[2,3,4,28,48,96,186,303,379,440,441,451,459,484,549]){for(let i=0;i<900&&!m._.ready.get(pn);i++){if(i%200==0)m.go(pn);await new Promise(r=>setTimeout(r,50))}const p=m._.ready.get(pn),by={};p.words.forEach(w=>(by[w.surah+':'+w.ayah]??={})[w.word]=w);
    for(const k in by)for(const s of D.w[k]||[])for(const w of s){n++;const x=m.theirs(k,w).map(i=>by[k][i]&&p.wordForm(by[k][i].index,'qpc')).join('');if(N(x)!=N(W.get(k)[w-1]))bad.push([k,w,x])}}return[n,bad.slice(0,5)]}""",D);t('drawn words are the words of the data, special ayat too',r[0]>200 and not r[1],r);c.close()
t('no script errors',not errs,errs[:3]);print(f'== {ok} ok, {bad} fail')
