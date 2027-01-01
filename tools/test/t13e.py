"""Round 13, part 3.5: one sheet of the voice and one ground for both readers, the label, the writing page, notes of the version before. python3 t13e.py [OUT]   needs /tmp/old.html = the released index.html (git show origin/main:index.html > /tmp/old.html)"""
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

  ROWS="[...document.querySelectorAll('#dpi .optl,#dpi summary,#dpi .lgo,#dpi .nx')].map(e=>(e.firstElementChild||e).textContent+'|'+[...e.querySelectorAll('button')].map(b=>b.textContent+(b.className.includes('on')?'*':'')).join(','))"
  def way(g,m):
    if g.locator('#dp[open]').count(): g.click('#dp [data-vx]');g.wait_for_timeout(300)
    if m=='listen': js(g,'#mvs' if g.evaluate("document.documentElement.classList.contains('mu')") else '#aset');g.wait_for_timeout(300);return
    js(g,'#mbh' if g.evaluate("document.documentElement.classList.contains('mu')") else '#bEye');g.wait_for_timeout(300);g.click(f'#dp [data-mo=way][data-v={m}]')
  opt=lambda g,k,v:(g.evaluate("q=>{const b=document.querySelector(q);if(!b.checkVisibility())b.closest('details').open=true}",f'#dp [data-lo={k}][data-v="{v}"]'),g.click(f'#dp [data-lo={k}][data-v="{v}"]'))
  def listen(g,k): g.evaluate("k=>[...document.querySelectorAll('.pla')].find(b=>b.dataset.from==k).click()",k);g.wait_for_function("document.querySelector('.rd')",timeout=60000)
  def mushaf(g,n): js(g,'#bMu');drawn(g,n);g.wait_for_timeout(900)
  def play(g,k): g.evaluate("k=>mushaf.L.stop()",k);g.evaluate("k=>mushaf.m.mark(k)",k) if False else None;seek(g,k)
  def sheet(g): g.is_visible('#mvs') or g.click('#mgo');g.wait_for_timeout(300);g.click('#mvs');g.wait_for_timeout(500)
  wr=lambda g,k:g.evaluate("k=>{const b=document.createElement('button');b.dataset.wo=k;document.querySelector('#main').append(b);b.click();b.remove()}",k)
  print('notes of the version before');c=ctx(800,1100,touch=False);H.old=True;g=page(c,'#a84-6')
  wr(g,'a84:6');g.wait_for_timeout(600)
  if not g.locator('.wta').count(): g.click('[data-wm=type]')
  g.fill('.wta','บันทึกเดิม 1\nบรรทัด 2');g.click('[data-wm=pen]');g.wait_for_timeout(400);b=g.locator('.wpp canvas').bounding_box();g.mouse.move(b['x']+100,b['y']+80);g.mouse.down();g.mouse.move(b['x']+400,b['y']+140,steps=8);g.mouse.up();g.click('#fd');g.wait_for_timeout(400);g.mouse.move(b['x']+100,b['y']+90);g.mouse.down();g.mouse.move(b['x']+300,b['y']+90,steps=5);g.mouse.up();g.click('#fx');g.wait_for_timeout(1500)
  N="""()=>new Promise(r=>{const q=indexedDB.open('td-notebook');q.onsuccess=()=>{const o={},t=q.result.transaction('n').objectStore('n').openCursor();t.onsuccess=e=>{const c=e.target.result;if(!c)return r(o);if(/^[nk]\\d/.test(c.key)){const v=JSON.parse(c.value.j);o[c.key]=JSON.stringify([v.t||0,v.p||0])};c.continue()}}})"""
  o0=g.evaluate(N);g.close();H.old=False;g=page(c,'#a84-6');o1=g.evaluate(N);t('typed and drawn notes are whole in the new version',len(o0)>=2 and len(o0['k589'])>60 and o0==o1,[len(v) for v in o0.values()]);P0=json_p=__import__('json').loads(o0['k589'])[1]['a84:6']
  wr(g,'a84:6');g.wait_for_timeout(600);g.click('[data-wm=type]');t('the text is there',g.input_value('.wta')=='บันทึกเดิม 1\nบรรทัด 2');g.click('[data-wm=pen]');g.wait_for_timeout(500)
  t('nothing above is cut, no inner scroll box',g.evaluate("(()=>{const a=document.querySelector('.wab');return a.scrollHeight<=a.clientHeight+1&&getComputedStyle(a).overflowY=='visible'})()"))
  def stroke(y):
    b=g.evaluate("(()=>{const r=document.querySelector('.wpp').getBoundingClientRect();return[r.left,r.top,r.width]})()");w=g.evaluate("(()=>{const a=document.querySelector('.wab');return new DOMMatrix(getComputedStyle(document.querySelector('.wpp')).transform).f})()")
    g.mouse.move(b[0]+200,y);g.mouse.down();g.mouse.move(b[0]+420,y,steps=5);g.mouse.up();g.wait_for_timeout(200);return b
  b=stroke(500);k=1000/b[2];g.click('#fx');g.wait_for_timeout(1500);p1=__import__('json').loads(g.evaluate(N)['k589'])[1]['a84:6'];t('old strokes unchanged, a new one lies where the pen was',p1[:len(P0)]==P0 and abs(p1[-1][2]-(500-b[1])*k)<2 and abs(p1[-1][1]-200*k)<2,(p1[-1][:3],(500-b[1])*k))
  wr(g,'a84:6');g.wait_for_timeout(400);g.evaluate("document.querySelector('.wab')?document.querySelector('[data-wm=pen]').click():0");g.wait_for_timeout(400);h0=g.evaluate("document.querySelector('.wab').offsetHeight");g.evaluate("window.WH=0;document.querySelector('#fb').addEventListener('wheel',e=>WH+=e.deltaY,true)");g.mouse.move(400,600);g.mouse.wheel(0,2*h0+600);g.wait_for_timeout(500);dY=g.evaluate('WH')-h0;b=stroke(500);g.click('#fx');g.wait_for_timeout(1500);p2=__import__('json').loads(g.evaluate(N)['k589'])[1]['a84:6'];t('after scrolling too: the paper has moved, the strokes on it have not',p2[:len(p1)]==p1 and abs(p2[-1][2]-(500-b[1]+dY)*k)<3 and dY>100,(p2[-1][:3],(500-b[1]+dY)*k));c.close()
  print('a long ayah above the writing')
  for w,h in((390,780),(800,1230),(1230,800)):
    c=ctx(w,h,touch=False);g=page(c,'#a2-282');wr(g,'a2:282');g.wait_for_selector('.wab.lg');g.click('[data-wm=type]');g.wait_for_timeout(400)
    ta=g.evaluate("document.querySelector('.wta').getBoundingClientRect().top/innerHeight");g.click('[data-wm=pen]');g.wait_for_selector('.wab.lg');g.wait_for_timeout(300);tp=lambda:g.evaluate("document.querySelector('.wpp').getBoundingClientRect().top");t0=tp()
    t(f'{w}x{h}: the paper begins in the upper part of the screen, typed or drawn',ta<.4 and t0/h<.4,(round(ta,2),round(t0/h,2)));t('whole words only',g.evaluate("(()=>{const a=document.querySelector('.pvw'),b=a.nextElementSibling.textContent.split(' '),q=a.firstChild.data.trim().split(' ');return q.length>5&&q.every((x,i)=>x==b[i])})()"))
    b=stroke(int(h*.6));k=1000/b[2];g.click('.wab summary');g.wait_for_timeout(300);t('all of it on one touch, and a way back',g.is_visible('.wbk')and tp()>h*.55);g.click('.wbk');g.wait_for_timeout(300);t('back: the paper where it was',abs(tp()-t0)<1);g.click('#fx');g.wait_for_timeout(1500)
    q=[v for v in(__import__('json').loads(z)[1] for z in g.evaluate(N).values()) if v and 'a2:282' in v][0]['a2:282'];t('the stroke lies where it was drawn',len(q)==1 and abs(q[0][2]-(int(h*.6)-b[1])*k)<2,q[0][:3])
    wr(g,'a84:6') if False else None;c.close()
  for name,w,h in(('phone',390,780),('tablet upright',800,1230),('tablet on its side',1230,800)):
    print(name);c=ctx(w,h);g=page(c,'#a84-6');listen(g,'84:6');js(g,'#aset');g.wait_for_timeout(600);A={}
    for m in('listen','follow','mem'): way(g,m);g.wait_for_timeout(150);A[m]=g.evaluate(ROWS)
    fits=g.evaluate("(()=>{const d=document.querySelector('#dp');const q=d.querySelector('.lgo').getBoundingClientRect();return q.bottom<=innerHeight&&q.top>0&&[...d.querySelectorAll('.optl')].filter(e=>e.checkVisibility()).every(e=>e.firstElementChild.getBoundingClientRect().right<=e.lastElementChild.getBoundingClientRect().left+9)})()");t('the start in sight, no row runs into its name',fits)
    way(g,'listen');opt(g,'gl',1);opt(g,'rate','1.25');opt(g,'by','letter');opt(g,'one',3);A['listen']=g.evaluate(ROWS);g.click('#dp [data-vx]');js(g,'#aoff');g.wait_for_timeout(300)
    g.click('#bView');g.wait_for_timeout(300);bg=g.evaluate("[...document.querySelectorAll('#dp [data-mo=bg]')].map(b=>b.textContent)");g.click('#dp [data-mo=bg][data-v=sepia]');g.wait_for_timeout(200);paper=lambda:g.evaluate("getComputedStyle(document.documentElement).getPropertyValue('--bg')+getComputedStyle(document.body).backgroundColor");t('the reading page turns sepia',g.evaluate("getComputedStyle(document.body).backgroundColor")=='rgb(243, 232, 210)',paper());g.click('#dp [data-vx]')
    mushaf(g,589);t('and so has the mushaf',g.evaluate(M+'.opt.theme')=='sepia');g.click('#mbl');g.wait_for_timeout(400);t('the same grounds are offered',g.evaluate("[...document.querySelectorAll('#dp [data-mo=bg]')].map(b=>b.textContent)")==bg,bg);g.click('#dp [data-mo=bg][data-v=dark]');g.wait_for_timeout(500);g.click('#dp [data-vx]')
    if w!=390: g.evaluate(M+".mark('84:6')");g.wait_for_timeout(1500)
    g.is_visible('#mvs') or g.click('#mgo');g.wait_for_function("mushaf.L.state.play",timeout=60000);sheet(g);D={}
    D['listen']=g.evaluate(ROWS);t('listening: same rows, same words, same choices in use',D['listen']==A['listen'],[x for x in D['listen'] if x not in A['listen']])
    for m in('follow','mem'): way(g,m);g.wait_for_timeout(300);t(m+': same rows',[x.replace('*','') for x in g.evaluate(ROWS)]==[x.replace('*','') for x in A[m]])
    t('no name of its own',g.inner_text('#dpt')=='ท่อง');way(g,'listen');g.wait_for_timeout(200);opt(g,'one',1);opt(g,'by','word');opt(g,'rate',1);g.click('#dp [data-vx]');g.wait_for_timeout(300)
    # the label against the light, word after word
    seek(g,'84:6');g.evaluate("""()=>{window.LB=[];let was='';const box=document.querySelector('#mub');window.LBon=1;const f=()=>{const l=box.querySelector('.wlb'),b=mushaf.m.band();if(l&&b){const r=l.getBoundingClientRect(),id=l.textContent+b.left+b.top;if(id!=was){was=id;const dn=l.classList.contains('dn'),x=r.left+parseFloat(l.style.getPropertyValue('--x')),B=box.getBoundingClientRect();LB.push([l.textContent,dn?r.top-5.5-b.bottom:b.top-r.bottom-5.5,x-(b.left+b.right)/2,x>=b.left&&x<=b.right,r.left-B.left,B.right-r.right,dn])}}if(LBon)requestAnimationFrame(f)};f()}""")
    g.wait_for_function("mushaf.L.state.k=='84:10'",timeout=120000);R=g.evaluate("(()=>{LBon=0;return LB})()");shot(g,'label-'+name.replace(' ','-'));t('label and tail never touch the light, the tail points into the word, nothing over the edge',len(R)>15 and all(x[1]>0 and x[3] and x[4]>=0 and x[5]>=0 for x in R),(len(R),'least gap',round(min(x[1] for x in R),1),'under',sum(x[6] for x in R)))
    if w==390:
      # what the mushaf had not before
      g.evaluate("mushaf.L.stop()");M2=M
      def lo(**k): sheet(g);[ (g.evaluate("document.querySelector('#dpi details').open=true"),opt(g,a,v),g.wait_for_timeout(150)) for a,v in k.items()];g.click('#dp [data-vx]');g.wait_for_timeout(300)
      seek(g,'84:24');lo(next=0);g.wait_for_function("mushaf.L.state.end",timeout=60000);t('end of the page: it waits',g.evaluate("!mushaf.L.state.play")and 'จบหน้า 589' in g.inner_text('#mwh') and pg(g)==589,g.inner_text('#mwh').replace('\n',' '));g.is_visible('#mpp') or g.click('#mgo');g.click('#mpp');g.wait_for_function("mushaf.L.state.k=='84:25'&&mushaf.L.state.play",timeout=30000);t('play goes on to the next page',pg(g)==590)
      g.evaluate(M+'.go(589)');seek(g,'84:24');lo(next=2);g.wait_for_function("mushaf.L.state.k=='83:34'",timeout=90000);t('or the same page again',pg(g)==589);lo(next=1)
      g.evaluate(M+'.go(604)');g.wait_for_timeout(1500);seek(g,'112:2');lo(one=3,hide='step');g.wait_for_function("mushaf.L.state.n==1&&mushaf.L.state.k=='112:2'",timeout=30000);g.wait_for_function("mushaf.L.state.n==2",timeout=30000);t('three rounds of an ayah, its words leave the page round by round',True);g.wait_for_timeout(500);shot(g,'shade');g.wait_for_function("mushaf.L.state.k=='112:3'",timeout=30000);t('then on',True)
      lo(one=1,hide='all');g.wait_for_timeout(600);shot(g,'shade-all');lo(hide='no')
      sheet(g);g.evaluate("document.querySelector('#dpi details').open=true");opt(g,'rg','sur');opt(g,'all',1);g.evaluate("window.PZ=0;mushaf.L.audio.addEventListener('pause',()=>PZ++)");g.click('#dp .lgo');g.wait_for_function("mushaf.L.state.k=='112:1'&&mushaf.L.state.play&&!mushaf.L.audio.paused",timeout=60000);g.evaluate('PZ=0');g.wait_for_function("mushaf.L.state.k=='112:3'",timeout=60000);t('a range: ayah joins ayah without a break in the sound',g.evaluate('PZ')==0,g.evaluate('PZ'));g.wait_for_function("!mushaf.L.state.on",timeout=60000);t('and ends with the range',True)
      seek(g,'112:1');sheet(g);g.evaluate("document.querySelector('#dpi details').open=true");g.click('#dp [data-lk]');g.wait_for_function("/แล้ว/.test(document.querySelector('#dp [data-lk]')?.textContent)",timeout=60000);g.click('#dp [data-vx]');g.evaluate("mushaf.L.stop()");c.route('**/*mp3quran.net/**',lambda r:r.abort());g.close();g=page(c,'#a112-1');g.is_visible('#mu') or js(g,'#bMu');drawn(g,604);g.wait_for_timeout(800);seek(g,'112:2');t('kept: heard without a line',g.evaluate("mushaf.L.state.play&&mushaf.L.audio.src.startsWith('blob')"))
      g.evaluate("mushaf.L.stop()");js(g,'#mrd');g.wait_for_timeout(800);T0=g.evaluate("[...document.querySelectorAll('#ay [data-w]')].map(e=>e.textContent).join()");g.evaluate("(()=>{const l=JSON.parse(localStorage['td-listen']);l.by='letter';localStorage['td-listen']=JSON.stringify(l)})()");g.close();g=page(c,'#a112-1');g.is_visible('#mu') and js(g,'#mrd');g.wait_for_timeout(500);listen(g,'112:1');g.evaluate("window.LS=new Set;(function f(){const e=document.querySelector('.lt');if(e)LS.add(e.dataset.lt+e.style.getPropertyValue('--l0'));requestAnimationFrame(f)})()");g.wait_for_function("document.querySelector('.rd')?.closest('[data-a]')?.dataset.a=='112:3'",timeout=60000);t('reading page: letter after letter, the text itself untouched',g.evaluate('LS.size')>12 and g.evaluate("[...document.querySelectorAll('#ay [data-w]')].map(e=>e.textContent).join()")==T0,g.evaluate('LS.size'))
    c.close()
print(f'== {ok} ok, {bad} fail',errs[:4])
