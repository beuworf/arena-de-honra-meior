# Ícones 16x16 dos itens lendários, tirados dos modelos 3D de modelos/kit_lendarios.json (mesmo estilo da folha: pixels grandes e contorno escuro).
# Uso: python3 ferramentas/itens/icones_lendarios.py folha_atual.png folha_nova.png [previa.png]   (a folha fica embutida no CSS .ic do index.html)
import json,base64,struct,sys,math,numpy as np
from PIL import Image
d=base64.b64decode(json.load(open('modelos/kit_lendarios.json'))['b']);n=struct.unpack('<I',d[12:16])[0];J=json.loads(d[20:20+n]);B=d[28+n:]
def acc(i):
    a=J['accessors'][i];v=J['bufferViews'][a['bufferView']];dt={5126:np.float32,5121:np.uint8,5125:np.uint32,5123:np.uint16}[a['componentType']];k={'VEC3':3,'VEC4':4,'SCALAR':1}[a['type']]
    return np.frombuffer(B,dt,a['count']*k,v['byteOffset']+a.get('byteOffset',0)).reshape(-1,k)
G={m['name']:(acc(m['primitives'][0]['attributes']['POSITION']).astype(float),acc(m['primitives'][0]['attributes']['COLOR_0'])[:,:3]/255.,acc(m['primitives'][0]['indices']).reshape(-1,3)) for m in J['meshes']}
def rot(x,y,z):
    c,s=math.cos,math.sin;X=np.array([[1,0,0],[0,c(x),-s(x)],[0,s(x),c(x)]]);Y=np.array([[c(y),0,s(y)],[0,1,0],[-s(y),0,c(y)]]);Z=np.array([[c(z),-s(z),0],[s(z),c(z),0],[0,0,1]]);return Z@X@Y
def desenha(L,R,N=16,S=8,cor=(1,1,1),bri=1.15):
    """L = [(peça, matriz 3x3, deslocamento)], R = giro da câmera; devolve RGBA NxN"""
    T=[]
    for nome,M,o in L:
        P,C,I=G[nome];Q=(P@np.array(M).T+np.array(o))@R.T;T.append((Q[I],C[I].mean(1)))
    V=np.concatenate([q[0] for q in T]);C=np.concatenate([q[1] for q in T])*np.array(cor);a=V.reshape(-1,3).min(0);b=V.reshape(-1,3).max(0);W=N*S;k=(N-2.2)*S/max((b-a)[:2]);c=(a+b)/2
    V=(V-c)*k;V[:,:,0]+=W/2;V[:,:,1]=W/2-V[:,:,1];img=np.zeros((W,W,4));zb=np.full((W,W),-1e9);l=np.array([-.45,.75,.6]);l/=np.linalg.norm(l)
    for t,cc in zip(V,C):
        x0,y0=np.floor(t[:,:2].min(0)).astype(int);x1,y1=np.ceil(t[:,:2].max(0)).astype(int);x0,y0=max(x0,0),max(y0,0);x1,y1=min(x1,W-1),min(y1,W-1)
        if x1<x0 or y1<y0:continue
        A,Bq,Cq=t;den=(Bq[1]-Cq[1])*(A[0]-Cq[0])+(Cq[0]-Bq[0])*(A[1]-Cq[1])
        if abs(den)<1e-9:continue
        yy,xx=np.mgrid[y0:y1+1,x0:x1+1]+.5;u=((Bq[1]-Cq[1])*(xx-Cq[0])+(Cq[0]-Bq[0])*(yy-Cq[1]))/den;v=((Cq[1]-A[1])*(xx-Cq[0])+(A[0]-Cq[0])*(yy-Cq[1]))/den;w=1-u-v
        m=(u>=-.001)&(v>=-.001)&(w>=-.001)
        if not m.any():continue
        z=u*A[2]+v*Bq[2]+w*Cq[2];s=zb[y0:y1+1,x0:x1+1];m&=z>s;nn=np.cross((Bq-A)*[1,-1,1],(Cq-A)*[1,-1,1]);nn=nn/(np.linalg.norm(nn)+1e-9);nn=nn if nn[2]>0 else -nn
        g=.42+.75*max(0,nn@l);s[m]=z[m];q=img[y0:y1+1,x0:x1+1];q[m]=[*np.clip(cc*g*bri,0,1),1]
    p=img.reshape(N,S,N,S,4).transpose(0,2,1,3,4).reshape(N,N,S*S,4);al=p[...,3].mean(2);o=np.zeros((N,N,4))
    for y in range(N):
        for x in range(N):
            if al[y,x]>.36:
                h=p[y,x];h=h[h[:,3]>0][:,:3];o[y,x,:3]=np.median(h,0)*.6+h.max(0)*.4*(.9);o[y,x,3]=1
    o[...,:3]=np.round(np.clip((o[...,:3]-.5)*1.18+.5,0,1)*9)/9
    # contorno escuro por dentro da folha, como nos outros ícones
    f=o.copy()
    for y in range(N):
        for x in range(N):
            if o[y,x,3]==0 and any(0<=y+j<N and 0<=x+i<N and o[y+j,x+i,3] for i,j in((1,0),(-1,0),(0,1),(0,-1))):f[y,x]=[.13,.09,.17,1]
    return (f*255).astype(np.uint8)
