# Peças 3D dos efeitos dos itens lendários (modelos/kit_lendarios.json), feitas do zero no Blender (pip install bpy).
# Convenção: o que voa ou gira aponta para +z; o que sai do chão nasce em y=0. Uso: python3 ferramentas/kits/lendarios.py
import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from pecas import *
OURO,OURE,ACO,ACE,FER,FEE,MAD,OSSO,OSSE=0xffc94a,0xb87a24,0xe4ecf6,0x8f9cb0,0x5a626e,0x343a44,0x7a5230,0xf2ead2,0xb8a888
DEIT=pi/2   # deita o perfil (plano xy) no chão: y vira z
def espada():   # espada gigante deitada, cabo perto do herói
    s=Peca('espada',0);s.em(rx=DEIT)
    s.perfil([(-.2,1.25),(-.17,2.95),(0,3.4),(0,1.25)],.1,0,0,0,0xbfe0ff,bv=.03).perfil([(0,1.25),(0,3.4),(.17,2.95),(.2,1.25)],.1,0,0,0,0xffffff,bv=.03)
    s.cubo(.07,1.5,.13,0,2.05,0,0x6ab8ff,bv=.02).perfil([(-.5,1.24),(-.42,1.08),(0,1.0),(.42,1.08),(.5,1.24),(.2,1.2),(0,1.3),(-.2,1.2)],.16,0,0,0,OURO,bv=.03)
    s.cil(.06,.06,.42,0,.8,0,0x30486a,8).bola(.1,0,.55,0,OURO,u=8,v=6);s.fim()
def machado():   # machado de duas lâminas deitado
    s=Peca('machado',0);s.em(rx=DEIT);s.tubo([(0,.5,0),(.04,1.5,0),(0,2.5,0),(0,3.75,0)],[.07,.06,.065,.08],MAD,8)
    for a in(-1,1):
        P=[(a*.08,2.75),(a*.45,2.6),(a*.95,2.25),(a*1.12,2.75),(a*1.15,3.1),(a*1.12,3.45),(a*.95,3.95),(a*.45,3.6),(a*.08,3.45)];P=P if a>0 else P[::-1]
        s.perfil(P,.14,0,0,0,0x8a94a4,bv=.04);Q=[(a*.93,2.2),(a*1.2,2.7),(a*1.26,3.1),(a*1.2,3.5),(a*.93,4.0),(a*1.06,3.5),(a*1.09,3.1),(a*1.06,2.7)];Q=Q if a>0 else Q[::-1];s.perfil(Q,.09,0,0,0,0xffd8d0,bv=.02)
    s.cil(.13,.13,.9,0,3.1,0,FEE,8).perfil([(-.1,3.6),(0,4.1),(.1,3.6)],.12,0,0,0,ACO,bv=.02)
    for y in(.6,.9,1.2):s.aro(.075,.02,0,y,0,0xb03a2a,8,4)
    s.fim()
def granada():
    s=Peca('granada',0);s.bola(.26,0,0,0,0x4a5a3a,(1,1.12,1),10,8,liso=0)
    for y in(-.14,0,.14):s.aro(.245 if y==0 else .215,.022,0,y,0,0x2c3624,12,4)
    for k in range(6):a=k/6*2*pi;s.tubo([(sin(a)*.17,-.22,cos(a)*.17),(sin(a)*.268,0,cos(a)*.268),(sin(a)*.17,.22,cos(a)*.17)],.018,0x2c3624,4)
    s.cil(.1,.08,.12,0,.32,0,OURE,10).cubo(.09,.04,.36,0,.4,.1,ACE,rx=.35,bv=.01).aro(.075,.016,-.14,.34,0,OURO,10,4,rx=DEIT)
def espelho():   # espelho oval com moldura
    s=Peca('espelho',0);s.em(rx=DEIT);s.aro(.42,.075,0,0,0,0x6a3a8a,24,6,sc=(1,1,1.38)).aro(.35,.03,0,.04,0,OURO,24,4,sc=(1,1,1.42));s.fim()
    s.cil(.37,.37,.05,0,0,0,0xd8f4ff,24,rx=DEIT,sc=(1,1,1.4)).cubo(.09,.8,.02,-.08,.05,.035,0xffffff,rz=-.5,bv=.005).cubo(.04,.6,.02,.08,-.02,.035,0xffffff,rz=-.5,bv=.005)
    for a in(-1,1):s.tubo([(a*.38,.42,0),(a*.56,.6,0),(a*.5,.8,0)],[.06,.045,.015],0x6a3a8a,6).bola(.05,a*.45,-.36,.02,0xff4ab0,u=8,v=6)
    s.bola(.09,0,.66,.03,0xff4ab0,u=8,v=6).tubo([(0,-.6,0),(0,-.78,0),(0,-1.0,0)],[.07,.05,.07],0x6a3a8a,8)
