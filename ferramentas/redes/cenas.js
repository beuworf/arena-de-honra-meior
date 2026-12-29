const M=module.exports={};
// herói bate sozinho: vira para o inimigo mais perto, chega perto e aperta a sequência (o=○ t=△ q=□ d=esquiva j=pulo)
const LUTA=(seq,every=11,al=2.1)=>`if(s_==0){const [q,b]=G_.perto();if(q&&!(p.att>0))p.f=Math.atan2(q.x-p.x,q.z-p.z);if(q&&b>${al}&&!(p.att>0)){J.x=(q.x-p.x)/b;J.z=(q.z-p.z)/b}else J.x=J.z=0;const L='${seq}';if(f%${every}==2){const k=L[(f/${every}|0)%L.length];if(k=='o')p.bl=.2;if(k=='t')p.bh=.2;if(k=='q')p.bs=.2;if(k=='d')dodge();if(k=='j')jump()}}`;
const A=.6,F=A+Math.PI*.8;         // A = lado da câmera; F = lado oposto (fundo da imagem)
const arco=(n,r,ks,hp,ab=2.2)=>`G_.roda(${n},${r},${JSON.stringify(ks)},${hp},${F-ab/2},${ab})`;
const K=['n','n','r','n','b'];
// uma cena curta por classe (vídeo das 14 classes)
const cl=(w,fase,o)=>Object.assign({w,fase,f:66,nv:25,d:6.3,h:2.4,ini:arco(7,2.8,K,9),act:LUTA('otoot'),gira:.25},o);
M.k0=cl(0,1,{act:LUTA('ootot')});
M.k1=cl(1,2,{act:LUTA('oottd',10)});
M.k2=cl(2,4,{gira:-.25,act:LUTA('tooto')});
M.k3=cl(3,2,{ini:arco(8,7,K,7,1.6),act:LUTA('tototo',9,9)});
M.k4=cl(4,2,{act:LUTA('ottoo',9)});
M.k5=cl(5,6,{act:LUTA('otqoo',9)});
M.k6=cl(6,6,{ini:arco(8,6,K,9,1.7),act:LUTA('totqto',9,8)});
M.k7=cl(7,5,{act:LUTA('ottot')});
M.k8=cl(8,7,{act:LUTA('oottoo',8)});
M.k9=cl(9,8,{ini:`for(const k of['z','m','s'])nPress(k);`+arco(8,6,K,9,1.8),pre:70,d:7,act:LUTA('toto',9,7)});
M.k10=cl(10,5,{act:LUTA('tooto',10)});
M.k11=cl(11,1,{ini:arco(8,5.5,K,12,1.8)+';p.bs=.12',d:7,pre:50,act:LUTA('qoqtoq',9,6)});
M.k12=cl(12,3,{ini:`MQ.pc=99;[0,1,4,8].forEach((k,i)=>{const a=${F}+(i-1.5)*.75;mqPlace(k,p.x+Math.sin(a)*2.6,p.z+Math.cos(a)*2.6)});`+arco(9,7.5,K,12,2),d:7.6,h:3.4,pre:30,act:LUTA('ooto',10,6)});
M.k13=cl(13,2,{ini:arco(8,4.6,K,9,2)+`;for(const [s,i] of [[0,-1],[3,0],[6,1]]){TRS.ch=3;TRS.sel=s;p.x+=i*.01;trPlant()}`,act:LUTA('otqoto',9),d:6.4});
// inimigos voando
M.v1={w:4,fase:1,f:110,ini:arco(9,2.7,['n','n','b'],10,2.8),act:LUTA('otjoto',10),d:9,h:2.5,gira:.3,alvo:`const V=E.filter(e=>e.hp>0&&e.y>.4);let y=0;for(const e of V)y=Math.max(y,e.y);return[p.x,1.7+Math.min(1.3,y*.3),p.z]`};
M.v2={w:4,fase:5,f:100,ini:arco(9,2.7,['n','r','b'],9,2.8),act:LUTA('tojtoo',10),d:9,h:2.5,gira:-.3,alvo:`const V=E.filter(e=>e.hp>0&&e.y>.4);let y=0;for(const e of V)y=Math.max(y,e.y);return[p.x,1.7+Math.min(1.3,y*.3),p.z]`};
M.v3={w:4,fase:2,f:100,ini:arco(9,2.7,['n','n','b'],12,2.8),act:LUTA('otjoto',10),d:9,h:2.5,gira:.3,alvo:`const V=E.filter(e=>e.hp>0&&e.y>.4);let y=0;for(const e of V)y=Math.max(y,e.y);return[p.x,1.7+Math.min(1.3,y*.3),p.z]`};

// chefes: o herói luta e a câmera enquadra os dois
const chefe=(k,fase,w,o)=>Object.assign({w,fase,f:75,nv:30,d:9.5,h:2.2,gira:.22,pre:30,esp2:6000,ini:`p.x=0;p.z=8;window.B_=G_.mk('${k}',p.x+Math.sin(${F})*4.2,p.z+Math.cos(${F})*4.2,9999);`,
 aqc:`B_.sp=B_.sp;`,act:LUTA('otoot',10,3.2),alvo:`const b=B_;return[(b.x*1.4+p.x)/2.4,1.9+(b.y||0)*.5,(b.z*1.4+p.z)/2.4]`,lado:0},o);
