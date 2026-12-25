# Poderes raros que caem dos inimigos (modelos/kit_poderes.json), feitos do zero no Blender (pip install bpy). Cada peça cabe numa bola de ~1 m, centrada em y=0.
# Uso: python3 ferramentas/kits/poderes.py
import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from pecas import *
OURO,OURE,ACO,ACE,OSSO,OSSE=0xffc94a,0xc88a28,0xdfe6f0,0x8f9cb0,0xf2ead2,0xb8a888
def gira(p):return [(x,y) for x,y in p]
def golpe():   # adaga apontada para baixo
    s=Peca('golpe',0);s.em(rz=.55)
    s.perfil([(-.13,.12),(-.12,-.34),(0,-.62),(0,.12)],.09,0,0,0,0xff5a4a,bv=.025).perfil([(0,.12),(0,-.62),(.12,-.34),(.13,.12)],.09,0,0,0,0xffb0a0,bv=.025)
    s.cubo(.52,.1,.16,0,.16,0,OURO,bv=.03).bola(.075,-.27,.16,0,OURE).bola(.075,.27,.16,0,OURE)
    s.cil(.055,.05,.26,0,.33,0,0x5a2030,8).aro(.056,.014,0,.28,0,OURO,8,4).aro(.056,.014,0,.36,0,OURO,8,4).bola(.085,0,.5,0,0xff3040,u=8,v=6);s.fim()
def pontos():   # estrela
    s=Peca('pontos',0);P=[]
    for k in range(10):r=.56 if k%2==0 else .25;a=pi/2+k*pi/5;P.append((r*cos(a),r*sin(a)))
    s.perfil(P,.16,0,0,0,OURO,bv=.06)
    s.perfil([(x*.62,y*.62) for x,y in P],.24,0,0,0,0xfff0a0,bv=.04)
def tempo():   # ampulheta
    s=Peca('tempo',0);M=0xb07a3c
    for q in(-1,1):s.cil(.36,.36,.09,0,q*.5,0,M,12,bv=.02).cil(.28,.28,.05,0,q*.43,0,OURO,12)
    s.cil(.25,.045,.38,0,-.2,0,0xa8e4ff,12).cil(.045,.25,.38,0,.2,0,0xc8f0ff,12).cil(.26,.06,.2,0,-.31,0,0xffd070,12)
    for k in range(3):a=k/3*2*pi+.4;s.tubo([(sin(a)*.31,-.47,cos(a)*.31),(sin(a)*.27,0,cos(a)*.27),(sin(a)*.31,.47,cos(a)*.31)],.032,OURE,6)
def cranio(s,c=OSSO,e=OSSE,olho=0x201018,k=1):
    """caveira: crânio, testa, maçãs do rosto, órbitas fundas com brilho, nariz, dentes e queixo; rosto em +z"""
    s.em(k=k).bola(.32,0,.15,-.08,c,(.98,.86,1.12),11,8,liso=0,jt=.05).cubo(.5,.13,.16,0,.13,.2,c,bv=.05).cubo(.3,.34,.2,0,-.08,.17,c,bv=.05,topo=1.25)
    for a in(-1,1):
        s.cubo(.2,.12,.18,a*.2,-.08,.17,c,ry=a*.5,bv=.04).bola(.105,a*.135,.02,.255,0x140c10,(1.05,1,.5),8,6,liso=0).bola(.045,a*.135,.02,.31,olho,(1,1,.6),8,6)
        s.cubo(.2,.055,.08,a*.14,.115,.29,e,rz=a*.32,bv=.02).cubo(.07,.26,.14,a*.19,-.24,.04,e,rz=a*-.12,bv=.03)
    s.cubo(.075,.1,.05,0,-.085,.27,0x140c10,bv=.012,topo=.25).cubo(.3,.11,.2,0,-.375,.13,e,bv=.045,topo=1.1)
    for i in range(5):s.cubo(.044,.07,.05,-.1+i*.05,-.235,.25,0xf6eccc,bv=.01).cubo(.04,.055,.05,-.1+i*.05,-.31,.225,0xe6d8b0,bv=.01)
    return s.fim()
def pacto():   # caveira com chifres
    s=Peca('pacto');cranio(s,0x8a78a0,0x5c4a78,0xffd040,1)
    for a in(-1,1):s.tubo([(a*.22,.25,-.02),(a*.44,.33,0),(a*.58,.54,.06),(a*.5,.84,.16)],[.105,.095,.06,.008],0x2c2034,7).aro(.112,.022,a*.32,.285,-.01,OURE,8,4,rz=a*-1.25)
def tempestade():   # raio
    s=Peca('tempestade',0);P=[(.1,.62),(-.32,-.04),(-.05,-.04),(-.17,-.62),(.33,.12),(.05,.12),(.3,.62)]
    s.perfil(P,.18,0,0,0,0x58c8ff,bv=.04);s.perfil([(x*.62+.005,y*.66) for x,y in P],.27,0,0,0,0xf0fcff,bv=.02)
