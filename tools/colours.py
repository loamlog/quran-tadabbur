"""Which of the app's four colours each story takes -> data/colours.json. python3 tools/colours.py writes it, python3 tools/colours.py list prints every story with its colour and why.

   Four colours are this app's own way of helping a reader remember (owner, 2 Jan 2027); no scholar laid down these four, and the app says so. The three kinds that do come from a book (data/kinds.json, docs/kinds-check.md) stand apart and are not changed by anything here.
     t sky   Allah, His oneness, and what is believed: revelation, messengership, the unseen, decree
     r lilac commands, prohibitions, permissions, how a duty is done
     n rose  stories and news: prophets, peoples, what happened, the hereafter and its reward
     h sage  character, purifying the soul, the deeds of the heart
   Where a colour comes from ("by"):
     title   the words of the story's title, by way of data/kinds.json
     read    Claude weighed the title and what the ayat of the story are mainly about against WHY below. A draft to be corrected, looked over by nobody. "?" marks the ones to ask a scholar about first
     book    data/kinds-own.json of the owner, which names its book; it wins over both
   A story that has no title in the owner's map gets no colour: the paper stays as it is. One main colour shows; the others it touches are kept in "also"."""
import json,os,sys
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..');J=lambda p:json.load(open(os.path.join(R,p)))
WHY={
 'T1':'ยืนยันเตาฮีดหรือโต้แย้งการตั้งภาคี','T2':'สัจธรรมของอัลกุรอานและวะห์ยู','T3':'การเป็นเราะซูลและภารกิจของท่าน','T4':'สิ่งเร้นลับ การกำหนด และสัญญาณในการสร้าง',
 'R1':'คำสั่งใช้ ข้อห้าม ข้ออนุญาต หรือวิธีปฏิบัติ',
 'N1':'เล่าถึงกลุ่มคนและท่าทีของพวกเขา','N2':'ข่าวของโลกหน้าและผลตอบแทน','N3':'เหตุการณ์ในยุคของท่านนบี','N4':'นบีและประชาชาติก่อนหน้า',
 'H1':'คุณลักษณะที่ถูกชมเชย','H2':'นิสัยที่ถูกตำหนิเพื่อให้ขัดเกลา','H3':'ความอดทน กำลังใจ และคำแนะนำ','H4':'การงานของหัวใจ เช่น ตักวา การมอบหมาย การสำนึก การขอ'}
