# Relíquias dos Heróis do Passado (modelos/kit_herois.json): uma história para cada classe, presa nos ossos do esqueleto (ZRL no index.html).
# Medidas em metros no corpo do herói; origem no osso, y para cima, frente em +z. Uso: python3 ferramentas/kits/herois.py
import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from pecas import *
MAD,MAE,OSSO,FER,FEE,FUR,ACO=0x7a5a38,0x4a3420,0xe0d4b4,0x6a5e56,0x3a322e,0x9a5426,0x9a948c
r=random.uniform
def seta(s,x,y,z,rx,ry,q=1,c=0x8a2a22):   # flecha cravada: ponta some no corpo, penas para fora (sai em +z)
    s.em(x,y,z,rx,ry);L=.34*q;s.tubo([(0,0,-.03),(.002,0,L*.5),(0,.002,L)],.0075,MAD,5)
    if q>.7:
        for k in range(3):a=k/3*2*pi+.3;s.em(rz=a);s.perfil([(0,0),(.03,.012),(.032,.075),(0,.085)],.004,0,0,L-.09,c,rx=pi/2,bv=0);s.fim()
    else:s.tubo([(0,0,L),(.012,.006,L+.03)],[.008,.002],0xb08a58,4)
    s.fim()
def folha(s,x,y,z,k,c,rx=0,ry=0,rz=0):s.perfil([(0,0),(.5*k,.35*k),(.45*k,.8*k),(0,1.15*k),(-.45*k,.8*k),(-.5*k,.35*k)],.004,x,y,z,c,rx,ry,rz,bv=0,jt=.12)
def galho(s,P,r0,c,f=0,cf=0x5a8a3a,k=.045):
    n=len(P);s.tubo(P,[r0*(1-.75*i/(n-1)) for i in range(n)],c,5,jt=.08)
    for i in range(f):
        u=(i+.6)/f*(n-1);a=int(u);b=min(n-1,a+1);w=u-a;q=[P[a][j]*(1-w)+P[b][j]*w for j in range(3)];folha(s,*q,k*r(.8,1.25),cf if i%3 else 0x7aa048,r(-1.1,1.1),r(0,6.28),r(-1.4,1.4))
def vela(s,x,y,z,h,rr=.022,c=0xe8dcc0):
    s.cil(rr*1.15,rr,h,x,y+h/2,z,c,8,jt=.05).cil(rr*2,rr*1.1,.016,x,y+.006,z,c,8,jt=.05);
    for k in range(4):a=k*1.6+x*9;s.tubo([(x+cos(a)*rr,y+h*.95,z+sin(a)*rr),(x+cos(a)*rr*1.12,y+h*r(.45,.7),z+sin(a)*rr*1.12)],[.006,.004],0xf2e8d0,4)
    s.cil(.003,.002,.016,x,y+h+.006,z,0x1a1210,4).bola(.011,x,y+h+.028,z,0xffb040,(1,1.9,1),6,5).bola(.006,x,y+h+.024,z,0xfff2a0,(1,1.7,1),5,4)
def flechas():
    s=Peca('flechas');seta(s,.07,.03,.11,-.25,.25);seta(s,-.10,-.06,.1,.12,-.4,.5);seta(s,.13,.07,-.09,.5,2.7,1,0x3a4a7a);seta(s,-.05,-.12,-.1,.1,3.5);seta(s,-.16,.06,.05,-.5,-1.0,1)
def espada():   # lâmina atravessada no peito: cabo nas costas, ponta na frente
    s=Peca('espada');s.em(.03,-.02,0,.32,.16);s.perfil([(-.026,-.36),(-.026,.2),(0,.3),(.026,.2),(.026,-.36)],.012,0,0,0,ACO,rx=pi/2,bv=.004,jt=.08)
    for q in(-.3,-.12,.12,.2):s.perfil([(-.018,0),(-.006,.03),(.014,.02),(.01,-.02)],.014,0,0,q,FUR,rx=pi/2,bv=0)
    s.cubo(.17,.022,.026,0,0,-.37,FUR,bv=.006).cil(.013,.013,.12,0,0,-.44,MAE,7,rx=pi/2).bola(.024,0,0,-.51,FUR,u=7,v=5)
    for a in(-1,1):s.tubo([(a*.02,-.01,-.42),(a*.05,-.1,-.44),(a*.03,-.2,-.42),(a*.06,-.27,-.45)],[.009,.008,.007,.003],0x6a1a1a,4)
    s.fim()
