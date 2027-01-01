"""The 94 places of the divine names added in round 18, every one read one by one out of data/words.json. The owner let them through on 2 Jan 2027 and they are in asma.json; a first selection by context, not confirmed place by place by a scholar. HELD still waits and is not coloured.
python3 tools/mushaf/names_next.py OUT.html   the list for her to read     python3 tools/mushaf/names_next.py --take   after her yes: into asma.json, then run names_engine.py"""
import json,sys,os,re
H=os.path.dirname(os.path.abspath(__file__));R=H+'/../../'
W={a[0]:a for a in json.load(open(R+'data/words.json'))[1:]};LM=json.load(open(R+'data/words.json'))[0][1]
p=lambda s:[(a,int(b)) for a,b in (x.split('/') for x in s.split())]
NEXT={'القدير':[(k,j+1) for k,a in W.items() for j,l in enumerate(a[4]) if LM[l]=='قَدِير'],
'الأحد':p('112:1/4'),'الأكرم':p('96:3/3'),'الحافظ':p('12:64/14'),'المبين':p('24:25/11'),'الشاكر':p('2:158/23 4:147/10'),
'العالم':p('6:73/19 9:94/24 9:105/10 13:9/1 23:92/1 32:6/2 34:3/11 35:38/3 39:46/6 59:22/8 62:8/12 64:18/1 72:26/1'),
'القاهر':p('6:18/2 6:61/2'),'القريب':p('2:186/6 11:61/26 34:50/16'),'المحيط':p('2:19/18 3:120/21 4:108/21 4:126/12 8:47/17 11:92/15 41:54/12 85:20/4'),'المليك':p('54:55/5'),
'المولى':p('2:286/45 3:150/3 6:62/5 8:40/6 8:40/8 9:51/10 10:30/10 22:78/40 22:78/42 47:11/4 66:2/8 66:4/14'),'النصير':p('4:45/9 8:40/10 22:78/44 25:31/11')}
HELD=[('الحافظ','15:9/7'),('الحافظ','21:82/12'),('العالم','21:51/9'),('العالم','21:81/14')]
NOT=[('الأحد','112:4 (ไม่มีผู้ใดเสมอพระองค์) และคำว่า أحد ทั่วไปอีก 72 แห่ง'),('المبين','อีก 21 แห่งที่มี ال เป็นคุณลักษณะของคัมภีร์ การประกาศ ความสำเร็จ ฯลฯ'),('القريب','7:56 (ความเมตตาของอัลลอฮ์) 2:214 (ความช่วยเหลือ) และที่เหลือ: เวลา สถานที่ การลงโทษ'),('المحيط','11:84 (วันแห่งการลงโทษ)'),('المولى','16:76 22:13 44:41 (สองคำ) 47:11 คำที่ 10 · 57:15 (ไฟนรก)'),('النصير','ที่อยู่ในรูปปฏิเสธ "ไม่มีผู้ช่วยเหลือ" หรือห้ามยึดเป็นผู้ช่วย · คำว่า أنصار · 4:75 17:80 (ขอผู้ช่วยหรืออำนาจจากพระองค์)'),('الشاكر','มนุษย์ที่ขอบคุณ 12 แห่ง'),('القاهر','7:127 (คำของฟิรเอาน์)'),('الحافظ','มนุษย์และมะลาอิกะฮ์')]
need=lambda k,j:W[k][1][j-1]
n=sum(map(len,NEXT.values()));assert len(NEXT['القدير'])==45 and n==94,n
if '--take' in sys.argv:
  f=H+'/asma.json';D=json.load(open(f))
  for nm,L in NEXT.items():
    for k,j in L:
      if [j,nm] not in D.setdefault(k,[]): D[k].append([j,nm]);D[k].sort()
  json.dump(D,open(f,'w'),ensure_ascii=False,separators=(',',':'));print(n,'taken; now python3 tools/mushaf/names_engine.py');sys.exit()
