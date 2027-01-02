"""data/find-m.json: the tafsir and the footnotes of the translation in one small file, so that searching them does not fetch the whole of data/q*.json.

python3 tools/find.py         write it (after tools/tafsir.py, or any change to data/q*.json)
python3 tools/find.py check   say whether it still holds exactly what data/q*.json holds; write nothing

A row is [first ayah, last ayah, tafsir, [[ayah, footnotes joined by a line break], ...]]. Ayat that share one tafsir are one row. Copied as it is, never respelt."""
import json,sys
A=[a for i in range(31) for p,l in sorted(json.load(open(f'data/q{i}.json',encoding='utf-8')).items(),key=lambda x:int(x[0])) for a in l]
assert len(A)==6236
# data/th.json: the translation of each ayah as it stands, footnote marks and all, for the page of a word
T=json.dumps({a['k']:a['th'] for a in A},ensure_ascii=False,separators=(',',':'))
o=[]
for a in A:
    f=[[a['k'],'\n'.join(x[1] for x in a['f'])]] if a['f'] else []
    if o and o[-1][2]==a['m'] and o[-1][0].split(':')[0]==a['k'].split(':')[0]: o[-1][1]=a['k'];o[-1][3]+=f
    else: o.append([a['k'],a['k'],a['m'],f])
s=json.dumps(o,ensure_ascii=False,separators=(',',':'))
if sys.argv[1:]==['check']:
    ok=open('data/find-m.json',encoding='utf-8').read()==s and open('data/th.json',encoding='utf-8').read()==T;print('same as data/q*.json' if ok else 'DIFFERENT: run python3 tools/find.py');sys.exit(not ok)
open('data/find-m.json','w',encoding='utf-8').write(s);open('data/th.json','w',encoding='utf-8').write(T);print(len(o),'rows',len(s.encode())//1024,'KB')
