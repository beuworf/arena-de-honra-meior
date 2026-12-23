# Golpes dos animais: Caçador Selvagem (boi, burro e lobo), lobo do Xamã, cão e demônio do Necromante. Uso: blender -b --factory-startup -P bichos.py  -> modelos/ani_golpes.json
# Parte da pose parada (ou do galope) de cada modelo e gira tronco, pescoço, cabeça, rabo e patas; as patas seguem o chão (IK).
# Eixos: x = lado esquerdo do animal, y = cima, z = frente. Medidas em "alturas" (H = altura do quadril), ângulos em graus.
import sys, os, json, math, base64, struct; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from anima import curva, rot, REPO
from mathutils import Vector as V, Quaternion as Q
FPS=30; Z3=(0,0,0)
# br = giro do corpo (lado, nariz para baixo, tombo) em volta de pv (-1 anca, 0 meio, 1 ombros); sp = coluna; nk = pescoço; hd = cabeça; tl = rabo; or = orelhas
# f1/f2 = patas da frente (esquerda/direita), h1/h2 = de trás: deslocamento do casco; sf/sh = 1: as patas vão junto com o corpo (no ar); pf/ph = ponta do casco
PAD=dict(b=Z3,br=Z3,pv=0,sp=(0,0),nk=Z3,hd=Z3,tl=(0,0),ore=0,f1=Z3,f2=Z3,h1=Z3,h2=Z3,sf=0,sh=0,pf1=0,pf2=0,ph1=0,ph2=0,gir=0)
POSB=['Body','Back','FrontShoulder.L','FrontShoulder.R','BackShoulder.L','BackShoulder.R','IKFrontLeg.L','IKFrontLeg.R','IKBackLeg.L','IKBackLeg.R']
class Bicho:
    def __init__(s,n):
        b=base64.b64decode(json.load(open(os.path.join(REPO,'modelos','ani_'+n+'.json')))['b']); l=struct.unpack('<I',b[12:16])[0]; s.g=json.loads(b[20:20+l]); s.bin=b[28+l:]; s.N=s.g['nodes']
        par={c:i for i,x in enumerate(s.N) for c in x.get('children',[])}; J=s.g['skins'][0]['joints']; s.par={s.N[j]['name']:(s.N[par[j]]['name'] if par[j] in J else None) for j in J}
        s.ord=[]
        def poe(b):
            if b in s.ord: return
            if s.par[b]: poe(s.par[b])
            s.ord.append(b)
        for b in s.par: poe(b)
        s.idle=s.quadro('Idle',0); s.H=s.idle[1]['Back'].y
    def acc(s,i):
        a=s.g['accessors'][i]; v=s.g['bufferViews'][a['bufferView']]; k={'SCALAR':1,'VEC3':3,'VEC4':4}[a['type']]; o=v.get('byteOffset',0)+a.get('byteOffset',0); d=struct.unpack_from('<%df'%(k*a['count']),s.bin,o); return [d[i*k:i*k+k] for i in range(a['count'])]
    def quadro(s,clip,t):
        A=next(a for a in s.g['animations'] if a['name']==clip); L={x['name']:[V(x.get('translation',(0,0,0))),V(x.get('rotation',(0,0,0,1)))] for x in s.N if x['name'] in s.par}
        for c in A['channels']:
            k=c['target']['path']; n=s.N[c['target']['node']]['name']
            if k=='scale' or n not in L: continue
            sm=A['samplers'][c['sampler']]; T=[x[0] for x in s.acc(sm['input'])]; v=s.acc(sm['output']); i=max(0,min(len(T)-2,sum(1 for x in T if x<=t)-1)) if len(T)>1 else 0; a=V(v[i])
            if len(T)>1:
                b=V(v[i+1]); u=max(0,min(1,(t-T[i])/(T[i+1]-T[i]))); b=-b if k=='rotation' and a.dot(b)<0 else b; a=a.lerp(b,u)
            L[n][0 if k=='translation' else 1]=a
        G,X={},{}
        for b in s.ord:
            t_,r=L[b]; r=Q((r[3],r[0],r[1],r[2])).normalized(); p=s.par[b]
            G[b],X[b]=(G[p]@r,X[p]+G[p]@t_) if p else (r,t_.copy())
        return G,X
    def pose(s,base,c,ik=True):
        G0,X0=base; H=s.H; D,G,X={},{},{}; piv=X0['Back'].lerp(X0['FrontUpperLeg.L'],(c['pv']+1)/2); piv=V((0,piv.y,piv.z)); RB=rot(*c['br'])
        def corpo(p): return piv+RB@(p-piv)+V(c['b'])*H
        esp={'Torso':(0,0),'Torso2':(c['sp'][0]*.5,c['sp'][1]*.5),'Torso3':(c['sp'][0]*.5,c['sp'][1]*.5)}; nt=sum(b.startswith('Tail') for b in s.ord); casco={}
        for lado,f,h in (('L','f1','h1'),('R','f2','h2')):
            for pt,k,sg in (('Front',f,c['sf']),('Back',h,c['sh'])):
                e=X0['IK%sLeg.%s'%(pt,lado)]; o=V(c[k])*H; solo=e+o; junto=corpo(e)+RB@o; casco[pt+lado]=(solo.lerp(junto,max(0,min(1,sg))),Q().slerp(RB,max(0,min(1,sg)))@rot(0,c['p'+k],0))
        for b in s.ord:
            p=s.par[b]
            if b.startswith('IK'): continue
            if b.startswith('FF'): continue
            if p is None: D[b]=RB; X[b]=corpo(X0[b])
            else:
                X[b]=X[p]+D[p]@(X0[b]-X0[p]); q=Q()
                if b in esp: q=rot(*esp[b])
                elif b.startswith('Neck'): q=rot(*[v/3 for v in c['nk']])
                elif b=='Head': q=rot(*c['hd'])
                elif b.startswith('Tail'): q=rot(c['tl'][0]/nt,-c['tl'][1]/nt)
                elif b.startswith('Ear1'): q=rot(0,-c['ore'])
                D[b]=D[p]@q
        for b in s.ord:   # patas: dois ossos até o casco
            if ik and b in ('FrontUpperLeg.L','FrontUpperLeg.R','BackLeg.L','BackLeg.R'):
                pt='Front' if b[0]=='F' else 'Back'; l=b[-1]; E0=X0['IK%sLeg.%s'%(pt,l)]; E,RE=casco[pt+l]; Dp=D[s.par[b]]
                if pt=='Front': up,lo=b,'FrontLowerLeg.'+l; du=Dp; xu=X[b]
                else:
                    v0=Dp@(E0-X0[b]); v1=E-X[b]; g=v0.rotation_difference(v1); D[b]=Q().slerp(g,.45)@Dp; up,lo='BackUpperLeg.'+l,'BackLowerLeg.'+l; X[up]=X[b]+D[b]@(X0[up]-X0[b]); du=D[b]; xu=X[up]
                a=(X0[lo]-X0[up]).length; bb=(E0-X0[lo]).length; d=E-xu; n=d.length; mx=(a+bb)*.998; mn=abs(a-bb)+.08*H
                if n>mx: d*=mx/n; n=mx
                if n<mn: d*=mn/max(n,1e-5); n=mn
                E=xu+d; eix=d/n; dob0=X0[lo]-X0[up]; dir0=(E0-X0[up]).normalized(); pol=du@(dob0-dir0*dob0.dot(dir0)); pol=pol-eix*pol.dot(eix)
                if pol.length<1e-4: pol=V((0,0,1))-eix*eix.z
                pol.normalize(); ca=(a*a+n*n-bb*bb)/(2*n); K=xu+eix*ca+pol*math.sqrt(max(0,a*a-ca*ca))
                D[up]=(du@dob0).rotation_difference(K-xu)@du; X[up]=xu; X[lo]=K; D[lo]=(D[up]@(E0-X0[lo])).rotation_difference(E-K)@D[up]; casco[pt+l]=(E,RE)
        for pt,ff in (('Front','FF.'),('Back','FFB.')):
            for l in 'LR':
                k='IK%sLeg.%s'%(pt,l); X[k],D[k]=(X0[k],Q()) if not ik else casco[pt+l]; X[ff+l]=X[k]+D[k]@(X0[ff+l]-X0[k]); D[ff+l]=D[k]
        if c['gir']:
            R=rot(c['gir']); D={b:R@d for b,d in D.items()}; X={b:R@x for b,x in X.items()}
        return {b:D[b]@G0[b] for b in D},X
    def clipe(s,ks,dur,galope=0):
        cur=dict(PAD); K={k:[] for k in PAD}
        for k in ks:
            cur={**cur,**k[1]}
            for c in PAD: v=cur[c]; K[c].append((k[0],tuple(v) if isinstance(v,tuple) else (v,),0))
        n=int(round(dur*FPS))+1; q,p=[],[]; ant={}
        for i in range(n):
            t=min(i/FPS,dur); c={}
            for k in PAD: v=curva(K[k],t); c[k]=v if len(v)>1 else v[0]
            G,X=s.pose(s.quadro('Gallop',t) if galope else s.idle,c,not galope)
            for b in s.ord:
                P=s.par[b]; r=(G[P].inverted()@G[b] if P else G[b]).normalized()
                if b in ant and ant[b].dot(r)<0: r=-r
                ant[b]=r; q+=[round(x*32767) for x in (r.x,r.y,r.z,r.w)]
            for b in POSB: P=s.par[b]; v=G[P].inverted()@(X[b]-X[P]) if P else X[b]; p+=[round(x*2000) for x in v]
        e=lambda a: base64.b64encode(struct.pack('<%dh'%len(a),*a)).decode()
        return dict(d=round((n-1)/FPS,4),n=n,q=e(q),p=e(p))
