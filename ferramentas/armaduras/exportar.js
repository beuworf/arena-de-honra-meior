// Exporta armaduras do "Modular Warrior" (Imphenzia) para o jogo: um arquivo por conjunto (modelos/arm_<conjunto>.json) e modelos/arm_base.json
// com as juntas do esqueleto do pacote, a grossura do corpo padrão por osso e a textura de paleta. Roda no navegador (Playwright) com three r128:
//   node exportar.js <pasta servida com ModularWarior1.gltf + three.min.js + GLTFLoader.js> <porta>
// Posições já em espaço de mundo na pose de ligação, giradas para o personagem olhar para +Z (como o herói do jogo).
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const SETS=['B.001','B.003','DS.002','DS.004','G.002','G.005','I.002','I.004','M.001','M.005'],SLOTS=['Headgear','Shoulder','Chestplate','Gauntlets','Belt','Legguards','Boots'];
const OUT=path.join(__dirname,'..','..','modelos');
(async()=>{const port=process.argv[2]||8791,dir=process.argv[3];const b=await chromium.launch();const pg=await b.newPage();const er=[];pg.on('pageerror',e=>er.push(e.message));
await pg.goto('http://127.0.0.1:'+port+'/index.html');
const R=await pg.evaluate(async([SETS,SLOTS])=>{const g=await new Promise((ok,no)=>new THREE.GLTFLoader().load('ModularWarior1.gltf',ok,undefined,no));const sc=g.scene;sc.updateMatrixWorld(true);
 const meshes=[];sc.traverse(o=>{if(o.isSkinnedMesh)meshes.push(o)});const sk=meshes[0].skeleton;
 // juntas (pose de ligação) por nome de osso
 const J={};sk.bones.forEach((bn,i)=>{const m=new THREE.Matrix4().copy(sk.boneInverses[i]).invert(),p=new THREE.Vector3().setFromMatrixPosition(m);J[bn.name]=p});
 // frente do personagem: do pé para a ponta do pé
 const fw=new THREE.Vector3().subVectors(J['DEF-toeL'],J['DEF-footL']);fw.y=0;fw.normalize();const ang=Math.atan2(fw.x,fw.z),rot=new THREE.Matrix4().makeRotationY(-ang);
 const nm=s=>s.replace(/[._]/g,'');const GC=(a,i,c)=>{let v=a.array[i*a.itemSize+c];if(a.normalized){const A=a.array;v/=A instanceof Uint8Array?255:A instanceof Uint16Array?65535:1}return v};const V=new THREE.Vector3(),N=new THREE.Vector3(),nmat=new THREE.Matrix3();
 const J2={};for(const k in J)J2[k]=J[k].clone().applyMatrix4(rot).toArray().map(v=>+v.toFixed(4));
 // corpo padrão (Default_Male_*_Medium): pontos por osso dominante, para medir a grossura
 const body={};for(const m of meshes){if(!/DefaultMale(Arms|Feet|Head|Legs|Torso)Medium/.test(nm(m.name)))continue;const P=m.geometry.attributes.position,SI=m.geometry.attributes.skinIndex,SW=m.geometry.attributes.skinWeight,BM=m.bindMatrix;
   for(let i=0;i<P.count;i++){let bi=0,bw=-1;for(let c=0;c<4;c++){const w=GC(SW,i,c);if(w>bw){bw=w;bi=GC(SI,i,c)}}V.fromBufferAttribute(P,i).applyMatrix4(BM).applyMatrix4(rot);const bn=m.skeleton.bones[bi].name;(body[bn]=body[bn]||[]).push(+V.x.toFixed(3),+V.y.toFixed(3),+V.z.toFixed(3))}}
 const enc=(T,a)=>{const u=new Uint8Array(new T(a).buffer);let s='';for(let i=0;i<u.length;i+=32768)s+=String.fromCharCode.apply(null,u.subarray(i,i+32768));return btoa(s)};
 const sets={};for(const S of SETS){const parts=[];for(const sl of SLOTS){const m=meshes.find(x=>nm(x.name)==nm(sl+'.'+S));if(!m)continue;const G=m.geometry,P=G.attributes.position,NA=G.attributes.normal,UV=G.attributes.uv,SI=G.attributes.skinIndex,SW=G.attributes.skinWeight;
   const BM=new THREE.Matrix4().multiplyMatrices(rot,m.bindMatrix);nmat.getNormalMatrix(BM);const pos=[],nor=[],uv=[],si=[],sw=[],bones=[],bmap={};
   for(let i=0;i<P.count;i++){V.fromBufferAttribute(P,i).applyMatrix4(BM);pos.push(Math.round(V.x*1e4),Math.round(V.y*1e4),Math.round(V.z*1e4));N.fromBufferAttribute(NA,i).applyMatrix3(nmat).normalize();nor.push(Math.round(N.x*127),Math.round(N.y*127),Math.round(N.z*127));
     uv.push(Math.round(UV.getX(i)*65535),Math.round(UV.getY(i)*65535));for(let c=0;c<4;c++){const w=GC(SW,i,c),bn=m.skeleton.bones[GC(SI,i,c)].name;let k=bmap[bn];if(k===undefined){k=bmap[bn]=bones.length;bones.push(bn)}si.push(w>0?k:0);sw.push(Math.round(w*255))}}
   const ix=G.index?Array.from(G.index.array):[...Array(P.count).keys()];
   parts.push({s:sl,b:bones,p:enc(Int16Array,pos),n:enc(Int8Array,nor),u:enc(Uint16Array,uv),i:enc(Uint8Array,si),w:enc(Uint8Array,sw),x:enc(P.count>65535?Uint32Array:Uint16Array,ix),x32:P.count>65535?1:0})}
   sets[S]=parts}
 return {J:J2,body,sets}},[SETS,SLOTS]);
const img=f=>'data:image/png;base64,'+fs.readFileSync(path.join(dir,f)).toString('base64');
fs.writeFileSync(path.join(OUT,'arm_base.json'),JSON.stringify({J:R.J,body:R.body,tex:img('ImphenziaPixPal_BaseColor.png'),emi:img('ImphenziaPixPal_Emission.png')}));
for(const S in R.sets)fs.writeFileSync(path.join(OUT,'arm_'+S.replace('.','')+'.json'),JSON.stringify({p:R.sets[S]}));
console.log('ok',Object.keys(R.sets).length,'conjuntos; erros',er.slice(0,3));await b.close()})();
