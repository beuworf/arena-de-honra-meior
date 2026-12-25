# Peças das missões (modelos/kit_missoes.json), feitas do zero no Blender (pip install bpy, sem abrir a janela). Medidas em metros, y para cima, frente em +z, base em y=0.
# Uso: python3 ferramentas/kits/missoes.py   (peça "<nome>_luz" = parte que brilha, sem sombra)
import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from pecas import *
OURO,OURE,AZUL,TURQ=0xe2ac38,0xa87820,0x24508a,0x2f9a9a
AR1,AR2,AR3=0xd8b27a,0xc49a5e,0xa87f48
# ---- Deserto: sarcófago em pé num nicho, com 5 pedestais para as relíquias
def sarcofago():
    s=Peca('sarc_base');s.cubo(5.6,.26,4.2,0,.13,.1,AR2,bv=.05).cubo(4.9,.26,3.5,0,.39,0,AR1,bv=.05).cubo(3.4,.24,1.9,0,.63,-.65,AR2,bv=.04)
    for k in range(9):s.cubo(.36,.13,.05,-2.1+k*.525,.39,1.76,AZUL if k%2 else TURQ,bv=.012)
    s.cubo(3.2,4.6,.5,0,2.9,-1.45,AR1,bv=.06,topo=.94)                                                        # laje de trás
    for a in(-1,1):
        s.cil(.27,.23,3.7,a*1.45,2.55,-.95,AR1,10).cil(.36,.28,.3,a*1.45,.86,-.95,AR3,10).cil(.24,.4,.42,a*1.45,4.5,-.95,TURQ,10).cubo(.8,.18,.8,a*1.45,4.8,-.95,AR2)
        for y in(1.6,2.6,3.6):s.aro(.27,.035,a*1.45,y,-.95,OURO,12,5)
    s.cubo(4.1,.5,1.1,0,5.13,-1.05,AR1,bv=.05).cubo(4.5,.2,1.35,0,5.48,-1.05,AR2,bv=.05)
    for k in range(7):s.cubo(.34,.3,.06,-1.5+k*.5,5.13,-.49,[AZUL,TURQ,0xa83a28][k%3],bv=.012)
    s.bola(.34,0,5.2,-.44,OURO,(1,1,.4)).bola(.2,0,5.2,-.32,0xd8482a,(1,1,.5))                                  # sol alado
    for a in(-1,1):
        for k in range(5):s.cubo(.62-k*.07,.1,.08,a*(.62+k*.05),5.3-k*.09,-.44,[OURO,AZUL,OURO,TURQ,OURE][k],rz=-a*(.06+k*.07),bv=.015)
    # caixa do sarcófago (oca): contorno de corpo, borda dourada, fundo escuro
    C=corpo(1.0);s.perfil(C,.12,0,.75,-1.12,0x1a1210,bv=0)
    n=len(C)
    for i in range(n):
        a,b=Vector(C[i]),Vector(C[(i+1)%n]);m=(a+b)/2;L=(b-a).length;g=math.atan2(b.y-a.y,b.x-a.x);s.cubo(L+.09,.11,.5,m.x,m.y+.75,-.86,AZUL if i%2 else OURE,rz=g,bv=.02)
    for k,(x,z) in enumerate(SLOT):s.cil(.3,.24,.12,x,.58,z,AR3,8).cil(.17,.2,.5,x,.86,z,AR1,8).cil(.3,.3,.1,x,1.14,z,OURE,8,bv=.02)
    s.cubo(.5,.9,.5,-2.35,.7,1.5,AR3,bv=.05,topo=.8).pedra(.22,2.2,.4,1.5,AR3).pedra(.15,2.5,.36,1.2,AR2)
    l=Peca('sarc_base_luz',0);l.perfil(corpo(.86),.02,0,.82,-1.04,0xffc24a,bv=0,jt=0)
    t=Peca('sarc_tampa');t.em(.86,0,0)                                                                         # dobradiça na borda direita: x=0 é o eixo
    C=corpo(1.03);t.perfil(C,.2,-1.72,0,.0,OURO,bv=.07);t.fim().em(-.86,0,.1)
    t.perfil(corpo(.86,.0),.16,0,.08,.05,0x2a5a96,bv=.06)
    for k in range(6):y=.45+k*.3;w=.36+.05*k;t.cubo(w*1.55,.09,.1,0,y,.15,OURO if k%2 else 0xc8462a,bv=.02)
    t.cubo(.16,1.5,.08,0,1.05,.2,OURO,bv=.02)
    # nemes, rosto, barba, braços cruzados, cajado e mangual
    t.bola(.46,0,2.62,.08,OURO,(1.05,1,.72));
    for k in range(7):
        a=-1.2+k*.4;t.cubo(.13,.62,.1,sin(a)*.47,2.6+cos(a)*.1,.1+.1*cos(a),AZUL if k%2 else OURO,rz=-a*.5,bv=.02)
    for a in(-1,1):
        for k in range(5):t.cubo(.3,.1,.16,a*.42,2.34-k*.11,.16,OURO if k%2 else AZUL,rz=a*.12,bv=.02)
    t.bola(.29,0,2.56,.27,0xd89a5a,(.9,1.12,.75)).cubo(.62,.1,.12,0,2.84,.32,OURO,bv=.02).cubo(.07,.17,.08,0,2.53,.5,0xd89a5a,bv=.02)
    for a in(-1,1):t.bola(.055,a*.11,2.6,.465,0xf4ead0,(1.3,.7,.5),8,6).bola(.03,a*.11,2.6,.492,0x141014,(1,1,.5),6,5).cubo(.17,.028,.03,a*.12,2.67,.47,0x1c2440,rz=-a*.08,bv=.006)
    t.cubo(.15,.03,.04,0,2.42,.475,0x9a4a34,bv=.008).cil(.075,.05,.34,0,2.2,.42,AZUL,7,rx=.12).cil(.04,.0,.24,0,2.99,.34,OURO,6,rx=-.3)
    for a in(-1,1):t.tubo([(a*.6,1.95,.1),(a*.42,1.72,.26),(-a*.12,1.92,.32)],[.13,.13,.1],0xc88a4a,8).bola(.1,-a*.15,1.94,.36,0xd89a5a,u=8,v=6).aro(.12,.03,a*.15,1.83,.3,OURO,10,5,rx=pi/2,ry=.6*a)
    t.tubo([(.15,1.75,.42),(-.3,2.32,.4),(-.4,2.44,.4),(-.5,2.4,.4),(-.47,2.3,.4)],.035,OURO,6).tubo([(-.15,1.75,.42),(.32,2.34,.4)],.035,0x2f9a9a,6)
    for k in range(3):t.tubo([(.32,2.34,.4),(.44+k*.05,2.2,.42),(.44+k*.06,2.02,.42)],.02,OURO if k%2 else 0xc8462a,5)
    t.fim()