M.b1=chefe('F1',1,1,{gira:-.2,espera:'EMD.m.hum_f'});M.b2=chefe('F2',2,7);M.b3=chefe('F3',3,4,{d:9.6,an:.75});M.b4=chefe('F4a',4,2,{gira:-.2});M.b5=chefe('F5',5,0,{d:11});M.b6=chefe('F6',7,8,{carga:"vrLoad();1",espera:"EMD.m.hum_m"});M.b7=chefe('F7',6,10,{carga:"otoLoad();1",espera:"EMD.m.hum_n"});M.b8=chefe('F8',8,5);
// heróis do passado: x0 = eles vêm andando para a câmera (o herói fica atrás dela); x1 a x3 = luta com a câmera entre o herói e o inimigo mais perto
M.x0={w:0,fase:8,f:84,nv:30,d:5.2,h:1.25,an:0,gira:.05,fov:44,oy:.25,pre:80,esp2:5000,corta:99,aqc:`X_.forEach((e,i)=>{e.cd=9;e.wind=0;e.x=(i-2)*1.15;e.z=2.8-Math.abs(i-2)*.9})`,ini:`p.x=0;p.z=16;p.f=Math.PI;window.X_=['X6','X0','X2','X7','X5'].map((k,i)=>{const e=G_.mk(k,(i-2)*1.15,2.8-Math.abs(i-2)*.9,900);e.za=.2;return e})`,
 act:`X_.forEach((e,i)=>{e.cd=9;e.wind=0;e.x+=((i-2)*1.15-e.x)*.2;e.z=Math.min(e.z,2.8-Math.abs(i-2)*.9+f*.022)})`,alvo:`const f_=F_;return[0,1.35,2.8+f_*.016]`};
const past=(L,w,fase,o)=>Object.assign({w,fase,f:90,nv:30,d:6.4,h:1.9,an:A,gira:.2,pre:25,esp2:5000,ini:`p.x=0;p.z=8;${JSON.stringify(L)}.forEach((k,i,a)=>{const g=${F}+(i-(a.length-1)/2)*.9;const e=G_.mk(k,p.x+Math.sin(g)*3.2,p.z+Math.cos(g)*3.2,400);e.za=.3})`,act:LUTA('ototo',11),
 alvo:`const [q,b]=G_.perto();if(!q||b>5)return[p.x,1.2,p.z];return[(p.x+q.x)/2,1.25,(p.z+q.z)/2]`,corta:1.9},o);
M.x1=past(['X0','X2'],1,8);M.x2=past(['X1','X5'],2,8,{gira:-.2});M.x3=past(['X4','X7','X0','X13'],7,6,{d:7.4});
// lendários: liga o item e dispara o efeito
const T4=`const e=E.find(e=>e.hp>0&&e.k!='fz');if(e&&s_==0&&(f==14||f==52)){LGS.n=9;LGS.nt=t-.1;LGW=0;e.guN=9;e.guT=t+9;p.f=Math.atan2(e.x-p.x,e.z-p.z);pasHit(e,'m',1)}`;
const len=(c,w,o)=>Object.assign({w,fase:2,f:78,nv:30,d:7.6,h:3,gira:.25,pre:60,esp2:2500,ini:`kitLoad('lendarios');XL.inv=[{id:'${c}',sp:0}];invApply();`+arco(7,3.4,['n','r','n','b'],60),act:LUTA('oto',14)+T4},o);
M.l_est=len('lest',6,{fase:6,d:9.5,h:3.6});M.l_sol=len('lsol',7,{fase:8,gira:-.25});M.l_mac=len('lmac',2,{fase:1});M.l_chf=len('lchf',3,{d:9,h:3.2});M.l_mat=len('lmat',4);M.l_cra=len('lcra',9,{fase:8,gira:-.25});M.l_ten=len('lten',10,{fase:5});M.l_bes=len('lbes',12,{fase:3});M.l_sin=len('lsin',0,{fase:4,gira:-.25});M.l_nuv=len('lnuv',11,{fase:7,d:8.5});
// destruição
const casa=(i,w,o)=>Object.assign({w,fase:1,f:110,nv:20,d:11,h:3.4,gira:.12,pre:5,ini:`window.H_=QB.h.filter(h=>h.t=='${o&&o.t||'casa'}')[${i}];{const a=Math.atan2(-H_.x,-H_.z);p.x=H_.x+Math.sin(a)*(H_.R*.9+.6);p.z=H_.z+Math.cos(a)*(H_.R*.9+.6);p.f=a+Math.PI;G_.ang=a+.75}`,
 act:`p.f=Math.atan2(H_.x-p.x,H_.z-p.z);J.x=J.z=0;if(s_==0&&f%12==2)f%24==2?p.bl=.2:p.bh=.2;if(s_==0&&!H_.dead&&f%12==8&&f<66){if(f>55)H_.hp=1;qbHit(H_,1)}`,alvo:`return[(p.x+H_.x)/2,1.7,(p.z+H_.z)/2]`,corta:99},o);
