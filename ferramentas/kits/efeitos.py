# Peças 3D dos efeitos dos itens normais e das habilidades do nível 100 (modelos/kit_efeitos.json), feitas do zero no Blender (pip install bpy).
# Convenção: o que voa ou gira aponta para +z; o que sai do chão nasce em y=0; o que cai tem a ponta em y=0. Uso: python3 ferramentas/kits/efeitos.py
import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from pecas import *
OURO,OURE,ACO,ACE,FER,FEE,MAD,OSSO,OSSE=0xffc94a,0xb87a24,0xe4ecf6,0x8f9cb0,0x5a626e,0x343a44,0x7a5230,0xf2ead2,0xb8a888
DEIT=pi/2
def escudo():   # escudo de cavaleiro em pé, frente em +z, centro na origem
    s=Peca('escudo',0);P=[(-.42,.5),(-.44,-.02),(-.26,-.38),(0,-.62),(.26,-.38),(.44,-.02),(.42,.5),(0,.6)][::-1]
    s.perfil(P,.1,0,0,0,ACE,bv=.03).perfil([(x*.82,y*.82) for x,y in P],.1,0,0,.045,0x4a86d8,bv=.03).perfil([(-.05,.42),(-.05,-.42),(.05,-.42),(.05,.42)][::-1],.06,0,0,.1,OURO,bv=.01).cubo(.6,.1,.06,0,.12,.1,OURO,bv=.01).bola(.1,0,.12,.13,OURO,(1,1,.6),8,6)
def lanca():   # lança de guerra deitada
    s=Peca('lanca',0);s.em(rx=DEIT);s.cil(.035,.045,2.0,0,-.2,0,MAD,7).perfil([(-.13,.86),(0,1.55),(.13,.86),(0,.72)][::-1],.06,0,0,0,ACO,bv=.015).aro(.06,.022,0,.74,0,OURO,10,4).cil(.02,.13,.34,0,-.02,0,0xb03a2a,8).aro(.05,.02,0,-1.15,0,OURE,8,4);s.fim()
def martelo():   # martelo de cabeça para baixo: a face que bate fica em y=0
    s=Peca('martelo',0);s.cil(.05,.055,1.5,0,1.15,0,MAD,7).cubo(.95,.46,.5,0,.25,0,ACE,bv=.07).cubo(.2,.52,.56,0,.25,0,OURO,bv=.04).cubo(.1,.4,.44,-.5,.25,0,ACO,bv=.03).cubo(.1,.4,.44,.5,.25,0,ACO,bv=.03).bola(.08,0,1.94,0,OURO,u=8,v=6)
def punho():   # punho de pedra que desce fechado
    s=Peca('punho',0);c,d=0x9a9082,0x746a5e;s.cubo(.8,.62,.66,0,.5,0,c,bv=.12,rug=.02)
    for k in range(4):s.cubo(.19,.36,.3,-.3+k*.2,.2,.24,c if k%2 else 0xa89e90,bv=.06,rug=.01)
    s.cubo(.22,.34,.42,.44,.42,.16,d,rz=.2,bv=.07).cil(.26,.34,.9,0,1.15,0,d,8,liso=0).aro(.3,.05,0,.92,0,OURO,12,4)
def pe():   # pé de estátua (Coração do Titã)
    s=Peca('pe',0);c,d=0xa89c8a,0x7c7264;s.cubo(.62,.34,1.2,0,.17,.12,c,bv=.1,topo=.88).cil(.27,.34,1.2,0,.85,-.24,c,9,liso=0).aro(.33,.07,0,1.1,-.24,OURO,14,5)
    for k in range(5):s.cubo(.12,.18,.24,-.25+k*.125,.1,.78-abs(k-1)*.03,d if k%2 else c,bv=.04)
