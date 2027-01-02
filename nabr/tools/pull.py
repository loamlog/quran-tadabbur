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
once("if(l)p.attachLetters(l);","if(l)p.attachLetters(l);await O.ease?.(p);")
once("tall=O.tall!==false&&H<440&&innerWidth>innerHeight;","tall=!!window.NB?.tall||O.tall!==false&&H<440&&innerWidth>innerHeight;")
once("  disc(p,c,view,dpr);folds(p,c,view,dpr);tints(p,c,view,dpr)}","  O.over?.(p,c,view,dpr);disc(p,c,view,dpr);folds(p,c,view,dpr);tints(p,c,view,dpr)}")
once("opt.spread=='auto'&&W/H>1.12","opt.spread=='auto'&&W/H>(window.NB?.on?1.6:1.12)")
once(" const api={"," const api={redraw:()=>refresh(),")
open(H+'reader.js','w',encoding='utf8').write('/* made by tools/pull.py from ../mushaf/reader.js: do not edit here */\n'+s)
for f in('listen.js','book.css','names.json'):shutil.copy(M+f,H+f)
shutil.copytree(M+'engine',H+'engine',dirs_exist_ok=True)
# ---- the page itself: the notebook's own index.html, kept to the mushaf, with the dots laid over it
s=open(H+'../index.html',encoding='utf8').read();n=0
def one(a,b,c=1):
    global s
    assert s.count(a)==c,('the notebook has changed here, look before going on',s.count(a),a[:90]);s=s.replace(a,b)
one('<title>สมุดใคร่ครวญอัลกุรอาน</title>','<title>มุศฮัฟจุดยกเสียง</title><meta name="robots" content="noindex">')
one('content="สมุดใคร่ครวญ"><link rel="manifest"','content="จุดยกเสียง"><link rel="manifest"');one('<link rel="manifest" href="manifest.webmanifest">','''<script>/* While this page lives under the notebook's address it must never stand in for the notebook: it is no app of its own there, and the notebook's icon, if it was led here, goes back to the notebook */
if(/\\/quran-tadabbur\\//.test(location.pathname)){if(matchMedia('(display-mode:standalone),(display-mode:fullscreen),(display-mode:minimal-ui)').matches||navigator.standalone)location.replace('../');else fetch('/quran-nabr/manifest.webmanifest',{cache:'no-store'}).then(r=>{if(r.ok)location.replace('/quran-nabr/'+location.hash)}).catch(()=>{})}else document.write('<link rel="manifest" href="manifest.webmanifest">')</script>''');one('href="icon.png"','href="icon-192.png"',2)
# a store of its own: nothing the reader keeps in the notebook is read into it again or written over
s=s.replace("'td-'","'nb-'");one("'td-notebook'","'nb-notebook'");assert "'td-" not in s and '"td-' not in s and '`td-' not in s
import re
s=re.sub(r'url\((fonts/|qpc)',r'url(../\1',s)
for a in("'mushaf/ink.js'","'mushaf/names.json'","'mushaf/band.svg'","'twin/twin.css'","'twin/core.js'","'twin/mean.js'","'twin/tell.js'","'twin/twin.js'"):one(a,"'../"+a[1:])
s=s.replace("'au/'","'../au/'").replace("'au/","'../au/").replace("`au/","`../au/").replace("'../../au/","'../au/")
one("DIR='mushaf/'","DIR=''");one("['engine/qvp.js','reader.js'","['engine/qvp.js','reader.js'")
# always in the mushaf; the long reading page stays only as the sheet of meanings
one("function go(s){if(!$(s))return;","function go(s){s='mf';if(!$(s))return;")
one("RD=()=>VW.mu?.on&&MU?'mf':'ayah'","RD=()=>'mf'")
one(",sec='ayah',srs={}",",sec='mf',srs={}");one("?t.at:'ayah';for(const [k,o] of t.op","?t.at:'ayah';sec='mf';for(const [k,o] of t.op")
# what is not finished is left out: reflections, practice, guidance, notes
one(",['rf','ใคร่ครวญ'],['pa','ปฏิบัติ'],['gd','ชี้แนะ']],sh=","],sh=")
one("T=mf?[['th','คำแปล'],...low]","T=mf?[['th','คำแปล'],...low.slice(0,2)]");one("--n:${mf?6:5}","--n:${mf?3:5}")
one("['tf','ตัฟซีร'],['rf','ใคร่ครวญ'],['pa','ปฏิบัติ'],['gd','ข้อชี้แนะ'],['vc','ศัพท์'],['me','ที่ฉันจด']],SK","['tf','ตัฟซีร'],['vc','ศัพท์']],SK")
# the dots: drawn with the page, one key for checking, and a way from a touched word
one("const z=await Mushaf(B,{page:cur,","const z=await Mushaf(B,{page:cur,over:(...a)=>window.NB?.over(...a),ease:p=>window.NB?.ease(p),")
one("return{inHand:()=>","return{showing2:()=>!!opened2,closeAll:()=>closeAll(),inHand:()=>")
one("z.mark=k=>{openAt(k);return true}","z.mark=k=>{if(window.NB?.on)NB.mean(k);else openAt(k);return true}");one("T('mbh',eyBtn);","");one("for(const b of[$('bEye'),$('mbh')])","for(const b of[$('bEye')])")
one("async function said(s){if(mute)return;","async function said(s){if(mute)return;if(s&&window.NB?.on){mute=1;m.clear();mute=0;return NB.edit(NB.key(s.ayah,s.word))}")
one("${RULE[s.rule]}</small>`:''}</span>${ic('r')}</button>","${RULE[s.rule]}</small>`:''}</span>${ic('r')}</button><button data-t=\"dot\" class=\"nbt\">แก้จุด</button>")
one("if(a=='say'){untip();","if(a=='dot'){drop2();return NB.edit(NB.key(k,c.word))}if(a=='say'){untip();")
css=open(H+'nb.css',encoding='utf8').read();js=open(H+'nb.js',encoding='utf8').read()
one('</style></head><body>',css+'</style></head><body>')
one('<script>\n{\n',"""<script>
/* the notebook's files are one folder up; this app's own begin with ./ */
{const f=window.fetch.bind(window);window.fetch=(u,o)=>f(typeof u=='string'&&/^(data|bk|twin|books|waqf|fonts)\\//.test(u)?'../'+u:u,o)}
/* the first time, her own choices of page and voice come along from the notebook; they are only read there */
try{if(!localStorage.getItem('nb-view'))for(const k of['view','listen']){const v=localStorage.getItem('td-'+k);if(v)localStorage.setItem('nb-'+k,v)}const v=JSON.parse(localStorage.getItem('nb-view')||'{}');(v.mu??={}).on=1;v.mu.show=(v.mu.show||['th','tf']).filter(t=>/th|tf|vc/.test(t));localStorage.setItem('nb-view',JSON.stringify(v))}catch{}
</script><script src="place.js"></script><script>
{
""")
one("/* ---------- start ---------- */",js+"/* ---------- start ---------- */")
open(H+'index.html','w',encoding='utf8').write('<!-- made by nabr/tools/pull.py from ../index.html, nb.js and nb.css: do not edit here -->\n'+s if 0 else s.replace('<html lang="th">','<html lang="th"><!-- made by nabr/tools/pull.py from ../index.html, nb.js and nb.css: do not edit here -->',1))