def espelho(ks):   # o mesmo golpe do outro lado
    out=[]
    for t,k in ks:
        z={}
        for c,v in k.items():
            if c in('b','f1','f2','h1','h2'): v=(-v[0],)+tuple(v[1:])
            elif c in('br','nk','hd'): v=(-v[0],v[1],-v[2])
            elif c in('sp','tl'): v=(-v[0],v[1])
            elif c=='gir': v=-v
            z[{'f1':'f2','f2':'f1','h1':'h2','h2':'h1','pf1':'pf2','pf2':'pf1','ph1':'ph2','ph2':'ph1'}.get(c,c)]=v
        out.append((t,z))
    return out
FIM=dict(PAD); d=dict
def fim(**k): return {**FIM,**k}
C={}
# instantes do acerto no jogo (anUpd): patada .23 s, mordida .275 s, bote .46 s, pisão .65 s
# ---------- BOI: chifre para os dois lados, gancho de baixo para cima, investida e pisão
P=[(0,d()),(.11,d(b=(.02,-.07,-.10),br=(10,3,0),sp=(8,0),nk=(24,34,-8),hd=(12,30,-6),tl=(20,20))),(.231,d(b=(0,-.03,.17),br=(-9,-1,0),sp=(-10,0),nk=(-24,14,16),hd=(-12,16,20),f1=(0,0,.10),tl=(-30,40))),(.33,d(b=(0,-.01,.15),br=(-11,-3,0),nk=(-30,-4,18),hd=(-14,2,22))),(.58,fim())]
C['boi']=d(aPawL=(P,.58),aPawR=(espelho(P),.58),
 aBite=([(0,d()),(.14,d(b=(0,-.13,-.13),br=(0,7,0),nk=(0,44,0),hd=(0,34,0),tl=(0,30))),(.275,d(b=(0,0,.25),br=(0,-7,0),nk=(0,2,0),hd=(0,-6,0),f1=(0,0,.22),f2=(0,0,.12),tl=(0,50))),(.38,d(b=(0,.04,.24),br=(0,-13,0),nk=(0,-28,0),hd=(0,-26,0))),(.52,d(b=(0,.02,.20),br=(0,-9,0),nk=(0,-20,0),hd=(0,-16,0))),(.92,fim())],.92),
 aSlam=([(0,d()),(.14,d(b=(0,-.10,-.06),br=(0,5,0),pv=-1,nk=(0,16,0),hd=(0,14,0))),(.38,d(pv=-1,b=(0,-.02,.03),br=(0,-44,0),sf=1,f1=(.02,.10,-.12),f2=(-.02,.02,.02),pf1=60,pf2=45,nk=(0,20,0),hd=(0,24,0),tl=(0,40))),(.53,d(br=(0,-50,0),f1=(.02,.16,-.08),f2=(-.02,.10,.0))),(.648,d(b=(0,-.13,.07),br=(0,7,0),sf=0,f1=(.04,0,.12),f2=(-.04,0,.12),pf1=0,pf2=0,nk=(0,22,0),hd=(0,14,0))),(.78,d(b=(0,-.15,.07),br=(0,8,0),nk=(0,28,0))),(1.25,fim())],1.25),
 aPounce=([(0,d()),(.10,d(b=(0,-.09,-.12),br=(0,4,0),nk=(0,28,0),hd=(0,30,0),h1=(0,0,-.06))),(.25,d(b=(0,.12,.06),br=(0,-6,0),sf=1,sh=1,f1=(0,.10,.22),f2=(0,.06,.16),h1=(0,.02,-.26),h2=(0,.0,-.20),pf1=30,pf2=30,ph1=50,ph2=50,nk=(0,34,0),hd=(0,36,0),tl=(0,60))),(.39,d(b=(0,-.06,.10),br=(0,8,0),sf=0,sh=0,f1=(0,0,.26),f2=(0,0,.14),h1=(0,0,.02),h2=(0,0,-.06),pf1=0,pf2=0,ph1=0,ph2=0,nk=(0,36,0),hd=(0,38,0))),(.46,d(b=(0,-.05,.24),br=(0,5,0),nk=(0,28,0),hd=(0,30,0))),(.60,d(b=(0,.02,.20),br=(0,-8,0),nk=(0,-16,0),hd=(0,-18,0))),(1.0,fim())],1.0),
 aCall=([(0,d()),(.22,d(nk=(0,28,0),hd=(0,22,0),b=(0,-.03,-.04))),(.36,d(f1=(0,.07,.14),pf1=25)),(.50,d(f1=(0,.0,-.20),pf1=20)),(.66,d(f1=(0,.07,.14),pf1=25)),(.80,d(f1=(0,.0,-.20),pf1=20)),(.95,d(f1=Z3,pf1=0,nk=(0,6,0),hd=(0,0,0),b=Z3)),(1.12,d(nk=(0,-22,0),hd=(0,-26,0),tl=(0,40))),(1.35,d(nk=(8,-22,0),hd=(0,-24,0))),(1.7,fim())],1.7),
 aRun=([(0,d(nk=(0,30,0),hd=(0,28,0),tl=(0,50))),(.6,d())],.6,1))