def corpo(k,y0=0):
    """contorno de sarcófago (pés, quadril, ombros, cabeça)"""
    H=[(.36,0),(.42,.28),(.4,.55),(.58,1.25),(.72,1.75),(.68,2.05),(.42,2.22),(.44,2.6),(.3,2.92),(.0,3.02)]
    L=[(x*k*1.1,1.5+(y-1.5)*k) for x,y in H];return [(x,y) for x,y in L]+[(-x,y) for x,y in L[-2::-1]]
SLOT=[(-1.95,.55),(-1.15,1.2),(0,1.42),(1.15,1.2),(1.95,.55)]
# ---- Castelo: jaula do demônio, 4 lados que caem para fora, um cadeado em cada
FE,FE2,PD=0x33343c,0x4c4e58,0x57515f
def jaula():
    s=Peca('jaula_base');s.cil(2.7,2.6,.24,0,.12,0,0x3c3844,16,liso=0,bv=.05).cil(2.25,2.15,.22,0,.35,0,PD,16,liso=0,bv=.05)
    for k in range(8):
        a=k/8*2*pi+pi/8;s.cubo(.42,.34,.3,sin(a)*2.42,.3,cos(a)*2.42,0x443e4c,ry=a,bv=.04)
    for k in range(4):
        a=k*pi/2+pi/4;x,z=sin(a)*2.05,cos(a)*2.05;s.cubo(.5,2.9,.5,x,1.8,z,PD,ry=a,bv=.05,topo=.86).cubo(.7,.3,.7,x,.55,z,0x443e4c,ry=a,bv=.05).cubo(.62,.2,.62,x,3.3,z,0x443e4c,ry=a,bv=.04).cil(.2,0,.6,x,3.7,z,FE,6,liso=0).cubo(.52,.1,.52,x,2.5,z,FE2,ry=a,bv=.02)
    l=Peca('jaula_base_luz',0);l.aro(1.75,.05,0,.47,0,0xff3a1c,28,4,sc=(1,.5,1),jt=0).aro(1.05,.04,0,.47,0,0xff5a24,20,4,sc=(1,.5,1),jt=0)
    for k in range(5):
        a=k/5*2*pi;b=(k+2)/5*2*pi;l.tubo([(sin(a)*1.72,.47,cos(a)*1.72),(sin(b)*1.72,.47,cos(b)*1.72)],.035,0xff3a1c,4,jt=0)
    p=Peca('jaula_lado');w=1.25                                                                                # um lado: pé em y=0, plano xy, cai para +z
    for y,h in((.08,.16),(1.2,.12),(2.5,.16)):p.cubo(w*2,h,.14,0,y,0,FE2,bv=.03)
    for k in range(7):
        x=-w+.12+k*(2*w-.24)/6;p.cil(.05,.05,2.5,x,1.25,0,FE,6,liso=0)
        if k%2:p.cil(.09,0,.3,x,2.72,0,FE2,5,liso=0).bola(.09,x,1.2,0,FE2,u=6,v=5)
    p.cubo(.62,.7,.1,0,1.2,.1,FE2,bv=.05)
    for a in(-1,1):
        for b in(-1,1):p.bola(.045,a*.24,1.2+b*.27,.16,OURE,u=6,v=4)
    c=Peca('jaula_cadeado');c.cubo(.46,.42,.2,0,0,0,OURO,bv=.05).aro(.15,.045,0,.22,0,FE2,10,6,rx=pi/2,a0=pi,a1=2*pi).cil(.05,.05,.04,0,.03,.11,0x1c1410,8,rx=pi/2).cubo(.045,.13,.04,0,-.05,.105,0x1c1410,bv=0)
    for a in(-1,1):c.cubo(.05,.42,.22,a*.17,0,0,OURE,bv=.012)
    v=Peca('jaula_vulto');D1,D2=0x4a1512,0x2c0c0e                                                               # demônio encolhido, acorrentado
    v.bola(.62,0,1.05,-.1,D1,(1.15,1,.9),rx=.5).bola(.36,0,1.62,.32,D1,(1,.95,1),rx=.3).bola(.2,0,1.5,.62,D2,(1,.7,.9))
    for a in(-1,1):
        v.tubo([(a*.2,1.85,.25),(a*.5,2.12,.2),(a*.62,2.42,.36),(a*.5,2.64,.56)],[.12,.1,.07,.01],0x1c1416,7).bola(.3,a*.7,1.25,.05,D1,(1,1,1)).tubo([(a*.72,1.25,.05),(a*.95,.75,.35),(a*.6,.55,.75)],[.2,.16,.13],D1,8).bola(.15,a*.58,.53,.8,D2,u=8,v=6)
        for k in range(3):v.cil(.035,0,.18,a*(.5+k*.07),.5,.95,0x120c0c,5,rx=pi/2)
        v.tubo([(a*.4,.8,0),(a*.75,.72,.5),(a*.55,.12,.45)],[.28,.2,.13],D2,8).cubo(.26,.12,.4,a*.55,.07,.6,0x1c1012,bv=.03)
        v.perfil([(0,0),(a*.35,.75),(a*.95,1.15),(a*1.02,.6),(a*.8,.2),(a*.72,-.35),(a*.4,-.05)],.05,a*.15,1.25,-.5,D2,ry=a*.55,bv=0).aro(.17,.045,a*.83,.72,.5,FE2,10,5,rx=.9)
    v2=Peca('jaula_vulto_luz',0)
    for a in(-1,1):v2.bola(.055,a*.14,1.68,.64,0xffb020,(1.5,.7,.6),8,5,rz=a*.35,jt=0)
