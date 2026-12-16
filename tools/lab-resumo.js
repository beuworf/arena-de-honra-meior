// Resumo das runs do laboratório (docs/bal11-runs.jsonl): por classe e perfil, fase média, quantos chegam à fase 9,
// onde morrem, nível de chegada em cada fase e o que mais mata. Uso: node tools/lab-resumo.js [arquivo.jsonl] [filtro dif]
const fs=require('fs'),path=require('path');
const F=process.argv[2]||path.join(__dirname,'..','docs','bal11-runs.jsonl'),DIF=process.argv[3];
const NM=['Guardião','Disciplinado','Berserk','Arqueiro','Selvagem','Assassino','Mago','Paladino','Monge','Necromante','Corrompido','Xamã','Maquinista','Armadilheiro'];
const R=fs.readFileSync(F,'utf8').split('\n').filter(Boolean).map(l=>JSON.parse(l)).filter(r=>!r.inicio&&(DIF==null||r.dif==+DIF));
const G={};for(const r of R)(G[r.perfil+'|'+r.dif+'|'+r.classe]=G[r.perfil+'|'+r.dif+'|'+r.classe]||[]).push(r);
const avg=a=>a.length?a.reduce((x,y)=>x+y,0)/a.length:0,pad=(s,n)=>String(s).padEnd(n);
console.log(pad('perfil',12)+pad('dif',4)+pad('classe',13)+pad('runs',5)+pad('fase méd',9)+pad('chega 9',8)+pad('morre em (fase:n)',22)+'nível de chegada por fase');
const morte={},arr={};
for(const k of Object.keys(G).sort((a,b)=>{const A=a.split('|'),B=b.split('|');return A[0].localeCompare(B[0])||A[1]-B[1]||A[2]-B[2]})){
  const L=G[k],[pf,dif,w]=k.split('|'),fa=L.map(r=>r.fase),m={};
  for(const r of L){if(r.morreu){m[r.fase]=(m[r.fase]||0)+1;morte[r.fase]=(morte[r.fase]||0)+1}for(const f of r.fases)(arr[f.f+1]=arr[f.f+1]||[]).push(f.nvFim)}
  const ch={};for(const r of L)for(const f of r.fases)(ch[f.f+1]=ch[f.f+1]||[]).push(f.nvFim);
  console.log(pad(pf,12)+pad(dif,4)+pad(NM[w],13)+pad(L.length,5)+pad(avg(fa).toFixed(1),9)+pad(Math.round(100*L.filter(r=>r.fase>=9).length/L.length)+'%',8)+
    pad(Object.entries(m).map(([f,n])=>f+':'+n).join(' '),22)+Object.entries(ch).map(([f,a])=>f+'→'+Math.round(avg(a))).join(' '))}
console.log('\nMortes por fase (todas as runs):',Object.entries(morte).map(([f,n])=>'F'+f+':'+n).join('  '));
console.log('Nível médio ao chegar em cada fase:',Object.entries(arr).map(([f,a])=>'F'+f+':'+Math.round(avg(a))).join('  '));
const ki={};for(const r of R)if(r.morreu&&r.golpes&&r.golpes.length){const h=r.golpes[r.golpes.length-1],e=(h.e||'?').split('@')[0];ki[e]=(ki[e]||0)+1}
console.log('Quem deu o último golpe grande:',Object.entries(ki).sort((a,b)=>b[1]-a[1]).map(([e,n])=>e+':'+n).join('  '));
const er=R.filter(r=>(r.erros&&r.erros.length)||(r.erroLaco&&r.erroLaco.length)||r.botErr);if(er.length)console.log('\nRuns com erro:',er.length,JSON.stringify(er[0].erros||er[0].erroLaco).slice(0,300));
