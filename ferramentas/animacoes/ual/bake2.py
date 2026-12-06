# conversão v2: Universal Animation Library -> esqueleto dos heróis (ossos com rotação neutra)
# sem remover o giro do quadril (o golpe continua indo para a frente do personagem); espelhado (arma na mão esquerda) ou não
import json,base64,sys,numpy as np
D=sys.argv[1]; sys.path.insert(0,D); from rt import *
OLD=json.load(open(D+'/animacoes.bak.json'))
BL=OLD['c']['idle']['b']
HS=1.0353  # altura do quadril do herói / do manequim
def sw(n): return n.replace('Left','#').replace('Right','Left').replace('#','Right')
_cache={}
def conv(f,nm,mirror=True,yaw=0.0,t0=None,t1=None):
    key=(f,nm)
    if key not in _cache: _cache[key]=retarget(D+'/'+f,nm)
    r=_cache[key]; n=r['n']
    if mirror:
        L={b:r['loc'][sw(b)]*np.array([-1,-1,1,1]) for b in BL}; h=r['h']*np.array([1,1,-1])*HS
    else:
        L={b:r['loc'][b]*np.array([-1,1,-1,1]) for b in BL}; h=r['h']*np.array([-1,1,-1])*HS
    if yaw:
        Y=np.array([0,np.sin(yaw/2),0,np.cos(yaw/2)]); L=dict(L); L['Hips']=qmul(np.tile(Y,(n,1)),L['Hips']); h=qrot(np.tile(Y,(n,1)),h)
    q=np.zeros((n,len(BL),4))
    for j,b in enumerate(BL): q[:,j]=L[b]
    a=0 if t0 is None else int(round(t0*30)); e=n if t1 is None else int(round(t1*30))+1
    q=q[a:e]; h=h[a:e]; n=len(q)
    # continuidade de sinal entre quadros
    for i in range(1,n):
        s=np.sum(q[i]*q[i-1],axis=1)<0; q[i][s]*=-1
    return q,h,(n-1)/30.0
def pack(q,h,d,once):
    return {'d':round(d,4),'n':len(q),'o':1 if once else 0,'b':BL,'q':base64.b64encode(np.round(q*32767).astype('<i2').tobytes()).decode(),'h':base64.b64encode(h.astype('<f4').tobytes()).decode()}
if __name__=='__main__':
    out={'fps':30,'c':{}}
    for f in ['ual1.glb','ual2.glb']:
        j,b=glb(D+'/'+f)
        for a in j['animations']:
            nm=a['name']
            if nm in('A_TPose',) or nm.startswith(('Farm','Sitting','Driving','Swim','Fixing','Idle_Talking','Idle_Rail','Idle_No','Idle_FoldArms','Idle_TalkingPhone','Dance','Yes','ClimbUp','Chest_Open','Interact','LayToIdle','Push','PickUp','Walk_Formal','Crouch_Fwd')): continue
            q,h,d=conv(f,nm,True); out['c'][nm]=pack(q,h,d,not nm.endswith('Loop'))
            if nm.startswith('Pistol'):
                q,h,d=conv(f,nm,False); out['c'][nm+'_R']=pack(q,h,d,not nm.endswith('Loop'))
    json.dump(out,open(D+'/cand.json','w'),separators=(',',':'))
    print(len(out['c']),'clipes',list(out['c'].keys()))
