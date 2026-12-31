"""The mushaf inside the notebook. python3 m12app.py [OUT]   needs /tmp/old.html = the released index.html (git show origin/main:index.html > /tmp/old.html)"""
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
    for x in('#mft0 [data-ms=x]','#mx'):
      if g.is_visible(x): g.click(x);g.wait_for_timeout(350);return
  M='mushaf.m';drawn=lambda g,n:g.wait_for_function(f'window.mushaf&&{M}.shows({n})&&{M}._.ready.has({n})&&{M}._.shown().length',timeout=60000)
  say=lambda g:g.inner_text('#msay') if g.is_visible('#mpick') else ''
  shot=lambda g,n:OUT and g.screenshot(path=OUT+n+'.png')
  at=lambda g,n,k:g.evaluate(f'([n,k])=>{M}._.boxOf(n,k)',[n,k])
  def tap(g,q): g.touchscreen.tap(*q);g.wait_for_timeout(500)
  sees='()=>{const r=mushaf.m.rect(K),s=document.querySelector("#scroll").getBoundingClientRect(),b=document.querySelector("#mub").parentNode.getBoundingClientRect(),over=r.left<s.right-1&&r.right>s.left+1&&r.bottom>s.top+1&&r.top<s.bottom;return!over&&r.top>=b.top-1}'
  read='()=>{const S=document.querySelector("#scroll"),h=document.querySelector("header").offsetHeight;return[...document.querySelectorAll("#ay .aya")].find(e=>e.getBoundingClientRect().bottom>h+70)?.dataset.a}'
  for name,w,h in(('phone',390,780),('tablet',820,1180),('side',1180,820)):
    print(name);c=ctx(w,h);H.old=True;g=page(c,'#a59-23')
    # notes written by the released version
    g.evaluate("location.hash=''");g.locator('#a59-23 .mo').first.click();g.click('#ays [data-do=nt]');z=g.locator('[data-wm=type]');z.count() and z.click();g.fill('.wta','ที่จดเดิม');g.click('#fx');g.wait_for_timeout(1500);n0=g.evaluate("localStorage['td-n548']")
    t('the released version wrote a note','ที่จดเดิม' in (n0 or ''));H.old=False;g.close();g=page(c)
    t('new version opens where the old one was: reading page',g.evaluate("document.querySelector('#main section.on').id")=='ayah' and g.evaluate(read)=='59:23',g.evaluate(read))
    t('note still there',g.evaluate("localStorage['td-n548']")==n0 and 'ที่จดเดิม' in g.inner_text('#a59-23'))
    g.evaluate("document.querySelector('#scroll').scrollBy(0,-60)");g.wait_for_timeout(500);shot(g,name+'-read');ks=g.evaluate(read);g.click('#bMu');drawn(g,548);g.wait_for_timeout(700)
    t('one tap: the mushaf, same page, same ayah marked',ks in say(g) or ks=='59:'+str(17),(ks,say(g)[:20]));shot(g,name+'-mark')
    shut(g)
    shot(g,name+'-page');r=g.evaluate("()=>{const n=[...document.querySelectorAll('#mnav button')].filter(b=>b.offsetWidth).map(b=>b.getBoundingClientRect());return[Math.min(...n.map(r=>r.left)),Math.max(...n.map(r=>r.right)),n.some((a,i)=>n.some((b,j)=>i<j&&a.left<b.right-1&&b.left<a.right-1))]}");t('the line fits the screen',r[0]>=0 and r[1]<=w and not r[2],r)
    g.click('#mrd');g.wait_for_timeout(900);t('one tap back: reading page, same ayah',g.is_visible('#ay') and g.evaluate(read)==ks,g.evaluate(read))
    g.go_back();g.wait_for_timeout(900);t('Back: the mushaf again',g.is_visible('#mu'));g.go_back();g.wait_for_timeout(900);t('Back: reading again',not g.is_visible('#mu') and g.is_visible('#ay'))
    # the ayah's sheet
    g.click('#bMu');g.wait_for_timeout(800);shut(g);K='59:23'
    tap(g,at(g,548,'59:23:9'));t('a word and its meaning','ٱلۡقُدُّوسُ' in say(g),say(g).replace('\n',' '));g.click('#mall');g.wait_for_timeout(900)
    t('sheet opens, the ayah in sight',g.is_visible('#mft') and g.evaluate(sees.replace('K','"59:23"')));shot(g,name+'-sheet')
    for tb,need in(('th','อัลลอฮ์'),('tf',''),('vc','ราก'),('rf',''),('pa',''),('gd',''),('nt','ที่จดเดิม')):
      g.click(f'#mft [data-mt={tb}]');g.wait_for_timeout(250);x=g.inner_text('#mfb');t(' subject '+tb,len(x.strip())>8 and need in x,x.strip()[:36].replace('\n',' '))
    g.click('#mfb [data-wo]');g.wait_for_timeout(400);z=g.locator('[data-wm=type]');z.count() and z.click();g.fill('.wta','ที่จดเดิม และเพิ่มในมุศฮัฟ');g.go_back();g.wait_for_timeout(1700);t('writing from the mushaf, Back returns to the sheet','เพิ่มในมุศฮัฟ' in g.inner_text('#mfb') and g.is_visible('#mft') and 'เพิ่มในมุศฮัฟ' in g.evaluate("localStorage['td-n548']"));shot(g,name+'-note')
    g.click('#mft [data-mt=pa]');g.click('#mfb .padd');g.wait_for_timeout(200);g.fill('#mfb .pe','อ่านทุกเช้า');g.click('#mfb [data-pq=ok]');g.wait_for_timeout(500);g.click('#mft [data-mt=nt]');t('my own line, tied to this ayah',"อ่านทุกเช้า" in g.inner_text('#mfb'),g.inner_text('#mfb').replace('\n',' ')[:60])
    q=at(g,548,'59:18:3');y=g.evaluate("([x,y])=>!!document.elementFromPoint(x,y)?.closest('#mub')",q)
    if y: tap(g,q);g.wait_for_timeout(600);t('another ayah: the sheet follows','59:18' in say(g) and g.evaluate(sees.replace('K','"59:18"')) and 'เพิ่มในมุศฮัฟ' not in g.inner_text('#mfb'),say(g)[:20])
    g.go_back();g.wait_for_timeout(500);t('Back closes the sheet only',g.is_visible('#mu') and not g.is_visible('#mft'));shut(g)
    # going: the app's own sheet
    g.click('#mwh');g.wait_for_timeout(300);g.fill('#find','2:255');g.keyboard.press('Enter');drawn(g,42);g.wait_for_timeout(1200);t('ไปที่ 2:255: page 42, marked',g.evaluate(M+'.shows(42)') and '2:255' in say(g),say(g)[:20]);shut(g)
    g.go_back();drawn(g,548);g.wait_for_timeout(700);t('Back: page 548',g.evaluate(M+'.shows(548)'))
    g.click('#mwh');g.fill('#find','อดทน');g.wait_for_selector('#list .av',timeout=20000);k=g.get_attribute('#list .av','data-a');g.locator('#list .av').first.click();g.wait_for_function('k=>mushaf.m.rect(k)&&document.querySelector("#msay").innerText.includes(k)',arg=k,timeout=30000);t('a search result: its page, marked',True,k);shut(g)
    g.click('#mwh');g.click('#tabs [data-t=m]');g.click('#list [data-mk]');pg=g.evaluate("JSON.parse(localStorage['td-last'])");g.click('#x');g.evaluate(M+'.go(300)');g.wait_for_timeout(900);g.click('#mwh');g.click(f'#list [data-p="{pg}"]');drawn(g,pg);g.wait_for_timeout(500);t('a bookmark set and opened in the mushaf',g.evaluate(f'{M}.shows({pg})'),pg)
    # a long ayah can be moved under the finger; display
    shut(g);g.click('#mwh');g.fill('#find','2:282');g.keyboard.press('Enter');drawn(g,48);g.wait_for_timeout(1200);g.click('#mall');g.wait_for_timeout(800)
    if w<h: a=g.evaluate(M+".rect('2:282').top");g.mouse.move(150,150);g.mouse.wheel(0,4000);g.wait_for_timeout(500);t('a page-long ayah: its end can be brought into sight',g.evaluate(M+".rect('2:282').bottom")<=g.evaluate("document.querySelector('#scroll').getBoundingClientRect().top"))
    shut(g);g.click('#mbl');g.wait_for_timeout(300);g.click('[data-mo=names][data-v="0"]');g.wait_for_timeout(300);shot(g,name+'-look');g.click('#dpi [data-vw=th][data-v=dark]');g.wait_for_timeout(700);t('one dark setting for both',g.evaluate("mushaf.m.opt.theme+document.documentElement.dataset.theme")=='darkdark');g.go_back();g.wait_for_timeout(400);t('Back closes display',not g.is_visible('#dp'));shot(g,name+'-dark')
    # by hand: two pages on, then reopen
    for _ in range(2): g.click('#mnx');g.wait_for_timeout(1100)
    n=g.evaluate(M+'.page');t('pages turned are kept as the place',g.evaluate("JSON.parse(localStorage['td-place']).t.p")==n,n);g.go_back();g.wait_for_timeout(1200);t('Back undoes one turn',g.evaluate(M+'.page')<n);n=g.evaluate(M+'.page')
    g.close();g=page(c);drawn(g,n);t('next visit: the mushaf, same page, same display',g.is_visible('#mu') and g.evaluate(M+'.opt.names')==0,n)
    t('old notes and new both kept','เพิ่มในมุศฮัฟ' in g.evaluate("localStorage['td-n548']") and 'อ่านทุกเช้า' in g.evaluate("localStorage['td-n548']"))
    H.old=True;g.close();g=page(c);t('the released version still opens this notebook, same page',g.is_visible('#ay') and str(n) in g.inner_text('#ttl') or g.evaluate("JSON.parse(localStorage['td-last'])")==n);H.old=False;c.close()
  print('listening, and one voice at a time');c=ctx(390,780);g=page(c,'#a112-1');g.evaluate("location.hash=''");g.click('#aplay') if g.is_visible('#aplay') else g.locator('#a112-1 .pla').first.click();g.wait_for_timeout(2500);on=g.evaluate("document.querySelector('#p1').hidden");g.evaluate("document.querySelector('#bMu').click()");drawn(g,604);g.wait_for_timeout(800)
  t('the reading voice stops on entering',not on);shut(g);g.click('#mbp')
  try: g.wait_for_function('mushaf.L.state.play&&mushaf.L.audio.currentTime>.3',timeout=30000);t('the mushaf recites',True);shot(g,'listen')
  except Exception: t('the mushaf recites',False)
  g.click('#moff');g.click('#mbh');g.wait_for_timeout(300);g.click('#mnext');t('hiding',g.is_visible('#mleft') and 'เหลือ' in g.inner_text('#mleft'));g.click('#mdone');g.click('#mbp');g.wait_for_timeout(1500);g.evaluate("document.querySelector('#mrd').click()");g.wait_for_timeout(700);t('and stops on leaving',g.evaluate('mushaf.L.audio.paused'));c.close()
  print('from a list page');c=ctx(390,780);g=page(c,'#a59-23');g.locator('#a59-23 .mo').first.click();g.click('#ays [data-do=nt]');z=g.locator('[data-wm=type]');z.count() and z.click();g.fill('.wta','ทดลอง');g.click('#fx');g.wait_for_timeout(1500);g.click('#bMu');drawn(g,548);g.wait_for_timeout(600);shut(g)
  g.click('#mwh');shot(g,'phone-goto');g.click('#tMenu');g.wait_for_timeout(600);t('the menu, from the mushaf',g.is_visible('#td [data-go=hn]'));g.locator('#td [data-go=hn]').click();g.wait_for_selector('#nl [data-j]');g.locator('#nl [data-j="59:23"]').first.click();drawn(g,548);g.wait_for_timeout(900)
  t('my notebook: the ayah opens in the mushaf, marked','59:23' in say(g));shut(g);t('with a way back',g.is_visible('#mbk'));shot(g,'phone-back');g.click('#mbk');g.wait_for_timeout(700);t('back at the list',g.is_visible('#nl'));c.close()
  print('the open book, and a page facing its meanings');c=ctx(1280,800);g=page(c,'#a59-23');g.click('#bMu');drawn(g,548);g.wait_for_timeout(900);shut(g);shot(g,'w-two');t('wide: two pages',g.evaluate(M+'.two'))
  g.click('#mvw');g.wait_for_timeout(1500);t('one tap: one page, every ayah of it opposite',not g.evaluate(M+'.two') and g.evaluate(M+'.page')==548 and g.locator('.la').count()==8,g.locator('.la').count())
  t('neither covers the other',g.evaluate("document.querySelector('#scroll').getBoundingClientRect().right<=document.querySelector('#mub').getBoundingClientRect().left+1"));shot(g,'w-side0')
  tap(g,at(g,548,'59:23:9'));g.wait_for_timeout(700);on="document.querySelector('.la.on')?.dataset.la";inn="(()=>{const r=document.querySelector('.la.on').getBoundingClientRect();return r.top>80&&r.top<innerHeight-120})()";t('a word: its meaning below, its ayah found opposite','ٱلۡقُدُّوسُ' in say(g) and g.evaluate(on)=='59:23' and g.evaluate(inn));shot(g,'w-word')
  g.locator('.la[data-la="59:22"] p').first.click();g.wait_for_timeout(700);t('a meaning tapped: its ayah marked in the mushaf',g.evaluate(on)=='59:22' and g.is_visible('#mnt'));g.click('[data-ms="1"]');g.wait_for_timeout(600);t('next ayah',g.evaluate(on)=='59:23');shot(g,'w-side')
  for tb in('tf','vc','rf','nt','th'): g.click(f'#mft [data-mt={tb}]');g.wait_for_timeout(300);t(' '+tb,len(g.inner_text('#mfb').strip())>8)
  shut(g);g.click('#mnx');g.wait_for_timeout(1500);t('page turned: its own ayat opposite',g.evaluate("document.querySelector('.la').dataset.la")==g.evaluate("(async()=>(await(await fetch('data/meta.json')).json()).first["+str(548)+"])()"));g.close();g=page(c);g.wait_for_timeout(2000);t('the same view at the next visit',g.locator('.la').count()>0 and g.evaluate("JSON.parse(localStorage['td-last'])")==549)
  g.set_viewport_size({'width':800,'height':1280});g.wait_for_timeout(1500);t('turned upright: one page, nothing over it',g.is_visible('#mu') and not g.is_visible('#mft'));g.set_viewport_size({'width':1280,'height':800});g.wait_for_timeout(1500);t('and back',g.is_visible('#mft'))
  g.click('#mbp')
  try: g.wait_for_function("document.querySelector('.la.on')&&mushaf.L.state.play",timeout=30000);t('listening marks the meaning too',True)
  except Exception: t('listening marks the meaning too',False)
  g.click('#moff');g.click('#mvw');g.wait_for_timeout(1500);t('one tap: two pages again, sheet gone',g.evaluate(M+'.two') and not g.is_visible('#mft'));g.evaluate(M+'.go(548)');g.wait_for_timeout(1500);tap(g,at(g,548,'59:23:9'));g.click('#mall');g.wait_for_timeout(700);shot(g,'w-two-sheet');t('open book: the sheet is the other page',g.evaluate(sees.replace('K','"59:23"')));c.close()
  print('the sheet under the finger');c=ctx(390,780);g=page(c,'#a59-23');g.click('#bMu');drawn(g,548);g.wait_for_timeout(1000);g.click('#mall');g.wait_for_timeout(700);sh="document.querySelector('#scroll').offsetHeight";h0=g.evaluate(sh);r=g.evaluate("(()=>{const r=document.querySelector('#mft0 h2').getBoundingClientRect();return[r.left+30,r.top+10]})()")
  def drag(dy):
    r=g.evaluate("(()=>{const r=document.querySelector('#mft0 h2').getBoundingClientRect();return[r.left+30,r.top+10]})()");g.mouse.move(*r);g.mouse.down();[(g.mouse.move(r[0],r[1]+dy*i/12),g.wait_for_timeout(30)) for i in range(1,13)];g.mouse.up();g.wait_for_timeout(500)
  drag(-400);h1=g.evaluate(sh);t('dragged up: taller, the ayah still in sight',h1>h0+60 and g.evaluate(sees.replace('K','"59:23"')),(h0,h1));shot(g,'phone-tall')
  for d,k,n in((1,'59:24',548),(1,'60:1',549),(-1,'59:24',548)): g.click(f'[data-ms="{d}"]');g.wait_for_timeout(2200);t(' step to '+k,k in g.inner_text('#mft0') and g.evaluate(M+'.page')==n and g.evaluate("JSON.parse(localStorage['td-last'])")==n and g.evaluate(sees.replace('K','"'+k+'"')))
  drag(500);t('dragged down: closed, the bar as before',not g.is_visible('#mft') and g.is_visible('#mnav'));tap(g,at(g,548,'59:24:3'));g.click('#mall');g.wait_for_timeout(600);g.go_back();g.wait_for_timeout(600);t('Back closes it, still in the mushaf',g.is_visible('#mu') and not g.is_visible('#mft'));c.close()
  print('no net, first time and later');c=ctx(390,780,sw='allow');g=page(c,'#a59-23');g.reload();g.wait_for_timeout(2500);c.route('**/engine/qvp.js',lambda r:r.abort());g.evaluate("document.querySelector('#bMu').click()");g.wait_for_timeout(1500)
  if g.locator('#mub .no').count(): t('no engine: says so, the reading page is one tap away',g.is_visible('#mrd'));c.unroute('**/engine/qvp.js');g.click('#mub .no button')
  drawn(g,548);g.wait_for_timeout(2500);t('pages kept',g.evaluate("caches.open('tadabbur-mushaf').then(c=>c.keys()).then(k=>k.length)")>=4,g.evaluate("caches.open('tadabbur-mushaf').then(c=>c.keys()).then(k=>k.length)"))
  c.set_offline(True);g.reload();
  try: drawn(g,548);t('offline: the page opened before opens again',True)
  except Exception: t('offline: the page opened before opens again',False)
  c.close()
t('no script errors',not errs,errs[:3]);print(f'== {ok} ok, {bad} fail')