M.d1=casa(0,2);M.d2=casa(2,7,{gira:-.12});M.d3=casa(1,0,{t:'pedra',fase:3,d:12});M.d4=casa(3,4);
// aliados
const coop=(w,fase,o)=>Object.assign({w,fase,f:100,nv:25,d:8.6,h:3.1,gira:.25,pre:40,esp2:6000,corta:2.2,ini:`BOT.n=3;BOT.iq=2;botStart();BOT.l.forEach((b,i)=>{const a=${A}+Math.PI*.5+(i-1)*1.3;b.x=p.x+Math.sin(a)*2;b.z=p.z+Math.cos(a)*2});`+arco(10,4.2,['n','r','n','c','b'],30),act:LUTA('ototo',11)},o);
M.a1=coop(0,1);M.a2=coop(2,5,{gira:-.25,d:8});M.a3=Object.assign(coop(1,5),{ini:coop(1,5).ini+`;G_.limpa();window.B_=G_.mk('F5',p.x+Math.sin(${F})*5,p.z+Math.cos(${F})*5,9999)`,d:12,alvo:`return[(B_.x+p.x)/2,1.8,(B_.z+p.z)/2]`});
// a chegada das classes: todos os heróis são BOTs movidos pela cena (H_ = lista; m = andar até lá), o jogador fica escondido; portais = o portal de runas do jogo, vários ao mesmo tempo
const ELENCO=`LV=LV;BOT.cfg=[0,7,1,2,3,4,5,6,8,9,10,11,12,13].map((w,i)=>({w,rc:[0,0,1,3,1,3,1,2,4,0,0,2,1,0][i]}));`;
const palco=L=>`${ELENCO}BOT.cfg=BOT.cfg.filter(c=>${JSON.stringify(L)}.includes(c.w));BOT.n=BOT.cfg.length;botStart();botTick=dt=>{G_.so();for(const b of BOT.l){if(b.alvo){const dx=b.alvo[0]-b.x,dz=b.alvo[1]-b.z,d=Math.hypot(dx,dz),v=b.v||2.2;if(d>.08){const k=Math.min(1,v*dt/d);b.x+=dx*k;b.z+=dz*k;b.f=Math.atan2(dx,dz)}else{b.alvo=null;if(b.fim!=null)b.f=b.fim}}avUpd(b,dt)}};
 window.bossAI=dt=>{};window.H_=w=>BOT.l.find(b=>b.w==w);BOT.l.forEach(b=>{if(b.tag)b.tag.remove();b.tag=null;b.x=0;b.z=-60;b.y=0;b.av.children.forEach(o=>{if(o.isMesh&&o.geometry&&o.geometry.type=='CircleGeometry')o.visible=false})});
 pg.visible=false;BX.length=0;SL_=[];p.x=0;p.z=30;p.f=Math.PI;PO_=[];G_.portal=(x,z,f,c,at)=>{portOpen(x,z,1);const o=PGT;o.rn.forEach(m=>S.remove(m));PGT=null;vdClear();o.g.rotation.y=f;o.g.traverse(m=>{if(m.material&&m.material.blending==THREE.AdditiveBlending)m.material.color.setHex(c)});if(o.g.userData.ru)o.g.userData.ru.color.setHex(c);o.bm.visible=false;o.at=at;o.c=c;o.x=x;o.z=z;PO_.push(o);return o};
 G_.portais=f=>{for(const o of PO_){const k=Math.max(0,Math.min(1,(f-o.at)/9));o.g.visible=k>0;o.g.scale.setScalar(Math.max(.01,1-Math.pow(1-k,3)));o.d1.rotation.z+=.07;o.d2.rotation.z-=.11;const u=o.g.userData;if(u.an)u.an.rotation.z+=.03;if(f==o.at+2){ring(o.x,o.z,2.6,o.c);puff(o.x,1.6,o.z,26,o.c,5,4,.9,.16);sfx('lvl')}}};
 G_.horda=(n,z0,ab)=>{const K=['n','n','r','n','b','n','n','r'];for(let i=0;i<n;i++){const l=i/10|0,c=i%10,e=G_.mk(K[(i*5+l)%K.length],(c-4.5)*ab+(l%2?.7:0)+Math.sin(i*7)*.3,z0-l*1.7+Math.cos(i*5)*.3,40);e.f=0;SL_.push(e)}};
 G_.so=()=>{if((G_.nq=(G_.nq|0)+1)%15==1)S.traverse(o=>{if(o.isMesh&&o.material&&o.material.transparent&&o.geometry&&/Ring|Circle/.test(o.geometry.type)&&o.material.color&&o.material.color.b>.8&&o.material.color.r<.5)o.visible=false});for(const f of BX.splice(0))for(const m of[f.w,f.b,f.m,...(Array.isArray(f.sp)?f.sp:[])])if(m&&m.isObject3D)S.remove(m);for(let i=E.length-1;i>=0;i--)if(!SL_.includes(E[i])){const e=E[i];E.splice(i,1);enRelE(e)}};
 G_.para=v=>{for(const e of SL_)if(e.hp>0){e.cd=9;e.cht=9;e.ch=e.chw=e.wind=e.fl=0;e.y=0;e.vy=0;e.x=e.X0??(e.X0=e.x);e.z=(e.Z0??(e.Z0=e.z));e.Z0+=v||0;if(e.g)e.g.rotation.y=0;e.f=0}};`;
