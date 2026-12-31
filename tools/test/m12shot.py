"""Pictures of the mushaf trial page: python3 m12shot.py OUT page[:WxH[:dpr[:js]]] ..."""
import sys,os,http.server,threading,functools
from playwright.sync_api import sync_playwright as P
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../..')
class H(http.server.SimpleHTTPRequestHandler):
  def log_message(s,*a): pass
s=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=R));threading.Thread(target=s.serve_forever,daemon=True).start()
px=os.environ.get('HTTPS_PROXY')
with P() as p:
  b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'],**({'proxy':{'server':px,'bypass':'127.0.0.1'}} if px else {}))
  for i,a in enumerate(sys.argv[2:]):
    f=a.split(':',3);w,h=map(int,(f[1] if len(f)>1 else '800x1232').split('x'));c=b.new_context(viewport={'width':w,'height':h},device_scale_factor=float(f[2]) if len(f)>2 else 2,has_touch=w<1000,is_mobile=w<1000);g=c.new_page()
    g.on('pageerror',lambda e:print('ERR',e));g.on('console',lambda m:m.type in('error','warning') and print(m.type,m.text[:300]))
    g.goto(f'http://127.0.0.1:{s.server_port}/mushaf/#{f[0]}');g.wait_for_function('window.m&&m._.shown().length',timeout=60000);g.wait_for_timeout(1500)
    if len(f)>3: print(g.evaluate(f[3]));g.wait_for_timeout(900)
    g.screenshot(path=f'{sys.argv[1]}{i}.png');c.close()
