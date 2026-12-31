"""Fingers on the mushaf trial page, in a simulated phone, tablet and desktop. python3 m12.py [OUT]"""
import sys,os,http.server,threading,functools
from playwright.sync_api import sync_playwright as P
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../..');OUT=sys.argv[1] if len(sys.argv)>1 else ''
class H(http.server.SimpleHTTPRequestHandler):
  def log_message(s,*a): pass
s=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=R));threading.Thread(target=s.serve_forever,daemon=True).start()
px=os.environ.get('HTTPS_PROXY');ok=bad=0;errs=[]
def t(n,c,x=''):
  global ok,bad;ok+=bool(c);bad+=not c;print('  ok ' if c else 'FAIL ',n,x)
with P() as p:
  b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'],**({'proxy':{'server':px,'bypass':'127.0.0.1'}} if px else {}))
  def new(w,h,pg,touch=True):
    c=b.new_context(viewport={'width':w,'height':h},device_scale_factor=2,has_touch=touch,is_mobile=touch);g=c.new_page();g.on('pageerror',lambda e:errs.append(str(e)));g.goto(f'http://127.0.0.1:{s.server_port}/mushaf/#{pg}');g.wait_for_function('window.m&&m._.shown().length>1',timeout=60000);g.wait_for_timeout(700);return c,g,c.new_cdp_session(g)
  def T(d,k,*q): d.send('Input.dispatchTouchEvent',{'type':k,'touchPoints':[{'x':x,'y':y,'id':i} for i,(x,y) in enumerate(q)]})
  def at(g,n,k): return g.evaluate('([n,k])=>m._.boxOf(n,k)',[n,k])
  def tap(g,d,q): T(d,'touchStart',q);T(d,'touchEnd');g.wait_for_timeout(450)
  say=lambda g:g.inner_text('#say') if g.is_visible('#pick') else ''
  shot=lambda g,n:OUT and g.screenshot(path=OUT+n+'.png')
  boxes='()=>JSON.stringify([...m._.ready.values()].filter(p=>p.n==m.page).flatMap(p=>p.words.map(w=>p.wordBoundsView(w.index))))'
  for name,w,h in(('phone',390,780),('tablet',756,1160)):
    c,g,d=new(w,h,548);print(name);B0=g.evaluate(boxes)
    q=at(g,548,'59:23:9');tap(g,d,q);x=say(g);t('tap: word and its Thai meaning','ٱلۡقُدُّوسُ' in x,x.replace('\n',' '));shot(g,name+'-word')
    r=g.evaluate("()=>[document.querySelector('#bar').getBoundingClientRect().top,Math.max(...m._.shown().map(c=>c.getBoundingClientRect().bottom))]");t('the line of words never covers the page',r[0]>=r[1]-1,r)
    g.tap('#all');g.wait_for_timeout(200);x=say(g);t('whole ayah, with its names','59:23' in x and 'المتكبر' in x and 'ٱللَّه' in x)
    tap(g,d,at(g,548,'59:18:3'));tap(g,d,at(g,548,'59:18:3'));t('tapping the same word lets it go',not say(g))
    q=at(g,548,'59:23:9');T(d,'touchStart',q);g.wait_for_timeout(500);t('hold: the ayah','อายะฮ์ 59:23' in say(g));e=at(g,548,'59:24:3');[T(d,'touchMove',[q[0]+(e[0]-q[0])*i/6,q[1]+(e[1]-q[1])*i/6]) for i in range(1,7)];T(d,'touchEnd');g.wait_for_timeout(200);x=say(g);t('drag on: a range','59:23–59:24' in x,x[:40].replace('\n',' '));t('still the same page',g.evaluate('m.page')==548)
    shot(g,name+'-range');t('no word moved',g.evaluate(boxes)==B0);g.tap('#x')
    q=at(g,548,'59:19:3');tap_=lambda:(T(d,'touchStart',q),T(d,'touchEnd'));tap_();g.wait_for_timeout(90);tap_();g.wait_for_timeout(500);t('double tap enlarges',g.evaluate('m.zoomed'));shot(g,name+'-zoom')
    T(d,'touchStart',(200,400));[T(d,'touchMove',(200-i*12,400-i*10)) for i in range(1,9)];T(d,'touchEnd');g.wait_for_timeout(200);t('dragging moves the enlarged page, does not turn it',g.evaluate('m.zoomed') and g.evaluate('m.page')==548)
    ms=g.evaluate("()=>new Promise(r=>{const a=[];let l=performance.now(),i=0;const f=n=>{a.push(n-l);l=n;const e=(t,x)=>{const T=new Touch({identifier:1,target:book,clientX:x,clientY:300});book.dispatchEvent(new TouchEvent(t,{touches:[T],changedTouches:[T],bubbles:true,cancelable:true}))};if(!i)e('touchstart',200);e('touchmove',200+i*3);if(++i<30)requestAnimationFrame(f);else{e('touchcancel',0);r(a.slice(2).sort((x,y)=>x-y)[20])}};requestAnimationFrame(f)})");t('frame while dragging enlarged (software drawing)',ms<120,round(ms))
    g.go_back();g.wait_for_timeout(300);t('Back leaves the enlarged page',not g.evaluate('m.zoomed') and g.url.endswith('548'))
    T(d,'touchStart',(150,300),(240,300));[T(d,'touchMove',(150-i*8,300),(240+i*8,300)) for i in range(1,8)];T(d,'touchEnd');g.wait_for_timeout(400);t('two fingers enlarge',g.evaluate('m.zoomed'))
    T(d,'touchStart',(60,300),(330,300));[T(d,'touchMove',(60+i*17,300),(330-i*17,300)) for i in range(1,8)];T(d,'touchEnd');g.wait_for_timeout(500);t('and go back to the whole page',not g.evaluate('m.zoomed'))
    d.send('Input.synthesizeScrollGesture',{'x':80,'y':400,'xDistance':w*.7,'yDistance':0,'speed':1600});g.wait_for_timeout(1500);t('finger to the right: next page',g.evaluate('m.page')==549,g.evaluate('m.page'))
    d.send('Input.synthesizeScrollGesture',{'x':w-80,'y':400,'xDistance':-w*.7,'yDistance':0,'speed':1600});g.wait_for_timeout(1500);t('finger to the left: page before',g.evaluate('m.page')==548,g.evaluate('m.page'))
    g.tap('#nx');g.wait_for_timeout(1200);t('arrow',g.evaluate('m.page')==549)
    g.tap('#where');g.wait_for_timeout(300);shot(g,name+'-goto');g.fill('#q','2:255');g.keyboard.press('Enter');g.wait_for_timeout(2500);t('go to 2:255: page 42, ayah marked',g.evaluate('m.page')==42 and '2:255' in say(g),say(g)[:30])
    g.tap('#x');g.tap('#bl');g.wait_for_timeout(300);shot(g,name+'-look');g.tap('[data-v="0"]');g.tap('[data-v=dark]');g.wait_for_timeout(600);g.go_back();g.wait_for_timeout(400);t('Back closes the sheet',not g.is_visible('#look'));shot(g,name+'-dark')
    g.reload();g.wait_for_function('window.m&&m._.shown().length',timeout=60000);t('colours remembered',g.evaluate('m.opt.theme+m.opt.names')=='dark0')
    c.close()
  print('desktop');c,g,d=new(1440,900,254,False);t('two pages, odd on the right',g.evaluate("()=>{const a=[...document.querySelectorAll('.mf-p[data-n=\"253\"],.mf-p[data-n=\"254\"]')].map(e=>e.getBoundingClientRect().left);return a[0]>a[1]}"))
  q=at(g,253,'13:28:3') if g.evaluate("()=>m._.ready.get(253).words.some(w=>w.surah==13&&w.ayah==28)") else None
  g.keyboard.press('ArrowLeft');g.wait_for_timeout(1200);t('left arrow key: next opening',g.evaluate('m.page')==255);g.keyboard.press('ArrowRight');g.wait_for_timeout(1200);t('right arrow key: back',g.evaluate('m.page')==253);shot(g,'desk')
  u=at(g,254,'13:37:9');g.mouse.click(*u);g.wait_for_timeout(500);x=say(g);t('13:37 word 8 of ours is 8-9 of the engine',g.evaluate("()=>m._.ready.get(254).highlightHandles().length")==1 and x!='',x.replace('\n',' '))
  c.close()
  c,g,d=new(1160,756,92);t('tablet on its side: two pages',g.evaluate('m.two'));g.set_viewport_size({'width':756,'height':1160});g.wait_for_timeout(1500);t('turned upright: one page, same place',not g.evaluate('m.two') and g.evaluate('m.page') in(91,92),g.evaluate('m.page'));c.close()
  c=b.new_context(viewport={'width':390,'height':780});g=c.new_page();g.route('**/548.qvp',lambda r:r.abort());g.goto(f'http://127.0.0.1:{s.server_port}/mushaf/#548');g.wait_for_selector('.mf-p button',timeout=30000);g.unroute('**/548.qvp');g.click('.mf-p button');g.wait_for_timeout(2500);t('a page that failed opens on a tap',g.evaluate('m._.ready.has(548)'));c.close()
t('no script errors',not errs,errs[:3]);print(f'== {ok} ok, {bad} fail')