# ---- Entrada do Castelo: dois marcos com cabeça de fera e a corrente com o cadeado gigante
def tranca():
    s=Peca('tranca_base');P1,P2=0x6c6874,0x504c58
    for a in(-1,1):
        s.cubo(1.3,.4,1.3,a*3.1,.2,0,P2,bv=.06).cubo(1,2.3,1,a*3.1,1.5,0,P1,bv=.07,topo=.92).cubo(1.2,.26,1.2,a*3.1,2.75,0,P2,bv=.05).cubo(.7,.3,.7,a*3.1,3,0,P1,bv=.06).cil(.42,.3,.34,a*3.1,3.3,0,FE,8,liso=0,bv=.03)
        s.bola(.3,a*3.1,1.95,.5,OURE,(1,1,.6),10,7).bola(.15,a*3.1,1.85,.7,OURE,(1.1,.8,.8),8,6)
        for b in(-1,1):s.bola(.045,a*3.1+b*.12,2.04,.68,0x1c1410,u=6,v=4).cil(.08,.02,.2,a*3.1+b*.2,2.24,.5,OURE,5,rz=-b*.4)
        s.aro(.2,.045,a*3.1,1.66,.72,FE2,12,6,rx=pi/2+.2).cubo(.1,.9,.03,a*2.85,1,.5,0x7a1a24,bv=0)
    l=Peca('tranca_base_luz',0)
    for a in(-1,1):l.bola(.24,a*3.1,3.5,0,0xff8a2a,(1,.7,1),8,5,jt=0)
    c=Peca('tranca_corrente')
    for y0,y1 in((2.3,1.45),(1.1,1.45)):
        for a in(-1,1):c.corrente([(a*2.6,y0,.1),(a*1.7,(y0+y1)/2-.16,.16),(a*.42,y1-.05,.2)],.13,FE2 if y0>2 else FE)
    c.cubo(1.15,1.05,.42,0,1.35,.25,0x8a6a2e,bv=.09).cubo(.9,.8,.46,0,1.33,.25,0xb08a3c,bv=.07).aro(.36,.1,0,1.85,.25,FE2,14,7,rx=pi/2,a0=pi,a1=2*pi).cil(.13,.13,.06,0,1.4,.5,0x140f0c,10,rx=pi/2).cubo(.11,.32,.05,0,1.2,.5,0x140f0c,bv=0).aro(.19,.03,0,1.4,.5,OURO,12,5,rx=pi/2)
    for a in(-1,1):
        for b in(-1,1):c.bola(.06,a*.45,1.33+b*.4,.47,OURE,u=6,v=4)
