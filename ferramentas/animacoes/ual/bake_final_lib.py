# gera modelos/animacoes.json (v2) a partir da Universal Animation Library 1 e 2 (Quaternius, CC0)
import json,base64,sys,numpy as np
import numpy as np
def cat(*parts):
    q=np.concatenate([p[0] if i==0 else p[0][1:] for i,p in enumerate(parts)]); h=np.concatenate([p[1] if i==0 else p[1][1:] for i,p in enumerate(parts)])
    for i in range(1,len(q)):
        s=np.sum(q[i]*q[i-1],axis=1)<0; q[i][s]*=-1
    return q,h,(len(q)-1)/30.0
def fast(part,k):  # acelera k vezes (reamostra)
    q,h,d=part; n=len(q); m=max(2,int(round((n-1)/k))+1); idx=np.linspace(0,n-1,m); i0=np.floor(idx).astype(int); i1=np.minimum(i0+1,n-1); f=(idx-i0)[:,None,None]
    qq=q[i0]*(1-f)+q[i1]*f; qq/=np.linalg.norm(qq,axis=2,keepdims=True); hh=h[i0]*(1-f[:,:,0])+h[i1]*f[:,:,0]; return qq,hh,(m-1)/30.0
