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
M.l_est=len('lest',6,{fase:6,d:9.5,h:3.6});M.l_sol=len('lsol',7,{fase:8});M.l_mac=len('lmac',2,{fase:1});M.l_chf=len('lchf',3,{d:9,h:3.2});M.l_mat=len('lmat',4);M.l_cra=len('lcra',9,{fase:8});M.l_ten=len('lten',10,{fase:5});M.l_bes=len('lbes',12,{fase:3});M.l_sin=len('lsin',0,{fase:4});M.l_nuv=len('lnuv',11,{fase:7,d:8.5});
// destruição
const casa=(i,w,o)=>Object.assign({w,fase:1,f:110,nv:20,d:11,h:3.4,gira:.12,pre:5,ini:`window.H_=QB.h.filter(h=>h.t=='${o&&o.t||'casa'}')[${i}];{const a=Math.atan2(-H_.x,-H_.z);p.x=H_.x+Math.sin(a)*(H_.R*.9+.6);p.z=H_.z+Math.cos(a)*(H_.R*.9+.6);p.f=a+Math.PI;G_.ang=a+.75}`,
 act:`p.f=Math.atan2(H_.x-p.x,H_.z-p.z);J.x=J.z=0;if(s_==0&&f%12==2)f%24==2?p.bl=.2:p.bh=.2;if(s_==0&&!H_.dead&&f%12==8&&f<66){if(f>55)H_.hp=1;qbHit(H_,1)}`,alvo:`return[(p.x+H_.x)/2,1.7,(p.z+H_.z)/2]`,corta:99},o);
M.d1=casa(0,2);M.d2=casa(2,7,{gira:-.12});M.d3=casa(1,0,{t:'pedra',fase:3,d:12});M.d4=casa(3,4);
// aliados
const coop=(w,fase,o)=>Object.assign({w,fase,f:100,nv:25,d:8.6,h:3.1,gira:.25,pre:40,esp2:6000,corta:2.2,ini:`BOT.n=3;BOT.iq=2;botStart();BOT.l.forEach((b,i)=>{const a=${A}+Math.PI*.5+(i-1)*1.3;b.x=p.x+Math.sin(a)*2;b.z=p.z+Math.cos(a)*2});`+arco(10,4.2,['n','r','n','c','b'],30),act:LUTA('ototo',11)},o);
M.a1=coop(0,1);M.a2=coop(2,5,{gira:-.25,d:8});M.a3=Object.assign(coop(1,5),{ini:coop(1,5).ini+`;G_.limpa();window.B_=G_.mk('F5',p.x+Math.sin(${F})*5,p.z+Math.cos(${F})*5,9999)`,d:12,alvo:`return[(B_.x+p.x)/2,1.8,(B_.z+p.z)/2]`});
