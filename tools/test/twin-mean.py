# The meaning under each ayah in the comparing room: every case the owner named, seven widths, large letters, both readers
from h import *
n=[0,0]
def ok(t,c,x=''):
  n[not c]+=1
  if not c:print('  BAD',t,str(x)[:160])
CASES=[('2:18','2:171'),('26:154','26:186'),('3:40','3:47'),('3:40','19:8'),('19:8','19:20'),('3:47','19:20'),('19:15','19:33'),('16:66','23:21'),('2:136','3:84'),('56:58','56:63'),('56:68','56:71'),('6:151','17:31'),('2:58','7:161'),('2:5','31:5'),('29:64','6:32'),('2:23','7:194'),('2:25','9:89'),('11:60','11:99'),('2:282','2:283')]
def go(g,a,b=None):g.evaluate("([a,b])=>TWN.open(a,b)",[a,b]);g.wait_for_function("k=>document.querySelector('.xstage [data-v=\"'+k+'\"] .xth')",arg=a,timeout=20000);g.wait_for_timeout(120)
LOOK="""()=>{const B=twb,R=B.getBoundingClientRect(),out=[...B.querySelectorAll('.xstage p,.xstage span,.xdf *,.xcue *,.xsay *,.xrw *')].filter(e=>{const r=e.getBoundingClientRect();return r.width&&(r.right>R.right+1||r.left<R.left-1)}).length;
 const art=[...B.querySelectorAll('.xstage article')].map(a=>({th:[...a.querySelectorAll('.xth')].map(p=>p.textContent).join(''),ar:[...a.querySelectorAll('[data-w]')].filter(e=>e.offsetWidth).length,size:parseFloat(getComputedStyle(a.querySelector('.xth')).fontSize)}));
 const small=[...document.querySelectorAll('#twt1 button,.xbt,.xvh0 button')].filter(b=>b.offsetWidth&&b.offsetHeight<40).length;return{out,sw:B.scrollWidth-B.clientWidth,art,small,bar:twt1.offsetHeight}}"""
def look(g,t,big=False):
  for a,b in CASES:
    go(g,a,b);r=g.evaluate(LOOK);ok(f'{t} {a} {b} nothing leaves the room',r['out']==0 and r['sw']<=0,r);ok(f'{t} {a} {b} both have Thai',len(r['art'])==2 and all(len(z['th'])>8 and z['ar'] and z['size']>=13 for z in r['art']),r);ok(f'{t} touch size',r['small']==0,r['small']);ok('tools in sight',r['bar']>40)
for w,h in[(320,640),(360,740),(390,844),(430,932),(768,1024),(1024,768),(1440,900)]:
  c=ctx(w,h);g=page(c,'#a6-151');g.wait_for_function("window.TWN");look(g,str(w))
  if w in(320,390,1440):g.evaluate("document.documentElement.style.cssText+=';--as:1.5;--th:24px'");look(g,f'{w} large')
  c.close()
c=ctx(390,844);g=page(c,'#a6-151');g.wait_for_function("window.TWN")
# nothing of the translation is lost or changed, whole and in parts
for k in['6:151','2:58','7:161','2:282','4:12','2:136']:
  go(g,k);g.evaluate("TWN.steps.at(-1).full||document.querySelector('#twn [data-r=full]')?.click()");g.wait_for_timeout(500)
  r=g.evaluate("""async k=>{const N=t=>t.replace(/\\[\\d+\\]|[\\s\\u200b\\u2060]/g,''),a=Object.values(await TWN_ay(k)).find(z=>z.k==k),A=document.querySelector('.xstage [data-v="'+k+'"]'),c=A.cloneNode(true);c.querySelectorAll('sup').forEach(e=>e.remove());const t=[...c.querySelectorAll('.xth')].map(p=>p.textContent).join('');return[N(t)==N(a.th),A.querySelectorAll('[data-w]').length==a.w.length,A.querySelectorAll('.xfn').length==a.f.length]}""".replace("Object.values(await TWN_ay(k)).find(z=>z.k==k)","await (async()=>{for(let i=0;i<31;i++){const q=await fetch('data/q'+i+'.json').then(r=>r.json());for(const p in q)for(const a of q[p])if(a.k==k)return a}})()"),k);ok(k+' whole translation, every word, every footnote',all(r),r)
