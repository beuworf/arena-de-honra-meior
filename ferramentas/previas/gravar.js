// Gravador das prévias das classes (previas/wN.webp): joga na Vila com o robô do laboratório (tools/lab-bot.js) e grava 56 quadros de 288×162.
// Como usar: 1) copie o index.html para uma página de teste e, antes do "});" que fecha o script do jogo, ponha window.__X={ev:s=>eval(s)};
// defina também window.__errs=[] antes do jogo; 2) sirva a pasta com um servidor local que aceite POST de wN.bin e grave o arquivo;
// 3) na página, com a qualidade Alta, carregue este arquivo e rode: await __recInit(); await __many([{w:0,warm:4,load:7000},{w:1,warm:4}, ...]);
//    (warm = segundos de luta antes de gravar; 7 para o Mago, Necromante, Xamã e os que montam coisas); __sheet([nomes],[quadros],colunas) mostra uma folha;
// 4) python montar.py pasta_dos_bin ../../previas   5) mude o SWV no index.html
window.__recInit=async()=>{const s=(await(await fetch('/tools/lab-bot.js')).text()).replace('return{begin,run,st,ST}','return{begin,run,st,ST,think}');__X.ev(s);
 __X.ev(`window.__lb=loopBody;loopBody=function(){};window.__rf=renderFrame;renderFrame=function(){};1`);
 const c=window.__cv=document.createElement('canvas');c.width=288;c.height=162;window.__cx=c.getContext('2d',{alpha:false});__cx.imageSmoothingQuality='high';
 // K = {w, warm, ang0, ang1, dist, h}
 __X.ev(`window.__cam=(K,f)=>{const e=.5-.5*Math.cos(f/55*Math.PI),S0=window.__cs||(window.__cs={x:p.x,z:p.z,y:p.f});S0.x+=(p.x-S0.x)*.4;S0.z+=(p.z-S0.z)*.4;S0.y+=Math.atan2(Math.sin(p.f-S0.y),Math.cos(p.f-S0.y))*(f?.05:.12);
  const a=S0.y+K.a0+(K.a1-K.a0)*e,d=K.d*(p.gi>0?1.9:1);C.fov=40;C.near=.3;C.aspect=16/9;C.updateProjectionMatrix();C.position.set(S0.x+Math.sin(a)*d,K.h,S0.z+Math.cos(a)*d);C.lookAt(S0.x,1.05,S0.z);C.updateMatrixWorld(true);OCU.uOcA.value.copy(C.position);OCU.uOcB.value.set(p.x,p.y+1,p.z);try{natCull()}catch(_){}};
 window.__stp=(K,dt,i)=>{p.hp=PMX;if(K.st!==undefined)pst=K.st;if(i%4==0){LAB.ST.pf.reac=1;LAB.think()}
  const al=E.filter(e=>e.hp>0&&!e.dorm&&Math.hypot(e.x-p.x,e.z-p.z)<12).length;if(al<(K.n||4)&&i%6==0){const e=spawn((K.en||['n','n','n','r'])[(Math.random()*4)|0]);const a=Math.random()*PI2,r=K.r||6;e.x=p.x+Math.sin(a)*r;e.z=p.z+Math.cos(a)*r;e.mx*=3;e.hp=e.mx}
  if(Math.hypot(p.x,p.z-4)>6){J.x=-p.x;J.z=4-p.z;const l=Math.hypot(J.x,J.z);J.x/=l;J.z/=l}
  __lb(last+dt)};
 window.__txt=(x,W,H)=>{const v=new THREE.Vector3();x.textAlign='center';x.textBaseline='middle';for(const q of DN){v.set(q.x,q.y,q.z).project(C);if(v.z>1)continue;const big=q.d.classList.contains('big'),cr=q.d.classList.contains('crit');x.font='800 '+(big||cr?14:10)+'px '+getComputedStyle(q.d).fontFamily;x.lineWidth=3;x.strokeStyle='#1a1410';x.fillStyle=q.d.style.color||(cr?'#ff8a3a':big?'#f7c85c':'#fff');const X=(v.x+1)/2*W,Y=(1-v.y)/2*H;x.strokeText(q.d.textContent,X,Y);x.fillText(q.d.textContent,X,Y)}};1`)};
