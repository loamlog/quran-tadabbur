"""Round 13, part 1: writing while the voice reads, labels that go, ink over the highlighter, bars that step aside. python3 t13.py [OUT]   needs /tmp/old.html = the released index.html (git show origin/main:index.html > /tmp/old.html)"""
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
  for name,w,h in(('phone',390,780),('tablet',820,1180),('wide',1180,820)):
    print(name);c=ctx(w,h);g=page(c,'#a17-110');g.click('#bMu');drawn(g,293);g.wait_for_timeout(900);tap(g,num(g,'17:110'));g.wait_for_timeout(1300);chip(g,'pa');chip(g,'rf');chip(g,'gd')
    seek(g,'17:110');g.wait_for_timeout(900);g.evaluate("(()=>{const e=document.querySelector('#mf .padd');e.dispatchEvent(new WheelEvent('wheel',{bubbles:true}));e.scrollIntoView({block:'center'})})()");g.wait_for_timeout(400)
    b=g.locator('#mf .padd').first;r=b.bounding_box();tap(g,(r['x']+30,r['y']+r['height']/2));t('a line of my own opens while the voice reads',g.locator('#mf .pe').count()==1)
    g.keyboard.type('จะอ่านทุก');y0=top(g);seek(g,'17:111');g.wait_for_timeout(3000);t('next ayah: the meanings stand still',abs(top(g)-y0)<2 and st(g)=='17:111',(y0,top(g)));g.keyboard.type('คืน');shot(g,'write-'+name)
    seek(g,'18:4');g.evaluate('mushaf.L.step(1)');g.wait_for_timeout(5000);t('next page: the mushaf went on, the line is still open',pg(g)==294 and td(g)==293 and g.locator('.pe').count()==1 and g.input_value('.pe')=='จะอ่านทุกคืน' and abs(top(g)-y0)<2,(pg(g),td(g),g.locator('.pe').count(),y0,top(g)))
    g.keyboard.type('นะ');t('typing goes on in it',g.input_value('.pe')=='จะอ่านทุกคืนนะ');g.click('[data-pq=ok]');g.wait_for_timeout(600);t('done: seen where it was written',td(g)==293 and 'จะอ่านทุกคืนนะ' in g.inner_text('#mf'));g.wait_for_timeout(4500)
    t('then the meanings go to the voice',td(g)==pg(g)==294,(td(g),pg(g)));t('kept on its own page','จะอ่านทุกคืนนะ' in g.evaluate("localStorage['td-n293']||''") and 'จะอ่านทุกคืนนะ' not in g.evaluate("localStorage['td-n294']||''"))
    # the same in the writing sheet
    for typ in('note',):
      k=g.evaluate("document.querySelector('#mf .la').dataset.la");seek(g,'18:15');g.wait_for_timeout(600);p0=td(g);g.locator('#mf .la.on [data-mx=mo]').click();g.locator('#ays [data-do=nt]').click();g.wait_for_timeout(400);z=g.locator('[data-wm=type]');z.count() and z.click();g.fill('.wta','ข้อคิด');g.evaluate('mushaf.L.step(1)');g.wait_for_timeout(3500)
      t('the writing sheet stays when the leaf turns',pg(g)==p0+1 and td(g)==p0 and g.input_value('.wta')=='ข้อคิด',(p0,pg(g),td(g)));g.click('#fx');g.wait_for_timeout(4500);t('its text is kept, and the meanings follow after','ข้อคิด' in g.evaluate("n=>localStorage['td-n'+n]||''",p0) and td(g)==pg(g)==p0+1,(td(g),pg(g)))
    # a leaf turned by hand ends the line
    g.evaluate("document.querySelector('#mf .padd').click()");g.keyboard.type('ค้างไว้');p0=td(g);g.evaluate(M+'.turn(1)');g.wait_for_timeout(2500);t('turned by hand: follows at once, text kept',td(g)==p0+1 and 'ค้างไว้' in g.evaluate("n=>localStorage['td-n'+n]||''",p0),(p0,td(g)))
    # the button under the finger does not slide away
    seek(g,'18:21');g.wait_for_timeout(1500);r=g.evaluate("""async()=>{const S=document.querySelector('#scroll'),b=[...document.querySelectorAll('#mf .padd')].at(-1),W=n=>new Promise(r=>setTimeout(r,n)),run=async press=>{b.scrollIntoView({block:'center'});S.scrollTop-=400;await W(60);S.scrollBy({top:300,behavior:'smooth'});await W(130);if(press)b.dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}));const y=S.scrollTop;await W(350);return Math.round(Math.abs(S.scrollTop-y))};return[await run(0),await run(1)]}""");t('a button about to be pressed stops sliding',r[0]>40 and r[1]<min(60,r[0]/2),r)
    # gone to a practice by hand, and thinking before the touch
    seek(g,'18:21');g.wait_for_timeout(4500);g.evaluate("(()=>{const e=[...document.querySelectorAll('#mf .padd')].at(-1);e.dispatchEvent(new WheelEvent('wheel',{bubbles:true}));e.scrollIntoView({block:'center'})})()");g.wait_for_timeout(300);y0=top(g);g.wait_for_timeout(7000);y1=top(g);seek(g,'18:22');g.wait_for_timeout(5000);t('left where the reader went, however long',abs(y1-y0)<2 and abs(top(g)-y0)<2,(y0,y1,top(g)))
    g.evaluate('mushaf.L.step(1)');g.evaluate("document.querySelector('#mn1').click()");g.wait_for_timeout(1500);t('the voice buttons bring the meanings back',abs(g.evaluate("k=>document.querySelector(`#mf [data-la='${k}']`).getBoundingClientRect().top-document.querySelector('#scroll').getBoundingClientRect().top",st(g)))<260,st(g))
    # labels
    n=pg(g);seek(g,'18:21');g.wait_for_timeout(500);tap(g,at(g,n,'18:21:12') or (w/2,200));s0=say(g);t('a word touched while listening has its label',s0!='');shot(g,'label-'+name);g.wait_for_timeout(3200);t('gone when the voice is at other words',say(g)=='',say(g))
    tap(g,at(g,n,'18:21:12'));a=say(g);g.evaluate("document.querySelector('#scroll').dispatchEvent(new WheelEvent('wheel',{bubbles:true}))");t('gone when the meanings are scrolled',a!='' and say(g)=='')
    tap(g,at(g,n,'18:21:12'));a=say(g);g.evaluate('mushaf.L.step(1)');g.wait_for_timeout(250);t('gone at the next ayah',a!='' and say(g)=='',say(g))
    # the keyboard comes up, no sound
    g.evaluate('mushaf.L.stop()');g.wait_for_timeout(500);g.evaluate("document.querySelector('#mf .padd').click()");g.keyboard.type('แป้น');g.set_viewport_size({'width':w,'height':h-330});g.wait_for_timeout(900);v=g.input_value('.pe') if g.locator('.pe').count() else None;t('the keyboard does not close the line',v=='แป้น',v);t('and the line is in sight',g.evaluate("(()=>{const r=document.querySelector('.pe').getBoundingClientRect(),S=document.querySelector('#scroll').getBoundingClientRect();return r.top>=S.top&&r.bottom<=Math.min(S.bottom,innerHeight)&&!!document.elementFromPoint(r.left+30,r.top+r.height/2)?.closest('.pe')})()"));shot(g,'kb-'+name)
    n0=pg(g);g.set_viewport_size({'width':w,'height':h});g.wait_for_timeout(700);t('nor when it goes',g.locator('.pe').count()==1 and td(g)==pg(g)==n0,(td(g),pg(g)));g.evaluate("document.querySelector('[data-pq=ok]')?.click()");g.wait_for_timeout(500);t('and the sheet is still open',g.is_visible('#mfh'))
    c.close()
  print('bars');c=ctx(390,560);g=page(c,'#a2-255');g.wait_for_timeout(500);vis=lambda:[g.is_visible('header'),g.is_visible('#nav'),g.is_visible('#pgn')]
  def drag(y,dy):
    d=getattr(g,'_d',None) or c.new_cdp_session(g);g._d=d;d.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[{'x':384,'y':y}]})
    for i in range(1,21): d.send('Input.dispatchTouchEvent',{'type':'touchMove','touchPoints':[{'x':384,'y':y+dy*i/20}]});g.wait_for_timeout(16)
    v=[cls(g,'noh'),cls(g,'nob')];d.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]});return v
  for q in('ayah','vocab','reflect','act','guide'):
    g.evaluate("location.hash=''");g.evaluate("document.querySelector('#nav').classList.remove('up')");g.click(f'#nav [data-s={q}]');g.wait_for_timeout(500);room=g.evaluate("(()=>{const S=document.querySelector('#scroll');return S.scrollHeight-S.clientHeight})()")
    if room<200: print('  --   short page, nothing to scroll:',q,room);continue
    v=drag(480,-min(330,room-60));g.wait_for_timeout(100);a=v[0] and not g.is_visible('#nav');shot(g,'bars-'+q);g.wait_for_timeout(900);b=vis();drag(300,90);g.wait_for_timeout(800);t('bars step aside and return: '+q,a and b==[False,False,True] and vis()==[True]*3,(v,b,vis()))
    drag(480,-250);g.wait_for_timeout(700)
  g.evaluate("document.querySelector('#nav [data-s=reflect]').click()");g.wait_for_timeout(700);t('a category left half-way opens with its bars',vis()==[True]*3 and top(g)>50,(vis(),top(g)));c.close()
  print('ink')
  for old in(False,):
    c=ctx(1180,820,False);H.old=old;g=page(c,'#a59-23');H.old=False;g.evaluate("document.querySelector('#nav [data-s=paper]').click()");g.wait_for_timeout(400);g.evaluate("document.querySelector('[data-ex=sheet0]').click()");g.wait_for_timeout(700)
    b=g.locator('#fs canvas').bounding_box();X=b['x'];Y=b['y'];k=b['width']/1000
    def line(col,pts):
      g.click(f'#tools [data-c="{col}"]');g.mouse.move(X+pts[0][0]*k,Y+pts[0][1]*k);g.mouse.down();[g.mouse.move(X+q[0]*k,Y+q[1]*k,steps=8) for q in pts[1:]];r=g.evaluate(px0,[300,200]);g.mouse.up();return r
    px0="([a,b])=>{const c=document.querySelector('#fs canvas'),z=c.width/1000;let m=255*3;for(let i=-6;i<7;i++){const d=c.getContext('2d').getImageData((a+i)*z,b*z,1,1).data;if(d[3]>250)m=Math.min(m,d[0]+d[1]+d[2])}return m}"
    line('#3a302c',[(300,100),(300,300)]);d0=g.evaluate(px0,[300,200]);dm=line('hl',[(200,200),(400,200)]);d1=g.evaluate(px0,[300,200])
    if old: t('released version: the highlighter did pale the ink',d1>d0+40,(d0,d1));c.close();continue
    t('the ink is as dark under the highlighter, also while drawing',abs(d1-d0)<12 and abs(dm-d0)<12,(d0,dm,d1));line('#b0475a',[(350,150),(350,250)]);shot(g,'ink');S="JSON.parse(localStorage['td-i548']).s.map(s=>s[0])"
    g.click('#fx');g.wait_for_timeout(700);t('kept in the order of the hand',g.evaluate(S)==['#3a302c','hl','#b0475a'],g.evaluate(S))
    r=g.evaluate("""()=>{const c=document.createElement('canvas');c.width=c.height=400;const x=c.getContext('2d');inkTo(x,[['#3a302c',200,50,200,350],['hl',50,200,350,200]]);const d=x.getImageData(200,200,1,1).data;return[...d]}""");t('postcards and lists too',r[:3]==[58,48,44],r);c.close()
t('no script errors',not errs,errs[:3]);print(f'== {ok} ok, {bad} fail')
