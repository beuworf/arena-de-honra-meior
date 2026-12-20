# Nicolau Andarilho, estilo "andarilho do gelo" (dez/2026): dá ao modelo um visual próprio sem mudar esqueleto, pesos, UV nem tamanho.
# 1) tira os chifres: os vértices do chifre viram uma membrana (Laplace) presa na borda onde ele encontra a ombreira (vira um pano escuro sob a ombreira)
# 2) repinta a textura: juba/barba carvão, ombreiras de ferro azulado sem as espirais, ouro -> aço frio, pano vermelho -> azul-ardósia, couro mais frio e escuro
# Uso: python3 -I estilo_gelo.py oto_andarilho.glb saida.glb [oto.json]   (só numpy e PIL; a entrada é o oto_andarilho.glb original, de chifres)
import sys,json,struct,base64,io,collections,colorsys
import numpy as np
from PIL import Image,ImageDraw
SRC,DST=sys.argv[1],sys.argv[2];JS=sys.argv[3] if len(sys.argv)>3 else None
# ---- leitura do glb
B=open(SRC,'rb').read();JL=struct.unpack('<I',B[12:16])[0];J=json.loads(B[20:20+JL]);BIN=B[20+JL+8:]
def acc(i):
  a=J['accessors'][i];bv=J['bufferViews'][a['bufferView']];o=bv.get('byteOffset',0)+a.get('byteOffset',0)
  dt={5126:np.float32,5123:np.uint16,5125:np.uint32,5121:np.uint8}[a['componentType']];n={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4}[a['type']]
  r=np.frombuffer(BIN,dt,a['count']*n,o);return r.reshape(a['count'],n) if n>1 else r
pr=J['meshes'][0]['primitives'][0];A=pr['attributes']
P=acc(A['POSITION']).astype(np.float64);UV=acc(A['TEXCOORD_0']).astype(np.float64)/65535;N0=acc(A['NORMAL']).copy();I=acc(pr['indices']).astype(np.int64).reshape(-1,3)
bvi=J['images'][0]['bufferView'];bv=J['bufferViews'][bvi];TEX=np.asarray(Image.open(io.BytesIO(BIN[bv.get('byteOffset',0):bv.get('byteOffset',0)+bv['byteLength']])).convert('RGB')).astype(np.float32)/255
S=TEX.shape[0];nT=len(I)
_,w=np.unique(np.round(P,4),axis=0,return_inverse=True);w=w.ravel();T=w[I];nW=w.max()+1;cP=P[I].mean(1)
# ---- mapa UV -> triângulo (com 6 px de borda) e posição 3D de cada texel
im=Image.new('RGB',(S,S),0);dr=ImageDraw.Draw(im)
for t,(a,b,c) in enumerate(I):
  k=t+1;col=(k&255,(k>>8)&255,(k>>16)&255);dr.polygon([tuple(UV[v]*S) for v in (a,b,c)],fill=col,outline=col)
Q=np.asarray(im).astype(np.int64);L=Q[...,0]+(Q[...,1]<<8)+(Q[...,2]<<16)
for _ in range(6):
  z=L==0
  for dy,dx in((0,1),(0,-1),(1,0),(-1,0)):
    s=np.roll(np.roll(L,dy,0),dx,1);m=z&(s>0)&(L==0);L[m]=s[m]
L=L-1;Li=np.maximum(L,0)
yy,xx=np.mgrid[0:S,0:S];u=(xx+.5)/S;v=(yy+.5)/S;Ta,Tb,Tc=UV[I[Li,0]],UV[I[Li,1]],UV[I[Li,2]]
v0=Tb-Ta;v1=Tc-Ta;v2=np.stack([u,v],-1)-Ta;d00=(v0*v0).sum(-1);d01=(v0*v1).sum(-1);d11=(v1*v1).sum(-1);d20=(v2*v0).sum(-1);d21=(v2*v1).sum(-1)
den=d00*d11-d01*d01;den=np.where(np.abs(den)<1e-14,1e-14,den);bb=(d11*d20-d01*d21)/den;cc=(d00*d21-d01*d20)/den
Wb=np.clip(np.stack([1-bb-cc,bb,cc],-1),0,1);Wb/=Wb.sum(-1,keepdims=True)+1e-9
X=Wb[...,0:1]*P[I[Li,0]]+Wb[...,1:2]*P[I[Li,1]]+Wb[...,2:3]*P[I[Li,2]]
# ---- cor média de cada triângulo (pelos texels; triângulo sem texel usa os vértices) e em Lab
f=L.ravel();ok=f>=0;cnt=np.bincount(f[ok],minlength=nT)
M=np.stack([np.bincount(f[ok],TEX.reshape(-1,3)[ok][:,c],minlength=nT) for c in range(3)],1)/np.maximum(cnt,1)[:,None];z=cnt==0
for k in range(3):q=UV[I[z,k]];M[z]+=TEX[np.clip((q[:,1]*(S-1)).astype(int),0,S-1),np.clip((q[:,0]*(S-1)).astype(int),0,S-1)]/3
def lab(c):
  c=np.where(c>.04045,((c+.055)/1.055)**2.4,c/12.92);Y=c@np.array([[.4124,.2126,.0193],[.3576,.7152,.1192],[.1805,.0722,.9505]]);Y/=np.array([.9505,1,1.089])
  q=np.where(Y>.008856,np.cbrt(Y),7.787*Y+16/116);return np.stack([116*q[:,1]-16,500*(q[:,0]-q[:,1]),200*(q[:,1]-q[:,2])],1)