I3=np.eye(3);E=lambda x=0,y=0,z=0:rot(x,y,z)
mir=np.diag([-1,1,1]);sc=lambda k:np.eye(3)*k
diag=E(1.2,0,2.36)   # objeto comprido (+z) em diagonal, ponta para cima à direita
f3=lambda nm:[(nm,E(0,0,0),(-.35,0,0)),(nm,E(0,.45,0),(0,0,.1)),(nm,E(0,-.45,0),(-.7,0,.1))]
# ordem = a mesma dos itens em itens.py (LEN)
def lista():
    c=[]
    a=lambda L,R,**k:c.append(desenha(L,R,**k))
    a([('espelho',I3,(0,0,0))],E(.1,-.25,-.1));a([('sino',I3,(0,0,0))],E(.15,.3,.12))
    a([('espada',np.diag([1.25,1,.8]),(.55,0,0)),('machado',sc(.001),(0,0,0))],diag,cor=(.55,.35,.95));v=desenha([('espada',np.diag([1.25,1,.8]),(-.55,.4,0)),('espada',sc(.001),(.9,0,2))],diag);m=v[...,3]>0;c[-1][m]=v[m];a([('espada',np.diag([1.15,1,.8]),(0,0,0))],diag)
    a([('machado',np.diag([.9,1,.75]),(0,0,0))],diag);a([('espada',np.diag([1.25,1,.8]),(0,0,0))],diag,cor=(1.2,.5,.14))
    a([('flecha',np.diag([2.4,2.4,1]),(x,0,z)) for x,z in((-.36,-.1),(0,.15),(.36,-.1))],E(1.45,0,2.5));a([('falcao',I3,(0,0,0)),('falcao_a',E(0,0,.75),(.08,.02,0)),('falcao_a',mir@E(0,0,.75),(-.08,.02,0))],E(.35,.45,.1))
    a([('lobo',I3,(0,0,0))]+[('lobo_p',E(r),(x,.85,z)) for x,z,r in((.17,.42,-.7),(-.17,.42,-.4),(.16,-.45,.7),(-.16,-.45,.4))],E(.12,.95,0));a([('garra',I3,(0,0,0))],E())
    a([('faca',np.diag([1.4,1,1])@E(0,r),(math.sin(r)*.5,0,math.cos(r)*.5)) for r in(-.7,0,.7)],E(1.4,0,-.3));a([('guilhotina',np.diag([1,1,1]),(0,0,0))],E(0,.2,0))
    a([('meteoro',I3,(0,0,0)),('caco',sc(2.2)@E(.0,2.4,0),(.75,.75,0))],E(.2,.2,0));a([('orbe',sc(1),(0,.36,0)),('orbe',sc(1),(-.36,-.24,0)),('orbe',sc(1),(.36,-.24,0))],E(.2,0,0),cor=(.7,.85,1.1))
    a([('sol',I3,(0,0,0))],E(1.35,0,.1));a([('asa',np.diag([1,1.5,1])@E(0,0,.75),(.1,0,0)),('asa',mir@np.diag([1,1.5,1])@E(0,0,.75),(-.1,0,0))],E())
    a([('palma',I3,(0,0,0))],E(0,.2,0));a([('conta',sc(1.25),(math.sin(k/8*6.283)*.5,math.cos(k/8*6.283)*.5,0)) for k in range(8)],E())
    a([('caveira',I3,(0,0,0))],E(.1,-.35,0));a([('mao',np.diag([1.15,1,1]),(0,0,0))],E(.1,.35,0))
    a([('tentaculo',np.diag([1.5,.7,1.5])@E(0,0,.25),(0,0,0))],E(.1,.3,-.3));a([('olho',np.diag([1.3,1.3,1]),(0,0,0))],E(0,0,0))
    a([('cristal',sc(1)@E(0,k,k*1.05),(-math.sin(k*1.05)*.4,math.cos(k*1.05)*.4,0)) for k in range(6)],E());a([('nuvem',np.diag([1,1.25,1]),(0,.2,0)),('caco',sc(1.5)@E(1.4,0,.3),(0,-.45,.5))],E(.1,0,0),bri=1.7)
    a([('besouro',np.diag([1.25,1.25,1]),(0,0,0)),('besouro_a',E(0,-.35,.35),(.1,.15,0)),('besouro_a',mir@E(0,-.35,.35),(-.1,.15,0))],E(1.0,.0,.0));a([('serra',I3,(0,0,0))],E(1.57,0,0),bri=.85)
    a([('granada',I3,(0,0,0))],E(.1,.5,.35));a([('mandibula',E(-.75),(0,0,0)),('mandibula',E(-.75)@np.diag([1,1,-1]),(0,0,0)),('mandibula_b',I3,(0,0,0))],E(.45,0,0))
    return c
if __name__=='__main__':
    L=lista();assert len(L)==28;B0=Image.open(sys.argv[1]).convert('RGBA').crop((0,0,104*16,16));o=Image.new('RGBA',((104+len(L))*16,16));o.paste(B0,(0,0))
    for i,q in enumerate(L):o.paste(Image.fromarray(q),((104+i)*16,0))
    o.save(sys.argv[2],optimize=True)
    if len(sys.argv)>3:
        p=Image.new('RGBA',(7*110,4*110),(52,44,38,255))
        for i,q in enumerate(L):t=Image.fromarray(q).resize((96,96),0);p.paste(t,(i%7*110+7,i//7*110+7),t)
        p.convert('RGB').save(sys.argv[3])
