import json,struct,base64,sys
import numpy as np
def glb(f):
    d=open(f,'rb').read(); l=struct.unpack('<I',d[12:16])[0]; j=json.loads(d[20:20+l]); b=d[20+l+8:]
    return j,b
CT={5126:('f',4),5123:('H',2),5121:('B',1),5122:('h',2)}
NC={'SCALAR':1,'VEC3':3,'VEC4':4,'MAT4':16}
def acc(j,b,i):
    a=j['accessors'][i]; bv=j['bufferViews'][a['bufferView']]; t,s=CT[a['componentType']]; n=NC[a['type']]
    off=bv.get('byteOffset',0)+a.get('byteOffset',0)
    arr=np.frombuffer(b,dtype='<'+t,count=a['count']*n,offset=off).astype(np.float64)
    return arr.reshape(a['count'],n) if n>1 else arr
def qmul(a,b):
    x1,y1,z1,w1=a[...,0],a[...,1],a[...,2],a[...,3]; x2,y2,z2,w2=b[...,0],b[...,1],b[...,2],b[...,3]
    return np.stack([w1*x2+x1*w2+y1*z2-z1*y2, w1*y2-x1*z2+y1*w2+z1*x2, w1*z2+x1*y2-y1*x2+z1*w2, w1*w2-x1*x2-y1*y2-z1*z2],-1)
def qinv(a): return a*np.array([-1,-1,-1,1])
def qrot(q,v):
    p=np.concatenate([v,np.zeros(v.shape[:-1]+(1,))],-1); return qmul(qmul(q,p),qinv(q))[...,:3]
MAP={'pelvis':'Hips','spine_01':'Spine','spine_02':'Chest','spine_03':'UpperChest','neck_01':'Neck','Head':'Head'}
for s,S in (('l','Left'),('r','Right')):
    MAP.update({f'clavicle_{s}':S+'Shoulder',f'upperarm_{s}':S+'UpperArm',f'lowerarm_{s}':S+'LowerArm',f'hand_{s}':S+'Hand',
      f'thigh_{s}':S+'UpperLeg',f'calf_{s}':S+'LowerLeg',f'foot_{s}':S+'Foot',f'ball_{s}':S+'Toes'})
    for fs,FS in (('index','Index'),('middle','Middle'),('ring','Ring'),('pinky','Little'),('thumb','Thumb')):
        for k,K in (('01','Proximal'),('02','Intermediate'),('03','Distal')): MAP[f'{fs}_{k}_{s}']=S+FS+K
def retarget(f,name,fps=30,restAnim=None):
    j,b=glb(f); N=j['nodes']; par={}
    for i,n in enumerate(N):
        for c in n.get('children',[]): par[c]=i
    an=[a for a in j['animations'] if a['name']==name][0]
    T=None; R={}; P={}
    for ch in an['channels']:
        sm=an['samplers'][ch['sampler']]; t=acc(j,b,sm['input']); v=acc(j,b,sm['output']); nd=ch['target']['node']
        if ch['target']['path']=='rotation': R[nd]=(t,v)
        elif ch['target']['path']=='translation': P[nd]=(t,v)
    dur=max(max(t[-1] for t,v in R.values()),0)
    n=int(round(dur*fps))+1; times=np.minimum(np.arange(n)/fps,dur)
    def samp(tv,dim):
        t,v=tv; out=np.zeros((n,dim))
        for d in range(dim): out[:,d]=np.interp(times,t,v[:,d])
        if dim==4: out/=np.linalg.norm(out,axis=1,keepdims=True)
        return out
    rest=lambda i:np.array(N[i].get('rotation',[0,0,0,1]),float)
    # local rotations over time per node (rest if not animated), with optional rest from another anim's frame 0
    restR={}
    if restAnim:
        ra=[a for a in j['animations'] if a['name']==restAnim][0]
        for ch in ra['channels']:
            if ch['target']['path']=='rotation': restR[ch['target']['node']]=acc(j,b,ra['samplers'][ch['sampler']]['output'])[0]
    Lt={}; Lr={}
    for i in range(len(N)):
        Lt[i]=samp(R[i],4) if i in R else np.tile(rest(i),(n,1))
        Lr[i]=restR.get(i,rest(i))
    Wt={};Wr={}
    def wt(i):
        if i not in Wt: Wt[i]=Lt[i] if i not in par else qmul(wt(par[i]),Lt[i])
        return Wt[i]
    def wr(i):
        if i not in Wr: Wr[i]=Lr[i] if i not in par else qmul(wr(par[i]),Lr[i])
        return Wr[i]
    idx={n_['name']:i for i,n_ in enumerate(N)}
    D={}
    for sname,tname in MAP.items():
        i=idx[sname]; D[tname]=qmul(wt(i),qinv(wr(i)))  # world delta
    # hero hierarchy parents
    HP={'Hips':None,'Spine':'Hips','Chest':'Spine','UpperChest':'Chest','Neck':'UpperChest','Head':'Neck'}
    for S in('Left','Right'):
        HP.update({S+'Shoulder':'UpperChest',S+'UpperArm':S+'Shoulder',S+'LowerArm':S+'UpperArm',S+'Hand':S+'LowerArm',S+'UpperLeg':'Hips',S+'LowerLeg':S+'UpperLeg',S+'Foot':S+'LowerLeg',S+'Toes':S+'Foot'})
        for FS in('Index','Middle','Ring','Little','Thumb'):
            HP[S+FS+'Proximal']=S+'Hand';HP[S+FS+'Intermediate']=S+FS+'Proximal';HP[S+FS+'Distal']=S+FS+'Intermediate'
    loc={}
    for t_,pp in HP.items(): loc[t_]=D[t_] if pp is None else qmul(qinv(D[pp]),D[t_])
    # hips translation: world position of pelvis over time minus rest, in world units
    pi=idx['pelvis']
    def wpos(rot_fn,i,tr):
        # compute world position of node i given local translations
        chain=[];k=i
        while k is not None: chain.append(k); k=par.get(k)
        pos=np.zeros((n,3)); 
        for k in reversed(chain):
            pass
        return None
    # simple: compute pelvis world pos by matrices
    def mats(i,useAnim):
        chain=[];k=i
        while k is not None: chain.append(k); k=par.get(k)
        Rw=np.tile([0,0,0,1.],(n,1)); Pw=np.zeros((n,3)); Sw=np.ones((n,3))
        for k in reversed(chain):
            nd=N[k]; tl=(samp(P[k],3) if (useAnim and k in P) else np.tile(nd.get('translation',[0,0,0]),(n,1)))
            r=(Lt[k] if useAnim else np.tile(Lr[k],(n,1))); sc=np.array(nd.get('scale',[1,1,1]),float)
            Pw=Pw+qrot(Rw,tl*Sw); Rw=qmul(Rw,r); Sw=Sw*sc
        return Pw
    hp=mats(pi,True)-mats(pi,False)
    return {'d':float(dur),'n':n,'loc':loc,'h':hp}
if __name__=='__main__':
    r=retarget(sys.argv[1],sys.argv[2])
    print(r['d'],r['n'],r['h'][0],r['h'][-1])