def espinho():   # moita de espinhos
    s=Peca('espinho',0)
    for k in range(7):a=k/7*2*pi+.3;r=.16 if k else 0;h=.95 if not k else .6+.12*(k%3);s.cil(.12,.004,h,sin(a)*r*1.4,h*.42,cos(a)*r*1.4,0xc8d0dc if k%2 else 0x9aa4b4,5,rx=cos(a)*.42*(k>0),rz=-sin(a)*.42*(k>0),liso=0)
    for k in range(5):a=k/5*2*pi;s.pedra(.13,sin(a)*.3,.02,cos(a)*.3,0x4a4038,rug=.25)
def raiz():   # raízes que se enrolam para cima
    s=Peca('raiz',0)
    for k in range(4):
        a=k/4*2*pi;P=[(sin(a+u*2.4)*(.42-.3*u),u*1.25,cos(a+u*2.4)*(.42-.3*u)) for u in [i/7 for i in range(8)]];s.tubo(P,[.1*(1-i/8)+.012 for i in range(8)],0x6a4a2a if k%2 else 0x7c5a34,6)
        for i in(3,5,6):x,y,z=P[i];s.perfil([(0,-.02),(.1,.07),(0,.24),(-.1,.07)],.02,x*1.3,y,z*1.3,0x6ad05a if i%2 else 0x9af07a,ry=a+i,rx=.5,bv=0)
    for k in range(5):a=k/5*2*pi;s.pedra(.12,sin(a)*.42,.02,cos(a)*.42,0x5a4636,rug=.25)
def gelo():   # estacas de gelo
    s=Peca('gelo',0)
    for k in range(6):a=k/6*2*pi;h=[1.25,.8,.65,.9,.6,.75][k];r=.22 if k else 0;s.cil(.15,.004,h,sin(a)*r,h*.45,cos(a)*r,0xd8f6ff if k%2==0 else 0x8ad8ff,6,rx=cos(a)*.34*(k>0),rz=-sin(a)*.34*(k>0),liso=0)
    s.cil(.5,.42,.06,0,.02,0,0xb8ecff,9,liso=0)
def moeda():
    s=Peca('moeda',0);s.cil(.24,.24,.06,0,0,0,OURO,16,bv=.015).aro(.21,.025,0,.03,0,0xffe89a,16,4).aro(.21,.025,0,-.03,0,0xffe89a,16,4)
    for y in(.035,-.035):s.perfil([(0,.11),(-.09,0),(0,-.11),(.09,0)],.02,0,y,0,OURE,rx=DEIT,bv=0)
def engrenagem():   # deitada
    s=Peca('engrenagem',0);P=[]
    for k in range(10):a=k/10*2*pi;w=.13;P+=[(.36*cos(a-w*1.5),.36*sin(a-w*1.5)),(.5*cos(a-w),.5*sin(a-w)),(.5*cos(a+w),.5*sin(a+w)),(.36*cos(a+w*1.5),.36*sin(a+w*1.5))]
    s.em(rx=DEIT);s.perfil(P,.12,0,0,0,OURE,bv=.015);s.fim();s.aro(.25,.045,0,.03,0,OURO,16,4).cil(.1,.1,.2,0,0,0,FER,8)
    for k in range(3):a=k/3*pi;s.cubo(.5,.14,.07,0,0,0,OURO,ry=a,bv=.01)
def frasco():
    s=Peca('frasco',0);s.bola(.2,0,0,0,0x8aff6a,(1,.95,1),10,8).cil(.07,.07,.2,0,.24,0,0xd8f0e0,8).aro(.08,.02,0,.33,0,0xe8fff0,10,4).cil(.06,.05,.1,0,.38,0,MAD,7).aro(.13,.02,0,.13,0,OURE,12,4)
    for k in range(4):a=k*1.7;s.bola(.045,sin(a)*.17,-.02+.05*(k%2),cos(a)*.17,0xe0ff9a,u=6,v=4)