# ---- Pico: homem preso num bloco de gelo e o coração de gelo que falta no pedestal
G1,G2,G3=0xbfe8fb,0x8fcbea,0xe4f7ff
def cristal(s,h,r,x,z,c,rx=0,rz=0,ry=0,y=0):
    b=bmesh.new();n=6;A=[];B=[]
    for k in range(n):
        a=k/n*2*pi;q=r*random.uniform(.86,1.12);A.append(b.verts.new((q*cos(a)*.86,0,q*sin(a)*.86)));B.append(b.verts.new((q*cos(a),h*random.uniform(.68,.8),q*sin(a))))
    t=b.verts.new((random.uniform(-.2,.2)*r,h,random.uniform(-.2,.2)*r));b.faces.new(A)
    for k in range(n):b.faces.new((A[k],B[k],B[(k+1)%n],A[(k+1)%n]));b.faces.new((B[k],t,B[(k+1)%n]))
    bmesh.ops.recalc_face_normals(b,faces=b.faces);s.bm(b,c,x,y,z,rx,ry,rz,(1,1,1),0,.07)
def gelo():
    s=Peca('gelo_base')
    for k in range(11):
        a=k/11*2*pi;s.pedra(.62,sin(a)*1.75,.12,cos(a)*1.5-.2,0x66707e if k%2 else 0x56606e,(1.2,.6,1),ry=a)
    s.cil(1.9,1.7,.34,0,.17,-.2,0x5c6674,11,liso=0,bv=.05).bola(1.5,0,.3,-.3,0xeef5fb,(1.1,.16,1),14,6)
    for k in range(9):
        a=k/9*2*pi+.3
        if cos(a)>.55:continue
        cristal(s,random.uniform(.7,1.7),.2,sin(a)*1.5,cos(a)*1.35-.25,[G1,G2,G3][k%3],cos(a)*.35,-sin(a)*.35,k,.2)
    s.cubo(.8,.5,.7,0,.35,1.65,0x56606e,bv=.06).cubo(.62,.5,.55,0,.8,1.65,0x6a7482,bv=.05,topo=.85).cil(.3,.36,.16,0,1.12,1.65,0x8fd8ff,8,liso=0,bv=.03)
    b=Peca('gelo_bloco');cristal(b,4.3,1.25,0,-.3,G1,ry=.2,y=.25);cristal(b,3.1,.72,-1.02,-.5,G2,rz=.16,ry=1,y=.2);cristal(b,2.7,.66,1.05,-.35,G3,rz=-.2,ry=2,y=.2);cristal(b,2,.5,.45,.55,G2,rx=.16,ry=.7,y=.2);cristal(b,1.6,.42,-.62,.55,G1,rx=.18,rz=.1,ry=.2,y=.2);cristal(b,3.4,.6,.35,-1.1,G2,rx=-.12,ry=.5,y=.2)
    v=Peca('gelo_vulto');T=0x24435e                                                                            # vulto de Jack Geisel: homem curvado, braços cruzados
    v.cubo(.7,1.0,.42,0,1.95,-.3,T,bv=.14,topo=1.12).bola(.26,0,2.72,-.2,T,(1,1.15,1),10,7).bola(.27,0,2.62,-.06,0x35607e,(1,.9,.8),10,7).cubo(.95,.26,.46,0,2.38,-.3,0x35607e,bv=.1)
    for a in(-1,1):v.tubo([(a*.5,2.35,-.3),(a*.56,1.85,-.1),(-a*.05,1.72,.12)],[.15,.14,.1],T,7).tubo([(a*.2,1.5,-.3),(a*.24,.95,-.18),(a*.22,.35,-.32)],[.2,.16,.12],T,7).cubo(.22,.14,.42,a*.22,.32,-.2,T,bv=.04)
    for k in range(3):c=Peca('gelo_caco_%s'%'abc'[k]);cristal(c,.95+k*.2,.3,0,0,[G1,G2,G3][k],y=-.45);cristal(c,.5,.2,.18,.05,G3,rz=-.5,y=-.3)
    h=Peca('coracao_gelo');cristal(h,.62,.24,-.13,0,G1,rz=.5,y=-.18);cristal(h,.62,.24,.13,0,G2,rz=-.5,y=-.18);cristal(h,.42,.17,0,.1,G3,y=-.12);cristal(h,.5,.2,0,0,0x5fb8ea,rx=pi,y=.08)