def caco():
    s=Peca('caco',0);s.em(rx=DEIT);s.perfil([(-.09,-.2),(.11,-.14),(.05,.12),(-.02,.34)],.035,0,0,0,0xd8f4ff,bv=.01);s.fim()
def sino():   # sino gigante, boca em y=0
    s=Peca('sino',0);R_=[(.98,0),(.92,.12),(.72,.35),(.6,.8),(.5,1.15),(.34,1.35),(.12,1.44)]
    for i in range(len(R_)-1):s.cil(R_[i][0],R_[i+1][0],R_[i+1][1]-R_[i][1]+.01,0,(R_[i][1]+R_[i+1][1])/2,0,0xd8a040 if i%2 else 0xc48a30,18)
    s.aro(.96,.07,0,.04,0,OURO,20,5).aro(.6,.04,0,.82,0,OURO,18,4).aro(.68,.03,0,.45,0,OURO,18,4).cil(.02,.03,.6,0,.25,0,FEE,6).bola(.16,0,-.02,0,FEE,u=10,v=8)
    s.aro(.14,.05,0,1.56,0,FER,10,5,rx=DEIT)
    for k in range(4):a=k*pi/2+.4;s.perfil([(0,.2),(-.13,0),(0,-.2),(.13,0)],.05,sin(a)*.6,.62,cos(a)*.6,0xfff0b0,ry=a,bv=.01)
def flecha():
    s=Peca('flecha',0);s.cil(.022,.022,1.1,0,0,0,0xc89a60,6,rx=DEIT).cil(.075,.002,.28,0,0,.66,ACO,4,rx=DEIT,liso=0)
    for k in range(3):a=k/3*2*pi;s.em(rz=a);s.cubo(.012,.12,.3,0,.07,-.45,0x7affa0,bv=.003);s.fim()
def falcao():   # corpo e asa separados (a asa bate)
    s=Peca('falcao',0);s.bola(.17,0,0,0,0xd8e4f4,(1,.95,2.1),10,8).bola(.13,0,.09,.4,0xf4faff,(1,1,1.15),10,8).cil(.05,.004,.17,0,.06,.6,OURO,6,rx=DEIT+.35)
    for a in(-1,1):s.bola(.03,a*.09,.13,.47,0xffb020,u=6,v=4).tubo([(a*.07,-.12,.05),(a*.08,-.26,.1),(a*.08,-.28,.2)],[.03,.025,.012],OURE,5)
    for k in range(5):q=(k-2)*.16;s.em(ry=q);s.perfil([(-.05,0),(.05,0),(.07,.5),(0,.6),(-.07,.5)],.02,0,.01,-.25,0x9ab0d0,rx=-DEIT,bv=.004);s.fim()
    w=Peca('falcao_a',0)
    for k in range(8):
        u=k/7;w.em(x=.12+u*.72,y=.02*(k%2),z=.12-abs(u-.35)*.12,ry=u*.95);L=.42+.34*sin(u*pi*.8+.3);w.perfil([(-.075,0),(.075,0),(.07,L),(0,L+.13),(-.06,L)],.025,0,0,0,0x8aa4cc if k%2 else 0xb8cbe6,rx=-DEIT,bv=.005);w.fim()
    w.tubo([(.05,.02,.08),(.45,.05,.2),(.92,.03,.05)],[.075,.07,.03],0xe8f0fb,6)
