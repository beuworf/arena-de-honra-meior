// Grava cenas verticais do jogo, quadro a quadro (30 qps), sem HUD. uso: node grav.js <cena> [cena...]   (FR=n corta; T=1 só 6 quadros espaçados)
const lib=require('./abrir.js');const {spawn}=require('child_process');const fs=require('fs'),path=require('path');
const OUT=process.env.OUT||__dirname+'/bruto';fs.mkdirSync(OUT,{recursive:true});const C=require('./cenas.js');
(async()=>{for(const nome of process.argv.slice(2)){const c=Object.assign({f:0,w:0,fase:1,nv:20,dif:1,modo:'pro',d:6.2,h:2.9,an:.6,gira:.12,fov:46,sol:1,pre:20},C[nome]);if(process.env.FR)c.f=+process.env.FR;
 const VW=1080,VH=1920;
 await lib('pc',{esp:1500,set:{res:1920,cm:1,sh:1,ql:2,ol:1,fx:1,gr:1,nb:c.nb||0},init:`localStorage.setItem('arena_botn','${c.nb||0}');localStorage.setItem('arena_botiq','${c.iq??2}');`},async a=>{
  await a.pg.setViewportSize({width:VW,height:VH});
  if(c.w==4)await a.ev(`{const k=${c.fera??2};an.type=k;an.max=[110,70,60][k];an.hp=an.max;AM2.color.setHex(AN[k][1]);AM2.map=k==1?TSTR:TFUR;anLook(k)};1`);   // fera do Selvagem: 0 boi, 1 burro, 2 lobo
  await a.begin(c.w,c.dif,c.modo,c.fase,c.nv);
  await a.ev(`(()=>{document.querySelectorAll('body>*:not(canvas)').forEach(e=>e.style.visibility='hidden');const st=document.createElement('style');st.textContent='body>*:not(canvas){visibility:hidden!important}';document.head.appendChild(st);
   RES=1920;rs();window.SF_=[];window.F_=0;const s0=sfx;sfx=(k,rt,vg)=>{SF_.push([F_,k,+(vg||1).toFixed(2)])};achFlag=()=>{};toast=()=>{};
   window.G_={ang:${c.an},lx:null,lab:${c.lab?1:0},
    limpa:()=>{for(const e of E)e.hp=0;for(let i=E.length-1;i>=0;i--){const e=E[i];E.splice(i,1);enRelE(e)}EP.length&&EP.splice(0).forEach(a=>a.m&&a.m.parent&&a.m.parent.remove(a.m))},
    mk:(k,x,z,hp)=>{const e=k[0]=='X'?zSpawn(+k.slice(1)):spawn(k,1);e.x=x;e.z=z;e.y=0;if(hp){e.hp=e.mx=hp}return e},
    roda:(k,r,ks,hp,a0=0,arc=PI2)=>{const L=[];for(let i=0;i<k;i++){const a=a0+i/k*arc,q=r*(1+.25*((i*7)%3-1));L.push(G_.mk(ks[i%ks.length],p.x+Math.sin(a)*q,p.z+Math.cos(a)*q,hp))}return L},
    perto:()=>{let q=null,b=99;for(const e of E)if(e.hp>0&&!e.dorm&&e.k!='fz'){const d=Math.hypot(e.x-p.x,e.z-p.z);if(d<b){b=d;q=e}}return[q,b]},
    passo:()=>{if(MS.on)msClear();sp=${c.ond?'sp':'1e9'};bsp=1e9;LT=20;p.hp=PMX;${c.vivo?'':'p.inv=9;'}loopBody(last+16.7)}};
   return 1})()`);
  if(c.carga){await a.ev(c.carga+';1');await a.W(6000)}
  for(let z=0;c.espera&&z<60&&!(await a.ev('!!('+c.espera+')'));z++)await a.W(500);
  await a.ev(`(()=>{G_.limpa();msClear();${c.ini||''};for(let i=0;i<${c.pre};i++){G_.passo();${c.aqc||''}}return 1})()`);
  await a.W(c.esp2||2500);
  const T=process.env.T,arq=OUT+'/'+nome+'.mp4';let ff=null;
  if(!T)ff=spawn('ffmpeg',['-loglevel','error','-y','-f','image2pipe','-c:v','mjpeg','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','14','-pix_fmt','yuv420p',arq],{stdio:['pipe','inherit','inherit']});
  await a.ev(`window.C_=C.clone();1`);let t0=Date.now();
  for(let f=0;f<c.f;f++){const pinta=!T||f%Math.max(1,Math.floor(c.f/+T))==0;
   const r=await a.ev(`(()=>{F_=${f};const f=${f},t_=f/30;for(let s_=0;s_<2;s_++){${c.act||''};G_.passo()}
    // câmera: segue o herói (ou o alvo da cena) com folga e gira devagar
    const alvo=(()=>{${c.alvo||'return [p.x,p.y*.35+1.05,p.z]'}})(),q=G_;if(!q.lx)q.lx=alvo.slice();for(let i=0;i<3;i++)q.lx[i]+=(alvo[i]-q.lx[i])*.22;
    const aC=q.ang+t_*${c.gira},ds=${c.dist||c.d},hh=${c.alt||c.h},sk=Math.min(.5,shake)*.22,j=()=>(Math.random()-.5)*sk;
    const c2=C;c2.fov=${c.fov};c2.near=.3;c2.far=140;c2.aspect=${VW}/${VH};const x=q.lx[0]+Math.sin(aC)*ds,z=q.lx[2]+Math.cos(aC)*ds;c2.position.set(x+j(),Math.max(hh+q.lx[1]-1.05,terH(x,z)+.4)+j(),z+j());c2.lookAt(q.lx[0]+j(),q.lx[1]+${c.oy||.15},q.lx[2]+j());c2.updateProjectionMatrix();c2.updateMatrixWorld(true);
    if(!${pinta})return '';const oc=[];{const dx=Math.sin(aC),dz=Math.cos(aC);for(const e of E)if(e.g&&e.g.visible){const v=(e.x-q.lx[0])*dx+(e.z-q.lx[2])*dz,l=Math.abs((e.x-q.lx[0])*dz-(e.z-q.lx[2])*dx);if(v>${c.corta??1.3}&&l<${c.lado??3}&&!(e.y>1.2)){e.g.visible=false;oc.push(e.g)}}for(const m of MCS)if(m.hb)m.hb.visible=false;if(VND.g&&VND.g.visible){VND.g.visible=false;oc.push(VND.g)}for(const d of DR){const g=d.m||d.g;if(g&&g.visible){g.visible=false;oc.push(g)}}}R.render=__R0;SKYD.visible=true;SKYD.position&&SKYD.position.copy(c2.position);renderFrame();const u=R.domElement.toDataURL('image/jpeg',.95);for(const g of oc)g.visible=true;R.render=()=>{};return u})()`);
   if(r){const b=Buffer.from(r.split(',')[1],'base64');if(T)fs.writeFileSync(`${OUT}/t_${nome}_${String(f).padStart(3,'0')}.jpg`,b);else if(!ff.stdin.write(b))await new Promise(k=>ff.stdin.once('drain',k))}}
  if(ff){ff.stdin.end();await new Promise(k=>ff.on('close',k));fs.writeFileSync(OUT+'/'+nome+'.json',JSON.stringify(await a.ev('SF_')))}
  console.log(nome,'ok',c.f,((Date.now()-t0)/c.f).toFixed(0)+'ms/q',await a.ev(`E.length+' '+R.domElement.width+'x'+R.domElement.height`),process.env.DBG?await a.ev(process.env.DBG):'')})}})();
