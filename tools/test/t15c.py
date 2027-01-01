"""Round 15: the basmalah of Sheikh al-Husary on the mushaf as on the reading page; no green to press. Needs the net. python3 t15c.py"""
from h import *
SPY="window.AUS=[];window.Audio=class extends window.Audio{constructor(...a){super(...a);AUS.push(this)}};if(!localStorage['td-listen'])localStorage['td-listen']=JSON.stringify({rd:'hu',rg:'page'})"
c=ctx(393,760);c.add_init_script(SPY);g=page(c,'#a112-1');js(g,'#bMu');drawn(g,604);g.wait_for_timeout(1200)
S=lambda:g.evaluate("(()=>{const s=mushaf.L.state;return{k:s.k,bas:!!s.bas,play:s.play,on:s.on,src:mushaf.L.audio.src}})()");W=lambda e,t0=40000:g.wait_for_function(e,timeout=t0)
start=lambda s,a:g.evaluate("([s,a])=>{mushaf.L.start(s,a)}",[s,a])
start(112,1);W("mushaf.L.state.bas&&!mushaf.L.audio.paused&&mushaf.L.audio.currentTime>.3");z=S();t('the surah opens with his basmalah, from its own file',z['k']=='112:1' and '001001' in z['src'],z);t('its name stands in the bar',g.text_content('#mpt')=='บิสมิลลาฮ์',g.text_content('#mpt'));t('no word is lit meanwhile',g.evaluate("mushaf.L.here")is None)
g.evaluate("mushaf.L.toggle()");g.wait_for_timeout(300);t('it can be paused',not S()['play']);g.evaluate("mushaf.L.toggle()");g.wait_for_timeout(300);t('and goes on',S()['play'] and S()['bas'])
W("!mushaf.L.state.bas&&mushaf.L.here&&mushaf.L.audio.currentTime>.2");z=S();t('then the surah from its first word',z['k']=='112:1' and '001001' not in z['src'],z);W("mushaf.L.state.k=='112:2'",60000);t('and on',True)
start(113,1);W("mushaf.L.state.bas&&mushaf.L.audio.currentTime>.2");g.evaluate("mushaf.L.step(1)");W("mushaf.L.here?.k=='113:2'");t('passed over by "next"',not S()['bas'])
start(114,1);W("mushaf.L.state.bas&&mushaf.L.audio.currentTime>.2");g.evaluate("mushaf.L.stop()");g.wait_for_timeout(900);t('stopped in it: silent, and stays so',not S()['on'] and g.evaluate("AUS.every(a=>a.paused)"))
start(112,2);W("mushaf.L.here?.k=='112:2'");t('not before another ayah',not S()['bas'])
for s in(1,9): start(s,1);W(f"mushaf.L.here?.k=='{s}:1'",60000);t(f'not before surah {s}','001001' not in S()['src'])
g.evaluate("mushaf.L.stop()");g.evaluate("mushaf.m.go(604)");g.wait_for_timeout(1500);js(g,'#mvs');g.wait_for_timeout(400);js(g,'#dp [data-lo=rg][data-v=page]');js(g,'#dp .lgo');W("mushaf.L.state.bas&&mushaf.L.audio.currentTime>.2");W("mushaf.L.here?.k=='112:1'&&mushaf.L.state.it");t('in a range too',S()['k']=='112:1');g.evaluate("mushaf.L.stop()")
# what can be pressed is never green
js(g,'#mrd');g.wait_for_timeout(700)
GREEN="""()=>{const hsl=c=>{const[r,g,b]=c.map(x=>x/255),M=Math.max(r,g,b),m=Math.min(r,g,b),d=M-m;if(d<.06)return 0;const h=M==r?((g-b)/d+6)%6:M==g?(b-r)/d+2:(r-g)/d+4;return h*60},px=v=>{const c=document.createElement('canvas').getContext('2d');c.fillStyle=v;c.fillRect(0,0,1,1);return[...c.getImageData(0,0,1,1).data]};return[...document.querySelectorAll('button,a,summary,input,select')].filter(e=>e.offsetWidth&&!e.matches('.w,[data-w],.c2,.c3,.opt.ok')).filter(e=>{const s=getComputedStyle(e);return[s.color,s.backgroundColor].some(v=>{const p=px(v);if(p[3]<40)return 0;const h=hsl(p);return h>70&&h<170})}).map(e=>e.outerHTML.slice(0,90))}"""
def green(n): g.wait_for_timeout(700);z=g.evaluate(GREEN);t('nothing green to press: '+n,not z,z[:3])
green('reading');js(g,'#bHome');green('menu')
for x in('hh','hn','hv','ha','hp'):
  js(g,f'#td [data-tab={x}],#td [data-go={x}]');green(x);js(g,'#bHome');g.wait_for_timeout(600)
  if not g.evaluate("!!document.querySelector('#td')?.offsetHeight"): js(g,'#bHome');g.wait_for_timeout(600)
c.close();done()