import base64
def row(k,j):
  w,g=W[k][1],W[k][2];a=max(0,j-6);b=min(len(w),j+2)
  return f'<li><b class=k>{k}</b><span class=q dir=rtl lang=ar>{"… " if a else ""}{" ".join(w[a:j-1])} <mark>{w[j-1]}</mark> {" ".join(w[j:b])}{" …" if b<len(w) else ""}</span><small>{g[j-1]}</small></li>'
sec=''.join(f'<details {"open" if len(L)<14 else ""}><summary><i>{x}</i><span class=q lang=ar>{nm}</span><em>{len(L)} แห่ง</em></summary><ul>{"".join(row(*z) for z in L)}</ul></details>' for x,(nm,L) in enumerate(NEXT.items(),1))
held=''.join(row(*p(s)[0]) for _,s in HELD);no=''.join(f'<p><span class=q lang=ar>{a}</span> {b}</p>' for a,b in NOT)
F=base64.b64encode(open(R+'qpc.woff2','rb').read()).decode()
open(sys.argv[1],'w').write(f'''<!DOCTYPE html><html lang=th><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>พระนามที่รอย้อมสี</title><style>
@font-face{{font-family:Q;src:url(data:font/woff2;base64,{F})}}:root{{--p:#fdf9f1;--c:#fff;--i:#3f3a37;--s:#857a73;--l:#eddfd9;--k:#b0566d;--m:#e3ecdc;--g:#4b6b45}}@media(prefers-color-scheme:dark){{:root{{--p:#1c1a1b;--c:#262324;--i:#ece5df;--s:#a99d97;--l:#3a3335;--k:#e6a3b4;--m:#3a4637;--g:#bcd6b2}}}}
body{{margin:0;background:var(--p);color:var(--i);font:15px/1.65 'IBM Plex Sans Thai','Noto Sans Thai',system-ui,sans-serif}}main{{max-width:680px;margin:auto;padding:22px 16px 60px}}h1{{font-size:21px;font-weight:600;margin:0 0 6px}}h2{{font-size:16px;font-weight:600;margin:30px 0 8px}}p{{margin:0 0 8px}}.s{{color:var(--s)}}
.q{{font-family:Q;font-size:22px;line-height:1.95}}details,.b{{background:var(--c);border:1px solid var(--l);border-radius:16px;margin:10px 0;padding:0 14px}}summary{{display:flex;align-items:center;gap:12px;min-height:52px;cursor:pointer;list-style:none}}summary::-webkit-details-marker{{display:none}}summary i{{font-style:normal;color:var(--k);width:1.4em}}summary em{{font-style:normal;color:var(--s);margin-inline-start:auto}}
ul{{list-style:none;margin:0;padding:0}}li{{display:grid;grid-template-columns:54px 1fr;gap:0 10px;padding:8px 0;border-top:1px solid var(--l)}}li .q{{text-align:right}}.k{{font-weight:500;color:var(--k);padding-top:9px}}li small{{grid-column:2;text-align:right;color:var(--s);font-size:13px}}mark{{background:var(--m);color:var(--g);border-radius:6px;padding:0 4px}}.b{{padding:4px 14px 10px}}.b li:first-child{{border:0}}.n p{{border-top:1px solid var(--l);padding:6px 0;margin:0}}.n p:first-child{{border:0}}
</style><main><h1>พระนามที่รอย้อมสี {n} แห่ง</h1><p>ไล่ทุกแห่งจากคลังคำของแอปทีละคำ คัดเฉพาะที่หมายถึงอัลลอฮ์ ตอนนี้<b>ยังไม่ได้ย้อมสีในแอป</b></p><p class=s>คัดด้วยโปรแกรมและการอ่านตามบริบท ไม่ได้ผ่านผู้รู้ ควรเทียบกับเล่มของสะอัด วารีย์</p>{sec}
<h2>พักไว้ 4 แห่ง เพราะเป็นรูปพหูพจน์</h2><div class=b><ul>{held}</ul></div><p class=s>الإله الحفي الوارث ยังพักตามเดิม</p><h2>ที่ตัดออก เพราะไม่ได้หมายถึงพระนาม</h2><div class="b n">{no}</div></main>''')