def lobo():   # corpo a galope; a pata é peça separada (quadril na origem)
    s=Peca('lobo',0);c,d=0x9ab8e8,0x6a86b8
    s.bola(.3,0,.86,.34,c,(1,1.05,1.25),10,8,liso=0).bola(.25,0,.84,-.3,c,(1,1,1.5),10,8,liso=0).tubo([(0,.98,.5),(0,1.14,.78),(0,1.2,.95)],[.24,.2,.17],c,8,liso=0)
    s.bola(.19,0,1.22,1.0,0xb8d0f6,(1,.95,1.1),9,7,liso=0).cubo(.17,.14,.36,0,1.16,1.26,0xd8e6ff,bv=.04,topo=.8).bola(.045,0,1.21,1.45,0x202838,u=6,v=4)
    for a in(-1,1):s.cil(.08,.004,.24,a*.11,1.43,.92,d,4,rx=-.25,liso=0).bola(.032,a*.09,1.27,1.16,0xffffff,u=6,v=4).cil(.02,.002,.09,a*.055,1.07,1.36,0xffffff,4,rx=pi)
    s.tubo([(0,.92,-.62),(0,1.05,-.92),(0,1.02,-1.28),(0,.92,-1.5)],[.07,.12,.1,.01],0xb8d0f6,7,liso=0)
    for k in range(5):s.cil(.09,.003,.24,0,1.08+.03*k-.02*k*k*.3,.55-k*.2,d,4,rx=-.9,liso=0)
    p=Peca('lobo_p',0);p.tubo([(0,.05,0),(0,-.3,.1),(0,-.56,-.04),(0,-.8,.04)],[.12,.085,.05,.045],c,6,liso=0).bola(.07,0,-.82,.09,0xd8e6ff,(1,.6,1.4),7,5)
def garra():   # três rasgos no ar, no plano xy
    s=Peca('garra',0)
    for i in range(3):
        L=[1.25,1.5,1.2][i];n=9;A=[];B=[]
        for k in range(n):u=k/(n-1)*2-1;w=.13*(1-u*u);x=(i-1)*.52+.34*(1-u*u)-.1*u;A.append((x+w,u*L));B.append((x-w*.5,u*L))
        s.perfil(A+B[::-1],.07,0,0,0,0xfff0d8,rz=.28,bv=0);s.perfil([(x+.05,y*.8) for x,y in A]+[(x+.02,y*.8) for x,y in B[::-1]],.02,0,0,-.06,0xff5a3a,rz=.28,bv=0)
def faca():
    s=Peca('faca',0);s.em(rx=DEIT);s.perfil([(-.07,0),(-.06,.4),(0,.66),(.035,.4),(.035,0)],.035,0,0,0,ACO,bv=.012).cubo(.2,.05,.07,0,0,0,0x7a4aff,bv=.01).cil(.03,.026,.24,0,-.14,0,0x2a2038,6).aro(.05,.014,0,-.31,0,ACE,8,4,rx=DEIT);s.fim()
def guilhotina():   # lâmina pesada, fio em y=0
    s=Peca('guilhotina',0);s.perfil([(-1,.45),(1,0),(1,1.15),(-1,1.15)],.09,0,0,0,0x9aa4b8,bv=.02).perfil([(-1,.45),(1,0),(1,.13),(-1,.58)],.11,0,0,0,0xffffff,bv=.02)
    s.cubo(2.2,.26,.3,0,1.24,0,0x4a2c50,bv=.04)
    for a in(-1,0,1):s.cil(.07,.07,.34,a*.8,1.24,0,OURO,8,rx=DEIT)
    for a in(-1,1):s.corrente([(a*.7,1.36,0),(a*.7,2.6,0)],.09,0x5a5a68)
    s.perfil([(0,1.02),(-.13,.84),(0,.6),(.13,.84)],.14,0,0,0,0xff3a5a,bv=.02)
def meteoro():
    s=Peca('meteoro',0);s.pedra(.7,0,0,0,0x4a3230,d=2,rug=.13)
    for k in range(22):z=(k+.5)/22*2-1;a=k*2.4;q=math.sqrt(1-z*z);s.pedra(.15,q*cos(a)*.62,z*.62,q*sin(a)*.62,0xffb030 if k%3 else 0xff6a1a,rug=.2)
def orbe():
    s=Peca('orbe',0);s.bola(.2,0,0,0,0xffffff,u=12,v=8).aro(.3,.022,0,0,0,OURO,18,4,rx=.5).aro(.3,.022,0,0,0,OURO,18,4,rx=-.5,rz=1.2)
def sol():   # emblema do sol, deitado
    s=Peca('sol',0);s.cil(.62,.62,.05,0,.03,0,0xffe08a,24).aro(.72,.06,0,.04,0,OURO,24,4)
    for k in range(12):a=k/12*2*pi;L=1.25 if k%2 else 1.7;s.em(ry=a);s.perfil([(-.13,.86),(.13,.86),(0,L)],.05,0,.03,0,0xffd860,rx=DEIT,bv=.01);s.fim()