# ayah the story begins at, why, what else it touches, ? = ask first
READ='''
1:5 T1 h|1:6 H4 n ?|2:1 H1 t|2:6 N1|2:8 N1 h|2:21 T1 n|2:122 N4|2:153 H3|2:159 T1|2:168 R1 h|2:261 R1 h|2:284 T1 h|3:8 H4|3:28 R1|3:60 T1 n|3:65 N1 t|3:86 N1|3:98 R1 hn ?|3:130 H1 r|3:142 N3 h ?|3:159 H1|3:175 H4|3:187 N1|3:191 H1 t
4:1 T1 h ?|4:2 R1|4:37 H2|4:44 N1|4:58 R1 h|4:60 N1 r|4:71 R1 n|4:85 R1 h|4:88 R1 n|4:92 R1|4:94 R1 h|4:114 T1 h|4:127 R1|4:137 N1|4:150 N1 t|4:153 N1 n|4:163 T3|5:7 H4 r ?|5:12 N1|5:35 H4|5:41 N1 h|5:59 T1 n|5:77 N1|5:101 R1|5:109 N2
6:4 N1 t|6:20 N1|6:33 H3|6:40 T1|6:48 T3|6:84 N4|6:91 T2|6:109 N1|6:112 T2 n ?|6:118 R1|6:122 N1 t|7:172 T1|7:189 T1|7:199 H1|8:1 H1 r|8:30 N1|8:48 N3|8:55 N1 r|8:60 R1|8:67 R1|8:72 R1 h|9:1 R1|9:8 N1 r|9:16 R1 h|9:34 H2 n ?|9:36 R1|9:42 N1|9:73 N1 r|9:104 H4 r|9:120 R1 h
10:1 T2|10:11 H2|10:15 T2|10:21 H2|10:31 T2|10:57 T2 h|10:65 T1|10:94 T2|11:1 T2|11:9 H2|11:12 H3|11:13 T2|11:15 N2|11:120 H3|12:1 T2|12:105 N1 t|12:111 N4 t|13:17 T2|13:26 T4 h|13:30 T3|13:31 T2|13:38 T3|13:40 H3 t|14:1 T2|14:18 N2|14:22 N2|14:24 T1 h|14:31 R1|15:1 T2 n|15:87 H3 t
16:35 T1 n|16:43 T3|16:45 N2|16:49 T1|16:56 T1|16:90 R1 h|16:98 T2|16:124 H3 r|17:41 T1|17:71 N2|17:73 H3 r|17:90 T3 n|17:105 T2|18:1 T2|18:28 H3|18:45 H4|18:50 N1|18:100 N2 t|19:77 N1|20:114 T2|21:9 N2 ?|21:34 N1|21:107 T3|22:8 N1 t|22:17 N2|22:25 R1|22:30 R1 h|22:38 R1|22:49 T3|22:52 T3|22:67 T1|22:73 T1|22:77 R1
23:1 H1|23:51 N4|23:57 H4|23:93 H3|23:115 T1 n|24:39 N2|24:47 N1|24:51 N1 h|24:55 N3 r|25:3 T1|25:7 T3|25:17 N2|25:21 N2|25:30 T3 h|25:41 N1 h|25:63 H1|26:1 N1 t|26:192 T2|26:213 T3 h|27:1 T2|27:89 N2 h|28:47 N1|28:51 N1|28:57 N1|28:85 T2|29:1 H3|29:10 N1|29:41 T1|29:46 T2 r ?|29:61 T1|29:64 H4 t
30:8 T4 n|30:28 T1|30:33 T1 h|30:42 N4 h|30:54 T4|31:1 T2 h|32:1 T2|32:18 N2|33:1 H4 r|33:7 T3|33:21 H1 n|33:25 N3|33:35 H1|33:36 R1 n|33:45 T3|33:56 R1|33:69 H4 r|33:72 H4 ?|34:22 T1|34:29 N2|34:34 N1|34:36 T4 h|34:40 T1|35:15 T1 h|35:18 T2 h ?|35:29 T2 n|36:1 T2|36:45 N1|36:69 T3|36:74 T1|37:50 N2|37:149 T1|37:167 N1|37:171 T3
38:1 T1|38:27 N2 t ?|38:65 T3|38:86 T2|39:6 T4 h|39:9 H1|39:11 H4 t|39:27 T1|39:32 N2|39:38 T1|39:41 T2|39:42 T4|39:45 T1|39:49 H2|39:57 N2|39:60 N2 t|40:7 T4|40:10 N2|40:51 T3 h|40:77 H3 t|40:82 N4|41:1 T2|41:5 N1 t|41:33 H1|41:40 T2|41:45 N4|41:49 H2|41:53 T2|42:1 T2|42:7 T2|42:9 T1 h|42:13 T3 r|42:51 T2
43:1 T2|43:15 T1|43:29 N1 h|44:1 T2|44:58 T2|45:7 N1|45:23 H2 t|46:1 T1|46:6 T3|46:19 N2|47:7 N1|47:15 N2|47:20 N1 h|48:27 N3|48:29 H1|49:6 H1 r|49:13 H1|49:14 H4 t|52:17 N2|52:29 T3|52:48 H3|53:1 T2|53:19 T1|56:27 N2|56:75 T2|56:88 N2|57:20 H4|57:22 T4 h|57:25 T3|58:5 N2|58:8 R1 h|59:8 H1 n|59:11 N1|59:18 H4 t|60:7 R1
61:10 R1 h ?|62:5 N1|63:1 N1|63:9 H4 r|64:5 N4|64:11 H4 r|65:8 N4|66:1 N3 r|66:6 H4 r|66:9 R1|66:10 N4|67:16 T4 n|68:1 H1 t|68:8 H2|68:35 N2 t|69:38 T2|70:19 H2|70:22 H1|72:8 N1|72:18 T1|73:1 R1 h|74:1 R1 h|74:11 N3|74:54 T2|75:16 T2|76:1 T4 h|76:23 H3|80:1 H3 n|80:11 T2|81:15 T2|81:26 T2|82:6 H2 t|82:9 T4|84:16 N2|85:21 T2|86:11 T2|86:15 N1|87:9 H4
88:21 T3|89:1 N4|89:15 H2|90:1 H2|91:1 H4 t|92:1 H4|92:5 H1|93:1 H3|94:1 H3 t|95:1 T4 n ?|96:6 H2|96:9 N3|97:1 T2|98:1 T3|98:6 N2|100:1 H2|103:1 H1|109:1 T1|110:1 N3 h|113:1 H4 t|114:1 H4 t'''
# the title names two kinds, or its words point to one kind while the ayat are mainly about another: weighed again, one by one
AGAIN='''
4:131 T1 r|6:12 T1 n|7:158 N4 t|8:42 N3 r|11:5 T4 n|14:28 N2 t|16:112 N4 t|17:23 R1 th|24:35 T1 h|34:10 N4 t|41:47 T4 n|47:4 R1 n|47:19 T1 r|53:42 T4 n|60:10 R1 n|71:13 N4 t|77:15 T4 n
3:31 H4 nt|5:32 R1 n|7:180 T1 n ?|27:79 H4 r|31:12 H3 n ?|35:5 H4 r|39:53 H4 t|49:1 H1 r|49:9 H1 r|51:47 T4 h|57:16 H4 n|67:28 T4 n|68:48 H3 rn'''
# the colour of the title stands; what else the story is about
ALSO='4:31 h|17:26 h|33:41 h|46:15 h|57:7 h|61:1 h|96:1 t|102:1 h|104:1 h|107:1 h|3:180 h|3:185 h|41:30 h|42:37 h|83:1 h|23:12 t|48:8 t|2:254 n'
def table(s):
  o={}
  for x in s.replace('\n','|').split('|'):
    if x:
      k,w,*m=x.split();assert k not in o and w in WHY,x;o[k]=(w,''.join(y for y in m if y!='?'),'?'in m)
  return o