def discordia():   # máscara de duas caras
    s=Peca('discordia',0)
    for a,c,d in((-1,0xff5a8a,0xb0285a),(1,0x8a6aff,0x4a30b0)):
        P=[(0,.5),(a*.3,.44),(a*.44,.2),(a*.4,-.14),(a*.22,-.42),(0,-.56)];P=P if a<0 else P[::-1]
        s.perfil(P,.16,0,0,0,c,bv=.05);s.cubo(.2,.075,.06,a*.2,.12,.085,0x180818,rz=a*(.3),bv=.02).cubo(.24,.05,.07,a*.2,.24,.09,d,rz=a*.3,bv=.015)
        s.tubo([(0,-.24,.1),(a*.12,-.24+a*.03,.1),(a*.22,-.22+a*.1,.08)],.026,0x180818,6)
        s.tubo([(a*.38,.34,0),(a*.56,.52,0),(a*.66,.36,0)],[.07,.05,.03],d,6).bola(.075,a*.67,.31,0,OURO,u=8,v=6)
def redemoinho():   # funil de vento
    s=Peca('redemoinho',0);n=74;P=[];r=[]
    for i in range(n):
        u=i/(n-1);a=u*4.2*2*pi;q=.05+.5*u**1.25;P.append((sin(a)*q,-.58+1.1*u,cos(a)*q));r.append(.03+.075*u)
    s.tubo(P,r,0x9adfd0,6);s.bola(.09,0,-.6,0,0xe8fff8,u=8,v=6)
    for k in range(4):a=k*1.7;s.pedra(.06,sin(a)*(.34+.07*k),-.15+.17*k,cos(a)*(.34+.07*k),0xd8c090)
def limites():   # símbolo do infinito
    s=Peca('limites',0);n=40;P=[]
    for i in range(n+1):a=i/n*2*pi;d=1+sin(a)**2;P.append((.62*cos(a)/d,.72*sin(a)*cos(a)/d*1.15,.05*sin(a)))
    s.tubo(P,.085,0xffe27a,8);s.tubo([(x,y,z+.055) for x,y,z in P],.04,0xffffff,6)
def fonte():   # cálice com água
    s=Peca('fonte',0);s.cil(.3,.24,.08,0,-.54,0,OURE,12,bv=.02).cil(.12,.06,.16,0,-.43,0,OURO,10).bola(.1,0,-.3,0,OURO,u=10,v=6).cil(.06,.12,.14,0,-.2,0,OURO,10)
    s.cil(.14,.38,.4,0,.05,0,OURO,14).aro(.38,.035,0,.25,0,0xffe9a0,14,5).cil(.35,.35,.05,0,.23,0,0x4af08a,14)
    for k in range(4):a=k*pi/2+.4;s.bola(.055,sin(a)*.3,.08,cos(a)*.3,0x3ae07a,u=8,v=6)
    s.cubo(.12,.4,.12,0,.5,0,0x7affa8,bv=.03).cubo(.4,.12,.12,0,.5,0,0x7affa8,bv=.03)
def colheita():   # foice
    s=Peca('colheita',0);s.em(rz=-.35);s.tubo([(0,-.72,0),(.02,-.2,0),(-.02,.3,0),(0,.62,0)],[.045,.04,.045,.05],0x7a5230,7)
    s.aro(.055,.018,0,.42,0,OURO,8,4).aro(.055,.018,0,.54,0,OURO,8,4).cubo(.16,.07,.08,.09,-.1,0,0x7a5230,bv=.02)
    F=[];n=9
    for i in range(n):a=.15+i/(n-1)*2.0;F.append((-.02-.72*sin(a)*.98,.0+.62*cos(a)))
    D=[]
    for i in range(n):u=i/(n-1);a=.15+u*2.0;q=.72-.24*(1-u)**.7;D.append((-.02-q*sin(a)*.98,-.03*(1-u)+(.62-.2*(1-u)**.7)*cos(a)))
    s.perfil([(0,.64)]+F+D[::-1]+[(0,.42)],.06,0,0,0,0xd8ffc0,bv=.012);s.fim()
def ronda():cranio(Peca('ronda'),0xd9caa2,0xb09a70,0x30ff9a)
def fechado():   # escudo com cruz de brilho
    s=Peca('fechado',0);P=[(-.46,.46),(0,.56),(.46,.46),(.44,-.06),(.26,-.4),(0,-.62),(-.26,-.4),(-.44,-.06)][::-1]
    s.perfil(P,.14,0,0,0,OURE,bv=.05);s.perfil([(x*.84,y*.84) for x,y in P],.22,0,0,0,0x4a8aff,bv=.03)
    s.cubo(.12,.72,.1,0,-.02,.1,OURO,bv=.02).cubo(.6,.12,.1,0,.12,.1,OURO,bv=.02).bola(.12,0,.12,.14,0xffffff,u=10,v=6)
golpe();pontos();tempo();pacto();tempestade();discordia();redemoinho();limites();fonte();colheita();ronda();fechado()
grava('kit_poderes.json','poderes.py')
