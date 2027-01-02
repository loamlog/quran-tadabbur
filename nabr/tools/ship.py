#!/usr/bin/env python3
"""Put this app at its own address: python3 nabr/tools/ship.py <clone of loamlog/quran-nabr>. Made from nabr/ (run pull.py first). The notebook's data, sound and fonts are read from /quran-tadabbur/ on the same site."""
import shutil,os,sys,re,json
H=os.path.dirname(os.path.abspath(__file__))+'/../';O=sys.argv[1].rstrip('/')+'/'
for f in('index.html','sw.js','place.js','reader.js','listen.js','book.css','names.json','icon-192.png','icon-512.png'):shutil.copy(H+f,O+f)
for d in('engine','data'):shutil.copytree(H+d,O+d,dirs_exist_ok=True)
s=open(O+'index.html',encoding='utf8').read();s=s.replace("location.replace('../')","0").replace('../','/quran-tadabbur/');open(O+'index.html','w',encoding='utf8').write(s)
s=open(O+'sw.js',encoding='utf8').read().replace("'../","'/quran-tadabbur/");open(O+'sw.js','w',encoding='utf8').write(s)
d=json.load(open(H+'manifest.webmanifest'));d['id']='/quran-nabr/';json.dump(d,open(O+'manifest.webmanifest','w'),ensure_ascii=False)
open(O+'.nojekyll','w').close()
open(O+'README.md','w').write('# มุศฮัฟจุดยกเสียง\nเปิดที่ https://loamlog.github.io/quran-nabr/\n\nทุกไฟล์ที่นี่สร้างจากโฟลเดอร์ `nabr/` ของ https://github.com/loamlog/quran-tadabbur ด้วย `nabr/tools/ship.py` **ห้ามแก้ที่นี่** วิธีทำอ่าน `nabr/README.md` ใน repo นั้น\n')