def asa():   # asa de penas (lado +x), aberta no plano xy
    s=Peca('asa',0);s.tubo([(0,0,0),(.45,.55,-.05),(1.05,.85,-.08),(1.6,.75,-.05)],[.09,.11,.09,.03],0xfff6d8,7)
    for r,(n,L,c) in enumerate([(10,1.35,0xfff0c0),(9,.85,0xffffff),(8,.48,0xffe59a)]):
        for k in range(n):
            u=k/(n-1);x=.08+u*1.45;y=.12+.75*sin(min(1,u*1.25)*pi/2)-.02;l=L*(.6+.5*u);s.em(x=x,y=y,z=-.05+r*.05,rz=.15+u*.75);s.perfil([(-.075,0),(.075,0),(.085,-l*.8),(0,-l),(-.06,-l*.82)],.022,0,0,0,c,bv=0);s.fim()
def palma():   # mão aberta, palma para +z
    s=Peca('palma',0);c,d=0xffe9b0,0xffc860;s.cubo(.95,1.0,.3,0,0,0,c,bv=.12,topo=1.08)
    for k,(x,l) in enumerate([(-.38,.72),(-.13,.86),(.13,.82),(.38,.64)]):s.cubo(.21,l*.55,.23,x*1.05,.5+l*.27,0,c,rz=-x*.16,bv=.07).cubo(.19,l*.5,.21,x*1.13,.5+l*.75,.03,c,rz=-x*.16,rx=.12,bv=.07)
    s.cubo(.23,.62,.25,.66,.08,.04,c,rz=-.75,bv=.08).aro(.28,.035,0,0,.17,d,18,4,rx=DEIT).aro(.14,.03,0,0,.18,0xff9a30,14,4,rx=DEIT);s.cil(.3,.36,.4,0,-.66,0,d,10)
def conta():
    s=Peca('conta',0);s.bola(.13,0,0,0,0xff8a3a,u=10,v=8).aro(.12,.022,0,0,0,OURO,12,4)
def mao():   # mão de ossos saindo da terra
    s=Peca('mao',0);s.tubo([(-.06,-.3,0),(-.07,.62,0)],[.06,.05],OSSE,6).tubo([(.07,-.3,0),(.06,.62,0)],[.05,.055],OSSO,6).bola(.12,0,.68,0,OSSO,(1.2,.8,.8),8,6).cubo(.34,.26,.12,0,.84,0,OSSO,bv=.04)
    for k in range(4):
        x=(k-1.5)*.1;P=[(x,.95,0),(x*1.6,1.18,.06),(x*1.8,1.32,.2),(x*1.7,1.32,.38)]
        for i in range(3):s.tubo([P[i],P[i+1]],[.042,.034],OSSO,6)
        for q in P[1:3]:s.bola(.048,*q,OSSE,u=6,v=5)
    s.tubo([(.17,.8,.02),(.32,.95,.14),(.3,1.02,.3)],[.045,.04,.02],OSSO,6)
    for k in range(7):a=k/7*2*pi;s.pedra(.13,sin(a)*.32,.02,cos(a)*.32,0x4a3c34,rug=.25)
def tentaculo():
    s=Peca('tentaculo',0);n=16;P=[];r=[]
    for i in range(n):u=i/(n-1);P.append((.1*sin(u*5),u*2.9,.12*sin(u*3.4)));r.append(.27*(1-u)**.8+.03)
    s.tubo(P,r,0x5a2a8a,9)
    for i in range(1,n-2):u=i/(n-1);s.bola(.085*(1-u)+.02,P[i][0]+(.05 if i%2 else -.05),P[i][1],P[i][2]+r[i]*.92,0xff7ac8,(1,1,.5),7,5)
    for k in range(6):a=k/6*2*pi+.3;s.pedra(.15,sin(a)*.4,.02,cos(a)*.4,0x2a1c38,rug=.25)
def olho():
    s=Peca('olho',0);s.bola(.4,0,0,0,0xf4e6f4,u=14,v=10).cil(.2,.2,.04,0,0,.385,0xc040ff,16,rx=DEIT).cil(.06,.06,.05,0,0,.405,0x120418,10,rx=DEIT,sc=(1,1,2.6))
    s.aro(.385,.075,0,.12,.06,0x4a1a5a,16,6,rx=-.25,a0=0,a1=pi).aro(.385,.075,0,-.12,.06,0x4a1a5a,16,6,rx=.25,a0=0,a1=pi)
    for k in range(7):a=k/7*2*pi;s.tubo([(sin(a)*.25,cos(a)*.25,-.28),(sin(a)*.42,cos(a)*.42,-.55),(sin(a+.4)*.4,cos(a+.4)*.4,-.85),(sin(a+.9)*.5,cos(a+.9)*.5,-1.05)],[.07,.055,.035,.008],0x6a2a86,6)
