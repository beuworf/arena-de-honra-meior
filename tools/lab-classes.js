// Ajuste das classes em rodadas (balanceamento, etapa 4 — 15/12).
// Cada rodada: todas as classes jogam N runs completas no Normal (diretas com o robô 'bom', de estratégia com o 'estrategico'),
// com a tabela SBS de teste (SBS0 do jogo × fator por classe). Depois, quem ficou abaixo da faixa ganha dano e leva menos dano;
// quem ficou acima perde um pouco. O estado fica em docs/bal11-tabelas.json (dá para parar e continuar).
// Uso: node tools/lab-classes.js <rodadas> [runs por classe] [classes]
//   LAB_FECHAR=1 fecha a próxima rodada sem jogar (usa as runs já gravadas com a marca dela).
//   LAB_ALVO (padrão 5.5) = fase média que o robô deve alcançar; LAB_FAIXA (padrão 1) = tolerância para não mexer.
// O robô joga pior que um jogador bom (o dono chegou ao castelo sem morrer com o Berserk), então o alvo do robô fica no meio da run.
const fs=require('fs'),path=require('path'),{spawn}=require('child_process');
const ROOT=path.resolve(__dirname,'..'),TAB=path.join(ROOT,'docs','bal11-tabelas.json'),RUNS=path.join(ROOT,'docs','bal11-runs.jsonl');
const NR=+(process.argv[2]||1),N=+(process.argv[3]||4),CLS=(process.argv[4]||'0,1,2,3,4,5,6,7,8,9,10,11,12,13').split(',').map(Number);
const ALVO=+(process.env.LAB_ALVO||5.5),FAIXA=+(process.env.LAB_FAIXA||1);
const ESTR=new Set([5,6,9,11,12,13]);   // classes de estratégia (robô estratégico), decisão do dono
const NM=['Guardião','Disciplinado','Berserk','Arqueiro','Selvagem','Assassino','Mago','Paladino','Monge','Necromante','Corrompido','Xamã','Maquinista','Armadilheiro'];
function sbs0(){const s=fs.readFileSync(path.join(ROOT,'index.html'),'utf8'),m=s.match(/const SBS0=(\[\[[^;]*?\]\]),SBS=/);if(!m)throw new Error('SBS0 não achado');return JSON.parse(m[1])}
function load(){try{return JSON.parse(fs.readFileSync(TAB,'utf8'))}catch(e){return{nota:'Valores em teste do balanceamento (rodada 11). k = [fator no dano causado, fator no dano recebido] por classe, por cima do SBS0 do jogo.',k:{},rodadas:[]}}}
function table(st){return sbs0().map((r,w)=>{const k=st.k[w]||[1,1],x=r.slice();x[0]=+(x[0]*k[0]).toFixed(3);x[1]=+(x[1]*k[1]).toFixed(3);return x})}
function run(cls,pf,tag,sbs){return new Promise(res=>{const c=spawn(process.execPath,[path.join(__dirname,'lab-fases.js'),cls.join(','),'1',pf,String(N),RUNS],{env:{...process.env,LAB_SBS:JSON.stringify(sbs),LAB_TAG:tag},stdio:['ignore','pipe','pipe']});
  c.stdout.on('data',d=>process.stdout.write(d));c.stderr.on('data',d=>process.stderr.write(d));c.on('close',res)})}
(async()=>{for(let r=0;r<NR;r++){const st=load(),n=st.rodadas.length+1,tag='cls'+n,sbs=table(st);console.log(`\n=== rodada ${n} (alvo ${ALVO}) ===`);
  // 3 filas em paralelo, classes intercaladas (as que vão longe demoram mais)
  const Q=[[],[],[]];CLS.forEach((w,i)=>Q[i%3].push(w));
  // LAB_FECHAR=1: não joga, só fecha a rodada com as runs que já existem com essa marca (rodada interrompida)
  if(!process.env.LAB_FECHAR)await Promise.all(Q.map(async q=>{for(const w of q)await run([w],ESTR.has(w)?'estrategico':'bom',tag,sbs)}));
  const R=fs.readFileSync(RUNS,'utf8').split('\n').filter(Boolean).map(l=>JSON.parse(l)).filter(x=>x.tag===tag),res={};
  for(const w of CLS){const L=R.filter(x=>x.classe===w);if(!L.length)continue;const fm=L.reduce((a,x)=>a+Math.min(10,x.fase),0)/L.length,ps=L.filter(x=>x.preso).length,k=st.k[w]||[1,1];
    // ganho suave (a fase alcançada é bimodal: morre num chefe-muro ou vai longe), por isso passo pequeno e várias rodadas
    const G=+(process.env.LAB_GANHO||.35);let f=1;if(fm<ALVO-FAIXA)f=Math.min(1.2,Math.pow(ALVO/Math.max(1,fm),G));else if(fm>ALVO+FAIXA)f=Math.max(.85,Math.pow(ALVO/fm,G));
    // preso (luta que não acaba) = falta dano: sobe o dano mesmo que a fase esteja boa
    if(ps>=L.length/2&&f<1.1)f=1.1;
    st.k[w]=[+(k[0]*f).toFixed(3),+(k[1]/Math.pow(f,.7)).toFixed(3)];res[w]={fase:+fm.toFixed(2),presos:ps,runs:L.length,k:k,novo:st.k[w]};
    console.log(`${NM[w].padEnd(13)} fase ${fm.toFixed(1)} presos ${ps} · k ${JSON.stringify(k)} → ${JSON.stringify(st.k[w])}`)}
  st.rodadas.push({n,tag,alvo:ALVO,data:new Date().toISOString().slice(0,16),res});fs.writeFileSync(TAB,JSON.stringify(st,null,1))}})();
