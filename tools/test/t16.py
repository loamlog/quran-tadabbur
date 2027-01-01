"""The reading page sounds as the mushaf does: the same recording at the same quality, cut by the ayah; word times agree; the old files when there is no net. python3 t16.py"""
from h import *
import base64,subprocess,json,urllib.request,numpy as np
def pcm(b): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','pipe:0','-ac','1','-ar','22050','-f','f32le','-'],input=b,capture_output=True).stdout,np.float32)
SPY="window.AUS=[];window.Audio=class extends window.Audio{constructor(...a){super(...a);AUS.push(this)}}"
GET="async()=>{const a=AUS.find(a=>!a.paused&&a.src.startsWith('blob')),b=new Uint8Array(await(await fetch(a.src)).arrayBuffer());let s='';for(let i=0;i<b.length;i+=8192)s+=String.fromCharCode(...b.subarray(i,i+8192));return btoa(s)}"
full={}
def surah(s):
  if s not in full: full[s]=pcm(urllib.request.urlopen(urllib.request.Request(f'https://cdn.mp3quran.net/audio/ibrahim-akhdar/r1/{s:03}.mp3',headers={'User-Agent':'Mozilla/5.0'})).read())
  return full[s]
c=ctx(393,760);c.add_init_script(SPY)
for k in('112:1','112:4','18:28','78:40','60:7'):
  s,a=map(int,k.split(':'));g=page(c,f'#a{s}-{a}');g.evaluate("k=>[...document.querySelectorAll('.pla')].find(b=>b.dataset.from==k).click()",k);g.wait_for_function("k=>AUS.some(a=>!a.paused&&a.src.startsWith('blob')&&a.currentTime>.2)&&document.querySelector('#ay .rd')?.closest('.aya').dataset.a==k",arg=k,timeout=60000)
  raw=base64.b64decode(g.evaluate(GET));x=pcm(raw);W=[w for w in json.load(urllib.request.urlopen(f'https://api.mp3quran.net/v4/recitations/ibrahim-akhdar/r1/surahs/{s}/word-timings'))['data']['words'] if w[0]==a];B=surah(s)
  i0=int((W[0][2]-400)*22.05);i0=max(0,i0);y=B[i0:i0+len(x)+22050];n=len(x)+len(y);cc=np.fft.irfft(np.fft.rfft(y,n)*np.conj(np.fft.rfft(x,n)),n)[:len(y)];i=int(cc.argmax());z=y[i:i+len(x)];r=float((z*x[:len(z)]).sum()/np.sqrt((z**2).sum()*(x[:len(z)]**2).sum()))
  t(f'{k}: the very recording of the mushaf',r>.97,round(r,3));start=(i0+i)/22.05
  # the word that is lit, against the surah's own times
  E=g.evaluate("""async K=>{const a=AUS.find(a=>!a.paused&&a.src.startsWith('blob')),o=[];let l=null;const t0=performance.now();while(!a.paused&&performance.now()-t0<7000){const r=document.querySelector('#ay .rd');if(r&&r.closest('.aya').dataset.a!=K)break;if(r&&r!=l){l=r;o.push([[...r.closest('.aya').querySelectorAll('[data-w]')].indexOf(r),a.currentTime*1000])}await new Promise(requestAnimationFrame)}return o}""",k)[1:]
  d=[round(min((ms+start-w[2] for w in W if w[1]==j+1),key=abs)) for j,ms in E];t(f'{k}: each word lit as it is said',all(-60<=q<=90 for q in d),d);t(f'{k}: the end is there',len(x)/22.05+start>=W[-1][3]-5,[len(x)/22.05+start,W[-1][3]]);g.close()
c.close()
c=ctx(393,760);c.add_init_script(SPY);c.route('**/cdn.mp3quran.net/**',lambda r:r.abort());g=page(c,'#a112-1');g.evaluate("[...document.querySelectorAll('.pla')].find(b=>b.dataset.from=='112:1').click()");g.wait_for_function("document.querySelector('#ay .rd')&&AUS.some(a=>!a.paused&&a.currentTime>.2)",timeout=40000);t('without that source: the files of before',True);c.close()
done()