def nuvem():
    s=Peca('nuvem',0)
    for x,y,z,r in[(0,.1,0,.52),(-.55,0,.08,.4),(.55,.02,-.05,.42),(-.95,-.08,0,.26),(.98,-.08,.02,.27),(.2,.05,.38,.36),(-.25,.02,-.38,.36),(.15,.4,-.02,.34),(-.35,.3,.1,.3)]:s.bola(r,x,y,z,0x5a6a8c if y>.2 else 0x46546f,(1,.78,1),9,7,liso=0,jt=.05)
def besouro():
    s=Peca('besouro',0);s.bola(.2,0,0,-.05,0xc88a3a,(1,.8,1.35),10,8,liso=0).bola(.13,0,0,.25,FER,(1.05,.8,.9),8,6,liso=0).cubo(.03,.03,.5,0,.16,-.05,OURO,bv=.005).tubo([(0,.05,.34),(0,.16,.48),(0,.3,.5)],[.045,.035,.008],OURO,6)
    for a in(-1,1):
        s.bola(.05,a*.08,.04,.33,0xff5030,u=6,v=4).bola(.035,a*.09,.13,-.14,FEE,u=6,v=4).bola(.035,a*.12,.1,.04,FEE,u=6,v=4)
        for k in range(3):s.tubo([(a*.15,-.06,.12-k*.15),(a*.32,-.02,.16-k*.18),(a*.38,-.2,.18-k*.2)],[.022,.018,.01],FEE,4)
    s.cil(.06,.09,.12,0,0,-.36,FER,8,rx=DEIT)
    w=Peca('besouro_a',0);w.perfil([(0,-.04),(.3,-.14),(.58,-.06),(.56,.1),(.25,.12),(0,.05)],.012,0,0,0,0xffe0a0,rx=DEIT,bv=0).tubo([(0,.01,0),(.3,.015,0),(.55,.01,.02)],.012,OURE,4)
def serra():
    s=Peca('serra',0);P=[]
    for k in range(16):a=k/16*2*pi;P+=[(.5*cos(a),.5*sin(a)),(.68*cos(a+.1),.68*sin(a+.1))]
    s.em(rx=DEIT);s.perfil(P,.05,0,0,0,ACO,bv=.012);s.fim();s.aro(.3,.03,0,0,0,ACE,16,4).cil(.13,.13,.14,0,0,0,OURE,8).cil(.06,.06,.18,0,0,0,FEE,6)
    for k in range(5):a=k/5*2*pi;s.cil(.05,.05,.07,sin(a)*.3,0,cos(a)*.3,FEE,8)
def mandibula():   # meia armadilha de urso; dobradiça no eixo x, abre deitada para +z
    s=Peca('mandibula',0);s.aro(1.1,.075,0,0,0,FER,14,6,a0=0,a1=pi)
    for k in range(9):a=(k+.5)/9*pi;s.cil(.1,.004,.42,1.1*cos(a),.22,1.1*sin(a),ACO,4,liso=0)
    b=Peca('mandibula_b',0);b.cubo(2.6,.08,.2,0,.02,0,FEE,bv=.02).cil(.34,.34,.07,0,.05,0,0xb03a2a,14)
    for a in(-1,1):b.cil(.13,.13,.24,a*1.12,.06,0,OURE,8,rx=DEIT)
def cristal():
    s=Peca('cristal',0);s.cil(.1,.13,.3,0,-.15,0,0x8ad8ff,6,liso=0).cil(.13,.002,.46,0,.23,0,0xd8f6ff,6,liso=0).cil(.002,.1,.16,0,-.38,0,0x5ab0f0,6,liso=0).cil(.05,.002,.3,.12,.02,.04,0xffffff,5,rz=-.5,liso=0)
def caveira():
    s=Peca('caveira');cranio(s,olho=0x70ffb0,k=1.5)
for f in(espada,machado,granada,espelho,caco,sino,flecha,falcao,lobo,garra,faca,guilhotina,meteoro,orbe,sol,asa,palma,conta,mao,tentaculo,olho,nuvem,besouro,serra,mandibula,cristal,caveira):f()
if __name__=='__main__':grava('kit_lendarios.json','ferramentas/kits/lendarios.py')
