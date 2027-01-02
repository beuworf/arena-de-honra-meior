// Grava os clipes da tela de seleção: um por golpe (previas/g<classe>_<golpe>.webp, 400×250, 12 quadros/s; evoluções 360×225), jogando quadro a quadro com as teclas de verdade.
// Uso (ver ferramentas/redes/LEIA-ME.md para LAB_NM e NODE_PATH): node gravar.js <classe> [golpe... | e | e<n>...]  (e = as 11 evoluções, em cenas-evolucao.js; sem nada = tudo)      OUT=pasta  FOLHA=pasta também monta uma folha de conferência por clipe (com T=1, só ela)
// Os efeitos dos itens iniciais ficam desligados (niGo): o clipe mostra só o que é da classe.
// A ordem dos golpes é a mesma da tabela SELG do index.html. Regravar quando a roupa ou o golpe mudar.
const lib=require('../redes/abrir.js'),{execFileSync:X}=require('child_process'),fs=require('fs'),path=require('path');
const OUT=process.env.OUT||path.resolve(__dirname,'../../previas'),TMP=fs.mkdtempSync(path.join(require('os').tmpdir(),'clipes-'));
const A=.6,F=A+Math.PI*.8,VW=480,VH=300;      // A = lado da câmera; F = para onde o herói olha (fundo da imagem)
const arco=(n,r,ks,hp,ab=1.8)=>`G_.roda(${n},${r},${JSON.stringify(ks)},${hp},${F-ab/2},${ab});`,K2=['n','r','n'];
const PT=(a,d)=>`p.x+Math.sin(${F}+(${a}))*${d},p.z+Math.cos(${F}+(${a}))*${d}`;
const calmo='for(const e of E)e.cd=9;',vira=`p.f=p.dir=${F};`;
// letras: o t q = toque em ○ △ □ · O T Q = segura · z x v = solta · d = R1 · j = ✕ · l = L1 · r = R2 · 0-4 = flecha · s = START · código entre {}
const TE={o:'p.bl=.25',t:'p.bh=.25',q:'p.bs=.25',O:'K.KeyJ=1',T:'K.KeyK=1',Q:'K.KeyL=1',z:'K.KeyJ=0',x:'K.KeyK=0',v:'K.KeyL=0',d:'dodge()',j:'jump()',l:'bagT()',r:'p.br=.25',s:'swap()'};
// combo: aperta o próximo quando o golpe anterior acaba, sempre virado para o inimigo mais perto
const C=(seq,al=2.1,ini=8)=>`if(s_==0){const [q,b]=G_.perto(),L='${seq}';if(f==0){G_.ci=0;G_.nx=${ini}}if(q&&!(p.att>0))p.f=Math.atan2(q.x-p.x,q.z-p.z);if(q&&b>${al}&&b<20&&!(p.att>0)&&G_.ci<L.length){J.x=(q.x-p.x)/b;J.z=(q.z-p.z)/b}else J.x=J.z=0;
 if(f>=G_.nx&&G_.ci<L.length&&!(p.att>0)&&!(p.dg>0)){const k=L[G_.ci++];G_.nx=f+2;if(k=='.')G_.nx=f+6;else if(k=='o')p.bl=.25;else if(k=='t')p.bh=.25;else if(k=='q')p.bs=.25;else if(k=='d'){dodge();G_.nx=f+4}else if(k=='j'){jump();G_.nx=f+8}}}`;
