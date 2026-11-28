// Trailer: grava uma cena do jogo quadro a quadro (30 qps), com o cartão do chefe e legendas
// controlados pelo relógio do jogo. Registra os sons (sfx) por quadro para montar o áudio depois.
// uso: node trailer.js <cena>
const H=require('./h.js');const fs=require('fs');
const S={
 vila:{w:0,lv:1,pp:[0,8],en:['n','n','n','r','c','b','n','k','n','e','n','r'],fr:150,cam:'game',cap:['14 CLASSES','combos, defesa, esquiva e golpes carregados',20,130]},
 brunilda:{w:2,lv:1,pp:[0,6],boss:'F1',bp:[0,-3],fr:120,cam:'boss',en:['n','n']},
 deserto:{w:6,lv:3,pp:[0,9],en:['n','r','n','c','n','k','n','b','n','e'],fr:120,cam:'game',cap:['7 FASES','da vila ao pico gelado',15,105]},
 farao:{w:7,lv:3,pp:[0,7],boss:'F3',bp:[0,-1],fr:110,cam:'boss'},
 castelo:{w:8,lv:5,pp:[0,9],en:['n','n','r','k','c','n','b','n','e','n','r'],fr:110,cam:'game',cap:['COOPERATIVO ONLINE','jogue com um amigo no celular ou no PC',12,98]},
 demonio:{w:9,lv:5,pp:[0,8],boss:'F5',bp:[0,-2],fr:110,cam:'boss'},
 valrei:{w:1,lv:7,pp:[0,7],boss:'F6',bp:[0,-1],fr:130,cam:'boss',race:8}
};
const name=process.argv[2],C=Object.assign({},S[process.argv[2]]);if(process.env.FR)C.fr=+process.env.FR;const OUT=__dirname+'/tr/'+name+'/';fs.mkdirSync(OUT,{recursive:true});
(async()=>{const h=await H.open({w:1280,h:720,aset:'{"cm":1,"ql":2,"res":720,"ol":1,"sh":1,"fx":1,"gr":1}'});
 const ev=s=>h.ev(s=>__X.ev(s),s);
 await h.setup(C.w,C.race||0,0);await h.pg.waitForTimeout(5000);
 await ev(`LV=${C.lv};pal(${C.lv-1});for(const e of E)e.hp=0;p.x=${C.pp[0]};p.z=${C.pp[1]};p.f=Math.PI`);
 await h.pg.waitForTimeout(C.boss=='F6'||C.boss=='F7'?9000:2500);
 await h.ev(()=>{window.__noR=1;__T.pre=null;
   for(let i=0;i<30;i++){window.__vt+=1000/60;__X.loopBody(window.__vt)}
   // legenda
   const d=document.createElement('div');d.id='trcap';d.innerHTML='<div class="a"></div><div class="b"></div>';document.body.appendChild(d);
   const st=document.createElement('style');st.textContent='#trcap{position:fixed;left:0;right:0;bottom:9%;z-index:70;text-align:center;pointer-events:none;opacity:0}#trcap .a{font:900 64px/1 Cinzel,Georgia,serif;letter-spacing:.08em;color:#f7c85c;-webkit-text-stroke:2px #1a0d06;text-shadow:0 4px 0 #1a0d06,0 0 24px rgba(255,150,40,.5)}#trcap .b{font:italic 600 26px Georgia,serif;color:#f2ead8;text-shadow:0 2px 4px #000;margin-top:8px}';document.head.appendChild(st);
   for(const el of document.body.children)if(!['CANVAS','SCRIPT','STYLE'].includes(el.tagName)&&el.id!='bcard'&&el.id!='trcap'){el.style.visibility='hidden'}for(const c of document.querySelectorAll('canvas'))c.style.visibility='visible';window.__SF=[];window.__F=0;__X.ev("sfx=(k)=>{__SF.push([__F,k])}")});
 if(C.en)await ev(`(()=>{const ks=${JSON.stringify(C.en)};ks.forEach((k,i)=>{const e=spawn(k);const a=-1.3+i*(2.6/ks.length);const r=5+(i%3)*2.2;e.x=p.x+Math.sin(a)*r;e.z=p.z-3-Math.cos(a)*r;e.mx*=5;e.hp=e.mx})})()`);
 if(C.boss)await ev(`(()=>{const e=spawn('${C.boss}',1);e.x=${C.bp[0]};e.z=${C.bp[1]};window.__b=e;bossCard('${C.boss}');clearTimeout(bossCard.t);sfx('boss')})()`);
 for(let f=0;f<C.fr;f++){
  await h.ev(([f,C])=>{const X=__X;window.__F=f;
   for(let s=0;s<2;s++){X.p.hp=X.ev('PMX');const P=X.p,J=X.J;let q=null,bd=1e9;for(const e of X.E){if(e.hp<=0)continue;const d=Math.hypot(e.x-P.x,e.z-P.z);if(d<bd){bd=d;q=e}}
    const rng=[3,4,5,6,9,10,11].includes(C.w)?7:2.4;
    if(C.boss&&f<70){J.x=0;J.z=0;if(q)P.f=Math.atan2(q.x-P.x,q.z-P.z)}
    else if(q){const dx=q.x-P.x,dz=q.z-P.z;const cd=window.__gd||{x:0,z:-1};const cl=Math.hypot(cd.x,cd.z)||1,fx=cd.x/cl,fz=cd.z/cl,mv=(u,v,k)=>{J.x=(u*-fz+v*fx)*k;J.z=-(u*fx+v*fz)*k};if(bd>rng){mv(dx/bd,dz/bd,1)}else{mv(dx/bd,dz/bd,.2);if((f+s)%3==0)P.bl=.25;if(f%23==11)P.bh=.25}}else{J.x=0;J.z=0}
    if(!C.boss&&X.E.filter(e=>e.hp>0).length<6){const e=X.ev("spawn(['n','r','k','c'][Math.random()*4|0])");const a=Math.random()*2.4-1.2;e.x=P.x+Math.sin(a)*9;e.z=P.z-Math.cos(a)*9;e.mx*=5;e.hp=e.mx}
    window.__vt+=1000/60;X.loopBody(window.__vt);{const v=new X.THREE.Vector3();X.C.getWorldDirection(v);window.__gd={x:v.x,z:v.z}}}
   // câmera
   const Cm=X.C,P=X.p;if(C.cam=='boss'){const b=window.__b;if(b){const k=Math.min(1,f/C.fr),e=k*k*(3-2*k),a0=Math.atan2(C.pp[0]-b.x,C.pp[1]-b.z),ang=a0+.95-e*.35,dist=9.5-e*2.2,mx=(b.x*2+P.x)/3,mz=(b.z*2+P.z)/3,bh=b.k=='F3'?3:2.4;
     Cm.position.set(mx+Math.sin(ang)*dist,1.7+e*.9,mz+Math.cos(ang)*dist);Cm.lookAt(mx,bh,mz);Cm.updateMatrixWorld(true)}}
   if(C.cam=='game'){let sx=0,sz=0,sw=0;for(const e of X.E){if(e.hp<=0)continue;const d=Math.hypot(e.x-P.x,e.z-P.z);if(d>13)continue;const w=1/(1+d);sx+=e.x*w;sz+=e.z*w;sw+=w}
     const tx=sw?sx/sw:P.x+Math.sin(P.f),tz=sw?sz/sw:P.z+Math.cos(P.f),ya=Math.atan2(tx-P.x,tz-P.z);if(window.__cy===undefined)window.__cy=ya;let dy=ya-window.__cy;while(dy>Math.PI)dy-=2*Math.PI;while(dy<-Math.PI)dy+=2*Math.PI;window.__cy+=dy*.06;
     const cy=window.__cy;if(window.__cx===undefined){window.__cx=P.x;window.__cz=P.z}window.__cx+=(P.x-window.__cx)*.15;window.__cz+=(P.z-window.__cz)*.15;
     Cm.position.set(window.__cx-Math.sin(cy)*6.3,3.7,window.__cz-Math.cos(cy)*6.3);Cm.lookAt(window.__cx+Math.sin(cy)*3,1.1,window.__cz+Math.cos(cy)*3);Cm.updateMatrixWorld(true)}
   // cartão do chefe e legenda pelo relógio do jogo
   const t=f*1000/30;for(const a of document.getAnimations()){const tg=a.effect&&a.effect.target;if(tg&&tg.closest&&tg.closest('#bcard')){a.pause();a.currentTime=t}}
   if(C.boss&&f==104){const el=document.getElementById('bcard');el.classList.remove('on');el.innerHTML=''}
   const cp=document.getElementById('trcap');if(C.cap){const[a,b,t0,t1]=C.cap;cp.children[0].textContent=a;cp.children[1].textContent=b;const o=f<t0?0:f<t0+10?(f-t0)/10:f<t1?1:f<t1+10?1-(f-t1)/10:0;cp.style.opacity=o;cp.style.transform='translateY('+((1-o)*16)+'px)'}
   X.renderFrame()},[f,C]);
  if(process.env.DBG&&f%3==0)console.log(f,await ev("JSON.stringify([p.x.toFixed(1),p.z.toFixed(1),E.filter(e=>e.hp>0).map(e=>e.k+':'+e.x.toFixed(0)+','+e.z.toFixed(0)+':'+e.hp.toFixed(0)).join(' ')])"));
  await h.pg.screenshot({path:OUT+String(f).padStart(4,'0')+'.png'})}
 fs.writeFileSync(OUT+'sfx.json',JSON.stringify(await h.ev(()=>window.__SF)));
 console.log(name,'ok',C.fr,'quadros',h.errs.slice(0,3));await h.b.close()})();
