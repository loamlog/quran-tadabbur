"""Round 13, part 2: the reading page and the pen, meanings that go with the voice. python3 t13b.py [OUT]   needs /tmp/old.html = the released index.html (git show origin/main:index.html > /tmp/old.html)"""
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
  TB="[...document.querySelectorAll('#nav button')]";sec=lambda g:g.evaluate("document.querySelector('#main section.on').id")
  nav=lambda g,s:(g.evaluate("s=>document.querySelector(`#nav [data-s=${s}]`).click()",s),g.wait_for_timeout(300))
  def drag(g,x,y,dx,dy=0,n=12,hold=None):
    d=g._cdp=getattr(g,'_cdp',None) or g.context.new_cdp_session(g);d.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[{'x':x,'y':y}]})
    for i in range(1,n+1): d.send('Input.dispatchTouchEvent',{'type':'touchMove','touchPoints':[{'x':x+dx*i/n,'y':y+dy*i/n}]});g.wait_for_timeout(16)
    if hold: hold()
    d.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]});g.wait_for_timeout(700)
  for name,w,h in(('phone',390,780),('tablet',820,1180)):
    print(name);c=ctx(w,h);H.old=True;g=page(c,'#a59-23');g.evaluate("location.hash=''")
    g.locator('#a59-23 .mo').first.click();g.click('#ays [data-do=nt]');z=g.locator('[data-wm=type]');z.count() and z.click();g.fill('.wta','ที่จดเดิม');g.click('#fx');g.wait_for_timeout(1200)
    nav(g,'paper');g.evaluate("document.querySelector('[data-ex=sheet0]').click()");g.wait_for_timeout(500);b=g.locator('.wpp canvas').bounding_box();dr=lambda y:(g.mouse.move(b['x']+40,b['y']+y),g.mouse.down(),[g.mouse.move(b['x']+40+i*15,b['y']+y+i%3) for i in range(12)],g.mouse.up(),g.wait_for_timeout(200))
    dr(60);g.click('#tools [data-c=hl]');dr(63);g.click('#fx');g.wait_for_timeout(1500);n0,i0=g.evaluate("[localStorage['td-n548'],localStorage['td-i548']]");H.old=False;g.close();g=page(c)
    t('old text and old strokes are as they were',g.evaluate("[localStorage['td-n548'],localStorage['td-i548']]")==[n0,i0] and i0 and '"hl"' in i0)
    # order
    t('categories in the order asked for',g.evaluate(TB+".map(b=>b.dataset.s).join()")=='ayah,reflect,act,guide,vocab,paper');nav(g,'ayah');g.wait_for_timeout(500)
    # the printed names
    g.evaluate("location.hash='a10-1'");g.wait_for_timeout(1800);z=g.evaluate("()=>{const b=document.querySelector('.bnd').getBoundingClientRect(),q=document.querySelector('.bsm').getBoundingClientRect(),n=document.querySelector('.bnd b');return[document.documentElement.classList.contains('prn'),b.width/b.height,b.left>=0&&b.right<=innerWidth,q.height,n.textContent,getComputedStyle(n,'::before').fontFamily,document.fonts.check('20px \"Tadabbur Surah\"')]}")
    t('surah name and basmalah in print, the text still there',z[0] and 6.6<z[1]<6.95 and z[2] and 'يونس' in z[4] and 'Tadabbur' in z[5] and z[6],z);shot(g,'sura-'+name)
    # swipe
    mid=h*.5;v=[]
    drag(g,w*.7,mid,-w*.5,3,hold=lambda:v.append(g.evaluate("()=>{const a=document.querySelector('#main section.on'),b=document.querySelector('.swn');return[a.getBoundingClientRect().left,b&&b.id,b&&b.getBoundingClientRect().left,document.querySelector('#scroll').scrollLeft]}")) or shot(g,'swipe-'+name))
    t('the page follows the finger, the next category beside it',v[0][0]<-w*.3 and v[0][1]=='reflect' and 0<v[0][2]<w and v[0][3]==0,v);t('let go: next category, bars in sight',sec(g)=='reflect' and not g.locator('.swn').count() and not cls(g,'noh') and g.evaluate("document.querySelector('#nav .on').dataset.s")=='reflect',sec(g))
    drag(g,w*.3,mid,w*.5,2);t('the other way: back',sec(g)=='ayah',sec(g));drag(g,w*.3,mid,w*.5,2);t('nothing before the first',sec(g)=='ayah' and g.evaluate("document.querySelector('#main section.on').style.transform")=='')
    drag(g,w*.7,mid,-w*.12,0,n=30,hold=lambda:g.wait_for_timeout(300));t('a small move: stays',sec(g)=='ayah');drag(g,8,mid,w*.6);t('from the edge of the screen: left to the phone',sec(g)=='ayah')
    y0=top(g);drag(g,w*.5,h*.75,20,-h*.4);t('up and down still scrolls',top(g)>y0+100 and sec(g)=='ayah',top(g));y0=top(g);drag(g,w*.7,mid,-w*.5);drag(g,w*.3,mid,w*.5);t('back at the height where reading was left',abs(top(g)-y0)<3 and sec(g)=='ayah',(y0,top(g)))
    g.go_back();g.wait_for_timeout(600);t('Back goes to the category before',sec(g)=='reflect',sec(g));nav(g,'paper');g.wait_for_timeout(500);b=g.locator('#sheets canvas').first.bounding_box();drag(g,w*.3,b['y']+90,w*.5);t('a sheet of paper is not swiped away',sec(g)=='paper');g.evaluate("closeWr=0" if False else "0");g.is_visible('#pdone') and g.click('#pdone');nav(g,'ayah');g.wait_for_timeout(400)
    # the sign of a word
    g.evaluate("location.hash='a2-7'");g.wait_for_timeout(1500);j=g.evaluate("[...document.querySelectorAll('#a2-7 .w')].findIndex(e=>/غِشَٰوَة/.test(e.textContent))");g.locator('#a2-7 .w').nth(j).click();g.wait_for_timeout(600)
    z=g.evaluate("()=>{const s=document.querySelector('#sheet').getBoundingClientRect(),i=document.querySelector('#shT');return[i.innerText,s.left>=10&&s.right<=innerWidth-10,i.children.length]}");t('the meaning alone, clear of the edge',z[0].strip()!='' and z[1] and z[2]==0,z);shot(g,'word-'+name)
    g.click('#shC');g.wait_for_timeout(2500);t('where a word is found: colour only, not bold',g.evaluate("()=>{const m=[...document.querySelectorAll('#list .cr mark')];return m.length>3&&m.every(e=>+getComputedStyle(e).fontWeight<=400&&getComputedStyle(e).color!=getComputedStyle(e.parentNode).color&&getComputedStyle(e).backgroundColor=='rgba(0, 0, 0, 0)')}"));shot(g,'conc-'+name);g.click('#x');g.wait_for_timeout(500)
    # index
    g.evaluate("document.querySelector('#ttl').click()");g.wait_for_timeout(700);t('index: printed names in rose',g.evaluate("()=>{const b=document.querySelector('#list .sr b');return getComputedStyle(b,'::before').fontFamily.includes('Tadabbur')&&b.getBoundingClientRect().width>40}"));shot(g,'toc-'+name);g.click('#x');g.wait_for_timeout(400)
    t('the picture of the mushaf page is gone, other pictures stay',not g.locator('.pgim').count() and g.locator('#reflect .crop').count()>0)
    # display
    g.evaluate("document.querySelector('#bView').click()");g.wait_for_timeout(400);shot(g,'view-'+name);k0=g.evaluate("localStorage['td-show']");t('no loose buttons: every choice has a name',not g.locator('#dpi .nx:not([data-mo=fs]),#dpi .sg3').count());g.click('#dp [data-mo=bk][data-v="0"]');g.wait_for_timeout(400);t('the text alone, one touch',g.locator('.flow').count()==1 and g.locator('#dp [data-mo=fl]').count()==2);shot(g,'viewb-'+name)
    g.click('#dp [data-mo=fl][data-v="0"]');g.wait_for_timeout(300);t('ayah by ayah',not g.locator('.flow').count());g.click('#dp [data-mo=bk][data-v="1"]');g.wait_for_timeout(400);a,b_=[__import__('json').loads(x) for x in(k0,g.evaluate("localStorage['td-show']"))];t('and back to what was chosen',all(a.get(k)==b_.get(k) for k in('ar','ww','th','fn','tf','vc','rf','pa','gd')),(a,b_));g.click('#dp [data-vx]')
    # writing with the ayah in sight, page 23 is translated
    nav(g,'reflect');g.wait_for_timeout(400);g.locator('#rf-1 [data-wr=s1]').first.click();g.wait_for_timeout(900);z=g.locator('[data-wm=type]');z.click() if z.count() else 0;g.wait_for_timeout(500);t('writing an answer: its ayah with translation is there',g.is_visible('.wa .plain') and len(g.inner_text('.wa'))>60,g.inner_text('.wa summary'));shot(g,'about-'+name)
    # round 13, 3.5+: a text too long for the screen has a short form instead of being folded away
    if g.locator('.wab.lg').count():
      ptop=lambda:g.evaluate("document.querySelector('.wta,.wpp').getBoundingClientRect().top");a=ptop();t('a long text: in short, the question whole',a<h*.5 and g.is_visible('.pvw') and g.is_visible('.wab .q'),a);g.click('.wa summary');g.wait_for_timeout(300);t('whole on one touch',ptop()>a and not g.is_visible('.pvw'));g.click('.wa summary');g.click('[data-wm=pen]');g.wait_for_selector('.wab.lg');g.wait_for_timeout(300);t('short also with the pen',g.is_visible('.pvw') and g.is_visible('.wpp canvas'))
    else:
      A=g.evaluate("document.querySelector('.wta').offsetHeight");g.click('.wa summary');g.wait_for_timeout(300);B_=g.evaluate("document.querySelector('.wta').offsetHeight");t('folded away: more room',B_>=A and not g.is_visible('.wa .plain'),(A,B_));g.click('[data-wm=pen]');g.wait_for_timeout(400);t('folded also with the pen',not g.is_visible('.wa .plain') and g.is_visible('.wpp canvas'));g.click('.wa summary');g.wait_for_timeout(300)
    # own colours
    g.click('[data-own2=p]');g.wait_for_timeout(300);t('the first time the colours are shown',g.is_visible('#pal'));shot(g,'pal-'+name);r=g.evaluate("(()=>{const r=document.querySelector('#pal').getBoundingClientRect();return[r.left,r.right,r.top]})()");t('they fit',r[0]>=0 and r[1]<=w and r[2]>=0,r);g.click('#pal [data-pc="#7a5a9c"]');t('chosen: closed',not g.is_visible('#pal'))
    b=g.locator('.wpp canvas').bounding_box();dr(50);g.click('[data-own2=h]');g.wait_for_timeout(200);t('second own colour is taken up without asking again',not g.is_visible('#pal'));g.click('[data-own2=h]');g.click('#pal [data-pc="#a9d3e6"]');dr(54);g.wait_for_timeout(1300)
    P0=g.evaluate("(()=>{const k=Object.keys(localStorage).filter(k=>/^td-k\\d/.test(k)).map(k=>JSON.parse(localStorage[k]).p).find(p=>p.s1);return k.s1.map(q=>q[0])})()");t('strokes keep their colour codes',P0==['#7a5a9c','h#a9d3e6'],P0);shot(g,'pen-'+name)
    px2=g.evaluate("()=>{const c=document.querySelector('.wpp canvas'),x=c.getContext('2d'),d=x.getImageData(0,0,c.width,c.height).data;let p=0,h=0;for(let i=0;i<d.length;i+=4){if(Math.abs(d[i]-0x7a)<4&&Math.abs(d[i+1]-0x5a)<4&&Math.abs(d[i+2]-0x9c)<4&&d[i+3]>250)p++;if(d[i+2]>d[i]+20&&d[i+3]>90&&d[i+3]<200)h++}return[p,h]}");t('ink full over the own highlighter',px2[0]>500 and px2[1]>500,px2);g.click('#undo');g.click('#fx');g.wait_for_timeout(600)
    g.reload();g.wait_for_timeout(1800);t('colours remembered',g.evaluate("localStorage['td-pcol']")=='{"p":"#7a5a9c","h":"#a9d3e6"}')
    # meanings with the voice
    g.evaluate("location.hash='a59-22'");g.wait_for_timeout(1300);nav(g,'ayah');g.evaluate("document.querySelector('#bMu').click()");drawn(g,548);g.wait_for_timeout(800);seek(g,'59:22');g.wait_for_timeout(700);t('not on unless chosen',not g.locator('.wlb').count());g.click('#mgo') if not g.is_visible('#mvs') else 0;g.wait_for_timeout(300);g.click('#mvs');g.wait_for_timeout(400);shot(g,'voice-'+name);g.click('#dp [data-lo=gl][data-v="1"]');g.click('#dp [data-vx]');S=[]
    for i in range(24):
      S.append(g.evaluate("()=>{const e=document.querySelector('.wlb'),r=mushaf.m.spot('now');if(!e||!r)return null;const q=e.getBoundingClientRect();return[e.textContent,q.left>=0&&q.right<=innerWidth&&q.top>=0,q.bottom<=r.top+2||q.top>=r.bottom-2,mushaf.L.state.k,document.querySelectorAll('#mub .wlb').length,e.querySelectorAll('button').length]}"));g.wait_for_timeout(330)
      if i==8: shot(g,'gloss-'+name)
    X=[x for x in S if x];t('the meaning goes word by word with the voice',len(X)>18 and len({x[0] for x in X})>4,[x[0] for x in X][::4]);t('inside the screen, off the word, one label, no button',all(x[1] and x[2] and x[4]==1 and x[5]==0 for x in X))
    tap(g,at(g,548,'59:23:5'));t('a touched word has its label, the one of the voice stays',bool(say(g)) and g.locator('.wlb').count()==1);g.wait_for_timeout(5900);t('then the voice again',g.locator('.wlb').count()==1 and not say(g))
    seek(g,'59:23');tap(g,num(g,'59:23'));g.wait_for_timeout(2500);t('together with the meanings of the page',g.is_visible('#mfh') and g.locator('.wlb').count()==1);shot(g,'gloss2-'+name);shut(g);seek(g,'60:6');g.wait_for_timeout(2500)
    w_=g.evaluate("()=>{const r=mushaf.m.spot('now');return[mushaf.L.state.k,document.querySelector('.wlb')?.textContent]}");t('an ayah on the next leaf',bool(w_[1]),w_);g.evaluate("mushaf.L.stop()");g.wait_for_timeout(500);t('stopped: gone',not g.locator('.wlb').count())
    # another edge: 60:1 to the end of hiding
    g.click('#mbh');g.wait_for_timeout(300);g.click('[data-mo=eyo]');g.wait_for_timeout(700);k=g.evaluate("mushaf.m.ayahs()[0]");seek(g,k);g.wait_for_timeout(2500);z=g.evaluate("()=>[!!document.querySelector('.wlb'),mushaf.m.hiding]");t('while recalling: only where the voice is',z==[True,True],z);shot(g,'hide-'+name);g.evaluate("mushaf.L.stop()")
    t('the old note is still whole',g.evaluate("localStorage['td-n548']")==n0);c.close()
  c=ctx(390,780);g=c.new_page();g.route('**/band.svg*',lambda r:r.abort());g.goto(U+'#a10-1');g.wait_for_timeout(2500);t('no band file: the plain name in the same place','يونس' in g.inner_text('.sura') and not cls(g,'prn'));shot(g,'plain');c.close()
print(f'== {ok} ok, {bad} fail',errs[:4])
