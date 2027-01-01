"""Round 13, part 3: memorising forward, the sheet of the voice, some words hidden, one part of a page. python3 t13c.py [OUT]   needs /tmp/old.html = the released index.html (git show origin/main:index.html > /tmp/old.html)"""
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
  # the steps, from the real data
  c=ctx(390,780);c.add_init_script("window.__p=1");g=page(c,'#a59-22')
  src=g.evaluate("[...document.scripts].map(s=>s.textContent).join('')");a=src.index('/* ---- memorising goes forward only');b=src.index('async function stepsOf');core=src[a:b]
  R3=g.evaluate("""async core=>{const M=await fetch('data/meta.json').then(r=>r.json()),q={};for(let i=0;i<31;i++)Object.assign(q,await fetch(`data/q${i}.json`).then(r=>r.json()));const wc={};for(const p in q)for(const a of q[p])wc[a.k]=a.w.length;const ord=k=>{const[s,v]=k.split(':').map(Number);return s*1000+v};
    const F=new Function('M','ord','LO',core+';return{memSteps,phrases,partOf,partIx,loadWQ,loadRK}')(M,ord,{});await F.loadWQ();await F.loadRK();const O={pre:0,r1:1,r2:1,r3:1,unit:'word',gap:0},W=k=>wc[k],len=z=>z.a==null?wc[z.k]:z.b-z.a+1,cost=k=>F.memSteps([k],W,O).reduce((s,z)=>s+len(z),0);
    let bad=[],n=0,big=0,cover=0,un=0;for(const k in wc){n++;const u=F.phrases(k,wc[k]);if(u[0][0]!=0||u.at(-1)[1]!=wc[k]-1||u.some(([a,b],i)=>a>b||i&&(a>u[i-1][1]+1||b<=u[i-1][1])))bad.push(k);const I=F.memSteps([k],W,O);const w=new Set;let hi=-1;for(const z of I)if(z.a!=null&&z.a==z.b){if(z.a<hi)un++;hi=z.a;w.add(z.a)}if(I.at(-1).a!=null&&wc[k]>1)cover++;if(wc[k]>1&&w.size!=wc[k])cover++;big=Math.max(big,cost(k))}
    const old=k=>{const n=wc[k];let s=0;for(let i=0;i<n;i++)s+=1+(i?(i>1?2:0)+i+1:0);return s};
    const K=['2:1','2:2','2:3','2:4','2:5'],I=F.memSteps(K,W,{...O,pre:1}),lb=I.map(z=>z.lb.replace(/ \\d+\\/\\d+$/,''));
    return{bad,n,un,cover,cost:Object.fromEntries(['2:282','3:154','2:255','59:23'].map(k=>[k,old(k),cost(k)]).map(([k,a,b])=>[k,[a,b]])),pair:lb.filter(x=>/คู่|รอยต่อ|ท่อน/.test(x)),back:I.filter(z=>z.k=='2:1').length,part:F.partOf('2:3'),ru:F.partOf('2:3','r'),held:F.phrases('5:116',wc['5:116']).length}}""",core)
  t('every ayah: phrases cover it, in order',not R3['bad'] and R3['n']==6236,R3['bad'][:5]);t('words are taken forward only, each once, ending with the whole ayah',R3['un']==0 and R3['cover']==0,(R3['un'],R3['cover']));t('far less to hear than before',all(b<a*.75 for a,b in R3['cost'].values()),R3['cost']);t('joined to the ayah before, not to the first each time',any('2:1–2' in x for x in R3['pair']) and any('2:4–5' in x for x in R3['pair']),R3['pair']);t('5:116 is not cut',R3['held']==1);print('   ',R3['part'],R3['ru'])
  c.close()
  for name,w,h in(('phone',390,780),('tablet',820,1180)):
    print(name);c=ctx(w,h);g=page(c,'#a59-23')
    # the sheet in the reading page
    g.evaluate("[...document.querySelectorAll('.pla')].find(b=>b.dataset.from=='59:22').click()");g.wait_for_timeout(1200);js(g,'#aset');g.wait_for_timeout(700);fit=lambda q:g.evaluate("q=>{const d=document.querySelector(q);return[d.scrollHeight-d.clientHeight,d.querySelectorAll('.optl').length]}",q)
    A={}
    for m in('listen','follow','mem'):
      if m=='follow': g.click('#dp [data-vx]');js(g,'#bEye');g.wait_for_timeout(500)
      if m!='listen': g.click(f'#dp [data-mo=way][data-v={m}]');g.wait_for_timeout(250);A[m]=(g.evaluate("(()=>{const d=document.querySelector('#dp');const q=d.querySelector('.lgo').getBoundingClientRect();return[q.bottom<=innerHeight&&q.top>0,[...d.querySelectorAll('.optl')].filter(e=>e.checkVisibility()).length,[...d.querySelectorAll('.optl')].filter(e=>e.checkVisibility()).every(e=>{const a=e.firstElementChild.getBoundingClientRect(),b=e.lastElementChild.getBoundingClientRect();return a.right<=b.left+9&&b.right<=innerWidth})]})()"));shot(g,f'lp-{m}-{name}')
    t('each way: the start in sight, few rows',all(v[0] and v[1]<=5 and v[2] for v in A.values()),A)
    g.click('#dp summary');g.wait_for_timeout(250);shot(g,'lp-more-'+name);t('finer choices fit too',g.evaluate("[...document.querySelectorAll('#dp .optl')].every(e=>{const a=e.firstElementChild.getBoundingClientRect(),b=e.lastElementChild.getBoundingClientRect();return a.right<=b.left+9&&b.right<=innerWidth})"));g.click('#dp summary')
    g.click('#dp [data-lo=rg][data-v=part]');g.wait_for_timeout(200);x=g.inner_text('#dp .lgo');t('a part of the page is chosen by one touch','59:' in x or 'อายะฮ์' in x,x.replace('\n',' '));g.click('#dp [data-lo=rg][data-v=own]');t('own range',g.locator('#dp select').count()==4);g.click('#dp [data-lo=rg][data-v=part]')
    g.evaluate("1");g.click('#dp [data-lo=r1][data-v="3"]');g.click('#dp .lgo');g.wait_for_timeout(2500);x=g.inner_text('#albl');t('memorising begins',('อ่านให้คล่อง' in x or 'ตาคุณอ่าน' in x),x.replace('\n',' '));g.click('#anext');g.wait_for_timeout(1800);x=g.inner_text('#albl');t('one touch: the next step, not the next round','คำที่ 1' in x or 'วรรค' in x,x.replace('\n',' '));g.click('#anext');g.click('#anext');g.wait_for_timeout(1500);y=g.inner_text('#albl');g.click('#aprev');g.wait_for_timeout(1500);t('and back',g.inner_text('#albl')!=y,(y.replace('\n',' '),g.inner_text('#albl').replace('\n',' ')));g.click('#aoff')
    # the mushaf: the same sheet, same steps
    js(g,'#bMu');drawn(g,548);g.wait_for_timeout(900);seek(g,'59:22');g.is_visible('#mvs') or g.click('#mgo');g.wait_for_timeout(300);js(g,'#mbh');g.wait_for_timeout(600);t('same three ways on the mushaf',g.locator('#dp .ways button').count()==3);t('memorising is still chosen',g.evaluate("document.querySelector('#dp .ways [aria-checked=true]').dataset.v")=='mem');shot(g,'mu-mem-'+name)
    g.click('#dp [data-mo=way][data-v=follow]');g.click('#dp [data-lo=rg][data-v=part]');g.click('#dp [data-lo=f1][data-v="1"]');shot(g,'mu-follow-'+name);g.click('#dp .lgo');g.wait_for_function("mushaf.L.state.say",timeout=60000);t('recite after: silence for the reader','ตาคุณอ่าน' in g.inner_text('#mwh') and g.evaluate("mushaf.L.audio.paused&&mushaf.L.state.play"),g.inner_text('#mwh').replace('\n',' '));shot(g,'mu-say-'+name);k=st(g);g.wait_for_function("k=>mushaf.L.state.k!=k&&!mushaf.L.audio.paused",arg=k,timeout=60000);t('then the next ayah by itself',True,(k,st(g)))
    g.is_visible('#mvs') or g.click('#mgo');g.wait_for_timeout(300);g.click('#mvs');g.wait_for_timeout(300);g.click('#dp [data-mo=way][data-v=mem]');g.click('#dp .lgo');g.wait_for_timeout(1500);ps=[]
    g.is_visible('#mn1') or g.click('#mgo');g.click('#mn1');g.wait_for_timeout(2200);z=g.evaluate("(()=>{const s=mushaf.L.state,i=s.it[s.x];return[i.lb,i.b,i.d,s.seg,mushaf.L.audio.currentTime*1000]})()");t('memorise: one word is heard, and only it',z[1]==z[2]==1 and z[3][1]-z[3][0]<2500,z)
    g.wait_for_function("mushaf.L.state.say",timeout=20000);z=g.evaluate("mushaf.L.state.it.length");g.is_visible('#mpp') or g.click('#mgo');g.click('#mpp');a=g.evaluate("mushaf.L.state.x");g.wait_for_timeout(2500);t('paused in the silence: waits',g.evaluate("mushaf.L.state.x")==a and not g.evaluate("mushaf.L.state.play"));g.is_visible('#mpp') or g.click('#mgo');g.click('#mpp');g.wait_for_timeout(900);t('and goes on',g.evaluate("mushaf.L.state.x")>a,(a,z));shot(g,'mu-word-'+name)
    g.evaluate("mushaf.L.stop()");g.wait_for_timeout(400);t('stopped: the place name is back','หน้า' in g.inner_text('#mwh'));seek(g,'59:23');t('plain listening still works',g.evaluate("!mushaf.L.state.it"));g.evaluate("mushaf.L.stop()")
    # some words hidden
    g.click('#mbh');g.wait_for_timeout(300);g.click('[data-mo=way][data-v=hide]');g.click('#dp [data-lo=rg][data-v=page]');g.click('[data-mo=eyo]');g.wait_for_timeout(700);all0=g.evaluate(M+'.covered.length');g.evaluate("document.querySelector('#mhs').click()");g.wait_for_timeout(400);g.click('#dp [data-mo=hm][data-v=rnd]');g.wait_for_timeout(300);shot(g,'hide-set-'+name);C=[]
    for l in(1,2,3,4): g.click(f'#dp [data-mo=lv][data-v="{l}"]');g.wait_for_timeout(200);C.append(set(g.evaluate(M+'.covered')))
    f=[len(x)/all0 for x in C];t('levels: a third, two thirds, all but the first words, all',.15<f[0]<.52 and .45<f[1]<.85 and f[2]<1 and f[3]==1,[round(x,2) for x in f]);t('each level keeps what was hidden',C[0]<=C[1] and all(x.endswith(':1') for x in C[3]-C[2]))
    g.click('#dp [data-mo=lv][data-v="1"]');g.click('#dp [data-vx]');g.wait_for_timeout(300);shot(g,'hide-rnd-'+name);C1=g.evaluate(M+'.covered');n0=g.evaluate(M+'.page');g.evaluate(M+'.go(550)');g.wait_for_timeout(1500);g.evaluate(M+f'.go({n0})');g.wait_for_timeout(1500);t('the same words after turning away and back',g.evaluate(M+'.covered')==C1)
    z=C1[len(C1)//2];k=':'.join(z.split(':')[:2]);j=g.evaluate("([k,o])=>mushaf.m.theirs(k,o)[0]",[k,int(z.split(':')[2])]);tap(g,at(g,548,f'{k}:{j}'));D=g.evaluate(M+'.covered');t('a touch opens that word only',set(C1)-set(D)=={z} and not vis(g,'#mtip'),(z,len(C1),len(D)));t('and it is remembered as not firm',g.evaluate("JSON.parse(localStorage['td-weak'])[%r][%r]"%(k,z.split(':')[2]))==1)
    free=next(x for x in g.evaluate("[...mushaf.m._.front()][0].p.words.map(w=>w.surah+':'+w.ayah+':'+w.word)") if x not in C1);tap(g,at(g,548,free));t('a word in sight: nothing opens',g.evaluate(M+'.covered')==D);g.evaluate("document.querySelector('#mback').click()");t('undo',set(g.evaluate(M+'.covered'))==set(C1));g.evaluate("document.querySelector('#mflip').click()");g.wait_for_timeout(300);D=g.evaluate(M+'.covered');t('the button deals new words',D!=C1 and .15<len(D)/all0<.52,len(D))
    # one part
    g.evaluate("document.querySelector('#mhs').click()");g.wait_for_timeout(300);n=g.locator('#dp [data-pt]').count();t('parts of the page are offered',n>=2,n);g.click('#dp [data-mo=lv][data-v="4"]');g.locator('#dp [data-pt]').nth(1).click();g.wait_for_timeout(300);D=g.evaluate(M+'.covered');t('only the second part is hidden',0<len(D)<all0*.7 and len({x.rsplit(':',1)[0] for x in D})<9,sorted({x.rsplit(':',1)[0] for x in D}));g.click('#dp [data-vx]');g.wait_for_timeout(300);shot(g,'hide-part-'+name)
    seek(g,g.evaluate("(()=>{const c=mushaf.m.covered[0].split(':');return c[0]+':'+c[1]})()"));g.wait_for_timeout(2500);t('the voice opens the words it has read',len(g.evaluate(M+'.covered'))<len(D));g.evaluate("mushaf.L.stop()");g.evaluate("document.querySelector('#mhs').click()");g.click('#dp [data-mo=hm][data-v=all]');g.wait_for_timeout(200);g.click('#dp [data-lo=rg][data-v=page]');g.click('#dp [data-vx]');n=len(g.evaluate(M+'.covered'));z=g.evaluate(M+'.covered')[40].split(':');tap(g,at(g,548,f"{z[0]}:{z[1]}:{z[2]}"));t('the way of before is as it was: a touch anywhere opens the next word',n==all0 and len(g.evaluate(M+'.covered'))==n-1,n);g.evaluate("document.querySelector('#mdone').click()");g.wait_for_timeout(400);t('done: all in sight',not g.evaluate(M+'.hiding'));shot(g,'after-'+name)
    # memorising page: a session kept by the version before goes on as it was; a new one joins ayah to ayah
    old={'t':'new','K':['2:2','2:3','2:4'],'S':[{'m':'hear','K':['2:2']},{'m':'say','K':['2:2','2:3','2:4'],'h':{},'g':{},'b':{},'ch':1,'sv':2}],'i':1,'n':[0,0,0],'d':1};g.evaluate("o=>{localStorage.setItem('td-hs',JSON.stringify(o));localStorage.setItem('td-plan',JSON.stringify({t:{from:'2:2',goal:'5'},u:1}))}",old);g.close();g=page(c,'')
    g.is_visible('#mu') and g.click('#mrd');g.wait_for_timeout(400);js(g,'#bHome');g.wait_for_timeout(700);z=g.evaluate("[...document.querySelectorAll('#main section.on button')].map(b=>[b.dataset.go||b.dataset.s||'',b.textContent.trim().slice(0,30)])");g.evaluate("document.querySelector('#td [data-tab=hh]').click()");g.wait_for_timeout(900)
    x=g.evaluate("JSON.parse(localStorage['td-hs'])");t('the old session is whole',x and x['S'][1]['K']==old['S'][1]['K'] and x['i']==1,z[:3] if not x else '');v=g.locator('#hh [data-hz=go]');v.count() and v.click();g.wait_for_timeout(900);t('and goes on at its step',g.locator('#hh [data-hz=open]').count()==1 and g.locator('#hh .ho').count()==3)
    g.go_back();g.wait_for_timeout(500);g.locator('#hh.on').count() or js(g,'#td [data-tab=hh]');g.wait_for_timeout(700);v=g.locator('#hh [data-hz=drop]');v.count() and v.click();g.wait_for_timeout(300);print('   hub',g.evaluate("[document.querySelector('#main section.on').id,document.querySelector('#hh').innerText.slice(0,160),localStorage['td-plan']]")) if not g.locator('#hh [data-hz=new]').count() else 0;g.click('#hh [data-hz=new]',timeout=4000);g.wait_for_timeout(900);x=g.evaluate("JSON.parse(localStorage['td-hs'])");ch=[(s['K'],bool(s.get('sv'))) for s in x['S'] if s.get('ch')];sv=[k for s in x['S'] if s.get('sv') for k in s['K']];t('a new one: ayah joined to the one before; each ayah saved once',len(ch)>2 and len(ch[0][0])==2 and sorted(sv)==sorted(x['K']),ch)
    c.close()
print(f'== {ok} ok, {bad} fail',errs[:4])