def machado():   # machadinha cravada no ombro
    s=Peca('machado');s.em(.15,.14,-.02,-.5,.4,-.55);s.tubo([(0,-.03,0),(.004,.16,.006),(0,.34,0)],[.013,.012,.015],MAD,6)
    s.perfil([(.01,-.045),(.075,-.075),(.105,-.03),(.108,.02),(.09,.065),(.01,.03)],.022,0,.0,0,FER,ry=pi/2,bv=.006,jt=.1).cubo(.034,.07,.05,0,-.005,-.005,FEE,bv=.006)
    for y in(.24,.27,.3):s.aro(.016,.005,0,y,0,0x8a3a2a,7,4)
    s.fim();s.tubo([(-.13,.09,.09),(-.02,.02,.135),(.1,-.08,.12)],.012,0x2c2622,5)
def ninho():   # ninho com ovos no ombro e trepadeira no peito
    s=Peca('ninho');s.em(-.155,.125,-.01,0,0,.15)
    for k in range(26):a=k*2.4;q=.058+r(-.006,.012);h=r(-.004,.034);s.tubo([(cos(a)*q,h,sin(a)*q),(cos(a+.7)*(q+.006),h+r(-.008,.012),sin(a+.7)*(q+.006)),(cos(a+1.5)*q*1.08,h+r(-.012,.016),sin(a+1.5)*q*1.08)],[.004,.0045,.002],[0x8a6a3e,0x6a4c2a,0xa88a52][k%3],4)
    s.cil(.05,.056,.02,0,.0,0,0x5a4226,9)
    for a in(0,2.1,4.2):s.bola(.018,cos(a)*.022,.022,sin(a)*.022,0xbfe0d8,(1,1.3,1),7,6)
    s.fim();galho(s,[(-.12,.1,.08),(-.05,.03,.13),(.05,-.05,.135),(.12,-.16,.09),(.13,-.28,.02)],.009,0x4a3a22,11,0x5a8a3a,.04)
def cogumelos():
    s=Peca('cogumelos')
    for x,y,z,k,c in[(.15,.12,-.03,1.2,0xb04a2a),(.19,.09,.03,.8,0xc8703a),(.11,.135,.02,.65,0xb04a2a),(-.14,.12,-.05,.9,0xd8a860),(-.18,.095,0,.6,0xc8703a),(.05,.05,-.15,1.1,0xb04a2a),(-.04,-.02,-.16,.8,0xd8a860),(.09,-.06,-.15,.7,0xc8703a)]:
        t=-1.0 if z<-.1 else 0;s.em(x,y,z,t,0,r(-.25,.25),k);s.cil(.013,.01,.06,0,.025,0,0xe8dcc0,7).cil(.042,.034,.012,0,.054,0,0xd8c8a0,10).bola(.042,0,.058,0,c,(1,.62,1),10,6)
        for q in range(5):a=q*1.3;s.bola(.006,cos(a)*.026,.076-(q%2)*.007,sin(a)*.026,0xf4ecd8,(1,.6,1),5,4)
        s.fim()
    for k in range(7):s.pedra(.028,r(-.16,.16),.1+r(-.02,.02),r(-.09,.02),0x5a7a3a,(1.4,.45,1.2),1,.2)
def teia():   # teia do ombro à cabeça, aranha e adaga cravada nas costas
    s=Peca('teia',0);O=Vector((.15,.11,.0));E=[Vector(q) for q in[(.06,.33,-.05),(.0,.24,-.09),(.05,.14,-.13),(.11,.06,-.14),(.2,.03,-.09)]]
    for e in E:s.tubo([O,O.lerp(e,.5)+Vector((0,-.006,0)),e],.0016,0xe8ecf0,3)
    for u in(.3,.52,.74,.93):
        for a,b in zip(E,E[1:]):p,q=O.lerp(a,u),O.lerp(b,u);s.tubo([p,(p+q)/2+(O-(p+q)/2)*.12,q],.0013,0xdce2e8,3)
    s.em(.075,.17,-.1);s.bola(.014,0,0,0,0x1a1418,(1,.8,1.3),7,5).bola(.008,0,0,.018,0x2a2026,u=6,v=4)
    for a in(-1,1):
        for k in range(4):q=(k-1.5)*.5;s.tubo([(0,0,.004*k),(a*.02,.014,q*.02),(a*.034,-.006,q*.036)],.0016,0x1a1418,3)
    s.fim();s.em(-.06,-.02,-.1,.3,2.9);s.perfil([(-.012,0),(-.012,.1),(0,.13),(.012,.1),(.012,0)],.006,0,0,.02,ACO,rx=-pi/2,bv=.002).cubo(.06,.012,.014,0,0,.03,FUR,bv=.003).cil(.009,.01,.08,0,0,.075,0x3a2440,6,rx=pi/2).bola(.013,0,0,.12,FUR,u=6,v=4);s.fim()
