// Confere o pacote: lê cada modelo compactado com o leitor do jogo e compara com o original. Uso: node ferramentas/comprimir/conferir.js <pasta com o zip aberto>
const fs=require('fs'),path=require('path'),R=path.join(__dirname,'../..'),Z=process.argv[2];
const h=fs.readFileSync(path.join(R,'index.html'),'utf8'),a=h.indexOf('function fhInt('),b=h.indexOf('return G.buffer}',a)+16;
const fhUnz=new Function('atob','btoa',h.slice(a,b)+';return fhUnz')(s=>Buffer.from(s,'base64').toString('latin1'),s=>Buffer.from(s,'latin1').toString('base64'));
const NC={SCALAR:1,VEC2:2,VEC3:3,VEC4:4,MAT4:16},CT={5120:[1,'getInt8'],5121:[1,'getUint8'],5122:[2,'getInt16'],5123:[2,'getUint16'],5125:[4,'getUint32'],5126:[4,'getFloat32']};
const ler=g=>{const D=new DataView(g.buffer,g.byteOffset,g.byteLength),n=D.getUint32(12,true);return{j:JSON.parse(Buffer.from(g.subarray(20,20+n)).toString()),b:g.subarray(28+n)}};
const erro={};let ruim=0,max={};
function glb(nm,A,B){A=ler(A);B=ler(B);if(JSON.stringify(A.j)!=JSON.stringify(B.j)){ruim++;console.log(nm,'JSON diferente')}const pa={};
  for(const m of A.j.meshes||[])for(const p of m.primitives){for(const k in p.attributes)pa[p.attributes[k]]=k.split('_')[0];if(p.indices!=null)pa[p.indices]='INDICE';for(const t of p.targets||[])for(const k in t)pa[t[k]]='M_'+k}
  for(const m of A.j.animations||[])for(const c of m.channels){pa[m.samplers[c.sampler].input]='TEMPO';pa[m.samplers[c.sampler].output]='A_'+c.target.path}
  (A.j.accessors||[]).forEach((c,i)=>{if(c.bufferView==null)return;const v=A.j.bufferViews[c.bufferView],n=NC[c.type],[z,f]=CT[c.componentType],st=v.byteStride||n*z,o=(v.byteOffset||0)+(c.byteOffset||0),X=new DataView(A.b.buffer,A.b.byteOffset+o),Y=new DataView(B.b.buffer,B.b.byteOffset+o),r=pa[i]||'outro';let e=0,mn=1e9,mx=-1e9;
    for(let k=0;k<c.count;k++)for(let q=0;q<n;q++){const x=X[f](k*st+q*z,true),y=Y[f](k*st+q*z,true);if(!(Math.abs(x-y)>=0)){e=1e9;continue}e=Math.max(e,Math.abs(x-y));mn=Math.min(mn,x);mx=Math.max(mx,x)}
    const rel=/POSITION|translation|scale/.test(r)?e/Math.max(1e-9,mx-mn):e;max[r]=Math.max(max[r]||0,rel);const lim={POSITION:1e-4,M_POSITION:1e-4,A_translation:1e-4,A_scale:1e-4,NORMAL:.0041,TANGENT:.0041,TEXCOORD:.00013,WEIGHTS:.0081,A_rotation:4e-5,TEMPO:6e-5}[r]||0;if(rel>lim){ruim++;console.log(nm,'acessor',i,r,'erro',rel,'limite',lim)}});
  for(const im of A.j.images||[]){if(im.bufferView==null)continue;const v=A.j.bufferViews[im.bufferView],o=v.byteOffset||0;if(Buffer.compare(A.b.subarray(o,o+v.byteLength),B.b.subarray(o,o+v.byteLength))){ruim++;console.log(nm,'imagem diferente')}}}
let n=0,ms=0;for(const f of fs.readdirSync(R+'/modelos').filter(f=>f.endsWith('.json'))){const J=JSON.parse(fs.readFileSync(R+'/modelos/'+f,'utf8')),p=Z+'/modelos/'+f.replace('.json','.glb');if(!fs.existsSync(p)){ruim++;console.log('falta',p);continue}
  const u=fs.readFileSync(p),t0=performance.now(),r=fhUnz(u.buffer.slice(u.byteOffset,u.byteOffset+u.length)),t=performance.now()-t0;ms+=t;n++;if(t>60)console.log(f,'leitura',t.toFixed(0),'ms');
  if(Object.keys(J).join()=='b')glb(f,Buffer.from(J.b,'base64'),Buffer.from(r));else{if(typeof J.b=='string'&&J.b.startsWith('Z2xURg')){glb(f,Buffer.from(J.b,'base64'),Buffer.from(r.b,'base64'));J.b=r.b=0}if(JSON.stringify(J)!=JSON.stringify(r)){ruim++;console.log(f,'JSON diferente')}}}
console.log(n,'modelos,',ruim,'problemas, leitura de todos',ms.toFixed(0),'ms; maior erro por tipo',max);process.exit(ruim?1:0);
