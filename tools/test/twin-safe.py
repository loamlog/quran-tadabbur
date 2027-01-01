"""Round 18: the reader's notes written with the version before are all there; what the feature costs; without the net. OLD=folder of the version before"""
import os,sys,http.server,threading,functools,tempfile,json
from playwright.sync_api import sync_playwright
N=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../..');O=os.environ['OLD'];dirr=[O]
class H(http.server.SimpleHTTPRequestHandler):
  def translate_path(s,p): s.directory=dirr[0];return super().translate_path(p)
  def log_message(s,*a):pass
  def end_headers(s): s.send_header('cache-control','no-cache');super().end_headers()
  def do_GET(s):
    if 'If-Modified-Since' in s.headers: del s.headers['If-Modified-Since']
    if dirr[0] is None: s.connection.close();return
    try: super().do_GET()
    except (BrokenPipeError,ConnectionResetError):pass
S=http.server.ThreadingHTTPServer(('127.0.0.1',0),H);threading.Thread(target=S.serve_forever,daemon=True).start();U=f'http://127.0.0.1:{S.server_port}/';bad=0
def t(n,c,x=''):
  global bad;bad+=not c;print('  ok ' if c else 'FAIL ',n,x)
IDB="""()=>new Promise(r=>{const q=indexedDB.open('td-notebook');q.onsuccess=()=>{const d=q.result,o={},L=[...d.objectStoreNames];let n=L.length;L.forEach(s=>{const t=d.transaction(s).objectStore(s),a=t.getAllKeys(),b=t.getAll();b.onsuccess=()=>{o[s]=Object.fromEntries(a.result.map((k,i)=>[k,b.result[i]]));if(!--n){d.close();r(o)}}})}})"""
with sync_playwright() as pw:
  P=tempfile.mkdtemp();go=lambda sw:pw.chromium.launch_persistent_context(P,executable_path='/usr/bin/google-chrome',viewport={'width':390,'height':844},has_touch=True,is_mobile=True,service_workers=sw,args=['--no-sandbox'])
  c=go('block');g=c.new_page();g.goto(U+'#a6-151');g.wait_for_selector('#a6-151');g.wait_for_timeout(1500)
  g.evaluate("document.querySelector('#a6-151 .mo').click()");g.evaluate("document.querySelector('[data-do=nt]').click()");g.wait_for_timeout(700);g.fill('textarea.wta','บันทึกทดสอบ อายะฮ์นี้');g.wait_for_timeout(1600);g.go_back();g.wait_for_timeout(500)
  g.evaluate("document.querySelector('#a6-151 .mo').click()");g.evaluate("document.querySelector('[data-do=kp]').click()");g.wait_for_timeout(1500)
  g.evaluate("document.querySelector('#a6-151 .mo').click()");g.evaluate("document.querySelector('[data-do=g-like]').click()");g.evaluate("document.querySelector('[data-do=ln]').click()");g.wait_for_timeout(500);g.fill('#find','17:31');g.wait_for_timeout(1200);g.click('#list [data-a="17:31"]');g.wait_for_timeout(1800)
  a=g.evaluate(IDB);la=g.evaluate("JSON.stringify(Object.fromEntries(Object.entries(localStorage).filter(([k])=>/^td-(n\\d|links|marks|k\\d|h\\d|s\\d)/.test(k))))");c.close()
  dirr[0]=N;c=go('block');g=c.new_page();g.goto(U+'#a6-151');g.wait_for_selector('#a6-151 .twl',timeout=20000);g.wait_for_timeout(1500);b=g.evaluate(IDB);lb=g.evaluate("JSON.stringify(Object.fromEntries(Object.entries(localStorage).filter(([k])=>/^td-(n\\d|links|marks|k\\d|h\\d|s\\d)/.test(k))))")
  t('notes in IndexedDB the same',json.dumps(a['n'],sort_keys=True)==json.dumps(b['n'],sort_keys=True),list(a['n']));t('and in localStorage',json.loads(la)==json.loads(lb));t('the note is on the page','บันทึกทดสอบ' in g.inner_text('#a6-151'))
  g.evaluate("TWN.open('6:151')");g.wait_for_timeout(1500);g.evaluate("TWN.open('17:31')");g.wait_for_timeout(1500);t('a tie of the old version is found',g.evaluate("TWN.steps[0].b")=='6:151');c.close()
  # cost
  def cost(d):
    dirr[0]=d;c=pw.chromium.launch_persistent_context(tempfile.mkdtemp(),executable_path='/usr/bin/google-chrome',viewport={'width':390,'height':844},service_workers='block',args=['--no-sandbox']);g=c.new_page();cd=c.new_cdp_session(g);cd.send('Emulation.setCPUThrottlingRate',{'rate':4});g.add_init_script("window.LT=[];new PerformanceObserver(l=>l.getEntries().forEach(e=>LT.push([Math.round(e.startTime),Math.round(e.duration)]))).observe({type:'longtask',buffered:true})");g.goto(U+'#a2-58');g.wait_for_selector('#a2-58');t0=g.evaluate('performance.now()');g.wait_for_timeout(6000);lt=g.evaluate('LT');L=[]
    for _ in range(6): L.append(g.evaluate("()=>new Promise(r=>{const t=performance.now(),o=document.querySelector('#pgn b').textContent,f=()=>{document.querySelector('#pgn b').textContent!=o&&document.querySelector('#ay .aya')?requestAnimationFrame(()=>r(performance.now()-t)):requestAnimationFrame(f)};document.querySelector('#next').click();f()})"));g.wait_for_timeout(900)
    c.close();return round(t0),sum(x[1] for x in lt),round(sorted(L)[3])
  o=[cost(O) for _ in range(2)];n=[cost(N) for _ in range(2)];m=lambda l,i:min(x[i] for x in l);print('   (first page ms, long tasks ms, turning a page ms; processor slowed 4x) before',o,'after',n)
  t('the first page is not later',m(n,0)<m(o,0)*1.15+80);t('turning a page is not slower',m(n,2)<m(o,2)*1.2+20)
  # without the net: what was opened before opens again
  P=tempfile.mkdtemp();c=go('allow');g=c.new_page();g.goto(U);g.wait_for_timeout(3000);g.goto(U+'#a6-151');g.reload();g.wait_for_selector('#a6-151 .twl',timeout=20000);g.evaluate("TWN.open('6:151')");g.wait_for_timeout(3000);dirr[0]=None;c.set_offline(True);g.reload();g.wait_for_selector('#a6-151 .twl',timeout=40000);g.evaluate("document.querySelector('#a6-151 .twl').click()");g.wait_for_selector('.xdf .xg2',timeout=30000);t('without the net',g.evaluate("TWN.steps[0].b")=='17:31');c.close()
print('bad',bad);sys.exit(bool(bad))