# ---------- BURRO: patada da frente, coice duplo (vira de costas), salto com as duas patas e zurro
P=[(0,d(pv=-1)),(.11,d(pv=-1,b=(0,.0,-.06),br=(6,-13,0),f1=(.02,.52,.40),pf1=50,nk=(-6,-8,0),hd=(0,6,0),ore=30)),(.231,d(b=(0,-.02,.12),br=(-3,2,0),f1=(-.04,.26,.66),pf1=-30,nk=(4,14,0),hd=(0,6,0))),(.33,d(b=(0,-.05,.12),br=(-3,5,0),f1=(-.03,.0,.36),pf1=0,nk=(2,18,0))),(.58,fim(pv=-1))]
C['burro']=d(aPawL=(P,.58),aPawR=(espelho(P),.58),
 aBite=([(0,d(pv=1)),(.09,d(gir=80,b=(0,-.05,0),f1=(0,.08,0),h2=(0,.08,0),nk=(24,14,0),hd=(0,8,0),ore=60)),(.17,d(gir=172,b=(0,-.10,.02),br=(0,6,0),f1=Z3,h2=Z3,h1=(0,.02,.14),nk=(6,30,0),hd=(0,10,0))),(.275,d(gir=180,b=(0,-.02,-.06),br=(0,30,0),sh=1,h1=(.03,.30,-.44),h2=(-.03,.26,-.40),ph1=95,ph2=90,nk=(0,26,0),hd=(0,4,0),tl=(0,80))),(.36,d(br=(0,31,0),h1=(.03,.28,-.42),h2=(-.03,.24,-.38))),(.50,d(gir=182,b=(0,-.07,0),br=(0,3,0),sh=0,h1=Z3,h2=Z3,ph1=0,ph2=0,nk=(0,10,0),tl=(0,20))),(.68,d(gir=270,b=(0,-.03,0),f2=(0,.07,0),h1=(0,.07,0),nk=(20,4,0),hd=Z3)),(.86,d(gir=356,f2=Z3,h1=Z3,nk=(4,0,0),ore=10)),(.95,fim(gir=360,pv=1))],.95),
 aPounce=([(0,d()),(.11,d(b=(0,-.13,-.08),br=(0,2,0),nk=(0,14,0),ore=40)),(.29,d(b=(0,.26,.06),br=(0,-30,0),sf=1,sh=1,f1=(.02,.14,.14),f2=(-.02,.20,.06),h1=(0,-.02,-.16),h2=(0,-.04,-.10),pf1=70,pf2=80,ph1=30,ph2=30,nk=(0,12,0),hd=(0,12,0),tl=(0,60))),(.46,d(b=(0,-.10,.13),br=(0,9,0),sf=0,sh=0,f1=(.03,0,.26),f2=(-.03,0,.24),h1=(0,0,.04),h2=(0,0,.0),pf1=0,pf2=0,ph1=0,ph2=0,nk=(0,24,0),hd=(0,4,0))),(.58,d(b=(0,-.12,.13),br=(0,10,0))),(.98,fim())],.98),
 aCall=([(0,d()),(.25,d(nk=(0,-20,0),hd=(0,-30,0),ore=60,b=(0,-.02,-.03))),(.40,d(nk=(0,-24,0),hd=(0,-14,0))),(.55,d(nk=(0,-20,0),hd=(0,-34,0))),(.70,d(nk=(0,-24,0),hd=(0,-14,0))),(.88,d(nk=(0,-22,0),hd=(0,-36,0),tl=(0,40))),(1.1,d(nk=(0,-16,0),hd=(0,-26,0))),(1.5,fim())],1.5),
 aRun=([(0,d(nk=(0,16,0),hd=(0,-6,0),ore=60,tl=(0,40))),(.5333,d())],.5333,1))
