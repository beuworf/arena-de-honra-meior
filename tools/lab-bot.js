// Laboratório de balanceamento (etapa 1, 15/12): robô que joga a run solo como um jogador.
// Este arquivo é avaliado DENTRO do escopo do jogo (pela ponte __X.ev que o lab-fases.js injeta), por isso enxerga p, E, EP, BX, MS, VND, PGT etc.
// Perfis (LABP):
//   'bom'        joga direito com golpes simples: esquiva de golpe carregado e de projétil, sai das áreas marcadas, pega poção, faz missão, abre baú, compra na loja
//   'estrategico' o 'bom' + usa o kit da classe (invocações, torretas, totens, armadilhas, magias): é a régua das classes de estratégia
//   'descuidado' vai reto no inimigo mais perto, só aperta ○, não desvia, não pega poção (mas faz a missão, senão o chefe nunca vem)
//   'noob' / 'mediano' / 'pro' (20/12) jogadores "de gente": cada aviso é visto ou não (sorteio único), com tempo de reação humano; parâmetros na tabela HU abaixo
// Nada aqui muda o jogo: o robô só mexe nas mesmas entradas do jogador (J, tO/tT/tb, p.bl/bh/bs/br, dodge, jump) e nas mesmas funções dos botões.
window.LAB=(()=>{
const P={bom:{esq:.85,zona:.95,pocao:1,kit:0,mix:1,reac:.75},estrategico:{esq:.85,zona:.95,pocao:1,kit:1,mix:1,reac:.75},descuidado:{esq:0,zona:0,pocao:0,kit:0,mix:0,reac:0}};
// Perfis humanos: tudo o que muda entre noob, mediano e pro fica aqui (LAB_HU='{"noob":{"ve":.3}}' troca valores sem editar)
//  ve / vz / vp  chance de reagir a um golpe carregado / área marcada no chão / projétil (sorteada uma vez por aviso)
//  rt            tempo de reação em segundos [média, desvio], contado de quando o aviso aparece
//  tm            1 = espera o fim da carga para esquivar (quem conhece o tempo do golpe); 0 = esquiva assim que reage
//  tim           erro de tempo (s) ao esquivar/pular no fim de uma área marcada; bloq = chance de defender (classes com escudo/defesa)
//  pocao/pocaoP  vida (fração) em que lembra de ir atrás de poção e a chance de lembrar; foge/fogeP/fogeS = vida, chance e segundos de recuar
//  ataque        chance de apertar golpe a cada decisão (0,15 s) com inimigo ao alcance; tri = chance de △ no lugar do ○ (quem só aperta ○)
//  mix           mistura golpes e habilidades simples da classe; kit = chance por decisão de usar o kit de estratégia; corr = truques do Corrompido
//  foco          vai no chefe/curandeiro primeiro; bau = abre o baú; zah = chance de desviar de área marcada no caminho
//  dist          distância de tiro de quem não sabe se posicionar (0 = a da classe); mash = chance de apertar esquiva quando agarrado
//  mq            Maquinista (21/12): B chance de montar por decisão · A raio da base (fica perto das torretas; 0 = não) · G raio para buscar peças no chão
//                F conserta torreta quebrada · U melhora pelo menu · L monta golem · R remonta a base quando a missão leva longe · P marca o chefe (△)
//                S monta virado para os inimigos · T segue um plano de montagem (senão sorteia o tipo)
//  dica          Maquinista (21/12, opcional, nenhum perfil liga): lê o aviso "Monte torretas perto da Brunilda" e monta 1 ou 2 torretas baratas ali
//                (1 = só tenta montar; no limite vê o aviso de limite e desiste · 2 = no limite desmonta pelo menu a torreta mais longe e monta). Ex.: LAB_HU='{"noob":{"dica":2}}'
//  mqPac         Maquinista (22/12): segundos de luta com um chefe sem nenhuma torreta perto dele até perder a paciência e fazer o mesmo que dica 2
//                (desmonta a mais longe e monta 1–2 perto do chefe). 0 = nunca. Sem isso o mediano ficava 10+ min batendo de chave (lab "preso")
const HU={
  noob:   {ve:.2, vz:.35,vp:.1, rt:[.55,.15],tm:0,tim:.25,bloq:0,  pocao:.2, pocaoP:.4, foge:.15,fogeP:.35,fogeS:3,ataque:.7, tri:.15,mix:0,kit:.03,corr:0, foco:0,bau:0,zah:0,  dist:4,mash:.4,mq:{B:.03,A:0,G:0,F:0,U:0,L:0,R:0,P:0,S:0,T:0}},
  mediano:{ve:.55,vz:.7, vp:.4, rt:[.35,.08],tm:0,tim:.12,bloq:.2, pocao:.3, pocaoP:.8, foge:.2, fogeP:.5, fogeS:4,ataque:.85,tri:0,  mix:1,kit:.25,corr:.4,foco:1,bau:1,zah:.5, dist:0,mash:.6,mqPac:90,mq:{B:.3,A:9,G:4,F:.5,U:.3,L:.5,R:0,P:0,S:1,T:0}},
  pro:    {ve:.9, vz:.95,vp:.75,rt:[.25,.05],tm:1,tim:.05,bloq:.5, pocao:.4, pocaoP:1,  foge:.25,fogeP:1,  fogeS:6,ataque:1,  tri:0,  mix:1,kit:1,  corr:1, foco:1,bau:1,zah:.95,dist:0,mash:.7,mq:{B:1,A:4.5,G:10,F:1,U:1,L:1,R:1,P:1,S:1,T:1}}};
// flecha (25/12): Arqueiro que só desvia e atira: esquiva para longe quando encostam, para o direcional na hora do tiro (andando, a flecha sai para onde ele anda) e recua entre as rajadas
HU.flecha={...HU.pro,mix:0,kit:0,dist:10,kite:1};
P.estrategico.mq=HU.pro.mq;   // o estratégico joga o Maquinista como o pro
for(const k in HU)P[k]=Object.assign({hum:1,esq:1,zona:1,pocao:1},HU[k],(window.LAB_HU||{})[k]||{});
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
// perfis humanos: sorteio normal (Box-Muller) e tempo de reação de uma pessoa
function hG(){return Math.sqrt(-2*Math.log(Math.random()||1e-9))*Math.cos(PI2*Math.random())}
function hRt(){const r=ST.pf.rt;return Math.max(.15,r[0]+r[1]*hG())}
// novo aviso visto: sorteia se a pessoa vai reagir, quando (ago = há quanto tempo o aviso já existe) e o erro de tempo dela
function hNew(o,c,ago){const pf=ST.pf,v={ok:Math.random()<c,at:t-(ago||0)+hRt(),off:hG()*pf.tim,blk:Math.random()<pf.bloq};ST.ev.set(o,v);ST.hc[0]++;if(v.ok)ST.hc[1]++;if(v.ok&&v.at>t)ST.dq.push(v.at)}
// aviso a que a pessoa já reagiu (viu e o tempo de reação passou)
function hOk(o){const v=ST.ev.get(o);return v&&v.ok&&t>=v.at?v:null}
// varredura de cada quadro: anota cada golpe carregado que começa, cada área marcada e cada projétil novo
function hSweep(){const pf=ST.pf,n=new Set();
  for(const e of E){const w=e.hp>0&&e.wind>0?e.wind:0,o=ST.wv.get(e)||0;if(w>o+.01&&!e.rng)hNew(e,pf.ve);ST.wv.set(e,w)}
  for(const f of BX){n.add(f);if(!ST.bs.has(f))hNew(f,f.k=='zp'?pf.vp:pf.vz,f.warn>0?Math.min(f.t||0,f.warn):0)}
  for(const a of EP){n.add(a);if(!ST.bs.has(a))hNew(a,pf.vp)}ST.bs=n;
  if(p.dg>0&&!ST.dg0)ST.hc[2]++;ST.dg0=p.dg>0;if(p.pdT>t+1.1&&p.pdT!==ST.pd0){ST.pd0=p.pdT;ST.hc[3]++}}
// perigo que a pessoa viu: golpe carregado perto (pro espera o fim da carga) ou projétil chegando
function hDanger(){const pf=ST.pf;
  for(const e of E){if(!(e.hp>0)||!(e.wind>0)||e.rng)continue;const v=hOk(e);if(!v||pf.tm&&e.wind>.35+v.off)continue;const d=d2(e.x,e.z,p.x,p.z);if(d<(e.rr||1.6)+1.6*(e.sz||1)+(e.boss?1.5:0))return [p.x-e.x,p.z-e.z,e,v]}
  for(const f of BX){if(f.k!='zp'||f.go||!f.vx&&!f.vz)continue;const d=d2(f.x,f.z,p.x,p.z);if(d>4.5)continue;const v=Math.hypot(f.vx,f.vz)||1;if(((p.x-f.x)*f.vx+(p.z-f.z)*f.vz)/v/d>.8&&hOk(f))return [-f.vz,f.vx,null,hOk(f)]}
  for(const a of EP){if(a.vis||!a.m||(a.tg&&a.tg!==p))continue;const x=a.m.position.x,z=a.m.position.z,d=d2(x,z,p.x,p.z);if(d>4)continue;const v=Math.hypot(a.vx,a.vz)||1;if(((p.x-x)*a.vx+(p.z-z)*a.vz)/v/d>.7&&hOk(a))return [-a.vz,a.vx,null,hOk(a)]}return null}
// área marcada no chão que ainda vai explodir: direção para sair (igual ao BOT aliado)
function zoneEsc(ok){for(const f of BX){if(f.go||!(f.warn>0)||f.t>=f.warn||!botInZone(f,p.x,p.z)||ok&&!ok(f))continue;let ax=p.x-f.x,az=p.z-f.z;if(f.k=='zu'){ax=f.x-p.x;az=f.z-p.z}if(Math.hypot(ax,az)<.25){ax=1;az=.3}
    const left=f.warn-f.t;if(f.k=='zl'){let mx_=Math.cos(f.f),mz_=-Math.sin(f.f);if((p.x-f.x)*mx_+(p.z-f.z)*mz_<0){mx_=-mx_;mz_=-mz_}return[mx_,mz_,left,f]}return[ax,az,left,f]}return null}
function zoneAhead(dx,dz){const l=Math.hypot(dx,dz)||1;for(const f of BX){if(f.go||!(f.warn>0)||f.t>=f.warn||f.k=='zu')continue;if(botInZone(f,p.x+dx/l*1.2,p.z+dz/l*1.2))return 1}return 0}
// linha reta livre de obstáculos (círculos de OB, como o phCover do jogo, com folga do corpo)
function lineFree(x0,z0,x1,z1){const dx=x1-x0,dz=z1-z0,L2=dx*dx+dz*dz||1;for(const o of OB){const u=((o[0]-x0)*dx+(o[1]-z0)*dz)/L2;if(u<0||u>1)continue;if(Math.hypot(o[0]-x0-dx*u,o[1]-z0-dz*u)<o[2]+.45)return false}return true}
// desvio de obstáculo (todos os perfis): ao travar, contorna pela tangente para o lado do alvo por 1,5–2 s ou até a linha ficar livre;
// 3 travadas seguidas sem sair = vai a um ponto aleatório a 6–10 m antes de voltar ao alvo. luta=1: sem o pulo de emergência
function nav(gx,gz,luta){const A=ST.av,mvg=Math.hypot(J.x,J.z)>.1;
  if(A&&mvg){if(A.rw){const dx=A.rw[0]-p.x,dz=A.rw[1]-p.z;if(t>A.end||Math.hypot(dx,dz)<1.2)ST.av=null;else mv(dx,dz)}
    else{const o=A.o,rx=p.x-o[0],rz=p.z-o[1],rl=Math.hypot(rx,rz)||1;if(t>A.end||t>A.t0+.4&&lineFree(p.x,p.z,gx,gz))ST.av=null;else{const tx=-rz/rl*A.s,tz=rx/rl*A.s,c=rl<o[2]+.9?.35:rl>o[2]+1.8?-.25:0;mv(tx+rx/rl*c,tz+rz/rl*c)}}}
  if(t-ST.nt<.14)return;const md=Math.hypot(p.x-ST.lx,p.z-ST.lz);ST.lx=p.x;ST.lz=p.z;ST.nt=t;
  if(!mvg||md>.08||p.att>0||p.dg>0||ST.blkT>t||p.y>.2||luta&&lineFree(p.x,p.z,gx,gz)){ST.stuck=0;return}if(++ST.stuck<4)return;ST.stuck=0;
  if(t-ST.avT>10)ST.avN=0;ST.avT=t;ST.nStk=(ST.nStk||0)+1;
  if(++ST.avN>=3){ST.avN=0;let b=null;for(let k=0;k<8;k++){const a=Math.random()*PI2,r=6+Math.random()*4,x=p.x+Math.sin(a)*r,z=p.z+Math.cos(a)*r;if(Math.hypot(x,z)>58)continue;b=[x,z];if(lineFree(p.x,p.z,x,z))break}if(b){ST.av={rw:b,end:t+3};mv(b[0]-p.x,b[1]-p.z);return}}
  let ob=null,bs=1.1;for(const o of OB){const dd=Math.hypot(p.x-o[0],p.z-o[1])-o[2];if(dd<bs){bs=dd;ob=o}}
  if(!ob){if(!luta){const a=J.x;J.x=-J.z;J.z=a;jump()}return}
  const rx=p.x-ob[0],rz=p.z-ob[1],gdx=gx-p.x,gdz=gz-p.z;let s=(-rz*gdx+rx*gdz)>=0?1:-1;if(ST.avO===ob)s=-ST.avS;ST.avO=ob;ST.avS=s;
  ST.av={o:ob,s,t0:t,end:t+1.5+Math.random()*.5};nav(gx,gz,luta)}
// loja: mesma lógica de compra dos BOTs (plano IREC da classe), comprando de verdade pelo vdBuy
function shop(){const b={inv:XL.inv,pt:XL.pt,plan:IREC[wi]||[],w:wi};let n=0;
  for(let k=0;k<10;k++){b.pt=XL.pt;b.inv=XL.inv;const id=botWant(b);if(id==null)break;VND.flt='';VND.items=vdItems();let i=VND.items.indexOf(id);if(i<0)break;const pt0=XL.pt,n0=XL.inv.length;vdBuy(i);if(XL.pt===pt0&&XL.inv.length===n0)break;n++}
  // com os 6 avançados, o que sobra vai para o aprimoramento sem limite (sempre o mais barato)
  for(let k=0;k<60&&typeof upK=='function'&&upOpen();k++){let j=0;XL.inv.forEach((q,i)=>{if(upCost(q)<upCost(XL.inv[j]))j=i});if(upCost(XL.inv[j])>XL.pt)break;vdUp(j)}
  ST.shopLV=LV;return n}
// kit da classe (perfil estratégico): o que um jogador que conhece a classe faz
function kit(q,d){const w=wi;
  if(w==9){if(Math.random()<.3){const ks=['z','m','s'];const k=ks[(Math.random()*3)|0];const m=NM[k];if(!m)nPress(k);else if(!m.alive)hold(k=='z'?'o':k=='m'?'t':'b',1);else nPress(k)}if(q&&d<3.5&&p.dcd<=0&&Math.random()<.3)dodge();if(p.hp<PMX*.5&&MN.some(m=>m.alive&&m.hp>m.max*.4))hold('t',1);return 1}
  if(w==12){if(!ST.pf.mq&&mqTryBuild(q,d))return 1;if(q&&d<2.8)p.bl=.12;return 1}
  if(w==11){if(!TOT.length||(TOT.length<(AWK>=5?4:3)&&Math.random()<.12))p.bs=.12;else if(p.hp<PMX*.55&&!(CD.wh>0))p.bh=.12;else if(q&&d<12){if(!p.zon)p.bl=.12;hold('o',1.6)}return 1}
  if(w==13&&ST.mode=='pro')return trAmb(q,d);
  if(w==13){if(q&&d<9&&Math.random()<.2&&TRS.ch>0){TRS.sel=[0,1,2,3,4][(Math.random()*5)|0];trPlant()}else if(q&&d<10&&d>3&&Math.random()<.08)hold('o',.4);else if(q&&d<2.8){Math.random()<.6?p.bl=.12:p.bh=.12}return 1}
  if(w==6){if(q){const r=Math.random();if(r<.15&&!(CD.m0>0))p.bs=.12;else if(r<.45&&!(CD.m1>0))p.bh=.12;else p.bl=.12}if(Math.random()<.01)swap();return 1}
  if(w==5){if(q){const r=Math.random();if(r<.15&&CD.dh<=0&&d<12)p.bs=.12;else if(r<.3&&d>4)p.bh=.12;else if(d<2.6)p.bl=.12}return 1}
  return 0}
// Armadilheiro pro (A2, 22/12): emboscada. Planta rede/estacas/urso no pé de quem vai pisar (vira presa), fecha um combo de faca na presa
// (Estopim / Chute na Arapuca), bate em quem está dentro da fumaça (fragilizado e confuso), não planta com o Faraó no ar, tora no chefe, varia o tipo
function trAmb(q,d){if(!q||p.y>.3)return 0;const B=q.boss?q:null,n3=nearN(3.2),fly=E.some(e=>e.k=='F3'&&e.hp>0&&e.phf!==0);
  // sequência de combo em andamento: aperta o próximo botão quando o golpe atual acaba
  if(ST.trSq.length){if(!(p.att>0)&&!(p.bl>0)&&!(p.bh>0)){const pr=trPreyAt(4);if(pr)p.f=Math.atan2(pr.x-p.x,pr.z-p.z);ST.trSq.shift()=='L'?p.bl=.12:p.bh=.12}return 1}
  // presa ao alcance: começa um combo nela (○△ / △○ jogam na armadilha; senão ○○△ ou ○○○ acendem as armadilhas com inimigo dentro)
  const pr=trPreyAt(3.4);if(pr&&!(p.att>0)){ST.trSq=!pr.boss&&trTrapNear(pr,9)?(Math.random()<.5?['H','L']:['L','H']):(Math.random()<.5?['L','L','H']:['L','L','L']);ST.nHunt=(ST.nHunt||0)+1;return 1}
  // fumaça: vai bater em quem está dentro da nuvem
  if(!B&&TRSM.length){let s=null,sd=7;for(const z of TRSM)for(const e of E){if(!(e.hp>0)||e.dorm||e.k=='fz'||d2(e.x,e.z,z.x,z.z)>z.r)continue;const dd=d2(e.x,e.z,p.x,p.z);if(dd<sd){sd=dd;s=e}}if(s&&sd>2.6){mv(s.x-p.x,s.z-p.z);return 1}if(s)p.f=Math.atan2(s.x-p.x,s.z-p.z)}
  // planta no pé quando o inimigo está para pisar (nunca com o Faraó no ar: não dispara)
  if(!fly&&TRS.ch>0&&t>ST.trPT&&d<2.8&&TRP.filter(o=>o.ty!=5&&d2(o.x,o.z,p.x,p.z)<2.2).length<2){let sel;
    if(B)sel=!(B.frgT>t)?7:[3,6,4][(Math.random()*3)|0];
    else if(n3>=3)sel=(p.hp<PMX*.6||n3>=4)&&!TRSM.length?2:[6,0,1,3][(Math.random()*4)|0];
    else sel=[3,6,7,0][(Math.random()*4)|0];
    if(sel===ST.trL)sel=sel==3?6:3;ST.trL=sel;TRS.sel=sel;if(sel==4)p.f=Math.atan2(q.x-p.x,q.z-p.z);trPlant();ST.trPT=t+.8;return 1}
  // laço: inimigo um pouco longe e armadilha armada perto = puxa para ela
  if(!B&&d>3&&!(TRS.lasT>0)&&TRP.some(o=>o.arm<=0&&o.ty!=5&&d2(o.x,o.z,p.x,p.z)<6)&&Math.random()<.3){hold('o',.4);return 1}
  return 0}
// Maquinista: monta uma construção que ainda cabe (variando o tipo, como pede o limite de iguais) quando ninguém está colado
function mqTryBuild(q,d){if(p.mqB||p.att>0||(q&&d<1.8&&MCS.length>1))return 0;const L=[...mqWOpts('T'),...mqWOpts('G')].filter(k=>mqCanBuild(k)&&MQ.pc>=MQK[k][3]);if(!L.length)return 0;
  const tq=q||near(20);if(tq)p.f=Math.atan2(tq.x-p.x,tq.z-p.z);MQ.sel=L[(Math.random()*L.length)|0];mqBuild();return 1}
// Maquinista (21/12): plano de montagem do jogador que conhece a classe (torretas: chamas, gelo, flechas, veneno, explosiva; golens: resistência, reparador, distração, força, agilidade)
const MQPT=[0,4,1,3,2],MQPG=[7,11,10,8,9];
// centro das torretas inteiras e quantas são (null sem torreta)
function mqBase(){let n=0,x=0,z=0;for(const c of MCS)if(c.t=='T'&&!c.br){x+=c.x;z+=c.z;n++}return n?[x/n,z/n,n]:null}
// próxima construção do plano ('T' ou 'G'): o tipo que cabe com menos montados (empate: ordem do plano); -1 = junta peças para ele
function mqNext(tp){const L=(tp=='T'?MQPT:MQPG).filter(k=>mqCanBuild(k)),n=k=>MCS.filter(c=>c.t==MQK[k][0]&&c.ty==(tp=='T'?k:k-7)&&!c.free).length;if(!L.length)return -1;const k=L.sort((a,b)=>n(a)-n(b))[0];return MQ.pc>=MQK[k][3]?k:-1}
// inimigos vivos a menos de r m do herói
function nearN(r){return E.filter(e=>e.hp>0&&!e.dorm&&e.k!='fz'&&e.k!='bx'&&d2(e.x,e.z,p.x,p.z)<r).length}
// o que o Maquinista faz neste passo: 1 = agiu (montou/consertou), [x,z,parada,luta] = vai até lá, 0 = segue a luta normal
function mqBrain(q,d){const M=ST.pf.mq,bs=mqBase(),free=!p.mqB&&p.att<=0&&p.y<=.2&&!(p.dg>0);
  const B=E.find(e=>e.boss&&e.hp>0&&!e.dorm&&d2(e.x,e.z,p.x,p.z)<18);
  // △ no chefe: torretas e golens focam nele
  if(M.P&&B&&MQ.prio!==B&&free&&!csNear(1.9)&&t>(ST.mqPT||0)){ST.mqPT=t+3;p.f=Math.atan2(B.x-p.x,B.z-p.z);mqTri()}
  // montar (plano): 2 torretas inteiras por perto; depois o 1º golem quando der para ficar 4 s parado (ninguém a 6 m); com briga perto, mais torretas no lugar
  // dele; limite cheio de torretas quebradas/longe = desmonta a pior pelo menu (R) para montar aqui
  if(!p.mqB&&p.y<=.2&&!(p.dg>0)&&Math.random()<M.B){let k=-1;const nTn=MCS.filter(c=>c.t=='T'&&!c.br&&d2(c.x,c.z,p.x,p.z)<12).length,nG=MCS.filter(c=>c.t=='G'&&!c.br).length,calm=nearN(6)==0;
    if(M.T){const kT=mqNext('T'),kG=M.L&&calm?mqNext('G'):-1;
      if(nTn<2||!calm&&nTn<4)k=kT;else if(nG<1&&M.L)k=kG;else k=kT>=0?kT:kG;
      if(k<0&&(nTn<2||!calm&&nTn<3)&&M.R&&!MQPT.some(q=>mqCanBuild(q))){const o=MCS.filter(c=>c.t=='T'&&!c.free&&(c.br||d2(c.x,c.z,p.x,p.z)>12)).sort((a,b)=>((b.br?1:0)-(a.br?1:0))||d2(b.x,b.z,p.x,p.z)-d2(a.x,a.z,p.x,p.z))[0];if(o)csKill(o)}}
    else{const L=[...mqWOpts('T'),...(Math.random()<M.L?mqWOpts('G'):[])].filter(k=>mqCanBuild(k)&&MQ.pc>=MQK[k][3]);if(L.length)k=L[(Math.random()*L.length)|0]}
    // torreta: monta com o inimigo mais perto a 1,8 m ou mais (golpe no meio: espera ele acabar sem bater de novo); o noob (S=0) monta onde estiver, até colado no chefe
    if(k>=0&&(!M.S||nearN(MQK[k][0]=='G'?6:1.8)==0)){if(p.att>0)return M.S?1:0;if(M.S){const tq=near(25);if(bs&&d2(bs[0],bs[1],p.x,p.z)>2.5&&d2(bs[0],bs[1],p.x,p.z)<M.A+3)p.f=Math.atan2(bs[0]-p.x,bs[1]-p.z);else if(tq)p.f=Math.atan2(tq.x-p.x,tq.z-p.z)}
      MQ.sel=k;mqBuild();if(p.mqB)return 1}}
  // melhorar pelo menu (não precisa ficar parado): a torreta de nível mais baixo, sobrando peças para o próximo golem
  if(M.U&&Math.random()<M.U*.25){const T=MCS.filter(c=>c.t=='T'&&!c.br&&!c.free&&!(c.upT>0)&&(c.lv||1)<csMax(c)).sort((a,b)=>(a.lv||1)-(b.lv||1))[0],nG=MCS.filter(c=>c.t=='G').length;
    if(T&&MQ.pc>=csUpC(T)+(M.L&&nG<1?22:0)&&MCS.filter(c=>c.t=='T'&&!c.free).length>=Math.min(3,mqMax('T')))csUpTry(T,0)}
  // torreta quebrada: conserta com ○ (de perto a chave conserta sem mirar) ou desmonta com △
  const br=MCS.find(o=>o.br&&d2(o.x,o.z,p.x,p.z)<14);if(br&&(!q||d>3.5)){if(!ST.mqFv.has(br))ST.mqFv.set(br,Math.random()<M.F?1:Math.random()<(ST.pf.kit>=.25?1:0)?2:0);const v=ST.mqFv.get(br),db=d2(br.x,br.z,p.x,p.z);
    if(v==1){if(db<1.4){J.x=J.z=0;p.f=Math.atan2(br.x-p.x,br.z-p.z);p.bl=.12;return 1}return[br.x,br.z,1.1,d<2.5]}
    if(v==2){if(db<1.7){p.f=Math.atan2(br.x-p.x,br.z-p.z);mqTri();return 1}return[br.x,br.z,1.2,d<2.5]}}
  // peças no chão
  if(M.G&&MQD.length&&(!q||d>2.5)){let bg=null,bd=M.G;for(const g of MQD){const dd=d2(g.m.position.x,g.m.position.z,p.x,p.z);if(dd<bd&&g.t>dd/8){bd=dd;bg=g}}if(bg)return[bg.m.position.x,bg.m.position.z,.2,d<2.2]}
  // base longe (a missão levou para outro canto): desmonta a torreta mais longe pelo menu para montar de novo aqui
  if(M.R&&bs){const db=d2(bs[0],bs[1],p.x,p.z);if(db<14||MCS.some(c=>c.t=='T'&&!c.br&&d2(c.x,c.z,p.x,p.z)<10))ST.mqFar=t;else if(t-(ST.mqFar||t)>5&&!MQPT.some(k=>mqCanBuild(k))){const L=MCS.filter(c=>c.t=='T'&&!c.free).sort((a,b)=>d2(b.x,b.z,p.x,p.z)-d2(a.x,a.z,p.x,p.z));if(L[0]){csKill(L[0]);ST.mqFar=t}}}
  // fica perto da base: inimigo fora do alcance das torretas = espera na frente delas (ele vem, e as torretas atiram); 8 s sem ninguém chegar = vai atrás
  if(M.A&&bs&&q&&q.k!='fz'&&q.id!==MS.e&&!(MS.on&&!MS.st&&msD().t=='e')&&t>(ST.mqNoA||0)){const dq=d2(q.x,q.z,bs[0],bs[1]),dp=d2(bs[0],bs[1],p.x,p.z);
    if(dq>M.A+2.5&&dp<20){if(d<ST.mqLd-.3||d<2.5)ST.mqWt=t;ST.mqLd=d;if(t-(ST.mqWt||t)>8){ST.mqNoA=t+6;ST.mqWt=t;return 0}const l=dq||1;return[bs[0]+(q.x-bs[0])/l*1.5,bs[1]+(q.z-bs[1])/l*1.5,.8,d<2.2&&p.hp>PMX*.45]}ST.mqWt=t;ST.mqLd=d}
  return 0}
// Maquinista que lê a dica da Brunilda (HU dica) ou perde a paciência com um chefe sem torreta perto (HU mqPac): monta 1–2 torretas que atacam, baratas, ali perto dele (onde estiver, sem escolher lugar)
function mqDica(q,d){let v=ST.pf.dica|0,F=v?E.find(e=>e.k=='F1'&&e.hp>0):null;
  if(F&&BCA.u>t&&/Monte torretas/.test(BCA.s)&&!(ST.dcT>t)){ST.dcT=t+20;ST.dcN=Math.random()<.5?1:2;ST.dcV=(ST.dcV||0)+1;ST.dcP=null}
  if(ST.pf.mqPac&&!(ST.dcT>t)){const B=E.find(e=>e.boss&&e.hp>0&&!e.dorm&&d2(e.x,e.z,p.x,p.z)<10);   // paciência: conta o tempo de chefe por perto sem torreta inteira a 14 m dele
    if(!B||MCS.some(c=>c.t=='T'&&!c.br&&c.ty!=6&&d2(c.x,c.z,B.x,B.z)<14)||ST.pcT==null)ST.pcT=t;else if(t-ST.pcT>ST.pf.mqPac){ST.pcT=t;ST.dcT=t+20;ST.dcN=Math.random()<.5?1:2;ST.dcP=B;ST.pcV=(ST.pcV||0)+1}}
  if(ST.dcP&&ST.dcT>t){if(ST.dcP.hp>0){F=ST.dcP;v=2}else ST.dcP=null}if(!F)return 0;
  if(!(ST.dcT>t))return 0;const near_=MCS.filter(c=>c.t=='T'&&!c.br&&c.ty!=6&&d2(c.x,c.z,F.x,F.z)<14).length;if(near_>=ST.dcN){ST.dcT=0;return 0}
  if(p.mqB||p.att>0||p.y>.2||p.dg>0||d2(F.x,F.z,p.x,p.z)>7)return 0;
  const A=[0,1,2,3,4],L=A.filter(k=>mqCanBuild(k)&&MQ.pc>=MQK[k][3]);
  if(!L.length){if(v>=2&&!A.some(k=>mqCanBuild(k))){const o=MCS.filter(c=>c.t=='T'&&!c.free).sort((a,b)=>d2(b.x,b.z,F.x,F.z)-d2(a.x,a.z,F.x,F.z))[0];if(o&&d2(o.x,o.z,F.x,F.z)>=14){csKill(o);ST.dcK=(ST.dcK||0)+1;return 1}}
    if(!(ST.dcF>t)){ST.dcF=t+3;MQ.sel=A[(Math.random()*5)|0];mqBuild()}return 0}   // no limite: aperta montar, vê o aviso e segue lutando
  const c=L.sort((a,b)=>MQK[a][3]-MQK[b][3]).slice(0,3);MQ.sel=c[(Math.random()*c.length)|0];p.f=Math.atan2(F.x-p.x,F.z-p.z)+(Math.random()-.5)*1.2;mqBuild();if(p.mqB){ST.dcB=(ST.dcB||0)+1;return 1}return 0}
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
function press(q,d){const w=wi,r=Math.random(),pf=ST.pf;if(!pf.mix&&!(pf.hum&&Math.random()<pf.kit)){if(pf.hum&&r<pf.tri)p.bh=.12;else p.bl=.12;return}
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
  if(p.mmg||p.dgr){if(Math.random()<(pf.mash||.7))dodge();return}
  // 1) perigo: área marcada e golpe/projétil chegando
  // sai andando; se não der tempo, rola na hora do golpe (a esquiva tem invencibilidade)
  // área de chefe com aviso de pular ("pule!"): pula no fim do aviso em vez de tentar sair (são grandes demais para sair a pé)
  if(pf.zona){const jz=BX.find(f=>!f.go&&f.warn>0&&f.t<f.warn&&f.m&&/pule/i.test(f.m)&&botInZone(f,p.x,p.z)&&(!pf.hum||hOk(f)));if(jz){const v=pf.hum?hOk(jz):null;if(jz.warn-jz.t<.22+(v?v.off:0)&&p.y<=.2&&(v||Math.random()<pf.zona))jump();return}}
  // perfis humanos: só as áreas que a pessoa viu, depois do tempo de reação
  const z=pf.hum?zoneEsc(hOk):Math.random()<pf.zona?zoneEsc():null,zv=z&&pf.hum?hOk(z[3]):null;{if(z){
    // golpe de chefe chegando sem esquiva pronta: quem defende vira para o chefe e segura a defesa (o escudo segura metade)
    if(pf.esq&&W[wi].par&&z[2]<.3&&p.dcd>0&&p.y<=.2&&(!zv||zv.blk)){const B=E.find(e=>e.boss&&e.hp>0&&Math.hypot(e.x-p.x,e.z-p.z)<9);if(B){p.f=Math.atan2(B.x-p.x,B.z-p.z);J.x=J.z=0;hold('b',.45);applyHolds();ST.blkT=t+.45;return}}
    delete ST.hold.b;tb=0;ST.blkT=0;mv(z[0],z[1]);
    // Corrompido (20/12): com perigo perto a esquiva dele é sempre esquiva de verdade (a onda sai junto), então não precisa de truque aqui
    if(p.dcd<=0&&z[2]<.3+(zv?zv.off:0))dodge();return}}
  // classes com defesa (Guardião, Disciplinado, Berserk, Paladino, Monge): contra golpe corpo a corpo de frente, defende na hora (parry) metade das vezes
  if(pf.esq&&(ST.blkT>t)){J.x=J.z=0;return}
  {const dg=pf.hum?(t>ST.dodgeT?hDanger():null):pf.esq&&t>ST.dodgeT&&Math.random()<pf.esq?danger():null;if(dg){const blk=(wi<3||wi==7||wi==8)&&dg[2]&&dg[2].wind<=(pf.hum&&!pf.tm?.4:.22)&&!dg[2].boss&&(pf.hum?dg[3].blk:(p.dcd>0||Math.random()<.5))&&p.y<=.2;
    if(blk){p.f=Math.atan2(dg[2].x-p.x,dg[2].z-p.z);J.x=J.z=0;hold('b',.4);applyHolds();ST.blkT=t+.4;ST.dodgeT=t+.5;return}
    if(p.dcd<=0){mv(dg[0],dg[1]);dodge();ST.dodgeT=t+.6;return}}}
  let q=near(40),d=q?d2(q.x,q.z,p.x,p.z):1e9,gx=null,gz=null,stop=1.2,fight=true;
  // jogador bom foca o chefe (e o curandeiro/estandarte) quando não tem ninguém colado nele
  if((pf.hum?pf.foco:pf.mix)&&q&&d>2){let bq=null,bs=1e9;for(const e of E){if(!(e.hp>0)||e.dorm||e.k=='fz')continue;const k=e.boss?.5:(e.k=='pb'||e.k=='h'||e.k=='v')?.6:1;if(k==1)continue;const dd=d2(e.x,e.z,p.x,p.z)*k;if(dd<bs){bs=dd;bq=e}}if(bq&&bs<d){q=bq;d=d2(q.x,q.z,p.x,p.z)}}
  // Faraó (fase 3): enquanto ele flutua e conjura, fica na sombra de um obelisco (o mesmo lugar que o jogo marca no chão); no chão, bate
  if(pf.mix||pf.hum){const B=E.find(o=>o.k=='F3'&&o.hp>0),ra=BX.find(f=>f.k=='ra'&&!f.go);if((ra?!pf.hum||hOk(ra):B&&B.phf!==0&&(!pf.hum||pf.foco))&&PHO.ob.length){const sx=ra?ra.x:B.x,sz=ra?ra.z:B.z;let best=null,bd=1e9;
    for(const o of PHO.ob){const dx=o[0]-sx,dz=o[1]-sz,d=Math.hypot(dx,dz);if(d<2.2)continue;const ux=dx/d,uz=dz/d,off=o[2]+.3+2.2,tx=o[0]+ux*(off-.66),tz=o[1]+uz*(off-.66),pd=d2(tx,tz,p.x,p.z);if(pd<bd){bd=pd;best=[tx,tz]}}
    if(best){if(bd>.5&&!(phCover(sx,sz,p.x,p.z)&&!ra&&bd<2))mv(best[0]-p.x,best[1]-p.z);const q2=near(3.2);if(q2&&!q2.boss)press(q2,d2(q2.x,q2.z,p.x,p.z));else if(wi==7&&B&&!ra&&!(CD.mh>0)&&bd<1)p.thq=.05;else if(wi==8&&B&&!ra&&bd<1){if(p.y>.2){if(!(CD.pb>0))p.bl=.12}else if(!(CD.pb>0))jump()}return}}}
  // 2) vida baixa: poção perto ou recuar
  // perfis humanos: lembra (ou não) da poção uma vez por aperto; às vezes recua por alguns segundos com a vida muito baixa
  if(pf.hum){const lo=p.hp<PMX*pf.pocao;if(p.hp>PMX*(pf.pocao+.15))ST.lowE=0;else if(lo&&!ST.lowE){ST.lowE=1;ST.lowP=Math.random()<pf.pocaoP}
    if(p.hp>PMX*(pf.foge+.15))ST.fgE=0;else if(p.hp<PMX*pf.foge&&!ST.fgE){ST.fgE=1;ST.fgT=Math.random()<pf.fogeP?t+pf.fogeS:0}
    if(lo&&ST.lowP){let bp=null,bd=28;for(const o of DR)if(o.k=='p'||o.k=='h'){const dd=d2(o.x,o.z,p.x,p.z);if(dd<bd){bd=dd;bp=o}}if(bp){gx=bp.x;gz=bp.z;stop=.2;fight=d<2.2}}
    if(gx===null&&q&&d<6&&ST.fgT>t){mv(p.x-q.x,p.z-q.z);if(p.dcd<=0&&Math.random()<pf.ve*.3)dodge();return}}
  else if(pf.pocao&&p.hp<PMX*.4){let bp=null,bd=28;for(const o of DR)if(o.k=='p'||o.k=='h'){const dd=d2(o.x,o.z,p.x,p.z);if(dd<bd){bd=dd;bp=o}}if(bp){gx=bp.x;gz=bp.z;stop=.2;fight=d<2.2}else if(q&&d<5&&p.hp<PMX*.25){mv(p.x-q.x,p.z-q.z);if(p.dcd<=0&&Math.random()<.3)dodge();return}}
  // Corrompido: fragmento de alma por perto (cura e enche a barra) — vai buscar quando ninguém está colado
  if(gx===null&&wi==10&&pf.mix&&(!pf.hum||pf.corr>=.5)&&SF.length&&!(p.gi>0)&&(p.hp<PMX*.85||pst<100)){let bf=null,bd=12;for(const f of SF){const dd=d2(f.x,f.z,p.x,p.z);if(dd<bd){bd=dd;bf=f}}if(bf&&(d>2.5||p.hp<PMX*.5)){gx=bf.x;gz=bf.z;stop=.3;fight=d<2.2}}
  // 3) fim de fase: loja e portal
  if(gx===null&&typeof PGT!='undefined'&&PGT){if(VND.g&&ST.shopLV!==LV){gx=VND.x;gz=VND.z;stop=2.4;fight=d<3;if(d2(VND.x,VND.z,p.x,p.z)<3.4)shop()}else{gx=PGT.x;gz=PGT.z;stop=0;fight=false}}
  // 4) missão (o chefe só aparece com ela feita)
  if(gx===null&&MS.on&&!MS.st){const D=msD();
    if(D.t=='f'){const f=near(80,e=>e.k=='fz');if(f&&(!q||d>3.5||f===q)){q=f;d=d2(f.x,f.z,p.x,p.z)}}
    else if(MS.it&&!MS.it.some(a=>!a[2])){const o=MSITE[MS.p];if(!q||d>3){gx=o.x;gz=o.z;stop=o.r-.7;fight=d<2.5}}   // leva os itens ao lugar
    else if(MS.it){let bi=null,bd=1e9;MS.it.forEach(a=>{if(!a[2]){const dd=d2(a[0],a[1],p.x,p.z);if(dd<bd){bd=dd;bi=a}}});if(bi&&(!q||d>3)){gx=bi[0];gz=bi[1];stop=.3;fight=d<2.5}}
    else if(D.t=='e'&&MS.npc){const n=MS.npc,dn=d2(n.x,n.z,p.x,p.z);const qn=near(9,e=>d2(e.x,e.z,n.x,n.z)<7);if(qn){q=qn;d=d2(q.x,q.z,p.x,p.z)}else if(dn>4){gx=n.x;gz=n.z;stop=2;fight=d<3}}
    else if(D.t=='k'){const e=E.find(o=>o.id==MS.e&&o.hp>0);if(e&&(!q||d>4)){q=e;d=d2(e.x,e.z,p.x,p.z)}
      if(e&&(pf.hum?pf.foco:pf.mix)){const h=near(16,o=>o.k=='h'&&d2(o.x,o.z,e.x,e.z)<8);if(h){q=h;d=d2(h.x,h.z,p.x,p.z)}}}}   // curandeiro perto do Capitão (anel verde de 7 m): derruba ele antes (senão o Capitão volta à vida cheia; lab "preso" de 10+ min)
  // Maquinista estratégico: desmonta o que quebrou (devolve peças) e monta de novo
  if(gx===null&&wi==12&&(pf.dica||pf.mqPac)&&mqDica(q,d))return;
  if(gx===null&&wi==12&&pf.mq){const r=mqBrain(q,d);if(r===1)return;if(r){gx=r[0];gz=r[1];stop=r[2];fight=r[3]}}
  else if(gx===null&&(pf.hum?pf.kit>=.25:pf.kit)&&wi==12){const br=MCS.find(o=>o.br);if(br&&(!q||d>3)){const db=d2(br.x,br.z,p.x,p.z);if(db<1.7){p.f=Math.atan2(br.x-p.x,br.z-p.z);mqTri()}else{gx=br.x;gz=br.z;stop=1.2;fight=d<2.5}}else if(mqTryBuild(q,d))return}
  // 5) baú de verdade (bom/estratégico, sem inimigo colado)
  if(gx===null&&(pf.hum?pf.bau:pf.pocao)&&MS.on&&MS.bx&&!MS.bx[2]&&MS.bg&&(!q||d>7)){gx=MS.bx[0];gz=MS.bx[1];stop=.4;fight=false}
  // 6) luta
  if(gx===null&&q){const dx=q.x-p.x,dz=q.z-p.z,rg=RNG.includes(wi)&&(pf.mix||pf.hum);let want=rg?(pf.dist||(wi==9?5:wi==12?6:7)):1.6+(q.sz||1)*.4;if(wi==12&&!rg)want=Math.min(want,W[12].L.r-.8);   // chave do Maquinista (2,3 m): para dentro do alcance (antes ficava a 2,6–3,2 m dos grandes e errava)
    
    if(pf.kite&&wi==3){J.x=J.z=0;const nr=E.filter(e=>e.hp>0&&!e.dorm&&d2(e.x,e.z,p.x,p.z)<4.5).length;if((nr>0||d<4.5)&&p.dcd<=0){mv(-dx-dz*.4,-dz+dx*.4);dodge();return}if(d>17){mv(dx,dz);nav(q.x,q.z,1)}else if(!AQ.length&&CD.sh>.03&&d<8)mv(-dx,-dz);p.f=Math.atan2(dx,dz);p.bl=.12;return}
    if(d>want+.6){mv(dx,dz);nav(q.x,q.z,1)}else if(rg&&pf.mix&&d<want-2.5)mv(-dx,-dz);else if(rg&&pf.mix)mv(-dz*.5,dx*.5);
    if((pf.hum?Math.random()<pf.zah:pf.zona)&&zoneAhead(J.x,J.z)){J.x=-J.x;J.z=-J.z}
    // vira para o alvo quando está parado (a mira do toque faz o resto)
    if(Math.hypot(J.x,J.z)<.1)p.f=Math.atan2(dx,dz);
    if(wi==10&&d<16&&(!pf.hum||Math.random()<pf.corr)&&corrB(q,d))return;
    const reach=rg?(wi==9?14:12):want+1.4;if(d<reach&&Math.random()<(pf.hum?pf.ataque:(pf.reac||.6)+.25)){if(!((pf.hum?Math.random()<pf.kit:pf.kit)&&kit(q,d)))press(q,d)}return}
  if(gx===null){if(!ST.wp||t>ST.wpT||d2(ST.wp[0],ST.wp[1],p.x,p.z)<2){const a=Math.random()*PI2,r=Math.random()*25;ST.wp=[Math.sin(a)*r,Math.cos(a)*r];ST.wpT=t+5}gx=ST.wp[0];gz=ST.wp[1]}
  const dx=gx-p.x,dz=gz-p.z,dd=Math.hypot(dx,dz);if(dd>stop){mv(dx,dz);nav(gx,gz,0)}else ST.av=null;
  if((pf.hum?Math.random()<pf.zah:pf.zona)&&zoneAhead(J.x,J.z)){const a=J.x;J.x=-J.z;J.z=a}
  // anda preso num obstáculo: pula/esquiva de lado
  if(fight&&q&&d<3)press(q,d)}
// começa uma run: classe w, raça 0 (Humano), dificuldade dif, perfil pf, sem BOTs aliados
function begin(w,dif,mode,fase,nv,pts){ST.mode=mode;ST.pf=P[mode]||P.bom;ST.av=null;ST.avN=0;ST.avT=0;ST.nt=0;ST.nStk=0;ST.avO=null;ST.ev=new WeakMap();ST.wv=new WeakMap();ST.bs=new Set();ST.dq=[];ST.lowE=ST.fgE=0;ST.fgT=0;ST.hc=[0,0,0,0];ST.dg0=0;ST.pd0=0;ST.ph=[];ST.hits=[];ST.shopLV=-1;ST.hold={};ST.mqFv=new WeakMap();ST.mqPT=ST.mqFar=ST.mqWt=ST.mqNoA=0;ST.trSq=[];ST.trL=-1;ST.trPT=0;ST.nHunt=0;ST.mqLd=1e9;
  try{localStorage.setItem('arena_dif',String(dif))}catch(e){}DIFS=dif;BOT.n=0;CAMV=0;setRace(0);showScr('play');start(w);const c=document.getElementById('cls');if(c)c.style.display='none';
  // atalho para as fases do fim: pula direto para a fase 'fase' com nível 'nv' e 'pts' pontos para a loja (compra o plano da classe na hora)
  if(fase>1){for(let i=1;i<fase;i++)lvlUp();if(nv>1)xGain(Math.max(0,(()=>{let s_=0;for(let l=XL.lv;l<nv;l++)s_+=10+l*8;return s_-XL.xp})()),0);while(XL.opts&&XL.opts.length)xPick((Math.random()*XL.opts.length)|0);if(pts){XL.pt+=pts;VND.g=VND.g||null;const b_={inv:XL.inv,pt:XL.pt,plan:IREC[wi]||[],w:wi};for(let k=0;k<10;k++){b_.pt=XL.pt;const id=botWant(b_);if(id==null)break;VND.flt='';VND.items=vdItems();const i=VND.items.indexOf(id);if(i<0)break;const p0=XL.pt;vdBuy(i);if(XL.pt===p0)break}}}
  ST.zs=new Set();ST.zm=0;ST.lvIn=XL.lv;ST.tIn=0;ST.T=0;ST.LV=LV;ST.k0=kills;ST.h0=HRT.n}
// roda n quadros de 50 ms; devolve o estado (e registra cada troca de fase)
// o que tirou vida neste quadro (para saber do que o robô morre)
function hitCtx(dm){const zall=BX.filter(f=>botInZone(f,p.x,p.z)||f.k=='zp'&&d2(f.x,f.z,p.x,p.z)<1.6).map(f=>f.k+(f.go?'!':'')).join(',');const ne=E.filter(e=>e.hp>0&&!e.dorm).map(e=>[e,d2(e.x,e.z,p.x,p.z)]).sort((a,b)=>a[1]-b[1])[0];const zs=BX.filter(f=>!f.go&&botInZone(f,p.x,p.z)).map(f=>f.k).join('');
  const ep=EP.some(a=>!a.vis&&a.m&&d2(a.m.position.x,a.m.position.z,p.x,p.z)<2);return{dm:Math.round(dm),mx:Math.round(PMX),T:Math.round(ST.T),f:LV,fb:FBS.ph,e:ne?ne[0].k+(ne[0].boss?'*':'')+'@'+ne[1].toFixed(1):'',z:zs,pj:ep?1:0,inv:p.inv>0?1:0,za:zall,dg:p.dg>0?1:0}}
function run(n){const hu=ST.pf.hum;for(let i=0;i<n;i++){{const F=E.find(e=>e.k=='F5'&&e.hp>0);if(F&&F.dpi>=0){const k=F.vw>0?'janela':DMP[F.dpi];ST.dmT=ST.dmT||{};ST.dmT[k]=(ST.dmT[k]||0)+.05}}   // tempo em cada parte da luta com o Demônio (fase 5)
let w=i%3==0;if(hu&&ST.dq.length){const n0=ST.dq.length;ST.dq=ST.dq.filter(a=>a>t);if(ST.dq.length<n0)w=true}if(w)think();const h0=p.hp;try{loopBody(last+50)}catch(err){errLog(err)}if(hu)hSweep();ST.T+=.05;if(h0-p.hp>PMX*.08){ST.hits.push(hitCtx(h0-p.hp));if(ST.hits.length>8)ST.hits.shift()}
    if(FBS.ph==2&&ST.fb0==null)ST.fb0=ST.T;   // começo da luta com o chefe final (fbs = segundos de luta)
    for(const e of E)if(e.k[0]=='X'&&e.id)ST.zs.add(e.id);{const n=E.filter(e=>e.k[0]=='X'&&e.hp>0).length;if(n>ST.zm)ST.zm=n}   // Heróis do Passado vistos (zs), mais de uma vez ao mesmo tempo (zm) e pontos da fase (pp)
    if(LV!==ST.LV){ST.ph.push({f:ST.LV,pp:Math.round((XL.ppA||[])[(XL.ppA||[]).length-1]||0),zs:ST.zs.size,zm:ST.zm,nvIni:ST.lvIn,nvFim:XL.lv,s:Math.round(ST.T-ST.tIn),fbs:ST.fb0!=null?Math.round(ST.T-ST.fb0):-1,abates:kills-ST.k0,cor:ST.h0-HRT.n});ST.zs=new Set();ST.zm=0;ST.fb0=null;ST.LV=LV;ST.lvIn=XL.lv;ST.tIn=ST.T;ST.k0=kills;ST.h0=HRT.n}
    if(dead||PTR)break}
  return st()}
function st(){return{pp:Math.round(XL.pp||0),zs:ST.zs?ST.zs.size:0,zm:ST.zm,dmT:ST.dmT,LV,nv:XL.lv,hp:Math.round(p.hp),mx:Math.round(PMX),dead:!!dead,ptr:!!PTR,pgt:!!PGT,fb:FBS.ph,ms:MS.on?(MS.st?1:0):-1,boss:!!bossOn,T:Math.round(ST.T),tf:Math.round(ST.T-ST.tIn),cor:HRT.n,pt:Math.round(XL.pt),inv:XL.inv.map(s=>s.id),ph:ST.ph,hits:dead?ST.hits:[],err:ST.err||0,em:ST.em||'',hc:ST.hc,nStk:ST.nStk||0,hunt:ST.nHunt||0,LT:Math.round(LT),nE:E.filter(e=>e.hp>0&&!e.dorm).length,mt:MS.on?msD().t+MS.c+'/'+MS.n:'',x:Math.round(p.x),z:Math.round(p.z),k:kills,bh:(E.find(e=>e.boss&&e.hp>0)||{}).hp|0,big:E.filter(e=>e.hp>0&&e.k=='b').length,dc:ST.dcV?[ST.dcV,ST.dcB|0,ST.dcK|0]:undefined,pac:ST.pcV?[ST.pcV,ST.dcB|0,ST.dcK|0]:undefined}}
return{begin,run,st,ST}})();
