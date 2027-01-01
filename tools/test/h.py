"""Shared by the tests from round 15 on. `from h import *`. GPU compositing is needed to see glass (the software path of headless Chrome draws the blur wrongly near the right and bottom edges), so it is asked for here."""
import sys,os
os.environ.setdefault('CHROMIUM_FULL_AS_SHIPPED','1');os.environ.setdefault('GX','--use-angle=swiftshader --enable-unsafe-swiftshader --ignore-gpu-blocklist')
import http.server,threading,functools,tempfile
from playwright.sync_api import sync_playwright as P
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../..')
class H(http.server.SimpleHTTPRequestHandler):
  old=False
  def log_message(s,*a): pass
  def do_GET(s):
    if H.old and s.path.split('?')[0]=='/':
      d=open('/tmp/old.html','rb').read();s.send_response(200);s.send_header('content-type','text/html');s.end_headers();s.wfile.write(d);return
    try: super().do_GET()
    except (BrokenPipeError,ConnectionResetError): pass
s=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=R));threading.Thread(target=s.serve_forever,daemon=True).start()
U=f'http://127.0.0.1:{s.server_port}/';px=os.environ.get('HTTPS_PROXY');errs=[]
pw=P().start()
def ctx(w,h,touch=True,scheme='light',dpr=2): return pw.chromium.launch_persistent_context(tempfile.mkdtemp(),executable_path='/usr/bin/google-chrome',viewport={'width':w,'height':h},device_scale_factor=dpr,has_touch=touch,is_mobile=touch,color_scheme=scheme,service_workers='block',args=['--no-sandbox','--autoplay-policy=no-user-gesture-required','--mute-audio',*os.environ.get('GX','').split()],**({'proxy':{'server':px,'bypass':'127.0.0.1'}} if px else {}))
def page(c,h=''): g=c.new_page();g.on('pageerror',lambda e:errs.append(str(e)));g.goto(U+h);g.wait_for_selector('#main section.on',state='attached');g.wait_for_timeout(1500);return g
ok=bad=0
def t(n,c,x=''):
  global ok,bad;ok+=bool(c);bad+=not c;print('  ok ' if c else 'FAIL ',n,x if not c else '',flush=True)
def done(): print(ok,'ok',bad,'bad',errs);sys.exit(bool(bad or errs))
js=lambda g,q:g.evaluate("document.querySelector(%r).click()"%q)
box=lambda g,q:g.evaluate("q=>{const r=document.querySelector(q).getBoundingClientRect();return[r.left,r.top,r.right,r.bottom].map(Math.round)}",q)
M='mushaf.m'
drawn=lambda g,n:g.wait_for_function(f'window.mushaf&&{M}.shows({n})&&{M}._.ready.has({n})&&{M}._.shown().length',timeout=60000)
def wordpt(g,k,i): return g.evaluate("([k,i])=>{const r=mushaf.m.wordRect(k,i);return[(r.left+r.right)/2,(r.top+r.bottom)/2]}",[k,i])
def hold(g,q):
  d=g.context.new_cdp_session(g);d.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[{'x':q[0],'y':q[1]}]});g.wait_for_timeout(800);d.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]});g.wait_for_timeout(500)
def sheet(files,out,cols=4,w=390):
  from PIL import Image
  I=[Image.open(f).convert('RGB') for f in files];I=[i.resize((w,round(i.height*w/i.width))) for i in I];h=max(i.height for i in I);rows=-(-len(I)//cols)
  S=Image.new('RGB',(cols*(w+12),rows*(h+12)),'#888')
  for n,i in enumerate(I): S.paste(i,((n%cols)*(w+12),(n//cols)*(h+12)))
  S.save(out)