def estrela():   # estrela de arremesso, deitada
    s=Peca('estrela',0);P=[]
    for k in range(4):a=k/4*2*pi;P+=[(.42*cos(a),.42*sin(a)),(.12*cos(a+.95),.12*sin(a+.95))]
    s.em(rx=DEIT);s.perfil(P,.05,0,0,0,ACO,bv=.012);s.fim();s.aro(.07,.022,0,0,0,FEE,10,4)
def ponteiro():   # ponteiro de relógio deitado, eixo na origem
    s=Peca('ponteiro',0);s.em(rx=DEIT);s.perfil([(-.06,0),(-.09,1.3),(-.2,1.5),(0,2.1),(.2,1.5),(.09,1.3),(.06,0)][::-1],.06,0,0,0,OURO,bv=.015).aro(.17,.035,0,1.5,0,0xffe89a,12,4,rx=DEIT);s.fim();s.cil(.16,.16,.12,0,0,0,OURE,12)
def pagina():
    s=Peca('pagina',0);s.cubo(.34,.014,.44,0,0,0,0xf6ecd0,bv=.003)
    for k in range(4):s.cubo(.24,.02,.022,0,0,.13-k*.085,0x7a5ad0 if k else 0xc03a5a,bv=0)
def capa():   # metade de um livro (dobradiça no eixo x, abre para +z, dentes na borda)
    s=Peca('capa',0);s.cubo(1.0,.09,.8,0,-.05,.42,0x6a2a4a,bv=.03).cubo(.9,.13,.7,0,.05,.42,0xf0e4c4,bv=.02)
    for x in(-.42,.42):s.cubo(.14,.11,.14,x,-.05,.74,OURO,bv=.02)
    for k in range(5):s.cil(.06,.003,.2,-.34+k*.17,.2,.72,0xffffff,4,liso=0)
def presa():   # arcada com presas (dobradiça no eixo x, abre para +z)
    s=Peca('presa',0);s.aro(.62,.09,0,0,0,0xa03044,12,5,a0=0,a1=pi)
    for k in range(7):a=(k+.5)/7*pi;L=.52 if k in(1,5) else .28;s.cil(.075,.004,L,.62*cos(a),L*.45,.62*sin(a),0xfff6e4,5,liso=0)
def gota():
    s=Peca('gota',0);s.bola(.12,0,0,.02,0xe02038,(1,1,1.05),9,7).cil(.1,.002,.24,0,0,-.15,0xe02038,9,rx=-DEIT).bola(.03,.04,.06,.06,0xffb0b8,u=5,v=4)
def estandarte():
    s=Peca('estandarte',0);s.cil(.05,.045,2.4,0,1.2,0,MAD,7).cil(.09,.002,.3,0,2.52,0,OURO,6).cubo(1.0,.07,.07,0,2.25,0,OURE,bv=.015).perfil([(-.42,2.22),(-.42,1.05),(-.21,.86),(0,1.05),(.21,.86),(.42,1.05),(.42,2.22)],.05,0,0,.05,0xc8342a,bv=.01).perfil([(0,1.95),(-.2,1.62),(0,1.3),(.2,1.62)],.04,0,0,.09,OURO,bv=.01)
    for k in range(4):a=k/4*2*pi;s.pedra(.13,sin(a)*.12,.03,cos(a)*.12,0x5a4e44,rug=.2)
def totem():
    s=Peca('totem',0)
    for i,c in enumerate((0x9a5a34,0xb87040,0x8a4a2c)):
        y=.32+i*.52;s.cil(.29-i*.03,.27-i*.03,.5,0,y,0,c,8,liso=0)
        for a in(-1,1):s.bola(.06,a*.11,y+.07,.24-i*.03,0x7ff0ff,(1,1,.6),7,5)
        s.cubo(.22,.07,.08,0,y-.11,.25-i*.03,0xffe0a0,bv=.015)
    s.perfil([(-.7,1.75),(-.2,1.5),(.2,1.5),(.7,1.75),(.2,1.32),(-.2,1.32)][::-1],.08,0,0,-.05,0x3aa0b0,bv=.02).cil(.24,.1,.24,0,1.72,0,0xffc94a,8,liso=0)
