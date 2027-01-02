"""Which of the three kinds of content a story is of -> data/kinds.json. python3 tools/kinds.py writes it, python3 tools/kinds.py list prints every title with what was found (docs/kinds-check.md says why and how).

   The frame is one frame, from one text, never mixed with another: Ibn Taymiyya, Iqtida' al-Sirat al-Mustaqim 2/393 as quoted by dorar.net/tafseer/112, on why al-Ikhlas equals a third. Speech is either a report or a demand; a report is about the Creator or about what He created; a demand is a command, a prohibition or a permission. Hence  t = report about Allah,  n = report about the created (people, events, the hereafter),  r = commands, prohibitions, permissions.

   No machine judges an ayah here, and nothing here is a scholar's word about an ayah. The only evidence used is what the title of the story, in the owner's own map, says in so many words (the lists below). A title that says two kinds gets no main kind, only the two it touches ("also"); a title that says none stays without. Every such entry has st='title': read from the title, looked over by nobody yet.
   data/kinds-own.json, when the owner sends it, wins over all of this, entry by entry: {"21:74":{"k":"n","also":["t"],"sub":"id of a subcategory","src":"id of a book","st":"book"|"checked","from":"21:74","to":"21:75"}}; its "sub" and "src" lists are copied too. That is where subcategories come from; none are made up here."""
import json,re,sys,os
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..');J=lambda p:json.load(open(os.path.join(R,p)))
PROPHET='อาดัม|อิดรีส|นูห์|ฮูด|ศอลิห์|อิบรอฮีม|ลูฏ|อิสมาอีล|อิสหาก|อิสฮาก|ยะอ์กูบ|ยูสุฟ|อัยยูบ|ชุอัยบ์|มูซา|ฮารูน|ซุลกิฟลิ|ซุลกิฟล์|ดาวูด|สุลัยมาน|อิลยาส|อัลยะสะอ์|ยูนุส|ซะกะรียา|ยะห์ยา|อีซา'
# the words that decide, each read as a regular expression
SAYS={
 't':[r'^เกี่ยวกับอัลลอฮ์$',r'(เดชานุภาพ|เอกานุภาพ|คุณลักษณะ|ความรู้|ความรอบรู้|ความเมตตา|ความยิ่งใหญ่|ความโปรดปราน|พระประสงค์|อำนาจ|ความสามารถ|พระนาม|วิทยปัญญา|สัญญาณ|รัศมี)(ต่าง ๆ )?[^ ]{0,18}(ของ|แด่)(อัลลอฮ์|พระองค์|พระเจ้า)',r'อัลลอฮ์(ทรง|คือผู้ทรง)(เดชานุภาพ|รอบรู้|สร้าง|เป็นเจ้า|เอกะ|บริสุทธิ์|สิทธิ์)',r'อัลลอฮ์คือ(พระเจ้า|ผู้สร้าง)',r'อัลลอฮ์ไม่ทรงมีลูก',r'นอกจากอัลลอฮ์|อัลลอฮ์เท่านั้นที่(คงอยู่|รู้)',r'สดุดี(แด่|ต่อ)?อัลลอฮ์',r'ของผู้สร้าง$',r'อัลลอฮ์เพียงองค์เดียว',r'เตาฮีด',r'รู้จักพระเจ้า'],
 'r':[r'คำสั่ง|คำบัญชา',r'(?<!ต้อง)ห้าม(?!ของ)',r'^จง',r'บทบัญญัติ',r'จำเป็นต้อง',r'ไม่อนุญาต',r'สิ่งต้องห้าม',r'มรดก',r'พินัยกรรม',r'หะลาล',r'ละหมาด',r'ซะกาต',r'หัจญ์',r'การหย่า|หย่าร้าง',r'มารยาท',r'การทำดีต่อพ่อแม่',r'^ระวัง',r'มะห์ร็อม',r'ดอกเบี้ย',r'การถือศีลอด',r'หิญาบ',r'ซิฮาร',r'สิทธิ(ของผู้หญิง|การแต่งงาน)',r'การแบ่งทรัพย์เชลย',r'บทลงโทษ(ของการลักขโมย|สำหรับผู้(ที่ผิดประเวณี|ละเมิดประเวณี|ที่ใส่ร้าย))'],
 'n':[r'เรื่องราว(ของ|เกี่ยวกับ(?!การอิบาดะฮ์))',r'^(นบี)?('+PROPHET+')',r'นบี('+PROPHET+')',r'(เรื่องราว|บทบาท|การสังหาร|เกี่ยวกับ)(ของ)?(บรรดานบี|นบี)|^เกี่ยวกับนบี',r'มัรยัม|ฟิรเอาน์|บนีอิสรออีล|กอรูน|ฏอลูต|กอบีล|ลุกมาน|ซุลก็อรนัยน์|อิบลีส|ราชินี|อบูละฮับ',r'ชาว(อาด|ษะมูด|ถ้ำ|สวน|ช้าง|สะบะอ์|อุคดูด|อะอ์รอฟ|ตะบู้ก|สวรรค์|นรก)|ประชาชาติ|กลุ่มชนในอดีต|ทำลายกลุ่มชน',r'สงคราม|สมรภูมิ|สนธิสัญญา|สัตยาบัน|การเนรเทศ|เหตุการณ์|โรมันกับเปอร์เซีย|การผ่าดวงจันทร์|ญินบางกลุ่ม|กลุ่มญิน',r'กิยามะฮ์|โลกหน้า|อาคิเราะฮ์|สวรรค์|นรก|วันสิ้นโลก|การฟื้นคืนชีพ|วันแห่ง|ความตาย',r'บั้นปลาย|ตอบแทน|ภาคผล|ผลบุญ|^รางวัล|จุดจบ|ความพินาศ|ความหายนะ|การลงโทษ|บทลงโทษ(ในโลกหน้า)?(สำหรับผู้(ปฏิเสธ|ฝ่าฝืน)|สำหรับกลุ่มชน|ของผู้ปฏิเสธ)'],
}
# where the text itself, not the title, says what it is: (first and last ayah, kind, the words relied on)
TEXT=[('12:4','12:101','n','12:3 และ 12:102 (تلك من أنباء الغيب / ذلك من أنباء الغيب) เรียกช่วงนี้ว่าเรื่องเล่าและข่าว')]
# where a book says it of the place by name
BOOK=[('112:1','112:4','t','iqt')]
SAYS={k:[re.compile(x)for x in L]for k,L in SAYS.items()}
# these speak of what people do about it, not of it: the two lists above are not asked
PEOPLE=re.compile(r'^(จุดยืน|ผู้ตั้งภาคี|การปฏิเสธ)')
# a chapter of a story is that story; no other title hands its kind down
STORY=re.compile(r'^(เรื่องราว|บทบาทของบรรดานบี)')
def says(s):return''.join(k for k in'tnr'if not(k!='n'and PEOPLE.search(s))and any(x.search(s)for x in SAYS[k]))
O=lambda k:tuple(map(int,k.split(':')))
def build():
  """every smallest story of data/topics.json, in order: (first ayah, title, kinds found, where: title, story = the bigger story it is a chapter of, text, book, '')"""
  T=J('data/topics.json');U=[]
  for s in range(1,115):
    own={}
    def go(L,up):
      for x in L:
        k=says(x[0]);h=(k,'title')if k else(up,'story')if up else('','')
        if x[3]:go(x[3],'n'if'n'==k and STORY.search(x[0])else up)
        # the ayat of a story that none of its chapters covers are read by its own title; where two stories overlap the first keeps the ayah, as the app does
        for a in range(x[1],x[2]+1):
          if not any(y[1]<=a<=y[2]for y in x[3]):own.setdefault(a,(x[0],)+h)
    go(T['g'][str(s)],'')
    for u,_ in T['u']:
      if O(u)[0]!=s:continue
      t,k,st=own[O(u)[1]]
      for a,b,q,_ in TEXT:
        if not k and O(a)<=O(u)<=O(b):k,st=q,'text'
      for a,b,q,_ in BOOK:
        if O(a)<=O(u)<=O(b):k,st=q,'book'
      U.append((u,t,k,st))
  return T,U