# ---------- LOBO: garra para os dois lados, mordida que sacode, bote no ar e uivo
P=[(0,d(pv=-1)),(.11,d(b=(.02,.03,-.05),br=(12,-20,5),f1=(.14,.66,.52),pf1=10,nk=(4,10,0),hd=(0,6,0),ore=30,tl=(20,20))),(.231,d(b=(0,-.06,.16),br=(-12,3,-5),f1=(-.22,.10,.60),pf1=0,nk=(-8,14,0),hd=(0,-4,0),tl=(-20,30))),(.33,d(b=(-.02,-.08,.15),br=(-15,5,-5),f1=(-.26,.02,.28),pf1=0)),(.58,fim(pv=-1))]
C['lobo']=d(aPawL=(P,.58),aPawR=(espelho(P),.58),
 aBite=([(0,d()),(.13,d(b=(0,-.15,-.18),br=(0,-3,0),nk=(0,8,0),hd=(0,-14,0),ore=60,tl=(0,20))),(.275,d(b=(0,.04,.34),br=(0,-3,0),nk=(0,0,0),hd=(0,10,0),f1=(0,0,.32),f2=(0,0,.18),h1=(0,0,.06),tl=(0,60))),(.36,d(nk=(22,10,16),hd=(8,10,10),sp=(6,0))),(.44,d(nk=(-22,10,-16),hd=(-8,10,-10),sp=(-6,0))),(.52,d(nk=(20,12,14),hd=(6,10,8),sp=(5,0),b=(0,-.02,.24))),(.60,d(nk=(-12,8,-8),hd=(0,6,0),sp=(-3,0),b=(0,-.03,.16))),(.95,fim())],.95),
 aPounce=([(0,d()),(.10,d(b=(0,-.24,-.12),br=(0,-2,0),nk=(0,10,0),hd=(0,-8,0),ore=60)),(.26,d(b=(0,.46,.06),br=(0,-14,0),sf=1,sh=1,f1=(.05,.16,.34),f2=(-.05,.12,.30),h1=(0,.04,-.36),h2=(0,.0,-.32),pf1=20,pf2=20,ph1=80,ph2=80,nk=(0,4,0),hd=(0,-4,0),tl=(0,60))),(.38,d(b=(0,.26,.12),br=(0,10,0),f1=(.05,.02,.36),f2=(-.05,.0,.32),h1=(0,.06,-.10),h2=(0,.04,-.06))),(.46,d(b=(0,-.10,.22),br=(0,10,0),sf=0,sh=0,f1=(.04,0,.40),f2=(-.04,0,.34),h1=(0,0,.12),h2=(0,0,.06),pf1=0,pf2=0,ph1=0,ph2=0,nk=(0,16,0),hd=(0,12,0))),(.60,d(b=(0,-.14,.20),nk=(12,18,10))),(1.0,fim())],1.0),
 aCall=([(0,d(pv=-1)),(.35,d(b=(0,-.03,-.05),br=(0,-9,0),nk=(0,-42,0),hd=(0,-34,0),ore=60,tl=(0,-10))),(.8,d(nk=(0,-48,0),hd=(0,-38,0),br=(0,-11,0))),(1.2,d(nk=(5,-46,0),hd=(0,-36,0))),(1.7,fim(pv=-1))],1.7),
 aRun=([(0,d(nk=(0,8,0),ore=50,tl=(0,30))),(.5667,d())],.5667,1))