HEAD={'v':1,'about':'สีเพื่อการเรียนรู้ของแอปนี้ ไม่ใช่การแบ่งของอุลามาอ์ ยังไม่มีผู้รู้ตรวจ','c':{
 't':['เตาฮีด','เตาฮีด การรู้จักอัลลอฮ์ และหลักศรัทธา'],'r':['บทบัญญัติ','บทบัญญัติ คำสั่งใช้ ข้อห้าม และการปฏิบัติ'],
 'n':['เรื่องราว','เรื่องราว ข่าวสาร และโลกหน้า'],'h':['คุณธรรม','คุณธรรม การขัดเกลาจิตใจ และการงานของหัวใจ']},'why':WHY}
def build():
  T,K=J('data/topics.json'),J('data/kinds.json')['e'];U=[u for u,_ in T['u']];S=set(U);rd,ag=table(READ),table(AGAIN);al={x.split()[0]:x.split()[1]for x in ALSO.split('|')}
  for n,t in(('READ',rd),('AGAIN',ag),('ALSO',al)):assert set(t)<=S,(n,set(t)-S)
  hers={u for u in K if K[u].get('src')};assert not set(rd)&set(K)-hers,set(rd)&set(K)-hers;assert set(al)<={u for u in K if'k'in K[u]}
  e={}
  for u in U:
    own=K.get(u,{}).get('st')in('book','checked')and K[u].get('src')
    if not own and(u in ag or u in rd):
      w,m,q=(ag.get(u)or rd.get(u));c=w[0].lower();e[u]={'c':c,'by':'read','why':w}|({'also':[x for x in m if x!=c]}if[x for x in m if x!=c]else{})|({'ask':1}if q else{})
    elif'k'in K.get(u,{}):e[u]={'c':K[u]['k'],'by':'book'if own else'title'}|({'also':[al[u]]}if u in al and al[u]!=K[u]['k']else{})
  return T,U,e
if __name__=='__main__':
  T,U,e=build();SUR=J('data/meta.json')['sur'];n={};O=lambda k:tuple(map(int,k.split(':')))
  for i,u in enumerate(U):s,a=O(u);b=O(U[i+1])if i+1<len(U)else(0,0);n[u]=(b[1]if b[0]==s else SUR[s-1][2]+1)-a
  assert sum(n.values())==6236
  def name(u):
    s,a=O(u);L=T['g'][str(s)];t=''
    while L:
      x=next((x for x in L if x[1]<=a<=x[2]),None)
      if not x:break
      t=x[0];L=x[3]
    return t
  no=[u for u in U if u not in e];assert all(not name(u)or u in('21:48',)for u in no),[(u,name(u))for u in no]
  if sys.argv[1:]==['list']:
    print('ayah\tayat\ttitle\tcolour\talso\tby\twhy\task_first')
    for u in U:x=e.get(u,{});print(u,n[u],name(u)or'(ไม่มีชื่อเรื่อง)',HEAD['c'][x['c']][0]if x else'ยังไม่จัด',' '.join(HEAD['c'][y][0]for y in x.get('also',[])),x.get('by',''),WHY.get(x.get('why'),''),x.get('ask',''),sep='\t')
    sys.exit()
  json.dump(HEAD|{'e':e},open(os.path.join(R,'data/colours.json'),'w'),ensure_ascii=False,separators=(',',':'))
  f=lambda t:sum(n[u]for u in U if t(e.get(u,{})))
  print('ayat',{c:f(lambda x:x.get('c')==c)for c in'trnh'},'none',f(lambda x:not x),no,'| by',{b:f(lambda x:x.get('by')==b)for b in('title','read','book')},'| ask first',sum('ask'in x for x in e.values()),'stories',len(e))
