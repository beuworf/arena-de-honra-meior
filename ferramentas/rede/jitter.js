// proxy WebSocket com rede ruim de celular: atraso variável (mantém a ordem, como TCP), travadas ocasionais e contagem de bytes
const {WebSocketServer,WebSocket}=require('ws');const http=require('http');const PORT=+process.argv[2]||8898;
const BASE=+(process.env.BASE||60),JIT=+(process.env.JIT||80),STALL=+(process.env.STALL||0.03),STALLMS=+(process.env.STALLMS||500);
let seed=7;const rnd=()=>{seed=(seed*16807)%2147483647;return seed/2147483647};
const st={up:0,down:0,n:0,c:0};const srv=http.createServer((q,r)=>{r.end(JSON.stringify(st))});const wss=new WebSocketServer({server:srv,handleProtocols:p=>[...p][0]});
wss.on('connection',(c)=>{st.c++;const u=new WebSocket('ws://127.0.0.1:8899/mqtt','mqtt');
 // atraso por pacote, sem passar na frente do anterior; a cada ~3 s uma travada de STALLMS (como 4G oscilando)
 const lane=(get,dir)=>{let last=0,nextStall=Date.now()+2000+rnd()*4000;const q=[];let tmr=null;
  const run=()=>{tmr=null;const now=Date.now();while(q.length&&q[0][0]<=now){const d=q.shift()[1];const dst=get();if(dst.readyState==1)dst.send(d,{binary:true})}if(q.length)tmr=setTimeout(run,Math.max(1,q[0][0]-now))};
  return d=>{const now=Date.now();let t=now+BASE+rnd()*JIT;if(STALL>0&&now>nextStall){t+=STALLMS;nextStall=now+STALLMS+1500+rnd()*3000}t=Math.max(t,last);last=t;st[dir]+=d.length;st.n++;q.push([t,d]);if(!tmr)tmr=setTimeout(run,Math.max(1,q[0][0]-now))}};
 const toU=lane(()=>u,'up'),toC=lane(()=>c,'down');const pend=[];u.on('open',()=>{for(const d of pend)toU(d);pend.length=0});
 c.on('message',(d)=>{if(u.readyState==1)toU(d);else pend.push(d)});u.on('message',d=>toC(d));c.on('close',()=>u.close());u.on('close',()=>c.close());u.on('error',()=>{});c.on('error',()=>{})});
srv.listen(PORT,'127.0.0.1',()=>console.log('jitter',PORT));
