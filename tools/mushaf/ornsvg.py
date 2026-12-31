"""Printed ornament (quran-ws/quran-assets), recoloured only. V='sage' or 'print'."""
import re,json,sys
A='/tmp/gh/qa/assets/';H='hafs-kfqc-1441'
def read(f): return open(A+f).read()
def body(s): return re.sub(r'<metadata>.*?</metadata>','',re.search(r'<svg[^>]*>(.*)</svg>',s,re.S).group(1),flags=re.S)
def vb(s): return [float(x) for x in re.search(r'viewBox="([^"]+)"',s).group(1).split()]
def tone(s,m):
  for a,b in m.items(): s=s.replace(f'"{a}"',f'"{b}"')
  return s
def ramp(s,dark,light):
  L=re.findall(r'stop-color="(#[0-9a-f]+)"',s);l=lambda c:int(c[1:3],16)*.3+int(c[3:5],16)*.59+int(c[5:7],16)*.11
  if not L: return s
  a,b=min(map(l,L)),max(map(l,L));h=lambda x:[int(x[i:i+2],16) for i in(1,3,5)]
  return re.sub(r'stop-color="(#[0-9a-f]+)"',lambda q:'stop-color="#%02x%02x%02x"'%tuple(round(p+(r-p)*((l(q.group(1))-a)/(b-a or 1))) for p,r in zip(h(dark),h(light))),s)
def dig(num,cx,base,sc,sp):
  g=[];w=0
  for c in str(num):
    s=read(f'page-numbers/{H}/digit-{c}.svg');v=vb(s);g.append((w,body(s)));w+=v[2]*sc+sp
  w-=sp;return ''.join(f'<g transform="translate({cx-w/2+x:.3f} {base-7.85*sc:.3f}) scale({sc})">{b}</g>' for x,b in g),w
def page_no(n):
  b,w=dig(n,0,7.85,1,-.555);return f'<svg viewBox="{-w/2:.2f} 0 {w:.2f} 8" style="width:{w/15*1.25:.3f}em;height:{8/15*1.25:.3f}em" aria-hidden="true">{b}</svg>'
LB={l['id']:l for l in json.load(open(A+f'margin-marks/{H}/labels.json'))['labels']}
def mark(kind,n):
  l=LB[kind];s=read(f'margin-marks/{H}/'+l['file']);w,h=l['view_box'];b=body(s)
  for q in l.get('number_slots',[]): b+=dig(n[q['number']],q['center_x'],q['baseline'],q['scale'],q['digit_spacing'])[0]
  sx,sy,sw,sh=1.9563,40.3613,21.6782,19.2774;k=min(sw*.86/w,sh*.9/h,.93)
  return f'<svg viewBox="0 0 25.5907 100" aria-hidden="true"><use href="#o-mg"/><g transform="translate({sx+sw/2-w*k/2:.3f} {sy+sh/2-h*k/2:.3f}) scale({k:.4f})">{b}</g></svg>'
def number(n):
  s=read(f'ayah-numbers/{H}/number-{n:03}.svg');v=vb(s);k=min(100/17,43/v[2]);return f'<g id="n{n}" transform="translate({38.55-v[2]*k/2:.2f} {50.6-v[3]*k/2:.2f}) scale({k:.3f})">{body(s)}</g>'
def defs(nums,V='sage'):
  h=body(read('surah-headers/warsh-kfqc-1440/color.svg'));f=body(read('margin-frames/warsh-kfqc-1440/color.svg'));m=body(read('ayah-markers/sousi-kfqc-1437/color.svg'))
  if V=='sage':
    h=ramp(tone(h,{'#fff':'#fffaf5','#ecd6dd':'#f7e6e4','#a6dbf9':'#cfdac6','#e9b1c2':'#e7b9bf','#b4b5b7':'#dcc8a8','#54bbf0':'#9fb597','#4c454a':'#8a5a63'}),'#c06f80','#e9a9b3')
    f=ramp(tone(f,{'#ffffff':'#fffaf5','#f5e4e9':'#f7e6e4','#e8afbf':'#e7b9bf','#d9d9d9':'#dcc8a8','#323235':'#8a5a63'}),'#c06f80','#e9a9b3')
  m=tone(m,{'#fff':'#fffaf5','#fcd0bf':'#f3cfcb','#edc3b4':'#e7b9bf','#013e70':'#b0606f','#6b6a6b':'#8a5a63'})
  bas=body(read(f'basmalas/{H}/basmala.svg'));d=re.search(r' d="([^"]+)"',bas).group(1);c=re.findall(r'M[^M]+',d);al={2,3,7,14,15,23,24,33}
  bs={18,21,22,32,35,37};part=lambda S,st='':f'<path fill-rule="evenodd"{st} d="{"".join(x for i,x in enumerate(c) if i in S)}"/>'
  bas=part(bs)+part(al,' style="fill:var(--alc,currentColor)"')+part(set(range(len(c)))-bs-al,' style="fill:var(--asc,currentColor)"')
  return '<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>'+''.join(f'<g id="o-{k}">{v}</g>' for k,v in(('ban',h),('mg',f),('mk',m),('bas',bas)))+''.join(map(number,nums))+'</defs></svg>'
