// Arena de Honra: cache no aparelho. Modelos, sons, efeitos, idiomas, prévias e as bibliotecas (three.js) ficam guardados;
// a página é buscada na rede primeiro (para pegar atualizações) e cai no cache sem internet.
// O nome do cache vem do ?v= do registro (SWV no index.html): mude o SWV quando trocar algum arquivo dessas pastas.
const V='arena-'+(new URL(location).searchParams.get('v')||'0');
self.addEventListener('install',()=>self.skipWaiting());
self.addEventListener('activate',e=>e.waitUntil((async()=>{for(const k of await caches.keys())if(k.startsWith('arena-')&&k!==V)await caches.delete(k);await self.clients.claim()})()));
const ASSET=/\/(modelos|sons|efeitos|idiomas|previas)\/|three|GLTFLoader|SkeletonUtils|three-vrm|meshopt|\.(png|webp|mp3|glb)(\?|$)/;
self.addEventListener('fetch',e=>{const q=e.request;if(q.method!=='GET')return;
  if(q.mode==='navigate'){e.respondWith((async()=>{const c=await caches.open(V);try{const r=await fetch(q);if(r.ok)c.put(q,r.clone());return r}catch(er){return (await c.match(q))||(await c.match('./'))||Response.error()}})());return}
  if(!ASSET.test(q.url))return;
  e.respondWith((async()=>{const c=await caches.open(V),m=await c.match(q);if(m)return m;const r=await fetch(q);if(r.ok||r.type==='opaque')c.put(q,r.clone()).catch(()=>{});return r})())});
