import sys;sys.path.insert(0,"/tmp/s2");import ornsvg as O,names as N
NM=N.find()
import json as J
AS={(k,j+(1 if k in N.MERGE and j>N.MERGE[k] else 0)):n for k,v in J.load(open('/tmp/s2/asma.json')).items() for j,n in v}
import json,sqlite3,glob,base64
from collections import defaultdict
PG=[1,2,3,4,21,22,121,122,175,176,187,188,547,548,603,604]
b=lambda f:base64.b64encode(open(f,'rb').read()).decode()
F=[(f'p{p}',f'/tmp/v/p{p}.woff2') for p in PG]+[('sn','/tmp/h/surah-name-v4.woff2'),('hs','/tmp/h/header-surah-name.woff2'),('hj','/tmp/h/header-juz.woff2'),('q','/home/claude/quran-tadabbur/qpc.woff2')]
css='\n'.join(f'@font-face{{font-family:{n};src:url(data:font/woff2;base64,{b(f)}) format("woff2")}}' for n,f in F)
W=json.load(open(glob.glob('/tmp/qx/*.json')[0]));W={int(w['id']):w for w in W.values()}
api={v['verse_key']:v for c in json.load(open('/tmp/w/api/all.json')).values() for v in c}
last={k:len([1 for w in v['words']]) for k,v in api.items()}
cnt=defaultdict(int)
for w in W.values(): cnt[f"{w['surah']}:{w['ayah']}"]+=1
order=list(api);prev={k:order[i-1] if i else None for i,k in enumerate(order)}
order=sorted(api,key=lambda k:tuple(map(int,k.split(':'))));prev={k:order[i-1] if i else None for i,k in enumerate(order)}
meta=json.load(open('/home/claude/quran-tadabbur/data/meta.json'))
db=sqlite3.connect(glob.glob('/tmp/qx/*.db')[0]);pages=[]
saj={k for k,v in {}.items()}
Q={}
for p in PG:
  for l in json.load(open(f'/tmp/q4/package/pages/{p:03}.json'))['lines']:
    for w in l['words']:
      if w['text']=='#1969': saj.add(w['verse_key'])
ar=lambda x:''.join('٠١٢٣٤٥٦٧٨٩'[int(c)] for c in str(x))
for p in PG:
  L=[];M=[];first=None
  for ln,t,c,a,z,s in db.execute('select line_number,line_type,is_centered,first_word_id,last_word_id,surah_number from pages where page_number=? order by line_number',(p,)):
    if t=='surah_name': L.append({'t':'s','s':int(s)});first=first or int(s)
    elif t=='basmallah': L.append({'t':'b'})
    else:
      ws=[]
      for i in range(int(a),int(z)+1):
        w=W[i];k=f"{w['surah']}:{w['ayah']}";n=int(w['word']);end=n==cnt[k];first=first or int(w['surah'])
        ws.append([k,n,1 if end else 0,w['text'].replace(' ','')])
        v=api[k]
        if n==1:
          q=api[prev[k]] if prev[k] else None
          if q is None or q['rub_el_hizb_number']!=v['rub_el_hizb_number']:
            r=(v['rub_el_hizb_number']-1)%4;hz=v['hizb_number']
            if q is None or q['juz_number']!=v['juz_number']: m=[O.mark('juz',{'juz':v['juz_number'],'hizb':hz}),f"ญุซ {v['juz_number']} ฮิซบ์ {hz}"]
            elif r==0: m=[O.mark('hizb',{'hizb':hz}),f'ฮิซบ์ {hz}']
            else: m=[O.mark(['','rubu_al_hizb','nisf_al_hizb','thalathat_arba_al_hizb'][r],{'hizb':hz}),f"{['','1/4','1/2','3/4'][r]} ฮิซบ์ {hz}"]
            if p>1: M.append([ln-1]+m)
        if end and k in saj: M.append([ln-1,O.mark('sajdah',{}),'สัจญ์ดะฮ์'])
      L.append({'t':'a','c':c,'w':ws})
  fk=[w[0] for l in L if l['t']=='a' for w in l['w']][0]
  from fontTools.ttLib import TTFont
  t=TTFont(f'/tmp/v/p{p}.woff2');cm=t.getBestCmap();mw=max(sum(t['hmtx'][cm[ord(c)]][0] for w in l['w'] for c in w[3]) for l in L if l['t']=='a')/2500
  k=round(min(16.19/mw,1.03),4) if p>2 else 1
  for l in L:
    if l['t']=='a':
      for w in l['w']:
        if (w[0],w[1]) in AS:
          ad=[t['hmtx'][cm[ord(c)]][0] for c in w[3]];q=max(x for x,a in enumerate(ad) if a>0);w.append(w[3][:q]+'<s class="as">'+w[3][q]+'</s>'+w[3][q+1:]);w.append(AS[w[0],w[1]])
        if (w[0],w[1]) in NM: w.append(N.html(t,w[3],NM[w[0],w[1]]))
  ss=[first]+[l['s'] for l in L if l['t']=='s' and l['s']!=first]
  pages.append({'p':p,'n':O.page_no(p),'ss':ss,'k':k,'j':api[fk]['juz_number'],'s':first,'l':L,'m':M})
  print(p,'juz',pages[-1]['j'],'surah',first,'lines',len(L),[x[0:1]+x[2:] for x in M])
import sys;sys.path.insert(0,'/tmp/s2');import ornsvg as O
bas=[W[i]['text'] for i in range(1,5)]
D={'pages':pages,'bas':bas,'sur':[None]+meta['sur'] if len(meta['sur'])==114 else meta['sur']}
h=open('/tmp/s2/tpl2.html').read().replace('/*FONTS*/',css).replace('/*DEFS*/',json.dumps(O.defs(sorted({int(w[0].split(':')[1]) for P in pages for l in P['l'] if l['t']=='a' for w in l['w']}),sys.argv[1] if len(sys.argv)>1 else 'sage'))).replace('/*DATA*/',json.dumps(D,ensure_ascii=False,separators=(',',':')))
open(sys.argv[2] if len(sys.argv)>2 else '/tmp/s2/mushaf-sample.html','w').write(h);print(len(h)//1024,'KB',D['sur'][1])