def velas():   # velas derretidas nos ombros
    s=Peca('velas')
    for x,z,h in[(.15,-.01,.09),(.185,.02,.05),(.12,.025,.06),(-.15,0,.07),(-.18,-.03,.105),(-.12,-.03,.045)]:vela(s,x,.115-abs(abs(x)-.12)*.35,z,h)
def cranios():   # duas caveirinhas e chaves penduradas no cinto
    s=Peca('cranios')
    for x,z,k in[(.13,.1,.17),(-.14,.08,.14)]:
        s.corrente([(x*.9,.03,z),(x,-.05,z+.012)],.008,FEE);cranio(s.em(x,-.095,z+.012,0,x*2.5),0xd8ccaa,0x9a8a6a,0x40ffa0,k);s.fim()
    s.aro(.022,.004,.0,-.03,.13,FUR,9,4,rx=pi/2)
    for k in(-1,0,1):s.tubo([(k*.008,-.05,.13),(k*.018,-.12,.135)],.004,FER,4).cubo(.016,.008,.005,k*.018+.007,-.115,.135,FER,bv=0)
def hera():   # hera com flores brancas subindo pela armadura
    s=Peca('hera');galho(s,[(.14,-.3,.04),(.1,-.18,.14),(-.02,-.08,.17),(-.12,.03,.13),(-.17,.13,.02),(-.12,.14,-.09)],.009,0x4a4024,15,0x4e8238,.044);galho(s,[(-.1,-.28,.1),(-.02,-.19,.165),(.09,-.05,.155),(.17,.1,.05)],.007,0x4a4024,9,0x4e8238,.038)
    for x,y,z in[(-.03,-.05,.18),(-.14,.06,.13),(.1,-.02,.16),(-.16,.15,.03),(.06,-.17,.165)]:
        s.em(x,y,z,r(-.5,.1),r(-.5,.5))
        for k in range(5):a=k/5*2*pi;s.bola(.013,cos(a)*.016,sin(a)*.016,0,0xf6f2ea,(1,1,.4),6,4)
        s.bola(.008,0,0,.006,0xf0c040,u=6,v=4);s.fim()
def grilhao():   # grilhão arrebentado no pulso
    s=Peca('grilhao');s.em(0,0,0,0,0,pi/2);s.aro(.05,.014,0,-.13,0,FER,12,6,jt=.1).aro(.05,.005,0,-.112,0,FUR,12,4).aro(.05,.005,0,-.148,0,FUR,12,4);s.fim()
    s.corrente([(.13,-.05,0),(.135,-.12,.01),(.125,-.2,0),(.135,-.27,.015)],.014,FER)
def contas():   # rosário de contas grandes e tiras de papel
    s=Peca('contas')
    for k in range(20):
        a=k/20*2*pi;x,z=.115*sin(a),.1*cos(a);y=.13-.1*max(0,cos(a))**1.5+.01*cos(a*2);s.bola(.02 if k%5 else .027,x,y,z*1.35+.02,0x6a3a22 if k%5 else 0xb8923a,u=8,v=6)
    for x,h,ry in[(.03,.17,.1),(-.045,.13,-.2)]:s.perfil([(-.018,0),(.018,0),(.018,-h*.8),(.008,-h),(-.004,-h*.86),(-.018,-h*.95)],.003,x,.02,.175,0xd8c89a,-.08,ry,.06,bv=0).cubo(.004,h*.55,.002,x,.02-h*.42,.179,0x8a2a1a,-.08,ry,.06,bv=0)
def cristais():   # cristais do abismo rasgando ombro e costas
    s=Peca('cristais');
    for x,y,z,h,w,rx,rz in[(.15,.1,-.03,.2,.03,-.2,-.5),(.19,.08,.02,.13,.022,.2,-.9),(.11,.12,-.05,.12,.02,-.4,-.15),(.04,.02,-.12,.24,.032,-1.0,-.2),(-.05,-.05,-.12,.18,.026,-1.2,.3),(.0,-.14,-.12,.12,.02,-1.4,0),(-.15,.1,-.02,.1,.018,-.1,.6)]:
        s.em(x,y,z,rx,0,rz);c=0x8a3ad0 if h<.19 else 0xb060ff;s.cil(w*.75,w,h*.62,0,h*.31,0,c,6,liso=0,jt=.16).cil(w,.001,h*.38,0,h*.81,0,0xd8a0ff,6,liso=0,jt=.12);s.fim()
    for k in range(6):a=k*1.05;s.tubo([(.12+cos(a)*.02,.1,-.04+sin(a)*.02),(.1+cos(a)*.07,.06,-.03+sin(a)*.07),(.08+cos(a)*.1,-.0,-.02+sin(a)*.12)],[.008,.006,.001],0x5a1f72,4)