window.__rec=async(K)=>{const N=K.N||144,W=ms=>new Promise(r=>setTimeout(r,ms));K=Object.assign({a0:.9,a1:2.2,d:4.7,h:2.1,warm:5},K);
 __X.ev(`window.__K=${JSON.stringify(K)};window.__cs=null;LAB.begin(__K.w,0,'estrategico',1,1,0);p.x=0;p.z=4;p.f=0;1`);
 await W(K.load||2500);const T0=performance.now();let n=0;const st=31.25,wn=Math.round(K.warm*32);
 for(let i=0;i<wn;i++){__X.ev(`__stp(__K,${st},${i});__cam(__K,0)`);n++;if(i%4==3){const w=T0+n*st-performance.now();await W(Math.max(0,w))}}
 const fr=[],sc=[];for(let f=0;f<N;f++){for(let s=0;s<2;s++){__X.ev(`__stp(__K,${st},${wn+f*2+s})`);n++}
  __X.ev(`__cam(__K,${f});__rf()`);const src=__X.ev('R.domElement');__cx.drawImage(src,0,0,288,162);{const D=__cx.getImageData(48,20,192,130).data;let b=0;for(let i=0;i<D.length;i+=16){const R=D[i],G=D[i+1],B=D[i+2];if(R<90&&G<80&&B>=G-4&&R+G+B<235&&R+G+B>90||R>200&&G<235&&B<110&&R-G>25)b++}sc.push(b/(D.length/16)-Math.min(6,__X.ev('DN.length'))*.012)}__X.ev('__txt')(__cx,288,162);
  fr.push(await new Promise(r=>__cv.toBlob(r,'image/webp',K.q||.42)));await W(Math.max(0,T0+n*st-performance.now()))}
 let bi=0,bs=1e9;for(let i=0;i+56<=N;i+=2){let a=0;for(let k=0;k<56;k++){const v=sc[i+k];a+=v>.22?v*4:v}if(a<bs){bs=a;bi=i}}fr.splice(0,bi);fr.length=56;
 const parts=[];for(const b of fr){const h=new Uint32Array([b.size]);parts.push(h,b)}const bl=new Blob(parts);await fetch('/'+(K.nm||'w'+K.w)+'.bin',{method:'POST',body:bl});window.__fr=window.__fr||{};__fr[K.nm||'w'+K.w]=fr;
 return JSON.stringify([K.nm||K.w,bi,+(bs/56).toFixed(3),bl.size,Math.round(performance.now()-T0),__X.ev('JSON.stringify([VRMS.v&&VRMS.v.rouK,LAB.ST.err|0,LAB.ST.em,p.x|0,p.z|0,E.length])'),__errs.slice(0,3)])};
window.__many=async l=>{window.__jr=[];for(const k of l)try{__jr.push(await __rec(k))}catch(e){__jr.push(String(e))}window.__jd=1};window.__sheet=async(nms,ks,cols)=>{let o=document.getElementById('__sh');if(o)o.remove();o=document.createElement('canvas');o.id='__sh';o.width=1260;o.height=1000;o.style.cssText='position:fixed;left:0;top:0;width:1260px;height:1000px;z-index:999999;visibility:visible;background:#222';document.body.append(o);const x=o.getContext('2d');const cw=1260/cols,ch=cw*9/16+12;let i=0;for(const n of nms)for(const k of ks){const im=await createImageBitmap(__fr[n][k]);const X=(i%cols)*cw,Y=Math.floor(i/cols)*ch;x.drawImage(im,X,Y,cw-2,cw*9/16);x.fillStyle='#fff';x.font='10px sans-serif';x.fillText(n+' q'+k,X+3,Y+ch-2);i++}return i};
