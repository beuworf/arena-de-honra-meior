// Grava o jogo com a tela inteira (HUD e botões) em três jeitos de jogar: pc (teclado e mouse), ctl (controle) e cel (toque). uso: node nav.js pc|ctl|cel ...   (T=n: só n quadros; LG=en: jogo em inglês, pasta nav_<modo>_en)
// Os comandos são de verdade (teclas, controle falso do navegador, toque). Saída: OUT/nav_<modo>/0000.jpg + estado.json com o que estava apertado em cada quadro
const lib=require('./abrir.js');const fs=require('fs');const LG=process.env.LG||'pt';const OUT=process.env.OUT||__dirname+'/bruto';
// roteiro: [quadro inicial, quadro final, comando]. andar: W A S D; golpes: o (○) t (△) s (□) x (✕) d (esquiva)
const golpes=(de,ate,seq,passo)=>{const L=[];let i=0;for(let f=de;f<ate;f+=passo)L.push([f,f+3,seq[i++%seq.length]]);return L};
const CENA={
 pc:{w:2,fase:1,f:84,lista:[[2,16,'W'],[10,16,'D'],...golpes(18,48,'oot',9),[48,60,'W'],[50,53,'d'],...golpes(60,84,'ot',9)]},
 ctl:{w:7,fase:7,f:78,lista:[[2,16,'W'],...golpes(18,46,'ooto',9),[46,58,'W'],[48,51,'d'],...golpes(58,78,'oot',9)]},
 cel:{w:1,fase:3,f:110,lista:[[2,18,'W'],[12,18,'A'],...golpes(20,54,'oot',9),[54,66,'W'],[56,59,'d'],...golpes(68,110,'ooot',9)]}};
(async()=>{for(const modo of process.argv.slice(2)){const c=CENA[modo],cel=modo=='cel',dir=OUT+'/nav_'+modo+(LG=='pt'?'':'_'+LG);fs.mkdirSync(dir,{recursive:true});
 await lib(cel?'cel':'pc',{esp:1500,set:{res:cel?740:1280,cm:1,sh:1,ql:2,fx:1,gr:1,nb:0},init:`localStorage.setItem('arena_botn','0');localStorage.setItem('arena_tut','ok');localStorage.setItem('arena_lang','${LG}');`+(modo=='ctl'?`window.GPF={connected:true,mapping:'standard',axes:[0,0,0,0],buttons:Array.from({length:17},()=>({pressed:false,value:0}))};navigator.getGamepads=()=>[GPF];`:'')},async a=>{
  await a.begin(c.w,0,'pro',c.fase,20);
  await a.ev(`(()=>{for(const e of E)e.hp=0;for(let i=E.length-1;i>=0;i--){const e=E[i];E.splice(i,1);enRelE(e)}toast=()=>{};achFlag=()=>{};p.hp=PMX;CAMV=1;camApply();p.f=p.dir=Math.PI;CY=0;CP=.24;awShow=()=>{};document.querySelectorAll('#help,#tut').forEach(e=>e.remove());const st=document.createElement('style');st.textContent='#help,#tut,#awk{display:none!important}';document.head.appendChild(st);
   window.HORDA_=n=>{for(let i=0;i<n;i++){const e=spawn(['n','r','n','b'][i%4],1),an=p.f+(i/(n-1)-.5)*1.9,d=4.5+(i%3)*1.6;e.x=p.x+Math.sin(an)*d;e.z=p.z+Math.cos(an)*d;e.y=0;e.hp=e.mx=12}};
   window.PASSO_=()=>{sp=1e9;bsp=1e9;LT=20;p.inv=9;p.hp=Math.max(p.hp,PMX*.7);loopBody(last+16.7)};HORDA_(10);for(let i=0;i<20;i++)PASSO_();return 1})()`);
  const cdp=cel?await a.pg.context().newCDPSession(a.pg):null,T=+process.env.T||0,est=[];let ant=new Set();const TC={o:'bL',t:'bH',s:'bB',x:'bJ',d:'bD'};
  const pos=cel?JSON.parse(await a.ev(`JSON.stringify([...document.querySelectorAll('.pb')].map(b=>{const r=b.getBoundingClientRect();return[b.id,r.x+r.width/2,r.y+r.height/2,r.width]}))`)):[];if(cel)console.log(JSON.stringify(pos));
  const TEC={W:'KeyW',A:'KeyA',S:'KeyS',D:'KeyD',x:'Space',d:await a.ev('KB.dash')},BT={o:1,t:3,s:2,x:0,d:5};
  for(let f=0;f<c.f;f++){const on=new Set(c.lista.filter(l=>f>=l[0]&&f<l[1]).map(l=>l[2]));
   if(modo=='pc'){for(const k of on)if(!ant.has(k)){if(k=='o')await a.pg.mouse.down({button:'left'});else if(k=='t')await a.pg.mouse.down({button:'right'});else await a.pg.keyboard.down(TEC[k])}
    for(const k of ant)if(!on.has(k)){if(k=='o')await a.pg.mouse.up({button:'left'});else if(k=='t')await a.pg.mouse.up({button:'right'});else await a.pg.keyboard.up(TEC[k])}}
   else if(modo=='ctl')await a.ev(`(()=>{const o=${JSON.stringify([...on])};GPF.axes[0]=o.includes('D')?1:o.includes('A')?-1:0;GPF.axes[1]=o.includes('W')?-1:0;const B=${JSON.stringify(BT)};for(const k in B)GPF.buttons[B[k]]={pressed:o.includes(k),value:+o.includes(k)};return 1})()`);
   else{const pts=[],ix=120,iy=250;if(on.has('W')||on.has('A'))pts.push({x:ix+(on.has('A')?-26:0),y:iy-(on.has('W')?34:0),id:1});for(const k of on)if(TC[k]){const q=pos.find(q=>q[0]==TC[k]);if(q)pts.push({x:q[1],y:q[2],id:2})}
    const tinha=c.ult||[];const novo=pts.filter(q=>!tinha.some(w=>w.id==q.id)).map(q=>q.id==1?{...q,x:ix,y:iy}:q);
    if(novo.length)await cdp.send('Input.dispatchTouchEvent',{type:'touchStart',touchPoints:[...tinha.filter(w=>pts.some(q=>q.id==w.id)),...novo]});
    if(tinha.length&&tinha.some(w=>!pts.some(q=>q.id==w.id)))await cdp.send('Input.dispatchTouchEvent',{type:pts.length?'touchMove':'touchEnd',touchPoints:pts});else if(pts.length)await cdp.send('Input.dispatchTouchEvent',{type:'touchMove',touchPoints:pts});
    c.ult=pts}
   ant=on;est.push([...on]);
   await a.ev(`(()=>{R.render=()=>{};PASSO_();R.render=window.__R0;PASSO_();if(E.filter(e=>e.hp>0).length<4)HORDA_(6);return 1})()`);
   if(!T||f%Math.floor(c.f/T)==0)await a.pg.screenshot({path:dir+'/'+String(f).padStart(4,'0')+'.jpg',type:'jpeg',quality:92})}
  fs.writeFileSync(dir+'/estado.json',JSON.stringify({est,pos}));console.log(modo,'ok',c.f,await a.ev(`KBON+' '+LIN+' '+E.length+' '+p.x.toFixed(1)+','+p.z.toFixed(1)`))})}})();