# ---------- LOBO DO XAMÃ (o mesmo modelo, fantasma): golpes mais rápidos que os do lobo do Selvagem; o jogo acerta a velocidade para o impacto (WFT no index.html) cair na hora do dano
# wA/wB garras, wC redemoinho dos ventos, wD martelo do trovão (empina e cai), wE mordida que sacode, wF cabeçada para o alto; no ar w1/w2 garras e wH mergulho; wX investida, wU uivo ao virar lobo
P=[(0,d(pv=-1,b=(.03,.02,-.07),br=(15,-19,6),sp=(6,0),f1=(.16,.60,.40),pf1=20,nk=(8,8,0),hd=(0,6,0),ore=40,tl=(22,20))),(.10,d(b=(0,-.07,.18),br=(-14,4,-6),sp=(-6,0),f1=(-.24,.14,.66),pf1=0,nk=(-10,14,0),hd=(0,-4,0),tl=(-22,30))),(.19,d(b=(-.02,-.09,.17),br=(-18,6,-6),f1=(-.30,.02,.30))),(.46,fim(pv=-1))]
C['lobo'].update(wA=(P,.46),wB=(espelho(P),.46),
 wC=([(0,d(gir=0,b=(0,-.12,0),br=(0,0,8),nk=(26,6,0),hd=(12,0,0),ore=60,tl=(-40,20))),(.12,d(gir=170,b=(0,-.08,.02),br=(0,-4,16),sp=(14,0),f1=(.14,.10,.16),h1=(.08,.04,-.04),nk=(34,2,0),tl=(-60,30))),(.25,d(gir=345,b=(0,-.10,.04),f1=(.10,.02,.24),h1=Z3,nk=(22,8,0),tl=(-50,30))),(.34,d(gir=372,br=(0,2,4),sp=(4,0),f1=(.04,0,.20),nk=(4,12,0),hd=(0,6,0),tl=(30,20))),(.70,fim(gir=360))],.70),
 wD=([(0,d(pv=-1,b=(0,-.12,-.08),br=(0,3,0),nk=(0,14,0),hd=(0,4,0),ore=60)),(.12,d(pv=-1,b=(0,.04,.0),br=(0,-52,0),sf=1,f1=(.06,.20,.10),f2=(-.06,.16,.14),pf1=50,pf2=40,nk=(0,22,0),hd=(0,10,0),tl=(0,40))),(.17,d(br=(0,-56,0),b=(0,.08,.04))),(.25,d(b=(0,-.16,.16),br=(0,10,0),sf=0,f1=(.06,0,.30),f2=(-.06,0,.28),pf1=0,pf2=0,nk=(0,18,0),hd=(0,8,0),tl=(0,60))),(.36,d(b=(0,-.19,.16),br=(0,12,0),nk=(0,24,0))),(.80,fim(pv=-1))],.80),
 wE=([(0,d(b=(0,-.12,-.12),br=(0,-2,0),nk=(0,6,0),hd=(0,-14,0),ore=60,tl=(0,20))),(.08,d(b=(0,-.17,-.18),br=(0,-3,0))),(.19,d(b=(0,.05,.36),br=(0,-3,0),nk=(0,0,0),hd=(0,10,0),f1=(0,0,.34),f2=(0,0,.20),h1=(0,0,.06),tl=(0,60))),(.27,d(nk=(24,10,18),hd=(8,10,10),sp=(7,0))),(.35,d(nk=(-22,10,-16),hd=(-8,10,-10),sp=(-6,0))),(.44,d(nk=(10,10,8),hd=(4,8,4),sp=(3,0),b=(0,-.03,.20))),(.78,fim())],.78),
 wF=([(0,d(b=(0,-.10,-.08),nk=(0,20,0),hd=(0,20,0),ore=50)),(.08,d(b=(0,-.22,-.10),br=(0,8,0),nk=(0,38,0),hd=(0,30,0),f1=(0,0,.06),f2=(0,0,.06),tl=(0,10))),(.19,d(pv=-1,b=(0,.08,.20),br=(0,-22,0),nk=(0,-16,0),hd=(0,-16,0),sf=1,f1=(.04,.02,.14),f2=(-.04,.06,.10),pf1=30,pf2=40,tl=(0,60))),(.29,d(br=(0,-28,0),nk=(0,-26,0),hd=(0,-24,0),b=(0,.10,.18))),(.44,d(b=(0,-.10,.12),br=(0,4,0),sf=0,f1=(.03,0,.16),f2=(-.03,0,.10),pf1=0,pf2=0,nk=(0,10,0),hd=(0,2,0))),(.80,fim())],.80),
 w1=([(0,d(sf=1,sh=1,b=(.02,.04,-.04),br=(14,-20,10),f1=(.14,.34,.24),f2=(-.04,.14,.04),h1=(0,.10,-.12),h2=(0,.06,-.18),pf1=20,pf2=50,ph1=60,ph2=70,nk=(8,6,0),ore=50,tl=(20,30))),(.12,d(b=(0,.02,.12),br=(-16,10,-10),f1=(-.20,.02,.46),pf1=0,nk=(-10,12,0),tl=(-20,50))),(.22,d(br=(-20,12,-12),f1=(-.26,-.04,.24))),(.50,fim(sf=1,sh=1,f1=(0,.14,.04),f2=(0,.14,.04),h1=(0,.08,-.10),h2=(0,.08,-.10),pf1=40,pf2=40,ph1=50,ph2=50))],.50),
 wH=([(0,d(sf=1,sh=1,b=(0,.08,-.04),br=(0,-30,0),f1=(.05,.24,.18),f2=(-.05,.20,.22),h1=(0,.06,-.06),h2=(0,.04,-.10),pf1=40,pf2=40,ph1=60,ph2=60,nk=(0,14,0),hd=(0,10,0),ore=60,tl=(0,40))),(.12,d(b=(0,.02,.10),br=(0,34,0),f1=(.06,.08,.44),f2=(-.06,.04,.48),h1=(0,.12,-.34),h2=(0,.08,-.38),pf1=0,pf2=0,ph1=80,ph2=80,nk=(0,-6,0),hd=(0,-10,0),tl=(0,70))),(.24,d(br=(0,30,0))),(.34,d(sf=0,sh=0,b=(0,-.20,.14),br=(0,10,0),f1=(.07,0,.30),f2=(-.07,0,.28),h1=(0,0,.06),h2=(0,0,.02),ph1=0,ph2=0,nk=(0,20,0),hd=(0,6,0))),(.80,fim())],.80),
 wX=([(0,d(b=(0,-.18,-.06),br=(0,-4,0),nk=(0,16,0),hd=(0,0,0),ore=60,tl=(0,40))),(.06,d(sf=1,sh=1,b=(0,.10,.10),br=(0,-8,0),f1=(.05,.12,.44),f2=(-.05,.08,.38),h1=(.03,.04,-.40),h2=(-.03,.0,-.46),pf1=10,pf2=10,ph1=80,ph2=80,nk=(0,10,0),hd=(0,-8,0),tl=(0,70))),(.22,d(b=(0,.12,.10),br=(0,4,0))),(.32,d(b=(0,-.14,.16),br=(0,8,0),sf=0,sh=0,f1=(.05,0,.34),f2=(-.05,0,.22),h1=(0,0,.12),h2=(0,0,.04),pf1=0,pf2=0,ph1=0,ph2=0,nk=(14,14,8),hd=(0,8,0))),(.42,d(nk=(-14,14,-8))),(.74,fim())],.74),
 wU=([(0,d(pv=-1,b=(0,-.14,-.04),nk=(0,24,0),hd=(0,16,0),ore=60)),(.18,d(b=(0,-.02,-.05),br=(0,-10,0),nk=(0,-44,0),hd=(0,-34,0),ore=60,tl=(0,-10))),(.42,d(nk=(3,-50,0),hd=(0,-38,0),br=(0,-12,0))),(.62,d(nk=(-3,-46,0),hd=(0,-36,0))),(1.0,fim(pv=-1))],1.0))
