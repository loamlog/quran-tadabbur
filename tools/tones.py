"""The grounds of the stories: three colours in turn (rose, sky, lilac), nothing for a reader to learn. python3 tools/tones.py prints the line `TNC=` for index.html.
   One story one colour; the stories inside it take two shades of it in turn, full and pale (the step that is seen); the parts inside those, a breath deeper and lighter.
   Worked out in OKLCH, so that the three weigh the same on each paper, and checked: what touches must differ, and the ink must stand."""
import math,json
def rgb(L,C,H):
  a,b=C*math.cos(math.radians(H)),C*math.sin(math.radians(H));l,m,s=(L+.3963377774*a+.2158037573*b)**3,(L-.1055613458*a-.0638541728*b)**3,(L-.0894841775*a-1.291485548*b)**3
  return[round(255*(0 if v<0 else 12.92*v if v<=.0031308 else min(1,1.055*v**(1/2.4)-.055)))for v in(4.0767416621*l-3.3077115913*m+.2309699292*s,-1.2684380046*l+2.6097574011*m-.3413193965*s,-.0041960863*l-.7034186147*m+1.707614701*s)]
hx=lambda c:'#%02x%02x%02x'%tuple(c)
# rose, sky, lilac; the second shade leans away from the colour that comes next, so a border is never muddled
HUE=[(8,22),(236,222),(304,290)]
# a paper, its ink, then (lightness, strength) of: full deeper, full lighter, pale deeper, pale lighter
PAPER={'rose':('#fbf7ee','#1c1916',(.918,.032),(.937,.025),(.960,.018),(.973,.011)),'sepia':('#f4edde','#2b2118',(.877,.034),(.897,.028),(.924,.020),(.941,.013)),'dark':('#1f1b19','#ebe2d6',(.338,.038),(.313,.032),(.275,.022),(.253,.015))}
out={k:[hx(rgb(L,C,h))for q in HUE for n,h in enumerate(q)for L,C in v[2+n*2:4+n*2]]for k,v in PAPER.items()}
out['dot']=[hx(rgb(L,C,h))for q in HUE for h,L,C in((q[0],.72,.105),(q[1],.83,.065))]
def lin(s):return[(v/12.92 if v<=.04045 else((v+.055)/1.055)**2.4)for v in(int(s[i:i+2],16)/255 for i in(1,3,5))]
def lab(s):
  r,g,b=lin(s);l,m,n=[x**(1/3)for x in(.4122214708*r+.5363325363*g+.0514459*b,.2119034982*r+.6806995451*g+.1073969566*b,.0883024619*r+.2817188376*g+.6299787005*b)]
  return(.2104542553*l+.793617785*m-.0040720468*n,1.9779984951*l-2.428592205*m+.4505937099*n,.0259040371*l+.7827717662*m-.808675766*n)
d=lambda a,b:100*math.dist(lab(a),lab(b));Y=lambda s:sum(x*y for x,y in zip((.2126,.7152,.0722),lin(s)))
def ratio(a,b):a,b=sorted((Y(a),Y(b)));return(b+.05)/(a+.05)
if __name__=='__main__':
  for k,(p,ink,*_) in PAPER.items():
    T=out[k];part=min(d(T[i],T[i+1])for i in range(0,12,2));sub=min(d(T[i+a],T[i+b])for i in(0,4,8)for a in(0,1)for b in(2,3));nxt=min(d(T[i+j],T[(i+4)%12])for i in(0,4,8)for j in range(4))
    print('//',k,'part %.1f · story inside %.1f · next story %.1f · off the paper %.1f · ink %.1f'%(part,sub,nxt,min(d(t,p)for t in T),min(ratio(t,ink)for t in T)))
  print('TNC='+json.dumps(out,separators=(',',':')))