F=lab(M)
def smp(q):return TEX[np.clip((q[:,1]*(S-1)).astype(int),0,S-1),np.clip((q[:,0]*(S-1)).astype(int),0,S-1)]
M4=(smp(UV[I[:,0]])+smp(UV[I[:,1]])+smp(UV[I[:,2]])+smp(UV[I].mean(1)))/4  # cor para achar os chifres (3 vértices + centro)
HS=np.array([colorsys.rgb_to_hsv(*c)[:2] for c in M4])
# ---- vizinhança dos triângulos pela malha soldada
E=collections.defaultdict(list)
for t,(a,b,c) in enumerate(T):
  for e in((a,b),(b,c),(c,a)):E[(min(e),max(e))].append(t)
NB=[[] for _ in range(nT)]
for Lq in E.values():
  for x in Lq:
    for y in Lq:
      if x!=y:NB[x].append(y)
def comps(mask):
  par={t:t for t in np.where(mask)[0]}
  def fd(x):
    while par[x]!=x:par[x]=par[par[x]];x=par[x]
    return x
  for t in par:
    for y in NB[t]:
      if y in par:par[fd(y)]=fd(t)
  g=collections.defaultdict(list)
  for t in par:g[fd(t)].append(t)
  return list(g.values())
def grow(seeds,thr,okm):
  m=np.zeros(nT,bool);st=list(seeds);m[st]=True
  while st:
    x=st.pop()
    for y in NB[x]:
      if not m[y] and okm[y] and np.linalg.norm(F[y]-F[x])<=thr:m[y]=True;st.append(y)
  return m
# ---- 1) chifres: triângulos azuis acima dos ombros (+ buracos pequenos) viram membrana presa na borda
blue=(HS[:,0]>.52)&(HS[:,0]<.70)&(HS[:,1]>.35);H=np.zeros(nT,bool)
for c in comps(blue):
  mq=cP[c].mean(0)
  if mq[1]>1.4 and abs(mq[0])>.45:H[c]=True
for c in comps(~H):
  if len(c)<400:H[c]=True
inH=np.zeros(nW,bool);inO=np.zeros(nW,bool);inH[np.unique(T[H])]=True;inO[np.unique(T[~H])]=True;it=inH&~inO
V=np.zeros((nW,3));cn=np.zeros(nW);np.add.at(V,w,P);np.add.at(cn,w,1);V/=cn[:,None]
nb=collections.defaultdict(set)
for t in np.where(H)[0]:
  a,b,c=T[t];nb[a]|={b,c};nb[b]|={a,c};nb[c]|={a,b}
iv=np.where(it)[0];rows=[];cols=[]
for k,x in enumerate(iv):
  for y in nb[x]:rows.append(k);cols.append(y)
rows=np.array(rows);cols=np.array(cols);deg=np.bincount(rows,minlength=len(iv))
for _ in range(4000):
  s=np.zeros((len(iv),3));np.add.at(s,rows,V[cols]);V[iv]=s/deg[:,None]