def ima():   # ímã em pé, pontas para cima
    s=Peca('ima',0);s.em(y=.62,rx=-DEIT);s.aro(.42,.15,0,0,0,0xd03a34,14,6,a0=0,a1=pi);s.fim()
    for a in(-1,1):s.cubo(.28,.3,.28,a*.42,.76,0,0xd03a34,bv=.04).cubo(.29,.2,.29,a*.42,1.0,0,ACO,bv=.04)
def bigorna():   # base em y=0
    s=Peca('bigorna',0);s.cubo(.7,.18,.5,0,.09,0,FEE,bv=.04).cubo(.36,.3,.3,0,.32,0,FER,bv=.04).cubo(.95,.26,.44,0,.6,0,FER,bv=.05).cil(.2,.01,.5,.7,.62,0,FER,8,rz=-DEIT).cubo(.9,.03,.38,0,.74,0,ACE,bv=.01)
def mascara():   # máscara de bico, frente em +z
    s=Peca('mascara',0);s.bola(.42,0,0,0,0xe8dcc0,(.85,1.1,.5),10,8,liso=0).cil(.13,.01,.62,0,-.12,.38,0xc8b48a,7,rx=DEIT+.35,liso=0)
    for a in(-1,1):s.bola(.1,a*.16,.08,.17,0x1a1020,(1,.8,.5),8,6).bola(.04,a*.16,.08,.22,0xb060ff,u=6,v=4).perfil([(0,0),(a*.12,.42),(a*.34,.62),(a*.2,.1)] if a<0 else [(0,0),(.2,.1),(.34,.62),(.12,.42)],.05,a*.2,.28,0,0x5a2a7a,bv=.01)
    s.cubo(.5,.07,.08,0,.24,.18,0x5a2a7a,bv=.02)
def lua():   # lâmina em meia-lua, deitada, gume em +z
    s=Peca('lua',0);A=[];B=[]
    for k in range(11):a=pi*(.08+.84*k/10);A.append((cos(a),sin(a)));B.append((cos(a)*.86,sin(a)*.62-.02))
    s.em(rx=DEIT,z=-.5);s.perfil(A+B[::-1],.06,0,0,0,0xffffff,bv=.01);s.fim()
def elo():   # dois elos de corrente ao longo de z
    s=Peca('elo',0);s.aro(.13,.04,0,0,-.13,0xa8b2c0,10,5,sc=(.8,1,1.3)).aro(.13,.04,0,0,.13,0x8a94a4,10,5,rz=DEIT,sc=(.8,1,1.3))
def nota():   # nota musical em pé
    s=Peca('nota',0);s.bola(.13,-.06,-.2,0,0xbfd4ff,(1.25,.85,.6),9,7,rz=.4).cubo(.045,.62,.05,.08,.1,0,0xe8f0ff,bv=.01).perfil([(.08,.42),(.34,.2),(.3,.02),(.08,.22)][::-1],.05,0,0,0,0x8ab4ff,bv=.01)
def fragmento():   # pedra pontuda da rachadura
    s=Peca('fragmento',0);s.cil(.3,.03,.9,0,.36,0,0x8a7864,5,rx=.22,liso=0,jt=.08).cil(.2,.02,.6,.24,.22,.06,0x6e5e4e,5,rz=-.4,liso=0,jt=.08).pedra(.17,-.24,.05,.05,0x5a4c40,rug=.25)
