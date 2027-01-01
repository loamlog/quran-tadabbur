let PW;for(const m of['/opt/npm-tools/node_modules/playwright','playwright',require('child_process').execSync('npm root -g').toString().trim()+'/playwright'])try{PW=require(m);break}catch{}const {chromium,devices}=PW;const http=require('http'),fs=require('fs'),path=require('path');
/* old.html = the last released index.html, for checking that its notes survive: git show HEAD:index.html > /tmp/old.html */
const R=path.join(__dirname,'../..');let useOld=false,sw=false;exports.sw=v=>sw=v;
const T={html:'text/html',js:'text/javascript',json:'application/json',mp3:'audio/mpeg',woff2:'font/woff2',png:'image/png',webmanifest:'application/manifest+json'};
exports.setOld=v=>useOld=v;
exports.serve=()=>new Promise(r=>{const s=http.createServer((q,a)=>{let u=decodeURIComponent(q.url.split('?')[0]);if(u=='/')u='/index.html';let f=u=='/index.html'&&useOld?'/tmp/old.html':path.join(R,u);if(u=='/sw.js'&&!sw){a.writeHead(404);return a.end()}fs.readFile(f,(e,d)=>{if(e){a.writeHead(404);return a.end()}a.writeHead(200,{'content-type':T[f.split('.').pop()]||'application/octet-stream'});a.end(d)})}).listen(0,()=>r({s,url:`http://localhost:${s.address().port}/`}))});
exports.launch=(dir,vp={width:390,height:664},mob=true)=>chromium.launchPersistentContext(dir,{executablePath:'/usr/bin/google-chrome',headless:true,viewport:vp,deviceScaleFactor:2,isMobile:mob,hasTouch:mob,args:['--autoplay-policy=no-user-gesture-required','--mute-audio']}).then(async c=>{await c.addInitScript(()=>{/* these suites were written for a voice that stops at the end of a page, which is a choice since round 13 part 3.5 */if(!localStorage['td-listen'])localStorage['td-listen']='{"v":7,"next":0}';const A=window.Audio;window.Audio=function(){const a=new A();window.__au??=a;return a};window.__sc=[];const o=Element.prototype.scrollTo;Element.prototype.scrollTo=function(a){if(this.id=='scroll')window.__sc.push([Math.round(performance.now()),Math.round(a?.top)]);return o.apply(this,arguments)}});return c});
exports.errs=[];exports.open=async(c,url)=>{const p=await c.newPage();p.on('pageerror',e=>{exports.errs.push(e.message);console.log('PAGEERROR',e.message,e.stack?.split('\n')[1])});await p.goto(url);await p.waitForSelector('#ay .aya',{state:'attached'});await p.waitForTimeout(1300);return p};
let ok=0,bad=0;exports.t=(n,c,x='')=>{c?ok++:bad++;console.log(c?'  ok  ':'FAIL  ',n,x)};exports.sum=()=>console.log(`== ${ok} ok, ${bad} fail`);
/* the tools behind an ayah's number; sound settings; end of listening */
exports.ay=async(p,k,w)=>{await p.locator('#a'+k.replace(':','-')+' .ak').first().click();await p.waitForSelector('#ays[open]');if(!await p.locator(`#ays [data-do=${w}]`).count())await p.click('#ays [data-do=g-'+({one:'hear',lp:'hear',sm:'like',ln:'like'}[w]||'share')+']');await p.click(`#ays [data-do=${w}]`)};
exports.snd=async(p,o,v)=>{await p.click('#aset');await p.click(`#dp [data-lo=${o}][data-v="${v}"]`);await p.click('#dp [data-vx]')};
exports.off=p=>p.click('#aoff');
/* listen from the top of the page, or go on with what was left; what the strip says is being read; write a note */
exports.play=async p=>{if(await p.isVisible('#aplay'))return p.click('#aplay');await p.locator('#ay .pla').first().evaluate(e=>e.click())};
exports.cap=async p=>{const s=await p.evaluate(()=>document.querySelector('#albl').innerText);return s.match(/\d+:\d+/)?.[0]||s.split('\n')[0]};
exports.note=async(p,k,x)=>{await exports.ay(p,k,'nt');await p.fill('.wta',x);await p.tap('#fx');await p.waitForTimeout(200)};
exports.lay=async(p,l)=>{for(const k of['ar','ww','th','fn','tf','vc','rf','pa','gd']){const b=p.locator(`#dp [data-sl=${k}]`),want=l.includes(k);if((await b.getAttribute('aria-checked')=='true')!=want)await b.click()}};
exports.go=async(p,n)=>{await p.tap('#pgn');await p.fill('#find',String(n));await p.waitForTimeout(300);await p.keyboard.press('Enter');await p.waitForTimeout(900)};
/* one subject of one ayah, opened from its menu */
exports.st=async(p,k,t)=>{if(!await p.locator('#a'+k.replace(':','-')+` [data-pn=${t}] .pb`).first().isVisible())await exports.ay(p,k,'t-'+t);await p.waitForTimeout(400)};
exports.tmp=()=>fs.mkdtempSync('/tmp/td-');