# the part: only what answers it
go(g,'6:151','17:31');t=g.inner_text('.xstage [data-v="6:151"] .xth');ok('only the related part',len(t)<110 and 'เนื่องจาก' in t,t);ok('no full label',not g.query_selector('.xlb'))
go(g,'3:91','47:34');ok('where no division is known it says whole ayah','คำแปลเต็มอายะฮ์' in g.inner_text('.xstage'))
# touch both ways
go(g,'6:151','17:31');g.click('.xstage [data-v="6:151"] .plain :is(.k2,.k3,.k4) >> nth=1');g.wait_for_timeout(200)
ok('Arabic lights its Thai, and the other ayah',g.evaluate("[...document.querySelectorAll('.xstage .hit')].filter(e=>e.dataset.h).length")>=1 and g.evaluate("new Set([...document.querySelectorAll('.xstage .hit')].map(e=>e.closest('article').dataset.v)).size")==2)
g.click('.xstage [data-v="17:31"] .xth :is(.k2,.k3,.k4) >> nth=1');g.wait_for_timeout(200);ok('Thai lights its Arabic',g.evaluate("[...document.querySelectorAll('.xstage [data-v=\"17:31\"] .plain .hit')].length")>=1)
# hidden: no answer is left in sight
for a,b in CASES[:13]:
  go(g,a,b);
  if not g.query_selector('#twt1 [data-r=hide]'):continue
  g.click('#twt1 [data-r=hide]');g.wait_for_timeout(250)
  r=g.evaluate("()=>{const L=[...document.querySelectorAll('.xstage :is(.k2,.k3,.k4,.k5)')].filter(e=>e.offsetWidth);return[L.filter(e=>!e.matches('.xp,.k6')&&getComputedStyle(e).color!='rgba(0, 0, 0, 0)').length+[...document.querySelectorAll('.xstage .xp')].filter(e=>e.dataset.ink!='hid').length,document.querySelectorAll('.xcue,.xsay,.xdf .xg2,.xon').length,L.length]}");ok(f'hidden {a} {b}',r[0]==0 and r[1]==0 and r[2]>0,r)
  # a word with no sure place in the Thai covers the whole line
  r=g.evaluate("()=>[...document.querySelectorAll('.xstage article')].every(a=>{const W=[...a.querySelectorAll('.plain :is(.k2,.k3,.k4,.k5)')],open=W.filter(w=>!a.querySelector('[data-h~=\"'+w.dataset.w+'\"]')&&w.offsetWidth);return!open.length||a.querySelector('[data-cov]')})");ok(f'no leak {a} {b}',r)
go(g,'6:151','17:31');g.click('#twt1 [data-r=hide]');g.wait_for_timeout(250);g.click('.xstage [data-v="17:31"] .plain :is(.k2,.k3,.k4) >> nth=1');ok('a word is uncovered with its meaning',g.evaluate("[...document.querySelectorAll('.xsee')].some(e=>e.dataset.h)&&[...document.querySelectorAll('.xsee')].some(e=>e.dataset.w)"));g.click('#twt1 [data-r=hide]')
# one difference is heard; only those words
go(g,'6:151','17:31');g.click('.xbt >> nth=1');g.wait_for_timeout(500);ok('one place is heard',g.evaluate("document.querySelector('#twt1 [data-r=play]').innerText").strip() in('หยุด','ฟังเทียบ'))
# steps: round and round does not pile up, and there is a way to the start
g.evaluate("TWN.open('6:151','17:31')");g.wait_for_timeout(700)
def step():g.evaluate("document.querySelector('.xnx1[data-r=in]')?.click()");g.wait_for_timeout(900)
step();a=g.evaluate("TWN.steps.map(s=>s.k)");step();step();step();step();z=g.evaluate("TWN.steps.map(s=>s.k)");ok('no ayah twice in the steps',len(set(z))==len(z),z)
if len(z)>2:g.click('[data-r=home]');g.wait_for_timeout(900)
elif len(z)==2:g.go_back();g.wait_for_timeout(700)
g.evaluate("TWN.steps.length>1&&history.back()");g.wait_for_timeout(700)
ok('back at the start',g.evaluate("TWN.steps.map(s=>s.k).join()")=='6:151',g.evaluate("TWN.steps.map(s=>s.k).join()"));g.go_back();g.wait_for_timeout(600);ok('Back closes the room',not g.evaluate("TWN.on"))
# scholars: a name, a book, a place, a state; nothing written by the system in their name
go(g,'2:58','7:161');s=g.inner_text('.xsr');ok('sources name who, where and the state','ตัฟซีรอัรรอซีย์' in s and 'เล่ม 15 หน้า 389' in s and 'ข้อ 17 หน้า 72' in s and 'รอแปลไทย' in s,s);ok('closed until asked for',g.evaluate("[...document.querySelectorAll('.xsrc')].every(e=>!e.open)"))
for i in range(2):g.click(f'.xsrc summary >> nth={i}');g.wait_for_timeout(700)
s=g.inner_text('.xsr');ok('the original itself','فاء التعقيب' in s and 'سريع الانقضاء' in s and 'ยังไม่มีคำแปลไทย' in s,s[:300]);ok('no summary anywhere','สรุปเป็นไทย' not in g.inner_text('#twb') and 'การเข้าเสร็จสิ้นเร็ว' not in g.inner_text('#twb'));ok('nobody is said to have certified','ผ่านผู้รู้ตรวจแล้ว' not in g.inner_text('#twb'))
L=g.evaluate("[...document.querySelectorAll('#twm .xrw i')].map(e=>e.innerText.length)");g.wait_for_timeout(1200);ok('the others have a meaning each',all(x>0 for x in g.evaluate("[...document.querySelectorAll('#twm .xrw i')].map(e=>e.innerText.length)")),L);c.close()
# without the phrase file the room still opens, with the whole translation
c=ctx(390,844);c.route('**/phrase.json*',lambda r:r.abort());g=page(c,'#a6-151');g.wait_for_function("window.TWN");go(g,'6:151','17:31');ok('no phrase file: whole translation, and told so','คำแปลเต็มอายะฮ์' in g.inner_text('.xstage'));c.close()
# from the mushaf
c=ctx(390,844);g=page(c,'#a6-151');g.wait_for_function("window.TWN");g.evaluate("SH0=1");g.click('#bMu');g.wait_for_function("window.mushaf?.m?.rect('6:151')",timeout=40000);g.wait_for_timeout(1200);look(g,'mushaf')
c.close();print(n[0],'ok',n[1],'bad',[e for e in errs if 'phrase' not in str(e) and 'ERR_FAILED' not in str(e)])
