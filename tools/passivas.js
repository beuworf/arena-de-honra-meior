// cada passiva x cada tipo de acerto (m golpe, p tiro físico, q tiro mágico, g magia de área, z raio do Xamã, t raio solto pelo totem): muda alguma coisa contra o controle sem passiva?
// uso: node tools/passivas.js m,p,q,g,z,e   (e = por eventos: abate, dano levado, esquiva, corrida, crítico); sai um JSON por tipo com a diferença contra o controle
const fs=require('fs'),path=require('path');const LF=path.join(__dirname,'lab-fases.js');
let src=fs.readFileSync(LF,'utf8');src=src.slice(0,src.indexOf('(async()=>{const cls='));
const M={exports:{}};new Function('require','module','__dirname','process',src+'\nmodule.exports={open};')(require,M,path.dirname(LF),process);
const G={e:1,m:1,p:3,q:6,g:6,z:11,t:11};
(async()=>{const {b,ev,errs}=await M.exports.open();
 for(const g of process.argv[2].split(',')){
 await ev(`window.__STEP=1;LV=1;dead=false;restart();LAB.begin(${G[g]},1,'pro',3,24,0);R.render=()=>{};1`);await ev('LAB.run(40)');
 const out=await ev(`(()=>{const g='${g}',R0=Math.random,res={};let st0=0,sd=1;const rn=()=>{sd=(sd*16807)%2147483647;return sd/2147483647};
  for(let i=0;i<4;i++)spawn('n');const TT=E.filter(e=>!e.boss&&e.k!='fz'&&e.k!='bx').slice(-4);E.length=0;E.push(...TT);st0=TT.length;const one=ps=>{for(const k in PAS)delete PAS[k];PLG.length=0;sd=77;Math.random=rn;XL.inv=[];invApply();const T=TT;
   
   const mk=[];for(let i=0;i<T.length;i++){const e=T[i];e.hp=e.mx=5000;e.dorm=0;e.stun=0;e.slow=e.burn=e.bleed=e.psn=e.tox=e.toxT=e.icu=e.drN=e.drT=e.drC=e.plg=e.arpT=e.prO=e.pdT=e.embH=0;e.kd=0;e.ice=0;e.weak=0;e.k='n';e.boss=0;e.arm=0;e.x=p.x+(i%2?1:-.6)*(i>1?1.4:1);e.z=p.z+2+i*.4;mk.push([e.x,e.z])}
   if(ps){XL.hs=new Set([ps]);xApply()}p.shd=0;p.gcr=0;for(const k in CD)CD[k]=0;CD.zz=60;const h0=PMX*.5;p.hp=h0;let cr=0,cd0=60;const st={slow:0,stun:0,icu:0,as:0,shd:0,heal:0,cdx:0,pull:0};let lost=0;
   for(let n=0;n<14;n++){for(let i=0;i<T.length;i++){T[i].x=mk[i][0];T[i].z=mk[i][1];T[i].kx=T[i].kz=0;if(T[i].hp<100)T[i].hp=1}
    const X=T.map(e=>e.x);p.f=Math.atan2(T[0].x-p.x,T[0].z-p.z);const hp=p.hp;
    if(g=='m'){p.att=1;p.c={m:1,r:4,a:2,b:0,d:.5,h:.2};strike();p.att=0}
    else if(g=='g')for(const e of T)dmg(e,1);else if(g=='z')zapFrom(p.x,1,p.z,T.slice(0,3),1,[]);else if(g=='t'){TWS=1;for(const e of T.slice(0,3))zapFrom(p.x,1.8,p.z,[e],1,[]);TWS=0}
    else {const a={dmg:1,x:0};const n0=PR.length;shot(p.f,g=='p'?{dmg:1}:{dmg:1,m:MF,g:SG});const q=PR[PR.length-1];q.m.position.set(T[0].x-Math.sin(p.f)*1.2,1,T[0].z-Math.cos(p.f)*1.2)}
    st.pull+=T.some((e,i)=>Math.abs(e.x-X[i])>.05)?1:0;
    for(let k=0;k<7;k++){t+=.05;const h=p.hp;p.hp=Math.max(p.hp,h);projUpd(.05);pasTick(.05);supTick();for(const e of T){if(e.burn>0){e.hp-=.7*.05;e.burn-=.05}if(e.bleed>0){e.hp-=.6*.05;e.bleed-=.05}if(e.psn>0){e.hp-=.8*.05;e.psn-=.05}if(e.tox>0&&e.toxT>t)e.hp-=1.2*e.tox*.05}}
    for(const e of T){if(e.slow>0)st.slow++;if(e.stun>0)st.stun++;if(e.icu>t)st.icu++}st.as+=PAS.frnT>t?1:0;st.shd=Math.max(st.shd,p.shd||0)}
   st.heal=+(p.hp-h0).toFixed(2);st.cdx=+(60-(CD.zz||0)).toFixed(2);let d=0;for(const e of T)d+=5000-e.hp;st.dano=+d.toFixed(1);Math.random=R0;return st};
  const ev1=ps=>{one(ps);Math.random=rn;sd=5;const st={};for(const k in PAS)delete PAS[k];XL.hs=new Set(ps?[ps]:[]);XL.kCre=XL.kCon=XL.kExe=XL.kTrf=0;xApply();const T=TT;for(const e of T){e.hp=e.mx=5000;e.x=p.x+rn()*2-1;e.z=p.z+1.5;e.cd=0;e.boss=0}
    dead=false;p.inv=0;p.shd=0;p.hp=PMX*.5;p.dcd=5;for(const k in CD)CD[k]=0;CD.zz=60;let h=p.hp;const dmgT=()=>T.reduce((a,e)=>a+5000-e.hp,0);
    pasKill(T[0]);st.abCura=p.hp-h;st.abCd=60-CD.zz;st.abInv=p.inv;st.abEsq=5-p.dcd;st.abDano=dmgT();st.esp=SPCT.length;SPCT.length=0;invApply&&0;
    st.k=(XL.kCre|0)+(XL.kCon|0)+(XL.kExe|0)+(XL.kTrf|0);
    p.inv=0;p.shd=0;p.hp=PMX*.32;for(const e of T)e.hp=5000;PAS.fa=PAS.fe=T[0];PAS.faT=PAS.feT=t;PAS.dueE=T[0];CMB_S.hits=5;h=p.hp;hurt(8,0,0);st.lev=h-p.hp;pasTick(.05);st.levSh=p.shd;st.levRev=dmgT();
    dead=false;p.shd=0;p.inv=0;p.hp=5;hurt(200,0,0);st.vivo=dead?0:p.hp;if(dead){dead=false}p.hp=PMX*.5;
    for(const e of T)e.hp=5000;CMB_S.hits=12;PAS.lx=p.x;for(let k=0;k<50;k++){t+=.05;p.x+=.2;for(const e of T)e.x+=.2;pasTick(.05)}PAS.runC=0;CD.zz=80;pasTick(.05);p.dg=.3;pasTick(.05);p.dg=0;pasTick(.05);p.gcr=0;st.mul=0;st.mul=pasMulI(T[0]);st.lento=T.filter(e=>e.slow>0).length;st.pilha=(PAS.spdT>t?1:0);
    for(const e of T)e.hp=5000;critFx(T[0]);st.crit=dmgT();PAS.sorN=0;p.gcr=1;p.gcrT=t+9;crit(0);st.sor=PAS.sorN|0;
    XL.pt=100;PAS.bolLV=-1;pasBol();st.ouro=XL.pt-100;
    let rf=0;for(let q=0;q<60;q++){p.inv=0;p.hp=PMX;const n0=PR.length,f0=rfShot;foe(T[1],1,0,2,1);if(p.hp>=PMX-.01)rf++}st.refl=rf;prClear();
    Math.random=R0;return st};
  const fn=g=='e'?ev1:one;
  const c=fn('');res['—']=c;for(const id of Object.keys(PSV)){const p_=ITM[id].p,s=fn(p_),df=[];for(const k in s)if(Math.abs(s[k]-c[k])>.05)df.push(k+' '+(+(s[k]-c[k]).toFixed(1)));res[p_]=df.join(', ')}return res})()`);
 console.log(g,JSON.stringify(out),errs.length)}
 await b.close()})().catch(e=>console.log('FALHA',e.message.slice(0,600)));
