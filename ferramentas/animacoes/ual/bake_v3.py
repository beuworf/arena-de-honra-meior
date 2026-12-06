# clipes novos (UAL 1/2 + KayKit) prontos para modelos/animacoes2.json: só os ossos principais, laços fechados e poses seguradas
import json,sys,os,base64,numpy as np
# uso: python3 bake_v3.py <pasta dos .glb> <saida.json> <kaykit convertido (saída do converter.js com ../kaykit.json)>
D=sys.argv[1]; sys.path.insert(0,D); sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from bake2 import conv,BL
from bake_final_lib import cat,fast
CORE=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','lista.json')))['B']
U1,U2='ual1.glb','ual2.glb'
def cut(p,t0,t1=None):
    q,h,d=p;a=int(round(t0*30));e=len(q) if t1 is None else int(round(t1*30))+1;q=q[a:e];h=h[a:e];return q,h,(len(q)-1)/30
def nl(a,b,f):
    s=np.sign(np.sum(a*b,axis=-1,keepdims=True));s[s==0]=1;r=a*(1-f)+b*s*f;return r/np.linalg.norm(r,axis=-1,keepdims=True)
def close(p,tb=.3):  # fecha o laço: volta suave do último quadro ao primeiro
    q,h,d=p;n=max(2,int(tb*30));f=np.linspace(0,1,n+1)[1:]
    qq=np.stack([nl(q[-1],q[0],x) for x in f]);hh=np.stack([h[-1]*(1-x)+h[0]*x for x in f])
    q=np.concatenate([q,qq]);h=np.concatenate([h,hh])
    for i in range(1,len(q)):
        sg=np.sum(q[i]*q[i-1],axis=1)<0;q[i][sg]*=-1
    return q,h,(len(q)-1)/30
def hold(p,t,dur):
    q,h,d=p;i=int(round(t*30));n=int(dur*30)+1;return np.repeat(q[i:i+1],n,0),np.repeat(h[i:i+1],n,0),(n-1)/30
C={}
def put(k,p,once,imp=None,bl=BL):
    q,h,d=p;idx=[bl.index(b) for b in CORE];q=q[:,idx]
    c={'d':round(d,4),'n':len(q),'o':1 if once else 0,'b':CORE,'q':base64.b64encode(np.round(q*32767).astype('<i2').tobytes()).decode(),'h':base64.b64encode(h.astype('<f4').tobytes()).decode()}
    if imp:c['i']=imp
    C[k]=c
put('uSwDash',conv(U2,'Sword_Dash'),1,[.1,.5])
put('uShBreak',conv(U2,'Idle_Shield_Break'),1);put('uKnock',conv(U2,'Hit_Knockback'),1);put('uHitH',conv(U1,'Hit_Head'),1)
put('uNjStart',conv(U2,'NinjaJump_Start'),1);put('uNjAir',conv(U2,'NinjaJump_Idle_Loop'),0);put('uNjLand',conv(U2,'NinjaJump_Land'),1);put('uJumpS',conv(U1,'Jump_Start'),1)
put('uSlide',cat(cut(conv(U2,'Slide_Start'),.15),cut(conv(U2,'Slide_Loop'),0,.25),conv(U2,'Slide_Exit')),1)
put('uChan',conv(U1,'Spell_Simple_Idle_Loop'),0)
put('uPointF',hold(conv(U1,'Pistol_Aim_Neutral',mirror=False),.1,.9),1);put('uPointD',hold(conv(U1,'Pistol_Aim_Down',mirror=False),.1,.9),1);put('uAimUp',hold(conv(U1,'Pistol_Aim_Up',mirror=False),.1,.45),1)
put('uReload',conv(U1,'Pistol_Reload',mirror=False),1)
for k,f,nm,o in [('uYes',U2,'Yes',1),('uNo',U2,'Idle_No_Loop',1),('uFold',U2,'Idle_FoldArms_Loop',0),('uDance',U1,'Dance_Loop',1),('uDrink',U2,'Consume',1),('uInteract',U1,'Interact',1),('uPickUp',U1,'PickUp_Table',1),('uChest',U2,'Chest_Open',1),('uPush',U1,'Push_Loop',0),('uGetUp',U2,'LayToIdle',1),('uZWalk',U2,'Zombie_Walk_Fwd_Loop',0),('uZIdle',U2,'Zombie_Idle_Loop',0)]:
    put(k,conv(f,nm),o)
put('uZScratch',conv(U2,'Zombie_Scratch'),1,[.15,.75])
# construção do Maquinista: ajoelha e mexe no chão (plantar da fazenda), em laço
put('uBuild',close(cut(conv(U2,'Farm_PlantSeed'),.55,2.0),.35),0)
# armadilha do Armadilheiro: ajoelhado consertando, em laço
put('uFixL',close(cut(conv(U1,'Fixing_Kneeling'),1.0,4.2),.35),0)
# KayKit: sem deslocamento horizontal do quadril (o jogo já move o herói)
K=json.load(open(sys.argv[3]))
USE=['kDwChop','kDwSlice','kDwStab','k2hSpin','k2hChop','k2hSlice','k2hStab','k1hJumpChop','k1hSliceD','k1hSliceH','k1hStab','k1hChop','kBlock','kBlockAtk','kBlockHit','kBlocking','kDodgeF','kDodgeB','kDodgeL','kDodgeR','kSummon','kRaise','kCastLong','kCastShoot','kThrow','kTaunt','kCheer','kKick','kPunchA','kPunchB']
for k in USE:
    c=K[k];b=c['b']
    n=c['n'];q=np.frombuffer(base64.b64decode(c['q']),'<i2').reshape(n,len(b),4).astype(np.float64)/32767;h=np.frombuffer(base64.b64decode(c['h']),'<f4').reshape(n,3).copy()
    h[:,0]=h[0,0];h[:,2]=h[0,2]
    if k=='kBlocking':o=0
    else:o=c.get('o',1)
    put(k,(q,h,c['d']),o,c.get('i'),bl=b)
json.dump(C,open(sys.argv[2],'w'),separators=(',',':'))
print(len(C),sum(len(json.dumps(v)) for v in C.values())//1024,'KB')
