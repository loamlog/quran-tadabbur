const {chromium,devices}=require('/opt/npm-tools/node_modules/playwright');const http=require('http'),fs=require('fs'),path=require('path');
/* old.html = the last released index.html, for checking that its notes survive: git show HEAD:index.html > /tmp/old.html */
const R=path.join(__dirname,'../..');let useOld=false,sw=false;exports.sw=v=>sw=v;
const T={html:'text/html',js:'text/javascript',json:'application/json',mp3:'audio/mpeg',woff2:'font/woff2',png:'image/png',webmanifest:'application/manifest+json'};
exports.setOld=v=>useOld=v;
exports.serve=()=>new Promise(r=>{const s=http.createServer((q,a)=>{let u=decodeURIComponent(q.url.split('?')[0]);if(u=='/')u='/index.html';let f=u=='/index.html'&&useOld?'/tmp/old.html':path.join(R,u);if(u=='/sw.js'&&!sw){a.writeHead(404);return a.end()}fs.readFile(f,(e,d)=>{if(e){a.writeHead(404);return a.end()}a.writeHead(200,{'content-type':T[f.split('.').pop()]||'application/octet-stream'});a.end(d)})}).listen(0,()=>r({s,url:`http://localhost:${s.address().port}/`}))});
exports.launch=(dir,vp={width:390,height:664},mob=true)=>chromium.launchPersistentContext(dir,{executablePath:'/usr/bin/google-chrome',headless:true,viewport:vp,deviceScaleFactor:2,isMobile:mob,hasTouch:mob,args:['--autoplay-policy=no-user-gesture-required','--mute-audio']}).then(async c=>{await c.addInitScript(()=>{const A=window.Audio;window.Audio=function(){return window.__au=new A()};window.__sc=[];const o=Element.prototype.scrollTo;Element.prototype.scrollTo=function(a){if(this.id=='scroll')window.__sc.push([Math.round(performance.now()),Math.round(a?.top)]);return o.apply(this,arguments)}});return c});
exports.errs=[];exports.open=async(c,url)=>{const p=await c.newPage();p.on('pageerror',e=>{exports.errs.push(e.message);console.log('PAGEERROR',e.message,e.stack?.split('\n')[1])});await p.goto(url);await p.waitForSelector('#ay .aya',{state:'attached'});await p.waitForTimeout(1300);return p};
let ok=0,bad=0;exports.t=(n,c,x='')=>{c?ok++:bad++;console.log(c?'  ok  ':'FAIL  ',n,x)};exports.sum=()=>console.log(`== ${ok} ok, ${bad} fail`);
/* the tools behind an ayah's number; sound settings; end of listening */
exports.ay=async(p,k,w)=>{const q='#a'+k.replace(':','-');await p.locator(q+' .ak').first().click();await p.click(`#ays [data-do=${w}]`)};
exports.snd=async(p,o,v)=>{await p.click('#aset');await p.click(`#lp [data-lo=${o}][data-v="${v}"]`);await p.click('#lp [data-lx]')};
exports.off=async p=>{await p.click('#aset');await p.click('#lp [data-ls0]')};
exports.tmp=()=>fs.mkdtempSync('/tmp/td-');
