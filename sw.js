/* Newest files first, last seen copy when offline or when the network is slow. Holds app files only: notes are in localStorage and IndexedDB and are never touched here.
   Other apps share this origin, so only caches starting with "tadabbur-" may be deleted. "tadabbur-au" = recitation the reader chose to keep: never delete it here. */
/* "tadabbur-mushaf" = the drawn mushaf pages already opened. Their address carries a version, so a kept one never goes stale and is not asked for again. */
const C='tadabbur-3',AU='tadabbur-au',MU='tadabbur-mushaf';
addEventListener('install',e=>{skipWaiting();e.waitUntil(caches.open(C).then(c=>c.addAll(['./','qpc.woff2','data/meta.json','data/tr.json','data/stops.json','data/acts.json','data/q0.json'])))});
addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(n=>n.startsWith('tadabbur-')&&n!=C&&n!=AU&&n!=MU).map(async n=>{const a=await caches.open(n),b=await caches.open(C);for(const r of await a.keys())if(!await b.match(r))await b.put(r,await a.match(r));return caches.delete(n)}))).then(()=>clients.claim())));
addEventListener('fetch',e=>{const u=new URL(e.request.url),font=/^fonts\.(googleapis|gstatic)\.com$/.test(u.host);if(e.request.method=='GET'&&u.host=='cdn.quran.ws'){e.respondWith(caches.open(MU).then(async c=>{const m=await c.match(u.href);if(m)return m;const r=await fetch(e.request);if(r.ok)e.waitUntil(c.put(u.href,r.clone()).catch(()=>{}));return r}));return}
  if(e.request.method!='GET'||u.origin!=location.origin&&!font)return;
  /* nabr/ is an app of its own with its own worker */if(u.pathname.includes('/nabr/'))return;
  if(u.pathname.includes('/au/')){if(!e.request.headers.has('range'))e.respondWith(caches.open(AU).then(c=>c.match(e.request)).then(m=>m||fetch(e.request)));return}
  const key=e.request.mode=='navigate'?'./':e.request,old=()=>caches.match(key,{ignoreVary:true});
  const net=fetch(e.request.mode=='navigate'?new Request(e.request.url,{cache:'no-cache'}):e.request).then(r=>{if(r.ok||r.type=='opaque'){const c=r.clone();e.waitUntil(caches.open(C).then(k=>k.put(key,c)).catch(()=>{}))}return r});
  /* a slow line gets the copy already here after 4 seconds; the new one still arrives for next time */
  e.waitUntil(net.catch(()=>{}));
  e.respondWith(new Promise((ok,no)=>{const t=setTimeout(()=>old().then(m=>m&&ok(m)),4000);net.then(r=>{clearTimeout(t);ok(r)},async x=>{clearTimeout(t);const m=await old();m?ok(m):no(x)})}))});
