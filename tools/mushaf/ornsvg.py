import re,colorsys,json
from fontTools.ttLib import TTFont
A='/tmp/gh/qa/assets/'
def mix(a,b,t):
  h=lambda x:[int(x[i:i+2],16) for i in(1,3,5)];return '#%02x%02x%02x'%tuple(round(p+(q-p)*t) for p,q in zip(h(a),h(b)))
def lum(c):
  c=c.lstrip('#');c=c if len(c)==6 else ''.join(x*2 for x in c);r,g,b=[int(c[i:i+2],16)/255 for i in(0,2,4)];return .3*r+.59*g+.11*b
def load(f,m,lo,hi):
  s=open(A+f).read();vb=re.search(r'viewBox="([^"]+)"',s).group(1);s=re.sub(r'<metadata>.*?</metadata>','',s,flags=re.S)
  L=[lum(x) for x in re.findall(r'stop-color="(#[0-9a-f]+)"',s)];a,b=min(L),max(L)
  s=re.sub(r'stop-color="(#[0-9a-f]+)"',lambda q:'stop-color="%s"'%mix(lo,hi,(lum(q.group(1))-a)/(b-a or 1)),s)
  un=set(re.findall(r'fill="(#[0-9a-f]+)"',s))-set(m);print(f,'unmapped',un)
  s=re.sub(r'fill="(#[0-9a-f]+)"',lambda q:'fill="%s"'%m.get(q.group(1),q.group(1)),s)
  return vb,re.search(r'<svg[^>]*>(.*)</svg>',s,re.S).group(1)
def orn():
  ban=load('surah-headers/hafs-kfqc-1441/color.svg',{'#ddedd2':'#fdf7f3','#b7d9a2':'#f7e3e2','#44a338':'#e9c3c8','#37872b':'#dba9b2','#231f20':'#9c5f6e'},'#d08c9b','#fdf1ef')
  vb,b=load('ayah-markers/hafs-kfqc-1441/color.svg',{'#dcecd0':'#fdf3ef','#48a13e':'#e6bcc2','#231f20':'#8f5563'},'#cf8998','#f3d3d4')
  return ban,(vb,b)