C['lobo']['w2']=(espelho(C['lobo']['w1'][0]),.50)
# ---------- CÃO DE OSSOS do Necromante: h1 mordida que sacode, h2 patada, h3 agarra e derruba, hP bote. O jogo começa o clipe antes, para o impacto (NKT no index.html) cair na hora do dano
P=[(0,d()),(.10,d(pv=-1,b=(-.03,.01,-.08),br=(-14,-18,-6),sp=(-6,0),f2=(-.16,.56,.42),pf2=20,nk=(-8,8,0),hd=(0,6,0),ore=40,tl=(-22,20))),(.20,d(b=(0,-.07,.18),br=(14,4,6),sp=(6,0),f2=(.24,.14,.64),pf2=0,nk=(10,14,0),hd=(0,-4,0),tl=(22,30))),(.29,d(b=(.02,-.09,.17),br=(17,6,6),f2=(.28,.02,.30))),(.58,fim())]
C['husky']=d(h1=([(0,d()),(.10,d(b=(0,-.16,-.18),br=(0,-3,0),nk=(0,10,0),hd=(0,-14,0),ore=60,tl=(0,20))),(.20,d(b=(0,.05,.34),br=(0,-3,0),nk=(0,2,0),hd=(0,10,0),f1=(0,0,.32),f2=(0,0,.18),h1=(0,0,.06),tl=(0,60))),(.28,d(nk=(22,10,16),hd=(8,10,10),sp=(6,0))),(.36,d(nk=(-20,10,-14),hd=(-8,8,-10),sp=(-5,0),b=(0,.0,.26))),(.66,fim())],.66),
 h2=(P,.58),
 h3=([(0,d()),(.12,d(b=(0,-.20,-.20),br=(0,-4,0),nk=(0,14,0),hd=(0,-12,0),ore=60,tl=(0,20))),(.24,d(b=(0,.12,.36),br=(0,-16,0),sf=1,f1=(.10,.10,.24),f2=(-.10,.10,.22),pf1=20,pf2=20,nk=(0,10,0),hd=(0,12,0),tl=(0,60))),(.35,d(b=(0,-.18,.22),br=(0,12,6),sf=0,f1=(.08,0,.30),f2=(-.08,0,.26),pf1=0,pf2=0,nk=(14,34,16),hd=(8,20,12))),(.46,d(b=(0,-.16,.08),nk=(-20,32,-16),hd=(-8,18,-10),sp=(-6,0))),(.57,d(b=(0,-.15,.0),nk=(18,30,14),hd=(6,16,8),sp=(5,0))),(.95,fim())],.95),
 hP=([(0,d()),(.08,d(b=(0,-.24,-.12),br=(0,-2,0),nk=(0,10,0),hd=(0,-8,0),ore=60)),(.18,d(b=(0,.44,.04),br=(0,-12,0),sf=1,sh=1,f1=(.05,.16,.34),f2=(-.05,.12,.30),h1=(0,.04,-.36),h2=(0,.0,-.32),pf1=20,pf2=20,ph1=80,ph2=80,nk=(0,4,0),hd=(0,-4,0),tl=(0,60))),(.26,d(b=(0,.28,.12),br=(0,10,0),f1=(.05,.02,.36),f2=(-.05,.0,.32),h1=(0,.06,-.10),h2=(0,.04,-.06))),(.33,d(b=(0,-.10,.22),br=(0,10,0),sf=0,sh=0,f1=(.04,0,.40),f2=(-.04,0,.34),h1=(0,0,.12),h2=(0,0,.06),pf1=0,pf2=0,ph1=0,ph2=0,nk=(0,18,0),hd=(0,12,0))),(.46,d(b=(0,-.14,.20),nk=(14,20,10))),(.86,fim())],.86))
