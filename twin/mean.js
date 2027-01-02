/* The Thai that answers a part of an ayah: whole phrases of the translation the notebook has, never words strung together and never a letter changed. D = data/phrase.json (tools/phrase.py).
   Used by the room and by tools/phrase-report.js, so what is counted is what is shown. */
(function(g){
/* the fingerprint of the translation (FNV-1a, as in tools/phrase.py): one letter changed, even at the same length, and its places are no longer used; all of the translation is shown instead */
const fp=s=>{let h=2166136261;for(let i=0;i<s.length;i++)h=Math.imul(h^s.charCodeAt(i),16777619)>>>0;return h.toString(16).padStart(8,'0')},K=new Map;
const sound=(D,a)=>{let c=0,e=0;for(const q of D.p[a.k]||[]){if(q[0]!=c||q[1]<=q[0]||q[2]<e||q[3]<=q[2]||q[3]>a.th.length)return 0;c=q[1];e=q[3]}if(D.p[a.k]&&c!=a.w.length)return 0;const h=D.h[a.k];for(const i in h)if(!(+i<a.w.length)||h[i].some(q=>q[0]<0||q[1]<=q[0]||q[1]>a.th.length))return 0;return 1};
const fit=(D,a)=>{const n=D?.n[a.k];if(!n)return null;const c=K.get(a.k);if(c&&c[0]==a.th&&c[1]==D)return c[2];const r=fp(a.th)==n[0]&&sound(D,a)?n:null;K.set(a.k,[a.th,D,r]);return r};
/* how: phrase = only the phrases these words stand in · short = the ayah is that phrase, or hardly longer · full = no division is known close enough, so all of it */
function part(D,a,u,v){const N=a.w.length,n=fit(D,a),P=n&&D.p[a.k],all={how:N<=v-u+Math.max(3,(v-u)*.4)?'short':'full',w:[0,N],t:[0,a.th.length],L:P||[[0,N,0,a.th.length]],eye:n?n[1]:0};if(!P)return all;const L=P.filter(p=>p[1]>u&&p[0]<v),w=[L[0][0],L.at(-1)[1]];if(w[0]==0&&w[1]==N)return all;
  if(w[1]-w[0]>v-u+Math.max(5,(v-u)*.8))return{...all,how:all.how};return{how:'phrase',w,t:[L[0][2],L.at(-1)[3]],L,eye:n[1]}}
/* the places in the translation of one word; [] where they are not certain */
const word=(D,a,i)=>fit(D,a)&&D.h[a.k]?.[i]||[];
g.TwinMean={part,word,fit,fp};if(typeof module!='undefined')module.exports=g.TwinMean})(typeof globalThis!='undefined'?globalThis:this);
