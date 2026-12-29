"""python3 tools/build.py        check src/tr/*.txt and merge them into data/tr.json (nothing is written if anything fails)
python3 tools/build.py check  check only
python3 tools/build.py next   how many pages are done, and the next one
python3 tools/build.py show 5 one finished page, to see the style
python3 tools/build.py ayat 22 the ayat on a page with their Thai translation

src/tr/022-026.txt, one item a line:
#22
v ARABIC=Thai                         every word in the book's table
s 2:142|explanation|S 70|question     seven; source letter from SRC (or the full name) then vol/page or page
a practice                            three
d guidance                            three
short codes in Thai text: @ allah, ~ quran, ^ ayah, & 'the Most High', * 'the Most Pure' (a * with a space on each side stays *)"""
import json,re,glob,sys,os
SRC=dict(Q='อัลกุรฏุบีย์',T='อิบนุตัยมียะฮ์',K='อิบนุกะษีร',S='อัซเซียะอ์ดีย์',J='อิบนุญุซัยย์',A='อัลอาลูซีย์',B='อัลบิกออีย์',R='อัฏเฏาะบะรีย์',U='อิบนุอาชูร',G='อัลบะเฆาะวีย์',M='อิบนุลก็อยยิม',Y='อิบนุอะฏียะฮ์',N='อัชชันกีฏีย์',W='อัชเชากานีย์')
CODE={'@':'อัลลอฮ์','~':'อัลกุรอาน','^':'อายะฮ์','&':'ผู้ทรงสูงส่ง','*':'ผู้ทรงมหาบริสุทธิ์'}
def X(s):
    s=s.replace(' * ',' \u2055 ')
    for a,b in CODE.items(): s=s.replace(a,b)
    return s.replace('\u2055','*').strip()
old=json.load(open('data/tr.json'));done={x['p']:x for x in old};Q={}
def ayat(p):
    f=(p-1)//20
    if f not in Q: Q[f]=json.load(open(f'data/q{f}.json'))
    return Q[f][str(p)]
cmd=sys.argv[1] if len(sys.argv)>1 else ''
miss=[p for p in range(1,605) if p not in done]
if cmd=='next': print(f'done {len(done)}/604, next {miss[0] if miss else "-"}, left {len(miss)}');sys.exit()
if cmd=='show': print(json.dumps(done[int(sys.argv[2])],ensure_ascii=False,indent=0));sys.exit()
if cmd=='ayat':
    for a in ayat(int(sys.argv[2])): print(a['k'],a['th'])
    sys.exit()
new={};err=[]
for f in sorted(glob.glob('src/tr/*.txt')):
    c=None
    for n,l in enumerate(open(f,encoding='utf-8'),1):
        l=l.rstrip('\n');at=f'{os.path.basename(f)}:{n}'
        if not l.strip(): continue
        if l[0]=='#':
            p=int(l[1:])
            if p in new: err.append((at,'page twice',p))
            c=new[p]=dict(p=p,v=[],s=[],a=[],d=[],k=[]);continue
        if c is None or l[1:2]!=' ' or l[0] not in 'vsad': err.append((at,'unknown line',l[:40]));continue
        k,r=l[0],l[2:]
        if k=='v':
            if r.count('=')!=1: err.append((at,'v needs one ='));continue
            a,b=r.split('=');c['v'].append([a.strip(),X(b)])
        elif k=='s':
            z=r.split('|')
            if len(z)!=4: err.append((at,'s needs 4 parts',len(z)));continue
            m=re.fullmatch(r'(.+?)\s+([\d٠-٩/\-,: ]+)',z[2].strip())
            if not m: err.append((at,'source',z[2]));continue
            c['k'].append(z[0].strip());c['s'].append([X(z[1]),SRC.get(m[1],m[1])+(' ' if '/' in m[2] else ' หน้า ')+m[2],X(z[3])])
            keys={a['k'] for q in (c['p']-1,c['p'],c['p']+1) if 0<q<605 for a in ayat(q)}
            m=re.fullmatch(r'(\d+):(\d+)(?:-(\d+))?',z[0].strip())
            if not m: err.append((at,'ayah',z[0]))
            else:
                a,b=int(m[2]),int(m[3] or m[2])
                if b<a or any(f'{m[1]}:{i}' not in keys for i in range(a,b+1)): err.append((at,'ayah not near this page',z[0]))
        else: c[k].append(X(r))
for p,x in new.items():
    n=(len(x['s']),len(x['a']),len(x['d']))
    if n!=(7,3,3): err.append((p,'need 7 s, 3 a, 3 d',n))
    if not x['v']: err.append((p,'no vocabulary'))
    if any(not t for t in [y for v in x['v'] for y in v]+[y for s in x['s'] for y in s]+x['a']+x['d']): err.append((p,'empty text'))
    if re.search('ฮฺ',json.dumps(x,ensure_ascii=False)): err.append((p,'use ฮ์ not ฮฺ'))
    if p in done and done[p]!=x: print('note: page',p,'replaces the text already there')
if err: print(*err,sep='\n');sys.exit('NOT WRITTEN')
if cmd!='check':
    done.update(new);t='[\n'+',\n'.join(json.dumps(done[p],ensure_ascii=False,separators=(',',':')) for p in sorted(done))+'\n]'
    json.loads(t);open('data/tr.json.new','w',encoding='utf-8').write(t);os.replace('data/tr.json.new','data/tr.json')
print('ok, source pages',len(new),'total',len(done),'/604')
