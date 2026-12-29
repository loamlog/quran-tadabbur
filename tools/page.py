"""python3 tools/page.py 22 23 ...  -> /tmp/tr/22.png ... (one reading image per page: stops 1-7 right-hand column, vocabulary / practice / guidance beside them)
python3 tools/page.py 22 s3        -> only stop 3, enlarged 2.5x   (also v, a, d)"""
import json,base64,io,sys,os,re
from PIL import Image
B=json.load(open('data/meta.json'))['box'];O='/tmp/tr';os.makedirs(O,exist_ok=True)
def parts(p):
    b=json.load(open(f'bk/{(p-1)//10}.json'))[(p-1)%10]
    im=Image.open(io.BytesIO(base64.b64decode(b.split(',')[-1]))).convert('RGB')
    L,S,h=B[str(p)];tx=118 if L else 548;mx=702 if L else 80
    c=lambda x,y,w,hh:im.crop((x,y,x+w,y+hh))
    r={f's{i+1}':c(tx,S[2*i],574,S[2*i+1]-S[2*i]) for i in range(7)}
    r['v']=c(mx,h[0]+31,460,h[1]-h[0]-41);r['a']=c(mx-4,h[1]+31,466,h[2]-h[1]-37);r['d']=c(mx-4,h[2]+31,466,1722-h[2]-31)
    return r
def stack(l):
    w=max(i.width for i in l);W=Image.new('RGB',(w,sum(i.height+8 for i in l)),'white');y=0
    for i in l: W.paste(i,(0,y));y+=i.height+8
    return W
a=sys.argv[1:]
if len(a)==2 and re.fullmatch(r's[1-7]|[vad]',a[1]):
    i=parts(int(a[0]))[a[1]];i=i.resize((i.width*5//2,i.height*5//2),Image.LANCZOS);f=f'{O}/{a[0]}-{a[1]}.png';i.save(f);print(f)
else:
    for p in map(int,a):
        r=parts(p);R=stack([r[f's{i}'] for i in range(1,8)]);L=stack([r['v'],r['a'],r['d']])
        W=Image.new('RGB',(L.width+R.width+12,max(L.height,R.height)),'white');W.paste(L,(0,0));W.paste(R,(L.width+12,0));f=f'{O}/{p}.png';W.save(f);print(f,W.size)
