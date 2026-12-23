// Curva de vitória por fase (20/12): para cada perfil × dificuldade × classe, quantas das runs que jogaram a fase k passaram dela
// (run que parou no limite LAB_MAXF não conta como tentativa da fase seguinte).
// Uso: node tools/lab-curva.js <runs.jsonl> [mais.jsonl ...]   (LAB_ATE=5 muda até que fase mostra; LAB_CLS=0,10 filtra classes)
const fs=require('fs');
const NM=['Guardião','Disciplinado','Berserk','Arqueiro','Selvagem','Assassino','Mago','Paladino','Monge','Necromante','Corrompido','Xamã','Maquinista','Armadilheiro'],DF=['Fácil','Normal','Difícil'];
const ATE=+(process.env.LAB_ATE||5),CL=process.env.LAB_CLS?process.env.LAB_CLS.split(',').map(Number):null;
const R=process.argv.slice(2).flatMap(f=>fs.readFileSync(f,'utf8').split('\n').filter(Boolean).map(l=>JSON.parse(l))).filter(r=>!r.inicio&&(!CL||CL.includes(r.classe)));
const ORD=['noob','descuidado','mediano','bom','pro','estrategico'],G={};
for(const r of R){const k=[r.perfil,r.dif,r.classe].join('|');(G[k]=G[k]||[]).push(r)}
// linha da tabela: runs, fase média e "passou/chegou" em cada fase
function row(L){const fm=L.reduce((a,r)=>a+r.fase,0)/L.length,c=[];for(let f=1;f<=ATE;f++){const a=L.filter(r=>r.fase>f||r.fase==f&&(r.morreu||r.preso)).length,b=L.filter(r=>r.fase>f).length;c.push(a?`${Math.round(100*b/a)}% (${b}/${a})`:'-')}
  const av=L.filter(r=>r.avisos),v=av.reduce((a,r)=>a+r.avisos.vistos,0),o=av.reduce((a,r)=>a+r.avisos.reagiu,0),eq=av.reduce((a,r)=>a+r.avisos.esquivas,0),pf=av.reduce((a,r)=>a+r.avisos.perfeitas,0),mn=av.reduce((a,r)=>a+r.seg,0)/60;
  return `| ${L.length} | ${fm.toFixed(2)} | ${c.join(' | ')} | ${av.length?Math.round(100*o/Math.max(1,v))+'% · '+(eq/Math.max(1,mn)).toFixed(1)+'/min · '+pf:''} |`}
const hd='| perfil | dif | classe | runs | fase média | '+Array.from({length:ATE},(_,i)=>'passa F'+(i+1)).join(' | ')+' | avisos reagidos · esquivas · perfeitas |';
console.log(hd);console.log(hd.replace(/[^|]+/g,'---'));
const ks=Object.keys(G).sort((a,b)=>{const A=a.split('|'),B=b.split('|');return A[1]-B[1]||ORD.indexOf(A[0])-ORD.indexOf(B[0])||A[2]-B[2]});
for(const k of ks){const [pf,d,w]=k.split('|');console.log(`| ${pf} | ${DF[d]} | ${NM[w]} `+row(G[k]))}
console.log('\nTodas as classes juntas:');console.log(hd.replace('| classe ',''));console.log(hd.replace('| classe ','').replace(/[^|]+/g,'---'));
const T={};for(const r of R){const k=r.perfil+'|'+r.dif;(T[k]=T[k]||[]).push(r)}
for(const k of Object.keys(T).sort((a,b)=>{const A=a.split('|'),B=b.split('|');return A[1]-B[1]||ORD.indexOf(A[0])-ORD.indexOf(B[0])})){const [pf,d]=k.split('|');console.log(`| ${pf} | ${DF[d]} `+row(T[k]))}
const pr=R.filter(r=>r.preso).length,er=R.filter(r=>(r.erros&&r.erros.length)||(r.erroLaco&&r.erroLaco.length)||r.botErr).length;console.log(`\n${R.length} runs · presas: ${pr} · com erro: ${er} · versões: ${[...new Set(R.map(r=>r.swv||'?'))].join(',')}`);