const TODAS=[0,7,1,2,3,4,5,6,8,9,10,11,12,13],CORP=[0xffc24a,0x9fe2ff,0xff5a3a,0x7dff6a,0xc77dff,0xffffff];
const EXERC=`G_.horda(50,-9,1.75);for(const [k,x,z] of [['F5',0,-14.5],['F2',-6.2,-12],['F8',8.4,-13]]){const b=G_.mk(k,x,z,9999);SL_.push(b)}`;
const GUA=`const g=H_(0);g.x=0;g.z=0;g.f=Math.PI;g.bd=2;`;
const cheg=o=>Object.assign({w:0,fase:4,nv:30,an:0,gira:0,pre:90,esp2:9000,corta:-99,lado:0,espera:'EMD.ok'},o);
// 1: de joelhos, o exército ao fundo · 2: levanta, câmera baixa nas costas · 3: primeiro portal, sai o Paladino
M.h1=cheg({f:130,d:4.6,h:1.0,fov:40,gira:.03,an:.35,ini:palco([0,7])+EXERC+GUA,aqc:'G_.para(0)',act:'G_.para(.004)',alvo:'return[0,.95,-.6]'});
M.h2=cheg({f:95,d:5.6,h:1.15,fov:44,an:-.18,gira:.05,ini:palco([0,7])+EXERC+GUA,aqc:'G_.para(0)',act:`G_.para(.006);if(f==22&&s_==0){const g=H_(0);g.bd=0;g.ga='mPowerUp'}`,alvo:'return[0,1.25,-1]'});

M.h3=cheg({f:100,d:7.2,h:1.5,fov:48,an:.12,gira:-.04,ini:palco([0,7])+GUA+`g.bd=0;g.f=-1.9;const q=H_(7);q.x=-2.9;q.z=-1.4;q.f=1.2;q.av.visible=false;G_.portal(-2.9,-1.6,.95,0xffc24a,12)`,act:`if(s_==0){G_.portais(f);const q=H_(7);if(f==24){q.av.visible=true;q.alvo=[-1.75,-.1];q.v=1.7;q.fim=1.4}if(f==66)q.ga='mPowerUp'}`,alvo:'return[-1.15,1.35,-.3]'});
// uma chegada por classe: o portal abre, o herói sai andando para a câmera e faz a pose
const GEST={1:'mSwCombo',2:'mZYell',3:'bow',4:'mSpearT',5:'mDualCombo',6:'cXF',8:'mKickSp',9:'kSummon',10:'mAngry',11:'cZL',12:'cKT',13:'cTI'};
[1,2,3,4,5,6,8,9,10,11,12,13].forEach((w,i)=>{const l=i%2?1:-1;M['p'+w]=cheg({f:44,d:4.3,h:1.0,fov:42,an:l*.32,gira:-l*.18,pre:90,esp2:5000,ini:palco([w])+`const q=H_(${w});q.x=0;q.z=-1.9;q.f=0;q.av.visible=false;G_.portal(0,-2.1,0,${CORP[i%6]},0)`,
 act:`if(s_==0){G_.portais(f+4);const q=H_(${w});if(f==5){q.av.visible=true;q.alvo=[0,.1];q.v=3.6;q.fim=0}if(f==22)q.ga='${GEST[w]}'}`,alvo:'return[0,1.2,0]'})});
// a linha das 14, com os portais atrás; depois, a carga
const LINHA=`TODAS_=${JSON.stringify([9,11,3,6,1,7,0,2,8,10,4,5,12,13])};TODAS_.forEach((w,i)=>{const b=H_(w),x=(i-6.5)*1.25;b.x=x;b.z=Math.abs(i-6.5)*.28;b.f=Math.PI;b.X=x});`;
const TRIO=`[[7,0,1,2],[8,3,10,4,5],[9,6,11,12,13]].forEach((L,l)=>L.forEach((w,i)=>{const b=H_(w);b.x=(i-(L.length-1)/2)*1.35;b.z=4.5+l*1.6;b.f=Math.PI;b.X=b.x;b.Z=b.z}));`;
M.h5=cheg({f:120,d:3.3,h:1.2,fov:58,an:Math.PI+.12,gira:-.05,esp2:14000,ini:palco(TODAS)+LINHA+`BOT.l.forEach(b=>b.z+=5);for(let i=0;i<7;i++)G_.portal((i-3)*3.1,9.2+Math.abs(i-3)*.5,Math.PI,${JSON.stringify(CORP)}[i%6],-9)`,act:`if(s_==0){G_.portais(f);if(f==30)BOT.l.forEach((b,i)=>{b.ga=['mAngry','mPowerUp','kCheer','mSwAtk'][i%4]})}`,alvo:'const u=Math.min(1,F_/108),k=u*u*(3-2*u);return[-7+14*k,1.3,5.9-.9*Math.cos((k-.5)*2)]'});
M.h6=cheg({f:80,d:9,h:4,fov:58,an:.1,gira:.08,esp2:14000,ini:palco(TODAS)+TRIO+EXERC,aqc:'G_.para(0)',act:`G_.para(.035);if(s_==0){if(f==4)BOT.l.forEach((b,i)=>{b.alvo=[b.X*1.1,b.Z-13];b.v=7+i%3*.6});if(f>50&&f%4==0){const e=SL_.find(e=>e.hp>0&&e.k[0]!='F'&&BOT.l.some(b=>Math.hypot(b.x-e.x,b.z-e.z)<1.7));if(e){puff(e.x,1.2,e.z,18,0xffd35a,6,5,.6,.16);sfx('hit')}}}`,alvo:'const b=H_(0);return[0,1.1,b.z-1.6]'});