# what is shown to readers about the frame and its book; wording of the texts: docs/kinds-check.md
HEAD={'v':1,'frame':'iqt','kinds':{
 't':['เตาฮีด','เตาฮีดและการรู้จักอัลลอฮ์','ข่าวเกี่ยวกับอัลลอฮ์ พระนาม คุณลักษณะ และเดชานุภาพของพระองค์'],
 'r':['บทบัญญัติ','บทบัญญัติ คำสั่งใช้ และข้อห้าม','คำสั่งใช้ ข้อห้าม และสิ่งที่อนุมัติ'],
 'n':['เรื่องราว','เรื่องราวและข่าวสาร','ข่าวเกี่ยวกับสิ่งที่ทรงสร้าง เช่น บรรดานบี ประชาชาติก่อน และโลกหน้า']},
 'st':{'title':'อ่านจากถ้อยคำในชื่อเรื่อง ยังไม่มีผู้รู้ตรวจ','story':'เป็นตอนหนึ่งของเรื่องราวที่ใหญ่กว่า ยังไม่มีผู้รู้ตรวจ','text':'อายะฮ์ในซูเราะฮ์เดียวกันเรียกช่วงนี้ว่าเรื่องเล่า','book':'มีตำราระบุ','checked':'มีผู้ตรวจแล้ว'},
 'src':{'iqt':['อิบนุตัยมียะฮ์ ในหนังสืออิกติฎออ์ อัศศิรอฏ อัลมุสตะกีม 2/393','https://dorar.net/tafseer/112']},'sub':{}}
if __name__=='__main__':
  T,U=build();A={};n=0;C=dict.fromkeys(['t','r','n','two','none'],0);len_=[z[2]for z in J('data/meta.json')['sur']]
  if sys.argv[1:]==['list']:
    for u,t,k,st in U:print(k or'-',u,t,st,sep='\t')
    sys.exit()
  e={u:({'k':k}if len(k)==1 else{'also':list(k)})|{'st':st}for u,t,k,st in U if k}
  own=os.path.join(R,'data/kinds-own.json')
  if os.path.exists(own):
    w=J('data/kinds-own.json');HEAD['sub']|=w.get('sub',{});HEAD['src']|=w.get('src',{});known={u for u,*_ in U}
    for u,x in w['e'].items():
      assert u in known,'no story begins at '+u
      assert x.get('src')in HEAD['src'],u+' names no book that is listed';assert x.get('st')in('book','checked'),u+' st'
      assert x.get('k')in(None,'t','r','n')and x.get('sub')in(None,*HEAD['sub']),u;e[u]=x
  for i,(u,*_)in enumerate(U):
    s,a=O(u);b=O(U[i+1][0])[1]-1 if i+1<len(U)and O(U[i+1][0])[0]==s else len_[s-1];x=e.get(u,{});C[x.get('k')or('two'if x.get('also')else'none')]+=b-a+1
  assert sum(C.values())==6236,C
  json.dump(HEAD|{'e':e},open(os.path.join(R,'data/kinds.json'),'w'),ensure_ascii=False,separators=(',',':'));print('ayat',C,'stories',len(U),'with a kind',sum('k'in x for x in e.values()))