// tempo certo: [quadro, letra] (30 quadros por segundo)
const V=(...L)=>`if(s_==0){J.x=J.z=0;${L.map(([f,k])=>`if(f==${f}){${TE[k]||k}}`).join('')}}`;
const mira='if(s_==0&&!(p.att>0)){const [q]=G_.perto();if(q)p.f=p.dir=Math.atan2(q.x-p.x,q.z-p.z)}';
const perto=(hp=16,n=5)=>arco(n,2.5,K2,hp,2),longe=(d=7,n=4,hp=16,ab=1)=>arco(n,d,K2,hp,ab)+calmo;
const cerco=`p.f=${F};J.x=J.z=0;for(const e of E){if(e.cd>.35)e.cd=.35;if(!(e.wind>0)&&!(e.stun>0)){const x=e.x-p.x,z=e.z-p.z,d=Math.hypot(x,z)||1;if(d>1.7){e.x-=x/d*.13;e.z-=z/d*.13}}}`;
const defesa={vivo:1,an:A+1.1,d:5.4,ini:arco(5,2.2,K2,90,1.6),act:`K.KeyL=1;p.pw=0;if(s_==0){${cerco}}`,alvo:`return[p.x+Math.sin(${F})*.6,1.05,p.z+Math.cos(${F})*.6]`};
// câmera no meio do caminho entre o herói e o animal / o cão do Necromante
const FE='return[(p.x+an.x)/2,1,(p.z+an.z)/2]',CAO="const g=TM.find(m=>m.k=='d')||p;return[(p.x+g.x)/2,1,(p.z+g.z)/2]";
const fera='an.x=p.x+1.6;an.z=p.z+.3;an.en=100;',mq='mqClear();MQ.pc=99;',meio=`return[p.x+Math.sin(${F})*1.5,1.05,p.z+Math.cos(${F})*1.5]`;
const roda=(n,r,hp)=>arco(n,r,K2,hp,6.28),fila=(n,d0,dd,hp)=>`for(let i=0;i<${n};i++)G_.mk(['n','r','n'][i%3],p.x+Math.sin(${F})*(${d0}+i*${dd})+(i%2-.5)*.6,p.z+Math.cos(${F})*(${d0}+i*${dd}),${hp});`+calmo;
const mg=(e,...L)=>`if(s_==0&&f==0)setEl(${e});if(s_==0)pst=100;`+V(...L)+mira;
const S={
0:{fase:5,c:[defesa,{ini:longe(5.5,3),act:V([4,'Q'],[14,'d'],[40,'v']),alvo:meio},{ini:perto(),act:C('ooo')},{ini:perto(),act:C('ot')},{ini:perto(24),act:C('ttt')},{ini:perto(24,3),act:C('tto.oo'),d:6.8}]},
1:{fase:7,c:[{ini:longe(8,3),act:C('t',99,12),d:7,alvo:meio},{ini:perto(),act:C('ooo')},{ini:arco(3,3,['r','n','n'],40,1.2),act:C('oot')},{ini:perto(14,7),act:C('to')},{ini:perto(24),act:C('ttt')},defesa]},
2:{fase:3,c:[{ini:perto(70,7),act:C('ooo')},{ini:perto(70,7),act:C('oot')},{ini:perto(70,7),act:C('ot')},{ini:longe(4,3),act:C('t',99,10),alvo:meio},{ini:longe(7,6,14),act:V([8,'j'],[18,'j']),d:8.6,h:2.4,alvo:'return[p.x,p.y*.8+1.05,p.z]'}]},
3:{fase:2,c:[{ini:longe(8,5),act:`if(f==0)arwSet(0);`+C('oo',99),alvo:meio},{ini:longe(7,6),act:`if(s_==0&&f==0)arwSet(0);if(s_==0&&f==6)arwSet(1);`+C('oo',99,12),d:6.8,alvo:meio},{ini:longe(5,8,30,2),act:`if(s_==0&&f==0)arwSet(0);`+V([8,'r'])+mira,alvo:meio},{ini:perto(16,3)+calmo,act:`if(s_==0&&f==0)arwSet(0);`+V([10,'d'])+mira,d:7},{ini:perto(),act:C('qqq')}]},
4:{fase:2,c:[{ini:perto()+fera,act:C('qqq')},{ini:longe(5.5,3,60)+fera,act:V([10,'o'])+mira,d:8,alvo:FE},{ini:perto(30,3)+fera,act:C('qqt.qq'),d:7},{ini:perto(16,7)+fera,act:C('qt')},{ini:perto()+fera,act:C('tt'),d:6.6},{ini:longe(3.2,3,60,.8)+fera+'an.awS=9;',act:'an.en=100;if(f<8)an.bcd=0;'+V([8,'t'],[8,'T'],[40,'x'])+mira,d:7.4,n:60,alvo:FE}]},
5:{fase:7,c:[{ini:longe(6,3),act:C('t',99,12),alvo:meio},{ini:longe(8,2,40,.5),act:V([6,'t'],[28,'t'])+mira,d:7.4,alvo:`return[p.x,1.05,p.z]`},{ini:longe(7,4,20,.4),act:V([10,'q'])+mira,d:7.2},{ini:perto(40,3),act:C('ot')},{ini:perto(40,4)+'for(const e of E)e.hp=8.5;',act:C('oot')},{ini:`G_.roda(3,2.4,${JSON.stringify(K2)},30,${F-2.3},.9);`+calmo,act:V([10,'j'],[19,'j']),d:8.4,h:2.4}]},
6:{fase:6,c:[{ini:longe(8,3),act:V([4,'s'],[18,'s'],[32,'s'],[46,'s']),d:4.6,pre:10,ini0:'setEl(0);'},{ini:longe(6,6),act:mg(0,[8,'q'],[34,'setEl(1);CD.m0=0;p.bs=.25']),d:6.6,alvo:meio},{ini:arco(8,3.4,K2,30,2.6)+calmo,act:mg(1,[10,'t']),d:6.8},{ini:longe(5.5,6,40),act:mg(0,[4,'q'],[30,'o']),d:6.6,alvo:meio},{ini:longe(3,4,30,.6),act:mg(0,[10,`${vira}J.x=Math.sin(${F});J.z=Math.cos(${F});dodge()`]),d:7}]},
7:{fase:5,n:60,c:[{ini:arco(8,2.4,K2,20,3),act:V([2,'O'],[42,'z'])+mira},{ini:arco(8,3.2,K2,30,6.28),act:V([2,'Q'],[10,'o'],[40,'v'])+mira,d:7,h:3.2},{ini:longe(5,6,30),act:V([2,'Q'],[10,'t'],[40,'v'])+mira,d:7,alvo:meio},{ini:longe(7,3),act:V([12,'t']),d:4.8},{ini:longe(7,3,30,.5),act:V([10,'l'])+mira,d:7,alvo:meio},{ini:perto(30,7),act:C('ott'),d:6.8}]},
8:{fase:7,c:[{ini:perto(40,4),act:C('oooooo')},{ini:perto(30,4),act:C('oot')},{ini:perto(60,4),n:78,act:C('ootoooo'),d:7.4},{ini:perto(30,5),act:C('ttt'),d:6.6},{ini:longe(8,3),act:V([8,'j'],[17,'t'])+mira,d:8.4,h:2.4,alvo:'return[p.x,p.y*.8+1.05,p.z]'},{ini:perto(30,4),act:C('tto')},Object.assign({},defesa,{n:66})]},
9:{fase:4,c:[{ini:longe(6,4,30),act:V([6,'o']),d:6.4,alvo:meio},{ini:longe(7,4,30),act:V([6,'t']),d:6.4,alvo:meio},{ini:longe(5,4,30),act:V([6,'q']),d:6.4,alvo:meio},{ini:longe(5,4,30),act:V([10,`${vira}dodge()`]),d:7.6,n:60,alvo:CAO},{ini:longe(6,5,30),act:V([6,'j'],[15,'j']),an:A+.8,d:9,h:3,alvo:'return[p.x,1.2+p.y*.6,p.z]'},{ini:longe(6,5,30)+"nPress('z');",act:V([4,'O'],[50,'z']),d:6.8,n:66,alvo:meio}]},
10:{fase:4,c:[{ini:perto(20,6),act:C('ooo')},{ini:longe(6,5,20),act:V([10,'t'])+mira,d:7,alvo:meio},{ini:longe(4.5,5,30,.8),act:V([6,'o'],[14,'d'])+mira,d:7,alvo:meio},{ini:longe(6,2,60,.5),act:V([6,'t'],[26,'d'])+mira,d:7},{ini:longe(7,6,40,.4),act:`pst=100;`+V([6,'Q'],[56,'v'])+`p.f=${F};`,d:6.8,alvo:meio},{ini:arco(8,4,K2,40,3),act:`if(f<20)pst=100;`+V([4,'j'],[13,'j'],[46,'o']),n:72,d:9,h:2.6,alvo:'return[p.x,.6+1.05*(p.gs||1),p.z]'}]},
11:{fase:1,c:[{ini:longe(5,5,30),act:V([8,'q']),d:6.4,alvo:meio},{ini:`totClear();for(const a of[-.7,.7]){p.f=${F}+a;p.x+=Math.sin(p.f)*2;p.z+=Math.cos(p.f)*2;totPlace();p.x=0;p.z=PZ_}${vira}`+arco(8,4.4,K2,30,1.4),act:V([8,'q']),d:7.6,h:3,alvo:meio},{ini:longe(5,6,30),act:V([8,'o'])+mira,d:6.6,alvo:meio},{ini:longe(6,4,30),act:V([6,'o'],[18,'o'])+mira,d:7,alvo:meio},{ini:longe(8,3),act:V([10,'t']),d:4.8},{ini:arco(5,4.6,K2,30,1)+calmo,act:V([6,'j'],[15,'j'],[36,'q'],[50,'o'])+mira,n:72,d:7}]},
12:{fase:3,c:[{ini:mq+longe(6,6,40),act:V([4,`p.ga='cKT';mqPlace(0,${PT(.5,2.2)})`],[24,`p.ga='cKT';mqPlace(4,${PT(-.5,2.2)})`])+vira,d:7.2,h:2.8,n:66,alvo:meio},{ini:mq+longe(5,6,40),act:V([4,`p.ga='cKT';mqPlace(8,${PT(0,2.2)})`])+vira,d:7,n:66,alvo:meio},{ini:mq+perto(),act:C('ooo')},{ini:mq+`mqPlace(0,${PT(.3,1.9)});`+longe(7,5,40),act:V([12,'t'])+vira,d:6.4,pre:70,alvo:meio},{ini:mq+`mqPlace(7,${PT(.7,2)});mqPlace(8,${PT(-.6,2)});`+longe(6,7,40),act:V([8,'q'])+vira,d:7.4,h:2.8,pre:70,alvo:meio},{ini:mq+`mqPlace(0,${PT(.9,2.2)});mqPlace(1,${PT(.1,2.8)});mqPlace(4,${PT(-.7,2.4)});`+longe(7,8,60,1.6),act:V([99,'t'])+vira,d:8,h:3,pre:70,alvo:meio}]},
13:{fase:2,c:[{ini:'TRS.ch=3;TRS.sel=0;'+longe(6,3),act:V([6,'Q'],[24,'v'])+`if(s_==0&&f>38&&f<52){J.x=-Math.sin(${F});J.z=-Math.cos(${F})}`+vira,an:A+1,d:6.2,n:66,alvo:'return[0,.95,PZ_]'},{ini:`TRS.ch=3;TRS.sel=0;p.x+=Math.sin(${F})*1.6;p.z+=Math.cos(${F})*1.6;trPlant();p.x=0;p.z=PZ_;`+longe(6.5,3,20,.3),act:V([6,'O'],[26,'z'])+mira,d:7,alvo:meio},{ini:longe(7,6,30,2),act:V([6,'T'],[26,'x'])+vira,d:7.2,alvo:meio},{ini:perto(),act:C('ooo')},{ini:perto(20,4),act:C('tt'),d:6.6},{ini:perto(16,4)+calmo,act:V([10,'l'])+mira,an:A+.5,d:7.4}]}};
// um golpe por flecha, por torreta, por golem, por armadilha e por magia (mesma ordem de SELG)
const fl=n=>({ini:longe(6.5,6,60,.8),act:`if(s_==0&&f==0)arwSet(${n});`+V([5,'o'],[33,'o'])+mira,d:7,alvo:meio,n:60});
const tr=(n,o)=>Object.assign({ini:`TRS.sel=${n};TRS.ch=3;TRS.pk=0;p.x+=Math.sin(${F})*3;p.z+=Math.cos(${F})*3;trPlant();p.x=0;p.z=PZ_;TRP.forEach(o=>o.arm=.1);${vira}`+longe(8.2,6,60,.6),act:vira,d:7.4,h:2.6,n:66,pre:3,alvo:meio},o||{});
const mc=(n,o)=>Object.assign({ini:mq+`mqPlace(${n},${PT(.15,2.2)});`+longe(6.5,6,60,1),act:vira,d:6.8,h:2.4,pre:60,n:60,alvo:meio},o||{});
S[3].c.push(fl(1),fl(2),Object.assign(fl(3),{ini:arco(6,6,K2,60,.12)+calmo+`E.forEach((e,i)=>{e.x=p.x+Math.sin(${F})*(3.6+i*1.1);e.z=p.z+Math.cos(${F})*(3.6+i*1.1)});`}),fl(4));
// golem é pequeno: câmera mais perto e mirando nele
const go={d:4.6,h:1.9,alvo:'const g=MCS[MCS.length-1]||p;return[p.x*.3+g.x*.7,.8,p.z*.3+g.z*.7]'};
S[12].c.push(mc(0,{ini:mq+`mqPlace(0,${PT(.15,2.2)});`+longe(5,6,60,.8)}),mc(1),mc(2),mc(3),mc(4),mc(6),mc(7,go),mc(8,go),mc(9,go),mc(10,go),mc(11,{...go,ini:mq+`mqPlace(1,${PT(.7,2)});mqPlace(11,${PT(-.4,2.2)});MCS[0].hp=MCS[0].mx*.4;`+longe(6.5,5,60,1)}));
S[13].c.push(tr(0),tr(1),tr(2),tr(3),tr(4),tr(5),tr(6),tr(7));
{const L=longe(6,6,60,.9),D={ini:fila(5,1.6,1,40),d:7,alvo:meio},ds=`${vira}J.x=Math.sin(${F});J.z=Math.cos(${F});dodge()`,z='for(const k in CD)CD[k]=0;',q=(ini,act,o)=>Object.assign({ini,act,d:6.8,alvo:meio,n:60},o||{});
 S[6].c=[S[6].c[0],q(L,mg(0,[6,'q'],[32,z+'p.bs=.25'])),q(L,mg(0,[6,'t'],[32,z+'p.bh=.25'])),q(L,mg(0,[4,'q'],[30,'o'])),q(D.ini,mg(0,[8,ds]),D),
  q(L,mg(1,[6,'q'],[30,z+'p.bs=.25'])),q(roda(8,2.8,40)+calmo+'E.forEach(e=>e.slow=4);',mg(1,[6,'t'],[32,z+'for(const e of E)e.slow=4;p.bh=.25']),{d:7,h:2.6}),q(L,mg(1,[4,'q'],[30,'o'])),q(D.ini,mg(1,[8,ds]),D),
  q(longe(5,5,60,.9),mg(2,[8,'q']),{n:72}),q(perto(40,5),mg(2,[8,'t']),{alvo:'return[p.x,1.05,p.z]',n:66}),q(roda(6,2.8,40)+calmo,mg(2,[8,'o']),{d:7,h:2.4}),q(D.ini,mg(2,[8,ds]),D),
  q(longe(6,5,60,1),mg(3,[8,'q']),{n:78,h:2.4}),q(roda(7,2.6,40),mg(3,[8,'t']),{d:8,h:2.8}),q(perto(40,4)+calmo+'window.tc_=[0,1.05,PZ_];',mg(3,[12,'o']),{d:8.4,h:2.8,alvo:'tc_[0]+=(p.x-tc_[0])*.13;tc_[2]+=(p.z-tc_[2])*.13;return tc_'}),q(D.ini,mg(3,[8,ds]),D)]}