# ---- Cemitério: túmulo de Sepúlvia, com tampa que desliza e 6 castiçais que acendem com as almas
def tumba():
    P1,P2,P3=0x6e6c78,0x565460,0x86848f
    s=Peca('tumba_base');s.cubo(4.4,.22,5,0,.11,0,P2,bv=.05).cubo(3.6,.22,4.2,0,.33,0,P1,bv=.05)
    for a in(-1,1):s.cubo(.26,.95,3.1,a*.92,.9,-.1,P1,bv=.04).cubo(.34,.2,3.3,a*.92,1.4,-.1,P3,bv=.04)
    for b in(-1,1):s.cubo(1.7,.95,.26,0,.9,-.1+b*1.45,P1,bv=.04).cubo(2.1,.2,.34,0,1.4,-.1+b*1.45,P3,bv=.04)
    for a in(-1,1):
        for k in range(4):s.perfil([(-.24,0),(.24,0),(.24,.4),(0,.62),(-.24,.4)],.05,a*1.06,.55,-1.2+k*.74,0x3e3c48,ry=a*pi/2,bv=.02)
        for b in(-1,1):s.cil(.17,.2,1.15,a*1.02,.98,-.1+b*1.55,P3,8).bola(.19,a*1.02,1.68,-.1+b*1.55,P3,u=8,v=6)
    s.cubo(1.5,.05,2.7,0,.47,-.1,0x0e0c12,bv=0)
    # lápide gótica com arco, asas e caveira
    s.perfil([(-1.25,0),(1.25,0),(1.25,1.9),(.95,2.7),(.4,3.3),(0,3.55),(-.4,3.3),(-.95,2.7),(-1.25,1.9)],.4,0,.44,-2.05,P1,bv=.08).perfil([(-.9,0),(.9,0),(.9,1.7),(.65,2.35),(0,2.95),(-.65,2.35),(-.9,1.7)],.1,0,.7,-1.86,P2,bv=.04)
    for a in(-1,1):
        s.cubo(.5,3.3,.6,a*1.5,2.05,-2.05,P2,bv=.06,topo=.85).cil(.36,0,.9,a*1.5,4.1,-2.05,P2,4,liso=0,ry=pi/4)
        for k in range(5):s.cubo(.75-k*.08,.12,.07,a*(.48+k*.02),2.75-k*.14,-1.76,P3,rz=a*(.55-k*.16),bv=.02)
    s.bola(.27,0,2.62,-1.68,0xd8d2c0,(1,1.02,.8),10,8).cubo(.26,.16,.2,0,2.36,-1.62,0xd8d2c0,bv=.04)
    for a in(-1,1):s.bola(.075,a*.1,2.63,-1.47,0x14101a,(1,1.1,.6),8,6)
    for k in range(3):s.cubo(1-k*.18,.05,.05,0,1.75-k*.22,-1.8,P3,bv=.01)
    for x,z in VELA:s.cil(.22,.14,.12,x,.5,z,0x2c2c34,8).cil(.05,.05,1.0,x,1.02,z,0x34343e,6).cil(.1,.2,.14,x,1.55,z,0x3e3e48,8).cil(.08,.09,.32,x,1.76,z,0xe8e0cc,7)
    t=Peca('tumba_tampa');t.cubo(2.2,.2,3.5,0,.1,0,P3,bv=.06).cubo(1.9,.14,3.2,0,.25,0,P1,bv=.05)                  # tampa com a dama deitada
    t.cubo(.8,.14,.5,0,.36,-1.25,P3,bv=.06).bola(.2,0,.5,-1.2,0xa8a6b0,(1,.9,1.1),10,7).bola(.27,0,.45,-1.26,P2,(1.05,.7,1.15),10,7).perfil([(-.34,0),(.34,0),(.28,1),(.42,2.1),(-.42,2.1),(-.28,1)],.24,0,.38,-1.02,0x9a98a4,rx=pi/2,bv=.09)
    for a in(-1,1):t.tubo([(a*.36,.44,-.88),(a*.38,.52,-.5),(a*.04,.6,-.42)],[.09,.085,.06],0xa8a6b0,7)
    t.cubo(.07,.05,.5,0,.66,-.4,P3,bv=.01).cubo(.24,.05,.07,0,.66,-.52,P3,bv=.01)