# ---------- DEMÔNIO VOADOR do Necromante: fica batendo as asas (Flying_Idle) e o golpe entra por cima. m/o = posição das mãos (esquerda/direita, em medidas do modelo), w = asas para cima, ws = asas para trás
DPAD=dict(b=Z3,br=Z3,hd=Z3,m=(1.22,.95,.57),o=(-1.22,.95,.57),w=0,ws=0)
class Demonio(Bicho):
    def quadro(s,clip,t):
        G,X=Bicho.quadro(s,'Flying_Idle',t%1.1667)
        if clip=='Idle': return G,{**X,'Back':X['Torso']}
        return G,X
    def pose(s,base,c):
        G0,X0=base; D,X={},{}; RB=rot(*c['br']); pv=X0['Torso']
        def ombro(b):   # leva a mão ao alvo: dois ossos (braço e antebraço); os dedos seguem o antebraço
            l=b[-1]; up,lo='UpperArm.'+l,'LowerArm.'+l; dp=D[s.par[up]]; S=X[up]; h0=X0['Middle1.'+l]; a=(X0[lo]-X0[up]).length; n2=(h0-X0[lo]).length
            alvo=pv+RB@(V(c['m' if l=='L' else 'o'])-pv)+V(c['b']); dd=alvo-S; n=max(abs(a-n2)+.05,min((a+n2)*.995,dd.length)); eix=dd.normalized(); pol=RB@V((.8 if l=='L' else -.8,-.5,-.45)); pol=(pol-eix*pol.dot(eix)).normalized()
            ca=(a*a+n*n-n2*n2)/(2*n); K=S+eix*ca+pol*math.sqrt(max(0,a*a-ca*ca)); D[up]=(dp@(X0[lo]-X0[up])).rotation_difference(K-S)@dp; X[lo]=K; D[lo]=(D[up]@(h0-X0[lo])).rotation_difference(S+eix*n-K)@D[up]
        for b in s.ord:
            p=s.par[b]
            if p is None: D[b]=RB; X[b]=pv+RB@(X0[b]-pv)+V(c['b']); continue
            if b.startswith('LowerArm'): continue
            X[b]=X[p]+D[p]@(X0[b]-X0[p]); q=Q(); sg=1 if b.endswith('L') else -1
            if b=='Neck': q=rot(*[v*.4 for v in c['hd']])
            elif b=='Head': q=rot(*[v*.6 for v in c['hd']])
            elif b[:5] in ('Wing1','Wing2'): k=1 if b[4]=='1' else .5; q=rot(sg*c['ws']*k,0,sg*c['w']*k)
            D[b]=D[p]@q
            if b.startswith('UpperArm'): ombro(b)
        return {b:D[b]@G0[b] for b in D},X
    def clipe(s,ks,dur):
        cur=dict(DPAD); K={k:[] for k in DPAD}
        for k in ks:
            cur={**cur,**k[1]}
            for c in DPAD: v=cur[c]; K[c].append((k[0],tuple(v) if isinstance(v,tuple) else (v,),0))
        n=int(round(dur*FPS))+1; q,p=[],[]; ant={}
        for i in range(n):
            t=min(i/FPS,dur); c={}
            for k in DPAD: v=curva(K[k],t); c[k]=v if len(v)>1 else v[0]
            G,X=s.pose(s.quadro('',t),c)
            for b in s.ord:
                P=s.par[b]; r=(G[P].inverted()@G[b] if P else G[b]).normalized()
                if b in ant and ant[b].dot(r)<0: r=-r
                ant[b]=r; q+=[round(x*32767) for x in (r.x,r.y,r.z,r.w)]
            p+=[round(x*2000) for x in X['Root']]
        e=lambda a: base64.b64encode(struct.pack('<%dh'%len(a),*a)).decode()
        return dict(d=round((n-1)/FPS,4),n=n,q=e(q),p=e(p))
