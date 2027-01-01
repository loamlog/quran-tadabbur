"""Which word did he stop at, and from which did he go on? A third witness for docs/waqf-check.md. Run in an empty folder (fetches ~60 MB): python3 tools/waqf_listen.py ; needs numpy scipy numba ffmpeg. Writes out.json there, changes nothing in data/."""
#  each phrase of the teaching recitation (cut at its silences) is laid by DTW on the same sheikh's plain recitation, whose word times are known
from scipy.spatial.distance import cdist
import json,subprocess,re,os,sys,random,numpy as np,numba as nb
from scipy.fftpack import dct
from concurrent.futures import ThreadPoolExecutor
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../')
W=json.load(open(R+'data/waqf.json'));N={k:w for k,w,*_ in json.load(open(R+'data/words.json'))[1:]}
md=open(R+'docs/waqf-check.md').read();one,two=md.split('## ')[1:3]
stop=[(k,int(a),int(b)) for k,a,b in re.findall(r'(\d+:\d+) (\d+)/(\d+)',one)]
rest=[(k,int(s),int(a),int(b)) for k,s,a,b in re.findall(r'(\d+:\d+) (\d+) (\d+)/(\d+)',two)]
miss=['2:252','9:36','9:117','15:85','27:44','34:48','60:1','5:116','71:2']
K={x[0] for x in stop+rest}|set(miss);random.seed(4);ctl=random.sample([k for k in W['w'] if k not in K],120)
def get(u,f):
  if not os.path.exists(f) or not os.path.getsize(f): subprocess.run(['curl','-sSf','--retry','3','-o',f,u],check=True)
j=[]
for k in list(K)+ctl:
  s,a=map(int,k.split(':'));m='%03d%03d'%(s,a)
  j+=[(f'https://everyayah.com/data/Husary_Muallim_128kbps/{m}.mp3',m+'.mp3'),(f'https://everyayah.com/data/Husary_128kbps/{m}.mp3','r'+m+'.mp3')]
  for r,p in((12,'q'),(6,'r')): j.append((f'https://api.qurancdn.com/api/qdc/audio/reciters/{r}/audio_files?chapter={s}&segments=true',f'{p}{s}.json'))
with ThreadPoolExecutor(8) as P: list(P.map(lambda x:get(*x),dict.fromkeys(j)))
SR=16000;H=320
mel=lambda f:2595*np.log10(1+f/700)
def fb(n=26,nf=512):
  p=np.linspace(mel(80),mel(7600),n+2);f=700*(10**(p/2595)-1);b=np.fft.rfftfreq(nf,1/SR);return np.array([np.clip(np.minimum((b-f[i])/(f[i+1]-f[i]),(f[i+2]-b)/(f[i+2]-f[i+1])),0,None) for i in range(n)])