const EV=require('./cenas-evolucao.js')({C,V,F,K2,arco,perto,longe,cerco,mira,vira,PT,calmo,fera,mq,meio,mg,A,FE,CAO});
(async()=>{const w=+process.argv[2],K=S[w],so=process.argv.slice(3),LC=[...K.c.map((c,i)=>[i,c]),...EV[w].map((c,i)=>['e'+i,c])].filter(([i])=>!so.length||so.includes(''+i)||so.includes('e')&&(''+i)[0]=='e');
 await lib('pc',{esp:800,set:{res:720,cm:1,sh:1,ql:2,ol:1,fx:1,gr:1,nb:0}},async a=>{await a.pg.setViewportSize({width:VW*2,height:VH*2});
  if(w==4)await a.ev('{const k=2;an.type=k;an.max=60;an.hp=60;AM2.color.setHex(AN[k][1]);AM2.map=TFUR;anLook(k)};1');
  await a.begin(w,1,'pro',K.fase,1);
  await a.ev(`(()=>{const st=document.createElement('style');st.textContent='body>*:not(canvas){visibility:hidden!important}';document.head.appendChild(st);achFlag=()=>{};toast=()=>{};niGo=()=>1;window.PZ_=8;
   window.G_={limpa:()=>{for(let i=E.length-1;i>=0;i--){const e=E[i];e.hp=0;E.splice(i,1);enRelE(e)}EP.length&&EP.splice(0).forEach(a=>a.m&&a.m.parent&&a.m.parent.remove(a.m))},
    mk:(k,x,z,hp)=>{const e=spawn(k,1);e.x=x;e.z=z;e.y=0;if(hp)e.hp=e.mx=hp;return e},
    roda:(n,r,ks,hp,a0,arc)=>{for(let i=0;i<n;i++){const a=a0+(n>1?i/(n-1):.5)*arc,q=r*(1+.12*((i*7)%3-1));G_.mk(ks[i%ks.length],p.x+Math.sin(a)*q,p.z+Math.cos(a)*q,hp)}},
    perto:()=>{let q=null,b=99;for(const e of E)if(e.hp>0&&!e.dorm){const d=Math.hypot(e.x-p.x,e.z-p.z);if(d<b){b=d;q=e}}return[q,b]},
    passo:v=>{if(MS.on)msClear();sp=bsp=1e9;LT=20;p.hp=PMX*(G_.vida||1);if(!v)p.inv=9;
     if(G_.ev!=null){XL.lv=AWL[G_.ev];for(const k of G_.AW)if(k!=G_.cd)CD[k]=99;if(G_.ev!=10||!G_.go)ULQ.t=t+9}G_.go=0;
     G_.now+=16.7;for(const q of G_.q.splice(0))q[0]<=G_.now?q[1]():G_.q.push(q);loopBody(last+16.7)},
    ult:()=>{ULQ.t=0;G_.go=1},AW:'awap awav awco awes awgi awme awms awmt awmu awo awpv awrk awru awsc awtn awto awts awae'.split(' '),q:[],now:0,sim:0};
   // os setTimeout do jogo andam no tempo da gravação, não no do relógio
   {const st=window.setTimeout,rd=Math.random;window.setTimeout=(fn,ms,...a)=>G_.sim&&ms<4000?(G_.q.push([G_.now+(ms||0),()=>fn(...a)]),0):st(fn,ms,...a);Math.random=()=>rd()*(G_.sorte||1)}
   kitLoad('efeitos');kitLoad('lendarios');return 1})()`);
  for(let z=0;z<60&&!(await a.ev('!!(KIT.ok.efeitos&&KIT.ok.lendarios&&NAT.ok&&N2.ok&&ROU.ok&&XAG.ok)'));z++)await a.W(300);
  // o jogo segura a natureza que chega no meio da luta até a próxima pausa: aqui troca na hora (senão grava a palmeira de blocos); e espera a roupa feita no Blender
  await a.ev('if(NAT.pend||N2.pend){NAT.pend=N2.pend=0;const c=THM.cur;THM.cur=-1;setTheme(c)}1');for(let z=0;z<20&&!(await a.ev('!!VRMS.v.trjK'));z++)await a.W(300);console.log('natureza',await a.ev('n2On()'),'roupa',await a.ev('VRMS.v.trjK'));
  for(const [i,cc] of LC){const ev=(''+i)[0]=='e'?+(''+i).slice(1):null,c=Object.assign({n:ev==null&&K.n||54,d:6,h:1.9,an:A,gira:0,fov:40,pre:14,alvo:'return[p.x,p.y*.55+1.05,p.z]'},cc);c.d*=.8;
   await a.ev(`(()=>{G_.sim=1;G_.q.length=0;G_.ev=null;G_.cd='';G_.vida=G_.sorte=0;XL.lv=1;awCheck(0);awClear();p.gi=0;p.awIlT=p.awAvT=p.awFoT=p.awMuT=p.awRkT=p.awEsp=p.awEt=p.awTor=p.awMe=p.awOv=0;p.awEl=null;p.awSq=[];p.awLC=t;p.inv=0;p.shd=p.shdT=0;mnClear();while(CL.length)clRm(CL.pop());G_.limpa();for(const k in K)K[k]=0;J.x=J.z=0;totClear();mqClear();trClear();p.att=0;p.dg=0;p.dcd=0;p.stn=0;p.y=0;p.vy=0;p.gi=0;if(p.wf)wolfOff();p.seq='';p.ax=0;for(const k in CD)CD[k]=0;p.x=0;p.z=PZ_;${vira}for(let i=0;i<50;i++)G_.passo();p.x=0;p.z=PZ_;${vira}for(const k in CD)CD[k]=0;p.dcd=0;G_.ev=${ev};if(G_.ev!=null){XL.lv=AWL[G_.ev];awCheck(0)}G_.vida=${c.vida||0};G_.sorte=${c.sorte||0};${c.ini0||''}${c.ini};G_.cd=${c.cd&&!c.atraso?`'${c.cd}'`:"''"};if(G_.cd)CD[G_.cd]=0;for(let i=0;i<${c.pre};i++){G_.passo();p.x=0;p.z=PZ_;${vira}}G_.lx=null;G_.mv=0;G_.sim=0;p.inv=0;p.blk=0;return 1})()`);
   await a.W(500);const dir=path.join(TMP,'g'+w+'_'+i);fs.mkdirSync(dir);let k=0;
   for(let f=0;f<c.n;f++){const u=await a.ev(`(()=>{const f=${f};G_.sim=1;for(let s_=0;s_<2;s_++){${c.atraso?`if(f==${c.atraso}&&s_==0){G_.cd='${c.cd}';CD.${c.cd}=0}`:''}${c.act}G_.passo(${c.vivo||0});${c.sub||''}}${c.fim?`if(f==${c.n-1}){${c.fim}}`:''}G_.sim=0;
     const al=(()=>{${c.alvo}})(),q=G_;if(!q.lx)q.lx=al.slice();{let D=0;for(let i=0;i<3;i++)D=Math.max(D,Math.abs(al[i]-q.lx[i]));q.mv=D>.5?1:D<.12?0:q.mv;if(q.mv)for(let i=0;i<3;i++)q.lx[i]+=(al[i]-q.lx[i])*.2}if(f%2)return '';
     const a=${c.an}+f/30*${c.gira},x=q.lx[0]+Math.sin(a)*${c.d},z=q.lx[2]+Math.cos(a)*${c.d};C.fov=${c.fov};C.near=${c.d*.5};C.far=140;C.aspect=${VW/VH};C.position.set(x,Math.max(${c.h}+q.lx[1]-1.05,terH(x,z)+.4),z);C.lookAt(q.lx[0],q.lx[1],q.lx[2]);C.updateProjectionMatrix();C.updateMatrixWorld(true);
     const oc=[],sx=Math.sin(a),sz=Math.cos(a);for(const e of E)if(e.g&&e.g.visible&&(e.x-p.x)*sx+(e.z-p.z)*sz>.9&&!(e.y>1.2)){e.g.visible=false;oc.push(e.g)}for(const d of DR){const g=d.m||d.g;if(g&&g.visible){g.visible=false;oc.push(g)}}if(VND.g&&VND.g.visible){VND.g.visible=false;oc.push(VND.g)}for(const m of MCS)if(m.hb)m.hb.visible=false;
     R.render=__R0;SKYD.visible=true;SKYD.position&&SKYD.position.copy(C.position);renderFrame();const u=R.domElement.toDataURL('image/jpeg',.93);for(const g of oc)g.visible=true;R.render=()=>{};return u})()`);
    if(u)fs.writeFileSync(`${dir}/${String(k++).padStart(3,'0')}.jpg`,Buffer.from(u.split(',')[1],'base64'))}
   if(process.env.FOLHA)X('ffmpeg',['-v','error','-y','-i',dir+'/%03d.jpg','-vf','scale=240:150,select=not(mod(n\\,4)),tile=8x1','-frames:v','1',`${process.env.FOLHA}/folha_${w}_${i}.jpg`]);
   if(!process.env.T)X('ffmpeg',['-v','error','-y','-framerate','15','-i',dir+'/%03d.jpg','-vf',`fps=12,scale=${ev==null?'400:250':'360:225'}:flags=bicubic`,'-c:v','libwebp_anim','-lossless','0','-quality',process.env.Q||'24','-compression_level','6','-loop','0','-an',`${OUT}/g${w}_${i}.webp`]);
   console.log(w,i,k+' quadros',process.env.T?'':Math.round(fs.statSync(`${OUT}/g${w}_${i}.webp`).size/1024)+' KB')}})})();
