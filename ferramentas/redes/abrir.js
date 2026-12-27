// Abre o jogo no navegador sem janela, pela ponte de teste do tools/lab-fases.js (precisa de LAB_NM e NODE_PATH, ver LEIA-ME.md)
const fs=require('fs'),path=require('path');const RP=path.resolve(__dirname,'../..'),LF=RP+'/tools/lab-fases.js';
module.exports=async(modo,opt,fn)=>{let src=fs.readFileSync(LF,'utf8');src=src.slice(0,src.indexOf('(async()=>{const cls='));
const pc=modo=='pc';const set=Object.assign(pc?{v2:1,vm:1,cm:1,ql:2,res:720,nb:0,ol:1,fx:1,sh:1,gr:1,qa:0,lang:'pt'}:{v2:1,vm:1,cm:1,ql:1,res:320,nb:1,ol:1,fx:1,sh:0,gr:1,qa:0,lang:'pt'},opt.set||{});
src=src.replace("viewport:{width:640,height:400},hasTouch:true,isMobile:true",pc?"viewport:{width:1280,height:720},locale:'pt-BR'":"viewport:{width:740,height:360},deviceScaleFactor:2,hasTouch:true,isMobile:true,locale:'pt-BR'")
.replace("await pg.goto('http://lab.local",`pg.on('console',m=>{if(/error/.test(m.type()))errs.push(m.text().slice(0,200))});await pg.addInitScript(()=>{localStorage.setItem('arena_set',${JSON.stringify(JSON.stringify(set))});localStorage.setItem('arena_lang','pt');${opt.init||''}});await pg.goto('http://lab.local`);
if(opt.nolab)src=src.replace('index.html#lab','index.html');
const M={exports:{}};new Function('require','module','__dirname','process',src+'\nmodule.exports={open};')(require,M,path.dirname(LF),process);
const W=ms=>new Promise(r=>setTimeout(r,ms));const {b,pg,ev,errs}=await M.exports.open();
const a={pg,ev,errs,W,begin:async(w,dif,m,f,nv,pts=0)=>{await ev(`window.__STEP=1;LAB.begin(${w},${dif},'${m}',${f},${nv},${pts});window.__R0=R.render.bind(R);1`);
  await ev('window.__STEP=0;1');for(let z=0;z<60&&!(await ev("!!(VRMS.v&&VRMS.v.A&&EMD.ok&&(N2.ok||N2.lv))"));z++)await W(300);await W(opt.esp||2500);await ev('window.__STEP=1;R.render=()=>{};1')}};
try{await fn(a)}catch(e){console.log('FALHA',e.message.slice(0,600))}
console.log('erros',JSON.stringify([...new Set(errs)].slice(0,6)),await ev("localStorage.getItem('arena_errs')").catch(()=>''));await b.close()};
