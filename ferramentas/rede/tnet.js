// cooperativo em rede ruim: mede travadas/teleportes que o convidado vê (jogador do anfitrião e inimigos) e o tráfego
const {chromium}=require('playwright');const N=__dirname+'/node_modules/';const http=require('http');
const getSt=()=>new Promise(r=>http.get('http://127.0.0.1:8898/',s=>{let b='';s.on('data',d=>b+=d);s.on('end',()=>r(JSON.parse(b)))}));
(async()=>{const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader','--no-proxy-server']});const errs={A:[],B:[]};
const mk=async n=>{const ctx=await b.newContext({viewport:{width:480,height:270}});await ctx.addInitScript((brk)=>{window.ARENA_BROKERS=[brk];localStorage.setItem('arena_set',JSON.stringify({cm:0,sh:0,ql:0,res:240,ol:0}));localStorage.setItem('arena_lang','pt');const W0=WebSocket;window.__wsn='';window.WebSocket=function(u,p){const w=new W0(u,p);const s=w.send.bind(w);w.send=d=>{window.__wsn+='>'+(d.byteLength||d.length)+'@'+(d[0]>>4);s(d)};w.addEventListener('message',e=>{window.__wsn+='<'+e.data.byteLength});w.addEventListener('close',e=>{window.__wsn+='[close]'});return w};WebSocket.prototype=W0.prototype;Object.assign(WebSocket,W0)},process.env.BRK||'ws://127.0.0.1:8898/mqtt');
  const pg=await ctx.newPage();for(const [r,f] of [[/three\.min\.js/,'three/build/three.min.js'],[/GLTFLoader\.js/,'three/examples/js/loaders/GLTFLoader.js'],[/SkeletonUtils\.js/,'three/examples/js/utils/SkeletonUtils.js'],[/three-vrm/,'@pixiv/three-vrm/lib/three-vrm.min.js'],[/meshopt_simplifier\.js/,'meshopt_simplifier.js']])await pg.route(r,q=>q.fulfill({path:N+f}));
  pg.on('pageerror',e=>errs[n].push(e.message));await pg.goto('http://127.0.0.1:8766/t3.html#dbg');await pg.waitForTimeout(2500);return pg};
const A=await mk('A'),B=await mk('B'),ev=(pg,f,a)=>pg.evaluate(f,a),tap=(pg,s)=>pg.evaluate(s=>document.querySelector(s).dispatchEvent(new PointerEvent('pointerdown',{bubbles:true})),s);
await tap(A,'[data-m="1"]');await A.waitForTimeout(300);await tap(A,'[data-m="0"]');try{await A.waitForFunction(()=>__X.ev('scr')=='lobby',null,{timeout:30000})}catch(e){console.log('PRESO',await ev(A,()=>__X.ev('scr')+' ws='+window.__wsn.slice(0,400)+' msg='+document.body.innerText.slice(0,300)));process.exit(1)}const code=await ev(A,()=>document.getElementById('lc').textContent);
await tap(B,'[data-m="1"]');await tap(B,'[data-m="1"]');await B.waitForTimeout(300);await ev(B,c=>{document.getElementById('jc').value=c},code);await tap(B,'#jgo');await B.waitForFunction(()=>__X.ev('scr')=='lobby',null,{timeout:30000});
await tap(A,'[data-rd="1"]');await tap(B,'[data-rd="1"]');await A.waitForFunction(()=>__X.NET.ph=='p',null,{timeout:40000});await B.waitForFunction(()=>__X.NET.ph=='p',null,{timeout:40000});await A.waitForTimeout(3000);
// anfitrião anda em círculo (imortal) com 25 inimigos andando; convidado parado olhando
await ev(A,()=>{setInterval(()=>__X.ev('p.hp=PMX'),50);__X.ev(`(()=>{for(const e of E){e.nk=1;e.hp=0}for(let i=0;i<25;i++){const e=spawn('n');e.x=Math.cos(i)*9;e.z=Math.sin(i)*9;e.mx*=50;e.hp=e.mx;e.cd=99}})()`);
 window.__ang=0;setInterval(()=>{window.__ang+=.05;__X.J.x=Math.cos(__X.__a||0);},50);__X.ev("window.__mv=setInterval(()=>{J.x=Math.sin(__ang);J.z=Math.cos(__ang)},30)")});
await ev(B,()=>__X.ev('p.hp=PMX;setInterval(()=>{p.hp=PMX},50)'));
await ev(A,()=>{window.__noR=1});await ev(B,()=>{window.__noR=1});await A.waitForTimeout(3000);const s0=await getSt();
// coleta no convidado: posição desenhada do jogador remoto e dos inimigos, por quadro
await ev(B,()=>{window.__R=[];window.__go=1;const f=()=>{if(!window.__go)return;const X=__X,r=X.NET.rp[0];const t=performance.now();const es=X.E.filter(e=>e.g&&e.hp>0).slice(0,12).map(e=>[e.id,e.g.position.x,e.g.position.z]);
  window.__R.push([t,r?(r.vx??r.x):0,r?(r.vz??r.z):0,es]);requestAnimationFrame(f)};requestAnimationFrame(f)});
await ev(A,()=>{window.__R=[];window.__go=1;const f=()=>{if(!window.__go)return;const es=__X.E.filter(e=>e.g&&e.hp>0).slice(0,12).map(e=>[e.id,e.g.position.x,e.g.position.z]);window.__R.push([performance.now(),0,0,es]);requestAnimationFrame(f)};requestAnimationFrame(f)});
const DUR=+(process.env.DUR||20000);await B.waitForTimeout(DUR);await ev(B,()=>{window.__go=0});const s1=await getSt();
const R=await ev(B,()=>window.__R);await ev(A,()=>{window.__go=0});const RA=await ev(A,()=>window.__R);let hFr=0;{const L={},S={};for(const r of RA)for(const [id,x,z] of r[3]){const l=L[id];if(l){const dd=Math.hypot(x-l[0],z-l[1]);if(dd<.003)S[id]=(S[id]||0)+(r[0]-l[2]);else{if((S[id]||0)>200)hFr++;S[id]=0}}L[id]=[x,z,r[0]]}}
// métricas: teleporte = salto > 1,2 m num quadro; travada = parado > 150 ms enquanto deveria andar
let tp=0,fr=0,still=0,eTp=0,eFr=0,fps=R.length/(DUR/1000);const eLast={},eStill={};
for(let i=1;i<R.length;i++){const[a,b]=[R[i-1],R[i]];const dt=b[0]-a[0],d=Math.hypot(b[1]-a[1],b[2]-a[2]);if(d>1.2)tp++;if(d<.005){still+=dt}else{if(still>150)fr++;still=0}
  for(const [id,x,z] of b[3]){const l=eLast[id];if(l){const dd=Math.hypot(x-l[0],z-l[1]);if(dd>1.2)eTp++;if(dd<.003){eStill[id]=(eStill[id]||0)+dt}else{if((eStill[id]||0)>200)eFr++;eStill[id]=0}}eLast[id]=[x,z]}}
const sec=(s1.n&&DUR/1000)||1;
console.log(JSON.stringify({fps:+fps.toFixed(1),jogador:{teleportes:tp,travadas:fr},inimigos:{teleportes:eTp,travadas:eFr,paradas_reais_no_host:hFr},kbps_sobe:+((s1.up-s0.up)/sec/1024).toFixed(1),kbps_desce:+((s1.down-s0.down)/sec/1024).toFixed(1),msgs_s:+((s1.n-s0.n)/sec).toFixed(0)}));
console.log('erros',errs.A.slice(0,2),errs.B.slice(0,2));await b.close()})();
