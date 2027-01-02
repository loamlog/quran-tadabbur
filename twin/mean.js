/* The Thai that answers a part of an ayah: whole phrases of the translation the notebook has, never words strung together and never a letter changed. D = data/phrase.json (tools/phrase.py).
   Used by the room and by tools/phrase-report.js, so what is counted is what is shown. */
(function(g){
const fit=(D,a)=>{const n=D?.n[a.k];return n&&n[0]==a.th.length?n:null};/* the translation has been changed since: its places are no longer known */
/* how: phrase = only the phrases these words stand in · short = the ayah is that phrase, or hardly longer · full = no division is known close enough, so all of it */
function part(D,a,u,v){const N=a.w.length,n=fit(D,a),P=n&&D.p[a.k],all={how:N<=v-u+Math.max(3,(v-u)*.4)?'short':'full',w:[0,N],t:[0,a.th.length],L:P||[[0,N,0,a.th.length]],eye:n?n[1]:0};if(!P)return all;const L=P.filter(p=>p[1]>u&&p[0]<v),w=[L[0][0],L.at(-1)[1]];if(w[0]==0&&w[1]==N)return all;
  if(w[1]-w[0]>v-u+Math.max(5,(v-u)*.8))return{...all,how:all.how};return{how:'phrase',w,t:[L[0][2],L.at(-1)[3]],L,eye:n[1]}}
/* the places in the translation of one word; [] where they are not certain */
const word=(D,a,i)=>fit(D,a)&&D.h[a.k]?.[i]||[];
g.TwinMean={part,word,fit};if(typeof module!='undefined')module.exports=g.TwinMean})(typeof globalThis!='undefined'?globalThis:this);
