// Exporta o "Stylized Skeleton" (FBX, esqueleto CC_Base) para modelos/esqueleto.json: malha simplificada (meshoptimizer) em espaço de mundo na pose de
// ligação, girada para olhar para +Z, com pesos por nome de osso e as juntas do esqueleto; o jogo encaixa no esqueleto dos inimigos (rigFit).
//   node esqueleto.js <porta da pasta servida com sk.fbx, three, FBXLoader, meshopt_simplifier.js> <pasta das texturas> <saída>
const {chromium}=require('playwright'),fs=require('fs'),path=require('path'),{execFileSync}=require('child_process');
(async()=>{const [port,texDir,out]=process.argv.slice(2);const b=await chromium.launch();const pg=await b.newPage();const er=[];pg.on('pageerror',e=>er.push(e.message));
await pg.goto('http://127.0.0.1:'+port+'/index.html');
const R=await pg.evaluate(async()=>{await MeshoptSimplifier.ready;const o=await new Promise((ok,no)=>new THREE.FBXLoader().load('sk.fbx',ok,undefined,no));o.updateMatrixWorld(true);let m=null;o.traverse(x=>{if(x.isSkinnedMesh&&!m)m=x});
 const sk=m.skeleton,J={};sk.bones.forEach((bn,i)=>{J[bn.name]=new THREE.Vector3().setFromMatrixPosition(new THREE.Matrix4().copy(sk.boneInverses[i]).invert())});
 const fw=new THREE.Vector3().subVectors(J.CC_Base_L_ToeBase,J.CC_Base_L_Foot);fw.y=0;fw.normalize();const rot=new THREE.Matrix4().makeRotationY(-Math.atan2(fw.x,fw.z)),M=new THREE.Matrix4().multiplyMatrices(rot,m.bindMatrix),nm=new THREE.Matrix3().getNormalMatrix(M);
 const G=m.geometry,P=G.attributes.position,U=G.attributes.uv,SI=G.attributes.skinIndex,SW=G.attributes.skinWeight,n=P.count,V=new THREE.Vector3();
 // junta vértices iguais (posição + uv) para simplificar
 const key=new Map(),remap=new Uint32Array(n),pos=[],uv=[],si=[],sw=[];for(let i=0;i<n;i++){V.fromBufferAttribute(P,i).applyMatrix4(M);const k=Math.round(V.x*1e3)+','+Math.round(V.y*1e3)+','+Math.round(V.z*1e3)+','+Math.round(U.getX(i)*4096)+','+Math.round(U.getY(i)*4096);
   let j=key.get(k);if(j===undefined){j=pos.length/3;key.set(k,j);pos.push(V.x,V.y,V.z);uv.push(U.getX(i),U.getY(i));for(let c=0;c<4;c++){si.push(SI.array[i*4+c]);sw.push(SW.array[i*4+c])}}remap[i]=j}
 const idx=G.index?Uint32Array.from(G.index.array,v=>remap[v]):remap.slice();
 const [sidx]=MeshoptSimplifier.simplify(idx,new Float32Array(pos),3,Math.floor(idx.length/3.6/3)*3,.012,[]);
 const used=new Map(),P2=[],N2=[],U2=[],I2=[],W2=[],X2=[];const acc=new Float32Array(pos.length);
 for(let t=0;t<sidx.length;t+=3){const a=sidx[t],b_=sidx[t+1],c=sidx[t+2];const A=new THREE.Vector3(pos[a*3],pos[a*3+1],pos[a*3+2]),B=new THREE.Vector3(pos[b_*3],pos[b_*3+1],pos[b_*3+2]),C=new THREE.Vector3(pos[c*3],pos[c*3+1],pos[c*3+2]);const f=new THREE.Vector3().subVectors(B,A).cross(new THREE.Vector3().subVectors(C,A));for(const v of[a,b_,c]){acc[v*3]+=f.x;acc[v*3+1]+=f.y;acc[v*3+2]+=f.z}}
 for(const v of sidx){let j=used.get(v);if(j===undefined){j=used.size;used.set(v,j);P2.push(Math.round(pos[v*3]*1e2),Math.round(pos[v*3+1]*1e2),Math.round(pos[v*3+2]*1e2));const nn=new THREE.Vector3(acc[v*3],acc[v*3+1],acc[v*3+2]).normalize();N2.push(Math.round(nn.x*127),Math.round(nn.y*127),Math.round(nn.z*127));
   U2.push(Math.round(uv[v*2]*65535),Math.round((1-uv[v*2+1])*65535));let ws=0;for(let c=0;c<4;c++)ws+=sw[v*4+c];for(let c=0;c<4;c++){I2.push(si[v*4+c]);W2.push(Math.round(sw[v*4+c]/(ws||1)*255))}}X2.push(j)}
 const enc=(T,a)=>{const u=new Uint8Array(new T(a).buffer);let s='';for(let i=0;i<u.length;i+=32768)s+=String.fromCharCode.apply(null,u.subarray(i,i+32768));return btoa(s)};
 const J2={};for(const k in J)J2[k]=J[k].clone().applyMatrix4(rot).toArray().map(v=>+(v/100).toFixed(4));
 return {J:J2,b:sk.bones.map(x=>x.name),p:enc(Int16Array,P2),n:enc(Int8Array,N2),u:enc(Uint16Array,U2),i:enc(Uint8Array,I2),w:enc(Uint8Array,W2),x:enc(Uint16Array,X2),nv:used.size,nt:X2.length/3,orig:n}});
// texturas reduzidas (512 px, JPEG) e brilho
const tex=v=>{const tmp=path.join(require('os').tmpdir(),'skt_'+v+'.jpg');execFileSync('python3',['-I','-c',`from PIL import Image;Image.open(${JSON.stringify(path.join(texDir,'T_Skeleton_Variant_1_'+v+'.png'))}).convert('RGB').resize((512,512),Image.LANCZOS).save(${JSON.stringify(tmp)},quality=82)`]);return 'data:image/jpeg;base64,'+fs.readFileSync(tmp).toString('base64')};
const D={J:R.J,b:R.b,p:R.p,n:R.n,u:R.u,i:R.i,w:R.w,x:R.x,s:.01,tex:['A_Albedo','B_Albedo','C_Albedo','D_Albedo'].map(tex),emi:tex('Emissive')};
fs.writeFileSync(out,JSON.stringify(D));console.log('vértices',R.orig,'→',R.nv,'triângulos',R.nt,'tamanho',Math.round(fs.statSync(out).size/1024),'KB','erros',er.slice(0,3));await b.close()})();
