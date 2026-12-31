/* stand-alone copy only: page files travel as JSON, so hand the reader the file it asks for */
{const net=window.fetch.bind(window),K=/(\d{3}|ornaments|qvp_ffi|tajweed)\.(qvp|qvl|words|qvo|wasm|qtd)(?:\.json)?$/;
window.fetch=async u=>{const m=String(u).match(K);if(!m)return net(u);const r=await net(String(u).replace(K,'$1.json'));if(!r.ok)return r;const v=(await r.json())[m[2]];
 return new Response(typeof v=='string'?Uint8Array.from(atob(v),c=>c.charCodeAt(0)):JSON.stringify(v))}}
