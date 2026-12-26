// Cronômetro dos chefes finais: cada classe joga a run inteira (fases 1 a 8, nível, loja, torretas e invocações normais) sem morrer
// e o tempo de luta com o chefe final de cada fase fica gravado. Luta que passa de MAX segundos é cortada (fica com a vida que restava).
// Uso: node tools/lab-chefes.js <classes> <perfis> <repetições> <saida.jsonl> [fase final] [dif]
//   LAB_BSK='[[1,1],[1,1.2],...]' testa outra tabela BSK (dano contra o chefe final por classe: [fases 1-4, 5+]) · LAB_NM = node_modules com o playwright · LAB_TAG marca as runs
const fs=require('fs'),path=require('path');const [,,C,PF,N,OUT,FF='8',DIF='1']=process.argv,LF=path.join(__dirname,'lab-fases.js');
let src=fs.readFileSync(LF,'utf8');src=src.slice(0,src.indexOf('(async()=>{const cls='));const M={exports:{}};new Function('require','module','__dirname','process',src+'\nmodule.exports={open};')(require,M,__dirname,process);
const MAX=420;
(async()=>{for(let r=0;r<+N;r++)for(const w of C.split(',').map(Number))for(const pf of PF.split(',')){const {b,pg,ev,errs}=await M.exports.open();const T0=Date.now();
  try{await ev(`window.__STEP=1;LAB.begin(${w},${DIF},'${pf}',1,1,0);R.render=()=>{};${process.env.LAB_BSK?`BSK.splice(0,99,...${process.env.LAB_BSK});`:''}
      window.__L=[];window.__c=null;const L=loopBody;loopBody=n=>{p.hp=Math.max(p.hp,PMX*.4);HRT.n=3;if(MS.on&&!MS.st&&LT>400)MS.st=1;L(n);
        if(__c&&__c.s==null&&LV!=__c.f){__c.s=+(t-__c.t0).toFixed(1);__L.push(__c)}if(FBS.ph==2){if(!__c||__c.f!=LV)__c={f:LV,k:FBS.k,t0:t,nv:XL.lv,it:XL.inv.length};const B=E.filter(e=>e.boss&&e.hp>0);if(B.length)__c.r=Math.max(...B.map(e=>e.hp/e.mx));
          if(t-__c.t0>${MAX}&&!__c.x){__c.x=1;__c.s=${MAX};__c.resta=+__c.r.toFixed(2);__L.push(__c)}if(__c.x)for(const e of B)e.hp=0}
        else if(__c&&FBS.ph==3&&__c.s==null){__c.s=+(t-__c.t0).toFixed(1);__L.push(__c)}};1`);await pg.waitForTimeout(400);
    let s;for(let k=0;k<4000;k++){s=await ev('LAB.run(400)');if(s.dead||s.LV>+FF)break;if(s.ptr){await pg.waitForTimeout(1000);continue}if(s.tf>1500)break}
    const L=await ev('__L');for(const o of L)fs.appendFileSync(OUT,JSON.stringify({w,pf,dif:+DIF,f:o.f,k:o.k,s:o.s,resta:o.resta,nv:o.nv,it:o.it,tag:process.env.LAB_TAG})+'\n');
    console.log(w,pf,L.map(o=>o.k+':'+Math.round(o.s)+(o.x?'!'+o.resta:'')).join(' '),'fim fase',s.LV,s.dead?'morreu':'',Math.round((Date.now()-T0)/1000)+'s reais',s.err||'',s.em||'');
  }catch(e){console.log('FALHA',w,e.message.slice(0,300))}if(errs.length)console.log('erros',w,JSON.stringify([...new Set(errs)].slice(0,3)));await b.close()}})();