P2=V[w].astype(np.float32)
fn=np.cross(P2[I[:,1]]-P2[I[:,0]],P2[I[:,2]]-P2[I[:,0]]);VN=np.zeros((nW,3))
for k in range(3):np.add.at(VN,w[I[:,k]],fn)
VN/=np.linalg.norm(VN,axis=1,keepdims=True)+1e-12;sel=it[w];N2=N0.copy();N2[sel]=VN[w[sel]].astype(np.float32)
# ---- 2) regiões da textura: juba/barba (volumes 3D) e ombreiras (crescem das sementes até a borda escura)
y=cP[:,1];ax=np.abs(cP[:,0]);zc=cP[:,2]
pal=(F[:,0]>35)&(np.hypot(F[:,1],F[:,2])<14)
def ell(Pq,c,r):return (((Pq-np.array(c))/np.array(r))**2).sum(-1)<1
core=ell(cP,(0,1.92,-.22),(.24,.3,.26))|ell(cP,(0,1.66,-.36),(.2,.2,.16))|((ax<.24)&(zc>0)&(y>1.2))
plate=grow([11525,15146,11518,23411,49270,23419],20,pal&(y>1.45)&~core)  # sementes: placas da frente das ombreiras (oto_andarilho.glb original)
mP=plate[Li];mC=(core&pal)[Li]&~ell(X,(0,2.015,-.36),(.10,.06,.09));mH=H[Li]
Tn=TEX.copy();mx=Tn.max(-1);mn=Tn.min(-1);Vv=mx;Sv=(mx-mn)/(mx+1e-6);r,g,b=Tn[...,0],Tn[...,1],Tn[...,2];d=mx-mn+1e-6
Hh=np.where(mx==r,((g-b)/d)%6,np.where(mx==g,(b-r)/d+2,(r-g)/d+4))*60;lum=Tn@np.array([.299,.587,.114])
def grad(l,c0,c1,gm=1.0):
  l=np.clip(l,0,1)**gm;return np.array(c0)[None]/255*(1-l[...,None])+np.array(c1)[None]/255*l[...,None]
def mblur(img,m,k):
  def bl(a):
    c=np.cumsum(np.cumsum(np.pad(a.astype(np.float64),((k+1,k),(k+1,k))),0),1);return ((c[2*k+1:,2*k+1:]-c[:-2*k-1,2*k+1:]-c[2*k+1:,:-2*k-1]+c[:-2*k-1,:-2*k-1])/(2*k+1)**2).astype(np.float32)
  return bl(img*m)/(bl(m.astype(np.float32))+1e-4)
gold=(Hh>28)&(Hh<62)&(Sv>.45)&(Vv>.3)&~mH;red=((Hh<14)|(Hh>330))&(Sv>.42)&(Vv>.14)&~mH;brown=(Hh>=10)&(Hh<=45)&(Sv>.25)&(Vv<.72)&~gold&~red&~mH
m=mC;Tn[m]=grad((lum[m]-.45)/.5,(26,28,34),(124,132,144),1.2)                                   # juba, barba e juba das costas: carvão com pontas de geada
ld=lum*.18+mblur(lum,mP,8)*.82;m=mP;Tn[m]=grad((ld[m]-.25)/.65,(38,46,58),(132,148,168),.95)      # ombreiras: ferro azulado, espirais apagadas
m=gold;Tn[m]=grad(lum[m]*1.15,(24,28,34),(150,162,176),1.5)                                      # ouro da gola e dos pingentes -> aço frio
m=red;Tn[m]=grad(Vv[m]*1.5,(14,18,26),(70,92,116),1.0)                                           # pano vermelho -> azul-ardósia
m=brown;k=lum[m][:,None];Tn[m]=(Tn[m]*.35+k*.65)*np.array([.86,.84,.82])+np.array([0,.006,.014]) # couro frio e mais escuro
m=mH;Tn[m]=grad(mblur(lum,mH,5)[m]*1.2,(22,26,32),(70,78,90),1.0)                                # membrana onde ficava o chifre: pano escuro liso
bio=io.BytesIO();Image.fromarray((np.clip(Tn,0,1)*255).astype(np.uint8)).save(bio,'JPEG',quality=86,optimize=True);IMG=bio.getvalue()
# ---- grava: mesmas vistas do buffer, só posição, normal e imagem trocadas
views=[bytes(BIN[q.get('byteOffset',0):q.get('byteOffset',0)+q['byteLength']]) for q in J['bufferViews']]
for ai,arr in((A['POSITION'],P2),(A['NORMAL'],N2)):
  a=J['accessors'][ai];views[a['bufferView']]=np.ascontiguousarray(arr,np.float32).tobytes();a['max']=[float(q) for q in arr.max(0)];a['min']=[float(q) for q in arr.min(0)]
views[bvi]=IMG;out=b''
for k,vb in enumerate(views):
  while len(out)%4:out+=b'\0'
  J['bufferViews'][k]['byteOffset']=len(out);J['bufferViews'][k]['byteLength']=len(vb);out+=vb
while len(out)%4:out+=b'\0'
J['buffers'][0]['byteLength']=len(out);js=json.dumps(J,separators=(',',':')).encode()
while len(js)%4:js+=b' '
glb=b'glTF'+struct.pack('<II',2,12+8+len(js)+8+len(out))+struct.pack('<I',len(js))+b'JSON'+js+struct.pack('<I',len(out))+b'BIN\0'+out
open(DST,'wb').write(glb)
if JS:open(JS,'w').write(json.dumps({'b':base64.b64encode(glb).decode()},separators=(',',':')))
print('chifre',int(H.sum()),'tri; ombreira',int(plate.sum()),'; glb',len(glb),'bytes')
