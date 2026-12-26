// Laboratório de fases (balanceamento, etapa 1 — 15/12). Roda runs solo inteiras com o robô de tools/lab-bot.js e grava uma linha por run.
// Uso:  node tools/lab-fases.js <classes> <dificuldade 0|1|2> <perfil bom|estrategico|descuidado|noob|mediano|pro> <runs> [saida.jsonl]
//   ex.: node tools/lab-fases.js 0,3,7 1 bom 3 docs/bal11-runs.jsonl
// Precisa do playwright (require('playwright')). O jogo é servido direto da pasta do repositório (sem servidor);
// se LAB_NM apontar para uma node_modules com three@0.128, three-vrm e meshoptimizer, as bibliotecas da CDN saem dali (rede fechada).
// LAB_HTML = outro index.html (cópia fixa de uma versão); LAB_HU = JSON que troca parâmetros dos perfis noob/mediano/pro (tabela HU do lab-bot.js).
// Mexidas para testar valores sem tocar no jogo: LAB_SBS / LAB_SB / LAB_DIFK / LAB_DLT / LAB_PHK / LAB_SBM / LAB_EGR (EZG do jogo) / LAB_BCAP / LAB_LVK (JSON) viram window.ARENA_*; LAB_TAG marca as runs.
// O jogo roda acelerado: o laço é chamado direto (loopBody com passos de 50 ms) e a tela não desenha.
const fs=require('fs'),path=require('path'),{chromium}=require('playwright');
const ROOT=path.resolve(__dirname,'..'),NM=process.env.LAB_NM||'';
const [CLS='0',DIF='1',MODE='bom',RUNS='1',OUT='docs/bal11-runs.jsonl']=process.argv.slice(2);
const MAXF=+(process.env.LAB_MAXF||9),FASE0=+(process.env.LAB_FASE||1),MAXS=+(process.env.LAB_MAXS||900);   // fase final da run e limite de segundos por fase (preso = para)
const MIME={'.html':'text/html','.js':'text/javascript','.json':'application/json','.png':'image/png','.jpg':'image/jpeg','.glb':'model/gltf-binary','.gltf':'model/gltf+json','.vrm':'model/gltf-binary','.bin':'application/octet-stream','.webp':'image/webp','.ogg':'audio/ogg','.mp3':'audio/mpeg','.wav':'audio/wav','.css':'text/css','.svg':'image/svg+xml','.fbx':'application/octet-stream','.ktx2':'image/ktx2'};
// index.html com a ponte de teste: __X.ev roda código no escopo do jogo; __STEP desliga o laço do navegador
function page0(){let s=fs.readFileSync(process.env.LAB_HTML||path.join(ROOT,'index.html'),'utf8');const a="try{if('serviceWorker' in navigator&&location.protocol=='https:'",i=s.indexOf(a),j=s.indexOf('\n});',i);if(i<0||j<0)throw new Error('ponto da ponte não achado');
  s=s.slice(0,j)+"\nwindow.__X={ev:s=>eval(s)};"+s.slice(j);const b="function loop(n){requestAnimationFrame(loop);try{loopBody(n)}";if(!s.includes(b))throw new Error('loop não achado');
  return s.replace(b,"function loop(n){requestAnimationFrame(loop);if(window.__STEP){last=n;return}try{loopBody(n)}")}
