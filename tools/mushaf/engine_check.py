#!/usr/bin/env python3
"""Compare data/q*.json with the word files of Quran Engine: ayat, pages, word counts, every sign.
First: mkdir -p /tmp/qe/d; cd /tmp/qe/d; seq -f %03g 1 604 | xargs -P 16 -I{} curl -sfO https://cdn.quran.ws/qvp/v0.9.0/{}.words.json
Run from the repo root. Reports only; never changes the text."""
import json,glob,os,sys,unicodedata
D=sys.argv[1] if len(sys.argv)>1 else '/tmp/qe/d'
ours,pg,eng,ep={},{},{},{}
for f in glob.glob('data/q[0-9]*.json'):
    for p,ay in json.load(open(f)).items():
        for a in ay: ours[a['k']]=[w[0] for w in a['w']];pg[a['k']]=int(p)
F=sorted(glob.glob(D+'/*.words.json'));assert len(F)==604,len(F)
for f in F:
    for k,v in json.load(open(f)).items():
        s,a,w=k.split(':');eng.setdefault(s+':'+a,{})[int(w)]=v['qpc'];ep.setdefault(s+':'+a,set()).add(int(os.path.basename(f)[:3]))
# same tanween signs under two code points; rub el hizb sign is a decoration in the engine
T=str.maketrans({'\u08f0':'\u0657','\u08f1':'\u065e','\u08f2':'\u0656','\u00a0':'',' ':'','\u06de':''})
N=lambda t:unicodedata.normalize('NFC',t.translate(T))
bad=[k for k in ours if len(ours[k])!=len(eng[k])]
print('ayat',len(ours),len(eng),'words',sum(map(len,ours.values())),sum(map(len,eng.values())))
print('page differs',[k for k in ours if ep[k]!={pg[k]}])
print('word count differs',[(k,len(ours[k]),len(eng[k])) for k in bad])
print('whole ayah differs where the count differs',[k for k in bad if N(''.join(ours[k]))!=N(''.join(eng[k][i] for i in sorted(eng[k])))])
print('sign differs',[(k,i+1,w,eng[k][i+1]) for k in ours if k not in bad for i,w in enumerate(ours[k]) if N(w)!=N(eng[k][i+1])])
