"""Round 13, part 3.7: the owner's findings of 1 Jan 2027, one door to memorising, searching the content. python3 t13g.py [OUT]   needs /tmp/old.html = the released index.html"""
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

  size="()=>{const o={};for(const e of document.querySelectorAll('#ay *'))for(const n of e.childNodes)if(n.nodeType==3&&/[\u0e01-\u0e2e]{3}/.test(n.data)&&e.checkVisibility()){const k=e.tagName+'.'+e.className+'<'+e.parentNode.className;o[k]??=parseFloat(getComputedStyle(e).fontSize)}return o}"
  # ---- the Thai text follows the chosen size
  c=ctx(360,740);g=page(c,'#a2-45');js(g,'#bView')
  for k in('tf','vc','rf','pa','gd'):
    if g.get_attribute(f'#dp [data-sl={k}]','aria-checked')=='false': js(g,f'#dp [data-sl={k}]');g.wait_for_timeout(150)
  def ts(i): g.evaluate("i=>document.querySelectorAll('#dp [data-mo=ts]')[i].click()",i);g.wait_for_timeout(300);return g.evaluate(size)
  a,b=ts(0),ts(4);nb=[k for k in a if k in b and b[k]<=a[k]];t('reading page: every Thai text grows with the chosen size',len(a)>5 and not nb,[len(a),nb]);r=[round(b[k]/a[k],2) for k in a if 'full' in k];t('the translation by the full step',r and r[0]>1.45,r);ts(2);js(g,'#dp [data-vx]')
  js(g,'#bMu');drawn(g,7);js(g,'#mmn');g.wait_for_timeout(1200);ms=lambda:g.evaluate("parseFloat(getComputedStyle(document.querySelector('#mf .full')).fontSize)")
  js(g,'#mbl');g.wait_for_timeout(300);ts(0);x=ms();ts(4);t('and in the meanings of the mushaf',ms()/x>1.45,[x,ms()]);ts(2);js(g,'#dp [data-vx]')
  # ---- what belongs to an ayah is in sight, the word's label is quiet
  z=g.evaluate("(()=>{const h=document.querySelector('#mf .la.on .lah'),b=h.querySelector('b');return[b.textContent,getComputedStyle(b).color,[...h.querySelectorAll('button')].every(e=>getComputedStyle(e).opacity=='1'&&getComputedStyle(e.querySelector('svg')).visibility=='visible')]})()");t('number, play, note and share stand at the ayah',z[0].startswith('2:') and z[1]!='rgba(0, 0, 0, 0)' and z[2],z)
  js(g,'#mft0 [data-ms=x]');g.wait_for_timeout(600);k=g.evaluate("mushaf.m.ayahs()[1]");r=g.evaluate("k=>{const r=mushaf.m.wordRect(k,3);return[(r.left+r.right)/2,(r.top+r.bottom)/2]}",k);tap(g,r);g.wait_for_timeout(500)
  z=g.evaluate("(()=>{const p=document.querySelector('#mtip'),b=p.querySelector('.tw'),q=p.getBoundingClientRect(),w=b.getBoundingClientRect(),c=p.querySelector('.tq').getBoundingClientRect();return[getComputedStyle(b).backgroundColor,Math.abs((c.top+c.bottom)/2-(w.top+w.bottom)/2)<2,w.right<=q.right+1]})()");t('a touched word: no green, one line',z[0]=='rgba(0, 0, 0, 0)' and z[1] and z[2],z)
  Q="q=>{const p=document.querySelector(q),B=[...p.querySelectorAll('button')].filter(e=>e.offsetWidth),r=p.getBoundingClientRect(),a=B[0].getBoundingClientRect(),b=B[1].getBoundingClientRect(),n=p.querySelector('p');return[!!n,Math.abs((a.top+a.bottom-b.top-b.bottom)/2)<2,B.every(e=>{const z=e.getBoundingClientRect();return z.left>=r.left-1&&z.right<=r.right+1&&e.scrollWidth<=e.clientWidth+1})&&(!n||n.getBoundingClientRect().right<=r.right+1),r.left>=0&&r.right<=innerWidth]}"
  g2=page(c,'#a18-29');js(g2,'#mrd') if cls(g2,'mu') else 0;g2.wait_for_timeout(700);g2.evaluate("document.querySelector('#a18-29').scrollIntoView()");g2.wait_for_timeout(300);js(g2,"#a18-29 [data-w$=',9']");g2.wait_for_timeout(600);z=g2.evaluate(Q,'#sheet');t('reading page: a word with a stop, long meaning: one line, nothing runs out',all(z),z);shot(g2,'stop-read');js(g2,'#bMu');drawn(g2,297);g2.wait_for_timeout(1000);r=g2.evaluate("()=>{const r=mushaf.m.wordRect('18:29',10);return[(r.left+r.right)/2,(r.top+r.bottom)/2]}");tap(g2,r);g2.wait_for_timeout(500);z=g2.evaluate(Q,'#mtip');t('the same on the mushaf',all(z),z);shot(g2,'stop-mushaf');g2.close()
  # ---- changing over: no empty sheet over the page
  VEIL="()=>{window.VL=0;const f=()=>{const s=document.querySelector('#scroll'),c=getComputedStyle(s),m=document.documentElement.classList;if(m.contains('mu')&&!m.contains('mup')&&c.visibility=='visible'&&+c.opacity>0)VL++;window.RF=requestAnimationFrame(f)};f()}"
  g.evaluate("mushaf.m.clear()");js(g,'#mrd');g.wait_for_timeout(700);g.evaluate(VEIL);js(g,'#bMu');g.wait_for_timeout(700);t('reading > mushaf: no frame with a sheet over the page',g.evaluate('VL')==0,g.evaluate('VL'))
  js(g,'#mrd');g.wait_for_timeout(30);z=g.evaluate("['header','#ap'].map(q=>{const c=getComputedStyle(document.querySelector(q));return c.visibility+c.opacity})");t('mushaf > reading: its bars are there at once',z==['visible1']*2,z);g.wait_for_timeout(500);js(g,'#bMu');g.wait_for_timeout(600)
  # ---- turning the phone
  js(g,'#mmn');g.wait_for_timeout(900);js(g,'#mft0 [data-ms="1"]');g.wait_for_timeout(600);p0=g.evaluate("document.querySelector('#mft0 b').textContent")
  cover="(()=>{const s=document.querySelector('#scroll').getBoundingClientRect(),h=document.querySelector('#mft0 b').textContent,on=document.querySelector('#mf .la.on').getBoundingClientRect();return[Math.round(s.left),Math.round(s.top),Math.round(s.right),Math.round(s.bottom),h,Math.round(on.top-s.top)]})()"
  for n,w,h in(('small',740,360),('wide',915,412)):
    g.set_viewport_size({'width':w,'height':h});g.wait_for_timeout(1500);z=g.evaluate(cover);t(f'on its side ({n}): the meanings beside the page, full height, same ayah',z[0]==0 and z[1]==0 and z[3]==h and z[2]<w*.6 and z[4]==p0 and 0<=z[5]<130,z);shot(g,'side-'+n)
    g.set_viewport_size({'width':360,'height':740});g.wait_for_timeout(1500);z=g.evaluate(cover);t('upright again: a sheet over the bar, nothing under it',z[3]==680 and z[2]==360 and z[4]==p0 and 0<=z[5]<140,z)
  g.set_viewport_size({'width':740,'height':360});g.wait_for_timeout(1000);g.go_back();g.wait_for_timeout(900);t('Back closes them on its side too',not g.evaluate("document.documentElement.classList.contains('mup')||document.documentElement.classList.contains('mul')") and cls(g,'mu'));g.set_viewport_size({'width':360,'height':740});g.wait_for_timeout(1000);t('and they stay closed',not cls(g,'mup'))
  js(g,'#mmn');g.wait_for_timeout(900);js(g,'#mf .la.on [data-mx=mo]');js(g,'#ays [data-do=nt]');g.wait_for_timeout(600);g.keyboard.type('turning');g.set_viewport_size({'width':740,'height':360});g.wait_for_timeout(900);t('typing while the phone is turned: the words stay',g.evaluate("document.querySelector('#fs textarea').value")=='turning');g.keyboard.type(' on');g.wait_for_timeout(300);g.set_viewport_size({'width':360,'height':740});g.wait_for_timeout(600);g.click('#fs [data-wd],#fs .wdn') if g.locator('#fs [data-wd],#fs .wdn').count() else g.go_back();g.wait_for_timeout(900);t('and are kept',g.evaluate("Object.keys(localStorage).some(k=>/^td-n/.test(k)&&localStorage[k].includes('turning on'))"));c.close()
  # ---- one door to memorising; the play button only plays
  c=ctx(360,740);c.add_init_script("if(!localStorage['td-listen'])localStorage['td-listen']=JSON.stringify({m:'follow',one:5,all:1,v:7,next:1,rate:1,gap:'auto',rg:'page'})");g=page(c,'#a78-31')
  listen(g,'78:33');g.wait_for_timeout(500);z=g.evaluate("JSON.parse(localStorage['td-listen'])");t('an old choice of recite-after: play just plays, its rounds are kept for later',(z['one'],z['f1'],z['v'])==(1,5,8) and g.get_attribute('#bEye','aria-pressed')=='false',[z['one'],z['f1']]);js(g,'#aoff')
  js(g,'#bEye');g.wait_for_timeout(300);t('the eye opens one sheet with three ways',g.locator('#dp .ways button').count()==3 and g.inner_text('#dpt')=='ท่อง');shot(g,'tong');js(g,'[data-mo=way][data-v=mem]');js(g,'.lgo[data-lg]');g.wait_for_function("document.querySelector('#ay .rd')",timeout=40000);t('word after word: the eye is lit, its sheet offers the end',g.get_attribute('#bEye','aria-pressed')=='true');js(g,'#bEye');g.wait_for_timeout(300);js(g,'[data-mo=eyx]');g.wait_for_timeout(400);t('ended from there',g.get_attribute('#bEye','aria-pressed')=='false' and not g.is_visible('#p1'))
  js(g,'#bMu');drawn(g,583);js(g,'#mbh');g.wait_for_timeout(300);js(g,'[data-mo=way][data-v=follow]');js(g,'.lgo[data-lg]');g.wait_for_function("mushaf.L.state.it&&mushaf.L.state.play",timeout=40000);g.wait_for_timeout(300);t('the same on the mushaf',g.get_attribute('#mbh','aria-pressed')=='true');js(g,'#mvs');g.wait_for_timeout(300);t('settings of the voice lead to the way in use',g.inner_text('#dpt')=='ท่อง');js(g,'[data-mo=eyx]');g.wait_for_timeout(400);js(g,'#mgo');g.wait_for_function("mushaf.L.state.play",timeout=40000);t('play after it only plays',not g.evaluate("!!mushaf.L.state.it") and g.get_attribute('#mbh','aria-pressed')=='false');c.close()
  # ---- searching
  c=ctx(360,740);c.add_init_script("if(!localStorage['td-n297'])localStorage['td-n297']=JSON.stringify({t:{'a18:29':'อดทนไว้นะ ฉันเอง'},u:1})");g=page(c,'#a18-28')
  def ty(q): g.fill('#skq',q);g.wait_for_timeout(400);g.wait_for_function("!document.querySelector('#skl').textContent.includes('กำลังค้นต่อ')",timeout=40000);g.wait_for_timeout(200);return dict(g.evaluate("[...document.querySelectorAll('#skt button')].map(b=>[b.dataset.ss,+b.querySelector('small').textContent.replace(',','')])"))
  js(g,'#bFind');g.wait_for_timeout(300);t('the magnifier opens its own page, a place to type',g.is_visible('#sk') and g.evaluate("document.activeElement.id")=='skq');n=ty('อดทน');t('found by source, the reader\'s own note too',all(n.get(k,0)>0 for k in('th','tf','rf','pa','gd','me')) and n['']==sum(v for k,v in n.items() if k),n);shot(g,'find')
  tx=lambda k:g.evaluate("async k=>{for(let i=0;i<31;i++){const d=await fetch(`data/q${i}.json`).then(r=>r.json());for(const p in d)for(const a of d[p])if(a.k==k)return a.m}}",k)
  js(g,'#skt [data-ss=tf]');g.wait_for_timeout(200);z=g.evaluate("(()=>{const r=document.querySelector('#skl .skr:nth-child(6)');return[r.querySelector('small').textContent.split(' ').at(-1).split('–')[0],r.querySelector('span').textContent]})()");t('the words shown are the tafsir itself',z[1].removeprefix('… ').removesuffix(' …') in tx(z[0]),z[0])
  g.evaluate("document.querySelector('#skl').scrollTop=500");g.wait_for_timeout(200);js(g,'#skl .skr:nth-child(6)');g.wait_for_timeout(1800);d=g.evaluate("k=>{const h=[...document.querySelectorAll('#ay [data-pn=tf] .pb')].filter(e=>!e.hidden).map(e=>e.getBoundingClientRect().top);return h}",z[0]);t('a touch opens the tafsir of that ayah in sight',any(60<y<600 for y in d),d)
  g.go_back();g.wait_for_timeout(1300);t('Back: the results as they were',g.is_visible('#sk') and abs(g.evaluate("document.querySelector('#skl').scrollTop")-500)<4 and g.evaluate("document.querySelector('#skt .on').dataset.ss")=='tf')
  js(g,'#skt [data-ss=me]');js(g,'#skl .skr');g.wait_for_timeout(1500);t('the own note leads to its ayah',td(g)==297);g.go_back();g.wait_for_timeout(1000)
  n=ty('الصبر');t('Arabic without vowels',n.get('th',0)>=4,n);t('another spelling finds the same',ty('มุหัมมัด')==ty('มุฮัมมัด'));t('nothing found: said plainly','ไม่พบ' in (ty('กขฃคฅ') and g.inner_text('#skl') or g.inner_text('#skl')));js(g,'#skx');g.wait_for_timeout(300);js(g,'#bFind');g.wait_for_timeout(300);js(g,'#skc');g.wait_for_timeout(300);t('the last words are offered','อดทน' in g.inner_text('#skl'))
  js(g,'#skx');g.wait_for_timeout(300);js(g,'#ttl');g.fill('#find','มัรยัม');g.wait_for_timeout(400);t('"go to" finds places, and hands words over',g.locator('#list .sr').count()==1 and g.locator('#list [data-sq]').count()==1);js(g,'#list [data-sq]');g.wait_for_timeout(500);t('with what was typed',g.input_value('#skq')=='มัรยัม');c.close()
  # ---- notes of the released version
  import shutil;prof=tempfile.mkdtemp();arg=dict(executable_path='/usr/bin/google-chrome',viewport={'width':390,'height':780},service_workers='block',args=['--no-sandbox'])
  H.old=True;c=p.chromium.launch_persistent_context(prof,**arg);g=page(c,'#a18-28');g.evaluate("[...document.querySelectorAll('.aya .mo')][0].click()");g.wait_for_timeout(300);g.evaluate("document.querySelector('#ays [data-do=nt]').click()");g.wait_for_timeout(500);g.keyboard.type('จากรุ่นก่อน');g.wait_for_timeout(300);g.go_back();g.wait_for_timeout(1500);g.evaluate("document.querySelector('#bMark').click()");g.wait_for_timeout(1500);keys=g.evaluate("Object.fromEntries(Object.entries(localStorage).filter(([k])=>/^td-([nki]\\d{3}|marks|links|cats)/.test(k)))");c.close()
  H.old=False;c=p.chromium.launch_persistent_context(prof,**arg);g=page(c,'#a18-28');now=g.evaluate("Object.fromEntries(Object.entries(localStorage).filter(([k])=>/^td-([nki]\\d{3}|marks|links|cats)/.test(k)))");t('notes and marks of the released version are all there, unchanged',len(keys)>=2 and keys==now and 'จากรุ่นก่อน' in g.inner_text('#ay'),[list(keys),keys==now,'จากรุ่นก่อน' in g.inner_text('#ay')]);c.close()
  t('no error on the page',not errs,errs[:3])
print(f'{ok} ok, {bad} failed');sys.exit(bad>0)