def raizes():   # raízes e galhos brotando das costas, com folhas
    s=Peca('raizes');C=0x5a452a
    galho(s,[(.02,-.15,-.12),(.06,0,-.16),(.12,.14,-.15),(.2,.27,-.12),(.23,.4,-.15)],.02,C,7,0x6a9a40,.05);galho(s,[(-.02,-.14,-.12),(-.06,.02,-.16),(-.15,.16,-.15),(-.2,.33,-.1)],.018,C,6,0x6a9a40,.05)
    galho(s,[(.12,.14,-.15),(.22,.17,-.1),(.3,.25,-.1)],.011,C,4,0x8ab050,.045);galho(s,[(-.15,.16,-.15),(-.26,.18,-.13),(-.31,.27,-.15)],.01,C,4,0x8ab050,.045);galho(s,[(0,-.1,-.13),(.1,-.12,-.05),(.15,-.16,.06),(.08,-.22,.13)],.012,C);galho(s,[(0,-.05,-.13),(-.12,-.06,-.04),(-.14,-.12,.08),(-.03,-.18,.14)],.012,C)
def caldeira():   # mochila a vapor do sabotador: caldeira amassada, manômetro, engrenagens, antena e cabos
    s=Peca('caldeira');s.em(0,-.03,-.19);s.cil(.085,.085,.24,0,0,0,0x8a5230,12,jt=.09).bola(.085,0,.12,0,0x9a6238,(1,.55,1),12,6,jt=.09).bola(.085,0,-.12,0,0x7a4428,(1,.5,1),12,6)
    for y in(-.09,.09):s.aro(.087,.009,0,y,0,FER,14,5)
    for a in(-1,1):s.tubo([(a*.07,-.08,.03),(a*.13,-.02,.03),(a*.13,.09,.02),(a*.12,.2,-.01),(a*.12,.25,-.01)],[.016,.016,.016,.016,.022],FER,7)
    s.cil(.035,.035,.02,0,.02,-.09,0xc8a050,12,rx=pi/2).cil(.028,.028,.006,0,.02,-.102,0xe8e0c8,12,rx=pi/2).cubo(.004,.024,.003,.005,.027,-.106,0xc02020,rz=-.6,bv=0)
    s.tubo([(.03,.15,0),(.035,.3,-.01),(.03,.44,0)],[.005,.004,.003],ACO,5).bola(.016,.03,.45,0,0xff3a20,u=8,v=6).aro(.03,.003,.032,.36,-.003,ACO,10,4).aro(.022,.003,.031,.4,-.002,ACO,10,4)
    for x,y,k in[(-.055,-.05,.036),(.04,-.07,.026)]:
        s.em(x,y,-.092,pi/2);s.cil(k,k,.012,0,0,0,0xb08838,12)
        for q in range(8):a=q/8*2*pi;s.cubo(k*.34,.012,k*.34,cos(a)*k*1.12,0,sin(a)*k*1.12,0xb08838,ry=-a,bv=0)
        s.cil(k*.3,k*.3,.018,0,0,0,FEE,6);s.fim()
    s.fim();s.tubo([(.08,-.1,-.17),(.2,-.13,-.1),(.22,-.05,.03),(.17,.08,.07)],.009,0xa02a20,5).tubo([(-.08,-.1,-.17),(-.2,-.16,-.08),(-.19,-.2,.06),(-.08,-.22,.13)],.009,0x2a5a8a,5)
def armadilha():   # armadilha de urso fechada na canela, com corrente arrebentada
    s=Peca('armadilha');s.em(0,-.2,0)
    for a in(-1,1):
        s.em(0,0,0,a*.5);s.aro(.085,.009,0,0,0,FER,12,5,sc=(1,1,1),a0=0 if a>0 else pi,a1=pi if a>0 else 2*pi,jt=.1)
        for k in range(6):q=(k+.5)/6*pi+(0 if a>0 else pi);s.cil(.009,.001,.034,cos(q)*.074,-a*.0+.0,sin(q)*.074,ACO,4,rz=pi/2*(1 if cos(q)>0 else -1),liso=0)
        s.fim()
    for a in(-1,1):s.cubo(.05,.014,.03,a*.1,0,0,FUR,bv=.004)
    s.corrente([(.12,0,0),(.15,-.06,.02),(.14,-.13,.05),(.17,-.17,.09)],.013,FER);s.fim()
for f in(flechas,espada,machado,ninho,cogumelos,teia,velas,cranios,hera,grilhao,contas,cristais,raizes,caldeira,armadilha):f()
grava('kit_herois.json','ferramentas/kits/herois.py')
