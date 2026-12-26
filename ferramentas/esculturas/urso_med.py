import json,base64,struct,os
from mathutils import Matrix,Vector as V,Quaternion as Q
A_=os.path.dirname(os.path.abspath(__file__)); R=os.path.join(A_,'..','..','modelos') if os.path.exists(os.path.join(A_,'..','..','index.html')) else os.path.join(A_,'..','..','Arena-de-honra-','modelos')
def esq(n):
    b=base64.b64decode(json.load(open(os.path.join(R,n+'.json')))['b']); l=struct.unpack('<I',b[12:16])[0]; g=json.loads(b[20:20+l]); N=g['nodes']
    par={c:i for i,x in enumerate(N) for c in x.get('children',[])}; L={}
    for i,x in enumerate(N):
        if 'matrix' in x: m=x['matrix']; M=Matrix([m[k::4] for k in range(4)])
        else:
            t=x.get('translation',[0,0,0]); r=x.get('rotation',[0,0,0,1]); s=x.get('scale',[1,1,1]); M=Matrix.Translation(t)@Q((r[3],r[0],r[1],r[2])).to_matrix().to_4x4()@Matrix.Diagonal((*s,1))
        L[i]=M
    def W(i): return (W(par[i]) if i in par else Matrix())@L[i]
    return N,par,L,W,g
if __name__=='__main__':
    for n in('herois_m',):
        N,par,L,W,g=esq(n); print(n)
        for i,x in enumerate(N):
            if x.get('name') and not any(k in x['name'] for k in('leaf','Distal','Intermediate','Little','Ring','Thumb')):
                t,r,s=L[i].decompose(); w=W(i).translation; e=[round(a*57.3) for a in r.to_euler()]; print('  %-16s'%x['name'],'loc',[round(a,3) for a in t],'rot',e,'s',round(s.x,2),'mundo',[round(a,3) for a in w])
