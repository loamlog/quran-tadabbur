#!/usr/bin/env python3
"""Take the mushaf reader of the notebook (../../mushaf) into this app, with the two small hooks the dots need.
Run it only when a newer mushaf is wanted here, then node tools/check.mjs and look at a page. Translation, tafsir and stops are read live from ../data and need nothing."""
import shutil,os
H=os.path.dirname(os.path.abspath(__file__))+'/../';M=H+'../mushaf/'
s=open(M+'reader.js',encoding='utf8').read()
def once(a,b):
    global s
    assert s.count(a)==1,('the reader has changed here, look before going on',a);s=s.replace(a,b)
once("const p=engine.loadPage(q);p.n=n;","const p=engine.loadPage(q);p.n=n;p.N0=p.nPaths;")
once("  disc(p,c,view,dpr);folds(p,c,view,dpr);tints(p,c,view,dpr)}","  O.over?.(p,c,view,dpr);disc(p,c,view,dpr);folds(p,c,view,dpr);tints(p,c,view,dpr)}")
once(" const api={"," const api={redraw:()=>refresh(),")
open(H+'reader.js','w',encoding='utf8').write('/* made by tools/pull.py from ../mushaf/reader.js: do not edit here */\n'+s)
for f in('listen.js','book.css','names.json'):shutil.copy(M+f,H+f)
shutil.copytree(M+'engine',H+'engine',dirs_exist_ok=True)
