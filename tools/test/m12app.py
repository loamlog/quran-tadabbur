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
  sees='()=>{const r=mushaf.m.rect(K),s=document.querySelector("#scroll").getBoundingClientRect(),b=document.querySelector("#mub").parentNode.getBoundingClientRect(),over=r.left<s.right-1&&r.right>s.left+1&&r.bottom>s.top+1&&r.top<s.bottom;return!over&&r.top>=b.top-1}'
  read='()=>{const S=document.querySelector("#scroll"),h=document.querySelector("header").offsetHeight;return[...document.querySelectorAll("#ay .aya")].find(e=>e.getBoundingClientRect().bottom>h+70)?.dataset.a}'
  for name,w,h in(('phone',390,780),('tablet',820,1180)):
    print(name);c=ctx(w,h);H.old=True;g=page(c,'#a59-23')
    g.evaluate("location.hash=''");g.locator('#a59-23 .mo').first.click();g.click('#ays [data-do=nt]');z=g.locator('[data-wm=type]');z.count() and z.click();g.fill('.wta','ที่จดเดิม');g.click('#fx');g.wait_for_timeout(1500);n0=g.evaluate("localStorage['td-n548']")
    t('the released version wrote a note','ที่จดเดิม' in (n0 or ''));H.old=False;g.close();g=page(c)
    t('new version: note still there',g.evaluate("localStorage['td-n548']")==n0 and 'ที่จดเดิม' in g.inner_text('#a59-23'))
    ks=g.evaluate(read);g.is_visible('#mu') and g.click('#mrd');g.click('#bMu');drawn(g,548);g.wait_for_timeout(900);t('one tap: the mushaf, same ayah marked',band(g,'59:23'),ks);shot(g,name+'-page')
    r=g.evaluate("()=>{const n=[...document.querySelectorAll('#mnav button')].filter(b=>b.offsetWidth).map(b=>b.getBoundingClientRect());return[Math.min(...n.map(r=>r.left)),Math.max(...n.map(r=>r.right)),n.some((a,i)=>n.some((b,j)=>i<j&&a.left<b.right-1&&b.left<a.right-1)),Math.min(...n.map(r=>Math.min(r.width,r.height)))]}");t('the line fits, nothing overlaps, every target 44 or more',r[0]>=0 and r[1]<=w and not r[2] and r[3]>=43.9,r)
    g.click('#mrd');g.wait_for_timeout(900);t('one tap back: same ayah',g.is_visible('#ay') and g.evaluate(read)==ks,g.evaluate(read));g.go_back();g.wait_for_timeout(700);t('Back: the mushaf',g.is_visible('#mnav'))
    q=at(g,548,'59:23:9');tap(g,q);t('a word: its whole meaning above it','ผู้ทรงบริสุทธิ์' in say(g) and g.evaluate("q=>{const r=mtip.getBoundingClientRect();return r.bottom<=q[1]&&r.left>=0&&r.right<=innerWidth}".replace('mtip','document.getElementById("mtip")'),q),say(g).replace('\n',' '));shot(g,name+'-word');tap(g,q);t('the same word again: gone',not say(g))
    tap(g,num(g,'59:22'));g.wait_for_timeout(900);t('one tap on the number: meanings open at that ayah',on(g)=='59:22' and g.is_visible('#mfh') and g.evaluate(sees.replace('K','"59:22"')),on(g));shot(g,name+'-open')
    x=g.inner_text('.la.on');t('translation and tafsir together, no tabs','อัลลอฮ์' in x and 'ตัฟซีร' in g.inner_text('#mf'));t('every ayah of the page is in the text',g.locator('.la').count()==8)
    tap(g,at(g,548,'59:21:4'));g.wait_for_timeout(600);t('a word of another ayah: the meanings go there',on(g)=='59:21' and bool(say(g)),(on(g),say(g)));g.click('[data-ms="1"]');g.wait_for_timeout(500);g.click('[data-ms="1"]');g.wait_for_timeout(700);t('its note shows without asking',on(g)=='59:23' and 'ที่จดเดิม' in g.inner_text('.la.on'),on(g))
    g.mouse.move(150,h-160);[(g.mouse.wheel(0,-300),g.wait_for_timeout(60)) for _ in range(3)];g.wait_for_timeout(700);k=on(g);t('scrolling the meanings moves the mark in the mushaf',k!='59:23' and band(g,k) and g.evaluate(sees.replace('K','"'+k+'"')),k)
    g.click('#mfw');g.click('[data-mv=vc]');g.click('[data-mv=rf]');g.wait_for_timeout(300);t('more kinds at once','ศัพท์' in g.inner_text('#mfw') and g.locator('.la .vr').count()>5);shot(g,name+'-choose');f0=g.evaluate("parseFloat(getComputedStyle(document.querySelector('.la .full')).fontSize)");g.click('[data-mz="-1"]');g.wait_for_timeout(200);f1=g.evaluate("parseFloat(getComputedStyle(document.querySelector('.la .full')).fontSize)");t('Thai size in place',f1<f0,(f0,f1));g.click('[data-mz="1"]');g.click('[data-mv=vc]');g.click('[data-mv=rf]');g.click('#mfw')
    tap(g,num(g,'59:23')) if g.evaluate("q=>!!document.elementFromPoint(...q)?.closest('#mub')",num(g,'59:23')) else (g.click('[data-ms="1"]'),g.wait_for_timeout(500));g.wait_for_timeout(600)
    if on(g)!='59:23': g.click('.la[data-la="59:23"] .hd b',force=True);g.wait_for_timeout(400)
    g.click('.la.on [data-mx=note]');g.wait_for_timeout(400);z=g.locator('[data-wm=type]');z.count() and z.click();g.fill('.wta','ที่จดเดิม และเพิ่มในมุศฮัฟ');g.go_back();g.wait_for_timeout(1700);t('writing from here, Back returns to the meanings','เพิ่มในมุศฮัฟ' in g.inner_text('#mf') and 'เพิ่มในมุศฮัฟ' in g.evaluate("localStorage['td-n548']"))
    g.click('.la[data-la="59:24"] .hd b') if False else g.evaluate("document.querySelector('.la[data-la=\"59:24\"] .full').click()");g.wait_for_timeout(500);g.click('[data-ms="1"]');g.wait_for_timeout(2600);t('next ayah, over the page',on(g)=='60:1' and td(g)==549,(on(g),td(g)));g.click('[data-ms="-1"]');g.wait_for_timeout(2600);t('and back',on(g)=='59:24' and td(g)==548,(on(g),td(g)))
    finger(g,[60+i*14 for i in range(18)],y=130);t('leaf turned: the meanings of the new page',td(g)==549 and g.evaluate("document.querySelector('.la').dataset.la")=='60:1',td(g));g.go_back();g.wait_for_timeout(1300);t('Back: the page before',td(g)==548)
    shut(g);t('closed: only the page',not g.is_visible('#mfh') and g.is_visible('#mnav'));tap(g,num(g,'59:20'));g.wait_for_timeout(600);g.go_back();g.wait_for_timeout(600);t('Back closes the meanings only',g.is_visible('#mnav') and not g.is_visible('#mfh'))
    # turning
    finger(g,[60+i*8 for i in range(14)],end=False);v=g.evaluate(M+'._.turning');t('the leaf follows the finger',v and .05<v<.6 and g.locator('.mf-f').count()==1,v);shot(g,name+'-turn');g._cdp.send('Input.dispatchTouchEvent',{'type':'touchMove','touchPoints':[{'x':70,'y':300}]});g.wait_for_timeout(200);g._cdp.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]});g.wait_for_timeout(900);t('let go early: it falls back',g.evaluate(M+'.page')==548 and g.locator('.mf-f').count()==0)
    ms=g.evaluate("()=>new Promise(r=>{const a=[];let l=performance.now();mushaf.m.turn(1);const f=n=>{a.push(n-l);l=n;mushaf.m._.turning!=null?requestAnimationFrame(f):r([a.length,a.slice(2).sort((x,y)=>x-y)[a.length*.9|0]])};requestAnimationFrame(f)})");t('turning is steady',ms[0]>12,ms);g.wait_for_timeout(900);t('turned',td(g)==549);[finger(g,[60+i*30 for i in range(7)]) for _ in range(2)];t('two quick turns',td(g)==551,td(g))
    finger(g,[w-60-i*14 for i in range(18)]);t('the other way: page before',td(g)==550,td(g))
    # going
    g.click('#mwh');g.wait_for_timeout(300);g.fill('#find','2:255');g.keyboard.press('Enter');drawn(g,42);g.wait_for_timeout(1000);t('ไปที่ 2:255: marked',band(g,'2:255') and td(g)==42)
    g.click('#mwh');g.fill('#find','อดทน');g.wait_for_selector('#list .av',timeout=20000);k=g.get_attribute('#list .av','data-a');g.locator('#list .av').first.click();g.wait_for_function('k=>mushaf.m.rect(k)',arg=k,timeout=30000);g.wait_for_timeout(500);t('a search result: marked',band(g,k),k)
    g.click('#mwh');g.click('#tabs [data-t=m]');g.click('#list [data-mk]');pg=td(g);g.click('#x');g.evaluate(M+'.go(300)');g.wait_for_timeout(900);g.click('#mwh');g.click(f'#list [data-p="{pg}"]');drawn(g,pg);g.wait_for_timeout(500);t('a bookmark set and opened',td(g)==pg,pg)
    # display
    g.click('#mbl');g.wait_for_timeout(300);g.click('[data-mo=names][data-v="0"]');g.click('#dpi [data-vw=th][data-v=dark]');g.wait_for_timeout(700);t('one dark setting for both',g.evaluate("mushaf.m.opt.theme+document.documentElement.dataset.theme")=='darkdark');g.go_back();g.wait_for_timeout(400);t('Back closes display',not g.is_visible('#dp'));tap(g,num(g,g.evaluate(M+'.ayahs()[1]')));g.wait_for_timeout(700);shot(g,name+'-dark');shut(g)
    # recalling
    g.click('#mbh');g.wait_for_timeout(400);n=lambda:int(g.inner_text('#mleft').split('/')[0]);[tap(g,q) for q in((w/2,h*.75),(w/2,h*.3),(40,h*.5))];t('recalling: a tap anywhere opens the next word',n()==3,n());g.click('#mback');t('one back',n()==2);g.click('#munit');tap(g,(w/2,h*.6));a=n();t('by ayah',a>4,a);shot(g,name+'-hide');g.click('#mback');t('one ayah back',n()<a);g.click('#mflip');t('all open','0' not in g.inner_text('#mleft').split('/')[0] or n()>5);g.click('#mdone');t('done',g.is_visible('#mnav'))
    p0=td(g);g.close();g=page(c);drawn(g,p0);t('next visit: same page',td(g)==p0 and g.is_visible('#mnav'));t('old and new notes kept','เพิ่มในมุศฮัฟ' in g.evaluate("localStorage['td-n548']"))
    H.old=True;g.close();g=page(c);t('the released version still opens this notebook',td(g)==p0);H.old=False;c.close()
  print('wide');c=ctx(1280,800);g=page(c,'#a59-23');g.evaluate("history.replaceState(history.state,'',location.pathname)");g.click('#bMu');drawn(g,548);g.wait_for_timeout(900);t('the open book',g.evaluate(M+'.two'));shot(g,'w-two')
  finger(g,[150+i*30 for i in range(14)],end=False);shot(g,'w-turn');g._cdp.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]});g.wait_for_timeout(1300);t('its leaf turned',g.evaluate(M+'.page')==549);g.click('#mpv');g.wait_for_timeout(1600);t('and back',g.evaluate(M+'.shows(548)'))
  tap(g,num(g,'59:23'));g.wait_for_timeout(1800);t('an ayah number: one page facing its meanings, at that ayah',not g.evaluate(M+'.two') and on(g)=='59:23' and g.evaluate("(()=>{const r=document.querySelector('.la.on').getBoundingClientRect();return r.top>20&&r.top<200})()"),on(g));t('neither covers the other',g.evaluate("document.querySelector('#scroll').getBoundingClientRect().right<=document.querySelector('#mub').getBoundingClientRect().left+1"));tap(g,at(g,548,'59:22:5'));t('a word',on(g)=='59:22' and bool(say(g)));shot(g,'w-side')
  finger(g,[800+i*14 for i in range(18)]);t('page turned: its own ayat',td(g)==549 and g.evaluate("document.querySelector('.la').dataset.la")=='60:1');g.close();g=page(c);g.wait_for_timeout(2000);t('the same at the next visit',g.locator('.la').count()>0 and td(g)==549)
  g.set_viewport_size({'width':800,'height':1280});g.wait_for_timeout(1500);t('turned upright: one page',g.is_visible('#mnav') and not g.is_visible('#mfh'));g.set_viewport_size({'width':1280,'height':800});g.wait_for_timeout(1500);t('and back',g.is_visible('#mfh'));g.click('#mmn');g.wait_for_timeout(1500);t('one tap: the open book again',g.evaluate(M+'.two') and not g.is_visible('#mfh'));c.close()
  print('listening beside the meanings');c=ctx(390,780);g=page(c,'#a112-1');g.evaluate("history.replaceState(history.state,'',location.pathname)");g.click('#bMu');drawn(g,604);g.wait_for_timeout(900);tap(g,num(g,'112:1'));g.wait_for_timeout(700);g.click('#mgo');playing=lambda:g.wait_for_function('mushaf.L.state.play&&mushaf.L.audio.currentTime>.2',timeout=40000)
  try: playing()
  except Exception: pass
  t('it recites, from the basmalah',g.evaluate('mushaf.L.state.play&&mushaf.L.audio.currentTime<6&&mushaf.L.state.bas'),g.evaluate('mushaf.L.state'));t('the meanings stay, the panel came up',g.is_visible('#mfh') and g.evaluate("!document.querySelector('#mpl').classList.contains('off')"));g.wait_for_timeout(400);shot(g,'phone-listen');g.wait_for_timeout(4600);t('the panel went back by itself',g.evaluate("document.querySelector('#mpl').classList.contains('off')"));shot(g,'phone-listen2')
  g.evaluate("fetch('https://api.mp3quran.net/v4/recitations/ibrahim-akhdar/r1/surahs/112/word-timings').then(r=>r.json()).then(d=>mushaf.L.audio.currentTime=d.data.words.find(w=>w[0]==3)[2]/1000)");g.wait_for_timeout(1500);t('the meanings follow the voice',on(g)=='112:3',on(g));t('the word recited is in sight',g.evaluate("(()=>{const r=mushaf.m.spot('now'),s=document.querySelector('#scroll').getBoundingClientRect();return r&&r.top>=0&&r.bottom<=s.top+4})()"))
  g.evaluate("mushaf.L.audio.currentTime=mushaf.L.audio.duration-.6");g.wait_for_function("mushaf.L.state.k.startsWith('113')&&mushaf.L.state.play&&mushaf.L.audio.currentTime>.2",timeout=40000);t('on to the next surah, with its basmalah',g.evaluate('mushaf.L.state.bas'));g.wait_for_timeout(500);t('the meanings too',on(g)=='113:1',on(g))
  g.click('#mgo');g.wait_for_timeout(300);t('its button opens the panel',g.evaluate("!document.querySelector('#mpl').classList.contains('off')"));g.click('#mn1');g.wait_for_timeout(900);t('next ayah',g.evaluate('mushaf.L.state.k')=='113:2');g.evaluate("(()=>{const r=document.querySelector('#mps');r.value=4;r.dispatchEvent(new Event('input'));r.dispatchEvent(new Event('change'))})()");g.wait_for_timeout(900);t('the slider goes to an ayah',g.evaluate('mushaf.L.state.k')=='113:4');g.click('#mrep');g.wait_for_timeout(200);t('repeat this ayah',g.evaluate('mushaf.L.state.rep')=='ayah');g.click('#mpp');g.wait_for_timeout(300);t('pause',g.evaluate('mushaf.L.audio.paused'));g.click('#moff');g.wait_for_timeout(300);t('stopped, the meanings still there',g.is_visible('#mfh') and not g.evaluate('mushaf.L.state.on'))
  shut(g);tap(g,at(g,604,'112:4:2'));g.click('#mtip [data-t=say]');g.wait_for_timeout(2500);t('from a word',g.evaluate('mushaf.L.state.k')=='112:4');g.evaluate("mushaf.L.stop()");g.evaluate("mushaf.m.go(603);mushaf.L.start(111,5,4)");g.wait_for_function("mushaf.m.page==604&&mushaf.L.state.k.startsWith('112')",timeout=40000);g.wait_for_timeout(1200);t('the leaf turns with the voice into the next surah',td(g)==604,td(g));g.evaluate("document.querySelector('#mrd').click()");g.wait_for_timeout(600);t('stops on leaving',g.evaluate('mushaf.L.audio.paused'));c.close()
  print('from a list page');c=ctx(390,780);g=page(c,'#a59-23');g.locator('#a59-23 .mo').first.click();g.click('#ays [data-do=nt]');z=g.locator('[data-wm=type]');z.count() and z.click();g.fill('.wta','ทดลอง');g.click('#fx');g.wait_for_timeout(1500);g.click('#bMu');drawn(g,548);g.wait_for_timeout(600);g.click('#mwh');g.click('#tMenu');g.wait_for_timeout(600);g.locator('#td [data-go=hn]').click();g.wait_for_selector('#nl [data-j]');g.locator('#nl [data-j="59:23"]').first.click();drawn(g,548);g.wait_for_timeout(1000)
  t('my notebook: the ayah marked in the mushaf',band(g,'59:23'));t('with a way back',g.is_visible('#mbk'));g.click('#mbk');g.wait_for_timeout(700);t('back at the list',g.is_visible('#nl'));c.close()
  print('no net, first time and later');c=ctx(390,780,sw='allow');g=page(c,'#a59-23');g.reload();g.wait_for_timeout(2500);c.route('**/engine/qvp.js',lambda r:r.abort());g.evaluate("document.querySelector('#bMu').click()");g.wait_for_timeout(1500)
  if g.locator('#mub .no').count(): t('no engine: says so, the reading page is one tap away',g.is_visible('#mrd'));c.unroute('**/engine/qvp.js');g.click('#mub .no button')
  drawn(g,548);g.wait_for_timeout(2500);t('pages kept',g.evaluate("caches.open('tadabbur-mushaf').then(c=>c.keys()).then(k=>k.length)")>=4,g.evaluate("caches.open('tadabbur-mushaf').then(c=>c.keys()).then(k=>k.length)"))
  c.set_offline(True);g.reload();
  try: drawn(g,548);t('offline: the page opened before opens again',True)
  except Exception: t('offline: the page opened before opens again',False)
  c.close()
t('no script errors',not errs,errs[:3]);print(f'== {ok} ok, {bad} fail')
