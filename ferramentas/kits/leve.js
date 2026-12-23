// Deixa as peças mais pesadas dos kits mais leves para o celular: solda vértices na mesma posição com cor parecida,
// simplifica com o meshoptimizer (erro máx. 1% do tamanho da peça, a cor conta como atributo) e grava de volta
// com 3 vértices por triângulo (o jogo calcula normais facetadas). Rodar depois do pack.py:
//   node ferramentas/kits/leve.js <pasta node_modules com meshoptimizer>
const fs=require('fs'),path=require('path');const NM=process.argv[2]||'node_modules';const {MeshoptSimplifier:MS}=require(path.resolve(NM,'meshoptimizer/index.js'));
const O=path.resolve(__dirname,'../../modelos'),ERR=.01,TOL=40,MIN=.85;   // MIN: só troca se sobrar no máximo 85% dos triângulos
const ALVO={cemiterio:['jazigo','sarcofago','anjo','lapide_a','lapide_b','lapide_c','cova'],
  vila:['casa_a','casa_b','casa_c','ferraria','moinho_corpo','capela','celeiro','carroca_aberta','carroca_toldo','poco','feira_a','feira_b','feira_c','toras','lampiao','cerca','feno','barril','caixote','sacos'],
  montanhas:['morro_a','morro_b']};
// lê o GLB do kit: nós com posição, cor (bytes) e índices
function rd(b){const jl=b.readUInt32LE(12),J=JSON.parse(b.slice(20,20+jl).toString()),bo=20+jl+8;
  const A=i=>{const a=J.accessors[i],v=J.bufferViews[a.bufferView],n={SCALAR:1,VEC3:3,VEC4:4}[a.type],T={5121:Uint8Array,5123:Uint16Array,5125:Uint32Array,5126:Float32Array}[a.componentType];const o=bo+(v.byteOffset||0)+(a.byteOffset||0);return new T(b.buffer.slice(b.byteOffset+o,b.byteOffset+o+a.count*n*T.BYTES_PER_ELEMENT))};
  return J.nodes.map(nd=>{const pr=J.meshes[nd.mesh].primitives[0];return{n:nd.name,P:A(pr.attributes.POSITION),C:A(pr.attributes.COLOR_0),I:A(pr.indices)}})}
// grava o GLB no mesmo formato do pack.py
function wr(L){let bins=Buffer.alloc(0);const bvs=[],accs=[],meshes=[],nodes=[];const bv=(d,t)=>{const pad=(4-bins.length%4)%4;bins=Buffer.concat([bins,Buffer.alloc(pad),d]);bvs.push({buffer:0,byteOffset:bins.length-d.length,byteLength:d.length,target:t});return bvs.length-1};
  for(const g of L){const nv=g.P.length/3,mn=[1e9,1e9,1e9],mx=[-1e9,-1e9,-1e9];for(let v=0;v<nv;v++)for(let q=0;q<3;q++){mn[q]=Math.min(mn[q],g.P[v*3+q]);mx[q]=Math.max(mx[q],g.P[v*3+q])}
    const big=nv>65535,I=big?Uint32Array.from(g.I):Uint16Array.from(g.I),a0=accs.length;
    accs.push({bufferView:bv(Buffer.from(Float32Array.from(g.P).buffer),34962),componentType:5126,count:nv,type:'VEC3',min:mn,max:mx});
    accs.push({bufferView:bv(Buffer.from(Uint8Array.from(g.C).buffer),34962),componentType:5121,normalized:true,count:nv,type:'VEC4'});
    accs.push({bufferView:bv(Buffer.from(I.buffer),34963),componentType:big?5125:5123,count:I.length,type:'SCALAR'});
    meshes.push({name:g.n,primitives:[{attributes:{POSITION:a0,COLOR_0:a0+1},indices:a0+2,material:0}]});nodes.push({name:g.n,mesh:meshes.length-1})}
  bins=Buffer.concat([bins,Buffer.alloc((4-bins.length%4)%4)]);
  let j=Buffer.from(JSON.stringify({asset:{version:'2.0',generator:'Fall With Honor kit (pack.py + leve.js)'},scene:0,scenes:[{nodes:nodes.map((_,i)=>i)}],nodes,meshes,materials:[{name:'Cor',pbrMetallicRoughness:{metallicFactor:0,roughnessFactor:1}}],accessors:accs,bufferViews:bvs,buffers:[{byteLength:bins.length}]}));
  j=Buffer.concat([j,Buffer.alloc((4-j.length%4)%4,' ')]);const h=Buffer.alloc(20);h.write('glTF',0);h.writeUInt32LE(2,4);h.writeUInt32LE(12+8+j.length+8+bins.length,8);h.writeUInt32LE(j.length,12);h.write('JSON',16);
  const h2=Buffer.alloc(8);h2.writeUInt32LE(bins.length,0);h2.write('BIN\0',4);return Buffer.concat([h,j,h2,bins])}
// solda por posição juntando cores próximas (média) e simplifica; devolve null se não valer a pena
function leve(g){const m=new Map(),np=[],nc=[],cnt=[],rm=new Uint32Array(g.P.length/3);
  for(let v=0;v<rm.length;v++){const k=Math.round(g.P[v*3]*1e4)+','+Math.round(g.P[v*3+1]*1e4)+','+Math.round(g.P[v*3+2]*1e4);let L=m.get(k),hit=-1;if(!L)m.set(k,L=[]);
    for(const j of L){let d=0;for(let q=0;q<3;q++)d+=Math.abs(nc[j*3+q]/cnt[j]-g.C[v*4+q]);if(d<=TOL){hit=j;break}}
    if(hit<0){hit=cnt.length;L.push(hit);np.push(g.P[v*3],g.P[v*3+1],g.P[v*3+2]);nc.push(0,0,0);cnt.push(0)}for(let q=0;q<3;q++)nc[hit*3+q]+=g.C[v*4+q];cnt[hit]++;rm[v]=hit}
  const P=new Float32Array(np),C=new Float32Array(cnt.length*3);for(let j=0;j<cnt.length;j++)for(let q=0;q<3;q++)C[j*3+q]=nc[j*3+q]/cnt[j]/255;
  const I=Uint32Array.from(g.I,i=>rm[i]),[ix]=MS.simplifyWithAttributes(I,P,3,C,3,[1,1,1],null,Math.floor(I.length*.3/3)*3,ERR,[]);
  if(ix.length>g.I.length*MIN)return null;const n=ix.length,oP=new Float32Array(n*3),oC=new Uint8Array(n*4),oI=new Uint32Array(n);
  for(let k=0;k<n;k++){const v=ix[k];for(let q=0;q<3;q++){oP[k*3+q]=P[v*3+q];oC[k*4+q]=Math.round(C[v*3+q]*255)}oC[k*4+3]=255;oI[k]=k}return{n:g.n,P:oP,C:oC,I:oI}}
(async()=>{await MS.ready;MS.useExperimentalFeatures=true;
  for(const k in ALVO){const f=path.join(O,'kit_'+k+'.json'),b=Buffer.from(JSON.parse(fs.readFileSync(f,'utf8')).b,'base64'),L=rd(b);let t0=0,t1=0;
    const R=L.map(g=>{const a=g.I.length/3;t0+=a;const r=ALVO[k].includes(g.n)?leve(g):null;t1+=r?r.I.length/3:a;if(r)console.log(' ',k,g.n,a,'->',r.I.length/3);return r||g});
    const o=wr(R);fs.writeFileSync(f,JSON.stringify({b:o.toString('base64')}));console.log(k,t0,'->',t1,'tri',Math.round(o.length/1024),'KB glb')}})();