DF=dict(DPAD); dfim=lambda **k:{**DF,**k}
def despelho(ks):
    out=[]
    for t,k in ks:
        z={}
        for c,v in k.items():
            if c in('m','o','b'): v=(-v[0],)+tuple(v[1:])
            elif c in('br','hd'): v=(-v[0],v[1],-v[2])
            z[{'m':'o','o':'m'}.get(c,c)]=v
        out.append((t,z))
    return out
# d1/d2 garras (uma e outra mão), d3 mergulho com as duas mãos, dF cospe fogo
P=[(0,d()),(.13,d(b=(0,.10,-.18),br=(34,-10,8),hd=(-24,6,0),m=(1.35,2.25,-.35),o=(-.75,1.25,1.0),w=16)),(.24,d(b=(0,-.10,.40),br=(-34,20,-10),hd=(20,-10,0),m=(-.10,1.0,1.55),o=(-1.35,1.05,-.05),w=-22,ws=18)),(.34,d(br=(-42,22,-12),m=(-.55,.70,1.05),w=-14)),(.72,dfim())]
C['demonio']=d(d1=(P,.72),d2=(despelho(P),.72),
 d3=([(0,d()),(.15,d(b=(0,.38,-.12),br=(0,-26,0),hd=(0,18,0),m=(1.0,2.75,.05),o=(-1.0,2.75,.05),w=34)),(.27,d(b=(0,-.30,.40),br=(0,46,0),hd=(0,-30,0),m=(.42,.55,1.35),o=(-.42,.55,1.35),w=-30,ws=30)),(.44,d(b=(0,-.34,.36),br=(0,40,0),w=-22)),(1.0,dfim())],1.0),
 dF=([(0,d()),(.13,d(b=(0,.08,-.20),br=(0,-16,0),hd=(0,-34,0),m=(1.35,1.2,-.05),o=(-1.35,1.2,-.05),w=18)),(.23,d(b=(0,-.05,.30),br=(0,16,0),hd=(0,20,0),m=(1.30,.80,-.15),o=(-1.30,.80,-.15),w=-18,ws=14)),(.36,d(hd=(0,14,0))),(.72,dfim())],.72))
if __name__=='__main__':
    out=dict(v=1,fps=FPS,pos=2000)
    for n,cs in C.items():
        B=(Demonio if n=='demonio' else Bicho)(n); out[n]=dict(b=B.ord,pb=['Root'] if n=='demonio' else POSB,c={k:B.clipe(*a) for k,a in cs.items()})
    f=os.path.join(REPO,'modelos','ani_golpes.json'); json.dump(out,open(f,'w',encoding='utf8',newline=''),separators=(',',':')); print('BICHOS',{n:len(c) for n,c in C.items()},os.path.getsize(f))
