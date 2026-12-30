"""Which ayah each practice (a1-a3) and guidance (d1-d3) belongs to: the ayah the book prints in ornate brackets after the item.
data/acts.json = {"page":{"k":[a1,a2,a3,d1,d2,d3],"y":[[tops of a1-a3, end],[tops of d1-d3, end]]}}   '' = not certain, the app shows "ยังไม่ระบุอายะฮ์"
python3 tools/ties.py show 57          what is recorded
python3 tools/ties.py empty [1 100]    items still without an ayah
python3 tools/ties.py set 57 a2 2:200  record one (or 2:200-201, or 1:2,1:6, or - to clear). Only after reading the picture: python3 tools/page.py 57"""
import json,sys,re,os
F='data/acts.json';D=json.load(open(F));N=['a1','a2','a3','d1','d2','d3'];a=sys.argv[1:]
def ayat(p): return [x['k'] for x in json.load(open(f'data/q{(p-1)//20}.json'))[str(p)]]
if a[:1]==['show']: print(dict(zip(N,D[a[1]]['k'])),'page has',ayat(int(a[1])))
elif a[:1]==['empty']:
    lo,hi=(int(a[1]),int(a[2])) if len(a)>2 else (1,604);L=[f'{p}:{n}' for p in range(lo,hi+1) for n,k in zip(N,D[str(p)]['k']) if not k];print(len(L),' '.join(L))
elif a[:1]==['set']:
    p,n,k=a[1:4];k='' if k=='-' else k
    if k:
        A=ayat(int(p))
        for q in k.split(','):
            m=re.fullmatch(r'(\d+):(\d+)(?:-(\d+))?',q);assert m,'ayah like 2:200, 2:200-201 or 1:2,1:6'
            assert all(f'{m[1]}:{i}' in A for i in range(int(m[2]),int(m[3] or m[2])+1)),f'not on this page: {A}'
    D[p]['k'][N.index(n)]=k;t='{\n'+',\n'.join(f'"{q}":'+json.dumps(v,separators=(',',':')) for q,v in D.items())+'\n}'
    open(F+'.new','w').write(t);os.replace(F+'.new',F);print('ok',p,n,k or 'cleared')
else: print(__doc__)
