/* Newest files first, last seen copy when offline. Holds app files only: notes are in localStorage and IndexedDB and are never touched here.
   Other apps share this origin, so only caches starting with "tadabbur-" may be deleted. */
const C='tadabbur-1';
addEventListener('install',e=>{skipWaiting();e.waitUntil(caches.open(C).then(c=>c.addAll(['./','qpc.woff2','data/meta.json','data/tr.json','data/stops.json','data/q0.json'])))});
addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(n=>n.startsWith('tadabbur-')&&n!=C).map(n=>caches.delete(n)))).then(()=>clients.claim())));
addEventListener('fetch',e=>{const u=new URL(e.request.url),font=/^fonts\.(googleapis|gstatic)\.com$/.test(u.host);if(e.request.method!='GET'||u.origin!=location.origin&&!font||u.pathname.includes('/au/'))return;
  e.respondWith(fetch(e.request.mode=='navigate'?new Request(e.request.url,{cache:'no-cache'}):e.request).then(r=>{if(r.ok||r.type=='opaque'){const c=r.clone();e.waitUntil(caches.open(C).then(k=>k.put(e.request.mode=='navigate'?'./':e.request,c)).catch(()=>{}))}return r})
    .catch(async x=>{const m=await caches.match(e.request.mode=='navigate'?'./':e.request,{ignoreVary:true});if(m)return m;throw x}))});
