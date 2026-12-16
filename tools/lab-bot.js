// Laboratório de balanceamento (etapa 1, 15/12): robô que joga a run solo como um jogador.
// Este arquivo é avaliado DENTRO do escopo do jogo (pela ponte __X.ev que o lab-fases.js injeta), por isso enxerga p, E, EP, BX, MS, VND, PGT etc.
// Perfis (LABP):
//   'bom'        joga direito com golpes simples: esquiva de golpe carregado e de projétil, sai das áreas marcadas, pega poção, faz missão, abre baú, compra na loja
//   'estrategico' o 'bom' + usa o kit da classe (invocações, torretas, totens, armadilhas, magias): é a régua das classes de estratégia
//   'descuidado' vai reto no inimigo mais perto, só aperta ○, não desvia, não pega poção (mas faz a missão, senão o chefe nunca vem)
// Nada aqui muda o jogo: o robô só mexe nas mesmas entradas do jogador (J, tO/tT/tb, p.bl/bh/bs/br, dodge, jump) e nas mesmas funções dos botões.
window.LAB=(()=>{
const P={bom:{esq:.85,zona:.95,pocao:1,kit:0,mix:1,reac:.75},estrategico:{esq:.85,zona:.95,pocao:1,kit:1,mix:1,reac:.75},descuidado:{esq:0,zona:0,pocao:0,kit:0,mix:0,reac:0}};
const RNG=[3,6,9,11];                  // classes que lutam de longe (Arqueiro, Mago, Necromante, Xamã); o Maquinista bate de chave e deixa as torretas atirarem
const ST={pf:P.bom,mode:'bom',hold:{},wp:null,wpT:0,shopLV:-1,stuck:0,lx:0,lz:0,dodgeT:0,log:[],ph:[],lvIn:1,tIn:0,kills0:0,dmg0:0,hrt0:0,el:0};
const d2=(a,b,x,z)=>Math.hypot(a-x,b-z);
function clearIn(){J.x=J.z=0;for(const k of['KeyW','KeyA','KeyS','KeyD','KeyJ','KeyK','KeyL'])K[k]=0;tO=tT=tb=0}
// segura um botão por s segundos de jogo (tO = ○, tT = △, tb = □)
function hold(k,s){ST.hold[k]=t+s}
function applyHolds(){for(const k in ST.hold){if(ST.hold[k]>t){if(k=='o')tO=1;else if(k=='t')tT=1;else if(k=='b')tb=1}else delete ST.hold[k]}}
function mv(dx,dz){const l=Math.hypot(dx,dz)||1;J.x=dx/l;J.z=dz/l}
// inimigo mais perto (sem os dormindo); f = filtro extra
function near(r,f){let q=null,bd=r||1e9;for(const e of E){if(!(e.hp>0)||e.dorm||e.pss)continue;if(e.k=='fz'&&!(f&&f(e)))continue;if(f&&!f(e))continue;const d=d2(e.x,e.z,p.x,p.z);if(d<bd){bd=d;q=e}}return q}
// perigo imediato: golpe carregado perto ou projétil chegando
function danger(){for(const e of E){if(!(e.hp>0)||!(e.wind>0)||e.wind>.35||e.rng)continue;const d=d2(e.x,e.z,p.x,p.z);if(d<(e.rr||1.6)+1.6*(e.sz||1)+(e.boss?1.5:0))return [p.x-e.x,p.z-e.z,e]}
  // bolas de fogo e projéteis de chefe (área que anda: k 'zp')
  for(const f of BX){if(f.k!='zp'||f.go||!f.vx&&!f.vz)continue;const d=d2(f.x,f.z,p.x,p.z);if(d>4.5)continue;const v=Math.hypot(f.vx,f.vz)||1;if(((p.x-f.x)*f.vx+(p.z-f.z)*f.vz)/v/d>.8)return [-f.vz,f.vx]}
  for(const a of EP){if(a.vis||!a.m||(a.tg&&a.tg!==p))continue;const x=a.m.position.x,z=a.m.position.z,d=d2(x,z,p.x,p.z);if(d>4)continue;const v=Math.hypot(a.vx,a.vz)||1;if(((p.x-x)*a.vx+(p.z-z)*a.vz)/v/d>.7)return [-a.vz,a.vx]}return null}
// área marcada no chão que ainda vai explodir: direção para sair (igual ao BOT aliado)
function zoneEsc(){for(const f of BX){if(f.go||!(f.warn>0)||f.t>=f.warn||!botInZone(f,p.x,p.z))continue;let ax=p.x-f.x,az=p.z-f.z;if(f.k=='zu'){ax=f.x-p.x;az=f.z-p.z}if(Math.hypot(ax,az)<.25){ax=1;az=.3}
    const left=f.warn-f.t;if(f.k=='zl'){let mx_=Math.cos(f.f),mz_=-Math.sin(f.f);if((p.x-f.x)*mx_+(p.z-f.z)*mz_<0){mx_=-mx_;mz_=-mz_}return[mx_,mz_,left]}return[ax,az,left]}return null}
function zoneAhead(dx,dz){const l=Math.hypot(dx,dz)||1;for(const f of BX){if(f.go||!(f.warn>0)||f.t>=f.warn||f.k=='zu')continue;if(botInZone(f,p.x+dx/l*1.2,p.z+dz/l*1.2))return 1}return 0}
// loja: mesma lógica de compra dos BOTs (plano IREC da classe), comprando de verdade pelo vdBuy
function shop(){const b={inv:XL.inv,pt:XL.pt,plan:IREC[wi]||[],w:wi};let n=0;
  for(let k=0;k<10;k++){b.pt=XL.pt;b.inv=XL.inv;const id=botWant(b);if(id==null)break;VND.flt='';VND.items=vdItems();let i=VND.items.indexOf(id);if(i<0)break;const pt0=XL.pt,n0=XL.inv.length;vdBuy(i);if(XL.pt===pt0&&XL.inv.length===n0)break;n++}
  ST.shopLV=LV;return n}
// kit da classe (perfil estratégico): o que um jogador que conhece a classe faz
function kit(q,d){const w=wi;
  if(w==9){if(Math.random()<.3){const ks=['z','m','s'];const k=ks[(Math.random()*3)|0];const m=NM[k];if(!m)nPress(k);else if(!m.alive)hold(k=='z'?'o':k=='m'?'t':'b',1);else nPress(k)}if(q&&d<3.5&&p.dcd<=0&&Math.random()<.3)dodge();if(p.hp<PMX*.5&&MN.some(m=>m.alive&&m.hp>m.max*.4))hold('t',1);return 1}
  if(w==12){if(mqTryBuild(q,d))return 1;if(q&&d<2.8)p.bl=.12;return 1}
  if(w==11){if(!TOT.length||(TOT.length<(AWK>=5?4:3)&&Math.random()<.12))p.bs=.12;else if(p.hp<PMX*.55&&!(CD.wh>0))p.bh=.12;else if(q&&d<12){if(!p.zon)p.bl=.12;hold('o',1.6)}return 1}
  if(w==13){if(q&&d<9&&Math.random()<.2&&TRS.ch>0){TRS.sel=[0,1,2,3,4][(Math.random()*5)|0];trPlant()}else if(q&&d<10&&d>3&&Math.random()<.08)hold('o',.4);else if(q&&d<2.8){Math.random()<.6?p.bl=.12:p.bh=.12}return 1}
  if(w==6){if(q){const r=Math.random();if(r<.15&&!(CD.m0>0))p.bs=.12;else if(r<.45&&!(CD.m1>0))p.bh=.12;else p.bl=.12}if(Math.random()<.01)swap();return 1}
  if(w==5){if(q){const r=Math.random();if(r<.15&&CD.dh<=0&&d<12)p.bs=.12;else if(r<.3&&d>4)p.bh=.12;else if(d<2.6)p.bl=.12}return 1}
  return 0}
// Maquinista: monta uma construção que ainda cabe (variando o tipo, como pede o limite de iguais) quando ninguém está colado
function mqTryBuild(q,d){if(p.mqB||p.att>0||(q&&d<1.8&&MCS.length>1))return 0;const L=[...mqWOpts('T'),...mqWOpts('G')].filter(k=>mqCanBuild(k)&&MQ.pc>=MQK[k][3]);if(!L.length)return 0;
  const tq=q||near(20);if(tq)p.f=Math.atan2(tq.x-p.x,tq.z-p.z);MQ.sel=L[(Math.random()*L.length)|0];mqBuild();return 1}
// Corrompido (bom e estratégico): briga de perto (cada golpe cura e aumenta a esquiva), raio dos olhos no chefe ou numa fila de inimigos,
// salto explosivo seguido do teleporte com golpe, onda no fim do combo ○, forma gigante com a barra cheia numa briga grande, explosão final antes do gigante acabar
function corrB(q,d){if(wi!=10||!ST.pf.mix||!q)return 0;const gi=p.gi>0,near_=r=>E.filter(e=>e.hp>0&&!e.dorm&&d2(e.x,e.z,p.x,p.z)<r).length;
  const B=E.find(e=>e.hp>0&&e.boss&&!e.dorm&&d2(e.x,e.z,p.x,p.z)<16),bw=B&&B.wind>0&&!B.rng;
  if(p.lzOn){if(bw||near_(2)>=2){delete ST.hold.b;tb=0;return 0}if(!p.lzc&&B&&pst>45&&q===B)dodge();return 1}
  if(!gi&&pst>=100&&p.y<=.2&&!bw&&(B&&d2(B.x,B.z,p.x,p.z)<9||near_(7)>=4)){jump();ST.cgJ=t+.8;return 1}
  if(gi&&p.gi<3&&p.gi>1.3&&near_(8)>=2){dodge();return 1}
  if(p.cbT>0&&p.cbK=='t'&&Math.random()<.75){dodge();return 1}
  if(p.cbT>0&&p.cbK=='o'&&!(CD.cw>0)&&d<9&&p.att<=0&&Math.random()<.6){p.f=Math.atan2(q.x-p.x,q.z-p.z);dodge();return 1}
  if(!gi&&!bw&&pst>=(pst>=100?101:45)&&p.att<=0&&d>2.5&&d<15){const a=Math.atan2(q.x-p.x,q.z-p.z),fx=Math.sin(a),fz=Math.cos(a);let n=0;
    for(const e of E){if(!(e.hp>0)||e.dorm)continue;const rx=e.x-p.x,rz=e.z-p.z,pr=rx*fx+rz*fz;if(pr>0&&pr<16&&Math.abs(rx*fz-rz*fx)<1.5)n++}
    if(q.boss||n>=3){p.f=a;hold('b',q.boss?1.2:.9);applyHolds();return 1}}
  return 0}
// golpes "normais" por classe (perfil bom): uma mistura simples que qualquer jogador usa
function press(q,d){const w=wi,r=Math.random();if(!ST.pf.mix){p.bl=.12;return}
  if(w==10&&(E.some(e=>e.hp>0&&e.boss&&e.wind>0&&!e.rng&&d2(e.x,e.z,p.x,p.z)<6*(e.sz||1))||zoneEsc()))return;
  if(w==3){if(d<2.5&&r<.4)p.bs=.12;else if(r<.12&&!(CD.cone>0))p.br=.12;else p.bl=.12;return}
  if(w==4){if(r<.3)p.bh=.12;else if(r<.45)p.bs=.12;else p.bl=.12;return}
  if(w==6){if(r<.15)p.bs=.12;else if(r<.4)p.bh=.12;else p.bl=.12;return}
  if(w==9){nPress(['z','m','s'][(r*3)|0]);return}
  if(w==10){if(r<.2&&!(CD.ct>0)&&d>3)p.bh=.12;else p.bl=.12;return}
  if(w==11){if(!TOT.length&&r<.3)p.bs=.12;else if(p.hp<PMX*.5&&!(CD.wh>0))p.bh=.12;else{if(!p.zon)p.bl=.12;hold('o',1.6)}return}
  if(w==12){p.bl=.12;return}
  if(w==0&&!(CD.sb>0)&&q&&d<9&&r<.35){shieldBash();return}
  if(w==8){if(p.y>.2){if(!(CD.pk>0)&&q&&d<14)p.bh=.12;else if(!(CD.pb>0))p.bl=.12;return}if(r<.2&&p.dcd<=0){jump();return}if(r<.5)p.bh=.12;else p.bl=.12;return}
  if(w==7){if(!(CD.pfw>0)&&q&&d<9&&r<.5){p.f=Math.atan2(q.x-p.x,q.z-p.z);palWave();return}if(!(CD.psp>0)&&E.filter(e=>e.hp>0&&d2(e.x,e.z,p.x,p.z)<5).length>=2){palSpiral();return}if(r<.35)p.bh=.12;else p.bl=.12;return}
  if(r<.33)p.bh=.12;else p.bl=.12}
// um passo de decisão (chamado a cada 3 quadros)
function think(){try{think0()}catch(err){ST.err=(ST.err||0)+1;ST.em=String(err&&err.message||err).slice(0,160)}}
function think0(){const pf=ST.pf;clearIn();applyHolds();if(dead||scr!='play')return;
  if(XL.opts&&XL.opts.length)xPick((Math.random()*XL.opts.length)|0);
  // Corrompido: segundo pulo no ar com a barra cheia = forma gigante
  if(wi==10&&ST.cgJ>t&&p.y>.3&&!(p.gi>0)&&pst>=100){jump();ST.cgJ=0;return}
  if(p.mmg||p.dgr){if(Math.random()<.7)dodge();return}
  // 1) perigo: área marcada e golpe/projétil chegando
  // sai andando; se não der tempo, rola na hora do golpe (a esquiva tem invencibilidade)
  // área de chefe com aviso de pular ("pule!"): pula no fim do aviso em vez de tentar sair (são grandes demais para sair a pé)
  if(pf.zona){const jz=BX.find(f=>!f.go&&f.warn>0&&f.t<f.warn&&f.m&&/pule/i.test(f.m)&&botInZone(f,p.x,p.z));if(jz){if(jz.warn-jz.t<.22&&p.y<=.2&&Math.random()<pf.zona)jump();return}}
  if(Math.random()<pf.zona){const z=zoneEsc();if(z){
    // golpe de chefe chegando sem esquiva pronta: quem defende vira para o chefe e segura a defesa (o escudo segura metade)
    if(pf.esq&&W[wi].par&&z[2]<.3&&p.dcd>0&&p.y<=.2){const B=E.find(e=>e.boss&&e.hp>0&&Math.hypot(e.x-p.x,e.z-p.z)<9);if(B){p.f=Math.atan2(B.x-p.x,B.z-p.z);J.x=J.z=0;hold('b',.45);applyHolds();ST.blkT=t+.45;return}}
    delete ST.hold.b;tb=0;ST.blkT=0;mv(z[0],z[1]);
    // Corrompido: logo depois do combo ○ a esquiva vira onda; quem conhece a classe solta a onda antes e guarda a esquiva para o fim do aviso
    if(wi==10&&p.cbT>0&&p.cbK=='o'&&!(CD.cw>0)&&z[2]<.7&&z[2]>.32){dodge();return}if(p.dcd<=0&&z[2]<.3&&!(wi==10&&p.lzOn))dodge();return}}
  // classes com defesa (Guardião, Disciplinado, Berserk, Paladino, Monge): contra golpe corpo a corpo de frente, defende na hora (parry) metade das vezes
  if(pf.esq&&(ST.blkT>t)){J.x=J.z=0;return}
  if(pf.esq&&t>ST.dodgeT&&Math.random()<pf.esq){const dg=danger();if(dg){const blk=(wi<3||wi==7||wi==8)&&dg[2]&&dg[2].wind<=.22&&!dg[2].boss&&(p.dcd>0||Math.random()<.5)&&p.y<=.2;
    if(blk){p.f=Math.atan2(dg[2].x-p.x,dg[2].z-p.z);J.x=J.z=0;hold('b',.4);applyHolds();ST.blkT=t+.4;ST.dodgeT=t+.5;return}
    if(wi==10&&(p.lzOn||p.gi>1.3||p.cbT>0&&p.cbK=='o'&&!(CD.cw>0))){delete ST.hold.b;tb=0;mv(dg[0],dg[1]);ST.dodgeT=t+.15;return}
    if(p.dcd<=0){mv(dg[0],dg[1]);dodge();ST.dodgeT=t+.6;return}}}
  let q=near(40),d=q?d2(q.x,q.z,p.x,p.z):1e9,gx=null,gz=null,stop=1.2,fight=true;
  // jogador bom foca o chefe (e o curandeiro/estandarte) quando não tem ninguém colado nele
  if(pf.mix&&q&&d>2){let bq=null,bs=1e9;for(const e of E){if(!(e.hp>0)||e.dorm||e.k=='fz')continue;const k=e.boss?.5:(e.k=='pb'||e.k=='h'||e.k=='v')?.6:1;if(k==1)continue;const dd=d2(e.x,e.z,p.x,p.z)*k;if(dd<bs){bs=dd;bq=e}}if(bq&&bs<d){q=bq;d=d2(q.x,q.z,p.x,p.z)}}
  // Faraó (fase 3): enquanto ele flutua e conjura, fica na sombra de um obelisco (o mesmo lugar que o jogo marca no chão); no chão, bate
  if(pf.mix){const B=E.find(o=>o.k=='F3'&&o.hp>0),ra=BX.find(f=>f.k=='ra'&&!f.go);if((ra||(B&&B.phf!==0))&&PHO.ob.length){const sx=ra?ra.x:B.x,sz=ra?ra.z:B.z;let best=null,bd=1e9;
    for(const o of PHO.ob){const dx=o[0]-sx,dz=o[1]-sz,d=Math.hypot(dx,dz);if(d<2.2)continue;const ux=dx/d,uz=dz/d,off=o[2]+.3+2.2,tx=o[0]+ux*(off-.66),tz=o[1]+uz*(off-.66),pd=d2(tx,tz,p.x,p.z);if(pd<bd){bd=pd;best=[tx,tz]}}
    if(best){if(bd>.5&&!(phCover(sx,sz,p.x,p.z)&&!ra&&bd<2))mv(best[0]-p.x,best[1]-p.z);const q2=near(3.2);if(q2&&!q2.boss)press(q2,d2(q2.x,q2.z,p.x,p.z));else if(wi==7&&B&&!ra&&!(CD.mh>0)&&bd<1)p.thq=.05;else if(wi==8&&B&&!ra&&bd<1){if(p.y>.2){if(!(CD.pb>0))p.bl=.12}else if(!(CD.pb>0))jump()}return}}}
  // 2) vida baixa: poção perto ou recuar
  if(pf.pocao&&p.hp<PMX*.4){let bp=null,bd=28;for(const o of DR)if(o.k=='p'||o.k=='h'){const dd=d2(o.x,o.z,p.x,p.z);if(dd<bd){bd=dd;bp=o}}if(bp){gx=bp.x;gz=bp.z;stop=.2;fight=d<2.2}else if(q&&d<5&&p.hp<PMX*.25){mv(p.x-q.x,p.z-q.z);if(p.dcd<=0&&Math.random()<.3)dodge();return}}
  // Corrompido: fragmento de alma por perto (cura e enche a barra) — vai buscar quando ninguém está colado
  if(gx===null&&wi==10&&pf.mix&&SF.length&&!(p.gi>0)&&(p.hp<PMX*.85||pst<100)){let bf=null,bd=12;for(const f of SF){const dd=d2(f.x,f.z,p.x,p.z);if(dd<bd){bd=dd;bf=f}}if(bf&&(d>2.5||p.hp<PMX*.5)){gx=bf.x;gz=bf.z;stop=.3;fight=d<2.2}}
  // 3) fim de fase: loja e portal
  if(gx===null&&typeof PGT!='undefined'&&PGT){if(VND.g&&ST.shopLV!==LV){gx=VND.x;gz=VND.z;stop=2.4;fight=d<3;if(d2(VND.x,VND.z,p.x,p.z)<3.4)shop()}else{gx=PGT.x;gz=PGT.z;stop=0;fight=false}}
  // 4) missão (o chefe só aparece com ela feita)
  if(gx===null&&MS.on&&!MS.st){const D=msD();
    if(D.t=='f'){const f=near(80,e=>e.k=='fz');if(f&&(!q||d>3.5||f===q)){q=f;d=d2(f.x,f.z,p.x,p.z)}}
    else if(D.t=='c'&&MS.it){let bi=null,bd=1e9;MS.it.forEach(a=>{if(!a[2]){const dd=d2(a[0],a[1],p.x,p.z);if(dd<bd){bd=dd;bi=a}}});if(bi&&(!q||d>3)){gx=bi[0];gz=bi[1];stop=.3;fight=d<2.5}}
    else if(D.t=='e'&&MS.npc){const n=MS.npc,dn=d2(n.x,n.z,p.x,p.z);const qn=near(9,e=>d2(e.x,e.z,n.x,n.z)<7);if(qn){q=qn;d=d2(q.x,q.z,p.x,p.z)}else if(dn>4){gx=n.x;gz=n.z;stop=2;fight=d<3}}
    else if(D.t=='k'){const e=E.find(o=>o.id==MS.e&&o.hp>0);if(e&&(!q||d>4)){q=e;d=d2(e.x,e.z,p.x,p.z)}}}
  // Maquinista estratégico: desmonta o que quebrou (devolve peças) e monta de novo
  if(gx===null&&pf.kit&&wi==12){const br=MCS.find(o=>o.br);if(br&&(!q||d>3)){const db=d2(br.x,br.z,p.x,p.z);if(db<1.7){p.f=Math.atan2(br.x-p.x,br.z-p.z);mqTri()}else{gx=br.x;gz=br.z;stop=1.2;fight=d<2.5}}else if(mqTryBuild(q,d))return}
  // 5) baú de verdade (bom/estratégico, sem inimigo colado)
  if(gx===null&&pf.pocao&&MS.on&&MS.bx&&!MS.bx[2]&&MS.bg&&(!q||d>7)){gx=MS.bx[0];gz=MS.bx[1];stop=.4;fight=false}
  // 6) luta
  if(gx===null&&q){const dx=q.x-p.x,dz=q.z-p.z,rg=RNG.includes(wi)&&pf.mix;let want=rg?(wi==9?5:wi==12?6:7):1.6+(q.sz||1)*.4;
    if(d>want+.6)mv(dx,dz);else if(rg&&d<want-2.5)mv(-dx,-dz);else if(rg&&pf.mix)mv(-dz*.5,dx*.5);
    if(pf.zona&&zoneAhead(J.x,J.z)){J.x=-J.x;J.z=-J.z}
    // vira para o alvo quando está parado (a mira do toque faz o resto)
    if(Math.hypot(J.x,J.z)<.1)p.f=Math.atan2(dx,dz);
    if(wi==10&&d<16&&corrB(q,d))return;
    const reach=rg?(wi==9?14:12):want+1.4;if(d<reach&&Math.random()<(pf.reac||.6)+.25){if(!(pf.kit&&kit(q,d)))press(q,d)}return}
  if(gx===null){if(!ST.wp||t>ST.wpT||d2(ST.wp[0],ST.wp[1],p.x,p.z)<2){const a=Math.random()*PI2,r=Math.random()*25;ST.wp=[Math.sin(a)*r,Math.cos(a)*r];ST.wpT=t+5}gx=ST.wp[0];gz=ST.wp[1]}
  const dx=gx-p.x,dz=gz-p.z,dd=Math.hypot(dx,dz);if(dd>stop)mv(dx,dz);
  if(pf.zona&&zoneAhead(J.x,J.z)){const a=J.x;J.x=-J.z;J.z=a}
  // anda preso num obstáculo: pula/esquiva de lado
  if(Math.hypot(p.x-ST.lx,p.z-ST.lz)<.05&&dd>stop+.5){if(++ST.stuck>6){ST.stuck=0;const a=J.x;J.x=-J.z;J.z=a;jump()}}else ST.stuck=0;ST.lx=p.x;ST.lz=p.z;
  if(fight&&q&&d<3)press(q,d)}
// começa uma run: classe w, raça 0 (Humano), dificuldade dif, perfil pf, sem BOTs aliados
function begin(w,dif,mode,fase,nv,pts){ST.mode=mode;ST.pf=P[mode]||P.bom;ST.ph=[];ST.hits=[];ST.shopLV=-1;ST.hold={};
  try{localStorage.setItem('arena_dif',String(dif))}catch(e){}DIFS=dif;BOT.n=0;CAMV=0;setRace(0);showScr('play');start(w);const c=document.getElementById('cls');if(c)c.style.display='none';
  // atalho para as fases do fim: pula direto para a fase 'fase' com nível 'nv' e 'pts' pontos para a loja (compra o plano da classe na hora)
  if(fase>1){for(let i=1;i<fase;i++)lvlUp();if(nv>1)xGain(Math.max(0,(()=>{let s_=0;for(let l=XL.lv;l<nv;l++)s_+=10+l*8;return s_-XL.xp})()),0);while(XL.opts&&XL.opts.length)xPick((Math.random()*XL.opts.length)|0);if(pts){XL.pt+=pts;VND.g=VND.g||null;const b_={inv:XL.inv,pt:XL.pt,plan:IREC[wi]||[],w:wi};for(let k=0;k<10;k++){b_.pt=XL.pt;const id=botWant(b_);if(id==null)break;VND.flt='';VND.items=vdItems();const i=VND.items.indexOf(id);if(i<0)break;const p0=XL.pt;vdBuy(i);if(XL.pt===p0)break}}}
  ST.lvIn=XL.lv;ST.tIn=0;ST.T=0;ST.LV=LV;ST.k0=kills;ST.h0=HRT.n}
// roda n quadros de 50 ms; devolve o estado (e registra cada troca de fase)
// o que tirou vida neste quadro (para saber do que o robô morre)
function hitCtx(dm){const zall=BX.filter(f=>botInZone(f,p.x,p.z)||f.k=='zp'&&d2(f.x,f.z,p.x,p.z)<1.6).map(f=>f.k+(f.go?'!':'')).join(',');const ne=E.filter(e=>e.hp>0&&!e.dorm).map(e=>[e,d2(e.x,e.z,p.x,p.z)]).sort((a,b)=>a[1]-b[1])[0];const zs=BX.filter(f=>!f.go&&botInZone(f,p.x,p.z)).map(f=>f.k).join('');
  const ep=EP.some(a=>!a.vis&&a.m&&d2(a.m.position.x,a.m.position.z,p.x,p.z)<2);return{dm:Math.round(dm),T:Math.round(ST.T),f:LV,fb:FBS.ph,e:ne?ne[0].k+(ne[0].boss?'*':'')+'@'+ne[1].toFixed(1):'',z:zs,pj:ep?1:0,inv:p.inv>0?1:0,za:zall,dg:p.dg>0?1:0}}
function run(n){for(let i=0;i<n;i++){if(i%3==0)think();const h0=p.hp;try{loopBody(last+50)}catch(err){errLog(err)}ST.T+=.05;if(h0-p.hp>PMX*.08){ST.hits.push(hitCtx(h0-p.hp));if(ST.hits.length>8)ST.hits.shift()}
    if(LV!==ST.LV){ST.ph.push({f:ST.LV,nvIni:ST.lvIn,nvFim:XL.lv,s:Math.round(ST.T-ST.tIn),abates:kills-ST.k0,cor:ST.h0-HRT.n});ST.LV=LV;ST.lvIn=XL.lv;ST.tIn=ST.T;ST.k0=kills;ST.h0=HRT.n}
    if(dead||PTR)break}
  return st()}
function st(){return{LV,nv:XL.lv,hp:Math.round(p.hp),mx:Math.round(PMX),dead:!!dead,ptr:!!PTR,pgt:!!PGT,fb:FBS.ph,ms:MS.on?(MS.st?1:0):-1,boss:!!bossOn,T:Math.round(ST.T),tf:Math.round(ST.T-ST.tIn),cor:HRT.n,pt:Math.round(XL.pt),inv:XL.inv.map(s=>s.id),ph:ST.ph,hits:dead?ST.hits:[],err:ST.err||0,em:ST.em||'',LT:Math.round(LT),nE:E.filter(e=>e.hp>0&&!e.dorm).length,mt:MS.on?msD().t+MS.c+'/'+MS.n:'',x:Math.round(p.x),z:Math.round(p.z),k:kills,bh:(E.find(e=>e.boss&&e.hp>0)||{}).hp|0,big:E.filter(e=>e.hp>0&&e.k=='b').length}}
return{begin,run,st,ST}})();
