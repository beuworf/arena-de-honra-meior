// banco de testes: roda DENTRO do escopo do jogo (via __X.ev). filma(): quadros de um golpe; dps(): dano por segundo num boneco parado
window.BNC=(()=>{const st={n:0};
const passo=(ms=1000/60)=>{st.n+=ms;loopBody(st.n)};
const limpa=()=>{for(const e of E)enRelE(e);E.length=0;BX.length=0;EP.length=0};
function calma(){sp=1e9;bsp=1e9;LT=0;bossOn=0;p.hp=PMX;p.stn=0;dead=0;MS.on=0;if(typeof BOT!='undefined')BOT.n=0;for(const k in CD)CD[k]=0;pst=100}
function comeca(w,o={}){window.__STEP=1;mnClear();LAB.begin(w,o.dif??1,'bom',o.fase||1,o.nv||1,0);st.n=performance.now();last=st.n;for(let i=0;i<20;i++){calma();passo()}limpa();cmbClearState(CMB_S);p.x=0;p.z=o.z0??0;p.f=0;p.y=0;p.vy=0;p.att=0;p.ct=0;p.seq=''}
function alvo(x,z,o={}){const e=mkE(o.k||'n',x,z);e.id=++NID;e.hp=e.mx=o.hp||1e6;e.sp=0;e.dm=0;e.cd=1e9;E.push(e);return e}
const bt={L(){p.bl=.25},H(){p.bh=.25},S(){p.bs=.25},J(){jump()},D(){dodge()},h(){K.KeyJ=1;p.bl=.25},r(){K.KeyJ=0},B(){K.KeyL=1},b(){K.KeyL=0},_(){}};
// roteiro: [[t,botão],...]; tira uma foto a cada dq quadros; devolve a folha como imagem
async function filma(w,rot,o={}){comeca(w,o);const T=[];const n=o.na||1;for(let i=0;i<n;i++)T.push(alvo((o.ax||0)+(i-(n-1)/2)*1.4,o.az??2,o));
  const cols=o.cols||10,N=o.N||30,dq=o.dq||2,W_=o.W||190,H_=o.H||190,cv=document.createElement('canvas'),rows=Math.ceil(N/cols);cv.width=cols*W_;cv.height=rows*H_;const cx2=cv.getContext('2d');const sr=renderFrame;let k=0,q=0,tt=0;const log=[];
  const cam=new THREE.PerspectiveCamera(o.fov||34,W_/H_,.1,300);const rs0=R.getSize(new THREE.Vector2());R.setPixelRatio(1);R.setSize(W_,H_,false);const hd0=[];
  if(o.sh===0)T.forEach(e=>e.g.visible=false);
  for(let i=0;i<N*dq;i++){while(q<rot.length&&rot[q][0]<=tt+1e-6){bt[rot[q][1]]();q++}
    LT=0;sp=1e9;bsp=1e9;p.hp=PMX;passo();tt+=1/60;
    if(i%dq==0){const a=(o.ang??-1.0)+(o.gira?p.f:0),d=o.d||5.2;const ty=(o.ty??1.05)+(o.seg?p.y*.85:0);cam.position.set(p.x+Math.sin(a)*d,ty+(o.cy??.9),p.z+Math.cos(a)*d);cam.lookAt(p.x+(o.lx||0),ty,p.z+(o.lz??.5));cam.updateMatrixWorld();const bg=S.fog;S.fog=null;R.setRenderTarget(null);R.render(S,cam);S.fog=bg;
      const x=(k%cols)*W_,y=(k/cols|0)*H_;cx2.drawImage(R.domElement,0,0,W_,H_,x,y,W_,H_);cx2.fillStyle='#fff';cx2.font='11px sans-serif';const v=VRMS.v;cx2.fillText(tt.toFixed(2)+' '+(p.att>0?(p.cl||p.k)+(p.hit?'*':''):(p.dg>0?'esq':''))+' '+(v&&v.one?v.ok:v&&v.pb||'')+(p.y>.1?' y'+p.y.toFixed(1):''),x+3,y+12);k++}
    if(p.att>0&&!st.la)log.push([+tt.toFixed(2),p.cmv&&p.cmv.move,+p.dur.toFixed(2)]);st.la=p.att>0}
  R.setSize(rs0.x,rs0.y,false);const nm=o.nome||('w'+w);await fetch('/'+nm+'.jpg',{method:'POST',body:cv.toDataURL('image/jpeg',.88)});return JSON.stringify({log,hp:T.map(e=>Math.round(1e6-e.hp)),e:localStorage.getItem('arena_errs')})}
// dano por segundo: repete a sequência de botões por s segundos (aperta quando o golpe anterior acabou); medidor travado em cb
const leve=()=>{t+=1/60;if(hs>0)hs-=1/60;else upd(1/60);cx=p.x;cz=p.z};
function dps(w,seq,s=15,o={}){if(st.w!==w||o.novo){comeca(w,o);st.w=w}limpa();E.length=0;p.x=p.z=p.f=p.y=p.vy=p.att=p.ct=p.dg=p.dcd=0;p.seq='';p.aseq='';p.bl=p.bh=p.bs=0;hs=0;p.pl=0;
  const n=o.na||1,T=[],az=o.az??1.7,rr=Math.random;let sd=7;Math.random=()=>(sd=(sd*16807)%2147483647)/2147483647;for(let i=0;i<n;i++)T.push(alvo((i-(n-1)/2)*1.1,az,{k:o.k,hp:1e7}));let i=0,w0=0;const N=Math.round(s*60);
  try{for(let f=0;f<N;f++){LT=0;sp=1e9;bsp=1e9;p.hp=PMX;cmbClearState(CMB_S);pst=100;p.f=0;if(p.y<=0){p.x=0;p.z=0}
    T.forEach((e,j)=>{e.x=p.x+(j-(n-1)/2)*1.1;e.z=p.z+az;e.kx=e.kz=0;if(!o.st){e.stun=0;e.brk=0;e.kd=0}if(!o.ar)e.lf=0});
    if(!(p.att>0||p.dg>0)&&w0<=0){const c=seq[i%seq.length];if(c=='J'){if(p.y<=0){jump();i++;w0=o.pj||8}}else if(c=='D'){if(p.dcd<=0&&p.y<=0){dodge();i++}}else if(c=='g'){if(p.y<=0)i++}else if(c=='-'){i++;w0=16}else{bt[c]();i++;w0=1}}
    w0--;leve()}}finally{Math.random=rr}
  return +(T.reduce((a,e)=>a+1e7-e.hp,0)/s).toFixed(2)}
// galeria: cada clipe novo numa linha, com a arma da classe w
async function galeria(w,cl,o={}){comeca(w,{});st.w=w;const cols=o.cols||12,W_=158,H_=170,cv=document.createElement('canvas');cv.width=cols*W_;cv.height=cl.length*H_;const c2=cv.getContext('2d'),cam=new THREE.PerspectiveCamera(o.fov||34,W_/H_,.1,300),rs=R.getSize(new THREE.Vector2());R.setPixelRatio(1);R.setSize(W_,H_,false);
  for(let r=0;r<cl.length;r++){const ar=/^c.[123H]$/.test(cl[r])&&!o.gr;p.x=p.z=0;p.f=0;p.y=ar?1:0;p.vy=0;p.dg=0;p.seq='';for(let i=0;i<14;i++){limpa();E.length=0;p.x=p.z=p.f=0;if(ar){p.y=1;p.vy=0}passo()}
    p.k=/D$/.test(cl[r])?'T':'L';p.cl=cl[r];p.c={d:.6,h:.35,r:0,m:0,b:0};p.hit=1;p.dur=p.att=.62;p.ht=.35;p.lg=0;p.pl=0;
    for(let i=0;i<cols*(o.dq||3);i++){p.f=0;if(ar){p.y=1;p.vy=0}p.x=p.z=0;hs=0;passo();if(i%(o.dq||3)==0){const a=o.ang??-.9,d=o.d||4.6,ty=p.y+1.0;cam.position.set(Math.sin(a)*d,ty+.6,Math.cos(a)*d);cam.lookAt(0,ty,.2);cam.updateMatrixWorld();const bg=S.fog;S.fog=null;R.render(S,cam);S.fog=bg;const x=(i/(o.dq||3))*W_;c2.drawImage(R.domElement,0,0,W_,H_,x,r*H_,W_,H_);c2.fillStyle='#fff';c2.font='11px sans-serif';c2.fillText(cl[r]+' '+(VRMS.v.one?VRMS.v.ok+' '+VRMS.v.one.time.toFixed(2):VRMS.v.pb),x+3,r*H_+12)}}}
  R.setSize(rs.x,rs.y,false);await fetch('/'+(o.nome||'gal'+w)+'.jpg',{method:'POST',body:cv.toDataURL('image/jpeg',.88)});return 'ok'}
// lacaios do Necromante: k = z zumbi, m esqueleto mago, s escudeiro, d cão, v demônio, zz zumbi pequeno; a câmera segue o lacaio
async function filmaL(k,o={}){comeca(9,o);const tm=k=='d'||k=='v'||k=='zz',az=o.az??5,T=[];p.z=-4;for(let i=0;i<(o.na||1);i++)T.push(alvo((i-((o.na||1)-1)/2)*1.4,az,{hp:1e7,...o}));if(o.sh===0)T.forEach(e=>e.g.visible=false);
  if(k=='d')dogSummon();else if(k=='v')vultSummon();else if(k=='zz')awZombie(1,1,0);else summon(k);const M=()=>tm?TM[TM.length-1]:NM[k];let m=M();if(tm)m.t=o.t??5;m.x=0;m.z=o.mz??1;for(let i=0;i<(o.pre??30);i++){T.forEach(e=>{e.x=e.x0??(e.x0=e.x);e.z=az;e.lf=e.kd=e.stun=0});m.cd=Math.max(m.cd,.2);passo();await 0}
  const cols=o.cols||12,N=o.N||36,dq=o.dq||3,W_=o.W||158,H_=o.H||170,cv=document.createElement('canvas');cv.width=cols*W_;cv.height=Math.ceil(N/cols)*H_;const c2=cv.getContext('2d'),cam=new THREE.PerspectiveCamera(34,W_/H_,.1,300),rs=R.getSize(new THREE.Vector2());R.setPixelRatio(1);R.setSize(W_,H_,false);let k_=0;
  for(let i=0;i<N*dq;i++){T.forEach(e=>{e.x=e.x0;e.z=az;e.lf=e.kd=e.stun=0;e.kx=e.kz=0});LT=0;sp=1e9;bsp=1e9;p.hp=PMX;hs=0;if(m.cmd!==undefined)m.cmd=o.cmd??2;if(tm&&m.t<1)m.t=1;passo();
    if(i%dq==0){const g=m.g,a=o.ang??-.9,d=o.d||4.2,ty=(o.ty??1.0)+(k=='v'?g.position.y-.6:0);cam.position.set(m.x+Math.sin(a)*d,ty+.7,m.z+Math.cos(a)*d);cam.lookAt(m.x,ty,m.z+.4);cam.updateMatrixWorld();const bg=S.fog;S.fog=null;R.setRenderTarget(null);R.render(S,cam);S.fog=bg;const x=(k_%cols)*W_,y=(k_/cols|0)*H_;c2.drawImage(R.domElement,0,0,W_,H_,x,y,W_,H_);c2.fillStyle='#fff';c2.font='11px sans-serif';const e=g.md3,d1=e&&e.md&&e.md.one,q=g.qd;c2.fillText('n'+(m.k=='z'?m.hits:m.n||0)+' cd'+m.cd.toFixed(2)+' '+(d1?d1.getClip().name+' '+d1.time.toFixed(2):q&&q.ok||''),x+3,y+12);k_++}}
  R.setSize(rs.x,rs.y,false);await fetch('/'+(o.nome||'lac_'+k)+'.jpg',{method:'POST',body:cv.toDataURL('image/jpeg',.88)});return JSON.stringify({hp:T.map(e=>Math.round(1e7-e.hp)),e:localStorage.getItem('arena_errs')})}
return{bt,comeca,galeria,filma,filmaL,dps,alvo,passo,limpa,st}})();