const LIBS=[[/three\.min\.js/,'three/build/three.min.js'],[/GLTFLoader\.js/,'three/examples/js/loaders/GLTFLoader.js'],[/SkeletonUtils\.js/,'three/examples/js/utils/SkeletonUtils.js'],[/three-vrm/,'@pixiv/three-vrm/lib/three-vrm.min.js'],[/meshopt_simplifier\.js/,'meshoptimizer/meshopt_simplifier.js']];
async function open(){const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader']});const ctx=await b.newContext({viewport:{width:640,height:400},hasTouch:true,isMobile:true});const pg=await ctx.newPage();
  const html=page0(),errs=[];pg.on('pageerror',e=>errs.push(e.message.slice(0,200)));
  if(NM)for(const [r,f] of LIBS)await pg.route(r,q=>q.fulfill({path:path.join(NM,f)}));
  await pg.route('http://lab.local/**',q=>{const u=new URL(q.request().url());let f=decodeURIComponent(u.pathname);if(f=='/'||f=='/index.html')return q.fulfill({body:html,contentType:'text/html'});
    const fp=path.join(ROOT,f);if(!fp.startsWith(ROOT)||!fs.existsSync(fp))return q.fulfill({status:404,body:''});q.fulfill({path:fp,contentType:MIME[path.extname(fp).toLowerCase()]||'application/octet-stream'})});
  const env={};for(const k of['SBS','DIFK','DLT','PHK','SB','SBM','EGR','BCAP','LVK'])if(process.env['LAB_'+k])env['ARENA_'+k]=JSON.parse(process.env['LAB_'+k]);if(process.env.LAB_HU)env.LAB_HU=JSON.parse(process.env.LAB_HU);
  await pg.addInitScript(e=>{Object.assign(window,e);try{localStorage.setItem('arena_set',JSON.stringify({v2:1,vm:0,cm:1,sh:0,ql:1}));localStorage.setItem('arena_tut','1');localStorage.setItem('arena_botn','0')}catch(x){}},env);
  await pg.goto('http://lab.local/index.html#lab');await pg.waitForFunction(()=>window.__X,null,{timeout:60000});await pg.waitForTimeout(4000);
  const ev=s=>pg.evaluate(s=>__X.ev(s),s);await ev(fs.readFileSync(process.env.LAB_BOT||path.join(__dirname,'lab-bot.js'),'utf8'));return{b,pg,ev,errs}}
async function oneRun(w,dif,mode){const {b,pg,ev,errs}=await open();let s,stuck=0;const T0=Date.now();
  try{await ev(`if(!SLK_ON)console.warn('sem mira de toque');window.__STEP=1;LAB.begin(${w},${dif},'${mode}',${+(process.env.LAB_FASE||1)},${+(process.env.LAB_NV||1)},${+(process.env.LAB_PTS||0)});R.render=()=>{}`);await pg.waitForTimeout(500);
    for(let k=0;k<20000;k++){s=await ev('LAB.run(400)');if(process.env.LAB_TRACE)console.log(JSON.stringify({...s,ph:s.ph.length,inv:s.inv.length}));if(s.dead||s.LV>MAXF)break;if(s.ptr){await pg.waitForTimeout(1100);continue}
      if(s.tf>MAXS){stuck=1;break}}
  }catch(e){errs.push('LAB: '+e.message.slice(0,200))}
  const le=await ev("localStorage.getItem('arena_errs')").catch(()=>null),swv=await ev('SWV').catch(()=>'');await b.close();
  const ph=(s&&s.ph)||[];return{data:new Date().toISOString().slice(0,16),classe:w,swv,tag:process.env.LAB_TAG||undefined,inicio:FASE0>1?{fase:FASE0,nv:+(process.env.LAB_NV||1),pts:+(process.env.LAB_PTS||0)}:undefined,dif,perfil:mode,fase:s?Math.min(s.LV,MAXF+1):0,morreu:s?s.dead:null,preso:stuck,nv:s?s.nv:0,ult:s?{f:s.LV,s:s.tf,pp:s.pp,zs:s.zs,zm:s.zm}:undefined,seg:s?s.T:0,coracoes:s?s.cor:0,
    itens:s?s.inv:[],fases:ph,golpes:s&&s.dead?s.hits:[],travadas:s?s.nStk:undefined,fim:s&&stuck?{x:s.x,z:s.z,missao:s.mt,fb:s.fb,chefe:s.boss,vidaChefe:s.bh,inimigos:s.nE,portal:s.pgt,hp:s.hp}:undefined,avisos:s&&s.hc?{vistos:s.hc[0],reagiu:s.hc[1],esquivas:s.hc[2],perfeitas:s.hc[3]}:undefined,botErr:s?s.err:0,botMsg:s?s.em:'',erros:[...new Set(errs)].slice(0,5),erroLaco:le?JSON.parse(le).slice(0,3).map(x=>x.s?x.m+' @ '+x.s:x.m):[],real_s:Math.round((Date.now()-T0)/1000)}}
(async()=>{const cls=CLS.split(',').map(Number);for(const w of cls)for(let r=0;r<+RUNS;r++){const o=await oneRun(w,+DIF,MODE);fs.appendFileSync(path.resolve(ROOT,OUT),JSON.stringify(o)+'\n');
  console.log(`classe ${w} ${MODE} dif${DIF}: fase ${o.fase}${o.morreu?' (morreu)':''}${o.preso?' (preso)':''} nv ${o.nv} · ${o.seg}s de jogo · ${o.real_s}s reais`+(o.erros.length||o.erroLaco.length||o.botErr?' · ERROS '+JSON.stringify([o.erros,o.erroLaco,o.botMsg]):''))}})();