VELA=[(-1.55,1.7),(-1.75,.3),(-1.75,-1.1),(1.55,1.7),(1.75,.3),(1.75,-1.1)]
# ---- Muralha: sinal de fogo; Vila: tocha dos incendiários
def fogo():
    s=Peca('sinal_base');W1,W2=0x5a3c26,0x7a5434
    for k in range(3):
        a=k/3*2*pi+.5;s.tubo([(sin(a)*1.15,0,cos(a)*1.15),(-sin(a)*.32,2.75,-cos(a)*.32)],.1,W1 if k%2 else W2,7)
        b=a+2*pi/3;s.tubo([(sin(a)*.72,.85,cos(a)*.72),(sin(b)*.72,.85,cos(b)*.72)],.055,W2,6)
    s.aro(.3,.07,0,2.05,0,0xb89a68,10,5).cil(.34,.72,.5,0,2.75,0,FE,10,liso=0).aro(.72,.06,0,3,0,FE2,14,5).cil(.66,.66,.06,0,2.92,0,0x2a1a14,10)
    for k in range(6):
        a=k/6*2*pi;s.tubo([(sin(a)*.5,2.92,cos(a)*.5),(-sin(a)*.12,3.4,-cos(a)*.12)],.075,W1 if k%2 else 0x3c281a,6);s.cil(.06,0,.26,sin(a)*.74,3.12,cos(a)*.74,FE2,5,liso=0)
    for k in range(7):a=k*2.4;s.pedra(.24,sin(a)*1.1,.1,cos(a)*1.1,0x6a7280,(1,.7,1))
    t=Peca('tocha');t.tubo([(0,-.35,0),(.01,.1,0),(0,.42,0)],[.035,.042,.05],0x6a4527,7).cil(.1,.085,.2,0,.5,0,0x8a6a44,8).aro(.1,.018,0,.44,0,0x4a3a2a,8,4).aro(.105,.018,0,.56,0,0x4a3a2a,8,4).bola(.09,0,.62,0,0x2a1a12,(1,.6,1),8,5)
sarcofago();jaula();tranca();gelo();tumba();fogo()
grava('kit_missoes.json','missoes.py')