// ==== semana 2 ====
// combo certinho: só aperta o próximo botão quando o golpe acaba; '-' = pausa que troca o final (LL-L), 0 a 4 = troca a flecha, '.' = espera; al = distância em que para de andar (99 = não anda)
const COMBO=(seq,al=2.1,ini=6)=>`if(s_==0){const [q,b]=G_.perto(),L='${seq}';if(f==0){G_.ci=0;G_.nx=${ini}}if(q&&!(p.att>0))p.f=Math.atan2(q.x-p.x,q.z-p.z);if(q&&b>${al}&&!(p.att>0)){J.x=(q.x-p.x)/b;J.z=(q.z-p.z)/b}else J.x=J.z=0;
 if(f>=G_.nx&&!(p.att>0)&&!(p.dg>0)){const k=L[G_.ci++%L.length];G_.nx=f+2;if(k=='-')G_.nx=f+9;else if(k=='.')G_.nx=f+5;else if(k=='o')p.bl=.2;else if(k=='t')p.bh=.2;else if(k=='q')p.bs=.2;else if(k=='d')dodge();else if(k=='j'){jump();G_.nx=f+7}else if(k>='0'&&k<='4')arwSet(+k)}}`;
// golpes de uma classe: perto, câmera baixa, inimigos que aguentam alguns golpes
const gp=(w,fase,seq,o)=>Object.assign({w,fase,f:90,nv:30,d:6,h:2.1,gira:.22,esp2:3500,ini:arco(8,2.7,['n','r','n','b'],14,2.4),act:COMBO(seq)},o);
const FERA=`;an.x=p.x+1.5;an.z=p.z+.4;an.en=100;`;
const CORRE=(n,r,ks,hp,ab)=>arco(n,r,ks,hp,ab)+`;for(const e of E)e.cd=9;`;
// quatro modos: sozinho, amigos, 2 contra 2 (discos azul e vermelho, como no jogo) e até a morte
M.m1=gp(0,5,'oootoo',{d:7.4,h:2.7,f:85,ini:arco(9,3,K,10,2.4)+';'+arco(14,8,['n','r','n','b','c'],20,2.6)});
M.m2=coop(4,2,{gira:.2,d:8,ini:'BOT.cfg=[{w:7,rc:3},{w:6,rc:2},{w:8,rc:4}];'+coop(4,2).ini+FERA});
const duelo=(L,o)=>cheg(Object.assign({fase:8,f:95,d:7.4,h:2.6,fov:50,gira:.22,esp2:9000,pre:40,ini:palco(L.map(q=>q[0]))+`DU_=${JSON.stringify(L)};DU_.forEach(q=>{const b=H_(q[0]);b.bx=q[1];b.bz=q[2];b.x=q[1];b.z=q[2]});for(const q of DU_){if(q[4]==null)continue;const m=new THREE.Mesh(new THREE.RingGeometry(.7,.9,24),new THREE.MeshBasicMaterial({color:q[4]?0xff4a4a:0x88c8ff,transparent:true,opacity:.9,depthWrite:false,side:THREE.DoubleSide}));m.rotation.x=-Math.PI/2;S.add(m);H_(q[0]).an_=m}`,
 aqc:'DU_.forEach(q=>{const b=H_(q[0]),a=H_(q[3]);b.f=Math.atan2(a.x-b.x,a.z-b.z);if(b.an_)b.an_.position.set(b.x,.06,b.z)})',
 // cada um avança no adversário na sua vez, bate, e o outro recua com o impacto
 act:`if(s_==0)DU_.forEach((q,i)=>{const b=H_(q[0]),a=H_(q[3]),c=(f+q[5])%36;b.f=Math.atan2(a.x-b.x,a.z-b.z);const s=Math.sin(b.f),k=Math.cos(b.f),D=Math.hypot(a.x-b.x,a.z-b.z);
  if(c==4)b.ga=q[6];if(c>=2&&c<10&&D>1.7){b.x+=s*.2;b.z+=k*.2}
  if(c==12&&D<2.7){const x=(a.x+b.x)/2,z=(a.z+b.z)/2;puff(x,1.3,z,16,i%2?0xffd35a:0xffffff,6,4,.4,.12);sfx(i%2?'parry':'heavy');shake=.25;a.rc_=8}
  if(b.rc_>0){b.rc_--;b.x-=s*.13;b.z-=k*.13}if(b.an_)b.an_.position.set(b.x,.06,b.z)})`,alvo:'return[0,1.2,0]'},o));
