"""What kind of word each word is, for telling how two words differ (twin/tell.js): python3 tools/gram.py <quranic-corpus-morphology-0.4.txt>
Source: Quranic Arabic Corpus (morphology, version 0.4) (C) 2011 Kais Dukes, GNU GPL, http://corpus.quran.com. It may be used in any website if the source is named and linked (it is, among the sources of the notebook); the file itself is not changed or kept here.
out data/gram.json {t:[kinds], a:{ayah: a letter for each word = 0x100 + place in t}}
  a kind is stem;pronoun joined to its end;what is joined before it
  stem  V P|I|C(past, present, command) a|p(done by, done to) form person gender number · N gender number D|I(with al-, with tanween) · R gender number (relative, pointing words) · O gender/number of a word that is a pronoun itself · - nothing known
An ayah whose words are not counted alike in both is left out, and nothing is said of it."""
import re,sys,json,os,collections as C
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..');FN='I II III IV V VI VII VIII IX X XI XII'.split()
W=C.defaultdict(list)
for l in open(sys.argv[1],encoding='utf-8'):
  m=re.match(r'\((\d+):(\d+):(\d+):(\d+)\)\t(\S+)\t(\S+)\t(\S+)',l)
  if m:W[int(m[1]),int(m[2]),int(m[3])].append((m[6],m[7].split('|')))
pgn=lambda s:next((x for x in s if re.fullmatch('[123]?[MF]?[SDP]?',x) and x and x not in('P',)),'')
def kind(seg):
  pre='';stem='-';suf=''
  for tag,f in seg:
    if f[0]=='PREFIX':
      if tag=='DET':pre+='D'
      elif tag in('CONJ','REM','CIRC','RSLT','SUP','CAUS') and f[1][0] in 'wf':pre+=f[1][0]
    elif f[0]=='SUFFIX':
      p=next((x[5:] for x in f if x.startswith('PRON:')),'')
      if p:suf=p
    elif f[0]=='STEM':
      pos=f[1][4:];g=pgn(f[2:])
      if pos=='V':stem='V'+('P' if 'PERF' in f else 'C' if 'IMPV' in f else 'I')+('p' if 'PASS' in f else 'a')+next((str(FN.index(x[1:-1])+1) for x in f if x[0]=='(' and x[1:-1] in FN),'1')+' '+g
      elif pos in('N','ADJ','PN'):stem='N'+g+('I' if 'INDEF' in f else '')
      elif pos in('REL','DEM'):stem='R'+g
      elif pos=='PRON':stem='O'+g
  return stem+';'+suf+';'+pre
A={}
for i in range(31):
  for g in json.load(open(os.path.join(R,f'data/q{i}.json'),encoding='utf-8')).values():
    for a in g:A[a['k']]=len(a['w'])
T={};out={};miss=[]
for k,n in A.items():
  s,v=map(int,k.split(':'));L=[]
  while (s,v,len(L)+1) in W:L.append(kind(W[s,v,len(L)+1]))
  if len(L)!=n:miss.append((k,n,len(L)));continue
  out[k]=''.join(chr(0x100+T.setdefault(x,len(T))) for x in L)
assert len(T)<1700,len(T)
json.dump({'src':'Quranic Arabic Corpus v0.4 (C) Kais Dukes, GPL, http://corpus.quran.com','t':list(T),'a':out},open(os.path.join(R,'data/gram.json'),'w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'))
print(len(T),'kinds',len(out),'ayat, left out',miss,os.path.getsize(os.path.join(R,'data/gram.json'))>>10,'KB')
