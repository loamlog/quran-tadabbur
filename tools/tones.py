"""The grounds of the stories: a colour for each kind of content (data/kinds.json) and a quiet grey for a story whose kind is not known. python3 tools/tones.py prints the line `TNC=` for index.html.
   sky = report about Allah, lilac = commands and prohibitions, rose = report about the created; grey = no kind yet. The colour never changes to tell neighbours apart: two stories of one kind that touch take its two shades in turn, full and pale; the parts for memorising, a breath lighter inside each.
   Worked out in OKLCH, so that the kinds weigh the same on each paper, and checked: the kinds must be told apart in either shade, neighbours must differ, and the ink must stand.
   Tried side by side on the page and left (round 20): all three equally strong (a page of stories was pink from edge to edge), sky for the stories and rose for what is about Allah (cold over whole surahs), duller (kinds ran together when pale) and sage for lilac (green beside pink, which the owner refuses, and the same green as the ayah that is chosen)."""
import math,json
def rgb(L,C,H):
  a,b=C*math.cos(math.radians(H)),C*math.sin(math.radians(H));l,m,s=(L+.3963377774*a+.2158037573*b)**3,(L-.1055613458*a-.0638541728*b)**3,(L-.0894841775*a-1.291485548*b)**3
  return[round(255*(0 if v<0 else 12.92*v if v<=.0031308 else min(1,1.055*v**(1/2.4)-.055)))for v in(4.0767416621*l-3.3077115913*m+.2309699292*s,-1.2684380046*l+2.6097574011*m-.3413193965*s,-.0041960863*l-.7034186147*m+1.707614701*s)]
hx=lambda c:'#%02x%02x%02x'%tuple(c)
# hue of full and of pale, how strong, how much nearer the paper: about Allah, rulings, about the created (half of the Quran, so the thinnest of the three), no kind (the paper itself, a little deeper)
KIND=[((236,230),.88,0),((303,297),.88,0),((14,22),.76,0),((82,82),.36,.3)]
# a paper, its ink, then (lightness, strength) of: full, its lighter part, pale, its lighter part
PAPER={'rose':('#fbf7ee','#1c1916',(.914,.036),(.930,.030),(.951,.022),(.963,.017)),'sepia':('#f4edde','#2b2118',(.872,.038),(.890,.032),(.914,.026),(.930,.020)),'dark':('#1f1b19','#ebe2d6',(.338,.042),(.316,.036),(.278,.029),(.258,.023))}
def make(K=KIND):
  PL={'rose':.976,'sepia':.948,'dark':.226};o={k:[hx(rgb(L+(PL[k]-L)*w,C*c,h))for q,c,w in K for n,h in enumerate(q)for L,C in v[2+n*2:4+n*2]]for k,v in PAPER.items()}
  o['dot']=[hx(rgb(L,C*max(c,.95)if c>.5 else C*c*.6,h))for q,c,_ in K for h,L,C in((q[0],.70,.108),(q[1],.81,.07))];return o
out=make()
def lin(s):return[(v/12.92 if v<=.04045 else((v+.055)/1.055)**2.4)for v in(int(s[i:i+2],16)/255 for i in(1,3,5))]
def lab(s):
  r,g,b=lin(s);l,m,n=[x**(1/3)for x in(.4122214708*r+.5363325363*g+.0514459*b,.2119034982*r+.6806995451*g+.1073969566*b,.0883024619*r+.2817188376*g+.6299787005*b)]
  return(.2104542553*l+.793617785*m-.0040720468*n,1.9779984951*l-2.428592205*m+.4505937099*n,.0259040371*l+.7827717662*m-.808675766*n)
d=lambda a,b:100*math.dist(lab(a),lab(b));Y=lambda s:sum(x*y for x,y in zip((.2126,.7152,.0722),lin(s)))
def ratio(a,b):a,b=sorted((Y(a),Y(b)));return(b+.05)/(a+.05)
def check(o):
  for k,(p,ink,*_) in PAPER.items():
    T=o[k];g=lambda i:min(d(T[a+i],T[b+i])for a in(0,4,8,12)for b in range(0,a,4))
    print('//',k,'kinds, full %.1f, pale %.1f · neighbours of one kind %.1f · parts %.1f · off the paper %.1f · ink %.1f'%(g(0),g(2),min(d(T[i],T[i+2])for i in(0,4,8,12)),min(d(T[i],T[i+1])for i in range(0,16,2)),min(d(t,p)for t in T),min(ratio(t,ink)for t in T)))
if __name__=='__main__':
  check(out);print('TNC='+json.dumps(out,separators=(',',':')))