M.m3=duelo([[7,-1.3,1.3,2,0,0,'cPE'],[2,-1.3,-1.3,7,1,18,'cBS'],[5,1.3,1.3,1,0,9,'cAR'],[1,1.3,-1.3,5,1,27,'cGW']],{an:1.1});
M.m4=duelo([[10,0,-1.9,0,null,0,'cCA'],[0,-1.9,-.6,8,null,14,'cSR'],[8,-1.2,1.7,4,null,28,'cMH'],[4,1.2,1.7,3,null,7,'cLR'],[3,1.9,-.6,10,null,21,'cQR']],{an:.4,gira:-.25,d:6.6,h:2.4});
// pose: o herói de frente para a câmera e a horda chegando por trás dele
const POSE=(w,fase,g,at,o)=>gp(w,fase,'.',Object.assign({f:80,d:4.4,h:1.15,an:A+.12,gira:-.1,fov:44,ini:arco(14,10,['n','r','n','b'],14,1.5)+`;p.f=${A};for(const e of E)e.cd=9`,pre:14,act:`if(s_==0){J.x=J.z=0;p.f=${A};if(f==${at})p.ga='${g}'}`},o));
// Selvagem
M.s1=POSE(4,2,'mZYell',10,{d:5.2,ini:arco(14,10,['n','r','n','b'],14,1.5)+`;p.f=${A};for(const e of E)e.cd=9`+FERA,aqc:`an.x=p.x+Math.cos(${A})*1.1;an.z=p.z-Math.sin(${A})*1.1;an.g.rotation.y=${A}`,alvo:`return[p.x+Math.cos(${A})*.6,1.1,p.z-Math.sin(${A})*.6]`});
M.s2=gp(4,2,'oooot',{ini:arco(8,2.7,['n','r','n','b'],14,2.4)+FERA,d:6.8});
M.s3=gp(4,6,'ooo.',{ini:arco(7,3,['n','n','b'],10,1.8)+FERA,d:5.8,gira:-.22});
M.s4=gp(4,6,'oo',{ini:arco(6,2.8,['n','r'],16,2.2)+FERA,f:100,d:4.6,h:1.3,act:COMBO('oo.')+`if(s_==0&&f%34==8){const [q]=G_.perto();if(q)anAtk(f%68==8?'pounce':'bite',q,{big:1})}`,alvo:'return[an.x,.95,an.z]',corta:1});
M.s5=gp(4,2,'oooototo',{f:130,ini:arco(10,2.7,['n','r','n','b'],22,2.4)+FERA,d:8,h:2.4,alvo:'return[p.x,p.y*.6+1.05,p.z]'});
// Arqueiro
const alvos=(ks,n=9,r=7,hp=14,ab=1.4)=>CORRE(n,r,ks,hp,ab);
M.q1=gp(3,2,'0oo',{ini:alvos(['n','r','n'],12,9,7,1.7),d:5.6,h:2,an:.1,gira:.12,act:COMBO('0ooo',99)});
M.q2=gp(3,2,'1oo',{ini:alvos(['n','r','b'],10,6.5,12,1.2),d:7,h:2.6,an:.1,act:COMBO('1ooo',99)});
M.q3=gp(3,6,'4oo',{ini:alvos(['n','r','n'],10,5.5,30,1.4),d:6.6,h:2.5,gira:-.2,act:COMBO('4ooo',99)});
M.q4=gp(3,5,'3oo',{ini:`for(let i=0;i<7;i++)G_.mk(i%3?'n':'r',p.x+Math.sin(${F})*(3.5+i*1.5),p.z+Math.cos(${F})*(3.5+i*1.5),9);`,d:7,h:2.7,an:.35,gira:.08,act:COMBO('3ooo',99),alvo:`return[p.x+Math.sin(${F})*1.2,1.05,p.z+Math.cos(${F})*1.2]`});
M.q5=gp(3,2,'oo-o.',{ini:arco(6,2.2,['n','r','n'],9,2),d:5.4,h:1.9});
// Guardião: vivo = toma golpe de verdade; a vida volta a cada passo
const ESC=`K.KeyL=1;p.hp=PMX;`;
const CERCO=`p.f=${F};J.x=J.z=0;for(const e of E){if(e.cd>.35)e.cd=.35;if(!(e.wind>0)&&!(e.stun>0)){const x=e.x-p.x,z=e.z-p.z,d=Math.hypot(x,z)||1;if(d>1.7){e.x-=x/d*.13;e.z-=z/d*.13}}}`;
M.g1=gp(0,5,'.',{vivo:1,ini:arco(8,2.2,['n','r','n','r'],90,1.7)+`;p.f=${F}`,corta:.5,lado:99,f:90,d:5.2,h:1.5,an:A+1.2,gira:.14,act:ESC+`p.pw=0;if(s_==0){${CERCO}}`,alvo:`return[p.x+Math.sin(${F})*.7,1.15,p.z+Math.cos(${F})*.7]`});
M.g2=gp(0,5,'.',{vivo:1,ini:arco(5,2,['n','r','n'],90,1.2)+`;p.f=${F}`,corta:.5,lado:99,f:80,d:4.8,h:1.4,an:A-1.2,gira:-.14,act:ESC+`p.pw=f%26>12?.25:0;if(s_==0){${CERCO}}`,alvo:`return[p.x+Math.sin(${F})*.7,1.15,p.z+Math.cos(${F})*.7]`});
M.g3=gp(0,5,'oo-o.',{ini:arco(8,2.6,['n','r','n','b'],12,2.4)});
M.g4=gp(0,4,'otttt',{gira:-.22});
M.g5=gp(0,1,'.',{ini:arco(9,6,['n','r','n','b'],16,1.6),f:75,d:6.4,act:`if(s_==0){J.x=J.z=0;if(f==8){K.KeyL=1;dodge()}if(f==20)K.KeyL=0;if(f>=26){${COMBO('tto').replace('if(f==0){G_.ci=0;G_.nx=6}','if(f==26){G_.ci=0;G_.nx=26}')}}}`});
// Disciplinado
M.e1=POSE(1,7,'mPowerUp',14);
M.e2=gp(1,7,'oto.',{});
M.e3=gp(1,6,'t..',{ini:arco(7,7,['n','r','b'],16,1),act:COMBO('t...',99),d:6.6});
M.e4=gp(1,7,'oo-o.',{gira:-.22});
M.e5=gp(1,6,'ttt.',{ini:arco(5,2.4,['b','r','b'],14,1.6),d:5.6});
// Berserk
M.z1=POSE(2,4,'mZYell',8);
M.z2=gp(2,4,'ooo',{});
M.z3=gp(2,1,'ot.',{gira:-.22,d:6.6});
M.z4=gp(2,4,'oo-o',{d:6.4,gira:-.2});
M.z5=gp(2,1,'oot',{gira:-.22});

