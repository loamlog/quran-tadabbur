"""Round 20, in use: a note of the version before, opening again, colours off and on in both readers, listening, turning on and back, zoomed text, contrast of what is read on each ground"""
from h import *
import subprocess,json
open('/tmp/old.html','wb').write(subprocess.check_output(['git','-C',R,'show','e8942b6:index.html']));H.old=True
c=ctx(393,852);g=page(c,'#a21-74');g.evaluate("localStorage['td-mark-test']='1'")
ids=g.evaluate("Object.keys(localStorage).sort()");g.evaluate("""()=>new Promise((r,j)=>{const q=indexedDB.open('td-notebook');q.onsuccess=()=>{const d=q.result,t=d.transaction('n','readwrite');const s=t.objectStore('n');s.keyPath?s.put({[s.keyPath]:'n328',t:'ทดสอบ',u:1}):s.put({t:'ทดสอบ',u:1},'n328');t.oncomplete=()=>{d.close();r()};t.onerror=j};q.onerror=j})""")
H.old=False;g.reload();g.wait_for_selector('#main section.on',state='attached');g.wait_for_timeout(2000)
n=g.evaluate("""()=>new Promise(r=>{const q=indexedDB.open('td-notebook');q.onsuccess=()=>{const x=q.result.transaction('n').objectStore('n').get('n328');x.onsuccess=()=>{q.result.close();r(x.result)}}})""");t('the note of the version before is there',n and n['t']=='ทดสอบ',n);t('and every key of it',set(ids)<=set(g.evaluate("Object.keys(localStorage)")))
tn=lambda:g.evaluate("[...document.querySelectorAll('#ay .aya')].map(e=>e.dataset.tn??null)")
A=tn();g.reload();g.wait_for_selector('#main section.on',state='attached');g.wait_for_timeout(2000);t('opened again: the same place, the same colours',tn()==A and '21:7' in g.evaluate("document.querySelector('#atb').textContent"),tn())
js(g,'#bView');g.wait_for_timeout(400);js(g,'#dp [data-mo=tint][data-v="0"]');g.wait_for_timeout(400);t('off',set(tn())=={None});js(g,'#dp [data-mo=tint][data-v="2"]');g.wait_for_timeout(400);t('on',tn()==A);js(g,'#dp [data-vx]');g.wait_for_timeout(300)
for _ in range(4): js(g,'#next');g.wait_for_timeout(700)
t('four pages on, each coloured',None not in tn());
for _ in range(4): js(g,'#prev');g.wait_for_timeout(700)
t('and back: as before',tn()==A)
js(g,'#ay [data-from="21:76"]');g.wait_for_timeout(2500);x=g.evaluate("document.querySelector('#atb').textContent");t('listening: the line follows the voice',g.evaluate("!document.querySelector('#p1').hidden") and 'นูห์' in x and tn()==A,x)
js(g,'#aoff');g.evaluate("location.hash='#a21-112'");g.wait_for_timeout(1000);js(g,'#next');g.wait_for_timeout(1200);t('over into the next surah','22:' in g.evaluate("document.querySelector('#atb').textContent"));g.evaluate("history.back()");g.wait_for_timeout(1000);t('and back','21:' in g.evaluate("document.querySelector('#atb').textContent"))
js(g,'#bView');g.wait_for_timeout(300);g.evaluate("[...document.querySelectorAll('#dp [data-mo=ts]')].at(-1).click()");js(g,'#dp [data-vx]');g.wait_for_timeout(500);t('largest text: nothing wider than the screen',g.evaluate("document.documentElement.scrollWidth<=innerWidth+1&&[...document.querySelectorAll('.tpn')].every(e=>e.scrollWidth<=e.clientWidth+1)"));c.close()
# contrast, by number, of every ink that lies on a ground
sys.path.insert(0,R+'/tools');import tones as Z
INK={'rose':{'text':'#1c1916','Allah':'#b03a52','names':'#3f7055'},'sepia':{'text':'#2b2118','Allah':'#a8324a','names':'#37664c'},'dark':{'text':'#ebe2d6','Allah':'#f08ea0','names':'#97c9a6'}}
for p,I in INK.items():
  m={k:round(min(Z.ratio(c,v) for c in Z.out[p]),1) for k,v in I.items()};t(f'{p}: text 7 and more, the names 4 and more',m['text']>=7 and m['Allah']>=4 and m['names']>=4,m);print('    ',p,m)
done()