# as peças pequenas que já existem no kit dos lendários ganham uma cópia aqui: assim os itens normais não precisam baixar aquele kit
import lendarios as LN
COP=('espada','machado','flecha','faca','caco','lobo','lobo_p','garra','palma','conta','caveira','mao','cristal','guilhotina','sino','meteoro','orbe','granada','falcao','falcao_a')
NOV=[escudo,lanca,martelo,punho,pe,espinho,raiz,gelo,moeda,engrenagem,frasco,estrela,ponteiro,pagina,capa,presa,gota,estandarte,totem,ima,bigorna,mascara,lua,elo,nota,fragmento]
def trem():   # locomotiva a vapor (nível 100 do Maquinista), comprida em z, trilho em y=0; a roda é peça separada
    s=Peca('trem',0);P,D=0x2e343e,0x454d5a
    s.cubo(1.7,.24,5.6,0,.72,0,D,bv=.05).cil(.72,.72,3.5,0,1.55,.75,P,16,rx=DEIT).cil(.76,.76,.16,0,1.55,2.5,OURE,16,rx=DEIT).cil(.6,.6,.1,0,1.55,2.62,FER,16,rx=DEIT).cil(.2,.26,.2,0,1.55,2.74,0xfff0b0,12,rx=DEIT)
    for z in(-.7,.4,1.5):s.aro(.735,.045,0,1.55,z,OURO,18,4,rx=DEIT)
    s.cil(.2,.17,.7,0,2.5,1.9,P,10).cil(.2,.36,.3,0,2.95,1.9,OURE,10).cil(.24,.2,.34,0,2.35,.7,OURO,10).bola(.24,0,2.52,.7,OURO,(1,.7,1),10,6).cil(.13,.13,.3,0,2.3,-.2,OURE,8)
    s.cubo(1.7,1.3,1.5,0,1.5,-1.85,0x9a2f28,bv=.05).cubo(2.0,.14,1.9,0,2.72,-1.85,P,bv=.04)
    for a in(-1,1):
        for z in(-1.2,-2.5):s.cubo(.12,.6,.12,a*.78,2.42,z,0x9a2f28,bv=.02)
        s.cubo(.05,.5,1.0,a*.86,1.6,-1.85,OURO,bv=.02).cil(.1,.12,.16,a*.5,1.0,2.95,0xffd880,10,rx=DEIT).tubo([(a*.78,1.95,2.2),(a*.8,1.98,.5),(a*.78,1.95,-1.0)],.035,OURO,5).cubo(.1,.1,3.2,a*.98,.52,.3,ACE,bv=.02)
    s.em(z=2.8);s.perfil([(-.95,.0),(-.55,.7),(.55,.7),(.95,0)][::-1],.12,0,.05,.12,0xb03a2a,rx=-.35,bv=.03)
    for k in range(5):x=(k-2)*.34;s.tubo([(x*.55,.68,.05),(x,.08,.5)],.05,ACE,5)
    s.fim()
    w=Peca('trem_r',0);w.aro(.46,.07,0,0,0,FER,18,5,rz=DEIT).cil(.11,.11,.16,0,0,0,OURO,8,rz=DEIT)
    for k in range(4):w.cubo(.07,.86,.07,0,0,0,0x9a2f28,rx=k*pi/4,bv=.01)
def torre():   # escudo-muralha (nível 100 do Guardião), nasce do chão, frente em +z
    s=Peca('torre',0);P=[(-.8,0),(-.8,2.1),(-.4,2.5),(.4,2.5),(.8,2.1),(.8,0)][::-1]
    s.perfil(P,.2,0,0,0,ACE,bv=.04).perfil([(x*.84,.14+y*.88) for x,y in P],.18,0,0,.07,0x3a6ab8,bv=.03).perfil([(-.09,.2),(-.09,2.3),(.09,2.3),(.09,.2)][::-1],.1,0,0,.16,OURO,bv=.02).cubo(1.3,.18,.1,0,1.55,.16,OURO,bv=.02).bola(.2,0,1.55,.2,0xfff0b0,(1,1,.6),10,7)
    for x in(-.7,.7):
        for y in(.3,1.0,1.8):s.bola(.06,x,y,.1,OURO,u=6,v=4)
NOV+=[trem,torre]
def gera():
    G={k:KIT[k] for k in COP};KIT.clear();KIT.update(G)
    for f in NOV:f()
if __name__=='__main__':gera();grava('kit_efeitos.json','ferramentas/kits/efeitos.py')