// ==== semana 3 ====
// vez(f, código): roda uma vez no quadro f (dentro do act)
const vez=(...L)=>'if(s_==0){'+L.map(([f,c])=>`if(f==${f}){${c}}`).join('')+'}';
const PT=(a,d)=>`p.x+Math.sin(${F}+(${a}))*${d},p.z+Math.cos(${F}+(${a}))*${d}`;      // ponto à frente do herói: ângulo e distância
// Maquinista
M.u1=POSE(12,3,'cKT',14,{d:5.2,h:1.3,f:85,pre:46,ini:`mqClear();MQ.pc=99;p.f=${A};mqPlace(1,${PT(1.45,1.9)});mqPlace(0,${PT(-.1,1.9)});`+arco(14,9,['n','r','n','b'],12,1.5)});
M.u2=gp(12,3,'.',{gira:-.05,d:8.4,h:3,f:100,ini:'mqClear();MQ.pc=99;'+arco(16,8,['n','r','n','b'],30,1.8),act:vez([4,`p.ga='cKT';mqPlace(1,${PT(1.3,2.3)})`],[24,`p.ga='cKT';mqPlace(0,${PT(-.05,2.3)})`],[44,`p.ga='cKT';mqPlace(2,${PT(.3,3.7)})`])+`if(s_==0){J.x=J.z=0;p.f=${F}}`});
M.u3=gp(12,3,'.',{d:7,h:2.4,f:100,gira:-.2,ini:'mqClear();MQ.pc=99;'+arco(12,5,['n','r','n','b'],40,1.6),act:vez([5,`p.ga='cKT';mqPlace(8,${PT(0,2.2)})`])+`if(s_==0){J.x=J.z=0;p.f=${F}}`,alvo:`const g=MCS.find(c=>c.t=='G');return g?[(g.x*1.5+p.x)/2.5,1.3,(g.z*1.5+p.z)/2.5]:[p.x,1.2,p.z]`});
M.u4=gp(12,3,'.',{gira:-.05,d:8.8,h:3.2,f:110,ini:`mqClear();MQ.pc=99;mqPlace(1,${PT(1.3,2.3)});mqPlace(0,${PT(-.05,2.3)});mqPlace(2,${PT(.3,3.7)});`+arco(20,5.4,['n','n','r','n','b'],60,2.2),act:`if(s_==0){J.x=J.z=0;p.f=${F}}`});
// Necromante
M.c1=POSE(9,8,'kSummon',10,{d:4.6});
M.c2=gp(9,8,'.',{gira:-.12,an:.2,d:7,h:2.6,f:100,ini:arco(12,7,['n','r','n','b'],30,1.7),act:vez([4,"nPress('z')"],[26,"p.f-=.7;nPress('m')"],[48,"p.f+=1.2;nPress('s')"])+`if(s_==0){J.x=J.z=0;if(f<3||f>60)p.f=${F}}`});
M.c3=gp(9,8,'.',{d:7,h:1.8,f:95,gira:-.08,alvo:`return[p.x+Math.sin(${F})*1.6,1,p.z+Math.cos(${F})*1.6]`,pre:6,ini:arco(9,5.5,['n','r','n'],30,1.6),act:vez([2,`p.ga='kSummon';dogSummon();TM.forEach(m=>{m.x=p.x+Math.sin(${F}+.5)*2;m.z=p.z+Math.cos(${F}+.5)*2;m.t=4.9})`],[12,`dogSummon();const m=TM[TM.length-1];m.x=p.x+Math.sin(${F}-.6)*2;m.z=p.z+Math.cos(${F}-.6)*2;m.t=4.9`])+`if(s_==0){J.x=J.z=0;p.f=${F}}`});
M.c4=gp(9,8,'.',{d:9,h:2.6,f:110,an:.2,gira:-.12,ini:`for(const k of['z','m','s'])nPress(k);`+arco(14,6,['n','r','n','b'],20,1.8),pre:50,act:vez([6,"p.ga='kSummon';vultSummon()"])+`if(s_==0){J.x=J.z=0;p.f=${F}}`,alvo:'return[p.x,1.7,p.z]'});
// Assassino
M.o1=gp(5,8,'.',{d:6.4,h:2,f:80,an:.25,ini:CORRE(8,7,['n','r','n','n'],20,1.1),act:`if(s_==0&&f==10){p.f=p.dir=${F};J.x=Math.sin(${F});J.z=Math.cos(${F});dodge()}`+COMBO('ot').replace('if(f==0)','if(f==22)').replace('G_.nx=6','G_.nx=22').replace('if(f>=','if(f>21&&f>=')});
M.o2=gp(5,8,'tt.',{d:5.8,f:85,an:.2,gira:-.15,ini:arco(9,4,['n','r','n','b'],22,2)});
M.o3=gp(5,8,'oot.to.',{d:5.8,gira:-.22,f:95});
M.o4=gp(5,8,'oo.oot',{d:6.6,f:110,esp2:3500,ini:arco(12,4.2,['n','r','n','n'],40,2.6)+';for(const e of E){e.mx=40;e.hp=8.5}'});
// Mago: elemento + qual magia (0 □, 1 △, 2 ○)
const mag=(...L)=>vez(...L.map(([f,e,k])=>[f,`if(el!=${e})setEl(${e});for(const c of['m0','m1','m2','cl'])CD[c]=0;pst=100;p.${['bs','bh','bl'][k]}=.2`]))+`if(s_==0){J.x=J.z=0;const [q]=G_.perto();if(q)p.f=Math.atan2(q.x-p.x,q.z-p.z)}`;
const mg=(act,o)=>gp(6,6,'.',Object.assign({d:7,h:2.5,ini:arco(10,5,['n','r','n','b'],16,1.7),act},o));
M.y1=mg(mag([3,0,0],[16,0,1],[42,0,2]),{f:75});
M.y2=mg(mag([3,1,1],[26,1,2],[46,1,0]),{f:75,fase:7,gira:-.2,ini:arco(10,4,['n','r','n','b'],16,1.9)});
M.y3=mg(mag([3,2,0],[12,2,2],[36,2,1],[50,2,2]),{f:75,fase:8,an:.2,gira:-.12,ini:arco(10,2.9,['n','r','n','b'],16,2.2)});
M.y4=mg(mag([3,3,0],[30,3,1]),{f:80,fase:5,d:7.6,gira:-.2});
M.y5=mg(mag([4,0,0],[24,1,0],[50,0,1],[74,1,0]),{f:110,d:7.6,h:2.8,ini:arco(14,5.4,['n','r','n','b'],45,1.8)});
// Armadilheiro
M.r1=gp(13,7,'.',{d:7,h:2.5,f:90,pre:2,ini:`TRS.ch=3;for(const [s,a,d] of [[0,-.3,3.2],[7,.25,3],[1,.02,4.6]]){const x=p.x,z=p.z;TRS.ch=3;TRS.sel=s;p.x+=Math.sin(${F}+a)*d;p.z+=Math.cos(${F}+a)*d;trPlant();p.x=x;p.z=z}`+arco(10,8.5,['n','r','n','b'],8,.9),act:`if(s_==0){J.x=J.z=0;p.f=${F}}`,alvo:`return[p.x+Math.sin(${F})*1.3,1,p.z+Math.cos(${F})*1.3]`});
M.r2=gp(13,7,'ot.',{d:5.8,f:70,ini:arco(10,4,['n','r','n','b'],30,2)});
M.r3=gp(13,2,'oot.',{d:6.2,f:80,gira:-.2});
M.r4=gp(13,2,'.',{d:7.4,h:2.5,f:85,gira:-.12,ini:arco(14,6.2,['n','r','n','b'],14,1.6),act:vez([4,`TRS.pk=0;TRS.sel=5;p.f=${F};const x=p.x,z=p.z;p.x+=Math.sin(${F})*2.6;p.z+=Math.cos(${F})*2.6;trPlant();p.x=x;p.z=z`])+`if(s_==0){J.x=J.z=0;p.f=${F}}`,alvo:`return[p.x+Math.sin(${F})*1.4,1.1,p.z+Math.cos(${F})*1.4]`});
M.r5=gp(13,7,'.',{d:9,h:2.8,f:90,gira:-.1,an:.75,ini:'G_.px=p.x;G_.pz=p.z;'+arco(10,3.6,['n','r','n'],10,1.6),act:vez([6,`p.f=p.dir=${F}+Math.PI*.72;J.x=Math.sin(p.f);J.z=Math.cos(p.f);dodge();p.dv=9`],[14,`J.x=J.z=0`])+`if(s_==0&&f>20){const [q]=G_.perto();if(q)p.f=Math.atan2(q.x-p.x,q.z-p.z)}`,alvo:`return[(G_.px+p.x)/2,1,(G_.pz+p.z)/2]`});
// Corrompido
M.w1=POSE(10,8,'mAngry',12,{d:3.6,h:1.35,alvo:'return[p.x,1.45,p.z]'});
M.w2=gp(10,8,'.',{d:6.8,h:2.2,an:.5,gira:-.18,f:90,ini:arco(10,7.5,['n','r','n','r'],20,1),act:`if(s_==0){J.x=J.z=0;pst=100;if(f==0)p.f=${F}-.45;K.KeyL=f>5&&f<80?1:0}`,alvo:`return[p.x+Math.sin(${F}),1.3,p.z+Math.cos(${F})]`});
M.w3=gp(10,8,'t..oo.',{an:.2,gira:-.12,d:7,f:90,ini:arco(9,5.4,['n','r','n','b'],14,1.6)});
M.w4=gp(10,8,'.',{an:.2,gira:-.12,d:8.6,h:2.2,f:115,ini:arco(12,4.6,['n','r','n','b'],26,2),act:vez([8,'giantOn()'])+COMBO('ooo.',4,34),alvo:'return[p.x,.6+1.05*(p.gs||1),p.z]'});
M.w5=gp(10,8,'.',{d:10,h:2.6,f:90,an:.5,gira:-.15,pre:70,ini:arco(12,7.5,['n','r','n','b'],30,1.2)+';giantOn()',act:`if(s_==0){J.x=J.z=0;pst=100;if(f==0)p.f=${F}-.4;K.KeyL=f>5&&f<80?1:0}`,alvo:`return[p.x+Math.sin(${F})*1.8,2.2,p.z+Math.cos(${F})*1.8]`});
