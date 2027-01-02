/* Newest files first, the copy kept here when there is no line or it is slow. Only caches that start with "nabr-" belong to this app. The checking work is in localStorage and is never touched here. */
const C='nabr-1',PG='nabr-pages';
addEventListener('install',e=>{skipWaiting();e.waitUntil(caches.open(C).then(c=>c.addAll(['./','app.css','app.js','book.css','reader.js','listen.js','place.js','names.json','engine/qvp.js','engine/qvp_ffi.wasm','data/dots.json','data/care.json','data/pictures.json','../data/meta.json','../qpc.woff2'])))});
addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(n=>n.startsWith('nabr-')&&n!=C&&n!=PG).map(n=>caches.delete(n)))).then(()=>clients.claim())));
addEventListener('fetch',e=>{const u=new URL(e.request.url);if(e.request.method!='GET')return;
 if(u.host=='cdn.quran.ws'||u.host=='quran-reading-sheik-abdullah.vercel.app')return e.respondWith(caches.open(PG).then(async c=>{const m=await c.match(u.href);if(m)return m;const r=await fetch(e.request);if(r.ok||r.type=='opaque')e.waitUntil(c.put(u.href,r.clone()).catch(()=>{}));return r}));
 if(u.origin!=location.origin&&!/^fonts\./.test(u.host)||u.pathname.includes('/au/'))return;
 const key=e.request.mode=='navigate'?'./':e.request,old=()=>caches.match(key,{ignoreVary:true}),net=fetch(e.request.mode=='navigate'?new Request(e.request.url,{cache:'no-cache'}):e.request).then(r=>{if(r.ok||r.type=='opaque'){const c=r.clone();e.waitUntil(caches.open(C).then(k=>k.put(key,c)).catch(()=>{}))}return r});
 e.waitUntil(net.catch(()=>{}));e.respondWith(new Promise((ok,no)=>{const t=setTimeout(()=>old().then(m=>m&&ok(m)),3000);net.then(r=>{clearTimeout(t);ok(r)},async x=>{clearTimeout(t);const m=await old();m?ok(m):no(x)})}))});