FB=fb()
def pcm(f): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','s16le','-'],capture_output=True).stdout,np.int16)/32768
def feat(x):
  n=max(1,(len(x)-512)//H+1);fr=np.stack([x[i*H:i*H+512] for i in range(n)])*np.hanning(512);e=10*np.log10((fr**2).mean(1)+1e-10)
  c=dct(np.log((np.abs(np.fft.rfft(fr))**2)@FB.T+1e-7),norm='ortho')[:,1:14];return c,e
@nb.njit
def sub(D):
  n,m=D.shape;C=np.empty((n,m));S=np.empty((n,m),nb.int64);C[0]=D[0];S[0]=np.arange(m)
  for i in range(1,n):
    for q in range(m):
      b=C[i-1,q]+D[i,q]*1.0;s=S[i-1,q]
      if q>0:
        v=C[i-1,q-1]+D[i,q]
        if v<=b:b=v;s=S[i-1,q-1]
        v=C[i,q-1]+.5*D[i,q]
        if v<b:b=v;s=S[i,q-1]
      C[i,q]=b;S[i,q]=s
  return C[-1]/n,S[-1]
@nb.njit
def full(D):
  n,m=D.shape;C=np.full((n,m),1e18)
  for i in range(n):
    for q in range(m):
      if i==0 and q==0: C[0,0]=2*D[0,0];continue
      b=1e18
      if i: b=C[i-1,q]+D[i,q]
      if q: b=min(b,C[i,q-1]+D[i,q])
      if i and q: b=min(b,C[i-1,q-1]+2*D[i,q])
      C[i,q]=b
  return C[-1]
def ref(k):
  s,a=map(int,k.split(':'));v=[x for x in json.load(open(f'r{s}.json'))['audio_files'][0]['verse_timings'] if x['verse_key']==k][0];t0=v['timestamp_from']
  return [(x[0],(x[1]-t0)/1000,(x[2]-t0)/1000) for x in v['segments'] if len(x)==3]
def phr(e):
  lo,hi=np.percentile(e,8),np.percentile(e,95);q=e<(lo+.3*(hi-lo));P=[];i=0;n=len(e)
  L=[];a=None
  for i in range(n+1):
    z=i<n and q[i]
    if z and a is None:a=i
    if not z and a is not None:
      if i-a>=60:L.append((a,i)) # 1.2 s
      a=None
  p=0;o=[]
  for a,b in L+[(n,n)]:
    if a-p>0:o.append((p,a))
    p=b
  # what sounds in it, without breaths: under .45 s of sound is no word of his
  return [(a,b) for a,b in o if (~q[a:b]).sum()>=22],q
def run(k):
  s,a=map(int,k.split(':'));m='%03d%03d'%(s,a);c,e=feat(pcm(m+'.mp3'));r,er=feat(pcm('r'+m+'.mp3'));mu,sd=r[er>-45].mean(0),r[er>-45].std(0);c=(c-c[e>-45].mean(0))/c[e>-45].std(0);r=(r-mu)/sd
  T=ref(k);P,q=phr(e);o=[]
  for a,b in P:
    while a<b and q[a]:a+=1
    while b>a and q[b-1]:b-=1
    x=c[a:b];D=cdist(x,r)/13**.5;C,S=sub(D);j=int(C.argmin());t0,t1=S[j]*H/SR,j*H/SR
    f=min(T,key=lambda w:abs(w[1]-t0));l=min(T,key=lambda w:abs(w[2]-t1))
    rl,rh=np.percentile(er,8),np.percentile(er,95);rq=er<(rl+.3*(rh-rl));keep=~q[a:b];x2=x[keep];i0=T.index(f);i1=T.index(l);best=[]
    for i in range(max(0,i0-4),min(len(T),i0+3)):
      A=int(T[i][1]*SR/H);ends=[z for z in range(max(i,i1-3),min(len(T),i1+5))]
      if not ends: continue
      B=min(len(r),int(T[ends[-1]][2]*SR/H)+1);idx=np.array([z for z in range(A,B) if not rq[z]])
      if len(idx)<3: continue
      C=full(cdist(x2,r[idx])/13**.5)
      for z in ends:
        m=int((idx<=int(T[z][2]*SR/H)).sum())
        if m>1: best.append((C[m-1]/(len(x2)+m),T[i][0],T[z][0]))
    best.sort();B0=best[0]
    o.append(dict(f=B0[1],l=B0[2],c=round(float(B0[0]),3),
      mf=round(float(min([y[0] for y in best if y[1]!=B0[1]] or [9])-B0[0]),3),ml=round(float(min([y[0] for y in best if y[2]!=B0[2]] or [9])-B0[0]),3),
      F={y[1]:round(float(y[0]),3) for y in reversed(best)},L={y[2]:round(float(y[0]),3) for y in reversed(best)},t=(round(a*H/SR,2),round(b*H/SR,2))))
  return o
def spans(k): L=W['w'].get(k,[]);return list(zip([1]+[b for _,b in L],[s for s,_ in L]+[len(N[k])]))
if __name__=='__main__':
  out={k:run(k) for k in list(K)+ctl};json.dump(out,open('out.json','w'))
  n=ok=same=0
  for k in ctl:
    g=[(x['f'],x['l']) for x in out[k]];w=spans(k)
    if len(g)==len(w): same+=1;n+=2*len(w);ok+=sum((a==c)+(b==d) for (a,b),(c,d) in zip(g,w))
  for th in(0,.005,.01,.02,.03):
    for e,z in(('f',0),('l',1)):
      u=[(x[e]==spans(k)[i][z]) for k in ctl if len(out[k])==len(spans(k)) for i,x in enumerate(out[k]) if x['m'+e]>=th and (i if e=='f' else i<len(out[k])-1)];print('  ',e,'margin',th,sum(u),'/',len(u))
  print('control: same number of phrases',same,'/',len(ctl),' boundaries',ok,'/',n)
  for k in miss: print(k,'ours',spans(k),'\n   heard',[(x['f'],x['l'],'m',x['mf'],x['ml'],x['t']) for x in out[k]])
