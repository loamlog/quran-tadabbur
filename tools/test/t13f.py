"""Round 13, part 4 (items 32-44): the voice goes on from one reader to the other, the eye beside the voice, one sheet of the display, parts, drawn tajweed. python3 t13f.py [OUT]"""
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
  # ---- the voice
  c=ctx(390,780);c.add_init_script(SPY);g=page(c,'#a78-31');listen(g,'78:33');g.wait_for_timeout(1500);log(g)
  js(g,'#bMu');g.wait_for_function("window.mushaf?.L.state.on&&!mushaf.L.taking&&!AUS.find(a=>a.muted)",timeout=60000);g.wait_for_timeout(1500);L=log(g);q=steady(L);t('reading > mushaf (first opening): never silent, one voice, no word twice',q[0]<250 and q[1]==1 and q[2]==0,q)
  t('the mushaf follows the same ayah or the next',g.evaluate("mushaf.L.state.k")>='78:33' and g.evaluate('mushafLit()')!='',g.evaluate('[mushaf.L.state.k,mushafLit()]'))
  t('nothing of the reading page over it',g.evaluate("[...document.querySelectorAll('header,#ap')].every(e=>{const s=getComputedStyle(e);return s.visibility=='hidden'&&s.opacity=='0'})"))
  js(g,'#mrd');g.wait_for_function("document.querySelector('#ay .rd')&&!mushaf.L.state.on",timeout=30000);g.wait_for_timeout(1500);L=log(g);q=steady(L);t('mushaf > reading: never silent, one voice, no word twice',q[0]<250 and q[1]==1 and q[2]==0,q)
  t('its word is in sight',g.evaluate("(()=>{const r=document.querySelector('#ay .rd').getBoundingClientRect();return r.top>60&&r.bottom<innerHeight-60})()"));shot(g,'voice')
  js(g,'#bMu');g.wait_for_function("mushaf.L.state.on&&!mushaf.L.taking",timeout=30000);g.wait_for_timeout(1200);L=log(g);q=steady(L);t('and back again',q[0]<250 and q[1]==1 and q[2]==0,q)
  js(g,'#mgo');js(g,'#mpp');g.wait_for_timeout(400);k=g.evaluate("(h=>h.k+':'+h.w)(mushaf.L.here)");js(g,'#mrd');g.wait_for_function("document.querySelector('#ay .rd')",timeout=20000);g.wait_for_timeout(500);log(g);g.wait_for_timeout(300);L=log(g)
  t('paused stays paused, at the same word',L[-1][1]==0 and L[-1][2]==k and g.is_visible('#p1') and 'ฟังต่อ' not in g.inner_text('#p1'),[k,L[-1]])
  js(g,'#aoff');js(g,'#bMu');g.wait_for_timeout(900);js(g,'#mrd');g.wait_for_timeout(700);t('nothing sounding: no player comes up by itself',not g.is_visible('#p1'))
  # recite after me keeps its step
  g.evaluate("(()=>{})()");js(g,'#bView');js(g,'[data-vx]');listen(g,'78:33');js(g,'#bEye');g.wait_for_timeout(300);js(g,'[data-mo=way][data-v=follow]');js(g,'[data-lo=rg][data-v=part]');js(g,'[data-lo=f1][data-v="3"]');js(g,'[data-lg]');g.wait_for_function("document.querySelector('#ay .rd')",timeout=30000);g.wait_for_timeout(500);a=g.inner_text('#albl');js(g,'#bMu');g.wait_for_function("mushaf.L.state.on&&!mushaf.L.taking",timeout=30000);b=g.evaluate("[mushaf.L.state.k,mushaf.L.state.it?.length,mushaf.L.state.x]");t('recite after me goes along with its steps',b[1]>6 and b[0] in a,[a,b]);js(g,'#mrd');g.wait_for_function("document.querySelector('#ay .rd')||document.querySelector('#albl.say')",timeout=30000);t('and comes back with them','รอบ' in g.inner_text('#albl') or 'ตาคุณ' in g.inner_text('#albl'),g.inner_text('#albl'));js(g,'#aoff');c.close()
  # ---- the eye and the voice at once
  c=ctx(390,780);c.add_init_script(SPY);g=page(c,'#a78-31');js(g,'#bEye');g.wait_for_timeout(300);js(g,'[data-mo=eyo]');g.wait_for_timeout(400);n=hid(g);t('reading page: the eye hides every word, meanings and bar stay',n>90 and g.locator('#ay .full').first.is_visible() and g.is_visible('#mhp'),n)
  T0=g.evaluate("[...document.querySelectorAll('#ay [data-w]')].map(e=>e.textContent).join()");g.wait_for_timeout(4600);t('its line goes by itself, the eye stays lit',not g.is_visible('#mhp') and g.get_attribute('#bEye','aria-pressed')=='true')
  P3=g.evaluate("[...document.querySelectorAll('#ay .aya')].map(d=>[d.dataset.a,d.dataset.tn])");parts=sorted(set(x[1] for x in P3),key=[x[1] for x in P3].index);k=[x[0] for x in P3 if x[1]==parts[1]][1]
  g.evaluate("k=>document.querySelector('#a'+k.replace(':','-')+' [data-w]').click()",k);g.wait_for_timeout(200);f=g.evaluate("(()=>{const e=[...document.querySelectorAll('#ay [data-w]')].find(e=>!e.matches('.hd'));return e.closest('.aya').dataset})()");t('a touch in the second part opens the first word of that part',f['tn']==parts[1] and hid(g)==n-1,[k,f]);f0=f['a']
  g.evaluate("k=>document.querySelector('#a'+k.replace(':','-')).scrollIntoView({block:'center'})",f0);g.wait_for_timeout(700);g.evaluate("k=>document.querySelector('#a'+k.replace(':','-')+' [data-w]').click()",f0);g.wait_for_timeout(300);t('a word in sight shows its meaning, nothing else opens',g.is_visible('#sheet') and hid(g)==n-1)
  js(g,'#mback');t('one step back',hid(g)==n)
  listen(g,'78:33');g.wait_for_timeout(3000);h1=hid(g);t('the voice opens what it has read, the eye stays',h1<n and g.get_attribute('#bEye','aria-pressed')=='true',h1);shot(g,'eye')
  js(g,'#bMu');g.wait_for_function("window.mushaf?.L.state.on&&!mushaf.L.taking",timeout=60000);g.wait_for_timeout(800);e=g.evaluate("[mushaf.m.hiding,mushaf.m.covered.length,document.querySelector('#mbh').getAttribute('aria-pressed')]");t('the mushaf goes on with the same words hidden',e[0] and h1-12<e[1]<=h1 and e[2]=='true',e)
  t('every button of the line is still there',all(g.is_visible('#'+i) for i in['mwh','mmn','mbh','mgo','mbl','mrd']) and not g.is_visible('#mfd'))
  js(g,'#mwh');g.wait_for_timeout(300);js(g,'#tmk');t('on a phone: search and bookmark in the sheet of the name, the mark beside the page number',g.is_visible('#find') and g.get_attribute('#tmk','aria-pressed')=='true' and g.locator('#mwh small svg').count()==1 and g.locator('#mub button').count()==0);shot(g,'goto');js(g,'#tmk');js(g,'#x');g.wait_for_timeout(300);shot(g,'bar')
  js(g,'#mmn');g.wait_for_timeout(1000);t('meanings open while hiding',g.evaluate("document.documentElement.classList.contains('mup')&&mushaf.m.hiding"));js(g,'#mft0 [data-ms=x]');g.wait_for_timeout(500)
  js(g,'#mgo');t('one line at a time',g.is_visible('#mpl') and not g.is_visible('#mhp'));js(g,'#mbh');g.wait_for_timeout(300);t('the other takes its place',g.is_visible('#mhp') and not g.is_visible('#mpl'));x=g.evaluate("['mpt','mp1','mpp','mn1','mrep','mvs','moff'].map(i=>document.getElementById(i).offsetLeft)");t('voice: the number on the left, repeat and settings on the right',x==sorted(x),x)
  js(g,'#mrd');g.wait_for_timeout(1500);t('back on the reading page, still hiding',0<hid(g)<=e[1] and g.get_attribute('#bEye','aria-pressed')=='true',hid(g));js(g,'#mdone');t('off: every word is back, the text untouched',hid(g)==0 and g.evaluate("[...document.querySelectorAll('#ay [data-w]')].map(e=>e.textContent).join()")==T0)
  # some words by chance: the same on both
  g.evaluate("document.querySelector('#aoff').click()");js(g,'#bEye');g.wait_for_timeout(300);js(g,'[data-mo=eyo]');js(g,'#mhs');g.wait_for_timeout(300);opt(g,'hm','rnd');opt(g,'lv','2');js(g,'[data-vx]');a=g.evaluate("[...document.querySelectorAll('#ay .hd')].map(e=>e.closest('.aya').dataset.a+':'+([...e.closest('.aya').querySelectorAll('[data-w]')].indexOf(e)+1)).sort()");js(g,'#bMu');g.wait_for_timeout(1500);b=sorted(g.evaluate("mushaf.m.covered"));t('by chance: both readers hide the very same words',a==b and len(a)>20,[len(a),len(b)]);js(g,'#mdone');c.close()
  # ---- one sheet
  c=ctx(390,780);g=page(c,'#a78-31');js(g,'#bView');a=rows(g);js(g,'[data-vx]');js(g,'#bMu');drawn(g,583);js(g,'#mbl');b=rows(g);t('the display sheet has the same lines in both',[x for x in a if x not in('ตัวอาหรับ','อ่าน','ฝึกแปลทีละคำ')]==[x for x in b if x!='ขอบหน้า'],[a,b])
  opt(g,'tajweed','1');g.wait_for_function("mushaf.m.opt.tajweed",timeout=30000);opt(g,'tint','2');js(g,'[data-vx]');js(g,'#mrd');g.wait_for_function("document.querySelectorAll('#ay .ik').length>90",timeout=30000)
  z=g.evaluate("(()=>{const W=[...document.querySelectorAll('#ay [data-w]')];return[W.every(e=>e.querySelector('.tx0')&&e.querySelectorAll('svg path').length),new Set([...document.querySelectorAll('#ay [data-g]')].map(e=>e.dataset.g)).size]})()");t('what is chosen on one is on the other: every word drawn in its colours',z[0] and z[1]>5,z)
  q=g.evaluate("(()=>{const A=[...document.querySelectorAll('#ay .aya')],s=document.querySelector('#scroll').getBoundingClientRect();return A.every(d=>{const r=d.getBoundingClientRect();return d.dataset.tn!=null&&r.left<=s.left+1&&r.right>=s.left+389})})()");t('the ground of a part reaches both edges, line to line',q);shot(g,'colours')
  g.evaluate("document.querySelector('#ay [data-g]').dispatchEvent(new MouseEvent('click',{bubbles:true}))");g.wait_for_timeout(300);t('a coloured letter names its rule',g.locator('#sheet small b').count()==1,g.inner_text('#sheet'))
  s1=g.evaluate("getComputedStyle(document.querySelector('#sheet')).backgroundColor");js(g,'#bMu');g.wait_for_timeout(1000);tap(g,at(g,583,'78:33:1'));s2=g.evaluate("getComputedStyle(document.querySelector('#mtip')).backgroundColor");rgb=lambda q:[float(x) for x in __import__('re').findall(r'[\d.]+',q)];t('the sign of a word has one colour in both',max(abs(a-b) for a,b in zip(rgb(s1),rgb(s2)))<.01,[s1,s2])
  g.close();g=page(c,'#a78-31');g.is_visible('#mu') or js(g,'#bMu');drawn(g,583);g.wait_for_timeout(900);t('parts are coloured as soon as the mushaf opens',g.evaluate('mushaf.m._.front()[0].p.tg?.length')>5);js(g,'#mrd');g.wait_for_timeout(600);js(g,'#bView');opt(g,'tajweed','0');js(g,'[data-vx]');g.wait_for_timeout(500);t('off: plain text again',g.locator('#ay .ik').count()==0 and g.locator('#ay .tx0').count()==0)
  # ---- parts to choose
  listen(g,'78:33');js(g,'#aset');g.wait_for_timeout(400);js(g,'[data-lo=rg][data-v=part]');g.wait_for_timeout(300);B=g.evaluate("[...document.querySelectorAll('[data-pt]')].map(b=>[b.innerText.split(String.fromCharCode(10)).join(' '),b.getAttribute('aria-checked')])");t('the parts of the page are listed, one is ticked',len(B)>1 and sum(x[1]=='true' for x in B)==1,B);shot(g,'parts')
  i=next(i for i,x in enumerate(B) if x[1]=='false');g.evaluate("i=>document.querySelectorAll('[data-pt]')[i].click()",i);t('a second tick joins it',g.evaluate("document.querySelectorAll('[data-pt][aria-checked=true]').length")==2,g.inner_text('.lgo'));js(g,'[data-vx]');js(g,'#aoff')
  z=g.evaluate("(()=>{const f=e=>parseFloat(getComputedStyle(e).fontSize);const b=document.querySelector('.padd,.pbtn,.im');return b?f(b):0})()");t('small invitations are smaller than the text',z<16,z);c.close()
  # ---- bigger screens
  for w,h in((820,1180),(1180,820)):
    c=ctx(w,h);g=page(c,'#a78-31');js(g,'#bMu');g.wait_for_function("window.mushaf&&mushaf.m._.shown().length",timeout=60000);g.wait_for_timeout(900);t(f'{w}x{h}: magnifier and bookmark in the line',g.is_visible('#mfd'));js(g,'#mbm');t('the bookmark is one for both',g.get_attribute('#mbm','aria-pressed')=='true' and g.evaluate("document.querySelector('#bMark').getAttribute('aria-pressed')")=='true');shot(g,f'mu{w}');c.close()
print(f'== {ok} ok, {bad} fail',errs[:4])
